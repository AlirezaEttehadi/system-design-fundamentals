---
theme: default
title: Data Warehousing
info: |
  Data Warehousing: Architecture, OLAP, and Dimensional Modeling — System Design
  Fundamentals, Session 133. A Persian-narrated educational video covering OLTP
  vs OLAP, columnar storage, compression and block skipping, MPP, decoupled
  storage and compute, Kimball facts and dimensions, star vs snowflake schemas,
  grain, SCD Type 2, partitioning and clustering, materialized views, ETL vs ELT,
  warehouse layers, data quality, lakehouse comparison, adoption decisions, and
  cost governance. Running example: a food delivery app. All slide text is
  English; speaker notes are Persian.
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
  ogTitle: Data Warehousing — Architecture, OLAP, and Dimensional Modeling
  ogDescription: Purpose-built storage and execution for large-scale business analytics
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 133</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Platforms</div>
<h1 style="font-size: 1.7rem; line-height: 1.12">Data Warehousing<br><span style="color:#f4c14a">Architecture, OLAP &amp; Dimensional Modeling</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Purpose-Built Storage &amp; Execution for Large-Scale Business Analytics
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="130" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="85" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Food Delivery App</text>
    <text x="85" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">place order · status</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="160" :y1="85" :x2="210" :y2="85" color="#3a4d68" :width="2" />
    <ScGlyph kind="db" :x="250" :y="85" :scale="0.42" label="OLTP" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="85" :y1="140" :x2="85" :y2="185" color="#5eead4" :width="2" flow />
    <ScArrow :x1="250" :y1="130" :x2="250" :y2="185" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="40" y="195" width="280" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="180" y="225" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Data Warehouse</text>
    <text x="180" y="248" text-anchor="middle" fill="#93a6bd" style="font-size:11px">analytics · history · SQL</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <ScArrow :x1="330" :y1="230" :x2="370" :y2="200" color="#f4c14a" :width="2" />
    <ScArrow :x1="330" :y1="230" :x2="370" :y2="260" color="#a5b4fc" :width="2" />
    <rect x="375" y="175" width="55" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="402" y="200" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">BI</text>
    <rect x="375" y="240" width="55" height="40" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="402" y="265" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">SQL</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام. امروز می‌خوایم یکی از پایه‌ای‌ترین مفهوم‌های مهندسی داده و سیستم‌های توزیع‌شده رو با هم باز کنیم: انبار داده، یا ⁨Data Warehouse⁩. توی دیتابیس‌های عملیاتی هدف اینه که تراکنش رو سریع ثبت کنید، با تأخیر چند میلی‌ثانیه. مثلاً ثبت سفارش غذا توی اپ. ولی وقتی بیزینس می‌پرسه میانگین زمان تحویل سفارش‌ها توی هر شهر، طی دو سال گذشته، چطور عوض شده، دیتابیس عملیاتی زیر بار اسکن صدها میلیون ردیف فلج می‌شه. توی این ویدیو می‌بینیم دیتابیس‌های تحلیلی چطور با ذخیره‌سازی ستونی، معماری ⁨MPP⁩ و مدل‌سازی ابعادی این چالش رو از ریشه حل می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">OLTP Under Pressure</div>

# The Operational Dilemma

<div class="sc-lead">Transactional work and multi-year analytics collide on one database</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem; align-items:stretch">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.6rem">PostgreSQL · live traffic</div>
    <div class="mt-3 flex flex-col gap-2">
      <div class="sc-chip good" style="font-size:0.62rem; justify-content:flex-start">Place Order · few rows · ms</div>
      <div class="sc-chip good" style="font-size:0.62rem; justify-content:flex-start">Update Status · indexed · ms</div>
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">Designed for concurrent small reads/writes</div>
  </div>
  <div class="sc-card sc-in bad" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.6rem">Heavy analytical hit</div>
    <div class="mt-3" style="color:#fecaca; font-size:0.88rem; font-weight:700; line-height:1.35">
      Avg delivery time per city,<br>month-by-month · 2 years
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">Hundreds of millions of rows · CPU / lock spikes</div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.55rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.82rem">Missing context: marketing spend · driver ratings · payment systems</span>
</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید یه اپ سفارش آنلاین غذا داریم. دیتابیس تراکنشی‌ش، مثلاً ⁨PostgreSQL⁩، باید سفارش لحظه‌ای کاربر رو ثبت کنه یا وضعیت پیک رو عوض کنه. هر کدوم از این کوئری‌ها فقط با چند ردیف مشخص کار دارن و باید توی چند میلی‌ثانیه جواب بدن. حالا تیم بیزینس یه گزارش دو ساله از میانگین زمان تحویل، به تفکیک شهر و ماه، می‌خواد. اجرای این کوئری روی همون دیتابیس عملیاتی یعنی اسکن صدها میلیون ردیف و گروه‌بندی سنگین. پردازنده‌ی دیتابیس اشغال می‌شه و ثبت سفارش مشتری‌های عادی خیلی کند می‌شه. تازه، دیتای کاملی مثل هزینه‌ی تبلیغات یا امتیاز راننده‌ها اصلاً داخل دیتابیس سفارش‌ها نیست.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Definition · Inmon</div>

# What Is a Data Warehouse?

<div class="sc-lead">Central analytical store · Bill Inmon’s four pillars</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="25" width="100" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="60" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Orders DB</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="125" y="25" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="175" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Payments</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="240" y="25" width="100" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="290" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Marketing</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="355" y="25" width="100" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="405" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Ratings</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="465" :y1="50" :x2="520" :y2="50" color="#5eead4" :width="2" flow />
    <text x="492" y="38" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pipelines</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="530" y="15" width="370" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="715" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Unified Data Warehouse</text>
    <text x="715" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Snowflake · BigQuery · Redshift · ClickHouse</text>
  </g>
</svg>

<div class="sc-grid-2 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.36s; padding:0.55rem 0.7rem"><span class="sc-chip gold" style="font-size:0.58rem">1</span> <b style="color:#eaf0f8; font-size:0.88rem">Subject-Oriented</b><div class="muted mt-1" style="font-size:0.75rem">Around business concepts: customer · order · restaurant</div></div>
  <div class="sc-card sc-in" style="--d:.4s; padding:0.55rem 0.7rem"><span class="sc-chip gold" style="font-size:0.58rem">2</span> <b style="color:#eaf0f8; font-size:0.88rem">Integrated</b><div class="muted mt-1" style="font-size:0.75rem">IDs, formats, and naming standardized across sources</div></div>
  <div class="sc-card sc-in" style="--d:.44s; padding:0.55rem 0.7rem"><span class="sc-chip gold" style="font-size:0.58rem">3</span> <b style="color:#eaf0f8; font-size:0.88rem">Time-Variant</b><div class="muted mt-1" style="font-size:0.75rem">History retained and queryable over time</div></div>
  <div class="sc-card sc-in" style="--d:.48s; padding:0.55rem 0.7rem"><span class="sc-chip gold" style="font-size:0.58rem">4</span> <b style="color:#eaf0f8; font-size:0.88rem">Non-Volatile</b><div class="muted mt-1" style="font-size:0.75rem">Loaded for read-optimized analytics, not live OLTP edits</div></div>
