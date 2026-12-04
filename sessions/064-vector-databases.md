---
theme: default
title: Vector Databases
info: |
  Vector Databases — System Design Fundamentals, Session 64.
  A Persian-narrated educational video covering embeddings, similarity metrics,
  exact vs approximate nearest-neighbor search, HNSW and IVF+PQ indexes,
  metadata filtering, hybrid search with RRF, RAG pipelines, operational
  scaling, product options, and when vector search fits beside a source-of-truth
  database.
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
  ogTitle: Vector Databases
  ogDescription: Embeddings · Similarity Search · ANN · RAG — search by meaning
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 64</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Vector Databases</h1>
<div class="mt-2 text-lg" style="color:#99f6e4; font-weight:700">Search by Meaning</div>
<div class="mt-3 text-base muted leading-snug">Embeddings · Similarity Search · ANN · RAG</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Embeddings</span>
<span class="sc-chip gold" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">ANN Indexes</span>
<span class="sc-chip" style="font-size: 0.62rem; padding: 0.1rem 0.48rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Hybrid · RAG</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="110" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6"/>
<text x="81" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Query phrase</text>
<text x="81" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reset password</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="156" :y1="145" :x2="200" :y2="145" color="#5eead4" :width="2" flow />
<circle cx="250" cy="145" r="36" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="250" y="142" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">vector</text>
<text x="250" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:10px" class="sc-mono">[…]</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="286" :y1="145" :x2="330" :y2="145" color="#f4c14a" :width="2" flow />
<!-- small vector space -->
<rect x="350" y="40" width="140" height="220" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<circle cx="390" cy="100" r="10" fill="rgba(94,234,212,0.55)" stroke="#5eead4"/>
<circle cx="420" cy="90" r="8" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<circle cx="405" cy="125" r="8" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<circle cx="455" cy="180" r="7" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<circle cx="380" cy="210" r="7" fill="rgba(244,193,74,0.35)" stroke="#f4c14a"/>
<circle cx="390" cy="100" r="28" fill="none" stroke="#5eead4" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="420" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:10px">nearby items</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌وچهارم. موضوع امروز ⁨Vector Databases⁩ است: جستجو بر اساس معنا، نه فقط تطبیق واژه‌ها.

روی اسلاید مسیر کلی را ببینید: یک عبارت پرس‌وجو به بردار تبدیل می‌شود و آیتم‌های نزدیک در فضای برداری بازیابی می‌شوند. در حدود دوازده تا پانزده دقیقه از ⁨Embedding⁩ و شباهت، تا ایندکس‌های ⁨ANN⁩، فیلتر و ⁨Hybrid Search⁩، جریان ⁨RAG⁩، و معامله‌های عملیاتی و انتخاب سیستم را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Problem: Meaning Without Matching Words

<div class="sc-lead" style="font-size: 0.82rem">Same intent, different words — keyword-only search can miss the best article</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Keyword miss</div>
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Query terms absent</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.4">Query: <span class="sc-mono">“how do I reset my password”</span></div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.4">Article: <span class="sc-mono">“Recovering access to your account”</span></div>
<div style="font-size: 0.68rem; color:#fda4af; font-weight:600; margin-top: 0.4rem">No shared keywords → often ranked poorly or missed</div>
</div>
<div class="sc-card good sc-in" style="--d:.14s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.55rem">Semantic match</div>
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Same intent</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-1">
<rect x="10" y="20" width="120" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="70" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">reset password</text>
<ScArrow :x1="140" :y1="45" :x2="190" :y2="45" color="#5eead4" :width="2" flow />
<rect x="210" y="20" width="120" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="270" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">recover access</text>
<text x="270" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">best article</text>
</svg>
</div>
</div>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700">similar products</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.72rem; color:#fde68a; font-weight:700">similar songs</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.72rem; color:#bae6fd; font-weight:700">relevant AI context</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در مرکز پشتیبانی، کاربر می‌پرسد «⁨how do I reset my password⁩»، ولی بهترین مقاله عنوانی مثل «⁨Recovering access to your account⁩» دارد. قصد یکی است؛ واژه‌ها یکی نیست. جستجوی فقط کلیدواژه‌ای اغلب این تطبیق معنایی را از دست می‌دهد یا رتبه‌ی ضعیفی می‌دهد.

همین نیاز در جاهای دیگر هم هست: محصولات مشابه، آهنگ‌های شبیه، یا یافتن قطعه‌ی مرتبط برای زمینه‌ی ⁨AI⁩. برای حل این مشکل باید معنا را به‌صورت عددی نمایش دهیم—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Embeddings
---

<div class="sc-kicker">Fundamentals</div>

# Embeddings Turn Inputs into Vectors

<div class="sc-lead" style="font-size: 0.82rem">Text / Image / Audio → Embedding model → Vector · nearby vectors → similar inputs</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="120" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Text / Image / Audio</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="230" :y1="47" :x2="275" :y2="47" color="#5eead4" :width="2" flow />
<rect x="295" y="20" width="200" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="395" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Embedding model</text>
</g>
<g class="sc-in" style="--d:.15s">
<ScArrow :x1="505" :y1="47" :x2="550" :y2="47" color="#f4c14a" :width="2" flow />
<rect x="570" y="20" width="160" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="650" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Vector</text>
<text x="650" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e.g. 768 · 1,536</text>
</g>
</svg>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<!-- 2D projected space -->
<rect x="40" y="10" width="840" height="155" rx="14" fill="rgba(21,35,56,0.75)" stroke="#2a3f5c"/>
<text x="70" y="35" fill="#93a6bd" style="font-size:11px">2D projection (illustration)</text>
<!-- password cluster -->
<circle cx="220" cy="95" r="14" fill="rgba(94,234,212,0.5)" stroke="#5eead4" stroke-width="2"/>
<circle cx="250" cy="80" r="10" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<circle cx="245" cy="115" r="10" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<circle cx="200" cy="110" r="9" fill="rgba(94,234,212,0.3)" stroke="#5eead4"/>
<circle cx="220" cy="95" r="42" fill="none" stroke="#5eead4" stroke-width="1.3" stroke-dasharray="4 3"/>
<text x="220" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">password / recover access</text>
<!-- pizza far away -->
<circle cx="720" cy="70" r="12" fill="rgba(251,113,133,0.45)" stroke="#fb7185" stroke-width="2"/>
<text x="720" y="100" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">unrelated pizza query</text>
<ScArrow :x1="270" :y1="95" :x2="690" :y2="95" color="#94a3b8" :width="1.2" dashed />
<text x="480" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">far apart</text>
</svg>
<!--
<div dir="rtl" lang="fa">

