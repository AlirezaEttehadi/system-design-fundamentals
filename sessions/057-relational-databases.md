---
theme: default
title: Relational Databases
info: |
  Relational Databases — System Design Fundamentals, Session 57.
  A Persian-narrated educational video covering tables and relationships,
  primary and foreign keys, normalization and anomalies, declarative SQL
  and joins, query planning and indexes, transactions and ACID, isolation
  and WAL, constraints, denormalization, scaling with replicas, caching,
  partitioning, sharding, and distributed SQL, plus when relational
  databases are a strong default.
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
  ogTitle: Relational Databases
  ogDescription: Tables, Relationships, SQL, and Data Correctness
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 57</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Relational<br><span style="color:#99f6e4">Databases</span></h1>
<div class="mt-3 text-base muted leading-snug">Tables, Relationships, SQL, and Data Correctness</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Tables</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">SQL</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">ACID</span>
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Scale</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="24" width="130" height="78" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="81" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">customers</text>
<text x="81" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">id · name</text>
<rect x="168" y="24" width="130" height="78" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="233" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">orders</text>
<text x="233" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">customer_id</text>
<rect x="320" y="24" width="140" height="78" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="390" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">products</text>
<text x="390" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">id · name</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M146 63 H168" stroke="#5eead4" stroke-width="1.8" />
<path d="M298 63 H320" stroke="#7dd3fc" stroke-width="1.8" stroke-dasharray="4 3" />
<text x="240" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">keys link rows · joins at query time</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="70" y="145" width="340" height="52" rx="12" fill="rgba(168,85,247,0.1)" stroke="#c4b5fd" />
<text x="240" y="176" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">SQL query → related rows together</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="70" y="216" width="150" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="145" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">COMMIT</text>
<rect x="260" y="216" width="150" height="42" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
<text x="335" y="242" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">ROLLBACK</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاه‌وهفتم. موضوع امروز ⁨Relational Databases⁩ است: جداول، روابط، ⁨SQL⁩، و صحت داده.

روی اسلاید یک نمای فشرده می‌بینید: جداول نرمال‌شده که با کلید به هم وصل‌اند، در زمان پرسش با ⁨JOIN⁩ کنار هم می‌آیند، و تغییرات مرتبط یا با ⁨COMMIT⁩ یک‌جا ثبت می‌شوند یا با ⁨ROLLBACK⁩ همه برمی‌گردند. همین تصویر، نقشهٔ ذهنی کل فصل است.

در حدود دوازده تا پانزده دقیقه جدول و کلید، روابط، ⁨Normalization⁩، اجرای پرسش، ایندکس، ⁨ACID⁩، قیود، و گزینه‌های مقیاس را مرور می‌کنیم تا بدانید پایگاه رابطه‌ای چرا برای دادهٔ ساخت‌یافته و مرتبط نقطهٔ شروع قوی است.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# When One Spreadsheet Stops Working

<div class="sc-lead" style="font-size: 0.9rem">An online-store orders sheet repeats customer facts on every row.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="10" width="880" height="120" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="40" y="38" fill="#fde68a" style="font-size: 12px" font-weight="800">orders spreadsheet</text>
<text x="40" y="68" fill="#93a6bd" style="font-size: 11px" class="sc-mono">order · customer_name · email · address · product · qty · total</text>
<text x="40" y="96" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">101 · Alice · a@… · Pune… · Shoes · 1 · 80</text>
<text x="40" y="118" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">102 · Alice · a@… · Pune… · Bag · 2 · 40</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Duplication</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Repeated facts</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Name, email, address copy on every order</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Update pain</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Many rows to fix</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Address change must touch every matching order</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Delete risk</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Lost customer info</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Deleting the last order can erase the only copy</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

با مثال فروشگاه آنلاین شروع کنید. یک برگهٔ سفارش که نام، ایمیل و آدرس مشتری را کنار هر سفارش تکرار می‌کند، در ابتدا ساده به نظر می‌رسد؛ ولی سریع خراب می‌شود.

با کلیک اول تکرار حقایق را نشان دهید: همان مشتری روی چند ردیف کپی شده. کلیک دوم مشکل به‌روزرسانی است: اگر آدرس عوض شود باید همهٔ ردیف‌های مربوط را پیدا و اصلاح کنید؛ یکی جا بماند داده ناسازگار می‌شود. کلیک سوم خطر حذف است: اگر آخرین سفارش مشتری را پاک کنید، ممکن است تنها نسخهٔ اطلاعات مشتری هم از بین برود.

این سه درد همان انگیزهٔ مدل رابطه‌ای‌اند: حقایق را یک‌بار نگه دارید و با کلید به هم وصل کنید.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">History · 1970</div>

# The Relational Model: Tables and Relationships

<div class="sc-lead" style="font-size: 0.9rem">Edgar Codd’s 1970 proposal: think in tables and relationships, not low-level storage links.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="200" height="140" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="120" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">One spreadsheet</text>
<text x="120" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">customers + products</text>
<text x="120" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">+ orders mixed</text>
</g>
<path d="M240 110 H300" stroke="#94a3b8" stroke-width="2" />
<polygon points="300,105 312,110 300,115" fill="#94a3b8" />
<g class="sc-in" style="--d:.14s">
<rect x="330" y="20" width="170" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="415" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">customers</text>
<text x="415" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">id</text>
<rect x="330" y="110" width="170" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="415" y="140" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">products</text>
<text x="415" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">id</text>
<rect x="560" y="65" width="170" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="645" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders</text>
<text x="645" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">customer_id</text>
<path d="M500 55 H560" stroke="#5eead4" stroke-width="1.6" />
<path d="M500 145 H590 145 V135" stroke="#7dd3fc" stroke-width="1.6" fill="none" />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="760" y="70" width="140" height="60" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="830" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Linked by keys</text>
<text x="830" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">not file pointers</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مدل رابطه‌ای را با پیشنهاد ⁨Edgar Codd⁩ در سال ۱۹۷۰ معرفی کنید: به‌جای فکر کردن به پیوندهای سطح‌پایین ذخیره‌سازی، توسعه‌دهنده در جدول و رابطه فکر می‌کند.

