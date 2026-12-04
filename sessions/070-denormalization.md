---
theme: default
title: Denormalization
info: |
  Denormalization — System Design Fundamentals, Session 70.
  A Persian-narrated educational video covering the normalized baseline,
  join costs at scale and across shards, intentional redundancy for faster
  reads, duplicating columns, synced copies vs historical snapshots,
  precomputed aggregates and summary tables, document embedding,
  query-shaped tables, write amplification, data drift, sync mechanisms
  (transactions, triggers, CDC/Outbox, reconciliation), selection criteria,
  comparison with caching and materialized views, and when to denormalize.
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
  ogTitle: Denormalization
  ogDescription: Relational Design · Read Performance · Data Drift · Consistency
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 70</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Denormal<span style="color:#99f6e4">ization</span></h1>
<div class="mt-3 text-base muted leading-snug">Trading Storage and Write Complexity for Faster Reads</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Relational Design</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Read Performance</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Data Drift</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Consistency</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<defs>
<marker id="cov-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="16" y="24" width="100" height="46" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="66" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">users</text>
<rect x="16" y="84" width="100" height="46" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="66" y="112" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">orders</text>
<rect x="16" y="144" width="100" height="46" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="66" y="172" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">products</text>
<rect x="16" y="204" width="100" height="46" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="66" y="232" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">items</text>
</g>
<path d="M116 47 H170" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M116 107 H170" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M116 167 H170" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M116 227 H170" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<g class="sc-in" style="--d:.2s">
<rect x="174" y="70" width="260" height="140" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="304" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Read-Optimized Copy</text>
<text x="304" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">redundant · query-shaped</text>
<text x="304" y="174" text-anchor="middle" fill="#93a6bd" style="font-size:12px">faster reads · harder writes</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هفتادم. موضوع امروز ⁨Denormalization⁩ است: تصمیمی آگاهانه برای ذخیره‌کردن داده‌ی تکراری تا خواندن سریع‌تر یا ساده‌تر شود.

روی اسلاید چند جدول نرمال را می‌بینید که به یک ساختار بهینه‌شده برای خواندن فشرده می‌شوند. سیستم‌ها این کار را انجام می‌دهند چون جوین‌های پرتکرار در مقیاس بالا گران می‌شوند؛ اما در عوض باید فضای بیشتر، نوشتن پیچیده‌تر، و خطر ناسازگاری بین کپی‌ها را بپذیرند.

در حدود دوازده تا پانزده دقیقه از مدل نرمال شروع می‌کنیم، تکنیک‌های رایج را می‌بینیم، هزینه‌ی ⁨Write Amplification⁩ و ⁨Data Drift⁩ را بررسی می‌کنیم، و معیارهایی برای انتخاب درست می‌دهیم.

</div>
-->

---
layout: default
class: sc
section: Baseline
---

<div class="sc-kicker">Starting Point · Normalized Schema</div>

# The Normalized Baseline

<div class="sc-lead" style="font-size: 0.86rem">Single source of truth: each fact stored in exactly one place</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<defs>
<marker id="fk1" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="180" height="88" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="130" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">users</text>
<text x="130" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · name · email</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="370" y="30" width="180" height="88" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="460" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">orders</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · user_id · created_at · total</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="700" y="30" width="180" height="88" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="790" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">products</text>
<text x="790" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · name · price</text>
</g>
<path d="M220 74 H370" stroke="#5eead4" stroke-width="2" marker-end="url(#fk1)"/>
<path d="M460 118 V148" stroke="#c4b5fd" stroke-width="2"/>
<g class="sc-in" style="--d:.26s">
<rect x="340" y="148" width="240" height="70" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="1.8"/>
<text x="460" y="178" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">order_items</text>
<text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">id · order_id · product_id · quantity</text>
</g>
<path d="M580 183 H790 V118" stroke="#7dd3fc" stroke-width="2" fill="none" marker-end="url(#fk1)"/>
</svg>
<!--
<div dir="rtl" lang="fa">

از یک مدل نرمال شروع می‌کنیم—مثل اسکمای فروشگاه اینترنتی. جدول ⁨users⁩ فقط هویت مشتری را دارد: شناسه، نام، ایمیل. جدول ⁨products⁩ نام و قیمت کالا را نگه می‌دارد. ⁨orders⁩ سفارش را به کاربر وصل می‌کند، و ⁨order_items⁩ اقلام هر سفارش را به کالا لینک می‌کند.

نام مشتری فقط در جدول کاربران است؛ نام کالا فقط در جدول کالاها. هیچ داده‌ای تکراری ذخیره نمی‌شود. همین یعنی یک ⁨Source of Truth⁩ واحد: هر واقعیت دقیقاً در یک جا زندگی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Integrity · Why Normalize First</div>

# Benefits of Normalization

<div class="sc-lead" style="font-size: 0.86rem">Three pillars supporting data integrity and a single source of truth</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align:center">
<div class="sc-chip gold" style="font-size: 0.58rem">Updates</div>
<div style="font-size: 1.05rem; color:#fde68a; font-weight:800; margin-top:0.55rem; line-height:1.25">One update propagates everywhere</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Customer changes name in one row</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45); text-align:center">
<div class="sc-chip teal" style="font-size: 0.58rem">Consistency</div>
<div style="font-size: 1.05rem; color:#99f6e4; font-weight:800; margin-top:0.55rem; line-height:1.25">Zero data contradiction</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Impossible for two tables to disagree</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(52,211,153,0.45); text-align:center">
<div class="sc-chip good" style="font-size: 0.58rem">Storage</div>
<div style="font-size: 1.05rem; color:#a7f3d0; font-weight:800; margin-top:0.55rem; line-height:1.25">Storage efficiency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">No repeated text across millions of rows</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
<rect x="120" y="12" width="680" height="46" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="460" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">Data Integrity &amp; Single Source of Truth</text>
</svg>
<!--
<div dir="rtl" lang="fa">

