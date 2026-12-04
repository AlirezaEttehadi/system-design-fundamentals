---
theme: default
title: Database Partitioning
info: |
  Database Partitioning — System Design Fundamentals, Session 66.
  A Persian-narrated educational video covering logical vs physical partitions,
  horizontal vs vertical partitioning, range/list/hash strategies, partition
  pruning, partition keys vs workload, indexes on partitioned tables,
  PostgreSQL uniqueness caveats, retention and archival, skew and over-partitioning,
  granularity choices, partitioning vs sharding, and a practical decision checklist.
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
  ogTitle: Database Partitioning
  ogDescription: Logical tables · Physical partitions · Pruning · Retention · Sharding
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 66</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Database<br><span style="color:#99f6e4">Partitioning</span></h1>
<div class="mt-3 text-base muted leading-snug">Organizing a large logical table into smaller pieces</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Horizontal</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Pruning</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Retention</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">vs Sharding</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="18" width="380" height="72" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="230" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Logical Table</text>
<text x="230" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">one name · one query surface</text>
</g>
<path d="M120 90 V118" stroke="#5eead4" stroke-width="2" />
<path d="M230 90 V118" stroke="#5eead4" stroke-width="2" />
<path d="M340 90 V118" stroke="#5eead4" stroke-width="2" />
<path d="M120 118 H340" stroke="#5eead4" stroke-width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="28" y="130" width="118" height="110" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="87" y="168" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Part A</text>
<text x="87" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical</text>
<rect x="171" y="130" width="118" height="110" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="230" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Part B</text>
<text x="230" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical</text>
<rect x="314" y="130" width="118" height="110" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="373" y="168" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Part C</text>
<text x="373" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical</text>
</g>
<text x="230" y="268" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">one logical table → several physical pieces</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌وششم. موضوع امروز ⁨Database Partitioning⁩ است: چطور یک جدول منطقی خیلی بزرگ را به قطعات فیزیکی کوچک‌تر سازمان‌دهی کنیم.

سؤال مرکزی جلسه این است: چگونه می‌توان یک جدول بسیار بزرگ را برای کوئری و نگهداری آسان‌تر کرد، بدون اینکه نمای اصلی اپلیکیشن از آن جدول عوض شود؟ روی اسلاید یک جدول منطقی را می‌بینید که به چند قطعه‌ی فیزیکی تقسیم می‌شود—همین تصویر، هسته‌ی کل بحث است.

در حدود دوازده تا پانزده دقیقه افقی در برابر عمودی، استراتژی‌های ⁨Range⁩ و ⁨List⁩ و ⁨Hash⁩، ⁨Partition Pruning⁩، انتخاب کلید پارتیشن، نقش ایندکس، نگهداری و آرشیو، خطر نامتوازن‌بودن و زیاده‌روی در تعداد پارتیشن، تفاوت با ⁨Sharding⁩، و یک چک‌لیست عملی تصمیم را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · One Enormous Table</div>

# When One Table Becomes Hard to Manage

<div class="sc-lead" style="font-size: 0.88rem">Growth is not only a hardware story — operations get harder too.</div>

<svg viewBox="0 0 920 88" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="18" width="200" height="52" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="140" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Thousands of rows</text>
<text x="140" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">still manageable</text>
</g>
<path d="M250 44 H310" stroke="#94a3b8" stroke-width="2" />
<polygon points="310,39 322,44 310,49" fill="#94a3b8" />
<g class="sc-in" style="--d:.14s">
<rect x="330" y="10" width="560" height="68" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="610" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Hundreds of millions or billions</text>
<text x="610" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">one logical table · growing pressure</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.6rem">More rows</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Larger indexes · more data to scan</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.6rem">Operations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Slower deletes, backups, and maintenance</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مشکل فقط این نیست که سرور ⁨CPU⁩، حافظه و دیسک کافی دارد یا نه. وقتی یک جدول از هزاران ردیف به صدها میلیون یا میلیارد ردیف می‌رسد، مدیریت همان یک جدولِ عظیم سخت‌تر می‌شود.

ایندکس‌ها بزرگ‌تر می‌شوند، اسکن داده بیشتر می‌شود، و حذف‌ها، پشتیبان‌گیری‌ها و کارهای نگهداری سنگین‌تر می‌گردند. فشار عملیاتی دور جدول رشد می‌کند—حتی اگر سخت‌افزار هنوز جواب بدهد. پارتیشن‌بندی یکی از پاسخ‌ها به همین فشار است.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition · Logical vs Physical</div>

# One Logical Table, Multiple Physical Partitions

<div class="sc-lead" style="font-size: 0.86rem">Application queries <code>orders</code> — the database maps to physical pieces.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="160" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="54" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Application</text>
</g>
<path d="M200 48 H280" stroke="#5eead4" stroke-width="2" />
<polygon points="280,43 292,48 280,53" fill="#5eead4" />
<text x="246" y="36" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">query orders</text>
<g class="sc-in" style="--d:.12s">
<rect x="300" y="12" width="220" height="72" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="410" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Logical table</text>
<text x="410" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" class="sc-mono">orders</text>
</g>
<path d="M410 84 V112" stroke="#5eead4" stroke-width="2" />
<path d="M180 112 H640" stroke="#5eead4" stroke-width="2" />
<path d="M180 112 V130" stroke="#5eead4" stroke-width="2" />
<path d="M410 112 V130" stroke="#5eead4" stroke-width="2" />
<path d="M640 112 V130" stroke="#5eead4" stroke-width="2" />
<g class="sc-in" style="--d:.22s">
<rect x="80" y="130" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="180" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders_jan</text>
<text x="180" y="182" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical partition</text>
<rect x="310" y="130" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="410" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders_feb</text>
<text x="410" y="182" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical partition</text>
<rect x="540" y="130" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="640" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">orders_mar</text>
<text x="640" y="182" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical partition</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پارتیشن‌بندی یعنی یک جدول منطقی را به چند قطعه‌ی فیزیکی کوچک‌تر به نام ⁨Partition⁩ تقسیم کنیم. اپلیکیشن همچنان می‌تواند جدول منطقی ⁨orders⁩ را کوئری کند؛ پایگاه داده ردیف‌های درج‌شده را به پارتیشن فیزیکی مناسب هدایت می‌کند—مثلاً ⁨orders_jan⁩، ⁨orders_feb⁩، ⁨orders_mar⁩.

