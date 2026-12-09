---
theme: default
title: Data Lakehouse
info: |
  Data Lakehouse: Open Storage, Reliable Tables — System Design Fundamentals,
  Session 134. A Persian-narrated educational video covering the two-system
  problem, lakehouse layers, Parquet vs table formats, snapshots and atomic
  commits, ACID in lakehouse context, optimistic concurrency, Copy-on-write
  vs Merge-on-read, CDC/MERGE, time travel, retention and deletion, schema
  enforcement and evolution, data skipping, partitioning, compaction, batch
  and streaming on one table, medallion architecture, and format trade-offs.
  Running example: a travel-booking website. All slide text is English;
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
  ogTitle: Data Lakehouse — Open Storage, Reliable Tables
  ogDescription: One governed copy for analytics and machine learning on object storage
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 134</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Platforms</div>
<h1 style="font-size: 1.7rem; line-height: 1.12">Data Lakehouse<br><span style="color:#f4c14a">Open Storage, Reliable Tables</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
One governed copy for analytics and machine learning
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="10" y="110" width="95" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="57" y="138" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Travel App</text>
    <text x="57" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:10px">bookings · clicks</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="115" :y1="145" :x2="155" :y2="145" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="160" y="95" width="120" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="220" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Lakehouse</text>
    <text x="220" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:10px">tables on</text>
    <text x="220" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:10px">object storage</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="290" :y1="120" :x2="335" :y2="70" color="#3a4d68" :width="2" />
    <ScArrow :x1="290" :y1="145" :x2="335" :y2="145" color="#3a4d68" :width="2" />
    <ScArrow :x1="290" :y1="170" :x2="335" :y2="220" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="340" y="35" width="105" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="392" y="65" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">SQL / BI</text>
    <rect x="340" y="120" width="105" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="392" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">ML train</text>
    <rect x="340" y="205" width="105" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="392" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Streaming</text>
  </g>
  <g class="sc-in" style="--d:.54s">
    <text x="230" y="280" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Sources → ingestion → shared tables → workloads</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و سی‌وچهارم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Data Lakehouse⁩ است: ذخیره‌سازی باز، جداول قابل‌اتکا. زیرعنوان را ببینید—یک کپی تحت ⁨governance⁩ برای تحلیل و ماشین لرنینگ.

تصور کنید یک وب‌سایت رزرو سفر: رزرو هتل، جست‌وجوها، رویدادهای ⁨clickstream⁩، فهرست هتل‌ها، نظرات مشتریان، و مدلی که قیمت هتل را پیش‌بینی می‌کند. سؤال مرکزی این است: آیا یک پلتفرم داده می‌تواند هم‌زمان انعطاف دریاچه را بدهد و همان اطمینانی را بدهد که برای تحلیل شبیه انبار داده لازم است؟ در حدود دوازده تا پانزده دقیقه‌ی آینده، لایه‌ها، اسنپ‌شات‌ها، و مبادله‌ها را با همین مثال سفر طی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Duplicate Platforms</div>

# The Two-System Problem

<div class="sc-lead">Same bookings copied to a lake and a warehouse — sync cost and metric drift</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="90" width="140" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="90" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Bookings</text>
    <text x="90" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">source of truth</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="170" :y1="105" :x2="250" :y2="60" color="#5eead4" :width="2" />
    <ScArrow :x1="170" :y1="145" :x2="250" :y2="190" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="260" y="20" width="220" height="85" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="370" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Data Lake</text>
    <text x="370" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">DS · hotel-price model</text>
    <rect x="260" y="150" width="220" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="370" y="182" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Data Warehouse</text>
    <text x="370" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dashboards · SQL KPIs</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="540" y="55" width="350" height="140" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="715" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Operational tax</text>
    <text x="715" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">duplicate storage · dual pipelines</text>
    <text x="715" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">refresh delay · metric drift</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ابتدا، نگه داشتن دو کپی عملی به نظر می‌رسد: یک ⁨Data Lake⁩ برای علم داده و مدل قیمت هتل، و یک ⁨Data Warehouse⁩ برای داشبورد و ⁨SQL⁩ کسب‌وکار. همان داده‌ی رزرو از منبع کپی می‌شود—دو فضای ذخیره‌سازی، دو خط لوله، و تأخیر تازه‌سازی.

هزینه‌ی عملیاتی این همگام‌سازی کم‌کم سنگین می‌شود. بدتر از آن، ممکن است داشبورد و مدل روی داده‌ی ناسازگار کار کنند—مثلاً یک متریک درآمد امروز در انبار با ویژگی آموزشی دیروز در دریاچه یکی نباشد. این همان «مشکل دو سیستم» است که ⁨lakehouse⁩ می‌خواهد کم کند. اسلاید بعد تعریف را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition</div>

# What Is a Data Lakehouse?

<div class="sc-lead">Open files on object storage + a table-metadata layer for reliability</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="30" width="760" height="185" rx="18" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Shared open-data foundation</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="140" y="85" width="280" height="95" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="280" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Parquet on object storage</text>
    <text x="280" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">open files · lake flexibility</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="500" y="85" width="280" height="95" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="640" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Table metadata layer</text>
    <text x="640" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">database-like table behavior</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="280" y="255" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Business analytics</text>
    <text x="640" y="255" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Data science &amp; ML</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Lakehouse⁩ معماری‌ای است که داده را در فایل‌های باز روی آبجکت استوریج نگه می‌دارد و هم‌زمان لایه‌ی مدیریت جدول و قابلیت‌های اطمینان را اضافه می‌کند. تصویر را ببینید: ⁨Parquet⁩ روی آبجکت استوریج برای انعطاف دریاچه، و لایه‌ی متادیتای جدول برای رفتار شبیه پایگاه.

