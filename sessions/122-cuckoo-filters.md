---
theme: default
title: Cuckoo Filters
info: |
  Cuckoo Filters — System Design Fundamentals, Session 122.
  A Persian-narrated educational video on space-efficient membership
  with native deletion: fingerprints, partial-key cuckoo hashing via XOR,
  eviction chains, lookups and deletes, false positives, and when to
  choose cuckoo over Bloom or counting Bloom filters.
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
  ogTitle: Cuckoo Filters
  ogDescription: Fast membership checks with native deletion
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 122</div>
<h1 style="font-size: 3rem; line-height: 1.02">Cuckoo Filters</h1>
<div class="mt-3 text-xl muted leading-snug">Fast Membership with Deletion</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Definitely not vs Possibly</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Compact like a Bloom filter</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Supports native deletion</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 310" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="16" y="20" width="210" height="260" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="121" y="52" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Bloom filter</text>
    <text x="121" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Shared bits</text>
    <rect x="36" y="110" width="16" height="28" rx="3" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="56" y="110" width="16" height="28" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
    <rect x="76" y="110" width="16" height="28" rx="3" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="96" y="110" width="16" height="28" rx="3" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="116" y="110" width="16" height="28" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
    <rect x="136" y="110" width="16" height="28" rx="3" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="156" y="110" width="16" height="28" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
    <rect x="176" y="110" width="16" height="28" rx="3" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <text x="121" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No safe deletion</text>
    <rect x="40" y="205" width="162" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="121" y="232" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Clear bits → risk FN</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="254" y="20" width="210" height="260" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="359" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Cuckoo filter</text>
    <text x="359" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Fingerprints in slots</text>
    <rect x="280" y="105" width="70" height="52" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="315" y="127" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">17</text>
    <text x="315" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:10px">slot</text>
    <rect x="368" y="105" width="70" height="52" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="403" y="127" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">42</text>
    <text x="403" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:10px">slot</text>
    <text x="359" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Discrete entries</text>
    <rect x="278" y="205" width="162" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="359" y="232" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Deletion enabled</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی <bdi dir="ltr">Cuckoo Filters</bdi>. در سیستم‌های بزرگ فقط پرسش «آیا این آیتم را دیده‌ایم؟» کافی نیست—گاهی باید آیتم را بعداً حذف کنیم. <bdi dir="ltr">Bloom filter</bdi> برای عضویت سریع عالی است، اما حذف امن ندارد چون بیت‌ها بین آیتم‌ها مشترک‌اند.

روی اسلاید تفاوت را ببینید: بلوم بیت‌های مشترک دارد و پاک‌کردنشان خطر <bdi dir="ltr">false negative</bdi> می‌سازد. <bdi dir="ltr">Cuckoo filter</bdi> اثرانگشت کوتاه را در اسلات‌های جدا نگه می‌دارد، همان سؤال «قطعاً نیست / شاید» را جواب می‌دهد، و حذف بومی دارد. امروز اثرانگشت، <bdi dir="ltr">XOR</bdi>، <bdi dir="ltr">eviction</bdi>، جست‌وجو و حذف را قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Problem</div>
<h1 style="font-size:1.75rem">When Deleted Accounts Accumulate</h1>
<div class="sc-lead">1 billion users · In-memory Bloom filter · Deleted username should become available</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="40" width="200" height="200" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="130" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">User deletes account</text>
    <text x="130" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">username freed</text>
    <text x="130" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Should leave the filter</text>
    <text x="130" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">1B users in memory</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="250" :y1="140" :x2="320" :y2="140" color="#3a4d68" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="330" y="40" width="260" height="200" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="460" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Bloom filter bits</text>
    <rect x="360" y="110" width="28" height="36" rx="5" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="396" y="110" width="28" height="36" rx="5" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <rect x="432" y="110" width="28" height="36" rx="5" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="468" y="110" width="28" height="36" rx="5" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <rect x="504" y="110" width="28" height="36" rx="5" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <rect x="540" y="110" width="28" height="36" rx="5" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <text x="460" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Cannot clear bits safely</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Shared with other users</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <ScArrow :x1="610" :y1="140" :x2="680" :y2="140" color="#3a4d68" :width="2" />
    <rect x="690" y="70" width="200" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="790" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Possibly taken</text>
    <text x="790" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Available names</text>
    <text x="790" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still look occupied</text>
  </g>
</svg>

<!--
<div dir="rtl">

فرض کنید یک میلیارد کاربر دارید و روی هر سرور اپلیکیشن یک <bdi dir="ltr">Bloom filter</bdi> در حافظه نگه می‌دارید تا ببینید نام کاربری گرفته شده یا نه. اگر فیلتر بگوید قطعاً نیست، جست‌وجوی دیتابیس را رد می‌کنید.

مشکل وقتی شروع می‌شود که کاربر حساب را حذف می‌کند و نام باید آزاد شود. بلوم حذف ندارد: هر نام چند بیت را روشن می‌کند و همان بیت‌ها ممکن است مال دیگران هم باشند. اگر پاکشان کنید، ممکن است برای کاربر فعال <bdi dir="ltr">false negative</bdi> بسازید. پس نام‌های حذف‌شده در فیلتر می‌مانند و به‌مرور نام‌های آزاد به‌اشتباه «شاید گرفته‌شده» گزارش می‌شوند و پرس‌وجوی بیهوده زیاد می‌شود.

</div>
-->

---
layout: default
class: sc
section: Workarounds
---

<div class="sc-kicker">Workarounds</div>
<h1 style="font-size:1.7rem">The Usual Fixes &amp; Their Cost</h1>
<div class="sc-lead">We want deletion, low false positives, and Bloom-like memory</div>

<div class="sc-grid-2 mt-4" style="gap:0.85rem">
  <div class="sc-card" style="padding:1rem 1.1rem">
    <div class="sc-chip rose" style="font-size:0.7rem">Workaround 1</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Full rebuild from DB</div>
    <div class="sc-card-sub mt-3" style="line-height:1.55">Scan 1 billion rows every few hours · Filter goes stale between rebuilds</div>
  </div>
  <div class="sc-card" style="padding:1rem 1.1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Workaround 2</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Counting Bloom filter</div>
    <div class="sc-card-sub mt-3" style="line-height:1.55">~4-bit counters instead of bits · Roughly 4× memory for decrement deletes</div>
  </div>