نکته‌ی مهم برای شنونده: نمای منطقی برای اپلیکیشن حفظ می‌شود. تغییر اصلی پشت صحنه است—مسیریابی داده به قطعات فیزیکی—نه تغییر اجباری قرارداد کوئری اپلیکیشن.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Two Directions · Rows vs Columns</div>

# Horizontal vs. Vertical Partitioning

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">Horizontal · split rows</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Each partition has all columns</div>
<svg viewBox="0 0 340 120" class="sc-svg mt-2">
<rect x="30" y="10" width="280" height="28" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<text x="170" y="29" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">rows · year A</text>
<rect x="30" y="46" width="280" height="28" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="170" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">rows · year B</text>
<rect x="30" y="82" width="280" height="28" rx="6" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="170" y="101" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">rows · year C</text>
</svg>
<div style="font-size: 0.72rem; color:#93a6bd; margin-top: 0.35rem">Example: orders by year</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Vertical · split columns</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Each piece has all rows</div>
<svg viewBox="0 0 340 120" class="sc-svg mt-2">
<rect x="20" y="16" width="140" height="88" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="90" y="58" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">core cols</text>
<text x="90" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">all rows</text>
<rect x="180" y="16" width="140" height="88" rx="8" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="250" y="52" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">profile bio</text>
<text x="250" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">large · rare</text>
</svg>
<div style="font-size: 0.72rem; color:#93a6bd; margin-top: 0.35rem">Example: move a large, rarely used profile bio</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو جهت تقسیم وجود دارد. در پارتیشن‌بندی افقی، ردیف‌ها را جدا می‌کنیم و هر پارتیشن همه‌ی ستون‌ها را دارد—مثلاً سفارش‌ها بر اساس سال. در پارتیشن‌بندی عمودی، ستون‌ها را جدا می‌کنیم و هر قطعه همه‌ی ردیف‌ها را دارد—مثلاً انتقال یک ⁨Bio⁩ حجیم و کم‌استفاده‌ی پروفایل به قطعه‌ای جدا.

در بحث سیستم‌های بزرگ، وقتی از پارتیشن‌بندی حرف می‌زنیم معمولاً منظورمان افقی است. ادامه‌ی این ارائه روی همین نوع تمرکز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">Horizontal · Assignment</div>

# Three Ways to Assign Rows

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Range</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-2">
<rect x="8" y="30" width="70" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="43" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">1–100</text>
<rect x="95" y="30" width="70" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="130" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">101–200</text>
<rect x="182" y="30" width="70" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="217" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">201–300</text>
</svg>
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">By value interval</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">List</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-2">
<rect x="8" y="30" width="70" height="40" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="43" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">US</text>
<rect x="95" y="30" width="70" height="40" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="130" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">EU…</text>
<rect x="182" y="30" width="70" height="40" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="217" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">IN</text>
</svg>
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">By named categories</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Hash</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-2">
<circle cx="50" cy="50" r="22" fill="rgba(168,85,247,0.16)" stroke="#c4b5fd" />
<text x="50" y="54" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">h()</text>
<path d="M78 40 H110" stroke="#c4b5fd" stroke-width="1.5" />
<path d="M78 50 H110" stroke="#c4b5fd" stroke-width="1.5" />
<path d="M78 60 H110" stroke="#c4b5fd" stroke-width="1.5" />
<rect x="118" y="18" width="48" height="24" rx="6" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="142" y="35" text-anchor="middle" fill="#e9d5ff" style="font-size: 10px">P0</text>
<rect x="178" y="18" width="48" height="24" rx="6" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="202" y="35" text-anchor="middle" fill="#e9d5ff" style="font-size: 10px">P1</text>
<rect x="118" y="58" width="48" height="24" rx="6" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="142" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 10px">P2</text>
<rect x="178" y="58" width="48" height="24" rx="6" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="202" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 10px">P3</text>
</svg>
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">By computed key</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی افقی پارتیشن می‌کنیم، سؤال بعدی این است: پایگاه داده چطور تصمیم می‌گیرد هر ردیف به کدام پارتیشن برود؟ سه راه رایج داریم.

⁨Range⁩ بر اساس بازه‌ی مقدار؛ ⁨List⁩ بر اساس دسته‌های نام‌دار؛ و ⁨Hash⁩ بر اساس کلید محاسبه‌شده. در اسلایدهای بعد هر کدام را جداگانه می‌بینیم و بعد مقایسه‌شان می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">Range · Value Intervals</div>

# Range Partitioning

