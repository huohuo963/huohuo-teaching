# -*- coding: utf-8 -*-
"""第 13 章几何公共件：向量、角度、垂足、角平分线、交点、圆弧与直角标记。"""

GEO_CSS = r"""
  /* —— 第 13 章：几何画布、标签、读数 —— */
  .stage .lab { paint-order: stroke; stroke: #fffdf8; stroke-width: 3.2px; stroke-linejoin: round; }
  .stage .hit { fill: transparent; cursor: grab; }
  .stage .hit:active { cursor: grabbing; }
  .angle-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .angle-grid .cell { padding: 9px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; text-align: center; }
  .angle-grid .cell small { display: block; font-size: 11.5px; color: var(--ink3); }
  .angle-grid .cell b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 20px; color: var(--brand-deep); }
  .angle-grid .cell.is-hot { border-color: var(--brand); background: #fbf5e8; }
  .side-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .side-grid .cell { padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .side-grid small { display: block; font-size: 11.5px; color: var(--ink3); }
  .side-grid b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  .venn { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 10px; font-size: 13.5px; color: var(--ink2); }
  .venn .box { padding: 8px 14px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-family: var(--serif); font-size: 16px; }
  .venn .box b { display: block; font-family: var(--sans); font-size: 11.5px; color: var(--ink3); }
  .venn .box--in { border-color: var(--brand); background: #fbf5e8; }
  .proofbox { margin-top: 12px; padding: 12px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fffdf8; }
  .proofbox .prow { display: flex; gap: 10px; padding: 7px 0; border-bottom: 1px solid var(--line-soft); font-family: var(--serif); font-size: 16.5px; line-height: 1.8; }
  .proofbox .prow:last-child { border-bottom: 0; }
  .proofbox .pno { flex: 0 0 34px; font-family: var(--sans); font-size: 12px; color: var(--brand); padding-top: 4px; }
  .proofbox .pbody { flex: 1 1 auto; }
  .proofbox .pbasis { display: block; font-family: var(--sans); font-size: 12.5px; color: var(--ink3); }
  .proofbox .prow.is-dim { opacity: .35; }
  .proofbox .prow.is-on { background: #fbf5e8; }
  .proofbox .prow.is-on .pbody { color: var(--brand-deep); font-weight: 600; }
  .numline { margin-top: 12px; padding: 4px 6px 0; }
  .numline svg { display: block; width: 100%; height: auto; touch-action: none; }
  .stage svg circle[fill="transparent"] { cursor: grab; touch-action: none; }
  .stage svg circle[fill="transparent"]:active { cursor: grabbing; }
  .stability-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  @media (max-width: 760px) {
    .angle-grid, .side-grid { grid-template-columns: repeat(3, 1fr); }
    .angle-grid .cell b { font-size: 17px; }
    .side-grid b { font-size: 15px; }
    .stability-grid { grid-template-columns: 1fr; }
    .stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .stage svg { min-width: 520px; }
    .proofbox .prow { font-size: 15px; }
  }
"""

