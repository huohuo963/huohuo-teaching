# -*- coding: utf-8 -*-
"""12.1.1 全面调查（2 屏：划记法逐人登记 / 调查范围放大后的代价）"""

TITLE = "全面调查"
SUBTITLE = "把全班每一个人都问一遍，才叫全面调查；人数一多，这件事就做不动了。"

GOAL = "本节做两件事：用划记法把全班 40 个人的选择一个一个登记下来，看频数表怎么长出来；再把调查范围从全班拉到全校，看询问次数和耗时怎么涨。对应课本 p158 的全面调查、总体与个体，p159 的划记法与统计表。"

# 40 名同学的选项，按均匀分布铺开，避免同类扎堆
COUNTS = [("文学", 8), ("科技", 12), ("体育", 10), ("艺术", 6), ("劳技", 4)]
_pool = []
for _name, _c in COUNTS:
    for _i in range(_c):
        _pool.append(((_i + 0.5) / _c, _name))
_pool.sort()
ORDER = "[" + ",".join('"%s"' % n for _, n in _pool) + "]"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>一个一个登记：划记法</h2></div>
    <p class="sec-sub">每按一次「登记下一位」，就有一位同学的选择落进表里；划记栏用「正」字累积。</p>
    <div class="card">
      <div class="stepbtns">
        <button class="btn btn--primary" type="button" id="regNext">登记下一位</button>
        <button class="btn" type="button" id="regReset">重来</button>
      </div>
      <div class="readout" id="regReadout">已登记 0 / 40</div>
      <div class="scalebar"><i id="regBar"></i></div>
      <table class="dtable">
        <thead><tr><th style="width:26%">最喜欢的课外活动</th><th>划记</th><th style="width:18%">频数</th></tr></thead>
        <tbody>
          <tr id="regRow0"><td class="name">文学</td><td id="regMark0" class="num">　</td><td id="regNum0" class="num">0</td></tr>
          <tr id="regRow1"><td class="name">科技</td><td id="regMark1" class="num">　</td><td id="regNum1" class="num">0</td></tr>
          <tr id="regRow2"><td class="name">体育</td><td id="regMark2" class="num">　</td><td id="regNum2" class="num">0</td></tr>
          <tr id="regRow3"><td class="name">艺术</td><td id="regMark3" class="num">　</td><td id="regNum3" class="num">0</td></tr>
          <tr id="regRow4"><td class="name">劳技</td><td id="regMark4" class="num">　</td><td id="regNum4" class="num">0</td></tr>
        </tbody>
      </table>
      <p class="note"><b>课本 p158：</b>考察<b>全体对象</b>的调查叫作<b>全面调查</b>；要考察的全体对象称为<b>总体</b>，组成总体的每一个考察对象称为<b>个体</b>。<b>p159：</b>用「正」字划记整理数据，得到频数表。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>范围一放大，全面调查就做不动了</h2></div>
    <p class="sec-sub">拖动滑杆，把调查对象从「全班」换成「全年级」「全校」；每人按询问 10 秒计算。</p>
    <div class="card">
      <div class="slider-row">
        <label for="costRange">调查人数</label>
        <input id="costRange" type="range" min="40" max="4000" step="40" value="40">
        <span class="slider-val" id="costVal">40 人</span>
      </div>
      <div class="scalebar"><i id="costBar"></i></div>
      <div class="termstrip">
        <div class="cell"><small>询问次数</small><b id="costAsk">40 次</b></div>
        <div class="cell"><small>预计耗时</small><b id="costTime">约 7 分钟</b></div>
        <div class="cell"><small>一节课 40 分钟</small><b id="costLesson">查得完</b></div>
        <div class="cell"><small>做法</small><b id="costWay">全面调查</b></div>
      </div>
      <div class="readout" id="costReadout">全班 40 人，一节课能查完，适合全面调查。</div>
      <p class="note"><b>课本 p160：</b>当调查对象很多、调查具有破坏性时，全面调查既费时又费力，甚至不可能完成——于是需要<b>抽样调查</b>。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>把「调查了很多人」当全面调查</h3><p>全面调查的关键是<b>全体对象一个不落</b>，不是「问了很多」。抽了 1000 人但没覆盖全体，仍是抽样调查。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>总体与个体搞反</h3><p>考察全校学生视力，<b>总体</b>是全校学生的视力情况，<b>个体</b>是每名学生的视力，不是「全校学生」这 2400 个人。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>划记不记「正」</h3><p>划记法每 5 个画一个「正」，最后一个「正」没写满时，要按笔画数清剩余个数，不能直接当 5。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>什么场合都全面调查</h3><p>灯泡寿命、炮弹威力这类<b>有破坏性</b>的调查不能全面查；全国收视率也没法逐户问。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>全面调查＝全体对象都查到，一个不落</b>；<b>总体是全体对象的某项指标，个体是其中每一个</b>；<b>人数一多、调查有破坏性，就查不动了</b>。
      <p class="transfer"><b>最容易丢分：</b>把总体写成「全校学生」而不是「全校学生的视力」；以为问的人多就是全面调查。</p>
      <div class="exam">
        <b>长春真题回看：</b>2023 年第 19 题（7 分）以 BMI 为情境，「随机抽取了一部分员工」——第一步就要判断这是<b>抽样调查</b>，并说出样本容量；2024 年第 19 题（7 分）从初中部、高中部各抽 20 人，同样是抽样调查。判断调查方式、指出总体与个体，是这两题的第一问。<br>
        <b>教材复习题原型：</b>判断哪些调查适合全面调查；指出总体、个体；用划记法整理数据并填频数表。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 下列调查中，适合全面调查的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 一批灯泡的使用寿命</button>
          <button type="button" data-ok="1">B. 班级同学的身高</button>
          <button type="button" data-ok="0">C. 全国电视节目的收视率</button>
          <button type="button" data-ok="0">D. 某河流的水质情况</button>
        </div>
        <div class="q__fb"><b>解析：</b>班级人数少、调查没有破坏性，适合全面调查；灯泡寿命检测有破坏性，全国收视率与河流水质范围太大，只能抽样。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 要了解全校 2400 名学生的视力情况，从中抽取 200 名学生调查。下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2400 名学生是总体</button>
          <button type="button" data-ok="1">B. 每名学生的视力是个体</button>
          <button type="button" data-ok="0">C. 200 名学生是样本容量</button>
          <button type="button" data-ok="0">D. 这是全面调查</button>
        </div>
        <div class="q__fb"><b>解析：</b>总体是 2400 名学生的视力情况，个体是每名学生的视力，样本容量是 200（不带单位「名」），抽取一部分属于抽样调查。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 用划记法统计，某一类画了 3 个完整的「正」字，又画了 2 画，这一类有（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 5 人</button>
          <button type="button" data-ok="0">B. 15 人</button>
          <button type="button" data-ok="1">C. 17 人</button>
          <button type="button" data-ok="0">D. 32 人</button>
        </div>
        <div class="q__fb"><b>解析：</b>一个「正」字 5 画，3 个是 15 人，再加 2 画，共 17 人。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 某班 40 人，喜欢篮球的有 12 人，喜欢足球的有 10 人。若用全面调查统计全班喜好，下列说法正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 全体 40 名同学是总体</button>
          <button type="button" data-ok="0">B. 12 名喜欢篮球的同学是样本</button>
          <button type="button" data-ok="0">C. 这次调查属于抽样调查</button>
          <button type="button" data-ok="0">D. 个体是「喜欢篮球」</button>
        </div>
        <div class="q__fb"><b>解析：</b>全班 40 人都查了，是全面调查；总体是全班同学的喜好情况，个体是每名同学的喜好；12 人只是其中一类的频数。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 要检查一批炮弹的杀伤半径，最合适的做法是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 全面调查，每一发都试</button>
          <button type="button" data-ok="1">B. 抽样调查，抽取一部分试射</button>
          <button type="button" data-ok="0">C. 只查第一发</button>
          <button type="button" data-ok="0">D. 不用调查</button>
        </div>
        <div class="q__fb"><b>解析：</b>试射有破坏性，不可能每一发都试，只能抽取一部分作为样本，用样本情况估计整批。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 12.1.1 全面调查</h2>
  <p>2024 人教版七下第十二章 12.1.1（p158–159），教材 1 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>知道全面调查是考察全体对象；能指出总体与个体；会用划记法整理数据、读频数表；能判断什么场合不适合全面调查。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「要知道我们班同学最喜欢哪类课外活动，最笨也最可靠的办法是什么？一个一个问。问完 40 个人，一个不落，这就叫全面调查。今天先真的问一遍，再想想：如果换成全校 4000 人，还问得完吗？」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「问了 30 个人，算全面调查吗？」期望：不算，还差 10 个。</li>
    <li>「总体是 40 名同学，还是 40 名同学的喜好？」期望：是喜好这个指标。</li>
    <li>「划记时为什么要画正字？」期望：每 5 个一组，数得快、不重不漏。</li>
    <li>「全校 4000 人，每人 10 秒，要多久？」期望：约 11 小时。</li>
    <li>「什么调查不能全面查？」期望：有破坏性的，如灯泡寿命、炮弹试射。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="reg" data-target="s01" data-note="登记：连点 10 次，看划记栏长出一个完整的正字。">划记登记</button>
    <button class="tool-btn" type="button" data-preset="cost" data-target="s02" data-note="代价：滑杆拉到 2400 人，耗时超过一节课。">调查代价</button>
    <button class="tool-btn" type="button" data-preset="term" data-target="s02" data-note="术语：对照 termstrip 说总体、个体。">总体个体</button>
  </div>
  <p id="presetNote">划记登记：5 人一个正字；调查代价：人数越多耗时越长；总体个体：总体是指标，个体是每一个。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「我们班才 40 人，当然全查。」→ 把滑杆拉到全校，让他看耗时条。</li>
    <li>「总体就是全校学生。」→ 追问「我们要的是学生的什么」，把指标补上。</li>
    <li>「抽 1000 人也是全面调查吧？」→ 回到定义：有没有一个不落。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：全面调查＝全体对象；总体（指标）／个体（每一个）；划记法→频数表。题单 6 题：判调查方式、指总体个体、补频数表、算百分比、选调查方式、说理由。</p>

  <h3>课后 1 题</h3>
  <p>要了解你所在年级 600 名学生的早餐情况，怎样调查合适？答：若只需大致情况，可抽取部分班级做抽样调查；若年级要求精确到每个人，才做全面调查。</p>

  <h3>长春落点</h3>
  <p>2023 年第 19 题（7 分）、2024 年第 19 题（7 分）都以「随机抽取一部分」开头，第一问就是判断抽样调查、找样本容量。本节是这两题的概念底座。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$;
  var NAMES = ["文学", "科技", "体育", "艺术", "劳技"];
  var ORDER = __ORDER__;
  var STROKE = ["一", "丨", "丿", "丶", "一"];
  var counts = [0, 0, 0, 0, 0];

  /* ---------- 01 划记法逐人登记 ---------- */
  var next = $("regNext");
  if (next) {
    var idx = 0, lastIdx = -1;
    var bar = $("regBar");
    var out = $("regReadout");

    function mark(n) {
      if (n === 0) return "　";
      var full = Math.floor(n / 5), rest = n % 5, s = "";
      for (var i = 0; i < full; i++) s += "正 ";
      if (rest > 0) {
        for (var j = 0; j < rest; j++) s += STROKE[j];
      }
      return s;
    }
    function draw() {
      for (var i = 0; i < 5; i++) {
        $("regMark" + i).textContent = mark(counts[i]);
        $("regNum" + i).textContent = counts[i];
        $("regRow" + i).classList.toggle("is-hit", i === lastIdx && idx > 0);
      }
      if (bar) bar.style.width = (idx / 40 * 100) + "%";
      if (idx === 0) {
        out.textContent = "已登记 0 / 40";
      } else if (idx < 40) {
        out.textContent = "已登记 " + idx + " / 40 · 刚登记的是「" + ORDER[idx - 1] + "」";
      } else {
        out.textContent = "40 人全部登记完，一个不落——这就是全面调查。总体是全班同学的喜好，个体是每一位同学。";
      }
    }
    next.addEventListener("click", function () {
      if (idx >= 40) return;
      var name = ORDER[idx];
      lastIdx = NAMES.indexOf(name);
      counts[lastIdx] += 1;
      idx += 1;
      draw();
    });
    $("regReset").addEventListener("click", function () {
      idx = 0;
      lastIdx = -1;
      counts = [0, 0, 0, 0, 0];
      draw();
    });
    draw();
  }

  /* ---------- 02 调查范围放大 ---------- */
  var range = $("costRange");
  if (range) {
    var val = $("costVal"), ask = $("costAsk"), time = $("costTime"),
        lesson = $("costLesson"), way = $("costWay"), out2 = $("costReadout"), bar2 = $("costBar");

    function drawCost() {
      var n = parseInt(range.value, 10);
      val.textContent = n + " 人";
      ask.textContent = n + " 次";
      var minutes = n * 10 / 60;
      var txt = minutes < 60 ? "约 " + Math.round(minutes) + " 分钟" : "约 " + (Math.round(minutes / 6) / 10) + " 小时";
      time.textContent = txt;
      lesson.textContent = minutes <= 40 ? "查得完" : (minutes <= 80 ? "勉强查完" : "查不完");
      way.textContent = n <= 200 ? "全面调查" : "全面调查做不动";
      bar2.style.width = (n / 4000 * 100) + "%";
      if (n <= 200) {
        out2.textContent = "全班 40 人一节课能查完；" + n + " 人也可以硬查，只是要花 " + txt + "。";
      } else if (n <= 1200) {
        out2.textContent = n + " 人要问 " + n + " 次，约 " + txt + "，已经占掉大半天。";
      } else {
        out2.textContent = "全校 " + n + " 人，要问 " + n + " 次，约 " + txt + "——一节课只有 40 分钟，全面调查做不动了，这才需要抽样。";
      }
    }
    range.addEventListener("input", drawCost);
    drawCost();
  }
})();
"""

SCRIPT = SCRIPT.replace("__ORDER__", ORDER)
