# -*- coding: utf-8 -*-
"""6.2.1 直线、射线、线段"""

TITLE = "直线、射线、线段"
SUBTITLE = "三条线只差「端点个数」和「延伸方向」，但符号语言从这里开始变严：射线 AB 与射线 BA 不是同一条。"

GOAL = "本节只追三件事：能说清直线、射线、线段的区别；会用字母正确表示它们；知道「两点确定一条直线」里「确定」是存在且唯一。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三线对照：端点、延伸、能否度量</h2></div>
    <p class="sec-sub">点按钮切换三条线，对照下面这张表看差异。</p>
    <div class="card">
      <div class="chips" id="lineChips">
        <button class="chip is-on" type="button" data-line="straight">直线</button>
        <button class="chip" type="button" data-line="ray">射线</button>
        <button class="chip" type="button" data-line="segment">线段</button>
      </div>
      <div class="stage"><svg id="lineStage" viewBox="0 0 480 140" role="img" aria-label="直线射线线段对照"></svg></div>
      <div class="readout" id="lineInfo">直线：没有端点，向两方无限延伸，不能度量<small>表示：直线 AB 或直线 BA，也可记作直线 l</small></div>
      <table class="mirror">
        <tr><th>名称</th><th>端点个数</th><th>延伸方向</th><th>能否度量</th><th>表示</th></tr>
        <tr><td>直线</td><td>0</td><td>向两方无限延伸</td><td>不能</td><td>直线 AB / 直线 BA / 直线 l</td></tr>
        <tr><td>射线</td><td>1</td><td>向一方无限延伸</td><td>不能</td><td>射线 OA（端点在前）</td></tr>
        <tr><td>线段</td><td>2</td><td>不延伸</td><td>能</td><td>线段 AB / 线段 BA / 线段 a</td></tr>
      </table>
      <p class="note"><b>关系：</b>线段向一方无限延伸得到射线，向两方无限延伸得到直线；射线和线段都是直线的一部分。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>两点确定一条直线：拖一拖，看什么时候不唯一</h2></div>
    <p class="sec-sub">拖动 A、B 两个点。两点不重合时，经过它们的直线只有一条；把 B 拖到 A 上，会发生什么？</p>
    <div class="card">
      <div class="stage stage--tall"><svg id="throughStage" viewBox="0 0 640 340" role="img" aria-label="两点确定一条直线"></svg></div>
      <div class="readout" id="throughReadout">两点不重合，经过 A、B 的直线有且只有 1 条<small>「确定」= 存在 + 唯一</small></div>
      <p class="note"><b>为什么非要「两个不同的点」：</b>只给一个点，经过它的直线有无数条；两个点重合，本质上还是只给了一个点。条件少一点，结论就从「唯一」变成「无数」。</p>
      <p class="note"><b>教材原话：</b>经过两点有一条直线，并且只有一条直线。简单说成「两点确定一条直线」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>表示法：哪些写法对，哪些写法错</h2></div>
    <p class="sec-sub">六个判断，逐个选。符号语言是几何的第一道门槛，写错就要扣分。</p>
    <div class="card">
      <p class="qline">1. 直线 AB 与直线 BA 是同一条直线。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">对</button>
        <button type="button" data-ok="0">错</button>
        <div class="pick__fb" data-fb="直线没有方向，两个字母顺序可以交换。">直线没有方向，两个字母顺序可以交换。</div>
      </div>
      <p class="qline mt">2. 射线 AB 与射线 BA 是同一条射线。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">错</button>
        <div class="pick__fb" data-fb="射线 AB 端点是 A，射线 BA 端点是 B，方向相反，不是同一条。">射线 AB 端点是 A，射线 BA 端点是 B，方向相反，不是同一条。</div>
      </div>
      <p class="qline mt">3. 表示射线时，端点的字母必须写在前面。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">对</button>
        <button type="button" data-ok="0">错</button>
        <div class="pick__fb" data-fb="射线 OA 表示端点是 O、经过 A 的射线，端点必须在前。">射线 OA 表示端点是 O、经过 A 的射线，端点必须在前。</div>
      </div>
      <p class="qline mt">4. 线段 AB 也可以写成线段 BA。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">对</button>
        <button type="button" data-ok="0">错</button>
        <div class="pick__fb" data-fb="线段没有方向，两个字母可以交换。">线段没有方向，两个字母可以交换。</div>
      </div>
      <p class="qline mt">5. 「延长射线 AB」这个说法是正确的。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">对</button>
        <button type="button" data-ok="1">错</button>
        <div class="pick__fb" data-fb="射线本来就向一方无限延伸，不需要「延长」；只能说延长线段或反向延长线段。">射线本来就向一方无限延伸，不需要「延长」；只能说延长线段或反向延长线段。</div>
      </div>
      <p class="qline mt">6. 用两个大写字母表示直线时，前面要写「直线」两个字。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">对</button>
        <button type="button" data-ok="0">错</button>
        <div class="pick__fb" data-fb="只写 AB 无法判断是直线、射线还是线段，必须带名称。">只写 AB 无法判断是直线、射线还是线段，必须带名称。</div>
      </div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>点与直线、两条直线相交</h2></div>
    <p class="sec-sub">拖点 P 和直线 m 的两个控制点，看点与直线的位置关系、两条直线有没有交点。</p>
    <div class="card">
      <div class="stage stage--tall"><svg id="posStage" viewBox="0 0 640 340" role="img" aria-label="点与直线、两直线相交"></svg></div>
      <div class="readout" id="posReadout">点 P 在直线 l 外；直线 l 与直线 m 相交于点 Q<small>两条不同的直线只有一个公共点时，称这两条直线相交</small></div>
      <p class="note"><b>说法要完整：</b>「点 P 在直线 l 外」也可以说「直线 l 不经过点 P」；「点 P 在直线 l 上」也可以说「直线 l 经过点 P」。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>延长与反向延长：方向写错，图就画反</h2></div>
    <p class="sec-sub">线段 AB，A 在左、B 在右。点按钮看两种延长分别往哪边。</p>
    <div class="card">
      <div class="opt-row" id="extModes">
        <button type="button" class="is-on" data-ext="ab">延长线段 AB</button>
        <button type="button" data-ext="ba">反向延长线段 AB</button>
      </div>
      <div class="stage"><svg id="extStage" viewBox="0 0 480 160" role="img" aria-label="延长线段"></svg></div>
      <div class="readout" id="extReadout">延长线段 AB：从 A 到 B 的方向继续延伸<small>得到射线 AB，B 是端点这一侧的起点</small></div>
      <p class="note"><b>记法：</b>「延长线段 AB」是按 A→B 的方向延长，越过 B 继续走；「反向延长线段 AB」是朝相反方向，越过 A 继续走，也就是「延长线段 BA」。</p>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>图形语言：把话画成图</h2></div>
    <p class="sec-sub">三组，选完看理由。</p>
    <div class="card">
      <p class="qline">1. 「点 C 在直线 AB 外」应该画成（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">点 C 画在直线 AB 上</button>
        <button type="button" data-ok="1">点 C 画在直线 AB 旁边，不在线上</button>
        <button type="button" data-ok="0">点 C 与点 A 重合</button>
        <div class="pick__fb" data-fb="「在直线外」就是直线不经过这个点，图上点要离开直线。">「在直线外」就是直线不经过这个点，图上点要离开直线。</div>
      </div>
      <p class="qline mt">2. 「延长线段 AB 到点 C」的意思是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">从 A 经 B 继续延伸，C 在 B 的外侧</button>
        <button type="button" data-ok="0">从 B 经 A 继续延伸，C 在 A 的外侧</button>
        <button type="button" data-ok="0">在线段 AB 中间取一点 C</button>
        <div class="pick__fb" data-fb="「延长 AB」按 A→B 方向，所以 C 落在 B 的外侧。">「延长 AB」按 A→B 方向，所以 C 落在 B 的外侧。</div>
      </div>
      <p class="qline mt">3. 两条直线相交，图上必须画出（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">一个公共点，并标出交点</button>
        <button type="button" data-ok="0">两个公共点</button>
        <button type="button" data-ok="0">不需要公共点</button>
        <div class="pick__fb" data-fb="两条不同的直线只有一个公共点，这个点叫交点。">两条不同的直线只有一个公共点，这个点叫交点。</div>
      </div>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>依据意识：这句话的依据是哪一条</h2></div>
    <p class="sec-sub">本节只有一条基本事实，但要用准。</p>
    <div class="card">
      <p class="qline">1. 木工要在木板上弹一条墨线，先定两个点，依据是（　）
        <select class="blank" data-ans="两点确定一条直线">
          <option value="">选依据</option>
          <option value="两点确定一条直线">两点确定一条直线</option>
          <option value="两点之间线段最短">两点之间线段最短</option>
          <option value="线段可以度量">线段可以度量</option>
        </select>
      </p>
      <p class="qline mt">2. 建筑工人砌墙时，先在两端立桩拉线，依据是（　）
        <select class="blank" data-ans="两点确定一条直线">
          <option value="">选依据</option>
          <option value="两点确定一条直线">两点确定一条直线</option>
          <option value="两点之间线段最短">两点之间线段最短</option>
          <option value="经过一点的直线只有一条">经过一点的直线只有一条</option>
        </select>
      </p>
      <p class="note"><b>注意：</b>「经过一点的直线只有一条」是错的，经过一点有无数条。基本事实的表述里「两点」和「只有一条」都不能少。</p>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>射线 AB 与射线 BA 混用</h3><p>端点不同、方向相反，<b>不是同一条</b>。射线必须端点字母在前。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>说「延长射线」</h3><p>射线本来就无限延伸，<b>不能延长</b>；只有线段才能延长或反向延长。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>直线可以度量</h3><p>直线向两方无限延伸，<b>不能度量长度</b>；能量的是线段。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>「确定」只理解成「存在」</h3><p>「两点确定一条直线」包含<b>存在且唯一</b>两层，少一层都不完整。</p></div>
    </div>
  </section>

  <section id="s09">
    <div class="sec-head"><span class="sec-no">09</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三条线的差别只有两点：<b>端点几个、往哪延伸</b>。符号语言三条规矩：直线可交换、射线端点在前、线段可交换。
      <p class="transfer"><b>最容易丢分的地方：</b>射线 AB 与 BA 混用；说「延长射线」；把直线当可度量；「确定」只答「存在」。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2023 第 7 题（3 分）：尺规作 ∠MAN 的平分线，判断结论 → 起点就是「射线」与「角的平分线」的符号表达。<br>
        2021 第 7 题、2024 第 7 题（各 3 分）：尺规作图，都要先画射线，再在射线上截取。<br>
        2025 第 7 题（3 分）：折叠问题，图形语言与位置关系是读题前提。
      </div>
      <p class="transfer"><b>命题落点：</b>本节不单独出大题，但「画射线 → 截取 → 标点」是尺规作图的第一步；射线写法错、端点弄反，作图题就会整段失分。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">10</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 射线 AB 与射线 BA 是同一条射线</button>
          <button type="button" data-ok="1">B. 直线 AB 与直线 BA 是同一条直线</button>
          <button type="button" data-ok="0">C. 直线可以度量长度</button>
          <button type="button" data-ok="0">D. 线段可以向两方无限延伸</button>
        </div>
        <div class="q__fb"><b>解析：</b>直线无方向，AB 与 BA 相同；射线端点不同则不同；直线不可度量；线段不延伸。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 「两点确定一条直线」中「确定」的含义是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只有存在</button>
          <button type="button" data-ok="0">B. 只有唯一</button>
          <button type="button" data-ok="1">C. 既存在又唯一</button>
          <button type="button" data-ok="0">D. 可以画很多条</button>
        </div>
        <div class="q__fb"><b>解析：</b>经过两点有一条直线（存在），并且只有一条（唯一）。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 经过一点可以画（　）条直线</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1</button>
          <button type="button" data-ok="0">B. 2</button>
          <button type="button" data-ok="1">C. 无数</button>
          <button type="button" data-ok="0">D. 0</button>
        </div>
        <div class="q__fb"><b>解析：</b>只给一个点，方向可以任意，所以有无数条；给两个不同的点才唯一。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列语句正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 延长射线 OA</button>
          <button type="button" data-ok="0">B. 反向延长直线 AB</button>
          <button type="button" data-ok="1">C. 延长线段 AB 到点 C</button>
          <button type="button" data-ok="0">D. 延长线段 AB 与延长线段 BA 方向相同</button>
        </div>
        <div class="q__fb"><b>解析：</b>射线、直线本来就无限延伸，不能延长；延长 AB 朝 B 方向，延长 BA 朝 A 方向，方向相反。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 两条不同的直线相交，公共点的个数是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 0 个</button>
          <button type="button" data-ok="1">B. 1 个</button>
          <button type="button" data-ok="0">C. 2 个</button>
          <button type="button" data-ok="0">D. 无数个</button>
        </div>
        <div class="q__fb"><b>解析：</b>两条不同的直线只有一个公共点，这个点叫交点；若有两个公共点，两条直线就重合了。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.2.1</h2>
  <p>2024 人教版七上第 6 章 6.2.1，教材约 1 课时。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>掌握直线、射线、线段的区别与表示；理解「两点确定一条直线」中「确定」的两层含义；会判断点与直线的位置关系、两条直线相交；会画延长线与反向延长线。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「我在纸上点一个点，你能画几条直线经过它？无数条。再点一个点呢？只剩一条。所以『两点确定一条直线』里，两个点必须是不同的两个点。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「射线 AB 和射线 BA 一样吗？」期望：不一样，端点不同、方向相反。</li>
    <li>「直线 AB 和直线 BA 呢？」期望：一样，直线没有方向。</li>
    <li>「能不能说延长射线 OA？」期望：不能，射线本来就无限延伸。</li>
    <li>「经过一点能画几条直线？」期望：无数条。</li>
    <li>「『确定』是什么意思？」期望：存在且唯一。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s02" data-note="标准例：拖两个点，看唯一性怎么被破坏。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s03" data-note="易错例：六个写法判断，专治射线端点写反。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s05" data-note="挑战例：延长与反向延长，方向写错图就反。">挑战例</button>
  </div>
  <p id="presetNote">标准例：从两点确定一条直线开始；易错例：写法判断；挑战例：延长方向。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「射线 AB 就是射线 BA，字母可以换。」→ 在图上标出两个端点，指出端点一变，射线就换了一条。</li>
    <li>「直线也可以量长度。」→ 直线向两方无限延伸，量不出来；能量的是线段。</li>
    <li>「延长 AB 和延长 BA 一样。」→ 用箭头动画演示两个方向相反。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：端点（0/1/2）→ 延伸（两方/一方/不延伸）→ 表示（可交换/端点在前/可交换）。题单 5 题：三线区别、确定、过一点、延长、交点。</p>

  <h3>课后 1 题</h3>
  <p>平面上有三个点 A、B、C，经过其中任意两点画直线，一共能画几条？答：三点不共线时 3 条；三点共线时 1 条。</p>

  <h3>长春落点</h3>
  <p>2021 第 7 题、2023 第 7 题、2024 第 7 题都考尺规作图，第一步都是「画射线」，本节是那条射线的起点。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

