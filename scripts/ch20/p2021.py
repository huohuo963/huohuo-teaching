# -*- coding: utf-8 -*-
"""20.2.1 勾股定理的逆定理：判断直角三角形、构造全等证明。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _rad import RAD_CSS, RAD_JS
from _pyth import PYTH_CSS, PYTH_JS

TITLE = "勾股定理的逆定理"
SUBTITLE = "三边满足 a²＋b²＝c²，这个三角形就是直角三角形；c 必须是最长边。"

GOAL = "先找最长边，再算两短边平方和，最后比较。用 5-12-13、6-8-10、4-5-6、3-4-6 四组撞「只认勾股数」；再用 SSS 把逆定理证一遍。对应课本 p41–45。"

EXTRA_CSS = GEO_CSS + ALG_CSS + RAD_CSS + PYTH_CSS + r"""
  .inv-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .inv-row button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 40px; }
  .inv-row button:hover { border-color: var(--ochre); }
  .inv-row button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .inv-row button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .inv-row button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .inv-label { margin-top: 10px; font-size: 13px; color: var(--ink3); }
"""

_QUIZ = [
    {
        "stem": "三边长分别为 5、12、13 的三角形是（　）",
        "opts": [("直角三角形", True), ("锐角三角形", False), ("钝角三角形", False), ("不能确定", False)],
        "fb": "最长边 13；5²＋12²＝25＋144＝169＝13²，所以是直角三角形。",
    },
    {
        "stem": "三边长分别为 4、5、6 的三角形是（　）",
        "opts": [("直角三角形", False), ("锐角三角形", True), ("钝角三角形", False), ("不能确定", False)],
        "fb": "最长边 6；4²＋5²＝16＋25＝41，6²＝36，41＞36，所以最大角是锐角，不是直角三角形。",
    },
    {
        "stem": "用勾股定理的逆定理判断直角三角形，第一步应该（　）",
        "opts": [("找出最长边", True), ("随便选一条边当 c", False), ("先算三角形面积", False), ("先画直角", False)],
        "fb": "逆定理中的 c 是最长边；先找最长边，才能把两条较短边的平方和与它比较。",
    },
    {
        "stem": "逆定理证明中，构造的直角三角形与原三角形全等，依据是（　）",
        "opts": [("SSS", True), ("SAS", False), ("ASA", False), ("AAS", False)],
        "fb": "构造的三角形三边分别为 a、b、c，与原三角形三边分别相等，所以用 SSS。",
    },
    {
        "stem": "下列哪一组是勾股数（　）",
        "opts": [("6、8、10", True), ("4、5、6", False), ("5、12、14", False), ("1、2、3", False)],
        "fb": "6²＋8²＝36＋64＝100＝10²，且都是正整数；4-5-6、5-12-14、1-2-3 都不满足平方和关系。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>先找最长边，再判断</h2></div>
    <p class="sec-sub">先选一组三边，再点「最长边」，最后点「判断」。不找最长边，机器不给结论。</p>
    <div class="card">
      <div class="stage"><svg id="invStage" viewBox="0 0 680 440" role="img" aria-label="由三边判断直角三角形"></svg></div>
      <div class="inv-row" id="invPresets">
        <button type="button" data-a="5" data-b="12" data-c="13" class="is-on">5-12-13</button>
        <button type="button" data-a="6" data-b="8" data-c="10">6-8-10</button>
        <button type="button" data-a="4" data-b="5" data-c="6">4-5-6</button>
        <button type="button" data-a="3" data-b="4" data-c="6">3-4-6</button>
      </div>
      <div class="inv-label">这一步先做：点出最长边</div>
      <div class="inv-row" id="invLongest"></div>
      <div class="inv-row"><button type="button" id="invGo">判断</button></div>
      <div class="readout" id="invReadout"></div>
      <div id="invChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>逆定理的证明：构造一个直角三角形</h2></div>
    <p class="sec-sub">已知 a²＋b²＝c²。先按 a、b 作一个直角三角形，它的斜边正好是 c；再用 SSS 说明两个三角形全等。</p>
    <div class="card">
      <div class="stage"><svg id="proofStage" viewBox="0 0 680 380" role="img" aria-label="逆定理的证明"></svg></div>
      <div class="readout" id="proofReadout"></div>
      <p class="grid-hint">三组对应边用同一种颜色标出：<b>AB 与 A′B′</b>、<b>BC 与 B′C′</b>、<b>CA 与 C′A′</b>。</p>
      <div id="proofChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      逆定理四步：<b>找最长边 → 算两短边平方和 → 算最长边平方 → 比较</b>。相等是直角三角形；不相等就不是。勾股数必须是正整数，同乘一个正整数仍然是勾股数。
      <p class="transfer"><b>最容易丢分：</b>只凭「5、12、13 是勾股数」就下结论；把最长边找错；证明时只写「因为 a²＋b²＝c²，所以是直角三角形」，没有构造与全等。</p>
      <div class="exam">
        <b>长春真题回看：</b>2022 年第 18 题在 5×5 网格里先判断 △ABC 的形状，用的就是逆定理；2021 年第 20 题、2025 年第 19 题也都在网格里算平方和。长春卷要的是「先算、再比、后判断」的过程。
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
  <h2>教师模式 · 20.2.1 勾股定理的逆定理</h2>
  <p>2024 人教版八下第二十章 20.2 第 1 课时（p41–45）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解逆定理：三边满足 a²＋b²＝c²（c 为最长边）的三角形是直角三角形；会按「找最长边 → 算平方和 → 比较」判断；知道逆定理的证明用构造法与 SSS。</p>

  <h3>3 分钟开场</h3>
  <p>先给 5、12、13，学生可能说「这是勾股数，所以是直角三角形」。追问：凭什么？让学生把 25＋144＝169 写出来。再给 4、5、6，看学生会不会也算一遍，而不是凭感觉。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>逆定理：若 a²＋b²＝c²（c 最长），则 △ABC 是直角三角形。</li>
    <li>判断四步：找最长边 → 算两短边平方和 → 算最长边平方 → 比较。</li>
    <li>证明：作 Rt△A′B′C′（直角边 a、b）→ 勾股定理得 A′B′＝c → SSS → ∠C＝90°。</li>
    <li>勾股数：能成为直角三角形三边长的三个正整数；同乘正整数仍是勾股数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>「只认勾股数」是最顽固的错误：学生记住 5、12、13，遇到 4、5、6 也凭感觉。屏幕上必须先点最长边、再点判断，机器才给结论；4-5-6 的 41≠36 会逼学生把比较写出来。</p>

  <h3>易错点</h3>
  <ol>
    <li>只凭勾股数下结论，不验证。</li>
    <li>最长边找错，把斜边当任意边。</li>
    <li>证明不严谨，缺少构造与全等。</li>
    <li>把小数或非正整数当勾股数。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2022 年长春第 18 题在网格里判断三角形形状，就是逆定理；2021、2025 的网格题也先算平方和。要求学生写「因为……＝……，所以……」，不要只写结论。</p>

  <h3>课后 1 题</h3>
  <p>三边为 9、12、15，判断是不是直角三角形。答：9²＋12²＝81＋144＝225＝15²，是直角三角形。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + RAD_JS + PYTH_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var inv = $("invStage");
  if (!inv) return;

  var U = 26;
  var invG = C6.svg("g", { transform: "translate(340,240) scale(1.3) translate(-340,-240)" }, inv);
  var invTri = P.poly(invG, [[0, 0], [0, 0], [0, 0]], { fill: "#fbf5e8", stroke: "#83401a", "stroke-width": 2.2 });
  var invRight = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, invG);
  var invLabA = G.txt(invG, [0, 0], "", { "font-size": 22, "font-weight": 600, fill: "#a3541f" });
  var invLabB = G.txt(invG, [0, 0], "", { "font-size": 22, "font-weight": 600, fill: "#2f6f8f" });
  var invLabC = G.txt(invG, [0, 0], "", { "font-size": 22, "font-weight": 600, fill: "#4f6b3a" });

  var cur = { a: 5, b: 12, c: 13 }, longestOk = false;

  function sideLabel(V, P, Q, d) {
    var u = G.unit(G.sub(P, Q)), n = [-u[1], u[0]];
    var mid = [(P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2];
    if (G.dot(n, G.sub(V, mid)) > 0) n = [-n[0], -n[1]];
    return [mid[0] + n[0] * d, mid[1] + n[1] * d + 5];
  }

  function drawInv(a, b, c) {
    cur = { a: a, b: b, c: c };
    longestOk = false;
    var P1 = [120, 360], P2 = [120 + c * U, 360];
    var x = (a * a + c * c - b * b) / (2 * c);
    var y = Math.sqrt(a * a - x * x);
    var P3 = [120 + x * U, 360 - y * U];
    P.setPoly(invTri, [P1, P2, P3]);
    invRight.setAttribute("d", "");

    var posC = sideLabel(P3, P1, P2, 24);
    var posA = sideLabel(P2, P1, P3, 22);
    var posB = sideLabel(P1, P2, P3, 22);
    invLabC.textContent = String(c); invLabC.setAttribute("x", posC[0]); invLabC.setAttribute("y", posC[1]);
    invLabA.textContent = String(a); invLabA.setAttribute("x", posA[0]); invLabA.setAttribute("y", posA[1]);
    invLabB.textContent = String(b); invLabB.setAttribute("x", posB[0]); invLabB.setAttribute("y", posB[1]);

    var box = $("invReadout");
    box.className = "readout";
    box.innerHTML = "<b>三边：" + a + "、" + b + "、" + c + "</b><small>先点出最长边，再点「判断」。</small>";

    var host = $("invLongest");
    host.innerHTML = "";
    var sides = [{ k: "a", v: a }, { k: "b", v: b }, { k: "c", v: c }];
    sides.forEach(function (s) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.setAttribute("data-side", s.k);
      btn.setAttribute("data-val", String(s.v));
      btn.textContent = s.v + "（边 " + s.k + "）";
      btn.addEventListener("click", function () {
        var bs = host.querySelectorAll("button");
        for (var i = 0; i < bs.length; i++) bs[i].classList.remove("is-ok", "is-bad", "is-on");
        var maxV = Math.max(a, b, c);
        if (s.v === maxV) {
          btn.classList.add("is-ok");
          longestOk = true;
          box.className = "readout ok";
          box.innerHTML = "<b>最长边是 " + maxV + "</b><small>把它作为 c，另外两条是较短的边。现在可以点「判断」。</small>";
        } else {
          btn.classList.add("is-bad");
          longestOk = false;
          box.className = "readout err";
          box.innerHTML = "<b>最长边不是 " + s.v + "</b><small>三边中最大的是 " + maxV + "；先找最大的那条。</small>";
        }
      });
      host.appendChild(btn);
    });
    G.chainGet("invChain").go(0);
  }

  $("invPresets").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    var bs = $("invPresets").querySelectorAll("button");
    for (var i = 0; i < bs.length; i++) bs[i].classList.toggle("is-on", bs[i] === b);
    drawInv(parseInt(b.getAttribute("data-a"), 10), parseInt(b.getAttribute("data-b"), 10), parseInt(b.getAttribute("data-c"), 10));
  });

  var invChain = G.chain({
    root: $("invChain"),
    steps: [
      { expr: "找最长边", basis: "依据：逆定理中的 c 必须是最长边" },
      { expr: "算两条较短边的平方和", basis: "依据：先算 a²＋b²" },
      { expr: "算最长边的平方", basis: "依据：再算 c²" },
      { expr: "比较两个结果", basis: "依据：相等才是直角三角形" },
      { expr: "相等 → 直角三角形；不等 → 不是", basis: "依据：勾股定理的逆定理" }
    ]
  });
  G.chainGet = function (id) { return id === "invChain" ? invChain : null; };

  $("invGo").addEventListener("click", function () {
    if (!longestOk) {
      var box0 = $("invReadout");
      box0.className = "readout err";
      box0.innerHTML = "<b>先找出最长边</b><small>不找最长边，就不知道拿谁和平方和比较。</small>";
      return;
    }
    var a = cur.a, b = cur.b, c = cur.c;
    var arr = [{ k: "a", v: a }, { k: "b", v: b }, { k: "c", v: c }].sort(function (x, y) { return x.v - y.v; });
    var s1 = arr[0].v * arr[0].v, s2 = arr[1].v * arr[1].v, s3 = arr[2].v * arr[2].v;
    var box = $("invReadout");
    box.className = "readout";
    if (s1 + s2 === s3) {
      box.className = "readout ok";
      box.innerHTML = "<b>是直角三角形</b><small>" + arr[0].v + "²＋" + arr[1].v + "²＝" + s1 + "＋" + s2 + "＝" + s3 + "＝" + arr[2].v + "²。</small>";
      var P3;
      var P1 = [120, 360], P2 = [120 + c * U, 360];
      var x = (a * a + c * c - b * b) / (2 * c), y = Math.sqrt(a * a - x * x);
      P3 = [120 + x * U, 360 - y * U];
      invRight.setAttribute("d", G.rightMark(P3, G.unit(G.sub(P1, P3)), G.unit(G.sub(P2, P3)), 14));
    } else {
      box.className = "readout err";
      box.innerHTML = "<b>不是直角三角形</b><small>" + arr[0].v + "²＋" + arr[1].v + "²＝" + (s1 + s2) + "，" + arr[2].v + "²＝" + s3 + "；" + (s1 + s2) + (s1 + s2 > s3 ? "＞" : "＜") + s3 + "，不相等。</small>";
    }
    invChain.go(4);
  });

  drawInv(5, 12, 13);

  /* ---------- 屏 2：逆定理的证明 ---------- */
  var pv = $("proofStage");
  if (!pv) return;
  var V = 30;
  var C = [90, 300], B = [90 + 3 * V, 300], A = [90, 300 - 4 * V];
  var C2 = [380, 300], B2 = [380 + 3 * V, 300], A2 = [380, 300 - 4 * V];
  var proofG = C6.svg("g", { transform: "translate(340,190) scale(1.5) translate(-280,-240)" }, pv);
  P.poly(proofG, [A, B, C], { fill: "#fbf5e8", stroke: "#c9b48f", "stroke-width": 1.4 });
  P.poly(proofG, [A2, B2, C2], { fill: "#fbf5e8", stroke: "#c9b48f", "stroke-width": 1.4 });
  var pAB = C6.svg("line", { x1: A[0], y1: A[1], x2: B[0], y2: B[1], stroke: "#4f6b3a", "stroke-width": 3 }, proofG);
  var pBC = C6.svg("line", { x1: B[0], y1: B[1], x2: C[0], y2: C[1], stroke: "#2f6f8f", "stroke-width": 3 }, proofG);
  var pCA = C6.svg("line", { x1: C[0], y1: C[1], x2: A[0], y2: A[1], stroke: "#a3541f", "stroke-width": 3 }, proofG);
  var qAB = C6.svg("line", { x1: A2[0], y1: A2[1], x2: B2[0], y2: B2[1], stroke: "#4f6b3a", "stroke-width": 3 }, proofG);
  var qBC = C6.svg("line", { x1: B2[0], y1: B2[1], x2: C2[0], y2: C2[1], stroke: "#2f6f8f", "stroke-width": 3 }, proofG);
  var qCA = C6.svg("line", { x1: C2[0], y1: C2[1], x2: A2[0], y2: A2[1], stroke: "#a3541f", "stroke-width": 3 }, proofG);
  var rightC2 = C6.svg("path", { d: G.rightMark(C2, [1, 0], [0, -1], 14), fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, proofG);
  var rightC = C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.8 }, proofG);
  G.txt(proofG, [120, 330], "3", { "font-size": 20, "font-weight": 600 });
  G.txt(proofG, [72, 244], "4", { "font-size": 20, "font-weight": 600 });
  G.txt(proofG, [136, 240], "5", { "font-size": 20, "font-weight": 600, fill: "#4f6b3a" });
  G.txt(proofG, [410, 330], "3", { "font-size": 20, "font-weight": 600 });
  G.txt(proofG, [362, 244], "4", { "font-size": 20, "font-weight": 600 });
  G.txt(proofG, [426, 240], "5", { "font-size": 20, "font-weight": 600, fill: "#4f6b3a" });
  G.txt(proofG, [130, 150], "△ABC（已知）", { "font-size": 18, fill: "#83401a", "text-anchor": "middle" });
  G.txt(proofG, [420, 150], "Rt△A′B′C′（构造）", { "font-size": 18, fill: "#83401a", "text-anchor": "middle" });
  G.txt(proofG, [282, 214], "a²＋b²＝c²", { "font-size": 17, fill: "#835f33" });

  function proofStep(n) {
    var dim = "0.28";
    pAB.setAttribute("opacity", n >= 2 ? "1" : "0.55");
    pBC.setAttribute("opacity", n >= 3 ? "1" : "0.55");
    pCA.setAttribute("opacity", n >= 3 ? "1" : "0.55");
    qAB.setAttribute("opacity", n >= 2 ? "1" : "0.55");
    qBC.setAttribute("opacity", n >= 3 ? "1" : "0.55");
    qCA.setAttribute("opacity", n >= 3 ? "1" : "0.55");
    if (n >= 4) rightC.setAttribute("d", G.rightMark(C, [1, 0], [0, -1], 14));
    else rightC.setAttribute("d", "");
    var box = $("proofReadout");
    box.className = "readout";
    if (n === 0) box.innerHTML = "<b>已知：△ABC 中，AB＝c，BC＝a，CA＝b，且 a²＋b²＝c²</b><small>目标：证明 △ABC 是直角三角形，即 ∠C＝90°。</small>";
    else if (n === 1) box.innerHTML = "<b>作 Rt△A′B′C′，使 ∠C′＝90°，B′C′＝a，A′C′＝b</b><small>依据：过一点可以作已知直线的垂线，并在射线上截取指定长度。</small>";
    else if (n === 2) box.innerHTML = "<b>由勾股定理，A′B′²＝a²＋b²＝c²，所以 A′B′＝c</b><small>依据：在 Rt△A′B′C′ 中，两条直角边是 a、b。</small>";
    else if (n === 3) box.innerHTML = "<b>AB＝A′B′＝c，BC＝B′C′＝a，CA＝C′A′＝b，所以 △ABC≌△A′B′C′（SSS）</b><small>依据：三边分别相等的两个三角形全等。</small>";
    else box.innerHTML = "<b>所以 ∠C＝∠C′＝90°，△ABC 是直角三角形</b><small>依据：全等三角形对应角相等。</small>";
    box.setAttribute("data-step", String(n));
    if (n === 0) box.className = "readout";
  }

  G.chain({
    root: $("proofChain"),
    steps: [
      { expr: "已知 a²＋b²＝c²", basis: "依据：题设三边关系" },
      { expr: "构造 Rt△A′B′C′（直角边 a、b）", basis: "依据：作垂线、截取指定长度" },
      { expr: "勾股定理得 A′B′＝c", basis: "依据：a²＋b²＝c²，开方取正" },
      { expr: "SSS 得 △ABC≌△A′B′C′", basis: "依据：三边分别相等" },
      { expr: "∠C＝∠C′＝90°", basis: "依据：全等三角形对应角相等" }
    ],
    onStep: proofStep
  });
  proofStep(0);
})();
"""

MIS = mis_block([
    ("只认勾股数，不验证", "5、12、13 是勾股数，也要写出 <b>25＋144＝169</b>；4、5、6 看着像，但 41≠36。"),
    ("最长边找错", "逆定理中的 c 必须是<b>最长边</b>；把 12 当 c、拿 5²＋13² 去比，结论一定错。"),
    ("证明不严谨", "不能只写「因为 a²＋b²＝c²，所以是直角三角形」；要<b>构造直角三角形</b>，再用 SSS 证明全等。"),
    ("勾股数定义不清", "勾股数必须是<b>三个正整数</b>；小数不算，同乘一个正整数仍然是勾股数。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
