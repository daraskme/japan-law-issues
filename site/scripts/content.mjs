// laws/ と ronten/ から、サイトの原稿（src/content/docs）とサイドバーを作る。
// 公開ルートへの変換はこのファイルだけが行う（PLAN.md §7）。
//
//   node scripts/content.mjs              原稿を作る
//   node scripts/content.mjs --check-only 論点の検査だけ行い、何も書かない
//
// 環境変数 RONTEN_EXTRA_DIR: 追加で読む論点のディレクトリ（検査用の見本を入れるため）
//
// 論点は次を満たさないと失敗する（PLAN.md §6 B 群 8〜10）:
//   - refs が実在するページキーを指し、#pN はその条の項数以内
//   - checked_against が現在の改正履歴 ID と一致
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
const LAW = 'kenpo';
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

// ---------------------------------------------------------------- 条文を読む

const manifest = JSON.parse(read(path.join(ROOT, 'data', LAW, 'manifest.json')));
const lawDir = path.join(ROOT, 'laws', LAW);
const index = splitFrontMatter(read(path.join(lawDir, 'index.md')), 'laws/kenpo/index.md');
const provisions = []; // 前文と各条。order 順
for (const f of ['preamble.md', ...readdirSync(path.join(lawDir, 'main')).map((n) => `main/${n}`)]) {
	const { data, body } = splitFrontMatter(read(path.join(lawDir, f)), `laws/kenpo/${f}`);
	const head = `# ${data.title}\n\n`;
	if (!body.startsWith(head)) errors.push(`laws/kenpo/${f}: 見出しが title と一致しない`);
	provisions.push({ ...data, body: body.slice(head.length) });
}
provisions.sort((a, b) => a.order - b.order);
const byRef = new Map(provisions.map((p) => [p.ref, p]));
const shortTitle = (p) => p.title.replace(`${index.data.title} `, '');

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

function loadRonten(dir, label) {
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
		if (typeof d.id !== 'string' || !/^kenpo-[a-z0-9-]+$/.test(d.id)) bad('id の書式が不正');
		if (!isName(d.title)) bad('title が空');
		if (!(d.status in STATUS)) bad(`status が不正: ${d.status}`);
		if (!(d.authorship in AUTHORSHIP)) bad(`authorship が不正: ${d.authorship}`);
		if (d.checked_against !== manifest.law_revision_id) {
			bad(`checked_against が現在の改正履歴 ID と一致しない（${d.checked_against}）。条文を確認し直すこと`);
		}

		// B-8: 参照先
		const refs = [];
		if (!Array.isArray(d.refs) || d.refs.length === 0) bad('refs が空');
		for (const r of Array.isArray(d.refs) ? d.refs : []) {
			const raw = r && typeof r === 'object' ? r.ref : null;
			const m = typeof raw === 'string' ? /^([a-z0-9/]+)(?:#p([1-9][0-9]*))?$/.exec(raw) : null;
			const page = m ? byRef.get(m[1]) : null;
			if (!page) {
				bad(`refs の参照先がない: ${JSON.stringify(raw)}`);
				continue;
			}
			const para = m[2] ? Number(m[2]) : null;
			if (para !== null && para > page.paragraphs) {
				bad(`${raw}: ${page.title} は ${page.paragraphs} 項まで`);
				continue;
			}
			refs.push({ page, para });
		}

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
		out.push({ ...d, slug, refs, body, where });
	}
	return out;
}

