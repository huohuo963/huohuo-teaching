# -*- coding: utf-8 -*-
"""21.2.2 平行四边形的判定：五个方向逐一建模，专治「平行 + 相等不同组」。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _quad import QUAD_CSS, QUAD_JS

TITLE = "平行四边形的判定"
SUBTITLE = "五个判定方向都要会；「一组对边平行且相等」必须是同一组对边。"

GOAL = "把五个判定方向逐个摆出来：两组对边平行、两组对边相等、一组对边平行且相等、两组对角相等、对角线互相平分。再用等腰梯形撞「平行 + 相等不同组」这个最顽固的错。对应课本 p68–72。"

EXTRA_CSS = GEO_CSS + ALG_CSS + QUAD_CSS + r"""
  .pair-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 10px; }
  .pair-card { padding: 6px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; transition: opacity .18s; }
  .pair-card svg { display: block; width: 100%; height: auto; }
  .pair-card.is-dim { opacity: .32; }
  @media (max-width: 760px) { .pair-grid { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "下列条件中，能判定四边形 ABCD 是平行四边形的是（　）",
        "opts": [("AB∥CD，AD＝BC", False), ("AB∥CD，AB＝CD", True), ("∠A＝∠B，∠C＝∠D", False), ("AB＝AD，CB＝CD", False)],
        "fb": "「平行且相等」必须是同一组对边；AB∥CD 且 AB＝CD，这一组对边既平行又相等，所以是平行四边形。",
    },
    {
        "stem": "一组对边平行，另一组对边相等，这个四边形（　）",
        "opts": [("一定是平行四边形", False), ("一定不是平行四边形", False), ("可能是等腰梯形，不一定是平行四边形", True), ("一定是等腰梯形", False)],
        "fb": "平行的是 AB 与 CD，相等的是 AD 与 BC，不是同一组；等腰梯形就满足这样的条件，却不是平行四边形。",
    },
    {
        "stem": "在四边形 ABCD 中，对角线 AC、BD 交于点 O，下列条件能判定它是平行四边形的是（　）",
        "opts": [("OA＝OC，OB＝OD", True), ("AC＝BD", False), ("AC⊥BD", False), ("OA＝OB，OC＝OD", False)],
        "fb": "对角线互相平分才能判定平行四边形；对角线相等是矩形，互相垂直是菱形，都不是平行四边形的判定。",
    },
    {
        "stem": "两组对角分别相等的四边形是平行四边形，证明时用到的依据是（　）",
        "opts": [("四边形内角和 360°，同旁内角互补", True), ("三角形内角和 180°", False), ("对顶角相等", False), ("全等三角形对应角相等", False)],
        "fb": "设两组对角分别为 α、β，则 2(α＋β)＝360°，α＋β＝180°；同旁内角互补，两组对边分别平行。",
    },
    {
        "stem": "已知 AB∥CD，要补一个条件使四边形 ABCD 成为平行四边形，不能补的是（　）",
        "opts": [("AB＝CD", False), ("AD∥BC", False), ("AD＝BC", True), ("∠A＋∠B＝180°", False)],
        "fb": "AB∥CD 时，AD＝BC 是「另一组对边相等」，不能判定；等腰梯形就反例。其余三个都能推出两组对边分别平行或同一组平行且相等。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>五把钥匙：五个判定方向</h2></div>
    <p class="sec-sub">点一个条件，图上只亮这一条依据；再点「下一步」把证明一步步走完。</p>
    <div class="card">
      <div class="quad-modes" id="judgeModes">
        <button type="button" data-mode="0" class="is-on">① 两组对边分别平行</button>
        <button type="button" data-mode="1">② 两组对边分别相等</button>
        <button type="button" data-mode="2">③ 一组对边平行且相等</button>
        <button type="button" data-mode="3">④ 两组对角分别相等</button>
        <button type="button" data-mode="4">⑤ 对角线互相平分</button>
      </div>
      <div class="stage"><svg id="judgeStage" viewBox="0 0 480 340" role="img" aria-label="平行四边形的五个判定方向"></svg></div>
      <div class="quad-cond" id="judgeCond"></div>
      <div class="quad-legend">
        <span><i></i>平行箭头</span>
        <span><i class="tick"></i>等边刻度</span>
        <span style="color:#4f6b3a">等角弧</span>
        <span style="color:#a3541f">对角线</span>
      </div>
      <div id="judgeChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>最容易错：平行与相等不是同一组</h2></div>
    <p class="sec-sub">左边平行且相等的是同一组；右边平行的是 AB、CD，相等的是 AD、BC。点按钮切换对照。</p>
    <div class="card">
      <div class="pair-grid" id="pairGrid">
        <div class="pair-card" data-pair-fig="same">
          <svg id="sameStage" viewBox="0 0 340 260" role="img" aria-label="同一组对边平行且相等"></svg>
        </div>
        <div class="pair-card" data-pair-fig="diff">
          <svg id="diffStage" viewBox="0 0 340 260" role="img" aria-label="不同一组对边的等腰梯形"></svg>
        </div>
      </div>
      <div class="quad-pairbar" id="pairBar">
        <button type="button" data-pair="same">同一组对边：平行且相等</button>
        <button type="button" data-pair="diff" class="is-on">不同一组对边：等腰梯形</button>
      </div>
      <div class="quad-note" id="pairReadout"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      五个判定方向：<b>①两组对边分别平行；②两组对边分别相等；③一组对边平行且相等；④两组对角分别相等；⑤对角线互相平分</b>。前三个与边有关，第四个与角有关，第五个与对角线有关。
      <p class="transfer"><b>最容易丢分：</b>把「一组对边平行、另一组对边相等」当成判定③；把「对角线相等」或「对角线垂直」当成平行四边形的判定；证明时把性质当判定，循环论证。</p>
      <div class="exam">
        <b>长春真题回看：</b>2025 年第 18 题直接求证四边形 AFDC 是平行四边形；2023 年第 15 题由 AE∥BD、BE∥AC 先得 AOBE 是平行四边形，再证菱形；2022 年第 19 题、2024 年第 18 题也都是「先判定平行四边形，再判定特殊平行四边形」。判定写对，后面才走得通。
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
  <h2>教师模式 · 21.2.2 平行四边形的判定</h2>
  <p>2024 人教版八下第二十一章 21.2 第 2 课时（p68–72）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握平行四边形的五个判定方向，能根据已知条件选择哪一把「钥匙」；重点分清「同一组对边平行且相等」与「一组对边平行、另一组对边相等」。</p>

  <h3>3 分钟开场</h3>
  <p>先在黑板上画一个等腰梯形，标出 AB∥CD、AD＝BC，问：它是不是平行四边形？学生说不是。再追问：条件里也有「平行」也有「相等」，为什么不行？把「不是同一组」这句话逼出来。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：两组对边分别平行的四边形是平行四边形。</li>
    <li>两组对边分别相等 → 连对角线，SSS → 内错角相等 → 两组对边平行。</li>
    <li>一组对边平行且相等（同一组）→ 连对角线，SAS → 另一组对边平行。</li>
    <li>两组对角分别相等 → 四边形内角和 360° → 同旁内角互补 → 两组对边平行。</li>
    <li>对角线互相平分 → 对顶角 + SAS → 一组对边平行且相等。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>「平行 + 相等不同组」是本节最顽固的错误。屏幕上左边同一组对边平行且相等，右边 AB∥CD 而 AD＝BC；右图就是等腰梯形。要求学生每次写判定③时，都用手指点一下「哪一组」，确认平行与相等落在同一组对边上。</p>

  <h3>易错点</h3>
  <ol>
    <li>一组对边平行、另一组对边相等，误判为平行四边形。</li>
    <li>把对角线相等或垂直当成平行四边形的判定。</li>
    <li>只有一组对角相等就下结论。</li>
    <li>把性质当判定用，出现循环论证。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2025 年长春第 18 题直接求证四边形 AFDC 是平行四边形；2023 年第 15 题先用两组对边分别平行得 AOBE 是平行四边形；2022 年第 19 题、2024 年第 18 题也都是先判定平行四边形再判定特殊平行四边形。要求写清依据，不要只写「所以是平行四边形」。</p>

  <h3>课后 1 题</h3>
  <p>四边形 ABCD 中，AB∥CD，请你再补充一个条件，使 ABCD 是平行四边形。答：AB＝CD（同一组平行且相等）或 AD∥BC（两组对边分别平行）；不能补 AD＝BC。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

MODES = [
    {
        "cond": "已知：AB∥CD，AD∥BC",
        "steps": [
            ("已知 AB∥CD，AD∥BC", "依据：题设条件"),
            ("AB 与 CD 是一组对边，AD 与 BC 是另一组对边", "依据：两组对边分别平行"),
            ("四边形 ABCD 是平行四边形", "依据：平行四边形的定义"),
        ],
    },
    {
        "cond": "已知：AB＝CD，AD＝BC",
        "steps": [
            ("连接 AC", "依据：作辅助线，把四边形分成两个三角形"),
            ("AB＝CD，BC＝DA，AC＝CA", "依据：已知两组对边分别相等；AC 是公共边"),
            ("△ABC≌△CDA（SSS）", "依据：三边分别相等的两个三角形全等"),
            ("∠BAC＝∠DCA，∠BCA＝∠DAC", "依据：全等三角形对应角相等"),
            ("AB∥CD，AD∥BC", "依据：内错角相等，两直线平行"),
            ("四边形 ABCD 是平行四边形", "依据：两组对边分别平行的四边形是平行四边形"),
        ],
    },
    {
        "cond": "已知：AB∥CD，AB＝CD",
        "steps": [
            ("连接 AC", "依据：作辅助线，把四边形分成两个三角形"),
            ("AB∥CD → ∠BAC＝∠DCA", "依据：两直线平行，内错角相等"),
            ("AB＝CD，∠BAC＝∠DCA，AC＝CA → △ABC≌△CDA（SAS）", "依据：两边及其夹角分别相等的两个三角形全等"),
            ("∠BCA＝∠DAC", "依据：全等三角形对应角相等"),
            ("AD∥BC", "依据：内错角相等，两直线平行"),
            ("四边形 ABCD 是平行四边形", "依据：AB∥CD 且 AD∥BC，按定义"),
        ],
    },
    {
        "cond": "已知：∠A＝∠C，∠B＝∠D",
        "steps": [
            ("设 ∠A＝∠C＝α，∠B＝∠D＝β", "依据：已知两组对角分别相等"),
            ("α＋β＋α＋β＝360°", "依据：四边形内角和等于 360°"),
            ("2(α＋β)＝360°，所以 α＋β＝180°", "依据：等式两边同除以 2"),
            ("∠A＋∠B＝180° → AD∥BC", "依据：同旁内角互补，两直线平行"),
            ("∠A＋∠D＝180° → AB∥CD", "依据：同旁内角互补，两直线平行"),
            ("四边形 ABCD 是平行四边形", "依据：两组对边分别平行，按定义"),
        ],
    },
    {
        "cond": "已知：OA＝OC，OB＝OD",
        "steps": [
            ("AC 与 BD 交于 O，OA＝OC，OB＝OD", "依据：已知对角线互相平分"),
            ("∠AOB＝∠COD", "依据：对顶角相等"),
            ("△AOB≌△COD（SAS）", "依据：OA＝OC，∠AOB＝∠COD，OB＝OD"),
            ("AB＝CD，∠OAB＝∠OCD", "依据：全等三角形对应边、对应角相等"),
            ("AB∥CD", "依据：内错角相等，两直线平行"),
            ("同理 AD∥BC，所以四边形 ABCD 是平行四边形", "依据：两组对边分别平行，按定义"),
        ],
    },
]


def _chain_js(m):
    rows = []
    for expr, basis in m["steps"]:
        rows.append('{ expr: "%s", basis: "%s" }' % (expr, basis))
    return "[\n        " + ",\n        ".join(rows) + "\n      ]"


SCRIPT = GEO_JS + ALG_JS + QUAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var stage = $("judgeStage");
  if (!stage) return;

  var A = [70, 270], B = [310, 270], D = [150, 110], C = [390, 110];
  var O = [230, 190];
  var center = [(A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4];

  var baseG = C6.svg("g", {}, stage);
  Q.poly(baseG, [A, B, C, D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
  G.vertexLabel(baseG, A, center, "A", { "font-size": 18 });
  G.vertexLabel(baseG, B, center, "B", { "font-size": 18 });
  G.vertexLabel(baseG, C, center, "C", { "font-size": 18 });
  G.vertexLabel(baseG, D, center, "D", { "font-size": 18 });

  /* ① 两组对边分别平行 */
  var gParaAB = C6.svg("g", {}, stage);
  Q.arrow(gParaAB, G.lerp(A, B, 0.28), G.lerp(A, B, 0.46), 1);
  Q.arrow(gParaAB, G.lerp(D, C, 0.28), G.lerp(D, C, 0.46), 1);
  var gParaAD = C6.svg("g", {}, stage);
  Q.arrow(gParaAD, G.lerp(A, D, 0.28), G.lerp(A, D, 0.46), 1);
  Q.arrow(gParaAD, G.lerp(B, C, 0.28), G.lerp(B, C, 0.46), 1);

  /* ② 两组对边分别相等 */
  var gTickAB = C6.svg("g", {}, stage);
  Q.tick(gTickAB, G.lerp(A, B, 0.58), G.lerp(A, B, 0.84), 1, "#a3541f");
  Q.tick(gTickAB, G.lerp(C, D, 0.58), G.lerp(C, D, 0.84), 1, "#a3541f");
  var gTickAD = C6.svg("g", {}, stage);
  Q.tick(gTickAD, G.lerp(A, D, 0.58), G.lerp(A, D, 0.84), 2, "#a3541f");
  Q.tick(gTickAD, G.lerp(B, C, 0.58), G.lerp(B, C, 0.84), 2, "#a3541f");

  /* ②③ 辅助线 AC */
  var gDiagAC = C6.svg("g", {}, stage);
  G.line(gDiagAC, A, C, { stroke: "#a3541f", "stroke-width": 1.8, "stroke-dasharray": "6 5" });
  G.txt(gDiagAC, [230, 172], "辅助线 AC", { "font-size": 13, fill: "#a3541f", "text-anchor": "middle" });

  /* ④ 两组对角分别相等 */
  var gAngles = C6.svg("g", {}, stage);
  Q.angleArc(gAngles, A, B, D, 24, 1, "#4f6b3a");
  Q.angleArc(gAngles, C, B, D, 24, 1, "#4f6b3a");
  Q.angleArc(gAngles, B, A, C, 27, 2, "#4f6b3a");
  Q.angleArc(gAngles, D, A, C, 27, 2, "#4f6b3a");

  /* ⑤ 对角线互相平分 */
  var gDiagBoth = C6.svg("g", {}, stage);
  G.line(gDiagBoth, A, C, { stroke: "#a3541f", "stroke-width": 1.8 });
  G.line(gDiagBoth, B, D, { stroke: "#a3541f", "stroke-width": 1.8 });
  Q.tick(gDiagBoth, A, O, 1, "#2f6f8f");
  Q.tick(gDiagBoth, C, O, 1, "#2f6f8f");
  Q.tick(gDiagBoth, B, O, 2, "#a3541f");
  Q.tick(gDiagBoth, D, O, 2, "#a3541f");
  G.circle(gDiagBoth, O, 4.5, { fill: "#83401a", stroke: "#fffdf8", "stroke-width": 1.5 });
  G.txt(gDiagBoth, [O[0] + 12, O[1] - 10], "O", { "font-size": 16, "font-weight": 600 });

  var MODES = __MODES__;

  function setMode(m) {
    var btns = $("judgeModes").querySelectorAll("button");
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle("is-on", parseInt(btns[i].getAttribute("data-mode"), 10) === m);
    }
    gParaAB.style.display = (m === 0 || m === 2) ? "" : "none";
    gParaAD.style.display = (m === 0) ? "" : "none";
    gTickAB.style.display = (m === 1 || m === 2) ? "" : "none";
    gTickAD.style.display = (m === 1) ? "" : "none";
    gDiagAC.style.display = (m === 1 || m === 2) ? "" : "none";
    gAngles.style.display = (m === 3) ? "" : "none";
    gDiagBoth.style.display = (m === 4) ? "" : "none";
    $("judgeCond").innerHTML = "<b>" + MODES[m].cond + "</b>";
    G.chain({ root: $("judgeChain"), steps: MODES[m].steps });
  }

  $("judgeModes").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    setMode(parseInt(b.getAttribute("data-mode"), 10));
  });
  setMode(0);

  /* ---------- 屏 2：同一组 / 不同组 ---------- */
  var sameStage = $("sameStage");
  if (!sameStage) return;
  var L = { A: [40, 210], B: [250, 210], C: [300, 90], D: [90, 90] };
  var R = { A: [40, 210], B: [270, 210], C: [230, 90], D: [80, 90] };

  Q.poly(sameStage, [L.A, L.B, L.C, L.D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2 });
  Q.arrow(sameStage, G.lerp(L.A, L.B, 0.28), G.lerp(L.A, L.B, 0.46), 1);
  Q.arrow(sameStage, G.lerp(L.D, L.C, 0.28), G.lerp(L.D, L.C, 0.46), 1);
  Q.tick(sameStage, G.lerp(L.A, L.B, 0.6), G.lerp(L.A, L.B, 0.82), 1, "#a3541f");
  Q.tick(sameStage, G.lerp(L.D, L.C, 0.6), G.lerp(L.D, L.C, 0.82), 1, "#a3541f");
  G.txt(sameStage, [170, 30], "① 同一组对边", { "font-size": 15, fill: "#83401a", "font-weight": 600, "text-anchor": "middle" });
  G.txt(sameStage, [170, 54], "AB∥CD 且 AB＝CD", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" });
  G.txt(sameStage, [170, 242], "→ 平行四边形", { "font-size": 16, fill: "#4f6b3a", "font-weight": 600, "text-anchor": "middle" });

  var diffStage = $("diffStage");
  Q.poly(diffStage, [R.A, R.B, R.C, R.D], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2 });
  Q.arrow(diffStage, G.lerp(R.A, R.B, 0.28), G.lerp(R.A, R.B, 0.46), 1);
  Q.arrow(diffStage, G.lerp(R.D, R.C, 0.28), G.lerp(R.D, R.C, 0.46), 1);
  Q.tick(diffStage, G.lerp(R.A, R.D, 0.5), G.lerp(R.A, R.D, 0.72), 2, "#a3541f");
  Q.tick(diffStage, G.lerp(R.B, R.C, 0.5), G.lerp(R.B, R.C, 0.72), 2, "#a3541f");
  G.txt(diffStage, [170, 30], "② 不同一组对边", { "font-size": 15, fill: "#83401a", "font-weight": 600, "text-anchor": "middle" });
  G.txt(diffStage, [170, 54], "AB∥CD，AD＝BC", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" });
  G.txt(diffStage, [170, 242], "→ 等腰梯形，不是平行四边形", { "font-size": 15, fill: "#a33b24", "font-weight": 600, "text-anchor": "middle" });

  function setPair(p) {
    var btns = $("pairBar").querySelectorAll("button");
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle("is-on", btns[i].getAttribute("data-pair") === p);
    }
    var cards = $("pairGrid").querySelectorAll(".pair-card");
    for (var j = 0; j < cards.length; j++) {
      cards[j].classList.toggle("is-dim", cards[j].getAttribute("data-pair-fig") !== p);
    }
    if (p === "same") {
      $("pairReadout").innerHTML = "<b>同一组：AB∥CD 且 AB＝CD</b><small>这一组对边既平行又相等。连接 AC，用 SAS 证两个三角形全等，就能得到另一组对边平行，所以是平行四边形。</small>";
    } else {
      $("pairReadout").innerHTML = "<b>不同组：AB∥CD，AD＝BC</b><small>平行的是 AB 与 CD，相等的是 AD 与 BC。等腰梯形就满足这个条件，却不是平行四边形；判定③要求「同一组」对边平行且相等。</small>";
    }
  }

  $("pairBar").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    setPair(b.getAttribute("data-pair"));
  });
  setPair("diff");
})();
"""

MIS = mis_block([
    ("平行与相等不同组", "AB∥CD 且 AD＝BC 是<b>另一组</b>对边相等；等腰梯形就满足，却不是平行四边形。判定③必须是<b>同一组</b>对边平行且相等。"),
    ("拿对角线相等当判定", "对角线相等是<b>矩形</b>的性质；对角线互相垂直是<b>菱形</b>的性质；平行四边形只由「对角线互相平分」判定。"),
    ("只用一组对角相等", "「一组对角相等」不够；必须是<b>两组对角分别相等</b>，才能推出两组对边分别平行。"),
    ("把性质当判定", "已知平行四边形才能用「对边相等、对角相等」；要判定，必须先有判定条件，不能拿结论倒推条件。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
SCRIPT = SCRIPT.replace("__MODES__", "[" + ",\n    ".join(
    '{\n      cond: "%s",\n      steps: %s\n    }' % (m["cond"], _chain_js(m)) for m in MODES
) + "]")
