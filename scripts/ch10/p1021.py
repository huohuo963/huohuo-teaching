# -*- coding: utf-8 -*-
"""10.2.1 代入消元法（2 屏：亲手替换 / 选变形）"""

TITLE = "代入消元法"
SUBTITLE = "把一个未知数换成含另一个未知数的式子，再代进另一个方程。"

GOAL = "本节做两件事：先点式子卡「y = 10 − x」，再点第二个方程里的 y，亲手把 y 换掉，看方程从两个未知数变成一个；再比较四种变形，看从哪个方程、表示哪个未知数最省事。对应课本 p98 的代入消元与 p100 例 1。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>把一个式子，换进另一个式子</h2></div>
    <p class="sec-sub">先点下面的式子卡，再点第二个方程里的 y。</p>
    <div class="card">
      <div class="eqbox">
        <div class="eqrow"><span class="eqno">①</span><span>x + <span class="term" id="yTerm1">y</span> = 10</span></div>
        <div class="eqrow"><span class="eqno">②</span><span>2x + <span class="term" id="yTerm2">y</span> = 16</span></div>
      </div>
      <div class="chiprow">
        <button class="chip" type="button" id="chipY">y = 10 − x（由①变形）</button>
        <button class="btn" type="button" id="subReset">重来</button>
      </div>
      <div class="steps10" id="subSteps"></div>
      <div class="readout" id="subReadout"></div>
      <p class="note"><b>课本 p98：</b>把二元一次方程组中一个方程的一个未知数用含另一个未知数的式子表示出来，再代入另一个方程，实现<b>消元</b>。换掉的是<b>同一个量</b>：①里的 y 和②里的 y 是同一个 y。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>从哪个方程变形，更省事</h2></div>
    <p class="sec-sub">同一组方程，四张变形卡都能往下做。选一张，看代进去以后是什么样。</p>
    <div class="card">
      <div class="eqbox">
        <div class="eqrow"><span class="eqno">①</span><span>x − y = 3</span></div>
        <div class="eqrow"><span class="eqno">②</span><span>3x − 8y = 14</span></div>
      </div>
      <div class="relgrid" id="formCards">
        <button class="relcard" type="button" data-i="0"><span class="rc-no">A</span><span>由①得 x = 3 + y，代入②</span></button>
        <button class="relcard" type="button" data-i="1"><span class="rc-no">B</span><span>由①得 y = x − 3，代入②</span></button>
        <button class="relcard" type="button" data-i="2"><span class="rc-no">C</span><span>由②得 x = (14 + 8y) ÷ 3，代入①</span></button>
        <button class="relcard" type="button" data-i="3"><span class="rc-no">D</span><span>由②得 y = (3x − 14) ÷ 8，代入①</span></button>
      </div>
      <div class="steps10" id="formOut"></div>
      <div class="readout" id="formReadout"></div>
      <p class="note"><b>课本 p100 例 1：</b>x − y = 3，3x − 8y = 14。「方程①中 x 的系数是 1，用含 y 的式子表示 x，比较简便。」</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>只换了一半</h3><p>把 2x + y 里的 y 换成 10 − x，却把 2x 里的 x 也一起换掉。换的只是<b>那一个 y</b>。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>忘记加括号</h3><p>2x + 10 − x 与 2x + (10 − x) 在代入那一刻要写成后者，才看得出「整个式子替换了一个量」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>从系数复杂的方程里解 x</h3><p>明明①里 x 的系数是 1，却从②里解 x，硬造出分数，越算越乱。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>解出 x 就停</h3><p>二元方程组的解是一对数；求出 x 后还要<b>回代</b>求 y，并写成 x = …，y = …。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>代入 = 用一个式子换掉另一个方程里的同一个未知数</b>；<b>变形优先选系数是 1 的那个方程</b>。
      <p class="transfer"><b>最容易丢分：</b>只换一半；忘加括号；从系数复杂的方程解 x；求出 x 不回代。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 17 题「共买金」：设人数 x、金价 y，由「人出四百，盈三千四百」「人出三百，盈一百」列两个方程，解完作答。代入法是解这个方程组的两条路之一。<br>
        <b>教材复习题原型：</b>用代入法解方程组；先变形再代入；把「解」代回原方程检验。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 由 x + y = 10，用含 x 的式子表示 y，得（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. y = 10 − x</button>
          <button type="button" data-ok="0">B. y = 10 + x</button>
          <button type="button" data-ok="0">C. y = x − 10</button>
          <button type="button" data-ok="0">D. y = 10x</button>
        </div>
        <div class="q__fb"><b>解析：</b>把 x 移到右边，符号要变：y = 10 − x。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 用代入法解方程组 x + y = 5，2x − y = 1，它的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 1，y = 4</button>
          <button type="button" data-ok="1">B. x = 2，y = 3</button>
          <button type="button" data-ok="0">C. x = 3，y = 2</button>
          <button type="button" data-ok="0">D. x = 4，y = 1</button>
        </div>
        <div class="q__fb"><b>解析：</b>由 x + y = 5 得 y = 5 − x，代入 2x − (5 − x) = 1，得 3x = 6，x = 2，y = 3。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 把 y = 3x − 1 代入 2x + y = 7，得到的方程是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2x + 3x = 7</button>
          <button type="button" data-ok="1">B. 2x + (3x − 1) = 7</button>
          <button type="button" data-ok="0">C. 2x + 3x − 1 = 1</button>
          <button type="button" data-ok="0">D. 2(3x − 1) + y = 7</button>
        </div>
        <div class="q__fb"><b>解析：</b>把第二个方程里的 y 整个换成 3x − 1，要加括号写成 2x + (3x − 1) = 7；A 漏掉了 −1，C 把右边的 7 也改了。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 用代入法解方程组 x − y = 3，3x − 8y = 14，它的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 2，y = 1</button>
          <button type="button" data-ok="0">B. x = −2，y = −1</button>
          <button type="button" data-ok="1">C. x = 2，y = −1</button>
          <button type="button" data-ok="0">D. x = 1，y = −2</button>
        </div>
        <div class="q__fb"><b>解析：</b>由①得 x = 3 + y，代入②：3(3 + y) − 8y = 14，9 + 3y − 8y = 14，−5y = 5，y = −1，x = 2。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 解方程组时，下列变形最简便的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 从 3x + 2y = 12 中解出 x</button>
          <button type="button" data-ok="1">B. 从 x − y = 3 中解出 x</button>
          <button type="button" data-ok="0">C. 从 5x − 7y = 1 中解出 y</button>
          <button type="button" data-ok="0">D. 从 4x + 9y = 20 中解出 x</button>
        </div>
        <div class="q__fb"><b>解析：</b>选系数是 1 的未知数变形，不会出现分数。x − y = 3 中 x 的系数是 1，直接得 x = 3 + y。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 10.2.1 代入消元法</h2>
  <p>2024 人教版七下第十章 10.2.1（p98–101），教材 2 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>说清代入消元的本质：用含一个未知数的式子替换另一个方程里的同一个未知数；会把「换掉的是同一个量」讲出来；会选系数是 1 的方程变形，避免分数。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「x + y = 10，2x + y = 16。两个方程里的 y 是同一个 y。既然 y = 10 − x，我就把第二个方程里的 y 整个换成 10 − x。换完，第二个方程里就没有 y 了，只剩 x，一元一次方程就会解了。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「y = 10 − x 是从哪个方程来的？」期望：由①变形，不是凭空来的。</li>
    <li>「换掉的是哪个 y？」期望：②里的 y；①里的 y 不动。</li>
    <li>「为什么换完就能解？」期望：少了一个未知数，变成一元一次方程。</li>
    <li>「从②里解 x 行不行？」期望：行，但会出现分数，不如从①解。</li>
    <li>「求出 x = 6 就算完了吗？」期望：没有，还要回代求 y，写成一对数。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="sub" data-target="s01" data-note="标准例：点式子卡，再点②里的 y。">亲手替换</button>
    <button class="tool-btn" type="button" data-preset="frac" data-target="s02" data-note="易错例：选 C 或 D，看分数从哪来。">分数变形</button>
    <button class="tool-btn" type="button" data-preset="best" data-target="s02" data-note="对比：A、B 不出现分数，课本选 A。">选最省事</button>
  </div>
  <p id="presetNote">亲手替换：换的是同一个 y；分数变形：系数不是 1；选最省事：系数是 1。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「2x 里的 x 也要换成 10 − x 吧？」→ 指着②说：换的是 y，2x 里的 x 不动。</li>
    <li>「为什么加括号？」→ 让他在屏 1 看替换后的 2x + (10 − x)，再去括号。</li>
    <li>「C、D 也能做，为什么不用？」→ 能解，但分数多、容易错；选系数 1。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书四步：变形（用含一个未知数的式子表示另一个）→ 代入（换掉同一个量）→ 解一元一次方程 → 回代写解。题单 6 题：直接代入、先变形、判断方程、解方程组、选最简变形、检验。</p>

  <h3>课后 1 题</h3>
  <p>用代入法解 x + 2y = 7，3x − y = 7。由①得 x = 7 − 2y，代入②：21 − 6y − y = 7，y = 2，x = 3。</p>

  <h3>长春落点</h3>
  <p>2024 年第 17 题「共买金」可设人数与金价两个未知数，列方程组后用代入或加减求解；本节是「解出来」的第一步。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ---------- 01 亲手替换 ---------- */
  var chip = $("chipY");
  if (chip) {
    var t1 = $("yTerm1"), t2 = $("yTerm2"), steps = $("subSteps"), ro = $("subReadout");
    var picked = false, done = false, timers = [];

    function clearTimers() {
      timers.forEach(clearTimeout);
      timers = [];
    }
    function resetSub() {
      clearTimers();
      picked = false;
      done = false;
      chip.classList.remove("is-on", "is-used");
      t2.textContent = "y";
      t2.classList.remove("is-gone", "is-hot", "is-target");
      t1.classList.remove("is-hot");
      steps.innerHTML = "";
      ro.innerHTML = "先点式子卡，再点②里的 y<small>换掉的是同一个 y；①里的 y 不动。</small>";
    }
    chip.addEventListener("click", function () {
      if (done) return;
      picked = !picked;
      chip.classList.toggle("is-on", picked);
      t1.classList.toggle("is-hot", picked);
      t2.classList.toggle("is-target", picked);
      ro.innerHTML = picked ? "式子卡拿起来了：y = 10 − x<small>现在点②里的 y，把它换掉。</small>" : "先点式子卡，再点②里的 y<small>换掉的是同一个 y；①里的 y 不动。</small>";
    });
    t2.addEventListener("click", function () {
      if (!picked || done) return;
      done = true;
      picked = false;
      chip.classList.remove("is-on");
      chip.classList.add("is-used");
      t1.classList.remove("is-hot");
      t2.classList.remove("is-target");
      t2.textContent = "(10 − x)";
      t2.classList.add("is-hot");
      ro.innerHTML = "②里的 y 换成了 (10 − x)<small>换掉的是同一个量，②里已经没有 y 了。</small>";
      var lines = [
        "把②里的 y 换成 (10 − x)：<b>2x + (10 − x) = 16</b>",
        "去括号、合并同类项：2x + 10 − x = 16，即 <b>x + 10 = 16</b>",
        "解一元一次方程：<b>x = 6</b>",
        "回代到 y = 10 − x：<b>y = 10 − 6 = 4</b>",
        "所以方程组的解是 <b>x = 6，y = 4</b>"
      ];
      lines.forEach(function (txt, i) {
        timers.push(setTimeout(function () {
          var s = document.createElement("span");
          if (i === 0) s.className = "is-key";
          s.innerHTML = txt;
          steps.appendChild(s);
        }, 260 * i));
      });
    });
    $("subReset").addEventListener("click", resetSub);
    resetSub();
  }

  /* ---------- 02 选变形 ---------- */
  var cards = $("formCards");
  if (cards) {
    var data = [
      { eq: "3(3 + y) − 8y = 14", mid: "9 + 3y − 8y = 14 → −5y = 5 → y = −1", sol: "x = 2，y = −1", frac: false, note: "没有分数。①中 x 的系数是 1，变形最省事——课本选的就是这一张。" },
      { eq: "3x − 8(x − 3) = 14", mid: "3x − 8x + 24 = 14 → −5x = −10 → x = 2", sol: "x = 2，y = −1", frac: false, note: "也没有分数；但 −8(x − 3) 去括号时，−8 要乘括号里的两项。" },
      { eq: "(14 + 8y) ÷ 3 − y = 3", mid: "14 + 8y − 3y = 9 → 5y = −5 → y = −1", sol: "x = 2，y = −1", frac: true, note: "出现了分数：②中 x 的系数是 3，不是 1，解出来要通分。" },
      { eq: "x − (3x − 14) ÷ 8 = 3", mid: "8x − 3x + 14 = 24 → 5x = 10 → x = 2", sol: "x = 2，y = −1", frac: true, note: "出现了分数：②中 y 的系数是 −8，不是 1，要先乘 8 去分母。" }
    ];
    function pick(i) {
      var d = data[i];
      cards.querySelectorAll(".relcard").forEach(function (b, k) {
        b.classList.toggle("is-on", k === i);
      });
      $("formOut").innerHTML =
        "<span class=\"is-key\">代入后：<b>" + d.eq + "</b></span>" +
        "<span>往下解：<b>" + d.mid + "</b></span>" +
        "<span>所以 <b>" + d.sol + "</b></span>";
      $("formReadout").innerHTML = (d.frac ? "这张卡会造出分数" : "这张卡不出现分数") +
        "<small>" + d.note + "</small>";
    }
    cards.querySelectorAll(".relcard").forEach(function (b) {
      b.addEventListener("click", function () { pick(parseInt(b.getAttribute("data-i"), 10)); });
    });
    $("formReadout").innerHTML = "四张卡都能把方程组解出来<small>选一张，看代进去以后有没有分数。</small>";
  }
})();
"""