<div class="sc-lead" style="font-size: 0.86rem">Assign rows by value range · Example: events by month</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="200" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">New event</text>
<text x="140" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">2026-02-14</text>
</g>
<path d="M240 52 H300" stroke="#5eead4" stroke-width="2" />
<polygon points="300,47 312,52 300,57" fill="#5eead4" />
<g class="sc-in" style="--d:.14s">
<rect x="320" y="12" width="180" height="80" rx="12" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
<text x="410" y="42" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">January</text>
<text x="410" y="66" text-anchor="middle" fill="#64748b" style="font-size: 11px">skipped</text>
<rect x="520" y="12" width="180" height="80" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
<text x="610" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">February</text>
<text x="610" y="66" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">routed here</text>
<rect x="720" y="12" width="160" height="80" rx="12" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
<text x="800" y="42" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">March</text>
<text x="800" y="66" text-anchor="middle" fill="#64748b" style="font-size: 11px">skipped</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<rect x="200" y="120" width="520" height="60" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Lower bound inclusive · upper bound exclusive</text>
<text x="460" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Feb 1 00:00 → February · numeric ranges also work</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Range Partitioning⁩ هر ردیف بر اساس بازه‌ی مقدار به یک پارتیشن می‌رود. مثال رایج: رویدادها بر اساس ماه. رویدادی با تاریخ ⁨2026-02-14⁩ به پارتیشن فوریه می‌رود.

مرز پایین معمولاً شامل می‌شود و مرز بالا نه. پس رویدادی دقیقاً در نیمه‌شب اول فوریه هنوز متعلق به فوریه است، نه ژانویه. بازه‌های عددی هم به همین شکل ممکن‌اند—موضوع فقط تاریخ نیست.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">List · Named Categories</div>

# List Partitioning

<div class="sc-lead" style="font-size: 0.86rem">Assign rows to explicit category values</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="70" width="160" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="94" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">region field</text>
<text x="120" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">routes the row</text>
</g>
<path d="M200 98 H260" stroke="#5eead4" stroke-width="2" />
<polygon points="260,93 272,98 260,103" fill="#5eead4" />
<g class="sc-in" style="--d:.14s">
<rect x="280" y="12" width="140" height="56" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="350" y="46" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">US</text>
<rect x="440" y="12" width="220" height="56" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="550" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Europe</text>
<text x="550" y="56" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">DE, FR, NL, …</text>
<rect x="680" y="12" width="140" height="56" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="750" y="46" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">India</text>
<rect x="440" y="100" width="220" height="56" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="550" y="134" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Other</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="280" y="176" width="540" height="28" rx="8" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
<text x="550" y="195" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="600">A dominant category can create an oversized partition</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨List Partitioning⁩ ردیف‌ها به مقادیر دسته‌ای صریح می‌روند. یک پارتیشن می‌تواند چند مقدار مشخص را بپذیرد—مثلاً اروپا شامل ⁨DE⁩، ⁨FR⁩، ⁨NL⁩ و موارد مشابه. پارتیشن ⁨Other⁩ برای دسته‌هایی است که فهرست نشده‌اند.

هشدار مهم منبع: اگر یک دسته بسیار غالب باشد، همان پارتیشن می‌تواند بیش از حد بزرگ شود و بخش زیادی از فایده‌ی تقسیم را از بین ببرد. بعداً به نامتوازن‌بودن پارتیشن‌ها برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">Hash · Even Spread</div>

# Hash Partitioning

<div class="sc-lead" style="font-size: 0.86rem">Hash the partition key · spread rows · nearby keys may land apart</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="200" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700" class="sc-mono">customer_id = 1000</text>
<rect x="40" y="100" width="200" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="130" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700" class="sc-mono">customer_id = 1001</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="300" y="55" width="180" height="70" rx="12" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="390" y="86" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">hash(key) mod 8</text>
<text x="390" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">computed destination</text>
</g>
<path d="M240 54 H300" stroke="#c4b5fd" stroke-width="1.8" />
<path d="M240 124 H300" stroke="#c4b5fd" stroke-width="1.8" />
<path d="M480 70 H540" stroke="#5eead4" stroke-width="1.8" />
<path d="M480 110 H540" stroke="#f4c14a" stroke-width="1.8" />
<g class="sc-in" style="--d:.22s">
<rect x="550" y="30" width="140" height="56" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="620" y="54" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Partition 3</text>
<text x="620" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">illustrative</text>
<rect x="550" y="110" width="140" height="56" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="620" y="134" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Partition 7</text>
<text x="620" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">illustrative</text>
</g>
<text x="460" y="198" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Adjacent IDs are not kept together · range queries may touch every partition</text>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Hash Partitioning⁩ روی کلید پارتیشن هش می‌زنیم و ردیف‌ها را بین پارتیشن‌ها پخش می‌کنیم—مثلاً با ⁨hash(key) mod 8⁩. هدف معمولاً پخش یکنواخت‌تر است.

اما مقادیر نزدیک لزوماً کنار هم نمی‌مانند. دو ⁨customer_id⁩ مجاور مثل هزار و هزارویک ممکن است به پارتیشن‌های مختلف بروند—شماره‌های روی اسلاید فقط برای تصویرسازی‌اند. در نتیجه یک کوئری بازه‌ای ممکن است مجبور شود همه‌ی پارتیشن‌ها را بررسی کند.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">Trade-offs · Choose a Strategy</div>

# Choosing Among Range, List, and Hash

