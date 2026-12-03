# -*- coding: utf-8 -*-
"""26.4 实际问题与二次函数：利润最大、面积最大、自变量范围限制。"""

from _base import quiz_block, mis_block
from _func import FUNC_CSS, FUNC_JS
from _eq25 import EQ_CSS, EQ_JS
from _parab import PARAB_CSS, PARAB_JS

TITLE = "实际问题与二次函数"
SUBTITLE = "先设变量、列函数，再用顶点或配方求最值；最后一定要检查自变量的取值范围。"
GOAL = "先解决利润最大问题，再解决篱笆围矩形的面积最大问题，最后看自变量范围限制时最值为什么不在顶点。对应课本 p51–55。"

EXTRA_CSS = FUNC_CSS + EQ_CSS + PARAB_CSS

_QUIZ = [
    {
        "stem": "用长 20 m 的篱笆靠墙围一个矩形，设垂直于墙的边长为 x m，则面积 S 与 x 的关系是（　）",
        "opts": [("S＝x(20−2x)", True), ("S＝x(20−x)", False), ("S＝2x(20−2x)", False), ("S＝x(10−x)", False)],
        "fb": "两条垂直于墙的边共 2x m，平行于墙的边是 (20−2x) m，所以 S＝x(20−2x)。",
    },
    {
        "stem": "S＝−2(x−5)²＋50，当 x 取全体实数时，S 的最大值是（　）",
        "opts": [("50", True), ("5", False), ("25", False), ("100", False)],
        "fb": "a＝−2＜0，开口向下，顶点 (5,50) 是最高点，所以最大值是 50。",
    },
    {
        "stem": "上题中若限制 6≤x＜10，则 S 的最大值是（　）",
        "opts": [("48", True), ("50", False), ("32", False), ("0", False)],
        "fb": "顶点 x＝5 不在 6≤x＜10 内；在此范围内 S 随 x 增大而减小，所以 x＝6 时最大，S＝6×8＝48。",
    },
    {
        "stem": "某商品利润 w＝−10(x−55)²＋2250，且 40≤x≤70，最大利润是（　）",
        "opts": [("2250 元", True), ("55 元", False), ("70 元", False), ("0 元", False)],
        "fb": "顶点 x＝55 在 40≤x≤70 内，所以 x＝55 时利润最大，为 2250 元。",
    },
    {
        "stem": "用二次函数求实际问题的最值，最后一步必须（　）",
        "opts": [("检查自变量取值范围", True), ("只写顶点坐标", False), ("把 a 改成 1", False), ("忽略单位", False)],
        "fb": "实际问题中自变量常有范围限制，顶点不一定在范围内；最后必须检查范围并写清答句和单位。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>利润最大：设、列、配方、检验</h2></div>
    <p class="sec-sub">某商品进价 40 元，售价 x 元，每天销量 (700−10x) 件，40≤x≤70。点「下一步」求最大利润。</p>
    <div class="card">
      <div class="parab-stage"><svg id="profitStage" viewBox="0 0 680 440" role="img" aria-label="每天利润与售价的二次函数"></svg></div>
      <div class="qsteps" id="profitSteps">
        <span><em>设</em>设售价为 x 元，每天利润为 w 元，40≤x≤70。</span>
        <span><em>找关系</em>每件利润 (x−40) 元，销量 (700−10x) 件。</span>
        <span><em>列式</em><b>w＝(x−40)(700−10x)</b>。</span>
        <span><em>展开</em>w＝−10x²＋1100x−28000。</span>
        <span><em>配方</em>w＝−10(x−55)²＋2250。</span>
        <span><em>检验</em>55 在 40≤x≤70 内，所以 x＝55 时 w 最大＝<b>2250 元</b>。</span>
      </div>
      <div class="readout" id="profitReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="profitNext">下一步</button>
        <button class="btn" type="button" id="profitReset">重来</button>
        <span class="step-count" id="profitCount">第 0 / 6 步</span>
      </div>
      <p class="domain-note"><b>顺序：</b>先设变量，再列函数，配方后一定回到实际范围检验。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>面积最大：20 m 篱笆靠墙围矩形</h2></div>
    <p class="sec-sub">设垂直于墙的边长为 x m，点「下一步」，求矩形菜地的最大面积。</p>
    <div class="card">
      <div class="parab-stage"><svg id="areaStage" viewBox="0 0 680 440" role="img" aria-label="矩形面积与边长的二次函数"></svg></div>
      <div class="qsteps" id="areaSteps">
        <span><em>设</em>设垂直于墙的边长为 x m，则平行于墙的边长为 (20−2x) m。</span>
        <span><em>列式</em><b>S＝x(20−2x)</b>。</span>
        <span><em>展开</em>S＝−2x²＋20x。</span>
        <span><em>配方</em>S＝−2(x−5)²＋50。</span>
        <span><em>检验</em>0＜x＜10，顶点 x＝5 在范围内，所以最大面积 <b>50 m²</b>，此时另一边长 10 m。</span>
      </div>
      <div class="readout" id="areaReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="areaNext">下一步</button>
        <button class="btn" type="button" id="areaReset">重来</button>
        <span class="step-count" id="areaCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>边的关系：</b>两条垂直边共 2x，平行边是 20−2x，必须大于 0。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>范围限制：最值不一定在顶点</h2></div>
    <p class="sec-sub">仍用 20 m 篱笆，但墙只有 8 m 长，平行于墙的边不能超过 8 m。</p>
    <div class="card">
      <div class="parab-stage"><svg id="limitStage" viewBox="0 0 680 440" role="img" aria-label="范围限制下的面积最值"></svg></div>
      <div class="qsteps" id="limitSteps">
        <span><em>列式</em>S＝x(20−2x)＝−2(x−5)²＋50。</span>
        <span><em>加限制</em>平行边 20−2x≤8，解得 x≥6。</span>
        <span><em>看顶点</em>顶点 x＝5，但 5 不在 x≥6 的范围内。</span>
        <span><em>看单调</em>在 6≤x＜10 内，S 随 x 增大而减小。</span>
        <span><em>取最值</em>所以 x＝6 时 S 最大＝6×8＝<b>48 m²</b>。</span>
      </div>
      <div class="readout" id="limitReadout"></div>
      <div class="step-tools">
        <button class="btn btn--primary" type="button" id="limitNext">下一步</button>
        <button class="btn" type="button" id="limitReset">重来</button>
        <span class="step-count" id="limitCount">第 0 / 5 步</span>
      </div>
      <p class="domain-note"><b>关键：</b>顶点不在范围内时，要看区间端点的函数值，不能直接写顶点纵坐标。</p>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s05">
    <div class="sec-head"><span class="sec-no">05</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      实际问题求最值的步骤：<b>设变量 → 找等量关系 → 列二次函数 → 配方或求顶点 → 检查自变量范围 → 写答句和单位</b>。顶点在范围内时顶点就是最值点；顶点不在范围内时，要比较区间端点。
      <p class="transfer"><b>最容易丢分：</b>不看自变量范围；把平行边和垂直边设反；漏写单位或答句；利润题不检验售价、销量是否在允许范围内。</p>
      <div class="exam">
        <b>长春落点：</b>长春近五年常在解答题中考利润最大、面积最大或拱桥问题，要求写出函数关系式并求最值；评分很看重“设、列、解、验、答”的完整过程，尤其是取值范围与答句。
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
  <h2>教师模式 · 26.4 实际问题与二次函数</h2>
  <p>2024 人教版九上第二十六章 26.4（p51–55）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>会把实际问题转化为二次函数；会用配方法或顶点求最值；会检查自变量取值范围，并写出完整的答句与单位。</p>

  <h3>3 分钟开场</h3>
  <p>先问“20 m 篱笆靠墙围矩形，怎样围面积最大”，让学生先猜正方形，再设变量列式验证。引出“设、列、配方、检验”四步，并强调墙长限制会改变答案。</p>

  <h3>板书提纲</h3>
  <ol>
    <li>设变量：写清 x 表示什么，单位是什么。</li>
    <li>列函数：每件利润×销量，或长×宽。</li>
    <li>配方：化成顶点式，找顶点。</li>
    <li>检验：顶点是否在自变量范围内。</li>
    <li>答句：写清最值与单位。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>学生常把顶点纵坐标直接当成实际最值，忽略范围限制；也常把“平行于墙的边”和“垂直于墙的边”设反。屏幕上先用无限制情形得到 50 m²，再加墙长限制得到 48 m²，让“范围改变答案”可见。</p>

  <h3>易错点</h3>
  <ol>
    <li>不看自变量取值范围，直接写顶点最值。</li>
    <li>设错边，导致函数关系式错误。</li>
    <li>漏写单位或答句。</li>
    <li>利润题不检验售价、销量是否在允许范围内。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>长春卷常在解答题中考利润最大、面积最大或拱桥问题，要求写出函数关系式并求最值；评分很看重“设、列、解、验、答”的完整过程，尤其是取值范围与答句。建议学生每题最后用一句话检查“这个 x 能不能取到”。</p>

  <h3>课后 1 题</h3>
  <p>用 16 m 篱笆靠墙围矩形，设垂直边 x，求面积最大值。答：S＝x(16−2x)＝−2(x−4)²＋32，0＜x＜8，最大值 32 m²。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = FUNC_JS + EQ_JS + PARAB_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("profitStage");
  if (!svg) return;
  var fr = P.frame(svg, {
    left: 90, right: 620, top: 60, bottom: 360,
    xmin: 35, xmax: 75, ymin: 0, ymax: 2500, stepX: 5, stepY: 500, grid: true
  });
  var drawO = { xmin: 35, xmax: 75, ymin: 0, ymax: 2500, px: fr.px, py: fr.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return -10 * x * x + 1100 * x - 28000; }, drawO) }, fr.g);
  var vdot = C6.svg("circle", { cx: fr.px(55), cy: fr.py(2250), r: 5, class: "pdot fade" }, fr.g);
  var vlab = P.label(fr.g, [fr.px(55) + 12, fr.py(2250) + 20], "顶点 (55,2250)", "plabel fade", "start");
  var e1 = C6.svg("circle", { cx: fr.px(40), cy: fr.py(0), r: 4.5, class: "pdot--soft fade" }, fr.g);
  var e2 = C6.svg("circle", { cx: fr.px(70), cy: fr.py(0), r: 4.5, class: "pdot--soft fade" }, fr.g);
  var steps = document.querySelectorAll("#profitSteps > span");
  var stage = 0, MAX = 6;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function profitDraw() {
    Q.reveal(steps, stage);
    vis(curve, true);
    vis(vdot, stage >= 4);
    vis(vlab, stage >= 4);
    vis(e1, stage >= 5);
    vis(e2, stage >= 5);
    if (stage === 0) {
      $("profitReadout").innerHTML = "<b>先设售价 x 元，利润 w 元。</b><small>点「下一步」，找出每件利润与销量的关系。</small>";
    } else if (stage < MAX) {
      $("profitReadout").innerHTML = "<b>解题走到第 " + stage + " 步。</b><small>继续点「下一步」，把函数列出来并配方。</small>";
    } else {
      $("profitReadout").innerHTML = "<b>w＝−10(x−55)²＋2250，40≤x≤70。</b><small>顶点 x＝55 在范围内，所以售价 55 元时利润最大，最大利润 2250 元。</small>";
    }
    $("profitCount").textContent = "第 " + stage + " / 6 步";
    $("profitNext").disabled = stage >= MAX;
  }
  $("profitNext").addEventListener("click", function () { if (stage < MAX) stage += 1; profitDraw(); });
  $("profitReset").addEventListener("click", function () { stage = 0; profitDraw(); });
  profitDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("areaStage");
  if (!svg) return;
  var fr = P.frame(svg, {
    left: 100, right: 620, top: 60, bottom: 360,
    xmin: 0, xmax: 11, ymin: 0, ymax: 55, stepX: 1, stepY: 5, grid: true
  });
  var drawO = { xmin: 0, xmax: 10, ymin: 0, ymax: 55, px: fr.px, py: fr.py };
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return x * (20 - 2 * x); }, drawO) }, fr.g);
  var vdot = C6.svg("circle", { cx: fr.px(5), cy: fr.py(50), r: 5, class: "pdot fade" }, fr.g);
  var vlab = P.label(fr.g, [fr.px(5) + 12, fr.py(50) + 20], "顶点 (5,50)", "plabel fade", "start");
  var steps = document.querySelectorAll("#areaSteps > span");
  var stage = 0, MAX = 5;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function areaDraw() {
    Q.reveal(steps, stage);
    vis(curve, true);
    vis(vdot, stage >= 4);
    vis(vlab, stage >= 4);
    if (stage === 0) {
      $("areaReadout").innerHTML = "<b>先设垂直于墙的边长为 x m。</b><small>点「下一步」，写出平行于墙的边长。</small>";
    } else if (stage < MAX) {
      $("areaReadout").innerHTML = "<b>解题走到第 " + stage + " 步。</b><small>继续点「下一步」，配方并检验范围。</small>";
    } else {
      $("areaReadout").innerHTML = "<b>S＝−2(x−5)²＋50，0＜x＜10。</b><small>顶点 x＝5 在范围内，最大面积 50 m²，此时平行边 10 m。</small>";
    }
    $("areaCount").textContent = "第 " + stage + " / 5 步";
    $("areaNext").disabled = stage >= MAX;
  }
  $("areaNext").addEventListener("click", function () { if (stage < MAX) stage += 1; areaDraw(); });
  $("areaReset").addEventListener("click", function () { stage = 0; areaDraw(); });
  areaDraw();
})();

