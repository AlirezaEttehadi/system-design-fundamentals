---
theme: default
title: Key-Value Stores
info: |
  Key-Value Stores — System Design Fundamentals, Session 59.
  A Persian-narrated educational video covering what key-value stores are,
  cache-aside and common use cases, in-memory vs persistent designs, internal
  structures, key design, TTL and eviction, partitioning and consistent hashing,
  replication and quorums, limitations, hot keys, popular products including
  Redis and Valkey, and when to choose a key-value store.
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
  ogTitle: Key-Value Stores
  ogDescription: Fast Access by Key — how key-value stores work, scale, and trade off
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 59</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Key-Value Stores:<br><span style="color:#99f6e4">Fast Access by Key</span></h1>
<div class="mt-3 text-base muted leading-snug">Simple access. Predictable reads and writes. Scalable by partitioning.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Lookup</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Partitioning</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Trade-offs</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="110" width="130" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8"/>
<text x="105" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">KEY</text>
<text x="105" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">session:a91f</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M180 145 H230" stroke="#5eead4" stroke-width="2.2"/>
<polygon points="230,140 242,145 230,150" fill="#5eead4"/>
<text x="211" y="132" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">lookup</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="255" y="70" width="210" height="160" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8"/>
<text x="360" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">bucket</text>
<rect x="280" y="120" width="160" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="360" y="152" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">VALUE</text>
<text x="360" y="176" text-anchor="middle" fill="#93a6bd" style="font-size:11px">opaque blob</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاه‌ونهم. موضوع امروز ⁨Key-Value Stores⁩ است: دسترسی سریع با کلید.

روی اسلاید مسیر ساده را ببینید: یک کلید به یک سطل می‌رود و یک مقدار اغلب مات برمی‌گردد. سه وعده‌ی اصلی این مدل را بگویید: دسترسی ساده، خواندن و نوشتن قابل‌پیش‌بینی، و مقیاس با ⁨Partitioning⁩.

در حدود دوازده تا پانزده دقیقه این سؤال‌ها را جواب می‌دهیم: این فروشگاه چیست، چطور کار می‌کند، چطور مقیاس می‌شود، و چه وقت انتخاب خوبی است.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Problem: Repeated Session Lookups

<div class="sc-lead" style="font-size: 0.88rem">Millions of users · Known session ID · Fetch one session quickly</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Relational path</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="10" y="20" width="80" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="50" y="43" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Parse</text>
<path d="M90 38 H120" stroke="#94a3b8" stroke-width="1.6"/>
<rect x="120" y="20" width="80" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="160" y="43" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Plan</text>
<path d="M200 38 H230" stroke="#94a3b8" stroke-width="1.6"/>
<rect x="230" y="12" width="155" height="52" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="307" y="35" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Index + page</text>
<text x="307" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:10px">reads</text>
<text x="200" y="100" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="600">heavy for a known ID</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.52rem">Key-value path</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="20" width="170" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="105" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700" class="sc-mono">GET session:&lt;id&gt;</text>
<path d="M200 45 H240" stroke="#5eead4" stroke-width="2"/>
<polygon points="240,40 252,45 240,50" fill="#5eead4"/>
<rect x="260" y="20" width="120" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="320" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Hash lookup</text>
<text x="200" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="600">direct by key</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مثال پرتکرار نشست را باز کنید: میلیون‌ها کاربر، شناسه‌ی نشست از قبل معلوم است، و فقط باید همان یک نشست را سریع بیاورید. اگر هر بار از مسیر پایگاه رابطه‌ای بروید—⁨Parse⁩، ⁨Plan⁩، ایندکس و خواندن صفحه—برای این سؤال ساده هزینهٔ زیادی می‌پردازید.

مسیر ⁨Key-Value⁩ را کنارش بگذارید: یک ⁨GET session:id⁩ و یک ⁨Hash lookup⁩. وقتی مدام همان سؤال ساده را تکرار می‌کنید، انگیزه‌ی یک مسیر دسترسی ساده‌تر روشن می‌شود. اسلاید بعد دقیقاً تعریف همین مدل است.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Fundamentals</div>

# What Is a Key-Value Store?

<div class="sc-lead" style="font-size: 0.88rem">Key → Value · Put · Get · Delete · Values are often opaque blobs</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="280" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="50" y="55" fill="#99f6e4" style="font-size:13px" font-weight="800" class="sc-mono">session:&lt;id&gt;</text>
<text x="50" y="82" fill="#93a6bd" style="font-size:12px">→ { userId, … }</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="320" y="20" width="280" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="350" y="55" fill="#fde68a" style="font-size:13px" font-weight="800" class="sc-mono">user:42:profile</text>
<text x="350" y="82" fill="#93a6bd" style="font-size:12px">→ profile blob</text>
</g>
<g class="sc-in" style="--d:.15s">
<rect x="620" y="20" width="280" height="90" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
<text x="650" y="55" fill="#bae6fd" style="font-size:13px" font-weight="800" class="sc-mono">cache:product:555</text>
<text x="650" y="82" fill="#93a6bd" style="font-size:12px">→ product JSON</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:800">Put</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800">Get</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.9rem; color:#bae6fd; font-weight:800">Delete</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.76rem; color:#e9d5ff; font-weight:700">Redis also supports structured values: lists · sets · sorted sets · hashes</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل را مثل یک ⁨Hash Map⁩ مشترک توضیح دهید: کلید را می‌دهید، مقدار را می‌گیرید. عملیات اصلی ⁨Put⁩، ⁨Get⁩ و ⁨Delete⁩ است. مقدارها اغلب ⁨Blob⁩ مات‌اند؛ فروشگاه محتوا را برای شما تفسیر نمی‌کند.

