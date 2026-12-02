# -*- coding: utf-8 -*-
"""16.1.1 同底数幂的乘法（两屏：两摞拼叠 / 撞错）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block

TITLE = "同底数幂的乘法"
SUBTITLE = "a^m·a^n 是「m 个 a」乘「n 个 a」，拼在一起就是 m+n 个 a：底数不变，指数相加。"

GOAL = "本节只做一件事：把两摞同底数的幂拼成一摞，看清指数为什么相加。滑杆调 m、n，点「拼成一摞」看层数变化。对应课本 p97–99。"

EXTRA_CSS = GEO_CSS + ALG_CSS + r"""
  .stack-ctl { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }
  .stack-ctl .cell { padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .stack-ctl label { display: block; font-size: 12.5px; color: var(--ink2); margin-bottom: 4px; }
  .stack-ctl input[type="range"] { width: 100%; accent-color: var(--brand); height: 30px; }
  .stack-ctl b { font-family: var(--serif); font-size: 18px; color: var(--brand-deep); }
  @media (max-width: 760px) { .stack-ctl { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "计算 a³·a⁴ 的结果是（　）",
        "opts": [("a⁷", True), ("a¹²", False), ("a", False), ("2a⁷", False)],
        "fb": "同底数幂相乘，底数不变，指数相加：3＋4＝7，所以 a³·a⁴＝a⁷。",
    },
    {
        "stem": "计算 (－x)²·(－x)³ 的结果是（　）",
        "opts": [("x⁵", False), ("－x⁵", True), ("x⁶", False), ("－x⁶", False)],
        "fb": "(－x)²＝x²，(－x)³＝－x³，所以原式＝x²·(－x³)＝－x⁵。先定符号，再用同底数幂相乘。",
    },
    {
        "stem": "下列计算正确的是（　）",
        "opts": [
            ("a²·a³＝a⁶", False),
            ("a^m·a^n＝a^{m+n}", True),
            ("a²＋a³＝a⁵", False),
            ("a²·a²＝2a²", False),
        ],
        "fb": "同底数幂相乘，指数相加而不是相乘；a² 与 a³ 不是同类项，不能相加。",
    },
    {
        "stem": "计算 10⁵×10² 的结果是（　）",
        "opts": [("10⁷", True), ("10¹⁰", False), ("100⁷", False), ("20⁷", False)],
        "fb": "底数都是 10，指数相加：5＋2＝7，结果是 10⁷。",
    },
    {
        "stem": "已知 a^m＝2，a^n＝3，则 a^{m+n} 的值是（　）",
        "opts": [("5", False), ("6", True), ("8", False), ("9", False)],
        "fb": "a^{m+n}＝a^m·a^n＝2×3＝6。指数相加对应幂相乘。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>两摞拼成一摞</h2></div>
    <p class="sec-sub">左边一摞是 a^m，右边一摞是 a^n。调滑杆改变层数，再点「拼成一摞」，数一数一共几层。</p>
    <div class="card">
      <div class="stage"><svg id="powStage" viewBox="0 0 680 360" role="img" aria-label="两摞同底数幂拼成一摞"></svg></div>
      <div class="stack-ctl">
        <div class="cell">
          <label>左摞层数 m：<b id="mVal">3</b></label>
          <input type="range" id="mRange" min="1" max="6" step="1" value="3">
        </div>
        <div class="cell">
          <label>右摞层数 n：<b id="nVal">2</b></label>
          <input type="range" id="nRange" min="1" max="6" step="1" value="2">
        </div>
      </div>
      <div class="stackbar">
        <button class="btn btn--primary" type="button" id="mergeBtn">拼成一摞</button>
        <button class="btn" type="button" id="splitBtn">拆回两摞</button>
      </div>
      <div class="readout" id="powReadout"></div>
      <p class="note"><b>课本 p97：</b>同底数幂相乘，<b>底数不变，指数相加</b>。a^m·a^n＝a^{m+n}（m、n 都是正整数）。</p>
      <div id="powChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>撞错：a²＋a³ 能写成 a⁵ 吗？</h2></div>
    <p class="sec-sub">先自己判断，再看一句话解释。这里故意让「加法」和「乘法」撞在一起。</p>
    <div class="card">
      <div class="pick" data-pick>
        <span class="qline">a²＋a³ 能合并成 a⁵ 吗？</span>
        <button type="button" data-ok="0">能</button>
        <button type="button" data-ok="1">不能</button>
        <div class="pick__fb" data-fb="a² 与 a³ 不是同类项（指数不同），不能合并；只有 a²·a³ 才是 a⁵。加法看同类项，乘法才看同底数幂。"></div>
      </div>
      <div class="pick" data-pick>
        <span class="qline">a²·a³ 能写成 a⁵ 吗？</span>
        <button type="button" data-ok="1">能</button>
        <button type="button" data-ok="0">不能</button>
        <div class="pick__fb" data-fb="同底数幂相乘，底数不变、指数相加：2＋3＝5，所以 a²·a³＝a⁵。"></div>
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
      一句话：<b>同底数幂相乘，底数不变，指数相加</b>。写成 a^m·a^n＝a^{m+n}，m、n 都是正整数。
      <p class="transfer"><b>最容易丢分：</b>把指数相加做成相乘；把 a²＋a³ 也套成 a⁵；底数不同（如 2³·3²）也硬套公式；把 a 的指数 1 漏掉。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 3 题「下列运算正确的是」四个选项分别考 a³－a²、a²·a、 (a²)³、a⁶÷a²，只有 a²·a＝a³ 正确。判断顺序是：先看是不是同类项，再看是不是同底数幂相乘。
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
  <h2>教师模式 · 16.1.1 同底数幂的乘法</h2>
  <p>2024 人教版八上第十六章 16.1.1（p97–99），教材约 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解 a^m·a^n＝a^{m+n} 的来历；能用法则做简单计算；能区分「加法合并同类项」与「乘法指数相加」。</p>

  <h3>3 分钟开场</h3>
  <p>先问 10³×10² 是多少。学生可能说 10⁶。把两摞方块摆出来：左边 3 层、右边 2 层，拼成一摞是 5 层，所以是 10⁵。指数 3＋2＝5，不是 3×2。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>乘方的意义：a^m 表示 m 个 a 相乘。</li>
    <li>a^m·a^n＝(a·…·a)(a·…·a)＝a^{m+n}。</li>
    <li>法则：底数不变，指数相加。</li>
    <li>三个以上同理：a^m·a^n·a^p＝a^{m+n+p}。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>指数相乘：a²·a³＝a⁶（错），应 a⁵。</li>
    <li>把 a²＋a³ 当成 a⁵；不是同类项不能合并。</li>
    <li>底数不同也套公式，如 2³·3²。</li>
    <li>a 的指数是 1，a·a³＝a⁴，不要写成 a³。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2023 年长春第 3 题把幂的四条运算放在同一道选择里，正确项是 a²·a＝a³。课堂上让学生逐项说「依据哪条法则」，比只报答案有效。</p>

  <h3>课后 1 题</h3>
  <p>已知 a^m＝2，a^n＝3，求 a^{m+n}。答：a^{m+n}＝a^m·a^n＝2×3＝6。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ================= 01 两摞拼叠 ================= */
  var s1Svg = $("powStage");
  if (s1Svg) {
    var S1_BASE = 300, S1_W = 64, S1_H = 22, S1_AX = 170, S1_BX = 446, S1_CX = 308;
    var s1m = 3, s1n = 2, s1Merged = false;
    var s1RectA = [], s1RectB = [], s1RectM = [], s1i;
    G.line(s1Svg, [60, S1_BASE], [620, S1_BASE], { stroke: "#cbb994", "stroke-width": 2 });
    for (s1i = 0; s1i < 6; s1i++) {
      s1RectA.push(C6.svg("rect", { x: S1_AX, y: S1_BASE - (s1i + 1) * S1_H, width: S1_W, height: S1_H - 2, rx: 4, fill: "rgba(163,84,31,.16)", stroke: "#a3541f", "stroke-width": 1.6 }, s1Svg));
      s1RectB.push(C6.svg("rect", { x: S1_BX, y: S1_BASE - (s1i + 1) * S1_H, width: S1_W, height: S1_H - 2, rx: 4, fill: "rgba(47,111,143,.14)", stroke: "#2f6f8f", "stroke-width": 1.6 }, s1Svg));
    }
    for (s1i = 0; s1i < 12; s1i++) {
      s1RectM.push(C6.svg("rect", { x: S1_CX, y: S1_BASE - (s1i + 1) * S1_H, width: S1_W, height: S1_H - 2, rx: 4, fill: "rgba(79,107,58,.18)", stroke: "#4f6b3a", "stroke-width": 1.6 }, s1Svg));
    }
    var s1LabA = G.txt(s1Svg, [S1_AX + S1_W / 2, S1_BASE + 24], "", { "font-size": 17, "font-weight": 600 });
    var s1LabB = G.txt(s1Svg, [S1_BX + S1_W / 2, S1_BASE + 24], "", { "font-size": 17, "font-weight": 600, fill: "#2f6f8f" });
    var s1LabM = G.txt(s1Svg, [S1_CX + S1_W / 2, 80], "", { "font-size": 18, "font-weight": 600, fill: "#4f6b3a" });
    var s1Mul = G.txt(s1Svg, [S1_CX + S1_W / 2, S1_BASE + 52], "×", { "font-size": 22, fill: "#96886f" });
    var s1Plus = G.txt(s1Svg, [S1_CX + S1_W / 2, 180], "+", { "font-size": 26, fill: "#b9863c" });

    function s1Draw() {
      var k;
      for (k = 0; k < 6; k++) {
        s1RectA[k].setAttribute("opacity", !s1Merged && k < s1m ? "1" : "0");
        s1RectB[k].setAttribute("opacity", !s1Merged && k < s1n ? "1" : "0");
      }
      for (k = 0; k < 12; k++) s1RectM[k].setAttribute("opacity", s1Merged && k < s1m + s1n ? "1" : "0");
      s1LabA.textContent = "a^" + s1m;
      s1LabB.textContent = "a^" + s1n;
      s1LabA.setAttribute("opacity", s1Merged ? "0" : "1");
      s1LabB.setAttribute("opacity", s1Merged ? "0" : "1");
      s1Mul.setAttribute("opacity", s1Merged ? "0" : "1");
      s1LabM.textContent = s1Merged ? "a^" + (s1m + s1n) + "（" + (s1m + s1n) + " 层）" : "a^" + s1m + "·a^" + s1n;
      s1LabM.setAttribute("opacity", "1");
      s1LabM.setAttribute("y", s1Merged ? S1_BASE - (s1m + s1n) * S1_H - 12 : 80);
      s1Plus.setAttribute("opacity", "0");
      s1Plus.setAttribute("y", S1_BASE - (s1m + s1n) * S1_H - 10);
      $("mVal").textContent = s1m;
      $("nVal").textContent = s1n;
      $("powReadout").innerHTML = s1Merged
        ? "<b>a^" + s1m + "·a^" + s1n + "＝a^" + (s1m + s1n) + "</b>：两摞拼成一摞，共 " + s1m + "＋" + s1n + "＝" + (s1m + s1n) + " 层，指数相加。"
        : "<b>a^" + s1m + "·a^" + s1n + "</b>：左边 " + s1m + " 层，右边 " + s1n + " 层。点「拼成一摞」看指数怎么变。";
    }
    function s1SetMerged(on) {
      s1Merged = on;
      s1Draw();
      if (s1Chain) s1Chain.go(on ? 2 : 0);
    }
    var s1Chain = G.chain({
      root: $("powChain"),
      steps: [
        { expr: "a^m·a^n ＝ (a·a·…·a)(a·a·…·a)", basis: "依据：乘方的意义，m 个 a 乘 n 个 a" },
        { expr: "＝ a·a·…·a（一共 m＋n 个 a）", basis: "依据：乘法结合律，把所有 a 连起来" },
        { expr: "＝ a^{m+n}", basis: "依据：同底数幂相乘，底数不变，指数相加" }
      ]
    });
    $("mRange").addEventListener("input", function () { s1m = parseInt(this.value, 10); s1Merged = false; s1Draw(); if (s1Chain) s1Chain.go(0); });
    $("nRange").addEventListener("input", function () { s1n = parseInt(this.value, 10); s1Merged = false; s1Draw(); if (s1Chain) s1Chain.go(0); });
    $("mergeBtn").addEventListener("click", function () { s1SetMerged(true); });
    $("splitBtn").addEventListener("click", function () { s1SetMerged(false); });
    s1Draw();
  }
})();
"""

MIS = mis_block([
    ("指数相乘", "a²·a³ 的结果是 <b>a⁵</b>，不是 a⁶。同底数幂相乘，指数<b>相加</b>。"),
    ("加法套乘法", "a²＋a³ 不是同类项，<b>不能合并</b>；只有 a²·a³ 才能写成 a⁵。"),
    ("底数不同硬套", "2³·3² 的底数不同，不能直接指数相加；要先算成 8×9＝72。"),
    ("漏掉指数 1", "a 的指数是 1，a·a³＝a^{1+3}＝<b>a⁴</b>，不要写成 a³。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
