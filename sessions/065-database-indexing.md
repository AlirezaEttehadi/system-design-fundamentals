---
theme: default
title: Database Indexing
info: |
  Database Indexing — System Design Fundamentals, Session 65.
  A Persian-narrated educational video covering full table scans at scale,
  index structure and two-step lookup, B-tree anatomy and traversal,
  range queries, composite indexes and leftmost prefix, covering indexes,
  write amplification, selectivity, query optimizer decisions, primary keys
  and unique constraints, and strategic indexing guidelines.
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
  ogTitle: Database Indexing
  ogDescription: Faster Access Paths · B-Trees · Composite Indexes · Write Costs
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 65</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Database<br><span style="color:#99f6e4">Indexing</span></h1>
<div class="mt-3 text-base muted leading-snug">Faster Access Paths · B-Trees · Composite Indexes · Write Costs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Full Table Scans</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">B-Trees</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Composite Indexes</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(251,113,133,0.5); color:#fecaca">Write Costs</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="8" y="18" width="200" height="244" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.5" />
<text x="108" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Unindexed Scan</text>
<rect x="28" y="58" width="160" height="18" rx="4" fill="rgba(251,113,133,0.4)" />
<rect x="28" y="82" width="160" height="18" rx="4" fill="rgba(251,113,133,0.32)" />
<rect x="28" y="106" width="160" height="18" rx="4" fill="rgba(251,113,133,0.24)" />
<rect x="28" y="130" width="160" height="18" rx="4" fill="rgba(251,113,133,0.18)" />
<rect x="28" y="154" width="160" height="18" rx="4" fill="rgba(148,163,184,0.16)" />
<rect x="28" y="178" width="160" height="18" rx="4" fill="rgba(148,163,184,0.12)" />
<rect x="28" y="202" width="160" height="18" rx="4" fill="rgba(148,163,184,0.1)" />
<ScArrow :x1="20" :y1="67" :x2="188" :y2="67" color="#fb7185" :width="2" dashed />
<text x="108" y="246" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">row-by-row traversal</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="228" y="18" width="224" height="244" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.5" />
<text x="340" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Indexed Path</text>
<rect x="260" y="62" width="160" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="340" y="85" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sorted Index</text>
<ScArrow :x1="340" :y1="98" :x2="340" :y2="130" color="#5eead4" :width="2" flow />
<rect x="260" y="142" width="160" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="340" y="165" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Row Pointer</text>
<ScArrow :x1="340" :y1="178" :x2="340" :y2="210" color="#34d399" :width="2" flow />
<rect x="280" y="222" width="120" height="28" rx="7" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="340" y="241" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Target Row</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی شصت‌وپنجم. امروز می‌ریم سراغ ⁨Database Indexing⁩. یعنی مسیرهای دسترسی سریع‌تر برای پیدا کردن یه رکورد بین میلیون‌ها ردیف.

یه طرف ⁨Full Table Scan⁩ رو می‌بینید که ردیف‌به‌ردیف جلو می‌ره. اون طرف یه مسیر ⁨Index⁩شده‌ست. جست‌وجو تو ساختار مرتب، دنبال کردن اشاره‌گر ردیف، و رسیدن مستقیم به هدف. سؤال اصلی جلسه همینه. وقتی جدول ⁨users⁩ ده میلیون ردیف داره و باید ⁨mia@mail.com⁩ رو پیدا کنید، موتور دیتابیس چطور از اسکن کامل فرار می‌کنه؟

حدود دوازده تا پونزده دقیقه ⁨Full Table Scan⁩، ساختار ⁨Index⁩، ⁨B-Tree⁩، کوئری‌های بازه‌ای، ایندکس‌های ترکیبی و ⁨Leftmost Prefix⁩، ⁨Covering Index⁩، هزینه‌ی نوشتن، ⁨Selectivity⁩، و تصمیم‌های ⁨Query Optimizer⁩ رو مرور می‌کنیم. تا ایندکس رو نه به‌عنوان جادو، به‌عنوان یه ساختار کمکی مرتب ببینید.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · 10 Million Rows</div>

# The Problem: Full Table Scans at Scale

<div class="sc-lead" style="font-size: 0.86rem"><code style="font-size: 0.88rem">SELECT * FROM users WHERE email = 'mia@mail.com';</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Table · users</div>
<div style="font-size: 1.4rem; color:#fecaca; font-weight:800; margin-top:0.4rem">10,000,000 rows</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Without an index, rows are examined one by one in insertion heap order.</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Sequential Disk Pages</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="8" y="20" width="70" height="44" rx="7" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
<text x="43" y="46" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page 1</text>
<rect x="90" y="20" width="70" height="44" rx="7" fill="rgba(251,113,133,0.28)" stroke="#fb7185" />
<text x="125" y="46" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page 2</text>
<rect x="172" y="20" width="70" height="44" rx="7" fill="rgba(251,113,133,0.22)" stroke="#fb7185" />
<text x="207" y="46" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page 3</text>
<rect x="254" y="20" width="70" height="44" rx="7" fill="rgba(148,163,184,0.16)" stroke="#64748b" />
<text x="289" y="46" text-anchor="middle" fill="#94a3b8" style="font-size: 11px" font-weight="700">…</text>
<ScArrow :x1="20" :y1="80" :x2="310" :y2="80" color="#fb7185" :width="2" />
<text x="165" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">scan until match or end</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Fine for tiny tables · expensive and unscalable at millions or billions of rows</div>
</div>
<!--
<div dir="rtl" lang="fa">