سمت چپ یک صفحهٔ مختلط است؛ سمت راست همان داده به جداول ⁨customers⁩، ⁨products⁩ و ⁨orders⁩ شکسته شده و با کلید به هم وصل می‌شود. با کلیک تأکید کنید پیوند منطقی با کلید است، نه اشاره‌گر فیزیکی فایل.

این انتزاع اجازه می‌دهد پرسش‌های جدید را بدون بازنویسی ساختار ذخیره مطرح کنید—ایده‌ای که بقیهٔ جلسه را می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Tables
---

<div class="sc-kicker">Structure</div>

# A Table Has Structure

<div class="sc-lead" style="font-size: 0.9rem">Rows, columns, data types, and a schema checked before write.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<svg viewBox="0 0 440 220" class="sc-svg">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="16" width="400" height="188" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
<text x="220" y="44" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">customers · table</text>
<rect x="40" y="60" width="360" height="28" rx="6" fill="rgba(42,63,92,0.95)" stroke="#5b7394" />
<text x="70" y="79" fill="#93a6bd" style="font-size: 11px" font-weight="700">id</text>
<text x="140" y="79" fill="#93a6bd" style="font-size: 11px" font-weight="700">name</text>
<text x="240" y="79" fill="#93a6bd" style="font-size: 11px" font-weight="700">email</text>
<text x="340" y="79" fill="#93a6bd" style="font-size: 11px" font-weight="700">created_at</text>
<rect x="40" y="98" width="360" height="26" rx="5" fill="rgba(21,35,56,0.95)" />
<text x="70" y="116" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">1</text>
<text x="140" y="116" fill="#d5e0ee" style="font-size: 11px">Alice</text>
<text x="240" y="116" fill="#d5e0ee" style="font-size: 11px">a@…</text>
<text x="330" y="116" fill="#93a6bd" style="font-size: 10px" class="sc-mono">2026-01-02</text>
<rect x="40" y="132" width="360" height="26" rx="5" fill="rgba(21,35,56,0.95)" />
<text x="70" y="150" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">2</text>
<text x="140" y="150" fill="#d5e0ee" style="font-size: 11px">Bob</text>
<text x="240" y="150" fill="#d5e0ee" style="font-size: 11px">b@…</text>
<text x="330" y="150" fill="#93a6bd" style="font-size: 10px" class="sc-mono">2026-01-05</text>
<text x="220" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">column = typed field · row = one record</text>
</g>
</svg>
<div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.55rem">Schema-on-write</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Checks data before it is stored</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Wrong type or missing required field is rejected</div>
</div>
<div v-click class="sc-card mt-2" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">No guaranteed row order</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Without <span class="sc-mono">ORDER BY</span>, result order is not promised</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول ⁨customers⁩ را با ستون‌های ⁨id⁩، ⁨name⁩، ⁨email⁩ و ⁨created_at⁩ نشان دهید. جدول ساختار دارد؛ هر ستون نوع داده دارد؛ مجموعهٔ این قواعد همان ⁨Schema⁩ است.

⁨Schema-on-write⁩ یعنی قبل از ذخیره، داده با اسکیما چک می‌شود؛ نوع اشتباه یا فیلد اجباری خالی معمولاً رد می‌شود. این با مدل‌هایی که اول ذخیره می‌کنند و بعد تفسیر می‌کنند فرق دارد.

با کلیک نکتهٔ ترتیب را بگویید: بدون ⁨ORDER BY⁩ ترتیب ردیف‌های نتیجه تضمین نیست. برای نمایش پایدار همیشه صریحاً مرتب کنید.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Identity</div>

# Primary Keys Identify Rows

<div class="sc-lead" style="font-size: 0.9rem">Unique and non-null — natural keys or surrogate keys.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="16" width="840" height="88" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
<rect x="70" y="40" width="90" height="40" rx="8" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="2" />
<text x="115" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">id</text>
<text x="200" y="55" fill="#d5e0ee" style="font-size: 13px">customers.id · unique · not null</text>
<text x="200" y="78" fill="#93a6bd" style="font-size: 12px">Primary Key points to exactly one row</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700">Auto-increment int</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Small · sequential · predictable</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">UUID</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Independent · larger · less predictable</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700">Time-ordered ID</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Sortable · distributed-friendly</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Natural key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Business meaning · must stay stable</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">Composite key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Several columns together identify the row</div>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700">Trade-offs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Size · independence · predictability · stability</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Primary Key⁩ ردیف را یکتا و غیرتهی مشخص می‌کند. روی اسلاید ⁨customers.id⁩ برجسته است: هر مقدار دقیقاً به یک ردیف اشاره می‌کند.

انواع رایج را خلاصه کنید: عدد خودافزا کوچک و ترتیبی ولی قابل پیش‌بینی؛ ⁨UUID⁩ مستقل از سرور ولی بزرگ‌تر و کمتر ترتیبی؛ شناسهٔ زمان‌مرتب برای مرتب‌سازی و توزیع. با کلیک‌ها کلید طبیعی با معنای کسب‌وکار، کلید ترکیبی از چند ستون، و چارچوب ⁨Trade-off⁩ را نشان دهید: اندازه، استقلال، پیش‌بینی‌پذیری، و پایداری.

انتخاب کلید فقط جزئیات پیاده‌سازی نیست؛ روی ایندکس، ارجاع خارجی، و رفتار درج اثر می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Referential Integrity</div>

# Foreign Keys Connect Tables