نمونه‌ها را بخوانید: ⁨session:id⁩، ⁨user:42:profile⁩، ⁨cache:product:555⁩. دسترسی همچنان حول کلید می‌چرخد. با کلیک بگویید ⁨Redis⁩ علاوه بر مقدار مات، ساختارهایی مثل ⁨List⁩، ⁨Set⁩، ⁨Sorted Set⁩ و ⁨Hash⁩ هم دارد—ولی نقطه‌ی ورود باز هم کلید است.

</div>
-->

---
layout: default
class: sc
section: Cache
---

<div class="sc-kicker">Pattern</div>

# Cache-Aside: Fast Reads, Stale Data Trade-Off

<div class="sc-lead" style="font-size: 0.86rem">Read cache first — miss fills from the database with a TTL.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="40" y="70" width="140" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="110" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">App</text>
<rect x="320" y="20" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="400" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Cache</text>
<text x="400" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">key-value</text>
<rect x="320" y="140" width="160" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="400" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Database</text>
<text x="400" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">source of truth</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<path d="M180 95 H310" stroke="#5eead4" stroke-width="2"/>
<polygon points="310,90 322,95 310,100" fill="#5eead4"/>
<text x="245" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">1 · Read cache</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="560" y="20" width="300" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="710" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Hit → return</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<path d="M180 120 V175 H310" stroke="#f4c14a" stroke-width="2" fill="none"/>
<polygon points="310,170 322,175 310,180" fill="#f4c14a"/>
<path d="M480 175 H560" stroke="#f4c14a" stroke-width="2"/>
<rect x="560" y="140" width="300" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="710" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Miss → read DB</text>
<text x="710" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:11px">store with TTL</text>
</g>
</svg>

<div v-click class="sc-card bad mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Freshness trade-off — cached values may be older until expiry or removal</div>
</div>
<!--
<div dir="rtl" lang="fa">

الگوی ⁨Cache-Aside⁩ را قدم‌به‌قدم بگویید. اول اپلیکیشن ⁨Cache⁩ را می‌خواند. اگر ⁨Hit⁩ بود، همان را برمی‌گرداند. اگر ⁨Miss⁩ بود، از پایگاه منبع می‌خواند و با ⁨TTL⁩ در ⁨Cache⁩ می‌گذارد.

معامله‌ی تازگی را صریح بگویید: مقدار کش‌شده ممکن است از پایگاه قدیمی‌تر باشد تا منقضی شود یا حذف شود. سرعت در برابر تازگی؛ این همان ⁨Trade-off⁩ مرکزی ⁨Cache⁩ است. اسلاید بعد دو مورد کاربردی کلاسیک را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Direct Access</div>

# Sessions and Shopping Carts

<div class="sc-lead" style="font-size: 0.88rem">Temporary data can expire — identity maps straight to a value.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.9rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Session</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-2">
<rect x="10" y="20" width="150" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="85" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Session ID</text>
<path d="M170 45 H220" stroke="#5eead4" stroke-width="2"/>
<polygon points="220,40 232,45 220,50" fill="#5eead4"/>
<rect x="240" y="20" width="150" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="315" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">session data</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.9rem">
<div class="sc-chip gold" style="font-size: 0.55rem">Cart</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-2">
<rect x="10" y="20" width="150" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="85" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">User ID</text>
<path d="M170 45 H220" stroke="#7dd3fc" stroke-width="2"/>
<polygon points="220,40 232,45 220,50" fill="#7dd3fc"/>
<rect x="240" y="20" width="150" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="315" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">cart contents</text>
</svg>
</div>
</div>

<div class="sc-card good mt-3" style="padding: 0.5rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Temporary data can expire</div>
</div>
<!--
<div dir="rtl" lang="fa">

نشست و سبد خرید برای دسترسی مستقیم با کلید عالی‌اند: ⁨Session ID → session data⁩ و ⁨User ID → cart contents⁩. اپلیکیشن معمولاً شناسه را از قبل دارد و فقط همان مقدار را می‌خواهد—نه گزارش پیچیده.

این داده اغلب موقت است و می‌تواند منقضی شود؛ پس ⁨TTL⁩ با طبیعت کار جور است. در اسلاید بعد، شمارنده‌های اتمی و محدودیت نرخ را می‌بینیم که باز هم حول یک کلید معلوم می‌چرخند.

