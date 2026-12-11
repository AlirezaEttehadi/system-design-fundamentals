---
theme: default
title: Lambda Architecture
info: |
  Lambda Architecture: Batch Accuracy Meets Stream Freshness — System Design
  Fundamentals, Session 135. A Persian-narrated educational video covering the
  freshness–accuracy trade-off, master dataset, batch/speed/serving layers,
  cutoffs and query merging, merge semantics beyond addition, correction limits,
  operational duplication, shared-logic APIs, Kappa comparison, and a decision
  guide. Running example: video view counts. All slide text is English;
  speaker notes are Persian.
highlighter: shiki
colorSchema: dark
transition: fade
clickAnimation: fade-in
lineNumbers: false
drawings:
  persist: false
canvasWidth: 980
aspectRatio: 16/9
fonts:
  sans: Outfit
  serif: Fraunces
  mono: JetBrains Mono
presenter: true
record: dev
twoslash: false
wakeLock: true
duration: 14min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Lambda Architecture — Batch Accuracy Meets Stream Freshness
  ogDescription: Three layers, one event history, and a deliberate complexity trade-off
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 135</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Processing</div>
<h1 style="font-size: 1.65rem; line-height: 1.12">Lambda Architecture<br><span style="color:#f4c14a">Batch Accuracy Meets Stream Freshness</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Three layers, one event history, and a deliberate complexity trade-off
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="150" y="12" width="160" height="44" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">View events</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="200" :y1="66" :x2="100" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="260" :y1="66" :x2="360" :y2="110" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="20" y="120" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="100" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Batch path</text>
    <text x="100" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">history recompute</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="280" y="120" width="160" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="360" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Speed path</text>
    <text x="360" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">recent events</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="100" :y1="200" :x2="200" :y2="235" color="#3a4d68" :width="2" />
    <ScArrow :x1="360" :y1="200" :x2="260" :y2="235" color="#3a4d68" :width="2" />
    <rect x="140" y="240" width="180" height="44" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="230" y="268" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Serving layer</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سی و پنجم ⁨System Design Fundamentals⁩. موضوع امروز ⁨Lambda Architecture⁩ه: دقت ⁨batch⁩ کنار تازگی ⁨stream⁩.

فرض کنید یه پلتفرم ویدیو که می‌خواد تعداد بازدید هر ویدیو رو نشون بده. محصول هم به عدد نسبتاً دقیق نیاز داره، هم به به‌روزرسانی نزدیک به لحظه. فقط ⁨batch⁩ اغلب تازگی رو قربانی می‌کنه. فقط ⁨streaming⁩ هم صحت رو سخت‌تر می‌کنه. ⁨Lambda⁩ این دو مسیر رو روی یه تاریخچه‌ی رویداد موازی می‌کنه، با هزینه‌ی پیچیدگی که باید آگاهانه انتخابش کنید. توی این دوازده تا پانزده دقیقه‌ی بعدی سه لایه، برش زمانی، ادغام نتیجه‌ها، و مقایسه‌ی ⁨Kappa⁩ رو با همین مثال بازدید می‌ریم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Freshness vs Accuracy</div>

# The Freshness–Accuracy Trade-Off

<div class="sc-lead">Neither batch nor stream alone always meets the product need</div>

<div class="sc-grid-2 mt-4">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#99f6e4">Batch</div>
    <div class="sc-card-sub mt-3">Accurate recomputation from recorded history</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; color:#fecaca">Results may be hours old</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#fde68a">Streaming</div>
    <div class="sc-card-sub mt-3">Near-real-time updates as events arrive</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; color:#fecaca">Late events · retries · bugs complicate correctness</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

روی اسلاید دو قطب رو می‌بینید. ⁨Batch⁩ می‌تونه از تاریخچه‌ی ثبت‌شده دوباره حساب کنه و برای گزارش‌های تاریخی خیلی قویه. ولی نتیجه‌ش ممکنه چند ساعت عقب باشه. برای شمارنده‌ی زنده‌ی بازدید، اون تأخیر اغلب قابل قبول نیست.

⁨Streaming⁩ به‌روزرسانی نزدیک به لحظه می‌ده، ولی رویداد دیررس، تلاش مجدد، و باگ منطق، صحت رو پیچیده می‌کنن. سؤال ⁨Lambda⁩ همینه: می‌شه تازگی و دقت تاریخی رو با هم داشت، بدون اینکه بگیم یکی از دو مسیر به‌تنهایی همیشه کافیه؟ اسلاید بعد تعریف معماری رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition</div>

# What Is Lambda Architecture?

<div class="sc-lead">Parallel batch and streaming pipelines over the same underlying event history</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="280" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="160" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Batch Layer</text>
    <text x="160" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Recompute history</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="320" y="40" width="280" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="85" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Speed Layer</text>
    <text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Process recent events</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="40" width="280" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="760" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Serving Layer</text>
    <text x="760" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Expose and combine</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Introduced by Nathan Marz · described in Big Data with James Warren</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Lambda Architecture⁩ یعنی دو تا ⁨pipeline⁩ موازی روی همون تاریخچه‌ی رویداد زیرین. لایه‌ی ⁨Batch⁩ تاریخ رو بازمحاسبه می‌کنه. لایه‌ی ⁨Speed⁩ رویدادهای اخیر رو سریع پردازش می‌کنه. لایه‌ی ⁨Serving⁩ نتیجه‌ها رو برای پرس‌وجو در دسترس می‌ذاره و در صورت نیاز ترکیب می‌کنه.

