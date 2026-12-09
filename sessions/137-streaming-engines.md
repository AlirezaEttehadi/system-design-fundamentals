---
theme: default
title: Streaming Engines
info: |
  Streaming Engines: Reliable Processing at Scale — System Design Fundamentals,
  Session 137. A Persian-narrated educational video covering stream processing
  engines, dataflow graphs, keyed parallelism and hot keys, state and TTL,
  checkpoints vs savepoints, recovery and replayable sources, exactly-once
  caveats, event time and watermarks, windows, stream joins and enrichment,
  backpressure, and choosing among Flink, Kafka Streams, Spark Structured
  Streaming, and Apache Beam. Running example: advertising click counting.
  All slide text is English; speaker notes are Persian.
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
  ogTitle: Streaming Engines — Reliable Processing at Scale
  ogDescription: Parallelism, state, recovery, time, and engine choice
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 137</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Processing</div>
<h1 style="font-size: 1.7rem; line-height: 1.12">Streaming Engines<br><span style="color:#f4c14a">Reliable Processing at Scale</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Parallelism · state · recovery · time · engine choice
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="10" y="110" width="88" height="56" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="54" y="144" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Clicks</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="108" :y1="138" :x2="148" :y2="138" color="#f4c14a" :width="2" flow />
    <rect x="152" y="100" width="100" height="76" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="202" y="132" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Filter</text>
    <text x="202" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Dedup</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="262" :y1="138" :x2="302" :y2="138" color="#d8b4fe" :width="2" flow />
    <rect x="306" y="100" width="70" height="76" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="341" y="132" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">State</text>
    <text x="341" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:10px">1-min</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="386" :y1="138" :x2="420" :y2="138" color="#34d399" :width="2" flow />
    <rect x="424" y="110" width="30" height="56" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="439" y="144" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="800">DB</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <text x="230" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Kafka clicks → campaign-minute results</text>
    <text x="230" y="258" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Across machines · failures · late events</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و سی‌وهفتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Streaming Engines⁩ است: پردازش قابل‌اعتماد جریان در مقیاس.

خواندن رویداد کلیک از ⁨Kafka⁩ نسبتاً ساده است. سخت‌تر این است که روی چند ماشین، با خرابی، رویداد دیررس، و فشار بار، شمارش دقیق دقیقه‌به‌دقیقه‌ی کمپین را بسازید و تبلیغ‌کننده بتواند به آن اعتماد کند. در حدود دوازده تا پانزده دقیقه‌ی آینده با مثال شمارش کلیک تبلیغات، موازی‌سازی، وضعیت، بازیابی، زمان رویداد، و انتخاب موتور را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Running Case</div>

# The Production Problem

<div class="sc-lead">A single-machine hash map counts clicks — until production requirements arrive.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="70" width="220" height="120" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="150" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Prototype</text>
    <text x="150" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one host · HashMap</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="280" :y1="130" :x2="360" :y2="130" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="380" y="20" width="200" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="480" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Scale</text>
    <text x="480" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">billions of clicks</text>
    <rect x="620" y="20" width="200" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="720" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Failures</text>
    <text x="720" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">process / machine die</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="380" y="120" width="200" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="480" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Late events</text>
    <text x="480" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">event-time correctness</text>
    <rect x="620" y="120" width="200" height="70" rx="12" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="720" y="150" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Overload</text>
    <text x="720" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">spikes · backpressure</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="480" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Ad clicks from Kafka · filter bots · dedup by click_id · 1-min campaign counts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی جاری ما شمارش کلیک تبلیغات است: رویدادها از ⁨Kafka⁩ می‌آیند، ربات‌ها فیلتر می‌شوند، تکرار با ⁨click_id⁩ حذف می‌شود، و شمارش یک‌دقیقه‌ای به‌ازای ⁨campaign_id⁩ برای تبلیغ‌کننده ساخته می‌شود.

نمونه‌ی اولیه‌ی تک‌ماشینه با یک ⁨HashMap⁩ روی لپ‌تاپ جواب می‌دهد، ولی در تولید چهار فشار می‌آید: مقیاس میلیاردها کلیک، خرابی فرایند یا ماشین، صحت بر اساس زمان رویداد وقتی کلیک دیر می‌رسد، و اضافه‌بار ناگهانی. موتور جریان دقیقاً برای همین شکاف ساخته می‌شود—اسلاید بعد نقشش را تعریف می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What a Stream Processing Engine Does

<div class="sc-lead">You write the continuous logic — the engine owns distributed execution.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="85" width="300" height="90" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="125" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Your logic</text>
    <text x="460" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">filter · dedup · window · join</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="30" width="200" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Parallel execution</text>
    <text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">tasks across workers</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="680" y="30" width="200" height="70" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="780" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">State management</text>
    <text x="780" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">keyed memory · TTL</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="40" y="170" width="200" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="140" y="200" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Failure recovery</text>
    <text x="140" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">checkpoints · replay</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="680" y="170" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="780" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Time-based processing</text>
    <text x="780" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">windows · watermarks</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

موتور پردازش جریان یک چارچوب برای محاسبات پیوسته است. شما منطق فیلتر، حذف تکرار، پنجره و جوین را می‌نویسید؛ موتور اجرای توزیع‌شده، موازی‌سازی، مدیریت وضعیت، بازیابی از خرابی، و پردازش مبتنی بر زمان را بر عهده می‌گیرد.

این جلسه اول سازوکارهای مشترک را می‌سازد—گراف داده، کلیدگذاری، وضعیت، ⁨checkpoint⁩، زمان رویداد—بعد محصولات را با هم مقایسه می‌کنیم. هیچ موتور واحدی برای همه‌ی بارها «بهترین» نیست؛ ابتدا باید بدانیم چه چیزی را حل می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Dataflow
---

