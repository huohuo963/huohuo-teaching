# -*- coding: utf-8 -*-
TITLE = "相似三角形的性质"
SUBTITLE = "对应线段比等于相似比，周长比等于相似比，面积比等于相似比的平方；全部现场算。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>对应高、中线、角平分线：都比相似比</h2></div>
  <p class="sec-sub">13-14-15 与 26-28-30 相似，相似比 2。对应高 12 与 24，比也是 2。</p>
  <div class="stage sim-stage"><svg id="lineStage" viewBox="0 0 680 440" role="img" aria-label="相似三角形的对应高"></svg></div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>相似比</small><b>28 : 14＝2</b></div>
    <div class="sim-key"><small>对应高</small><b>24 : 12＝2</b></div>
    <div class="sim-key"><small>对应中线</small><b>也比 2</b></div>
  </div>
  <p class="note">对应高、对应中线、对应角平分线，都是「对应线段」；它们同时乘相似比，所以比等于相似比。</p>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>周长比：每条边都乘 k，周长也乘 k</h2></div>
  <p class="sec-sub">13＋14＋15＝42，26＋28＋30＝84；84÷42＝2，正好是相似比。</p>
  <div class="conclusion">设相似比为 k，则 A′B′＝k·AB，B′C′＝k·BC，C′A′＝k·CA。三式相加：A′B′＋B′C′＋C′A′＝k(AB＋BC＋CA)，所以周长比＝k。</div>
  <div class="sim-keyrow">
    <div class="sim-key"><small>小三角形周长</small><b>42</b></div>
    <div class="sim-key"><small>大三角形周长</small><b>84</b></div>
    <div class="sim-key"><small>周长比</small><b>2</b></div>
  </div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>面积比：底乘 k、高乘 k，面积乘 k²</h2></div>
  <p class="sec-sub">小三角形底 14、高 12；大三角形底 28、高 24。先分别算面积，再比。</p>
  <div class="sim-keyrow">
    <div class="sim-key"><small>小三角形面积</small><b>14×12÷2＝84</b></div>
    <div class="sim-key"><small>大三角形面积</small><b>28×24÷2＝336</b></div>
    <div class="sim-key"><small>面积比</small><b>336 : 84＝4</b></div>
  </div>
  <div class="conclusion">相似比 k＝2。底乘 2、高也乘 2，面积＝底×高÷2，两个因数都乘 2，所以面积乘 2×2＝4；即面积比＝k²＝4。不是 2。</div>
  <p class="note">用三角形面积公式现场验证：14×12÷2＝84，28×24÷2＝336，336÷84＝4＝2²。结论是算出来的，不是背出来的。</p>
</section>
"""

GOAL = "对应线段、周长、面积三条性质逐条算；重点盯住面积比是相似比的平方。对应课本 p36–39。"

SUMMARY = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>小结：三个比，别混</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>对应线段比</h3><p>对应高、中线、角平分线的比都等于相似比 k。</p></div>
    <div class="sim-card"><h3>周长比</h3><p>每条边乘 k，周长也乘 k，所以周长比等于相似比 k。</p></div>
    <div class="sim-card"><h3>面积比</h3><p>底乘 k、高乘 k，面积乘 k²，所以面积比等于 k²。</p></div>
  </div>
  <div class="sim-tip">易错：把面积比当成相似比。相似比 2 时，面积比是 4；相似比 3 时，面积比是 9。先问「这是长度还是面积」，再决定要不要平方。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>13-14-15 与 26-28-30 都是整数边、整数高、整数面积，学生可以口算校验。先算周长，再算面积，让「周长比 2、面积比 4」同时出现在黑板上，冲突越明显，越不容易混。</p>
  <p>长春落点：2023 年第 12 题直接考位似图形的周长比；面积比常与动点、网格结合。本页只把三个比的关系打透，不提前上综合题。</p>
</div>
"""

QUIZ = [
    ("两个相似三角形的相似比是 3，则对应高的比是（　）", ["1 : 3", "3 : 1", "9 : 1", "1 : 9"], 1,
     "对应高的比等于相似比，所以是 3 : 1。"),
    ("两个相似三角形的相似比是 2，则周长比是（　）", ["1 : 2", "2 : 1", "4 : 1", "1 : 4"], 1,
     "周长比等于相似比，所以是 2 : 1。"),
    ("两个相似三角形的相似比是 2，则面积比是（　）", ["1 : 2", "2 : 1", "4 : 1", "1 : 4"], 2,
     "面积比等于相似比的平方，2²＝4，所以是 4 : 1。"),
    ("相似比是 3 的两个三角形，面积比是（　）", ["3 : 1", "6 : 1", "9 : 1", "1 : 9"], 2,
     "面积比＝相似比的平方＝3²＝9，所以是 9 : 1。"),
    ("小三角形面积 84，大三角形与小三角形相似比为 2，大三角形面积是（　）", ["168", "252", "336", "420"], 2,
     "面积比＝2²＝4，大三角形面积＝84×4＝336。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">相似 · 2024 人教版 · 九下第 31 章</div>
    <h1>相似三角形的性质</h1>
    <p class="lead">三屏：<b>对应线段比</b>、<b>周长比</b>、<b>面积比</b>。每个比都现场算一遍。</p>
    <div class="chips"><span class="chip">对应高</span><span class="chip">周长比＝k</span><span class="chip">面积比＝k²</span><span class="chip">现场计算</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">对应线段、周长、面积三条性质逐条算；重点盯住面积比是相似比的平方。对应课本 p36–39。</div>
  </header>
  __SECTIONS__
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;
  var stage = document.getElementById("lineStage");
  var g = S.el("g", {}, stage);
  var A = [40, 380], B = [236, 380], C = [110, 212];
  var D = [280, 390], E = [672, 390], F = [420, 54];
  S.tri(g, [A, B, C], "sim-tri--soft");
  S.tri(g, [D, E, F], "sim-tri--ghost");
  S.seg(g, C, [110, 380], "sim-height");
  S.seg(g, F, [420, 390], "sim-height");
  S.names(g, [A, B, C], ["A", "B", "C"], -10, 18);
  S.names(g, [D, E, F], ["D", "E", "F"], -10, 18);
  S.side(g, A, B, "14", "sim-side--big", 18);
  S.side(g, A, C, "13", "sim-side--big", -14);
  S.side(g, B, C, "15", "sim-side--big", 14);
  S.side(g, D, E, "28", "sim-side--big", 18);
  S.side(g, D, F, "26", "sim-side--big", -14);
  S.side(g, E, F, "30", "sim-side--big", 14);
  S.txt(g, 96, 300, "12", "sim-arc-txt");
  S.txt(g, 404, 210, "24", "sim-arc-txt");
  S.txt(g, 120, 434, "周长 42 · 面积 84", "sim-arc-txt", "start");
  S.txt(g, 300, 434, "周长 84 · 面积 336", "sim-arc-txt", "start");
})();
"""