<div class="sc-lead" style="font-size: 0.9rem"><span class="sc-mono">orders.customer_id → customers.id</span> — orphans are rejected.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="280" height="90" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="180" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">customers</text>
<text x="180" y="88" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">id = 1 · Alice</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M340 75 H400" stroke="#5eead4" stroke-width="2" />
<polygon points="400,70 412,75 400,80" fill="#5eead4" />
<rect x="430" y="20" width="220" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="540" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">order · customer_id = 1 ✓</text>
<rect x="430" y="85" width="220" height="50" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
<text x="540" y="115" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">order · customer_id = 99 ✗</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="680" y="35" width="210" height="90" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="785" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800">Referential actions</text>
<text x="785" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">RESTRICT / NO ACTION</text>
<text x="785" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">CASCADE · SET NULL</text>
<text x="785" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">SET DEFAULT</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#d5e0ee">Foreign keys protect referential integrity — delete behavior is a business rule</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Foreign Key⁩ جدول‌ها را وصل می‌کند: ⁨orders.customer_id⁩ باید به ⁨customers.id⁩ موجود اشاره کند. ارجاع معتبر پذیرفته می‌شود؛ ارجاع به مشتری ناموجود رد می‌شود تا رکورد یتیم ساخته نشود.

با کلیک اقدامات ارجاعی را بگویید: ⁨RESTRICT⁩ یا ⁨NO ACTION⁩ مانع حذف والد می‌شود؛ ⁨CASCADE⁩ فرزندان را هم پاک یا به‌روز می‌کند؛ ⁨SET NULL⁩ و ⁨SET DEFAULT⁩ ارجاع را خالی یا پیش‌فرض می‌کنند. انتخاب این رفتار یک قاعدهٔ کسب‌وکار است، نه جزئیات صرف موتور پایگاه.

</div>
-->

---
layout: default
class: sc
section: Relationships
---

<div class="sc-kicker">Modeling</div>

# Modeling Relationships

<div class="sc-lead" style="font-size: 0.88rem">Three common patterns — foreign keys and a junction table.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem">
<div class="sc-chip gold" style="font-size: 0.52rem">One-to-many</div>
<svg viewBox="0 0 260 110" class="sc-svg mt-1">
<rect x="20" y="20" width="90" height="36" rx="8" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
<text x="65" y="43" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">customer</text>
<path d="M115 38 H145" stroke="#5eead4" stroke-width="1.6" />
<rect x="150" y="8" width="90" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="195" y="27" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">order</text>
<rect x="150" y="42" width="90" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="195" y="61" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">order</text>
<rect x="150" y="76" width="90" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="195" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">order</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem">
<div class="sc-chip teal" style="font-size: 0.52rem">One-to-one</div>
<svg viewBox="0 0 260 110" class="sc-svg mt-1">
<rect x="20" y="36" width="90" height="36" rx="8" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<text x="65" y="59" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">user</text>
<path d="M115 54 H145" stroke="#c4b5fd" stroke-width="1.6" />
<rect x="150" y="36" width="90" height="36" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="195" y="52" text-anchor="middle" fill="#e9d5ff" style="font-size: 10px">profile</text>
<text x="195" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">unique FK</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(52,211,153,0.5); color:#a7f3d0">Many-to-many</div>
<svg viewBox="0 0 260 110" class="sc-svg mt-1">
<rect x="8" y="20" width="70" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="43" y="39" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">orders</text>
<rect x="95" y="36" width="70" height="40" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="130" y="54" text-anchor="middle" fill="#fde68a" style="font-size: 9px">order_items</text>
<text x="130" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 8px">qty · price</text>
<rect x="182" y="20" width="70" height="28" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="217" y="39" text-anchor="middle" fill="#bae6fd" style="font-size: 10px">products</text>
<path d="M78 34 H95" stroke="#94a3b8" stroke-width="1.4" />
<path d="M165 56 H182" stroke="#94a3b8" stroke-width="1.4" />
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه الگوی رایج رابطه را با کلیک‌های جدا نشان دهید. یک‌به‌چند: یک مشتری چند سفارش دارد و ⁨Foreign Key⁩ روی سمت چند است. یک‌به‌یک: پروفایل کاربر با کلید خارجی یکتا به کاربر وصل می‌شود تا بیش از یک پروفایل ساخته نشود.

چندبه‌چند: سفارش و محصول مستقیم به هم وصل نمی‌شوند؛ جدول واسط ⁨order_items⁩ هر جفت را نگه می‌دارد و ویژگی‌هایی مثل ⁨quantity⁩ و در صورت نیاز ⁨unit_price⁩ را روی خود رابطه ذخیره می‌کند. کلید خارجی و جدول پیوند، زبان مدل‌سازی رابطه‌ای‌اند.

</div>
-->

---
layout: default
class: sc
section: Normalization
---

<div class="sc-kicker">Design</div>

# Normalization: Store Each Fact Once

<div class="sc-lead" style="font-size: 0.9rem">Reduce duplication while preserving relationships through keys.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="200" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="120" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">customers</text>
<text x="120" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">facts about people</text>
<rect x="20" y="110" width="200" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="140" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">products</text>
<text x="120" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">facts about catalog</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="280" y="65" width="200" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="380" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders</text>
<text x="380" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">customer_id · totals</text>
<path d="M220 55 H280" stroke="#5eead4" stroke-width="1.6" />
</g>
<g class="sc-in" style="--d:.18s">
<rect x="560" y="65" width="220" height="70" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="670" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">order_items</text>
<text x="670" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">order_id · product_id · qty</text>
<path d="M480 100 H560" stroke="#c4b5fd" stroke-width="1.6" />
<path d="M220 145 H380 145 V135" stroke="#7dd3fc" stroke-width="1.6" fill="none" />
<path d="M670 135 V190 H120 V180" stroke="#7dd3fc" stroke-width="1.6" fill="none" />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="240" y="200" width="440" height="36" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="460" y="223" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Orders refer to customer IDs — they do not copy customer details</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هدف ⁨Normalization⁩ این است که هر حقیقت را یک‌بار ذخیره کنید و روابط را با کلید حفظ کنید. جزئیات تکراری مشتری و محصول از برگهٔ تخت بیرون می‌آیند و به ⁨customers⁩، ⁨products⁩، ⁨orders⁩ و ⁨order_items⁩ می‌روند.

