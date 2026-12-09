---
theme: default
title: Batch vs Stream Processing
info: |
  Batch vs Stream Processing — System Design Fundamentals, Session 128.
  A Persian-narrated educational video covering bounded vs unbounded data,
  batch jobs and throughput, streaming pipelines, windows, event time and
  watermarks, stateful processing, checkpoints, processing guarantees,
  micro-batching, Lambda and Kappa architectures, and a practical decision guide.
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
  ogTitle: Batch vs Stream Processing
  ogDescription: When to process data in batches vs continuously
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 128</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Processing</div>
<h1 style="font-size: 2.25rem; line-height: 1.08">Batch vs Stream<br><span style="color:#f4c14a">Processing</span></h1>
<div class="mt-4 text-xl muted leading-snug">Two teams · one event stream<br>When should data be processed?</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="140" y="20" width="180" height="56" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="54" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order events</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="180" :y1="86" :x2="100" :y2="140" color="#3a4d68" :width="2" />
    <ScArrow :x1="280" :y1="86" :x2="360" :y2="140" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="20" y="150" width="170" height="100" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="105" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Finance</text>
    <text x="105" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">next-day revenue</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="270" y="150" width="170" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="355" y="190" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Fraud</text>
    <text x="355" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">before payment</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="230" y="290" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Same events · different latency needs</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و بیست‌وهشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Batch vs Stream Processing⁩ است: داده را چه زمانی پردازش کنیم؟

تصور کنید یک فروشگاه آنلاین. تیم مالی می‌تواند گزارش درآمد را فردا ببیند. تیم تقلب نمی‌تواند تا بعد از تأیید پرداخت صبر کند—باید همان لحظه سفارش را ارزیابی کند. هر دو تیم به یک جریان رویداد سفارش نگاه می‌کنند، اما نیاز تأخیرشان کاملاً فرق دارد.

در حدود دوازده تا چهارده دقیقه‌ی آینده تفاوت ⁨batch⁩ و ⁨stream⁩، پنجره‌ها، زمان رویداد، ⁨watermark⁩، تضمین‌های پردازش، و معماری‌های ⁨Lambda⁩ و ⁨Kappa⁩ را مرور می‌کنیم—دقیقاً در مرزهایی که درس مشخص کرده است.

</div>
-->

---
layout: default
class: sc
section: Core
---

<div class="sc-kicker">Core Distinction</div>

# Collect Then Process · Or Process As Events Arrive

<div class="sc-lead">Latency requirements drive the choice — not fashion.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="28" fill="#93a6bd" style="font-size:13px" font-weight="700">Event timeline</text>
    <line x1="40" y1="70" x2="880" y2="70" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="120" cy="70" r="10" fill="#5eead4" />
    <circle cx="280" cy="70" r="10" fill="#5eead4" />
    <circle cx="440" cy="70" r="10" fill="#5eead4" />
    <circle cx="600" cy="70" r="10" fill="#5eead4" />
    <circle cx="760" cy="70" r="10" fill="#5eead4" />
    <text x="120" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e1</text>
    <text x="280" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e2</text>
    <text x="440" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e3</text>
    <text x="600" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e4</text>
    <text x="760" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e5</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="80" y="130" width="360" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="260" y="168" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Batch</text>
    <text x="260" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Collect, then process</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="480" y="130" width="360" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="660" y="168" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Stream</text>
    <text x="660" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Process as events arrive</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمایز اصلی ساده است. در ⁨batch processing⁩ رویدادها را جمع می‌کنید و بعد روی مجموعه پردازش می‌کنید. در ⁨stream processing⁩ هر رویداد را تقریباً به‌محض رسیدن پردازش می‌کنید.

روی محور زمان، رویدادها یکی‌یکی می‌آیند. اگر نیازتان گزارش شبانه است، جمع‌کردن و بعد پردازش منطقی است. اگر باید قبل از تأیید پرداخت تصمیم بگیرید، باید همان لحظه واکنش نشان دهید. انتخاب را نیاز تأخیر تعیین می‌کند، نه مد روز تکنولوژی.

</div>
-->

---
layout: default
class: sc
section: Batch
---

<div class="sc-kicker">Batch Processing</div>

# Bounded Work With a Beginning and an End

<div class="sc-lead">A day’s orders land in storage · a nightly job finishes · a report is ready.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="200" height="120" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="130" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Day’s orders</text>
    <text x="130" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bounded input</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="250" :y1="100" :x2="320" :y2="100" color="#3a4d68" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="330" y="40" width="220" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="440" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Nightly job</text>
    <text x="440" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">scheduled · starts &amp; ends</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="570" :y1="100" :x2="640" :y2="100" color="#3a4d68" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="650" y="40" width="240" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="770" y="90" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Reporting table</text>
    <text x="770" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">revenue · KPIs</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="160" y="195" width="600" height="48" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Bounded input · job has a clear start and finish</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Batch processing⁩ روی ورودی ⁨bounded⁩ کار می‌کند: مجموعه‌ای محدود مثل سفارش‌های یک روز. جاب زمان‌بندی‌شده شبانه شروع می‌شود، داده را می‌خواند، پردازش می‌کند، و تمام می‌شود. خروجی معمولاً یک جدول گزارش یا ⁨KPI⁩ است.

