# -*- coding: utf-8 -*-
"""7.2.1 平行线的概念"""

TITLE = "平行线的概念"
SUBTITLE = "同一平面内，两条不重合的直线只有两种关系：相交、平行。过直线外一点，平行线「有且只有一条」。"

GOAL = "本节追四件事：理解平行线的定义与「同一平面内」这个前提；理解平行公理中「有且只有」的两层意思；会用平行公理的推论；能在「多画一条」的尝试中体会矛盾。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>同一平面内：只有相交与平行</h2></div>
    <p class="sec-sub">拖动 b 的方向。夹角为 0° 时两直线不相交，就是平行；一旦转出角度，它们一定在某一处相交。</p>
    <div class="card">
      <div class="stage"><svg id="posStage" viewBox="0 0 480 330" role="img" aria-label="同一平面内两条直线的位置关系"></svg></div>
      <div class="slider-row">
        <label for="dirSlider">b 的方向</label>
        <input id="dirSlider" type="range" min="0" max="80" step="1" value="0">
        <span class="slider-val" id="dirVal">0°</span>
      </div>
      <div class="readout" id="posReadout">a ∥ b：在同一平面内，两条直线不相交<small>夹角为 0°，方向相同</small></div>
      <p class="note"><b>「同一平面内」不能丢：</b>不在同一平面内的两条直线，可能既不相交也不平行（例如正方体上两条相对的棱所在的直线）。初中阶段我们只研究同一平面内的直线。</p>
      <p class="note"><b>「直线」也不能换成「线段」：</b>两条线段不相交，它们所在的直线仍可能相交。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>平行公理：有且只有一条</h2></div>
    <p class="sec-sub">拖动点 P，过 P 且与 a 平行的直线始终只有一条。点「再画一条」试试看。</p>
    <div class="card">
      <div class="stage"><svg id="axiomStage" viewBox="0 0 480 280" role="img" aria-label="过直线外一点作平行线"></svg></div>
      <div class="slider-row">
        <label for="pSlider">点 P 的位置</label>
        <input id="pSlider" type="range" min="90" max="390" step="1" value="250">
        <span class="slider-val" id="pVal">P 的位置</span>
      </div>
      <div class="blankwrap">
        <button class="btn" type="button" id="againBtn">再画一条试试</button>
      </div>
      <div class="readout" id="axiomReadout">过点 P 有且只有 1 条直线与 a 平行<small>「有」= 一定作得出来；「只有」= 不会出现第二条</small></div>
      <p class="note"><b>为什么不会出现第二条：</b>过 P 的两条不同直线，方向不同，其中最多只有一条与 a 方向相同。方向相同的那条就是平行线，所以只有一条。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>推论：平行于同一条直线的两条直线平行</h2></div>
    <p class="sec-sub">a ∥ b 不变，拖动 c 的方向。c 与 b 平行时，c 也与 a 平行；一旦 c 转开，结论就没了。</p>
    <div class="card">
      <div class="stage"><svg id="transStage" viewBox="0 0 480 320" role="img" aria-label="平行公理的推论"></svg></div>
      <div class="slider-row">
        <label for="cSlider">c 的方向</label>
        <input id="cSlider" type="range" min="0" max="24" step="1" value="0">
        <span class="slider-val" id="cVal">0°</span>
      </div>
      <div class="readout" id="transReadout">a ∥ b，b ∥ c，所以 a ∥ c<small>平行于同一条直线的两条直线互相平行</small></div>
      <p class="note"><b>这是「推论」，不是公理：</b>它可以用平行公理证出来——过 b 上一点，与 a 平行、与 c 平行的直线只能是同一条，所以 a 与 c 方向相同。</p>
      <p class="note"><b>把 c 转到 15°：</b>c 不再与 b 平行，前提被破坏，「a ∥ c」自然不能成立。用结论之前，先把三个平行关系逐个确认。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">本节的三件事，重点是「前提写全」：同一平面内、直线外、不重合。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>平行怎么画：</b>两条线画得「一样斜」，中间距离处处相等，再标上「∥」或箭头。</p>
          <p class="qline mt">要在图上表示「a ∥ b」，最规范的做法是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">两条线方向一致、距离处处相等，并在旁边标 a ∥ b</button>
            <button type="button" data-ok="0">两条线画得一样长</button>
            <button type="button" data-ok="0">两条线之间画一条虚线</button>
            <div class="pick__fb" data-fb="平行是方向关系：方向一致、不相交。一样长、连线都不能表示平行。">平行是方向关系：方向一致、不相交。一样长、连线都不能表示平行。</div>
          </div>
          <p class="qline mt">2. 图上两条线段没有交点，能直接说「这两条线段平行」吗？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">能，没有交点就是平行</button>
            <button type="button" data-ok="1">不能，要把它们所在的直线画出来看是否相交</button>
            <div class="pick__fb" data-fb="平行说的是直线；线段不相交，延长后仍可能相交。">平行说的是直线；线段不相交，延长后仍可能相交。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>推论的链条：</b>两个平行关系 → 第三个平行关系。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">a ∥ b，b ∥ c</div><div data-l="所以">a ∥ c</div><div data-l="依据">平行公理的推论</div></div>
            <div class="proof__row"><div data-l="因为">直线 d、a 都过点 M，且 a ∥ c</div><div data-l="所以">d 与 a 重合，或 d 与 c 相交</div><div data-l="依据">过直线外一点有且只有一条直线与已知直线平行</div></div>
          </div>
          <p class="note"><b>反证的味道：</b>假设 d ∥ c，由推论又得 d ∥ a；但 d 与 a 都过 M 且不同，违背「有且只有一条」。所以假设不成立。这是初中第一次接触「反证」的思想。</p>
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
              <p>已知 a ∥ b，b ∥ c，求证 a ∥ c。</p>
              <p class="qline mt">
                ∵ a ∥ b，b ∥ c，<br>
                ∴ a ∥ c（
                <select class="blank" data-ans="平行公理的推论">
                  <option value="">依据</option>
                  <option value="平行公理的推论">平行公理的推论</option>
                  <option value="平行公理">平行公理</option>
                  <option value="等量代换">等量代换</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知直线 a ∥ c，直线 d 过点 M 且与 a 相交。求证 d 与 c 相交。补中间一步。</p>
              <p class="qline mt">假设 d ∥ c。<br>∵ a ∥ c，d ∥ c，∴ d ∥ a（平行公理的推论）。<br>（ ？ ）<br>∴ 假设不成立，d 与 c 相交。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">但 d 与 a 都过点 M 且相交，与「过直线外一点有且只有一条直线与已知直线平行」矛盾</button>
                <button type="button" data-ok="0">但 d 与 a 相交，所以 d ∥ a</button>
                <button type="button" data-ok="0">但 d 与 c 平行，所以 d 与 c 相交</button>
                <div class="pick__fb" data-fb="推出 d ∥ a，与「d 与 a 相交」矛盾；矛盾说明假设错，原结论成立。">推出 d ∥ a，与「d 与 a 相交」矛盾；矛盾说明假设错，原结论成立。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>在同一平面内，三条不重合的直线 a、b、c。已知 a ∥ b，a 与 c 相交，判断 b 与 c 的位置关系并说明理由。请独立写，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="b 与 c ……。理由：……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="相交|平行|因为|所以|同一平面" data-labels="结论：相交|提到「平行」的反面|因为|所以|同一平面内">自检：我缺了哪一项</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                b 与 c 相交。理由：在同一平面内，b 与 c 只有相交、平行两种位置关系；假设 b ∥ c，又 a ∥ b，由平行公理的推论得 a ∥ c，这与「a 与 c 相交」矛盾，所以假设不成立，b 与 c 相交。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">线段 AB 与线段 CD 不相交，所以 AB ∥ CD。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">概念错：平行说的是直线，线段不相交不代表所在直线不相交</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据写错</button>
                <div class="pick__fb" data-fb="把线段延长，可能就相交了；必须看所在的直线。">把线段延长，可能就相交了；必须看所在的直线。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">过点 P 可以作两条直线与 a 平行，所以 a 与这两条都平行。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">与基本事实矛盾：过直线外一点只有一条直线与 a 平行</button>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="「有且只有一条」不允许出现第二条；这句话本身就是错的。">「有且只有一条」不允许出现第二条；这句话本身就是错的。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">因为 a 与 b 不相交，所以 a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="1">漏前提：缺「在同一平面内」且是两条直线</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="没有「同一平面内」，不相交也可能不平行；没有「直线」，线段、射线都不算。">没有「同一平面内」，不相交也可能不平行；没有「直线」，线段、射线都不算。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">因为 a ∥ b，所以 a 与 b 没有交点，所以 a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">循环论证：用结论证结论</button>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="「没有交点」正是平行的含义，绕一圈又回到起点，没有提供新理由。">「没有交点」正是平行的含义，绕一圈又回到起点，没有提供新理由。</div>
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
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>漏掉「同一平面内」</h3><p>空间里两条直线可以既不相交也不平行，所以前提不能省。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把线段、射线当直线</h3><p>线段、射线不相交，所在直线可能相交；平行只对直线说。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>过直线上一点作平行线</h3><p>点必须在<b>直线外</b>；在直线上只能作重合的直线。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把推论当公理</h3><p>「平行于同一条直线的两条直线平行」是推论，可以证明；基本事实才是平行公理。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      两句话：<b>同一平面内，两条不重合直线只有相交、平行两种关系</b>；<b>过直线外一点，有且只有一条直线与已知直线平行</b>，由此得推论 a ∥ b、b ∥ c ⇒ a ∥ c。
      <p class="transfer"><b>最容易丢分的地方：</b>漏「同一平面内」；把线段当直线；过直线上一点作平行线；把推论说成公理。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 7 题（3 分）：尺规作角后得 OM ∥ BC，再用平行线的性质；判断平行靠的是「同位角相等」，而「平行」本身的位置含义正是本节的内容。<br>
        2021 第 13 题（3 分）：等腰直角三角形连续平移，每次平移方向相同、距离相同——平行的「方向一致」在这里变成了坐标的累加。
      </div>
      <p class="transfer"><b>命题落点：</b>本节很少单独出题，但「过一点作平行线」是后面作辅助线的标准动作（7.2.3 拐点问题就要用）。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 在同一平面内，两条不重合的直线的位置关系有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只有相交</button>
          <button type="button" data-ok="0">B. 只有平行</button>
          <button type="button" data-ok="1">C. 相交或平行</button>
          <button type="button" data-ok="0">D. 相交、平行或重合</button>
        </div>
        <div class="q__fb"><b>解析：</b>不重合的前提下只有两种；重合是另一种情况，已被排除。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 过直线外一点，与已知直线平行的直线有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 0 条</button>
          <button type="button" data-ok="1">B. 1 条</button>
          <button type="button" data-ok="0">C. 2 条</button>
          <button type="button" data-ok="0">D. 无数条</button>
        </div>
        <div class="q__fb"><b>解析：</b>平行公理：经过直线外一点，有且只有一条直线与这条直线平行。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 若 a ∥ b，b ∥ c，则 a 与 c 的位置关系是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 平行</button>
          <button type="button" data-ok="0">B. 相交</button>
          <button type="button" data-ok="0">C. 重合</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>平行公理的推论：平行于同一条直线的两条直线互相平行。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 不相交的两条线段平行</button>
          <button type="button" data-ok="0">B. 不相交的两条直线平行</button>
          <button type="button" data-ok="1">C. 在同一平面内，不相交的两条直线平行</button>
          <button type="button" data-ok="0">D. 过一点有且只有一条直线与已知直线平行</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 错在线段；B 漏「同一平面内」；D 漏「直线外」。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 在同一平面内，a ∥ b，a 与 c 相交，则 b 与 c（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 平行</button>
          <button type="button" data-ok="1">B. 相交</button>
          <button type="button" data-ok="0">C. 重合</button>
          <button type="button" data-ok="0">D. 不能确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>若 b ∥ c，由 a ∥ b 得 a ∥ c，与「a 与 c 相交」矛盾，所以 b 与 c 相交。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.2.1</h2>
  <p>2024 人教版七下第 7 章 7.2.1（p18），教材约 1 课时。核对日期 2026-11-30。本节第一次出现「反证」的味道，但只要求体会，不要求写反证法。</p>

  <h3>本节目标</h3>
  <p>理解平行线的定义与「同一平面内」；理解平行公理的两层含义；会用推论 a∥b、b∥c ⇒ a∥c；能识别四类错误说法。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「同一平面内，两条直线要么相交，要么平行，没有第三种。过直线外一点，与已知直线平行的线只有一条——这一条，就是后面作辅助线的全部依据。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「不相交的两条直线一定平行吗？」期望：要加「同一平面内」。</li>
    <li>「两条线段不相交，它们平行吗？」期望：不一定，看所在直线。</li>
    <li>「过点 P 能画几条平行线？」期望：点在线外时只有一条。</li>
    <li>「a∥b、b∥c，为什么 a∥c？」期望：方向都相同，或由平行公理推出。</li>
    <li>「能把推论当公理直接用吗？」期望：可以当依据，但名称要写「平行公理的推论」。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：b 从 0° 转开，看交点出现。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：L4 四份错证，重点讲循环论证。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s02" data-note="挑战例：点「再画一条」，看第二条为什么不平行。">挑战例</button>
  </div>
  <p id="presetNote">标准例：转方向；易错例：四类错证；挑战例：唯一性。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这两条线没碰到，所以平行。」→ 把其中一条延长再看。</li>
    <li>「过一点可以画好几条平行线。」→ 让他真去画，方向不同就不可能都平行。</li>
    <li>「a∥b，所以 a 和 b 没交点，所以平行。」→ 指出这是绕圈子。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：定义（同一平面内不相交）、公理（过直线外一点有且只有一条）、推论（平行于同一条直线的两条直线平行）。题单 6 题：位置关系、唯一性、推论、辨析、L4、作图。</p>

  <h3>课后 1 题</h3>
  <p>在同一平面内，三条直线两两相交，最多有几个交点？最少呢？最多 3 个，最少 1 个（三条共点）。</p>

  <h3>长春落点</h3>
  <p>本节不单独出题；但 2024 第 7 题「OM ∥ BC」的判断、7.2.3 拐点问题「过 E 作 EF ∥ AB」都要用到平行公理与推论。</p>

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

  /* 01 位置关系 */
  var s1 = $("posStage");
  if (s1) {
    var g1 = C6.svg("g", {}, s1);
    var aY = 120, QX = 240, QY = 258;
    C6.svg("line", { x1: 12, y1: aY, x2: 468, y2: aY, stroke: "#a3541f", "stroke-width": 2.6 }, g1);
    var lb = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g1);
    var dot = C6.svg("circle", { r: 4.5, fill: "#a33b24", opacity: "0" }, g1);
    var labP = C6.svg("text", { "font-size": 14, fill: "#a33b24", "text-anchor": "middle", opacity: "0" }, g1);
    labP.textContent = "P";
    C6.svg("text", { x: 452, y: aY - 8, "font-size": 13, fill: "#96886f" }, g1).textContent = "a";
    var labB = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g1);
    labB.textContent = "b";

    function upd1() {
      var th = Number($("dirSlider").value);
      $("dirVal").textContent = th + "°";
      var e1 = [QX + 250 * Math.cos(th * Math.PI / 180), QY - 250 * Math.sin(th * Math.PI / 180)];
      var e2 = [QX - 250 * Math.cos(th * Math.PI / 180), QY + 250 * Math.sin(th * Math.PI / 180)];
      lb.setAttribute("x1", e1[0]); lb.setAttribute("y1", e1[1]);
      lb.setAttribute("x2", e2[0]); lb.setAttribute("y2", e2[1]);
      labB.setAttribute("x", Math.max(20, Math.min(452, e1[0])) + 8);
      labB.setAttribute("y", Math.max(28, Math.min(316, e1[1])) + 4);
      var box = $("posReadout");
      if (th === 0) {
        dot.setAttribute("opacity", "0"); labP.setAttribute("opacity", "0");
        box.classList.remove("is-bad");
        box.innerHTML = "a ∥ b：在同一平面内，两条直线不相交<small>夹角为 0°，方向相同</small>";
      } else {
        var ix = QX + (QY - aY) / Math.tan(th * Math.PI / 180);
        var shown = ix > 0 && ix < 480;
        dot.setAttribute("opacity", shown ? "1" : "0");
        dot.setAttribute("cx", ix); dot.setAttribute("cy", aY);
        labP.setAttribute("opacity", shown ? "1" : "0");
        labP.setAttribute("x", ix); labP.setAttribute("y", aY - 10);
        box.classList.add("is-bad");
        box.innerHTML = shown
          ? "a 与 b 相交于点 P，夹角 " + th + "°<small>不平行，就一定相交</small>"
          : "a 与 b 相交，交点在画面右侧很远处<small>夹角只有 " + th + "°，交点跑远了，但仍然相交</small>";
      }
    }
    $("dirSlider").addEventListener("input", upd1);
    upd1();
  }

  /* 02 平行公理 */
  var s2 = $("axiomStage");
  if (s2) {
    var g2 = C6.svg("g", {}, s2);
    var AY = 200;
    C6.svg("line", { x1: 20, y1: AY, x2: 460, y2: AY, stroke: "#a3541f", "stroke-width": 2.6 }, g2);
    C6.svg("text", { x: 446, y: AY - 8, "font-size": 13, fill: "#96886f" }, g2).textContent = "a";
    var par = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 2.6, "stroke-dasharray": "8 6" }, g2);
    var fake = C6.svg("line", { stroke: "#a33b24", "stroke-width": 2.4, "stroke-dasharray": "6 5", opacity: "0" }, g2);
    var pdot = C6.svg("circle", { r: 5, fill: "#83401a" }, g2);
    var plab = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g2);
    plab.textContent = "P";
    var plab2 = C6.svg("text", { "font-size": 13, fill: "#4f6b3a" }, g2);
    plab2.textContent = "过 P 的平行线";

    function upd2() {
      var px = Number($("pSlider").value);
      pdot.setAttribute("cx", px); pdot.setAttribute("cy", 90);
      plab.setAttribute("x", px + 16); plab.setAttribute("y", 86);
      par.setAttribute("x1", 20); par.setAttribute("y1", 90);
      par.setAttribute("x2", 460); par.setAttribute("y2", 90);
      plab2.setAttribute("x", 24); plab2.setAttribute("y", 78);
      fake.setAttribute("x1", px); fake.setAttribute("y1", 90);
      fake.setAttribute("x2", px + 210); fake.setAttribute("y2", 240);
      $("pVal").textContent = "P 在 x = " + px;
    }
    $("pSlider").addEventListener("input", upd2);
    $("againBtn").addEventListener("click", function () {
      var showing = fake.getAttribute("opacity") === "1";
      fake.setAttribute("opacity", showing ? "0" : "1");
      $("axiomReadout").classList.toggle("is-bad", !showing);
      $("axiomReadout").innerHTML = showing
        ? "过点 P 有且只有 1 条直线与 a 平行<small>「有」= 一定作得出来；「只有」= 不会出现第二条</small>"
        : "第二条（红线）与 a 不平行，所以它不是平行线<small>两条线方向不同，必相交</small>";
    });
    upd2();
  }

  /* 03 推论 */
  var s3 = $("transStage");
  if (s3) {
    var g3 = C6.svg("g", {}, s3);
    var y1 = 90, y2 = 165, y3 = 250;
    C6.svg("line", { x1: 14, y1: y1, x2: 466, y2: y1, stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    C6.svg("line", { x1: 14, y1: y2, x2: 466, y2: y2, stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    var lc = C6.svg("line", { stroke: "#83401a", "stroke-width": 2.6 }, g3);
    var la = C6.svg("text", { x: 452, y: y1 - 8, "font-size": 13, fill: "#96886f" }, g3);
    var lb2 = C6.svg("text", { x: 452, y: y2 - 8, "font-size": 13, fill: "#96886f" }, g3);
    var lc2 = C6.svg("text", { "font-size": 13, fill: "#96886f" }, g3);
    la.textContent = "a"; lb2.textContent = "b"; lc2.textContent = "c";

    function upd3() {
      var d = Number($("cSlider").value);
      $("cVal").textContent = d + "°";
      var r = d * Math.PI / 180;
      var e1 = [240 + 250 * Math.cos(r), y3 - 250 * Math.sin(r)];
      var e2 = [240 - 250 * Math.cos(r), y3 + 250 * Math.sin(r)];
      lc.setAttribute("x1", e1[0]); lc.setAttribute("y1", e1[1]);
      lc.setAttribute("x2", e2[0]); lc.setAttribute("y2", e2[1]);
      lc2.setAttribute("x", Math.max(16, Math.min(450, e1[0])) + 6);
      lc2.setAttribute("y", Math.max(24, Math.min(310, e1[1])) + 4);
      var box = $("transReadout");
      if (d === 0) {
        box.classList.remove("is-bad");
        box.innerHTML = "a ∥ b，b ∥ c，所以 a ∥ c<small>平行于同一条直线的两条直线互相平行</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "c 转开 " + d + "°：c 与 a、b 都相交，不再平行<small>前提「b ∥ c」被破坏，推论用不上</small>";
      }
    }
    $("cSlider").addEventListener("input", upd3);
    upd3();
  }
})();
"""
