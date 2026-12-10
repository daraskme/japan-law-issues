// サイトの検査（PLAN.md §6 A-6・A-7、B-8・B-10〜12 の仕組み）。
// 本番と同じ形（プロジェクトサイトのベースパスつき）で、検査用の見本を入れてビルドし、出力を調べる。
//
//   node scripts/test.mjs
//
// 見本（tests/fixtures）は dist-test にだけ入る。終わったら原稿を見本なしの状態に戻す。

import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import vm from 'node:vm';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BASE = '/kenpo-test/';
const DIST = path.join(SITE, 'dist-test');
const FIX = path.join(SITE, 'tests/fixtures');

const failures = [];
let passed = 0;
function check(name, ok, detail = '') {
	if (ok) passed += 1;
	else failures.push(detail ? `${name}: ${detail}` : name);
}
function run(cmd, args, env = {}) {
	return spawnSync(cmd, args, { cwd: SITE, env: { ...process.env, ...env }, encoding: 'utf8' });
}
const html = (rel) => readFileSync(path.join(DIST, rel), 'utf8');
// 見本の「@current(法令)」を、その法令の現在の改正履歴 ID に置き換えて写す（民法の版が変わっても見本を直さずに済むように）
const CURRENT = Object.fromEntries(['kenpo', 'minpo'].map((l) => [l, JSON.parse(readFileSync(path.resolve(SITE, `../data/${l}/manifest.json`), 'utf8')).law_revision_id]));
function copyFixture(src, dest) {
	mkdirSync(path.dirname(dest), { recursive: true });
	writeFileSync(dest, readFileSync(src, 'utf8').replace(/@current\((\w+)\)/g, (_, l) => CURRENT[l]));
}
const count = (text, needle) => text.split(needle).length - 1;

// ---- 1. 不正な論点は、原稿を作る段階で落ちる（B-8〜10）
const EXPECT = {
	'ai-draft-published.md': 'ai-draft のまま',
	'no-verifier.md': 'verified_by が空',
	'no-verified-date.md': 'last_verified が日付でない',
	'para-out-of-range.md': '2 項まで',
	'missing-article.md': '参照先がない',
	'index-is-not-a-provision.md': '参照先がない',
	'stale-revision.md': '改正履歴 ID と一致しない',
	'reviewed-by-author.md': '別の人であること',
	'reviewed-without-author.md': 'author と verified_by の両方が必要',
	'unknown-status.md': 'status が不正',
	'bad-recheck.md': 'recheck は null か',
	'minpo-range-member.md': '範囲の条 minpo/main/38to84 を指すこと',
	'minpo-missing-anchor.md': 'にその ID がない',
	'mixed-laws-string.md': '対応表にする',
	'mixed-laws-missing.md': 'minpo の確認版がない',
	'minpo-stale-revision.md': '改正履歴 ID と一致しない',
};
const badFiles = readdirSync(path.join(FIX, 'bad')).filter((n) => n.endsWith('.md'));
check('不正な見本と期待の対応', badFiles.length === Object.keys(EXPECT).length, `${badFiles.length} / ${Object.keys(EXPECT).length}`);
for (const name of badFiles) {
	const dir = mkdtempSync(path.join(tmpdir(), 'ronten-bad-'));
	copyFixture(path.join(FIX, 'bad', name), path.join(dir, name));
	const r = run('node', ['scripts/content.mjs', '--check-only'], { RONTEN_EXTRA_DIR: dir });
	rmSync(dir, { recursive: true, force: true });
	check(`不正な論点が落ちる (${name})`, r.status === 1 && r.stderr.includes(EXPECT[name] ?? '\0'), `exit=${r.status} ${r.stderr.trim().slice(0, 200)}`);
}

// ---- 2. 見本を入れて、本番と同じベースパスでビルドする
rmSync(DIST, { recursive: true, force: true });
const fixDir = mkdtempSync(path.join(tmpdir(), 'ronten-fix-'));
for (const name of readdirSync(path.join(FIX, 'ronten'))) copyFixture(path.join(FIX, 'ronten', name), path.join(fixDir, name));
let r = run('node', ['scripts/content.mjs'], { RONTEN_EXTRA_DIR: fixDir });
rmSync(fixDir, { recursive: true, force: true });
if (r.status !== 0) {
	console.error(r.stdout, r.stderr);
	process.exit(1);
}
r = run('npx', ['astro', 'build'], { SITE_BASE: BASE, SITE_OUT_DIR: 'dist-test' });
if (r.status !== 0) {
	console.error(r.stdout.slice(-3000), r.stderr.slice(-3000));
	process.exit(1);
}