نکته‌ی تعریف این است: هم ورودی مرز دارد، هم خود جاب آغاز و پایان مشخص دارد. این همان الگویی است که تیم مالی برای گزارش درآمد روز بعد استفاده می‌کند.

</div>
-->

---
layout: default
class: sc
section: Batch
---

<div class="sc-kicker">Batch · Inside a Job</div>

# Collect → Schedule → Process → Write

<div class="sc-lead">Object storage or a warehouse feeds distributed workers that combine results.</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="90" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="80" y="132" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Collect</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="150" :y1="125" :x2="190" :y2="125" color="#3a4d68" :width="2" />
    <rect x="200" y="90" width="120" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="260" y="132" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Schedule</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="330" :y1="125" :x2="370" :y2="125" color="#3a4d68" :width="2" />
    <rect x="380" y="40" width="200" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="480" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Read / split</text>
    <rect x="380" y="105" width="200" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="480" y="137" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Process in parallel</text>
    <rect x="380" y="170" width="200" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="480" y="202" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Combine</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="590" :y1="125" :x2="640" :y2="125" color="#3a4d68" :width="2" />
    <rect x="650" y="90" width="240" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Write output</text>
    <text x="770" y="144" text-anchor="middle" fill="#93a6bd" style="font-size:11px">warehouse / tables</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Often: object storage or data warehouse + distributed workers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درون یک جاب ⁨batch⁩ معمولاً این مسیر را می‌بینید: داده جمع می‌شود، جاب زمان‌بندی می‌شود، ورودی خوانده و تقسیم می‌شود، ⁨worker⁩های توزیع‌شده موازی پردازش می‌کنند، نتایج ترکیب می‌شوند، و خروجی نوشته می‌شود.

منبع درس داده را اغلب در ⁨object storage⁩ یا ⁨data warehouse⁩ می‌گذارد و کار موازی را به ⁨worker⁩های توزیع‌شده می‌سپارد. این مدل برای حجم زیاد و بهینه‌سازی ⁨throughput⁩ طراحی شده است.

</div>
-->

---
layout: default
class: sc
section: Batch
---

<div class="sc-kicker">Batch · Strengths</div>

# Why Batch Works Well

<div class="sc-lead">High throughput · simpler validation · safe reruns and backfills · bursty resources.</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Throughput</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem; line-height:1.4">Optimize for moving large volumes efficiently</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Reasoning</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem; line-height:1.4">Fixed input is easier to test and validate</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.68rem">Rerun / backfill</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem; line-height:1.4">Same bounded input can be replayed for history</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.68rem">Resources</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem; line-height:1.4">Spin up for the job · shut down after</div>
  </div>
</div>

<div v-click class="sc-chip gold mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; padding:0.55rem 1rem">
  Safe rerun: replace a whole output partition — do not blindly append
</div>

<!--
<div dir="rtl" lang="fa">

چرا ⁨batch⁩ خوب کار می‌کند؟ چون برای ⁨throughput⁩ بالا بهینه‌سازی می‌شود، با ورودی ثابت ساده‌تر استدلال و تست می‌شود، می‌توان روی همان ورودی تاریخی ⁨rerun⁩ و ⁨backfill⁩ کرد، و منابع را فقط برای مدت جاب بالا می‌آورید.

برای ⁨rerun⁩ ایمن، منبع درس مثال روشنی می‌دهد: به‌جای چسباندن کورکورانه‌ی ردیف‌ها به خروجی، کل یک ⁨partition⁩ خروجی را جایگزین کنید تا تکراری یا نیمه‌کاره نماند. بعداً می‌بینیم که این سادگی با تأخیر بالاتر همراه است.

</div>
-->

---
layout: default
class: sc
section: Batch
---

<div class="sc-kicker">Batch · Limitation</div>

# The Main Cost: Stale Results

<div class="sc-lead">A daily job can leave answers nearly <b>24 hours</b> behind.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="840" height="70" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="80" y="82" fill="#93a6bd" style="font-size:13px">00:00</text>
    <text x="460" y="82" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Orders arrive all day</text>
    <text x="840" y="82" text-anchor="end" fill="#93a6bd" style="font-size:13px">24:00</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="700" y="140" width="180" height="70" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="790" y="170" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Nightly run</text>
    <text x="790" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">report ready</text>
    <path d="M790 140 L790 110" stroke="#f87171" stroke-width="2" />
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="40" y="140" width="520" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="300" y="172" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Morning order stays stale until tomorrow</text>
    <text x="300" y="196" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Typical batch latency: minutes to hours — not a guarantee</text>
  </g>
</svg>

<div v-click class="mt-2 muted" style="font-size:0.92rem">Running every few seconds repeats scheduling, startup, input-read, and output-write overhead.</div>

<!--
<div dir="rtl" lang="fa">

محدودیت اصلی ⁨batch⁩ کهنگی نتیجه است. اگر جاب روزانه باشد، سفارشی که صبح ثبت شده ممکن است تقریباً تا بیست‌وچهار ساعت بعد در گزارش نیاید. تأخیر معمول ⁨batch⁩ از چند دقیقه تا چند ساعت است—این بازه‌ی رایج است، نه تضمین.