نرمال‌سازی سه مزیت بزرگ می‌آورد. اول: به‌روزرسانی ساده است—اگر مشتری نامش را عوض کند، فقط یک ردیف در ⁨users⁩ تغییر می‌کند و همه‌جا همان حقیقت دیده می‌شود. دوم: تناقض داده عملاً غیرممکن است، چون دو جدول نمی‌توانند برای یک واقعیت دو نسخه‌ی متفاوت داشته باشند.

سوم: ذخیره‌سازی بهینه می‌ماند؛ رشته‌های متنی مثل نام مشتری میلیون‌ها بار در سفارش‌ها تکرار نمی‌شوند. این سه ستون با هم از صحت داده و یک منبع حقیقت واحد حمایت می‌کنند—و دقیقاً به همین دلیل مدل نرمال نقطه‌ی شروع درست است.

</div>
-->

---
layout: default
class: sc
section: Join Cost
---

<div class="sc-kicker">Read Path · Scale Pain</div>

# The Cost of Normalization: Joins at Scale

<div class="sc-lead" style="font-size: 0.86rem">Customer Order History Screen</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="130" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="85" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">orders</text>
<rect x="170" y="20" width="130" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="235" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">users</text>
<rect x="320" y="20" width="130" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="385" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">order_items</text>
<rect x="470" y="20" width="130" height="50" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="535" y="50" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">products</text>
</g>
<path d="M85 70 V100" stroke="#fb7185" stroke-width="1.8"/>
<path d="M235 70 V100" stroke="#fb7185" stroke-width="1.8"/>
<path d="M385 70 V100" stroke="#fb7185" stroke-width="1.8"/>
<path d="M535 70 V100" stroke="#fb7185" stroke-width="1.8"/>
<path d="M85 100 H535" stroke="#fb7185" stroke-width="1.8"/>
<path d="M310 100 V120" stroke="#fb7185" stroke-width="1.8"/>
<g class="sc-in" style="--d:.18s">
<rect x="180" y="120" width="260" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="310" y="147" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Order History UI</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="640" y="40" width="260" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="770" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Repeated index lookups</text>
<text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · memory · disk reads</text>
<text x="770" y="124" text-anchor="middle" fill="#93a6bd" style="font-size:12px">joins add up at scale</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Requires joining 4 tables</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem"><code>orders</code> ⨝ <code>users</code> ⨝ <code>order_items</code> ⨝ <code>products</code></div>
</div>
<div class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Heavy load</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Hundreds of millions of rows · thousands of requests/sec</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی نرمال‌سازی در مسیر خواندن ظاهر می‌شود. برای ساخت یک صفحه‌ی ساده‌ی تاریخچه‌ی سفارش، دیتابیس باید چهار جدول را با هم ⁨Join⁩ کند: ⁨orders⁩، ⁨users⁩، ⁨order_items⁩ و ⁨products⁩. برای هر درخواست، چند ایندکس خوانده می‌شود و ردیف‌ها در حافظه و سی‌پی‌یو سرهم می‌شوند.

برای یک کوئری روی داده‌ی کوچک این کار سریع است. اما وقتی صدها میلیون ردیف دارید و هزاران درخواست در ثانیه می‌آید، همان جوین‌های تکراری روی هم جمع می‌شوند و دیتابیس را از نظر سی‌پی‌یو، حافظه و خواندن دیسک اشباع می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Sharding · Network Boundary</div>

# Joins Across Distributed Systems

<div class="sc-lead" style="font-size: 0.86rem">When data outgrows one machine</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="40" width="280" height="130" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="200" y="78" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Shard A</text>
<rect x="110" y="100" width="180" height="46" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="200" y="128" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">users</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="580" y="40" width="280" height="130" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8"/>
<text x="720" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Shard B</text>
<rect x="630" y="100" width="180" height="46" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="720" y="128" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">orders</text>
</g>
<path d="M340 105 H580" stroke="#fb7185" stroke-width="2.5" stroke-dasharray="8 6"/>
<g class="sc-in" style="--d:.26s">
<circle cx="460" cy="105" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2"/>
<path d="M445 90 L475 120 M475 90 L445 120" stroke="#fecaca" stroke-width="3"/>
</g>
<text x="460" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Cross-network joins are slow or unsupported</text>
</svg>

<div class="sc-chips mt-1" style="gap: 0.4rem; justify-content:center">
<span class="sc-chip bad" style="font-size: 0.68rem">Cross-node fetches over the network</span>
<span class="sc-chip bad" style="font-size: 0.68rem">Many distributed DBs reject multi-node joins</span>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی داده از ظرفیت یک ماشین بیشتر شود، جداول را روی ⁨Shard⁩های مختلف پخش می‌کنید. مثلاً ⁨users⁩ روی شارد A است و ⁨orders⁩ روی شارد B. حالا برای جوین، باید داده را از روی شبکه بین سرورها جابه‌جا کنید—و این هم کند است، هم پیچیده.