<div class="sc-card mt-1" style="padding: 0.45rem 0.55rem">
<table style="width:100%; border-collapse:collapse; font-size:0.78rem">
<thead>
<tr style="color:#93a6bd; text-align:left">
<th style="padding:0.35rem 0.4rem; border-bottom:1px solid #2a3f5c">Strategy</th>
<th style="padding:0.35rem 0.4rem; border-bottom:1px solid #2a3f5c">Assignment</th>
<th style="padding:0.35rem 0.4rem; border-bottom:1px solid #2a3f5c">Keeps related together?</th>
<th style="padding:0.35rem 0.4rem; border-bottom:1px solid #2a3f5c">Distribution</th>
<th style="padding:0.35rem 0.4rem; border-bottom:1px solid #2a3f5c">Good fit</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="padding:0.4rem; color:#99f6e4; font-weight:700">Range</td>
<td style="padding:0.4rem; color:#d5e0ee">value intervals</td>
<td style="padding:0.4rem; color:#a7f3d0">yes</td>
<td style="padding:0.4rem; color:#93a6bd">depends on data</td>
<td style="padding:0.4rem; color:#fde68a">time ranges</td>
</tr>
<tr v-click>
<td style="padding:0.4rem; color:#fde68a; font-weight:700">List</td>
<td style="padding:0.4rem; color:#d5e0ee">explicit categories</td>
<td style="padding:0.4rem; color:#a7f3d0">yes</td>
<td style="padding:0.4rem; color:#93a6bd">depends on data</td>
<td style="padding:0.4rem; color:#fde68a">known categories</td>
</tr>
<tr v-click>
<td style="padding:0.4rem; color:#e9d5ff; font-weight:700">Hash</td>
<td style="padding:0.4rem; color:#d5e0ee">hash of key</td>
<td style="padding:0.4rem; color:#fecaca">no</td>
<td style="padding:0.4rem; color:#a7f3d0">usually even</td>
<td style="padding:0.4rem; color:#fde68a">spreading load</td>
</tr>
</tbody>
</table>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:600">A strategy helps queries when the database can rule out partitions</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه استراتژی را کنار هم ببینید. ⁨Range⁩ بازه‌ها را نگه می‌دارد و برای داده‌ی زمانی مناسب است؛ توزیع‌اش به خود داده بستگی دارد. ⁨List⁩ دسته‌های صریح را کنار هم می‌گذارد و برای دسته‌های شناخته‌شده خوب است؛ باز هم توزیع به داده وابسته است. ⁨Hash⁩ مقادیر مرتبط را کنار هم نگه نمی‌دارد، اما معمولاً پخش یکنواخت‌تری می‌دهد و برای پخش بار مفید است.

پل بعدی مهم است: استراتژی وقتی به عملکرد کوئری کمک می‌کند که پایگاه داده بتواند پارتیشن‌های نامرتبط را کنار بگذارد. همین می‌شود ⁨Partition Pruning⁩.

</div>
-->

---
layout: default
class: sc
section: Pruning
---

<div class="sc-kicker">Performance · Skip What You Can</div>

# Partition Pruning

<div class="sc-lead" style="font-size: 0.86rem">Query: orders in September 2026 · 60 monthly partitions</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<rect x="80" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<rect x="140" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<text x="166" y="80" text-anchor="middle" fill="#64748b" style="font-size: 16px">…</text>
<rect x="220" y="28" width="90" height="94" rx="10" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.2" />
<text x="265" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Sep</text>
<text x="265" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">2026</text>
<text x="265" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">scan</text>
<rect x="328" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<rect x="388" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<rect x="448" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.45" />
<text x="504" y="80" text-anchor="middle" fill="#64748b" style="font-size: 16px">…</text>
<rect x="540" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.4" />
<rect x="600" y="40" width="52" height="70" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.35" />
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="680" y="28" width="220" height="94" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Skip the other 59</text>
<text x="790" y="86" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">≈ 1/60 of the table</text>
</g>
<text x="360" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Planner selects September · dims the rest</text>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Partition Pruning⁩ یعنی وقتی کوئری روی کلید پارتیشن فیلتر دارد، پایگاه داده بتواند پارتیشن‌های نامرتبط را اصلاً لمس نکند. مثال منبع: پنج سال داده با پارتیشن ماهانه—شصت پارتیشن. کوئری سفارش‌های سپتامبر ۲۰۲۶ می‌تواند فقط همان ماه را بخواند و پنجاه‌ونه تای دیگر را رد کند؛ تقریباً یک‌شصتم جدول در این تصویرسازی.

بدون فیلتر مفید روی کلید پارتیشن، ممکن است همه‌ی پارتیشن‌ها نیاز به بررسی داشته باشند. پس هرس‌کردن، موتور اصلی سود عملکردی پارتیشن‌بندی برای خواندن است.

</div>
-->

---
layout: default
class: sc
section: Pruning
---

<div class="sc-kicker">Workload · Match the Key</div>

# The Partition Key Must Match the Workload

<div class="sc-lead" style="font-size: 0.84rem">Query: events from the last 24 hours · choose from common <code>WHERE</code> filters</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Partition by created_at</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="10" y="20" width="40" height="50" rx="5" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.4" />
<rect x="58" y="20" width="40" height="50" rx="5" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.4" />
<rect x="106" y="20" width="40" height="50" rx="5" fill="rgba(148,163,184,0.12)" stroke="#64748b" opacity="0.4" />
<rect x="154" y="12" width="70" height="66" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="2" />
<text x="189" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">recent</text>
<rect x="232" y="20" width="40" height="50" rx="5" fill="rgba(148,163,184,0.1)" stroke="#64748b" opacity="0.35" />
<rect x="280" y="20" width="40" height="50" rx="5" fill="rgba(148,163,184,0.1)" stroke="#64748b" opacity="0.3" />
<text x="180" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">almost all partitions skipped</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Partition by user_id</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="20" y="16" width="70" height="58" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="55" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">inspect</text>
<rect x="106" y="16" width="70" height="58" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="141" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">inspect</text>
<rect x="192" y="16" width="70" height="58" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="227" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">inspect</text>
<rect x="278" y="16" width="70" height="58" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="313" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">inspect</text>
<text x="180" y="102" text-anchor="middle" fill="#fecaca" style="font-size: 11px">every partition may need inspection</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول پارتیشن‌شده به‌صورت خودکار برای هر کوئری کارآمد نیست. کلید پارتیشن باید با الگوی کاری جور باشد و از فیلترهای رایج ⁨WHERE⁩ انتخاب شود.

