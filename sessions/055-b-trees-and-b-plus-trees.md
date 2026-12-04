---
theme: default
title: B-Trees and B+ Trees
info: |
  B-Trees and B+ Trees — System Design Fundamentals, Session 55.
  A Persian-narrated educational video covering why in-memory search structures
  fail at disk scale, block I/O and database pages, B-Tree structure and
  invariants, search/insert/split/delete mechanics, the B+ Tree evolution,
  range queries, InnoDB clustered vs PostgreSQL heap indexes, composite indexes
  and the leftmost prefix rule, write amplification, page splits, sequential vs
  random primary keys, and practical engineering takeaways.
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
  ogTitle: B-Trees and B+ Trees
  ogDescription: How Modern Databases Index Millions of Rows with Minimal Disk I/O
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 55</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">B-Trees and<br><span style="color:#99f6e4">B+ Trees</span></h1>
<div class="mt-3 text-base muted leading-snug">How Modern Databases Index Millions of Rows with Minimal Disk I/O</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">High Fan-out</span>
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Leaf Chains</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Page Splits</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Write Amplification</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="8" y="18" width="200" height="244" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.5" />
<text x="108" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Full Table Scan</text>
<rect x="28" y="58" width="160" height="18" rx="4" fill="rgba(251,113,133,0.35)" />
<rect x="28" y="82" width="160" height="18" rx="4" fill="rgba(251,113,133,0.28)" />
<rect x="28" y="106" width="160" height="18" rx="4" fill="rgba(251,113,133,0.22)" />
<rect x="28" y="130" width="160" height="18" rx="4" fill="rgba(251,113,133,0.18)" />
<rect x="28" y="154" width="160" height="18" rx="4" fill="rgba(148,163,184,0.18)" />
<rect x="28" y="178" width="160" height="18" rx="4" fill="rgba(148,163,184,0.14)" />
<rect x="28" y="202" width="160" height="18" rx="4" fill="rgba(148,163,184,0.12)" />
<text x="108" y="246" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">millions of row reads</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="228" y="18" width="224" height="244" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.5" />
<text x="340" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">B+ Tree Lookup</text>
<rect x="292" y="58" width="96" height="32" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="340" y="78" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Root</text>
<ScArrow :x1="340" :y1="90" :x2="280" :y2="120" color="#7dd3fc" :width="1.5" flow />
<ScArrow :x1="340" :y1="90" :x2="340" :y2="120" color="#7dd3fc" :width="1.5" flow />
<ScArrow :x1="340" :y1="90" :x2="400" :y2="120" color="#7dd3fc" :width="1.5" flow />
<rect x="248" y="120" width="64" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="308" y="120" width="64" height="28" rx="6" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" stroke-width="1.6" />
<rect x="368" y="120" width="64" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<ScArrow :x1="340" :y1="148" :x2="340" :y2="166" color="#34d399" :width="1.6" flow />
<rect x="300" y="166" width="80" height="32" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.8" />
<text x="340" y="186" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Leaf · hit</text>
<text x="340" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">3 page hops</text>
<text x="340" y="246" text-anchor="middle" fill="#34d399" style="font-size: 12px" font-weight="700">minimal disk I/O</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاه‌وپنجم. موضوع امروز ⁨B-Trees and B+ Trees⁩ است: اینکه پایگاه‌های دادهٔ مدرن چطور میلیون‌ها ردیف را با حداقل ⁨Disk I/O⁩ ایندکس می‌کنند.

سمت چپ یک ⁨Full Table Scan⁩ را می‌بینید که گیگابایت داده را پشت‌سرهم می‌خواند. سمت راست یک درخت با ⁨Fan-out⁩ بالا نشان می‌دهد که با سه پرش صفحه‌ای به برگ می‌رسد. مشکل اصلی ایندکسینگ همین است: اسکن کامل جدول در مقیاس بزرگ غیرقابل‌قبول است.

در حدود دوازده تا پانزده دقیقه ساختار ⁨B-Tree⁩، تکامل به ⁨B+ Tree⁩، ⁨Page Split⁩، ایندکس‌های ⁨Clustered⁩ و ثانویه، و هزینه‌ی نوشتن را مرور می‌کنیم تا بدانید ایندکس‌ها جادو نیستند؛ صفحه‌های دیسک متعادل‌اند.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · 100 Million Rows</div>

# The Core Problem: Searching at Scale

<div class="sc-lead" style="font-size: 0.88rem"><code style="font-size: 0.9rem">SELECT * FROM users WHERE id = 5000000;</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Full Table Scan</div>
<svg viewBox="0 0 340 88" class="sc-svg mt-2">
<rect x="10" y="20" width="320" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<rect x="18" y="28" width="44" height="20" rx="3" fill="rgba(251,113,133,0.55)" />
<rect x="68" y="28" width="44" height="20" rx="3" fill="rgba(251,113,133,0.4)" />
<rect x="118" y="28" width="44" height="20" rx="3" fill="rgba(251,113,133,0.3)" />
<rect x="168" y="28" width="44" height="20" rx="3" fill="rgba(148,163,184,0.2)" />
<rect x="218" y="28" width="44" height="20" rx="3" fill="rgba(148,163,184,0.16)" />
<rect x="268" y="28" width="44" height="20" rx="3" fill="rgba(148,163,184,0.12)" />
<text x="170" y="78" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">100M rows · gigabytes of disk reads</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<table class="sc-table flat" style="font-size: 0.78rem">
<thead>
<tr><th>Structure</th><th>Lookup</th><th>Insert Cost</th></tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a">Sorted Array</td>
<td>~27 binary steps</td>
<td style="color:#fecaca">shift millions</td>
</tr>
<tr>
<td style="color:#bae6fd">Balanced BST</td>
<td>~27 levels</td>
<td style="color:#a7f3d0">cheap locally</td>
</tr>
</tbody>
</table>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem">BST depth ≈ log₂(N) · each level may be a distinct disk read</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">In-memory tree designs break down when storage operations cross the disk boundary.</div>
</div>
<!--
<div dir="rtl" lang="fa">

فرض کنید جدول ⁨users⁩ صد میلیون ردیف دارد و کوئری نقطه‌ای روی ⁨id⁩ می‌زنید. بدون ایندکس، موتور باید ⁨Full Table Scan⁩ کند و گیگابایت داده را از دیسک بخواند—هزینه‌ای که برای یک جست‌وجوی ساده غیرقابل‌قبول است.

⁨Sorted Array⁩ برای جست‌وجوی دودویی عالی است، حدود بیست‌وهفت گام، ولی درج نیازمند جابه‌جایی فاجعه‌بار میلیون‌ها عنصر است. ⁨Balanced BST⁩ درج ارزان دارد، اما حدود بیست‌وهفت سطح عمق می‌سازد و هر سطح می‌تواند یک خواندن جداگانه‌ی دیسک باشد.

