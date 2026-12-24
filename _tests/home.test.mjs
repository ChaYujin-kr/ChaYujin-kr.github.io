import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const H = require("../assets/js/home.js"), V = require("../assets/js/visit.js");

test("stamp: 한국 시간으로 날짜와 시분초", () => {
  assert.equal(H.stamp("2026-12-24T15:03:07.123Z"), "2026.12.25 00:03:07");
  assert.equal(H.stamp("x"), "");
});
test("메모지: 기울기는 늘 같고 작게, 색은 다섯 가지 안", () => {
  for (const id of ["a", "00000000-0000-4000-8000-000000000001", ""]) {
    assert.equal(H.tilt(id), H.tilt(id));
    assert.ok(Math.abs(H.tilt(id)) <= 1.6);
  }
  assert.deepEqual([0, 4, 5, -1, "1", null].map(H.colorOf), [0, 4, 0, 0, 0, 0]);
});
test("꺾은선: 첫날은 왼쪽 끝, 오늘은 오른쪽 끝, 가장 많은 날이 맨 위", () => {
  assert.deepEqual(H.points([{ visitors: 0 }, { visitors: 5 }, { visitors: 10 }]), [{ x: 0, y: 100 }, { x: 50, y: 50 }, { x: 100, y: 0 }]);
  assert.deepEqual(H.points([{ visitors: 0 }]), [{ x: 100, y: 100 }]);
  assert.equal(H.shortDay("2026-12-05"), "12.5");
});
test("인기글: 글 정보를 붙이고 지금 없는 글은 뺀다", () => {
  const r = H.joinPopular([{ slug: "b", views: 3 }, { slug: "gone", views: 2 }], [{ url: "/posts/a/" }, { url: "/posts/b/", title: "B" }]);
  assert.deepEqual(r.map((x) => [x.slug, x.post.title]), [["b", "B"]]);
  assert.deepEqual(H.joinPopular(undefined, []), []);
});
test("방문: 하루 한 번, 글마다 하루 한 번만 보낸다", () => {
  const a = V.plan(null, "2026-12-25", null);
  assert.deepEqual(a.body, { first: true, slug: null });
  assert.equal(V.plan(a.next, "2026-12-25", null), null);
  const b = V.plan(a.next, "2026-12-25", "x");
  assert.deepEqual(b.body, { first: false, slug: "x" });
  assert.equal(V.plan(b.next, "2026-12-25", "x"), null);
  assert.deepEqual(V.plan(b.next, "2026-12-26", "x").body, { first: true, slug: "x" });
  assert.deepEqual(V.plan("망가짐", "2026-12-25", null).body, { first: true, slug: null });
  assert.equal(V.kstDay(Date.UTC(2026, 11, 24, 15)), "2026-12-25");
});
