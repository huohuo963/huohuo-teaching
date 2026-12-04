# -*- coding: utf-8 -*-
"""第 28/29 章圆公共件：真圆、弦、半径、切线、弧、扇形、角度弧、整数吸附。"""

CIR_CSS = r"""
  /* —— 第 28/29 章：圆、弦、切线、弧、扇形 —— */
  .cir-stage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .cir-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .cir { fill: rgba(163,84,31,.08); stroke: var(--brand); stroke-width: 2.2; }
  .cir--ghost { fill: none; stroke: #2f6f8f; stroke-width: 2; stroke-dasharray: 7 5; }
  .cir--hot { fill: rgba(163,84,31,.16); stroke-width: 3; }
  .cir--soft { fill: rgba(185,134,60,.08); stroke: var(--ochre); stroke-width: 1.8; }
  .chord { stroke: var(--brand); stroke-width: 2.2; stroke-linecap: round; }
  .chord--hot { stroke: #a33b24; stroke-width: 3; }
  .radius { stroke: #2f6f8f; stroke-width: 1.7; stroke-dasharray: 5 4; }
  .diameter { stroke: #2f6f8f; stroke-width: 2; }
  .tangent { stroke: var(--ochre); stroke-width: 2.6; stroke-linecap: round; }
  .secant { stroke: #7a6a50; stroke-width: 1.8; }
  .arc-hot { fill: none; stroke: var(--ochre); stroke-width: 4; stroke-linecap: round; }
  .arc-soft { fill: none; stroke: #b9863c; stroke-width: 3; }
  .sector { fill: rgba(185,134,60,.18); stroke: none; }
  .cdash { fill: none; stroke: #2f6f8f; stroke-width: 1.4; stroke-dasharray: 5 4; }
  .cdot { fill: var(--brand-deep); stroke: #fffdf8; stroke-width: 2; }
  .clabel { fill: #83401a; font-size: 14px; font-family: var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .clabel--sm { font-size: 12px; fill: #5f5443; font-family: var(--sans); }
  .clabel--hot { fill: #a33b24; font-weight: 600; }
  .cright { fill: none; stroke: #2f6f8f; stroke-width: 1.8; }
  .chandle { fill: transparent; cursor: move; }
  .cfade { transition: opacity .18s ease; }

  .ckeyrow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; }
  .ckey { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .ckey small { display: block; font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .ckey b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  .ckey.is-hit { border-color: var(--brand); background: #fbf5e8; box-shadow: 0 0 0 2px rgba(163,84,31,.10); }

  .cformula { margin-top: 10px; padding: 12px 14px; border: 1px solid var(--line); border-left: 3px solid var(--ochre); border-radius: 8px; background: #fffdf8; text-align: center; font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  .cformula small { display: block; margin-top: 4px; font-family: var(--sans); font-size: 12.5px; color: var(--ink3); }
  .cnote { margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .cnote b { color: var(--brand-deep); }
  .ccompare { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .ccompare th, .ccompare td { border: 1px solid var(--line); padding: 8px 10px; text-align: left; vertical-align: top; }
  .ccompare th { background: #f7efdd; font-size: 12.5px; color: var(--brand-deep); font-weight: 600; }
  .ccompare td b { color: var(--brand-deep); }
  .ccompare tr.is-hit td { background: #fbf5e8; }

  @media (max-width: 760px) {
    .cir-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .cir-stage svg { min-width: 520px; }
    .ckeyrow { grid-template-columns: repeat(2, 1fr); }
    .ccompare { font-size: 12.5px; }
  }
"""

