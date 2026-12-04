# -*- coding: utf-8 -*-
"""第 27 章旋转公共件：旋转绘图、角度弧、对应点、整数吸附拖动。

只读共享 _base / _func / _eq25 / _rad，不改动其它章节。
本章图上长度、角度全部用整数；SVG 固定节点，状态只改属性与透明度。
"""

ROT_CSS = r"""
  /* —— 第 27 章：旋转画布、对应三角形、角度弧、对称点 —— */
  .rot-stage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .rot-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .rot .grid-line { stroke: #e8ddc8; stroke-width: 1; }
  .rot .axis { stroke: #8a7a60; stroke-width: 1.6; }
  .rot .axis-label { fill: #96886f; font-size: 11.5px; font-family: var(--sans); }
  .rot .axis-name { fill: #5f5443; font-size: 14px; font-family: var(--serif); font-style: italic; }
  .rpoly { fill: rgba(163,84,31,.12); stroke: var(--brand); stroke-width: 2.2; stroke-linejoin: round; }
  .rpoly--ghost { fill: rgba(47,111,143,.08); stroke: #2f6f8f; stroke-width: 2; stroke-dasharray: 7 5; }
  .rpoly--hot { fill: rgba(163,84,31,.22); stroke-width: 3; }
  .rpoly--soft { fill: rgba(185,134,60,.10); stroke: var(--ochre); stroke-width: 1.8; }
  .rseg { stroke: var(--brand); stroke-width: 1.8; }
  .rseg--ghost { stroke: #2f6f8f; stroke-width: 1.6; stroke-dasharray: 5 4; }
  .rguide { stroke: #2f6f8f; stroke-width: 1.3; stroke-dasharray: 4 4; }
  .rarc { fill: none; stroke: var(--ochre); stroke-width: 2.2; }
  .rcenter { fill: var(--brand-deep); stroke: #fffdf8; stroke-width: 2; }
  .rlabel { fill: #83401a; font-size: 14px; font-family: var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .rlabel--sm { font-size: 12px; fill: #5f5443; font-family: var(--sans); }
  .rlabel--hot { fill: #a33b24; font-weight: 600; }
  .rfade { transition: opacity .18s ease; }

  .rot-keyrow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; }
  .rot-key { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .rot-key small { display: block; font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .rot-key b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  .rot-key.is-hit { border-color: var(--brand); background: #fbf5e8; box-shadow: 0 0 0 2px rgba(163,84,31,.10); }

  .rot-compare { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .rot-compare th, .rot-compare td { border: 1px solid var(--line); padding: 8px 10px; text-align: left; vertical-align: top; }
  .rot-compare th { background: #f7efdd; font-size: 12.5px; color: var(--brand-deep); font-weight: 600; }
  .rot-compare td b { color: var(--brand-deep); }
  .rot-compare tr.is-hit td { background: #fbf5e8; }

  .shape-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; }
  .shape-row button { padding: 9px 8px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 44px; }
  .shape-row button:hover { border-color: var(--ochre); }
  .shape-row button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .shape-row button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .shape-row button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }

  .rot-note { margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .rot-note b { color: var(--brand-deep); }
  .rot-small { margin-top: 6px; font-size: 12.5px; color: var(--ink3); }

  @media (max-width: 760px) {
    .rot-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .rot-stage svg { min-width: 520px; }
    .rot-keyrow { grid-template-columns: repeat(2, 1fr); }
    .shape-row { grid-template-columns: repeat(2, 1fr); }
    .rot-compare { font-size: 12.5px; }
  }
"""