«یک کپی» اینجا هدفِ کم کردن کپی‌های تکراری پلتفرم است—نه تضمین اینکه هیچ داده‌ی مشتقی برای هیچ بار کاری وجود ندارد. داشبورد و آموزش مدل می‌توانند از همان جداول مشترک تغذیه شوند. اسلاید بعد نشان می‌دهد چرا فقط یک پوشه‌ی فایل هنوز جدول قابل‌اتکا نیست.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Plain Files Fail</div>

# A Plain Folder of Files Is Not Yet a Reliable Table

<div class="sc-lead">Directory listing cannot tell which files form a complete, valid version</div>

<div class="sc-grid-2 mt-1" style="gap:0.65rem; align-items:stretch">
  <svg viewBox="0 0 440 220" class="sc-svg">
    <g class="sc-in" style="--d:.08s">
      <rect x="40" y="20" width="360" height="180" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <text x="220" y="50" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bookings/ · Parquet files</text>
      <rect x="70" y="70" width="70" height="40" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="105" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:11px">f001</text>
      <rect x="155" y="70" width="70" height="40" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="190" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:11px">f002</text>
      <rect x="240" y="70" width="70" height="40" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
      <text x="275" y="95" text-anchor="middle" fill="#fecaca" style="font-size:11px">…</text>
      <rect x="325" y="70" width="50" height="40" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
      <text x="350" y="95" text-anchor="middle" fill="#fecaca" style="font-size:11px">f600</text>
      <text x="220" y="150" text-anchor="middle" fill="#fb7185" style="font-size:13px" font-weight="700">Job aimed for 1,000 files</text>
      <text x="220" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">crashed after 600 · incomplete?</text>
    </g>
  </svg>
  <div class="flex flex-col gap-2">
    <div class="sc-chip bad sc-in" style="--d:.1s; font-size:0.72rem; justify-content:flex-start">Partial writes</div>
    <div class="sc-chip bad sc-in" style="--d:.16s; font-size:0.72rem; justify-content:flex-start">Concurrent writers collide</div>
    <div class="sc-chip bad sc-in" style="--d:.22s; font-size:0.72rem; justify-content:flex-start">Deletes are awkward</div>
    <div class="sc-chip bad sc-in" style="--d:.28s; font-size:0.72rem; justify-content:flex-start">Schemas drift inconsistently</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اگر فقط یک پوشه از فایل‌های ⁨Parquet⁩ داشته باشید، لیست کردن پوشه نمی‌گوید کدام فایل‌ها یک نسخه‌ی کامل و معتبر جدول را می‌سازند. فرض کنید جاب رزرو می‌خواهد هزار فایل بنویسد، بعد از ششصد تا کرش می‌کند. خواننده‌ای که پوشه را اسکن کند ممکن است داده‌ی ناقص ببیند—بدون اینکه بداند نوشتن تمام نشده.

چهار ریسک کلاسیک همین‌جا جمع می‌شوند: نوشتن ناقص، نویسنده‌های همزمان، حذف سخت، و اسکیمای ناسازگار. برای حل این‌ها، به لایه‌ای نیاز داریم که عضویت جدول را صریح تعریف کند. اسلاید بعد لایه‌های ⁨lakehouse⁩ را از هم جدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Stack</div>

# Lakehouse Layers: Keep the Concepts Separate

<div class="sc-lead">Object storage ≠ file format ≠ table format ≠ catalog ≠ compute</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="10" width="800" height="40" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="36" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Compute · Spark · Trino · Flink · cloud warehouses</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="60" y="60" width="800" height="40" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="460" y="86" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Catalog · Hive Metastore · Glue · Unity · Iceberg REST</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="60" y="110" width="800" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="136" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Table format · Apache Iceberg · Delta Lake · Apache Hudi</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="60" y="160" width="800" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="186" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">File format · Apache Parquet (not a table format)</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="60" y="210" width="800" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="236" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Object storage · Amazon S3 · ADLS · GCS</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پنج لایه را از پایین به بالا جدا نگه دارید. آبجکت استوریج مثل ⁨S3⁩، ⁨ADLS⁩ یا ⁨GCS⁩ بایت‌ها را نگه می‌دارد. ⁨Parquet⁩ فرمت فایل است—نه فرمت جدول. فرمت جدول—⁨Iceberg⁩، ⁨Delta Lake⁩، ⁨Hudi⁩—متادیتا و عضویت جدول را مدیریت می‌کند. کاتالوگ مثل ⁨Hive Metastore⁩، ⁨Glue⁩، ⁨Unity Catalog⁩ یا کاتالوگ‌های ⁨Iceberg REST⁩ محل جداول و متادیتا را ردیابی می‌کند و اغلب در ⁨governance⁩ دسترسی هم نقش دارد. در بالا موتورهای محاسبه: ⁨Spark⁩، ⁨Trino⁩، ⁨Flink⁩، و انبارهای ابری.

موتور و فرمت جدول باید روی رفتار پشتیبانی‌شده توافق داشته باشند. اسلاید بعد همین ایده‌ی چند موتور روی یک جدول را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Engines
---

<div class="sc-kicker">Shared Tables</div>

# One Table, Different Engines

<div class="sc-lead">Multiple engines can share a table — verify integration and feature support</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="360" y="20" width="200" height="50" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="460" y="50" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Catalog</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="460" :y1="75" :x2="460" :y2="105" color="#3a4d68" :width="2" />
    <rect x="300" y="110" width="320" height="55" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="142" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Lakehouse table · bookings</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="340" :y1="175" :x2="140" :y2="210" color="#3a4d68" :width="2" />
    <ScArrow :x1="400" :y1="175" :x2="340" :y2="210" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="175" :x2="580" :y2="210" color="#3a4d68" :width="2" />
    <ScArrow :x1="580" :y1="175" :x2="780" :y2="210" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="50" y="215" width="140" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="240" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Spark</text>
    <rect x="250" y="215" width="140" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="320" y="240" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Trino</text>
    <rect x="490" y="215" width="140" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="560" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Flink</text>
    <rect x="690" y="215" width="160" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="770" y="240" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Cloud WH</text>
  </g>
