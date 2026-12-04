---
theme: default
title: Graph Databases
info: |
  Graph Databases — System Design Fundamentals, Session 63.
  A Persian-narrated educational video covering connected data modeling,
  property graphs, index-free adjacency, pattern queries, traversals,
  recommendations and fraud signals, partitioning and supernodes,
  trade-offs, and when to choose a graph (often alongside relational).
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
  ogTitle: Graph Databases
  ogDescription: Connected data, traversals, and trade-offs — when relationships are the query
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 63</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Graph Databases</h1>
<div class="mt-3 text-base muted leading-snug">Connected data · Traversals · Trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Relationships</span>
<span class="sc-chip gold" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Traversal</span>
<span class="sc-chip" style="font-size: 0.62rem; padding: 0.1rem 0.48rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Trade-offs</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<circle cx="120" cy="90" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="120" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alice</text>
<circle cx="300" cy="70" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="300" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Bob</text>
<circle cx="380" cy="180" r="28" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="2"/>
<text x="380" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Carol</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="70" y="200" width="100" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="120" y="227" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Laptop</text>
<rect x="220" y="210" width="110" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="275" y="237" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Shoes</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="148" :y1="90" :x2="270" :y2="90" color="#5eead4" :width="2" flow />
<ScArrow :x1="320" :y1="95" :x2="360" :y2="155" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="140" :y1="118" :x2="120" :y2="198" color="#f4c14a" :width="2" flow />
<ScArrow :x1="280" :y1="95" :x2="275" :y2="208" color="#f4c14a" :width="1.6" dashed />
<ScArrow :x1="145" :y1="95" :x2="360" :y2="165" color="#94a3b8" :width="1.4" />
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌وسوم. موضوع امروز ⁨Graph Databases⁩ است: وقتی خودِ رابطه‌ها—نه فقط رکوردهای جدا—موضوع اصلی پرسش می‌شوند، چه چیزی عوض می‌شود؟

روی اسلاید یک شبکه‌ی کوچک از افراد و محصولات را ببینید. سؤال مرکزی این است: اگر باید چند پرش در این اتصالات راه برویم، مدل ذخیره‌سازی و هزینه‌ی پرس‌وجو چطور تغییر می‌کند؟ در حدود دوازده تا پانزده دقیقه مدل‌سازی، پیمایش، کاربردها، و محدودیت‌ها را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# Why Joins Become Awkward

<div class="sc-lead" style="font-size: 0.84rem"><span class="sc-mono">follows(follower_id, followed_id)</span> — deeper hops explode intermediate work</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<circle cx="70" cy="90" r="32" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="70" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Alice</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="105" :y1="90" :x2="160" :y2="90" color="#5eead4" :width="2" flow />
<rect x="180" y="55" width="120" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="240" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Level 1</text>
<text x="240" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">~200</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="305" :y1="90" :x2="360" :y2="90" color="#f4c14a" :width="2" flow />
<rect x="380" y="55" width="140" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="450" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Level 2</text>
<text x="450" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">~40,000 paths</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="525" :y1="90" :x2="580" :y2="90" color="#fb7185" :width="2" />
<rect x="600" y="45" width="280" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="740" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Level 3</text>
<text x="740" y="102" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">~8,000,000 paths</text>
<text x="740" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before overlap / filter / dedupe</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700">1 hop → lookup</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">2 hops → self-join</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">3 hops → another join</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول ⁨follows(follower_id, followed_id)⁩ را تصور کنید—شبکه‌ی اجتماعی ساده. یک پرش معمولاً یک جست‌وجوی ایندکس است: کسانی که آلیس دنبال می‌کند. دو پرش یعنی ⁨self-join⁩؛ سه پرش جوین دیگری می‌خواهد. با هر سطح، نتایج میانی سریع رشد می‌کنند.

اعداد تقریبی روی اسلاید—حدود دویست، چهل‌هزار، هشت میلیون—مسیرها و نامزدهای انشعاب قبل از هم‌پوشانی، فیلتر و یکتاسازی را نشان می‌دهند، نه تعداد افراد یکتا. هم‌پوشانی واقعی این ارقام را کمتر می‌کند؛ نکته این است که جوین‌های عمیق برای پیمایش اتصال‌ها زود سنگین می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Fundamentals</div>

# Nodes and Relationships