سفارش به‌جای کپی نام و آدرس، به ⁨customer_id⁩ ارجاع می‌دهد. اقلام سفارش هم محصول را با شناسه اشاره می‌کنند و تعداد را روی رابطه نگه می‌دارند. با کلیک جملهٔ کلیدی را برجسته کنید: ارجاع، نه کپی. این طراحی تکرار را کم می‌کند بدون اینکه ارتباط منطقی داده‌ها از بین برود.

</div>
-->

---
layout: default
class: sc
section: Normalization
---

<div class="sc-kicker">Anomalies · Forms</div>

# The Anomalies Normalization Prevents

<div class="sc-lead" style="font-size: 0.88rem">Spreadsheet pain has names — and normal forms summarize the cure.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Update</div>
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Update anomaly</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Change one fact in many places — some copies lag</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Insert</div>
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Insert anomaly</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Cannot store a fact without inventing unrelated data</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Delete</div>
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Delete anomaly</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Removing a row accidentally removes the only copy of another fact</div>
</div>
</div>

<div v-click class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">1NF</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">One value per column — not a list</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700">2NF</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Columns depend on the whole key</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">3NF</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Columns depend only on the key</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه ناهنجاری برگه را نام‌گذاری کنید. ⁨Update anomaly⁩: یک حقیقت در چند جا تکرار شده و بعضی کپی‌ها عقب می‌مانند. ⁨Insert anomaly⁩: نمی‌توانید یک حقیقت را بدون ساختن دادهٔ نامرتبط ذخیره کنید. ⁨Delete anomaly⁩: حذف یک ردیف تنها نسخهٔ حقیقت دیگری را هم می‌برد—مثل حذف آخرین سفارش و از دست رفتن مشتری.

با کلیک آخر خلاصهٔ فرم‌های نرمال را بگویید: ⁨1NF⁩ یک مقدار در هر ستون، نه فهرست؛ ⁨2NF⁩ و ⁨3NF⁩ وابستگی ستون‌ها به کل کلید و فقط به کلید. تأکید کنید این خلاصه راهنماست؛ ادعا نمی‌کنیم هر اسکیمای واقعی باید بی‌نقص نرمال باشد.

</div>
-->

---
layout: default
class: sc
section: SQL
---

<div class="sc-kicker">Query Language</div>

# SQL: Describe the Result You Want

<div class="sc-lead" style="font-size: 0.88rem">Declarative — you state the answer shape; the database chooses how.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem; align-items: start">
<pre class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; margin: 0; font-size: 0.72rem; line-height: 1.5; border-color: rgba(94,234,212,0.45); color:#99f6e4; overflow: hidden"><code class="sc-mono">SELECT c.name, o.total
FROM customers c
JOIN orders o
  ON o.customer_id = c.id
WHERE c.city = 'Pune'</code></pre>
<div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">You request</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Customer names and order totals for city Pune</div>
</div>
<div v-click class="sc-card mt-2" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Database decides</div>
<div class="sc-list mt-1" style="font-size: 0.72rem; gap: 0.15rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.72rem">Join order and method</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.72rem">Which indexes to use</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.72rem">How to filter and project</div>
</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨SQL⁩ اعلانی است: نتیجه را توصیف می‌کنید، نه الگوریتم را. این پرسش نام مشتری و جمع سفارش را برای شهر ⁨Pune⁩ می‌خواهد؛ جزئیات پیمایش جداول را نمی‌نویسد.

با کلیک تصمیم‌های موتور را نشان دهید: ترتیب و روش ⁨JOIN⁩، استفاده از ایندکس، و نحوهٔ فیلتر و تصویر ستون‌ها. قدرت بزرگ ⁨SQL⁩ این است که پرسش‌هایی را پشتیبانی می‌کند که هنگام طراحی اسکیما صریحاً پیش‌بینی نشده بودند—مادامی که روابط با کلید مدل شده باشند.

</div>
-->

---
layout: default
class: sc
section: SQL
---

<div class="sc-kicker">Joins</div>

# Joins Bring Related Rows Together

<div class="sc-lead" style="font-size: 0.88rem">Normalized storage works because joins reassemble related facts.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="200" height="120" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="120" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">customers</text>
<text x="120" y="78" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Alice</text>
<text x="120" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Bob</text>
<text x="120" y="122" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Carol</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="260" y="20" width="200" height="120" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="360" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders</text>
<text x="360" y="78" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Alice · 80</text>
<text x="360" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Bob · 40</text>
<text x="360" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Carol · none</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="520" y="16" width="180" height="100" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="610" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">INNER JOIN</text>
<text x="610" y="68" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Alice · matched</text>
<text x="610" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Bob · matched</text>
<text x="610" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Carol dropped</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="720" y="16" width="180" height="130" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="810" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">LEFT JOIN</text>
<text x="810" y="68" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Alice · matched</text>
<text x="810" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Bob · matched</text>
<text x="810" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 11px">Carol · NULL orders</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="200" y="175" width="520" height="40" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="200" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Large joins without helpful indexes can get expensive</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨JOIN⁩ ردیف‌های مرتبط را کنار هم می‌آورد و نرمال‌سازی را عملی می‌کند. آلیس و باب سفارش دارند؛ کارول ندارد.

با کلیک اول ⁨INNER JOIN⁩: فقط ردیف‌های منطبق؛ کارول حذف می‌شود. کلیک دوم ⁨LEFT JOIN⁩: ردیف سمت چپ حفظ می‌شود و ستون‌های سفارش برای کارول ⁨NULL⁩ می‌مانند. کلیک سوم هشدار هزینه: روی جداول بزرگ بدون ایندکس مناسب، ⁨JOIN⁩ می‌تواند گران شود. نرمال‌سازی بدون ⁨JOIN⁩ کاربردی نیست؛ ⁨JOIN⁩ هم بدون مراقبت از ایندکس می‌تواند گلوگاه شود.

</div>
-->

---
layout: default
class: sc
section: Execution
---

<div class="sc-kicker">Engine Pipeline</div>

# From SQL to Results

