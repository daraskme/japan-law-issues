// laws/ と ronten/ から、サイトの原稿（src/content/docs）とサイドバーを作る。
// 公開ルートへの変換はこのファイルだけが行う（PLAN.md §7、§11.7）。全法令を一回で生成する。
//
//   node scripts/content.mjs              原稿を作る
//   node scripts/content.mjs --check-only 論点の検査だけ行い、何も書かない
//
// 環境変数 RONTEN_EXTRA_DIR: 追加で読む論点のディレクトリ（検査用の見本を入れるため）
//
// 論点は次を満たさないと失敗する（PLAN.md §6 B 群 8〜10、§11.5）:
//   - refs が実在するページキーと、そのページに実在する ID を指す
//   - checked_against が、refs に出てくる法令の現在の改正履歴 ID と一致
//   - 公開する状態なのに AI 下書きのまま、確認者・確認日が空、などの不整合がない
// status: draft の論点は検査だけ行い、サイトには出さない。

import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import YAML from 'yaml';

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ROOT = path.resolve(SITE, '..');
const OUT = path.join(SITE, 'src/content/docs');
const GEN = path.join(SITE, 'src/generated');
// 法令の一覧（表示の順）。short は検索の別表記と題名に使う法令の略称
const LAWS = [
	{ law: 'kenpo', short: '日本国憲法' },
	{ law: 'minpo', short: '民法' },
	{ law: 'keiho', short: '刑法' },
];
const checkOnly = process.argv.includes('--check-only');

const errors = [];
const read = (p) => readFileSync(p, 'utf8');

function splitFrontMatter(text, where) {
	const m = /^---\n([\s\S]*?)\n---\n([\s\S]*)$/.exec(text);
	if (!m) {
		errors.push(`${where}: front matter がない`);
		return { data: {}, body: '' };
	}
	let data = {};
	try {
		data = YAML.parse(m[1]) ?? {};
	} catch (e) {
		errors.push(`${where}: front matter を読めない: ${e.message}`);
	}
	return { data, body: m[2] };
}

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

// ページキー（kenpo/main/9）はそのままサイト内のパスになる。リンクは相対で書き、ベースパスに依存させない。
function rel(from, to) {
	const r = path.posix.relative(from || '.', to || '.');
	return r === '' ? './' : `${r}/`;
}

// index.md の本文を「## 見出し」ごとに分ける
function sections(body) {
	const out = new Map();
	let cur = null;
	for (const line of body.split('\n')) {
		if (line.startsWith('## ')) {
			cur = line.slice(3);
			out.set(cur, []);
		} else if (cur) out.get(cur).push(line);
	}
	return out;
}

// ---------------------------------------------------------------- 条文を読む

const laws = [];
const byRef = new Map();
for (const conf of LAWS) {
	const { law } = conf;
	const lawDir = path.join(ROOT, 'laws', law);
	const manifest = JSON.parse(read(path.join(ROOT, 'data', law, 'manifest.json')));
	const index = splitFrontMatter(read(path.join(lawDir, 'index.md')), `laws/${law}/index.md`);
	const files = [];
	if (existsSync(path.join(lawDir, 'preamble.md'))) files.push('preamble.md');
	for (const dir of ['main', 'suppl']) {
		if (existsSync(path.join(lawDir, dir))) files.push(...readdirSync(path.join(lawDir, dir)).map((n) => `${dir}/${n}`));
	}
	const provisions = [];
	for (const f of files) {
		const { data, body } = splitFrontMatter(read(path.join(lawDir, f)), `laws/${law}/${f}`);
		const head = `# ${data.title}\n\n`;
		if (!body.startsWith(head)) errors.push(`laws/${law}/${f}: 見出しが title と一致しない`);
		const p = { ...data, law, body: body.slice(head.length) };
		// 憲法の条文は項の ID を front matter に持たないので、項の数から作る
		if (!Array.isArray(p.anchors)) p.anchors = Array.from({ length: p.paragraphs ?? 0 }, (_, i) => `p${i + 1}`);
		provisions.push(p);
		if (byRef.has(p.ref)) errors.push(`laws/${law}/${f}: 参照キー ${p.ref} が重複`);
		byRef.set(p.ref, p);
	}
	provisions.sort((a, b) => a.order - b.order);
	const pending = (manifest.revisions ?? []).filter((r) => r.current_revision_status === 'UnEnforced');
	laws.push({ ...conf, manifest, index, provisions, pending });
}
const lawOf = new Map(laws.map((l) => [l.law, l]));
const shortTitle = (p) => p.title.replace(`${lawOf.get(p.law).index.data.title} `, '').replace(`${lawOf.get(p.law).short} `, '');

