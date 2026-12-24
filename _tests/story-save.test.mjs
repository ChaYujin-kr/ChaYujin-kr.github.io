import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { createRequire } from "node:module";
const T = createRequire(import.meta.url)("../assets/js/story-save.js");

const mem = (init = {}) => {
  const m = new Map(Object.entries(init));
  return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => void m.set(k, v) };
};

test("저장: 이어 할 진행과 본 결말이 따로 남음", () => {
  const st = mem(), g = T.open(st, "a");
  g.save({ x: 1 });
  assert.deepEqual(T.open(st, "a").load(), { x: 1 });
  g.end("e1", "결말1"); g.end("e1", "결말1");
  assert.equal(g.load(), null);
  assert.deepEqual(g.ends(), [{ id: "e1", t: "결말1" }]);
  g.save({ x: 2 }); g.clear();
  assert.equal(g.load(), null);
  assert.equal(g.ends().length, 1);
  assert.equal(T.open(st, "b").load(), null);
});

test("저장: 자체 저장이 있는 게임은 상태만 맞춤", () => {
  const st = mem(), g = T.open(st, "a");
  g.sync([{ id: "d1", t: "하나" }], true);
  assert.deepEqual(T.status(T.read(st, "a"), 25), { playing: true, seen: 1, total: 25, all: false, ends: ["하나"] });
  g.sync([], false);
  assert.equal(T.status(T.read(st, "a"), 25).playing, false);
  assert.equal(T.label("결말", 1, 8), "본 결말 1/8");
  assert.equal(T.label("문제", 3, 25), "해결한 문제 3/25");
});

test("저장: 깨진 값·막힌 저장소에서도 빈 기록으로 시작", () => {
  for (const bad of ["{", "null", "[]", "3", '{"v":9}', '{"v":1,"data":"x","ends":{"a":1}}', '{"v":1,"ends":[null,{"id":1}]}'])
    assert.deepEqual({ ...T.read(mem({ "story:a": bad }), "a"), at: 0 }, { v: 1, data: null, ends: [], at: 0 });
  const blocked = T.open(null, "a");
  assert.equal(blocked.load(), null);
  assert.equal(blocked.save({}), false);
  assert.equal(blocked.works(), false);
});

test("재생: 저장된 선택을 넣고, 끝나면 직접 고름", async () => {
  const st = mem(), a = T.replay(T.open(st, "a"));
  await a.step(async () => "l"); a.sync(() => true);
  const b = T.replay(T.open(st, "a"));
  const never = () => assert.fail("다시 물으면 안 됨");
  assert.equal(b.resuming(), true);
  assert.equal(await b.step(never), "l");
  assert.equal(b.sync(never), true);
  assert.equal(b.resuming(), false);
  assert.equal(await b.step(async () => "r"), "r");
  assert.deepEqual(T.open(st, "a").load(), { log: ["l", true, "r"] });
});

test("재생: 지금 선택지에 없는 값이 나오면 거기서부터 버림", async () => {
  const st = mem(); T.open(st, "a").save({ log: ["x", "gone", "y"] });
  const r = T.replay(T.open(st, "a"));
  await r.step(null, (v) => v === "x");
  assert.equal(await r.step(async () => "new", (v) => v === "z"), "new");
  assert.equal(r.resuming(), false);
  assert.deepEqual(T.open(st, "a").load(), { log: ["x", "new"] });
});

test("목록(_data/games.yml)과 게임 페이지의 이름·결말 수가 같음", () => {
  const yml = readFileSync(new URL("../_data/games.yml", import.meta.url), "utf8");
  const list = [...yml.matchAll(/- slug: (\S+)[\s\S]*?total: (\d+)/g)].map((m) => [m[1], m[2]]);
  assert.deepEqual(list.map((x) => x[0]).sort(), readdirSync(new URL("../games/", import.meta.url)).sort());
  for (const [slug, n] of list) {
    const html = readFileSync(new URL(`../games/${slug}/index.html`, import.meta.url), "utf8");
    assert.ok(html.includes(`data-game="${slug}" data-total="${n}"`), slug);
  }
});
