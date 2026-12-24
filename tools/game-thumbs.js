// 게임 썸네일: 새로 그리지 않고, 각 게임 페이지의 글꼴·색·배경·그림을 그대로 불러와 1200x630으로 찍는다.
// node tools/game-thumbs.js → assets/img/games/<slug>.jpg
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, ".."), DEST = path.join(ROOT, "assets/img/games");
const from = (slug, re) => re.exec(fs.readFileSync(path.join(ROOT, "games", slug, "index.html"), "utf8"))[0];
const poly = (n, f) => Array.from({ length: n }, (_, i) => f(i).map((v) => v.toFixed(1)).join(",")).join(" ");
/* 주가 차트: 게임의 선 그래프와 같은 모양 */
const price = () => { let v = 60, s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; return poly(150, (i) => { v += (r() - 0.5) * 16 + (i > 95 ? -2.6 : i > 60 ? 2.4 : 0.5); return [i * 8, 230 - v]; }); };

const COVERS = {
  /* 오쿨루스의 달빛, 도도 */
  "pantheon-dodo": `<style>#cv{background:radial-gradient(ellipse 40% 85% at 50% -12%,rgba(191,211,230,.34),transparent 72%),var(--bg);display:grid;place-content:center;justify-items:center;gap:62px}
    #cv h1{font:150px/1 var(--f-disp);white-space:nowrap}#cv h1 span{color:var(--gold)}#cv .b{width:168px;height:168px;display:grid;place-items:center}#cv .bird{transform:scale(3.6)}</style>
    <div class="b"><div class="bird"></div></div><h1>판테온의 <span>도도</span></h1>`,
  /* 가게 천막, 삼색 당고 */
  "red-bean-ninja": `<style>#cv{background:var(--bg)}#cv .noren{height:300px;gap:14px;padding:0 50px}#cv .noren span{font-size:120px;line-height:1;padding-bottom:36px;border-radius:0 0 18px 18px}
    #cv .trio{justify-content:center;gap:26px;margin-top:62px}#cv .trio i{width:172px;height:172px;border-width:11px}#cv .trio::before{width:170px;height:24px;border-radius:12px}</style>
    <div class="noren"><span>팥</span><span>의</span><span>인</span><span>술</span><span>影</span></div><div class="trio"><i style="background:#F5B3C2"></i><i style="background:#FBF7EE"></i><i style="background:#9CC27A"></i></div>`,
  /* 비, 붉은 제목, 주가 */
  "black-orderbook": `<style>#cv{background:repeating-linear-gradient(105deg,transparent 0 44px,#ffffff16 44px 46px,transparent 46px 122px),var(--bg)}#cv h1{position:absolute;left:80px;top:76px;font:900 176px/1 var(--f-story);white-space:nowrap}#cv em{font-style:normal;color:var(--red)}#cv svg{position:absolute;left:0;bottom:36px;width:1200px;height:300px}</style>
    <h1>검은 <em>호가창</em></h1><svg viewBox="0 0 1200 300"><path d="M0 75H1200M0 150H1200M0 225H1200" stroke="#2A2D33" stroke-width="2"/><path d="M768 0V300" stroke="#D52B1E" stroke-width="4" stroke-dasharray="10 12"/><polyline points="${price()}" fill="none" stroke="#ECE9E3" stroke-width="5" stroke-linejoin="round"/></svg>`,
  /* 빛바랜 가족사진 */
  "greenhouse-carousel": () => `<style>#cv{background:repeating-linear-gradient(90deg,#2f5d4a24 0 3px,transparent 3px 120px),var(--bg)}#cv .photo{position:absolute;left:155px;top:38px;width:890px;max-width:none;height:556px}</style>` + from("greenhouse-carousel", /<svg class="photo"[\s\S]*?<\/svg>/),
  /* 반으로 가른 명주 */
  "half-bolt-silk": `<style>#cv{background:var(--bg);display:grid;place-content:center;justify-items:center;gap:74px}#cv .title{font-size:176px;white-space:nowrap}#cv .bolts{height:210px;gap:52px}#cv .bolt{height:204px;flex:0 0 480px}#cv .bolt::after{width:6px}#cv .l::after{left:36px}#cv .r::after{right:36px}</style>
    <div class="title">명주 반 필</div><div class="bolts"><div class="bolt l"></div><div class="bolt r"></div></div>`,
  /* 위조 방지 무늬, 맥놀이, 도장 */
  "consent-stack": `<style>#cv{background:repeating-radial-gradient(circle at 0 0,transparent 0 24px,rgba(20,38,59,.1) 24px 26px),repeating-radial-gradient(circle at 100% 0,transparent 0 26px,rgba(20,38,59,.1) 26px 28px),var(--paper);color:var(--ink)}#cv h1{position:absolute;left:88px;top:96px;margin:0;font:700 158px/1.1 var(--font-read);letter-spacing:.14em;white-space:nowrap}#cv svg{position:absolute;left:88px;top:352px}#cv .seal{position:absolute;right:92px;top:330px;width:208px;height:208px;border-width:7px;font-size:78px;letter-spacing:.04em;font-family:var(--font-read);font-weight:700}</style>
    <h1>동의 스택</h1><svg width="740" height="170"><polyline points="${poly(1481, (i) => [i / 2, 85 + 80 * Math.cos((Math.PI * 3 * i) / 1480) * Math.sin((2 * Math.PI * 46 * i) / 1480)])}" fill="none" stroke="#14263B" stroke-width="3.4"/></svg><div class="seal">동의</div>`,
  /* 게임 속 당직 부엉이 */
  "night-duty": () => `<style>#cv{background:var(--bg,#21132b)}#cv h1{position:absolute;left:84px;top:128px;font-size:170px;line-height:1.1;white-space:nowrap}#cv #owl{position:absolute;right:60px;bottom:0;width:430px;margin:0}</style><h1>새벽<br>당직</h1>` + from("night-duty", /<svg id="owl"[\s\S]*?<\/svg>/),
  /* 제목과 25칸 문제판 */
  murphy: `<style>#cv{background:var(--bg);display:grid;grid-template-columns:1fr 470px;align-items:center;gap:40px;padding:0 70px}#cv h1{font-size:150px;line-height:1.12;margin:0}#cv .h{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}#cv .h i{aspect-ratio:1;border-radius:12px}</style>
    <h1>머피의<br>법칙</h1><div class="h">${Array.from({ length: 25 }, (_, i) => `<i style="background:${{ 0: "#4fc1c6", 1: "#f7e463", 2: "#3b4fd8", 3: "#f7e463", 5: "#4fc1c6", 6: "#f7e463", 7: "#e8452c" }[i] || "#1d2a66"}"></i>`).join("")}</div>`,
};

