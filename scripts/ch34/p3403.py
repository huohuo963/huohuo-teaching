# -*- coding: utf-8 -*-
"""34.2.1 用列表法求概率：有放回 9 种、不放回 6 种，逐行生成。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _prob import PROB_CSS, PROB_JS

TITLE = "用列表法求概率"
SUBTITLE = "两步事件先把所有等可能结果排成表格，再数目标结果；有放回与不放回，分母不同。"
GOAL = "用 2 红 1 白摸两次，逐行生成 3×3 表格：有放回共 9 种，同色 5 种、不同色 4 种；不放回划掉对角线，共 6 种，同色 2 种、不同色 4 种。对应课本 p109–111。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PROB_CSS

_QUIZ = [
    {
        "stem": "袋中 2 红 1 白，有放回摸两次，所有等可能结果共有（　）",
        "opts": [("9 种", True), ("6 种", False), ("3 种", False), ("8 种", False)],
        "fb": "第一次 3 种，放回后第二次仍有 3 种，所以共有 3×3＝9 种。",
    },
    {
        "stem": "袋中 2 红 1 白，有放回摸两次，两次同色的概率是（　）",
        "opts": [("5/9", True), ("4/9", False), ("1/3", False), ("2/3", False)],
        "fb": "9 种结果中，同色有（红1,红1）（红1,红2）（红2,红1）（红2,红2）（白,白）共 5 种，所以 P＝5/9。",
    },
    {
        "stem": "袋中 2 红 1 白，不放回摸两次，所有等可能结果共有（　）",
        "opts": [("6 种", True), ("9 种", False), ("3 种", False), ("12 种", False)],
        "fb": "第一次 3 种，第二次不能取同一个球，只剩 2 种，所以共有 3×2＝6 种。",
    },
    {
        "stem": "袋中 2 红 1 白，不放回摸两次，两次不同色的概率是（　）",
        "opts": [("2/3", True), ("1/3", False), ("4/9", False), ("5/9", False)],
        "fb": "6 种结果中，不同色有 4 种，所以 P＝4/6＝2/3；同色只有（红1,红2）（红2,红1）2 种，P＝1/3。",
    },
    {
        "stem": "不放回摸两次时，下列哪个结果不可能出现（　）",
        "opts": [("（红1,红1）", True), ("（红1,红2）", False), ("（红1,白）", False), ("（白,红2）", False)],
        "fb": "不放回时第一次摸出的球不再放回，第二次不能还是同一个球，所以（红1,红1）不可能。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>有放回：3×3＝9 种</h2></div>
    <p class="sec-sub">袋中 2 红 1 白，摸后放回。点「填下一行」，一次只生成一行，别一次看完。</p>
    <div class="card">
      <div class="bag-row">
        <span class="pball pball--red">红1</span><span class="pball pball--red">红2</span>
        <span class="pball pball--white">白</span><span class="cnote" style="margin:0">摸后放回，第二次仍是 3 个球</span>
      </div>
      <table class="prob-table prob-table--list" aria-label="有放回摸两次的列表">
        <thead><tr><th>第1次＼第2次</th><th>红1</th><th>红2</th><th>白</th></tr></thead>
        <tbody id="repBody"></tbody>
      </table>
      <div class="readout" id="repReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="repNext">填下一行</button>
        <button class="btn" type="button" id="repReset">重来</button>
        <span class="step-count" id="repCount">已填 0 / 3 行</span>
      </div>
      <p class="cnote"><b>读表：</b>（红1,红2）表示第一次红1、第二次红2，和（红2,红1）是两种不同结果；有放回时（红1,红1）也可能出现。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>不放回：划掉对角线，只剩 6 种</h2></div>
    <p class="sec-sub">同样 2 红 1 白，摸后不放回。逐行生成，对角线上的「同球两次」不可能出现。</p>
    <div class="card">
      <div class="bag-row">
        <span class="pball pball--red">红1</span><span class="pball pball--red">红2</span>
        <span class="pball pball--white">白</span><span class="cnote" style="margin:0">摸后不放回，第二次只剩 2 个球</span>
      </div>
      <table class="prob-table prob-table--list" aria-label="不放回摸两次的列表">
        <thead><tr><th>第1次＼第2次</th><th>红1</th><th>红2</th><th>白</th></tr></thead>
        <tbody id="noRepBody"></tbody>
      </table>
      <div class="readout" id="noRepReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="noRepNext">填下一行</button>
        <button class="btn" type="button" id="noRepReset">重来</button>
        <span class="step-count" id="noRepCount">已填 0 / 3 行</span>
      </div>
      <p class="cnote"><b>依据：</b>不放回时第二次不能取第一次取走的球，所以总结果从 3×3 变成 3×2＝6；对角线三个格子画「—」。</p>
    </div>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>一张表看清「放回」与「不放回」</h2></div>
    <table class="prob-table">
      <thead><tr><th>对比项</th><th>有放回</th><th>不放回</th></tr></thead>
      <tbody>
        <tr><td>第二次可取数</td><td>3 个</td><td>2 个</td></tr>
        <tr><td>总结果数</td><td>3×3＝9</td><td>3×2＝6</td></tr>
        <tr><td>两次同色</td><td>5 种，P＝5/9</td><td>2 种，P＝1/3</td></tr>
        <tr><td>两次不同色</td><td>4 种，P＝4/9</td><td>4 种，P＝2/3</td></tr>
      </tbody>
    </table>
    <p class="cnote"><b>先判断：</b>题目写「放回」「搅匀后再摸」是有放回；写「不放回」「摸后不再放回」是不放回。分母不同，概率就不同。</p>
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
      列表法把两步事件的所有等可能结果按「第一次 × 第二次」排成表格：<b>有放回</b>时两次都有 3 种，共 9 种；<b>不放回</b>时第二次只剩 2 种，共 6 种。数清总结果数 n 和目标结果数 m，再写 <b>P(A)＝m/n</b>。
      <p class="transfer"><b>最容易丢分：</b>不看「放回/不放回」就写分母；把有序对当成无序；漏数或重复数目标结果。</p>
      <div class="exam">
        <b>长春落点：</b>2021 年 1、2、3 三球有放回，P(小明胜)＝1/3；2023、2024 年两红一绿有放回，P(颜色不同)＝4/9；2025 年两车三出口，P(同出口)＝1/3。都是先列表、再数数。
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
  <h2>教师模式 · 34.2.1 用列表法求概率</h2>
  <p>2024 人教版九下第三十四章 34.2.1（p109–111）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>会用列表法不重不漏地列出两步事件的所有等可能结果；能根据「有放回/不放回」确定分母；会数目标结果并计算概率。</p>

  <h3>3 分钟开场</h3>
  <p>袋中 2 红 1 白，摸两次。先问「第一次有几种」，再问「放回后第二次有几种」「不放回第二次有几种」。让学生先说出 9 和 6，再动手列表。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>列表：行是第一次，列是第二次，格内写有序对。</li>
    <li>有放回：3×3＝9 种，对角线也可能出现。</li>
    <li>不放回：3×2＝6 种，对角线画「—」。</li>
    <li>同色 5 种（有放回）或 2 种（不放回）。</li>
    <li>P(A)＝目标结果数÷总结果数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把（红1,红2）和（红2,红1）当成同一种，导致分母变小；也常忽略「不放回」导致分母仍写 9。课堂上让学生用手指沿着行、列各读一遍，确认每个格子是一种有序结果。</p>

  <h3>易错点</h3>
  <ol>
    <li>不看放回条件，分母写错。</li>
    <li>把有序对当无序，漏掉一半结果。</li>
    <li>不放回时仍保留对角线。</li>
    <li>目标结果数与总结果数颠倒。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年概率解答题都是两步事件，列表法是最稳的写法。2023、2024 年「两红一绿、有放回、颜色不同」答案为 4/9；课堂上把 9 个格子逐个标出同色/不同色，比背答案有效。</p>

  <h3>课后 1 题</h3>
  <p>袋中 2 红 1 白，不放回摸两次，求两次同色、不同色的概率。答：共 6 种，同色 2 种 P＝1/3，不同色 4 种 P＝2/3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PROB_JS + r"""
