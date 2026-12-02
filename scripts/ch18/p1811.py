# -*- coding: utf-8 -*-
"""18.1.1 从分数到分式（拖 x 撞分母 0 + 值为 0）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS

TITLE = "从分数到分式"
SUBTITLE = "分母里含有字母，才是分式；分母为 0 就无意义，分子为 0 还要看分母。"

GOAL = "拖数轴上的 x，让分母撞到 0，看分式怎样变成「无意义」；再换一个分式，分清「值为 0」与「无意义」。手柄吸附整数格点，对应课本 p138–139。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "下列式子中，是分式的是（　）",
        "opts": [("x/2", False), ("3/π", False), ("(x＋1)/x", True), ("(a＋b)/3", False)],
        "fb": "分式要同时满足：分子、分母都是整式，且分母中含有字母。x/2、(a＋b)/3 的分母是数；3/π 的分母 π 是常数。",
    },
    {
        "stem": "若分式 1/(x－3) 有意义，则 x 应满足（　）",
        "opts": [("x＝3", False), ("x≠3", True), ("x＞3", False), ("x＜3", False)],
        "fb": "分母 x－3≠0，所以 x≠3。",
    },
    {
        "stem": "若分式 (x－2)/(x＋1) 的值为 0，则 x 等于（　）",
        "opts": [("2", True), ("－2", False), ("1", False), ("－1", False)],
        "fb": "分子 x－2＝0 得 x＝2；此时分母 x＋1＝3≠0，所以值为 0。",
    },
    {
        "stem": "当 x＝1 时，分式 (x＋1)/(x－1) 的值是（　）",
        "opts": [("0", False), ("2", False), ("无意义", True), ("1", False)],
        "fb": "分母 x－1＝0，分式无意义；不能说值为 0，也不能算出 2。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [
            ("x/π 是分式", False),
            ("分母为 0 时，分式的值为 0", False),
            ("分子为 0 时，分式的值一定为 0", False),
            ("分式有意义的条件是分母不为 0", True),
        ],
        "fb": "π 是常数，x/π 不是分式；分母为 0 是无意义，不是 0；分子为 0 还要分母不为 0，值才为 0。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>分母撞 0：(x＋1)/(x－2)</h2></div>
    <p class="sec-sub">拖数轴上的圆点改变 x。只看分母 x－2：它变成 0 的那一刻，分式就没有意义了。</p>
    <div class="card">
      <div class="stage"><svg id="defStage" viewBox="0 0 680 380" role="img" aria-label="拖动 x 观察分式 (x+1)/(x-2) 的分母"></svg></div>
      <div class="readout" id="defReadout"></div>
      <p class="tinynote">圆点吸附到 <b>整数刻度</b>（0–6），x 只会取整数。</p>
      <p class="note"><b>课本 p138：</b>一般地，如果 A、B 都表示整式，且 B 中含有字母，那么称 A/B 为分式。分式有意义的条件是分母 B≠0。</p>
      <div id="defChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>值为 0：(x－3)/(x－1)</h2></div>
    <p class="sec-sub">分子为 0 只是第一步。把 x 拖到 3，再看分母是不是 0；拖到 1，分母为 0，那是无意义。</p>
    <div class="card">
      <div class="stage"><svg id="zeroStage" viewBox="0 0 680 380" role="img" aria-label="拖动 x 观察分式 (x-3)/(x-1) 的值为 0 条件"></svg></div>
      <div class="readout" id="zeroReadout"></div>
      <div id="zeroBadge" class="statusbad is-mid">先拖一拖</div>
      <div id="zeroChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      分式看两处：<b>分母不能为 0</b>；<b>值为 0 要分子为 0 且分母不为 0</b>。先看分母，再谈其他。
      <p class="transfer"><b>最容易丢分：</b>把「无意义」写成「值为 0」；分子为 0 就下结论；忘记 π 是常数，把 x/π 当分式。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年长春第 22 题考分式的化简求值，第一步就要保证分式有意义；分式有意义、值为 0 也是长春期末与模拟的高频选填。先把分母看住，后面的约分、通分才不会丢条件。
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
  <h2>教师模式 · 18.1.1 从分数到分式</h2>
  <p>2024 人教版八上第十八章 18.1.1（p138–139）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>说出分式的三个条件；会求分式有意义、无意义、值为 0 时字母的取值；分清「无意义」与「值为 0」。</p>

  <h3>3 分钟开场</h3>
  <p>先写 3/4 与 (x+1)/(x−2)。问：第二个式子的分母里有什么？把 x 取 2 试一试，分母变成 0，还能算吗？引出「分母不能为 0」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>分式：A/B，A、B 是整式，B 中含字母。</li>
    <li>有意义：B≠0；无意义：B＝0。</li>
    <li>值为 0：A＝0 且 B≠0。</li>
    <li>先看分母，再谈分子。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把「无意义」写成「值为 0」。</li>
    <li>分子为 0 就直接说值为 0，忘记分母。</li>
    <li>把 x/π 当分式；π 是常数，不是字母。</li>
    <li>只求 x 的一个值，漏掉分母不为 0 的限制。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的分式化简求值题，代值前要先看使分母为 0 的值不能取。2024 年长春第 22 题就是分式化简后代入，分式有意义是隐含前提。</p>

  <h3>课后 1 题</h3>
  <p>当 x 为何值时，分式 (x＋2)/(x－5) 有意义？值为 0？答：x≠5；x＝－2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var U = 72, X0 = 144, Y = 288;

  /* ---------- 屏 1：(x+1)/(x-2) ---------- */
  var s1Svg = $("defStage");
  C6.svg("line", { x1: 110, y1: Y, x2: 610, y2: Y, stroke: "#96886f", "stroke-width": 1.6 }, s1Svg);
  for (var i = 0; i <= 6; i++) {
    G.line(s1Svg, [X0 + i * U, Y - 8], [X0 + i * U, Y + 8], { stroke: "#96886f", "stroke-width": 1.4 });
    G.txt(s1Svg, [X0 + i * U, Y + 30], String(i), { "font-size": 14, fill: "#5f5443" });
  }
  G.line(s1Svg, [X0 + 2 * U, Y - 90], [X0 + 2 * U, Y + 16], { stroke: "#a33b24", "stroke-width": 1.4, "stroke-dasharray": "5 5" });
  G.txt(s1Svg, [X0 + 2 * U, Y + 52], "x=2 分母为 0", { "font-size": 12.5, fill: "#a33b24" });
  G.txt(s1Svg, [340, 34], "分式", { "font-size": 13, fill: "#96886f" });
  var s1Num = G.txt(s1Svg, [340, 78], "x＋1", { "font-size": 30, "font-weight": 600 });
  C6.svg("line", { x1: 250, y1: 100, x2: 430, y2: 100, stroke: "#83401a", "stroke-width": 2.2 }, s1Svg);
  var s1Den = G.txt(s1Svg, [340, 140], "x−2", { "font-size": 30, "font-weight": 600 });
  var s1Hit = G.circle(s1Svg, [X0 + 2 * U, Y], 18, { fill: "transparent", "data-snap": "72" });
  var s1Ring = G.circle(s1Svg, [X0 + 2 * U, Y], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var s1X = 3;

  var s1Chain = G.chain({
    root: $("defChain"),
    steps: [
      { expr: "A/B，A、B 是整式，B 中含字母 → 分式", basis: "依据：分式的定义" },
      { expr: "分母 B≠0 时，分式有意义", basis: "依据：除数不能为 0" },
      { expr: "x＝2 时，x−2＝0，分式无意义", basis: "依据：代入分母检验" }
    ]
  });

  function s1Draw() {
    var den = s1X - 2;
    s1Den.setAttribute("fill", den === 0 ? "#a33b24" : "#83401a");
    s1Hit.setAttribute("cx", X0 + s1X * U);
    s1Ring.setAttribute("cx", X0 + s1X * U);
    if (den === 0) {
      $("defReadout").className = "readout is-bad";
      $("defReadout").innerHTML = "<b>x＝" + s1X + "</b>：分子 x＋1＝" + (s1X + 1) + "，分母 x−2＝0<br><small>分母为 0，分式无意义，不能算出数值</small>";
    } else {
      $("defReadout").className = "readout";
      $("defReadout").innerHTML = "<b>x＝" + s1X + "</b>：分母 x−2＝" + den + "≠0，分式有意义，值为 " + FR.frac(s1X + 1, den) + "<small>分母不为 0，才能谈分式的值</small>";
    }
    s1Chain.go(den === 0 ? 2 : 1);
  }
  G.drag(s1Svg, s1Hit, function (p) {
    var x = C6.clamp(p.x, X0, X0 + 6 * U);
    x = G.snap(x, U, X0);
    s1X = Math.round((x - X0) / U);
    s1Draw();
  });
  s1Draw();

  /* ---------- 屏 2：(x-3)/(x-1) ---------- */
  var s2Svg = $("zeroStage");
  C6.svg("line", { x1: 110, y1: Y, x2: 610, y2: Y, stroke: "#96886f", "stroke-width": 1.6 }, s2Svg);
  for (var j = 0; j <= 6; j++) {
    G.line(s2Svg, [X0 + j * U, Y - 8], [X0 + j * U, Y + 8], { stroke: "#96886f", "stroke-width": 1.4 });
    G.txt(s2Svg, [X0 + j * U, Y + 30], String(j), { "font-size": 14, fill: "#5f5443" });
  }
  G.line(s2Svg, [X0 + U, Y - 90], [X0 + U, Y + 16], { stroke: "#a33b24", "stroke-width": 1.4, "stroke-dasharray": "5 5" });
  G.txt(s2Svg, [X0 + U, Y + 52], "x=1 无意义", { "font-size": 12.5, fill: "#a33b24" });
  G.line(s2Svg, [X0 + 3 * U, Y - 90], [X0 + 3 * U, Y + 16], { stroke: "#4f6b3a", "stroke-width": 1.4, "stroke-dasharray": "5 5" });
  G.txt(s2Svg, [X0 + 3 * U, Y + 52], "x=3 值为 0", { "font-size": 12.5, fill: "#4f6b3a" });
  G.txt(s2Svg, [340, 34], "分式", { "font-size": 13, fill: "#96886f" });
  var s2Num = G.txt(s2Svg, [340, 78], "x−3", { "font-size": 30, "font-weight": 600 });
  C6.svg("line", { x1: 250, y1: 100, x2: 430, y2: 100, stroke: "#83401a", "stroke-width": 2.2 }, s2Svg);
  var s2Den = G.txt(s2Svg, [340, 140], "x−1", { "font-size": 30, "font-weight": 600 });
  var s2Hit = G.circle(s2Svg, [X0 + 3 * U, Y], 18, { fill: "transparent", "data-snap": "72" });
  var s2Ring = G.circle(s2Svg, [X0 + 3 * U, Y], 9, { fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 });
  var s2X = 0;

  var s2Chain = G.chain({
    root: $("zeroChain"),
    steps: [
      { expr: "分子 A＝0：x−3＝0，得 x＝3", basis: "依据：值为 0 的必要条件" },
      { expr: "再看分母：x＝3 时，x−1＝2≠0", basis: "依据：分母必须不为 0" },
      { expr: "所以 x＝3 时，(x−3)/(x−1) 的值为 0", basis: "依据：A＝0 且 B≠0" }
    ]
  });

  function s2Draw() {
    var den = s2X - 1, num = s2X - 3;
    s2Den.setAttribute("fill", den === 0 ? "#a33b24" : "#83401a");
    s2Hit.setAttribute("cx", X0 + s2X * U);
    s2Ring.setAttribute("cx", X0 + s2X * U);
    var badge = $("zeroBadge");
    if (den === 0) {
      $("zeroReadout").className = "readout is-bad";
      $("zeroReadout").innerHTML = "<b>x＝" + s2X + "</b>：分子 x−3＝" + num + "，分母 x−1＝0<br><small>分母为 0，分式无意义</small>";
      badge.className = "statusbad is-bad";
      badge.textContent = "无意义：分母为 0";
    } else if (num === 0) {
      $("zeroReadout").className = "readout";
      $("zeroReadout").innerHTML = "<b>x＝" + s2X + "</b>：分子 x−3＝0，分母 x−1＝" + den + "≠0<br><small>分子为 0、分母不为 0，分式的值为 0</small>";
      badge.className = "statusbad";
      badge.textContent = "值为 0：分子为 0 且分母≠0";
    } else {
      $("zeroReadout").className = "readout";
      $("zeroReadout").innerHTML = "<b>x＝" + s2X + "</b>：分子＝" + num + "，分母＝" + den + "，分式有意义，值为 " + FR.frac(num, den);
      badge.className = "statusbad is-mid";
      badge.textContent = "有意义，但值不是 0";
    }
  }
  G.drag(s2Svg, s2Hit, function (p) {
    var x = C6.clamp(p.x, X0, X0 + 6 * U);
    x = G.snap(x, U, X0);
    s2X = Math.round((x - X0) / U);
    s2Draw();
  });
  s2Draw();
})();
"""

MIS = mis_block([
    ("把「无意义」写成「值为 0」", "分母为 0 时，分式<b>无意义</b>，不是 0。例如 x＝1 时 (x＋1)/(x－1) 无意义。"),
    ("分子为 0 就下结论", "分子为 0 只是第一步，还要<b>分母不为 0</b>。例如 (x－3)/(x－1) 在 x＝3 时值为 0，在 x＝1 时无意义。"),
    ("把 x/π 当分式", "π 是<b>常数</b>，不是字母；x/π 的分母不含字母，不是分式。"),
    ("忘记写 x≠2", "化简 (x＋1)/(x－2) 时，必须保留<b>x≠2</b>；否则原分式没有意义。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