<div class="sc-lead" style="font-size: 0.84rem">Nodes = entities · Relationships = connections — stored as first-class data</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="160" cy="70" r="36" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="160" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Alice</text>
<circle cx="420" cy="70" r="36" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="420" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bob</text>
<ScArrow :x1="198" :y1="70" :x2="382" :y2="70" color="#5eead4" :width="2.2" flow />
<text x="290" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">FOLLOWS</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="560" y="40" width="120" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="620" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Acme</text>
<ScArrow :x1="196" :y1="95" :x2="560" :y2="70" color="#7dd3fc" :width="2" flow />
<text x="360" y="118" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">WORKS_AT</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="300" y="150" width="130" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="365" y="183" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Laptop</text>
<ScArrow :x1="180" :y1="105" :x2="300" :y2="165" color="#f4c14a" :width="2" flow />
<text x="210" y="155" fill="#fde68a" style="font-size:12px" font-weight="700">PURCHASED</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یک ⁨Graph Database⁩ داده را به‌صورت گره‌ها و رابطه‌ها نگه می‌دارد. گره‌ها موجودیت‌اند—آلیس، باب، شرکت ⁨Acme⁩، لپ‌تاپ. رابطه‌ها اتصالات جهت‌دار و درجه‌یک‌اند: ⁨FOLLOWS⁩، ⁨WORKS_AT⁩، ⁨PURCHASED⁩.

تفاوت کلیدی با جوین تکراری این است که اتصال‌ها خودشان دادهٔ درجه‌یک ذخیره‌شده‌اند؛ برای هر پرسش از نو از روی کلید خارجی بازسازی نمی‌شوند. در اسلاید بعد مدل ویژگی‌دار همین ایده را دقیق‌تر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Property Graph</div>

# The Property Graph Model

<div class="sc-lead" style="font-size: 0.82rem">Labels and properties on nodes · type, direction, and properties on relationships</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Node</div>
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800; margin-top: 0.35rem" class="sc-mono">:Person</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.72rem">name: Alice · age: 29 · city: NYC</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Node</div>
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800; margin-top: 0.35rem" class="sc-mono">:Product</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.72rem">name: Laptop · price: 1200</div>
</div>
</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.5rem">Relationship</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top: 0.35rem" class="sc-mono">FOLLOWS</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.72rem">since: 2023-04-12</div>
<div class="mt-1" style="font-size: 0.62rem; color:#93a6bd">type · direction · properties</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.5rem">Relationship</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top: 0.35rem" class="sc-mono">PURCHASED</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.72rem">price: 1200 · quantity: 1</div>
<div class="mt-1" style="font-size: 0.62rem; color:#93a6bd">paid price lives on the edge</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل ⁨Property Graph⁩ به گره‌ها برچسب و ویژگی می‌دهد—مثل ⁨:Person⁩ با نام و سن—و به رابطه‌ها نوع، جهت، و ویژگی. قیمت پرداخت‌شده روی یال ⁨PURCHASED⁩ می‌نشیند، نه لزوماً روی مشتری یا روی قیمت کاتالوگ محصول؛ این دو عدد ممکن است در هر تراکنش یکی نباشند.

مدل‌سازی انعطاف‌پذیر است، ولی این وعده به معنای «بدون هیچ قید اسکیما» نیست. بسیاری از سیستم‌ها محدودیت یا اعتبارسنجی اختیاری دارند. اسلاید بعد می‌گوید پیمایش این یال‌ها چطور می‌تواند ارزان شود.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Traversal Engine</div>

# Index-Free Adjacency

<div class="sc-lead" style="font-size: 0.82rem">Find the start with an index · walk outward via stored references — e.g. Neo4j-style</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="100" cy="100" r="40" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.2"/>
<text x="100" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Alice</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="142" :y1="85" :x2="210" :y2="85" color="#f4c14a" :width="2" flow />
<rect x="230" y="55" width="150" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="305" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">R1: FOLLOWS</text>
<ScArrow :x1="385" :y1="80" :x2="450" :y2="80" color="#5eead4" :width="2" flow />
<circle cx="500" cy="80" r="32" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="500" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Bob</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="142" :y1="115" :x2="210" :y2="115" color="#7dd3fc" :width="2" flow />
<rect x="230" y="120" width="150" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="305" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">R2: FOLLOWS</text>
<ScArrow :x1="385" :y1="145" :x2="450" :y2="145" color="#5eead4" :width="2" flow />
<circle cx="500" cy="145" r="32" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="500" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Carol</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<rect x="600" y="55" width="280" height="110" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="740" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Starting node: index lookup</text>
<text x="740" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Next hop: stored references</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Index-free adjacency⁩—رویکردی که سیستم‌هایی مثل ⁨Neo4j⁩ استفاده می‌کنند—گره را به ارجاع‌های محلی به رابطه‌ها وصل می‌کند و هر رابطه دو سر خود را نگه می‌دارد. پیدا کردن آلیس ممکن است هنوز یک جست‌وجوی ایندکس باشد؛ بعد از آن، پرش بعدی دنبال اشاره‌گرهای ذخیره‌شده می‌رود، نه لزوماً جوین دوباره روی کل جدول.

