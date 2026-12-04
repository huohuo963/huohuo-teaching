# -*- coding: utf-8 -*-
"""34.1.1 随机事件：三类事件、可能性大小、固定序列摸球。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _prob import PROB_CSS, PROB_JS

TITLE = "随机事件"
SUBTITLE = "在一定条件下，结果可能发生也可能不发生的事件叫随机事件；必然事件与不可能事件合称确定性事件。"
GOAL = "先按「结果是否确定」把事件分成必然、不可能、随机三类，再用 3 红 1 白的摸球看懂「随机事件的可能性有大有小」，最后用固定序列做一次可复现的摸球记录。对应课本 p98–101。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PROB_CSS

_QUIZ = [
    {
        "stem": "下列事件中，是随机事件的是（　）",
        "opts": [("太阳从东方升起", False), ("掷一枚均匀骰子，朝上点数是 7", False),
                 ("明天长春下雨", True), ("标准大气压下，水加热到 100℃ 沸腾", False)],
        "fb": "明天是否下雨事先不能确定，是随机事件；太阳升起、水沸腾是必然事件，骰子出现 7 是不可能事件。",
    },
    {
        "stem": "袋中装有 3 个红球、1 个白球，任意摸出一个，摸到红球是（　）",
        "opts": [("必然事件", False), ("不可能事件", False), ("随机事件", True), ("确定性事件", False)],
        "fb": "摸出的球可能是红球，也可能是白球，事先不能确定，所以是随机事件；只是摸到红球的可能性更大。",
    },
    {
        "stem": "下列说法正确的是（　）",
        "opts": [("随机事件发生的可能性有大有小", True),
                 ("随机事件一定不会发生", False),
                 ("不可能事件也有可能发生", False),
                 ("必然事件与随机事件统称确定性事件", False)],
        "fb": "随机事件可能发生也可能不发生，可能性有大有小；必然事件与不可能事件才统称确定性事件。",
    },
    {
        "stem": "掷一枚均匀骰子，朝上的点数是偶数，这一事件是（　）",
        "opts": [("必然事件", False), ("不可能事件", False), ("随机事件", True), ("无法判断", False)],
        "fb": "可能掷出 2、4、6，也可能掷出 1、3、5，事先不能确定，所以是随机事件。",
    },
    {
        "stem": "「明天长春下雨」这一事件是（　）",
        "opts": [("必然事件", False), ("不可能事件", False), ("随机事件", True), ("确定性事件", False)],
        "fb": "明天可能下雨，也可能不下雨，事先不能确定，是随机事件。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>按「结果是否确定」分三类</h2></div>
    <p class="sec-sub">逐张判断：这个事件一定发生、一定不发生，还是可能发生也可能不发生？点选即判。</p>
    <div class="prob-grid" id="eventGrid">
      <div class="event-card" data-ans="必然">
        <p class="ev-txt">标准大气压下，水加热到 100℃ 沸腾。</p>
        <div class="ev-btns"><button type="button">必然事件</button><button type="button">不可能事件</button><button type="button">随机事件</button></div>
        <p class="ev-fb">条件确定时一定发生，是<b>必然事件</b>。</p>
      </div>
      <div class="event-card" data-ans="不可能">
        <p class="ev-txt">掷一枚均匀骰子，朝上的点数是 7。</p>
        <div class="ev-btns"><button type="button">必然事件</button><button type="button">不可能事件</button><button type="button">随机事件</button></div>
        <p class="ev-fb">骰子只有 1–6 点，点数是 7 一定不发生，是<b>不可能事件</b>。</p>
      </div>
      <div class="event-card" data-ans="随机">
        <p class="ev-txt">明天长春下雨。</p>
        <div class="ev-btns"><button type="button">必然事件</button><button type="button">不可能事件</button><button type="button">随机事件</button></div>
        <p class="ev-fb">明天可能下雨也可能不下，事先不能确定，是<b>随机事件</b>。</p>
      </div>
      <div class="event-card" data-ans="不可能">
        <p class="ev-txt">从只装红球的袋中摸出一个白球。</p>
        <div class="ev-btns"><button type="button">必然事件</button><button type="button">不可能事件</button><button type="button">随机事件</button></div>
        <p class="ev-fb">袋中没有白球，摸到白球一定不发生，是<b>不可能事件</b>。</p>
      </div>
    </div>
    <p class="cnote"><b>分类先看条件：</b>「标准大气压下」「均匀骰子」「只装红球」都是条件；条件变了，事件的类型也可能变。</p>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>随机事件的可能性有大小</h2></div>
    <p class="sec-sub">袋中 3 红 1 白，每次摸出后放回。点「摸一次」，序列固定，重置后完全重复。</p>
    <div class="card">
      <div class="bag-row">
        <span class="pball pball--red">红</span><span class="pball pball--red">红</span>
        <span class="pball pball--red">红</span><span class="pball pball--white">白</span>
        <span class="cnote" style="margin:0">共 4 个球，摸后放回</span>
      </div>
      <div class="draw-line" id="drawLine" aria-live="polite"></div>
      <div class="readout" id="drawReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="drawBtn">摸一次</button>
        <button class="btn" type="button" id="drawReset">重置</button>
        <span class="step-count" id="drawCount">第 0 / 12 次</span>
      </div>
      <p class="cnote"><b>注意：</b>随机事件不是「没有规律」。红球有 3 个、白球只有 1 个，所以摸到红球的可能性更大；但某一次摸到什么都事先不能确定。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>三个判断要点</h2></div>
    <div class="prob-grid">
      <div class="prob-card"><h3>先看条件</h3><p>「标准大气压下」「均匀骰子」「只装红球」都是事件成立的条件；离开条件，结论可能不成立。</p></div>
      <div class="prob-card"><h3>再看结果</h3><p>结果一定发生是必然事件；一定不发生是不可能事件；可能发生也可能不发生才是随机事件。</p></div>
      <div class="prob-card"><h3>可能性有大小</h3><p>随机事件不是「各占一半」。3 红 1 白时，摸到红球的可能性比摸到白球大。</p></div>
      <div class="prob-card"><h3>随机不是随便</h3><p>每次结果不确定，但大量重复时会出现统计规律；这正是下一节「概率」要研究的内容。</p></div>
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
      在一定条件下，<b>必然事件</b>一定发生，<b>不可能事件</b>一定不发生，二者统称<b>确定性事件</b>；<b>随机事件</b>可能发生也可能不发生。随机事件发生的<b>可能性有大有小</b>，不能因为某一次结果就否定随机性。
      <p class="transfer"><b>最容易丢分：</b>把「可能性小」说成「不可能」；把「随机」理解成「没有规律」；忽略事件成立的条件。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年概率解答题固定在两步事件的列表或树状图，但选择题、填空题也常以「下列事件是随机事件」开头。先把三类事件分清，后面的 P(A)＝m/n 才不会用错前提。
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
  <h2>教师模式 · 34.1.1 随机事件</h2>
  <p>2024 人教版九下第三十四章 34.1.1（p98–101）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>理解必然事件、不可能事件、随机事件的概念，能按「结果是否确定」分类；知道随机事件发生的可能性有大有小。</p>

  <h3>3 分钟开场</h3>
  <p>先问「明天长春会下雨吗」，再问「太阳明天会从东方升起吗」「掷一枚骰子会出现 7 点吗」。三个问题分别对应随机、必然、不可能，让学生自己说出「事先能不能确定」。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>必然事件：在一定条件下，一定发生。</li>
    <li>不可能事件：在一定条件下，一定不发生。</li>
    <li>确定性事件：必然事件与不可能事件。</li>
    <li>随机事件：在一定条件下，可能发生也可能不发生。</li>
    <li>随机事件的可能性有大小：3 红 1 白，摸到红球的可能性更大。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「摸到红球的可能性大」说成「一定摸到红球」，也常把「随机」理解成「随便、没有规律」。课堂上用固定序列摸 12 次，让学生看到红白都会出现，但红球总体更多；同时强调这只是一次记录，不能凭一次结果下结论。</p>

  <h3>易错点</h3>
  <ol>
    <li>把「可能性小」等同于「不可能」。</li>
    <li>把「随机事件」等同于「没有规律」。</li>
    <li>忽略事件成立的条件，如「标准大气压下」。</li>
    <li>把必然事件与随机事件统称为确定性事件。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年概率解答题固定在两步事件，但事件分类是选择题、填空题的常见起点。先判断「是否等可能、是否随机」，再决定能不能用古典概型公式。</p>

  <h3>课后 1 题</h3>
  <p>袋中 3 红 1 白，任意摸一个。摸到红球是什么事件？摸到白球是什么事件？答：都是随机事件；摸到红球的可能性更大。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PROB_JS + r"""
