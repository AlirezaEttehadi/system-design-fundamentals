---
theme: default
title: Kappa Architecture
info: |
  Kappa Architecture: Simplifying Real-Time and Historical Processing — System
  Design Fundamentals, Session 136. A Persian-narrated educational video covering
  Lambda friction and logic drift, Jay Kreps’ single-stream thesis, append-only
  event logs and partition keys, stateful stream processors and checkpoints,
  idempotent sinks, serving views, dual-job replay cutover, catch-up math,
  retention and log compaction, event time vs processing time, external reference
  data, schema evolution, Lambda vs Kappa trade-offs, and a decision framework.
  Running example: ride-hailing driver earnings. All slide text is English;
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
  ogTitle: Kappa Architecture — Simplifying Real-Time and Historical Processing
  ogDescription: One streaming pipeline over a replayable event log
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 136</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Processing</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Kappa Architecture<br><span style="color:#f4c14a">Simplifying Real-Time and Historical Processing</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
One streaming pipeline over a replayable event log
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s" opacity="0.55">
    <rect x="150" y="8" width="160" height="36" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="230" y="31" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Dual pipelines</text>
    <ScArrow :x1="200" :y1="50" :x2="100" :y2="85" color="#3a4d68" :width="1.5" />
    <ScArrow :x1="260" :y1="50" :x2="360" :y2="85" color="#3a4d68" :width="1.5" />
    <rect x="30" y="90" width="130" height="40" rx="10" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="95" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Batch</text>
    <rect x="300" y="90" width="130" height="40" rx="10" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="365" y="115" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Stream</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <line x1="40" y1="155" x2="420" y2="155" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
    <text x="230" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">vs</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="40" y="195" width="100" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="90" y="228" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Event Log</text>
    <ScArrow :x1="150" :y1="222" :x2="200" :y2="222" color="#f4c14a" :width="2" flow />
    <rect x="210" y="195" width="120" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="270" y="220" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">One Stream</text>
    <text x="270" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Job</text>
    <ScArrow :x1="340" :y1="222" :x2="390" :y2="222" color="#34d399" :width="2" flow />
    <rect x="395" y="195" width="50" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="420" y="228" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">View</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <path d="M90 250 Q230 290 270 250" fill="none" stroke="#d8b4fe" stroke-width="2" stroke-dasharray="4 3" />
    <text x="230" y="288" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">replay from the same log</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سی و ششم ⁨System Design Fundamentals⁩. موضوع امروز ⁨Kappa Architecture⁩ه: ساده‌سازی پردازش بلادرنگ و تاریخی با یه ⁨pipeline⁩ جریانی.

توی مهندسی داده‌ی مدرن یه تنش همیشگی هست. محصول اغلب به‌روزرسانی زیرثانیه‌ای می‌خواد، ولی کسب‌وکار هم باید بتونه تاریخ رو با منطق اصلاح‌شده دوباره حساب کنه. ⁨Lambda Architecture⁩ این دو نیاز رو با دو مسیر موازی حل می‌کنه، با هزینه‌ی پیچیدگی عملیاتی. ⁨Kappa⁩ پیشنهاد می‌کنه همون کار رو با یه موتور جریان روی یه ⁨Append-only Event Log⁩ قابل‌بازپخش انجام بدیم.

توی این دوازده تا پانزده دقیقه‌ی بعدی با مثال درآمد راننده‌ی سواری‌اشتراکی، اصطکاک ⁨Lambda⁩، مکانیک لاگ و ⁨Offset⁩، ⁨Event Replay⁩، و چارچوب تصمیم رو می‌ریم.

</div>
-->

---
layout: default
class: sc
section: Scenario
---

<div class="sc-kicker">Running Case</div>

# Driver Earnings in Ride-Hailing

<div class="sc-lead">Sub-second balance updates — and retrospective fee corrections</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="220" height="180" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="150" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Driver App</text>
    <text x="150" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trip completed</text>
    <text x="150" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">+$18.40</text>
    <text x="150" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">today · week · month</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="280" :y1="90" :x2="360" :y2="90" color="#3a4d68" :width="2" />
    <rect x="380" y="30" width="240" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="62" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Expectation A</text>
    <text x="500" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Instant balance after each trip</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="280" :y1="170" :x2="360" :y2="170" color="#3a4d68" :width="2" />
    <rect x="380" y="140" width="240" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="500" y="172" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Expectation B</text>
    <text x="500" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fix last month’s platform fee bug</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="660" y="70" width="220" height="120" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="770" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Same system</text>
    <text x="770" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">must satisfy both</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال جاری‌مون یه اپ سواری‌اشتراکیه که درآمد راننده رو برای امروز، این هفته و این ماه حساب می‌کنه. راننده بعد از تموم شدن سفر انتظار داره موجودی‌ش تقریباً زیر یه ثانیه به‌روز بشه. این تازگی محصوله.

در عین حال، اگه باگ توی کارمزد پلتفرم پیدا بشه، باید محاسبه‌ی هفته‌ها یا ماه‌های گذشته اصلاح بشه و عددهای تاریخی درست بشن. عملیات کسب‌وکار هر دو رو می‌خواد: بازخورد فوری برای راننده، و حسابرسی گذشته‌نگر برای صحت مالی. اسلاید بعد می‌بینیم ⁨Lambda Architecture⁩ معمولاً چطور به این دوگانه جواب می‌ده، و چه اصطکاکی میاره.

</div>
-->

---
layout: default
class: sc
section: Lambda Friction
---

<div class="sc-kicker">Lambda Recap</div>

