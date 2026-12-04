---
theme: default
title: Full-Text Search Engines
info: |
  Full-Text Search Engines — System Design Fundamentals, Session 60.
  A Persian-narrated educational video covering why SQL LIKE fails at scale,
  the inverted index and posting lists, text analysis, BM25 relevance,
  field boosting, fuzzy matching and autocomplete, filters vs queries,
  faceted aggregations, segments and near real-time refresh, sharding and
  scatter-gather, deep pagination, dual writes vs CDC, zero-downtime
  reindexing with aliases, limitations, and hybrid search.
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
  ogTitle: Full-Text Search Engines
  ogDescription: Fast, Forgiving, and Relevant — inverted index, BM25, and search at scale
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 60</div>
<h1 style="font-size: 2.15rem; line-height: 1.05">Full-Text Search Engines:<br><span style="color:#99f6e4">Fast, Forgiving, and Relevant</span></h1>
<div class="mt-3 text-base muted leading-snug">Companion to primary databases — not a replacement</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.64rem; padding: 0.1rem 0.48rem">Inverted Index</span>
<span class="sc-chip gold" style="font-size: 0.64rem; padding: 0.1rem 0.48rem">BM25</span>
<span class="sc-chip" style="font-size: 0.64rem; padding: 0.1rem 0.48rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">NRT Search</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="95" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6"/>
<text x="91" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">User query</text>
<text x="91" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">"red running shoes"</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M176 130 H220" stroke="#5eead4" stroke-width="2"/>
<polygon points="220,125 232,130 220,135" fill="#5eead4"/>
<rect x="240" y="80" width="140" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="310" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Search</text>
<text x="310" y="144" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Engine</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M390 130 H430" stroke="#f4c14a" stroke-width="2"/>
<polygon points="430,125 442,130 430,135" fill="#f4c14a"/>
<rect x="450" y="55" width="42" height="28" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a"/>
<text x="471" y="74" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">#1</text>
<rect x="450" y="95" width="42" height="28" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="471" y="114" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">#2</text>
<rect x="450" y="135" width="42" height="28" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a"/>
<text x="471" y="154" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">#3</text>
<text x="471" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:10px">ranked</text>
</g>
</svg>
<div class="mt-1 grid grid-cols-2 gap-2" style="font-size: 0.62rem">
<div class="sc-card" style="padding: 0.35rem 0.5rem; color:#fecaca">Why SQL LIKE fails at scale</div>
<div class="sc-card" style="padding: 0.35rem 0.5rem; color:#99f6e4">Inverted index core</div>
<div class="sc-card" style="padding: 0.35rem 0.5rem; color:#fde68a">BM25 ranking</div>
<div class="sc-card" style="padding: 0.35rem 0.5rem; color:#e9d5ff">Companion to primary DBs</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصتم. موضوع امروز ⁨Full-Text Search Engines⁩ است: موتورهایی که جستجو را سریع، بخشنده، و مرتبط می‌کنند.

روی اسلاید مسیر را ببینید: کاربر «⁨red running shoes⁩» می‌نویسد، موتور جستجو نتیجه را آنی و رتبه‌بندی‌شده برمی‌گرداند. در این ویدیو می‌بینیم چرا ⁨SQL LIKE⁩ در مقیاس شکست می‌خورد، ⁨Inverted Index⁩ و ⁨BM25⁩ چطور کار می‌کنند، و چرا موتور جستجو معمولاً همراه پایگاه اصلی است—نه جایگزین آن.

در حدود دوازده تا پانزده دقیقه تحلیل متن، ویژگی‌های جستجو، سگمنت‌ها، شاردینگ، همگام‌سازی، و محدودیت‌ها را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Problem: Why SQL LIKE Fails

<div class="sc-lead" style="font-size: 0.84rem">Users expect fast, ranked, forgiving search — `LIKE` delivers none of that at scale</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Slow</div>
<div style="font-size: 0.72rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Full-table scan</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem; line-height: 1.35"><span class="sc-mono">WHERE name LIKE '%shoes%'</span> — leading wildcard; B-Tree cannot help</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.5rem">No relevance</div>
<div style="font-size: 0.72rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Identical scores</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem; line-height: 1.35">Title "Red Running Shoes" = footnote mentioning "shoes"</div>
</div>
<div class="sc-card bad sc-in" style="--d:.15s; padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Too literal</div>
<div style="font-size: 0.72rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">Misses variants</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem; line-height: 1.35">"running" misses "daily runs"; "shoos" → 0 results</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="20" y="20" width="420" height="90" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="230" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">SQL LIKE · 10M rows</text>
<text x="230" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">scan every row · no ranking · no typo tolerance</text>
<text x="230" y="94" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="600">full-table scan</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M460 65 H510" stroke="#94a3b8" stroke-width="2"/>
<polygon points="510,60 522,65 510,70" fill="#94a3b8"/>
<rect x="540" y="20" width="360" height="90" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="720" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">User expectation</text>
<text x="720" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fast · ranked by relevance · forgiving</text>
<text x="720" y="94" text-anchor="middle" fill="#6ee7b7" style="font-size:11px" font-weight="600">instant top results</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

سه شکست ⁨LIKE⁩ را روشن بگویید. اول سرعت: ⁨`WHERE name LIKE '%shoes%'`⁩ با وایلدکارد اول، ایندکس ⁨B-Tree⁩ کمک نمی‌کند و روی میلیون‌ها ردیف ⁨Full Table Scan⁩ می‌شود. دوم مرتبط‌بودن: عنوان «⁨Red Running Shoes⁩» و یک پاورقی که فقط «⁨shoes⁩» دارد امتیاز یکسان می‌گیرند. سوم لفظی‌بودن: «⁨running⁩» «⁨daily runs⁩» را پیدا نمی‌کند و غلط املایی «⁨shoos⁩» صفر نتیجه می‌دهد.