// ページ内の ID を読める言葉にする（p2 → 第2項、p2-i1 → 第2項第1号、a3-p1 → 第3条第1項）
function describe(page, anchor) {
	if (!anchor) return '';
	if (page.part === 'preamble') return ` 第${anchor.slice(1)}段落`;
	const words = { a: ['第', '条'], p: ['第', '項'], i: ['第', '号'], s: ['細分', ''] };
	const out = anchor.split('-').map((seg) => {
		const m = /^([apis])(.+)$/.exec(seg);
		if (!m) return seg;
		const [pre, post] = words[m[1]];
		const [from, to] = m[2].replace(/-/g, 'の').split('to');
		return to ? `${pre}${from}${post}から${pre}${to}${post}まで` : `${pre}${from}${post}`;
	});
	return ` ${out.join('')}`;
}

// ---------------------------------------------------------------- 論点を読んで検査する

const STATUS = {
	draft: '下書き（未確認）',
	'self-checked': '執筆者自身が原典を確認',
	reviewed: '執筆者と別の人が原典を確認',
};
const AUTHORSHIP = {
	human: '人が執筆',
	'ai-draft': 'AI の下書き（未確認）',
	'ai-draft-human-verified': 'AI の下書きを人が原典で確認',
};
const isDate = (v) => typeof v === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v) && !Number.isNaN(Date.parse(v));
const isName = (v) => typeof v === 'string' && v.trim() !== '';

