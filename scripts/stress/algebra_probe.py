# -*- coding: utf-8 -*-
"""第 16/17 章交互探针：真实指针事件拖动手柄/点按钮，断言读数变化。

运行：python scripts/stress/algebra_probe.py
依赖：本机 Edge；脚本自行启动临时 HTTP 服务。
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RUNNER = "scripts/stress/algebra_probe.html"


def edge_path():
    for p in [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(p):
            return p
    raise SystemExit("找不到 Edge")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    os.chdir(ROOT)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    port = httpd.server_address[1]
    url = "http://127.0.0.1:%d/%s" % (port, RUNNER)
    if len(sys.argv) > 1:
        url += "?only=" + sys.argv[1]
    prof = tempfile.mkdtemp(prefix="edge_alg_")
    cmd = [
        edge_path(), "--headless=new", "--no-sandbox", "--disable-gpu",
        "--force-prefers-reduced-motion",
        "--hide-scrollbars", "--user-data-dir=" + prof,
        "--virtual-time-budget=30000", "--dump-dom",
        url,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    dom = r.stdout or ""
    m = re.search(r'<pre id="result">(.*?)</pre>', dom, re.S)
    if not m:
        print("FAIL 没有拿到结果")
        return 1
    raw = html.unescape(m.group(1)).strip()
    try:
        data = json.loads(raw)
    except Exception as exc:
        print("FAIL 结果不是 JSON：", exc, raw[:300])
        return 1

    ok = True
    for item in data.get("results", []):
        mark = "PASS" if item.get("ok") else "FAIL"
        if not item.get("ok"):
            ok = False
        print(mark, item.get("name"), "→", item.get("got"))
    if data.get("failures"):
        ok = False
        print()
        for f in data["failures"]:
            print(" -", f)
    print()
    print("交互探针全部通过" if ok else "交互探针存在失败")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