کاربر انتظار دارد سریع، رتبه‌بندی‌شده، و بخشنده باشد—⁨SQL⁩ معمولی این را در مقیاس نمی‌دهد.

</div>
-->

---
layout: default
class: sc
section: Landscape
---

<div class="sc-kicker">Landscape</div>

# What Is a Full-Text Search Engine?

<div class="sc-lead" style="font-size: 0.84rem">Lucene at the core · distributed engines on top · lighter alternatives · built-in DB search</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.5rem">Lucene core</div>
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Apache Lucene</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Java search library — the foundation many engines build on</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.5rem">Distributed</div>
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Elasticsearch · OpenSearch · Solr</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Elasticsearch widely used · OpenSearch AWS-led fork (2021) · Apache Solr</div>
</div>
<div class="sc-card sc-in" style="--d:.15s; padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Lightweight / Modern</div>
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700; margin-top: 0.3rem">Meilisearch · Typesense</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Focus on simplicity and fast typo-tolerance</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Built-in</div>
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700; margin-top: 0.3rem">PostgreSQL full-text search</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Good for basic needs — limited for advanced ranking and scale</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مرزها را جدا کنید: ⁨Apache Lucene⁩ کتابخانه‌ی جاوا و هسته‌ی جستجوست. روی آن سیستم‌های توزیع‌شده ساخته می‌شوند: ⁨Elasticsearch⁩ که بسیار رایج است، ⁨OpenSearch⁩ فورک تحت هدایت ⁨AWS⁩ از ۲۰۲۱، و ⁨Apache Solr⁩.

جایگزین‌های سبک‌تر مثل ⁨Meilisearch⁩ و ⁨Typesense⁩ روی سادگی و تحمل غلط املایی سریع تمرکز دارند. ⁨PostgreSQL⁩ هم جستجوی تمام‌متنی داخلی دارد—برای نیاز پایه‌ای خوب است، ولی برای رتبه‌بندی پیشرفته و مقیاس محدودتر است.

</div>
-->

---
layout: default
class: sc
section: Inverted Index
---

<div class="sc-kicker">Core Structure</div>

# The Core Data Structure: The Inverted Index

<div class="sc-lead" style="font-size: 0.82rem">Like a book index — terms map to document IDs, not documents to words</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.7rem; color:#bae6fd; font-weight:700">Forward index · Documents → Words</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-1">
<text x="20" y="28" fill="#93a6bd" style="font-size:12px" class="sc-mono">Doc 1: "red running shoes"</text>
<text x="20" y="56" fill="#93a6bd" style="font-size:12px" class="sc-mono">Doc 2: "blue running jacket"</text>
<text x="20" y="84" fill="#93a6bd" style="font-size:12px" class="sc-mono">Doc 3: "red leather shoes"</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.7rem; color:#a7f3d0; font-weight:700">Inverted index · Terms → Document IDs</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-1">
<text x="20" y="28" fill="#99f6e4" style="font-size:13px" class="sc-mono" font-weight="700">red → [1, 3]</text>
<text x="20" y="56" fill="#99f6e4" style="font-size:13px" class="sc-mono" font-weight="700">running → [1, 2]</text>
<text x="20" y="84" fill="#99f6e4" style="font-size:13px" class="sc-mono" font-weight="700">shoes → [1, 3]</text>
</svg>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:600">Book analogy: the index at the back maps terms to page numbers — lookup without reading every page</div>
</div>
<!--
<div dir="rtl" lang="fa">

استعاره‌ی کتاب را بگویید: ایندکس پشت کتاب واژه را به شماره صفحه می‌برد. ⁨Forward Index⁩ از سند به واژه‌هاست؛ ⁨Inverted Index⁩ برعکس می‌کند: از ترم به شناسه‌ی اسناد.

مثال را قدم‌به‌قدم بخوانید: سند ۱ «⁨red running shoes⁩»، سند ۲ «⁨blue running jacket⁩»، سند ۳ «⁨red leather shoes⁩». پس ⁨red → [1, 3]⁩، ⁨running → [1, 2]⁩، ⁨shoes → [1, 3]⁩. با این وارونگی، پیدا کردن یک ترم بدون خواندن کل اسناد آنی می‌شود.

</div>
-->

---
layout: default
class: sc
section: Posting Lists
---

<div class="sc-kicker">Posting Lists</div>

# Inside the Posting List

<div class="sc-lead" style="font-size: 0.84rem">Not just IDs — frequency and positions power scoring and phrase search</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip teal" style="font-size: 0.5rem">Document IDs</div>
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Sorted lists</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem">Fast set operations — intersect &amp; union</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip gold" style="font-size: 0.5rem">Term Frequency</div>
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">TF per document</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem">How many times the term appears</div>
</div>
<div class="sc-card sc-in" style="--d:.15s; padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Positions</div>
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">Token offsets</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem">Phrase search &amp; proximity</div>
</div>
</div>

<div class="sc-card good mt-2" style="padding: 0.55rem 0.9rem">
<div style="font-size: 0.68rem; color:#93a6bd; margin-bottom: 0.25rem">Example enriched posting</div>
<pre class="sc-mono" style="margin:0; font-size: 0.78rem; color:#a7f3d0; white-space: pre-wrap; line-height: 1.45">shoes → [doc: 1, freq: 1, pos: [2]], [doc: 3, freq: 1, pos: [2]]</pre>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Posting List⁩ فقط لیست شناسه نیست. ⁨Document ID⁩ها مرتب‌اند تا اشتراک و اجتماع سریع شود. ⁨Term Frequency⁩ یا ⁨TF⁩ می‌گوید ترم چند بار در هر سند آمده—برای امتیاز مرتبط‌بودن حیاتی است. ⁨Positions⁩ آفست دقیق توکن‌ها را نگه می‌دارد تا جستجوی عبارتی و نزدیکی ممکن شود.

