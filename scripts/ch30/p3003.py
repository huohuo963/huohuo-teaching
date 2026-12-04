# -*- coding: utf-8 -*-
TITLE = "实际问题与反比例函数"
SUBTITLE = "压强、工程、行程三个情境共用一个 y＝k/x 模型；先看 x＞0，再决定只画哪一支。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>三个情境，同一个模型</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>压强、工程、行程三个情境都能写成 y＝k/x；切换情境，公式、表格、图象一起变。</div>
  <div class="inv-choice" id="sceneChoices">
    <button class="opt is-pick" data-scene="pressure">压强 p＝600/S</button>
    <button class="opt" data-scene="work">工程 t＝1200/v</button>
    <button class="opt" data-scene="trip">行程 t＝600/v</button>
  </div>
  <div class="inv-card" style="margin-top:10px">
    <div class="inv-formula"><div class="main" id="sceneFormula">p = 600/S</div><div class="sub" id="sceneSub">F＝600 N，S＞0；只取第一象限</div></div>
    <div class="inv-wrap" style="margin-top:10px"><svg id="appStage" viewBox="0 0 520 360" role="img" aria-label="实际问题的反比例函数图象"></svg></div>
    <p class="scrollhint">手机上可左右滑动查看完整图象。</p>
    <div class="inv-table-wrap" style="margin-top:8px">
      <table class="inv-table" id="appTable"><thead></thead><tbody></tbody></table>
    </div>
    <p class="inv-note" id="appNote">S＝2 时 p＝300；S 越大，p 越小。</p>
    <button class="btn ghost" id="showNeg" type="button">显示数学上的另一支</button>
    <p class="inv-warn" id="negNote">实际情境中 S＞0，所以只画第一象限这一支；另一支在第三象限，数学上有，实际不取。</p>
  </div>
</section>
"""

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>为什么只有一支</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>不是「反比例函数只有一支」，而是实际量的取值范围把另一支排除了。</div>
  <div class="inv-grid">
    <div class="inv-card"><h3>压强</h3><p>受力面积 S 表示面积，必须 S＞0；S 不能取负数，所以只保留第一象限。</p></div>
    <div class="inv-card"><h3>工程</h3><p>工作效率 v 表示每小时完成的数量，必须 v＞0；时间 t 也随之大于 0。</p></div>
    <div class="inv-card"><h3>行程</h3><p>速度 v 表示快慢，必须 v＞0；路程一定时，t＝600/v 只取正数。</p></div>
    <div class="inv-card"><h3>共同点</h3><p>先写数量关系，再写函数；定义域由实际意义决定，不能只凭解析式把两支都画上。</p></div>
  </div>
  <div class="inv-warn">考试提醒：题目写「速度」「面积」「效率」时，先标 x＞0；如果题目只给了解析式、没有实际背景，才讨论整条双曲线。</div>
</section>
"""

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>建模四步：每一步都有依据</h2></div>
  <div class="sect-goal"><b>这一屏要解决</b>从实际情境到函数解析式，按「设、列、定 k、写并检验」四步走，不跳步。</div>
  <div class="qsteps" id="modelSteps" data-qsteps>
    <div class="qstep is-on"><span class="qn">1</span><div><b>设</b><p>设受力面积为 S（m²），压强为 p（Pa）。</p><div class="basis">依据：先明确两个变量的实际意义和单位。</div></div></div>
    <div class="qstep"><span class="qn">2</span><div><b>列</b><p>由 p＝F/S，且 F＝600 N，得 p＝600/S。</p><div class="basis">依据：压强＝压力÷受力面积。</div></div></div>
    <div class="qstep"><span class="qn">3</span><div><b>定 k</b><p>写成 p＝k/S，对照得 k＝600。</p><div class="basis">依据：反比例函数 y＝k/x 中，k 是固定的乘积。</div></div></div>
    <div class="qstep"><span class="qn">4</span><div><b>写并检验</b><p>p＝600/S（S＞0）。因为 S＞0，图象只取第一象限一支。</p><div class="basis">依据：实际面积不能为 0 或负数；定义域决定图象取哪一支。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="modelStepNext" type="button">下一步</button><span class="hint" id="modelStepCount">第 1 / 4 步</span></div>
