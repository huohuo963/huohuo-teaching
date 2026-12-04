# -*- coding: utf-8 -*-
from _trig import frac, rad

TITLE = "正弦 sin A"
SUBTITLE = "在直角三角形里，∠A 的对边与斜边的比叫 sin A；三角形放大缩小，这个比不变。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>先看：三角形变大变小，比值不变</h2></div>
  <p class="sec-sub">拖动 B 点，3-4-5 三角形整体放大或缩小；对边与斜边始终是 3∶5。</p>
  <div class="stage sim-stage"><svg id="sinScaleStage" viewBox="0 0 680 380" role="img" aria-label="拖动 B 点放大缩小直角三角形"></svg></div>
  <p class="trig-readout" id="sinScaleRead"></p>
  <div class="trig-legend"><span><i></i>当前三角形</span><span><i class="soft"></i>1 倍原图</span></div>
  <p class="note" id="sinScaleNote"></p>
  <div class="conclusion">三边同乘同一个数，两个三角形相似；<b>对边∶斜边</b>始终是 3∶5，所以 sin A 与三角形大小无关。</div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>正弦的定义：对边 ÷ 斜边</h2></div>
  <p class="sec-sub">在 Rt△ABC 中，∠C＝90°，∠A 的对边是 BC，斜边是 AB。</p>
  <div class="stage sim-stage"><svg id="sinDefStage" viewBox="0 0 680 330" role="img" aria-label="Rt△ABC 中角 A 的对边与斜边"></svg></div>
  <div class="trig-formula">
    <div class="line"><b>sin A</b> ＝ %s ＝ %s ＝ 0.6</div>
    <div class="line">sin A 是一个<b>比值</b>，没有单位，也不是某一条边。</div>
  </div>
  <p class="note">换一个大小不同、但 ∠A 相同的直角三角形，BC 与 AB 会按同一倍数变化，比值仍然是 3/5。</p>
  <div class="trig-legend"><span><i></i>对边 BC＝3</span><span><i class="alt"></i>邻边 AC＝4</span><span><i class="soft"></i>斜边 AB＝5</span></div>
</section>
""" % (frac("BC", "AB"), frac("3", "5"))

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>按四步写出 sin A</h2></div>
  <p class="sec-sub">每一步只做一件事，依据写在下面。以 BC＝6、AB＝10 为例。</p>
  <div class="sim-steps" id="sinSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>先找直角，确定斜边</b><p>∠C＝90°，所以 AB 是斜边。</p><div class="basis">依据：直角所对的边是斜边。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>找 ∠A 的对边</b><p>从 A 出发不经过 C 的那条边是 BC，所以 BC 是 ∠A 的对边。</p><div class="basis">依据：一个角的对边，就是它对面的那条边。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>写定义式</b><p>sin A＝对边/斜边＝BC/AB。</p><div class="basis">依据：正弦的定义。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>代入并约分</b><p>BC＝6，AB＝10，sin A＝6/10＝3/5＝0.6。</p><div class="basis">依据：分子分母同除以 2，比值不变。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="sinNext" type="button">下一步</button><span class="hint" id="sinCount">第 1 / 4 步</span></div>
</section>
"""

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>三个常见错误，先挡住</h2></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：sin A＝BC。</b> sin A 是一个比，必须写成 BC/AB；只写一条边，等于把“比”丢了。</div>
    <div class="item"><b>错误 2：把 AC 当成对边。</b> 对边只看 ∠A 的对面，不看图形横竖；∠A 的对边是 BC。</div>
    <div class="item"><b>错误 3：把直角边当斜边。</b> 斜边是直角所对的 AB，也是三条边里最长的一条。</div>
  </div>
</section>
"""

GOAL = "先拖相似三角形看比值不变，再认对边与斜边，按四步写出 sin A。对应课本 p42–44。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：sin A 只跟角 A 有关</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>定义</h3><p>在 Rt△ABC 中，∠C＝90°，sin A＝BC/AB，即对边比斜边。</p></div>
    <div class="sim-card"><h3>为什么与大小无关</h3><p>三边同乘一个数，两个三角形相似，对应边的比不变，所以 sin A 不变。</p></div>
    <div class="sim-card"><h3>认边顺序</h3><p>先找直角定斜边，再找 ∠A 的对边，最后写“对边/斜边”。</p></div>
  </div>
  <div class="sim-tip">易错：sin A 不是边，也不是角度；它是一个没有单位的比值，范围在 0 与 1 之间。写答案时先写比，再算小数。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>第一屏不要先给定义，先让学生拖 B 点：边长 3、4、5 变成 6、8、10，sin A 的读数仍是 0.60。学生自己说出“边长变了，比值没变”，再给定义。</p>
  <p>认对边时把三角形转一转：对边不是“竖着的那条”，而是 ∠A 对面的那条。可以让同桌互相指，指错就回到“从 A 出发不经过 C”的判断法。</p>
  <p>长春落点：2021 年第 5 题、2022 年选择题、2023 年彩旗绳、2024 年第 6 题、2025 年第 5 题，都在实际情境里直接考“对边/斜边”的列式。本页把定义和认边打牢，后面解直角三角形才不会把 sin 和边混在一起。</p>
</div>
"""

