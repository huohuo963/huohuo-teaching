# -*- coding: utf-8 -*-
"""6.1.2 点、线、面、体"""

TITLE = "点、线、面、体"
SUBTITLE = "体由面围成，面与面相交成线，线与线相交成点。再往下走一步：点动成线、线动成面、面动成体。"

GOAL = "本节只追三件事：能数清一个几何体的面、棱、顶点；能说出面与面、线与线相交得到什么；能用「点动成线、线动成面、面动成体」解释一个立体图形是怎么来的。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>体由面围成：数一数长方体的面、棱、顶点</h2></div>
    <p class="sec-sub">长方体、正方体、圆柱、圆锥、球、棱柱、棱锥都是几何体，几何体简称体。包围着体的是面。</p>
    <div class="card">
      <div class="opt-row" id="cuboidModes">
        <button type="button" class="is-on" data-mode="face">看面</button>
        <button type="button" data-mode="edge">看棱</button>
        <button type="button" data-mode="vertex">看顶点</button>
      </div>
      <div class="stage"><svg id="cuboid" viewBox="0 0 460 320" role="img" aria-label="长方体"></svg></div>
      <div class="stat-row">
        <div class="stat"><b id="cFace">6</b><small>个面</small></div>
        <div class="stat"><b id="cEdge">12</b><small>条棱</small></div>
        <div class="stat"><b id="cVert">8</b><small>个顶点</small></div>
      </div>
      <div class="readout" id="cuboidInfo">长方体有 6 个面，每个面都是长方形<small>面与面相交成棱，棱与棱相交成顶点</small></div>
      <p class="note"><b>数法：</b>面按「上下、前后、左右」三对来数；棱按「每个面 4 条，共 6 个面，每条棱被 2 个面共用」来算；顶点按「上面 4 个 + 下面 4 个」来数。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>面有平面曲面，线有直线曲线</h2></div>
    <p class="sec-sub">判断一组，选完看理由。</p>
    <div class="card">
      <p class="qline">1. 课桌的桌面，可以看作（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">平面</button>
        <button type="button" data-ok="0">曲面</button>
        <div class="pick__fb" data-fb="桌面是平的，是平面；球面、圆柱侧面才是曲面。">桌面是平的，是平面；球面、圆柱侧面才是曲面。</div>
      </div>
      <p class="qline mt">2. 足球的表面，可以看作（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">平面</button>
        <button type="button" data-ok="1">曲面</button>
        <div class="pick__fb" data-fb="球面上任意一点都不平，是曲面。">球面上任意一点都不平，是曲面。</div>
      </div>
      <p class="qline mt">3. 笔直的高速公路，可以看作（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">直线</button>
        <button type="button" data-ok="0">曲线</button>
        <div class="pick__fb" data-fb="笔直延伸，是直线；操场跑道是曲线。">笔直延伸，是直线；操场跑道是曲线。</div>
      </div>
      <p class="qline mt">4. 操场跑道的弯道，可以看作（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">直线</button>
        <button type="button" data-ok="1">曲线</button>
        <div class="pick__fb" data-fb="弯道是弯曲的，是曲线。">弯道是弯曲的，是曲线。</div>
      </div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>点只表示位置，没有大小</h2></div>
    <p class="sec-sub">拖滑块把图上的点「放大」，看它变的是什么，不变的是什么。</p>
    <div class="card">
      <div class="stage"><svg id="dotStage" viewBox="0 0 460 200" role="img" aria-label="点的放大示意"></svg></div>
      <div class="slider-row">
        <label for="dotSize">画出来的大小</label>
        <input id="dotSize" type="range" min="2" max="16" step="1" value="4">
        <span class="slider-val" id="dotVal">4 px</span>
      </div>
      <div class="readout" id="dotReadout">点只是位置的标记，画大画小都不改变它表示的位置<small>几何里的点没有大小，只有位置</small></div>
      <p class="note"><b>为什么要强调：</b>后面画图时，点要画得小而清楚，标字母要用大写；把点画成一个「圆」再去量它的「直径」，就是把标记当成了图形。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>点动成线、线动成面、面动成体</h2></div>
    <p class="sec-sub">三种「动」，分别得到线、面、体。先看前两个，再看长方形转一圈为什么得到圆柱。</p>
    <div class="card">
      <div class="chips" id="motionChips">
        <button class="chip is-on" type="button" data-motion="point">点动成线</button>
        <button class="chip" type="button" data-motion="line">线动成面</button>
        <button class="chip" type="button" data-motion="face">面动成体</button>
      </div>
      <div class="stage"><svg id="motionStage" viewBox="0 0 480 280" role="img" aria-label="点线面体动态生成"></svg></div>
      <div class="slider-row">
        <label for="motionT" id="motionLabel">拖动进度</label>
        <input id="motionT" type="range" min="0" max="100" step="1" value="60">
        <span class="slider-val" id="motionVal">60%</span>
      </div>
      <div class="opt-row is-hidden" id="axisRow">
        <button type="button" class="is-on" data-axis="long">绕长边转</button>
        <button type="button" data-axis="short">绕短边转</button>
        <button type="button" data-axis="diag">绕对角线转</button>
      </div>
      <div class="readout" id="motionReadout">点动成线：笔尖走过，留下一条线<small>线可以看作点运动的轨迹</small></div>
      <p class="note"><b>为什么非要这个条件：</b>「面动成体」得到的体，取决于<b>绕哪条边转</b>。长方形绕一条边转一周得到圆柱；绕对角线转，得到的是两个圆锥拼起来的几何体，不是圆柱。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>图形语言：由「怎么动」说出「什么体」</h2></div>
    <p class="sec-sub">三组匹配，先选再看理由。</p>
    <div class="card">
      <p class="qline">1. 长方形绕它的一条边所在直线旋转一周，得到的几何体是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">圆柱</button>
        <button type="button" data-ok="0">圆锥</button>
        <button type="button" data-ok="0">球</button>
        <div class="pick__fb" data-fb="长方形绕一条边转，另一条邻边扫出圆面，得到圆柱。">长方形绕一条边转，另一条邻边扫出圆面，得到圆柱。</div>
      </div>
      <p class="qline mt">2. 直角三角形绕它的一条直角边所在直线旋转一周，得到的几何体是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">圆柱</button>
        <button type="button" data-ok="1">圆锥</button>
        <button type="button" data-ok="0">球</button>
        <div class="pick__fb" data-fb="斜边扫出侧面，另一条直角边扫出底面圆，收成一个尖，是圆锥。">斜边扫出侧面，另一条直角边扫出底面圆，收成一个尖，是圆锥。</div>
      </div>
      <p class="qline mt">3. 半圆绕它的直径所在直线旋转一周，得到的几何体是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">圆柱</button>
        <button type="button" data-ok="0">圆锥</button>
        <button type="button" data-ok="1">球</button>
        <div class="pick__fb" data-fb="半圆弧扫出整个球面，得到球。">半圆弧扫出整个球面，得到球。</div>
      </div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>依据意识：这句话凭什么成立</h2></div>
    <p class="sec-sub">几何里每说一句话，都要能指回一个依据。本节先练最轻的一层：填依据。</p>
    <div class="card">
      <p class="qline">1. 长方体有 12 条棱，是因为（　）
        <select class="blank" data-ans="面与面相交成线">
          <option value="">选依据</option>
          <option value="面与面相交成线">面与面相交成线</option>
          <option value="线与线相交成点">线与线相交成点</option>
          <option value="两点确定一条直线">两点确定一条直线</option>
        </select>
      </p>
      <p class="note">数法：6 个面，每个面 4 条边，每条棱被 2 个面共用，所以 6×4÷2=12。</p>
      <p class="qline mt">2. 长方形绕一边旋转一周得到圆柱，依据是（　）
        <select class="blank" data-ans="面动成体">
          <option value="">选依据</option>
          <option value="点动成线">点动成线</option>
          <option value="线动成面">线动成面</option>
          <option value="面动成体">面动成体</option>
        </select>
      </p>
      <p class="note"><b>提醒：</b>这一层只是「填依据」，还不是证明。但以后写证明时，每一步后面都要有这样一个括号，现在先把习惯建立起来。</p>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>说点有大小</h3><p>点只表示位置，<b>没有大小</b>。图上画得大只是为了让眼睛看见。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>面面相交说成点</h3><p>面与面相交成<b>线</b>，线与线相交才成点。顺序不能反。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>线线相交说成线</h3><p>两条棱相交得到的是<b>顶点</b>，不是一条新棱。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>旋转轴看错</h3><p>长方形绕<b>对角线</b>转，得到的不是圆柱。结论成立的前提是「绕一条边」。</p></div>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一条链：<b>体由面围成 → 面与面相交成线 → 线与线相交成点</b>。反过来动起来：<b>点动成线 → 线动成面 → 面动成体</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>把点说成有大小；面面相交说成点；旋转轴看错；数面、棱、顶点时重复计数。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 2 题（3 分）：四角亭航拍图，判断图③是哪种视图 → <b>俯视图</b>，考的就是「体 → 平面图形」的转化。<br>
        2025 第 2 题（3 分）：下面几何体中为圆锥的是 → 先要能认出锥体。<br>
        2021 第 3 题（3 分）：由三视图判断几何体 → <b>圆柱</b>，正是「长方形绕一边转」得到的体。
      </div>
      <p class="transfer"><b>命题落点：</b>本节不单独出题，但它是立体图形识别、三视图、展开图的底层解释。学生说不出「这个体是怎么来的」，三视图就容易凭图猜。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">09</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 长方体共有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 6 个面、8 条棱、12 个顶点</button>
          <button type="button" data-ok="1">B. 6 个面、12 条棱、8 个顶点</button>
          <button type="button" data-ok="0">C. 8 个面、12 条棱、6 个顶点</button>
          <button type="button" data-ok="0">D. 12 个面、6 条棱、8 个顶点</button>
        </div>
        <div class="q__fb"><b>解析：</b>长方体 6 个面、12 条棱、8 个顶点，这是本节要背熟的一组数。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 面与面相交，得到的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 点</button>
          <button type="button" data-ok="1">B. 线</button>
          <button type="button" data-ok="0">C. 面</button>
          <button type="button" data-ok="0">D. 体</button>
        </div>
        <div class="q__fb"><b>解析：</b>面与面相交成线，线与线相交成点。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 长方形绕它的一条对角线所在直线旋转一周，得到的几何体是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 圆柱</button>
          <button type="button" data-ok="0">B. 圆锥</button>
          <button type="button" data-ok="1">C. 两个圆锥拼成的几何体</button>
          <button type="button" data-ok="0">D. 球</button>
        </div>
        <div class="q__fb"><b>解析：</b>绕对角线转，另外两个顶点各扫出一个圆，形成两个共底的圆锥；只有绕一条边转才是圆柱。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 点有大小，画得越大表示越大</button>
          <button type="button" data-ok="1">B. 线可以看作点运动的轨迹</button>
          <button type="button" data-ok="0">C. 圆柱的侧面是平面</button>
          <button type="button" data-ok="0">D. 球有 2 个面</button>
        </div>
        <div class="q__fb"><b>解析：</b>点只表示位置没有大小；圆柱侧面是曲面；球只有 1 个面。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 直角三角形绕它的一条直角边所在直线旋转一周，得到的几何体是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 圆柱</button>
          <button type="button" data-ok="1">B. 圆锥</button>
          <button type="button" data-ok="0">C. 球</button>
          <button type="button" data-ok="0">D. 两个圆锥拼成的几何体</button>
        </div>
        <div class="q__fb"><b>解析：</b>直角边为轴，斜边扫出侧面，另一条直角边扫出底面圆，得到圆锥。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.1.2</h2>
  <p>2024 人教版七上第 6 章 6.1.2，教材约 1 课时。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>知道体由面围成、面面相交成线、线线相交成点；能数长方体的 6 个面、12 条棱、8 个顶点；能用点动成线、线动成面、面动成体解释立体图形的形成。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「一支笔尖在纸上走，留下一条线；一把刷子扫过去，扫出一个面；一个长方形转一圈，转出一个圆柱。点和体之间，就差这三个『动』。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「长方体有几条棱？怎么数不会漏？」期望：每个面 4 条，6×4÷2=12，每条棱被两个面共用。</li>
    <li>「面与面相交得到什么？」期望：线。</li>
    <li>「点有大小吗？」期望：没有，只表示位置。</li>
    <li>「圆柱是怎么转出来的？」期望：长方形绕一条边转一周。</li>
    <li>「绕对角线转还是圆柱吗？」期望：不是，是两个圆锥拼成的几何体。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：先数面棱顶点，建立「体由面围成」。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：把旋转轴换成对角线，看结论怎么变。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s05" data-note="挑战例：直接做「怎么动 → 什么体」三组匹配。">挑战例</button>
  </div>
  <p id="presetNote">标准例：从数面棱顶点开始；易错例：换旋转轴；挑战例：跳到图形语言。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「棱就是边，长方体有 24 条。」→ 用「每条棱被两个面共用」解释为什么要除以 2。</li>
    <li>「点画大了就是大点。」→ 拖滑块，指出变的是标记，不变的是位置。</li>
    <li>「长方形怎么转都是圆柱。」→ 切到「绕对角线」，结论立刻变。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书两行：静态（体—面—线—点）、动态（点—线—面—体）。题单 5 题：面棱顶点、面面相交、旋转成体、点的大小、圆锥形成。</p>

  <h3>课后 1 题</h3>
  <p>半圆绕直径旋转一周得到什么？答：球。若绕一条不是直径的直线旋转，得到的还是球吗？答：不是，是一个「环体」形状。</p>

  <h3>长春落点</h3>
  <p>本节不单独命题，但 2021 第 3 题（三视图 → 圆柱）、2024 第 2 题（俯视图）、2025 第 2 题（圆锥识别）都建立在「体由面围成、面动成体」的直观上。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