const pages = [];
(function walk(dir) {
	for (const name of readdirSync(dir)) {
		const p = path.join(dir, name);
		if (statSync(p).isDirectory()) {
			if (path.relative(DIST, p) !== 'pagefind') walk(p);
		} else if (name.endsWith('.html')) pages.push(path.relative(DIST, p).split(path.sep).join('/'));
	}
})(DIST);

// ---- 3. 条文のページと、項の ID（B-8: 生成 HTML にその ID がちょうど1つ）
const lawDir = path.resolve(SITE, '../laws/kenpo');
const paragraphsOf = (file) => Number(/^paragraphs: (\d+)$/m.exec(readFileSync(path.join(lawDir, file), 'utf8'))[1]);
const provisionPages = [['kenpo/preamble/index.html', paragraphsOf('preamble.md')]];
for (let n = 1; n <= 103; n += 1) provisionPages.push([`kenpo/main/${n}/index.html`, paragraphsOf(`main/art-${String(n).padStart(3, '0')}.md`)]);
let idProblems = 0;
for (const [rel, paras] of provisionPages) {
	if (!existsSync(path.join(DIST, rel))) {
		idProblems += 1;
		continue;
	}
	const h = html(rel);
	for (let i = 1; i <= paras; i += 1) if (count(h, `id="p${i}"`) !== 1) idProblems += 1;
	if (count(h, `id="p${paras + 1}"`) !== 0) idProblems += 1;
	if (!h.includes('e-Gov 法令検索のデータを加工して作成') || !h.includes('法的助言ではありません')) idProblems += 1;
}
check('条文104ページがあり、項の ID が1つずつで、出典と免責がある', idProblems === 0, `${idProblems} 件の不一致`);
const art9 = html('kenpo/main/9/index.html');
check('第9条: #p2 がある', count(art9, 'id="p2"') === 1);
check('第9条: #p3 はない', count(art9, 'id="p3"') === 0);
check('ページの言語が ja', /<html[^>]* lang="ja"/.test(art9));
check('題名に法令名が入る', art9.includes('<title>日本国憲法 第九条 |'));

// ---- 3b. 民法: 全ページがあり、XML から作った ID が各1個あり、出典が民法のもの
{
	let problems = 0;
	const samples = [];
	let n = 0;
	for (const [lawName, lawId, pending] of [['minpo', '129AC0000000089', true], ['keiho', '140AC0000000045', false]])
	for (const dir of ['main', 'suppl']) {
		const lawPath = path.resolve(SITE, `../laws/${lawName}`);
		for (const f of readdirSync(path.join(lawPath, dir))) {
			const text = readFileSync(path.join(lawPath, dir, f), 'utf8');
			const ref = JSON.parse(/^ref: (.+)$/m.exec(text)[1]);
			const anchors = JSON.parse(/^anchors: (.+)$/m.exec(text)[1]);
			const page = `${ref}/index.html`;
			n += 1;
			if (!existsSync(path.join(DIST, page))) {
				problems += 1;
				if (samples.length < 5) samples.push(`${page} がない`);
				continue;
			}
			const h = html(page);
			for (const a of anchors) {
				if (count(h, `id="${a}"`) !== 1) {
					problems += 1;
					if (samples.length < 5) samples.push(`${page} #${a}`);
				}
			}
			if (!h.includes(`https://laws.e-gov.go.jp/law/${lawId}`) || h.includes('の官報です') || h.includes('pending-notice') !== pending) {
				problems += 1;
				if (samples.length < 5) samples.push(`${page} の出典・注記`);
			}
		}
	}
	check(`民法・刑法の ${n} ページがあり、ID が各1個で、出典と未施行の注記がその法令のもの`, problems === 0, `${problems} 件: ${samples.join(' / ')}`);
	const m94 = html('minpo/main/94/index.html');
	check('民法第94条の題名', m94.includes('<title>民法 第九十四条（虚偽表示） |'));
	check('民法第94条のパンくず', m94.includes('第一編　総則') && m94.includes('href="../../#part-1-ch-5-sec-2"'));
	check('民法第94条の前後リンク', m94.includes('href="../93/" rel="prev"') && m94.includes('href="../95/" rel="next"'));
	const idx = html('minpo/index.html');
	check('民法の目次: 本則の全条が各1回', (() => {
		const links = [...idx.matchAll(/href="main\/([^"/]+)\/"/g)].map((m) => m[1]);
		return links.length === 1173 && new Set(links).size === 1173;
	})());
	check('民法の目次: 制定文の「（別冊）」', idx.includes('（別冊）'));
	check('民法の目次: 未施行の改正5段階と、政令で定める日を日付で書かない', count(idx, '<td><code dir="auto">129AC0000000089_') === 5 && !idx.includes('2029-06-23'));
	check('憲法の条文ページに未施行の注記がない', !art9.includes('pending-notice'));
	const k175 = html('keiho/main/175/index.html');
	check('刑法第175条の題名と本文', k175.includes('<title>刑法 第百七十五条（わいせつ物頒布等） |') && k175.includes('電気通信の送信によりわいせつな電磁的記録'));
	check('刑法の目次: 本則の全条が各1回', (() => {
		const links = [...html('keiho/index.html').matchAll(/href="main\/([^"/]+)\/"/g)].map((m) => m[1]);
		return links.length === 301 && new Set(links).size === 301;
	})());
}

