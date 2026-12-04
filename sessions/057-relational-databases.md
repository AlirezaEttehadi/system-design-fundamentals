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
<svg viewBox="0 0 500 300" class="sc-svg">
<defs>
<marker id="cov-t" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
<marker id="cov-b" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#7dd3fc"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="16" y="18" width="130" height="64" rx="11" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="81" y="44" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">customers</text>
<text x="81" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">id · PK</text>
<rect x="185" y="18" width="130" height="64" rx="11" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="250" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">orders</text>
<text x="250" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">customer_id</text>
<rect x="354" y="18" width="130" height="64" rx="11" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="419" y="44" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">products</text>
<text x="419" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">id · PK</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M146 50 H185" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-t)"/>
<path d="M250 82 V108" stroke="#c4b5fd" stroke-width="2"/>
<rect x="175" y="108" width="150" height="50" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="1.8"/>
<text x="250" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">order_items</text>
<text x="250" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:10px" class="sc-mono">qty · unit_price</text>
<path d="M325 133 H419 V82" stroke="#7dd3fc" stroke-width="2" fill="none" marker-end="url(#cov-b)"/>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="50" y="182" width="400" height="38" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="250" y="206" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">SQL joins related rows at query time</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="70" y="240" width="150" height="40" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="145" y="265" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">COMMIT</text>
<rect x="280" y="240" width="150" height="40" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171"/>
<text x="355" y="265" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">ROLLBACK</text>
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

<svg viewBox="0 0 920 168" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="8" width="880" height="152" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="40" y="34" fill="#fde68a" style="font-size:13px" font-weight="800">orders spreadsheet</text>
<!-- header -->
<rect x="40" y="48" width="70" height="28" rx="5" fill="rgba(42,63,92,0.95)" stroke="#5b7394"/>
<text x="75" y="67" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">order</text>
<rect x="118" y="48" width="120" height="28" rx="5" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="178" y="67" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">customer_name</text>
<rect x="246" y="48" width="100" height="28" rx="5" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="296" y="67" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">email</text>
<rect x="354" y="48" width="110" height="28" rx="5" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="409" y="67" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">address</text>
<rect x="472" y="48" width="100" height="28" rx="5" fill="rgba(42,63,92,0.95)" stroke="#5b7394"/>
<text x="522" y="67" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">product</text>
<rect x="580" y="48" width="60" height="28" rx="5" fill="rgba(42,63,92,0.95)" stroke="#5b7394"/>
<text x="610" y="67" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">qty</text>
<rect x="648" y="48" width="70" height="28" rx="5" fill="rgba(42,63,92,0.95)" stroke="#5b7394"/>
<text x="683" y="67" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">total</text>
<!-- row 1 -->
<rect x="40" y="84" width="70" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="75" y="102" text-anchor="middle" fill="#d5e0ee" style="font-size:11px" class="sc-mono">101</text>
<rect x="118" y="84" width="120" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="178" y="102" text-anchor="middle" fill="#fecaca" style="font-size:11px">Alice</text>
<rect x="246" y="84" width="100" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="296" y="102" text-anchor="middle" fill="#fecaca" style="font-size:11px">a@…</text>
<rect x="354" y="84" width="110" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="409" y="102" text-anchor="middle" fill="#fecaca" style="font-size:11px">Pune…</text>
<rect x="472" y="84" width="100" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="522" y="102" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">Shoes</text>
<rect x="580" y="84" width="60" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="610" y="102" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">1</text>
<rect x="648" y="84" width="70" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="683" y="102" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">80</text>
<!-- row 2 -->
<rect x="40" y="118" width="70" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="75" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size:11px" class="sc-mono">102</text>
<rect x="118" y="118" width="120" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="178" y="136" text-anchor="middle" fill="#fecaca" style="font-size:11px">Alice</text>
<rect x="246" y="118" width="100" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="296" y="136" text-anchor="middle" fill="#fecaca" style="font-size:11px">a@…</text>
<rect x="354" y="118" width="110" height="26" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="409" y="136" text-anchor="middle" fill="#fecaca" style="font-size:11px">Pune…</text>
<rect x="472" y="118" width="100" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="522" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">Bag</text>
<rect x="580" y="118" width="60" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="610" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">2</text>
<rect x="648" y="118" width="70" height="26" rx="4" fill="rgba(16,27,43,0.9)"/>
<text x="683" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size:11px">40</text>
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

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<defs>
<marker id="rm-arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#94a3b8"/></marker>
<marker id="rm-t" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="24" y="50" width="200" height="140" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8"/>
<text x="124" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">One spreadsheet</text>
<text x="124" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">customers + products</text>
<text x="124" y="144" text-anchor="middle" fill="#93a6bd" style="font-size:12px">+ orders mixed</text>
</g>
<path d="M224 120 H290" stroke="#94a3b8" stroke-width="2.2" marker-end="url(#rm-arr)"/>
<g v-click class="sc-in" style="--d:.08s">
<rect x="310" y="24" width="180" height="72" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="400" y="54" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">customers</text>
<text x="400" y="76" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · PK</text>
<rect x="310" y="154" width="180" height="72" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="400" y="184" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">products</text>
<text x="400" y="206" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · PK</text>
<rect x="560" y="89" width="180" height="72" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="650" y="119" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">orders</text>
<text x="650" y="141" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">customer_id · FK</text>
<path d="M490 60 H560" stroke="#5eead4" stroke-width="2" marker-end="url(#rm-t)"/>
<path d="M490 190 H650 V161" stroke="#7dd3fc" stroke-width="2" fill="none"/>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="770" y="96" width="130" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8"/>
<text x="835" y="121" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Linked by keys</text>
<text x="835" y="141" text-anchor="middle" fill="#93a6bd" style="font-size:11px">not file pointers</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مدل رابطه‌ای را با پیشنهاد ⁨Edgar Codd⁩ در سال ۱۹۷۰ معرفی کنید: به‌جای فکر کردن به پیوندهای سطح‌پایین ذخیره‌سازی، توسعه‌دهنده در جدول و رابطه فکر می‌کند.

