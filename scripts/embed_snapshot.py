#!/usr/bin/env python3
"""把 api/data 快照同步进 index.html 的 window.RESEARCH_DATA，并检查 JSON 合法性。

用法：python scripts/embed_snapshot.py
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
data = json.load(open(os.path.join(ROOT, "api", "data"), encoding="utf-8"))
marker = "window.RESEARCH_DATA="
i = html.find(marker)
if i < 0: sys.exit("marker not found")
start = html.find("{", i)
depth = 0; j = start; in_str = False; esc = False
while j < len(html):
    c = html[j]
    if in_str:
        if esc: esc = False
        elif c == "\\": esc = True
        elif c == '"': in_str = False
    else:
        if c == '"': in_str = True
        elif c == "{": depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0: break
    j += 1
new = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html[:start] + new + html[j+1:])
print("embedded revision:", data.get("revision"), "verifiedAt:", data.get("verifiedAt"))
