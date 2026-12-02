# -*- coding: utf-8 -*-
"""13.2.1 三角形的边（3 屏：三边关系 / 第三边范围 / 稳定性）"""

from geo import GEO_CSS, GEO_JS

TITLE = "三角形的边"
SUBTITLE = "三条线段能不能围成三角形，不能靠眼睛看，要把三个不等式都验一遍。"

GOAL = "本节做三件事：拖三条边的长度滑杆，看哪一组能围成三角形、哪一组差一截；固定两边 5 和 3，拖第三边找出它的取值范围；最后比较三角形架和四边形架，看「边长锁定后形状还变不变」。对应课本 p5–6 的三边关系与稳定性。"

EXTRA_CSS = GEO_CSS + r"""
  .ineq { display: grid; gap: 6px; margin-top: 10px; font-family: var(--serif); font-size: 17px; }
  .ineq span { display: flex; gap: 8px; align-items: baseline; padding: 6px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .ineq span.is-ok { border-color: rgba(79,107,58,.45); background: #f3f7ee; color: var(--ok); }
  .ineq span.is-bad { border-color: rgba(163,59,36,.45); background: #fbeee9; color: var(--err); }
  .ineq em { font-style: normal; font-family: var(--sans); font-size: 12px; color: var(--ink3); margin-left: auto; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三条线段，能不能围成三角形</h2></div>
    <p class="sec-sub">拖动三个滑杆改变 a、b、c 的长度。三条线段要能首尾相接，必须任意两边之和都大于第三边。</p>
    <div class="card">
      <div class="slider-row">
        <label for="sA">a = BC</label>
        <input id="sA" type="range" min="1" max="12" step="1" value="4">
        <span class="slider-val" id="vA">4</span>
      </div>
      <div class="slider-row">
        <label for="sB">b = CA</label>
        <input id="sB" type="range" min="1" max="12" step="1" value="5">
        <span class="slider-val" id="vB">5</span>
      </div>
      <div class="slider-row">
        <label for="sC">c = AB</label>
        <input id="sC" type="range" min="1" max="12" step="1" value="6">
        <span class="slider-val" id="vC">6</span>
      </div>
      <div class="stage"><svg id="edgeStage" viewBox="0 0 680 390" role="img" aria-label="按三边长度作出的三角形"></svg></div>
      <div class="ineq" id="edgeIneq"></div>
      <div class="readout" id="edgeReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-sides="3,4,5">3、4、5</button>
        <button class="btn" type="button" data-sides="2,3,5">2、3、5</button>
        <button class="btn" type="button" data-sides="2,3,6">2、3、6</button>
        <button class="btn" type="button" data-sides="7,7,7">7、7、7</button>
      </div>
      <p class="note"><b>课本 p5：</b>三角形两边的和大于第三边；三角形两边的差小于第三边。依据是<b>两点之间，线段最短</b>：从 B 到 C 走折线 B—A—C，一定比直接走线段 BC 长。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>已知两边 5 和 3，第三边能取多长</h2></div>
    <p class="sec-sub">拖动滑杆改变第三边 x。注意 2 和 8 这两个边界：到了边界，三条线段会压成一条直线。</p>
    <div class="card">
      <div class="slider-row">
        <label for="xRange">第三边 x</label>
        <input id="xRange" type="range" min="1" max="9" step="0.1" value="5">
        <span class="slider-val" id="xVal">5.0</span>
      </div>
      <div class="stage"><svg id="xStage" viewBox="0 0 680 350" role="img" aria-label="固定两边求第三边范围"></svg></div>
      <div class="numline"><svg id="xLine" viewBox="0 0 680 118" role="img" aria-label="第三边取值范围数轴"></svg></div>
      <div class="readout" id="xReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-x="2">x = 2</button>
        <button class="btn" type="button" data-x="5">x = 5</button>
        <button class="btn" type="button" data-x="8">x = 8</button>
      </div>
      <p class="note"><b>课本 p5：</b>由「两边之差＜第三边＜两边之和」得 5−3＜x＜5+3，即 <b>2＜x＜8</b>。两端都不能取：x＝2 时 3＋2＝5，x＝8 时 3＋5＝8，三点共线，围不成三角形。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>三角形为什么稳，四边形为什么晃</h2></div>
    <p class="sec-sub">左边拖三角形顶点，右边拖四边形的上顶点。两边的边长都锁死了，看看形状还变不变。</p>
    <div class="card">
      <div class="stage"><svg id="stabStage" viewBox="0 0 680 410" role="img" aria-label="三角形架与四边形架"></svg></div>
      <div class="readout" id="stabReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" id="nudgeQuad">推一下四边形</button>
        <button class="btn" type="button" id="stabReset">复位</button>
      </div>
      <p class="note"><b>课本 p6：</b>三角形具有<b>稳定性</b>；四边形具有<b>不稳定性</b>。稳定不是说「不会倒」，而是<b>三条边长度确定后，三角形的形状和大小就唯一确定</b>；四边形的四条边确定后，角还能变，形状不唯一。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>只验一组不等式</h3><p>「4＋5＞6，所以能围成」不够。必须三组都成立：a＋b＞c、b＋c＞a、c＋a＞b，缺一组就可能失败。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把边界算进去</h3><p>两边为 5、3 时，第三边写成 2≤x≤8 是错的。x＝2 或 8 时三点共线，围不成三角形，边界必须取开。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>等腰三角形不分类</h3><p>已知两边 3、7，若默认 3 是腰，周长算成 13，但 3＋3＜7，根本围不成。要分「3 是腰」和「7 是腰」两种情况，逐一检验。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把稳定性说成「不会倒」</h3><p>稳定性指三边确定后形状唯一，不是「站得稳」。照相机的三脚架、窗框的斜拉木条，都是利用三角形形状不变的特性。</p></div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>任意两边之和大于第三边，任意两边之差小于第三边</b>；<b>第三边范围是「差＜x＜和」，两端取不到</b>；<b>三边锁定，三角形形状唯一——这就是稳定性</b>。
      <p class="transfer"><b>最容易丢分：</b>只验一组不等式；把边界 2、8 算进范围；等腰三角形周长不分类检验；把稳定性解释成「不会倒」。</p>
      <div class="exam">
        <b>长春真题回看：</b>三边关系常和等腰三角形、线段最值一起出现在第 23 题：2024 年第 23 题等腰三角形与矩形综合、2025 年第 23 题等腰直角三角形动点问题，第一步都要用「两边之和大于第三边」排除不可能的构形。<br>
        <b>教材复习题原型：</b>判断三条线段能否组成三角形；求第三边的取值范围；已知等腰三角形两边求周长；举出生活中利用稳定性的例子。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 长度分别为 4、5、9 的三条线段（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 能组成三角形</button>
          <button type="button" data-ok="1">B. 不能组成三角形，因为 4＋5＝9</button>
          <button type="button" data-ok="0">C. 不能组成三角形，因为 4＋9＞5</button>
          <button type="button" data-ok="0">D. 无法判断</button>
        </div>
        <div class="q__fb"><b>解析：</b>4＋5＝9，两边之和等于第三边，三条线段会压成一条直线，不能围成三角形。三边关系要求严格大于。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 三角形的两边长分别为 5 和 3，第三边 x 的取值范围是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2≤x≤8</button>
          <button type="button" data-ok="1">B. 2＜x＜8</button>
          <button type="button" data-ok="0">C. 3＜x＜5</button>
          <button type="button" data-ok="0">D. x＞2</button>
        </div>
        <div class="q__fb"><b>解析：</b>由 5−3＜x＜5＋3 得 2＜x＜8。x＝2 时 3＋2＝5，x＝8 时 3＋5＝8，都会共线，所以两端取不到。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 等腰三角形的两边长分别为 3 和 7，它的周长是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 13</button>
          <button type="button" data-ok="0">B. 17</button>
          <button type="button" data-ok="1">C. 17（3 不能作腰）</button>
          <button type="button" data-ok="0">D. 13 或 17</button>
        </div>
        <div class="q__fb"><b>解析：</b>若 3 是腰，三边为 3、3、7，但 3＋3＜7，围不成；所以 7 是腰，三边为 7、7、3，周长 17。等腰三角形已知两边，必须分类并检验。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列做法中，利用三角形稳定性的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 在长方形窗框上斜钉一根木条</button>
          <button type="button" data-ok="0">B. 把四边形木架改成圆形</button>
          <button type="button" data-ok="0">C. 给自行车轮装辐条</button>
          <button type="button" data-ok="0">D. 把门做成平行四边形</button>
        </div>
        <div class="q__fb"><b>解析：</b>斜钉一根木条，把长方形分成两个三角形，三角形三边锁定后形状不变，窗框就不晃了。平行四边形门框、四边形木架正是利用不稳定性。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 三角形的两边长分别为 7 和 2，第三边 x 的取值范围是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2＜x＜7</button>
          <button type="button" data-ok="1">B. 5＜x＜9</button>
          <button type="button" data-ok="0">C. 5≤x≤9</button>
          <button type="button" data-ok="0">D. x＞5</button>
        </div>
        <div class="q__fb"><b>解析：</b>7−2＜x＜7＋2，即 5＜x＜9。两端共线，取不到。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 13.2.1 三角形的边</h2>
  <p>2024 人教版八上第十三章 13.2.1（p5–6），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握三角形三边关系，能用三个不等式判断三条线段能否组成三角形；会求第三边的取值范围；知道三角形具有稳定性、四边形具有不稳定性，并能举例。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「给你三根小棒，长度是 4、5、9，能摆成三角形吗？很多同学说能，因为 4＋5＞9 差一点……其实是等于。今天我们把三根小棒真的摆一摆，看看什么时候接不上。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「只验 4＋5＞6 就够了吗？」期望：不够，三组都要验。</li>
    <li>「第三边能等于 2 吗？」期望：不能，3＋2＝5，三点共线。</li>
    <li>「等腰三角形两边 3、7，周长一定是 13 或 17 吗？」期望：只有 17，3 作腰围不成。</li>
    <li>「稳定性是不是指不会倒？」期望：不是，是三边确定后形状唯一。</li>
    <li>「四边形为什么晃？」期望：四边确定后角还能变，形状不唯一。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="edge" data-target="s01" data-note="三边关系：点 3、4、5 与 2、3、6 对比。">三边关系</button>
    <button class="tool-btn" type="button" data-preset="range" data-target="s02" data-note="取值范围：把 x 拖到 2 和 8，看压成直线。">第三边范围</button>
    <button class="tool-btn" type="button" data-preset="stab" data-target="s03" data-note="稳定性：拖四边形上顶点，四边不变角在变。">稳定性</button>
  </div>
  <p id="presetNote">三边关系：三组不等式全成立才行；第三边范围：两端取不到；稳定性：三边锁定形状唯一。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「2、3、6 也能摆，只是扁一点。」→ 看屏幕：两条短边接起来还差 1，根本够不到。</li>
    <li>「x 取 2 或 8 只是特殊情况，也算吧？」→ 回到定义：共线时不是三角形。</li>
    <li>「四边形也能固定住。」→ 那要再加一根斜木条，把它变成三角形。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：a＋b＞c、b＋c＞a、c＋a＞b；|b−c|＜a＜b＋c；三边锁定→形状唯一（稳定性）。题单 6 题：判断能否组成、求范围、等腰周长分类、稳定性举例、两边之差、实际应用。</p>

  <h3>课后 1 题</h3>
  <p>一根 12 cm 的铁丝要围成等腰三角形，腰长可以是多少？答：设腰为 x，底为 12−2x，由 2x＞12−2x 得 x＞3，且底＞0 得 x＜6，所以 3＜x＜6。</p>

  <h3>长春落点</h3>
  <p>三边关系多与等腰三角形、动点最值结合，出现在 2024 年第 23 题、2025 年第 23 题。第（1）问往往先用三边关系排除不可能的构形，再进入角度或线段计算。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  /* 由三边作三角形：a=BC，b=CA，c=AB；返回以 B 为原点的坐标 */
  function triFromSides(a, b, c) {
    var x = (a * a + c * c - b * b) / (2 * a);
    var h2 = c * c - x * x;
    if (h2 <= 1e-9) return null;
    return { A: [x, -Math.sqrt(h2)], B: [0, 0], C: [a, 0] };
  }

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

  /* ================= 01 三边关系 ================= */
  var s1 = $("edgeStage");
  if (s1) {
    function drawEdge() {
      var a = +$("sA").value, b = +$("sB").value, c = +$("sC").value;
      $("vA").textContent = a; $("vB").textContent = b; $("vC").textContent = c;
      var U1 = C6.clamp(280 / Math.max(a, b, c), 24, 46);

      var ok1 = a + b > c, ok2 = b + c > a, ok3 = c + a > b;
      var all = ok1 && ok2 && ok3;

      var box = $("edgeIneq");
      box.innerHTML =
        '<span class="' + (ok1 ? "is-ok" : "is-bad") + '">a＋b ' + (ok1 ? "＞" : (a + b === c ? "＝" : "＜")) + ' c　' + a + "＋" + b + (ok1 ? "＞" : (a + b === c ? "＝" : "＜")) + c + '<em>' + (ok1 ? "成立" : "不成立") + "</em></span>" +
        '<span class="' + (ok2 ? "is-ok" : "is-bad") + '">b＋c ' + (ok2 ? "＞" : (b + c === a ? "＝" : "＜")) + ' a　' + b + "＋" + c + (ok2 ? "＞" : (b + c === a ? "＝" : "＜")) + a + '<em>' + (ok2 ? "成立" : "不成立") + "</em></span>" +
        '<span class="' + (ok3 ? "is-ok" : "is-bad") + '">c＋a ' + (ok3 ? "＞" : (c + a === b ? "＝" : "＜")) + ' b　' + c + "＋" + a + (ok3 ? "＞" : (c + a === b ? "＝" : "＜")) + b + '<em>' + (ok3 ? "成立" : "不成立") + "</em></span>";

      s1.innerHTML = "";

      if (all) {
        var t = triFromSides(a, b, c);
        var bw = a * U1, x0 = (680 - bw) / 2, baseY = 340;
        var A = [x0 + t.A[0] * U1, baseY + t.A[1] * U1];
        var B = [x0, baseY], C = [x0 + a * U1, baseY];
        var cent = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
        C6.svg("polygon", {
          points: A.join(",") + " " + B.join(",") + " " + C.join(","),
          fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.6
        }, s1);
        function vlab(P, name) {
          var u = G.sub(P, cent);
          if (G.len(u) < 1e-6) u = [0, -1];
          G.txt(s1, G.add(P, G.mul(G.unit(u), 22)), name, { "font-size": 17, "font-weight": 600 });
        }
        vlab(A, "A"); vlab(B, "B"); vlab(C, "C");
        function slab(P, Q, name, val) {
          var m = G.mid(P, Q), u = G.sub(m, cent);
          if (G.len(u) < 1e-6) u = [0, -1];
          var pos = G.add(m, G.mul(G.unit(u), 20));
          G.txt(s1, pos, name + "＝" + val, { "font-size": 13.5, fill: "#96886f" });
        }
        slab(B, C, "a", a); slab(C, A, "b", b); slab(A, B, "c", c);
        G.txt(s1, [340, 42], "三条线段能首尾相接，围成三角形", { "font-size": 14, fill: "#4f6b3a" });

        $("edgeReadout").classList.remove("is-bad");
        $("edgeReadout").innerHTML = "能围成三角形（a＝" + a + "，b＝" + b + "，c＝" + c + "）" +
          "<small>三组不等式全部成立。判断时三组都要看，不能只验一组。</small>";
      } else {
        var sides = [{ n: "a", v: a }, { n: "b", v: b }, { n: "c", v: c }];
        var longest = sides[0];
        for (var i = 1; i < 3; i++) if (sides[i].v > longest.v) longest = sides[i];
        var short = sides.filter(function (x) { return x !== longest; });
        var gap = longest.v - short[0].v - short[1].v;
        var bw2 = longest.v * U1, x0b = (680 - bw2) / 2;
        var yb = 210, ys = 262;
        var BP = [x0b, yb], CP = [x0b + bw2, yb];
        var P1 = [BP[0] + short[0].v * U1, ys];
        var P2 = [CP[0] - short[1].v * U1, ys];

        /* 上面一条是最长边，下面两条是另外两边，从两端向中间摆 */
        G.line(s1, BP, CP, { stroke: "#c9b892", "stroke-width": 8, "stroke-linecap": "round" });
        G.txt(s1, [(BP[0] + CP[0]) / 2, yb - 16], longest.n + "＝" + longest.v, { "font-size": 15, fill: "#96886f" });
        G.line(s1, [BP[0], yb], [BP[0], ys], { stroke: "#ded3bd", "stroke-width": 1, "stroke-dasharray": "4 4" });
        G.line(s1, [CP[0], yb], [CP[0], ys], { stroke: "#ded3bd", "stroke-width": 1, "stroke-dasharray": "4 4" });
        G.line(s1, [BP[0], ys], [P1[0], ys], { stroke: "#a3541f", "stroke-width": 8, "stroke-linecap": "round" });
        G.line(s1, [CP[0], ys], [P2[0], ys], { stroke: "#cd6a2e", "stroke-width": 8, "stroke-linecap": "round" });
        G.line(s1, [P1[0], yb], [P1[0], ys], { stroke: "#ded3bd", "stroke-width": 1, "stroke-dasharray": "4 4" });
        G.line(s1, [P2[0], yb], [P2[0], ys], { stroke: "#ded3bd", "stroke-width": 1, "stroke-dasharray": "4 4" });
        G.txt(s1, [(BP[0] + P1[0]) / 2, ys + 26], short[0].n + "＝" + short[0].v, { "font-size": 15, fill: "#a3541f" });
        G.txt(s1, [(CP[0] + P2[0]) / 2, ys + 26], short[1].n + "＝" + short[1].v, { "font-size": 15, fill: "#cd6a2e" });
        if (gap > 0) {
          G.line(s1, P1, P2, { stroke: "#a33b24", "stroke-width": 3, "stroke-dasharray": "6 5" });
          var mid = G.mid(P1, P2);
          G.txt(s1, [mid[0], ys - 20], "够不到，还差 " + C6.fmt(gap), { "font-size": 14, fill: "#a33b24" });
        } else {
          var meet = G.mid(P1, P2);
          G.circle(s1, meet, 5, { fill: "#a33b24" });
          G.txt(s1, [meet[0], ys - 20], "正好接上，三点共线", { "font-size": 14, fill: "#a33b24" });
        }
        $("edgeReadout").classList.add("is-bad");
        $("edgeReadout").innerHTML = (gap === 0 ? "接上时三点共线，仍不是三角形" : "围不成三角形：两条短边之和小于最长边") +
          "<small>" + longest.n + "＝" + longest.v + "，另外两边 " + short[0].n + "＝" + short[0].v + "、" +
          short[1].n + "＝" + short[1].v + "，" + short[0].v + "＋" + short[1].v + "＝" + (short[0].v + short[1].v) +
          (gap === 0 ? "＝" + longest.v + "，共线。" : "＜" + longest.v + "，差 " + C6.fmt(gap) + "。") + "</small>";
      }
    }
    ["sA", "sB", "sC"].forEach(function (id) { $(id).addEventListener("input", drawEdge); });
    $("s01").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-sides]");
      if (!b) return;
      var p = b.getAttribute("data-sides").split(",");
      $("sA").value = p[0]; $("sB").value = p[1]; $("sC").value = p[2];
      drawEdge();
    });
    drawEdge();
  }

  /* ================= 02 第三边范围 ================= */
  var s2 = $("xStage");
  if (s2) {
    function drawRange() {
      var x = Math.round(+$("xRange").value * 10) / 10;
      $("xVal").textContent = x.toFixed(1);
      var a = 5, b = 3, c = x, U2 = 40;
      var ok = (a + b > c + 1e-9) && (b + c > a + 1e-9) && (c + a > b + 1e-9);
      var bound = Math.abs(x - 2) < 1e-9 || Math.abs(x - 8) < 1e-9;

      s2.innerHTML = "";

      if (ok) {
        var t = triFromSides(a, b, c);
        var x0 = (680 - a * U2) / 2, baseY = 300;
        var A = [x0 + t.A[0] * U2, baseY + t.A[1] * U2];
        var B = [x0, baseY], C = [x0 + a * U2, baseY];
        var cent = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
        C6.svg("polygon", {
          points: A.join(",") + " " + B.join(",") + " " + C.join(","),
          fill: "rgba(79,107,58,.14)", stroke: "#4f6b3a", "stroke-width": 2.6
        }, s2);
        [[A, "A"], [B, "B"], [C, "C"]].forEach(function (row) {
          var u = G.sub(row[0], cent);
          if (G.len(u) < 1e-6) u = [0, -1];
          G.txt(s2, G.add(row[0], G.mul(G.unit(u), 22)), row[1], { "font-size": 17, "font-weight": 600, fill: "#3f5a2e" });
        });
        function slab(P, Q, name) {
          var m = G.mid(P, Q), u = G.sub(m, cent);
          if (G.len(u) < 1e-6) u = [0, -1];
          G.txt(s2, G.add(m, G.mul(G.unit(u), 20)), name, { "font-size": 13.5, fill: "#96886f" });
        }
        slab(B, C, "5"); slab(C, A, "3"); slab(A, B, "x＝" + x.toFixed(1));
      } else {
        var sides = [{ n: "5", v: 5 }, { n: "3", v: 3 }, { n: "x", v: x }];
        var longest = sides[0];
        for (var i = 1; i < 3; i++) if (sides[i].v > longest.v) longest = sides[i];
        var short = sides.filter(function (q) { return q !== longest; });
        var bw = longest.v * U2 * 1.2, x0b = (680 - bw) / 2, yb = 250;
        var BP = [x0b, yb], CP = [x0b + bw, yb];
        var P1 = [BP[0] + short[0].v * U2 * 1.2, yb];
        var P2 = [CP[0] - short[1].v * U2 * 1.2, yb];
        G.line(s2, BP, CP, { stroke: "#c9b892", "stroke-width": 7, "stroke-linecap": "round" });
        G.line(s2, BP, P1, { stroke: "#a3541f", "stroke-width": 7, "stroke-linecap": "round" });
        G.line(s2, CP, P2, { stroke: "#cd6a2e", "stroke-width": 7, "stroke-linecap": "round" });
        G.txt(s2, [(BP[0] + P1[0]) / 2, yb + 26], short[0].n, { "font-size": 15, fill: "#a3541f" });
        G.txt(s2, [(CP[0] + P2[0]) / 2, yb + 26], short[1].n, { "font-size": 15, fill: "#cd6a2e" });
        var mid = G.mid(P1, P2);
        if (Math.abs(P1[0] - P2[0]) > 1) {
          G.line(s2, P1, P2, { stroke: "#a33b24", "stroke-width": 2.5, "stroke-dasharray": "6 5" });
          G.txt(s2, [mid[0], yb - 26], bound ? "" : "还差 " + C6.fmt(Math.abs(longest.v - short[0].v - short[1].v)), { "font-size": 14, fill: "#a33b24" });
        } else {
          G.circle(s2, mid, 6, { fill: "#a33b24" });
        }
        G.txt(s2, [340, 120], bound ? "压成一条直线，围不成三角形" : "两条短边接不上最长边", { "font-size": 14, fill: "#a33b24" });
      }

      var line = $("xLine");
      line.innerHTML = "";
      var lx0 = 70, lx1 = 610, span = lx1 - lx0, ux = span / 10;
      var band1 = lx0 + 2 * ux, band2 = lx0 + 8 * ux;
      C6.svg("rect", { x: band1, y: 26, width: band2 - band1, height: 26, fill: "rgba(79,107,58,.13)", rx: 4 }, line);
      G.line(line, [lx0, 46], [lx1, 46], { stroke: "#96886f", "stroke-width": 2 });
      for (var k = 0; k <= 10; k++) {
        var tx = lx0 + k * ux;
        G.line(line, [tx, 41], [tx, 51], { stroke: "#96886f", "stroke-width": 1.6 });
        G.txt(line, [tx, 72], String(k), { "font-size": 12, fill: "#96886f" });
      }
      G.circle(line, [band1, 46], 6, { fill: "#fffdf8", stroke: "#4f6b3a", "stroke-width": 2 });
      G.circle(line, [band2, 46], 6, { fill: "#fffdf8", stroke: "#4f6b3a", "stroke-width": 2 });
      G.txt(line, [(band1 + band2) / 2, 18], "能围成：2＜x＜8", { "font-size": 13, fill: "#4f6b3a" });
      var mx = lx0 + x * ux;
      G.line(line, [mx, 52], [mx, 70], { stroke: "#a3541f", "stroke-width": 2.5 });
      G.txt(line, [mx, 96], "x＝" + x.toFixed(1), { "font-size": 13, fill: "#83401a", "font-weight": 600 });

      var out = $("xReadout");
      out.classList.toggle("is-bad", !ok);
      if (ok) {
        out.innerHTML = "x＝" + x.toFixed(1) + " 时能围成三角形" +
          "<small>检验：5＋3＞" + x.toFixed(1) + "，3＋" + x.toFixed(1) + "＞5，" + x.toFixed(1) + "＋5＞3，三组都成立。</small>";
      } else if (bound) {
        out.innerHTML = "x＝" + x.toFixed(1) + " 时三点共线，不是三角形" +
          "<small>" + (Math.abs(x - 2) < 1e-9 ? "3＋2＝5" : "3＋5＝8") + "，恰好等于第三边；边界取不到。</small>";
      } else {
        out.innerHTML = "x＝" + x.toFixed(1) + " 时围不成三角形" +
          "<small>第三边必须满足 5−3＜x＜5＋3，即 2＜x＜8；现在 x 在范围外。</small>";
      }
    }
    $("xRange").addEventListener("input", drawRange);
    $("s02").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-x]");
      if (!b) return;
      $("xRange").value = b.getAttribute("data-x");
      drawRange();
    });
    drawRange();
  }

  /* ================= 03 稳定性 ================= */
  var s3 = $("stabStage");
  if (s3) {
    var TC = [158, 218], TL = 112;
    /* 等边三角形：外接圆半径 R = L/√3，顶点在圆心上方 R，下两点在 −R/2 */
    var R3 = TL / 1.732;
    var triLocal = [[TC[0], TC[1] - R3], [TC[0] - TL / 2, TC[1] + R3 / 2], [TC[0] + TL / 2, TC[1] + R3 / 2]];

    var tg = C6.svg("g", {}, s3);
    C6.svg("polygon", {
      points: triLocal.map(function (p) { return p.join(","); }).join(" "),
      fill: "rgba(79,107,58,.12)", stroke: "#4f6b3a", "stroke-width": 2.6
    }, tg);
    var triLabels = ["A", "B", "C"].map(function (name, i) {
      var P = triLocal[i], c = [(triLocal[0][0] + triLocal[1][0] + triLocal[2][0]) / 3, (triLocal[0][1] + triLocal[1][1] + triLocal[2][1]) / 3];
      var u = G.unit(G.sub(P, c));
      return G.txt(tg, G.add(P, G.mul(u, 22)), name, { "font-size": 17, "font-weight": 600, fill: "#3f5a2e" });
    });
    triLocal.forEach(function (P, i) {
      var P2 = triLocal[(i + 1) % 3], P3 = triLocal[(i + 2) % 3];
      C6.svg("path", { d: G.arc(P, P2, P3, 26), fill: "none", stroke: "#4f6b3a", "stroke-width": 1.8 }, tg);
      G.txt(tg, G.arcLabel(P, P2, P3, 26), "60°", { "font-size": 12, fill: "#3f5a2e" });
    });
    var hitsT = triLocal.map(function (P) {
      return G.circle(tg, P, 17, { fill: "rgba(79,107,58,0.001)", cursor: "grab" });
    });
    var tdx = 0, tdy = 0, lastT = null;

    function triBox() {
      var xs = triLocal.map(function (p) { return p[0] + tdx; });
      var ys = triLocal.map(function (p) { return p[1] + tdy; });
      return { x1: Math.min.apply(null, xs), x2: Math.max.apply(null, xs), y1: Math.min.apply(null, ys), y2: Math.max.apply(null, ys) };
    }
    function triMove(p) {
      if (!lastT) { lastT = p; return; }
      tdx += p.x - lastT.x; tdy += p.y - lastT.y;
      lastT = p;
      var b = triBox();
      if (b.x1 < 30) tdx += 30 - b.x1;
      if (b.x2 > 330) tdx -= b.x2 - 330;
      if (b.y1 < 40) tdy += 40 - b.y1;
      if (b.y2 > 390) tdy -= b.y2 - 390;
      tg.setAttribute("transform", "translate(" + tdx + "," + tdy + ")");
    }
    hitsT.forEach(function (h) {
      G.drag(s3, h, triMove, function () { lastT = null; }, function (p) { lastT = p; });
    });

    var QC = [512, 212], QL = 112, qe = 66;
    var qd = Math.sqrt(QL * QL - qe * qe);
    var qPoly = C6.svg("polygon", { fill: "rgba(205,106,46,.13)", stroke: "#cd6a2e", "stroke-width": 2.6 }, s3);
    var qLabels = ["A", "B", "C", "D"].map(function (name) {
      return G.txt(s3, [0, 0], name, { "font-size": 17, "font-weight": 600, fill: "#a3541f" });
    });
    var qArc = C6.svg("path", { fill: "none", stroke: "#cd6a2e", "stroke-width": 1.8 }, s3);
    var qAngleTxt = G.txt(s3, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var qTicks = [0, 1, 2, 3].map(function () {
      return C6.svg("line", { stroke: "#a3541f", "stroke-width": 3.2 }, s3);
    });
    var qHit = G.circle(s3, [QC[0], QC[1] - qe], 18, { fill: "rgba(205,106,46,0.001)", cursor: "grab" });

    function qPoints() {
      return [
        [QC[0] - qd, QC[1]],
        [QC[0], QC[1] - qe],
        [QC[0] + qd, QC[1]],
        [QC[0], QC[1] + qe]
      ];
    }
    function drawQ() {
      var P = qPoints();
      qPoly.setAttribute("points", P.map(function (p) { return p.join(","); }).join(" "));
      var dirs = [[-1, 0], [0, -1], [1, 0], [0, 1]];
      qLabels.forEach(function (lab, i) {
        lab.setAttribute("x", P[i][0] + dirs[i][0] * 22);
        lab.setAttribute("y", P[i][1] + dirs[i][1] * 22 + 5);
      });
      qArc.setAttribute("d", G.arc(P[0], P[1], P[3], 32));
      var lp = G.arcLabel(P[0], P[1], P[3], 32);
      qAngleTxt.setAttribute("x", lp[0]);
      qAngleTxt.setAttribute("y", lp[1]);
      var deg = 2 * Math.atan2(qe, qd) * 180 / Math.PI;
      qAngleTxt.textContent = C6.fmt(deg) + "°";
      for (var i = 0; i < 4; i++) {
        var m = G.mid(P[i], P[(i + 1) % 4]);
        var u = G.unit(G.sub(P[(i + 1) % 4], P[i]));
        var n = [-u[1], u[0]];
        var p1 = G.add(m, G.mul(n, -7)), p2 = G.add(m, G.mul(n, 7));
        qTicks[i].setAttribute("x1", p1[0]); qTicks[i].setAttribute("y1", p1[1]);
        qTicks[i].setAttribute("x2", p2[0]); qTicks[i].setAttribute("y2", p2[1]);
      }
      qHit.setAttribute("cx", P[1][0]);
      qHit.setAttribute("cy", P[1][1]);
      G.txt(s3, [QC[0], 372], "四边都锁在 " + QL, { "font-size": 13, fill: "#a3541f" });
      $("stabReadout").innerHTML = "三角形：三边锁定 " + TL + "，拖顶点只能整体平移，三个角仍是 60°——形状不变。" +
        "<small>四边形：四条边都锁定 " + QL + "，但 ∠A 现在是 " + C6.fmt(deg) + "°，∠B 是 " + C6.fmt(180 - deg) + "°——边长没变，角变了，形状也变了。</small>";
    }
    G.drag(s3, qHit, function (p) {
      var ne = clamp(QC[1] - p.y, 20, 105);
      qe = ne;
      qd = Math.sqrt(QL * QL - qe * qe);
      drawQ();
    });

    G.txt(s3, [158, 372], "三边锁定，形状唯一", { "font-size": 13, fill: "#4f6b3a" });
    G.txt(s3, [512, 40], "四边锁定，还能变形", { "font-size": 13, fill: "#a3541f" });
    drawQ();
    $("nudgeQuad").addEventListener("click", function () {
      qe = qe > 66 ? 32 : 94;
      qd = Math.sqrt(QL * QL - qe * qe);
      drawQ();
    });
    $("stabReset").addEventListener("click", function () {
      tdx = 0; tdy = 0;
      tg.setAttribute("transform", "translate(0,0)");
      qe = 66; qd = Math.sqrt(QL * QL - qe * qe);
      drawQ();
    });
  }
})();
"""