مدل ⁨Embedding⁩ ورودی—متن، تصویر یا صدا—را به یک بردار عددی تبدیل می‌کند. ابعاد نمونه اغلب ۷۶۸ یا ۱٬۵۳۶ است؛ این‌ها مثال‌اند، نه الزام جهانی. خودِ هر عدد به‌تنهایی تفسیر مفیدی ندارد؛ موقعیت نسبی مهم است: ورودی‌های شبیه نزدیک هم می‌نشینند.

روی اسلاید، عبارت‌های بازیابی رمز عبور نزدیک هم‌اند و پرس‌وجوی نامرتبط درباره‌ی پیتزا دور است. مدل، بردار را می‌سازد؛ پایگاه برداری بعداً آن را ذخیره و جستجو می‌کند.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Storage Model</div>

# What a Vector Database Stores

<div class="sc-lead" style="font-size: 0.82rem">Embedding model creates · database stores, indexes, retrieves · original content stays in a main store</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.8rem">
<div style="font-size: 0.72rem; color:#93a6bd; font-weight:700; letter-spacing: 0.08em; text-transform: uppercase">Main store</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-1">
<rect x="20" y="20" width="360" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="200" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Article / document</text>
<text x="200" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">source of truth · full text</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.8rem">
<div style="font-size: 0.72rem; color:#93a6bd; font-weight:700; letter-spacing: 0.08em; text-transform: uppercase">Vector record</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-1">
<rect x="10" y="8" width="90" height="48" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="55" y="37" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">ID</text>
<rect x="110" y="8" width="120" height="48" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="170" y="37" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Embedding</text>
<rect x="240" y="8" width="140" height="48" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="310" y="37" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Metadata</text>
<rect x="70" y="68" width="260" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="200" y="93" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Source pointer</text>
</svg>
</div>
</div>

<div class="sc-card good mt-2 sc-in" style="--d:.22s; padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:600">Vector index ≠ source of truth — link back to the main store for the original content</div>
</div>
<!--
<div dir="rtl" lang="fa">

نقش پایگاه برداری این است: بردار را ذخیره کند، ایندکس بسازد، و نزدیک‌ترین‌ها را برگرداند. مدل ⁨Embedding⁩ بردار را می‌سازد؛ پایگاه معنا را «نمی‌فهمد»—هندسه‌ی بردارها را جستجو می‌کند.

یک رکورد فشرده معمولاً شامل ⁨ID⁩، خودِ ⁨Embedding⁩، ⁨Metadata⁩، و اشاره‌گر به منبع است. محتوای اصلی در انبار اصلی می‌ماند؛ ایندکس برداری جایگزین پایگاه منبع حقیقت نیست. اسلاید بعد می‌گوید شباهت را با چه متریسی می‌سنجیم.

</div>
-->

---
layout: default
class: sc
section: Similarity
---

<div class="sc-kicker">Similarity</div>

# Similarity Needs the Right Metric

<div class="sc-lead" style="font-size: 0.82rem">Use the metric expected by the embedding model — a wrong choice can silently lower quality</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.6rem">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:800">Cosine similarity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Direction · higher is closer</div>
<svg viewBox="0 0 220 100" class="sc-svg mt-1">
<line x1="30" y1="80" x2="190" y2="80" stroke="#2a3f5c" stroke-width="1"/>
<line x1="30" y1="80" x2="30" y2="15" stroke="#2a3f5c" stroke-width="1"/>
<ScArrow :x1="30" :y1="80" :x2="120" :y2="30" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="30" :y1="80" :x2="150" :y2="55" color="#f4c14a" :width="2.2" flow />
<path d="M70 55 A40 40 0 0 1 85 62" fill="none" stroke="#bae6fd" stroke-width="1.5"/>
<text x="95" y="50" fill="#bae6fd" style="font-size:11px">θ</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.6rem">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800">Dot product</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Direction + length · higher is closer</div>
<svg viewBox="0 0 220 100" class="sc-svg mt-1">
<line x1="30" y1="80" x2="190" y2="80" stroke="#2a3f5c" stroke-width="1"/>
<line x1="30" y1="80" x2="30" y2="15" stroke="#2a3f5c" stroke-width="1"/>
<ScArrow :x1="30" :y1="80" :x2="100" :y2="35" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="30" :y1="80" :x2="160" :y2="40" color="#f4c14a" :width="3.2" flow />
<text x="140" y="70" fill="#fde68a" style="font-size:11px">longer → larger</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.5rem 0.6rem">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:800">Euclidean distance</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Straight-line distance · lower is closer</div>
<svg viewBox="0 0 220 100" class="sc-svg mt-1">
<circle cx="70" cy="55" r="8" fill="rgba(94,234,212,0.5)" stroke="#5eead4"/>
<circle cx="150" cy="40" r="8" fill="rgba(244,193,74,0.5)" stroke="#f4c14a"/>
<ScArrow :x1="78" :y1="52" :x2="142" :y2="43" color="#fb7185" :width="2" dashed />
<text x="110" y="75" text-anchor="middle" fill="#fecaca" style="font-size:11px">distance</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه گزینه‌ی رایج: ⁨Cosine similarity⁩ جهت را می‌سنجد و مقدار بالاتر یعنی نزدیک‌تر؛ ⁨Dot product⁩ جهت و طول را با هم در نظر می‌گیرد و باز هم بالاتر یعنی نزدیک‌تر؛ ⁨Euclidean distance⁩ فاصله‌ی خط راست است و پایین‌تر یعنی نزدیک‌تر.

