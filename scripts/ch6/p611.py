# -*- coding: utf-8 -*-
"""6.1.1 立体图形与平面图形"""

TITLE = "立体图形与平面图形"
SUBTITLE = "先分清「立体 / 平面」，再练「从不同方向看」和「展开图」。长春这一章几乎年年从这里出题。"

GOAL = "本节只追三件事：拿到一个物体能判断它是不是立体图形；能说出从前面、左面、上面看到的平面图形；能判断展开图能不能折回原立体图形。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>从实物到图形：立体与平面</h2></div>
    <p class="sec-sub">几何图形是从形形色色的物体外形中抽象出来的。判断标准只有一条：各部分是不是都在同一平面内。</p>
    <div class="card">
      <p class="definition">各部分<mark>不都在</mark>同一平面内的几何图形，是<mark>立体图形</mark>；各部分<mark>都在</mark>同一平面内的，是<mark>平面图形</mark>。</p>
      <p class="note"><b>注意措辞：</b>立体图形的定义是「不都在同一平面内」，不是「都不在同一平面内」。一个长方体有六个面，每个面都是平的，但六个面不共面，所以它是立体图形。</p>
    </div>
    <div class="grid2" id="kindGrid">
      {{KIND_CARDS}}
    </div>
    <p class="note">八个都选对，再往下。选错时看反馈里那句「为什么」。</p>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>柱、锥、球：名字怎么来的</h2></div>
    <p class="sec-sub">点一个立体图形，看它的面、棱、顶点各有多少，以及名字里的「几」指的是什么。</p>
    <div class="card">
      <div class="chips" id="shapeChips">
        <button class="chip is-on" type="button" data-shape="cylinder">圆柱</button>
        <button class="chip" type="button" data-shape="cone">圆锥</button>
        <button class="chip" type="button" data-shape="sphere">球</button>
        <button class="chip" type="button" data-shape="prism">四棱柱</button>
        <button class="chip" type="button" data-shape="pyramid">三棱锥</button>
      </div>
      <div class="stage" id="shapeStage">{{SHAPE_SVGS}}</div>
      <div class="readout" id="shapeInfo">圆柱：上下两个底面是圆，侧面是曲面<small>面 3 个（2 平 + 1 曲）· 棱 0 条 · 顶点 0 个</small></div>
      <p class="note"><b>口诀：</b>柱体上下一样粗，锥体收成一个尖。棱柱、棱锥按<b>底面边数</b>叫几棱柱、几棱锥；正方体、长方体都是四棱柱。</p>
      <p class="note"><b>易错：</b>球只有 1 个面，没有棱、没有顶点；圆柱有 2 个平面和 1 个曲面，也没有棱和顶点。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>从不同方向看：为什么必须说清「从哪看」</h2></div>
    <p class="sec-sub">下面这个立体图形由 9 个大小相同的正方体搭成。点「前 / 左 / 上」，看同一堆方块得到的三张平面图。</p>
    <div class="card">
      <div class="chips" id="dirChips">
        <button class="chip is-on" type="button" data-dir="front">从前面看</button>
        <button class="chip" type="button" data-dir="left">从左面看</button>
        <button class="chip" type="button" data-dir="top">从上面看</button>
      </div>
      <div class="stage stage--tall"><svg id="cubeStage" viewBox="0 0 640 360" role="img" aria-label="9 个正方体搭成的立体图形"></svg></div>
      <div class="grid3 views" id="views">
        <div class="view-card" data-view="front"><small>从前面看</small><svg viewBox="0 0 120 120"></svg></div>
        <div class="view-card" data-view="left"><small>从左面看</small><svg viewBox="0 0 120 120"></svg></div>
        <div class="view-card" data-view="top"><small>从上面看</small><svg viewBox="0 0 120 120"></svg></div>
      </div>
      <div class="readout" id="dirReadout">从前面看：看到 3 列，从左到右高度是 2、3、1<small>换一个方向，同一堆方块就换一张图——所以「从哪看」是结论成立的条件</small></div>
      <p class="note"><b>为什么非要这个条件：</b>把方向一换，「看到的图形」立刻变。教材不写「三视图」这个名词，只说「从前面、左面、上面看」，就是要你先建立「方向决定投影」这件事。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>展开图：把表面摊平</h2></div>
    <p class="sec-sub">有些立体图形由平面图形围成，把它的表面适当展开，得到的平面图形叫这个立体图形的展开图。</p>
    <div class="card">
      <div class="chips" id="netChips">
        <button class="chip is-on" type="button" data-net="cylinder">圆柱</button>
        <button class="chip" type="button" data-net="cone">圆锥</button>
        <button class="chip" type="button" data-net="prism">三棱柱</button>
        <button class="chip" type="button" data-net="cuboid">长方体</button>
        <button class="chip" type="button" data-net="sphere">球</button>
      </div>
      <div class="stage" id="netBox"></div>
      <div class="readout" id="netInfo">圆柱的展开图：一个长方形 + 两个圆<small>长方形的一条边等于底面圆的周长</small></div>
      <p class="note"><b>判断方法：</b>展开图里的每一个面，都要能在原立体图形上找到对应的面；面的形状、个数、相对位置都要对得上。球由曲面围成，没有平面展开图。</p>
    </div>
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>正方体的展开图：先记口诀，再看反例</h2></div>
    <p class="sec-sub">正方体共有 11 种展开图：一四一型 6 种、二三一型 3 种、二二二型 1 种、三三型 1 种。点下面展开图里的任意一个面，看它的相对面。</p>
    <div class="card">
      <div class="stage"><svg id="net141" viewBox="0 0 240 180" role="img" aria-label="一四一型正方体展开图"></svg></div>
      <div class="readout" id="faceReadout">点一个面，找它的相对面<small>口诀：相间、Z 端是对面</small></div>
      <div class="grid2 mt">
        <div class="net-cell"><svg viewBox="0 0 120 120"><g fill="#f0e0c4" stroke="#a3541f" stroke-width="1.5"><rect x="15" y="15" width="45" height="45"/><rect x="60" y="15" width="45" height="45"/><rect x="15" y="60" width="45" height="45"/><rect x="60" y="60" width="45" height="45"/></g><path d="M30 30 90 90M90 30 30 90" stroke="#a33b24" stroke-width="2.5"/></svg><small>「田」字形：不能折</small></div>
        <div class="net-cell"><svg viewBox="0 0 120 120"><g fill="#f0e0c4" stroke="#a3541f" stroke-width="1.5"><rect x="15" y="20" width="35" height="35"/><rect x="50" y="20" width="35" height="35"/><rect x="50" y="55" width="35" height="35"/><rect x="85" y="55" width="20" height="20"/></g><path d="M35 37 90 72" stroke="#a33b24" stroke-width="2.5"/></svg><small>「凹」字形：不能折</small></div>
      </div>
      <p class="note"><b>口诀怎么用：</b>在同一行（或同一列）里隔一个的两个面是相对面；呈「Z」字形两端的两个面是相对面。找到相对面，就能回答「已知下面是③，上面是哪个面」这类题。</p>
      <p class="note"><b>为什么「田」「凹」不行：</b>四个面围成一圈时，总有两个面被折到同一个位置，必然重叠，缺的那个面就空着。</p>
    </div>
  </section>

  <section id="s06">
    <div class="sec-head"><span class="sec-no">06</span><h2>图形语言：把「看到的」说成「平面图形」</h2></div>
    <p class="sec-sub">几何的第一道坎是「文字 ↔ 图形」互译。先做三组，每组选完看理由。</p>
    <div class="card">
      <p class="qline">1. 一个圆柱竖放在桌面上，从上面看，得到的平面图形是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">圆</button>
        <button type="button" data-ok="0">长方形</button>
        <button type="button" data-ok="0">三角形</button>
        <div class="pick__fb" data-fb="圆柱的上下底面是圆，从上往下看只能看到那个圆面；长方形是从前面看得到的。">圆柱的上下底面是圆，从上往下看只能看到那个圆面；长方形是从前面看得到的。</div>
      </div>
      <p class="qline mt">2. 一个圆锥，从前面看，得到的平面图形是（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="1">三角形</button>
        <button type="button" data-ok="0">圆</button>
        <button type="button" data-ok="0">扇形</button>
        <div class="pick__fb" data-fb="圆锥从前面看是一个等腰三角形；圆是从上面看；扇形是它的侧面展开图，不是看到的图形。">圆锥从前面看是一个等腰三角形；圆是从上面看；扇形是它的侧面展开图，不是看到的图形。</div>
      </div>
      <p class="qline mt">3. 下面哪个图形不可能是某个立体图形的展开图（　）</p>
      <div class="pick" data-pick>
        <button type="button" data-ok="0">六个正方形组成的「一四一」</button>
        <button type="button" data-ok="0">一个长方形和两个圆</button>
        <button type="button" data-ok="1">四个正方形组成的「田」</button>
        <div class="pick__fb" data-fb="「田」字形折叠时会有两个面重叠、另两个位置空着，围不成正方体。">「田」字形折叠时会有两个面重叠、另两个位置空着，围不成正方体。</div>
      </div>
    </div>
  </section>

  <section id="s07">
    <div class="sec-head"><span class="sec-no">07</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把「不都在」读成「都不在」</h3><p>长方体每个面都是平的，但六个面不共面，仍是<b>立体图形</b>。判断看「是否全在同一平面内」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>说球可以展开</h3><p>球由曲面围成，<b>没有平面展开图</b>。能展开的前提是「由平面图形围成」。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>三视图方向混着用</h3><p>「从上面看」得到的是俯视图，不是主视图。做题先圈出「从哪面看」四个字。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>把展开图当折叠图</h3><p>展开图上相邻的两个面，折起来后可能相邻也可能相对，要看<b>折叠方向</b>，不能按纸面位置直接判断。</p></div>
    </div>
  </section>

  <section id="s08">
    <div class="sec-head"><span class="sec-no">08</span><h2>小结与长春中考连接</h2></div>
    <div class="conclusion">
      本节两条主线：<b>方向决定投影</b>，<b>展开要能折回去</b>。判断立体图形看「是否全在同一平面内」；三视图先圈方向；展开图先找相对面。
      <p class="transfer"><b>最容易丢分的地方：</b>方向看错；把「不都在」读成「都不在」；认为球能展开；按纸面相邻关系判断折叠后的相邻关系。</p>
      <div class="exam">
        <b>长春真题回看：</b><br>
        2021 第 3 题（3 分）：给三视图判断几何体 → <b>圆柱</b>。<br>
        2022 第 1 题（3 分）：5 个相同小正方体组合，选主视图。<br>
        2024 第 2 题（3 分）：四角亭航拍图判断图③ → <b>俯视图</b>。<br>
        2025 第 2 题（3 分）：下面几何体中为圆锥的是。<br>
        2023 第 4 题（3 分）：多面体展开图，已知底面是③，问上面是哪个面 → 考<b>相对面</b>。<br>
        2025 第 13 题（3 分）：正十二面体展开图，每个面是正五边形，求 ∠α → <b>36°</b>（360°−3×108°）。
      </div>
      <p class="transfer"><b>命题落点：</b>本章在长春卷里固定 1 道选择 3 分，偶尔 1 道填空 3 分，全卷不考本章独立证明。立体图形识别、三视图、展开图与相对面是必拿分点，复习优先级最高。</p>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">09</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列几何图形中，是平面图形的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 圆柱</button>
          <button type="button" data-ok="1">B. 三角形</button>
          <button type="button" data-ok="0">C. 圆锥</button>
          <button type="button" data-ok="0">D. 球</button>
        </div>
        <div class="q__fb"><b>解析：</b>三角形的各部分都在同一平面内；圆柱、圆锥、球都是立体图形。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 一个圆柱竖放在水平桌面上，从上面看到的平面图形是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 圆</button>
          <button type="button" data-ok="0">B. 长方形</button>
          <button type="button" data-ok="0">C. 三角形</button>
          <button type="button" data-ok="0">D. 梯形</button>
        </div>
        <div class="q__fb"><b>解析：</b>从上往下看只能看到圆形底面；长方形是从前面看。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 一个正方体的展开图是「一四一」型，中间一行四个面从左到右记为 ①②③④，第 1 个面上面贴着 ⑤，第 3 个面下面贴着 ⑥。与 ① 相对的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. ②</button>
          <button type="button" data-ok="1">B. ③</button>
          <button type="button" data-ok="0">C. ④</button>
          <button type="button" data-ok="0">D. ⑤</button>
        </div>
        <div class="q__fb"><b>解析：</b>同一行隔一个的两个面相对，① 与 ③ 相对；② 与 ④ 相对；⑤ 与 ⑥ 相对。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 球可以展开成一个圆</button>
          <button type="button" data-ok="0">B. 圆柱有 6 个面、12 条棱</button>
          <button type="button" data-ok="1">C. 正方体和长方体都是四棱柱</button>
          <button type="button" data-ok="0">D. 棱柱的「几」指的是顶点的个数</button>
        </div>
        <div class="q__fb"><b>解析：</b>球由曲面围成，没有平面展开图；圆柱 3 个面、0 条棱；棱柱的「几」指底面边数，正方体、长方体底面都是四边形，所以都是四棱柱。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 由 5 个相同的小正方体搭成的几何体，从前面看得到 3 列，从左到右的高度依次是 1、2、1。若把最右边一列的小正方体拿走，从前面看得到（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3 列，高度 1、2、1</button>
          <button type="button" data-ok="1">B. 2 列，高度 1、2</button>
          <button type="button" data-ok="0">C. 2 列，高度 2、1</button>
          <button type="button" data-ok="0">D. 1 列，高度 2</button>
        </div>
        <div class="q__fb"><b>解析：</b>最右一列只有 1 层，拿走这一列后，从前面看只剩左边两列，高度 1、2。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 6.1.1</h2>
  <p>2024 人教版七上第 6 章 6.1.1，教材安排 2 课时（认识立体/平面图形；从不同方向看、展开图）。核对日期 2026-11-30。</p>

  <h3>本节目标</h3>
  <p>能按「各部分是否都在同一平面内」区分立体与平面图形；能说出常见柱、锥、球的名称与面棱顶点数；能画出从前面、左面、上面看到的平面图形；能判断展开图与相对面。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「同一个圆柱，从上面看是圆，从前面看是长方形。东西没变，图变了，变的只是你看的方向。所以做题时第一件事不是想，是先圈出『从哪面看』。」</p>

  <h3>5 个追问（按顺序）</h3>
  <ol>
    <li>「长方体每个面都是平的，它为什么还是立体图形？」期望：六个面不共面，各部分不都在同一平面内。</li>
    <li>「圆柱有几条棱？」期望：0 条，两个底面是圆，没有棱。</li>
    <li>「同一个立体图形，三张图为什么不同？」期望：观察方向不同，投影不同。</li>
    <li>「球能不能展开成平面图形？」期望：不能，由曲面围成。</li>
    <li>「展开图里隔一个的两个面，折起来是什么关系？」期望：相对面。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="standard" data-target="s03" data-note="标准例：先看三视图切换，让学生说方向变了什么变。">标准例</button>
    <button class="tool-btn" type="button" data-preset="error" data-target="s05" data-note="易错例：直接看「田」「凹」为什么不能折。">易错例</button>
    <button class="tool-btn" type="button" data-preset="challenge" data-target="quizSec" data-note="挑战例：直接做 2023 年第 4 题式的相对面判断。">挑战例</button>
  </div>
  <p id="presetNote">标准例：从三视图开始；易错例：直接看反例；挑战例：跳到检测。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「长方体每个面都是平的，应该是平面图形。」→ 回到定义：看六个面是否共面，不共面就是立体图形。</li>
    <li>「圆柱有两个圆面，所以有 2 条棱。」→ 棱是面与面相交成的线，圆柱侧面是曲面，两个底面与侧面的交线是曲线，教材不把它们叫棱。</li>
    <li>「展开图里挨着的两个面，折起来肯定相邻。」→ 用一四一展开图折一次，指出纸面上相邻、折后可能相对的情况。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：定义（是否全在同一平面内）→ 三方向（前、左、上）→ 展开（找相对面）。题单 5 题：立体识别、三视图、展开图、相对面、小正方体增减。</p>

  <h3>课后 1 题</h3>
  <p>一个正方体展开图中间一行四个面，第 2 个面上面贴一个面、第 3 个面下面贴一个面。问：与第 1 个面相对的是哪个面？答：第 3 个面（隔一个相对）。</p>

  <h3>长春落点</h3>
  <p>2021 第 3 题、2022 第 1 题、2024 第 2 题、2025 第 2 题连续考立体图形与三视图；2023 第 4 题、2025 第 13 题考展开图与相对面。固定 1 道选择 3 分，偶尔 1 道填空 3 分，不考本章独立证明。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；拷到 U 盘或校园网电脑双击即可。手机竖屏可用，投影模式在右上角。</p>