</div>

<div class="sc-card good mt-4" style="padding:0.85rem 1.1rem; text-align:center">
  <div style="font-size:0.95rem; color:#a7f3d0; font-weight:700">Goal: clean deletion ≈ regular Bloom filter memory</div>
</div>

<!--
<div dir="rtl">

دو راه‌حل رایج وجود دارد. اول: هر چند ساعت فیلتر را از دیتابیس از نو بسازید. کار می‌کند، اما هر بار باید حدود یک میلیارد ردیف را اسکن کنید و بین بازسازی‌ها فیلتر کهنه می‌ماند.

دوم: <bdi dir="ltr">Counting Bloom filter</bdi>. به‌جای یک بیت، شمارنده‌ی کوچک—معمولاً حدود چهار بیت—می‌گذارید و با کم‌کردن شمارنده حذف می‌کنید؛ اما حافظه تقریباً چهار برابر می‌شود. ایده‌آل این است که حذف تمیز داشته باشیم، نرخ مثبت کاذب پایین بماند، و حافظه نزدیک بلوم معمولی باشد. همین کار <bdi dir="ltr">Cuckoo filter</bdi> است.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>
<h1 style="font-size:1.75rem">What Is a Cuckoo Filter?</h1>
<div class="sc-lead">Three core operations: Add, Check, Delete · Definitely not / Possibly</div>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Add</div>
    <div class="sc-card-sub mt-3">Place a fingerprint in a free slot</div>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Check</div>
    <div class="sc-card-sub mt-3">Possibly present, or definitely not</div>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.68rem">Delete</div>
    <div class="sc-card-sub mt-3">Clear that fingerprint’s slot</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3">
  <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Array of buckets · each with multiple slots · short numeric fingerprints</text>
  <g v-for="b in 4" :key="'bk'+b">
    <rect :x="60 + (b-1)*220" y="50" width="200" height="110" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text :x="160 + (b-1)*220" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Bucket {{ b-1 }}</text>
    <rect :x="78 + (b-1)*220" y="95" width="38" height="42" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect :x="124 + (b-1)*220" y="95" width="38" height="42" rx="6" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <rect :x="170 + (b-1)*220" y="95" width="38" height="42" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <rect :x="216 + (b-1)*220" y="95" width="38" height="42" rx="6" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
  </g>
</svg>

<!--
<div dir="rtl">

یک <bdi dir="ltr">Cuckoo filter</bdi> ساختار احتمالی برای عضویت است با سه عمل اصلی: <bdi dir="ltr">Add</bdi>، <bdi dir="ltr">Check</bdi> و <bdi dir="ltr">Delete</bdi>. جواب جست‌وجو مثل بلوم محتاطانه است: قطعاً نیست، یا شاید هست.

تفاوت کلیدی این است که به‌جای روشن‌کردن بیت‌های مشترک، اثرانگشت کوتاه هر آیتم را در اسلات‌های جدا ذخیره می‌کند. روی اسلاید جدولی از باکت‌ها را می‌بینید؛ هر باکت چند اسلات دارد. چون هر اثرانگشت یک ورود مجزا است، حذف همان اسلات ساده‌تر و تمیزتر از دست‌زدن به بیت‌های مشترک بلوم است.

</div>
-->

---
layout: default
class: sc
section: Origin
---

<div class="sc-kicker">Cuckoo Hashing</div>
<h1 style="font-size:1.7rem">Where the Name Comes From</h1>
<div class="sc-lead">Inspired by cuckoo birds · 2 candidate locations · Kick out → relocate</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="50" width="160" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="120" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">New key</text>
    <text x="120" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">wants a slot</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="220" :y1="100" :x2="300" :y2="100" color="#f4c14a" :width="2" />
    <text x="260" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">kick</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="310" y="40" width="220" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="420" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Location A</text>
    <text x="420" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">fp 17</text>
    <text x="420" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">resident displaced</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <ScArrow :x1="550" :y1="100" :x2="630" :y2="100" color="#5eead4" :width="2" />
    <rect x="640" y="40" width="240" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="760" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Location B</text>
    <text x="760" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">alternate position</text>
    <text x="760" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">displaced key moves here</text>
  </g>
  <g class="sc-in" style="--d:.6s">
    <rect x="120" y="200" width="680" height="60" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="238" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Each item has exactly two candidate nests · chain until an empty slot appears</text>
  </g>
</svg>

<!--
<div dir="rtl">

نام از پرنده‌ی فاخته می‌آید که تخم را در لانه‌ی دیگران می‌گذارد. در <bdi dir="ltr">cuckoo hashing</bdi> هر آیتم دقیقاً دو موقعیت کاندید دارد. اگر هر دو پر باشند، یکی از ساکنان را بیرون می‌اندازید—همان <bdi dir="ltr">eviction</bdi> یا kick—و آیتم بیرون‌افتاده به موقعیت جایگزینش منتقل می‌شود.

ممکن است زنجیره‌ای از جابه‌جایی‌ها پیش بیاید تا بالاخره اسلات خالی پیدا شود. همین ایده به فیلتر کوکو می‌رسد: اثرانگشت‌ها بین دو باکت کاندید جابه‌جا می‌شوند تا جا برای آیتم جدید باز شود.

</div>
-->

---
layout: default
class: sc
section: Fingerprints
---

<div class="sc-kicker">Fingerprints</div>
<h1 style="font-size:1.7rem">Space Savings vs. Collisions</h1>
<div class="sc-lead">Short hash (e.g. 8 or 12 bits) · 20-byte username → 1-byte fingerprint</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="50" width="240" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="160" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">alice</text>
    <text x="160" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">~20-byte username</text>
    <text x="160" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full key not stored</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="300" :y1="120" :x2="380" :y2="120" color="#3a4d68" :width="2" />
    <text x="340" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">hash</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="400" y="50" width="240" height="140" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="520" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">fingerprint</text>
    <text x="520" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:36px" font-weight="800">17</text>
    <text x="520" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1 byte · ~95% smaller</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="680" y="50" width="200" height="140" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="780" y="100" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Collision risk</text>
    <text x="780" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Different items</text>
    <text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">→ same fingerprint</text>
    <text x="780" y="175" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">false positives</text>
  </g>
  <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Shorter fingerprints save memory · identical hashes can mislead lookups</text>
