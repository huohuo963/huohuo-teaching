# -*- coding: utf-8 -*-
"""第 32 章锐角三角函数公共样式、公式组件与绘图小工具。"""

TRIG_CSS = r"""
  /* —— 第 32 章：三角比公式、特殊角表、误区卡 —— */
  .trig-formula { margin-top: 10px; padding: 12px 14px; border: 1px dashed var(--ochre); border-radius: 10px; background: #fffdf8; font-family: var(--serif); font-size: 17px; line-height: 2; }
  .trig-formula .line { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
  .trig-formula .line + .line { margin-top: 4px; }
  .trig-formula b { color: var(--brand-deep); }
  .trig-frac { min-width: 0; font-size: 17px; }
  .trig-frac .num, .trig-frac .den { padding: 0 4px; }
  .trig-frac .fracbar { margin: 2px 0; }
  .trig-table { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 14px; }
  .trig-table th, .trig-table td { border: 1px solid var(--line); padding: 8px 6px; text-align: center; vertical-align: middle; }
  .trig-table th { background: #f7f0e4; color: var(--ink2); font-weight: 600; }
  .trig-table td b { color: var(--brand-deep); }
  .trig-table .frac { min-width: 0; font-size: 17px; }
  .trig-table .frac .num, .trig-table .frac .den { padding: 0 3px; }
  .trig-table .frac .fracbar { margin: 2px 0; }
  .trig-table .rad { font-size: 15px; }
  .trig-angles { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .trig-angles .opt { min-height: 34px; }
  .trig-angles .opt.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); }
  .trig-readout { margin-top: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; line-height: 1.9; color: var(--ink2); overflow-wrap: anywhere; }
  .trig-formula, .trig-table, .trig-warn, .trig-mini { overflow-wrap: anywhere; }
  .trig-readout b { color: var(--brand-deep); }
  .trig-readout .frac { min-width: 0; font-size: 15px; vertical-align: middle; }
  .trig-readout .frac .num, .trig-readout .frac .den { padding: 0 3px; }
  .trig-warn { display: grid; gap: 8px; margin-top: 10px; }
  .trig-warn .item { padding: 10px 12px; border-left: 3px solid var(--err); border-radius: 0 8px 8px 0; background: #fbeee9; font-size: 13.5px; line-height: 1.8; color: var(--ink2); }
  .trig-warn .item b { color: var(--err); }
  .trig-split { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .trig-mini { padding: 10px 12px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; font-size: 13.5px; line-height: 1.8; color: var(--ink2); }
  .trig-mini b { color: var(--brand-deep); }
  .trig-legend { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .trig-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .trig-legend i { display: inline-block; width: 20px; height: 0; border-top: 3px solid var(--brand); }
  .trig-legend i.alt { border-top-color: #2f6f8f; }
  .trig-legend i.soft { border-top-color: var(--ochre); border-top-style: dashed; }
  .trig-hl { stroke: #b03a2e; stroke-width: 5; opacity: .72; fill: none; }
  .trig-hl2 { stroke: #2f6f8f; stroke-width: 5; opacity: .70; fill: none; }
  .trig-ghost { fill: none; stroke: #b9a98f; stroke-width: 1.5; stroke-dasharray: 6 5; }
  @media (max-width: 760px) {
    .trig-split { grid-template-columns: 1fr; }
    .trig-formula { font-size: 15.5px; }
    .trig-table { font-size: 13px; }
    .trig-table .frac { font-size: 15px; }
  }
"""

TRIG_JS = r"""
window.TRIG = (function () {
  "use strict";
  function fix(v, n) {
    var s = Number(v).toFixed(n == null ? 2 : n);
    if (s.indexOf("-") === 0) s = "−" + s.slice(1);
    return s;
  }
  function frac(a, b) {
    return '<span class="frac trig-frac"><span class="num">' + a + '</span>' +
      '<span class="fracbar"></span><span class="den">' + b + "</span></span>";
  }
  function deg(rad) { return rad * 180 / Math.PI; }
  function rad(deg) { return deg * Math.PI / 180; }
  return { fix: fix, frac: frac, deg: deg, rad: rad };
})();
"""


def rad(n):
    """带横线的根号，交给页面已有的 .rad 样式。"""
    return ('<span class="rad"><span class="sym">√</span>'
            '<span class="body">%s</span></span>') % n


def frac(a, b):
    """分数条：分子、分母可以是含 .rad 的 HTML。"""
    return ('<span class="frac trig-frac"><span class="num">%s</span>'
            '<span class="fracbar"></span><span class="den">%s</span></span>') % (a, b)
