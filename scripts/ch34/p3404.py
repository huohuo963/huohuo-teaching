# -*- coding: utf-8 -*-
"""34.2.2 用树状图法求概率：抛硬币三次，逐层生成 2→4→8。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _prob import PROB_CSS, PROB_JS

TITLE = "用树状图法求概率"
SUBTITLE = "三步事件一层一层画树状图：每层分支数相乘就是总结果数，再数目标路径。"
GOAL = "抛一枚均匀硬币三次，点「长下一层」逐层生成 2、4、8 条路径；高亮恰好两次正面的 3 条路径，得 P＝3/8。对应课本 p112–116。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PROB_CSS

_QUIZ = [
    {
        "stem": "抛一枚均匀硬币三次，所有等可能结果共有（　）",
        "opts": [("8 种", True), ("6 种", False), ("3 种", False), ("9 种", False)],
        "fb": "每次 2 种结果，三次共有 2×2×2＝8 种。",
    },
    {
        "stem": "抛一枚均匀硬币三次，恰好两次正面的概率是（　）",
        "opts": [("3/8", True), ("1/2", False), ("1/4", False), ("5/8", False)],
        "fb": "8 种结果中，恰好两次正面的有正正反、正反正、反正正 3 种，所以 P＝3/8。",
    },
    {
        "stem": "画三次抛硬币的树状图，第一、二、三层分支数依次是（　）",
        "opts": [("2、4、8", True), ("2、3、4", False), ("3、6、9", False), ("1、2、3", False)],
        "fb": "每层每个节点都分出 2 支，所以第一层 2 支，第二层 4 支，第三层 8 支。",
    },
    {
        "stem": "抛一枚均匀硬币三次，三次都是正面的概率是（　）",
        "opts": [("1/8", True), ("1/4", False), ("1/2", False), ("3/8", False)],
        "fb": "8 种结果中只有「正正正」1 种，所以 P＝1/8。",
    },
    {
        "stem": "抛一枚均匀硬币三次，至少有一次正面的概率是（　）",
        "opts": [("7/8", True), ("1/8", False), ("1/2", False), ("3/8", False)],
        "fb": "只有「反反反」1 种没有正面，所以至少一次正面有 8－1＝7 种，P＝7/8。",
    },
]

SECTION_01 = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>抛硬币三次：一层一层长出来</h2></div>
    <p class="sec-sub">初始只有「开始」。点「长下一层」，依次生成 2、4、8 条路径；最后高亮恰好两次正面的路径。</p>
    <div class="card">
      <div class="tree-wrap"><svg id="treeStage" viewBox="0 0 720 480" role="img" aria-label="抛硬币三次的树状图"></svg></div>
      <p class="scrollhint">手机上可左右滑动查看完整树状图。</p>
      <div class="readout" id="treeReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="treeNext">长下一层</button>
        <button class="btn" type="button" id="treeReset">重来</button>
        <span class="step-count" id="treeCount">第 0 / 3 层</span>
      </div>
      <p class="cnote"><b>依据：</b>硬币均匀，每一支「正」「反」的可能性都是 1/2；每层分支数乘起来，2×2×2＝8，才是总结果数。</p>
    </div>
  </section>
"""

SECTION_02 = r"""
  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>八个结果逐个看</h2></div>
    <table class="prob-table">
      <thead><tr><th>结果</th><th>正面次数</th><th>是否恰好两次</th><th>结果</th><th>正面次数</th><th>是否恰好两次</th></tr></thead>
      <tbody>
        <tr><td>正正正</td><td>3</td><td>否</td><td>反正正</td><td>2</td><td class="is-same">是</td></tr>
        <tr><td>正正反</td><td>2</td><td class="is-same">是</td><td>反正反</td><td>1</td><td>否</td></tr>
        <tr><td>正反正</td><td>2</td><td class="is-same">是</td><td>反反正</td><td>1</td><td>否</td></tr>
        <tr><td>正反反</td><td>1</td><td>否</td><td>反反反</td><td>0</td><td>否</td></tr>
      </tbody>
    </table>
    <p class="cnote"><b>数路径：</b>恰好两次正面有 3 条，总路径 8 条，所以 P＝3/8。树状图的每一条从「开始」到叶子的路径，就是一种等可能结果。</p>
  </section>
"""