بسیاری از پایگاه‌های داده توزیع‌شده اصلاً از ⁨Cross-node Join⁩ پشتیبانی نمی‌کنند. پس الگوی «اول جدا نرمال کن، بعد موقع خواندن جوین بزن» روی یک ماشین کار می‌کند، ولی روی سیستم شاردشده ممکن است اصلاً گزینه‌ای نباشد. همین فشار، یکی از محرک‌های جدی دنورمالایزیشن است.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition · Intentional Redundancy</div>

# What Is Denormalization?

<div class="sc-lead" style="font-size: 0.86rem">Intentionally adding redundant data to make reads faster or simpler</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.58rem">Normalized read</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="10" y="28" width="70" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="45" y="51" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Request</text>
<path d="M80 46 H115" stroke="#94a3b8" stroke-width="2"/>
<rect x="115" y="18" width="130" height="56" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="180" y="42" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Join base</text>
<text x="180" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">tables</text>
<path d="M245 46 H280" stroke="#94a3b8" stroke-width="2"/>
<rect x="280" y="28" width="70" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="315" y="51" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Result</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.58rem">Denormalized read</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="10" y="28" width="70" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="45" y="51" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Request</text>
<path d="M80 46 H130" stroke="#34d399" stroke-width="2"/>
<rect x="130" y="18" width="150" height="56" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="205" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Read-optimized</text>
<text x="205" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">copy directly</text>
<path d="M280 46 H280" stroke="#34d399" stroke-width="2"/>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Trade-off: more storage + complex writes = cheaper reads</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Denormalization⁩ یعنی عمداً داده‌ی افزونه اضافه کنیم تا خواندن سریع‌تر یا ساده‌تر شود. داده را به شکلی ذخیره می‌کنیم که اپلیکیشن همان‌طور می‌خواند—نه لزوماً به شکلی که برای نوشتن تمیزتر است.

این کار نادیده‌گرفتن طراحی اسکما نیست. از مدل نرمال شروع می‌کنید، بعد برای الگوهای خواندنِ کند و گران، افزونگی هدفمند می‌گذارید. معامله روشن است: فضای بیشتر و نوشتن پیچیده‌تر در برابر خواندن ارزان‌تر. زحمت پردازشی زمان خواندن را به هزینه در زمان نوشتن منتقل می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Comparison · Two Approaches</div>

# Normalized vs. Denormalized Trade-offs

<table class="sc-table mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th>Dimension</th>
<th style="color:#99f6e4">Normalized</th>
<th style="color:#fde68a">Denormalized</th>
</tr>
</thead>
<tbody>
<tr>
<td>Source of Truth</td>
<td style="color:#99f6e4">Single location</td>
<td style="color:#fde68a">Copied across tables</td>
</tr>
<tr>
<td>Write Path</td>
<td style="color:#99f6e4">Simple and isolated</td>
<td style="color:#fde68a">Amplified and coordinated</td>
</tr>
<tr>
<td>Read Path</td>
<td style="color:#99f6e4">Needs joins &amp; aggregation</td>
<td style="color:#fde68a">Pre-shaped and direct</td>
</tr>
<tr>
<td>Storage</td>
<td style="color:#99f6e4">Minimal</td>
<td style="color:#fde68a">Increased</td>
</tr>
<tr>
<td>Correctness</td>
<td style="color:#99f6e4">Guaranteed by default</td>
<td style="color:#fde68a">Requires explicit sync rules</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

این جدول دو رویکرد را روبه‌روی هم می‌گذارد. در مدل نرمال، حقیقت در یک جا است، نوشتن ساده است، و صحت داده به‌صورت پیش‌فرض حفظ می‌شود؛ اما خواندن به جوین و تجمیع نیاز دارد. در مدل دنورمال، داده از قبل به شکل خواندن آماده است و خواندن مستقیم می‌شود؛ اما کپی‌ها در چند جا پخش‌اند، نوشتن هماهنگ و سنگین‌تر است، فضای بیشتری می‌خواهد، و صحت دیگر رایگان نیست—باید قواعد همگام‌سازی صریح داشته باشید.

هیچ‌کدام بی‌نقص نیستند. انتخاب به الگوی خواندن و نوشتن سیستم بستگی دارد: اگر خواندن پرتکرار و گران است، دنورمال ممکن است ارزشش را داشته باشد؛ اگر نوشتن پرتکرار و صحت سخت‌گیرانه است، نرمال معمولاً امن‌تر است.

</div>
-->

---
layout: default
class: sc
section: Columns
---

<div class="sc-kicker">Technique 1 · Duplicating Columns</div>

# Copying Columns Across Tables

<div class="sc-lead" style="font-size: 0.86rem">Add <code>customer_name</code> directly to <code>orders</code> · skip joining <code>users</code></div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.58rem">Before</div>
<svg viewBox="0 0 360 130" class="sc-svg mt-2">
<rect x="20" y="20" width="140" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="90" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">users</text>
<text x="90" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">name</text>
<rect x="200" y="20" width="140" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="270" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">orders</text>
<text x="270" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">user_id</text>
<path d="M160 55 H200" stroke="#fb7185" stroke-width="2"/>
<text x="180" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">join required</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">After</div>
<svg viewBox="0 0 360 130" class="sc-svg mt-2">
<rect x="20" y="20" width="140" height="70" rx="10" fill="rgba(244,193,74,0.1)" stroke="#64748b"/>
<text x="90" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800">users</text>
<text x="90" y="70" text-anchor="middle" fill="#64748b" style="font-size:11px" class="sc-mono">name</text>
<rect x="200" y="20" width="140" height="70" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="270" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">orders</text>
<text x="270" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:11px" class="sc-mono">user_id</text>
<text x="270" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px" class="sc-mono">customer_name</text>
<text x="180" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">no join for listing</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