EXTRA_CSS = r"""
  .drag-hint { font-size: 12px; color: var(--ink3); text-align: center; margin-top: 4px; }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  function toSvg(svg, evt) {
    var r = svg.getBoundingClientRect();
    var vb = svg.viewBox.baseVal;
    return {
      x: C6.clamp((evt.clientX - r.left) / r.width * vb.width, 12, vb.width - 12),
      y: C6.clamp((evt.clientY - r.top) / r.height * vb.height, 12, vb.height - 12)
    };
  }
  function draggable(svg, node, onMove) {
    var active = false;
    node.style.cursor = "grab";
    node.addEventListener("pointerdown", function (e) {
      active = true;
      node.style.cursor = "grabbing";
      if (node.setPointerCapture) node.setPointerCapture(e.pointerId);
      e.preventDefault();
    });
    svg.addEventListener("pointermove", function (e) {
      if (!active) return;
      onMove(toSvg(svg, e));
    });
    window.addEventListener("pointerup", function () { active = false; node.style.cursor = "grab"; });
  }

  /* 01 三线 */
  var lineStage = $("lineStage");
  function drawLine(kind) {
    lineStage.innerHTML = "";
    var y = 70;
    C6.svg("line", { x1: 30, y1: y, x2: 450, y2: y, stroke: "#c9b393", "stroke-width": 1, "stroke-dasharray": "4 4" }, lineStage);
    if (kind === "straight") {
      C6.svg("line", { x1: 20, y1: y, x2: 460, y2: y, stroke: "#a3541f", "stroke-width": 2.6 }, lineStage);
      C6.svg("polygon", { points: "20,70 32,64 32,76", fill: "#a3541f" }, lineStage);
      C6.svg("polygon", { points: "460,70 448,64 448,76", fill: "#a3541f" }, lineStage);
      C6.svg("circle", { cx: 180, cy: y, r: 4.5, fill: "#83401a" }, lineStage);
      C6.svg("circle", { cx: 320, cy: y, r: 4.5, fill: "#83401a" }, lineStage);
      C6.svg("text", { x: 172, y: 92, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "A";
      C6.svg("text", { x: 314, y: 92, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "B";
    } else if (kind === "ray") {
      C6.svg("line", { x1: 80, y1: y, x2: 460, y2: y, stroke: "#a3541f", "stroke-width": 2.6 }, lineStage);
      C6.svg("circle", { cx: 80, cy: y, r: 5.5, fill: "#83401a" }, lineStage);
      C6.svg("polygon", { points: "460,70 448,64 448,76", fill: "#a3541f" }, lineStage);
      C6.svg("circle", { cx: 260, cy: y, r: 4.5, fill: "#83401a" }, lineStage);
      C6.svg("text", { x: 68, y: 94, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "O";
      C6.svg("text", { x: 254, y: 92, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "A";
      C6.svg("text", { x: 300, y: 116, "font-size": 12, fill: "#96886f" }, lineStage).textContent = "端点 O 画实心，向 A 方向无限延伸";
    } else {
      C6.svg("line", { x1: 120, y1: y, x2: 360, y2: y, stroke: "#a3541f", "stroke-width": 2.6 }, lineStage);
      C6.svg("circle", { cx: 120, cy: y, r: 5, fill: "#83401a" }, lineStage);
      C6.svg("circle", { cx: 360, cy: y, r: 5, fill: "#83401a" }, lineStage);
      C6.svg("text", { x: 110, y: 92, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "A";
      C6.svg("text", { x: 354, y: 92, "font-size": 14, fill: "#83401a" }, lineStage).textContent = "B";
      C6.svg("text", { x: 210, y: 116, "font-size": 12, fill: "#96886f" }, lineStage).textContent = "两个端点，长度可以量出来";
    }
  }
  var LINE_INFO = {
    straight: "直线：没有端点，向两方无限延伸，不能度量<small>表示：直线 AB 或直线 BA，也可记作直线 l</small>",
    ray: "射线：1 个端点，向一方无限延伸，不能度量<small>表示：射线 OA，端点字母必须写在前</small>",
    segment: "线段：2 个端点，不延伸，可以度量<small>表示：线段 AB 或线段 BA，也可记作线段 a</small>"
  };
  document.querySelectorAll("#lineChips .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.getAttribute("data-line");
      document.querySelectorAll("#lineChips .chip").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      drawLine(k);
      $("lineInfo").innerHTML = LINE_INFO[k];
    });
  });
  if (lineStage) drawLine("straight");

  /* 02 两点确定一条直线 */
  var ts = $("throughStage");
  if (ts) {
    var A = { x: 210, y: 120 }, B = { x: 430, y: 230 };
    var gLine = C6.svg("g", {}, ts);
    var ghost = C6.svg("g", {}, ts);
    var cA, cB, tA, tB;
    function drawThrough() {
      gLine.innerHTML = "";
      ghost.innerHTML = "";
      var dx = B.x - A.x, dy = B.y - A.y;
      var d = Math.sqrt(dx * dx + dy * dy);
      if (d < 26) {
        for (var i = 0; i < 10; i++) {
          var ang = Math.PI * i / 10;
          C6.svg("line", {
            x1: A.x - Math.cos(ang) * 600, y1: A.y - Math.sin(ang) * 600,
            x2: A.x + Math.cos(ang) * 600, y2: A.y + Math.sin(ang) * 600,
            stroke: "#c9b393", "stroke-width": 1.4, "stroke-dasharray": "5 5"
          }, ghost);
        }
        $("throughReadout").classList.add("is-bad");
        $("throughReadout").innerHTML = "两点重合，实际上只剩一个点：经过它的直线有无数条<small>「两点」且「不同」，是结论唯一的条件</small>";
      } else {
        C6.svg("line", { x1: A.x - dx / d * 600, y1: A.y - dy / d * 600, x2: B.x + dx / d * 600, y2: B.y + dy / d * 600, stroke: "#a3541f", "stroke-width": 2.4 }, gLine);
        $("throughReadout").classList.remove("is-bad");
        $("throughReadout").innerHTML = "经过 A、B 的直线有且只有 1 条<small>拖动 A 或 B：只要两点不重合，这条直线就唯一</small>";
      }
      cA.setAttribute("cx", A.x); cA.setAttribute("cy", A.y);
      cB.setAttribute("cx", B.x); cB.setAttribute("cy", B.y);
      tA.setAttribute("x", A.x + 10); tA.setAttribute("y", A.y - 8);
      tB.setAttribute("x", B.x + 10); tB.setAttribute("y", B.y - 8);
    }
    cA = C6.svg("circle", { cx: A.x, cy: A.y, r: 7, fill: "#83401a" }, ts);
    cB = C6.svg("circle", { cx: B.x, cy: B.y, r: 7, fill: "#83401a" }, ts);
    tA = C6.svg("text", { x: A.x + 10, y: A.y - 8, "font-size": 15, fill: "#83401a" }, ts);
    tA.textContent = "A";
    tB = C6.svg("text", { x: B.x + 10, y: B.y - 8, "font-size": 15, fill: "#83401a" }, ts);
    tB.textContent = "B";
    draggable(ts, cA, function (p) { A = p; drawThrough(); });
    draggable(ts, cB, function (p) { B = p; drawThrough(); });
    drawThrough();
  }

  /* 04 点与直线 */
  var ps = $("posStage");
  if (ps) {
    var P = { x: 470, y: 110 };
    var R = { x: 120, y: 280 }, S = { x: 540, y: 200 };
    var g = C6.svg("g", {}, ps);
    var lY = 200;
    var lLine = C6.svg("line", { x1: 20, y1: lY, x2: 620, y2: lY, stroke: "#a3541f", "stroke-width": 2 }, g);
    C6.svg("text", { x: 600, y: lY - 10, "font-size": 14, fill: "#83401a" }, g).textContent = "l";
    var mLine = C6.svg("line", { x1: R.x, y1: R.y, x2: S.x, y2: S.y, stroke: "#6b5738", "stroke-width": 2 }, g);
    var cR = C6.svg("circle", { cx: R.x, cy: R.y, r: 6, fill: "#6b5738" }, g);
    var cS = C6.svg("circle", { cx: S.x, cy: S.y, r: 6, fill: "#6b5738" }, g);
    var cQ = C6.svg("circle", { cx: 0, cy: 0, r: 5, fill: "#a33b24" }, g);
    var tQ = C6.svg("text", { x: 0, y: 0, "font-size": 14, fill: "#a33b24" }, g);
    var cP = C6.svg("circle", { cx: P.x, cy: P.y, r: 7, fill: "#83401a" }, g);
    var tP = C6.svg("text", { x: P.x + 10, y: P.y - 8, "font-size": 15, fill: "#83401a" }, g);
    tP.textContent = "P";
    function redrawPos() {
      var dx = S.x - R.x, dy = S.y - R.y;
      var d = Math.max(0.001, Math.sqrt(dx * dx + dy * dy));
      var ux = dx / d, uy = dy / d;
      mLine.setAttribute("x1", R.x - ux * 600); mLine.setAttribute("y1", R.y - uy * 600);
      mLine.setAttribute("x2", S.x + ux * 600); mLine.setAttribute("y2", S.y + uy * 600);
      cR.setAttribute("cx", R.x); cR.setAttribute("cy", R.y);
      cS.setAttribute("cx", S.x); cS.setAttribute("cy", S.y);
      cP.setAttribute("cx", P.x); cP.setAttribute("cy", P.y);
      tP.setAttribute("x", P.x + 10); tP.setAttribute("y", P.y - 8);
      var onLine = Math.abs(P.y - lY) < 7;
      var inter = null;
      if (Math.abs(dy) > 0.001) {
        var t = (lY - R.y) / dy;
        var ix = R.x + t * dx;
        if (ix >= 0 && ix <= 640) inter = { x: ix, y: lY };
      }
      var msg;
      if (onLine) msg = "点 P 在直线 l 上";
      else msg = "点 P 在直线 l 外";
      if (inter) {
        cQ.setAttribute("cx", inter.x); cQ.setAttribute("cy", inter.y); cQ.style.display = "";
        tQ.setAttribute("x", inter.x + 8); tQ.setAttribute("y", inter.y - 8); tQ.textContent = "Q"; tQ.style.display = "";
        msg += "；直线 l 与直线 m 相交于点 Q";
      } else {
        cQ.style.display = "none"; tQ.style.display = "none";
        msg += "；直线 l 与直线 m 没有交点，两线平行";
      }
      $("posReadout").innerHTML = msg + "<small>两条不同的直线只有一个公共点时，称这两条直线相交</small>";
    }
    draggable(ps, cP, function (p) { P = p; redrawPos(); });
    draggable(ps, cR, function (p) { R = p; redrawPos(); });
    draggable(ps, cS, function (p) { S = p; redrawPos(); });
    redrawPos();
  }

  /* 05 延长 */
  var es = $("extStage");
  if (es) {
    var mode = "ab";
    function drawExt() {
      es.innerHTML = "";
      var y = 80, x1 = 180, x2 = 320;
      C6.svg("line", { x1: x1, y1: y, x2: x2, y2: y, stroke: "#a3541f", "stroke-width": 3 }, es);
      C6.svg("circle", { cx: x1, cy: y, r: 5.5, fill: "#83401a" }, es);
      C6.svg("circle", { cx: x2, cy: y, r: 5.5, fill: "#83401a" }, es);
      C6.svg("text", { x: x1 - 14, y: y - 12, "font-size": 15, fill: "#83401a" }, es).textContent = "A";
      C6.svg("text", { x: x2 + 6, y: y - 12, "font-size": 15, fill: "#83401a" }, es).textContent = "B";
      if (mode === "ab") {
        C6.svg("line", { x1: x2, y1: y, x2: x2 + 120, y2: y, stroke: "#b9863c", "stroke-width": 2.6, "stroke-dasharray": "7 4" }, es);
        C6.svg("polygon", { points: (x2 + 132) + "," + y + " " + (x2 + 118) + "," + (y - 7) + " " + (x2 + 118) + "," + (y + 7), fill: "#b9863c" }, es);
        C6.svg("text", { x: x2 + 40, y: y + 28, "font-size": 13, fill: "#83401a" }, es).textContent = "从 B 这一侧继续延伸";
        $("extReadout").innerHTML = "延长线段 AB：按 A→B 的方向，越过 B 继续延伸<small>得到射线 AB，射线端点是 A</small>";
      } else {
        C6.svg("line", { x1: x1, y1: y, x2: x1 - 120, y2: y, stroke: "#b9863c", "stroke-width": 2.6, "stroke-dasharray": "7 4" }, es);
        C6.svg("polygon", { points: (x1 - 132) + "," + y + " " + (x1 - 118) + "," + (y - 7) + " " + (x1 - 118) + "," + (y + 7), fill: "#b9863c" }, es);
        C6.svg("text", { x: x1 - 130, y: y + 28, "font-size": 13, fill: "#83401a" }, es).textContent = "从 A 这一侧继续延伸";
        $("extReadout").innerHTML = "反向延长线段 AB：朝与 A→B 相反的方向，越过 A 继续延伸<small>也就是「延长线段 BA」，得到射线 BA</small>";
      }
    }
    document.querySelectorAll("#extModes button").forEach(function (b) {
      b.addEventListener("click", function () {
        mode = b.getAttribute("data-ext");
        document.querySelectorAll("#extModes button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        drawExt();
      });
    });
    drawExt();
  }
})();
"""
