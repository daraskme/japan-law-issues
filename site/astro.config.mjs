// @ts-check
import { readFileSync } from 'node:fs';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// サイドバーは scripts/content.mjs が XML の順序から生成する。
const sidebar = JSON.parse(readFileSync(new URL('./src/generated/sidebar.json', import.meta.url), 'utf8'));

// 検索の順位づけ。scripts/test.mjs も同じ値で検査する。
// termSimilarity を大きくしておかないと、「9条」で第92条などが先に出る（前方一致のため）。
const ranking = JSON.parse(readFileSync(new URL('./search-ranking.json', import.meta.url), 'utf8'));

// GitHub Pages のプロジェクトサイトは https://<ユーザー>.github.io/<リポジトリ>/ になる。
// SITE_BASE に /<リポジトリ>/ を、SITE_URL に https://<ユーザー>.github.io を渡す。
const base = process.env.SITE_BASE || '/';
const baseNoSlash = base.replace(/\/$/, '');

export default defineConfig({
	site: process.env.SITE_URL || undefined,
	base,
	trailingSlash: 'always',
	outDir: process.env.SITE_OUT_DIR || './dist',
	integrations: [
		starlight({
			title: '日本国憲法の条文と論点',
			locales: { root: { label: '日本語', lang: 'ja' } },
			sidebar,
			pagefind: { ranking },
			customCss: ['./src/styles/custom.css'],
			head: [
				{ tag: 'script', attrs: { src: `${baseNoSlash}/stale.js`, defer: true } },
				{ tag: 'script', attrs: { src: `${baseNoSlash}/jump.js`, defer: true } },
			],
		}),
	],
});