این الگو رو ⁨Nathan Marz⁩ معرفی کرد و توی کتاب ⁨Big Data⁩ با ⁨James Warren⁩ شرحش داد. ایده‌ی مرکزی «دو منبع حقیقت جدا» نیست. یه تاریخچه‌ی رویداده، با دو نمای محاسباتی که نقش‌شون فرق داره. قدم بعدی: چرا باید خودِ رویدادها رو نگه داریم، نه فقط شمارنده.

</div>
-->

---
layout: default
class: sc
section: Master Dataset
---

<div class="sc-kicker">Immutable History</div>

# Preserve Events: The Master Dataset

<div class="sc-lead">Append raw views — a mutable counter alone cannot explain an incorrect total</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">view event</text>
    <text x="120" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">video_id · user_id · ts</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="20" y="140" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="175" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">view event</text>
    <text x="120" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">video_id · user_id · ts</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="240" :y1="120" :x2="340" :y2="120" color="#5eead4" :width="2" flow />
    <rect x="360" y="55" width="260" height="130" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="490" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Master Dataset</text>
    <text x="490" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">append-only event history</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="640" :y1="120" :x2="720" :y2="120" color="#fb7185" :width="2" dashed />
    <rect x="740" y="55" width="160" height="130" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="820" y="105" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Counter only</text>
    <text x="820" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">views = 1,050,000</text>
    <text x="820" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no event audit trail</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی مثال بازدید ویدیو، هر رویداد خام شامل ⁨video_id⁩، ⁨user_id⁩ و ⁨timestamp⁩ه و به ⁨Master Dataset⁩ فقط اضافه می‌شه، بازنویسی نمی‌شه. این تاریخچه‌ی ⁨append-only⁩ پایه‌ی بازپردازشه.

اگه فقط یه شمارنده‌ی تغییرپذیر نگه دارید و عدد اشتباه بشه، نمی‌دونید کدوم رویدادها اون مجموع رو ساختن. با نگه داشتن رویداد اصلی می‌تونید منطق رو درست کنید و دوباره حساب کنید. به شرطی که خودِ رویدادها درست ثبت شده باشن و در دسترس باشن. لایه‌ی ⁨batch⁩ دقیقاً روی همین مجموعه کار می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Batch Layer
---

<div class="sc-kicker">Batch Layer</div>

# The Batch Layer Recomputes History

<div class="sc-lead">Periodic jobs over recorded events — rebuildable after a bug or failed run</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="70" width="200" height="100" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="130" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Master Dataset</text>
    <text x="130" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:12px">all view events</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="250" :y1="120" :x2="330" :y2="120" color="#5eead4" :width="2" flow />
    <rect x="350" y="55" width="230" height="130" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="465" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Batch Job</text>
    <text x="465" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">group by video_id</text>
    <text x="465" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">count events</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="600" :y1="120" :x2="680" :y2="120" color="#5eead4" :width="2" flow />
    <rect x="700" y="70" width="190" height="100" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="795" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Batch View</text>
    <text x="795" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:12px">per-video counts</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Example tech: Hadoop MapReduce · Apache Spark</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لایه‌ی ⁨Batch⁩ به‌صورت دوره‌ای روی رویدادهای ثبت‌شده اجرا می‌شه. ⁨Master Dataset⁩ رو می‌خونه، بر اساس ⁨video_id⁩ گروه‌بندی می‌کنه، می‌شماره، و یه ⁨Batch View⁩ منتشر می‌کنه. اگه منطق باگ داشته باشه یا ⁨job⁩ شکست بخوره، می‌تونید ⁨job⁩ رو درست کنید و خروجی رو از نو بسازید، چون ورودی خام هنوز هست.

تکنولوژی‌های نمونه توی درس ⁨Hadoop MapReduce⁩ و ⁨Apache Spark⁩ هستن. الزام معماری به یه موتور خاص نیست. نکته‌ی مهم بعدی اینه که حتی وقتی ⁨job⁩ تموم می‌شه، نمای ⁨batch⁩ لزوماً تا «همین لحظه» کامل نیست.

</div>
-->

---
layout: default
class: sc
section: Batch Layer
---

<div class="sc-kicker">Batch Cutoff</div>

# The Batch Gap