SECTION_03 = r"""
  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>列表还是树状图？</h2></div>
    <div class="prob-grid">
      <div class="prob-card"><h3>两步事件</h3><p>摸两次、抽两张、掷两次骰子，优先用列表法：行、列各是一个步骤，格子就是结果。</p></div>
      <div class="prob-card"><h3>三步及以上</h3><p>抛三次硬币、抽三次签，用树状图更清楚；每层分支数相乘，避免漏路径。</p></div>
      <div class="prob-card"><h3>共同要求</h3><p>每种结果必须等可能；路径不能重复、不能遗漏；目标路径要逐条数，不能凭感觉。</p></div>
      <div class="prob-card"><h3>检查分母</h3><p>树状图最后一层的叶子数就是总结果数；如果每层分支数对不上，分母一定错。</p></div>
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
      树状图按步骤一层一层展开：每层分支数相乘，就是所有等可能结果数；从「开始」到叶子的每一条路径，就是一种结果。抛硬币三次共 <b>2×2×2＝8</b> 条路径，恰好两次正面有 <b>3</b> 条，所以 <b>P＝3/8</b>。
      <p class="transfer"><b>最容易丢分：</b>漏掉某条路径；每层分支数写错；把「恰好两次」数成「至少两次」；目标路径重复计数。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年概率解答题以两步事件为主，列表法足够；但题目一旦出现三次操作、三个选项或三层分类，树状图更稳。2025 年两车三出口仍是两步 3×3，先判断步数再选方法。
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
  <h2>教师模式 · 34.2.2 用树状图法求概率</h2>
  <p>2024 人教版九下第三十四章 34.2.2（p112–116）。核对日期 2026-12-04。</p>

  <h3>本节目标</h3>
  <p>会用树状图不重不漏地列出三步事件的所有等可能结果；知道每层分支数相乘等于总结果数；会数目标路径并计算概率。</p>

  <h3>3 分钟开场</h3>
  <p>先抛一次硬币，问「几种结果」；再抛第二次，问「现在几种」；第三次问「为什么是 8 不是 6」。让学生看到每层都乘 2，而不是把 2＋2＋2。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>树状图：从「开始」出发，每一步分出若干支。</li>
    <li>抛硬币三次：2→4→8，总结果 8 种。</li>
    <li>恰好两次正面：正正反、正反正、反正正，共 3 种。</li>
    <li>P(恰好两次正面)＝3/8。</li>
    <li>每层分支数相乘，等于最后一层叶子数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把「每层 2 种」理解成「三层共 2＋2＋2＝6 种」，或者数目标路径时漏掉「反正正」。课堂上让学生用手指从根走到每个叶子，边走边报序列，确保 8 条都走到。</p>

  <h3>易错点</h3>
  <ol>
    <li>把分支数相加，而不是相乘。</li>
    <li>漏掉某条路径，分母写成 6 或 7。</li>
    <li>把「恰好两次」与「至少两次」混淆。</li>
    <li>目标路径重复计数。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春近五年概率解答题以两步事件为主，但三步事件一旦出现，树状图比列表更清楚。2021 年三球有放回、2025 年两车三出口，都可以先用「每步几种」判断总结果数。</p>

  <h3>课后 1 题</h3>
  <p>抛一枚均匀硬币三次，求恰好两次正面、至少一次正面的概率。答：恰好两次 3/8；至少一次 7/8。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PROB_JS + r"""
