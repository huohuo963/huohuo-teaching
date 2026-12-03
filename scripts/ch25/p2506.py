# -*- coding: utf-8 -*-
"""25.3 实际问题与一元二次方程：降价率、面积、传播。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS
from _eq25 import EQ_CSS, EQ_JS

TITLE = "实际问题与一元二次方程"
SUBTITLE = "按「设、列、解、验、答」五步，把增长率、面积、传播问题化成一元二次方程。"
GOAL = "先解连续两次降价的百分率问题，再解矩形面积问题，最后解传播问题；每一步都写清设元、列方程、求解、检验与作答。对应课本 p20–24。"

EXTRA_CSS = FUNC_CSS + FRAC_CSS + RAD_CSS + EQ_CSS


def fx(num, den):
    return ('<span class="frac qfrac"><span class="num">%s</span>'
            '<span class="fracbar"></span><span class="den">%s</span></span>') % (num, den)


_QUIZ = [
    {
        "stem": "某商品原价 100 元，连续两次降价后为 81 元，每次降价率相同，则降价率是（　）",
        "opts": [("10%", True), ("9%", False), ("19%", False), ("20%", False)],
        "fb": "设降价率为 x，则 100(1−x)²＝81，(1−x)²＝81/100，1−x＝9/10，x＝1/10＝10%。",
    },
    {
        "stem": "矩形花园长比宽多 3 米，面积为 40 平方米，设宽为 x 米，所列方程是（　）",
        "opts": [("x(x＋3)＝40", True), ("x(x−3)＝40", False), ("2(x＋x＋3)＝40", False), ("x²＋3＝40", False)],
        "fb": "宽为 x 米，长为 (x＋3) 米，面积＝长×宽，即 x(x＋3)＝40。",
    },
    {
        "stem": "上题中花园的宽是（　）",
        "opts": [("5 米", True), ("8 米", False), ("4 米", False), ("3 米", False)],
        "fb": "x(x＋3)＝40 化为 x²＋3x−40＝0，分解得 (x＋8)(x−5)＝0；舍去 −8，宽为 5 米，长为 8 米。",
    },
    {
        "stem": "一人患流感，每轮一人传染 x 人，两轮后共 121 人患流感，则 x 是（　）",
        "opts": [("10", True), ("11", False), ("12", False), ("9", False)],
        "fb": "两轮后人数为 (1＋x)²，所以 (1＋x)²＝121，1＋x＝11，x＝10（舍去 −12）。",
    },
    {
        "stem": "某量原为 a，连续两次增长，每次增长率为 x，两轮后的量是（　）",
        "opts": [("a(1＋x)²", True), ("a(1＋2x)", False), ("a＋2x", False), ("a(1＋x²)", False)],
        "fb": "第一次后是 a(1＋x)，第二次后是 a(1＋x)(1＋x)＝a(1＋x)²。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>降价率：连续两次降价</h2></div>
    <p class="sec-sub">原价 100 元，连续两次降价后 81 元，每次降价率相同；点「下一步」看方程怎样列、根怎样取舍。</p>
    <div class="card">
      <div class="eq-main" id="priceEq">100(1−x)²＝81<small>设每次降价率为 x</small></div>
      <div class="qsteps" id="priceSteps">
        <span><em>设元</em>设每次降价的百分率为 x，原价是 <b>100 元</b>。</span>
        <span><em>表示</em>第一次降价后是 100(1−x) 元；第二次降价后是 <b>100(1−x)²</b> 元。</span>
        <span><em>列方程</em>两次降价后为 81 元，所以 <b>100(1−x)²＝81</b>。</span>
        <span><em>化简</em>两边除以 100：<b>(1−x)²＝__F_81100__</b>。</span>
        <span><em>开平方</em>1−x＝±__F_910__，所以 x＝__F_110__ 或 x＝__F_1910__。</span>
        <span><em>检验作答</em>降价率应满足 0＜x＜1，舍去 __F_1910__，所以 x＝__F_110__＝<b>10%</b>。</span>
      </div>
      <div class="readout" id="priceReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="priceNext">下一步</button>
        <button class="btn" type="button" id="priceReset">重来</button>
        <span class="step-count" id="priceCount">第 0 / 6 步</span>
      </div>
      <p class="domain-note"><b>依据：</b>连续两次变化，每次都在上一次的结果上乘 (1−x)，所以是平方；解出两个根后要按实际意义取舍。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>面积问题：长比宽多 3 米</h2></div>
    <p class="sec-sub">矩形花园长比宽多 3 米，面积 40 平方米；点「下一步」按“设、列、解、验、答”走完。</p>
    <div class="card">
      <div class="eq-main" id="areaEq">x(x＋3)＝40<small>设宽为 x 米，长为 (x＋3) 米</small></div>
      <div class="qsteps" id="areaSteps">
        <span><em>设元</em>设宽为 x 米，则长为 <b>(x＋3) 米</b>。</span>
        <span><em>列方程</em>面积＝长×宽，所以 <b>x(x＋3)＝40</b>。</span>
        <span><em>化一般形式</em>去括号、移项：<b>x²＋3x−40＝0</b>。</span>
        <span><em>解方程</em>十字相乘：<b>(x＋8)(x−5)＝0</b>，得 x＝−8 或 x＝5。</span>
        <span><em>检验</em>长度不能为负，舍去 −8，所以 <b>x＝5</b>。</span>
        <span><em>作答</em>宽为 5 米，长为 8 米；<b>5×8＝40</b>，符合题意。</span>
      </div>
      <div class="readout" id="areaReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="areaNext">下一步</button>
        <button class="btn" type="button" id="areaReset">重来</button>
        <span class="step-count" id="areaCount">第 0 / 6 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>解出两个根后，要用“长度为正”检验并舍去负根，最后写清长和宽。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>传播问题：两轮后共 121 人</h2></div>
    <p class="sec-sub">一人患流感，每轮一人传染 x 人；点「下一步」看两轮后的人数怎样表示。</p>
    <div class="card">
      <div class="eq-main" id="spreadEq">(1＋x)²＝121<small>最初 1 人，每轮一人传染 x 人</small></div>
      <div class="qsteps" id="spreadSteps">
        <span><em>设元</em>设每轮一人传染 x 人，最初有 <b>1 人</b>患病。</span>
        <span><em>第一轮</em>第一轮后共有 <b>1＋x</b> 人患病。</span>
        <span><em>第二轮</em>第二轮每人又传染 x 人，共有 (1＋x)＋x(1＋x)＝<b>(1＋x)²</b> 人。</span>
        <span><em>列方程</em>两轮后共 121 人，所以 <b>(1＋x)²＝121</b>。</span>
        <span><em>解与检验</em>开平方得 1＋x＝±11，x＝10 或 x＝−12；人数不能为负，舍去 −12，所以 <b>x＝10</b>。</span>
      </div>
      <div class="readout" id="spreadReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="spreadNext">下一步</button>
        <button class="btn" type="button" id="spreadReset">重来</button>
        <span class="step-count" id="spreadCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>辨析：</b>(1＋x)² 是两轮后的<b>总人数</b>，不是新增人数；新增人数是 (1＋x)²−1。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      实际问题统一按 <b>设、列、解、验、答</b> 五步：设未知数并带单位；用同一个量表示两次变化；列方程后化成一般形式；解出两根后按实际意义取舍；最后写清答案和单位。
      <p class="transfer"><b>最容易丢分：</b>增长率漏平方；解出两根不检验、不舍负；设元不带单位；把两轮后的总人数当成新增人数。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年解答题反复出现“连续两次增长（降低）率”模型，常与销售、绿化、人口等情境结合；面积问题常与矩形、小路结合；传播、握手问题常在填空或选择中出现。评分点包括设元、方程、取舍和作答，缺一不可。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">06</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 25.3 实际问题与一元二次方程</h2>
  <p>2024 人教版九上第二十五章 25.3（p20–24）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会分析增长率、面积、传播三类实际问题中的数量关系；能设未知数、列一元二次方程、求解并检验；养成“设、列、解、验、答”的完整书写习惯。</p>

  <h3>3 分钟开场</h3>
  <p>出示“原价 100 元，两次降价后 81 元”，先让学生猜降价率，再问“如果每次降价率是 x，第一次后是多少，第二次后是多少”。引导学生写出 100(1−x)²＝81，体会“平方”来自两次变化。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>设：设未知数，写清单位和取值范围。</li>
    <li>列：用同一个未知数表示两次变化，列方程。</li>
    <li>解：化成一般形式，选择合适解法。</li>
    <li>验：按实际意义舍去不合题意的根。</li>
    <li>答：写清答案和单位。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>增长率问题漏平方，写成 a(1＋2x)；解出两个根后不检验，把负根也当答案；传播问题把“总人数”与“新增人数”混淆。屏幕上把每一步的“依据”写在步骤前，并单列检验与作答。</p>

  <h3>易错点</h3>
  <ol>
    <li>连续两次变化漏平方。</li>
    <li>解出两根不检验、不舍负。</li>
    <li>设元不带单位，答句不完整。</li>
    <li>把两轮后的总人数当成新增人数。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷解答题常考“连续两次增长（降低）率”，要求完整书写并舍去不合题意的根；面积问题常与矩形、小路结合；传播、握手问题多在填空中出现。训练时要求学生先写“设”，再写“列”，最后写“验、答”。</p>

  <h3>课后 1 题</h3>
  <p>某商品原价 200 元，连续两次降价后为 128 元，求每次降价率。答：设降价率为 x，200(1−x)²＝128，(1−x)²＝64/100，1−x＝8/10，x＝1/5＝20%。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + FRAC_JS + RAD_JS + EQ_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#priceSteps > span");
  var stage = 0, MAX = 6;

  function priceDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("priceReadout").innerHTML = "<b>原价 100 元，两次降价后 81 元。</b><small>点「下一步」，先设降价率并表示两次降价后的价格。</small>";
    } else if (stage < MAX) {
      $("priceReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续化简、开平方，最后按实际意义取舍。</small>";
    } else {
      $("priceReadout").innerHTML = "<b>降价率 x＝1/10＝10%。</b><small>另一个根 19/10 大于 1，不符合“降价率小于 1”，舍去。</small>";
    }
    $("priceCount").textContent = "第 " + stage + " / 6 步";
    $("priceNext").disabled = stage >= MAX;
  }
  $("priceNext").addEventListener("click", function () { if (stage < MAX) stage += 1; priceDraw(); });
  $("priceReset").addEventListener("click", function () { stage = 0; priceDraw(); });
  priceDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#areaSteps > span");
  var stage = 0, MAX = 6;

  function areaDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("areaReadout").innerHTML = "<b>矩形面积 40 平方米，长比宽多 3 米。</b><small>点「下一步」，先设宽并写出长。</small>";
    } else if (stage < MAX) {
      $("areaReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续列方程、解方程，最后检验作答。</small>";
    } else {
      $("areaReadout").innerHTML = "<b>宽 5 米，长 8 米。</b><small>负根 −8 不符合长度为正，舍去；5×8＝40 符合题意。</small>";
    }
    $("areaCount").textContent = "第 " + stage + " / 6 步";
    $("areaNext").disabled = stage >= MAX;
  }
  $("areaNext").addEventListener("click", function () { if (stage < MAX) stage += 1; areaDraw(); });
  $("areaReset").addEventListener("click", function () { stage = 0; areaDraw(); });
  areaDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var steps = document.querySelectorAll("#spreadSteps > span");
  var stage = 0, MAX = 5;

  function spreadDraw() {
    Q.reveal(steps, stage);
    if (stage === 0) {
      $("spreadReadout").innerHTML = "<b>最初 1 人患病，每轮一人传染 x 人。</b><small>点「下一步」，先表示第一轮后的人数。</small>";
    } else if (stage < MAX) {
      $("spreadReadout").innerHTML = "<b>已走到第 " + stage + " 步。</b><small>继续表示第二轮人数、列方程，并检验取舍。</small>";
    } else {
      $("spreadReadout").innerHTML = "<b>x＝10。</b><small>负根 −12 不符合人数为正，舍去；两轮后共 (1＋10)²＝121 人。</small>";
    }
    $("spreadCount").textContent = "第 " + stage + " / 5 步";
    $("spreadNext").disabled = stage >= MAX;
  }
  $("spreadNext").addEventListener("click", function () { if (stage < MAX) stage += 1; spreadDraw(); });
  $("spreadReset").addEventListener("click", function () { stage = 0; spreadDraw(); });
  spreadDraw();
})();
"""

MIS = mis_block([
    ("连续两次变化漏平方", "连续两次按同一个百分率变化，第二次是在第一次结果上再乘一次，所以是 <b>a(1±x)²</b>，不是 a(1±2x)。"),
    ("解出两根不检验", "实际问题的未知数常有范围限制，如长度为正、降价率小于 1；必须<b>检验并舍去不合题意的根</b>。"),
    ("设元不带单位", "设未知数时要写清单位，如“设宽为 x 米”；答句也要带单位，否则会被扣分。"),
    ("总人数与新增人数混淆", "传播问题中 (1＋x)² 是两轮后的<b>总人数</b>，新增人数是 (1＋x)²−1。"),
])

SECTIONS = (SECTIONS
            .replace("__F_81100__", fx("81", "100"))
            .replace("__F_910__", fx("9", "10"))
            .replace("__F_110__", fx("1", "10"))
            .replace("__F_1910__", fx("19", "10")))
SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
