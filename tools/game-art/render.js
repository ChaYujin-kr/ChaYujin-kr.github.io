// out/*.svg → assets/img/games/<slug>.jpg (1200x630), 묶음 표지 두 장(스토리 6칸, 학습 2칸)
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
const OUT = path.join(__dirname, "out"), DEST = path.join(__dirname, "../../assets/img/games");
const SETS = { "story-games": [["pantheon-dodo", "red-bean-ninja", "black-orderbook", "greenhouse-carousel", "half-bolt-silk", "consent-stack"], 3], "learning-games": [["night-duty", "murphy"], 2] };
(async () => {
  fs.mkdirSync(DEST, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const uri = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString("base64");
  const shot = (name) => p.screenshot({ path: path.join(DEST, name + ".jpg"), type: "jpeg", quality: 82 });
  for (const f of fs.readdirSync(OUT).filter((x) => x.endsWith(".svg"))) {
    await p.setContent(`<style>*{margin:0}svg{display:block}</style>` + fs.readFileSync(path.join(OUT, f), "utf8"));
    await shot(f.slice(0, -4));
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
