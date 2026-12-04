---
theme: default
title: Database Types
info: |
  Database Types — System Design Fundamentals, Session 52.
  A Persian-narrated educational video covering why workloads need different
  database models; relational, key-value, document, wide-column, graph,
  time-series, search, and vector databases; how to choose from query patterns
  and correctness needs; polyglot persistence costs; and a practical starting
  point with a relational default.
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
duration: 18min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Database Types
  ogDescription: Match database models to workloads — strengths, trade-offs, and when to combine systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 44%">
<div class="sc-kicker">System Design Foundations · Session 52</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Database Types</h1>
<div class="mt-3 text-base muted leading-snug">Which database fits <b style="color:#99f6e4">each part</b> of a system?</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Workloads</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Models</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Trade-offs</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="160" y="18" width="180" height="52" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="250" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Application</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M200 70 V98" stroke="#94a3b8" stroke-width="1.8" />
<path d="M250 70 V98" stroke="#94a3b8" stroke-width="1.8" />
<path d="M300 70 V98" stroke="#94a3b8" stroke-width="1.8" />
<path d="M160 98 H340" stroke="#94a3b8" stroke-width="1.8" />
<path d="M160 98 V118" stroke="#94a3b8" stroke-width="1.8" />
<path d="M250 98 V118" stroke="#94a3b8" stroke-width="1.8" />
<path d="M340 98 V118" stroke="#94a3b8" stroke-width="1.8" />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="118" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="100" y="148" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Orders</text>
<text x="100" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">correctness</text>
<rect x="190" y="118" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="250" y="148" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Sessions</text>
<text x="250" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">key lookup</text>
<rect x="340" y="118" width="120" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="400" y="148" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Search</text>
<text x="400" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">relevance</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="160" y="220" width="180" height="56" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="250" y="245" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Metrics</text>
<text x="250" y="265" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">time-window queries</text>
<path d="M250 188 V220" stroke="#94a3b8" stroke-width="1.8" />
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاه‌ودوم. موضوع امروز ⁨Database Types⁩ است: برای هر بخش از سیستم، کدام پایگاه داده مناسب است؟

روی اسلاید یک اپلیکیشن را ببینید که هم‌زمان چند نیاز داده‌ای متفاوت دارد: سفارش‌ها و صحت تراکنش، نشست‌ها با جستجوی کلید، جستجوی محصول با رتبه‌بندی مرتبط‌بودن، و متریک‌ها با پرسش‌های بازه‌ی زمانی. یک مدل واحد همیشه بهترین پاسخ نیست.

در حدود هجده دقیقه انواع اصلی پایگاه‌ها، نقاط قوت و محدودیت‌ها، و یک راهنمای عملی برای انتخاب را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Motivation</div>

# One Application, Different Workloads

<div class="sc-lead">An e-commerce system asks different questions of its data.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Users · orders · payments</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Correctness</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Transactions, joins, integrity constraints</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">Sessions · carts</div>
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Key lookups</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Known ID → fast get / set, often with TTL</div>
</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Product search</div>
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">Relevance ranking</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Text match, filters, stemming, fuzzy results</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Request metrics</div>
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Time-window queries</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Append-heavy writes + range aggregations</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Different query patterns → different database strengths</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک فروشگاه آنلاین را در نظر بگیرید. کاربران، سفارش‌ها و پرداخت‌ها به صحت نیاز دارند: ⁨Transaction⁩، ⁨Join⁩، و قیود یکپارچگی. نشست‌ها و سبد خرید معمولاً با یک کلید شناخته‌شده بازیابی می‌شوند و اغلب ⁨TTL⁩ دارند.

جستجوی محصول روی مرتبط‌بودن کار می‌کند: تطبیق متن، فیلتر، ریشه‌یابی، و نتایج تقریبی. متریک درخواست‌ها نوشتن سنگین و پرسش روی بازه‌ی زمانی می‌خواهند.

با یک کلیک پیام اصلی را نشان دهید: الگوی پرسش متفاوت، قدرت پایگاه متفاوت. این انگیزه‌ی کل جلسه است.

</div>
-->

---
layout: default
class: sc
section: Map
---

<div class="sc-kicker">Landscape</div>

# A Map of Database Types

<div class="sc-lead" style="font-size: 0.95rem">Categories help reason about trade-offs — they are not rigid, exclusive boxes.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.52rem">Relational</div>
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Tables & SQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">PostgreSQL · MySQL</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.65rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">Non-relational</div>
<div class="sc-list mt-1" style="font-size: 0.68rem; gap: 0.15rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Key-value — Redis, Memcached, DynamoDB</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Document — MongoDB, Couchbase</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Wide-column — Cassandra, HBase, Bigtable</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Graph — Neo4j, Neptune</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.5rem 0.65rem; border-color: rgba(168,85,247,0.4)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Specialized</div>
<div class="sc-list mt-1" style="font-size: 0.68rem; gap: 0.15rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Time-series — InfluxDB, TimescaleDB, Prometheus</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Search — Elasticsearch, OpenSearch</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.68rem">Vector — Pinecone, Milvus, Weaviate, pgvector</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.8rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.76rem; color:#bae6fd; font-weight:600">Overlap is normal: PostgreSQL can store JSON, do full-text search, and add vector indexes via extensions; DynamoDB can act like a document store.</div>
</div>
<!--
<div dir="rtl" lang="fa">

