# -*- coding: utf-8 -*-
"""7.1.3 两条直线被第三条直线所截"""

TITLE = "两条直线被第三条直线所截"
SUBTITLE = "同位角、内错角、同旁内角只看「位置」，不看大小；名字叫得对，不代表两个角相等。"

GOAL = "本节追四件事：认清三线八角；能先找截线再判角的类型；能在截线转动、被截直线倾斜时说出关系变没变；能挑出「是内错角所以相等」这类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>三线八角：转动截线，看八个数</h2></div>
    <p class="sec-sub">两条被截直线 a、b，一条截线 c。拖动截线转动，八个角跟着变；再拖「b 倾斜」破坏平行。</p>
    <div class="card">
      <div class="stage"><svg id="triStage" viewBox="0 0 480 360" role="img" aria-label="三线八角"></svg></div>
      <div class="slider-row">
        <label for="cutSlider">截线 c 的倾斜</label>
        <input id="cutSlider" type="range" min="40" max="140" step="1" value="60">
        <span class="slider-val" id="cutVal">60°</span>
      </div>
      <div class="slider-row">
        <label for="tiltSlider">b 倾斜（破坏）</label>
        <input id="tiltSlider" type="range" min="0" max="12" step="1" value="0">
        <span class="slider-val" id="tiltVal">0°</span>
      </div>
      <div class="opt-row" id="pairBtns">
        <button type="button" class="is-on" data-pair="same">同位角 ∠1 与 ∠5</button>
        <button type="button" data-pair="alt">内错角 ∠4 与 ∠6</button>
        <button type="button" data-pair="co">同旁内角 ∠3 与 ∠6</button>
      </div>
      <div class="readout" id="triReadout">∠1 = 60°，∠5 = 60°，相等<small>同位角：截线同侧、被截直线同旁</small></div>
      <div class="tri-legend">
        <span><i style="background:#cd6a2e"></i>同位角：F 形</span>
        <span><i style="background:#4f6b3a"></i>内错角：Z 形</span>
        <span><i style="background:#a33b24"></i>同旁内角：U 形</span>
      </div>
      <p class="note"><b>把「b 倾斜」拖到 10°：</b>∠1 还是 60°，∠5 变成 50°，同位角不再相等。角的<b>类型</b>没变，<b>大小关系</b>变了——因为 b 不平行了。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>三句话记住三类角</h2></div>
    <p class="sec-sub">判别口诀只有一条：先找截线，再看两个角在截线的哪一侧、在被截直线的哪一边。</p>
    <div class="card">
      <table class="mirror mirror--strong">
        <tr><th>名称</th><th>在截线的</th><th>在被截直线的</th><th>形状</th><th>对数</th></tr>
        <tr><td>同位角</td><td>同侧</td><td>同旁</td><td>F</td><td>4 对</td></tr>
        <tr><td>内错角</td><td>两侧</td><td>之间</td><td>Z</td><td>2 对</td></tr>
        <tr><td>同旁内角</td><td>同侧</td><td>之间</td><td>U</td><td>2 对</td></tr>
      </table>
      <p class="qline mt">1. 两个角在截线的同侧、在被截直线的同旁，它们是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">同位角</button>
        <button type="button" data-ok="0">内错角</button>
        <button type="button" data-ok="0">同旁内角</button>
        <div class="pick__fb" data-fb="同侧 + 同旁 = 同位角，像字母 F 的两个拐角。">同侧 + 同旁 = 同位角，像字母 F 的两个拐角。</div>
      </div>
      <p class="qline mt">2. 两个角在截线的两侧、在被截直线之间，它们是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">同位角</button>
        <button type="button" data-ok="1">内错角</button>
        <button type="button" data-ok="0">同旁内角</button>
        <div class="pick__fb" data-fb="两侧 + 之间 = 内错角，像字母 Z 的两个拐角。">两侧 + 之间 = 内错角，像字母 Z 的两个拐角。</div>
      </div>
      <p class="qline mt">3. 两个角在截线的同侧、在被截直线之间，它们是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">同位角</button>
        <button type="button" data-ok="0">内错角</button>
        <button type="button" data-ok="1">同旁内角</button>
        <div class="pick__fb" data-fb="同侧 + 之间 = 同旁内角，像字母 U 的两个拐角。">同侧 + 之间 = 同旁内角，像字母 U 的两个拐角。</div>
      </div>
      <p class="note"><b>「内错」的「内」是「两直线之间」，「错」是「交错、两侧」。</b>少一个条件就会判错，所以每次都要把两个条件都说出来。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>图形语言：文字和图的互相翻译</h2></div>
    <p class="sec-sub">说「∠1 与 ∠5 是同位角」，必须同时说清「哪两条直线被哪条直线所截」。</p>
    <div class="card">
      <p class="qline">1. 已知「∠1 与 ∠5 是同位角」，图上必须出现的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">两条被截直线、一条截线，以及这两个角的位置</button>
        <button type="button" data-ok="0">两个角画得一样大</button>
        <button type="button" data-ok="0">两个角上各画一段等角弧线</button>
        <div class="pick__fb" data-fb="同位角是位置关系，要把三线画全；等角弧线表示相等，不表示同位。">同位角是位置关系，要把三线画全；等角弧线表示相等，不表示同位。</div>
      </div>
      <p class="qline mt">2. 图上 ∠3 与 ∠6 都在两条被截直线之间，在截线的同一旁。用文字复述，最准确的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">∠3 与 ∠6 是内错角</button>
        <button type="button" data-ok="1">∠3 与 ∠6 是同旁内角</button>
        <button type="button" data-ok="0">∠3 与 ∠6 相等</button>
        <div class="pick__fb" data-fb="之间 + 同旁 = 同旁内角；图中没有平行条件，不能说相等。">之间 + 同旁 = 同旁内角；图中没有平行条件，不能说相等。</div>
      </div>
      <p class="note"><b>完整说法：</b>「∠1 与 ∠5 是直线 a、b 被直线 c 所截形成的同位角」。少了后半句，别人不知道你说的是哪两条线。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">这一节的三件事，练的是「把位置关系说清楚」。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>三类角用三种颜色。</b>同位角橙色、内错角绿色、同旁内角红色。判之前先用手遮住一个角，看另一个角落在哪。</p>
          <p class="qline mt">要判断 ∠2 与 ∠8 是不是同位角，第一步应该（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">找出两个角的公共边所在直线，确认它就是截线</button>
            <button type="button" data-ok="0">先量出两个角的度数</button>
            <button type="button" data-ok="0">看两个角是否相等</button>
            <div class="pick__fb" data-fb="类型由位置决定；先定截线，再看同侧/两侧、同旁/之间。度数与此无关。">类型由位置决定；先定截线，再看同侧/两侧、同旁/之间。度数与此无关。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>∠1 与 ∠5 是同位角，∠3 与 ∠5 是内错角，那 ∠1 与 ∠3 是什么关系？</b></p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠3 有公共顶点 A</div><div data-l="所以">它们在同一个交点处</div><div data-l="依据">图形位置</div></div>
            <div class="proof__row"><div data-l="因为">∠1 的两边与 ∠3 的两边分别互为反向延长线</div><div data-l="所以">∠1 与 ∠3 是对顶角</div><div data-l="依据">对顶角的定义</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠3 是对顶角</div><div data-l="所以">∠1 = ∠3</div><div data-l="依据">对顶角相等</div></div>
          </div>
          <p class="note"><b>同一张图，不同的问题要用不同的关系。</b>同位角、内错角解决「两条直线」的事；对顶角、邻补角解决「一个交点」的事。别把两套工具混着用。</p>
        </div>

        <div class="ladder__panel" data-lpanel="w">
          <p><b>统一格式：因为……所以……（依据）。</b>四层。</p>
          <div class="ladder" data-ladder>
            <div class="ladder__tabs">
              <button class="ladder__tab is-on" type="button" data-ltab="1">L1 填类型</button>
              <button class="ladder__tab" type="button" data-ltab="2">L2 补中间步</button>
              <button class="ladder__tab" type="button" data-ltab="3">L3 独立写</button>
              <button class="ladder__tab" type="button" data-ltab="4">L4 挑错</button>
            </div>

            <div class="ladder__panel is-on" data-lpanel="1">
              <p>直线 a、b 被直线 c 所截，∠1 与 ∠5 在 c 的同侧、a 与 b 的同旁；∠3 与 ∠5 在 c 的两侧、a 与 b 之间；∠4 与 ∠5 在 c 的同侧、a 与 b 之间。填类型。</p>
              <p class="qline mt">
                ∠1 与 ∠5 是
                <select class="blank" data-ans="同位角">
                  <option value="">类型</option>
                  <option value="同位角">同位角</option>
                  <option value="内错角">内错角</option>
                  <option value="同旁内角">同旁内角</option>
                </select>；<br>
                ∠3 与 ∠5 是
                <select class="blank" data-ans="内错角">
                  <option value="">类型</option>
                  <option value="同位角">同位角</option>
                  <option value="内错角">内错角</option>
                  <option value="同旁内角">同旁内角</option>
                </select>；<br>
                ∠4 与 ∠5 是
                <select class="blank" data-ans="同旁内角">
                  <option value="">类型</option>
                  <option value="同位角">同位角</option>
                  <option value="内错角">内错角</option>
                  <option value="同旁内角">同旁内角</option>
                </select>。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠1 与 ∠5 是同位角，∠5 与 ∠3 是对顶角。求证 ∠1 与 ∠3 相等。补中间一步。</p>
              <p class="qline mt">∵ ∠1 与 ∠5 是同位角，且 a ∥ b，∴ ∠1 = ∠5（两直线平行，同位角相等）。<br>∵ ∠5 与 ∠3 是对顶角，∴ ∠5 = ∠3（对顶角相等）。<br>（ ？ ）<br>∴ ∠1 = ∠3。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠1 = ∠3（等量代换）</button>
                <button type="button" data-ok="0">∴ ∠1 = ∠3（同位角相等）</button>
                <button type="button" data-ok="0">∴ ∠1 + ∠3 = 180°（同旁内角互补）</button>
                <div class="pick__fb" data-fb="两个角都等于 ∠5，用等量代换把它们接起来。">两个角都等于 ∠5，用等量代换把它们接起来。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>用一段话说明：图中的 ∠2 与 ∠8 是同位角，是直线 a、b 被直线 c 所截形成的。请独立写，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∠2 与 ∠8 是……，是直线……被直线……所截形成的。"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="同位角|被|所截|同侧|同旁" data-labels="名称：同位角|「被……所截」|指明截线|截线同侧|被截直线同旁">自检：我缺了哪一项</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∠2 与 ∠8 是同位角，它们是直线 a、b 被直线 c 所截形成的：两个角都在截线 c 的同侧，并且都在被截直线 a、b 的同旁。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">因为 ∠1 与 ∠2 是内错角，所以 ∠1 = ∠2。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">类型 ≠ 大小：内错角只有在两直线平行时才相等</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="「内错角」只说明位置；相等需要「两直线平行」这个前提（下一节才学）。">「内错角」只说明位置；相等需要「两直线平行」这个前提（下一节才学）。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">∠1 与 ∠2 是同位角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">类型说错</button>
                <button type="button" data-ok="1">不完整：没有说明是哪两条直线被哪条直线所截</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="同一对角的类型会随「截线选谁」而改变，必须把三线说全。">同一对角的类型会随「截线选谁」而改变，必须把三线说全。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">∠1 与 ∠2 都在截线同旁，所以它们是同旁内角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">条件没用全：还缺「在被截直线之间」</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="同旁内角要同时满足「同侧」和「之间」，只说同侧，可能是同位角。">同旁内角要同时满足「同侧」和「之间」，只说同侧，可能是同位角。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">两条直线被第三条直线所截，同位角一定相等。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="1">漏了前提：只有两直线平行时，同位角才相等</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="同位角是位置名称，不是相等关系；相等要等「两直线平行」。">同位角是位置名称，不是相等关系；相等要等「两直线平行」。</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>名字对了就相等</h3><p>同位角、内错角、同旁内角都只是<b>位置名称</b>；相等或互补要另外的条件。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>不指明截线</h3><p>同一对角，截线选得不同，类型就不同；说类型必须说「哪两条被哪条所截」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>同旁内角说成「同旁内错」</h3><p>只有「内错角」和「同旁内角」，没有「同旁内错角」这种说法。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>数对数时漏掉</h3><p>三线八角中同位角 4 对、内错角 2 对、同旁内角 2 对，按交点分组数，别凭眼睛扫。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>先找截线，再看同侧/两侧、同旁/之间</b>；<b>类型只看位置，相等与互补要看两直线是否平行</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>「是内错角所以相等」；不指明截线；同旁内角漏「之间」；数对数漏项。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 7 题（3 分）：尺规作一个角等于已知角，得到 ∠AOM = ∠B，这里的 ∠AOM 与 ∠B 正是<b>同位角</b>，于是 OM ∥ BC；再用「两直线平行，同旁内角互补」得 ∠OMC + ∠C = 180°，最后判断「不一定成立」的是 D（OM = ½AB 不成立）。
      </div>
      <p class="transfer"><b>命题落点：</b>本节不单独出题，但它是判定与性质的「眼睛」：认不出角的类型，后面所有平行线的推理都无从下手。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 两个角在截线的同侧、在被截直线的同旁，这两个角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 同位角</button>
          <button type="button" data-ok="0">B. 内错角</button>
          <button type="button" data-ok="0">C. 同旁内角</button>
          <button type="button" data-ok="0">D. 对顶角</button>
        </div>
        <div class="q__fb"><b>解析：</b>同侧 + 同旁 = 同位角（F 形）。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 两个角在截线的两侧、在被截直线之间，这两个角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 同位角</button>
          <button type="button" data-ok="1">B. 内错角</button>
          <button type="button" data-ok="0">C. 同旁内角</button>
          <button type="button" data-ok="0">D. 邻补角</button>
        </div>
        <div class="q__fb"><b>解析：</b>两侧 + 之间 = 内错角（Z 形）。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 同位角一定相等</button>
          <button type="button" data-ok="0">B. 内错角一定相等</button>
          <button type="button" data-ok="0">C. 同旁内角一定互补</button>
          <button type="button" data-ok="1">D. 以上都不对</button>
        </div>
        <div class="q__fb"><b>解析：</b>三类角都只是位置名称；只有两直线平行时，才有同位角相等、内错角相等、同旁内角互补。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. ∠1 与 ∠2 是同位角，a ∥ b，∠1 = 70°，则 ∠2 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 20°</button>
          <button type="button" data-ok="1">B. 70°</button>
          <button type="button" data-ok="0">C. 110°</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>两直线平行，同位角相等，所以 ∠2 = 70°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 两个角是内错角，其中一个角是 50°，另一个角（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 一定是 50°</button>
          <button type="button" data-ok="0">B. 一定是 130°</button>
          <button type="button" data-ok="0">C. 一定是 40°</button>
          <button type="button" data-ok="1">D. 不能确定，要看两直线是否平行</button>
        </div>
        <div class="q__fb"><b>解析：</b>「内错角」只给出位置；两直线平行时才相等，否则大小无关。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.1.3</h2>
  <p>2024 人教版七下第 7 章 7.1.3（p14），教材约 1 课时。核对日期 2026-11-30。本节只解决「认角」，不讨论相等，是为 7.2.2、7.2.3 铺路。</p>

  <h3>本节目标</h3>
  <p>认清三线八角；先找截线再判类型；知道类型由位置决定、与大小无关；能完整说出「哪两条直线被哪条直线所截」。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「两条直线被第三条直线一截，就出来八个角。这八个角有名字：同位角、内错角、同旁内角。名字只说明它们站在哪儿，不说明它们一样大——一样大是下一节的事。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「截线是哪一条？」期望：两个角的公共边所在的直线。</li>
    <li>「同位角像哪个字母？」期望：F。</li>
    <li>「内错角的『内』和『错』各指什么？」期望：两直线之间、截线两侧。</li>
    <li>「同位角一定相等吗？」期望：不一定，要两直线平行。</li>
    <li>「把截线转到 120°，∠1 与 ∠5 还是同位角吗？」期望：还是，位置关系没变。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：转截线看八角度数变化。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：L4 四份错证，重点讲「类型≠大小」。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s01" data-note="挑战例：把 b 倾斜 10°，看同位角不再相等。">挑战例</button>
  </div>
  <p id="presetNote">标准例：转截线；易错例：类型≠大小；挑战例：破坏平行。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这两个角是内错角，所以相等。」→ 立刻拖 b 倾斜，用度数打脸。</li>
    <li>「这个是同位角。」→ 追问：哪两条被哪条所截？</li>
    <li>「同旁内角就是同旁内错角。」→ 纠正名称，只有三类。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书一张三线八角图，八个数用三色标三类。题单 6 题：三类判断、指定角找同类、数对数、完整表述、L4 挑错。</p>

  <h3>课后 1 题</h3>
  <p>三条直线两两相交，图中共有多少对同位角？提示：按两个交点分组，每个交点 4 个角，跨交点同位置配对。</p>

  <h3>长春落点</h3>
  <p>2024 第 7 题：尺规作角后，∠AOM 与 ∠B 是同位角，直接推出 OM ∥ BC。认角速度决定判定能不能用出来。</p>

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

  var svg = $("triStage");
  if (!svg) return;

  var OX = 240, OY = 175, Y1 = 110, Y2 = 240;
  var g = C6.svg("g", {}, svg);

  var lineA = C6.svg("line", { x1: 14, y1: Y1, x2: 466, y2: Y1, stroke: "#a3541f", "stroke-width": 2.6 }, g);
  var lineB = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);
  var cut = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);

  var labA = C6.svg("text", { "font-size": 14, fill: "#5f5443" }, g);
  var labB = C6.svg("text", { "font-size": 14, fill: "#5f5443" }, g);
  var labC = C6.svg("text", { "font-size": 14, fill: "#5f5443" }, g);
  var labL1 = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g);
  var labL2 = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g);
  labA.textContent = "A"; labB.textContent = "B"; labC.textContent = "c";
  labL1.textContent = "a"; labL2.textContent = "b";
  labL1.setAttribute("x", 452); labL1.setAttribute("y", Y1 - 8);
  labL2.setAttribute("x", 452); labL2.setAttribute("y", Y2 - 8);

  var angs = [];
  for (var i = 0; i < 8; i++) {
    var color = i < 4 ? "#a33b24" : "#4f6b3a";
    var gg = C6.svg("g", {}, g);
    angs.push({
      g: gg,
      arc: C6.svg("path", { fill: "none", stroke: color, "stroke-width": 2.2 }, gg),
      num: C6.svg("text", { "font-size": 14.5, "font-weight": 600, fill: color, "text-anchor": "middle" }, gg),
      val: C6.svg("text", { "font-size": 10.5, fill: color, "text-anchor": "middle" }, gg)
    });
    angs[i].num.textContent = String(i + 1);
  }

  var pair = "same";

  function setArc(el, cx, cy, r, a1, a2) {
    var p1 = C6.polar(cx, cy, r, a1), p2 = C6.polar(cx, cy, r, a2);
    var span = Math.abs(a2 - a1);
    el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (span > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1]);
  }
  function put(i, cx, cy, a1, a2, deg) {
    setArc(angs[i].arc, cx, cy, 30, a1, a2);
    var mid = (a1 + a2) / 2;
    var pn = C6.polar(cx, cy, 44, mid), pv = C6.polar(cx, cy, 62, mid);
    angs[i].num.setAttribute("x", pn[0]); angs[i].num.setAttribute("y", pn[1] + 5);
    angs[i].val.setAttribute("x", pv[0]); angs[i].val.setAttribute("y", pv[1] + 4);
    angs[i].val.textContent = fmt(deg) + "°";
  }

  function upd() {
    var th = Number($("cutSlider").value);
    var de = Number($("tiltSlider").value);
    $("cutVal").textContent = th + "°";
    $("tiltVal").textContent = de + "°";

    var tr = th * Math.PI / 180, dr = de * Math.PI / 180;
    var cosT = Math.cos(tr), sinT = Math.sin(tr), cosD = Math.cos(dr), sinD = Math.sin(dr);

    var Ax = OX + 65 * cosT / sinT, Ay = Y1;
    var tB = 65 / (cosT * Math.tan(dr) - sinT);
    var Bx = OX + tB * cosT, By = OY - tB * sinT;

    cut.setAttribute("x1", C6.polar(OX, OY, 250, th)[0]);
    cut.setAttribute("y1", C6.polar(OX, OY, 250, th)[1]);
    cut.setAttribute("x2", C6.polar(OX, OY, 250, th + 180)[0]);
    cut.setAttribute("y2", C6.polar(OX, OY, 250, th + 180)[1]);

    var e1 = [OX + 250 * cosD, Y2 - 250 * sinD];
    var e2 = [OX - 250 * cosD, Y2 + 250 * sinD];
    lineB.setAttribute("x1", e1[0]); lineB.setAttribute("y1", e1[1]);
    lineB.setAttribute("x2", e2[0]); lineB.setAttribute("y2", e2[1]);
    labL2.setAttribute("x", Math.min(e1[0], 452)); labL2.setAttribute("y", e1[1] - 8);

    labA.setAttribute("x", Ax + (Ax > 300 ? -16 : 16)); labA.setAttribute("y", Ay - 8);
    labB.setAttribute("x", Bx + (Bx > 300 ? -16 : 16)); labB.setAttribute("y", By + 18);
    labC.setAttribute("x", C6.polar(OX, OY, 250, th)[0] - 10);
    labC.setAttribute("y", C6.polar(OX, OY, 250, th)[1] + 14);

    put(0, Ax, Ay, 0, th, th);
    put(1, Ax, Ay, th, 180, 180 - th);
    put(2, Ax, Ay, 180, 180 + th, th);
    put(3, Ax, Ay, 180 + th, 360, 180 - th);
    put(4, Bx, By, de, th, th - de);
    put(5, Bx, By, th, 180 + de, 180 - th + de);
    put(6, Bx, By, 180 + de, 180 + th, th - de);
    put(7, Bx, By, 180 + th, 360 + de, 180 - th + de);

    var hi = pair === "same" ? [0, 4] : (pair === "alt" ? [3, 5] : [2, 5]);
    for (var i = 0; i < 8; i++) {
      var on = hi.indexOf(i) >= 0;
      angs[i].g.setAttribute("opacity", on ? "1" : ".26");
      angs[i].arc.setAttribute("stroke-width", on ? "3.6" : "2.2");
    }

    var d1, d2, name, tail;
    if (pair === "same") { d1 = th; d2 = th - de; name = "同位角"; tail = "截线同侧、被截直线同旁"; }
    else if (pair === "alt") { d1 = 180 - th; d2 = 180 - th + de; name = "内错角"; tail = "截线两侧、被截直线之间"; }
    else { d1 = th; d2 = 180 - th + de; name = "同旁内角"; tail = "截线同侧、被截直线之间"; }

    var box = $("triReadout");
    if (de === 0) {
      box.classList.remove("is-bad");
      if (pair === "co") {
        box.innerHTML = "∠3 = " + fmt(d1) + "°，∠6 = " + fmt(d2) + "°，∠3 + ∠6 = 180°<small>" + name + "：" + tail + "；两直线平行时互补</small>";
      } else {
        box.innerHTML = "∠" + (pair === "same" ? "1" : "4") + " = " + fmt(d1) + "°，∠" + (pair === "same" ? "5" : "6") + " = " + fmt(d2) + "°，相等<small>" + name + "：" + tail + "；两直线平行时相等</small>";
      }
    } else {
      box.classList.add("is-bad");
      if (pair === "co") {
        box.innerHTML = "b 倾斜 " + de + "°：∠3 = " + fmt(d1) + "°，∠6 = " + fmt(d2) + "°，和 = " + fmt(d1 + d2) + "° ≠ 180°<small>类型没变，大小关系没了——因为 a 与 b 不平行</small>";
      } else {
        box.innerHTML = "b 倾斜 " + de + "°：∠" + (pair === "same" ? "1" : "4") + " = " + fmt(d1) + "°，∠" + (pair === "same" ? "5" : "6") + " = " + fmt(d2) + "°，不相等<small>类型没变，大小关系没了——因为 a 与 b 不平行</small>";
      }
    }
  }

  document.querySelectorAll("#pairBtns button").forEach(function (b) {
    b.addEventListener("click", function () {
      pair = b.getAttribute("data-pair");
      document.querySelectorAll("#pairBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      upd();
    });
  });
  $("cutSlider").addEventListener("input", upd);
  $("tiltSlider").addEventListener("input", upd);
  upd();
})();
"""
