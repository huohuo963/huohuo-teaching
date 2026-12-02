# -*- coding: utf-8 -*-
"""第十八章共享：分式条、积木块、小数与分数格式化的 CSS/JS。"""

FRAC_CSS = r"""
  /* —— 第 18 章：分式条、积木块、状态徽章 —— */
  .fracbox { margin-top: 14px; padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .fracrow { display: flex; align-items: center; justify-content: center; gap: 10px; flex-wrap: wrap; font-family: var(--serif); font-size: 22px; }
  .frac { display: inline-flex; flex-direction: column; align-items: center; min-width: 84px; }
  .frac .num, .frac .den { padding: 0 6px; }
  .frac .bar { width: 100%; height: 2px; background: var(--brand-deep); margin: 3px 0; }
  .frac .den.is-zero { color: var(--err); font-weight: 700; }
  .op { font-family: var(--serif); font-size: 24px; color: var(--brand); }
  .blocks { display: flex; gap: 5px; flex-wrap: wrap; justify-content: center; }
  .blk { width: 26px; height: 26px; border-radius: 5px; border: 1px solid rgba(131,64,26,.3); background: #f3dfc0; }
  .blk--den { background: #dfe8ef; border-color: rgba(47,111,143,.3); }
  .chips { display: flex; gap: 6px; flex-wrap: wrap; justify-content: center; }
  .chipf { padding: 3px 10px; border: 1px solid var(--line); border-radius: 7px; background: #fff; font-family: var(--serif); font-size: 17px; }
  .chipf.is-gone { opacity: .3; text-decoration: line-through; }
  .chipdot { align-self: center; font-family: var(--serif); font-size: 18px; color: var(--brand); }
  .fracln { height: 2px; background: var(--brand-deep); margin: 8px auto; width: min(340px, 82%); }
  .exprbox { margin-top: 12px; padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; font-family: var(--serif); font-size: 18px; line-height: 1.9; }
  .exprbox b { color: var(--brand-deep); }
  .statusbad { display: inline-block; margin-top: 12px; padding: 8px 14px; border-radius: 999px; background: #f0f4ea; color: var(--ok); font-size: 14px; }
  .statusbad.is-bad { background: #fbeee9; color: var(--err); }
  .statusbad.is-mid { background: #fbf5e8; color: var(--brand-deep); }
  .choice-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .choice-row button { padding: 8px 14px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-family: var(--serif); font-size: 18px; cursor: pointer; min-height: 42px; }
  .choice-row button:hover { border-color: var(--ochre); }
  .choice-row button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .choice-row button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  @media (max-width: 760px) {
    .fracrow { font-size: 19px; }
    .exprbox { font-size: 16px; }
    .blk { width: 18px; height: 18px; }
  }
"""

FRAC_JS = r"""
(function () {
  "use strict";
  var FR = window.FR = {};
  FR.gcd = function (a, b) {
    a = Math.abs(a); b = Math.abs(b);
    while (b) { var t = a % b; a = b; b = t; }
    return a || 1;
  };
  /* 约分后的分数文本；分母为负时把符号移回分子，不出现小数 */
  FR.frac = function (a, b) {
    if (b < 0) { a = -a; b = -b; }
    var g = FR.gcd(a, b);
    a = a / g; b = b / g;
    if (b === 1) return String(a).replace("-", "−");
    return String(a).replace("-", "−") + "/" + b;
  };
  /* 整数指数幂：负指数写成 1/2^k，不用小数 */
  FR.power = function (base, k) {
    if (k >= 0) return String(Math.pow(base, k));
    return "1/" + Math.pow(base, -k);
  };
})();
"""
