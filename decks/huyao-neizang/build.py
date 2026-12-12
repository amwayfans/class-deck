#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重建 huyao-neizang 簡報（內臟脂肪・吃睡練）。

2026-12-11 改版重點（使用者指示）：
  ① 第 1 頁拿掉「書摘整理」標籤與「內容來源」一行
  ② 第 5 頁「全書框架」→「健管框架」
  ③ 刪除原第 21（界線）、22（來源）頁
  ④ 全站字級放大到投影可讀；文字只留關鍵字
  ⑤ 每一頁依內容加小妖插圖（原本 5 張 → 20 張）
  ⑥ 最後一頁放「我的健管成效」（使用者提供的前後對照卡）

用法：python3 build.py  → 產生 index.html（單檔、無建置依賴）
"""
import pathlib

OUT = pathlib.Path(__file__).parent / "index.html"

# ── 小妖動作對照（檔名在 assets/img/yao-<name>.webp）──
SLIDES = [
    dict(t="cover", h1="體重沒變，<br>褲腰帶卻越來越緊？",
         lead="吃 · 睡 · 練｜9 個不挨餓的日常習慣",
         img="cover.webp", note="封面"),

    dict(t="cards2", kicker="先確認", h1="你是不是這一種？",
         lead="四個徵兆，中兩個就值得往下看。", yao="yao-ask_think.webp",
         cards=[("體重沒什麼變", "數字正常，所以你不覺得有問題"),
                ("褲腰帶往外移", "同尺寸換了兩次還是緊"),
                ("照鏡子覺得厚重", "說不上哪裡不對，但體態變了"),
                ("飯後想睡、整天沉", "吃飽就睏，下午像泡在水裡")]),

    dict(t="book", kicker="參考架構", h1="這本書的核心",
         book="《輕鬆減掉內臟脂肪的吃法》栗原毅",
         meta="化學工業出版社　·　2025 年 5 月出版<br>ISBN 978-7-122-45051-7",
         img="book.webp",
         points=["<b>5:3:2</b> 飲食比例",
                 "<b>14 天</b>減掉內臟脂肪計劃",
                 "日本醫學博士 <b>30 年</b>研究，專為亞洲體質設計"],
         author="栗原毅，東京・日本橋栗原診所院長，<br>慶應義塾大學教授，醫學博士。",
         foot="書給的是比例，今天要給的是動作。"),

    dict(t="two", kicker="機制", h1="體重計量不到的東西",
         lead="脂肪有兩種：一種看得見，一種在裡面作怪。", yao="yao-ask_point.webp",
         pair=[("捏得起來的", "皮下脂肪", "在皮膚下面，影響的是外觀"),
               ("捏不起來的", "內臟脂肪", "包著器官，影響的是代謝")],
         foot="體重計只量總重，分不出脂肪在哪——這就是數字沒變、腰圍卻變了的原因。"),

    dict(t="rows", kicker="誤區", h1="四個很努力、但沒用的做法", yao="yao-cross.webp",
         rows=[("瘋狂節食", "餓到極限 → 撐不住 → 報復性進食，回來得更多"),
               ("每天跑 5 公里", "動得多、吃得更放鬆，熱量缺口又補回來"),
               ("完全斷碳", "身體進入生存危機感，深夜反撲最兇"),
               ("只吃水煮菜", "掉的是肌肉與水分，基礎代謝一起往下掉")]),

    dict(t="cards3", kicker="健管框架", h1="三個方向，各管一件事",
         lead="不是少吃，是把吃、睡、練調回該有的樣子。", yao="yao-steps.webp",
         cards=[("吃", "管血糖與胰島素", ["菜 → 肉 → 飯", "主食少一成", "戒液體糖"]),
                ("睡", "管荷爾蒙", ["睡前空腹 2–3 小時", "睡滿 7 小時"]),
                ("練", "管消耗", ["飯後走 15 分鐘", "每天深蹲 1 分鐘"])],
         foot="九個習慣各別都很小；三個方向一起做，才會同時動到血糖、飽足與荷爾蒙。"),

    dict(t="section", no="01", name="吃", img="eat.webp",
         lead="不是吃太多，是順序與速度按下了囤貨鍵。",
         points=["先改順序，再改選擇", "六個習慣：1–6"]),

    dict(t="habit", kicker="吃 1", h1="調整順序：菜 → 肉 → 飯", yao="yao-list.webp",
         why="空腹先吃碳水，血糖急升、胰島素大量分泌，多餘的糖就存成脂肪。纖維像在胃壁鋪一層網。",
         how=["菜：綠葉蔬菜、海帶、菇類", "肉：魚、蝦、蛋、豆腐", "最後才吃主食"],
         start="下一餐動筷子時，先夾三口青菜。"),

    dict(t="habit", kicker="吃 2", h1="主食不用戒，少盛一兩口", yao="yao-shrug.webp",
         why="斷碳會讓大腦產生生存危機感，常在深夜爆發成報復性進食。",
         how=["主食照吃，盛飯少一兩口", "目標減約 10%", "不要用「今天不吃飯」當規則"],
         start="今天就少盛一口，不要宣布自己在節食。"),

    dict(t="habit", kicker="吃 3", h1="細嚼慢嚥，每口 20–30 下", yao="yao-watch.webp",
         why="胃撐開後要 15–20 分鐘，才把飽足訊號送到大腦。吃太快的人，訊號還沒到就超量。",
         how=["每口把筷子放下來一次", "每口嚼 20–30 下", "一餐拉長到 20 分鐘以上"],
         start="今天這餐計時 20 分鐘。"),

    dict(t="habit", kicker="吃 4", h1="警惕液體糖與晚間果糖", yao="yao-ai.webp",
         why="液態糖不必消化，血糖波動比白飯更猛。蜂蜜水、紅糖水、乳酸菌飲料都算。",
         how=["飲料換白開水、無糖茶、黑咖啡", "水果放早餐或午餐後", "每次一個拳頭大小"],
         start="今天把一瓶含糖飲料換成無糖茶。"),

    dict(t="habit", kicker="吃 5", h1="大膽吃夠優質蛋白質", yao="yao-heart.webp",
         why="只吃水煮菜，掉的常是肌肉與水分。肌肉是最大的熱量焚燒爐，肌肉少、代謝就往下。",
         how=["蛋、清蒸魚、瘦牛肉、去皮雞腿", "豆腐與豆製品輪流上桌", "每餐都要有一份"],
         start="下一餐先確定蛋白質在哪，再想配菜。"),

    dict(t="habit", kicker="吃 6", h1="餐前小幫手", subtitle="黑巧克力・醋・綠茶", yao="yao-flag.webp",
         why="可可多酚平緩食慾、醋酸延緩胃排空、兒茶素有助脂肪氧化。三個都是輔助，正餐才是主角。",
         how=["飯前 20 分鐘 5 克 70–80% 黑巧", "菜裡加點醋", "餐後熱綠茶取代甜飲料"],
         start="先挑一個做，不要三個一起上。"),

    dict(t="section", no="02", name="睡", img="sleep.webp",
         lead="夜間那 8 小時，決定你修復得多好。",
         points=["把夜間還給身體", "兩個習慣：7、9"]),

    dict(t="habit", kicker="睡 1", h1="睡前 2–3 小時不進食", yao="yao-ask_think.webp",
         why="腸胃與胰島素也要下班。空腹入睡，胰島素降到最低，夜間才會啟動清理與脂肪動用。",
         how=["最後一餐提前 2–3 小時", "中間只喝溫水", "把晚餐時間固定下來"],
         start="今晚把零食收進櫃子，改一杯溫水。"),

    dict(t="habit", kicker="睡 2", h1="睡滿 7 小時，時間固定", yao="summary.webp",
         why="睡不足 7 小時，瘦素減少、飢餓素大增，白天特別渴望高糖高油。這是荷爾蒙，不是自控力。",
         how=["每天固定時間上床", "目標睡滿 7 小時", "熬夜後的食慾衝動先記錄"],
         start="今天先固定上床時間，不追時數。"),

    dict(t="section", no="03", name="練", img="train.webp",
         lead="不必進健身房，把日常活動量撐起來就夠。",
         points=["抓餐後半小時的窗口", "下肢是最大的消耗引擎"]),

    dict(t="habit", kicker="練 1", h1="飯後步行 15 分鐘", yao="yao-run.webp",
         why="餐後半小時是血糖攀升、最容易囤脂的窗口。輕微活動就能調動腿部與核心肌群。",
         how=["午晚餐後慢慢走 15 分鐘", "在屋裡走、收桌子、掃地也算", "不要吃完就坐回沙發"],
         start="下一餐吃完，站起來走 15 分鐘。"),

    dict(t="habit", kicker="練 2", h1="每天 1 分鐘慢速深蹲", yao="yao-shrug.webp",
         why="下肢集中人體一半以上肌肉，是最大的能量消耗引擎。慢慢蹲、慢慢起就夠。",
         how=["早晚各 30–60 秒", "慢慢蹲下、感受大腿發力", "不用負重，也不用做到腿軟"],
         start="今天刷牙前做 5 下。"),

    dict(t="rows", kicker="串起來", h1="四個機制，九個習慣都在動它們", yao="yao-megaphone.webp",
         rows=[("吃｜血糖曲線", "順序、主食、液體糖、醋與綠茶，都在讓血糖平緩"),
               ("吃｜飽足訊號", "嚼慢一點、蛋白質吃夠，訊號到達前不超量"),
               ("練｜肌肉與代謝", "保著肌肉就保著基礎代謝，每天 1 分鐘也算"),
               ("睡｜荷爾蒙", "睡飽、夜間空腹，瘦素與飢餓素才不失衡")]),

    dict(t="close", kicker="行動", h1="今天就做這三件",
         lead="不用等明天，也不用全部一起來。", yao="yao-heart.webp",
         cards=[("01", "下一餐先夾蔬菜", ["先夾幾口菜墊底", "主食少盛一兩口"]),
                ("02", "吃完走 15 分鐘", ["別馬上坐回沙發", "穿拖鞋走一圈也算"]),
                ("03", "睡前 2–3 小時收口", ["零食水果收起來", "一杯溫水，睡整覺"])],
         foot="不需要一夜之間把肚子減平。今天比昨天多做對一個動作，就是在給身體訊號。"),

    dict(t="result", kicker="我的健管成效", img="result.webp"),
]


def esc(s: str) -> str:
    return s


def head() -> str:
    return """<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>體重沒變，褲腰帶卻越來越緊？｜吃·睡·練</title>