ساده‌ترین شکل دنورمالایزیشن، کپی‌کردن یک ستون در جدول دیگر است. ستون ⁨customer_name⁩ را مستقیماً داخل ⁨orders⁩ می‌گذارید. وقتی لیست سفارش‌ها را می‌خوانید، دیگر لازم نیست به جدول ⁨users⁩ جوین بزنید—نام همان‌جا کنار سفارش نشسته است.

خواندن سبک‌تر می‌شود، اما حالا دو جا نام دارید. اگر نام مشتری عوض شود، باید تصمیم بگیرید کپی‌های داخل سفارش‌ها را هم به‌روز کنید یا نه. همین تصمیم ما را به تمایز بعدی می‌برد: کپی همگام در برابر اسنپ‌شات تاریخی.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Critical Distinction · Copy Types</div>

# Synced Copies vs. Historical Snapshots

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Synced copies</div>
<div style="font-size: 1rem; color:#99f6e4; font-weight:800; margin-top:0.45rem">Customer display name</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">When the name changes, orders should reflect the new name</div>
<svg viewBox="0 0 340 56" class="sc-svg mt-2">
<rect x="10" y="10" width="140" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="80" y="33" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Priya Patel → Sharma</text>
<path d="M150 28 H190" stroke="#5eead4" stroke-width="2"/>
<rect x="190" y="10" width="140" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="260" y="33" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">orders updated</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Historical snapshots</div>
<div style="font-size: 1rem; color:#fde68a; font-weight:800; margin-top:0.45rem">Product price on order item</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">$50 at purchase stays $50 — even if catalog rises to $60</div>
<svg viewBox="0 0 340 56" class="sc-svg mt-2">
<rect x="10" y="10" width="140" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="80" y="33" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">catalog: $60 now</text>
<path d="M150 28 H190" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/>
<rect x="190" y="10" width="140" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="260" y="33" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">invoice: $50 frozen</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Identify snapshot vs. synced copy before designing the write path</div>
</div>
<!--
<div dir="rtl" lang="fa">

این تمایز حیاتی است. بعضی کپی‌ها باید همگام بمانند—مثل نام نمایشی مشتری: اگر عوض شد، سفارش‌ها هم باید نام جدید را نشان دهند. بعضی دیگر اسنپ‌شات تاریخی‌اند: قیمت کالا روی آیتم سفارش، نام محصول روی فاکتور قدیمی، یا آدرس ارسال در لحظه‌ی خرید. این‌ها یک لحظه از زمان را ثبت می‌کنند و حتی اگر قیمت کاتالوگ از پنجاه به شصت دلار برسد، نباید عوض شوند.

قیمت روی فاکتور اصلاً «افزونگی اشتباه» نیست؛ ماهیت کسب‌وکار است. قبل از طراحی مسیر نوشتن، اول مشخص کنید کپی همگام می‌خواهید یا اسنپ‌شات—چون مسیر همگام‌سازی‌شان کاملاً فرق دارد.

</div>
-->

---
layout: default
class: sc
section: Aggregates
---

<div class="sc-kicker">Technique 2 · Precomputed Values</div>

# Precomputed Aggregates &amp; Counters

<div class="sc-lead" style="font-size: 0.86rem">Replace dynamic counts with stored values</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Normalized</div>
<div style="font-size: 0.95rem; color:#fecaca; font-weight:800; margin-top:0.4rem"><code>COUNT(*)</code> on 2M comments per view</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Wasteful full scan / aggregation on every request</div>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Denormalized</div>
<div style="font-size: 0.95rem; color:#a7f3d0; font-weight:800; margin-top:0.4rem"><code>comment_count</code> on <code>posts</code></div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Read one column · update on each comment write</div>
</div>
</div>

<svg viewBox="0 0 920 105" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="80" y="18" width="320" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="240" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Post card</text>
<text x="240" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">comment_count = 2,048,391</text>
</g>
<path d="M400 53 H470" stroke="#34d399" stroke-width="2"/>
<g class="sc-in" style="--d:.3s">
<rect x="470" y="18" width="370" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="655" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Atomic +1 / −1</text>
<text x="655" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">prevents lost increments under races</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

برای چیزهایی مثل تعداد کامنت یا لایک در شبکه‌های اجتماعی، شمردن میلیون‌ها ردیف در هر بازدید غیرممکن است. به‌جای ⁨COUNT(*)⁩ روی دو میلیون کامنت، ستون ⁨comment_count⁩ را روی جدول ⁨posts⁩ نگه می‌دارید و با هر کامنت جدید آن را به‌روز می‌کنید.

نکته‌ی حیاتی: به‌روزرسانی باید اتمیک باشد. اگر دو درخواست هم‌زمان مقدار را بخوانند و بنویسند، ممکن است یکی از افزایش‌ها گم شود—⁨Lost Update⁩. با افزایش و کاهش اتمیک در دیتابیس، از این شرط مسابقه جلوگیری می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Summaries
---

<div class="sc-kicker">Analytics · Pre-Aggregated Rows</div>

# Summary Tables for Dashboards

