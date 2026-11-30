# -*- coding: utf-8 -*-
"""7.2.3 平行线的性质（旗舰）"""

TITLE = "平行线的性质"
SUBTITLE = "已知平行，才有「同位角相等、内错角相等、同旁内角互补」。前提一破，三条结论同时失效。"

GOAL = "本节追四件事：掌握三个性质；说清性质与判定的方向差别；会用「过拐点作平行线」解决折线问题；能挑出依据写反、循环论证、同旁内角写相等、拐点凭图四类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>性质 1、2、3：由平行得角</h2></div>
    <p class="sec-sub">a ∥ b 时，转动截线，三种关系始终成立；把 b 倾斜，三种关系一起失效。</p>
    <div class="card">
      <div class="stage"><svg id="propStage" viewBox="0 0 480 330" role="img" aria-label="平行线的性质"></svg></div>
      <div class="opt-row" id="propBtns">
        <button type="button" class="is-on" data-pmode="same">性质 1 同位角</button>
        <button type="button" data-pmode="alt">性质 2 内错角</button>
        <button type="button" data-pmode="co">性质 3 同旁内角</button>
      </div>
      <div class="slider-row">
        <label for="pcutSlider">截线 c 的倾斜</label>
        <input id="pcutSlider" type="range" min="50" max="80" step="1" value="65">
        <span class="slider-val" id="pcutVal">65°</span>
      </div>
      <div class="slider-row">
        <label for="pbreakSlider">b 倾斜（破坏 a∥b）</label>
        <input id="pbreakSlider" type="range" min="0" max="20" step="1" value="0">
        <span class="slider-val" id="pbreakVal">0°</span>
      </div>
      <div class="readout" id="propReadout">∵ a ∥ b，∴ ∠1 = ∠2 = 65°<small>两直线平行，同位角相等</small></div>
      <p class="note"><b>方向只有一个：</b>先说「平行」，再说「角相等」。把顺序倒过来，就变成判定，依据也要跟着改。</p>
      <p class="note"><b>把 b 倾斜 10°：</b>前提 a ∥ b 没了，∠1 与 ∠2 也不再相等。性质不是「永远成立」，它靠前提活着。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>镜像表：这一节是右列</h2></div>
    <p class="sec-sub">同一个图、同一对角，左列右列只差一句话的方向。</p>
    <div class="card">
      <table class="mirror mirror--strong">
        <tr><th>角的名称</th><th>判定（角 ⇒ 平行）</th><th>性质（平行 ⇒ 角）</th></tr>
        <tr><td>同位角</td><td>∵ ∠1 = ∠2 ∴ a ∥ b</td><td>∵ a ∥ b ∴ ∠1 = ∠2</td></tr>
        <tr><td>内错角</td><td>∵ ∠1 = ∠2 ∴ a ∥ b</td><td>∵ a ∥ b ∴ ∠1 = ∠2</td></tr>
        <tr><td>同旁内角</td><td>∵ ∠1 + ∠2 = 180° ∴ a ∥ b</td><td>∵ a ∥ b ∴ ∠1 + ∠2 = 180°</td></tr>
      </table>
      <p class="qline mt">下列推理正确的是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">∵ ∠1 = ∠2，∴ a ∥ b（两直线平行，内错角相等）</button>
        <button type="button" data-ok="1">∵ a ∥ b，∴ ∠1 = ∠2（两直线平行，内错角相等）</button>
        <button type="button" data-ok="0">∵ a ∥ b，∴ ∠1 + ∠2 = 180°（同旁内角相等）</button>
        <div class="pick__fb" data-fb="第 1 个结论对、依据错；第 3 个把「互补」写成了「相等」。">第 1 个结论对、依据错；第 3 个把「互补」写成了「相等」。</div>
      </div>
      <p class="note"><b>记法：</b>看到「平行」在「∵」里，用性质；看到「平行」在「∴」里，用判定。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>拐点问题：过 E 作一条平行线</h2></div>
    <p class="sec-sub">拖动点 E，看 ∠B + ∠D 与 ∠BED 的关系；点「作 EF ∥ AB」看辅助线怎么把角拆开。</p>
    <div class="card">
      <div class="stage"><svg id="turnStage" viewBox="0 0 480 330" role="img" aria-label="拐点问题"></svg></div>
      <div class="slider-row">
        <label for="cdSlide">CD 倾斜（破坏）</label>
        <input id="cdSlide" type="range" min="0" max="14" step="1" value="0">
        <span class="slider-val" id="cdVal">0°</span>
      </div>
      <div class="blankwrap">
        <button class="btn" type="button" id="helperBtn">作 EF ∥ AB</button>
      </div>
      <div class="readout" id="turnReadout">∠B = 121°，∠D = 28°，∠BED = 149°<small>∠B + ∠D = ∠BED</small></div>
      <p class="note"><b>为什么要作辅助线：</b>∠B 与 ∠D 分居两侧，直接相加没有依据。过拐点 E 作 EF ∥ AB，就把 ∠BED 拆成 ∠BEF + ∠DEF，两段分别用「两直线平行，内错角相等」。</p>
      <p class="note"><b>辅助线跟着开口走：</b>把 E 拖到 BD 上方，∠BED 的开口转向左侧，EF 自动换到左边——这时两段各与本侧的 ∠B、∠D 互补，读数是 ∠B + ∠D + ∠BED = 360°。</p>
      <p class="note"><b>把 CD 倾斜 10°：</b>AB 与 CD 不平行了，∠B + ∠D 就不等于 ∠BED。辅助线也救不了——性质的前提没了。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">拐点问题把三件事一次考全：辅助线怎么画、链条怎么接、依据怎么写。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>辅助线画成虚线，起点在拐点，方向与被截直线一致。</b>「过点 E 作 EF ∥ AB」这句话必须写在证明里，不能只在图上画。</p>
          <p class="qline mt">拐点问题中，过 E 作 EF ∥ AB，图上还要标出（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">F 点、虚线 EF，以及 ∠BEF 与 ∠DEF 两段角</button>
            <button type="button" data-ok="0">一条实线，不用标字母</button>
            <button type="button" data-ok="0">把 ∠BED 涂满颜色</button>
            <div class="pick__fb" data-fb="辅助线要能命名、能被引用；拆出的两段角要标出来，后面才好写依据。">辅助线要能命名、能被引用；拆出的两段角要标出来，后面才好写依据。</div>
          </div>
          <p class="qline mt">2. 图上 AB、CD 看起来平行，但没有任何平行标记。能直接用「两直线平行，内错角相等」吗？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">能，画得像平行</button>
            <button type="button" data-ok="1">不能，必须有「AB ∥ CD」这个已知条件</button>
            <div class="pick__fb" data-fb="性质的前提是「已知平行」；图上没有标记、题里没有条件，就不能用。">性质的前提是「已知平行」；图上没有标记、题里没有条件，就不能用。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>拐点问题的标准链条：</b>作平行线 → 两组内错角 → 相加。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">过点 E 作 EF ∥ AB</div><div data-l="所以">∠B = ∠BEF</div><div data-l="依据">两直线平行，内错角相等</div></div>
            <div class="proof__row"><div data-l="因为">AB ∥ CD，EF ∥ AB</div><div data-l="所以">EF ∥ CD</div><div data-l="依据">平行公理的推论</div></div>
            <div class="proof__row"><div data-l="因为">EF ∥ CD</div><div data-l="所以">∠D = ∠DEF</div><div data-l="依据">两直线平行，内错角相等</div></div>
            <div class="proof__row"><div data-l="因为">∠BED = ∠BEF + ∠DEF</div><div data-l="所以">∠BED = ∠B + ∠D</div><div data-l="依据">角的和差、等量代换</div></div>
          </div>
          <p class="note"><b>第 2 行最容易被漏：</b>只作 EF ∥ AB 还不够，要先由推论得 EF ∥ CD，才能对右侧用性质。</p>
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
              <p>已知 a ∥ b，∠1 与 ∠2 是内错角，∠1 = 68°。求 ∠2。</p>
              <p class="qline mt">
                ∵ a ∥ b，<br>
                ∴ ∠1 = ∠2（
                <select class="blank" data-ans="两直线平行，内错角相等">
                  <option value="">依据</option>
                  <option value="两直线平行，内错角相等">两直线平行，内错角相等</option>
                  <option value="内错角相等，两直线平行">内错角相等，两直线平行</option>
                  <option value="对顶角相等">对顶角相等</option>
                </select>）。<br>
                又 ∵ ∠1 = 68°，<br>
                ∴ ∠2 = 68°（
                <select class="blank" data-ans="等量代换">
                  <option value="">依据</option>
                  <option value="等量代换">等量代换</option>
                  <option value="两直线平行，内错角相等">两直线平行，内错角相等</option>
                  <option value="等式性质">等式性质</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 AB ∥ CD，点 E 在两条平行线之间。求证 ∠BED = ∠B + ∠D。补中间一步。</p>
              <p class="qline mt">过点 E 作 EF ∥ AB。<br>∵ EF ∥ AB，∴ ∠B = ∠BEF（两直线平行，内错角相等）。<br>∵ AB ∥ CD，EF ∥ AB，∴ EF ∥ CD（平行公理的推论）。<br>（ ？ ）<br>∴ ∠BED = ∠B + ∠D。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∵ EF ∥ CD，∴ ∠D = ∠DEF（两直线平行，内错角相等），又 ∠BED = ∠BEF + ∠DEF</button>
                <button type="button" data-ok="0">∵ EF ∥ CD，∴ ∠D + ∠DEF = 180°（两直线平行，同旁内角互补）</button>
                <button type="button" data-ok="0">∵ EF ∥ AB，∴ ∠B + ∠BEF = 180°（两直线平行，同旁内角互补）</button>
                <div class="pick__fb" data-fb="右侧同样是内错角，不是同旁内角；最后用角的和差把两段拼成 ∠BED。">右侧同样是内错角，不是同旁内角；最后用角的和差把两段拼成 ∠BED。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>已知 AB ∥ CD，∠B = 45°，∠D = 30°，点 E 在两条平行线之间。求 ∠BED。请独立写完整过程（含辅助线），再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="过点 E 作……&#10;∵ ……&#10;∴ ……（依据）"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="作|EF|平行|内错角|和" data-labels="作辅助线|EF 命名|平行（推论）|内错角（依据）|角的和（结论）">自检：我缺了哪一步</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                过点 E 作 EF ∥ AB，且 EF 在 ∠BED 的内部。<br>
                ∵ EF ∥ AB，∴ ∠BEF = ∠B = 45°（两直线平行，内错角相等）。<br>
                ∵ AB ∥ CD，EF ∥ AB，∴ EF ∥ CD（平行公理的推论）。<br>
                ∵ EF ∥ CD，∴ ∠DEF = ∠D = 30°（两直线平行，内错角相等）。<br>
                ∴ ∠BED = ∠BEF + ∠DEF = 45° + 30° = 75°（角的和差）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ① 依据写反</div>
                <div class="wp-b">∵ a ∥ b，∴ ∠1 = ∠2（内错角相等，两直线平行）。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">依据写成了判定，应为「两直线平行，内错角相等」</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="条件里有「a ∥ b」，用的是性质；依据要跟着方向写。">条件里有「a ∥ b」，用的是性质；依据要跟着方向写。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ② 循环论证</div>
                <div class="wp-b">要证 a ∥ b。∵ ∠1 = ∠2（两直线平行，内错角相等），∴ a ∥ b。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">依据写错</button>
                <button type="button" data-ok="1">循环论证：先用「a ∥ b」得角相等，再用角相等证「a ∥ b」</button>
                <button type="button" data-ok="0">条件没用全</button>
                <div class="pick__fb" data-fb="性质不能用来证平行；要用判定。">性质不能用来证平行；要用判定。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③ 同旁内角写相等</div>
                <div class="wp-b">∵ a ∥ b，∴ ∠1 = ∠2（两直线平行，同旁内角相等）。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">概念错：同旁内角是互补，不是相等</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="两直线平行，同旁内角互补：∠1 + ∠2 = 180°。">两直线平行，同旁内角互补：∠1 + ∠2 = 180°。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④ 拐点凭图</div>
                <div class="wp-b">由图可知 ∠BED = ∠B + ∠D。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="1">凭图臆断：没有作辅助线，也没有依据</button>
                <button type="button" data-ok="0">循环论证</button>
                <div class="pick__fb" data-fb="拐点问题必须作平行线，把 ∠BED 拆成两段，才能用性质。">拐点问题必须作平行线，把 ∠BED 拆成两段，才能用性质。</div>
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
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>用性质证平行</h3><p>性质是「已知平行」之后用的；要证平行只能用判定。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>依据与方向不符</h3><p>条件、结论的顺序变了，依据的文字顺序也要跟着变。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>同旁内角写相等</h3><p>两直线平行，同旁内角<b>互补</b>，和为 180°。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>拐点不作辅助线</h3><p>直接写 ∠BED = ∠B + ∠D 没有依据；必须先作 EF ∥ AB。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>两直线平行，同位角相等、内错角相等、同旁内角互补</b>；<b>性质的方向是「平行 ⇒ 角」</b>；<b>拐点问题过拐点作平行线</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>用性质证平行；依据写反；同旁内角写相等；拐点不作辅助线。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2024 第 7 题（3 分）：由 ∠AOM = ∠B 得 OM ∥ BC（判定），再由 <b>两直线平行，同旁内角互补</b>得 ∠OMC + ∠C = 180°（性质），一步判定、一步性质。<br>
        2021 第 11 题（3 分）：一副三角板摆放，BC ∥ EF，求 ∠ADE——先用性质把角搬到一起，再算。
      </div>
      <p class="transfer"><b>命题落点：</b>性质多以「求角度」出现，是三角形内角和、四边形证明的常用一步；拐点模型在八上、九上会反复出现。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. a ∥ b，∠1 与 ∠2 是同位角，∠1 = 65°，则 ∠2 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 25°</button>
          <button type="button" data-ok="1">B. 65°</button>
          <button type="button" data-ok="0">C. 115°</button>
          <button type="button" data-ok="0">D. 135°</button>
        </div>
        <div class="q__fb"><b>解析：</b>两直线平行，同位角相等。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. a ∥ b，∠1 与 ∠2 是同旁内角，∠1 = 70°，则 ∠2 =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 70°</button>
          <button type="button" data-ok="1">B. 110°</button>
          <button type="button" data-ok="0">C. 20°</button>
          <button type="button" data-ok="0">D. 140°</button>
        </div>
        <div class="q__fb"><b>解析：</b>两直线平行，同旁内角互补，180° − 70° = 110°。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 下列推理正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∵ ∠1 = ∠2，∴ a ∥ b（两直线平行，内错角相等）</button>
          <button type="button" data-ok="1">B. ∵ a ∥ b，∴ ∠1 = ∠2（两直线平行，内错角相等）</button>
          <button type="button" data-ok="0">C. ∵ a ∥ b，∴ ∠1 = ∠2（两直线平行，同旁内角相等）</button>
          <button type="button" data-ok="0">D. ∵ a ∥ b，∴ ∠1 + ∠2 = 180°（内错角互补）</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 方向反了；C、D 把同旁内角与内错角弄混。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. AB ∥ CD，点 E 在两条平行线之间，∠B = 40°，∠D = 30°，则 ∠BED =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 10°</button>
          <button type="button" data-ok="1">B. 70°</button>
          <button type="button" data-ok="0">C. 80°</button>
          <button type="button" data-ok="0">D. 140°</button>
        </div>
        <div class="q__fb"><b>解析：</b>过 E 作 EF ∥ AB，∠BED = ∠B + ∠D = 70°。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. OM ∥ BC，∠C = 70°，则 ∠OMC =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 70°</button>
          <button type="button" data-ok="1">B. 110°</button>
          <button type="button" data-ok="0">C. 20°</button>
          <button type="button" data-ok="0">D. 140°</button>
        </div>
        <div class="q__fb"><b>解析：</b>∠OMC 与 ∠C 是同旁内角，两直线平行，同旁内角互补，180° − 70° = 110°（2024 长春第 7 题同款）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.2.3</h2>
  <p>2024 人教版七下第 7 章 7.2.3（p22），教材约 2 课时。核对日期 2026-11-30。判定之后立刻上性质，两节要连起来教，镜像表一次画全。</p>

  <h3>本节目标</h3>
  <p>掌握三个性质；分清性质与判定的方向；会用「过拐点作平行线」；能挑出四类错证。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「上一节我们由角得平行，这一节反过来：已知平行，能得什么角？三种。注意，前提是『已知平行』。把前提拿掉，三条结论一起失效。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「性质的前提是什么？」期望：两直线平行。</li>
    <li>「同旁内角相等吗？」期望：不，互补。</li>
    <li>「能用性质证平行吗？」期望：不能，那是循环。</li>
    <li>「拐点问题第一步做什么？」期望：过拐点作平行线。</li>
    <li>「只作 EF ∥ AB 够吗？」期望：不够，还要由推论得 EF ∥ CD。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：三种性质切换，再拖 b 破坏前提。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s04" data-note="易错例：L4 四份错证，重点讲循环论证。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s03" data-note="挑战例：拖 E 改变拐点位置，再作辅助线。">挑战例</button>
  </div>
  <p id="presetNote">标准例：三种性质；易错例：四类错证；挑战例：拐点。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「同旁内角相等。」→ 用滑块把两个同旁内角调到相等，看是否平行。</li>
    <li>「拐点直接相加。」→ 追问：凭什么相加？辅助线在哪？</li>
    <li>「∵ a∥b ∴ ∠1=∠2（内错角相等，两直线平行）。」→ 依据和方向不一致，要求重写。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书把 7.2.2 的镜像表补成完整两列，再用红笔圈出「性质」一列。题单 8 题：三性质各 2 题、拐点 1 题、辨析 1 题。</p>

  <h3>课后 1 题</h3>
  <p>AB ∥ CD，∠B = 2∠D，∠BED = 120°，求 ∠D。由 ∠B + ∠D = 120°，3∠D = 120°，∠D = 40°。</p>

  <h3>长春落点</h3>
  <p>2024 第 7 题用「两直线平行，同旁内角互补」得 ∠OMC + ∠C = 180°；2021 第 11 题三角板 BC ∥ EF 求角。性质是求角度的主力工具。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
  #turnStage circle.handle { cursor: grab; }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  /* 01 性质 */
  var svg = $("propStage");
  if (svg) {
    var OX = 240, AY = 100, QY = 210, R = 250, CY = 155;
    var g = C6.svg("g", {}, svg);
    C6.svg("line", { x1: 12, y1: AY, x2: 468, y2: AY, stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var lineB = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g);
    var lineC = C6.svg("line", { stroke: "#83401a", "stroke-width": 2.6 }, g);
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
      var pn = C6.polar(cx, cy, 40, mid), pv = C6.polar(cx, cy, 58, mid);
      o.num.setAttribute("x", pn[0]); o.num.setAttribute("y", pn[1] + 5);
      o.num.textContent = label;
      o.val.setAttribute("x", pv[0]); o.val.setAttribute("y", pv[1] + 4);
      o.val.textContent = Math.round(deg) + "°";
    }
    var pmode = "same";
    function show(o, on) { o.g.setAttribute("display", on ? "inline" : "none"); }

    function updP() {
      var th = Number($("pcutSlider").value);
      var de = Number($("pbreakSlider").value);
      $("pcutVal").textContent = th + "°";
      $("pbreakVal").textContent = de + "°";
      var tr = th * Math.PI / 180, dr = de * Math.PI / 180;
      var cosT = Math.cos(tr), sinT = Math.sin(tr), cosD = Math.cos(dr), sinD = Math.sin(dr);

      lineC.setAttribute("x1", C6.polar(OX, CY, R, th)[0]);
      lineC.setAttribute("y1", C6.polar(OX, CY, R, th)[1]);
      lineC.setAttribute("x2", C6.polar(OX, CY, R, th + 180)[0]);
      lineC.setAttribute("y2", C6.polar(OX, CY, R, th + 180)[1]);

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

      put(A1, Ax, AY, 0, th, th, "∠1");
      put(A3, Ax, AY, 180, 180 + th, th, "∠3");
      put(B1, Bx, By, de, th, th - de, "∠2");
      put(B2, Bx, By, th, 180 + de, 180 - th + de, "∠5");

      show(A1, pmode === "same");
      show(A3, pmode !== "same");
      show(B1, pmode !== "co");
      show(B2, pmode === "co");

      var box = $("propReadout");
      box.classList.toggle("is-bad", de !== 0);
      if (pmode === "same") {
        box.innerHTML = (de === 0 ? "∵ a ∥ b，∴ ∠1 = ∠2 = " + fmt(th) + "°" : "a 与 b 不平行：∠1 = " + fmt(th) + "°，∠2 = " + fmt(th - de) + "°，不相等") +
          "<small>两直线平行，同位角相等</small>";
      } else if (pmode === "alt") {
        box.innerHTML = (de === 0 ? "∵ a ∥ b，∴ ∠3 = ∠2 = " + fmt(th) + "°" : "a 与 b 不平行：∠3 = " + fmt(th) + "°，∠2 = " + fmt(th - de) + "°，不相等") +
          "<small>两直线平行，内错角相等</small>";
      } else {
        box.innerHTML = (de === 0 ? "∵ a ∥ b，∴ ∠3 + ∠5 = " + fmt(th) + "° + " + fmt(180 - th) + "° = 180°" : "a 与 b 不平行：∠3 + ∠5 = " + fmt(th) + "° + " + fmt(180 - th + de) + "° = " + fmt(180 + de) + "°，不互补") +
          "<small>两直线平行，同旁内角互补</small>";
      }

      tag.setAttribute("x", 402); tag.setAttribute("y", 296);
      tag.textContent = de === 0 ? "a ∥ b（已知）" : "a 与 b 不平行";
      tag.setAttribute("fill", de === 0 ? "#4f6b3a" : "#a33b24");
    }
    document.querySelectorAll("#propBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        pmode = b.getAttribute("data-pmode");
        document.querySelectorAll("#propBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        updP();
      });
    });
    $("pcutSlider").addEventListener("input", updP);
    $("pbreakSlider").addEventListener("input", updP);
    updP();
  }

  /* 03 拐点 */
  var s3 = $("turnStage");
  if (s3) {
    var Bx0 = 180, By0 = 70, Dx0 = 430, Dy0 = 270;
    var ex = 240, ey = 170;
    var g3 = C6.svg("g", {}, s3);
    var abLine = C6.svg("line", { x1: 50, y1: By0, x2: 210, y2: By0, stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    var dcLine = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    var beLine = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.4 }, g3);
    var deLine = C6.svg("line", { stroke: "#a3541f", "stroke-width": 2.4 }, g3);
    var helper = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 2, "stroke-dasharray": "7 5", opacity: "0" }, g3);
    /* 纸色描边垫在字下面，标签压在线上也读得清（投影模式同样适用） */
    function txt(attrs, parent) {
      attrs.stroke = "#fffdf8"; attrs["stroke-width"] = 3; attrs["paint-order"] = "stroke";
      return C6.svg("text", attrs, parent);
    }
    var helperLab = txt({ "font-size": 13, "font-weight": 600, fill: "#4f6b3a", opacity: "0" }, g3);
    helperLab.textContent = "F";

    function mkA3(color) {
      var gg = C6.svg("g", {}, g3);
      return {
        g: gg,
        arc: C6.svg("path", { fill: "none", stroke: color, "stroke-width": 2.2 }, gg),
        name: txt({ "font-size": 13, "font-weight": 600, fill: color, "text-anchor": "middle" }, gg),
        val: txt({ "font-size": 11.5, fill: color, "text-anchor": "middle" }, gg)
      };
    }
    var aB = mkA3("#cd6a2e"), aD = mkA3("#4f6b3a"), aE = mkA3("#a33b24");
    aB.name.textContent = "∠B"; aD.name.textContent = "∠D"; aE.name.textContent = "∠E";
    /* 辅助线分出的两块角：颜色与 ∠B、∠D 对应，随 E 实时更新 */
    var aBEF = mkA3("#cd6a2e"), aDEF = mkA3("#4f6b3a");
    aBEF.name.textContent = "∠BEF"; aDEF.name.textContent = "∠DEF";
    aBEF.g.setAttribute("opacity", "0"); aDEF.g.setAttribute("opacity", "0");

    var handle = C6.svg("circle", { cx: ex, cy: ey, r: 9, fill: "#83401a", stroke: "#fffdf8", "stroke-width": 2, class: "handle" }, g3);
    var labE = txt({ "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g3);
    labE.textContent = "E";
    var labA2 = txt({ x: 44, y: By0 - 8, "font-size": 13, fill: "#96886f" }, g3);
    labA2.textContent = "A";
    var labB2 = txt({ x: 214, y: By0 - 8, "font-size": 13, fill: "#96886f" }, g3);
    labB2.textContent = "B";
    var labC2 = txt({ "font-size": 13, fill: "#96886f" }, g3);
    labC2.textContent = "C";
    var labD2 = txt({ x: Dx0 + 4, y: Dy0 + 20, "font-size": 13, fill: "#96886f" }, g3);
    labD2.textContent = "D";

    function dir(x1, y1, x2, y2) {
      var a = Math.atan2(-(y2 - y1), x2 - x1) * 180 / Math.PI;
      return a < 0 ? a + 360 : a;
    }
    function gap(a, b) {
      var d = Math.abs(a - b) % 360;
      return d > 180 ? 360 - d : d;
    }
    /* 两条射线夹出的劣角的角平分线方向 */
    function bis(a, b) {
      var s = (b - a + 360) % 360;
      return s <= 180 ? (a + s / 2) % 360 : (b + (360 - s) / 2) % 360;
    }
    function arcBetween(o, cx, cy, r, d1, d2, deg, rn, rv) {
      var a = d1, b = d2;
      var delta = (b - a + 360) % 360;
      if (delta > 180) { var t = a; a = b; b = t; delta = 360 - delta; }
      var p1 = C6.polar(cx, cy, r, a), p2 = C6.polar(cx, cy, r, a + delta);
      o.arc.setAttribute("d", "M" + p1[0] + " " + p1[1] + " A" + r + " " + r + " 0 " + (delta > 180 ? 1 : 0) + " 0 " + p2[0] + " " + p2[1]);
      var mid = a + delta / 2;
      var pn = C6.polar(cx, cy, rn, mid), pv = C6.polar(cx, cy, rv, mid);
      o.name.setAttribute("x", pn[0]); o.name.setAttribute("y", pn[1] + 4);
      o.val.setAttribute("x", pv[0]); o.val.setAttribute("y", pv[1] + 4);
      o.val.textContent = Math.round(deg) + "°";
    }

    function updT() {
      var d = Number($("cdSlide").value);
      $("cdVal").textContent = d + "°";
      var Cd = 180 - d;
      var Cx = Dx0 + 130 * Math.cos(Cd * Math.PI / 180);
      var Cy = Dy0 - 130 * Math.sin(Cd * Math.PI / 180);
      dcLine.setAttribute("x1", Cx); dcLine.setAttribute("y1", Cy);
      dcLine.setAttribute("x2", Dx0 + 30); dcLine.setAttribute("y2", Dy0 + 30 * Math.sin(d * Math.PI / 180));
      labC2.setAttribute("x", Cx + 6); labC2.setAttribute("y", Cy - 8);

      beLine.setAttribute("x1", Bx0); beLine.setAttribute("y1", By0);
      beLine.setAttribute("x2", ex); beLine.setAttribute("y2", ey);
      deLine.setAttribute("x1", Dx0); deLine.setAttribute("y1", Dy0);
      deLine.setAttribute("x2", ex); deLine.setAttribute("y2", ey);
      handle.setAttribute("cx", ex); handle.setAttribute("cy", ey);

      var dBA = 180, dBE = dir(Bx0, By0, ex, ey);
      var dB = gap(dBA, dBE);
      var dDC = Cd, dDE = dir(Dx0, Dy0, ex, ey);
      var dD = gap(dDC, dDE);
      var dEB = dir(ex, ey, Bx0, By0), dED = dir(ex, ey, Dx0, Dy0);
      var dE = gap(dEB, dED);

      /* ∠BED 的开口朝向：看劣角的角平分线偏右还是偏左，EF 就往那边画 */
      var efDir = Math.cos(bis(dEB, dED) * Math.PI / 180) >= 0 ? 0 : 180;
      var dEBF = gap(dEB, efDir), dDEF = gap(efDir, dED);
      /* E 在 BD 下方时 ∠B + ∠D = ∠BED；拖到上方则变成三者和 360° */
      var below = (Dx0 - Bx0) * (ey - By0) - (Dy0 - By0) * (ex - Bx0) > 0;
      var helperOn = helper.getAttribute("opacity") === "1";

      /* E 点字母标在辅助线的另一侧，不压住 EF 与分角弧 */
      labE.setAttribute("x", ex + (efDir === 0 ? -20 : 20));
      labE.setAttribute("y", ey + 2);

      arcBetween(aB, Bx0, By0, 26, dBA, dBE, dB, 40, 56);
      arcBetween(aD, Dx0, Dy0, 26, dDC, dDE, dD, 40, 66);
      arcBetween(aE, ex, ey, 24, dEB, dED, dE, 36, 64);

      /* E 贴近 B 或 D 时，分角的名字会和那边的角标挤在一起，退成只留度数 */
      var pbN = C6.polar(Bx0, By0, 40, bis(dBA, dBE));
      var pdN = C6.polar(Dx0, Dy0, 40, bis(dDC, dDE));
      /* 分角的角标：宽角写成一行「∠BEF 121°」，夹角太窄（<45°）只写度数，
         否则横排的字会横穿两条夹边；名字在下面读数里给出 */
      var rBEF = dEBF >= 45 ? 48 : 60, rDEF = dDEF >= 45 ? 48 : 60;
      var peB = C6.polar(ex, ey, rBEF, bis(dEB, efDir));
      var peD = C6.polar(ex, ey, rDEF, bis(efDir, dED));
      var tightB = Math.abs(pbN[0] - peB[0]) < 42 && Math.abs(pbN[1] - peB[1]) < 14;
      var tightD = Math.abs(pdN[0] - peD[0]) < 42 && Math.abs(pdN[1] - peD[1]) < 14;
      if (tightB) rBEF = 42;
      if (tightD) rDEF = 42;

      arcBetween(aBEF, ex, ey, 34, dEB, efDir, dEBF, rBEF, rBEF);
      arcBetween(aDEF, ex, ey, 34, efDir, dED, dDEF, rDEF, rDEF);
      aBEF.val.setAttribute("opacity", "0");
      aDEF.val.setAttribute("opacity", "0");
      aBEF.name.textContent = (dEBF >= 45 && !tightB ? "∠BEF " : "") + Math.round(dEBF) + "°";
      aDEF.name.textContent = (dDEF >= 45 && !tightD ? "∠DEF " : "") + Math.round(dDEF) + "°";
      aBEF.g.setAttribute("opacity", helperOn ? "1" : "0");
      aDEF.g.setAttribute("opacity", helperOn ? "1" : "0");
      aE.name.setAttribute("opacity", helperOn ? "0" : "1");
      aE.val.setAttribute("opacity", helperOn ? "0" : "1");

      helper.setAttribute("x1", ex); helper.setAttribute("y1", ey);
      helper.setAttribute("x2", efDir === 0 ? 474 : 6); helper.setAttribute("y2", ey);
      helperLab.setAttribute("x", efDir === 0 ? 466 : 14);
      helperLab.setAttribute("y", ey - 7);
      helper.setAttribute("opacity", helperOn ? "1" : "0");
      helperLab.setAttribute("opacity", helperOn ? "1" : "0");

      var box = $("turnReadout");
      var r0 = Math.round;
      var sub;
      if (d !== 0) {
        sub = helperOn
          ? "∠BEF = " + r0(dEBF) + "° ≠ ∠B = " + r0(dB) + "°，辅助线也救不了"
          : "∠B + ∠D = " + r0(dB + dD) + "° ≠ ∠BED：AB 与 CD 不平行";
      } else if (helperOn) {
        sub = below
          ? "∠BEF = " + r0(dEBF) + "° = ∠B，∠DEF = " + r0(dDEF) + "° = ∠D，两段相加就是 ∠BED"
          : "∠BEF = " + r0(dEBF) + "°，∠DEF = " + r0(dDEF) + "°：各补成 180°";
      } else {
        sub = below ? "∠B + ∠D = ∠BED" : "E 在 BD 上方：∠B + ∠D + ∠BED = 360°";
      }
      box.classList.toggle("is-bad", d !== 0);
      box.innerHTML = "∠B = " + r0(dB) + "°，∠D = " + r0(dD) + "°，∠BED = " + r0(dE) + "°" + "<small>" + sub + "</small>";
    }

    var dragging = false, pt = s3.createSVGPoint();
    function toSvg(evt) {
      pt.x = evt.clientX; pt.y = evt.clientY;
      var m = s3.getScreenCTM();
      return m ? pt.matrixTransform(m.inverse()) : { x: ex, y: ey };
    }
    handle.addEventListener("pointerdown", function (e) {
      dragging = true;
      if (handle.setPointerCapture) handle.setPointerCapture(e.pointerId);
      e.preventDefault();
    });
    s3.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      var p = toSvg(e);
      ex = C6.clamp(p.x, 196, 330);
      ey = C6.clamp(p.y, 118, 238);
      updT();
    });
    s3.addEventListener("pointerup", function () { dragging = false; });
    s3.addEventListener("pointerleave", function () { dragging = false; });

    $("helperBtn").addEventListener("click", function () {
      var on = helper.getAttribute("opacity") === "1";
      helper.setAttribute("opacity", on ? "0" : "1");
      $("helperBtn").classList.toggle("is-on", !on);
      updT();
    });
    $("cdSlide").addEventListener("input", updT);
    updT();
  }
})();
"""