<div class="sc-lead">Job finish time ≠ the time through which the view’s input is represented</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="80" x2="860" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <text x="60" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">Event arrival timeline</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <circle cx="140" cy="80" r="8" fill="#5eead4" />
    <circle cx="260" cy="80" r="8" fill="#5eead4" />
    <circle cx="380" cy="80" r="8" fill="#5eead4" />
    <circle cx="500" cy="80" r="8" fill="#f4c14a" />
    <circle cx="620" cy="80" r="8" fill="#f4c14a" />
    <circle cx="740" cy="80" r="8" fill="#f4c14a" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <line x1="400" y1="50" x2="400" y2="200" stroke="#a5b4fc" stroke-width="2" stroke-dasharray="6 5" />
    <text x="400" y="230" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Cutoff 12:00</text>
    <rect x="80" y="110" width="300" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="230" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Batch starts 12:00 · reads through cutoff</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="480" y="110" width="340" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="650" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Events keep arriving during the job</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="200" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Finished at 14:00 — still missing post-cutoff events</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨job⁩ ⁨batch⁩ ساعت دوازده شروع می‌شه و ورودی رو تا یه ⁨cutoff⁩ مشخص می‌خونه. در طول اجرای ⁨job⁩، تا ساعت دو، رویدادهای جدید همچنان میان. وقتی ⁨job⁩ تموم می‌شه، نمای منتشرشده رویدادهای بعد از اون برش رو نداره.

پس زمان تموم شدن ⁨job⁩ رو با «تا چه زمانی داده توی نما بازنمایی شده» قاطی نکنید. تازه‌ترین ⁨Batch View⁩ ذاتاً از فعالیت زنده عقب‌تره. لایه‌ی ⁨Speed⁩ برای پر کردن همین فاصله‌ی اخیر طراحی شده.

</div>
-->

---
layout: default
class: sc
section: Speed Layer
---

<div class="sc-kicker">Speed Layer</div>

# The Speed Layer Handles Recent Events

<div class="sc-lead">Low-latency path for events after the batch cutoff — without rescanning all history</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="100" width="130" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="85" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Events</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="160" :y1="120" :x2="240" :y2="70" color="#5eead4" :width="2" />
    <ScArrow :x1="160" :y1="150" :x2="240" :y2="200" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="250" y="30" width="200" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="350" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Master Dataset</text>
    <text x="350" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retained history</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="250" y="170" width="200" height="70" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="350" y="200" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Apache Kafka</text>
    <text x="350" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stream feed</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="470" :y1="205" :x2="540" :y2="205" color="#f4c14a" :width="2" flow />
    <rect x="560" y="155" width="160" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="640" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Speed Layer</text>
    <text x="640" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">after cutoff</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="740" :y1="205" :x2="800" :y2="205" color="#f4c14a" :width="2" />
    <rect x="810" y="170" width="90" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="855" y="210" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">RT view</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <text x="460" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Storm (original) · Flink · Kafka Streams · Spark Structured Streaming</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویدادها دو مسیر می‌گیرن. یکی توی ⁨Master Dataset⁩ حفظ می‌شه. یکی دیگه از طریق ⁨Apache Kafka⁩ به پردازشگر جریان می‌ره تا نمای بلادرنگ برای رویدادهای بعد از ⁨cutoff⁩ لایه‌ی ⁨batch⁩ ساخته بشه. لایه‌ی سرعت کل تاریخ رو دوباره اسکن نمی‌کنه. فقط پنجره‌ی اخیر رو نگه می‌داره تا تأخیر پایین بمونه.

توی طراحی اولیه اغلب از ⁨Storm⁩ اسم برده می‌شد. گزینه‌های امروزی که درس ذکر می‌کنه شامل ⁨Apache Flink⁩، ⁨Kafka Streams⁩ و ⁨Spark Structured Streaming⁩ هستن. اینا نمونه‌ان، فهرست اجباری نیستن. حالا دقیق‌تر می‌شیم: نمای بلادرنگ نسبت به چه برشی تعریف می‌شه؟

</div>
-->

---
layout: default
class: sc
section: Speed Layer
---

<div class="sc-kicker">Relative Window</div>

# The Real-Time View Is Relative to a Cutoff

<div class="sc-lead">Speed covers the portion of history not yet in the current batch view</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="60" width="360" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="220" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">batch_view</text>
    <text x="220" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">events through 12:00</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <line x1="420" y1="40" x2="420" y2="220" stroke="#a5b4fc" stroke-width="2" stroke-dasharray="6 5" />
    <text x="420" y="30" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">cutoff</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="440" y="60" width="360" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="620" y="110" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">real_time_view</text>
    <text x="620" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">events after 12:00</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Next batch finishes → cutoff advances → speed window shrinks forward</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نمای سرعت یه مجموعه‌ی بی‌ربط نیست. بخشی از همون تاریخچه‌ی رویداده که هنوز داخل ⁨Batch View⁩ فعلی نیست. اگه ⁨batch_view⁩ رویدادها رو تا ساعت دوازده پوشش بده، ⁨real_time_view⁩ باید رویدادهای بعد از همون دوازده رو پوشش بده.

وقتی ⁨job⁩ بعدی ⁨batch⁩ تموم می‌شه، ⁨cutoff⁩ جلو می‌ره و پنجره‌ی سرعت هم جلو میاد. اگه این هماهنگی نباشه، یا رویداد جا می‌مونه یا دوبار شمرده می‌شه. لایه‌ی ⁨Serving⁩ جاییه که این دو نما برای اپ قابل پرس‌وجو می‌شن.

</div>
-->

---
layout: default
class: sc
section: Serving
---

<div class="sc-kicker">Serving Layer</div>

# Serving Layer: Make Results Queryable