</section>
"""

GOAL = "三个情境共用一个 y＝k/x 模型；先看 x＞0，再决定只画哪一支。对应课本 p13–17。"

SUMMARY = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>小结：先看实际意义</h2></div>
  <div class="inv-grid">
    <div class="inv-card"><h3>找不变量</h3><p>压力、工作总量、路程不变，另外两个量成反比例。</p></div>
    <div class="inv-card"><h3>写解析式</h3><p>先列数量关系，再对照 y＝k/x 定 k，不要凭感觉设。</p></div>
    <div class="inv-card"><h3>定定义域</h3><p>面积、效率、速度都大于 0，所以只取第一象限。</p></div>
    <div class="inv-card"><h3>会解释</h3><p>另一支不是「不存在」，是实际意义不允许；答题时要写清 x＞0。</p></div>
  </div>
  <div class="inv-warn">易错：只写 p＝600/S，不写 S＞0；或者把第三象限的虚线也当成实际图象。实际应用先看取值范围，再看图象。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>先让学生分别说出三个情境的「不变量」，再统写成 y＝k/x。点「显示数学上的另一支」时，强调不是图象不存在，而是实际意义不允许 x＜0。</p>
  <p>长春落点：2024 年长春卷由 A(4,2) 在 y＝k/x 上得 k＝8，再与平移直线、BC＝5 结合求点 B；综合题的第一步仍是「代点求 k」。本页把建模与定义域打牢，综合题只做迁移。</p>
</div>
"""

QUIZ = [
    ("压力 F＝600 N，受力面积 S＝3 m²，压强 p＝（　）", ["100 Pa", "200 Pa", "300 Pa", "600 Pa"], 1,
     "p＝F/S＝600÷3＝200（Pa）。"),
    ("工作总量 1200 件，效率 v＝150 件/时，所需时间 t＝（　）", ["6 时", "8 时", "10 时", "12 时"], 1,
     "t＝1200÷150＝8（时）。"),
    ("路程 600 km，速度 v＝120 km/h，时间 t＝（　）", ["4 h", "5 h", "6 h", "8 h"], 1,
     "t＝600÷120＝5（h）。"),
    ("在 p＝600/S 中，S 的取值范围是（　）", ["S≠0", "S＞0", "S≥0", "全体实数"], 1,
     "S 是受力面积，实际意义要求 S＞0；所以图象只取第一象限一支。"),
    ("关于 p＝600/S（S＞0），下列说法正确的是（　）", ["S 越大，p 越大", "S 越大，p 越小", "p 与 S 成正比例", "图象有两条分支"], 1,
     "k＝600＞0，在第一象限内 p 随 S 增大而减小；实际只取一支，不是两条分支。"),
]

BODY = r"""
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">反比例函数 · 2024 人教版 · 九下第 30 章</div>
    <h1>实际问题与反比例函数</h1>
    <p class="lead">压强、工程、行程三个情境，最后都落到 <b>y＝k/x</b>。先找不变量，再写解析式，最后用实际意义决定取哪一支。</p>
    <div class="chips"><span class="chip">三个情境</span><span class="chip">只有一支</span><span class="chip">建模四步</span><span class="chip">定义域</span><span class="chip">5 题检测</span><span class="chip">单文件 · 断网可用</span></div>
    <div class="goal">三个情境共用一个 y＝k/x 模型；先看 x＞0，再决定只画哪一支。对应课本 p13–17。</div>
  </header>
  __SECTIONS__
  <section id="s4"><div class="sec-head"><span class="sec-no">04</span><h2>小结：先看实际意义</h2></div>
    <div class="inv-grid">
      <div class="inv-card"><h3>找不变量</h3><p>压力、工作总量、路程不变，另外两个量成反比例。</p></div>
      <div class="inv-card"><h3>写解析式</h3><p>先列数量关系，再对照 y＝k/x 定 k，不要凭感觉设。</p></div>
      <div class="inv-card"><h3>定定义域</h3><p>面积、效率、速度都大于 0，所以只取第一象限。</p></div>
      <div class="inv-card"><h3>会解释</h3><p>另一支不是「不存在」，是实际意义不允许；答题时要写清 x＞0。</p></div>
    </div>
    <div class="inv-warn">易错：只写 p＝600/S，不写 S＞0；或者把第三象限的虚线也当成实际图象。实际应用先看取值范围，再看图象。</div>
  </section>
  __TEACH__
  __SUMMARY__
  __QUIZ__
  __FOOT__
</div>
__SCRIPT__
"""

