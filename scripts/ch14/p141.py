# -*- coding: utf-8 -*-
"""14.1 全等三角形及其性质（2 屏：三种运动与对应 / 全等符号与对应边角）"""

from geo import GEO_CSS, GEO_JS

TITLE = "全等三角形及其性质"
SUBTITLE = "全等不是「看起来一样」，而是存在一个平移、旋转或翻折，能让两个三角形完全重合。"

GOAL = "本节做两件事：先看平移、旋转、翻折三种运动下，哪些点、边、角互相对应；再练全等符号的写法——△ABC≌△DEF 里字母的位置就是对应关系，写错顺序，后面找对应边、对应角就会全错。对应课本 p29–31。"

EXTRA_CSS = GEO_CSS + r"""
  .corr-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .corr-grid .cell { padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-size: 13.5px; color: var(--ink2); }
  .corr-grid b { display: block; font-family: var(--serif); font-size: 16px; color: var(--brand-deep); }
  .sym-line { margin-top: 10px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-family: var(--serif); font-size: 21px; text-align: center; letter-spacing: .5px; }
  .sym-line.is-bad { border-color: rgba(163,59,36,.45); background: #fbeee9; color: var(--err); }
  .sym-line.is-ok { border-color: rgba(79,107,58,.45); background: #f3f7ee; color: var(--ok); }
"""