هشدار مهم: متریسی را به کار ببرید که مدل ⁨Embedding⁩ انتظار دارد. انتخاب اشتباه ممکن است بدون خطای واضح، کیفیت نتایج را پایین بیاورد. بعد می‌رسیم به اینکه چرا جستجوی دقیق در مقیاس بزرگ متوقف می‌شود.

</div>
-->

---
layout: default
class: sc
section: Exact
---

<div class="sc-kicker">Exact Search</div>

# Why Exact Search Stops Scaling

<div class="sc-lead" style="font-size: 0.82rem">Exact scan: compare the query with every vector — always exact; work grows with the dataset</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="70" cy="100" r="28" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="2"/>
<text x="70" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">query</text>
</g>
<!-- small set -->
<g class="sc-in" style="--d:.1s">
<rect x="140" y="30" width="280" height="140" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399"/>
<text x="280" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Small collection</text>
<circle cx="190" cy="100" r="10" fill="rgba(94,234,212,0.4)" stroke="#5eead4"/>
<circle cx="240" cy="85" r="10" fill="rgba(94,234,212,0.4)" stroke="#5eead4"/>
<circle cx="280" cy="120" r="10" fill="rgba(94,234,212,0.4)" stroke="#5eead4"/>
<circle cx="330" cy="95" r="10" fill="rgba(94,234,212,0.4)" stroke="#5eead4"/>
<circle cx="360" cy="130" r="10" fill="rgba(94,234,212,0.4)" stroke="#5eead4"/>
<ScArrow :points="[[98,100],[190,100]]" color="#5eead4" :width="1.5" flow />
<ScArrow :points="[[98,100],[240,85]]" color="#5eead4" :width="1.5" flow />
<ScArrow :points="[[98,100],[280,120]]" color="#5eead4" :width="1.5" flow />
<text x="280" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">brute force can be fine</text>
</g>
<!-- large set -->
<g class="sc-in" style="--d:.18s">
<rect x="460" y="20" width="430" height="160" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185"/>
<text x="675" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">10 million docs × 1,536 dims</text>
<g fill="rgba(251,113,133,0.35)" stroke="#fb7185">
<circle cx="500" cy="85" r="5"/><circle cx="530" cy="75" r="5"/><circle cx="560" cy="95" r="5"/>
<circle cx="590" cy="80" r="5"/><circle cx="620" cy="100" r="5"/><circle cx="650" cy="70" r="5"/>
<circle cx="680" cy="90" r="5"/><circle cx="710" cy="110" r="5"/><circle cx="740" cy="75" r="5"/>
<circle cx="770" cy="95" r="5"/><circle cx="800" cy="85" r="5"/><circle cx="830" cy="105" r="5"/>
<circle cx="520" cy="120" r="5"/><circle cx="555" cy="130" r="5"/><circle cx="590" cy="115" r="5"/>
<circle cx="625" cy="135" r="5"/><circle cx="660" cy="125" r="5"/><circle cx="695" cy="140" r="5"/>
<circle cx="730" cy="120" r="5"/><circle cx="765" cy="135" r="5"/><circle cx="800" cy="125" r="5"/>
<circle cx="835" cy="140" r="5"/><circle cx="510" cy="150" r="5"/><circle cx="545" cy="155" r="5"/>
</g>
<text x="675" y="165" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="600">compare with every vector · concurrent searches get costly</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

جستجوی دقیق یا ⁨brute-force nearest neighbor⁩ یعنی بردار پرس‌وجو را با تک‌تک بردارهای ذخیره‌شده مقایسه کنید. همیشه دقیق است، ولی حجم کار با اندازه‌ی مجموعه رشد می‌کند.

مثال منبع: ده میلیون سند در ۱٬۵۳۶ بُعد. برای مجموعه‌های کوچک، نیروی خام می‌تواند قابل قبول باشد؛ وقتی مجموعه‌ها بزرگ می‌شوند و جستجوهای همزمان زیاد می‌شوند، هزینه سنگین می‌شود. زمان مشخصی اختراع نمی‌کنیم—نکته مقیاس کار است. اسلاید بعد راه‌حل تقریبی را معرفی می‌کند.

</div>
-->

---
layout: default
class: sc
section: ANN
---

<div class="sc-kicker">ANN</div>

# ANN: Trade a Little Recall for Speed

<div class="sc-lead" style="font-size: 0.82rem">Approximate Nearest Neighbor — search likely candidates · faster search, approximate top results</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Full scan</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-1">
<circle cx="30" cy="55" r="14" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc"/>
<text x="30" y="59" text-anchor="middle" fill="#bae6fd" style="font-size:9px" font-weight="700">Q</text>
<g fill="rgba(251,113,133,0.3)" stroke="#fb7185">
<circle cx="90" cy="30" r="7"/><circle cx="130" cy="50" r="7"/><circle cx="170" cy="35" r="7"/>
<circle cx="210" cy="60" r="7"/><circle cx="250" cy="40" r="7"/><circle cx="290" cy="55" r="7"/>
<circle cx="110" cy="80" r="7"/><circle cx="160" cy="85" r="7"/><circle cx="220" cy="90" r="7"/>
<circle cx="270" cy="75" r="7"/><circle cx="320" cy="70" r="7"/>
</g>
<text x="200" y="108" text-anchor="middle" fill="#fda4af" style="font-size:11px">every vector</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.14s; padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">ANN index</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-1">
<circle cx="30" cy="55" r="14" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc"/>
<text x="30" y="59" text-anchor="middle" fill="#bae6fd" style="font-size:9px" font-weight="700">Q</text>
<rect x="80" y="25" width="200" height="60" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-dasharray="4 3"/>
<g fill="rgba(52,211,153,0.45)" stroke="#34d399">
<circle cx="120" cy="55" r="9"/><circle cx="160" cy="45" r="9"/><circle cx="200" cy="60" r="9"/><circle cx="240" cy="50" r="9"/>
</g>
<g fill="rgba(148,163,184,0.2)" stroke="#64748b">
<circle cx="300" cy="30" r="5"/><circle cx="320" cy="70" r="5"/><circle cx="310" cy="100" r="5"/>
</g>
<text x="180" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">likely candidates only</text>
</svg>
</div>
</div>