برای کوئری «رویدادهای ۲۴ ساعت اخیر»، پارتیشن‌بندی روی ⁨created_at⁩ تقریباً همه‌ی پارتیشن‌های قدیمی را حذف می‌کند. اما پارتیشن‌بندی روی ⁨user_id⁩ همان رویدادهای اخیر را در پارتیشن‌های مختلف پخش می‌کند و ممکن است هر پارتیشن نیاز به بررسی داشته باشد. البته برای بار کاری دیگر—مثل کوئری رویدادهای یک کاربر—پارتیشن‌بندی بر اساس کاربر می‌تواند مناسب باشد.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">Together · Different Levels</div>

# Partitioning and Indexes Work at Different Levels

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="30" width="240" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="180" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">1. Prune to September</text>
<text x="180" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">eliminate irrelevant months</text>
</g>
<path d="M300 65 H360" stroke="#5eead4" stroke-width="2" />
<polygon points="360,60 372,65 360,70" fill="#5eead4" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="380" y="30" width="260" height="70" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="510" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">2. Use customer_id index</text>
<text x="510" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">inside the selected partition</text>
</g>
<path d="M640 65 H700" stroke="#34d399" stroke-width="2" />
<polygon points="700,60 712,65 700,70" fill="#34d399" />
<g v-click class="sc-in" style="--d:.16s">
<rect x="720" y="30" width="160" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="800" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Matching</text>
<text x="800" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">orders</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="160" y="140" width="600" height="56" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="174" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Partitioning does not replace indexes — they solve different problems</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پارتیشن‌بندی و ایندکس در لایه‌های مختلف کار می‌کنند و می‌توانند با هم باشند. اول ⁨Pruning⁩ پارتیشن‌های نامرتبط را حذف می‌کند—مثلاً فقط سپتامبر. بعد ایندکس ⁨customer_id⁩ داخل همان پارتیشن انتخاب‌شده ردیف‌های منطبق را پیدا می‌کند.

پارتیشن‌بندی جایگزین ایندکس نیست. ایندکس‌های روی پارتیشن‌های کوچک‌تر هم معمولاً کوچک‌تر از یک ایندکس روی کل جدول‌اند. پیام جلسه: هرس پارتیشن، دامنه‌ی جست‌وجو را کم می‌کند؛ ایندکس داخل آن دامنه مسیر دسترسی را می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">PostgreSQL · Uniqueness Caveat</div>

# A Constraint to Know: Uniqueness in PostgreSQL

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">PostgreSQL</div>
<div style="font-size: 1.05rem; color:#bae6fd; font-weight:800; margin-top: 0.55rem; line-height: 1.35">Primary key / unique constraint must include the partition key columns</div>
</div>
<div v-click class="sc-card gold" style="padding: 0.7rem 0.85rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.6rem">Why it matters</div>
<svg viewBox="0 0 340 120" class="sc-svg mt-2">
<rect x="20" y="16" width="140" height="88" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="90" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Partition A</text>
<text x="90" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local check</text>
<rect x="180" y="16" width="140" height="88" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="250" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Partition B</text>
<text x="250" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local check</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Uniqueness is enforced within each partition</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک محدودیت مهم در ⁨PostgreSQL⁩: کلید اصلی یا قید یکتا روی جدول پارتیشن‌شده باید ستون‌های کلید پارتیشن را هم شامل شود. دلیلش این است که پایگاه داده یکتایی را داخل هر پارتیشن بررسی می‌کند.

پس اگر طراحی می‌کنید، این قید را از همان ابتدا در مدل کلید در نظر بگیرید. اینجا اس‌کیوال خاصی نمی‌نویسیم—فقط مفهوم محدودیت را نگه می‌داریم تا هنگام طراحی جدول پارتیشن‌شده غافلگیر نشوید.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Retention · Drop a Piece, Not Rows</div>

# Retention: Remove a Partition, Not Millions of Rows

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Without partitioning</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="20" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.35)" />
<rect x="68" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.3)" />
<rect x="116" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.25)" />
<rect x="164" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.2)" />
<rect x="212" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.18)" />
<rect x="260" y="20" width="40" height="24" rx="4" fill="rgba(251,113,133,0.15)" />
<text x="180" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">delete 100M rows</text>
<text x="180" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">heavy transaction log · cleanup dead space</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">With monthly partitions</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="30" y="16" width="80" height="50" rx="8" fill="rgba(148,163,184,0.14)" stroke="#64748b" opacity="0.45" />
<rect x="130" y="16" width="100" height="50" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-dasharray="4 3" />
<text x="180" y="46" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">detach</text>
<rect x="250" y="16" width="80" height="50" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="180" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">drop as one unit</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مثال نگهداری منبع را ببینید: بدون پارتیشن‌بندی، حذف صد میلیون ردیف یعنی پیدا کردن و حذف تک‌تک ردیف‌ها، لاگ تراکنش سنگین، و پاک‌سازی فضای مرده—کار ⁨I/O⁩ و ⁨CPU⁩ زیاد.

