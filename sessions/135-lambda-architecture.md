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

سلام و خوش آمدید به جلسه‌ی صد و سی‌وپنجم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Lambda Architecture⁩ است: دقت ⁨batch⁩ در کنار تازگی ⁨stream⁩.

تصور کنید یک پلتفرم ویدیو که می‌خواهد تعداد بازدید هر ویدیو را نشان دهد. محصول هم به عدد نسبتاً دقیق نیاز دارد، هم به به‌روزرسانی نزدیک به لحظه. فقط ⁨batch⁩ اغلب تازگی را قربانی می‌کند؛ فقط ⁨streaming⁩ هم صحت را سخت‌تر می‌کند. ⁨Lambda⁩ این دو مسیر را روی یک تاریخچه‌ی رویداد موازی می‌کند—با هزینه‌ی پیچیدگی که باید آگاهانه انتخاب شود. در حدود دوازده تا پانزده دقیقه‌ی آینده سه لایه، برش زمانی، ادغام نتایج، و مقایسه‌ی ⁨Kappa⁩ را با همین مثال بازدید طی می‌کنیم.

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

روی اسلاید دو قطب را می‌بینید. ⁨Batch⁩ می‌تواند از تاریخچه‌ی ثبت‌شده دوباره محاسبه کند و برای گزارش‌های تاریخی بسیار قوی است—اما نتیجه‌اش ممکن است چند ساعت عقب باشد. برای شمارنده‌ی زنده‌ی بازدید، آن تأخیر اغلب قابل قبول نیست.

⁨Streaming⁩ به‌روزرسانی نزدیک به لحظه می‌دهد، ولی رویداد دیررس، تلاش مجدد، و باگ منطق، صحت را پیچیده می‌کند. سؤال ⁨Lambda⁩ همین است: آیا می‌توان تازگی و دقت تاریخی را با هم داشت، بدون اینکه ادعا کنیم یکی از دو مسیر به‌تنهایی همیشه کافی است؟ اسلاید بعد تعریف معماری را می‌بینیم.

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

⁨Lambda Architecture⁩ یعنی دو خط لوله‌ی موازی روی همان تاریخچه‌ی رویداد زیرین: لایه‌ی ⁨Batch⁩ تاریخ را بازمحاسبه می‌کند؛ لایه‌ی ⁨Speed⁩ رویدادهای اخیر را سریع پردازش می‌کند؛ لایه‌ی ⁨Serving⁩ نتایج را برای پرس‌وجو در دسترس می‌گذارد و در صورت نیاز ترکیب می‌کند.

این الگو را ⁨Nathan Marz⁩ معرفی کرد و در کتاب ⁨Big Data⁩ با ⁨James Warren⁩ شرح داده شد. ایده‌ی مرکزی «دو منبع حقیقت جدا» نیست—بلکه یک تاریخچه‌ی رویداد، با دو نمای محاسباتی با نقش‌های متفاوت است. قدم بعدی: چرا باید خود رویدادها را نگه داریم، نه فقط شمارنده.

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

در مثال بازدید ویدیو، هر رویداد خام شامل ⁨video_id⁩، ⁨user_id⁩ و ⁨timestamp⁩ است و به ⁨Master Dataset⁩ فقط اضافه می‌شود—نه بازنویسی. این تاریخچه‌ی append-only پایه‌ی بازپردازش است.

اگر فقط یک شمارنده‌ی تغییرپذیر نگه دارید و عدد اشتباه شود، نمی‌دانید کدام رویدادها آن مجموع را ساخته‌اند. با نگه داشتن رویداد اصلی می‌توانید منطق را اصلاح کنید و دوباره حساب کنید—به‌شرطی که خود رویدادها درست ثبت شده و در دسترس باشند. لایه‌ی ⁨batch⁩ دقیقاً روی همین مجموعه کار می‌کند.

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

لایه‌ی ⁨Batch⁩ به‌صورت دوره‌ای روی رویدادهای ثبت‌شده اجرا می‌شود: ⁨Master Dataset⁩ را می‌خواند، بر اساس ⁨video_id⁩ گروه‌بندی می‌کند، شمارش می‌کند، و یک ⁨Batch View⁩ منتشر می‌کند. اگر منطق باگ داشته باشد یا جاب شکست بخورد، می‌توانید جاب را اصلاح کنید و خروجی را از نو بسازید—چون ورودی خام هنوز هست.

