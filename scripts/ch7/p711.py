# -*- coding: utf-8 -*-
"""7.1.1 两条直线相交"""

TITLE = "两条直线相交"
SUBTITLE = "两条直线相交成四个角，邻补角互补、对顶角相等——但「相等」不是「对顶角」的判定依据。"

GOAL = "本节追四件事：认识邻补角与对顶角；会用「同角的补角相等」说明对顶角相等；能按「因为…所以…（依据）」写角的计算；能挑出「凭图看相等」「有公共顶点就是邻补角」这类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>四个角：邻补角与对顶角</h2></div>
    <p class="sec-sub">拖动 OC 改变两直线的夹角；再拖「OD 偏转」把条件破坏，看对顶角还在不在。</p>
    <div class="card">
      <div class="stage"><svg id="crossStage" viewBox="0 0 480 350" role="img" aria-label="两条直线相交成四个角"></svg></div>
      <div class="slider-row">
        <label for="thSlider">OC 的位置</label>
        <input id="thSlider" type="range" min="20" max="160" step="1" value="65">
        <span class="slider-val" id="thVal">65°</span>
      </div>
      <div class="slider-row">
        <label for="devSlider">OD 偏转（破坏）</label>
        <input id="devSlider" type="range" min="0" max="30" step="1" value="0">
        <span class="slider-val" id="devVal">0°</span>
      </div>
      <div class="readout" id="crossReadout">∠1 = ∠3 = 65°，∠2 = ∠4 = 115°<small>∠1 与 ∠3 是对顶角；∠1 与 ∠2 是邻补角</small></div>
      <div class="tri-legend">
        <span><i style="background:#a33b24"></i>∠1 与 ∠3：对顶角</span>
        <span><i style="background:#4f6b3a"></i>∠2 与 ∠4：与 ∠1 分别构成邻补角</span>
      </div>
      <p class="note"><b>邻补角：</b>有一条公共边，另一边互为反向延长线，两角和为 180°。<b>对顶角：</b>有公共顶点，且一个角的两边分别是另一个角两边的反向延长线。</p>
      <p class="note"><b>把「OD 偏转」拖到 20°：</b>OD 不再是 OC 的反向延长线，CD 弯了、不是一条直线，∠1 与 ∠3 就不相等了。对顶角相等的前提，是「两边都反向延长」。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>为什么对顶角相等：一条三行的推理链</h2></div>
    <p class="sec-sub">不是「看上去相等」，而是「同角的补角相等」。这是第 6 章的旧工具，在本章第一次派上大用场。</p>
    <div class="card">
      <div class="proof">
        <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
        <div class="proof__row"><div data-l="因为">∠1 与 ∠2 是邻补角</div><div data-l="所以">∠1 + ∠2 = 180°</div><div data-l="依据">邻补角的定义</div></div>
        <div class="proof__row"><div data-l="因为">∠2 与 ∠3 是邻补角</div><div data-l="所以">∠2 + ∠3 = 180°</div><div data-l="依据">邻补角的定义</div></div>
        <div class="proof__row"><div data-l="因为">∠1 与 ∠3 都是 ∠2 的补角</div><div data-l="所以">∠1 = ∠3</div><div data-l="依据">同角的补角相等</div></div>
      </div>
      <table class="mirror">
        <tr><th>要求</th><th>能不能直接写</th><th>理由</th></tr>
        <tr><td>∠1 与 ∠3 是对顶角 ⇒ ∠1 = ∠3</td><td><b>能</b></td><td>对顶角相等，是已经证过的结论，可以直接作依据</td></tr>
        <tr><td>∠1 = ∠3 ⇒ ∠1 与 ∠3 是对顶角</td><td><b>不能</b></td><td>相等的两个角不一定是对顶角（例如角平分线分出的两个角）</td></tr>
        <tr><td>∠1 + ∠2 = 180° ⇒ ∠1 与 ∠2 是邻补角</td><td><b>不能</b></td><td>互补只看度数和，两个角可以不相邻</td></tr>
      </table>
      <p class="note"><b>一句话：</b>定义可以正用，也可以反用；但「对顶角相等」是一条性质，只有「对顶角 ⇒ 相等」这一个方向。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>图形语言：把条件画到图上，再把图读回文字</h2></div>
    <p class="sec-sub">证明的第一件事，是图和文字能互相翻译。先看文字能不能落到图上。</p>
    <div class="card">
      <p class="qline">1. 已知「∠1 与 ∠2 是邻补角」，图上必须画出的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">两角有一条公共边，另外两条边在同一条直线上（互为反向延长线）</button>
        <button type="button" data-ok="0">两角有公共顶点就够了</button>
        <button type="button" data-ok="0">两角画得一样大</button>
        <div class="pick__fb" data-fb="邻补角 = 公共顶点 + 一条公共边 + 另一边互为反向延长线，三者缺一不可。">邻补角 = 公共顶点 + 一条公共边 + 另一边互为反向延长线，三者缺一不可。</div>
      </div>
      <p class="qline mt">2. 图上 OA 与 OB 在同一条直线上，OC 与 OD 也在同一条直线上，O 是交点。用文字复述，最准确的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">图中有四个角，都相等</button>
        <button type="button" data-ok="1">∠AOC 与 ∠BOD 是对顶角，∠AOC 与 ∠BOC 是邻补角</button>
        <button type="button" data-ok="0">∠AOC 与 ∠BOC 是对顶角</button>
        <div class="pick__fb" data-fb="对顶角的两边都要反向延长：∠AOC 的两边 OA、OC 的反向延长线分别是 OB、OD，所以对顶角是 ∠BOD。">对顶角的两边都要反向延长：∠AOC 的两边 OA、OC 的反向延长线分别是 OB、OD，所以对顶角是 ∠BOD。</div>
      </div>
      <p class="note"><b>读图口诀：</b>先找两条直线，再看四个角；「隔一个角」的那两个是对顶角，「挨着」的那两个是邻补角。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">这一节的三件事，就用「邻补角 → 对顶角」这一条线走完。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>三类标记，各管一件事。</b>相等画等角弧线，互补画「合起来是平角」，对顶角把两组反向延长线描出来。</p>
          <p class="qline mt">1. 要标「∠1 与 ∠2 是对顶角」，图上最该做的是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">把组成这两个角的两条直线都画完整，并标出 ∠1、∠2</button>
            <button type="button" data-ok="0">在两个角上各画一段一样大的弧</button>
            <button type="button" data-ok="0">在两个角之间画一条虚线连起来</button>
            <div class="pick__fb" data-fb="等角弧线表示「相等」，不表示「对顶」。对顶角靠「两条直线相交」这个位置关系体现。">等角弧线表示「相等」，不表示「对顶」。对顶角靠「两条直线相交」这个位置关系体现。</div>
          </div>
          <p class="qline mt">2. 图上只有两条线段相交，没有画出反向延长线，能不能说「∠1 与 ∠2 是对顶角」？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">能，只要顶点相同</button>
            <button type="button" data-ok="1">不能，必须确认两边都互为反向延长线</button>
            <div class="pick__fb" data-fb="线段没有延长，就看不出「反向延长线」；要先把两条直线画完整再判断。">线段没有延长，就看不出「反向延长线」；要先把两条直线画完整再判断。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>每一步只做一件事，并且指回依据。</b>本节的依据只有四个：邻补角定义、对顶角相等、平角定义、等式性质。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">直线 AB、CD 相交于 O</div><div data-l="所以">∠AOC 与 ∠BOC 是邻补角</div><div data-l="依据">邻补角的定义</div></div>
            <div class="proof__row"><div data-l="因为">∠AOC 与 ∠BOC 是邻补角</div><div data-l="所以">∠AOC + ∠BOC = 180°</div><div data-l="依据">邻补角互补</div></div>
            <div class="proof__row"><div data-l="因为">∠AOC 与 ∠BOD 是对顶角</div><div data-l="所以">∠AOC = ∠BOD</div><div data-l="依据">对顶角相等</div></div>
          </div>
          <p class="note"><b>注意第 3 行：</b>「对顶角相等」可以直接用，但用之前必须先说清「哪两个角是对顶角」，不能跳步。</p>
        </div>

        <div class="ladder__panel" data-lpanel="w">
          <p><b>统一格式：因为……所以……（依据）。</b>四层，从填依据到自己挑错。</p>
          <div class="ladder" data-ladder>
            <div class="ladder__tabs">
              <button class="ladder__tab is-on" type="button" data-ltab="1">L1 填依据</button>
              <button class="ladder__tab" type="button" data-ltab="2">L2 补中间步</button>
              <button class="ladder__tab" type="button" data-ltab="3">L3 独立写</button>
              <button class="ladder__tab" type="button" data-ltab="4">L4 挑错</button>
            </div>

            <div class="ladder__panel is-on" data-lpanel="1">
              <p>已知 ∠1 与 ∠2 是邻补角，∠1 = 65°，求 ∠2。</p>
              <p class="qline mt">
                ∵ ∠1 与 ∠2 是邻补角，<br>
                ∴ ∠1 + ∠2 = 180°（
                <select class="blank" data-ans="邻补角的定义">
                  <option value="">依据</option>
                  <option value="邻补角的定义">邻补角的定义</option>
                  <option value="对顶角相等">对顶角相等</option>
                  <option value="同角的补角相等">同角的补角相等</option>
                </select>）。<br>
                又 ∵ ∠1 = 65°，<br>
                ∴ ∠2 = 180° − 65° = 115°（
                <select class="blank" data-ans="等式性质">
                  <option value="">依据</option>
                  <option value="等式性质">等式性质</option>
                  <option value="邻补角的定义">邻补角的定义</option>
                  <option value="平角定义">平角定义</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠1 与 ∠2 是邻补角，∠2 与 ∠3 也是邻补角。求证 ∠1 = ∠3。补中间一步。</p>
              <p class="qline mt">∵ ∠1 与 ∠2 是邻补角，∴ ∠1 + ∠2 = 180°（邻补角的定义）。<br>∵ ∠2 与 ∠3 是邻补角，∴ ∠2 + ∠3 = 180°（邻补角的定义）。<br>（ ？ ）<br>∴ ∠1 = ∠3。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠1 = ∠3（同角的补角相等）</button>
                <button type="button" data-ok="0">∴ ∠1 = ∠3（对顶角相等）</button>
                <button type="button" data-ok="0">∴ ∠1 + ∠3 = 180°（邻补角的定义）</button>
                <div class="pick__fb" data-fb="∠1 与 ∠3 都是 ∠2 的补角，用「同角的补角相等」；它们在本图中确实也是对顶角，但推理不能借用图。">∠1 与 ∠3 都是 ∠2 的补角，用「同角的补角相等」；它们在本图中确实也是对顶角，但推理不能借用图。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>直线 AB、CD 相交于点 O，∠AOC = 70°，OE 平分 ∠BOD。求 ∠AOE。请独立写完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="对顶角|平分|180|邻补角|因为|所以" data-labels="对顶角相等（依据）|角平分线（依据）|180°（平角/邻补角）|邻补角（依据）|因为|所以">自检：我缺了哪一行</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ 直线 AB、CD 相交于点 O，∠AOC = 70°，<br>
                ∴ ∠BOD = ∠AOC = 70°（对顶角相等）。<br>
                ∵ OE 平分 ∠BOD，<br>
                ∴ ∠BOE = ½∠BOD = 35°（角平分线定义）。<br>
                ∵ ∠AOE 与 ∠BOE 是邻补角，<br>
                ∴ ∠AOE = 180° − 35° = 145°（邻补角互补）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">因为 ∠1 = ∠3，所以 ∠1 与 ∠3 是对顶角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">把性质当判定：相等的两个角不一定是对顶角</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="「对顶角 ⇒ 相等」成立，反过来不成立；角平分线分出的两个角也相等，却不是对顶角。">「对顶角 ⇒ 相等」成立，反过来不成立；角平分线分出的两个角也相等，却不是对顶角。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">因为 ∠1 与 ∠2 有公共顶点 O，所以 ∠1 与 ∠2 是邻补角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="1">条件没用全：还缺「一条公共边、另一边互为反向延长线」</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="邻补角有三个条件，只说了公共顶点，缺两个。">邻补角有三个条件，只说了公共顶点，缺两个。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">由图可知 ∠1 = ∠3，所以 ∠1 与 ∠3 是对顶角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="1">凭图臆断：「由图可知」不是依据</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="图只能帮助发现，不能当依据；要写出「因为是对顶角，所以相等」。">图只能帮助发现，不能当依据；要写出「因为是对顶角，所以相等」。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">因为 ∠1 + ∠2 = 180°，所以 ∠1 与 ∠2 是对顶角。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">概念混淆：和为 180° 是互补，不是对顶</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="互补是两个角的数量关系，与位置无关；对顶角是位置关系。两件事不能互换。">互补是两个角的数量关系，与位置无关；对顶角是位置关系。两件事不能互换。</div>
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
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>有公共顶点就是邻补角</h3><p>邻补角要<b>三条</b>：公共顶点、一条公共边、另一边互为反向延长线。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>相等的角就是对顶角</h3><p>「对顶角相等」不能反用；角平分线分出的两角相等，却不是对顶角。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把邻补角当成互补</h3><p>邻补角一定互补，但互补的两个角不一定相邻，不一定是邻补角。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>算角只写答案</h3><p>每一步都要有依据；「180° − 65°」后面要跟「等式性质」或「邻补角互补」。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>邻补角互补（和为 180°），对顶角相等</b>；<b>对顶角相等靠「同角的补角相等」证出来，不是看图看出来的</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>只说公共顶点就判邻补角；把「相等」当对顶角的判定；算角不写依据。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2025 第 5 题（3 分）：卡钳测零件内径，O 是 AA′、BB′ 的中点，用<b>对顶角相等</b>补上 SAS 的一个条件 → 选 A。<br>
        2024 第 7 题（3 分）：尺规作一个角等于已知角，先得 ∠AOM = ∠B（<b>同位角相等</b>），再得 OM ∥ BC，最后用<b>同旁内角互补</b>得 ∠OMC + ∠C = 180°。
      </div>
      <p class="transfer"><b>命题落点：</b>本章固定 1 道选择 3 分，常配 1 道填空 3 分；对顶角、邻补角多以「工具角」出现在全等、相似题的中间步，必须能一句话写出依据。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. ∠1 与 ∠2 是邻补角，∠1 = 62°，则 ∠2 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 28°</button>
          <button type="button" data-ok="1">B. 118°</button>
          <button type="button" data-ok="0">C. 62°</button>
          <button type="button" data-ok="0">D. 138°</button>
        </div>
        <div class="q__fb"><b>解析：</b>邻补角互补，∠2 = 180° − 62° = 118°。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. ∠1 与 ∠3 是对顶角，∠1 = 40°，则 ∠3 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 50°</button>
          <button type="button" data-ok="0">B. 140°</button>
          <button type="button" data-ok="1">C. 40°</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>对顶角相等，∠3 = ∠1 = 40°。140° 是它的邻补角。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 有公共顶点的两个角是对顶角</button>
          <button type="button" data-ok="1">B. 对顶角相等</button>
          <button type="button" data-ok="0">C. 相等的两个角是对顶角</button>
          <button type="button" data-ok="0">D. 邻补角一定相等</button>
        </div>
        <div class="q__fb"><b>解析：</b>对顶角要有公共顶点且两边互为反向延长线；相等不能反推对顶；邻补角互补，一般不相等。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 两条直线相交，∠1 与 ∠2 是邻补角，且 ∠1 = 2∠2，则 ∠1 的对顶角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 60°</button>
          <button type="button" data-ok="0">B. 120°</button>
          <button type="button" data-ok="1">C. 120°（即 ∠1），另两个角各 60°</button>
          <button type="button" data-ok="0">D. 30°</button>
        </div>
        <div class="q__fb"><b>解析：</b>设 ∠2 = x，则 3x = 180°，x = 60°，∠1 = 120°；∠1 的对顶角等于 ∠1 = 120°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 两条直线相交所成的四个角中，有一个角是 50°，其余三个角依次是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 50°、50°、50°</button>
          <button type="button" data-ok="1">B. 130°、50°、130°</button>
          <button type="button" data-ok="0">C. 130°、130°、130°</button>
          <button type="button" data-ok="0">D. 50°、130°、100°</button>
        </div>
        <div class="q__fb"><b>解析：</b>对顶角相等、邻补角互补：50° 的对顶角是 50°，两个邻补角都是 130°。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.1.1</h2>
  <p>2024 人教版七下第 7 章 7.1.1（p9），教材约 1 课时。核对日期 2026-11-30。本节是「证明三件事」的起点：第一次把「因为…所以…（依据）」写完整。</p>

  <h3>本节目标</h3>
  <p>认识邻补角、对顶角；会用「同角的补角相等」说明对顶角相等；能规范书写角的计算；能挑出四类错证。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「两条直线一相交，就出来四个角。它们不是四个各自独立的角：挨着的两个加起来 180°，隔着的两个一样大。今天我们要把『一样大』这件事证出来，而不是看出来的。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「邻补角一定要有一条公共边吗？」期望：要，还要另一边互为反向延长线。</li>
    <li>「对顶角为什么相等？」期望：都是同一个角的补角，同角的补角相等。</li>
    <li>「相等的两个角一定是对顶角吗？」期望：不一定，角平分线分出的两角就相等。</li>
    <li>「邻补角一定互补，互补一定邻补吗？」期望：不一定，互补可以不挨着。</li>
    <li>「把 OD 转开 20°，∠1 还等于 ∠3 吗？」期望：不等，因为 CD 不再是直线。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：拖 OC 看四角联动，再把 OD 偏转破坏对顶角。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：直接进 L4，四份错证逐份挑错。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s02" data-note="挑战例：不借图，只用「同角的补角相等」推出 ∠1 = ∠3。">挑战例</button>
  </div>
  <p id="presetNote">标准例：拖条件；易错例：四类错证；挑战例：纯推理链。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这两个角对着，所以相等。」→ 追问「对着」怎么用符号说？落在「对顶角」三个字和它的定义上。</li>
    <li>「∠1 = ∠3，所以是对顶角。」→ 举角平分线的反例。</li>
    <li>「180° − 65° = 115°」写完就停。→ 要求补「（邻补角互补）」或「（等式性质）」。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧画两直线相交标 1–4，右侧写三行推理链。题单 6 题：邻补角计算、对顶角计算、方程型、图形辨析、L1 依据、L4 挑错。</p>

  <h3>课后 1 题</h3>
  <p>两条直线相交，∠1 : ∠2 = 2 : 3，求四个角。设 2x + 3x = 180°，x = 36°，四角为 72°、108°、72°、108°。</p>

  <h3>长春落点</h3>
  <p>2025 第 5 题（3 分）用「对顶角相等」补全等条件；2024 第 7 题把判定与性质串在一步作图里。本节的对顶角、邻补角是全等与相似题的中间步，必须能一句话写依据。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
  .badge-live.no { background: #f6e0d8; color: var(--err); }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  var svg = $("crossStage");
  if (svg) {
    var ox = 240, oy = 175, R = 142;
    var g = C6.svg("g", {}, svg);
    C6.svg("line", { x1: ox - R, y1: oy, x2: ox + R, y2: oy, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    C6.svg("circle", { cx: ox, cy: oy, r: 4.5, fill: "#83401a" }, g);

    var rayC = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var rayD = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);

    function makeAng(color) {
      var gg = C6.svg("g", {}, g);
      var arc = C6.svg("path", { fill: "none", stroke: color, "stroke-width": 2.2, "stroke-linecap": "round" }, gg);
      var num = C6.svg("text", { "font-size": 15, "font-weight": 600, fill: color, "text-anchor": "middle" }, gg);
      var val = C6.svg("text", { "font-size": 11.5, fill: color, "text-anchor": "middle" }, gg);
      return { g: gg, arc: arc, num: num, val: val };
    }
    var a1 = makeAng("#a33b24"), a2 = makeAng("#4f6b3a"), a3 = makeAng("#a33b24"), a4 = makeAng("#4f6b3a");

    var labA = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labB = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labC = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labD = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labO = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    labA.textContent = "A"; labB.textContent = "B"; labC.textContent = "C"; labD.textContent = "D"; labO.textContent = "O";
    labA.setAttribute("x", ox + R + 14); labA.setAttribute("y", oy + 5);
    labB.setAttribute("x", ox - R - 14); labB.setAttribute("y", oy + 5);
    labO.setAttribute("x", ox - 13); labO.setAttribute("y", oy + 19);

    function setArc(el, r, a1d, a2d) {
      var p1 = C6.polar(ox, oy, r, a1d), p2 = C6.polar(ox, oy, r, a2d);
      var span = Math.abs(a2d - a1d);
      el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (span > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1]);
    }
    function putAng(o, a1d, a2d, deg) {
      setArc(o.arc, 46, a1d, a2d);
      var mid = (a1d + a2d) / 2;
      var pn = C6.polar(ox, oy, 28, mid), pv = C6.polar(ox, oy, 64, mid);
      o.num.setAttribute("x", pn[0]); o.num.setAttribute("y", pn[1] + 5);
      o.val.setAttribute("x", pv[0]); o.val.setAttribute("y", pv[1] + 4);
      o.num.textContent = o === a1 || o === a2 ? (o === a1 ? "∠1" : "∠2") : (o === a3 ? "∠3" : "∠4");
      o.val.textContent = fmt(deg) + "°";
    }

    function upd() {
      var th = Number($("thSlider").value);
      var de = Number($("devSlider").value);
      var td = th + 180 - de;
      $("thVal").textContent = th + "°";
      $("devVal").textContent = de + "°";

      var pc = C6.polar(ox, oy, R, th), pd = C6.polar(ox, oy, R, td);
      rayC.setAttribute("x1", ox); rayC.setAttribute("y1", oy);
      rayC.setAttribute("x2", pc[0]); rayC.setAttribute("y2", pc[1]);
      rayD.setAttribute("x1", ox); rayD.setAttribute("y1", oy);
      rayD.setAttribute("x2", pd[0]); rayD.setAttribute("y2", pd[1]);
      rayD.setAttribute("stroke-dasharray", de > 0 ? "7 6" : "none");

      var pl = C6.polar(ox, oy, R + 18, th), pl2 = C6.polar(ox, oy, R + 18, td);
      labC.setAttribute("x", pl[0]); labC.setAttribute("y", pl[1] + 5);
      labD.setAttribute("x", pl2[0]); labD.setAttribute("y", pl2[1] + 5);

      putAng(a1, 0, th, th);
      putAng(a2, th, 180, 180 - th);
      putAng(a3, 180, td, td - 180);
      putAng(a4, td, 360, 360 - td);

      var box = $("crossReadout");
      if (de === 0) {
        box.classList.remove("is-bad");
        box.innerHTML = "∠1 = ∠3 = " + fmt(th) + "°，∠2 = ∠4 = " + fmt(180 - th) + "°" +
          "<small>∠1 与 ∠3 是对顶角；∠1 与 ∠2 是邻补角</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "OC 与 OD 不是反向延长线：∠1 = " + fmt(th) + "°，∠3 = " + fmt(th - de) +
          "°，不再相等<small>CD 已经不是一条直线，条件被破坏，对顶角不成立</small>";
      }
    }
    $("thSlider").addEventListener("input", upd);
    $("devSlider").addEventListener("input", upd);
    upd();
  }
})();
"""
