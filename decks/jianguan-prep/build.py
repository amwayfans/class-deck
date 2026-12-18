#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重建「健管前準備」簡報（學員版）→ index.html（單檔、無建置依賴）。

素材：原 pptx 的產品照／照片／圖示（assets/img/*.webp）＋ Q版小妖 12 動作。
用法：python3 build.py
"""
import pathlib

OUT = pathlib.Path(__file__).parent / "index.html"

SLIDES = [
    dict(t="cover", kicker="健管前準備 · 學員版",
         h1="健管開始前，<br>先把這 5 件事準備好",
         lead="營養食品 · 健管配備 · 身型照<br>食物照 · 飲食原則",
         img="yao-flag.webp"),

    dict(t="agenda", kicker="先看全貌", h1="45 天健管，開始前要準備 5 件事",
         yao="yao-steps.webp",
         items=[("01", "營養食品", "45 天份的紐崔萊營養食品，先備齊"),
                ("02", "健管配備", "搖搖杯、水壺、料理秤、小藥盒、體脂計、皮尺"),
                ("03", "身型照", "四個角度＋局部特寫，第一天就要拍對"),
                ("04", "食物照", "每一餐秤重拍照，上傳給教練"),
                ("05", "飲食原則", "八戒：少醣、少碳水、少油、少鹽<br>無糖、無酒、無茶、無咖啡")]),

    dict(t="section", no="01", name="營養食品", img="yao-list.webp",
         lead="先把 45 天的子彈備齊。",
         points=["10 種紐崔萊營養食品，數量依你的方案",
                 "小妖仙盈版：亮顏活力組合＋蛋白素＋卵磷脂"]),

    dict(t="prodgrid", kicker="準備 01 · 營養食品", h1="45 天份，先點齊再開封",
         items=[("優質蛋白素（家庭號）", 4, "prod-protein.webp"),
                ("長效複合益生菌", 2, "prod-probiotic.webp"),
                ("纖維嚼片", 9, "prod-fiber.webp"),
                ("蜂蜜卵磷脂粉", 1, "prod-lecithin.webp"),
                ("三倍強效魚油", 3, "prod-omega3.webp"),
                ("綠茶素", 3, "prod-greentea.webp"),
                ("雙效 B 群", 2, "prod-bvit.webp"),
                ("強效 C", 3, "prod-vitc.webp"),
                ("加美 D 鈣片", 1, "prod-calmag.webp"),
                ("doubleX", 3, "prod-doublex.webp")],
         foot="數字是準備的數量，實際依方案出貨；吃法照教練的時間表。"),

    dict(t="combo", kicker="準備 01 · 這次的方案", h1="小妖仙盈版",
         yao="yao-ask_point.webp",
         items=[("combo-beauty.webp", "亮顏活力組合",
                 "日包＋夜包：doubleX 3 錠、三倍強效魚油 1 粒、強效 C 1 錠"),
                ("prod-protein.webp", "優質蛋白素（家庭號）", "× 2 罐：每天一杯，先算好 45 天份"),
                ("prod-lecithin.webp", "蜂蜜卵磷脂粉", "每天 1 匙，跟早餐一起吃")],
         foot="其中一組是長客訂購；收到貨先對數量，不對就馬上問教練。"),

    dict(t="section", no="02", name="健管配備", img="yao-ai.webp",
         lead="工具先擺好，第一天不用找東西。",
         points=["搖搖杯、大容量水壺、廚房料理秤",
                 "小藥盒先分好：正餐包 × 1、小餐包 × 1"]),

    dict(t="gear", kicker="準備 02 · 健管配備", h1="這 6 樣，先放到桌上",
         img="photo-gear.webp",
         rows=["紐崔萊搖搖杯（每天沖蛋白素用）",
               "大容量水壺（一天喝多少水會看得到）",
               "廚房料理秤（秤食物，0.1 g 起跳）",
               "營養食品小藥盒（分裝成正餐包／小餐包）",
               "體脂計（體脂率、骨骼肌率、內臟脂肪）",
               "皮尺（量腰圍，同一條、同一位置）"],
         foot="另外建議：安麗冷壓初榨橄欖油（瓶身標示 EXTRA VIRGIN）<br>手機裝「時間相機 APP」，照片會帶時間。"),

    dict(t="section", no="03", name="身型照", img="yao-watch.webp",
         lead="前後對比只有一次機會：第一天就拍對。",
         points=["衣服、姿勢、角度，第一天就要一樣",
                 "四個角度＋臉部特寫＋局部特寫"]),

    dict(t="why", kicker="準備 03 · 身型照", h1="為什麼一定要拍身型照？",
         yao="yao-ask_think.webp", img="photo-waist.webp",
         lead="主要為了看得出健管前後的身型對比。",
         bullets=["同一個角度、同一件衣服，才比得出來",
                  "第一天拍一次，45 天後再拍一次",
                  "別靠感覺，靠照片：照片不會客氣"]),

    dict(t="rule", kicker="拍照規範", h1="衣著與姿勢，這樣拍才看得出變化",
         yao="yao-shrug.webp", img="photo-shape-f.webp",
         cards=[("衣著", ["短袖短褲，不要全黑或全白",
                          "衣服太寬鬆，用夾子夾緊或打結",
                          "建議泳褲或緊身褲，看得出線條"]),
                ("姿勢", ["不要吸肚子，不要繫皮帶",
                          "雙手自然垂下，眼睛看正前方",
                          "全身勿切到手腳"])]),

    dict(t="angles", kicker="拍照規範", h1="全身 4 張＋臉部特寫",
         yao="yao-megaphone.webp", img="icon-camera.webp", photo="photo-shape-m.webp",
         steps=[("1", "正面"), ("2", "右側"), ("3", "左側"), ("4", "背面")],
         note="右側／左側＝被攝者自己的右邊與左邊。臉部「正面、左臉、右臉」都可以特寫；拍全身鏡頭拉遠一點，手腳都要在畫面裡。"),

    dict(t="cutouts", kicker="拍照規範", h1="關掉美肌；有這些特徵，局部拍一張",
         yao="yao-cross.webp",
         rule="拍照前先關美肌功能，不要開美顏相機。",
         tags=["白髮", "手腳靜脈曲張", "手臉黑斑、老人斑", "魚尾紋", "酒糟鼻", "雙下巴",
               "濕疹", "汗皰疹", "蕁麻疹", "口角炎", "手臂粗顆粒毛囊角化", "舌裂",
               "黑眼圈", "眼球血絲", "黑頭粉刺", "關節腫大"],
         foot="有就局部拍，沒有就跳過；不確定就問教練，不要自己判斷。"),

    dict(t="section", no="04", name="食物拍照", img="yao-run.webp",
         lead="每一餐都是教練調整的依據。",
         points=["食物、營養食品、水量，一起入鏡",
                 "秤重上傳，練自己的目測能力"]),

    dict(t="weigh", kicker="準備 04 · 食物拍照", h1="為什麼要秤重？",
         yao="yao-watch.webp", img="photo-food-scale.webp",
         lead="秤重的目的是養成火眼金睛的能力。",
         bullets=["日子久了，看到食物就大約知道重量",
                  "沒秤過的人，份量幾乎都會低估",
                  "第一天就開始秤，45 天後你的眼睛會很不一樣"]),

    dict(t="shots", kicker="教練期待看到的照片", h1="一張照片，要能回答 5 個問題",
         yao="yao-ai.webp", img="photo-food-meal.webp",
         items=["有日期、時間",
                "看得到你吃的營養食品",
                "看得出這餐的種類、份量",
                "營養食品放在容器或小碟子上（很加分）",
                "看得到水量"]),

    dict(t="section", no="05", name="飲食原則", img="yao-cross.webp",
         lead="健管期間的吃法，只有八個字。",
         points=["少醣、少碳水、少油、少鹽",
                 "無糖、無酒、無茶、無咖啡"]),

    dict(t="diet8", kicker="準備 05 · 飲食原則", h1="八戒，一餐一餐守住",
         items=[("ic-sugar.webp", "少醣", "飯麵、根莖類減量"),
                ("ic-carb.webp", "少碳水", "麵包、麵食少一半"),
                ("ic-oil.webp", "少油", "煎炸改成蒸、水煮"),
                ("ic-salt.webp", "少鹽", "不額外加醬、不喝湯底"),
                ("ic-sweet.webp", "無糖", "含糖飲料、甜點、蜂蜜"),
                ("ic-beer.webp", "無酒", "含酒精的一律不喝"),
                ("ic-tea.webp", "無茶", "含茶葉的茶飲先停"),
                ("ic-coffee.webp", "無咖啡", "咖啡、含咖啡因的先停")],
         foot="有疑問的先問教練，不要自己加碼或破例。"),

    dict(t="check", kicker="最後一頁", h1="準備好了嗎？12 項打勾就開始",
         yao="yao-steps.webp",
         items=["45 天所需的紐崔萊營養食品",
                "體脂計（體脂率、骨骼肌率、內臟脂肪）",
                "皮尺（量腰圍）",
                "大容量水壺",
                "紐崔萊搖搖杯",
                "食物料理秤",
                "營養食品小藥盒",
                "安麗冷壓初榨橄欖油（EXTRA VIRGIN）",
                "拍好身型照與局部特寫",
                "安裝「時間相機 APP」",
                "綁定安麗台灣官方 LINE",
                "安排醫院健康檢查（建議）"]),

    dict(t="close", kicker="開始囉", h1="出門前，再看一眼",
         lead="有這三件事，健管才算真的開始。",
         yao="yao-heart.webp",
         cards=[("01", "先量一次", "體脂計上站一次、皮尺量一次腰圍"),
                ("02", "先拍一輪", "正面、右側、左側、背面＋臉部特寫"),
                ("03", "先傳一餐", "秤重拍照，今天第一餐就上傳給教練")],
         foot="準備好就回報教練：「都好了，開始。」"),
]


def yao_corner(name):
    return f'<div class="corner"><img src="assets/img/{name}" alt="Q版小妖" decoding="async"></div>'


def render(s):
    t = s["t"]

    if t == "cover":
        return (f'<section class="slide"><div class="split" style="grid-template-columns:1.12fr .88fr">'
                f'<div><p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead" style="color:var(--rose);font-weight:800">{s["lead"]}</p></div>'
                f'<div class="panel" style="height:580px"><img src="assets/img/{s["img"]}" alt="Q版小妖封面" decoding="async"></div>'
                f'</div></section>')

    if t == "agenda":
        rows = "".join(f'<div class="ag"><b>{n}</b><div><h3>{title}</h3><p>{desc}</p></div></div>'
                       for n, title, desc in s["items"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div><div class="ag-list">{rows}</div></section>')

    if t == "section":
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        return (f'<section class="slide"><div class="split">'
                f'<div><div class="sec-no">{s["no"]}</div><div class="sec-name">{s["name"]}</div>'
                f'<div class="rule"></div><p class="lead">{s["lead"]}</p>'
                f'<ul class="sec-points">{pts}</ul></div>'
                f'<div class="panel" style="height:560px"><img src="assets/img/{s["img"]}" alt="{s["name"]}" decoding="async"></div>'
                f'</div></section>')

    if t == "prodgrid":
        cards = "".join(
            f'<div class="pg"><div class="pg-img"><img src="assets/img/{img}" alt="{name}" decoding="async"></div>'
            f'<div class="pg-n">{name}</div><div class="pg-c">× {cnt}</div></div>'
            for name, cnt, img in s["items"])
        return (f'<section class="slide"><p class="kicker">{s["kicker"]}</p>'
                f'<h1 class="mid">{s["h1"]}</h1><div class="rule"></div>'
                f'<div class="pgrid">{cards}</div><p class="foot">{s["foot"]}</p></section>')

    if t == "combo":
        cards = "".join(
            f'<div class="cb"><div class="cb-img"><img src="assets/img/{img}" alt="{name}" decoding="async"></div>'
            f'<h3>{name}</h3><p>{desc}</p></div>' for img, name, desc in s["items"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div><div class="cbs">{cards}</div>'
                f'<p class="foot">{s["foot"]}</p></section>')

    if t == "gear":
        rows = "".join(f'<li><span class="tick">✓</span>{r}</li>' for r in s["rows"])
        return (f'<section class="slide"><p class="kicker">{s["kicker"]}</p>'
                f'<h1 class="mid">{s["h1"]}</h1><div class="rule"></div>'
                f'<div class="gear"><div class="gear-photo"><img src="assets/img/{s["img"]}" alt="健管配備實拍" decoding="async"></div>'
                f'<ul class="ticklist">{rows}</ul></div>'
                f'<p class="foot">{s["foot"]}</p></section>')

    if t == "why":
        li = "".join(f"<li>{b}</li>" for b in s["bullets"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="why-wrap"><ul class="biglist">{li}</ul>'
                f'<div class="why-photo"><img src="assets/img/{s["img"]}" alt="量腰圍示範" decoding="async"></div></div></section>')

    if t == "rule":
        cards = "".join(f'<div class="rc"><h3>{h}</h3><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"
                        for h, items in s["cards"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1 class="sm">{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div>'
                f'<div class="rulewrap"><div class="rwrap">{cards}</div>'
                f'<div class="rphoto"><img src="assets/img/{s["img"]}" alt="身型照示範：正面、側面、背面" decoding="async"></div></div></section>')

    if t == "angles":
        steps = "".join(f'<div class="ang"><b>{no}</b><span>{name}</span></div>' for no, name in s["steps"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div>'
                f'<div class="angwrap"><div><div class="angs">{steps}</div>'
                f'<div class="angnote"><img src="assets/img/{s["img"]}" alt="手機拍照" decoding="async">'
                f'<p>{s["note"]}</p></div></div>'
                f'<div><div class="rphoto"><img src="assets/img/{s["photo"]}" alt="正面、側面、背面示範" decoding="async"></div>'
                f'<p class="cap">示範：正面／側面／背面</p></div>'
                f'</div></section>')

    if t == "cutouts":
        tags = "".join(f'<span class="tag">{x}</span>' for x in s["tags"])
        return (f'<section class="slide cut"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1 class="sm">{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["rule"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="tags">{tags}</div><p class="foot">{s["foot"]}</p></section>')

    if t == "weigh":
        li = "".join(f"<li>{b}</li>" for b in s["bullets"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="why-wrap"><ul class="biglist">{li}</ul>'
                f'<div class="why-photo"><img src="assets/img/{s["img"]}" alt="食物秤重" decoding="async"></div></div></section>')

    if t == "shots":
        items = "".join(f'<li><b>{i+1}</b>{x}</li>' for i, x in enumerate(s["items"]))
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1 class="sm">{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div>'
                f'<div class="shotwrap"><ol class="shotlist">{items}</ol>'
                f'<div class="shotphoto"><img src="assets/img/{s["img"]}" alt="食物照片示範" decoding="async"></div></div></section>')

    if t == "diet8":
        cards = "".join(f'<div class="d8"><img src="assets/img/{img}" alt="{name}" decoding="async">'
                        f'<div><h3>{name}</h3><p>{desc}</p></div></div>' for img, name, desc in s["items"])
        return (f'<section class="slide"><p class="kicker">{s["kicker"]}</p>'
                f'<h1 class="mid">{s["h1"]}</h1><div class="rule"></div>'
                f'<div class="d8grid">{cards}</div><p class="foot">{s["foot"]}</p></section>')

    if t == "check":
        items = "".join(f'<li><span class="box"></span>{x}</li>' for x in s["items"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1 class="sm">{s["h1"]}</h1><div class="rule"></div></div>'
                f'{yao_corner(s["yao"])}</div><ul class="checklist">{items}</ul></section>')

    if t == "close":
        cards = "".join(f'<div class="card"><div class="no">{no}</div><h3>{h}</h3><p>{p}</p></div>'
                        for no, h, p in s["cards"])
        return (f'<section class="slide"><div class="headrow"><div class="h-txt">'
                f'<p class="kicker">{s["kicker"]}</p><h1>{s["h1"]}</h1><div class="rule"></div>'
                f'<p class="lead">{s["lead"]}</p></div>{yao_corner(s["yao"])}</div>'
                f'<div class="cards3">{cards}</div><p class="foot">{s["foot"]}</p></section>')

    raise ValueError(t)


CSS = """
:root{--ink:#2b1f22;--muted:#6b5b5f;--rose:#9f1239;--soft:#fecdd3;--bg:#fcf6f7;--card:#fff;--line:#ebd9dd}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;background:#efe6e8;overflow:hidden;
  font-family:"Noto Sans TC","Noto Sans CJK TC","PingFang TC","Microsoft JhengHei",sans-serif;
  color:var(--ink);-webkit-font-smoothing:antialiased}
#fit{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
#stage{flex:0 0 auto;width:1280px;height:720px;position:relative;transform-origin:center center;
  box-shadow:0 18px 60px rgba(58,26,32,.18);border-radius:6px;overflow:hidden}
.slide{position:absolute;inset:0;background:var(--bg);padding:50px 64px;display:none;
  flex-direction:column;animation:fade .3s ease both}
.slide.on{display:flex}
@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.slide{animation:none}}

.kicker{font-size:24px;font-weight:800;color:var(--rose);letter-spacing:.06em;margin:0 0 10px}
h1{font-size:60px;line-height:1.14;margin:0;font-weight:800;letter-spacing:-.01em}
h1.sm{font-size:50px}
h1.mid{font-size:52px}
.rule{width:140px;height:5px;background:var(--rose);border-radius:3px;margin:14px 0 0}
.lead{font-size:31px;color:var(--muted);line-height:1.5;margin:16px 0 0;font-weight:600}
.foot{margin-top:auto;font-size:25px;color:var(--rose);font-weight:800;line-height:1.42}
.headrow{display:flex;justify-content:space-between;align-items:flex-start;gap:24px}
.headrow .h-txt{min-width:0}
.corner{flex:0 0 auto;width:176px;display:flex;justify-content:flex-end}
.corner img{width:148px;height:auto;max-height:176px;object-fit:contain;
  filter:drop-shadow(0 10px 18px rgba(159,18,57,.18))}

/* cover / section */
.split{display:grid;grid-template-columns:1fr .82fr;gap:34px;flex:1;align-items:center}
.panel{display:flex;align-items:flex-end;justify-content:center}
.panel img{max-width:100%;max-height:100%;object-fit:contain;display:block;
  filter:drop-shadow(0 16px 24px rgba(159,18,57,.18))}