"""

EXTRA_CSS = r"""
  .mini { padding: 12px 14px; border: 1px solid var(--line); border-radius: 10px; background: #fff; }
  .mini h3 { margin: 0; font-family: var(--serif); font-size: 16px; }
  .mini p { margin: 4px 0 0; font-size: 12.5px; color: var(--ink3); }
  .shape-pick { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 10px; }
  .shape-pick button { border: 1px solid var(--line); border-radius: 9px; background: #fff; padding: 4px; cursor: pointer; }
  .shape-pick button.is-on { border-color: var(--brand); background: #fbf5e8; }
  .shape-pick svg { display: block; width: 100%; height: auto; }
  .views { margin-top: 12px; }
  .view-card { padding: 8px; border: 1px solid var(--line); border-radius: 9px; background: #fff; transition: .18s; }
  .view-card small { display: block; text-align: center; font-size: 12px; color: var(--ink3); }
  .view-card svg { display: block; width: 100%; height: auto; }
  .view-card.is-on { border-color: var(--brand); box-shadow: 0 0 0 2px rgba(163,84,31,.12); }
  .view-card.is-on small { color: var(--brand); font-weight: 600; }
  @media (max-width: 760px) { .shape-pick { grid-template-columns: repeat(3, 1fr); } }
"""

KIND_ITEMS = [
    ("足球", "球的表面是曲面，各部分不在同一平面内", "solid"),
    ("黑板面", "整个面在同一平面内", "plane"),
    ("易拉罐", "上下两个圆面和一个侧面，不共面", "solid"),
    ("课本封面", "一个平面图形", "plane"),
    ("魔方", "六个面不共面", "solid"),
    ("交通标志的圆面", "在同一平面内", "plane"),
    ("粉笔盒", "六个面不共面", "solid"),
    ("一张作业纸", "在同一平面内", "plane"),
]

kind_html = []
for name, why, ans in KIND_ITEMS:
    kind_html.append(
        '      <div class="mini"><h3>%s</h3><p>%s</p>'
        '<div class="pick" data-pick>'
        '<button type="button" data-ok="%s">立体图形</button>'
        '<button type="button" data-ok="%s">平面图形</button>'
        '<div class="pick__fb">%s</div></div></div>'
        % (name, "", "1" if ans == "solid" else "0", "1" if ans == "plane" else "0", why)
    )
KIND_CARDS = "\n".join(kind_html)

# 形状 SVG 由 JS 生成，避免静态重复
SHAPE_SVGS = '<div class="shape-pick" id="shapePick"></div>'

SCRIPT = r"""
(function () {
  "use strict";
  var fmt = C6.fmt, $ = C6.$;

  /* 02 立体图形信息 */
  var SHAPES = {
    cylinder: { name: "圆柱", face: "面 3 个（2 个平面 + 1 个曲面）", edge: "棱 0 条", vertex: "顶点 0 个", text: "上下两个底面是圆，侧面是曲面", tip: "两个底面与侧面的交线是曲线，教材不把它叫棱" },
    cone: { name: "圆锥", face: "面 2 个（1 个平面 + 1 个曲面）", edge: "棱 0 条", vertex: "顶点 1 个", text: "底面是圆，侧面是曲面，收成一个尖", tip: "顶点只有 1 个" },
    sphere: { name: "球", face: "面 1 个（曲面）", edge: "棱 0 条", vertex: "顶点 0 个", text: "整个表面是一个曲面", tip: "球没有平面展开图" },
    prism: { name: "四棱柱", face: "面 6 个（都是平面）", edge: "棱 12 条", vertex: "顶点 8 个", text: "上下两个底面都是四边形，侧面是 4 个长方形", tip: "正方体、长方体都是四棱柱" },
    pyramid: { name: "三棱锥", face: "面 4 个（都是平面）", edge: "棱 6 条", vertex: "顶点 4 个", text: "底面是三角形，三个侧面也是三角形", tip: "「三」指底面是三角形" }
  };
  var svgOf = {
    cylinder: '<svg viewBox="0 0 120 120"><ellipse cx="60" cy="26" rx="34" ry="12" fill="#e8d3ae" stroke="#8a6d45" stroke-width="1.5"/><path d="M26 26v60a34 12 0 0 0 68 0V26" fill="#d9bd8f" fill-opacity=".55" stroke="#8a6d45" stroke-width="1.5"/><ellipse cx="60" cy="86" rx="34" ry="12" fill="none" stroke="#8a6d45" stroke-width="1.5" stroke-dasharray="4 4"/></svg>',
    cone: '<svg viewBox="0 0 120 120"><ellipse cx="60" cy="90" rx="34" ry="12" fill="#d9bd8f" fill-opacity=".55" stroke="#8a6d45" stroke-width="1.5"/><path d="M60 14 26 90a34 12 0 0 0 68 0Z" fill="#e8d3ae" stroke="#8a6d45" stroke-width="1.5"/></svg>',
    sphere: '<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="40" fill="#e8d3ae" stroke="#8a6d45" stroke-width="1.5"/><ellipse cx="60" cy="60" rx="40" ry="14" fill="none" stroke="#8a6d45" stroke-width="1.2" stroke-dasharray="5 4"/><ellipse cx="60" cy="60" rx="14" ry="40" fill="none" stroke="#8a6d45" stroke-width="1.2" stroke-dasharray="5 4"/></svg>',
    prism: '<svg viewBox="0 0 120 120"><polygon points="28,44 86,44 86,102 28,102" fill="#e8d3ae" stroke="#8a6d45" stroke-width="1.5"/><polygon points="28,44 46,24 104,24 86,44" fill="#f2e2c8" stroke="#8a6d45" stroke-width="1.5"/><polygon points="86,44 104,24 104,82 86,102" fill="#c9a877" fill-opacity=".7" stroke="#8a6d45" stroke-width="1.5"/></svg>',
    pyramid: '<svg viewBox="0 0 120 120"><polygon points="60,16 22,96 98,96" fill="#e8d3ae" stroke="#8a6d45" stroke-width="1.5"/><polygon points="22,96 60,16 74,88" fill="#c9a877" fill-opacity=".55" stroke="#8a6d45" stroke-width="1.5"/><path d="M22 96 74 88 98 96" fill="none" stroke="#8a6d45" stroke-width="1.5" stroke-dasharray="4 4"/></svg>'
  };
  var shapePick = $("shapePick");
  if (shapePick) {
    Object.keys(svgOf).forEach(function (k, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("data-shape", k);
      b.innerHTML = svgOf[k] + '<span style="display:block;font-size:11px;color:#5f5443">' + SHAPES[k].name + "</span>";
      if (i === 0) b.classList.add("is-on");
      b.addEventListener("click", function () { pickShape(k); });
      shapePick.appendChild(b);
    });
  }
  function pickShape(k) {
    shapePick.querySelectorAll("button").forEach(function (b) {
      b.classList.toggle("is-on", b.getAttribute("data-shape") === k);
    });
    var s = SHAPES[k];
    $("shapeInfo").innerHTML = s.name + "：" + s.text +
      "<small>" + s.face + " · " + s.edge + " · " + s.vertex + "；" + s.tip + "</small>";
  }
  if (shapePick) pickShape("cylinder");

  /* 03 三视图 */
  var CUBES = [[0,0,0],[1,0,0],[2,0,0],[0,1,0],[0,2,0],[0,0,1],[1,0,1],[0,1,1],[1,0,2]];
  function P(x, y, z) { return [320 + (x - y) * 40, 215 + (x + y) * 20 - z * 44]; }
  function poly(pts, fill, parent) {
    var s = pts.map(function (p) { return p[0] + "," + p[1]; }).join(" ");
    C6.svg("polygon", { points: s, fill: fill, stroke: "#8a6d45", "stroke-width": 1, "stroke-linejoin": "round" }, parent);
  }
  var stage = $("cubeStage");
  if (stage) {
    var g = C6.svg("g", {}, stage);
    CUBES.slice().sort(function (a, b) {
      return (a[0] + a[1]) - (b[0] + b[1]) || a[2] - b[2];
    }).forEach(function (c) {
      var x = c[0], y = c[1], z = c[2];
      poly([P(x + 1, y, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x + 1, y, z + 1)], "#d9bd8f", g);
      poly([P(x, y + 1, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], "#c9a877", g);
      poly([P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], "#eddcbe", g);
    });
    C6.svg("text", { x: 26, y: 340, fill: "#96886f", "font-size": 12 }, stage).textContent = "9 个大小相同的正方体";
  }
  function has(x, y, z) {
    return CUBES.some(function (c) { return c[0] === x && c[1] === y && c[2] === z; });
  }
  function gridSVG(svg, cols, rows, test, orderX, orderY) {
    var cell = 34, ox = (120 - cols * cell) / 2, oy = (120 - rows * cell) / 2;
    svg.innerHTML = "";
    for (var r = 0; r < rows; r++) {
      for (var c = 0; c < cols; c++) {
        var on = test(orderX[c], orderY[r]);
        C6.svg("rect", {
          x: ox + c * cell, y: oy + r * cell, width: cell, height: cell,
          fill: on ? "#d9bd8f" : "none", stroke: "#c8b998", "stroke-width": on ? 1.2 : .8
        }, svg);
      }
    }
    C6.svg("rect", { x: ox, y: oy, width: cols * cell, height: rows * cell, fill: "none", stroke: "#8f7c5c", "stroke-width": 1.4 }, svg);
  }
  var viewFront = document.querySelector('[data-view="front"] svg');
  var viewLeft = document.querySelector('[data-view="left"] svg');
  var viewTop = document.querySelector('[data-view="top"] svg');
  if (viewFront && viewLeft && viewTop) {
    gridSVG(viewFront, 3, 3, function (x, z) { return -1 !== [0,1,2].map(function (y) { return has(x, y, z); }).indexOf(true); },
      [0, 1, 2], [2, 1, 0]);
    gridSVG(viewLeft, 3, 3, function (y, z) { return -1 !== [0,1,2].map(function (x) { return has(x, y, z); }).indexOf(true); },
      [2, 1, 0], [2, 1, 0]);
    gridSVG(viewTop, 3, 3, function (x, y) { return -1 !== [0,1,2].map(function (z) { return has(x, y, z); }).indexOf(true); },
      [0, 1, 2], [2, 1, 0]);
  }
  var DIRTEXT = {
    front: "从前面看：看到 3 列，从左到右高度是 2、3、1",
    left: "从左面看：看到 3 列，从左到右高度是 1、2、3",
    top: "从上面看：看到 3 行，上面两行各 1 个，最下面一行 3 个"
  };
  var DIRTIP = {
    front: "方向换成左面，图就变成 1、2、3——同一堆方块，方向决定投影",
    left: "从左边看，最靠近你的那一列最矮，所以是 1、2、3",
    top: "从上往下看，看到的是底面的占地形状，和高度无关"
  };
  document.querySelectorAll("#dirChips .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.getAttribute("data-dir");
      document.querySelectorAll("#dirChips .chip").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      document.querySelectorAll(".view-card").forEach(function (v) {
        v.classList.toggle("is-on", v.getAttribute("data-view") === k);
      });
      $("dirReadout").innerHTML = DIRTEXT[k] + "<small>" + DIRTIP[k] + "</small>";
    });
  });
  document.querySelectorAll(".view-card").forEach(function (v) {
    if (v.getAttribute("data-view") === "front") v.classList.add("is-on");
  });

  /* 04 展开图 */
  var NETS = {
    cylinder: '<svg viewBox="0 0 260 200"><rect x="60" y="66" width="140" height="72" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><circle cx="130" cy="38" r="22" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/><circle cx="130" cy="166" r="22" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/><path d="M60 102h140" stroke="#8a6d45" stroke-dasharray="5 4"/></svg>',
    cone: '<svg viewBox="0 0 260 200"><path d="M120 26 44 136a86 86 0 0 0 152 0Z" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><circle cx="120" cy="164" r="22" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/></svg>',
    prism: '<svg viewBox="0 0 260 200"><rect x="34" y="70" width="64" height="70" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><rect x="98" y="70" width="64" height="70" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/><rect x="162" y="70" width="64" height="70" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><polygon points="34,70 66,36 98,70" fill="#f3e5cd" stroke="#a3541f" stroke-width="1.6"/><polygon points="34,140 66,174 98,140" fill="#f3e5cd" stroke="#a3541f" stroke-width="1.6"/></svg>',
    cuboid: '<svg viewBox="0 0 260 200"><rect x="34" y="66" width="52" height="52" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><rect x="86" y="66" width="52" height="52" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/><rect x="138" y="66" width="52" height="52" fill="#efdfc2" stroke="#a3541f" stroke-width="1.6"/><rect x="190" y="66" width="40" height="52" fill="#e8d3ae" stroke="#a3541f" stroke-width="1.6"/><rect x="86" y="14" width="52" height="52" fill="#f3e5cd" stroke="#a3541f" stroke-width="1.6"/><rect x="138" y="118" width="52" height="52" fill="#f3e5cd" stroke="#a3541f" stroke-width="1.6"/></svg>',
    sphere: '<div style="padding:26px 10px;text-align:center;color:#5f5443;font-family:var(--serif);font-size:18px">球的表面是一个曲面，<br>没有平面展开图。</div>'
  };
  var NETINFO = {
    cylinder: "圆柱的展开图：一个长方形 + 两个圆<small>长方形的长等于底面圆的周长</small>",
    cone: "圆锥的展开图：一个扇形 + 一个圆<small>扇形的弧长等于底面圆的周长</small>",
    prism: "三棱柱的展开图：三个长方形 + 两个三角形<small>两个三角形分别在同一个长方形的上下两侧</small>",
    cuboid: "长方体的展开图：六个长方形<small>相对的两个面完全相同，折起来正好相对</small>",
    sphere: "球没有平面展开图<small>因为它的表面是曲面，不是由平面图形围成的</small>"
  };
  document.querySelectorAll("#netChips .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.getAttribute("data-net");
      document.querySelectorAll("#netChips .chip").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      $("netBox").innerHTML = NETS[k];
      $("netInfo").innerHTML = NETINFO[k];
    });
  });
  if ($("netBox")) { $("netBox").innerHTML = NETS.cylinder; }
  /* 05 一四一展开图 */
  var cells = [[1,0],[0,1],[1,1],[2,1],[3,1],[2,2]];
  var pairs = { 0: 5, 5: 0, 1: 3, 3: 1, 2: 4, 4: 2 };
  // 编号：0 上flap, 1~4 中间一行, 5 下flap；相对：0-5, 1-3, 2-4
  var net141 = $("net141");
  if (net141) {
    var S = 42, OX = 18, OY = 18;
    net141.innerHTML = "";
    var g = C6.svg("g", {}, net141);
    cells.forEach(function (c, i) {
      var r = C6.svg("rect", {
        x: OX + c[0] * S, y: OY + c[1] * S, width: S, height: S,
        fill: "#f0e0c4", stroke: "#a3541f", "stroke-width": 1.5, "data-i": i
      }, g);
      r.style.cursor = "pointer";
      C6.svg("text", {
        x: OX + c[0] * S + S / 2, y: OY + c[1] * S + S / 2 + 6,
        "text-anchor": "middle", "font-size": 15, fill: "#83401a"
      }, g).textContent = ["⑤","①","②","③","④","⑥"][i];
      r.addEventListener("click", function () {
        var j = pairs[i];
        g.querySelectorAll("rect").forEach(function (x) {
          var k = Number(x.getAttribute("data-i"));
          x.setAttribute("fill", k === i ? "#e8c99a" : (k === j ? "#d9bd8f" : "#f0e0c4"));
          x.setAttribute("stroke-width", (k === i || k === j) ? 3 : 1.5);
        });
        var a = ["⑤","①","②","③","④","⑥"][i], b = ["⑤","①","②","③","④","⑥"][j];
        $("faceReadout").innerHTML = a + " 与 " + b + " 是相对面<small>它们在中间一行的位置隔一个，折起来正好一前一后</small>";
      });
    });
  }
})();
"""

SECTIONS = SECTIONS.replace('{{KIND_CARDS}}', KIND_CARDS).replace('{{SHAPE_SVGS}}', SHAPE_SVGS)