فرض کنید جدول ⁨users⁩ ده میلیون ردیف داره و این کوئری رو می‌زنید: ⁨SELECT * FROM users WHERE email = 'mia@mail.com'⁩. بدون ایندکس، موتور باید ردیف‌ها رو یکی‌یکی به ترتیب درج ⁨Heap⁩ بررسی کنه. یعنی صفحه‌های دیسک رو پشت‌سرهم بخونه، تا یا ایمیل رو پیدا کنه یا به ته جدول برسه.

روی نمودار ⁨Page 1⁩، ⁨Page 2⁩، ⁨Page 3⁩ و ادامه‌ی صفحه‌ها رو می‌بینید که اسکن ترتیبی می‌شن. برای جدول‌های خیلی کوچیک این کار قابل قبوله. ولی وقتی ردیف‌ها به میلیون و میلیارد می‌رسن، هر جست‌وجوی نقطه‌ای می‌تونه کل جدول رو لمس کنه و ⁨Throughput⁩ دیتابیس رو پایین بیاره. همین مقیاس، دلیل وجود ایندکسه.

</div>
-->

---
layout: default
class: sc
section: Index Basics
---

<div class="sc-kicker">Definition · Auxiliary Structure</div>

# What Is a Database Index?

<div class="sc-lead" style="font-size: 0.88rem">An index is a separate, auxiliary data structure — sorted keys plus row references.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Sorted Index on email</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="10" y="10" width="200" height="28" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="110" y="29" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">alice@… → row 7</text>
<rect x="10" y="48" width="200" height="28" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="110" y="67" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">bob@… → row 3</text>
<rect x="10" y="86" width="200" height="28" rx="6" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="110" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">carol@… → row 9</text>
<ScArrow :x1="220" :y1="24" :x2="270" :y2="24" color="#5eead4" :width="1.5" />
<ScArrow :x1="220" :y1="62" :x2="270" :y2="62" color="#5eead4" :width="1.5" />
<ScArrow :x1="220" :y1="100" :x2="270" :y2="100" color="#5eead4" :width="1.5" />
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Heap Table · users</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="40" y="10" width="260" height="28" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="170" y="29" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">row 1 · unordered</text>
<rect x="40" y="48" width="260" height="28" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="170" y="67" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">row 3 · bob@…</text>
<rect x="40" y="86" width="260" height="28" rx="6" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="170" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">row 7 · alice@…</text>
<text x="170" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">rows stay in no particular order</text>
</svg>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.45rem 0.85rem">
<pre style="margin:0; font-size:0.82rem; color:#a7f3d0; font-family: 'JetBrains Mono', monospace">CREATE INDEX idx_users_email ON users (email);</pre>
</div>
<!--
<div dir="rtl" lang="fa">

ایندکس یه ساختار داده‌ی جدا و کمکیه. خود داده‌ها داخل جدول ⁨Heap⁩ می‌مونن. ایندکس کلیدهای مرتب‌شده‌ی ستون رو به‌همراه ارجاع به ردیف نگه می‌داره. روی اسلاید ایندکس روی ⁨email⁩ رو می‌بینید. ⁨alice⁩ به ردیف هفت، ⁨bob⁩ به ردیف سه، ⁨carol⁩ به ردیف نه. در حالی که خود جدول ⁨users⁩ مرتب نیست.

دستور ساخت اینه: ⁨CREATE INDEX idx_users_email ON users (email)⁩. پیام کلیدی رو تکرار کنید. ترتیب ردیف‌های جدول عوض نمی‌شه. فقط یه مسیر دسترسی مرتب اضافه می‌شه که جست‌وجوی کلید رو از اسکن خطی به جست‌وجوی درختی تبدیل می‌کنه. بعداً می‌بینیم این مسیر دو مرحله‌ایه.

</div>
-->

---
layout: default
class: sc
section: Lookup
---

<div class="sc-kicker">Mechanism · Two Steps</div>

# The Two-Step Index Lookup

<div class="sc-lead" style="font-size: 0.88rem">Find the key in the index, then follow the row reference to fetch full table rows.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-2">

<g v-click class="sc-in" style="--d:.05s">
<rect x="10" y="70" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="85" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Query</text>
<text x="85" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">WHERE email = …</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="160" :y1="105" :x2="210" :y2="105" color="#5eead4" :width="2" flow />
<rect x="220" y="55" width="190" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="315" y="95" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Index on email</text>
<text x="315" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fast binary / tree search</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<ScArrow :x1="410" :y1="105" :x2="460" :y2="105" color="#5eead4" :width="2" flow />
<rect x="470" y="70" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="545" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Row Ref</text>
<text x="545" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">pointer / TID</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<ScArrow :x1="620" :y1="105" :x2="670" :y2="105" color="#5eead4" :width="2" flow />
<rect x="680" y="55" width="220" height="100" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="790" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Users Table</text>
<text x="790" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fetch full row → result</text>
</g>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Unless the index already covers needed columns, the table heap is still visited once.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مکانیزم استاندارد جست‌وجو دو مرحله‌ایه. مرحله‌ی یک: تو ایندکس روی ⁨email⁩ جست‌وجوی سریع درختی یا دودویی انجام می‌شه تا کلید منطبق پیدا بشه. مثلاً ⁨alice@example.com⁩. مرحله‌ی دو: ارجاع ردیف یا ⁨TID⁩ رو دنبال می‌کنید و ردیف کامل رو از جدول ⁨users⁩ می‌خونید. مگه اینکه ایندکس از قبل همه‌ی ستون‌های لازم رو پوشش داده باشه.