<div class="sc-kicker">Pipeline</div>

# The Dataflow Graph

<div class="sc-lead">Sources read · operators transform · sinks write — one logical click pipeline.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="10" y="80" width="130" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="75" y="118" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Kafka</text>
    <text x="75" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Source</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="150" :y1="125" :x2="185" :y2="125" color="#3a4d68" :width="2" flow />
    <rect x="190" y="80" width="120" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="250" y="118" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Filter</text>
    <text x="250" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">bots</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="320" :y1="125" :x2="355" :y2="125" color="#3a4d68" :width="2" flow />
    <rect x="360" y="80" width="140" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="430" y="112" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Deduplicate</text>
    <text x="430" y="136" text-anchor="middle" fill="#93a6bd" style="font-size:11px">by click_id</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="510" :y1="125" :x2="545" :y2="125" color="#3a4d68" :width="2" flow />
    <rect x="550" y="70" width="160" height="110" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="630" y="112" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">1-min window</text>
    <text x="630" y="136" text-anchor="middle" fill="#93a6bd" style="font-size:11px">per campaign</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="720" :y1="125" :x2="760" :y2="125" color="#34d399" :width="2" flow />
    <rect x="765" y="80" width="140" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="835" y="118" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Database</text>
    <text x="835" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Sink</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گراف جریان داده همین خط لوله است: ⁨Source⁩ از ⁨Kafka⁩ رکورد می‌خواند؛ عملگرها ربات را فیلتر می‌کنند، با ⁨click_id⁩ تکراری را حذف می‌کنند، و شمارش یک‌دقیقه‌ای کمپین را می‌سازند؛ ⁨Sink⁩ نتیجه را در پایگاه می‌نویسد تا تبلیغ‌کننده ببیند.

موتور این گراف منطقی را به یک نقشه‌ی اجرای توزیع‌شده تبدیل می‌کند—وظایف موازی روی چند کارگر. اسلاید بعد همان تبدیل از تعریف خط لوله به کار در حال اجرا را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Execution
---

<div class="sc-kicker">Execution Plan</div>

# Operators Become Parallel Tasks

<div class="sc-lead">One logical graph · many tasks scheduled across worker machines.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="160" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Logical</text>
    <rect x="40" y="45" width="90" height="40" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="85" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Source</text>
    <ScArrow :x1="140" :y1="65" :x2="175" :y2="65" color="#3a4d68" :width="1.8" />
    <rect x="180" y="45" width="90" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="225" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Ops</text>
    <ScArrow :x1="280" :y1="65" :x2="315" :y2="65" color="#3a4d68" :width="1.8" />
    <rect x="320" y="45" width="90" height="40" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="365" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Sink</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="230" :y1="100" :x2="230" :y2="130" color="#3a4d68" :width="2" />
    <text x="460" y="145" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">→ parallel tasks on workers</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="40" y="165" width="260" height="80" rx="14" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="170" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Worker A</text>
    <text x="170" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">src-1 · filter-1 · sink-1</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="330" y="165" width="260" height="80" rx="14" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Worker B</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">src-2 · filter-2 · sink-2</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="620" y="165" width="260" height="80" rx="14" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="750" y="195" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Worker C</text>
    <text x="750" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">src-3 · filter-3 · sink-3</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تعریف خط لوله یک گراف منطقی است: ⁨Source⁩، عملگر، ⁨Sink⁩. موتور آن را به وظایف موازی تبدیل می‌کند و روی ماشین‌های کارگر زمان‌بندی می‌کند. هر کارگر چند تکلیف اجرا می‌کند تا توان پردازش بالا برود.

شناخت این سه نقش مهم است: منبع می‌خواند، عملگر تبدیل می‌کند، سینک می‌نویسد. در اسلاید بعد می‌بینیم همه‌ی عملگرها یکسان موازی نمی‌شوند—فیلتر مستقل با تجمیع کلیددار فرق دارد.

</div>
-->

---
layout: default
class: sc
section: Parallelism
---

<div class="sc-kicker">Parallelism</div>

# Independent Work vs Keyed Work

<div class="sc-lead">Filters scale freely · keyed aggregates need same-key co-location.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="120" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Kafka partitions</text>
    <rect x="40" y="45" width="70" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="75" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">P0</text>
    <rect x="120" y="45" width="70" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="155" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">P1</text>
    <rect x="200" y="45" width="70" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="235" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">P2</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="75" :y1="90" :x2="75" :y2="120" color="#5eead4" :width="2" />
    <ScArrow :x1="155" :y1="90" :x2="155" :y2="120" color="#5eead4" :width="2" />
    <ScArrow :x1="235" :y1="90" :x2="235" :y2="120" color="#5eead4" :width="2" />
    <rect x="40" y="125" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="75" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">filter</text>
    <rect x="120" y="125" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="155" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">filter</text>
    <rect x="200" y="125" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="235" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">filter</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="310" y="100" width="140" height="90" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 3" />
    <text x="380" y="140" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Repartition</text>
    <text x="380" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">by campaign_id</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="460" :y1="145" :x2="520" :y2="100" color="#d8b4fe" :width="2" />
    <ScArrow :x1="460" :y1="145" :x2="520" :y2="145" color="#d8b4fe" :width="2" />
    <ScArrow :x1="460" :y1="145" :x2="520" :y2="190" color="#d8b4fe" :width="2" />
    <rect x="530" y="75" width="150" height="40" rx="8" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="605" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">count · camp A</text>
    <rect x="530" y="125" width="150" height="40" rx="8" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="605" y="150" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">count · camp B</text>
    <rect x="530" y="175" width="150" height="40" rx="8" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="605" y="200" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">count · camp C</text>
    <text x="800" y="150" fill="#93a6bd" style="font-size:12px">keyed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فیلتر ربات روی هر کلیک مستقل است؛ پارتیشن‌های ⁨Kafka⁩ می‌توانند موازی فیلتر شوند بدون هماهنگی زیاد. اما شمارش به‌ازای کمپین نیازمند این است که همه‌ی کلیک‌های یک ⁨campaign_id⁩ به یک تکلیف برسند—وگرنه هر کارگر فقط بخشی را می‌شمارد.