<div class="sc-card mt-2 sc-in" style="--d:.22s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800">Recall@10 = 9 / 10 = 90%</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Of the true top-10 neighbors, 9 were returned · well-tuned systems can often reach above 95%</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Approximate Nearest Neighbor⁩ یا ⁨ANN⁩ به‌جای اسکن کامل، روی نامزدهای محتمل جستجو می‌کند. معامله‌ی مرکزی: کمی از دقت بازیابی را می‌دهید تا سرعت بگیرید.

تعریف ⁨Recall@10⁩ با مثال منبع: اگر از ده همسایه‌ی واقعیِ برتر، نه تا برگردند، ⁨recall⁩ برابر نود درصد است. سیستم‌های خوب‌تنظیم‌شده اغلب می‌توانند بالای نود و پنج درصد برسند—این یک نتیجه‌ی ممکنِ خوب‌تنظیم‌شده است، نه تضمین. دو خانواده‌ی رایج ایندکس را در اسلایدهای بعد می‌بینیم: ⁨HNSW⁩ و ⁨IVF + PQ⁩.

</div>
-->

---
layout: default
class: sc
section: HNSW
---

<div class="sc-kicker">Index · HNSW</div>

# HNSW: Navigate a Layered Graph

<div class="sc-lead" style="font-size: 0.8rem">Highways at the top · local streets at the bottom · tune M, efConstruction, efSearch</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<!-- layers -->
<g class="sc-in" style="--d:.05s">
<rect x="30" y="15" width="400" height="50" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="50" y="35" fill="#fde68a" style="font-size:11px" font-weight="700">Top · few nodes · long jumps</text>
<circle cx="120" cy="48" r="7" fill="#f4c14a"/><circle cx="220" cy="48" r="7" fill="#f4c14a"/><circle cx="340" cy="48" r="7" fill="#f4c14a"/>
<ScArrow :x1="127" :y1="48" :x2="213" :y2="48" color="#f4c14a" :width="1.5" />
<ScArrow :x1="227" :y1="48" :x2="333" :y2="48" color="#f4c14a" :width="1.5" />
</g>
<g class="sc-in" style="--d:.1s">
<rect x="30" y="75" width="400" height="50" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
<text x="50" y="95" fill="#bae6fd" style="font-size:11px" font-weight="700">Middle · more nodes</text>
<circle cx="100" cy="108" r="6" fill="#7dd3fc"/><circle cx="170" cy="108" r="6" fill="#7dd3fc"/>
<circle cx="250" cy="108" r="6" fill="#7dd3fc"/><circle cx="330" cy="108" r="6" fill="#7dd3fc"/>
<ScArrow :x1="106" :y1="108" :x2="164" :y2="108" color="#7dd3fc" :width="1.3" /><ScArrow :x1="176" :y1="108" :x2="244" :y2="108" color="#7dd3fc" :width="1.3" /><ScArrow :x1="256" :y1="108" :x2="324" :y2="108" color="#7dd3fc" :width="1.3" />
</g>
<g class="sc-in" style="--d:.15s">
<rect x="30" y="135" width="400" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="50" y="155" fill="#99f6e4" style="font-size:11px" font-weight="700">Bottom · all nodes · local links</text>
<circle cx="80" cy="168" r="5" fill="#5eead4"/><circle cx="130" cy="168" r="5" fill="#5eead4"/>
<circle cx="180" cy="168" r="5" fill="#5eead4"/><circle cx="230" cy="168" r="5" fill="#5eead4"/>
<circle cx="280" cy="168" r="5" fill="#5eead4"/><circle cx="330" cy="168" r="5" fill="#5eead4"/><circle cx="380" cy="168" r="5" fill="#5eead4"/>
<ScArrow :x1="85" :y1="168" :x2="125" :y2="168" color="#5eead4" :width="1.1" /><ScArrow :x1="135" :y1="168" :x2="175" :y2="168" color="#5eead4" :width="1.1" />
<ScArrow :x1="185" :y1="168" :x2="225" :y2="168" color="#5eead4" :width="1.1" /><ScArrow :x1="235" :y1="168" :x2="275" :y2="168" color="#5eead4" :width="1.1" />
<ScArrow :x1="285" :y1="168" :x2="325" :y2="168" color="#5eead4" :width="1.1" /><ScArrow :x1="335" :y1="168" :x2="375" :y2="168" color="#5eead4" :width="1.1" />
</g>
<!-- search path -->
<g v-click class="sc-in" style="--d:.2s">
<ScArrow :points="[[340,48],[330,108],[280,168]]" color="#fb7185" dashed />
<circle cx="340" cy="48" r="10" fill="none" stroke="#fb7185" stroke-width="2"/>
<circle cx="280" cy="168" r="10" fill="none" stroke="#fb7185" stroke-width="2"/>
<text x="460" y="50" fill="#fecaca" style="font-size:12px" font-weight="700">Search path</text>
<text x="460" y="70" fill="#93a6bd" style="font-size:11px">coarse jumps → local neighbors</text>
</g>
<!-- params -->
<g class="sc-in" style="--d:.12s">
<rect x="580" y="30" width="310" height="140" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="735" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">M · memory vs recall</text>
<text x="735" y="88" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">efConstruction · build quality vs time</text>
<text x="735" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">efSearch · recall vs query latency</text>
<text x="735" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">graph edges cost memory</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨HNSW⁩ یک گراف لایه‌ای است. لایه‌ی بالا گره‌های کم و پرش‌های بلند دارد—مثل بزرگراه. لایه‌های میانی متراکم‌ترند؛ لایه‌ی پایین همه‌ی گره‌ها و پیوندهای محلی را دارد—مثل خیابان‌های محلی.