سمت چپ یک صفحهٔ مختلط است. با کلیک اول همان داده به جداول ⁨customers⁩، ⁨products⁩ و ⁨orders⁩ شکسته می‌شود و پیکان‌های کلید ظاهر می‌شوند. کلیک دوم تأکید می‌کند پیوند منطقی با کلید است، نه اشاره‌گر فیزیکی فایل.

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
<svg viewBox="0 0 440 230" class="sc-svg">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="12" width="400" height="200" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="220" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">customers · table</text>
<rect x="40" y="56" width="360" height="30" rx="6" fill="rgba(42,63,92,0.95)" stroke="#5b7394"/>
<text x="70" y="76" fill="#f4c14a" style="font-size:11px" font-weight="700">id</text>
<text x="140" y="76" fill="#93a6bd" style="font-size:11px" font-weight="700">name</text>
<text x="240" y="76" fill="#93a6bd" style="font-size:11px" font-weight="700">email</text>
<text x="330" y="76" fill="#93a6bd" style="font-size:11px" font-weight="700">created_at</text>
<text x="220" y="52" text-anchor="middle" fill="#64748b" style="font-size:10px">↑ columns · typed fields</text>
<rect x="40" y="96" width="360" height="28" rx="5" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="70" y="115" fill="#d5e0ee" style="font-size:11px" class="sc-mono">1</text>
<text x="140" y="115" fill="#d5e0ee" style="font-size:11px">Alice</text>
<text x="240" y="115" fill="#d5e0ee" style="font-size:11px">a@…</text>
<text x="330" y="115" fill="#93a6bd" style="font-size:10px" class="sc-mono">2026-01-02</text>
<rect x="40" y="132" width="360" height="28" rx="5" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="70" y="151" fill="#d5e0ee" style="font-size:11px" class="sc-mono">2</text>
<text x="140" y="151" fill="#d5e0ee" style="font-size:11px">Bob</text>
<text x="240" y="151" fill="#d5e0ee" style="font-size:11px">b@…</text>
<text x="330" y="151" fill="#93a6bd" style="font-size:10px" class="sc-mono">2026-01-05</text>
<path d="M28 110 H38" stroke="#5eead4" stroke-width="2"/>
<path d="M28 146 H38" stroke="#5eead4" stroke-width="2"/>
<text x="220" y="192" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">each horizontal band = one row / record</text>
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

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<defs>
<marker id="fk-ok" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#34d399"/></marker>
<marker id="fk-bad" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#f87171"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="40" y="50" width="240" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="160" y="88" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">customers</text>
<text x="160" y="116" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" class="sc-mono">id = 1 · Alice</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M280 80 H340" stroke="#34d399" stroke-width="2.2" marker-end="url(#fk-ok)"/>
<rect x="350" y="52" width="250" height="56" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8"/>
<text x="475" y="76" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">order · customer_id = 1</text>
<text x="475" y="96" text-anchor="middle" fill="#93a6bd" style="font-size:11px">valid reference · accepted</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M280 130 H340" stroke="#f87171" stroke-width="2.2" stroke-dasharray="5 4" marker-end="url(#fk-bad)"/>
<rect x="350" y="112" width="250" height="56" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.8"/>
<text x="475" y="136" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">order · customer_id = 99</text>
<text x="475" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no such customer · rejected</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="640" y="52" width="250" height="116" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.8"/>
<text x="765" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Referential actions</text>
<text x="765" y="108" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">RESTRICT / NO ACTION</text>
<text x="765" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">CASCADE · SET NULL</text>
<text x="765" y="152" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">SET DEFAULT</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#d5e0ee">Foreign keys protect referential integrity — delete behavior is a business rule</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Foreign Key⁩ جدول‌ها را وصل می‌کند: ⁨orders.customer_id⁩ باید به ⁨customers.id⁩ موجود اشاره کند. اول جدول مشتری را ببینید.

