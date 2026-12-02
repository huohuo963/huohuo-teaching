# -*- coding: utf-8 -*-
"""17.2 用公式法分解因式（两屏：认公式 / 十字相乘）"""

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch16")))
from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "用公式法分解因式"
SUBTITLE = "平方差：(a＋b)(a－b)；完全平方：(a±b)²；十字相乘：x²＋(p＋q)x＋pq＝(x＋p)(x＋q)。"

GOAL = "先认公式，再用十字相乘把 x²＋5x＋6 拆成 (x＋2)(x＋3)。滑杆与手柄都只取整数，对应课本 p128–132。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .formula-list { display: grid; gap: 10px; margin-top: 10px; }
  .formula-row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; align-items: center; padding: 12px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .formula-row .f-l { font-family: var(--serif); font-size: 19px; color: var(--ink); }
  .formula-row .f-r { font-family: var(--serif); font-size: 19px; color: var(--brand-deep); text-align: right; }
  .formula-row.is-hot { border-color: var(--brand); background: #fbf5e8; }
  .b-ctl { margin-top: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .b-ctl label { display: block; font-size: 12.5px; color: var(--ink2); margin-bottom: 4px; }
  .b-ctl input[type="range"] { width: 100%; accent-color: var(--brand); height: 30px; }
  .b-ctl b { font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  @media (max-width: 760px) { .formula-row { grid-template-columns: 1fr; } .formula-row .f-r { text-align: left; } }
"""

_QUIZ = [
    {
        "stem": "把 x²－9 分解因式，结果是（　）",
        "opts": [("(x＋3)(x－3)", True), ("(x－3)²", False), ("(x＋3)²", False), ("x(x－9)", False)],
        "fb": "平方差：x²－3²＝(x＋3)(x－3)。",
    },
    {
        "stem": "把 x²＋6x＋9 分解因式，结果是（　）",
        "opts": [("(x＋3)²", True), ("(x－3)²", False), ("(x＋3)(x－3)", False), ("(x＋9)(x＋1)", False)],
        "fb": "完全平方：首 x、尾 3，中间 2·x·3＝6x，所以是 (x＋3)²。",
    },
    {
        "stem": "把 x²－6x＋9 分解因式，结果是（　）",
        "opts": [("(x－3)²", True), ("(x＋3)²", False), ("(x－3)(x＋3)", False), ("(x－9)(x＋1)", False)],
        "fb": "中间项是减 6x，所以括号内是 x－3，整体平方。",
    },
    {
        "stem": "把 x²＋5x＋6 分解因式，结果是（　）",
        "opts": [("(x＋2)(x＋3)", True), ("(x＋1)(x＋6)", False), ("(x－2)(x－3)", False), ("(x＋5)(x＋6)", False)],
        "fb": "找积 6、和 5 的两个数：2 和 3，所以是 (x＋2)(x＋3)。",
    },
    {
        "stem": "下列多项式中，不能用公式法分解的是（　）",
        "opts": [("x²＋4", True), ("x²－4", False), ("x²＋4x＋4", False), ("x²－4x＋4", False)],
        "fb": "x²＋4 是平方和，在实数范围内不能分解；x²－4 用平方差，后两个用完全平方。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>先认公式</h2></div>
    <p class="sec-sub">拖动滑杆改变 b，三行公式同步代入。看左边是「和」还是「差」。</p>
    <div class="card">
      <div class="formula-list">
        <div class="formula-row" id="rowDiff"><span class="f-l">x²－b²</span><span class="f-r" id="fDiff"></span></div>
        <div class="formula-row" id="rowPlus"><span class="f-l">x²＋2bx＋b²</span><span class="f-r" id="fPlus"></span></div>
        <div class="formula-row" id="rowMinus"><span class="f-l">x²－2bx＋b²</span><span class="f-r" id="fMinus"></span></div>
      </div>
      <div class="b-ctl">
        <label>b 的值：<b id="bVal">3</b></label>
        <input type="range" id="bRange" min="1" max="6" step="1" value="3">
      </div>
      <p class="note"><b>课本 p128：</b>平方差 a²－b²＝(a＋b)(a－b)；完全平方 a²±2ab＋b²＝(a±b)²。公式法就是把多项式对照这两个公式。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>十字相乘：x²＋5x＋6</h2></div>
    <p class="sec-sub">把下面的「2」「3」两块拖进两个括号。积要等于 6，和要等于 5。</p>
    <div class="card">
      <div class="stage"><svg id="crossStage" viewBox="0 0 680 400" role="img" aria-label="十字相乘"></svg></div>
      <div class="readout" id="crossReadout">把两块数拖进括号，看看积与和。</div>
      <div class="preset-row">
        <button class="btn" type="button" id="crossReset">放回原位</button>
      </div>
      <div class="pick" data-pick>
        <span class="qline">用 1 和 6 可以吗？</span>
        <button type="button" data-ok="0">可以</button>
        <button type="button" data-ok="1">不可以</button>
        <div class="pick__fb" data-fb="1×6＝6，积对；但 1＋6＝7，和不是 5，所以不行。要同时满足积 6、和 5。"></div>
      </div>
      <p class="note"><b>课本 p132 阅读与思考：</b>x²＋(p＋q)x＋pq＝(x＋p)(x＋q)。十字相乘就是找 p、q，使积为常数项、和为一次项系数。</p>
      <div id="crossChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      公式法两步：<b>认结构</b>（平方差还是完全平方）→ <b>套公式</b>。十字相乘：<b>积对、和对，两个数才成立</b>。
      <p class="transfer"><b>最容易丢分：</b>把 x²－9 写成 (x－3)²；完全平方中间项符号错；十字相乘只看积不看和；平方和 x²＋4 硬套公式。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024、2025 年第 9 题都考 a²－1＝(a＋1)(a－1)，是平方差公式的逆用；2021、2022 年则考提公因式。把「提公因式」与「公式法」按顺序想：先提公因式，再看能否用公式。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 17.2 用公式法分解因式</h2>
  <p>2024 人教版八上第十七章 17.2（p128–132），含阅读与思考「x²＋(p＋q)x＋pq 型式子的因式分解」。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>会把多项式对照平方差、完全平方公式分解；会用十字相乘分解 x²＋(p＋q)x＋pq；知道平方和在实数范围内不能分解。</p>

  <h3>3 分钟开场</h3>
  <p>先问 x²－9 能不能分解，学生用平方差得 (x＋3)(x－3)。再问 x²＋6x＋9，引导看首尾平方与中间 2ab。最后 x²＋5x＋6，引出十字相乘：找积 6、和 5 的两个数。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>平方差：a²－b²＝(a＋b)(a－b)。</li>
    <li>完全平方：a²±2ab＋b²＝(a±b)²。</li>
    <li>十字相乘：x²＋(p＋q)x＋pq＝(x＋p)(x＋q)。</li>
    <li>顺序：先提公因式，再用公式，最后检查是否分解彻底。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>x²－9 写成 (x－3)²。</li>
    <li>完全平方中间项符号与括号内符号不一致。</li>
    <li>十字相乘只看积、不看和。</li>
    <li>平方和 x²＋4 硬套平方差。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2024、2025 年长春第 9 题连续考 a²－1 的分解，都是平方差。提公因式与公式法经常连着考，先提后套是固定顺序。</p>

  <h3>课后 1 题</h3>
  <p>分解因式 x²－5x＋6。答：找积 6、和 －5 的两个数：－2 与 －3，所以＝(x－2)(x－3)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ================= 01 认公式 ================= */
  var bRange = $("bRange");
  if (bRange) {
    function s1Draw() {
      var b = parseInt(bRange.value, 10);
      $("bVal").textContent = b;
      $("fDiff").textContent = "(x＋" + b + ")(x－" + b + ")";
      $("fPlus").textContent = "(x＋" + b + ")²";
      $("fMinus").textContent = "(x－" + b + ")²";
    }
    bRange.addEventListener("input", s1Draw);
    s1Draw();
  }

  /* ================= 02 十字相乘 ================= */
  var s2Svg = $("crossStage");
  if (s2Svg) {
    var SLOTS = [[240, 160], [400, 160]];
    var HOMES = [[240, 300], [400, 300]];
    var VALS = [2, 3];
    var tokPos = [[240, 300], [400, 300]];
    var tokSlot = [-1, -1];
    var slotVal = [null, null];
    var dragging = -1;

    G.txt(s2Svg, [340, 54], "x² ＋ 5x ＋ 6", { "font-size": 24, "font-weight": 600 });
    var s2SlotRects = [];
    var s2SlotTxt = [];
    s2SlotRects.push(C6.svg("rect", { x: 210, y: 130, width: 60, height: 60, rx: 8, fill: "#fbf5e8", stroke: "#b9863c", "stroke-width": 2, "stroke-dasharray": "6 4" }, s2Svg));
    s2SlotRects.push(C6.svg("rect", { x: 370, y: 130, width: 60, height: 60, rx: 8, fill: "#fbf5e8", stroke: "#b9863c", "stroke-width": 2, "stroke-dasharray": "6 4" }, s2Svg));
    G.txt(s2Svg, [170, 172], "(x＋", { "font-size": 22, "font-weight": 600, "text-anchor": "end" });
    G.txt(s2Svg, [330, 172], ")(x＋", { "font-size": 22, "font-weight": 600, "text-anchor": "middle" });
    G.txt(s2Svg, [450, 172], ")", { "font-size": 22, "font-weight": 600 });
    var s2TokBg = [], s2TokTx = [], s2Hit = [], s2j;
    for (s2j = 0; s2j < 2; s2j++) {
      s2TokBg.push(G.circle(s2Svg, HOMES[s2j], 26, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.4 }));
      s2TokTx.push(G.txt(s2Svg, HOMES[s2j], String(VALS[s2j]), { "font-size": 22, "font-weight": 600, fill: "#83401a" }));
      s2Hit.push(G.circle(s2Svg, HOMES[s2j], 30, { fill: "transparent", "data-snap": "20" }));
    }
    var s2Fb = G.txt(s2Svg, [340, 370], "", { "font-size": 18, "font-weight": 600, fill: "#4f6b3a" });

    function s2Put(i, x, y) {
      tokPos[i] = [x, y];
      s2TokBg[i].setAttribute("cx", x); s2TokBg[i].setAttribute("cy", y);
      s2TokTx[i].setAttribute("x", x); s2TokTx[i].setAttribute("y", y + 7);
      s2Hit[i].setAttribute("cx", x); s2Hit[i].setAttribute("cy", y);
    }
    function s2Check() {
      if (slotVal[0] === null || slotVal[1] === null) {
        s2Fb.textContent = "";
        $("crossReadout").textContent = "把两块数拖进括号，看看积与和。";
        return;
      }
      var p = slotVal[0], q = slotVal[1];
      s2Fb.textContent = "积 " + (p * q) + "，和 " + (p + q);
      if (p * q === 6 && p + q === 5) {
        $("crossReadout").innerHTML = "<b>积 6、和 5 ⇒ x²＋5x＋6＝(x＋" + p + ")(x＋" + q + ")</b>。两块都放对了。";
      } else {
        $("crossReadout").innerHTML = "<b>积 " + (p * q) + "、和 " + (p + q) + "</b>，和不是 5，所以不行。换一组再试。";
      }
    }
    function s2Fill(i, j) {
      tokSlot[i] = j;
      slotVal[j] = VALS[i];
      s2Put(i, SLOTS[j][0], SLOTS[j][1]);
      s2Check();
    }
    function s2Home(i) {
      if (tokSlot[i] >= 0) { slotVal[tokSlot[i]] = null; tokSlot[i] = -1; }
      s2Put(i, HOMES[i][0], HOMES[i][1]);
      s2Check();
    }
    function s2Bind(i) {
      G.drag(s2Svg, s2Hit[i], function (p) {
        if (dragging !== i) { dragging = i; }
        var x = G.snap(C6.clamp(p.x, 40, 640), 20, 0);
        var y = G.snap(C6.clamp(p.y, 60, 360), 20, 0);
        if (tokSlot[i] >= 0) { slotVal[tokSlot[i]] = null; tokSlot[i] = -1; s2Check(); }
        s2Put(i, x, y);
      }, function () {
        dragging = -1;
        var best = -1, bd = 60;
        for (var j = 0; j < 2; j++) {
          if (slotVal[j] !== null) continue;
          var d = Math.abs(tokPos[i][0] - SLOTS[j][0]) + Math.abs(tokPos[i][1] - SLOTS[j][1]);
          if (d < bd) { bd = d; best = j; }
        }
        if (best >= 0) s2Fill(i, best); else s2Home(i);
      });
    }
    s2Bind(0); s2Bind(1);
    var s2Chain = G.chain({
      root: $("crossChain"),
      steps: [
        { expr: "x²＋5x＋6 中，常数项 6、一次项系数 5", basis: "依据：先定要找的两个数的积与和" },
        { expr: "2×3＝6，2＋3＝5", basis: "依据：积对、和对，两个数同时满足" },
        { expr: "x²＋5x＋6 ＝ (x＋2)(x＋3)", basis: "依据：x²＋(p＋q)x＋pq＝(x＋p)(x＋q)" }
      ]
    });
    $("crossReset").addEventListener("click", function () {
      slotVal = [null, null]; tokSlot = [-1, -1];
      s2Put(0, HOMES[0][0], HOMES[0][1]);
      s2Put(1, HOMES[1][0], HOMES[1][1]);
      s2Check();
      s2Chain.go(0);
    });
    s2Check();
  }
})();
"""

MIS = mis_block([
    ("平方差写成完全平方", "x²－9＝<b>(x＋3)(x－3)</b>，不是 (x－3)²；后者是 x²－6x＋9。"),
    ("完全平方中间项符号错", "x²－6x＋9＝(x－3)²；括号内是减，中间项才是减。"),
    ("十字相乘只看积", "1 和 6 的积是 6，但和是 7，不行；要<b>积、和同时满足</b>。"),
    ("平方和硬套", "x²＋4 是平方和，在实数范围内不能分解；不要写成 (x＋2)(x－2)。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