مثال را بلند بخوانید: ⁨shoes → [doc: 1, freq: 1, pos: [2]], [doc: 3, freq: 1, pos: [2]]⁩. این متادیتا پایه‌ی رتبه‌بندی و عبارت است، نه فقط تطبیق خام.

</div>
-->

---
layout: default
class: sc
section: Analysis
---

<div class="sc-kicker">Text Analysis</div>

# Text Analysis: From Raw Text to Terms

<div class="sc-lead" style="font-size: 0.82rem">Pipeline for <span class="sc-mono">"The Red Running Shoes"</span> — same analysis must run on queries</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="10" y="55" width="150" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="85" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">Raw text</text>
<text x="85" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:10px">The Red Running…</text>
</g>
<path d="M170 90 H195" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="205" y="40" width="155" height="100" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="282" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">1. Tokenize</text>
<text x="282" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">The | Red |</text>
<text x="282" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">Running | Shoes</text>
</g>
<path d="M370 90 H395" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="405" y="40" width="155" height="100" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="482" y="68" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2. Lowercase</text>
<text x="482" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">the | red |</text>
<text x="482" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">running | shoes</text>
</g>
<path d="M570 90 H595" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="605" y="40" width="140" height="100" rx="10" fill="rgba(168,85,247,0.1)" stroke="#c4b5fd"/>
<text x="675" y="68" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">3. Stop words</text>
<text x="675" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:10px">drop "the"</text>
<text x="675" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">red | running | shoes</text>
</g>
<path d="M755 90 H780" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="790" y="40" width="120" height="100" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="850" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">4. Stem</text>
<text x="850" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:10px" class="sc-mono">red | run | shoe</text>
</g>
</svg>

<div v-click class="sc-card mt-1" style="padding: 0.4rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.72rem; color:#fde68a; font-weight:600">Synonyms: "sneakers" → "shoes" · "laptop" → "notebook"</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایپلاین را مرحله‌به‌مرحله با کلیک‌ها پیش ببرید. متن خام «⁨The Red Running Shoes⁩» اول ⁨Tokenize⁩ می‌شود، بعد کوچک‌حرف، بعد حذف ⁨Stop Words⁩ مثل «⁨the⁩»، و در نهایت ⁨Stemming⁩ به ریشه‌ها: ⁨red | run | shoe⁩.

تأکید کنید همان تحلیل باید روی کوئری هم اعمال شود تا تطبیق‌ها هم‌تراز بمانند. با کلیک آخر مترادف‌ها را بگویید: مثلاً ⁨sneakers → shoes⁩ و ⁨laptop → notebook⁩.

</div>
-->

---
layout: default
class: sc
section: Mapping
---

<div class="sc-kicker">Product Decision</div>

# Analysis Is a Product Decision &amp; Field Mapping

<div class="sc-lead" style="font-size: 0.8rem">Aggressive stemming finds more — and more false positives; not every field should be analyzed the same way</div>

<table class="w-full text-sm mt-1" style="border-collapse: separate; border-spacing: 0 0.28rem; font-size: 0.72rem">
<thead>
<tr style="color:#93a6bd; text-align: left">
<th style="padding: 0.2rem 0.55rem">Field</th>
<th style="padding: 0.2rem 0.55rem">Type</th>
<th style="padding: 0.2rem 0.55rem">Purpose</th>
</tr>
</thead>
<tbody>
<tr class="sc-in" style="--d:.04s">
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 8px 0 0 8px; color:#99f6e4; font-weight:700" class="sc-mono">name, description</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); color:#d5e0ee">Analyzed text</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 0 8px 8px 0; color:#93a6bd">Search &amp; ranking</td>
</tr>
<tr class="sc-in" style="--d:.08s">
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 8px 0 0 8px; color:#fde68a; font-weight:700" class="sc-mono">sku, model number</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); color:#d5e0ee">Exact keyword</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 0 8px 8px 0; color:#93a6bd">Stemming <span class="sc-mono">XR-200</span> breaks it!</td>
</tr>
<tr class="sc-in" style="--d:.12s">
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 8px 0 0 8px; color:#e9d5ff; font-weight:700" class="sc-mono">brand</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); color:#d5e0ee">Text AND keyword</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 0 8px 8px 0; color:#93a6bd">Searchable + filterable as <span class="sc-mono">brand.keyword</span></td>
</tr>
<tr class="sc-in" style="--d:.16s">
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 8px 0 0 8px; color:#bae6fd; font-weight:700" class="sc-mono">price</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); color:#d5e0ee">Number</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 0 8px 8px 0; color:#93a6bd">Range filtering, sorting</td>
</tr>
<tr class="sc-in" style="--d:.2s">
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 8px 0 0 8px; color:#a7f3d0; font-weight:700" class="sc-mono">created_at</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); color:#d5e0ee">Date</td>
<td style="padding: 0.4rem 0.55rem; background: rgba(16,27,43,0.9); border-radius: 0 8px 8px 0; color:#93a6bd">Recency boosts, date filters</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

تحلیل فیلد یک تصمیم محصول است، نه فقط تنظیم فنی. ⁨Stemming⁩ تهاجمی نتایج بیشتری می‌آورد ولی مثبت کاذب زیاد می‌کند؛ مترادف بد جستجو را تصادفی حس می‌کند.

جدول نگاشت را مرور کنید: ⁨name⁩ و ⁨description⁩ متن تحلیل‌شده برای جستجو و رتبه؛ ⁨sku⁩ و شماره مدل ⁨keyword⁩ دقیق—stem کردن ⁨XR-200⁩ آن را خراب می‌کند؛ ⁨brand⁩ هم متن و هم ⁨keyword⁩ تا قابل جستجو و فیلتر با ⁨brand.keyword⁩ باشد؛ ⁨price⁩ عدد؛ ⁨created_at⁩ تاریخ برای تازگی و فیلتر.