تکنولوژی‌های نمونه در درس ⁨Hadoop MapReduce⁩ و ⁨Apache Spark⁩ هستند؛ الزام معماری به یک موتور خاص نیست. نکته‌ی مهم بعدی این است که حتی وقتی جاب تمام می‌شود، نمای ⁨batch⁩ لزوماً تا «همین لحظه» کامل نیست.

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

فرض کنید جاب ⁨batch⁩ ساعت دوازده شروع می‌شود و ورودی را تا یک ⁨cutoff⁩ مشخص می‌خواند. در طول اجرای جاب—تا ساعت دو—رویدادهای جدید همچنان می‌آیند. وقتی جاب تمام می‌شود، نمای منتشرشده رویدادهای بعد از آن برش را ندارد.

پس زمان اتمام جاب را با «تا چه زمانی داده در نما بازنمایی شده» اشتباه نگیرید. تازه‌ترین ⁨Batch View⁩ ذاتاً از فعالیت زنده عقب است. لایه‌ی ⁨Speed⁩ برای پر کردن همین فاصله‌ی اخیر طراحی شده است.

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

رویدادها دو مسیر می‌گیرند: یکی در ⁨Master Dataset⁩ حفظ می‌شود؛ دیگری از طریق ⁨Apache Kafka⁩ به پردازشگر جریان می‌رود تا نمای بلادرنگ برای رویدادهای بعد از ⁨cutoff⁩ لایه‌ی ⁨batch⁩ ساخته شود. لایه‌ی سرعت کل تاریخ را دوباره اسکن نمی‌کند—فقط پنجره‌ی اخیر را نگه می‌دارد تا تأخیر پایین بماند.

در طراحی اولیه اغلب از ⁨Storm⁩ نام برده می‌شد؛ گزینه‌های امروزی که درس ذکر می‌کند شامل ⁨Apache Flink⁩، ⁨Kafka Streams⁩ و ⁨Spark Structured Streaming⁩ هستند. این‌ها نمونه هستند، نه فهرست اجباری. حالا دقیق می‌شویم: نمای بلادرنگ نسبت به چه برشی تعریف می‌شود؟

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

نمای سرعت یک مجموعه‌ی بی‌ربط نیست؛ بخشی از همان تاریخچه‌ی رویداد است که هنوز داخل ⁨Batch View⁩ فعلی نیست. اگر ⁨batch_view⁩ رویدادها را تا ساعت دوازده پوشش دهد، ⁨real_time_view⁩ باید رویدادهای بعد از همان دوازده را پوشش دهد.

وقتی جاب بعدی ⁨batch⁩ تمام می‌شود، ⁨cutoff⁩ جلو می‌رود و پنجره‌ی سرعت هم جلو می‌آید. اگر این هماهنگی نباشد، یا رویداد جا می‌ماند یا دوبار شمرده می‌شود. لایه‌ی ⁨Serving⁩ جایی است که این دو نما برای اپلیکیشن قابل پرس‌وجو می‌شوند.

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

نقش لایه‌ی ⁨Serving⁩ این است که نتایج را برای پرس‌وجوی کم‌تأخیر اپلیکیشن آماده کند. معمولاً دو فروشگاه می‌بینید: یکی برای نمای ⁨batch⁩ که به‌صورت انبوه بارگذاری و با ⁨video_id⁩ ایندکس می‌شود، و یکی برای شمارش‌های اخیر که مکرر تغییر می‌کنند.

درس از ⁨Cassandra⁩، ⁨HBase⁩ و ⁨Druid⁩ برای سروینگ ⁨batch⁩، و از ⁨Redis⁩ یا ⁨Cassandra⁩ برای وضعیت پرتغییر نام می‌برد—همه به‌عنوان مثال. معماری به این ابزارها گره نخورده؛ مهم این است که خواندن برای اپلیکیشن سریع و قابل ترکیب باشد. اسلاید بعد خود پرس‌وجو را می‌بینیم.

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

برای یک شمارنده‌ی ساده، پرس‌وجو می‌تواند این‌طور باشد: از نمای ⁨batch⁩ یک میلیون، از نمای بلادرنگ پنجاه‌هزار، و عدد نمایش‌داده‌شده یک میلیون و پنجاه‌هزار. لایه‌ی سروینگ بدون اسکن دوباره‌ی کل تاریخچه‌ی رویداد، نتیجه‌ای تازه ارائه می‌دهد.