SECTIONS = r"""
  <section id="s01">
    <div class="sec-head"><span class="sec-no">01</span><h2>平移、旋转、翻折，对应关系不变</h2></div>
    <p class="sec-sub">左边是原三角形，右边是它的像。切换三种运动，看 A 与 A′、B 与 B′、C 与 C′ 始终对应。</p>
    <div class="card">
      <div class="chiprow" id="moveMode">
        <button class="chip is-on" type="button" data-move="trans">平移</button>
        <button class="chip" type="button" data-move="rot">旋转 180°</button>
        <button class="chip" type="button" data-move="ref">翻折</button>
      </div>
      <div class="stage"><svg id="moveStage" viewBox="0 0 680 430" role="img" aria-label="平移、旋转、翻折后的全等三角形"></svg></div>
      <div class="readout" id="moveReadout"></div>
      <div class="corr-grid">
        <div class="cell"><b>A ↔ A′</b>对应顶点</div>
        <div class="cell"><b>B ↔ B′</b>对应顶点</div>
        <div class="cell"><b>C ↔ C′</b>对应顶点</div>
      </div>
      <p class="note"><b>课本 p29：</b>把一个三角形平移、旋转或翻折，得到的三角形与原三角形<b>能够完全重合</b>，所以它们全等。对应顶点就是运动前后<b>同一个点</b>的像；对应边、对应角随之确定。图中可以拖动左边的 A、B、C 三个顶点，右边的像会同步变化。</p>
    </div>
  </section>

  <section id="s02">
    <div class="sec-head"><span class="sec-no">02</span><h2>全等符号的字母顺序，就是对应关系</h2></div>
    <p class="sec-sub">△ABC≌△DEF 表示 A↔D、B↔E、C↔F。切换「对应边 / 对应角 / 错误写法」，看字母位置错了会怎样。</p>
    <div class="card">
      <div class="chiprow" id="symMode">
        <button class="chip is-on" type="button" data-sym="side">对应边</button>
        <button class="chip" type="button" data-sym="angle">对应角</button>
        <button class="chip" type="button" data-sym="wrong">错误写法</button>
      </div>
      <div class="stage"><svg id="symStage" viewBox="0 0 680 400" role="img" aria-label="两个全等三角形与对应关系"></svg></div>
      <div class="sym-line" id="symLine">△ABC ≌ △DEF</div>
      <div class="readout" id="symReadout"></div>
      <div class="corr-grid" id="symGrid">
        <div class="cell"><b>AB ↔ DE</b>5 ↔ 5</div>
        <div class="cell"><b>BC ↔ EF</b>4 ↔ 4</div>
        <div class="cell"><b>CA ↔ FD</b>3 ↔ 3</div>
      </div>
      <p class="note"><b>课本 p30：</b>记两个三角形全等时，通常把表示<b>对应顶点</b>的字母写在<b>对应的位置</b>上。写成 △ABC≌△DEF，就能直接读出 AB＝DE、∠A＝∠D；写成 △ABC≌△EDF，等于说 A↔E、B↔D，对应关系就变了。</p>
    </div>
  </section>

  <section id="s03">
    <div class="sec-head"><span class="sec-no">03</span><h2>四个常见错误</h2></div>
    <div class="mis-grid">
      <div class="mis"><div class="mis__wrong">错误 01</div><h3>全等符号顺序随便写</h3><p>△ABC≌△DEF 与 △ABC≌△EDF 表示不同的对应关系。前者 A↔D，后者 A↔E，不能混用。</p></div>
      <div class="mis"><div class="mis__wrong">错误 02</div><h3>只看图形位置找对应</h3><p>旋转或翻折后，对应点不一定在「看起来相近」的位置。要按运动前后同一个点去找，或按全等符号的字母顺序去找。</p></div>
      <div class="mis"><div class="mis__wrong">错误 03</div><h3>把「形状大小相同」当全部</h3><p>全等的价值在对应边相等、对应角相等。不会用这两条性质去推理，等于没学。</p></div>
      <div class="mis"><div class="mis__wrong">错误 04</div><h3>对应边找成邻边</h3><p>AB 的对应边是 DE，不是 DF。找对应边时先定对应顶点，再看这两个顶点之间的边。</p></div>
    </div>
  </section>

  <section id="s04">
    <div class="sec-head"><span class="sec-no">04</span><h2>小结与中考连接</h2></div>
    <div class="conclusion">
      三句话：<b>能完全重合的两个三角形叫全等三角形</b>；<b>全等符号里对应顶点字母必须写在对应位置</b>；<b>全等三角形的对应边相等、对应角相等</b>。
      <p class="transfer"><b>最容易丢分：</b>全等符号顺序写错；旋转、翻折后找不到对应点；只会说「全等」，不会用对应边角相等去推理。</p>
      <div class="exam">
        <b>长春真题回看：</b>2021 年第 22 题正方形折叠后证 △ANP≌△FNE，先要由翻折确定对应边角；2022 年第 18 题在网格中作与已知三角形全等的三角形；2023 年第 18 题两个含 30° 的三角板旋转后证全等；2025 年第 23 题等腰直角三角形旋转后证 △ADE≌△BEF。这些题的第一步，都是找对应关系。<br>
        <b>教材复习题原型：</b>写出全等三角形的对应边、对应角；由全等求边长和角度；判断全等符号书写是否正确。
      </div>
    </div>
  </section>

  <section id="quizSec">
    <div class="sec-head"><span class="sec-no">05</span><h2>当堂检测：5 题</h2></div>
    <p class="sec-sub">选中即判对错，下面有解析。做完可重做；不计入任何记录。</p>
    <div class="quiz" id="quiz">
      <div class="q">
        <p class="q__stem">1. 已知 △ABC≌△DEF，AB＝5，则 DE＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 3</button>
          <button type="button" data-ok="1">B. 5</button>
          <button type="button" data-ok="0">C. 4</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>△ABC≌△DEF 中 A↔D、B↔E，所以 AB 的对应边是 DE，DE＝AB＝5。</div>
      </div>
      <div class="q">
        <p class="q__stem">2. 已知 △ABC≌△DEF，∠C＝40°，则 ∠F＝（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. 50°</button>
          <button type="button" data-ok="1">B. 40°</button>
          <button type="button" data-ok="0">C. 140°</button>
          <button type="button" data-ok="0">D. 无法确定</button>
        </div>
        <div class="q__fb"><b>解析：</b>△ABC≌△DEF 中 C↔F，所以 ∠F＝∠C＝40°。</div>
      </div>
      <div class="q">
        <p class="q__stem">3. 已知 △ABC≌△AED，则 AB 的对应边是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. AE</button>
          <button type="button" data-ok="0">B. AD</button>
          <button type="button" data-ok="0">C. ED</button>
          <button type="button" data-ok="0">D. BC</button>
        </div>
        <div class="q__fb"><b>解析：</b>按字母顺序 A↔A、B↔E、C↔D，所以 AB 的对应边是 AE。</div>
      </div>
      <div class="q">
        <p class="q__stem">4. 把 △ABC 沿某条直线翻折得到 △A′B′C′，下列结论一定正确的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="1">A. △ABC≌△A′B′C′</button>
          <button type="button" data-ok="0">B. AB＝A′C′</button>
          <button type="button" data-ok="0">C. ∠A＝∠B′</button>
          <button type="button" data-ok="0">D. 两个三角形一定关于原点对称</button>
        </div>
        <div class="q__fb"><b>解析：</b>翻折前后的图形能够完全重合，所以全等；对应关系是 A↔A′、B↔B′、C↔C′。B、C 把对应点写错了，D 与翻折无关。</div>
      </div>
      <div class="q">
        <p class="q__stem">5. 下列写法中，能直接读出「BC 的对应边是 EF」的是（　）</p>
        <div class="q__opts">
          <button type="button" data-ok="0">A. △ABC≌△EDF</button>
          <button type="button" data-ok="1">B. △ABC≌△DEF</button>
          <button type="button" data-ok="0">C. △ABC≌△FDE</button>
          <button type="button" data-ok="0">D. △ABC≌△EFD</button>
        </div>
        <div class="q__fb"><b>解析：</b>只有 △ABC≌△DEF 中 B↔E、C↔F，BC 才对应 EF。其余写法的字母对应关系都不同。</div>
      </div>
    </div>
    <div class="quiz__bar">
      <span id="quizStat">已答 0 / 5 · 答对 0</span>
      <button class="btn" type="button" id="quizReset">重做</button>
    </div>
  </section>
"""

