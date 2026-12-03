# -*- coding: utf-8 -*-
"""21.1.2 多边形及其内角和：n 边形分成 n－2 个三角形，外角和恒 360°。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS

TITLE = "多边形及其内角和"
SUBTITLE = "从 n 边形的一个顶点连对角线，分成 n－2 个三角形，内角和是 (n－2)×180°；外角和恒为 360°。"

GOAL = "先看 n 边形怎样被对角线分成 n－2 个三角形，得出内角和公式；再用「内角＋外角＝180°」推出外角和恒为 360°，与边数无关。对应课本 p57–61。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS + r"""
  .poly-readout { font-size: 17px; }
  @media (max-width: 760px) { .poly-readout { font-size: 15px; } }
"""

_QUIZ = [
    {
        "stem": "六边形的内角和是（　）",
        "opts": [("720°", True), ("540°", False), ("900°", False), ("360°", False)],
        "fb": "六边形从一个顶点出发连对角线，分成 6－2＝4 个三角形，内角和＝4×180°＝720°。",
    },
    {
        "stem": "一个多边形的内角和是 1080°，这个多边形是（　）",
        "opts": [("六边形", False), ("七边形", False), ("八边形", True), ("九边形", False)],
        "fb": "(n－2)×180°＝1080°，n－2＝6，n＝8，所以是八边形。",
    },
    {
        "stem": "十边形的外角和是（　）",
        "opts": [("360°", True), ("1440°", False), ("1800°", False), ("180°", False)],
        "fb": "任意多边形的外角和都等于 360°，与边数无关；十边形也不例外。",
    },
    {
        "stem": "正六边形的每个内角是（　）",
        "opts": [("120°", True), ("108°", False), ("135°", False), ("90°", False)],
        "fb": "正六边形内角和＝(6－2)×180°＝720°，六个内角相等，每个是 720°÷6＝120°。",
    },
    {
        "stem": "从 n 边形的一个顶点出发连对角线，把它分成的三角形个数是（　）",
        "opts": [("n 个", False), ("(n－1) 个", False), ("(n－2) 个", True), ("(n－3) 个", False)],
        "fb": "从 n 边形一个顶点出发有 n－3 条对角线，把多边形分成 n－2 个三角形；两者不要混。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>n 边形 → (n－2) 个三角形</h2></div>
    <p class="sec-sub">点一个边数按钮，图上从 A1 出发连对角线；数一数被分成几个三角形。</p>
    <div class="card">
      <div class="quad-modes" id="polyModes">
        <button type="button" data-n="4">四边形</button>
        <button type="button" data-n="5">五边形</button>
        <button type="button" data-n="6" class="is-on">六边形</button>
        <button type="button" data-n="7">七边形</button>
        <button type="button" data-n="8">八边形</button>
      </div>
      <div class="stage"><svg id="polyStage" viewBox="0 0 480 360" role="img" aria-label="多边形从一个顶点连对角线"></svg></div>
      <div class="readout poly-readout" id="polyReadout"></div>
      <div id="polyChain"></div>
      <p class="quad-hint"><b>看清楚：</b>对角线只从 A1 出发，不相邻的顶点才连线；三角形个数比对边数少 2。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>外角和：为什么恒为 360°</h2></div>
    <p class="sec-sub">点边数按钮，绿色是外角；把每个顶点的「内角＋外角＝180°」加起来，再减去内角和。</p>
    <div class="card">
      <div class="quad-modes" id="extModes">
        <button type="button" data-n="3">三角形</button>
        <button type="button" data-n="4">四边形</button>
        <button type="button" data-n="5" class="is-on">五边形</button>
        <button type="button" data-n="6">六边形</button>
        <button type="button" data-n="8">八边形</button>
      </div>
      <div class="stage"><svg id="extStage" viewBox="0 0 480 360" role="img" aria-label="多边形的外角和"></svg></div>
      <div class="readout poly-readout" id="extReadout"></div>
      <div id="extChain"></div>
      <p class="quad-hint"><b>关键：</b>外角和不是「边数越多越大」；不管几条边，外角和都是 360°。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      <b>n 边形内角和＝(n－2)×180°</b>；<b>任意多边形外角和＝360°</b>。记忆时抓住两件事：从 A1 出发能分成 n－2 个三角形；每个顶点内角与外角互补。
      <p class="transfer"><b>最容易丢分：</b>内角和写成 n×180°；正多边形每个内角用 360°÷n；把「从一个顶点出发的对角线条数 n－3」与「三角形个数 n－2」混在一起。</p>
      <div class="exam">
        <b>长春真题回看：</b>多边形内角和、外角和是选择、填空的常规落点，常以「已知内角和求边数」「正多边形每个内角」出现。2024 年第 18 题、2023 年第 15 题等几何综合题里，四边形内角和 360°、同旁内角互补也反复用到。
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
  <h2>教师模式 · 21.1.2 多边形及其内角和</h2>
  <p>2024 人教版八下第二十一章 21.1 第 2 课时（p57–61）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解 n 边形内角和公式 (n－2)×180° 的来源；掌握外角和恒为 360°；会由内角和反求边数，会求正多边形的一个内角。</p>

  <h3>3 分钟开场</h3>
  <p>先问：五边形内角和是多少？让学生自己从一个顶点连对角线，数出 3 个三角形。再问：为什么不是 5 个三角形？把「只能连不相邻的顶点」说清楚。最后追问：外角和呢？是不是也随边数变？</p>

  <h3>板书提纲</h3>
  <ol>
    <li>n 边形从一个顶点出发有 n－3 条对角线，分成 n－2 个三角形。</li>
    <li>内角和＝(n－2)×180°。</li>
    <li>每个顶点：内角＋外角＝180°，n 个顶点共 n×180°。</li>
    <li>外角和＝n×180°－(n－2)×180°＝360°。</li>
    <li>正 n 边形每个内角＝(n－2)×180°÷n，每个外角＝360°÷n。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把内角和写成 n×180°，原因是把每个顶点都当成了三角形的一个顶点。屏幕上用不同底色标出三角形，并让读数同时给出「对角线 n－3 条、三角形 n－2 个」。外角和部分强调「减去内角和」这一步，避免背成结论。</p>

  <h3>易错点</h3>
  <ol>
    <li>内角和写成 n×180°。</li>
    <li>以为边数越多，外角和越大。</li>
    <li>正多边形每个内角写成 360°÷n。</li>
    <li>把从一个顶点出发的对角线条数 n－3 与三角形个数 n－2 混淆。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>多边形内角和、外角和常以选择、填空出现，设问多为「已知内角和求边数」「求正多边形一个内角」。综合题里，四边形内角和 360° 与同旁内角互补是判定平行四边形、矩形的基础，要求学生能随时调用。</p>

  <h3>课后 1 题</h3>
  <p>一个正多边形的每个外角是 40°，求它的边数和每个内角。答：边数＝360°÷40°＝9；每个内角＝180°－40°＝140°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

INNER_STEPS = [
    ("在 n 边形 A1A2…An 中，从 A1 出发连接 A1A3、A1A4、…、A1A(n－1)", "依据：连接不相邻的两个顶点，作对角线"),
    ("这些对角线把 n 边形分成 (n－2) 个三角形", "依据：每多一条对角线，就多出一个三角形"),
    ("每个三角形的内角和都是 180°", "依据：三角形内角和定理"),
    ("n 边形的内角和＝(n－2)×180°", "依据：各三角形的内角恰好拼成 n 边形的全部内角"),
]

EXT_STEPS = [
    ("在 n 边形的每个顶点处，内角＋外角＝180°", "依据：邻补角的定义"),
    ("n 个顶点共有 n 组邻补角，总和为 n×180°", "依据：等式两边分别相加"),
    ("其中内角和＝(n－2)×180°", "依据：多边形内角和公式"),
    ("外角和＝n×180°－(n－2)×180°＝360°", "依据：总和减去内角和"),
    ("所以任意多边形的外角和都等于 360°", "依据：结果与 n 无关"),
]


def _chain_js(rows):
    out = []
    for expr, basis in rows:
        out.append('{ expr: "%s", basis: "%s" }' % (expr, basis))
    return "[\n        " + ",\n        ".join(out) + "\n      ]"


SCRIPT = GEO_JS + ALG_JS + QUAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：n 边形分成 n－2 个三角形 ---------- */
  var st = $("polyStage");
  if (!st) return;

  var cx = 240, cy = 182, R = 126, pn = 6;
  var polyDyn = C6.svg("g", {}, st);

  function verts(nn) {
    var list = [], i, th;
    for (i = 0; i < nn; i++) {
      th = -Math.PI / 2 + i * 2 * Math.PI / nn;
      list.push([cx + R * Math.cos(th), cy + R * Math.sin(th)]);
    }
    return list;
  }

  function polyDraw() {
    Q.clear(polyDyn);
    var P = verts(pn), i;
    var fills = ["#fbf5e8", "#f1e4ca"];
    for (i = 0; i < pn - 2; i++) {
      Q.poly(polyDyn, [P[0], P[i + 1], P[i + 2]], { fill: fills[i % 2], stroke: "none" });
    }
    Q.poly(polyDyn, P, { fill: "none", stroke: "#83401a", "stroke-width": 2.2 });
    for (i = 2; i <= pn - 2; i++) {
      G.line(polyDyn, P[0], P[i], { stroke: "#2f6f8f", "stroke-width": 1.8, "stroke-dasharray": "7 5" });
    }
    for (i = 0; i < pn - 2; i++) {
      var c = [(P[0][0] + P[i + 1][0] + P[i + 2][0]) / 3,
               (P[0][1] + P[i + 1][1] + P[i + 2][1]) / 3];
      G.txt(polyDyn, c, String(i + 1), { "font-size": 17, fill: "#a3541f", "font-weight": 600 });
    }
    for (i = 0; i < pn; i++) {
      var out = G.add(P[i], G.mul(G.unit(G.sub(P[i], [cx, cy])), 19));
      G.txt(polyDyn, out, "A" + (i + 1), { "font-size": 15, fill: "#5f5443", "text-anchor": "middle" });
    }

    var inner = (pn - 2) * 180;
    $("polyReadout").innerHTML = "<b>n＝" + pn + "：分成 " + (pn - 2) + " 个三角形，内角和＝" +
      (pn - 2) + "×180°＝" + inner + "°</b>" +
      "<small>从 A1 出发有 " + (pn - 3) + " 条对角线；三角形个数比对边数少 2。</small>";
  }

  document.querySelectorAll("#polyModes button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#polyModes button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      pn = parseInt(b.getAttribute("data-n"), 10);
      polyDraw();
    });
  });
  polyDraw();

  G.chain({
    root: $("polyChain"),
    steps: INNER_STEPS_JS
  });

  /* ---------- 屏 2：外角和 360° ---------- */
  var st2 = $("extStage");
  if (!st2) return;

  var en = 5;
  var extDyn = C6.svg("g", {}, st2);

  function extDraw() {
    Q.clear(extDyn);
    var P = verts(en), i, n0 = en;
    Q.poly(extDyn, P, { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });

    for (i = 0; i < n0; i++) {
      var V = P[i], prev = P[(i - 1 + n0) % n0], next = P[(i + 1) % n0];
      var E = G.add(V, G.mul(G.unit(G.sub(V, prev)), 46));
      G.line(extDyn, V, E, { stroke: "#9c8a6b", "stroke-width": 1.3, "stroke-dasharray": "5 5" });
      Q.angleArc(extDyn, V, E, next, 25, 1, "#4f6b3a");
    }

    var V0 = P[0], prev0 = P[n0 - 1], next0 = P[1];
    var E0 = G.add(V0, G.mul(G.unit(G.sub(V0, prev0)), 58));
    Q.angleArc(extDyn, V0, prev0, next0, 36, 2, "#a3541f");
    G.txt(extDyn, G.arcLabel(V0, prev0, next0, 52), "内角", { "font-size": 14, fill: "#a3541f" });
    G.txt(extDyn, G.arcLabel(V0, E0, next0, 38), "外角", { "font-size": 14, fill: "#4f6b3a" });

    for (i = 0; i < n0; i++) {
      var out = G.add(P[i], G.mul(G.unit(G.sub(P[i], [cx, cy])), 19));
      G.txt(extDyn, out, "A" + (i + 1), { "font-size": 15, fill: "#5f5443", "text-anchor": "middle" });
    }

    var inner2 = (en - 2) * 180;
    $("extReadout").innerHTML = "<b>外角和＝" + en + "×180°－" + (en - 2) + "×180°＝360°</b>" +
      "<small>n＝" + en + "：内角和 " + inner2 + "°，n 组邻补角共 " + (en * 180) +
      "°；相减得外角和 360°，与边数无关。</small>";
  }

  document.querySelectorAll("#extModes button").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll("#extModes button").forEach(function (x) {
        x.classList.toggle("is-on", x === b);
      });
      en = parseInt(b.getAttribute("data-n"), 10);
      extDraw();
    });
  });
  extDraw();

  G.chain({
    root: $("extChain"),
    steps: EXT_STEPS_JS
  });
})();
""".replace("INNER_STEPS_JS", _chain_js(INNER_STEPS)).replace("EXT_STEPS_JS", _chain_js(EXT_STEPS))

MIS = mis_block([
    ("内角和写成 n×180°", "应该是 <b>(n－2)×180°</b>；n 边形只能分成 n－2 个三角形，不是 n 个。"),
    ("以为边数越多外角和越大", "外角和恒为 <b>360°</b>，与边数无关；边数越多，每个外角反而越小。"),
    ("正多边形内角用 360°÷n", "360°÷n 是正多边形的<b>每个外角</b>；每个内角＝180°－外角，或 (n－2)×180°÷n。"),
    ("对角线 n－3 与三角形 n－2 混淆", "从一个顶点出发有 <b>n－3 条</b>对角线，分成 <b>n－2 个</b>三角形；一个说的是线，一个说的是块。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