کلید اسلاید را بگویید: طراحی‌های بهینه‌ی حافظه وقتی عملیات از مرز دیسک عبور می‌کند می‌شکنند. برای دیسک به ساختار دیگری نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: Hardware
---

<div class="sc-kicker">Block I/O · Pages</div>

# Hardware Reality: Block I/O and Database Pages

<div class="sc-lead" style="font-size: 0.88rem">Disks transfer blocks, not bytes — engines align indexes to page boundaries.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Disk Block Transfer</div>
<svg viewBox="0 0 340 120" class="sc-svg mt-2">

<rect x="20" y="20" width="300" height="48" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="170" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Physical Disk / SSD</text>
<text x="170" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">reads &amp; writes whole blocks</text>
<ScArrow :x1="170" :y1="68" :x2="170" :y2="88" color="#5eead4" :width="1.6" flow />
<rect x="70" y="88" width="80" height="28" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="110" y="106" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Block</text>
<rect x="190" y="88" width="80" height="28" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="230" y="106" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Block</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Engine Page Sizes</div>
<div class="sc-list mt-3" style="gap: 0.45rem">
<div class="item" style="padding: 0.45rem 0.6rem 0.45rem 1.7rem !important; font-size: 0.88rem">PostgreSQL default · <b style="color:#fde68a">8 KB</b></div>
<div class="item" style="padding: 0.45rem 0.6rem 0.45rem 1.7rem !important; font-size: 0.88rem">MySQL InnoDB default · <b style="color:#99f6e4">16 KB</b></div>
</div>
<div class="sc-card-sub mt-3" style="font-size: 0.78rem">One page ≈ one B-Tree node on disk</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Accessing a single key costs nearly as much as reading the entire page. The real bottleneck is page reads, not key comparisons.</div>
</div>
<!--
<div dir="rtl" lang="fa">

واقعیت سخت‌افزار این است که دیسک‌ها داده را بلوک‌بلوک جابه‌جا می‌کنند، نه بایت‌به‌بایت. موتورهای پایگاه داده هم ایندکس را روی مرز ⁨Page⁩ هم‌تراز می‌کنند. در ⁨PostgreSQL⁩ صفحه‌ی پیش‌فرض هشت کیلوبایت است و در ⁨MySQL InnoDB⁩ معمولاً شانزده کیلوبایت.

بینش کلیدی را تأکید کنید: خواندن یک کلید تقریباً به‌اندازه‌ی خواندن کل صفحه هزینه دارد. گلوگاه واقعی تعداد خواندن صفحه است، نه تعداد مقایسه‌ی کلید در پردازنده. پس هرچه کلیدهای بیشتری در یک صفحه جا شود، ارتفاع درخت کمتر و ⁨I/O⁩ کمتر می‌شود—اساس ⁨B-Tree⁩ همین است.

</div>
-->

---
layout: default
class: sc
section: B-Tree
---

<div class="sc-kicker">Definition · Multi-way Tree</div>

# What Is a B-Tree?

<div class="sc-lead" style="font-size: 0.88rem">A balanced multi-way search tree: each node holds many sorted keys and child pointers.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Node Anatomy</div>
<svg viewBox="0 0 360 170" class="sc-svg mt-2">
<rect x="70" y="12" width="220" height="44" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="130" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">20</text>
<line x1="180" y1="20" x2="180" y2="48" stroke="#2a3f5c" stroke-width="1.5" />
<text x="230" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">40</text>
<ScArrow :x1="180" :y1="56" :x2="70" :y2="88" color="#7dd3fc" :width="1.5" flow />
<ScArrow :x1="180" :y1="56" :x2="180" :y2="88" color="#7dd3fc" :width="1.5" flow />
<ScArrow :x1="180" :y1="56" :x2="290" :y2="88" color="#7dd3fc" :width="1.5" flow />
<rect x="20" y="88" width="100" height="56" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="70" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Child 1</text>
<text x="70" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">keys &lt; 20</text>
<rect x="130" y="88" width="100" height="56" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="180" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Child 2</text>
<text x="180" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">20 &lt; keys &lt; 40</text>
<rect x="240" y="88" width="100" height="56" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="290" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Child 3</text>
<text x="290" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">keys &gt; 40</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.62rem">Definition</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color:#a7f3d0">Balanced multi-way search tree</div>
<div class="sc-card-sub mt-3" style="font-size: 0.82rem; line-height: 1.45">Each node stores multiple sorted keys and multiple child pointers that partition key ranges.</div>
<div class="sc-card-sub mt-3" style="font-size: 0.82rem; line-height: 1.45">Nodes are sized to match physical database pages so one disk read loads an entire routing decision.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨B-Tree⁩ یک درخت جست‌وجوی چندراهه‌ی متعادل است. روی اسلاید یک گره با کلیدهای بیست و چهل می‌بینید و سه اشاره‌گر فرزند: کمتر از بیست، بین بیست و چهل، و بزرگ‌تر از چهل. کلیدها داخل گره مرتب‌اند و هر اشاره‌گر یک بازه‌ی کلید را جدا می‌کند.

نکته‌ی معماری این است که اندازهٔ گره با اندازه‌ی صفحه‌ی پایگاه داده هم‌خوان است؛ بنابراین یک خواندن دیسک یک تصمیم مسیریابی کامل را به حافظه می‌آورد. برخلاف درخت دودویی که در هر سطح فقط یک مقایسه دارد، اینجا در هر صفحه ده‌ها یا صدها کلید بررسی می‌شود و ارتفاع درخت به‌شدت کم می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Fan-out
---

<div class="sc-kicker">Height · Caching</div>

# The Power of High Fan-Out

<div class="sc-lead" style="font-size: 0.88rem">Fan-out ≈ 500 turns 100M+ rows into a 3–4 level tree.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<table class="sc-table flat" style="font-size: 0.82rem">
<thead>
<tr><th>Level</th><th>Entries (fan-out 500)</th></tr>
</thead>
<tbody>
<tr><td style="color:#bae6fd">1 · Root</td><td>500</td></tr>
<tr><td style="color:#7dd3fc">2 · Internal</td><td>250,000</td></tr>
<tr><td style="color:#34d399">3 · Leaves</td><td>125,000,000</td></tr>
</tbody>
</table>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Depth Comparison</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Balanced BST · <b style="color:#fecaca">~27 levels</b></div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">B-Tree · <b style="color:#a7f3d0">3–4 levels</b></div>
</div>
<div class="sc-card-sub mt-3" style="font-size: 0.76rem">Same 100M+ rows · radically different I/O</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Root and internal levels stay pinned in RAM buffer pools; lookups often require only 1–2 physical disk reads.</div>
</div>
<!--
<div dir="rtl" lang="fa">