</div>
-->

---
layout: default
class: sc
section: Counters
---

<div class="sc-kicker">Atomic Ops</div>

# Atomic Counters and Rate Limits

<div class="sc-lead" style="font-size: 0.86rem">Key: user + time window · Atomic increment · Count ≤ limit? Allow : Reject (429)</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="30" y="40" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="110" y="76" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Request</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<path d="M200 70 H250" stroke="#5eead4" stroke-width="2"/>
<polygon points="250,65 262,70 250,75" fill="#5eead4"/>
<rect x="270" y="30" width="220" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="380" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Atomic increment</text>
<text x="380" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">user + window</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<path d="M500 70 H550" stroke="#f4c14a" stroke-width="2"/>
<polygon points="550,65 562,70 550,75" fill="#f4c14a"/>
<rect x="570" y="15" width="150" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="645" y="46" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Allow</text>
<rect x="570" y="80" width="150" height="50" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171"/>
<text x="645" y="111" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Reject 429</text>
</g>
</svg>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#d5e0ee; font-weight:600">Other fits: feature flags · configuration · leaderboards · reset tokens · one-time codes</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید را از کاربر به‌علاوه‌ی پنجره‌ی زمانی بسازید و شمارنده را اتمی افزایش دهید. اگر تعداد از حد کمتر یا مساوی بود اجازه بدهید؛ وگرنه ⁨429⁩. اتمی‌بودن مهم است: اگر دو درخواست هم‌زمان مقدار را بخوانند و جداگانه بنویسند، شمارش از دست می‌رود—مثال ⁨Race Condition⁩ منبع را همین‌جا بگویید.

با کلیک موارد دیگر مناسب را فهرست کنید: ⁨Feature Flag⁩، پیکربندی، ⁨Leaderboard⁩، توکن بازیابی، و کد یک‌بارمصرف. همه حول کلید معلوم‌اند. بعد سراغ تصمیم ماندگاری می‌رویم: حافظه یا دیسک؟

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">Storage Choice</div>

# In-Memory vs Persistent Stores

<div class="sc-lead" style="font-size: 0.82rem">Cache or source of truth? Durability changes the product and the settings.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.5rem">In-memory</div>
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Fast · memory costs more · restart risk</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Examples: Redis · Memcached</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Persistent</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Durable · usually slower</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Examples: DynamoDB · RocksDB · etcd</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="15" width="180" height="85" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="110" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Memory</text>
<text x="110" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">live data</text>
<path d="M210 55 H250" stroke="#f4c14a" stroke-width="2"/>
<rect x="260" y="10" width="200" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="360" y="36" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">RDB snapshot</text>
<rect x="260" y="60" width="200" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="360" y="86" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">AOF log</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="500" y="8" width="400" height="30" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="700" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">RDB: periodic · fast restart · may lose recent writes</text>
<rect x="500" y="44" width="400" height="30" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
<text x="700" y="64" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">AOF: every change · safer · more disk · slower recovery</text>
<rect x="500" y="80" width="400" height="30" rx="8" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="700" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Both: practical compromise</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تصمیم ماندگاری را باز کنید: ⁨In-memory⁩ سریع است، حافظه گران‌تر است، و با ری‌استارت خطر از دست رفتن داده دارد—مثل ⁨Redis⁩ و ⁨Memcached⁩. ⁨Persistent⁩ بادوام‌تر است و معمولاً کندتر—مثل ⁨DynamoDB⁩، ⁨RocksDB⁩ و ⁨etcd⁩. سؤال کلیدی: ⁨Cache⁩ است یا منبع حقیقت؟

برای ⁨Redis⁩ سه حالت ماندگاری منبع را بگویید: ⁨RDB⁩ اسنپ‌شات دوره‌ای با ری‌استارت سریع ولی احتمال از دست رفتن نوشتن‌های بعد از اسنپ‌شات؛ ⁨AOF⁩ ثبت هر تغییر با امنیت بیشتر، دیسک بیشتر و بازیابی کندتر؛ و هر دو به‌عنوان مصالحه‌ی عملی. این انتخاب روی تنظیمات ماندگاری و سیاست ⁨Eviction⁩ هم اثر می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Internals
---

<div class="sc-kicker">On One Machine</div>

# Internal Structures: Hash Tables, LSM Trees, B-Trees