</svg>

<!--
<div dir="rtl">

اثرانگشت یا <bdi dir="ltr">fingerprint</bdi> یک هش کوتاه از آیتم است—مثلاً ۸ یا ۱۲ بیت. به‌جای نگه‌داشتن نام کاربری ۲۰ بایتی، ممکن است فقط یک بایت اثرانگشت ذخیره کنید؛ تقریباً ۹۵ درصد صرفه‌جویی نسبت به کلید خام.

در مثال فصل، <bdi dir="ltr">alice</bdi> به اثرانگشت ۱۷ تبدیل می‌شود. هزینه این فشرده‌سازی این است که آیتم‌های متفاوت می‌توانند اثرانگشت یکسان بگیرند. همان برخوردها منبع <bdi dir="ltr">false positive</bdi> در فیلتر کوکو هستند: فیلتر می‌گوید «شاید هست» چون اثرانگشت مشابهی دیده، نه لزوماً همان آیتم.

</div>
-->

---
layout: default
class: sc
section: Buckets
---

<div class="sc-kicker">Buckets</div>
<h1 style="font-size:1.7rem">Two Candidate Positions</h1>
<div class="sc-lead">Typically 4 slots per bucket · Bucket 1 = hash(item) · Bucket 2 = Bucket 1 ⊕ hash(fp)</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="180" height="150" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">item</text>
    <text x="130" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">fp</text>
    <text x="130" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">short fingerprint</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="240" :y1="90" :x2="310" :y2="70" color="#5eead4" :width="2" />
    <ScArrow :x1="240" :y1="130" :x2="310" :y2="160" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="320" y="30" width="260" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="450" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bucket 1</text>
    <text x="450" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">hash(item)</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <rect x="320" y="140" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="450" y="178" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bucket 2</text>
    <text x="450" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Bucket 1 ⊕ hash(fp)</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="620" y="70" width="260" height="120" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="750" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Partial-key cuckoo</text>
    <text x="750" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Alternate needs only</text>
    <text x="750" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fp + current bucket</text>
  </g>
</svg>

<!--
<div dir="rtl">

هندسه‌ی فیلتر را ببینید: جدول باکت‌ها؛ هر باکت معمولاً چهار اسلات دارد. برای هر آیتم دو موقعیت کاندید محاسبه می‌شود. باکت اول از هش خود آیتم به‌دست می‌آید.

باکت دوم با فرمول <bdi dir="ltr">partial-key cuckoo hashing</bdi> ساخته می‌شود: باکت‌یک <bdi dir="ltr">XOR</bdi> هشِ اثرانگشت. نکته‌ی حیاتی این است که موقعیت جایگزین فقط از اثرانگشت و ایندکس باکت فعلی به‌دست می‌آید—نه از کلید اصلی. برای همین وقتی آیتم را بیرون می‌اندازیم، نیازی به نام کاربری نداریم. روی اسلاید بعد می‌بینیم چرا خودِ <bdi dir="ltr">XOR</bdi> این رفت‌وبرگشت را ممکن می‌کند.

</div>
-->

---
layout: default
class: sc
section: XOR
---

<div class="sc-kicker">XOR Trick</div>
<h1 style="font-size:1.7rem">Why XOR Enables Alternate Buckets</h1>
<div class="sc-lead">Applying the same value twice cancels out · Power-of-two bucket counts</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="40" width="380" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="250" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Bucket 2 = Bucket 1 ⊕ hash(fp)</text>
    <text x="250" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Forward direction</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="480" y="40" width="380" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="670" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Bucket 1 = Bucket 2 ⊕ hash(fp)</text>
    <text x="670" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same formula, reverse</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="180" y="160" width="560" height="90" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">XOR is its own inverse</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Move either way without the original item · buckets = power of two</text>
  </g>
</svg>

<!--
<div dir="rtl">

زیبایی <bdi dir="ltr">XOR</bdi> این است که وارون خودش است: اگر یک مقدار را دو بار با همان چیز <bdi dir="ltr">XOR</bdi> کنید، به حالت اول برمی‌گردید. پس از باکت‌یک به باکت‌دو می‌روید، و از باکت‌دو با همان فرمول به باکت‌یک.

فیلتر کلید اصلی را نگه نمی‌دارد؛ فقط اثرانگشت را دارد. با این خاصیت، از هر کدام از دو باکت که باشید، می‌توانید جایگزین را حساب کنید. برای اینکه ایندکس بعد از <bdi dir="ltr">XOR</bdi> در محدوده بماند، تعداد باکت‌ها را توان دو می‌گیرند.

</div>
-->

---
layout: default
class: sc
section: Insert
---

<div class="sc-kicker">Insert</div>
<h1 style="font-size:1.65rem">Inserting Items: Alice and Bob</h1>
<div class="sc-lead">8 buckets (0–7), 1 slot each · alice fp 17 → 1 &amp; 6 · bob fp 42 → 1 &amp; 3</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g>
    <g v-for="i in 8" :key="'lab'+i">
      <text :x="70 + (i-1)*110" y="36" text-anchor="middle" fill="#6d829b" style="font-size:12px" font-weight="700">{{ i-1 }}</text>
      <rect :x="40 + (i-1)*110" y="50" width="70" height="54" rx="10"
        fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" stroke-width="1.6" />
      <text :x="75 + (i-1)*110" y="85" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="700">·</text>
    </g>
  </g>
  <g v-click="1">
    <text x="460" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">alice (fp 17) → buckets 1 &amp; 6 · store in empty Bucket 1</text>
    <rect x="150" y="50" width="70" height="54" rx="10" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="2" />
    <text x="185" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">17</text>
    <rect x="700" y="50" width="70" height="54" rx="10" fill="none" stroke="#5eead4" stroke-width="2" stroke-dasharray="5 4" />
  </g>
  <g v-click="2">
    <text x="460" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">bob (fp 42) → buckets 1 &amp; 3 · Bucket 1 full → take empty Bucket 3</text>
    <rect x="370" y="50" width="70" height="54" rx="10" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="2" />
    <text x="405" y="85" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">42</text>
  </g>
  <g v-click="3">
    <rect x="160" y="210" width="600" height="60" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="248" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Both find an empty candidate slot · no eviction needed yet</text>
  </g>