</div>
-->

---
layout: default
class: sc
section: Query Exec
---

<div class="sc-kicker">Query Execution</div>

# Executing a Query: Lookup and Intersect

<div class="sc-lead" style="font-size: 0.8rem">Query <span class="sc-mono">"red shoes"</span> → terms <span class="sc-mono">red</span>, <span class="sc-mono">shoe</span> — never scans full document text</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="8" y="25" width="110" height="50" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="63" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Query</text>
</g>
<path d="M128 50 H155" stroke="#94a3b8" stroke-width="1.6"/>
<g class="sc-in" style="--d:.08s">
<rect x="165" y="25" width="110" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="220" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Analyzer</text>
</g>
<path d="M285 50 H312" stroke="#94a3b8" stroke-width="1.6"/>
<g class="sc-in" style="--d:.12s">
<rect x="322" y="25" width="140" height="50" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="392" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Posting lists</text>
</g>
<path d="M472 50 H499" stroke="#94a3b8" stroke-width="1.6"/>
<g class="sc-in" style="--d:.16s">
<rect x="509" y="25" width="160" height="50" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="589" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Sorted intersect</text>
</g>
<path d="M679 50 H706" stroke="#94a3b8" stroke-width="1.6"/>
<g class="sc-in" style="--d:.2s">
<rect x="716" y="25" width="190" height="50" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="811" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Candidate set</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.7rem; color:#99f6e4; font-weight:700">Boolean · AND / OR</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem; line-height: 1.4"><span class="sc-mono">red → [1, 3]</span> · <span class="sc-mono">shoe → [1, 3]</span><br/>AND = intersect → <span class="sc-mono">[1, 3]</span> · OR = union<br/>Fast on sorted lists</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.7rem; color:#fde68a; font-weight:700">Phrase · "running shoes"</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem; line-height: 1.4">Verify relative positions<br/><span class="sc-mono">running</span> at pos 1, <span class="sc-mono">shoes</span> at pos 2</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

اجرای کوئری را خطی توضیح دهید: «⁨red shoes⁩» تحلیل می‌شود به ⁨red⁩ و ⁨shoe⁩؛ لیست‌های ارسال خوانده می‌شوند؛ برای ⁨AND⁩ اشتراک روی لیست‌های مرتب—پیچیدگی در حد ⁨O(N+M)⁩ نه اسکن میلیون ردیف؛ برای ⁨OR⁩ اجتماع. جستجوی عبارتی «⁨running shoes⁩» موقعیت نسبی را چک می‌کند: ⁨running⁩ در پوزیشن ۱ و ⁨shoes⁩ در ۲.

نکته‌ی کلیدی: موتور هرگز متن کامل اسناد را اسکن نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: BM25
---

<div class="sc-kicker">Relevance</div>

# Relevance Scoring: BM25 Fundamentals

<div class="sc-lead" style="font-size: 0.8rem">Default in Elasticsearch &amp; OpenSearch — TF saturates · IDF rewards rarity · length normalizes</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.65rem">
<div class="sc-chip teal" style="font-size: 0.5rem">1 · Term Frequency</div>
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">More hits help — then flatten</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem; line-height: 1.35">Saturates (k≈1.2). 50 mentions does not beat 5 mentions tenfold</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.65rem">
<div class="sc-chip gold" style="font-size: 0.5rem">2 · IDF</div>
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Rare words weigh more</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem; line-height: 1.35">"waterproof" &gt; "shoes" — Inverse Document Frequency</div>
</div>
<div class="sc-card sc-in" style="--d:.15s; padding: 0.5rem 0.65rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">3 · Doc Length</div>
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700; margin-top: 0.3rem">Short matches win</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem; line-height: 1.35">A short title beats a passing mention in a 2000-word article</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<text x="20" y="20" fill="#93a6bd" style="font-size:11px">BM25 TF factor vs raw count</text>
<path d="M40 95 H400" stroke="#2a3f5c" stroke-width="1.5"/>
<path d="M40 95 V20" stroke="#2a3f5c" stroke-width="1.5"/>
<path d="M40 95 Q120 30 280 28 T400 25" fill="none" stroke="#5eead4" stroke-width="2.2"/>
<path d="M40 95 L160 55 L280 25 L400 10" fill="none" stroke="#fb7185" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.7"/>
<text x="280" y="55" fill="#99f6e4" style="font-size:11px" font-weight="700">BM25 saturates</text>
<text x="300" y="90" fill="#fda4af" style="font-size:10px">raw TF (linear)</text>
<rect x="460" y="25" width="430" height="70" rx="10" fill="rgba(94,234,212,0.08)" stroke="#5eead4"/>
<text x="675" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Diminishing returns stop keyword stuffing</text>
<text x="675" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">k ≈ 1.2 · rarity powers IDF · length normalizes score</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨BM25⁩ الگوریتم امتیازدهی پیش‌فرض در ⁨Elasticsearch⁩ و ⁨OpenSearch⁩ است. سه ستون: ⁨TF⁩ با بازده نزولی—با ⁨k≈1.2⁩ اشباع می‌شود تا پنجاه تکرار ده برابر پنج تکرار نشود و ⁨Keyword Stuffing⁩ بی‌اثر شود. ⁨IDF⁩ به واژه‌های نادر مثل «⁨waterproof⁩» وزن بیشتر از واژه‌ی رایج «⁨shoes⁩» می‌دهد. طول سند عنوان کوتاه منطبق را بالاتر از اشاره‌ی گذرا در مقاله‌ی دوهزارکلمه‌ای می‌گذارد.