همین دو مرحله توضیح می‌ده چرا ایندکس معمولاً از ⁨Full Table Scan⁩ ارزون‌تره. به‌جای میلیون‌ها مقایسه‌ی ترتیبی، چند تا خوندن صفحه تو درخت دارید، به‌علاوه‌ی یه یا چند خوندن ردیف هدف. ولی اگه کوئری درصد بزرگی از جدول رو برگردونه، هزینه‌ی پرش‌های تصادفی به ⁨Heap⁩ می‌تونه از اسکن ترتیبی بیشتر بشه. این موضوع رو تو ⁨Selectivity⁩ و ⁨Optimizer⁩ برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: B-Tree
---

<div class="sc-kicker">Structure · Disk Pages</div>

# Anatomy of a B-Tree: Nodes and Pages

<div class="sc-lead" style="font-size: 0.88rem">B-tree / B+ tree is the relational default — many keys per node keep depth shallow.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Wide Nodes · High Fan-out</div>
<svg viewBox="0 0 400 180" class="sc-svg mt-2">
<rect x="140" y="8" width="120" height="32" rx="8" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="200" y="29" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Root</text>
<ScArrow :points="[[200,40],[200,55],[80,55],[80,70]]" color="#7dd3fc" :width="1.5" flow />
<ScArrow :points="[[200,40],[200,70]]" color="#7dd3fc" :width="1.5" flow />
<ScArrow :points="[[200,40],[200,55],[320,55],[320,70]]" color="#7dd3fc" :width="1.5" flow />
<rect x="30" y="70" width="100" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="150" y="70" width="100" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="270" y="70" width="100" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="200" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Intermediate pages</text>
<ScArrow :x1="80" :y1="98" :x2="80" :y2="112" color="#34d399" flow /><ScArrow :x1="200" :y1="98" :x2="200" :y2="112" color="#34d399" flow /><ScArrow :x1="320" :y1="98" :x2="320" :y2="112" color="#34d399" flow />
<rect x="10" y="112" width="120" height="36" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<rect x="140" y="112" width="120" height="36" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<rect x="270" y="112" width="120" height="36" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="200" y="166" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Leaf pages · hundreds of keys</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.62rem">Why Not Binary Trees?</div>
<div class="sc-list mt-3" style="gap: 0.35rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.6rem !important; font-size: 0.8rem">Binary tree: ~1 key per node</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.6rem !important; font-size: 0.8rem">B-tree: many keys per disk page</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.6rem !important; font-size: 0.8rem">Wide nodes → shallow depth</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.6rem !important; font-size: 0.8rem">Only 3–4 levels for millions of rows</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨B-Tree⁩ و ⁨B+ Tree⁩ پیش‌فرض دیتابیس‌های رابطه‌ای‌ان. برخلاف درخت دودویی که تقریباً یه کلید تو هر گره داره، ⁨B-Tree⁩ دیتابیس تعداد زیادی کلید رو داخل یه ⁨Node⁩ نگه می‌داره که هم‌اندازه‌ی ⁨Disk Page⁩ـه. گره‌های پهن یعنی ⁨Fan-out⁩ بالا، و ⁨Fan-out⁩ بالا یعنی عمق درخت کم می‌مونه. معمولاً فقط سه تا چهار سطح برای میلیون‌ها ردیف.

دیتابیس داده رو بلوک‌بلوک یا صفحه‌به‌صفحه می‌خونه. پس هزینه‌ی غالب، تعداد خوندن صفحه‌ست، نه تعداد مقایسه‌ی کلید تو پردازنده. وقتی صدها کلید تو یه صفحه جا بشن، با چند پرش صفحه‌ای به برگ می‌رسید. همین ایندکس رو برای جست‌وجوی نقطه‌ای عملی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Traversal
---

<div class="sc-kicker">Walkthrough · id = 500,000</div>

# Walking the B-Tree: User ID 500,000

