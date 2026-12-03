# -*- coding: utf-8 -*-
"""23.1.1 一次函数的概念：由实际情境抽象 y＝kx＋b，辨认 k、b。"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS

TITLE = "一次函数的概念"
SUBTITLE = "形如 y＝kx＋b（k、b 是常数，k≠0）的函数叫一次函数；b＝0 时，y＝kx 是正比例函数。"

GOAL = "先从三个实际情境抽象出 y＝kx＋b，再辨认哪些式子是一次函数、哪些是正比例函数，最后用整数滑杆看清 k、b 与函数值的变化。对应课本 p121–123。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FUNC_CSS

_QUIZ = [
    {
        "stem": "下列函数中，是一次函数的是（　）",
        "opts": [("y＝−2x＋3", True), ("y＝x²＋1", False), ("y＝2/x", False), ("y＝5", False)],
        "fb": "一次函数必须能写成 y＝kx＋b，且 k≠0；y＝5 中 k＝0，y＝x²＋1 次数为 2，y＝2/x 中 x 在分母。",
    },
    {
        "stem": "正比例函数 y＝−3x 中，k＝（　）",
        "opts": [("−3", True), ("3", False), ("0", False), ("−3x", False)],
        "fb": "正比例函数写成 y＝kx，对照得 k＝−3，b＝0。",
    },
    {
        "stem": "一次函数 y＝2x−5 中，b＝（　）",
        "opts": [("−5", True), ("5", False), ("2", False), ("−2", False)],
        "fb": "对照 y＝kx＋b，k＝2，b＝−5；注意常数项的符号。",
    },
    {
        "stem": "若 y＝(m−2)x＋1 是一次函数，则 m 满足（　）",
        "opts": [("m≠2", True), ("m＝2", False), ("m＞2", False), ("m≠0", False)],
        "fb": "一次函数要求一次项系数不为 0，所以 m−2≠0，即 m≠2。",
    },
    {
        "stem": "已知一次函数 y＝kx＋2 的图象经过点 (1,5)，则 k＝（　）",
        "opts": [("3", True), ("2", False), ("5", False), ("−3", False)],
        "fb": "把 (1,5) 代入：5＝k×1＋2，所以 k＝3。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>从三个情境抽象出同一个形式</h2></div>
    <p class="sec-sub">点一张情境卡，看看它们的函数关系式有什么共同点。</p>
    <div class="card">
      <div class="scenario-grid" id="scGrid">
        <button class="scenario is-on" type="button" data-sc="car">
          <small>汽车以 60 km/h 匀速行驶</small><b>s＝60t</b>
        </button>
        <button class="scenario" type="button" data-sc="spring">
          <small>弹簧原长 10 cm，每挂 1 kg 伸长 2 cm</small><b>l＝10＋2m</b>
        </button>
        <button class="scenario" type="button" data-sc="water">
          <small>水池原有水 10 m³，每小时注水 2 m³</small><b>V＝10＋2t</b>
        </button>
      </div>
      <div class="expr-card" id="scExpr">y＝kx＋b<small>k、b 是常数，k≠0</small></div>
      <div class="readout" id="scReadout"></div>
      <p class="domain-note"><b>共同点：</b>自变量的次数都是 1，都可以写成「常数×自变量＋常数」的形式。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>辨认：一次函数与正比例函数</h2></div>
    <p class="sec-sub">先看能不能写成 y＝kx＋b，再看 k 是否为 0、b 是否为 0。</p>
    <div class="card">
      <table class="y-table">
        <tr><th>函数</th><th>k</th><th>b</th><th>判断</th></tr>
        <tr><td>y＝2x＋1</td><td>2</td><td>1</td><td>一次函数</td></tr>
        <tr><td>y＝−3x</td><td>−3</td><td>0</td><td>正比例函数，也是一次函数</td></tr>
        <tr><td>y＝3x−2</td><td>3</td><td>−2</td><td>一次函数</td></tr>
        <tr><td>y＝5</td><td>0</td><td>5</td><td>不是一次函数（k＝0）</td></tr>
        <tr><td>y＝x²＋1</td><td>—</td><td>—</td><td>不是一次函数（次数为 2）</td></tr>
        <tr><td>y＝2/x</td><td>—</td><td>—</td><td>不是一次函数（x 在分母）</td></tr>
      </table>
      <div class="readout" id="typeReadout"><b>判断顺序：</b>先化成 y＝kx＋b 的形式，再检查 k≠0；b＝0 时是正比例函数。</div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>k、b、x 三个滑杆：表达式与函数值</h2></div>
    <p class="sec-sub">拖滑杆改变 k、b、x，观察表达式、类型和函数值怎样一起变。</p>
    <div class="card">
      <div class="expr-card" id="paramExpr">y＝2x＋1</div>
      <div class="slider-row">
        <label for="kRange">k 的值</label>
        <input type="range" id="kRange" min="-4" max="4" step="1" value="2">
        <span class="slider-val" id="kVal">2</span>
      </div>
      <div class="slider-row">
        <label for="bRange">b 的值</label>
        <input type="range" id="bRange" min="-5" max="5" step="1" value="1">
        <span class="slider-val" id="bVal">1</span>
      </div>
      <div class="slider-row">
        <label for="xRange">x 的值</label>
        <input type="range" id="xRange" min="0" max="4" step="1" value="2">
        <span class="slider-val" id="xVal">2</span>
      </div>
      <div class="readout" id="paramReadout"></div>
      <div class="readout" id="paramValue"></div>
      <p class="domain-note"><b>注意：</b>k＝0 时不是一次函数；b＝0 时是正比例函数。函数值要把 x 的值代入解析式再算。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      一次函数的判定只看两点：<b>能化成 y＝kx＋b</b>，且 <b>k≠0</b>。b＝0 时是正比例函数，它也是一次函数；b≠0 时只是一次函数。
      <p class="transfer"><b>最容易丢分：</b>忘记 k≠0；把 y＝5 当成一次函数；把正比例函数排除在一次函数外；代入点时把横纵坐标弄反。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在选择题、填空题中考查一次函数与正比例函数的辨认、k 与 b 的取值；解答题则先根据实际情境写 y＝kx＋b，再求参数。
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
  <h2>教师模式 · 23.1.1 一次函数的概念</h2>
  <p>2024 人教版八下第二十三章 23.1（p121–123）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>理解一次函数 y＝kx＋b（k≠0）的定义；知道正比例函数是一次函数中 b＝0 的特殊情形；会判断一个式子是否为一次函数，并能指出 k、b。</p>

  <h3>3 分钟开场</h3>
  <p>先给三个情境，让学生各自写关系式，再把 s＝60t、l＝10＋2m、V＝10＋2t 并排，问「它们长得像不像」。引导学生说出「常数乘自变量再加常数」，自然给出 y＝kx＋b。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>一次函数：y＝kx＋b（k、b 是常数，k≠0）。</li>
    <li>正比例函数：y＝kx（k≠0），是 b＝0 的一次函数。</li>
    <li>判断：先化形式，再查 k≠0；x 的次数必须是 1，且不能在分母。</li>
    <li>函数值：把 x 的值代入解析式。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把 y＝5 当成一次函数。屏幕上把 k＝0 的情形单独说清：一次函数要求 k≠0，所以 y＝5 是常数函数。另一个高频错误是把正比例函数排除在一次函数之外，要强调「b＝0 的特殊情形」。</p>

  <h3>易错点</h3>
  <ol>
    <li>忽略 k≠0。</li>
    <li>把正比例函数排除在一次函数外。</li>
    <li>把 y＝x²＋1、y＝2/x 当成一次函数。</li>
    <li>代入点时横纵坐标弄反，导致 k、b 符号出错。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在选择题、填空题中直接考辨认与 k、b 的取值；解答题先根据行程、计费、注水等情境写 y＝kx＋b，再用待定系数法求参数。要求学生先写「设 y＝kx＋b（k≠0）」。</p>

  <h3>课后 1 题</h3>
  <p>已知 y＝(m−1)x＋3 是一次函数，求 m 的取值范围；当 m＝3 时，写出解析式。答：m≠1；y＝2x＋3。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FUNC_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var grid = $("scGrid");
  if (!grid) return;

  var info = {
    car: {
      expr: "s＝60t",
      note: "60 是常量，t、s 是变量；b＝0，是正比例函数。",
      read: "<b>s＝60t：形如 y＝kx，k＝60，b＝0。</b><small>这是正比例函数，也是一次函数。</small>"
    },
    spring: {
      expr: "l＝10＋2m",
      note: "10 是原长，2 是每千克伸长量；m 是自变量。",
      read: "<b>l＝10＋2m：形如 y＝kx＋b，k＝2，b＝10。</b><small>这是一次函数，b≠0，不是正比例函数。</small>"
    },
    water: {
      expr: "V＝10＋2t",
      note: "原有 10 m³，每小时增加 2 m³；t 是自变量。",
      read: "<b>V＝10＋2t：形如 y＝kx＋b，k＝2，b＝10。</b><small>这是一次函数；b 表示初始水量。</small>"
    }
  };

  var btns = grid.querySelectorAll("button");
  function scShow(key) {
    btns.forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-sc") === key); });
    $("scExpr").innerHTML = info[key].expr + "<small>" + info[key].note + "</small>";
    $("scReadout").innerHTML = info[key].read;
  }
  btns.forEach(function (b) {
    b.addEventListener("click", function () { scShow(b.getAttribute("data-sc")); });
  });
  scShow("car");
})();

(function () {
  "use strict";
  var $ = C6.$;
  var kEl = $("kRange");
  if (!kEl) return;
  var k = 2, b = 1, x = 2;

  function paramDraw() {
    var y = k * x + b;
    $("kVal").textContent = F.num(k);
    $("bVal").textContent = F.num(b);
    $("xVal").textContent = String(x);
    $("paramExpr").textContent = F.expr(k, b);
    if (k === 0) {
      $("paramReadout").innerHTML = "<b>k＝0：y＝" + F.num(b) + " 是常数函数，不是一次函数。</b><small>一次函数要求一次项系数 k≠0。</small>";
    } else if (b === 0) {
      $("paramReadout").innerHTML = "<b>k＝" + F.num(k) + "，b＝0：" + F.expr(k, 0) + " 是正比例函数。</b><small>正比例函数也是一次函数。</small>";
    } else {
      $("paramReadout").innerHTML = "<b>k＝" + F.num(k) + "，b＝" + F.num(b) + "：这是一次函数。</b><small>b≠0，所以不是正比例函数。</small>";
    }
    var kk = k < 0 ? "(" + F.num(k) + ")" : String(k);
    $("paramValue").innerHTML = "<b>当 x＝" + x + " 时，y＝" + kk + "×" + x + F.signed(b) + "＝" + F.num(y) + "。</b>";
  }

  F.range("kRange", function (v) { k = v; paramDraw(); });
  F.range("bRange", function (v) { b = v; paramDraw(); });
  F.range("xRange", function (v) { x = v; paramDraw(); });
  paramDraw();
})();
"""

MIS = mis_block([
    ("忽略 k≠0", "y＝kx＋b 中必须 <b>k≠0</b>；k＝0 时 y＝b 是常数函数，不是一次函数。"),
    ("把正比例函数排除在外", "b＝0 时 y＝kx 是正比例函数，它<b>也是一次函数</b>。"),
    ("把二次、分式当一次函数", "自变量的次数必须是 1，且不能出现在分母里；y＝x²＋1、y＝2/x 都不是一次函数。"),
    ("求 k、b 时符号出错", "代入点的坐标时，横坐标是 x、纵坐标是 y；注意常数项的符号。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