(async () => {
  fs.mkdirSync(DEST, { recursive: true });
  const proxy = process.env.HTTPS_PROXY && { server: process.env.HTTPS_PROXY };
  const b = await chromium.launch({ proxy: proxy || undefined });
  const ctx = await b.newContext({ viewport: { width: 1200, height: 630 }, reducedMotion: "reduce", colorScheme: "light", ignoreHTTPSErrors: !!proxy });
  await ctx.route("http://games.local/**", (r) => { const f = path.join(ROOT, new URL(r.request().url()).pathname); return fs.existsSync(f) ? r.fulfill({ path: f }) : r.abort(); });
  const shot = (p, name) => p.screenshot({ path: path.join(DEST, name + ".jpg"), type: "jpeg", quality: 86 });
  await Promise.all(Object.entries(COVERS).map(async ([slug, html]) => {
    const p = await ctx.newPage();
    await p.goto(`http://games.local/games/${slug}/index.html`);
    await p.evaluate(async (h) => {
      document.querySelectorAll("svg").forEach((s) => s.remove()); // 같은 id의 그러데이션·클립이 겹치지 않게
      document.head.insertAdjacentHTML("beforeend", "<style>body>*:not(#cv){display:none!important}#cv{position:fixed;inset:0;z-index:99;overflow:hidden;box-sizing:border-box;margin:0}#cv h1{margin:0}</style>");
      document.body.insertAdjacentHTML("beforeend", `<div id="cv">${h}</div>`);
      await new Promise((r) => setTimeout(r, 300));
      await document.fonts.ready;
    }, typeof html === "function" ? html() : html);
    await p.waitForTimeout(700);
    await shot(p, slug);
  }));
  await b.close();
})();