# Dual Pipelines · Dual Friction

<div class="sc-lead">Same trip events · Spark SQL batch + Flink streaming · merge at serving</div>

<svg viewBox="0 0 920 260" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="360" y="10" width="200" height="45" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Trip events</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="420" :y1="65" :x2="200" :y2="105" color="#3a4d68" :width="2" />
    <ScArrow :x1="500" :y1="65" :x2="720" :y2="105" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="80" y="115" width="240" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="200" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Spark SQL</text>
    <text x="200" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Batch pipeline</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="600" y="115" width="240" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="720" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Flink</text>
    <text x="720" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Streaming pipeline</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="200" :y1="195" :x2="380" :y2="230" color="#3a4d68" :width="2" />
    <ScArrow :x1="720" :y1="195" :x2="540" :y2="230" color="#3a4d68" :width="2" />
    <rect x="340" y="220" width="240" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="246" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Serving merge</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="200" y="100" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">codebase #1</text>
    <text x="720" y="100" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">codebase #2</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Lambda Architecture⁩ رویدادهای سفر رو به دو مسیر می‌فرسته. مثلاً ⁨Spark SQL⁩ برای ⁨batch⁩ و ⁨Flink⁩ برای جریان. بعد نتیجه‌ها توی لایه‌ی ⁨Serving⁩ ادغام می‌شن. از نظر تازگی و دقت تاریخی، این الگو منطقیه.

ولی در عمل دو تا کدبیس، دو تا استقرار، دو تا محیط اجرا، و تست‌های تکراری دارید. برای منطق کسب‌وکاری که باید یکسان باشه. هر تغییر کارمزد باید دو بار پیاده و هماهنگ بشه. اسلاید بعد نشون می‌ده این تکرار فقط هزینه‌ی مهندسی نیست. می‌تونه به اختلاف عددی خطرناک تبدیل بشه.

</div>
-->

---
layout: default
class: sc
section: Logic Drift
---

<div class="sc-kicker">The Drift Problem</div>

# Same Rules · Diverged Totals

<div class="sc-lead">Subtle differences in rounding or late-event handling compound over time</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#99f6e4">Spark SQL · Batch</div>
    <pre class="sc-mono mt-3" style="font-size:0.78rem; line-height:1.45; color:#d5e0ee; margin:0">ROUND(fare * fee_rate, 2)
-- late events: next batch</pre>
    <div class="mt-3" style="color:#a7f3d0; font-weight:700; font-size:1.15rem">$1,240.50</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#fde68a">Flink · Stream</div>
    <pre class="sc-mono mt-3" style="font-size:0.78rem; line-height:1.45; color:#d5e0ee; margin:0">Math.round(fare * fee_rate)
// late events: watermark path</pre>
    <div class="mt-3" style="color:#fecaca; font-weight:700; font-size:1.15rem">$1,242.10</div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; text-align:center">
  <div style="color:#fecaca; font-weight:700">Logic drift → stakeholder distrust</div>
</div>

<!--
<div dir="rtl" lang="fa">

روی اسلاید دو پیاده‌سازی تقریباً هم‌معنا می‌بینید، ولی جزئیات فرق دارن. گرد کردن اعشار، یا رفتار با رویداد دیررس. در طول زمان همین فرق‌های ریز باعث می‌شه مجموع ⁨batch⁩ مثلاً هزار و دویست‌وچهل دلار و پنجاه سنت بشه و مسیر جریان هزار و دویست‌وچهل‌ودو دلار و ده سنت.

برای راننده و مالی، دو عدد یعنی بی‌اعتمادی. ⁨Logic drift⁩ هزینه‌ی پنهان نگه داشتن دو کدبیس برای یه قانون کسب‌وکاره. ⁨Kappa Architecture⁩ دقیقاً برای حذف این دوشاخگی پیشنهاد شد. با یه منطق و یه موتور.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# Introducing Kappa Architecture

<div class="sc-lead">A single streaming pipeline over an append-only, replayable event log</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="80" width="130" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="75" y="122" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Trip Events</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="150" :y1="115" :x2="200" :y2="115" color="#a5b4fc" :width="2" flow />
    <rect x="210" y="70" width="170" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="295" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Event Log</text>
    <text x="295" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Kafka · append-only</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="390" :y1="115" :x2="440" :y2="115" color="#f4c14a" :width="2" flow />
    <rect x="450" y="70" width="170" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="535" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Stream Job</text>
    <text x="535" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Flink · one codebase</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="630" :y1="115" :x2="680" :y2="115" color="#34d399" :width="2" flow />
    <rect x="690" y="70" width="110" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="745" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Earnings</text>
    <text x="745" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">DB</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="810" :y1="115" :x2="850" :y2="115" color="#7dd3fc" :width="2" />
    <rect x="855" y="85" width="55" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="882" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">App</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="460" y="220" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">Jay Kreps (2014) · “Questioning the Lambda Architecture”</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایده‌ی مرکزی ⁨Jay Kreps⁩ توی سال ۲۰۱۴ این بود: به‌جای دو ⁨pipeline⁩، یه موتور جریان روی یه ⁨Append-only Event Log⁩ تغییرناپذیر و قابل‌بازپخش کافیه. رویدادهای سفر وارد ⁨Kafka⁩ می‌شن. یه ⁨job⁩ ⁨Flink⁩ درآمد رو می‌سازه. دیتابیس درآمد و اپ راننده از همون نمای مشتق‌شده می‌خونن.

