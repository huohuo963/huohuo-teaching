# -*- coding: utf-8 -*-
"""15.2.2 用坐标表示轴对称（2 屏：拖点看坐标 / 作四边形的对称图形）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "用坐标表示轴对称"
SUBTITLE = "关于 x 轴对称：横坐标不变，纵坐标互为相反数；关于 y 轴对称：纵坐标不变，横坐标互为相反数。"

GOAL = "本节把「轴对称」翻译成坐标语言：点 P(x, y) 关于 x 轴的对称点是 (x, −y)，关于 y 轴的对称点是 (−x, y)。拖动点看符号变化，再用坐标作四边形的对称图形。对应课本 p75–77。"

EXTRA_CSS = GEO_CSS + r"""
  .coord-table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .coord-table th, .coord-table td { border: 1px solid var(--line); padding: 8px 9px; text-align: center; }
  .coord-table th { background: #f7f1e4; color: var(--brand-deep); }
  .coord-table td.name { font-family: var(--serif); font-size: 16px; color: var(--brand-deep); }
  .coord-table td.hot { background: #fbf5e8; font-weight: 600; }
"""

_QUIZ = [
    {
        "stem": "点 P(3, −2) 关于 x 轴对称的点的坐标是（　）",
        "opts": [
            ("(3, 2)", True),
            ("(−3, −2)", False),
            ("(−3, 2)", False),
            ("(2, −3)", False),
        ],
        "fb": "关于 x 轴对称，横坐标不变、纵坐标变相反数：3 不变，−2 变 2，得 (3, 2)。",
    },
    {
        "stem": "点 A(−4, 5) 关于 y 轴对称的点的坐标是（　）",
        "opts": [
            ("(4, 5)", True),
            ("(−4, −5)", False),
            ("(4, −5)", False),
            ("(5, −4)", False),
        ],
        "fb": "关于 y 轴对称，纵坐标不变、横坐标变相反数：5 不变，−4 变 4，得 (4, 5)。",
    },
    {
        "stem": "点 P(x, y) 在第二象限，它关于 x 轴的对称点在第（　）象限。",
        "opts": [
            ("一", False),
            ("二", False),
            ("三", True),
            ("四", False),
        ],
        "fb": "第二象限 x＜0、y＞0；关于 x 轴对称后为 (x, −y)，即 x＜0、−y＜0，落在第三象限。",
    },
    {
        "stem": "点 P(0, −3) 关于 y 轴对称的点是（　）",
        "opts": [
            ("(0, 3)", False),
            ("(0, −3)", True),
            ("(0, 3) 或 (0, −3)", False),
            ("不存在", False),
        ],
        "fb": "点 (0, −3) 在 y 轴上，关于 y 轴的对称点就是它自己：(0, −3)。对称轴上的点是对应点重合的特殊情况。",
    },
    {
        "stem": "把点 P(2, 5) 先关于 x 轴对称，再关于 y 轴对称，最后得到的点是（　）",
        "opts": [
            ("(2, 5)", False),
            ("(−2, −5)", True),
            ("(−2, 5)", False),
            ("(2, −5)", False),
        ],
        "fb": "关于 x 轴对称得 (2, −5)，再关于 y 轴对称得 (−2, −5)。两次对称相当于关于原点对称。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>拖动点 P，看三组坐标</h2></div>
    <p class="sec-sub">点吸附在整数格点上。拖动时同时看 P、P 关于 x 轴的对称点、P 关于 y 轴的对称点，注意哪个坐标变了、哪个没变。</p>
    <div class="card">
      <div class="stage"><svg id="ptStage" viewBox="0 0 680 420" role="img" aria-label="点在坐标系中关于坐标轴对称"></svg></div>
      <div class="readout" id="ptReadout"></div>
      <table class="coord-table" id="ptTable">
        <thead><tr><th>点</th><th>坐标</th><th>与 P 的关系</th></tr></thead>
        <tbody>
          <tr><td class="name">P</td><td id="pCell">(2, 1)</td><td>原来的点</td></tr>
          <tr><td class="name">P₁</td><td id="pxCell">(2, −1)</td><td>关于 x 轴对称：横不变，纵相反</td></tr>
          <tr><td class="name">P₂</td><td id="pyCell">(−2, 1)</td><td>关于 y 轴对称：纵不变，横相反</td></tr>
        </tbody>
      </table>
      <p class="note"><b>课本 p75：</b>点（x，y）关于 x 轴对称的点的坐标为（x，−y）；关于 y 轴对称的点的坐标为（−x，y）。记忆口诀：<b>关于谁对称，谁不变，另一个变相反数</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>作四边形关于坐标轴的对称图形</h2></div>
    <p class="sec-sub">先算坐标，再描点，最后连线。切换「关于 x 轴」「关于 y 轴」，对照下表检查每个顶点。</p>
    <div class="card">
      <div class="chiprow" id="axisPick">
        <button class="chip is-on" type="button" data-axis="x">关于 x 轴对称</button>
        <button class="chip" type="button" data-axis="y">关于 y 轴对称</button>
      </div>
      <div class="stage"><svg id="quadStage" viewBox="0 0 680 420" role="img" aria-label="四边形关于坐标轴的对称图形"></svg></div>
      <div class="readout" id="quadReadout"></div>
      <table class="coord-table" id="quadTable">
        <thead><tr><th>顶点</th><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead>
        <tbody>
          <tr><td class="name">原坐标</td><td>(−3, 1)</td><td>(−1, 3)</td><td>(2, 2)</td><td>(1, −1)</td></tr>
          <tr><td class="name" id="quadAxisName">关于 x 轴</td><td id="qA">(−3, −1)</td><td id="qB">(−1, −3)</td><td id="qC">(2, −2)</td><td id="qD">(1, 1)</td></tr>
        </tbody>
      </table>
      <p class="note"><b>步骤：</b>① 按规律算出每个顶点的对称点坐标；② 在坐标系中描出这些点；③ 按原图顺序依次连接。不要凭眼睛估位置。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>关于 x 轴对称，横坐标不变，纵坐标互为相反数</b>；<b>关于 y 轴对称，纵坐标不变，横坐标互为相反数</b>。口诀：<b>关于谁对称，谁不变</b>。
      <p class="transfer"><b>最容易丢分：</b>两条规律记反；只改一个坐标；把「关于原点对称」混进来；轴上点的特殊情况判断错。</p>
      <div class="exam">
        <b>长春真题回看：</b>坐标与轴对称常作为折叠、动点题的背景出现，如 2024 年第 22 题矩形翻折、2025 年第 23 题等腰直角三角形中的动线段，建立坐标系后都要用「关于坐标轴对称的坐标规律」。<br>
        <b>教材复习题原型：</b>写出点关于 x 轴、y 轴对称的点的坐标；在坐标系中作已知图形关于坐标轴的对称图形。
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
  <h2>教师模式 · 15.2.2 用坐标表示轴对称</h2>
  <p>2024 人教版八上第十五章 15.2（p75–77），教材约 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握点关于 x 轴、y 轴对称的坐标规律；能由坐标规律作图形的对称图形；能处理点在坐标轴上的特殊情况。</p>

  <h3>3 分钟开场</h3>
  <p>在坐标系中描出 P(2,1)，问：关于 x 轴的对称点在哪？先让学生数格子，再写出坐标，最后归纳「横不变、纵相反」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>P(x, y) 关于 x 轴对称 ⇒ (x, −y)。</li>
    <li>P(x, y) 关于 y 轴对称 ⇒ (−x, y)。</li>
    <li>口诀：关于谁对称，谁不变，另一个变相反数。</li>
    <li>作图的顺序：算坐标 → 描点 → 连线。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>关于 x 轴、y 轴的规律记反。</li>
    <li>只改一个坐标，另一个没变号。</li>
    <li>把「关于原点对称」和「关于坐标轴对称」混在一起。</li>
    <li>点在坐标轴上时，误以为对称点不存在。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>坐标规律本身是基础题，但它是折叠、动点、函数图象题的通用工具。2024 第 22 题、2025 第 23 题在建立坐标系后都要用到对称点坐标。</p>

  <h3>课后 1 题</h3>
  <p>点 A(−2, 3)、B(4, −1)，求 A、B 关于 x 轴和 y 轴的对称点坐标。答：关于 x 轴：A′(−2, −3)、B′(4, 1)；关于 y 轴：A″(2, 3)、B″(−4, −1)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function fmt(v) { return C6.fmt(v); }
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }
  var OX = 340, OY = 210, U = 45;
  function mk(gx, gy) { return [OX + gx * U, OY - gy * U]; }

  function drawPlane(svg) {
    var i;
    for (i = -6; i <= 6; i++) {
      G.line(svg, mk(i, -4), mk(i, 4), { stroke: "#eee4d2", "stroke-width": 1 });
    }
    for (i = -4; i <= 4; i++) {
      G.line(svg, mk(-6, i), mk(6, i), { stroke: "#eee4d2", "stroke-width": 1 });
    }
    G.line(svg, [52, OY], [628, OY], { stroke: "#8a7c63", "stroke-width": 1.8 });
    G.line(svg, [OX, 388], [OX, 32], { stroke: "#8a7c63", "stroke-width": 1.8 });
    C6.svg("polygon", { points: "628,210 618,206 618,214", fill: "#8a7c63" }, svg);
    C6.svg("polygon", { points: "340,32 336,42 344,42", fill: "#8a7c63" }, svg);
    G.txt(svg, [634, 226], "x", { "font-size": 14, fill: "#5f5443" });
    G.txt(svg, [352, 40], "y", { "font-size": 14, fill: "#5f5443" });
    G.txt(svg, [326, 226], "O", { "font-size": 13, fill: "#5f5443" });
    for (i = -6; i <= 6; i++) {
      if (i === 0) continue;
      G.txt(svg, [OX + i * U, OY + 16], String(i).replace("-", "−"), { "font-size": 10.5, fill: "#96886f" });
    }
    for (i = -4; i <= 4; i++) {
      if (i === 0) continue;
      G.txt(svg, [OX - 18, OY - i * U + 4], String(i).replace("-", "−"), { "font-size": 10.5, fill: "#96886f" });
    }
  }
  function cxy(x, y) { return "(" + fmt(x) + ", " + fmt(y) + ")"; }

  /* ================= 01 拖点看坐标 ================= */
  var s1Svg = $("ptStage");
  if (s1Svg) {
    drawPlane(s1Svg);
    var s1G = [2, 1];
    var s1Guide1 = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.2, "stroke-dasharray": "4 4" });
    var s1Guide2 = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.2, "stroke-dasharray": "4 4" });
    var s1Guide3 = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#4f6b3a", "stroke-width": 1.2, "stroke-dasharray": "4 4" });
    var s1Guide4 = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#4f6b3a", "stroke-width": 1.2, "stroke-dasharray": "4 4" });
    var s1DotP = G.circle(s1Svg, mk(2, 1), 6.5, { fill: "#a3541f" });
    var s1DotX = G.circle(s1Svg, mk(2, -1), 6, { fill: "#2f6f8f" });
    var s1DotY = G.circle(s1Svg, mk(-2, 1), 6, { fill: "#4f6b3a" });
    var s1LabP = G.txt(s1Svg, [0, 0], "P", { "font-size": 15, "font-weight": 600, fill: "#83401a" });
    var s1LabX = G.txt(s1Svg, [0, 0], "P₁", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    var s1LabY = G.txt(s1Svg, [0, 0], "P₂", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var s1Hit = G.circle(s1Svg, mk(2, 1), 15, { fill: "transparent" });

    function s1Draw() {
      var gx = s1G[0], gy = s1G[1];
      var P = mk(gx, gy), Px = mk(gx, -gy), Py = mk(-gx, gy);
      s1DotP.setAttribute("cx", P[0]); s1DotP.setAttribute("cy", P[1]);
      s1DotX.setAttribute("cx", Px[0]); s1DotX.setAttribute("cy", Px[1]);
      s1DotY.setAttribute("cx", Py[0]); s1DotY.setAttribute("cy", Py[1]);
      s1Hit.setAttribute("cx", P[0]); s1Hit.setAttribute("cy", P[1]);
      s1Guide1.setAttribute("x1", P[0]); s1Guide1.setAttribute("y1", P[1]);
      s1Guide1.setAttribute("x2", Px[0]); s1Guide1.setAttribute("y2", Px[1]);
      s1Guide2.setAttribute("x1", P[0]); s1Guide2.setAttribute("y1", P[1]);
      s1Guide2.setAttribute("x2", Py[0]); s1Guide2.setAttribute("y2", Py[1]);
      s1Guide3.setAttribute("x1", Px[0]); s1Guide3.setAttribute("y1", Px[1]);
      s1Guide3.setAttribute("x2", mk(gx, 0)[0]); s1Guide3.setAttribute("y2", mk(gx, 0)[1]);
      s1Guide4.setAttribute("x1", Py[0]); s1Guide4.setAttribute("y1", Py[1]);
      s1Guide4.setAttribute("x2", mk(0, gy)[0]); s1Guide4.setAttribute("y2", mk(0, gy)[1]);
      setT(s1LabP, [P[0] + 12, P[1] - 10], "P" + cxy(gx, gy));
      setT(s1LabX, [Px[0] + 12, Px[1] + 18], "P₁" + cxy(gx, -gy));
      setT(s1LabY, [Py[0] - 12, Py[1] - 10], "P₂" + cxy(-gx, gy));
      $("pCell").textContent = cxy(gx, gy);
      $("pxCell").textContent = cxy(gx, -gy);
      $("pyCell").textContent = cxy(-gx, gy);
      $("ptReadout").innerHTML = "<b>P" + cxy(gx, gy) + "：</b>关于 x 轴对称得 P₁" + cxy(gx, -gy) +
        "（横坐标 " + fmt(gx) + " 不变，纵坐标 " + fmt(gy) + " 变 " + fmt(-gy) + "）；关于 y 轴对称得 P₂" + cxy(-gx, gy) +
        "（纵坐标 " + fmt(gy) + " 不变，横坐标 " + fmt(gx) + " 变 " + fmt(-gx) + "）。";
    }
    G.drag(s1Svg, s1Hit, function (p) {
      var gx = Math.round((p.x - OX) / U), gy = Math.round((OY - p.y) / U);
      s1G = [C6.clamp(gx, -6, 6), C6.clamp(gy, -4, 4)];
      s1Draw();
    });
    s1Draw();
  }

  /* ================= 02 四边形对称 ================= */
  var s2Svg = $("quadStage");
  if (s2Svg) {
    drawPlane(s2Svg);
    var s2Q = [[-3, 1], [-1, 3], [2, 2], [1, -1]];
    var s2Names = ["A", "B", "C", "D"];
    var s2Axis = "x";
    var s2SrcPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.4 }, s2Svg);
    var s2ImgPoly = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.4, "stroke-dasharray": "7 4" }, s2Svg);
    var s2Conn = []; var s2SLabs = []; var s2ILabs = [];
    for (var s2i = 0; s2i < 4; s2i++) {
      s2Conn.push(G.line(s2Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.2, "stroke-dasharray": "4 4" }));
      s2SLabs.push(G.txt(s2Svg, [0, 0], s2Names[s2i], { "font-size": 14, "font-weight": 600 }));
      s2ILabs.push(G.txt(s2Svg, [0, 0], s2Names[s2i] + "′", { "font-size": 14, "font-weight": 600, fill: "#2f6f8f" }));
    }
    var s2Cells = [$("qA"), $("qB"), $("qC"), $("qD")];
    function s2Draw() {
      var pts = [], imgs = [];
      for (var i = 0; i < 4; i++) {
        var gx = s2Q[i][0], gy = s2Q[i][1];
        var P = mk(gx, gy);
        var img = s2Axis === "x" ? mk(gx, -gy) : mk(-gx, gy);
        pts.push(P); imgs.push(img);
        s2Conn[i].setAttribute("x1", P[0]); s2Conn[i].setAttribute("y1", P[1]);
        s2Conn[i].setAttribute("x2", img[0]); s2Conn[i].setAttribute("y2", img[1]);
        setT(s2SLabs[i], [P[0] - 14, P[1] - 8], s2Names[i]);
        setT(s2ILabs[i], [img[0] + 12, img[1] - 8], s2Names[i] + "′");
        var ax = s2Axis === "x" ? gx : -gx, ay = s2Axis === "x" ? -gy : gy;
        s2Cells[i].textContent = cxy(ax, ay);
      }
      s2SrcPoly.setAttribute("points", pts[0].join(",") + " " + pts[1].join(",") + " " + pts[2].join(",") + " " + pts[3].join(","));
      s2ImgPoly.setAttribute("points", imgs[0].join(",") + " " + imgs[1].join(",") + " " + imgs[2].join(",") + " " + imgs[3].join(","));
      $("quadAxisName").textContent = s2Axis === "x" ? "关于 x 轴" : "关于 y 轴";
      $("quadReadout").innerHTML = "<b>关于 " + s2Axis + " 轴对称：</b>" + (s2Axis === "x"
        ? "横坐标都不变，纵坐标都变成相反数。A(−3,1)→A′(−3,−1)，B(−1,3)→B′(−1,−3)，C(2,2)→C′(2,−2)，D(1,−1)→D′(1,1)。"
        : "纵坐标都不变，横坐标都变成相反数。A(−3,1)→A′(3,1)，B(−1,3)→B′(1,3)，C(2,2)→C′(−2,2)，D(1,−1)→D′(−1,−1)。");
    }
    var s2Pick = $("axisPick").querySelectorAll("button[data-axis]");
    for (var s2b = 0; s2b < s2Pick.length; s2b++) {
      s2Pick[s2b].addEventListener("click", function () {
        for (var j = 0; j < s2Pick.length; j++) s2Pick[j].classList.remove("is-on");
        this.classList.add("is-on");
        s2Axis = this.getAttribute("data-axis");
        s2Draw();
      });
    }
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("两条规律记反", "关于 x 轴对称是<b>纵坐标</b>变相反数；关于 y 轴对称是<b>横坐标</b>变相反数。口诀「关于谁对称，谁不变」。"),
    ("只改一个坐标", "一个坐标变号、另一个保持不变，两个动作要同时完成，不能只改一半。"),
    ("混进「关于原点对称」", "关于原点对称是 (x,y)→(−x,−y)，两个都变号；本章只要求关于坐标轴对称。"),
    ("轴上点判断错", "点在 x 轴上时，关于 x 轴的对称点就是它自己；不要写成「不存在」。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