(function () {
  "use strict";
  var balls = [{ key: "红1", kind: "red" }, { key: "红2", kind: "red" }, { key: "白", kind: "white" }];

  function buildBody(body, replace) {
    var r, c, tr, td;
    for (r = 0; r < 3; r++) {
      tr = document.createElement("tr");
      var th = document.createElement("th");
      th.textContent = balls[r].key;
      tr.appendChild(th);
      for (c = 0; c < 3; c++) {
        td = document.createElement("td");
        td.className = "is-empty";
        td.textContent = "·";
        tr.appendChild(td);
      }
      body.appendChild(tr);
    }
    return body;
  }

  function fillRow(body, r, replace) {
    var tr = body.children[r];
    var c, td, same;
    tr.classList.add("is-row-hot");
    for (c = 0; c < 3; c++) {
      td = tr.children[c + 1];
      if (!replace && r === c) {
        td.className = "is-na";
        td.textContent = "—";
        continue;
      }
      same = balls[r].kind === balls[c].kind;
      td.className = same ? "is-same" : "is-diff";
      td.textContent = "（" + balls[r].key + "," + balls[c].key + "）";
    }
  }

  function makeList(bodyId, nextId, resetId, countId, outId, replace) {
    var body = C6.$(bodyId), next = C6.$(nextId), reset = C6.$(resetId);
    var cnt = C6.$(countId), out = C6.$(outId);
    var row = 0;
    function render() {
      cnt.textContent = "已填 " + row + " / 3 行";
      next.disabled = row >= 3;
      if (row === 0) {
        out.innerHTML = replace
          ? "<b>有放回：第二次仍有 3 种。</b><small>点「填下一行」，一行一行生成；总结果数会是 3×3＝9。</small>"
          : "<b>不放回：第二次只剩 2 种。</b><small>点「填下一行」，对角线会画「—」；总结果数会是 3×2＝6。</small>";
      } else if (row < 3) {
        out.innerHTML = "<b>已填 " + row + " 行，当前 " + (replace ? row * 3 : row * 3 - row) + " 种结果。</b><small>继续填完，再数同色与不同色。</small>";
      } else if (replace) {
        out.innerHTML = "<b>共 9 种：同色 5 种，不同色 4 种。</b><small>P(同色)＝5/9，P(不同色)＝4/9；对角线也可以出现。</small>";
      } else {
        out.innerHTML = "<b>共 6 种：同色 2 种，不同色 4 种。</b><small>P(同色)＝2/6＝1/3，P(不同色)＝4/6＝2/3；对角线不可能。</small>";
      }
    }
    next.addEventListener("click", function () {
      if (row >= 3) return;
      fillRow(body, row, replace);
      row += 1;
      render();
    });
    reset.addEventListener("click", function () {
      row = 0;
      while (body.firstChild) body.removeChild(body.firstChild);
      buildBody(body, replace);
      render();
    });
    buildBody(body, replace);
    render();
  }

  makeList("repBody", "repNext", "repReset", "repCount", "repReadout", true);
  makeList("noRepBody", "noRepNext", "noRepReset", "noRepCount", "noRepReadout", false);
})();
"""

MIS = mis_block([
    ("不看「放回/不放回」就写分母", "有放回第二次仍有 3 种，共 9 种；不放回第二次只剩 2 种，共 6 种。分母先由放回条件决定。"),
    ("把有序对当成无序", "（红1,红2）与（红2,红1）是两种不同结果；列表时行、列都要读，不能只数一半。"),
    ("不放回时仍保留对角线", "不放回时同一个球不能取两次，（红1,红1）（红2,红2）（白,白）都不可能，要画「—」。"),
    ("目标结果数与总结果数颠倒", "总结果数 n 作分母，目标结果数 m 作分子；如 P(不同色)＝4/9，不是 9/4。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