<div class="sc-lead" style="font-size: 0.88rem">Parse → plan → execute — investigate slow queries with the plan.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="130" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="85" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">SQL query</text>
<path d="M155 70 H195" stroke="#94a3b8" stroke-width="2" />
<rect x="200" y="40" width="110" height="60" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="255" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Parser</text>
<path d="M315 70 H355" stroke="#94a3b8" stroke-width="2" />
<rect x="360" y="30" width="200" height="80" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="460" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Planner / Optimizer</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">sizes · distributions · cost</text>
<path d="M565 70 H605" stroke="#94a3b8" stroke-width="2" />
<rect x="610" y="40" width="120" height="60" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="670" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Executor</text>
<path d="M735 70 H775" stroke="#94a3b8" stroke-width="2" />
<rect x="780" y="40" width="120" height="60" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="840" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Results</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Planner inputs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Table sizes, value distributions, cost estimates</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700"><span class="sc-mono">EXPLAIN</span> · <span class="sc-mono">EXPLAIN ANALYZE</span></div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Show the chosen plan — and measured runtime with analyze</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر اجرا را مرحله‌به‌مرحله بگویید. پرسش ⁨SQL⁩ وارد ⁨Parser⁩ می‌شود؛ سپس ⁨Planner⁩ یا ⁨Optimizer⁩ با اندازهٔ جداول، توزیع مقادیر و برآورد هزینه یک طرح می‌سازد؛ ⁨Executor⁩ طرح را اجرا می‌کند و نتیجه برمی‌گردد.

با کلیک ابزار مشاهده را معرفی کنید: ⁨EXPLAIN⁩ طرح انتخاب‌شده را نشان می‌دهد و ⁨EXPLAIN ANALYZE⁩ اجرای واقعی را هم اندازه می‌گیرد. وقتی پرسشی کند است، اول به طرح اجرا نگاه کنید—اغلب ریشهٔ مشکل همان‌جاست، نه در ظاهر متن ⁨SQL⁩.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">Access Paths</div>

# Indexes Trade Write Cost for Faster Lookup

<div class="sc-lead" style="font-size: 0.88rem">Most relational databases use B-Trees for indexes.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Table scan</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-2">
<rect x="10" y="20" width="50" height="36" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<rect x="70" y="20" width="50" height="36" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<rect x="130" y="20" width="50" height="36" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<rect x="190" y="20" width="50" height="36" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<rect x="250" y="20" width="50" height="36" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<text x="170" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">read many rows</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">B-Tree index</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-2">
<rect x="110" y="8" width="120" height="28" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="170" y="27" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">sorted keys</text>
<path d="M140 36 V52" stroke="#34d399" stroke-width="1.5" />
<path d="M200 36 V52" stroke="#34d399" stroke-width="1.5" />
<rect x="60" y="52" width="80" height="24" rx="5" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
<rect x="200" y="52" width="80" height="24" rx="5" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
<text x="170" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">pointers to matching rows</text>
</svg>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.8rem">
<div style="font-size: 0.78rem; color:#d5e0ee; text-align: center">Common targets: primary key · foreign key · filter columns — indexing every column is not a good default</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایندکس هزینهٔ نوشتن را با جست‌وجوی سریع‌تر مبادله می‌کند. اسکن جدول بسیاری از ردیف‌ها را می‌خواند؛ ایندکس مرتب با اشاره‌گر به ردیف‌های منطبق می‌رود. طبق منبع، بیشتر پایگاه‌های رابطه‌ای برای ایندکس از ⁨B-Tree⁩ استفاده می‌کنند.

با کلیک آخر اهداف رایج را بگویید: کلید اصلی، کلید خارجی، و ستون‌های فیلتر پرتکرار. ایندکس‌گذاری همهٔ ستون‌ها پیش‌فرض خوبی نیست؛ هر ایندکس فضای اضافه و هزینهٔ نگه‌داری هنگام درج و به‌روزرسانی دارد. ایندکس را جایی بگذارید که طرح اجرا واقعاً از آن سود می‌برد.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Unit of Work</div>

# A Transaction Makes Related Changes One Unit

<div class="sc-lead" style="font-size: 0.88rem">All changes succeed together — or none do.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="200" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">1 · Insert order</text>
<path d="M250 60 H300" stroke="#94a3b8" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.1s">
<rect x="310" y="30" width="220" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="420" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 · Insert order items</text>
<path d="M540 60 H590" stroke="#94a3b8" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.14s">
<rect x="600" y="30" width="220" height="60" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="710" y="65" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">3 · Reduce stock</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M710 95 V120" stroke="#94a3b8" stroke-width="1.6" />
<path d="M420 120 H710" stroke="#94a3b8" stroke-width="1.6" />
<path d="M420 120 V145" stroke="#34d399" stroke-width="1.6" />
<path d="M710 120 V145" stroke="#f87171" stroke-width="1.6" />
<rect x="310" y="150" width="220" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="420" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">COMMIT</text>
<rect x="600" y="150" width="220" height="50" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
<text x="710" y="180" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">ROLLBACK</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یک ⁨Transaction⁩ تغییرات مرتبط را یک واحد کار می‌کند. جریان ساخت سفارش را ببینید: درج سفارش، درج اقلام سفارش، کاهش موجودی. این سه قدم باید با هم معنا داشته باشند.

با کلیک دو شاخه را نشان دهید: ⁨COMMIT⁩ همه را دائمی می‌کند؛ ⁨ROLLBACK⁩ اگر وسط کار خطایی پیش بیاید همه را برمی‌گرداند تا نتیجهٔ ناقص نماند—مثلاً سفارش بدون کاهش موجودی، یا موجودی کم‌شده بدون سفارش. اتمی بودن ساخت سفارش همان چیزی است که یکپارچگی عملیاتی را نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: ACID
---

<div class="sc-kicker">Correctness</div>

# ACID: Correctness Under Failure and Concurrency