<div class="sc-lead" style="font-size: 0.82rem">Point lookup vs range scan — structure decides what is cheap.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.6rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Hash table</div>
<svg viewBox="0 0 260 70" class="sc-svg mt-1">
<rect x="10" y="15" width="50" height="40" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="35" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:11px">k</text>
<path d="M65 35 H95" stroke="#5eead4" stroke-width="1.6"/>
<rect x="95" y="10" width="40" height="20" rx="4" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c"/>
<rect x="145" y="10" width="40" height="20" rx="4" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="195" y="10" width="40" height="20" rx="4" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c"/>
<rect x="95" y="40" width="40" height="20" rx="4" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c"/>
<rect x="145" y="40" width="40" height="20" rx="4" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c"/>
<rect x="195" y="40" width="40" height="20" rx="4" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c"/>
</svg>
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700">O(1) average point lookup</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">No efficient range scan</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.6rem">
<div class="sc-chip gold" style="font-size: 0.5rem">LSM Tree</div>
<svg viewBox="0 0 260 70" class="sc-svg mt-1">
<rect x="20" y="8" width="220" height="16" rx="4" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<rect x="40" y="30" width="180" height="14" rx="4" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<rect x="60" y="50" width="140" height="14" rx="4" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
</svg>
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Fast disk writes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Range scans</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.6rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">B-Tree</div>
<svg viewBox="0 0 260 70" class="sc-svg mt-1">
<rect x="100" y="5" width="60" height="18" rx="4" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/>
<rect x="30" y="40" width="60" height="18" rx="4" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="100" y="40" width="60" height="18" rx="4" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="170" y="40" width="60" height="18" rx="4" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<path d="M130 23 V40" stroke="#7dd3fc" stroke-width="1.4"/>
<path d="M60 40 V28 H200 V40" stroke="#7dd3fc" stroke-width="1.4" fill="none"/>
</svg>
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">Predictable disk reads</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Range scans</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

روی یک ماشین، ⁨Hash Table⁩ برای جستجوی نقطه‌ای میانگین ⁨O(1)⁩ می‌دهد، ولی ⁨Range Scan⁩ کارآمد ندارد. ساختارهای دیسک‌محور مثل ⁨LSM Tree⁩ نوشتن سریع روی دیسک و اسکن بازه‌ای می‌دهند؛ ⁨B-Tree⁩ خواندن دیسک قابل‌پیش‌بینی و باز هم اسکن بازه‌ای.

نتیجه‌ی مرتب‌بودن را بگویید: وقتی داده روی دیسک مرتب نگه داشته می‌شود، اسکن بازه‌ای ممکن می‌شود؛ در جدول درهم‌سازی کلاسیک این مسیر ارزان نیست. انتخاب ساختار داخلی همان انتخاب الگوی دسترسی است. بعد کلیدهای خوب را طراحی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Naming</div>

# Designing Good Keys

<div class="sc-lead" style="font-size: 0.86rem">Structured · Predictable · Composite when needed · Keep keys and values small</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Prefixes</div>
<div class="mt-2 sc-mono" style="font-size: 0.78rem; color:#99f6e4; line-height: 1.55">
user:42:profile<br>
user:42:settings<br>
user:42:prefs
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.68rem">Related names grouped by prefix</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Composite · DynamoDB</div>
<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr><th>Partition · user_id</th><th>Sort · order_date</th></tr>
</thead>
<tbody>
<tr><td>42</td><td>2024-01-10</td></tr>
<tr><td>42</td><td>2024-03-02</td></tr>
<tr><td>42</td><td>2024-06-18</td></tr>
</tbody>
</table>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">One user · many order dates</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلیدهای ساخت‌یافته مثل ⁨user:42:profile⁩ برخورد را کم می‌کنند و دیباگ را ساده‌تر می‌کنند. کلید باید قابل‌پیش‌بینی باشد: از اطلاعاتی که از قبل دارید ساخته شود، نه از چیزی که هنوز باید جستجو کنید.

کلید ترکیبی را با مثال ⁨DynamoDB⁩ بگویید: ⁨Partition Key⁩ برابر ⁨user_id⁩ و ⁨Sort Key⁩ برابر ⁨order_date⁩ تا سفارش‌های یک کاربر را بر اساس تاریخ ببینید. و کوتاه بگویید کلید یا مقدار خیلی بزرگ هزینه دارد—حافظه، شبکه، و دیسک. بعد ⁨TTL⁩ و ⁨Eviction⁩.

</div>
-->

---
layout: default
class: sc
section: Eviction
---

<div class="sc-kicker">Lifecycle</div>

# TTL and Eviction

<div class="sc-lead" style="font-size: 0.84rem">TTL expires automatically · LRU frees memory under pressure</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<line x1="60" y1="50" x2="860" y2="50" stroke="#2a3f5c" stroke-width="3"/>
<circle cx="120" cy="50" r="10" fill="#5eead4"/>
<text x="120" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">set + TTL</text>
<circle cx="480" cy="50" r="10" fill="#f4c14a"/>
<text x="480" y="28" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">still valid</text>
<circle cx="800" cy="50" r="10" fill="#fb7185"/>
<text x="800" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">expired</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">TTL: automatic expiry</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Memory full → eviction</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">LRU: least recently used leaves first</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.65rem">
<div class="sc-mono" style="font-size: 0.68rem; color:#d5e0ee; line-height: 1.45">
<span style="color:#99f6e4">allkeys-lru</span> · any key, LRU<br>
<span style="color:#bae6fd">allkeys-lfu</span> · any key, LFU<br>
<span style="color:#fde68a">volatile-lru / volatile-ttl</span> · only TTL keys<br>
<span style="color:#fecaca">noeviction</span> · refuse writes when full
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨TTL⁩ را از ⁨Eviction⁩ جدا کنید: ⁨TTL⁩ انقضای خودکار روی کلید است؛ ⁨Eviction⁩ وقتی حافظه پر می‌شود کلید را بیرون می‌کند—مثلاً با ⁨LRU⁩. سیاست درست به نقش فروشگاه بستگی دارد: ⁨Cache⁩ در برابر فروشگاه اصلی.

