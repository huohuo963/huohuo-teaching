# -*- coding: utf-8 -*-
"""7.4 平移"""

TITLE = "平移"
SUBTITLE = "平移是「整体沿同一方向移动同一距离」：形状、大小都不变，对应点连线平行且相等。"

GOAL = "本节追四件事：理解平移的方向与距离；掌握平移的三条性质；会在网格上作平移图形；能用「由平移得…」写依据，并挑出「只移动一个点」这类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平移：整体移动，形状大小不变</h2></div>
    <p class="sec-sub">拖动 A′ 改变平移的方向和距离，看原图与像的边长、角度是否改变。</p>
    <div class="card">
      <div class="stage"><svg id="transStage" viewBox="0 0 480 340" role="img" aria-label="三角形平移"></svg></div>
      <div class="readout" id="transReadout">向右 60、向下 40，平移距离 72<small>原图与像的形状、大小完全相同</small></div>
      <div class="blankwrap">
        <button class="btn" type="button" id="breakBtn">只把 C′ 挪开试试</button>
      </div>
      <p class="note"><b>平移的两个要素：</b>方向 + 距离。只说「移动了」不够，必须说清「沿什么方向、移动多远」。</p>
      <p class="note"><b>把 C′ 挪开：</b>三角形被拉变形了，对应点连线也不再平行——这已经不是平移。平移要求<b>每个点</b>都按同一个向量移动。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>三条性质：对应点、对应线段、对应角</h2></div>
    <p class="sec-sub">拖动 A′，AA′、BB′、CC′ 始终平行且相等——它们都等于同一个平移向量。</p>
    <div class="card">
      <div class="stage"><svg id="propStage" viewBox="0 0 480 340" role="img" aria-label="平移的性质"></svg></div>
      <div class="readout" id="propReadout">AA′ = BB′ = CC′ = 72，且三条线互相平行<small>对应点所连的线段平行且相等</small></div>
      <table class="mirror mirror--strong">
        <tr><th>对象</th><th>平移后的关系</th><th>几何语言</th></tr>
        <tr><td>对应点</td><td>连线平行（或共线）且相等</td><td>AA′ ∥ BB′，AA′ = BB′</td></tr>
        <tr><td>对应线段</td><td>平行（或共线）且相等</td><td>AB ∥ A′B′，AB = A′B′</td></tr>
        <tr><td>对应角</td><td>相等</td><td>∠A = ∠A′</td></tr>
        <tr><td>整体</td><td>形状、大小都不变</td><td>△ABC ≌ △A′B′C′</td></tr>
      </table>
      <p class="note"><b>「或共线」不能漏：</b>沿水平方向平移时，AA′ 与 BB′ 可能落在同一条水平线上，这时说「平行」不准确，要说「平行或在同一条直线上」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>网格平移与坐标</h2></div>
    <p class="sec-sub">网格上平移，就是每个关键点都按同样的格数移动。点按钮看对应关系。</p>
    <div class="card">
      <div class="stage"><svg id="gridStage" viewBox="0 0 480 300" role="img" aria-label="网格上的平移"></svg></div>
      <div class="opt-row" id="gridBtns">
        <button type="button" class="is-on" data-step="0">原图</button>
        <button type="button" data-step="1">向右 3 格</button>
        <button type="button" data-step="2">再向上 2 格</button>
      </div>
      <div class="readout" id="gridReadout">四边形 ABCD 停在原处<small>点「向右 3 格」开始平移</small></div>
      <p class="note"><b>坐标规律（为 9.2.2 铺垫）：</b>向右平移 a 个单位，横坐标加 a；向上平移 b 个单位，纵坐标加 b；向左、向下则减。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">平移的证明很短，但「由平移得」这四个字必须写出来。</p>
    <div class="card">
      <div class="ladder" data-ladder>
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>对应点用同样的字母加撇。</b>A → A′，B → B′，C → C′；连线一律画虚线，避免与原图混淆。</p>
          <p class="qline mt">图上要表示「△ABC 平移得到 △A′B′C′」，最规范的做法是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">两个三角形用不同线型，对应顶点标 A 与 A′、B 与 B′、C 与 C′，并连 AA′、BB′、CC′</button>
            <button type="button" data-ok="0">只画两个一样的三角形，不标字母</button>
            <button type="button" data-ok="0">把对应点用实线连起来，不标撇</button>
            <div class="pick__fb" data-fb="对应关系靠字母和连线体现；没有 A′，就说不清谁是谁的像。">对应关系靠字母和连线体现；没有 A′，就说不清谁是谁的像。</div>
          </div>
          <p class="qline mt">2. 图上 AA′ 与 BB′ 被画成了两条方向不同的线段。这还能叫平移吗？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">能，只要图形一样大</button>
            <button type="button" data-ok="1">不能，平移要求每个点都按同一个向量移动</button>
            <div class="pick__fb" data-fb="对应点连线必须平行且相等；方向不同就不是同一个平移向量。">对应点连线必须平行且相等；方向不同就不是同一个平移向量。</div>
          </div>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>平移后的推理，几乎都是「由平移得…」。</b></p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">△A′B′C′ 由 △ABC 平移得到</div><div data-l="所以">AA′ ∥ BB′，AA′ = BB′</div><div data-l="依据">平移的性质</div></div>
            <div class="proof__row"><div data-l="因为">△A′B′C′ 由 △ABC 平移得到</div><div data-l="所以">AB ∥ A′B′，AB = A′B′</div><div data-l="依据">平移的性质</div></div>
            <div class="proof__row"><div data-l="因为">△A′B′C′ 由 △ABC 平移得到</div><div data-l="所以">∠A = ∠A′，∠B = ∠B′</div><div data-l="依据">平移的性质</div></div>
          </div>
          <p class="note"><b>三行同一个前提：</b>「由平移得到」。先把这句话写出来，后面的结论才站得住。</p>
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
              <p>△A′B′C′ 由 △ABC 沿射线 AA′ 方向平移得到。填空。</p>
              <p class="qline mt">
                ∵ △A′B′C′ 由 △ABC 平移得到，<br>
                ∴ AA′ ∥ BB′，AA′ = BB′（
                <select class="blank" data-ans="平移的性质">
                  <option value="">依据</option>
                  <option value="平移的性质">平移的性质</option>
                  <option value="平行公理的推论">平行公理的推论</option>
                  <option value="全等三角形的性质">全等三角形的性质</option>
                </select>）。<br>
                又 ∵ 平移不改变图形的形状和大小，<br>
                ∴ △ABC ≌ △A′B′C′（
                <select class="blank" data-ans="平移的定义">
                  <option value="">依据</option>
                  <option value="平移的定义">平移的定义</option>
                  <option value="平移的性质">平移的性质</option>
                  <option value="等量代换">等量代换</option>
                </select>）。
              </p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>点 A(1, 2) 平移后得到 A′(4, 6)，点 B 的坐标是 (3, 1)。求 B′ 的坐标。补中间一步。</p>
              <p class="qline mt">由 A(1, 2) → A′(4, 6) 知：横坐标加 3，纵坐标加 4。<br>（ ？ ）<br>∴ B′(6, 5)。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∵ B(3, 1)，横坐标 3 + 3 = 6，纵坐标 1 + 4 = 5</button>
                <button type="button" data-ok="0">∵ B(3, 1)，横坐标 3 + 4 = 7，纵坐标 1 + 3 = 4</button>
                <button type="button" data-ok="0">∵ 平移距离相同，∴ B′ 与 A′ 重合</button>
                <div class="pick__fb" data-fb="每一个点都按同一个向量（+3, +4）移动，横纵不能对调。">每一个点都按同一个向量（+3, +4）移动，横纵不能对调。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>把 △ABC 向右平移 3 格、向上平移 2 格得到 △A′B′C′。请写出图中所有相等的线段与平行的线段，并说明依据。写完对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="平移|平行|相等|AA′|AB" data-labels="平移（前提）|平行（结论）|相等（结论）|AA′（对应点连线）|AB（对应线段）">自检：我缺了哪一项</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ △A′B′C′ 由 △ABC 平移得到，<br>
                ∴ AA′ ∥ BB′ ∥ CC′，且 AA′ = BB′ = CC′（平移的性质）。<br>
                ∴ AB ∥ A′B′，BC ∥ B′C′，AC ∥ A′C′，且 AB = A′B′，BC = B′C′，AC = A′C′（平移的性质）。<br>
                ∴ ∠A = ∠A′，∠B = ∠B′，∠C = ∠C′（平移的性质）。
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <div class="wrongproof">
                <div class="wp-t">错证 ①</div>
                <div class="wp-b">AA′ = BB′，所以 △A′B′C′ 是 △ABC 平移得到的。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">条件没用全：还缺「AA′ ∥ BB′」（方向相同）</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="只相等不平行，可能是旋转或翻折得到的；平移要求方向也一致。">只相等不平行，可能是旋转或翻折得到的；平移要求方向也一致。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ②</div>
                <div class="wp-b">图形从左边移到了右边，所以是平移。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="1">概念错：平移要求每个点按同一方向、同一距离移动，不只是「位置变了」</button>
                <button type="button" data-ok="0">依据写错</button>
                <div class="pick__fb" data-fb="「移动了」太笼统；要能说出方向和距离，并保证整体一致。">「移动了」太笼统；要能说出方向和距离，并保证整体一致。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ③</div>
                <div class="wp-b">平移后，对应角互补，所以 ∠A + ∠A′ = 180°。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">概念错：平移后对应角相等，不是互补</button>
                <button type="button" data-ok="0">条件没用全</button>
                <button type="button" data-ok="0">凭图臆断</button>
                <div class="pick__fb" data-fb="平移不改变角的大小：∠A = ∠A′。">平移不改变角的大小：∠A = ∠A′。</div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 ④</div>
                <div class="wp-b">平移后图形变大了，所以对应线段不相等。</div>
              </div>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">概念错：平移不改变形状和大小，对应线段相等</button>
                <button type="button" data-ok="0">循环论证</button>
                <button type="button" data-ok="0">依据正确</button>
                <div class="pick__fb" data-fb="平移是「刚性」的：形状、大小都不变，只有位置变。">平移是「刚性」的：形状、大小都不变，只有位置变。</div>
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
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>只说「移动了」</h3><p>平移必须说清方向与距离，两个要素缺一不可。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>对应点连线只写相等</h3><p>要写「平行（或共线）且相等」，方向与长度都要说。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把平移当放大</h3><p>平移不改变形状和大小，对应线段、对应角都不变。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>坐标加减弄反</h3><p>向右加横坐标，向上加纵坐标；左右管 x，上下管 y。</p></div>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>平移 = 整体沿同一方向移动同一距离</b>；<b>对应点连线平行且相等，对应线段、对应角都不变</b>；<b>平移后的推理要写「由平移得」</b>。
      <p class="transfer"><b>最容易丢分的地方：</b>只写相等不写平行；把平移当放大；坐标加减弄反；说不出方向与距离。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2021 第 13 题（3 分）：等腰直角三角形 AOB 沿 x 轴正方向连续平移，每次平移的距离相同，求 B₂ 的坐标——考的不是概念辨析，而是「每次平移向量相同，逐次累加」。<br>
        2024 第 7 题虽然不考平移，但「由作图得…」与「由平移得…」是同一种写法：先说来源，再得结论。
      </div>
      <p class="transfer"><b>命题落点：</b>平移在长春卷里以 1 道填空（3 分）出现，常与坐标结合；九上「旋转」「轴对称」会与它并列考「图形变化」。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">07</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 平移后，图形的形状和大小（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 都改变</button>
          <button type="button" data-ok="0">B. 形状不变，大小改变</button>
          <button type="button" data-ok="1">C. 都不变</button>
          <button type="button" data-ok="0">D. 大小不变，形状改变</button>
        </div>
        <div class="q__fb"><b>解析：</b>平移是整体移动，不改变形状和大小，只改变位置。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 平移改变的是图形的（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 形状</button>
          <button type="button" data-ok="0">B. 大小</button>
          <button type="button" data-ok="1">C. 位置</button>
          <button type="button" data-ok="0">D. 角度</button>
        </div>
        <div class="q__fb"><b>解析：</b>只有位置改变，形状、大小、角度都不变。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 平移后，对应点所连线段的关系是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 只相等</button>
          <button type="button" data-ok="0">B. 只平行</button>
          <button type="button" data-ok="1">C. 平行（或在同一条直线上）且相等</button>
          <button type="button" data-ok="0">D. 互相垂直</button>
        </div>
        <div class="q__fb"><b>解析：</b>所有对应点按同一个向量移动，所以连线方向一致、长度相同。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 点 A(1, 2) 向右平移 3 个单位、向上平移 2 个单位，得到的点是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. (4, 4)</button>
          <button type="button" data-ok="0">B. (4, 5)</button>
          <button type="button" data-ok="0">C. (3, 4)</button>
          <button type="button" data-ok="0">D. (5, 4)</button>
        </div>
        <div class="q__fb"><b>解析：</b>横坐标 1 + 3 = 4，纵坐标 2 + 2 = 4，得到 (4, 4)。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 一个图形连续两次平移，每次平移的距离相同。下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 每次的平移向量相同，对应点逐次移动相同距离</button>
          <button type="button" data-ok="0">B. 第二次平移的距离是第一次的 2 倍</button>
          <button type="button" data-ok="0">C. 两次平移后图形变大</button>
          <button type="button" data-ok="0">D. 两次平移的方向可以不同</button>
        </div>
        <div class="q__fb"><b>解析：</b>题目说「每次平移的距离相同」，方向也相同，所以是同一个向量逐次累加（2021 长春第 13 题同款）。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 7.4</h2>
  <p>2024 人教版七下第 7 章 7.4（p33），教材约 1 课时。核对日期 2026-11-30。本章最后一节，把「图形变化」的门打开，为九上旋转、轴对称做铺垫。</p>

  <h3>本节目标</h3>
  <p>理解平移的方向与距离；掌握三条性质；会在网格上作平移；能用「由平移得」写依据。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「平移就是整个图形一起走：每个点都朝同一个方向、走同样的距离。所以图形不会变形，也不会变大变小，只是换了个位置。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「平移要几个要素？」期望：方向、距离。</li>
    <li>「对应点连线有什么关系？」期望：平行（或共线）且相等。</li>
    <li>「平移后角会变吗？」期望：不变。</li>
    <li>「只把一个顶点挪开，还是平移吗？」期望：不是，整体必须一致。</li>
    <li>「向右 3 格、向上 2 格，坐标怎么变？」期望：(x+3, y+2)。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s01" data-note="标准例：拖 A′ 看形状不变。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s01" data-note="易错例：点「只把 C′ 挪开」，看什么被破坏。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s03" data-note="挑战例：网格两次平移，说坐标变化。">挑战例</button>
  </div>
  <p id="presetNote">标准例：拖 A′；易错例：挪开 C′；挑战例：网格与坐标。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「图形动了就是平移。」→ 追问方向、距离是否每个点都一样。</li>
    <li>「AA′ = BB′，所以是平移。」→ 还缺平行。</li>
    <li>「向右 3 格，纵坐标加 3。」→ 回到「左右管 x，上下管 y」。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书四行：定义（方向+距离）、性质（点、线段、角）、坐标规律、书写模板「由平移得」。题单 6 题：概念、性质、网格作图、坐标、L4、2021 真题。</p>

  <h3>课后 1 题</h3>
  <p>把点 A(−2, 3) 先向右平移 4 个单位，再向下平移 5 个单位，求最终坐标。(2, −2)。</p>

  <h3>长春落点</h3>
  <p>2021 第 13 题（3 分）：等腰直角三角形沿 x 轴正方向连续平移，每次距离相同，求 B₂ 坐标——考「平移向量相同，逐次累加」。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