قدرت ⁨Fan-out⁩ بالا را با جدول رشد نشان دهید. با فرض حدود پانصد فرزند در هر گره، سطح ریشه پانصد مدخل دارد، سطح دوم دویست‌وپنجاه هزار، و سطح سوم صدوبیست‌وپنج میلیون مدخل—یعنی صد میلیون ردیف در سه یا چهار سطح جا می‌شود.

مقایسه کنید: ⁨Balanced BST⁩ حدود بیست‌وهفت سطح می‌خواهد و هر سطح می‌تواند یک ⁨Disk Read⁩ جدا باشد. در ⁨B-Tree⁩ معمولاً سه یا چهار سطح کافی است. به‌علاوه ریشه و سطوح داخلی اغلب در ⁨Buffer Pool⁩ حافظه پین می‌مانند؛ پس بسیاری از جست‌وجوها فقط یک یا دو خواندن فیزیکی دیسک نیاز دارند و بقیه در ⁨RAM⁩ تمام می‌شود.

</div>
-->

---
layout: default
class: sc
section: Invariants
---

<div class="sc-kicker">Self-Balancing Rules</div>

# Structural Invariants of B-Trees

<div class="sc-lead" style="font-size: 0.88rem">Three rules keep the tree dense, balanced, and bounded in height.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">1 · Sorted Order</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#bae6fd">Keys sorted in every node</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Binary search inside a page finds the child pointer without scanning the whole node.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">2 · Uniform Depth</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#99f6e4">All leaves same depth</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Perfect balance: every lookup path has identical length regardless of insert order.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">3 · Half-Full</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#fde68a">≥ 50% occupancy</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Every node except the root stays at least half full, guaranteeing density and bounded height.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه ناوردا ساختار ⁨B-Tree⁩ را نگه می‌دارند. اول مرتب‌بودن کلیدها داخل هر گره؛ بنابراین داخل صفحه می‌توان با جست‌وجوی دودویی اشاره‌گر فرزند را پیدا کرد. دوم عمق یکنواخت: همه‌ی برگ‌ها در یک عمق قرار دارند، یعنی تعادل کامل و طول مسیر جست‌وجو برای هر کلید یکسان است.

سوم ناوردا‌ی نیمه‌پر بودن: هر گره به‌جز ریشه باید حداقل نیمه‌پر بماند تا چگالی حفظ شود و ارتفاع درخت کران‌دار بماند. این قواعد خودتعادل‌ساز تضمین می‌کنند درخت، صرف‌نظر از ترتیب درج، هرگز به شکل نامتوازن تباه نشود—برخلاف درخت‌های ساده‌ای که با ترتیب بد عمیق می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Search
---

<div class="sc-kicker">Lookup Path</div>

# Anatomy of a Search Operation

<div class="sc-lead" style="font-size: 0.88rem">Find key <b style="color:#a7f3d0">55</b> — three page accesses; comparisons run in RAM.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Step 1 · Root</div>
<svg viewBox="0 0 200 90" class="sc-svg mt-2">
<rect x="30" y="18" width="140" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="70" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">30</text>
<line x1="100" y1="24" x2="100" y2="48" stroke="#2a3f5c" />
<text x="130" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">70</text>
<text x="100" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">30 &lt; 55 &lt; 70</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Step 2 · Internal</div>
<svg viewBox="0 0 200 90" class="sc-svg mt-2">
<rect x="10" y="18" width="180" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="40" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">40</text>
<line x1="70" y1="24" x2="70" y2="48" stroke="#2a3f5c" />
<text x="100" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">50</text>
<line x1="130" y1="24" x2="130" y2="48" stroke="#2a3f5c" />
<text x="160" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">60</text>
<text x="100" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">between 50 &amp; 60</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(52,211,153,0.5)">
<div class="sc-chip good" style="font-size: 0.58rem">Step 3 · Leaf</div>
<svg viewBox="0 0 200 90" class="sc-svg mt-2">
<rect x="10" y="18" width="180" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.8" />
<text x="40" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">52</text>
<line x1="70" y1="24" x2="70" y2="48" stroke="#2a3f5c" />
<text x="100" y="42" text-anchor="middle" fill="#34d399" style="font-size: 13px" font-weight="800">55</text>
<line x1="130" y1="24" x2="130" y2="48" stroke="#2a3f5c" />
<text x="160" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">58</text>
<text x="100" y="76" text-anchor="middle" fill="#34d399" style="font-size: 11px" font-weight="700">binary search · hit</text>
</svg>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Metric: 3 page accesses total · internal key evaluations execute in CPU RAM</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر جست‌وجوی کلید پنجاه‌وپنج را قدم‌به‌قدم بروید. در ریشه با کلیدهای سی و هفتاد، چون سی کمتر از پنجاه‌وپنج و هفتاد بزرگ‌تر است، اشاره‌گر میانی را انتخاب می‌کنید. در گره‌ی داخلی چهل، پنجاه، شصت، اشاره‌گر بین پنجاه و شصت را برمی‌گزینید.

در صفحه‌ی برگ پنجاه‌ودو، پنجاه‌وپنج، پنجاه‌وهشت با جست‌وجوی دودویی در حافظه کلید را پیدا می‌کنید. جمعاً سه دسترسی صفحه؛ ارزیابی کلیدهای داخلی در ⁨RAM⁩ پردازنده انجام می‌شود. پیام عملی: جست‌وجوی نقطه‌ای در ایندکس خوب یعنی تعداد کمی ⁨Page Read⁩ قابل پیش‌بینی، نه پیمایش میلیون‌ها ردیف.

</div>
-->

---
layout: default
class: sc
section: Insert
---

<div class="sc-kicker">Write Path · Happy Case</div>

# Insertion: The Normal (Non-Full) Case

<div class="sc-lead" style="font-size: 0.88rem">Search to the target leaf — if capacity remains, insert in sorted order in memory.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.62rem">1 · Descend</div>
<svg viewBox="0 0 340 130" class="sc-svg mt-2">
<rect x="120" y="8" width="100" height="28" rx="6" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="170" y="26" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Root</text>
<ScArrow :x1="170" :y1="36" :x2="170" :y2="52" color="#7dd3fc" :width="1.5" flow />
<rect x="100" y="52" width="140" height="28" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="170" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Internal</text>
<ScArrow :x1="170" :y1="80" :x2="170" :y2="96" color="#34d399" :width="1.6" flow />
<rect x="80" y="96" width="180" height="28" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="170" y="114" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Target Leaf · free slots</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem">2 · In-Page Insert</div>
<svg viewBox="0 0 340 130" class="sc-svg mt-2">
<rect x="20" y="40" width="300" height="44" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="60" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">10</text>
<line x1="90" y1="48" x2="90" y2="76" stroke="#2a3f5c" />
<text x="120" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">20</text>
<line x1="150" y1="48" x2="150" y2="76" stroke="#2a3f5c" />
<text x="180" y="68" text-anchor="middle" fill="#34d399" style="font-size: 14px" font-weight="800">25</text>
<line x1="210" y1="48" x2="210" y2="76" stroke="#2a3f5c" />
<text x="240" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">30</text>
<line x1="270" y1="48" x2="270" y2="76" stroke="#2a3f5c" />
<text x="300" y="68" text-anchor="middle" fill="#64748b" style="font-size: 14px" font-weight="700">·</text>
<text x="170" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">key 25 placed in sorted order</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">The majority of inserts are simple in-page operations without structural changes.</div>
</div>
<!--
<div dir="rtl" lang="fa">