SCRIPT = r"""
(function () {
  var C = window.C6, INV = window.INV;
  var SCENES = {
    pressure: {
      formula: "p = 600/S", sub: "F＝600 N，S＞0；只取第一象限", k: 600,
      xs: [2, 3, 4, 5, 6], ys: [300, 200, 150, 120, 100],
      xName: "S / m²", yName: "p / Pa", maxX: 8, maxY: 400,
      note: "S＝2 时 p＝300；S 越大，p 越小。"
    },
    work: {
      formula: "t = 1200/v", sub: "工作总量 1200 件，v＞0；只取第一象限", k: 1200,
      xs: [100, 120, 150, 200], ys: [12, 10, 8, 6],
      xName: "v /（件/时）", yName: "t / 时", maxX: 240, maxY: 16,
      note: "v＝100 时 t＝12；v 越大，t 越小。"
    },
    trip: {
      formula: "t = 600/v", sub: "路程 600 km，v＞0；只取第一象限", k: 600,
      xs: [75, 100, 120, 150], ys: [8, 6, 5, 4],
      xName: "v /（km/h）", yName: "t / h", maxX: 160, maxY: 12,
      note: "v＝75 时 t＝8；v 越大，t 越小。"
    }
  };
  var scene = "pressure", showNeg = false;
  var stage = document.getElementById("appStage");

  function render() {
    var s = SCENES[scene];
    var ox, oy, pw, ph, xmin, xmax, ymin, ymax;
    if (showNeg) {
      ox = 260; oy = 180; pw = 200; ph = 155;
      xmin = -s.maxX; xmax = s.maxX; ymin = -s.maxY; ymax = s.maxY;
    } else {
      ox = 60; oy = 310; pw = 420; ph = 270;
      xmin = 0; xmax = s.maxX; ymin = 0; ymax = s.maxY;
    }
    var sx = function (x) { return ox + x / s.maxX * pw; };
    var sy = function (y) { return oy - y / s.maxY * ph; };
    stage.innerHTML = "";
    var g = INV.el("g", {}, stage);
    var xStep = s.maxX / 4, yStep = s.maxY / 4;
    for (var i = 1; i <= 4; i++) {
      INV.el("line", { x1: sx(xStep * i), y1: sy(ymin), x2: sx(xStep * i), y2: sy(ymax), class: "graph-grid" }, g);
      if (showNeg) INV.el("line", { x1: sx(-xStep * i), y1: sy(ymin), x2: sx(-xStep * i), y2: sy(ymax), class: "graph-grid" }, g);
      INV.el("line", { x1: sx(xmin), y1: sy(yStep * i), x2: sx(xmax), y2: sy(yStep * i), class: "graph-grid" }, g);
      if (showNeg) INV.el("line", { x1: sx(xmin), y1: sy(-yStep * i), x2: sx(xmax), y2: sy(-yStep * i), class: "graph-grid" }, g);
    }
    INV.el("line", { x1: sx(xmin), y1: sy(0), x2: sx(xmax), y2: sy(0), class: "graph-axis" }, g);
    INV.el("line", { x1: sx(0), y1: sy(ymin), x2: sx(0), y2: sy(ymax), class: "graph-axis" }, g);
    for (var j = 1; j <= 4; j++) {
      INV.label(g, sx(xStep * j), sy(0) + 16, String(Math.round(xStep * j)), "graph-tick");
      INV.label(g, sx(0) - 8, sy(yStep * j) + 4, String(Math.round(yStep * j)), "graph-tick");
      if (showNeg) {
        INV.label(g, sx(-xStep * j), sy(0) + 16, String(-Math.round(xStep * j)), "graph-tick");
        INV.label(g, sx(0) + 8, sy(-yStep * j) + 4, String(-Math.round(yStep * j)), "graph-tick");
      }
    }
    INV.label(g, sx(0) + 10, sy(0) + 16, "O", "graph-label");
    var defs = INV.el("defs", {}, stage);
    var cp = INV.el("clipPath", { id: "appClip" }, defs);
    INV.el("rect", { x: sx(xmin), y: sy(ymax), width: sx(xmax) - sx(xmin), height: sy(ymin) - sy(ymax) }, cp);
    var gp = INV.el("g", { "clip-path": "url(#appClip)" }, g);
    var pad = Math.max(0.5, s.maxY * 0.04);
    INV.el("path", { d: INV.hyperbola(s.k, 1, s.maxX, s.maxY, 240, sx, sy, pad), class: "graph-curve" }, gp);
    if (showNeg) {
      INV.el("path", { d: INV.hyperbola(s.k, -1, s.maxX, s.maxY, 240, sx, sy, pad), class: "graph-curve ghost" }, gp);
      INV.label(g, sx(-s.maxX * 0.86), sy(-s.maxY * 0.72), "另一支（不取）", "graph-label ghost-label");
    }
    s.xs.forEach(function (x, idx) {
      INV.el("circle", { cx: sx(x), cy: sy(s.ys[idx]), r: 4.5, class: "graph-point" }, g);
    });
    INV.label(g, sx(xmax) - 6, showNeg ? sy(0) + 30 : sy(0) - 10, s.xName, "graph-label end");
    INV.label(g, sx(0) - (showNeg ? 48 : 26), sy(ymax) + 20, s.yName, "graph-label end");
    document.getElementById("sceneFormula").textContent = s.formula;
    document.getElementById("sceneSub").textContent = s.sub;
    document.getElementById("appNote").textContent = s.note;
    var th = document.querySelector("#appTable thead"), tb = document.querySelector("#appTable tbody");
    th.innerHTML = "<tr><th>" + s.xName + "</th><th>" + s.yName + "</th><th>x·y</th></tr>";
    tb.innerHTML = s.xs.map(function (x, idx) {
      return "<tr><td>" + x + "</td><td>" + s.ys[idx] + "</td><td>" + (x * s.ys[idx]) + "</td></tr>";
    }).join("");
  }
  document.getElementById("sceneChoices").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-scene]");
    if (!b) return;
    Array.prototype.forEach.call(this.querySelectorAll("button"), function (n) { n.classList.remove("is-pick"); });
    b.classList.add("is-pick");
    scene = b.getAttribute("data-scene");
    showNeg = false;
    document.getElementById("showNeg").textContent = "显示数学上的另一支";
    document.getElementById("negNote").textContent = "实际情境中 " + (scene === "pressure" ? "S" : "v") + "＞0，所以只画第一象限这一支；另一支在第三象限，数学上有，实际不取。";
    render();
  });
  document.getElementById("showNeg").addEventListener("click", function () {
    showNeg = !showNeg;
    this.textContent = showNeg ? "收起另一支" : "显示数学上的另一支";
    document.getElementById("negNote").textContent = showNeg
      ? "灰色虚线是数学上的另一支。实际情境要求 " + (scene === "pressure" ? "S" : "v") + "＞0，所以不能把它画进实际图象。"
      : "实际情境要求 " + (scene === "pressure" ? "S" : "v") + "＞0，所以只画第一象限这一支。";
    render();
  });
  render();

  INV.steps("modelSteps", "modelStepNext", "modelStepCount");
})();
"""
