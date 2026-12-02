# -*- coding: utf-8 -*-
"""19.2.1 二次根式的乘法与化简（√32 必须拆干净）"""

from geo import GEO_CSS, GEO_JS, ALG_CSS, ALG_JS
from _base import quiz_block, mis_block
from _frac import FRAC_CSS, FRAC_JS
from _rad import RAD_CSS, RAD_JS

TITLE = "二次根式的乘法与化简"
SUBTITLE = "√a·√b＝√(ab)；化简时先找平方因数，开方后放到根号外，再检查根号里能不能继续开。"

GOAL = "亲手把 √32 拆一次：选 4 会得到 2√8，根号里还剩 8；不拆干净就点「完成」，机器不让你收工。对应课本 p7–10。"

EXTRA_CSS = GEO_CSS + ALG_CSS + FRAC_CSS + RAD_CSS + r"""
  .tinynote { margin-top: 8px; font-size: 12.5px; color: var(--ink3); }
  .tinynote b { color: var(--brand); }
"""

_QUIZ = [
    {
        "stem": "√32 化成最简二次根式是（　）",
        "opts": [("4√2", True), ("2√8", False), ("4√8", False), ("8√2", False)],
        "fb": "√32＝√(16×2)＝4√2；2√8 还没拆干净，4√8 把平方因数 4 直接搬出去，值也变了。",
    },
    {
        "stem": "√72 化成最简二次根式是（　）",
        "opts": [("6√2", True), ("3√8", False), ("2√18", False), ("8√3", False)],
        "fb": "72＝36×2，√36＝6，所以 √72＝6√2。",
    },
    {
        "stem": "计算 √8·√2 的结果是（　）",
        "opts": [("4", True), ("√10", False), ("2√2", False), ("16", False)],
        "fb": "√8·√2＝√(8×2)＝√16＝4。",
    },
    {
        "stem": "计算 √12÷√3 的结果是（　）",
        "opts": [("2", True), ("4", False), ("√4 的一半", False), ("√15", False)],
        "fb": "√12÷√3＝√(12÷3)＝√4＝2。",
    },
    {
        "stem": "下列二次根式中，已经是最简二次根式的是（　）",
        "opts": [("√2", True), ("√8", False), ("√12", False), ("√18", False)],
        "fb": "√2 的被开方数不含能开得尽方的因数；√8、√12、√18 都还能化简。",
    },
]

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>把 √32 拆干净</h2></div>
    <p class="sec-sub">从 4、9、16 里选一个平方因数。机器只会把它的算术平方根放到根号外，不会把因数本身搬出去。</p>
    <div class="card">
      <div class="raddisplay" id="splitDisplay"></div>
      <div class="factorpad" id="splitCards">
        <button type="button" class="factorcard" data-sq="4">平方因数 4</button>
        <button type="button" class="factorcard" data-sq="9">平方因数 9</button>
        <button type="button" class="factorcard" data-sq="16">平方因数 16</button>
      </div>
      <div class="chiprow">
        <button class="btn btn--primary" type="button" id="splitFinish">完成化简</button>
        <button class="btn" type="button" id="splitReset">重置</button>
      </div>
      <div class="readout" id="splitReadout"></div>
      <div id="splitBadge" class="stepbadge">先选一个平方因数</div>
      <p class="note"><b>课本 p7：</b>√a·√b＝√(ab)（a≥0，b≥0）；反过来，√(ab)＝√a·√b 可以用来化简。</p>
      <div id="splitChain"></div>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>先化最简，再乘：√8·√18</h2></div>
    <p class="sec-sub">直接乘会得到 √144，也能算；先把两个根式化成最简，再乘，更不容易错。</p>
    <div class="card">
      <div class="exprbox" id="mulExpr"></div>
      <div id="mulChain"></div>
      <div class="readout" id="mulReadout"></div>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    __MIS__
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      化简口诀：<b>找平方因数 → 开方放到根号外 → 检查根号里还能不能开</b>。平方因数 4 开方后是 2，不是 4。
      <p class="transfer"><b>最容易丢分：</b>32＝4×8 写成 4√8；2√8 就停；根号外系数与根号内数字乱约分；√2＋√3 当成 √5。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年长春第 10 题考二次根式的加减，第一步就是把每个根式化成最简；化简不彻底，合并时就会把 2√8 当成最终结果。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    __QUIZ__
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 19.2.1 二次根式的乘法与化简</h2>
  <p>2024 人教版八下第十九章 19.2 第 1 课时（p7–10）。核对日期 2026-12-03。</p>

  <h3>本节目标</h3>
  <p>掌握 √a·√b＝√(ab)；会把根号内的平方因数移到根号外；会判断最简二次根式；知道「化简不彻底」是高频失分点。</p>

  <h3>3 分钟开场</h3>
  <p>先写 √4·√9 与 √36，都等于 6。再写 √32，问：32 可以拆成哪两个数相乘？学生常说 4×8。追问：√4 等于几？放到根号外的是 4 还是 2？</p>

  <h3>板书提纲</h3>
  <ol>
    <li>√a·√b＝√(ab)（a≥0，b≥0）。</li>
    <li>√(ab)＝√a·√b，用来把平方因数移到根号外。</li>
    <li>32＝4×8，√32＝2√8；8 里还有 4，继续拆成 4√2。</li>
    <li>最简二次根式：被开方数不含分母，也不含能开得尽方的因数。</li>
  </ol>

  <h3>最容易错的地方</h3>
  <p>用户提到的链条：32＝4×8 → 把 4 搬到根号外 → 里面剩 8 就停。这里有两个错：平方因数 4 开方后是 2，不是 4；8 里还有 4，必须再拆。课堂不要直接给答案，先让学生点「完成化简」，让机器拒绝一次。</p>

  <h3>易错点</h3>
  <ol>
    <li>32＝4×8 写成 4√8。</li>
    <li>得到 2√8 就以为完事。</li>
    <li>根号外系数与根号内数字乱约分。</li>
    <li>把 √2＋√3 与 √2·√3 混为一谈。</li>
  </ol>

  <h3>与中考的衔接</h3>
  <p>2024 年长春第 10 题考二次根式加减，先把每个根式化到最简是得分前提；化简不彻底，合并就会错。</p>

  <h3>课后 1 题</h3>
  <p>化简 √98。答：98＝49×2，√98＝7√2。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + ALG_JS + FRAC_JS + RAD_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;
  var out = 1, rem = 32, done = false, hist = [];
  var splitChain = G.chain({
    root: $("splitChain"),
    steps: [
      { expr: "32＝4×8，4 是平方因数", basis: "依据：把被开方数拆成平方因数×剩余因数" },
      { expr: "√4＝2，所以 √32＝2√8（不是 4√8）", basis: "依据：平方因数开方后是它的算术平方根" },
      { expr: "8＝4×2，再开一次：2√8＝2·2√2＝4√2", basis: "依据：必须拆到最简二次根式" }
    ]
  });
  function renderSplit() {
    $("splitDisplay").innerHTML = R.term(out, rem, "radbig") + '<small>' + (out === 1 ? "根号里还是 " + rem : "根号外 " + out + "，根号里 " + rem) + "</small>";
    var badge = $("splitBadge");
    if (rem === 2 && out === 4) {
      $("splitReadout").className = "readout";
      $("splitReadout").innerHTML = "<b>√32＝4√2</b><small>已经拆到最简，根号里只剩 2</small>";
      badge.className = "stepbadge is-ok";
      badge.textContent = "已是最简：4√2";
      done = true;
      splitChain.go(2);
    } else if (R.hasSquare(rem)) {
      $("splitReadout").className = "readout";
      $("splitReadout").innerHTML = "<b>" + R.term(out, rem) + "</b><small>根号里还剩 " + rem + "，你确定它不能再开方吗？</small>";
      badge.className = "stepbadge";
      badge.textContent = "根号里还剩 " + rem + "，检查一下";
      done = false;
      splitChain.go(out === 1 ? 0 : 1);
    } else {
      $("splitReadout").className = "readout";
      $("splitReadout").innerHTML = "<b>" + R.term(out, rem) + "</b><small>根号里没有平方因数了</small>";
      badge.className = "stepbadge is-ok";
      badge.textContent = "已是最简";
      done = true;
    }
  }
  $("splitCards").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : ev.target;
    if (!b || b.tagName !== "BUTTON") return;
    var sq = parseInt(b.getAttribute("data-sq"), 10);
    if (rem % sq !== 0) {
      b.className = "factorcard is-bad";
      $("splitReadout").className = "readout is-bad";
      $("splitReadout").innerHTML = "<b>" + sq + " 不是 " + rem + " 的因数</b><small>换一个能整除 " + rem + " 的平方因数</small>";
      return;
    }
    out = out * Math.sqrt(sq);
    rem = rem / sq;
    hist.push(sq);
    b.className = "factorcard is-used";
    renderSplit();
  });
  $("splitFinish").addEventListener("click", function () {
    if (R.hasSquare(rem)) {
      $("splitReadout").className = "readout is-bad";
      $("splitReadout").innerHTML = "<b>还不能收工</b><small>根号里还能开方，再试一次</small>";
      $("splitBadge").className = "stepbadge is-bad";
      $("splitBadge").textContent = "还没拆干净";
    } else {
      renderSplit();
    }
  });
  $("splitReset").addEventListener("click", function () {
    out = 1; rem = 32; done = false; hist = [];
    var bs = $("splitCards").querySelectorAll("button");
    for (var i = 0; i < bs.length; i++) bs[i].className = "factorcard";
    renderSplit();
  });
  renderSplit();

  /* ---------- 屏 2：√8·√18 ---------- */
  var mulChain = G.chain({
    root: $("mulChain"),
    steps: [
      { expr: "√8·√18", basis: "依据：二次根式乘法" },
      { expr: "√8＝2√2，√18＝3√2", basis: "依据：先化最简" },
      { expr: "2√2·3√2＝(2·3)(√2·√2)＝6·2", basis: "依据：系数乘系数，根式乘根式" },
      { expr: "＝12", basis: "依据：√2·√2＝2" }
    ],
    onStep: function (i) {
      var box = $("mulReadout");
      if (i >= 3) {
        box.className = "readout";
        box.innerHTML = "<b>√8·√18＝12</b><small>先化最简，再乘，系数与根式分别处理</small>";
      } else {
        box.className = "readout";
        box.innerHTML = "<b>先化最简，再乘</b><small>点「下一步」看每一步</small>";
      }
    }
  });
  $("mulExpr").innerHTML = '<div class="fracrow">' + R.rad(8, "radmid") + '<span class="op">·</span>' + R.rad(18, "radmid") + "</div>";
  mulChain.go(0);
})();
"""

MIS = mis_block([
    ("32＝4×8 写成 4√8", "√4＝<b>2</b>，所以 √32＝2√8，不是 4√8；平方因数开方后要取算术平方根。"),
    ("2√8 就停", "8 里还有 4，2√8＝2·2√2＝<b>4√2</b>；必须拆到根号里没有平方因数。"),
    ("根号外与根号内乱约分", "√2/2 不能约成 1；根号外的系数与根号内的被开方数是两回事。"),
    ("√2＋√3 当成 √5", "只有<b>乘除</b>可以拆进同一个根号；加减不能把被开方数相加。"),
])

SECTIONS = SECTIONS.replace("__MIS__", MIS).replace("__QUIZ__", quiz_block(_QUIZ))
