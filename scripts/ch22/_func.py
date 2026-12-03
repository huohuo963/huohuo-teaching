# -*- coding: utf-8 -*-
"""第 22/23 章函数公共件：坐标纸、整数刻度、描点、分组淡入、表达式排版。

只读共享 geo/_base，不改动它们；坐标与刻度全部用整数。
"""

FUNC_CSS = r"""
  /* —— 第 22/23 章：函数坐标纸、表达式、对应表 —— */
  .plane-stage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .plane-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .plane .grid-line { stroke: #e8ddc8; stroke-width: 1; }
  .plane .axis { stroke: #8a7a60; stroke-width: 1.6; }
  .plane .axis-label { fill: #96886f; font-size: 11.5px; font-family: var(--sans); }
  .plane .axis-name { fill: #5f5443; font-size: 14px; font-family: var(--serif); font-style: italic; }
  .curve { fill: none; stroke: var(--brand); stroke-width: 2.4; stroke-linejoin: round; stroke-linecap: round; }
  .curve--muted { stroke: #cbb994; stroke-width: 2; }
  .curve--hot { stroke: var(--brand); stroke-width: 3.4; }
  .curve--dash { stroke: var(--ochre); stroke-width: 1.8; stroke-dasharray: 6 5; }
  .dot { fill: var(--brand); stroke: #fffdf8; stroke-width: 1.4; }
  .dot--open { fill: #fffdf8; stroke: var(--brand); stroke-width: 2; }
  .dot--soft { fill: var(--ochre); stroke: #fffdf8; stroke-width: 1.4; }
  .guide { stroke: #2f6f8f; stroke-width: 1.4; stroke-dasharray: 4 4; }
  .plane-label { fill: #83401a; font-size: 13px; font-family: var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .plane-label--sm { font-size: 11.5px; fill: #5f5443; font-family: var(--sans); }
  .fade { transition: opacity .18s ease; }

  .rep-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 12px; }
  .rep { padding: 12px; border: 1px solid var(--line); border-radius: 10px; background: #fff; cursor: pointer; text-align: left; min-height: 44px; }
  .rep:hover { border-color: var(--ochre); }
  .rep.is-on { border-color: var(--brand); background: #fbf5e8; box-shadow: 0 0 0 2px rgba(163,84,31,.10); }
  .rep h3 { margin: 0 0 8px; font-size: 12.5px; letter-spacing: .06em; color: var(--brand); }
  .rep p { margin: 0; text-align: center; font-family: var(--serif); font-size: 21px; color: var(--brand-deep); }
  .rep .y-table { margin-top: 0; }
  .rep svg { display: block; width: 100%; height: auto; }

  .y-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 14px; }
  .y-table th, .y-table td { border: 1px solid var(--line); padding: 6px 8px; text-align: center; }
  .y-table th { background: #f7efdd; font-size: 12.5px; color: var(--brand-deep); font-weight: 600; }
  .y-table td { font-family: var(--serif); font-size: 16px; }
  .y-table td.is-hot { background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }

  .scenario-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 12px; }
  .scenario { padding: 12px; border: 1px solid var(--line); border-radius: 10px; background: #fff; text-align: left; cursor: pointer; min-height: 44px; }
  .scenario:hover { border-color: var(--ochre); }
  .scenario.is-on { border-color: var(--brand); background: #fbf5e8; }
  .scenario small { display: block; font-size: 12px; color: var(--ink3); }
  .scenario b { display: block; margin-top: 6px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }

  .expr-card { margin-top: 12px; padding: 14px 16px; border: 1px solid rgba(163,84,31,.28); border-radius: 10px; background: #fbf5e8; text-align: center; font-family: var(--serif); font-size: 26px; color: var(--brand-deep); }
  .expr-card small { display: block; margin-top: 4px; font-family: var(--sans); font-size: 13px; color: var(--ink2); }
  .expr-line { font-family: var(--serif); font-size: 21px; line-height: 2; }
  .expr-line b { color: var(--brand-deep); }
  .rule-list { margin: 10px 0 0; padding-left: 20px; font-size: 13.5px; color: var(--ink2); }
  .rule-list li { margin-top: 6px; }
  .rule-list b { color: var(--brand-deep); }

  .domain-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .domain-tabs button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 16px; cursor: pointer; min-height: 42px; }
  .domain-tabs button:hover { border-color: var(--ochre); }
  .domain-tabs button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .domain-note { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .domain-note b { color: var(--brand); }

  .split-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
  .ineq-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .ineq-bar button { padding: 8px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 17px; cursor: pointer; min-height: 42px; }
  .ineq-bar button:hover { border-color: var(--ochre); }
  .ineq-bar button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .line-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .line-bar button { padding: 8px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 42px; }
  .line-bar button:hover { border-color: var(--ochre); }
  .line-bar button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }

  @media (max-width: 760px) {
    .rep-grid, .scenario-grid, .split-grid { grid-template-columns: 1fr; }
    .plane-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .plane-stage svg { min-width: 460px; }
  }
"""