حالت عادی درج را توضیح دهید: ابتدا مثل جست‌وجو به برگ هدف پایین می‌روید. اگر صفحه ظرفیت خالی داشته باشد، کلید در آرایه‌ی مرتب داخل حافظه جای‌گذاری می‌شود—بدون تغییر ساختار درخت. روی نمودار کلید بیست‌وپنج بین بیست و سی نشسته است.

پیام مهم برای مخاطب مهندسی: اکثر درج‌ها عملیات ساده‌ی درون‌صفحه‌اند و ⁨Page Split⁩ رخ نمی‌دهد. پیچیدگی و هزینه‌ی نوشتن وقتی ظاهر می‌شود که صفحه پر باشد؛ تا آن لحظه مسیر نوشتن شبیه مسیر خواندن است به‌علاوه‌ی یک به‌روزرسانی محلی. این تمایز بعداً در ⁨Write Amplification⁩ مهم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Splits
---

<div class="sc-kicker">Growth · Upward</div>

# Handling Full Pages: The Page Split

<div class="sc-lead" style="font-size: 0.86rem">Full leaf splits; middle key rises. If the parent is full, the split recurses — trees grow from the top.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.55rem">
<div class="sc-chip bad" style="font-size: 0.56rem">1 · Full Leaf</div>
<svg viewBox="0 0 200 70" class="sc-svg mt-2">
<rect x="4" y="16" width="192" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.5" />
<text x="100" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">10 | 20 | 30 | 40 | 50</text>
</svg>
</div>
<div v-click class="sc-card gold" style="padding: 0.5rem 0.55rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.56rem">2 · Split</div>
<svg viewBox="0 0 200 70" class="sc-svg mt-2">
<rect x="4" y="16" width="88" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="48" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">10 | 20</text>
<rect x="108" y="16" width="88" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="152" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">40 | 50</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.55rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.56rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">3 · Promote</div>
<svg viewBox="0 0 200 70" class="sc-svg mt-2">
<rect x="50" y="8" width="100" height="28" rx="6" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="100" y="26" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">30 ↑</text>
<ScArrow :x1="48" :y1="50" :x2="70" :y2="50" color="#34d399" :width="1.3" flow />
<ScArrow :x1="130" :y1="50" :x2="152" :y2="50" color="#34d399" :width="1.3" flow />
<text x="100" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">new child pointer</text>
</svg>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.6rem">Root Split · New Level</div>
<svg viewBox="0 0 700 72" class="sc-svg mt-1">
<rect x="290" y="4" width="120" height="24" rx="6" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="350" y="20" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">New Root</text>
<ScArrow :x1="350" :y1="28" :x2="350" :y2="38" color="#f4c14a" :width="1.4" flow />
<rect x="200" y="40" width="120" height="24" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="260" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Old Root L</text>
<rect x="380" y="40" width="120" height="24" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="440" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Old Root R</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی صفحه‌ی برگ پر است، ⁨Page Split⁩ رخ می‌دهد. برگ پرِ ده تا پنجاه به چپِ ده‌بیست و راستِ چهل‌پنجاه شکسته می‌شود و کلید میانی سی به پدر بالا می‌رود همراه با اشاره‌گر فرزند جدید. اگر پدر هم پر باشد، شکستن به‌صورت بازگشتی رو به بالا ادامه پیدا می‌کند.

نکته‌ی حیاتی تعادل: وقتی ریشه می‌شکند، یک ریشه‌ی جدید بالای آن ساخته می‌شود و یک سطح به درخت اضافه می‌شود—⁨B-Tree⁩ از بالا رشد می‌کند. به همین دلیل همه‌ی برگ‌ها همیشه در عمق یکسان می‌مانند. این برخلاف درخت‌هایی است که از پایین نامتوازن می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Delete
---

<div class="sc-kicker">Rebalance · Underfull</div>

# Deletion: Rebalancing Underfull Pages

<div class="sc-lead" style="font-size: 0.88rem">When occupancy drops below half full, borrow first — merge only if needed.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Option A · Borrow</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">

<rect x="20" y="28" width="120" height="44" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="80" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Underfull</text>
<text x="80" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">needs a key</text>
<ScArrow :x1="190" :y1="50" :x2="155" :y2="50" color="#7dd3fc" :width="2" flow />
<text x="172" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">← key</text>
<rect x="200" y="28" width="120" height="44" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="260" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Sibling</text>
<text x="260" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">has surplus</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.62rem">Option B · Merge</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="40" y="18" width="100" height="32" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="90" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">separator ↓</text>
<rect x="20" y="58" width="90" height="32" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="65" y="78" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Left</text>
<rect x="120" y="58" width="90" height="32" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="165" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Merged</text>
<rect x="230" y="58" width="90" height="32" rx="6" fill="rgba(148,163,184,0.1)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="275" y="78" text-anchor="middle" fill="#94a3b8" style="font-size: 11px" font-weight="700">gone</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Production databases often delay immediate merges to reduce operational churn and reuse space for future inserts.</div>
</div>
<!--
<div dir="rtl" lang="fa">

حذف وقتی صفحه را زیر نیمه‌پر می‌آورد، دو راه بازیابی دارد. گزینه‌ی آ: ⁨Borrow⁩ از خواهر/برادری که ظرفیت اضافه دارد—یک کلید قرض گرفته می‌شود و جداکننده‌ی پدر به‌روز می‌شود. گزینه‌ی ب: ⁨Merge⁩؛ دو صفحه ادغام می‌شوند و کلید جداکننده‌ی پدر پایین می‌آید.

واقعیت پروداکشن را بگویید: بسیاری از پایگاه‌های داده ادغام فوری را به تأخیر می‌اندازند تا نوسان عملیاتی کم شود و فضای خالی برای درج‌های بعدی دوباره استفاده شود. یعنی نظریه‌ی کتاب درسی همیشه عین پیاده‌سازی موتور نیست؛ بهینه‌سازی‌های عملی ⁨Churn⁩ را کم می‌کنند.

