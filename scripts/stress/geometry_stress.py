# -*- coding: utf-8 -*-
"""几何页压力检查：对每页批量取极端参数、切换、重置、连续拖动，
断言所有 SVG 坐标与读数都是有限数、落在 viewBox 内，且元素数量不增长。

运行：
    python scripts/stress/geometry_stress.py
    python scripts/stress/geometry_stress.py models/8a/14/14.1.html

依赖：本机 Edge；脚本会自行启动临时 HTTP 服务，不需要手动开 8080。
"""

import glob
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
RUNNER = "scripts/stress/geometry_stress.html"


def edge_path():
    for p in [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(p):
            return p
    raise SystemExit("找不到 Edge，无法运行压力检查")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def start_server():
    os.chdir(ROOT)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, httpd.server_address[1]


def run_page(edge, port, rel):
    url = "http://127.0.0.1:%d/%s?p=%s" % (port, RUNNER, rel.replace("\\", "/"))
    prof = tempfile.mkdtemp(prefix="edge_stress_")
    cmd = [
        edge, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--user-data-dir=" + prof, "--virtual-time-budget=20000",
        "--dump-dom", url,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    dom = r.stdout or ""
    m = re.search(r'<pre id="result">(.*?)</pre>', dom, re.S)
    if not m:
        return {"failures": ["没有拿到检查结果（页面可能未加载完成）"], "steps": 0}
    raw = html.unescape(m.group(1)).strip()
    try:
        return json.loads(raw)
    except Exception as exc:
        return {"failures": ["结果不是合法 JSON：%s；原文：%s" % (exc, raw[:300])], "steps": 0}


def main():
    if len(sys.argv) > 1:
        pages = sys.argv[1:]
    else:
        pages = sorted(glob.glob(os.path.join(ROOT, "models", "8a", "15", "*.html")))
        pages = [os.path.relpath(p, ROOT).replace("\\", "/") for p in pages]
    edge = edge_path()
    httpd, port = start_server()
    ok_all = True
    try:
        for rel in pages:
            name = os.path.basename(rel)
            data = run_page(edge, port, rel)
            fails = data.get("failures") or []
            initial = data.get("initial") or {}
            final = (data.get("counts") or {}).get("final") or {}
            growth = []
            for k, v in initial.items():
                if final.get(k) not in (None, v):
                    growth.append("%s: %d → %d" % (k, v, final[k]))
            if growth:
                fails.append("SVG 元素数量增长（疑似残留）：" + "; ".join(growth))
            if fails:
                ok_all = False
                print("FAIL", name, "（%d 步）" % data.get("steps", 0))
                for f in fails:
                    print("   -", f)
            else:
                print("PASS", name, "（%d 步，%d 个 svg）" % (data.get("steps", 0), len(initial)))
    finally:
        httpd.shutdown()
    print()
    print("全部通过" if ok_all else "存在失败")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
