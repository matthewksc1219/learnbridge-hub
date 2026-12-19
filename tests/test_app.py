#!/usr/bin/env python3
"""學伴橋 LearnBridge Hub 自動測試：靜態檢查 + 三語完整性 + 私隱界線。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
fails = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


# 六個 App 齊全
for app in ["cangjie", "history", "mall", "bible", "clock", "numbers"]:
    check(f"app:{app}", f'id:"{app}"' in html)

# 三語字典 key 對齊
def keys_of(lang):
    start = html.index(f'"{lang}":{{')
    end = html.index("\n};", start) if lang == "en" else html.index("},\n", start)
    return set(re.findall(r'(?:^|[,{])(\w+):"', html[start:end]))

base = keys_of("zh-Hant")
check("i18n:zh-Hant non-empty", len(base) > 80)
check("i18n:zh-Hans parity", keys_of("zh-Hans") == base)
check("i18n:en parity", keys_of("en") == base)

# data-i18n 全部有對應 key
used = set(re.findall(r'data-i18n="(\w+)"', html))
check("i18n:all used keys exist", used <= base)

# 私隱／廣告界線
check("no ads code", not re.search(r"adsense|googlesyndication|doubleclick", html, re.I))
check("no analytics", not re.search(r"google-analytics|gtag\(|mixpanel|hotjar", html, re.I))
check("no external script/link", not re.search(r'<script[^>]+src="http|<link[^>]+href="http', html))
check("localStorage state", "lb_state_v1" in html)
check("keys excluded note", "剔除" in html and "sessionStorage" in html)
check("anonymous preview", "aiPreview" in html and "aggregate()" in html)
check("5 agent slots", "[0,1,2,3,4]" in html)
for preset in ["ollama", "lmstudio", "jan", "gpt4all", "llamacpp", "groq", "openrouter"]:
    check(f"agent:{preset}", f'id:"{preset}"' in html)
check("local analysis", "localAnalysis" in html)
check("no ranking copy", "唔排名" in html)
check("stars only up", "只升不跌" in html or "只加唔減" in html)
check("multi-class", all(x in html for x in ["classSel","addClassBtn","archiveClassBtn","migrateRoot","activeClassId"]))
check("progress import format", all(x in html for x in ["learnbridge-progress","parseProgressPayload","previewProgressImport","applyProgressImport","progressExportPayload"]))
check("import never decreases", "Math.max(p.stars,r.stars)" in html and "Math.max(p.mastery,r.mastery)" in html)
check("weekly report", "reportText" in html and "HOME_TIPS" in html)
check("assign flow", "createAssign" in html and "renderAssignments" in html)
check("dual mode", 'body.simple .adv-only' in html)
check("a11y controls", all(x in html for x in ["contrastChk", "motionChk", "fontSel", "aria-selected"]))
check("csp meta", "Content-Security-Policy" in html)
check("pwa manifest link", "manifest.webmanifest" in html)
check("offline honest", "首次開啟需要網絡" in html)

# 檔案齊全
for f in ["manifest.webmanifest", "sw.js", "icon.svg", "icon-192.png", "icon-512.png",
          "README.md", "docs/product-comparison.md", "docs/platform-and-privacy.md", "docs/user-guide.md",
          "docs/progress-format.md", "docs/learnbridge-progress.schema.json", "samples/learnbridge-progress-sample.json"]:
    check(f"file:{f}", (ROOT / f).exists())

man = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
sample = json.loads((ROOT / "samples/learnbridge-progress-sample.json").read_text(encoding="utf-8"))
check("sample covers six apps", {r["app"] for r in sample["records"]} == {"cangjie","history","mall","bible","clock","numbers"})
schema = json.loads((ROOT / "docs/learnbridge-progress.schema.json").read_text(encoding="utf-8"))
check("schema title", "LearnBridge" in schema["title"])
check("manifest name", "LearnBridge" in man["name"])
check("manifest standalone", man["display"] == "standalone")

# 密鑰掃描（唔好夾帶真 Key）
check("no secret-like strings", not re.search(r"sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}", html))

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
