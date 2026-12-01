# -*- coding: utf-8 -*-
"""12.2.1 扇形图、条形图和折线图（3 屏：同一组数据三种画法 / 有序数据再画一遍 / 拖扇形看圆心角）"""

TITLE = "扇形图、条形图和折线图"
SUBTITLE = "同一组数据，换一种画法，能读出的话就不一样；图不是越花越好，是要配得上这组数据。"

GOAL = "本节做三件事：把「40 人最喜欢的课外活动」分别画成扇形图、条形图、折线图，看三种画法各自说出什么；再把「一周七天的阅读时间」画一遍，看扇形图为什么答不了这组数据；最后拖一个扇形的边界，看圆心角、百分比、人数三样怎么联动。对应课本 p167–171。"

EXTRA_CSS = r"""
  .chartwrap { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .chartwrap svg { display: block; width: 100%; height: auto; touch-action: none; }
  .chartnote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  @media (max-width: 760px) {
    .chartwrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .chartwrap svg { min-width: 520px; }
  }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>同一组数据，三种画法</h2></div>
    <p class="sec-sub">某班 40 人最喜欢的课外活动：文学 8 人、科技 12 人、体育 10 人、艺术 6 人、劳技 4 人。切换三种图，读一读各自在说什么。</p>
    <div class="card">
      <div class="chiprow" id="typeA">
        <button class="chip is-on" type="button" data-chart="pie">扇形图</button>
        <button class="chip" type="button" data-chart="bar">条形图</button>
        <button class="chip" type="button" data-chart="line">折线图</button>
      </div>
      <div class="chartwrap"><svg id="chartA" viewBox="0 0 680 360" role="img" aria-label="40 人最喜欢的课外活动统计图"></svg></div>
      <div class="readout" id="readA"></div>
      <p class="note"><b>课本 p167：</b>扇形图用圆和扇形表示<b>各部分占总体的百分比</b>；条形图用柱子高度表示<b>各类的数量</b>；折线图用折线表示<b>数据的变化</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>换一组有顺序的数据，再画一遍</h2></div>
    <p class="sec-sub">同一位同学一周七天的阅读时间：周一 25 分、周二 28 分、周三 32 分、周四 30 分、周五 36 分、周六 55 分、周日 48 分。三种图再切一次。</p>
    <div class="card">
      <div class="chiprow" id="typeB">
        <button class="chip is-on" type="button" data-chart="pie">扇形图</button>
        <button class="chip" type="button" data-chart="bar">条形图</button>
        <button class="chip" type="button" data-chart="line">折线图</button>
      </div>
      <div class="chartwrap"><svg id="chartB" viewBox="0 0 680 360" role="img" aria-label="一周七天阅读时间统计图"></svg></div>
      <div class="readout" id="readB"></div>
      <p class="note"><b>判断口诀（只是判断，不是画法）：</b>问「占几成」用扇形；问「谁多谁少」用条形；问「随时间怎么变」用折线。横轴上的东西有没有先后顺序，是折线图能不能用的关键。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>拖扇形，看圆心角怎么算</h2></div>
    <p class="sec-sub">体育 10 人，全班 40 人。拖动扇形的边界，让这个扇形正好表示体育这一类。</p>
    <div class="card">
      <div class="chartwrap"><svg id="sectorStage" viewBox="0 0 680 340" role="img" aria-label="可拖动的扇形与圆心角"></svg></div>
      <div class="readout" id="secReadout"></div>
      <p class="note"><b>课本 p168：</b>扇形图里，每一类的圆心角＝360°×这一类占总体的百分比；反过来，量出圆心角，也就知道它占几成。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>什么都画成扇形图</h3><p>扇形图只能回答「各部分占整体的几成」，回答不了「每天多少」「变化趋势」；数据不是同一个整体的各部分时，不能用扇形。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把无序类别连成折线</h3><p>「文学—科技—体育」没有先后顺序，连起来读出的「上升、下降」是画法造出来的，不是数据里的事实。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>圆心角算错</h3><p>某类占 25%，圆心角是 360°×25%＝90°，不是 25°；百分比与角度不能混。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>条形图纵轴不从 0 开始</h3><p>纵轴截断会把 12 人与 10 人的差距拉成好几倍，柱子高度就不再对应数量。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>扇形说份额，条形比多少，折线看变化</b>；<b>折线图要求横轴有先后顺序</b>；<b>圆心角＝360°×百分比</b>。
      <p class="transfer"><b>最容易丢分：</b>把无序类别画成折线还读趋势；圆心角用百分比直接当度数；扇形图里把「人数」与「百分比」对不上。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 18 题（7 分）粮食产量同时给了条形图与扇形图，要求由两种图互相补出缺失数据；2022 年第 22 题（7 分）「我最喜爱的书籍」由扇形图求「散文」的圆心角；2023 年第 19 题（7 分）BMI 的条形图与扇形图都不完整，要先补全再估计。<br>
        <b>教材复习题原型：</b>补全扇形图或条形图；求圆心角；选择合适的统计图描述数据。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 某班 40 人中，喜欢体育的有 10 人。在扇形图中，体育对应的圆心角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 25°</button>
          <button type="button" data-ok="1">B. 90°</button>
          <button type="button" data-ok="0">C. 100°</button>
          <button type="button" data-ok="0">D. 36°</button>
        </div>
        <div class="q__fb"><b>解析：</b>10÷40＝25%，360°×25%＝90°。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 要表示「某校学生中，步行、骑车、乘车、其他四种上学方式各占全校的百分比」，最合适的统计图是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 扇形图</button>
          <button type="button" data-ok="0">B. 条形图</button>
          <button type="button" data-ok="0">C. 折线图</button>
          <button type="button" data-ok="0">D. 直方图</button>
        </div>
        <div class="q__fb"><b>解析：</b>问的是各部分占整体的百分比，用扇形图；四种方式没有时间先后，不能用折线图。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 要反映某地一周内每天最高气温的变化情况，最合适的统计图是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 扇形图</button>
          <button type="button" data-ok="0">B. 条形图</button>
          <button type="button" data-ok="1">C. 折线图</button>
          <button type="button" data-ok="0">D. 频数分布直方图</button>
        </div>
        <div class="q__fb"><b>解析：</b>一周七天有先后顺序，要看「怎么变」，用折线图。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 某条形图中，科技类 12 人、体育类 10 人、艺术类 6 人。下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 科技类占 12%</button>
          <button type="button" data-ok="1">B. 科技类比体育类多 2 人</button>
          <button type="button" data-ok="0">C. 三类一共 30 人</button>
          <button type="button" data-ok="0">D. 从图中能看出三类的变化趋势</button>
        </div>
        <div class="q__fb"><b>解析：</b>条形图读的是数量：12−10＝2（人）；百分比要除以总数 40 才是 30%；三类合计 28 人；条形图不表示趋势。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 某扇形图中，「文学」对应圆心角 72°，全校共 800 人，则喜欢文学类的约有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 72 人</button>
          <button type="button" data-ok="0">B. 100 人</button>
          <button type="button" data-ok="1">C. 160 人</button>
          <button type="button" data-ok="0">D. 200 人</button>
        </div>
        <div class="q__fb"><b>解析：</b>72°÷360°＝20%，800×20%＝160（人）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 12.2.1 扇形图、条形图和折线图</h2>
  <p>2024 人教版七下第十二章 12.2.1（p167–171），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会读三种统计图；能根据问题选择合适的图；会算扇形圆心角，并由圆心角反求人数；知道无序类别不能画折线读趋势。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「同样是我们班 40 个人的选择，画成扇形、条形、折线，三张图长得完全不一样。哪张对？都對，但它们说的话不一样。今天我们就拿同一组数据，来回切三张图，看每张图到底在说什么。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「扇形图里体育是多少度？」期望：90°，360°×25%。</li>
    <li>「条形图能看出科技比艺术多几人吗？」期望：能，12−6＝6 人。</li>
    <li>「五类活动画折线，那个『先升后降』说明什么？」期望：什么也不说明，顺序是我们自己排的。</li>
    <li>「一周七天能画扇形吗？」期望：能画，但回答不了「每天多少」，份额不是我们要问的。</li>
    <li>「为什么条形图纵轴要从 0 开始？」期望：不然高度比例失真。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="three" data-target="s01" data-note="三画法：同一组数据切扇形、条形、折线。">三种画法</button>
    <button class="tool-btn" type="button" data-preset="order" data-target="s02" data-note="有序数据：一周七天切三种图，看扇形为什么答不了。">有序数据</button>
    <button class="tool-btn" type="button" data-preset="angle" data-target="s03" data-note="圆心角：拖到 90°，读出 25% 与 10 人。">拖圆心角</button>
  </div>
  <p id="presetNote">三种画法：同一组数据三种说法；有序数据：折线胜出；圆心角：360°×百分比。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「折线图看起来科技最高。」→ 指出横轴顺序可以随意换，换完形状就变。</li>
    <li>「扇形图也能看谁多谁少。」→ 可以，但看份额更直接；比较数量用条形更清楚。</li>
    <li>「72° 就是 72%。」→ 回到 360° 是一整圆，72° 只占两成。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：扇形＝份额；条形＝多少；折线＝变化（横轴要有顺序）。题单 6 题：判图、算圆心角、由角度求人数、补全条形图、解释折线为何不能用、选图说理由。</p>

  <h3>课后 1 题</h3>
  <p>记录你一天中学习、运动、睡眠、其他四项的时间，分别用扇形图和条形图表示，说说两张图各告诉你什么。</p>

  <h3>长春落点</h3>
  <p>2021 年第 18 题、2022 年第 22 题、2023 年第 19 题都在扇形图与条形图之间互相补数据、算圆心角、估计总体。本节是这三题读图与算角的基础。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var COLORS = ["#a3541f", "#b9863c", "#cd6a2e", "#7d8a5c", "#8a6d4b", "#c9b892", "#9c5a3c"];
  var A = { labels: ["文学", "科技", "体育", "艺术", "劳技"], values: [8, 12, 10, 6, 4], unit: "人" };
  var B = { labels: ["周一", "周二", "周三", "周四", "周五", "周六", "周日"], values: [25, 28, 32, 30, 36, 55, 48], unit: "分" };

  function clear(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }
  function txt(svg, x, y, s, size, fill, anchor, weight) {
    var t = C6.svg("text", { x: x, y: y, "font-size": size, fill: fill, "text-anchor": anchor || "middle" }, svg);
    if (weight) t.setAttribute("font-weight", weight);
    t.textContent = s;
    return t;
  }

  function pie(svg, d) {
    clear(svg);
    var total = d.values.reduce(function (a, b) { return a + b; }, 0);
    if (!total) return;
    var cx = 250, cy = 180, r = 128, start = 0;
    var R2D = Math.PI / 180;
    function cw(deg, rad) {
      var a = (deg - 90) * R2D;
      return [cx + rad * Math.cos(a), cy + rad * Math.sin(a)];
    }
    d.values.forEach(function (v, i) {
      var deg = v / total * 360;
      if (deg <= 0) { return; }
      if (deg >= 359.999) {
        C6.svg("circle", { cx: cx, cy: cy, r: r, fill: COLORS[i], "fill-opacity": 0.86 }, svg);
      } else {
        var a0 = cw(start, r), a1 = cw(start + deg, r);
        var large = deg > 180 ? 1 : 0;
        C6.svg("path", {
          d: "M" + cx + "," + cy + " L" + a0[0] + "," + a0[1] +
             " A" + r + "," + r + " 0 " + large + " 1 " + a1[0] + "," + a1[1] + " Z",
          fill: COLORS[i], "fill-opacity": 0.86, stroke: "none"
        }, svg);
      }
      var midDeg = start + deg / 2;
      if (deg >= 20) {
        var mid = cw(midDeg, r * 0.68);
        txt(svg, mid[0], mid[1] + 5, Math.round(v / total * 100) + "%", 13, "#fffdf8", "middle", 600);
      } else if (deg >= 6) {
        var p0 = cw(midDeg, r), p1 = cw(midDeg, r * 1.14), far = cw(midDeg, r * 1.2);
        C6.svg("line", { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: "#b9863c", "stroke-width": 1.2 }, svg);
        txt(svg, far[0], far[1] + 4, Math.round(v / total * 100) + "%", 12, "#83401a", far[0] >= cx ? "start" : "end", 600);
      }
      start += deg;
    });
    var ly = 70;
    d.labels.forEach(function (name, i) {
      C6.svg("rect", { x: 470, y: ly - 10, width: 12, height: 12, rx: 3, fill: COLORS[i] }, svg);
      txt(svg, 490, ly, name + " " + d.values[i] + d.unit, 13, "#5f5443", "start");
      ly += 30;
    });
    txt(svg, 470, 40, "共 " + total + d.unit + " · 看份额", 13, "#6b5f4c", "start");
  }

  function bars(svg, d) {
    clear(svg);
    var W = 680, H = 360, L = 56, R = 24, T = 30, Bm = 48;
    var max = Math.max.apply(null, d.values);
    var step = max <= 15 ? 3 : 10;
    var top = Math.ceil(max * 1.15 / step) * step;
    var pw = W - L - R, ph = H - T - Bm;
    for (var g = 0; g <= top; g += step) {
      var y = T + ph - ph * g / top;
      C6.svg("line", { x1: L, y1: y, x2: W - R, y2: y, stroke: "#ece3d0", "stroke-width": 1 }, svg);
      txt(svg, L - 8, y + 4, String(g), 11, "#6b5f4c", "end");
    }
    C6.svg("line", { x1: L, y1: T, x2: L, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    C6.svg("line", { x1: L, y1: T + ph, x2: W - R, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    var n = d.values.length, slot = pw / n, bw = Math.min(64, slot * 0.5);
    d.values.forEach(function (v, i) {
      var x = L + slot * i + slot / 2 - bw / 2;
      var h = ph * v / top;
      C6.svg("rect", { x: x, y: T + ph - h, width: bw, height: h, rx: 3, fill: COLORS[i], "fill-opacity": 0.85 }, svg);
      txt(svg, L + slot * i + slot / 2, T + ph - h - 7, String(v), 12, "#83401a", "middle", 600);
      txt(svg, L + slot * i + slot / 2, T + ph + 20, d.labels[i], 12, "#5f5443", "middle");
    });
    txt(svg, W - R, T - 10, "单位：" + d.unit + " · 比多少", 12, "#6b5f4c", "end");
  }

  function line(svg, d) {
    clear(svg);
    var W = 680, H = 360, L = 56, R = 30, T = 30, Bm = 48;
    var max = Math.max.apply(null, d.values);
    var top = Math.ceil(max * 1.15 / 10) * 10;
    var pw = W - L - R, ph = H - T - Bm, n = d.values.length;
    for (var g = 0; g <= top; g += 10) {
      var y = T + ph - ph * g / top;
      C6.svg("line", { x1: L, y1: y, x2: W - R, y2: y, stroke: "#ece3d0", "stroke-width": 1 }, svg);
      txt(svg, L - 8, y + 4, String(g), 11, "#6b5f4c", "end");
    }
    C6.svg("line", { x1: L, y1: T, x2: L, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    C6.svg("line", { x1: L, y1: T + ph, x2: W - R, y2: T + ph, stroke: "#a3541f", "stroke-width": 2 }, svg);
    var pts = d.values.map(function (v, i) {
      return [L + pw * (i + 0.5) / n, T + ph - ph * v / top];
    });
    var path = pts.map(function (p, i) { return (i ? "L" : "M") + p[0] + "," + p[1]; }).join(" ");
    C6.svg("path", { d: path, fill: "none", stroke: "#a3541f", "stroke-width": 2.5, "stroke-linejoin": "round" }, svg);
    pts.forEach(function (p, i) {
      C6.svg("circle", { cx: p[0], cy: p[1], r: 4.5, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 2 }, svg);
      txt(svg, p[0], p[1] - 11, String(d.values[i]), 12, "#83401a", "middle", 600);
      txt(svg, p[0], T + ph + 20, d.labels[i], 12, "#5f5443", "middle");
    });
    txt(svg, W - R, T - 10, "单位：" + d.unit + " · 看变化", 12, "#6b5f4c", "end");
  }

  var READ = {
    A: {
      pie: "扇形图说的是份额：科技 12 人占 30%，圆心角 108°；五类合起来正好 100%。它回答「谁占几成」。",
      bar: "条形图说的是多少：科技 12 人最高，劳技 4 人最低，一比就出来。它回答「谁多谁少」。",
      line: "折线图把五类按「文学—科技—体育—艺术—劳技」的顺序连起来，看起来先升后降。可这五类没有先后，换个顺序形状就变——这个「趋势」是画法造出来的。"
    },
    B: {
      pie: "七天被切成七块，可这组数据问的是「每天读了多少」，不是「周日占一周的几成」。扇形图答不了这个问题。",
      bar: "条形图能比出周六最多 55 分、周一最少 25 分，但看不出从周中到周末是怎么一点点变化的。",
      line: "横轴是周一到周日，有先后顺序；线从周三往上抬、周六到顶，才读得出「周末读得多」。这组数据适合折线图。"
    }
  };

  function mount(svgId, readId, d, tag) {
    var svg = $(svgId), out = $(readId);
    if (!svg) return;
    var box = $(tag === "A" ? "typeA" : "typeB");
    var btns = box.querySelectorAll("button");
    function render(type) {
      if (type === "pie") pie(svg, d);
      else if (type === "bar") bars(svg, d);
      else line(svg, d);
      btns.forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-chart") === type); });
      out.textContent = READ[tag][type];
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () { render(b.getAttribute("data-chart")); });
    });
    render("pie");
  }
  mount("chartA", "readA", A, "A");
  mount("chartB", "readB", B, "B");

  /* ---------- 03 拖扇形 ---------- */
  var sec = $("sectorStage");
  if (sec) {
    var cx = 300, cy = 172, r = 118;
    var angle = 60;
    var out3 = $("secReadout");
    var sector = C6.svg("path", {}, sec);
    var handle = C6.svg("circle", { cx: 0, cy: 0, r: 9, fill: "#fffdf8", stroke: "#a3541f", "stroke-width": 3, cursor: "grab" }, sec);
    var guide = C6.svg("line", { x1: cx, y1: cy, x2: cx, y2: cy - r - 22, stroke: "#c9b892", "stroke-width": 1.5, "stroke-dasharray": "5 4" }, sec);
    C6.svg("circle", { cx: cx, cy: cy, r: r, fill: "none", stroke: "#e0d5be", "stroke-width": 1.5 }, sec);
    var lbl = C6.svg("text", { x: cx, y: cy - 10, "font-size": 13, fill: "#6b5f4c", "text-anchor": "middle" }, sec);
    lbl.textContent = "从 12 点方向顺时针拖";
    function pt(deg) {
      var rad = (deg - 90) * Math.PI / 180;
      return [cx + r * Math.cos(rad), cy + r * Math.sin(rad)];
    }

    function drawSector() {
      var a = pt(angle);
      sector.setAttribute("d",
        "M" + cx + "," + cy + " L" + cx + "," + (cy - r) +
        " A" + r + "," + r + " 0 " + (angle > 180 ? 1 : 0) + " 1 " + a[0] + "," + a[1] + " Z");
      sector.setAttribute("fill", "#cd6a2e");
      sector.setAttribute("fill-opacity", "0.8");
      sector.setAttribute("stroke", "#fffdf8");
      sector.setAttribute("stroke-width", "2");
      handle.setAttribute("cx", a[0]);
      handle.setAttribute("cy", a[1]);
      var p = angle / 360;
      var people = p * 40;
      var diff = Math.abs(people - 10);
      var word = diff < 0.6 ? "正是体育的 10 人。" : (people > 10 ? "比体育的 10 人多了 " + (Math.round(people * 10) / 10 - 10).toFixed(1) + " 人。" : "比体育的 10 人少了 " + (10 - Math.round(people * 10) / 10).toFixed(1) + " 人。");
      out3.textContent = "圆心角 " + Math.round(angle) + "° → 占 " + (Math.round(p * 1000) / 10) + "% → " + (Math.round(people * 10) / 10) + " 人。" + word;
    }
    function setByPoint(ev) {
      var p = C6.pt(sec, ev);
      var dx = p.x - cx, dy = cy - p.y;
      var deg = Math.atan2(dx, dy) * 180 / Math.PI;
      if (deg < 0) deg += 360;
      angle = C6.clamp(deg, 3, 357);
      drawSector();
    }
    var dragging = false;
    function down(ev) {
      dragging = true;
      setByPoint(ev);
      if (sec.setPointerCapture && ev.pointerId !== undefined) sec.setPointerCapture(ev.pointerId);
      ev.preventDefault();
    }
    sec.addEventListener("pointerdown", down);
    sec.addEventListener("pointermove", function (ev) {
      if (!dragging) return;
      setByPoint(ev);
      ev.preventDefault();
    });
    sec.addEventListener("pointerup", function () { dragging = false; });
    sec.addEventListener("pointercancel", function () { dragging = false; });
    drawSector();
  }
})();
"""