منحنی اشباع را با خط خط‌چین ⁨TF⁩ خام مقایسه کنید.

</div>
-->

---
layout: default
class: sc
section: Tuning
---

<div class="sc-kicker">Tuning</div>

# Tuning Relevance: Field Boosting and Business Signals

<div class="sc-lead" style="font-size: 0.82rem">Weight fields · blend BM25 with popularity, stock, and recency</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Field boosting</div>
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Name matches weigh more</div>
<pre class="sc-mono mt-2" style="margin:0; font-size: 0.72rem; color:#99f6e4; white-space: pre-wrap; line-height: 1.4">"fields": ["name^3", "description"]</pre>
<div class="sc-card-sub mt-2" style="font-size: 0.64rem">Matches in <span class="sc-mono">name</span> carry 3× weight</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Business signals</div>
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Blend beyond pure text</div>
<div class="sc-card-sub mt-2" style="font-size: 0.68rem; line-height: 1.45">Combine BM25 relevance with popularity, stock availability, and recency</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
<g class="sc-in" style="--d:.18s">
<rect x="40" y="25" width="180" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="130" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Multi-match</text>
<path d="M230 55 H280" stroke="#5eead4" stroke-width="2"/>
<polygon points="280,50 292,55 280,60" fill="#5eead4"/>
<rect x="300" y="15" width="280" height="80" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="440" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Scoring calculator</text>
<text x="440" y="72" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">name × 3 · description × 1</text>
<path d="M590 55 H640" stroke="#f4c14a" stroke-width="2"/>
<polygon points="640,50 652,55 640,60" fill="#f4c14a"/>
<rect x="660" y="25" width="220" height="60" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="770" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">+ business metrics</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

برای فروشگاه یا پلتفرم محتوا، مهندس‌ها مرتبط‌بودن را تنظیم می‌کنند. ⁨Field Boosting⁩ وزن فیلد را بالا می‌برد—مثال نحو: ⁨`"fields": ["name^3", "description"]`⁩ یعنی تطبیق در نام سه برابر وزن دارد.

سپس امتیاز ⁨BM25⁩ با سیگنال‌های کسب‌وکار ترکیب می‌شود: محبوبیت، موجودی انبار، و تازگی. دیاگرام را دنبال کنید: ⁨Multi-match⁩ به ماشین امتیازدهی، با ضریب عنوان، و بعد لایه‌ی متریک‌های تجاری.

</div>
-->

---
layout: default
class: sc
section: UX Features
---

<div class="sc-kicker">Forgiving UX</div>

# Fuzzy Matching and Autocomplete

<div class="sc-lead" style="font-size: 0.8rem">Typos via edit distance · prefixes via edge n-grams · snippets via highlighting</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Fuzzy · Levenshtein</div>
<div style="font-size: 0.76rem; color:#fecaca; font-weight:700; margin-top: 0.25rem">"shoos" → 1 edit from "shoes"</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem; line-height: 1.35">Typically limited to 1 or 2 edits to prevent noise</div>
<svg viewBox="0 0 360 48" class="sc-svg mt-1">
<text x="40" y="30" fill="#fda4af" style="font-size:14px" class="sc-mono" font-weight="700">shoos</text>
<path d="M100 24 H160" stroke="#f4c14a" stroke-width="1.8"/>
<text x="130" y="16" text-anchor="middle" fill="#fde68a" style="font-size:10px">Δ=1</text>
<text x="200" y="30" fill="#a7f3d0" style="font-size:14px" class="sc-mono" font-weight="700">shoes</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Autocomplete · Edge N-Grams</div>
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700; margin-top: 0.25rem">Index prefixes of "running"</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.62rem; line-height: 1.4">r · ru · run · runn · runni · runnin · running</div>
<div style="font-size: 0.64rem; color:#a7f3d0; margin-top: 0.35rem; font-weight:600">User types "run" → fast prefix match</div>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:600">Highlighting: return marked snippets that explain why a document matched</div>
</div>
<!--
<div dir="rtl" lang="fa">

بخشندگی جستجو از دو ابزار می‌آید. ⁨Fuzzy Matching⁩ با فاصله‌ی ویرایش ⁨Levenshtein⁩: «⁨shoos⁩» یک ویرایش از «⁨shoes⁩» است؛ معمولاً به یک یا دو ویرایش محدود می‌شود تا نویز نیاید.

⁨Autocomplete⁩ با ⁨Edge N-Grams⁩: پیشوندهای «⁨running⁩» ایندکس می‌شوند—⁨r⁩، ⁨ru⁩، ⁨run⁩، …—پس وقتی کاربر «⁨run⁩» تایپ می‌کند تطبیق پیشوندی سریع است. ⁨Highlighting⁩ تکه‌های علامت‌خورده برمی‌گرداند تا بگوید چرا سند مطابقت داشته.

</div>
-->

---
layout: default
class: sc
section: Filters
---

<div class="sc-kicker">Queries vs Filters</div>

# Filters vs Queries: Narrowing Down Results

<div class="sc-lead" style="font-size: 0.8rem">Scored text in <span class="sc-mono">must</span> · binary constraints in <span class="sc-mono">filter</span> — filters do not affect score</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.5rem">Query / must</div>
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Scored clause</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem; line-height: 1.4">Determines BM25 relevance rank</div>
<pre class="sc-mono mt-2" style="margin:0; font-size: 0.68rem; color:#d5e0ee; white-space: pre-wrap; line-height: 1.4">must: match "running shoes"</pre>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.5rem">Filter</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Exact yes / no</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem; line-height: 1.4">Do NOT affect score · cacheable · fast bitsets</div>
<pre class="sc-mono mt-2" style="margin:0; font-size: 0.68rem; color:#d5e0ee; white-space: pre-wrap; line-height: 1.4">filter: price &lt; 100
filter: brand == "Nike"</pre>
</div>
</div>

