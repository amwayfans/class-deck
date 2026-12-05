#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把網頁簡報的繁體中文字型做成自帶子集（woff2），讓課堂電腦斷網也能正確顯示。

為什麼要做：
  1. 模板原本抓 Google Fonts 的 Noto Serif SC／Noto Sans SC（簡體字形），
     台灣觀眾看繁體會遇到「為、過、骨」等字的字形不對。
  2. 教室音控台若連不到 Google Fonts，中文會掉回系統字，版面走位。

做法：抽出頁面用到的所有字元 → 從系統的 Noto CJK TC 取字形 → 子集化成 woff2 → 內嵌 @font-face。
"""
import pathlib
import re
import subprocess
import sys

from fontTools.ttLib import TTCollection

WEB = pathlib.Path("/data/Hermes/border/work/decks/xinxi-share/web")
HTML = WEB / "index.html"
FONT_DIR = WEB / "assets" / "fonts"
FONT_DIR.mkdir(parents=True, exist_ok=True)

html = HTML.read_text(encoding="utf-8")

# 1) 收集所有會顯示出來的字（含模板的簡體 UI 字串，它們也要有字形）
text = re.sub(r"<script[^>]*>.*?</script>", " ", html, flags=re.S)
text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S)
text = re.sub(r"<[^>]+>", " ", text)
chars = sorted({c for c in text if not c.isspace()})
print(f"頁面相異字元: {len(chars)}（含標點與英數）")
textfile = WEB / "glyphs.txt"
textfile.write_text("".join(chars), encoding="utf-8")

# 2) 找出 TTC 裡 TC 字面的索引
def tc_face(path, family_hint):
    coll = TTCollection(str(path))
    for i, font in enumerate(coll.fonts):
        names = {rec.toUnicode() for rec in font["name"].names if rec.nameID in (1, 4, 16)}
        hit = [n for n in names if family_hint in n]
        if hit:
            return i, hit[0]
    raise SystemExit(f"找不到 {family_hint} 於 {path}")

SERIF_TTC = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
SERIF_TTC_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS_TTC = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SANS_TTC_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

jobs = [
    (SERIF_TTC, "Noto Serif CJK TC", "serif-tc-400", 400),
    (SERIF_TTC_B, "Noto Serif CJK TC", "serif-tc-700", 700),
    (SANS_TTC, "Noto Sans CJK TC", "sans-tc-400", 400),
    (SANS_TTC_B, "Noto Sans CJK TC", "sans-tc-700", 700),
]

faces = []
for ttc, hint, slug, weight in jobs:
    idx, facename = tc_face(ttc, hint)
    out = FONT_DIR / f"{slug}.woff2"
    cmd = [
        sys.executable, "-m", "fontTools.subset", ttc,
        f"--font-number={idx}",
        f"--text-file={textfile}",
        f"--output-file={out}",
        "--flavor=woff2",
        "--layout-features=*",
        "--no-hinting",
        "--desubroutinize",
        "--drop-tables+=DSIG",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"✗ {slug}: {r.stderr[-300:]}")
        continue
    size = out.stat().st_size
    print(f"✓ {slug:14s} ← face[{idx}] {facename[:28]:28s} {size/1024:6.1f} KB")
    faces.append((slug, weight, out.name))

# 3) 產生 @font-face CSS
css = ["\n/* ── 自帶繁體字型（子集化，斷網可用）── */"]
for slug, weight, fname in faces:
    fam = "Noto Serif CJK TC" if slug.startswith("serif") else "Noto Sans CJK TC"
    css.append(
        f"@font-face{{font-family:'{fam}';font-weight:{weight};font-style:normal;"
        f"font-display:swap;src:url('assets/fonts/{fname}') format('woff2');}}"
    )
# 把 TC 字型插到現有字型堆疊最前面
css.append(":root{--font-serif-zh:'Noto Serif CJK TC','Noto Serif SC','Source Han Serif TC',serif;"
           "--font-sans:'Noto Sans CJK TC','Noto Sans SC',Inter,sans-serif;}")
css_block = "\n".join(css)

marker = "</style>"
assert marker in html
html = html.replace(marker, css_block + "\n" + marker, 1)
HTML.write_text(html, encoding="utf-8")

total = sum(f[2] and (FONT_DIR / f[2]).stat().st_size for f in faces)
print(f"\n字型合計: {total/1024:.0f} KB｜已注入 @font-face 並改寫 :root 字型堆疊")
print("輸出目錄:", FONT_DIR)
