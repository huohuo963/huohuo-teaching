# -*- coding: utf-8 -*-
"""19.3.1 同类二次根式（先化最简，再合并系数）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "同类二次根式"
SUBTITLE = "化成最简二次根式后，被开方数相同的才叫同类二次根式；合并时系数相加，根式不变。"

GOAL = "逐个点 √8、√18、√32，把它们化成 2√2；三个都变成同类，才能合并成 9√2。再对比 √2＋√3 为什么合不了。对应课本 p14–16。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
  .panel .panelbtn { margin-top: 10px; }
  .panelfoot { margin-top: 8px; min-height: 34px; font-size: 13px; color: var(--ink2); text-align: center; }
  .panelfoot.is-bad { color: var(--err); }
  .panelfoot.is-ok { color: var(--ok); }
"""

_QUIZ = [
    {
        "stem": "下列二次根式中，与 √2 是同类二次根式的是（　）",
        "opts": [("√8", True), ("√3", False), ("√5", False), ("√6", False)],
        "fb": "√8＝2√2，被开方数是 2，与 √2 相同，所以是同类二次根式；其余被开方数不同。",
    },
    {
        "stem": "计算 √8＋√18 的结果是（　）",
        "opts": [("5√2", True), ("√26", False), ("2√26", False), ("5√26", False)],
        "fb": "√8＝2√2，√18＝3√2，同类项系数相加：2＋3＝5，所以是 5√2。",
    },
    {
        "stem": "计算 √2＋√3，正确的结果是（　）",
        "opts": [("√2＋√3", True), ("√5", False), ("√6", False), ("2√5", False)],
        "fb": "被开方数不同，不是同类二次根式，不能合并；√2＋√3 已经是最简写法。",
    },
    {
        "stem": "计算 3√5－√5 的结果是（　）",
        "opts": [("2√5", True), ("3", False), ("2", False), ("√5", False)],
        "fb": "3√5 与 √5 是同类项，系数 3－1＝2，根式不变，结果是 2√5。",
    },
    {
        "stem": "计算 √12－√3 的结果是（　）",
        "opts": [("√3", True), ("3", False), ("0", False), ("2√3", False)],
        "fb": "√12＝2√3，所以 2√3－√3＝√3；先化最简，才能看出是同类项。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>先化最简：√8＋√18＋√32</h2></div>
    <p class="sec-sub">逐个点卡片，把每个根式化成最简。三个都化成同一类，合并按钮才会亮。</p>
    <div class="card">
      <div class="raddisplay" id="mergeDisplay"></div>
      <div class="factorpad" id="mergeCards">
        <button type="button" class="factorcard" data-term="8">√8</button>
        <button type="button" class="factorcard" data-term="18">√18</button>
        <button type="button" class="factorcard" data-term="32">√32</button>
      </div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="mergeGo" disabled>合并同类二次根式</button>
        <button class="btn" type="button" id="mergeReset">重置</button>
      </div>
      <div class="readout" id="mergeReadout"></div>
      <div id="mergeBadge" class="stepbadge">先逐个化成最简</div>
      <p class="note"><b>课本 p14：</b>几个二次根式化成最简二次根式后，如果被开方数相同，就把它们叫作同类二次根式。</p>
      <div id="mergeChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>同类才能合并：√2＋√3 与 √2＋√8</h2></div>
    <p class="sec-sub">左边两组被开方数不同，右边化完最简就同类。各点一次，看机器让不让合并。</p>
    <div class="card">
      <div class="compare">
        <div class="panel">
          <h3>√2＋√3</h3>
          <div class="big" id="sameLeft">√2＋√3</div>
          <div class="sub">被开方数不同</div>
          <button class="btn panelbtn" type="button" id="sameTry">试着合并</button>
          <div class="panelfoot" id="sameLeftFoot"></div>
        </div>
        <div class="panel">
          <h3>√2＋√8</h3>
          <div class="big" id="sameRight">√2＋√8</div>
          <div class="sub">先化成最简看看</div>
          <button class="btn panelbtn" type="button" id="sameTry2">试着合并</button>
          <div class="panelfoot" id="sameRightFoot"></div>
        </div>
      </div>
      <div class="chiprow">
        <button class="btn" type="button" id="sameReset">重置</button>
      </div>
      <div id="sameChain"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      合并三步：<b>先化最简 → 找同类（被开方数相同）→ 系数相加、根式不变</b>。不是同类，就原样保留、不能硬加。
      <p class="transfer"><b>最容易丢分：</b>没化最简就判「不同类」；不同类硬合并成 √5；合并时把根号也加进去；只合并系数却漏写根式。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年长春第 10 题直接考二次根式的加减，得分前提就是先把每一项化成最简，再找同类项合并。2025 年长春第 15 题先化简再代值 x＝√3，化简环节同样靠这一套。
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
  <h2>教师模式 · 19.3.1 同类二次根式</h2>
  <p>2024 人教版八下第十九章 19.3 第 1 课时（p14–16）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解同类二次根式的定义；会先化简再判断同类；会合并同类二次根式；知道不同类不能合并。</p>

  <h3>3 分钟开场</h3>
  <p>先写 2x＋3x＝5x，问：为什么能合并？因为字母部分相同。再写 √8＋√18，问：能不能像 x 一样合并？先把它们化成 2√2 与 3√2，学生自己就看出「根式部分相同」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>化成最简后，被开方数相同 → 同类二次根式。</li>
    <li>合并：系数相加，根式不变。2√2＋3√2＝5√2。</li>
    <li>√2＋√3：被开方数不同，不能合并。</li>
    <li>√12－√3：先化 √12＝2√3，再合并得 √3。</li>
  </ol>

  <h3>易错点</h3>
  <ol>
    <li>没化最简就判断不同类，把 √8 与 √2 当成不能合并。</li>
    <li>不同类硬合并：√2＋√3 写成 √5。</li>
    <li>合并时把根号内数字也相加：2√2＋3√2 写成 5√4。</li>
    <li>只写系数，漏掉根式：3√5－√5 写成 2。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2024 年长春第 10 题考二次根式加减；2025 年长春第 15 题先化简再代值，化简步骤都要求「化到最简、能合并的合并」。</p>

  <h3>课后 1 题</h3>
  <p>计算 √18＋√50－√8。答：3√2＋5√2－2√2＝6√2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 屏 1：√8＋√18＋√32 ---------- */
  var merged = false;
  var done = { "8": false, "18": false, "32": false };
  var simple = { "8": [2, 2], "18": [3, 2], "32": [4, 2] };
  var order = ["8", "18", "32"];
  var mergeChain = G.chain({
    root: $("mergeChain"),
    steps: [
      { expr: "√8＝2√2，√18＝3√2，√32＝4√2", basis: "依据：先化成最简二次根式" },
      { expr: "被开方数都是 2，是同类二次根式", basis: "依据：同类二次根式的定义" },
      { expr: "(2＋3＋4)√2＝9√2", basis: "依据：合并同类二次根式，系数相加、根式不变" }
    ]
  });
  function termHtml(n) {
    if (done[n]) return R.term(simple[n][0], simple[n][1], "radmid");
    return R.rad(n, "radmid");
  }
  function allDone() { return done["8"] && done["18"] && done["32"]; }
  function leftCount() {
    var c = 0, i;
    for (i = 0; i < order.length; i++) if (!done[order[i]]) c++;
    return c;
  }
  function renderMerge() {
    var html, i, badge = $("mergeBadge"), box = $("mergeReadout");
    if (merged) {
      $("mergeDisplay").innerHTML = R.term(9, 2, "radbig") + "<small>2√2＋3√2＋4√2＝9√2</small>";
      box.className = "readout";
      box.innerHTML = "<b>√8＋√18＋√32＝9√2</b><small>三项化成同类后，系数 2＋3＋4＝9，根式仍是 √2</small>";
      badge.className = "stepbadge is-ok";
      badge.textContent = "已合并：9√2";
      $("mergeGo").disabled = true;
      mergeChain.go(2);
      return;
    }
    html = termHtml("8") + '<span class="op">＋</span>' + termHtml("18") + '<span class="op">＋</span>' + termHtml("32");
    $("mergeDisplay").innerHTML = html;
    if (allDone()) {
      box.className = "readout";
      box.innerHTML = "<b>2√2＋3√2＋4√2</b><small>被开方数都是 2，可以合并了</small>";
      badge.className = "stepbadge";
      badge.textContent = "都是 √2 这一类，可以合并";
      $("mergeGo").disabled = false;
      mergeChain.go(1);
    } else {
      box.className = "readout";
      box.innerHTML = "<b>还有 " + leftCount() + " 个没化成最简</b><small>点上面的卡片，逐个化简</small>";
      badge.className = "stepbadge";
      badge.textContent = "先逐个化成最简";
      $("mergeGo").disabled = true;
      mergeChain.go(0);
    }
    var bs = $("mergeCards").querySelectorAll("button");
    for (i = 0; i < bs.length; i++) {
      var n = bs[i].getAttribute("data-term");
      bs[i].className = done[n] ? "factorcard is-used" : "factorcard";
    }
  }
  $("mergeCards").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON" || merged) return;
    var n = b.getAttribute("data-term");
    if (done[n]) return;
    done[n] = true;
    renderMerge();
  });
  $("mergeGo").addEventListener("click", function () {
    if (!allDone() || merged) return;
    merged = true;
    renderMerge();
  });
  $("mergeReset").addEventListener("click", function () {
    merged = false;
    done = { "8": false, "18": false, "32": false };
    renderMerge();
  });
  renderMerge();

  /* ---------- 屏 2：同类才能合并 ---------- */
  var sameChain = G.chain({
    root: $("sameChain"),
    steps: [
      { expr: "√2 与 √3：被开方数不同，不能合并", basis: "依据：同类二次根式要求被开方数相同" },
      { expr: "√8 先化最简：√8＝2√2", basis: "依据：化简二次根式" },
      { expr: "√2＋2√2＝3√2", basis: "依据：合并同类二次根式" }
    ]
  });
  $("sameTry").addEventListener("click", function () {
    $("sameLeftFoot").className = "panelfoot is-bad";
    $("sameLeftFoot").innerHTML = "被开方数 2 和 3 不同，不是同类，<b>不能合并</b>；√2＋√3 就写到这里。";
    sameChain.go(0);
  });
  $("sameTry2").addEventListener("click", function () {
    $("sameRight").innerHTML = "√2＋2√2";
    $("sameRightFoot").className = "panelfoot is-ok";
    $("sameRightFoot").innerHTML = "√8＝2√2，与 √2 同类，合并得 <b>3√2</b>。";
    $("sameRight").className = "big";
    sameChain.go(2);
  });
  $("sameReset").addEventListener("click", function () {
    $("sameLeftFoot").className = "panelfoot";
    $("sameLeftFoot").innerHTML = "";
    $("sameRight").className = "big";
    $("sameRight").innerHTML = "√2＋√8";
    $("sameRightFoot").className = "panelfoot";
    $("sameRightFoot").innerHTML = "";
    sameChain.go(0);
  });
  sameChain.go(0);
})();
"""

MIS = mis_block([
    ("不同类硬合并", "√2＋√3 的被开方数不同，<b>不能</b>写成 √5；只有乘除才能把被开方数合进一个根号。"),
    ("没化最简就判不同类", "√8 看着像 8，化完是 <b>2√2</b>，和 √2 是同类；先化最简再判断。"),
    ("合并时根号也相加", "2√2＋3√2＝<b>5√2</b>，不是 5√4；根式部分保持不变，只加系数。"),
    ("合并后漏写根式", "3√5－√5＝<b>2√5</b>，不能只写 2；根号不能丢。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
