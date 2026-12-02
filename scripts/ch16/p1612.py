# -*- coding: utf-8 -*-
"""16.1.2 幂的乘方与积的乘方（两屏：m×n 网格 / 积的乘方分堆）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "幂的乘方与积的乘方"
SUBTITLE = "幂的乘方，指数相乘：(a^m)^n＝a^{mn}；积的乘方，每个因式都乘方：(ab)^n＝a^n b^n。"

GOAL = "用两幅图分清两个法则：方格是「m 行 n 列，共 mn 个 a」；分堆是「n 个 a 乘 n 个 b」。滑杆都是整数，对应课本 p100–102。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .two-ctl { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  .two-ctl .cell { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .two-ctl label { display: block; font-size: 12.5px; color: var(--ink2); margin-bottom: 4px; }
  .two-ctl input[type="range"] { width: 100%; accent-color: var(--brand); height: 30px; }
  .two-ctl b { font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  @media (max-width: 760px) { .two-ctl { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "计算 (a²)³ 的结果是（　）",
        "opts": [("a⁵", False), ("a⁶", True), ("a⁸", False), ("a⁹", False)],
        "fb": "幂的乘方，底数不变，指数相乘：2×3＝6，所以 (a²)³＝a⁶。",
    },
    {
        "stem": "计算 (2a)³ 的结果是（　）",
        "opts": [("2a³", False), ("6a³", False), ("8a³", True), ("8a", False)],
        "fb": "积的乘方，每个因式都要乘方：(2a)³＝2³·a³＝8a³。系数 2 也要立方。",
    },
    {
        "stem": "下列计算正确的是（　）",
        "opts": [
            ("(a³)²＝a⁶", True),
            ("a²·a³＝a⁶", False),
            ("(ab²)²＝ab⁴", False),
            ("(2a)²＝2a²", False),
        ],
        "fb": "A 指数相乘 3×2＝6；B 应 a⁵；C 应 a²b⁴；D 应 4a²。",
    },
    {
        "stem": "计算 (10²)³ 的结果是（　）",
        "opts": [("10⁵", False), ("10⁶", True), ("10⁸", False), ("10⁹", False)],
        "fb": "幂的乘方，指数相乘：2×3＝6，结果是 10⁶。",
    },
    {
        "stem": "已知 a^m＝2，则 (a²)^m 的值是（　）",
        "opts": [("2", False), ("4", True), ("8", False), ("16", False)],
        "fb": "(a²)^m＝a^{2m}＝(a^m)²＝2²＝4。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>幂的乘方：m 行 n 列</h2></div>
    <p class="sec-sub">(a^m)^n 表示 n 个 a^m 相乘。把每一组 a^m 排成一行，m 行 n 列，一共多少个 a？</p>
    <div class="card">
      <div class="stage"><svg id="gridStage" viewBox="0 0 680 360" role="img" aria-label="幂的乘方方格"></svg></div>
      <div class="two-ctl">
        <div class="cell">
          <label>每行个数 m：<b id="gmVal">2</b></label>
          <input type="range" id="gmRange" min="1" max="5" step="1" value="2">
        </div>
        <div class="cell">
          <label>行数 n：<b id="gnVal">3</b></label>
          <input type="range" id="gnRange" min="1" max="5" step="1" value="3">
        </div>
      </div>
      <div class="readout" id="gridReadout"></div>
      <p class="note"><b>课本 p100：</b>幂的乘方，<b>底数不变，指数相乘</b>。(a^m)^n＝a^{mn}（m、n 都是正整数）。</p>
      <div id="gridChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>积的乘方：每堆都有 a 和 b</h2></div>
    <p class="sec-sub">(ab)^n 是 n 个 (ab) 相乘。把 a 归 a、b 归 b，就得到 a^n b^n。</p>
    <div class="card">
      <div class="stage"><svg id="prodStage" viewBox="0 0 680 400" role="img" aria-label="积的乘方分堆"></svg></div>
      <div class="two-ctl">
        <div class="cell">
          <label>堆数 n：<b id="pnVal">3</b></label>
          <input type="range" id="pnRange" min="1" max="4" step="1" value="3">
        </div>
      </div>
      <div class="readout" id="prodReadout"></div>
      <div class="pick" data-pick>
        <span class="qline">(2a)² 等于 2a² 还是 4a²？</span>
        <button type="button" data-ok="0">2a²</button>
        <button type="button" data-ok="1">4a²</button>
        <div class="pick__fb" data-fb="积的乘方，每个因式都要乘方：(2a)²＝2²·a²＝4a²。系数 2 也要平方。"></div>
      </div>
      <p class="note"><b>课本 p101：</b>积的乘方，等于把积的每一个因式分别乘方，再把所得的幂相乘。(ab)^n＝a^n b^n。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两条法则别混：<b>幂的乘方，指数相乘</b> (a^m)^n＝a^{mn}；<b>积的乘方，每个因式都乘方</b> (ab)^n＝a^n b^n。
      <p class="transfer"><b>最容易丢分：</b>把 (a²)³ 写成 a⁵；把 (2a)³ 只给 a 立方写成 2a³；把 (ab)² 写成 a²＋b²；忘记负号的奇偶性。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 3 题四个选项里有一项 (a²)³＝a⁵，这是典型错误，正确应为 a⁶；同年正确项是 a²·a＝a³。把「指数相加」与「指数相乘」放在一起辨析，是这道题的命题点。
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
  <h2>教师模式 · 16.1.2 幂的乘方与积的乘方</h2>
  <p>2024 人教版八上第十六章 16.1.2（p100–102），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解 (a^m)^n＝a^{mn} 与 (ab)^n＝a^n b^n 的推导；能区分「指数相加」与「指数相乘」；能处理系数与负号。</p>

  <h3>3 分钟开场</h3>
  <p>先写 (a²)³，让学生展开：a²·a²·a²＝a⁶。再写 (ab)³＝ab·ab·ab，把 a、b 分别归堆，得 a³b³。两句话：幂的乘方指数相乘，积的乘方每个因式都乘方。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>(a^m)^n＝a^m·…·a^m（n 个）＝a^{m+m+…+m}＝a^{mn}。</li>
    <li>(ab)^n＝(ab)(ab)…(ab)＝(a·…·a)(b·…·b)＝a^n b^n。</li>
    <li>系数也要乘方：(2a)³＝8a³。</li>
    <li>负号看指数奇偶：(－a)²＝a²，(－a)³＝－a³。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>(a²)³ 写成 a⁵，把相乘做成相加。</li>
    <li>(2a)³ 写成 2a³，漏掉系数立方。</li>
    <li>(ab)² 写成 a²＋b²，把乘法做成加法。</li>
    <li>负号处理：先定符号，再算绝对值。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2023 年长春第 3 题把 (a²)³＝a⁵ 作为错误项，正确是 a⁶。训练时要求学生把每个选项的依据写出来，而不是只圈答案。</p>

  <h3>课后 1 题</h3>
  <p>计算 (－2a²b)³。答：＝(－2)³·(a²)³·b³＝－8a⁶b³。系数、每个字母都要乘方。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ================= 01 幂的乘方网格 ================= */
  var s1Svg = $("gridStage");
  if (s1Svg) {
    var s1m = 2, s1n = 3, s1Cells = [], s1i, s1r, s1c;
    var S1_X = 250, S1_Y = 300, S1_S = 40, S1_GAP = 4;
    for (s1r = 0; s1r < 5; s1r++) {
      for (s1c = 0; s1c < 5; s1c++) {
        s1Cells.push(C6.svg("rect", {
          x: S1_X + s1c * (S1_S + S1_GAP),
          y: S1_Y - (s1r + 1) * (S1_S + S1_GAP),
          width: S1_S, height: S1_S, rx: 4,
          fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.4
        }, s1Svg));
      }
    }
    var s1GridLab = G.txt(s1Svg, [340, 48], "", { "font-size": 18, "font-weight": 600 });
    var s1RowLab = G.txt(s1Svg, [S1_X - 26, 200], "m 行", { "font-size": 13, fill: "#96886f" });
    var s1ColLab = G.txt(s1Svg, [340, S1_Y + 28], "n 列", { "font-size": 13, fill: "#96886f" });

    function s1Draw() {
      var k, row, col;
      for (k = 0; k < 25; k++) {
        row = Math.floor(k / 5);
        col = k % 5;
        s1Cells[k].setAttribute("opacity", row < s1n && col < s1m ? "1" : "0");
      }
      s1GridLab.textContent = "(a^" + s1m + ")^" + s1n + " ＝ a^" + (s1m * s1n);
      $("gmVal").textContent = s1m;
      $("gnVal").textContent = s1n;
      $("gridReadout").innerHTML = "<b>(a^" + s1m + ")^" + s1n + "</b>：每行 " + s1m + " 个 a，共 " + s1n +
        " 行，所以有 " + s1m + "×" + s1n + "＝" + (s1m * s1n) + " 个 a，结果是 a^" + (s1m * s1n) + "。";
    }
    var s1Chain = G.chain({
      root: $("gridChain"),
      steps: [
        { expr: "(a^m)^n ＝ a^m·a^m·…·a^m（n 个 a^m 相乘）", basis: "依据：乘方的意义" },
        { expr: "＝ a^{m+m+…+m}（n 个 m 相加）", basis: "依据：同底数幂相乘，指数相加" },
        { expr: "＝ a^{mn}", basis: "依据：n 个 m 相加就是 m×n，所以幂的乘方指数相乘" }
      ]
    });
    $("gmRange").addEventListener("input", function () { s1m = parseInt(this.value, 10); s1Draw(); s1Chain.go(0); });
    $("gnRange").addEventListener("input", function () { s1n = parseInt(this.value, 10); s1Draw(); s1Chain.go(0); });
    s1Draw();
  }

  /* ================= 02 积的乘方 ================= */
  var s2Svg = $("prodStage");
  if (s2Svg) {
    var s2n = 3, s2G = [], s2A = [], s2B = [], s2j;
    var S2_Y = 92, S2_S = 40, S2_GAP = 6;
    for (s2j = 0; s2j < 4; s2j++) {
      var s2x = 90 + s2j * 130;
      s2G.push(C6.svg("rect", { x: s2x - 6, y: S2_Y - 10, width: 104, height: 60, rx: 8, fill: "none", stroke: "#cbb994", "stroke-width": 1.4, "stroke-dasharray": "5 4" }, s2Svg));
      C6.svg("rect", { x: s2x, y: S2_Y, width: S2_S, height: S2_S, rx: 4, fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.4 }, s2Svg).setAttribute("data-g", s2j);
      C6.svg("rect", { x: s2x + S2_S + S2_GAP, y: S2_Y, width: S2_S, height: S2_S, rx: 4, fill: "rgba(47,111,143,.14)", stroke: "#2f6f8f", "stroke-width": 1.4 }, s2Svg).setAttribute("data-g", s2j);
    }
    /* 上面两块一组，下面重排：a 一排、b 一排 */
    for (s2j = 0; s2j < 4; s2j++) {
      s2A.push(C6.svg("rect", { x: 200 + s2j * (S2_S + S2_GAP), y: 250, width: S2_S, height: S2_S, rx: 4, fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.4 }, s2Svg));
      s2B.push(C6.svg("rect", { x: 200 + s2j * (S2_S + S2_GAP), y: 310, width: S2_S, height: S2_S, rx: 4, fill: "rgba(47,111,143,.14)", stroke: "#2f6f8f", "stroke-width": 1.4 }, s2Svg));
    }
    var s2Eq = G.txt(s2Svg, [340, 208], "＝", { "font-size": 24, fill: "#96886f" });
    var s2ALab = G.txt(s2Svg, [180, 274], "a", { "font-size": 17, "font-weight": 600 });
    var s2BLab = G.txt(s2Svg, [180, 334], "b", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f" });
    var s2TopLab = G.txt(s2Svg, [340, 48], "", { "font-size": 18, "font-weight": 600 });
    var s2PowLab = G.txt(s2Svg, [340, 380], "", { "font-size": 16, fill: "#4f6b3a" });

    function s2Draw() {
      var k;
      var groups = s2Svg.querySelectorAll("rect[data-g]");
      for (k = 0; k < groups.length; k++) {
        groups[k].setAttribute("opacity", parseInt(groups[k].getAttribute("data-g"), 10) < s2n ? "1" : "0");
      }
      for (k = 0; k < 4; k++) {
        s2G[k].setAttribute("opacity", k < s2n ? "1" : "0");
        s2A[k].setAttribute("opacity", k < s2n ? "1" : "0");
        s2B[k].setAttribute("opacity", k < s2n ? "1" : "0");
      }
      s2TopLab.textContent = "(ab)^" + s2n + "：共 " + s2n + " 堆，每堆一个 a、一个 b";
      s2PowLab.textContent = "＝ a^" + s2n + " b^" + s2n;
      $("pnVal").textContent = s2n;
      $("prodReadout").innerHTML = "<b>(ab)^" + s2n + "＝a^" + s2n + " b^" + s2n + "</b>：" + s2n +
        " 个 a 相乘、 " + s2n + " 个 b 相乘。每个因式都要乘方。";
    }
    $("pnRange").addEventListener("input", function () { s2n = parseInt(this.value, 10); s2Draw(); });
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("指数相乘 ≠ 相加", "(a²)³＝<b>a⁶</b>，不是 a⁵；同底数幂相乘才是指数相加。"),
    ("系数漏乘方", "(2a)³＝<b>8a³</b>，不是 2a³；系数 2 也要立方。"),
    ("积的乘方写成和", "(ab)²＝<b>a²b²</b>，不是 a²＋b²；乘法的结果是乘，不是加。"),
    ("负号不看奇偶", "(－a)²＝a²，(－a)³＝<b>－a³</b>；指数是奇数时负号保留。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
