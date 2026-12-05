#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《先說服自己，再開口》5 頁網頁簡報 — 第一人稱版（不用傅後堅的經歷）。
模板：歸藏的 guizang-ppt-skill（風格 A 電子雜誌風 / kraft-paper），純本機、零 API。
"""
import glob
import itertools
import pathlib
import re
import shutil

SKILL_ROOT = pathlib.Path(glob.glob("/data/tmp/gzp-test/guizang-ppt-skill-*")[0])
OUT = pathlib.Path("/data/Hermes/border/work/decks/xinxi-share/web")
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "assets").mkdir(exist_ok=True)

shutil.copy2(SKILL_ROOT / "assets/template.html", OUT / "index.html")
shutil.copy2(SKILL_ROOT / "assets/motion.min.js", OUT / "assets/motion.min.js")

html = (OUT / "index.html").read_text(encoding="utf-8")
html = html.replace("<title>[必填] 替换为 PPT 标题 · Deck Title</title>",
                    "<title>先說服自己，再開口 · 個人經驗分享</title>")
html = html.replace(
    '<html lang="zh-CN" data-family="magazine" data-medium="slide" data-theme="ink-classic">',
    '<html lang="zh-TW" data-family="magazine" data-medium="slide" data-theme="kraft-paper">')

SLIDES = """
<!-- ===== 01 封面 ===== -->
<section class="slide hero dark" data-slide-id="cover">
  <div class="chrome">
    <div>給想發展安麗事業的你 · 第一課</div>
    <div>內部分享 · 2026</div>
  </div>
  <div class="frame" style="display:grid; gap:4vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>先說服自己</div>
    <h1 class="h-hero" data-anim>先說服自己，再開口</h1>
    <h2 class="h-sub" data-anim>我不是被誰說服的，我是被自己說服的</h2>
    <p class="lead" style="max-width:58vw" data-anim>
      這幾年帶人，我看到最常卡住的地方不是不夠努力，是順序反了。
      這五頁只講一件事：你相不相信你自己講的那句話。
    </p>
    <div class="meta-row" data-anim>
      <span>內部分享</span><span>·</span><span>個人經驗分享</span><span>·</span><span>2026</span>
    </div>
  </div>
  <div class="foot">
    <div>個人經驗分享 · 非官方出版品</div>
    <div>第一課 · 信心</div>
  </div>
</section>

<!-- ===== 02 三句話 ===== -->
<section class="slide light" data-slide-id="three-sentences">
  <div class="chrome">
    <div>我最常聽到的三句話</div>
    <div>Act I · 02 / 05</div>
  </div>
  <div class="frame" style="padding-top:2.4vh">
    <div class="kicker" data-anim>不是市場的問題。</div>
    <h2 class="h-xl" data-anim>想放棄的人，很少是因為不努力</h2>
    <p class="lead" style="margin-bottom:1.6vh" data-anim>這三句幾乎每週都會出現，背後其實是同一件事。</p>

    <div class="grid-3" style="margin-top:1.4vh; gap:1.8vw">
      <div class="stat-card" data-anim style="padding:2vh 1.4vw; border-top:2px solid var(--accent)">
        <div class="stat-label">01 · 最常聽到</div>
        <div style="font-family:var(--serif-zh); font-size:1.66vw; line-height:1.5; margin:1vh 0 1.2vh">
          「我不知道要跟他們講什麼。」
        </div>
        <div class="stat-note" style="font-size:1.02vw">其實是：一講就心虛。</div>
      </div>
      <div class="stat-card" data-anim style="padding:2vh 1.4vw; border-top:2px solid var(--accent)">
        <div class="stat-label">02 · 最常聽到</div>
        <div style="font-family:var(--serif-zh); font-size:1.66vw; line-height:1.5; margin:1vh 0 1.2vh">
          「東西很好，可是太貴了。」
        </div>
        <div class="stat-note" style="font-size:1.02vw">其實是：自己沒用出結果。</div>
      </div>
      <div class="stat-card" data-anim style="padding:2vh 1.4vw; border-top:2px solid var(--accent)">
        <div class="stat-label">03 · 最常聽到</div>
        <div style="font-family:var(--serif-zh); font-size:1.66vw; line-height:1.5; margin:1vh 0 1.2vh">
          「我身邊沒有人需要這個。」
        </div>
        <div class="stat-note" style="font-size:1.02vw">其實是：怕再被拒絕一次。</div>
      </div>
    </div>

    <p class="lead" style="margin-top:3vh; font-size:1.28vw">
      拆到最後，剩下的不是技巧問題，是：<strong>你信不信你自己講的那句話。</strong>
    </p>
  </div>
  <div class="foot">
    <div>別人聽不聽得進去，不在你講得多好，在你信幾分</div>
    <div>Act I · The Pattern</div>
  </div>
