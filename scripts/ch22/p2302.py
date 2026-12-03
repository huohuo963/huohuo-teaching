# -*- coding: utf-8 -*-
"""23.2.1 一次函数的图象和性质：k 决定增减，b 决定与 y 轴交点，待定系数法。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "一次函数的图象和性质"
SUBTITLE = "y＝kx＋b 的图象是一条直线；k 决定上升还是下降，b 决定与 y 轴的交点，平移与待定系数法都从这里来。"

GOAL = "先拖 k 看直线的倾斜方向与增减性，再拖 b 看直线上下平移，最后用两个点走一遍待定系数法。对应课本 p124–133。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "一次函数 y＝−2x＋3 的图象经过（　）",
        "opts": [("第一、二、四象限", True), ("第一、二、三象限", False), ("第二、三、四象限", False), ("第一、三、四象限", False)],
        "fb": "k＝−2＜0，图象从左上到右下；b＝3＞0，与 y 轴正半轴相交，所以经过第一、二、四象限。",
    },
    {
        "stem": "一次函数 y＝3x−1 中，y 随 x 的增大而（　）",
        "opts": [("增大", True), ("减小", False), ("不变", False), ("先增后减", False)],
        "fb": "k＝3＞0，y 随 x 的增大而增大。",
    },
    {
        "stem": "直线 y＝2x＋3 与 y 轴的交点坐标是（　）",
        "opts": [("(0,3)", True), ("(3,0)", False), ("(0,−3)", False), ("(−3,0)", False)],
        "fb": "令 x＝0，得 y＝3，所以与 y 轴交于 (0,3)。",
    },
    {
        "stem": "将直线 y＝2x 向上平移 4 个单位，得到的直线是（　）",
        "opts": [("y＝2x＋4", True), ("y＝2x−4", False), ("y＝2(x＋4)", False), ("y＝2(x−4)", False)],
        "fb": "向上平移只改变 b，纵坐标整体加 4，所以 y＝2x＋4。",
    },
    {
        "stem": "一次函数的图象经过点 (1,3)、(2,5)，则它的解析式为（　）",
        "opts": [("y＝2x＋1", True), ("y＝2x−1", False), ("y＝x＋2", False), ("y＝3x", False)],
        "fb": "设 y＝kx＋b，代入得 k＋b＝3，2k＋b＝5；相减得 k＝2，再得 b＝1，所以 y＝2x＋1。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>k 的作用：上升还是下降</h2></div>
    <p class="sec-sub">b 固定为 2，拖滑杆改变 k；观察直线从左下到右上，还是从左上到右下。</p>
    <div class="card">
      <div class="plane-stage"><svg id="kStage" viewBox="0 0 480 350" role="img" aria-label="k 对一次函数图象的影响"></svg></div>
      <div class="slider-row">
        <label for="kRange">k 的值（b 固定为 2）</label>
        <input type="range" id="kRange" min="-3" max="3" step="1" value="2">
        <span class="slider-val" id="kVal">2</span>
      </div>
      <div class="readout" id="kReadout"></div>
      <p class="domain-note"><b>规律：</b>k＞0 时 y 随 x 增大而增大；k＜0 时 y 随 x 增大而减小；|k| 越大，直线越陡。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>b 的作用：上下平移</h2></div>
    <p class="sec-sub">k 固定为 1，虚线是 y＝x；拖 b，看直线与 y 轴的交点怎样移动。</p>
    <div class="card">
      <div class="plane-stage"><svg id="bStage" viewBox="0 0 480 370" role="img" aria-label="b 对一次函数图象的影响"></svg></div>
      <div class="slider-row">
        <label for="bRange">b 的值（k 固定为 1）</label>
        <input type="range" id="bRange" min="-4" max="4" step="1" value="3">
        <span class="slider-val" id="bVal">3</span>
      </div>
      <div class="readout" id="bReadout"></div>
      <p class="domain-note"><b>规律：</b>直线与 y 轴交于 (0,b)；b＞0 向上平移，b＜0 向下平移，b＝0 时过原点。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>待定系数法：两个点定一条直线</h2></div>
    <p class="sec-sub">已知图象经过 (1,3)、(2,5)，跟着五步求出解析式。</p>
    <div class="card">
      <div class="plane-stage"><svg id="fitStage" viewBox="0 0 480 320" role="img" aria-label="待定系数法求一次函数解析式"></svg></div>
      <div id="fitChain"></div>
      <p class="domain-note"><b>关键：</b>求两个未知数 k、b，需要两个点的坐标；代入后解方程组。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一次函数的图象是一条直线：<b>k 管方向，b 管位置</b>。k＞0 上升、k＜0 下降；b 是与 y 轴交点的纵坐标。待定系数法设 y＝kx＋b，代两个点解出 k、b。
      <p class="transfer"><b>最容易丢分：</b>把 b 当成与 x 轴的交点；平移方向搞反；待定系数只代一个点；k 的绝对值与 y 的大小混为一谈。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查增减性、与坐标轴交点和平移；解答题常用两个点求解析式，再回到实际情境求值。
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
  <h2>教师模式 · 23.2.1 一次函数的图象和性质</h2>
  <p>2024 人教版八下第二十三章 23.2（p124–133）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会画一次函数的图象，知道它是一条直线；掌握 k 的正负与增减性、|k| 与倾斜程度的关系；知道 b 是与 y 轴交点的纵坐标；会用待定系数法由两个点求解析式。</p>

  <h3>3 分钟开场</h3>
  <p>先在黑板上画 y＝2x 与 y＝2x＋2，问「两条直线什么关系」。再用屏幕拖 b，让直线上下平移，学生自然说出「平行、向上移」。接着拖 k 由正变负，问「什么时候下降」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>图象：y＝kx＋b 是一条直线，画两个点即可。</li>
    <li>k：k＞0 上升，y 随 x 增大而增大；k＜0 下降。</li>
    <li>b：与 y 轴交于 (0,b)；上下平移只改 b。</li>
    <li>待定系数法：设 y＝kx＋b → 代两点 → 解方程组 → 写解析式。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 b 说成与 x 轴的交点。屏幕上把 (0,b) 直接标在 y 轴上，再追问「与 x 轴的交点怎么求」，引导令 y＝0。平移方向也容易反，用虚线 y＝x 作参照最直观。</p>

  <h3>易错点</h3>
  <ol>
    <li>把 k 的大小与 y 的大小混为一谈。</li>
    <li>把 b 当成与 x 轴交点的横坐标。</li>
    <li>平移方向搞反。</li>
    <li>待定系数法只代一个点。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中考查 k、b 的符号与图象位置，在解答题中用两个点求解析式。要求学生先画草图判断 k、b 的符号，再计算验证。</p>

  <h3>课后 1 题</h3>
  <p>已知一次函数经过 (0,−2)、(3,4)，求解析式。答：b＝−2，3k−2＝4，k＝2，所以 y＝2x−2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("kStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 240, y0: 230, ux: 50, uy: 22,
    xmin: -3, xmax: 3, ymin: -5, ymax: 9,
    labelStepX: 1, labelStepY: 2
  });
  var line = F.seg(svg, [0, 0], [0, 0]);
  var dot0 = F.dot(svg, [plane.px(0), plane.py(2)]);
  var dotL = F.dot(svg, [0, 0], "dot--soft");
  var dotR = F.dot(svg, [0, 0], "dot--soft");
  F.text(svg, [plane.px(0) + 16, plane.py(2) - 10], "(0,2)", "plane-label--sm");

  function kDraw(k) {
    var y1 = 2 - 2 * k, y2 = 2 + 2 * k;
    line.setAttribute("x1", plane.px(-2));
    line.setAttribute("y1", plane.py(y1));
    line.setAttribute("x2", plane.px(2));
    line.setAttribute("y2", plane.py(y2));
    dotL.setAttribute("cx", plane.px(-1));
    dotL.setAttribute("cy", plane.py(2 - k));
    dotR.setAttribute("cx", plane.px(1));
    dotR.setAttribute("cy", plane.py(2 + k));
    dot0.setAttribute("cx", plane.px(0));
    dot0.setAttribute("cy", plane.py(2));
    $("kVal").textContent = F.num(k);
    if (k > 0) {
      $("kReadout").innerHTML = "<b>k＝" + k + "＞0：直线从左下到右上，y 随 x 的增大而增大。</b><small>b 固定为 2，直线与 y 轴交于 (0,2)。</small>";
    } else if (k < 0) {
      $("kReadout").innerHTML = "<b>k＝" + F.num(k) + "＜0：直线从左上到右下，y 随 x 的增大而减小。</b><small>b 固定为 2，直线与 y 轴仍交于 (0,2)。</small>";
    } else {
      $("kReadout").innerHTML = "<b>k＝0：直线水平，y 恒等于 2，不是一次函数。</b><small>一次函数要求 k≠0。</small>";
    }
  }

  F.range("kRange", kDraw);
  kDraw(2);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("bStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 240, y0: 200, ux: 55, uy: 19,
    xmin: -3, xmax: 3, ymin: -8, ymax: 8,
    labelStepX: 1, labelStepY: 2
  });
  F.seg(svg, [plane.px(-3), plane.py(-3)], [plane.px(3), plane.py(3)], "curve--dash");
  F.text(svg, [plane.px(3) - 18, plane.py(3) - 10], "y＝x", "plane-label--sm");
  var line = F.seg(svg, [0, 0], [0, 0]);
  var dotY = F.dot(svg, [plane.px(0), plane.py(3)]);
  var labY = F.text(svg, [plane.px(0) + 26, plane.py(3) - 10], "(0,3)", "plane-label--sm");

  function bDraw(b) {
    line.setAttribute("x1", plane.px(-3));
    line.setAttribute("y1", plane.py(-3 + b));
    line.setAttribute("x2", plane.px(3));
    line.setAttribute("y2", plane.py(3 + b));
    dotY.setAttribute("cx", plane.px(0));
    dotY.setAttribute("cy", plane.py(b));
    labY.setAttribute("x", plane.px(0) + 26);
    labY.setAttribute("y", plane.py(b) - 10);
    labY.textContent = "(0," + F.num(b) + ")";
    $("bVal").textContent = F.num(b);
    if (b > 0) {
      $("bReadout").innerHTML = "<b>b＝" + b + "：直线与 y 轴交于 (0," + b + ")。</b><small>把 y＝x 向上平移 " + b + " 个单位，就得到 y＝x＋" + b + "。</small>";
    } else if (b < 0) {
      $("bReadout").innerHTML = "<b>b＝" + F.num(b) + "：直线与 y 轴交于 (0," + F.num(b) + ")。</b><small>把 y＝x 向下平移 " + Math.abs(b) + " 个单位。</small>";
    } else {
      $("bReadout").innerHTML = "<b>b＝0：y＝x 是正比例函数，图象过原点。</b><small>没有上下平移。</small>";
    }
  }

  F.range("bRange", bDraw);
  bDraw(3);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("fitStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 90, y0: 280, ux: 80, uy: 28,
    xmin: -1, xmax: 4, ymin: -1, ymax: 8,
    labelStepX: 1, labelStepY: 1
  });
  F.dot(svg, [plane.px(1), plane.py(3)]);
  F.dot(svg, [plane.px(2), plane.py(5)]);
  F.text(svg, [plane.px(1) - 26, plane.py(3) + 22], "(1,3)", "plane-label--sm");
  F.text(svg, [plane.px(2) + 30, plane.py(5) - 10], "(2,5)", "plane-label--sm");

  var fitLine = F.seg(svg, [plane.px(-1), plane.py(-1)], [plane.px(3), plane.py(7)]);
  fitLine.setAttribute("id", "fitLine");
  fitLine.style.opacity = "0";
  fitLine.classList.add("fade");
  var fitLab = F.text(svg, [plane.px(3) - 40, plane.py(7) - 12], "y＝2x＋1", "plane-label");
  fitLab.style.opacity = "0";
  fitLab.classList.add("fade");

  G.chain({
    root: $("fitChain"),
    steps: [
      { expr: "设 y＝kx＋b（k≠0）。", basis: "一次函数的一般形式。" },
      { expr: "代入 (1,3)：k＋b＝3；代入 (2,5)：2k＋b＝5。", basis: "图象上的点满足解析式。" },
      { expr: "两式相减：k＝2。", basis: "消去 b。" },
      { expr: "代回：2＋b＝3，得 b＝1。", basis: "代入求另一个未知数。" },
      { expr: "所以解析式为 y＝2x＋1。", basis: "写出结果并检验两个点。" }
    ],
    onStep: function (i) {
      fitLine.style.opacity = i >= 3 ? "1" : "0";
      fitLab.style.opacity = i >= 4 ? "1" : "0";
    }
  });
})();
"""

MIS = mis_block([
    ("k 越大 y 越大", "k 的正负决定增减，|k| 决定直线的倾斜程度；不能把 k 的大小直接当成 y 的大小。"),
    ("把 b 当成与 x 轴的交点", "b 是直线与 <b>y 轴</b>交点的纵坐标；与 x 轴的交点要令 y＝0 再求。"),
    ("平移方向搞反", "向上平移 m 个单位是 y＝kx＋b＋m；向下平移是 b−m，不是把 x 加 m。"),
    ("待定系数法只代一个点", "求 k、b 两个未知数，需要<b>两个点</b>的坐标，列两个方程。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