<div class="sc-lead">Low-latency lookups for applications — tools are examples, not requirements</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="380" height="160" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Batch serving store</text>
    <text x="230" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Bulk-loaded · indexed by video_id</text>
    <text x="230" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. Cassandra · HBase · Druid</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="40" width="380" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="85" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Real-time serving store</text>
    <text x="690" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Frequently changing recent counts</text>
    <text x="690" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. Redis · Cassandra</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نقش لایه‌ی ⁨Serving⁩ اینه که نتیجه‌ها رو برای پرس‌وجوی کم‌تأخیر اپ آماده کنه. معمولاً دو تا فروشگاه می‌بینید. یکی برای نمای ⁨batch⁩ که به‌صورت انبوه بارگذاری و با ⁨video_id⁩ ایندکس می‌شه. یکی برای شمارش‌های اخیر که مکرر تغییر می‌کنن.

درس از ⁨Cassandra⁩، ⁨HBase⁩ و ⁨Druid⁩ برای سروینگ ⁨batch⁩، و از ⁨Redis⁩ یا ⁨Cassandra⁩ برای وضعیت پرتغییر اسم می‌بره. همه به‌عنوان مثال. معماری به این ابزارها گره نخورده. مهم اینه که خوندن برای اپ سریع و قابل ترکیب باشه. اسلاید بعد خودِ پرس‌وجو رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Serving
---

<div class="sc-kicker">Query Merge</div>

# The Query Combines Both Views

<div class="sc-lead">Fresh answer without rescanning the full event history</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="40" width="240" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Batch view</text>
    <text x="180" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">1,000,000</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="340" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:28px" font-weight="800">+</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="390" y="40" width="240" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="510" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Real-time view</text>
    <text x="510" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">50,000</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="670" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:28px" font-weight="800">=</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="710" y="40" width="180" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="800" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Displayed</text>
    <text x="800" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">1,050,000</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="180" y="180" width="560" height="50" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="212" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Ranges must share a consistent cutoff</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای یه شمارنده‌ی ساده، پرس‌وجو می‌تونه این‌طور باشه: از نمای ⁨batch⁩ یک میلیون، از نمای بلادرنگ پنجاه‌هزار، و عدد نمایش‌داده‌شده یک میلیون و پنجاه‌هزار. لایه‌ی سروینگ بدون اسکن دوباره‌ی کل تاریخچه‌ی رویداد، یه نتیجه‌ی تازه می‌ده.

شرط حیاتی روی اسلاید رو ببینید: بازه‌ها باید ⁨cutoff⁩ سازگار داشته باشن. اگه هر دو بازه یه رویداد رو پوشش بدن، دوبار می‌شمارید. اگه بینشون شکاف باشه، رویداد جا می‌مونه. برای شمارنده این جمع ساده کار می‌کنه. ولی همه‌ی پرس‌وجوها این‌طور نیستن.

</div>
-->

---
layout: default
class: sc
section: Serving
---

<div class="sc-kicker">Merge Semantics</div>

# Merging Is Not Always Addition

<div class="sc-lead">Query meaning decides how the two views combine</div>

<table class="sc-table mt-4" style="font-size:0.82rem">
  <thead>
    <tr>
      <th style="width:22%">Metric</th>
      <th>Why simple merge fails or needs care</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#99f6e4">Count</td>
      <td>Batch count + recent count can work when ranges are disjoint</td>
    </tr>
    <tr class="sc-in" style="--d:.14s">
      <td style="color:#fde68a">Top-N</td>
      <td>Two local top-ten lists may omit an item that belongs in the global top ten</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#c7d2fe">Unique viewers</td>
      <td>Users appearing in both ranges must not be counted twice</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

معناشناسی پرس‌وجو تعیین می‌کنه نماها چطور ترکیب بشن. برای شمارنده‌ی بازدید، اگه بازه‌ها جدا باشن، جمع می‌تونه درست باشه. ولی برای ⁨Top-N⁩، دو فهرست محلیِ «ده‌تای برتر» ممکنه آیتمی رو جا بندازن که توی ده‌تای سراسری جا داره. فقط با چسبوندن یا جمع ساده ساخته نمی‌شه.

برای بازدیدکننده‌ی یکتا هم کاربرهایی که توی هر دو بازه ظاهر شدن نباید دوبار شمرده بشن. پس خروجی دو لایه رو نمی‌شه همیشه با جمع یا الحاق ساده ادغام کرد. منطق ادغام باید با تعریف متریک هم‌خون باشه. حالا برمی‌گردیم به قدرت اصلاح لایه‌ی ⁨batch⁩.

</div>
-->

---
layout: default
class: sc
section: Correction
---

<div class="sc-kicker">Historical Recovery</div>

# The Batch Layer Can Correct Processing Mistakes

