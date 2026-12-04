# -*- coding: utf-8 -*-
from _trig import rad

TITLE = "正投影"
SUBTITLE = "投影线垂直于投影面时叫正投影；线段倾斜后，正投影长等于原长乘 cosθ。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>正投影：投影线垂直于投影面</h2></div>
  <p class="sec-sub">AB 长 4 m，A 端固定在水平投影面上。拖动滑杆改倾斜角 θ，看 B 的正投影点 F 怎样移动。</p>
  <div class="stage sim-stage"><svg id="projStage" viewBox="0 0 680 380" role="img" aria-label="线段在水平投影面上的正投影"></svg></div>
  <div class="slider-row">
    <label for="projAngle">倾斜角 θ</label>
    <input id="projAngle" type="range" min="0" max="90" step="30" value="45">
    <span class="slider-val" id="projVal">45°</span>
  </div>
  <div class="preset-row" id="projPresets">
    <button class="btn opt" type="button" data-preset="0">0°</button>
    <button class="btn opt" type="button" data-preset="30">30°</button>
    <button class="btn opt" type="button" data-preset="45">45°</button>
    <button class="btn opt" type="button" data-preset="60">60°</button>
    <button class="btn opt" type="button" data-preset="90">90°</button>
  </div>
  <p class="trig-readout" id="projRead"></p>
  <div class="trig-formula">
    <div class="line"><b>正投影长</b>＝AB·cos θ；AB＝4 m。</div>
    <div class="line">投影线 BF 与投影面垂直，F 是 B 的正投影点。</div>
  </div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>线段、平面图形的三种情形</h2></div>
  <table class="trig-table">
    <tr><th>位置</th><th>线段的正投影</th><th>平面图形的正投影</th></tr>
    <tr><td>平行于投影面</td><td>与线段等长</td><td>与平面图形全等</td></tr>
    <tr><td>倾斜于投影面</td><td>变短</td><td>变小，形状改变</td></tr>
    <tr><td>垂直于投影面</td><td>缩成一个点</td><td>缩成一条线段</td></tr>
  </table>
  <p class="note">只有投影线垂直于投影面，才叫正投影；斜着照过去得到的是普通投影，不能直接当三视图。</p>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>三视图就是三个方向的正投影</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>主视图</h3><p>从正面看，投影线垂直于正面向后的投影面。</p></div>
    <div class="sim-card"><h3>俯视图</h3><p>从上面看，投影线垂直于水平向下的投影面。</p></div>
    <div class="sim-card"><h3>左视图</h3><p>从左面看，投影线垂直于左侧面向右的投影面。</p></div>
  </div>
  <div class="conclusion">三视图不是三个“影子”，而是三个方向上的<b>正投影</b>；所以图上能直接量出长、宽、高。</div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>三个常见错误，先挡住</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：投影线斜着也叫正投影。</b> 正投影要求投影线垂直于投影面；斜投影得到的长度会变，但不是正投影。</div>
    <div class="item"><b>错误 2：把影子当视图。</b> 影子随光线方向变化；视图固定取三个互相垂直的方向，是正投影。</div>
    <div class="item"><b>错误 3：倾斜时以为长度不变。</b> 4 m 的线段倾斜 60° 后，正投影只有 2 m，要乘 cos 60°。</div>
  </div>
</section>
"""

GOAL = "用滑杆看 4 m 线段在不同倾斜角下的正投影，记住“正投影长＝AB·cosθ”，再把它和三视图连起来。对应课本 p72–75。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：垂直投影，长度按 cosθ 缩短</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>条件</h3><p>投影线垂直于投影面，才是正投影。</p></div>
    <div class="sim-card"><h3>长度</h3><p>线段平行→等长；倾斜→AB·cosθ；垂直→一点。</p></div>
    <div class="sim-card"><h3>用途</h3><p>三视图是三个方向的正投影，图上尺寸就是真实的长、宽、高。</p></div>
  </div>
  <div class="sim-tip">易错：cosθ 只在“线段与投影面的夹角”里用；θ＝0° 时最长，θ＝90° 时缩成一点。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生把 θ 从 0° 拖到 90°：投影从 4 m 逐渐缩短，最后缩成一点。不要直接给 cosθ 公式，让学生先看到“斜得越厉害，投影越短”。</p>
  <p>强调正投影的两个条件：投影线互相平行，并且垂直于投影面。三视图正是把物体放在三个互相垂直的投影面之间得到的正投影。</p>
  <p>长春落点：2021 年第 3 题、2022 年第 1 题、2024 年第 2 题都直接考“看方向、认视图”；本页的正投影概念是后面三视图尺寸规则的依据。</p>
</div>
"""