<div class="sc-lead" style="font-size: 0.86rem">Precomputing dashboards and reports</div>

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="360" height="145" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="220" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">orders · 50M rows</text>
<rect x="70" y="75" width="300" height="18" rx="4" fill="rgba(251,113,133,0.25)"/>
<rect x="70" y="100" width="300" height="18" rx="4" fill="rgba(251,113,133,0.2)"/>
<rect x="70" y="125" width="300" height="18" rx="4" fill="rgba(251,113,133,0.15)"/>
</g>
<path d="M400 92 H480" stroke="#5eead4" stroke-width="2.5"/>
<polygon points="488,92 476,86 476,98" fill="#5eead4"/>
<g class="sc-in" style="--d:.2s">
<rect x="500" y="35" width="380" height="115" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="690" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">daily_sales_summary</text>
<text x="690" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">date · order_count · total_revenue</text>
<text x="690" y="124" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">One row per day · single-row lookup</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Instead of scanning 50M orders per request — store pre-aggregated daily summaries</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول‌های خلاصه همین ایده را برای گزارش و داشبورد گسترش می‌دهند. به‌جای این‌که برای هر درخواست مدیریتی پنجاه میلیون سفارش را اسکن کنید، خلاصه‌ی روزانه را از پیش حساب می‌کنید: تاریخ، تعداد سفارش، درآمد کل.

بعد برای هر روز فقط یک ردیف می‌خوانید. کار سنگین محاسباتی یک‌بار در پس‌زمینه انجام می‌شود، و داشبورد روی داده‌ی فشرده و آماده‌ی گزارش اجرا می‌شود—نه روی کل جدول تراکنشی.

</div>
-->

---
layout: default
class: sc
section: Embedding
---

<div class="sc-kicker">Technique 3 · Document Model</div>

# Embedding Related Data as One Unit

<div class="sc-lead" style="font-size: 0.86rem">Document databases (e.g. MongoDB)</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Bounded — safe</div>
<svg viewBox="0 0 360 140" class="sc-svg mt-1">
<rect x="30" y="10" width="300" height="120" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="180" y="38" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">order document</text>
<rect x="55" y="52" width="250" height="28" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="180" y="71" text-anchor="middle" fill="#99f6e4" style="font-size:11px">shipping address</text>
<rect x="55" y="90" width="250" height="28" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="180" y="109" text-anchor="middle" fill="#fde68a" style="font-size:11px">items · names · prices</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Unbounded — risky</div>
<svg viewBox="0 0 360 140" class="sc-svg mt-1">
<rect x="30" y="10" width="300" height="120" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="180" y="38" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">post document</text>
<rect x="55" y="52" width="250" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<rect x="55" y="80" width="250" height="22" rx="5" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<rect x="55" y="108" width="250" height="14" rx="4" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="180" y="67" text-anchor="middle" fill="#fecaca" style="font-size:10px">millions of comments…</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.4rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Great for bounded lists · dangerous for unbounded growth</div>
</div>
<!--
<div dir="rtl" lang="fa">

در پایگاه‌های سندی مثل ⁨MongoDB⁩ می‌توانید موجودیت‌های مرتبط را داخل یک سند بگنجانید: آدرس ارسال، لیست اقلام، نام و قیمت کالا—همه داخل سند سفارش. یک خواندن، کل واحد بیزنس را می‌آورد.

قاعده‌ی شست این است: برای لیست‌های محدود عالی است—اقلام یک سفارش سقف طبیعی دارند. اما برای رشد نامحدود مثل میلیون‌ها کامنت خطرناک است؛ سند غول‌پیکر می‌شود، به‌روزرسانی و خواندن سنگین می‌شود، و مدل از کنترل خارج می‌گردد.

</div>
-->

---
layout: default
class: sc
section: Query Tables
---

<div class="sc-kicker">Technique 4 · Query-First Design</div>

# Tables Designed Around Queries

<div class="sc-lead" style="font-size: 0.86rem">Wide-column stores (e.g. Cassandra) do not support joins</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<defs>
<marker id="denorm-t" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
<marker id="denorm-g" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#f4c14a"/></marker>
</defs>
<g class="sc-in" style="--d:.08s">
<rect x="30" y="65" width="160" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="110" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">New message</text>
<text x="110" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">one logical write</text>
</g>
<path d="M190 100 H250" stroke="#5eead4" stroke-width="2"/>
<path d="M250 100 V55" stroke="#5eead4" stroke-width="2"/>
<path d="M250 100 V145" stroke="#f4c14a" stroke-width="2"/>
<path d="M250 55 H310" stroke="#5eead4" stroke-width="2" marker-end="url(#denorm-t)"/>
<path d="M250 145 H310" stroke="#f4c14a" stroke-width="2" marker-end="url(#denorm-g)"/>
<g class="sc-in" style="--d:.18s">
<rect x="310" y="20" width="270" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="445" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Table 1</text>
<text x="445" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">partitioned by conversation_id</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="310" y="120" width="270" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="445" y="148" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Table 2</text>
<text x="445" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">partitioned by sender_id</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="620" y="65" width="270" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="755" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Two access patterns</text>
<text x="755" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">by conversation · by sender</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Every message is written twice to serve two distinct access patterns</div>
</div>
<!--
<div dir="rtl" lang="fa">

در فروشگاه‌های ستونی عریض مثل ⁨Cassandra⁩ جوین وجود ندارد؛ جداول را مستقیماً حول الگوی دسترسی طراحی می‌کنید. در یک اپلیکیشن پیام‌رسان، یک جدول بر اساس ⁨conversation_id⁩ پارتیشن می‌شود و جدول دیگر بر اساس ⁨sender_id⁩.

هر پیام منطقی هم‌زمان در هر دو جدول نوشته می‌شود تا هر نوع جستجو—پیام‌های یک گفتگو یا پیام‌های یک فرستنده—فوراً از جدول مخصوص خودش خوانده شود. این دنورمالایزیشنِ مبتنی بر کوئری است: شکل ذخیره را با شکل پرسش یکی می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Write Amplification
---