</div>

<!--
<div dir="rtl" lang="fa">

برای حل این مشکل از سیستمی به اسم انبار داده، یا ⁨Data Warehouse⁩، استفاده می‌کنیم. انبار داده یه دیتابیس مرکزی و اختصاصی برای تحلیل حجم بالای داده‌های تاریخیه. بیل اینمون، یکی از پایه‌گذارهای این حوزه، چهار تا ویژگی برای انبار داده تعریف می‌کنه. اول ⁨Subject-Oriented⁩، یعنی موضوع‌محور. داده‌ها به‌جای اینکه بر اساس ساختار اپ‌ها مدل بشن، حول مفهوم‌های کسب‌وکار مثل مشتری، سفارش یا رستوران چیده می‌شن. دوم ⁨Integrated⁩، یعنی یکپارچه. فرمت‌ها، شناسه‌ها و اسم‌گذاری‌ها از همه‌ی سورس‌ها استاندارد می‌شن. سوم ⁨Time-Variant⁩. یعنی تاریخچه رو در طول زمان ثبت می‌کنه و نگه می‌داره. چهارم ⁨Non-Volatile⁩. داده بعد از بارگذاری تغییر مداوم تراکنشی نداره و برای خوندن بهینه است. پلتفرم‌هایی مثل ⁨Snowflake⁩، ⁨BigQuery⁩، ⁨Redshift⁩ و ⁨ClickHouse⁩ نمونه‌های معروف این سیستم‌ها هستن.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Workload Contrast</div>

# OLTP vs OLAP

<div class="sc-lead">Same business data · fundamentally different access patterns</div>

<table class="sc-table mt-2" style="font-size:0.74rem">
  <thead>
    <tr>
      <th style="width:22%"></th>
      <th class="up" style="width:39%">OLTP</th>
      <th class="out" style="width:39%">OLAP</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Purpose</td>
      <td>Run the business (orders, status)</td>
      <td>Analyze the business (trends, KPIs)</td>
    </tr>
    <tr>
      <td>Typical query</td>
      <td>Fetch / update one order</td>
      <td>Avg delivery by city × month</td>
    </tr>
    <tr>
      <td>Rows per query</td>
      <td>Few</td>
      <td>Millions → billions</td>
    </tr>
    <tr>
      <td>Columns per query</td>
      <td>Entire row often needed</td>
      <td>Narrow subset (date, city, time)</td>
    </tr>
    <tr>
      <td>Writes</td>
      <td>Frequent small inserts / updates</td>
      <td>Bulk or streaming loads</td>
    </tr>
    <tr>
      <td>Latency goal</td>
      <td>Milliseconds</td>
      <td>Seconds to minutes</td>
    </tr>
    <tr>
      <td>Technologies</td>
      <td>PostgreSQL · MySQL · …</td>
      <td>Snowflake · BigQuery · Redshift · ClickHouse</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

برای اینکه فرق ساختاری رو بفهمیم، باید دو الگوی پردازشی اصلی رو مقایسه کنیم: ⁨OLTP⁩ و ⁨OLAP⁩. سیستم‌های ⁨OLTP⁩، یعنی پردازش تراکنش آنلاین، مال کار روزمره‌ان. تعداد زیادی تراکنش کوچیک، خوندن و نوشتن هم‌زمان، دسترسی به ردیف‌ها از طریق ایندکس، و تأخیر در حد میلی‌ثانیه. اون‌ور، سیستم‌های ⁨OLAP⁩ هستن، پردازش تحلیلی آنلاین. توی ⁨OLAP⁩ کوئری‌ها حجم خیلی بالایی از داده رو اسکن می‌کنن، میلیون‌ها یا میلیاردها ردیف، تا آمار تجمعی یا گزارش دربیارن. نکته‌ی کلیدی اینه: کوئری تحلیلی ما فقط به چند ستون مشخص مثل تاریخ، شهر و زمان تحویل نیاز داره. به آدرس دقیق یا روش پرداخت کاری نداره. برای همین معماری ذخیره‌سازی این دو سیستم با هم فرق داره.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Physical Layout</div>

# Row-Oriented vs Column-Oriented

<div class="sc-lead">Order fields packed by row · or packed by column</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.58rem">Row storage</div>
    <div class="sc-mono mt-3" style="font-size:0.68rem; line-height:1.55; color:#93a6bd">
      [Order1: cust, city, date, amt, time]<br>
      [Order2: cust, city, date, amt, time]<br>
      [Order3: …]
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">Great for full-row OLTP · wastes I/O when only 3 of 30 columns are needed</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.58rem">Column storage</div>
    <div class="mt-3 flex flex-col gap-2">
      <div class="sc-chip" style="font-size:0.58rem; border-color:#7dd3fc; color:#bae6fd; justify-content:flex-start">city: [Bangalore, Delhi, …]</div>
      <div class="sc-chip gold" style="font-size:0.58rem; justify-content:flex-start">delivery_time: [32, 41, …]</div>
      <div class="sc-chip" style="font-size:0.58rem; justify-content:flex-start; opacity:0.55">amount · payment · … unread</div>
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">Read only the highlighted columns → far less disk I/O</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

فرق توی نحوه‌ی ذخیره‌سازی داده روی دیسک، هسته‌ی فرق دیتابیس‌های تحلیلیه. دیتابیس‌های سنتی رابطه‌ای از ⁨Row-oriented Storage⁩ استفاده می‌کنن. یعنی همه‌ی فیلدهای یه رکورد کنار هم ذخیره می‌شن. این مدل برای کوئری تراکنشی که کل یه سفارش رو می‌خواد عالیه. ولی وقتی کوئری تحلیلی فقط ۳ ستون از ۳۰ ستون جدول رو لازم داره، دیتابیس ردیفی مجبوره کل صفحه‌های دیسک رو بخونه، حتی اون ۲۷ ستون بی‌استفاده رو. انبارهای داده از ⁨Column-oriented Storage⁩ استفاده می‌کنن. مقدارهای یه ستون کنار هم می‌شینن. پس دیتابیس فقط بلاک‌های ستون شهر و زمان تحویل رو می‌خونه و حجم ⁨I/O⁩ دیسک خیلی کم می‌شه.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Compression · Pruning</div>

# Compression &amp; Block Skipping

