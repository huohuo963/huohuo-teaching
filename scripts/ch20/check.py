# -*- coding: utf-8 -*-
"""第 20 章静态检查：复用第 16 章检查器（已把 8a 16/17/18 与 8b 19/20 一起纳入）。"""

import os
import runpy

runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch16", "check.py"), run_name="__main__")