تاریخ هم با همون موتور خونده می‌شه، نه با یه موتور ⁨batch⁩ جدا. اسلاید بعد شکست مفهومی مهم رو می‌بینیم: جریان زنده و تاریخ، هر دو جریان‌ان. فقط یکی بی‌کرانه و اون یکی کران‌دار.

</div>
-->

---
layout: default
class: sc
section: Streams
---

<div class="sc-kicker">Core Insight</div>

# Bounded History · Unbounded Live

<div class="sc-lead">The same engine processes both — live as unbounded, replay as a bounded slice</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="35" fill="#93a6bd" style="font-size:13px" font-weight="700">Live stream · unbounded</text>
    <line x1="40" y1="70" x2="700" y2="70" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="100" cy="70" r="8" fill="#5eead4" />
    <circle cx="220" cy="70" r="8" fill="#5eead4" />
    <circle cx="340" cy="70" r="8" fill="#5eead4" />
    <circle cx="460" cy="70" r="8" fill="#5eead4" />
    <circle cx="580" cy="70" r="8" fill="#5eead4" />
    <ScArrow :x1="700" :y1="70" :x2="780" :y2="70" color="#f4c14a" :width="2" />
    <text x="820" y="75" fill="#fde68a" style="font-size:12px" font-weight="700">∞</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="40" y="140" fill="#93a6bd" style="font-size:13px" font-weight="700">Historical replay · bounded</text>
    <line x1="40" y1="175" x2="620" y2="175" stroke="#2a3f5c" stroke-width="3" />
    <rect x="100" y="155" width="400" height="40" rx="8" fill="rgba(216,180,254,0.15)" stroke="#d8b4fe" />
    <text x="120" y="180" fill="#e9d5ff" style="font-size:12px" font-weight="700">start offset</text>
    <text x="400" y="180" fill="#e9d5ff" style="font-size:12px" font-weight="700">end offset</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="200" y="215" width="520" height="35" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="238" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Identical Stream Processor · deterministic code path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

شکست مفهومی ⁨Kappa⁩ اینه: جریان زنده یه جریان بی‌کرانه که مدام جلو می‌ره. بازپخش تاریخ یه برش کران‌دار از همون لاگه. از یه ⁨Offset⁩ شروع تا یه ⁨Offset⁩ پایان. پردازشگر مدرن جریان هر دو رو با یه کد پردازش می‌کنه.

پس «⁨batch⁩ تاریخی» دیگه موتور جدا نیست. همون منطق جریانه که روی بازه‌ی محدود با سرعت بالاتر اجرا می‌شه و خروجی قطعی‌تری می‌ده. به شرطی که زمان رویداد و وابستگی‌های خارجی درست طراحی شده باشن. حالا به ستون فقرات می‌رسیم: خودِ لاگ رویداد.

</div>
-->

---
layout: default
class: sc
section: Event Log
---

<div class="sc-kicker">Event Log</div>

# The Immutable Event Log

<div class="sc-lead">Append trip_completed events — the log is the authoritative source of truth</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#c7d2fe">trip_completed</div>
    <pre class="sc-mono mt-2" style="font-size:0.72rem; line-height:1.4; color:#d5e0ee; margin:0">{
  "trip_id": "t-88421",
  "driver_id": "d-2041",
  "fare": 18.40,
  "distance": 7.2,
  "timestamp": "2026-03-14T18:22:01Z"
}</pre>
  </div>
  <div class="sc-card sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#99f6e4">Append-Only Log</div>
    <div class="sc-list mt-3">
      <div class="item">Kafka · Pulsar · Kinesis · Redpanda</div>
      <div class="item">Events are never overwritten in place</div>
      <div class="item">Mutable DB updates lose raw history</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هر رویداد ⁨trip_completed⁩ با فیلدهایی مثل ⁨trip_id⁩، ⁨driver_id⁩، ⁨fare⁩، ⁨distance⁩ و ⁨timestamp⁩ به لاگ اضافه می‌شه، نه اینکه جای رکورد قبلی رو بگیره. لاگ‌هایی مثل ⁨Apache Kafka⁩، ⁨Apache Pulsar⁩، ⁨AWS Kinesis⁩ یا ⁨Redpanda⁩ این نقش رو بازی می‌کنن.

فرق با دیتابیس تغییرپذیر اینه: اگه فقط موجودی راننده رو درجا آپدیت کنید، تاریخ خام از دست می‌ره و اصلاح گذشته سخت می‌شه. توی ⁨Kappa⁩ لاگ منبع حقیقته و دیتابیس سروینگ فقط نمای مشتق‌شده. اسلاید بعد نظم داخل لاگ رو می‌بینیم: پارتیشن و ⁨Offset⁩.

</div>
-->

---
layout: default
class: sc
section: Partitioning
---

<div class="sc-kicker">Ordering</div>

# Partition Keys & Offset Ordering

<div class="sc-lead">Order is guaranteed per partition — choose driver_id to keep one driver’s trips sequential</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="420" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="40" y="48" fill="#c7d2fe" style="font-size:13px" font-weight="800">Partition 0</text>
    <text x="40" y="78" fill="#93a6bd" style="font-size:12px" class="sc-mono">off 0: d-2041</text>
    <text x="180" y="78" fill="#93a6bd" style="font-size:12px" class="sc-mono">off 1: d-2041</text>
    <text x="320" y="78" fill="#93a6bd" style="font-size:12px" class="sc-mono">off 2: d-8810</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="20" y="140" width="420" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="40" y="168" fill="#c7d2fe" style="font-size:13px" font-weight="800">Partition 1</text>
    <text x="40" y="198" fill="#93a6bd" style="font-size:12px" class="sc-mono">off 0: d-5520</text>
    <text x="180" y="198" fill="#93a6bd" style="font-size:12px" class="sc-mono">off 1: d-5520</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="480" y="60" width="400" height="140" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="680" y="105" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Partition Key = driver_id</text>
    <text x="680" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same driver → same partition</text>
    <text x="680" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Coherent per-driver state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Kafka⁩ ترتیب رو فقط داخل یه پارتیشن با ⁨Offset⁩های متوالی تضمین می‌کنه، نه توی کل ⁨topic⁩. اگه ⁨Partition Key⁩ رو ⁨driver_id⁩ بذارید، همه‌ی سفرهای یه راننده پشت سر هم توی یه پارتیشن می‌شینن و وضعیت تجمیعی درآمدش منسجم می‌مونه.

