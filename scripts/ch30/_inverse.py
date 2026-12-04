# -*- coding: utf-8 -*-
"""第 30 章公共样式与平滑曲线工具。"""

INV_CSS = r"""
  .inv-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
  .inv-card { border: 1px solid var(--line); border-radius: 12px; padding: 12px 13px; background: #fffdf8; }
  .inv-card h3 { margin: 0 0 6px; font: 600 16px/1.4 var(--serif); }
  .inv-card p { margin: 0 0 8px; font-size: 14px; color: var(--ink2); line-height: 1.75; }
  .inv-graph { border: 1px solid var(--line); border-radius: 12px; background: #fbf7ef; overflow: hidden; }
  .inv-graph svg { display: block; width: 100%; height: auto; touch-action: none; }
  .inv-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .inv-slider { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin: 8px 0 4px; }
  .inv-slider input[type="range"] { flex: 1 1 180px; min-width: 160px; accent-color: var(--ochre); }
  .k-badge { display: inline-flex; align-items: center; min-height: 30px; padding: 2px 10px;
    border: 1px solid var(--ochre); border-radius: 999px; background: #f7eadf;
    font: 600 14px/1 var(--mono); color: var(--ochre); }
  .inv-formula { border: 1px solid var(--line); border-radius: 12px; background: #fffdf8; padding: 14px; text-align: center; }
  .inv-formula .main { font: 600 30px/1.3 var(--serif); color: var(--ochre); }
  .inv-formula .sub { margin-top: 6px; font: 14px/1.7 var(--mono); color: var(--ink2); }
  .inv-table-wrap { overflow-x: auto; }
  .inv-table { width: 100%; border-collapse: collapse; font-size: 14px; }
  .inv-table th, .inv-table td { border: 1px solid var(--line); padding: 7px 6px; text-align: center; }
  .inv-table th { background: #f7f0e4; font-weight: 600; color: var(--ink2); }
  .inv-table tr.is-pick td { background: #f4e5d7; color: var(--ochre); font-weight: 600; }
  .inv-choice { display: flex; gap: 8px; flex-wrap: wrap; }
  .inv-choice .opt { min-height: 34px; }
  .inv-warn { margin: 8px 0 0; padding: 10px 12px; border-left: 3px solid var(--ochre);
    border-radius: 0 8px 8px 0; background: #f7eee4; color: var(--ink2); font-size: 13.5px; line-height: 1.75; }
  .inv-note { margin: 8px 0 0; font-size: 13.5px; line-height: 1.75; color: var(--ink2); }
  .qsteps { display: grid; gap: 8px; margin-top: 8px; }
  .qstep { display: none; gap: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .qstep.is-on { display: flex; }
  .qstep .qn { flex: 0 0 26px; width: 26px; height: 26px; border-radius: 50%; background: var(--ochre); color: #fffdf8; font: 600 13px/26px var(--mono); text-align: center; }
  .qstep b { font-size: 14px; }
  .qstep p { margin: 4px 0 0; font-size: 14px; line-height: 1.75; color: var(--ink2); }
  .qstep .basis { margin-top: 5px; font-size: 12.5px; color: var(--ink3); }
  .area-chip { font: 600 13px/1 var(--mono); fill: var(--ochre); }
  .area-chip.sub { fill: #2f5f52; }
  .graph-grid { stroke: #e3d8c5; stroke-width: 1; }
  .graph-axis { stroke: #7b6a52; stroke-width: 1.4; }
  .graph-tick { font: 11px var(--mono); fill: #8b7d68; text-anchor: middle; }
  .graph-label { font: 12px var(--serif); fill: #5f5240; }
  .graph-label.end { text-anchor: end; }
  .graph-curve.ghost { stroke: #9b8d78; stroke-width: 1.8; stroke-dasharray: 6 5; }
  .ghost-label { fill: #9b8d78; }
  .graph-point { fill: var(--ochre); stroke: #fffdf8; stroke-width: 2; }
  .graph-curve { fill: none; stroke: var(--ochre); stroke-width: 2.6; }
  .graph-line { fill: none; stroke: #2f5f52; stroke-width: 2; }
  .area-rect { fill: rgba(163, 84, 31, .12); stroke: var(--ochre); stroke-width: 1.4; }
  .area-tri { fill: rgba(47, 95, 82, .14); stroke: #2f5f52; stroke-width: 1.2; }
  .area-dash { stroke: #8b7d68; stroke-width: 1.1; stroke-dasharray: 5 4; }
  .scrollhint { display: none; margin: 6px 2px 0; font-size: 12px; color: var(--ink3); }
  @media (max-width: 760px) {
    .inv-grid { grid-template-columns: 1fr; }
    .inv-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .inv-wrap svg { min-width: 480px; }
    .scrollhint { display: block; }
  }
"""