<meta name="robots" content="noindex,nofollow">
<style>
:root{--ink:#2b1f22;--muted:#6b5b5f;--rose:#9f1239;--soft:#fecdd3;--bg:#fcf6f7;--card:#fff;--line:#ebd9dd}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;background:#efe6e8;overflow:hidden;
  font-family:"Noto Sans TC","Noto Sans CJK TC","PingFang TC","Microsoft JhengHei",sans-serif;
  color:var(--ink);-webkit-font-smoothing:antialiased}
#fit{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
#stage{flex:0 0 auto;width:1280px;height:720px;position:relative;transform-origin:center center;
  box-shadow:0 18px 60px rgba(58,26,32,.18);border-radius:6px;overflow:hidden}
.slide{position:absolute;inset:0;background:var(--bg);padding:56px 64px;display:none;
  flex-direction:column;animation:fade .3s ease both}
.slide.on{display:flex}
@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.slide{animation:none}}

/* ── 字級（投影基準：內文 ≥24px＝18pt，主標 ≥58px＝43pt）── */
.kicker{font-size:24px;font-weight:800;color:var(--rose);letter-spacing:.06em;margin:0 0 12px}
h1{font-size:66px;line-height:1.14;margin:0 0 8px;font-weight:800;letter-spacing:-.01em}
.rule{width:140px;height:5px;background:var(--rose);border-radius:3px;margin:18px 0 0}
.lead{font-size:32px;color:var(--muted);line-height:1.5;margin:20px 0 0;font-weight:600}
.foot{margin-top:auto;font-size:28px;color:var(--rose);font-weight:800;line-height:1.45}
.headrow{display:flex;justify-content:space-between;align-items:flex-start;gap:24px}
.headrow .h-txt{min-width:0}
.corner{flex:0 0 auto;width:190px;display:flex;justify-content:flex-end}
.corner img{width:160px;height:auto;max-height:190px;object-fit:contain;
  filter:drop-shadow(0 10px 18px rgba(159,18,57,.18))}