این مدل پیمایش همه‌ی پایگاه‌های گرافی نیست. هزینه‌ی واقعی به همسایگی‌ای که واقعاً بازدید می‌شود بستگی دارد؛ هر پرس‌وجوی گرافی «زمان ثابت» نیست. اسلاید بعد همین را در برابر جست‌وجوی تکراری رابطه‌ای می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Comparison</div>

# Traversal vs. Repeated Lookups

<div class="sc-lead" style="font-size: 0.82rem">Same two-hop question — different local work · cost still grows with the neighborhood</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Relational</div>
<svg viewBox="0 0 400 110" class="sc-svg mt-2">
<rect x="10" y="20" width="110" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="65" y="45" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">lookup</text>
<ScArrow :x1="125" :y1="40" :x2="155" :y2="40" color="#94a3b8" />
<rect x="160" y="20" width="100" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="210" y="45" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">join</text>
<ScArrow :x1="265" :y1="40" :x2="295" :y2="40" color="#94a3b8" />
<rect x="300" y="20" width="90" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="345" y="45" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">join</text>
<text x="200" y="95" text-anchor="middle" fill="#fda4af" style="font-size:12px">lookup / join at each level</text>
</svg>
</div>
<div class="sc-card good" style="padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.5rem">Graph + index-free adjacency</div>
<svg viewBox="0 0 400 110" class="sc-svg mt-2">
<circle cx="50" cy="40" r="22" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="50" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">A</text>
<ScArrow :x1="75" :y1="40" :x2="130" :y2="40" color="#5eead4" :width="2" />
<circle cx="155" cy="40" r="22" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="155" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">B</text>
<ScArrow :x1="180" :y1="40" :x2="235" :y2="40" color="#5eead4" :width="2" />
<circle cx="260" cy="40" r="22" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="260" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">C</text>
<text x="200" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">follow stored references</text>
</svg>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Work still grows with the neighborhood visited</div>
</div>
<!--
<div dir="rtl" lang="fa">

در سمت رابطه‌ای، هر سطح اغلب یعنی جست‌وجو یا جوین روی جدول ایندکس‌شده‌ی دنبال‌کردن. در گرافی با ⁨index-free adjacency⁩، بعد از گره‌ی شروع، اتصالات محلی را دنبال می‌کنید. اندازه‌ی کل پایگاه لزوماً بر یک پیمایش گزینشی مسلط نیست؛ ولی همسایگی پرتراکم هنوز گران است.

از توصیف‌های تقریبی مثل ⁨O(log n)⁩ یا ⁨O(1)⁩ به‌عنوان تضمین سراسری استفاده نکنید. پیام اسلاید همین پاورقی است: کار با همسایگی بازدیدشده رشد می‌کند. حالا ببینیم زبان‌های پرسش چطور الگو را بیان می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Languages</div>

# Querying by Patterns

<div class="sc-lead" style="font-size: 0.82rem">Match connected shapes — languages differ; not every DB supports every language</div>

<pre class="sc-mono mt-1" style="margin:0; padding: 0.55rem 0.85rem; border-radius: 12px; border: 1px solid #2a3f5c; background: rgba(21,35,56,0.9); color:#99f6e4; font-size: 0.78rem; line-height: 1.45; white-space: pre-wrap">(:Person {name: 'Alice'})-[:FOLLOWS]->()-[:FOLLOWS]->(candidate)</pre>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:800">Cypher</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Match a property-graph pattern</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:800">Gremlin</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Walk step by step</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800">SPARQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Match RDF triples</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:800">GQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">ISO graph-query standard (2024)</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

شهود اصلی، تطبیق الگوست: شکلی مثل «آلیس کسی را دنبال می‌کند که او هم کسی را دنبال می‌کند» را روی گراف می‌گذارید. قطعه‌ی روی اسلاید فقط برای روشن‌کردن همین دو پرش است، نه نقل‌قول کامل از یک بلوک کد گم‌شده‌ی منبع.

⁨Cypher⁩ الگوی ⁨property graph⁩ را جور می‌کند؛ ⁨Gremlin⁩ قدم‌به‌قدم راه می‌رود؛ ⁨SPARQL⁩ روی سه‌تایی‌های ⁨RDF⁩ کار می‌کند؛ ⁨GQL⁩ استاندارد ⁨ISO⁩ پرسش گرافی در ۲۰۲۴ است. این زبان‌ها قابل تعویض نیستند و هر پایگاه همه‌شان را پشتیبانی نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Walkthrough</div>

# A Two-Hop Traversal