EXTRA_CSS = r"""
  .badge-live { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-family: var(--sans); }
  .badge-live.yes { background: #e4ecdb; color: var(--ok); }
  #transStage circle.handle, #propStage circle.handle { cursor: grab; }
"""

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  var A = [110, 235], B = [190, 235], C = [130, 165];
  var dx = 90, dy = -35, broken = false;

  function drawGrid(g) {
    var i;
    for (i = 0; i <= 480; i += 40) {
      C6.svg("line", { x1: i, y1: 0, x2: i, y2: 340, stroke: "#e8dcc4", "stroke-width": 1 }, g);
    }
    for (i = 0; i <= 340; i += 40) {
      C6.svg("line", { x1: 0, y1: i, x2: 480, y2: i, stroke: "#e8dcc4", "stroke-width": 1 }, g);
    }
  }
  function triPts(p, q, r) { return p[0] + "," + p[1] + " " + q[0] + "," + q[1] + " " + r[0] + "," + r[1]; }

  /* 01 平移主体 */
  var s1 = $("transStage");
  if (s1) {
    var g1 = C6.svg("g", {}, s1);
    drawGrid(g1);
    var orig = C6.svg("polygon", { points: triPts(A, B, C), fill: "#f3e6cd", stroke: "#a3541f", "stroke-width": 2.6 }, g1);
    var img = C6.svg("polygon", { fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.6, "stroke-dasharray": "7 5" }, g1);
    var va = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "5 4" }, g1);
    var vb = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "5 4" }, g1);
    var vc = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 1.8, "stroke-dasharray": "5 4" }, g1);
    var la = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g1);
    var lb = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g1);
    var lc = C6.svg("text", { "font-size": 14, fill: "#5f5443", "text-anchor": "middle" }, g1);
    var la2 = C6.svg("text", { "font-size": 14, fill: "#a3541f", "text-anchor": "middle" }, g1);
    var lb2 = C6.svg("text", { "font-size": 14, fill: "#a3541f", "text-anchor": "middle" }, g1);
    var lc2 = C6.svg("text", { "font-size": 14, fill: "#a3541f", "text-anchor": "middle" }, g1);
    la.textContent = "A"; lb.textContent = "B"; lc.textContent = "C";
    la2.textContent = "A′"; lb2.textContent = "B′"; lc2.textContent = "C′";
    var handle = C6.svg("circle", { r: 9, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, class: "handle" }, g1);

    function A2() { return [A[0] + dx, A[1] + dy]; }
    function B2() { return [B[0] + dx, B[1] + dy]; }
    function C2() { return [C[0] + dx + (broken ? 26 : 0), C[1] + dy + (broken ? 26 : 0)]; }

    function upd1() {
      var a2 = A2(), b2 = B2(), c2 = C2();
      img.setAttribute("points", triPts(a2, b2, c2));
      va.setAttribute("x1", A[0]); va.setAttribute("y1", A[1]); va.setAttribute("x2", a2[0]); va.setAttribute("y2", a2[1]);
      vb.setAttribute("x1", B[0]); vb.setAttribute("y1", B[1]); vb.setAttribute("x2", b2[0]); vb.setAttribute("y2", b2[1]);
      vc.setAttribute("x1", C[0]); vc.setAttribute("y1", C[1]); vc.setAttribute("x2", c2[0]); vc.setAttribute("y2", c2[1]);
      la.setAttribute("x", A[0] - 12); la.setAttribute("y", A[1] + 18);
      lb.setAttribute("x", B[0] + 12); lb.setAttribute("y", B[1] + 18);
      lc.setAttribute("x", C[0] + 2); lc.setAttribute("y", C[1] - 10);
      la2.setAttribute("x", a2[0] - 14); la2.setAttribute("y", a2[1] + 20);
      lb2.setAttribute("x", b2[0] + 14); lb2.setAttribute("y", b2[1] + 20);
      lc2.setAttribute("x", c2[0] + 2); lc2.setAttribute("y", c2[1] - 10);
      handle.setAttribute("cx", a2[0]); handle.setAttribute("cy", a2[1]);

      var box = $("transReadout");
      if (!broken) {
        box.classList.remove("is-bad");
        var d = Math.sqrt(dx * dx + dy * dy);
        var rx = Math.round(Math.abs(dx)), ry = Math.round(Math.abs(dy));
        var dir = (dx >= 0 ? "向右 " : "向左 ") + rx + "，" + (dy >= 0 ? "向下 " : "向上 ") + ry;
        box.innerHTML = dir + "，平移距离 " + d.toFixed(0) + "<small>原图与像的形状、大小完全相同</small>";
      } else {
        box.classList.add("is-bad");
        box.innerHTML = "C′ 被单独挪开，三角形被拉变形，对应点连线不再平行<small>这不是平移：平移要求每个点按同一向量移动</small>";
      }
    }

    var dragging = false, pt = s1.createSVGPoint();
    function toSvg(e) {
      pt.x = e.clientX; pt.y = e.clientY;
      var m = s1.getScreenCTM();
      return m ? pt.matrixTransform(m.inverse()) : { x: 0, y: 0 };
    }
    handle.addEventListener("pointerdown", function (e) {
      dragging = true;
      if (handle.setPointerCapture) handle.setPointerCapture(e.pointerId);
      e.preventDefault();
    });
    s1.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      var p = toSvg(e);
      dx = C6.clamp(p.x - A[0], -80, 240);
      dy = C6.clamp(p.y - A[1], -130, 70);
      upd1();
    });
    s1.addEventListener("pointerup", function () { dragging = false; });
    s1.addEventListener("pointerleave", function () { dragging = false; });

    $("breakBtn").addEventListener("click", function () {
      broken = !broken;
      $("breakBtn").classList.toggle("is-on", broken);
      upd1();
    });
    upd1();

    /* 02 性质图：与 01 同一套参数，独立画布 */
    var s2 = $("propStage");
    if (s2) {
      var g2 = C6.svg("g", {}, s2);
      drawGrid(g2);
      C6.svg("polygon", { points: triPts(A, B, C), fill: "#f3e6cd", stroke: "#a3541f", "stroke-width": 2.4 }, g2);
      var img2 = C6.svg("polygon", { fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.4, "stroke-dasharray": "7 5" }, g2);
      var sAA = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 2 }, g2);
      var sBB = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 2 }, g2);
      var sCC = C6.svg("line", { stroke: "#4f6b3a", "stroke-width": 2 }, g2);
      var tAA = C6.svg("text", { "font-size": 12, fill: "#4f6b3a", "text-anchor": "middle" }, g2);
      var tBB = C6.svg("text", { "font-size": 12, fill: "#4f6b3a", "text-anchor": "middle" }, g2);
      var tCC = C6.svg("text", { "font-size": 12, fill: "#4f6b3a", "text-anchor": "middle" }, g2);
      tAA.textContent = "AA′"; tBB.textContent = "BB′"; tCC.textContent = "CC′";
      var h2 = C6.svg("circle", { r: 9, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, class: "handle" }, g2);

      function upd2() {
        var a2 = [A[0] + dx, A[1] + dy], b2 = [B[0] + dx, B[1] + dy], c2 = [C[0] + dx, C[1] + dy];
        img2.setAttribute("points", triPts(a2, b2, c2));
        sAA.setAttribute("x1", A[0]); sAA.setAttribute("y1", A[1]); sAA.setAttribute("x2", a2[0]); sAA.setAttribute("y2", a2[1]);
        sBB.setAttribute("x1", B[0]); sBB.setAttribute("y1", B[1]); sBB.setAttribute("x2", b2[0]); sBB.setAttribute("y2", b2[1]);
        sCC.setAttribute("x1", C[0]); sCC.setAttribute("y1", C[1]); sCC.setAttribute("x2", c2[0]); sCC.setAttribute("y2", c2[1]);
        tAA.setAttribute("x", (A[0] + a2[0]) / 2 - 12); tAA.setAttribute("y", (A[1] + a2[1]) / 2);
        tBB.setAttribute("x", (B[0] + b2[0]) / 2 + 14); tBB.setAttribute("y", (B[1] + b2[1]) / 2);
        tCC.setAttribute("x", (C[0] + c2[0]) / 2 - 6); tCC.setAttribute("y", (C[1] + c2[1]) / 2 - 8);
        h2.setAttribute("cx", a2[0]); h2.setAttribute("cy", a2[1]);
        var d = Math.sqrt(dx * dx + dy * dy);
        $("propReadout").innerHTML = "AA′ = BB′ = CC′ = " + d.toFixed(0) + "，且三条线互相平行<small>对应点所连的线段平行且相等</small>";
      }
      var drag2 = false, pt2 = s2.createSVGPoint();
      function toSvg2(e) {
        pt2.x = e.clientX; pt2.y = e.clientY;
        var m = s2.getScreenCTM();
        return m ? pt2.matrixTransform(m.inverse()) : { x: 0, y: 0 };
      }
      h2.addEventListener("pointerdown", function (e) {
        drag2 = true;
        if (h2.setPointerCapture) h2.setPointerCapture(e.pointerId);
        e.preventDefault();
      });
      s2.addEventListener("pointermove", function (e) {
        if (!drag2) return;
        var p = toSvg2(e);
        dx = C6.clamp(p.x - A[0], -80, 240);
        dy = C6.clamp(p.y - A[1], -130, 70);
        upd2();
      });
      s2.addEventListener("pointerup", function () { drag2 = false; });
      s2.addEventListener("pointerleave", function () { drag2 = false; });
      upd2();
    }
  }

  /* 03 网格 */
  var s3 = $("gridStage");
  if (s3) {
    var g3 = C6.svg("g", {}, s3);
    var i;
    for (i = 0; i <= 480; i += 40) {
      C6.svg("line", { x1: i, y1: 0, x2: i, y2: 300, stroke: "#e8dcc4", "stroke-width": 1 }, g3);
    }
    for (i = 0; i <= 300; i += 40) {
      C6.svg("line", { x1: 0, y1: i, x2: 480, y2: i, stroke: "#e8dcc4", "stroke-width": 1 }, g3);
    }
    var quad = [[80, 220], [160, 220], [160, 140], [80, 140]];
    var qi = [[80, 220], [160, 220], [160, 140], [80, 140]];
    var poly1 = C6.svg("polygon", { points: "", fill: "#f3e6cd", stroke: "#a3541f", "stroke-width": 2.6 }, g3);
    var poly2 = C6.svg("polygon", { points: "", fill: "rgba(163,84,31,.12)", stroke: "#a3541f", "stroke-width": 2.4, "stroke-dasharray": "7 5", opacity: "0" }, g3);
    var p1 = C6.svg("text", { x: 62, y: 238, "font-size": 14, fill: "#5f5443" }, g3);
    var p2 = C6.svg("text", { x: 168, y: 238, "font-size": 14, fill: "#5f5443" }, g3);
    var p3 = C6.svg("text", { x: 168, y: 134, "font-size": 14, fill: "#5f5443" }, g3);
    var p4 = C6.svg("text", { x: 62, y: 134, "font-size": 14, fill: "#5f5443" }, g3);
    p1.textContent = "A"; p2.textContent = "B"; p3.textContent = "C"; p4.textContent = "D";

    function setQuad(ox, oy) {
      qx = ox; qy = oy;
      var pts = qi.map(function (p) { return (p[0] + ox) + "," + (p[1] + oy); }).join(" ");
      poly1.setAttribute("points", qi.map(function (p) { return p[0] + "," + p[1]; }).join(" "));
      poly2.setAttribute("points", pts);
      poly2.setAttribute("opacity", (ox === 0 && oy === 0) ? "0" : "1");
    }
    var qx = 0, qy = 0;
    setQuad(0, 0);

    document.querySelectorAll("#gridBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = Number(b.getAttribute("data-step"));
        document.querySelectorAll("#gridBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        if (k === 0) { qx = 0; qy = 0; }
        if (k === 1) { qx = 120; qy = 0; }
        if (k === 2) { qx = 120; qy = -80; }
        setQuad(qx, qy);
        var box = $("gridReadout");
        if (k === 0) {
          box.classList.remove("is-bad");
          box.innerHTML = "四边形 ABCD 停在原处<small>点「向右 3 格」开始平移</small>";
        } else if (k === 1) {
          box.classList.remove("is-bad");
          box.innerHTML = "向右平移 3 格：A′ 与 A 相距 3 格，方向水平<small>对应点连线平行且相等</small>";
        } else {
          box.classList.remove("is-bad");
          box.innerHTML = "再向上平移 2 格：累计向右 3 格、向上 2 格<small>坐标：横坐标 +3，纵坐标 +2</small>";
        }
      });
    });
  }
})();
"""
