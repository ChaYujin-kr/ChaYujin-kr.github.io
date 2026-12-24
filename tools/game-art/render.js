// out/*.svg → assets/img/games/<slug>.jpg (1200x630), 묶음 표지 두 장(스토리 6칸, 학습 2칸)
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
const OUT = path.join(__dirname, "out"), DEST = path.join(__dirname, "../../assets/img/games");
const SETS = { "story-games": [["pantheon-dodo", "red-bean-ninja", "black-orderbook", "greenhouse-carousel", "half-bolt-silk", "consent-stack"], 3], "learning-games": [["night-duty", "murphy"], 2] };
const GAMES = path.join(__dirname, "../../games");
/* 그림을 새로 그리지 않고 게임 화면에 원래 있던 요소로 만드는 표지. 글꼴은 `npm i @fontsource/jua @fontsource/noto-sans-kr` 한 폴더를 FONTS로 넘긴다. */
const font = (pkg, w) => { const d = path.join(process.env.FONTS || "", "node_modules/@fontsource", pkg); return process.env.FONTS ? fs.readFileSync(path.join(d, w + ".css"), "utf8").replace(/url\(\.\/(files\/[^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${fs.existsSync(path.join(d, f)) ? fs.readFileSync(path.join(d, f)).toString("base64") : ""})`) : ""; };
const COVERS = {
  /* 가게 천막과 삼색 당고 */
  "red-bean-ninja": () => `<style>${font("jua", 400)}body{background:#F3ECE6;font-family:Jua}
    .n{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;padding:0 50px;height:290px}.n span{background:#7A2E2A;border-radius:0 0 22px 22px;display:grid;place-items:end center;padding-bottom:34px;color:#FBF7EE;font-size:104px;line-height:1}.n span:nth-child(odd){height:88%}
    .d{display:flex;align-items:center;justify-content:center;margin-top:54px;padding-left:150px}.d i{width:190px;height:190px;border-radius:50%;border:12px solid #2B1D1F;margin-right:-4px}.d::after{content:"";width:240px;height:24px;background:#D49B3A;border-radius:12px}</style>
    <div class="n"><span>팥</span><span>의</span><span>인</span><span>술</span><span>影</span></div><div class="d"><i style="background:#F5B3C2"></i><i style="background:#FBF7EE"></i><i style="background:#9CC27A"></i></div>`,
  /* 게임 속 빛바랜 가족사진 그대로 */
  "greenhouse-carousel": () => `<style>body{background:#EBF0EA}.r{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#2F5D4A2e 0 3px,transparent 3px 120px)}svg{position:absolute;left:155px;top:38px;width:890px;height:556px;transform:rotate(-1.6deg);box-shadow:0 16px 44px #0004}</style><div class="r"></div>` + /const PHOTO = `([\s\S]*?)`/.exec(fs.readFileSync(path.join(GAMES, "greenhouse-carousel/index.html"), "utf8"))[1],
  /* 그림 없이 제목과 25칸 문제판 */
  "murphy": () => `<style>${font("noto-sans-kr", 700)}body{background:#0b1433;color:#eef1ff;font-family:"Noto Sans KR";display:grid;grid-template-columns:1fr 470px;align-items:center;gap:40px;padding:0 70px;box-sizing:border-box;height:630px}h1{font-size:118px;line-height:1.15;letter-spacing:-4px}
    .h{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.h i{aspect-ratio:1;border-radius:12px;background:#1d2a66}</style><h1>머피의<br>법칙</h1><div class="h">${Array.from({ length: 25 }, (_, i) => `<i style="background:${{ 0: "#4fc1c6", 1: "#f7e463", 2: "#3b4fd8", 3: "#f7e463", 5: "#4fc1c6", 6: "#f7e463", 7: "#e8452c" }[i] || "#1d2a66"}"></i>`).join("")}</div>`,
};
(async () => {
  fs.mkdirSync(DEST, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const uri = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString("base64");
  const shot = (name) => p.screenshot({ path: path.join(DEST, name + ".jpg"), type: "jpeg", quality: 82 });
  for (const f of fs.readdirSync(OUT).filter((x) => x.endsWith(".svg"))) {
    await p.setContent(`<style>*{margin:0}svg{display:block}</style>` + fs.readFileSync(path.join(OUT, f), "utf8"));
    await shot(f.slice(0, -4));
  }
  for (const [name, html] of Object.entries(COVERS)) {
    await p.setContent("<style>*{margin:0}</style>" + html());
    await p.evaluate(() => document.fonts.ready);
    await shot(name);
  }
  /* 게임 속 장면 */
  fs.mkdirSync(path.join(DEST, "scenes"), { recursive: true });
  await p.setViewportSize({ width: 1200, height: 480 });
  for (const f of fs.readdirSync(path.join(OUT, "scenes"))) {
    await p.setContent(`<style>*{margin:0}svg{display:block}</style>` + fs.readFileSync(path.join(OUT, "scenes", f), "utf8"));
    await shot("scenes/" + f.slice(0, -4));
  }
  await p.setViewportSize({ width: 1200, height: 630 });
  for (const [name, [list, n]] of Object.entries(SETS)) {
    await p.setContent(`<style>*{margin:0}body{display:grid;grid-template-columns:repeat(${n},1fr);gap:8px;height:630px;background:#fff;grid-auto-rows:1fr}img{width:100%;height:100%;object-fit:cover;min-height:0}</style>` + list.map((s) => `<img src="${uri(path.join(DEST, s + ".jpg"), "image/jpeg")}">`).join(""));
    await shot(name);
  }
  await b.close();
})();
