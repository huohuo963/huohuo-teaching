# -*- coding: utf-8 -*-
"""8-rd 阅读与思考：为什么 √2 不是有理数（1 屏）"""

TITLE = "阅读与思考：为什么 √2 不是有理数"
SUBTITLE = "反证法：先假设它能写成分数，再推出矛盾。"

GOAL = "本节只有一屏：把五句话排成一条完整的证明，看看「p、q 互质」这条假设最后是怎么被用上的。对应课本 p58 的阅读与思考。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>把五句话排成一条证明</h2></div>
    <p class="sec-sub">按证明的先后顺序依次点。点错会说清「这一步还缺什么」。</p>
    <div class="card">
      <div class="seqq" id="proofSeq">
        <button type="button" data-step="3">所以 p² 是偶数；只有偶数的平方才是偶数，所以 p 是偶数。</button>
        <button type="button" data-step="1">假设 √2 是有理数，那么可以写成 √2 = p/q，其中 p、q 是互质的正整数。</button>
        <button type="button" data-step="5">p、q 都是偶数，与「p、q 互质」矛盾，所以假设不成立，√2 不是有理数。</button>
        <button type="button" data-step="2">两边平方：2 = p²/q²，即 p² = 2q²。</button>
        <button type="button" data-step="4">设 p = 2r，代入得 4r² = 2q²，即 q² = 2r²，所以 q 也是偶数。</button>
      </div>
      <div class="readout" id="seqReadout">从第一步开始点。</div>
      <div class="ref is-open" id="fullProof" style="display:none">
        <b>完整证明：</b><br>
        假设 √2 是有理数，那么可以写成 √2 = p/q，其中 p、q 是互质的正整数。<br>
        两边平方：2 = p²/q²，即 p² = 2q²。<br>
        所以 p² 是偶数；只有偶数的平方才是偶数，所以 p 是偶数。<br>
        设 p = 2r，代入得 4r² = 2q²，即 q² = 2r²，所以 q 也是偶数。<br>
        p、q 都是偶数，与「p、q 互质」矛盾，所以假设不成立，√2 不是有理数。
      </div>
      <p class="note"><b>课本 p58 的写法：</b>先假设「√2 是有理数」，再一步步推出矛盾，最后否定假设——这种证明方法叫反证法。<br><b>关键：</b>「p、q 互质」这条一开始看似多余的条件，最后用上了；没有它，推不出矛盾。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">02</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 反证法证明「√2 不是有理数」，第一步是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 直接计算 √2 的近似值</button>
          <button type="button" data-ok="1">B. 假设 √2 是有理数</button>
          <button type="button" data-ok="0">C. 先证明 π 不是有理数</button>
          <button type="button" data-ok="0">D. 在数轴上画出 √2</button>
        </div>
        <div class="q__fb"><b>解析：</b>反证法先假设结论的反面成立，再推出矛盾。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 由 p² = 2q² 得出「p 是偶数」，依据是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. p² 是偶数，而只有偶数的平方才是偶数</button>
          <button type="button" data-ok="0">B. p 比 q 大</button>
          <button type="button" data-ok="0">C. p、q 互质</button>
          <button type="button" data-ok="0">D. 2 是质数</button>
        </div>
        <div class="q__fb"><b>解析：</b>p² = 2q² 说明 p² 含有因数 2，是偶数；只有偶数的平方才是偶数，所以 p 是偶数。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 证明中「设 p = 2r」的直接理由是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. p 是质数</button>
          <button type="button" data-ok="1">B. p 是偶数</button>
          <button type="button" data-ok="0">C. q 是偶数</button>
          <button type="button" data-ok="0">D. r 是正整数</button>
        </div>
        <div class="q__fb"><b>解析：</b>已经推出 p 是偶数，偶数都可以写成 2r（r 为正整数）。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 最后的矛盾出在（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. p 太大</button>
          <button type="button" data-ok="0">B. q 太小</button>
          <button type="button" data-ok="1">C. p、q 都是偶数，与「p、q 互质」矛盾</button>
          <button type="button" data-ok="0">D. 2 不是完全平方数</button>
        </div>
        <div class="q__fb"><b>解析：</b>互质的两个正整数不能都是偶数，这就是矛盾。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 这个证明说明了（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. √2 只能取近似值</button>
          <button type="button" data-ok="1">B. √2 不能写成两个整数之比，所以不是有理数</button>
          <button type="button" data-ok="0">C. √2 不存在</button>
          <button type="button" data-ok="0">D. √2 在数轴上找不到位置</button>
        </div>
        <div class="q__fb"><b>解析：</b>不能写成分数就是不是有理数；但 √2 确实存在，也确实在数轴上有一个位置。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 8-rd 阅读与思考</h2>
  <p>2024 人教版七下第八章 p58「阅读与思考 为什么 √2 不是有理数」。核对日期 2026-11-30。教材把它放在 8.2 之后、8.3 之前，用 1 课时或课后阅读处理。</p>

  <h3>本节目标</h3>
  <p>知道反证法的三步：假设反面 → 推出矛盾 → 否定假设；能说清「p、q 互质」这条条件最后用在哪里。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「√2 到底是不是分数？我们不去量它，而是先假设它是分数，看看会不会出问题。这就是反证法。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「为什么要设 p、q 互质？」期望：不互质可以约分，约到互质为止；互质是最后矛盾的来源。</li>
    <li>「p² = 2q² 为什么说明 p 是偶数？」期望：p² 有因数 2，只有偶数的平方才是偶数。</li>
    <li>「q 为什么也是偶数？」期望：把 p = 2r 代回去，同理。</li>
    <li>「矛盾在哪一句？」期望：p、q 都是偶数，与互质矛盾。</li>
    <li>「矛盾说明什么？」期望：假设不成立，√2 不是有理数。</li>
  </ol>

  <h3>1 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="proof" data-target="s01" data-note="排序：从第 1 步开始，依次点五句话。">证明排序</button>
  </div>
  <p id="presetNote">排序：从第 1 步开始依次点。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「算出来 1.414… 不循环，所以不是有理数。」→ 计算器只能看有限位，不能当证明；这正是要学反证法的原因。</li>
    <li>「p、q 互质这句话没用。」→ 让他试着去掉，看最后还能不能矛盾。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书只写五步，最后一步用红笔圈出「互质」。题单 4 题：排顺序、补依据、找矛盾、判断「√2 不存在」这类说法。</p>

  <h3>长春落点</h3>
  <p>不直接命题；2024 年起中考出现「代数推理」新题型，部分一轮复习资料直接引用本页作为材料，知道证明骨架即可。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, next = 1;
  var seq = $("proofSeq");
  if (seq) {
    seq.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-step]");
      if (!b || b.classList.contains("is-done")) return;
      var s = Number(b.getAttribute("data-step"));
      var box = $("seqReadout");
      if (s === next) {
        b.classList.add("is-done");
        b.classList.remove("is-bad");
        next += 1;
        if (next === 6) {
          box.classList.remove("is-bad");
          box.innerHTML = "排好了。最后一步的矛盾来自「p、q 互质」——这条条件一开始就埋下了。";
          $("fullProof").style.display = "block";
        } else {
          box.classList.remove("is-bad");
          box.innerHTML = "对，第 " + (next - 1) + " 步。接着找下一步。";
        }
      } else {
        b.classList.add("is-bad");
        box.classList.add("is-bad");
        if (s === 1) {
          box.innerHTML = "第 1 步必须是「假设」——反证法先假设结论的反面。";
        } else if (s < next) {
          box.innerHTML = "这一步已经用过了。";
        } else {
          box.innerHTML = "还没到这一步：上一步的结论还没出来，它用不上。";
        }
      }
    });
  }
})();
"""