<div class="sc-lead" style="font-size: 0.82rem">Explore a connected neighborhood — then filter &amp; rank · not a full user scan</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<circle cx="80" cy="80" r="30" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="80" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Alice</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="112" :y1="65" :x2="170" :y2="65" color="#5eead4" :width="2" />
<ScArrow :x1="112" :y1="95" :x2="170" :y2="95" color="#5eead4" :width="2" />
<circle cx="210" cy="50" r="26" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="210" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Bob</text>
<circle cx="210" cy="110" r="26" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="210" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Carol</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="238" :y1="50" :x2="300" :y2="50" color="#f4c14a" :width="2" />
<ScArrow :x1="238" :y1="110" :x2="300" :y2="110" color="#f4c14a" :width="2" />
<circle cx="340" cy="50" r="26" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="340" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Dave</text>
<circle cx="340" cy="110" r="26" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="340" y="115" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Erin</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="420" y="25" width="200" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="520" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Dave: 2 mutual</text>
<rect x="420" y="90" width="200" height="50" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="520" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Erin: 1 mutual</text>
</g>
</svg>

<div class="sc-grid-4 mt-2" style="gap: 0.35rem; display:grid; grid-template-columns: repeat(4, 1fr)">
<div class="sc-card" style="padding: 0.4rem 0.5rem; text-align: center">
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700">1 Find Alice</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.5rem; text-align: center">
<div style="font-size: 0.72rem; color:#bae6fd; font-weight:700">2 Outgoing FOLLOWS</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.5rem; text-align: center">
<div style="font-size: 0.72rem; color:#fde68a; font-weight:700">3 FOLLOWS again</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.5rem; text-align: center">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:700">4 Filter &amp; rank</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مراحل را با کلیک‌ها دنبال کنید: اول آلیس را با ایندکس پیدا کنید؛ یال‌های خروجی ⁨FOLLOWS⁩ را به باب و کارول بروید؛ دوباره ⁨FOLLOWS⁩ خروجی را بپیمایید تا به نامزدهایی مثل دیو و ارین برسید؛ سپس کسانی را که آلیس از قبل دنبال می‌کند حذف کنید و بر اساس اتصال‌های مشترک رتبه‌بندی کنید—دیو با دو مشترک، ارین با یکی.

این پرسش بخشی متصل از گراف را می‌کاود، نه همه‌ی کاربران را. همین الگو پایه‌ی پیشنهاد «افرادی که شاید بشناسید» است. اسلاید بعد از پیمایش ساده فراتر می‌رود: الگوریتم‌های گرافی.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Beyond Traversal</div>

# Beyond Traversal: Graph Algorithms

<div class="sc-lead" style="font-size: 0.82rem">Paths and neighborhoods make these questions natural — SQL is not “impossible”</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800">Shortest path</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Fewest hops — e.g. recruiter connection</div>
<svg viewBox="0 0 280 40" class="sc-svg mt-1">
<circle cx="20" cy="20" r="10" fill="#5eead4"/><circle cx="90" cy="20" r="10" fill="#7dd3fc"/><circle cx="160" cy="20" r="10" fill="#f4c14a"/><circle cx="230" cy="20" r="10" fill="#34d399"/>
<ScArrow :points="[[32,20],[78,20],[102,20],[148,20],[172,20],[218,20]]" color="#94a3b8" :width="2" />
</svg>
</div>
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800">Centrality</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Influential nodes — high-reach accounts</div>
<svg viewBox="0 0 280 50" class="sc-svg mt-1">
<circle cx="140" cy="25" r="14" fill="#7dd3fc"/>
<circle cx="60" cy="12" r="7" fill="#5eead4"/><circle cx="60" cy="38" r="7" fill="#5eead4"/>
<circle cx="220" cy="12" r="7" fill="#5eead4"/><circle cx="220" cy="38" r="7" fill="#5eead4"/>
<ScArrow :points="[[72,14],[126,22],[72,36],[126,28],[154,22],[208,14],[154,28],[208,36]]" color="#94a3b8" />
</svg>
</div>
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800">Community detection</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Connected clusters — interacting groups</div>
<svg viewBox="0 0 280 50" class="sc-svg mt-1">
<circle cx="70" cy="20" r="8" fill="#f4c14a"/><circle cx="100" cy="35" r="8" fill="#f4c14a"/><circle cx="55" cy="38" r="8" fill="#f4c14a"/>
<circle cx="200" cy="18" r="8" fill="#5eead4"/><circle cx="230" cy="35" r="8" fill="#5eead4"/><circle cx="185" cy="40" r="8" fill="#5eead4"/>
</svg>
</div>
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.86rem; color:#e9d5ff; font-weight:800">Similarity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Shared neighbors — similar purchase histories</div>
<svg viewBox="0 0 280 50" class="sc-svg mt-1">
<circle cx="60" cy="25" r="10" fill="#c4b5fd"/><circle cx="220" cy="25" r="10" fill="#c4b5fd"/>
<circle cx="140" cy="12" r="7" fill="#f4c14a"/><circle cx="140" cy="38" r="7" fill="#f4c14a"/>
<ScArrow :points="[[72,22],[128,14],[72,28],[128,36],[152,14],[208,22],[152,36],[208,28]]" color="#94a3b8" />
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چهار خانواده‌ی رایج از منبع: کوتاه‌ترین مسیر—مثلاً چند پرش تا یک استخدام‌کننده؛ مرکزیت—حساب‌های پرنفوذ؛ تشخیص جامعه—گروه‌هایی که زیاد با هم در تعامل‌اند؛ شباهت—همسایه‌های مشترک مثل تاریخچه‌ی خرید مشابه.