</div>
-->

---
layout: default
class: sc
section: B+ Tree
---

<div class="sc-kicker">Modern Standard</div>

# The Modern Standard: B+ Tree Architecture

<div class="sc-lead" style="font-size: 0.86rem">Navigation stays in internal nodes; all data lives in linked leaves.</div>

<div v-click>
<svg viewBox="0 0 860 220" class="sc-svg">
<rect x="320" y="8" width="220" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="430" y="30" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Internal · routing keys only</text>
<ScArrow :x1="430" :y1="44" :x2="270" :y2="62" color="#7dd3fc" :width="1.4" flow />
<ScArrow :x1="430" :y1="44" :x2="430" :y2="62" color="#7dd3fc" :width="1.4" flow />
<ScArrow :x1="430" :y1="44" :x2="590" :y2="62" color="#7dd3fc" :width="1.4" flow />
<rect x="200" y="62" width="140" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="270" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">pointers · no payload</text>
<rect x="360" y="62" width="140" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="430" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">pointers · no payload</text>
<rect x="520" y="62" width="140" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="590" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">pointers · no payload</text>
<ScArrow :x1="270" :y1="94" :x2="170" :y2="118" color="#34d399" :width="1.5" flow />
<ScArrow :x1="430" :y1="94" :x2="430" :y2="118" color="#34d399" :width="1.5" flow />
<ScArrow :x1="590" :y1="94" :x2="690" :y2="118" color="#34d399" :width="1.5" flow />
<rect x="80" y="118" width="180" height="44" rx="9" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="170" y="138" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Leaf · data / heap ptrs</text>
<text x="170" y="154" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">prev ← → next</text>
<rect x="340" y="118" width="180" height="44" rx="9" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="430" y="138" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Leaf · data / heap ptrs</text>
<text x="430" y="154" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">prev ← → next</text>
<rect x="600" y="118" width="180" height="44" rx="9" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="690" y="138" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Leaf · data / heap ptrs</text>
<text x="690" y="154" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">prev ← → next</text>
<ScArrow :x1="260" :y1="140" :x2="340" :y2="140" color="#34d399" :width="2" />
<ScArrow :x1="520" :y1="140" :x2="600" :y2="140" color="#34d399" :width="2" />
<text x="430" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Leaf chain · sequential scan without climbing parents</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

تکامل به ⁨B+ Tree⁩ استاندارد مدرن است. گره‌های داخلی فقط کلیدهای مسیریابی و اشاره‌گر فرزند دارند—بدون ⁨Payload⁩ داده. همه‌ی رکوردهای واقعی یا اشاره‌گرهای ⁨Heap⁩ در برگ‌ها زندگی می‌کنند و برگ‌ها با اشاره‌گرهای دوطرفه‌ی ⁨next⁩ و ⁨prev⁩ به هم وصل‌اند.

مزیت اصلی زنجیره‌ی برگ است: برای پیمایش ترتیبی دیگر لازم نیست به پدرها برگردید؛ کافی است روی لیست افقی برگ‌ها حرکت کنید. جداکردن ناوبری از ذخیره‌ی داده، ⁨Fan-out⁩ داخلی را بالا می‌برد، درخت را کوتاه‌تر می‌کند، و کوئری‌های بازه‌ای را بسیار کارآمد می‌سازد—دلیل غلبه‌ی ⁨B+ Tree⁩ در موتورهای رابطه‌ای.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-off Matrix</div>

# B-Tree vs B+ Tree Comparison

<div class="sc-lead" style="font-size: 0.86rem">Same family — different data placement and range behavior.</div>

<div v-click>
<table class="sc-table flat mt-1" style="font-size: 0.8rem">
<thead>
<tr>
<th style="width:28%">Dimension</th>
<th class="up">B-Tree</th>
<th class="out">B+ Tree</th>
</tr>
</thead>
<tbody>
<tr>
<td>Data Storage</td>
<td>Internal &amp; leaves</td>
<td style="color:#a7f3d0">Leaves only</td>
</tr>
<tr>
<td>Internal Capacity</td>
<td style="color:#fecaca">Lower fan-out</td>
<td style="color:#a7f3d0">Higher fan-out · shorter tree</td>
</tr>
<tr>
<td>Leaf Linkage</td>
<td>Unlinked</td>
<td style="color:#99f6e4">Linked sequential list</td>
</tr>
<tr>
<td>Range Queries</td>
<td style="color:#fecaca">Repeated tree walks</td>
<td style="color:#a7f3d0">One lookup + leaf scan</td>
</tr>
</tbody>
</table>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Databases say “B-Tree Index”, but almost always implement a B+ Tree under the hood.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ماتریس مقایسه را ردیف‌به‌ردیف بخوانید. در ⁨B-Tree⁩ داده هم در داخلی‌ها و هم در برگ‌هاست؛ در ⁨B+ Tree⁩ فقط در برگ‌ها. چون داخلی‌های ⁨B+ Tree⁩ ⁨Payload⁩ ندارند، ⁨Fan-out⁩ بالاتر و درخت کوتاه‌تر است.

برگ‌های ⁨B-Tree⁩ معمولاً به هم لینک نیستند؛ برگ‌های ⁨B+ Tree⁩ لیست ترتیبی‌اند. نتیجه‌ی کوئری بازه‌ای: ⁨B-Tree⁩ ممکن است پیمایش‌های مکرر درخت بخواهد، ⁨B+ Tree⁩ یک جست‌وجو به‌علاوه‌ی اسکن برگ. کال‌اوت مهم مستندات: پایگاه‌ها می‌گویند ⁨B-Tree Index⁩، ولی تقریباً همیشه زیر پوسته ⁨B+ Tree⁩ پیاده کرده‌اند.

</div>
-->

---
layout: default
class: sc
section: Ranges
---

<div class="sc-kicker">Range Scan · Sort</div>

# Range Queries and Zero-Cost Sorting