function loadRonten(dir, label, home) {
	if (!existsSync(dir)) return [];
	const out = [];
	for (const name of readdirSync(dir).sort()) {
		if (!name.endsWith('.md') || name.startsWith('_')) continue;
		const where = `${label}/${name}`;
		const slug = name.slice(0, -3);
		if (!/^[a-z0-9][a-z0-9-]*$/.test(slug)) errors.push(`${where}: ファイル名は半角の英小文字・数字・ハイフンにする`);
		const { data: d, body } = splitFrontMatter(read(path.join(dir, name)), where);
		const bad = (msg) => errors.push(`${where}: ${msg}`);

		for (const k of ['id', 'title', 'refs', 'checked_against', 'status', 'author', 'authorship', 'last_verified', 'verified_by', 'recheck']) {
			if (!(k in d)) bad(`必須項目 ${k} がない`);
		}
		if (typeof d.id !== 'string' || !new RegExp(`^${home}-[a-z0-9-]+$`).test(d.id)) bad(`id の書式が不正（${home}- で始める）`);
		if (!isName(d.title)) bad('title が空');
		if (!(d.status in STATUS)) bad(`status が不正: ${d.status}`);
		if (!(d.authorship in AUTHORSHIP)) bad(`authorship が不正: ${d.authorship}`);

		// B-8: 参照先（ページキーと、そのページに実在する ID）
		const refs = [];
		if (!Array.isArray(d.refs) || d.refs.length === 0) bad('refs が空');
		for (const r of Array.isArray(d.refs) ? d.refs : []) {
			const raw = r && typeof r === 'object' ? r.ref : null;
			const m = typeof raw === 'string' ? /^([a-z0-9/-]+?)(?:#([a-z0-9-]+))?$/.exec(raw) : null;
			const page = m ? byRef.get(m[1]) : null;
			if (!page) {
				const mm = m ? /^([a-z]+)\/main\/(\d+)$/.exec(m[1]) : null;
				const range = mm ? lawOf.get(mm[1])?.provisions.find((p) => p.range && p.covers?.includes(mm[2])) : null;
				bad(range ? `refs の参照先がない: ${JSON.stringify(raw)}（範囲の条 ${range.ref} を指すこと）` : `refs の参照先がない: ${JSON.stringify(raw)}`);
				continue;
			}
			const anchor = m[2] ?? null;
			if (anchor !== null && !page.anchors.includes(anchor)) {
				const pm = /^p(\d+)$/.exec(anchor);
				bad(page.law === 'kenpo' && pm ? `${raw}: ${page.title} は ${page.paragraphs} 項まで` : `${raw}: ${page.title} にその ID がない`);
				continue;
			}
			refs.push({ page, anchor });
		}

		// B-9: 確認した版（文字列なら refs の法令がひとつ、対応表なら法令ごと）
		const refLaws = [...new Set(refs.map((x) => x.page.law))];
		const ca = d.checked_against;
		if (typeof ca === 'string') {
			if (refLaws.length > 1) bad('複数の法令を参照するときは、checked_against を {法令: 改正履歴ID} の対応表にする');
			for (const l of refLaws) {
				if (ca !== lawOf.get(l).manifest.law_revision_id) bad(`checked_against が現在の改正履歴 ID と一致しない（${ca}）。条文を確認し直すこと`);
			}
		} else if (ca && typeof ca === 'object') {
			for (const l of refLaws) {
				if (!(l in ca)) bad(`checked_against に ${l} の確認版がない`);
				else if (ca[l] !== lawOf.get(l).manifest.law_revision_id) bad(`checked_against の ${l} が現在の改正履歴 ID と一致しない（${ca[l]}）。条文を確認し直すこと`);
			}
			for (const l of Object.keys(ca)) if (!refLaws.includes(l)) bad(`checked_against に refs にない法令 ${l} がある`);
		} else bad('checked_against が空');

		// B-10: 状態と必須項目の整合
		if (d.status && d.status !== 'draft') {
			if (d.authorship === 'ai-draft') bad('公開する状態なのに authorship が ai-draft のまま');
			if (!isName(d.verified_by)) bad('公開する状態なのに verified_by が空');
			if (!isDate(d.last_verified)) bad('公開する状態なのに last_verified が日付でない');
			if (isDate(d.last_verified) && d.last_verified > new Date().toISOString().slice(0, 10)) bad('last_verified が未来の日付');
		}
		if (d.status === 'reviewed') {
			if (!isName(d.author) || !isName(d.verified_by)) bad('reviewed には author と verified_by の両方が必要');
			else if (d.author.trim().toLowerCase() === d.verified_by.trim().toLowerCase()) bad('reviewed は author と verified_by が別の人であること');
		}
		if (d.recheck !== null && d.recheck !== undefined) {
			if (typeof d.recheck !== 'object' || !isName(d.recheck.reason) || !isDate(d.recheck.since)) {
				bad('recheck は null か {reason: 理由, since: YYYY-MM-DD}');
			}
		}
		out.push({ ...d, slug, home, refs, body, where });
	}
	return out;
}

const ronten = [];
for (const { law } of LAWS) ronten.push(...loadRonten(path.join(ROOT, 'ronten', law), `ronten/${law}`, law));
if (process.env.RONTEN_EXTRA_DIR) ronten.push(...loadRonten(path.resolve(process.env.RONTEN_EXTRA_DIR), 'extra', 'kenpo'));
for (const key of ['id', 'slug']) {
	const seen = new Map();
	for (const r of ronten) {
		const k = key === 'slug' ? `${r.home}/${r.slug}` : r[key];
		if (seen.has(k)) errors.push(`${r.where}: ${key} が ${seen.get(k)} と重複`);
		seen.set(k, r.where);
	}
}

if (errors.length) {
	console.error(`不合格: ${errors.length} 件`);
	for (const e of errors) console.error(`  - ${e}`);
	process.exit(1);
}
const published = ronten.filter((r) => r.status !== 'draft');
if (checkOnly) {
	console.log(`論点の検査: 合格（${ronten.length} 本、うち公開 ${published.length} 本）`);
	process.exit(0);
}

// ---------------------------------------------------------------- 原稿を書く

rmSync(OUT, { recursive: true, force: true });
const files = new Map();
function emit(relPath, frontMatter, body) {
	if (files.has(relPath)) throw new Error(`出力パスが衝突: ${relPath}`);
	files.set(relPath, `---\n${YAML.stringify(frontMatter)}---\n\n${body.trim()}\n`);
}

const rontenPath = (r) => `ronten/${r.home}/${r.slug}`;
function provenance(L, extra = '') {
	const { manifest, index } = L;
	const second = L.law === 'kenpo'
		? `これは法的助言ではありません。公布は${esc(index.data.promulgated)}の官報です。`
		: `これは法的助言ではありません。条文は改正を反映した現行の版です（${esc(index.data.law_num)}）。`;
	return `<footer class="provenance" data-pagefind-ignore>
<p>出典: <a href="${esc(manifest.source_url)}">e-Gov 法令検索</a>（基準日 ${esc(manifest.as_of)}）。${esc(index.data.processing)}。${extra}</p>
<p>${second}</p>
</footer>`;
}

const sidebarLaws = [];
for (const L of laws) {
	const { law, provisions } = L;

	// 条文
	provisions.forEach((p, i) => {
		const related = published.filter((r) => r.refs.some((x) => x.page === p));
		const parts = [];
		if (Array.isArray(p.hierarchy) && p.hierarchy.length) {
			const crumbs = p.hierarchy.map((t, k) => `<a href="${rel(p.ref, law)}#${p.hierarchy_ids[k]}">${esc(t)}</a>`);
			parts.push(`<p class="breadcrumb" data-pagefind-ignore>${crumbs.join(' › ')}</p>`);
		}
		if (L.pending.length) {
			parts.push(`<p class="pending-notice" data-pagefind-ignore>この法令には公布済み・未施行の改正があります。ここに掲載しているのは現行の版です（<a href="${rel(p.ref, law)}#pending">未施行の改正の一覧</a>）。</p>`);
		}
		// 検索の重み（PLAN.md §11.7）: 附則の本文は他の条を「第○条」で大量に参照するので、条番号の検索で条文より上に出ないよう軽くする。
		// 範囲の条の別表記は範囲内の全番号を持つので、他の条の番号検索（前方一致）に勝たないよう軽くする。
		const bodyWeight = p.part === 'suppl' ? ' data-pagefind-weight="0.1"' : '';
		const aliasWeight = p.range ? '1' : '10';
		parts.push(`<div class="provision"${bodyWeight}>\n\n${p.body.trim()}\n\n</div>`);
		parts.push(`<div class="search-aliases" data-pagefind-weight="${aliasWeight}" data-pagefind-index-attrs="data-aliases" data-aliases="${esc((p.search_aliases ?? []).join(' '))}"></div>`);
		if (related.length) {
			const lines = related.map((r) => {
				const where = r.refs.filter((x) => x.page === p && x.anchor).map((x) => describe(p, x.anchor).trim());
				return `- [${r.title}](${rel(p.ref, rontenPath(r))})${where.length ? `（${where.join('、')}）` : ''}`;
			});
			parts.push(`## 関連する論点\n\n${lines.join('\n')}`);
		}
		const note = p.paragraph_numbers === 'editorial' ? '第2項以降の丸数字は閲覧の便宜のために付したもので、原文にはありません。' : '';
		parts.push(provenance(L, note));
		const nav = (q) => (q ? { link: rel(p.ref, q.ref), label: shortTitle(q) } : false);
		emit(`${p.ref}.md`, {
			title: p.title,
			description: `${p.title}の条文`,
			tableOfContents: related.length > 0,
			prev: nav(provisions[i - 1]),
			next: nav(provisions[i + 1]),
		}, parts.join('\n\n'));
	});

	// 目次
	const sec = sections(L.index.body);
	const legend = L.index.body.slice(L.index.body.indexOf('## 収録範囲と凡例'));
	const mains = provisions.filter((x) => x.part === 'main');
	if (law === 'kenpo') {
		const lines = [`${L.index.data.law_num}。${L.index.data.promulgated}公布。`, '', '<div class="toc-list" data-pagefind-ignore>', '', `- [前文](${rel(law, `${law}/preamble`)})`];
		const chapters = [];
		for (const p of mains) {
			if (chapters.at(-1) !== p.chapter) {
				chapters.push(p.chapter);
				lines.push('', `<h2 id="ch-${chapters.length}">${esc(p.chapter)}</h2>`, '');
			}
			lines.push(`- [${shortTitle(p)}](${rel(law, p.ref)})`);
		}
		emit(`${law}/index.md`, { title: L.index.data.title, description: `${L.index.data.title}の目次と凡例`, tableOfContents: false },
			`${lines.join('\n')}\n\n</div>\n\n${legend}`);
		sidebarLaws.push({
			label: L.index.data.title,
			items: [
				{ label: '目次と凡例', link: `/${law}/` },
				{ label: '前文', link: `/${law}/preamble/` },
				...chapters.map((c, n) => ({ label: c, link: `/${law}/#ch-${n + 1}` })),
			],
		});
		continue;
	}
	const lines = [`${L.index.data.law_num}。e-Gov の公布日の表示は${L.index.data.promulgated}。`, ''];
	lines.push('## 制定文', '', ...sec.get('制定文'), '## 目次', '', '<div class="toc-list toc-deep" data-pagefind-ignore>', '');
	let prevIds = [];
	const tops = [];
	for (const p of mains) {
		const ids = p.hierarchy_ids;
		let k = 0;
		while (k < ids.length && ids[k] === prevIds[k]) k++;
		for (let j = k; j < ids.length; j++) {
			const level = Math.min(j + 3, 6);
			lines.push('', `<h${level} id="${ids[j]}">${esc(p.hierarchy[j])}</h${level}>`, '');
			if (j === 0) tops.push({ label: p.hierarchy[0], id: ids[0] });
		}
		prevIds = ids;
		lines.push(`- [${shortTitle(p)}](${rel(law, p.ref)})${p.deleted ? '（削除）' : ''}`);
	}
	lines.push('', '</div>', '', '<h2 id="suppl">附則</h2>', '', '<div class="toc-list" data-pagefind-ignore>', '');
	for (const p of provisions.filter((x) => x.part === 'suppl')) {
		lines.push(`- [${esc(p.amend_law_num)}](${rel(law, p.ref)})${p.extract ? '（抄）' : ''}`);
	}
	lines.push('', '</div>', '', '<h2 id="pending">未施行の改正</h2>', '', ...sec.get('未施行の改正'), legend);
	emit(`${law}/index.md`, { title: L.index.data.title, description: `${L.index.data.title}の目次と凡例`, tableOfContents: false }, lines.join('\n'));
	sidebarLaws.push({
		label: L.index.data.title,
		collapsed: true,
		items: [
			{ label: '目次と凡例', link: `/${law}/` },
			...tops.map((t) => ({ label: t.label, link: `/${law}/#${t.id}` })),
			{ label: '附則', link: `/${law}/#suppl` },
		],
	});
}

// 論点
for (const r of published) {
	const me = rontenPath(r);
	const meta = [
		`<p><strong>状態</strong>: ${esc(STATUS[r.status])}（${esc(AUTHORSHIP[r.authorship])}）</p>`,
		`<p><strong>最終確認日</strong>: <time datetime="${esc(r.last_verified)}" data-last-verified="${esc(r.last_verified)}">${esc(r.last_verified)}</time>（確認者: ${esc(r.verified_by)}）<strong class="stale-notice" hidden>　最終確認から1年以上</strong></p>`,
	];
	if (r.recheck) meta.push(`<p><strong>再確認が必要</strong>: ${esc(r.recheck.reason)}（${esc(r.recheck.since)} から）</p>`);
	const refLines = r.refs.map(({ page, anchor }) => `- [${page.title}${describe(page, anchor)}](${rel(me, page.ref)}${anchor ? `#${anchor}` : ''})`);
	emit(`${me}.md`, { title: r.title, description: `論点: ${r.title}` },
		`<aside class="ronten-meta" data-pagefind-ignore>\n${meta.join('\n')}\n</aside>\n\n## 対象の条文\n\n${refLines.join('\n')}\n\n${r.body.trim()}\n\n<footer class="provenance" data-pagefind-ignore>\n<p>これは法的助言ではありません。記述は最終確認日時点のものです。</p>\n<p>この論点の本文は <a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a> で利用できます（引用部分を除く）。</p>\n</footer>`);
}
const list = published.length
	? published.map((r) => `- [${r.title}](${rel('ronten', rontenPath(r))})（${STATUS[r.status]}、最終確認 ${r.last_verified}）`).join('\n')
	: '公開している論点はまだありません。';
emit('ronten/index.md', { title: '論点', description: '条文に紐づく論点の一覧', tableOfContents: false },
	`条文に紐づく論点を、出典つきで整理します。下書きは掲載していません。\n\n${list}\n\n## 読み方\n\n- 事実（条文、判決、政府見解）と評価（学説、批判）を分けて書いています。執筆者自身の見解は書いていません。\n- 各論点には、原典を確認した人と最終確認日を表示しています。\n- 「執筆者自身が原典を確認」は、執筆者以外による確認を経ていないことを意味します。`);

// トップ
const lawLinks = laws.map((L) => `- [${L.index.data.title}の目次](${rel('', L.law)})`).join('\n');
const sources = laws.map((L) => `[${L.index.data.title}](${L.manifest.source_url})（基準日 ${L.manifest.as_of}）`).join('、');
emit('index.md', { title: '日本国憲法の条文と論点', description: '日本国憲法・民法・刑法の条文と、条文に紐づく論点を出典つきで整理する', tableOfContents: false },
	`日本国憲法・民法・刑法の条文を掲載し、条文に紐づく論点を出典つきで整理します。\n\n${lawLinks}\n- [日本国憲法 前文](${rel('', 'kenpo/preamble')})\n- [論点の一覧](${rel('', 'ronten')})\n\n## このサイトについて\n\n- 条文は e-Gov 法令検索のデータを加工して作成しています（${sources}）。収録範囲と凡例は各法令の目次にあります。\n- **これは法的助言ではありません。** 条文の正本の代わりにもなりません。\n\n\n<p data-pagefind-ignore>検索では「9条」「憲法25条」「民法94条」「民法398条の22」「刑法175条」のように条番号で引けます。</p>`);

// 条番号から条文への対応表（public/jump.js が使う）。キーは XML の Num の書式（398_22）。範囲の条は範囲内の各番号を載せる
const articleMap = {};
for (const L of laws) {
	const m = (articleMap[L.law] = {});
	for (const p of L.provisions.filter((x) => x.part === 'main')) {
		const keys = Array.isArray(p.covers) ? (p.range ? p.covers : [p.num.replace(/-/g, '_')]) : [p.num];
		for (const k of keys) {
			if (k in m) throw new Error(`条番号の対応表で ${L.law} ${k} が重複`);
			m[k] = [`${p.ref}/`, p.title];
		}
	}
}
writeFileSync(path.join(SITE, 'public', 'article-map.json'), `${JSON.stringify(articleMap)}\n`);

// サイドバー（法令→章／編。条は目次から引く）
const sidebar = [{ label: 'ホーム', link: '/' }, ...sidebarLaws, { label: '論点', link: '/ronten/' }];
mkdirSync(GEN, { recursive: true });
writeFileSync(path.join(GEN, 'sidebar.json'), `${JSON.stringify(sidebar, null, '\t')}\n`);

for (const [relPath, text] of files) {
	const p = path.join(OUT, relPath);
	mkdirSync(path.dirname(p), { recursive: true });
	writeFileSync(p, text);
}
const nProv = laws.reduce((n, L) => n + L.provisions.length, 0);
console.log(`原稿: ${files.size} ページ（条文 ${nProv}、論点 ${published.length}。下書き ${ronten.length - published.length} 本は除外）`);
