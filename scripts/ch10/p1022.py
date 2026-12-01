# -*- coding: utf-8 -*-
"""10.2.2 加减消元法（2 屏：同列抵消 / 先配系数）"""

TITLE = "加减消元法"
SUBTITLE = "同一列系数相等或相反，就把两个方程相加或相减；系数不等，先乘成相等。"

GOAL = "本节做两件事：在同一列系数相反的方程组里选「相加」还是「相减」，看 +5y 与 −5y 抵消；在系数都不相等的方程组里选一组乘数，把一列配成相等再抵消。对应课本 p102 的加减消元与 p104 的「乘适当的数」。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>同一列系数抵消</h2></div>
    <p class="sec-sub">两个方程按 x、y、常数三列对齐。选「相加」或「相减」，看哪一列会消掉。</p>
    <div class="card">
      <div class="eqcols" id="addEqs">
        <span class="eqno">①</span><span>3x</span><span class="term" id="a1y">+ 5y</span><span>= 21</span>
        <span class="eqno">②</span><span>2x</span><span class="term" id="a2y">− 5y</span><span>= −11</span>
      </div>
      <div class="chiprow">
        <button class="chip" type="button" id="addBtn">① + ②</button>
        <button class="chip" type="button" id="subBtn">① − ②</button>
      </div>
      <div class="steps10" id="addSteps"></div>
      <div class="readout" id="addReadout">选一个运算<small>看 y 那一列的 +5y 与 −5y 会怎样。</small></div>
      <p class="note"><b>课本 p102：</b>两个二元一次方程中同一未知数的系数<b>相反或相等</b>时，把这两个方程的两边分别<b>相加或相减</b>，就能消去这个未知数。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>系数不等，先配成相等</h2></div>
    <p class="sec-sub">四张配方卡，每张给两个方程各乘一个数。选一张，看有没有一列能对上。</p>
    <div class="card">
      <div class="eqcols">
        <span class="eqno">①</span><span>2x</span><span>+ 3y</span><span>= 12</span>
        <span class="eqno">②</span><span>3x</span><span>− 2y</span><span>= 5</span>
      </div>
      <div class="relgrid" id="mulCards">
        <button class="relcard" type="button" data-i="0"><span class="rc-no">A</span><span>① × 3，② × 2</span></button>
        <button class="relcard" type="button" data-i="1"><span class="rc-no">B</span><span>① × 2，② × 3</span></button>
        <button class="relcard" type="button" data-i="2"><span class="rc-no">C</span><span>① × 2，② × 2</span></button>
        <button class="relcard" type="button" data-i="3"><span class="rc-no">D</span><span>① × 3，② × 3</span></button>
      </div>
      <div class="steps10" id="mulSteps"></div>
      <div class="readout" id="mulReadout">选一张配方卡<small>整行同乘：左边乘几，右边也要乘几。</small></div>
      <p class="note"><b>课本 p104：</b>当同一未知数的系数不相等也不相反时，可以把方程两边乘<b>适当的数</b>，使系数相等或相反，再加减。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>系数相反却相减</h3><p>+5y 与 −5y 要<b>相加</b>才抵消；相减会得到 10y，反而更复杂。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>相减时只改第一项符号</h3><p>①−② 是整行相减：2x 要减，−5y 要减，右边的 −11 也要减。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>乘系数只乘左边</h3><p>等式的性质要求两边同乘；3x + 4y = 16 乘 3，右边也要变成 48。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>配完系数就忘了加减</h3><p>配成相等或相反只是准备；还要把两个新方程相加或相减，才真正消元。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>同一列系数相反就相加，相等就相减</b>；<b>系数不等先整行同乘，配成相等或相反</b>；<b>加减之后只剩一个未知数</b>。
      <p class="transfer"><b>最容易丢分：</b>相反却相减；相减只改一项符号；乘系数漏乘右边；配完不做加减。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 17 题「共买金」列出的两个方程，系数一正一负时用加减更快；求函数解析式的待定系数法，也常用加减消元。<br>
        <b>教材复习题原型：</b>用加减法解方程组；先配系数再加减；判断用代入还是加减更简便。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 方程组 3x + 5y = 21，2x − 5y = −11 中，y 的系数相反，应把两个方程（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 相加</button>
          <button type="button" data-ok="0">B. 相减</button>
          <button type="button" data-ok="0">C. 相乘</button>
          <button type="button" data-ok="0">D. 相除</button>
        </div>
        <div class="q__fb"><b>解析：</b>+5y 与 −5y 相加得 0，y 被消去；相减会得到 10y。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 方程组 3x + 5y = 21，2x − 5y = −11 的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 3，y = 2</button>
          <button type="button" data-ok="1">B. x = 2，y = 3</button>
          <button type="button" data-ok="0">C. x = −2，y = 3</button>
          <button type="button" data-ok="0">D. x = 2，y = −3</button>
        </div>
        <div class="q__fb"><b>解析：</b>①+②：5x = 10，x = 2；代入①：6 + 5y = 21，y = 3。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 要消去 x，方程组 2x + 3y = 12，3x − 2y = 5 应变形为（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ①×2，②×2</button>
          <button type="button" data-ok="1">B. ①×3，②×2</button>
          <button type="button" data-ok="0">C. ①×2，②×3</button>
          <button type="button" data-ok="0">D. ①×3，②×3</button>
        </div>
        <div class="q__fb"><b>解析：</b>①×3 得 6x + 9y = 36，②×2 得 6x − 4y = 10，x 的系数都是 6，相减即可消去 x。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 方程组 2x + 3y = 12，3x − 2y = 5 的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 2，y = 3</button>
          <button type="button" data-ok="1">B. x = 3，y = 2</button>
          <button type="button" data-ok="0">C. x = 3，y = −2</button>
          <button type="button" data-ok="0">D. x = −3，y = 2</button>
        </div>
        <div class="q__fb"><b>解析：</b>①×3、②×2 后相减：13y = 26，y = 2；代入①：2x + 6 = 12，x = 3。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 下列方程组中，用加减法最简便的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. x + y = 5，x − y = 1</button>
          <button type="button" data-ok="0">B. y = 2x − 1，3x + 2y = 12</button>
          <button type="button" data-ok="0">C. x = 3y，2x + 5y = 11</button>
          <button type="button" data-ok="0">D. y = 10 − x，2x + y = 16</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 中 y 的系数一正一负，直接相加就消去 y；B、C、D 都有一个方程已经写成「y = …」或「x = …」，用代入更直接。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 10.2.2 加减消元法</h2>
  <p>2024 人教版七下第十章 10.2.2（p102–107），教材 3 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会看「同一列」的系数：相反就相加，相等就相减；系数不等时，会整行同乘把一列配成相等或相反；知道乘的时候右边也要乘。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「3x + 5y = 21，2x − 5y = −11。y 的系数一个是 +5，一个是 −5。把它们加起来，+5y 和 −5y 正好抵消，只剩 x。这就是加减消元。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「哪一列能消？」期望：y 列，系数 +5 与 −5 相反。</li>
    <li>「相反时加还是减？」期望：相加；相等时相减。</li>
    <li>「相减时右边要不要减？」期望：要，整行相减。</li>
    <li>「系数 2 和 3 怎么办？」期望：分别乘 3 和 2，配成 6 与 6。</li>
    <li>「乘的时候右边乘不乘？」期望：乘，等式两边同乘。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="add" data-target="s01" data-note="标准例：①+②，+5y 与 −5y 抵消。">相加</button>
    <button class="tool-btn" type="button" data-preset="sub" data-target="s01" data-note="易错例：①−②，y 没有消掉。">相减</button>
    <button class="tool-btn" type="button" data-preset="mul" data-target="s02" data-note="配系数：A 消 x，B 消 y，C、D 对不上。">配系数</button>
  </div>
  <p id="presetNote">相加：系数相反；相减：系数相等；配系数：整行同乘。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「相反为什么不是相减？」→ 看屏 1，相减后是 10y，没消掉。</li>
    <li>「只乘左边行不行？」→ 不行，等式两边要同乘，否则等式不成立。</li>
    <li>「C、D 为什么不行？」→ 两列系数都对不上，加减后仍是两个未知数。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：看同一列 → 相反相加、相等相减 → 系数不等先整行同乘。题单 6 题：判加/减、解方程组、配系数、解方程组、选方法、检验。</p>

  <h3>课后 1 题</h3>
  <p>解 2x + 3y = 16，3x − 3y = 9。y 的系数相反，①+② 得 5x = 25，x = 5；回代得 y = 2。</p>

  <h3>长春落点</h3>
  <p>2024 年第 17 题的两个方程可用加减法快速求解；待定系数法求函数解析式也常回到加减消元。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 01 相加 / 相减 ---------- */
  var addBtn = $("addBtn");
  if (addBtn) {
    var a1y = $("a1y"), a2y = $("a2y"), addSteps = $("addSteps"), addRo = $("addReadout");

    function clearMarks() {
      a1y.classList.remove("is-gone", "is-hit");
      a2y.classList.remove("is-gone", "is-hit");
      addBtn.classList.remove("is-on");
      $("subBtn").classList.remove("is-on");
      addSteps.innerHTML = "";
    }
    function doAdd() {
      clearMarks();
      addBtn.classList.add("is-on");
      a1y.classList.add("is-gone");
      a2y.classList.add("is-gone");
      addSteps.innerHTML =
        "<span class=\"is-key\">y 列：+5y + (−5y) = 0，y 消掉了</span>" +
        "<span>x 列：3x + 2x = 5x</span>" +
        "<span>常数：21 + (−11) = 10</span>" +
        "<span>得 <b>5x = 10</b>，所以 <b>x = 2</b></span>" +
        "<span>回代①：3×2 + 5y = 21，得 <b>y = 3</b></span>";
      addRo.innerHTML = "y 那一列抵消了<small>+5y 与 −5y 相加为 0，方程组变成一个一元一次方程；解出 x 后再回代求 y。</small>";
    }
    function doSub() {
      clearMarks();
      $("subBtn").classList.add("is-on");
      addSteps.innerHTML =
        "<span class=\"is-key\">y 列：+5y − (−5y) = 10y，没有消掉</span>" +
        "<span>x 列：3x − 2x = x</span>" +
        "<span>常数：21 − (−11) = 32</span>" +
        "<span>得 <b>x + 10y = 32</b>，还是两个未知数</span>";
      addRo.innerHTML = "y 没有消掉<small>系数相反时要用加法；相减会把 −5y 变成 +5y，y 反而更多。</small>";
    }
    addBtn.addEventListener("click", doAdd);
    $("subBtn").addEventListener("click", doSub);
  }

  /* ---------- 02 配系数 ---------- */
  var mulCards = $("mulCards");
  if (mulCards) {
    var mdata = [
      {
        head: "①×3：6x + 9y = 36；②×2：6x − 4y = 10",
        key: "x 列配成 6 与 6，相等 → 相减",
        steps: "两式相减：13y = 26 → y = 2；回代①：2x + 6 = 12 → x = 3",
        sol: "x = 3，y = 2",
        ok: true,
        note: "消去的是 x；两个方程整行同乘，右边的 12 与 5 也分别乘了 3 和 2。"
      },
      {
        head: "①×2：4x + 6y = 24；②×3：9x − 6y = 15",
        key: "y 列配成 6 与 −6，相反 → 相加",
        steps: "两式相加：13x = 39 → x = 3；回代①：6 + 3y = 12 → y = 2",
        sol: "x = 3，y = 2",
        ok: true,
        note: "消去的是 y；同一组方程，选消 x 或消 y 都能做，看哪一列更好配。"
      },
      {
        head: "①×2：4x + 6y = 24；②×2：6x − 4y = 10",
        key: "x 列是 4 与 6，y 列是 6 与 −4，都对不上",
        steps: "无论相加还是相减，都还剩两个未知数",
        sol: "没有消元",
        ok: false,
        note: "两个方程乘同一个数，只能把一组系数整体放大，消不掉；要让某一列相等或相反，两个方程要乘不同的数。"
      },
      {
        head: "①×3：6x + 9y = 36；②×3：9x − 6y = 15",
        key: "x 列是 6 与 9，y 列是 9 与 −6，都对不上",
        steps: "无论相加还是相减，都还剩两个未知数",
        sol: "没有消元",
        ok: false,
        note: "同上：整行同乘是对的，但乘数选得不对，配不出相等或相反的一列。"
      }
    ];
    mulCards.querySelectorAll(".relcard").forEach(function (b) {
      b.addEventListener("click", function () {
        var i = parseInt(b.getAttribute("data-i"), 10), d = mdata[i];
        mulCards.querySelectorAll(".relcard").forEach(function (x, k) {
          x.classList.toggle("is-on", k === i);
        });
        $("mulSteps").innerHTML =
          "<span>" + d.head + "</span>" +
          "<span class=\"is-key\">" + d.key + "</span>" +
          "<span>" + d.steps + "</span>" +
          (d.ok ? "<span>所以 <b>" + d.sol + "</b></span>" : "");
        $("mulReadout").innerHTML = d.key + "<small>" + d.note + "</small>";
      });
    });
  }
})();
"""
