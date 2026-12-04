# -*- coding: utf-8 -*-
"""第 33 章投影与视图公共件：等轴测绘图、三视图网格、隐藏线样式。

等轴测约定：x 向右下、y 向右上、z 向上，三轴用同一个绘图单位 u，
所以图上沿 x、y、z 方向各 1 m 的像素长度相等。
"""

PROJ_CSS = r"""
  /* —— 第 33 章：等轴测立体、三视图、投影 —— */
  .proj-face-top { fill: #f7efe0; stroke: #7b6a52; stroke-width: 1.8; stroke-linejoin: round; }
  .proj-face-front { fill: #eadfc9; stroke: #7b6a52; stroke-width: 1.8; stroke-linejoin: round; }
  .proj-face-side { fill: #e1d2b7; stroke: #7b6a52; stroke-width: 1.8; stroke-linejoin: round; }
  .proj-edge { fill: none; stroke: #7b6a52; stroke-width: 1.8; }
  .proj-hidden { fill: none; stroke: #8b7d68; stroke-width: 1.4; stroke-dasharray: 6 5; }
  .proj-seam { fill: none; stroke: #a4917a; stroke-width: 1; opacity: .8; }
  .proj-dim { fill: #83401a; font: 600 13px var(--mono); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; stroke-linejoin: round; }
  .proj-count { fill: #2f6f8f; font: 700 12px var(--mono); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; }
  .proj-glow { fill: rgba(205,106,46,.16); stroke: none; }
  .proj-view { fill: #fffdf8; stroke: #83401a; stroke-width: 2; }
  .proj-view--soft { fill: #fbf5e8; stroke: #b9863c; stroke-width: 1.8; }
  .proj-target { fill: #f3dfc0; stroke: #a3541f; stroke-width: 1.6; }
  .proj-guide { fill: none; stroke: #2f6f8f; stroke-width: 1.3; stroke-dasharray: 5 4; }
  .proj-guide--brand { fill: none; stroke: #a3541f; stroke-width: 1.4; stroke-dasharray: 6 4; }
  .proj-proj { fill: none; stroke: #2f6f8f; stroke-width: 5; stroke-linecap: round; }
  .proj-shadow { fill: none; stroke: #6b4a2f; stroke-width: 6; stroke-linecap: round; opacity: .55; }
  .proj-rule { fill: #2f6f8f; font: 600 12px var(--sans); paint-order: stroke; stroke: #fffdf8; stroke-width: 3px; }
  .proj-cell { fill: rgba(163,84,31,.10); stroke: #b9863c; stroke-width: 1.5; cursor: pointer; }
  .proj-cell:hover { fill: rgba(163,84,31,.24); }
  .proj-cell--hit { fill: transparent; stroke: transparent; cursor: pointer; }
  .proj-cell--hit:hover { fill: rgba(163,84,31,.20); stroke: #b9863c; stroke-width: 1.5; }
  .opt.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); }
  .proj-g { opacity: 0; transition: opacity .18s ease; }
  .proj-g.is-on { opacity: 1; }
  .proj-mini { display: block; width: 100%; height: auto; margin-top: 8px; }
  .proj-legend { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .proj-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .proj-legend i { display: inline-block; width: 22px; height: 0; border-top: 2px solid #7b6a52; }
  .proj-legend i.alt { border-top-color: #2f6f8f; border-top-style: dashed; }
  .proj-keyrow { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .proj-key { padding: 9px 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .proj-key small { display: block; font-size: 11.5px; color: var(--ink3); }
  .proj-key b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  .proj-note { margin-top: 10px; padding: 10px 12px; border-left: 3px solid var(--ochre); border-radius: 0 8px 8px 0; background: #f7eee4; font-size: 13.5px; line-height: 1.8; color: var(--ink2); }
  @media (max-width: 760px) {
    .proj-keyrow { grid-template-columns: 1fr; }
  }
"""

