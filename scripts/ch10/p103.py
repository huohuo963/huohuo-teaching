# -*- coding: utf-8 -*-
"""10.3 实际问题与二元一次方程组（2 屏：找两个等量关系 / 方案分配）"""

TITLE = "实际问题与二元一次方程组"
SUBTITLE = "先找两个等量关系，再列两个方程；解完要回到情境里检验。"

GOAL = "本节做两件事：在牛饲料问题里点出两句真正的等量关系，看它们各落成一个方程；拖一条分割线，把 170 m² 的土地分成甲、乙两块，看面积比与总产量比怎么一起变。对应课本 p108 探究 1 与 p110 探究 2，也直接对接 2024 年长春第 17 题。"

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>先找两个等量关系，再列方程组</h2></div>
    <p class="sec-sub">下面是牛饲料问题。四张关系卡里只有两张是真的，点出来。</p>
    <div class="card">
      <p class="task-line">养牛场原有 <b>30 头大牛</b>和 <b>15 头小牛</b>，1 天约用饲料 <b>675 kg</b>；一周后又购进 <b>12 头大牛</b>和 <b>5 头小牛</b>，这时 1 天约用饲料 <b>940 kg</b>。李大叔估计每头大牛 1 天需饲料 18~20 kg，每头小牛 7~8 kg。你能通过计算检验他的估计吗？</p>
      <div class="relgrid" id="relCards">
        <button class="relcard" type="button" data-i="0" data-ok="1"><span class="rc-no">A</span><span>30 头大牛 1 天的饲料 + 15 头小牛 1 天的饲料 = 675 kg</span></button>
        <button class="relcard" type="button" data-i="1" data-ok="0"><span class="rc-no">B</span><span>12 头大牛 1 天的饲料 + 5 头小牛 1 天的饲料 = 940 kg<em>12 头与 5 头是「又购进」的数量，不是购进后的总头数。</em></span></button>
        <button class="relcard" type="button" data-i="2" data-ok="1"><span class="rc-no">C</span><span>42 头大牛 1 天的饲料 + 20 头小牛 1 天的饲料 = 940 kg</span></button>
        <button class="relcard" type="button" data-i="3" data-ok="0"><span class="rc-no">D</span><span>每头大牛 1 天比每头小牛多吃 18 kg 饲料<em>题目没有给出这个差，不能自己造关系。</em></span></button>
      </div>
      <div class="solve-grid">
        <div class="solve-slot" id="relSlot1">等量关系 1</div>
        <div class="solve-slot" id="relSlot2">等量关系 2</div>
      </div>
      <div class="steps10" id="cowSteps"></div>
      <div class="readout" id="cowReadout">先点出两句等量关系<small>两个未知数需要两个方程；每个方程都要来自题目里的一句话。</small></div>
      <p class="note"><b>课本 p108 探究 1：</b>30 头大牛和 15 头小牛 1 天约用饲料 675 kg；一周后又购进 12 头大牛和 5 头小牛，这时 1 天约用饲料 940 kg。设每头大牛 1 天用 x kg、每头小牛 1 天用 y kg。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>方案怎么分，用两个比同时卡住</h2></div>
    <p class="sec-sub">拖分割线，把 170 m² 分成甲、乙两块；盯住「总产量比」。</p>
    <div class="card">
      <div class="stage"><svg id="plantStage" viewBox="0 0 680 380" role="img" aria-label="把土地分成甲乙两块的方案"></svg></div>
      <div class="ratio-row">
        <div class="cell"><small>甲的面积</small><b id="plA">60 m²</b></div>
        <div class="cell"><small>乙的面积</small><b id="plB">110 m²</b></div>
        <div class="cell"><small>单位面积产量比</small><b>2 : 3</b></div>
        <div class="cell" id="plRatioCell"><small>总产量比</small><b id="plRatio">4 : 11</b></div>
      </div>
      <div class="readout" id="plantReadout"></div>
      <div class="preset-row"><button class="btn" type="button" id="plantReset">回到起点</button></div>
      <p class="note"><b>课本 p110 探究 2：</b>甲、乙两种作物的单位面积产量比是 2∶3；要使甲、乙的总产量比是 3∶4，两种作物各应种多少面积？总产量 = 单位面积产量 × 面积，所以两个比要同时满足。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>只列一个方程</h3><p>两个未知数需要两个独立的等量关系；只列一个，解不出来。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>把「购进量」当「总量」</h3><p>又购进 12 头大牛后，大牛总数是 30 + 12 = 42，不是 12。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>同一个关系用两次</h3><p>两个方程必须来自两句不同的话；把一个关系变形再用一遍，等于只有一个方程。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>解完不检验、不作答</h3><p>算出 x、y 还要回到「头数、面积、人数」检查是否符合实际，并写出答句。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>设两个未知数，就要找两句等量关系</b>；<b>每个方程对应题目里的一句原话</b>；<b>解完回到情境检验并作答</b>。
      <p class="transfer"><b>最容易丢分：</b>只列一个方程；把购进量当总量；同一个关系用两次；不检验、不写答。</p>
      <div class="exam">
        <b>长春真题回看：</b>2024 年第 17 题（6 分）《九章算术》「共买金」：人出四百，盈三千四百；人出三百，盈一百。设人数 x、金价 y，得 400x − y = 3400，300x − y = 100，解得 x = 33，y = 9800。这就是本节「两句关系、两个方程、回到情境作答」的完整流程。<br>
        <b>教材复习题原型：</b>牛饲料、种植计划、成本与产出；先估算再精确计算。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 用二元一次方程组解决实际问题，设两个未知数后，一般需要找（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 1 个等量关系</button>
          <button type="button" data-ok="1">B. 2 个等量关系</button>
          <button type="button" data-ok="0">C. 3 个等量关系</button>
          <button type="button" data-ok="0">D. 不需要等量关系</button>
        </div>
        <div class="q__fb"><b>解析：</b>两个未知数需要两个独立方程，所以要从题目里找两个不同的等量关系。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 牛饲料问题中，每头大牛、每头小牛 1 天各约用饲料（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 18 kg，8 kg</button>
          <button type="button" data-ok="1">B. 20 kg，5 kg</button>
          <button type="button" data-ok="0">C. 15 kg，10 kg</button>
          <button type="button" data-ok="0">D. 22 kg，4 kg</button>
        </div>
        <div class="q__fb"><b>解析：</b>30x + 15y = 675，42x + 20y = 940，解得 x = 20，y = 5。大牛在李大叔估计的 18~20 内，小牛低于 7~8。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 甲、乙两种作物的单位面积产量比是 2∶3，总产量比是 3∶4，则甲、乙的种植面积比是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 2∶3</button>
          <button type="button" data-ok="0">B. 3∶4</button>
          <button type="button" data-ok="1">C. 9∶8</button>
          <button type="button" data-ok="0">D. 8∶9</button>
        </div>
        <div class="q__fb"><b>解析：</b>面积比 = 总产量比 ÷ 单位面积产量比 = (3÷2)∶(4÷3) = 9∶8。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 列方程组解实际问题，正确的顺序是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 解方程 → 设未知数 → 找关系 → 作答</button>
          <button type="button" data-ok="1">B. 设未知数 → 找等量关系 → 列方程组 → 解 → 检验作答</button>
          <button type="button" data-ok="0">C. 找关系 → 解方程 → 设未知数 → 作答</button>
          <button type="button" data-ok="0">D. 设未知数 → 解方程 → 找关系 → 作答</button>
        </div>
        <div class="q__fb"><b>解析：</b>先设元，再找两个等量关系列方程，解完回到情境检验，最后写答句。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 《九章算术》「共买金」：人出四百，盈三千四百；人出三百，盈一百。设人数 x、金价 y，下列方程组正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. 400x − y = 3400，300x − y = 100</button>
          <button type="button" data-ok="0">B. 400x + y = 3400，300x + y = 100</button>
          <button type="button" data-ok="0">C. y − 400x = 3400，y − 300x = 100</button>
          <button type="button" data-ok="0">D. 400x − y = 100，300x − y = 3400</button>
        </div>
        <div class="q__fb"><b>解析：</b>每人出 400，共 400x，比金价多 3400，所以 400x − y = 3400；同理 300x − y = 100。解得 x = 33，y = 9800。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 10.3 实际问题与二元一次方程组</h2>
  <p>2024 人教版七下第十章 10.3（p108–113），教材 3 课时。核对日期 2026-12-01。</p>

  <h3>本节目标</h3>
  <p>会在题目里找两句不同的等量关系；会把每句话翻成一个方程；解完会回到情境检验（头数、面积不能为负，估计是否合理）。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「养牛场原来 30 头大牛、15 头小牛，一天 675 kg 饲料；又购进 12 头大牛、5 头小牛，一天 940 kg。李大叔说大牛每天 18~20 kg、小牛 7~8 kg。他估得准不准？我们要设两个未知数，找两句话，列两个方程。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「为什么设两个未知数？」期望：大牛、小牛每天的量都不知道，且不同。</li>
    <li>「购进 12 头后，大牛一共几头？」期望：42 头，不是 12 头。</li>
    <li>「两个方程能不能来自同一句话？」期望：不能，必须两句独立的关系。</li>
    <li>「解出 x=20、y=5 就完了吗？」期望：还要对照李大叔的估计，写答句。</li>
    <li>「种植计划里两个比怎么同时用？」期望：一个比定单位面积产量，一个比定总产量，面积是未知数。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="relation" data-target="s01" data-note="标准例：点 A、C 两张关系卡。">找关系</button>
    <button class="tool-btn" type="button" data-preset="wrong" data-target="s01" data-note="易错例：点 B，看「购进量」为什么不能用。">购进量</button>
    <button class="tool-btn" type="button" data-preset="plant" data-target="s02" data-note="方案例：拖到甲 90、乙 80，总产量比 3∶4。">分土地</button>
  </div>
  <p id="presetNote">找关系：两句原话；购进量：42 不是 12；分土地：两个比同时满足。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「12 头大牛就是总头数吧？」→ 让他在屏 1 点 B，看提示：要加原来的 30 头。</li>
    <li>「两个方程随便列两个就行？」→ 不行，必须来自两句不同的关系。</li>
    <li>「90 和 80 怎么不是对半分？」→ 单位面积产量不同，要按 2∶3 补回来。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书四步：设元 → 找两个关系 → 列方程组 → 解并检验作答。题单 6 题：牛饲料、种植计划、成本产出、古题、方案选择、检验。</p>

  <h3>课后 1 题</h3>
  <p>某班 40 名学生，男生比女生多 4 人，男、女生各多少人？设男生 x、女生 y：x + y = 40，x − y = 4，解得 x = 22，y = 18。</p>

  <h3>长春落点</h3>
  <p>2024 年第 17 题（6 分）就是本节流程：两句关系、两个方程、解完作答。其余四年第 17 题是分式方程，但「设两个量、找等量关系」的方法是同一套。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = r"""
(function () {
  "use strict";
  var $ = C6.$, fmt = C6.fmt;

  /* ---------- 01 牛饲料：找两句关系 ---------- */
  var rel = $("relCards");
  if (rel) {
    var cards = Array.prototype.slice.call(rel.querySelectorAll(".relcard"));
    var chosen = [];

    function clearCow() {
      chosen = [];
      cards.forEach(function (b) { b.classList.remove("is-on"); });
      $("relSlot1").className = "solve-slot";
      $("relSlot2").className = "solve-slot";
      $("relSlot1").textContent = "等量关系 1";
      $("relSlot2").textContent = "等量关系 2";
      $("cowSteps").innerHTML = "";
      $("cowReadout").innerHTML = "先点出两句等量关系<small>两个未知数需要两个方程；每个方程都要来自题目里的一句话。</small>";
    }
    function fillSlots() {
      var s1 = $("relSlot1"), s2 = $("relSlot2");
      s1.className = "solve-slot is-filled";
      s2.className = "solve-slot is-filled";
      s1.innerHTML = "<span class=\"tag-eq\">①</span> 30x + 15y = 675";
      s2.innerHTML = "<span class=\"tag-eq\">②</span> 42x + 20y = 940";
      $("cowSteps").innerHTML =
        "<span>设每头大牛 1 天用 <b>x</b> kg，每头小牛 1 天用 <b>y</b> kg。</span>" +
        "<span>①两边除以 15：2x + y = 45，得 <b>y = 45 − 2x</b></span>" +
        "<span>②两边除以 2：21x + 10y = 470</span>" +
        "<span>代入：21x + 10(45 − 2x) = 470，解得 <b>x = 20</b></span>" +
        "<span>回代：<b>y = 45 − 40 = 5</b></span>";
      $("cowReadout").innerHTML = "大牛 20 kg，小牛 5 kg" +
        "<small>大牛在李大叔估计的 18~20 内；小牛是 5 kg，低于他估计的 7~8，说明他把小牛的食量估高了。</small>";
    }
    cards.forEach(function (b) {
      b.addEventListener("click", function () {
        var i = parseInt(b.getAttribute("data-i"), 10);
        var ok = b.getAttribute("data-ok") === "1";
        if (!ok) {
          $("cowReadout").innerHTML = "这张卡不是题目里的关系" +
            "<small>" + b.querySelector("em").textContent + "</small>";
          return;
        }
        if (chosen.indexOf(i) >= 0) {
          chosen = chosen.filter(function (k) { return k !== i; });
          b.classList.remove("is-on");
          clearCow();
          return;
        }
        if (chosen.length >= 2) return;
        chosen.push(i);
        b.classList.add("is-on");
        if (chosen.length === 1) {
          $("relSlot1").className = "solve-slot is-filled";
          $("relSlot1").innerHTML = "<span class=\"tag-eq\">①</span> " + (i === 0 ? "30x + 15y = 675" : "42x + 20y = 940");
          $("cowReadout").innerHTML = "已经找到一个关系<small>再找另一句：购进后总头数是多少？</small>";
        } else {
          $("relSlot2").className = "solve-slot is-filled";
          $("relSlot2").innerHTML = "<span class=\"tag-eq\">②</span> " + (i === 0 ? "30x + 15y = 675" : "42x + 20y = 940");
          fillSlots();
        }
      });
    });
  }

  /* ---------- 02 种植计划：拖分割线 ---------- */
  var pl = $("plantStage");
  if (pl) {
    var FX = 90, FY = 70, FW = 510, FH = 230, TOTAL = 170;
    C6.svg("rect", { x: FX, y: FY, width: FW, height: FH, fill: "#f1e9d8", stroke: "#c9b892", "stroke-width": 2 }, pl);
    var leftRect = C6.svg("rect", { x: FX, y: FY, width: 0, height: FH, fill: "rgba(163,84,31,.16)", stroke: "none" }, pl);
    var divLine = C6.svg("line", { x1: 0, y1: FY - 14, x2: 0, y2: FY + FH + 14, stroke: "#83401a", "stroke-width": 3, "stroke-linecap": "round" }, pl);
    var handle2 = C6.svg("circle", { cx: 0, cy: FY - 20, r: 12, fill: "#a3541f", stroke: "#fffdf8", "stroke-width": 2, cursor: "ew-resize" }, pl);
    var hTxt = C6.svg("text", { x: 0, y: FY - 16, "font-size": 12, fill: "#fff8ec", "text-anchor": "middle" }, pl);
    hTxt.textContent = "↔";
    var labA = C6.svg("text", { "font-size": 18, fill: "#83401a", "text-anchor": "middle" }, pl);
    var labB = C6.svg("text", { "font-size": 18, fill: "#5f5443", "text-anchor": "middle" }, pl);
    C6.svg("text", { x: FX, y: FY - 46, "font-size": 14, fill: "#5f5443" }, pl).textContent = "总面积 170 m²";
    var area = 60, drag = false;

    function gcd(a, b) { return b ? gcd(b, a % b) : a; }
    function plantUpd() {
      var dx = FX + area * (FW / TOTAL);
      divLine.setAttribute("x1", dx);
      divLine.setAttribute("x2", dx);
      handle2.setAttribute("cx", dx);
      hTxt.setAttribute("x", dx);
      leftRect.setAttribute("width", dx - FX);
      labA.setAttribute("x", FX + (dx - FX) / 2);
      labA.setAttribute("y", FY + FH / 2 + 6);
      labA.textContent = area > 16 ? "甲 " + area + " m²" : "";
      labB.setAttribute("x", dx + (FX + FW - dx) / 2);
      labB.setAttribute("y", FY + FH / 2 + 6);
      labB.textContent = (TOTAL - area) > 16 ? "乙 " + (TOTAL - area) + " m²" : "";
      var aP = 2 * area, bP = 3 * (TOTAL - area);
      var g = gcd(aP, bP) || 1;
      var aR = aP / g, bR = bP / g;
      $("plA").textContent = area + " m²";
      $("plB").textContent = (TOTAL - area) + " m²";
      $("plRatio").textContent = aR + " : " + bR;
      $("plRatioCell").classList.toggle("is-hit", area === 90);
      $("plantReadout").innerHTML =
        "甲 " + area + " m²、乙 " + (TOTAL - area) + " m²" +
        "<small>总产量 = 单位面积产量 × 面积，所以总产量比 = 2×" + area + " : 3×" + (TOTAL - area) +
        " = " + aP + " : " + bP + (aR !== aP ? " = " + aR + " : " + bR : "") +
        (area === 90 ? "。正好是 3∶4——不是对半分。" : "。题目要的是 3∶4，继续拖。") + "</small>";
    }
    function plantTo(ev) {
      var p = C6.pt(pl, ev);
      var a = Math.round((p.x - FX) / (FW / TOTAL));
      area = C6.clamp(a, 1, TOTAL - 1);
      plantUpd();
    }
    pl.addEventListener("pointerdown", function (ev) { drag = true; plantTo(ev); ev.preventDefault(); if (pl.setPointerCapture) pl.setPointerCapture(ev.pointerId); });
    pl.addEventListener("pointermove", function (ev) { if (drag) plantTo(ev); });
    pl.addEventListener("pointerup", function () { drag = false; });
    pl.addEventListener("pointercancel", function () { drag = false; });
    $("plantReset").addEventListener("click", function () { area = 60; plantUpd(); });
    plantUpd();
  }
})();
"""
