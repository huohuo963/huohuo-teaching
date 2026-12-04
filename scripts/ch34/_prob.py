# -*- coding: utf-8 -*-
"""第 34 章概率公共件：固定种子随机序列、分数、百分比、摸球与概率表。"""

PROB_CSS = r"""
  /* —— 第 34 章：事件卡、摸球、转盘、列表、树状图、频率图 —— */
  .prob-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px; }
  .prob-card { padding: 12px 14px; border: 1px solid var(--line); border-radius: 10px; background: #fff; }
  .prob-card h3 { margin: 0 0 6px; font-family: var(--serif); font-size: 16.5px; color: var(--brand-deep); }
  .prob-card p { margin: 0; font-size: 13.5px; color: var(--ink2); }

  .event-card { padding: 12px 14px; border: 1px solid var(--line); border-left: 3px solid var(--ochre); border-radius: 9px; background: #fff; }
  .event-card .ev-txt { margin: 0 0 9px; font-family: var(--serif); font-size: 16.5px; line-height: 1.65; }
  .event-card .ev-btns { display: flex; gap: 6px; flex-wrap: wrap; }
  .event-card .ev-btns button { padding: 5px 10px; border: 1px solid var(--line); border-radius: 999px; background: #fffdf8; font-size: 12.5px; cursor: pointer; min-height: 34px; }
  .event-card .ev-btns button:hover { border-color: var(--brand); color: var(--brand); }
  .event-card .ev-btns button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .event-card .ev-btns button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .event-card .ev-fb { display: none; margin: 8px 0 0; padding: 7px 9px; border-radius: 7px; background: #fbf5e8; font-size: 12.5px; color: var(--ink2); }
  .event-card .ev-fb.is-open { display: block; }

  .bag-row { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-top: 12px; padding: 12px; border: 1px dashed var(--line); border-radius: 10px; background: #fffdf8; }
  .pball { display: inline-flex; align-items: center; justify-content: center; width: 38px; height: 38px; border-radius: 50%; border: 2px solid #fffdf8; box-shadow: 0 1px 3px rgba(43,36,25,.18); font-size: 12px; font-weight: 700; color: #fff; }
  .pball--red { background: #b23a2b; }
  .pball--white { background: #fffdf8; color: var(--ink2); border-color: #cbb994; }
  .pball--blue { background: #2f6f8f; }
  .pball--green { background: #4f6b3a; }
  .pball--yellow { background: #c99a2e; color: #3f3526; }
  .pball--sm { width: 26px; height: 26px; font-size: 10.5px; }
  .draw-line { display: flex; gap: 5px; flex-wrap: wrap; margin-top: 10px; min-height: 30px; }
  .draw-line .pball { animation: pball-in .16s ease-out; }
  @keyframes pball-in { from { transform: scale(.5); opacity: .2; } to { transform: scale(1); opacity: 1; } }

  .pfrac { display: inline-block; vertical-align: middle; min-width: 22px; text-align: center; font-family: var(--serif); line-height: 1.1; }
  .pfrac .pnum { display: block; padding: 0 3px; }
  .pfrac .pden { display: block; padding: 0 3px; border-top: 1.4px solid currentColor; }
  .pbig { font-size: 25px; color: var(--brand-deep); }

  .wheel-wrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .wheel-wrap svg { display: block; width: 100%; height: auto; touch-action: none; }
  .wheel-sector { stroke: #fffdf8; stroke-width: 2; }
  .wheel-sector.is-hit { stroke: var(--brand-deep); stroke-width: 4; }
  .wheel-label { font-family: var(--serif); font-size: 17px; fill: #fff8ec; text-anchor: middle; dominant-baseline: middle; }
  .wheel-pointer { stroke: var(--brand-deep); stroke-width: 5; stroke-linecap: round; }
  .wheel-hub { fill: var(--brand-deep); stroke: #fffdf8; stroke-width: 2; }

  .prob-table { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13.5px; }
  .prob-table th, .prob-table td { border: 1px solid var(--line); padding: 8px 6px; text-align: center; vertical-align: middle; }
  .prob-table th { background: #f7efdd; font-size: 12px; color: var(--brand-deep); font-weight: 600; }
  .prob-table td { font-family: var(--serif); font-size: 15px; min-height: 38px; }
  .prob-table td.is-empty { color: var(--ink3); }
  .prob-table td.is-same { background: #f0f4ea; color: var(--ok); }
  .prob-table td.is-diff { background: #fbf5e8; color: var(--brand-deep); }
  .prob-table td.is-na { color: var(--ink3); background: #f6f1e6; }
  .prob-table tr.is-row-hot td { box-shadow: inset 0 0 0 1px rgba(163,84,31,.55); }
  .prob-table--list { table-layout: fixed; }
  .prob-table--list th:first-child { width: 24%; }
  .prob-table--list td { font-size: 14px; }

  .tree-wrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .tree-wrap svg { display: block; width: 100%; height: auto; touch-action: none; }
  .tree-edge { stroke: #cbb994; stroke-width: 1.8; fill: none; }
  .tree-edge.is-ok { stroke: var(--brand); stroke-width: 3; }
  .tree-node { fill: #fffdf8; stroke: var(--brand); stroke-width: 1.8; }
  .tree-node.is-ok { fill: #f3dfc0; stroke: var(--brand-deep); stroke-width: 2.6; }
  .tree-label { font-family: var(--serif); font-size: 11.5px; fill: var(--ink); text-anchor: middle; dominant-baseline: middle; }
  .tree-label.is-ok { fill: var(--brand-deep); font-weight: 700; }
  .tree-hint { font-family: var(--serif); font-size: 15px; fill: var(--ink3); text-anchor: middle; }
  .tree-count { font-family: var(--sans); font-size: 11.5px; fill: var(--ink3); text-anchor: middle; }

  .freq-wrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .freq-wrap svg { display: block; width: 100%; height: auto; touch-action: none; }
  .freq-grid { stroke: #e8ddc8; stroke-width: 1; }
  .freq-axis { stroke: #8a7a60; stroke-width: 1.4; }
  .freq-line { fill: none; stroke: var(--brand); stroke-width: 2.6; stroke-linejoin: round; }
  .freq-dot { fill: var(--brand); stroke: #fffdf8; stroke-width: 1.5; }
  .freq-dot.is-last { fill: var(--orange); r: 5; }
  .freq-label { font-family: var(--sans); font-size: 11.5px; fill: var(--ink2); }
  .freq-half { stroke: var(--ochre); stroke-width: 1.4; stroke-dasharray: 5 4; }
  .scrollhint { display: none; margin: 6px 2px 0; font-size: 12px; color: var(--ink3); }

  @media (max-width: 760px) {
    .prob-grid { grid-template-columns: 1fr; }
    .wheel-wrap, .tree-wrap, .freq-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .wheel-wrap svg, .tree-wrap svg, .freq-wrap svg { min-width: 520px; }
    .scrollhint { display: block; }
    .prob-table { font-size: 12.5px; }
    .prob-table th, .prob-table td { padding: 6px 4px; }
  }
"""

PROB_JS = r"""
(function () {
  "use strict";
  var P = window.P = {};

  /* 固定种子 LCG：state = (state * 1664525 + 1013904223) >>> 0
     刷新、重置都从头取同一条序列，保证结果可复现。 */
  P.seq = function (seed, n) {
    var s = seed >>> 0, out = [], i;
    for (i = 0; i < n; i++) {
      s = (s * 1664525 + 1013904223) >>> 0;
      out.push(s / 4294967296);
    }
    return out;
  };

  P.frac = function (a, b, cls) {
    return '<span class="pfrac ' + (cls || "") + '"><span class="pnum">' + a
      + '</span><span class="pden">' + b + "</span></span>";
  };

  P.pct = function (v) {
    var s = (v * 100).toFixed(1);
    if (s.slice(-2) === ".0") s = s.slice(0, -2);
    return s + "%";
  };

  P.ball = function (kind, text, small) {
    return '<span class="pball pball--' + kind + (small ? " pball--sm" : "") + '">' + text + "</span>";
  };

  P.gcd = function (a, b) {
    a = Math.abs(a); b = Math.abs(b);
    while (b) { var t = a % b; a = b; b = t; }
    return a || 1;
  };
})();
"""