نقشه‌ی انواع: رابطه‌ای با جداول و ⁨SQL⁩؛ غیررابطه‌ای شامل کلید-مقدار، سند، ستون‌پهن، و گراف؛ و تخصصی شامل سری‌زمانی، جستجو، و برداری. برای هر دسته مثال‌های فصل را بگویید.

با یک کلیک یادآوری هم‌پوشانی را نشان دهید: ⁨PostgreSQL⁩ می‌تواند ⁨JSON⁩، جستجوی متنی، و ایندکس برداری از طریق ⁨Extension⁩ داشته باشد؛ ⁨DynamoDB⁩ می‌تواند شبیه فروشگاه سند رفتار کند. دسته‌ها ابزار فکر کردن به ⁨Trade-off⁩ هستند، نه جعبه‌های سخت و جدا.

</div>
-->

---
layout: default
class: sc
section: Relational
---

<div class="sc-kicker">Relational · Model</div>

# Tables and Relationships

<div class="sc-lead">Rows, columns, a fixed schema, and foreign keys that link tables.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="360" height="180" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
<text x="220" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">users</text>
<rect x="70" y="78" width="300" height="32" rx="6" fill="rgba(42,63,92,0.9)" stroke="#5b7394" />
<text x="100" y="99" fill="#93a6bd" style="font-size: 12px" font-weight="700">id</text>
<text x="180" y="99" fill="#93a6bd" style="font-size: 12px" font-weight="700">name</text>
<text x="280" y="99" fill="#93a6bd" style="font-size: 12px" font-weight="700">email</text>
<rect x="70" y="120" width="300" height="28" rx="5" fill="rgba(21,35,56,0.9)" />
<text x="100" y="139" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">1</text>
<text x="180" y="139" fill="#d5e0ee" style="font-size: 12px">Ada</text>
<text x="280" y="139" fill="#d5e0ee" style="font-size: 12px">ada@…</text>
<rect x="70" y="154" width="300" height="28" rx="5" fill="rgba(21,35,56,0.9)" />
<text x="100" y="173" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">2</text>
<text x="180" y="173" fill="#d5e0ee" style="font-size: 12px">Lin</text>
<text x="280" y="173" fill="#d5e0ee" style="font-size: 12px">lin@…</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M410 145 H470" stroke="#5eead4" stroke-width="2.2" />
<polygon points="470,140 482,145 470,150" fill="#5eead4" />
<text x="445" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">FK</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="500" y="30" width="380" height="180" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
<text x="690" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">orders</text>
<rect x="530" y="78" width="320" height="32" rx="6" fill="rgba(42,63,92,0.9)" stroke="#5b7394" />
<text x="555" y="99" fill="#93a6bd" style="font-size: 12px" font-weight="700">id</text>
<text x="620" y="99" fill="#5eead4" style="font-size: 12px" font-weight="700">user_id</text>
<text x="730" y="99" fill="#93a6bd" style="font-size: 12px" font-weight="700">total</text>
<rect x="530" y="120" width="320" height="28" rx="5" fill="rgba(21,35,56,0.9)" />
<text x="555" y="139" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">101</text>
<text x="635" y="139" fill="#99f6e4" style="font-size: 12px" class="sc-mono">1</text>
<text x="730" y="139" fill="#d5e0ee" style="font-size: 12px">42.00</text>
<rect x="530" y="154" width="320" height="28" rx="5" fill="rgba(21,35,56,0.9)" />
<text x="555" y="173" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">102</text>
<text x="635" y="173" fill="#99f6e4" style="font-size: 12px" class="sc-mono">1</text>
<text x="730" y="173" fill="#d5e0ee" style="font-size: 12px">19.50</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.4rem 0.8rem; text-align: center">
<div style="font-size: 0.8rem; color:#d5e0ee"><span class="sc-mono" style="color:#99f6e4">SQL</span> filters, joins, groups, and aggregates across related tables</div>
</div>
<!--
<div dir="rtl" lang="fa">

در مدل رابطه‌ای داده در جداول با ردیف و ستون و یک ⁨Schema⁩ ثابت نگه داشته می‌شود. کلید خارجی ارتباط می‌سازد: در مثال، ⁨orders.user_id⁩ به کاربر اشاره می‌کند. دو سفارش به کاربر ⁨Ada⁩ با شناسه‌ی ۱ وصل شده‌اند.

⁨SQL⁩ زبان پرسش است: فیلتر، ⁨Join⁩، گروه‌بندی و تجمیع روی جداول مرتبط. این پایه‌ی فهم قدرت و محدودیت پایگاه‌های رابطه‌ای است.

</div>
-->

---
layout: default
class: sc
section: Relational
---

<div class="sc-kicker">Relational · Strengths</div>

# Why Relational Databases Are a Common Default

