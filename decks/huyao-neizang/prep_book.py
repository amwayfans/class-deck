#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把書封照片去背、裁切、放大成 assets/img/book.webp。

來源：使用者提供的手機翻拍書封（白背景、四周留白、書本微微傾斜）。
作法：
  ① 只看「連通到畫面邊界」的近白像素才算背景（flood fill），
     這樣書封自己的白色封面不會被吃掉。
  ② 依剩下的像素求 bbox 裁切，去掉四周白邊。
  ③ alpha 邊緣 0.6px 柔化，避免硬鋸齒。
  ④ Lanczos 放大 1.75 倍（609×813），投影時不吃力。

用法：python3 prep_book.py <來源圖片>
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

WHITE = 236   # 三通道都 >= 此值視為近白
SCALE = 1.75


def matte(src: Path) -> Image.Image:
    rgb = Image.open(src).convert("RGB")
    a = np.array(rgb).astype(np.int16)
    h, w, _ = a.shape
    near_white = (a[:, :, 0] >= WHITE) & (a[:, :, 1] >= WHITE) & (a[:, :, 2] >= WHITE)

    bg = np.zeros((h, w), bool)
    dq: deque = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not bg[ny, nx]:
                bg[ny, nx] = True; dq.append((ny, nx))

    keep = ~bg
    ys, xs = np.where(keep)
    x0, x1 = max(0, xs.min() - 1), min(w - 1, xs.max() + 1)
    y0, y1 = max(0, ys.min() - 1), min(h - 1, ys.max() + 1)
    sub = np.array(rgb)[y0:y1 + 1, x0:x1 + 1]
    alpha = Image.fromarray((keep[y0:y1 + 1, x0:x1 + 1] * 255).astype(np.uint8), "L")
    alpha = alpha.filter(ImageFilter.GaussianBlur(0.6))
    return Image.merge("RGBA", (*Image.fromarray(sub, "RGB").split(), alpha))


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    out = Path(__file__).parent / "assets/img/book.webp"
    img = matte(Path(sys.argv[1]))
    big = img.resize((int(img.width * SCALE), int(img.height * SCALE)), Image.LANCZOS)
    big.save(out, "WEBP", quality=92, method=6)
    op = (np.array(big)[:, :, 3] > 250).mean() * 100
    print(f"裁切 {img.size} → 放大 {big.size}｜{out}（{out.stat().st_size // 1024} KB，"
          f"不透明像素 {op:.1f}%）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
