# -*- coding: utf-8 -*-
"""9.2.1 用坐标表示地理位置（1 屏：定原点写坐标）"""

TITLE = "用坐标表示地理位置"
SUBTITLE = "先选参照点，再定正方向与单位长度，地点才有坐标。"

GOAL = "本节只做一件事：在一张简化地图上换原点，看三个地点的坐标怎么整表重算，而它们的相对位置一直不变。对应课本 p79 的天安门例题与 p80 绘制地点分布平面图的三步。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>定原点，写地点坐标</h2></div>
    <p class="sec-sub">点下面的按钮换一个地点作原点；看坐标表怎么变，图上三个点的相对位置变不变。</p>
    <div class="card">
      <div class="stage stage--plane"><svg id="cityStage" viewBox="0 0 560 500" role="img" aria-label="简化地图与地点坐标"></svg></div>
      <div class="cards" id="originChips">
        <button type="button" data-o="0" class="is-on">以天安门为原点</button>
        <button type="button" data-o="1">以国家体育场为原点</button>
        <button type="button" data-o="2">以抗战纪念馆为原点</button>
      </div>
      <table class="mirror" id="cityTable">
        <tr><th>地点</th><th>坐标</th></tr>
        <tr><td>天安门</td><td id="cTian"></td></tr>
        <tr><td>国家体育场</td><td id="cStadium"></td></tr>
        <tr><td>中国人民抗日战争纪念馆</td><td id="cMuseum"></td></tr>
      </table>
      <div class="readout" id="cityReadout"></div>
      <div class="side-note"><b>课本 p79 例：</b>以天安门为原点，分别以正东、正北方向为 x 轴、y 轴的正方向，一个单位长度代表 1 km。国家体育场 (0,9)，中国人民抗日战争纪念馆 (−14.5,−6)。<br><b>课本 p80：</b>绘制地点分布平面图：(1) 选参照点为原点，确定 x 轴、y 轴正方向；(2) 确定单位长度；(3) 画点，写出坐标和名称。</div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>不选原点就直接写坐标</h3><p>没有原点和正方向，坐标没有意义；先定参照点。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把「向北 9 km」写成 (9,0)</h3><p>正北方向是 y 轴正方向，向北 9 km 是 (0,9)，不是 (9,0)。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>换原点后地点也挪了</h3><p>地点没动，是坐标轴动了；相对位置和实际距离都不变。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>单位长度随便改</h3><p>图上 1 格代表几千米要先说清；单位变了，坐标数字跟着变。</p></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>先定原点、正方向、单位长度，再写坐标</b>；<b>换原点只改数字，不改地点之间的相对位置</b>。
      <p class="transfer"><b>最容易丢分：</b>把正北写成横坐标；换原点后不重算；忘记写单位长度。</p>
      <div class="exam">
        <b>长春近年落点：</b>五年没有单独考「用坐标表示地理位置」，但每年第 8、24 题都要先建立坐标系再读点。这一节练的是「建系」的顺序，不是背题。<br>
        <b>教材复习题原型：</b>给一张地点分布图，选原点写坐标；换原点再写一遍；用方位角和距离描述另一个地点的位置。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">04</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 以天安门为原点，正东为 x 轴正方向、正北为 y 轴正方向，国家体育场在天安门正北 9 km，它的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (9, 0)</button>
          <button type="button" data-ok="1">B. (0, 9)</button>
          <button type="button" data-ok="0">C. (0, −9)</button>
          <button type="button" data-ok="0">D. (9, 9)</button>
        </div>
        <div class="q__fb"><b>解析：</b>正北对应 y 轴正方向，横坐标为 0，纵坐标为 9。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 抗战纪念馆的坐标是 (−14.5, −6)，它位于天安门的（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 东北方向</button>
          <button type="button" data-ok="0">B. 西北方向</button>
          <button type="button" data-ok="0">C. 东南方向</button>
          <button type="button" data-ok="1">D. 西南方向</button>
        </div>
        <div class="q__fb"><b>解析：</b>横坐标为负说明在西边，纵坐标为负说明在南边，合起来是西南方向。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 若改以国家体育场为原点，正东、正北方向不变，则天安门的坐标是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. (0, 9)</button>
          <button type="button" data-ok="1">B. (0, −9)</button>
          <button type="button" data-ok="0">C. (9, 0)</button>
          <button type="button" data-ok="0">D. (−9, 0)</button>
        </div>
        <div class="q__fb"><b>解析：</b>天安门在国家体育场正南 9 km，所以是 (0, −9)。换原点后两个地点的坐标互为相反数。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 用坐标表示地理位置，第一步应该做的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 先写各点坐标</button>
          <button type="button" data-ok="1">B. 选一个适当的参照点作原点，确定两条轴的正方向</button>
          <button type="button" data-ok="0">C. 先算两点之间的距离</button>
          <button type="button" data-ok="0">D. 先画方位角</button>
        </div>
        <div class="q__fb"><b>解析：</b>教材三步：定原点与正方向 → 定单位长度 → 画点写坐标。顺序不能倒。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 同一个地点，若把单位长度从「1 格代表 1 km」改成「1 格代表 2 km」，它的坐标数字（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 不变</button>
          <button type="button" data-ok="0">B. 变为原来的 2 倍</button>
          <button type="button" data-ok="1">C. 变为原来的一半</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>实际距离不变，每格代表的千米数翻倍，格数就减半，坐标数字变为原来的一半。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 9.2.1 用坐标表示地理位置</h2>
  <p>2024 人教版七下第九章 9.2.1（p79–80），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会按「定原点与正方向 → 定单位长度 → 画点写坐标」三步，把一张地点分布图写成坐标；知道换原点坐标变、相对位置不变。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「天安门在中间，国家体育场在它正北 9 千米。如果我把原点挪到国家体育场，天安门的坐标会变成什么？地点一个都没动，但坐标全变了——因为坐标是相对原点说的。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「正东对应哪条轴的正方向？」期望：x 轴正方向。</li>
    <li>「正北 9 km 写成 (9,0) 对不对？」期望：不对，是 (0,9)。</li>
    <li>「换原点后，两地实际距离变了吗？」期望：没变。</li>
    <li>「单位长度改了，坐标数字怎么变？」期望：按比例变，实际位置不变。</li>
    <li>「三步里哪一步最容易被漏掉？」期望：单位长度。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：以天安门为原点，读三个坐标。">标准例</button>
    <button class="tool-btn" type="button" data-preset="switch" data-target="s01" data-note="换原点例：切到国家体育场，看天安门变 (0,−9)。">换原点例</button>
    <button class="tool-btn" type="button" data-preset="museum" data-target="s01" data-note="西南例：切到纪念馆，看三地坐标整体反向。">西南例</button>
  </div>
  <p id="presetNote">标准例：天安门原点；换原点例：坐标重算；西南例：负坐标。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「原点换了，图也得重画。」→ 图不动，只有坐标轴和数字变。</li>
    <li>「向北就是 x 变大。」→ 正北是 y 轴正方向。</li>
    <li>「单位长度不重要。」→ 改单位，坐标数字全变，题目答案就不同。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书只画一张简图，三步用三种颜色标出：原点、正方向、单位长度。题单 6 题：写坐标、判方向、换原点、改单位、方位角与距离、补全地点名称。</p>

  <h3>课后 1 题</h3>
  <p>以学校为原点，正东为 x 轴正方向，正北为 y 轴正方向，1 格代表 100 m。书店在学校正东 300 m、正北 200 m，写出书店的坐标（以 100 m 为单位）。答：(3, 2)。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  var svg = $("cityStage");
  if (!svg) return;
  var U = 16, SX = 352, SY = 360;
  var g = C6.svg("g", {}, svg);
  var places = [
    { name: "天安门", x: 0, y: 0, lx: 0, ly: 26 },
    { name: "国家体育场", x: 0, y: 9, lx: 14, ly: -8 },
    { name: "抗战纪念馆", x: -14.5, y: -6, lx: 14, ly: 20 }
  ];
  var origins = [
    { name: "天安门", x: 0, y: 0 },
    { name: "国家体育场", x: 0, y: 9 },
    { name: "抗战纪念馆", x: -14.5, y: -6 }
  ];
  var oi = 0;

  for (var gx = -18; gx <= 8; gx += 2) {
    C6.svg("line", { x1: SX + gx * U, y1: 40, x2: SX + gx * U, y2: 470, stroke: "#f0e8d6", "stroke-width": 1 }, g);
  }
  for (var gy = -7; gy <= 12; gy += 2) {
    C6.svg("line", { x1: 60, y1: SY - gy * U, x2: 520, y2: SY - gy * U, stroke: "#f0e8d6", "stroke-width": 1 }, g);
  }
  var axes = C6.svg("g", {}, g);
  var dots = C6.svg("g", {}, g);
  places.forEach(function (p) {
    var cx = SX + p.x * U, cy = SY - p.y * U;
    C6.svg("circle", { cx: cx, cy: cy, r: 6, fill: "#a3541f" }, dots);
    var tx = C6.svg("text", { x: cx + p.lx, y: cy + p.ly, "font-size": 13.5, fill: "#5f5443", "font-weight": 500 }, dots);
    tx.textContent = p.name;
  });

  function upd() {
    var o = origins[oi];
    axes.innerHTML = "";
    var ox = SX + o.x * U, oy = SY - o.y * U;
    C6.svg("line", { x1: 50, y1: oy, x2: 520, y2: oy, stroke: "#a3541f", "stroke-width": 2 }, axes);
    C6.svg("line", { x1: ox, y1: 480, x2: ox, y2: 40, stroke: "#a3541f", "stroke-width": 2 }, axes);
    C6.svg("path", { d: "M520 " + oy + " l-10 -5 l0 10 z", fill: "#a3541f" }, axes);
    C6.svg("path", { d: "M" + ox + " 40 l-5 10 l10 0 z", fill: "#a3541f" }, axes);
    C6.svg("text", { x: 526, y: oy + 16, "font-size": 12.5, fill: "#83401a" }, axes).textContent = "东";
    C6.svg("text", { x: ox + 8, y: 36, "font-size": 12.5, fill: "#83401a" }, axes).textContent = "北";
    C6.svg("circle", { cx: ox, cy: oy, r: 4.5, fill: "#4f6b3a" }, axes);

    var ids = ["cTian", "cStadium", "cMuseum"];
    places.forEach(function (p, i) {
      var x = p.x - o.x, y = p.y - o.y;
      $(ids[i]).textContent = "(" + fmt(x) + ", " + fmt(y) + ")";
    });
    $("cityReadout").innerHTML = "以" + o.name + "为原点，正东为 x 轴、正北为 y 轴，1 格 = 1 km" +
      "<small>三个地点的相对位置和图上距离没有变，变的只是坐标</small>";
  }
  $("originChips").addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-o]");
    if (!b) return;
    oi = Number(b.getAttribute("data-o"));
    Array.prototype.forEach.call($("originChips").querySelectorAll("button"), function (x) {
      x.classList.toggle("is-on", x === b);
    });
    upd();
  });
  upd();
})();
"""