با کلیک اول مسیر سبز را نشان دهید: ⁨customer_id = 1⁩ معتبر است و پذیرفته می‌شود. کلیک دوم مسیر قرمز خط‌چین: ⁨customer_id = 99⁩ چون مشتری وجود ندارد رد می‌شود تا رکورد یتیم ساخته نشود. کلیک سوم اقدامات ارجاعی: ⁨RESTRICT⁩ یا ⁨NO ACTION⁩ مانع حذف والد می‌شود؛ ⁨CASCADE⁩ فرزندان را هم پاک یا به‌روز می‌کند؛ ⁨SET NULL⁩ و ⁨SET DEFAULT⁩ ارجاع را خالی یا پیش‌فرض می‌کنند. انتخاب این رفتار یک قاعدهٔ کسب‌وکار است.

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
<svg viewBox="0 0 280 130" class="sc-svg mt-1">
<rect x="12" y="46" width="90" height="36" rx="8" fill="rgba(244,193,74,0.15)" stroke="#f4c14a"/>
<text x="57" y="69" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">customer</text>
<path d="M102 64 H128" stroke="#5eead4" stroke-width="1.8"/>
<path d="M128 22 V106" stroke="#5eead4" stroke-width="1.8"/>
<path d="M128 22 H148" stroke="#5eead4" stroke-width="1.8"/>
<path d="M128 64 H148" stroke="#5eead4" stroke-width="1.8"/>
<path d="M128 106 H148" stroke="#5eead4" stroke-width="1.8"/>
<rect x="148" y="8" width="110" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="203" y="27" text-anchor="middle" fill="#99f6e4" style="font-size:11px">order</text>
<rect x="148" y="50" width="110" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="203" y="69" text-anchor="middle" fill="#99f6e4" style="font-size:11px">order</text>
<rect x="148" y="92" width="110" height="28" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="203" y="111" text-anchor="middle" fill="#99f6e4" style="font-size:11px">order</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem">
<div class="sc-chip teal" style="font-size: 0.52rem">One-to-one</div>
<svg viewBox="0 0 280 130" class="sc-svg mt-1">
<rect x="20" y="46" width="90" height="36" rx="8" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc"/>
<text x="65" y="69" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">user</text>
<path d="M110 64 H148" stroke="#c4b5fd" stroke-width="1.8"/>
<rect x="148" y="40" width="110" height="48" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="203" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">profile</text>
<text x="203" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:10px">unique FK</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(52,211,153,0.5); color:#a7f3d0">Many-to-many</div>
<svg viewBox="0 0 280 130" class="sc-svg mt-1">
<rect x="8" y="18" width="78" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="47" y="39" text-anchor="middle" fill="#99f6e4" style="font-size:11px">orders</text>
<path d="M86 34 H108" stroke="#f4c14a" stroke-width="1.8"/>
<rect x="108" y="42" width="64" height="46" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="140" y="62" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">order_items</text>
<text x="140" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:9px">qty · price</text>
<path d="M172 65 H194" stroke="#7dd3fc" stroke-width="1.8"/>
<rect x="194" y="18" width="78" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="233" y="39" text-anchor="middle" fill="#bae6fd" style="font-size:11px">products</text>
<path d="M47 50 V88 H140" stroke="#5eead4" stroke-width="1.5" fill="none" stroke-dasharray="4 3"/>
<path d="M233 50 V88 H140" stroke="#7dd3fc" stroke-width="1.5" fill="none" stroke-dasharray="4 3"/>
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
<defs>
<marker id="nf-t" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
<marker id="nf-p" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#7dd3fc"/></marker>
<marker id="nf-j" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#c4b5fd"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="40" y="28" width="190" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="135" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">customers</text>
<text x="135" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">facts about people</text>
<rect x="40" y="140" width="190" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="135" y="170" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">products</text>
<text x="135" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:11px">facts about catalog</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M230 63 H300" stroke="#5eead4" stroke-width="2" marker-end="url(#nf-t)"/>
<rect x="300" y="28" width="210" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="405" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">orders</text>
<text x="405" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">customer_id · totals</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M510 63 H580" stroke="#c4b5fd" stroke-width="2" marker-end="url(#nf-j)"/>
<rect x="580" y="28" width="240" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="1.8"/>
<text x="700" y="58" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">order_items</text>
<text x="700" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">order_id · product_id · qty</text>
<path d="M230 175 H700 V98" stroke="#7dd3fc" stroke-width="2" fill="none" marker-end="url(#nf-p)"/>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="190" y="210" width="540" height="32" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="460" y="231" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Orders refer to customer IDs — they do not copy customer details</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هدف ⁨Normalization⁩ این است که هر حقیقت را یک‌بار ذخیره کنید و روابط را با کلید حفظ کنید. ابتدا ⁨customers⁩ و ⁨products⁩ را به‌عنوان حقایق پایه نشان دهید.