سیاست‌ها را کوتاه بخوانید: ⁨allkeys-lru⁩ و ⁨allkeys-lfu⁩ روی همه‌ی کلیدها؛ ⁨volatile-lru⁩ و ⁨volatile-ttl⁩ فقط روی کلیدهایی که ⁨TTL⁩ دارند؛ ⁨noeviction⁩ وقتی پر است نوشتن را رد می‌کند. انتخاب سیاست باید با نقش داده جور باشد. بعد سراغ مقیاس افقی می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Partitioning
---

<div class="sc-kicker">Sharding</div>

# Partitioning: The Hash-Modulo Problem

<div class="sc-lead" style="font-size: 0.86rem"><span class="sc-mono">node = hash(key) % N</span> — adding or removing a node changes many mappings</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="230" y="22" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">N = 4</text>
<rect x="40" y="40" width="90" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="85" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">N0</text>
<rect x="145" y="40" width="90" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="190" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">N1</text>
<rect x="250" y="40" width="90" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="295" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">N2</text>
<rect x="355" y="40" width="90" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="400" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">N3</text>
<text x="230" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">keys mapped by hash % 4</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M470 80 H520" stroke="#fb7185" stroke-width="2"/>
<polygon points="520,75 532,80 520,85" fill="#fb7185"/>
<text x="720" y="22" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">N = 5</text>
<rect x="550" y="40" width="70" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="585" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">N0</text>
<rect x="630" y="40" width="70" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="665" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">N1</text>
<rect x="710" y="40" width="70" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="745" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">N2</text>
<rect x="790" y="40" width="70" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="825" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">N3</text>
<rect x="670" y="110" width="70" height="50" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="705" y="140" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">N4</text>
<text x="720" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">4 → 5 nodes: about 80% of keys move</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

چون کلیدها از هم مستقل‌اند، شاردینگ طبیعی است: ⁨node = hash(key) % N⁩. تا وقتی ⁨N⁩ ثابت است، مسیر پایدار می‌ماند. مشکل وقتی است که نود اضافه یا کم می‌کنید؛ باقی‌مانده‌ی پیمانه‌ای عوض می‌شود و نگاشت خیلی از کلیدها می‌پرد.

عدد منبع را بگویید: از چهار نود به پنج نود، حدود هشتاد درصد کلیدها جابه‌جا می‌شوند. هزینه‌ی جابه‌جایی داده و miss زیاد است. اسلاید بعد راه‌حل‌هایی مثل ⁨Consistent Hashing⁩ و ⁨Hash Slot⁩ را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Stable Placement</div>

# Consistent Hashing, Hash Slots, and Hash Tags

<div class="sc-lead" style="font-size: 0.8rem">Consistent hashing: keys move to the next node clockwise · Redis Cluster: 16,384 hash slots</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.4rem 0.55rem">
<svg viewBox="0 0 400 190" class="sc-svg">
<circle cx="200" cy="95" r="70" fill="none" stroke="#2a3f5c" stroke-width="3"/>
<circle cx="200" cy="25" r="12" fill="rgba(94,234,212,0.3)" stroke="#5eead4"/>
<text x="200" y="29" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">A</text>
<circle cx="270" cy="95" r="12" fill="rgba(94,234,212,0.3)" stroke="#5eead4"/>
<text x="270" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">B</text>
<circle cx="200" cy="165" r="12" fill="rgba(94,234,212,0.3)" stroke="#5eead4"/>
<text x="200" y="169" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">C</text>
<circle cx="130" cy="95" r="12" fill="rgba(94,234,212,0.3)" stroke="#5eead4"/>
<text x="130" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">D</text>
<circle cx="235" cy="40" r="6" fill="#f4c14a"/>
<text x="255" y="44" fill="#fde68a" style="font-size:10px">k1</text>
<path d="M300 50 Q330 95 300 140" stroke="#f4c14a" stroke-width="1.6" fill="none"/>
<polygon points="295,135 300,148 308,136" fill="#f4c14a"/>
<text x="200" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">clockwise</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Redis Cluster</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">16,384 hash slots</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Slots allocated across nodes</div>
<svg viewBox="0 0 360 50" class="sc-svg mt-2">
<rect x="10" y="10" width="110" height="30" rx="6" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="65" y="30" text-anchor="middle" fill="#99f6e4" style="font-size:11px">0–5460</text>
<rect x="125" y="10" width="110" height="30" rx="6" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="180" y="30" text-anchor="middle" fill="#fde68a" style="font-size:11px">5461–10922</text>
<rect x="240" y="10" width="110" height="30" rx="6" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="295" y="30" text-anchor="middle" fill="#bae6fd" style="font-size:11px">10923–16383</text>
</svg>
<div v-click class="mt-2 sc-mono" style="font-size: 0.72rem; color:#e9d5ff">
user:&#123;42&#125;:profile · user:&#123;42&#125;:cart<br>
<span style="color:#93a6bd">only the part inside &#123;&#125; is hashed</span>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در ⁨Consistent Hashing⁩ کلیدها روی حلقه می‌نشینند و با اضافه شدن نود، فقط کلیدهای بخش خودش به نود جدید می‌روند—حرکت به نود بعدی در جهت عقربه‌های ساعت. منبع این ایده را به سیستم‌های ⁨Dynamo⁩ وصل کنید.