<div class="sc-card good mt-2" style="padding: 0.45rem 0.9rem; text-align: center">
<div style="font-size: 0.76rem; color:#a7f3d0; font-weight:700">Clean structure: match text in must · constrain metadata in filter</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفاوت معماری حیاتی است: ⁨Query⁩ یا ⁨must⁩ بند امتیازدار است و رتبه‌ی ⁨BM25⁩ را می‌سازد. ⁨Filter⁩ شرط بله/خیر دقیق است—مثلاً ⁨price &lt; 100⁩ یا ⁨brand == "Nike"⁩—روی امتیاز اثر نمی‌گذارد، به‌راحتی کش می‌شود، و با ⁨Bitset⁩ سریع اجرا می‌شود.

ساختار تمیز: متن را در ⁨must⁩ تطبیق دهید و متادیتا را در ⁨filter⁩ محدود کنید.

</div>
-->

---
layout: default
class: sc
section: Facets
---

<div class="sc-kicker">Aggregations</div>

# Faceted Search: Aggregations in the Same Request

<div class="sc-lead" style="font-size: 0.8rem">Sidebar counts computed via aggregations alongside the query — one round-trip</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.7rem; color:#93a6bd; margin-bottom: 0.3rem">Search · ranked cards</div>
<div style="padding: 0.35rem 0.55rem; background: rgba(16,27,43,0.95); border-radius: 8px; border: 1px solid #2a3f5c; margin-bottom: 0.35rem">
<span class="sc-mono" style="font-size: 0.68rem; color:#bae6fd">🔍 red running shoes</span>
</div>
<div class="sc-card" style="padding: 0.35rem 0.55rem; margin-bottom: 0.3rem">
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700">Nike Air Zoom</div>
<div class="sc-card-sub" style="font-size: 0.6rem">BM25 ranked · in stock</div>
</div>
<div class="sc-card" style="padding: 0.35rem 0.55rem; margin-bottom: 0.3rem">
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700">Adidas Ultraboost</div>
<div class="sc-card-sub" style="font-size: 0.6rem">BM25 ranked</div>
</div>
<div class="sc-card" style="padding: 0.35rem 0.55rem">
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700">Puma Velocity</div>
<div class="sc-card-sub" style="font-size: 0.6rem">BM25 ranked</div>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.7rem; color:#a7f3d0; font-weight:700; margin-bottom: 0.35rem">Facet sidebar · live counts</div>
<div style="font-size: 0.72rem; color:#fde68a; font-weight:700">Brand</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem; line-height: 1.55">Nike (120) · Adidas (90) · Puma (40)</div>
<div style="font-size: 0.72rem; color:#fde68a; font-weight:700; margin-top: 0.55rem">Price</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem; line-height: 1.55">&lt; $50 (65) · $50–$100 (140) · &gt; $100 (45)</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Faceted Search⁩ دسته‌ها و تعدادهای منطبق را کنار نتایج نشان می‌دهد. این شمارش‌ها با ⁨Aggregations⁩ هم‌زمان با خود کوئری محاسبه می‌شوند—یک رفت‌وبرگشت.

سایدبار نمونه را بخوانید: برند نایک ۱۲۰، آدیداس ۹۰، پوما ۴۰؛ بازه‌های قیمت زیر ۵۰ دلار، ۵۰ تا ۱۰۰، و بالای ۱۰۰. موتور جستجو تجمیع چندبعدی پویا را در همان درخواست می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Segments
---

<div class="sc-kicker">Internals</div>

# Under the Hood: Segments and Near Real-Time Search

<div class="sc-lead" style="font-size: 0.78rem">Immutable segments · refresh ≈ 1s · updates = tombstone + insert · background merges</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="10" y="50" width="130" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="75" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">RAM buffer</text>
<text x="75" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">not searchable</text>
</g>
<path d="M150 85 H180" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="190" y="50" width="140" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="260" y="78" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Refresh ~1s</text>
<text x="260" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">new segment</text>
</g>
<path d="M340 85 H370" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="380" y="30" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="415" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">seg A</text>
<rect x="460" y="55" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="495" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">seg B</text>
<rect x="540" y="80" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="575" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">seg C</text>
</g>
<path d="M620 85 H650" stroke="#94a3b8" stroke-width="1.6"/>
<g v-click class="sc-in" style="--d:.04s">
<rect x="660" y="45" width="240" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="780" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Background merge</text>
<text x="780" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">purge tombstones</text>
</g>
</svg>

<div class="sc-grid-3 mt-1" style="gap: 0.35rem">
<div class="sc-card" style="padding: 0.35rem 0.55rem; text-align: center">
<div style="font-size: 0.66rem; color:#bae6fd; font-weight:700">Segments = immutable inverted files</div>
</div>
<div class="sc-card" style="padding: 0.35rem 0.55rem; text-align: center">
<div style="font-size: 0.66rem; color:#fde68a; font-weight:700">NRT: visible in ~1s, not instant</div>
</div>
<div class="sc-card" style="padding: 0.35rem 0.55rem; text-align: center">
<div style="font-size: 0.66rem; color:#e9d5ff; font-weight:700">Update = delete + insert</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

زیر پوست: ⁨Segment⁩ها فایل‌های تغییرناپذیر ایندکس وارونه روی دیسک‌اند. اسناد جدید اول در بافر حافظه جمع می‌شوند و قابل جستجو نیستند. ⁨Refresh⁩ پیش‌فرض حدود یک ثانیه در ⁨Elasticsearch⁩ بافر را به سگمنت جدید می‌نویسد—پس نزدیک به بلادرنگ یا ⁨NRT⁩، نه آنی.