</svg>

<!--
<div dir="rtl">

برای آموزش، جدولی با هشت باکت از صفر تا هفت و فقط یک اسلات در هر باکت فرض می‌کنیم. اول <bdi dir="ltr">alice</bdi> با اثرانگشت ۱۷: کاندیدها باکت ۱ و ۶ هستند. باکت ۱ خالی است، پس ۱۷ آنجا می‌نشیند.

بعد <bdi dir="ltr">bob</bdi> با اثرانگشت ۴۲: کاندیدها ۱ و ۳. باکت ۱ پر است، اما ۳ خالی است؛ پس ۴۲ در ۳ ذخیره می‌شود. تا اینجا هر دو بدون <bdi dir="ltr">eviction</bdi> جا پیدا کردند. اسلاید بعد می‌بینیم وقتی هر دو کاندید پر باشند چه می‌شود.

</div>
-->

---
layout: default
class: sc
section: Eviction
---

<div class="sc-kicker">Eviction</div>
<h1 style="font-size:1.65rem">Kicking Out a Fingerprint: Carol</h1>
<div class="sc-lead">carol fp 9 → buckets 1 &amp; 3 both full · kick alice (17) · 1 ⊕ hash(17) = 6</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g>
    <g v-for="i in 8" :key="'e'+i">
      <text :x="70 + (i-1)*110" y="30" text-anchor="middle" fill="#6d829b" style="font-size:11px" font-weight="700">{{ i-1 }}</text>
      <rect :x="40 + (i-1)*110" y="42" width="70" height="50" rx="10"
        fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" />
    </g>
    <rect x="150" y="42" width="70" height="50" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="185" y="74" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">17</text>
    <rect x="370" y="42" width="70" height="50" rx="10" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="405" y="74" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
  </g>
  <g v-click="1">
    <rect x="200" y="115" width="520" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="142" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">carol (fp 9) · candidates 1 &amp; 3 both occupied</text>
  </g>
  <g v-click="2">
    <text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Kick 17 from Bucket 1 · Carol’s 9 takes the slot</text>
    <rect x="150" y="42" width="70" height="50" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <text x="185" y="74" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">9</text>
  </g>
  <g v-click="3">
    <text x="460" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Alice relocates: 1 ⊕ hash(17) = 6 · no username needed</text>
    <rect x="700" y="42" width="70" height="50" rx="10" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="2" />
    <text x="735" y="74" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">17</text>
    <rect x="140" y="245" width="640" height="40" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="271" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Eviction succeeded · alternate bucket computed from fingerprint alone</text>
  </g>
</svg>

<!--
<div dir="rtl">

حالا <bdi dir="ltr">carol</bdi> با اثرانگشت ۹ می‌آید. کاندیدهایش باکت ۱ و ۳ هستند—و هر دو پرند: ۱۷ مال آلیس و ۴۲ مال باب. اینجا مکانیسم فاخته روشن می‌شود: کارول یکی را بیرون می‌اندازد؛ در مثال فصل، ۱۷ را از باکت ۱ می‌گیرد و ۹ را جایش می‌گذارد.

آلیس باید جابه‌جا شود. بدون دانستن نام کاربری، فقط با اثرانگشت ۱۷ و باکت فعلی ۱، جایگزین را حساب می‌کنیم: یک <bdi dir="ltr">XOR</bdi> هشِ ۱۷ برابر ۶ می‌شود. ۱۷ به باکت ۶ می‌رود که خالی است. حذف و جابه‌جایی بدون کلید اصلی ممکن شد—همین قدرت هش جزئی است.

</div>
-->

---
layout: default
class: sc
section: Capacity
---

<div class="sc-kicker">Capacity</div>
<h1 style="font-size:1.65rem">Eviction Chains &amp; Max Kicks</h1>
<div class="sc-lead">Kicks can cascade · Max kicks threshold (e.g. hundreds) · Failure = filter is full</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="50" width="120" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="100" y="92" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">insert</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="175" :y1="85" :x2="230" :y2="85" color="#3a4d68" :width="2" />
    <rect x="240" y="50" width="100" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="290" y="92" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">kick 1</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="355" :y1="85" :x2="410" :y2="85" color="#3a4d68" :width="2" />
    <rect x="420" y="50" width="100" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="470" y="92" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">kick 2</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="535" :y1="85" :x2="590" :y2="85" color="#3a4d68" :width="2" />
    <rect x="600" y="50" width="100" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="650" y="92" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">…</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <ScArrow :x1="715" :y1="85" :x2="760" :y2="85" color="#fb7185" :width="2" />
    <rect x="770" y="50" width="120" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="830" y="92" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">max kicks</text>
  </g>
  <g class="sc-in" style="--d:.6s">
    <rect x="160" y="160" width="600" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="200" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">Insert failure · filter is full</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Unlike Bloom filters, Cuckoo filters can reject inserts when saturated</text>
  </g>
</svg>

<!--
<div dir="rtl">

جابه‌جایی‌ها می‌توانند زنجیره شوند: هر kick ممکن است باکت جایگزین را هم پر بیابد و باز کسی را بیرون بیندازد. برای جلوگیری از حلقه‌ی بی‌نهایت، آستانه‌ی <bdi dir="ltr">max kicks</bdi> می‌گذارند—مثلاً صدها حرکت. اگر قبل از پیدا کردن اسلات خالی به سقف برسید، درج شکست می‌خورد.

