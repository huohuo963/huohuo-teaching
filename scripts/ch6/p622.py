# -*- coding: utf-8 -*-
"""6.2.2 线段的比较与运算（旗舰）"""

TITLE = "线段的比较与运算"
SUBTITLE = "本章第一个「可以算」的几何小节，也是第一次要求你写「因为……所以……（依据）」。中点不是装饰，它是有条件的。"

GOAL = "本节追四件事：会比较线段长短；会用和差表示线段；理解中点并能正用、反用；能按「因为…所以…（依据）」把过程写完整，并挑出四类错证。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>比较长短：度量法与叠合法</h2></div>
    <p class="sec-sub">下面 CD 固定为 6 cm，拖动 B 改变 AB，看三种结果怎么出现。</p>
    <div class="card">
      <div class="stage"><svg id="cmpStage" viewBox="0 0 520 240" role="img" aria-label="比较两条线段的长短"></svg></div>
      <div class="readout" id="cmpReadout">AB = 4 cm，CD = 6 cm，AB &lt; CD<small>度量法：量出长度比数值；叠合法：一端对齐，看另一端落在哪里</small></div>
      <p class="note"><b>三种结果：</b>AB &lt; CD、AB = CD、AB &gt; CD。叠合法要把两条线段的一端对齐、在同一条射线上比较，不能凭眼睛看。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>尺规作图：作一条线段等于已知线段</h2></div>
    <p class="sec-sub">只用无刻度直尺和圆规。三步，每步都有依据。</p>
    <div class="card">
      <div class="stage"><svg id="rulerStage" viewBox="0 0 520 220" role="img" aria-label="尺规作线段"></svg></div>
      <div class="opt-row" id="rulerBtns">
        <button type="button" class="is-on" data-step="1">第 1 步</button>
        <button type="button" data-step="2">第 2 步</button>
        <button type="button" data-step="3">第 3 步</button>
      </div>
      <div class="readout" id="rulerReadout">第 1 步：画射线 AC<small>依据：两点确定一条直线，射线从 A 出发经过 C</small></div>
      <p class="note"><b>为什么用圆规：</b>圆规两脚间的距离可以「搬」到射线上，这一步保证新线段与原线段<b>长度相等</b>，而不是「看起来差不多」。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>线段的和与差</h2></div>
    <p class="sec-sub">AB = 4 cm 固定。拖滑块改变 b，切换「和」与「差」。</p>
    <div class="card">
      <div class="opt-row" id="sumModes">
        <button type="button" class="is-on" data-sum="plus">和：AC = a + b</button>
        <button type="button" data-sum="minus">差：AD = a − b</button>
      </div>
      <div class="stage"><svg id="sumStage" viewBox="0 0 520 200" role="img" aria-label="线段的和与差"></svg></div>
      <div class="slider-row">
        <label for="bSlider">长度 b</label>
        <input id="bSlider" type="range" min="0" max="400" step="10" value="200">
        <span class="slider-val" id="bVal">2 cm</span>
      </div>
      <div class="readout" id="sumReadout">AC = AB + BC = 4 + 2 = 6 cm<small>点 C 在线段 AB 的延长线上时，AC = a + b</small></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>中点：拖一拖，看「AM = MB」到底意味着什么</h2></div>
    <p class="sec-sub">拖动 M。只有 AM = MB 时，M 才是 AB 的中点；此时同时有 AM = ½AB。</p>
    <div class="card">
      <div class="stage"><svg id="midStage" viewBox="0 0 520 200" role="img" aria-label="线段的中点"></svg></div>
      <div class="readout" id="midReadout">AM = 3.0，MB = 3.0，AM = ½AB<small>M 是线段 AB 的中点</small></div>
      <div class="grid2 mt">
        <div class="card" style="margin-top:0">
          <p><b>正用（定义 → 数量）</b></p>
          <p class="qline">∵ M 是 AB 的中点，<br>∴ AM = MB = ½AB。</p>
        </div>
        <div class="card" style="margin-top:0">
          <p><b>反用（数量 → 定义）</b></p>
          <p class="qline">∵ AM = MB，<b>且 M 在线段 AB 上</b>，<br>∴ M 是 AB 的中点。</p>
        </div>
      </div>
      <p class="note"><b>反用的条件不能丢：</b>只知 AM = MB，M 可能在 AB 外（比如 AB 的垂直平分线上的点）。<b>「M 在线段 AB 上」是结论成立的条件</b>，这也是以后「判定要条件用全」的预演。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>两点之间线段最短：等号只在 C 在线段上时成立</h2></div>
    <p class="sec-sub">拖动 C。比较 AC + CB 与 AB，看什么时候取等号。</p>
    <div class="card">
      <div class="stage"><svg id="shortStage" viewBox="0 0 520 280" role="img" aria-label="两点之间线段最短"></svg></div>
      <div class="readout" id="shortReadout">AC + CB = 8.0，AB = 8.0，取等号<small>C 在线段 AB 上时，AC + CB = AB</small></div>
      <p class="note"><b>基本事实：</b>两点之间的所有连线中，线段最短，简称「两点之间，线段最短」。连接两点的线段的<b>长度</b>，叫这两点的距离——距离是长度，不是线段本身。</p>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>几何证明三件事：图形语言 · 逻辑链 · 书写格式</h2></div>
    <p class="sec-sub">这一节开始，几何题不只要答案，还要能说清「凭什么」。三件事分开练。</p>
    <div class="card">
      <div class="ladder" data-ladder id="proofTabs">
        <div class="ladder__tabs">
          <button class="ladder__tab is-on" type="button" data-ltab="g">一、图形语言</button>
          <button class="ladder__tab" type="button" data-ltab="l">二、逻辑链</button>
          <button class="ladder__tab" type="button" data-ltab="w">三、书写格式</button>
        </div>

        <div class="ladder__panel is-on" data-lpanel="g">
          <p><b>第一步不是算，是把文字条件画到图上并标注。</b>「中点」在图上要画成两段上的等长刻度，不能只点一个点。</p>
          <p class="qline mt">1. 已知「点 M 是线段 AB 的中点」，下面哪种画法对？</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="1">在 AB 上标 M，AM 与 MB 上各画一道等长刻度</button>
            <button type="button" data-ok="0">只在线段上点一个 M，不画刻度</button>
            <button type="button" data-ok="0">把 M 画在 AB 的延长线上</button>
            <div class="pick__fb" data-fb="中点必须落在线段上，并且两段相等；等长刻度就是把「相等」画出来。">中点必须落在线段上，并且两段相等；等长刻度就是把「相等」画出来。</div>
          </div>
          <p class="qline mt">2. 图上 AB 被 M 分成两段，两段各有一道等长刻度。用文字复述，最准确的是（　）</p>
          <div class="pick" data-pick>
            <button type="button" data-ok="0">M 在 AB 上</button>
            <button type="button" data-ok="1">M 在线段 AB 上，且 AM = MB，所以 M 是 AB 的中点</button>
            <button type="button" data-ok="0">AB = 2AM，所以 M 是中点</button>
            <div class="pick__fb" data-fb="要同时说出「位置」和「数量」两件事，才能回到定义。">要同时说出「位置」和「数量」两件事，才能回到定义。</div>
          </div>
          <p class="note"><b>训练要求：</b>以后每道几何题，先在图上把「相等」画成刻度或弧线，再把已知条件用符号写在图旁。图画对了，思路就出来一半。</p>
        </div>

        <div class="ladder__panel" data-lpanel="l">
          <p><b>每一步都要指回一个依据。</b>本节能用的依据只有四类：中点定义、线段和差、两点之间线段最短、等式性质。</p>
          <div class="proof">
            <div class="proof__row proof__row--head"><div>因为</div><div>所以</div><div>依据</div></div>
            <div class="proof__row"><div data-l="因为">M 是线段 AB 的中点</div><div data-l="所以">AM = MB</div><div data-l="依据">中点定义</div></div>
            <div class="proof__row"><div data-l="因为">AM = MB，AB = AM + MB</div><div data-l="所以">AB = 2AM</div><div data-l="依据">线段和差</div></div>
            <div class="proof__row"><div data-l="因为">AB = 8</div><div data-l="所以">AM = 4</div><div data-l="依据">等量代换</div></div>
          </div>
          <table class="mirror">
            <tr><th>方向</th><th>写法</th><th>注意</th></tr>
            <tr><td>定义 → 数量（正用）</td><td>∵ M 是 AB 的中点 ∴ AM = MB = ½AB</td><td>可以直接用</td></tr>
            <tr><td>数量 → 定义（反用）</td><td>∵ AM = MB 且 M 在 AB 上 ∴ M 是 AB 的中点</td><td><b>必须补「M 在 AB 上」</b></td></tr>
          </table>
          <p class="note"><b>判定与性质是两张表：</b>八年级学平行线时，「判定」是由角的关系推出平行，「性质」是由平行推出角的关系，方向相反、不能混用。现在的中点、角平分线是同一个定义的两个方向，但反用必须补条件——这就是同一件事的预演。</p>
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
              <p>如图，AB = 8，M 是 AB 的中点，N 是 BC 的中点，BC = 6。把括号里的依据补上。</p>
              <p class="qline mt">
                ∵ M 是 AB 的中点，<br>
                ∴ AM = ½AB（
                <select class="blank" data-ans="中点定义">
                  <option value="">依据</option>
                  <option value="中点定义">中点定义</option>
                  <option value="两点之间线段最短">两点之间线段最短</option>
                  <option value="等式性质">等式性质</option>
                </select>）。<br>
                又 ∵ AB = 8，<br>
                ∴ AM = 4（
                <select class="blank" data-ans="等量代换">
                  <option value="">依据</option>
                  <option value="等量代换">等量代换</option>
                  <option value="中点定义">中点定义</option>
                  <option value="线段和差">线段和差</option>
                </select>）。<br>
                ∵ N 是 BC 的中点，<br>
                ∴ BN = ½BC（
                <select class="blank" data-ans="中点定义">
                  <option value="">依据</option>
                  <option value="中点定义">中点定义</option>
                  <option value="两点确定一条直线">两点确定一条直线</option>
                  <option value="等量代换">等量代换</option>
                </select>）。
              </p>
              <p class="note">选错会变红，可以重选。依据只能写这几类，不能写「由图可知」。</p>
            </div>

            <div class="ladder__panel" data-lpanel="2">
              <p>已知 A、B、C 在同一条直线上，B 在 A、C 之间，AB = 10，BC = 6，M 是 AB 的中点，N 是 BC 的中点。求 MN。头和尾已给出，补中间一步。</p>
              <p class="qline mt">∵ M 是 AB 的中点，AB = 10，∴ MB = 5（中点定义）。<br>∵ N 是 BC 的中点，BC = 6，∴ BN = 3（中点定义）。<br>（ ？ ）<br>∴ MN = 8。</p>
              <div class="pick" data-pick>
                <button type="button" data-ok="1">∴ MN = MB + BN = 5 + 3（线段和差）</button>
                <button type="button" data-ok="0">∴ MN = MB − BN = 2（线段和差）</button>
                <button type="button" data-ok="0">∴ MN = ½AB + ½BC（中点定义）</button>
                <div class="pick__fb" data-fb="B 在 A、C 之间，M 在 AB 上、N 在 BC 上，所以 MN 是两段之和，不是差。">B 在 A、C 之间，M 在 AB 上、N 在 BC 上，所以 MN 是两段之和，不是差。</div>
              </div>
            </div>

            <div class="ladder__panel" data-lpanel="3">
              <p>已知 C 是线段 AB 上一点，AC = 6，BC = 4，M、N 分别是 AC、BC 的中点。求 MN。请独立写完整过程，再对照参考。</p>
              <textarea class="write" id="writeBox" placeholder="∵ ……&#10;∴ ……（依据）&#10;……"></textarea>
              <div class="blankwrap">
                <button class="btn" type="button" data-selfcheck="writeBox" data-ref="writeRef" data-list="writeList"
                  data-keys="因为|所以|中点|MC|CN|MN" data-labels="因为|所以|中点（依据）|MC|CN|结论 MN">自检：我缺了哪一行</button>
              </div>
              <ul class="checklist" id="writeList"></ul>
              <div class="ref" id="writeRef">
                ∵ M 是 AC 的中点，<br>
                ∴ MC = ½AC = ½×6 = 3（中点定义）。<br>
                ∵ N 是 BC 的中点，<br>
                ∴ CN = ½BC = ½×4 = 2（中点定义）。<br>
                ∴ MN = MC + CN = 3 + 2 = 5（线段和差）。<br>
                答：MN = 5。
              </div>
              <p class="note"><b>自检不判分。</b>它只按关键词提醒你缺哪一行；真正的标准是：每一步都能指回一个依据，且条件用全。</p>
            </div>

            <div class="ladder__panel" data-lpanel="4">
              <p>下面四份过程各错一处，错因只在四类里：<b>循环论证、判定当性质（反用漏条件）、条件没用全、凭图臆断</b>。逐份点出错因。</p>

              <div class="wrongproof">
                <div class="wp-t">错证 1</div>
                <div class="wp-b">已知 AB = 8，M 是 AB 的中点，求 AM。<br>∵ AM = ½AB = 4，∴ AM = 4。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="1">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="把要证的 AM = 4 直接当成条件用了，等于「因为 AM = 4，所以 AM = 4」。">把要证的 AM = 4 直接当成条件用了，等于「因为 AM = 4，所以 AM = 4」。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 2</div>
                <div class="wp-b">已知 AM = MB，求说明 M 是 AB 的中点。<br>∵ AM = MB，∴ M 是 AB 的中点。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="1">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="反用中点定义必须补「M 在线段 AB 上」。只知道 AM = MB，M 可能在 AB 外。">反用中点定义必须补「M 在线段 AB 上」。只知道 AM = MB，M 可能在 AB 外。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 3</div>
                <div class="wp-b">已知 A、B、C 在同一条直线上，B 在 A、C 之间，AB = 10，BC = 6，M 是 AB 的中点。求 MC。<br>∵ M 是 AB 的中点，∴ MB = 5，∴ MC = 5。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="1">条件没用全</button>
                  <button type="button" data-ok="0">凭图臆断</button>
                  <div class="pick__fb" data-fb="只用了 AB = 10，漏掉 BC = 6。正确应为 MC = MB + BC = 5 + 6 = 11。">只用了 AB = 10，漏掉 BC = 6。正确应为 MC = MB + BC = 5 + 6 = 11。</div>
                </div>
              </div>

              <div class="wrongproof">
                <div class="wp-t">错证 4</div>
                <div class="wp-b">已知 AM = MB，判断 M 是否为 AB 的中点。<br>由图可知 M 在线段 AB 上，所以 M 是 AB 的中点。</div>
                <div class="pick" data-pick>
                  <button type="button" data-ok="0">循环论证</button>
                  <button type="button" data-ok="0">判定当性质</button>
                  <button type="button" data-ok="0">条件没用全</button>
                  <button type="button" data-ok="1">凭图臆断</button>
                  <div class="pick__fb" data-fb="「由图可知」不是依据。位置关系必须由已知条件推出，不能靠图看上去像。">「由图可知」不是依据。位置关系必须由已知条件推出，不能靠图看上去像。</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>教材例：分类讨论，答案是 1 还是 5</h2></div>
    <p class="sec-sub">点 C 在直线 AB 上，AB = 6，BC = 4，D 是 AC 的中点，求 AD。</p>
    <div class="card">
      <div class="opt-row" id="caseBtns">
        <button type="button" class="is-on" data-case="on">C 在线段 AB 上</button>
        <button type="button" data-case="out">C 在 AB 的延长线上</button>
      </div>
      <div class="stage"><svg id="caseStage" viewBox="0 0 520 180" role="img" aria-label="分类讨论"></svg></div>
      <div class="readout" id="caseReadout">AC = AB − BC = 6 − 4 = 2，AD = ½AC = 1<small>情形一：C 在线段 AB 上</small></div>
      <p class="note"><b>为什么要分类：</b>题目只说「C 在直线 AB 上」，没有说在线段上还是延长线上。两种位置都符合条件，就必须都算。少写一种，就是漏解。</p>
      <div class="work">
        情形一：C 在线段 AB 上，AC = 6 − 4 = 2，AD = ½AC = 1；<br>
        情形二：C 在 AB 的延长线上，AC = 6 + 4 = 10，AD = ½AC = 5。<br>
        答：AD = 1 或 5。
      </div>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把距离说成线段</h3><p>两点间的距离是线段的<b>长度</b>，是一个数，不是线段本身。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>反用中点漏条件</h3><p>由 AM = MB 推中点，必须补「M 在线段 AB 上」，否则 M 可能在 AB 外。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>分类讨论漏解</h3><p>「C 在直线 AB 上」包含在线段上和在线段外两种，只算一种就漏解。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>凭图臆断</h3><p>写「由图可知」不是依据。位置关系和数量关系都要由已知推出来。</p></div>
    </div>
  </section>

  <section id="s09">
    <div class="sec-head"><span class="sec-no">09</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一条主线：<b>比较 → 和差 → 中点 → 距离</b>。写过程只有一个格式：<b>因为……所以……（依据）</b>。中点反用要补「在线段上」，分类讨论要看「在直线上」还是「在线段上」。
      <p class="transfer"><b>最容易丢分的地方：</b>距离与线段混淆；反用漏条件；分类漏解；用「由图可知」代替依据。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        本章在长春卷里不单独出证明大题，固定 1 道选择 3 分（三视图、展开图为主），偶尔 1 道填空 3 分。<br>
        但中点的写法会直接迁移到八上全等、九上圆：<b>「∵ M 是 AB 中点 ∴ AM = MB」</b> 这一行，几乎每道几何大题都会出现。<br>
        2023 第 7 题、2024 第 7 题的尺规作图，也要用到「在射线上截取线段等于已知线段」。
      </div>
      <p class="transfer"><b>命题落点：</b>本节不追中考原题，追的是<b>过程分</b>。现在把「依据」写顺，八年级写证明才不会每一步都丢分。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">10</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 已知 M 是线段 AB 的中点，AB = 8，则 AM =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 8</button>
          <button type="button" data-ok="1">B. 4</button>
          <button type="button" data-ok="0">C. 2</button>
          <button type="button" data-ok="0">D. 16</button>
        </div>
        <div class="q__fb"><b>解析：</b>∵ M 是 AB 的中点，∴ AM = ½AB = 4（中点定义）。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知 AM = MB，下列判断正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. M 一定是 AB 的中点</button>
          <button type="button" data-ok="1">B. 若 M 在线段 AB 上，则 M 是 AB 的中点</button>
          <button type="button" data-ok="0">C. M 一定在 AB 外</button>
          <button type="button" data-ok="0">D. AB = 2AM 一定成立</button>
        </div>
        <div class="q__fb"><b>解析：</b>反用中点定义必须补「M 在线段 AB 上」，否则 M 可能在 AB 外。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 点 C 在线段 AB 的延长线上，AB = 5，BC = 3，则 AC =（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2</button>
          <button type="button" data-ok="1">B. 8</button>
          <button type="button" data-ok="0">C. 15</button>
          <button type="button" data-ok="0">D. 1.5</button>
        </div>
        <div class="q__fb"><b>解析：</b>C 在 AB 的延长线上，AC = AB + BC = 5 + 3 = 8。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 点 C 在直线 AB 上，AB = 6，BC = 4，则 AC 的长是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2</button>
          <button type="button" data-ok="0">B. 10</button>
          <button type="button" data-ok="1">C. 2 或 10</button>
          <button type="button" data-ok="0">D. 2 或 6</button>
        </div>
        <div class="q__fb"><b>解析：</b>C 可能在线段 AB 上（AC = 2），也可能在 AB 的延长线上（AC = 10），两种情况都要算。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 下列依据使用正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ∵ AM = MB，∴ M 是 AB 的中点</button>
          <button type="button" data-ok="1">B. ∵ M 是 AB 的中点，∴ AM = ½AB</button>
          <button type="button" data-ok="0">C. ∵ 由图可知，∴ AM = MB</button>
          <button type="button" data-ok="0">D. ∵ AB = 8，∴ AM = 8</button>
        </div>
        <div class="q__fb"><b>解析：</b>A 漏了「M 在线段 AB 上」；C 中「由图可知」不是依据；D 没有用中点条件。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.2.2（旗舰）</h2>
  <p>2024 人教版七上第 6 章 6.2.2，教材约 2 课时。核对日期 2026-11-30。本节是本章「证明三件事」的主阵地之一。</p>

  <h3>本节目标</h3>
  <p>会比较线段长短、作线段等于已知线段；掌握线段和差与中点；理解两点之间线段最短；能按「因为…所以…（依据）」写中点计算，并能挑出循环论证、判定当性质、条件没用全、凭图臆断四类错误。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「AB = 8，M 是中点，AM 等于几？很多人直接写 4。但中考要的不是这个 4，是『∵ M 是 AB 的中点，∴ AM = ½AB』这一行。今天我们把这一行练到不用想。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「只知道 AM = MB，能不能说 M 是中点？」期望：不能，还要 M 在线段 AB 上。</li>
    <li>「中点定义能反着用吗？」期望：能，但要补位置条件。</li>
    <li>「两点间的距离是线段还是长度？」期望：长度，是一个数。</li>
    <li>「C 在直线 AB 上，和 C 在线段 AB 上，有什么不同？」期望：前者含延长线，要分类。</li>
    <li>「为什么不能写『由图可知』？」期望：图是示意，不是依据。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s04" data-note="标准例：拖 M 离开中点，看两个结论同时失效。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s06" data-note="易错例：直接进 L4，四份错证逐份挑错。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="s07" data-note="挑战例：分类讨论，1 还是 5。">挑战例</button>
  </div>
  <p id="presetNote">标准例：从中点滑块开始；易错例：四类错证；挑战例：分类讨论。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「AM = MB 就是中点。」→ 把 M 拖到 AB 外，AM 与 MB 仍可能相等，但 M 不是中点。</li>
    <li>「分类讨论太麻烦，画个图就是在线段上。」→ 题目只说「在直线 AB 上」，图是你自己画的，不是条件。</li>
    <li>「依据写『中点』两个字就行。」→ 要求写「中点定义」，与「线段和差」「等量代换」区分开。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三列：因为 / 所以 / 依据。题单 6 题：比较、尺规、和差、中点正用、中点反用、分类讨论。错题本要求学生把「漏条件」单独抄一行。</p>

  <h3>课后 1 题</h3>
  <p>已知线段 AB = 12，C 在直线 AB 上，BC = 5，M 是 AC 的中点，求 AM。答：C 在线段 AB 上时 AC = 7，AM = 3.5；C 在延长线上时 AC = 17，AM = 8.5。</p>

  <h3>长春落点</h3>
  <p>本章长春不考独立证明大题，但中点的书写会迁移到八上全等、九上圆。尺规作图（2021、2023、2024 第 7 题）要用「在射线上截取线段等于已知线段」。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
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

  function toSvg(svg, evt) {
    var r = svg.getBoundingClientRect();
    var vb = svg.viewBox.baseVal;
    return {
      x: C6.clamp((evt.clientX - r.left) / r.width * vb.width, 12, vb.width - 12),
      y: C6.clamp((evt.clientY - r.top) / r.height * vb.height, 12, vb.height - 12)
    };
  }
  function draggable(svg, node, onMove, onDown) {
    var active = false;
    node.style.cursor = "grab";
    node.addEventListener("pointerdown", function (e) {
      active = true;
      if (onDown) onDown();
      if (node.setPointerCapture) node.setPointerCapture(e.pointerId);
      e.preventDefault();
    });
    svg.addEventListener("pointermove", function (e) { if (active) onMove(toSvg(svg, e)); });
    window.addEventListener("pointerup", function () { active = false; });
  }
  function tick(x1, y1, x2, y2, color, parent) {
    var mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    var dx = x2 - x1, dy = y2 - y1, d = Math.sqrt(dx * dx + dy * dy) || 1;
    var nx = -dy / d * 7, ny = dx / d * 7;
    for (var k = -1; k <= 1; k++) {
      var ox = dx / d * k * 5, oy = dy / d * k * 5;
      C6.svg("line", { x1: mx + nx + ox, y1: my + ny + oy, x2: mx - nx + ox, y2: my - ny + oy, stroke: color, "stroke-width": 2 }, parent);
    }
  }

  /* 01 比较 */
  var cs = $("cmpStage");
  if (cs) {
    var A = { x: 70, y: 80 }, B = { x: 190, y: 80 }, C = { x: 70, y: 160 }, Dp = { x: 250, y: 160 };
    var g = C6.svg("g", {}, cs);
    var sAB = C6.svg("line", { stroke: "#a3541f", "stroke-width": 3 }, g);
    var sCD = C6.svg("line", { stroke: "#6b5738", "stroke-width": 3 }, g);
    var cA = C6.svg("circle", { r: 5, fill: "#83401a" }, g);
    var cB = C6.svg("circle", { r: 5, fill: "#83401a" }, g);
    var cC = C6.svg("circle", { r: 5, fill: "#6b5738" }, g);
    var cD = C6.svg("circle", { r: 5, fill: "#6b5738" }, g);
    var tA = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g); tA.textContent = "A";
    var tB = C6.svg("text", { "font-size": 15, fill: "#83401a" }, g); tB.textContent = "B";
    var tC = C6.svg("text", { "font-size": 15, fill: "#6b5738" }, g); tC.textContent = "C";
    var tD = C6.svg("text", { "font-size": 15, fill: "#6b5738" }, g); tD.textContent = "D";
    function upd() {
      var ab = Math.abs(B.x - A.x) / 30, cd = Math.abs(Dp.x - C.x) / 30;
      sAB.setAttribute("x1", A.x); sAB.setAttribute("y1", A.y); sAB.setAttribute("x2", B.x); sAB.setAttribute("y2", A.y);
      sCD.setAttribute("x1", C.x); sCD.setAttribute("y1", C.y); sCD.setAttribute("x2", Dp.x); sCD.setAttribute("y2", C.y);
      [[cA, A], [cB, B], [cC, C], [cD, Dp]].forEach(function (p) {
        p[0].setAttribute("cx", p[1].x); p[0].setAttribute("cy", p[1].y);
      });
      tA.setAttribute("x", A.x - 4); tA.setAttribute("y", A.y - 12);
      tB.setAttribute("x", B.x - 4); tB.setAttribute("y", A.y - 12);
      tC.setAttribute("x", C.x - 4); tC.setAttribute("y", C.y + 22);
      tD.setAttribute("x", Dp.x - 4); tD.setAttribute("y", C.y + 22);
      var sign = ab < cd ? "&lt;" : (ab > cd ? "&gt;" : "=");
      $("cmpReadout").innerHTML = "AB = " + fmt(ab) + " cm，CD = " + fmt(cd) + " cm，AB " + sign + " CD<small>" +
        (ab === cd ? "此时 AB = CD，两条线段一样长" : "度量法：量出长度比数值；叠合法：一端对齐，看另一端落在哪里") + "</small>";
    }
    draggable(cs, cB, function (p) { B.x = C6.clamp(p.x, A.x + 15, 480); upd(); });
    draggable(cs, cD, function (p) { Dp.x = C6.clamp(p.x, C.x + 15, 480); upd(); });
    upd();
  }

  /* 02 尺规 */
  var rs = $("rulerStage");
  if (rs) {
    var step = 1;
    function drawRuler() {
      rs.innerHTML = "";
      C6.svg("text", { x: 20, y: 34, "font-size": 13, fill: "#96886f" }, rs).textContent = "已知线段 a";
      C6.svg("line", { x1: 90, y1: 30, x2: 210, y2: 30, stroke: "#6b5738", "stroke-width": 3 }, rs);
      C6.svg("text", { x: 214, y: 35, "font-size": 14, fill: "#6b5738" }, rs).textContent = "a";
      if (step >= 1) {
        C6.svg("line", { x1: 90, y1: 150, x2: 470, y2: 150, stroke: "#a3541f", "stroke-width": 2.4 }, rs);
        C6.svg("polygon", { points: "482,150 468,144 468,156", fill: "#a3541f" }, rs);
        C6.svg("circle", { cx: 90, cy: 150, r: 6, fill: "#83401a" }, rs);
        C6.svg("text", { x: 80, y: 176, "font-size": 15, fill: "#83401a" }, rs).textContent = "A";
        C6.svg("text", { x: 300, y: 176, "font-size": 14, fill: "#96886f" }, rs).textContent = "C";
      }
      if (step >= 2) {
        C6.svg("path", { d: "M90 150 l-26 -20 M90 150 l26 -20", stroke: "#6b5738", "stroke-width": 2 }, rs);
        C6.svg("path", { d: "M64 130 a30 30 0 0 0 52 0", fill: "none", stroke: "#6b5738", "stroke-width": 2 }, rs);
        C6.svg("text", { x: 60, y: 108, "font-size": 12, fill: "#6b5738" }, rs).textContent = "圆规张角 = a";
      }
      if (step >= 3) {
        C6.svg("line", { x1: 90, y1: 150, x2: 210, y2: 150, stroke: "#a33b24", "stroke-width": 5, "stroke-opacity": .55 }, rs);
        C6.svg("circle", { cx: 210, cy: 150, r: 6, fill: "#a33b24" }, rs);
        C6.svg("text", { x: 204, y: 176, "font-size": 15, fill: "#a33b24" }, rs).textContent = "B";
        tick(90, 150, 210, 150, "#a33b24", rs);
      }
      var txt = {
        1: "第 1 步：画射线 AC<small>依据：射线从 A 出发经过 C，可以无限延伸</small>",
        2: "第 2 步：用圆规量出线段 a 的长度<small>依据：圆规两脚间距离不变，长度被「搬」过去</small>",
        3: "第 3 步：在射线 AC 上截取 AB = a，标出点 B<small>依据：以 A 为圆心、a 为半径画弧，弧与射线的交点就是 B</small>"
      };
      $("rulerReadout").innerHTML = txt[step];
    }
    document.querySelectorAll("#rulerBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        step = Number(b.getAttribute("data-step"));
        document.querySelectorAll("#rulerBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        drawRuler();
      });
    });
    drawRuler();
  }

  /* 03 和差 */
  var ss = $("sumStage");
  if (ss) {
    var sumMode = "plus";
    var aLen = 4;
    function drawSum() {
      ss.innerHTML = "";
      var b = Number($("bSlider").value) / 100;
      $("bVal").textContent = fmt(b) + " cm";
      var y = 100, x0 = 80, u = 34;
      var xb = x0 + aLen * u;
      C6.svg("line", { x1: x0, y1: y, x2: xb, y2: y, stroke: "#a3541f", "stroke-width": 4 }, ss);
      C6.svg("circle", { cx: x0, cy: y, r: 5, fill: "#83401a" }, ss);
      C6.svg("circle", { cx: xb, cy: y, r: 5, fill: "#83401a" }, ss);
      C6.svg("text", { x: x0 - 6, y: y + 26, "font-size": 15, fill: "#83401a" }, ss).textContent = "A";
      C6.svg("text", { x: xb - 6, y: y + 26, "font-size": 15, fill: "#83401a" }, ss).textContent = "B";
      if (sumMode === "plus") {
        var xc = xb + b * u;
        C6.svg("line", { x1: xb, y1: y, x2: xc, y2: y, stroke: "#b9863c", "stroke-width": 4 }, ss);
        C6.svg("circle", { cx: xc, cy: y, r: 5, fill: "#b9863c" }, ss);
        C6.svg("text", { x: xc - 5, y: y + 26, "font-size": 15, fill: "#b9863c" }, ss).textContent = "C";
        C6.svg("line", { x1: x0, y1: y + 46, x2: xc, y2: y + 46, stroke: "#6b5738", "stroke-width": 1.6 }, ss);
        C6.svg("text", { x: (x0 + xc) / 2 - 40, y: y + 66, "font-size": 13, fill: "#6b5738" }, ss).textContent = "AC = a + b";
        $("sumReadout").innerHTML = "AC = AB + BC = " + fmt(aLen) + " + " + fmt(b) + " = " + fmt(aLen + b) + " cm<small>点 C 在线段 AB 的延长线上时，AC = a + b</small>";
      } else {
        var xd = xb - b * u;
        C6.svg("line", { x1: xd, y1: y, x2: xb, y2: y, stroke: "#b9863c", "stroke-width": 4 }, ss);
        C6.svg("circle", { cx: xd, cy: y, r: 5, fill: "#b9863c" }, ss);
        C6.svg("text", { x: xd - 5, y: y + 26, "font-size": 15, fill: "#b9863c" }, ss).textContent = "D";
        C6.svg("line", { x1: x0, y1: y + 46, x2: xd, y2: y + 46, stroke: "#6b5738", "stroke-width": 1.6 }, ss);
        C6.svg("text", { x: (x0 + xd) / 2 - 40, y: y + 66, "font-size": 13, fill: "#6b5738" }, ss).textContent = "AD = a − b";
        $("sumReadout").innerHTML = "AD = AB − DB = " + fmt(aLen) + " − " + fmt(b) + " = " + fmt(aLen - b) + " cm<small>D 在线段 AB 上，DB = b 时，AD = a − b</small>";
      }
    }
    document.querySelectorAll("#sumModes button").forEach(function (b) {
      b.addEventListener("click", function () {
        sumMode = b.getAttribute("data-sum");
        document.querySelectorAll("#sumModes button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        $("bSlider").max = sumMode === "plus" ? 400 : 380;
        if (Number($("bSlider").value) > Number($("bSlider").max)) $("bSlider").value = $("bSlider").max;
        drawSum();
      });
    });
    $("bSlider").addEventListener("input", drawSum);
    drawSum();
  }

  /* 04 中点 */
  var ms = $("midStage");
  if (ms) {
    var MA = { x: 80, y: 110 }, MB = { x: 440, y: 110 }, MM = { x: 260, y: 110 };
    var g2 = C6.svg("g", {}, ms);
    var lineAB = C6.svg("line", { x1: MA.x, y1: 110, x2: MB.x, y2: 110, stroke: "#a3541f", "stroke-width": 3 }, g2);
    var ptA = C6.svg("circle", { cx: MA.x, cy: 110, r: 5, fill: "#83401a" }, g2);
    var ptB = C6.svg("circle", { cx: MB.x, cy: 110, r: 5, fill: "#83401a" }, g2);
    var ptM = C6.svg("circle", { cx: MM.x, cy: 110, r: 7, fill: "#a33b24" }, g2);
    var tA2 = C6.svg("text", { x: MA.x - 6, y: 140, "font-size": 15, fill: "#83401a" }, g2); tA2.textContent = "A";
    var tB2 = C6.svg("text", { x: MB.x - 6, y: 140, "font-size": 15, fill: "#83401a" }, g2); tB2.textContent = "B";
    var tM2 = C6.svg("text", { x: 0, y: 88, "font-size": 15, fill: "#a33b24" }, g2); tM2.textContent = "M";
    var gTick = C6.svg("g", {}, g2);
    function updMid() {
      var x = C6.clamp(MM.x, MA.x + 8, MB.x - 8);
      MM.x = x;
      var ab = (MB.x - MA.x) / 40, am = (x - MA.x) / 40, mb = (MB.x - x) / 40;
      ptM.setAttribute("cx", x);
      tM2.setAttribute("x", x - 6);
      gTick.innerHTML = "";
      var eq = Math.abs(am - mb) < 0.12;
      if (eq) {
        tick(MA.x, 110, x, 110, "#4f6b3a", gTick);
        tick(x, 110, MB.x, 110, "#4f6b3a", gTick);
      }
      var badge = eq ? '<span class="badge-live yes">M 是 AB 的中点</span>' : '<span class="badge-live no">M 不是 AB 的中点</span>';
      $("midReadout").innerHTML = "AM = " + fmt(am) + "，MB = " + fmt(mb) + "，AM = ½AB 吗？" + (eq ? "成立" : "不成立") +
        "<small>" + badge + "；AB = " + fmt(ab) + "，½AB = " + fmt(ab / 2) + "</small>";
    }
    draggable(ms, ptM, function (p) { MM.x = p.x; updMid(); }, function () {});
    updMid();
  }

  /* 05 最短 */
  var shs = $("shortStage");
  if (shs) {
    var SA = { x: 80, y: 230 }, SB = { x: 420, y: 230 }, SC = { x: 250, y: 120 };
    var g3 = C6.svg("g", {}, shs);
    var base = C6.svg("line", { x1: SA.x, y1: 230, x2: SB.x, y2: 230, stroke: "#a3541f", "stroke-width": 3 }, g3);
    var pA = C6.svg("circle", { cx: SA.x, cy: 230, r: 5, fill: "#83401a" }, g3);
    var pB = C6.svg("circle", { cx: SB.x, cy: 230, r: 5, fill: "#83401a" }, g3);
    var pC = C6.svg("circle", { cx: SC.x, cy: SC.y, r: 7, fill: "#a33b24" }, g3);
    var tA3 = C6.svg("text", { x: SA.x - 6, y: 258, "font-size": 15, fill: "#83401a" }, g3); tA3.textContent = "A";
    var tB3 = C6.svg("text", { x: SB.x - 6, y: 258, "font-size": 15, fill: "#83401a" }, g3); tB3.textContent = "B";
    var tC3 = C6.svg("text", { x: 0, y: 0, "font-size": 15, fill: "#a33b24" }, g3); tC3.textContent = "C";
    var segs = C6.svg("g", {}, g3);
    function updShort() {
      [pC, tC3].forEach(function (n) { n.style.display = ""; });
      pC.setAttribute("cx", SC.x); pC.setAttribute("cy", SC.y);
      tC3.setAttribute("x", SC.x + 10); tC3.setAttribute("y", SC.y - 8);
      segs.innerHTML = "";
      C6.svg("line", { x1: SA.x, y1: SA.y, x2: SC.x, y2: SC.y, stroke: "#b9863c", "stroke-width": 2.6 }, segs);
      C6.svg("line", { x1: SC.x, y1: SC.y, x2: SB.x, y2: SB.y, stroke: "#b9863c", "stroke-width": 2.6 }, segs);
      var ac = Math.sqrt(Math.pow(SC.x - SA.x, 2) + Math.pow(SC.y - SA.y, 2)) / 40;
      var cb = Math.sqrt(Math.pow(SB.x - SC.x, 2) + Math.pow(SB.y - SC.y, 2)) / 40;
      var ab = (SB.x - SA.x) / 40;
      var onSeg = Math.abs(SC.y - SA.y) < 6 && SC.x > SA.x && SC.x < SB.x;
      var gap = ac + cb - ab;
      $("shortReadout").classList.toggle("is-bad", !onSeg);
      $("shortReadout").innerHTML = "AC + CB = " + fmt(ac + cb) + "，AB = " + fmt(ab) +
        (onSeg ? "，取等号" : "，大于 AB") +
        "<small>" + (onSeg ? "C 在线段 AB 上时，AC + CB = AB" : "C 不在线段上时，AC + CB &gt; AB——两点之间线段最短") + "</small>";
    }
    draggable(shs, pC, function (p) { SC.x = P6(p.x); SC.y = P6(p.y); updShort(); });
    function P6(v) { return C6.clamp(v, 20, 500); }
    updShort();
  }

  /* 07 分类 */
  var cas = $("caseStage");
  if (cas) {
    var cMode = "on";
    function drawCase() {
      cas.innerHTML = "";
      var u = 40, x0 = 90, y = 100;
      var xb = x0 + 6 * u;
      C6.svg("line", { x1: x0, y1: y, x2: xb, y2: y, stroke: "#a3541f", "stroke-width": 3 }, cas);
      C6.svg("circle", { cx: x0, cy: y, r: 5, fill: "#83401a" }, cas);
      C6.svg("circle", { cx: xb, cy: y, r: 5, fill: "#83401a" }, cas);
      C6.svg("text", { x: x0 - 6, y: y + 26, "font-size": 15, fill: "#83401a" }, cas).textContent = "A";
      C6.svg("text", { x: xb - 6, y: y + 26, "font-size": 15, fill: "#83401a" }, cas).textContent = "B";
      var xc, xd;
      if (cMode === "on") {
        xc = x0 + 2 * u;
        xd = x0 + 1 * u;
        $("caseReadout").innerHTML = "AC = AB − BC = 6 − 4 = 2，AD = ½AC = 1<small>情形一：C 在线段 AB 上</small>";
      } else {
        xc = x0 + 10 * u;
        xd = x0 + 5 * u;
        $("caseReadout").innerHTML = "AC = AB + BC = 6 + 4 = 10，AD = ½AC = 5<small>情形二：C 在 AB 的延长线上</small>";
      }
      C6.svg("line", { x1: xb, y1: y, x2: xc, y2: y, stroke: "#b9863c", "stroke-width": 4 }, cas);
      C6.svg("circle", { cx: xc, cy: y, r: 5, fill: "#b9863c" }, cas);
      C6.svg("text", { x: xc - 5, y: y + 26, "font-size": 15, fill: "#b9863c" }, cas).textContent = "C";
      C6.svg("circle", { cx: xd, cy: y, r: 6, fill: "#a33b24" }, cas);
      C6.svg("text", { x: xd - 6, y: y - 12, "font-size": 15, fill: "#a33b24" }, cas).textContent = "D";
      tick(x0, y, xd, y, "#a33b24", cas);
      tick(xd, y, xc, y, "#a33b24", cas);
      C6.svg("text", { x: 90, y: 158, "font-size": 12, fill: "#96886f" }, cas).textContent = "D 是 AC 的中点，红色刻度表示 AD = DC";
    }
    document.querySelectorAll("#caseBtns button").forEach(function (b) {
      b.addEventListener("click", function () {
        cMode = b.getAttribute("data-case");
        document.querySelectorAll("#caseBtns button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
        drawCase();
      });
    });
    drawCase();
  }
})();
"""