با پارتیشن‌های ماهانه می‌توانید پارتیشن قدیمی را جدا کنید و به‌عنوان یک واحد حذف کنید. هزینه دیگر وابسته به حذف تک‌تک ردیف‌ها نیست و معمولاً خیلی سریع‌تر تمام می‌شود. همین یکی از بزرگ‌ترین مزایای عملیاتی پارتیشن‌بندی است.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Age · Archive and Maintain</div>

# Archive and Maintain Data by Age

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="40" width="200" height="100" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="140" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Active</text>
<text x="140" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">recent partitions</text>
</g>
<path d="M240 90 H300" stroke="#94a3b8" stroke-width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="300" y="40" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="400" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Detach</text>
<text x="400" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Archive or export</text>
<text x="400" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Keep read-only</text>
</g>
<path d="M500 90 H560" stroke="#94a3b8" stroke-width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="560" y="40" width="320" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="720" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Operational choices</text>
<text x="720" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Maintain active partitions more often</text>
<text x="720" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Back up unchanged partitions once</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پارتیشن جداشده لازم نیست حتماً حذف شود. می‌توانید آن را به فضای ارزان‌تر منتقل کنید، ⁨Export⁩ بگیرید، یا فقط‌خواندنی نگه دارید. داده فعال و داده سرد از هم جدا می‌شوند.

این جداسازی به نگهداری، آمار، و پشتیبان‌گیری هم کمک می‌کند: پارتیشن‌های فعال را بیشتر نگهداری کنید، و پارتیشن‌های تغییر‌نکرده را یک‌بار پشتیبان بگیرید. برای بارهای ⁨Append-heavy⁩ با بخش فعال و تاریخی واضح، این الگو خیلی طبیعی است.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Skew · One Partition Too Large</div>

# Uneven Partitions Can Defeat the Goal

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="140" width="100" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="110" y="170" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Region A</text>
<text x="110" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">10M</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="200" y="110" width="120" height="80" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="260" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Region B</text>
<text x="260" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">20M</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="360" y="20" width="480" height="170" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
<text x="600" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 18px" font-weight="800">Region C · 600M</text>
<text x="600" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">over 95% of rows</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اگر پارتیشن‌ها نامتوازن باشند، هدف اصلی شکست می‌خورد. در این تصویر، منطقه‌ی ⁨C⁩ ششصد میلیون ردیف دارد و بیش از نود‌وپنج درصد کل ردیف‌ها را در خود جا داده؛ در حالی که ⁨A⁩ و ⁨B⁩ خیلی کوچک‌اند.

برای کوئری‌های همان منطقه‌ی بزرگ، فایده‌ی کمی می‌ماند و نگهداری‌اش هم گران است—تقریباً مثل همان جدول اولیه‌ی عظیم. مرزها باید توزیع واقعی داده را منعکس کنند؛ گاهی لازم است پارتیشن بیش‌ازحد بزرگ را باز هم خرد کنید.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Overhead · Too Fine</div>

# Too Many Partitions Also Have a Cost

<div class="sc-lead" style="font-size: 0.86rem">Minute-level partitions · 525,600 per year</div>

<svg viewBox="0 0 920 180" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<!-- fragmented timeline -->
<rect x="30" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.25)" stroke="#fb7185" />
<rect x="48" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.22)" stroke="#fb7185" />
<rect x="66" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<rect x="84" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<rect x="102" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<rect x="120" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<rect x="138" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<rect x="156" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<rect x="174" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<rect x="192" y="40" width="14" height="50" rx="3" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="200" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">… and on · 525,600 / year</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="380" y="20" width="240" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="500" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">More metadata</text>
<rect x="640" y="20" width="240" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="760" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">More planning overhead</text>
<rect x="380" y="86" width="240" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="500" y="116" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">More operational work</text>
<rect x="640" y="86" width="240" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="760" y="116" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Less data per partition</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پارتیشن‌های خیلی ریز رایگان نیستند. مثال منبع: پارتیشن دقیقه‌ای در یک سال به پانصد‌بیست‌وپنج‌هزار‌و‌ششصد پارتیشن می‌رسد و بعد از دو سال از یک میلیون هم می‌گذرد.

نتیجه: متادیتای بیشتر، سربار برنامه‌ریزی کوئری بیشتر، کار عملیاتی بیشتر برای چرخه‌ی عمر پارتیشن‌ها، و داده کمتر در هر پارتیشن—بدون اینکه لزوماً فایده‌ی مفیدی بدهد. دانه‌بندی باید آگاهانه انتخاب شود.

</div>
-->

---
layout: default
class: sc
section: Granularity
---

<div class="sc-kicker">Sizing · Volume and Patterns</div>

# Choose a Sensible Partition Granularity