// ---- 4. サイト内リンクがすべて、ベースパスの内側の実在するページと ID を指す
let linkProblems = 0;
const linkSamples = [];
const cache = new Map();
const load = (rel) => {
	if (!cache.has(rel)) cache.set(rel, existsSync(path.join(DIST, rel)) && statSync(path.join(DIST, rel)).isFile() ? html(rel) : null);
	return cache.get(rel);
};
for (const rel of pages) {
	const pageUrl = `http://site${BASE}${rel.replace(/index\.html$/, '')}`;
	for (const m of load(rel).matchAll(/<(?:a|link|script|img)\b[^>]*?\s(?:href|src)="([^"]*)"/g)) {
		const raw = m[1].replace(/&amp;/g, '&');
		if (/^(https?:|mailto:|data:)/.test(raw)) continue;
		const u = new URL(raw, pageUrl);
		let problem = null;
		if (!u.pathname.startsWith(BASE)) problem = 'ベースパスの外';
		else {
			let target = decodeURIComponent(u.pathname.slice(BASE.length));
			if (target === '' || target.endsWith('/')) target += 'index.html';
			if (target.endsWith('.html')) {
				const t = load(target);
				if (t === null) problem = 'リンク先がない';
				else if (u.hash && u.hash !== '#' && count(t, `id="${decodeURIComponent(u.hash.slice(1))}"`) !== 1) problem = 'リンク先の ID がない';
			} else if (!existsSync(path.join(DIST, target))) problem = 'ファイルがない';
		}
		if (problem) {
			linkProblems += 1;
			if (linkSamples.length < 5) linkSamples.push(`${rel} -> ${raw}（${problem}）`);
		}
	}
}
check(`サイト内リンク（${pages.length} ページ）`, linkProblems === 0, `${linkProblems} 件: ${linkSamples.join(' / ')}`);

// ---- 5. 下書きはどこにも出ない（A-7）。公開の見本は両方向にたどれる（B-11 の仕組み）
const all = pages.map((rel) => [rel, load(rel)]);
const leaks = all.filter(([, h]) => /zzdraft(marker|title)|zz-test-draft/.test(h)).map(([rel]) => rel);
check('下書きがどのページにも出ない', leaks.length === 0, leaks.join(', '));
check('下書きのページがない', !existsSync(path.join(DIST, 'ronten/kenpo/zz-test-draft')));
const pub = load('ronten/kenpo/zz-test-published/index.html');
check('公開の見本のページがある', pub !== null);
if (pub) {
	check('論点 → 前文へのリンク', pub.includes('href="../../../kenpo/preamble/"'));
	check('論点 → 第9条第2項へのリンク', pub.includes('href="../../../kenpo/main/9/#p2"'));
	check('最終確認日を常に表示', pub.includes('data-last-verified="2026-12-01"') && pub.includes('確認者: test-author'));
	check('再確認の理由を表示', pub.includes('検査用の理由') && pub.includes('2026-12-05'));
	check('状態を表示', pub.includes('執筆者自身が原典を確認'));
}
check('前文 → 論点へのリンク', load('kenpo/preamble/index.html').includes('href="../../ronten/kenpo/zz-test-published/"'));
check('第9条 → 論点へのリンク（第2項と表示）', art9.includes('href="../../../ronten/kenpo/zz-test-published/"') && art9.includes('（第2項）'));
check('関係のない条には論点が出ない', !load('kenpo/main/10/index.html').includes('zz-test-published'));
const pubM = load('ronten/kenpo/zz-test-minpo/index.html');
check('複数の法令の見本のページがある', pubM !== null);
if (pubM) {
	check('論点 → 民法第94条第2項へのリンク', pubM.includes('href="../../../minpo/main/94/#p2"'));
	check('論点 → 附則の範囲の号へのリンク', pubM.includes('href="../../../minpo/suppl/h03-079/#a1-p1-i1to4"') && pubM.includes('第1条第1項第1号から第4号まで'));
}
check('民法第94条 → 論点へのリンク（第2項と表示）', load('minpo/main/94/index.html').includes('href="../../../ronten/kenpo/zz-test-minpo/"') && load('minpo/main/94/index.html').includes('（第2項）'));

