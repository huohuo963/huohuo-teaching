# -*- coding: utf-8 -*-
"""23.4 实际问题与一次函数：分段计费与方案选择。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "实际问题与一次函数"
SUBTITLE = "先根据实际情境写函数关系式，再用图象和解析式求值、比较方案。"

GOAL = "用出租车分段计费和一个两卡比较的情境，练「读题—写式—画图—求值—比较」五步。对应课本 p138–149。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "出租车起步价 8 元（含 3 km），超过 3 km 的部分每 km 2 元。行驶 5 km 的车费是（　）",
        "opts": [("12 元", True), ("10 元", False), ("18 元", False), ("8 元", False)],
        "fb": "前 3 km 收 8 元；超过的 2 km 收 2×2＝4 元；共 8＋4＝12 元。",
    },
    {
        "stem": "上题中，当 x＞3 时，车费 y 与里程 x 的关系式是（　）",
        "opts": [("y＝2x＋2", True), ("y＝2x", False), ("y＝2x＋8", False), ("y＝8x", False)],
        "fb": "y＝8＋2(x−3)＝2x＋2。",
    },
    {
        "stem": "A 卡月租 20 元、每分钟 1 元；B 卡无月租、每分钟 3 元。当 x＝10 时（　）",
        "opts": [("两种卡费用相同", True), ("A 卡更便宜", False), ("B 卡更便宜", False), ("无法比较", False)],
        "fb": "A 卡 10＋20＝30 元，B 卡 3×10＝30 元，费用相同。",
    },
    {
        "stem": "上题中，当 x＜10 时（　）",
        "opts": [("B 卡更便宜", True), ("A 卡更便宜", False), ("两种卡一样", False), ("无法比较", False)],
        "fb": "x＜10 时，3x＜x＋20，所以 B 卡更便宜。",
    },
    {
        "stem": "某水池已有水 10 m³，每小时注水 2 m³。注水 t h 后的水量 V＝（　）",
        "opts": [("V＝10＋2t", True), ("V＝2t", False), ("V＝10t＋2", False), ("V＝10−2t", False)],
        "fb": "原有 10 m³，每小时增加 2 m³，所以 V＝10＋2t。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>分段计费：前 3 km 是一个价</h2></div>
    <p class="sec-sub">拖滑杆改变里程 x，读出车费；注意图象前 3 km 是水平的。</p>
    <div class="card">
      <div class="expr-line" id="fareExpr"><b>y＝8（0≤x≤3）；y＝2x＋2（x＞3）</b></div>
      <div class="plane-stage"><svg id="fareStage" viewBox="0 0 480 330" role="img" aria-label="出租车分段计费图象"></svg></div>
      <div class="slider-row">
        <label for="fareRange">行驶里程 x（km）</label>
        <input type="range" id="fareRange" min="0" max="8" step="1" value="2">
        <span class="slider-val" id="fareVal">2</span>
      </div>
      <div class="readout" id="fareReadout"></div>
      <p class="domain-note"><b>分段：</b>0 到 3 km 是起步价，图象水平；超过 3 km 后每 km 加 2 元，图象上升。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>方案选择：先求交点，再分区间</h2></div>
    <p class="sec-sub">A 卡 y＝x＋20，B 卡 y＝3x；拖滑杆比较两种卡的费用。</p>
    <div class="card">
      <div class="expr-line" id="planExpr"><b>A 卡：y＝x＋20；B 卡：y＝3x</b></div>
      <div class="plane-stage"><svg id="planStage" viewBox="0 0 480 320" role="img" aria-label="两种电话卡费用比较"></svg></div>
      <div class="slider-row">
        <label for="planRange">每月通话 x（min）</label>
        <input type="range" id="planRange" min="0" max="20" step="1" value="8">
        <span class="slider-val" id="planVal">8</span>
      </div>
      <div class="readout" id="planReadout"></div>
      <p class="domain-note"><b>方法：</b>先令 x＋20＝3x，求出交点 x＝10；再分 x＜10、x＝10、x＞10 三种情况判断哪种更省。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      实际问题与一次函数，固定五步：<b>读题找变量、写函数关系式、注意取值范围、画图或代入求值、比较方案</b>。分段计费要分段写式，方案选择先求交点。
      <p class="transfer"><b>最容易丢分：</b>分段函数只写一条式子；忽略时间、里程不能为负；比较方案不先求交点；把图象的水平段当成上升。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在解答题中以行程、计费、注水、购买方案等实际情境考查一次函数；通常先写关系式，再求某个值或比较两种方案。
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
  <h2>教师模式 · 23.4 实际问题与一次函数</h2>
  <p>2024 人教版八下第二十三章 23.4（p138–149）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>能根据实际情境列一次函数关系式；理解分段函数的写法；会用图象和解析式求值、比较方案，并说明自变量的实际范围。</p>

  <h3>3 分钟开场</h3>
  <p>先问「坐出租车 2 km 和 5 km 各多少钱」，学生凭生活经验说出起步价。再把「前 3 km 8 元、以后每 km 2 元」写成两段式子，追问「为什么不能只写一个式子」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>设自变量、函数，写关系式；标明取值范围。</li>
    <li>分段计费：y＝8（0≤x≤3）；y＝2x＋2（x＞3）。</li>
    <li>方案比较：先求两式相等的 x，再分区间判断。</li>
    <li>图象：水平段表示费用不变，上升段表示随里程增加。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把分段计费写成一条 y＝2x＋2，忽略前 3 km 的起步价。屏幕上把水平段和上升段分开画，并让滑杆停在 x＝2 与 x＝5 对比读数。方案比较则强调「先求交点，再分区间」。</p>

  <h3>易错点</h3>
  <ol>
    <li>分段函数只写一条式子。</li>
    <li>忽略自变量的实际范围。</li>
    <li>方案比较不先求交点。</li>
    <li>把图象的水平段当成上升。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷的解答题常用行程、计费、注水、购买等情境考一次函数。要求学生先写「设…为 x，…为 y」，再列式，最后写清 x 的取值范围并作答。</p>

  <h3>课后 1 题</h3>
  <p>某地出租车起步价 8 元含 3 km，超过部分每 km 2 元。求行驶 6 km 的车费。答：8＋2×(6−3)＝14 元。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("fareStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 60, y0: 290, ux: 45, uy: 14,
    xmin: 0, xmax: 8, ymin: 0, ymax: 18,
    labelStepX: 1, labelStepY: 2
  });
  F.seg(svg, [plane.px(0), plane.py(8)], [plane.px(3), plane.py(8)]);
  F.seg(svg, [plane.px(3), plane.py(8)], [plane.px(8), plane.py(18)]);
  F.dot(svg, [plane.px(3), plane.py(8)]);
  F.text(svg, [plane.px(3) + 26, plane.py(8) - 10], "(3,8)", "plane-label--sm");

  var markG = C6.svg("g", {}, svg);
  var mv = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var markDot = F.dot(markG, [0, 0]);

  function fareAt(x) { return x <= 3 ? 8 : 8 + 2 * (x - 3); }

  function fareDraw(x) {
    var y = fareAt(x);
    var mx = plane.px(x), my = plane.py(y);
    mv.setAttribute("x1", mx);
    mv.setAttribute("x2", mx);
    mv.setAttribute("y1", plane.py(0));
    mv.setAttribute("y2", my);
    markDot.setAttribute("cx", mx);
    markDot.setAttribute("cy", my);
    $("fareVal").textContent = String(x);
    if (x <= 3) {
      $("fareReadout").innerHTML = "<b>x＝" + x + " km：在起步里程内，车费 8 元。</b><small>这一段图象水平，费用不随里程增加。</small>";
    } else {
      $("fareReadout").innerHTML = "<b>x＝" + x + " km：8＋2×(" + x + "−3)＝" + y + " 元。</b><small>超过 3 km 的部分每 km 加 2 元。</small>";
    }
  }

  F.range("fareRange", fareDraw);
  fareDraw(2);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("planStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 70, y0: 280, ux: 18, uy: 4,
    xmin: 0, xmax: 20, ymin: 0, ymax: 60,
    labelStepX: 4, labelStepY: 10
  });
  F.seg(svg, [plane.px(0), plane.py(20)], [plane.px(20), plane.py(40)]);
  F.seg(svg, [plane.px(0), plane.py(0)], [plane.px(20), plane.py(60)]);
  F.dot(svg, [plane.px(10), plane.py(30)]);
  F.text(svg, [plane.px(10) + 28, plane.py(30) - 10], "(10,30)", "plane-label--sm");
  F.text(svg, [plane.px(20) - 36, plane.py(40) - 12], "A", "plane-label");
  F.text(svg, [plane.px(20) - 36, plane.py(60) + 20], "B", "plane-label");

  var markG = C6.svg("g", {}, svg);
  var mv = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var dotA = F.dot(markG, [0, 0], "dot--soft");
  var dotB = F.dot(markG, [0, 0]);

  function planDraw(x) {
    var a = x + 20, b = 3 * x;
    var mx = plane.px(x);
    mv.setAttribute("x1", mx);
    mv.setAttribute("x2", mx);
    mv.setAttribute("y1", plane.py(0));
    mv.setAttribute("y2", plane.py(60));
    dotA.setAttribute("cx", mx);
    dotA.setAttribute("cy", plane.py(a));
    dotB.setAttribute("cx", mx);
    dotB.setAttribute("cy", plane.py(b));
    $("planVal").textContent = String(x);
    if (a === b) {
      $("planReadout").innerHTML = "<b>x＝10 时，A 卡与 B 卡都是 30 元，费用相同。</b><small>这就是两条直线的交点 (10,30)。</small>";
    } else if (a > b) {
      $("planReadout").innerHTML = "<b>x＝" + x + " 时，A 卡 " + a + " 元，B 卡 " + b + " 元；B 卡更便宜。</b><small>x＜10 时，B 卡一直更便宜。</small>";
    } else {
      $("planReadout").innerHTML = "<b>x＝" + x + " 时，A 卡 " + a + " 元，B 卡 " + b + " 元；A 卡更便宜。</b><small>x＞10 时，A 卡更便宜。</small>";
    }
  }

  F.range("planRange", planDraw);
  planDraw(8);
})();
"""

MIS = mis_block([
    ("分段函数只写一条式子", "前 3 km 是起步价，超过 3 km 才按每 km 2 元加价，必须<b>分段写</b>。"),
    ("忽略自变量的实际范围", "时间、里程、人数等不能取负数，也不一定能取任意大；写式后要标明范围。"),
    ("方案比较不先求交点", "先求两种方案费用相等时的 x，再分区间判断，不能只看一两个数。"),
    ("把水平段当成上升", "图象水平表示函数值不变，例如休息、停止注水或起步价以内。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