مرز ⁨repartitioning⁩ همان جایی است که جریان کلیددار شکل می‌گیرد. اسلاید بعد می‌بینیم هش کلید چطور مسیر را تعیین می‌کند—شبیه ⁨shuffle⁩ در ⁨MapReduce⁩.

</div>
-->

---
layout: default
class: sc
section: Keyed
---

<div class="sc-kicker">Keyed Streams</div>

# Hash the Key · Route Like a Shuffle

<div class="sc-lead">Same <code>campaign_id</code> → same count task · local state · no per-event coordination.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="200" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="140" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Incoming clicks</text>
    <text x="140" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">camp=A · camp=B</text>
    <text x="140" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">camp=A · camp=C</text>
    <text x="140" y="176" text-anchor="middle" fill="#93a6bd" style="font-size:11px">mixed order</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="260" :y1="130" :x2="340" :y2="130" color="#a5b4fc" :width="2.2" flow />
    <text x="300" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">hash</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="360" y="30" width="200" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="460" y="63" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Task 0 · A</text>
    <rect x="360" y="100" width="200" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="460" y="133" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Task 1 · B</text>
    <rect x="360" y="170" width="200" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="460" y="203" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Task 2 · C</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="620" y="80" width="260" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="750" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">MapReduce analogy</text>
    <text x="750" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shuffle by key → reduce task</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

موتور معمولاً ⁨campaign_id⁩ را هش می‌کند و هر کلید را به یک تکلیف شمارش می‌فرستد. چون همه‌ی رویدادهای یک کلید محلی‌اند، وضعیت کلیددار همان‌جا به‌روز می‌شود و برای هر کلیک نیازی به هماهنگی سراسری نیست.

این ایده شبیه ⁨shuffle⁩ در ⁨MapReduce⁩ است: گروه‌بندی بر اساس کلید قبل از تجمیع. وقتی یک کلید خیلی داغ می‌شود، همین مسیریابی تبدیل به مشکل می‌شود—اسلاید بعد ⁨hot key⁩ و دو راه‌حل درس را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Skew
---

<div class="sc-kicker">Hot Keys</div>

# Skew Breaks Naive Parallelism

<div class="sc-lead">More workers do not help if one campaign dominates a single task.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="160" height="160" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="120" y="85" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Task 0</text>
    <text x="120" y="115" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800">████</text>
    <text x="120" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">viral campaign</text>
    <text x="120" y="175" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">overloaded</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="220" y="70" width="140" height="100" rx="12" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="290" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Task 1</text>
    <text x="290" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">idle-ish</text>
    <rect x="380" y="70" width="140" height="100" rx="12" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="450" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Task 2</text>
    <text x="450" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">idle-ish</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="560" y="30" width="320" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="720" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">1 · Pre-aggregate</text>
    <text x="720" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local partial counts → then shuffle</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="560" y="140" width="320" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="720" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Split / salt the hot key</text>
    <text x="720" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sub-keys · combine later</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر یک کمپین ویروسی تقریباً همه‌ی ترافیک را بگیرد، یک تکلیف غرق می‌شود و بقیه بیکار می‌مانند. افزودن کارگر کمکی نمی‌کند چون کلید هنوز به همان شیار هش می‌رود.

درس دو علاج می‌دهد: پیش‌تجمیع محلی قبل از ⁨repartitioning⁩ تا حجم شافل کم شود؛ یا شکستن کلید داغ به زیرکلیدها—مثلاً با ⁨salt⁩—و ترکیب نتایج جزئی در مرحله‌ی دوم. اولی ترافیک شبکه را کم می‌کند؛ دومی موازی‌سازی واقعی روی همان کلید می‌دهد ولی پیچیدگی ترکیب دارد. بعد از مسیریابی، به خودِ وضعیت می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">State</div>

# State: Memory Between Events

<div class="sc-lead">Counts and recent <code>click_id</code>s must survive across arrivals on the keyed task.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="280" height="160" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="180" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Keyed task · camp A</text>
    <text x="180" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">12:00 → 1,204 clicks</text>
    <text x="180" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">12:01 → 318 clicks</text>
    <text x="180" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">per-campaign / minute</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="360" y="50" width="280" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Dedup set</text>
    <text x="500" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">seen click_id …</text>
    <text x="500" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">c9f2 · a1b3 · …</text>
    <text x="500" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">recently seen IDs</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="680" y="80" width="200" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="780" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Keyed state</text>
    <text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local to the task</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وضعیت اطلاعاتی است که بین رویدادها نگه داشته می‌شود. شمارش دقیقه‌ای کمپین بدون به‌خاطر سپردن شمارنده‌ی جاری ممکن نیست؛ حذف تکرار هم بدون مجموعه‌ی ⁨click_id⁩های دیده‌شده بی‌معناست.

