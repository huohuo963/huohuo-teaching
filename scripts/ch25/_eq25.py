# -*- coding: utf-8 -*-
"""第 25 章一元二次方程公共件：方程排版、系数条、分步链、方法切换。

只读共享 _base / _func / _frac / _rad，不改动其它章节。
本章不设拖动手柄；所有例子与图上数据用整数或简单分数。
"""

EQ_CSS = r"""
  /* —— 第 25 章：方程主卡、系数条、分步链、方法选择 —— */
  .eq-main { margin-top: 12px; padding: 16px 18px; border: 1px solid rgba(163,84,31,.28); border-radius: 10px; background: #fbf5e8; text-align: center; font-family: var(--serif); font-size: 26px; line-height: 1.75; color: var(--brand-deep); }
  .eq-main small { display: block; margin-top: 5px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }
  .eq-line { font-family: var(--serif); font-size: 22px; line-height: 2.1; }
  .eq-line + .eq-line { margin-top: 2px; }
  .eq-line b { color: var(--brand-deep); }

  .coef-strip { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 12px; }
  .coef { padding: 10px 8px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; transition: border-color .15s ease, background .15s ease; }
  .coef small { display: block; font-family: var(--sans); font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .coef b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 22px; color: var(--brand-deep); }
  .coef.is-hot { border-color: var(--brand); background: #fbf5e8; box-shadow: 0 0 0 2px rgba(163,84,31,.10); }

  .qsteps { margin-top: 12px; display: grid; gap: 6px; font-family: var(--serif); font-size: 17.5px; line-height: 1.95; }
  .qsteps > span { display: none; padding: 3px 0 3px 12px; border-left: 2px solid var(--brand); color: var(--ink); }
  .qsteps > span.is-on { display: block; }
  .qsteps b { color: var(--brand-deep); }
  .qsteps em { font-style: normal; font-family: var(--sans); font-size: 12.5px; color: var(--ink3); }
  .step-tools { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-top: 10px; }
  .step-tools .step-count { font-size: 12.5px; color: var(--ink3); }

  .qpick { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .qpick button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 16.5px; cursor: pointer; min-height: 42px; }
  .qpick button:hover { border-color: var(--ochre); }
  .qpick button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }

  .verdict { margin-top: 12px; padding: 12px 14px; border-radius: 8px; background: #fbf5e8; font-family: var(--serif); font-size: 18.5px; line-height: 1.8; color: var(--ink); }
  .verdict b { color: var(--brand-deep); }
  .verdict small { display: block; margin-top: 4px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }

  .sign-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .sign-table th, .sign-table td { border: 1px solid var(--line); padding: 7px 8px; text-align: center; }
  .sign-table th { background: #f7efdd; font-size: 12px; color: var(--brand-deep); font-weight: 600; }
  .sign-table td { font-family: var(--serif); font-size: 16px; }
  .sign-table tr.is-hit td { background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }

  .method-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; margin-top: 10px; }
  .method { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: left; cursor: pointer; font-size: 13.5px; min-height: 44px; }
  .method:hover { border-color: var(--ochre); }
  .method.is-on { border-color: var(--brand); background: #fbf5e8; }
  .method b { display: block; font-family: var(--serif); font-size: 16.5px; color: var(--brand-deep); }
  .method em { display: block; margin-top: 3px; font-style: normal; font-size: 12px; color: var(--ink2); }

  .fracrow.qtight { gap: 4px; font-size: 21px; }
  .frac.qfrac { min-width: 0; }
  .frac.qfrac .num, .frac.qfrac .den { padding: 0 4px; }
  .frac.qfrac .fracbar { margin: 2px 0; }
  .eq-main .frac { vertical-align: middle; }

  @media (max-width: 760px) {
    .eq-main { font-size: 21px; padding: 14px; }
    .eq-line { font-size: 18.5px; }
    .qsteps { font-size: 15.5px; }
    .coef-strip { grid-template-columns: repeat(3, 1fr); }
    .method-grid { grid-template-columns: 1fr; }
    .qpick button { font-size: 15px; }
  }

  @media print {
    .qsteps > span { display: block; }
  }
"""

EQ_JS = r"""
(function () {
  "use strict";
  var Q = window.Q = {};

  Q.num = function (v) { return String(v).replace("-", "−"); };

  Q.reveal = function (nodes, upto) {
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].classList.toggle("is-on", i < upto);
    }
  };

  Q.setPick = function (box, attr, key) {
    if (!box) return;
    var btns = box.querySelectorAll("button[" + attr + "]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle("is-on", btns[i].getAttribute(attr) === key);
    }
  };

  /* 系数条高亮：ids 为 [a,b,c] 三个元素 */
  Q.hot = function (nodes, n) {
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].classList.toggle("is-hot", i < n);
    }
  };

  /* 分数条：a/b，分母为正 */
  Q.frac = function (a, b) {
    return '<span class="frac qfrac"><span class="num">' + Q.num(a)
      + '</span><span class="fracbar"></span><span class="den">' + b + "</span></span>";
  };

  /* 一般形式 ax²+bx+c（未带 ＝0），系数为整数 */
  Q.poly = function (a, b, c) {
    var s = "";
    if (a === 1) s = "x²";
    else if (a === -1) s = "−x²";
    else s = Q.num(a) + "x²";
    if (b !== 0) {
      s += (b > 0 ? "＋" : "−") + (Math.abs(b) === 1 ? "" : Math.abs(b)) + "x";
    }
    if (c !== 0) {
      s += (c > 0 ? "＋" : "−") + Math.abs(c);
    }
    return s;
  };
})();
"""
