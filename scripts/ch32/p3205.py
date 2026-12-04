# -*- coding: utf-8 -*-
from _trig import frac, rad

TITLE = "解直角三角形的应用"
SUBTITLE = "仰角俯角、坡度坡角、方位角，三张图共用一个动作：把实际情境画成直角三角形。"

SECTION_01 = r"""
<section id="s1">
  <div class="sec-head"><span class="sec-no">01</span><h2>仰角与俯角：都从水平线量起</h2></div>
  <p class="sec-sub">在 A 处看楼顶 B，视线 AB 与水平线 AC 的夹角是仰角；在 B 处看 A，视线与水平线的夹角是俯角。</p>
  <div class="stage sim-stage"><svg id="elevStage" viewBox="0 0 680 380" role="img" aria-label="仰角 30 度与俯角 30 度的直角三角形"></svg></div>
  <div class="trig-formula">
    <div class="line">A 到楼底 C 的距离 AC＝30 m，仰角 ∠A＝30°。</div>
    <div class="line">tan 30°＝%s，所以楼高 BC＝30×tan 30°＝30×%s＝%s m。</div>
    <div class="line">俯角与仰角相等：两水平线平行，内错角相等。</div>
  </div>
  <p class="note">仰角不是从斜线量，也不是从竖直墙量；先从眼睛画一条水平线，再量视线与它的夹角。</p>
</section>
""" % (frac("BC", "AC"), frac(rad("3"), "3"), "10" + rad("3"))

SECTION_02 = r"""
<section id="s2">
  <div class="sec-head"><span class="sec-no">02</span><h2>坡度与坡角：坡比不是角度</h2></div>
  <p class="sec-sub">坡度 i 是铅直高度与水平宽度的比；坡角 α 才是斜面与水平面的夹角。两者由 tan α＝i 联系。</p>
  <div class="stage sim-stage"><svg id="slopeStage" viewBox="0 0 680 380" role="img" aria-label="坡度 3 比 4 与坡度 1 的两个斜坡"></svg></div>
  <div class="trig-formula">
    <div class="line">左坡：i＝%s＝%s，tan α＝%s；右坡：i＝%s＝1，坡角 45°。</div>
    <div class="line">坡度 3∶4 表示“水平走 4，竖直升 3”，<b>不是</b>坡角 36.9°。</div>
  </div>
  <p class="note">坡度常用 1∶m 或百分数表示；题目说“坡度 30%%”，是 i＝0.3，不是坡角 30°。求坡角时要先由 tan α＝i 反查。</p>
</section>
""" % (frac("3", "4"), "0.75", frac("3", "4"), frac("3", "3"))

SECTION_03 = r"""
<section id="s3">
  <div class="sec-head"><span class="sec-no">03</span><h2>方位角：从正北或正南起量</h2></div>
  <p class="sec-sub">“北偏东 30°”表示以正北方向为始边，向东旋转 30°。船 A 到灯塔 B 的距离 AB＝20 海里。</p>
  <div class="stage sim-stage"><svg id="bearingStage" viewBox="0 0 680 380" role="img" aria-label="北偏东 30 度方向与东西南北分量"></svg></div>
  <div class="trig-formula">
    <div class="line">向东的距离＝AB·sin 30°＝20×%s＝10 海里。</div>
    <div class="line">向北的距离＝AB·cos 30°＝20×%s＝%s 海里。</div>
  </div>
  <p class="note">方位角从正北或正南起量，不从正东起量；“南偏西 45°”则是从正南向西转 45°。</p>
</section>
""" % (frac("1", "2"), frac(rad("3"), "2"), "10" + rad("3"))