<div class="sc-lead" style="font-size: 0.86rem">Each hop discards most of the remaining tree — grey pages are never read.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<!-- Root -->
<g v-click>
<rect x="360" y="8" width="200" height="40" rx="9" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="2" />
<text x="460" y="34" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Root · [300K | 700K]</text>
</g>
<!-- Level 2 guides -->
<ScArrow :points="[[460,48],[460,84]]" color="#7dd3fc" :width="2" flow />
<ScArrow :points="[[460,48],[460,68],[180,68],[180,84]]" color="#64748b" :width="1.2" dashed />
<ScArrow :points="[[460,48],[460,68],[740,68],[740,84]]" color="#64748b" :width="1.2" dashed />
<!-- Level 2 nodes -->
<g>
<rect x="100" y="84" width="160" height="36" rx="8" fill="rgba(71,85,105,0.35)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="180" y="107" text-anchor="middle" fill="#64748b" style="font-size: 12px">&lt; 300K</text>
<g v-click>
<rect x="380" y="84" width="160" height="36" rx="8" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" stroke-width="2" />
<text x="460" y="107" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">[450K | 550K]</text>
</g>
<rect x="660" y="84" width="160" height="36" rx="8" fill="rgba(71,85,105,0.35)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="740" y="107" text-anchor="middle" fill="#64748b" style="font-size: 12px">&gt; 700K</text>
</g>
<!-- Level 3 guides -->
<ScArrow :points="[[460,120],[460,156]]" color="#34d399" :width="2" flow />
<ScArrow :points="[[460,120],[460,140],[300,140],[300,156]]" color="#64748b" :width="1.2" dashed />
<ScArrow :points="[[460,120],[460,140],[620,140],[620,156]]" color="#64748b" :width="1.2" dashed />
<!-- Leaves -->
<g>
<rect x="220" y="156" width="160" height="36" rx="8" fill="rgba(71,85,105,0.3)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="300" y="179" text-anchor="middle" fill="#64748b" style="font-size: 12px">… 450K …</text>
<g v-click>
<rect x="380" y="156" width="160" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" />
<text x="460" y="179" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Leaf · 500K → row</text>
</g>
<rect x="540" y="156" width="160" height="36" rx="8" fill="rgba(71,85,105,0.3)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="620" y="179" text-anchor="middle" fill="#64748b" style="font-size: 12px">… 550K …</text>
</g>
<g v-click>
<text x="460" y="220" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">3 page reads · millions of rows narrowed away</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مثال دقیق منبع رو قدم‌به‌قدم برید. هدف پیدا کردن ⁨id = 500,000⁩ـه. سطح یک، ریشه با ⁨[300K | 700K]⁩، فرزند میانی رو انتخاب می‌کنه، چون پانصدهزار بین سیصد و هفتصد هزاره. صفحه‌های خاکستری دو طرف اصلاً خونده نمی‌شن.

سطح دو با ⁨[450K | 550K]⁩ بازه رو باز هم تنگ می‌کنه و باز شاخه‌ی میانی انتخاب می‌شه. سطح سه برگه. ⁨500K⁩ پیدا می‌شه و مستقیم به ردیف اشاره می‌کنه. پیام عملی: هر پرش بخش بزرگی از درخت باقی‌مونده رو دور می‌ریزه. میلیون‌ها رکورد با فقط سه یا چهار خوندن صفحه جست‌وجو می‌شن. این همون قدرت ⁨B-Tree⁩ تو مقیاسه.

</div>
-->

---
layout: default
class: sc
section: Ranges
---

<div class="sc-kicker">Ordered Leaves · Ranges</div>

# Range Queries and Ordered Traversal

<div class="sc-lead" style="font-size: 0.82rem"><code style="font-size: 0.84rem">SELECT * FROM orders WHERE created_at BETWEEN '2026-01-01' AND '2026-01-31';</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Mechanism</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="10" y="30" width="90" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="55" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Jan 01</text>
<ScArrow :x1="100" :y1="50" :x2="130" :y2="50" color="#34d399" :width="2" />
<rect x="130" y="30" width="90" height="40" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="175" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Jan …</text>
<ScArrow :x1="220" :y1="50" :x2="250" :y2="50" color="#34d399" :width="2" />
<rect x="250" y="30" width="90" height="40" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="295" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Jan 31</text>
<ScArrow :x1="340" :y1="50" :x2="370" :y2="50" color="#64748b" :width="1.5" dashed />
<text x="200" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">seek once · scan neighboring leaves</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem">Also Useful For</div>
<table class="sc-table flat mt-2" style="font-size: 0.78rem">
<thead><tr><th>Pattern</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="color:#fde68a">Equality</td><td><code>=</code></td></tr>
<tr><td style="color:#bae6fd">Ranges</td><td><code>&lt; &gt; BETWEEN</code></td></tr>
<tr><td style="color:#99f6e4">Prefix</td><td><code>LIKE 'Al%'</code></td></tr>
<tr><td style="color:#a7f3d0">Sorting</td><td><code>ORDER BY</code></td></tr>
</tbody>
</table>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کوئری بازه‌ای روی سفارش‌های ژانویه رو توضیح بدید. ⁨created_at BETWEEN '2026-01-01' AND '2026-01-31'⁩. مکانیزم ⁨B-Tree⁩ اینه که یه بار برای تاریخ شروع تو درخت جست‌وجو می‌کنه، ⁨Jan 01⁩، بعد روی برگ‌های همسایه به‌صورت ترتیبی جلو می‌ره تا به ⁨Jan 31⁩ برسه. لینک افقی بین برگ‌ها همین اسکن ترتیبی رو ممکن می‌کنه.

برای همین ⁨B-Tree⁩ فقط برای تساوی نیست. برای بازه‌ها، پیشوندهایی مثل ⁨LIKE 'Al%'⁩، و مرتب‌سازی با ⁨ORDER BY⁩ هم مفیده، وقتی ایندکس هم‌راستا باشه. بدون اینکه موتور مجبور بشه کل نتیجه رو جداگانه تو حافظه ⁨sort⁩ کنه. ترتیب فیزیکی کلیدها تو برگ، کار مرتب‌سازی رو تقریباً رایگان می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Composite
---

<div class="sc-kicker">Multi-Column · Order Matters</div>

# Composite Indexes and Column Order