اگر بخواهید جاب را هر چند ثانیه اجرا کنید، سربار زمان‌بندی، روشن شدن، خواندن ورودی و نوشتن خروجی مدام تکرار می‌شود. برای تأخیر خیلی پایین، مدل دیگری لازم است—و آن همان ⁨stream processing⁩ است.

</div>
-->

---
layout: default
class: sc
section: Stream
---

<div class="sc-kicker">Stream Processing</div>

# Unbounded Input · Continuously Running Jobs

<div class="sc-lead">Fraud checks evaluate a new order shortly after it arrives — not after payment approval.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <text x="40" y="50" fill="#93a6bd" style="font-size:13px" font-weight="700">Unbounded event stream →</text>
    <circle cx="120" cy="80" r="9" fill="#f4c14a" />
    <circle cx="260" cy="80" r="9" fill="#f4c14a" />
    <circle cx="400" cy="80" r="9" fill="#f4c14a" />
    <circle cx="540" cy="80" r="9" fill="#f4c14a" />
    <circle cx="680" cy="80" r="9" fill="#f4c14a" />
    <circle cx="820" cy="80" r="9" fill="#5eead4" />
    <text x="820" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:11px">new order</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="620" y="140" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="178" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Fraud check</text>
    <text x="750" y="206" text-anchor="middle" fill="#93a6bd" style="font-size:12px">evaluate shortly after arrival</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="40" y="150" width="340" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="210" y="192" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Long-running job · no natural end</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Stream processing⁩ ورودی ⁨unbounded⁩ را به‌صورت پیوسته پردازش می‌کند. جاب معمولاً طولانی‌مدت است و پایان طبیعی ندارد. به مثال تقلب برگردیم: سفارش جدید باید کمی بعد از رسیدن ارزیابی شود—نه بعد از تأیید پرداخت.

اینجا بهینه‌سازی روی تأخیر پایین است. اما وقتی ورودی تمام نمی‌شود، سؤال‌های تازه‌ای پیش می‌آید: پنجره، زمان رویداد، وضعیت، و بازیابی. در اسلاید بعد خط لوله‌ی رایج را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Stream
---

<div class="sc-kicker">Stream · Pipeline</div>

# A Typical Streaming Pipeline

<div class="sc-lead">Producers → broker → stream processor → destinations.</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="30" width="150" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">App servers</text>
    <rect x="20" y="95" width="150" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Mobile apps</text>
    <rect x="20" y="160" width="150" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="190" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">IoT devices</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="180" :y1="120" :x2="230" :y2="120" color="#3a4d68" :width="2" />
    <rect x="240" y="70" width="180" height="100" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="330" y="110" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Kafka</text>
    <text x="330" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">durable partitions</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="430" :y1="120" :x2="480" :y2="120" color="#3a4d68" :width="2" />
    <rect x="490" y="55" width="190" height="130" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="585" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Stream</text>
    <text x="585" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">processor</text>
    <text x="585" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Flink · Kafka Streams</text>
    <text x="585" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Spark Structured Streaming</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="690" :y1="100" :x2="740" :y2="70" color="#3a4d68" :width="2" />
    <ScArrow :x1="690" :y1="120" :x2="740" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="690" :y1="140" :x2="740" :y2="170" color="#3a4d68" :width="2" />
    <rect x="750" y="30" width="150" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="825" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Database</text>
    <rect x="750" y="85" width="150" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="825" y="110" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Cache / notify</text>
    <rect x="750" y="140" width="150" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="825" y="165" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Another topic</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Consumers read at their own pace and resume from offsets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خط لوله‌ی رایج این‌طور است: ⁨producer⁩هایی مثل سرور اپلیکیشن، اپ موبایل، یا دستگاه ⁨IoT⁩ رویداد می‌فرستند. ⁨Kafka⁩ به‌عنوان ⁨message broker⁩ رویدادها را در ⁨partition⁩ها به‌صورت پایدار نگه می‌دارد. مصرف‌کننده‌ها با سرعت خودشان می‌خوانند و از ⁨offset⁩ ادامه می‌دهند.

سپس یک ⁨stream processor⁩ مثل ⁨Flink⁩، ⁨Kafka Streams⁩، یا ⁨Spark Structured Streaming⁩ داده را پردازش می‌کند و خروجی را به پایگاه داده، ⁨cache⁩، سرویس اعلان، یا یک ⁨topic⁩ دیگر می‌نویسد. در اسلاید بعد می‌بینیم هر ابزار معمولاً کجا بهتر می‌نشیند.

</div>
-->

---
layout: default
class: sc
section: Stream
---

<div class="sc-kicker">Stream · Tool Fit</div>

# Choosing a Stream Processor

<div class="sc-lead">Guidance from the lesson — not exclusive capabilities.</div>

<div class="sc-grid-3 mt-4" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Flink</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Low-latency stateful</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Fits pipelines that need low latency, state, and event-time logic</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Kafka Streams</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Close to Kafka</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Natural for services near Kafka, especially Kafka-to-Kafka transforms</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Spark SS</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Shared Spark logic</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Fits teams already on Spark who want to share batch and stream code</div>
  </div>
</div>

<div v-click class="mt-5 muted sc-in" style="--d:.08s; font-size:0.95rem; text-align:center">
  These are fit notes — not a claim that only one tool can do each job.