<div class="sc-lead" style="font-size: 0.88rem">Four properties — isolation strength depends on the selected level.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Atomicity</div>
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700; margin-top: 0.35rem">All or nothing</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Partial work is not left behind after failure</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Consistency</div>
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Rules stay true</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Constraints hold when the transaction ends</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">Isolation</div>
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Concurrent safety</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">How much one transaction sees of others — level-dependent</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.55rem">Durability</div>
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Committed means kept</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">After commit, data survives crashes</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چهار ویژگی ⁨ACID⁩ را جداگانه باز کنید. ⁨Atomicity⁩: یا همهٔ تغییرات می‌مانند یا هیچ‌کدام. ⁨Consistency⁩: در پایان تراکنش قیود و قواعد اعلام‌شده برقرارند. ⁨Isolation⁩: همزمانی را کنترل می‌کند، ولی میزان جداسازی به سطح ⁨Isolation⁩ انتخاب‌شده بستگی دارد—این را صریح بگویید تا تصور «همیشه کامل جدا» ایجاد نشود.

⁨Durability⁩: بعد از ⁨COMMIT⁩، داده باید از کرش جان سالم به در ببرد. با هم، این چهار ویژگی صحت را زیر شکست و همزمانی هدف می‌گیرند؛ جزئیات پیاده‌سازی سطح ایزوله و دوام را در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: ACID
---

<div class="sc-kicker">Isolation · Durability</div>

# Isolation and Durable Commit

<div class="sc-lead" style="font-size: 0.86rem">Stronger isolation prevents more anomalies — and can add waits or retries.</div>

<table class="sc-table mt-1" style="font-size: 0.68rem">
<thead>
<tr>
<th>Level</th>
<th>Trade-off</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fecaca">Read Uncommitted</td>
<td>Least waiting · may see uncommitted changes</td>
</tr>
<tr>
<td style="color:#fde68a">Read Committed</td>
<td>Sees only committed data · common default balance</td>
</tr>
<tr v-click>
<td style="color:#99f6e4">Repeatable Read</td>
<td>Stable reads within a transaction · more coordination</td>
</tr>
<tr v-click>
<td style="color:#a7f3d0">Serializable</td>
<td>Strongest correctness · more waits or retries</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.7rem">
<svg viewBox="0 0 880 70" class="sc-svg">
<rect x="10" y="12" width="160" height="46" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Append WAL</text>
<path d="M175 35 H205" stroke="#94a3b8" stroke-width="1.6" />
<rect x="210" y="12" width="160" height="46" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="290" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Ack COMMIT</text>
<path d="M375 35 H405" stroke="#94a3b8" stroke-width="1.6" />
<rect x="410" y="12" width="200" height="46" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="510" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Flush dirty pages later</text>
<path d="M615 35 H645" stroke="#94a3b8" stroke-width="1.6" />
<rect x="650" y="12" width="210" height="46" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="755" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Replay WAL after crash</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

جدول سطوح ⁨Isolation⁩ را از ضعیف به قوی بخوانید. ⁨Read Uncommitted⁩ کمترین انتظار را دارد ولی ممکن است تغییر هنوز ⁨Commit⁩نشده دیده شود. ⁨Read Committed⁩ فقط دادهٔ ⁨Commit⁩شده را می‌بیند و تعادل رایجی است. با کلیک‌ها ⁨Repeatable Read⁩ برای خواندن پایدارتر با هماهنگی بیشتر، و ⁨Serializable⁩ قوی‌ترین صحت با انتظار یا تلاش دوبارهٔ بیشتر را نشان دهید.

کلیک آخر چرخهٔ ⁨WAL⁩ است: اول لاگ ضدکرش را می‌نویسند، بعد ⁨COMMIT⁩ را تأیید می‌کنند، صفحات کثیف را بعداً می‌نویسند، و بعد از کرش از روی ⁨WAL⁩ بازپخش می‌کنند. ⁨WAL⁩ نقش دوام را بازی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Constraints
---

<div class="sc-kicker">Integrity Rules</div>

# Constraints Keep Invalid Data Out

<div class="sc-lead" style="font-size: 0.88rem">Rules inside the database protect data even when application code has a bug.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">NOT NULL</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Required fields</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Missing values rejected at write time</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">UNIQUE</div>
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Unique email</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">No duplicate business identifiers</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">CHECK</div>
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700; margin-top: 0.3rem">Positive price · nonnegative stock</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Domain rules enforced centrally</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">FOREIGN KEY</div>
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:700; margin-top: 0.3rem">Valid customer reference</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">No orphan orders</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

قیود، دادهٔ نامعتبر را بیرون نگه می‌دارند. ⁨NOT NULL⁩ فیلد اجباری را خالی نمی‌پذیرد. ⁨UNIQUE⁩ مثلاً ایمیل تکراری را رد می‌کند. ⁨CHECK⁩ قواعد دامنه مثل قیمت مثبت و موجودی نامنفی را اعمال می‌کند. ⁨FOREIGN KEY⁩ ارجاع معتبر به مشتری را تضمین می‌کند.

ایدهٔ آموزشی مهم: این قواعد داخل پایگاه‌اند، پس حتی اگر کد اپلیکیشن باگ داشته باشد، مسیر نوشتن مستقیم یا سرویس دیگر هم نمی‌تواند به‌سادگی دادهٔ شکسته بسازد. صحت را فقط به لایهٔ برنامه نسپارید.

</div>
-->

---
layout: default
class: sc
section: Denormalization
---

<div class="sc-kicker">Read Optimization</div>

# Denormalization: Faster Reads, More Write Work

<div class="sc-lead" style="font-size: 0.88rem">Duplicated summary data can cheapen frequent reads — if you keep copies in sync.</div>