کلید بد رویدادهای یه راننده رو بین پارتیشن‌ها پخش می‌کنه. اون‌وقت وضعیت تکه‌تکه و خارج از ترتیب می‌شه. طراحی کلید پارتیشن تصمیم معماریه، جزئیات پیکربندی نیست. حالا می‌رسیم به پردازشگر جریان و نگه‌داری وضعیت.

</div>
-->

---
layout: default
class: sc
section: Processor
---

<div class="sc-kicker">Stream Processor</div>

# State & Checkpointing

<div class="sc-lead">Running window aggregates + durable snapshots tied to log offsets</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="200" height="160" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="120" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Event Log</text>
    <text x="120" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">offsets …</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="120" :x2="300" :y2="120" color="#f4c14a" :width="2" flow />
    <rect x="310" y="30" width="280" height="180" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="450" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Stream Processor</text>
    <text x="450" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Flink · Kafka Streams</text>
    <text x="450" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Spark Structured Streaming</text>
    <text x="450" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">day / week / month totals</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="600" :y1="120" :x2="660" :y2="120" color="#5eead4" :width="2" />
    <rect x="670" y="50" width="220" height="140" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="780" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Checkpoint</text>
    <text x="780" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">state snapshot</text>
    <text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">+ log offsets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پردازشگر وضعیت‌مند جریان، مثل ⁨Flink⁩، ⁨Kafka Streams⁩ یا ⁨Spark Structured Streaming⁩، جمع‌های پنجره‌ای روز، هفته و ماه رو توی حافظه‌ی وضعیت نگه می‌داره. به‌صورت دوره‌ای ⁨Checkpointing⁩ ناهمگام، هم اسنپ‌شات وضعیت و هم ⁨Offset⁩ متناظر لاگ رو روی ذخیره‌ی پایدار می‌نویسه.

اگه ورکر کرش کنه، از آخرین ⁨checkpoint⁩ برمی‌گرده و لاگ رو از همون ⁨Offset⁩ ادامه می‌ده. این بازیابی داخلی قویه. ولی تضمین ⁨Exactly-Once⁩ داخل موتور، به‌تنهایی نوشتن امن به دیتابیس خارجی رو تضمین نمی‌کنه. اسلاید بعد همین فرق حیاتی رو باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Exactly-Once
---

<div class="sc-kicker">Sinks</div>

# Exactly-Once Inside · Idempotent Outside

<div class="sc-lead">Internal processing guarantees do not automatically make external DB writes safe</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card bad sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#fecaca">Non-idempotent</div>
    <pre class="sc-mono mt-3" style="font-size:0.8rem; line-height:1.45; color:#d5e0ee; margin:0">earnings = earnings + fare</pre>
    <div class="sc-card-sub mt-3" style="color:#fecaca">Network retry → double count</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#a7f3d0">Idempotent Writes</div>
    <pre class="sc-mono mt-3" style="font-size:0.72rem; line-height:1.4; color:#d5e0ee; margin:0">driver:d-2041:date:2026-03-14
          → 212.40</pre>
    <div class="sc-card-sub mt-3" style="color:#a7f3d0">Keyed upsert · retry-safe</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پردازش ⁨Exactly-Once⁩ داخل موتور جریان، سمت دیتابیس خارجی رو خودکار پوشش نمی‌ده. اگه سینک کورکورانه ⁨earnings = earnings + fare⁩ بزنه و شبکه‌ی نوشتن دوباره تلاش کنه، همون کرایه دوبار شمرده می‌شه.

راه امن، ⁨Idempotent Writes⁩ با کلید پایداره. مثلاً آپسرت ⁨driver:d-2041:date:2026-03-14 → 212.40⁩. تلاش مجدد همون مقدار رو می‌نویسه، نه اینکه جمع رو دوباره زیاد کنه. بدون سینک ایدمپوتنت، ⁨Kappa⁩ در عمل از نظر مالی ناامن می‌شه. حالا لایه‌ی سروینگ رو ساده می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Serving
---

<div class="sc-kicker">Serving Layer</div>

# One Derived View · No Query-Time Merge

<div class="sc-lead">PostgreSQL, Cassandra, or a KV store — a disposable materialization of the log</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="70" width="200" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="140" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Stream Job</text>
    <text x="140" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">single writer path</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="260" :y1="120" :x2="340" :y2="120" color="#34d399" :width="2" flow />
    <rect x="360" y="55" width="260" height="130" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="490" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Earnings Store</text>
    <text x="490" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">PostgreSQL · Cassandra · KV</text>
    <text x="490" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rebuildable view</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="640" :y1="120" :x2="720" :y2="120" color="#7dd3fc" :width="2" />
    <rect x="740" y="70" width="140" height="100" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="810" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Driver App</text>
    <text x="810" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one endpoint</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨Kappa⁩ لایه‌ی سروینگ خیلی ساده‌تر از ⁨Lambda⁩ه. ⁨job⁩ جریان مستقیم به یه فروشگاه می‌نویسه و اپ یه اندپوینت می‌خونه. بدون ادغام زمان‌پرس‌وجوی نمای ⁨batch⁩ و بلادرنگ.