</div>

<!--
<div dir="rtl" lang="fa">

راهنمای انتخاب از روی درس این است: ⁨Flink⁩ برای خط لوله‌های کم‌تأخیر، دارای وضعیت، و وابسته به ⁨event time⁩ مناسب است. ⁨Kafka Streams⁩ برای سرویس‌هایی که نزدیک ⁨Kafka⁩ زندگی می‌کنند—به‌ویژه تبدیل ⁨Kafka-to-Kafka⁩—طبیعی است. ⁨Spark Structured Streaming⁩ برای تیم‌هایی خوب است که همین حالا ⁨Spark⁩ دارند و می‌خواهند منطق ⁨batch⁩ و ⁨stream⁩ را مشترک نگه دارند.

این‌ها راهنمای تناسب‌اند، نه انحصار قابلیت. حالا سؤال بنیادی جریان بی‌پایان را باز می‌کنیم: بدون پایان، چطور جمع بزنیم؟

</div>
-->

---
layout: default
class: sc
section: Windows
---

<div class="sc-kicker">Windows</div>

# An Endless Stream Has No Grand Total

<div class="sc-lead">Windows carve finite groups so continuous aggregation can produce answers.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <text x="460" y="40" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Cannot wait for “all events forever” to finish</text>
    <circle cx="100" cy="80" r="8" fill="#5eead4" />
    <circle cx="200" cy="80" r="8" fill="#5eead4" />
    <circle cx="300" cy="80" r="8" fill="#5eead4" />
    <circle cx="400" cy="80" r="8" fill="#5eead4" />
    <circle cx="500" cy="80" r="8" fill="#5eead4" />
    <circle cx="600" cy="80" r="8" fill="#5eead4" />
    <circle cx="700" cy="80" r="8" fill="#5eead4" />
    <circle cx="800" cy="80" r="8" fill="#5eead4" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="80" y="130" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Window 1</text>
    <rect x="320" y="130" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="420" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Window 2</text>
    <rect x="560" y="130" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="660" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Window 3</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

روی جریان بی‌پایان نمی‌توانید مثل یک مجموعه‌ی کامل صبر کنید تا «همه چیز» تمام شود و بعد جمع بزنید—چون هرگز تمام نمی‌شود. ⁨Window⁩ها گروه‌های محدودی از رویدادها می‌سازند تا تجمیع پیوسته معنا پیدا کند.

مثلاً به‌جای «مجموع کل تاریخ»، می‌پرسید «چند سفارش در این یک دقیقه؟» انتخاب نوع پنجره معنای نتیجه را عوض می‌کند—در اسلاید بعد سه نوع رایج را مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Windows
---

<div class="sc-kicker">Windows · Three Types</div>

# Tumbling · Sliding · Session

<div class="sc-lead">Window choice changes what the number means — start from the requirement.</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <text x="20" y="28" fill="#99f6e4" style="font-size:13px" font-weight="800">Tumbling</text>
    <text x="140" y="28" fill="#93a6bd" style="font-size:12px">fixed, non-overlapping · e.g. 1-minute order counts</text>
    <rect x="20" y="45" width="120" height="36" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect x="150" y="45" width="120" height="36" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect x="280" y="45" width="120" height="36" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect x="410" y="45" width="120" height="36" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="20" y="120" fill="#fde68a" style="font-size:13px" font-weight="800">Sliding</text>
    <text x="140" y="120" fill="#93a6bd" style="font-size:12px">5-minute window · update every 10 seconds</text>
    <rect x="20" y="140" width="220" height="30" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <rect x="90" y="175" width="220" height="30" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <rect x="160" y="210" width="220" height="30" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <text x="480" y="120" fill="#c7d2fe" style="font-size:13px" font-weight="800">Session</text>
    <text x="580" y="120" fill="#93a6bd" style="font-size:12px">ends after 30 min inactivity</text>
    <rect x="480" y="145" width="90" height="28" rx="8" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <rect x="580" y="145" width="70" height="28" rx="8" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <text x="700" y="164" fill="#93a6bd" style="font-size:12px">gap…</text>
    <rect x="760" y="145" width="120" height="28" rx="8" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <text x="480" y="210" fill="#93a6bd" style="font-size:12px">activity-driven boundaries · not a fixed clock grid</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه نوع رایج: ⁨tumbling window⁩ پنجره‌های ثابت و بدون هم‌پوشانی است—مثل شمارش سفارش در هر یک دقیقه. ⁨sliding window⁩ طول ثابت دارد ولی جلو می‌رود؛ مثلاً پنجره‌ی پنج‌دقیقه‌ای که هر ده ثانیه به‌روز می‌شود و پنجره‌ها هم‌پوشانی دارند.

⁨session window⁩ مرز ساعت ثابت ندارد؛ بعد از مثلاً سی دقیقه بی‌فعالیتی بسته می‌شود. انتخاب پنجره معنای عدد را عوض می‌کند، پس باید از نیاز محصول شروع کنید، نه از عادت پیاده‌سازی.

</div>
-->

---
layout: default
class: sc
section: Time
---

<div class="sc-kicker">Time Semantics</div>

# Event Time vs Processing Time