TEACHER = r"""
  <h2>教师模式 · 14.1 全等三角形及其性质</h2>
  <p>2024 人教版八上第十四章 14.1（p29–31），教材 1 课时。核对日期 2026-12-02。</p>

  <h3>本节目标</h3>
  <p>理解全等形、全等三角形的概念；能准确找出对应顶点、对应边、对应角；会用「≌」表示两个三角形全等，并做到对应顶点字母同序；掌握全等三角形对应边相等、对应角相等的性质。</p>

  <h3>3 分钟开场（可直接念）</h3>
  <p>「这两个三角形看起来一模一样，但我把其中一个转了一下，你还能说出 AB 的对应边是谁吗？今天我们先不管判定，只做一件事：把『谁和谁对应』看准、写对。」</p>

  <h3>5 个追问</h3>
  <ol>
    <li>「△ABC≌△DEF 中，A 与谁对应？」期望：D，字母位置相同。</li>
    <li>「翻折以后，对应点还在原来的位置吗？」期望：不在，但运动前后是同一个点。</li>
    <li>「全等三角形的周长、面积有什么关系？」期望：分别相等。</li>
    <li>「写成 △ABC≌△EDF 可以吗？」期望：不可以，对应关系变了，除非图形恰好满足。</li>
    <li>「已知 △ABC≌△AED，AB 的对应边是谁？」期望：AE。</li>
  </ol>

  <h3>3 个预设场景</h3>
  <div class="preset-row">
    <button class="tool-btn" type="button" data-preset="move" data-target="s01" data-note="三种运动：切平移、旋转、翻折，看 A↔A′ 始终成立。">三种运动</button>
    <button class="tool-btn" type="button" data-preset="sym" data-target="s02" data-note="对应边：同色高亮 AB↔DE、BC↔EF、CA↔FD。">对应边</button>
    <button class="tool-btn" type="button" data-preset="wrong" data-target="s02" data-note="错误写法：点开看 △ABC≌△EDF 为什么会错。">错误写法</button>
  </div>
  <p id="presetNote">三种运动：对应关系不变；对应边：按字母顺序找；错误写法：字母换位，对应关系就变。</p>

  <h3>常见学生反应</h3>
  <ol>
    <li>「这两个三角形完全一样，所以全等。」→ 追问：一样在哪里？要落到对应边、对应角。</li>
    <li>「旋转以后我找不到对应点了。」→ 回到运动：转之前是哪个点，转之后还是那个点。</li>
    <li>「顺序应该无所谓吧？」→ 让他用错误写法读一遍对应边，立刻发现读出来的边不对。</li>
  </ol>

  <h3>与板书、题单的衔接</h3>
  <p>板书三行：全等形——完全重合；对应元素——顶点、边、角；表示——对应字母同序。题单 6 题：找对应边角、由全等求值、判断写法、翻折对应、旋转对应、简单说理。</p>

  <h3>课后 1 题</h3>
  <p>已知 △ABC≌△DEF，∠A＝50°，∠B＝60°，EF＝4。求 ∠F 与 BC。答：∠F＝∠C＝180°−50°−60°＝70°，BC＝EF＝4。</p>

  <h3>长春落点</h3>
  <p>2021 年第 22 题、2023 年第 18 题、2025 年第 23 题都要先由翻折或旋转确定对应边角。对应关系找错，后面的证明和计算都会连锁出错。</p>

  <h3>离线使用</h3>
  <p>本页单文件，无网络请求；手机竖屏可用，投影模式在右上角，按 T 开教师模式。</p>
"""