این با بلوم فرق دارد: بلوم همیشه درج را می‌پذیرد و فقط نرخ مثبت کاذب بالا می‌رود. کوکو وقتی پر است می‌تواند درج را رد کند. یعنی پر شدن فیلتر یک حالت صریح شکست است، نه فقط خطای آماری خاموش.

</div>
-->

---
layout: default
class: sc
section: Lookup
---

<div class="sc-kicker">Lookup</div>
<h1 style="font-size:1.65rem">Constant-Time Two-Bucket Check</h1>
<div class="sc-lead">Lookup checks exactly two buckets · Predictable and cache-friendly</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g v-click="1">
    <rect x="30" y="30" width="420" height="230" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">carol (fp 9)</text>
    <text x="240" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Buckets 1 &amp; 3</text>
    <rect x="70" y="120" width="140" height="70" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <text x="140" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Bucket 1</text>
    <text x="140" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">9</text>
    <rect x="250" y="120" width="140" height="70" rx="10" fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" />
    <text x="320" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Bucket 3</text>
    <text x="320" y="175" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">42</text>
    <text x="240" y="230" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Possibly</text>
  </g>
  <g v-click="2">
    <rect x="480" y="30" width="410" height="230" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="685" y="65" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">dave (fp 30)</text>
    <text x="685" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Buckets 3 &amp; 5</text>
    <rect x="520" y="120" width="140" height="70" rx="10" fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" />
    <text x="590" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Bucket 3</text>
    <text x="590" y="175" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">42</text>
    <rect x="700" y="120" width="140" height="70" rx="10" fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" />
    <text x="770" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Bucket 5</text>
    <text x="770" y="175" text-anchor="middle" fill="#6d829b" style="font-size:18px" font-weight="800">·</text>
    <text x="685" y="230" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Definitely Not</text>
  </g>
</svg>

<!--
<div dir="rtl">

جست‌وجو ساده و ثابت‌زمان است: اثرانگشت را حساب می‌کنید و دقیقاً دو باکت کاندید را می‌بینید—نه بیشتر، مستقل از اندازه‌ی مجموعه. برای <bdi dir="ltr">carol</bdi> با اثرانگشت ۹، باکت‌های ۱ و ۳ را چک می‌کنیم؛ ۹ در باکت ۱ هست، پس جواب <bdi dir="ltr">Possibly</bdi> است.

برای <bdi dir="ltr">dave</bdi> با اثرانگشت ۳۰، باکت‌های ۳ و ۵ را می‌بینیم؛ هیچ‌کدام ۳۰ ندارند، پس <bdi dir="ltr">Definitely Not</bdi>. دو باکت معمولاً هم‌جوار یا محدود در حافظه‌اند و جست‌وجو برای کش دوستانه است—برخلاف بلوم که ممکن است چند موقعیت پراکنده را لمس کند.

</div>
-->

---
layout: default
class: sc
section: False Positives
---

<div class="sc-kicker">False Positives</div>
<h1 style="font-size:1.65rem">Understanding False Positives</h1>
<div class="sc-lead">erin (not added, fp 42) · Bucket 3 holds Bob’s 42 · Result: false positive</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="40" width="220" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">erin</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">never inserted</text>
    <text x="170" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">fp 42</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="300" :y1="100" :x2="380" :y2="100" color="#3a4d68" :width="2" />
    <text x="340" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">checks 1 &amp; 3</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="400" y="40" width="220" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="510" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bucket 3</text>
    <text x="510" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">42</text>
    <text x="510" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">belongs to bob</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="660" y="40" width="220" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="770" y="95" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">False positive</text>
    <text x="770" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Possibly in set</text>
  </g>
  <text x="460" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Same fingerprint + overlapping candidate buckets → incorrect “possibly”</text>
  <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Still no false negatives for items that were actually added</text>
</svg>

<!--
<div dir="rtl">

مثبت کاذب چطور رخ می‌دهد؟ <bdi dir="ltr">erin</bdi> هرگز اضافه نشده، اما اثرانگشتش ۴۲ است—همان عدد باب. کاندیدهایش باکت ۱ و ۳ را لمس می‌کنند و در باکت ۳ عدد ۴۲ مال باب نشسته است. فیلتر می‌گوید <bdi dir="ltr">Possibly</bdi>؛ در حالی که ارین داخل مجموعه نیست.

یعنی دو آیتم متمایز اثرانگشت یکسان گرفته‌اند و باکت‌های کاندیدشان هم‌پوشانی دارد. این هزینه‌ی اثرانگشت کوتاه است. مهم: برای آیتم‌هایی که واقعاً اضافه شده‌اند، طراحی استاندارد همچنان از <bdi dir="ltr">false negative</bdi> پرهیز می‌کند—مگر اینکه حذف نادرست انجام دهید، که بعداً می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">Sizing</div>
<h1 style="font-size:1.65rem">Fingerprints &amp; False Positive Rates</h1>
<div class="sc-lead">4 slots/bucket → lookup compares up to 8 fingerprints · FPR ≈ 8 / 2<sup>f</sup></div>

<div class="mt-4" style="display:grid; grid-template-columns:1.1fr 1fr; gap:1rem; align-items:start">
  <div class="sc-card" style="padding:1rem">
    <table style="width:100%; border-collapse:collapse; font-size:0.95rem">
      <thead>
        <tr style="color:#93a6bd; text-align:left">
          <th style="padding:0.55rem 0.4rem">Fingerprint</th>
          <th style="padding:0.55rem 0.4rem">Approx. FPR</th>
        </tr>
      </thead>
      <tbody>
        <tr style="border-top:1px solid #2a3f5c">
          <td style="padding:0.55rem 0.4rem; color:#fde68a; font-weight:700">8-bit</td>
          <td style="padding:0.55rem 0.4rem; color:#eaf0f8">≈ 3%</td>
        </tr>
        <tr style="border-top:1px solid #2a3f5c">
          <td style="padding:0.55rem 0.4rem; color:#99f6e4; font-weight:700">12-bit</td>
          <td style="padding:0.55rem 0.4rem; color:#eaf0f8">≈ 0.2%</td>
        </tr>
        <tr style="border-top:1px solid #2a3f5c">
          <td style="padding:0.55rem 0.4rem; color:#bae6fd; font-weight:700">16-bit</td>
          <td style="padding:0.55rem 0.4rem; color:#eaf0f8">≈ 0.01%</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="sc-card" style="padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.05rem">Why 4 slots?</div>
    <div class="sc-card-sub mt-3" style="line-height:1.55">Practical standard · High load factor (~95%) · Each extra fingerprint bit roughly halves the error rate</div>
    <div class="mt-4 sc-chip teal" style="font-size:0.75rem">FPR ≈ 8 / 2<sup>f</sup></div>
  </div>
