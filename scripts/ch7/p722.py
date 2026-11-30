# -*- coding: utf-8 -*-
"""7.2.2 平行线的判定（旗舰）"""

TITLE = "平行线的判定"
SUBTITLE = "判定是「角的关系 ⇒ 平行」，性质是「平行 ⇒ 角的关系」。方向反过来，整道题就错了。"

GOAL = "本节追四件事：掌握三个判定方法；说清每个判定是由哪个基本事实推出来的；用镜像表分清判定与性质；能按「因为…所以…（依据）」写完整判定，并挑出循环论证、判定当性质、条件没用全、凭图臆断四类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>判定 1：同位角相等，两直线平行</h2></div>
    <p class="sec-sub">拖动「b 的倾斜」把平行破坏，看同位角还相不相等。结论不是看出来的，是算出来的。</p>
    <div class="card">
      <div class="stage"><svg id="judgeStage" viewBox="0 0 480 330" role="img" aria-label="平行线的判定"></svg></div>
      <div class="opt-row" id="modeBtns">
        <button type="button" class="is-on" data-mode="same">同位角</button>
        <button type="button" data-mode="alt">内错角</button>
        <button type="button" data-mode="co">同旁内角</button>
      </div>
      <div class="slider-row">
        <label for="cut2Slider">截线 c 的倾斜</label>
        <input id="cut2Slider" type="range" min="45" max="85" step="1" value="65">
        <span class="slider-val" id="cut2Val">65°</span>
      </div>
      <div class="slider-row">
        <label for="bendSlider">b 的倾斜（破坏）</label>
        <input id="bendSlider" type="range" min="0" max="24" step="1" value="0">
        <span class="slider-val" id="bendVal">0°</span>
      </div>
      <div class="readout" id="judgeReadout">∠1 = 65°，∠2 = 65°，相等，所以 a ∥ b<small>同位角相等，两直线平行</small></div>
      <p class="note"><b>这就是「为什么非要这个条件」：</b>把 b 倾斜 10°，∠2 变成 55°，∠1 仍是 65°。同位角不相等，a 与 b 就相交，不再平行。</p>
      <p class="note"><b>判定 1 是基本事实</b>，不加证明直接采用；判定 2、判定 3 都是由它推出来的。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>判定 2、判定 3：从判定 1 推出来</h2></div>
    <p class="sec-sub">两条推理都用「换一个角」的办法：把内错角、同旁内角换成同位角。</p>
    <div class="card">
      <div class="grid2">
        <div>
          <p class="qline"><b>判定 2：内错角相等，两直线平行</b></p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠3 是对顶角</div><div data-l="所以">∠1 = ∠3</div><div data-l="依据">对顶角相等</div></div>
            <div class="proof__row"><div data-l="因为">∠2 = ∠3（已知内错角相等）</div><div data-l="所以">∠1 = ∠2</div><div data-l="依据">等量代换</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠2 是同位角且相等</div><div data-l="所以">a ∥ b</div><div data-l="依据">同位角相等，两直线平行</div></div>
          </div>
        </div>
        <div>
          <p class="qline"><b>判定 3：同旁内角互补，两直线平行</b></p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠3 是邻补角</div><div data-l="所以">∠1 + ∠3 = 180°</div><div data-l="依据">邻补角互补</div></div>
            <div class="proof__row"><div data-l="因为">∠2 + ∠3 = 180°（已知同旁内角互补）</div><div data-l="所以">∠1 = ∠2</div><div data-l="依据">同角的补角相等</div></div>
            <div class="proof__row"><div data-l="因为">∠1 与 ∠2 是同位角且相等</div><div data-l="所以">a ∥ b</div><div data-l="依据">同位角相等，两直线平行</div></div>
          </div>
        </div>
      </div>
      <p class="note"><b>注意：</b>三段推理的最后一步都落在「同位角相等」上。判定 1 是根，另外两条是枝。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>镜像表：判定与性质，条件结论互换</h2></div>
    <p class="sec-sub">这是本章最容易混的一张表。左列由角得平行，右列由平行得角。</p>
    <div class="card">
      <table class="mirror mirror--strong">
        <tr><th>角的名称</th><th>判定（角 ⇒ 平行）</th><th>性质（平行 ⇒ 角）</th></tr>
        <tr><td>同位角</td><td>∵ ∠1 = ∠2 ∴ a ∥ b<br><span class="dim">同位角相等，两直线平行</span></td><td>∵ a ∥ b ∴ ∠1 = ∠2<br><span class="dim">两直线平行，同位角相等</span></td></tr>
        <tr><td>内错角</td><td>∵ ∠1 = ∠2 ∴ a ∥ b<br><span class="dim">内错角相等，两直线平行</span></td><td>∵ a ∥ b ∴ ∠1 = ∠2<br><span class="dim">两直线平行，内错角相等</span></td></tr>
        <tr><td>同旁内角</td><td>∵ ∠1 + ∠2 = 180° ∴ a ∥ b<br><span class="dim">同旁内角互补，两直线平行</span></td><td>∵ a ∥ b ∴ ∠1 + ∠2 = 180°<br><span class="dim">两直线平行，同旁内角互补</span></td></tr>
      </table>
      <p class="note"><b>一句话分清：</b>开头是「角」、结尾是「平行」→ 判定；开头是「平行」、结尾是「角」→ 性质。写依据时先看句子的开头。</p>
      <p class="note"><b>循环论证的红线：</b>要证 a ∥ b，就不能先写「∵ a ∥ b」。一旦用了性质，就等于把要证的结论当成了条件。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">判定这一节，三件事缺一不可：条件画不到图上，逻辑链就断；依据写不对，全题白做。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>把「∠1 = ∠2」画成图：</b>在两个角上画一样大的弧线，并且用同一颜色标出它们是被同一条截线截出来的同位角。</p>
          <p class="qline mt">已知「∠1 = ∠2，且 ∠1 与 ∠2 是同位角」，图上必须出现（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">两条被截直线、一条截线，两个角画相等的弧线</button>
            <button type="button" data-ok="0">两条线画平行，再标 ∠1 = ∠2</button>
            <button type="button" data-ok="0">只写 ∠1 = ∠2，不画角</button>
            <div class="pick__fb" data-fb="先把条件画出来，再谈结论；「先画平行」等于把结论当条件，是循环论证的画法。">先把条件画出来，再谈结论；「先画平行」等于把结论当条件，是循环论证的画法。</div>
          </div>
          <p class="qline mt">2. 图上 a、b 已经画成平行，∠1 与 ∠2 是同位角。此时能写「因为 ∠1 = ∠2，所以 a ∥ b」吗？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">能，图上就是平行</button>
            <button type="button" data-ok="1">不能，这是用性质；要证平行只能用角的关系推</button>
            <div class="pick__fb" data-fb="图上画成平行不等于已知平行；证明里不能借图。">图上画成平行不等于已知平行；证明里不能借图。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>教材例：AB ⊥ BC，BC ⊥ CD，∠1 = ∠2，求证 BE ∥ CF。</b>先算直角，再等量代换，最后判定。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">AB ⊥ BC，BC ⊥ CD</div><div data-l="所以">∠ABC = ∠BCD = 90°</div><div data-l="依据">垂直的定义</div></div>
            <div class="proof__row"><div data-l="因为">∠1 = ∠2，∠1 + ∠3 = 90°，∠2 + ∠4 = 90°</div><div data-l="所以">∠3 = ∠4</div><div data-l="依据">等角的余角相等</div></div>
            <div class="proof__row"><div data-l="因为">∠3 与 ∠4 是内错角且相等</div><div data-l="所以">BE ∥ CF</div><div data-l="依据">内错角相等，两直线平行</div></div>
          </div>
          <p class="note"><b>三步各有依据：</b>垂直给 90°，余角给相等，判定给平行。缺任何一步，链条就断。</p>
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
              <p>已知 ∠1 与 ∠2 是同位角，∠1 = ∠2。求证 a ∥ b。</p>
              <p class="qline mt">
                ∵ ∠1 与 ∠2 是同位角，且 ∠1 = ∠2，<br>
                ∴ a ∥ b（
                <select class="blank" data-ans="同位角相等，两直线平行">
                  <option value="">依据</option>
                  <option value="同位角相等，两直线平行">同位角相等，两直线平行</option>
                  <option value="两直线平行，同位角相等">两直线平行，同位角相等</option>
                  <option value="对顶角相等">对顶角相等</option>
                </select>）。
              </p>
              <p class="note">两个选项只差一个语序，方向却完全相反。判定在前，性质在后。</p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠1 与 ∠2 是内错角，∠1 = ∠2，∠3 与 ∠1 是对顶角。求证 a ∥ b。补中间一步。</p>
              <p class="qline mt">∵ ∠3 与 ∠1 是对顶角，∴ ∠3 = ∠1（对顶角相等）。<br>∵ ∠1 = ∠2，∴ ∠3 = ∠2（等量代换）。<br>（ ？ ）<br>∴ a ∥ b。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∵ ∠3 与 ∠2 是同位角，且 ∠3 = ∠2，∴ a ∥ b（同位角相等，两直线平行）</button>
                <button type="button" data-ok="0">∵ ∠3 与 ∠2 是内错角，∴ a ∥ b（内错角相等，两直线平行）</button>
                <button type="button" data-ok="0">∵ a ∥ b，∴ ∠3 = ∠2（两直线平行，同位角相等）</button>
                <div class="pick__fb" data-fb="要把内错角「换」成同位角，才能用判定 1；第 3 个选项方向反了。">要把内错角「换」成同位角，才能用判定 1；第 3 个选项方向反了。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>已知 ∠1 与 ∠2 是同旁内角，∠1 + ∠2 = 180°，∠2 与 ∠3 是邻补角。求证 a ∥ b。请独立写完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="邻补角|180|同角的补角|同位角|平行" data-labels="邻补角（依据）|180°（互补）|同角的补角相等（依据）|同位角（关键一步）|两直线平行（结论）">自检：我缺了哪一步</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ ∠2 与 ∠3 是邻补角，<br>
                ∴ ∠2 + ∠3 = 180°（邻补角互补）。<br>
                ∵ ∠1 + ∠2 = 180°，<br>
                ∴ ∠1 = ∠3（同角的补角相等）。<br>
                ∵ ∠1 与 ∠3 是同位角，且 ∠1 = ∠3，<br>
                ∴ a ∥ b（同位角相等，两直线平行）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ① 循环论证</div>
                <div class="wp-b">因为 a ∥ b，所以 ∠1 = ∠2（两直线平行，同位角相等）；又因为 ∠1 = ∠2，所以 a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">循环论证：用「a ∥ b」证「a ∥ b」</button>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="0">依据写错</button>
                <div class="pick__fb" data-fb="第一句就用了性质，把要证的结论当条件，绕一圈没有证明任何东西。">第一句就用了性质，把要证的结论当条件，绕一圈没有证明任何东西。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ② 判定当性质</div>
                <div class="wp-b">因为 ∠1 = ∠2，所以 a ∥ b（两直线平行，同位角相等）。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="1">依据写反：应写「同位角相等，两直线平行」</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="结论是平行，依据却写成了性质；语序一颠倒，方向就反了。">结论是平行，依据却写成了性质；语序一颠倒，方向就反了。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③ 条件没用全</div>
                <div class="wp-b">因为 ∠1 = ∠2，所以 a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <button type="button" data-ok="1">没说清 ∠1 与 ∠2 是同位角（哪两条被哪条所截）</button>
                <div class="pick__fb" data-fb="两角相等本身推不出平行；必须说明它们是同位角或内错角，才套得上判定。">两角相等本身推不出平行；必须说明它们是同位角或内错角，才套得上判定。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④ 凭图臆断</div>
                <div class="wp-b">由图可以看出 a 与 b 不相交，所以 a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">凭图臆断：「由图可以看出」不是依据</button>
                <button type="button" data-ok="0">依据正确</button>
                <button type="button" data-ok="0">循环论证</button>
                <div class="pick__fb" data-fb="图只能帮助发现，不能当推理依据；要用角的关系算出平行。">图只能帮助发现，不能当推理依据；要用角的关系算出平行。</div>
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
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>判定与性质混用</h3><p>要证平行，只能用判定；性质是已知平行之后才用的。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>循环论证</h3><p>开头写「∵ a ∥ b」，结尾证「a ∥ b」，等于没证。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>不说明角的类型</h3><p>「∠1 = ∠2 ∴ a ∥ b」缺了「同位角」三个字，依据不成立。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>同旁内角写成相等</h3><p>同旁内角是<b>互补</b>，不是相等；判定 3 的条件是「和等于 180°」。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>同位角相等、内错角相等、同旁内角互补，都能判定两直线平行</b>；<b>判定由角得平行，性质由平行得角，方向不能反</b>；<b>写判定必须点明角的类型</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>依据写成性质；循环论证；不说明角的类型；同旁内角写成相等。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 7 题（3 分）：尺规作一个角等于已知角，得 ∠AOM = ∠B（<b>同位角</b>），于是 OM ∥ BC（<b>同位角相等，两直线平行</b>）；再用性质得 ∠OMC + ∠C = 180°；判断「不一定成立」的结论选 <b>D</b>（OM = ½AB 不成立）。<br>
        这道题一步判定、一步性质，正是本节镜像表的实战版。
      </div>
      <p class="transfer"><b>命题落点：</b>本章固定 1 道选择 3 分；判定是八上全等、四边形证明的常用第一步，依据必须背到能脱口而出。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列条件中，能判定 a ∥ b 的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∠1 与 ∠2 是同旁内角，∠1 = ∠2</button>
          <button type="button" data-ok="1">B. ∠1 与 ∠2 是同位角，∠1 = ∠2</button>
          <button type="button" data-ok="0">C. ∠1 与 ∠2 是对顶角</button>
          <button type="button" data-ok="0">D. a 与 b 没有交点</button>
        </div>
        <div class="q__fb"><b>解析：</b>同位角相等可判定平行；同旁内角要互补；对顶角与平行无关；D 是循环。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 如图，∠1 与 ∠2 是同位角，∠1 = ∠2 = 65°，则 a ∥ b 的依据是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 同位角相等，两直线平行</button>
          <button type="button" data-ok="0">B. 两直线平行，同位角相等</button>
          <button type="button" data-ok="0">C. 内错角相等，两直线平行</button>
          <button type="button" data-ok="0">D. 同旁内角互补，两直线平行</button>
        </div>
        <div class="q__fb"><b>解析：</b>条件是角相等，结论是平行，用判定；B 是性质，方向反了。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. ∠1 与 ∠2 是同旁内角，∠1 = 70°。当 ∠2 =（　）时，a ∥ b</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 70°</button>
          <button type="button" data-ok="1">B. 110°</button>
          <button type="button" data-ok="0">C. 20°</button>
          <button type="button" data-ok="0">D. 140°</button>
        </div>
        <div class="q__fb"><b>解析：</b>同旁内角互补，180° − 70° = 110°。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列推理正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. ∵ ∠1 = ∠2（内错角）∴ a ∥ b</button>
          <button type="button" data-ok="0">B. ∵ a ∥ b ∴ ∠1 = ∠2（内错角相等，两直线平行）</button>
          <button type="button" data-ok="0">C. ∵ ∠1 + ∠2 = 180° ∴ a ∥ b，无需说明角的类型</button>
          <button type="button" data-ok="0">D. ∵ a 与 b 不相交 ∴ a ∥ b</button>
        </div>
        <div class="q__fb"><b>解析：</b>B 依据写反；C 缺角的类型；D 是循环。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 尺规作一个角等于已知角后，得到 ∠AOM = ∠B，于是 OM ∥ BC。这里的依据是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 两直线平行，同位角相等</button>
          <button type="button" data-ok="1">B. 同位角相等，两直线平行</button>
          <button type="button" data-ok="0">C. 内错角相等，两直线平行</button>
          <button type="button" data-ok="0">D. 同旁内角互补，两直线平行</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠AOM 与 ∠B 是同位角，由相等得平行，用判定（2024 长春第 7 题同款）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.2.2</h2>
  <p>2024 人教版七下第 7 章 7.2.2（p20），教材约 2 课时。核对日期 2026-11-30。本章最重要的判定课，也是「判定/性质混淆」的高发区。</p>

  <h3>本节目标</h3>
  <p>掌握三个判定；说清判定 2、3 是怎样由判定 1 推出的；用镜像表分清判定与性质；能写完整判定并挑出四类错证。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「要证明两条直线平行，我们手里只有角。于是问题变成：看到什么样的角，就能断定平行？答案是三种：同位角相等、内错角相等、同旁内角互补。注意，方向只有一个：由角到平行。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「判定 1 为什么可以不加证明？」期望：它是基本事实。</li>
    <li>「内错角相等为什么能推出平行？」期望：先换成对顶角，再用同位角。</li>
    <li>「同旁内角相等能判定平行吗？」期望：不能，要互补。</li>
    <li>「判定和性质有什么区别？」期望：条件结论互换。</li>
    <li>「∵ a ∥ b ∴ ∠1 = ∠2，这是判定吗？」期望：不是，是性质。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：三种角依次切换，拖 b 破坏平行。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：L4 四份错证，先讲循环论证。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s03" data-note="挑战例：遮住右列，只看左列说依据。">挑战例</button>
  </div>
  <p id="presetNote">标准例：三种角；易错例：四类错证；挑战例：镜像表自测。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「∵ a ∥ b ∴ ∠1 = ∠2，所以 a ∥ b。」→ 立刻指出循环。</li>
    <li>「∠1 = ∠2 所以平行。」→ 追问：它们是什么角？</li>
    <li>「同旁内角相等。」→ 用滑块让两角相等但和不等于 180°，看是否平行。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左中右三列：判定 1/2/3，右侧写镜像的性质。题单 8 题：三判定各 2 题、辨析 1 题、L4 1 题、2024 真题 1 题。</p>

  <h3>课后 1 题</h3>
  <p>已知 ∠1 与 ∠2 是同旁内角，∠1 = (3x + 10)°，∠2 = (2x − 10)°，当 a ∥ b 时求 x。3x + 10 + 2x − 10 = 180，x = 36。</p>

  <h3>长春落点</h3>
  <p>2024 第 7 题：∠AOM = ∠B ⇒ OM ∥ BC（判定）⇒ ∠OMC + ∠C = 180°（性质），最后判断 D 不一定成立。一步判定、一步性质，正是本节镜像表的考法。</p>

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

  var svg = $("judgeStage");
  if (!svg) return;

  var OX = 240, AY = 100, QY = 190, R = 250;
  var g = C6.svg("g", {}, svg);
  var lineA = C6.svg("line", { x1: 12, y1: AY, x2: 468, y2: AY, stroke: "#a3541f", "stroke-width": 2.6 }, g);
  var lineB = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);
  var lineC = C6.svg("line", { stroke: "#83401a", "stroke-width": 2.6 }, g);
  var dotX = C6.svg("circle", { r: 4.5, fill: "#a33b24", opacity: "0" }, g);
  var tag = C6.svg("text", { "font-size": 15, "font-weight": 600, "text-anchor": "middle" }, g);

  var la = C6.svg("text", { x: 452, y: AY - 8, "font-size": 13, fill: "#96886f" }, g);
  la.textContent = "a";
  var lb = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g);
  lb.textContent = "b";
  var lc = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g);
  lc.textContent = "c";
  var labA = C6.svg("text", { "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);
  labA.textContent = "A";
  var labB = C6.svg("text", { "font-size": 13, fill: "#5f5443", "text-anchor": "middle" }, g);
  labB.textContent = "B";

  function mk(color) {
    var gg = C6.svg("g", {}, g);
    return {
      g: gg,
      arc: C6.svg("path", { fill: "none", stroke: color, "stroke-width": 2.4 }, gg),
      num: C6.svg("text", { "font-size": 15, "font-weight": 600, fill: color, "text-anchor": "middle" }, gg),
      val: C6.svg("text", { "font-size": 11, fill: color, "text-anchor": "middle" }, gg)
    };
  }
  var A1 = mk("#cd6a2e"), A3 = mk("#cd6a2e"), B1 = mk("#cd6a2e"), B2 = mk("#4f6b3a");

  function setArc(el, cx, cy, r, a1, a2) {
    var p1 = C6.polar(cx, cy, r, a1), p2 = C6.polar(cx, cy, r, a2);
    var span = Math.abs(a2 - a1);
    el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (span > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1]);
  }
  function put(o, cx, cy, a1, a2, deg, label) {
    setArc(o.arc, cx, cy, 27, a1, a2);
    var mid = (a1 + a2) / 2;
    var pn = C6.polar(cx, cy, 40, mid), pv = C6.polar(cx, cy, 57, mid);
    o.num.setAttribute("x", pn[0]); o.num.setAttribute("y", pn[1] + 5);
    o.num.textContent = label;
    o.val.setAttribute("x", pv[0]); o.val.setAttribute("y", pv[1] + 4);
    o.val.textContent = fmt(deg) + "°";
  }

  var mode = "same";
  function show(o, on) { o.g.setAttribute("display", on ? "inline" : "none"); }

  function upd() {
    var th = Number($("cut2Slider").value);
    var de = Number($("bendSlider").value);
    $("cut2Val").textContent = th + "°";
    $("bendVal").textContent = de + "°";

    var tr = th * Math.PI / 180, dr = de * Math.PI / 180;
    var cosT = Math.cos(tr), sinT = Math.sin(tr), cosD = Math.cos(dr), sinD = Math.sin(dr);

    /* c 过 (240, 145) */
    var CY = 145;
    lineC.setAttribute("x1", C6.polar(OX, CY, R, th)[0]);
    lineC.setAttribute("y1", C6.polar(OX, CY, R, th)[1]);
    lineC.setAttribute("x2", C6.polar(OX, CY, R, th + 180)[0]);
    lineC.setAttribute("y2", C6.polar(OX, CY, R, th + 180)[1]);

    /* b 过 (240, 190)，方向 de */
    var b1 = [OX + R * cosD, QY - R * sinD], b2 = [OX - R * cosD, QY + R * sinD];
    lineB.setAttribute("x1", b1[0]); lineB.setAttribute("y1", b1[1]);
    lineB.setAttribute("x2", b2[0]); lineB.setAttribute("y2", b2[1]);
    lb.setAttribute("x", Math.max(16, Math.min(450, b1[0])) + 6);
    lb.setAttribute("y", Math.max(20, Math.min(318, b1[1])) + 4);

    var Ax = OX + (CY - AY) * cosT / sinT;
    var tB = (QY - CY) / (cosT * Math.tan(dr) - sinT);
    var Bx = OX + tB * cosT, By = CY - tB * sinT;

    labA.setAttribute("x", Ax + (Ax > 300 ? -14 : 14)); labA.setAttribute("y", AY - 8);
    labB.setAttribute("x", Bx + (Bx > 300 ? -14 : 14)); labB.setAttribute("y", By + 18);
    lc.setAttribute("x", C6.polar(OX, CY, R, th)[0] - 8);
    lc.setAttribute("y", C6.polar(OX, CY, R, th)[1] + 16);

    /* 四个角：A1(0..th) A3(180..180+th) B1(de..th) B2(th..180+de) */
    put(A1, Ax, AY, 0, th, th, "∠1");
    put(A3, Ax, AY, 180, 180 + th, th, "∠3");
    put(B1, Bx, By, de, th, th - de, "∠2");
    put(B2, Bx, By, th, 180 + de, 180 - th + de, "∠5");

    show(A1, mode === "same");
    show(A3, mode !== "same");
    show(B1, mode !== "co");
    show(B2, mode === "co");

    var box = $("judgeReadout");
    if (mode === "same") {
      var ok = de === 0;
      box.classList.toggle("is-bad", !ok);
      box.innerHTML = "∠1 = " + fmt(th) + "°，∠2 = " + fmt(th - de) + "°，" +
        (ok ? "相等，所以 a ∥ b" : "不相等，a 与 b 不平行") +
        "<small>同位角相等，两直线平行</small>";
    } else if (mode === "alt") {
      var ok2 = de === 0;
      box.classList.toggle("is-bad", !ok2);
      box.innerHTML = "∠3 = " + fmt(th) + "°，∠2 = " + fmt(th - de) + "°，" +
        (ok2 ? "相等，所以 a ∥ b" : "不相等，a 与 b 不平行") +
        "<small>内错角相等，两直线平行</small>";
    } else {
      var sum = th + 180 - th + de;
      var ok3 = de === 0;
      box.classList.toggle("is-bad", !ok3);
      box.innerHTML = "∠3 = " + fmt(th) + "°，∠5 = " + fmt(180 - th + de) + "°，和 = " + fmt(sum) + "°" +
        (ok3 ? "，互补，所以 a ∥ b" : "，不互补，a 与 b 不平行") +
        "<small>同旁内角互补，两直线平行</small>";
    }

    tag.setAttribute("x", 402); tag.setAttribute("y", 286);
    if (de === 0) {
      tag.textContent = "a ∥ b";
      tag.setAttribute("fill", "#4f6b3a");
      dotX.setAttribute("opacity", "0");
    } else {
      tag.textContent = "a 与 b 相交";
      tag.setAttribute("fill", "#a33b24");
      var ix = OX + (QY - AY) / Math.tan(dr);
      if (ix > 0 && ix < 480) {
        dotX.setAttribute("opacity", "1");
        dotX.setAttribute("cx", ix); dotX.setAttribute("cy", AY);
      } else {
        dotX.setAttribute("opacity", "0");
      }
    }
  }

  document.querySelectorAll("#modeBtns button").forEach(function (b) {
    b.addEventListener("click", function () {
      mode = b.getAttribute("data-mode");
      document.querySelectorAll("#modeBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      upd();
    });
  });
  $("cut2Slider").addEventListener("input", upd);
  $("bendSlider").addEventListener("input", upd);
  upd();
})();
"""