<div class="sc-lead">Placed at <b>12:01</b> · arrives at the processor at <b>12:06</b> after a network delay.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="280" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Event time · 12:01</text>
    <text x="180" y="96" text-anchor="middle" fill="#93a6bd" style="font-size:12px">when the order was placed</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="360" y="30" width="240" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="480" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Ingestion time</text>
    <text x="480" y="96" text-anchor="middle" fill="#93a6bd" style="font-size:12px">when the broker accepted it</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="640" y="30" width="240" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="760" y="68" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Processing · 12:06</text>
    <text x="760" y="96" text-anchor="middle" fill="#93a6bd" style="font-size:12px">when the job sees it</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="160" width="680" height="70" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="192" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Event-time and processing-time windows may count it differently</text>
    <text x="460" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same order · different bucket depending on which clock you use</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

زمان رویداد یعنی وقتی سفارش واقعاً ثبت شده—اینجا ساعت دوازده و یک. زمان پردازش یعنی وقتی پردازنده آن را می‌بیند—مثلاً دوازده و شش، به‌خاطر تأخیر شبکه. ⁨Ingestion time⁩ زمان جداگانه‌ای است: وقتی ⁨broker⁩ رویداد را پذیرفته؛ با دو مفهوم اصلی قاطی‌اش نکنید.

اگر پنجره بر اساس زمان پردازش باشد، این سفارش ممکن است در سطل دوازده‌و‌شش بیفتد؛ اگر بر اساس زمان رویداد باشد، متعلق به دوازده‌و‌یک است. همین اختلاف، دیررس‌ها و ⁨watermark⁩ را ضروری می‌کند.

</div>
-->

---
layout: default
class: sc
section: Time
---

<div class="sc-kicker">Watermarks · Late Events</div>

# Watermarks Estimate Progress — They Do Not Guarantee It

<div class="sc-lead">Aggressive watermarks close sooner · conservative ones wait longer for completeness.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Watermark</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">An estimate of how far event time has progressed — not a hard promise</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Trade-off</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Speed vs completeness: close early or wait for stragglers</div>
  </div>
</div>

<div v-click class="mt-3">
  <div class="sc-kicker" style="margin-bottom:0.4rem">Late-event choices</div>
  <div class="sc-grid-2" style="gap:0.5rem">
    <div class="sc-chip" style="font-size:0.75rem; white-space:normal; height:auto; line-height:1.3; padding:0.45rem 0.8rem">1 · Drop</div>
    <div class="sc-chip gold" style="font-size:0.75rem; white-space:normal; height:auto; line-height:1.3; padding:0.45rem 0.8rem">2 · Update during allowed lateness</div>
    <div class="sc-chip teal" style="font-size:0.75rem; white-space:normal; height:auto; line-height:1.3; padding:0.45rem 0.8rem">3 · Wait longer</div>
    <div class="sc-chip good" style="font-size:0.75rem; white-space:normal; height:auto; line-height:1.3; padding:0.45rem 0.8rem">4 · Route to a correction path</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Watermark⁩ تخمینی است از این‌که زمان رویداد تا کجا پیش رفته—تضمین قطعی نیست. ⁨watermark⁩ تهاجمی زودتر پنجره را می‌بندد و سریع‌تر نتیجه می‌دهد؛ محافظه‌کارانه بیشتر صبر می‌کند تا کامل‌تر شود. این همان مبادله‌ی سرعت و کامل بودن است.

وقتی رویدادی دیر می‌رسد، درس چهار انتخاب می‌دهد: دور انداختن؛ به‌روزرسانی در بازه‌ی ⁨allowed lateness⁩؛ بیشتر صبر کردن؛ یا فرستادن به مسیر جداگانه‌ی اصلاح. انتخاب به تحمل کسب‌وکار بستگی دارد، نه به یک قانون مطلق.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Stateful Processing</div>

# Fraud Needs Memory Across Events

<div class="sc-lead">Same card in <b>three countries</b> within <b>ten minutes</b> — you must remember recent history.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="260" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="170" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Per-card state</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">recent transactions</text>
    <text x="170" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">counters · windows</text>
    <text x="170" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dedup data</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="320" :y1="120" :x2="400" :y2="120" color="#3a4d68" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="420" y="40" width="460" height="160" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="650" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Rule check</text>
    <text x="650" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">3 countries · 10 minutes → flag</text>
    <text x="650" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">State must be partitioned · expired when unused</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تشخیص تقلب به حافظه نیاز دارد: اگر یک کارت در ده دقیقه در سه کشور استفاده شود، باید تاریخچه‌ی اخیر همان کارت را نگه دارید. وضعیت فقط تراکنش‌های اخیر نیست؛ شمارنده‌ها، پنجره‌ها، و داده‌ی حذف تکرار هم وضعیت‌اند.

برای مقیاس، وضعیت باید ⁨partition⁩ شود؛ و وقتی دیگر لازم نیست باید منقضی شود تا حافظه بی‌نهایت رشد نکند. وضعیت بدون بازیابی امن ناقص است—اسلاید بعد ⁨checkpoint⁩ را می‌بیند.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Checkpoints · Recovery</div>

# State and Stream Position Must Travel Together