فکر کردن با مسیر و همسایگی این سؤال‌ها را طبیعی می‌کند؛ این ادعا نیست که ⁨SQL⁩ آن‌ها را غیرممکن می‌کند. کاربرد بعدی دقیقاً از همین مسیرها برای نامزدهای پیشنهاد استفاده می‌کند.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Recommendations</div>

# Recommendations: Candidate Paths

<div class="sc-lead" style="font-size: 0.82rem">Alice → bought item → other customers → other items · Graph = candidate generation</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="70" cy="100" r="28" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="70" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alice</text>
<rect x="170" y="78" width="130" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="235" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Running Shoes</text>
<ScArrow :x1="100" :y1="100" :x2="168" :y2="100" color="#f4c14a" :width="2" />
</g>
<g class="sc-in" style="--d:.1s">
<circle cx="400" cy="50" r="24" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="400" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Bob</text>
<circle cx="400" cy="150" r="24" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="400" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Carol</text>
<ScArrow :x1="305" :y1="90" :x2="375" :y2="58" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="305" :y1="110" :x2="375" :y2="142" color="#7dd3fc" :width="2" flow />
</g>
<g class="sc-in" style="--d:.15s">
<rect x="520" y="30" width="140" height="40" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="590" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Water Bottle</text>
<rect x="520" y="130" width="140" height="40" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="590" y="155" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Yoga Mat</text>
<ScArrow :x1="425" :y1="50" :x2="518" :y2="50" color="#34d399" :width="2.2" />
<ScArrow :points="[[425,145],[460,145],[480,55],[518,50]]" color="#34d399" :width="2" dashed />
<ScArrow :x1="425" :y1="155" :x2="518" :y2="155" color="#c4b5fd" :width="2" />
</g>
<g class="sc-in" style="--d:.2s">
<text x="780" y="55" fill="#a7f3d0" style="font-size:13px" font-weight="800">2 paths</text>
<text x="780" y="155" fill="#e9d5ff" style="font-size:13px" font-weight="800">1 path</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مثال فروشگاه سه‌پرشه‌ی منبع: آلیس کفش دویده خریده؛ باب و کارول هم همان کفش را خریده‌اند؛ از آن‌ها به کالاهای دیگر می‌رویم. بطری آب از دو مسیر می‌رسد، مت یوگا از یک مسیر—رتبه‌بندی اولیه‌ی نامزدها بر اساس تعداد مسیر.

گراف اینجا ⁨candidate generation⁩ است. رتبه‌بندی نهایی دنیای واقعی ممکن است ⁨ML⁩، قواعد کسب‌وکار، و موجودی انبار را هم اضافه کند. همین تمایز را در کشف تقلب هم می‌بینیم: سیگنال، نه لزوماً حکم نهایی.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Fraud</div>

# Fraud Detection: Shared Signals

<div class="sc-lead" style="font-size: 0.82rem">Accounts look ordinary alone — connected they form a suspicious cluster</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<!-- accounts -->
<g class="sc-in" style="--d:.04s">
<circle cx="80" cy="40" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/><text x="80" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">A1</text>
<circle cx="140" cy="40" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/><text x="140" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">A2</text>
<circle cx="200" cy="40" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/><text x="200" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">A3</text>
<circle cx="260" cy="40" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/><text x="260" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">A4</text>
<circle cx="320" cy="40" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/><text x="320" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">A5</text>
</g>
<!-- shared resources -->
<g class="sc-in" style="--d:.1s">
<rect x="60" y="120" width="120" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="120" y="145" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Phone</text>
<rect x="220" y="120" width="120" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="280" y="145" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Device</text>
<rect x="400" y="120" width="120" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="460" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Address</text>
<rect x="580" y="120" width="140" height="42" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="650" y="145" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Card group</text>
</g>
<!-- edges -->
<g class="sc-in" style="--d:.14s">
<ScArrow :points="[[80,58],[100,118],[140,58],[120,118],[200,58],[120,118],[260,58],[130,118],[320,58],[140,118]]" color="#fb7185" :width="1.4" />
<ScArrow :points="[[200,58],[260,118],[260,58],[280,118]]" color="#f4c14a" :width="1.6" flow />
<ScArrow :points="[[200,58],[440,118],[260,58],[460,118],[320,58],[480,118]]" color="#7dd3fc" :width="1.5" flow />
<ScArrow :points="[[140,58],[620,118],[200,58],[650,118],[260,58],[680,118]]" color="#c4b5fd" :width="1.4" flow />
</g>
<g class="sc-in" style="--d:.18s">
<text x="820" y="50" fill="#d5e0ee" style="font-size:12px" font-weight="700">5 → phone</text>
<text x="820" y="75" fill="#d5e0ee" style="font-size:12px" font-weight="700">2 → device</text>
<text x="820" y="100" fill="#d5e0ee" style="font-size:12px" font-weight="700">3 → address</text>
<text x="820" y="125" fill="#d5e0ee" style="font-size:12px" font-weight="700">shared cards</text>
</g>
</svg>