.sec-no{font-size:132px;font-weight:800;color:var(--soft);line-height:1;letter-spacing:-.02em}
.sec-name{font-size:94px;font-weight:800;margin:0;line-height:1.04}
.sec-points{margin:16px 0 0;padding-left:1.1em;color:var(--muted);font-size:27px;line-height:1.5;font-weight:600}

/* agenda */
.ag-list{margin-top:10px;border-top:2px solid var(--line)}
.ag{display:grid;grid-template-columns:84px 1fr;gap:16px;padding:6px 0;border-bottom:2px solid var(--line);align-items:baseline}
.ag b{font-size:36px;color:#cf8b9c;font-weight:800;line-height:1}
.ag h3{margin:0;font-size:31px;font-weight:800;line-height:1.18}
.ag p{margin:2px 0 0;font-size:24px;color:var(--muted);line-height:1.26;font-weight:600}

/* prodgrid */
.pgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:14px}
.pg{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 10px 8px;text-align:center;
  display:flex;flex-direction:column;align-items:center}
.pg-img{height:108px;display:flex;align-items:center;justify-content:center}
.pg-img img{max-height:108px;max-width:100%;object-fit:contain}
.pg-n{font-size:23px;font-weight:800;line-height:1.2;margin-top:4px;min-height:56px;
  display:flex;align-items:center;justify-content:center}
