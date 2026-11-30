# -*- coding: utf-8 -*-
"""7.1.2 两条直线垂直"""

TITLE = "两条直线垂直"
SUBTITLE = "垂直是相交的特殊情形：有一个角是直角。垂线段最短，但「最短」不能反过来当垂直的判定。"

GOAL = "本节追四件事：理解垂直的定义并能正用反用；知道过一点有且只有一条垂线；理解垂线段最短与点到直线的距离；能按「因为…所以…（依据）」写垂直相关推理，并挑出错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>垂直：相交里的特殊情况</h2></div>
    <p class="sec-sub">拖动 OP 改变它与直线 l 的夹角，只有 90° 时才叫垂直，并出现直角符号。</p>
    <div class="card">
      <div class="stage"><svg id="perpStage" viewBox="0 0 480 330" role="img" aria-label="直线与射线的夹角"></svg></div>
      <div class="slider-row">
        <label for="angSlider">OP 与 l 的夹角</label>
        <input id="angSlider" type="range" min="20" max="160" step="1" value="65">
        <span class="slider-val" id="angVal">65°</span>
      </div>
      <div class="readout" id="perpReadout">∠1 = 65°，OP 与 l 不垂直<small>四个角中没有直角，所以不是垂直</small></div>
      <table class="mirror">
        <tr><th>方向</th><th>写法</th><th>说明</th></tr>
        <tr><td>垂直 → 直角（正用）</td><td>∵ AB ⊥ CD ∴ ∠AOC = 90°</td><td>看到垂直符号，直接得直角</td></tr>
        <tr><td>直角 → 垂直（反用）</td><td>∵ ∠AOC = 90° ∴ AB ⊥ CD</td><td>只要有一个角是直角，就垂直</td></tr>
        <tr><td>四个角</td><td>AB ⊥ CD ⇒ 四个角都是 90°</td><td>由邻补角互补依次推出</td></tr>
      </table>
      <p class="note"><b>垂直的定义是「有一个角是直角」</b>，不是「看起来像十字」。四个角里只要有一个 90°，其余三个自动都是 90°。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>过一点作垂线：有且只有一条</h2></div>
    <p class="sec-sub">点可以在直线外，也可以在直线上。点按钮切换位置，再点「再画一条」，看第二条会怎样。</p>
    <div class="card">
      <div class="stage"><svg id="uniqStage" viewBox="0 0 480 260" role="img" aria-label="过一点作垂线"></svg></div>
      <div class="opt-row" id="uniqBtns">
        <button type="button" class="is-on" data-uniq="out">点 A 在直线外</button>
        <button type="button" data-uniq="on">点 A 在直线上</button>
        <button type="button" data-uniq="try">再画一条试试</button>
      </div>
      <div class="readout" id="uniqReadout">过点 A 作 l 的垂线，只能作 1 条<small>「有且只有一条」= 一定存在 + 只有一条</small></div>
      <p class="note"><b>为什么只有一条：</b>如果过 A 有两条直线都垂直于 l，那么这两条直线与 l 的夹角都是 90°，它们就会重合，不是两条。所以「有且只有一条」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>垂线段最短：把「垂直」拖坏</h2></div>
    <p class="sec-sub">拖动 Q 在直线 l 上移动，比较 PQ 与 PH。只有 Q 与垂足 H 重合时，PQ 才最短。</p>
    <div class="card">
      <div class="stage"><svg id="shortStage" viewBox="0 0 480 300" role="img" aria-label="垂线段最短"></svg></div>
      <div class="slider-row">
        <label for="qSlider">Q 的位置</label>
        <input id="qSlider" type="range" min="60" max="440" step="1" value="330">
        <span class="slider-val" id="qVal">Q 偏右</span>
      </div>
      <div class="readout" id="shortReadout">PH = 6.0，PQ = 9.3，PQ &gt; PH<small>拖动 Q 靠近垂足 H，PQ 会越来越短</small></div>
      <p class="note"><b>结论：</b>连接直线外一点与直线上各点的所有线段中，<b>垂线段最短</b>。所以「垂线段最短」的前提是「PH ⊥ l」，把垂直破坏掉，PH 就不再是最短的那条。</p>
      <p class="note"><b>点到直线的距离：</b>直线外一点到这条直线的<b>垂线段的长度</b>。距离是一个数，不是那条线段。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>图形语言：直角符号画在哪</h2></div>
    <p class="sec-sub">垂直的图上标记只有一个：直角符号。画错位置，条件就丢了。</p>
    <div class="card">
      <p class="qline">1. 已知「PO ⊥ l，垂足为 O」，图上最规范的标法是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">在 O 处画直角符号，并标出垂足 O</button>
        <button type="button" data-ok="0">在线段 PO 上画一段弧</button>
        <button type="button" data-ok="0">把 PO 画得比别的线段粗</button>
        <div class="pick__fb" data-fb="直角符号是「90°」的唯一图形语言；弧线表示角相等，粗线什么也不表示。">直角符号是「90°」的唯一图形语言；弧线表示角相等，粗线什么也不表示。</div>
      </div>
      <p class="qline mt">2. 图上 O 处有直角符号，PO 与 l 交于 O。用文字复述，最准确的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">PO 与 l 相交</button>
        <button type="button" data-ok="1">PO ⊥ l，垂足为 O，∠POA = 90°</button>
        <button type="button" data-ok="0">PO 是点 P 到 l 的距离</button>
        <div class="pick__fb" data-fb="直角符号给出 90°，交点给出垂足；「距离」是长度，不能直接说 PO 是距离。">直角符号给出 90°，交点给出垂足；「距离」是长度，不能直接说 PO 是距离。</div>
      </div>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">垂直的推理很短，但「依据」两个字最容易漏。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>三个点、一个符号。</b>垂足字母要标，直角符号要画在垂足处，垂线段用实线、其他线段可以用虚线区分。</p>
          <p class="qline mt">点 P 在直线 l 外，要画出「点 P 到 l 的距离」，应该（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">过 P 作 l 的垂线，垂足为 H，标出直角符号，再标 PH 的长度</button>
            <button type="button" data-ok="0">连接 P 与 l 上任意一点</button>
            <button type="button" data-ok="0">过 P 画一条与 l 平行的线</button>
            <div class="pick__fb" data-fb="距离 = 垂线段的长度，所以必须先有垂足和直角符号。">距离 = 垂线段的长度，所以必须先有垂足和直角符号。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>教材例的链条：</b>角平分线 → 一半；垂直 → 90°；角的和差 → 目标角。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">OD 平分 ∠AOC，∠AOC = 50°</div><div data-l="所以">∠DOC = 25°</div><div data-l="依据">角平分线定义</div></div>
            <div class="proof__row"><div data-l="因为">OE ⊥ OD</div><div data-l="所以">∠DOE = 90°</div><div data-l="依据">垂直的定义</div></div>
            <div class="proof__row"><div data-l="因为">∠COE = ∠DOE − ∠DOC</div><div data-l="所以">∠COE = 90° − 25° = 65°</div><div data-l="依据">角的和差</div></div>
          </div>
          <p class="note"><b>顺序不能反：</b>先说垂直得 90°，再说和差；如果先写「∠COE = 65°」再补依据，就是「先有答案后找理由」。</p>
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
              <p>已知 AB ⊥ CD，垂足为 O，∠AOE = 30°，求 ∠COE。</p>
              <p class="qline mt">
                ∵ AB ⊥ CD，<br>
                ∴ ∠AOC = 90°（
                <select class="blank" data-ans="垂直的定义">
                  <option value="">依据</option>
                  <option value="垂直的定义">垂直的定义</option>
                  <option value="邻补角的定义">邻补角的定义</option>
                  <option value="对顶角相等">对顶角相等</option>
                </select>）。<br>
                又 ∵ ∠AOE = 30°，∠COE = ∠AOC − ∠AOE，<br>
                ∴ ∠COE = 60°（
                <select class="blank" data-ans="角的和差">
                  <option value="">依据</option>
                  <option value="角的和差">角的和差</option>
                  <option value="垂直的定义">垂直的定义</option>
                  <option value="等式性质">等式性质</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 ∠AOC = 50°，OD 平分 ∠AOC，OE ⊥ OD。求 ∠COE。补中间一步。</p>
              <p class="qline mt">∵ OD 平分 ∠AOC，∴ ∠DOC = 25°（角平分线定义）。<br>∵ OE ⊥ OD，∴ ∠DOE = 90°（垂直的定义）。<br>（ ？ ）<br>∴ ∠COE = 65°。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ ∠COE = ∠DOE − ∠DOC = 90° − 25° = 65°（角的和差）</button>
                <button type="button" data-ok="0">∴ ∠COE = ∠DOE + ∠DOC = 115°（角的和差）</button>
                <button type="button" data-ok="0">∴ ∠COE = ½∠AOC = 25°（角平分线定义）</button>
                <div class="pick__fb" data-fb="OC 在 ∠DOE 内部，∠COE 是 90° 去掉 25° 剩下的那一块。">OC 在 ∠DOE 内部，∠COE 是 90° 去掉 25° 剩下的那一块。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>点 A、O、B 在同一条直线上，OC ⊥ AB，OD 平分 ∠AOC。求 ∠BOD。请独立写完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="垂直|平分|180|因为|所以" data-labels="垂直的定义（90°）|角平分线（依据）|180°（平角）|因为|所以">自检：我缺了哪一行</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ OC ⊥ AB，<br>
                ∴ ∠AOC = ∠BOC = 90°（垂直的定义）。<br>
                ∵ OD 平分 ∠AOC，<br>
                ∴ ∠AOD = ½∠AOC = 45°（角平分线定义）。<br>
                ∵ 点 A、O、B 在同一条直线上，<br>
                ∴ ∠BOD = 180° − ∠AOD = 135°（平角定义）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">因为 PH 是最短的线段，所以 PH ⊥ l。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">因果倒置：「垂线段最短」只能由垂直得最短，不能由最短得垂直</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="性质的方向是「垂直 ⇒ 最短」；反过来「最短 ⇒ 垂直」需要另外证明，不能直接写。">性质的方向是「垂直 ⇒ 最短」；反过来「最短 ⇒ 垂直」需要另外证明，不能直接写。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">点 P 到直线 l 的距离是线段 PH。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="1">概念错：距离是垂线段的长度，不是线段</button>
                <button type="button" data-ok="0">依据写错</button>
                <div class="pick__fb" data-fb="距离是一个数量；只能说「距离是 PH 的长度」。">距离是一个数量；只能说「距离是 PH 的长度」。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">过点 P 可以作两条直线与 l 垂直。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">违背基本事实：过一点有且只有一条直线与已知直线垂直</button>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="「有且只有一条」是本节的基本事实，不能凭感觉画两条。">「有且只有一条」是本节的基本事实，不能凭感觉画两条。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">因为 PO ⊥ l，所以 PO 是点 P 到 l 的距离。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">因果倒置</button>
                <button type="button" data-ok="1">表述不完整：应说「PO 的长度是点 P 到 l 的距离」</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="PO 是线段，距离是长度；差一个「的长度」，概念就错了。">PO 是线段，距离是长度；差一个「的长度」，概念就错了。</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把垂线段说成垂线</h3><p>垂线是直线，垂线段是其中一段；「点到直线的距离」指的是<b>垂线段的长度</b>。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>由最短推垂直</h3><p>「垂线段最短」的方向是「垂直 ⇒ 最短」，反过来不成立。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>忘记「在同一平面内」</h3><p>垂线的唯一性以「在同一平面内」为前提；空间里过一点可以作无数条垂线。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>直角符号画错位置</h3><p>直角符号要画在<b>垂足</b>处，不是随便画在两条线中间。</p></div>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>垂直 ⇔ 有一个角是 90°</b>，两个方向都能写；<b>垂线段最短，距离是垂线段的长度</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>由最短推垂直；把垂线段当距离；漏「在同一平面内」；直角符号画错。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2022 选择题（3 分）：起重机变幅索，「垂直地面、垂足为 D」给出图形骨架，再用三角函数求索长——垂直在这里是<b>背景条件</b>，不单独设问。<br>
        2023 第 7 题（3 分）：尺规作 ∠MAN 的平分线，结论里 AF ⊥ DE 成立、AD = DF 不一定成立，靠的正是<b>垂直与垂直平分线</b>。
      </div>
      <p class="transfer"><b>命题落点：</b>本章固定 1 道选择 3 分、常配 1 道填空；垂直多以「作高」「垂足」的形式嵌在三角形、四边形题里，写「∵ AD ⊥ BC ∴ ∠ADB = 90°」要成为条件反射。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">08</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 两条直线相交，若其中一个角是 90°，则这两条直线（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 互相垂直</button>
          <button type="button" data-ok="0">B. 一定平行</button>
          <button type="button" data-ok="0">C. 重合</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>相交所成的四个角中有一个是直角，就说这两条直线互相垂直。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 点 P 到直线 l 的距离是指（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 线段 PH</button>
          <button type="button" data-ok="1">B. 垂线段 PH 的长度</button>
          <button type="button" data-ok="0">C. 点 P 与 l 上任意一点连线的长度</button>
          <button type="button" data-ok="0">D. 点 P 到 l 的垂线</button>
        </div>
        <div class="q__fb"><b>解析：</b>距离是数量，是垂线段的长度，不是线段本身。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 在同一平面内，过直线外一点作已知直线的垂线，可以作（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 0 条</button>
          <button type="button" data-ok="1">B. 1 条</button>
          <button type="button" data-ok="0">C. 2 条</button>
          <button type="button" data-ok="0">D. 无数条</button>
        </div>
        <div class="q__fb"><b>解析：</b>「有且只有一条」：一定存在，且只有一条。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. PA ⊥ l 于点 A，PA = 5 cm，B 是 l 上异于点 A 的一点，则 PB 的长度（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 等于 5 cm</button>
          <button type="button" data-ok="1">B. 大于 5 cm</button>
          <button type="button" data-ok="0">C. 小于 5 cm</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>垂线段最短，PA 是垂线段，所以 PB &gt; PA = 5 cm。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 直线 AB、CD 相交于点 O，OE ⊥ AB 于点 O，OC 在 ∠EOB 内部，∠EOC = 25°，则 ∠BOD =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 25°</button>
          <button type="button" data-ok="0">B. 65°</button>
          <button type="button" data-ok="1">C. 115°</button>
          <button type="button" data-ok="0">D. 155°</button>
        </div>
        <div class="q__fb"><b>解析：</b>OE ⊥ AB ⇒ ∠EOB = 90°，∠BOC = 90° − 25° = 65°；∠BOD = 180° − 65° = 115°（邻补角）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.1.2</h2>
  <p>2024 人教版七下第 7 章 7.1.2（p10），教材约 1 课时。核对日期 2026-11-30。本节把第 6 章的「角平分线」和「垂直」接在一起，是第一次出现「两段推理拼接」。</p>

  <h3>本节目标</h3>
  <p>理解垂直的定义并能正用反用；知道过一点有且只有一条垂线；理解垂线段最短、点到直线的距离；能规范书写并挑错。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「两条直线相交，如果四个角里有一个是直角，我们就说它们垂直。注意，只要一个角是 90°，四个角就都是 90°——这是邻补角的功劳。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「垂直是相交吗？」期望：是，是相交的特殊情况。</li>
    <li>「四个角里只有一个 90°，其余三个呢？」期望：都是 90°，邻补角互补。</li>
    <li>「过一点能画几条垂线？」期望：在同一平面内只有一条。</li>
    <li>「最短的线段一定垂直于 l 吗？」期望：不一定，性质不能反用。</li>
    <li>「点到直线的距离是线段吗？」期望：不是，是长度。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：拖到 90°，看直角符号出现。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s05" data-note="易错例：L4 四份错证，重点讲「由最短推垂直」。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s03" data-note="挑战例：拖 Q 离开垂足，用量证明 PH 最短。">挑战例</button>
  </div>
  <p id="presetNote">标准例：90° 出直角符号；易错例：四类错证；挑战例：垂线段最短。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「PH 看起来最短，所以它垂直于 l。」→ 反过来问：换一条不垂直的，量一量还最短吗？</li>
    <li>「点 P 到 l 的距离是 PH。」→ 追问：距离是长度还是线段？</li>
    <li>「垂直就是十字。」→ 用 65° 的图对比，强调「有一个角是 90°」。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书左侧画垂足与直角符号，右侧写「垂直 ⇔ 90°」两行。题单 6 题：垂直定义、距离概念、唯一性、垂线段最短、角的计算、L4 挑错。</p>

  <h3>课后 1 题</h3>
  <p>直线 AB、CD 交于 O，OE ⊥ CD，∠AOC = 40°，求 ∠AOE。∠AOD = 140°（邻补角），∠AOE = 140° − 90° = 50°。</p>

  <h3>长春落点</h3>
  <p>2022 选择题以「垂直地面、垂足」为背景；2023 第 7 题用「AF ⊥ DE」判断结论。垂直是三角形高的书写基础，八上全等、九上圆都会反复用。</p>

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

  /* 01 垂直定义 */
  var s1 = $("perpStage");
  if (s1) {
    var ox = 240, oy = 215, R = 150, L = 200;
    var g = C6.svg("g", {}, s1);
    C6.svg("line", { x1: ox - L, y1: oy, x2: ox + L, y2: oy, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var ray = C6.svg("line", { x1: ox, y1: oy, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var arc = C6.svg("path", { fill: "none", stroke: "#a33b24", "stroke-width": 2.2 }, g);
    var mark = C6.svg("path", { fill: "none", stroke: "#4f6b3a", "stroke-width": 2.4 }, g);
    var num = C6.svg("text", { "font-size": 15, "font-weight": 600, fill: "#a33b24", "text-anchor": "middle" }, g);
    var val = C6.svg("text", { "font-size": 11.5, fill: "#a33b24", "text-anchor": "middle" }, g);
    var labP = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labO = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    var labL = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g);
    labP.textContent = "P"; labO.textContent = "O"; labL.textContent = "l";
    labO.setAttribute("x", ox - 14); labO.setAttribute("y", oy + 20);
    labL.setAttribute("x", ox + L + 12); labL.setAttribute("y", oy + 5);
    C6.svg("circle", { cx: ox, cy: oy, r: 4.5, fill: "#83401a" }, g);

    function setArcD(el, r, a1d, a2d) {
      var p1 = C6.polar(ox, oy, r, a1d), p2 = C6.polar(ox, oy, r, a2d);
      el.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 0 0 " + p2[0] + " " + p2[1]);
    }
    function upd1() {
      var th = Number($("angSlider").value);
      $("angVal").textContent = th + "°";
      var p = C6.polar(ox, oy, R, th);
      ray.setAttribute("x2", p[0]); ray.setAttribute("y2", p[1]);
      labP.setAttribute("x", C6.polar(ox, oy, R + 18, th)[0]);
      labP.setAttribute("y", C6.polar(ox, oy, R + 18, th)[1] + 5);
      setArcD(arc, 52, 0, th);
      var pn = C6.polar(ox, oy, 34, th / 2), pv = C6.polar(ox, oy, 72, th / 2);
      num.setAttribute("x", pn[0]); num.setAttribute("y", pn[1] + 5);
      num.textContent = "∠1";
      val.setAttribute("x", pv[0]); val.setAttribute("y", pv[1] + 4);
      val.textContent = th + "°";
      /* 直角符号：O + 16u, +16u+16v, +16v；只在 90° 附近显示 */
      if (Math.abs(th - 90) < 0.5) {
        var u = C6.polar(0, 0, 16, th), v = [16, 0];
        var q1 = [ox + u[0], oy + u[1]];
        var q2 = [ox + u[0] + v[0], oy + u[1]];
        var q3 = [ox + v[0], oy];
        mark.setAttribute("d", "M" + q1[0] + " " + q1[1] + " L" + q2[0] + " " + q2[1] + " L" + q3[0] + " " + q3[1]);
        mark.setAttribute("opacity", "1");
      } else {
        mark.setAttribute("opacity", "0");
      }
      var box = $("perpReadout");
      if (th === 90) {
        box.classList.remove("is-bad");
        box.innerHTML = "∠1 = 90°，OP ⊥ l，四个角都是 90°<small>有一个角是直角，两条直线互相垂直</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "∠1 = " + th + "°，OP 与 l 不垂直<small>四个角中没有直角，所以不是垂直</small>";
      }
    }
    $("angSlider").addEventListener("input", upd1);
    upd1();
  }

  /* 02 唯一性 */
  var s2 = $("uniqStage");
  if (s2) {
    var ux = 240, uy = 170, UL = 190;
    var g2 = C6.svg("g", {}, s2);
    var base = C6.svg("line", { x1: ux - UL, y1: uy, x2: ux + UL, y2: uy, stroke: "#a3541f", "stroke-width": 2.6 }, g2);
    var perp = C6.svg("line", { x1: ux, y1: uy - 120, x2: ux, y2: uy + 70, stroke: "#a3541f", "stroke-width": 2.6 }, g2);
    var mk = C6.svg("path", { d: "M" + (ux + 14) + " " + uy + " L" + (ux + 14) + " " + (uy - 14) + " L" + ux + " " + (uy - 14), fill: "none", stroke: "#4f6b3a", "stroke-width": 2.2 }, g2);
    var second = C6.svg("line", { stroke: "#a33b24", "stroke-width": 2.4, "stroke-dasharray": "7 5", opacity: "0" }, g2);
    var ptA = C6.svg("circle", { cx: ux, cy: uy - 90, r: 5, fill: "#83401a" }, g2);
    var labA = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g2);
    labA.textContent = "A";
    labA.setAttribute("x", ux + 16); labA.setAttribute("y", uy - 96);
    var labO2 = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g2);
    labO2.textContent = "H";
    labO2.setAttribute("x", ux - 14); labO2.setAttribute("y", uy + 20);
    C6.svg("circle", { cx: ux, cy: uy, r: 4.5, fill: "#83401a" }, g2);
    C6.svg("text", { x: ux + UL + 12, y: uy + 5, "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g2).textContent = "l";

    function setUniq(mode) {
      second.setAttribute("opacity", "0");
      if (mode === "out") {
        ptA.setAttribute("cy", uy - 90);
        labA.setAttribute("y", uy - 96);
        perp.setAttribute("x1", ux); perp.setAttribute("y1", uy - 120);
        perp.setAttribute("x2", ux); perp.setAttribute("y2", uy + 70);
        $("uniqReadout").innerHTML = "过点 A 作 l 的垂线，只能作 1 条<small>点 A 在直线外，垂足 H 在 l 上</small>";
      } else if (mode === "on") {
        ptA.setAttribute("cy", uy);
        labA.setAttribute("y", uy - 10);
        perp.setAttribute("x1", ux); perp.setAttribute("y1", uy - 40);
        perp.setAttribute("x2", ux); perp.setAttribute("y2", uy + 90);
        $("uniqReadout").innerHTML = "点 A 在 l 上，过 A 作 l 的垂线，仍然只有 1 条<small>此时垂足就是 A 本身</small>";
      } else {
        second.setAttribute("x1", ux); second.setAttribute("y1", uy - 90);
        var q = C6.polar(ux, uy - 90, 150, -84);
        second.setAttribute("x2", q[0]); second.setAttribute("y2", q[1]);
        second.setAttribute("opacity", "1");
        $("uniqReadout").innerHTML = "第二条线不垂直于 l（夹角不是 90°），所以它不是垂线<small>同一平面内，过一点只能作一条垂线</small>";
      }
    }
    document.querySelectorAll("#uniqBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-uniq");
        if (k !== "try") {
          document.querySelectorAll("#uniqBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
          setUniq(k);
        } else {
          setUniq("try");
        }
      });
    });
    setUniq("out");
  }

  /* 03 垂线段最短 */
  var s3 = $("shortStage");
  if (s3) {
    var lx1 = 30, lx2 = 450, ly = 250;
    var px = 150, py = 70;
    var g3 = C6.svg("g", {}, s3);
    C6.svg("line", { x1: lx1, y1: ly, x2: lx2, y2: ly, stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    var ph = C6.svg("line", { x1: px, y1: py, x2: px, y2: ly, stroke: "#4f6b3a", "stroke-width": 2.6 }, g3);
    var pq = C6.svg("line", { x1: px, y1: py, x2: 330, y2: ly, stroke: "#a33b24", "stroke-width": 2.6 }, g3);
    var mk3 = C6.svg("path", { d: "M" + (px + 14) + " " + ly + " L" + (px + 14) + " " + (ly - 14) + " L" + px + " " + (ly - 14), fill: "none", stroke: "#4f6b3a", "stroke-width": 2.2 }, g3);
    var dotP = C6.svg("circle", { cx: px, cy: py, r: 5, fill: "#83401a" }, g3);
    var dotH = C6.svg("circle", { cx: px, cy: ly, r: 5, fill: "#4f6b3a" }, g3);
    var dotQ = C6.svg("circle", { cx: 330, cy: ly, r: 5, fill: "#a33b24" }, g3);
    var labP3 = C6.svg("text", { x: px - 16, y: py + 5, "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g3);
    labP3.textContent = "P";
    var labH = C6.svg("text", { x: px, y: ly + 20, "font-size": 14, fill: "#4f6b3a", "text-anchor": "middle" }, g3);
    labH.textContent = "H";
    var labQ = C6.svg("text", { "font-size": 14, fill: "#a33b24", "text-anchor": "middle" }, g3);
    labQ.textContent = "Q";
    var lenPH = C6.svg("text", { x: px - 34, y: (py + ly) / 2, "font-size": 12.5, fill: "#4f6b3a", "text-anchor": "middle" }, g3);
    lenPH.textContent = "PH";
    var lenPQ = C6.svg("text", { "font-size": 12.5, fill: "#a33b24", "text-anchor": "middle" }, g3);

    function upd3() {
      var qx = Number($("qSlider").value);
      var scale = 20;
      pq.setAttribute("x2", qx);
      dotQ.setAttribute("cx", qx);
      labQ.setAttribute("x", qx); labQ.setAttribute("y", ly + 20);
      if (Math.abs(qx - px) < 14) labQ.setAttribute("y", ly + 38);
      var d1 = (ly - py) / scale;
      var d2 = Math.sqrt((qx - px) * (qx - px) + (ly - py) * (ly - py)) / scale;
      var mx = (px + qx) / 2, my = (py + ly) / 2;
      var off = qx > px ? 1 : -1;
      lenPQ.setAttribute("x", mx + 26 * off);
      lenPQ.setAttribute("y", my);
      lenPQ.textContent = "PQ = " + d2.toFixed(1);
      lenPH.textContent = "PH = " + d1.toFixed(1);
      var box = $("shortReadout");
      $("qVal").textContent = Math.abs(qx - px) < 2 ? "Q 与 H 重合" : (qx > px ? "Q 偏右" : "Q 偏左");
      if (Math.abs(qx - px) < 2) {
        box.classList.remove("is-bad");
        box.innerHTML = "Q 与 H 重合，PQ = PH = " + d1.toFixed(1) + "，此时 PQ ⊥ l<small>垂线段最短</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "PH = " + d1.toFixed(1) + "，PQ = " + d2.toFixed(1) + "，PQ &gt; PH<small>拖动 Q 靠近垂足 H，PQ 会越来越短</small>";
      }
    }
    $("qSlider").addEventListener("input", upd3);
    upd3();
  }
})();
"""