<div class="sc-kicker">Cost · Work Moves to Writes</div>

# The Cost: Write Amplification

<div class="sc-lead" style="font-size: 0.86rem">Work is not removed — it moves to the write path</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="45" width="200" height="70" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="140" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1 profile edit</text>
<text x="140" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">display name change</text>
</g>
<path d="M240 80 H300" stroke="#fb7185" stroke-width="2.5"/>
<g class="sc-in" style="--d:.2s">
<rect x="300" y="20" width="580" height="120" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="590" y="55" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Millions of post row updates</text>
<text x="590" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">popular author · every historical post holds the name</text>
<text x="590" y="108" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Messaging dual-write: 2× traffic &amp; storage</text>
</g>
</svg>

<div class="sc-chips mt-2" style="gap: 0.4rem; justify-content:center">
<span class="sc-chip bad" style="font-size: 0.68rem">1 logical update → cascade of physical writes</span>
<span class="sc-chip bad" style="font-size: 0.68rem">Dual-writes double volume</span>
</div>
<!--
<div dir="rtl" lang="fa">

کار حذف نشده؛ فقط از مسیر خواندن به مسیر نوشتن منتقل شده است. اگر در یک پلتفرم اجتماعی نام نمایشی یک نویسنده‌ی محبوب عوض شود، و آن نام روی همه‌ی پست‌های تاریخی کپی شده باشد، یک ویرایش پروفایل می‌تواند میلیون‌ها به‌روزرسانی فیزیکی ردیف را راه بیندازد.

در مدل پیام‌رسان هم ⁨Dual-write⁩ یعنی هر پیام دو بار نوشته می‌شود—حجم نوشتن و فضای ذخیره‌سازی تقریباً دو برابر. دنورمالایزیشن خواندن را ارزان می‌کند، اما نوشتن را گران و پرحجم می‌سازد. این همان ⁨Write Amplification⁩ است.

</div>
-->

---
layout: default
class: sc
section: Data Drift
---

<div class="sc-kicker">Danger · Silent Inconsistency</div>

# The Real Danger: Data Drift

<div class="sc-lead" style="font-size: 0.86rem">When partial writes fail</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Crash mid-update</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-2">
<rect x="10" y="15" width="150" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="85" y="38" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">users</text>
<text x="85" y="56" text-anchor="middle" fill="#99f6e4" style="font-size:11px">Priya Sharma</text>
<rect x="200" y="15" width="150" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="275" y="38" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">orders</text>
<text x="275" y="56" text-anchor="middle" fill="#fde68a" style="font-size:11px">Priya Patel</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Causes of drift</div>
<div style="margin-top:0.55rem; font-size:0.78rem; line-height:1.55; color:#d5e0ee">
<div>• Partial write failures / crashes</div>
<div>• Duplicate retries (counters +2)</div>
<div>• Out-of-order event delivery</div>
<div>• Unclear source-of-truth ownership</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

خطر اصلی ⁨Data Drift⁩ است: انحراف خاموش داده. فرض کنید نام در جدول ⁨users⁩ به ⁨Priya Sharma⁩ به‌روز شد، اما اپلیکیشن قبل از به‌روزرسانی ⁨orders⁩ کرش کرد و آنجا هنوز ⁨Priya Patel⁩ مانده است. حالا دو بخش دیتابیس با هم تناقض دارند و سیستم نمی‌داند کدام حقیقت است.

علت‌های دیگر هم رایج‌اند: ریتری تکراری که شمارنده را دو بار زیاد می‌کند، ایونت‌های جابه‌جا‌شده که مقدار قدیمی‌تر را روی مقدار جدیدتر می‌نویسند، و مالکیت نامشخص ⁨Source of Truth⁩. بدون قواعد همگام‌سازی صریح، این ناسازگاری‌ها بی‌صدا رشد می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Sync · Synchronous Paths</div>

# Keeping Copies in Sync: Transactions &amp; Triggers

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Same-transaction updates</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="20" y="15" width="320" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-dasharray="6 4"/>
<text x="180" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Transaction boundary</text>
<rect x="45" y="52" width="110" height="24" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="100" y="68" text-anchor="middle" fill="#fde68a" style="font-size:11px">users</text>
<rect x="205" y="52" width="110" height="24" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="260" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:11px">orders</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Strong consistency · all succeed or fail together</div>
<div style="font-size: 0.72rem; color:#fecaca; margin-top:0.35rem">Risk: long locks on large row counts</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Database triggers</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="90" y="20" width="180" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="180" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">DB trigger</text>
<text x="180" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hidden sync logic</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Centralized sync inside the database</div>
<div style="font-size: 0.72rem; color:#fecaca; margin-top:0.35rem">Risk: hard to debug · slows the write path</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو رویکرد همگام برای همگام‌سازی کپی‌ها وجود دارد. اول: به‌روزرسانی در یک تراکنش واحد. سازگاری قوی می‌دهد—همه‌ی کپی‌ها با هم موفق می‌شوند یا با هم شکست می‌خورند. اما اگر تعداد ردیف‌ها زیاد باشد، قفل‌های طولانی و تراکنش‌های بزرگ می‌سازید.

دوم: تریگرهای دیتابیس. منطق همگام‌سازی داخل خود دیتابیس متمرکز می‌شود، اما کار را پنهان می‌کند، اشکال‌زدایی را سخت می‌سازد، و مسیر نوشتن را کند می‌کند. هر دو روش قوی‌اند، اما هزینه‌ی عملیاتی و عملکردی خاص خودشان را دارند.

