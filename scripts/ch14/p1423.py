# -*- coding: utf-8 -*-
"""14.2.3 用 SSS 判定与尺规作图（2 屏：三边定形 / 已知三边作三角形）"""

from geo import GEO_CSS, GEO_JS

TITLE = "用 SSS 判定与尺规作图"
SUBTITLE = "三条边分别相等，两个三角形全等；已知三边，用圆规和直尺就能把三角形作出来。"

GOAL = "本节做两件事：拖三条边，看三边满足关系时三角形唯一、不满足时围不成；再按尺规作图的四步，用两段弧的交点作出已知三边的三角形，并说清每一步的依据。对应课本 p37–41。"

EXTRA_CSS = GEO_CSS + r"""
  .ruler-note { display: grid; gap: 6px; margin-top: 10px; font-size: 13.5px; color: var(--ink2); }
  .ruler-note div { padding: 7px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .ruler-note b { color: var(--brand-deep); }
  .ruler-note .is-on { border-color: var(--brand); background: #fbf5e8; }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三条边，把三角形定死</h2></div>
    <p class="sec-sub">拖动 a、b、c 三条边。满足三边关系时，两条弧只有一个交点；不满足时，围不成三角形。</p>
    <div class="card">
      <div class="slider-row">
        <label for="sssA">a = BC</label>
        <input id="sssA" type="range" min="3" max="10" step="0.5" value="6">
        <span class="slider-val" id="sssAVal">6</span>
      </div>
      <div class="slider-row">
        <label for="sssB">b = CA</label>
        <input id="sssB" type="range" min="3" max="10" step="0.5" value="5">
        <span class="slider-val" id="sssBVal">5</span>
      </div>
      <div class="slider-row">
        <label for="sssC">c = AB</label>
        <input id="sssC" type="range" min="3" max="10" step="0.5" value="4">
        <span class="slider-val" id="sssCVal">4</span>
      </div>
      <div class="stage"><svg id="sssStage" viewBox="0 0 680 420" role="img" aria-label="三边确定的三角形"></svg></div>
      <div class="readout" id="sssReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" data-sss="3,4,5">3、4、5</button>
        <button class="btn" type="button" data-sss="5,5,5">5、5、5</button>
        <button class="btn" type="button" data-sss="3,4,8">3、4、8（围不成）</button>
      </div>
      <p class="note"><b>课本 p37：</b>三边分别相等的两个三角形全等（SSS）。三条边一旦确定，两条弧的交点只有一个，三角形的形状和大小就唯一确定。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>已知三边，尺规作三角形</h2></div>
    <p class="sec-sub">已知 a＝BC、b＝CA、c＝AB。按下面四步作图，点「下一步」看每一段弧和依据。</p>
    <div class="card">
      <div class="slider-row">
        <label for="drawA">a = BC</label>
        <input id="drawA" type="range" min="4" max="7" step="0.5" value="6">
        <span class="slider-val" id="drawAVal">6</span>
      </div>
      <div class="slider-row">
        <label for="drawB">b = CA</label>
        <input id="drawB" type="range" min="4" max="7" step="0.5" value="5">
        <span class="slider-val" id="drawBVal">5</span>
      </div>
      <div class="slider-row">
        <label for="drawC">c = AB</label>
        <input id="drawC" type="range" min="4" max="7" step="0.5" value="4">
        <span class="slider-val" id="drawCVal">4</span>
      </div>
      <div class="stage"><svg id="drawStage" viewBox="0 0 680 400" role="img" aria-label="尺规作已知三边的三角形"></svg></div>
      <div class="ruler-note" id="rulerNote">
        <div data-rule="1"><b>①</b> 作线段 BC＝a</div>
        <div data-rule="2"><b>②</b> 以 B 为圆心、c 为半径画弧</div>
        <div data-rule="3"><b>③</b> 以 C 为圆心、b 为半径画弧，两弧交于 A</div>
        <div data-rule="4"><b>④</b> 连接 AB、AC，△ABC 即为所求</div>
      </div>
      <div class="readout" id="drawReadout"></div>
      <div class="preset-row">
        <button class="btn" type="button" id="ruleNext">下一步</button>
        <button class="btn" type="button" id="ruleReset">重来</button>
      </div>
      <p class="note"><b>作图依据：</b>两弧的交点 A 到 B 的距离等于 c、到 C 的距离等于 b，所以 △ABC 的三边就是 a、b、c；由 SSS，这样的三角形唯一。若两弧没有交点，说明三条线段围不成三角形。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>三边关系没验</h3><p>三条线段不一定能围成三角形。两短边之和必须大于最长边，否则两弧没有交点。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>尺规作图用刻度尺量</h3><p>尺规作图只允许无刻度直尺和圆规。长度要用圆规截取，不能拿刻度尺量着画。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>弧的半径取错</h3><p>以 B 为圆心时半径是 c（AB），以 C 为圆心时半径是 b（AC），不要反。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>SSS 与 SAS 混用</h3><p>SSS 需要三组边；只给两组边时必须补夹角，才能用 SAS。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>三边分别相等的两个三角形全等（SSS）</b>；<b>已知三边，用两弧交点作三角形，依据是 SSS</b>；<b>三边不满足关系时，围不成三角形</b>。
      <p class="transfer"><b>最容易丢分：</b>不作图直接写「如图」；弧的半径取反；用刻度尺量长度；三边关系没验。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 7 题用尺规在 BC 上找点 D 使 △ACD 为等腰三角形，判断作法正误，依据就是 SSS 与垂直平分线的性质；2022 年第 18 题在网格中作与已知三角形全等的三角形，也要用到三边对应相等。<br>
        <b>教材复习题原型：</b>已知三边作三角形；判断三条线段能否组成三角形；用 SSS 证明线段、角相等。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列条件中，能用 SSS 判定 △ABC≌△DEF 的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. AB＝DE，BC＝EF，CA＝FD</button>
          <button type="button" data-ok="0">B. AB＝DE，BC＝EF，∠B＝∠E</button>
          <button type="button" data-ok="0">C. ∠A＝∠D，∠B＝∠E，AB＝DE</button>
          <button type="button" data-ok="0">D. AB＝DE，∠A＝∠D，AC＝DF</button>
        </div>
        <div class="q__fb"><b>解析：</b>SSS 需要三组边分别相等；B 是 SAS，C 是 ASA，D 是 SAS。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知三边 a＝6，b＝5，c＝4，用尺规作三角形。以 B 为圆心画弧时，半径应取（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. a</button>
          <button type="button" data-ok="0">B. b</button>
          <button type="button" data-ok="1">C. c</button>
          <button type="button" data-ok="0">D. a＋b</button>
        </div>
        <div class="q__fb"><b>解析：</b>B 到 A 的距离是 c＝AB，所以以 B 为圆心、c 为半径画弧；以 C 为圆心时半径是 b。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 长度分别为 3、4、8 的三条线段（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 能组成三角形</button>
          <button type="button" data-ok="1">B. 不能组成三角形</button>
          <button type="button" data-ok="0">C. 只能组成直角三角形</button>
          <button type="button" data-ok="0">D. 无法判断</button>
        </div>
        <div class="q__fb"><b>解析：</b>3＋4＜8，两短边之和小于最长边，两弧没有交点，围不成三角形。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 用尺规作已知三边的三角形，最后连接 AB、AC 的依据是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 两点确定一条直线</button>
          <button type="button" data-ok="0">B. 两点之间线段最短</button>
          <button type="button" data-ok="1">C. 三边分别相等的两个三角形全等（SSS）</button>
          <button type="button" data-ok="0">D. 三角形内角和定理</button>
        </div>
        <div class="q__fb"><b>解析：</b>两弧交点保证 AB＝c、AC＝b，再加上 BC＝a，三边分别相等，由 SSS 知所作三角形唯一。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在 △ABC 和 △DEF 中，AB＝DE，BC＝EF，AC＝DF，则（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. △ABC≌△DEF（SSS）</button>
          <button type="button" data-ok="0">B. △ABC≌△DEF（SAS）</button>
          <button type="button" data-ok="0">C. 不能判定全等</button>
          <button type="button" data-ok="0">D. 只有 AB＝BC 时才能全等</button>
        </div>
        <div class="q__fb"><b>解析：</b>三组边分别相等，直接用 SSS。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.2.3 用 SSS 判定与尺规作图</h2>
  <p>2024 人教版八上第十四章 14.2（p37–41），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>掌握 SSS 基本事实；会用尺规作已知三边的三角形，并说出作图依据；知道三边不满足关系时围不成三角形。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「给你三根小棒，长度固定，摆成的三角形还变不变？不变，这就是 SSS。今天还要用圆规和直尺，把这三根小棒摆成的三角形准确地画在纸上。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「三边确定，三角形唯一吗？」期望：唯一，两弧只有一个交点。</li>
    <li>「3、4、8 能围成吗？」期望：不能，3＋4＜8。</li>
    <li>「以 B 为圆心，半径取哪条边？」期望：c＝AB。</li>
    <li>「两弧为什么能交出 A？」期望：A 到 B 等于 c，到 C 等于 b。</li>
    <li>「尺规作图能用刻度尺量吗？」期望：不能，只能用圆规截取。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="sss" data-target="s01" data-note="三边定形：点 3、4、5 与 3、4、8 对比。">三边定形</button>
    <button class="tool-btn" type="button" data-preset="draw" data-target="s02" data-note="尺规作图：按下一步看两弧交点。">尺规作图</button>
    <button class="tool-btn" type="button" data-preset="bad" data-target="s01" data-note="围不成：3、4、8 两弧无交点。">围不成</button>
  </div>
  <p id="presetNote">三边定形：唯一；尺规作图：两弧交点；围不成：两短边之和小于最长边。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「三边一样，不就全等了吗？」→ 对，这就是 SSS；但要看三组边是否分别对应。</li>
    <li>「弧画大一点小一点都不行吗？」→ 半径必须等于指定边长，否则交点不是所求。</li>
    <li>「为什么两弧只有一个交点？」→ 因为两条弧分别在 BC 的两侧，取上方那个。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书：SSS——三边分别相等；尺规四步——作 BC、以 B 为圆心 c、以 C 为圆心 b、连 AB、AC。题单 6 题：判断 SSS、补条件、尺规步骤排序、作图依据、三边关系、简单证明。</p>

  <h3>课后 1 题</h3>
  <p>已知线段 a、b、c，且 a＋b＞c，b＋c＞a，c＋a＞b。用尺规作 △ABC，使 BC＝a，CA＝b，AB＝c。答：按四步作图，两弧交点即为 A，依据 SSS。</p>

  <h3>长春落点</h3>
  <p>2021 年第 7 题尺规作图判断、2022 年第 18 题网格作图，都要用到 SSS 或三边对应相等；作图题不写依据是常见失分点。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  function setLine(n, P, Q) { n.setAttribute("x1", P[0]); n.setAttribute("y1", P[1]); n.setAttribute("x2", Q[0]); n.setAttribute("y2", Q[1]); }
  function setT(n, P, s) { n.setAttribute("x", P[0]); n.setAttribute("y", P[1]); n.textContent = s; }
  function fmt(v) { return C6.fmt(v); }
  function apex(B, C, c, b, u) {
    var a = G.dist(B, C) / u;
    if (a <= 1e-9) return null;
    var x = (a * a + c * c - b * b) / (2 * a);
    var h2 = c * c - x * x;
    if (h2 <= 1e-9) return null;
    var h = Math.sqrt(h2);
    var ux = G.unit(G.sub(C, B));
    var m = G.add(B, G.mul(ux, x * u));
    return G.add(m, G.mul([ux[1], -ux[0]], h * u));
  }

  /* ================= 01 三边定形 ================= */
  var svg1 = $("sssStage");
  if (svg1) {
    var u1 = 34, B1 = [120, 340];
    var a = 6, b = 5, c = 4;
    var tri = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2.2 }, svg1);
    var sAB1 = G.line(svg1, B1, [0, 0], { stroke: "#a3541f", "stroke-width": 3 });
    var sBC = G.line(svg1, B1, [0, 0], { stroke: "#4f6b3a", "stroke-width": 3 });
    var sCA = G.line(svg1, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 3 });
    var labA1 = G.txt(svg1, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var labB1 = G.txt(svg1, [0, 0], "B", { "font-size": 15, "font-weight": 600 });
    var labC1 = G.txt(svg1, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var warn = G.txt(svg1, [340, 60], "", { "font-size": 15, "font-weight": 600, fill: "#a33b24" });
    var sideAB = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var sideBC = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var sideCA = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });

    function sideLab(P, Q, R) { var m = G.mid(P, Q), o = G.sub(m, R); return G.add(m, G.mul(G.unit(o), 18)); }
    function draw1() {
      var C = [B1[0] + a * u1, B1[1]];
      var A = apex(B1, C, c, b, u1);
      var ok = A && A[1] > 40 && C[0] < 650;
      if (!ok) {
        tri.setAttribute("points", "");
        sAB1.setAttribute("x1", 0); sAB1.setAttribute("y1", 0); sAB1.setAttribute("x2", 0); sAB1.setAttribute("y2", 0);
        sBC.setAttribute("x1", B1[0]); sBC.setAttribute("y1", B1[1]); sBC.setAttribute("x2", C[0]); sBC.setAttribute("y2", C[1]);
        sCA.setAttribute("x1", 0); sCA.setAttribute("y1", 0); sCA.setAttribute("x2", 0); sCA.setAttribute("y2", 0);
        setT(labA1, [340, 200], "A 不存在"); setT(labB1, [B1[0] - 16, B1[1] + 22], "B"); setT(labC1, [C[0] + 16, C[1] + 22], "C");
        warn.textContent = "两弧没有交点：围不成三角形";
        sideAB.textContent = ""; sideCA.textContent = "";
        setT(sideBC, [G.mid(B1, C)[0], B1[1] + 22], "BC=" + fmt(a));
        $("sssReadout").innerHTML = "<b>围不成：</b>a＝" + fmt(a) + "，b＝" + fmt(b) + "，c＝" + fmt(c) +
          "。以 B 为圆心、c 为半径的弧与以 C 为圆心、b 为半径的弧没有交点，三条线段不能首尾相接。";
        return;
      }
      tri.setAttribute("points", A.join(",") + " " + B1.join(",") + " " + C.join(","));
      setLine(sAB1, A, B1); setLine(sBC, B1, C); setLine(sCA, C, A);
      setT(labA1, [A[0], A[1] - 14], "A"); setT(labB1, [B1[0] - 16, B1[1] + 22], "B"); setT(labC1, [C[0] + 16, C[1] + 22], "C");
      warn.textContent = "";
      setT(sideAB, sideLab(A, B1, C), "c=" + fmt(c));
      setT(sideBC, sideLab(B1, C, A), "a=" + fmt(a));
      setT(sideCA, sideLab(C, A, B1), "b=" + fmt(b));
      var okIneq = a + b > c && b + c > a && c + a > b;
      $("sssReadout").innerHTML = "<b>三边：</b>a＝" + fmt(a) + "，b＝" + fmt(b) + "，c＝" + fmt(c) + "。" +
        (okIneq ? "两条弧只有一个交点 A，三角形唯一确定；三边分别相等的两个三角形全等（SSS）。" : "三边关系不满足，围不成三角形。");
    }
    $("sssA").addEventListener("input", function () { a = +this.value; $("sssAVal").textContent = this.value; draw1(); });
    $("sssB").addEventListener("input", function () { b = +this.value; $("sssBVal").textContent = this.value; draw1(); });
    $("sssC").addEventListener("input", function () { c = +this.value; $("sssCVal").textContent = this.value; draw1(); });
    var pre = document.querySelectorAll("button[data-sss]");
    for (var i = 0; i < pre.length; i++) {
      pre[i].addEventListener("click", function () {
        var v = this.getAttribute("data-sss").split(",");
        a = +v[0]; b = +v[1]; c = +v[2];
        $("sssA").value = a; $("sssB").value = b; $("sssC").value = c;
        $("sssAVal").textContent = a; $("sssBVal").textContent = b; $("sssCVal").textContent = c;
        draw1();
      });
    }
    draw1();
  }

  /* ================= 02 尺规作图 ================= */
  var svg2 = $("drawStage");
  if (svg2) {
    var u2 = 34, B2 = [150, 330];
    var da = 6, db = 5, dc = 4, step = 1;
    var segBC = G.line(svg2, B2, [0, 0], { stroke: "#4f6b3a", "stroke-width": 3 });
    var arcB = C6.svg("path", { d: "", fill: "none", stroke: "#a3541f", "stroke-width": 1.6, "stroke-dasharray": "6 5" }, svg2);
    var arcC = C6.svg("path", { d: "", fill: "none", stroke: "#2f6f8f", "stroke-width": 1.6, "stroke-dasharray": "6 5" }, svg2);
    var sAB = G.line(svg2, B2, [0, 0], { stroke: "#a3541f", "stroke-width": 3 });
    var sAC = G.line(svg2, [0, 0], [0, 0], { stroke: "#2f6f8f", "stroke-width": 3 });
    var dotA = G.circle(svg2, [0, 0], 5, { fill: "#a3541f" });
    var labA = G.txt(svg2, [0, 0], "A", { "font-size": 15, "font-weight": 600 });
    var labB = G.txt(svg2, [B2[0] - 16, B2[1] + 22], "B", { "font-size": 15, "font-weight": 600 });
    var labC = G.txt(svg2, [0, 0], "C", { "font-size": 15, "font-weight": 600 });
    var markBC = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#4f6b3a" });
    var markAB = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#a3541f" });
    var markAC = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#2f6f8f" });
    var warn2 = G.txt(svg2, [340, 60], "", { "font-size": 14.5, "font-weight": 600, fill: "#a33b24" });

    function sideLab(P, Q, R) { var m = G.mid(P, Q), o = G.sub(m, R); return G.add(m, G.mul(G.unit(o), 16)); }
    function draw2() {
      var C = [B2[0] + da * u2, B2[1]];
      var A = apex(B2, C, dc, db, u2);
      var ok = A && A[1] > 40 && C[0] < 650;
      setLine(segBC, B2, C);
      setT(labC, [C[0] + 16, C[1] + 22], "C");
      setT(markBC, [G.mid(B2, C)[0], B2[1] + 22], "a=" + fmt(da));
      var rB = dc * u2, rC = db * u2;
      arcB.setAttribute("d", "M" + (B2[0] - rB) + " " + B2[1] + " A" + rB + " " + rB + " 0 0 1 " + (B2[0] + rB) + " " + B2[1]);
      arcC.setAttribute("d", "M" + (C[0] - rC) + " " + C[1] + " A" + rC + " " + rC + " 0 0 1 " + (C[0] + rC) + " " + C[1]);
      arcB.setAttribute("opacity", step >= 2 ? 1 : 0);
      arcC.setAttribute("opacity", step >= 3 ? 1 : 0);
      if (!ok) {
        sAB.setAttribute("opacity", 0); sAC.setAttribute("opacity", 0); dotA.setAttribute("opacity", 0);
        labA.setAttribute("opacity", 0); markAB.textContent = ""; markAC.textContent = "";
        warn2.textContent = "两弧没有交点，三条线段围不成三角形";
        $("drawReadout").innerHTML = "<b>注意：</b>a＝" + fmt(da) + "，b＝" + fmt(db) + "，c＝" + fmt(dc) + "，三边关系不满足，两弧没有交点，无法作出三角形。";
        return;
      }
      warn2.textContent = "";
      dotA.setAttribute("cx", A[0]); dotA.setAttribute("cy", A[1]);
      dotA.setAttribute("opacity", step >= 3 ? 1 : 0);
      setT(labA, [A[0], A[1] - 14], "A");
      labA.setAttribute("opacity", step >= 3 ? 1 : 0);
      setLine(sAB, A, B2); setLine(sAC, A, C);
      sAB.setAttribute("opacity", step >= 4 ? 1 : 0);
      sAC.setAttribute("opacity", step >= 4 ? 1 : 0);
      setT(markAB, sideLab(A, B2, C), "c=" + fmt(dc));
      setT(markAC, sideLab(A, C, B2), "b=" + fmt(db));
      markAB.setAttribute("opacity", step >= 4 ? 1 : 0);
      markAC.setAttribute("opacity", step >= 4 ? 1 : 0);
      var msg = ["", "① 作线段 BC＝a，得到 B、C 两点。", "② 以 B 为圆心、c 为半径画弧，A 一定在这条弧上。", "③ 以 C 为圆心、b 为半径画弧，两弧的交点就是 A。", "④ 连接 AB、AC，△ABC 的三边分别是 a、b、c，由 SSS 知三角形唯一。"][step];
      $("drawReadout").innerHTML = "<b>第 " + step + " 步：</b>" + msg;
    }
    $("drawA").addEventListener("input", function () { da = +this.value; $("drawAVal").textContent = this.value; draw2(); });
    $("drawB").addEventListener("input", function () { db = +this.value; $("drawBVal").textContent = this.value; draw2(); });
    $("drawC").addEventListener("input", function () { dc = +this.value; $("drawCVal").textContent = this.value; draw2(); });
    function lightRules() {
      var ds = $("rulerNote").querySelectorAll("div");
      for (var i = 0; i < ds.length; i++) ds[i].classList.toggle("is-on", +ds[i].getAttribute("data-rule") === step);
    }
    $("ruleNext").addEventListener("click", function () { if (step < 4) step++; lightRules(); draw2(); });
    $("ruleReset").addEventListener("click", function () { step = 1; lightRules(); draw2(); });
    lightRules();
    draw2();
  }
})();
"""
