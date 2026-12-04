# -*- coding: utf-8 -*-
"""第 31 章相似公共样式与几何绘图工具。"""

SIM_CSS = r"""
  .sim-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
  .sim-card { border: 1px solid var(--line); border-radius: 12px; padding: 12px 13px; background: #fffdf8; }
  .sim-card h3 { margin: 0 0 6px; font: 600 16px/1.4 var(--serif); }
  .sim-card p { margin: 0 0 8px; font-size: 14px; color: var(--ink2); line-height: 1.75; }
  .sim-stage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .sim-stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .sim-tri { fill: rgba(163,84,31,.12); stroke: var(--brand); stroke-width: 2.2; stroke-linejoin: round; }
  .sim-tri--ghost { fill: rgba(47,111,143,.10); stroke: #2f6f8f; stroke-width: 2; stroke-dasharray: 6 5; }
  .sim-tri--soft { fill: rgba(185,134,60,.10); stroke: var(--ochre); stroke-width: 1.8; }
  .sim-tri--line { fill: none; stroke: #2f6f8f; stroke-width: 2.4; stroke-dasharray: 7 5; }
  .sim-side { fill: #83401a; font: 600 12.5px var(--mono); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .sim-side--alt { fill: #2f6f8f; }
  .sim-side--big { font-size: 14px; fill: var(--brand-deep); }
  .sim-vertex { fill: #5f5443; font: 600 14px var(--serif); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; }
  .sim-arc { fill: none; stroke: #2f6f8f; stroke-width: 1.7; }
  .sim-arc--brand { stroke: var(--brand); }
  .sim-arc-txt { fill: #2f6f8f; font: 600 11.5px var(--mono); }
  .sim-dot { fill: var(--brand); stroke: #fffdf8; stroke-width: 1.6; }
  .sim-dot--alt { fill: #2f6f8f; }
  .sim-dot--soft { fill: var(--ochre); }
  .sim-ray { stroke: #9b8d78; stroke-width: 1.2; stroke-dasharray: 5 4; }
  .sim-ray--brand { stroke: var(--brand); stroke-width: 1.5; stroke-dasharray: 6 5; }
  .sim-seg { stroke: #2f6f8f; stroke-width: 2; }
  .sim-seg--brand { stroke: var(--brand); }
  .sim-seg--dash { stroke: #8b7d68; stroke-width: 1.2; stroke-dasharray: 5 4; }
  .sim-grid-line { stroke: #e8ddc8; stroke-width: 1; }
  .sim-height { stroke: #2f6f8f; stroke-width: 1.5; stroke-dasharray: 5 4; }
  .sim-right { fill: none; stroke: #2f6f8f; stroke-width: 1.4; }
  .sim-ground { stroke: #7b6a52; stroke-width: 1.6; }
  .sim-shadow { stroke: #b9863c; stroke-width: 5; stroke-linecap: round; opacity: .55; }
  .sim-sun { stroke: #cd6a2e; stroke-width: 1.8; stroke-dasharray: 7 5; }
  .sim-mirror { stroke: #2f6f8f; stroke-width: 4; stroke-linecap: round; }
  .sim-ratio { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .sim-ratio th, .sim-ratio td { border: 1px solid var(--line); padding: 7px 6px; text-align: center; }
  .sim-ratio th { background: #f7f0e4; font-weight: 600; color: var(--ink2); }
  .sim-ratio td b { color: var(--brand-deep); }
  .sim-flag { display: inline-flex; align-items: center; gap: 6px; padding: 3px 9px; border-radius: 999px; border: 1px solid var(--line); background: #fff; font-size: 12.5px; color: var(--ink2); }
  .sim-flag--ok { border-color: var(--ok); color: var(--ok); background: #f0f4ea; }
  .sim-flag--bad { border-color: var(--err); color: var(--err); background: #fbeee9; }
  .sim-legend { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .sim-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .sim-legend i { display: inline-block; width: 22px; height: 0; border-top: 2px solid var(--brand); }
  .sim-legend i.alt { border-top-color: #2f6f8f; }
  .sim-legend i.dash { border-top-style: dashed; border-top-color: #8b7d68; }
  .sim-keyrow { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .sim-key { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .sim-key small { display: block; font-size: 11.5px; color: var(--ink3); }
  .sim-key b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .sim-choice { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .sim-choice .opt { min-height: 34px; }
  .sim-tip { margin: 8px 0 0; padding: 10px 12px; border-left: 3px solid var(--ochre); border-radius: 0 8px 8px 0; background: #f7eee4; color: var(--ink2); font-size: 13.5px; line-height: 1.75; }
  .sim-steps { display: grid; gap: 8px; margin-top: 8px; }
  .sim-step { display: none; gap: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .sim-step.is-on { display: flex; }
  .sim-step .sn { flex: 0 0 26px; width: 26px; height: 26px; border-radius: 50%; background: var(--brand); color: #fffdf8; font: 600 13px/26px var(--mono); text-align: center; }
  .sim-step b { font-size: 14px; }
  .sim-step p { margin: 4px 0 0; font-size: 14px; line-height: 1.75; color: var(--ink2); }
  .sim-step .basis { margin-top: 5px; font-size: 12.5px; color: var(--ink3); }
  @media (max-width: 760px) {
    .sim-grid { grid-template-columns: 1fr; }
    .sim-stage svg { min-width: 500px; }
    .sim-keyrow { grid-template-columns: 1fr; }
  }
"""