با کلیک اول ⁨orders⁩ را با پیکان از مشتری اضافه کنید—ارجاع با ⁨customer_id⁩، نه کپی جزئیات. کلیک دوم ⁨order_items⁩ و پیوند به محصول را بیاورید. کلیک سوم جملهٔ کلیدی را برجسته کنید: سفارش به شناسهٔ مشتری ارجاع می‌دهد و جزئیات مشتری را کپی نمی‌کند. این طراحی تکرار را کم می‌کند بدون اینکه ارتباط منطقی داده‌ها از بین برود.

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

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="16" width="200" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="120" y="42" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">customers</text>
<rect x="40" y="56" width="160" height="24" rx="5" fill="rgba(21,35,56,0.9)"/>
<text x="120" y="73" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Alice</text>
<rect x="40" y="88" width="160" height="24" rx="5" fill="rgba(21,35,56,0.9)"/>
<text x="120" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Bob</text>
<rect x="40" y="120" width="160" height="24" rx="5" fill="rgba(21,35,56,0.9)"/>
<text x="120" y="137" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Carol</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="260" y="16" width="200" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8"/>
<text x="360" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">orders</text>
<rect x="280" y="56" width="160" height="24" rx="5" fill="rgba(21,35,56,0.9)"/>
<text x="360" y="73" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Alice · 80</text>
<rect x="280" y="88" width="160" height="24" rx="5" fill="rgba(21,35,56,0.9)"/>
<text x="360" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Bob · 40</text>
<rect x="280" y="120" width="160" height="24" rx="5" fill="rgba(148,163,184,0.08)" stroke="#64748b" stroke-dasharray="4 3"/>
<text x="360" y="137" text-anchor="middle" fill="#64748b" style="font-size:12px">Carol · none</text>
<!-- match lines -->
<path d="M200 68 H280" stroke="#34d399" stroke-width="1.6"/>
<path d="M200 100 H280" stroke="#34d399" stroke-width="1.6"/>
<path d="M200 132 H280" stroke="#f87171" stroke-width="1.6" stroke-dasharray="4 3"/>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="500" y="16" width="190" height="140" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8"/>
<text x="595" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">INNER JOIN</text>
<text x="595" y="72" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Alice · matched</text>
<text x="595" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Bob · matched</text>
<text x="595" y="128" text-anchor="middle" fill="#64748b" style="font-size:12px">Carol dropped</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="710" y="16" width="190" height="140" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="805" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">LEFT JOIN</text>
<text x="805" y="72" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Alice · matched</text>
<text x="805" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Bob · matched</text>
<text x="805" y="128" text-anchor="middle" fill="#fecaca" style="font-size:12px">Carol · NULL</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="160" y="180" width="600" height="42" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="460" y="206" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Large joins without helpful indexes can get expensive</text>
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

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<defs>
<marker id="pipe" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#94a3b8"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="16" y="48" width="130" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="81" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">SQL query</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<path d="M146 76 H176" stroke="#94a3b8" stroke-width="2" marker-end="url(#pipe)"/>
<rect x="176" y="48" width="110" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="231" y="82" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Parser</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M286 76 H316" stroke="#94a3b8" stroke-width="2" marker-end="url(#pipe)"/>
<rect x="316" y="36" width="220" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="426" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Planner / Optimizer</text>
<text x="426" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sizes · distributions · cost</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M536 76 H566" stroke="#94a3b8" stroke-width="2" marker-end="url(#pipe)"/>
<rect x="566" y="48" width="130" height="56" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="1.8"/>
<text x="631" y="82" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Executor</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M696 76 H726" stroke="#94a3b8" stroke-width="2" marker-end="url(#pipe)"/>
<rect x="726" y="48" width="130" height="56" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8"/>
<text x="791" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Results</text>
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

