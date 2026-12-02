# -*- coding: utf-8 -*-
"""第十九章共享：根号排版、平方因数、最简二次根式与状态徽章。"""

RAD_CSS = r"""
  /* —— 第 19 章：根号、平方因数卡、对比面板 —— */
  /* 根号不用 border-top：移动端 WebView 上 inline-flex 子项的分数宽度边框
     可能被裁掉。改用 .body::before 绝对定位的实线，长度自动跟随被开方数。 */
  .rad { display: inline-flex; align-items: flex-start; white-space: nowrap; font-family: var(--serif); font-weight: 600; }
  .rad .sym { font-size: 1.08em; line-height: 1; }
  .rad .body { position: relative; padding: max(2px, .1em) 3px 0; margin-left: -1px; line-height: 1.18; }
  .rad .body::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: max(1.5px, .055em); background: currentColor; border-radius: 1px; }
  .radbig { font-size: 38px; }
  .radmid { font-size: 26px; }
  .radsm { font-size: 20px; }
  .raddisplay { margin-top: 12px; padding: 18px 14px; text-align: center; border: 1px dashed var(--ochre); border-radius: 12px; background: #fffdf8; font-family: var(--serif); font-size: 32px; line-height: 1.7; }
  .raddisplay small { display: block; margin-top: 6px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }
  /* SVG <text> 里不能放 HTML 根号，图形上方的公式改用 HTML 标题，交给 R.deco 画横线。 */
  .stagetitle { margin: 4px 0 -2px; text-align: center; font-family: var(--serif); font-size: 32px; font-weight: 600; color: var(--ink); }
  .stagetitle--sm { font-size: 14px; font-weight: 400; color: var(--ink3); }
  .factorpad { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; margin-top: 12px; }
  .factorcard { padding: 10px 16px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 22px; cursor: pointer; min-height: 46px; }
  .factorcard:hover { border-color: var(--ochre); }
  .factorcard.is-used { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .factorcard.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .compare { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
  .panel { padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .panel h3 { margin: 0 0 8px; font-family: var(--serif); font-size: 18px; }
  .panel .big { padding: 12px 4px; text-align: center; font-family: var(--serif); font-size: 26px; }
  .panel .big.is-bad { color: var(--err); }
  .panel .sub { font-size: 13px; color: var(--ink2); text-align: center; }
  .stepbadge { display: inline-block; margin-top: 10px; padding: 7px 12px; border-radius: 999px; background: #fbf5e8; color: var(--brand-deep); font-size: 13.5px; }
  .stepbadge.is-bad { background: #fbeee9; color: var(--err); }
  .stepbadge.is-ok { background: #f0f4ea; color: var(--ok); }
  /* 基础样式里 .readout span 被设成 block，会把根号拆成上下两行；这里恢复成一行。 */
  .readout .rad { display: inline-flex; }
  @media (max-width: 760px) {
    .compare { grid-template-columns: 1fr; }
    .raddisplay { font-size: 25px; }
    .factorcard { font-size: 19px; }
  }
"""

RAD_JS = r"""
(function () {
  "use strict";
  var R = window.R = {};
  R.hasSquare = function (n) {
    if (n < 4) return false;
    for (var k = 2; k * k <= n; k++) {
      if (n % (k * k) === 0) return true;
    }
    return false;
  };
  R.largestSquare = function (n) {
    var best = 1;
    for (var k = 2; k * k <= n; k++) {
      if (n % (k * k) === 0) best = k * k;
    }
    return best;
  };
  R.simplify = function (n) {
    var sq = R.largestSquare(n);
    return { out: Math.sqrt(sq), rem: n / sq };
  };
  R.rad = function (n, cls) {
    return '<span class="rad ' + (cls || "") + '"><span class="sym">√</span><span class="body">' + n + "</span></span>";
  };
  R.term = function (out, rem, cls) {
    if (rem === 1) return String(out);
    return (out === 1 ? "" : out) + R.rad(rem, cls);
  };

  /* 把正文、读数、变形链里的普通 "√…" 文本换成带横线的根号。
     只处理文本节点，不碰已有 .rad，避免重复包裹。 */
  function radNode(text) {
    var frag = document.createDocumentFragment();
    var pos = 0, i = text.indexOf("√");
    while (i >= 0) {
      if (i > pos) frag.appendChild(document.createTextNode(text.slice(pos, i)));
      var j = i + 1, inner = "", k;
      if (text.charAt(j) === "(") {
        var depth = 0;
        for (k = j; k < text.length; k++) {
          var ch = text.charAt(k);
          if (ch === "(") depth++;
          else if (ch === ")") { depth--; if (depth === 0) break; }
        }
        if (k < text.length) { inner = text.slice(j + 1, k); j = k + 1; }
        else { inner = text.slice(j + 1); j = text.length; }
      } else {
        var m = text.slice(j).match(/^[0-9]+|^[A-Za-z][0-9A-Za-z²³]*|^[²³]/);
        if (m) { inner = m[0]; j += inner.length; }
      }
      if (!inner) {
        frag.appendChild(document.createTextNode("√"));
        pos = i + 1;
        i = text.indexOf("√", pos);
        continue;
      }
      var span = document.createElement("span");
      span.className = "rad radinl";
      span.innerHTML = '<span class="sym">√</span><span class="body"></span>';
      span.querySelector(".body").textContent = inner;
      frag.appendChild(span);
      pos = j;
      i = text.indexOf("√", pos);
    }
    if (pos < text.length) frag.appendChild(document.createTextNode(text.slice(pos)));
    return frag;
  }
  R.deco = function (root) {
    if (!root || !document.createTreeWalker) return;
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false);
    var list = [], n;
    while ((n = walker.nextNode())) {
      if (n.nodeValue.indexOf("√") < 0) continue;
      var p = n.parentNode, skip = false;
      for (; p && p.nodeType === 1; p = p.parentNode) {
        var tag = p.tagName;
        if (tag === "SCRIPT" || tag === "STYLE" || tag === "TEXTAREA" || tag === "svg" || p.ownerSVGElement) { skip = true; break; }
        if (p.classList && p.classList.contains("rad")) { skip = true; break; }
      }
      if (!skip) list.push(n);
    }
    for (var i = 0; i < list.length; i++) {
      if (list[i].parentNode) list[i].parentNode.replaceChild(radNode(list[i].nodeValue), list[i]);
    }
  };
  function start() {
    R.deco(document.body);
    if (!window.MutationObserver) return;
    var pending = false;
    new MutationObserver(function () {
      if (pending) return;
      pending = true;
      setTimeout(function () { pending = false; R.deco(document.body); }, 0);
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
  }
  if (document.body) start();
})();
"""
