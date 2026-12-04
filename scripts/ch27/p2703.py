# -*- coding: utf-8 -*-
"""27.2.1 中心对称：180° 旋转、对称中心是中点、两个图形的关系。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _rot import ROT_CSS, ROT_JS

TITLE = "中心对称"
SUBTITLE = "把一个图形绕某点旋转 180°，如果它能与另一个图形重合，就说这两个图形关于这个点中心对称。"
GOAL = "先看 180° 旋转怎样得到中心对称，再验证对称中心是对称点连线的中点，最后分清「中心对称」与「中心对称图形」。对应课本 p65–67。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + ROT_CSS

_QUIZ = [
    {
        "stem": "中心对称可以看成旋转多少度的特殊情况（　）",
        "opts": [("180°", True), ("90°", False), ("60°", False), ("360°", False)],
        "fb": "中心对称是把一个图形绕某点旋转 180° 后与另一个图形重合，所以它是 180° 旋转的特殊情况。",
    },
    {
        "stem": "若点 A、A′ 关于点 O 中心对称，则（　）",
        "opts": [("O 是 AA′ 的中点", True), ("A 是 OA′ 的中点", False), ("A′ 是 OA 的中点", False), ("O 不是 AA′ 上的点", False)],
        "fb": "中心对称中，对称中心是对称点连线的中点，所以 O 是 AA′ 的中点，且 OA＝OA′。",
    },
    {
        "stem": "关于某点中心对称的两个图形一定（　）",
        "opts": [("全等", True), ("面积相等但形状不同", False), ("相似但不全等", False), ("周长不同", False)],
        "fb": "中心对称是旋转 180°，旋转不改变形状和大小，所以两个图形全等。",
    },
    {
        "stem": "关于点 O 中心对称的两个图形，对应线段（　）",
        "opts": [("平行（或在同一直线上）且相等", True), ("一定相交", False), ("一定垂直", False), ("长度不一定相等", False)],
        "fb": "中心对称由 180° 旋转得到，对应线段平行（或在同一直线上）且相等。",
    },
    {
        "stem": "下列结论正确的是（　）",
        "opts": [("成中心对称的两个图形，对称点连线都经过对称中心", True),
                 ("成中心对称的两个图形，对称点连线都不经过对称中心", False),
                 ("中心对称就是轴对称", False),
                 ("中心对称的两个图形不一定全等", False)],
        "fb": "成中心对称的两个图形，每一对对称点的连线都经过对称中心，并被对称中心平分；中心对称与轴对称是两种不同的变换。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>180° 旋转得到中心对称</h2></div>
    <p class="sec-sub">点按钮把 △ABC 绕点 O 旋转 180°，观察 △A′B′C′ 与原来的三角形。</p>
    <div class="card">
      <div class="rot-stage"><svg id="csStage" viewBox="0 0 680 480" role="img" aria-label="三角形绕点 O 旋转 180 度"></svg></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="csToggle">旋转 180°</button>
      </div>
      <div class="readout" id="csReadout"></div>
      <p class="domain-note"><b>观察：</b>A、O、A′ 在同一直线上，且 OA＝OA′；O 是 AA′ 的中点。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>中心对称的三条性质</h2></div>
    <p class="sec-sub">点「下一步」，逐条看中点、对应线段、全等。</p>
    <div class="card">
      <div class="rot-stage"><svg id="csPropStage" viewBox="0 0 680 480" role="img" aria-label="中心对称的性质"></svg></div>
      <div class="qsteps" id="csSteps">
        <span><em>中点</em>对称中心 O 是对称点连线的中点：<b>OA＝OA′，OB＝OB′，OC＝OC′</b>。</span>
        <span><em>线段</em>对应线段平行（或在同一直线上）且相等：<b>AB∥A′B′，AB＝A′B′</b>。</span>
        <span><em>全等</em>中心对称的两个图形<b>全等</b>，对应角也相等。</span>
        <span><em>连线</em>每一对对称点的连线都经过对称中心 O，并被 O 平分。</span>
      </div>
      <div class="readout" id="csPropReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="csNext">下一步</button>
        <button class="btn" type="button" id="csReset">重来</button>
        <span class="step-count" id="csCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>中心对称是旋转 180°，所以旋转的三条性质在这里都成立。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>中心对称与中心对称图形</h2></div>
    <p class="sec-sub">先看对比表，再判断哪一句描述的是「中心对称图形」。</p>
    <div class="card">
      <table class="rot-compare">
        <tr><th>对比</th><th>中心对称</th><th>中心对称图形</th></tr>
        <tr><td>对象</td><td><b>两个图形</b>之间的关系</td><td><b>一个图形</b>自身的性质</td></tr>
        <tr><td>关键</td><td>两个图形关于某点对称</td><td>绕自身某点旋转 180° 后与自身重合</td></tr>
        <tr><td>例子</td><td>△ABC 与 △A′B′C′</td><td>平行四边形、正方形、圆</td></tr>
      </table>
      <div class="qline mt">下面哪一句描述的是「中心对称图形」？</div>
      <div class="qpick" id="csPick">
        <button type="button" data-case="1">① 两个三角形关于点 O 对称</button>
        <button type="button" data-case="2">② 平行四边形绕对角线交点旋转 180° 后与自身重合</button>
        <button type="button" data-case="3">③ 正方形沿对角线翻折后两部分重合</button>
      </div>
      <div class="readout" id="csPickReadout"></div>
      <p class="domain-note"><b>记：</b>中心对称说「两个图形」，中心对称图形说「一个图形自身」。</p>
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
      中心对称是把一个图形绕某点旋转 <b>180°</b> 后与另一个图形重合；对称中心是每一对对称点连线的<b>中点</b>。中心对称的两个图形全等，对应线段平行（或共线）且相等。
      <p class="transfer"><b>最容易丢分：</b>把中心对称与中心对称图形混为一谈；对称中心找错；以为对应线段一定相交；把中心对称当成轴对称。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在网格题中要求补图，使图形成为中心对称图形；也会在选择、填空中考对称中心与中点。2022 年吉林卷出现「以某点为顶点的四边形是中心对称图形」的网格补图。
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
  <h2>教师模式 · 27.2.1 中心对称</h2>
  <p>2024 人教版九上第二十七章 27.2.1（p65–67）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解中心对称的定义，知道它是旋转 180° 的特殊情况；掌握对称中心是对称点连线中点的性质；分清中心对称与中心对称图形。</p>

  <h3>3 分钟开场</h3>
  <p>先复习旋转三要素，再问「如果旋转角是 180°，对应点会落在哪里」。让学生观察 A、O、A′ 共线，引出中心对称与对称中心。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：绕某点旋转 180° 后与另一个图形重合。</li>
    <li>对称中心是对称点连线的中点：OA＝OA′。</li>
    <li>对应线段平行（或共线）且相等。</li>
    <li>两个图形全等。</li>
    <li>中心对称是两个图形；中心对称图形是一个图形。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「中心对称」和「中心对称图形」混为一谈。屏幕上用对比表把「两个图形」与「一个图形自身」并排，再用三个句子判断，强制区分对象。</p>

  <h3>易错点</h3>
  <ol>
    <li>把中心对称说成中心对称图形。</li>
    <li>对称中心找错，不知道它是中点。</li>
    <li>认为中心对称的对应线段一定相交。</li>
    <li>把中心对称与轴对称混淆。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春卷常在网格题中要求补图，使图形成为中心对称图形；也会在选择、填空中考对称中心与中点。2022 年吉林卷出现「以某点为顶点的四边形是中心对称图形」的网格补图。</p>

  <h3>课后 1 题</h3>
  <p>点 A(3,2) 关于点 O(1,1) 中心对称的点 A′ 的坐标是什么？答：O 是 AA′ 的中点，A′＝(−1,0)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + ROT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("csStage");
  if (!svg) return;
  var o = { x0: 340, y0: 240, ux: 50, uy: 45, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var O = [0, 0], A = [3, 0], B = [3, 2], C = [1, 3];
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function rot(p) { return R.rotMath(p, O, 180); }
  var gGhost = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.polyEl(gGhost, [s(rot(A)), s(rot(B)), s(rot(C))], "rpoly rpoly--ghost");
  R.label(gGhost, [s(rot(A))[0] - 10, s(rot(A))[1] + 20], "A′", "rlabel", "end");
  R.label(gGhost, [s(rot(B))[0] - 10, s(rot(B))[1] - 8], "B′", "rlabel", "end");
  R.label(gGhost, [s(rot(C))[0] + 10, s(rot(C))[1] - 8], "C′", "rlabel", "start");
  var gLines = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gLines, s(A), s(rot(A)), "rguide");
  R.seg(gLines, s(B), s(rot(B)), "rguide");
  R.seg(gLines, s(C), s(rot(C)), "rguide");
  R.polyEl(pl.g, [s(A), s(B), s(C)], "rpoly");
  R.label(pl.g, [s(A)[0] + 12, s(A)[1] + 18], "A", "rlabel", "start");
  R.label(pl.g, [s(B)[0] + 12, s(B)[1] - 8], "B", "rlabel", "start");
  R.label(pl.g, [s(C)[0] - 8, s(C)[1] - 10], "C", "rlabel", "end");
  R.dot(pl.g, s(O), "rcenter", 6);
  R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");
  var on = false;
  function setOn(v) {
    on = v;
    gGhost.setAttribute("opacity", on ? "1" : "0");
    gLines.setAttribute("opacity", on ? "1" : "0");
    $("csToggle").textContent = on ? "回到旋转前" : "旋转 180°";
    if (on) {
      $("csReadout").innerHTML = "<b>△ABC 绕 O 旋转 180° 得到 △A′B′C′。</b><small>A、O、A′ 共线，OA＝OA′；B、O、B′ 共线，OB＝OB′；O 是 AA′、BB′、CC′ 的中点。</small>";
    } else {
      $("csReadout").innerHTML = "<b>先看原来的 △ABC 与对称中心 O。</b><small>点「旋转 180°」，观察对应点与 O 的位置关系。</small>";
    }
  }
  $("csToggle").addEventListener("click", function () { setOn(!on); });
  setOn(false);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("csPropStage");
  if (!svg) return;
  var o = { x0: 340, y0: 240, ux: 50, uy: 45, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var O = [0, 0], A = [3, 0], B = [3, 2], C = [1, 3];
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function rot(p) { return R.rotMath(p, O, 180); }
  var gLines = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gLines, s(A), s(rot(A)), "rguide");
  R.seg(gLines, s(B), s(rot(B)), "rguide");
  R.seg(gLines, s(C), s(rot(C)), "rguide");
  var gSeg = C6.svg("g", { class: "rfade", opacity: "0" }, pl.g);
  R.seg(gSeg, s(A), s(B), "rseg");
  R.seg(gSeg, s(rot(A)), s(rot(B)), "rseg rseg--ghost");
  var ghost = R.polyEl(pl.g, [s(rot(A)), s(rot(B)), s(rot(C))], "rpoly rpoly--ghost");
  var poly = R.polyEl(pl.g, [s(A), s(B), s(C)], "rpoly");
  R.label(pl.g, [s(A)[0] + 12, s(A)[1] + 18], "A", "rlabel", "start");
  R.label(pl.g, [s(B)[0] + 12, s(B)[1] - 8], "B", "rlabel", "start");
  R.label(pl.g, [s(C)[0] - 8, s(C)[1] - 10], "C", "rlabel", "end");
  R.label(pl.g, [s(rot(A))[0] - 10, s(rot(A))[1] + 20], "A′", "rlabel", "end");
  R.label(pl.g, [s(rot(B))[0] - 10, s(rot(B))[1] - 8], "B′", "rlabel", "end");
  R.label(pl.g, [s(rot(C))[0] + 10, s(rot(C))[1] - 8], "C′", "rlabel", "start");
  R.dot(pl.g, s(O), "rcenter", 6);
  R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");

  var steps = document.querySelectorAll("#csSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gLines.setAttribute("opacity", stage >= 1 ? "1" : "0");
    gSeg.setAttribute("opacity", stage >= 2 ? "1" : "0");
    poly.setAttribute("class", stage >= 3 ? "rpoly rpoly--hot" : "rpoly");
    ghost.setAttribute("class", stage >= 3 ? "rpoly rpoly--ghost rpoly--hot" : "rpoly rpoly--ghost");
    if (stage === 0) {
      $("csPropReadout").innerHTML = "<b>先看一对对称点 A、A′。</b><small>点「下一步」，逐条核对中心对称的性质。</small>";
    } else if (stage === 1) {
      $("csPropReadout").innerHTML = "<b>对称中心 O 是 AA′、BB′、CC′ 的中点。</b><small>所以 OA＝OA′，OB＝OB′，OC＝OC′。</small>";
    } else if (stage === 2) {
      $("csPropReadout").innerHTML = "<b>对应线段平行且相等：AB∥A′B′，AB＝A′B′。</b><small>BC 与 B′C′、CA 与 C′A′ 也分别平行且相等。</small>";
    } else if (stage === 3) {
      $("csPropReadout").innerHTML = "<b>两个图形全等：△ABC≌△A′B′C′。</b><small>对应角也相等。</small>";
    } else {
      $("csPropReadout").innerHTML = "<b>每一对对称点的连线都经过 O，并被 O 平分。</b><small>这就是中心对称最核心的作图依据。</small>";
    }
    $("csCount").textContent = "第 " + stage + " / 4 步";
    $("csNext").disabled = stage >= MAX;
  }
  $("csNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("csReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var box = $("csPick");
  if (!box) return;
  var info = {
    "1": "<b>① 这是「中心对称」。</b><small>两个三角形关于点 O 对称，说的是两个图形之间的关系。</small>",
    "2": "<b>② 这是「中心对称图形」。</b><small>平行四边形是一个图形，绕自身对角线交点旋转 180° 后与自身重合。</small>",
    "3": "<b>③ 这是「轴对称」。</b><small>沿对角线翻折是轴对称，不是绕点旋转 180°。</small>"
  };
  function setCase(key) {
    Q.setPick(box, "data-case", key);
    $("csPickReadout").innerHTML = info[key];
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () { setCase(b.getAttribute("data-case")); });
  });
  setCase("2");
})();
"""

MIS = mis_block([
    ("中心对称与中心对称图形混淆", "中心对称说的是<b>两个图形</b>关于某点对称；中心对称图形说的是<b>一个图形</b>绕自身某点旋转 180° 后与自身重合。"),
    ("对称中心找错", "对称中心是每一对对称点连线的<b>中点</b>；不是任意一点，也不是图形的某个顶点。"),
    ("认为对应线段一定相交", "中心对称的对应线段<b>平行或在同一直线上</b>，不一定相交；只有特殊位置才可能相交。"),
    ("把中心对称当成轴对称", "轴对称是沿直线翻折，中心对称是绕点旋转 180°；两者的对应点位置和性质都不同。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
