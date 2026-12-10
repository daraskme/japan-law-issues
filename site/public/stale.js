// 論点の「最終確認から1年以上」の表示。
// 静的サイトはビルド後に表示が変わらないので、閲覧した日で判定する（PLAN.md §4）。
(function () {
	// 最終確認日の12か月後の応当日。応当日がない月（2月29日の翌年）は、その月の末日。
	function anniversary(lastVerified) {
		var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(lastVerified);
		if (!m) return null;
		var y = Number(m[1]) + 1;
		var mo = Number(m[2]);
		var lastDay = new Date(Date.UTC(y, mo, 0)).getUTCDate();
		var d = Math.min(Number(m[3]), lastDay);
		return y + '-' + String(mo).padStart(2, '0') + '-' + String(d).padStart(2, '0');
	}

	// lastVerified, today はどちらも 'YYYY-MM-DD'。応当日の当日から true。
	function isStale(lastVerified, today) {
		var a = anniversary(lastVerified);
		return a !== null && today >= a;
	}

	if (typeof module === 'object' && module.exports) {
		module.exports = { isStale: isStale, anniversary: anniversary };
	}
	if (typeof document === 'undefined') return;

	function apply() {
		var now = new Date();
		var today = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
		document.querySelectorAll('[data-last-verified]').forEach(function (el) {
			var notice = el.parentElement && el.parentElement.querySelector('.stale-notice');
			if (notice && isStale(el.getAttribute('data-last-verified'), today)) notice.hidden = false;
		});
	}
	if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply);
	else apply();
})();
