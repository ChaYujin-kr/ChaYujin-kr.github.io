/*
 * 홈: 방문자 추이 · 인기글 · 방명록. 서버: gateway/src/community/home.ts (Cloudflare Worker + D1)
 * - 방명록은 로그인 없이 쓴다. 금지어·링크·도배는 서버가 거절하고, 이유를 그대로 보여 준다.
 * - 내가 쓴 글은 이 브라우저에 받은 삭제 열쇠(localStorage "gb-keys")로만 지운다.
 * - 블로그 주인으로 로그인하면(이 탭의 "cm-session", 댓글과 같은 로그인) 아무 글이나 지우고 금지어를 고칠 수 있다.
 * - 남이 쓴 글자는 textContent로만 그린다(innerHTML 없음, 링크 없음).
 * 순수 함수는 _tests/home.test.mjs 에서 테스트한다.
 */
(function (root) {
  "use strict";
  const MAX_BODY = 300, MAX_NAME = 20, COLORS = 5;
  const cpLen = (s) => Array.from(s).length;

  /** 한국 시간 "2026.12.25 09:03:07". 형식이 틀리면 "". */
  function stamp(iso) {
    const t = Date.parse(iso);
    if (!Number.isFinite(t)) return "";
    return new Date(t + 9 * 3600000).toISOString().slice(0, 19).replace(/-/g, ".").replace("T", " ");
  }
  /** 메모지 기울기(-1.6 ~ 1.6도). 글마다 늘 같은 값. */
  function tilt(id) {
    let h = 0;
    for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) >>> 0;
    return ((h % 33) - 16) / 10;
  }
  const colorOf = (n) => (Number.isInteger(n) && n >= 0 && n < COLORS ? n : 0);
  /** 꺾은선의 점 위치(%). 왼쪽 끝이 첫날, 오른쪽 끝이 오늘. 하루치뿐이면 오른쪽 끝에 점 하나. */
  function points(days) {
    const max = Math.max(1, ...days.map((d) => d.visitors)), last = days.length - 1;
    return days.map((d, i) => ({ x: last ? (i / last) * 100 : 100, y: 100 - (d.visitors / max) * 100 }));
  }
  /** "2026-12-05" → "12.5" */
  const shortDay = (day) => day.slice(5).split("-").map(Number).join(".");
  /** 서버의 인기글(slug)에 글 정보를 붙인다. 지금 없는 글은 뺀다. */
  function joinPopular(list, posts) {
    const by = new Map((Array.isArray(posts) ? posts : []).map((p) => [p.url.split("/")[2], p]));
    return (Array.isArray(list) ? list : []).filter((x) => x && by.has(x.slug)).map((x) => ({ ...x, post: by.get(x.slug) }));
  }

  const core = { stamp, tilt, colorOf, points, shortDay, joinPopular, cpLen };
  if (typeof module !== "undefined" && module.exports) { module.exports = core; return; }

  const cfg = root.BLOG_COMMUNITY, doc = document;
  if (!cfg || !cfg.endpoint) return;
  const track = (e, p) => { if (typeof root.blogTrack === "function") root.blogTrack(e, p || {}); };
  const store = (area) => ({
    get: (k) => { try { return root[area].getItem(k); } catch { return null; } },
    set: (k, v) => { try { root[area].setItem(k, v); } catch { /* 무시 */ } },
  });
  const local = store("localStorage"), tab = store("sessionStorage");
  function el(tag, attrs, ...kids) {
    const e = doc.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) if (v != null) e.setAttribute(k, v);
    e.append(...kids.filter((k) => k != null));
    return e;
  }
  const session = () => {
    try {
      const s = JSON.parse(tab.get("cm-session") || "null");
      return s && typeof s.token === "string" && s.exp * 1000 > Date.now() + 60000 ? s : null;
    } catch { return null; }
  };
  const isAdmin = () => { const s = session(); return !!s && s.admin === true; };
  async function api(method, path, body) {
    const s = session();
    try {
      const r = await fetch(cfg.endpoint + path, { method, body: body === undefined ? undefined : JSON.stringify(body),
        headers: { ...(body === undefined ? {} : { "content-type": "application/json" }), ...(s ? { authorization: `Bearer ${s.token}` } : {}) } });
      return { ok: r.ok, status: r.status, data: (await r.json().catch(() => null)) || {} };
    } catch { return { ok: false, status: 0, data: {} }; }
  }
  const errText = (r) => (typeof r.data.error === "string" && r.data.error.length < 200
    ? r.data.error : "지금은 처리하지 못했어요. 잠시 후 다시 시도해 주세요.");
  const slot = (id) => doc.querySelector(`#${id} .home-slot`);
  const num = (n) => Number(n || 0).toLocaleString("ko-KR");

  /* ── 방문자 추이 ── */
  function drawTrend(d) {
    const box = slot("home-trend");
    const stat = (label, n) => el("div", null, el("dt", null, label), el("dd", null, num(n)));
    box.append(el("dl", { class: "home-stats" }, stat("오늘", d.today), stat("전체", d.total)));
    if (!d.days.length) return;
    const pts = points(d.days), step = pts.length > 1 ? 100 / (pts.length - 1) : 20;
    const chart = el("div", { class: "home-chart", role: "group", "aria-label": `최근 ${d.days.length}일 방문자 수` });
    const NS = "http://www.w3.org/2000/svg", svg = doc.createElementNS(NS, "svg");
    for (const [k, v] of [["viewBox", "0 0 100 100"], ["preserveAspectRatio", "none"], ["aria-hidden", "true"]]) svg.setAttribute(k, v);
    const line = pts.map((p) => `${p.x},${p.y}`).join(" ");
    for (const [tag, cls, val] of [["polygon", "home-area", `0,100 ${line} 100,100`], ["polyline", "home-line", line]]) {
      const e = doc.createElementNS(NS, tag);
      e.setAttribute("class", cls); e.setAttribute("points", val);
      if (pts.length > 1) svg.append(e);
    }
    chart.append(svg);
    const tip = el("div", { class: "home-tip", hidden: "" });
    d.days.forEach((x, i) => {
      const p = pts[i], text = `${shortDay(x.day)} · ${num(x.visitors)}명`;
      const dot = el("span", { class: "home-dot" + (i === pts.length - 1 ? " is-today" : "") });
      dot.style.left = p.x + "%"; dot.style.top = p.y + "%";
      /* 점보다 넓은 투명 칸으로 마우스·손가락·키보드를 받는다 */
      const hit = el("button", { type: "button", class: "home-hit", "aria-label": text });
      const from = Math.max(0, p.x - step / 2);
      hit.style.left = from + "%"; hit.style.width = Math.min(100, p.x + step / 2) - from + "%";
      const show = () => {
        dot.classList.add("is-on");
        tip.textContent = text; tip.hidden = false;
        const half = tip.offsetWidth / 2, w = chart.clientWidth;
        tip.style.left = Math.min(Math.max((p.x / 100) * w, half), w - half) + "px";
        tip.style.top = p.y + "%";
      };
      const hide = () => { dot.classList.remove("is-on"); tip.hidden = true; };
      hit.addEventListener("pointerenter", show); hit.addEventListener("focus", show); hit.addEventListener("click", show);
      hit.addEventListener("pointerleave", hide); hit.addEventListener("blur", hide);
      chart.append(dot, hit);
    });
    chart.append(tip);
    box.append(chart);
    const axis = el("div", { class: "home-axis", "aria-hidden": "true" });
    if (d.days.length > 1) axis.append(el("span", null, shortDay(d.days[0].day)));
    axis.append(el("span", null, "오늘"));
    box.append(axis);
  }

  /* ── 인기글 ── */
  function drawPopular(list) {
    const ol = el("ol", { class: "home-rank" });
    for (const x of list) {
      const meta = [x.views ? `조회 ${num(x.views)}` : "", x.likes ? `좋아요 ${num(x.likes)}` : ""].filter(Boolean).join(" · ");
      ol.append(el("li", null, el("a", { href: x.post.url },
        el("span", { class: "home-rank-group" }, x.post.group ? `[${x.post.group}]` : ""),
        el("span", { class: "home-rank-title" }, x.post.title)), el("span", { class: "home-rank-meta" }, meta)));
    }
    slot("home-popular").append(list.length ? ol : el("p", { class: "home-empty" }, "아직 모인 기록이 없어요."));
  }

  async function loadTop() {
    const top = doc.getElementById("home-top");
    if (!top) return;
    await Promise.race([root.blogVisit, new Promise((r) => setTimeout(r, 1500))]);
    const [r, posts] = await Promise.all([api("GET", "/home"),
      fetch(root.BLOG_POSTS_URL).then((x) => x.json()).catch(() => [])]);
    if (!r.ok || !Array.isArray(r.data.days)) { top.remove(); return; }
    drawTrend(r.data);
    drawPopular(joinPopular(r.data.popular, posts));
  }

  /* ── 방명록 ── */
  const keys = {
    all: () => { try { const v = JSON.parse(local.get("gb-keys") || "{}"); return v && typeof v === "object" ? v : {}; } catch { return {}; } },
    add: (id, key) => local.set("gb-keys", JSON.stringify(Object.fromEntries([...Object.entries(keys.all()), [id, key]].slice(-100)))),
    drop: (id) => { const v = keys.all(); delete v[id]; local.set("gb-keys", JSON.stringify(v)); },
  };
  const wall = el("ul", { class: "gb-wall" });
  const more = el("button", { type: "button", class: "gb-more", hidden: "" }, "더 보기");
  const say = el("p", { class: "gb-say", role: "status" });
  const ownerBox = el("div", { class: "gb-owner" });
  const empty = el("p", { class: "home-empty", hidden: "" }, "첫 메모를 붙여 보세요.");
  let last = "";
  const checkEmpty = () => { empty.hidden = wall.children.length > 0; };

  function note(n) {
    const li = el("li", { class: `gb-note gb-c${colorOf(n.color)}` });
    li.style.setProperty("--tilt", tilt(n.id) + "deg");
    const foot = el("div", { class: "gb-foot" }, el("strong", null, n.name), n.owner ? el("span", { class: "gb-badge" }, "글쓴이") : null,
      el("time", { datetime: n.created_at }, stamp(n.created_at)));
    li.append(el("p", { class: "gb-body" }, n.body), foot);
    const key = keys.all()[n.id];
    if (key || isAdmin()) {
      const del = el("button", { type: "button", class: "gb-del", "aria-label": `${n.name}의 메모 지우기` }, "지우기");
      del.addEventListener("click", async () => {
        if (!root.confirm("이 메모를 지울까요?")) return;
        const r = await api("DELETE", `/guestbook/${n.id}`, key ? { key } : {});
        if (!r.ok && r.status !== 404) { say.textContent = errText(r); return; }
        keys.drop(n.id); li.remove(); checkEmpty();
      });
      li.append(del);
    }
    return li;
  }

  async function loadNotes(fresh) {
    const r = await api("GET", "/guestbook" + (!fresh && last ? `?before=${last}` : ""));
    if (!r.ok || !Array.isArray(r.data.notes)) return false;
    if (fresh) wall.replaceChildren();
    for (const n of r.data.notes) wall.append(note(n));
    if (r.data.notes.length) last = r.data.notes[r.data.notes.length - 1].id;
    more.hidden = r.data.more !== true;
    checkEmpty();
    return true;
  }

  function writeForm() {
    const name = el("input", { type: "text", class: "gb-name", maxlength: MAX_NAME, placeholder: "닉네임", "aria-label": "닉네임", autocomplete: "nickname" });
    name.value = local.get("gb-name") || "";
    const text = el("textarea", { rows: 3, placeholder: "하고 싶은 말을 남겨 주세요", "aria-label": "방명록 내용", required: "" });
    const trap = el("input", { type: "text", class: "gb-trap", name: "website", tabindex: "-1", autocomplete: "off", "aria-hidden": "true" });
    const count = el("span", { class: "gb-count" }, `0 / ${MAX_BODY}`);
    const go = el("button", { type: "submit", class: "gb-go", disabled: "" }, "붙이기");
    const f = el("form", { class: "gb-form" }, name, text, trap, el("div", { class: "gb-bar" }, count, go));
    const check = () => { const n = cpLen(text.value.trim()); count.textContent = `${n} / ${MAX_BODY}`; go.disabled = !n || n > MAX_BODY; };
    text.addEventListener("input", check);
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (go.disabled) return;
      go.disabled = true; say.textContent = "";
      const r = await api("POST", "/guestbook", { name: name.value.trim(), body: text.value.trim(), website: trap.value });
      if (!r.ok || !r.data.note) { say.textContent = errText(r); go.disabled = false; return; }
      local.set("gb-name", name.value.trim());
      if (r.data.key) keys.add(r.data.note.id, r.data.key);
      wall.prepend(note(r.data.note));
      if (!last) last = r.data.note.id;
      text.value = ""; check(); checkEmpty();
      track("guestbook_post");
    });
    return f;
  }

  /* 주인: 로그인 버튼(로그인한 적이 있는 브라우저에서만) → 금지어 설정 */
  function drawOwner() {
    ownerBox.replaceChildren();
    if (isAdmin()) {
      const area = el("textarea", { rows: 10, "aria-label": "금지어 목록", spellcheck: "false" });
      const msg = el("span", { role: "status" });
      const save = el("button", { type: "button", class: "gb-go" }, "저장");
      const d = el("details", null, el("summary", null, "금지어 설정"),
        el("p", null, "한 줄에 하나씩 적어요. 띄어쓰기나 기호를 섞어 써도 걸러요. 앞에 !를 붙이면 예외예요(예: !시발점)."), area, el("div", { class: "gb-bar" }, msg, save));
      const fill = (r) => { if (r.ok) area.value = r.data.words.join("\n"); else msg.textContent = errText(r); };
      d.addEventListener("toggle", async () => { if (d.open && !area.value) fill(await api("GET", "/guestbook/words")); });
      save.addEventListener("click", async () => {
        save.disabled = true; msg.textContent = "";
        const r = await api("POST", "/guestbook/words", { words: area.value.split("\n").map((w) => w.trim()).filter(Boolean) });
        fill(r); if (r.ok) msg.textContent = `저장했어요 (${r.data.words.length}개)`;
        save.disabled = false;
      });
      ownerBox.append(d);
    } else if (local.get("blog-admin") === "1" && cfg.googleClientId) {
      const b = el("button", { type: "button", class: "gb-more" }, "주인 로그인"), at = el("div", { class: "gb-gsi" });
      b.addEventListener("click", () => {
        b.disabled = true;
        const s = el("script", { src: "https://accounts.google.com/gsi/client" });
        s.onerror = () => { b.disabled = false; say.textContent = "Google 로그인을 불러오지 못했어요."; };
        s.onload = () => {
          const g = root.google.accounts.id;
          g.initialize({ client_id: cfg.googleClientId, ux_mode: "popup", auto_select: false, callback: async (resp) => {
            const r = await api("POST", "/session", { credential: resp && resp.credential });
            if (!r.ok || !r.data.token) { say.textContent = errText(r); return; }
            tab.set("cm-session", JSON.stringify({ token: r.data.token, exp: r.data.exp, name: r.data.name, admin: r.data.admin === true }));
            drawOwner(); last = ""; loadNotes(true);
          } });
          g.renderButton(at, { type: "standard", theme: "outline", size: "large", text: "signin_with", locale: "ko" });
          b.hidden = true;
        };
        doc.head.append(s);
      });
      ownerBox.append(b, at);
    }
  }

  async function startGuest() {
    const box = slot("home-guest");
    if (!box) return;
    if (!(await loadNotes(true))) { doc.getElementById("home-guest").remove(); return; }
    more.addEventListener("click", async () => { more.disabled = true; await loadNotes(false); more.disabled = false; });
    drawOwner();
    box.append(writeForm(), say, empty, wall, more, ownerBox);
  }

  const start = () => { loadTop(); startGuest(); };
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", start, { once: true }); else start();
})(typeof window !== "undefined" ? window : globalThis);