<div class="sc-lead">Recomputation fixes processing logic only if original events are correct and available</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="70" width="180" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="110" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Bug</text>
    <text x="110" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">doubles counts</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="220" :y1="115" :x2="280" :y2="115" color="#3a4d68" :width="2" />
    <rect x="300" y="70" width="180" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="390" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Fix batch logic</text>
    <text x="390" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">correct the job</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="500" :y1="115" :x2="560" :y2="115" color="#3a4d68" :width="2" />
    <rect x="580" y="55" width="150" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="655" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Rerun over</text>
    <text x="655" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">master data</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="750" :y1="115" :x2="800" :y2="115" color="#34d399" :width="2" />
    <rect x="810" y="70" width="90" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="855" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Fixed</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Assumption: original event data is correct and still available</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید باگ منطق ⁨batch⁩ شمارش‌ها رو دو برابر کرده. منطق رو درست می‌کنید، ⁨job⁩ رو روی ⁨Master Dataset⁩ دوباره اجرا می‌کنید، و ⁨Batch View⁩ اصلاح‌شده رو منتشر می‌کنید. این یه مکانیزم بازیابی قوی برای خطای پردازشه.

ولی بازپخش رویدادهای اشتباه یا گم‌شده، داده‌ی درست نمی‌سازه. اگه رویداد از اول غلط ثبت شده یا دیگه در دسترس نیست، بازمحاسبه معجزه نمی‌کنه. درس این محدودیت رو صریح نگه می‌داره. اسلاید بعد می‌بینیم خطای لایه‌ی سرعت چه وضعیتی داره.

</div>
-->

---
layout: default
class: sc
section: Correction
---

<div class="sc-kicker">Temporary Error</div>

# Speed-Layer Errors May Be Temporary, Not Invisible

<div class="sc-lead">Later batch may supersede a covered range — users can still see a temporary overcount</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="260" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="170" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Streaming duplicate</text>
    <text x="170" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">temporary overcount</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="320" :y1="90" :x2="400" :y2="90" color="#3a4d68" :width="2" />
    <rect x="420" y="40" width="260" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="550" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Later batch view</text>
    <text x="550" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">authoritative for covered range</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="700" :y1="90" :x2="760" :y2="90" color="#3a4d68" :width="2" />
    <rect x="780" y="40" width="110" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="835" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Speed</text>
    <text x="835" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new cutoff</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Does not claim every streaming error is auto-fixed · not all speed state is disposable in every implementation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه لایه‌ی سرعت یه رویداد رو دوبار بشماره، کاربر ممکنه موقتاً عدد بالاتر ببینه. وقتی بعداً ⁨Batch View⁩ از تاریخچه‌ی رویداد برای همون بازه دوباره حساب و منتشر بشه، برای اون بازه می‌تونه مرجع بشه و پنجره‌ی سرعت به ⁨cutoff⁩ جدید جلو بره.

این مکانیزم عمدیه، جادو نیست. خطا می‌تونه موقتی باشه، ولی نامرئی نیست. درس ادعا نمی‌کنه هر خطای ⁨streaming⁩ خودکار درست می‌شه، یا توی هر پیاده‌سازی همه‌ی وضعیت لایه‌ی سرعت دورریختنیه. فایده‌ی معماری اینه که پیچیدگی جریان رو تا حدی روی داده‌ی اخیر ایزوله می‌کنه. با هزینه‌ای که بعداً می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Complexity Isolation</div>

# Complexity Isolation

<div class="sc-lead">Keep hard streaming behavior on the recent window — batch remains recomputable history</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="400" height="150" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="240" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Batch path</text>
    <text x="240" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Long-lived · recomputable history</text>
    <text x="240" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stable processing model</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="50" width="400" height="150" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="680" y="105" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Speed path</text>
    <text x="680" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Fast-changing recent window only</text>
    <text x="680" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:13px">More complicated streaming behavior</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایده‌ی ⁨Nathan Marz⁩ این بود که رفتار پیچیده‌تر جریان رو روی داده‌ی اخیر ایزوله کنید، در حالی که مسیر ⁨batch⁩ تاریخیِ قابل بازمحاسبه رو نگه می‌دارید. لایه‌ی سرعت فقط پنجره‌ی اخیر رو مدیریت می‌کنه. لایه‌ی ⁨batch⁩ راهی برای بازسازی از تاریخ می‌ده.

این جداسازی ذهنی مفیده، ولی رایگان نیست. باید دو سیستم رو نگه دارید، منطق رو هم‌تراز کنید، و خروجی‌ها رو هماهنگ کنید. اسلاید بعد به اصلی‌ترین هزینه‌ی عملی می‌رسیم: منطق پردازش تکراری.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Duplicated Logic</div>

# The Main Drawback: Duplicate Processing Logic

<div class="sc-lead">Same business rule in Spark batch and Flink streaming — mismatch causes visible jumps</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="200" y="15" width="520" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="47" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Rule: a view counts only after 3 seconds of watching</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="100" width="360" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="220" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Spark batch job</text>
    <text x="220" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one implementation of the rule</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="100" width="360" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="700" y="140" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Flink streaming job</text>
    <text x="700" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">second implementation of the rule</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="240" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Semantic drift → counts jump when batch replaces recent results</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید قانون کسب‌وکار عوض می‌شه: بازدید فقط بعد از سه ثانیه تماشا شمرده می‌شه. این قانون باید هم توی ⁨job⁩ ⁨Spark batch⁩ و هم توی ⁨job⁩ ⁨Flink streaming⁩ پیاده بشه. انتخاب ⁨timestamp⁩، قاعده‌های حذف تکرار، و تعریف «بازدید معتبر» باید یکی باشه.