const ronten = loadRonten(path.join(ROOT, 'ronten', LAW), 'ronten/kenpo');
if (process.env.RONTEN_EXTRA_DIR) ronten.push(...loadRonten(path.resolve(process.env.RONTEN_EXTRA_DIR), 'extra'));
for (const key of ['id', 'slug']) {
	const seen = new Map();
	for (const r of ronten) {
		if (seen.has(r[key])) errors.push(`${r.where}: ${key} が ${seen.get(r[key])} と重複`);
		seen.set(r[key], r.where);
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

const rontenPath = (r) => `ronten/${LAW}/${r.slug}`;
const provenance = (extra = '') => `<footer class="provenance" data-pagefind-ignore>
<p>出典: <a href="${esc(manifest.source_url)}">e-Gov 法令検索</a>（基準日 ${esc(manifest.as_of)}）。${esc(index.data.processing)}。${extra}</p>
<p>これは法的助言ではありません。公布は${esc(index.data.promulgated)}の官報です。</p>
</footer>`;

// 条文
provisions.forEach((p, i) => {
	const related = published.filter((r) => r.refs.some((x) => x.page === p));
	const parts = [`<div class="provision">\n\n${p.body.trim()}\n\n</div>`];
	parts.push(`<div class="search-aliases" data-pagefind-weight="10" data-pagefind-index-attrs="data-aliases" data-aliases="${esc(p.search_aliases.join(' '))}"></div>`);
	if (related.length) {
		const lines = related.map((r) => {
			const paras = r.refs.filter((x) => x.page === p && x.para).map((x) => `第${x.para}${p.part === 'preamble' ? '段落' : '項'}`);
			return `- [${r.title}](${rel(p.ref, rontenPath(r))})${paras.length ? `（${paras.join('、')}）` : ''}`;
		});
		parts.push(`## 関連する論点\n\n${lines.join('\n')}`);
	}
	const note = p.paragraph_numbers === 'editorial' ? '第2項以降の丸数字は閲覧の便宜のために付したもので、原文にはありません。' : '';
	parts.push(provenance(note));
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
{
	const legend = index.body.slice(index.body.indexOf('## 収録範囲と凡例'));
	const lines = [`${index.data.law_num}。${index.data.promulgated}公布。`, '', '<div class="toc-list" data-pagefind-ignore>', '', `- [前文](${rel(LAW, `${LAW}/preamble`)})`];
	const chapters = [];
	for (const p of provisions.filter((x) => x.part === 'main')) {
		if (chapters.at(-1) !== p.chapter) {
			chapters.push(p.chapter);
			lines.push('', `<h2 id="ch-${chapters.length}">${esc(p.chapter)}</h2>`, '');
		}
		lines.push(`- [${shortTitle(p)}](${rel(LAW, p.ref)})`);
	}
	emit(`${LAW}/index.md`, { title: index.data.title, description: `${index.data.title}の目次と凡例`, tableOfContents: false },
		`${lines.join('\n')}\n\n</div>\n\n${legend}`);

	// 論点
	for (const r of published) {
		const me = rontenPath(r);
		const meta = [
			`<p><strong>状態</strong>: ${esc(STATUS[r.status])}（${esc(AUTHORSHIP[r.authorship])}）</p>`,
			`<p><strong>最終確認日</strong>: <time datetime="${esc(r.last_verified)}" data-last-verified="${esc(r.last_verified)}">${esc(r.last_verified)}</time>（確認者: ${esc(r.verified_by)}）<strong class="stale-notice" hidden>　最終確認から1年以上</strong></p>`,
		];
		if (r.recheck) meta.push(`<p><strong>再確認が必要</strong>: ${esc(r.recheck.reason)}（${esc(r.recheck.since)} から）</p>`);
		const refLines = r.refs.map(({ page, para }) => {
			const unit = page.part === 'preamble' ? '段落' : '項';
			return `- [${page.title}${para ? ` 第${para}${unit}` : ''}](${rel(me, page.ref)}${para ? `#p${para}` : ''})`;
		});
		emit(`${me}.md`, { title: r.title, description: `論点: ${r.title}` },
			`<aside class="ronten-meta" data-pagefind-ignore>\n${meta.join('\n')}\n</aside>\n\n## 対象の条文\n\n${refLines.join('\n')}\n\n${r.body.trim()}\n\n<footer class="provenance" data-pagefind-ignore>\n<p>これは法的助言ではありません。記述は最終確認日時点のものです。</p>\n<p>この論点の本文は <a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a> で利用できます（引用部分を除く）。</p>\n</footer>`);
	}
	const list = published.length
		? published.map((r) => `- [${r.title}](${rel('ronten', rontenPath(r))})（${STATUS[r.status]}、最終確認 ${r.last_verified}）`).join('\n')
		: '公開している論点はまだありません。';
	emit('ronten/index.md', { title: '論点', description: '条文に紐づく論点の一覧', tableOfContents: false },
		`条文に紐づく論点を、出典つきで整理します。下書きは掲載していません。\n\n${list}\n\n## 読み方\n\n- 事実（条文、判決、政府見解）と評価（学説、批判）を分けて書いています。執筆者自身の見解は書いていません。\n- 各論点には、原典を確認した人と最終確認日を表示しています。\n- 「執筆者自身が原典を確認」は、執筆者以外による確認を経ていないことを意味します。`);

	// トップ
	emit('index.md', { title: '日本国憲法の条文と論点', description: '日本国憲法の条文と、条文に紐づく論点を出典つきで整理する', tableOfContents: false },
		`日本国憲法の条文を掲載し、条文に紐づく論点を出典つきで整理します。\n\n- [日本国憲法の目次](${rel('', LAW)})\n- [前文](${rel('', `${LAW}/preamble`)})\n- [論点の一覧](${rel('', 'ronten')})\n\n## このサイトについて\n\n- 条文は [e-Gov 法令検索](${manifest.source_url})のデータを加工して作成しています（基準日 ${manifest.as_of}）。収録範囲と凡例は[目次](${rel('', LAW)})にあります。\n- **これは法的助言ではありません。** 条文の正本の代わりにもなりません。\n\n\n<p data-pagefind-ignore>検索では「9条」「憲法25条」のように条番号で引けます。</p>`);

	// サイドバー（章単位。条は目次から引く）
	const sidebar = [
		{ label: 'ホーム', link: '/' },
		{
			label: index.data.title,
			items: [
				{ label: '目次と凡例', link: `/${LAW}/` },
				{ label: '前文', link: `/${LAW}/preamble/` },
				...chapters.map((c, n) => ({ label: c, link: `/${LAW}/#ch-${n + 1}` })),
			],
		},
		{ label: '論点', link: '/ronten/' },
	];
	mkdirSync(GEN, { recursive: true });
	writeFileSync(path.join(GEN, 'sidebar.json'), `${JSON.stringify(sidebar, null, '\t')}\n`);
}

for (const [relPath, text] of files) {
	const p = path.join(OUT, relPath);
	mkdirSync(path.dirname(p), { recursive: true });
	writeFileSync(p, text);
}
console.log(`原稿: ${files.size} ページ（条文 ${provisions.length}、論点 ${published.length}。下書き ${ronten.length - published.length} 本は除外）`);
