/*
 * 방문 집계 (모든 페이지). 서버: gateway/src/community/home.ts 의 POST /visit
 * - 보내는 것은 "오늘 처음 왔는지"와 "오늘 처음 연 글의 주소"뿐. 방문자 번호는 만들지도 보내지도 않는다.
 * - 오늘 셌는지는 이 브라우저(localStorage "bl-visit")에만 적고, 날이 바뀌면 새로 쓴다.
 * - 블로그 주인으로 로그인한 적이 있는 브라우저와 자동 프로그램은 세지 않는다.
 * window.blogVisit: 집계가 끝나면 풀리는 Promise (홈의 숫자가 방금 온 사람까지 포함하게)
 */
(function (root) {
  "use strict";
  const kstDay = (ms) => new Date(ms + 9 * 3600000).toISOString().slice(0, 10);

  /** 저장된 기록과 지금 날짜·글로 보낼 내용을 정한다. 보낼 것이 없으면 null. */
  function plan(raw, day, slug) {
    let v = null;
    try { v = JSON.parse(raw || "null"); } catch { /* 망가진 기록은 새로 */ }
    const same = v && v.d === day && Array.isArray(v.s);
    const seen = same ? v.s : [];
    const send = slug && !seen.includes(slug) ? slug : null;
    if (same && !send) return null;
    return { body: { first: !same, slug: send }, next: JSON.stringify({ d: day, s: send ? [...seen, send] : seen }) };
  }

  const core = { kstDay, plan };
  if (typeof module !== "undefined" && module.exports) { module.exports = core; return; }

  const cfg = root.BLOG_COMMUNITY;
  root.blogVisit = (async () => {
    if (!cfg || !cfg.endpoint) return;
    if (navigator.webdriver || /bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent)) return;
    let raw;
    try {
      if (localStorage.getItem("blog-admin") === "1") return;
      raw = localStorage.getItem("bl-visit");
    } catch { return; }   // 저장소를 막은 브라우저는 매번 새 방문자로 세게 되므로 아예 세지 않는다
    const m = location.pathname.match(/^\/posts\/([a-z0-9][a-z0-9-]{0,99})\/?$/);
    const p = plan(raw, kstDay(Date.now()), m ? m[1] : null);
    if (!p) return;
    try {
      const r = await fetch(cfg.endpoint + "/visit", { method: "POST", keepalive: true,
        headers: { "content-type": "application/json" }, body: JSON.stringify(p.body) });
      if (r.ok) localStorage.setItem("bl-visit", p.next);
    } catch { /* 집계 실패는 조용히 넘어간다 */ }
  })();
})(typeof window !== "undefined" ? window : globalThis);
