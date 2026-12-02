# -*- coding: utf-8 -*-
"""第二十章共享：勾股数、三边平方、正方形拼接、网格距离与直角三角形判定。"""

PYTH_CSS = r"""
  /* —— 第 20 章：正方形拼图、三边卡、网格读数、证明高亮 —— */
  .sq-legend { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .sq-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .sq-legend i { display: inline-block; width: 13px; height: 13px; border-radius: 3px; border: 1px solid rgba(131,64,26,.25); }
  .side-cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 10px; }
  .side-card { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .side-card small { display: block; font-size: 12px; color: var(--ink3); }
  .side-card b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 22px; color: var(--brand-deep); }
  .side-card.is-hyp { border-color: var(--brand); background: #fbf5e8; }
  .pick-side { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .pick-side button { padding: 8px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 17px; cursor: pointer; min-height: 42px; }
  .pick-side button:hover { border-color: var(--ochre); }
  .pick-side button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .pick-side button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .pick-side button.is-locked { cursor: default; }
  .proof-cap { margin-top: 8px; font-size: 13.5px; color: var(--ink2); text-align: center; }
  .proof-cap b { color: var(--brand-deep); }
  .ruler-stage { margin-top: 10px; padding: 4px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .ruler-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .triple-display { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 12px; }
  .triple-display .cell { padding: 12px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .triple-display .cell small { display: block; font-size: 11.5px; color: var(--ink3); }
  .triple-display .cell b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 26px; color: var(--brand-deep); }
  .triple-display .cell.is-bad { border-color: var(--err); background: #fbeee9; }
  .triple-display .cell.is-bad b { color: var(--err); }
  .grid-hint { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .grid-hint b { color: var(--brand); }
  @media (max-width: 760px) {
    .side-cards { grid-template-columns: repeat(3, 1fr); }
    .side-card b { font-size: 18px; }
    .triple-display { grid-template-columns: repeat(3, 1fr); }
    .triple-display .cell b { font-size: 21px; }
  }
"""

PYTH_JS = r"""
(function () {
  "use strict";
  var P = window.P = {};

  /* 四组常用勾股数，图上与读数都只用整数 */
  P.triples = [
    { a: 3, b: 4, c: 5, label: "3-4-5" },
    { a: 6, b: 8, c: 10, label: "6-8-10" },
    { a: 5, b: 12, c: 13, label: "5-12-13" },
    { a: 8, b: 15, c: 17, label: "8-15-17" }
  ];

  P.rad = function (n, cls) { return R.rad(n, cls); };
  P.pow2 = function (n) { return n * n; };
  P.pts = function (list) {
    return list.map(function (p) {
      return (Math.round(p[0] * 100) / 100) + "," + (Math.round(p[1] * 100) / 100);
    }).join(" ");
  };
  P.poly = function (parent, list, attrs) {
    return C6.svg("polygon", G.attrs({ points: P.pts(list) }, attrs || {}), parent);
  };
  P.setPoly = function (el, list) { el.setAttribute("points", P.pts(list)); };

  /* 在 AB 外侧作正方形；R 是三角形第三个顶点，用来判断“外侧” */
  P.squareOnSide = function (A, B, R) {
    var v = G.sub(B, A), L = G.len(v), u = G.unit(v);
    var n = [-u[1], u[0]];
    if (G.dot(n, G.sub(R, A)) > 0) n = [-n[0], -n[1]];
    var d = G.mul(n, L);
    return [A, B, G.add(B, d), G.add(A, d)];
  };

  /* 三边平方 → 形状。返回排序后的平方与最长边在输入中的位置 */
  P.classify = function (a2, b2, c2) {
    var src = [a2, b2, c2];
    var arr = src.slice().sort(function (x, y) { return x - y; });
    var right = Math.abs(arr[0] + arr[1] - arr[2]) < 1e-9;
    var iso = arr[0] === arr[1] || arr[1] === arr[2];
    var type = right ? (iso ? "等腰直角三角形" : "直角三角形") : "不是直角三角形";
    return {
      sorted: arr,
      right: right,
      iso: iso,
      type: type,
      maxIndex: src.indexOf(arr[2]),
      smallSum: arr[0] + arr[1],
      max2: arr[2]
    };
  };

  /* 网格两点距离的平方（单位格） */
  P.dist2 = function (A, B, U) {
    var dx = (B[0] - A[0]) / U, dy = (B[1] - A[1]) / U;
    return Math.round(dx * dx + dy * dy);
  };

  /* 整数吸附手柄的落点（供页面断言与调试） */
  P.snap = function (v, step, origin) { return G.snap(v, step, origin); };
})();
"""
