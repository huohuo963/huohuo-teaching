# -*- coding: utf-8 -*-
"""27.2.2 中心对称图形：绕自身某点旋转 180° 后与自身重合。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _rot import ROT_CSS, ROT_JS

TITLE = "中心对称图形"
SUBTITLE = "一个图形绕自身某一点旋转 180° 后，如果能够与自身重合，这个图形就叫中心对称图形。"
GOAL = "先拖动滑杆把图形绕自身中心旋转 180°，看哪些图形能与自身重合，再对比「中心对称图形」与「中心对称」，最后判断常见图形。对应课本 p68–70。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + ROT_CSS

_QUIZ = [
    {
        "stem": "中心对称图形的定义是（　）",
        "opts": [("一个图形绕自身某点旋转 180° 后与自身重合", True),
                 ("两个图形绕某点旋转 180° 后重合", False),
                 ("一个图形沿某直线翻折后与自身重合", False),
                 ("一个图形绕某点旋转 90° 后与自身重合", False)],
        "fb": "中心对称图形强调「一个图形自身」绕某点旋转 180° 后与自身重合；两个图形重合叫中心对称。",
    },
    {
        "stem": "下列图形中，不是中心对称图形的是（　）",
        "opts": [("等边三角形", True), ("平行四边形", False), ("正方形", False), ("圆", False)],
        "fb": "等边三角形绕中心旋转 180° 后方向相反，不能与自身重合；平行四边形、正方形、圆都是中心对称图形。",
    },
    {
        "stem": "正五边形是不是中心对称图形（　）",
        "opts": [("不是", True), ("是，对称中心是中心", False), ("是，对称中心是一个顶点", False), ("无法判断", False)],
        "fb": "正五边形绕中心旋转 180° 后，顶点落到边的中间位置，不能与自身重合，所以不是中心对称图形。",
    },
    {
        "stem": "线段是中心对称图形，它的对称中心是（　）",
        "opts": [("线段的中点", True), ("线段的端点", False), ("线段外一点", False), ("任意一点", False)],
        "fb": "线段绕它的中点旋转 180° 后与自身重合，所以对称中心是线段的中点。",
    },
    {
        "stem": "关于「中心对称图形」，下列说法正确的是（　）",
        "opts": [("它描述的是一个图形自身的性质", True),
                 ("它描述的是两个图形之间的关系", False),
                 ("它一定也是轴对称图形", False),
                 ("它一定不是轴对称图形", False)],
        "fb": "中心对称图形描述一个图形自身的性质；它可能是轴对称图形（如正方形），也可能不是（如平行四边形）。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>绕自身旋转 180°，看是否重合</h2></div>
    <p class="sec-sub">先选图形，再拖动滑杆把图形绕中心 O 旋转；转到 180° 时看它能否与自身重合。</p>
    <div class="card">
      <div class="rot-stage"><svg id="shapeStage" viewBox="0 0 680 480" role="img" aria-label="图形绕自身中心旋转 180 度"></svg></div>
      <div class="qpick" id="shapePick">
        <button type="button" data-case="para" class="is-on">平行四边形</button>
        <button type="button" data-case="square">正方形</button>
        <button type="button" data-case="circle">圆</button>
        <button type="button" data-case="tri">等边三角形</button>
        <button type="button" data-case="pent">正五边形</button>
      </div>
      <div class="slider-row">
        <label for="shapeRange">旋转角</label>
        <input type="range" id="shapeRange" min="0" max="180" step="30" value="0">
        <span class="slider-val" id="shapeVal">0°</span>
      </div>
      <div class="readout" id="shapeReadout"></div>
      <p class="domain-note"><b>观察：</b>只有旋转 180° 后能与自身完全重合的图形，才是中心对称图形。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>概念辨析：一个图形还是两个图形</h2></div>
    <p class="sec-sub">点「下一步」，把中心对称图形与中心对称放在一起比较。</p>
    <div class="card">
      <table class="rot-compare">
        <tr><th>对比</th><th>中心对称图形</th><th>中心对称</th></tr>
        <tr><td>对象</td><td><b>一个图形</b>自身</td><td><b>两个图形</b>之间</td></tr>
        <tr><td>关键</td><td>绕自身某点旋转 180° 后与自身重合</td><td>两个图形关于某点对称</td></tr>
        <tr><td>例子</td><td>平行四边形、正方形、圆、线段</td><td>△ABC 与 △A′B′C′</td></tr>
      </table>
      <div class="qsteps" id="cmpSteps">
        <span><em>看对象</em>中心对称图形说的是<b>一个图形</b>；中心对称说的是<b>两个图形</b>。</span>
        <span><em>看动作</em>中心对称图形是绕<b>自身</b>某点旋转 180°；中心对称是两个图形绕同一点旋转 180° 后重合。</span>
        <span><em>看结论</em>正方形是中心对称图形；两个正方形也可以关于某点成中心对称，两句话不矛盾。</span>
      </div>
      <div class="readout" id="cmpReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="cmpNext">下一步</button>
        <button class="btn" type="button" id="cmpReset">重来</button>
        <span class="step-count" id="cmpCount">第 0 / 3 步</span>
      </div>
      <p class="domain-note"><b>记：</b>「中心对称图形」是形容词，修饰一个图形；「中心对称」是关系，连接两个图形。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>常见图形判断</h2></div>
    <p class="sec-sub">点图形，看它是不是中心对称图形，并说出对称中心在哪里。</p>
    <div class="card">
      <div class="shape-row" id="judgeRow">
        <button type="button" data-case="para">平行四边形</button>
        <button type="button" data-case="tri">等边三角形</button>
        <button type="button" data-case="pent">正五边形</button>
        <button type="button" data-case="circle">圆</button>
        <button type="button" data-case="segment">线段</button>
        <button type="button" data-case="angle">角</button>
      </div>
      <div class="readout" id="judgeReadout"></div>
      <p class="domain-note"><b>提醒：</b>正多边形不一定是中心对称图形；正五边形、等边三角形都不是。</p>
    </div>
  </section>
"""