.pg-c{font-size:34px;font-weight:800;color:var(--rose);line-height:1.1}

/* combo */
.cbs{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px}
.cb{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 18px 18px}
.cb-img{height:150px;display:flex;align-items:center;justify-content:center}
.cb-img img{max-height:150px;max-width:100%;object-fit:contain}
.cb h3{margin:10px 0 0;font-size:29px;font-weight:800;line-height:1.25;color:var(--rose)}
.cb p{margin:6px 0 0;font-size:23px;color:var(--muted);line-height:1.38;font-weight:600}

/* gear */
.gear{display:grid;grid-template-columns:520px 1fr;gap:30px;margin-top:16px;align-items:start;flex:1;min-height:0}
.gear-photo{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#fff}
.gear-photo img{width:100%;display:block;border-radius:14px}
.ticklist{list-style:none;margin:0;padding:0}
.ticklist li{display:flex;gap:12px;font-size:29px;line-height:1.35;font-weight:600;padding:7px 0;
  border-bottom:1px solid var(--line)}
.ticklist .tick{color:var(--rose);font-weight:800;flex:0 0 auto}

/* why / weigh */
.why-wrap{display:grid;grid-template-columns:1fr 300px;gap:26px;margin-top:10px;flex:1;align-items:center;min-height:0}
.biglist{list-style:none;margin:0;padding:0}
.biglist li{position:relative;padding-left:32px;font-size:30px;line-height:1.38;font-weight:700;margin:10px 0}
.biglist li:before{content:"";position:absolute;left:0;top:.45em;width:14px;height:14px;border-radius:50%;background:var(--rose)}
.why-photo{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#fff}
.why-photo img{width:100%;display:block;max-height:300px;object-fit:contain}

/* rule (2 cards + photo) */
.rulewrap{display:grid;grid-template-columns:1fr 500px;gap:26px;margin-top:14px;flex:1;align-items:start;min-height:0}
.rwrap{display:flex;flex-direction:column;gap:16px}
.rc{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.rc h3{margin:0 0 8px;font-size:30px;font-weight:800;color:var(--rose)}
.rc ul{margin:0;padding-left:1.05em}
.rc li{font-size:27px;line-height:1.4;font-weight:600;margin:6px 0}
.rphoto{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#fff;align-self:center}
.rphoto img{width:100%;display:block}
.angwrap{display:grid;grid-template-columns:1fr 430px;gap:24px;margin-top:12px;flex:1;align-items:center;min-height:0}
.cap{margin:8px 0 0;text-align:center;font-size:20px;color:var(--muted);font-weight:700}
.angs{grid-template-columns:1fr 1fr;margin-top:0}

/* angles */
.angs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:22px}
.ang{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 8px;text-align:center}
.ang b{display:block;font-size:40px;color:var(--soft);line-height:1;font-weight:800}
.ang span{display:block;font-size:40px;font-weight:800;margin-top:6px}
.angnote{display:flex;gap:18px;align-items:center;margin-top:20px;background:var(--card);
  border:1px solid var(--line);border-radius:16px;padding:12px 18px}
.angnote img{height:78px;width:auto;display:block}
.angnote p{margin:0;font-size:28px;font-weight:600;line-height:1.38;color:var(--ink)}

/* cutouts */
.tags{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.slide.cut .foot{margin-top:16px}
.tag{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:10px 20px;
  font-size:28px;font-weight:700;line-height:1.2}

/* shots */
.shotwrap{display:grid;grid-template-columns:1fr 420px;gap:24px;margin-top:14px;flex:1;align-items:center;min-height:0}
.shotlist{list-style:none;margin:0;padding:0}
.shotlist li{display:flex;gap:14px;align-items:baseline;font-size:30px;font-weight:700;line-height:1.35;margin:11px 0}
.shotlist b{color:var(--rose);font-size:30px;flex:0 0 auto}
.shotphoto{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#fff}
.shotphoto img{width:100%;display:block}

/* diet8 */
.d8grid{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(2,1fr);gap:14px;margin-top:16px;flex:1;min-height:0}
.d8{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px 14px;
  display:flex;align-items:center;gap:12px}
.d8 img{width:86px;height:86px;object-fit:contain;flex:0 0 auto}
.d8 h3{margin:0;font-size:36px;font-weight:800;color:var(--rose);line-height:1.1}
.d8 p{margin:3px 0 0;font-size:22px;color:var(--muted);font-weight:600;line-height:1.3}

/* checklist */
.checklist{list-style:none;margin:16px 0 0;padding:0;columns:2;column-gap:34px}
.checklist li{break-inside:avoid;display:flex;gap:12px;align-items:flex-start;font-size:29px;
  font-weight:700;line-height:1.3;padding:9px 0;border-bottom:1px solid var(--line)}
.checklist .box{flex:0 0 auto;width:26px;height:26px;border:3px solid var(--rose);border-radius:6px;margin-top:2px}

/* close */
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.card .no{font-size:42px;font-weight:800;color:var(--soft);line-height:1;margin-bottom:8px}
.card h3{margin:0 0 8px;font-size:32px;line-height:1.2}
.card p{margin:0;color:var(--muted);font-size:26px;line-height:1.4;font-weight:600}

#hud{position:fixed;left:0;right:0;bottom:0;height:3px;background:rgba(159,18,57,.12);z-index:9}
#bar{height:100%;width:0;background:var(--rose);transition:width .25s ease}
#cnt{position:fixed;right:18px;bottom:14px;font-size:14px;color:#8a7a7e;z-index:9;font-variant-numeric:tabular-nums}
#hint{position:fixed;left:18px;bottom:12px;font-size:12px;color:#a39296;z-index:9}
.zones{position:absolute;inset:0;display:flex;z-index:5}
.zone{flex:1}
.zone.prev{flex:.32}
"""

TAIL = """</div></div><div id="hud"><div id="bar"></div></div><div id="cnt">1 / __N__</div>
<div id="hint">← → 換頁　·　f 全螢幕　·　手機可左右滑　·　<a href="健管前準備-學員版.pdf" target="_blank" style="color:#9f1239">下載 PDF</a></div>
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

HEAD = """<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>健管前準備 · 開始 45 天前，先把這 5 件事準備好</title>
<meta name="robots" content="noindex,nofollow">
<style>__CSS__</style></head><body><div id="fit"><div id="stage">
<div class="zones"><div class="zone prev"></div><div class="zone next"></div></div>
"""


def main():
    body = "".join(render(s) for s in SLIDES)
    html = HEAD.replace("__CSS__", CSS) + body + TAIL.replace("__N__", str(len(SLIDES)))
    OUT.write_text(html, encoding="utf-8")
    print(f"{len(SLIDES)} 頁 → {OUT}（{len(html):,} 字元）")
    for n, s in enumerate(SLIDES, 1):
        print(f"  {n:2d}. {s['t']:9s} {(s.get('h1') or s.get('name') or '')[:40]}")


if __name__ == "__main__":
    main()