جستجو از بالا با پرش‌های درشت شروع می‌شود و به‌سمت همسایه‌های محلی پایین می‌آید. با کلیک مسیر را ببینید. هزینه‌ی حافظه بالاست چون یال‌های گراف را نگه می‌دارید. پارامترها: ⁨M⁩ تعادل حافظه و ⁨recall⁩؛ ⁨efConstruction⁩ کیفیت ساخت در برابر زمان ساخت؛ ⁨efSearch⁩ ⁨recall⁩ در برابر تأخیر پرس‌وجو.

</div>
-->

---
layout: default
class: sc
section: IVF
---

<div class="sc-kicker">Index · IVF + PQ</div>

# IVF + Quantization: Search Less, Store Smaller

<div class="sc-lead" style="font-size: 0.8rem">Cluster first · compress codes · over-fetch then rerank with full vectors</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<!-- IVF clusters -->
<g class="sc-in" style="--d:.05s">
<rect x="20" y="15" width="280" height="180" rx="12" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc"/>
<text x="160" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">IVF · clusters</text>
<circle cx="90" cy="100" r="35" fill="none" stroke="#5eead4" stroke-width="1.5"/>
<circle cx="180" cy="85" r="32" fill="none" stroke="#f4c14a" stroke-width="1.5"/>
<circle cx="150" cy="145" r="30" fill="none" stroke="#fb7185" stroke-width="1.5"/>
<circle cx="90" cy="100" r="5" fill="#5eead4"/><circle cx="180" cy="85" r="5" fill="#f4c14a"/>
<circle cx="70" cy="90" r="4" fill="#94a3b8"/><circle cx="100" cy="115" r="4" fill="#94a3b8"/>
<circle cx="165" cy="75" r="4" fill="#94a3b8"/><circle cx="195" cy="95" r="4" fill="#94a3b8"/>
<text x="160" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:10px">search selected clusters</text>
</g>
<!-- PQ -->
<g class="sc-in" style="--d:.12s">
<rect x="320" y="15" width="260" height="180" rx="12" fill="rgba(244,193,74,0.08)" stroke="#f4c14a"/>
<text x="450" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">PQ · smaller codes</text>
<rect x="350" y="60" width="200" height="28" rx="6" fill="rgba(148,163,184,0.15)" stroke="#94a3b8"/>
<text x="450" y="79" text-anchor="middle" fill="#93a6bd" style="font-size:11px">full float vector</text>
<ScArrow :x1="450" :y1="95" :x2="450" :y2="115" color="#f4c14a" :width="2" flow />
<rect x="370" y="120" width="160" height="28" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="450" y="139" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">compact code</text>
<text x="450" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:10px">less memory · some precision loss</text>
</g>
<!-- rerank -->
<g class="sc-in" style="--d:.18s">
<rect x="600" y="15" width="300" height="180" rx="12" fill="rgba(52,211,153,0.08)" stroke="#34d399"/>
<text x="750" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Over-fetch → rerank</text>
<text x="750" y="75" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">100 candidates</text>
<ScArrow :x1="750" :y1="90" :x2="750" :y2="110" color="#5eead4" :width="2" flow />
<text x="750" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">best 10</text>
<text x="750" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:10px">rerank with full vectors</text>
<text x="750" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:10px">scalar: 32-bit → 8-bit · ~4× smaller</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.74rem; color:#d5e0ee">More clusters searched → more recall and latency · PQ trades precision for memory</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨IVF⁩ بردارها را خوشه‌بندی می‌کند و فقط خوشه‌های انتخاب‌شده را جستجو می‌کند. هرچه خوشه‌های بیشتری بگردید، ⁨recall⁩ و تأخیر هر دو بالا می‌روند.

⁨PQ⁩ یا ⁨Product Quantization⁩ کدهای کوچک‌تر می‌سازد: حافظه کمتر، مقداری از دقت از دست می‌رود. الگوی رایج: بیش‌ازحد نامزد بیاورید—مثلاً صد تا—بعد با بردارهای کامل ⁨rerank⁩ کنید تا ده تای برتر بمانند. ⁨Scalar quantization⁩ هم float سی‌و‌دو‌بیتی را به عدد صحیح هشت‌بیتی نزدیک می‌کند و حدود چهار برابر کوچک‌تر می‌شود. اسلاید بعد انتخاب بین ⁨HNSW⁩ و ⁨IVF + PQ⁩ را خلاصه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Choose Index
---

<div class="sc-kicker">Index Choice</div>

# HNSW or IVF + PQ?

<div class="sc-lead" style="font-size: 0.82rem">Choose based on memory and workload</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.65rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.55rem">HNSW</div>
<svg viewBox="0 0 380 90" class="sc-svg mt-1">
<circle cx="60" cy="45" r="10" fill="#f4c14a"/><circle cx="140" cy="30" r="8" fill="#7dd3fc"/>
<circle cx="140" cy="60" r="8" fill="#7dd3fc"/><circle cx="220" cy="45" r="10" fill="#5eead4"/>
<ScArrow :x1="70" :y1="45" :x2="130" :y2="45" color="#f4c14a" :width="1.5" /><ScArrow :x1="148" :y1="35" :x2="210" :y2="35" color="#5eead4" :width="1.5" />
<ScArrow :x1="148" :y1="55" :x2="210" :y2="55" color="#5eead4" :width="1.5" />
<circle cx="300" cy="45" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399"/>
<text x="300" y="49" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="700">fast</text>
</svg>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800; margin-top: 0.35rem">High speed and recall</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">High memory · graph edges live in RAM</div>
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:600; margin-top: 0.45rem">Prefer when memory is available and speed/recall matter most</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.65rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">IVF + PQ</div>
<svg viewBox="0 0 380 90" class="sc-svg mt-1">
<circle cx="80" cy="45" r="28" fill="none" stroke="#7dd3fc"/><circle cx="180" cy="45" r="28" fill="none" stroke="#f4c14a"/>
<circle cx="280" cy="45" r="28" fill="none" stroke="#5eead4"/>
<rect x="155" y="20" width="50" height="50" rx="6" fill="rgba(244,193,74,0.15)" stroke="#f4c14a"/>
<text x="180" y="49" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">PQ</text>
</svg>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top: 0.35rem">Lower memory</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Tune clusters searched · compress codes</div>
<div style="font-size: 0.72rem; color:#fde68a; font-weight:600; margin-top: 0.45rem">Prefer when dataset size and memory are the main constraint</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