<div class="sc-lead" style="font-size: 0.82rem"><code style="font-size: 0.82rem">SELECT * FROM orders WHERE created_at BETWEEN '2026-01-01' AND '2026-01-31';</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem">B+ Leaf Walk</div>
<svg viewBox="0 0 340 120" class="sc-svg mt-2">
<rect x="110" y="8" width="120" height="26" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="170" y="25" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">tree search → start</text>
<ScArrow :x1="170" :y1="34" :x2="170" :y2="48" color="#34d399" :width="1.5" flow />
<rect x="20" y="48" width="90" height="36" rx="7" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<text x="65" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">01-01</text>
<ScArrow :x1="110" :y1="66" :x2="130" :y2="66" color="#34d399" :width="2" flow />
<rect x="130" y="48" width="90" height="36" rx="7" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="175" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">…</text>
<ScArrow :x1="220" :y1="66" :x2="240" :y2="66" color="#34d399" :width="2" flow />
<rect x="240" y="48" width="90" height="36" rx="7" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="285" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">01-31</text>
<text x="170" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stop when past end key</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Hash Index Contrast</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#fecaca">O(1) point lookups</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Hash indexes excel at equality matches but cannot walk ordered ranges — a range predicate forces a full scan.</div>
<div class="sc-card-sub mt-3" style="font-size: 0.8rem; line-height: 1.4">B+ leaf order also satisfies <code>ORDER BY</code> without an extra sort when the index matches the sort key.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کوئری بازه‌ای روی ⁨created_at⁩ را با زنجیره‌ی برگ توضیح دهید: ابتدا با جست‌وجوی استاندارد درخت کلید شروع، اول ژانویه، را پیدا می‌کنید؛ سپس با اشاره‌گرهای افقی روی برگ‌ها جلو می‌روید تا از سی‌ویکم ژانویه رد شوید. نیازی به بازگشت به پدرها نیست.

کنتراست ⁨Hash Index⁩ را بگویید: برای جست‌وجوی نقطه‌ای ⁨O(1)⁩ عالی است، اما روی بازه کاملاً شکست می‌خورد و مجبور به اسکن کامل می‌شود. به‌علاوه ترتیب برگ‌های ⁨B+ Tree⁩ می‌تواند ⁨ORDER BY⁩ را بدون مرتب‌سازی اضافه تأمین کند وقتی ایندکس با کلید مرتب‌سازی منطبق باشد—اسکن بازه‌ای تقریباً «مرتب‌سازی رایگان» می‌دهد.

</div>
-->

---
layout: default
class: sc
section: InnoDB
---

<div class="sc-kicker">MySQL · Clustered</div>

# Index Storage Architecture: MySQL InnoDB

<div class="sc-lead" style="font-size: 0.86rem">The table <b style="color:#99f6e4">is</b> the clustered B+ Tree; secondary indexes point at primary keys.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">Clustered Index · PK</div>
<svg viewBox="0 0 320 100" class="sc-svg mt-2">
<rect x="90" y="8" width="140" height="24" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="160" y="24" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">B+ Tree · PK</text>
<ScArrow :x1="160" :y1="32" :x2="160" :y2="44" color="#34d399" :width="1.4" flow />
<rect x="40" y="44" width="240" height="44" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="160" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Leaf = full row data</text>
<text x="160" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">table IS the tree</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">Secondary · email</div>
<svg viewBox="0 0 320 100" class="sc-svg mt-2">
<rect x="90" y="8" width="140" height="24" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="160" y="24" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">email index</text>
<ScArrow :x1="160" :y1="32" :x2="160" :y2="44" color="#f4c14a" :width="1.4" flow />
<rect x="40" y="44" width="240" height="44" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="160" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">email + Primary Key</text>
<text x="160" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">no full row here</text>
</svg>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.8rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.8rem; color:#d5e0ee; text-align: center; line-height: 1.45">
<span style="color:#fde68a; font-weight:700">Two-step lookup:</span>
search email index → retrieve Primary Key → traverse Clustered Index → fetch complete row
</div>
</div>
<!--
<div dir="rtl" lang="fa">

معماری ⁨InnoDB⁩ را دو لایه توضیح دهید. ⁨Clustered Index⁩ روی کلید اصلی است: برگ‌ها کل داده‌ی ردیف را نگه می‌دارند؛ یعنی خودِ جدول یک ⁨B+ Tree⁩ است. ⁨Secondary Index⁩ مثلاً روی ⁨email⁩ فقط کلید ایندکس‌شده به‌علاوه‌ی اشاره‌گر کلید اصلی را دارد، نه کل ردیف.

جریان دو مرحله‌ای را مرور کنید: جست‌وجو در ایندکس ایمیل، بازیابی ⁨Primary Key⁩، سپس پیمایش ⁨Clustered Index⁩ برای آوردن ردیف کامل. هزینه‌ی جست‌وجوی ثانویه اغلب دو پیمایش درخت است—دلیل اهمیت پوشش‌دادن کوئری‌ها با ایندکس مناسب و طراحی خوب کلید اصلی.

</div>
-->

---
layout: default
class: sc
section: PostgreSQL
---

<div class="sc-kicker">PostgreSQL · Heap</div>

# Index Storage Architecture: PostgreSQL

<div class="sc-lead" style="font-size: 0.86rem">Table rows live in an unordered Heap; every index points at tuple IDs.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Unordered Heap</div>
<svg viewBox="0 0 320 110" class="sc-svg mt-2">
<rect x="30" y="20" width="260" height="70" rx="10" fill="rgba(168,85,247,0.1)" stroke="#c4b5fd" />
<text x="160" y="48" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">Heap · row pages</text>
<text x="160" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">ctid · physical tuple IDs</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.6rem">PK &amp; Secondary Indexes</div>
<svg viewBox="0 0 320 110" class="sc-svg mt-2">
<rect x="20" y="12" width="130" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="85" y="36" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">PK B-Tree → ctid</text>
<rect x="170" y="12" width="130" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="235" y="36" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">email → ctid</text>
<ScArrow :x1="85" :y1="52" :x2="85" :y2="72" color="#c4b5fd" :width="1.4" flow />
<ScArrow :x1="235" :y1="52" :x2="235" :y2="72" color="#c4b5fd" :width="1.4" flow />
<rect x="70" y="72" width="180" height="28" rx="6" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="160" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">same Heap tuples</text>
</svg>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:600">PostgreSQL avoids InnoDB’s secondary double-tree lookup — but primary key lookups still dereference into the Heap.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل ⁨PostgreSQL⁩ را با ⁨InnoDB⁩ مقایسه کنید. داده‌ی جدول در یک ⁨Heap⁩ نامرتب می‌نشیند. ایندکس کلید اصلی یک ⁨B-Tree⁩ مستقل است که به شناسه‌ی تاپل یا ⁨ctid⁩ در ⁨Heap⁩ اشاره می‌کند. ایندکس‌های ثانویه هم همین کار را می‌کنند—همه به همان تاپل‌های ⁨Heap⁩ اشاره دارند.

مزیت: جست‌وجوی ثانویه معمولاً نیاز به پیمایش دوم روی درخت خوشه‌ای ندارد. هزینه‌ی متناظر: حتی جست‌وجوی کلید اصلی باید به ⁨Heap⁩ برود تا ردیف را بیاورد. دو معماری دو مصالحه‌ی متفاوت‌اند؛ هیچ‌کدام مطلقاً برتر نیست—به الگوی خواندن و نوشتن بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Composite
---

<div class="sc-kicker">Leftmost Prefix Rule</div>

# Composite Indexes: Multi-Column Ordering