<div class="sc-lead" style="font-size: 0.84rem"><code style="font-size: 0.86rem">CREATE INDEX idx_orders_cust_created ON orders (customer_id, created_at);</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Nested Sort Order</div>
<svg viewBox="0 0 400 160" class="sc-svg mt-2">
<rect x="20" y="10" width="360" height="44" rx="9" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="200" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">customer_id = 42 · dates ↑</text>
<rect x="40" y="66" width="100" height="32" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="90" y="87" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">Jan 02</text>
<rect x="150" y="66" width="100" height="32" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="200" y="87" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">Jan 15</text>
<rect x="260" y="66" width="100" height="32" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="310" y="87" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">Feb 01</text>
<rect x="20" y="112" width="360" height="36" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="200" y="135" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">then customer_id = 43 · …</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Not Equivalent</div>
<div style="margin-top: 0.85rem; font-size: 0.92rem; line-height: 1.55">
<div style="color:#bae6fd; font-family: 'JetBrains Mono', monospace; font-size: 0.8rem">(customer_id, created_at)</div>
<div style="text-align:center; color:#fecaca; font-weight:800; margin: 0.55rem 0">≠</div>
<div style="color:#fde68a; font-family: 'JetBrains Mono', monospace; font-size: 0.8rem">(created_at, customer_id)</div>
</div>
<div class="sc-card-sub mt-3" style="font-size: 0.74rem">Primary sort key first; secondary key only within each primary group.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایندکس چندستونه مثل ⁨(customer_id, created_at)⁩ اول بر اساس ⁨customer_id⁩ مرتب می‌شه، و داخل هر مشتری ⁨created_at⁩ به‌صورت زمانی مرتبه. روی نمودار، مشتری چهل‌ودو با تاریخ‌های ژانویه و فوریه پشت‌سرهم دیده می‌شه. بعد نوبت مشتری چهل‌وسه است. همین ساختار اجازه می‌ده فیلتر روی مشتری و مرتب‌سازی روی تاریخ رو تو یه عبور انجام بدید.

قاعده‌ی حیاتی: ⁨(customer_id, created_at)⁩ معادل ⁨(created_at, customer_id)⁩ نیست. ترتیب ستون‌ها مسیر دسترسی رو تعریف می‌کنه. اگه کوئری‌های غالب‌تون «سفارش‌های یه مشتری تو بازه‌ی زمانی»ـه، مشتری باید ستون پیشرو باشه. اگه برعکس باشه، ایندکس دیگه‌ای می‌خواید.

</div>
-->

---
layout: default
class: sc
section: Prefix
---

<div class="sc-kicker">Rule · Leftmost Prefix</div>

# The Leftmost Prefix Rule

<div class="sc-lead" style="font-size: 0.88rem">Index <code>(country, city, created_at)</code> — leading columns must participate for efficient use.</div>

<table class="sc-table mt-2" style="font-size: 0.8rem">
<thead>
<tr>
<th style="width: 48%">Filter Pattern</th>
<th style="width: 26%">Uses Index?</th>
<th>Why</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td><code>country</code></td>
<td class="up" style="color:#a7f3d0">Efficient</td>
<td>Leading column</td>
</tr>
<tr v-click>
<td><code>country AND city</code></td>
<td class="up" style="color:#a7f3d0">Efficient</td>
<td>First 2 columns</td>
</tr>
<tr v-click>
<td><code>country, city, AND created_at</code></td>
<td class="up" style="color:#a7f3d0">Efficient</td>
<td>All 3 columns</td>
</tr>
<tr v-click>
<td><code>city</code> alone</td>
<td class="out" style="color:#fecaca">Usually NOT</td>
<td>Skips leading column</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem">
<svg viewBox="0 0 880 54" class="sc-svg">

<rect x="20" y="8" width="200" height="38" rx="9" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="120" y="33" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Country</text>
<ScArrow :x1="220" :y1="27" :x2="255" :y2="27" color="#5eead4" :width="2" flow />
<rect x="260" y="8" width="200" height="38" rx="9" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="360" y="33" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">City</text>
<ScArrow :x1="460" :y1="27" :x2="495" :y2="27" color="#5eead4" :width="2" flow />
<rect x="500" y="8" width="200" height="38" rx="9" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="600" y="33" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Date</text>
<text x="780" y="33" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">skip → scatter</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

اصل ⁨Leftmost Prefix⁩ رو با ایندکس ⁨(country, city, created_at)⁩ توضیح بدید. فیلتر فقط روی ⁨country⁩ کارآمده، چون ستون پیشروئه. ⁨country AND city⁩ دو ستون اول رو مصرف می‌کنه و کارآمد می‌مونه. هر سه ستون با هم هم مسیر کامل رو می‌گیرن.

ولی فیلتر فقط روی ⁨city⁩ معمولاً کارآمد نیست، چون ستون پیشرو رو رد کردید و مدخل‌های منطبق تو درخت پراکنده‌ان. بعضی موتورها ⁨Skip Scan⁩ دارن، ولی روش حساب نکنید مگر مطمئن باشید پشتیبانی می‌شه. پیام طراحی: ستون‌هایی رو جلو بذارید که تو ⁨WHERE⁩ بیشترین تکرار رو دارن و بدون اونا کوئری معنا نداره.

</div>
-->

---
layout: default
class: sc
section: Covering
---

<div class="sc-kicker">Index-Only · INCLUDE</div>