SECTION_04 = r"""
<section id="s4">
  <div class="sec-head"><span class="sec-no">04</span><h2>四步建模：画、标、选、检</h2></div>
  <p class="sec-sub">点“下一步”，每次只做一个动作。实际题不可怕，怕的是一上来就代公式。</p>
  <div class="sim-steps" id="appSteps">
    <div class="sim-step is-on"><span class="sn">1</span><div><b>画图</b><p>把地面画成水平线，把楼、树、山画成铅直线，标出直角和已知长度。</p><div class="basis">依据：实际问题先转成直角三角形，才用得上三角比。</div></div></div>
    <div class="sim-step"><span class="sn">2</span><div><b>标角</b><p>仰角从水平线向上，俯角从水平线向下；方位角从正北或正南起量。</p><div class="basis">依据：三种角的始边不同，标错始边就会把角放错位置。</div></div></div>
    <div class="sim-step"><span class="sn">3</span><div><b>选关系</b><p>有斜边用 sin 或 cos；两条都是直角边用 tan。求高常用 tan 或 sin。</p><div class="basis">依据：看已知边和未知边分别是斜边还是直角边。</div></div></div>
    <div class="sim-step"><span class="sn">4</span><div><b>检验</b><p>单位是否统一，答案是否合理；有眼高、台阶高时，最后别忘了加上。</p><div class="basis">依据：实际问题的答案要回到情境中检查。</div></div></div>
  </div>
  <div class="ctrl" style="margin-top:10px"><button class="btn" id="appNext" type="button">下一步</button><span class="hint" id="appCount">第 1 / 4 步</span></div>
  <div class="trig-warn">
    <div class="item"><b>错误 1：把坡度当坡角。</b> i＝3∶4 或 i＝30%，都不是 30°；先由 tan α＝i 求角。</div>
    <div class="item"><b>错误 2：仰角从斜线量。</b> 仰角、俯角都必须从水平线量起。</div>
    <div class="item"><b>错误 3：方位角从正东量。</b> 北偏东 30° 从正北向东转 30°，不是从正东向北转。</div>
  </div>
</section>
"""

GOAL = "仰角俯角、坡度坡角、方位角各画一张准图，再用四步建模把实际题转成直角三角形。对应课本 p56–64。"

SUMMARY = r"""
<section id="s5">
  <div class="sec-head"><span class="sec-no">05</span><h2>小结：三种角，三句提醒</h2></div>
  <div class="sim-grid">
    <div class="sim-card"><h3>仰角 / 俯角</h3><p>都从水平线量起；两水平线平行时，俯角等于仰角。</p></div>
    <div class="sim-card"><h3>坡度 / 坡角</h3><p>坡度 i＝铅直高度/水平宽度＝tan α；坡度是比，坡角是角。</p></div>
    <div class="sim-card"><h3>方位角</h3><p>从正北或正南起量；北偏东 30° 的东分量用 sin，北分量用 cos。</p></div>
  </div>
  <div class="sim-tip">易错：先画水平线再标角；先判断斜边再选关系；最后检查单位、眼高和答案是否合理。</div>
</section>
"""

TEACH = r"""
<div class="teach-only">
  <h3>教师备注</h3>
  <p>三张图都不要直接给公式。先让学生指：哪条是水平线、哪条是铅直线、角从哪条线量起。指对了，三角比自然选对。</p>
  <p>坡度是最容易混的：让学生比较“3∶4 的坡”和“36.9° 的坡角”，再说“i＝tan α”；不要用“坡度 30°”这种说法。</p>
  <p>长春落点：2021 年第 5 题、2022 年选择题、2023 年彩旗绳、2024 年第 6 题、2025 年第 5 题，都是“实际情境 + 一个直角三角形 + 选对边比”。本页的仰角、坡度、方位角三张图就是这些题的原型。</p>
</div>
"""

QUIZ = [
    ("在 A 处测得楼顶 B 的仰角为 30°，A 到楼底的距离为 30 m，则楼高为（　）", ["10 m", "10√3 m", "15 m", "30√3 m"], 1,
     "tan 30°＝楼高/30，所以楼高＝30×√3/3＝10√3 m。"),
    ("斜坡的坡度 i＝3∶4，水平宽度为 4 m，则铅直高度为（　）", ["3 m", "4 m", "5 m", "3/4 m"], 0,
     "坡度＝铅直高度/水平宽度，所以铅直高度＝4×3/4＝3 m。"),
    ("坡度 i＝1 时，坡角等于（　）", ["30°", "45°", "60°", "90°"], 1,
     "tan α＝1，所以 α＝45°。"),
    ("一艘船在 A 处，灯塔 B 在北偏东 30° 方向，AB＝20 海里，则 B 在 A 的正东方向的距离为（　）", ["10 海里", "10√3 海里", "20 海里", "20√3 海里"], 0,
     "东分量＝AB·sin 30°＝20×1/2＝10 海里。"),
    ("从楼顶看地面一点，俯角为 30°；从地面同一点看楼顶，仰角为（　）", ["30°", "60°", "45°", "150°"], 0,
     "两条水平线平行，俯角与仰角是内错角，相等。"),
]

