# -*- coding: utf-8 -*-
TITLE = "反比例函数的概念"
SUBTITLE = "先把 y＝k/x 认成 xy＝k：k≠0，x≠0；再用矩形面积验证乘积不变。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>三种写法：先认清 k</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>反比例函数不只是 <code>y=k/x</code>，<code>xy=k</code> 与 <code>y=kx⁻¹</code> 也是同一件事；<code>k</code> 是常数且不能为 0。</div>
  <div class="inv-grid">
    <div class="inv-card">
      <div class="inv-formula">
        <div class="main" id="formulaMain">y = 6/x</div>
        <div class="sub" id="formulaSub">xy = 6　·　y = 6x⁻¹</div>
      </div>
      <div class="ctrl" style="margin-top:10px"><button class="btn" id="formulaNext">换一组 k</button><span class="hint">k 取 6、-4、3</span></div>
      <p class="inv-note" id="formulaNote">k＝6：只要 x≠0，就有 x·y＝6；写成 y＝6x⁻¹ 也一样。</p>
    </div>
    <div class="inv-card">
      <h3>为什么 k 不能是 0</h3>
      <p>若 k＝0，<code>y＝0/x</code> 在 x≠0 时恒等于 0，图象是 x 轴（去掉原点），不再是双曲线。</p>
      <div class="inv-warn">反比例函数的三个条件：① k 是常数；② k≠0；③ 自变量 x≠0。</div>
      <div class="inv-choice" id="zeroChoices" style="margin-top:10px">
        <button class="opt" data-ok="1">y＝0/x 不是反比例函数</button>
        <button class="opt" data-ok="0">y＝0/x 是 k＝0 的反比例函数</button>
      </div>
      <p class="inv-note" id="zeroNote">先选一个说法。</p>
    </div>
  </div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>矩形面积：xy 恒等于 k</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>长与宽的乘积固定为 6 时，宽随长变化；点一行，验证每一行的乘积都等于 k。</div>
  <div class="inv-card">
    <div class="inv-table-wrap">
      <table class="inv-table" id="rectTable">
        <thead><tr><th>长 x / m</th><th>1</th><th>2</th><th>3</th><th>6</th></tr></thead>
        <tbody><tr><td>宽 y / m</td><td>6</td><td>3</td><td>2</td><td>1</td></tr></tbody>
      </table>
    </div>
    <div class="inv-choice" id="rectChoices" style="margin-top:10px">
      <button class="opt" data-x="1">取长 1 m</button>
      <button class="opt" data-x="2">取长 2 m</button>
      <button class="opt" data-x="3">取长 3 m</button>
      <button class="opt" data-x="6">取长 6 m</button>
    </div>
    <p class="inv-note" id="rectNote">任选一行：长×宽都等于 6，所以 y＝6/x。</p>
  </div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>先看条件，再下判断</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>判断反比例函数，先看能否化成 <code>xy=k</code>（k≠0），不要只看长相。</div>
  <div class="inv-grid">
    <div class="inv-card"><h3>是反比例函数</h3><p><code>y＝6/x</code>、<code>xy＝-4</code>、<code>y＝3x⁻¹</code> 都能化成 <code>xy=k</code>，且 k≠0。</p></div>
    <div class="inv-card"><h3>不是反比例函数</h3><p><code>y＝6x</code> 是正比例；<code>y＝x/6</code> 也是正比例；<code>y＝6x²</code> 是二次函数。</p></div>
  </div>
  <div class="inv-warn" style="margin-top:12px">易错：<code>y＝k/x</code> 的 k 必须是一个确定的常数；<code>y＝6/(x+1)</code> 的分母不是 x，不能直接算作 <code>y＝k/x</code>。</div>
</section>
"""

GOAL = "先认三种写法与 k≠0，再用矩形面积把 xy＝k 看成一个整体。对应课本 p2–5。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：一张图记住</h2></div>
  <div class="inv-grid">
    <div class="inv-card"><h3>定义</h3><p><code>y＝k/x</code>（k 为常数，k≠0），也可写成 <code>xy＝k</code> 或 <code>y＝kx⁻¹</code>。</p></div>
    <div class="inv-card"><h3>取值范围</h3><p>x≠0；因为 k≠0，所以 y≠0。图象与两坐标轴都没有交点。</p></div>
  </div>
  <div class="inv-warn">判断时先化成 xy＝k 的形式，再看 k 是不是非零常数；不要被分母、负号或指数形式吓住。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先用「换一组 k」让学生说出三种写法为什么等价，再点矩形表验证每一行乘积都是 6。最后用 k＝0 的反例把「k≠0」单独拎出来。</p>
  <p>长春落点：2024 年长春卷先由点 A(4,2) 在 y＝k/x 上得 k＝8，再与平移直线结合；本页只打「代点求 k」这一步，不提前上综合题。</p>
</div>
"""

