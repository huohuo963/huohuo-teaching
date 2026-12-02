# -*- coding: utf-8 -*-
"""第 17 章解析式断言：复用第 16 章的检查器（它同时覆盖 16、17 两章）。"""

import os
import runpy

runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch16", "geo_check.py"), run_name="__main__")