<div class="sc-lead">Same-type columns compress well · min/max stats skip whole blocks</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">Dictionary encoding</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; line-height:1.5; color:#fde68a">
      Bangalore → 1<br>
      Delhi → 2<br>
      Mumbai → 3
    </div>
    <div class="mt-2 muted" style="font-size:0.76rem">Strings → small integer IDs</div>
    <div class="sc-chip teal mt-3" style="font-size:0.58rem">Run-length encoding</div>
    <div class="sc-mono mt-2" style="font-size:0.72rem; color:#99f6e4">Delhi × 4 · Mumbai × 2</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.58rem">Block skipping</div>
    <svg viewBox="0 0 360 150" class="sc-svg mt-2">
      <rect x="20" y="20" width="140" height="70" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="5 4" />
      <text x="90" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Block 2023</text>
      <text x="90" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Min: 2023-01</text>
      <text x="90" y="88" text-anchor="middle" fill="#fb7185" style="font-size:12px" font-weight="800">SKIP</text>
      <rect x="200" y="20" width="140" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="270" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Block 2025</text>
      <text x="270" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Max: 2025-12</text>
      <text x="270" y="88" text-anchor="middle" fill="#5eead4" style="font-size:12px" font-weight="800">READ</text>
      <text x="180" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Query: March 2025 → skip 2023 blocks</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

علاوه بر خوندن ستون‌های منتخب، ذخیره‌ی ستونی یه مزیت گنده دیگه هم داره: فشرده‌سازی خیلی بالا. چون داده‌های یه ستون از یه جنس‌ان و معمولاً مقدار تکراری زیاد دارن، تکنیک‌هایی مثل ⁨Dictionary Encoding⁩ خیلی خوب کار می‌کنن. به‌جای تکرار متن شهرها، یه لغت‌نامه ساخته می‌شه و مقدارها با شناسه‌های عددی کوچیک ذخیره می‌شن. یا با ⁨Run-Length Encoding⁩ مقدارهای متوالی تکراری فشرده می‌شن. علاوه بر این، انبار داده متادیتا نگه می‌داره: حداقل و حداکثر هر بلاک، همون ⁨Min/Max Stats⁩. اگه کوئری سفارش‌های سال ۲۰۲۵ رو بخواد، همه‌ی بلاک‌هایی که بازه‌شون مال سال ۲۰۲۳ـه کنار گذاشته می‌شن. بهش می‌گیم ⁨Block Skipping⁩. اسکن داده این‌جوری خیلی سریع‌تر می‌شه.

</div>
-->

---
layout: default
class: sc
section: MPP
---

<div class="sc-kicker">Distributed Execution</div>

# Massively Parallel Processing (MPP)

<div class="sc-lead">Query: avg delivery time by city and month</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="320" y="10" width="280" height="55" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="32" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="460" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:11px">compile plan · merge partials</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="380" :y1="70" :x2="140" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="460" :y1="70" :x2="460" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="540" :y1="70" :x2="780" :y2="110" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="115" width="200" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="140" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Node 1</text>
    <text x="140" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">SUM · COUNT</text>
    <text x="140" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local partition</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="360" y="115" width="200" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Node 2</text>
    <text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">SUM · COUNT</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local partition</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="680" y="115" width="200" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="780" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Node 3</text>
    <text x="780" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">SUM · COUNT</text>
    <text x="780" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local partition</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="220" y="220" width="480" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="239" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Final Avg = total_sum / total_count · not avg of avgs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حتی با ذخیره‌ی ستونی و فشرده‌سازی، پردازش میلیاردها ردیف روی یه ماشین سقف فیزیکی داره. برای همین انبار داده‌ها از معماری ⁨MPP⁩ استفاده می‌کنن، یعنی پردازش به‌شدت موازی. توی این ساختار داده‌ها بین گره‌های مختلف، یا همون ⁨Worker⁩ها، تقسیم می‌شن. وقتی کوئری می‌فرستید، ⁨Coordinator⁩ نقشه‌ی اجرای کوئری رو می‌سازه و کار رو بین گره‌ها تقسیم می‌کنه. هر نود بخش خودش از داده رو پردازش می‌کنه و نتیجه‌ی میانی رو برمی‌گردونه. دقت کنید: برای محاسبه‌ی میانگین، نودها نباید میانگین خودشون رو جدا بفرستن. میانگینِ میانگین‌ها از نظر ریاضی غلطه. باید ⁨Sum⁩ و ⁨Count⁩ رو جدا بفرستن تا ⁨Coordinator⁩ مجموع کل رو بر تعداد کل تقسیم کنه و میانگین واقعی دربیاد.

</div>
-->

---
layout: default
class: sc
section: MPP
---

<div class="sc-kicker">Performance Pitfalls</div>

# Data Skew &amp; Network Shuffling

<div class="sc-lead">Parallelism helps — until partitions or joins fight the network</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.58rem">1 · Data skew</div>
    <svg viewBox="0 0 360 130" class="sc-svg mt-2">
      <rect x="30" y="70" width="70" height="40" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="65" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px">N1 · 10%</text>
      <rect x="140" y="20" width="70" height="90" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
      <text x="175" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">N2</text>
      <text x="175" y="90" text-anchor="middle" fill="#fecaca" style="font-size:11px">80%</text>
      <rect x="250" y="70" width="70" height="40" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="285" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px">N3 · 10%</text>
    </svg>
    <div class="muted" style="font-size:0.76rem">Idle nodes wait on the slowest partition</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">2 · Network shuffle</div>
    <svg viewBox="0 0 360 130" class="sc-svg mt-2">
      <rect x="20" y="35" width="90" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="65" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:12px">Table A</text>
      <rect x="250" y="35" width="90" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="295" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:12px">Table B</text>
      <path d="M120 50 C170 20, 190 20, 240 50" fill="none" stroke="#f4c14a" stroke-width="2" />
      <path d="M120 70 C170 100, 190 100, 240 70" fill="none" stroke="#f4c14a" stroke-width="2" />
      <text x="180" y="120" text-anchor="middle" fill="#fde68a" style="font-size:12px">hash-partition · wide JOIN</text>
    </svg>
    <div class="muted" style="font-size:0.76rem">Matching keys must land on the same node</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سیستم‌های ⁨MPP⁩ سرعت کوئری رو چشمگیر بالا می‌برن، ولی دو تا چالش عملیاتی گنده دارن که به‌عنوان مهندس سیستم باید بشناسید. اولی ⁨Data Skew⁩ه، یعنی توزیع نامتقارن داده. اگه داده‌ها نامتعادل پخش بشن، مثلاً ۸۰ درصد سفارش‌ها روی یه نود باشه، بقیه نودها زود تموم می‌کنن و منتظر اون یه نود کند می‌مونن. کل کوئری به اندازه‌ی کندترین نود معطل می‌شه. چالش دوم ⁨Shuffling⁩ توی شبکه‌ست. وقتی دو جدول حجیم رو ⁨Join⁩ می‌زنید، سیستم مجبوره رکوردها رو بر اساس کلید ⁨Join⁩ بین نودها جابه‌جا کنه تا رکوردهای منطبق روی یه ماشین باشن. این جابه‌جایی روی شبکه، گلوگاه اصلی زمان اجرای کوئری‌های پیچیده‌ست.