<div class="sc-lead">Transactions, flexible querying, data integrity, and mature operations.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">1 · Create order</text>
<text x="140" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">insert row</text>
<path d="M250 75 H300" stroke="#94a3b8" stroke-width="2" />
<polygon points="300,70 312,75 300,80" fill="#94a3b8" />
</g>
<g class="sc-in" style="--d:.1s">
<rect x="320" y="40" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="420" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 · Reduce stock</text>
<text x="420" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">update inventory</text>
<path d="M530 75 H580" stroke="#94a3b8" stroke-width="2" />
<polygon points="580,70 592,75 580,80" fill="#94a3b8" />
</g>
<g class="sc-in" style="--d:.14s">
<rect x="600" y="40" width="200" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="700" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">3 · Record payment</text>
<text x="700" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">insert payment</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="200" y="140" width="220" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="310" y="167" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">COMMIT — all done</text>
<rect x="460" y="140" width="220" height="42" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
<text x="570" y="167" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">ROLLBACK — none kept</text>
</g>
</svg>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.76rem; color:#99f6e4; font-weight:700">Flexible queries</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.76rem; color:#fde68a; font-weight:700">Integrity constraints</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.76rem; color:#e9d5ff; font-weight:700">Mature operations</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چرا رابطه‌ای نقطه‌ی شروع رایج است؟ ⁨Transaction⁩، پرسش منعطف، یکپارچگی داده، و عملیات بالغ. جریان سفارش را ببینید: ساخت سفارش، کاهش موجودی، ثبت پرداخت. یا همه‌چیز با ⁨COMMIT⁩ ثبت می‌شود، یا با ⁨ROLLBACK⁩ هیچ‌کدام نمی‌ماند—نمایش با کلیک.

در کنار آن، ⁨SQL⁩ برای پرسش‌های متنوع، قیود یکپارچگی برای جلوگیری از داده ناسازگار، و ابزار و تجربه عملیاتی بالغ، پایگاه رابطه‌ای را برای خیلی از اپلیکیشن‌ها انتخاب پیش‌فرض می‌کند.

</div>
-->

---
layout: default
class: sc
section: Relational
---

<div class="sc-kicker">Relational · Limits</div>

# Relational Trade-Offs

<div class="sc-lead">Still capable of storing many shapes of data — but not always the best fit.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.6rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Write scale</div>
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Beyond one primary</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Horizontal write scale and sharding add complexity</div>
</div>
<div class="sc-card sc-in" style="--d:.09s; padding: 0.6rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Schema change</div>
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Migrations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Evolving shapes needs planned schema migrations</div>
</div>
<div class="sc-card sc-in" style="--d:.13s; padding: 0.6rem 0.75rem; border-color: rgba(168,85,247,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Specialized fits</div>
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">Other models shine</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Deep graphs · full-text search · high-volume time series</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(94,234,212,0.4); text-align: center">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Relational can store this data — specialized systems often query it better</div>
</div>
<!--
<div dir="rtl" lang="fa">

محدودیت‌های رابطه‌ای را بدون اغراق بگویید. مقیاس نوشتن فراتر از یک ⁨Primary⁩ و ⁨Sharding⁩ پیچیده می‌شود. تغییر شکل داده معمولاً به ⁨Migration⁩ برنامه‌ریزی‌شده نیاز دارد. برای داده‌ی عمیقاً مرتبط، جستجوی متنی کامل، یا سری‌زمانی پرحجم، سیستم‌های تخصصی اغلب بهتر عمل می‌کنند.

با کلیک تأکید کنید: پایگاه رابطه‌ای می‌تواند چنین داده‌ای را نگه دارد؛ ادعای «نمی‌تواند» غلط است. حرف این است که برای بعضی الگوهای پرسش، مدل تخصصی کاراتر است.

</div>
-->

---
layout: default
class: sc
section: Key-Value
---

<div class="sc-kicker">Key-Value</div>

# Key-Value Stores

<div class="sc-lead">A known key returns its value — like a distributed hash map.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:800" class="sc-mono">session:a91f</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">→ { userId, roles, … }</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:800" class="sc-mono">cart:42</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">→ [sku, qty, …]</div>
</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.5rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:800" class="sc-mono">rate:ip:1.2.3.4</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">→ request count</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:800" class="sc-mono">flag:checkout_v2</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">→ on / off</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card good sc-in" style="--d:.16s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Strengths</div>
<div class="sc-list pros mt-1" style="font-size: 0.7rem; gap: 0.15rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Fast direct lookups</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Horizontal scale by hashing keys</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">TTL · Redis, Memcached, DynamoDB</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.18s; padding: 0.45rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Trade-offs</div>
<div class="sc-list cons mt-1" style="font-size: 0.7rem; gap: 0.15rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Limited querying · opaque values · no joins</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Hot keys can concentrate load</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Often complements a durable primary DB</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فروشگاه کلید-مقدار مثل یک ⁨Hash Map⁩ توزیع‌شده است: کلید شناخته‌شده، مقدار را برمی‌گرداند. چهار مثال هم‌تراز را ببینید: نشست، سبد، محدودیت نرخ، و ⁨Feature Flag⁩—هر کدام یک جفت کلید→مقدار مستقل است، نه یک زنجیره‌ی ترتیبی.

سمت چپ نقاط قوت است: جستجوی مستقیم سریع، توزیع افقی با هش کلید، و ⁨TTL⁩ با مثال‌های ⁨Redis⁩، ⁨Memcached⁩، ⁨DynamoDB⁩. سمت راست ⁨Trade-off⁩ها: پرسش محدود، مقادیر اغلب مات، بدون ⁨Join⁩، خطر ⁨Hot Key⁩، و این‌که معمولاً مکمل پایگاه اصلی پایدار است نه جایگزین کامل آن.

</div>
-->

---
layout: default
class: sc
section: Document
---

<div class="sc-kicker">Document</div>

# Document Databases