EXTRA_CSS = r"""
  .flow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; text-align: center; font-size: 13px; }
  .flow div { padding: 10px 6px; border: 1px solid var(--line); border-radius: 9px; background: #fff; }
  .flow b { display: block; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  @media (max-width: 760px) { .flow { grid-template-columns: repeat(2, 1fr); } }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  /* 01 长方体 */
  var cuboid = $("cuboid");
  var V = {
    A: [96, 118], B: [300, 118], C: [300, 258], D: [96, 258],
    E: [170, 58], F: [374, 58], G: [374, 198], H: [170, 198]
  };
  var FACES = [
    ["A", "B", "C", "D"], ["E", "F", "G", "H"], ["A", "B", "F", "E"],
    ["D", "C", "G", "H"], ["A", "D", "H", "E"], ["B", "C", "G", "F"]
  ];
  var EDGES = [
    ["A", "B"], ["B", "C"], ["C", "D"], ["D", "A"],
    ["E", "F"], ["F", "G"], ["G", "H"], ["H", "E"],
    ["A", "E"], ["B", "F"], ["C", "G"], ["D", "H"]
  ];
  function pts(list) { return list.map(function (k) { return V[k][0] + "," + V[k][1]; }).join(" "); }
  if (cuboid) {
    var gF = C6.svg("g", { class: "f-face" }, cuboid);
    FACES.forEach(function (f) { C6.svg("polygon", { points: pts(f), fill: "#eadcc0", "fill-opacity": .35, stroke: "#b9a684", "stroke-width": 1 }, gF); });
    var gE = C6.svg("g", { class: "f-edge" }, cuboid);
    EDGES.forEach(function (e) {
      C6.svg("line", { x1: V[e[0]][0], y1: V[e[0]][1], x2: V[e[1]][0], y2: V[e[1]][1], stroke: "#6b5738", "stroke-width": 1.4 }, gE);
    });
    var gV = C6.svg("g", { class: "f-vert" }, cuboid);
    Object.keys(V).forEach(function (k) {
      C6.svg("circle", { cx: V[k][0], cy: V[k][1], r: 4.5, fill: "#a3541f" }, gV);
      C6.svg("text", { x: V[k][0] + 8, y: V[k][1] - 6, "font-size": 13, fill: "#83401a" }, gV).textContent = k;
    });
  }
  var MODE_TEXT = {
    face: "长方体有 6 个面，每个面都是长方形<small>面与面相交成棱，棱与棱相交成顶点</small>",
    edge: "长方体有 12 条棱，分三组，每组 4 条互相平行<small>6 个面 × 每个面 4 条边 ÷ 2（每条棱被两个面共用）= 12</small>",
    vertex: "长方体有 8 个顶点，上面 4 个、下面 4 个<small>每条棱有 2 个端点，12 × 2 ÷ 3（每个顶点连 3 条棱）= 8</small>"
  };
  document.querySelectorAll("#cuboidModes button").forEach(function (b) {
    b.addEventListener("click", function () {
      var m = b.getAttribute("data-mode");
      document.querySelectorAll("#cuboidModes button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      cuboid.classList.remove("hl-face", "hl-edge", "hl-vertex");
      cuboid.classList.add("hl-" + m);
      cuboid.querySelectorAll(".f-vert circle").forEach(function (c) {
        c.setAttribute("r", m === "vertex" ? 7 : 4.5);
        c.setAttribute("fill", m === "vertex" ? "#a33b24" : "#a3541f");
      });
      $("cuboidInfo").innerHTML = MODE_TEXT[m];
    });
  });

  /* 03 点的大小 */
  var dotStage = $("dotStage");
  if (dotStage) {
    C6.svg("line", { x1: 40, y1: 150, x2: 420, y2: 150, stroke: "#d8c9a8", "stroke-width": 1.5 }, dotStage);
    C6.svg("text", { x: 40, y: 176, "font-size": 12, fill: "#96886f" }, dotStage).textContent = "一条直线";
    var dotCircle = C6.svg("circle", { cx: 230, cy: 150, r: 4, fill: "#a3541f" }, dotStage);
    C6.svg("text", { x: 244, y: 132, "font-size": 13, fill: "#83401a" }, dotStage).textContent = "点 P";
  }
  var dotSize = $("dotSize");
  if (dotSize) {
    dotSize.addEventListener("input", function () {
      var r = Number(dotSize.value);
      dotCircle.setAttribute("r", r);
      $("dotVal").textContent = r + " px";
      $("dotReadout").innerHTML = "画出来半径 " + r + " px，但点表示的位置没有变<small>几何里的点没有大小，只有位置</small>";
    });
  }

  /* 04 动态生成 */
  var stage = $("motionStage");
  var motion = "point", axis = "long";
  function clearStage() { if (stage) stage.innerHTML = ""; }
  function drawPoint(t) {
    clearStage();
    C6.svg("path", { d: "M60 210 C130 60 300 60 420 190", fill: "none", stroke: "#e0d2b6", "stroke-width": 2, "stroke-dasharray": "5 5" }, stage);
    var len = stage.querySelector("path").getTotalLength();
    var p = stage.querySelector("path").getPointAtLength(len * t / 100);
    var trail = C6.svg("path", { d: "M60 210 C130 60 300 60 420 190", fill: "none", stroke: "#a3541f", "stroke-width": 3, "stroke-dasharray": len + " " + len, "stroke-dashoffset": len * (1 - t / 100) }, stage);
    C6.svg("circle", { cx: p.x, cy: p.y, r: 6, fill: "#83401a" }, stage);
  }
  function drawLine(t) {
    clearStage();
    var y = 40 + 180 * t / 100;
    C6.svg("rect", { x: 80, y: 40, width: 320, height: Math.max(1, y - 40), fill: "#efdfc2", stroke: "none" }, stage);
    C6.svg("line", { x1: 80, y1: 40, x2: 400, y2: 40, stroke: "#a3541f", "stroke-width": 3 }, stage);
    C6.svg("line", { x1: 80, y1: y, x2: 400, y2: y, stroke: "#a3541f", "stroke-width": 3 }, stage);
    C6.svg("path", { d: "M80 " + y + " L80 40", stroke: "#a3541f", "stroke-width": 3 }, stage);
    C6.svg("path", { d: "M400 " + y + " L400 40", stroke: "#a3541f", "stroke-width": 3 }, stage);
    C6.svg("text", { x: 416, y: 40, "font-size": 12, fill: "#96886f" }, stage).textContent = "起始位置";
    C6.svg("text", { x: 416, y: y + 4, "font-size": 12, fill: "#96886f" }, stage).textContent = "扫过的面";
  }
  function drawFace(t) {
    clearStage();
    var ang = 360 * t / 100;
    if (axis === "long") {
      var w = 200, h = 110, x0 = 140, y0 = 80;
      C6.svg("ellipse", { cx: x0 + w / 2, cy: y0, rx: w / 2, ry: 22, fill: "none", stroke: "#c9b393", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, stage);
      C6.svg("ellipse", { cx: x0 + w / 2, cy: y0 + h, rx: w / 2, ry: 22, fill: "none", stroke: "#c9b393", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, stage);
      C6.svg("path", { d: "M" + x0 + " " + y0 + " L" + x0 + " " + (y0 + h), stroke: "#a3541f", "stroke-width": 3, "stroke-dasharray": "6 4" }, stage);
      var cw = Math.max(2, w * Math.cos(ang * Math.PI / 180));
      C6.svg("rect", { x: x0, y: y0, width: cw, height: h, fill: "#efdfc2", "fill-opacity": .75, stroke: "#a3541f", "stroke-width": 2 }, stage);
      C6.svg("text", { x: 96, y: 250, "font-size": 13, fill: "#5f5443" }, stage).textContent = "绕长边旋转 " + Math.round(ang) + "° → 圆柱";
    } else if (axis === "short") {
      var W = 220, H = 90, X = 130, Y = 90;
      C6.svg("ellipse", { cx: X, cy: Y, rx: 18, ry: 30, fill: "none", stroke: "#c9b393", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, stage);
      C6.svg("ellipse", { cx: X + W, cy: Y, rx: 18, ry: 30, fill: "none", stroke: "#c9b393", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, stage);
      C6.svg("path", { d: "M" + X + " " + Y + " L" + (X + W) + " " + Y, stroke: "#a3541f", "stroke-width": 3, "stroke-dasharray": "6 4" }, stage);
      var ch = Math.max(2, H * Math.cos(ang * Math.PI / 180));
      C6.svg("rect", { x: X, y: Y, width: W, height: ch, fill: "#efdfc2", "fill-opacity": .75, stroke: "#a3541f", "stroke-width": 2 }, stage);
      C6.svg("text", { x: 96, y: 250, "font-size": 13, fill: "#5f5443" }, stage).textContent = "绕短边旋转 " + Math.round(ang) + "° → 圆柱（更扁）";
    } else {
      var cx = 240, cy = 145, hw = 110, hh = 62;
      C6.svg("ellipse", { cx: cx, cy: cy, rx: hw, ry: 24, fill: "#efdfc2", "fill-opacity": .6, stroke: "#a3541f", "stroke-width": 1.6 }, stage);
      C6.svg("path", { d: "M" + (cx - hw) + " " + cy + " L" + cx + " " + (cy - hh) + " L" + (cx + hw) + " " + cy + " Z", fill: "#e8d3ae", "fill-opacity": .8, stroke: "#a3541f", "stroke-width": 2 }, stage);
      C6.svg("path", { d: "M" + (cx - hw) + " " + cy + " L" + cx + " " + (cy + hh) + " L" + (cx + hw) + " " + cy + " Z", fill: "#e8d3ae", "fill-opacity": .8, stroke: "#a3541f", "stroke-width": 2 }, stage);
      C6.svg("text", { x: 96, y: 250, "font-size": 13, fill: "#5f5443" }, stage).textContent = "绕对角线旋转 " + Math.round(ang) + "° → 两个圆锥拼成的几何体，不是圆柱";
    }
  }
  var MTEXT = {
    point: ["点动成线：笔尖走过，留下一条线", "线可以看作点运动的轨迹"],
    line: ["线动成面：一条线段扫过，留下一个面", "面可以看作线运动的轨迹"],
    face: ["面动成体：长方形转一圈，扫出一个圆柱", "体可以看作面运动的轨迹"]
  };
  function render() {
    var t = Number($("motionT").value);
    $("motionVal").textContent = t + "%";
    if (motion === "point") drawPoint(t);
    else if (motion === "line") drawLine(t);
    else drawFace(t);
    var txt = MTEXT[motion];
    $("motionReadout").innerHTML = txt[0] + "<small>" + txt[1] + "</small>";
    $("axisRow").classList.toggle("is-hidden", motion !== "face");
    $("motionLabel").textContent = motion === "face" ? "旋转进度" : "拖动进度";
  }
  document.querySelectorAll("#motionChips .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      motion = b.getAttribute("data-motion");
      document.querySelectorAll("#motionChips .chip").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      render();
    });
  });
  document.querySelectorAll("#axisRow button").forEach(function (b) {
    b.addEventListener("click", function () {
      axis = b.getAttribute("data-axis");
      document.querySelectorAll("#axisRow button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      render();
    });
  });
  if (stage) {
    $("motionT").addEventListener("input", render);
    render();
  }
})();
"""

EXTRA_CSS += r"""
  #cuboid.hl-face .f-face polygon { fill: #e8c99a; fill-opacity: .75; }
  #cuboid.hl-edge .f-face polygon { fill: none; }
  #cuboid.hl-edge .f-edge line { stroke: #a3541f; stroke-width: 3.2; }
  #cuboid.hl-vertex .f-face polygon { fill: none; }
"""