QUIZ = [
    ("下列函数中，是反比例函数的是（　）", ["y＝6x", "y＝6/x", "y＝x/6", "y＝6x²"], 1,
     "形如 y＝k/x（k≠0）才是反比例函数；y＝6x 与 y＝x/6 是正比例，y＝6x² 是二次函数。"),
    ("反比例函数 y＝-4/x 中，k 的值是（　）", ["4", "-4", "1/4", "-1/4"], 1,
     "对照 y＝k/x，k 就是分子上的常数，所以 k＝-4。"),
    ("点 (2,3) 在反比例函数 y＝k/x 的图象上，则 k＝（　）", ["2", "3", "5", "6"], 3,
     "点在图象上，坐标满足解析式：k＝xy＝2×3＝6。"),
    ("y＝6/x 中，当 x＝3 时，y＝（　）", ["1", "2", "3", "6"], 1,
     "把 x＝3 代入：y＝6÷3＝2。"),
    ("下列关于反比例函数的说法，正确的是（　）", ["k 可以等于 0", "x 可以等于 0", "k 是不为零的常数", "y 一定大于 0"], 2,
     "反比例函数要求 k≠0、x≠0；y 的符号由 k 与 x 共同决定，不一定大于 0。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">反比例函数 · 2024 人教版 · 九下第 30 章</div>
    <h1>反比例函数的概念</h1>
    <p class="lead">先把 <b>y＝k/x</b> 认成 <b>xy＝k</b>，再记住 k≠0、x≠0。三屏看懂定义，最后用 5 题检测。</p>
    <div class="chips"><span class="chip">三种写法</span><span class="chip">k≠0</span><span class="chip">矩形面积</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">先认三种写法与 k≠0，再用矩形面积把 xy＝k 看成一个整体。对应课本 p2–5。</div>
  </header>
  __SECTIONS__
  <section id="s5"><div class="sec-head"><span class="sec-no">05</span><h2>小结：一张图记住</h2></div>
    <div class="inv-grid">
      <div class="inv-card"><h3>定义</h3><p><code>y＝k/x</code>（k 为常数，k≠0），也可写成 <code>xy＝k</code> 或 <code>y＝kx⁻¹</code>。</p></div>
      <div class="inv-card"><h3>取值范围</h3><p>x≠0；因为 k≠0，所以 y≠0。图象与两坐标轴都没有交点。</p></div>
    </div>
    <div class="inv-warn">判断时先化成 xy＝k 的形式，再看 k 是不是非零常数；不要被分母、负号或指数形式吓住。</div>
  </section>
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  var C = window.C6;
  var state = { kIndex: 0 };
  var K = [6, -4, 3];

  function renderFormula() {
    var k = K[state.kIndex];
    document.getElementById("formulaMain").textContent = "y = " + k + "/x";
    document.getElementById("formulaSub").textContent = "xy = " + k + "　·　y = " + k + "x⁻¹";
    document.getElementById("formulaNote").textContent = "k＝" + k + "：只要 x≠0，就有 x·y＝" + k + "；写成 y＝" + k + "x⁻¹ 也一样。";
  }
  document.getElementById("formulaNext").addEventListener("click", function () {
    state.kIndex = (state.kIndex + 1) % K.length;
    renderFormula();
  });

  document.getElementById("zeroChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-ok]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (x) { x.classList.remove("is-pick"); });
    b.classList.add("is-pick");
    var ok = b.getAttribute("data-ok") === "1";
    document.getElementById("zeroNote").textContent = ok
      ? "对。k＝0 时 y 恒为 0，不是反比例函数；反比例函数必须 k≠0。"
      : "不对。k＝0 时 y＝0，图象退化成 x 轴（去掉原点），不再是双曲线。";
  });

  document.getElementById("rectChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-x]");
    if (!b) return;
    var x = Number(b.getAttribute("data-x")), y = 6 / x;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-pick"); });
    b.classList.add("is-pick");
    Array.prototype.forEach.call(document.querySelectorAll("#rectTable td"), function (td) { td.parentNode.classList.remove("is-pick"); });
    var idx = [1, 2, 3, 6].indexOf(x);
    var row = document.querySelectorAll("#rectTable tbody tr")[0];
    if (row) row.classList.add("is-pick");
    document.getElementById("rectNote").textContent = "长 " + x + " m，宽 " + y + " m：" + x + "×" + y + "＝6，所以 xy＝6。";
  });
})();
"""
