# -*- coding: utf-8 -*-
"""27.1.1 旋转的概念与三要素：定点、方向、角度、对应点。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _rot import ROT_CSS, ROT_JS

TITLE = "旋转的概念与三要素"
SUBTITLE = "图形绕一个定点按某个方向转动一个角度，就叫旋转；定点、方向、角度是三要素。"
GOAL = "先看旋转中心、方向、角度怎样确定一次旋转，再拖动旋转中心与角度手柄，观察对应点 A→A′ 与 OA＝OA′。对应课本 p60–62。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + ROT_CSS

_QUIZ = [
    {
        "stem": "旋转的三要素是（　）",
        "opts": [("旋转中心、旋转方向、旋转角", True), ("旋转中心、旋转方向、图形颜色", False),
                 ("旋转方向、旋转角、图形大小", False), ("旋转中心、旋转角、图形颜色", False)],
        "fb": "旋转由旋转中心、旋转方向、旋转角三个要素确定；图形颜色、大小不是三要素。",
    },
    {
        "stem": "把 △ABC 绕点 O 旋转得到 △A′B′C′，下列不一定成立的是（　）",
        "opts": [("OA＝OB", True), ("OA＝OA′", False), ("∠AOA′＝∠BOB′", False), ("AB＝A′B′", False)],
        "fb": "旋转性质给出 OA＝OA′、OB＝OB′，且对应点与中心连线的夹角都等于旋转角；但 OA 与 OB 是不同点到中心的距离，不一定相等。",
    },
    {
        "stem": "点 A 在点 O 的正右方，绕 O 逆时针旋转 90° 后，A′ 在点 O 的（　）",
        "opts": [("正上方", True), ("正下方", False), ("正左方", False), ("右上方", False)],
        "fb": "逆时针旋转 90°，正右方转到正上方；顺时针才会转到正下方。",
    },
    {
        "stem": "一个图形绕点 O 旋转 60°，则任意一对对应点 A、A′ 与 O 连线所成的角是（　）",
        "opts": [("60°", True), ("30°", False), ("120°", False), ("180°", False)],
        "fb": "对应点与旋转中心连线的夹角等于旋转角，所以∠AOA′＝60°。",
    },
    {
        "stem": "下列选项中，能确定一次旋转的是（　）",
        "opts": [("旋转中心、逆时针、90°", True), ("旋转中心、图形面积", False),
                 ("图形颜色、90°", False), ("旋转方向、图形周长", False)],
        "fb": "确定一次旋转必须同时给出旋转中心、旋转方向和旋转角；只给面积、颜色、周长都不能确定旋转。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三要素：定点、方向、角度</h2></div>
    <p class="sec-sub">点「下一步」，逐条核对旋转中心、旋转方向和旋转角，再看对应点。</p>
    <div class="card">
      <div class="rot-stage"><svg id="triStage" viewBox="0 0 680 440" role="img" aria-label="三角形绕点 O 逆时针旋转 90 度"></svg></div>
      <div class="qsteps" id="triSteps">
        <span><em>定点</em>点 <b>O</b> 是旋转中心，图形绕 O 转动，O 本身不动。</span>
        <span><em>方向</em>这里按 <b>逆时针</b> 方向旋转；方向反了，对应点就落到另一侧。</span>
        <span><em>角度</em>旋转角是 <b>90°</b>，也就是 OA 与 OA′ 的夹角。</span>
        <span><em>对应点</em><b>A→A′、B→B′、C→C′</b>；对应点到旋转中心的距离相等：OA＝OA′，OB＝OB′，OC＝OC′。</span>
      </div>
      <div class="readout" id="triReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="triNext">下一步</button>
        <button class="btn" type="button" id="triReset">重来</button>
        <span class="step-count" id="triCount">第 0 / 4 步</span>
      </div>
      <p class="domain-note"><b>记法：</b>旋转中心、旋转方向、旋转角，三者缺一不可。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>拖动旋转中心：距离为什么不变</h2></div>
    <p class="sec-sub">固定旋转角 90°，直接拖动点 O；观察 OA 与 OA′、OB 与 OB′、OC 与 OC′ 始终相等。</p>
    <div class="card">
      <div class="rot-stage"><svg id="centerStage" viewBox="0 0 680 480" role="img" aria-label="拖动旋转中心 O，观察对应点距离"></svg></div>
      <div class="readout" id="centerReadout"></div>
      <p class="domain-note"><b>依据：</b>旋转把每个点绕 O 转到另一个位置，但到 O 的距离不变；所以对应点落在以 O 为圆心的同一个圆上。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>拖动旋转角：方向与角度一起变</h2></div>
    <p class="sec-sub">拖动圆周上的手柄改变旋转角，再切换逆时针、顺时针，观察对应点 A′ 的位置。</p>
    <div class="card">
      <div class="rot-stage"><svg id="angleStage" viewBox="0 0 680 480" role="img" aria-label="拖动旋转角手柄，切换旋转方向"></svg></div>
      <div class="qpick" id="dirPick">
        <button type="button" data-mode="ccw" class="is-on">逆时针</button>
        <button type="button" data-mode="cw">顺时针</button>
      </div>
      <div class="rot-keyrow">
        <div class="rot-key" id="keyCenter"><small>旋转中心</small><b>O</b></div>
        <div class="rot-key" id="keyDir"><small>旋转方向</small><b>逆时针</b></div>
        <div class="rot-key" id="keyAngle"><small>旋转角</small><b>90°</b></div>
        <div class="rot-key" id="keyCorr"><small>对应点</small><b>A→A′</b></div>
      </div>
      <div class="readout" id="angleReadout"></div>
      <p class="domain-note"><b>注意：</b>旋转角是「对应点与旋转中心连线的夹角」，不是图形内部的角。</p>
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
      旋转由 <b>旋转中心、旋转方向、旋转角</b> 三要素确定。旋转后，对应点到旋转中心的距离相等，对应点与旋转中心连线的夹角等于旋转角，旋转前后的图形全等。
      <p class="transfer"><b>最容易丢分：</b>把顺时针、逆时针看反；把图形内部的角当成旋转角；对应点找错；忘记先确定旋转中心。</p>
      <div class="exam">
        <b>长春落点：</b>吉林、长春近五年常在选择、填空中考旋转方向、旋转角与对应点，2025 年吉林卷用风力发电机叶片考旋转重合角；网格作图题常要求先找旋转中心，再逐点旋转。方向与对应点是本节必得分点。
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
  <h2>教师模式 · 27.1.1 旋转的概念与三要素</h2>
  <p>2024 人教版九上第二十七章 27.1（p60–62）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解旋转的定义，能指出旋转中心、旋转方向和旋转角；理解对应点的含义，知道对应点到旋转中心的距离相等。</p>

  <h3>3 分钟开场</h3>
  <p>先让学生看钟表指针、风扇叶片，问「它们绕哪个点转、朝哪个方向转、转了多少度」。把三个回答分别写成旋转中心、旋转方向、旋转角，再给出旋转的定义。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>定义：图形绕定点按某方向转动一个角度。</li>
    <li>三要素：旋转中心、旋转方向、旋转角。</li>
    <li>对应点：A→A′、B→B′、C→C′。</li>
    <li>对应点到旋转中心的距离相等：OA＝OA′。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生最容易把顺时针、逆时针看反，也常把图形内部的角当成旋转角。屏幕上先固定 90° 逆时针，再让学生拖动手柄并切换方向，让「方向决定落点、角度决定转多少」当场可见。</p>

  <h3>易错点</h3>
  <ol>
    <li>顺时针、逆时针判断反。</li>
    <li>对应点找错，如把 A 的对应点写成 B′。</li>
    <li>把图形内部的角当成旋转角。</li>
    <li>没有先确定旋转中心就作图。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>吉林、长春卷常在选择、填空中考旋转方向、旋转角与对应点；网格作图题常要求先找旋转中心，再逐点旋转。2025 年吉林卷用风力发电机叶片考旋转重合角，本质是旋转对称。</p>

  <h3>课后 1 题</h3>
  <p>点 A 在点 O 的正右方，OA＝4，把 A 绕 O 逆时针旋转 90° 得 A′。求 OA′ 与∠AOA′。答：OA′＝4，∠AOA′＝90°。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + ROT_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("triStage");
  if (!svg) return;
  var O = [220, 300], A = [420, 300], B = [420, 200], C = [300, 180];
  var DEG = 90;
  function gp(p) { return R.rotScreen(p, O, DEG); }
  var gGhost = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  var ghostPoly = R.polyEl(gGhost, [gp(A), gp(B), gp(C)], "rpoly rpoly--ghost");
  R.label(gGhost, [gp(A)[0] + 10, gp(A)[1] - 8], "A′", "rlabel", "start");
  R.label(gGhost, [gp(B)[0] + 10, gp(B)[1] - 8], "B′", "rlabel", "start");
  R.label(gGhost, [gp(C)[0] - 8, gp(C)[1] - 10], "C′", "rlabel", "end");
  var gRays = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  R.seg(gRays, O, gp(A), "rguide");
  R.seg(gRays, O, A, "rguide");
  var gArc = C6.svg("g", { class: "rfade", opacity: "0" }, svg);
  C6.svg("path", { d: R.arcPath(O, 78, 0, DEG), class: "rarc" }, gArc);
  R.label(gArc, [O[0] + 88, O[1] - 48], "90°", "rlabel--sm", "start");
  var poly = R.polyEl(svg, [A, B, C], "rpoly");
  R.label(svg, [A[0] + 12, A[1] + 18], "A", "rlabel", "start");
  R.label(svg, [B[0] + 12, B[1] - 8], "B", "rlabel", "start");
  R.label(svg, [C[0] - 8, C[1] - 10], "C", "rlabel", "end");
  R.dot(svg, O, "rcenter", 6);
  R.label(svg, [O[0] - 12, O[1] + 20], "O", "rlabel", "end");

  var steps = document.querySelectorAll("#triSteps > span");
  var stage = 0, MAX = 4;
  function draw() {
    Q.reveal(steps, stage);
    gGhost.setAttribute("opacity", stage >= 2 ? "1" : "0");
    gRays.setAttribute("opacity", stage >= 3 ? "1" : "0");
    gArc.setAttribute("opacity", stage >= 3 ? "1" : "0");
    poly.setAttribute("class", stage >= 4 ? "rpoly rpoly--hot" : "rpoly");
    ghostPoly.setAttribute("class", stage >= 4 ? "rpoly rpoly--ghost rpoly--hot" : "rpoly rpoly--ghost");
    if (stage === 0) {
      $("triReadout").innerHTML = "<b>先找旋转中心 O。</b><small>点「下一步」，逐条核对三要素。</small>";
    } else if (stage === 1) {
      $("triReadout").innerHTML = "<b>旋转中心：定点 O。</b><small>图形绕 O 转动，O 本身保持不动。</small>";
    } else if (stage === 2) {
      $("triReadout").innerHTML = "<b>旋转方向：逆时针。</b><small>方向决定对应点落在 O 的哪一侧。</small>";
    } else if (stage === 3) {
      $("triReadout").innerHTML = "<b>旋转角：90°。</b><small>OA 与 OA′ 的夹角就是旋转角。</small>";
    } else {
      $("triReadout").innerHTML = "<b>对应点：A→A′、B→B′、C→C′。</b><small>OA＝OA′，OB＝OB′，OC＝OC′；旋转前后的三角形全等。</small>";
    }
    $("triCount").textContent = "第 " + stage + " / 4 步";
    $("triNext").disabled = stage >= MAX;
  }
  $("triNext").addEventListener("click", function () { if (stage < MAX) stage += 1; draw(); });
  $("triReset").addEventListener("click", function () { stage = 0; draw(); });
  draw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("centerStage");
  if (!svg) return;
  var o = { x0: 340, y0: 260, ux: 50, uy: 40, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var A = [4, 0], B = [4, 3], C = [3, 4];
  var O = [0, 0];
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function rot(p) { return R.rotMath(p, O, 90); }
  var ghost = R.polyEl(pl.g, [s(rot(A)), s(rot(B)), s(rot(C))], "rpoly rpoly--ghost");
  var gRays = C6.svg("g", {}, pl.g);
  var rayA = R.seg(gRays, s(O), s(A), "rguide");
  var rayA2 = R.seg(gRays, s(O), s(rot(A)), "rguide");
  var poly = R.polyEl(pl.g, [s(A), s(B), s(C)], "rpoly");
  var labA = R.label(pl.g, [s(A)[0] + 12, s(A)[1] + 18], "A", "rlabel", "start");
  var labB = R.label(pl.g, [s(B)[0] + 12, s(B)[1] - 8], "B", "rlabel", "start");
  var labC = R.label(pl.g, [s(C)[0] - 8, s(C)[1] - 10], "C", "rlabel", "end");
  var labA2 = R.label(pl.g, [s(rot(A))[0] + 12, s(rot(A))[1] - 8], "A′", "rlabel", "start");
  var labB2 = R.label(pl.g, [s(rot(B))[0] - 8, s(rot(B))[1] - 10], "B′", "rlabel", "end");
  var labC2 = R.label(pl.g, [s(rot(C))[0] - 8, s(rot(C))[1] + 20], "C′", "rlabel", "end");
  var dotO = R.dot(pl.g, s(O), "rcenter", 6);
  var labO = R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");
  var handle = R.hit(svg, s(O), 1);

  function setCenter(N) {
    O = N;
    var q = [s(rot(A)), s(rot(B)), s(rot(C))];
    R.setPoly(ghost, q);
    R.setSeg(rayA, s(O), s(A));
    R.setSeg(rayA2, s(O), s(rot(A)));
    R.setDot(dotO, s(O));
    R.setLabel(labO, [s(O)[0] - 12, s(O)[1] + 20]);
    R.setLabel(labA2, [q[0][0] + 12, q[0][1] - 8]);
    R.setLabel(labB2, [q[1][0] - 8, q[1][1] - 10]);
    R.setLabel(labC2, [q[2][0] - 8, q[2][1] + 20]);
    var lp = R.pt(s(O));
    handle.setAttribute("cx", lp[0]);
    handle.setAttribute("cy", lp[1]);
    if (O[0] === 0 && O[1] === 0) {
      $("centerReadout").innerHTML = "<b>O 在原点时：OA＝OA′＝4，OB＝OB′＝5，OC＝OC′＝5。</b><small>三组对应点到 O 的距离分别相等，夹角都是 90°。</small>";
    } else {
      $("centerReadout").innerHTML = "<b>旋转中心移动到 (" + R.num(O[0]) + "," + R.num(O[1]) + ")。</b><small>仍然有 OA＝OA′、OB＝OB′、OC＝OC′；对应点到旋转中心的距离不变。</small>";
    }
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var x = R.clamp(Math.round((p.x - o.x0) / o.ux), -2, 2);
    var y = R.clamp(Math.round((o.y0 - p.y) / o.uy), -2, 2);
    setCenter([x, y]);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });
  setCenter([0, 0]);
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("angleStage");
  if (!svg) return;
  var o = { x0: 340, y0: 260, ux: 50, uy: 40, xmin: -5, xmax: 5, ymin: -4, ymax: 4, labelStepX: 1, labelStepY: 1 };
  var pl = F.plane(svg, o);
  var A = [4, 0], B = [4, 3], C = [3, 4];
  var O = [0, 0], cs = [pl.px(0), pl.py(0)];
  var ang = 90, cw = false;
  function s(p) { return [pl.px(p[0]), pl.py(p[1])]; }
  function signed() { return cw ? -ang : ang; }
  function rot(p) { return R.rotMath(p, O, signed()); }
  var ghost = R.polyEl(pl.g, [s(rot(A)), s(rot(B)), s(rot(C))], "rpoly rpoly--ghost");
  var gRays = C6.svg("g", {}, pl.g);
  var rayA = R.seg(gRays, s(O), s(A), "rguide");
  var rayA2 = R.seg(gRays, s(O), s(rot(A)), "rguide");
  var arc = C6.svg("path", { d: R.arcPath(cs, 108, 0, signed()), class: "rarc" }, pl.g);
  var arcLab = R.label(pl.g, R.onCircle(cs, 128, signed()), ang + "°", "rlabel--sm", "middle");
  var poly = R.polyEl(pl.g, [s(A), s(B), s(C)], "rpoly");
  R.label(pl.g, [s(A)[0] + 12, s(A)[1] + 18], "A", "rlabel", "start");
  R.label(pl.g, [s(B)[0] + 12, s(B)[1] - 8], "B", "rlabel", "start");
  R.label(pl.g, [s(C)[0] - 8, s(C)[1] - 10], "C", "rlabel", "end");
  var labA2 = R.label(pl.g, [s(rot(A))[0] + 12, s(rot(A))[1] - 8], "A′", "rlabel", "start");
  var labB2 = R.label(pl.g, [s(rot(B))[0] - 8, s(rot(B))[1] - 10], "B′", "rlabel", "end");
  var labC2 = R.label(pl.g, [s(rot(C))[0] - 8, s(rot(C))[1] + 20], "C′", "rlabel", "end");
  R.dot(pl.g, s(O), "rcenter", 6);
  R.label(pl.g, [s(O)[0] - 12, s(O)[1] + 20], "O", "rlabel", "end");
  var hp = R.onCircle(cs, 120, signed());
  var handle = R.hit(svg, hp, 1);
  var box = $("dirPick");

  function setAngle(v, clock) {
    ang = v; cw = clock;
    var q = [s(rot(A)), s(rot(B)), s(rot(C))];
    R.setPoly(ghost, q);
    R.setSeg(rayA2, s(O), s(rot(A)));
    arc.setAttribute("d", R.arcPath(cs, 108, 0, signed()));
    arcLab.textContent = ang + "°";
    R.setLabel(arcLab, R.onCircle(cs, 128, signed()));
    R.setLabel(labA2, [q[0][0] + 12, q[0][1] - 8]);
    R.setLabel(labB2, [q[1][0] - 8, q[1][1] - 10]);
    R.setLabel(labC2, [q[2][0] - 8, q[2][1] + 20]);
    var h = R.onCircle(cs, 120, signed());
    handle.setAttribute("cx", R.pt(h)[0]);
    handle.setAttribute("cy", R.pt(h)[1]);
    $("keyDir").querySelector("b").textContent = cw ? "顺时针" : "逆时针";
    $("keyAngle").querySelector("b").textContent = ang + "°";
    $("keyCorr").querySelector("b").textContent = "A→A′";
    if (ang === 0) {
      $("angleReadout").innerHTML = "<b>旋转角为 0°，图形与原来重合。</b><small>把角度拖大，A′ 就会离开 A；方向决定 A′ 落在哪一侧。</small>";
    } else if (ang === 180) {
      $("angleReadout").innerHTML = "<b>" + (cw ? "顺时针" : "逆时针") + " 180°：A′ 与 A 关于 O 对称。</b><small>OA＝OA′，A、O、A′ 在同一直线上。</small>";
    } else {
      $("angleReadout").innerHTML = "<b>" + (cw ? "顺时针" : "逆时针") + " " + ang + "°：OA 转到 OA′。</b><small>∠AOA′＝" + ang + "°，OA＝OA′；B→B′、C→C′ 同理。</small>";
    }
  }

  var active = false;
  handle.addEventListener("pointerdown", function (ev) {
    active = true;
    if (ev.preventDefault) ev.preventDefault();
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!active) return;
    var p = C6.pt(svg, ev);
    var raw = R.angle(cs, [p.x, p.y]);
    var v = cw ? (360 - raw) % 360 : raw;
    v = R.snapDeg(v, 15);
    setAngle(v, cw);
  });
  svg.addEventListener("pointerup", function () { active = false; });
  svg.addEventListener("pointercancel", function () { active = false; });

  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () {
      var clock = b.getAttribute("data-mode") === "cw";
      Q.setPick(box, "data-mode", clock ? "cw" : "ccw");
      setAngle(90, clock);
    });
  });
  setAngle(90, false);
})();
"""

MIS = mis_block([
    ("把旋转方向搞反", "逆时针与顺时针的落点关于旋转中心对称。先看箭头方向，再判断对应点；不要把「向上转」一律当成逆时针。"),
    ("对应点找错", "绕点 O 旋转时，A 的对应点是 <b>A′</b>，不是 B′。找对应点要沿「同一条以 O 为圆心的圆」去配对。"),
    ("把图形内部的角当旋转角", "旋转角是<b>对应点与旋转中心连线的夹角</b>，如∠AOA′；不是三角形内部的∠ABC。"),
    ("忘记先确定旋转中心", "旋转中心不同，对应点位置就不同。作图前先找定点 O，再谈方向和角度。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
