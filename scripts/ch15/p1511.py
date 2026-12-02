# -*- coding: utf-8 -*-
"""15.1.1 轴对称及其性质（2 屏：轴对称图形 / 两个图形成轴对称）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "轴对称及其性质"
SUBTITLE = "沿一条直线折叠，直线两旁的部分能够互相重合——一个图形自身叫轴对称图形，两个图形之间叫成轴对称。"

GOAL = "本节分清两件事：轴对称图形说的是一个图形自身的对称性，成轴对称说的是两个图形的位置关系；不管哪一种，对称轴都是对应点连线的垂直平分线。对应课本 p62–66。"

EXTRA_CSS = GEO_CSS + r"""
  .axis-count { display: inline-block; min-width: 30px; padding: 0 8px; border-radius: 6px; background: #f3dfc0; color: var(--brand-deep); font-family: var(--serif); font-size: 19px; text-align: center; }
"""

_QUIZ = [
    {
        "stem": "下列说法正确的是（　）",
        "opts": [
            ("轴对称图形说的是两个图形的位置关系", False),
            ("成轴对称说的是一个图形自身的性质", False),
            ("轴对称图形是一个图形沿某条直线折叠后两部分重合", True),
            ("轴对称图形的对称轴一定只有一条", False),
        ],
        "fb": "轴对称图形是「一个图形自身」的性质；成轴对称是「两个图形之间」的位置关系。对称轴条数不固定，正方形有 4 条，圆有无数条。",
    },
    {
        "stem": "轴对称图形的对称轴是（　）",
        "opts": [
            ("线段", False),
            ("射线", False),
            ("直线", True),
            ("折线", False),
        ],
        "fb": "对称轴是直线，不是线段，也不是射线。画图时通常画成一条贯穿图形的直线。",
    },
    {
        "stem": "下列图形中，不是轴对称图形的是（　）",
        "opts": [
            ("等腰三角形", False),
            ("正方形", False),
            ("圆", False),
            ("平行四边形（非矩形、非菱形）", True),
        ],
        "fb": "一般平行四边形找不到一条直线使折叠后两部分重合，所以不是轴对称图形；但它可以是中心对称图形，两者不能混。",
    },
    {
        "stem": "两个图形成轴对称，对应点 A、A′ 的连线与对称轴 l 的关系是（　）",
        "opts": [
            ("AA′ 与 l 平行", False),
            ("AA′ 与 l 垂直，且 l 平分 AA′", True),
            ("l 只经过 A 点", False),
            ("AA′ 与 l 互相平分", False),
        ],
        "fb": "轴对称的性质：对称轴垂直平分连结两个对称点的线段。垂直、平分两个条件都要有。",
    },
    {
        "stem": "把一张纸对折后剪出一个三角形，展开得到的两个三角形（　）",
        "opts": [
            ("形状相同但大小不同", False),
            ("关于折痕成轴对称，对应边、对应角都相等", True),
            ("只是面积相等", False),
            ("一定全等但不一定成轴对称", False),
        ],
        "fb": "折痕就是对称轴，剪出的两个三角形关于折痕成轴对称，因此对应边、对应角分别相等，也一定全等。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>轴对称图形与它的对称轴</h2></div>
    <p class="sec-sub">点下面的按钮换图形：先自己找对称轴，再看读数核对条数。平行四边形是反例，重点看它为什么不行。</p>
    <div class="card">
      <div class="chiprow" id="figPick">
        <button class="chip is-on" type="button" data-fig="seg">线段</button>
        <button class="chip" type="button" data-fig="angle">角</button>
        <button class="chip" type="button" data-fig="iso">等腰三角形</button>
        <button class="chip" type="button" data-fig="square">正方形</button>
        <button class="chip" type="button" data-fig="circle">圆</button>
        <button class="chip" type="button" data-fig="para">平行四边形</button>
      </div>
      <div class="stage"><svg id="figStage" viewBox="0 0 680 400" role="img" aria-label="常见轴对称图形与对称轴"></svg></div>
      <div class="readout" id="figReadout"></div>
      <p class="note"><b>课本 p62：</b>如果一个平面图形沿一条直线折叠，直线两旁的部分能够互相重合，这个图形就叫作<b>轴对称图形</b>，这条直线就是它的<b>对称轴</b>。对称轴是<b>直线</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>两个图形成轴对称</h2></div>
    <p class="sec-sub">拖动左边三角形的任意顶点，右边始终是它关于直线 l 的对称图形。盯住三条对应点连线。</p>
    <div class="card">
      <div class="stage"><svg id="axialStage" viewBox="0 0 680 400" role="img" aria-label="两个三角形关于直线成轴对称"></svg></div>
      <div class="readout" id="axialReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-mode="link">显示 / 隐藏对应点连线</button>
        <button class="btn" type="button" id="axReset">重置位置</button>
      </div>
      <p class="note"><b>课本 p63：</b>把一个图形沿着某一条直线折叠，如果它能够与另一个图形完全重合，那么就说这两个图形关于这条直线<b>成轴对称</b>。折叠后重合的点是对应点，叫作<b>对称点</b>。性质：<b>对称轴垂直平分连结两个对称点的线段</b>。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>一个图形自身沿直线折叠能重合，叫轴对称图形</b>；<b>两个图形沿直线折叠能重合，叫成轴对称</b>；<b>对称轴垂直平分每一组对称点的连线</b>。
      <p class="transfer"><b>最容易丢分：</b>把「轴对称图形」和「成轴对称」混为一谈；把对称轴写成线段；认为平行四边形也是轴对称图形。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 22 题正方形纸片两次折叠、2023 年第 13 题正五边形两次折叠、2024 年第 22 题矩形翻折、2025 年第 7 题折叠直角三角形，第一步都是「折痕是对称轴，折叠前后对应边、对应角相等」。<br>
        <b>教材复习题原型：</b>判断图形是否为轴对称图形并画出对称轴；由成轴对称写出对应顶点、对应边、对应角。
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
  <h2>教师模式 · 15.1.1 轴对称及其性质</h2>
  <p>2024 人教版八上第十五章 15.1（p62–66），教材约 2 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>能判断一个图形是不是轴对称图形并指出对称轴；能区分「轴对称图形」与「成轴对称」；掌握「对称轴垂直平分对称点连线」并用它解题。</p>

  <h3>3 分钟开场</h3>
  <p>拿出一张纸对折、撕一个角、展开：为什么两边一模一样？把折痕画成直线，这条线就是对称轴。再问：一个等腰三角形本身有对称轴吗？两个三角形之间呢？引出两个概念。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>轴对称图形：<b>一个图形</b>沿直线折叠，两旁部分重合。</li>
    <li>成轴对称：<b>两个图形</b>沿直线折叠，完全重合。</li>
    <li>对称轴是<b>直线</b>；对称点是折叠后重合的点。</li>
    <li>性质：对称轴<b>垂直平分</b>对称点连线 ⇒ 对应线段相等、对应角相等。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>把两个概念说反：轴对称图形是「一个」，成轴对称是「两个」。</li>
    <li>对称轴画成线段，只在图形内部画一小段。</li>
    <li>认为平行四边形是轴对称图形，实际它只是中心对称。</li>
    <li>只会说「一样」，不会写「垂直平分」。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷连续五年考折叠：2021 第 22 题、2022 第 22 题、2023 第 13 题、2024 第 22 题、2025 第 7 题。折叠问题的第一句话永远是「由折叠得……」，把对应边、对应角写全再计算。</p>

  <h3>课后 1 题</h3>
  <p>△ABC 与 △A′B′C′ 关于直线 l 成轴对称，AA′ 交 l 于点 M。求证 l⊥AA′ 且 AM＝A′M。答：由成轴对称的定义，沿 l 折叠后 A 与 A′ 重合，故 M 是 AA′ 的中点且 AA′⊥l。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function setLine(n, P, Q) { n.setAttribute("x1", P[0]); n.setAttribute("y1", P[1]); n.setAttribute("x2", Q[0]); n.setAttribute("y2", Q[1]); }
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }

  /* ================= 01 轴对称图形 ================= */
  var s1Svg = $("figStage");
  if (s1Svg) {
    var groups = {};
    var info = {
      seg: ["线段", "2", "线段的垂直平分线和线段所在的直线，都是它的对称轴。"],
      angle: ["角", "1", "角平分线所在的直线是它的对称轴。"],
      iso: ["等腰三角形", "1", "顶角平分线（底边上的高）所在的直线是它的对称轴。"],
      square: ["正方形", "4", "两条中位线所在直线 + 两条对角线所在直线，共 4 条。"],
      circle: ["圆", "无数", "任意一条过圆心的直线都是对称轴，所以有无数条。"],
      para: ["平行四边形", "0", "沿任何一条直线折叠都不能重合，所以不是轴对称图形。"]
    };
    function group(key) {
      var g = C6.svg("g", { opacity: key === "seg" ? 1 : 0 }, s1Svg);
      groups[key] = g;
      return g;
    }
    /* 线段 */
    var s1GSeg = group("seg");
    G.line(s1GSeg, [180, 200], [500, 200], { stroke: "#a3541f", "stroke-width": 4 });
    G.line(s1GSeg, [340, 70], [340, 330], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    G.line(s1GSeg, [150, 200], [530, 200], { stroke: "#4f6b3a", "stroke-width": 2, "stroke-dasharray": "7 5" });
    G.txt(s1GSeg, [340, 60], "垂直平分线", { "font-size": 12, fill: "#2f6f8f" });
    G.txt(s1GSeg, [520, 188], "所在直线", { "font-size": 12, fill: "#4f6b3a" });
    /* 角 */
    var s1GAng = group("angle");
    var s1AV = [240, 300], s1AP = [520, 300], s1AQ = [400, 90];
    var s1Bis = G.unit(G.add(G.unit(G.sub(s1AP, s1AV)), G.unit(G.sub(s1AQ, s1AV))));
    G.line(s1GAng, s1AV, s1AP, { stroke: "#a3541f", "stroke-width": 3.4 });
    G.line(s1GAng, s1AV, s1AQ, { stroke: "#a3541f", "stroke-width": 3.4 });
    C6.svg("path", { d: G.arc(s1AV, s1AP, s1AQ, 56), fill: "none", stroke: "#b9863c", "stroke-width": 1.8 }, s1GAng);
    G.line(s1GAng, G.ray(s1AV, s1Bis, 320), G.ray(s1AV, [-s1Bis[0], -s1Bis[1]], 320), { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    var s1BisLab = [s1AV[0] + 150 * s1Bis[0], s1AV[1] + 150 * s1Bis[1]];
    G.txt(s1GAng, [s1BisLab[0] + 10, s1BisLab[1] - 6], "角平分线所在直线", { "font-size": 12, fill: "#2f6f8f" });
    /* 等腰三角形 */
    var s1GIso = group("iso");
    C6.svg("polygon", { points: "230,320 450,320 340,100", fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 3 }, s1GIso);
    G.line(s1GIso, [340, 70], [340, 350], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    G.txt(s1GIso, [340, 60], "对称轴", { "font-size": 12, fill: "#2f6f8f" });
    /* 正方形 */
    var s1GSq = group("square");
    C6.svg("polygon", { points: "220,100 460,100 460,340 220,340", fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 3 }, s1GSq);
    G.line(s1GSq, [340, 80], [340, 360], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    G.line(s1GSq, [200, 220], [480, 220], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "7 5" });
    G.line(s1GSq, [190, 70], [490, 370], { stroke: "#4f6b3a", "stroke-width": 2, "stroke-dasharray": "4 4" });
    G.line(s1GSq, [490, 70], [190, 370], { stroke: "#4f6b3a", "stroke-width": 2, "stroke-dasharray": "4 4" });
    /* 圆 */
    var s1GCir = group("circle");
    G.circle(s1GCir, [340, 200], 130, { fill: "rgba(163,84,31,.05)", stroke: "#a3541f", "stroke-width": 3 });
    var s1CirDirs = [0, 45, 90, 135];
    for (var s1i = 0; s1i < s1CirDirs.length; s1i++) {
      var s1r = s1CirDirs[s1i] * Math.PI / 180;
      G.line(s1GCir, [340 - 160 * Math.cos(s1r), 200 - 160 * Math.sin(s1r)],
        [340 + 160 * Math.cos(s1r), 200 + 160 * Math.sin(s1r)],
        { stroke: "#2f6f8f", "stroke-width": 1.8, "stroke-dasharray": "6 5" });
    }
    G.txt(s1GCir, [340, 360], "过圆心的直线都是对称轴", { "font-size": 12, fill: "#2f6f8f" });
    /* 平行四边形 */
    var s1GPar = group("para");
    C6.svg("polygon", { points: "210,130 430,130 500,310 280,310", fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 3 }, s1GPar);
    G.line(s1GPar, [340, 80], [340, 360], { stroke: "#a33b24", "stroke-width": 2.2, "stroke-dasharray": "7 5" });
    G.txt(s1GPar, [430, 105], "折后不重合", { "font-size": 13, fill: "#a33b24", "font-weight": 600 });

    var s1Pick = $("figPick").querySelectorAll("button[data-fig]");
    function s1Show(key) {
      for (var k in groups) if (groups.hasOwnProperty(k)) groups[k].setAttribute("opacity", k === key ? "1" : "0");
      var it = info[key];
      $("figReadout").innerHTML = "<b>" + it[0] + "：</b>对称轴 <span class=\"axis-count\">" + it[1] + "</span> 条。" + it[2];
    }
    for (var s1b = 0; s1b < s1Pick.length; s1b++) {
      s1Pick[s1b].addEventListener("click", function () {
        for (var j = 0; j < s1Pick.length; j++) s1Pick[j].classList.remove("is-on");
        this.classList.add("is-on");
        s1Show(this.getAttribute("data-fig"));
      });
    }
    s1Show("seg");
  }

  /* ================= 02 两个图形成轴对称 ================= */
  var s2Svg = $("axialStage");
  if (s2Svg) {
    var AX = 340;
    var s2Src = { A: [140, 110], B: [100, 300], C: [280, 270] };
    var s2Home = { A: [140, 110], B: [100, 300], C: [280, 270] };
    var s2Link = true;

    G.line(s2Svg, [AX, 34], [AX, 372], { stroke: "#2f6f8f", "stroke-width": 2.2, "stroke-dasharray": "8 6" });
    G.txt(s2Svg, [AX + 12, 48], "l", { "font-size": 16, "font-weight": 600, fill: "#2f6f8f" });

    var s2SrcPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.4 }, s2Svg);
    var s2ImgPoly = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.4, "stroke-dasharray": "7 4" }, s2Svg);
    var s2LinkA = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.5, "stroke-dasharray": "5 4" });
    var s2LinkB = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.5, "stroke-dasharray": "5 4" });
    var s2LinkC = G.line(s2Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.5, "stroke-dasharray": "5 4" });
    var s2MidA = G.circle(s2Svg, [0, 0], 4, { fill: "#b9863c" });
    var s2MidB = G.circle(s2Svg, [0, 0], 4, { fill: "#b9863c" });
    var s2MidC = G.circle(s2Svg, [0, 0], 4, { fill: "#b9863c" });
    var s2LabA = G.txt(s2Svg, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var s2LabB = G.txt(s2Svg, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var s2LabC = G.txt(s2Svg, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var s2LabA2 = G.txt(s2Svg, [0, 0], "A′", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    var s2LabB2 = G.txt(s2Svg, [0, 0], "B′", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    var s2LabC2 = G.txt(s2Svg, [0, 0], "C′", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" });
    var s2HitA = G.circle(s2Svg, s2Src.A, 12, { fill: "transparent" });
    var s2HitB = G.circle(s2Svg, s2Src.B, 12, { fill: "transparent" });
    var s2HitC = G.circle(s2Svg, s2Src.C, 12, { fill: "transparent" });

    function s2Mirror(P) { return [2 * AX - P[0], P[1]]; }
    function s2Draw() {
      var A = s2Src.A, B = s2Src.B, C = s2Src.C;
      var A2 = s2Mirror(A), B2 = s2Mirror(B), C2 = s2Mirror(C);
      s2SrcPoly.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      s2ImgPoly.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
      setLine(s2LinkA, A, A2); setLine(s2LinkB, B, B2); setLine(s2LinkC, C, C2);
      var mk = s2Link ? "1" : "0";
      s2LinkA.setAttribute("opacity", mk); s2LinkB.setAttribute("opacity", mk); s2LinkC.setAttribute("opacity", mk);
      s2MidA.setAttribute("opacity", mk); s2MidB.setAttribute("opacity", mk); s2MidC.setAttribute("opacity", mk);
      s2MidA.setAttribute("cx", AX); s2MidA.setAttribute("cy", A[1]);
      s2MidB.setAttribute("cx", AX); s2MidB.setAttribute("cy", B[1]);
      s2MidC.setAttribute("cx", AX); s2MidC.setAttribute("cy", C[1]);
      setT(s2LabA, [A[0] - 18, A[1] - 8], "A"); setT(s2LabB, [B[0] - 18, B[1] + 6], "B"); setT(s2LabC, [C[0] - 18, C[1] + 6], "C");
      setT(s2LabA2, [A2[0] + 18, A2[1] - 8], "A′"); setT(s2LabB2, [B2[0] + 18, B2[1] + 6], "B′"); setT(s2LabC2, [C2[0] + 18, C2[1] + 6], "C′");
      s2HitA.setAttribute("cx", A[0]); s2HitA.setAttribute("cy", A[1]);
      s2HitB.setAttribute("cx", B[0]); s2HitB.setAttribute("cy", B[1]);
      s2HitC.setAttribute("cx", C[0]); s2HitC.setAttribute("cy", C[1]);
      $("axialReadout").innerHTML = "<b>读数：</b>AA′＝" + C6.fmt(2 * (AX - A[0])) + "，BB′＝" + C6.fmt(2 * (AX - B[0])) +
        "，CC′＝" + C6.fmt(2 * (AX - C[0])) + "；三个中点都在 l 上，且 AA′、BB′、CC′ 都垂直于 l。<b>结论：</b>l 垂直平分每一组对称点的连线。";
    }
    function s2Clamp(p) { return [C6.clamp(p.x, 60, 305), C6.clamp(p.y, 60, 340)]; }
    G.drag(s2Svg, s2HitA, function (p) { s2Src.A = s2Clamp(p); s2Draw(); });
    G.drag(s2Svg, s2HitB, function (p) { s2Src.B = s2Clamp(p); s2Draw(); });
    G.drag(s2Svg, s2HitC, function (p) { s2Src.C = s2Clamp(p); s2Draw(); });
    var s2Toggle = document.querySelector("button[data-mode='link']");
    if (s2Toggle) s2Toggle.addEventListener("click", function () { s2Link = !s2Link; s2Draw(); });
    var s2Reset = $("axReset");
    if (s2Reset) s2Reset.addEventListener("click", function () {
      s2Src.A = s2Home.A.slice(); s2Src.B = s2Home.B.slice(); s2Src.C = s2Home.C.slice(); s2Draw();
    });
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("轴对称图形 ≠ 成轴对称", "前者是<b>一个图形</b>自身的性质，后者是<b>两个图形</b>之间的位置关系。说「这两个三角形是轴对称图形」是错的。"),
    ("对称轴不是线段", "对称轴是一条<b>直线</b>，画的时候要贯穿整个图形；只在图形内部画一小段是常见扣分点。"),
    ("平行四边形不是轴对称图形", "一般平行四边形沿任何直线折叠都不能重合；它是中心对称图形，不要和轴对称混在一起。"),
    ("只会说「一样」", "要写成「对称轴垂直平分对称点连线」，再由它推出对应线段相等、对应角相等，才有推理依据。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