<div class="sc-lead">JSON-like records with nested fields and arrays — queryable and indexable inside the document.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">Product document</div>
<pre class="sc-mono mt-2" style="font-size: 0.68rem; line-height: 1.45; color:#d5e0ee; margin: 0; white-space: pre-wrap">{
  "_id": "sku-19",
  "name": "Trail Runner",
  "sizes": [40, 41, 42],
  "shipping": {
    "weightKg": 0.8,
    "zones": ["EU", "US"]
  }
}</pre>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-list mt-1" style="font-size: 0.74rem; gap: 0.2rem">
<div class="item" style="padding: 0.4rem 0.6rem 0.4rem 1.8rem !important; font-size: 0.74rem">Fields inside documents can be queried and indexed</div>
<div class="item" style="padding: 0.4rem 0.6rem 0.4rem 1.8rem !important; font-size: 0.74rem">Flexible schemas — records may vary</div>
<div class="item" style="padding: 0.4rem 0.6rem 0.4rem 1.8rem !important; font-size: 0.74rem">Fits catalogs, CMSs, user profiles</div>
<div class="item" style="padding: 0.4rem 0.6rem 0.4rem 1.8rem !important; font-size: 0.74rem">Examples: MongoDB, Couchbase</div>
</div>
<div v-click class="sc-card bad mt-2" style="padding: 0.4rem 0.65rem">
<div style="font-size: 0.72rem; color:#fecaca; font-weight:600">Relationships, duplicated data, and schema discipline still matter</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایگاه سند، رکوردهای شبیه ⁨JSON⁩ با تودرتویی و آرایه نگه می‌دارد—مثل محصول با اندازه‌ها و اطلاعات ارسال. فیلدهای داخل سند قابل پرسش و ایندکس‌اند و ⁨Schema⁩ می‌تواند بین رکوردها فرق کند.

کاربردها: کاتالوگ، ⁨CMS⁩، پروفایل. مثال‌ها: ⁨MongoDB⁩ و ⁨Couchbase⁩. با کلیک یادآوری کنید: روابط، داده‌ی تکراری، و انضباط ⁨Schema⁩ همچنان مهم‌اند؛ انعطاف به معنای بی‌قانونی نیست.

</div>
-->

---
layout: default
class: sc
section: Wide-Column
---

<div class="sc-kicker">Wide-Column</div>

# Wide-Column Databases

<div class="sc-lead">Partition key + clustering key — query-first modeling for high write throughput.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="840" height="140" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="60" y="48" fill="#fde68a" style="font-size: 13px" font-weight="800">Partition: conversation_id = C-77</text>
<text x="60" y="72" fill="#93a6bd" style="font-size: 12px">Clustering key: timestamp → messages ordered in the partition</text>
<rect x="60" y="92" width="240" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="180" y="114" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">10:01 · hi</text>
<text x="180" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">msg row</text>
<rect x="320" y="92" width="240" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="440" y="114" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">10:02 · on my way</text>
<text x="440" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">msg row</text>
<rect x="580" y="92" width="260" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="710" y="114" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">10:03 · latest ← fetch</text>
<text x="710" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">natural access pattern</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.74rem; color:#d5e0ee">High write throughput · horizontal scale · often duplicate tables for different queries</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.74rem; color:#d5e0ee">Examples: Cassandra, HBase, Bigtable — operational complexity is real</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در پایگاه ستون‌پهن، کلید پارتیشن و کلید خوشه‌بندی الگوی دسترسی را شکل می‌دهند. مثال پیام چت: شناسه‌ی مکالمه پارتیشن است، زمان‌مهر خوشه‌بندی؛ پیام‌ها داخل مکالمه مرتب می‌مانند. گرفتن آخرین پیام‌های یک مکالمه شناخته‌شده الگوی طبیعی است.

قدرت‌ها: توان نوشتن بالا و مقیاس افقی. مدل‌سازی پرسش‌محور است و اغلب برای پرسش‌های مختلف جدول تکراری می‌سازند. مثال‌ها: ⁨Cassandra⁩، ⁨HBase⁩، ⁨Bigtable⁩. پیچیدگی عملیاتی را دست‌کم نگیرید.

</div>
-->

---
layout: default
class: sc
section: Graph
---

<div class="sc-kicker">Graph</div>

# Graph Databases

<div class="sc-lead">Nodes and edges make multi-hop relationship queries natural.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<defs>
<marker id="g-arr-teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M 0 1.5 L 9 5 L 0 8.5 Z" fill="#5eead4" />
</marker>
<marker id="g-arr-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M 0 1.5 L 9 5 L 0 8.5 Z" fill="#f4c14a" />
</marker>
</defs>
<g class="sc-in" style="--d:.05s">
<circle cx="200" cy="48" r="36" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
<text x="200" y="44" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Ada</text>
<text x="200" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">person</text>
<circle cx="460" cy="48" r="36" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
<text x="460" y="44" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Lin</text>
<text x="460" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">person</text>
<circle cx="720" cy="48" r="36" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
<text x="720" y="44" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Sam</text>
<text x="720" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">person</text>
<circle cx="460" cy="150" r="38" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
<text x="460" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Acme</text>
<text x="460" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">company</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M236 48 H424" stroke="#5eead4" stroke-width="2.2" fill="none" marker-end="url(#g-arr-teal)" />
<text x="330" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">FOLLOWS</text>
<path d="M220 82 Q300 150 422 150" stroke="#f4c14a" stroke-width="2.2" fill="none" marker-end="url(#g-arr-gold)" />
<text x="260" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">WORKS_AT</text>
<path d="M700 82 Q620 150 498 150" stroke="#f4c14a" stroke-width="2.2" fill="none" marker-end="url(#g-arr-gold)" />
<text x="660" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">WORKS_AT</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">Fits</div>
<div style="font-size: 0.72rem; color:#d5e0ee; margin-top: 0.35rem">Social · recommendations · fraud · knowledge graphs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Neo4j · Neptune</div>
</div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.45rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Trade-offs</div>
<div style="font-size: 0.72rem; color:#fecaca; margin-top: 0.35rem; font-weight:600">Partitioning is hard</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Poor fit for unrelated bulk workloads</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در پایگاه گراف، افراد و شرکت‌ها ⁨Node⁩ هستند و روابط جهت‌دار یال‌اند. روی اسلاید: ⁨Ada FOLLOWS Lin⁩؛ هم ⁨Ada⁩ و هم ⁨Sam⁩ با یال ⁨WORKS_AT⁩ به شرکت ⁨Acme⁩ وصل می‌شوند. پرسش چندگامی—مثل پیدا کردن همکاران کسانی که ⁨Ada⁩ دنبال می‌کند—اینجا طبیعی است؛ در مدل رابطه‌ای معمولاً به ⁨Join⁩های تکراری تبدیل می‌شود.