به‌روزرسانی یعنی ⁨Tombstone⁩ حذف به‌علاوه‌ی درج در سگمنت تازه. ⁨Merge⁩ پس‌زمینه سگمنت‌های کوچک را ادغام و اسناد حذف‌شده را برای همیشه پاک می‌کند. تغییرناپذیری همزمانی را ساده می‌کند.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Distributed Scale</div>

# Scaling: Sharding and Scatter-Gather

<div class="sc-lead" style="font-size: 0.8rem">Each shard is an independent Lucene index · replicas add fault tolerance and read throughput</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="75" width="100" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="70" y="103" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Client</text>
</g>
<path d="M130 97 H170" stroke="#94a3b8" stroke-width="1.6"/>
<g class="sc-in" style="--d:.1s">
<rect x="180" y="60" width="160" height="75" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="260" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Coordinating</text>
<text x="260" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Node</text>
</g>
<path d="M350 85 H400" stroke="#5eead4" stroke-width="1.6"/>
<path d="M350 110 H400" stroke="#5eead4" stroke-width="1.6"/>
<g class="sc-in" style="--d:.16s">
<rect x="410" y="20" width="200" height="70" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="510" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard 0</text>
<text x="510" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Primary · Replica</text>
<rect x="410" y="110" width="200" height="70" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="510" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard 1</text>
<text x="510" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Primary · Replica</text>
</g>
<path d="M620 85 H670" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M620 145 H670" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M670 85 V145" stroke="#f4c14a" stroke-width="1.6"/>
<path d="M670 115 H710" stroke="#f4c14a" stroke-width="1.6"/>
<g class="sc-in" style="--d:.22s">
<rect x="720" y="80" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="810" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Merged Top 10</text>
<text x="810" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:10px">global results</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.35rem 0.75rem; text-align: center">
<div style="font-size: 0.7rem; color:#d5e0ee">Scatter to one copy of each shard → local top results → gather &amp; merge</div>
</div>
<!--
<div dir="rtl" lang="fa">

هر ⁨Shard⁩ یک ایندکس مستقل ⁨Lucene⁩ با زیرمجموعه‌ای از اسناد است. ⁨Replica⁩ها کپی شارد برای تحمل خطا و توان خواندن بیشترند.

الگوی ⁨Scatter-Gather⁩: کلاینت به ⁨Coordinating Node⁩ می‌رسد؛ هماهنگ‌کننده کوئری را به یک کپی از هر شارد پخش می‌کند؛ هر شارد بهترین نتایج محلی را حساب می‌کند؛ هماهنگ‌کننده جمع می‌کند، ادغام می‌کند، و ⁨Top⁩ سراسری را برمی‌گرداند.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Pagination Trap</div>

# The Deep Pagination Bottleneck

<div class="sc-lead" style="font-size: 0.78rem">Page 1000 × 10 results → every shard returns its top 10,000 · coordinator merges tens of thousands</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Offset pagination</div>
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700; margin-top: 0.25rem">Items 10,000–10,010</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-1">
<rect x="10" y="10" width="55" height="40" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="37" y="35" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">S0</text>
<rect x="75" y="10" width="55" height="40" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="102" y="35" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">S1</text>
<rect x="140" y="10" width="55" height="40" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="167" y="35" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">S2</text>
<rect x="205" y="10" width="55" height="40" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="232" y="35" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">S3</text>
<rect x="270" y="10" width="55" height="40" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="297" y="35" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">S4</text>
<text x="180" y="75" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="600">5 × top 10,000 → merge 50,000+</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.62rem">ES default limit: <span class="sc-mono">index.max_result_window</span> = 10,000</div>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.5rem">Cursor · search_after</div>
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700; margin-top: 0.25rem">Continue from last sort values</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-1">
<rect x="40" y="20" width="320" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="200" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">cursor pointer → next page</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.62rem">Avoid deep offset jumps across shards</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

گلوگاه صفحه‌بندی عمیق: درخواست صفحه‌ی ۱۰۰۰ با ۱۰ نتیجه یعنی اقلام ۱۰۰۰۰ تا ۱۰۰۱۰. هر شارد باید ۱۰۰۰۰ نتیجه‌ی برتر خودش را به هماهنگ‌کننده بفرستد؛ با ۵ شارد ادغام بیش از ۵۰۰۰۰ آیتم در یک درخواست!

⁨Elasticsearch⁩ پیش‌فرض با ⁨`index.max_result_window`⁩ روی ۱۰۰۰۰ محدود می‌کند. راه‌حل: صفحه‌بندی مبتنی بر ⁨Cursor⁩ با ⁨`search_after`⁩ به‌جای ⁨Offset⁩.

</div>
-->

---
layout: default
class: sc
section: Sync
---

<div class="sc-kicker">Synchronization</div>

# Keeping Search in Sync: Dual Writes vs CDC

<div class="sc-lead" style="font-size: 0.78rem">Search is a secondary copy · DB (PostgreSQL / MongoDB) is the source of truth</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Dual writes</div>
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700; margin-top: 0.25rem">App → DB, then → Search</div>
<svg viewBox="0 0 400 70" class="sc-svg mt-1">
<rect x="10" y="18" width="70" height="36" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="45" y="41" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">App</text>
<path d="M90 36 H120" stroke="#fb7185" stroke-width="1.6"/>
<rect x="130" y="18" width="70" height="36" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="165" y="41" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">DB ✓</text>
<path d="M210 36 H240" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="3 2"/>
<rect x="250" y="18" width="130" height="36" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="315" y="41" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Search ✗ drift</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.62rem">Network failure on 2nd write → silent data drift</div>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.5rem">CDC pipeline</div>
<div style="font-size: 0.7rem; color:#a7f3d0; font-weight:700; margin-top: 0.25rem">WAL → Debezium → Kafka → Indexer → ES</div>
<svg viewBox="0 0 400 70" class="sc-svg mt-1">
<rect x="4" y="20" width="48" height="32" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="28" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:9px" font-weight="700">DB</text>
<path d="M58 36 H72" stroke="#5eead4" stroke-width="1.4"/>
<rect x="78" y="20" width="48" height="32" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="102" y="40" text-anchor="middle" fill="#fde68a" style="font-size:9px" font-weight="700">WAL</text>
<path d="M132 36 H146" stroke="#5eead4" stroke-width="1.4"/>
<rect x="152" y="20" width="58" height="32" rx="6" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="181" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size:9px" font-weight="700">Debezium</text>
<path d="M216 36 H230" stroke="#5eead4" stroke-width="1.4"/>
<rect x="236" y="20" width="48" height="32" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="260" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:9px" font-weight="700">Kafka</text>
<path d="M290 36 H304" stroke="#5eead4" stroke-width="1.4"/>
<rect x="310" y="20" width="80" height="32" rx="6" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="350" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:9px" font-weight="700">ES index</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.62rem">Resilient · order-preserving · retriable on failure</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