دیتابیس درآمد منبع حقیقت نیست. فقط ماده‌سازی دورریختنی از لاگه. اگه خراب شد یا منطق عوض شد، می‌تونید از لاگ دوباره بسازید‌ش. این ذهنیت «نما قابل بازسازیه» قلب اصلاح تاریخیه که حالا واردش می‌شیم.

</div>
-->

---
layout: default
class: sc
section: Replay
---

<div class="sc-kicker">Event Replay</div>

# Historical Correction via a Second Job

<div class="sc-lead">Job v2 replays from a historical offset while Job v1 keeps serving live traffic</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="300" y="10" width="320" height="45" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Append-only Event Log</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="380" :y1="65" :x2="180" :y2="110" color="#f4c14a" :width="2" />
    <ScArrow :x1="540" :y1="65" :x2="740" :y2="110" color="#d8b4fe" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="120" width="280" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="180" y="160" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Job v1 · live</text>
    <text x="180" y="188" text-anchor="middle" fill="#93a6bd" style="font-size:12px">writes earnings_v1</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="600" y="120" width="280" height="100" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="740" y="155" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Job v2 · corrected fees</text>
    <text x="740" y="183" text-anchor="middle" fill="#93a6bd" style="font-size:12px">replay → earnings_v2</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی باگ کارمزد پیدا می‌شه، به‌جای روشن کردن موتور ⁨batch⁩ جدا، ⁨job⁩ دوم جریانی با کد اصلاح‌شده راه می‌ندازید. ⁨Job v1⁩ همچنان ترافیک زنده رو به ⁨earnings_v1⁩ می‌نویسه. ⁨Job v2⁩ از ⁨Offset⁩ تاریخی لازم ⁨Event Replay⁩ می‌کنه و نتیجه‌ها رو توی ⁨earnings_v2⁩ ایزوله می‌ریزه.

مفهوم ساده‌ست: اصلاح تاریخ یعنی همون استریم رو با منطق جدید و سرعت بالاتر دوباره بخونید. اسلاید بعد پروتکل هفت‌مرحله‌ای قطع‌به‌صفر برای تعویض خوندن رو قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Cutover
---

<div class="sc-kicker">Cutover Protocol</div>

# Zero-Downtime Replay Cutover

<div class="sc-lead">Seven steps from fixed code to atomic alias switch</div>

<svg viewBox="0 0 920 250" class="sc-svg">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="30" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="70" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">1 Fix code</text>
    <text x="70" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Job v2</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="140" :y1="65" :x2="165" :y2="65" color="#3a4d68" :width="2" />
    <rect x="170" y="30" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="230" y="60" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">2 Deploy v2</text>
    <text x="230" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">parallel to v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="300" :y1="65" :x2="325" :y2="65" color="#3a4d68" :width="2" />
    <rect x="330" y="30" width="120" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="390" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">3 Replay</text>
    <text x="390" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">hist. offset</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="460" :y1="65" :x2="485" :y2="65" color="#3a4d68" :width="2" />
    <rect x="490" y="30" width="120" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="550" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">4 Populate</text>
    <text x="550" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">earnings_v2</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="620" :y1="65" :x2="645" :y2="65" color="#3a4d68" :width="2" />
    <rect x="650" y="30" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="710" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">5 Catch up</text>
    <text x="710" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">+ validate</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="170" y="150" width="240" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="290" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">6 Atomic alias → v2</text>
    <text x="290" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stable DB view / alias</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="420" :y1="185" :x2="500" :y2="185" color="#3a4d68" :width="2" />
    <rect x="510" y="150" width="240" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="630" y="180" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">7 Decommission v1</text>
    <text x="630" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reclaim resources</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پروتکل قطع‌به‌صفر اینه. اول باگ رو توی کد ⁨Job v2⁩ درست کنید. دوم v2 رو موازی با v1 مستقر کنید. سوم از ⁨Offset⁩ تاریخی بخونید. چهارم خروجی رو توی جدول ایزوله‌ی ⁨earnings_v2⁩ بریزید. پنجم عقب‌ماندگی رو با توان بالا جبران کنید و قبل از سوییچ اعتبارسنجی کنید. ششم با ⁨alias⁩ یا ویوی پایدار دیتابیس، خوندن رو اتمی به v2 ببرید. هفتم v1 رو جمع کنید.

سوییچ اتمی یعنی کاربر داده‌ی نصفه نمی‌بینه و قطعی حس نمی‌کنه. اسلاید بعد روی همون مرحله‌ی پنجم تمرکز می‌کنه: قبل از تعویض چی‌ها رو مقایسه کنیم؟

</div>
-->

---
layout: default
class: sc
section: Validation
---

<div class="sc-kicker">Before Cutover</div>

# Validate Shadow Results First

<div class="sc-lead">Compare aggregates, daily trip counts, and driver-level spot checks</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="380" height="170" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">earnings_v1</text>
    <text x="230" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">live serving path</text>
    <text x="230" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">platform revenue · trip counts</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="380" height="170" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="690" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">earnings_v2</text>
    <text x="690" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">shadow corrected path</text>
    <text x="690" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same checks · driver spot audits</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Only cut over after validation passes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قبل از تعویض ⁨alias⁩، ⁨earnings_v1⁩ و ⁨earnings_v2⁩ رو توی سایه مقایسه کنید. مجموع درآمد پلتفرم، تعداد سفر توی هر روز، و نمونه‌گیری دستی در سطح راننده. پردازش سایه اجازه می‌ده باگِ خودِ اصلاح رو قبل از اینکه کاربر ببینه، گیر بندازید.

