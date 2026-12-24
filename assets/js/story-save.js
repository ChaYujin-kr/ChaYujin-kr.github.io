/*
 * 게임 진행 저장 (games/<이름>/index.html, 목록은 _tabs/games.html).
 * 사용자 데이터: 이 브라우저에만 저장(localStorage "story:<이름>"). 서버로 보내지 않는다.
 *   { v:1, data: 이어 할 진행(없으면 null), ends: [{id, t}] 본 결말(학습 게임은 해결한 문제), at: 마지막으로 한 시각 }
 * 게임 페이지: <script src="/assets/js/story-save.js" data-game="이름" data-total="결말 수" data-unit="결말"></script>
 *   → window.SG 로 저장하고, 화면 맨 위에 목록 링크·본 결말 수·처음부터 버튼을 붙인다.
 * 저장이 막혔거나 값이 깨져 있어도 게임은 처음부터 정상으로 시작한다.
 * 순수 함수는 _tests/story-save.test.mjs 에서 테스트한다.
 */
(function (root) {
  "use strict";
  const PREFIX = "story:";
  const isObj = (x) => !!x && typeof x === "object" && !Array.isArray(x);

  /** 저장된 값 읽기. 모양이 다르면 빈 기록으로 본다. */
  function read(storage, id) {
    let r = null;
    try { r = JSON.parse(storage.getItem(PREFIX + id) || "null"); } catch {}
    if (!isObj(r) || r.v !== 1) return { v: 1, data: null, ends: [], at: 0 };
    return {
      v: 1,
      data: isObj(r.data) ? r.data : null,
      ends: (Array.isArray(r.ends) ? r.ends : []).filter((e) => isObj(e) && typeof e.id === "string" && typeof e.t === "string"),
      at: Number(r.at) || 0,
    };
  }

  /** 게임 하나의 저장소. end()는 본 결말을 남기고 진행은 비운다. */
  function open(storage, id) {
    let ok = true;
    const write = (rec) => {
      try { storage.setItem(PREFIX + id, JSON.stringify({ ...rec, at: Date.now() })); ok = true; } catch { ok = false; }
      return ok;
    };
    return {
      load: () => read(storage, id).data,
      ends: () => read(storage, id).ends,
      save: (data) => write({ ...read(storage, id), data }),
      clear: () => { const r = read(storage, id); return r.data ? write({ ...r, data: null }) : ok; },
      end(endId, title) {
        const r = read(storage, id);
        if (!r.ends.some((e) => e.id === endId)) r.ends.push({ id: endId, t: title });
        return write({ ...r, data: null });
      },
      /** 자체 저장이 있는 게임: 해결한 목록과 하는 중인지만 맞춰 둔다. */
      sync: (ends, playing) => write({ v: 1, data: playing ? {} : null, ends }),
      works: () => ok,
    };
  }

  /**
   * 선택 기록 재생. 장면이 코드로 이어지는 게임은 위치를 저장할 수 없어서,
   * 고른 값을 차례로 저장해 두고 다음에 같은 값을 넣어 멈춘 곳까지 빠르게 되짚는다.
   * 기록이 지금 선택지와 맞지 않으면(게임을 고친 경우) 거기서부터 직접 고른다.
   */
  function replay(store) {
    const saved = store.load();
    const log = saved && Array.isArray(saved.log) ? saved.log.slice() : [];
    let i = 0;
    const past = (valid) => {
      if (i >= log.length) return false;
      let good = false;
      try { good = !valid || !!valid(log[i]); } catch {}
      if (!good) log.length = i;
      return good;
    };
    const add = (v) => { log.push(v); i = log.length; store.save({ log }); return v; };
    return {
      resuming: () => i < log.length,
      step: async (live, valid) => (past(valid) ? log[i++] : add(await live())),
      sync: (live, valid) => (past(valid) ? log[i++] : add(live())),
      reset() { log.length = 0; i = 0; store.clear(); },
    };
  }

  /** 목록 화면에 보일 상태. */
  function status(rec, total) {
    const seen = Math.min(rec.ends.length, total);
    return { playing: !!rec.data, seen, total, all: total > 0 && seen === total, ends: rec.ends.map((e) => e.t) };
  }

  /** "본 결말 1/8", "해결한 문제 3/25" */
  const label = (unit, seen, total) => `${unit === "결말" ? "본" : "해결한"} ${unit} ${seen}/${total}`;

  const api = { read, open, replay, status, label };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
  root.StorySave = api;

  /* ---------- 게임 페이지 ---------- */
  let storage = null;
  try { storage = root.localStorage; } catch {}
  const me = document.currentScript;
  const id = me && me.dataset.game;
  if (!id) return;
  const total = Number(me.dataset.total) || 0;
  const unit = me.dataset.unit || "결말";
  const store = open(storage, id);
  let resumed = !!store.load();
  const css = document.createElement("style");
  css.textContent = `
    .sg-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 2px 14px; box-sizing: border-box; padding: 4px max(14px, env(safe-area-inset-right, 0px)) 4px max(14px, env(safe-area-inset-left, 0px));
      font: 13px/1.5 system-ui, -apple-system, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif; color: inherit; position: relative; z-index: 6; }
    .sg-bar a, .sg-bar button { font: inherit; color: inherit; background: none; border: 0; padding: 0; min-height: 32px; display: inline-flex; align-items: center; cursor: pointer; text-decoration: underline; text-underline-offset: 3px; }
    .sg-bar a:focus-visible, .sg-bar button:focus-visible { outline: 2px solid currentColor; outline-offset: 2px; }
    .sg-bar .sg-note { margin-left: auto; }`;
  document.head.append(css);

  root.SG = Object.assign(store, {
    /** 화면 맨 위 줄. ownRestart: 게임에 처음부터 버튼이 이미 있으면 true */
    bar({ ownRestart = false } = {}) {
      const bar = document.createElement("div"); // nav 요소를 꾸미는 게임이 있어 div로 둔다
      bar.className = "sg-bar";
      bar.setAttribute("role", "navigation");
      bar.setAttribute("aria-label", "게임");
      bar.innerHTML = '<a href="/games/">← 게임 목록</a><span class="sg-note" role="status"></span><button type="button" hidden>처음부터</button>';
      const note = bar.querySelector(".sg-note"), btn = bar.querySelector("button");
      const paint = () => {
        const n = store.ends().length;
        note.textContent = !store.works() ? "이 브라우저에서는 진행이 저장되지 않습니다"
          : (resumed && store.load() ? "지난번에 이어서 · " : "") + label(unit, n, total);
        btn.hidden = ownRestart || !store.load();
      };
      let armed = 0;
      btn.onclick = () => {
        if (Date.now() < armed) { store.clear(); root.location.reload(); return; }
        armed = Date.now() + 4000;
        btn.textContent = "한 번 더 누르면 처음부터";
        setTimeout(() => { btn.textContent = "처음부터"; }, 4000);
      };
      for (const k of ["save", "clear", "end", "sync"]) { const f = store[k]; store[k] = (...a) => { const r = f(...a); if (k === "clear" || k === "end") resumed = false; paint(); return r; }; }
      if (parseFloat(getComputedStyle(document.body).paddingLeft) > 0) bar.style.paddingInline = "0"; // 본문에 이미 옆 여백이 있는 게임
      document.body.prepend(bar);
      paint();
    },
  });
})(typeof window !== "undefined" ? window : globalThis);