# Covering Indexes (Index-Only Scans)

<div class="sc-lead" style="font-size: 0.82rem"><code style="font-size: 0.84rem">SELECT email, signup_date FROM users WHERE id = 123;</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.62rem">A · Index → Table Heap</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="20" y="20" width="120" height="44" rx="9" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="80" y="47" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Index (id)</text>
<ScArrow :x1="140" :y1="42" :x2="190" :y2="42" color="#fb7185" :width="2" />
<rect x="190" y="20" width="150" height="44" rx="9" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="265" y="47" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Fetch Heap Row</text>
<text x="180" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">extra random I/O</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem">B · Index-Only Scan</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="70" y="20" width="220" height="56" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.8" />
<text x="180" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Index holds id + INCLUDE cols</text>
<text x="180" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">email · signup_date</text>
<text x="180" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">no heap lookup</text>
</svg>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem">
<pre style="margin:0; font-size:0.8rem; color:#99f6e4; font-family: 'JetBrains Mono', monospace">CREATE INDEX idx_users_cover ON users (id) INCLUDE (email, signup_date);</pre>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Covering Index⁩ وقتی معنا داره که ایندکس همه‌ی ستون‌های لازم کوئری رو داشته باشه و موتور بتونه بدون مراجعه به ⁨Heap⁩ جواب بده. یعنی ⁨Index-Only Scan⁩. برای کوئری ⁨SELECT email, signup_date … WHERE id = 123⁩، ایندکس معمولی روی ⁨id⁩ فقط کلید و اشاره‌گر داره. پس هنوز باید ردیف جدول رو بخونه.

تو ⁨PostgreSQL⁩ می‌تونید با ⁨INCLUDE (email, signup_date)⁩ ستون‌های پوششی رو اضافه کنید، بدون اینکه بخشی از کلید مرتب‌سازی باشن. مسیر ب روی اسلاید نشون می‌ده کل پاسخ از خود ایندکس حل می‌شه. هزینه‌ی مصالحه: ایندکس پهن‌تر می‌شه، فضای بیشتری می‌گیره، و قوانین ⁨Visibility⁩ موتور ممکنه گاهی هنوز به جدول سر بزنه. ولی برای کوئری‌های پرتکرار خوندنی، حذف ⁨Heap Lookup⁩ خیلی ارزشمنده.

</div>
-->

---
layout: default
class: sc
section: Write Cost
---

<div class="sc-kicker">Amplification · 1 → 4</div>

# The Hidden Costs: Indexes Are Not Free

<div class="sc-lead" style="font-size: 0.88rem">One logical INSERT becomes multiple physical writes across the table and every index.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g v-click>
<rect x="20" y="70" width="150" height="60" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="95" y="105" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">INSERT</text>
</g>
<g v-click>
<ScArrow :x1="170" :y1="85" :x2="230" :y2="85" color="#fb7185" :width="2" />
<ScArrow :x1="170" :y1="100" :x2="230" :y2="100" color="#7dd3fc" :width="2" />
<ScArrow :x1="170" :y1="115" :x2="230" :y2="115" color="#5eead4" :width="2" />
<ScArrow :x1="170" :y1="130" :x2="230" :y2="130" color="#34d399" :width="2" />
</g>
<g v-click>
<rect x="240" y="18" width="200" height="42" rx="9" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="340" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">users table</text>
<rect x="240" y="72" width="200" height="42" rx="9" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="340" y="99" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">idx_users_email</text>
<rect x="240" y="126" width="200" height="42" rx="9" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="340" y="153" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">idx_users_signup_date</text>
<rect x="480" y="72" width="240" height="42" rx="9" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="600" y="99" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">idx_users_country_city</text>
<ScArrow :x1="440" :y1="93" :x2="480" :y2="93" color="#34d399" :width="2" />
</g>
<g v-click>
<rect x="760" y="70" width="140" height="60" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="830" y="95" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">4 writes</text>
<text x="830" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">1 logical op</text>
</g>
</svg>

<div v-click class="sc-card bad mt-1" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:600">Write cost · storage footprint · buffer cache pressure · migration locks</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایندکس رایگان نیست. یه ⁨INSERT⁩ منطقی می‌تونه به چند نوشتن فیزیکی تبدیل بشه. نوشتن تو جدول ⁨users⁩، به‌علاوه‌ی آپدیت ⁨idx_users_email⁩، ⁨idx_users_signup_date⁩، و ⁨idx_users_country_city⁩. یعنی از یه عملیات منطقی به چهار نوشتن فیزیکی می‌رسید. روی نمودار همین ⁨Write Amplification⁩ یک‌به‌چهار رو می‌بینید.

علاوه بر هزینه‌ی نوشتن، ایندکس‌ها فضای دیسک می‌گیرن، با داده‌ی جدول سر حافظه‌ی ⁨Buffer Cache⁩ رقابت می‌کنن، و ساخت یا بازسازی‌شون تو مهاجرت می‌تونه قفل ایجاد کنه. پیام صریح: خوندن رو سریع‌تر می‌کنید به قیمت نوشتن و حافظه. ایندکس کردن همه‌ی ستون‌ها معمولاً عملکرد رو خراب می‌کنه، بهترش نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Selectivity
---

<div class="sc-kicker">Filter Power · Cardinality</div>

