# -*- coding: utf-8 -*-
"""第 24 章数据的分析公共件：统计图坐标、条形图、点图、箱线图与分步显示。

只读共享 _base，不改动其它章节。所有数据、刻度均为整数。
"""

STAT_CSS = r"""
  /* —— 第 24 章：统计图、点图、箱线图、拆步 —— */
  .chart-stage { margin-top: 12px; padding: 8px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .chart-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .chart-axis { stroke: #8a7a60; stroke-width: 1.5; }
  .chart-grid { stroke: #e8ddc8; stroke-width: 1; }
  .chart-bar { fill: #dcc4a0; stroke: #c2a67c; stroke-width: 1; transition: fill .15s ease; }
  .chart-bar.is-hot { fill: var(--brand); stroke: var(--brand-deep); }
  .chart-label { fill: #5f5443; font-size: 12px; font-family: var(--sans); }
  .chart-value { fill: #83401a; font-size: 12.5px; font-family: var(--serif); }
  .chart-dot { fill: var(--brand); stroke: #fffdf8; stroke-width: 1.2; transition: opacity .15s ease; }
  .chart-dot.is-soft { fill: var(--ochre); }
  .chart-guide { stroke: #2f6f8f; stroke-width: 1.4; stroke-dasharray: 4 4; }
  .chart-box { fill: rgba(163,84,31,.12); stroke: var(--brand); stroke-width: 2; }
  .chart-whisker { stroke: var(--brand); stroke-width: 2; }
  .chart-median { stroke: var(--brand-deep); stroke-width: 3.4; }
  .chart-cap { stroke: var(--brand); stroke-width: 2; }
  .chart-key { fill: #83401a; font-size: 12.5px; font-family: var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }

  .data-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .data-card { min-width: 52px; padding: 8px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; font-family: var(--serif); font-size: 20px; color: var(--ink2); transition: border-color .15s ease, background .15s ease, color .15s ease; }
  .data-card.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .data-card small { display: block; margin-top: 2px; font-family: var(--sans); font-size: 11px; color: var(--ink3); font-weight: 400; }
  .data-card.is-mid { outline: 2px dashed var(--ochre); outline-offset: 2px; }

  .step-lines { margin-top: 12px; display: grid; gap: 6px; font-family: var(--serif); font-size: 17px; line-height: 1.9; }
  .step-lines span { display: none; padding: 2px 0 2px 12px; border-left: 2px solid var(--brand); color: var(--ink); }
  .step-lines span.is-on { display: block; }
  .step-lines b { color: var(--brand-deep); }
  .step-tools { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-top: 10px; }
  .step-tools .step-count { font-size: 12.5px; color: var(--ink3); }

  .statpick { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .statpick button { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 13.5px; cursor: pointer; min-height: 44px; }
  .statpick button b { display: block; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .statpick button.is-on { border-color: var(--brand); background: #fbf5e8; }
  .statpick button:hover { border-color: var(--ochre); }

  @media (max-width: 760px) {
    .statpick { grid-template-columns: 1fr; }
    .chart-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .chart-stage svg { min-width: 420px; }
    .step-lines { font-size: 15.5px; }
  }

  @media print {
    .step-lines span { display: block; }
  }
"""

STAT_JS = r"""
(function () {
  "use strict";
  var S = window.S = {};

  S.num = function (v) { return String(v).replace("-", "−"); };
  S.clear = function (node) { while (node.firstChild) node.removeChild(node.firstChild); };
  S.fmt = function (v) {
    if (Math.abs(v - Math.round(v)) < 1e-9) return S.num(String(Math.round(v)));
    return S.num(String(v));
  };

  S.text = function (parent, x, y, str, cls, anchor) {
    var t = document.createElementNS(C6.ns, "text");
    t.setAttribute("x", x);
    t.setAttribute("y", y);
    t.setAttribute("class", cls || "chart-label");
    if (anchor) t.setAttribute("text-anchor", anchor);
    t.textContent = str;
    parent.appendChild(t);
    return t;
  };
  S.line = function (parent, x1, y1, x2, y2, cls) {
    return C6.svg("line", { x1: x1, y1: y1, x2: x2, y2: y2, class: cls || "chart-axis" }, parent);
  };
  S.rect = function (parent, x, y, w, h, cls) {
    return C6.svg("rect", { x: x, y: y, width: w, height: h, class: cls || "chart-bar" }, parent);
  };
  S.circle = function (parent, cx, cy, r, cls) {
    return C6.svg("circle", { cx: cx, cy: cy, r: r || 6, class: cls || "chart-dot" }, parent);
  };

  /* 纵轴：o = {x0,y0,y1,ymax,step}，返回 v → 像素 y 的映射。 */
  S.axis = function (parent, o) {
    var k = (o.y0 - o.y1) / o.ymax;
    var yFor = function (v) { return o.y0 - v * k; };
    S.line(parent, o.x0, o.y0, o.x0 + (o.x1 - o.x0), o.y0, "chart-axis");
    S.line(parent, o.x0, o.y0, o.x0, o.y1, "chart-axis");
    for (var v = 0; v <= o.ymax; v += o.step) {
      var y = yFor(v);
      S.line(parent, o.x0 - 4, y, o.x0, y, "chart-axis");
      S.text(parent, o.x0 - 8, y + 4, S.num(v), "chart-label", "end");
    }
    return yFor;
  };

  /* 条形图：o = {x0,x1,y0,y1,ymax,step,barW,gap,values,labels}
     返回每根条的 rect 与数值文本，便于切换高亮。 */
  S.bars = function (parent, o) {
    var yFor = S.axis(parent, o);
    var bars = [];
    for (var i = 0; i < o.values.length; i++) {
      var v = o.values[i];
      var x = o.x0 + o.gap + i * (o.barW + o.gap);
      var y = yFor(v);
      var r = S.rect(parent, x, y, o.barW, o.y0 - y, "chart-bar");
      var t = S.text(parent, x + o.barW / 2, y - 6, S.num(v), "chart-value", "middle");
      S.text(parent, x + o.barW / 2, o.y0 + 18, o.labels[i], "chart-label", "middle");
      bars.push({ rect: r, val: t });
    }
    return { bars: bars, yFor: yFor };
  };

  /* 分步显示：nodes 预置，按 upto 显示前 upto 个，不增删节点。 */
  S.reveal = function (nodes, upto) {
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].classList.toggle("is-on", i < upto);
    }
  };

  S.range = function (id, fn) {
    var el = C6.$(id);
    if (!el) return null;
    el.addEventListener("input", function () { fn(parseInt(el.value, 10)); });
    return el;
  };
})();
"""