</svg>

<div v-click class="mt-2 flex gap-2 flex-wrap justify-center">
  <span class="sc-chip gold" style="font-size:0.65rem">SQL / BI reads</span>
  <span class="sc-chip teal" style="font-size:0.65rem">ML feature reads</span>
  <span class="sc-chip" style="font-size:0.65rem">Check catalog · writes · versions</span>
</div>

<!--
<div dir="rtl" lang="fa">

یک جدول ⁨bookings⁩ می‌تواند از طریق کاتالوگ به ⁨Spark⁩، ⁨Trino⁩، ⁨Flink⁩ و موتورهای انبار ابری وصل شود. ⁨SQL⁩ و ⁨BI⁩ و آموزش مدل می‌توانند همان داده را بخوانند—اما این به‌معنی هم‌عملی کامل و بی‌نقص نیست.

قبل از اشتراک‌گذاری جدول بین موتورها، یکپارچگی کاتالوگ، رفتار نوشتن، پشتیبانی ویژگی، و سازگاری نسخه را بررسی کنید. فرمت، کاتالوگ، موتور و نسخه‌ها باید برای قابلیت‌هایی که تیم واقعاً می‌خواهد هم‌خوان باشند. حالا ببینیم فرمت جدول چطور اسنپ‌شات منتشر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Publication Model</div>

# A Table Format Publishes Snapshots

<div class="sc-lead">Metadata—not a casual directory listing—defines current membership</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="260" height="190" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="160" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Object storage</text>
    <rect x="55" y="80" width="90" height="35" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="100" y="102" text-anchor="middle" fill="#99f6e4" style="font-size:11px">p1</text>
    <rect x="160" y="80" width="90" height="35" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="205" y="102" text-anchor="middle" fill="#99f6e4" style="font-size:11px">p2</text>
    <rect x="55" y="130" width="90" height="35" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="100" y="152" text-anchor="middle" fill="#99f6e4" style="font-size:11px">p3</text>
    <rect x="160" y="130" width="90" height="35" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-dasharray="4 3" />
    <text x="205" y="152" text-anchor="middle" fill="#fde68a" style="font-size:11px">new…</text>
    <text x="160" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">uncommitted files OK</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="310" :y1="120" :x2="380" :y2="120" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="400" y="40" width="240" height="170" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="520" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Table metadata</text>
    <text x="520" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">→ Snapshot 10</text>
    <text x="520" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">points to {p1, p2, p3}</text>
    <text x="520" y="175" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">commit → Snapshot 11</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="660" :y1="120" :x2="720" :y2="120" color="#3a4d68" :width="2" />
    <rect x="730" y="70" width="160" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="810" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Readers</text>
    <text x="810" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">use snap 10</text>
    <text x="810" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">until commit</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرمت جدول متادیتایی دارد که به اسنپ‌شات ۱۰ و مجموعه‌ای از فایل‌های ⁨Parquet⁩ موجود اشاره می‌کند. نویسنده فایل‌های جدید را در استوریج می‌گذارد، بعد اسنپ‌شات ۱۱ را ⁨commit⁩ می‌کند. تا قبل از ⁨commit⁩، خواننده‌ها همان اسنپ‌شات ۱۰ را می‌بینند.

نکته‌ی کلیدی: آبجکت استوریج ممکن است فایل‌هایی داشته باشد که هنوز به جدول ⁨commit⁩ نشده‌اند. عضویت نسخه‌ی فعلی را متادیتای جدول تعیین می‌کند—نه یک لیست‌کردن اتفاقی پوشه. اسلاید بعد مرز انتشار اتمی را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Atomicity
---

<div class="sc-kicker">Commit Boundary</div>

# Atomic Publication: All New Files or None

<div class="sc-lead">Metadata commit is the publication boundary — not “files appeared in a folder”</div>

<div class="sc-grid-2 mt-1" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.62rem">Success path</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      Bookings job writes <b style="color:#a7f3d0">1,000</b> Parquet files<br>
      → new snapshot committed<br>
      → readers see the new table state
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Failure path</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      Job crashes <b style="color:#fecaca">before commit</b><br>
      → no new snapshot<br>
      → readers stay on old version<br>
      → unused files cleaned up later
    </div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.55rem 0.9rem; text-align:center">
  <span class="muted" style="font-size:0.82rem">Failed write does not imply every unreferenced file is deleted immediately</span>
</div>

<!--
<div dir="rtl" lang="fa">

جاب رزرو هزار فایل ⁨Parquet⁩ می‌نویسد. در مسیر موفقیت، همه‌ی فایل‌ها نوشته می‌شوند، اسنپ‌شات جدید ⁨commit⁩ می‌شود، و خواننده‌ها حالت جدید جدول را می‌بینند. اگر جاب قبل از ⁨commit⁩ کرش کند، اسنپ‌شات جدیدی نیست؛ خواننده‌ها روی نسخه‌ی قبلی می‌مانند؛ فایل‌های استفاده‌نشده بعداً قابل پاکسازی‌اند.

انتشار اتمی یعنی مرز انتشار همان ⁨commit⁩ متادیتاست. نگویید نوشتن شکست‌خورده فوراً همه‌ی فایل‌های بدون ارجاع را پاک می‌کند—پاکسازی جدا و زمان‌بندی‌شده است. حالا ببینیم متادیتا در فرمت‌های مختلف چطور پیاده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Metadata
---

<div class="sc-kicker">Two Implementations</div>

# How the Metadata Differs by Format