# Selectivity: When an Index Helps (or Doesn't)

<div class="sc-lead" style="font-size: 0.88rem">Selectivity = how effectively a column distinguishes between rows.</div>

<table class="sc-table mt-2" style="font-size: 0.8rem">
<thead>
<tr>
<th>Column</th>
<th>Selectivity</th>
<th>Optimizer Tendency</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="color:#bae6fd"><code>email</code></td>
<td class="up" style="color:#a7f3d0">High · unique / near-unique</td>
<td>Index highly effective</td>
</tr>
<tr v-click>
<td style="color:#fde68a"><code>account_status</code></td>
<td class="out" style="color:#fecaca">Low · e.g. 9M active / 10M</td>
<td>Index usually ineffective</td>
</tr>
<tr v-click>
<td style="color:#c7d2fe"><code>is_deleted</code></td>
<td class="out" style="color:#fecaca">Boolean / flags · weak alone</td>
<td>Often sequential scan wins</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Low selectivity → millions of random row fetches can beat a sequential scan</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Selectivity⁩ یعنی ستون چقدر خوب ردیف‌ها رو از هم جدا می‌کنه. ⁨email⁩ معمولاً یکتا یا نزدیک به یکتاست. ایندکس روش خیلی مؤثره و برای پیدا کردن ⁨mia@mail.com⁩ یا ⁨alice@example.com⁩ عالیه. در مقابل، ⁨account_status⁩ رو در نظر بگیرید که از ده میلیون ردیف، نه میلیون ⁨active⁩ هستن. انتخاب‌پذیری خیلی پایینه.

اگه به ایندکس وضعیت حساب تکیه کنید، ممکنه میلیون‌ها اشاره‌گر بگیرید و بعد میلیون‌ها خوندن تصادفی ردیف انجام بدید. تو این حالت ⁨Optimizer⁩ اغلب اسکن ترتیبی رو ارزون‌تر می‌دونه. پرچم‌هایی مثل ⁨is_deleted⁩ به‌تنهایی معمولاً ضعیف‌ان. ایندکس وقتی می‌درخشه که فیلتر بخش کوچیکی از جدول رو جدا کنه.

</div>
-->

---
layout: default
class: sc
section: Optimizer
---

<div class="sc-kicker">Planner · Cost Model</div>

# Why the Query Optimizer Ignores an Index

<div class="sc-lead" style="font-size: 0.86rem">The optimizer estimates cost and picks the plan with the least expected work.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Index Often Ignored When</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Query matches a large % of the table</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Table is very small</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Filter skips the index prefix</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Table statistics are stale</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Decision</div>
<svg viewBox="0 0 360 150" class="sc-svg mt-1">
<rect x="100" y="8" width="160" height="32" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="180" y="29" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Optimizer</text>
<ScArrow :points="[[180,40],[180,56],[80,56],[80,72]]" color="#fb7185" :width="2" />
<ScArrow :points="[[180,40],[180,56],[280,56],[280,72]]" color="#34d399" :width="2" flow />
<rect x="10" y="72" width="140" height="44" rx="9" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="80" y="99" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Seq Scan</text>
<rect x="210" y="72" width="140" height="44" rx="9" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="280" y="99" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Index Scan</text>
<text x="180" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">least expected work wins</text>
</svg>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<pre style="margin:0; font-size:0.82rem; color:#a7f3d0; font-family: 'JetBrains Mono', monospace">EXPLAIN SELECT ...;</pre>
</div>
<!--
<div dir="rtl" lang="fa">

وجود ایندکس تضمین استفاده از اون نیست. ⁨Query Optimizer⁩ هزینه رو تخمین می‌زنه و طرحی رو برمی‌گزینه که کمترین کار مورد انتظار رو داره. چهار حالت رایج نادیده گرفتن ایندکس: کوئری درصد بزرگی از جدول رو برمی‌گردونه. جدول خیلی کوچیکه و اسکن ترتیبی ارزون‌تره. فیلتر با پیشوند ایندکس جور نیست. یا آمار جدول کهنه‌ست و تخمین اشتباه می‌شه.

برای تشخیص، ⁨EXPLAIN SELECT ...;⁩ رو اجرا کنید و ببینید موتور ⁨Seq Scan⁩ انتخاب کرده یا ⁨Index Scan⁩. این عادت مهندسی جلوی حدس زدن کور رو می‌گیره. ایندکس ساختید، ولی تا وقتی پلن رو نبینید نمی‌دونید واقعاً استفاده می‌شه یا نه.

</div>
-->

---
layout: default
class: sc
section: Constraints
---

<div class="sc-kicker">Integrity · Fast Paths</div>

# Primary Keys and Unique Constraints

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Primary Key</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Database automatically creates an index to enforce uniqueness and fast lookups like <code>WHERE id = ?</code>.</div>
<svg viewBox="0 0 340 80" class="sc-svg mt-2">
<rect x="20" y="18" width="120" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="80" y="43" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">PK Index</text>
<ScArrow :x1="140" :y1="38" :x2="190" :y2="38" color="#5eead4" :width="2" />
<rect x="190" y="18" width="130" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="255" y="43" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Row Hit</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem">Unique Constraint</div>
<pre style="margin:0.55rem 0 0; font-size:0.72rem; color:#a7f3d0; font-family: 'JetBrains Mono', monospace; white-space: pre-wrap">ALTER TABLE users
  ADD CONSTRAINT unique_email
  UNIQUE (email);</pre>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Fast lookup path + immediate uniqueness checks on write.</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Dual benefit: read acceleration and write-time integrity enforcement</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید اصلی تقریباً همیشه با یه ایندکس یکتا همراهه که دیتابیس خودش می‌سازه. هم برای تضمین یکتایی، هم برای جست‌وجوی سریع ⁨WHERE id = ?⁩. قیود یکتا هم همین‌طورن. مثلاً ⁨ALTER TABLE users ADD CONSTRAINT unique_email UNIQUE (email)⁩ یه ایندکس یکتا پشت صحنه ایجاد می‌کنه.