<div class="sc-lead" style="font-size: 0.82rem"><code style="font-size: 0.8rem">CREATE INDEX idx_names ON users (last_name, first_name);</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.6rem">Phone Book Analogy</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Sorted primarily by <b style="color:#fde68a">last_name</b>, then by <b style="color:#99f6e4">first_name</b> within each last name — like a phone directory.</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="14" width="280" height="42" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="160" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Smith, Ada → Smith, John → Smith, Zoe</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<table class="sc-table flat" style="font-size: 0.72rem">
<thead>
<tr><th>Predicate</th><th>Index Use</th></tr>
</thead>
<tbody>
<tr>
<td><code>last_name = 'Smith'</code></td>
<td style="color:#a7f3d0">Efficient</td>
</tr>
<tr>
<td><code>last_name + first_name</code></td>
<td style="color:#a7f3d0">Efficient</td>
</tr>
<tr>
<td><code>first_name = 'John'</code></td>
<td style="color:#fecaca">Not efficient</td>
</tr>
</tbody>
</table>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Golden Rule: column order dictates query usability — the Leftmost Prefix Rule.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایندکس ترکیبی را با تشبیه دفترچه تلفن بگویید: ایندکس روی ⁨last_name, first_name⁩ اول بر اساس نام خانوادگی مرتب است و داخل هر نام خانوادگی بر اساس نام کوچک. جست‌وجوی اسمیت کارآمد است؛ اسمیت به‌علاوه‌ی جان هم کارآمد است.

اما جست‌وجوی فقط روی نام کوچک جان کارآمد نیست، چون جان‌ها در نام‌های خانوادگی مختلف پخش شده‌اند و ایندکس نمی‌تواند یک بازه‌ی فشرده بدهد. قانون طلایی ⁨Leftmost Prefix Rule⁩ را تأکید کنید: ترتیب ستون‌ها تعیین می‌کند کدام کوئری‌ها ایندکس را واقعاً استفاده می‌کنند. طراحی ایندکس یعنی طراحی ترتیب پیشوندها، نه فقط لیست ستون‌ها.

</div>
-->

---
layout: default
class: sc
section: Writes
---

<div class="sc-kicker">Write Amplification</div>

# The Hidden Cost of Writes: Write Amplification

<div class="sc-lead" style="font-size: 0.88rem">Tiny logical changes become large physical page writes — plus the WAL.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">In-Place Page Write</div>
<svg viewBox="0 0 340 110" class="sc-svg mt-2">
<rect x="20" y="24" width="100" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="70" y="46" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">20-byte</text>
<text x="70" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">row change</text>
<ScArrow :x1="130" :y1="50" :x2="170" :y2="50" color="#fb7185" :width="2" />
<rect x="170" y="18" width="150" height="62" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="245" y="46" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">8 KB / 16 KB</text>
<text x="245" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">entire page flushed</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.62rem">Durability · WAL</div>
<div class="sc-card-sub mt-3" style="font-size: 0.82rem; line-height: 1.45">The same change is also recorded sequentially in the Write-Ahead Log before the page is durable.</div>
<div class="sc-card-sub mt-3" style="font-size: 0.82rem; line-height: 1.45">Result: logical bytes ≪ physical bytes written to persistent storage.</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Write Amplification: ratio of bytes written to storage versus bytes modified in logical data.</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی پنهان نوشتن را با ⁨Write Amplification⁩ تعریف کنید. تغییر منطقی بیست بایتی روی یک ردیف معمولاً باعث نوشتن کل صفحه‌ی هشت یا شانزده کیلوبایتی به دیسک می‌شود، چون به‌روزرسانی درجا است و واحد انتقال صفحه است.

علاوه بر آن، برای دوام، تغییر باید در ⁨Write-Ahead Log⁩ هم به‌صورت ترتیبی ثبت شود. تعریف را بگویید: نسبت بایت‌های نوشته‌شده به حافظه‌ی پایدار نسبت به بایت‌های تغییرکرده‌ی منطقی. به همین دلیل در ساختارهای به‌روزرسانی درجا، نوشتن معمولاً از خواندن گران‌تر است—حتی وقتی درخت کوتاه باشد.

</div>
-->

---
layout: default
class: sc
section: Fragmentation
---

<div class="sc-kicker">Splits · Fragmentation</div>

# Write Hazards: Splits and Storage Fragmentation

<div class="sc-lead" style="font-size: 0.86rem">Splits buy balance — and leave half-empty pages plus scattered I/O.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.58rem">In-Place Split</div>
<svg viewBox="0 0 200 90" class="sc-svg mt-2">
<rect x="10" y="20" width="80" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="50" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">~50% full</text>
<rect x="110" y="20" width="80" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="150" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">~50% full</text>
</svg>
</div>
<div v-click class="sc-card gold" style="padding: 0.55rem 0.65rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Internal Fragmentation</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#fde68a">Empty reserved space</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Half-empty pages waste storage and buffer-cache slots until they refill.</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem">Random I/O</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#fecaca">Scattered flushes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Dirty pages land on non-contiguous disk sectors under write pressure.</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Splits increase write latency and can leave indexes fragmented over time.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مخاطرات نوشتن بعد از ⁨Page Split⁩ را سه بخش کنید. شکستن درجا دو صفحه‌ی تقریباً نیمه‌پر می‌سازد. ⁨Internal Fragmentation⁩ یعنی فضای خالی رزروشده داخل صفحات که تا پرشدن دوباره، هم فضای دیسک و هم اسلات‌های ⁨Buffer Cache⁩ را هدر می‌دهد.

سوم، فلاش صفحات کثیف می‌تواند روی سکتورهای نامجاور دیسک پخش شود و ⁨Random I/O⁩ ایجاد کند. کال‌اوت را بگویید: شکستن‌ها تأخیر نوشتن را بالا می‌برند و به‌مرور ایندکس را تکه‌تکه می‌کنند. تعادل ساختاری رایگان نیست—هزینه‌اش را در مسیر نوشتن می‌پردازید.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Primary Key Design</div>

# Key Selection: Sequential vs Random UUIDs

<div class="sc-lead" style="font-size: 0.86rem">Insert locality decides whether leaves append smoothly or thrash the whole tree.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem">Sequential / Time-Ordered</div>
<svg viewBox="0 0 320 100" class="sc-svg mt-2">
<rect x="20" y="30" width="70" height="36" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="55" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">…98</text>
<rect x="105" y="30" width="70" height="36" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="140" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">…99</text>
<rect x="190" y="30" width="100" height="36" rx="7" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="1.8" />
<text x="240" y="52" text-anchor="middle" fill="#34d399" style="font-size: 11px" font-weight="800">append →</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Rightmost leaf fills predictably · few splits · sequential writes</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Random UUIDs</div>
<svg viewBox="0 0 320 100" class="sc-svg mt-2">
<rect x="20" y="30" width="70" height="36" rx="7" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="55" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">hit</text>
<rect x="105" y="30" width="70" height="36" rx="7" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="140" y="52" text-anchor="middle" fill="#94a3b8" style="font-size: 11px" font-weight="700">…</text>
<rect x="190" y="30" width="100" height="36" rx="7" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="240" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">hit</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Inserts scatter · frequent splits · cache thrashing · random I/O</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Prefer sequential or time-ordered identifiers for write-intensive primary keys.</div>
</div>
<!--
<div dir="rtl" lang="fa">

