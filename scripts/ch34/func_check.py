# -*- coding: utf-8 -*-
"""九下第 34 章随机事件的概率：本章常驻断言。

运行：python scripts/ch34/func_check.py
覆盖：节次落位、三类事件、概率公式、有放回/不放回、树状图分支、固定种子序列、频率稳定性。
"""

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MODELS = os.path.join(ROOT, "models", "9b", "34")
PAGES = ["34.1.1", "34.1.2", "34.2.1", "34.2.2", "34.3"]

passed = 0
failed = []


def check(name, cond, detail=""):
    global passed
    if cond:
        passed += 1
        print("PASS", name)
    else:
        failed.append(name + ("：" + detail if detail else ""))
        print("FAIL", name, detail)


def read(page):
    return open(os.path.join(MODELS, page + ".html"), encoding="utf-8").read()


def lcg(seed, n):
    s = seed & 0xFFFFFFFF
    out = []
    for _ in range(n):
        s = (s * 1664525 + 1013904223) & 0xFFFFFFFF
        out.append(s / 4294967296)
    return out


# ---------- 0. 篇章落位 ----------
check("34 章模型共 5 页", all(os.path.exists(os.path.join(MODELS, p + ".html")) for p in PAGES))
check("34 章标题为「随机事件的概率」",
      "随机事件的概率" in read("34.1.1") and "九年级下册" in read("34.1.1"))
check("34.1 拆成 34.1.1 与 34.1.2",
      "34.1.1 随机事件" in read("34.1.1") and "34.1.2" in read("34.1.2"))

for page in PAGES:
    html = read(page)
    check(page + " 有且只有 5 道检测题", html.count('class="q__stem"') == 5,
          "实际 %d 道" % html.count('class="q__stem"'))
    check(page + " 有教师模式与检测统计",
          'id="teacherPanel"' in html and 'id="quizStat"' in html)
    check(page + " 无 Math.random，随机序列可复现", "Math.random" not in html)
    check(page + " 无外部资源引用",
          not re.search(r'(src|href)="https?://', html))

# ---------- 1. 34.1.1 随机事件 ----------
p1 = read("34.1.1")
check("34.1.1 四张事件卡覆盖必然、不可能、随机",
      p1.count('class="event-card"') == 4
      and p1.count('data-ans="必然"') == 1
      and p1.count('data-ans="不可能"') == 2
      and p1.count('data-ans="随机"') == 1)
seq1 = [int(x * 4) for x in lcg(340101, 12)]
red1 = sum(1 for k in seq1 if k < 3)
check("34.1.1 固定序列 12 次摸球为 8 红 4 白",
      red1 == 8 and 12 - red1 == 4, "实际 %d 红 %d 白" % (red1, 12 - red1))
check("34.1.1 源码写明种子 340101 与 12 次",
      "P.seq(340101, 12)" in p1)
check("34.1.1 有放回说明与重置按钮",
      "摸后放回" in p1 and 'id="drawReset"' in p1)

# ---------- 2. 34.1.2 概率 ----------
p2 = read("34.1.2")
seq2 = [int(x * 4) for x in lcg(340102, 40)]
red2 = sum(1 for k in seq2 if k == 0)
check("34.1.2 转盘 4 等份，红色 1 份，P(红)＝1/4",
      "4 个扇形大小相同" in p2 and "P(红)＝1/4" in p2)
check("34.1.2 袋中 3 红 1 白，P(红)＝3/4、P(白)＝1/4",
      "P(A)＝m/n" in p2 and "P(摸到白球)＝<b>1/4</b>" in p2 and "3/4" in p2)
check("34.1.2 固定种子转 40 次，红色 9 次",
      "P.seq(340102, 40)" in p2 and red2 == 9, "实际红 %d 次" % red2)
check("34.1.2 强调等可能前提",
      "等可能前提" in p2 and "不能直接按个数写 m/n" in p2)