<div class="sc-card mt-1" style="padding: 0.4rem 0.5rem">
<table style="width:100%; border-collapse:collapse; font-size:0.82rem">
<thead>
<tr style="color:#93a6bd; text-align:left">
<th style="padding:0.4rem 0.5rem; border-bottom:1px solid #2a3f5c">Granularity</th>
<th style="padding:0.4rem 0.5rem; border-bottom:1px solid #2a3f5c">Count / year</th>
<th style="padding:0.4rem 0.5rem; border-bottom:1px solid #2a3f5c">Typical fit</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="padding:0.45rem 0.5rem; color:#e9d5ff; font-weight:700">Hourly</td>
<td style="padding:0.45rem 0.5rem; color:#93a6bd">8,760 / year</td>
<td style="padding:0.45rem 0.5rem; color:#d5e0ee">very high-volume events or metrics</td>
</tr>
<tr v-click>
<td style="padding:0.45rem 0.5rem; color:#bae6fd; font-weight:700">Daily</td>
<td style="padding:0.45rem 0.5rem; color:#93a6bd">365 / year</td>
<td style="padding:0.45rem 0.5rem; color:#d5e0ee">high-volume logs with short retention</td>
</tr>
<tr v-click>
<td style="padding:0.45rem 0.5rem; color:#99f6e4; font-weight:700">Monthly</td>
<td style="padding:0.45rem 0.5rem; color:#93a6bd">12 / year</td>
<td style="padding:0.45rem 0.5rem; color:#d5e0ee">orders, transactions, moderate-volume logs</td>
</tr>
<tr v-click>
<td style="padding:0.45rem 0.5rem; color:#fde68a; font-weight:700">Yearly</td>
<td style="padding:0.45rem 0.5rem; color:#93a6bd">1 / year</td>
<td style="padding:0.45rem 0.5rem; color:#d5e0ee">low-volume data kept for many years</td>
</tr>
</tbody>
</table>
</div>
<!--
<div dir="rtl" lang="fa">

دانه‌بندی مناسب به حجم داده‌ی ورودی و الگوی کوئری بستگی دارد. ساعتی حدود هشت‌هزار‌هفتصد‌وشصت پارتیشن در سال می‌سازد و برای رویدادها یا متریک‌های خیلی پرحجم مناسب است. روزانه برای لاگ‌های پرحجم با نگهداری کوتاه؛ ماهانه برای سفارش‌ها، تراکنش‌ها و لاگ‌های متوسط؛ و سالانه برای داده‌ی کم‌حجمی که سال‌ها نگه داشته می‌شود.

هیچ اندازه‌ی جادویی واحدی نیست—حجم و الگوی دسترسی را با هم ببینید.

</div>
-->

---
layout: default
class: sc
section: Granularity
---

<div class="sc-kicker">Queries · Guide the Size</div>

# Let Common Queries Guide Granularity

<div class="sc-lead" style="font-size: 0.86rem">Query: last 7 days</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Daily partitions</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-2">
<rect x="16" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="64" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="112" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="160" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="208" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="256" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<rect x="304" y="20" width="40" height="40" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<text x="180" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">7 partitions</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Hourly partitions</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-2">
<rect x="10" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="22" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" />
<rect x="34" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="46" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" />
<rect x="58" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<text x="90" y="48" fill="#fde68a" style="font-size: 18px">…</text>
<rect x="280" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" />
<rect x="292" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="304" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" />
<rect x="316" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="328" y="28" width="8" height="28" rx="2" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" />
<text x="180" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">168 partitions</text>
</svg>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align:center">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">More partitions, little extra pruning benefit for this query</div>
</div>
<!--
<div dir="rtl" lang="fa">

همان کوئری «هفت روز اخیر» را با دو دانه‌بندی مقایسه کنید: با پارتیشن روزانه فقط هفت پارتیشن لمس می‌شود؛ با ساعتی صد‌وشصت‌وهشت پارتیشن. برای این پنجره‌ی زمانی، دانه‌ی ریزتر هرس خیلی بیشتری نمی‌دهد—فقط تعداد قطعات و سربار را بالا می‌برد.

اندازه‌ی پارتیشن را به پنجره‌ی زمانی کوئری‌های رایج و مقدار داده‌ای که واقعاً لازم دارند وصل کنید؛ ریزتر همیشه بهتر نیست.

</div>
-->

---
layout: default
class: sc
section: Sharding
---

<div class="sc-kicker">Boundaries · One Server vs Many</div>

# Partitioning vs. Sharding

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Partitioning</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="40" y="10" width="280" height="100" rx="14" fill="rgba(16,27,43,0.6)" stroke="#5eead4" stroke-width="1.8" />
<text x="180" y="32" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">One server</text>
<rect x="60" y="48" width="70" height="44" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<rect x="145" y="48" width="70" height="44" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<rect x="230" y="48" width="70" height="44" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.4">Pieces usually on one server · database routes queries · easier large-table management</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem">Sharding</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="16" y="30" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="61" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Shard 1</text>
<rect x="135" y="30" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="180" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Shard 2</text>
<rect x="254" y="30" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="299" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Shard 3</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.4">Pieces on multiple servers · routing by app, proxy, or DB layer · scales beyond one machine</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفاوت کلیدی در مرز سرور است. پارتیشن‌بندی معمولاً داده را داخل یک سرور به قطعات سازمان می‌دهد؛ پایگاه داده خودش کوئری را مسیریابی می‌کند و مدیریت جدول بزرگ را آسان‌تر می‌کند—اما به‌تنهایی ⁨CPU⁩، حافظه یا دیسک ماشین‌های بیشتر را اضافه نمی‌کند.

⁨Sharding⁩ داده را روی چند سرور مستقل پخش می‌کند و مقیاس را فراتر از یک ماشین می‌برد؛ مسیریابی ممکن است در اپلیکیشن، پروکسی، یا لایه‌ی پایگاه داده باشد. بهایش کوئری‌های بین‌سروری و هماهنگی توزیع‌شده است.

</div>
-->

---
layout: default
class: sc
section: Sharding
---

<div class="sc-kicker">Combined · Both Together</div>

# Large Systems Can Use Both