CIR_JS = r"""
(function () {
  "use strict";
  var CI = window.CI = {};

  CI.num = function (v) { return String(v).replace("-", "−"); };
  CI.q9 = function (v) { return Math.round(v * 1e9) / 1e9; };
  CI.clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  CI.round = function (v) { return Math.round(v); };
  CI.pt = function (p) { return [Math.round(p[0]), Math.round(p[1])]; };

  CI.circle = function (parent, c, r, cls) {
    return C6.svg("circle", { cx: CI.round(c[0]), cy: CI.round(c[1]), r: CI.round(r), class: cls || "cir" }, parent);
  };
  CI.setCircle = function (el, c, r) {
    el.setAttribute("cx", CI.round(c[0]));
    el.setAttribute("cy", CI.round(c[1]));
    el.setAttribute("r", CI.round(r));
  };

  CI.dot = function (parent, p, cls, r) {
    var q = CI.pt(p);
    return C6.svg("circle", { cx: q[0], cy: q[1], r: r || 5, class: cls || "cdot" }, parent);
  };
  CI.setDot = function (el, p) {
    var q = CI.pt(p);
    el.setAttribute("cx", q[0]);
    el.setAttribute("cy", q[1]);
  };

  CI.line = function (parent, a, b, cls) {
    var p = CI.pt(a), q = CI.pt(b);
    return C6.svg("line", { x1: p[0], y1: p[1], x2: q[0], y2: q[1], class: cls || "chord" }, parent);
  };
  CI.setLine = function (el, a, b) {
    var p = CI.pt(a), q = CI.pt(b);
    el.setAttribute("x1", p[0]); el.setAttribute("y1", p[1]);
    el.setAttribute("x2", q[0]); el.setAttribute("y2", q[1]);
  };

  CI.label = function (parent, p, str, cls, anchor) {
    var q = CI.pt(p);
    var t = C6.svg("text", { x: q[0], y: q[1], class: cls || "clabel", "text-anchor": anchor || "middle" }, parent);
    t.textContent = str;
    return t;
  };
  CI.setLabel = function (el, p, str) {
    var q = CI.pt(p);
    el.setAttribute("x", q[0]);
    el.setAttribute("y", q[1]);
    if (str !== null && str !== undefined) el.textContent = str;
  };

  CI.onCircle = function (c, r, deg) {
    var a = deg * Math.PI / 180;
    return [c[0] + r * Math.cos(a), c[1] - r * Math.sin(a)];
  };
  CI.angle = function (c, p) {
    var a = Math.atan2(c[1] - p[1], p[0] - c[0]) * 180 / Math.PI;
    if (a < 0) a += 360;
    return a;
  };
  CI.snapDeg = function (deg, step) {
    var d = Math.round(deg / step) * step;
    d = ((d % 360) + 360) % 360;
    return d;
  };

  CI.arcPath = function (c, r, a0, a1) {
    var p0 = CI.onCircle(c, r, a0);
    var p1 = CI.onCircle(c, r, a1);
    var large = Math.abs(a1 - a0) > 180 ? 1 : 0;
    var sweep = a1 > a0 ? 0 : 1;
    return "M" + CI.round(p0[0]) + " " + CI.round(p0[1])
      + " A" + CI.round(r) + " " + CI.round(r) + " 0 " + large + " " + sweep
      + " " + CI.round(p1[0]) + " " + CI.round(p1[1]);
  };

  CI.sectorPath = function (c, r, a0, a1) {
    var p0 = CI.onCircle(c, r, a0);
    var p1 = CI.onCircle(c, r, a1);
    var large = Math.abs(a1 - a0) > 180 ? 1 : 0;
    var sweep = a1 > a0 ? 0 : 1;
    return "M" + CI.round(c[0]) + " " + CI.round(c[1])
      + " L" + CI.round(p0[0]) + " " + CI.round(p0[1])
      + " A" + CI.round(r) + " " + CI.round(r) + " 0 " + large + " " + sweep
      + " " + CI.round(p1[0]) + " " + CI.round(p1[1]) + " Z";
  };

  CI.rightAngle = function (parent, c, a0, a1, s, cls) {
    var u0 = [Math.cos(a0 * Math.PI / 180), -Math.sin(a0 * Math.PI / 180)];
    var u1 = [Math.cos(a1 * Math.PI / 180), -Math.sin(a1 * Math.PI / 180)];
    var p0 = [c[0] + s * u0[0], c[1] + s * u0[1]];
    var p1 = [c[0] + s * u0[0] + s * u1[0], c[1] + s * u0[1] + s * u1[1]];
    var p2 = [c[0] + s * u1[0], c[1] + s * u1[1]];
    var d = "M" + CI.round(p0[0]) + " " + CI.round(p0[1])
      + " L" + CI.round(p1[0]) + " " + CI.round(p1[1])
      + " L" + CI.round(p2[0]) + " " + CI.round(p2[1]);
    return C6.svg("path", { d: d, class: cls || "cright" }, parent);
  };

  CI.hit = function (parent, p, snap) {
    var q = CI.pt(p);
    return C6.svg("circle", {
      cx: q[0], cy: q[1], r: 16, fill: "transparent",
      "data-snap": String(snap || 1), style: "cursor:move"
    }, parent);
  };

  CI.dist = function (a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); };
  CI.mid = function (a, b) { return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; };
})();
"""