(function () {
  "use strict";
  var cards = document.querySelectorAll("#eventGrid .event-card");
  var names = ["必然事件", "不可能事件", "随机事件"];
  cards.forEach(function (card) {
    var ans = card.getAttribute("data-ans");
    var btns = card.querySelectorAll(".ev-btns button");
    var fb = card.querySelector(".ev-fb");
    btns.forEach(function (b, i) {
      b.addEventListener("click", function () {
        if (card.dataset.done) return;
        card.dataset.done = "1";
        btns.forEach(function (x) {
          x.classList.add("is-locked");
          if (names[i] === "必然事件" && ans === "必然") x.classList.add("is-ok");
          if (names[i] === "不可能事件" && ans === "不可能") x.classList.add("is-ok");
          if (names[i] === "随机事件" && ans === "随机") x.classList.add("is-ok");
        });
        if (names[i] !== ans) b.classList.add("is-bad");
        fb.classList.add("is-open");
      });
    });
  });
})();

(function () {
  "use strict";
  var colors = ["红", "红", "红", "白"];
  var labels = ["红1", "红2", "红3", "白"];
  var seq = P.seq(340101, 12).map(function (x) { return Math.floor(x * 4); });
  var idx = 0, red = 0, white = 0;
  var line = C6.$("drawLine");
  var out = C6.$("drawReadout");
  var cnt = C6.$("drawCount");
  var btn = C6.$("drawBtn");

  function render() {
    cnt.textContent = "第 " + idx + " / 12 次";
    if (idx === 0) {
      out.innerHTML = "<b>袋中 3 红 1 白，摸后放回。</b><small>点「摸一次」开始记录；重置后从同一条固定序列重新开始。</small>";
    } else {
      var k = seq[idx - 1];
      out.innerHTML = "<b>第 " + idx + " 次：摸到" + colors[k] + "球。</b><small>累计：红 " + red + " 次，白 " + white + " 次；每次摸后都放回，袋中仍是 3 红 1 白。</small>";
    }
    btn.disabled = idx >= 12;
  }

  btn.addEventListener("click", function () {
    if (idx >= 12) return;
    var k = seq[idx];
    var b = document.createElement("span");
    b.className = "pball pball--sm pball--" + (k === 3 ? "white" : "red");
    b.textContent = labels[k].slice(0, 1);
    line.appendChild(b);
    if (k === 3) white += 1; else red += 1;
    idx += 1;
    render();
  });

  C6.$("drawReset").addEventListener("click", function () {
    idx = 0; red = 0; white = 0;
    while (line.firstChild) line.removeChild(line.firstChild);
    render();
  });

  render();
})();
"""

MIS = mis_block([
    ("把「可能性小」当成「不可能」", "可能性小仍然是随机事件，仍可能发生；<b>不可能事件</b>是在该条件下一定不发生，例如「只装红球的袋中摸出白球」。"),
    ("把「随机」理解成「随便」", "随机事件每次结果不确定，但大量重复时有<b>统计规律</b>；3 红 1 白时摸到红球的可能性更大，并不是红白各半。"),
    ("忽略事件成立的条件", "「水加热到 100℃ 沸腾」必须加上<b>标准大气压</b>；条件改变，事件类型可能改变。"),
    ("把必然事件与随机事件混为一类", "必然事件与不可能事件统称<b>确定性事件</b>；随机事件是另一类，可能发生也可能不发生。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