اگه یکی از مسیرها عقب بمونه، ⁨semantic drift⁩، وقتی نتیجه‌ی ⁨batch⁩ جای نتیجه‌ی اخیر رو می‌گیره، کاربر ممکنه جهش عجیب توی شمارش ببینه. این یکی از دردناک‌ترین هزینه‌های ⁨Lambda⁩ه: دو پیاده‌سازی برای یه معنای کسب‌وکار. و منطق تکراری فقط بخشی از هزینه‌ست.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Operations</div>

# Operational Cost of Two Pipelines

<div class="sc-lead">Duplicated code is only part of the expense</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="400" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Batch pipeline</text>
    <text x="240" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Deploy · monitor · recover</text>
    <text x="240" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Infra · scheduling expertise</text>
    <text x="240" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Repeated historical processing cost</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="400" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Streaming pipeline</text>
    <text x="680" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Deploy · monitor · recover</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Infra · streaming expertise</text>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cutoff &amp; output coordination</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کد تکراری فقط بخشی از هزینه‌ست. تیم باید هر دو ⁨pipeline⁩ رو مستقر کنه، پایش کنه، توی شکست بازیابی کنه، زیرساخت جدا نگه داره، و تخصص هر دو دنیا رو داشته باشه. پردازش مکرر مجموعه‌های تاریخی بزرگ هم هزینه داره.

علاوه بر این، باید ⁨cutoff⁩ و خروجی‌ها رو هماهنگ کنید تا پرس‌وجو نه شکاف بذاره نه هم‌پوشانی. ⁨Lambda⁩ پیچیدگی عملیاتی رو می‌خره تا تازگی و بازمحاسبه‌ی تاریخی رو با هم نگه داره. بعضی ابزارها می‌کوشن حداقل تکرار منطق رو کم کنن. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Shared Logic</div>

# Shared Logic APIs Can Reduce Duplication

<div class="sc-lead">One logical transform · separate batch and streaming backends — ops complexity remains</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="260" y="20" width="400" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">One logical transformation</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="360" :y1="100" :x2="220" :y2="150" color="#3a4d68" :width="2" />
    <ScArrow :x1="560" :y1="100" :x2="700" :y2="150" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="160" width="280" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="220" y="202" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Batch backend</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="560" y="160" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="700" y="202" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Streaming backend</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Summingbird · Apache Beam · Spark DataFrame / Structured Streaming APIs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درس ابزارهایی مثل ⁨Summingbird⁩، ⁨Apache Beam⁩ و ⁨API⁩های ⁨DataFrame⁩ و ⁨Structured Streaming⁩ توی ⁨Spark⁩ رو به‌عنوان گزینه‌هایی معرفی می‌کنه که یه تبدیل منطقی رو به بک‌اندهای جداگانه‌ی ⁨batch⁩ و جریان می‌فرستن. این می‌تونه تکرار منطق کسب‌وکار رو کم کنه.

ولی نیاز به اداره‌ی دو مسیر اجرایی، هماهنگی ⁨cutoff⁩، و ادغام دقیق نتیجه‌ها رو حذف نمی‌کنه. پیچیدگی عملیاتی و پرس‌وجو ناپدید نمی‌شه. برای کسایی که می‌خوان یه مدل پردازش داشته باشن، ⁨Kappa Architecture⁩ مسیر جایگزینیه.

</div>
-->

---
layout: default
class: sc
section: Kappa
---

<div class="sc-kicker">Kappa Architecture</div>

# Kappa Architecture: One Stream, Replay for Recovery

<div class="sc-lead">Streaming-only alternative — durable log replay rebuilds results when logic changes</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="80" width="220" height="100" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="150" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Durable Kafka log</text>
    <text x="150" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retained events</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="280" :y1="110" :x2="360" :y2="70" color="#f4c14a" :width="2" />
    <ScArrow :x1="280" :y1="150" :x2="360" :y2="190" color="#5eead4" :width="2" />
    <rect x="380" y="30" width="240" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="500" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Live stream job</text>
    <text x="500" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current logic</text>
    <rect x="380" y="155" width="240" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="500" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replay job</text>
    <text x="500" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new logic · catch up</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="640" :y1="70" :x2="720" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="640" :y1="195" :x2="720" :y2="145" color="#3a4d68" :width="2" />
    <rect x="740" y="90" width="150" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="815" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Replace</text>
    <text x="815" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">result path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Kappa Architecture⁩ یه جایگزین فقط-جریانیه. یه لاگ رویداد پایدار، معمولاً ⁨Apache Kafka⁩، ⁨job⁩ زنده‌ی فعلی رو تغذیه می‌کنه. وقتی منطق عوض می‌شه، ⁨job⁩ جدید رویدادهای نگه داشته‌شده رو ⁨replay⁩ می‌کنه، عقب‌افتادگی رو جبران می‌کنه، و بعد مسیر نتیجه‌ی قدیمی رو جایگزین می‌کنه.

