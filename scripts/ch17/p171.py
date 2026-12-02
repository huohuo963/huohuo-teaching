# -*- coding: utf-8 -*-
"""17.1 用提公因式法分解因式（两屏：拖出公因式 / 符号陷阱）"""

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch16")))
from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "用提公因式法分解因式"
SUBTITLE = "6x²＋9x 的两项都有 3x，把 3x 拖到括号外，剩下 2x 与 3 落进括号：3x(2x＋3)。"

GOAL = "先找公因式（系数最大公约数、相同字母最低次幂），再把它拖出括号；最后检查括号内是否还有公因式。对应课本 p124–127。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .factor-tip { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .factor-tip b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "6x²＋9x 的公因式是（　）",
        "opts": [("3", False), ("x", False), ("3x", True), ("3x²", False)],
        "fb": "系数 6 与 9 的最大公约数是 3；相同字母 x 的最低次幂是 1 次，所以公因式是 3x。",
    },
    {
        "stem": "把 6x²＋9x 分解因式，结果是（　）",
        "opts": [("3x(2x＋3)", True), ("3(2x²＋3x)", False), ("3x(2x＋3x)", False), ("x(6x＋9)", False)],
        "fb": "6x²÷3x＝2x，9x÷3x＝3，所以是 3x(2x＋3)。B 没提完，C 括号内算错。",
    },
    {
        "stem": "把 －6x²＋9x 分解因式，正确的是（　）",
        "opts": [("－3x(2x－3)", True), ("3x(2x－3)", False), ("－3x(2x＋3)", False), ("3x(－2x－3)", False)],
        "fb": "－6x²÷(－3x)＝2x，9x÷(－3x)＝－3，所以－3x(2x－3)。也可以写成 3x(－2x＋3)。",
    },
    {
        "stem": "把 4a²b－8ab² 分解因式，结果是（　）",
        "opts": [("4ab(a－2b)", True), ("4ab(a－2)", False), ("2ab(2a－4b)", False), ("4a²b(1－2b)", False)],
        "fb": "系数最大公约数 4，相同字母 a、b 的最低次幂都是 1 次，公因式 4ab；剩下 a－2b。",
    },
    {
        "stem": "因式分解与整式乘法的关系是（　）",
        "opts": [
            ("完全相同", False),
            ("方向相反的两种变形", True),
            ("没有关系", False),
            ("因式分解是整式乘法的特例", False),
        ],
        "fb": "整式乘法是把积展开成和，因式分解是把和化成积，两者互为逆变形。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>把公因式拖出括号</h2></div>
    <p class="sec-sub">6x²＋9x 的两项都含有 3x。抓住下面的「3x」圆牌，拖到右侧虚线框里。</p>
    <div class="card">
      <div class="stage"><svg id="factorStage" viewBox="0 0 680 400" role="img" aria-label="提公因式"></svg></div>
      <div class="readout" id="factorReadout">先找公因式：两项都含 3x。把 3x 拖到虚线框。</div>
      <div class="preset-row">
        <button class="btn" type="button" id="factorReset">放回原位</button>
      </div>
      <p class="note"><b>课本 p124：</b>把一个多项式化成几个整式的积的形式，叫作这个多项式的<b>因式分解</b>；如果多项式的各项有公因式，可以把这个公因式提出来。</p>
      <div id="factorChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>符号陷阱：－6x²＋9x</h2></div>
    <p class="sec-sub">首项系数为负时，公因式可以取 3x，也可以取 －3x。两种写法都对，但要保证括号内不再有公因式。</p>
    <div class="card">
      <div class="pick" data-pick>
        <span class="qline">下列哪种分解是正确的？</span>
        <button type="button" data-ok="1">3x(－2x＋3)</button>
        <button type="button" data-ok="1">－3x(2x－3)</button>
        <button type="button" data-ok="0">3x(2x－3)</button>
        <button type="button" data-ok="0">－3x(2x＋3)</button>
        <div class="pick__fb" data-fb="前两种都对：3x(－2x＋3) 与 －3x(2x－3) 展开都等于 －6x²＋9x。后两种符号错。"></div>
      </div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三步：<b>找公因式</b>（系数最大公约数、相同字母最低次幂）→ <b>提出来写成积</b> → <b>检查括号内不再有公因式</b>。
      <p class="transfer"><b>最容易丢分：</b>只提系数不提字母；字母次数取错；首项为负时符号乱；提完后括号内还能再提。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 9 题 a²＋2a＝a(a＋2)、第 11 题 3x－12＝3(x－4)，2022 年第 9 题 m²＋3m＝m(m＋3)，连续考提公因式。看到「分解因式」四个字，先找公因式。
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
  <h2>教师模式 · 17.1 用提公因式法分解因式</h2>
  <p>2024 人教版八上第十七章 17.1（p124–127）。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解因式分解是整式乘法的逆变形；会找公因式（系数最大公约数、相同字母最低次幂）；会用提公因式法分解，并检查是否提完。</p>

  <h3>3 分钟开场</h3>
  <p>先算 3x(2x＋3)＝6x²＋9x。倒过来问：6x²＋9x 能不能写成两个整式的积？引导学生发现两项都有 3x。把 3x 圈出来，提到括号外。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>因式分解：和 → 积，与整式乘法方向相反。</li>
    <li>公因式：系数取最大公约数，字母取相同字母的最低次幂。</li>
    <li>6x²＋9x＝3x(2x＋3)。</li>
    <li>首项为负：－6x²＋9x＝－3x(2x－3)。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>只提系数 3，漏掉 x。</li>
    <li>字母次数取最高次，提过头。</li>
    <li>首项为负时括号内符号错。</li>
    <li>提完后括号内仍有公因式，没有分解彻底。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2021 年第 9 题、第 11 题，2022 年第 9 题都直接考提公因式。因式分解题分值小但稳定，先找公因式是最稳的起手。</p>

  <h3>课后 1 题</h3>
  <p>分解因式 12a²b－18ab²。答：公因式 6ab，原式＝6ab(2a－3b)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var s1Svg = $("factorStage");
  if (!s1Svg) return;

  var HOME = [160, 280], SLOT = [560, 260];
  var s1Locked = false, s1X = HOME[0], s1Y = HOME[1];

  G.txt(s1Svg, [340, 52], "6x² ＋ 9x", { "font-size": 26, "font-weight": 600, fill: "#2b2419" });
  var s1CardA = C6.svg("rect", { x: 60, y: 96, width: 200, height: 92, rx: 10, fill: "#fff", stroke: "#e0d5be", "stroke-width": 1.6 }, s1Svg);
  var s1CardB = C6.svg("rect", { x: 300, y: 96, width: 200, height: 92, rx: 10, fill: "#fff", stroke: "#e0d5be", "stroke-width": 1.6 }, s1Svg);
  var s1BigA = G.txt(s1Svg, [160, 140], "6x²", { "font-size": 26, "font-weight": 600, fill: "#83401a" });
  var s1BigB = G.txt(s1Svg, [400, 140], "9x", { "font-size": 26, "font-weight": 600, fill: "#83401a" });
  var s1SubA = G.txt(s1Svg, [160, 174], "3x · 2x", { "font-size": 15, fill: "#96886f" });
  var s1SubB = G.txt(s1Svg, [400, 174], "3x · 3", { "font-size": 15, fill: "#96886f" });
  var s1Slot = C6.svg("rect", { x: 490, y: 220, width: 140, height: 80, rx: 10, fill: "#fbf5e8", stroke: "#b9863c", "stroke-width": 2, "stroke-dasharray": "7 5" }, s1Svg);
  var s1SlotLab = G.txt(s1Svg, [560, 210], "把公因式放这里", { "font-size": 12.5, fill: "#96886f" });
  var s1TokBg = G.circle(s1Svg, HOME, 26, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.4 });
  var s1TokTx = G.txt(s1Svg, HOME, "3x", { "font-size": 20, "font-weight": 600, fill: "#83401a" });
  var s1Hit = G.circle(s1Svg, HOME, 30, { fill: "transparent", "data-snap": "20" });
  var s1Expr = G.txt(s1Svg, [340, 372], "", { "font-size": 24, "font-weight": 600, fill: "#4f6b3a" });

  function s1Place(x, y) {
    s1X = x; s1Y = y;
    s1TokBg.setAttribute("cx", x); s1TokBg.setAttribute("cy", y);
    s1TokTx.setAttribute("x", x); s1TokTx.setAttribute("y", y + 7);
    s1Hit.setAttribute("cx", x); s1Hit.setAttribute("cy", y);
  }
  function s1SetLocked(on) {
    s1Locked = on;
    if (on) {
      s1Place(SLOT[0], SLOT[1]);
      s1CardA.setAttribute("opacity", ".45");
      s1CardB.setAttribute("opacity", ".45");
      s1BigA.textContent = "2x";
      s1BigB.textContent = "3";
      s1SubA.textContent = "剩下 2x";
      s1SubB.textContent = "剩下 3";
      s1Expr.textContent = "6x²＋9x ＝ 3x(2x＋3)";
      $("factorReadout").innerHTML = "<b>3x(2x＋3)</b>：公因式 3x 提到括号外，剩下 2x 与 3 落进括号。";
      s1Chain.go(2);
    } else {
      s1Place(HOME[0], HOME[1]);
      s1CardA.setAttribute("opacity", "1");
      s1CardB.setAttribute("opacity", "1");
      s1BigA.textContent = "6x²";
      s1BigB.textContent = "9x";
      s1SubA.textContent = "3x · 2x";
      s1SubB.textContent = "3x · 3";
      s1Expr.textContent = "";
      $("factorReadout").textContent = "先找公因式：两项都含 3x。把 3x 拖到虚线框。";
      s1Chain.go(0);
    }
  }
  var s1Chain = G.chain({
    root: $("factorChain"),
    steps: [
      { expr: "6x²＋9x ＝ 3x·2x ＋ 3x·3", basis: "依据：把每一项写成公因式与另一个因式的积" },
      { expr: "＝ 3x(2x＋3)", basis: "依据：乘法分配律的逆用，把公因式提到括号外" },
      { expr: "检查：括号内 2x＋3 不再有公因式", basis: "依据：分解到不能再分为止" }
    ]
  });
  G.drag(s1Svg, s1Hit, function (p) {
    var x = G.snap(C6.clamp(p.x, 40, 640), 20, 0);
    var y = G.snap(C6.clamp(p.y, 60, 360), 20, 0);
    s1Place(x, y);
  }, function () {
    if (s1Locked) return;
    if (Math.abs(s1X - SLOT[0]) <= 50 && Math.abs(s1Y - SLOT[1]) <= 50) {
      s1SetLocked(true);
    } else {
      s1Place(HOME[0], HOME[1]);
    }
  });
  $("factorReset").addEventListener("click", function () { s1SetLocked(false); });
  s1Place(HOME[0], HOME[1]);
})();
"""

MIS = mis_block([
    ("只提系数", "6x²＋9x 的公因式是 <b>3x</b>，不是 3；字母 x 也要提，且取最低次幂。"),
    ("字母次数提过头", "两项中 x 的最低次幂是 1，公因式只能含 x，不能含 x²。"),
    ("首项为负符号错", "－6x²＋9x＝<b>－3x(2x－3)</b>；括号内第二项符号要跟着变。"),
    ("没有提完", "提完后括号内若还有公因式，要继续提；如 2x²＋2x 应写成 2x(x＋1)。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