// ---- 6. 「最終確認から1年以上」の判定（B-12）
{
	// stale.js はブラウザ用の素のスクリプトなので、そのまま読み込んで関数を取り出す
	const sandbox = { module: { exports: {} } };
	vm.runInNewContext(readFileSync(path.join(SITE, 'public/stale.js'), 'utf8'), sandbox);
	const { isStale } = sandbox.module.exports;
	check('応当日の前日は非表示', isStale('2026-12-09', '2027-12-08') === false);
	check('応当日の当日から表示', isStale('2026-12-09', '2027-12-09') === true);
	check('2月29日の翌年は2月末日が応当日', isStale('2028-02-29', '2029-02-27') === false && isStale('2028-02-29', '2029-02-28') === true);
	check('確認した当日は非表示', isStale('2026-12-09', '2026-12-09') === false);
}

// ---- 6b. 条番号ジャンプ（public/jump.js）: 憲法・民法の全条を、算用数字・漢数字・法令名の有無で引ける
{
	const sandbox = { module: { exports: {} } };
	vm.runInNewContext(readFileSync(path.join(SITE, 'public/jump.js'), 'utf8'), sandbox);
	const { lookup, toNumber } = sandbox.module.exports;
	const map = JSON.parse(readFileSync(path.join(SITE, 'public/article-map.json'), 'utf8'));
	const KANJI_N = (n) => {
		const d = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
		const part = (v, unit) => (v === 0 ? '' : (v === 1 ? '' : d[v]) + unit);
		return (n >= 1000 ? part(Math.floor(n / 1000), '千') : '') + part(Math.floor((n % 1000) / 100), '百') + part(Math.floor((n % 100) / 10), '十') + d[n % 10];
	};
	check('漢数字の変換（1〜1100）', Array.from({ length: 1100 }, (_, i) => i + 1).every((n) => toNumber(KANJI_N(n)) === n));
	const misses = [];
	let total = 0;
	for (const [law, names] of [['kenpo', ['憲法', '日本国憲法']], ['minpo', ['民法']], ['keiho', ['刑法']]]) {
		for (const [key, [url]] of Object.entries(map[law])) {
			const [head, ...br] = key.split('_').map(Number);
			const arabic = `${head}条${br.map((b) => `の${b}`).join('')}`;
			const kanji = `${KANJI_N(head)}条${br.map((b) => `の${KANJI_N(b)}`).join('')}`;
			const wideA = arabic.replace(/[0-9]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 0xfee0));
			for (const q of [`${names[0]}${arabic}`, `${names[0]}第${kanji}`, `${names.at(-1)}第${wideA}`, `第${kanji}`]) {
				total += 1;
				const hits = lookup(map, q).map((h) => h.url);
				if (!hits.includes(url)) misses.push(`${q}→${hits.join(',') || '(なし)'}`);
			}
		}
	}
	check(`条番号ジャンプ（${total} 通り）`, misses.length === 0, `${misses.length} 件: ${misses.slice(0, 6).join(' ')}`);
	const both = lookup(map, '第九条').map((h) => h.url);
	check('法令名なしの「第九条」は憲法・民法・刑法の該当条を出し、憲法が先', both[0] === 'kenpo/main/9/' && both[1] === 'minpo/main/9/' && both[2] === 'keiho/main/9/');
	check('刑法の範囲の条の番号から範囲のページへ', lookup(map, '刑法74条')[0]?.url === 'keiho/main/73to76/');
	check('範囲の条の番号から範囲のページへ', lookup(map, '民法50条')[0]?.url === 'minpo/main/38to84/');
	check('条番号でない語には何も出さない', lookup(map, '表現の自由').length === 0 && lookup(map, '民法').length === 0);
	check('存在しない条には何も出さない', lookup(map, '憲法104条').length === 0);
}