(function () {
  "use strict";
  var svg = C6.$("treeStage");
  if (!svg) return;
  var X = [70, 240, 430, 620];
  var leafY = [];
  var i;
  for (i = 0; i < 8; i++) leafY.push(42 + i * 55);

  /* 叶子序列：1 表示正，0 表示反；i 的三位二进制从高到低。 */
  function bits(i) { return [(i >> 2) & 1, (i >> 1) & 1, i & 1]; }
  function seqText(i) {
    return bits(i).map(function (b) { return b ? "正" : "反"; }).join("");
  }

  var groups = [], edgePath = [], leafNodes = [];
  for (i = 0; i <= 3; i++) groups.push(C6.svg("g", { opacity: "0" }, svg));

  function line(g, a, b) {
    return C6.svg("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], class: "tree-edge" }, g);
  }
  function node(g, p, text, cls, r) {
    var c = C6.svg("circle", { cx: p[0], cy: p[1], r: r || 18, class: "tree-node " + (cls || "") }, g);
    var t = C6.svg("text", { x: p[0], y: p[1], class: "tree-label " + (cls || "") }, g);
    t.textContent = text;
    return { c: c, t: t };
  }

  var root = [X[0], 235];
  node(groups[0], root, "开始", "", 22);
  groups[0].setAttribute("opacity", "1");
  var hint = C6.svg("text", { x: 370, y: 243, class: "tree-hint" }, groups[0]);
  hint.textContent = "点「长下一层」，看每步分出几支";

  var l1 = [root, [X[1], 125], [X[1], 345]];
  var l2 = [], l3 = [];
  for (i = 0; i < 4; i++) l2.push([X[2], (leafY[i * 2] + leafY[i * 2 + 1]) / 2]);
  for (i = 0; i < 8; i++) l3.push([X[3], leafY[i]]);

  var e1 = [], e2 = [], e3 = [];
  for (i = 0; i < 2; i++) {
    e1.push(line(groups[1], l1[0], l1[i + 1]));
    node(groups[1], l1[i + 1], i === 0 ? "反" : "正", "", 20);
  }
  for (i = 0; i < 4; i++) {
    var parent = l1[Math.floor(i / 2) + 1];
    e2.push(line(groups[2], parent, l2[i]));
    node(groups[2], l2[i], ((i >> 1) & 1 ? "正" : "反") + (i & 1 ? "正" : "反"), "", 21);
  }
  for (i = 0; i < 8; i++) {
    var p2 = l2[Math.floor(i / 2)];
    e3.push(line(groups[3], p2, l3[i]));
    leafNodes.push(node(groups[3], l3[i], seqText(i), "", 24));
  }

  /* 每条叶子的三段路径，最后高亮 3 条“恰好两次正面”。 */
  edgePath = [];
  for (i = 0; i < 8; i++) {
    edgePath.push([e1[Math.floor(i / 4)], e2[Math.floor(i / 2)], e3[i]]);
  }

  var stage = 0, MAX = 3;
  var out = C6.$("treeReadout"), cnt = C6.$("treeCount"), next = C6.$("treeNext");

  function clearOk() {
    edgePath.forEach(function (list) {
      list.forEach(function (e) { e.classList.remove("is-ok"); });
    });
    leafNodes.forEach(function (n) {
      n.c.classList.remove("is-ok");
      n.t.classList.remove("is-ok");
    });
  }

  function render() {
    var g;
    for (g = 0; g <= 3; g++) groups[g].setAttribute("opacity", g <= stage ? "1" : "0");
    hint.setAttribute("opacity", stage === 0 ? "1" : "0");
    clearOk();
    if (stage === 0) {
      out.innerHTML = "<b>初始只有「开始」。</b><small>点「长下一层」，看每一步分出几支。</small>";
      cnt.textContent = "第 0 / 3 层";
    } else if (stage === 1) {
      out.innerHTML = "<b>第 1 层：2 支（正、反）。</b><small>每支的可能性都是 1/2；现在有 2 条路径。</small>";
      cnt.textContent = "第 1 / 3 层";
    } else if (stage === 2) {
      out.innerHTML = "<b>第 2 层：4 支。</b><small>2×2＝4 条路径；每个节点仍分出正、反两支。</small>";
      cnt.textContent = "第 2 / 3 层";
    } else {
      out.innerHTML = "<b>第 3 层：8 支；恰好两次正面有 3 支。</b><small>总结果 2×2×2＝8，目标 3 条：正正反、正反正、反正正，所以 P＝3/8。</small>";
      cnt.textContent = "第 3 / 3 层";
      for (i = 0; i < 8; i++) {
        var h = bits(i)[0] + bits(i)[1] + bits(i)[2];
        if (h === 2) {
          leafNodes[i].c.classList.add("is-ok");
          leafNodes[i].t.classList.add("is-ok");
          edgePath[i].forEach(function (e) { e.classList.add("is-ok"); });
        }
      }
    }
    next.disabled = stage >= MAX;
  }

  next.addEventListener("click", function () { if (stage < MAX) stage += 1; render(); });
  C6.$("treeReset").addEventListener("click", function () { stage = 0; render(); });
  render();
})();
"""

MIS = mis_block([
    ("把分支数相加", "每层每个节点都分出 2 支，三层是 2×2×2＝8，不是 2＋2＋2＝6。"),
    ("漏掉某条路径", "树状图要从「开始」沿每条边走到叶子，8 条路径都要数到；漏一条，分母就错。"),
    ("「恰好两次」与「至少两次」混淆", "恰好两次只有正正反、正反正、反正正 3 种；至少两次还包括正正正，共 4 种。"),
    ("目标路径重复计数", "每条路径只算一次；同一序列从不同分支重复数，会把分子数大。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