وضعیت کلیددار معمولاً کنار همان تکلیفی می‌ماند که کلید به آن مسیریابی شده. این طراحی به‌روزرسانی محلی را سریع می‌کند، ولی اندازه و بازیابی وضعیت تبدیل به دغدغه‌ی عملیاتی می‌شود—اسلاید بعد حافظه، دیسک محلی، و انقضا را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: State Ops
---

<div class="sc-kicker">State Size · TTL</div>

# State Has Storage and Recovery Cost

<div class="sc-lead">Expire what you can · very large state slows restarts and rescaling.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="260" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="170" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Small state</text>
    <text x="170" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">in-memory</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fast · limited size</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="330" y="40" width="260" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Larger state</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">local disk / RocksDB</text>
    <text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">where the engine supports it</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="620" y="40" width="260" height="180" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="750" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">24h dedup TTL</text>
    <text x="750" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">old click_id expires</text>
    <text x="750" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bounds growth</text>
    <text x="750" y="190" text-anchor="middle" fill="#fecaca" style="font-size:11px">huge state → slow recover</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وضعیت کوچک می‌تواند در حافظه بماند. وقتی بزرگ می‌شود، برخی موتورها—مثل پشتیبانی رایج در ⁨Flink⁩—وضعیت را روی دیسک محلی با ⁨RocksDB⁩ نگه می‌دارند. این قابلیت به پیکربندی و موتور وابسته است، نه تضمین جهانی.

برای حذف تکرار، ⁨TTL⁩ مثلاً بیست‌وچهار ساعته ⁨click_id⁩های قدیمی را منقضی می‌کند تا رشد بی‌کران متوقف شود. وضعیت خیلی بزرگ بازیابی و تغییر مقیاس را کند و پرهزینه می‌کند. برای تحمل خرابی، باید از این وضعیت عکس پایدار گرفت—سراغ ⁨checkpoint⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Checkpoints
---

<div class="sc-kicker">Consistent Snapshots</div>

# Checkpoints: One Consistent Cut

<div class="sc-lead">Source offsets and operator state must represent the same processing point.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="115" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Kafka offsets</text>
    <text x="115" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">partition positions</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="220" y="40" width="150" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="295" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Operator state</text>
    <text x="295" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">counts · dedup</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="400" y="30" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Checkpoint barrier</text>
    <text x="500" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Flink-style alignment</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="620" :y1="75" :x2="700" :y2="75" color="#34d399" :width="2" flow />
    <rect x="710" y="40" width="170" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="795" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Durable store</text>
    <text x="795" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">async snapshot</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="460" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Independent snapshots can disagree — barriers coordinate a consistent cut</text>
    <text x="460" y="215" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Implementations vary by engine · Flink is a concrete example</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر هر عملگر جداگانه عکس بگیرد، ممکن است ⁨offset⁩ منبع و وضعیت شمارنده یک نقطه‌ی پردازش واحد را نشان ندهند—بازیابی ناسازگار می‌شود. ⁨checkpoint⁩های سازگار، موقعیت منبع و وضعیت عملگر را هم‌تراز می‌کنند.

در ⁨Flink⁩، ⁨checkpoint barrier⁩ها در جریان حرکت می‌کنند و عکس‌ها اغلب به‌صورت ناهم‌زمان روی ذخیره‌ی پایدار نوشته می‌شوند. این یک مثال مشخص است؛ همه‌ی موتورها دقیقاً همین سازوکار را پیاده نمی‌کنند، ولی نیاز به یک برش سازگار مشترک است. اسلاید بعد ⁨checkpoint⁩ را از ⁨savepoint⁩ جدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Savepoints
---

<div class="sc-kicker">Recovery vs Planned Change</div>

# Checkpoints vs Savepoints

<div class="sc-lead">Automatic recovery points · operator-triggered snapshots for planned work.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#99f6e4">Checkpoint</div>
    <div class="sc-card-sub mt-2">Automatic / periodic</div>
    <div class="mt-3" style="color:#d5e0ee; font-size:0.92rem; line-height:1.45">
      Failure recovery point. Engine takes consistent snapshots on an interval so crashes can resume cleanly.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s">
    <div class="sc-card-title" style="color:#fde68a">Savepoint</div>
    <div class="sc-card-sub mt-2">Manually / operator triggered</div>
    <div class="mt-3" style="color:#d5e0ee; font-size:0.92rem; line-height:1.45">
      Planned changes: upgrades, parallelism changes, or moving clusters — with a deliberate restore point.
    </div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; text-align:center">
  <div style="color:#e9d5ff; font-weight:700">Same snapshot idea · different operational intent</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Checkpoint⁩ معمولاً خودکار و دوره‌ای است و برای بازیابی بعد از خرابی ساخته می‌شود. ⁨Savepoint⁩ را اپراتور عمداً می‌گیرد تا تغییر برنامه‌ریزی‌شده انجام دهد: ارتقای نسخه، تغییر درجه‌ی موازی‌سازی، یا جابه‌جایی خوشه.

هر دو ایده‌ی عکس سازگار را دارند، ولی هدف عملیاتی فرق می‌کند. اگر فقط ⁨checkpoint⁩های خودکار را بشناسید، مهاجرت کنترل‌شده سخت می‌شود. حالا ببینیم بعد از یک کرش واقعی بازیابی چگونه پیش می‌رود.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Failure Recovery</div>

# Recover From the Latest Completed Checkpoint