اگه اختلاف غیرمنتظره دیدید، سوییچ نکنید. منطق v2 رو دوباره بررسی کنید. اعتبارسنجی عملیاتی بخش جدانشدنی ⁨Event Replay⁩ه، کار اختیاری نیست. حالا واقعیت تلخ سرعت جبران عقب‌ماندگی رو حساب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Catch-Up
---

<div class="sc-kicker">Catch-Up Math</div>

# Replay Is Racing a Moving Horizon

<div class="sc-lead">Six months of backlog at 10× throughput still takes about twenty days</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="80" y="40" width="760" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="90" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Backlog ≈ 180 days</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800" class="sc-mono">180 ÷ (10 − 1) ≈ 20 days</text>
    <text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Live events keep arriving while you catch up</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید شش ماه عقب‌ماندگی دارید و با ده برابر سرعت واقعی ⁨replay⁩ می‌کنید. چون رویدادهای جدید همچنان میان، افق جلو می‌ره. تقریباً صد و هشتاد روز رو بر نُه، یعنی ده منهای یک، تقسیم می‌کنید و حدود بیست روز طول می‌کشه.

این محاسبه‌ی درسه. تقویت نوشتن و جریان زنده‌ی هم‌زمان باعث می‌شه جبران عقب‌ماندگی غافلگیرکننده طولانی بشه. اگه کسب‌وکار نتونه این پنجره رو تحمل کنه، ⁨Kappa⁩ ممکنه عملی نباشه. اسلاید بعد محدودیت موازی‌سازی و فشار پایین‌دست رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Parallelism
---

<div class="sc-kicker">Scaling Limits</div>

# Partition Cap · Downstream Throttle

<div class="sc-lead">Twelve partitions → at most twelve consumers in a group — brokers and DBs can still drown</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="360" height="170" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="220" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Topic · 12 partitions</text>
    <text x="220" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">max 12 parallel consumers</text>
    <text x="220" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">per consumer group</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="420" :y1="125" :x2="500" :y2="125" color="#fb7185" :width="2" />
    <rect x="520" y="40" width="360" height="170" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="700" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Bottlenecks</text>
    <text x="700" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Kafka / broker overload</text>
    <text x="700" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Production DB saturation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توان موازی ⁨replay⁩ سقف فیزیکی داره. اگه ⁨topic⁩ دوازده پارتیشن داشته باشه، توی یه ⁨consumer group⁩ حداکثر دوازده مصرف‌کننده‌ی موازی معنا داره. بیشتر از اون بی‌فایده‌ست، مگر پارتیشن‌ها رو از قبل بیشتر طراحی کرده باشید.

حتی داخل اون سقف، بلعیدن سریع لاگ می‌تونه بروکرهای منبع و دیتابیس تولیدی پایین‌دست رو از پا دربیاره. برای ⁨replay⁩ باید ⁨throttling⁩ و جداسازی بار رو جدی بگیرید. حالا هزینه‌ی نگه‌داری خودِ تاریخ رویداد رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Retention
---

<div class="sc-kicker">Retention</div>

# Tiered Storage for Long History

<div class="sc-lead">Hot segments on broker SSDs · cold segments transparently on object storage</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="260" height="140" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="170" y="105" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Hot · local SSD</text>
    <text x="170" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">recent segments</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="320" :y1="120" :x2="400" :y2="120" color="#5eead4" :width="2" flow />
    <text x="360" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">tier</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="420" y="50" width="260" height="140" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="550" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Cold · Object Store</text>
    <text x="550" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">S3 / GCS</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="720" y="70" width="160" height="100" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="800" y="115" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Transparent</text>
    <text x="800" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">read · slower cold</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نگه داشتن ماه‌ها یا سال‌ها رویداد خام روی دیسک محلی بروکر در مقیاس گرونه. چهار استراتژی نگه‌داری مطرحه: نگه‌داری زمانی بلندمدت، ⁨Tiered Storage⁩، بایگانی خارجی، و ⁨Log Compaction⁩.

⁨Tiered Storage⁩ امروز اغلب همون چیزیه که ⁨Kappa⁩ رو مقرون‌به‌صرفه می‌کنه. سگمنت‌های داغ روی ⁨SSD⁩ بروکر می‌مونن و سگمنت‌های سرد پشت صحنه می‌رن روی ⁨S3⁩ یا ⁨GCS⁩. هزینه پایین میاد، ولی خوندن سرد کندتره و ⁨replay⁩ تاریخی رو کُند می‌کنه. اسلاید بعد هشدار مهم درباره‌ی ⁨Log Compaction⁩ه.

</div>
-->

---
layout: default
class: sc
section: Compaction
---

<div class="sc-kicker">Compaction Caveat</div>

# Profiles Compact · Trip Ledgers Do Not