نیازها روشن‌ان: نگه‌داری کافی لاگ، ظرفیت ⁨replay⁩، مدیریت قابل‌اعتماد وضعیت، و زمان و منابع برای رسیدن به سرِ جریان. ⁨replay⁩ بزرگ می‌تونه گرون باشه. حالا ⁨Lambda⁩ و ⁨Kappa⁩ رو کنار هم می‌ذاریم، بدون اینکه بگیم یکی همیشه برنده‌ست.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Lambda vs. Kappa

<div class="sc-lead">Different costs for freshness, recomputation, and operations</div>

<table class="sc-table mt-3" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:22%">Dimension</th>
      <th class="up" style="width:39%">Lambda</th>
      <th class="out" style="width:39%">Kappa</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td>Pipelines</td>
      <td class="up">Two</td>
      <td class="out">One</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Logic</td>
      <td class="up">Separate batch / stream implementations</td>
      <td class="out">One streaming implementation</td>
    </tr>
    <tr class="sc-in" style="--d:.14s">
      <td>Reprocessing</td>
      <td class="up">Batch recomputation</td>
      <td class="out">Log replay</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td>Serving</td>
      <td class="up">Merge batch + recent views</td>
      <td class="out">One result path</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td>Main cost</td>
      <td class="up">Operational duplication</td>
      <td class="out">Retention · replay · streaming-engine demands</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول رو خلاصه کنیم. ⁨Lambda⁩ دو ⁨pipeline⁩، دو پیاده‌سازی منطق، بازمحاسبه‌ی ⁨batch⁩، و ادغام نماها داره. هزینه‌ی اصلی‌ش تکرار عملیاتیه‌. ⁨Kappa⁩ یه ⁨pipeline⁩ و یه پیاده‌سازی داره، بازپردازش رو با ⁨replay⁩ لاگ انجام می‌ده، و یه مسیر نتیجه داره. ولی به نگه‌داری، ظرفیت ⁨replay⁩ و موتور جریان قابل‌اعتماد وابسته‌ست.

هیچ‌کدوم جهان‌شمول برتر نیست. اگه بازمحاسبه‌ی تاریخی قوی با مسیر ⁨batch⁩ و تازگی موازی حیاتی باشه، ⁨Lambda⁩ ممکنه توجیه بشه. اگه یه سیستم جریانی بتونه بار و بازپردازش رو قابل‌اعتماد انجام بده، ⁨Kappa⁩ ساده‌تر می‌مونه. اسلاید بعد توضیح می‌ده چرا این ⁨trade-off⁩ با زمان عوض شد.

</div>
-->

---
layout: default
class: sc
section: Context
---

<div class="sc-kicker">Evolving Trade-Off</div>

# Why Streaming Systems Changed the Trade-Off

<div class="sc-lead">The historical gap between batch correctness and streaming narrowed — not vanished</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="380" height="140" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="230" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Original Lambda premise</text>
    <text x="230" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Streaming: fast but approximate</text>
    <text x="230" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Batch: slower, authoritative history</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="450" :y1="120" :x2="520" :y2="120" color="#3a4d68" :width="2" />
    <rect x="540" y="50" width="340" height="140" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="710" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Modern stream processors</text>
    <text x="710" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Stronger state management</text>
    <text x="710" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Exactly-once processing capabilities</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Capabilities depend on system and configuration</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض اولیه‌ی ⁨Lambda⁩ این بود که جریان سریع ولی تقریبیه و ⁨batch⁩ تاریخ رو معتبر نگه می‌داره. پردازشگرهای مدرن جریان، مدیریت وضعیت قوی‌تر و قابلیت‌های پردازش ⁨exactly-once⁩ رو، همون‌طور که درس توصیف می‌کنه، عملی‌تر کردن. پس رویکرد فقط-جریانی توی خیلی از بارها شدنی‌تر شد و فاصله‌ی صحت تاریخی ⁨batch⁩ و جریان کمتر شد.

ولی این قابلیت‌ها به سیستم و پیکربندی وابسته‌ان و همه‌ی حالت‌های شکست رو حذف نمی‌کنن. هنوز باید شکست، دیررسی، و محدودیت‌های معنایی رو طراحی کنید. حالا به راهنمای تصمیم می‌رسیم: کی ⁨Lambda⁩ واقعاً منطقیه؟

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>

# When Lambda Makes Sense

<div class="sc-lead">Justify the extra complexity with concrete workload requirements</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <rect x="260" y="10" width="400" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Hours-old results acceptable?</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="340" :y1="68" :x2="180" :y2="105" color="#34d399" :width="2" />
    <ScArrow :x1="580" :y1="68" :x2="740" :y2="105" color="#f4c14a" :width="2" />
    <rect x="40" y="115" width="280" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="180" y="148" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Yes → batch-only may suffice</text>
    <rect x="600" y="115" width="280" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="740" y="148" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">No → can one stream engine…</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="560" y="190" width="360" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="740" y="215" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">…reliably compute + reprocess?</text>
    <text x="740" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Yes → Kappa / streaming-only</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="190" width="480" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="280" y="225" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">If not, and both needs justify two paths → Lambda</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درخت تصمیم درس اینه. اگه نتیجه‌ی چندساعته قابل قبوله، ⁨batch-only⁩ ممکنه کافی باشه. ساده‌ترین گزینه. اگه نه، بپرسید آیا یه موتور جریانی می‌تونه محاسبه‌ی مورد نیاز و بازپردازش لازم رو قابل‌اعتماد انجام بده؟ اگه آره، ⁨Kappa⁩ یا فقط-جریانی رو در نظر بگیرید.