</section>

<!-- ===== 03 金句 ===== -->
<section class="slide dark" data-slide-id="spark-vs-belief" data-animate="quote">
  <div class="chrome">
    <div>兩種相信</div>
    <div>Act I · 03 / 05</div>
  </div>
  <div class="frame" style="display:grid; gap:4.6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>我不是說興奮不好，我是說它不夠用</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:4.1vw; line-height:1.35; letter-spacing:-.01em; max-width:80vw">
      <span data-anim="line" style="display:block">「興奮，是別人幫你點的火；</span>
      <span data-anim="line" style="display:block">相信，是你自己燒起來的。」</span>
    </blockquote>
    <p class="lead" style="max-width:56vw; opacity:.7" data-anim>
      所以你會看到：被鼓勵完那一週很猛，第三週就沒消息了。
    </p>
    <div class="meta-row" data-anim>
      <span>我自己的觀察</span><span>·</span><span>不是天生的，是查完之後長出來的</span>
    </div>
  </div>
  <div class="foot">
    <div>如果你現在在左邊，不要自責——先承認，才有機會換到右邊</div>
    <div>Act I · The Core</div>
  </div>
</section>

<!-- ===== 04 五件查證 ===== -->
<section class="slide light" data-slide-id="five-checks" data-animate="pipeline">
  <div class="chrome">
    <div>我怎麼說服自己</div>
    <div>Act II · 04 / 05</div>
  </div>
  <div class="frame">
    <div class="kicker">信心不是禱告來的。</div>
    <h2 class="h-xl">我沒有變得更會講，我只是查完了</h2>
    <div class="pipeline-section">
      <div class="pipeline-label">五件事 · 一格一格查出來</div>
      <div class="pipeline">
        <div class="step" data-anim="step">
          <div class="step-nb">01</div>
          <div class="step-title">產品</div>
          <div class="step-desc">用滿一個月，寫下三個身體感覺</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">02</div>
          <div class="step-title">制度</div>
          <div class="step-desc">自己算一次獎金，算到能講給人聽懂</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">03</div>
          <div class="step-title">公司</div>
          <div class="step-desc">看規模、看歷史、看爭議，正反都看</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">04</div>
          <div class="step-title">人</div>
          <div class="step-desc">找做五年、十年還在的人，問他為什麼還在</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">05</div>
          <div class="step-title">自己</div>
          <div class="step-desc">寫下「我為什麼要做」，貼在每天看得到的地方</div>
        </div>
      </div>
    </div>
  </div>
  <div class="foot">
    <div>這五件沒有一件在說服別人，全部都在讓自己閉嘴</div>
    <div>Act II · Verification</div>
  </div>
</section>

<!-- 架構參考：傅後堅《天龍八部》第 1 步「相信（說服自己）」——
     只借用敘事順序（三句話→兩種相信→查證→順序→提問），
     所有內容、例子、語氣皆為個人經驗改寫，未引用其原話、也未使用其經歷。 -->

<!-- ===== 05 收束提問 ===== -->
<section class="slide hero light" data-slide-id="closing-question">
  <div class="chrome">
    <div>留給你的問題</div>
    <div>05 / 05</div>
  </div>
  <div class="frame" style="display:grid; gap:7vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>The Question</div>
    <h1 class="h-hero" style="font-size:6.2vw; line-height:1.18">
      <span data-anim style="display:block">你上一次下決定，</span>
      <span data-anim style="display:block">是因為氣氛，</span>
      <span data-anim style="display:block">還是我查過了？</span>
    </h1>
    <p class="lead" style="max-width:52vw" data-anim>
      這題最誠實，也最痛。查完之後要不要做，那是你的決定——但至少不要在心虛的狀態下開始。
    </p>
  </div>
  <div class="foot">
    <div>個人經驗分享 · 非官方出版品 · 不作為招募或廣告素材</div>
    <div>— · —</div>
  </div>