GEO_JS = r"""
(function () {
  "use strict";
  var G = window.G = {};
  G.add = function (a, b) { return [a[0] + b[0], a[1] + b[1]]; };
  G.sub = function (a, b) { return [a[0] - b[0], a[1] - b[1]]; };
  G.mul = function (a, k) { return [a[0] * k, a[1] * k]; };
  G.dot = function (a, b) { return a[0] * b[0] + a[1] * b[1]; };
  G.cross = function (a, b) { return a[0] * b[1] - a[1] * b[0]; };
  G.len = function (a) { return Math.sqrt(a[0] * a[0] + a[1] * a[1]); };
  G.dist = function (a, b) { return G.len(G.sub(a, b)); };
  G.unit = function (a) { var l = G.len(a) || 1; return [a[0] / l, a[1] / l]; };
  G.mid = function (a, b) { return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; };
  G.lerp = function (a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; };

  /* 从 V 沿 dir 方向延伸 len，遇到画布边界就缩短，避免线段穿出画布 */
  G.ray = function (V, dir, len) {
    var u = G.unit(dir), L = len;
    var box = { x1: 28, x2: 652, y1: 28, y2: 372 };
    if (u[0] > 1e-6) L = Math.min(L, (box.x2 - V[0]) / u[0]);
    if (u[0] < -1e-6) L = Math.min(L, (box.x1 - V[0]) / u[0]);
    if (u[1] > 1e-6) L = Math.min(L, (box.y2 - V[1]) / u[1]);
    if (u[1] < -1e-6) L = Math.min(L, (box.y1 - V[1]) / u[1]);
    return G.add(V, G.mul(u, Math.max(24, L)));
  };

  /* 角 ∠PVQ（顶点 V），返回 0–180 度 */
  G.angle = function (V, P, Q) {
    var u = G.unit(G.sub(P, V)), v = G.unit(G.sub(Q, V));
    var c = Math.max(-1, Math.min(1, G.dot(u, v)));
    return Math.acos(c) * 180 / Math.PI;
  };

  /* P 到直线 AB 的垂足，t 为垂足在 AB 上的参数（0–1 在边内） */
  G.foot = function (P, A, B) {
    var ab = G.sub(B, A), d = G.dot(ab, ab) || 1;
    var t = G.dot(G.sub(P, A), ab) / d;
    return { p: G.add(A, G.mul(ab, t)), t: t };
  };

  /* 从 A 出发的内角平分线与 BC 的交点 */
  G.bisFoot = function (A, B, C) {
    var u = G.unit(G.sub(B, A)), v = G.unit(G.sub(C, A));
    var d = [u[0] + v[0], u[1] + v[1]];
    var e = G.sub(C, B);
    var den = G.cross(d, e);
    if (Math.abs(den) < 1e-9) return { p: G.mid(B, C), t: 0.5 };
    var t = G.cross(G.sub(B, A), d) / den;
    return { p: G.lerp(B, C, t), t: t };
  };

  /* 三条高的交点；返回 null 表示退化 */
  G.ortho = function (A, B, C) {
    var e1 = G.sub(C, B), e2 = G.sub(C, A);
    var d1 = [-e1[1], e1[0]], d2 = [-e2[1], e2[0]];
    var den = G.cross(d1, d2);
    if (Math.abs(den) < 1e-9) return null;
    var t = G.cross(G.sub(B, A), d1) / den;
    return G.add(B, G.mul(d2, t));
  };

  /* 内心：按对边长度加权 */
  G.incenter = function (A, B, C) {
    var a = G.dist(B, C), b = G.dist(C, A), c = G.dist(A, B), s = a + b + c || 1;
    return [(a * A[0] + b * B[0] + c * C[0]) / s, (a * A[1] + b * B[1] + c * C[1]) / s];
  };

  G.centroid = function (A, B, C) {
    return [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
  };

  /* 顶点 V 处、夹在射线 VP、VQ 之间的圆弧（取小于 180° 的一侧） */
  G.arc = function (V, P, Q, r) {
    var u = G.sub(P, V), v = G.sub(Q, V);
    var a1 = Math.atan2(u[1], u[0]), a2 = Math.atan2(v[1], v[0]);
    var p1 = [V[0] + r * Math.cos(a1), V[1] + r * Math.sin(a1)];
    var p2 = [V[0] + r * Math.cos(a2), V[1] + r * Math.sin(a2)];
    var sweep = G.cross(u, v) > 0 ? 1 : 0;
    return "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 0 " + sweep + " " + p2[0] + " " + p2[1];
  };

  /* 角平分线方向上的标签位置 */
  G.arcLabel = function (V, P, Q, r) {
    var u = G.unit(G.sub(P, V)), v = G.unit(G.sub(Q, V));
    var b = [u[0] + v[0], u[1] + v[1]];
    if (G.len(b) < 1e-6) return G.add(V, [0, -r]);
    b = G.unit(b);
    return G.add(V, G.mul(b, r + 15));
  };

  /* 直角标记：F 为垂足，U 沿对边方向，V 指向顶点，均需单位向量 */
  G.rightMark = function (F, U, V, s) {
    var p1 = G.add(F, G.mul(U, s));
    var p2 = G.add(p1, G.mul(V, s));
    var p3 = G.add(F, G.mul(V, s));
    return "M" + p1[0] + " " + p1[1] + " L" + p2[0] + " " + p2[1] + " L" + p3[0] + " " + p3[1];
  };

  /* 顶点标签位置：沿外角平分线向外，避开两条边与延长线 */
  G.vertexSpot = function (V, P, Q, d) {
    var u = G.unit(G.sub(P, V)), v = G.unit(G.sub(Q, V));
    var b = [u[0] + v[0], u[1] + v[1]];
    if (G.len(b) < 1e-6) return G.add(V, [0, -d]);
    b = G.unit(b);
    return G.add(V, G.mul(b, -d));
  };

  G.attrs = function (base, extra) {
    var o = {}, k;
    for (k in base) if (base.hasOwnProperty(k)) o[k] = base[k];
    for (k in extra) if (extra.hasOwnProperty(k)) o[k] = extra[k];
    return o;
  };

  G.line = function (parent, A, B, extra) {
    return C6.svg("line", G.attrs({
      x1: A[0], y1: A[1], x2: B[0], y2: B[1], stroke: "#a3541f", "stroke-width": 2
    }, extra || {}), parent);
  };

  G.circle = function (parent, P, r, extra) {
    return C6.svg("circle", G.attrs({ cx: P[0], cy: P[1], r: r }, extra || {}), parent);
  };

  G.txt = function (parent, P, str, extra) {
    var t = C6.svg("text", G.attrs({
      x: P[0], y: P[1], "font-size": 13, fill: "#83401a", "text-anchor": "middle", class: "lab"
    }, extra || {}), parent);
    t.textContent = str;
    return t;
  };

  /* 顶点标签：沿“重心 → 顶点”方向外推 */
  G.vertexLabel = function (parent, P, center, name, extra) {
    var d = G.sub(P, center);
    if (G.len(d) < 1e-6) d = [0, -1];
    d = G.unit(d);
    return G.txt(parent, G.add(P, G.mul(d, 20)), name, G.attrs({ "font-size": 16, "font-weight": 600 }, extra || {}));
  };

  /* 画一个角的弧与度数，返回文字节点 */
  G.angleMark = function (parent, V, P, Q, r, label, color, size) {
    var c = color || "#a3541f";
    C6.svg("path", { d: G.arc(V, P, Q, r), fill: "none", stroke: c, "stroke-width": 1.8 }, parent);
    return G.txt(parent, G.arcLabel(V, P, Q, r), label, { fill: c, "font-size": size || 12.5 });
  };

  /* 拖动：在 svg 上按下 hit 区域后，把指针位置交给 onMove；onUp 可选 */
  G.drag = function (svg, hit, onMove, onUp, onStart) {
    var active = false;
    /* 拖动手柄统一置顶，避免被后画的点、线、标签挡住 */
    if (hit.parentNode) hit.parentNode.appendChild(hit);
    hit.style.cursor = "grab";
    hit.addEventListener("pointerdown", function (ev) {
      active = true;
      hit.style.cursor = "grabbing";
      ev.preventDefault();
      if (hit.setPointerCapture) hit.setPointerCapture(ev.pointerId);
      if (onStart) onStart(C6.pt(svg, ev));
    });
    svg.addEventListener("pointermove", function (ev) {
      if (!active) return;
      ev.preventDefault();
      onMove(C6.pt(svg, ev));
    });
    function stop() {
      if (!active) return;
      active = false;
      hit.style.cursor = "grab";
      if (onUp) onUp();
    }
    svg.addEventListener("pointerup", stop);
    svg.addEventListener("pointercancel", stop);
  };

  /* 三点共线判据：|叉积| / 2 即面积 */
  G.area2 = function (A, B, C) { return Math.abs(G.cross(G.sub(B, A), G.sub(C, A))) / 2; };

  /* —— 第 14 章：平移、旋转、翻折、点到直线距离 —— */
  G.trans = function (P, v) { return [P[0] + v[0], P[1] + v[1]]; };
  G.rot = function (P, O, deg) {
    var r = deg * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
    var x = P[0] - O[0], y = P[1] - O[1];
    return [O[0] + x * c - y * s, O[1] + x * s + y * c];
  };
  G.reflect = function (P, A, B) {
    var f = G.foot(P, A, B).p;
    return [2 * f[0] - P[0], 2 * f[1] - P[1]];
  };
  /* 点 P 到直线 AB 的距离 */
  G.lineDist = function (P, A, B) {
    var ab = G.sub(B, A), l = G.len(ab) || 1;
    return Math.abs(G.cross(G.sub(P, A), ab)) / l;
  };
  /* 顶点 V 处内角平分线的单位方向 */
  G.bisDir = function (V, P, Q) {
    var u = G.unit(G.sub(P, V)), v = G.unit(G.sub(Q, V));
    var d = [u[0] + v[0], u[1] + v[1]];
    if (G.len(d) < 1e-9) return [0, -1];
    return G.unit(d);
  };
  /* 两边 a、b 及其夹角 theta（度）对应的第三边 */
  G.thirdSide = function (a, b, theta) {
    var r = theta * Math.PI / 180;
    return Math.sqrt(Math.max(0, a * a + b * b - 2 * a * b * Math.cos(r)));
  };
})();
"""