<div class="sc-card bad mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#fecaca; font-weight:700">Suspicious cluster ≠ final verdict</div>
</div>
<!--
<div dir="rtl" lang="fa">

پنج حساب ممکن است جداگانه معمولی به نظر برسند، ولی وقتی به یک تلفن مشترک، دو نفر به یک دستگاه، سه نفر به یک آدرس، و گروهی کوچک از کارت‌ها وصل شوند، یک خوشه‌ی مشکوک ساخته می‌شود. اعداد اسلاید همان شمارش‌های منبع‌اند.

پرس‌وجوی گرافی در لحظه‌ی تراکنش سیگنال تولید می‌کند؛ تصمیم نهایی ممکن است قواعد، ⁨ML⁩، و بازبینی انسانی را ترکیب کند. خوشه‌ی مشکوک حکم قطعی نیست—همان پاورقی اسلاید را با مکث بخوانید.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">More Patterns</div>

# Other Relationship-Heavy Questions

<div class="sc-lead" style="font-size: 0.82rem">Shared question: “How are these things connected?”</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="10" y="25" width="90" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="55" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alice</text>
<ScArrow :x1="105" :y1="46" :x2="130" :y2="46" color="#94a3b8" :width="2" />
<rect x="150" y="25" width="90" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="195" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Group</text>
<ScArrow :x1="245" :y1="46" :x2="270" :y2="46" color="#94a3b8" :width="2" />
<rect x="290" y="25" width="90" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="335" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Group</text>
<ScArrow :x1="385" :y1="46" :x2="410" :y2="46" color="#94a3b8" :width="2" />
<rect x="430" y="25" width="80" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="470" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Role</text>
<ScArrow :x1="515" :y1="46" :x2="540" :y2="46" color="#94a3b8" :width="2" />
<rect x="560" y="25" width="140" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="630" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Orders DB</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:800">Knowledge graphs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Connected facts</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:800">IT dependencies</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">What breaks downstream?</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800">Access control</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Can Alice reach Orders DB?</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:800">Logistics</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Route between locations</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چهار کاربرد دیگر منبع را کوتاه بگویید: گراف دانش برای حقایق متصل؛ وابستگی‌های ⁨IT⁩—اگر این سرویس بیفتد چه چیزی پایین‌دست می‌شکند؛ کنترل دسترسی غیرمستقیم—آیا آلیس از راه عضویت گروه و نقش به پایگاه سفارش‌ها می‌رسد؛ و لجستیک—مسیر بین مکان‌ها.

زنجیره‌ی بالای اسلاید همان سؤال دسترسی را واضح می‌کند. نخ مشترک همه‌شان این است: «این چیزها چطور به هم وصل‌اند؟» حالا به محدودیت مقیاس می‌رسیم: وقتی یال‌ها ماشین را قطع می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Distribution</div>

# Partitioning Cuts Across Edges

<div class="sc-lead" style="font-size: 0.82rem">Local hop: stored reference · Cross-machine hop: network call</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="380" height="150" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="2"/>
<text x="230" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Machine A</text>
<circle cx="120" cy="120" r="28" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="120" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alice</text>
<circle cx="280" cy="120" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="280" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Bob</text>
<ScArrow :x1="150" :y1="120" :x2="250" :y2="120" color="#5eead4" :width="2.2" flow />
<text x="200" y="108" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">local hop</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="500" y="30" width="380" height="150" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="2"/>
<text x="690" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Machine B</text>
<circle cx="650" cy="120" r="28" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2"/>
<text x="650" y="125" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Carol</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<ScArrow :x1="310" :y1="120" :x2="620" :y2="120" color="#fb7185" :width="2.4" dashed />
<text x="460" y="108" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">cross-machine hop</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#fde68a; font-weight:700">Graph partitioning: minimize cross-machine edges</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای رکوردهای نسبتاً مستقل، پارتیشن‌بندی بر اساس کلید ساده‌تر است. داده‌ی گرافی به‌هم‌پیوسته سخت‌تر است: پرش محلی همان ارجاع ذخیره‌شده است، ولی پرش بین‌ماشینی تماس شبکه می‌شود و مزیت پرش ارزان محلی را تضعیف می‌کند.