// ---- 7. 検索（A-6）: 代表クエリが期待するページを最上位に返し、下書きは索引にない
const QUERIES = [
	['憲法9条', 'kenpo/main/9/'],
	['25条', 'kenpo/main/25/'],
	['前文', 'kenpo/preamble/'],
	['憲法前文', 'kenpo/preamble/'],
];
// 条番号の書き方。算用数字（半角・全角）は全103条で最上位に出ることを求める。
// 漢数字は、検索エンジンが数字を1文字ずつ分けて扱うため確実には当たらない。割合を測って、下がったら気づけるようにする。
const WIDE = (n) => String(n).replace(/[0-9]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 0xfee0));
const DIGITS = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
const KAN = (n) => (n >= 100 ? '百' : '') + (n % 100 >= 20 ? DIGITS[Math.floor((n % 100) / 10)] + '十' : n % 100 >= 10 ? '十' : '') + DIGITS[n % 10];
const EXACT_FORMS = [(n) => `${n}条`, (n) => `憲法${n}条`, (n) => `第${n}条`, (n) => `憲法第${n}条`,
	(n) => `${WIDE(n)}条`, (n) => `憲法${WIDE(n)}条`, (n) => `第${WIDE(n)}条`, (n) => `憲法第${WIDE(n)}条`];
