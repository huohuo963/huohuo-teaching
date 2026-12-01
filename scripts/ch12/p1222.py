# -*- coding: utf-8 -*-
"""12.2.2 直方图（3 屏：组距滑杆 / 边界归属 / 直方图与条形图）"""

TITLE = "直方图"
SUBTITLE = "40 个身高挤在一起，先分组、再数频数；组距定多大，柱子就长成什么样。"

GOAL = "本节做三件事：拖组距滑杆，看同一批身高数据被切成几组、柱子怎么变；再盯住正好落在分界线上的同学，看「上限不在内」这条规定怎么保住总数；最后把同一组数据画成条形图与直方图，看两者差在哪。对应课本 p172–177 的组距、组数、频数分布表与频数分布直方图。"

EXTRA_CSS = r"""
  .histwrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .histwrap svg { display: block; width: 100%; height: auto; }
  .groupline { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  @media (max-width: 760px) {
    .histwrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .histwrap svg { min-width: 520px; }
  }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>组距一变，柱子就变</h2></div>
    <p class="sec-sub">某班 40 名同学的身高（cm）。拖动组距，看分组怎么变、柱子怎么变。</p>
    <div class="card">
      <div class="slider-row">
        <label for="gapRange">组距</label>
        <input id="gapRange" type="range" min="2" max="10" step="1" value="4">
        <span class="slider-val" id="gapVal">4 cm</span>
      </div>
      <div class="histwrap"><svg id="histStage" viewBox="0 0 680 340" role="img" aria-label="身高频数分布直方图"></svg></div>
      <div class="readout" id="histReadout"></div>
      <p class="note"><b>课本 p173：</b>把所有数据分成若干组，每个小组的两个端点之间的距离（组内数据的取值范围）称为<b>组距</b>；组数＝（最大值−最小值）÷组距，商为小数时向上取整。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>正好落在分界线上的同学算哪一组</h2></div>
    <p class="sec-sub">组距固定 4 cm。切三种分组规定，盯住 159、163、167 这些正好落在分界上的身高，看总数还是不是 40。</p>
    <div class="card">
      <div class="chiprow" id="ruleChips">
        <button class="chip is-on" type="button" data-rule="lc">左闭右开 [a, a+4)</button>
        <button class="chip" type="button" data-rule="lo">左开右闭 (a, a+4]</button>
        <button class="chip" type="button" data-rule="both">两边都算</button>
      </div>
      <div class="histwrap"><svg id="ruleStage" viewBox="0 0 680 300" role="img" aria-label="不同分组规定下的频数"></svg></div>
      <table class="dtable">
        <thead><tr><th style="width:44%">分组</th><th>频数</th><th style="width:22%">边界上的身高</th></tr></thead>
        <tbody id="ruleBody"></tbody>
      </table>
      <div class="readout" id="ruleReadout"></div>
      <p class="note"><b>课本 p173：</b>分组时通常规定<b>上限不在内</b>，即左闭右开；这样每个数据只落进一组，频数之和才等于总数。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>直方图与条形图差在哪</h2></div>
    <p class="sec-sub">同样的 6 组频数，左图按条形图画，右图按直方图画；切换看差别。</p>
    <div class="card">
      <div class="chiprow" id="cmpChips">
        <button class="chip is-on" type="button" data-cmp="bar">条形图画法</button>
        <button class="chip" type="button" data-cmp="hist">直方图画法</button>
      </div>
      <div class="histwrap"><svg id="cmpStage" viewBox="0 0 680 320" role="img" aria-label="条形图与直方图对比"></svg></div>
      <div class="readout" id="cmpReadout"></div>
      <p class="note"><b>课本 p175：</b>条形图的横轴是<b>类别</b>，柱子之间<b>有间隙</b>，顺序可以交换；直方图的横轴是<b>连续的数</b>，柱子<b>挨在一起</b>，柱宽就是组距，顺序不能换。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>组距随便定</h3><p>组距太大，十几组塌成两三根柱子，看不出集中区间；组距太小，每根柱子一两个人，形状碎成锯齿。组距要按数据范围挑。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>组数算成四舍五入</h3><p>（最大值−最小值）÷组距 得小数时，组数要<b>向上取整</b>，否则最大的几个数没地方放。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>边界数据被算两次</h3><p>164 既算进 [160,164)，又算进 [164,168)，总数就超过 40。必须规定上限不在内。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把直方图当条形图</h3><p>直方图柱子挨着、横轴是连续的数；条形图柱子分开、横轴是类别。直方图的纵轴是频数，不是「每类的数量」那么简单。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>先求差，再定组距与组数，列频数分布表，最后画直方图</b>；<b>组距决定柱子的粗细，也决定你看不看得见集中区间</b>；<b>上限不在内，频数之和才等于总数</b>。
      <p class="transfer"><b>最容易丢分：</b>组数不向上取整；边界数据重复计数；把直方图柱子画出缝隙。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 19 题（7 分）给出高中部 20 名学生评分的<b>频数分布直方图</b>（分成 4 组），要求补全并求中位数；2025 年第 20 题（7 分）给出 20 名男生臂展的<b>频数分布直方图</b>（分成 5 组：160≤a&lt;165，…，180≤a≤185），要求求众数、中位数并用样本估计 240 人。<br>
        <b>教材复习题原型：</b>补全频数分布表与直方图；由直方图读频数、算百分比、估计总体。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 一组数据的最大值是 176，最小值是 152，取组距为 4，则应分成（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 5 组</button>
          <button type="button" data-ok="1">B. 6 组</button>
          <button type="button" data-ok="0">C. 7 组</button>
          <button type="button" data-ok="0">D. 24 组</button>
        </div>
        <div class="q__fb"><b>解析：</b>176−152＝24，24÷4＝6，正好整除，分 6 组。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 若最大值与最小值的差是 25，组距取 4，则组数为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 6 组</button>
          <button type="button" data-ok="1">B. 7 组</button>
          <button type="button" data-ok="0">C. 6.25 组</button>
          <button type="button" data-ok="0">D. 8 组</button>
        </div>
        <div class="q__fb"><b>解析：</b>25÷4＝6.25，商是小数要向上取整，分 7 组。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 某频数分布直方图共 5 组，前四组频数分别为 4、8、12、10，最后一组频数是 6，则数据总数为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 34</button>
          <button type="button" data-ok="1">B. 40</button>
          <button type="button" data-ok="0">C. 46</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>各组频数之和就是总数：4＋8＋12＋10＋6＝40。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 关于组距的选择，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 组距越小越好，柱子越细越准</button>
          <button type="button" data-ok="0">B. 组距越大越好，柱子越少越清楚</button>
          <button type="button" data-ok="1">C. 组距要适中，能看出数据集中在哪个区间</button>
          <button type="button" data-ok="0">D. 组距可以随便定，不影响结论</button>
        </div>
        <div class="q__fb"><b>解析：</b>组距太小，每根柱子只有一两个人，形状碎；组距太大，集中区间被糊在一起。要选能看出分布的组距。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 从全校 600 名学生中随机抽取 40 人，身高在 165～170 cm 的有 12 人。估计全校身高在这一区间的约有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 12 人</button>
          <button type="button" data-ok="0">B. 40 人</button>
          <button type="button" data-ok="1">C. 180 人</button>
          <button type="button" data-ok="0">D. 300 人</button>
        </div>
        <div class="q__fb"><b>解析：</b>样本中占 12÷40＝30%，600×30%＝180（人）。这是用样本估计总体。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 12.2.2 直方图</h2>
  <p>2024 人教版七下第十二章 12.2.2（p172–177），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>知道组距、组数、频数的含义；会求组数、列频数分布表、画频数分布直方图；知道上限不在内的规定；能说出直方图与条形图的区别。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「40 个身高写成一列，你能一眼看出大部分同学有多高吗？看不出来。把它们分成几段，数一数每段几个人，再画成柱子，就看得出来了。可分组这件事有讲究：分几组？界线上的人算哪边？」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「组距 4、范围 24，分几组？」期望：6 组。</li>
    <li>「25÷4＝6.25，分几组？」期望：7 组，向上取整。</li>
    <li>「身高正好 164 的同学，算哪组？」期望：算 [164,168)，上限不在内。</li>
    <li>「组距改成 10 会怎样？」期望：柱子只剩两三根，看不出集中区间。</li>
    <li>「直方图柱子之间为什么没有缝？」期望：横轴是连续的数，相邻组是连着的。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="gap" data-target="s01" data-note="组距：从 4 拖到 10，看柱子塌成两根。">组距变化</button>
    <button class="tool-btn" type="button" data-preset="edge" data-target="s02" data-note="边界：切到「两边都算」，总数变成 41。">边界归属</button>
    <button class="tool-btn" type="button" data-preset="cmp" data-target="s03" data-note="对比：切换条形与直方，看柱间缝隙。">两图对比</button>
  </div>
  <p id="presetNote">组距：决定柱子的粗细；边界：上限不在内；两图对比：有缝是条形，无缝是直方。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「组距 2 更精确。」→ 拖到 2，柱子 14 根，每根一两个人，看不出形状。</li>
    <li>「164 两边都算进去不就都有了。」→ 切到「两边都算」，总数变 41，多出来的就是重复计数。</li>
    <li>「直方图就是条形图吧。」→ 盯着横轴：一个是类别，一个是连续的数。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书四步：求差 → 定组距与组数 → 列频数分布表 → 画直方图。题单 6 题：求组数、补频数表、补直方图、判边界、算百分比、估计总体。</p>

  <h3>课后 1 题</h3>
  <p>记录全班 40 名同学 1 分钟跳绳次数，取组距 20，列频数分布表并画直方图，说说大部分同学落在哪一段。</p>

  <h3>长春落点</h3>
  <p>2024 年第 19 题、2025 年第 20 题都直接给频数分布直方图，要求补全、求中位数或众数、用样本估计总体。本节是这两题的核心工具。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var DATA = [165, 168, 162, 170, 158, 172, 166, 160, 175, 163,
              169, 155, 171, 164, 167, 173, 161, 159, 166, 168,
              174, 162, 165, 157, 170, 163, 167, 172, 160, 166,
              169, 164, 168, 156, 171, 165, 162, 174, 167, 163];
  var MIN = Math.min.apply(null, DATA), MAX = Math.max.apply(null, DATA);

  function clear(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }
  function txt(svg, x, y, s, size, fill, anchor, weight) {
    var t = C6.svg("text", { x: x, y: y, "font-size": size, fill: fill, "text-anchor": anchor || "middle" }, svg);
    if (weight) t.setAttribute("font-weight", weight);
    t.textContent = s;
    return t;
  }

  function makeBins(d, start, rule) {
    var out = [], a = start;
    while (a < MAX) {
      var b = a + d;
      if (b > MAX) b = MAX;
      var last = b >= MAX, first = a === start, c = 0;
      DATA.forEach(function (v) {
        if (rule === "lc") {
          if (v >= a && (v < b || (last && v <= b))) c++;
        } else if (rule === "lo") {
          if (v <= b && (v > a || (first && v >= a))) c++;
        } else {
          if (v >= a && v <= b) c++;
        }
      });
      out.push({ a: a, b: b, c: c });
      a = b;
    }
    return out;
  }
  function startOf(d) { return MIN; }

  function drawHist(svg, bins, d, start, rule) {
    clear(svg);
    var W = 680, H = 340, L = 56, R = 24, T = 28, Bm = 46;
    var maxC = Math.max.apply(null, bins.map(function (b) { return b.c; }));
    var top = Math.max(4, Math.ceil(maxC / 2) * 2);
    var pw = W - L - R, ph = H - T - Bm;
    var step = top <= 8 ? 1 : 2;
    for (var g = 0; g <= top; g += step) {
      var y = T + ph - ph * g / top;
      C6.svg("line", { x1: L, y1: y, x2: W - R, y2: y, stroke: "#ece3d0", "stroke-width": 1 }, svg);
      txt(svg, L - 8, y + 4, String(g), 11, "#6b5f4c", "end");
    }
    C6.svg("line", { x1: L, y1: T, x2: L, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    C6.svg("line", { x1: L, y1: T + ph, x2: W - R, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    var n = bins.length, bw = pw / n;
    bins.forEach(function (b, i) {
      var h = ph * b.c / top;
      C6.svg("rect", { x: L + i * bw, y: T + ph - h, width: bw, height: h, fill: "#a3541f", "fill-opacity": 0.72, stroke: "#fffdf8", "stroke-width": 1 }, svg);
      if (b.c > 0) txt(svg, L + i * bw + bw / 2, T + ph - h - 6, String(b.c), 11.5, "#83401a", "middle", 600);
      if (n <= 8) {
        txt(svg, L + i * bw + bw / 2, T + ph + 18, b.a + "~" + b.b, 12, "#5f5443", "middle");
      }
    });
    if (n > 8) {
      for (var i = 0; i <= n; i += 2) {
        txt(svg, L + i * bw, T + ph + 18, String(start + i * d), 11, "#5f5443", "middle");
      }
    }
    txt(svg, W - R, T + 8, "组距 " + d + " cm · 纵轴是频数", 12, "#6b5f4c", "end");
    txt(svg, 16, 18, "人数", 11, "#6b5f4c", "start");
  }

  /* ---------- 01 组距滑杆 ---------- */
  var range = $("gapRange");
  if (range) {
    var svg1 = $("histStage"), val1 = $("gapVal"), out1 = $("histReadout");
    function drawGap() {
      var d = parseInt(range.value, 10);
      var start = startOf(d);
      var bins = makeBins(d, start, "lc");
      var groups = Math.ceil((MAX - MIN) / d);
      var maxC = 0, empty = 0;
      bins.forEach(function (b) { if (b.c > maxC) maxC = b.c; if (b.c === 0) empty++; });
      val1.textContent = d + " cm";
      drawHist(svg1, bins, d, start, "lc");
      var judge;
      if (groups <= 3) judge = "组距太大：整个班塌成 " + groups + " 根柱子，集中区间被糊在一起，看不出大多数人在哪一段。";
      else if (groups >= 12) judge = "组距太小：切成 " + groups + " 组，每根柱子只有一两个人，形状碎成锯齿，反而看不清分布。";
      else judge = "组距适中：分成 " + groups + " 组，最高一根 " + maxC + " 人，能看出大多数同学集中在哪一段。";
      out1.textContent = "组距 " + d + " cm → " + groups + " 组（(" + MAX + "−" + MIN + ")÷" + d + " 取整），" +
        (empty ? "空组 " + empty + " 个，" : "") + judge;
    }
    range.addEventListener("input", drawGap);
    drawGap();
  }

  /* ---------- 02 边界归属 ---------- */
  var chips = $("ruleChips");
  if (chips) {
    var svg2 = $("ruleStage"), body = $("ruleBody"), out2 = $("ruleReadout");
    var fixedD = 4, fixedStart = startOf(fixedD);
    function binLabel(r, b) {
      if (r === "lc") return "[" + b.a + ", " + b.b + ")";
      if (r === "lo") return "(" + b.a + ", " + b.b + "]";
      return "[" + b.a + ", " + b.b + "]";
    }
    function renderRule(r) {
      var bins = makeBins(fixedD, fixedStart, r);
      var sum = 0;
      drawHist(svg2, bins, fixedD, fixedStart, r);
      body.innerHTML = "";
      bins.forEach(function (b) {
        var tr = document.createElement("tr");
        var edges = DATA.filter(function (v) { return v === b.a || v === b.b; });
        var edgeTxt = edges.length ? edges.join("、") : "—";
        tr.innerHTML = "<td>" + binLabel(r, b) + "</td><td class=\"num\">" + b.c +
          "</td><td>" + edgeTxt + "</td>";
        body.appendChild(tr);
        sum += b.c;
      });
      if (r === "both") {
        out2.innerHTML = "两边都算：总数变成 <b>" + sum + "</b>，比 40 多——正好落在分界上的身高被相邻两组各数了一次。所以必须规定<b>上限不在内</b>。";
        out2.classList.add("is-bad");
      } else {
        out2.innerHTML = (r === "lc" ? "左闭右开：上限不在内，边界上的身高落进<b>右边那一组</b>。" : "左开右闭：边界上的身高落进<b>左边那一组</b>。")
          + "两种规定都能让总数保持 <b>" + sum + "</b>，只是归组不同；教材统一用<b>左闭右开</b>。";
        out2.classList.remove("is-bad");
      }
      chips.querySelectorAll("button").forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-rule") === r); });
    }
    chips.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () { renderRule(b.getAttribute("data-rule")); });
    });
    renderRule("lc");
  }

  /* ---------- 03 条形图 vs 直方图 ---------- */
  var cmp = $("cmpChips");
  if (cmp) {
    var svg3 = $("cmpStage"), out3 = $("cmpReadout");
    var d3 = 4, start3 = startOf(d3);
    var bins3 = makeBins(d3, start3, "lc");
    function renderCmp(kind) {
      clear(svg3);
      var W = 680, H = 320, L = 56, R = 24, T = 28, Bm = 46;
      var maxC = Math.max.apply(null, bins3.map(function (b) { return b.c; }));
      var top = Math.max(4, Math.ceil(maxC / 2) * 2);
      var pw = W - L - R, ph = H - T - Bm, n = bins3.length;
      for (var g = 0; g <= top; g += 1) {
        var y = T + ph - ph * g / top;
        C6.svg("line", { x1: L, y1: y, x2: W - R, y2: y, stroke: "#ece3d0", "stroke-width": 1 }, svg3);
        txt(svg3, L - 8, y + 4, String(g), 11, "#6b5f4c", "end");
      }
      C6.svg("line", { x1: L, y1: T, x2: L, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg3);
      C6.svg("line", { x1: L, y1: T + ph, x2: W - R, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg3);
      var slot = pw / n, bw = kind === "bar" ? slot * 0.56 : slot;
      bins3.forEach(function (b, i) {
        var h = ph * b.c / top;
        var x = kind === "bar" ? L + slot * i + slot / 2 - bw / 2 : L + slot * i;
        C6.svg("rect", { x: x, y: T + ph - h, width: bw, height: h, rx: kind === "bar" ? 3 : 0, fill: "#a3541f", "fill-opacity": 0.72 }, svg3);
        txt(svg3, L + slot * i + slot / 2, T + ph - h - 6, String(b.c), 11.5, "#83401a", "middle", 600);
        txt(svg3, L + slot * i + slot / 2, T + ph + 20, b.a + "~" + b.b, 11.5, "#5f5443", "middle");
      });
      txt(svg3, W - R, T + 8, kind === "bar" ? "条形图：柱间有缝，横轴是类别" : "直方图：柱间无缝，横轴是连续的数", 12, "#6b5f4c", "end");
      out3.textContent = kind === "bar"
        ? "条形图画法：每根柱子之间留缝，横轴上的分组被当成一个个独立的类别。数字能读，但会让人以为 160~164 与 164~168 是两件不相干的事。"
        : "直方图画法：柱子挨在一起，横轴是一根连续的刻度轴，柱宽就是组距。连续的数据，就该画成连着的柱子。";
      cmp.querySelectorAll("button").forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-cmp") === kind); });
    }
    cmp.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () { renderCmp(b.getAttribute("data-cmp")); });
    });
    renderCmp("bar");
  }
})();
"""
