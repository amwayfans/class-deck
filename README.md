# 教室簡報（class-deck）

內部分享用的單檔網頁簡報。與靈犀週拾、健管網站完全分離：不同 repo、不同網址、互不連結。

## 網址規則

```
首頁            https://amwayfans.github.io/class-deck/
單一簡報        https://amwayfans.github.io/class-deck/decks/<slug>/
```

## 新增一份簡報（同主題可重複使用）

1. 在 `decks/<slug>/` 建立資料夾（slug 用小寫英文，例：`xinxi-share`）
2. 放入 `index.html` 與 `assets/`（字型、motion.min.js）
3. 在根目錄 `index.html` 的「可用簡報」清單加一個 `<li>`
4. commit + push，GitHub Pages 約 1 分鐘後生效

## 簡報必備條件（做過才知道的坑）

- **自帶字型**：`assets/fonts/*.woff2` 是繁體字面（Noto CJK TC）子集，教室電腦斷網也不會掉字。
  字型用 `make_webfonts.py` 重新產生（改過內容就要重跑，否則新字沒有字形）。
- **`<meta name="robots" content="noindex">`**：內部分享不進搜尋引擎。
- **單頁備忘稿 3–5 條**：配合 `P` 演講者模式的節奏。
- 依賴只有 `assets/motion.min.js`（本地），不要引入 CDN。

## 現場操作

`F11` 全螢幕、`← →` 翻頁、`ESC` 總覽、`P` 演講者模式（另開觀眾屏）。

## 授權注意

簡報模板來自 `op7418/guizang-ppt-skill`（**AGPL-3.0**）。本 repo 只作為內部使用，
不重製其技能內容、不對外散布模板本身；若未來要公開散布，需先處理 AGPL 的散布義務。