SECTIONS = SECTION_01 + SECTION_02 + SECTION_03 + r"""
  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      中心对称图形是<b>一个图形</b>绕自身某点旋转 <b>180°</b> 后与自身重合。平行四边形、正方形、圆、线段都是中心对称图形；等边三角形、正五边形不是。
      <p class="transfer"><b>最容易丢分：</b>认为所有正多边形都是中心对称图形；把等边三角形当成中心对称图形；把中心对称图形说成两个图形；忽略「绕自身某点」。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择题中判断中心对称图形，也会在网格题中补图。2025 年吉林卷用风力发电机叶片考旋转重合角，本质是旋转对称；判断时先找对称中心，再看旋转 180° 是否重合。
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
  <h2>教师模式 · 27.2.2 中心对称图形</h2>
  <p>2024 人教版九上第二十七章 27.2.2（p68–70）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解中心对称图形的定义；能判断常见图形是否为中心对称图形；分清中心对称图形与中心对称。</p>

  <h3>3 分钟开场</h3>
  <p>先出示平行四边形和等边三角形，问「把它们绕中心旋转 180°，谁还能和自己重合」。让学生先猜，再拖动滑杆验证，引出中心对称图形。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：一个图形绕自身某点旋转 180° 后与自身重合。</li>
    <li>对称中心：平行四边形是对角线交点，圆是圆心，线段是中点。</li>
    <li>是：平行四边形、正方形、圆、线段。</li>
    <li>不是：等边三角形、正五边形、角。</li>
    <li>区别：中心对称图形说一个图形，中心对称说两个图形。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「正多边形」一律当成中心对称图形。屏幕上把正五边形、等边三角形与平行四边形放在同一滑杆下旋转 180°，让「不重合」直接可见。</p>

  <h3>易错点</h3>
  <ol>
    <li>认为所有正多边形都是中心对称图形。</li>
    <li>把等边三角形当成中心对称图形。</li>
    <li>把中心对称图形说成两个图形之间的关系。</li>
    <li>忽略「绕自身某点」这个条件。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春卷常在选择题中判断中心对称图形，也会在网格题中补图。2025 年吉林卷用风力发电机叶片考旋转重合角，本质是旋转对称；判断时先找对称中心，再看旋转 180° 是否重合。</p>

  <h3>课后 1 题</h3>
  <p>下列图形中，哪些是中心对称图形：平行四边形、等边三角形、正五边形、圆、线段？答：平行四边形、圆、线段。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + ROT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("shapeStage");
  if (!svg) return;
  var C = [340, 240];
  function ngon(n, r, start) {
    var arr = [], i, a;
    for (i = 0; i < n; i++) {
      a = (start + 360 * i / n) * Math.PI / 180;
      arr.push([r * Math.cos(a), -r * Math.sin(a)]);
    }
    return arr;
  }
  var shapes = {
    para: { name: "平行四边形", sym: true, pts: [[-100, -60], [20, -60], [100, 60], [-20, 60]] },
    square: { name: "正方形", sym: true, pts: [[-70, -70], [70, -70], [70, 70], [-70, 70]] },
    circle: { name: "圆", sym: true, pts: [] },
    tri: { name: "等边三角形", sym: false, pts: ngon(3, 90, 90) },
    pent: { name: "正五边形", sym: false, pts: ngon(5, 90, 90) }
  };
  function abs(pts) {
    var out = [], i;
    for (i = 0; i < pts.length; i++) out.push([C[0] + pts[i][0], C[1] + pts[i][1]]);
    return out;
  }
  function rotPts(pts, deg) {
    var out = [], i, p;
    for (i = 0; i < pts.length; i++) {
      p = R.rotScreen([C[0] + pts[i][0], C[1] + pts[i][1]], C, deg);
      out.push(p);
    }
    return out;
  }
  var poly = R.polyEl(svg, abs(shapes.para.pts), "rpoly");
  var ghost = R.polyEl(svg, abs(shapes.para.pts), "rpoly rpoly--ghost");
  /* 圆必须用真正的 SVG 圆：半径与正三角形、正五边形的外接圆半径一致。 */
  var circBase = C6.svg("circle", { cx: C[0], cy: C[1], r: 90, class: "rpoly" }, svg);
  var circGhost = C6.svg("circle", { cx: C[0], cy: C[1], r: 90, class: "rpoly rpoly--ghost" }, svg);
  circBase.setAttribute("opacity", "0");
  circGhost.setAttribute("opacity", "0");
  R.dot(svg, C, "rcenter", 6);
  R.label(svg, [C[0] - 12, C[1] + 20], "O", "rlabel", "end");
  R.label(svg, [C[0], 60], "旋转前（实线）· 旋转后（虚线）", "rlabel--sm", "middle");
  var range = $("shapeRange");
  var box = $("shapePick");
  var cur = "para";

  function setShape(key) {
    cur = key;
    var sp = shapes[key];
    var isCircle = key === "circle";
    R.setPoly(poly, abs(sp.pts));
    R.setPoly(ghost, rotPts(sp.pts, parseInt(range.value, 10)));
    poly.setAttribute("opacity", isCircle ? "0" : "1");
    ghost.setAttribute("opacity", isCircle ? "0" : "1");
    circBase.setAttribute("opacity", isCircle ? "1" : "0");
    circGhost.setAttribute("opacity", isCircle ? "1" : "0");
    Q.setPick(box, "data-case", key);
    drawReadout(parseInt(range.value, 10));
  }
  function drawReadout(deg) {
    var sp = shapes[cur];
    if (cur === "circle") circGhost.setAttribute("opacity", deg > 0 ? "1" : "0");
    $("shapeVal").textContent = deg + "°";
    if (deg < 180) {
      $("shapeReadout").innerHTML = "<b>" + sp.name + "绕 O 旋转 " + deg + "°。</b><small>继续把滑杆拖到 180°，看虚线图形能否与实线图形完全重合。</small>";
    } else if (sp.sym) {
      $("shapeReadout").innerHTML = "<b>" + sp.name + "绕 O 旋转 180° 后与自身重合。</b><small>所以" + sp.name + "是中心对称图形，对称中心是 O。</small>";
    } else {
      $("shapeReadout").innerHTML = "<b>" + sp.name + "绕 O 旋转 180° 后不能与自身重合。</b><small>所以" + sp.name + "不是中心对称图形。</small>";
    }
  }
  range.addEventListener("input", function () {
    var deg = parseInt(range.value, 10);
    R.setPoly(ghost, rotPts(shapes[cur].pts, deg));
    drawReadout(deg);
  });
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setShape(b.getAttribute("data-case")); });
  });
  setShape("para");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#cmpSteps > span");
  var stage = 0, MAX = 3;
  function draw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("cmpReadout").innerHTML = "<b>先看对象：一个图形，还是两个图形？</b><small>点「下一步」，逐条比较。</small>";
    } else if (stage === 1) {
      $("cmpReadout").innerHTML = "<b>中心对称图形：一个图形自身绕某点旋转 180° 后重合。</b><small>关键词是「自身」。</small>";
    } else if (stage === 2) {
      $("cmpReadout").innerHTML = "<b>中心对称：两个图形关于某点对称。</b><small>关键词是「两个图形」。</small>";
    } else {
      $("cmpReadout").innerHTML = "<b>正方形是中心对称图形；两个正方形也可以成中心对称。</b><small>两句话分别描述「一个图形」与「两个图形」，不矛盾。</small>";
    }
    $("cmpCount").textContent = "第 " + stage + " / 3 步";
    $("cmpNext").disabled = stage >= MAX;
  }
  $("cmpNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("cmpReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var row = $("judgeRow");
  if (!row) return;
  var info = {
    para: "<b>平行四边形：是中心对称图形。</b><small>对称中心是对角线的交点；绕它旋转 180° 后与自身重合。</small>",
    tri: "<b>等边三角形：不是中心对称图形。</b><small>绕中心旋转 180° 后，顶点落到对边中间，不能与自身重合。</small>",
    pent: "<b>正五边形：不是中心对称图形。</b><small>正五边形旋转 180° 后，顶点位置全部改变，不能重合。</small>",
    circle: "<b>圆：是中心对称图形。</b><small>对称中心是圆心；绕圆心旋转 180° 后与自身重合。</small>",
    segment: "<b>线段：是中心对称图形。</b><small>对称中心是线段的中点；绕中点旋转 180° 后与自身重合。</small>",
    angle: "<b>角：不是中心对称图形。</b><small>角绕顶点旋转 180° 后开口方向相反，不能与自身重合。</small>"
  };
  function setCase(key) {
    Q.setPick(row, "data-case", key);
    $("judgeReadout").innerHTML = info[key];
  }
  row.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("para");
})();
"""

MIS = mis_block([
    ("认为所有正多边形都是中心对称图形", "正三角形、正五边形都不是中心对称图形；只有边数为偶数的正多边形才可能是中心对称图形。"),
    ("把等边三角形当成中心对称图形", "等边三角形绕中心旋转 180° 后方向相反，<b>不能</b>与自身重合。"),
    ("把中心对称图形说成两个图形", "中心对称图形描述的是<b>一个图形自身</b>的性质；两个图形之间的关系叫中心对称。"),
    ("忽略「绕自身某点」", "中心对称图形必须绕<b>自身</b>的某一点旋转 180°；绕图形外一点旋转，即使重合，也不是中心对称图形。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