قاعده‌ی تقریبی منبع: وقتی حافظه در دسترس است و سرعت و ⁨recall⁩ اولویت دارند، ⁨HNSW⁩ انتخاب طبیعی‌تری است. وقتی اندازه‌ی مجموعه و محدودیت حافظه فشار اصلی‌اند، ⁨IVF⁩ با کوانتیزه‌سازی معمولاً مناسب‌تر است چون کدها کوچک‌ترند و می‌توانید تعداد خوشه‌های جستجو را تنظیم کنید.

هیچ‌کدام جایگزین دیگری برای همه‌ی بارها نیست—بر اساس حافظه و شکل بار کاری انتخاب کنید. بعد به فیلتر متادیتا می‌رسیم که نتایج عملی را واقعی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Filtering
---

<div class="sc-kicker">Filtering</div>

# Metadata Filters Change the Search

<div class="sc-lead" style="font-size: 0.8rem">Filter + similarity · language, product, stock, price, tenant · filters interact with ANN</div>

<div class="sc-card mb-1" style="padding: 0.35rem 0.7rem; text-align: center">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Example filter: <span class="sc-mono">language = en</span></div>
</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.55rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(251,113,133,0.45); color:#fecaca">Pre-filter</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-1">
<rect x="20" y="15" width="70" height="28" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="55" y="34" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">filter</text>
<ScArrow :x1="95" :y1="29" :x2="120" :y2="29" color="#94a3b8" :width="1.5" />
<rect x="125" y="15" width="70" height="28" rx="6" fill="rgba(94,234,212,0.15)" stroke="#5eead4"/>
<text x="160" y="34" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">ANN</text>
<text x="130" y="70" fill="#93a6bd" style="font-size:10px">shrunk set may hurt graph quality</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.55rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(244,193,74,0.5); color:#fde68a">Post-filter</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-1">
<rect x="20" y="15" width="70" height="28" rx="6" fill="rgba(94,234,212,0.15)" stroke="#5eead4"/>
<text x="55" y="34" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">ANN</text>
<ScArrow :x1="95" :y1="29" :x2="120" :y2="29" color="#94a3b8" :width="1.5" />
<rect x="125" y="15" width="70" height="28" rx="6" fill="rgba(244,193,74,0.15)" stroke="#f4c14a"/>
<text x="160" y="34" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">filter</text>
<text x="130" y="70" fill="#93a6bd" style="font-size:10px">top-k may vanish after filter</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.18s; padding: 0.5rem 0.55rem">
<div class="sc-chip good" style="font-size: 0.5rem">Integrated</div>
<svg viewBox="0 0 260 100" class="sc-svg mt-1">
<rect x="40" y="20" width="180" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="130" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">filter-aware search</text>
<text x="130" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">constraints during ANN</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در عمل فقط شباهت کافی نیست: زبان، محصول، موجودی، قیمت، یا ⁨tenant⁩ را باید فیلتر کنید. سه رویکرد رایج است.

⁨Pre-filter⁩ اول فیلتر می‌کند بعد جستجو—ممکن است مجموعه‌ی باقی‌مانده برای گراف ⁨ANN⁩ ضعیف شود. ⁨Post-filter⁩ اول نزدیک‌ترین‌ها را می‌آورد بعد فیلتر می‌کند—ممکن است بیشترِ top-k بعد از فیلتر حذف شوند. ⁨Integrated filtering⁩ محدودیت را داخل جستجوی ایندکس اعمال می‌کند. فیلتر و شباهت باید با هم کار کنند؛ اسلاید بعد معنای دقیق واژه‌ها را با ⁨Hybrid Search⁩ برمی‌گرداند.

</div>
-->

---
layout: default
class: sc
section: Hybrid
---

<div class="sc-kicker">Hybrid Search</div>

# Hybrid Search Combines Meaning and Exact Terms

<div class="sc-lead" style="font-size: 0.8rem">Query: <span class="sc-mono">“E4041 sync failed”</span> · keyword catches the code · vector catches related meaning</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.65rem">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:800">Keyword · BM25</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-1">
<rect x="20" y="10" width="150" height="28" rx="6" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/>
<text x="95" y="29" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">1 · Doc A (E4041)</text>
<rect x="20" y="46" width="150" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="95" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">2 · Doc C</text>
<rect x="20" y="82" width="150" height="28" rx="6" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc"/>
<text x="95" y="101" text-anchor="middle" fill="#93a6bd" style="font-size:11px">3 · Doc D</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.65rem">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:800">Vector · meaning</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-1">
<rect x="20" y="10" width="170" height="28" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="105" y="29" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">1 · Doc B (sync)</text>
<rect x="20" y="46" width="170" height="28" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="105" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">2 · Doc A (E4041)</text>
<rect x="20" y="82" width="170" height="28" rx="6" fill="rgba(94,234,212,0.08)" stroke="#5eead4"/>
<text x="105" y="101" text-anchor="middle" fill="#93a6bd" style="font-size:11px">3 · Doc E</text>
</svg>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-1">
<g class="sc-in" style="--d:.16s">
<ScArrow :points="[[200,20],[200,37],[460,37]]" color="#94a3b8" :width="1.5" dashed />
<ScArrow :points="[[720,20],[720,37],[460,37]]" color="#94a3b8" :width="1.5" dashed />
<ScArrow :x1="460" :y1="37" :x2="460" :y2="55" color="#f4c14a" :width="2" flow />
<rect x="300" y="55" width="320" height="35" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="460" y="77" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">RRF · Doc A rises in both lists · 60 common default</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

جستجوی برداری ممکن است کد محصول یا رشته‌ی خطای دقیق مثل ⁨E4041⁩ را از دست بدهد، چون معنا نزدیک است ولی توکنِ دقیق کم‌رنگ می‌شود. جستجوی کلیدواژه‌ای با ⁨BM25⁩ همان کد را پیدا می‌کند؛ جستجوی برداری اسناد مرتبط معنایی را می‌آورد.