<div class="sc-lead">Reload state · resume replayable sources · reprocess only post-checkpoint events.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="140" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="110" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Crash</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="195" :y1="70" :x2="250" :y2="70" color="#3a4d68" :width="2" />
    <rect x="260" y="30" width="180" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Restore checkpoint</text>
    <text x="350" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">latest completed</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="455" :y1="70" :x2="510" :y2="70" color="#3a4d68" :width="2" />
    <rect x="520" y="20" width="160" height="50" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="600" y="50" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Reload state</text>
    <rect x="520" y="80" width="160" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="600" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Resume offsets</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="700" :y1="70" :x2="760" :y2="70" color="#5eead4" :width="2" />
    <rect x="770" y="40" width="120" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="830" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Replay</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="170" width="680" height="70" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Kafka can retain &amp; replay · a plain non-replayable socket cannot</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Restored state already includes pre-checkpoint effects — replay is not double-counting inside the engine</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بعد از کرش، آخرین ⁨checkpoint⁩ کامل بازیابی می‌شود: وضعیت عملگر برمی‌گردد و منبع از ⁨offset⁩ ذخیره‌شده ادامه می‌دهد. رویدادهای بعد از آن نقطه دوباره پردازش می‌شوند، ولی چون وضعیت به همان نقطه برگشته، داخل موتور دوباره شمرده نمی‌شوند.

این الگو به منبع قابل‌بازپخش مثل ⁨Kafka⁩ وابسته است—باید رکوردها را در محدوده‌ی نگهداری نگه دارد. یک سوکت ساده بدون بازپخش نمی‌تواند همان بازیابی را بدهد؛ رویدادهایی که در پرواز بودند از دست می‌روند. فاصله‌ی بین ⁨checkpoint⁩ها هزینه‌ی تکرار کار بعد از خرابی را تعیین می‌کند.

</div>
-->

---
layout: default
class: sc
section: Frequency
---

<div class="sc-kicker">Operational Trade-Off</div>

# Checkpoint Frequency Trade-Off

<div class="sc-lead">Shorter intervals cut replay work · longer intervals cut snapshot overhead.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="400" height="160" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Frequent checkpoints</text>
    <text x="240" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">less reprocessing after a crash</text>
    <text x="240" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">higher CPU · I/O · network cost</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="50" width="400" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="100" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Infrequent checkpoints</text>
    <text x="680" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">cheaper steady-state overhead</text>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">longer catch-up after failure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨checkpoint⁩های پرتکرار بعد از خرابی کار تکرار را کم می‌کنند، ولی مصرف پردازنده، ورودی/خروجی و شبکه را در حالت عادی بالا می‌برند. فاصله‌ی بلندتر هزینه‌ی جاری را کم می‌کند و بازیابی را سنگین‌تر می‌کند.

هیچ فاصله‌ی جادویی برای همه‌ی بارها وجود ندارد. تصمیم به هزینه‌ی خرابی، اندازه‌ی وضعیت، و ظرفیت خوشه بستگی دارد. حتی با بازیابی درست وضعیت، تضمین خروجی به ⁨sink⁩ هنوز داستان جداگانه‌ای است—اسلاید بعد ⁨exactly-once⁩ را دقیق می‌شکافد.

</div>
-->

---
layout: default
class: sc
section: Exactly-Once
---

<div class="sc-kicker">End-to-End Correctness</div>

# Exactly-Once: The Whole Pipeline Matters

<div class="sc-lead">Engine state exactly-once ≠ automatic end-to-end exactly-once for every sink.</div>

<table class="sc-table mt-1" style="font-size:0.78rem">
  <thead>
    <tr>
      <th style="width:22%">Guarantee</th>
      <th>Meaning</th>
      <th>Sink implication</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#fde68a">At-most-once</td>
      <td>≤ 1 delivery · may lose</td>
      <td>No safe retry story</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#99f6e4">At-least-once</td>
      <td>≥ 1 · duplicates possible</td>
      <td>Needs idempotent writes</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#a7f3d0">Exactly-once</td>
      <td>Effectively once in supported bounds</td>
      <td>Idempotent upsert or transactional sink</td>
    </tr>
  </tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div v-click class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-card-title" style="color:#99f6e4; font-size:0.85rem">Idempotent upsert</div>
    <div class="sc-card-sub">Keyed overwrite · replay-safe</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-card-title" style="color:#fde68a; font-size:0.85rem">Transactional sink</div>
    <div class="sc-card-sub">Commit aligned with checkpoint</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پردازش وضعیت دقیقاً یک‌بار داخل موتور، به‌طور خودکار یعنی خروجی بیرونی دقیقاً یک‌بار نیست. صحت انتها‌به‌انتها به منبع قابل‌بازپخش، بازیابی سازگار، و رفتار ⁨sink⁩ بستگی دارد.

⁨At-most-once⁩ ممکن است از دست بدهد؛ ⁨at-least-once⁩ ممکن است تکرار کند؛ ⁨exactly-once⁩ فقط در مرزهای پشتیبانی‌شده معنا دارد. برای پایگاه، ⁨upsert⁩ کلیددار یا سینک تراکنشی کمک می‌کند. شارژ کارت یا ایمیل اثر جانبی بیرونی است—بازپخش آن‌ها را برنمی‌گرداند و باید ⁨idempotency⁩ خودشان را داشته باشند. حالا از تضمین تحویل به محور زمان می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Event Time
---

<div class="sc-kicker">Clocks</div>

# Event Time vs Processing Time