SIM_JS = r"""
window.SIM = (function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function fmt(v) { return String(Math.round(v * 100) / 100); }
  function pts(ps) {
    return ps.map(function (p) { return fmt(p[0]) + "," + fmt(p[1]); }).join(" ");
  }
  function okPt(p) { return p && isFinite(p[0]) && isFinite(p[1]); }
  function tri(g, ps, cls) {
    if (!ps.every(okPt)) return null;
    return el("polygon", { points: pts(ps), class: cls || "sim-tri" }, g);
  }
  function seg(g, a, b, cls) {
    if (!okPt(a) || !okPt(b)) return null;
    return el("line", { x1: fmt(a[0]), y1: fmt(a[1]), x2: fmt(b[0]), y2: fmt(b[1]), class: cls || "sim-seg" }, g);
  }
  function dot(g, x, y, cls, r) {
    if (!isFinite(x) || !isFinite(y)) return null;
    return el("circle", { cx: fmt(x), cy: fmt(y), r: r || 4.5, class: cls || "sim-dot" }, g);
  }
  function txt(g, x, y, s, cls, anchor) {
    if (!isFinite(x) || !isFinite(y)) return null;
    var t = el("text", { x: fmt(x), y: fmt(y), class: cls || "sim-vertex", "text-anchor": anchor || "middle" }, g);
    t.textContent = s;
    return t;
  }
  function names(g, ps, ns, dx, dy) {
    for (var i = 0; i < ps.length; i++) txt(g, ps[i][0] + (dx || 0), ps[i][1] + (dy || 0), ns[i], "sim-vertex");
  }
  function side(g, a, b, s, cls, off) {
    var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
    var dx = b[0] - a[0], dy = b[1] - a[1], L = Math.sqrt(dx * dx + dy * dy) || 1;
    var nx = -dy / L * (off || 0), ny = dx / L * (off || 0);
    return txt(g, mx + nx, my + ny, s, cls || "sim-side");
  }
  function arc(g, v, a, b, r, s, cls) {
    var a1 = Math.atan2(a[1] - v[1], a[0] - v[0]);
    var a2 = Math.atan2(b[1] - v[1], b[0] - v[0]);
    var d = a2 - a1;
    while (d > Math.PI) d -= 2 * Math.PI;
    while (d < -Math.PI) d += 2 * Math.PI;
    var ps = [], i, t;
    for (i = 0; i <= 14; i++) {
      t = a1 + d * i / 14;
      ps.push([v[0] + r * Math.cos(t), v[1] + r * Math.sin(t)]);
    }
    el("polyline", { points: pts(ps), class: cls || "sim-arc" }, g);
    if (s) {
      var am = a1 + d / 2;
      txt(g, v[0] + (r + 15) * Math.cos(am), v[1] + (r + 15) * Math.sin(am) + 4, s, "sim-arc-txt");
    }
  }
  function right(g, v, a, b, r) {
    var ua = [a[0] - v[0], a[1] - v[1]], ub = [b[0] - v[0], b[1] - v[1]];
    var la = Math.sqrt(ua[0] * ua[0] + ua[1] * ua[1]) || 1;
    var lb = Math.sqrt(ub[0] * ub[0] + ub[1] * ub[1]) || 1;
    var p1 = [v[0] + ua[0] / la * r, v[1] + ua[1] / la * r];
    var p2 = [v[0] + ub[0] / lb * r, v[1] + ub[1] / lb * r];
    var p3 = [p1[0] + p2[0] - v[0], p1[1] + p2[1] - v[1]];
    el("polyline", { points: pts([p1, p3, p2]), class: "sim-right" }, g);
  }
  function handle(g, x, y, snap) {
    return el("circle", { cx: fmt(x), cy: fmt(y), r: 14, fill: "transparent", "data-snap": String(snap || 10), style: "cursor:move" }, g);
  }
  function drag(svg, hit, move) {
    var on = false;
    hit.addEventListener("pointerdown", function (e) {
      on = true;
      try { hit.setPointerCapture(e.pointerId); } catch (err) {}
      var q = C6.pt(svg, e);
      if (isFinite(q.x) && isFinite(q.y)) move(q.x, q.y);
      e.preventDefault();
    });
    svg.addEventListener("pointermove", function (e) {
      if (!on) return;
      var q = C6.pt(svg, e);
      if (isFinite(q.x) && isFinite(q.y)) move(q.x, q.y);
      e.preventDefault();
    });
    svg.addEventListener("pointerup", function (e) {
      on = false;
      try { hit.releasePointerCapture(e.pointerId); } catch (err) {}
    });
    svg.addEventListener("pointercancel", function () { on = false; });
  }
  function steps(rootId, btnId, countId) {
    var root = document.getElementById(rootId);
    var btn = document.getElementById(btnId);
    var count = document.getElementById(countId);
    if (!root || !btn) return;
    var all = root.querySelectorAll(".sim-step"), i = 0;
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
  function snap(v, step) { return Math.round(v / step) * step; }
  return { el: el, fmt: fmt, pts: pts, tri: tri, seg: seg, dot: dot, txt: txt, names: names,
    side: side, arc: arc, right: right, handle: handle, drag: drag, steps: steps, snap: snap };
})();
"""