</div>
-->

---
layout: default
class: sc
section: Async Sync
---

<div class="sc-kicker">Sync · Event-Driven Propagation</div>

# Asynchronous Sync: CDC &amp; Outbox

<div class="sc-lead" style="font-size: 0.86rem">Eventual consistency · original write stays fast</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.05s">
<rect x="10" y="40" width="130" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="75" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Write source</text>
</g>
<path d="M140 70 H175" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.12s">
<rect x="175" y="40" width="150" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="250" y="65" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">CDC / Outbox</text>
<text x="250" y="83" text-anchor="middle" fill="#93a6bd" style="font-size:11px">publish event</text>
</g>
<path d="M325 70 H360" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.2s">
<rect x="360" y="40" width="140" height="60" rx="12" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="430" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Broker</text>
</g>
<path d="M500 70 H535" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.28s">
<rect x="535" y="40" width="150" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="610" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Worker</text>
<text x="610" y="83" text-anchor="middle" fill="#93a6bd" style="font-size:11px">background</text>
</g>
<path d="M685 70 H720" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.36s">
<rect x="720" y="40" width="185" height="60" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="812" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Update copies</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Write → CDC / Outbox → Message Broker → Background Worker → Denormalized Copies</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر ناهمگام نوشتن اصلی را سریع نگه می‌دارد. تغییر را در منبع ثبت می‌کنید، با ⁨Change Data Capture⁩ یا الگوی ⁨Outbox⁩ رویداد را منتشر می‌کنید، از طریق ⁨Message Broker⁩ به ورکر پس‌زمینه می‌رسد، و ورکر کپی‌های دنورمال را به‌روز می‌کند.

نتیجه ⁨Eventual Consistency⁩ است: کپی‌ها کمی بعد همگام می‌شوند، نه لزوماً در همان لحظه. این الگو بین میکروسرویس‌ها هم کار می‌کند و از فراخوانی همزمان و شکننده‌ی ریموت جلوگیری می‌کند—به‌شرطی که ورکر را ایمن بسازید.

</div>
-->

---
layout: default
class: sc
section: Safety
---

<div class="sc-kicker">Safety Nets · Async Hardening</div>

# Worker Safety &amp; Periodic Reconciliation

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.7rem; border-color: rgba(94,234,212,0.45); text-align:center">
<div class="sc-chip teal" style="font-size: 0.58rem">Idempotency</div>
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:800; margin-top:0.5rem; line-height:1.3">Handle duplicate events safely</div>
</div>
<div v-click class="sc-card" style="padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.45); text-align:center">
<div class="sc-chip gold" style="font-size: 0.58rem">Version checks</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800; margin-top:0.5rem; line-height:1.3">Ignore out-of-order stale updates</div>
</div>
<div v-click class="sc-card" style="padding: 0.6rem 0.7rem; border-color: rgba(52,211,153,0.45); text-align:center">
<div class="sc-chip good" style="font-size: 0.58rem">Reconciliation</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:800; margin-top:0.5rem; line-height:1.3">Audit copies vs. source of truth</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.25s">
<rect x="80" y="18" width="200" height="58" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="180" y="52" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Source of truth</text>
</g>
<path d="M280 47 H360" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.32s">
<rect x="360" y="18" width="200" height="58" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="460" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Scanner job</text>
</g>
<path d="M560 47 H640" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.4s">
<rect x="640" y="18" width="200" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="740" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Heal drift</text>
<text x="740" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">patch counters &amp; copies</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ورکرهای ناهمگام باید ایمن باشند. ⁨Idempotency⁩ یعنی اگر یک رویداد دو بار برسد، اعمال دوباره‌اش بی‌خطر باشد. چک نسخه‌ها یا برچسب زمانی جلوی ایونت‌های قدیمی و جابه‌جا‌شده را می‌گیرد تا مقدار تازه‌تر را بازنویسی نکنند.

و در نهایت، ⁨Periodic Reconciliation⁩ مثل تور نجات است: جاب‌های پس‌زمینه شمارنده‌ها و ستون‌های کپی‌شده را با منبع حقیقت مقایسه می‌کنند و انحراف‌ها را اصلاح می‌کنند. همگام‌سازی رویدادمحور کافی نیست—باید راهی برای ترمیم داشته باشید.

</div>
-->

---
layout: default
class: sc
section: Selection
---

<div class="sc-kicker">Strategy · What to Duplicate</div>

# Choosing What to Duplicate

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Great candidates</div>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800; margin-top:0.4rem">Rarely changing data</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Country · category</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.5)">
<div class="sc-chip gold" style="font-size: 0.58rem">Best candidates</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Point-in-time snapshots</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Order price · exchange rate</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Poor candidates</div>
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Frequently changing data</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">High churn → constant resync cost</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Staleness tolerance</div>
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:800; margin-top:0.4rem">Follower count vs. balance</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Social counts can lag · money usually cannot</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چه چیزی را کپی کنیم؟ داده‌های کم‌تغییر مثل کشور یا دسته‌بندی کاندیدای خوبی‌اند، چون همگام‌سازی‌شان کم‌هزینه است. بهترین گزینه‌ها اسنپ‌شات‌های لحظه‌ای‌اند: قیمت سفارش، نرخ ارز—چیزهایی که طبیعتاً نباید عوض شوند.

داده‌های پرتغییر کاندیدای بدی‌اند؛ هزینه‌ی همگام‌سازی مداوم از سود خواندن بیشتر می‌شود. و همیشه تحمل کهنگی را بسنجید: تعداد دنبال‌کننده می‌تواند چند ثانیه عقب باشد، اما موجودی حساب مالی معمولاً نه. انتخاب داده، نصف موفقیت دنورمالایزیشن است.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Boundaries · Three Related Ideas</div>