⁨Redis Cluster⁩ به‌جای حلقه‌ی ساده، ⁨16,384 hash slot⁩ دارد و اسلات‌ها بین نودها تقسیم می‌شوند. با کلیک ⁨Hash Tag⁩ را بگویید: فقط بخش داخل ⁨{}⁩ هش می‌شود تا کلیدهای مرتبط مثل پروفایل و سبد در یک اسلات بمانند. این مسیر مقیاس را پایدارتر می‌کند؛ بعد تکرار برای دسترس‌پذیری.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Availability</div>

# Primary-Replica Replication

<div class="sc-lead" style="font-size: 0.86rem">Write to primary · Copy to replicas · Replica may be promoted if primary fails</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="80" width="130" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="105" y="116" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M180 105 H250" stroke="#34d399" stroke-width="2.2"/>
<polygon points="250,100 262,105 250,110" fill="#34d399"/>
<text x="215" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">write</text>
<rect x="270" y="70" width="180" height="80" rx="14" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2"/>
<text x="360" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Primary</text>
<text x="360" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">accepts writes</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M450 90 H520" stroke="#5eead4" stroke-width="2"/>
<path d="M450 120 H520" stroke="#5eead4" stroke-width="2"/>
<rect x="530" y="30" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="610" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Replica</text>
<text x="610" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">copy</text>
<rect x="530" y="130" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="610" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Replica</text>
<text x="610" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">copy</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M105 80 V40 H610 V30" stroke="#f4c14a" stroke-width="1.8" fill="none" stroke-dasharray="5 3"/>
<text x="340" y="30" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">optional read · may lag</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مدل ⁨Primary-Replica⁩ را توضیح دهید: نوشتن به ⁨Primary⁩ می‌رود و به ⁨Replica⁩ها کپی می‌شود. اگر ⁨Primary⁩ از کار بیفتد، یک ⁨Replica⁩ می‌تواند ارتقا پیدا کند. این مدل دسترس‌پذیری را بالا می‌برد.

با کلیک مسیر خواندن اختیاری از ⁨Replica⁩ را نشان دهید و بگویید ممکن است عقب بماند. تازگی خواندن در برابر ظرفیت خواندن—همان ⁨Trade-off⁩ تکرار. اسلاید بعد مدل بدون رهبر و ⁨Quorum⁩ را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Quorum
---

<div class="sc-kicker">Consistency</div>

# Leaderless Quorums and Consensus

<div class="sc-lead" style="font-size: 0.78rem">N = replicas · W = write confirmations · R = read responses · R + W &gt; N → overlap with a latest write</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="160" y="20" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">N = 3 · W = 2 · R = 2</text>
<rect x="40" y="35" width="100" height="70" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="90" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">R1</text>
<text x="90" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px">v2</text>
<rect x="160" y="35" width="100" height="70" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="210" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">R2</text>
<text x="210" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px">v2</text>
<rect x="280" y="35" width="100" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="330" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">R3</text>
<text x="330" y="85" text-anchor="middle" fill="#fecaca" style="font-size:12px">v1 stale</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="430" y="35" width="450" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="655" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Read hits R1 (v2) + R3 (v1)</text>
<text x="655" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">overlap still sees the latest write</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.7rem; color:#99f6e4; font-weight:700">Primary-replica</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem">Redis</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.7rem; color:#fde68a; font-weight:700">Leaderless quorum</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem">Dynamo · Cassandra</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.7rem; color:#bae6fd; font-weight:700">Consensus</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem">etcd · Raft</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

شرط هم‌پوشانی را با مثال بگویید: ⁨N=3⁩، ⁨W=2⁩، ⁨R=2⁩. نوشتن روی دو رپلیکا تأیید می‌شود؛ خواندن از دو رپلیکا جواب می‌گیرد. حتی اگر یکی ⁨v1⁩ کهنه باشد و یکی ⁨v2⁩، هم‌پوشانی باعث می‌شود آخرین نوشتن دیده شود—چون ⁨R + W &gt; N⁩.

