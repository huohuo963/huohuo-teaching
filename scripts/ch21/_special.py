# -*- coding: utf-8 -*-
"""21.3 特殊平行四边形共用：直角标记。"""

SP_JS = r"""
(function () {
  "use strict";
  var Q = window.Q;
  /* 直角标记：顶点 V，两边分别指向 P、R */
  Q.rightAt = function (parent, V, P, R, s, color) {
    var U = G.unit(G.sub(P, V)), W = G.unit(G.sub(R, V));
    return C6.svg("path", {
      d: G.rightMark(V, U, W, s || 11),
      fill: "none", stroke: color || "#83401a", "stroke-width": 1.8
    }, parent);
  };
})();
"""
