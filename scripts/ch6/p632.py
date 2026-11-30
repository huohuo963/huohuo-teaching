# -*- coding: utf-8 -*-
"""6.3.2 角的比较与运算（旗舰）"""

TITLE = "角的比较与运算"
SUBTITLE = "角平分线是本章第二个「有条件的定义」：两角相等还不够，射线必须从顶点出发、在角的内部。"

GOAL = "本节追四件事：会比较角、会角的和差；理解角平分线并能正用反用；会度分秒的加减乘除；能按「因为…所以…（依据）」写角平分线推理，并挑出错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>比较角：度量法与叠合法</h2></div>
    <p class="sec-sub">拖两个滑块改变 ∠α 与 ∠β，看三种结果怎么出现。</p>
    <div class="card">
      <div class="stage"><svg id="cmpAngleStage" viewBox="0 0 480 300" role="img" aria-label="比较两个角"></svg></div>
      <div class="slider-row">
        <label for="a1Slider">∠α</label>
        <input id="a1Slider" type="range" min="5" max="170" step="1" value="45">
        <span class="slider-val" id="a1Val">45°</span>
      </div>
      <div class="slider-row">
        <label for="a2Slider">∠β</label>
        <input id="a2Slider" type="range" min="5" max="170" step="1" value="70">
        <span class="slider-val" id="a2Val">70°</span>
      </div>
      <div class="readout" id="cmpAngleReadout">∠α = 45°，∠β = 70°，∠α &lt; ∠β<small>叠合法：顶点重合、一边重合，看另一边落在同侧的位置</small></div>
      <p class="note"><b>传递性：</b>若 ∠1 = ∠2，∠2 = ∠3，则 ∠1 = ∠3。角的相等可以「传」下去，后面写证明常用。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>角的和差：∠AOC = ∠AOB + ∠BOC</h2></div>
    <p class="sec-sub">拖动两个滑块，改变 ∠AOB 与 ∠BOC，看 ∠AOC 怎么跟着变。</p>
    <div class="card">
      <div class="stage"><svg id="sumAngleStage" viewBox="0 0 480 300" role="img" aria-label="角的和"></svg></div>
      <div class="slider-row">
        <label for="b1Slider">∠AOB</label>
        <input id="b1Slider" type="range" min="20" max="110" step="1" value="50">
        <span class="slider-val" id="b1Val">50°</span>
      </div>
      <div class="slider-row">
        <label for="b2Slider">∠BOC</label>
        <input id="b2Slider" type="range" min="15" max="70" step="1" value="35">
        <span class="slider-val" id="b2Val">35°</span>
      </div>
      <div class="readout" id="sumAngleReadout">∠AOC = ∠AOB + ∠BOC = 50° + 35° = 85°<small>反过来：∠AOB = ∠AOC − ∠BOC</small></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>角平分线：把条件拖坏，看结论怎么没的</h2></div>
    <p class="sec-sub">∠AOB 固定为 100°，拖动 OC。只有「OC 在角内」且「两角相等」时，才是角平分线。</p>
    <div class="card">
      <div class="stage stage--tall"><svg id="bisectStage" viewBox="0 0 480 320" role="img" aria-label="角平分线"></svg></div>
      <div class="slider-row">
        <label for="ocSlider">OC 的位置</label>
        <input id="ocSlider" type="range" min="0" max="360" step="1" value="50">
        <span class="slider-val" id="ocVal">50°</span>
      </div>
      <div class="readout" id="bisectReadout">∠AOC = 50°，∠BOC = 50°，OC 在 ∠AOB 内部<small>OC 平分 ∠AOB</small></div>
      <table class="mirror">
        <tr><th>方向</th><th>写法</th><th>条件</th></tr>
        <tr><td>定义 → 数量（正用）</td><td>∵ OC 平分 ∠AOB ∴ ∠AOC = ∠BOC = ½∠AOB</td><td>不用再补</td></tr>
        <tr><td>数量 → 定义（反用）</td><td>∵ ∠AOC = ∠BOC ∴ OC 平分 ∠AOB</td><td><b>必须补「OC 在 ∠AOB 内部」</b></td></tr>
      </table>
      <p class="note"><b>把 OC 拖到 230° 试试：</b>∠AOC 与 ∠BOC 仍然相等（都是 130°），但 OC 在角外，它不是平分线。这就是「两角相等」不足以判定平分线的原因。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>度分秒运算：借 1° = 60′</h2></div>
    <p class="sec-sub">教材例 1 是减法，这里再加乘、除两种。点按钮看完整过程。</p>
    <div class="card">
      <div class="opt-row" id="calcBtns">
        <button type="button" class="is-on" data-calc="sub">180° − 53°17′</button>
        <button type="button" data-calc="mul">21°17′ × 5</button>
        <button type="button" data-calc="div">180° ÷ 11</button>
        <button type="button" data-calc="div7">360° ÷ 7</button>
      </div>
      <div class="steps" id="calcSteps"></div>
      <div class="readout" id="calcReadout">∠BOC = 180° − 53°17′ = 126°43′<small>借 1° 当 60′：179°60′ − 53°17′</small></div>
      <p class="note"><b>三条规矩：</b>度与度相加减、分与分相加减、秒与秒相加减；不够减向前一位借 1 当 60；乘除先把结果算出来，再把满 60 的进位或把余下的度化成分继续除。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>三角尺拼角：为什么都是 15° 的倍数</h2></div>
    <p class="sec-sub">一副三角尺的角只有 30°、45°、60°、90°。点目标角，看它由哪两个角拼成或相减得到。</p>
    <div class="card">
      <div class="stage" id="triStage"></div>
      <div class="readout" id="triReadout">15° = 45° − 30°<small>三角尺能拼出的角，都是 15° 的倍数</small></div>
      <p class="note"><b>为什么：</b>30、45、60、90 的最大公因数是 15，任意两个角相加或相减，结果一定是 15 的倍数。所以 20°、50° 用三角尺拼不出来。</p>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">角平分线的证明，和线段中点完全同构。三件事分开练。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>文字条件要画成符号。</b>「OC 平分 ∠AOB」在图上要画两段等角弧线，并且 OC 必须在角的内部。</p>
          <p class="qline mt">1. 已知「OC 平分 ∠AOB」，下面哪种画法对？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">OC 在 ∠AOB 内部，∠AOC 与 ∠BOC 上各画一段等角弧线</button>
            <button type="button" data-ok="0">OC 在 ∠AOB 外部，两段弧线相等</button>
            <button type="button" data-ok="0">OC 在角内，但两段弧线画得不一样大</button>
            <div class="pick__fb" data-fb="平分线要同时满足「从顶点出发、在角的内部、分成两个相等的角」，图上要把「相等」画成等角弧线。">平分线要同时满足「从顶点出发、在角的内部、分成两个相等的角」，图上要把「相等」画成等角弧线。</div>
          </div>
          <p class="qline mt">2. 图上 ∠AOC 与 ∠BOC 各有一段等角弧线，且 OC 在角内。用文字复述，最准确的是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">OC 在 ∠AOB 内部</button>
            <button type="button" data-ok="1">OC 在 ∠AOB 内部，且 ∠AOC = ∠BOC，所以 OC 平分 ∠AOB</button>
            <button type="button" data-ok="0">∠AOB = 2∠AOC，所以 OC 平分 ∠AOB</button>
            <div class="pick__fb" data-fb="要同时说出「位置」与「数量」，才能回到角平分线的定义。">要同时说出「位置」与「数量」，才能回到角平分线的定义。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>每一步都要指回依据。</b>本节的依据只有：角平分线定义、平角定义、角的和差、等量代换。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">OC 平分 ∠AOB</div><div data-l="所以">∠AOC = ∠BOC</div><div data-l="依据">角平分线定义</div></div>
            <div class="proof__row"><div data-l="因为">∠AOC = ∠BOC，∠AOB = ∠AOC + ∠BOC</div><div data-l="所以">∠AOB = 2∠AOC</div><div data-l="依据">角的和差</div></div>
            <div class="proof__row"><div data-l="因为">∠AOB = 80°</div><div data-l="所以">∠AOC = 40°</div><div data-l="依据">等量代换</div></div>
          </div>
          <table class="mirror">
            <tr><th>方向</th><th>写法</th><th>注意</th></tr>
            <tr><td>定义 → 数量（正用）</td><td>∵ OC 平分 ∠AOB ∴ ∠AOC = ∠BOC = ½∠AOB</td><td>可以直接用</td></tr>
            <tr><td>数量 → 定义（反用）</td><td>∵ ∠AOC = ∠BOC 且 OC 在 ∠AOB 内部 ∴ OC 平分 ∠AOB</td><td><b>必须补「在角内」</b></td></tr>
          </table>
          <p class="note"><b>和线段中点对照：</b>中点反用补「M 在线段上」，角平分线反用补「OC 在角内」。同一件事：<b>判定方向要条件用全</b>。</p>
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
              <p>已知 ∠AOB = 80°，OC 平分 ∠AOB，求 ∠AOC。</p>
              <p class="qline mt">
                ∵ OC 平分 ∠AOB，<br>
                ∴ ∠AOC = ½∠AOB（
                <select class="blank" data-ans="角平分线定义">
                  <option value="">依据</option>
                  <option value="角平分线定义">角平分线定义</option>
                  <option value="平角定义">平角定义</option>
                  <option value="角的和差">角的和差</option>
                </select>）。<br>
                又 ∵ ∠AOB = 80°，<br>
                ∴ ∠AOC = 40°（
                <select class="blank" data-ans="等量代换">
                  <option value="">依据</option>
                  <option value="等量代换">等量代换</option>
                  <option value="角平分线定义">角平分线定义</option>
                  <option value="平角定义">平角定义</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠AOB = 80°，OC 在 ∠AOB 内部，OD 平分 ∠AOC，OE 平分 ∠BOC。求 ∠DOE。补中间一步。</p>
              <p class="qline mt">∵ OD 平分 ∠AOC，∴ ∠DOC = ½∠AOC（角平分线定义）。<br>∵ OE 平分 ∠BOC，∴ ∠COE = ½∠BOC（角平分线定义）。<br>（ ？ ）<br>∴ ∠DOE = 40°。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠DOE = ∠DOC + ∠COE = ½(∠AOC + ∠BOC) = ½∠AOB（角的和差）</button>
                <button type="button" data-ok="0">∴ ∠DOE = ∠AOB − ∠AOC（角的和差）</button>
                <button type="button" data-ok="0">∴ ∠DOE = ½∠AOB = 80°（角平分线定义）</button>
                <div class="pick__fb" data-fb="∠DOE 是两段之和，先把两个「一半」相加，再提出 ½，正好是 ½∠AOB = 40°。">∠DOE 是两段之和，先把两个「一半」相加，再提出 ½，正好是 ½∠AOB = 40°。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>已知点 A、O、B 在同一条直线上，∠AOC = 50°，OD 平分 ∠AOC。求 ∠BOD。请独立写完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="因为|所以|平角|平分线|∠BOC|155" data-labels="因为|所以|平角（依据）|角平分线（依据）|∠BOC|结论 155°">自检：我缺了哪一行</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ 点 A、O、B 在同一条直线上，<br>
                ∴ ∠AOB = 180°（平角定义）。<br>
                ∴ ∠BOC = ∠AOB − ∠AOC = 180° − 50° = 130°（角的和差）。<br>
                ∵ OD 平分 ∠AOC，<br>
                ∴ ∠COD = ½∠AOC = 25°（角平分线定义）。<br>
                ∴ ∠BOD = ∠BOC + ∠COD = 130° + 25° = 155°（角的和差）。<br>
                答：∠BOD = 155°。
              </div>
              <p class="note"><b>自检不判分。</b>它只按关键词提醒你缺哪一行；标准仍是每一步都有依据、条件用全。</p>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <p>四份过程各错一处，错因只在四类里：<b>循环论证、判定当性质（反用漏条件）、条件没用全、凭图臆断</b>。</p>

              <div class="wrongproof">
                <div class="wp-t">错证 1</div>
                <div class="wp-b">已知 ∠AOB = 80°，OC 平分 ∠AOB，求 ∠AOC。<br>∵ ∠AOC = 40°，∴ ∠AOC = ½∠AOB = 40°。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="1">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="把要证的 ∠AOC = 40° 直接当成条件，等于自己证自己。">把要证的 ∠AOC = 40° 直接当成条件，等于自己证自己。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 2</div>
                <div class="wp-b">已知 ∠AOC = ∠BOC，判断 OC 是否平分 ∠AOB。<br>∵ ∠AOC = ∠BOC，∴ OC 平分 ∠AOB。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="1">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="反用角平分线定义必须补「OC 在 ∠AOB 内部」。OC 在角外时两角也可能相等。">反用角平分线定义必须补「OC 在 ∠AOB 内部」。OC 在角外时两角也可能相等。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 3</div>
                <div class="wp-b">已知 ∠AOB = 80°，∠BOC = 20°，OC 在 ∠AOB 内部，OD 平分 ∠AOC。求 ∠AOD。<br>∵ ∠AOB = 80°，∴ ∠AOD = 40°。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="1">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="漏用 ∠BOC = 20°。正确：∠AOC = 80° − 20° = 60°，∠AOD = 30°。">漏用 ∠BOC = 20°。正确：∠AOC = 80° − 20° = 60°，∠AOD = 30°。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 4</div>
                <div class="wp-b">已知 ∠AOC = ∠BOC，判断 OC 是否平分 ∠AOB。<br>由图可知 OC 在 ∠AOB 内部，所以 OC 平分 ∠AOB。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="1">凭图臆断</button>
                  <div class="pick__fb" data-fb="「由图可知」不是依据。位置必须由已知条件推出。">「由图可知」不是依据。位置必须由已知条件推出。</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>教材例 3：双角平分线</h2></div>
    <p class="sec-sub">OB 平分 ∠AOC，OD 平分 ∠COE。三个小问，展开看完整过程。</p>
    <div class="accordion">
      <details class="acc-item" open>
        <summary>（1）∠AOC = 80°，求 ∠BOC</summary>
        <div class="acc-body">
          <p><b>已知：</b>OB 平分 ∠AOC，∠AOC = 80°。</p>
          <span class="work">∵ OB 平分 ∠AOC，<br>∴ ∠BOC = ½∠AOC（角平分线定义）<br>∵ ∠AOC = 80°，<br>∴ ∠BOC = 40°（等量代换）</span>
        </div>
      </details>
      <details class="acc-item">
        <summary>（2）∠AOB = 40°，∠DOE = 30°，求 ∠BOD</summary>
        <div class="acc-body">
          <p><b>先由平分线把已知角翻倍，再把两段相加。</b></p>
          <span class="work">∵ OB 平分 ∠AOC，∠AOB = 40°，<br>∴ ∠BOC = ∠AOB = 40°（角平分线定义）<br>∵ OD 平分 ∠COE，∠DOE = 30°，<br>∴ ∠COD = ∠DOE = 30°（角平分线定义）<br>∴ ∠BOD = ∠BOC + ∠COD = 40° + 30° = 70°（角的和差）</span>
        </div>
      </details>
      <details class="acc-item">
        <summary>（3）∠AOE = 140°，∠COD = 30°，求 ∠AOB</summary>
        <div class="acc-body">
          <p><b>这一问反过来：先由平分线把 ∠COE 翻倍，再减。</b></p>
          <span class="work">∵ OD 平分 ∠COE，∠COD = 30°，<br>∴ ∠COE = 2∠COD = 60°（角平分线定义）<br>∴ ∠AOC = ∠AOE − ∠COE = 140° − 60° = 80°（角的和差）<br>∵ OB 平分 ∠AOC，<br>∴ ∠AOB = ½∠AOC = 40°（角平分线定义）</span>
        </div>
      </details>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>平分线漏「在角内」</h3><p>两角相等只是条件之一，OC 还必须在 ∠AOB 内部，否则可能是外角的情况。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>度分秒按十进制</h3><p>1° = 60′。53°17′ 减的时候要借 1° 当 60′，不能借 100。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>和差方向反了</h3><p>OC 在 ∠AOB 内部时，∠AOC = ∠AOB − ∠BOC；加还是减，看图不如看条件。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>凭图臆断</h3><p>「由图可知」不是依据。角的位置关系要由题目条件推出。</p></div>
    </div>
  </section>

  <section id="s09">
    <div class="sec-head"><span class="sec-no">09</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一条主线：<b>比较 → 和差 → 平分线 → 度分秒</b>。角平分线正用直接写，反用必须补「在角内」。度分秒满 60 进 1，不够减借 1 当 60。
      <p class="transfer"><b>最容易丢分的地方：</b>平分线漏条件；度分秒按十进制；和差方向反；用「由图可知」代替依据。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        本章固定 1 道选择 3 分，不考独立证明大题；但角平分线的写法会直接用于八上全等、九上圆。<br>
        2023 第 7 题（3 分）：尺规作 ∠MAN 的平分线，判断结论 → 依据就是本节的定义。<br>
        2024 第 3 题（3 分）：正五边形求角 → 角度加减。<br>
        2025 第 13 题（3 分）：正十二面体 ∠α = 36° → 周角 360° 减去三个 108°。
      </div>
      <p class="transfer"><b>命题落点：</b>本节追的是<b>过程分与工具熟练度</b>。八年级写「∵ OC 平分 ∠AOB ∴ ∠AOC = ∠BOC」这一行，几乎每道几何题都要用。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">10</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 已知 OC 平分 ∠AOB，∠AOB = 80°，则 ∠AOC =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 80°</button>
          <button type="button" data-ok="1">B. 40°</button>
          <button type="button" data-ok="0">C. 160°</button>
          <button type="button" data-ok="0">D. 20°</button>
        </div>
        <div class="q__fb"><b>解析：</b>∵ OC 平分 ∠AOB，∴ ∠AOC = ½∠AOB = 40°。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知 ∠AOC = ∠BOC，下列判断正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. OC 一定平分 ∠AOB</button>
          <button type="button" data-ok="1">B. 若 OC 在 ∠AOB 内部，则 OC 平分 ∠AOB</button>
          <button type="button" data-ok="0">C. OC 一定在 ∠AOB 外部</button>
          <button type="button" data-ok="0">D. ∠AOB = 2∠AOC 一定成立</button>
        </div>
        <div class="q__fb"><b>解析：</b>反用角平分线定义必须补「OC 在 ∠AOB 内部」。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 180° − 53°17′ =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 127°17′</button>
          <button type="button" data-ok="1">B. 126°43′</button>
          <button type="button" data-ok="0">C. 126°83′</button>
          <button type="button" data-ok="0">D. 127°43′</button>
        </div>
        <div class="q__fb"><b>解析：</b>180° = 179°60′，179°60′ − 53°17′ = 126°43′。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 21°17′ × 5 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 105°17′</button>
          <button type="button" data-ok="1">B. 106°25′</button>
          <button type="button" data-ok="0">C. 105°85′</button>
          <button type="button" data-ok="0">D. 106°85′</button>
        </div>
        <div class="q__fb"><b>解析：</b>21°17′×5 = 105°85′，85′ = 1°25′，所以是 106°25′。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. OB 平分 ∠AOC，OD 平分 ∠COE，∠AOB = 40°，∠DOE = 30°，则 ∠BOD =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 10°</button>
          <button type="button" data-ok="0">B. 35°</button>
          <button type="button" data-ok="1">C. 70°</button>
          <button type="button" data-ok="0">D. 140°</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠BOC = ∠AOB = 40°，∠COD = ∠DOE = 30°，∠BOD = 40° + 30° = 70°。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.3.2（旗舰）</h2>
  <p>2024 人教版七上第 6 章 6.3.2，教材约 2 课时。核对日期 2026-11-30。本节是「证明三件事」的主阵地之二。</p>

  <h3>本节目标</h3>
  <p>会比较角、会角的和差；理解角平分线并能正用反用；会度分秒加减乘除；能按规范写角平分线推理，并挑出四类错证。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「∠AOC = ∠BOC，OC 就一定是平分线吗？不一定。把 OC 拖到角外面，两角还是相等。少了『在角内』三个字，结论就没了。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「角平分线定义里有几个条件？」期望：从顶点出发、在角内、分成两个相等的角。</li>
    <li>「两角相等就能判定平分线吗？」期望：不能，还要在角内。</li>
    <li>「180° − 53°17′ 怎么减？」期望：借 1° 当 60′，179°60′ − 53°17′。</li>
    <li>「21°17′×5 的 85′ 怎么办？」期望：85′ = 1°25′，进位。</li>
    <li>「三角尺为什么拼不出 20°？」期望：只有 30、45、60、90，结果都是 15 的倍数。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s03" data-note="标准例：把 OC 拖到 230°，看结论怎么失效。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s06" data-note="易错例：直接进 L4，四份错证逐份挑错。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s07" data-note="挑战例：双角平分线三个小问。">挑战例</button>
  </div>
  <p id="presetNote">标准例：拖坏条件；易错例：四类错证；挑战例：双角平分线。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「两角相等就是平分线。」→ 拖到角外，两角仍相等，徽标消失。</li>
    <li>「85′ 就写 85′。」→ 满 60 要进位，85′ = 1°25′。</li>
    <li>「∠AOC 用加法还是减法？」→ 看 OC 在角内还是角外，由条件决定，不由图决定。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三列：因为 / 所以 / 依据。题单 6 题：比较、和差、平分线正用、平分线反用、度分秒、双平分线。</p>

  <h3>课后 1 题</h3>
  <p>已知 ∠AOB = 90°，OC 在 ∠AOB 内部，∠AOC = 30°，OD 平分 ∠BOC。求 ∠AOD。答：∠BOC = 60°，∠COD = 30°，∠AOD = 60°。</p>

  <h3>长春落点</h3>
  <p>2023 第 7 题考尺规作角平分线并判断结论，依据就是本节定义；2024 第 3 题、2025 第 13 题考角度计算。本章不考独立证明，但平分线写法会迁移到八上全等、九上圆。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
  .badge-live.no { background: #f6e0d8; color: var(--err); }
  .tri-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(96px, 1fr)); gap: 8px; margin-top: 10px; }
  .tri-grid button { padding: 9px 6px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 16px; cursor: pointer; min-height: 44px; }
  .tri-grid button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  function smallAngle(a, b) {
    var d = Math.abs(a - b) % 360;
    return d > 180 ? 360 - d : d;
  }
  /* 只改已有 path 的 d，绝不新建元素——避免拖动时路径累积造成频闪 */
  function setArcPath(el, cx, cy, r, a1, a2) {
    var span = ((a2 - a1) % 360 + 360) % 360;
    if (span > 180) { var t = a1; a1 = a2; a2 = t; span = 360 - span; }
    if (span < 0.3) { el.setAttribute("d", ""); return; }
    var p1 = C6.polar(cx, cy, r, a1), p2 = C6.polar(cx, cy, r, a2);
    el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (span > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1]);
  }
  function minorMid(a1, a2) {
    var span = ((a2 - a1) % 360 + 360) % 360;
    return span <= 180 ? a1 + span / 2 : a1 - (360 - span) / 2;
  }

  /* 01 比较：顶点重合、一边重合，看另一边的位置 */
  var cs = $("cmpAngleStage");
  if (cs) {
    var O = { x: 240, y: 260 }, R = 200;
    var g = C6.svg("g", {}, cs);
    var oa = C6.svg("line", { x1: O.x, y1: O.y, x2: O.x + R, y2: O.y, stroke: "#a3541f", "stroke-width": 3 }, g);
    var arcA = C6.svg("path", { fill: "none", stroke: "#a3541f", "stroke-width": 2.2 }, g);
    var arcB = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2.2 }, g);
    var rayB = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g);
    var rayC = C6.svg("line", { stroke: "#b9863c", "stroke-width": 3 }, g);
    C6.svg("circle", { cx: O.x, cy: O.y, r: 5, fill: "#83401a" }, g);
    var tO = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g); tO.textContent = "O";
    var tA = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g); tA.textContent = "A";
    var tB = C6.svg("text", { "font-size": 15, fill: "#a3541f" }, g); tB.textContent = "B";
    var tC = C6.svg("text", { "font-size": 15, fill: "#b9863c" }, g); tC.textContent = "C";
    var tAlpha = C6.svg("text", { "font-size": 14, fill: "#a3541f", "font-weight": 600 }, g);
    var tBeta = C6.svg("text", { "font-size": 14, fill: "#b9863c", "font-weight": 600 }, g);
    function updCmp() {
      var a = Number($("a1Slider").value), b = Number($("a2Slider").value);
      $("a1Val").textContent = a + "°";
      $("a2Val").textContent = b + "°";
      var pa = C6.polar(O.x, O.y, R, a), pb = C6.polar(O.x, O.y, R, b);
      var la = C6.polar(O.x, O.y, R + 14, a), lb = C6.polar(O.x, O.y, R + 14, b);
      rayB.setAttribute("x1", O.x); rayB.setAttribute("y1", O.y); rayB.setAttribute("x2", pa[0]); rayB.setAttribute("y2", pa[1]);
      rayC.setAttribute("x1", O.x); rayC.setAttribute("y1", O.y); rayC.setAttribute("x2", pb[0]); rayC.setAttribute("y2", pb[1]);
      tB.setAttribute("x", la[0] - 5); tB.setAttribute("y", la[1] + 4);
      tC.setAttribute("x", lb[0] - 5); tC.setAttribute("y", lb[1] + 4);
      tA.setAttribute("x", O.x + R + 8); tA.setAttribute("y", O.y + 5);
      tO.setAttribute("x", O.x - 6); tO.setAttribute("y", O.y + 24);
      setArcPath(arcA, O.x, O.y, 58, 0, a);
      setArcPath(arcB, O.x, O.y, 84, 0, b);
      var ma = C6.polar(O.x, O.y, 80, Math.max(12, minorMid(0, a)));
      var mb = C6.polar(O.x, O.y, 104, Math.max(12, minorMid(0, b)));
      tAlpha.setAttribute("x", ma[0] - 20); tAlpha.setAttribute("y", ma[1] + 4);
      tAlpha.textContent = "∠α=" + a + "°";
      tBeta.setAttribute("x", mb[0] - 20); tBeta.setAttribute("y", mb[1] + 4);
      tBeta.textContent = "∠β=" + b + "°";
      var sign = a < b ? "&lt;" : (a > b ? "&gt;" : "=");
      $("cmpAngleReadout").innerHTML = "∠α = " + a + "°，∠β = " + b + "°，∠α " + sign + " ∠β<small>" +
        (a === b ? "两角相等，叠合时另一边完全重合" : "叠合法：顶点 O 与边 OA 重合，看 OB、OC 落在哪里") + "</small>";
    }
    $("a1Slider").addEventListener("input", updCmp);
    $("a2Slider").addEventListener("input", updCmp);
    updCmp();
  }

  /* 02 和差 */
  var ss = $("sumAngleStage");
  if (ss) {
    var O2 = { x: 240, y: 260 }, R2 = 200;
    var g2 = C6.svg("g", {}, ss);
    var sectorA = C6.svg("path", { fill: "#f3dfc0", "fill-opacity": .55, stroke: "#b9863c", "stroke-width": 1.4 }, g2);
    var sectorB = C6.svg("path", { fill: "#e8d3ae", "fill-opacity": .7, stroke: "#8a6d45", "stroke-width": 1.4 }, g2);
    var r1 = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g2);
    var r2 = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g2);
    var r3 = C6.svg("line", { stroke: "#a33b24", "stroke-width": 3 }, g2);
    C6.svg("circle", { cx: O2.x, cy: O2.y, r: 5, fill: "#83401a" }, g2);
    var sO = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g2); sO.textContent = "O";
    var sA = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g2); sA.textContent = "A";
    var sB = C6.svg("text", { "font-size": 15, fill: "#a3541f", "font-weight": 600 }, g2); sB.textContent = "B";
    var sC = C6.svg("text", { "font-size": 15, fill: "#a33b24", "font-weight": 600 }, g2); sC.textContent = "C";
    var sLB = C6.svg("text", { "font-size": 13, fill: "#83401a", "font-weight": 600 }, g2);
    var sLC = C6.svg("text", { "font-size": 13, fill: "#5f5443", "font-weight": 600 }, g2);
    function sector(el, r, a1, a2) {
      var p1 = C6.polar(O2.x, O2.y, r, a1), p2 = C6.polar(O2.x, O2.y, r, a2);
      el.setAttribute("d", "M" + O2.x + " " + O2.y + " L" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 0 0 " + p2[0] + " " + p2[1] + " Z");
    }
    function updSum() {
      var b = Number($("b1Slider").value), c = Number($("b2Slider").value);
      $("b1Val").textContent = b + "°";
      $("b2Val").textContent = c + "°";
      var p1 = C6.polar(O2.x, O2.y, R2, 0), p2 = C6.polar(O2.x, O2.y, R2, b), p3 = C6.polar(O2.x, O2.y, R2, b + c);
      var l1 = C6.polar(O2.x, O2.y, R2 + 14, 0), l2 = C6.polar(O2.x, O2.y, R2 + 14, b), l3 = C6.polar(O2.x, O2.y, R2 + 14, b + c);
      [[r1, p1], [r2, p2], [r3, p3]].forEach(function (pair) {
        pair[0].setAttribute("x1", O2.x); pair[0].setAttribute("y1", O2.y);
        pair[0].setAttribute("x2", pair[1][0]); pair[0].setAttribute("y2", pair[1][1]);
      });
      sA.setAttribute("x", l1[0] + 6); sA.setAttribute("y", l1[1] + 5);
      sB.setAttribute("x", l2[0] - 5); sB.setAttribute("y", l2[1] + 4);
      sC.setAttribute("x", l3[0] - 5); sC.setAttribute("y", l3[1] + 4);
      sO.setAttribute("x", O2.x - 6); sO.setAttribute("y", O2.y + 24);
      sector(sectorA, 76, 0, b);
      sector(sectorB, 76, b, b + c);
      var mB = C6.polar(O2.x, O2.y, 98, b / 2);
      var mC = C6.polar(O2.x, O2.y, 112, b + c / 2);
      sLB.setAttribute("x", mB[0] - 34); sLB.setAttribute("y", mB[1] + 4);
      sLB.textContent = "∠AOB=" + b + "°";
      sLC.setAttribute("x", mC[0] - 34); sLC.setAttribute("y", mC[1] + 4);
      sLC.textContent = "∠BOC=" + c + "°";
      $("sumAngleReadout").innerHTML = "∠AOC = ∠AOB + ∠BOC = " + b + "° + " + c + "° = " + (b + c) + "°<small>反过来：∠AOB = ∠AOC − ∠BOC</small>";
    }
    $("b1Slider").addEventListener("input", updSum);
    $("b2Slider").addEventListener("input", updSum);
    updSum();
  }

  /* 03 角平分线：弧只在初始化时建一次，拖动时只改 d */
  var bs = $("bisectStage");
  if (bs) {
    var O3 = { x: 240, y: 270 }, R3 = 215, AOB = 100;
    var g3 = C6.svg("g", {}, bs);
    C6.svg("line", { x1: O3.x, y1: O3.y, x2: O3.x + R3, y2: O3.y, stroke: "#a3541f", "stroke-width": 3 }, g3);
    var obRay = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g3);
    var pB = C6.polar(O3.x, O3.y, R3, AOB);
    obRay.setAttribute("x1", O3.x); obRay.setAttribute("y1", O3.y);
    obRay.setAttribute("x2", pB[0]); obRay.setAttribute("y2", pB[1]);
    C6.svg("text", { x: O3.x + R3 - 6, y: O3.y - 8, "font-size": 15, fill: "#83401a" }, g3).textContent = "A";
    C6.svg("text", { x: pB[0] - 4, y: pB[1] - 8, "font-size": 15, fill: "#83401a" }, g3).textContent = "B";
    var arcAOC = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2.6 }, g3);
    var arcBOC = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2.6 }, g3);
    var valAOC = C6.svg("text", { "font-size": 12, fill: "#83401a" }, g3);
    var valBOC = C6.svg("text", { "font-size": 12, fill: "#83401a" }, g3);
    var ocRay = C6.svg("line", { stroke: "#a33b24", "stroke-width": 3 }, g3);
    var tC = C6.svg("text", { "font-size": 15, fill: "#a33b24" }, g3); tC.textContent = "C";
    C6.svg("circle", { cx: O3.x, cy: O3.y, r: 5, fill: "#83401a" }, g3);
    C6.svg("text", { x: O3.x - 4, y: O3.y + 24, "font-size": 15, fill: "#83401a" }, g3).textContent = "O";
    function putLabel(el, text, deg, r) {
      var p = C6.polar(O3.x, O3.y, r, deg);
      el.setAttribute("x", C6.clamp(p[0], 14, 396));
      el.setAttribute("y", C6.clamp(p[1], 22, 302));
      el.textContent = text;
    }
    function updBisect() {
      var c = Number($("ocSlider").value);
      $("ocVal").textContent = c + "°";
      var p = C6.polar(O3.x, O3.y, R3, c);
      ocRay.setAttribute("x1", O3.x); ocRay.setAttribute("y1", O3.y);
      ocRay.setAttribute("x2", p[0]); ocRay.setAttribute("y2", p[1]);
      tC.setAttribute("x", C6.clamp(p[0] + 6, 10, 464)); tC.setAttribute("y", C6.clamp(p[1] - 6, 16, 300));
      var a1 = smallAngle(0, c), a2 = smallAngle(AOB, c);
      var inside = c > 0.5 && c < AOB - 0.5;
      var equal = Math.abs(a1 - a2) < 0.6 && a1 > 0.5;
      setArcPath(arcAOC, O3.x, O3.y, 66, 0, c);
      setArcPath(arcBOC, O3.x, O3.y, 92, AOB, c);
      if (a1 > 0.5) putLabel(valAOC, "∠AOC=" + fmt(a1) + "°", minorMid(0, c), 82);
      else valAOC.textContent = "";
      if (a2 > 0.5) putLabel(valBOC, "∠BOC=" + fmt(a2) + "°", minorMid(AOB, c), 108);
      else valBOC.textContent = "";
      var badge;
      if (equal && inside) badge = '<span class="badge-live yes">OC 平分 ∠AOB</span>';
      else if (equal) badge = '<span class="badge-live no">两角相等，但 OC 不在 ∠AOB 内部，不是平分线</span>';
      else badge = '<span class="badge-live no">两角不相等，不是平分线</span>';
      $("bisectReadout").classList.toggle("is-bad", !(equal && inside));
      $("bisectReadout").innerHTML = "∠AOC = " + fmt(a1) + "°，∠BOC = " + fmt(a2) + "°，" + (inside ? "OC 在 ∠AOB 内部" : "OC 不在 ∠AOB 内部") +
        "<small>" + badge + "</small>";
    }
    $("ocSlider").addEventListener("input", updBisect);
    updBisect();
  }

  /* 04 度分秒 */
  var CALC = {
    sub: {
      steps: ["180° 不够减 53°17′，先借 1° 化成 60′：180° = 179°60′", "179°60′ − 53°17′", "度减度：179 − 53 = 126；分减分：60 − 17 = 43", "∠BOC = 126°43′"],
      text: "∠BOC = 180° − 53°17′ = 126°43′",
      small: "借 1° 当 60′：179°60′ − 53°17′"
    },
    mul: {
      steps: ["21°17′ × 5", "度：21 × 5 = 105；分：17 × 5 = 85", "85′ 满 60，进 1° 余 25′：105° + 1°25′", "= 106°25′"],
      text: "21°17′ × 5 = 106°25′",
      small: "105°85′ → 106°25′"
    },
    div: {
      steps: ["180° ÷ 11 = 16° 余 4°", "4° 化成 240′，240′ ÷ 11 = 21′ 余 9′", "9′ 化成 540″，540″ ÷ 11 ≈ 49″", "≈ 16°21′49″（约 16°22′）"],
      text: "180° ÷ 11 ≈ 16°22′",
      small: "余下的度化成分，余下的分化成秒，继续除"
    },
    div7: {
      steps: ["360° ÷ 7 = 51° 余 3°", "3° 化成 180′，180′ ÷ 7 = 25′ 余 5′", "5′ 化成 300″，300″ ÷ 7 ≈ 43″", "≈ 51°25′43″（约 51°26′）"],
      text: "360° ÷ 7 ≈ 51°26′",
      small: "余数逐级化成 60 倍的单位再除"
    }
  };
  function showCalc(k) {
    var c = CALC[k];
    var html = "";
    c.steps.forEach(function (s, i) { html += "<span" + (i === c.steps.length - 1 ? ' style="color:#83401a"' : "") + ">" + (i + 1) + ". " + s + "</span>"; });
    $("calcSteps").innerHTML = html;
    $("calcReadout").innerHTML = c.text + "<small>" + c.small + "</small>";
  }
  if ($("calcBtns")) {
    document.querySelectorAll("#calcBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        document.querySelectorAll("#calcBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        showCalc(b.getAttribute("data-calc"));
      });
    });
    showCalc("sub");
  }

  /* 05 三角尺 */
  var TRI = {
    "15": "15° = 45° − 30°",
    "75": "75° = 45° + 30°",
    "105": "105° = 60° + 45°",
    "120": "120° = 90° + 30°",
    "135": "135° = 90° + 45°",
    "150": "150° = 90° + 60°",
    "165": "165° = 90° + 45° + 30°，或 180° − 15°"
  };
  var triStage = $("triStage");
  if (triStage) {
    var grid = document.createElement("div");
    grid.className = "tri-grid";
    ["15", "75", "105", "120", "135", "150", "165"].forEach(function (k, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("data-tri", k);
      b.textContent = k + "°";
      if (i === 0) b.classList.add("is-on");
      b.addEventListener("click", function () {
        grid.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        $("triReadout").innerHTML = TRI[k] + "<small>三角尺能拼出的角，都是 15° 的倍数</small>";
        drawTri(k === "15" ? 30 : Number(k));
      });
      grid.appendChild(b);
    });
    triStage.appendChild(grid);
    var triSvg = C6.svg("svg", { viewBox: "0 0 480 220", style: "display:block;width:100%;height:auto;margin-top:8px" }, triStage);
    function drawTri(ang) {
      triSvg.innerHTML = "";
      var ox = 70, oy = 180, r = 140;
      C6.svg("line", { x1: ox, y1: oy, x2: ox + r, y2: oy, stroke: "#a3541f", "stroke-width": 3 }, triSvg);
      var p = C6.polar(ox, oy, r, ang);
      C6.svg("line", { x1: ox, y1: oy, x2: p[0], y2: p[1], stroke: "#a3541f", "stroke-width": 3 }, triSvg);
      var q = C6.polar(ox, oy, 60, ang / 2);
      C6.svg("text", { x: q[0], y: q[1] + 4, "font-size": 14, fill: "#a33b24" }, triSvg).textContent = ang + "°";
      C6.svg("circle", { cx: ox, cy: oy, r: 5, fill: "#83401a" }, triSvg);
      C6.svg("text", { x: 70, y: 205, "font-size": 12, fill: "#96886f" }, triSvg).textContent = "示意：两把三角尺拼出的目标角";
    }
    drawTri(30);
  }
})();
"""