.cards2{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 26px}
.card h3{margin:0 0 10px;font-size:32px;line-height:1.2}
.card p{margin:0;color:var(--muted);font-size:26px;line-height:1.45;font-weight:600}
.card .no{font-size:46px;font-weight:800;color:var(--soft);line-height:1;margin-bottom:10px}
.card ul{margin:12px 0 0;padding-left:1.05em;color:var(--muted);font-size:23px;line-height:1.55;font-weight:600}
.card .name{font-size:46px;font-weight:800;margin:0 0 6px;color:var(--rose)}
.card .sub{font-size:22px;color:var(--ink);font-weight:700;margin:0 0 12px}
.rows{margin-top:26px;border-top:2px solid var(--line)}
.row{display:grid;grid-template-columns:250px 1fr;gap:28px;padding:22px 0;border-bottom:2px solid var(--line);align-items:baseline}
.row b{font-size:31px;color:var(--rose);font-weight:800;line-height:1.2}
.row span{font-size:28px;line-height:1.4;font-weight:600}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:30px}
.two .card .tag{font-size:21px;font-weight:700;color:var(--muted)}
.two .card .big{font-size:44px;font-weight:800;margin:8px 0 12px;line-height:1.1}
.two .card .big.r{color:var(--rose)}
.two .card p{font-size:26px}

