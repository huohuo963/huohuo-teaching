# -*- coding: utf-8 -*-
"""6.3.3 余角和补角"""

TITLE = "余角和补角"
SUBTITLE = "互余、互补是两个角之间的关系，与位置无关；「同角（等角）的余角相等」有前提，条件一破，结论就没了。"

GOAL = "本节追四件事：理解互余、互补；掌握同角（等角）的余角、补角相等；会用方位角表示方向；能在「条件破坏」中说出性质成立的前提。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>互余与互补：和为 90° 与 180°</h2></div>
    <p class="sec-sub">拖动滑块改变 ∠1，看它的余角、补角怎么变；超过 90° 时余角就没了。</p>
    <div class="card">
      <div class="grid2">
        <div class="stage" style="margin-top:0"><svg id="rightStage" viewBox="0 0 260 220" role="img" aria-label="余角"></svg></div>
        <div class="stage" style="margin-top:0"><svg id="straightStage" viewBox="0 0 260 220" role="img" aria-label="补角"></svg></div>
      </div>
      <div class="slider-row">
        <label for="oneSlider">∠1</label>
        <input id="oneSlider" type="range" min="0" max="180" step="1" value="35">
        <span class="slider-val" id="oneVal">35°</span>
      </div>
      <div class="readout" id="oneReadout">∠1 = 35°，它的余角是 55°，补角是 145°<small>∠1 + 余角 = 90°，∠1 + 补角 = 180°</small></div>
      <p class="note"><b>只有锐角有余角：</b>∠1 ≥ 90° 时，90° − ∠1 ≤ 0，不存在一个正的角与它互余。补角则只要 ∠1 &lt; 180° 就存在。</p>
      <p class="note"><b>与位置无关：</b>互余、互补只看两个角的<b>度数之和</b>，两个角可以不相邻，甚至不在同一张图上。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>几何语言：正用与反用</h2></div>
    <p class="sec-sub">互余、互补的定义可以正着用，也可以反着用。两种方向都要会写。</p>
    <div class="card">
      <table class="mirror">
        <tr><th>方向</th><th>互余</th><th>互补</th></tr>
        <tr><td>定义 → 数量（正用）</td><td>∵ ∠1 与 ∠2 互余 ∴ ∠1 + ∠2 = 90°</td><td>∵ ∠1 与 ∠2 互补 ∴ ∠1 + ∠2 = 180°</td></tr>
        <tr><td>数量 → 定义（反用）</td><td>∵ ∠1 + ∠2 = 90° ∴ ∠1 与 ∠2 互余</td><td>∵ ∠1 + ∠2 = 180° ∴ ∠1 与 ∠2 互补</td></tr>
        <tr><td>求另一个角</td><td>∠2 = 90° − ∠1</td><td>∠2 = 180° − ∠1</td></tr>
      </table>
      <p class="note"><b>注意：</b>「互余」是两个角之间的关系，不能说「三个角互余」，也不能说「∠1 是余角」而不说它和谁互余。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>同角（等角）的余角相等：把条件拖坏</h2></div>
    <p class="sec-sub">∠2 是 ∠1 的余角，∠3 是 ∠4 的余角。拖两个滑块，看什么时候 ∠2 与 ∠3 相等。</p>
    <div class="card">
      <div class="stage"><svg id="equalStage" viewBox="0 0 480 240" role="img" aria-label="同角或等角的余角相等"></svg></div>
      <div class="slider-row">
        <label for="one2Slider">∠1</label>
        <input id="one2Slider" type="range" min="5" max="85" step="1" value="30">
        <span class="slider-val" id="one2Val">30°</span>
      </div>
      <div class="slider-row">
        <label for="fourSlider">∠4</label>
        <input id="fourSlider" type="range" min="5" max="85" step="1" value="30">
        <span class="slider-val" id="fourVal">30°</span>
      </div>
      <div class="readout" id="equalReadout">∠1 = ∠4 = 30°，所以 ∠2 = ∠3 = 60°<small>同角（等角）的余角相等</small></div>
      <p class="note"><b>性质的条件是「同角或等角」：</b>∠1 与 ∠4 不相等时，它们的余角也不相等。所以写「同角的余角相等」之前，必须先说明这两个角相等（或是同一个角）。</p>
      <p class="note"><b>补角同理：</b>同角（等角）的补角相等，只是把 90° 换成 180°。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>方位角：以正北或正南为基准</h2></div>
    <p class="sec-sub">拖动指针，读方位角；点「反过来」看反方向怎么说。</p>
    <div class="card">
      <div class="grid2">
        <div class="stage" style="margin-top:0"><svg id="compassStage" viewBox="0 0 320 320" role="img" aria-label="方位角罗盘"></svg></div>
        <div>
          <div class="readout" id="compassReadout">北偏东 30°<small>以正北方向为始边，向东偏 30°</small></div>
          <div class="slider-row" style="margin-top:8px">
            <label for="bearing">方向</label>
            <input id="bearing" type="range" min="0" max="359" step="1" value="30" style="flex:1 1 120px">
          </div>
          <div class="blankwrap">
            <button class="btn" type="button" id="reverseBtn">反过来：乙在甲的什么方向</button>
          </div>
          <p class="note" id="reverseNote"></p>
        </div>
      </div>
      <p class="note"><b>读法：</b>方位角以正北或正南为基准，先说南北，再说偏东偏西，角度在 0°–90° 之间。「北偏东 30°」不是「东偏北 60°」。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">余补角这一节，正好用教材例 1 把三件事走一遍。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>「互余」在图上怎么画？</b>两个角挨在一起、合起来是直角时，在合角处画一个直角符号；两个角分开时，只能靠标注度数或写「∠1 + ∠2 = 90°」。</p>
          <p class="qline mt">1. 图上 ∠AOC 与 ∠BOC 相邻，合起来是一个平角，OD、OE 分别平分它们。要标「∠COD 与 ∠COE 互余」，最合适的标记是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">在 ∠DOE 处画直角符号，并标 ∠COD = ∠AOD、∠COE = ∠BOE</button>
            <button type="button" data-ok="0">只在 ∠COD 上画一段弧</button>
            <button type="button" data-ok="0">什么也不画，凭图看</button>
            <div class="pick__fb" data-fb="互余要靠「合起来 90°」体现，直角符号最直接；两对相等的角用等角弧线标出。">互余要靠「合起来 90°」体现，直角符号最直接；两对相等的角用等角弧线标出。</div>
          </div>
          <p class="qline mt">2. 图上标了「∠1 与 ∠2 互余」，能直接得到的信息是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">∠1 + ∠2 = 90°</button>
            <button type="button" data-ok="0">∠1 与 ∠2 一定相邻</button>
            <button type="button" data-ok="0">∠1 = ∠2 = 45°</button>
            <div class="pick__fb" data-fb="互余只说明和为 90°，与位置无关，也不要求两角相等。">互余只说明和为 90°，与位置无关，也不要求两角相等。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>例 1 的逻辑链，每一步只做一件事。</b></p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">点 A、O、B 在同一条直线上</div><div data-l="所以">∠AOC + ∠BOC = 180°</div><div data-l="依据">平角定义</div></div>
            <div class="proof__row"><div data-l="因为">OD 平分 ∠AOC，OE 平分 ∠BOC</div><div data-l="所以">∠COD = ½∠AOC，∠COE = ½∠BOC</div><div data-l="依据">角平分线定义</div></div>
            <div class="proof__row"><div data-l="因为">两式相加，提出 ½</div><div data-l="所以">∠COD + ∠COE = ½×180° = 90°</div><div data-l="依据">等式性质</div></div>
            <div class="proof__row"><div data-l="因为">∠COD + ∠COE = 90°</div><div data-l="所以">∠COD 与 ∠COE 互余</div><div data-l="依据">互余的定义</div></div>
          </div>
          <table class="mirror">
            <tr><th>性质</th><th>写法</th><th>前提</th></tr>
            <tr><td>同角的余角相等</td><td>∵ ∠1 与 ∠2 互余，∠1 与 ∠3 互余 ∴ ∠2 = ∠3</td><td>两个余角属于<b>同一个角</b></td></tr>
            <tr><td>等角的余角相等</td><td>∵ ∠1 = ∠4，∠2 是 ∠1 的余角，∠3 是 ∠4 的余角 ∴ ∠2 = ∠3</td><td>两个角<b>相等</b></td></tr>
          </table>
          <p class="note">第 4 行是「定义反用」：由 90° 回到互余。方向和前三行相反，但同样是合法的推理。</p>
        </div>

        <div class="ladder__panel" data-lpanel="w">
          <p><b>统一格式：因为……所以……（依据）。</b>四层。</p>
          <div class="ladder" data-ladder>
            <div class="ladder__tabs">
              <button class="ladder__tab is-on" type="button" data-ltab="1">L1 填依据</button>
              <button class="ladder__tab" type="button" data-ltab="2">L2 补中间步</button>
              <button class="ladder__tab" type="button" data-ltab="3">L3 独立写</button>
              <button class="ladder__tab" type="button" data-ltab="4">L4 挑错</button>
            </div>

            <div class="ladder__panel is-on" data-lpanel="1">
              <p>已知 ∠1 与 ∠2 互余，∠1 = 35°，求 ∠2。</p>
              <p class="qline mt">
                ∵ ∠1 与 ∠2 互余，<br>
                ∴ ∠1 + ∠2 = 90°（
                <select class="blank" data-ans="互余的定义">
                  <option value="">依据</option>
                  <option value="互余的定义">互余的定义</option>
                  <option value="互补的定义">互补的定义</option>
                  <option value="同角的余角相等">同角的余角相等</option>
                </select>）。<br>
                又 ∵ ∠1 = 35°，<br>
                ∴ ∠2 = 90° − 35° = 55°（
                <select class="blank" data-ans="等式性质">
                  <option value="">依据</option>
                  <option value="等式性质">等式性质</option>
                  <option value="互余的定义">互余的定义</option>
                  <option value="平角定义">平角定义</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠1 与 ∠2 互余，∠1 与 ∠3 互余。求证 ∠2 = ∠3。补中间一步。</p>
              <p class="qline mt">∵ ∠1 与 ∠2 互余，∴ ∠2 = 90° − ∠1（互余的定义）。<br>∵ ∠1 与 ∠3 互余，∴ ∠3 = 90° − ∠1（互余的定义）。<br>（ ？ ）<br>∴ ∠2 = ∠3。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠2 = ∠3（同角的余角相等）</button>
                <button type="button" data-ok="0">∴ ∠2 + ∠3 = 180°（互补的定义）</button>
                <button type="button" data-ok="0">∴ ∠2 = ∠3（等角的补角相等）</button>
                <div class="pick__fb" data-fb="∠2 与 ∠3 都是同一个角 ∠1 的余角，用「同角的余角相等」。">∠2 与 ∠3 都是同一个角 ∠1 的余角，用「同角的余角相等」。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>教材例 1：点 A、O、B 在同一条直线上，射线 OD、OE 分别平分 ∠AOC 和 ∠BOC。请写出「∠COD 与 ∠COE 互余」的完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="因为|所以|平分线|平角|90|互余" data-labels="因为|所以|角平分线（依据）|平角（依据）|90°|互余（结论）">自检：我缺了哪一行</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ 点 A、O、B 在同一条直线上，<br>
                ∴ ∠AOC + ∠BOC = 180°（平角定义）。<br>
                ∵ OD 平分 ∠AOC，OE 平分 ∠BOC，<br>
                ∴ ∠COD = ½∠AOC，∠COE = ½∠BOC（角平分线定义）。<br>
                ∴ ∠COD + ∠COE = ½∠AOC + ½∠BOC = ½(∠AOC + ∠BOC) = ½×180° = 90°（等式性质）。<br>
                ∴ ∠COD 与 ∠COE 互余（互余的定义）。
              </div>
              <p class="note"><b>之后再补三对：</b>由 ∠AOD = ∠COD、∠BOE = ∠COE，可再得 (∠AOD, ∠BOE)、(∠AOD, ∠COE)、(∠COD, ∠BOE) 三对互余。</p>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <p>四份过程各错一处，错因只在四类里：<b>循环论证、判定当性质、条件没用全、凭图臆断</b>。</p>

              <div class="wrongproof">
                <div class="wp-t">错证 1</div>
                <div class="wp-b">已知 ∠1 与 ∠2 互余，∠1 = 35°，求 ∠2。<br>∵ ∠2 = 55°，∴ ∠1 + ∠2 = 35° + 55° = 90°。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="1">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="先把要证的 ∠2 = 55° 当成已知，再回头验证和是 90°，等于自己证自己。">先把要证的 ∠2 = 55° 当成已知，再回头验证和是 90°，等于自己证自己。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 2</div>
                <div class="wp-b">已知 ∠1 与 ∠2 互余。<br>∵ ∠1 与 ∠2 互余，∴ ∠1 + ∠2 = 180°。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="1">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="互余对应 90°，互补才对应 180°。把互余的性质写成互补，属于定义用错。">互余对应 90°，互补才对应 180°。把互余的性质写成互补，属于定义用错。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 3</div>
                <div class="wp-b">已知 ∠1 与 ∠2 互余，∠1 与 ∠3 互余，∠1 = 40°。求证 ∠2 = ∠3。<br>∵ ∠1 与 ∠2 互余，∴ ∠2 = 90° − 40° = 50°，∴ ∠2 = ∠3。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="1">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="完全没用到「∠1 与 ∠3 互余」这个条件，就断言 ∠2 = ∠3。应先算 ∠3 = 50°，再下结论。">完全没用到「∠1 与 ∠3 互余」这个条件，就断言 ∠2 = ∠3。应先算 ∠3 = 50°，再下结论。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 4</div>
                <div class="wp-b">已知点 A、O、B 在同一条直线上，OD 平分 ∠AOC。<br>由图可知 ∠AOD = ∠COD，所以 ∠AOD 与 ∠COD 互余。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="1">凭图臆断</button>
                  <div class="pick__fb" data-fb="「由图可知」不是依据；而且 ∠AOD 与 ∠COD 是相等的两个角，并不互余。">「由图可知」不是依据；而且 ∠AOD 与 ∠COD 是相等的两个角，并不互余。</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>教材例 1：四对互余角怎么找全</h2></div>
    <p class="sec-sub">先证最核心的一对，再用「等角代换」把另外三对找出来。点按钮逐步展开。</p>
    <div class="card">
      <div class="stage"><svg id="exStage" viewBox="0 0 480 240" role="img" aria-label="教材例1"></svg></div>
      <div class="blankwrap">
        <button class="btn" type="button" data-ex="1">第 1 步</button>
        <button class="btn" type="button" data-ex="2">第 2 步</button>
        <button class="btn" type="button" data-ex="3">第 3 步</button>
        <button class="btn" type="button" data-ex="4">找全四对</button>
      </div>
      <div class="readout" id="exReadout">点「第 1 步」开始<small>每一步都会在图上标出对应的角</small></div>
      <p class="note"><b>找全的方法：</b>先证一对（∠COD 与 ∠COE），再利用 ∠AOD = ∠COD、∠BOE = ∠COE 做等角代换，把「一半」换成「另一半」，四对就齐了。</p>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>说「三个角互余」</h3><p>互余、互补都是<b>两个角</b>之间的关系，三个角的和是 90° 也不叫互余。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>说钝角有余角</h3><p>只有锐角有余角；直角、钝角都没有余角，但都有补角（小于 180° 时）。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>互余互补弄反</h3><p>互余是 90°，互补是 180°。写依据前先确认是哪一个。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>方位角基准错</h3><p>方位角以<b>正北或正南</b>为基准，写成「东偏北」就不规范。</p></div>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>互余 90°、互补 180°，都只关度数不关位置</b>；<b>同角（等角）的余角相等，前提是「同角或等角」</b>。方位角以正北、正南为基准。
      <p class="transfer"><b>最容易丢分的地方：</b>三个角互余；钝角有余角；互余互补弄反；方位角基准写错。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2023 第 4 题（3 分）：多面体展开图，已知底面是③，问上面是哪个面 → 考<b>相对面</b>，与本章空间观念同源。<br>
        2024 第 2 题（3 分）：四角亭航拍图判断图③ → <b>俯视图</b>。<br>
        2025 第 13 题（3 分）：正十二面体展开图，求 ∠α → <b>36°</b>（360°−3×108°），是角度计算与空间想象的结合。
      </div>
      <p class="transfer"><b>命题落点：</b>本章固定 1 道选择 3 分，偶尔 1 道填空 3 分，不考独立证明。但余补角的推理格式会在八上全等、九上圆里反复出现。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">09</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 一个角是 35°，它的余角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 35°</button>
          <button type="button" data-ok="1">B. 55°</button>
          <button type="button" data-ok="0">C. 145°</button>
          <button type="button" data-ok="0">D. 65°</button>
        </div>
        <div class="q__fb"><b>解析：</b>90° − 35° = 55°。145° 是它的补角。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 一个角是 120°，它的补角是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 60°</button>
          <button type="button" data-ok="0">B. 30°</button>
          <button type="button" data-ok="0">C. 240°</button>
          <button type="button" data-ok="0">D. 不存在</button>
        </div>
        <div class="q__fb"><b>解析：</b>180° − 120° = 60°。注意 120° 是钝角，<b>没有余角</b>，但有补角。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列结论一定正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 三个角的和是 90°，这三个角互余</button>
          <button type="button" data-ok="1">B. 同角的余角相等</button>
          <button type="button" data-ok="0">C. 钝角也有余角</button>
          <button type="button" data-ok="0">D. 互余的两个角一定相邻</button>
        </div>
        <div class="q__fb"><b>解析：</b>互余只关两个角；钝角没有余角；互余与位置无关。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 甲在乙的北偏东 30° 方向，则乙在甲的（　）方向</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 北偏西 30°</button>
          <button type="button" data-ok="0">B. 南偏东 30°</button>
          <button type="button" data-ok="1">C. 南偏西 30°</button>
          <button type="button" data-ok="0">D. 东偏北 60°</button>
        </div>
        <div class="q__fb"><b>解析：</b>方向反过来，南北互换、东西互换，角度不变：南偏西 30°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 点 A、O、B 在同一条直线上，OD 平分 ∠AOC，OE 平分 ∠BOC，则 ∠DOE =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 45°</button>
          <button type="button" data-ok="1">B. 90°</button>
          <button type="button" data-ok="0">C. 180°</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠AOC + ∠BOC = 180°，∠DOE = ½∠AOC + ½∠BOC = 90°。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.3.3</h2>
  <p>2024 人教版七上第 6 章 6.3.3，教材约 2 课时（余角补角、方位角）。核对日期 2026-11-30。本节是「证明三件事」的主阵地之三。</p>

  <h3>本节目标</h3>
  <p>理解互余、互补；掌握同角（等角）的余角、补角相等；会用方位角表示方向；能说出性质成立的前提条件。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「∠1 与 ∠2 互余，∠1 与 ∠3 也互余，∠2 和 ∠3 什么关系？相等。为什么？因为它们都是 ∠1 的余角。这句话有个前提：必须是同一个角，或者相等的两个角。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「互余的两个角一定要挨在一起吗？」期望：不用，只看度数和。</li>
    <li>「钝角有余角吗？」期望：没有；有余角的前提是和为 90°。</li>
    <li>「三个角的和是 90°，能说互余吗？」期望：不能，互余是两个角之间。</li>
    <li>「同角的余角为什么相等？」期望：都等于 90° 减去同一个角。</li>
    <li>「北偏东 30° 的反方向怎么说？」期望：南偏西 30°。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s03" data-note="标准例：拖 ∠4 离开 ∠1，看余角还相等吗。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s05" data-note="易错例：直接进 L4，四份错证逐份挑错。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s06" data-note="挑战例：教材例 1，四对互余角找全。">挑战例</button>
  </div>
  <p id="presetNote">标准例：拖坏条件；易错例：四类错证；挑战例：例 1 四对互余。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「∠1、∠2、∠3 加起来 90°，所以互余。」→ 强调互余只描述两个角。</li>
    <li>「120° 的余角是 60°。」→ 那是补角；余角要 90° − 120°，不存在。</li>
    <li>「同角的余角相等，等角的余角也相等，随便写一个。」→ 条件不同，写错依据要扣分。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书两列：互余（90°）、互补（180°）；下面一行写「同角（等角）的余角相等」。题单 6 题：余角、补角、性质、方位角、例 1、错证判断。</p>

  <h3>课后 1 题</h3>
  <p>一个角的补角是它的余角的 3 倍，求这个角。设 x：180−x = 3(90−x)，解得 x = 45°。</p>

  <h3>长春落点</h3>
  <p>2025 第 13 题（正十二面体 ∠α = 36°）、2024 第 3 题（正五边形 108°）都要角度计算；本章固定 1 道选择 3 分，不考独立证明，但余补角推理会迁移到八上全等。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
  .badge-live.no { background: #f6e0d8; color: var(--err); }
  .btn.is-on { border-color: var(--brand); color: var(--brand); background: #fbf5e8; }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  function arc(cx, cy, r, from, to, parent, color, fill) {
    var p1 = C6.polar(cx, cy, r, from), p2 = C6.polar(cx, cy, r, to);
    var span = Math.abs(to - from);
    return C6.svg("path", {
      d: "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (span > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1],
      fill: fill || "none", stroke: color, "stroke-width": 2
    }, parent);
  }

  /* 01 余角 / 补角 */
  function drawGauge(svg, total, theta) {
    svg.innerHTML = "";
    var ox = 40, oy = 180, R = 170;
    C6.svg("line", { x1: ox, y1: oy, x2: ox + R, y2: oy, stroke: "#a3541f", "stroke-width": 3 }, svg);
    var up = C6.polar(ox, oy, R, total);
    C6.svg("line", { x1: ox, y1: oy, x2: up[0], y2: up[1], stroke: "#a3541f", "stroke-width": 3 }, svg);
    C6.svg("circle", { cx: ox, cy: oy, r: 5, fill: "#83401a" }, svg);
    if (theta < total - 0.5) {
      var p = C6.polar(ox, oy, R, theta);
      C6.svg("line", { x1: ox, y1: oy, x2: p[0], y2: p[1], stroke: "#a33b24", "stroke-width": 3 }, svg);
      arc(ox, oy, 64, 0, theta, svg, "#a33b24");
      arc(ox, oy, 84, theta, total, svg, "#4f6b3a");
      var m1 = C6.polar(ox, oy, 78, theta / 2), m2 = C6.polar(ox, oy, 100, (theta + total) / 2);
      C6.svg("text", { x: m1[0], y: m1[1] + 4, "font-size": 13, fill: "#a33b24", "text-anchor": "middle" }, svg).textContent = theta + "°";
      C6.svg("text", { x: m2[0], y: m2[1] + 4, "font-size": 13, fill: "#4f6b3a", "text-anchor": "middle" }, svg).textContent = (total - theta) + "°";
    } else {
      C6.svg("text", { x: 130, y: 110, "font-size": 14, fill: "#a33b24", "text-anchor": "middle" }, svg).textContent =
        total === 90 ? "∠1 ≥ 90°，没有余角" : "∠1 已到 180°";
    }
    C6.svg("text", { x: 130, y: 208, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, svg).textContent =
      total === 90 ? "余角：和为 90°" : "补角：和为 180°";
  }
  var rs = $("rightStage"), sts = $("straightStage");
  function updOne() {
    var th = Number($("oneSlider").value);
    $("oneVal").textContent = th + "°";
    drawGauge(rs, 90, th);
    drawGauge(sts, 180, th);
    var c = 90 - th, s = 180 - th;
    var t1 = th < 90 ? "它的余角是 " + c + "°" : "它没有余角";
    var t2 = th < 180 ? "补角是 " + s + "°" : "补角是 0°（退化）";
    $("oneReadout").classList.toggle("is-bad", th >= 90);
    $("oneReadout").innerHTML = "∠1 = " + th + "°，" + t1 + "，" + t2 +
      "<small>" + (th < 90 ? "∠1 + 余角 = 90°，∠1 + 补角 = 180°" : "只有锐角有余角；补角要 ∠1 小于 180° 才存在") + "</small>";
  }
  if (rs) {
    $("oneSlider").addEventListener("input", updOne);
    updOne();
  }

  /* 03 同角余角：∠1∠2、∠4∠3 都标在图上 */
  var es = $("equalStage");
  if (es) {
    var g = C6.svg("g", {}, es);
    function setArc(el, cx, cy, r, a1, a2) {
      var p1 = C6.polar(cx, cy, r, a1), p2 = C6.polar(cx, cy, r, a2);
      el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 0 0 " + p2[0] + " " + p2[1]);
    }
    function makeFrame(ox, nLow, nHigh) {
      var oy = 190, R = 120;
      C6.svg("line", { x1: ox, y1: oy, x2: ox + R, y2: oy, stroke: "#a3541f", "stroke-width": 2.6 }, g);
      C6.svg("line", { x1: ox, y1: oy, x2: ox, y2: oy - R, stroke: "#a3541f", "stroke-width": 2.6 }, g);
      C6.svg("circle", { cx: ox, cy: oy, r: 4, fill: "#83401a" }, g);
      return {
        ox: ox, oy: oy, R: R, nLow: nLow, nHigh: nHigh,
        ray: C6.svg("line", { stroke: "#a33b24", "stroke-width": 2.6 }, g),
        arcLow: C6.svg("path", { fill: "none", stroke: "#a33b24", "stroke-width": 2 }, g),
        arcHigh: C6.svg("path", { fill: "none", stroke: "#4f6b3a", "stroke-width": 2 }, g),
        numLow: C6.svg("text", { "font-size": 15, "font-weight": 600, fill: "#a33b24", "text-anchor": "middle" }, g),
        numHigh: C6.svg("text", { "font-size": 15, "font-weight": 600, fill: "#4f6b3a", "text-anchor": "middle" }, g),
        valLow: C6.svg("text", { "font-size": 11.5, fill: "#a33b24", "text-anchor": "middle" }, g),
        valHigh: C6.svg("text", { "font-size": 11.5, fill: "#4f6b3a", "text-anchor": "middle" }, g)
      };
    }
    var f1 = makeFrame(80, "1", "2"), f2 = makeFrame(300, "4", "3");
    C6.svg("text", { x: 80, y: 26, "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g).textContent = "∠2 是 ∠1 的余角";
    C6.svg("text", { x: 300, y: 26, "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g).textContent = "∠3 是 ∠4 的余角";
    function put(el, text, deg, r, f) {
      var p = C6.polar(f.ox, f.oy, r, deg);
      el.setAttribute("x", p[0]); el.setAttribute("y", p[1] + 4);
      el.textContent = text;
    }
    function updFrame(f, th) {
      var p = C6.polar(f.ox, f.oy, f.R, th);
      f.ray.setAttribute("x1", f.ox); f.ray.setAttribute("y1", f.oy);
      f.ray.setAttribute("x2", p[0]); f.ray.setAttribute("y2", p[1]);
      setArc(f.arcLow, f.ox, f.oy, 46, 0, th);
      setArc(f.arcHigh, f.ox, f.oy, 68, th, 90);
      put(f.numLow, f.nLow, th / 2, 32, f);
      put(f.valLow, th + "°", th / 2, 56, f);
      put(f.numHigh, f.nHigh, (th + 90) / 2, 32, f);
      put(f.valHigh, (90 - th) + "°", (th + 90) / 2, 56, f);
    }
    function updEqual() {
      var a = Number($("one2Slider").value), b = Number($("fourSlider").value);
      $("one2Val").textContent = a + "°";
      $("fourVal").textContent = b + "°";
      updFrame(f1, a);
      updFrame(f2, b);
      var eq = a === b;
      $("equalReadout").classList.toggle("is-bad", !eq);
      $("equalReadout").innerHTML = "∠1 = " + a + "°，∠4 = " + b + "°，" + (eq ? "所以 ∠2 = ∠3 = " + (90 - a) + "°" : "所以 ∠2 = " + (90 - a) + "°，∠3 = " + (90 - b) + "°，不相等") +
        "<small>" + (eq ? "同角（等角）的余角相等" : "∠1 ≠ ∠4，性质的前提不成立，余角也就不相等") + "</small>";
    }
    $("one2Slider").addEventListener("input", updEqual);
    $("fourSlider").addEventListener("input", updEqual);
    updEqual();
  }

  /* 04 方位角 */
  var cp = $("compassStage");
  if (cp) {
    var CX = 160, CY = 160, R = 120;
    C6.svg("circle", { cx: CX, cy: CY, r: R, fill: "#fffdf8", stroke: "#c9b393", "stroke-width": 1.5 }, cp);
    C6.svg("line", { x1: CX, y1: CY - R, x2: CX, y2: CY + R, stroke: "#d8c9a8", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, cp);
    C6.svg("line", { x1: CX - R, y1: CY, x2: CX + R, y2: CY, stroke: "#d8c9a8", "stroke-width": 1.2, "stroke-dasharray": "4 4" }, cp);
    [["北", CX, 34], ["南", CX, 300], ["东", CX + R - 8, CY + 5], ["西", CX - R + 8, CY + 5]].forEach(function (p) {
      C6.svg("text", { x: p[1], y: p[2], "font-size": 15, fill: "#5f5443", "text-anchor": "middle" }, cp).textContent = p[0];
    });
    C6.svg("circle", { cx: CX, cy: CY, r: 5, fill: "#83401a" }, cp);
    C6.svg("text", { x: CX - 24, y: CY + 24, "font-size": 15, "font-weight": 600, fill: "#83401a" }, cp).textContent = "甲";
    var tYi = C6.svg("text", { "font-size": 15, "font-weight": 600, fill: "#a33b24" }, cp); tYi.textContent = "乙";
    var needle = C6.svg("line", { stroke: "#a33b24", "stroke-width": 3 }, cp);
    var needleTip = C6.svg("circle", { r: 5, fill: "#a33b24" }, cp);
    var arcG = C6.svg("path", { fill: "none", stroke: "#b9863c", "stroke-width": 2 }, cp);
    function bearingText(d) {
      d = ((d % 360) + 360) % 360;
      if (d === 0) return "正北";
      if (d === 90) return "正东";
      if (d === 180) return "正南";
      if (d === 270) return "正西";
      if (d < 90) return "北偏东 " + d + "°";
      if (d < 180) return "南偏东 " + (180 - d) + "°";
      if (d < 270) return "南偏西 " + (d - 180) + "°";
      return "北偏西 " + (360 - d) + "°";
    }
    function drawCompass() {
      var d = Number($("bearing").value);
      var p = C6.polar(CX, CY, R - 8, 90 - d);
      needle.setAttribute("x1", CX); needle.setAttribute("y1", CY);
      needle.setAttribute("x2", p[0]); needle.setAttribute("y2", p[1]);
      needleTip.setAttribute("cx", p[0]); needleTip.setAttribute("cy", p[1]);
      var ux = (p[0] - CX) / (R - 8), uy = (p[1] - CY) / (R - 8);
      tYi.setAttribute("x", C6.clamp(p[0] + ux * 16 - 8, 6, 300));
      tYi.setAttribute("y", C6.clamp(p[1] + uy * 16 + 5, 16, 306));
      var a0 = C6.polar(CX, CY, 46, 90), a1 = C6.polar(CX, CY, 46, 90 - d);
      arcG.setAttribute("d", d === 0 ? "" : "M" + a0[0] + " " + a0[1] + " A46 46 0 " + (d > 180 ? 1 : 0) + " 1 " + a1[0] + " " + a1[1]);
      $("compassReadout").innerHTML = "乙在甲的" + bearingText(d) + "<small>以正北为始边，顺时针转 " + d + "°；方位角写作「南北在前、偏东西在后」，角度在 0°–90° 之间</small>";
      $("reverseNote").textContent = "";
    }
    $("bearing").addEventListener("input", drawCompass);
    $("reverseBtn").addEventListener("click", function () {
      var d = Number($("bearing").value);
      var r = (d + 180) % 360;
      $("reverseNote").innerHTML = "乙在甲的 <b>" + bearingText(d) + "</b>；反过来，甲在乙的 <b>" + bearingText(r) + "</b>。";
    });
    drawCompass();
  }

  /* 06 例 1 */
  var exs = $("exStage");
  if (exs) {
    var EX = { ox: 240, oy: 200, R: 190 };
    C6.svg("line", { x1: 30, y1: 200, x2: 450, y2: 200, stroke: "#a3541f", "stroke-width": 3 }, exs);
    C6.svg("circle", { cx: 240, cy: 200, r: 5, fill: "#83401a" }, exs);
    C6.svg("text", { x: 34, y: 224, "font-size": 15, fill: "#83401a" }, exs).textContent = "A";
    C6.svg("text", { x: 440, y: 224, "font-size": 15, fill: "#83401a" }, exs).textContent = "B";
    C6.svg("text", { x: 230, y: 226, "font-size": 15, fill: "#83401a" }, exs).textContent = "O";
    var OCang = 62, ODang = 31, OEang = 121;
    function rayAt(deg, color, w) {
      var p = C6.polar(240, 200, 180, deg);
      return C6.svg("line", { x1: 240, y1: 200, x2: p[0], y2: p[1], stroke: color, "stroke-width": w || 2 }, exs);
    }
    rayAt(OCang, "#a3541f", 2.6);
    rayAt(ODang, "#a33b24", 2.6);
    rayAt(OEang, "#4f6b3a", 2.6);
    var pc = C6.polar(240, 200, 190, OCang);
    C6.svg("text", { x: pc[0], y: pc[1] - 8, "font-size": 14, fill: "#a3541f" }, exs).textContent = "C";
    var pd = C6.polar(240, 200, 200, ODang);
    C6.svg("text", { x: pd[0] - 4, y: pd[1] - 8, "font-size": 14, fill: "#a33b24" }, exs).textContent = "D";
    var pe = C6.polar(240, 200, 200, OEang);
    C6.svg("text", { x: pe[0] - 4, y: pe[1] - 8, "font-size": 14, fill: "#4f6b3a" }, exs).textContent = "E";
    var mark = C6.svg("g", {}, exs);
    var EXSTEP = {
      1: "第 1 步：A、O、B 在一条直线上，∠AOC + ∠BOC = 180°（平角定义）<small>图上把平角标出来</small>",
      2: "第 2 步：OD、OE 分别平分，∠COD = ½∠AOC，∠COE = ½∠BOC（角平分线定义）<small>红色两段相等，绿色两段相等</small>",
      3: "第 3 步：相加得 ∠COD + ∠COE = 90°，所以 ∠COD 与 ∠COE 互余（互余的定义）<small>这是第一对，也是最核心的一对</small>",
      4: "四对：∠COD 与 ∠COE、∠AOD 与 ∠BOE、∠AOD 与 ∠COE、∠COD 与 ∠BOE<small>后三对由 ∠AOD = ∠COD、∠BOE = ∠COE 等角代换得到</small>"
    };
    function showEx(n) {
      mark.innerHTML = "";
      if (n >= 1) {
        arc(240, 200, 70, 0, 180, mark, "#c9b393");
        C6.svg("text", { x: 240, y: 150, "font-size": 12, fill: "#96886f", "text-anchor": "middle" }, mark).textContent = "180°";
      }
      if (n >= 2) {
        arc(240, 200, 54, 0, OCang, mark, "#a33b24");
        arc(240, 200, 54, OCang, 180, mark, "#4f6b3a");
      }
      if (n >= 3) {
        C6.svg("rect", { x: 232, y: 186, width: 16, height: 16, fill: "none", stroke: "#a3541f", "stroke-width": 1.6 }, mark);
      }
      if (n >= 4) {
        C6.svg("text", { x: 60, y: 40, "font-size": 13, fill: "#5f5443" }, mark).textContent = "四对互余角已标出";
      }
      $("exReadout").innerHTML = EXSTEP[n];
    }
    document.querySelectorAll("[data-ex]").forEach(function (b) {
      b.addEventListener("click", function () {
        document.querySelectorAll("[data-ex]").forEach(function (x) { x.classList.remove("is-on"); });
        b.classList.add("is-on");
        showEx(Number(b.getAttribute("data-ex")));
      });
    });
    showEx(1);
  }
})();
"""
