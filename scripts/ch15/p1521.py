# -*- coding: utf-8 -*-
"""15.2.1 画轴对称的图形（2 屏：斜对称轴 / 四步作图）"""

from geo import GEO_CSS, GEO_JS
from _base import quiz_block, mis_block

TITLE = "画轴对称的图形"
SUBTITLE = "找关键点 → 过关键点作对称轴的垂线 → 截取等距得对称点 → 依次连线。对称轴斜着也一样。"

GOAL = "本节把画图拆成四步，并用一条可旋转的对称轴说明：不管轴是竖的、横的还是斜的，作法都是「作垂线、截等距」。对应课本 p72–74。"

EXTRA_CSS = GEO_CSS + r"""
  .step-list { margin: 10px 0 0; padding-left: 20px; font-size: 14px; color: var(--ink2); }
  .step-list li { margin-top: 6px; }
  .step-list b { color: var(--brand-deep); }
"""

_QUIZ = [
    {
        "stem": "画一个图形关于直线 l 的对称图形，第一步是（　）",
        "opts": [
            ("直接凭感觉连线", False),
            ("找图形的关键点", True),
            ("先画对称轴", False),
            ("先量面积", False),
        ],
        "fb": "先找关键点（通常是顶点），再逐点作对称点，最后依次连线。直接连线一定画不准。",
    },
    {
        "stem": "作点 A 关于直线 l 的对称点 A′，关键是（　）",
        "opts": [
            ("过 A 作 l 的垂线，垂足为 O，在垂线上截取 OA′＝OA", True),
            ("量出 A 到 l 的距离，随便画在另一侧", False),
            ("连接 A 与 l 上任意一点并延长", False),
            ("把 A 沿 l 方向平移", False),
        ],
        "fb": "对称点的本质是「l 垂直平分 AA′」：先作垂线定方向，再截取等距定位置。",
    },
    {
        "stem": "点 A 到对称轴 l 的距离是 3 cm，则 A 与它的对称点 A′ 之间的距离是（　）",
        "opts": [
            ("3 cm", False),
            ("6 cm", True),
            ("1.5 cm", False),
            ("无法确定", False),
        ],
        "fb": "l 垂直平分 AA′，所以 AA′＝2×3＝6 cm。到轴的距离相等，但两点间距是它的两倍。",
    },
    {
        "stem": "画完对称图形后，检查是否正确最可靠的方法是（　）",
        "opts": [
            ("看着差不多就行", False),
            ("检查每组对应点到轴的距离相等，且连线垂直于轴", True),
            ("检查面积相等", False),
            ("检查颜色一致", False),
        ],
        "fb": "按定义检查：对应点连线被对称轴垂直平分。面积相等不能保证成轴对称。",
    },
    {
        "stem": "关于斜着的直线 l 作对称图形，下列说法正确的是（　）",
        "opts": [
            ("只能用竖轴和横轴的方法", False),
            ("仍然作垂线、截等距，方法不变", True),
            ("斜轴不能作对称图形", False),
            ("要先把图形旋转正", False),
        ],
        "fb": "对称轴的方向不影响作法，垂直、等距两个条件对任意直线都成立。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>斜对称轴下的对称三角形</h2></div>
    <p class="sec-sub">拖动角度滑杆，对称轴绕中心旋转。左边三角形不动，右边始终是它的对称图形。读三组「到轴距离」。</p>
    <div class="card">
      <div class="slider-row">
        <label for="axisAngle">对称轴倾斜角</label>
        <input id="axisAngle" type="range" min="0" max="180" step="1" value="90">
        <span class="slider-val" id="axisAngleVal">90°</span>
      </div>
      <div class="stage"><svg id="slantStage" viewBox="0 0 680 400" role="img" aria-label="斜对称轴下的对称三角形"></svg></div>
      <div class="readout" id="slantReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-theta="90">竖直轴</button>
        <button class="btn" type="button" data-theta="0">水平轴</button>
        <button class="btn" type="button" data-theta="45">斜轴 45°</button>
      </div>
      <p class="note"><b>课本 p72：</b>画轴对称图形，先找关键点，再作关键点关于对称轴的对称点，最后依次连接。对称轴是斜的，也照样「作垂线、截等距」。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>画图四步：一步一步看清楚</h2></div>
    <p class="sec-sub">点步骤按钮，每一步只显示这一阶段该有的图元。看完再自己动手画一遍。</p>
    <div class="card">
      <div class="chiprow" id="drawSteps">
        <button class="chip is-on" type="button" data-step="1">① 找关键点</button>
        <button class="chip" type="button" data-step="2">② 作垂线</button>
        <button class="chip" type="button" data-step="3">③ 截取等距</button>
        <button class="chip" type="button" data-step="4">④ 依次连线</button>
      </div>
      <div class="stage"><svg id="drawStage" viewBox="0 0 680 400" role="img" aria-label="画轴对称图形的四个步骤"></svg></div>
      <div class="readout" id="drawReadout"></div>
      <p class="note"><b>易错对照：</b>只画一个点就连线、垂线不标直角、两侧距离截得不一样长、连线顺序乱——这四种错误在作业里最常见。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      四句话：<b>找关键点</b>；<b>作垂线</b>；<b>截等距</b>；<b>依次连线</b>。检查时只看两条：<b>连线垂直于轴</b>、<b>到轴距离相等</b>。
      <p class="transfer"><b>最容易丢分：</b>只画部分关键点；垂线不标直角；截取距离不等；连线顺序错乱导致图形自交。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 23 题的轴对称运动、2024 年第 22 题矩形翻折，都需要先确定关键点的对应点；2025 年第 7 题折叠后判断结论，考的也是对应点、对应边。<br>
        <b>教材复习题原型：</b>在方格纸中画已知图形关于某条直线的对称图形；补全轴对称图形。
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
  <h2>教师模式 · 15.2.1 画轴对称的图形</h2>
  <p>2024 人教版八上第十五章 15.2（p72–74），教材约 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>会按「找关键点—作垂线—截等距—依次连线」画轴对称图形；能在斜对称轴下正确作图；会用「垂直 + 等距」检查自己的图。</p>

  <h3>3 分钟开场</h3>
  <p>在方格纸上画一个三角形和一条斜线，问：不把纸折起来，怎么画出它的对称图形？让学生先说思路，再归纳成四步。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>找关键点：一般是多边形的顶点。</li>
    <li>作垂线：过每个关键点作对称轴的垂线，标直角。</li>
    <li>截等距：在垂线上截取与原来等长的距离，得到对称点。</li>
    <li>依次连线：按原图顺序连接对称点。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>只画一两个关键点，图形缺角。</li>
    <li>垂线不标直角，过程不严谨。</li>
    <li>两侧截取长度不等，图形变形。</li>
    <li>斜轴时仍按竖轴的方法量水平距离。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在网格或坐标系中要求补全轴对称图形，也会在折叠题里隐含「作对应点」。教学时强调先定对应点，再连线。</p>

  <h3>课后 1 题</h3>
  <p>在方格纸中，A(1,1)、B(4,1)、C(2,3)，画出 △ABC 关于直线 x＝3 的对称图形，并写出对应顶点坐标。答：A′(5,1)、B′(2,1)、C′(4,3)。</p>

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

  /* ================= 01 斜对称轴 ================= */
  var s1Svg = $("slantStage");
  if (s1Svg) {
    var s1O = [340, 200];
    var s1Tri = [[235, 130], [195, 265], [305, 270]];
    var s1Names = ["A", "B", "C"];
    var s1ImgNames = ["A′", "B′", "C′"];
    var s1Ang = 90;

    var s1Axis = G.line(s1Svg, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 2.2, "stroke-dasharray": "8 6" });
    var s1AxisLab = G.txt(s1Svg, [0, 0], "l", { "font-size": 16, "font-weight": 600, fill: "#2f6f8f" });
    var s1SrcPoly = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.4 }, s1Svg);
    var s1ImgPoly = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.4, "stroke-dasharray": "7 4" }, s1Svg);
    var s1Conn = [];
    var s1Feet = [];
    var s1Dots = [];
    var s1Labs = [];
    var s1ImgLabs = [];
    var s1Dists = [];
    for (var s1i = 0; s1i < 3; s1i++) {
      s1Conn.push(G.line(s1Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.5, "stroke-dasharray": "5 4" }));
      s1Feet.push(G.circle(s1Svg, [0, 0], 3.5, { fill: "#b9863c" }));
      s1Dots.push(G.circle(s1Svg, [0, 0], 5, { fill: "#a3541f" }));
      s1Labs.push(G.txt(s1Svg, [0, 0], s1Names[s1i], { "font-size": 15, "font-weight": 600 }));
      s1ImgLabs.push(G.txt(s1Svg, [0, 0], s1ImgNames[s1i], { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" }));
      s1Dists.push(G.txt(s1Svg, [0, 0], "", { "font-size": 11.5, fill: "#8a5a1f" }));
    }

    var s1Offs = [[-16, -10], [-20, 16], [16, 16]];
    function s1Draw() {
      var rad = s1Ang * Math.PI / 180;
      var dir = [Math.cos(rad), -Math.sin(rad)];
      var end = G.ray(s1O, dir, 520);
      var end2 = G.ray(s1O, [-dir[0], -dir[1]], 520);
      setLine(s1Axis, end2, end);
      setT(s1AxisLab, [end[0] - 8, end[1] - 8], "l");
      var pts = [];
      var imgs = [];
      for (var i = 0; i < 3; i++) {
        var P = s1Tri[i];
        var img = G.reflect(P, s1O, end);
        var f = G.foot(P, s1O, end).p;
        pts.push(P); imgs.push(img);
        setLine(s1Conn[i], P, img);
        s1Feet[i].setAttribute("cx", f[0]); s1Feet[i].setAttribute("cy", f[1]);
        s1Dots[i].setAttribute("cx", P[0]); s1Dots[i].setAttribute("cy", P[1]);
        setT(s1Labs[i], [P[0] + s1Offs[i][0], P[1] + s1Offs[i][1]], s1Names[i]);
        setT(s1ImgLabs[i], [img[0] - s1Offs[i][0], img[1] + s1Offs[i][1]], s1ImgNames[i]);
        var d = G.dist(P, f);
        var lp = G.lerp(P, img, 0.3);
        setT(s1Dists[i], [lp[0], lp[1] - 6], fmt(d));
      }
      s1SrcPoly.setAttribute("points", pts[0].join(",") + " " + pts[1].join(",") + " " + pts[2].join(","));
      s1ImgPoly.setAttribute("points", imgs[0].join(",") + " " + imgs[1].join(",") + " " + imgs[2].join(","));
      $("axisAngleVal").textContent = s1Ang + "°";
      $("slantReadout").innerHTML = "<b>三组距离：</b>A→轴 " + fmt(G.lineDist(pts[0], s1O, end)) + "，A′→轴 " + fmt(G.lineDist(imgs[0], s1O, end)) +
        "；B→轴 " + fmt(G.lineDist(pts[1], s1O, end)) + "，B′→轴 " + fmt(G.lineDist(imgs[1], s1O, end)) +
        "；C→轴 " + fmt(G.lineDist(pts[2], s1O, end)) + "，C′→轴 " + fmt(G.lineDist(imgs[2], s1O, end)) +
        "。<b>结论：</b>每组对应点到轴距离相等，且连线垂直于轴。";
    }
    var s1Range = $("axisAngle");
    s1Range.addEventListener("input", function () { s1Ang = +this.value; s1Draw(); });
    var s1Btns = document.querySelectorAll("button[data-theta]");
    for (var s1b = 0; s1b < s1Btns.length; s1b++) {
      s1Btns[s1b].addEventListener("click", function () {
        s1Ang = +this.getAttribute("data-theta");
        s1Range.value = s1Ang;
        s1Draw();
      });
    }
    s1Draw();
  }

  /* ================= 02 四步作图 ================= */
  var s2Svg = $("drawStage");
  if (s2Svg) {
    var s2AX = 340;
    var s2Tri = [[210, 120], [170, 300], [290, 280]];
    var s2Names = ["A", "B", "C"];
    var s2Step = 1;
    var s2SrcPoly = C6.svg("polygon", { points: "210,120 170,300 290,280", fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2.4 }, s2Svg);
    var s2Axis = G.line(s2Svg, [s2AX, 34], [s2AX, 372], { stroke: "#2f6f8f", "stroke-width": 2, "stroke-dasharray": "8 6" });
    var s2AxisLab = G.txt(s2Svg, [s2AX + 12, 48], "l", { "font-size": 16, "font-weight": 600, fill: "#2f6f8f" });
    var s2ImgPoly = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2.4, "stroke-dasharray": "7 4" }, s2Svg);
    var s2Perp = []; var s2Right = []; var s2SDots = []; var s2IDots = [];
    var s2SLabs = []; var s2ILabs = []; var s2Eq = [];
    for (var s2i = 0; s2i < 3; s2i++) {
      s2Perp.push(G.line(s2Svg, [0, 0], [0, 0], { stroke: "#b9863c", "stroke-width": 1.5, "stroke-dasharray": "5 4" }));
      s2Right.push(C6.svg("path", { d: "", fill: "none", stroke: "#83401a", "stroke-width": 1.4 }, s2Svg));
      s2SDots.push(G.circle(s2Svg, [0, 0], 5, { fill: "#a3541f" }));
      s2IDots.push(G.circle(s2Svg, [0, 0], 5, { fill: "#2f6f8f" }));
      s2SLabs.push(G.txt(s2Svg, [0, 0], s2Names[s2i], { "font-size": 15, "font-weight": 600 }));
      s2ILabs.push(G.txt(s2Svg, [0, 0], s2Names[s2i] + "′", { "font-size": 15, "font-weight": 600, fill: "#2f6f8f" }));
      s2Eq.push(G.txt(s2Svg, [0, 0], "", { "font-size": 13, fill: "#8a5a1f" }));
    }
    function s2Draw() {
      var imgs = [];
      for (var i = 0; i < 3; i++) {
        var P = s2Tri[i], img = [2 * s2AX - P[0], P[1]];
        imgs.push(img);
        setLine(s2Perp[i], P, img);
        s2SDots[i].setAttribute("cx", P[0]); s2SDots[i].setAttribute("cy", P[1]);
        s2IDots[i].setAttribute("cx", img[0]); s2IDots[i].setAttribute("cy", img[1]);
        setT(s2SLabs[i], [P[0] - 16, P[1] - 8], s2Names[i]);
        setT(s2ILabs[i], [img[0] + 16, img[1] - 8], s2Names[i] + "′");
        var mid = [s2AX, P[1]];
        s2Right[i].setAttribute("d", G.rightMark(mid, [-1, 0], [0, -1], 9));
        setT(s2Eq[i], [s2AX - 32, P[1] + 4], "=");
        var showPerp = s2Step >= 2 ? 1 : 0;
        s2Perp[i].setAttribute("opacity", showPerp);
        s2Right[i].setAttribute("opacity", showPerp);
        var showImg = s2Step >= 3 ? 1 : 0;
        s2IDots[i].setAttribute("opacity", showImg);
        s2ILabs[i].setAttribute("opacity", showImg);
        s2Eq[i].setAttribute("opacity", showImg);
      }
      s2ImgPoly.setAttribute("opacity", s2Step >= 4 ? 1 : 0);
      s2ImgPoly.setAttribute("points", imgs[0].join(",") + " " + imgs[1].join(",") + " " + imgs[2].join(","));
      var tips = [
        "① 找关键点：把三角形的三个顶点 A、B、C 标出来，它们就是要作对称点的点。",
        "② 作垂线：过 A、B、C 分别作对称轴 l 的垂线，垂足处标直角。",
        "③ 截取等距：在每条垂线上截取与原来等长的距离，得到 A′、B′、C′，轴上两侧的「＝」表示等距。",
        "④ 依次连线：按 A′→B′→C′→A′ 的顺序连接，得到完整的对称三角形。"
      ];
      $("drawReadout").innerHTML = "<b>" + tips[s2Step - 1] + "</b>";
    }
    var s2Chips = $("drawSteps").querySelectorAll("button[data-step]");
    for (var s2c = 0; s2c < s2Chips.length; s2c++) {
      s2Chips[s2c].addEventListener("click", function () {
        for (var j = 0; j < s2Chips.length; j++) s2Chips[j].classList.remove("is-on");
        this.classList.add("is-on");
        s2Step = +this.getAttribute("data-step");
        s2Draw();
      });
    }
    s2Draw();
  }
})();
"""

MIS = mis_block([
    ("只画部分关键点", "三角形有三个顶点就要作三个对称点，漏一个图形就缺角。"),
    ("垂线不标直角", "作垂线要在垂足处标直角符号，否则「垂直于对称轴」这一依据没有体现。"),
    ("两侧截取不等", "对称点到轴的距离必须等于原点到轴的距离，差一点图形就变形。"),
    ("连线顺序错乱", "按原图顶点的顺序依次连接对称点，顺序错了会画出自交的图形。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