.split{display:grid;grid-template-columns:1fr .82fr;gap:34px;flex:1;align-items:center}
.split .col{display:flex;flex-direction:column;min-width:0}
.book-t{font-size:31px;font-weight:800;color:var(--rose);margin:16px 0 0;line-height:1.25}
.bookmeta{margin:10px 0 0;font-size:22px;color:var(--muted);font-weight:600;letter-spacing:.02em;white-space:nowrap}
.sec-points b{color:var(--rose);font-weight:800}
.authorline{margin:18px 0 0;font-size:26px;line-height:1.5;font-weight:600;color:var(--ink);
  border-top:2px solid var(--line);padding-top:13px}
.authorline b{display:block;font-size:20px;color:var(--rose);letter-spacing:.1em;margin-bottom:6px;font-weight:800}
.bookpanel{display:flex;align-items:center;justify-content:center;height:100%}
.bookpanel img{width:100%;max-width:470px;max-height:566px;object-fit:contain;
  filter:drop-shadow(0 20px 26px rgba(58,26,32,.26)) drop-shadow(0 4px 8px rgba(58,26,32,.14))}
.panel{height:560px;display:flex;align-items:flex-end;justify-content:center}
.panel img{max-width:100%;max-height:100%;object-fit:contain;display:block;
  filter:drop-shadow(0 16px 24px rgba(159,18,57,.16))}
.sec-no{font-size:140px;font-weight:800;color:var(--soft);line-height:1;letter-spacing:-.02em}
.sec-name{font-size:100px;font-weight:800;margin:0 0 0;line-height:1.02}
.sec-points{margin:18px 0 0;padding-left:1.1em;color:var(--muted);font-size:28px;line-height:1.52;font-weight:600}

/* ── 習慣頁：左文右圖 ── */
.hb{display:grid;grid-template-columns:1fr 254px;gap:30px;height:100%}
.hb-text{display:flex;flex-direction:column;min-width:0}
.hb h1{font-size:58px;line-height:1.12;margin-bottom:0}
.hb .subtitle{font-size:36px;color:var(--rose);font-weight:800;margin:12px 0 0;line-height:1.2}
.hb-panel{align-self:end;display:flex;align-items:flex-end;justify-content:center;padding-bottom:4px}
.hb-panel img{width:100%;max-width:254px;max-height:420px;object-fit:contain;
  filter:drop-shadow(0 16px 26px rgba(159,18,57,.20))}
.why{margin-top:24px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px 24px}
.why h4,.how h4{margin:0 0 8px;font-size:20px;color:var(--rose);letter-spacing:.08em;font-weight:800}
.why p{margin:0;font-size:28px;line-height:1.4;font-weight:600}
.how{margin-top:20px}
.how ul{margin:0;padding-left:1.1em}
.how li{font-size:27px;line-height:1.46;margin:5px 0;font-weight:600}
.startline{margin-top:auto;font-size:30px;line-height:1.35;font-weight:700;
  border-left:6px solid var(--rose);padding-left:16px}