ROT_JS = r"""
(function () {
  "use strict";
  var R = window.R = {};

  R.num = function (v) { return String(v).replace("-", "−"); };
  R.q9 = function (v) { return Math.round(v * 1e9) / 1e9; };
  R.clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  R.round = function (v) { return Math.round(v); };
  R.pt = function (p) { return [Math.round(p[0]), Math.round(p[1])]; };

  /* 屏幕坐标中的逆时针旋转（y 向下）。deg 为正表示逆时针。 */
  R.rotScreen = function (p, c, deg) {
    var a = deg * Math.PI / 180;
    var dx = p[0] - c[0], dy = p[1] - c[1];
    return [
      R.q9(c[0] + dx * Math.cos(a) + dy * Math.sin(a)),
      R.q9(c[1] - dx * Math.sin(a) + dy * Math.cos(a))
    ];
  };

  /* 数学坐标中的逆时针旋转（y 向上）。 */
  R.rotMath = function (p, c, deg) {
    var a = deg * Math.PI / 180;
    var dx = p[0] - c[0], dy = p[1] - c[1];
    return [
      R.q9(c[0] + dx * Math.cos(a) - dy * Math.sin(a)),
      R.q9(c[1] + dx * Math.sin(a) + dy * Math.cos(a))
    ];
  };

  R.polyStr = function (pts) {
    var out = [], i, p;
    for (i = 0; i < pts.length; i++) {
      p = R.pt(pts[i]);
      out.push(p[0] + "," + p[1]);
    }
    return out.join(" ");
  };

  R.polyEl = function (parent, pts, cls) {
    return C6.svg("polygon", { points: R.polyStr(pts), class: cls || "rpoly" }, parent);
  };
  R.setPoly = function (el, pts) { if (el) el.setAttribute("points", R.polyStr(pts)); };

  R.seg = function (parent, A, B, cls) {
    var a = R.pt(A), b = R.pt(B);
    return C6.svg("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], class: cls || "rseg" }, parent);
  };
  R.setSeg = function (el, A, B) {
    var a = R.pt(A), b = R.pt(B);
    el.setAttribute("x1", a[0]); el.setAttribute("y1", a[1]);
    el.setAttribute("x2", b[0]); el.setAttribute("y2", b[1]);
  };

  R.dot = function (parent, P, cls, r) {
    var p = R.pt(P);
    return C6.svg("circle", { cx: p[0], cy: p[1], r: r || 5, class: cls || "rcenter" }, parent);
  };
  R.setDot = function (el, P) {
    var p = R.pt(P);
    el.setAttribute("cx", p[0]); el.setAttribute("cy", p[1]);
  };

  R.label = function (parent, P, str, cls, anchor) {
    var p = R.pt(P);
    var t = C6.svg("text", {
      x: p[0], y: p[1], class: cls || "rlabel", "text-anchor": anchor || "middle"
    }, parent);
    t.textContent = str;
    return t;
  };
  R.setLabel = function (el, P, str) {
    var p = R.pt(P);
    el.setAttribute("x", p[0]); el.setAttribute("y", p[1]);
    if (str !== null && str !== undefined) el.textContent = str;
  };

  /* 数学角度弧：c 为屏幕圆心，r 为屏幕半径，a0、a1 为数学角（度）。 */
  R.arcPath = function (c, r, a0, a1) {
    var p0 = [c[0] + r * Math.cos(a0 * Math.PI / 180), c[1] - r * Math.sin(a0 * Math.PI / 180)];
    var p1 = [c[0] + r * Math.cos(a1 * Math.PI / 180), c[1] - r * Math.sin(a1 * Math.PI / 180)];
    var large = Math.abs(a1 - a0) > 180 ? 1 : 0;
    var sweep = a1 > a0 ? 0 : 1;
    return "M" + R.round(p0[0]) + " " + R.round(p0[1])
      + " A" + R.round(r) + " " + R.round(r) + " 0 " + large + " " + sweep
      + " " + R.round(p1[0]) + " " + R.round(p1[1]);
  };

  /* 透明拖动手柄：必须最后画，坐标取整，data-snap 为正整数。 */
  R.hit = function (parent, P, snap) {
    var p = R.pt(P);
    return C6.svg("circle", {
      cx: p[0], cy: p[1], r: 16, fill: "transparent",
      "data-snap": String(snap || 1), style: "cursor:move"
    }, parent);
  };

  R.mid = function (A, B) { return [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]; };
  R.dist = function (A, B) {
    var dx = A[0] - B[0], dy = A[1] - B[1];
    return Math.sqrt(dx * dx + dy * dy);
  };
  R.angle = function (c, p) {
    var a = Math.atan2(c[1] - p[1], p[0] - c[0]) * 180 / Math.PI;
    if (a < 0) a += 360;
    return a;
  };
  R.onCircle = function (c, r, deg) {
    var a = deg * Math.PI / 180;
    return [c[0] + r * Math.cos(a), c[1] - r * Math.sin(a)];
  };
  R.snapDeg = function (deg, step) {
    var d = Math.round(deg / step) * step;
    d = ((d % 360) + 360) % 360;
    return d;
  };
  R.dirName = function (cw, deg) {
    if (cw) return "顺时针 " + deg + "°";
    return "逆时针 " + deg + "°";
  };
})();
"""