سمت چپ کاربردها و مثال‌ها: شبکه‌ی اجتماعی، پیشنهاد، کشف تقلب، ⁨Knowledge Graph⁩، با ⁨Neo4j⁩ و ⁨Neptune⁩. سمت راست ⁨Trade-off⁩: پارتیشن‌بندی سخت است و برای بارهای حجیم نامرتبط معمولاً مناسب نیست.

</div>
-->

---
layout: default
class: sc
section: Time-Series
---

<div class="sc-kicker">Time-Series</div>

# Time-Series Databases

<div class="sc-lead">Timestamped measurements — append-heavy writes, time-range queries, and window aggregations.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="25" width="140" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Servers</text>
<text x="110" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">CPU samples</text>
<path d="M190 75 H250" stroke="#94a3b8" stroke-width="2" />
<polygon points="250,70 262,75 250,80" fill="#94a3b8" />
</g>
<g class="sc-in" style="--d:.1s">
<rect x="270" y="25" width="380" height="100" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">time → value stream</text>
<text x="320" y="90" fill="#93a6bd" style="font-size: 12px" class="sc-mono">12:00  41%</text>
<text x="430" y="90" fill="#93a6bd" style="font-size: 12px" class="sc-mono">12:01  55%</text>
<text x="540" y="90" fill="#fde68a" style="font-size: 12px" class="sc-mono">12:02  62%</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M660 75 H710" stroke="#94a3b8" stroke-width="2" />
<polygon points="710,70 722,75 710,80" fill="#94a3b8" />
<rect x="730" y="25" width="150" height="100" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="805" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">avg / range</text>
<text x="805" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">windows</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.74rem; color:#d5e0ee">Compression · retention · downsampling — e.g. raw 7 days, hourly averages 1 year</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:600">Too many unique labels inflate indexes · InfluxDB, TimescaleDB, Prometheus</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایگاه سری‌زمانی اندازه‌گیری‌های زمان‌مهر را نگه می‌دارد—مثل مصرف ⁨CPU⁩ سرورها. نوشتن عمدتاً الحاق است، به‌روزرسانی نقاط قدیمی نادر، و پرسش‌ها روی بازه و تجمیع پنجره‌ای تمرکز دارند.

فشرده‌سازی، نگه‌داری، و کاهش وضوح رایج‌اند: مثلاً نقاط خام هفت روز، میانگین ساعتی یک سال. با کلیک هشدار برچسب‌های یکتای بیش‌ازحد که ایندکس را باد می‌کند، و مثال‌ها: ⁨InfluxDB⁩، ⁨TimescaleDB⁩، ⁨Prometheus⁩.

</div>
-->

---
layout: default
class: sc
section: Search
---

<div class="sc-kicker">Search</div>

# Search Engines

<div class="sc-lead">An inverted index maps words to documents — then ranks by relevance.</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="25" width="280" height="120" rx="12" fill="rgba(168,85,247,0.1)" stroke="#c4b5fd" />
<text x="180" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Inverted index</text>
<text x="70" y="88" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">red → [P12, P44]</text>
<text x="70" y="112" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">running → [P12]</text>
<text x="70" y="136" fill="#d5e0ee" style="font-size: 12px" class="sc-mono">shoes → [P12, P9]</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M340 85 H400" stroke="#94a3b8" stroke-width="2" />
<polygon points="400,80 412,85 400,90" fill="#94a3b8" />
<rect x="420" y="35" width="220" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="530" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">“red running shoes”</text>
<text x="530" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">match · rank · filter</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M660 85 H710" stroke="#94a3b8" stroke-width="2" />
<polygon points="710,80 722,85 710,90" fill="#94a3b8" />
<rect x="730" y="45" width="150" height="80" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="805" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">P12 first</text>
<text x="805" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">relevance</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.74rem; color:#d5e0ee">Stemming · fuzzy match · autocomplete · filters · Elasticsearch, OpenSearch</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:600">Usually a copy of source data — the index can lag the primary database</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

موتور جستجو با ⁨Inverted Index⁩ کار می‌کند: کلمه به اسناد نگاشت می‌شود. عبارت «⁨red running shoes⁩» تطبیق، رتبه‌بندی مرتبط‌بودن، ریشه‌یابی، تطبیق تقریبی، تکمیل خودکار و فیلتر را فعال می‌کند.