<svg viewBox="0 0 920 180" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="280" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="180" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">reviews</text>
<text x="180" y="88" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">many rating rows</text>
<text x="180" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">insert / update often</text>
</g>
<path d="M340 90 H400" stroke="#f4c14a" stroke-width="2" />
<polygon points="400,85 412,90 400,95" fill="#f4c14a" />
<g class="sc-in" style="--d:.12s">
<rect x="430" y="30" width="340" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="600" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">products</text>
<text x="600" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">avg_rating</text>
<text x="600" y="114" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">review_count</text>
</g>
</svg>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(52,211,153,0.45); text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Start normalized; denormalize proven slow paths</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Denormalization⁩ عمداً تکرار می‌سازد تا خواندن پرتکرار ارزان‌تر شود. جدول ⁨reviews⁩ ردیف‌های زیاد دارد؛ برای هر بار نمایش محصول نمی‌خواهید میانگین را از صفر حساب کنید، پس ⁨products.avg_rating⁩ و ⁨products.review_count⁩ را به‌روز نگه می‌دارید.

هزینه: هر درج یا تغییر نظر باید کپی خلاصه را هم همگام کند. با کلیک قاعدهٔ عملی را بگویید: اول نرمال شروع کنید؛ مسیرهایی را که با اندازه‌گیری واقعاً کند شده‌اند غیرنرمال کنید، نه از روی حدس. تکرار بدون همگام‌سازی، باگ صحت می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Before Sharding</div>

# Scaling Before Sharding

<div class="sc-lead" style="font-size: 0.88rem">Grow one primary carefully — replicas and caches have freshness costs.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Vertical scaling</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Bigger machine</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Keeps the existing relational model intact</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">Read replicas</div>
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Scale reads</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Primary still owns writes · replica lag possible</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Caching</div>
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700; margin-top: 0.3rem">Hot reads off DB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Requires cache freshness management</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:600">Costs to plan for: replica lag · stale cache entries</div>
</div>
<!--
<div dir="rtl" lang="fa">

قبل از ⁨Sharding⁩ سه مسیر رایج را ببینید. مقیاس عمودی: ماشین قوی‌تر؛ مدل رابطه‌ای موجود حفظ می‌شود. ⁨Read Replica⁩: خواندن را پخش می‌کند ولی نوشتن همچنان روی ⁨Primary⁩ است و ممکن است تأخیر کپی یا ⁨Replica Lag⁩ داشته باشید.

⁨Caching⁩ خواندن‌های داغ را از پایگاه برمی‌دارد، ولی تازگی کش را باید مدیریت کنید. با کلیک آخر هزینه‌ها را جمع کنید: تأخیر رپلیکا و ورودی کهنهٔ کش. این‌ها محدودیت نیستند که پنهان شوند؛ بخشی از طراحی مقیاس روی یک ⁨Primary⁩اند.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Data Distribution</div>

# Partitioning vs. Sharding

<div class="sc-lead" style="font-size: 0.86rem">Split a large table on one server — or distribute across independent servers.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.55rem">Partitioning</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="20" y="10" width="320" height="30" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<text x="180" y="30" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">one server · one large table</text>
<rect x="20" y="55" width="90" height="40" rx="7" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="65" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 10px">2024</text>
<rect x="130" y="55" width="90" height="40" rx="7" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="175" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 10px">2025</text>
<rect x="240" y="55" width="90" height="40" rx="7" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="285" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 10px">2026</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Sharding</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="120" y="8" width="120" height="28" rx="7" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<text x="180" y="27" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">routing layer</text>
<path d="M100 50 V70" stroke="#94a3b8" stroke-width="1.4" />
<path d="M180 36 V70" stroke="#94a3b8" stroke-width="1.4" />
<path d="M260 50 V70" stroke="#94a3b8" stroke-width="1.4" />
<path d="M100 50 H260" stroke="#94a3b8" stroke-width="1.4" />
<rect x="20" y="70" width="90" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="65" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">shard A</text>
<rect x="135" y="70" width="90" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="180" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">shard B</text>
<rect x="250" y="70" width="90" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="295" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">shard C</text>
</svg>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:600">Cross-shard joins and transactions add complexity · choose a shard key that balances load and keeps related query data together</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفاوت ⁨Partitioning⁩ و ⁨Sharding⁩ را روشن کنید. پارتیشن‌بندی: هنوز یک سرور، یک جدول بزرگ که مثلاً بر اساس تاریخ به تکه‌ها تقسیم می‌شود تا مدیریت و گاهی پرسش بازه‌ای ساده‌تر شود. ⁨Sharding⁩: لایهٔ مسیریابی مشتریان را روی سرورهای مستقل پخش می‌کند.

با کلیک آخر پیچیدگی را بگویید: ⁨JOIN⁩ و تراکنش بین‌شارد سخت‌تر می‌شود. یک ⁨Shard Key⁩ خوب بار را پخش می‌کند و داده‌ای را که معمولاً با هم پرس‌وجو می‌شود کنار هم نگه می‌دارد. پارتیشن‌بندی توزیع بین سرورها نیست؛ ⁨Sharding⁩ هست.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Trade-offs</div>

# Choose a Scaling Strategy by Its Trade-Off

<div class="sc-lead" style="font-size: 0.84rem">Match the bottleneck — each option buys capacity with new complexity.</div>

<table class="sc-table mt-1" style="font-size: 0.58rem">
<thead>
<tr>
<th style="width:18%">Strategy</th>
<th style="width:42%">Helps</th>
<th style="width:40%">Cost</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a">Vertical scaling</td>
<td>Overall capacity on one primary</td>
<td>Hardware limits · single machine ceiling</td>
</tr>
<tr>
<td style="color:#99f6e4">Read replicas</td>
<td>Read throughput</td>
<td>Replica lag · writes still on primary</td>
</tr>
<tr>
<td style="color:#bae6fd">Caching</td>
<td>Hot read paths</td>
<td>Freshness / invalidation work</td>
</tr>
<tr v-click>
<td style="color:#e9d5ff">Partitioning</td>
<td>Very large tables on one server</td>
<td>Partition design and maintenance</td>
</tr>
<tr v-click>
<td style="color:#fecaca">Sharding</td>
<td>Write scale across servers</td>
<td>Cross-shard joins / transactions</td>
</tr>
<tr v-click>
<td style="color:#a7f3d0">Distributed SQL</td>
<td>SQL + multi-server scale</td>
<td>Operational and consistency complexity</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.74rem; color:#d5e0ee">Distributed SQL examples: Google Spanner · CockroachDB · YugabyteDB</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول را به‌عنوان راهنمای ⁨Trade-off⁩ بخوانید. مقیاس عمودی ظرفیت کلی روی یک ⁨Primary⁩ را بالا می‌برد تا سقف سخت‌افزار. رپلیکا خواندن را مقیاس می‌دهد نه نوشتن ⁨Primary⁩ را. کش مسیرهای خواندن داغ را سبک می‌کند ولی تازگی می‌خواهد.