⁨Reciprocal Rank Fusion⁩ یا ⁨RRF⁩ دو فهرست رتبه‌بندی‌شده را ترکیب می‌کند: اسنادی که در هر دو قوی‌اند بالا می‌آیند. ثابت ۶۰ یک پیش‌فرض رایج است—نه قانون مطلق. بعد می‌بینیم این بازیابی چطور به ⁨RAG⁩ وصل می‌شود.

</div>
-->

---
layout: default
class: sc
section: RAG
---

<div class="sc-kicker">RAG</div>

# RAG: Retrieve Context Before Generation

<div class="sc-lead" style="font-size: 0.78rem">Retrieval quality shapes answer quality · wrong chunks → poor answers even with a capable LLM</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.65rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Ahead of time · Indexing</div>
<svg viewBox="0 0 420 130" class="sc-svg mt-1">
<rect x="8" y="40" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="43" y="64" text-anchor="middle" fill="#bae6fd" style="font-size:10px" font-weight="700">Docs</text>
<ScArrow :x1="82" :y1="60" :x2="100" :y2="60" color="#94a3b8" :width="1.5" />
<rect x="105" y="40" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="140" y="64" text-anchor="middle" fill="#bae6fd" style="font-size:10px" font-weight="700">Chunks</text>
<ScArrow :x1="179" :y1="60" :x2="197" :y2="60" color="#94a3b8" :width="1.5" />
<rect x="202" y="40" width="90" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="247" y="64" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">Embeddings</text>
<ScArrow :x1="296" :y1="60" :x2="314" :y2="60" color="#94a3b8" :width="1.5" />
<rect x="319" y="40" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="364" y="64" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">Vector DB</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.65rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Per question · Answering</div>
<svg viewBox="0 0 420 130" class="sc-svg mt-1">
<g v-click>
<rect x="8" y="20" width="75" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="45" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:10px" font-weight="700">Question</text>
<ScArrow :x1="87" :y1="38" :x2="105" :y2="38" color="#94a3b8" :width="1.5" />
<rect x="110" y="20" width="80" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="150" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">Embedding</text>
<ScArrow :x1="194" :y1="38" :x2="212" :y2="38" color="#94a3b8" :width="1.5" />
<rect x="217" y="20" width="90" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="262" y="42" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">Similar chunks</text>
</g>
<g v-click>
<ScArrow :x1="262" :y1="60" :x2="262" :y2="75" color="#5eead4" :width="1.5" flow />
<rect x="60" y="80" width="300" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="210" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Context + question → LLM → Answer</text>
</g>
</svg>
</div>
</div>

<div class="sc-card mt-1" style="padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.72rem; color:#d5e0ee">Production upgrades: permissions-aware metadata filtering · hybrid search · reranking</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨RAG⁩ دو مسیر دارد. از قبل: اسناد را تکه کنید، ⁨Embedding⁩ بگیرید، در پایگاه برداری ایندکس کنید. هنگام پاسخ: سؤال را به بردار تبدیل کنید، قطعه‌های شبیه را بیاورید، بعد زمینه به‌همراه سؤال را به ⁨LLM⁩ بدهید تا جواب بسازد.

با کلیک اول مسیر بازیابی را ببینید؛ با کلیک دوم تولید پاسخ را. کیفیت بازیابی کیفیت جواب را شکل می‌دهد—قطعه‌ی اشتباه یعنی جواب ضعیف، حتی اگر مدل زبانی توانمند باشد. در پروداکشن معمولاً فیلتر متادیتای آگاه از مجوز، ⁨Hybrid Search⁩، و ⁨reranking⁩ اضافه می‌شود. بعد به مقیاس و عملیات می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Scaling and Operating Vector Search

<div class="sc-lead" style="font-size: 0.8rem">Shard · replicate · compress · plan deletes and embedding-model migrations</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="70" width="100" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="70" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Router</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="125" :y1="85" :x2="170" :y2="85" color="#5eead4" :width="1.8" />
<ScArrow :x1="125" :y1="95" :x2="170" :y2="95" color="#5eead4" :width="1.8" />
<ScArrow :x1="125" :y1="105" :x2="170" :y2="105" color="#5eead4" :width="1.8" />
<rect x="180" y="20" width="110" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="235" y="47" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard 1</text>
<rect x="180" y="75" width="110" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="235" y="102" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard 2</text>
<rect x="180" y="130" width="110" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="235" y="157" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard 3</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="295" :y1="42" :x2="340" :y2="42" color="#f4c14a" :width="1.6" />
<ScArrow :x1="295" :y1="97" :x2="340" :y2="97" color="#f4c14a" :width="1.6" />
<ScArrow :x1="295" :y1="152" :x2="340" :y2="152" color="#f4c14a" :width="1.6" />
<rect x="350" y="65" width="140" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="420" y="92" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Merge</text>
<text x="420" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">top results</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="540" y="25" width="360" height="145" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="720" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Replication → capacity + resilience</text>
<text x="720" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Compression / disk indexes → less RAM</text>
<text x="720" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Deletes → background index work</text>
<text x="720" y="135" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">New embedding model → new vectors</text>
<text x="720" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">build new index · then switch traffic</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

برای مقیاس: داده را ⁨shard⁩ کنید، پرس‌وجو را به شاردها بفرستید، نتایج برتر را ادغام کنید. ⁨Replication⁩ ظرفیت پرس‌وجو و تاب‌آوری را بالا می‌برد. فشرده‌سازی یا ایندکس‌های مبتنی بر دیسک هزینه‌ی حافظه را کم می‌کند.

حذف‌ها ممکن است کار پس‌زمینه‌ی ایندکس راه بیندازند. اگر مدل ⁨Embedding⁩ عوض شود، باید بردارها را از نو بسازید—معمولاً ایندکس جدید می‌سازید و بعد ترافیک را سوییچ می‌کنید. اسلاید بعد گزینه‌های محصول را گروه‌بندی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Options
---