شرط حیاتی روی اسلاید را ببینید: بازه‌ها باید ⁨cutoff⁩ سازگار داشته باشند. اگر هر دو بازه یک رویداد را پوشش دهند، دوبار می‌شمارید؛ اگر بین آن‌ها شکاف باشد، رویداد جا می‌ماند. برای شمارنده این جمع ساده کار می‌کند—ولی همه‌ی پرس‌وجوها این‌طور نیستند.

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

معناشناسی پرس‌وجو تعیین می‌کند نماها چطور ترکیب شوند. برای شمارنده‌ی بازدید، اگر بازه‌ها جدا باشند، جمع می‌تواند درست باشد. اما برای ⁨Top-N⁩، دو فهرست محلیِ «ده‌تای برتر» ممکن است آیتمی را از قلم بیندازند که در ده تای سراسری جا دارد—فقط با چسباندن یا جمع ساده ساخته نمی‌شود.

برای بازدیدکننده‌ی یکتا هم کاربرانی که در هر دو بازه ظاهر شده‌اند نباید دوبار شمرده شوند. پس خروجی دو لایه را نمی‌توان همیشه با جمع یا الحاق ساده ادغام کرد؛ منطق ادغام باید با تعریف متریک هم‌خوان باشد. حالا به قدرت اصلاح لایه‌ی ⁨batch⁩ برمی‌گردیم.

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

فرض کنید باگ منطق ⁨batch⁩ شمارش‌ها را دو برابر کرده. منطق را اصلاح می‌کنید، جاب را روی ⁨Master Dataset⁩ دوباره اجرا می‌کنید، و ⁨Batch View⁩ اصلاح‌شده را منتشر می‌کنید. این یک مکانیزم بازیابی قوی برای خطای پردازش است.

اما بازپخش رویدادهای اشتباه یا گم‌شده، داده‌ی درست نمی‌سازد. اگر رویداد از اول غلط ثبت شده یا دیگر در دسترس نیست، بازمحاسبه معجزه نمی‌کند. این محدودیت را درس صریح نگه می‌دارد. در اسلاید بعد می‌بینیم خطای لایه‌ی سرعت چه وضعیتی دارد.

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

اگر لایه‌ی سرعت یک رویداد را دوبار بشمارد، کاربر ممکن است موقتاً عدد بالاتر ببیند. وقتی بعداً ⁨Batch View⁩ از تاریخچه‌ی رویداد برای همان بازه دوباره محاسبه و منتشر شود، برای آن بازه می‌تواند مرجع شود و پنجره‌ی سرعت به ⁨cutoff⁩ جدید جلو برود.

این مکانیزمِ intentional است، نه جادو: خطا می‌تواند موقتی باشد، ولی نامرئی نیست. درس ادعا نمی‌کند هر خطای ⁨streaming⁩ خودکار درست می‌شود، یا در هر پیاده‌سازی همه‌ی وضعیت لایه‌ی سرعت دورریختنی است. فایده‌ی معماری این است که پیچیدگی جریان را تا حدی روی داده‌ی اخیر ایزوله می‌کند—با هزینه‌ای که بعداً می‌بینیم.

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

ایده‌ی ⁨Nathan Marz⁩ این بود که رفتار پیچیده‌تر جریان را روی داده‌ی اخیر ایزوله کنید، در حالی که مسیر ⁨batch⁩ تاریخیِ قابل بازمحاسبه را نگه می‌دارد. لایه‌ی سرعت فقط پنجره‌ی اخیر را مدیریت می‌کند؛ لایه‌ی ⁨batch⁩ راهی برای بازسازی از تاریخ می‌دهد.

این جداسازی ذهنی مفید است—ولی رایگان نیست. باید دو سیستم را نگه دارید، منطق را هم‌تراز کنید، و خروجی‌ها را هماهنگ کنید. اسلاید بعد به اصلی‌ترین هزینه‌ی عملی می‌رسیم: منطق پردازش تکراری.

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

فرض کنید قانون کسب‌وکار عوض می‌شود: بازدید فقط بعد از سه ثانیه تماشا شمرده می‌شود. این قانون باید هم در جاب ⁨Spark batch⁩ و هم در جاب ⁨Flink streaming⁩ پیاده شود. انتخاب ⁨timestamp⁩، قواعد حذف تکرار، و تعریف «بازدید معتبر» باید یکی باشد.