هدف ⁨graph partitioning⁩ کمینه‌کردن یال‌های بین‌ماشینی است. با کلیک مسیر نقطه‌چین را نشان دهید. اسلاید بعد می‌گوید تکرار چگونه خواندن را مقیاس می‌کند—و کجا نوشتن همچنان متمرکز می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Distribution</div>

# Replication Helps Reads, Not Every Write

<div class="sc-lead" style="font-size: 0.82rem">Scale read traffic with full-graph replicas · writes may stay concentrated</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">

<g class="sc-in" style="--d:.05s">
<rect x="40" y="50" width="220" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="150" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Primary</text>
<text x="150" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full graph + writes</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="260" :y1="100" :x2="330" :y2="55" color="#5eead4" :width="2" flow />
<ScArrow :x1="260" :y1="100" :x2="330" :y2="155" color="#5eead4" :width="2" flow />
<rect x="330" y="20" width="220" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="440" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Replica 1</text>
<text x="440" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full graph + reads</text>
<rect x="330" y="120" width="220" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="440" y="148" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Replica 2</text>
<text x="440" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full graph + reads</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="600" y="55" width="280" height="90" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
<text x="740" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Natural boundaries</text>
<text x="740" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">tenant / region</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.74rem; color:#d5e0ee; font-weight:600">Distributed partitioning is possible, but cross-machine traffic matters</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک راه مقیاس خواندن: ⁨Primary⁩ با گراف کامل و نوشتن‌ها، و چند ⁨Replica⁩ با گراف کامل برای خواندن. نوشتن‌ها ممکن است همچنان متمرکز بمانند. پارتیشن‌بندی توزیع‌شده ممکن است—منبع از ⁨TigerGraph⁩ و ⁨JanusGraph⁩ به‌عنوان نمونه‌های سیستم گرافی توزیع‌شده یاد می‌کند—ولی همه‌ی پیاده‌سازی‌ها یک معماری ندارند و ترافیک بین‌ماشینی مهم است.

مرزهای طبیعی مثل ⁨tenant⁩ یا ⁨region⁩ پارتیشن‌بندی را آسان‌تر می‌کنند چون یال‌های متقاطع کمتر می‌شود. چالش بعدی حتی روی یک ماشین هم ظاهر می‌شود: ⁨supernode⁩.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Hot Spots</div>

# Supernodes Change the Cost

<div class="sc-lead" style="font-size: 0.82rem">Celebrity → 50 million followers · index-free adjacency does not erase high degree</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="200" cy="75" r="36" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2.4"/>
<text x="200" y="80" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Celebrity</text>
<!-- faint fan-out -->
<ScArrow :points="[[235,55],[340,25],[235,65],[350,50],[235,75],[355,75],[235,85],[350,100],[235,95],[340,125]]" color="#fb7185" :width="1.2" />
<ScArrow :points="[[165,55],[60,25],[165,65],[50,50],[165,75],[45,75],[165,85],[50,100],[165,95],[60,125]]" color="#fb7185" :width="1.2" />
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="250" :y1="75" :x2="420" :y2="75" color="#5eead4" :width="3" flow />
<rect x="450" y="45" width="420" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="660" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">narrow filtered route</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.35rem">
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700">Filter before expanding</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">Limit depth</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Precompute common counts</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.65rem; text-align: center">
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700">Skip generic hubs when appropriate</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک گره با درجه‌ی خیلی بالا—مثل سلبریتی با حدود پنجاه میلیون دنبال‌کننده—می‌تواند یک پیمایش را حتی با ⁨index-free adjacency⁩ گران کند. هاب‌های عمومی هم همین‌طور؛ گاهی بهتر است وقتی مناسب است رد شوند.

چهار تاکتیک طراحی پرسش از منبع: قبل از گسترش فیلتر کنید؛ عمق را محدود کنید؛ شمارش‌های پرتکرار را از پیش حساب کنید؛ و در صورت اقتضا هاب‌های عمومی را رد کنید. همه‌ی تاکتیک‌ها برای هر پرسش اعمال نمی‌شوند. اسلاید بعد ضعف‌های گسترده‌تر مدل را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Limits</div>

# Where Graph Databases Are Weaker