</div>

<!--
<div dir="rtl">

با چهار اسلات در هر باکت، هر جست‌وجو حداکثر هشت اثرانگشت را مقایسه می‌کند—چهار تا در هر کدام از دو باکت. تقریبی فصل این است: <bdi dir="ltr">FPR ≈ 8 / 2^f</bdi> که <bdi dir="ltr">f</bdi> تعداد بیت اثرانگشت است.

پس ۸ بیت حدود ۳ درصد، ۱۲ بیت حدود ۰٫۲ درصد، و ۱۶ بیت حدود ۰٫۰۱ درصد می‌دهد. هر بیت اضافه تقریباً نرخ خطا را نصف می‌کند. چهار اسلات در باکت استاندارد عملی است چون هم پرشدگی بالا—حدود ۹۵ درصد—را ممکن می‌کند و هم فرمول خطا را قابل پیش‌بینی نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: Delete
---

<div class="sc-kicker">Deletion</div>
<h1 style="font-size:1.7rem">Deletion: Simple &amp; Direct</h1>
<div class="sc-lead">Remove bob: fp 42 in Bucket 3 → clear that slot · Neighbors untouched</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <g v-for="i in 8" :key="'d'+i">
      <text :x="70 + (i-1)*110" y="36" text-anchor="middle" fill="#6d829b" style="font-size:12px">{{ i-1 }}</text>
      <rect :x="40 + (i-1)*110" y="50" width="70" height="54" rx="10" fill="rgba(42,63,92,0.45)" stroke="#2a3f5c" />
    </g>
    <rect x="150" y="50" width="70" height="54" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="185" y="85" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">9</text>
    <rect x="370" y="50" width="70" height="54" rx="10" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="2" />
    <text x="405" y="85" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
    <rect x="700" y="50" width="70" height="54" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="735" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">17</text>
  </g>
  <g v-click="1">
    <text x="460" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Find fp 42 in one of bob’s two buckets · clear only that slot</text>
  </g>
  <g v-click="2">
    <rect x="370" y="50" width="70" height="54" rx="10" fill="rgba(42,63,92,0.45)" stroke="#34d399" stroke-width="2.4" />
    <text x="405" y="85" text-anchor="middle" fill="#6d829b" style="font-size:16px" font-weight="800">·</text>
    <rect x="160" y="175" width="600" height="80" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Slot freed for future inserts</text>
    <text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No shared bits · alice and carol remain intact</text>
  </g>
</svg>

<!--
<div dir="rtl">

حذف مستقیم است. برای برداشتن <bdi dir="ltr">bob</bdi>، اثرانگشت ۴۲ را در یکی از دو باکت کاندید پیدا می‌کنید—اینجا باکت ۳—و همان اسلات را خالی می‌کنید. هیچ بیت مشترکی را دست نمی‌زنید.

آلیس و کارول سر جایشان می‌مانند. اسلات آزاد فوراً برای درج بعدی قابل استفاده است. همین جدا بودن اثرانگشت‌هاست که حذف بومی را ممکن می‌کند—برخلاف بلوم که پاک‌کردن بیت می‌تواند دیگران را بشکند. یک قانون حیاتی هم هست که اگر رعایت نشود، کل ضمانت منفی‌نداشتن را می‌شکند؛ اسلاید بعد همان را با مثال ارین می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Caution
---

<div class="sc-kicker">Critical Rule</div>
<h1 style="font-size:1.6rem">Only Delete Items Known to Be Added</h1>
<div class="sc-lead">Deleting uninserted Erin (fp 42) removes Bob · Bob → Definitely Not (false negative)</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g v-click="1">
    <rect x="40" y="40" width="260" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Delete erin?</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Never inserted · fp 42</text>
    <text x="170" y="140" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Unsafe request</text>
  </g>
  <g v-click="2">
    <ScArrow :x1="320" :y1="100" :x2="400" :y2="100" color="#fb7185" :width="2" />
    <rect x="420" y="40" width="220" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="530" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Clears Bucket 3</text>
    <text x="530" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">42 gone</text>
    <text x="530" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bob’s entry erased</text>
  </g>
  <g v-click="3">
    <rect x="680" y="40" width="200" height="120" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="780" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">False negative</text>
    <text x="780" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bob → Definitely Not</text>
  </g>
  <g v-click="4">
    <rect x="120" y="195" width="680" height="65" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="235" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Always verify against the source of truth before deleting from the filter</text>
  </g>
</svg>

<!--
<div dir="rtl">

قانون حیاتی حذف: فقط آیتم‌هایی را پاک کنید که مطمئنید واقعاً اضافه شده‌اند. اگر <bdi dir="ltr">erin</bdi>—که هرگز درج نشده—را حذف کنید، فیلتر اثرانگشت ۴۲ را در باکت ۳ پیدا می‌کند و پاک می‌کند؛ در حالی که آن ۴۲ مال <bdi dir="ltr">bob</bdi> است.

نتیجه فاجعه‌بار است: جست‌وجوی باب حالا <bdi dir="ltr">Definitely Not</bdi> برمی‌گرداند—یعنی <bdi dir="ltr">false negative</bdi>. مهم‌ترین ضمانت فیلترهای احتمالی عضویت می‌شکند. قبل از حذف از فیلتر، از منبع حقیقت مثل دیتابیس تأیید کنید که آیتم واقعاً بوده است.

</div>
-->

---
layout: default
class: sc
section: Duplicates
---

