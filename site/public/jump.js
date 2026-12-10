// 条番号から条文へ直接移動する（PLAN.md §11.7）。
// 検索窓に「民法94条」「憲法第九条」「398条の22」「第九条」などと入れると、検索結果の上に該当する条文へのリンクを出す。
// 全文検索は語を分けて数えるので、「第九条」のような条番号では目的の条が最上位に来ないことがある。その補い。
(function () {
	var LAWS = [
		{ law: 'kenpo', names: ['日本国憲法', '憲法'] },
		{ law: 'minpo', names: ['民法'] },
		{ law: 'keiho', names: ['刑法'] },
	];
	var KANJI = { 〇: 0, 一: 1, 二: 2, 三: 3, 四: 4, 五: 5, 六: 6, 七: 7, 八: 8, 九: 9 };
	var UNITS = { 十: 10, 百: 100, 千: 1000 };

	// 漢数字（一、十、二十二、三百九十八、千五十 など）か算用数字（半角・全角）を数にする。読めなければ null。
	function toNumber(s) {
		s = s.replace(/[０-９]/g, function (c) {
			return String.fromCharCode(c.charCodeAt(0) - 0xfee0);
		});
		if (/^[0-9]+$/.test(s)) return parseInt(s, 10);
		if (!/^[〇一二三四五六七八九十百千]+$/.test(s)) return null;
		var total = 0;
		var digit = null;
		for (var i = 0; i < s.length; i++) {
			var c = s.charAt(i);
			if (c in KANJI) {
				if (digit !== null) return null;
				digit = KANJI[c];
			} else {
				total += (digit === null ? 1 : digit) * UNITS[c];
				digit = null;
			}
		}
		return total + (digit || 0);
	}

	// 「民法第三百九十八条の二十二」→ { laws: ['minpo'], key: '398_22' }。条番号でなければ null。
	function parse(query) {
		var q = query.replace(/\s+/g, '');
		var laws = null;
		for (var i = 0; i < LAWS.length && !laws; i++) {
			for (var j = 0; j < LAWS[i].names.length; j++) {
				var name = LAWS[i].names[j];
				if (q.indexOf(name) === 0) {
					laws = [LAWS[i].law];
					q = q.slice(name.length);
					break;
				}
			}
		}
		var m = /^第?([0-9０-９〇一二三四五六七八九十百千]+)条((?:の[0-9０-９〇一二三四五六七八九十百千]+)*)$/.exec(q);
		if (!m) return null;
		var parts = [toNumber(m[1])];
		var branches = m[2] ? m[2].split('の').slice(1) : [];
		for (var k = 0; k < branches.length; k++) parts.push(toNumber(branches[k]));
		for (var n = 0; n < parts.length; n++) if (!parts[n]) return null;
		return { laws: laws || LAWS.map(function (l) { return l.law; }), key: parts.join('_') };
	}

	// map: { 法令: { 条番号のキー: [URL（サイト内の相対）, 題名] } }
	function lookup(map, query) {
		var p = parse(query);
		if (!p) return [];
		var out = [];
		for (var i = 0; i < p.laws.length; i++) {
			var hit = map[p.laws[i]] && map[p.laws[i]][p.key];
			if (hit) out.push({ url: hit[0], title: hit[1] });
		}
		return out;
	}

	if (typeof module === 'object' && module.exports) {
		module.exports = { toNumber: toNumber, parse: parse, lookup: lookup };
	}
	if (typeof document === 'undefined') return;

	var script = document.currentScript;
	var base = script ? script.src.replace(/jump\.js(\?.*)?$/, '') : '/';
	var mapPromise = null;
	function getMap() {
		if (!mapPromise) {
			mapPromise = fetch(base + 'article-map.json').then(function (r) {
				return r.ok ? r.json() : {};
			}).catch(function () {
				return {};
			});
		}
		return mapPromise;
	}

	function render(input) {
		var form = input.closest('.pagefind-ui__form') || input.parentElement;
		var box = form.querySelector('.jump-box');
		if (!box) {
			box = document.createElement('div');
			box.className = 'jump-box';
			box.setAttribute('aria-live', 'polite');
			var anchor = form.querySelector('.pagefind-ui__drawer');
			form.insertBefore(box, anchor || null);
		}
		getMap().then(function (map) {
			var hits = lookup(map, input.value);
			box.innerHTML = '';
			box.hidden = hits.length === 0;
			if (!hits.length) return;
			var label = document.createElement('p');
			label.className = 'jump-label';
			label.textContent = '条文へ移動';
			box.appendChild(label);
			hits.forEach(function (h) {
				var a = document.createElement('a');
				a.className = 'jump-link';
				a.href = base + h.url;
				a.textContent = h.title;
				box.appendChild(a);
			});
		});
	}

	document.addEventListener('input', function (e) {
		var t = e.target;
		if (t && t.classList && t.classList.contains('pagefind-ui__search-input')) render(t);
	});
})();
