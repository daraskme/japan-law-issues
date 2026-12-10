// サイトの検査（PLAN.md §6 A-6・A-7、B-8・B-10〜12 の仕組み）。
// 本番と同じ形（プロジェクトサイトのベースパスつき）で、検査用の見本を入れてビルドし、出力を調べる。
//
//   node scripts/test.mjs
//
// 見本（tests/fixtures）は dist-test にだけ入る。終わったら原稿を見本なしの状態に戻す。

import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdtempSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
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
};
const badFiles = readdirSync(path.join(FIX, 'bad')).filter((n) => n.endsWith('.md'));
check('不正な見本と期待の対応', badFiles.length === Object.keys(EXPECT).length, `${badFiles.length} / ${Object.keys(EXPECT).length}`);
for (const name of badFiles) {
	const dir = mkdtempSync(path.join(tmpdir(), 'ronten-bad-'));
	cpSync(path.join(FIX, 'bad', name), path.join(dir, name));
	const r = run('node', ['scripts/content.mjs', '--check-only'], { RONTEN_EXTRA_DIR: dir });
	rmSync(dir, { recursive: true, force: true });
	check(`不正な論点が落ちる (${name})`, r.status === 1 && r.stderr.includes(EXPECT[name] ?? '\0'), `exit=${r.status} ${r.stderr.trim().slice(0, 200)}`);
}

// ---- 2. 見本を入れて、本番と同じベースパスでビルドする
rmSync(DIST, { recursive: true, force: true });
let r = run('node', ['scripts/content.mjs'], { RONTEN_EXTRA_DIR: path.join(FIX, 'ronten') });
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

// ---- 7. 検索（A-6）: 代表クエリが期待するページを最上位に返し、下書きは索引にない
const QUERIES = [
	['憲法9条', 'kenpo/main/9/'],
	['第九条', 'kenpo/main/9/'],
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
const KANJI_FORMS = { 第漢数字条: [(n) => `第${KAN(n)}条`, 85], 漢数字条: [(n) => `${KAN(n)}条`, 60] };
const ranking = JSON.parse(readFileSync(path.join(SITE, 'search-ranking.json'), 'utf8'));
let kanjiReport = '';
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
console.log(`参考: 漢数字で最上位に出た条の数:${kanjiReport}（既知の制約。算用数字での検索を案内している）`);
process.exit(0);