مثال‌ها: ⁨Elasticsearch⁩ و ⁨OpenSearch⁩. با کلیک تأکید کنید ایندکس جستجو معمولاً نسخه‌ای از داده مبدأ است و ممکن است از پایگاه اصلی عقب بماند—منبع حقیقت جای دیگری است.

</div>
-->

---
layout: default
class: sc
section: Vector
---

<div class="sc-kicker">Vector</div>

# Vector Databases

<div class="sc-lead">Embeddings map meaning into numbers — similar meaning tends to land nearby.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="250" height="120" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="165" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Query embedding</text>
<text x="165" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">“cheap flights”</text>
<text x="165" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">[0.12, −0.44, …]</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M310 90 H360" stroke="#94a3b8" stroke-width="2" />
<polygon points="360,85 372,90 360,95" fill="#94a3b8" />
<rect x="380" y="30" width="220" height="120" rx="12" fill="rgba(168,85,247,0.1)" stroke="#c4b5fd" />
<text x="490" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">ANN index</text>
<text x="490" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">e.g. HNSW</text>
<text x="490" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">nearest neighbors</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M620 90 H670" stroke="#94a3b8" stroke-width="2" />
<polygon points="670,85 682,90 670,95" fill="#94a3b8" />
<rect x="690" y="30" width="190" height="120" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="785" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Near matches</text>
<text x="785" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">“budget airfare”</text>
<text x="785" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">semantic close</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.72rem; color:#d5e0ee">Use cases: semantic search · recommendations · RAG · Pinecone, Milvus, Weaviate, pgvector</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.72rem; color:#fecaca; font-weight:600">ANN results are approximate — embedding quality matters</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایگاه برداری ⁨Embedding⁩ را نگه می‌دارد: نمایش عددی متن، تصویر یا صدا که معنای نزدیک را نزدیک هم می‌گذارد. مثال معنایی: «⁨cheap flights⁩» و «⁨budget airfare⁩».

جریان: ⁨Embedding⁩ پرسش، ایندکس ⁨ANN⁩ مثل ⁨HNSW⁩، نزدیک‌ترین همسایه‌ها. کاربردها: جستجوی معنایی، پیشنهاد، ⁨RAG⁩. مثال‌ها: ⁨Pinecone⁩، ⁨Milvus⁩، ⁨Weaviate⁩، ⁨pgvector⁩. با کلیک بگویید نتایج تقریبی‌اند و کیفیت ⁨Embedding⁩ تعیین‌کننده است.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Overview</div>

# Quick Comparison

<div class="sc-lead" style="font-size: 0.9rem">Eight types at a glance — best-fit workload and a key trade-off.</div>

<table class="sc-table mt-1" style="font-size: 0.62rem">
<thead>
<tr>
<th style="width: 14%">Type</th>
<th style="width: 30%">Examples</th>
<th style="width: 28%">Best fit</th>
<th style="width: 28%">Key trade-off</th>
</tr>
</thead>
<tbody>
<tr class="sc-in" style="--d:.04s">
<td style="color:#fde68a">Relational</td>
<td>PostgreSQL, MySQL</td>
<td>Transactions, joins, integrity</td>
<td>Write scale / sharding complexity</td>
</tr>
<tr class="sc-in" style="--d:.06s">
<td style="color:#99f6e4">Key-value</td>
<td>Redis, Memcached, DynamoDB</td>
<td>Known-key get/set, TTL</td>
<td>Limited query · hot keys</td>
</tr>
<tr class="sc-in" style="--d:.08s">
<td style="color:#bae6fd">Document</td>
<td>MongoDB, Couchbase</td>
<td>Nested, evolving records</td>
<td>Relationships / duplication</td>
</tr>
<tr class="sc-in" style="--d:.1s">
<td style="color:#e9d5ff">Wide-column</td>
<td>Cassandra, HBase, Bigtable</td>
<td>Massive writes, known queries</td>
<td>Query-first modeling cost</td>
</tr>
<tr class="sc-in" style="--d:.12s">
<td style="color:#fecaca">Graph</td>
<td>Neo4j, Neptune</td>
<td>Multi-hop relationships</td>
<td>Hard to partition</td>
</tr>
<tr class="sc-in" style="--d:.14s">
<td style="color:#fda4af">Time-series</td>
<td>InfluxDB, TimescaleDB, Prometheus</td>
<td>Append + time windows</td>
<td>Label cardinality risk</td>
</tr>
<tr class="sc-in" style="--d:.16s">
<td style="color:#c4b5fd">Search</td>
<td>Elasticsearch, OpenSearch</td>
<td>Relevance & full-text</td>
<td>Derived index may lag</td>
</tr>
<tr class="sc-in" style="--d:.18s">
<td style="color:#a7f3d0">Vector</td>
<td>Pinecone, Milvus, Weaviate, pgvector</td>
<td>Semantic similarity</td>
<td>Approximate · embedding quality</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.4rem 0.8rem; border-color: rgba(244,193,74,0.4); text-align: center">
<div style="font-size: 0.76rem; color:#fde68a; font-weight:600">A map for reasoning — not a substitute for workload analysis</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول مقایسه‌ی فشرده هر هشت نوع را یک‌جا نشان می‌دهد: مثال‌ها، بهترین بار کاری، و یک ⁨Trade-off⁩ کلیدی. ردیف‌ها را از بالا به پایین مرور کنید—رابطه‌ای تا برداری—بدون این‌که با کلیک‌های پیاپی جدول بپرد یا نیمه‌خالی بماند.