مزیت دوگانه رو تأکید کنید. مسیر خوندن سریع، به‌علاوه‌ی بررسی فوری یکتایی هنگام نوشتن. اگه ایمیل تکراری درج بشه، موتور با جست‌وجوی ایندکس بلافاصله تضاد رو می‌بینه. لازم نیست کل جدول رو اسکن کنه. برای همین تو طراحی رابطه‌ای، ⁨Primary Key⁩ و ⁨Unique⁩ فقط قواعد کسب‌وکار نیستن. مسیرهای دسترسی فیزیکی هم هستن.

</div>
-->

---
layout: default
class: sc
section: Strategy
---

<div class="sc-kicker">Practice · Add or Drop</div>

# Strategic Indexing: What to Index &amp; What to Drop

<div class="sc-lead" style="font-size: 0.86rem">Good candidates: frequent WHERE, JOIN, ORDER BY, and range columns.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Golden Rules</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Equality first, then range, then sort cols</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Check if a composite already covers the lead</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Measure with EXPLAIN before and after</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">Monitor usage · drop unused / redundant</div>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem">Before CREATE INDEX</div>
<svg viewBox="0 0 360 168" class="sc-svg mt-1">
<rect x="40" y="8" width="280" height="28" rx="7" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="180" y="27" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">1 · Hot query?</text>
<ScArrow :x1="180" :y1="36" :x2="180" :y2="48" color="#64748b" />
<rect x="40" y="48" width="280" height="28" rx="7" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="180" y="67" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">2 · Selective enough?</text>
<ScArrow :x1="180" :y1="76" :x2="180" :y2="88" color="#64748b" />
<rect x="40" y="88" width="280" height="28" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="180" y="107" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">3 · EXPLAIN baseline</text>
<ScArrow :x1="180" :y1="116" :x2="180" :y2="128" color="#64748b" />
<rect x="40" y="128" width="280" height="28" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="180" y="147" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">4 · Create · re-measure · prune</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

قواعد عملی طراحی ایندکس رو جمع کنید. کاندیدهای خوب: ستون‌هایی که تو ⁨WHERE⁩، ⁨JOIN⁩، ⁨ORDER BY⁩ و بازه‌ها زیاد ظاهر می‌شن. قواعد طلایی: اول فیلتر تساوی، بعد بازه، بعد ستون‌های مرتب‌سازی. قبل از ساخت ایندکس جدید ببینید آیا یه ایندکس ترکیبی موجود همون ستون پیشرو رو پوشش می‌ده. با ⁨EXPLAIN⁩ قبل و بعد اندازه بگیرید. و ایندکس‌های بلااستفاده یا تکراری رو پایش کنید و حذف کنید.

چک‌لیست روی اسلاید همون جریان تصمیم مهندسه. آیا کوئری داغه؟ آیا انتخاب‌پذیری کافی هست؟ خط پایه رو با ⁨EXPLAIN⁩ بگیرید. بعد بساز، دوباره اندازه بگیرید، و هرس کنید. حدس زدن بدون اندازه‌گیری دشمن ⁨production⁩ـه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Synthesis</div>

# Summary: Access Paths, Not Magic

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800">Table + Index</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Data lives in the table; indexes provide sorted auxiliary paths</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800">Shallow B-Trees</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">3–4 levels for millions of rows via wide page nodes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800">Leftmost Prefix</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Composite indexes demand strict leading-column discipline</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:800">Covering Trade-off</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Skip heap lookups — pay with wider index storage</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.55rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Balance read speed against write overhead, selectivity, and storage</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی معماری رو یک‌جا ببندید. داده تو جدول زندگی می‌کنه. ایندکس‌ها مسیرهای کمکی مرتب‌ان. ⁨B-Tree⁩ با گره‌های پهن عمق رو تو سه تا چهار سطح نگه می‌داره. ایندکس ترکیبی بدون رعایت ⁨Leftmost Prefix⁩ مسیر شکسته می‌سازه. ⁨Covering Index⁩ مراجعه به جدول رو حذف می‌کنه، ولی ایندکس رو پهن‌تر می‌کنه.

تو ⁨production⁩ همیشه تعادل رو ببینید. سرعت خوندن در برابر سربار نوشتن، ⁨Selectivity⁩، و فضای ذخیره‌سازی. ایندکس خوب همون ایندکسیه که کوئری داغ رو ارزون می‌کنه، توسط ⁨EXPLAIN⁩ تأیید می‌شه، و هزینه‌ی نوشتنش قابل قبوله. نه ایندکسی که روی هر ستون از روی عادت ساخته شده باشه. تا جلسه‌ی بعد موفق باشید.

</div>
-->