<div class="sc-lead">Checkpoint state <b>with</b> matching offsets so restart neither skips nor double-counts.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="240" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Processor state</text>
    <text x="160" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">windows · counters</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="340" y="40" width="240" height="100" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="460" y="85" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Kafka offsets</text>
    <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stream position</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="280" :y1="90" :x2="330" :y2="90" color="#3a4d68" :width="2" />
    <ScArrow :x1="590" :y1="90" :x2="640" :y2="90" color="#3a4d68" :width="2" />
    <rect x="650" y="40" width="230" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="765" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Durable store</text>
    <text x="765" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">periodic checkpoint</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="175" width="680" height="60" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="212" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">On failure: restore latest checkpoint · resume from its offsets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌صورت دوره‌ای، وضعیت و موقعیت جریان—مثل ⁨offset⁩های ⁨Kafka⁩—با هم در یک ⁨checkpoint⁩ پایدار ذخیره می‌شوند. بعد از خرابی، آخرین ⁨checkpoint⁩ موفق بازیابی می‌شود و پردازش از همان موقعیت ادامه می‌یابد.

اگر وضعیت را بدون ⁨offset⁩ هم‌خوان ذخیره کنید، یا رویدادها را جا می‌اندازید یا دوباره می‌شمارید. پیوند وضعیت و موقعیت جریان همان چیزی است که بازیابی را درست نگه می‌دارد. حالا به تضمین‌های پردازش می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Guarantees
---

<div class="sc-kicker">Processing Guarantees</div>

# At-Most · At-Least · Exactly-Once — Carefully Scoped

<div class="sc-lead">Exactly-once does not make arbitrary external side effects exactly-once.</div>

<table class="sc-table mt-2" style="font-size:0.82rem">
  <thead>
    <tr>
      <th>Guarantee</th>
      <th>Meaning</th>
      <th>Caveat</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td style="color:#fde68a">At-most-once</td>
      <td>Process ≤ 1 time · may lose events</td>
      <td>No retry after failure</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#99f6e4">At-least-once</td>
      <td>Process ≥ 1 time · duplicates possible</td>
      <td>Retries after failure</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td style="color:#a7f3d0">Exactly-once</td>
      <td>Effectively once within supported boundaries</td>
      <td>Scoped to processing / state / output — not any API</td>
    </tr>
  </tbody>
</table>

<div v-click class="mt-3 sc-chips sc-in" style="--d:.08s; gap:0.45rem">
  <span class="sc-chip" style="font-size:0.72rem">Idempotency keys</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Deduplication</span>
  <span class="sc-chip teal" style="font-size:0.72rem">Transactional writes</span>
  <span class="sc-chip good" style="font-size:0.72rem">Compensation logic</span>
</div>

<!--
<div dir="rtl" lang="fa">

سه تضمین را دقیق نگه دارید. ⁨At-most-once⁩ حداکثر یک‌بار پردازش می‌کند و ممکن است رویداد از دست برود. ⁨At-least-once⁩ حداقل یک‌بار است و تکراری محتمل است. ⁨Exactly-once⁩ فقط در مرزهای پشتیبانی‌شده‌ی پردازش، وضعیت و خروجی معنا دارد—نه برای هر ⁨API⁩ خارجی دلخواه.

برای اثرهای جانبی بیرونی، درس این محافظ‌ها را نام می‌برد: ⁨idempotency key⁩، حذف تکرار، نوشتن تراکنشی، یا منطق ⁨compensation⁩. تضمین موتور به‌تنهایی ایمیل یا شارژ کارت را جادویی دقیقاً یک‌بار نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Micro-batch
---

<div class="sc-kicker">Micro-Batching</div>

# The Middle Ground

<div class="sc-lead">Collect for a short interval — e.g. one second — then process that slice.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="60" x2="880" y2="60" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="100" cy="60" r="7" fill="#5eead4" />
    <circle cx="160" cy="60" r="7" fill="#5eead4" />
    <circle cx="220" cy="60" r="7" fill="#5eead4" />
    <circle cx="340" cy="60" r="7" fill="#f4c14a" />
    <circle cx="400" cy="60" r="7" fill="#f4c14a" />
    <circle cx="520" cy="60" r="7" fill="#a5b4fc" />
    <circle cx="580" cy="60" r="7" fill="#a5b4fc" />
    <circle cx="640" cy="60" r="7" fill="#a5b4fc" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="70" y="100" width="180" height="55" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="160" y="134" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">~1s batch</text>
    <rect x="310" y="100" width="180" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="400" y="134" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">~1s batch</text>
    <rect x="490" y="100" width="200" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="590" y="134" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">~1s batch</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="80" y="185" width="360" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="260" y="216" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Spark SS · micro-batch by default</text>
    <rect x="480" y="185" width="360" height="50" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="660" y="216" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Flink · event-by-event support</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Micro-batching⁩ میانه‌ی راه است: رویدادها را در بازه‌های کوتاه—مثلاً یک ثانیه—جمع می‌کنید و همان برش را پردازش می‌کنید. ⁨Spark Structured Streaming⁩ معمولاً به‌صورت پیش‌فرض ⁨micro-batch⁩ است؛ در مقابل، ⁨Flink⁩ از پردازش رویدادبه‌رویداد پشتیبانی می‌کند.