<div class="sc-lead">Every trip event contributes to the sum — pruning history breaks earnings</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0">Log Compaction OK</div>
    <div class="sc-card-sub mt-3">Latest user profile / settings per key</div>
    <div class="sc-card-sub" style="margin-top:0.5rem">Only current entity state matters</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#fecaca">Compaction Fatal</div>
    <div class="sc-card-sub mt-3">Trip / transaction ledger</div>
    <div class="sc-card-sub" style="margin-top:0.5rem">Every event is part of the financial total</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Log Compaction⁩ فقط آخرین وضعیت هر کلید رو نگه می‌داره. برای پروفایل کاربر یا تنظیمات عالیه. ولی برای دفتر سفر و تراکنش مالی فاجعه‌ست. هر رویداد توی مجموع نقش داره و هرس تاریخ یعنی نابودی امکان بازمحاسبه‌ی درآمد.

برای ⁨Kappa⁩ روی درآمد راننده باید تاریخ کامل رویداد حفظ بشه. فشرده‌سازی کلید-مقدار جای دفتر کل رو نمی‌گیره. حالا به زمان رویداد در برابر زمان پردازش در طول ⁨replay⁩ می‌رسیم. جایی که منطق نادرست، تاریخ رو خراب می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Event Time
---

<div class="sc-kicker">Time Semantics</div>

# Event Time vs Processing Time

<div class="sc-lead">A March 14 trip must stay on March 14 — even if replayed on April 20</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="80" x2="860" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <text x="60" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">Timeline</text>
    <circle cx="200" cy="80" r="10" fill="#5eead4" />
    <text x="200" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Mar 14 trip</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <circle cx="360" cy="80" r="8" fill="#f4c14a" />
    <text x="360" y="140" text-anchor="middle" fill="#fde68a" style="font-size:11px">Run 1 process · Mar 15</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <circle cx="700" cy="80" r="8" fill="#fb7185" />
    <text x="700" y="140" text-anchor="middle" fill="#fecaca" style="font-size:11px">Replay process · Apr 20</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="160" y="175" width="600" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Event Time + Watermarks → always assign to Mar 14</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سفر ممکنه چهاردهم مارس رخ بده، پانزدهم مارس توی اجرای زنده پردازش بشه، و توی ⁨replay⁩ بیستم آوریل دوباره خونده بشه. اگه پنجره رو با ⁨Processing Time⁩ ببندید، همون سفر توی بازپخش می‌افته توی آوریل و تجمیع تاریخی خراب و غیرقطعی می‌شه.

باید از ⁨Event Time⁩ و ⁨Watermarks⁩ برای کامل بودن پنجره استفاده کنید تا خروجی ⁨replay⁩ با اجرای اصلی از نظر انتساب زمانی هم‌خون بمونه. قطع ارتباط وسط سفر هم رویداد دیررس می‌سازه. بدون معنای زمانی درست، ⁨Kappa⁩ تکرارپذیر نیست. اسلاید بعد تله‌ی داده‌ی مرجع خارجیه.

</div>
-->

---
layout: default
class: sc
section: Reference Data
---

<div class="sc-kicker">Determinism Pitfall</div>

# External Reference Data Drift

<div class="sc-lead">Calling today’s Tax/Fee API during replay applies 2026 rates to 2024 trips</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="60" width="200" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="140" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Stream Job</text>
    <text x="140" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replaying 2024</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="260" :y1="100" :x2="340" :y2="70" color="#fb7185" :width="2" dashed />
    <rect x="360" y="20" width="240" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="480" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Live Tax/Fee API</text>
    <text x="480" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">2026 rates · wrong</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="260" :y1="140" :x2="340" :y2="180" color="#34d399" :width="2" />
    <rect x="360" y="150" width="500" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="610" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Embed rates in event · or temporal lookup tables</text>
    <text x="610" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">point-in-time dimensions</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه در طول ⁨replay⁩ به ⁨API⁩ زنده‌ی مالیات یا کارمزد زنگ بزنید، نرخ امروز، مثلاً ۲۰۲۶، روی سفرهای ۲۰۲۴ اعمال می‌شه و نتیجه از نظر تاریخی غلطه. وابستگی خارجیِ غیرقطعی، تکرارپذیری بازپخش رو می‌شکنه.

راه‌حل درس اینه: بُعد زمانی رو داخل خودِ رویداد بذارید، یا از جدول‌های بُعد زمانی نقطه‌ای در زمان پرس‌وجو کنید. نه از ⁨API⁩ لحظه‌ای. بدون این طراحی، اصلاح گذشته عددهایی می‌سازه که هیچ حسابرسی‌ای قبول نمی‌کنه. حالا به تکامل اسکیما توی لاگ چندساله می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Long-Lived Logs</div>

# Schema Evolution Across Years

<div class="sc-lead">Registries help wire compatibility — semantic shifts still need human care</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="70" width="160" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Schema V1</text>
    <text x="120" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fare = gross</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="220" :y1="120" :x2="280" :y2="120" color="#3a4d68" :width="2" />
    <rect x="290" y="70" width="160" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="370" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Schema V2</text>
    <text x="370" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ distance</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="470" :y1="120" :x2="530" :y2="120" color="#3a4d68" :width="2" />
    <rect x="540" y="70" width="160" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="620" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Schema V3</text>
    <text x="620" y="145" text-anchor="middle" fill="#fecaca" style="font-size:11px">fare = net‽</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="730" y="70" width="150" height="100" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="805" y="115" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Schema</text>
    <text x="805" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Registry</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ چندساله یعنی پردازشگر باید قالب‌های ⁨V1⁩، ⁨V2⁩ و ⁨V3⁩ رو بدون فساد بی‌صدا بخونه. ⁨Schema Registry⁩ سازگاری رو به عقب و جلو رو در سطح سیم مدیریت می‌کنه، ولی جابه‌جایی معنایی پنهان رو خودکار نمی‌فهمه. مثل اینکه ⁨fare⁩ از ناخالص به خالص تغییر کنه.