<div class="sc-lead" style="font-size: 0.82rem">Not a general replacement — match the store to the question shape</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800">Whole-dataset aggregations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">e.g. monthly revenue across everything</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800">Simple ID lookups</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Mostly independent records</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800">Smaller ecosystem</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Less tooling familiarity than relational</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800">Harder distributed write scaling</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Connected writes cross partitions</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تجمیع کل مجموعه—مثل درآمد ماهانه روی همه‌ی داده—و جست‌وجوی ساده‌ی شناسه روی رکوردهای نسبتاً مستقل، اغلب با سیستم رابطه‌ای، تحلیلی، یا ⁨key-value⁩ بهتر جور می‌شود. اکوسیستم ابزار و آشنایی تیم معمولاً کوچکتر از دنیای رابطه‌ای است، و مقیاس نوشتن توزیع‌شده به‌خاطر اتصال‌ها سخت‌تر است.

گراف را جایگزین عمومی معرفی نکنید. اسلاید بعد معیار انتخاب عملی را جمع می‌کند—گاهی ترکیبی.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When Should You Choose a Graph?

<div class="sc-lead" style="font-size: 0.8rem">Recursive SQL can handle some shallow hierarchies · often: relational core + graph for connected queries</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="70" width="160" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="100" y="102" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Workload?</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="185" :y1="85" :x2="230" :y2="85" color="#5eead4" :width="2" />
<ScArrow :x1="185" :y1="110" :x2="230" :y2="110" color="#fb7185" :width="2" />
<rect x="240" y="20" width="280" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="380" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Choose graph</text>
<text x="380" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">multi-hop · edge properties · changing links</text>
<rect x="240" y="115" width="280" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="380" y="143" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Relational may suffice</text>
<text x="380" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">simple records · shallow hierarchies</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<ScArrow :x1="530" :y1="90" :x2="580" :y2="90" color="#f4c14a" :width="2" flow />
<rect x="600" y="45" width="290" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="745" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Hybrid</text>
<text x="745" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">relational core + graph queries</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

معیارهای منبع را اعمال کنید: چندپرشه بودن سؤال، ویژگی‌های معنادار روی رابطه، و ساختار اتصالی که عوض می‌شود—به سمت گراف. رکوردهای ساده و سلسله‌مراتب کم‌عمق—رابطه‌ای ممکن است کافی باشد؛ ⁨SQL⁩ بازگشتی بعضی سلسله‌مراتب کم‌عمق را پوشش می‌دهد.

با کلیک معماری ترکیبی را نشان دهید: هسته‌ی رابطه‌ای برای رکوردهای اصلی، و گراف برای پرسش‌های متصل مثل پیشنهاد یا تقلب. این یک انتخاب عملی است، نه قانون جهانی. اسلاید آخر جمع‌بندی است.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# The Takeaway

<div class="sc-lead" style="font-size: 0.82rem">Model connections · start then traverse · fit the workload · watch the pitfalls</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="120" cy="65" r="24" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2.4"/>
<text x="120" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">Alice</text>
<circle cx="280" cy="40" r="20" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<circle cx="280" cy="95" r="20" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<circle cx="460" cy="65" r="24" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.4"/>
<text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">item</text>
<ScArrow :x1="145" :y1="58" :x2="255" :y2="58" color="#5eead4" :width="3" />
<ScArrow :x1="300" :y1="50" :x2="435" :y2="50" color="#f4c14a" :width="3" />
<ScArrow :x1="145" :y1="75" :x2="255" :y2="75" color="#94a3b8" :width="1.4" />
<ScArrow :x1="300" :y1="90" :x2="435" :y2="90" color="#94a3b8" :width="1.4" />
</g>
<g class="sc-in" style="--d:.12s">
<rect x="560" y="20" width="330" height="95" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="725" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Model connections directly</text>
<text x="725" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Find a start node, then traverse</text>
<text x="725" y="92" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Watch partitioning &amp; supernodes</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Which query in your system follows connections across multiple hops?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: اتصال‌ها را مستقیم مدل کنید؛ گره‌ی شروع را پیدا کنید و پیمایش کنید؛ برای سؤال‌های رابطه‌محور عالی‌اند؛ پارتیشن‌بندی، ⁨supernode⁩، و تناسب بار کاری را زیر نظر بگیرید. مسیر برجسته‌ی روی اسلاید همان ایده‌ی افتتاحیه را برمی‌گرداند.

با کلیک سؤال عملی را بپرسید: کدام پرس‌وجوی سیستم شما اتصال‌ها را در چند پرش دنبال می‌کند؟ این دعوت به ارزیابی یک بار واقعی است، نه توصیه‌ی سراسری. ممنون که تا پایان همراه بودید.

</div>
-->