با یک کلیک یادآوری پایانی را نشان دهید: این نقشه برای فکر کردن است، نه جایگزین تحلیل بار واقعی. جزئیات هر مدل در اسلایدهای قبلی بود.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">Selection</div>

# How to Choose: Start with the Workload

<div class="sc-lead">Access patterns and requirements should drive the choice — not fashion.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:700">1 · What do queries look like?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Keys, joins, ranges, text, graphs, vectors</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">2 · Transactions & integrity?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">All-or-nothing workflows and constraints</div>
</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:700">3 · Read / write volume?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Scale shape of the workload</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.88rem; color:#e9d5ff; font-weight:700">4 · Data shape change?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">How often fields and nesting evolve</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(52,211,153,0.45); text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">5 · What can the team operate well?</div>
</div>
<!--
<div dir="rtl" lang="fa">

انتخاب را از بار کاری شروع کنید، نه از مد روز. چهار سؤال اول: پرسش‌ها چه شکلی‌اند؟ آیا تراکنش و یکپارچگی قوی لازم است؟ حجم خواندن و نوشتن چقدر است؟ شکل داده چقدر عوض می‌شود؟

با کلیک سؤال پنجم: تیم کدام سیستم را خوب می‌تواند عملیاتی کند؟ الگوی دسترسی و نیازمندی‌ها باید انتخاب را برانند.

</div>
-->

---
layout: default
class: sc
section: Guide
---

<div class="sc-kicker">Decision Flow</div>

# A Practical Decision Guide

<div class="sc-lead" style="font-size: 0.9rem">A rough map — not a substitute for workload analysis.</div>

<div class="sc-list mt-1" style="gap: 0.28rem">
<div class="sc-card sc-in item" style="--d:.04s; padding: 0.4rem 0.7rem 0.4rem 2.2rem !important; font-size: 0.72rem; font-weight:600">
Transactions, joins, or strong integrity? → <span style="color:#fde68a">relational</span> (PostgreSQL, MySQL)
</div>
<div class="sc-card sc-in item" style="--d:.07s; padding: 0.4rem 0.7rem 0.4rem 2.2rem !important; font-size: 0.72rem; font-weight:600">
Always look up by one known key? → <span style="color:#99f6e4">key-value</span> (Redis, DynamoDB)
</div>
<div class="sc-card sc-in item" style="--d:.1s; padding: 0.4rem 0.7rem 0.4rem 2.2rem !important; font-size: 0.72rem; font-weight:600">
Nested records with changing shape? → <span style="color:#bae6fd">document</span> (MongoDB, Couchbase)
</div>
<div class="sc-card sc-in item" style="--d:.13s; padding: 0.4rem 0.7rem 0.4rem 2.2rem !important; font-size: 0.72rem; font-weight:600">
Massive writes with known queries? → <span style="color:#e9d5ff">wide-column</span> (Cassandra, Bigtable)
</div>
<div class="sc-card sc-in item" style="--d:.16s; padding: 0.4rem 0.7rem 0.4rem 2.2rem !important; font-size: 0.72rem; font-weight:600">
Relationships are the main query? → <span style="color:#fecaca">graph</span> (Neo4j, Neptune)
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.8rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.76rem; color:#fde68a; font-weight:700">Otherwise: time-series, search, or vector when that access pattern is the real need</div>
</div>
<!--
<div dir="rtl" lang="fa">

راهنمای عملی تصمیم را به‌صورت مسیر کوتاه بخوانید: نیاز به تراکنش و ⁨Join⁩ و یکپارچگی؟ رابطه‌ای. همیشه با یک کلید؟ کلید-مقدار. رکورد تودرتو با شکل متغیر؟ سند. نوشتن عظیم با پرسش‌های شناخته‌شده؟ ستون‌پهن. پرسش اصلی روابط؟ گراف.

با کلیک بگویید در غیر این صورت، وقتی الگوی دسترسی واقعاً همان است، به سری‌زمانی، جستجو یا برداری فکر کنید. این نقشه تقریبی است، نه جایگزین تحلیل بار.

</div>
-->

---
layout: default
class: sc
section: Polyglot
---

<div class="sc-kicker">Polyglot Persistence</div>

# One Application, Several Databases

<div class="sc-lead">Map each workload to a fitting store — then sync what must be shared.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<defs>
<marker id="p-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M 0 1.5 L 9 5 L 0 8.5 Z" fill="#f4c14a" />
</marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="360" y="8" width="200" height="44" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="460" y="36" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">E-commerce app</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M460 52 V72" stroke="#94a3b8" stroke-width="1.8" />
<path d="M140 72 H830" stroke="#94a3b8" stroke-width="1.8" />
<path d="M140 72 V92" stroke="#94a3b8" stroke-width="1.8" />
<path d="M380 72 V92" stroke="#94a3b8" stroke-width="1.8" />
<path d="M620 72 V92" stroke="#94a3b8" stroke-width="1.8" />
<path d="M830 72 V92" stroke="#94a3b8" stroke-width="1.8" />
</g>
<g class="sc-in" style="--d:.14s">
<rect x="40" y="92" width="200" height="68" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="140" y="122" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">PostgreSQL</text>
<text x="140" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">users · orders · payments</text>
<rect x="280" y="92" width="200" height="68" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="380" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Redis</text>
<text x="380" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">sessions · carts</text>
<rect x="520" y="92" width="200" height="68" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="620" y="122" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Elasticsearch</text>
<text x="620" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">product search</text>
<rect x="760" y="92" width="140" height="68" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="830" y="122" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">TSDB</text>
<text x="830" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">metrics</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M140 160 C140 210, 620 210, 620 160" stroke="#f4c14a" stroke-width="2" fill="none" stroke-dasharray="5 3" marker-end="url(#p-arr)" />
<text x="380" y="236" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Catalog changes copied into the search index</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

