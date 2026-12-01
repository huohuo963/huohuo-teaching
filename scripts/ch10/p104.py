# -*- coding: utf-8 -*-
"""*10.4 三元一次方程组的解法（1 屏：消两次，三元→二元→一元）"""

TITLE = "三元一次方程组的解法"
SUBTITLE = "还是消元，只是要做两次：三元 → 二元 → 一元。"

GOAL = "本节只做一件事：在一个三元一次方程组里，先用 x = 4y 把 x 换掉，三元变二元；再把 z 的系数配成一样相减，二元变一元。看右上角「还剩几个未知数」从 3 变 2 再变 1。对应课本 p114 例 1 的消元顺序。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>消两次，三元变一元</h2></div>
    <p class="sec-sub">按顺序点两个动作：先用③换掉 x，再把 z 消掉。</p>
    <div class="card">
      <div class="eqbox">
        <div class="eqrow"><span class="eqno">①</span><span><span class="term" id="sx1">x</span> + y + z = 12</span></div>
        <div class="eqrow"><span class="eqno">②</span><span><span class="term" id="sx2">x</span> + 2y + 5z = 22</span></div>
        <div class="eqrow"><span class="eqno">③</span><span>x = 4y</span></div>
      </div>
      <div class="chiprow">
        <button class="chip" type="button" id="s3step1">第一步：用③换掉 x</button>
        <button class="chip" type="button" id="s3step2">第二步：④×5 与⑤相减</button>
        <button class="btn" type="button" id="s3reset">重来</button>
      </div>
      <div class="steps10" id="s3steps"></div>
      <div class="readout" id="s3readout">还剩 3 个未知数<small>三元一次方程组：三个未知数、三个方程。消元的顺序可以自己选。</small></div>
      <p class="note"><b>课本 p114 例 1：</b>先由②×3 + ③消去 y，得到只含 x、z 的方程，再与①组成二元一次方程组。核心不是「先消谁」，而是<b>每消一次少一个未知数</b>。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>想一次消掉两个</h3><p>一次加减只能消一个未知数；三元要消两次，才能变一元。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>消元后忘了回代</h3><p>先求出最后一个未知数，再按相反顺序回代求另外两个。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>三个方程只用两个</h3><p>三元一次方程组要用三个独立方程；只用两个，解不出唯一一组。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>回代时代错方程</h3><p>回代要代回原方程或变形后的简单方程，并检查三个方程是否都成立。</p></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>三元一次方程组 = 做两次消元</b>；<b>每消一次，未知数少一个，最后回到一元一次方程</b>。
      <p class="transfer"><b>最容易丢分：</b>想一步消两个；消完不回代；只用了两个方程；回代时代错。</p>
      <div class="exam">
        <b>长春真题回看：</b>近五年长春没有单独考三元一次方程组；但它是选学内容，作用是「把消元再练一遍」，并为以后用待定系数法求二次函数解析式（三个参数）打底。<br>
        <b>教材复习题原型：</b>解三元一次方程组；先消某个未知数再解；回代检验。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">04</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列方程组中，是三元一次方程组的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. x + y + z = 6，x − y = 1，y + z = 4</button>
          <button type="button" data-ok="0">B. x + y = 6，x − y = 1</button>
          <button type="button" data-ok="0">C. x² + y + z = 6，x − y = 1，y + z = 4</button>
          <button type="button" data-ok="0">D. xy + z = 6，x − y = 1，y + z = 4</button>
        </div>
        <div class="q__fb"><b>解析：</b>三元一次方程组要含三个未知数、每个方程中含未知数的项的次数都是 1，并且一共三个方程。B 只有两个未知数，C 有二次项，D 的 xy 是二次项。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 解三元一次方程组的基本思路是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 三元 → 一元，一次消两个</button>
          <button type="button" data-ok="1">B. 三元 → 二元 → 一元，逐次消元</button>
          <button type="button" data-ok="0">C. 直接代入求三个未知数</button>
          <button type="button" data-ok="0">D. 用三个方程分别求一个未知数</button>
        </div>
        <div class="q__fb"><b>解析：</b>一次加减只能消一个未知数，所以要先三元变二元，再二元变一元。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 把 x = 4y 代入 x + y + z = 12，得到的方程是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 4y + z = 12</button>
          <button type="button" data-ok="1">B. 5y + z = 12</button>
          <button type="button" data-ok="0">C. 4y + y + z = 12y</button>
          <button type="button" data-ok="0">D. 6y + z = 12</button>
        </div>
        <div class="q__fb"><b>解析：</b>x 换成 4y：4y + y + z = 12，合并得 5y + z = 12。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 方程组 x + y + z = 12，x + 2y + 5z = 22，x = 4y 的解是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. x = 4，y = 1，z = 7</button>
          <button type="button" data-ok="1">B. x = 8，y = 2，z = 2</button>
          <button type="button" data-ok="0">C. x = 2，y = 8，z = 2</button>
          <button type="button" data-ok="0">D. x = 6，y = 2，z = 4</button>
        </div>
        <div class="q__fb"><b>解析：</b>代入得 5y + z = 12，6y + 5z = 22；④×5 与⑤相减得 19y = 38，y = 2，z = 2，x = 8。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 解三元一次方程组，一般至少要消元（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1 次</button>
          <button type="button" data-ok="1">B. 2 次</button>
          <button type="button" data-ok="0">C. 3 次</button>
          <button type="button" data-ok="0">D. 4 次</button>
        </div>
        <div class="q__fb"><b>解析：</b>三个未知数要消到只剩一个，需要消 2 次：三元 → 二元 → 一元。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · *10.4 三元一次方程组的解法（选学）</h2>
  <p>2024 人教版七下第十章 *10.4（p114–118），教材 2 课时，选学内容。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>知道三元一次方程组也是用消元；会说清「三元 → 二元 → 一元」；会做两次消元并回代；知道要三个独立方程。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「二元方程组消一次就够了。三元呢？消一次还剩两个，再消一次才剩一个。所以三元一次方程组，就是把我们刚学的代入、加减，做两遍。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「三元一次方程组要几个方程？」期望：三个独立的方程。</li>
    <li>「一次加减能消几个未知数？」期望：一个。</li>
    <li>「先消哪个都行吗？」期望：行，看哪个系数好配。</li>
    <li>「消完为什么还要回代？」期望：先求出一个，再按顺序求另外两个。</li>
    <li>「三元一次方程组和二元有什么共同点？」期望：都是消元，都是一次方程。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="sub" data-target="s01" data-note="标准例：先换 x，再消 z。">两步消元</button>
    <button class="tool-btn" type="button" data-preset="order" data-target="s01" data-note="顺序例：也可以先消 y，再看还剩几个。">换顺序</button>
    <button class="tool-btn" type="button" data-preset="check" data-target="s01" data-note="回代例：把 (8,2,2) 代回三个方程。">回代检验</button>
  </div>
  <p id="presetNote">两步消元：3→2→1；换顺序：先消谁都行；回代检验：三个方程都要成立。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「能不能一次消两个？」→ 不能，一次加减只处理一列。</li>
    <li>「用哪两个方程消 y？」→ 选含 y 且系数好配的两个，剩下的方程留着最后用。</li>
    <li>「求出 y 就完了？」→ 还要回代求 z、x，并代回三个方程检验。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：三个方程 → 消一次得二元 → 再消一次得一元 → 回代。题单 5 题：概念、步骤、代入结果、解方程组、消元次数。</p>

  <h3>课后 1 题</h3>
  <p>解 x + y + z = 6，x − y = 1，y + z = 4。由②得 x = y + 1，代入①：2y + z = 5；与③联立得 y = 1，z = 3，x = 2。</p>

  <h3>长春落点</h3>
  <p>近五年长春未单独考三元一次方程组；它是选学，作用是巩固消元，并为以后三个参数的待定系数法打底。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;

  var s1 = $("s3step1");
  if (s1) {
    var step1 = false, step2 = false;
    var sx1 = $("sx1"), sx2 = $("sx2"), steps = $("s3steps"), ro = $("s3readout");

    function reset3() {
      step1 = false;
      step2 = false;
      s1.classList.remove("is-used", "is-on");
      $("s3step2").classList.remove("is-used", "is-on");
      sx1.classList.remove("is-gone");
      sx2.classList.remove("is-gone");
      steps.innerHTML = "";
      ro.innerHTML = "还剩 3 个未知数<small>三元一次方程组：三个未知数、三个方程。消元的顺序可以自己选。</small>";
    }
    s1.addEventListener("click", function () {
      if (step1) return;
      step1 = true;
      s1.classList.add("is-used");
      sx1.classList.add("is-gone");
      sx2.classList.add("is-gone");
      steps.innerHTML =
        "<span class=\"is-key\">③ 已经告诉你 x = 4y，直接换掉①、②里的 x：</span>" +
        "<span>①：4y + y + z = 12，即 <b>5y + z = 12</b>　④</span>" +
        "<span>②：4y + 2y + 5z = 22，即 <b>6y + 5z = 22</b>　⑤</span>";
      ro.innerHTML = "还剩 2 个未知数（y、z）<small>三元已经变成二元；下一步用加减把 z 消掉。</small>";
    });
    $("s3step2").addEventListener("click", function () {
      if (!step1) {
        ro.innerHTML = "先做第一步<small>先用③把 x 换掉，才有只含 y、z 的两个方程。</small>";
        return;
      }
      if (step2) return;
      step2 = true;
      $("s3step2").classList.add("is-used");
      steps.innerHTML +=
        "<span>④×5：25y + 5z = 60　⑥</span>" +
        "<span>⑥ − ⑤：19y = 38，得 <b>y = 2</b></span>" +
        "<span>回代④：5×2 + z = 12，得 <b>z = 2</b></span>" +
        "<span>回代③：<b>x = 4×2 = 8</b></span>" +
        "<span class=\"is-key\">所以 <b>x = 8，y = 2，z = 2</b>；代回三个原方程都成立。</span>";
      ro.innerHTML = "还剩 1 个未知数，已经解完<small>每消一次少一个未知数：3 → 2 → 1；最后按顺序回代。</small>";
    });
    $("s3reset").addEventListener("click", reset3);
  }
})();
"""