PROJ_JS = r"""
window.PROJ = (function () {
  "use strict";
  var S = window.SIM;
  var CO = Math.cos(Math.PI / 6), SI = Math.sin(Math.PI / 6);

  /* 等轴测：x 右下、y 右上、z 向上，三轴同一单位 u */
  function iso(x, y, z, o, u) {
    return [o[0] + (x + y) * u * CO, o[1] + (x - y) * u * SI - z * u];
  }
  function poly(g, ps, cls) {
    return S.el("polygon", { points: S.pts(ps), class: cls || "proj-face-front" }, g);
  }
  function line(g, a, b, cls) {
    return S.el("line", {
      x1: S.fmt(a[0]), y1: S.fmt(a[1]), x2: S.fmt(b[0]), y2: S.fmt(b[1]),
      class: cls || "proj-edge"
    }, g);
  }
  function rect(g, x, y, w, h, cls) {
    return S.el("rect", { x: S.fmt(x), y: S.fmt(y), width: S.fmt(w), height: S.fmt(h), class: cls || "proj-view" }, g);
  }
  function txt(g, p, s, cls, dx, dy) {
    return S.txt(g, p[0] + (dx || 0), p[1] + (dy || 0), s, cls || "proj-dim");
  }

  /* 长方体：可见三面（前 y0、右 x1、上 z1），背面三条棱用虚线 */
  function cuboid(g, o, u, x0, x1, y0, y1, z0, z1, opt) {
    opt = opt || {};
    var top = [iso(x0, y0, z1, o, u), iso(x1, y0, z1, o, u), iso(x1, y1, z1, o, u), iso(x0, y1, z1, o, u)];
    var front = [iso(x0, y0, z0, o, u), iso(x1, y0, z0, o, u), iso(x1, y0, z1, o, u), iso(x0, y0, z1, o, u)];
    var side = [iso(x1, y0, z0, o, u), iso(x1, y1, z0, o, u), iso(x1, y1, z1, o, u), iso(x1, y0, z1, o, u)];
    poly(g, front, "proj-face-front");
    poly(g, side, "proj-face-side");
    poly(g, top, "proj-face-top");
    if (opt.hiddenEdges !== false) {
      line(g, iso(x0, y1, z0, o, u), iso(x0, y1, z1, o, u), "proj-hidden");
      line(g, iso(x0, y1, z0, o, u), iso(x1, y1, z0, o, u), "proj-hidden");
      line(g, iso(x0, y0, z0, o, u), iso(x0, y1, z0, o, u), "proj-hidden");
    }
  }

  /* 一列小立方体：从 z=0 到 h，可见面 + 每层的浅缝 */
  function column(g, o, u, x, y, h, opt) {
    if (!(h > 0)) return;
    opt = opt || {};
    cuboid(g, o, u, x, x + 1, y, y + 1, 0, h, { hiddenEdges: false });
    for (var k = 1; k < h; k++) {
      line(g, iso(x, y, k, o, u), iso(x + 1, y, k, o, u), "proj-seam");
      line(g, iso(x + 1, y, k, o, u), iso(x + 1, y + 1, k, o, u), "proj-seam");
    }
    if (opt.counts !== false) {
      var p = iso(x + 0.5, y + 0.5, h, o, u);
      txt(g, p, String(h), "proj-count", 0, 4);
    }
  }

  /* 小立方体堆叠：H[y][x] 为高度，y 越大越靠前 */
  function stack(g, o, u, H, opt) {
    opt = opt || {};
    var ny = H.length, nx = H[0].length, maxH = 0, x, y;
    for (y = 0; y < ny; y++) for (x = 0; x < nx; x++) maxH = Math.max(maxH, H[y][x]);
    line(g, iso(0, ny, 0, o, u), iso(nx, ny, 0, o, u), "proj-hidden");
    line(g, iso(0, 0, 0, o, u), iso(0, ny, 0, o, u), "proj-hidden");
    if (maxH > 0) line(g, iso(0, ny, 0, o, u), iso(0, ny, maxH, o, u), "proj-hidden");
    var cells = [];
    for (y = 0; y < ny; y++) for (x = 0; x < nx; x++) cells.push([x, y]);
    cells.sort(function (a, b) { return (a[0] + a[1]) - (b[0] + b[1]) || a[0] - b[0]; });
    for (var i = 0; i < cells.length; i++) {
      var cx = cells[i][0], cy = cells[i][1];
      column(g, o, u, cx, cy, H[cy][cx], { counts: false });
    }
    if (opt.counts !== false) {
      for (var r = 0; r < ny; r++) {
        for (var c = 0; c < nx; c++) {
          if (H[r][c] > 0) txt(g, iso(c + 0.5, r + 0.5, H[r][c], o, u), String(H[r][c]), "proj-count", 0, 4);
        }
      }
    }
  }

  /* 高度视图：底边对齐，hs 从左到右，maxH 为整个视图高度 */
  function viewHeights(g, x, y, hs, u, maxH, cls) {
    for (var i = 0; i < hs.length; i++) {
      if (!(hs[i] > 0)) continue;
      rect(g, x + i * u, y + (maxH - hs[i]) * u, u, hs[i] * u, cls || "proj-target");
    }
  }

  /* 俯视图：pat 按“上=后、下=前”排列，1 表示有立方体 */
  function viewTop(g, x, y, pat, u, cls) {
    for (var r = 0; r < pat.length; r++) {
      for (var c = 0; c < pat[r].length; c++) {
        if (pat[r][c]) rect(g, x + c * u, y + r * u, u, u, cls || "proj-target");
      }
    }
  }

  /* 可点的底面格子（等轴测菱形），返回 polygon 供页面绑定 click */
  function cell(g, o, u, x, y, z, cls) {
    var p = [iso(x, y, z, o, u), iso(x + 1, y, z, o, u), iso(x + 1, y + 1, z, o, u), iso(x, y + 1, z, o, u)];
    return poly(g, p, cls || "proj-cell");
  }

  return {
    iso: iso, poly: poly, line: line, rect: rect, txt: txt,
    cuboid: cuboid, column: column, stack: stack,
    viewHeights: viewHeights, viewTop: viewTop, cell: cell
  };
})();
"""