معامله‌ی تأخیر و سازگاری را بگویید، و ⁨etcd⁩ را با ⁨Consensus⁩ از نوع ⁨Raft⁩ طبق منبع جدا کنید. هشدار منبع را هم بگویید: اجازه‌ی کهنه یا مالکیت قفل خطرناک‌تر از کش کهنه‌ی صفحه‌ی محصول است. بعد محدودیت‌های پرس‌وجو را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Boundaries</div>

# Limitations: Queries, Joins, and Transactions

<div class="sc-lead" style="font-size: 0.8rem">Efficient lookup is by key · No joins · Transactions are limited</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.45rem 0.65rem">
<div class="sc-chip teal" style="font-size: 0.48rem">Secondary key</div>
<div class="sc-mono mt-1" style="font-size: 0.72rem; color:#99f6e4; line-height: 1.45">
user:42 → &#123;name, country:India&#125;<br>
country:India → [42, 77, 105]
</div>
<div v-click class="mt-2" style="font-size: 0.68rem; color:#fde68a; font-weight:700">Country change → update both keys</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.55rem">
<table class="sc-table" style="font-size: 0.64rem">
<thead>
<tr><th>Good fit</th><th>Poor fit</th></tr>
</thead>
<tbody>
<tr><td>Get session by ID</td><td>Search by browser/city</td></tr>
<tr><td>Get cart</td><td>Join with orders/payments</td></tr>
<tr><td>Increment a counter</td><td>Analytics across users</td></tr>
</tbody>
</table>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جستجوی کارآمد با کلید است؛ اسکن همه‌ی مقادیر گران است. اگر بخواهید با کشور پیدا کنید، باید خودتان ایندکس ثانویه نگه دارید—مثل ⁨country:India → [42, 77, 105]⁩—و وقتی کشور کاربر عوض می‌شود هر دو کلید را به‌روز کنید.

⁨Join⁩ نیست؛ جوین را اپلیکیشن باید بسازد. تراکنش‌ها محدودند: عملیات اتمی تک‌کلید یا تراکنش محدود چندکلید، نه انعطاف پایگاه رابطه‌ای. جدول خوب/بد را سریع بگویید و بروید سراغ ⁨Hot Key⁩.

</div>
-->

---
layout: default
class: sc
section: Hot Keys
---

<div class="sc-kicker">Skew</div>

# Hot Keys

<div class="sc-lead" style="font-size: 0.86rem">Partitioning spreads different keys — one popular key can still overload one node</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="40" y="20" width="120" height="90" rx="12" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2"/>
<text x="100" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Node A</text>
<text x="100" y="72" text-anchor="middle" fill="#fecaca" style="font-size:11px">OVERLOADED</text>
<text x="100" y="94" text-anchor="middle" fill="#fde68a" style="font-size:10px" class="sc-mono">post:celeb</text>
<rect x="200" y="35" width="100" height="60" rx="10" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c"/>
<text x="250" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Node B</text>
<rect x="330" y="35" width="100" height="60" rx="10" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c"/>
<text x="380" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Node C</text>
<path d="M20 40 Q30 65 40 55" stroke="#fb7185" stroke-width="1.5" fill="none"/>
<path d="M20 65 H40" stroke="#fb7185" stroke-width="1.5"/>
<path d="M20 90 Q30 70 40 85" stroke="#fb7185" stroke-width="1.5" fill="none"/>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="500" y="20" width="120" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="560" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Local cache</text>
<rect x="640" y="20" width="120" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="700" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Key splitting</text>
<text x="700" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:10px">sum buckets</text>
<rect x="780" y="20" width="120" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="840" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Read replicas</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Partitioning⁩ کلیدهای مختلف را پخش می‌کند، ولی یک کلید خیلی محبوب—مثل پست سلبریتی—همه‌ی خواندن‌ها را به یک نود می‌فرستد و بقیه بیکار می‌مانند. این همان ⁨Hot Key⁩ است.

سه راه‌حل منبع را بگویید: ⁨Local Cache⁩ نزدیک اپلیکیشن؛ ⁨Key Splitting⁩ یعنی شمارنده‌ی داغ را به چند سطل بشکنید و موقع نیاز جمع بزنید؛ و ⁨Read Replica⁩ برای پخش خواندن. شاردینگ به‌تنهایی این skew را حل نمی‌کند. بعد محصولات رایج را مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Products
---

<div class="sc-kicker">Landscape</div>

# Popular Key-Value Stores

<div class="sc-lead" style="font-size: 0.78rem">Same model — different choices on memory, durability, and consistency</div>