</div>
-->

---
layout: default
class: sc
section: Cloud
---

<div class="sc-kicker">Modern Cloud Warehouses</div>

# Decoupled Storage &amp; Compute

<div class="sc-lead">One durable data copy · independently sized compute clusters</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="250" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="165" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Finance Cluster</text>
    <text x="165" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Month-End</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="335" y="20" width="250" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Data Science Cluster</text>
    <text x="460" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Experiments</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="630" y="20" width="250" height="80" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="755" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">BI Cluster</text>
    <text x="755" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Live Dashboards</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="165" :y1="105" :x2="165" :y2="145" color="#3a4d68" :width="2" />
    <ScArrow :x1="460" :y1="105" :x2="460" :y2="145" color="#3a4d68" :width="2" />
    <ScArrow :x1="755" :y1="105" :x2="755" :y2="145" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="155" width="760" height="70" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Shared durable cloud storage</text>
    <text x="460" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">single copy · elastic · resilient</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="340" y="115" width="240" height="28" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="134" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Auto-suspend / Idle</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی نسل‌های قدیمی انبار داده، دیسک و پردازنده روی همون سرورهای اختصاصی به هم وصل بودن. اگه دیسک بیشتری می‌خواستید، مجبور بودید کل سرور و پردازنده رو هم بخرید، حتی اگه به پردازنده نیاز نداشتید. توی انبارهای داده‌ی ابری مدرن مثل ⁨Snowflake⁩، ⁨BigQuery⁩ و معماری جدید ⁨Redshift⁩، لایه‌ی ذخیره از لایه‌ی ⁨Compute⁩ جدا شده. داده‌ها روی یه فضای ابری پایدار و مقیاس‌پذیر می‌مونن و کلاسترهای محاسباتی مستقل به این داده‌ها وصل می‌شن. یعنی پردازش گزارش ماهانه‌ی تیم مالی، سرعت کوئری تیم دیتا ساینس یا داشبوردهای مدیریتی رو کم نمی‌کنه. و توی ساعت‌های خلوت می‌تونید کلاسترهای پردازشی رو متوقف کنید تا هزینه به حداقل برسه.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">Kimball Basics</div>

# Facts &amp; Dimensions

<div class="sc-lead">Numeric measures at the center · descriptive context around them</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.6rem">Fact · fact_orders</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      Narrow · numeric measures<br>
      <code>amount</code> · <code>delivery_fee</code> · <code>delivery_minutes</code>
    </div>
    <div class="mt-3 sc-chip" style="font-size:0.58rem">Foreign keys · rapidly appending · billions of rows</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.6rem">Dimensions</div>
    <div class="mt-3 flex flex-col gap-2">
      <div class="sc-chip" style="font-size:0.58rem; justify-content:flex-start">dim_customer · name · city</div>
      <div class="sc-chip" style="font-size:0.58rem; justify-content:flex-start">dim_restaurant · cuisine · rating</div>
      <div class="sc-chip" style="font-size:0.58rem; justify-content:flex-start">dim_date · calendar attributes</div>
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem">Wide · descriptive · slower changing · smaller</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

حالا برسیم به اینکه داده توی انبار چطور چیده می‌شه. یکی از رایج‌ترین و پایدارترین روش‌ها مدل‌سازی ابعادی، ⁨Dimensional Modeling⁩، به سبک رالف کیمباله. توی این مدل داده‌ها به دو دسته جدول تقسیم می‌شن: جدول واقعیت یا ⁨Fact Table⁩، و جدول‌های بُعد یا ⁨Dimension Tables⁩. جدول واقعیت رویدادهای عددی و قابل‌اندازه‌گیری کسب‌وکار رو ذخیره می‌کنه. مثل جدول سفارش‌ها که مبلغ، هزینه‌ی ارسال و مدت تحویل داره. این جدول باریکه ولی خیلی بلنده، و ردیف جدید مدام بهش اضافه می‌شه. جدول‌های بُعد اطلاعات توصیفی زمینه رو می‌دن. مثل جدول مشتری با اسم و شهر، یا جدول رستوران با نوع غذا و امتیاز. این جداسازی به تحلیل‌گر اجازه می‌ده یه متریک یکسان رو از زاویه‌های مختلف راحت بررسی کنه.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">Schema Topologies</div>

# Star Schema vs Snowflake Schema

<div class="sc-lead">Denormalized dimensions vs normalized lookup chains</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.58rem">Star Schema</div>
    <svg viewBox="0 0 340 160" class="sc-svg mt-2">
      <rect x="110" y="55" width="120" height="50" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="170" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">fact_orders</text>
      <rect x="10" y="10" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="60" y="33" text-anchor="middle" fill="#99f6e4" style="font-size:11px">dim_customer</text>
      <rect x="230" y="10" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="280" y="33" text-anchor="middle" fill="#99f6e4" style="font-size:11px">dim_restaurant</text>
      <rect x="120" y="120" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="170" y="143" text-anchor="middle" fill="#99f6e4" style="font-size:11px">dim_date</text>
      <line x1="110" y1="70" x2="70" y2="46" stroke="#3a4d68" stroke-width="1.5" />
      <line x1="230" y1="70" x2="270" y2="46" stroke="#3a4d68" stroke-width="1.5" />
      <line x1="170" y1="105" x2="170" y2="120" stroke="#3a4d68" stroke-width="1.5" />
    </svg>
    <div class="muted" style="font-size:0.74rem">Fewer joins · simpler analyst SQL</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem">
    <div class="sc-chip" style="font-size:0.58rem">Snowflake Schema</div>
    <svg viewBox="0 0 340 160" class="sc-svg mt-2">
      <rect x="110" y="55" width="120" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="170" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">fact_orders</text>
      <rect x="210" y="10" width="110" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="265" y="33" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">dim_restaurant</text>
      <rect x="230" y="110" width="95" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="277" y="133" text-anchor="middle" fill="#bae6fd" style="font-size:11px">dim_cuisine</text>
      <line x1="220" y1="70" x2="250" y2="46" stroke="#3a4d68" stroke-width="1.5" />
      <line x1="265" y1="46" x2="277" y2="110" stroke="#3a4d68" stroke-width="1.5" />
    </svg>
    <div class="muted" style="font-size:0.74rem">Less redundancy · more join hops</div>
  </div>
</div>