<div class="sc-kicker">Duplicates</div>
<h1 style="font-size:1.65rem">Duplicate Handling Limitations</h1>
<div class="sc-lead">4 slots/bucket × 2 buckets = max 8 identical fingerprints · 9th insert fails</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="80" y="40" width="320" height="160" rx="14" fill="rgba(21,35,56,0.92)" stroke="#5eead4" />
    <text x="240" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bucket 1 · four slots</text>
    <rect x="110" y="100" width="55" height="60" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="137" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">42</text>
    <rect x="175" y="100" width="55" height="60" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="202" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">42</text>
    <rect x="240" y="100" width="55" height="60" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="267" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">42</text>
    <rect x="305" y="100" width="55" height="60" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="332" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">42</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="520" y="40" width="320" height="160" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" />
    <text x="680" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bucket 3 · four slots</text>
    <rect x="550" y="100" width="55" height="60" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="577" y="138" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
    <rect x="615" y="100" width="55" height="60" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="642" y="138" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
    <rect x="680" y="100" width="55" height="60" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="707" y="138" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
    <rect x="745" y="100" width="55" height="60" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="772" y="138" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">42</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="200" y="225" width="520" height="45" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="254" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">8 copies fill both candidate buckets · 9th identical insert fails</text>
  </g>
</svg>

<!--
<div dir="rtl">

اگر همان آیتم را چند بار درج کنید، هر بار یک اسلات جدا در همان دو باکت کاندید پر می‌شود. با چهار اسلات در هر باکت، حداکثر هشت نسخه‌ی یکسان جا می‌گیرد—چهار تا در باکت اول و چهار تا در باکت دوم.

نهمین درج همان اثرانگشت شکست می‌خورد، چون دیگر اسلات خالی در کاندیدها نیست و kick هم فقط بین همان دو باکت می‌چرخد. پس فیلترهای کوکوی عملی برای تکرار بالا طراحی نشده‌اند؛ اگر تکراری زیاد دارید، این محدودیت را جدی بگیرید.

</div>
-->

---
layout: default
class: sc
section: Space
---

<div class="sc-kicker">Space</div>
<h1 style="font-size:1.65rem">Bits per Item at 0.1% Error Rate</h1>
<div class="sc-lead">Bloom ~14 · Cuckoo ~12–14 · Counting Bloom ~58 bits/item</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <text x="40" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">bits / item</text>
  <!-- Bloom ~14 -->
  <g class="sc-in" style="--d:.15s">
    <rect x="120" y="160" width="180" height="70" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="210" y="150" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">~14</text>
    <text x="210" y="202" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Bloom</text>
    <text x="210" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no deletion</text>
  </g>
  <!-- Cuckoo ~12-14 -->
  <g class="sc-in" style="--d:.3s">
    <rect x="370" y="155" width="180" height="75" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
    <text x="460" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">~12–14</text>
    <text x="460" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Cuckoo</text>
    <text x="460" y="250" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">supports deletion</text>
  </g>
  <!-- Counting ~58 -->
  <g class="sc-in" style="--d:.45s">
    <rect x="620" y="50" width="180" height="180" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="710" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">~58</text>
    <text x="710" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Counting</text>
    <text x="710" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Bloom</text>
    <text x="710" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">deletion, costly</text>
  </g>
</svg>

<!--
<div dir="rtl">

در نرخ خطای هدف حدود ۰٫۱ درصد، بلوم معمولی تقریباً ۱۴ بیت به ازای هر آیتم می‌خواهد ولی حذف ندارد. کوکو حدود ۱۲ تا ۱۴ بیت می‌گیرد—یعنی در خطای پایین با بلوم رقابت می‌کند یا بهتر است—و حذف را هم دارد.

<bdi dir="ltr">Counting Bloom filter</bdi> حدود ۵۸ بیت به ازای هر آیتم می‌خواهد؛ حذف دارد اما حافظه‌اش چند برابر است. پس اگر حذف لازم است و می‌خواهید نزدیک فضای بلوم بمانید، کوکو معمولاً انتخاب منطقی‌تری از شمارنده‌هاست.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Performance</div>
<h1 style="font-size:1.65rem">Lookups vs. Insertions</h1>
<div class="sc-lead">Lookups: 2 contiguous buckets · Inserts slow as load rises · Target ~95% occupancy</div>

<div class="mt-3" style="display:grid; grid-template-columns:1fr 1fr; gap:0.75rem">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Lookups</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Exactly two buckets</div>
    <div class="sc-card-sub mt-2" style="line-height:1.5">Contiguous, cache-friendly · Cost independent of set size</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Inserts</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Fast when empty</div>
    <div class="sc-card-sub mt-2" style="line-height:1.5">Eviction chains grow near capacity · Max kicks bounds latency</div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.85rem 1rem">
  <table style="width:100%; border-collapse:collapse; font-size:0.85rem">
    <thead>
      <tr style="color:#93a6bd; text-align:left">
        <th style="padding:0.4rem">Knob</th>
        <th style="padding:0.4rem">Effect</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.4rem; color:#fde68a; font-weight:700">Fingerprint size</td><td style="padding:0.4rem; color:#d5e0ee">Lower FPR · more bits per item</td></tr>
      <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.4rem; color:#99f6e4; font-weight:700">Slots / bucket</td><td style="padding:0.4rem; color:#d5e0ee">4 is standard · enables ~95% load</td></tr>
      <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.4rem; color:#bae6fd; font-weight:700">Load factor</td><td style="padding:0.4rem; color:#d5e0ee">Higher occupancy → longer eviction chains</td></tr>
      <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.4rem; color:#fecaca; font-weight:700">Max kicks</td><td style="padding:0.4rem; color:#d5e0ee">Caps insert work · then fail as full</td></tr>
    </tbody>
  </table>
</div>

<!--
<div dir="rtl">

از نظر اجرا، جست‌وجو قطعی و سبک است: همیشه دو باکت، معمولاً نزدیک در حافظه، هزینه‌اش با اندازه‌ی مجموعه عوض نمی‌شود. درج وقتی جدول خلوت است تقریباً فوری است؛ نزدیک ظرفیت، زنجیره‌ی <bdi dir="ltr">eviction</bdi> طولانی‌تر می‌شود و تأخیر بالا می‌رود.