مبادله روشن است: اجرای شبیه ⁨batch⁩ و بازیابی ساده‌تر، در برابر تأخیر اضافه‌ای که همان فاصله‌ی جمع‌آوری ایجاد می‌کند. حالا دو رویکرد را کنار هم می‌گذاریم.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Batch vs Stream — Side by Side

<div class="sc-lead">Ranges are typical, not guaranteed.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:22%">Dimension</th>
      <th style="width:39%">Batch</th>
      <th style="width:39%">Stream</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Input</td><td style="color:#99f6e4">Bounded</td><td style="color:#fde68a">Unbounded</td></tr>
    <tr><td>Job lifetime</td><td style="color:#99f6e4">Scheduled · finishes</td><td style="color:#fde68a">Continuously running</td></tr>
    <tr><td>Typical latency</td><td style="color:#99f6e4">Minutes to hours</td><td style="color:#fde68a">Milliseconds to seconds</td></tr>
    <tr><td>Optimization</td><td style="color:#99f6e4">Throughput</td><td style="color:#fde68a">Latency</td></tr>
    <tr><td>Resources</td><td style="color:#99f6e4">Start · run · shut down</td><td style="color:#fde68a">Continuously available</td></tr>
    <tr><td>Reprocess / debug</td><td style="color:#99f6e4">Often easier on fixed input</td><td style="color:#fde68a">Harder · windows, late data, state</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول مقایسه را یک‌بار با هم مرور کنیم. ورودی ⁨batch⁩ محدود است؛ ⁨stream⁩ نامحدود. جاب ⁨batch⁩ زمان‌بندی می‌شود و تمام می‌شود؛ جاب ⁨stream⁩ پیوسته می‌ماند. تأخیر معمول ⁨batch⁩ دقیقه تا ساعت است؛ ⁨stream⁩ میلی‌ثانیه تا ثانیه—بازه‌ی رایج، نه تضمین.

⁨Batch⁩ روی ⁨throughput⁩ بهینه است و منابع را موقتی بالا می‌آورد؛ ⁨stream⁩ روی تأخیر و منابع همیشه در دسترس. بازپردازش و اشکال‌زدایی روی ورودی ثابت اغلب ساده‌تر است؛ در جریان، پنجره، داده دیررس و وضعیت کار را سخت‌تر می‌کنند. در عمل بسیاری از سیستم‌ها هر دو را با هم دارند.

</div>
-->

---
layout: default
class: sc
section: Together
---

<div class="sc-kicker">Using Both</div>

# One E-commerce System · Two Processing Paths

<div class="sc-lead">Streaming fraud and live metrics · nightly batch revenue — different requirements.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="340" y="20" width="240" height="55" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="54" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order events</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="400" :y1="85" :x2="200" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="85" :x2="720" :y2="130" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="140" width="320" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="200" y="178" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Streaming path</text>
    <text x="200" y="206" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fraud checks · live order metrics</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="560" y="140" width="320" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="720" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Batch path</text>
    <text x="720" y="206" text-anchor="middle" fill="#93a6bd" style="font-size:12px">nightly revenue report</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برگردیم به فروشگاه آنلاین. همان رویدادهای سفارش می‌توانند هم‌زمان دو مسیر داشته باشند: مسیر جریانی برای بررسی تقلب و متریک زنده‌ی سفارش، و مسیر ⁨batch⁩ شبانه‌ی گزارش درآمد. این رویکردها رقیب اجباری نیستند؛ نیازمندی‌های مختلف را در یک سیستم پوشش می‌دهند.

وقتی هر دو مسیر را نگه می‌دارید، سؤال معماری پیش می‌آید: منطق را چطور سازمان دهید؟ دو الگوی معروف ⁨Lambda⁩ و ⁨Kappa⁩ هستند.

</div>
-->

---
layout: default
class: sc
section: Architectures
---

<div class="sc-kicker">Lambda Architecture</div>

# Batch Layer + Speed Layer + Serving Layer

<div class="sc-lead">Fresh approximate answers from speed · accurate historical views from batch — at the cost of two paths.</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="15" width="240" height="45" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="44" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Incoming events</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="400" :y1="70" :x2="200" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="70" :x2="720" :y2="110" color="#3a4d68" :width="2" />
    <rect x="60" y="120" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="200" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Speed layer</text>
    <text x="200" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">low-latency views</text>
    <rect x="580" y="120" width="280" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="720" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Batch layer</text>
    <text x="720" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">accurate recomputation</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="200" :y1="200" :x2="400" :y2="230" color="#3a4d68" :width="2" />
    <ScArrow :x1="720" :y1="200" :x2="520" :y2="230" color="#3a4d68" :width="2" />
    <rect x="300" y="225" width="320" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="251" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Serving layer</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Lambda Architecture⁩ رویدادهای ورودی هم به لایه‌ی سرعت و هم به لایه‌ی ⁨batch⁩ می‌روند؛ لایه‌ی سروینگ نتایج را برای پرس‌وجو آماده می‌کند. رابطه‌ی درس این است: سرعت تازگی می‌دهد؛ ⁨batch⁩ دقت تاریخی را بازمحاسبه می‌کند.

هزینه روشن است: باید منطق هم‌خوان را در دو مسیر نگه دارید. هر تغییر کسب‌وکار ممکن است دو پیاده‌سازی بخواهد. ⁨Kappa⁩ تلاش می‌کند این دوگانگی را کم کند.