<div v-click class="mt-2 sc-card" style="padding:0.5rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.8rem">Modern warehouses usually prefer <b style="color:#99f6e4">Star</b> for readability and join cost</span>
</div>

<!--
<div dir="rtl" lang="fa">

وقتی جدول واقعیت مستقیم به جدول‌های بُعد وصل می‌شه، یه شکل ستاره‌مانند درمیاد. بهش ⁨Star Schema⁩ می‌گیم. این الگو به‌خاطر ساختار دنورمالایز، کمترین تعداد ⁨Join⁩ رو داره و نوشتن کوئری تحلیلی براش برای تحلیل‌گر ساده و سریعه. اون‌ور ⁨Snowflake Schema⁩ رو داریم که توش بُعدها نرمال می‌شن. مثلاً نوع غذای رستوران به یه جدول جدا ارجاع می‌ده. این کار تکرار متن رو کم می‌کنه، ولی ⁨Join⁩ چندمرحله‌ای اضافه می‌کنه. برای همین توی انبارهای داده‌ی مدرن، ⁨Star Schema⁩ به‌خاطر سادگی، خوانایی و سرعت معمولاً انتخاب اول مهندس‌های داده‌ست.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">Critical Design Choice</div>

# Defining the Grain

<div class="sc-lead">What does one fact row represent — exactly?</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.6rem">Option A</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">One row per order</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.45">Efficient high-level totals · cannot isolate item categories</div>
    <div class="mt-3 sc-chip good" style="font-size:0.58rem">Simple revenue sums</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.6rem">Option B</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">One row per item in an order</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.45">Fine detail · risk of multiplying order-level fees across items</div>
    <div class="mt-3 sc-chip bad" style="font-size:0.58rem">Watch delivery_fee aggregation</div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.55rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.82rem">Lock the <b style="color:#fde68a">Grain</b> before building any dashboard</span>
</div>

<!--
<div dir="rtl" lang="fa">

یکی از سرنوشت‌سازترین تصمیم‌ها توی طراحی جدول واقعیت، تعیین سطح دانه‌بندی یا ⁨Grain⁩ جدوله. یعنی هر ردیف دقیقاً مال کدوم موجودیته؟ فرض کنید دو تا انتخاب داریم: «هر سفارش یک ردیف»، یا «هر آیتم داخل سفارش یک ردیف». اگه سطح سفارش رو انتخاب کنید، ردیف کمتر دارید و جمع درآمد کلی راحت حساب می‌شه، ولی نمی‌فهمید کدوم غذاها بیشتر سفارش داده شدن. اگه سطح آیتم رو انتخاب کنید، جزئیات خوبی دارید، ولی باید خیلی حواستون به معیارهایی مثل هزینه‌ی ارسال باشه. اگه هزینه‌ی پیک مال سطح سفارشه، نباید روی تک‌تک آیتم‌ها جمع بشه، وگرنه عدد نهایی غلط درمیاد. ⁨Grain⁩ باید قبل از ساخت هر داشبوردی روشن و دقیق باشه.

</div>
-->

---
layout: default
class: sc
section: SCD
---

<div class="sc-kicker">Historical Truth</div>

# Slowly Changing Dimensions

<div class="sc-lead">Customer moves Delhi (2024) → Mumbai (2025)</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div class="sc-card sc-in bad" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.58rem">SCD Type 1 · overwrite</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; line-height:1.5; color:#fecaca">
      city = 'Mumbai'
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">2024 orders now look like Mumbai history is rewritten</div>
  </div>
  <div class="sc-card sc-in good" style="--d:.16s; padding:0.7rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip good" style="font-size:0.58rem">SCD Type 2 · new row</div>
    <div class="sc-mono mt-3" style="font-size:0.68rem; line-height:1.55; color:#99f6e4">
      key 501 · Delhi · valid 2024<br>
      key 502 · Mumbai · valid 2025
    </div>
    <div class="mt-3 muted" style="font-size:0.78rem; line-height:1.4">Facts point to the historical surrogate key</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یکی از چالش‌های جالب بُعدها، تغییر مشخصات‌شون در طول زمانه. بهش ⁨Slowly Changing Dimensions⁩ یا ⁨SCD⁩ می‌گیم. فرض کنید یه کاربر سال ۲۰۲۴ توی دهلی زندگی می‌کرده و سال ۲۰۲۵ رفته بمبئی. اگه فقط آدرس رو توی جدول آپدیت کنید، روش ⁨SCD Type 1⁩، همه‌ی سفارش‌های سال گذشته‌ی کاربر هم انگار از بمبئی ثبت شدن و گزارش تاریخی سال قبل خراب می‌شه. برای حلش از ⁨SCD Type 2⁩ استفاده می‌کنیم. ردیف قبلی می‌مونه و یه ردیف جدید با شناسه‌ی جدید برای بمبئی اضافه می‌شه، با ستون‌های تاریخ شروع و پایان اعتبار. حالا سفارش ۲۰۲۴ به شناسه‌ی دهلی وصله و سفارش ۲۰۲۵ به شناسه‌ی بمبئی. تاریخچه دست‌نخورده می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Optimization
---

<div class="sc-kicker">Query Optimization</div>

# Partitioning &amp; Sort Keys

<div class="sc-lead">Prune directories first · then tighten min/max blocks inside partitions</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="30" fill="#fde68a" style="font-size:14px" font-weight="800">Level 1 · Partitioning by date</text>
    <rect x="40" y="50" width="160" height="55" rx="10" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-dasharray="5 4" />
    <text x="120" y="82" text-anchor="middle" fill="#fecaca" style="font-size:12px">2025-01 · skip</text>
    <rect x="220" y="50" width="160" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="300" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">2025-03-01</text>
    <rect x="400" y="50" width="160" height="55" rx="10" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-dasharray="5 4" />
    <text x="480" y="82" text-anchor="middle" fill="#fecaca" style="font-size:12px">2025-04 · skip</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="40" y="145" fill="#99f6e4" style="font-size:14px" font-weight="800">Level 2 · Clustering / sort by city</text>
    <rect x="40" y="165" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="160" y="198" text-anchor="middle" fill="#bae6fd" style="font-size:12px">Bangalore blocks</text>
    <text x="400" y="198" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Delhi blocks</text>
    <text x="680" y="198" text-anchor="middle" fill="#c7d2fe" style="font-size:12px">Mumbai blocks</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حتی توی دیتابیس ستونی، اگه حجم سفارش‌ها به میلیاردها ردیف برسه، اسکن کامل همه‌ی فایل‌ها گرون و کنده. دو تا مکانیزم کلیدی داریم. اول ⁨Partitioning⁩، که معمولاً بر اساس زمانه. مثلاً پارتیشن روزانه یا ماهانه. وقتی کوئری می‌زنید، انبار داده سریع همه‌ی پارتیشن‌های بیرون از بازه‌ی تاریخی رو کنار می‌ذاره. دوم ⁨Clustering⁩ یا ⁨Sort Key⁩. داده‌های داخل هر پارتیشن رو بر اساس ستون‌های پرکاربرد مثل شهر مرتب می‌کنه. وقتی داده‌ها بر اساس شهر مرتب باشن، مقدارهای یه شهر خاص توی تعداد محدودی بلاک پشت سر هم می‌شینن و بقیه‌ی بلاک‌ها با ⁨Min/Max Stats⁩ رد می‌شن.