موتور جستجو کپی قابل‌جستجوی ثانویه است؛ پایگاه مثل ⁨PostgreSQL⁩ یا ⁨MongoDB⁩ منبع حقیقت است. ⁨Dual Writes⁩: اپ به پایگاه می‌نویسد بعد به جستجو—اگر نوشتن دوم با خطای شبکه بمیرد، ⁨Drift⁩ خاموش می‌ماند.

⁨CDC⁩ یا ⁨Change Data Capture⁩ مقاوم‌تر است: نوشتن پایگاه → ⁨WAL⁩ / لاگ تغییر → ⁨Debezium⁩ → ⁨Kafka⁩ → سرویس ایندکس → ⁨Elasticsearch⁩. ترتیب حفظ می‌شود و شکست قابل تکرار است.

</div>
-->

---
layout: default
class: sc
section: Reindex
---

<div class="sc-kicker">Zero Downtime</div>

# Zero-Downtime Reindexing with Aliases

<div class="sc-lead" style="font-size: 0.8rem">Analyzer or mapping changes require a full rebuild — aliases make the cutover atomic</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="20" width="160" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="140" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">App queries</text>
<path d="M140 70 V95" stroke="#5eead4" stroke-width="1.8"/>
<rect x="50" y="100" width="180" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2"/>
<text x="140" y="125" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">alias: products</text>
<text x="140" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stable name for clients</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M240 125 H320" stroke="#5eead4" stroke-width="2"/>
<polygon points="320,120 332,125 320,130" fill="#5eead4"/>
<rect x="340" y="95" width="200" height="65" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="440" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">products_v1</text>
<text x="440" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current · live traffic</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="600" y="30" width="280" height="55" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-dasharray="5 3"/>
<text x="740" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Build products_v2</text>
<text x="740" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new analyzer · background</text>
<path d="M740 90 V115" stroke="#c4b5fd" stroke-width="1.6" stroke-dasharray="4 3"/>
<rect x="620" y="120" width="240" height="40" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="740" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Atomic switch → v2</text>
</g>
</svg>

<div class="sc-card good mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700">Zero downtime · seamless transition for clients</div>
</div>
<!--
<div dir="rtl" lang="fa">

تغییر ⁨Analyzer⁩ یا نگاشت فیلد نیاز به بازسازی کامل ایندکس دارد. راه‌حل: ⁨Index Alias⁩. اپ همیشه به نام مستعار ⁨products⁩ کوئری می‌زند؛ ایندکس فعلی ⁨products_v1⁩ به آن وصل است؛ در پس‌زمینه ⁨products_v2⁩ با تحلیل‌گر جدید ساخته می‌شود؛ سپس اشاره‌ی مستعار به‌صورت اتمی به ⁨v2⁩ می‌چرخد.

برای کلاینت‌ها قطعی و بدون داون‌تایم است.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Architectural Fit</div>

# Architectural Fit, Limitations, and Hybrid Search

<div class="sc-lead" style="font-size: 0.78rem">Dedicated search beside the primary DB — know the limits, then consider hybrid BM25 + vectors</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card bad sc-in" style="--d:.04s; padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Limitations</div>
<div class="sc-card-sub mt-2" style="font-size: 0.66rem; line-height: 1.45">
<div>• No multi-document ACID transactions</div>
<div>• No joins across disparate indices</div>
<div>• Resource-intensive (JVM, memory, disk)</div>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.5rem">When to use</div>
<div class="sc-card-sub mt-2" style="font-size: 0.66rem; line-height: 1.45">
<div>• Product search</div>
<div>• Log analytics</div>
<div>• Site / doc search</div>
<div>• Faceted filters combined</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Hybrid trend</div>
<div style="font-size: 0.72rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">BM25 + Vectors</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem; line-height: 1.4">Keyword relevance + semantic similarity</div>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:600">Built-in DB search enough? Simple text · small dataset · PostgreSQL <span class="sc-mono">to_tsvector</span></div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی معماری: محدودیت‌ها را بگویید—بدون تراکنش ⁨ACID⁩ چندسندی، بدون جوین بین ایندکس‌های جدا، و مصرف سنگین ⁨JVM⁩ و حافظه و دیسک. کجا استفاده کنیم: جستجوی محصول، تحلیل لاگ، جستجوی سایت و اسناد، و فیلترهای ⁨Facet⁩ ترکیبی.

اگر متن ساده و داده‌ی کوچک دارید، جستجوی داخلی پایگاه مثل ⁨`to_tsvector`⁩ در ⁨PostgreSQL⁩ کافی است. روند مدرن: ⁨Hybrid Search⁩—مرتبط‌بودن کلیدواژه‌ای ⁨BM25⁩ به‌همراه شباهت معنایی برداری. ممنون که تا پایان همراه بودید.

</div>
-->