SCRIPT = GEO_JS + r"""
(function () {
  "use strict";
  var $ = C6.$;

  /* ================= 01 三种运动 ================= */
  var svg1 = $("moveStage");
  if (svg1) {
    var src = { A: [110, 120], B: [60, 290], C: [200, 290] };
    var mode = "trans";
    var VC = { A: "#a3541f", B: "#4f6b3a", C: "#2f6f8f" };
    var SC = { AB: "#a3541f", BC: "#4f6b3a", CA: "#2f6f8f" };

    var poly1 = C6.svg("polygon", { fill: "rgba(163,84,31,.08)", stroke: "#a3541f", "stroke-width": 2 }, svg1);
    var poly2 = C6.svg("polygon", { fill: "rgba(47,111,143,.08)", stroke: "#2f6f8f", "stroke-width": 2 }, svg1);
    var edgeAB = G.line(svg1, [0, 0], [0, 0], { stroke: SC.AB, "stroke-width": 3.2 });
    var edgeBC = G.line(svg1, [0, 0], [0, 0], { stroke: SC.BC, "stroke-width": 3.2 });
    var edgeCA = G.line(svg1, [0, 0], [0, 0], { stroke: SC.CA, "stroke-width": 3.2 });
    var edgeAB2 = G.line(svg1, [0, 0], [0, 0], { stroke: SC.AB, "stroke-width": 3.2, "stroke-dasharray": "6 4" });
    var edgeBC2 = G.line(svg1, [0, 0], [0, 0], { stroke: SC.BC, "stroke-width": 3.2, "stroke-dasharray": "6 4" });
    var edgeCA2 = G.line(svg1, [0, 0], [0, 0], { stroke: SC.CA, "stroke-width": 3.2, "stroke-dasharray": "6 4" });

    var labA = G.txt(svg1, [0, 0], "A", { "font-size": 16, "font-weight": 600, fill: VC.A });
    var labB = G.txt(svg1, [0, 0], "B", { "font-size": 16, "font-weight": 600, fill: VC.B });
    var labC = G.txt(svg1, [0, 0], "C", { "font-size": 16, "font-weight": 600, fill: VC.C });
    var labA2 = G.txt(svg1, [0, 0], "A′", { "font-size": 16, "font-weight": 600, fill: VC.A });
    var labB2 = G.txt(svg1, [0, 0], "B′", { "font-size": 16, "font-weight": 600, fill: VC.B });
    var labC2 = G.txt(svg1, [0, 0], "C′", { "font-size": 16, "font-weight": 600, fill: VC.C });

    var lenAB = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.AB });
    var lenBC = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.BC });
    var lenCA = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.CA });
    var lenAB2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.AB });
    var lenBC2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.BC });
    var lenCA2 = G.txt(svg1, [0, 0], "", { "font-size": 12.5, fill: SC.CA });

    var dotA = G.circle(svg1, [0, 0], 5.5, { fill: VC.A });
    var dotB = G.circle(svg1, [0, 0], 5.5, { fill: VC.B });
    var dotC = G.circle(svg1, [0, 0], 5.5, { fill: VC.C });
    var hitA = G.circle(svg1, [0, 0], 18, { fill: "transparent", cursor: "grab" });
    var hitB = G.circle(svg1, [0, 0], 18, { fill: "transparent", cursor: "grab" });
    var hitC = G.circle(svg1, [0, 0], 18, { fill: "transparent", cursor: "grab" });

    function img(P) {
      if (mode === "trans") return G.trans(P, [330, 62]);
      if (mode === "rot") return G.rot(P, [350, 210], 180);
      return G.reflect(P, [350, -40], [350, 460]);
    }
    function setLine(node, P, Q) {
      node.setAttribute("x1", P[0]); node.setAttribute("y1", P[1]);
      node.setAttribute("x2", Q[0]); node.setAttribute("y2", Q[1]);
    }
    function setCircle(node, P) { node.setAttribute("cx", P[0]); node.setAttribute("cy", P[1]); }
    function setTxt(node, P, s) { node.setAttribute("x", P[0]); node.setAttribute("y", P[1]); node.textContent = s; }
    function sideLab(A, B, C, name) {
      var m = G.mid(A, B), o = G.sub(m, C), u = G.unit(o);
      return G.add(m, G.mul(u, 18));
    }
    function vlab(P, c, name) {
      var d = G.sub(P, c); if (G.len(d) < 1e-6) d = [0, -1];
      return G.add(P, G.mul(G.unit(d), 20));
    }
    function fmt(v) { return C6.fmt(v); }

    function draw() {
      var A = src.A, B = src.B, C = src.C;
      var A2 = img(A), B2 = img(B), C2 = img(C);
      var c1 = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
      var c2 = [(A2[0] + B2[0] + C2[0]) / 3, (A2[1] + B2[1] + C2[1]) / 3];
      poly1.setAttribute("points", A.join(",") + " " + B.join(",") + " " + C.join(","));
      poly2.setAttribute("points", A2.join(",") + " " + B2.join(",") + " " + C2.join(","));
      setLine(edgeAB, A, B); setLine(edgeBC, B, C); setLine(edgeCA, C, A);
      setLine(edgeAB2, A2, B2); setLine(edgeBC2, B2, C2); setLine(edgeCA2, C2, A2);
      setCircle(dotA, A); setCircle(dotB, B); setCircle(dotC, C);
      setCircle(hitA, A); setCircle(hitB, B); setCircle(hitC, C);
      setTxt(labA, vlab(A, c1), "A"); setTxt(labB, vlab(B, c1), "B"); setTxt(labC, vlab(C, c1), "C");
      setTxt(labA2, vlab(A2, c2), "A′"); setTxt(labB2, vlab(B2, c2), "B′"); setTxt(labC2, vlab(C2, c2), "C′");

      var ab = G.dist(A, B), bc = G.dist(B, C), ca = G.dist(C, A);
      setTxt(lenAB, sideLab(A, B, C), "AB=" + fmt(ab));
      setTxt(lenBC, sideLab(B, C, A), "BC=" + fmt(bc));
      setTxt(lenCA, sideLab(C, A, B), "CA=" + fmt(ca));
      setTxt(lenAB2, sideLab(A2, B2, C2), "A′B′=" + fmt(G.dist(A2, B2)));
      setTxt(lenBC2, sideLab(B2, C2, A2), "B′C′=" + fmt(G.dist(B2, C2)));
      setTxt(lenCA2, sideLab(C2, A2, B2), "C′A′=" + fmt(G.dist(C2, A2)));

      var mName = mode === "trans" ? "平移" : (mode === "rot" ? "旋转 180°" : "翻折");
      var angA = G.angle(A, B, C), angA2 = G.angle(A2, B2, C2);
      $("moveReadout").innerHTML =
        "<b>" + mName + "：</b>AB＝A′B′＝" + fmt(ab) + "，BC＝B′C′＝" + fmt(bc) + "，CA＝C′A′＝" + fmt(ca) +
        "；∠A＝" + fmt(angA) + "°，∠A′＝" + fmt(angA2) + "°。对应边相等、对应角相等，所以 △ABC≌△A′B′C′。";
    }

    G.drag(svg1, hitA, function (p) {
      src.A = [C6.clamp(p[0], 45, 240), C6.clamp(p[1], 65, 350)]; draw();
    });
    G.drag(svg1, hitB, function (p) {
      src.B = [C6.clamp(p[0], 45, 240), C6.clamp(p[1], 65, 350)]; draw();
    });
    G.drag(svg1, hitC, function (p) {
      src.C = [C6.clamp(p[0], 45, 240), C6.clamp(p[1], 65, 350)]; draw();
    });

    var chips1 = $("moveMode").querySelectorAll("button");
    for (var i = 0; i < chips1.length; i++) {
      chips1[i].addEventListener("click", function () {
        for (var j = 0; j < chips1.length; j++) chips1[j].classList.remove("is-on");
        this.classList.add("is-on");
        mode = this.getAttribute("data-move");
        draw();
      });
    }
    draw();
  }

  /* ================= 02 全等符号 ================= */
  var svg2 = $("symStage");
  if (svg2) {
    var ABC = { A: [150, 90], B: [70, 300], C: [300, 300] };
    var DEF = { D: [470, 90], E: [390, 300], F: [620, 300] };
    var symMode = "side";
    var C1 = { A: "#a3541f", B: "#4f6b3a", C: "#2f6f8f" };
    var C2 = { D: "#a3541f", E: "#4f6b3a", F: "#2f6f8f" };

    var p1 = C6.svg("polygon", { fill: "rgba(163,84,31,.07)", stroke: "#a3541f", "stroke-width": 2 }, svg2);
    var p2 = C6.svg("polygon", { fill: "rgba(47,111,143,.07)", stroke: "#2f6f8f", "stroke-width": 2 }, svg2);
    p1.setAttribute("points", "150,90 70,300 300,300");
    p2.setAttribute("points", "470,90 390,300 620,300");

    var sAB = G.line(svg2, ABC.A, ABC.B, { stroke: C1.A, "stroke-width": 2.6 });
    var sBC = G.line(svg2, ABC.B, ABC.C, { stroke: C1.B, "stroke-width": 2.6 });
    var sCA = G.line(svg2, ABC.C, ABC.A, { stroke: C1.C, "stroke-width": 2.6 });
    var sDE = G.line(svg2, DEF.D, DEF.E, { stroke: C2.D, "stroke-width": 2.6 });
    var sEF = G.line(svg2, DEF.E, DEF.F, { stroke: C2.E, "stroke-width": 2.6 });
    var sFD = G.line(svg2, DEF.F, DEF.D, { stroke: C2.F, "stroke-width": 2.6 });

    var labs = [];
    function lab(P, s, col) {
      var t = G.txt(svg2, [0, 0], s, { "font-size": 16, "font-weight": 600, fill: col });
      t.setAttribute("x", P[0]); t.setAttribute("y", P[1]); labs.push(t); return t;
    }
    lab([104, 76], "A", C1.A); lab([54, 326], "B", C1.B); lab([316, 326], "C", C1.C);
    lab([424, 76], "D", C2.D); lab([374, 326], "E", C2.E); lab([636, 326], "F", C2.F);

    var len1 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });
    var len2 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });
    var len3 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });
    var len4 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });
    var len5 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });
    var len6 = G.txt(svg2, [0, 0], "", { "font-size": 12.5, fill: "#7a6a55" });

    var arcA = C6.svg("path", { d: "", fill: "none", stroke: "transparent", "stroke-width": 1.8 }, svg2);
    var arcD = C6.svg("path", { d: "", fill: "none", stroke: "transparent", "stroke-width": 1.8 }, svg2);
    var arcE = C6.svg("path", { d: "", fill: "none", stroke: "transparent", "stroke-width": 1.8 }, svg2);
    var angA = G.txt(svg2, [0, 0], "", { "font-size": 12, fill: "transparent" });
    var angD = G.txt(svg2, [0, 0], "", { "font-size": 12, fill: "transparent" });
    var angE = G.txt(svg2, [0, 0], "", { "font-size": 12, fill: "transparent" });

    function mid(P, Q) { return G.mid(P, Q); }
    function sideLbl(A, B, C) { var m = mid(A, B), u = G.unit(G.sub(m, C)); return G.add(m, G.mul(u, 16)); }
    function setT(node, P, s) { node.setAttribute("x", P[0]); node.setAttribute("y", P[1]); node.textContent = s; }
    function fmt(v) { return C6.fmt(v); }

    function draw2() {
      var ab = G.dist(ABC.A, ABC.B), bc = G.dist(ABC.B, ABC.C), ca = G.dist(ABC.C, ABC.A);
      setT(len1, sideLbl(ABC.A, ABC.B, ABC.C), "AB=" + fmt(ab));
      setT(len2, sideLbl(ABC.B, ABC.C, ABC.A), "BC=" + fmt(bc));
      setT(len3, sideLbl(ABC.C, ABC.A, ABC.B), "CA=" + fmt(ca));
      setT(len4, sideLbl(DEF.D, DEF.E, DEF.F), "DE=" + fmt(ab));
      setT(len5, sideLbl(DEF.E, DEF.F, DEF.D), "EF=" + fmt(bc));
      setT(len6, sideLbl(DEF.F, DEF.D, DEF.E), "FD=" + fmt(ca));

      var ok = symMode !== "wrong";
      sDE.setAttribute("stroke", ok ? C2.D : "#cd6a2e");
      sEF.setAttribute("stroke", ok ? C2.E : "#cd6a2e");
      sFD.setAttribute("stroke", ok ? C2.F : "#cd6a2e");

      if (symMode === "side") {
        sAB.setAttribute("stroke-width", 5); sBC.setAttribute("stroke-width", 5); sCA.setAttribute("stroke-width", 5);
        sDE.setAttribute("stroke-width", 5); sEF.setAttribute("stroke-width", 5); sFD.setAttribute("stroke-width", 5);
        arcA.setAttribute("stroke", "transparent"); arcD.setAttribute("stroke", "transparent"); arcE.setAttribute("stroke", "transparent");
        angA.setAttribute("fill", "transparent"); angD.setAttribute("fill", "transparent"); angE.setAttribute("fill", "transparent");
        $("symLine").className = "sym-line is-ok";
        $("symLine").textContent = "△ABC ≌ △DEF";
        $("symGrid").innerHTML = "<div class=\"cell\"><b>AB ↔ DE</b>" + fmt(ab) + " ↔ " + fmt(ab) + "</div>" +
          "<div class=\"cell\"><b>BC ↔ EF</b>" + fmt(bc) + " ↔ " + fmt(bc) + "</div>" +
          "<div class=\"cell\"><b>CA ↔ FD</b>" + fmt(ca) + " ↔ " + fmt(ca) + "</div>";
        $("symReadout").innerHTML = "<b>对应边：</b>A↔D 得 AB↔DE，B↔E 得 BC↔EF，C↔F 得 CA↔FD。全等三角形的对应边相等，所以 AB＝DE、BC＝EF、CA＝FD。";
      } else if (symMode === "angle") {
        sAB.setAttribute("stroke-width", 2.6); sBC.setAttribute("stroke-width", 2.6); sCA.setAttribute("stroke-width", 2.6);
        sDE.setAttribute("stroke-width", 2.6); sEF.setAttribute("stroke-width", 2.6); sFD.setAttribute("stroke-width", 2.6);
        arcA.setAttribute("d", G.arc(ABC.A, ABC.B, ABC.C, 30)); arcA.setAttribute("stroke", "#a3541f");
        arcD.setAttribute("d", G.arc(DEF.D, DEF.E, DEF.F, 30)); arcD.setAttribute("stroke", "#a3541f");
        arcE.setAttribute("d", ""); arcE.setAttribute("stroke", "transparent");
        setT(angA, G.arcLabel(ABC.A, ABC.B, ABC.C, 30), fmt(G.angle(ABC.A, ABC.B, ABC.C)) + "°");
        setT(angD, G.arcLabel(DEF.D, DEF.E, DEF.F, 30), fmt(G.angle(DEF.D, DEF.E, DEF.F)) + "°");
        angA.setAttribute("fill", "#a3541f"); angD.setAttribute("fill", "#a3541f"); angE.setAttribute("fill", "transparent");
        $("symLine").className = "sym-line is-ok";
        $("symLine").textContent = "△ABC ≌ △DEF";
        $("symGrid").innerHTML = "<div class=\"cell\"><b>∠A ↔ ∠D</b>" + fmt(G.angle(ABC.A, ABC.B, ABC.C)) + "° ↔ " + fmt(G.angle(DEF.D, DEF.E, DEF.F)) + "°</div>" +
          "<div class=\"cell\"><b>∠B ↔ ∠E</b>" + fmt(G.angle(ABC.B, ABC.A, ABC.C)) + "° ↔ " + fmt(G.angle(DEF.E, DEF.D, DEF.F)) + "°</div>" +
          "<div class=\"cell\"><b>∠C ↔ ∠F</b>" + fmt(G.angle(ABC.C, ABC.A, ABC.B)) + "° ↔ " + fmt(G.angle(DEF.F, DEF.D, DEF.E)) + "°</div>";
        $("symReadout").innerHTML = "<b>对应角：</b>A↔D 得 ∠A↔∠D，B↔E 得 ∠B↔∠E，C↔F 得 ∠C↔∠F。全等三角形的对应角相等。";
      } else {
        sAB.setAttribute("stroke-width", 2.6); sBC.setAttribute("stroke-width", 2.6); sCA.setAttribute("stroke-width", 2.6);
        sDE.setAttribute("stroke-width", 2.6); sEF.setAttribute("stroke-width", 2.6); sFD.setAttribute("stroke-width", 2.6);
        arcA.setAttribute("d", G.arc(ABC.A, ABC.B, ABC.C, 30)); arcA.setAttribute("stroke", "#a63b24");
        arcE.setAttribute("d", G.arc(DEF.E, DEF.D, DEF.F, 30)); arcE.setAttribute("stroke", "#a63b24");
        arcD.setAttribute("stroke", "transparent");
        var aA = G.angle(ABC.A, ABC.B, ABC.C), aE = G.angle(DEF.E, DEF.D, DEF.F);
        setT(angA, G.arcLabel(ABC.A, ABC.B, ABC.C, 30), "∠A=" + fmt(aA) + "°");
        setT(angE, G.arcLabel(DEF.E, DEF.D, DEF.F, 30), "∠E=" + fmt(aE) + "°");
        angA.setAttribute("fill", "#a63b24"); angE.setAttribute("fill", "#a63b24"); angD.setAttribute("fill", "transparent");
        $("symLine").className = "sym-line is-bad";
        $("symLine").textContent = "△ABC ≌ △EDF  ✗";
        $("symGrid").innerHTML = "<div class=\"cell\"><b>错误对应</b>A↔E、B↔D</div>" +
          "<div class=\"cell\"><b>∠A＝" + fmt(aA) + "°</b>∠E＝" + fmt(aE) + "°</div>" +
          "<div class=\"cell\"><b>∠A ≠ ∠E</b>所以不能这样写</div>";
        $("symReadout").innerHTML = "<b>错误写法：</b>△ABC≌△EDF 表示 A↔E、B↔D、C↔F。图中 ∠A＝" + fmt(aA) + "°，∠E＝" + fmt(aE) + "°，并不相等，所以这个式子不成立。字母位置不是形式，它决定了对应关系。";
      }
    }

    var chips2 = $("symMode").querySelectorAll("button");
    for (var k = 0; k < chips2.length; k++) {
      chips2[k].addEventListener("click", function () {
        for (var j = 0; j < chips2.length; j++) chips2[j].classList.remove("is-on");
        this.classList.add("is-on");
        symMode = this.getAttribute("data-sym");
        draw2();
      });
    }
    draw2();
  }
})();
"""