<table class="sc-table mt-1" style="font-size: 0.68rem">
<thead>
<tr>
<th style="width:18%">Store</th>
<th style="width:34%">Character</th>
<th>Common fits</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">Redis</td>
<td>In-memory · rich structures</td>
<td>Caching · sessions · leaderboards · rate limiting</td>
</tr>
<tr>
<td style="color:#bae6fd; font-weight:700">Memcached</td>
<td>Simple · multi-threaded in-memory cache</td>
<td>Straightforward value storage and retrieval</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">DynamoDB</td>
<td>Managed · durable key-value/document</td>
<td>Predictable performance at large scale</td>
</tr>
<tr>
<td style="color:#e9d5ff; font-weight:700">RocksDB</td>
<td>Embeddable storage engine</td>
<td>Used inside other databases and services</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700">etcd</td>
<td>Strongly consistent key-value</td>
<td>Configuration · discovery · coordination</td>
</tr>
</tbody>
</table>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Redis and Valkey: similar commands and behavior for most cache use cases</div>
<div class="sc-card-sub mt-1" style="font-size: 0.64rem">Redis license changed in 2024 · Linux Foundation started Valkey from the last BSD-licensed version</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول را سریع مرور کنید: ⁨Redis⁩ حافظه‌محور با ساختارهای غنی؛ ⁨Memcached⁩ کش ساده‌ی چندنخی؛ ⁨DynamoDB⁩ مدیریت‌شده و بادوام؛ ⁨RocksDB⁩ موتور توکار؛ ⁨etcd⁩ سازگار قوی برای پیکربندی و هماهنگی. مدل مشترک ⁨Key-Value⁩ به معنی انتخاب یکسان برای حافظه، ماندگاری، یا سازگاری نیست.

یادداشت ⁨Redis⁩ و ⁨Valkey⁩ را دقیق و کوتاه بگویید: مجوز ⁨Redis⁩ در ۲۰۲۴ عوض شد؛ ⁨Linux Foundation⁩ پروژه‌ی ⁨Valkey⁩ را به‌عنوان فورک جامعه‌محور از آخرین نسخه‌ی ⁨BSD⁩ شروع کرد؛ و برای بیشتر کاربردهای ⁨Cache⁩ رفتار و فرمان‌ها مشابه‌اند. بعد تصمیم عملی انتخاب.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">When</div>

# When to Use a Key-Value Store

<div class="sc-lead" style="font-size: 0.82rem">Choose from the access pattern — not from the buzzword.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="320" y="10" width="280" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="460" y="36" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Do you know the key?</text>
<path d="M320 50 V70 H160 V85" stroke="#5eead4" stroke-width="1.8" fill="none"/>
<path d="M600 50 V70 H760 V85" stroke="#f4c14a" stroke-width="1.8" fill="none"/>
<rect x="40" y="90" width="240" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="160" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Key-value store</text>
<rect x="640" y="90" width="240" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="760" y="120" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Relational / document</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card good" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:700">Good fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Known keys · low latency · many simple reads/writes</div>
</div>
<div class="sc-card bad" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.72rem; color:#fecaca; font-weight:700">Poor fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Search/filter by values · joins · ad hoc reports</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.72rem; color:#bae6fd; font-weight:700">Common pattern</div>
<div class="sc-card-sub mt-1" style="font-size: 0.66rem">Relational source of truth + key-value cache</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فصل را به انتخاب عملی تبدیل کنید: وقتی کلید را می‌دانید، تأخیر کم می‌خواهید، و خواندن/نوشتن ساده زیاد دارید، ⁨Key-Value⁩ خوب است. وقتی باید با مقدار جستجو و فیلتر کنید، جوین بزنید، یا گزارش موردی بسازید، مدل رابطه‌ای یا سندی مناسب‌تر است.

الگوی رایج را بگویید: پایگاه رابطه‌ای به‌عنوان منبع حقیقت، به‌همراه ⁨Cache⁩ از نوع ⁨Key-Value⁩. اسلاید آخر معامله‌ی مرکزی را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Key-Value Stores: The Core Trade-Off

<div class="sc-lead" style="font-size: 0.84rem">Fast, predictable access by key — limited discovery by value</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.55rem 0.7rem; text-align: center">
<div class="sc-chip teal" style="font-size: 0.5rem">Access</div>
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Fast, predictable access by key</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.7rem; text-align: center">
<div class="sc-chip gold" style="font-size: 0.5rem">Scale</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Partitioning scales keys; hot keys need extra care</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.7rem; text-align: center">
<div class="sc-chip bad" style="font-size: 0.5rem">Limit</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Limited discovery by value</div>
</div>
</div>

<div v-click class="sc-card good mt-3" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:700">What is the key, and what must happen when it is missing, stale, or unavailable?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی بدون ادعای تازه: دسترسی سریع و قابل‌پیش‌بینی با کلید؛ کشف محدود با مقدار؛ ⁨Partitioning⁩ کلیدها را مقیاس می‌کند ولی ⁨Hot Key⁩ مراقبت اضافه می‌خواهد. تکرار و ⁨Quorum⁩ دسترس‌پذیری و سازگاری را تنظیم می‌کنند؛ ماندگاری نقش ⁨Cache⁩ یا منبع حقیقت را مشخص می‌کند.

با کلیک سؤال پایانی را به‌عنوان تمرین بازتاب بخوانید: کلید چیست، و وقتی غایب، کهنه، یا در دسترس نیست چه باید رخ دهد؟ ممنون که تا پایان همراه بودید.

</div>
-->