اگه نه، و ارزش نتیجه‌های کم‌تأخیر به‌علاوه‌ی بازمحاسبه‌ی کامل تاریخی، اداره‌ی هر دو مسیر رو توجیه می‌کنه، اون‌وقت ⁨Lambda⁩ رو در نظر بگیرید. پیچیدگی اضافه باید با نیاز واقعی بار کاری توجیه بشه. ⁨Lambda⁩ پیش‌فرض جهان‌شمول نیست. اسلاید بعد همه‌ی قطعه‌ها رو روی شمارنده‌ی بازدید جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">End-to-End</div>

# End-to-End Video View Counter

<div class="sc-lead">One event history · two compute paths · one serving merge at a shared cutoff</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="110" width="100" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="60" y="143" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Views</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="120" :y1="138" :x2="160" :y2="138" color="#3a4d68" :width="2" />
    <rect x="170" y="110" width="100" height="55" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="220" y="143" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Kafka</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="220" :y1="110" :x2="220" :y2="70" color="#5eead4" :width="2" />
    <rect x="160" y="15" width="220" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="270" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Master Dataset → Batch → Batch View</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="280" :y1="138" :x2="340" :y2="138" color="#f4c14a" :width="2" />
    <rect x="350" y="110" width="150" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="425" y="135" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Speed Layer</text>
    <text x="425" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Real-Time View</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="380" :y1="60" :x2="560" :y2="110" color="#5eead4" :width="2" />
    <ScArrow :x1="510" :y1="138" :x2="560" :y2="138" color="#f4c14a" :width="2" />
    <rect x="570" y="100" width="150" height="75" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="645" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Serving</text>
    <text x="645" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">shared cutoff</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="740" :y1="138" :x2="790" :y2="138" color="#3a4d68" :width="2" />
    <rect x="800" y="105" width="110" height="65" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="855" y="135" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">App</text>
    <text x="855" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:10px">video_id</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Event ranges must neither overlap nor leave a gap</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه رویداد بازدید وارد ⁨Kafka⁩ می‌شه. هم به ⁨Master Dataset⁩ و مسیر ⁨Batch Layer⁩ به ⁨Batch View⁩ می‌ره، هم به ⁨Speed Layer⁩ به ⁨Real-Time View⁩. لایه‌ی ⁨Serving⁩ با یه ⁨cutoff⁩ مشترک، نتیجه‌ی تاریخی پایدار رو با فعالیت اخیر ترکیب می‌کنه و اپ با ⁨video_id⁩ عدد ترکیبی رو می‌گیره.

مسیر یه رویداد رو دنبال کنید. تاریخ حفظ می‌شه. ⁨batch⁩ بازه‌ی قدیمی‌تر رو پوشش می‌ده. سرعت بازه‌ی بعد از برش رو. و سروینگ بدون اسکن کامل تاریخ جواب می‌ده. بازه‌ها نباید هم‌پوشانی یا شکاف داشته باشن. حالا جمع‌بندی و اصل انتخاب.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>

# Choose the Simplest Architecture That Meets the Need

<div class="sc-grid-3 mt-4">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">Batch-only</div>
    <div class="sc-card-sub">Simplest when hours-old results are acceptable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s">
    <div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Lambda</div>
    <div class="sc-card-sub">Batch recomputation + fresh results · two paths to maintain</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Kappa / streaming-only</div>
    <div class="sc-card-sub">One processing model if reliable replay meets requirements</div>
  </div>
</div>

<div class="sc-card mt-4 sc-in" style="--d:.28s; text-align:center">
  <div style="color:#eaf0f8; font-size:1.05rem; font-weight:700; line-height:1.35">
    Freshness, correctness, replayability, and operational complexity must be designed together
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨Master Dataset⁩ رویدادها رو نگه می‌داره. ⁨Batch Layer⁩ تاریخ رو بازمحاسبه می‌کنه. ⁨Speed Layer⁩ تازگی اخیر رو می‌ده. ⁨Serving Layer⁩ نتیجه‌ها رو ترکیب و سرو می‌کنه. ⁨Batch-only⁩ وقتی چند ساعت تأخیر قابل قبوله ساده‌ترینه. ⁨Kappa⁩ یا فقط-جریانی وقتی یه مدل پردازش با ⁨replay⁩ قابل‌اعتماد کافیه. ⁨Lambda⁩ وقتی ترکیب نتیجه‌های کم‌تأخیر و بازمحاسبه‌ی تاریخی، پیچیدگی دو مسیر رو واقعاً می‌ارزه.

اصل پایانی درس اینه: تازگی، صحت، قابلیت بازپخش، و پیچیدگی عملیاتی رو با هم طراحی کنید. و ⁨Lambda⁩ رو فقط وقتی انتخاب کنید که اون ترکیب ارزش هزینه‌ی اضافه رو داشته باشه. مرسی که همراه بودید.

</div>
-->
