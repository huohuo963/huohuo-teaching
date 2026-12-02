# -*- coding: utf-8 -*-
"""第十九章共享：根号排版、平方因数、最简二次根式与状态徽章。"""

RAD_CSS = r"""
  /* —— 第 19 章：根号、平方因数卡、对比面板 —— */
  .rad { display: inline-flex; align-items: flex-start; font-family: var(--serif); font-weight: 600; }
  .rad .sym { font-size: 1.08em; line-height: 1; }
  .rad .body { border-top: 1.6px solid currentColor; padding: 0 2px; margin-left: -1px; line-height: 1.25; }
  .radbig { font-size: 38px; }
  .radmid { font-size: 26px; }
  .radsm { font-size: 20px; }
  .raddisplay { margin-top: 12px; padding: 18px 14px; text-align: center; border: 1px dashed var(--ochre); border-radius: 12px; background: #fffdf8; font-family: var(--serif); font-size: 32px; line-height: 1.7; }
  .raddisplay small { display: block; margin-top: 6px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }
  .factorpad { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; margin-top: 12px; }
  .factorcard { padding: 10px 16px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 22px; cursor: pointer; min-height: 46px; }
  .factorcard:hover { border-color: var(--ochre); }
  .factorcard.is-used { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .factorcard.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .compare { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
  .panel { padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .panel h3 { margin: 0 0 8px; font-family: var(--serif); font-size: 18px; }
  .panel .big { padding: 12px 4px; text-align: center; font-family: var(--serif); font-size: 26px; }
  .panel .big.is-bad { color: var(--err); }
  .panel .sub { font-size: 13px; color: var(--ink2); text-align: center; }
  .stepbadge { display: inline-block; margin-top: 10px; padding: 7px 12px; border-radius: 999px; background: #fbf5e8; color: var(--brand-deep); font-size: 13.5px; }
  .stepbadge.is-bad { background: #fbeee9; color: var(--err); }
  .stepbadge.is-ok { background: #f0f4ea; color: var(--ok); }
  /* 基础样式里 .readout span 被设成 block，会把根号拆成上下两行；这里恢复成一行。 */
  .readout .rad { display: inline-flex; }
  @media (max-width: 760px) {
    .compare { grid-template-columns: 1fr; }
    .raddisplay { font-size: 25px; }
    .factorcard { font-size: 19px; }
  }
"""

RAD_JS = r"""
(function () {
  "use strict";
  var R = window.R = {};
  R.hasSquare = function (n) {
    if (n < 4) return false;
    for (var k = 2; k * k <= n; k++) {
      if (n % (k * k) === 0) return true;
    }
    return false;
  };
  R.largestSquare = function (n) {
    var best = 1;
    for (var k = 2; k * k <= n; k++) {
      if (n % (k * k) === 0) best = k * k;
    }
    return best;
  };
  R.simplify = function (n) {
    var sq = R.largestSquare(n);
    return { out: Math.sqrt(sq), rem: n / sq };
  };
  R.rad = function (n, cls) {
    return '<span class="rad ' + (cls || "") + '"><span class="sym">√</span><span class="body">' + n + "</span></span>";
  };
  R.term = function (out, rem, cls) {
    if (rem === 1) return String(out);
    return (out === 1 ? "" : out) + R.rad(rem, cls);
  };
})();
"""