با کلیک‌ها پارتیشن برای جدول خیلی بزرگ روی یک سرور، ⁨Sharding⁩ برای مقیاس نوشتن بین سرورها با هزینهٔ ⁨JOIN⁩ و تراکنش بین‌شارد، و ⁨Distributed SQL⁩ برای ⁨SQL⁩ روی چند سرور با پیچیدگی عملیاتی و سازگاری را اضافه کنید. مثال‌های منبع: ⁨Google Spanner⁩، ⁨CockroachDB⁩، ⁨YugabyteDB⁩. استراتژی را با گلوگاه واقعی انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision</div>

# A Strong Default for Structured, Related Data

<div class="sc-lead" style="font-size: 0.88rem">Relational fits many cores — and can coexist with caches and search indexes.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.55rem">Strong fit</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.18rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Payments · orders · bookings</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Inventory and integrity rules</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Varied queries and reports</div>
</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Often look elsewhere</div>
<div class="sc-list cons mt-2" style="font-size: 0.74rem; gap: 0.18rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Very high distributed write volume</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Constantly changing structure</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Specialized search needs</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(125,211,252,0.45); text-align: center">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">Not mutually exclusive — pair a relational primary with caches and search when needed</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای دادهٔ ساخت‌یافته و مرتبط، پایگاه رابطه‌ای نقطهٔ شروع قوی است: پرداخت، سفارش، رزرو، موجودی، پرسش‌های متنوع و گزارش. این‌ها جایی‌اند که تراکنش، رابطه و قید ارزش دارند.

با کلیک اول بارهایی را بگویید که اغلب جای دیگری می‌درخشند: نوشتن توزیع‌شدهٔ خیلی بالا، ساختاری که مدام عوض می‌شود، و نیاز جستجوی تخصصی. کلیک دوم تأکید هم‌زیستی است: رابطه‌ای و سیستم تخصصی مانعةالجمع نیستند؛ می‌توانید ⁨Primary⁩ رابطه‌ای را کنار کش و ایندکس جستجو نگه دارید. معیار تصمیم بار کاری است، نه تعصب به یک دسته.

</div>
-->

---
layout: default
class: sc
section: Landscape
---

<div class="sc-kicker">Ecosystem</div>

# Relational Databases in Practice

<div class="sc-lead" style="font-size: 0.86rem">Pick a system your team can operate — familiarity matters.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.65rem; text-align: center">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800">PostgreSQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Feature-rich open source default</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.65rem; text-align: center">
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800">MySQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Widely deployed for web apps</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.65rem; text-align: center">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:800">SQL Server</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Strong fit in Microsoft stacks</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.65rem; text-align: center">
<div style="font-size: 0.88rem; color:#e9d5ff; font-weight:800">Oracle</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Enterprise relational platform</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.65rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800">SQLite</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Embedded · local · zero server</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:800; text-align: center">Managed services</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem; text-align: center">Amazon RDS &amp; Aurora · Google Cloud SQL · Azure SQL Database</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

نقشهٔ عملی محصولات را کوتاه بگویید. ⁨PostgreSQL⁩ پیش‌فرض متن‌باز پرقابلیت؛ ⁨MySQL⁩ استقرار گسترده در وب؛ ⁨SQL Server⁩ در اکوسیستم مایکروسافت؛ ⁨Oracle⁩ پلتفرم سازمانی؛ ⁨SQLite⁩ توکار بدون سرور جدا.

با کلیک سرویس‌های مدیریت‌شدهٔ منبع را نام ببرید: ⁨Amazon RDS⁩ و ⁨Aurora⁩، ⁨Google Cloud SQL⁩، ⁨Azure SQL Database⁩. انتخاب فقط فهرست ویژگی نیست؛ آشنایی تیم و توان عملیاتی—پشتیبان، ارتقا، پایش—بخشی از تصمیم معماری است. موتوری که تیم بلداست اغلب از موتوری «روی کاغذ قوی‌تر» قابل‌اعتمادتر اجرا می‌شود.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Mental Model</div>

# The Relational Database Mental Model

<div class="sc-lead" style="font-size: 0.86rem">From facts in tables to scale choices — one coherent loop.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.35rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">1 · Model facts in tables</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700">2 · Link rows with keys</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">3 · Normalize to reduce anomalies</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">4 · Join with SQL when needed</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">5 · Indexes · transactions · constraints</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.4rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">6 · Scale: replicas · cache · partition · shard</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700">For most applications, a relational database is a sensible default.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل ذهنی فصل را یک حلقه جمع کنید: حقایق را در جدول مدل کنید، ردیف‌ها را با کلید وصل کنید، با ⁨Normalization⁩ ناهنجاری را کم کنید، وقتی لازم است با ⁨SQL⁩ و ⁨JOIN⁩ دوباره سر هم کنید، با ایندکس و تراکنش و قید عملکرد و صحت را بسازید، و با رپلیکا، کش، پارتیشن یا ⁨Sharding⁩ مقیاس دهید.

جملهٔ پایانی را آرام بخوانید: برای بیشتر اپلیکیشن‌ها پایگاه رابطه‌ای پیش‌فرض معقول است—به‌ویژه وقتی داده ساخت‌یافته و مرتبط است و صحت مهم است. از اینجا می‌توانید آگاهانه تخصص اضافه کنید، نه از روی عادت. ممنون که تا پایان همراه بودید.

</div>
-->