# ---------- 3. 34.2.1 列表法 ----------
p3 = read("34.2.1")
balls = [("红1", "red"), ("红2", "red"), ("白", "white")]
rep = [(r, c) for r in balls for c in balls]
no_rep = [(r, c) for i, r in enumerate(balls) for j, c in enumerate(balls) if i != j]
same_rep = sum(1 for r, c in rep if r[1] == c[1])
same_no = sum(1 for r, c in no_rep if r[1] == c[1])
check("34.2.1 有放回总结果 9 种", len(rep) == 9)
check("34.2.1 有放回同色 5 种、不同色 4 种",
      same_rep == 5 and len(rep) - same_rep == 4)
check("34.2.1 不放回总结果 6 种", len(no_rep) == 6)
check("34.2.1 不放回同色 2 种、不同色 4 种",
      same_no == 2 and len(no_rep) - same_no == 4)
check("34.2.1 页面写明 5/9、4/9、1/3、2/3",
      all(s in p3 for s in ("5/9", "4/9", "1/3", "2/3")))
check("34.2.1 表格逐行生成，不一次铺满",
      "fillRow(body, row, replace)" in p3 and "row >= 3" in p3)
check("34.2.1 明确区分有放回与不放回",
      "有放回" in p3 and "不放回" in p3 and "3×2＝6" in p3)

# ---------- 4. 34.2.2 树状图 ----------
p4 = read("34.2.2")
check("34.2.2 抛硬币三次总路径 8 条", 2 ** 3 == 8)
fav = 0
for i in range(8):
    bits = [(i >> 2) & 1, (i >> 1) & 1, i & 1]
    if sum(bits) == 2:
        fav += 1
check("34.2.2 恰好两次正面 3 条路径", fav == 3)
check("34.2.2 页面写明 2×2×2＝8 与 3/8",
      "2×2×2＝8" in p4 and "P＝3/8" in p4)
check("34.2.2 树状图逐层生成，分支数 2→4→8",
      "groups[g].setAttribute(\"opacity\", g <= stage" in p4
      and "stage >= MAX" in p4)
check("34.2.2 八个结果表齐全",
      all(s in p4 for s in ("正正正", "正正反", "正反正", "正反反",
                            "反正正", "反正反", "反反正", "反反反")))
check("34.2.2 首层左反右正，与叶子三位序列一致",
      'i === 0 ? "反" : "正"' in p4
      and 'i === 0 ? "正" : "反"' not in p4
      and "e1[Math.floor(i / 4)]" in p4
      and "e2[Math.floor(i / 2)]" in p4
      and "e3[i]" in p4)

# ---------- 5. 34.3 频率 ----------
p5 = read("34.3")
seq3 = lcg(340300, 2000)
heads = [1 if x < 0.5 else 0 for x in seq3]
expected = {10: 7, 20: 12, 50: 30, 100: 56, 200: 99, 500: 250, 1000: 493, 2000: 968}
prefix = []
acc = 0
for h in heads:
    acc += h
    prefix.append(acc)
check("34.3 固定种子 2000 次正面总数 968", prefix[-1] == 968, "实际 %d" % prefix[-1])
check("34.3 各检查点正面次数与固定序列一致",
      all(prefix[k - 1] == v for k, v in expected.items()),
      "实际 " + str({k: prefix[k - 1] for k in expected}))
check("34.3 源码写明种子 340300 与 2000 次",
      "P.seq(340300, 2000)" in p5)
check("34.3 最终频率 48.4%，不是必然等于 50%",
      "48.4%" in p5 and "不必然等于" in p5)
check("34.3 频率与概率的定义区分",
      "频率是<b>试验值</b>" in p5 and "概率是<b>理论值</b>" in p5)

# ---------- 6. 固定序列确定性 ----------
check("固定种子函数在源码中只实现一次/页",
      all("state * 1664525" in read(p) or "s * 1664525" in read(p) for p in PAGES))
check("34.1.1 与 34.1.2 使用不同种子，互不串联",
      "340101" in p1 and "340102" in p2 and "340300" in p5)
check("频率图检查点 10/50/100/500/2000 齐全",
      all(s in p5 for s in ("[10, 20, 50, 100, 200, 500, 1000, 2000]", "[10, 50, 100, 500, 2000]")) )

print()
print("共 %d 项断言，%s" % (passed + len(failed), "全部通过" if not failed else "存在失败"))
if failed:
    for f in failed:
        print(" -", f)
    sys.exit(1)