<div class="sc-lead">Business metrics usually care when the click happened — not when the worker saw it.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="80" y1="80" x2="840" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="220" cy="80" r="12" fill="#5eead4" />
    <text x="220" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">click occurs</text>
    <text x="220" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">12:00:59</text>
    <circle cx="620" cy="80" r="12" fill="#f4c14a" />
    <text x="620" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">arrives</text>
    <text x="620" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">12:01:04</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="100" y="150" width="320" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="260" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Event-time minute</text>
    <text x="260" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">12:00</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="500" y="150" width="320" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="660" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Processing-time minute</text>
    <text x="660" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">12:01</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کلیک در ساعت دوازده و صفر و پنجاه‌ونه رخ می‌دهد، ولی به‌خاطر تأخیر در ساعت دوازده و یک و چهار می‌رسد. با زمان رویداد در دقیقه‌ی دوازده می‌ماند؛ با زمان پردازش ممکن است در دقیقه‌ی دوازده‌ویک شمرده شود.

برای متریک کسب‌وکار تبلیغات معمولاً زمان وقوع مهم است، نه زمان دیدن کارگر. زمان پردازش گاهی برای نظارت داخلی یا هشدار مفید است. وقتی ترتیب ورود به هم می‌ریزد، به ⁨watermark⁩ نیاز داریم تا بدانیم پنجره را کی ببندیم.

</div>
-->

---
layout: default
class: sc
section: Watermarks
---

<div class="sc-kicker">Progress Estimate</div>

# Watermarks and Late Events

<div class="sc-lead">A watermark estimates event-time progress — not proof that nothing earlier can arrive.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="70" x2="860" y2="70" stroke="#2a3f5c" stroke-width="3" />
    <text x="140" y="40" fill="#93a6bd" style="font-size:11px">12:00</text>
    <text x="460" y="40" fill="#93a6bd" style="font-size:11px">12:01</text>
    <text x="760" y="40" fill="#93a6bd" style="font-size:11px">12:02</text>
    <rect x="100" y="55" width="280" height="30" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="240" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">window 12:00</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <line x1="460" y1="50" x2="460" y2="130" stroke="#f4c14a" stroke-width="3" />
    <text x="460" y="150" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">watermark → 12:01</text>
    <text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">12:00 window eligible</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <circle cx="200" cy="210" r="10" fill="#fb7185" />
    <text x="320" y="205" fill="#fecaca" style="font-size:13px" font-weight="700">late click · event time still 12:00:50</text>
    <text x="320" y="228" fill="#93a6bd" style="font-size:12px">discard · side output · or update — by configuration</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Watermark⁩ تخمینی از پیشرفت زمان رویداد است—معمولاً عقب‌تر از بزرگ‌ترین برچسب زمانی دیده‌شده—نه اثباتی که هیچ رویداد قدیمی‌تری نخواهد آمد. وقتی از مرز دوازده‌ویک عبور کند، پنجره‌ی دوازده می‌تواند برای خروجی واجد شرایط شود.

اگر کلیک دیر برسد، سیاست پیکربندی‌شده مشخص می‌کند: دور انداختن، فرستادن به ⁨side output⁩، یا به‌روزرسانی نتیجه. ⁨watermark⁩ تهاجمی تأخیر را کم و کامل بودن را قربانی می‌کند؛ محافظه‌کارانه برعکس. انتخاب کسب‌وکاری است، نه ویژگی جادویی موتور.

</div>
-->

---
layout: default
class: sc
section: Windows
---

<div class="sc-kicker">Window Types</div>

# Tumbling · Sliding · Session

<div class="sc-lead">Different ways to group an unbounded click stream into finite buckets.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="40" y="35" fill="#99f6e4" style="font-size:13px" font-weight="800">Tumbling</text>
    <rect x="40" y="50" width="120" height="36" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <rect x="170" y="50" width="120" height="36" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <rect x="300" y="50" width="120" height="36" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="230" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fixed · non-overlapping · e.g. 1-min campaign counts</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="40" y="145" fill="#fde68a" style="font-size:13px" font-weight="800">Sliding</text>
    <rect x="40" y="160" width="160" height="28" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <rect x="100" y="195" width="160" height="28" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="280" y="210" fill="#93a6bd" style="font-size:11px">overlap · e.g. last 5 min every 1 min</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="520" y="145" fill="#e9d5ff" style="font-size:13px" font-weight="800">Session</text>
    <rect x="520" y="165" width="90" height="28" rx="6" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
    <rect x="630" y="165" width="40" height="28" rx="6" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c" stroke-dasharray="3 2" />
    <rect x="690" y="165" width="110" height="28" rx="6" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
    <text x="700" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">gap closes a session · e.g. user browsing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Tumbling⁩ پنجره‌های ثابت بدون هم‌پوشانی است—مثل شمارش یک‌دقیقه‌ای کمپین. ⁨Sliding⁩ هم‌پوشان است؛ مثلاً پنج دقیقه‌ی اخیر را هر یک دقیقه تازه می‌کند و برای روند نرم‌تر مفید است.

⁨Session⁩ با فاصله‌ی سکوت بسته می‌شود و برای رفتار کاربر در مرور سایت مناسب‌تر است تا سطل‌های ساعت‌دیواری. انتخاب پنجره باید با سؤال کسب‌وکار جور باشد. وقتی دو جریان را به هم وصل می‌کنیم، باز هم به افق زمانی محدود نیاز داریم—اسلاید بعد جوین جریان‌به‌جریان.

</div>
-->

---
layout: default
class: sc
section: Joins
---

<div class="sc-kicker">Stream · Stream</div>

# Time-Bounded Stream Joins