انتخاب کلید اصلی مستقیماً روی الگوی درج برگ‌ها اثر می‌گذارد. کلیدهای ترتیبی یا زمان‌محور تقریباً همیشه به راست‌ترین برگ می‌چسبند: پرشدن قابل پیش‌بینی، حداقل ⁨Page Split⁩، و نوشتن‌های ترتیبی روی دیسک.

⁨UUID⁩های تصادفی درج را در سراسر برگ‌ها پخش می‌کنند: شکستن مکرر در کل درخت، thrashing کش، و ⁨Random I/O⁩ بالا. توصیه‌ی معماری را صریح بگویید: برای کلید اصلی نوشتن‌محور، شناسه‌های ترتیبی یا زمان‌مرتب را ترجیح دهید. تصادفی‌بودن امنیتی را می‌توان در لایه‌ی دیگر حل کرد؛ هزینه‌اش را به مسیر درج ⁨B+ Tree⁩ تحمیل نکنید.

</div>
-->

---
layout: default
class: sc
section: Adoption
---

<div class="sc-kicker">Everywhere</div>

# Where B-Trees Power the Infrastructure

<div class="sc-lead" style="font-size: 0.88rem">Sorted, durable data with fast point and range access — B-Tree variants win.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Relational</div>
<div class="sc-list mt-3" style="gap: 0.28rem">
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">PostgreSQL</div>
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">MySQL InnoDB</div>
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">SQLite · Oracle</div>
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">SQL Server</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">Document Stores</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#99f6e4">MongoDB</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">WiredTiger engine default relies on B-Tree-style indexing for durable document access.</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">File Systems</div>
<div class="sc-list mt-3" style="gap: 0.28rem">
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">Linux Btrfs</div>
<div class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.78rem">XFS directories</div>
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">directory indexing &amp; block allocation</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Any system needing sorted, durable data with low-latency random and range access relies on B-Tree variants.</div>
</div>
<!--
<div dir="rtl" lang="fa">

گسترش واقعی ⁨B-Tree⁩ را در سه دسته نشان دهید. پایگاه‌های رابطه‌ای: ⁨PostgreSQL⁩، ⁨MySQL InnoDB⁩، ⁨SQLite⁩، ⁨Oracle⁩، ⁨SQL Server⁩. مخازن سند: ⁨MongoDB⁩ با موتور پیش‌فرض ⁨WiredTiger⁩. سیستم‌فایل‌های مدرن: ⁨Btrfs⁩ و ایندکس دایرکتوری در ⁨XFS⁩ برای تخصیص بلوک و جست‌وجوی نام.

نقل قول جمع‌بندی را بگویید: هر سیستمی که داده‌ی مرتب و پایدار با دسترسی تصادفی و بازه‌ای کم‌تأخیر می‌خواهد، به گونه‌های ⁨B-Tree⁩ تکیه می‌کند. این ساختار فقط موضوع دانشگاهی نیست؛ ستون فقرات ذخیره‌سازی نرم‌افزار سازمانی است.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Trade-offs</div>

# Architectural Trade-off Summary

<div class="sc-lead" style="font-size: 0.88rem">Shallow trees buy read latency — in-place pages charge you on writes.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.62rem">Strengths</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Shallow height · 3–4 levels</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Minimal page reads</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Fast point lookups</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Linked range scans</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Zero-cost sorting when aligned</div>
</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Costs</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">In-place page updates</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Write amplification</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Page split overhead</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.8rem">Sensitivity to random PKs</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی مصالحه‌های معماری را دو ستونه بگویید. نقاط قوت: ارتفاع کم سه تا چهار سطح، حداقل خواندن صفحه، جست‌وجوی نقطه‌ای سریع، اسکن بازه‌ای با زنجیره‌ی برگ، و مرتب‌سازی تقریباً رایگان وقتی ایندکس با ⁨ORDER BY⁩ هم‌راستا باشد.

هزینه‌ها: به‌روزرسانی درجای صفحه، ⁨Write Amplification⁩، سربار ⁨Page Split⁩، و حساسیت به کلید اصلی تصادفی. این مصالحه‌ها تعریف‌کننده‌ی ⁨B-Tree⁩ و ⁨B+ Tree⁩ هستند—نه باگ، بلکه قیمت تأخیر خواندن قابل پیش‌بینی روی دیسک. مهندس سیستم باید هر دو سمت معادله را ببیند.

</div>
-->

---
layout: default
class: sc
section: Takeaway
---

<div class="sc-kicker">Engineering Rules</div>

# Final Takeaway: Engineering with Indexes

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.9rem; color:#bae6fd; font-weight:800">1 · High Fan-out</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Turns disk bottlenecks into in-memory operations</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:800">2 · Linked Leaves</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">B+ Trees win because range scans stay trivial</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800">3 · Column Order</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Composite index order matters profoundly</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.9rem; color:#fecaca; font-weight:800">4 · Key Design</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Avoid random insertion churn on primary keys</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:700">Indexes are not magic; they are structured disk pages balanced for predictable latency.</div>
</div>
<!--
<div dir="rtl" lang="fa">

چهار قاعده‌ی مهندسی را به‌عنوان جمع‌بندی نهایی بگویید. یک: ⁨Fan-out⁩ بالا گلوگاه دیسک را به عملیات حافظه تبدیل می‌کند. دو: ⁨B+ Tree⁩ برنده است چون برگ‌های لینک‌شده اسکن بازه‌ای را ساده می‌کنند. سه: ترتیب ستون در ایندکس ترکیبی عمیقاً مهم است—⁨Leftmost Prefix Rule⁩ را فراموش نکنید.

چهار: کلید اصلی را طوری طراحی کنید که درج تصادفی درخت را متلاطم نکند. جمله‌ی پایانی را آرام بخوانید: ایندکس‌ها جادو نیستند؛ صفحه‌های دیسک ساخت‌یافته‌اند که برای تأخیر قابل پیش‌بینی متعادل شده‌اند. هر بک‌اند و مهندس ⁨System Design⁩ باید این قواعد را هنگام طراحی اسکیما به خاطر بسپارد. تا جلسه‌ی بعد موفق باشید.

</div>
-->