QUIZ = [
    ("在 Rt△ABC 中，∠C＝90°，BC＝6，AB＝10，则 sin A 等于（　）", ["3/5", "4/5", "5/3", "6"], 0,
     "sin A＝对边/斜边＝BC/AB＝6/10＝3/5。"),
    ("在 Rt△ABC 中，∠C＝90°，AC＝4，BC＝3，则 sin A 等于（　）", ["4/5", "3/5", "3/4", "4/3"], 1,
     "∠A 的对边是 BC＝3，斜边 AB＝5，所以 sin A＝3/5。"),
    ("把 3-4-5 直角三角形三边都扩大到原来的 2 倍，sin A（　）", ["变为 2 倍", "变为 1/2", "不变", "变为 4 倍"], 2,
     "三边同乘 2，对应边成比例，sin A＝6/10 仍等于 3/5，所以不变。"),
    ("sin A 表示的是（　）", ["∠A 的对边", "∠A 的对边与斜边的比", "∠A 的邻边与斜边的比", "∠A 的度数"], 1,
     "正弦的定义：sin A＝∠A 的对边/斜边。"),
    ("在 Rt△ABC 中，∠C＝90°，AB＝10，sin A＝0.6，则 BC 等于（　）", ["4", "6", "8", "10"], 1,
     "sin A＝BC/AB，所以 BC＝AB·sin A＝10×0.6＝6。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">锐角三角函数 · 2024 人教版 · 九下第 32 章</div>
    <h1>正弦 sin A</h1>
    <p class="lead">五屏：<b>拖相似三角形</b>、<b>正弦定义</b>、<b>四步写法</b>、<b>三个易错</b>、<b>当堂检测</b>。</p>
    <div class="chips"><span class="chip">对边 ÷ 斜边</span><span class="chip">比值不变</span><span class="chip">3-4-5</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">__GOAL__</div>
  </header>
  __SECTIONS__
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM, T = window.TRIG;
  var stage = document.getElementById("sinScaleStage");
  var read = document.getElementById("sinScaleRead");
  var note = document.getElementById("sinScaleNote");
  var A = [80, 330], U = 30;
  var art = S.el("g", {}, stage);
  var hit = S.handle(stage, 200, 240, 1);

  function draw(s) {
    art.innerHTML = "";
    var C = [A[0] + 4 * U * s, A[1]];
    var B = [C[0], A[1] - 3 * U * s];
    S.tri(art, [A, [A[0] + 4 * U, A[1] - 3 * U], [A[0] + 4 * U, A[1]]], "trig-ghost");
    S.txt(art, 222, 315, "1 倍", "sim-arc-txt");
    S.tri(art, [A, B, C], "sim-tri--soft");
    S.right(art, C, A, B, 14);
    S.arc(art, A, B, C, 38, "A");
    S.txt(art, A[0] - 14, A[1] + 20, "A", "sim-vertex", "end");
    S.txt(art, B[0] + 14, B[1] - 4, "B", "sim-vertex", "start");
    S.txt(art, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(art, A, B, String(5 * s), "sim-side--big", -18);
    S.side(art, B, C, String(3 * s), "sim-side--big", -16);
    S.side(art, A, C, String(4 * s), "sim-side--big", 18);
    S.dot(art, B[0], B[1], "sim-dot");
    hit.setAttribute("cx", B[0]);
    hit.setAttribute("cy", B[1]);
    read.innerHTML = "对边 BC＝" + (3 * s) + "，斜边 AB＝" + (5 * s) + "。<br><b>sin A＝</b>" +
      T.frac(3 * s, 5 * s) + "＝" + T.frac(3, 5) + "＝0.60";
    note.textContent = s === 1
      ? "当前就是 1 倍原图：对边 3、斜边 5，sin A＝3/5。继续把 B 点往外拖，三角形会整体放大。"
      : "三边都乘 " + s + "：对边 " + (3 * s) + "、斜边 " + (5 * s) + "。两个三角形相似，比值仍是 3/5。";
  }
  S.drag(stage, hit, function (x, y) {
    var d = Math.sqrt((x - A[0]) * (x - A[0]) + (y - A[1]) * (y - A[1]));
    var s = Math.round(d / (5 * U));
    s = Math.max(1, Math.min(3, s));
    draw(s);
  });
  draw(2);

  var def = document.getElementById("sinDefStage");
  (function drawDef() {
    var g = S.el("g", {}, def);
    var A2 = [80, 300], C2 = [240, 300], B2 = [240, 180];
    S.tri(g, [A2, B2, C2], "sim-tri--soft");
    S.right(g, C2, A2, B2, 14);
    S.arc(g, A2, B2, C2, 34, "A");
    S.txt(g, A2[0] - 14, A2[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B2[0] + 12, B2[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C2[0] + 4, C2[1] + 22, "C", "sim-vertex", "start");
    S.side(g, B2, C2, "3", "sim-side--big", -16);
    S.side(g, A2, C2, "4", "sim-side--big", 18);
    S.side(g, A2, B2, "5", "sim-side--big", 18);
    S.txt(g, 520, 160, "对边 BC＝3", "sim-side--big");
    S.txt(g, 520, 190, "邻边 AC＝4", "sim-side--big");
    S.txt(g, 520, 220, "斜边 AB＝5", "sim-side--big");
  })();

  S.steps("sinSteps", "sinNext", "sinCount");
})();
"""