<div class="sc-lead">Match clicks to impressions by user and ad — only within a time horizon.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="200" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="140" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Impressions</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user_id + ad_id</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="150" width="200" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="140" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Clicks</text>
    <text x="140" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user_id + ad_id</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="260" :y1="80" :x2="340" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="260" :y1="190" :x2="340" :y2="150" color="#3a4d68" :width="2" />
    <rect x="350" y="85" width="240" height="90" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="470" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Join · 30 min horizon</text>
    <text x="470" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retain recent state only</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="610" :y1="130" :x2="690" :y2="130" color="#34d399" :width="2" />
    <rect x="700" y="95" width="180" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="790" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Matched pairs</text>
    <text x="790" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">expire older rows</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای نسبت کلیک به نمایش، نمایش‌ها و کلیک‌ها را روی ⁨user_id + ad_id⁩ در یک افق مثلاً سی‌دقیقه‌ای جوین می‌کنیم. جریان‌های بی‌کران بدون افق زمانی، وضعیت جوین را بی‌نهایت بزرگ می‌کنند.

موتور فقط نمایش‌های اخیر لازم را نگه می‌دارد و رکوردهای قدیمی‌تر را منقضی می‌کند. این همان مدیریت وضعیت هدفمند است: به اندازه‌ی افق کسب‌وکار حافظه مصرف کنید، نه بیشتر. غنی‌سازی با داده‌ی مرجع داستان نزدیک اما متفاوتی است—اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Enrichment
---

<div class="sc-kicker">Enrichment</div>

# Enrich From State · Not Every DB Lookup

<div class="sc-lead">CDC keeps advertiser name and budget in processor state beside the click path.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Campaign DB</text>
    <text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">name · budget</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="250" :y1="65" :x2="330" :y2="65" color="#7dd3fc" :width="2" flow />
    <rect x="340" y="30" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="420" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">CDC / changelog</text>
    <text x="420" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">into state view</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="150" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="140" y="180" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Click events</text>
    <text x="140" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Kafka</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="250" :y1="185" :x2="520" :y2="120" color="#f4c14a" :width="2" />
    <ScArrow :x1="510" :y1="80" :x2="560" :y2="100" color="#5eead4" :width="2" />
    <rect x="560" y="90" width="300" height="100" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="710" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Processor state join</text>
    <text x="710" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">enrich click with advertiser fields</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای این‌که برای هر کلیک به پایگاه کمپین درخواست بزنید، تغییرات جدول را با ⁨CDC⁩ یا ⁨changelog⁩ وارد نمای وضعیت پردازنده می‌کنید. کلیک‌ها همان وضعیت محلی را می‌خوانند و نام تبلیغ‌کننده و بودجه را می‌گیرند.

این الگو تأخیر و فشار روی پایگاه را کم می‌کند، ولی تازگی داده به تأخیر ⁨CDC⁩ وابسته است و خود وضعیت باید مدیریت و بازیابی شود. وقتی سینک کند شود، حتی غنی‌سازی درست هم عقب می‌افتد—اسلاید بعد ⁨backpressure⁩ و ⁨consumer lag⁩.

</div>
-->

---
layout: default
class: sc
section: Backpressure
---

<div class="sc-kicker">Flow Control</div>

# Backpressure and Consumer Lag

<div class="sc-lead">Downstream slowness propagates upstream — Kafka buffers only within retention.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="90" width="120" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="100" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Kafka</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="175" :y1="120" :x2="220" :y2="120" color="#fb7185" :width="2" />
    <rect x="230" y="90" width="110" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="285" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">Filter</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="355" :y1="120" :x2="400" :y2="120" color="#fb7185" :width="2" />
    <rect x="410" y="90" width="110" height="60" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="465" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Count</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="535" :y1="120" :x2="580" :y2="120" color="#fb7185" :width="2" />
    <rect x="590" y="90" width="130" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="655" y="115" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">DB sink</text>
    <text x="655" y="135" text-anchor="middle" fill="#fecaca" style="font-size:10px">SLOW</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="40" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">← backpressure propagates upstream</text>
    <rect x="40" y="185" width="680" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="380" y="215" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Growing consumer lag ⇒ pipeline falling behind (retention still limits buffer)</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="820" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Flink credit-based</text>
    <text x="820" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:10px">flow control = example</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی ⁨sink⁩ پایگاه کند می‌شود، تکلیف شمارش کند می‌شود، فیلتر کند می‌شود، و منبع ⁨Kafka⁩ آهسته‌تر می‌خواند—⁨backpressure⁩ به بالا دست منتشر می‌شود. ⁨Kafka⁩ می‌تواند رویدادهای منتظر را نگه دارد، ولی فقط تا سقف نگهداری؛ بافر ابدی نیست.

رشد پایدار ⁨consumer lag⁩ یعنی خط لوله عقب افتاده: یا ظرفیت کم است یا گلوگاه دارید. کنترل جریان مبتنی بر اعتبار در ⁨Flink⁩ یک مثال است، نه سازوکار جهانی همه‌ی موتورها. با این زمینه، سراغ مقایسه‌ی محصولات می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Engines
---

<div class="sc-kicker">Comparison</div>

# Engine Comparison

<div class="sc-lead">Capabilities and latency depend on workload and configuration — not absolute ranks.</div>

<table class="sc-table mt-2" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:16%">Engine</th>
      <th style="width:22%">What it is</th>
      <th style="width:28%">Model / deploy</th>
      <th>Strengths · trade-offs</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fde68a">Flink</td>
      <td>Distributed engine</td>
      <td>Cluster or managed service</td>
      <td>Event-time · large state · checkpoints · ops cost</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#99f6e4">Kafka Streams</td>
      <td>Java library</td>
      <td>Embedded in app instances</td>
      <td>Kafka I/O · local state + changelog restore</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#a7f3d0">Spark SS</td>
      <td>On Spark</td>
      <td>Micro-batches by default*</td>
      <td>DataFrame/SQL · existing Spark skills</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#e9d5ff">Apache Beam</td>
      <td>Programming model</td>
      <td>Runs on Flink / Spark / Dataflow</td>
      <td>Portable API · not an engine itself</td>
    </tr>
  </tbody>