</div>
-->

---
layout: default
class: sc
section: Optimization
---

<div class="sc-kicker">Precomputation</div>

# Materialized Views &amp; Summaries

<div class="sc-lead">Don’t rescan billions of rows every five minutes for the same KPI</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="220" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="140" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">fact_orders</text>
    <text x="140" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">billions of rows</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="265" :y1="90" :x2="330" :y2="90" color="#5eead4" :width="2" flow />
    <text x="297" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">aggregate</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="340" y="40" width="260" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="470" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">daily_revenue_by_city</text>
    <text x="470" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">thousands of rows</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="615" :y1="90" :x2="680" :y2="90" color="#f4c14a" :width="2" />
    <rect x="690" y="50" width="200" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Dashboards</text>
    <text x="790" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sub-second</text>
  </g>
</svg>

<div v-click class="mt-2 sc-card" style="padding:0.5rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.8rem">Trade-off: faster queries vs refresh maintenance and storage</span>
</div>

<!--
<div dir="rtl" lang="fa">

اگه مدیرهای ارشد هر پنج دقیقه داشبورد درآمد روزانه به تفکیک شهر رو باز کنن، عاقلانه نیست دیتابیس هر بار از اول میلیاردها ردیف خام رو اسکن و تجمیع کنه. راهکار استاندارد، جدول خلاصه یا ⁨Materialized View⁩ه. این محاسبه‌ها رو از قبل انجام می‌دیم و نتیجه‌ی تجمیع‌شده رو توی یه جدول خیلی کوچیک با چند هزار ردیف ذخیره می‌کنیم. داشبورد به‌جای جدول چند میلیاردی، این جدول خلاصه رو توی کسری از ثانیه می‌خونه. البته ⁨trade-off⁩ داره. این نتیجه‌های از پیش‌محاسبه‌شده باید با رسیدن داده‌ی جدید به‌روز بشن. پس فقط برای کوئری‌های خیلی پرتکرار و سنگین می‌ارزه.

</div>
-->

---
layout: default
class: sc
section: Ingestion
---

<div class="sc-kicker">Pipeline Patterns</div>

# ETL vs ELT in Cloud Warehouses

<div class="sc-lead">Where transforms run changed with cheap, elastic warehouse compute</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.58rem">Traditional ETL</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.55">
      Source → Extract → <b style="color:#fde68a">Transform</b> (external) → Load → Warehouse
    </div>
    <div class="mt-3 sc-chip" style="font-size:0.58rem">Clean / mask before load</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.58rem">Modern ELT</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.55">
      Source → Extract → Load raw → <b style="color:#99f6e4">Transform</b> in-warehouse (SQL / dbt)
    </div>
    <div class="mt-3 sc-chip good" style="font-size:0.58rem">Replay transforms without re-extract</div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.5rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.8rem">Cloud warehouses favor <b style="color:#99f6e4">ELT</b> when compute is elastic and raw retention is affordable</span>
</div>

<!--
<div dir="rtl" lang="fa">

برای وارد کردن داده به انبار دو الگوی کلی داریم: ⁨ETL⁩ و ⁨ELT⁩. توی مدل سنتی ⁨ETL⁩، داده از سورس استخراج می‌شد، بیرون از انبار پردازش و پاکسازی و شکل‌دهی می‌شد، بعد توی انبار بارگذاری می‌شد. توی انبارهای ابری مدرن، رویکرد غالب ⁨ELT⁩ه. داده‌ی خام مستقیم و سریع وارد انبار می‌شه، بعد با قدرت محاسباتی مقیاس‌پذیر خود انبار و با ⁨SQL⁩، با ابزارهایی مثل ⁨dbt⁩، تبدیل می‌شه. مزیت بزرگ ⁨ELT⁩ اینه که اگه منطق بیزینس یا تعریف مالیاتی عوض بشه، لازم نیست دوباره از سیستم مبدأ استخراج کنید. اسکریپت تبدیل رو روی داده‌ی خام دوباره اجرا می‌کنید و جدول‌های جدید از نو ساخته می‌شن.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Internal Organization</div>

# Staging → Cleaned → Analytics

<div class="sc-lead">Three progressive layers inside the warehouse</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.58rem">1 · Raw / Staging</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Source data as-is · source IDs · load timestamps</div>
    <div class="mt-3 sc-chip" style="font-size:0.58rem">Debugging · parity</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.58rem">2 · Cleaned</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Standard schemas · deduplicated · validated IDs</div>
    <div class="mt-3 sc-chip teal" style="font-size:0.58rem">Trusted intermediate</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.58rem">3 · Analytics</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Business-ready facts &amp; dimensions</div>
    <div class="mt-3 sc-chip gold" style="font-size:0.58rem">Dashboards · SQL consumers</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

برای اینکه انبار داده قابل نگهداری و منظم باشه، ⁨pipeline⁩ها داده رو توی لایه‌های مختلف می‌چینن. لایه‌ی اول ⁨Raw⁩ یا ⁨Staging⁩ه. داده‌ی سورس دقیقاً به همون شکل خام، با تایم‌استمپ بارگذاری، ذخیره می‌شه. این لایه مال مهندس‌های داده‌ست تا اگه خطا پیش اومد بتونن ریشه‌یابی کنن. لایه‌ی دوم ⁨Cleaned⁩ه. فرمت‌ها استاندارد می‌شن، شناسه‌ها تطبیق داده می‌شن، و داده‌ی تکراری حذف می‌شه. لایه‌ی سوم ⁨Analytics⁩ه. جدول‌های واقعیت و بُعد نهایی این‌جا آماده‌ی مصرف تحلیل‌گر و داشبوردن. نگه داشتن داده توی ⁨Staging⁩ تضمین می‌کنه اگه منطق تمیزکاری اشتباه باشه، کل انبار از نو قابل بازسازیه.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Trustworthy Data</div>

# Quality Checks &amp; Safe Retries

