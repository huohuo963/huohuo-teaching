# -*- coding: utf-8 -*-
"""7.3 定义、命题、定理"""

TITLE = "定义、命题、定理"
SUBTITLE = "命题要能判断真假，假命题举一个反例就够；真命题要当定理用，必须经过推理证明。"

GOAL = "本节追四件事：理解定义的作用；会判断语句是不是命题，并能改写成「如果…那么…」；会用反例说明假命题；分清基本事实、定理与证明，知道「看起来对」不算对。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>定义：给术语一个准确的边界</h2></div>
    <p class="sec-sub">定义少一个条件，术语就变味。点按钮看「删掉一个条件」后会发生什么。</p>
    <div class="card">
      <div class="definition">在同一平面内，<mark>不相交</mark>的<mark>两条直线</mark>叫平行线。</div>
      <div class="opt-row" id="defBtns">
        <button type="button" class="is-on" data-def="all">完整定义</button>
        <button type="button" data-def="no-plane">删掉「同一平面内」</button>
        <button type="button" data-def="no-line">把「直线」换成「线段」</button>
      </div>
      <div class="readout" id="defReadout">三个条件齐全：同一平面内 + 两条直线 + 不相交<small>平行线的定义</small></div>
      <p class="note"><b>定义的作用：</b>它规定了一个词「是什么意思」，所以可以正用，也可以反用。但定义里的每个条件都不能丢。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>命题：能判断真假的语句</h2></div>
    <p class="sec-sub">疑问句、祈使句、感叹句都不是命题。逐条判断，再看改写。</p>
    <div class="card">
      <p class="qline">1. 对顶角相等。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">是命题</button>
        <button type="button" data-ok="0">不是命题</button>
        <div class="pick__fb" data-fb="它对「对顶角」作出了判断，能判断真假，是命题。">它对「对顶角」作出了判断，能判断真假，是命题。</div>
      </div>
      <p class="qline mt">2. 画一条直线 AB。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">是命题</button>
        <button type="button" data-ok="1">不是命题</button>
        <div class="pick__fb" data-fb="这是要求做一件事的祈使句，没有判断真假。">这是要求做一件事的祈使句，没有判断真假。</div>
      </div>
      <p class="qline mt">3. 同位角相等吗？</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">是命题</button>
        <button type="button" data-ok="1">不是命题</button>
        <div class="pick__fb" data-fb="疑问句没有作出判断。">疑问句没有作出判断。</div>
      </div>
      <p class="qline mt">4. 如果两个角是对顶角，那么它们相等。</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">是命题</button>
        <button type="button" data-ok="0">不是命题</button>
        <div class="pick__fb" data-fb="标准形式「如果…那么…」，题设「两个角是对顶角」，结论「它们相等」。">标准形式「如果…那么…」，题设「两个角是对顶角」，结论「它们相等」。</div>
      </div>
      <p class="qline mt">5. 把「对顶角相等」改写成「如果…那么…」，正确的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">如果两个角是对顶角，那么这两个角相等</button>
        <button type="button" data-ok="0">如果两个角相等，那么这两个角是对顶角</button>
        <button type="button" data-ok="0">如果两个角不相等，那么它们不是对顶角</button>
        <div class="pick__fb" data-fb="题设是「对顶角」，结论是「相等」；第 2 个把方向反了。">题设是「对顶角」，结论是「相等」；第 2 个把方向反了。</div>
      </div>
      <p class="note"><b>改写口诀：</b>先找「判断的对象」，再找「判断的内容」。对象放「如果」，内容放「那么」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>假命题与反例：一个就够</h2></div>
    <p class="sec-sub">判断假命题，不需要长篇论证，只要举出一个符合条件的反例。</p>
    <div class="card">
      <p class="qline">1. 命题「相等的两个角是对顶角」是假命题，反例是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">角平分线分出的两个角相等，但它们不是对顶角</button>
        <button type="button" data-ok="0">两个角不相等，也不是对顶角</button>
        <button type="button" data-ok="0">对顶角相等</button>
        <div class="pick__fb" data-fb="反例要满足题设（两个角相等）、否定结论（不是对顶角）。">反例要满足题设（两个角相等）、否定结论（不是对顶角）。</div>
      </div>
      <p class="qline mt">2. 命题「同位角一定相等」是假命题，反例是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">两条不平行的直线被第三条直线所截，同位角不相等</button>
        <button type="button" data-ok="0">两条平行线被第三条直线所截，同位角相等</button>
        <button type="button" data-ok="0">两个对顶角相等</button>
        <div class="pick__fb" data-fb="反例要「同位角」但「不相等」，正好是不平行的那种图。">反例要「同位角」但「不相等」，正好是不平行的那种图。</div>
      </div>
      <p class="qline mt">3. 命题「若 a² = b²，则 a = b」是假命题，反例是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">a = 2，b = 2</button>
        <button type="button" data-ok="1">a = 2，b = −2</button>
        <button type="button" data-ok="0">a = 0，b = 0</button>
        <div class="pick__fb" data-fb="2² = (−2)²，但 2 ≠ −2，题设成立而结论不成立。">2² = (−2)²，但 2 ≠ −2，题设成立而结论不成立。</div>
      </div>
      <p class="note"><b>反例的三个要点：</b>符合题设、违反结论、具体可验证。只说「不对」不算反例。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>为什么要证明：看起来平行，不等于平行</h2></div>
    <p class="sec-sub">图上的两条线看起来平行。点「量两端距离」，看它们到底平不平行。</p>
    <div class="card">
      <div class="stage"><svg id="proofStage" viewBox="0 0 480 260" role="img" aria-label="看起来平行的两条线"></svg></div>
      <div class="blankwrap">
        <button class="btn" type="button" id="measureBtn">量两端距离</button>
      </div>
      <div class="readout" id="proofReadout">两条线看起来平行<small>但「看起来」不能作为依据</small></div>
      <table class="mirror">
        <tr><th>名称</th><th>要不要证明</th><th>例子</th></tr>
        <tr><td>基本事实（公理）</td><td>不证明，直接采用</td><td>两点确定一条直线；同位角相等，两直线平行</td></tr>
        <tr><td>定理</td><td><b>必须经过推理证实</b></td><td>对顶角相等；两直线平行，内错角相等</td></tr>
        <tr><td>证明</td><td>—</td><td>每一步都要有依据的推理过程</td></tr>
      </table>
      <p class="note"><b>结论：</b>判断一个命题是真命题，不能靠画图、量角、举例；要靠一步一步的推理。这就是本节标题里「定理」二字的分量。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">把命题改写成「已知…求证…」，是证明的第一步。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>命题 → 图：</b>题设决定「画什么」，结论决定「标什么」。</p>
          <p class="qline mt">命题「两条直线被第三条直线所截，如果内错角相等，那么这两条直线平行」，画图时应该（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">画出三条线，标出相等的两个内错角，<b>不</b>先画平行</button>
            <button type="button" data-ok="0">先把两条线画成平行，再标角</button>
            <button type="button" data-ok="0">只画两条平行线，不画截线</button>
            <div class="pick__fb" data-fb="题设是「内错角相等」，结论才是「平行」；先画平行等于把结论当条件。">题设是「内错角相等」，结论才是「平行」；先画平行等于把结论当条件。</div>
          </div>
          <p class="qline mt">2. 改写后，「已知」写什么？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">已知 a ∥ b</button>
            <button type="button" data-ok="1">已知 ∠1 与 ∠2 是内错角，且 ∠1 = ∠2</button>
            <button type="button" data-ok="0">已知 ∠1 + ∠2 = 180°</button>
            <div class="pick__fb" data-fb="「已知」放题设：内错角相等；「求证」放结论：a ∥ b。">「已知」放题设：内错角相等；「求证」放结论：a ∥ b。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>把「内错角相等 ⇒ 平行」证出来：</b>借对顶角换成同位角。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠3 是对顶角</div><div data-l="所以">∠1 = ∠3</div><div data-l="依据">对顶角相等</div></div>
            <div class="proof__row"><div data-l="因为">∠1 = ∠2（已知）</div><div data-l="所以">∠2 = ∠3</div><div data-l="依据">等量代换</div></div>
            <div class="proof__row"><div data-l="因为">∠2 与 ∠3 是同位角且相等</div><div data-l="所以">a ∥ b</div><div data-l="依据">同位角相等，两直线平行</div></div>
          </div>
          <p class="note"><b>这条推理链证明了一个「定理」。</b>定理不是天上掉下来的，它由基本事实一步步推出来。</p>
        </div>

        <div class="ladder__panel" data-lpanel="w">
          <p><b>统一格式：因为……所以……（依据）。</b>四层。</p>
          <div class="ladder" data-ladder>
            <div class="ladder__tabs">
              <button class="ladder__tab is-on" type="button" data-ltab="1">L1 填题设结论</button>
              <button class="ladder__tab" type="button" data-ltab="2">L2 补中间步</button>
              <button class="ladder__tab" type="button" data-ltab="3">L3 独立写</button>
              <button class="ladder__tab" type="button" data-ltab="4">L4 挑错</button>
            </div>

            <div class="ladder__panel is-on" data-lpanel="1">
              <p>命题：如果两个角是对顶角，那么它们相等。填题设与结论。</p>
              <p class="qline mt">
                题设：
                <select class="blank" data-ans="两个角是对顶角">
                  <option value="">题设</option>
                  <option value="两个角是对顶角">两个角是对顶角</option>
                  <option value="两个角相等">两个角相等</option>
                  <option value="两个角有公共顶点">两个角有公共顶点</option>
                </select>；<br>
                结论：
                <select class="blank" data-ans="两个角相等">
                  <option value="">结论</option>
                  <option value="两个角是对顶角">两个角是对顶角</option>
                  <option value="两个角相等">两个角相等</option>
                  <option value="两个角互补">两个角互补</option>
                </select>。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>证明「对顶角相等」：已知 ∠1 与 ∠2 是邻补角，∠3 与 ∠2 也是邻补角。求证 ∠1 = ∠3。补中间一步。</p>
              <p class="qline mt">∵ ∠1 + ∠2 = 180°（邻补角互补），<br>∠3 + ∠2 = 180°（邻补角互补），<br>（ ？ ）<br>∴ ∠1 = ∠3。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠1 = ∠3（同角的补角相等）</button>
                <button type="button" data-ok="0">∴ ∠1 = ∠3（对顶角相等）</button>
                <button type="button" data-ok="0">∴ ∠1 + ∠3 = 180°（等量代换）</button>
                <div class="pick__fb" data-fb="这里正是要证「对顶角相等」，不能把它当依据；要用「同角的补角相等」。">这里正是要证「对顶角相等」，不能把它当依据；要用「同角的补角相等」。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>把命题「两条直线被第三条直线所截，如果内错角相等，那么这两条直线平行」改写成「已知…求证…」，并写出证明。完成后对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="已知：……&#10;求证：……&#10;证明：∵ ……&#10;∴ ……（依据）"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="已知|求证|对顶角|等量代换|同位角" data-labels="已知（题设）|求证（结论）|对顶角相等（依据）|等量代换|同位角（关键一步）">自检：我缺了哪一步</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                已知：直线 a、b 被直线 c 所截，∠1 与 ∠2 是内错角，且 ∠1 = ∠2。<br>
                求证：a ∥ b。<br>
                证明：∵ ∠1 与 ∠3 是对顶角，∴ ∠1 = ∠3（对顶角相等）。<br>
                ∵ ∠1 = ∠2，∴ ∠2 = ∠3（等量代换）。<br>
                ∵ ∠2 与 ∠3 是同位角，且 ∠2 = ∠3，∴ a ∥ b（同位角相等，两直线平行）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">这个命题是正确的，所以它是定理，不用证明。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">混淆定理与基本事实：定理必须经过推理证实</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="只有基本事实才不证明直接采用；定理要证。">只有基本事实才不证明直接采用；定理要证。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">我画了三个图，这个命题都成立，所以它是真命题。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="1">举例不能代替证明：再多的例子也覆盖不了所有情况</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="举例只能说明「可能存在」，证明才能说明「一定成立」。">举例只能说明「可能存在」，证明才能说明「一定成立」。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">这个命题不对，我觉得它是错的。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">判断假命题要举反例，不能只说「我觉得」</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="反例要具体：满足题设、违反结论、可以验证。">反例要具体：满足题设、违反结论、可以验证。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">因为 ∠1 = ∠3（对顶角相等），所以 a ∥ b（内错角相等，两直线平行）。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="1">偷换条件：∠1 与 ∠3 是对顶角，不是内错角</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="判定要用内错角相等，而这里用的是对顶角；角的类型对不上。">判定要用内错角相等，而这里用的是对顶角；角的类型对不上。</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>命题是能判断真假的语句，由题设和结论组成</b>；<b>假命题举一个反例就够，真命题必须证明</b>；<b>基本事实不证，定理要证</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>把疑问句当命题；改写时题设结论颠倒；用举例代替证明；说「由图可知」。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 7 题（3 分）：题目问「下列结论不一定成立的是」，本质就是在四个判断里找那个<b>假命题</b>——A、B、C 都能由推理成立，D（OM = ½AB）举不出证明，所以选 D。<br>
        2025 第 5 题（3 分）：卡钳测内径，依据写成「两边及其夹角分别相等的两个三角形全等」，考的也是「哪条定理能作为依据」。
      </div>
      <p class="transfer"><b>命题落点：</b>本节很少单独出题，但「判断真假、找反例、写依据」是选择填空的通用能力。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列语句是命题的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 画一条直线 AB</button>
          <button type="button" data-ok="0">B. 同位角相等吗</button>
          <button type="button" data-ok="1">C. 对顶角相等</button>
          <button type="button" data-ok="0">D. 请把书合上</button>
        </div>
        <div class="q__fb"><b>解析：</b>命题必须对事情作出判断；A、D 是祈使句，B 是疑问句。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 命题「如果两个角是对顶角，那么它们相等」的题设是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 两个角是对顶角</button>
          <button type="button" data-ok="0">B. 两个角相等</button>
          <button type="button" data-ok="0">C. 两个角有公共顶点</button>
          <button type="button" data-ok="0">D. 两个角互补</button>
        </div>
        <div class="q__fb"><b>解析：</b>「如果」后面是题设，「那么」后面是结论。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列命题是假命题的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 对顶角相等</button>
          <button type="button" data-ok="1">B. 相等的两个角是对顶角</button>
          <button type="button" data-ok="0">C. 两直线平行，内错角相等</button>
          <button type="button" data-ok="0">D. 同角的补角相等</button>
        </div>
        <div class="q__fb"><b>解析：</b>B 的反例：角平分线分出的两个角相等，却不是对顶角。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 要说明命题「若 a² = b²，则 a = b」是假命题，可以举的反例是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. a = 2，b = 2</button>
          <button type="button" data-ok="0">B. a = 0，b = 0</button>
          <button type="button" data-ok="1">C. a = 2，b = −2</button>
          <button type="button" data-ok="0">D. a = 3，b = 3</button>
        </div>
        <div class="q__fb"><b>解析：</b>2² = (−2)² 成立，但 2 ≠ −2，结论不成立。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 真命题都是定理</button>
          <button type="button" data-ok="1">B. 定理是经过推理证实的真命题</button>
          <button type="button" data-ok="0">C. 基本事实也需要证明</button>
          <button type="button" data-ok="0">D. 举三个例子成立，命题就是真命题</button>
        </div>
        <div class="q__fb"><b>解析：</b>真命题不一定是定理（可能还没证）；基本事实不证；举例不能代替证明。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.3</h2>
  <p>2024 人教版七下第 7 章 7.3（p29），教材约 2 课时。核对日期 2026-11-30。本节不讲新图形，讲「数学怎么说话」。</p>

  <h3>本节目标</h3>
  <p>理解定义；会判断命题、改写命题；会用反例；分清基本事实、定理、证明。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「前面我们一直在证。今天退一步问：我们证的那个东西，到底是什么？它是一个命题。命题要能判断真假；真的，要证；假的，举一个反例就够。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「『画一条直线』是命题吗？」期望：不是，没有判断。</li>
    <li>「『对顶角相等』怎么改写成如果…那么…？」期望：如果两个角是对顶角，那么它们相等。</li>
    <li>「怎么说明一个命题是假的？」期望：举一个反例。</li>
    <li>「基本事实和定理有什么不同？」期望：一个不证，一个要证。</li>
    <li>「画图量出来相等，能当证明吗？」期望：不能。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s02" data-note="标准例：五个语句逐条判断，再改写。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s05" data-note="易错例：L4 四份错证，重点讲「举例代替证明」。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s04" data-note="挑战例：量两端距离，看「看起来平行」靠不住。">挑战例</button>
  </div>
  <p id="presetNote">标准例：命题判断；易错例：四类错证；挑战例：视觉不可靠。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这句话是对的，所以是命题。」→ 命题只说「能判断真假」，不问对错。</li>
    <li>「我画了三个都对。」→ 举一个反例就能推翻，说明举例不等于证明。</li>
    <li>「书上写的，肯定对。」→ 回到「定理要证、公理不证」。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三栏：定义 / 命题（题设·结论）/ 定理（基本事实·定理·证明）。题单 6 题：命题判断、改写、反例、真假、依据、L4。</p>

  <h3>课后 1 题</h3>
  <p>把「同角的补角相等」改写成「如果…那么…」，并说出题设与结论。如果两个角是同一个角的补角，那么这两个角相等。</p>

  <h3>长春落点</h3>
  <p>2024 第 7 题问「不一定成立的是」，本质是找假命题；2025 第 5 题考「依据是哪条定理」。本节是选择填空的通用底层能力。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  /* 01 定义 */
  var defBox = $("defReadout");
  if (defBox) {
    var map = {
      all: "三个条件齐全：同一平面内 + 两条直线 + 不相交<small>平行线的定义</small>",
      "no-plane": "删掉「同一平面内」：空间里两条直线可能既不相交也不平行<small>条件不全，定义失效</small>",
      "no-line": "换成「线段」：两条线段不相交，所在直线仍可能相交<small>条件不全，定义失效</small>"
    };
    document.querySelectorAll("#defBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-def");
        document.querySelectorAll("#defBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        defBox.classList.toggle("is-bad", k !== "all");
        defBox.innerHTML = map[k];
      });
    });
  }

  /* 04 视觉不可靠 */
  var ps = $("proofStage");
  if (ps) {
    var g = C6.svg("g", {}, ps);
    var aY = 90;
    C6.svg("line", { x1: 40, y1: aY, x2: 440, y2: aY, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    C6.svg("line", { x1: 40, y1: 148, x2: 440, y2: 96, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var m1 = C6.svg("line", { x1: 80, y1: 90, x2: 80, y2: 143, stroke: "#a33b24", "stroke-width": 1.6, "stroke-dasharray": "4 4", opacity: "0" }, g);
    var m2 = C6.svg("line", { x1: 400, y1: 90, x2: 400, y2: 101, stroke: "#a33b24", "stroke-width": 1.6, "stroke-dasharray": "4 4", opacity: "0" }, g);
    var t1 = C6.svg("text", { x: 88, y: 122, "font-size": 13, fill: "#a33b24", opacity: "0" }, g);
    var t2 = C6.svg("text", { x: 408, y: 84, "font-size": 13, fill: "#a33b24", opacity: "0" }, g);
    t1.textContent = "约 53";
    t2.textContent = "约 11";
    var cap = C6.svg("text", { x: 240, y: 210, "font-size": 13, fill: "#96886f", "text-anchor": "middle" }, g);
    cap.textContent = "两条线：一条水平，一条几乎水平";

    $("measureBtn").addEventListener("click", function () {
      var on = m1.getAttribute("opacity") !== "1";
      [m1, m2, t1, t2].forEach(function (el) { el.setAttribute("opacity", on ? "1" : "0"); });
      var box = $("proofReadout");
      box.classList.toggle("is-bad", on);
      box.innerHTML = on
        ? "左端相距约 53，右端相距约 11，两条线其实在靠近<small>它们不平行——肉眼看不出来</small>"
        : "两条线看起来平行<small>但「看起来」不能作为依据</small>";
    });
  }
})();
"""