مسیر اجرا را با کلیک‌های زنجیره‌ای بسازید. اول فقط پرسش ⁨SQL⁩ را ببینید. کلیک بعد ⁨Parser⁩؛ بعد ⁨Planner / Optimizer⁩ با ورودی‌های اندازه، توزیع و هزینه؛ بعد ⁨Executor⁩؛ بعد ⁨Results⁩. هر مرحله با پیکان به بعدی وصل می‌شود تا خط لوله واضح بماند.

در کارت پایین ورودی‌های ⁨Planner⁩ را بگویید. با کلیک آخر ابزار مشاهده را معرفی کنید: ⁨EXPLAIN⁩ طرح انتخاب‌شده را نشان می‌دهد و ⁨EXPLAIN ANALYZE⁩ اجرای واقعی را هم اندازه می‌گیرد. وقتی پرسشی کند است، اول به طرح اجرا نگاه کنید.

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
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<path d="M20 40 H340" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4"/>
<rect x="20" y="28" width="52" height="36" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<rect x="88" y="28" width="52" height="36" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<rect x="156" y="28" width="52" height="36" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<rect x="224" y="28" width="52" height="36" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<rect x="292" y="28" width="52" height="36" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<text x="180" y="90" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">scan every row left → right</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">B-Tree index</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="120" y="8" width="120" height="28" rx="7" fill="rgba(52,211,153,0.2)" stroke="#34d399"/>
<text x="180" y="27" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">sorted keys</text>
<path d="M150 36 V52" stroke="#34d399" stroke-width="1.8"/>
<path d="M210 36 V52" stroke="#34d399" stroke-width="1.8"/>
<rect x="70" y="52" width="90" height="26" rx="6" fill="rgba(94,234,212,0.15)" stroke="#5eead4"/>
<text x="115" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px">keys…</text>
<rect x="200" y="52" width="90" height="26" rx="6" fill="rgba(94,234,212,0.15)" stroke="#5eead4"/>
<text x="245" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px">keys…</text>
<path d="M115 78 V92" stroke="#7dd3fc" stroke-width="1.5"/>
<path d="M245 78 V92" stroke="#7dd3fc" stroke-width="1.5"/>
<text x="180" y="104" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">pointers → matching rows</text>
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
<defs>
<marker id="tx-arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#94a3b8"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="40" y="28" width="200" height="58" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="140" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1 · Insert order</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M240 57 H290" stroke="#94a3b8" stroke-width="2" marker-end="url(#tx-arr)"/>
<rect x="290" y="28" width="220" height="58" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="400" y="63" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Insert order items</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M510 57 H560" stroke="#94a3b8" stroke-width="2" marker-end="url(#tx-arr)"/>
<rect x="560" y="28" width="220" height="58" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="1.8"/>
<text x="670" y="63" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">3 · Reduce stock</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M670 86 V118" stroke="#94a3b8" stroke-width="1.8"/>
<path d="M400 118 H670" stroke="#94a3b8" stroke-width="1.8"/>
<path d="M400 118 V148" stroke="#34d399" stroke-width="2"/>
<path d="M670 118 V148" stroke="#f87171" stroke-width="2"/>
<rect x="290" y="148" width="220" height="52" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8"/>
<text x="400" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">COMMIT</text>
<rect x="560" y="148" width="220" height="52" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="1.8"/>
<text x="670" y="180" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">ROLLBACK</text>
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
<svg viewBox="0 0 880 72" class="sc-svg">
<defs>
<marker id="wal-arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#94a3b8"/></marker>
</defs>
<rect x="8" y="14" width="160" height="44" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="88" y="41" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Append WAL</text>
<path d="M168 36 H198" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#wal-arr)"/>
<rect x="198" y="14" width="160" height="44" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="278" y="41" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Ack COMMIT</text>
<path d="M358 36 H388" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#wal-arr)"/>
<rect x="388" y="14" width="200" height="44" rx="9" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="488" y="41" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Flush dirty pages later</text>
<path d="M588 36 H618" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#wal-arr)"/>
<rect x="618" y="14" width="240" height="44" rx="9" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="738" y="41" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Replay WAL after crash</text>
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