<div class="sc-lead">Different implementation · same core idea: metadata defines membership</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem">
    <div class="sc-chip gold" style="font-size:0.6rem">Delta Lake</div>
    <svg viewBox="0 0 400 150" class="sc-svg mt-2">
      <rect x="40" y="20" width="320" height="110" rx="12" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
      <text x="200" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">_delta_log/</text>
      <text x="200" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">000010.json · 000011.json …</text>
      <text x="200" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sequential commits · add / remove</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem">
    <div class="sc-chip teal" style="font-size:0.6rem">Apache Iceberg</div>
    <svg viewBox="0 0 400 150" class="sc-svg mt-2">
      <text x="200" y="22" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">catalog → metadata → snapshots</text>
      <text x="200" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ manifest lists → manifests</text>
      <text x="200" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ data files + statistics</text>
      <rect x="70" y="95" width="260" height="40" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <text x="200" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:11px">tree of metadata pointers</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨Delta Lake⁩، پوشه‌ی ⁨_delta_log/⁩ فایل‌های ⁨commit⁩ ترتیبی دارد که افزودن و حذف فایل‌ها را فهرست می‌کند. در ⁨Iceberg⁩ مسیر معمولاً از کاتالوگ به متادیتای فعلی، اسنپ‌شات‌ها، ⁨manifest list⁩ها، ⁨manifest⁩ها، و بعد فایل‌های داده و آمار است.

این تصاویر ساده‌شده‌اند—نه مشخصات کامل. ایده‌ی مشترک یکی است: خواننده متادیتای فعلی جدول را حل می‌کند و فقط فایل‌هایی را که ارجاع شده‌اند استفاده می‌کند. حالا همان ایده‌ی اتمی را در زبان ⁨ACID⁩ ببینیم.

</div>
-->

---
layout: default
class: sc
section: ACID
---

<div class="sc-kicker">Qualified Guarantees</div>

# ACID Properties in a Lakehouse Context

<div class="sc-lead">Table transactions for supported ops — not a general-purpose OLTP database</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Atomicity</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Commit all changes or none</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Consistency</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Supported schema rules are checked</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#a5b4fc; color:#c7d2fe">Isolation</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">A reader uses a consistent snapshot</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.62rem">Durability</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Committed change lives in durable storage</div>
  </div>
</div>

<div v-click class="mt-3 sc-chip gold" style="font-size:0.68rem; white-space:normal; height:auto; line-height:1.35; max-width:100%">
  Behavior depends on table format · catalog · engine · supported operation
</div>

<!--
<div dir="rtl" lang="fa">

در این زمینه، ⁨Atomicity⁩ یعنی تغییرات یا همه با هم ⁨commit⁩ می‌شوند یا هیچ‌کدام. ⁨Consistency⁩ یعنی قوانین اسکیمای پشتیبانی‌شده چک می‌شوند. ⁨Isolation⁩ یعنی خواننده یک اسنپ‌شات منسجم می‌بیند. ⁨Durability⁩ یعنی تغییر ⁨commit⁩شده در ذخیره‌سازی ماندگار نمایان است.

این‌ها را با رفتار یک پایگاه ⁨OLTP⁩ همه‌منظوره یکی نگیرید. تضمین تراکنشی برای عملیات جدولی پشتیبانی‌شده است و بسته به فرمت جدول، کاتالوگ، موتور و خود عملیات فرق می‌کند. اسلاید بعد نویسنده‌های همزمان و ⁨optimistic concurrency⁩ را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Concurrency
---

<div class="sc-kicker">Writers</div>

# Concurrent Writers and Optimistic Concurrency

<div class="sc-lead">Validate at commit time · practical when conflicts are uncommon</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="90" width="150" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Version 10</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="195" :y1="100" :x2="280" :y2="55" color="#f4c14a" :width="2" />
    <ScArrow :x1="195" :y1="140" :x2="280" :y2="185" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="290" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="390" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Job A</text>
    <text x="390" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">commits → v11</text>
    <rect x="290" y="155" width="200" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="390" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Job B</text>
    <text x="390" y="207" text-anchor="middle" fill="#93a6bd" style="font-size:11px">checks conflicts</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="505" :y1="55" :x2="560" :y2="55" color="#3a4d68" :width="2" />
    <ScArrow :x1="505" :y1="190" :x2="560" :y2="190" color="#3a4d68" :width="2" />
    <rect x="570" y="20" width="310" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="725" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">No conflict → commit on latest</text>
    <rect x="570" y="155" width="310" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="725" y="195" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Conflict → retry or fail</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو جاب از نسخه‌ی ۱۰ جدول شروع می‌کنند. جاب ⁨A⁩ نسخه‌ی ۱۱ را ⁨commit⁩ می‌کند. جاب ⁨B⁩ در زمان ⁨commit⁩ بررسی می‌کند آیا تغییر متعارضی رخ داده یا نه. اگر تعارض نباشد، می‌تواند روی آخرین نسخه ⁨commit⁩ کند؛ اگر باشد، سیستم طبق رفتار خودش ⁨retry⁩ می‌کند یا شکست می‌خورد.

این رویکرد وقتی تعارض‌ها نادرند عملی است. به‌روزرسانی‌های مکرر روی همان داده می‌تواند تعارض و ⁨retry⁩ ایجاد کند—و برای جایگزین کردن پایگاه تراکنشی پرتراکم طراحی نشده. اسلاید بعد همین مرز را صریح می‌کند.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Not OLTP</div>

# Why a Lakehouse Is Not an OLTP Replacement

<div class="sc-lead">Strong for analytical tables · poor substitute for high-rate small row updates</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.8rem">
    <div class="sc-chip good" style="font-size:0.65rem">Lakehouse fit</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#a7f3d0">Analytical writes &amp; snapshots</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">
      Batch / streaming appends · curated tables · dashboard &amp; ML reads
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.65rem">OLTP world</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#fecaca">Thousands of tiny row updates / sec</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">
      Live booking checkout · inventory locks · low-latency point reads
    </div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.55rem 0.9rem; text-align:center">
  <span class="muted" style="font-size:0.82rem">Object storage + table format ≠ drop-in transactional database</span>
</div>