<div class="sc-lead" style="font-size: 0.86rem">Shards across servers · monthly partitions inside each shard</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="20" width="360" height="180" rx="16" fill="rgba(16,27,43,0.55)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="240" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Database server · Shard A</text>
<rect x="90" y="70" width="90" height="100" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="135" y="115" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">events</text>
<text x="135" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Jan</text>
<rect x="195" y="70" width="90" height="100" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="240" y="115" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">events</text>
<text x="240" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Feb</text>
<rect x="300" y="70" width="90" height="100" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="345" y="115" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">events</text>
<text x="345" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Mar</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="500" y="20" width="360" height="180" rx="16" fill="rgba(16,27,43,0.55)" stroke="#fb7185" stroke-width="1.8" />
<text x="680" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Database server · Shard B</text>
<rect x="530" y="70" width="90" height="100" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="575" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">events</text>
<text x="575" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Jan</text>
<rect x="635" y="70" width="90" height="100" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="680" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">events</text>
<text x="680" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Feb</text>
<rect x="740" y="70" width="90" height="100" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="785" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">events</text>
<text x="785" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Mar</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

سیستم‌های بزرگ می‌توانند هر دو را با هم استفاده کنند. داده بین ⁨Shard⁩های مستقل روی سرورهای جدا پخش می‌شود، و داخل هر ⁨Shard⁩ جدول ⁨events⁩ به‌صورت ماهانه پارتیشن شده است.

پیام طراحی: پارتیشن‌بندی و شاردینگ رقیب هم نیستند. یکی سازمان‌دهی داخل سرور است؛ دیگری توزیع بین سرورها. ترکیب‌شان الگوی رایجی در سیستم‌های مقیاس‌بالاست.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Fit · When It Helps</div>

# When Partitioning Is a Good Fit

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div class="sc-list" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Large table causing real query or operational problems</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Natural grouping</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Queries filter on the partition key</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Old data is regularly deleted or archived</div>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Common examples</div>
<div class="mt-2 flex flex-wrap gap-2">
<span class="sc-chip teal" style="font-size: 0.68rem">logs</span>
<span class="sc-chip teal" style="font-size: 0.68rem">metrics</span>
<span class="sc-chip teal" style="font-size: 0.68rem">events</span>
<span class="sc-chip gold" style="font-size: 0.68rem">orders</span>
<span class="sc-chip gold" style="font-size: 0.68rem">transactions</span>
<span class="sc-chip" style="font-size: 0.68rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">time-series</span>
</div>
<div class="sc-card-sub mt-3" style="font-size: 0.74rem; line-height: 1.4">Append-heavy data often has a clear active vs historical split.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پارتیشن‌بندی وقتی به‌خصوص مفید است که جدول واقعاً مشکل کوئری یا عملیاتی ساخته باشد، گروه‌بندی طبیعی داشته باشد، کوئری‌ها روی کلید پارتیشن فیلتر کنند، و داده قدیمی به‌طور منظم حذف یا آرشیو شود.

نمونه‌های رایج منبع: لاگ‌ها، متریک‌ها، رویدادها، سفارش‌ها، تراکنش‌ها، و داده‌ی سری‌زمانی. داده‌ی ⁨Append-heavy⁩ اغلب بخش فعال و تاریخی روشنی دارد—و همین الگو با پارتیشن زمانی خوب جور می‌شود.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Checklist · Before You Partition</div>

# A Practical Decision Checklist

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div class="sc-list" style="gap: 0.22rem">
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">1. Is the table large enough to cause a problem?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">2. Do common queries filter on a natural key?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">3. Can pruning skip a meaningful share?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">4. Will retention or maintenance get easier?</div>
</div>
</div>
<div class="flex flex-col gap-2">
<div v-click class="sc-card good" style="padding: 0.55rem 0.75rem; text-align:center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:800">Mostly yes → Partitioning may help</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; text-align:center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800">Mostly no → Prefer simpler tuning</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Consider indexes or query tuning first</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این چهار سؤال را به یک ارزیابی عملی تبدیل کنید: آیا جدول آن‌قدر بزرگ است که مشکل واقعی بسازد؟ آیا کوئری‌های رایج روی یک کلید طبیعی فیلتر می‌کنند؟ آیا ⁨Pruning⁩ بخش معناداری را حذف می‌کند؟ آیا نگهداری یا آرشیو آسان‌تر می‌شود؟

اگر بیشتر جواب‌ها منفی است، پارتیشن‌بندی ممکن است پیچیدگی اضافه کند بدون فایده‌ی کافی. جدول‌های کوچک اغلب نیازی به پارتیشن ندارند؛ ایندکس خوب یا تنظیم کوئری می‌تواند انتخاب ساده‌تری باشد.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Recap and Closing Question

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:800">Partition by workload</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Key follows common query filters</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:800">Prune before indexing</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Eliminate partitions, then look up rows</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:800">Manage data by partition</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Detach · archive · maintain · back up</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">Avoid skew and excessive counts</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Uneven or tiny partitions hurt more than help</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.55rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700">Which query pattern should shape your partition key?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: پارتیشن‌بندی جدول منطقی را به قطعات فیزیکی کوچک‌تر تبدیل می‌کند تا کوئری و نگهداری آسان‌تر شود، بدون تغییر اجباری نمای اپلیکیشن. کلید را از بار کاری بگیرید؛ اول هرس کنید بعد ایندکس؛ داده را با واحد پارتیشن مدیریت کنید؛ از نامتوازنی و تعداد بیش‌ازحد بپرهیزید. پارتیشن‌بندی معمولاً داخل یک سرور است و با ⁨Sharding⁩ فرق دارد—هرچند می‌توانند با هم باشند.

سؤال پایانی عملی: در سیستم واقعی شما، کدام الگوی کوئری باید کلید پارتیشن را شکل بدهد؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
