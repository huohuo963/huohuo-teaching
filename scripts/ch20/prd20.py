# -*- coding: utf-8 -*-
"""阅读与思考 勾股定理的证明：赵爽弦图面积法、梯形面积法。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _rad import RAD_CSS, RAD_JS
from _pyth import PYTH_CSS, PYTH_JS

TITLE = "勾股定理的证明"
SUBTITLE = "两种面积法：赵爽弦图与梯形拼图。每一步都写清「哪一块面积进了等式」。"

GOAL = "把证明拆成五步：大正方形面积、四个三角形面积、中间正方形面积、整体等于部分、化简。每一步都能说出依据。对应阅读与思考 p38–40。"

EXTRA_CSS = GEO_CSS + ALG_CSS + RAD_CSS + PYTH_CSS + r"""
  .proof-note { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .proof-note b { color: var(--brand); }
  .proof-eq { margin-top: 8px; padding: 10px 12px; border-left: 3px solid var(--ochre); background: #fffdf8; font-family: var(--serif); font-size: 17px; color: var(--brand-deep); }
"""

_QUIZ = [
    {
        "stem": "赵爽弦图（大正方形边长 a＋b）中，面积关系是（　）",
        "opts": [
            ("(a＋b)²＝2ab＋c²", True),
            ("(a＋b)²＝4ab＋c²", False),
            ("a²＋b²＝2ab＋c²", False),
            ("(a＋b)²＝ab＋c²", False),
        ],
        "fb": "四个三角形每个 ½ab，共 2ab；中间正方形面积 c²；整体面积 (a＋b)²。",
    },
    {
        "stem": "把 (a＋b)²＝2ab＋c² 展开、两边减去 2ab，得到（　）",
        "opts": [("a²＋b²＝c²", True), ("a²＋2ab＋b²＝c²", False), ("a²－b²＝c²", False), ("a＋b＝c", False)],
        "fb": "(a＋b)²＝a²＋2ab＋b²；两边减 2ab，得 a²＋b²＝c²。",
    },
    {
        "stem": "梯形面积法中，梯形面积是 ½(a＋b)²，两个三角形面积和是 ab，中间三角形面积是 ½c²。两边同乘 2 得（　）",
        "opts": [
            ("(a＋b)²＝2ab＋c²", True),
            ("(a＋b)²＝ab＋c²", False),
            ("(a＋b)²＝4ab＋c²", False),
            ("a²＋b²＝ab＋c²", False),
        ],
        "fb": "½(a＋b)²＝ab＋½c²，两边同乘 2 得 (a＋b)²＝2ab＋c²，再化简得 a²＋b²＝c²。",
    },
    {
        "stem": "证明中把「整体面积」写成「各部分面积之和」，依据是（　）",
        "opts": [("面积的可加性", True), ("勾股定理", False), ("全等三角形对应边相等", False), ("正方形四边相等", False)],
        "fb": "图形没有重叠、没有空隙时，整体面积等于各部分面积之和，这是面积法的依据。",
    },
    {
        "stem": "下列化简中，正确的是（　）",
        "opts": [
            ("(a＋b)²＝a²＋b²", False),
            ("(a＋b)²＝a²＋2ab＋b²", True),
            ("(a＋b)²＝a²＋ab＋b²", False),
            ("(a＋b)²＝2a＋2b", False),
        ],
        "fb": "(a＋b)²＝a²＋2ab＋b²；少了 2ab 是最常见的错误。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>赵爽弦图：大正方形＝四个三角形＋中间正方形</h2></div>
    <p class="sec-sub">点「下一步」，图上会依次高亮大正方形、四个三角形、中间正方形。每一步都看读数里的面积。</p>
    <div class="card">
      <div class="stage"><svg id="zhaoStage" viewBox="0 0 680 460" role="img" aria-label="赵爽弦图"></svg></div>
      <div class="readout" id="zhaoReadout"></div>
      <p class="proof-note"><b>图注：</b>大正方形边长 a＋b；四个直角三角形直角边 a、b；中间正方形边长 c。</p>
      <div id="zhaoChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>梯形面积法：同一个结论，另一种拼法</h2></div>
    <p class="sec-sub">两个全等直角三角形 + 中间等腰直角三角形拼成梯形。点「下一步」，看每一块面积怎样进等式。</p>
    <div class="card">
      <div class="stage"><svg id="trapStage" viewBox="0 0 680 460" role="img" aria-label="梯形面积法证明勾股定理"></svg></div>
      <div class="readout" id="trapReadout"></div>
      <p class="proof-note"><b>图注：</b>梯形两底 a、b，高 a＋b；中间三角形的两条直角边都是 c。</p>
      <div id="trapChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      面积法证明的骨架：<b>整体面积＝各部分面积之和</b>。赵爽弦图给出 (a＋b)²＝2ab＋c²；梯形法给出 ½(a＋b)²＝ab＋½c²。两边化简都得到 a²＋b²＝c²。
      <p class="transfer"><b>最容易丢分：</b>把 (a＋b)² 写成 a²＋b²；四个三角形面积忘记 ½；中间正方形边长看错；等式一边减 2ab，另一边没减。</p>
      <div class="exam">
        <b>长春真题回看：</b>长春卷不直接考「默写证明」，但 2021、2022、2025 的网格题都在用「平方和」；2023、2024 的综合题在用勾股定理列方程。证明过程练的是「为什么可以这样算」，这正是综合题里不丢步骤分的关键。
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
  <h2>教师模式 · 阅读与思考 勾股定理的证明</h2>
  <p>2024 人教版八下第二十章「阅读与思考 勾股定理的证明」（p38–40）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解赵爽弦图与梯形面积法；能说出每一步的面积依据；知道证明不是「背结论」，而是「整体面积＝各部分面积之和」。</p>

  <h3>3 分钟开场</h3>
  <p>先问：大正方形边长 a＋b，面积是多少？学生答 (a＋b)²。再问：它由哪几块组成？四个直角三角形和中间一个正方形。让学生自己把 49＝24＋25 写出来，再换字母。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>赵爽弦图：大正方形 (a＋b)²；四个三角形 4×½ab＝2ab；中间 c²。</li>
    <li>(a＋b)²＝2ab＋c² → a²＋2ab＋b²＝2ab＋c² → a²＋b²＝c²。</li>
    <li>梯形法：½(a＋b)²＝ab＋½c²；两边同乘 2，同样化简。</li>
    <li>依据：正方形面积、三角形面积、面积可加性、等式两边同减/同乘。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易把 (a＋b)² 直接写成 a²＋b²，漏掉 2ab；或者四个三角形面积忘记 ½，写成 4ab。屏幕上把每块面积单独亮出来，再合成等式，能逼学生看到 2ab 从哪里来。</p>

  <h3>易错点</h3>
  <ol>
    <li>(a＋b)² 漏 2ab。</li>
    <li>四个三角形面积忘记 ½。</li>
    <li>中间正方形边长看错（本图是 c，不是 a＋b）。</li>
    <li>等式两边不同步。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷不直接考默写证明，但网格题里的「平方和」、综合题里的「列方程」都来自这条证明链。学生能说清 2ab 从哪里来，综合题里就不容易漏步骤。</p>

  <h3>课后 1 题</h3>
  <p>用赵爽弦图证明 a²＋b²＝c² 时，若 a＝6，b＝8，求大正方形面积与中间正方形面积。答：(6＋8)²＝196；c²＝100；四个三角形面积和＝4×½×6×8＝96；96＋100＝196。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + RAD_JS + PYTH_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var zsv = $("zhaoStage");
  if (!zsv) return;

  var U = 44, ox = 170, oy = 70;
  var O1 = [ox, oy], O2 = [ox + 7 * U, oy], O3 = [ox + 7 * U, oy + 7 * U], O4 = [ox, oy + 7 * U];
  var T1 = [O1, [ox + 4 * U, oy], [ox, oy + 3 * U]];
  var T2 = [[ox + 7 * U, oy], [ox + 7 * U, oy + 4 * U], [ox + 4 * U, oy]];
  var T3 = [[ox + 7 * U, oy + 7 * U], [ox + 3 * U, oy + 7 * U], [ox + 7 * U, oy + 4 * U]];
  var T4 = [[ox, oy + 7 * U], [ox, oy + 3 * U], [ox + 3 * U, oy + 7 * U]];
  var IN = [[ox + 4 * U, oy], [ox + 7 * U, oy + 4 * U], [ox + 3 * U, oy + 7 * U], [ox, oy + 3 * U]];

  var zG = C6.svg("g", { transform: "translate(324,240) scale(1.30) translate(-324,-224)" }, zsv);
  var zOuter = P.poly(zG, [O1, O2, O3, O4], { fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.4 });
  var zT1 = P.poly(zG, T1, { fill: "rgba(163,84,31,.20)", stroke: "#a3541f", "stroke-width": 1.4 });
  var zT2 = P.poly(zG, T2, { fill: "rgba(163,84,31,.20)", stroke: "#a3541f", "stroke-width": 1.4 });
  var zT3 = P.poly(zG, T3, { fill: "rgba(163,84,31,.20)", stroke: "#a3541f", "stroke-width": 1.4 });
  var zT4 = P.poly(zG, T4, { fill: "rgba(163,84,31,.20)", stroke: "#a3541f", "stroke-width": 1.4 });
  var zInner = P.poly(zG, IN, { fill: "rgba(79,107,58,.20)", stroke: "#4f6b3a", "stroke-width": 2.2 });
  var zTri = [zT1, zT2, zT3, zT4];

  G.txt(zG, [ox + 3.5 * U, oy - 12], "a＋b＝7", { "font-size": 18, "font-weight": 600, fill: "#83401a" });
  G.txt(zG, [ox + 2 * U, oy + 16], "4", { "font-size": 17, fill: "#7a4b2a" });
  G.txt(zG, [ox + 14, oy + 1.5 * U], "3", { "font-size": 17, fill: "#7a4b2a" });
  G.txt(zG, [ox + 5.5 * U, oy + 3.5 * U], "c²＝25", { "font-size": 19, "font-weight": 600, fill: "#3f5a2c" });
  var zLabels = [];
  var zi;
  for (zi = 0; zi < 4; zi++) {
    var t = [T1, T2, T3, T4][zi];
    var cx = (t[0][0] + t[1][0] + t[2][0]) / 3, cy = (t[0][1] + t[1][1] + t[2][1]) / 3;
    zLabels.push(G.txt(zG, [cx, cy + 5], "6", { "font-size": 16, fill: "#7a4b2a" }));
  }

  function zhaoStep(n) {
    var dim = "0.30";
    zOuter.setAttribute("opacity", n === 0 ? "1" : "0.55");
    zOuter.setAttribute("stroke-width", n === 0 ? "4" : "2.4");
    zInner.setAttribute("opacity", n === 2 ? "1" : (n === 3 || n === 4 ? "1" : dim));
    for (var i = 0; i < zTri.length; i++) {
      zTri[i].setAttribute("opacity", n === 1 ? "1" : (n === 0 || n === 2 ? dim : "0.75"));
      zLabels[i].setAttribute("opacity", n === 1 ? "1" : "0.45");
    }
    var box = $("zhaoReadout");
    box.className = "readout";
    if (n === 0) box.innerHTML = "<b>大正方形面积＝(a＋b)²＝7²＝49</b><small>边长是 a＋b，依据：正方形面积＝边长²。</small>";
    else if (n === 1) box.innerHTML = "<b>四个三角形面积和＝4×½×3×4＝24</b><small>每个 ½ab，四个全等，依据：三角形面积＝½×底×高。</small>";
    else if (n === 2) box.innerHTML = "<b>中间正方形面积＝c²＝5²＝25</b><small>四边相等、四角为直角，所以是正方形；依据：正方形面积＝边长²。</small>";
    else if (n === 3) box.innerHTML = "<b>49＝24＋25，即 (a＋b)²＝2ab＋c²</b><small>依据：整体面积＝各部分面积之和。</small>";
    else box.innerHTML = "<b>展开、两边减 2ab：a²＋b²＝c²</b><small>(a＋b)²＝a²＋2ab＋b²；减去 2ab 后只剩 a²＋b²。</small>";
  }

  G.chain({
    root: $("zhaoChain"),
    steps: [
      { expr: "大正方形面积：(a＋b)²", basis: "依据：正方形面积＝边长²" },
      { expr: "四个三角形面积和：4×½ab＝2ab", basis: "依据：三角形面积＝½×底×高，四个全等" },
      { expr: "中间正方形面积：c²", basis: "依据：四边相等、四角为直角" },
      { expr: "(a＋b)²＝2ab＋c²", basis: "依据：整体面积＝各部分面积之和" },
      { expr: "a²＋b²＝c²", basis: "依据：展开后两边同减 2ab" }
    ],
    onStep: zhaoStep
  });
  zhaoStep(0);

  /* ---------- 屏 2：梯形面积法 ---------- */
  var tsv = $("trapStage");
  if (!tsv) return;
  var V = 44, bx = 150, by = 380;
  var Q1 = [bx, by], Q2 = [bx + 7 * V, by], Q3 = [bx + 7 * V, by - 3 * V], Q4 = [bx, by - 4 * V];
  var A1 = [bx, by], A2 = [bx + 3 * V, by], A3 = [bx, by - 4 * V];
  var B1 = [bx + 3 * V, by], B2 = [bx + 7 * V, by], B3 = [bx + 7 * V, by - 3 * V];
  var M1 = [bx, by - 4 * V], M2 = [bx + 3 * V, by], M3 = [bx + 7 * V, by - 3 * V];

  var tG = C6.svg("g", { transform: "translate(304,258) scale(1.55) translate(-304,-292)" }, tsv);
  var tOuter = P.poly(tG, [Q1, Q2, Q3, Q4], { fill: "#fffdf8", stroke: "#83401a", "stroke-width": 2.2 });
  var tA = P.poly(tG, [A1, A2, A3], { fill: "rgba(163,84,31,.20)", stroke: "#a3541f", "stroke-width": 1.5 });
  var tB = P.poly(tG, [B1, B2, B3], { fill: "rgba(47,111,143,.18)", stroke: "#2f6f8f", "stroke-width": 1.5 });
  var tM = P.poly(tG, [M1, M2, M3], { fill: "rgba(79,107,58,.20)", stroke: "#4f6b3a", "stroke-width": 2 });
  C6.svg("path", { d: G.rightMark(Q1, [1, 0], [0, -1], 14), fill: "none", stroke: "#a3541f", "stroke-width": 1.5 }, tG);
  C6.svg("path", { d: G.rightMark(Q2, [-1, 0], [0, -1], 14), fill: "none", stroke: "#2f6f8f", "stroke-width": 1.5 }, tG);
  C6.svg("path", { d: G.rightMark(M2, [-0.6, -0.8], [0.8, -0.6], 12), fill: "none", stroke: "#4f6b3a", "stroke-width": 1.5 }, tG);
  G.txt(tG, [bx - 24, by - 2 * V], "b＝4", { "font-size": 17, fill: "#2f6f8f" });
  G.txt(tG, [bx + 7 * V + 22, by - 1.5 * V], "a＝3", { "font-size": 17, fill: "#a3541f" });
  G.txt(tG, [bx + 3.5 * V, by + 18], "高 a＋b＝7", { "font-size": 17, fill: "#83401a" });
  G.txt(tG, [bx + 1.3 * V, by - 1.9 * V], "6", { "font-size": 16, fill: "#7a4b2a" });
  G.txt(tG, [bx + 5.5 * V, by - 1.4 * V], "6", { "font-size": 16, fill: "#245a78" });
  G.txt(tG, [bx + 3.5 * V, by - 1.6 * V], "½c²", { "font-size": 17, fill: "#3f5a2c" });

  function trapStep(n) {
    tOuter.setAttribute("opacity", n === 0 ? "1" : "0.6");
    tA.setAttribute("opacity", n === 1 ? "1" : "0.55");
    tB.setAttribute("opacity", n === 1 ? "1" : "0.55");
    tM.setAttribute("opacity", n === 2 || n === 3 || n === 4 ? "1" : "0.45");
    var box = $("trapReadout");
    box.className = "readout";
    if (n === 0) box.innerHTML = "<b>梯形面积＝½(a＋b)²＝½×7²</b><small>两底 a、b，高 a＋b；依据：梯形面积＝½×（上底＋下底）×高。</small>";
    else if (n === 1) box.innerHTML = "<b>两个直角三角形面积和＝2×½×3×4＝12</b><small>两个三角形全等，每个 ½ab；依据：三角形面积公式。</small>";
    else if (n === 2) box.innerHTML = "<b>中间三角形面积＝½c²</b><small>两条直角边都是 c；依据：三角形面积＝½×底×高。</small>";
    else if (n === 3) box.innerHTML = "<b>½(a＋b)²＝ab＋½c²</b><small>依据：整体面积＝各部分面积之和。</small>";
    else box.innerHTML = "<b>两边同乘 2：49＝24＋25，展开得 a²＋b²＝c²</b><small>(a＋b)²＝2ab＋c²；展开、两边减 2ab。</small>";
  }

  G.chain({
    root: $("trapChain"),
    steps: [
      { expr: "梯形面积：½(a＋b)²", basis: "依据：梯形面积＝½×（上底＋下底）×高" },
      { expr: "两个直角三角形面积和：ab", basis: "依据：两个全等三角形，每个 ½ab" },
      { expr: "中间三角形面积：½c²", basis: "依据：两条直角边都是 c" },
      { expr: "½(a＋b)²＝ab＋½c²", basis: "依据：整体面积＝各部分面积之和" },
      { expr: "a²＋b²＝c²", basis: "依据：两边同乘 2，展开后减 2ab" }
    ],
    onStep: trapStep
  });
  trapStep(0);
})();
"""

MIS = mis_block([
    ("(a＋b)² 漏掉 2ab", "(a＋b)²＝<b>a²＋2ab＋b²</b>；直接把 (a＋b)² 写成 a²＋b²，是证明题最常见的丢分点。"),
    ("四个三角形忘记 ½", "每个三角形面积是 <b>½ab</b>，四个一共 2ab；写成 4ab 就把面积放大了一倍。"),
    ("中间正方形边长看错", "本图大正方形边长是 a＋b，中间正方形边长是 <b>c</b>；不要看反。"),
    ("等式两边不同步", "一边减 2ab，另一边也要减；一边乘 2，另一边也要乘 2。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
