# -*- coding: utf-8 -*-
"""22.2.1 函数的表示：解析式、列表、图象三法，描点法与读图。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "函数的表示"
SUBTITLE = "同一个函数可以用解析式、列表、图象三种方法表示；描点法分「列表、描点、连线」三步。"

GOAL = "先看同一个函数的三种表示怎样互相对应，再亲手走一遍描点法，最后从折线图象里读出每一段的变化。对应课本 p107–119。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "函数的三种表示方法是（　）",
        "opts": [("解析式法、列表法、图象法", True), ("代入法、消元法、加减法", False), ("列表法、描点法、连线法", False), ("正比例、一次、二次", False)],
        "fb": "解析式法用式子表示，列表法用表格表示，图象法用图形表示。",
    },
    {
        "stem": "用描点法画函数图象的一般步骤是（　）",
        "opts": [("列表、描点、连线", True), ("连线、列表、描点", False), ("描点、列表、连线", False), ("计算、验算、作答", False)],
        "fb": "先取 x 的值算出 y，列成表；再把每对 (x,y) 描成点；最后按顺序连线。",
    },
    {
        "stem": "已知 y＝2x，当 x＝4 时，y＝（　）",
        "opts": [("8", True), ("6", False), ("4", False), ("2", False)],
        "fb": "把 x＝4 代入：y＝2×4＝8。",
    },
    {
        "stem": "某图象在 t＝3 时对应的纵坐标是 4，这说明（　）",
        "opts": [("当自变量为 3 时，函数值为 4", True), ("当自变量为 4 时，函数值为 3", False), ("函数的最大值是 3", False), ("函数的最小值是 4", False)],
        "fb": "横轴表示自变量，纵轴表示函数值；t＝3 时纵坐标是 4，即函数值为 4。",
    },
    {
        "stem": "下列表示中，不能表示 y 是 x 的函数的是（　）",
        "opts": [("一个 x 对应两个 y 的表格", True), ("解析式 y＝2x＋1", False), ("每个 x 只对应一个 y 的列表", False), ("任意竖线与图象最多一个交点的图象", False)],
        "fb": "函数要求唯一对应；一个 x 对应两个 y 时，y 不是 x 的函数。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三种表示：说的是同一个函数</h2></div>
    <p class="sec-sub">点一张卡片，看同一个函数 y＝2x 的三种写法。</p>
    <div class="card">
      <div class="rep-grid" id="repGrid">
        <div class="rep is-on" data-rep="expr" role="button" tabindex="0">
          <h3>解析式法</h3>
          <p>y＝2x</p>
        </div>
        <div class="rep" data-rep="table" role="button" tabindex="0">
          <h3>列表法</h3>
          <table class="y-table">
            <tr><th>x</th><td>1</td><td>2</td><td>3</td><td>4</td></tr>
            <tr><th>y</th><td>2</td><td>4</td><td>6</td><td>8</td></tr>
          </table>
        </div>
        <div class="rep" data-rep="graph" role="button" tabindex="0">
          <h3>图象法</h3>
          <svg id="repStage" viewBox="0 0 200 170" role="img" aria-label="y 等于 2x 的图象"></svg>
        </div>
      </div>
      <div class="readout" id="repReadout"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>描点法：列表 → 描点 → 连线</h2></div>
    <p class="sec-sub">跟着「下一步」走完三步，观察点和线怎样依次出现。</p>
    <div class="card">
      <table class="y-table">
        <tr><th>x</th><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
        <tr><th>y＝2x＋1</th><td>−1</td><td>1</td><td>3</td><td>5</td><td>7</td></tr>
      </table>
      <div class="plane-stage"><svg id="plotStage" viewBox="0 0 480 320" role="img" aria-label="用描点法画 y 等于 2x 加 1 的图象"></svg></div>
      <div id="plotChain"></div>
      <p class="domain-note"><b>注意：</b>取点要有代表性，横坐标从小到大排列；一次函数的图象是一条直线。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>读图：每一段在说什么</h2></div>
    <p class="sec-sub">拖滑杆改变时间 t，读出对应的路程；水平段表示停止不动。</p>
    <div class="card">
      <div class="plane-stage"><svg id="readStage" viewBox="0 0 480 300" role="img" aria-label="小明步行路程随时间变化的图象"></svg></div>
      <div class="slider-row">
        <label for="readRange">时间 t（h）</label>
        <input type="range" id="readRange" min="0" max="4" step="1" value="2">
        <span class="slider-val" id="readVal">2</span>
      </div>
      <div class="readout" id="readReadout"></div>
      <p class="domain-note"><b>读图顺序：</b>先看横轴表示什么，再看纵轴表示什么，最后看每一段是上升、水平还是下降。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三种表示法各有用处：<b>解析式便于计算，列表便于对照，图象便于看趋势</b>。描点法固定三步：列表、描点、连线；读图先看两轴的含义。
      <p class="transfer"><b>最容易丢分：</b>描点后直接连成折线；读图时把横纵坐标看反；认为三种表示法描述的是不同的函数。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在填空题中给出表格或图象，要求写解析式或读某一时刻的函数值；解答题的实际情境也常先用列表整理数据，再画图象分析。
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
  <h2>教师模式 · 22.2.1 函数的表示</h2>
  <p>2024 人教版八下第二十二章 22.2（p107–119）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解解析式法、列表法、图象法三种表示方法；掌握描点法画函数图象的步骤；能从图象中读取自变量与函数值的对应关系，并解释水平段、上升段的实际含义。</p>

  <h3>3 分钟开场</h3>
  <p>先给一个函数 y＝2x，问「除了写式子，还能怎样表示」。学生说出表格、图象后，点三张卡片对照，强调三种表示是同一个函数的三种「语言」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>解析式法：y＝2x，简明，便于计算。</li>
    <li>列表法：把几组 x、y 的对应值列成表。</li>
    <li>图象法：把每对 (x,y) 描成点，再连线。</li>
    <li>描点法三步：列表 → 描点 → 连线。</li>
    <li>读图：横轴自变量，纵轴函数值；水平段表示函数值不变。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生描完点后常把点用折线硬连。屏幕上第三步才显示直线，并追问「为什么这里连直线」。读图时让学生先用手指指出横轴、纵轴，再说每一段的含义。</p>

  <h3>易错点</h3>
  <ol>
    <li>描点前不列表，取点太少或不对称。</li>
    <li>把一次函数的图象画成折线。</li>
    <li>认为三种表示法互相独立。</li>
    <li>读图时把横纵坐标看反。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常用表格或图象给出信息，要求写解析式、求函数值或解释实际意义。要求学生读图时先标出两轴的单位与含义，再找关键点。</p>

  <h3>课后 1 题</h3>
  <p>用描点法画 y＝2x－1 的图象，取 x＝0，1，2，3。答：对应 y＝－1，1，3，5，图象是一条直线。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("repStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 30, y0: 140, ux: 38, uy: 14,
    xmin: 0, xmax: 4, ymin: 0, ymax: 8,
    labelStepX: 1, labelStepY: 2
  });
  F.seg(svg, [plane.px(0), plane.py(0)], [plane.px(4), plane.py(8)]);
  F.dot(svg, [plane.px(1), plane.py(2)]);
  F.dot(svg, [plane.px(2), plane.py(4)]);
  F.dot(svg, [plane.px(3), plane.py(6)]);
  F.dot(svg, [plane.px(4), plane.py(8)]);

  var reps = $("repGrid").querySelectorAll(".rep");
  function repShow(key) {
    reps.forEach(function (r) { r.classList.toggle("is-on", r.getAttribute("data-rep") === key); });
    if (key === "expr") {
      $("repReadout").innerHTML = "<b>解析式法：y＝2x。</b><small>用式子表示对应关系，简明，便于代入计算。</small>";
    } else if (key === "table") {
      $("repReadout").innerHTML = "<b>列表法：x＝1，2，3，4 时，y＝2，4，6，8。</b><small>把几组对应值列成表，直观，但只能列出一部分。</small>";
    } else {
      $("repReadout").innerHTML = "<b>图象法：直线经过 (1,2)、(2,4)、(3,6)、(4,8)。</b><small>把对应值画成点再连线，能看出 y 随 x 增大而增大。</small>";
    }
  }
  reps.forEach(function (r) {
    r.addEventListener("click", function () { repShow(r.getAttribute("data-rep")); });
    r.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter" || ev.key === " ") {
        ev.preventDefault();
        repShow(r.getAttribute("data-rep"));
      }
    });
  });
  repShow("expr");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("plotStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 180, y0: 260, ux: 80, uy: 26,
    xmin: -1, xmax: 3, ymin: -2, ymax: 7,
    labelStepX: 1, labelStepY: 1
  });

  var xs = [-1, 0, 1, 2, 3];
  var ys = [-1, 1, 3, 5, 7];
  var dotsG = C6.svg("g", { class: "fade", style: "opacity:0.14" }, svg);
  var i;
  for (i = 0; i < xs.length; i++) {
    F.dot(dotsG, [plane.px(xs[i]), plane.py(ys[i])]);
    F.text(dotsG, [plane.px(xs[i]) + 16, plane.py(ys[i]) - 8], "(" + F.num(xs[i]) + "," + F.num(ys[i]) + ")", "plane-label--sm");
  }
  var plotLine = F.path(svg, [[plane.px(-1), plane.py(-1)], [plane.px(3), plane.py(7)]]);
  plotLine.setAttribute("id", "plotLine");
  plotLine.style.opacity = "0";
  plotLine.classList.add("fade");

  G.chain({
    root: $("plotChain"),
    steps: [
      { expr: "列表：取 x＝−1，0，1，2，3，算出 y。", basis: "在取值范围内取几个有代表性的值。" },
      { expr: "描点：把每一组 (x,y) 作为点的坐标描出来。", basis: "横坐标是 x，纵坐标是对应的 y。" },
      { expr: "连线：按 x 从小到大，用直线连接各点。", basis: "一次函数的图象是一条直线。" }
    ],
    onStep: function (i2) {
      dotsG.style.opacity = i2 >= 1 ? "1" : "0.14";
      plotLine.style.opacity = i2 >= 2 ? "1" : "0";
    }
  });
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("readStage");
  if (!svg) return;

  var plane = F.plane(svg, {
    x0: 70, y0: 260, ux: 80, uy: 26,
    xmin: 0, xmax: 4, ymin: 0, ymax: 9,
    labelStepX: 1, labelStepY: 3
  });

  var pts = [[0, 0], [1, 3], [2, 6], [3, 6], [4, 9]];
  var poly = [];
  var i;
  for (i = 0; i < pts.length; i++) poly.push([plane.px(pts[i][0]), plane.py(pts[i][1])]);
  F.path(svg, poly);
  for (i = 0; i < pts.length; i++) F.dot(svg, poly[i]);
  F.text(svg, [plane.px(2) + 26, plane.py(6) - 10], "(2,6)", "plane-label--sm");
  F.text(svg, [plane.px(4) - 30, plane.py(9) - 4], "(4,9)", "plane-label--sm");
  C6.svg("text", { x: plane.px(2), y: 290, "font-size": 12.5, fill: "#96886f", "text-anchor": "middle" }, svg).textContent = "时间 t（h）";

  var markG = C6.svg("g", {}, svg);
  var mv = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var mh = C6.svg("line", { x1: 0, y1: 0, x2: 0, y2: 0, class: "guide" }, markG);
  var markDot = F.dot(markG, [0, 0]);

  function readValAt(t) {
    if (t <= 2) return 3 * t;
    if (t <= 3) return 6;
    return 6 + 3 * (t - 3);
  }

  function readDraw(t) {
    var v = readValAt(t);
    var mx = plane.px(t), my = plane.py(v);
    mv.setAttribute("x1", mx);
    mv.setAttribute("x2", mx);
    mv.setAttribute("y1", plane.py(0));
    mv.setAttribute("y2", my);
    mh.setAttribute("x1", plane.px(0));
    mh.setAttribute("x2", mx);
    mh.setAttribute("y1", my);
    mh.setAttribute("y2", my);
    markDot.setAttribute("cx", mx);
    markDot.setAttribute("cy", my);
    $("readVal").textContent = String(t);
    if (t === 0) {
      $("readReadout").innerHTML = "<b>t＝0 时，路程 0 km，刚出发。</b><small>图象从原点开始。</small>";
    } else if (t === 1) {
      $("readReadout").innerHTML = "<b>t＝1 时，路程 3 km。</b><small>0 到 2 h 这一段图象上升，说明在匀速前进。</small>";
    } else if (t === 2) {
      $("readReadout").innerHTML = "<b>t＝2 时，路程 6 km，到达休息点。</b><small>前 2 h 共走 6 km。</small>";
    } else if (t === 3) {
      $("readReadout").innerHTML = "<b>t＝3 时，路程仍是 6 km。</b><small>2 到 3 h 图象水平，说明在原地休息，路程没有增加。</small>";
    } else {
      $("readReadout").innerHTML = "<b>t＝4 时，路程 9 km。</b><small>3 到 4 h 图象又上升，说明继续前进，这段走了 3 km。</small>";
    }
  }

  F.range("readRange", readDraw);
  readDraw(2);
})();
"""

MIS = mis_block([
    ("描点前不列表", "先取有代表性的 x，算出 y 再描点；点太少或分布不均，画出的图象容易失真。"),
    ("把「连线」画成折线", "一次函数的图象是<b>一条直线</b>，不是把几个点用折线硬连起来。"),
    ("认为三种表示法互相独立", "解析式、列表、图象描述的是<b>同一个函数</b>，可以互相转化。"),
    ("读图时横纵坐标看反", "先看横轴表示自变量、纵轴表示函数值，再读对应关系。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
