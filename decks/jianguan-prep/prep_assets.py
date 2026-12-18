#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""準備「健管前準備」簡報素材：原 pptx 的產品／照片／圖示 → webp(HTML) + png/jpg(PPTX)，並複製小妖圖。"""
import pathlib
import shutil

from PIL import Image

SRC = pathlib.Path("/data/tmp/jg-prep/src/ppt/media")
YAO = pathlib.Path("/data/Hermes/border/work/projects/class-deck/decks/huyao-neizang/assets/img")
OUT = pathlib.Path("/data/Hermes/border/work/projects/class-deck/decks/jianguan-prep/assets/img")
OUTP = OUT.parent / "imgp"
OUT.mkdir(parents=True, exist_ok=True)
OUTP.mkdir(parents=True, exist_ok=True)

# 名稱 → (來源檔, 最長邊)
ASSETS = {
    # 產品
    "prod-protein": ("image2.png", 420),     # 優質蛋白素（家庭號）
    "prod-probiotic": ("image1.png", 420),   # 長效複合益生菌
    "prod-fiber": ("image6.png", 420),       # 纖維嚼片
    "prod-lecithin": ("image3.png", 420),    # 蜂蜜卵磷脂粉
    "prod-omega3": ("image4.png", 420),      # 三倍強效魚油
    "prod-greentea": ("image5.png", 420),    # 綠茶素
    "prod-bvit": ("image7.png", 420),        # 雙效B群
    "prod-vitc": ("image8.png", 420),        # 強效C
    "prod-calmag": ("image9.png", 420),      # 加美D鈣片
    "prod-doublex": ("image12.png", 420),    # doubleX
    "prod-shaker": ("image11.png", 420),     # 搖搖杯
    # 組合
    "combo-beauty": ("image14.jpeg", 520),   # 亮顏活力組合（日／夜兩包）
    # 照片
    "photo-gear": ("image17.png", 900),      # 水壺／搖搖杯／料理秤
    "photo-waist": ("image18.png", 760),     # 量腰圍
    "photo-shape-f": ("image19.jpeg", 900),  # 女 3 視角示範
    "photo-shape-m": ("image20.png", 900),   # 男 3 視角示範
    "photo-food-scale": ("image22.jpeg", 900),  # 秤上的餐
    "photo-food-meal": ("image23.jpeg", 900),   # 分格餐盒＋搖搖杯
    # 圖示
    "icon-camera": ("image21.png", 360),     # 手機拍照
    "ic-sugar": ("image25.png", 220),        # 少醣（根莖雜糧）
    "ic-carb": ("image24.png", 220),         # 少碳水（麵飯）
    "ic-sweet": ("image26.png", 220),        # 無糖（可樂糖果蜂蜜）
    "ic-beer": ("image27.png", 220),         # 無酒
    "ic-tea": ("image28.png", 220),          # 無茶
    "ic-coffee": ("image29.png", 220),       # 無咖啡
    "ic-oil": ("image30.png", 220),          # 少油
    "ic-salt": ("image31.png", 220),         # 少鹽
}

for name, (fn, maxside) in ASSETS.items():
    im = Image.open(SRC / fn)
    if name.endswith("ic-sugar") or name.startswith("ic-") or name in ("icon-camera", "prod-shaker"):
        im = im.convert("RGBA")
    else:
        im = im.convert("RGB")
    im.thumbnail((maxside, maxside), Image.LANCZOS)
    p_webp = OUT / f"{name}.webp"
    if im.mode == "RGBA":
        im.save(p_webp, quality=86, method=5)
        im.save(OUTP / f"{name}.png", optimize=True)
    else:
        im.save(p_webp, quality=84, method=5)
        im.save(OUTP / f"{name}.jpg", quality=88)
    print(f"{name:18s} {im.size}  webp {p_webp.stat().st_size//1024}KB")

# 小妖 12 動作
for f in sorted(YAO.glob("yao-*.webp")):
    shutil.copy2(f, OUT / f.name)
    Image.open(f).save(OUTP / (f.stem + ".png"))
print("小妖:", len(list(YAO.glob('yao-*.webp'))), "張已複製")