<svg viewBox="0 0 920 190" class="sc-svg mt-1">
<defs>
<marker id="dn-arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#f4c14a"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="60" y="30" width="280" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8"/>
<text x="200" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">reviews</text>
<text x="200" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">many rating rows</text>
<text x="200" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">insert / update often</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M340 90 H420" stroke="#f4c14a" stroke-width="2.4" marker-end="url(#dn-arr)"/>
<text x="380" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">sync</text>
<rect x="430" y="30" width="340" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="600" y="68" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">products</text>
<text x="600" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" class="sc-mono">avg_rating</text>
<text x="600" y="124" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" class="sc-mono">review_count</text>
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
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.52rem">Vertical scaling</div>
<svg viewBox="0 0 260 88" class="sc-svg mt-2">
<rect x="70" y="18" width="120" height="52" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="130" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Primary</text>
<text x="130" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">CPU · RAM ↑</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.68rem">Keeps the existing relational model intact</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.52rem">Read replicas</div>
<svg viewBox="0 0 260 88" class="sc-svg mt-2">
<rect x="90" y="4" width="80" height="28" rx="7" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="130" y="23" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Primary</text>
<path d="M100 32 V44 H50 V52" stroke="#5eead4" stroke-width="1.5" fill="none"/>
<path d="M160 32 V44 H210 V52" stroke="#5eead4" stroke-width="1.5" fill="none"/>
<path d="M130 32 V52" stroke="#5eead4" stroke-width="1.5"/>
<rect x="20" y="52" width="60" height="26" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="50" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:10px">R1</text>
<rect x="100" y="52" width="60" height="26" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="130" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:10px">R2</text>
<rect x="180" y="52" width="60" height="26" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="210" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:10px">R3</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.68rem">Writes stay on primary · replica lag possible</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Caching</div>
<svg viewBox="0 0 260 88" class="sc-svg mt-2">
<rect x="20" y="28" width="70" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="55" y="51" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">App</text>
<path d="M90 46 H118" stroke="#94a3b8" stroke-width="1.6"/>
<rect x="118" y="16" width="70" height="28" rx="7" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="153" y="35" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Cache</text>
<path d="M153 44 V56 H188" stroke="#f4c14a" stroke-width="1.5" fill="none"/>
<rect x="188" y="44" width="60" height="28" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="218" y="63" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">DB</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.68rem">Requires cache freshness management</div>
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
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="40" y="8" width="280" height="32" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.6"/>
<text x="180" y="29" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">one server · one large table</text>
<path d="M90 40 V56" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M180 40 V56" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M270 40 V56" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M90 56 H270" stroke="#f4c14a" stroke-width="1.6"/>
<rect x="40" y="56" width="90" height="44" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="85" y="83" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2024</text>
<rect x="135" y="56" width="90" height="44" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="180" y="83" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2025</text>
<rect x="230" y="56" width="90" height="44" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="275" y="83" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2026</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Sharding</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="110" y="6" width="140" height="30" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.6"/>
<text x="180" y="26" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">routing layer</text>
<path d="M180 36 V50" stroke="#94a3b8" stroke-width="1.6"/>
<path d="M65 50 H295" stroke="#94a3b8" stroke-width="1.6"/>
<path d="M65 50 V64" stroke="#94a3b8" stroke-width="1.6"/>
<path d="M180 50 V64" stroke="#94a3b8" stroke-width="1.6"/>
<path d="M295 50 V64" stroke="#94a3b8" stroke-width="1.6"/>
<rect x="20" y="64" width="90" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="65" y="89" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">shard A</text>
<rect x="135" y="64" width="90" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="180" y="89" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">shard B</text>
<rect x="250" y="64" width="90" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="295" y="89" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">shard C</text>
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