QUIZ = [
    ("正投影的条件是（　）", ["投影线互相平行且垂直于投影面", "投影线交于一点", "投影线斜着照", "物体必须水平"], 0,
     "正投影要求投影线互相平行，并且垂直于投影面。"),
    ("线段平行于投影面时，它的正投影（　）", ["与线段等长", "变短", "缩成一点", "变长"], 0,
     "平行时投影线与线段垂直，投影长度不变。"),
    ("线段垂直于投影面时，它的正投影（　）", ["与线段等长", "变短", "缩成一个点", "是一条射线"], 2,
     "线段与投影线平行，整条线段落在同一个投影点上。"),
    ("长 4 m 的线段与投影面成 60° 角，它的正投影长是（　）", ["2 m", "2√3 m", "4 m", "4√3 m"], 0,
     "正投影长＝4·cos 60°＝4×1/2＝2 m。"),
    ("三视图是物体在几个方向上的正投影（　）", ["一个", "两个", "三个", "四个"], 2,
     "主视图、俯视图、左视图分别是正面、上面、左面三个方向的正投影。"),
]


SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  function radHTML(n) {
    return '<span class="rad"><span class="sym">√</span><span class="body">' + n + "</span></span>";
  }

  var stage = document.getElementById("projStage");
  var art = S.el("g", {}, stage);
  var angle = document.getElementById("projAngle");
  var angleVal = document.getElementById("projVal");
  var read = document.getElementById("projRead");
  var presets = document.querySelectorAll("#projPresets [data-preset]");
  var A = [220, 320], L = 160;

  function draw() {
    var deg = Number(angle.value);
    var th = deg * Math.PI / 180;
    var B = [A[0] + L * Math.cos(th), A[1] - L * Math.sin(th)];
    var F = [B[0], 320];
    art.innerHTML = "";
    S.seg(art, [60, 320], [620, 320], "sim-ground");
    S.seg(art, A, B, "sim-seg--brand");
    S.seg(art, B, F, "sim-height");
    S.seg(art, A, F, "proj-proj");
    S.right(art, F, [F[0], F[1] - 30], [F[0] - 30, F[1]], 12);
    S.dot(art, A, "sim-dot");
    S.dot(art, B, "sim-dot--alt");
    S.dot(art, F, "sim-dot--soft");
    S.txt(art, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(art, B[0] + 14, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(art, F[0] + 4, F[1] + 22, "F", "sim-vertex", "start");
    S.side(art, A, B, "4 m", "sim-side--big", -18);
    S.txt(art, (A[0] + F[0]) / 2, 344, "正投影", "sim-arc-txt");

    angleVal.textContent = deg + "°";
    var text;
    if (deg === 0) {
      text = "θ＝0°：AB 与投影面平行，正投影与 AB 重合，长 <b>4 m</b>。";
    } else if (deg === 30) {
      text = "θ＝30°：正投影长＝4×cos 30°＝4×" + radHTML("3") + "/2＝<b>2" + radHTML("3") + " m</b>。";
    } else if (deg === 45) {
      text = "θ＝45°：正投影长＝4×cos 45°＝4×" + radHTML("2") + "/2＝<b>2" + radHTML("2") + " m</b>。";
    } else if (deg === 60) {
      text = "θ＝60°：正投影长＝4×cos 60°＝4×1/2＝<b>2 m</b>。";
    } else {
      text = "θ＝90°：AB 垂直于投影面，正投影缩成点 A，长 <b>0 m</b>。";
    }
    read.innerHTML = text;
    for (var i = 0; i < presets.length; i++) {
      presets[i].classList.toggle("is-on", Number(presets[i].getAttribute("data-preset")) === deg);
    }
  }

  angle.addEventListener("input", draw);
  for (var i = 0; i < presets.length; i++) {
    presets[i].addEventListener("click", function () {
      angle.value = this.getAttribute("data-preset");
      draw();
    });
  }
  draw();
})();
"""