<!--
<div dir="rtl" lang="fa">

مرز را روشن بگوییم: تراکنش‌های ⁨lakehouse⁩ اطمینان جداول تحلیلی را بهتر می‌کنند، اما آبجکت استوریج به‌علاوه‌ی فرمت جدول را به یک پایگاه ⁨OLTP⁩ جایگزین تبدیل نمی‌کنند. رزرو لحظه‌ای، قفل موجودی، و هزاران به‌روزرسانی ریز در ثانیه هنوز مال سیستم تراکنشی است.

⁨Optimistic concurrency⁩ وقتی تعارض‌ها کم‌اند خوب کار می‌کند؛ برای ترافیک مداوم به‌روزرسانی ردیف کوچک طراحی نشده. حالا برمی‌گردیم به حذف و به‌روزرسانی تحلیلی: ⁨Copy-on-write⁩ در برابر ⁨Merge-on-read⁩.

</div>
-->

---
layout: default
class: sc
section: Mutations
---

<div class="sc-kicker">Update Strategies</div>

# Updates and Deletes: Copy-on-Write vs Merge-on-Read

<div class="sc-lead">Customer deletion example · trade write cost for read work</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem">
    <div class="sc-chip gold" style="font-size:0.6rem">Copy-on-write</div>
    <div class="mt-2 muted" style="font-size:0.75rem; line-height:1.4">
      Find affected files → rewrite without deleted rows → commit replacement snapshot
    </div>
    <div class="mt-2 flex gap-1 flex-wrap">
      <span class="sc-chip" style="font-size:0.55rem">Heavier writes</span>
      <span class="sc-chip good" style="font-size:0.55rem">Cleaner reads</span>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem">
    <div class="sc-chip teal" style="font-size:0.6rem">Merge-on-read</div>
    <div class="mt-2 muted" style="font-size:0.75rem; line-height:1.4">
      Write delete/change files → combine at read time → compact later
    </div>
    <div class="mt-2 flex gap-1 flex-wrap">
      <span class="sc-chip good" style="font-size:0.55rem">Faster updates</span>
      <span class="sc-chip" style="font-size:0.55rem">More read work</span>
    </div>
  </div>
</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:28%">Aspect</th>
      <th class="up" style="width:36%">Copy-on-write</th>
      <th class="up" style="width:36%">Merge-on-read</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s"><td>Write cost</td><td>Often higher</td><td>Often lower</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Read work</td><td>Simpler path</td><td>Apply changes until compact</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Typical fit</td><td>Read-heavy analytics</td><td>Frequent upserts / deletes</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

فرض کنید مشتری درخواست حذف داده دارد. در ⁨Copy-on-write⁩ فایل‌های متأثر شناسایی می‌شوند، بدون ردیف‌های حذف‌شده بازنویسی می‌شوند، و اسنپ‌شات جایگزین ⁨commit⁩ می‌شود—خواندن تمیزتر، نوشتن معمولاً سنگین‌تر. در ⁨Merge-on-read⁩ فایل‌های حذف یا تغییر جدا نوشته می‌شوند، در زمان خواندن با فایل اصلی ترکیب می‌شوند، و بعداً ⁨compact⁩ می‌شوند—به‌روزرسانی سریع‌تر، کار بیشتر روی خواندن تا ⁨compaction⁩.

پشتیبانی و پیاده‌سازی بسته به فرمت و موتور فرق دارد؛ این‌ها گرایش‌اند نه قانون مطلق. اسلاید بعد ⁨CDC⁩ و ⁨MERGE⁩ را می‌آورد.

</div>
-->

---
layout: default
class: sc
section: CDC
---

<div class="sc-kicker">Change Feed</div>

# CDC, MERGE, and Upserts

<div class="sc-lead">Apply source-database changes into bookings — syntax varies by engine</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="70" width="160" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="100" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">OLTP DB</text>
    <text x="100" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">CDC batch</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="195" :y1="115" :x2="270" :y2="115" color="#5eead4" :width="2" flow />
    <rect x="280" y="55" width="280" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="420" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">MERGE-style apply</text>
    <text x="420" y="118" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">inserts · updates</text>
    <text x="420" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">unchanged rows stay</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="575" :y1="115" :x2="650" :y2="115" color="#3a4d68" :width="2" />
    <rect x="660" y="70" width="230" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="775" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">bookings table</text>
    <text x="775" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lakehouse snapshot</text>
  </g>
</svg>

<div v-click class="mt-2 sc-chip" style="font-size:0.68rem; white-space:normal; height:auto; line-height:1.35; max-width:100%">
  Do not assume identical MERGE syntax or behavior across all engines and formats
</div>

<!--
<div dir="rtl" lang="fa">

⁨Change Data Capture⁩ می‌تواند دسته‌ای از تغییرات پایگاه منبع را به جدول ⁨bookings⁩ در ⁨lakehouse⁩ برساند. عملیات شبیه ⁨MERGE⁩ درج‌ها و به‌روزرسانی‌ها را اعمال می‌کند؛ ردیف‌های بدون تغییر همان‌طور می‌مانند. این برای همگام نگه داشتن جدول تحلیلی با سیستم عملیاتی مفید است.

نحو و رفتار در همه‌ی موتورها و فرمت‌های جدول یکسان نیست—قبل از اتکا، پشتیبانی واقعی پشته‌تان را چک کنید. حالا از همان اسنپ‌شات‌ها برای ⁨time travel⁩ و آموزش قابل‌بازتولید مدل استفاده می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Time Travel
---

<div class="sc-kicker">Reproducibility</div>

# Time Travel and Reproducible Training