FUNC_JS = r"""
(function () {
  "use strict";
  var F = window.F = {};

  F.clear = function (node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  };
  /* 负号统一成数学减号 */
  F.num = function (v) { return String(v).replace("-", "−"); };
  F.signed = function (v) {
    if (v > 0) return "＋" + v;
    if (v < 0) return "−" + Math.abs(v);
    return "";
  };

  /* 坐标纸：o = {x0,y0,ux,uy,xmin,xmax,ymin,ymax,labelStepX,labelStepY,noGrid}
     x0/y0 是原点的像素位置，ux/uy 是每单位的像素数（y 向上为正）。
     返回 {px,py,g}，像素坐标一律为整数。 */
  F.plane = function (parent, o) {
    var g = C6.svg("g", { class: "plane" }, parent);
    var ux = o.ux, uy = o.uy, x0 = o.x0, y0 = o.y0;
    var xmin = o.xmin, xmax = o.xmax, ymin = o.ymin, ymax = o.ymax;
    var x, y;
    function px(x) { return x0 + x * ux; }
    function py(y) { return y0 - y * uy; }
    if (!o.noGrid) {
      for (x = xmin; x <= xmax; x += 1) {
        if (x === 0) continue;
        C6.svg("line", { x1: px(x), y1: py(ymin), x2: px(x), y2: py(ymax), class: "grid-line" }, g);
      }
      for (y = ymin; y <= ymax; y += 1) {
        if (y === 0) continue;
        C6.svg("line", { x1: px(xmin), y1: py(y), x2: px(xmax), y2: py(y), class: "grid-line" }, g);
      }
    }
    C6.svg("line", { x1: px(xmin), y1: py(0), x2: px(xmax), y2: py(0), class: "axis" }, g);
    C6.svg("line", { x1: px(0), y1: py(ymin), x2: px(0), y2: py(ymax), class: "axis" }, g);
    var sx = o.labelStepX || 1, sy = o.labelStepY || 1;
    for (x = xmin; x <= xmax; x += sx) {
      if (x === 0) continue;
      C6.svg("text", { x: px(x), y: py(0) + 15, class: "axis-label", "text-anchor": "middle" }, g).textContent = F.num(x);
    }
    for (y = ymin; y <= ymax; y += sy) {
      if (y === 0) continue;
      C6.svg("text", { x: px(0) - 6, y: py(y) + 4, class: "axis-label", "text-anchor": "end" }, g).textContent = F.num(y);
    }
    C6.svg("text", { x: px(0) - 7, y: py(0) + 15, class: "axis-label", "text-anchor": "end" }, g).textContent = "0";
    C6.svg("text", { x: px(xmax) + 10, y: py(0) + 4, class: "axis-name" }, g).textContent = "x";
    C6.svg("text", { x: px(0) + 8, y: py(ymax) - 8, class: "axis-name" }, g).textContent = "y";
    return { g: g, px: px, py: py, x0: x0, y0: y0, ux: ux, uy: uy };
  };

  F.dot = function (parent, P, cls) {
    return C6.svg("circle", { cx: P[0], cy: P[1], r: 4.5, class: cls || "dot" }, parent);
  };
  F.openDot = function (parent, P, r) {
    return C6.svg("circle", { cx: P[0], cy: P[1], r: r || 5, class: "dot--open" }, parent);
  };
  F.seg = function (parent, A, B, cls) {
    return C6.svg("line", { x1: A[0], y1: A[1], x2: B[0], y2: B[1], class: cls || "curve" }, parent);
  };
  F.path = function (parent, list, cls) {
    var d = "", i;
    for (i = 0; i < list.length; i++) {
      d += (i ? " L" : "M") + list[i][0] + " " + list[i][1];
    }
    return C6.svg("path", { d: d, class: cls || "curve" }, parent);
  };
  F.text = function (parent, P, str, cls, anchor) {
    var lab = C6.svg("text", {
      x: P[0], y: P[1], class: cls || "plane-label", "text-anchor": anchor || "middle"
    }, parent);
    lab.textContent = str;
    return lab;
  };
  /* 滑杆：读取整数并即时回调 */
  F.range = function (id, fn) {
    var el = C6.$(id);
    if (!el) return null;
    el.addEventListener("input", function () { fn(parseInt(el.value, 10)); });
    return el;
  };
  /* 一次函数表达式 y＝kx＋b，处理 k＝±1、b＝0 */
  F.expr = function (k, b) {
    if (k === 0) return "y＝" + F.num(b);
    var kp;
    if (k === 1) kp = "x";
    else if (k === -1) kp = "−x";
    else kp = F.num(k) + "x";
    if (b === 0) return "y＝" + kp;
    return "y＝" + kp + F.signed(b);
  };
})();
"""