<div class="sc-lead">Pipelines fail quietly — guardrails keep dashboards honest</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">1 · Contracts</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Owners · schemas · expected volume documented upstream</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.58rem">2 · Idempotent load</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Retry replaces a partition — no duplicate day of orders</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.58rem">3 · Pre-publish checks</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.45">Freshness · row counts · uniqueness · block if city rows drop to zero</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨pipeline⁩ها معمولاً آروم و بی‌سر و صدا خراب می‌شن. مثلاً فرمت یکی از ستون‌های دیتابیس عوض می‌شه، یا یه ⁨Batch⁩ نصفه قطع می‌شه و توی تلاش مجدد، داده‌ی یه روز دو بار ثبت می‌شه. برای اینکه این اتفاق نیفته سه تا اصل داریم. اول، تعهد سورس‌ها یا ⁨Data Contracts⁩. مالکیت، اسکیما و حجم مورد انتظار داده رو روشن می‌کنه. دوم، بارگذاری قابل تکرار امن، ⁨Idempotent Loads⁩. اجرای مجدد یه روز باید داده‌ی قبلی همون روز رو جایگزین کنه، نه اینکه ردیف تکراری اضافه کنه. سوم، تست خودکار کیفیت داده. مثل چک تعداد ردیف‌ها و یکتایی کلیدها قبل از آپدیت جدول‌های تحلیلی، تا داده‌ی اشتباه جلوی مدیر نره.

</div>
-->

---
layout: default
class: sc
section: Spectrum
---

<div class="sc-kicker">Architectural Spectrum</div>

# Warehouse vs Lake vs Lakehouse

<div class="sc-lead">Different storage contracts for different jobs</div>

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th style="width:18%"></th>
      <th class="out" style="width:27%">Data Warehouse</th>
      <th style="width:27%">Data Lake</th>
      <th class="up" style="width:28%">Lakehouse</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Data format</td>
      <td>Modeled · structured</td>
      <td>Any files (JSON, media…)</td>
      <td>Table formats on files</td>
    </tr>
    <tr>
      <td>Storage</td>
      <td>Warehouse-managed / cloud</td>
      <td>Object storage</td>
      <td>Object storage + table layer</td>
    </tr>
    <tr>
      <td>Sweet spot</td>
      <td>Fast SQL · BI dashboards</td>
      <td>ML · exploration · cheap raw</td>
      <td>SQL + flexibility together</td>
    </tr>
    <tr>
      <td>Trade-offs</td>
      <td>Less flexible · raw costly</td>
      <td>Harder governance / SQL</td>
      <td>Ops of formats + engines</td>
    </tr>
  </tbody>
</table>

<div v-click class="mt-2 sc-card" style="padding:0.5rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.78rem">Lakehouse: object-storage flexibility + transactional table formats (Delta / Iceberg)</span>
</div>

<!--
<div dir="rtl" lang="fa">

حالا انبار داده رو کنار دو مفهوم معروف دیگه بذاریم: ⁨Data Lake⁩ و ⁨Lakehouse⁩. انبار داده برای داده‌ی ساخت‌یافته، پاکسازی‌شده و بهینه‌شده برای کوئری سریع ⁨SQL⁩ و داشبورد ساخته شده. ولی برای داده‌ی بدون ساختار انعطاف کمی داره و نگه داشتن داده‌ی خام توش گرونه. ⁨Data Lake⁩ فایل با هر فرمتی، لاگ ⁨JSON⁩، صوت، تصویر، رو با هزینه‌ی پایین روی ⁨Object Storage⁩ نگه می‌داره و برای ماشین لرنینگ عالیه. ولی نگهداری و کوئری دقیق ازش سخته. ⁨Lakehouse⁩ اومده این دو دنیا رو با هم جمع کنه. داده روی همون ⁨Object Storage⁩ ارزون می‌مونه، ولی یه لایه‌ی فرمت جدولی مثل ⁨Delta Lake⁩ یا ⁨Iceberg⁩ اضافه می‌شه تا اسکیما، تراکنش ⁨ACID⁩ و کوئری سریع انبار داده رو پشتیبانی کنه.

</div>
-->

---
layout: default
class: sc
section: Decisions
---

<div class="sc-kicker">When to Adopt</div>

# Decision Matrix

<div class="sc-lead">Start simple — graduate when analytics outgrows the OLTP box</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="260" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Simple reporting</text>
    <text x="170" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">small transactional DB?</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="310" :y1="70" :x2="370" :y2="70" color="#3a4d68" :width="2" />
    <rect x="380" y="30" width="220" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="490" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Read Replica</text>
    <text x="490" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">often enough</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="140" width="400" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="240" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Multi-source · heavy aggregations</text>
    <text x="240" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">history · lock risk on production?</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="450" :y1="180" :x2="520" :y2="180" color="#5eead4" :width="2" />
    <rect x="530" y="140" width="350" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="705" y="170" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Dedicated Warehouse</text>
    <text x="705" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">justified</text>
  </g>
</svg>

<div v-click class="mt-1 flex items-center justify-center gap-3">
  <span class="sc-chip bad" style="font-size:0.62rem">Not an OLTP drop-in</span>
  <span class="sc-chip bad" style="font-size:0.62rem">Not for sub-ms writes</span>
</div>

<!--
<div dir="rtl" lang="fa">

یه سؤال مهندسی رایج اینه: کی دقیقاً باید بریم سراغ پیاده‌سازی انبار داده؟ اگه سیستمتون کوچیکه و گزارش ساده می‌خواید، یه ⁨Read Replica⁩ از دیتابیس فعلی کافیه و هزینه‌ی اضافه نداره. انبار داده وقتی ضروری می‌شه که سه تا شرط بیاد. اول، حجم داده‌ی تاریخی اون‌قدر زیاد بشه که کوئری تحلیلی، دیتابیس اصلی رو کند کنه. دوم، لازم باشه داده‌ی چند سیستم مستقل رو ترکیب کنید، مثل پرداخت، تبلیغات و سفارش. سوم، گزارش پیچیده در طول زمان لازم داشته باشید. یه چیزی رو یادتون باشه: انبار داده قرار نیست جای دیتابیس عملیاتی رو بگیره و برای ثبت تراکنش میلی‌ثانیه‌ای مناسب نیست.

</div>
-->

---
layout: default
class: sc
section: Cost
---

<div class="sc-kicker">Cloud Financial Governance</div>

# Taming the Warehouse Bill