<div class="sc-lead">Query earlier snapshots · compare versions · pin training data</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="100" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Snap 8</text>
    <text x="100" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:10px">clean prices</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="170" :y1="115" :x2="220" :y2="115" color="#3a4d68" :width="2" />
    <rect x="230" y="80" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="290" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Snap 9</text>
    <text x="290" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:10px">ok</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="360" :y1="115" :x2="410" :y2="115" color="#3a4d68" :width="2" />
    <rect x="420" y="80" width="140" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="490" y="110" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Snap 10</text>
    <text x="490" y="132" text-anchor="middle" fill="#fecaca" style="font-size:10px">bug in prices</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="620" y="30" width="270" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="755" y="65" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Query snap 8 to debug</text>
    <text x="755" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">compare versions</text>
    <rect x="620" y="130" width="270" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="755" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">ML training pin</text>
    <text x="755" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">record table version used</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دنباله‌ی اسنپ‌شات‌ها را ببینید: در نسخه‌ی جدیدتر قیمت رزرو باگ دارد. می‌توانید اسنپ‌شات قبلی را کوئری کنید، نسخه‌ها را مقایسه کنید، و برای آموزش مدل نسخه‌ی جدول استفاده‌شده را ثبت کنید تا آزمایش قابل‌بازتولید بماند.

اسنپ‌شات‌های قدیمی فقط تا جایی نگه‌داری می‌شوند که سیاست ⁨retention⁩ و پاکسازی اجازه دهد. ⁨Time travel⁩ جادوی بی‌نهایت تاریخ نیست—به پیکربندی وابسته است. اسلاید بعد همین را به حذف فیزیکی وصل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Retention
---

<div class="sc-kicker">Deletion Reality</div>

# Snapshot Retention and Physical Deletion

<div class="sc-lead">Removing from the current view ≠ erasing every historical or physical copy</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="90" width="150" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="105" y="125" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Delete request</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="195" :y1="120" :x2="250" :y2="120" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="260" y="30" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="360" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Current snapshot</text>
    <text x="360" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">row gone from view</text>
    <rect x="260" y="130" width="200" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="360" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Older snapshots</text>
    <text x="360" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">may still reference</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="480" :y1="120" :x2="550" :y2="120" color="#3a4d68" :width="2" />
    <rect x="560" y="55" width="320" height="130" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="720" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Expire snapshots</text>
    <text x="720" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">then clean unreferenced files</text>
    <text x="720" y="155" text-anchor="middle" fill="#fb7185" style="font-size:11px">not instant physical erasure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حذف از نمای فعلی جدول لزوماً به معنی پاک کردن هر کپی تاریخی یا فیزیکی نیست. اسنپ‌شات‌های قدیمی ممکن است هنوز فایل‌های قبلی را ارجاع دهند. باید اسنپ‌شات‌ها را طبق سیاست منقضی کنید و فایل‌های بدون ارجاع را پاکسازی کنید—مطابق الزامات نگه‌داری و حذف.

اینجا وعده‌ی پاک‌شدن آنی فیزیکی یا انطباق خودکار نمی‌دهیم؛ عملیات درست و سیاست صریح لازم است. حالا به اسکیما برمی‌گردیم: اعمال اجباری در برابر تکامل کنترل‌شده.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Contracts</div>

# Schema Enforcement and Schema Evolution

<div class="sc-lead">Reject bad writes · allow controlled change — capabilities vary</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.6rem">Enforcement</div>
    <div class="mt-3 flex flex-col gap-2">
      <div class="sc-chip good" style="font-size:0.68rem; justify-content:flex-start">price = 149.00 → accepted</div>
      <div class="sc-chip bad" style="font-size:0.68rem; justify-content:flex-start">price = "cheap" → rejected</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.6rem">Evolution</div>
    <div class="mt-3 muted" style="font-size:0.8rem; line-height:1.4">
      Add <span class="sc-mono" style="color:#fde68a">loyalty_points</span><br>
      Older files → missing / null where supported
    </div>
  </div>
</div>

<div v-click class="mt-3 sc-chip" style="font-size:0.65rem; white-space:normal; height:auto; line-height:1.35; max-width:100%">
  Check rename · drop · type-change support · Iceberg column IDs help preserve identity across renames
</div>

<!--
<div dir="rtl" lang="fa">

اعمال اسکیما نوشتن ناسازگار را رد می‌کند: قیمت عددی قبول، مقدار متنی رد. تکامل اسکیما اجازه‌ی تغییر کنترل‌شده می‌دهد—مثلاً افزودن ستون ⁨loyalty_points⁩؛ فایل‌های قدیمی جایی که پشتیبانی شود برای آن فیلد خالی یا ⁨null⁩ خوانده می‌شوند.

قابلیت‌ها یکسان نیستند. برای ⁨rename⁩، ⁨drop⁩ و تغییر نوع حتماً پشتیبانی فرمت و موتور را چک کنید. منبع اشاره می‌کند ⁨Iceberg⁩ از شناسه‌ی ستون استفاده می‌کند تا هویت ستون بعد از تغییر نام بهتر حفظ شود. اسلاید بعد به سرعت کوئری می‌رود: ⁨data skipping⁩ و ⁨clustering⁩.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Selectivity</div>

# Making Queries Faster: Data Skipping and Clustering

<div class="sc-lead">File stats can rule files out · clustering makes stats more selective</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="200" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Filter: city = Paris</text>
    <rect x="40" y="45" width="140" height="70" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="110" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">File A</text>
    <text x="110" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:10px">min/max includes Paris</text>
    <rect x="200" y="45" width="140" height="70" rx="10" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="270" y="72" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">File B · skip</text>
    <text x="270" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:10px">max city &lt; Paris</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="420" y="40" width="220" height="160" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="530" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Scattered cities</text>
    <text x="530" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">weak min/max</text>
    <text x="530" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">few skips</text>
    <text x="530" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stats less useful</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="680" y="40" width="220" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="790" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Clustered cities</text>
    <text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">tighter ranges</text>
    <text x="790" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">more skips</text>
    <text x="790" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stats more selective</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آمار سطح فایل مثل حداقل و حداکثر می‌تواند فایلی را که امکان ندارد پاریس داشته باشد کنار بگذارد—⁨data skipping⁩. اگر مقادیر شهر تصادفی پخش شده باشند، بازه‌ها ضعیف‌اند و رد کردن کمتر است؛ اگر شهرهای مشابه ⁨cluster⁩ شده باشند، آمار گزینشی‌تر می‌شود.