<svg viewBox="0 0 920 170" class="sc-svg mt-1">
<defs>
<marker id="sum-arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#94a3b8"/></marker>
</defs>
<g class="sc-in" style="--d:.04s">
<rect x="8" y="18" width="270" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="143" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">1 · Model facts in tables</text>
</g>
<path d="M278 42 H308" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#sum-arr)"/>
<g class="sc-in" style="--d:.08s">
<rect x="308" y="18" width="270" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="443" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2 · Link rows with keys</text>
</g>
<path d="M578 42 H608" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#sum-arr)"/>
<g class="sc-in" style="--d:.12s">
<rect x="608" y="18" width="300" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="758" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">3 · Normalize anomalies away</text>
</g>
<path d="M758 66 V84" stroke="#94a3b8" stroke-width="1.8"/>
<path d="M143 84 H758" stroke="#94a3b8" stroke-width="1.8"/>
<path d="M143 84 V98" stroke="#94a3b8" stroke-width="1.8"/>
<g class="sc-in" style="--d:.16s">
<rect x="8" y="98" width="270" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="143" y="128" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">4 · Join with SQL</text>
</g>
<path d="M278 122 H308" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#sum-arr)"/>
<g class="sc-in" style="--d:.2s">
<rect x="308" y="98" width="270" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="443" y="128" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">5 · Indexes · TX · constraints</text>
</g>
<path d="M578 122 H608" stroke="#94a3b8" stroke-width="1.8" marker-end="url(#sum-arr)"/>
<g class="sc-in" style="--d:.24s">
<rect x="608" y="98" width="300" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="758" y="128" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">6 · Replicas · cache · shard</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700">For most applications, a relational database is a sensible default.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل ذهنی فصل را یک حلقه جمع کنید: حقایق را در جدول مدل کنید، ردیف‌ها را با کلید وصل کنید، با ⁨Normalization⁩ ناهنجاری را کم کنید، وقتی لازم است با ⁨SQL⁩ و ⁨JOIN⁩ دوباره سر هم کنید، با ایندکس و تراکنش و قید عملکرد و صحت را بسازید، و با رپلیکا، کش، پارتیشن یا ⁨Sharding⁩ مقیاس دهید.

جملهٔ پایانی را آرام بخوانید: برای بیشتر اپلیکیشن‌ها پایگاه رابطه‌ای پیش‌فرض معقول است—به‌ویژه وقتی داده ساخت‌یافته و مرتبط است و صحت مهم است. از اینجا می‌توانید آگاهانه تخصص اضافه کنید، نه از روی عادت. ممنون که تا پایان همراه بودید.

</div>
-->