<div class="sc-lead">Elastic compute is powerful — and easy to overspend</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">1 · Query limits</div>
    <div class="mt-2 muted" style="font-size:0.8rem">Timeouts &amp; scan caps against runaway table scans</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.58rem">2 · Auto-suspend</div>
    <div class="mt-2 muted" style="font-size:0.8rem">Idle compute clusters power down automatically</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.58rem">3 · Workload tagging</div>
    <div class="mt-2 muted" style="font-size:0.8rem">Allocate cost to Finance · BI · ML</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">4 · Materialize hot paths</div>
    <div class="mt-2 muted" style="font-size:0.8rem">Stop dashboards from full-scanning every refresh</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یه واقعیت تلخ کار با انبارهای ابری مثل ⁨Snowflake⁩ و ⁨BigQuery⁩ اینه: همون‌قدر که مقیاس‌پذیری بالایی دارن، همون‌قدر هم می‌تونن هزینه‌ی سرسام‌آور بسازن. یه کوئری اشتباه که چند میلیارد ردیف رو بدون پارتیشن اسکن کنه، یا یه کلاستر محاسباتی که تمام آخر هفته روشن مونده، صورت‌حساب عجیبی می‌سازه. تیم مهندسی داده با کنترل دقیق جلوی این هزینه رو می‌گیره. سقف هزینه و تایم‌اوت برای اسکن کوئری، خاموشی خودکار یا ⁨Auto-suspend⁩ برای کلاستر بیکار، تخصیص هزینه به تفکیک تیم با ⁨Workload Tagging⁩، و تبدیل کوئری پرتکرار داشبورد به جدول از پیش‌محاسبه‌شده.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">End-to-End</div>

# Food Delivery Data Platform

<div class="sc-lead">Ingest → ELT layers → star schema → isolated compute → BI</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="30" width="95" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="57" y="57" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Orders</text>
    <rect x="10" y="90" width="95" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="57" y="117" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Payments</text>
    <rect x="10" y="150" width="95" height="45" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="57" y="177" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Ratings</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="115" :y1="110" :x2="155" :y2="110" color="#5eead4" :width="2" />
    <rect x="160" y="80" width="90" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="205" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">ELT</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="260" :y1="110" :x2="300" :y2="110" color="#3a4d68" :width="2" />
    <rect x="305" y="25" width="280" height="170" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="445" y="50" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cloud Warehouse</text>
    <rect x="320" y="65" width="250" height="28" rx="6" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="445" y="84" text-anchor="middle" fill="#e2e8f0" style="font-size:11px">Staging</text>
    <rect x="320" y="105" width="250" height="28" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="445" y="124" text-anchor="middle" fill="#99f6e4" style="font-size:11px">Cleaned</text>
    <rect x="320" y="145" width="250" height="35" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="445" y="167" text-anchor="middle" fill="#fde68a" style="font-size:11px">Star: fact_orders + SCD dims</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="595" :y1="90" :x2="650" :y2="60" color="#3a4d68" :width="2" />
    <ScArrow :x1="595" :y1="130" :x2="650" :y2="160" color="#3a4d68" :width="2" />
    <rect x="660" y="30" width="240" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="780" y="62" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">BI Cluster</text>
    <rect x="660" y="140" width="240" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="780" y="172" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Data Science Cluster</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <text x="445" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dim_customer (SCD2) · dim_restaurant · dim_date · columnar · partitioned</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بذارید همه‌ی این مفهوم‌ها رو توی معماری نهایی پلتفرم سفارش غذا جمع کنیم. داده از دیتابیس ⁨PostgreSQL⁩، درگاه پرداخت و سیستم رتبه‌بندی با ⁨pipeline⁩های ⁨ELT⁩ وارد انبار می‌شه. اول توی لایه‌ی ⁨Staging⁩ خام می‌شینه. بعد توی لایه‌ی تمیزکاری استاندارد و اعتبارسنجی می‌شه. در آخر به یه ⁨Star Schema⁩ تبدیل می‌شه. جدول واقعیت سفارش‌ها با ⁨Grain⁩ دقیق طراحی شده، و بُعدهایی مثل مشتری که با ⁨SCD Type 2⁩ تاریخچه‌ی تغییر آدرس از دهلی به بمبئی رو حفظ کرده. داده‌ها با فشرده‌سازی ستونی، پارتیشن تاریخی و کلید مرتب‌سازی ذخیره شدن. تیم‌های مختلف با کلاستر محاسباتی مستقل، بدون تداخل با هم و بدون درگیر کردن دیتابیس اصلی، تحلیل خودشون رو انجام می‌دن.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways</div>

# Five Structural Pillars

<div class="sc-lead">Storage · execution · infrastructure · modeling · ingestion</div>

<div class="sc-grid-2 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.6rem 0.75rem">
    <span class="sc-chip gold" style="font-size:0.55rem">1</span>
    <b style="color:#eaf0f8; font-size:0.9rem; margin-left:0.35rem">Storage</b>
    <div class="muted mt-1" style="font-size:0.76rem">Columnar · compression · block skipping</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.6rem 0.75rem">
    <span class="sc-chip gold" style="font-size:0.55rem">2</span>
    <b style="color:#eaf0f8; font-size:0.9rem; margin-left:0.35rem">Execution</b>
    <div class="muted mt-1" style="font-size:0.76rem">MPP · distributed partial aggregations</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.6rem 0.75rem">
    <span class="sc-chip gold" style="font-size:0.55rem">3</span>
    <b style="color:#eaf0f8; font-size:0.9rem; margin-left:0.35rem">Infrastructure</b>
    <div class="muted mt-1" style="font-size:0.76rem">Separated storage &amp; compute</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.6rem 0.75rem">
    <span class="sc-chip gold" style="font-size:0.55rem">4</span>
    <b style="color:#eaf0f8; font-size:0.9rem; margin-left:0.35rem">Modeling</b>
    <div class="muted mt-1" style="font-size:0.76rem">Kimball facts · dimensions · grain · SCD</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.6rem 0.75rem; grid-column: 1 / -1">
    <span class="sc-chip gold" style="font-size:0.55rem">5</span>
    <b style="color:#eaf0f8; font-size:0.9rem; margin-left:0.35rem">Ingestion</b>
    <div class="muted mt-1" style="font-size:0.76rem">ELT layers · data contracts · retry-safety</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پنج تا اصل انبار داده رو مرور کنیم. اول، ذخیره‌ی ستونی و فشرده‌سازی که اسکن میلیاردها ردیف رو با حداقل ⁨I/O⁩ ممکن می‌کنه. دوم، پردازش به‌شدت موازی یا ⁨MPP⁩ که کوئری عظیم رو بین گره‌ها تقسیم می‌کنه. سوم، جدا کردن لایه‌ی ذخیره از پردازش توی سیستم‌های ابری مدرن، که مقیاس و کنترل هزینه رو ممکن می‌کنه. چهارم، مدل‌سازی ابعادی با ⁨Star Schema⁩ و مدیریت تاریخچه با ⁨SCD Type 2⁩. پنجم، ⁨pipeline⁩ لایه‌بندی‌شده و تست کیفیت داده که مطمئن می‌شید داده‌ی گزارش دقیق و قابل استناده. امیدوارم این ویدیو یه دید عمیق از معماری انبار داده بهتون داده باشه. تا ویدیوی بعدی.

</div>
-->