(function () {
  "use strict";
  var $ = C6.$;
  var svg = $("limitStage");
  if (!svg) return;
  var fr = P.frame(svg, {
    left: 100, right: 620, top: 60, bottom: 360,
    xmin: 0, xmax: 11, ymin: 0, ymax: 55, stepX: 1, stepY: 5, grid: true
  });
  var drawO = { xmin: 0, xmax: 10, ymin: 0, ymax: 55, px: fr.px, py: fr.py };
  var zone = C6.svg("rect", {
    x: fr.px(0), y: fr.py(55), width: fr.px(6) - fr.px(0), height: fr.py(0) - fr.py(55),
    class: "pzone", style: "opacity:.8"
  }, fr.g);
  var curve = C6.svg("path", { class: "pcurve fade", d: P.d(function (x) { return x * (20 - 2 * x); }, drawO) }, fr.g);
  var vdot = C6.svg("circle", { cx: fr.px(5), cy: fr.py(50), r: 5, class: "pdot--open fade" }, fr.g);
  var bdot = C6.svg("circle", { cx: fr.px(6), cy: fr.py(48), r: 5, class: "pdot fade" }, fr.g);
  var blab = P.label(fr.g, [fr.px(6) + 12, fr.py(48) + 20], "(6,48)", "plabel fade", "start");
  var steps = document.querySelectorAll("#limitSteps > span");
  var stage = 0, MAX = 5;

  function vis(el, on) { el.style.opacity = on ? "1" : "0"; }
  function limitDraw() {
    Q.reveal(steps, stage);
    vis(curve, stage >= 0);
    vis(vdot, stage >= 2);
    vis(bdot, stage >= 4);
    vis(blab, stage >= 4);
    zone.style.opacity = stage >= 1 ? ".8" : "0";
    if (stage === 0) {
      $("limitReadout").innerHTML = "<b>先写出 S＝x(20−2x)＝−2(x−5)²＋50。</b><small>点「下一步」，加上墙长的限制。</small>";
    } else if (stage < MAX) {
      $("limitReadout").innerHTML = "<b>限制走到第 " + stage + " 步。</b><small>继续点「下一步」，判断顶点是否在范围内。</small>";
    } else {
      $("limitReadout").innerHTML = "<b>顶点 x＝5 不在 x≥6 内，最大值在端点 x＝6。</b><small>S＝6×8＝48 m²，所以最大面积是 48 m²。</small>";
    }
    $("limitCount").textContent = "第 " + stage + " / 5 步";
    $("limitNext").disabled = stage >= MAX;
  }
  $("limitNext").addEventListener("click", function () { if (stage < MAX) stage += 1; limitDraw(); });
  $("limitReset").addEventListener("click", function () { stage = 0; limitDraw(); });
  limitDraw();
})();
"""

MIS = mis_block([
    ("不看自变量取值范围", "实际问题中 x 常有范围限制；顶点不在范围内时，<b>不能直接写顶点纵坐标</b>，要比较区间端点。"),
    ("把边设反", "靠墙围矩形时，篱笆只围三条边；两条垂直边共 2x，平行边是 20−2x，设错就会列错函数。"),
    ("漏写单位与答句", "求出最值后要写清<b>单位</b>和答句，如“最大面积是 50 m²”，不能只写一个数。"),
    ("利润题不检验范围", "售价、销量都有实际范围；算出顶点后要检查它是否在允许范围内，再下结论。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