</div>
-->

---
layout: default
class: sc
section: Architectures
---

<div class="sc-kicker">Kappa Architecture</div>

# One Pipeline · Replay the Log When Logic Changes

<div class="sc-lead">Avoid two implementations — retain history · large replays can be expensive.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="80" width="240" height="100" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="180" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Durable event log</text>
    <text x="180" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retained history</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="320" :y1="110" :x2="400" :y2="80" color="#3a4d68" :width="2" />
    <ScArrow :x1="320" :y1="150" :x2="400" :y2="180" color="#3a4d68" :width="2" />
    <rect x="420" y="30" width="220" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="530" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Live stream job</text>
    <text x="530" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current version</text>
    <rect x="420" y="150" width="220" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="530" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replay job</text>
    <text x="530" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new logic version</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="650" :y1="70" :x2="720" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="650" :y1="190" :x2="720" :y2="140" color="#3a4d68" :width="2" />
    <rect x="730" y="90" width="150" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="136" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Views</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Kappa Architecture⁩ روی یک لاگ رویداد پایدار تکیه می‌کند: جاب زنده‌ی فعلی از آن می‌خواند، و وقتی منطق عوض می‌شود، تاریخ ذخیره‌شده را با نسخه‌ی جدید جاب دوباره پخش می‌کنید. دو پیاده‌سازی جدا لازم نیست.

اما باید تاریخ را نگه دارید، و ⁨replay⁩های بزرگ می‌توانند پرهزینه باشند. انتخاب بین ⁨Lambda⁩ و ⁨Kappa⁩ هم مثل ⁨batch⁩ و ⁨stream⁩ به نیاز و هزینه‌ی عملیاتی بستگی دارد. حالا یک راهنمای تصمیم عملی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>

# Choose the Simplest Approach That Meets the Need

<table class="sc-table mt-3" style="font-size:0.8rem">
  <thead>
    <tr>
      <th style="width:48%">If you need…</th>
      <th style="width:52%">Prefer…</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td>Hours or a day is acceptable</td>
      <td style="color:#99f6e4">Batch</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>Results within seconds</td>
      <td style="color:#fde68a">Streaming</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td>A few seconds to a few minutes</td>
      <td style="color:#c7d2fe">Micro-batching or frequent batch jobs</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td>Fast updates and accurate history</td>
      <td style="color:#a7f3d0">Combine paths · or Kappa replay where suitable</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Do not adopt streaming complexity when batch already meets the requirement
</div>

<!--
<div dir="rtl" lang="fa">

راهنمای عملی درس این است: اگر چند ساعت یا یک روز قابل قبول است، ⁨batch⁩. اگر نتیجه باید در چند ثانیه باشد، ⁨streaming⁩. اگر چند ثانیه تا چند دقیقه کافی است، ⁨micro-batching⁩ یا جاب‌های مکرر ⁨batch⁩. اگر هم به‌روزرسانی سریع و هم نتیجه‌ی تاریخی دقیق می‌خواهید، مسیرها را ترکیب کنید یا جایی که مناسب است ⁨Kappa⁩ مبتنی بر ⁨replay⁩ را در نظر بگیرید.

قانون طلایی: ساده‌ترین رویکردی را انتخاب کنید که نیاز را پوشش دهد. پیچیدگی جریان را فقط وقتی بپذیرید که تأخیر واقعاً آن را می‌طلبد.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>
<h1 style="font-size:1.35rem">Summary &amp; Takeaways</h1>
<div class="sc-lead">Bounded vs unbounded · throughput vs latency · correctness costs · use both when needed</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Data shape</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Batch = bounded jobs · Stream = unbounded continuous work</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Optimize for</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Throughput vs latency — typical ranges, not SLAs invented here</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Streaming cost</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Windows · event time · watermarks · state · checkpoints · scoped exactly-once</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Pragmatic mix</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Micro-batch middle ground · Lambda / Kappa when combining paths</div>
  </div>
</div>

<div class="mt-4 flex gap-3 flex-wrap justify-center">
  <span class="sc-chip teal" style="font-size:0.72rem">Simplest that fits</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Fraud ≠ finance latency</span>
  <span class="sc-chip good" style="font-size:0.72rem">Questions welcome</span>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨batch⁩ روی داده‌ی محدود و ⁨throughput⁩ کار می‌کند؛ ⁨stream⁩ روی داده‌ی نامحدود و تأخیر پایین. جریان هزینه‌ی صحت بیشتری دارد—پنجره، زمان رویداد، ⁨watermark⁩، وضعیت، ⁨checkpoint⁩، و ⁨exactly-once⁩ با دامنه‌ی مشخص. ⁨Micro-batching⁩ میانه‌ی راه است، و وقتی نیازها فرق دارند می‌توان هر دو مسیر را با ⁨Lambda⁩ یا ⁨Kappa⁩ سازمان داد.

از همراهی‌تان ممنونم. اگر این جلسه مفید بود، در نظرات سؤال یا سناریوی سیستم خودتان را بنویسید—مثلاً کجا ⁨batch⁩ برایتان کافی است و کجا واقعاً به جریان نیاز دارید. جلسه‌ی بعد را از دست ندهید.

</div>
-->