.startline b{color:var(--rose);font-weight:800}

/* ── 成效頁：滿版照 ── */
.slide.result{padding:0}
.result-wrap{position:relative;height:100%}
.result-wrap img{width:100%;height:100%;object-fit:cover;display:block}
.result-bar{position:absolute;left:0;right:0;top:0;padding:26px 40px 60px;
  background:linear-gradient(180deg,rgba(12,6,8,.82) 0%,rgba(12,6,8,.45) 55%,rgba(12,6,8,0) 100%)}
.result-bar .k{font-size:26px;font-weight:800;color:#fecdd3;letter-spacing:.1em;margin:0 0 8px}
.result-bar .c{font-size:32px;font-weight:800;color:#fff;margin:0;line-height:1.35}

#hud{position:fixed;left:0;right:0;bottom:0;height:3px;background:rgba(159,18,57,.12);z-index:9}
#bar{height:100%;width:0;background:var(--rose);transition:width .25s ease}
#cnt{position:fixed;right:18px;bottom:14px;font-size:14px;color:#8a7a7e;z-index:9;font-variant-numeric:tabular-nums}
#hint{position:fixed;left:18px;bottom:12px;font-size:12px;color:#a39296;z-index:9}
.zones{position:absolute;inset:0;display:flex;z-index:5}
.zone{flex:1}
.zone.prev{flex:.32}
</style></head><body><div id="fit"><div id="stage">
<div class="zones"><div class="zone prev"></div><div class="zone next"></div></div>
"""


def yao_corner(name):
    return f'<div class="corner"><img src="assets/img/{name}" alt="小妖插圖" decoding="async"></div>'


def render(s):
    t = s["t"]
    if t == "cover":
        return (f'<section class="slide"><div class="split" style="grid-template-columns:1.12fr .88fr">'
                f'<div><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead" style="color:var(--rose);font-weight:800">{s["lead"]}</p></div>'
                f'<div class="panel" style="height:580px"><img src="assets/img/{s["img"]}" alt="Q版小妖封面插圖" decoding="async"></div>'
                f'</div></section>')

    if t == "book":
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        return (f'<section class="slide"><div class="split" style="align-items:stretch">'
                f'<div class="col"><p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1>'
                f'<p class="book-t">{s["book"]}</p>'
                f'<p class="bookmeta">{s["meta"]}</p><div class="rule"></div>'
                f'<ul class="sec-points">{pts}</ul>'
                f'<p class="authorline"><b>作者簡介</b>{s["author"]}</p>'
                f'<p class="foot">{s["foot"]}</p></div>'
                f'<div class="bookpanel"><img src="assets/img/{s["img"]}" '
                f'alt="書封：輕鬆減掉內臟脂肪的吃法" decoding="async"></div>'
                f'</div></section>')

    if t == "cards2":
        cards = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["cards"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="cards2">{cards}</div></section>')

    if t == "cards3":
        cards = "".join(f'<div class="card"><div class="name">{n}</div><div class="sub">{sub}</div>'
                        f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
                        for n, sub, items in s["cards"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="cards3">{cards}</div>'
                f'<p class="foot">{s["foot"]}</p></section>')

    if t == "two":
        pair = "".join(f'<div class="card"><div class="tag">{tag}</div>'
                       f'<div class="big{" r" if cls else ""}">{name}</div><p>{desc}</p></div>'
                       for tag, name, desc in [(a, b, c) for a, b, c in s["pair"]]
                       for cls in [name == "內臟脂肪"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="two">{pair}</div><p class="foot">{s["foot"]}</p></section>')

    if t == "rows":
        rows = "".join(f'<div class="row"><b>{a}</b><span>{b}</span></div>' for a, b in s["rows"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div><div class="rows">{rows}</div></section>')

    if t == "section":
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        return (f'<section class="slide"><div class="split">'
                f'<div><div class="sec-no">{s["no"]}</div><div class="sec-name">{s["name"]}</div>'
                f'<div class="rule"></div><p class="lead">{s["lead"]}</p>'
                f'<ul class="sec-points">{pts}</ul></div>'
                f'<div class="panel" style="height:560px"><img src="assets/img/{s["img"]}" alt="{s["name"]}插圖" decoding="async"></div>'
                f'</div></section>')

    if t == "habit":
        li = "".join(f"<li>{x}</li>" for x in s["how"])
        sub = f'<p class="subtitle">{s["subtitle"]}</p>' if s.get("subtitle") else ""
        return (f'<section class="slide"><div class="hb"><div class="hb-text">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1>{sub}'
                f'<div class="rule"></div>'
                f'<div class="why"><h4>為什麼有效</h4><p>{s["why"]}</p></div>'
                f'<div class="how"><h4>怎麼做</h4><ul>{li}</ul></div>'
                f'<p class="startline"><b>起手式　</b>{s["start"]}</p></div>'
                f'<div class="hb-panel"><img src="assets/img/{s["yao"]}" alt="小妖插圖" decoding="async"></div>'
                f'</div></section>')

    if t == "close":
        cards = "".join(f'<div class="card"><div class="no">{no}</div><h3>{h}</h3>'
                        f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
                        for no, h, items in s["cards"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="cards3">{cards}</div><p class="foot">{s["foot"]}</p></section>')

    if t == "result":
        return (f'<section class="slide result"><div class="result-wrap">'
                f'<img src="assets/img/{s["img"]}" alt="我的健管成效：體脂 19.9% 降到 14.6% 的前後對照" decoding="async">'
                f'<div class="result-bar"><p class="k">{s["kicker"]}</p></div>'
                f'</div></section>')

    raise ValueError(t)


TAIL = """</div></div><div id="hud"><div id="bar"></div></div><div id="cnt">1 / __N__</div>
<div id="hint">← → 換頁　·　f 全螢幕　·　手機可左右滑</div>
<script>
const slides=[...document.querySelectorAll('.slide')],bar=document.getElementById('bar'),cnt=document.getElementById('cnt');
let i=0;
const q=new URLSearchParams(location.search);
if(q.get('slide')) i=Math.max(0,Math.min(slides.length-1,parseInt(q.get('slide'),10)-1||0));
function fit(){const s=Math.min(innerWidth/1320,innerHeight/760);document.getElementById('stage').style.transform='scale('+s+')';}
function show(n){i=Math.max(0,Math.min(slides.length-1,n));slides.forEach((el,k)=>el.classList.toggle('on',k===i));
 bar.style.width=((i+1)/slides.length*100)+'%';cnt.textContent=(i+1)+' / '+slides.length;
 history.replaceState(null,'','?slide='+(i+1));}
addEventListener('keydown',e=>{const k=e.key;
 if(k==='ArrowRight'||k===' '||k==='PageDown'||k==='Enter'){e.preventDefault();show(i+1);}
 else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();show(i-1);}
 else if(k==='Home'){show(0);} else if(k==='End'){show(slides.length-1);}
 else if(k==='f'||k==='F'){if(!document.fullscreenElement)document.documentElement.requestFullscreen();else document.exitFullscreen();}});
let sx=null;
addEventListener('touchstart',e=>{sx=e.touches[0].clientX;},{passive:true});
addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;
 if(Math.abs(dx)>44)show(i+(dx<0?1:-1));sx=null;},{passive:true});
document.querySelector('.zone.prev').addEventListener('click',()=>show(i-1));
document.querySelector('.zone.next').addEventListener('click',()=>show(i+1));
addEventListener('resize',fit);fit();show(i);
const delay=parseInt(q.get('delayms')||'0',10);
if(delay>500){let t=setInterval(()=>{if(i>=slides.length-1){clearInterval(t);return;}show(i+1);},delay);}
</script></body></html>
"""


def main():
    body = "".join(render(s) for s in SLIDES)
    html = head() + body + TAIL.replace("__N__", str(len(SLIDES)))
    OUT.write_text(html, encoding="utf-8")
    print(f"{len(SLIDES)} 頁 → {OUT}（{len(html):,} 字元）")
    for n, s in enumerate(SLIDES, 1):
        print(f"  {n:2d}. {s['t']:8s} {(s.get('h1') or s.get('name') or s.get('kicker') or '')[:26]}")


if __name__ == "__main__":
    main()
