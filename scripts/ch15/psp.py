# -*- coding: utf-8 -*-
"""15.sp 综合与实践 最短路径问题（3 屏：将军饮马 / 造桥选址 / 方法总结）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "最短路径问题"
SUBTITLE = "用轴对称把折线路径变成直线路径，依据是「两点之间，线段最短」。"

GOAL = "本节解决两类最短路径：将军饮马（同侧两点，在直线上找一点使距离和最小）和造桥选址（两平行线之间架一座定宽的桥）。核心动作只有两个：作对称点、平移。对应课本 p94–96。"

EXTRA_CSS = GEO_CSS + r"""
  .method { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 12px; }
  .method .m { padding: 12px 14px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .method .m b { display: block; font-family: var(--serif); font-size: 17px; color: var(--brand-deep); }
  .method .m span { display: block; margin-top: 4px; font-size: 13px; color: var(--ink2); }
  @media (max-width: 760px) { .method { grid-template-columns: 1fr; } }
"""

_QUIZ = [
    {
        "stem": "将军饮马问题中，把 A 关于河岸 l 对称到 A′，则 AP＋PB 的最小值等于（　）",
        "opts": [
            ("AB", False),
            ("A′B", True),
            ("A′P", False),
            ("AA′", False),
        ],
        "fb": "AP＝A′P，所以 AP＋PB＝A′P＋PB≥A′B，当 A′、P、B 共线时取等号，最小值就是 A′B。",
    },
    {
        "stem": "将军饮马中，点 P 应取在（　）",
        "opts": [
            ("A′B 与河岸 l 的交点", True),
            ("AB 与河岸 l 的交点", False),
            ("A 在 l 上的垂足", False),
            ("河岸的中点", False),
        ],
        "fb": "连接 A′B，与 l 的交点就是使 A′P＋PB 最小的点，也就是 AP＋PB 最小的点。",
    },
    {
        "stem": "造桥选址中，先把 A 沿垂直于河岸的方向平移一个桥宽得到 A″，目的是（　）",
        "opts": [
            ("把桥宽 MN 从折线路径中「消掉」", True),
            ("让 A 离河岸更近", False),
            ("让桥更短", False),
            ("没有作用，只是画图方便", False),
        ],
        "fb": "MN 长度固定，AM＋MN＋NB＝(AM＋NB)＋MN；把 A 平移到 A″ 后 AM＝A″N，于是 AM＋NB＝A″N＋NB≥A″B。",
    },
    {
        "stem": "最短路径问题最终依据的是（　）",
        "opts": [
            ("垂线段最短", False),
            ("两点之间，线段最短", True),
            ("三角形两边之和大于第三边，但可以取等号", False),
            ("两点确定一条直线", False),
        ],
        "fb": "轴对称只是把折线转化成了直线路径，最后一步的依据是「两点之间，线段最短」。",
    },
    {
        "stem": "若 A、B 在河岸 l 的两侧，要在 l 上找 P 使 AP＋PB 最小，则 P 应取（　）",
        "opts": [
            ("直接连接 AB 与 l 的交点", True),
            ("A 关于 l 的对称点与 B 的连线与 l 的交点", False),
            ("A 在 l 上的垂足", False),
            ("无法确定", False),
        ],
        "fb": "A、B 在两侧时，直接连 AB 与 l 的交点就使 AP＋PB＝AB 最小，不需要再作对称点。作对称点是同侧情形。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>将军饮马：同侧两点，直线上找一点</h2></div>
    <p class="sec-sub">拖动河岸上的点 P，看 AP＋PB 怎样先减后增。绿色虚线是 A 关于河岸的对称点 A′ 与 B 的连线。</p>
    <div class="card">
      <div class="stage"><svg id="horseStage" viewBox="0 0 680 420" role="img" aria-label="将军饮马最短路径"></svg></div>
      <div class="readout" id="horseReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-case="min">取最小值</button>
        <button class="btn" type="button" id="resetP">重置 P</button>
      </div>
      <p class="note"><b>课本 p94：</b>作 A 关于直线 l 的对称点 A′，连接 A′B 交 l 于点 P，则点 P 就是所求。依据：AP＝A′P，AP＋PB＝A′P＋PB≥A′B，<b>两点之间，线段最短</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>造桥选址：两平行河岸，桥宽固定</h2></div>
    <p class="sec-sub">拖动 M，桥 MN 始终垂直于河岸、宽度不变。把 A 沿垂直河岸方向平移一个桥宽得到 A″，看 A″、M、B 什么时候共线。</p>
    <div class="card">
      <div class="stage"><svg id="bridgeStage" viewBox="0 0 680 420" role="img" aria-label="造桥选址最短路径"></svg></div>
      <div class="readout" id="bridgeReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-case="min">取最小值</button>
        <button class="btn" type="button" id="resetM">重置 M</button>
      </div>
      <p class="note"><b>课本 p95：</b>桥宽 MN 固定，AM＋MN＋NB＝(AM＋NB)＋MN。把 A 平移到 A″，使 AA″＝MN 且 AA″⊥河岸，则 AM＝A″N，于是 AM＋NB＝A″N＋NB≥A″B。当 A″、N、B 共线时取最小值。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>方法总结：三步走</h2></div>
    <div class="card">
      <div class="stage"><svg id="sumStage" viewBox="0 0 680 420" role="img" aria-label="最短路径方法总结"></svg></div>
      <div class="method">
        <div class="m"><b>① 定对称轴</b><span>找出作为「河岸」「街道」的那条直线 l。</span></div>
        <div class="m"><b>② 作对称点 / 平移</b><span>同侧两点作对称点；有定宽桥就把一个点沿垂直方向平移桥宽。</span></div>
        <div class="m"><b>③ 连定点，取交点</b><span>连接对称点（或平移点）与另一定点，与 l 的交点就是所求；最后写依据。</span></div>
      </div>
      <p class="note"><b>为什么不是直接连 AB：</b>同侧时 AB 不经过河岸，AP＋PB 是折线；只有把 A 对称过去，折线才变成直线段 A′B，才能用「两点之间，线段最短」。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三步：<b>定对称轴 → 作对称点（或平移）→ 连定点取交点</b>。依据：<b>两点之间，线段最短</b>。
      <p class="transfer"><b>最容易丢分：</b>对称点作错方向；忘记桥宽；把「垂线段最短」和「两点之间线段最短」混用；只求点不写依据。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 23 题等腰三角形中求正方形的最小值、2025 年第 23 题等腰直角三角形中的动线段，都用「对称转化 + 两点之间线段最短」；2022 年第 22 题折叠后的线段最小值也走同一思路。<br>
        <b>教材复习题原型：</b>在直线上找一点使到两定点距离和最小；两平行线间架桥使路径最短；证明最小值并写出依据。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 综合与实践 最短路径问题</h2>
  <p>2024 人教版八上第十五章综合与实践（p94–96），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>会用轴对称把同侧两点的折线路径转化为直线路径；会处理两平行线间定宽桥的选址；能写清「作图 + 证明 + 依据」。</p>

  <h3>3 分钟开场</h3>
  <p>在黑板同侧画 A、B 和一条河岸 l，问：从 A 出发到河边喝水再回 B，走哪条路最短？先让学生指，再用对称点验证。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>将军饮马：A 关于 l 对称到 A′，连 A′B 交 l 于 P。</li>
    <li>证明：AP＝A′P，AP＋PB＝A′P＋PB≥A′B。</li>
    <li>造桥选址：A 沿垂直河岸方向平移桥宽得 A″，连 A″B 交对岸于 N。</li>
    <li>依据：两点之间，线段最短。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>对称点作到错误的一侧，折线没有变成直线。</li>
    <li>造桥时忘记桥宽，直接把 A、B 相连。</li>
    <li>把「垂线段最短」当成最后依据。</li>
    <li>只画出点 P，不写「为什么最小」的证明。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常把最短路径嵌在等腰三角形、矩形、正方形背景中：2024 第 23 题、2025 第 23 题都是「动点 + 最小值」。解题第一步永远是找对称轴、作对称点。</p>

  <h3>课后 1 题</h3>
  <p>直线 l 同侧有 A、B，A 到 l 的距离为 2，B 到 l 的距离为 5，A、B 在 l 上的投影相距 6。求 AP＋PB 的最小值。答：A′B＝√(6²＋7²)＝√85。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function setLine(n, P, Q) { n.setAttribute("x1", P[0]); n.setAttribute("y1", P[1]); n.setAttribute("x2", Q[0]); n.setAttribute("y2", Q[1]); }
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }
  function fmt(v) { return C6.fmt(v); }

  /* ================= 01 将军饮马 ================= */
  var s1Svg = $("horseStage");
  if (s1Svg) {
    var s1A = [150, 90], s1B = [520, 120], s1LY = 250;
    var s1A2 = [150, 410];
    var s1X0 = 150 + (520 - 150) * (410 - s1LY) / (410 - 120);
    var s1P = [250, s1LY];
    G.line(s1Svg, [54, s1LY], [626, s1LY], { stroke: "#2f6f8f", "stroke-width": 2.4 });
    G.txt(s1Svg, [600, s1LY - 10], "河岸 l", { "font-size": 12.5, fill: "#2f6f8f" });
    var s1LineA2B = G.line(s1Svg, s1A2, s1B, { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "7 5" });
    var s1LineAA2 = G.line(s1Svg, s1A, s1A2, { stroke: "#b9863c", "stroke-width": 1.3, "stroke-dasharray": "4 4" });
    var s1LineAP = G.line(s1Svg, s1A, s1P, { stroke: "#a3541f", "stroke-width": 2.8 });
    var s1LinePB = G.line(s1Svg, s1P, s1B, { stroke: "#a3541f", "stroke-width": 2.8 });
    var s1DotA = G.circle(s1Svg, s1A, 5.5, { fill: "#a3541f" });
    var s1DotB = G.circle(s1Svg, s1B, 5.5, { fill: "#a3541f" });
    var s1DotA2 = G.circle(s1Svg, s1A2, 5, { fill: "#4f6b3a" });
    var s1DotP = G.circle(s1Svg, s1P, 6, { fill: "#cd6a2e" });
    var s1Hit = G.circle(s1Svg, s1P, 15, { fill: "transparent" });
    var s1LabA = G.txt(s1Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s1LabB = G.txt(s1Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s1LabA2 = G.txt(s1Svg, [0, 0], "A′", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var s1LabP = G.txt(s1Svg, [0, 0], "P", { "font-size": 15, "font-weight": 600, fill: "#cd6a2e" });
    var s1Best = G.txt(s1Svg, [0, 0], "", { "font-size": 12.5, "font-weight": 600, fill: "#4f6b3a" });

    function s1Draw() {
      setLine(s1LineAP, s1A, s1P); setLine(s1LinePB, s1P, s1B);
      s1DotP.setAttribute("cx", s1P[0]); s1DotP.setAttribute("cy", s1P[1]);
      s1Hit.setAttribute("cx", s1P[0]); s1Hit.setAttribute("cy", s1P[1]);
      setT(s1LabA, [s1A[0] - 18, s1A[1] - 8], "A");
      setT(s1LabB, [s1B[0] + 18, s1B[1] - 8], "B");
      setT(s1LabA2, [s1A2[0] - 20, s1A2[1] - 6], "A′");
      setT(s1LabP, [s1P[0] + 10, s1P[1] - 12], "P");
      var ap = G.dist(s1A, s1P), pb = G.dist(s1P, s1B);
      var sum = ap + pb, best = G.dist(s1A2, s1B);
      var isMin = Math.abs(s1P[0] - s1X0) < 2;
      setT(s1Best, [s1X0 + 8, s1LY + 20], isMin ? "最小" : "");
      $("horseReadout").innerHTML = "<b>读数：</b>AP＝" + fmt(ap) + "，PB＝" + fmt(pb) + "，AP＋PB＝" + fmt(sum) +
        "；A′B＝" + fmt(best) + "。" + (isMin ? "<b>P 在 A′B 与 l 的交点处，和最小。</b>"
          : "当前比最小值多 " + fmt(sum - best) + "，继续拖动找交点。");
    }
    G.drag(s1Svg, s1Hit, function (p) {
      s1P = [C6.clamp(p.x, 100, 600), s1LY];
      s1Draw();
    });
    var s1Min = document.querySelector("button[data-case='min']");
    if (s1Min) s1Min.addEventListener("click", function () { s1P = [s1X0, s1LY]; s1Draw(); });
    var s1Reset = $("resetP");
    if (s1Reset) s1Reset.addEventListener("click", function () { s1P = [250, s1LY]; s1Draw(); });
    s1Draw();
  }

  /* ================= 02 造桥选址 ================= */
  var s2Svg = $("bridgeStage");
  if (s2Svg) {
    var s2A = [150, 120], s2B = [520, 380];
    var s2Y1 = 260, s2Y2 = 330, s2W = 70;
    var s2A2 = [150, 190];
    var s2X0 = 150 + (520 - 150) * (330 - 190) / (380 - 190);
    var s2M = [250, s2Y1];
    G.line(s2Svg, [54, s2Y1], [626, s2Y1], { stroke: "#2f6f8f", "stroke-width": 2.2 });
    G.line(s2Svg, [54, s2Y2], [626, s2Y2], { stroke: "#2f6f8f", "stroke-width": 2.2 });
    G.txt(s2Svg, [602, s2Y1 - 10], "河岸 l₁", { "font-size": 12, fill: "#2f6f8f" });
    G.txt(s2Svg, [602, s2Y2 + 18], "河岸 l₂", { "font-size": 12, fill: "#2f6f8f" });
    var s2LineA2B = G.line(s2Svg, s2A2, s2B, { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "7 5" });
    var s2LineAA2 = G.line(s2Svg, s2A, s2A2, { stroke: "#b9863c", "stroke-width": 1.3, "stroke-dasharray": "4 4" });
    var s2LineAM = G.line(s2Svg, s2A, s2M, { stroke: "#a3541f", "stroke-width": 2.6 });
    var s2LineMN = G.line(s2Svg, s2M, [s2M[0], s2Y2], { stroke: "#83401a", "stroke-width": 4 });
    var s2LineNB = G.line(s2Svg, [s2M[0], s2Y2], s2B, { stroke: "#a3541f", "stroke-width": 2.6 });
    var s2DotA = G.circle(s2Svg, s2A, 5.5, { fill: "#a3541f" });
    var s2DotB = G.circle(s2Svg, s2B, 5.5, { fill: "#a3541f" });
    var s2DotA2 = G.circle(s2Svg, s2A2, 5, { fill: "#4f6b3a" });
    var s2DotM = G.circle(s2Svg, s2M, 6, { fill: "#cd6a2e" });
    var s2DotN = G.circle(s2Svg, [s2M[0], s2Y2], 5, { fill: "#83401a" });
    var s2Hit = G.circle(s2Svg, s2M, 15, { fill: "transparent" });
    var s2LabA = G.txt(s2Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s2LabB = G.txt(s2Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s2LabA2 = G.txt(s2Svg, [0, 0], "A″", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    var s2LabM = G.txt(s2Svg, [0, 0], "M", { "font-size": 14, "font-weight": 600, fill: "#cd6a2e" });
    var s2LabN = G.txt(s2Svg, [0, 0], "N", { "font-size": 14, "font-weight": 600, fill: "#83401a" });
    var s2Best = G.txt(s2Svg, [0, 0], "", { "font-size": 12.5, "font-weight": 600, fill: "#4f6b3a" });
    function s2Draw() {
      var M = s2M, N = [M[0], s2Y2];
      setLine(s2LineAM, s2A, M); setLine(s2LineMN, M, N); setLine(s2LineNB, N, s2B);
      s2DotM.setAttribute("cx", M[0]); s2DotM.setAttribute("cy", M[1]);
      s2DotN.setAttribute("cx", N[0]); s2DotN.setAttribute("cy", N[1]);
      s2Hit.setAttribute("cx", M[0]); s2Hit.setAttribute("cy", M[1]);
      setT(s2LabA, [s2A[0] - 18, s2A[1] - 8], "A");
      setT(s2LabB, [s2B[0] + 18, s2B[1] - 8], "B");
      setT(s2LabA2, [s2A2[0] - 22, s2A2[1] - 6], "A″");
      setT(s2LabM, [M[0] - 18, M[1] - 8], "M");
      setT(s2LabN, [N[0] - 18, N[1] + 16], "N");
      var am = G.dist(s2A, M), nb = G.dist(N, s2B);
      var total = am + s2W + nb;
      var best = G.dist(s2A2, s2B) + s2W;
      var isMin = Math.abs(M[0] - s2X0) < 2;
      setT(s2Best, [s2X0 + 8, s2Y1 + 20], isMin ? "最小" : "");
      $("bridgeReadout").innerHTML = "<b>读数：</b>AM＝" + fmt(am) + "，MN＝" + fmt(s2W) + "，NB＝" + fmt(nb) +
        "，总和＝" + fmt(total) + "；最小值 A″B＋MN＝" + fmt(best) + "。" +
        (isMin ? "<b>A″、N、B 共线，路径最短。</b>" : "当前比最小值多 " + fmt(total - best) + "。");
    }
    G.drag(s2Svg, s2Hit, function (p) {
      s2M = [C6.clamp(p.x, 100, 600), s2Y1];
      s2Draw();
    });
    var s2Min = document.querySelector("button[data-case='min']");
    if (s2Min) s2Min.addEventListener("click", function () { s2M = [s2X0, s2Y1]; s2Draw(); });
    var s2Reset = $("resetM");
    if (s2Reset) s2Reset.addEventListener("click", function () { s2M = [250, s2Y1]; s2Draw(); });
    s2Draw();
  }

  /* ================= 03 方法总结（静态） ================= */
  var s3Svg = $("sumStage");
  if (s3Svg) {
    var s3LY = 250, s3A = [160, 90], s3B = [540, 130], s3A2 = [160, 410];
    var s3X0 = 160 + (540 - 160) * (410 - s3LY) / (410 - 130);
    G.line(s3Svg, [54, s3LY], [626, s3LY], { stroke: "#2f6f8f", "stroke-width": 2.2 });
    G.txt(s3Svg, [600, s3LY - 10], "l", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    G.line(s3Svg, s3A2, s3B, { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "7 5" });
    G.line(s3Svg, s3A, s3A2, { stroke: "#b9863c", "stroke-width": 1.3, "stroke-dasharray": "4 4" });
    G.line(s3Svg, s3A, [s3X0, s3LY], { stroke: "#a3541f", "stroke-width": 2.6 });
    G.line(s3Svg, [s3X0, s3LY], s3B, { stroke: "#a3541f", "stroke-width": 2.6 });
    G.circle(s3Svg, s3A, 5.5, { fill: "#a3541f" });
    G.circle(s3Svg, s3B, 5.5, { fill: "#a3541f" });
    G.circle(s3Svg, s3A2, 5, { fill: "#4f6b3a" });
    G.circle(s3Svg, [s3X0, s3LY], 6, { fill: "#cd6a2e" });
    G.txt(s3Svg, [s3A[0] - 18, s3A[1] - 8], "A", { "font-size": 15, "font-weight": 600 });
    G.txt(s3Svg, [s3B[0] + 18, s3B[1] - 8], "B", { "font-size": 15, "font-weight": 600 });
    G.txt(s3Svg, [s3A2[0] - 21, s3A2[1] - 6], "A′", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a" });
    G.txt(s3Svg, [s3X0 + 10, s3LY - 12], "P", { "font-size": 15, "font-weight": 600, fill: "#cd6a2e" });
    G.txt(s3Svg, [340, 40], "AP＋PB＝A′P＋PB ≥ A′B", { "font-size": 16, "font-weight": 600, fill: "#83401a" });
  }
})();
"""

MIS = mis_block([
    ("对称点作错方向", "同侧两点才需要作对称点，而且要把其中一个点对称到河岸的<b>另一侧</b>，折线才能拉直。"),
    ("造桥忘记桥宽", "桥宽固定，必须先把 A 沿垂直河岸方向平移一个桥宽，不能直接把 A、B 相连。"),
    ("依据写错", "最后一步的依据是「<b>两点之间，线段最短</b>」；垂线段最短是点到直线的距离问题，不要混用。"),
    ("只求点不写依据", "画出 P 之后要写「因为 AP＝A′P，所以 AP＋PB＝A′P＋PB≥A′B」，证明最小值成立。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