INV_JS = r"""
window.INV = (function () {
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function fmt(n) { return Math.round(n * 100) / 100; }
  function smooth(pts) {
    if (!pts || pts.length < 2) return "";
    var d = "M" + fmt(pts[0][0]) + " " + fmt(pts[0][1]);
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      var c1x = p1[0] + (p2[0] - p0[0]) / 6, c1y = p1[1] + (p2[1] - p0[1]) / 6;
      var c2x = p2[0] - (p3[0] - p1[0]) / 6, c2y = p2[1] - (p3[1] - p1[1]) / 6;
      d += "C" + fmt(c1x) + " " + fmt(c1y) + " " + fmt(c2x) + " " + fmt(c2y) +
           " " + fmt(p2[0]) + " " + fmt(p2[1]);
    }
    return d;
  }
  function branch(k, x0, x1, n, px, py) {
    var pts = [];
    for (var i = 0; i <= n; i++) {
      var x = x0 + (x1 - x0) * i / n;
      pts.push([px(x), py(k / x)]);
    }
    return smooth(pts);
  }
  /* 按当前 y 窗口自适应取 x：xMin=|k|/(yMax+pad)，端点必在绘图区外；
     对数取样让靠近 y 轴（渐近线）的一段更密，固定 n 不随 k 降采样。 */
  function hyperbola(k, side, xMax, yMax, n, px, py, pad) {
    if (!k) return "";
    pad = pad == null ? 0.8 : pad;
    var xMin = Math.abs(k) / (yMax + pad);
    var ratio = xMax / xMin;
    var pts = [], i, t, x;
    for (i = 0; i <= n; i++) {
      t = i / n;
      x = side > 0 ? xMin * Math.pow(ratio, t) : -xMin * Math.pow(ratio, 1 - t);
      pts.push([px(x), py(k / x)]);
    }
    return smooth(pts);
  }
  function label(g, x, y, text, cls) {
    var t = el("text", { x: x, y: y, class: cls || "graph-label" }, g);
    t.textContent = text;
    return t;
  }
  function point(g, x, y, cls) {
    return el("circle", { cx: x, cy: y, r: 5, class: cls || "graph-point" }, g);
  }
  function steps(rootId, btnId, countId) {
    var root = document.getElementById(rootId);
    var btn = document.getElementById(btnId);
    var count = document.getElementById(countId);
    if (!root || !btn) return;
    var all = root.querySelectorAll(".qstep"), i = 0;
    function show() {
      for (var k = 0; k < all.length; k++) all[k].classList.toggle("is-on", k === i);
      if (count) count.textContent = "第 " + (i + 1) + " / " + all.length + " 步";
      btn.textContent = i >= all.length - 1 ? "已到最后一步" : "下一步";
      btn.disabled = i >= all.length - 1;
    }
    btn.addEventListener("click", function () {
      if (i < all.length - 1) { i++; show(); }
    });
    show();
  }
  return { el: el, fmt: fmt, smooth: smooth, branch: branch, hyperbola: hyperbola, label: label, point: point, steps: steps };
})();
"""