با چهار اسلات در باکت، هدف عملی حدود ۹۵ درصد پرشدگی است. اندازه‌ی اثرانگشت، تعداد اسلات، <bdi dir="ltr">load factor</bdi> و <bdi dir="ltr">max kicks</bdi> با هم نرخ خطا، حافظه و توان عملیاتی را تنظیم می‌کنند. سقف kick جلوی کار بی‌نهایت را می‌گیرد و بعد درج را شکست‌خورده اعلام می‌کند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Compare</div>
<h1 style="font-size:1.55rem">Bloom vs Counting Bloom vs Cuckoo</h1>
<div class="sc-lead">Pick by deletion need, memory budget, and workload shape</div>

<div class="sc-card mt-3" style="padding:0.55rem 0.7rem; overflow:hidden">
  <table style="width:100%; border-collapse:collapse; font-size:0.72rem">
    <thead>
      <tr style="color:#93a6bd; text-align:left">
        <th style="padding:0.35rem"> </th>
        <th style="padding:0.35rem">Bloom</th>
        <th style="padding:0.35rem">Counting Bloom</th>
        <th style="padding:0.35rem">Cuckoo</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">Operations</td>
        <td style="padding:0.35rem; color:#d5e0ee">Add, Check</td>
        <td style="padding:0.35rem; color:#d5e0ee">Add, Check, Delete</td>
        <td style="padding:0.35rem; color:#d5e0ee">Add, Check, Delete</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">Deletion</td>
        <td style="padding:0.35rem; color:#fecaca">No</td>
        <td style="padding:0.35rem; color:#a7f3d0">Yes (counters)</td>
        <td style="padding:0.35rem; color:#a7f3d0">Yes (clear slot)</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">Memory @ 0.1%</td>
        <td style="padding:0.35rem; color:#d5e0ee">~14 bits/item</td>
        <td style="padding:0.35rem; color:#d5e0ee">~58 bits/item</td>
        <td style="padding:0.35rem; color:#d5e0ee">~12–14 bits/item</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">Lookup</td>
        <td style="padding:0.35rem; color:#d5e0ee">k bit probes</td>
        <td style="padding:0.35rem; color:#d5e0ee">k counter probes</td>
        <td style="padding:0.35rem; color:#d5e0ee">2 buckets</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">When full</td>
        <td style="padding:0.35rem; color:#d5e0ee">Accepts · FPR rises</td>
        <td style="padding:0.35rem; color:#d5e0ee">Accepts · FPR rises</td>
        <td style="padding:0.35rem; color:#d5e0ee">Can reject inserts</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.35rem; color:#93a6bd">Best for</td>
        <td style="padding:0.35rem; color:#d5e0ee">Append-only · SSTables</td>
        <td style="padding:0.35rem; color:#d5e0ee">Deletes · OK with 4× RAM</td>
        <td style="padding:0.35rem; color:#d5e0ee">Expire / unblock / delete</td>
      </tr>
    </tbody>
  </table>
</div>
<div class="muted mt-2" style="font-size:0.8rem; text-align:center">Redis probabilistic modules support both Bloom and Cuckoo filters</div>

<!--
<div dir="rtl">

ماتریس تصمیم را جمع کنید. برای داده‌ی فقط‌افزودنی مثل فایل‌های غیرقابل‌تغییر دیتابیس یا <bdi dir="ltr">SSTables</bdi>، <bdi dir="ltr">Bloom filter</bdi> ساده و کافی است. اگر حذف می‌خواهید و چهار برابر حافظه برایتان پذیرفتنی است، شمارنده‌ها کار می‌کنند.

اگر آیتم‌ها منقضی می‌شوند، آن‌بلاک می‌شوند یا حذف می‌شوند و می‌خواهید نزدیک فضای بلوم بمانید، <bdi dir="ltr">Cuckoo filter</bdi> معمولاً مناسب‌تر است. ماژول‌های احتمالی <bdi dir="ltr">Redis</bdi> هر دو را پشتیبانی می‌کنند؛ پس انتخاب بیشتر به الگوی بار بستگی دارد تا به نبود ابزار.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.65rem">When to Choose a Cuckoo Filter</h1>
<div class="sc-lead">Fingerprints + 2 buckets + XOR relocations · Clean deletion · Know the limits</div>

<svg viewBox="0 0 920 255" class="sc-svg">
  <rect x="30" y="20" width="280" height="200" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
  <text x="170" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Strengths</text>
  <text x="170" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Native deletion</text>
  <text x="170" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">~Bloom memory at low FPR</text>
  <text x="170" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">2-bucket lookups</text>
  <text x="170" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">XOR without original keys</text>

  <rect x="330" y="20" width="280" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
  <text x="470" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Avoid when</text>
  <text x="470" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Need a definite yes</text>
  <text x="470" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Must list items</text>
  <text x="470" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Uncontrolled deletes</text>
  <text x="470" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">High duplicate inserts</text>

  <rect x="630" y="20" width="260" height="200" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
  <text x="760" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Ideal fit</text>
  <text x="760" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Expiring records</text>
  <text x="760" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Unblock / revoke</text>
  <text x="760" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Username reclaim</text>
  <text x="760" y="190" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Membership + delete</text>
</svg>

<!--
<div dir="rtl">

جمع‌بندی: اثرانگشت کوتاه، دو باکت کاندید، و جابه‌جایی با <bdi dir="ltr">XOR</bdi> بدون کلید اصلی. جست‌وجو دو باکت را می‌بیند؛ حذف اسلات مشخص را پاک می‌کند؛ و در نرخ خطای پایین حافظه نزدیک بلوم است. از کوکو دوری کنید اگر «بله»ی قطعی می‌خواهید، باید آیتم‌ها را لیست کنید، حذف‌ها کنترل‌نشده‌اند، یا تکرار یکسان زیاد است.

سؤال پایانی را بپرسید و کمی مکث کنید: در پشته‌ی شما کدام رکوردهای منقضی‌شونده یا قابل‌حذف می‌توانند از <bdi dir="ltr">Cuckoo filter</bdi> سود ببرند؟ ممنون که همراه بودید.

</div>
-->