SCRIPT = r"""
(function () {
  "use strict";
  var S = window.SIM;

  var elev = document.getElementById("elevStage");
  (function drawElev() {
    var g = S.el("g", {}, elev);
    var A = [90, 330], C = [570, 330], B = [570, 52.9], H = [90, 52.9];
    S.seg(g, [50, 330], [620, 330], "sim-ground");
    S.tri(g, [A, B, C], "sim-tri--soft");
    S.seg(g, B, H, "sim-height");
    S.right(g, C, A, B, 14);
    S.arc(g, A, B, C, 44, "30°");
    S.arc(g, B, H, A, 44, "30°");
    S.txt(g, A[0] - 14, A[1] + 22, "A", "sim-vertex", "end");
    S.txt(g, B[0] + 12, B[1] - 6, "B", "sim-vertex", "start");
    S.txt(g, C[0] + 4, C[1] + 22, "C", "sim-vertex", "start");
    S.side(g, A, C, "30 m", "sim-side--big", 20);
    S.side(g, B, C, "h", "sim-side--big", -16);
  })();

  var slope = document.getElementById("slopeStage");
  (function drawSlope() {
    var g = S.el("g", {}, slope);
    var A1 = [70, 330], B1 = [310, 330], C1 = [310, 150];
    var A2 = [400, 330], B2 = [580, 330], C2 = [580, 150];
    S.seg(g, [40, 330], [640, 330], "sim-ground");
    S.tri(g, [A1, C1, B1], "sim-tri--soft");
    S.tri(g, [A2, C2, B2], "sim-tri--ghost");
    S.right(g, B1, A1, C1, 14);
    S.right(g, B2, A2, C2, 14);
    S.arc(g, A1, C1, B1, 38, "α");
    S.arc(g, A2, C2, B2, 38, "45°");
    S.txt(g, A1[0] - 12, A1[1] + 20, "A", "sim-vertex", "end");
    S.txt(g, B1[0] + 4, B1[1] + 20, "B", "sim-vertex", "start");
    S.txt(g, C1[0] + 4, C1[1] - 8, "C", "sim-vertex", "start");
    S.txt(g, A2[0] - 12, A2[1] + 20, "A′", "sim-vertex", "end");
    S.txt(g, B2[0] + 4, B2[1] + 20, "B′", "sim-vertex", "start");
    S.txt(g, C2[0] + 4, C2[1] - 8, "C′", "sim-vertex", "start");
    S.side(g, B1, C1, "3", "sim-side--big", -14);
    S.side(g, A1, B1, "4", "sim-side--big", 18);
    S.side(g, B2, C2, "3", "sim-side--big", -14);
    S.side(g, A2, B2, "3", "sim-side--big", 18);
    S.txt(g, 190, 372, "坡度 3∶4", "sim-side--big");
    S.txt(g, 490, 372, "坡度 1∶1", "sim-side--big");
  })();

  var bearing = document.getElementById("bearingStage");
  (function drawBearing() {
    var g = S.el("g", {}, bearing);
    var A = [170, 340], N = [170, 70], E = [400, 340];
    var B = [270, 166.8], F = [270, 340];
    S.seg(g, A, N, "sim-seg--brand");
    S.seg(g, A, E, "sim-seg--dash");
    S.seg(g, A, B, "sim-seg--brand");
    S.seg(g, A, F, "sim-seg--dash");
    S.seg(g, F, B, "sim-seg--dash");
    S.right(g, F, A, B, 12);
    S.arc(g, A, N, B, 48, "30°");
    S.txt(g, A[0] - 8, A[1] - 6, "A", "sim-vertex", "end");
    S.txt(g, N[0] - 4, N[1] - 10, "N", "sim-vertex", "end");
    S.txt(g, E[0] + 8, E[1] + 4, "E", "sim-vertex", "start");
    S.txt(g, B[0] + 10, B[1] - 4, "B", "sim-vertex", "start");
    S.txt(g, A[0] - 18, A[1] - 260, "北", "sim-side--big");
    S.txt(g, 310, 355, "东", "sim-side--big");
    S.txt(g, 285, 230, "北偏东 30°", "sim-side--big", "start");
    S.side(g, A, F, "10 海里", "sim-side--big", 18);
  })();

  S.steps("appSteps", "appNext", "appCount");
})();
"""