اگر یکی از مسیرها عقب بماند—⁨semantic drift⁩—وقتی نتیجه‌ی ⁨batch⁩ جای نتیجه‌ی اخیر را می‌گیرد، کاربر ممکن است جهش عجیب در شمارش ببیند. این یکی از دردناک‌ترین هزینه‌های ⁨Lambda⁩ است: دو پیاده‌سازی برای یک معنای کسب‌وکار. و منطق تکراری فقط بخشی از هزینه است.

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

کد تکراری فقط بخشی از هزینه است. تیم باید هر دو خط لوله را مستقر کند، پایش کند، در شکست بازیابی کند، زیرساخت جدا نگه دارد، و تخصص هر دو دنیا را داشته باشد. پردازش مکرر مجموعه‌های تاریخی بزرگ هم هزینه دارد.

علاوه بر این، باید ⁨cutoff⁩ و خروجی‌ها را هماهنگ کنید تا پرس‌وجو نه شکاف بگذارد نه هم‌پوشانی. ⁨Lambda⁩ پیچیدگی عملیاتی را می‌خرد تا تازگی و بازمحاسبه‌ی تاریخی را با هم نگه دارد. بعضی ابزارها می‌کوشند حداقل تکرار منطق را کم کنند—اسلاید بعد.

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

درس ابزارهایی مثل ⁨Summingbird⁩، ⁨Apache Beam⁩ و ⁨API⁩های ⁨DataFrame⁩ و ⁨Structured Streaming⁩ در ⁨Spark⁩ را به‌عنوان گزینه‌هایی معرفی می‌کند که یک تبدیل منطقی را به بک‌اندهای جداگانه‌ی ⁨batch⁩ و جریان می‌فرستند. این می‌تواند تکرار منطق کسب‌وکار را کم کند.

اما نیاز به اداره‌ی دو مسیر اجرایی، هماهنگی ⁨cutoff⁩، و ادغام دقیق نتایج را حذف نمی‌کند. پیچیدگی عملیاتی و پرس‌وجو کاملاً ناپدید نمی‌شود. برای کسانی که می‌خواهند یک مدل پردازش داشته باشند، ⁨Kappa Architecture⁩ مسیر جایگزینی است.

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

⁨Kappa Architecture⁩ یک جایگزین فقط-جریانی است: یک لاگ رویداد پایدار—معمولاً ⁨Apache Kafka⁩—جاب زنده‌ی فعلی را تغذیه می‌کند. وقتی منطق عوض می‌شود، جاب جدید رویدادهای نگه داشته‌شده را ⁨replay⁩ می‌کند، عقب‌افتادگی را جبران می‌کند، و سپس مسیر نتیجه‌ی قدیمی را جایگزین می‌کند.

نیازها روشن‌اند: نگهداری کافی لاگ، ظرفیت ⁨replay⁩، مدیریت قابل‌اتکای وضعیت، و زمان و منابع برای رسیدن به سرِ جریان. ⁨replay⁩ بزرگ می‌تواند پرهزینه باشد. حالا ⁨Lambda⁩ و ⁨Kappa⁩ را کنار هم می‌گذاریم—بدون اینکه بگوییم یکی همیشه برنده است.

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

جدول را خلاصه کنیم: ⁨Lambda⁩ دو خط لوله، دو پیاده‌سازی منطق، بازمحاسبه‌ی ⁨batch⁩، و ادغام نماها دارد—هزینه‌ی اصلی‌اش تکرار عملیاتی است. ⁨Kappa⁩ یک خط لوله و یک پیاده‌سازی دارد، بازپردازش را با ⁨replay⁩ لاگ انجام می‌دهد، و یک مسیر نتیجه دارد—ولی به نگهداری، ظرفیت ⁨replay⁩ و موتور جریان قابل‌اتکا وابسته است.

هیچ‌کدام جهان‌شمول برتر نیست. اگر بازمحاسبه‌ی تاریخی قوی با مسیر ⁨batch⁩ و تازگی موازی حیاتی باشد، ⁨Lambda⁩ ممکن است توجیه شود. اگر یک سیستم جریانی بتواند بار و بازپردازش را قابل‌اعتماد انجام دهد، ⁨Kappa⁩ ساده‌تر می‌ماند. اسلاید بعد توضیح می‌دهد چرا این مبادله با زمان عوض شد.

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

