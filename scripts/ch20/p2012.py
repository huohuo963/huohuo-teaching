# -*- coding: utf-8 -*-
"""20.1.2 勾股定理的应用：求边长、分类讨论、梯子问题。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _rad import RAD_CSS, RAD_JS
from _pyth import PYTH_CSS, PYTH_JS

TITLE = "勾股定理的应用"
SUBTITLE = "已知两边求第三边：先确定斜边，再代入 a²＋b²＝c²；两边不确定时要分类讨论。"

GOAL = "切换「求斜边 / 求直角边 / 已知 3 和 4」，把 5-12-13、8-15-17 算熟；再拖梯子，让顶端只停在 12 或 5，体会斜边不变。对应课本 p33–37。"

EXTRA_CSS = GEO_CSS + ALG_CSS + RAD_CSS + PYTH_CSS + r"""
  .calc-note { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .calc-note b { color: var(--brand); }
  .case-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .case-row button { padding: 9px 15px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 42px; }
  .case-row button:hover { border-color: var(--ochre); }
  .case-row button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "直角三角形的斜边为 13，一条直角边为 5，另一条直角边为（　）",
        "opts": [("12", True), ("8", False), ("14", False), ("18", False)],
        "fb": "13²－5²＝169－25＝144，另一条直角边＝√144＝12。",
    },
    {
        "stem": "直角三角形的两条直角边为 8、15，斜边为（　）",
        "opts": [("17", True), ("23", False), ("16", False), ("7", False)],
        "fb": "8²＋15²＝64＋225＝289，斜边＝√289＝17。",
    },
    {
        "stem": "已知直角三角形的两边长分别为 3、4，第三边长是（　）",
        "opts": [("5", False), ("5 或 √7", True), ("7", False), ("1", False)],
        "fb": "3、4 都是直角边时，第三边＝5；4 是斜边、3 是直角边时，第三边＝√(4²－3²)＝√7。所以要分类讨论。",
    },
    {
        "stem": "梯子长 13，底端离墙 5，顶端离地面高（　）",
        "opts": [("12", True), ("8", False), ("18", False), ("14", False)],
        "fb": "墙与地面成直角，梯子是斜边：13²－5²＝144，高＝12。",
    },
    {
        "stem": "直角三角形的两边长为 6、8，第三边（　）",
        "opts": [("一定是 10", False), ("一定是 14", False), ("是 10 或 2√7", True), ("不存在", False)],
        "fb": "若 6、8 都是直角边，第三边＝10；若 8 是斜边，第三边＝√(8²－6²)＝√28＝2√7。所以不能只写 10。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>已知两边，求第三边</h2></div>
    <p class="sec-sub">先点一个情形，再看读数里的「谁平方、谁开方」。注意：两条边都已知时，要先确定哪条是斜边。</p>
    <div class="card">
      <div class="stage"><svg id="calcStage" viewBox="0 0 680 380" role="img" aria-label="直角三角形求第三边"></svg></div>
      <div class="case-row" id="calcBtns">
        <button type="button" data-case="hyp" class="is-on">求斜边：直角边 5、12</button>
        <button type="button" data-case="leg">求直角边：斜边 13、直角边 5</button>
        <button type="button" data-case="two">已知两边 3 和 4</button>
      </div>
      <div class="readout" id="calcReadout"></div>
      <div class="pick" data-pick>
        <span class="qline">已知直角三角形的两边 3、4，第三边一定是 5 吗？</span>
        <button type="button" data-ok="0">一定是 5</button>
        <button type="button" data-ok="1">不一定，可能是 5 或 √7</button>
        <div class="pick__fb" data-fb="3、4 都是直角边时，第三边＝5；4 是斜边时，第三边＝√(4²－3²)＝√7。题目没有说哪条是斜边，所以要分类。"></div>
      </div>
      <p class="calc-note"><b>分类讨论：</b>已知两边求第三边，先问一句「谁是斜边」。</p>
      <div id="calcChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>梯子问题：斜边不变</h2></div>
    <p class="sec-sub">拖动梯子顶端，只会在「高 12」和「高 5」两个整数位置停下。看底端怎样从 5 变到 12。</p>
    <div class="card">
      <div class="stage"><svg id="ladderStage" viewBox="0 0 680 440" role="img" aria-label="梯子靠墙"></svg></div>
      <div class="readout" id="ladderReadout"></div>
      <p class="calc-note">墙与地面成直角，<b>梯子长度 13 始终是斜边</b>；顶端下滑，底端外移。</p>
      <div id="ladderChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      求第三边三步：<b>定斜边 → 代公式 → 开方取正</b>。两边都已知且没说谁是斜边时，必须分类讨论。
      <p class="transfer"><b>最容易丢分：</b>把斜边当直角边；只写 5 漏掉 √7；实际问题里找不到直角；开方后取负值。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 23 题在矩形动点问题里用勾股定理求线段、列方程；2024 年第 14 题把勾股定理放进半圆与相似的综合题。勾股定理是求线段的工具，前提是找准直角三角形。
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
  <h2>教师模式 · 20.1.2 勾股定理的应用</h2>
  <p>2024 人教版八下第二十章 20.1 第 2 课时（p33–37）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会用勾股定理求直角三角形的第三边；已知两边没说斜边时，会分类讨论；会把梯子、旗杆等实际问题抽象成直角三角形。</p>

  <h3>3 分钟开场</h3>
  <p>先算斜边 13、直角边 5 的另一直角边。学生若写 8，提醒：13²－5²＝144，开方是 12。再问：已知两边 3、4，第三边一定是 5 吗？让学生自己发现 4 也可能是斜边。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>求斜边：c²＝a²＋b²。</li>
    <li>求直角边：b²＝c²－a²。</li>
    <li>两边不确定：分「3、4 都是直角边」与「4 是斜边」两种情况。</li>
    <li>梯子问题：墙与地面成直角，梯子是斜边，长度不变。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>分类讨论漏解是最隐蔽的丢分点：只写 5，不写 √7。课堂上先不纠正，让学生点「一定是 5」的选项，机器给出反例，再让他们补第二种情况。</p>

  <h3>易错点</h3>
  <ol>
    <li>斜边与直角边混淆。</li>
    <li>两边不确定时漏解。</li>
    <li>实际问题中找不到直角与斜边。</li>
    <li>开方取负值或忘记开方。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2023 年长春第 23 题在矩形动点中用勾股定理列方程；2024 年长春第 14 题把勾股定理与相似、圆结合。求线段长的第一步都是「找出直角三角形」。</p>

  <h3>课后 1 题</h3>
  <p>直角三角形斜边 17，一条直角边 8，求另一直角边。答：17²－8²＝289－64＝225，另一直角边＝15。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + RAD_JS + PYTH_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var calcSvg = $("calcStage");
  if (!calcSvg) return;

  var U = 14;
  var C0 = [120, 300], B0 = [120 + 12 * U, 300], A0 = [120, 300 - 5 * U];
  var calcG = C6.svg("g", { transform: "translate(340,190) scale(1.8) translate(-204,-265)" }, calcSvg);
  P.poly(calcG, [A0, B0, C0], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
  C6.svg("path", { d: G.rightMark(C0, [1, 0], [0, -1], 14), fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, calcG);
  var calcLabH = G.txt(calcG, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#a3541f" });
  var calcLabV = G.txt(calcG, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#2f6f8f" });
  var calcLabC = G.txt(calcG, [0, 0], "", { "font-size": 20, "font-weight": 600, fill: "#4f6b3a" });
  var calcNote = G.txt(calcSvg, [340, 50], "", { "font-size": 15, fill: "#5f5443" });

  function setCase(key) {
    var bs = $("calcBtns").querySelectorAll("button");
    for (var i = 0; i < bs.length; i++) bs[i].classList.toggle("is-on", bs[i].getAttribute("data-case") === key);
    var box = $("calcReadout");
    if (key === "hyp") {
      calcLabH.textContent = "5"; calcLabH.setAttribute("x", (A0[0] + C0[0]) / 2 - 20); calcLabH.setAttribute("y", (A0[1] + C0[1]) / 2 + 6);
      calcLabV.textContent = "12"; calcLabV.setAttribute("x", (C0[0] + B0[0]) / 2); calcLabV.setAttribute("y", 330);
      calcLabC.textContent = "?"; calcLabC.setAttribute("x", (A0[0] + B0[0]) / 2 + 20); calcLabC.setAttribute("y", (A0[1] + B0[1]) / 2);
      calcNote.textContent = "已知两条直角边 5、12，求斜边";
      box.className = "readout";
      box.innerHTML = "<b>c²＝5²＋12²＝25＋144＝169，c＝13</b><small>斜边是直角所对的边，最长。</small>";
    } else if (key === "leg") {
      calcLabH.textContent = "5"; calcLabH.setAttribute("x", (A0[0] + C0[0]) / 2 - 20); calcLabH.setAttribute("y", (A0[1] + C0[1]) / 2 + 6);
      calcLabV.textContent = "?"; calcLabV.setAttribute("x", (C0[0] + B0[0]) / 2); calcLabV.setAttribute("y", 330);
      calcLabC.textContent = "13"; calcLabC.setAttribute("x", (A0[0] + B0[0]) / 2 + 20); calcLabC.setAttribute("y", (A0[1] + B0[1]) / 2);
      calcNote.textContent = "已知斜边 13、一条直角边 5，求另一条直角边";
      box.className = "readout";
      box.innerHTML = "<b>b²＝13²－5²＝169－25＝144，b＝12</b><small>求直角边时，用斜边平方减去已知直角边平方。</small>";
    } else {
      calcLabH.textContent = "3"; calcLabH.setAttribute("x", (A0[0] + C0[0]) / 2 - 20); calcLabH.setAttribute("y", (A0[1] + C0[1]) / 2 + 6);
      calcLabV.textContent = "4"; calcLabV.setAttribute("x", (C0[0] + B0[0]) / 2); calcLabV.setAttribute("y", 330);
      calcLabC.textContent = "?"; calcLabC.setAttribute("x", (A0[0] + B0[0]) / 2 + 20); calcLabC.setAttribute("y", (A0[1] + B0[1]) / 2);
      calcNote.textContent = "已知两边 3、4，第三边要看谁是斜边";
      box.className = "readout";
      box.innerHTML = "<b>第三边是 5 或 " + P.rad(7) + "</b><small>若 3、4 都是直角边，第三边＝5；若 4 是斜边，第三边＝√(4²－3²)＝" + P.rad(7) + "。</small>";
    }
  }
  $("calcBtns").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    setCase(b.getAttribute("data-case"));
  });
  G.chain({
    root: $("calcChain"),
    steps: [
      { expr: "a²＋b²＝c²", basis: "依据：勾股定理，a、b 是直角边，c 是斜边" },
      { expr: "先确定哪条边是斜边", basis: "依据：斜边是直角所对的边，最长" },
      { expr: "代入、开方，取正数", basis: "依据：边长为正，算术平方根非负" }
    ]
  });
  setCase("hyp");

  /* ---------- 屏 2：梯子 ---------- */
  var ladder = $("ladderStage");
  if (!ladder) return;
  var LU = 24, wallX = 200, groundY = 380;
  C6.svg("line", { x1: wallX, y1: 30, x2: wallX, y2: groundY, stroke: "#8f8069", "stroke-width": 3 }, ladder);
  C6.svg("line", { x1: 70, y1: groundY, x2: 640, y2: groundY, stroke: "#8f8069", "stroke-width": 3 }, ladder);
  C6.svg("path", { d: G.rightMark([wallX, groundY], [1, 0], [0, -1], 16), fill: "none", stroke: "#83401a", "stroke-width": 2 }, ladder);
  G.txt(ladder, [wallX - 34, 300], "墙", { "font-size": 20, fill: "#96886f" });
  G.txt(ladder, [580, groundY + 30], "地面", { "font-size": 20, fill: "#96886f" });

  var ladLine = C6.svg("line", { x1: wallX, y1: 92, x2: 320, y2: groundY, stroke: "#83401a", "stroke-width": 5, "stroke-linecap": "round" }, ladder);
  var ladBase = C6.svg("circle", { cx: 320, cy: groundY, r: 8, fill: "#83401a" }, ladder);
  var ladLabH = G.txt(ladder, [wallX - 24, 98], "12", { "font-size": 22, "font-weight": 600 });
  var ladLabB = G.txt(ladder, [320, groundY + 30], "5", { "font-size": 22, "font-weight": 600 });
  var ladLabC = G.txt(ladder, [0, 0], "13", { "font-size": 22, "font-weight": 600, fill: "#4f6b3a" });
  var ladHit = G.circle(ladder, [wallX, 92], 22, { fill: "transparent", "data-snap": "2" });
  var ladRing = G.circle(ladder, [wallX, 92], 11, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2.5 });

  function drawLadder(h) {
    var base = Math.sqrt(13 * 13 - h * h);
    var topY = groundY - h * LU, baseX = wallX + base * LU;
    ladLine.setAttribute("y1", topY);
    ladLine.setAttribute("x2", baseX);
    ladBase.setAttribute("cx", baseX);
    ladLabH.textContent = String(h);
    ladLabH.setAttribute("y", topY + 6);
    ladLabB.textContent = String(base);
    ladLabB.setAttribute("x", baseX);
    ladLabC.setAttribute("x", (wallX + baseX) / 2 + 18);
    ladLabC.setAttribute("y", (topY + groundY) / 2 - 8);
    ladHit.setAttribute("cy", topY);
    ladRing.setAttribute("cy", topY);
    var box = $("ladderReadout");
    box.className = "readout";
    if (h === 12) {
      box.innerHTML = "<b>顶端高 12，底端离墙 5；梯子长 13</b><small>13²＝12²＋5²；169＝144＋25。</small>";
    } else {
      box.innerHTML = "<b>顶端高 5，底端离墙 12；梯子长 13</b><small>13²＝5²＋12²；顶端下滑 7，底端外移 7。</small>";
    }
  }
  G.drag(ladder, ladHit, function (p) {
    var y = C6.clamp(p.y, 92, 260);
    y = Math.abs(y - 92) < Math.abs(y - 260) ? 92 : 260;
    drawLadder(y === 92 ? 12 : 5);
  });
  drawLadder(12);

  G.chain({
    root: $("ladderChain"),
    steps: [
      { expr: "梯子长度不变：斜边 c＝13", basis: "依据：梯子长度固定，墙与地面成直角" },
      { expr: "顶端下滑到高 5：b＝5", basis: "依据：顶端沿墙下滑，高度变成 5" },
      { expr: "底端 a＝√(13²－5²)＝√144＝12", basis: "依据：求直角边用 c²－b²，再开方" }
    ]
  });
})();
"""

MIS = mis_block([
    ("分类讨论漏解", "已知两边 3、4，第三边是 <b>5 或 √7</b>；不要只写 5，题目没说哪条是斜边。"),
    ("斜边与直角边混淆", "求直角边要用 <b>c²－a²</b>，不是 a²＋b²；先确认 c 是斜边。"),
    ("实际问题找不到直角", "梯子问题里墙与地面成直角，<b>梯子是斜边</b>；不要把底端距离当斜边。"),
    ("开方取负或忘记开方", "边长取算术平方根，<b>只取正数</b>；算出 144 后还要开方得 12。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