اثربخشی به چیدمان داده، آمار موجود، و رفتار موتور بستگی دارد. اینجا ادعای سرعت کمی مشخص نمی‌کنیم. اسلاید بعد پارتیشن‌بندی را نشان می‌دهد—بدون اینکه مسیر فیزیکی را در هر کوئری سخت‌کد کنید.

</div>
-->

---
layout: default
class: sc
section: Partitioning
---

<div class="sc-kicker">Layout</div>

# Partitioning Without Exposing Layout to Every Query

<div class="sc-lead">User filters by timestamp · engine resolves relevant day partitions</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">booking_ts</text>
    <text x="140" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">logical filter</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="255" :y1="120" :x2="330" :y2="120" color="#5eead4" :width="2" />
    <rect x="340" y="55" width="240" height="130" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Hidden partitioning</text>
    <text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Iceberg example</text>
    <text x="460" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">map ts → day partition</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="595" :y1="120" :x2="670" :y2="120" color="#3a4d68" :width="2" />
    <rect x="680" y="45" width="210" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="785" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">day=2026-03-01</text>
    <rect x="680" y="110" width="210" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="785" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">day=2026-03-02</text>
    <rect x="680" y="175" width="210" height="50" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="785" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">other days skipped</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پارتیشن‌بندی کمک می‌کند کل گروه‌های فایل اسکن نشوند. در مثال ⁨hidden partitioning⁩ فصل—که با ⁨Iceberg⁩ شناخته می‌شود—کاربر روی ⁨timestamp⁩ فیلتر می‌کند و موتور پارتیشن‌های روز مرتبط را حل می‌کند، بدون اینکه مسیر فیزیکی را در کوئری سخت‌کد کنید.

پشتیبانی و رفتار به فرمت جدول و موتور کوئری بستگی دارد؛ همه‌ی پشته‌ها این مدل را یکسان پیاده نمی‌کنند. اسلاید بعد مشکل فایل‌های کوچک و ⁨compaction⁩ را می‌بیند.

</div>
-->

---
layout: default
class: sc
section: Maintenance
---

<div class="sc-kicker">Small Files</div>

# Compaction and the Small-File Problem

<div class="sc-lead">Many tiny files → fewer larger ones · compaction itself has a commit boundary</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="180" y="35" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Streaming writes</text>
    <rect x="40" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <rect x="90" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <rect x="140" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <rect x="190" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <rect x="240" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <rect x="290" y="55" width="40" height="50" rx="6" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="180" y="140" text-anchor="middle" fill="#fecaca" style="font-size:12px">metadata + request overhead</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="360" :y1="90" :x2="430" :y2="90" color="#5eead4" :width="2" flow />
    <text x="395" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px">compact</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="450" y="45" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="540" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Fewer large files</text>
    <text x="540" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replacement set</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="650" :y1="90" :x2="720" :y2="90" color="#3a4d68" :width="2" />
    <rect x="730" y="45" width="160" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="810" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Commit swap</text>
    <text x="810" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">readers stay consistent</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Maintenance cadence depends on workload</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نوشتن‌های مکرر جریانی فایل‌های خیلی کوچک زیاد تولید می‌کنند؛ این کار سربار متادیتا و درخواست آبجکت استوریج می‌آورد. ⁨Compaction⁩ فایل‌های جایگزین بزرگ‌تر می‌نویسد و با ⁨commit⁩ اسنپ‌شات آن‌ها را جابه‌جا می‌کند؛ خواننده‌ها همچنان روی نسخه‌ی منسجم می‌مانند.

خود ⁨compaction⁩ هم یک تغییر جدول با مرز ⁨commit⁩ است. ریتم نگه‌داری به بار کاری بستگی دارد—هرچه ⁨commit⁩ جریانی پرتکرارتر، احتمالاً نیاز به ⁨compaction⁩ و انقضای اسنپ‌شات بیشتر. اسلاید بعد همین اشتراک جدول بین ⁨batch⁩ و ⁨stream⁩ را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Shared Consumption</div>

# Batch and Streaming Share a Table

<div class="sc-lead">Readers see a consistent snapshot · frequent commits need maintenance</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="90" width="140" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Booking events</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="170" :y1="105" :x2="250" :y2="55" color="#5eead4" :width="2" />
    <ScArrow :x1="170" :y1="135" :x2="250" :y2="185" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="260" y="20" width="220" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="370" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Streaming job</text>
    <text x="370" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">append every few sec/min</text>
    <rect x="260" y="155" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="370" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Nightly batch</text>
    <text x="370" y="207" text-anchor="middle" fill="#93a6bd" style="font-size:11px">daily revenue</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="495" :y1="120" :x2="560" :y2="120" color="#3a4d68" :width="2" />
    <rect x="570" y="55" width="310" height="130" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="725" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">bookings table</text>
    <text x="725" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dashboard queries all day</text>
    <text x="725" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">some formats: changes since version</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویدادهای رزرو به جاب جریانی می‌خورند که هر چند ثانیه یا دقیقه به جدول ⁨bookings⁩ اضافه می‌کند؛ جاب شبانه درآمد روزانه را حساب می‌کند؛ داشبورد همه‌ی روز کوئری می‌زند. خواننده‌ها اسنپ‌شات منسجم می‌بینند و نوشتن نیمه‌کاره‌ی ⁨commit⁩نشده را نمی‌بینند. بعضی فرمت‌ها خواندن تغییرات از یک نسخه به بعد را هم پشتیبانی می‌کنند.