<div class="sc-kicker">Ecosystem</div>

# Choosing Where Vector Search Lives

<div class="sc-lead" style="font-size: 0.8rem">Dedicated systems · existing databases with vectors · libraries inside the app</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.55rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.5rem">Dedicated</div>
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:800; margin-top: 0.35rem">Vector-first systems</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.45">Pinecone · Milvus · Weaviate · Qdrant · Chroma</div>
<svg viewBox="0 0 280 55" class="sc-svg mt-1">
<rect x="40" y="10" width="200" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="140" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">large sets · high throughput</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.65rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Existing DBs</div>
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:800; margin-top: 0.35rem">Add vector support</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.45">PostgreSQL + pgvector · Elasticsearch / OpenSearch · Redis · MongoDB</div>
<svg viewBox="0 0 280 55" class="sc-svg mt-1">
<rect x="40" y="10" width="200" height="35" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="140" y="32" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">simpler ops if already there</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.55rem 0.65rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.5rem">Library</div>
<div style="font-size: 0.78rem; color:#fde68a; font-weight:800; margin-top: 0.35rem">FAISS</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.45">A search library — not a database</div>
<svg viewBox="0 0 280 55" class="sc-svg mt-1">
<rect x="20" y="8" width="240" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="140" y="32" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">no replication · backups · ACL · online updates</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

گزینه‌ها را سه گروه ببینید. سیستم‌های اختصاصی مثل ⁨Pinecone⁩، ⁨Milvus⁩، ⁨Weaviate⁩، ⁨Qdrant⁩، ⁨Chroma⁩ برای مجموعه‌های برداری خیلی بزرگ، توان عملیاتی بالا، یا نیازهای پیشرفته مناسب‌ترند.

اگر زیرساخت فعلی دارید، افزودن پشتیبانی برداری به ⁨PostgreSQL + pgvector⁩، ⁨Elasticsearch / OpenSearch⁩، ⁨Redis⁩ یا ⁨MongoDB⁩ اغلب از نظر عملیات ساده‌تر است. ⁨FAISS⁩ یک کتابخانه‌ی جستجو در سطح اپلیکیشن است، نه پایگاه داده—تکثیر، پشتیبان‌گیری، کنترل دسترسی، یا به‌روزرسانی آنلاین را خودش مدیریت نمی‌کند. اسلاید بعد می‌گوید کی اصلاً به جستجوی برداری نیاز دارید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When a Vector Database Fits

<div class="sc-lead" style="font-size: 0.8rem">Keep the source of truth in a relational or document database · embedding quality and chunking matter</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="420" height="160" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="230" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Good fit · similarity-heavy</text>
<text x="230" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">semantic search · recommendations</text>
<text x="230" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">image / audio similarity · duplicate detection</text>
<text x="230" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">RAG</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="480" y="20" width="420" height="160" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="690" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Not built for</text>
<text x="690" y="95" text-anchor="middle" fill="#fda4af" style="font-size:12px">transactions · joins</text>
<text x="690" y="125" text-anchor="middle" fill="#fda4af" style="font-size:12px">exact order lookups</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.45rem 0.8rem; text-align: center">
<div style="font-size: 0.76rem; color:#fde68a; font-weight:700">Main database (source of truth) + vector index (similarity path)</div>
</div>
<!--
<div dir="rtl" lang="fa">

جستجوی برداری وقتی مفید است که بار کاری شباهت‌محور باشد: جستجوی معنایی، پیشنهاد، شباهت تصویر یا صدا، تشخیص تکراری، و ⁨RAG⁩. برای تراکنش، جوین، یا جست‌وجوی دقیق سفارش ساخته نشده است.

منبع حقیقت را در پایگاه رابطه‌ای یا سندی نگه دارید و ایندکس برداری را کنارش بگذارید—نه به‌جایش. انتخاب مدل ⁨Embedding⁩ و چگونگی ⁨chunking⁩ اسناد اغلب به‌اندازه‌ی انتخاب خودِ پایگاه مهم‌اند. اسلاید آخر ایده‌ی مرکزی را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# The Core Idea

<div class="sc-lead" style="font-size: 0.82rem">Represent → Index → Retrieve · meaning becomes geometry</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="130" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="85" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Content</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="155" :y1="67" :x2="185" :y2="67" color="#94a3b8" :width="2" />
<rect x="190" y="40" width="130" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="255" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Embeddings</text>
</g>
<g class="sc-in" style="--d:.15s">
<ScArrow :x1="325" :y1="67" :x2="355" :y2="67" color="#94a3b8" :width="2" />
<rect x="360" y="40" width="150" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="435" y="72" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Vector search</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="515" :y1="67" :x2="545" :y2="67" color="#94a3b8" :width="2" />
<rect x="550" y="40" width="130" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="615" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Application</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="720" y="25" width="180" height="85" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="810" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:11px">source of truth</text>
<text x="810" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">main database</text>
<ScArrow :x1="680" :y1="67" :x2="715" :y2="67" color="#7dd3fc" :width="1.5" dashed />
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.65rem">
<div style="font-size: 0.72rem; color:#d5e0ee">ANN makes large-scale search practical · filtering + hybrid improve real results</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem">
<div style="font-size: 0.72rem; color:#d5e0ee">Vector search works alongside a source-of-truth database</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Is your key search problem exact matching — or similarity of meaning?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی متصل: محتوا را با ⁨Embedding⁩ به هندسه تبدیل کنید، ایندکس کنید، بازیابی کنید. ⁨ANN⁩ جستجوی مقیاس بزرگ را عملی می‌کند؛ فیلتر و ⁨Hybrid Search⁩ نتایج واقعی را بهتر می‌کنند؛ جستجوی برداری کنار پایگاه منبع حقیقت کار می‌کند، نه به‌جای آن.

با کلیک سؤال عملی را بپرسید: مسئله‌ی کلیدی جستجوی سیستم شما تطبیق دقیق است یا شباهت معنا؟ این دعوت به ارزیابی یک نیاز واقعی است. ممنون که تا پایان همراه بودید.

</div>
-->