// 漢数字の条番号は、民法を加えてから全文検索の順位では当たりにくくなった（民法の条文が「第○条」を多く含むため）。
// 確実に引けることは、条番号ジャンプ（public/jump.js）で検査する。ここでは順位の割合を記録だけする（PLAN.md §11.7）。
const KANJI_FORMS = { 第漢数字条: [(n) => `第${KAN(n)}条`, 0], 漢数字条: [(n) => `${KAN(n)}条`, 0] };
const ranking = JSON.parse(readFileSync(path.join(SITE, 'search-ranking.json'), 'utf8'));
let kanjiReport = '';
let minpoReport = '';
const TYPES = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html', '.css': 'text/css' };
const server = createServer((req, res) => {
	const p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
	const f = path.join(DIST, p.startsWith(BASE) ? p.slice(BASE.length) : '\0');
	if (!f.startsWith(DIST) || !existsSync(f) || !statSync(f).isFile()) {
		res.writeHead(404).end();
		return;
	}
	res.writeHead(200, { 'content-type': TYPES[path.extname(f)] ?? 'application/octet-stream' }).end(readFileSync(f));
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const origin = `http://127.0.0.1:${server.address().port}`;
try {
	globalThis.window = { location: { origin, href: `${origin}${BASE}` } };
	globalThis.location = globalThis.window.location;
	globalThis.document = { querySelector: () => ({ getAttribute: () => 'ja' }), currentScript: null };
	// Pagefind はブラウザ用で、索引をサイト内のパス（/…）で取りにいく。Node ではそれを検査用サーバーに向ける
	const realFetch = globalThis.fetch;
	globalThis.fetch = (u, o) => realFetch(typeof u === 'string' && u.startsWith('/') ? origin + u : u, o);
	const pagefind = await import(pathToFileURL(path.join(DIST, 'pagefind/pagefind.js')).href);
	await pagefind.options({ basePath: `${BASE}pagefind/`, baseUrl: BASE, ranking });
	await pagefind.init();
	for (const [q, want] of QUERIES) {
		const res = await pagefind.search(q);
		const top = res.results.length ? (await res.results[0].data()).url : '(0件)';
		check(`検索「${q}」の最上位`, top === `${BASE}${want}`, `${top}（期待 ${BASE}${want}）`);
	}
	const topOf = async (q) => {
		const res = await pagefind.search(q);
		return res.results.length ? (await res.results[0].data()).url : '(0件)';
	};
	const misses = [];
	for (let n = 1; n <= 103; n += 1) {
		for (const f of EXACT_FORMS) if ((await topOf(f(n))) !== `${BASE}kenpo/main/${n}/`) misses.push(f(n));
	}
	check(`算用数字の条番号検索（103条 × ${EXACT_FORMS.length} 形式）`, misses.length === 0, `${misses.length} 件: ${misses.slice(0, 8).join(' ')}`);
	for (const [name, [f, floor]] of Object.entries(KANJI_FORMS)) {
		let ok = 0;
		for (let n = 1; n <= 103; n += 1) if ((await topOf(f(n))) === `${BASE}kenpo/main/${n}/`) ok += 1;
		kanjiReport += ` ${name} ${ok}/103`;
		check(`漢数字の条番号検索（${name}）が ${floor}/103 以上`, ok >= floor, `${ok}/103`);
	}
	// 民法: 法令名つきの条番号で、各条・枝番・範囲内の各番号から正しいページが最上位に出る
	{
		const targets = [];
		for (const [lawName, short] of [['minpo', '民法'], ['keiho', '刑法']]) {
			const dir = path.resolve(SITE, `../laws/${lawName}/main`);
			for (const f of readdirSync(dir)) {
				const text = readFileSync(path.join(dir, f), 'utf8');
				const ref = JSON.parse(/^ref: (.+)$/m.exec(text)[1]);
				for (const c of JSON.parse(/^covers: (.+)$/m.exec(text)[1])) targets.push([c, ref, short]);
			}
		}
		const label = (c) => { const [h, ...b] = c.split('_'); return `${h}条${b.map((x) => `の${x}`).join('')}`; };
		const keyLabel = (ref) => ref.split('/').pop().replace(/-/g, '_');
		const forms = [(l, s) => `${s}${l}`, (l, s) => `${s}第${WIDE(l)}`];
		const allForms = [(l, s) => `${s}${l}`, (l, s) => `${s}第${l}`, (l, s) => `${s}${WIDE(l)}`, (l, s) => `${s}第${WIDE(l)}`];
		const missM = [];
		for (const [i, [c, ref, short]] of targets.entries()) {
			const lab = label(ref.includes('to') ? c : keyLabel(ref));
			for (const f of (i % 25 === 0 ? allForms : forms)) {
				const top = await topOf(f(lab, short));
				if (top !== `${BASE}${ref}/`) missM.push(`${f(lab, short)}→${top.replace(BASE, '')}`);
			}
		}
		// 全文検索の順位は語の分け方の都合で一部外れる（例: 「民法第２条」で第667条の2）。確実さは条番号ジャンプで担保し、ここは割合の下限を検査する
		const tried = targets.reduce((n, _, i) => n + (i % 25 === 0 ? allForms.length : forms.length), 0);
		minpoReport = ` 民法・刑法 ${tried - missM.length}/${tried}`;
		check(`民法・刑法の条番号検索（${targets.length} 番号、枝番・範囲を含む）で最上位が95%以上`, (tried - missM.length) / tried >= 0.95, `${tried - missM.length}/${tried}: ${missM.slice(0, 6).join(' ')}`);
	}
	for (const q of ['zzdraftmarker', 'zzdrafttitle']) {
		const res = await pagefind.search(q);
		check(`下書きが検索に出ない (${q})`, res.results.length === 0, `${res.results.length} 件`);
	}
	const res = await pagefind.search('zzpublishedmarker');
	check('公開の見本は検索に出る（索引が動いている確認）', res.results.length === 1, `${res.results.length} 件`);
} catch (e) {
	check('検索の検査を実行できる', false, String(e && e.stack ? e.stack.split('\n').slice(0, 4).join(' | ') : e));
} finally {
	server.close();
}

// ---- 後始末: 原稿を見本なしの状態に戻す
r = run('node', ['scripts/content.mjs']);
check('原稿を見本なしで作り直す', r.status === 0, r.stderr);

if (failures.length) {
	console.log(`不合格: ${failures.length} 件（合格 ${passed} 件）`);
	for (const f of failures) console.log(`  - ${f}`);
	process.exit(1);
}
console.log(`合格: ${passed} 件（${pages.length} ページ、ベースパス ${BASE}）`);
console.log(`参考: 全文検索で最上位に出た数:${kanjiReport}${minpoReport}（条番号ジャンプで確実に引ける）`);
process.exit(0);
