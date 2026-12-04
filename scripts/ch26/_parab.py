# -*- coding: utf-8 -*-
"""第 26 章二次函数公共件：抛物线绘图、顶点/对称轴、整数吸附、表达式排版。

只读共享 _base / _func / _frac / _rad / _eq25，不改动其它章节。
本章图上数据全部用整数；抛物线固定节点，状态只改属性与透明度。
"""

PARAB_CSS = r"""
  /* —— 第 26 章：抛物线画布、顶点、对称轴、区间底色 —— */
  .parab-stage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .parab-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .parab .grid-line { stroke: #e8ddc8; stroke-width: 1; }
  .parab .axis { stroke: #8a7a60; stroke-width: 1.6; }
  .parab .axis-label { fill: #96886f; font-size: 11.5px; font-family: var(--sans); }
  .parab .axis-name { fill: #5f5443; font-size: 14px; font-family: var(--serif); font-style: italic; }
  .pcurve { fill: none; stroke: var(--brand); stroke-width: 2.6; stroke-linejoin: round; stroke-linecap: round; }
  .pcurve--muted { stroke: #cbb994; stroke-width: 2; }
  .pcurve--hot { stroke: var(--brand); stroke-width: 3.6; }
  .pcurve--dash { stroke: var(--ochre); stroke-width: 1.8; stroke-dasharray: 6 5; }
  .pdot { fill: var(--brand); stroke: #fffdf8; stroke-width: 1.4; }
  .pdot--open { fill: #fffdf8; stroke: var(--brand); stroke-width: 2; }
  .pdot--soft { fill: var(--ochre); stroke: #fffdf8; stroke-width: 1.4; }
  .psym { stroke: #2f6f8f; stroke-width: 1.5; stroke-dasharray: 6 5; }
  .pguide { stroke: #2f6f8f; stroke-width: 1.3; stroke-dasharray: 4 4; }
  .plabel { fill: #83401a; font-size: 13px; font-family: var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .plabel--sm { font-size: 11.5px; fill: #5f5443; font-family: var(--sans); }
  .pzone { fill: rgba(47,111,143,.10); }
  .pzone--hot { fill: rgba(163,84,31,.10); }
  .fade { transition: opacity .18s ease; }

  .pkeyrow { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .pkey { flex: 1 1 120px; padding: 9px 11px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .pkey small { display: block; font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .pkey b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .pkey.is-hot { border-color: var(--brand); background: #fbf5e8; }

  .ptrans { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .ptrans .cell { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .ptrans .cell small { display: block; font-size: 11.5px; color: var(--ink3); }
  .ptrans .cell b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 17px; color: var(--brand-deep); }
  .ptrans .cell.is-hit { border-color: var(--brand); background: #fbf5e8; box-shadow: 0 0 0 2px rgba(163,84,31,.10); }

  .pnote { margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .pnote b { color: var(--brand-deep); }

  .pmethod { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  .pmethod button { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: left; cursor: pointer; min-height: 46px; font-size: 13.5px; }
  .pmethod button:hover { border-color: var(--ochre); }
  .pmethod button.is-on { border-color: var(--brand); background: #fbf5e8; }
  .pmethod b { display: block; font-family: var(--serif); font-size: 17px; color: var(--brand-deep); }
  .pmethod em { display: block; margin-top: 3px; font-style: normal; font-size: 12px; color: var(--ink2); }

  .pmini { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .pmini .mini { padding: 6px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .pmini svg { display: block; width: 100%; height: auto; }
  .pmini small { display: block; text-align: center; font-size: 11.5px; color: var(--ink3); }

  @media (max-width: 760px) {
    .parab-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .parab-stage svg { min-width: 500px; }
    .ptrans { grid-template-columns: 1fr; }
    .pmethod { grid-template-columns: 1fr; }
    .pmini { grid-template-columns: 1fr; }
  }
"""

