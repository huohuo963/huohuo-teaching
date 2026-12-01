# -*- coding: utf-8 -*-
"""12.1.2 抽样调查（2 屏：换一批样本估计就跳 / 抽样地点偏了）"""

TITLE = "抽样调查"
SUBTITLE = "只查一部分，用样本估计总体；换一批样本，估计值就会跳一下——这就是抽样误差。"

GOAL = "本节做两件事：在 600 人的总体里反复抽 20 人，看每次的估计值围着真实值上下跳；再换抽样地点，看在操场门口抽、在图书馆门口抽，估计值会整体偏到哪边。对应课本 p160 的抽样调查，p161–162 的总体、个体、样本、样本容量与简单随机抽样。"

EXTRA_CSS = r"""
  .gridplot { gap: 3px; }
  .gridplot .dotrow { gap: 3px; }
  .gridplot i { width: 8px; height: 8px; }
  .gridplot i.is-no { background: #fff; box-shadow: inset 0 0 0 1px #cbb994; }
  .gridplot i.is-in { box-shadow: 0 0 0 1px rgba(163,84,31,.25); }
  @media (max-width: 760px) {
    .gridplot { padding: 7px; }
    .gridplot i { width: 7px; height: 7px; }
    .gridplot .dotrow { gap: 2px; }
  }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>换一批样本，估计值就跳</h2></div>
    <p class="sec-sub">总体是 600 名同学「每天阅读是否达到 30 分钟」。每次随机抽 20 人，看这 20 人里有几人达标。</p>
    <div class="card">
      <div class="gridplot" id="popGrid" aria-label="600 名同学的总体"></div>
      <div class="legend-row">
        <span><i style="background:#d8c9ac"></i>没被抽到</span>
        <span><i style="background:#cd6a2e"></i>抽到且达标</span>
        <span><i style="background:#fff;box-shadow:inset 0 0 0 1px #cbb994"></i>抽到且没达标</span>
      </div>
      <div class="stepbtns">
        <button class="btn btn--primary" type="button" id="drawBtn">抽一批（20 人）</button>
        <button class="btn" type="button" id="clearBtn">清空记录</button>
      </div>
      <div class="readout" id="sampReadout">还没抽。真实情况：600 人里有 270 人达标，占 45%。</div>
      <div class="statstage"><svg id="estStage" viewBox="0 0 680 150" role="img" aria-label="每次估计值的分布"></svg></div>
      <div class="termstrip">
        <div class="cell"><small>总体</small><b>600 名同学</b></div>
        <div class="cell"><small>个体</small><b>每名同学</b></div>
        <div class="cell"><small>样本</small><b>抽中的 20 人</b></div>
        <div class="cell"><small>样本容量</small><b>20</b></div>
      </div>
      <p class="note"><b>课本 p160：</b>只抽取一部分对象进行调查，再根据调查数据推断全体对象的情况，这种调查方法叫作<b>抽样调查</b>。<b>p161：</b>被抽取的那些个体组成一个<b>样本</b>，样本中个体的数目称为<b>样本容量</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>抽样地点一偏，估计就整体偏</h2></div>
    <p class="sec-sub">同样抽 20 人，换成在操场门口、图书馆门口抽，再和全校比一比。</p>
    <div class="card">
      <div class="chiprow" id="spotChips">
        <button class="chip is-on" type="button" data-spot="school">按学号随机抽</button>
        <button class="chip" type="button" data-spot="field">在操场门口抽</button>
        <button class="chip" type="button" data-spot="lib">在图书馆门口抽</button>
      </div>
      <div class="gridplot" id="spotGrid" aria-label="不同地点的总体构成"></div>
      <div class="readout" id="spotReadout">按学号随机抽：每个同学被抽到的机会一样。</div>
      <p class="note"><b>课本 p162：</b>抽取样本时，总体中的每一个个体都有<b>相等的机会</b>被抽到，这样的抽样方法叫作<b>简单随机抽样</b>。样本要<b>有代表性</b>，否则样本再大也会偏。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>估计值就是真实值</h3><p>抽 20 人算出 60%，只能说「估计全校约 60%」，不能说全校就是 60%。换一批样本，可能是 35%。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>样本容量带单位</h3><p>样本容量是<b>个体的数目</b>，只写 20，不写「20 人」；「样本是 20 人」才对。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>在操场抽就代表全校</h3><p>操场门口爱运动的同学多，阅读达标比例偏低，抽得再多也偏——样本<b>没有代表性</b>。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>样本越大越准，所以越大越好</h3><p>样本大一些确实更稳，但抽样要花时间；关键是<b>随机、有代表性</b>，不是一味求大。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>抽样调查＝查一部分，估计全体</b>；<b>样本要随机抽，每个个体机会均等</b>；<b>换一批样本估计会跳，这叫抽样误差，不是算错</b>。
      <p class="transfer"><b>最容易丢分：</b>把样本容量写成「20 人」；把估计值当成准确值；判断不出「在操场抽」这类样本没有代表性。</p>
      <div class="exam">
        <b>长春真题回看：</b>2022 年第 22 题（7 分）「对全校学生进行随机抽样调查」，先由扇形图与条形图求<b>被调查人数</b>（就是样本容量），再估计全校；2024 年第 19 题（7 分）「从初中部、高中部各随机抽取 20 名」；2025 年第 20 题（7 分）「随机抽取 20 名男生」，并由 20 人估计 240 人。<br>
        <b>教材复习题原型：</b>指出总体、个体、样本、样本容量；判断抽样是否合理；用样本百分比估计总体数量。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 为了解某市 3 万名初中生的睡眠时间，抽取 500 名学生调查。下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3 万名初中生是总体</button>
          <button type="button" data-ok="1">B. 抽取的 500 名学生的睡眠时间是样本</button>
          <button type="button" data-ok="0">C. 样本容量是 500 名</button>
          <button type="button" data-ok="0">D. 每名初中生是个体</button>
        </div>
        <div class="q__fb"><b>解析：</b>总体是 3 万名初中生的睡眠时间，个体是每名初中生的睡眠时间，样本是 500 名学生的睡眠时间，样本容量是 500（不带单位）。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 下列调查中，适合抽样调查的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 检查某班同学的体温</button>
          <button type="button" data-ok="0">B. 检测一枚火箭的零部件</button>
          <button type="button" data-ok="1">C. 了解全国中学生的视力情况</button>
          <button type="button" data-ok="0">D. 统计本班同学的身高</button>
        </div>
        <div class="q__fb"><b>解析：</b>全国中学生人数太多，无法逐人调查，适合抽样；体温、身高范围小；火箭零部件必须逐个检查，属于全面调查。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 某校想了解学生每天完成作业的时间，下列抽样方法最合理的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只问七年级一班的同学</button>
          <button type="button" data-ok="0">B. 在操场门口问刚运动完的同学</button>
          <button type="button" data-ok="1">C. 按学号随机抽取各年级共 200 名同学</button>
          <button type="button" data-ok="0">D. 只问成绩最好的 50 名同学</button>
        </div>
        <div class="q__fb"><b>解析：</b>样本要覆盖各年级、随机抽取，才有代表性；只抽一个班、一个地点或一类学生，样本都会偏。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 从一批 3000 只节能灯中抽取 200 只检测，发现有 8 只不合格。估计这批节能灯中不合格的约有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 8 只</button>
          <button type="button" data-ok="1">B. 120 只</button>
          <button type="button" data-ok="0">C. 200 只</button>
          <button type="button" data-ok="0">D. 3000 只</button>
        </div>
        <div class="q__fb"><b>解析：</b>样本不合格率为 8÷200＝4%，3000×4%＝120（只）。这是用样本估计总体。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 关于抽样调查，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 样本容量越大，结果一定等于真实值</button>
          <button type="button" data-ok="0">B. 只要样本大，随便怎么抽都行</button>
          <button type="button" data-ok="1">C. 样本要随机抽取，才更有代表性</button>
          <button type="button" data-ok="0">D. 抽样调查的结果不能用来估计总体</button>
        </div>
        <div class="q__fb"><b>解析：</b>抽样调查的目的就是用样本估计总体；样本再大，若不是随机抽取也会偏；随机抽样能减小偏差，但估计值仍会有波动。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 12.1.2 抽样调查</h2>
  <p>2024 人教版七下第十二章 12.1.2（p160–166），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>知道抽样调查的含义与适用场合；能指出总体、个体、样本、样本容量；理解简单随机抽样与样本代表性的意义；会用样本百分比估计总体。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「全校 600 人，想知道多少人每天阅读满 30 分钟。全问一遍要一个多小时。那我们抽 20 个人问。问题是：抽这 20 个，和抽另外 20 个，答案会一样吗？先抽几批看看。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「第一次估计 60%，第二次 35%，哪个对？」期望：都不一定对，真实值在中间，估计会跳。</li>
    <li>「样本容量是什么？」期望：样本中个体的数目，20。</li>
    <li>「为什么不能只抽操场门口的人？」期望：爱运动的人阅读比例低，样本偏。</li>
    <li>「多抽一点会不会更稳？」期望：会，但关键是随机。</li>
    <li>「估计 50%，能说全校正好 50% 吗？」期望：不能，只能说大约。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="jump" data-target="s01" data-note="跳：连点五次「抽一批」，看估计值上下跳。">估计跳动</button>
    <button class="tool-btn" type="button" data-preset="bias" data-target="s02" data-note="偏：在操场门口抽三次，估计值一直偏低。">有偏样本</button>
    <button class="tool-btn" type="button" data-preset="term" data-target="s01" data-note="术语：对着 termstrip 说总体、个体、样本、样本容量。">四个术语</button>
  </div>
  <p id="presetNote">估计跳动：换样本估计就跳；有偏样本：地点偏则整体偏；四个术语：总体、个体、样本、样本容量。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「老师，抽出来 12 个就是 60%，记下来。」→ 再抽一次，让他自己看到 35%。</li>
    <li>「那抽样调查不准，干脆别用。」→ 对比全校 600 人的成本，说明「估计」够用。</li>
    <li>「样本容量 20 人。」→ 纠正：容量是数目，不带单位。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：抽样调查＝查一部分估计全体；四个术语（总体／个体／样本／样本容量）；简单随机抽样＝机会均等。题单 6 题：判方式、指术语、判样本是否有代表性、由样本算估计、解释误差、设计抽样方案。</p>

  <h3>课后 1 题</h3>
  <p>想了解全校 1200 名学生的早餐花费，设计一个抽样方案。答：按学号随机抽 100 人，记录花费，算平均与各档比例，再按比例估计全校。</p>

  <h3>长春落点</h3>
  <p>2022 年第 22 题、2024 年第 19 题、2025 年第 20 题都以「随机抽取」开头，第一问求样本容量或用样本估计总体。本节直接对应这三题的前两问。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var N = 600, SIZE = 20;

  function truth(n, k) {
    var a = [], i;
    for (i = 0; i < n; i++) a.push(0);
    for (i = 0; i < k; i++) a[Math.floor((i + 0.5) * n / k)] = 1;
    return a;
  }
  function sampleIdx(n, k) {
    var a = [], i;
    for (i = 0; i < n; i++) a.push(i);
    for (i = 0; i < k; i++) {
      var j = i + Math.floor(Math.random() * (n - i));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a.slice(0, k);
  }
  function buildGrid(box, data, cls) {
    box.innerHTML = "";
    var rows = 20, cols = 30, r, c, row, cell;
    for (r = 0; r < rows; r++) {
      row = document.createElement("div");
      row.className = "dotrow";
      for (c = 0; c < cols; c++) {
        cell = document.createElement("i");
        var id = r * cols + c;
        if (cls) cell.className = cls(data[id]);
        cell.setAttribute("data-i", id);
        row.appendChild(cell);
      }
      box.appendChild(row);
    }
  }

  /* ---------- 01 抽一批 ---------- */
  var grid = $("popGrid");
  if (grid) {
    var data = truth(N, 270);
    var picked = [];
    var history = [];
    var stage = $("estStage");
    var out = $("sampReadout");

    buildGrid(grid, data, null);

    function paint() {
      var nodes = grid.querySelectorAll("i");
      for (var i = 0; i < nodes.length; i++) {
        var on = picked.indexOf(i) >= 0;
        nodes[i].className = on ? (data[i] ? "is-in" : "is-no") : "";
      }
    }
    function strip() {
      stage.innerHTML = "";
      var x0 = 46, x1 = 636, y = 92;
      C6.svg("line", { x1: x0, y1: y, x2: x1, y2: y, stroke: "#a3541f", "stroke-width": 2 }, stage);
      for (var t = 0; t <= 100; t += 25) {
        var x = x0 + (x1 - x0) * t / 100;
        C6.svg("line", { x1: x, y1: y - 5, x2: x, y2: y + 5, stroke: "#c9b892", "stroke-width": 1.5 }, stage);
        C6.svg("text", { x: x, y: y + 22, "font-size": 12, fill: "#6b5f4c", "text-anchor": "middle" }, stage).textContent = t + "%";
      }
      var tx = x0 + (x1 - x0) * 45 / 100;
      C6.svg("line", { x1: tx, y1: y - 34, x2: tx, y2: y + 10, stroke: "#4f6b3a", "stroke-width": 1.5, "stroke-dasharray": "5 4" }, stage);
      C6.svg("text", { x: tx + 6, y: y - 36, "font-size": 12, fill: "#4f6b3a" }, stage).textContent = "真实 45%";
      history.forEach(function (v, i) {
        var px = x0 + (x1 - x0) * v / 100;
        var py = y - 14 - (i % 3) * 9;
        C6.svg("circle", { cx: px, cy: py, r: 4.5, fill: "#a3541f", opacity: 0.85 }, stage);
        C6.svg("text", { x: px, y: py - 8, "font-size": 10.5, fill: "#83401a", "text-anchor": "middle" }, stage).textContent = Math.round(v) + "%";
      });
      if (!history.length) {
        C6.svg("text", { x: 340, y: 44, "font-size": 13, fill: "#6b5f4c", "text-anchor": "middle" }, stage).textContent = "每抽一批，这里就多一个估计值";
      }
    }
    function draw() {
      picked = sampleIdx(N, SIZE);
      var hit = 0;
      picked.forEach(function (i) { hit += data[i]; });
      var est = hit / SIZE * 100;
      history.push(est);
      if (history.length > 8) history.shift();
      paint();
      strip();
      var diff = Math.round(est - 45);
      var sign = diff > 0 ? "高" : (diff < 0 ? "低" : "正好相同");
      out.textContent = "这批 20 人里有 " + hit + " 人达标，估计 " + Math.round(est) + "%；真实 45%，这一次" +
        (diff === 0 ? "正好撞上" : "比真实值" + sign + " " + Math.abs(diff) + " 个百分点") + "。再抽一批，数会变。";
    }
    $("drawBtn").addEventListener("click", draw);
    $("clearBtn").addEventListener("click", function () {
      picked = [];
      history = [];
      paint();
      strip();
      out.textContent = "记录已清空。真实情况：600 人里有 270 人达标，占 45%。";
    });
    strip();
  }

  /* ---------- 02 抽样地点 ---------- */
  var spotGrid = $("spotGrid");
  if (spotGrid) {
    var spots = {
      school: { k: 270, name: "按学号随机抽", color: "#cd6a2e" },
      field: { k: 132, name: "在操场门口抽", color: "#7d8a5c" },
      lib: { k: 468, name: "在图书馆门口抽", color: "#b9863c" }
    };
    var chips = $("spotChips").querySelectorAll("button");
    var out2 = $("spotReadout");

    function run(key) {
      var s = spots[key];
      var d = truth(N, s.k);
      buildGrid(spotGrid, d, null);
      var pick = sampleIdx(N, SIZE), hit = 0;
      var nodes = spotGrid.querySelectorAll("i");
      pick.forEach(function (i) {
        hit += d[i];
        nodes[i].className = d[i] ? "is-in" : "is-no";
      });
      var est = Math.round(hit / SIZE * 100);
      var real = Math.round(s.k / N * 100);
      var head = key === "school"
        ? "按学号随机抽：20 人里 " + hit + " 人达标，估计 " + est + "%，真实 " + real + "%。"
        : s.name + "：这里的同学本来就只有约 " + real + "% 达标，抽 20 人里 " + hit + " 人，估计 " + est + "%。";
      var tail = key === "school"
        ? "每个同学被抽到的机会一样，估计值围着真实值跳，但不会一直偏向一边。"
        : "地点选偏了，估计值就整体偏向这一处的人群——样本没有代表性，抽多少次都救不回来。";
      out2.textContent = head + tail;
      chips.forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-spot") === key); });
    }
    chips.forEach(function (b) {
      b.addEventListener("click", function () { run(b.getAttribute("data-spot")); });
    });
    run("school");
  }
})();
"""