حاکمیت اسکیما برای ⁨replay⁩ بلندمدت اجباریه. وگرنه اصلاح تاریخ با عددهایی که «درست به نظر می‌رسن» ولی معناشون عوض شده، خطرناکه. اسلاید بعد ⁨Lambda⁩ و ⁨Kappa⁩ رو روبه‌رو می‌ذاریم، بدون ادعای برتری جهان‌شمول.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Trade-Offs</div>

# Lambda vs Kappa

<div class="sc-lead">Neither is universally superior — different operational priorities</div>

<table class="sc-table mt-3 sc-in" style="--d:.08s">
  <thead>
    <tr>
      <th style="width:22%">Dimension</th>
      <th class="up" style="width:39%">Lambda</th>
      <th class="out" style="width:39%">Kappa</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Pipelines</td>
      <td class="up">2 (batch + stream)</td>
      <td class="out">1 streaming pipeline</td>
    </tr>
    <tr>
      <td>Codebases</td>
      <td class="up">2 implementations</td>
      <td class="out">1 shared logic</td>
    </tr>
    <tr>
      <td>Serving</td>
      <td class="up">Complex merge</td>
      <td class="out">Single derived view</td>
    </tr>
    <tr>
      <td>Reprocessing</td>
      <td class="up">Batch job</td>
      <td class="out">Log replay</td>
    </tr>
    <tr>
      <td>Core trade-off</td>
      <td class="up">Ops duplication</td>
      <td class="out">Retention + catch-up risk</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول رو خلاصه کنیم. ⁨Lambda⁩ دو ⁨pipeline⁩، دو پیاده‌سازی، ادغام پیچیده توی سروینگ، و بازپردازش با ⁨job⁩ ⁨batch⁩ داره. هزینه‌ی اصلی‌ش تکرار عملیاتی و خطر ⁨logic drift⁩ه. ⁨Kappa⁩ یه ⁨pipeline⁩ و یه منطق داره، بازپردازش رو با ⁨Event Replay⁩ انجام می‌ده، و یه نما می‌سازه. ولی به نگه‌داری کافی لاگ، ظرفیت جبران عقب‌ماندگی، و نبود مسیر تأیید مستقل ⁨batch⁩ وابسته‌ست.

هیچ‌کدوم جهان‌شمول برتر نیست. ⁨batch⁩ هنوز برای جوین چندساله، آموزش ⁨ML⁩، و تحلیل موردی عظیم تاریخی اغلب مناسب‌تره. اسلاید آخر چارچوب تصمیم عملی رو می‌ده.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Framework</div>

# When to Choose Kappa

<div class="sc-lead">Sub-second need · retain history · catch up in time — then one stream wins</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="260" y="8" width="400" height="42" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="35" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Need sub-second real-time updates?</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="340" :y1="60" :x2="160" :y2="90" color="#34d399" :width="2" />
    <ScArrow :x1="580" :y1="60" :x2="760" :y2="90" color="#f4c14a" :width="2" />
    <rect x="40" y="95" width="240" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="160" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">No → Pure Batch</text>
    <rect x="640" y="95" width="240" height="42" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="760" y="122" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Yes → retain history?</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="700" :y1="147" :x2="520" :y2="175" color="#fb7185" :width="2" />
    <ScArrow :x1="820" :y1="147" :x2="820" :y2="175" color="#d8b4fe" :width="2" />
    <rect x="360" y="180" width="280" height="42" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="500" y="207" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">No → Lambda or Batch+Stream</text>
    <rect x="700" y="180" width="180" height="42" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="790" y="207" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Yes → catch up OK?</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="750" :y1="232" :x2="620" :y2="250" color="#fb7185" :width="2" />
    <ScArrow :x1="830" :y1="232" :x2="880" :y2="250" color="#5eead4" :width="2" />
    <text x="540" y="258" fill="#fecaca" style="font-size:12px" font-weight="700">No → Lambda</text>
    <text x="880" y="258" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Yes → Kappa</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چارچوب تصمیم درس روشنه. اگه به‌روزرسانی زیرثانیه‌ای لازم نیست، ⁨Pure Batch⁩ ساده‌ترین انتخابه. اگه لازمه ولی نمی‌تونید تاریخ کافی لاگ رو نگه دارید، ⁨Lambda⁩ یا ترکیب ⁨Batch + Stream⁩ رو در نظر بگیرید. اگه نگه‌داری دارید ولی نمی‌تونید توی زمان قابل قبول ⁨replay⁩ کنید و برسید، باز هم ⁨Lambda⁩ منطقی‌تره.

اگه هر سه شرط برقرار باشه، نیاز بلادرنگ، نگه‌داری کافی، و جبران عقب‌ماندگی توی پنجره‌ی پذیرفتنی، ⁨Kappa Architecture⁩ با یه جریان واحد اغلب ظریف‌ترین جوابه. یادتون باشه: جوین چندساله، آموزش مدل، و تحلیل موردی عظیم تاریخی هنوز قلمرو ⁨batch⁩ان. و بدون مسیر تأیید مستقل، باگ بی‌صدای منطق جریان تور ایمنی خودکار نداره.

مرسی که همراه بودید. اگه تجربه‌ای از پیاده‌سازی ⁨Kappa⁩ یا انتخاب بین ⁨Lambda⁩ و یه ⁨pipeline⁩ واحد دارید، توی کامنت‌ها بنویسید. و اگه این مجموعه براتون مفیده، سابسکرایب رو فراموش نکنید.

</div>
-->