</table>

<div class="mt-2 muted" style="font-size:0.72rem">*As described in the lesson source · figures are workload-dependent examples, not guarantees.</div>

<!--
<div dir="rtl" lang="fa">

⁨Flink⁩ موتور توزیع‌شده با عملیات غنی زمان رویداد، وضعیت بزرگ و ⁨checkpoint⁩ سازگار است—خوشه یا سرویس مدیریت‌شده هزینه‌ی عملیاتی دارد. ⁨Kafka Streams⁩ کتابخانه‌ی ⁨Java⁩ داخل نمونه‌های اپلیکیشن است؛ ورودی/خروجی حول ⁨Kafka⁩ می‌چرخد و وضعیت محلی با موضوع ⁨changelog⁩ بازیابی می‌شود.

⁨Spark Structured Streaming⁩ روی ⁨Spark⁩ است و طبق منبع درس به‌طور پیش‌فرض ⁨micro-batch⁩؛ مدل ⁨DataFrame/SQL⁩ و تخصص موجود تیم را حفظ می‌کند. ⁨Apache Beam⁩ مدل برنامه‌نویسی یکپارچه است نه موتور اجرا؛ روی ⁨Flink⁩، ⁨Spark⁩ یا ⁨Google Cloud Dataflow⁩ اجرا می‌شود. اعداد تأخیر را به‌عنوان مثال وابسته به بار بخوانید، نه تضمین. اسلاید بعد چارچوب انتخاب است.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Selection</div>

# Choosing an Engine

<div class="sc-lead">Fit the requirements — there is no universal ranking.</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="280" y="8" width="360" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="33" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Latency target?</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="70" width="200" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="140" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Existing Spark stack?</text>
    <rect x="260" y="70" width="200" height="50" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="360" y="100" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Kafka-centric · Java?</text>
    <rect x="480" y="70" width="200" height="50" rx="10" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="580" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Heavy state · event time?</text>
    <rect x="700" y="70" width="180" height="50" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="790" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Sources · sinks</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="150" width="680" height="50" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Ops appetite: self-managed cluster vs managed service</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Managed options reduce toil — they do not erase operational responsibility</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

انتخاب را از نیاز شروع کنید نه از محبوبیت: هدف تأخیر، پشته‌ی موجود ⁨Spark⁩ یا ⁨Kafka⁩، تیم ⁨Java⁩، پیچیدگی وضعیت و زمان رویداد، نیاز منبع و سینک، و اشتهای عملیاتی برای خوشه یا سرویس مدیریت‌شده.

سرویس‌های مدیریت‌شده از منبع درس گزینه‌اند و بار را کم می‌کنند، ولی مسئولیت پیکربندی، صحت، و نظارت را صفر نمی‌کنند. تناسب مهم‌تر از رتبه‌بندی جهان‌شمول است. اسلاید آخر کل مسیر کلیک تبلیغ را جمع می‌بندد.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">End-to-End</div>

# From Raw Click to Reliable Minute Count

<div class="sc-lead">Partitioning · state · replay · time · sinks · operations — the whole pipeline.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="90" width="90" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="55" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">Clicks</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="110" :y1="115" :x2="140" :y2="115" color="#3a4d68" :width="2" />
    <rect x="145" y="80" width="100" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="195" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">Parallel</text>
    <text x="195" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:9px">filter tasks</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="115" :x2="285" :y2="115" color="#fb7185" :width="2" />
    <rect x="290" y="80" width="100" height="70" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="340" y="110" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="800">Repartition</text>
    <text x="340" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:9px">campaign key</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="400" :y1="115" :x2="430" :y2="115" color="#d8b4fe" :width="2" />
    <rect x="435" y="70" width="110" height="90" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="490" y="105" text-anchor="middle" fill="#e9d5ff" style="font-size:10px" font-weight="800">State</text>
    <text x="490" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:9px">+ checkpoint</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="555" :y1="115" :x2="585" :y2="115" color="#f4c14a" :width="2" />
    <rect x="590" y="80" width="110" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="645" y="110" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">Event time</text>
    <text x="645" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:9px">window</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="710" :y1="115" :x2="740" :y2="115" color="#34d399" :width="2" />
    <rect x="745" y="90" width="150" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="820" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Advertiser sink</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Backpressure keeps the chain honest when the sink slows</text>
    <text x="460" y="240" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Reliable streaming results are a pipeline property</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر را جمع کنیم: کلیک خام از ⁨Kafka⁩ وارد وظایف موازی فیلتر می‌شود، روی ⁨campaign_id⁩ دوباره پارتیشن می‌شود، در وضعیت کلیددار با ⁨checkpoint⁩ پایدار می‌ماند، در پنجره‌ی زمان رویداد شمارش می‌شود، و با رفتار درست ⁨sink⁩ به تبلیغ‌کننده می‌رسد—در حالی که ⁨backpressure⁩ زنجیره را وقتی سینک کند است صادق نگه می‌دارد.

نتیجه‌ی درست جریان، خاصیت کل خط لوله است: پارتیشن‌بندی، وضعیت، بازپخش، زمان، سینک، و عملیات. ممنون که همراه بودید؛ اگر تجربه‌ای از انتخاب بین ⁨Flink⁩، ⁨Kafka Streams⁩ یا ⁨Spark Structured Streaming⁩ دارید در کامنت‌ها بنویسید و اگر این مجموعه مفید است سابسکرایب را فراموش نکنید.

</div>
-->