فرض اولیه‌ی ⁨Lambda⁩ این بود که جریان سریع ولی تقریبی است و ⁨batch⁩ تاریخ را معتبر نگه می‌دارد. پردازشگرهای مدرن جریان، مدیریت وضعیت قوی‌تر و قابلیت‌های پردازش ⁨exactly-once⁩ را—همان‌طور که درس توصیف می‌کند—عملی‌تر کرده‌اند؛ بنابراین رویکرد فقط-جریانی در بسیاری از بارها شدنی‌تر شد و فاصله‌ی صحت تاریخی ⁨batch⁩ و جریان کمتر شد.

اما این قابلیت‌ها به سیستم و پیکربندی وابسته‌اند و همه‌ی حالت‌های شکست را حذف نمی‌کنند. هنوز باید شکست، دیررسی، و محدودیت‌های معنایی را طراحی کنید. حالا به راهنمای تصمیم می‌رسیم: چه زمانی ⁨Lambda⁩ واقعاً منطقی است؟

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

درخت تصمیم درس این است: اگر نتیجه‌ی چندساعته قابل قبول است، ⁨batch-only⁩ ممکن است کافی باشد—ساده‌ترین گزینه. اگر نه، بپرسید آیا یک موتور جریانی می‌تواند محاسبه‌ی مورد نیاز و بازپردازش لازم را قابل‌اعتماد انجام دهد؟ اگر بله، ⁨Kappa⁩ یا فقط-جریانی را در نظر بگیرید.

اگر نه—و ارزش نتایج کم‌تأخیر به‌علاوه‌ی بازمحاسبه‌ی کامل تاریخی، اداره‌ی هر دو مسیر را توجیه می‌کند—آن‌وقت ⁨Lambda⁩ را در نظر بگیرید. پیچیدگی اضافه باید با نیاز واقعی بار کاری توجیه شود؛ ⁨Lambda⁩ پیش‌فرض جهان‌شمول نیست. اسلاید بعد همه‌ی قطعات را روی شمارنده‌ی بازدید جمع می‌کند.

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

یک رویداد بازدید وارد ⁨Kafka⁩ می‌شود: هم به ⁨Master Dataset⁩ و مسیر ⁨Batch Layer → Batch View⁩ می‌رود، هم به ⁨Speed Layer → Real-Time View⁩. لایه‌ی ⁨Serving⁩ با یک ⁨cutoff⁩ مشترک، نتیجه‌ی تاریخی پایدار را با فعالیت اخیر ترکیب می‌کند و اپلیکیشن با ⁨video_id⁩ عدد ترکیبی را می‌گیرد.

مسیر یک رویداد را دنبال کنید: تاریخ حفظ می‌شود، ⁨batch⁩ بازه‌ی قدیمی‌تر را پوشش می‌دهد، سرعت بازه‌ی بعد از برش را، و سروینگ بدون اسکن کامل تاریخ جواب می‌دهد. بازه‌ها نباید هم‌پوشانی یا شکاف داشته باشند. حالا جمع‌بندی و اصل انتخاب.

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

جمع‌بندی: ⁨Master Dataset⁩ رویدادها را نگه می‌دارد؛ ⁨Batch Layer⁩ تاریخ را بازمحاسبه می‌کند؛ ⁨Speed Layer⁩ تازگی اخیر را می‌دهد؛ ⁨Serving Layer⁩ نتایج را ترکیب و سرو می‌کند. ⁨Batch-only⁩ وقتی چند ساعت تأخیر قابل قبول است ساده‌ترین است. ⁨Kappa⁩ یا فقط-جریانی وقتی یک مدل پردازش با ⁨replay⁩ قابل‌اتکا کافی است. ⁨Lambda⁩ وقتی ترکیب نتایج کم‌تأخیر و بازمحاسبه‌ی تاریخی، پیچیدگی دو مسیر را واقعاً می‌ارزد.

اصل پایانی درس این است: تازگی، صحت، قابلیت بازپخش، و پیچیدگی عملیاتی را با هم طراحی کنید—و ⁨Lambda⁩ را فقط وقتی انتخاب کنید که آن ترکیب ارزش هزینه‌ی اضافه را داشته باشد. ممنون که همراه بودید.

</div>
-->