</section>
"""

assert "<!-- SLIDES_HERE -->" in html
html = html.replace("<!-- SLIDES_HERE -->", SLIDES)

NOTES = """const SPEAKER_NOTES = [
  {
    id: 'cover', title: '先說服自己，再開口', section: '開場', minutes: 1.0,
    purpose: '定調：今天不講技巧，講你自己的狀態',
    talk: [
      '開場先講你自己的狀態，不要一上台就講道理',
      '可以這樣開：今天不講技巧，也不講怎麼約人，只講一件事——你相不相信你自己講的那句話',
      '講完停三秒，讓大家想一下再翻頁'
    ],
    transition: '先讓他們意識到「這句話我好像也有」，再進下一頁',
    delivery: '語氣放慢，這句是整場的定調'
  },
  {
    id: 'three-sentences', title: '想放棄的人，很少是因為不努力', section: '三句話', minutes: 1.5,
    purpose: '把抱怨翻譯成心裡那句話，讓台下發現不只自己這樣',
    talk: [
      '這三句幾乎每週都會聽到，不要急著反駁「不是這樣」',
      '要順著講：對，我一開始也這樣想——然後把話翻成心裡那句',
      '這一頁的目的不是說服，是讓他們發現「原來不只我這樣」'
    ],
    transition: '既然不是市場問題，那是哪裡有問題？下一頁給答案',
    interaction: '問台下：這三句，你講過哪一句？'
  },
  {
    id: 'spark-vs-belief', title: '興奮和相信是兩件事', section: '兩種相信', minutes: 1.0,
    purpose: '把「被點燃」和「自己燒起來」分清楚，這句是整場最實用的一句',
    talk: [
      '念完停兩秒，不要急著解釋',
      '補一句：被鼓勵完那一週最猛，第三週就沒消息了',
      '提醒：右邊那種相信不是天生的，是被拒絕、被問倒、回去查完之後長出來的'
    ],
    transition: '那要怎麼讓自己燒起來？下一頁是具體動作',
    delivery: '這兩句用念的，不要用講的'
  },
  {
    id: 'five-checks', title: '我沒有變得更會講，我只是查完了', section: '五件查證', minutes: 2.5,
    purpose: '把抽象的信心變成五個可以今晚就開始的動作',
    talk: [
      '五件按順序點亮：產品、制度、公司、人、自己',
      '特別講第 5 件：寫下來貼著，人在低潮時不會記得當初的決定，只會記得那張紙',
      '這五件沒有一件在說服別人，全部都在讓自己閉嘴',
      '帶新人第一句我都問：這五件你做完了沒？'
    ],
    transition: '五件都做完，順序自然就對了——這才是重點',
    interaction: '現場問：這五件，你已經做完幾件？'
  },
  {
    id: 'closing-question', title: '是因為氣氛，還是我查過了？', section: '收束', minutes: 1.0,
    purpose: '把判斷權交回台下，結束在這個問題上',
    talk: [
      '這頁留白，讓現場安靜十秒，讓大家真的在心裡回答',
      '這題最痛：如果上次加入或升級是因為現場氣氛，那就承認，承認不是丟臉',
      '最後一句要慢：查完之後要不要做，那是你的決定'
    ],
    transition: '結束，開放提問；不要再補話',
    delivery: '問完就停，讓那句留在空氣裡'
  }
];
"""
html, n = re.subn(r"const SPEAKER_NOTES = \[.*?\n\];\n", NOTES, html, flags=re.S)
assert n == 1, f"SPEAKER_NOTES 替換 {n} 次"

(OUT / "index.html").write_text(html, encoding="utf-8")

ids = re.findall(r'data-slide-id="([^"]+)"', html)
themes = [t for t in re.findall(r'<section class="slide ([^"]+)"', html) if t != "..."]
note_ids = re.findall(r"id: '([^']+)', title", html)
print(f"寫入 {OUT/'index.html'}（{len(html):,} 字元）")
print("剩餘 [必填]:", len(re.findall(r"\[必填\]", html)))
print("頁數:", len(ids), ids)
print("主題節奏:", themes)
print("備註對齊:", note_ids == ids)
print("最長同主題連續:", max(len(list(g)) for _, g in itertools.groupby(themes)))
print("禁用詞檢查（不應出現傅後堅的經歷）:",
      {w: html.count(w) for w in ["傅後堅", "陳觀田", "Dr. Gerald", "1977", "1978", "天龍八部"]})