PARAB_JS = r"""
(function () {
  "use strict";
  var P = window.P = {};

  P.num = function (v) { return String(v).replace("-", "−"); };
  P.signed = function (v) {
    if (v > 0) return "＋" + v;
    if (v < 0) return "−" + Math.abs(v);
    return "";
  };

  /* 一般式 y＝ax²＋bx＋c，系数为整数 */
  P.quad = function (a, b, c) {
    var s;
    if (a === 1) s = "x²";
    else if (a === -1) s = "−x²";
    else s = P.num(a) + "x²";
    if (b !== 0) s += (b > 0 ? "＋" : "−") + (Math.abs(b) === 1 ? "" : Math.abs(b)) + "x";
    if (c !== 0) s += (c > 0 ? "＋" : "−") + Math.abs(c);
    return "y＝" + s;
  };

  /* 顶点式 y＝a(x−h)²＋k */
  P.vertex = function (a, h, k) {
    var s;
    if (a === 1) s = "";
    else if (a === -1) s = "−";
    else s = P.num(a);
    if (h === 0) s += "x²";
    else s += "(x" + (h > 0 ? "−" + h : "＋" + Math.abs(h)) + ")²";
    if (k !== 0) s += P.signed(k);
    return "y＝" + s;
  };

  P.vertexName = function (h, k) {
    return "(" + P.num(h) + "," + P.num(k) + ")";
  };

  /* 抛物线折线：取样后在 y 窗口边界处补交点，超出部分截掉但不丢点。 */
  P.d = function (f, o) {
    var d = "", pen = false, prev = null, i, x, y, seg;
    var n = 260;
    function clipSeg(x0, y0, x1, y1) {
      var ts = [0, 1], k, t, yy, inside = [];
      if (y1 !== y0) {
        [o.ymin, o.ymax].forEach(function (yb) {
          t = (yb - y0) / (y1 - y0);
          if (t > 0 && t < 1) ts.push(t);
        });
      }
      ts.sort(function (a, b) { return a - b; });
      for (k = 0; k < ts.length; k++) {
        yy = y0 + (y1 - y0) * ts[k];
        if (yy >= o.ymin - 1e-9 && yy <= o.ymax + 1e-9) inside.push(ts[k]);
      }
      if (!inside.length) return null;
      return [
        x0 + (x1 - x0) * inside[0],
        y0 + (y1 - y0) * inside[0],
        x0 + (x1 - x0) * inside[inside.length - 1],
        y0 + (y1 - y0) * inside[inside.length - 1]
      ];
    }
    for (i = 0; i <= n; i++) {
      x = o.xmin + (o.xmax - o.xmin) * i / n;
      y = f(x);
      if (!isFinite(y)) { pen = false; prev = null; continue; }
      if (prev) {
        seg = clipSeg(prev.x, prev.y, x, y);
        if (seg) {
          if (!pen) d += " M" + (Math.round(o.px(seg[0]) * 10) / 10) + " " + (Math.round(o.py(seg[1]) * 10) / 10);
          d += " L" + (Math.round(o.px(seg[2]) * 10) / 10) + " " + (Math.round(o.py(seg[3]) * 10) / 10);
          pen = true;
        } else {
          pen = false;
        }
      }
      prev = { x: x, y: y };
    }
    return d;
  };

  P.draw = function (path, f, o) { path.setAttribute("d", P.d(f, o)); };

  P.dot = function (parent, P0, cls, r) {
    return C6.svg("circle", { cx: P0[0], cy: P0[1], r: r || 4.5, class: cls || "pdot" }, parent);
  };

  P.label = function (parent, P0, str, cls, anchor) {
    var t = C6.svg("text", {
      x: P0[0], y: P0[1], class: cls || "plabel", "text-anchor": anchor || "middle"
    }, parent);
    t.textContent = str;
    return t;
  };

  P.hit = function (parent, P0, snap) {
    return C6.svg("circle", {
      cx: P0[0], cy: P0[1], r: 15, fill: "transparent",
      "data-snap": String(snap || 1), style: "cursor:move"
    }, parent);
  };

  /* 第一象限式坐标框：x 从 xmin 到 xmax，y 从 ymin 到 ymax，
     坐标轴画在左边与下边，适合实际问题（售价、面积）。 */
  P.frame = function (parent, o) {
    var fg = C6.svg("g", { class: "parab" }, parent);
    var px = function (x) { return o.left + (x - o.xmin) * (o.right - o.left) / (o.xmax - o.xmin); };
    var py = function (y) { return o.bottom - (y - o.ymin) * (o.bottom - o.top) / (o.ymax - o.ymin); };
    var x, y;
    if (o.grid) {
      for (x = o.xmin; x <= o.xmax; x += o.stepX) {
        C6.svg("line", { x1: px(x), y1: o.top, x2: px(x), y2: o.bottom, class: "grid-line" }, fg);
      }
      for (y = o.ymin; y <= o.ymax; y += o.stepY) {
        C6.svg("line", { x1: o.left, y1: py(y), x2: o.right, y2: py(y), class: "grid-line" }, fg);
      }
    }
    C6.svg("line", { x1: o.left, y1: o.bottom, x2: o.right, y2: o.bottom, class: "axis" }, fg);
    C6.svg("line", { x1: o.left, y1: o.top, x2: o.left, y2: o.bottom, class: "axis" }, fg);
    for (x = o.xmin; x <= o.xmax; x += o.stepX) {
      C6.svg("text", { x: px(x), y: o.bottom + 15, class: "axis-label", "text-anchor": "middle" }, fg).textContent = P.num(x);
    }
    for (y = o.ymin; y <= o.ymax; y += o.stepY) {
      if (y === o.ymin) continue;
      C6.svg("text", { x: o.left - 6, y: py(y) + 4, class: "axis-label", "text-anchor": "end" }, fg).textContent = P.num(y);
    }
    C6.svg("text", { x: o.right + 10, y: o.bottom + 4, class: "axis-name" }, fg).textContent = "x";
    C6.svg("text", { x: o.left + 8, y: o.top - 6, class: "axis-name" }, fg).textContent = "y";
    return { g: fg, px: px, py: py };
  };
})();
"""