# Denormalization vs. Caching vs. Materialized Views

<table class="sc-table mt-2" style="font-size: 0.74rem">
<thead>
<tr>
<th>Approach</th>
<th>Where it lives</th>
<th>Who updates it</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#7dd3fc">Cache</td>
<td>Outside DB · in-memory</td>
<td>Application / TTL policy</td>
</tr>
<tr>
<td style="color:#f4c14a">Materialized View</td>
<td>Inside DB · stored query</td>
<td>Database refresh process</td>
</tr>
<tr>
<td style="color:#5eead4">Denormalization</td>
<td>Main data model</td>
<td>App write logic / worker</td>
</tr>
</tbody>
</table>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="15" width="250" height="65" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="165" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Cache layer</text>
<text x="165" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">outside · TTL</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="335" y="15" width="250" height="65" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Materialized view</text>
<text x="460" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">inside DB · DB-managed</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="630" y="15" width="250" height="65" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="755" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Denormalized columns</text>
<text x="755" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">primary model · app/worker</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

سه مفهوم نزدیک را از هم جدا کنید. ⁨Cache⁩ بیرون دیتابیس و معمولاً در حافظه زندگی می‌کند؛ اپلیکیشن یا سیاست ⁨TTL⁩ آن را به‌روز می‌کند. ⁨Materialized View⁩ داخل دیتابیس است—نتیجه‌ی ذخیره‌شده‌ی یک کوئری که خود دیتابیس فرآیند تازه‌سازی‌اش را مدیریت می‌کند.

⁨Denormalization⁩ مستقیماً داخل مدل داده‌ی اصلی پیاده می‌شود و منطق نوشتن اپلیکیشن یا ورکر مسئول همگام‌سازی‌اش است. هر سه «کپی برای خواندن سریع‌تر» می‌سازند، اما محل زندگی و مالکیت به‌روزرسانی‌شان فرق دارد—و همین مرز، انتخاب معماری را روشن می‌کند.

</div>
-->

---
layout: default
class: sc
section: When
---

<div class="sc-kicker">Order of Operations · Try First</div>

# When to Denormalize (and What to Try First)

<div class="sc-lead" style="font-size: 0.86rem">Don't denormalize as step 1</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="25" width="240" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="160" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">1. Better index</text>
<text x="160" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cheapest first</text>
</g>
<path d="M280 65 H320" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.14s">
<rect x="320" y="25" width="260" height="80" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="450" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">2. Rewrite / EXPLAIN</text>
<text x="450" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fix the plan</text>
</g>
<path d="M580 65 H620" stroke="#94a3b8" stroke-width="2"/>
<g class="sc-in" style="--d:.22s">
<rect x="620" y="25" width="260" height="80" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="750" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3. Cache</text>
<text x="750" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">app or in-memory</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">Best fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Read-heavy repeated patterns · sharded systems · DBs without joins</div>
</div>
<div v-click class="sc-card gold" style="padding: 0.45rem 0.7rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Golden rule</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Always keep the normalized source of truth — so copies can be rebuilt</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دنورمالایز کردن اولین قدم نیست. اول ایندکس بهتر را امتحان کنید، بعد کوئری را بازنویسی کنید و با ⁨EXPLAIN⁩ طرح را ببینید، بعد کش اپلیکیشن یا حافظه‌ای را بسنجید. اگر هنوز مسیر خواندن پرتکرار کند است—مخصوصاً در سیستم شاردشده یا دیتابیس بدون جوین—آن‌وقت دنورمال منطقی می‌شود.

از دنورمال‌کردن داده‌ی پرتکرارِ نوشته‌شده یا الگوهای دسترسیِ ناشناخته پرهیز کنید. و قانون طلایی: همیشه منبع حقیقت نرمال را نگه دارید تا اگر کپی‌ها خراب یا کهنه شدند، بتوانید دوباره بسازیدشان.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Read Speed vs. Consistency Work

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800">Normalization</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Write integrity · single source of truth</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:800">Denormalization</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Intentional copies for cheaper reads</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:800">Synced copies</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Need sync: transactions · CDC · reconciliation</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:800">Snapshots</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Historical moments — must never change</div>
</div>
</div>

<svg viewBox="0 0 920 55" class="sc-svg mt-2">
<rect x="60" y="10" width="360" height="35" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="240" y="32" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Faster reads</text>
<path d="M420 28 H500" stroke="#94a3b8" stroke-width="2"/>
<rect x="500" y="10" width="360" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="680" y="32" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Consistency maintenance</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Where does read latency in your system justify the cost of duplicate data?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: نرمال‌سازی برای صحت نوشتن و یک منبع حقیقت بهینه است؛ دنورمالایزیشن عمداً کپی می‌سازد تا خواندن ارزان‌تر شود. کپی‌های همگام به استراتژی همگام‌سازی نیاز دارند—تراکنش، ⁨CDC⁩، ⁨Reconciliation⁩. اسنپ‌شات‌های تاریخی نباید هرگز عوض شوند. ⁨Write Amplification⁩ و ⁨Data Drift⁩ هزینه‌های واقعی‌اند، نه جزئیات فرعی.

سؤال پایانی برای کامنت‌ها: در سیستم شما کجا تأخیر خواندن آن‌قدر دردناک است که هزینه‌ی داده‌ی تکراری را توجیه کند؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
