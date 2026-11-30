# -*- coding: utf-8 -*-
"""6.3.1 角的概念"""

TITLE = "角的概念"
SUBTITLE = "角有静、动两种看法；写法有四种；度量是 60 进制。角的大小只跟「张开多少」有关，跟边画多长无关。"

GOAL = "本节追三件事：能用两种方式说清什么是角；会四种表示并知道什么时候不能只写 ∠O；会度、分、秒的换算，且不按十进制算。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>两种定义：看两条射线，也看旋转</h2></div>
    <p class="sec-sub">拖动滑块让射线 OB 绕顶点 O 旋转，从 0° 一直转到 360°。</p>
    <div class="card">
      <div class="stage stage--tall"><svg id="angleStage" viewBox="0 0 480 320" role="img" aria-label="角的旋转定义"></svg></div>
      <div class="slider-row">
        <label for="angleSlider">旋转角</label>
        <input id="angleSlider" type="range" min="0" max="360" step="1" value="60">
        <span class="slider-val" id="angleVal">60°</span>
      </div>
      <div class="readout" id="angleReadout">∠AOB = 60°<small>静态看：由两条有公共端点的射线组成；动态看：一条射线绕端点旋转形成</small></div>
      <p class="note"><b>两个特殊角：</b>终止位置与起始位置成一条直线时，是<b>平角</b> 180°；继续旋转到两条边重合时，是<b>周角</b> 360°。它们都不是「没有角」，只是边到了特殊位置。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>四种表示：顶点字母在中间，∠O 有条件</h2></div>
    <p class="sec-sub">切换顶点处角的个数，看「∠O」还能不能用。</p>
    <div class="card">
      <div class="opt-row" id="vertexModes">
        <button type="button" class="is-on" data-vm="one">顶点处只有 1 个角</button>
        <button type="button" data-vm="three">顶点处有 3 个角</button>
      </div>
      <div class="stage"><svg id="vertexStage" viewBox="0 0 480 260" role="img" aria-label="角的表示"></svg></div>
      <div class="readout" id="vertexReadout">顶点 O 处只有一个角，可以记作 ∠O<small>也可以记作 ∠AOB、∠BOA、∠α、∠1</small></div>
      <table class="mirror">
        <tr><th>表示</th><th>写法</th><th>使用条件</th></tr>
        <tr><td>三个字母</td><td>∠AOB 或 ∠BOA</td><td><b>顶点字母必须写在中间</b></td></tr>
        <tr><td>一个字母</td><td>∠O</td><td>顶点处<b>只有一个角</b></td></tr>
        <tr><td>希腊字母</td><td>∠α</td><td>图上要标出 α</td></tr>
        <tr><td>数字</td><td>∠1</td><td>图上要标出 1</td></tr>
      </table>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>度量：量角器的「对中、重合、读数」</h2></div>
    <p class="sec-sub">拖滑块转动红色射线，绿色刻度是量角器的读数。</p>
    <div class="card">
      <div class="stage stage--tall"><svg id="protStage" viewBox="0 0 480 300" role="img" aria-label="量角器读数"></svg></div>
      <div class="slider-row">
        <label for="protSlider">射线位置</label>
        <input id="protSlider" type="range" min="0" max="180" step="1" value="55">
        <span class="slider-val" id="protVal">55°</span>
      </div>
      <div class="readout" id="protReadout">读数是 55°<small>对中：量角器中心对准顶点；重合：0 刻度线与一边重合；读数：看另一边落在哪条刻度上</small></div>
      <p class="note"><b>单位：</b>1 周角 = 360°，1 平角 = 180°，1° = 60′，1′ = 60″。以度、分、秒为单位的角的度量制叫<b>角度制</b>。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>度分秒换算：大化小乘 60，小化大除 60</h2></div>
    <p class="sec-sub">两个方向都试一次。注意 1° = 60′，不是 100′。</p>
    <div class="card">
      <div class="grid2">
        <div>
          <p><b>度 → 度分秒</b></p>
          <div class="calc">
            <label for="degIn">度数（可带小数）</label>
            <input id="degIn" type="number" step="0.01" value="1.45">
          </div>
          <div class="blankwrap"><button class="btn" type="button" id="degBtn">换算</button></div>
          <div class="readout" id="degOut">1.45° = 1°27′0″<small>0.45° × 60 = 27′</small></div>
        </div>
        <div>
          <p><b>度分秒 → 度</b></p>
          <div class="calc">
            <label for="dIn">度</label><input id="dIn" type="number" step="1" value="15">
            <label for="mIn">分</label><input id="mIn" type="number" step="1" value="48">
            <label for="sIn">秒</label><input id="sIn" type="number" step="1" value="36">
          </div>
          <div class="blankwrap"><button class="btn" type="button" id="dmsBtn">换算</button></div>
          <div class="readout" id="dmsOut">15°48′36″ = 15.81°<small>48′ = 0.8°，36″ = 0.01°</small></div>
        </div>
      </div>
      <p class="note"><b>教材数据核对：</b>1.45° = 87′ = 5220″；1800″ = 30′ = 0.5°；25.72° = 25°43′12″；15°48′36″ = 15.81°。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>角的大小与边画多长无关</h2></div>
    <p class="sec-sub">两个滑块：一个改边的长度，一个改开口。看读数只跟谁变。</p>
    <div class="card">
      <div class="stage"><svg id="sizeStage" viewBox="0 0 480 280" role="img" aria-label="角的大小与边长无关"></svg></div>
      <div class="slider-row">
        <label for="edgeLen">边的长度</label>
        <input id="edgeLen" type="range" min="60" max="210" step="1" value="150">
        <span class="slider-val" id="edgeLenVal">150</span>
      </div>
      <div class="slider-row">
        <label for="openAngle">张开的度数</label>
        <input id="openAngle" type="range" min="10" max="160" step="1" value="50">
        <span class="slider-val" id="openAngleVal">50°</span>
      </div>
      <div class="readout" id="sizeReadout">角 = 50°，边长改变不影响角的大小<small>角的大小只与两边张开的程度有关</small></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>图形语言与依据意识</h2></div>
    <p class="sec-sub">三个判断，外加两个依据填空。</p>
    <div class="card">
      <p class="qline">1. 平角的两条边在同一条直线上。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">对</button>
        <button type="button" data-ok="0">错</button>
        <div class="pick__fb" data-fb="平角是 180°，两条边成一条直线。">平角是 180°，两条边成一条直线。</div>
      </div>
      <p class="qline mt">2. 周角就是一条射线，没有角。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">错</button>
        <div class="pick__fb" data-fb="周角是 360°，两条边重合，但它仍然是一个角。">周角是 360°，两条边重合，但它仍然是一个角。</div>
      </div>
      <p class="qline mt">3. 把角的两边画得更长，角就变大了。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">错</button>
        <div class="pick__fb" data-fb="边是射线，本来就可以无限延伸；角的度数只看张开程度。">边是射线，本来就可以无限延伸；角的度数只看张开程度。</div>
      </div>
      <p class="qline mt">4. 一个角是平角，依据是（　）
        <select class="blank" data-ans="平角定义">
          <option value="">选依据</option>
          <option value="平角定义">平角定义</option>
          <option value="两点确定一条直线">两点确定一条直线</option>
          <option value="等式性质">等式性质</option>
        </select>
      </p>
      <p class="qline mt">5. 1° = 60′，依据是（　）
        <select class="blank" data-ans="角度制的规定">
          <option value="">选依据</option>
          <option value="角度制的规定">角度制的规定</option>
          <option value="平角定义">平角定义</option>
          <option value="等量代换">等量代换</option>
        </select>
      </p>
      <p class="note"><b>提醒：</b>度分秒是<b>规定</b>，不是推导出来的。所以换算时不能问「为什么不是 100」，只能记住 60 进制。</p>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>数角：n 条射线能组成多少个角</h2></div>
    <p class="sec-sub">从一点出发画 n 条射线，任意两条都能组成一个角。拖滑块看角数怎么长。</p>
    <div class="card">
      <div class="stage"><svg id="countStage" viewBox="0 0 480 260" role="img" aria-label="数角"></svg></div>
      <div class="slider-row">
        <label for="rayCount">射线条数 n</label>
        <input id="rayCount" type="range" min="2" max="6" step="1" value="3">
        <span class="slider-val" id="rayCountVal">3 条</span>
      </div>
      <div class="readout" id="countReadout">3 条射线，共 3 个角<small>n(n−1)/2 = 3×2/2 = 3</small></div>
      <p class="note"><b>怎么来的：</b>每条射线都能和其余 (n−1) 条各组成一个角，一共 n(n−1) 次；但每个角被数了两次（两条边各算一次），所以要除以 2。</p>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>顶点处有多个角仍写 ∠O</h3><p>∠O 只在顶点处<b>只有一个角</b>时可用；否则要用三个字母或数字。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>度分秒按十进制算</h3><p>1° = 60′，1′ = 60″。1.5° 是 1°30′，不是 1°50′。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>角的大小与边长有关</h3><p>边是射线，可以无限延伸；<b>角只看张开程度</b>。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>射线 AB 与射线 BA 混用</h3><p>端点不同、方向相反；写角时也要注意顶点字母在中间。</p></div>
    </div>
  </section>

  <section id="s09">
    <div class="sec-head"><span class="sec-no">09</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：角有<b>静、动</b>两种看法；表示看<b>顶点位置</b>；度量是<b>60 进制</b>。角的大小只跟张开程度有关。
      <p class="transfer"><b>最容易丢分的地方：</b>多个角仍写 ∠O；度分秒按十进制；认为边越长角越大；平角、周角说成「没有角」。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 3 题（3 分）：矩形纸片剪正五边形，求角度 → 用到正五边形内角 <b>108°</b> 的角度计算。<br>
        2025 第 13 题（3 分）：正十二面体展开图，求 ∠α → <b>36°</b>（360°−3×108°）。<br>
        这两题都不考「角的概念」本身，但都要先会角度的加减与周角 360°。
      </div>
      <p class="transfer"><b>命题落点：</b>度分秒与角度计算是后续三角形、四边形、圆的工具。本节不单独出题，但算错 1° = 60′ 会在后面每一道角度题里连锁失分。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">10</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列关于角的说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 角的两边是两条线段</button>
          <button type="button" data-ok="1">B. 角是由两条有公共端点的射线组成的图形</button>
          <button type="button" data-ok="0">C. 角的大小与边画得长短有关</button>
          <button type="button" data-ok="0">D. 平角就是一条直线</button>
        </div>
        <div class="q__fb"><b>解析：</b>角的两边是射线；角的大小只看张开程度；平角是 180° 的角，不是直线本身。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 顶点 O 处有三个角，下列表示正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∠O</button>
          <button type="button" data-ok="1">B. ∠AOB</button>
          <button type="button" data-ok="0">C. ∠ABO</button>
          <button type="button" data-ok="0">D. ∠OAB</button>
        </div>
        <div class="q__fb"><b>解析：</b>顶点处有多个角时不能只写 ∠O；三个字母表示时顶点字母必须在中间，所以是 ∠AOB。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 1.45° 等于（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1°45′</button>
          <button type="button" data-ok="1">B. 1°27′</button>
          <button type="button" data-ok="0">C. 1°4′5″</button>
          <button type="button" data-ok="0">D. 145′</button>
        </div>
        <div class="q__fb"><b>解析：</b>0.45° × 60 = 27′，所以 1.45° = 1°27′ = 87′ = 5220″。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 1800″ 等于（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 30′ = 0.5°</button>
          <button type="button" data-ok="0">B. 18′ = 0.3°</button>
          <button type="button" data-ok="0">C. 180′ = 3°</button>
          <button type="button" data-ok="0">D. 30′ = 3°</button>
        </div>
        <div class="q__fb"><b>解析：</b>1800″ ÷ 60 = 30′，30′ ÷ 60 = 0.5°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 从一点出发画 5 条射线，共能组成（　）个角</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 5</button>
          <button type="button" data-ok="0">B. 9</button>
          <button type="button" data-ok="1">C. 10</button>
          <button type="button" data-ok="0">D. 20</button>
        </div>
        <div class="q__fb"><b>解析：</b>n(n−1)/2 = 5×4/2 = 10。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.3.1</h2>
  <p>2024 人教版七上第 6 章 6.3.1，教材约 1 课时。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>理解角的静态、动态两种定义；掌握四种表示法与 ∠O 的使用条件；会度分秒换算；知道角的大小与边长无关。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「把你的两根手指当成角的两条边。手指伸得再长，角度变了吗？没有。变的是张开的程度。所以角的大小和边画多长没关系。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「角的两条边是线段还是射线？」期望：射线。</li>
    <li>「顶点处有三个角，能写 ∠O 吗？」期望：不能，要用三个字母。</li>
    <li>「∠AOB 和 ∠BOA 是同一个角吗？」期望：是，顶点都在中间。</li>
    <li>「1.5° 是多少分？」期望：90′，不是 50′。</li>
    <li>「周角是一条射线吗？」期望：不是，周角是 360° 的角。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：拖到 180°、360°，看平角与周角。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：度分秒换算，专治按十进制算。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s07" data-note="挑战例：数角公式 n(n−1)/2。">挑战例</button>
  </div>
  <p id="presetNote">标准例：旋转定义；易错例：度分秒；挑战例：数角。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「边画长一点，角就大一点。」→ 用双滑块演示：边长变，读数不变。</li>
    <li>「1.45° 就是 1°45′。」→ 0.45×60=27，按 60 进制算。</li>
    <li>「周角没有角。」→ 拖到 360°，两条边重合但确实转了一整圈。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：定义（静/动）、表示（顶点在中间）、换算（×60 / ÷60）。题单 5 题：定义、表示、换算两个方向、数角。</p>

  <h3>课后 1 题</h3>
  <p>把 25.72° 化成度分秒。答：25°43′12″（0.72×60=43.2′，0.2×60=12″）。</p>

  <h3>长春落点</h3>
  <p>2024 第 3 题（正五边形内角 108°）、2025 第 13 题（正十二面体展开图 36°）都要用角度加减与周角 360°，度分秒是底层工具。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  /* 01 旋转定义 */
  var as = $("angleStage");
  if (as) {
    var CX = 240, CY = 250, R = 150;
    var g = C6.svg("g", {}, as);
    var arc = C6.svg("path", { fill: "#f3dfc0", "fill-opacity": .55, stroke: "#b9863c", "stroke-width": 1.5 }, g);
    var oa = C6.svg("line", { x1: CX, y1: CY, x2: CX + R, y2: CY, stroke: "#a3541f", "stroke-width": 3 }, g);
    var ob = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g);
    C6.svg("circle", { cx: CX, cy: CY, r: 6, fill: "#83401a" }, g);
    C6.svg("text", { x: CX - 4, y: CY + 26, "font-size": 15, fill: "#83401a" }, g).textContent = "O";
    C6.svg("text", { x: CX + R - 12, y: CY - 10, "font-size": 15, fill: "#83401a" }, g).textContent = "A";
    var tB = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g); tB.textContent = "B";
    var tAng = C6.svg("text", { "font-size": 16, fill: "#a33b24", "text-anchor": "middle" }, g);
    function updAngle() {
      var th = Number($("angleSlider").value);
      $("angleVal").textContent = th + "°";
      var p = C6.polar(CX, CY, R, th);
      ob.setAttribute("x1", CX); ob.setAttribute("y1", CY);
      ob.setAttribute("x2", p[0]); ob.setAttribute("y2", p[1]);
      tB.setAttribute("x", p[0] + 8); tB.setAttribute("y", p[1] - 8);
      if (th <= 0.5) {
        arc.setAttribute("d", "");
      } else if (th >= 359.5) {
        arc.setAttribute("d", "M" + (CX + 54) + " " + CY + " A54 54 0 1 0 " + (CX - 54) + " " + CY + " A54 54 0 1 0 " + (CX + 54) + " " + CY);
      } else {
        var p2 = C6.polar(CX, CY, 54, th);
        arc.setAttribute("d", "M" + (CX + 54) + " " + CY + " A54 54 0 " + (th > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1] + " L" + CX + " " + CY + " Z");
      }
      var mp = C6.polar(CX, CY, 78, th / 2);
      tAng.setAttribute("x", mp[0]); tAng.setAttribute("y", mp[1] + 5);
      tAng.textContent = th >= 359.5 ? "360°" : (th <= 0.5 ? "" : th + "°");
      var extra;
      if (th >= 359.5) extra = "这是周角：两条边重合，但确实旋转了一整圈";
      else if (Math.abs(th - 180) < 0.5) extra = "这是平角：两条边成一条直线，180°";
      else extra = "∠AOB = " + th + "°";
      $("angleReadout").innerHTML = extra + "<small>静态看：由两条有公共端点的射线组成；动态看：一条射线绕端点旋转形成</small>";
    }
    $("angleSlider").addEventListener("input", updAngle);
    updAngle();
  }

  /* 02 表示 */
  var vs = $("vertexStage");
  if (vs) {
    var mode = "one";
    function drawVertex() {
      vs.innerHTML = "";
      var ox = 200, oy = 200, r = 150;
      var rays = mode === "one" ? [10, 70] : [10, 40, 70];
      rays.forEach(function (deg, i) {
        var p = C6.polar(ox, oy, r, deg);
        C6.svg("line", { x1: ox, y1: oy, x2: p[0], y2: p[1], stroke: "#a3541f", "stroke-width": 3 }, vs);
        C6.svg("text", { x: p[0] + 6, y: p[1] - 6, "font-size": 15, fill: "#83401a" }, vs).textContent = ["A", "B", "C"][i];
      });
      C6.svg("circle", { cx: ox, cy: oy, r: 6, fill: "#83401a" }, vs);
      C6.svg("text", { x: ox - 18, y: oy - 10, "font-size": 15, fill: "#83401a" }, vs).textContent = "O";
      if (mode === "one") {
        $("vertexReadout").innerHTML = "顶点 O 处只有一个角，可以记作 ∠O<small>也可以记作 ∠AOB、∠BOA、∠α、∠1</small>";
      } else {
        C6.svg("text", { x: ox + 70, y: oy - 52, "font-size": 13, fill: "#a33b24" }, vs).textContent = "三个角都要用三个字母或数字区分";
        $("vertexReadout").innerHTML = "顶点 O 处有 3 个角，<b>不能</b>只写 ∠O<small>要写 ∠AOB、∠BOC、∠AOC，或标 ∠1、∠2、∠3</small>";
      }
    }
    document.querySelectorAll("#vertexModes button").forEach(function (b) {
      b.addEventListener("click", function () {
        mode = b.getAttribute("data-vm");
        document.querySelectorAll("#vertexModes button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        drawVertex();
      });
    });
    drawVertex();
  }

  /* 03 量角器 */
  var ps = $("protStage");
  if (ps) {
    var PC = 240, PY = 250, PR = 190;
    var g2 = C6.svg("g", {}, ps);
    C6.svg("path", { d: "M" + (PC - PR) + " " + PY + " A" + PR + " " + PR + " 0 0 1 " + (PC + PR) + " " + PY, fill: "#fffdf5", stroke: "#c9b393", "stroke-width": 1.5 }, g2);
    for (var d = 0; d <= 180; d += 5) {
      var p1 = C6.polar(PC, PY, PR, d), p2 = C6.polar(PC, PY, PR - (d % 30 === 0 ? 18 : (d % 10 === 0 ? 11 : 6)), d);
      C6.svg("line", { x1: p1[0], y1: p1[1], x2: p2[0], y2: p2[1], stroke: d % 30 === 0 ? "#8a6d45" : "#c9b393", "stroke-width": d % 30 === 0 ? 1.4 : .9 }, g2);
      if (d % 30 === 0) {
        var lp = C6.polar(PC, PY, PR - 30, d);
        C6.svg("text", { x: lp[0], y: lp[1] + 4, "font-size": 11, fill: "#8a6d45", "text-anchor": "middle" }, g2).textContent = d;
      }
    }
    C6.svg("line", { x1: PC, y1: PY, x2: PC + PR, y2: PY, stroke: "#6b5738", "stroke-width": 2 }, g2);
    C6.svg("circle", { cx: PC, cy: PY, r: 5, fill: "#83401a" }, g2);
    var ray = C6.svg("line", { stroke: "#a33b24", "stroke-width": 3 }, g2);
    var arc2 = C6.svg("path", { fill: "none", stroke: "#4f6b3a", "stroke-width": 2.5 }, g2);
    function updProt() {
      var th = Number($("protSlider").value);
      $("protVal").textContent = th + "°";
      var p = C6.polar(PC, PY, PR - 10, th);
      ray.setAttribute("x1", PC); ray.setAttribute("y1", PY);
      ray.setAttribute("x2", p[0]); ray.setAttribute("y2", p[1]);
      var a1 = C6.polar(PC, PY, 70, 0), a2 = C6.polar(PC, PY, 70, th);
      arc2.setAttribute("d", th < 1 ? "" : "M" + a1[0] + " " + a1[1] + " A70 70 0 0 0 " + a2[0] + " " + a2[1]);
      $("protReadout").innerHTML = "读数是 " + th + "°<small>对中：量角器中心对准顶点；重合：0 刻度线与一边重合；读数：看另一边落在哪条刻度上</small>";
    }
    $("protSlider").addEventListener("input", updProt);
    updProt();
  }

  /* 04 换算 */
  function gcdFix(d, m, s) {
    if (s >= 60) { s -= 60; m += 1; }
    if (m >= 60) { m -= 60; d += 1; }
    return [d, m, s];
  }
  if ($("degBtn")) {
    $("degBtn").addEventListener("click", function () {
      var x = Number($("degIn").value);
      if (isNaN(x)) { $("degOut").textContent = "请输入数字"; return; }
      var d = Math.floor(x);
      var rem = (x - d) * 60;
      var m = Math.floor(rem);
      var s = Math.round((rem - m) * 60);
      var r = gcdFix(d, m, s);
      $("degOut").innerHTML = fmt(x) + "° = " + r[0] + "°" + r[1] + "′" + r[2] + "″<small>" +
        fmt(x) + "° = " + fmt(x * 60) + "′ = " + fmt(x * 3600) + "″</small>";
    });
    $("dmsBtn").addEventListener("click", function () {
      var d = Number($("dIn").value) || 0, m = Number($("mIn").value) || 0, s = Number($("sIn").value) || 0;
      var x = d + m / 60 + s / 3600;
      $("dmsOut").innerHTML = d + "°" + m + "′" + s + "″ = " + fmt(x) + "°<small>" +
        m + "′ = " + fmt(m / 60) + "°，" + s + "″ = " + fmt(s / 3600) + "°</small>";
    });
  }

  /* 05 边长与角 */
  var zs = $("sizeStage");
  if (zs) {
    var O = { x: 110, y: 210 };
    var g3 = C6.svg("g", {}, zs);
    var l1 = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g3);
    var l2 = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g3);
    var arc3 = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2.2 }, g3);
    C6.svg("circle", { cx: O.x, cy: O.y, r: 5, fill: "#83401a" }, g3);
    var tOp = C6.svg("text", { "font-size": 15, fill: "#a33b24" }, g3);
    function updSize() {
      var len = Number($("edgeLen").value);
      var ang = Number($("openAngle").value);
      $("edgeLenVal").textContent = len;
      $("openAngleVal").textContent = ang + "°";
      var p1 = C6.polar(O.x, O.y, len, 0);
      var p2 = C6.polar(O.x, O.y, len, ang);
      l1.setAttribute("x1", O.x); l1.setAttribute("y1", O.y); l1.setAttribute("x2", p1[0]); l1.setAttribute("y2", p1[1]);
      l2.setAttribute("x1", O.x); l2.setAttribute("y1", O.y); l2.setAttribute("x2", p2[0]); l2.setAttribute("y2", p2[1]);
      var a1 = C6.polar(O.x, O.y, 46, 0), a2 = C6.polar(O.x, O.y, 46, ang);
      arc3.setAttribute("d", "M" + a1[0] + " " + a1[1] + " A46 46 0 0 0 " + a2[0] + " " + a2[1]);
      var mp = C6.polar(O.x, O.y, 66, ang / 2);
      tOp.setAttribute("x", mp[0]); tOp.setAttribute("y", mp[1] + 5); tOp.textContent = ang + "°";
      $("sizeReadout").innerHTML = "角 = " + ang + "°，边长 " + len + "<small>边长只影响画出来的长短，不影响角的度数</small>";
    }
    $("edgeLen").addEventListener("input", updSize);
    $("openAngle").addEventListener("input", updSize);
    updSize();
  }

  /* 07 数角 */
  var cts = $("countStage");
  if (cts) {
    var getN = function () { return Number($("rayCount").value); };
    function drawCount() {
      cts.innerHTML = "";
      var n = getN(), ox = 200, oy = 240, r = 190;
      $("rayCountVal").textContent = n + " 条";
      for (var i = 0; i < n; i++) {
        var deg = n === 1 ? 0 : i * 150 / (n - 1);
        var p = C6.polar(ox, oy, r, deg);
        C6.svg("line", { x1: ox, y1: oy, x2: p[0], y2: p[1], stroke: "#a3541f", "stroke-width": 2.4 }, cts);
      }
      C6.svg("circle", { cx: ox, cy: oy, r: 5, fill: "#83401a" }, cts);
      var total = n * (n - 1) / 2;
      $("countReadout").innerHTML = n + " 条射线，共 " + total + " 个角<small>n(n−1)/2 = " + n + "×" + (n - 1) + "/2 = " + total + "</small>";
    }
    $("rayCount").addEventListener("input", drawCount);
    drawCount();
  }
})();
"""