به مثال فروشگاه برگردید: از اپلیکیشن چهار خط به چهار فروشگاه می‌رود—⁨PostgreSQL⁩ برای کاربران، سفارش و پرداخت؛ ⁨Redis⁩ برای نشست و سبد؛ ⁨Elasticsearch⁩ برای جستجوی محصول؛ پایگاه سری‌زمانی برای متریک. این ⁨Polyglot Persistence⁩ است.

با کلیک پیکان چین‌دار را نشان دهید: تغییرات کاتالوگ از ⁨PostgreSQL⁩ به ایندکس جستجو کپی می‌شوند. هر سیستم نقش خودش را دارد، ولی کپی داده مسئولیت جدید می‌آورد.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Operations</div>

# The Cost of Multiple Databases

<div class="sc-lead">Each added system brings real operational and synchronization cost.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Operate each system</div>
<div class="sc-list cons mt-2" style="font-size: 0.76rem; gap: 0.2rem">
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Deployment</div>
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Monitoring</div>
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Backups</div>
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Upgrades</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Keep copies consistent</div>
<div class="sc-list mt-2" style="font-size: 0.76rem; gap: 0.2rem">
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Sync pipelines become your job</div>
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Search / derived indexes may lag</div>
<div class="item" style="padding: 0.4rem 0.65rem 0.4rem 1.85rem !important; font-size: 0.76rem">Failure modes multiply</div>
</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Multiple systems can still be the right call — budget the cost deliberately</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی چند پایگاه: هر سیستم اضافه استقرار، پایش، پشتیبان و ارتقا می‌خواهد. کپی داده به سیستم‌های جدا مسئولیت همگام‌سازی می‌سازد؛ ایندکس جستجو یا مشتقات دیگر ممکن است از مبدأ عقب بمانند و حالت‌های شکست بیشتر شوند.

با کلیک بگویید دلایل معتبر برای چند سیستم وجود دارد—ولی هزینه را آگاهانه بودجه‌بندی کنید، نه از سر عادت.

</div>
-->

---
layout: default
class: sc
section: Default
---

<div class="sc-kicker">Practical Default</div>

# A Practical Starting Point

<div class="sc-lead">Start simple — add specialized systems when a real workload justifies them.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Begin here</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700; margin-top: 0.4rem">One well-tuned relational DB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Covers many early application needs</div>
<div class="sc-list mt-2" style="font-size: 0.72rem; gap: 0.18rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.72rem">PostgreSQL: JSON columns</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.72rem">Built-in full-text search</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.72rem">Vector search via extensions</div>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.65rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.55rem">Add later</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700; margin-top: 0.4rem">Specialized systems</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">When a clear workload outgrows the simpler design — not merely in anticipation</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

توصیه‌ی عملی فصل: ساده شروع کنید. یک پایگاه رابطه‌ای خوب تنظیم‌شده بسیاری از نیازهای اولیه را پوشش می‌دهد. ⁨PostgreSQL⁩ ستون ⁨JSON⁩، جستجوی متنی، و از طریق ⁨Extension⁩ جستجوی برداری دارد.

با کلیک بگویید سیستم تخصصی را وقتی اضافه کنید که بار واقعی از طراحی ساده‌تر جلو زده باشد—نه فقط از روی پیش‌بینی و ترس.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Blueprint</div>

# Summary: Choose for the Data and Its Queries

<div class="sc-lead" style="font-size: 0.9rem">Match models to access patterns — then pay for extra systems only when needed.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">1 · Identify the queries</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Keys, joins, ranges, text, graphs, vectors</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.45rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">2 · Correctness & transactions</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">How strong must integrity be?</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.7rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">3 · Estimate read / write needs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Volume and access shape</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:700">4 · Data-shape changes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Stability vs. flexible documents</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.7rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">5 · Team operations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">What you can run reliably</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.7rem; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">6 · Add systems on real need</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Justify cost with an actual workload</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.08s; padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Start relational for many apps — specialize when the workload earns it.</div>
</div>

<div style="margin-top: 0.4rem; font-size: 0.62rem; color:#6d829b; text-align: center">Source: Database Types chapter</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: مدل را با الگوی دسترسی داده و پرسش‌ها جور کنید. چک‌لیست: پرسش‌ها را بشناسید، صحت و تراکنش را بسنجید، خواندن و نوشتن را تخمین بزنید، تغییر شکل داده را در نظر بگیرید، توان عملیاتی تیم را حساب کنید، و سیستم اضافه را فقط وقتی بگذارید که بار واقعی هزینه‌اش را توجیه کند.

پیام پایانی: برای بسیاری از اپلیکیشن‌ها با رابطه‌ای شروع کنید؛ وقتی بار واقعاً تخصصی شد، تخصص اضافه کنید. منبع این جلسه فصل ⁨Database Types⁩ است. ممنون که همراه بودید.

</div>
-->
