# -*- coding: utf-8 -*-
"""第二十一章共享：平行四边形作图、平行箭头、等边刻度、等角弧。"""

QUAD_CSS = r"""
  /* —— 第 21 章：判定钥匙、条件牌、对照图 —— */
  .quad-modes { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .quad-modes button { padding: 8px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 40px; text-align: left; }
  .quad-modes button:hover { border-color: var(--ochre); }
  .quad-modes button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .quad-cond { margin-top: 12px; padding: 10px 14px; border: 1px solid var(--line); border-radius: 8px; background: #fbf5e8; font-family: var(--serif); font-size: 19px; text-align: center; color: var(--ink); }
  .quad-cond b { color: var(--brand-deep); }
  .quad-hint { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .quad-hint b { color: var(--brand); }
  .quad-pairbar { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .quad-pairbar button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 40px; }
  .quad-pairbar button:hover { border-color: var(--ochre); }
  .quad-pairbar button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .quad-note { margin-top: 10px; padding: 12px 14px; border-radius: 8px; background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .quad-note b { color: var(--brand-deep); }
  .quad-legend { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .quad-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .quad-legend i { display: inline-block; width: 16px; height: 3px; border-radius: 2px; background: #2f6f8f; }
  .quad-legend i.tick { width: 10px; height: 10px; background: none; border-left: 2px solid #a3541f; border-top: 2px solid #a3541f; transform: rotate(45deg); }
  @media (max-width: 760px) {
    .quad-modes button { font-size: 12.5px; padding: 7px 10px; }
    .quad-cond { font-size: 16px; }
    .quad-note { font-size: 13px; }
  }
"""

QUAD_JS = r"""
(function () {
  "use strict";
  var Q = window.Q = {};
  Q.pts = function (list) {
    return list.map(function (p) {
      return (Math.round(p[0] * 100) / 100) + "," + (Math.round(p[1] * 100) / 100);
    }).join(" ");
  };
  Q.poly = function (parent, list, attrs) {
    return C6.svg("polygon", G.attrs({ points: Q.pts(list) }, attrs || {}), parent);
  };
  Q.setPoly = function (el, list) { el.setAttribute("points", Q.pts(list)); };
  Q.clear = function (node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  };

  /* 等边刻度：在 AB 中点画 n 道短横线 */
  Q.tick = function (parent, A, B, n, color) {
    var u = G.unit(G.sub(B, A)), m = G.mid(A, B), nn = [-u[1], u[0]];
    var gap = 6;
    for (var i = 0; i < n; i++) {
      var off = (i - (n - 1) / 2) * gap;
      var c = [m[0] + u[0] * off, m[1] + u[1] * off];
      G.line(parent,
        [c[0] - nn[0] * 6, c[1] - nn[1] * 6],
        [c[0] + nn[0] * 6, c[1] + nn[1] * 6],
        { stroke: color || "#a3541f", "stroke-width": 2.4 });
    }
  };

  /* 平行箭头：在 AB 中点画 n 个同向箭头 */
  Q.arrow = function (parent, A, B, n, color) {
    var u = G.unit(G.sub(B, A)), m = G.mid(A, B), nn = [-u[1], u[0]];
    var gap = 9, s = 8, w = 5;
    for (var i = 0; i < n; i++) {
      var off = (i - (n - 1) / 2) * gap;
      var tip = [m[0] + u[0] * off, m[1] + u[1] * off];
      var b1 = [tip[0] - u[0] * s + nn[0] * w, tip[1] - u[1] * s + nn[1] * w];
      var b2 = [tip[0] - u[0] * s - nn[0] * w, tip[1] - u[1] * s - nn[1] * w];
      G.line(parent, tip, b1, { stroke: color || "#2f6f8f", "stroke-width": 2.2 });
      G.line(parent, tip, b2, { stroke: color || "#2f6f8f", "stroke-width": 2.2 });
    }
  };

  /* 等角弧：在顶点 V 画 n 道弧（n=1 单弧，n=2 双弧） */
  Q.angleArc = function (parent, V, P, Q, r, n, color) {
    var c = color || "#4f6b3a";
    C6.svg("path", { d: G.arc(V, P, Q, r), fill: "none", stroke: c, "stroke-width": 1.8 }, parent);
    if (n > 1) {
      C6.svg("path", { d: G.arc(V, P, Q, r + 5), fill: "none", stroke: c, "stroke-width": 1.8 }, parent);
    }
  };
})();
"""