⁨Commit⁩های جریانی پرتکرار فایل‌های کوچک و اسنپ‌شات بیشتر می‌سازند—پس به ⁨compaction⁩ و انقضای اسنپ‌شات وصل می‌شود. اسلاید بعد لایه‌های ⁨Bronze⁩، ⁨Silver⁩، ⁨Gold⁩ را روی همین پایه‌ی تراکنشی می‌چیند.

</div>
-->

---
layout: default
class: sc
section: Medallion
---

<div class="sc-kicker">Medallion</div>

# Bronze, Silver, and Gold

<div class="sc-lead">Transactional tables help change and roll back across the pipeline</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="70" width="200" height="100" rx="14" fill="rgba(205,127,50,0.15)" stroke="#d97706" />
    <text x="130" y="105" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Bronze</text>
    <text x="130" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">raw bookings</text>
    <text x="130" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">search logs</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="245" :y1="120" :x2="295" :y2="120" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="310" y="70" width="200" height="100" rx="14" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" />
    <text x="410" y="105" text-anchor="middle" fill="#e2e8f0" style="font-size:14px" font-weight="800">Silver</text>
    <text x="410" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cleaned · deduped</text>
    <text x="410" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">consistent IDs</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="525" :y1="120" :x2="575" :y2="120" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="590" y="40" width="300" height="160" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="740" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Gold</text>
    <text x="740" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">daily revenue by city</text>
    <text x="740" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">hotel-pricing features</text>
    <text x="740" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">→ dashboards &amp; ML</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Bronze⁩ رویدادهای خام رزرو و لاگ جست‌وجو را نگه می‌دارد. ⁨Silver⁩ داده را تمیز و بدون تکرار می‌کند و شناسه‌ها را یکدست می‌سازد. ⁨Gold⁩ درآمد روزانه‌ی شهر و ویژگی‌های قیمت‌گذاری هتل را برای داشبورد و مدل‌ها آماده می‌کند.

جداول تراکنشی کمک می‌کنند تغییرات و برگشت در طول جریان ممکن باشد. برخلاف معماری دو سیستمی، وقتی پلتفرم و بار کاری اجازه دهند، ⁨Gold⁩ می‌تواند داشبورد را مستقیم از ⁨lakehouse⁩ تغذیه کند—نه لزوماً از یک انبار جدا. اسلاید آخر انتخاب فرمت و مبادله‌ها را جمع می‌بندد.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Trade-offs</div>

# Choosing a Format, Understanding Trade-Offs

<div class="sc-lead">Tendencies — always verify engines, catalogs, and versions for your features</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:22%">Format</th>
      <th style="width:78%">Often a practical fit when…</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td style="color:#fde68a; font-weight:700">Delta Lake</td>
      <td>Spark / Databricks-oriented platforms · shared batch/streaming pipelines · check ecosystem integration</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#99f6e4; font-weight:700">Apache Iceberg</td>
      <td>Multiple engines need shared tables · schemas or partitions change · check catalog &amp; engine compatibility</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td style="color:#c7d2fe; font-weight:700">Apache Hudi</td>
      <td>CDC · frequent upserts · near-real-time ingest · incremental consumption · tune read/write &amp; maintenance</td>
    </tr>
  </tbody>
</table>

<div class="mt-2 sc-grid-3" style="gap:0.4rem">
  <div class="sc-card sc-in" style="--d:.22s; padding:0.5rem">
    <div class="muted" style="font-size:0.68rem; line-height:1.35">Lakehouse fits analytics &amp; ML on shared large datasets — less dual lake/warehouse sync</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.5rem">
    <div class="muted" style="font-size:0.68rem; line-height:1.35">Managed warehouse may be simpler for mostly structured, moderate-size dashboard data</div>
  </div>
  <div class="sc-card sc-in" style="--d:.34s; padding:0.5rem">
    <div class="muted" style="font-size:0.68rem; line-height:1.35">Trade-offs: maintenance · compatibility · concurrency · tuned warehouse may be faster</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

انتخاب فرمت را به موتورها، کاتالوگ‌ها، الگوی به‌روزرسانی و نیاز بار کاری گره بزنید—نه فقط به یک چک‌لیست ویژگی. ⁨Delta Lake⁩ اغلب برای پلتفرم‌های ⁨Spark⁩ یا ⁨Databricks⁩ و خط لوله‌های مشترک ⁨batch/stream⁩ عملی است. ⁨Iceberg⁩ وقتی چند موتور جدول مشترک می‌خواهند و اسکیما یا پارتیشن عوض می‌شود مفید است. ⁨Hudi⁩ برای ⁨CDC⁩، ⁨upsert⁩ مکرر، بلع نزدیک به زمان واقعی و مصرف افزایشی می‌درخشد—اما باید رفتار خواندن/نوشتن و نگه‌داری را تنظیم کنید.

⁨Lakehouse⁩ برای تحلیل و ⁨ML⁩ روی مجموعه‌داده‌های بزرگ مشترک می‌تواند تلاش همگام‌سازی دریاچه و انبار جدا را کم کند؛ برای داده‌ی عمدتاً ساخت‌یافته و متوسط که بیشتر داشبورد است، انبار مدیریت‌شده ممکن است ساده‌تر باشد. هزینه و سرعت را کیفی ببینید: نگه‌داری، سازگاری، رفتار همزمانی، و جاهایی که انبار تنظیم‌شده سریع‌تر است.

ایده‌ی مرکزی: فایل‌های باز به‌علاوه‌ی لایه‌ی متادیتای جدول می‌توانند چند بار کاری را تغذیه کنند؛ اما اطمینان به عملیات درست، سازگاری، و نگه‌داری مداوم وابسته است. از همراهی‌تان ممنونم—در نظرات بگویید با کدام فرمت کار می‌کنید و کجا ⁨compaction⁩ یا تعارض نوشتن بیشتر اذیتتان کرده. تا ویدیوی بعد.

</div>
-->
