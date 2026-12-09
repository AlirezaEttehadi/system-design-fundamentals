---
theme: default
title: Geohash
info: |
  Geohash — System Design Fundamentals, Session 117.
  A Persian-narrated educational video using a food-delivery 500 m restaurant
  search as the running example. Covers encoding coordinates into a Geohash,
  precision and cell size, prefix index ranges, the boundary problem,
  center-plus-neighbors coverage, distance filtering, write paths for moving
  drivers, edge cases, related systems, and when to choose other spatial indexes.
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
  ogTitle: Geohash
  ogDescription: Encode locations · Cover cells · Filter by exact distance
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 117</div>
<h1 style="font-size: 3.4rem; line-height: 1.02">Geohash</h1>
<div class="mt-3 text-xl muted leading-snug">Finding Nearby Places</div>
<div class="mt-5 text-base" style="color:#eaf0f8; font-weight:700">Which restaurants are within <span class="sc-mono" style="color:#f4c14a">500 m</span>?</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Encode</span>
<span style="color:#d5e0ee">Coordinates → one ordered string</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Cover + Filter</span>
<span style="color:#d5e0ee">Cells first, exact radius second</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <circle cx="230" cy="160" r="118" fill="rgba(244,193,74,0.07)" stroke="#f4c14a" stroke-width="2.4" stroke-dasharray="7 5" />
    <text x="230" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">500 m search</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="230" cy="160" r="11" fill="#7dd3fc" stroke="#eaf0f8" stroke-width="2" />
    <text x="230" y="192" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">User</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="168" y="96" width="14" height="14" rx="3" fill="#34d399" />
    <rect x="278" y="118" width="14" height="14" rx="3" fill="#34d399" />
    <rect x="198" y="214" width="14" height="14" rx="3" fill="#34d399" />
    <rect x="302" y="188" width="14" height="14" rx="3" fill="#34d399" />
    <rect x="120" y="168" width="14" height="14" rx="3" fill="#fb7185" />
    <rect x="340" y="78" width="14" height="14" rx="3" fill="#fb7185" />
    <text x="175" y="88" fill="#a7f3d0" style="font-size:11px" font-weight="700">R</text>
    <text x="285" y="110" fill="#a7f3d0" style="font-size:11px" font-weight="700">R</text>
    <text x="205" y="246" fill="#a7f3d0" style="font-size:11px" font-weight="700">R</text>
    <text x="309" y="220" fill="#a7f3d0" style="font-size:11px" font-weight="700">R</text>
    <text x="112" y="160" fill="#fecaca" style="font-size:11px" font-weight="700">far</text>
    <text x="330" y="70" fill="#fecaca" style="font-size:11px" font-weight="700">far</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="86" y="268" width="288" height="34" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <circle cx="112" cy="285" r="6" fill="#7dd3fc" />
    <text x="128" y="290" fill="#93a6bd" style="font-size:12px" font-weight="600">User</text>
    <rect x="178" y="279" width="10" height="10" rx="2" fill="#34d399" />
    <text x="194" y="290" fill="#93a6bd" style="font-size:12px" font-weight="600">Inside</text>
    <rect x="262" y="279" width="10" height="10" rx="2" fill="#fb7185" />
    <text x="278" y="290" fill="#93a6bd" style="font-size:12px" font-weight="600">Outside</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی Geohash. مثال جاری‌مون یک اپلیکیشن ارسال غذاست: کاربر روی نقشه می‌پرسه «کدوم رستوران‌ها در شعاع <bdi dir="ltr">500 m</bdi> هستن؟»

تا پایان این ویدیو دو تا مهارت اصلی رو با هم می‌سازیم. اول: چطور مختصات عرض و طول جغرافیایی تبدیل می‌شن به یک رشته‌ی Geohash. دوم: چطور با پوشش سلول‌ها و بعد فیلتر فاصله، جستجوی شعاعی رو درست و قابل‌اعتماد انجام بدیم.

روی اسلاید دایره‌ی جستجو، مارکر کاربر، رستوران‌های داخل و بیرون رو نشون بدید. بگید در ادامه دقیقاً همین مسیر رو قدم‌به‌قدم باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>
<h1 style="font-size:2.1rem">Two Coordinates, One Search Key</h1>
<div class="sc-lead">Separate indexes force a long strip scan before the real filter.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g>
    <rect x="20" y="20" width="540" height="220" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-width="1.8" />
    <text x="40" y="48" fill="#93a6bd" style="font-size:13px" font-weight="700" letter-spacing="1">MAP / TABLE SPACE</text>
    <!-- latitude strip -->
    <rect x="40" y="70" width="500" height="78" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="290" y="100" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Latitude index selects this strip</text>
    <text x="290" y="124" text-anchor="middle" fill="#93a6bd" style="font-size:12px">many candidates still wrong on longitude</text>
    <!-- target box -->
    <rect x="250" y="84" width="90" height="50" rx="7" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2.4" />
    <text x="295" y="114" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Target</text>
    <text x="40" y="188" fill="#93a6bd" style="font-size:13px">Longitude filter then keeps only the small box</text>
  </g>
  <g>
    <rect x="590" y="20" width="310" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="745" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Ordinary B-tree path</text>
    <rect x="616" y="72" width="258" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="745" y="98" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Latitude index</text>
    <text x="745" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="616" y="152" width="258" height="42" rx="10" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
    <text x="745" y="178" text-anchor="middle" fill="#cbd5e1" style="font-size:14px" font-weight="700">Longitude filter</text>
    <text x="745" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Want: one indexed value</text>
  </g>
</svg>

<!--
<div dir="rtl">

منبع با یک مثال خیلی آشنا شروع می‌کنه: برای جستجوی نزدیک، اگر فقط روی عرض جغرافیایی ایندکس B-tree بگذارید، بازه‌ی latitude یک نوار بلند از جدول یا نقشه را برمی‌گرداند. بعد باید longitude را جدا فیلتر کنید.

روی نوار صورتی انگشت بگذارید: خیلی از کاندیداها اصلاً نزدیک کاربر نیستند. جعبه‌ی فیروزه‌ای همان منطقه‌ی واقعی هدف است. این فاصله‌ی بین «نوار ایندکس‌شده» و «جعبه‌ی مفید» انگیزه‌ی اصلی Geohash است: یک مقدار مرتب و ایندکس‌پذیر که هر دو بُعد را با هم نمایندگی کند.

اسلاید بعد نشان می‌دهد آن مقدار چطور شبیه یک سلول مستطیلی روی نقشه رفتار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Idea</div>
<h1 style="font-size:2.05rem">A String That Represents a Cell</h1>
<div class="sc-lead">Longer prefix → smaller rectangle. Scales are approximate.</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <!-- nested SF rectangles -->
  <rect x="40" y="20" width="420" height="250" rx="10" fill="rgba(125,211,252,0.06)" stroke="#7dd3fc" stroke-width="2" />
  <text x="56" y="44" fill="#bae6fd" style="font-size:14px" font-weight="800" class="sc-mono">9q8y</text>
  <text x="130" y="44" fill="#93a6bd" style="font-size:13px">City scale</text>
  <rect x="110" y="70" width="280" height="170" rx="9" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2.2" />
  <text x="126" y="94" fill="#99f6e4" style="font-size:14px" font-weight="800" class="sc-mono">9q8yyk</text>
  <text x="210" y="94" fill="#93a6bd" style="font-size:13px">Neighborhood</text>
  <rect x="180" y="120" width="140" height="80" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.4" />
  <text x="196" y="148" fill="#fde68a" style="font-size:13px" font-weight="800" class="sc-mono">9q8yyk8</text>
  <text x="196" y="170" fill="#93a6bd" style="font-size:12px">Block scale</text>
  <g>
    <rect x="520" y="36" width="360" height="68" rx="12" fill="rgba(21,35,56,0.92)" stroke="#7dd3fc" />
    <text x="700" y="66" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800" class="sc-mono">9q8y</text>
    <text x="700" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:13px">City scale · schematic</text>
  </g>
  <g>
    <rect x="520" y="118" width="360" height="68" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" />
    <text x="700" y="148" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800" class="sc-mono">9q8yyk</text>
    <text x="700" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Neighborhood scale · schematic</text>
  </g>
  <g>
    <rect x="520" y="200" width="360" height="68" rx="12" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" />
    <text x="700" y="230" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800" class="sc-mono">9q8yyk8</text>
    <text x="700" y="254" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Block scale · schematic</text>
  </g>
</svg>

<!--
<div dir="rtl">

ایده‌ی مرکزی این است: مختصات را با یک دقت انتخاب‌شده به یک رشته تبدیل می‌کنیم، و هر رشته یک سلول مستطیلی را نام‌گذاری می‌کند. هر چه پیشوند بلندتر باشد، ناحیه کوچک‌تر می‌شود.

روی سه مستطیل تودرتوی ناحیه‌ی تقریبی San Francisco اشاره کنید: <bdi dir="ltr">9q8y</bdi> در مقیاس شهر، <bdi dir="ltr">9q8yyk</bdi> در مقیاس محله، و <bdi dir="ltr">9q8yyk8</bdi> در مقیاس بلوک. هندسه‌ها شماتیک‌اند، نه نقشه‌ی دقیق.

این ایده را Gustavo Niemeyer در سال ۲۰۰۸ مطرح کرد. حالا دقیقاً می‌بینیم بیت‌ها از کجا می‌آیند؛ اول از longitude شروع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Encoding · Longitude</div>
<h1 style="font-size:1.95rem">Split Longitude into Bits</h1>
<div class="sc-lead"><span class="sc-mono">−122.4194°</span> · Range <span class="sc-mono">[−180°, +180°]</span> · Left = 0 · Right = 1</div>

<svg viewBox="0 0 920 268" class="sc-svg">
  <!-- number line base -->
  <line x1="60" y1="70" x2="860" y2="70" stroke="#2a3f5c" stroke-width="3" />
  <text x="60" y="98" fill="#93a6bd" style="font-size:12px" class="sc-mono">−180</text>
  <text x="430" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">0</text>
  <text x="820" y="98" text-anchor="end" fill="#93a6bd" style="font-size:12px" class="sc-mono">+180</text>
  <g v-click="1">
    <rect x="60" y="52" width="400" height="36" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2" />
    <text x="260" y="40" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Split 1 · mid 0 · choose Left → bit 0</text>
  </g>
  <g v-click="2">
    <rect x="60" y="52" width="200" height="36" rx="6" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="160" y="128" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Split 2 · mid −90 · choose Left → bit 0</text>
  </g>
  <g v-click="3">
    <rect x="160" y="52" width="100" height="36" rx="6" fill="rgba(94,234,212,0.3)" stroke="#5eead4" stroke-width="2.6" />
    <text x="210" y="156" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Split 3 · mid −135 · choose Right → bit 1</text>
  </g>
  <g v-click="4">
    <rect x="40" y="178" width="840" height="72" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="60" y="208" fill="#93a6bd" style="font-size:13px" font-weight="700">Midpoints</text>
    <text x="180" y="208" fill="#eaf0f8" style="font-size:15px" font-weight="800" class="sc-mono">0 · −90 · −135 · −112.5 · −123.75</text>
    <text x="60" y="236" fill="#93a6bd" style="font-size:13px" font-weight="700">Bits</text>
    <text x="180" y="236" fill="#f4c14a" style="font-size:20px" font-weight="800" class="sc-mono">0 0 1 0 1</text>
    <text x="360" y="236" fill="#99f6e4" style="font-size:16px" font-weight="800" class="sc-mono">→ 00101</text>
  </g>
</svg>

<!--
<div dir="rtl">

طول جغرافیایی San Francisco را روی خط اعداد ببینید: <bdi dir="ltr">−122.4194°</bdi> داخل بازه‌ی <bdi dir="ltr">[−180°, +180°]</bdi>.

با کلیک اول: نقطه‌ی میانی صفر است. مختصات سمت چپ صفر است، پس بیت صفر و بازه‌ی جدید <bdi dir="ltr">[−180, 0]</bdi>.
کلیک دوم: میانه <bdi dir="ltr">−90</bdi>؛ باز هم چپ، بیت صفر، بازه <bdi dir="ltr">[−180, −90]</bdi>.
کلیک سوم: میانه <bdi dir="ltr">−135</bdi>. اینجا مختصات از میانه بزرگ‌تر است، پس راست و بیت یک. همین تصمیم سوم است که رشته را از <bdi dir="ltr">00…</bdi> به سمت <bdi dir="ltr">001…</bdi> می‌برد.

در نهایت هر پنج میانه و بیت‌ها را یک‌جا نشان دهید: <bdi dir="ltr">00101</bdi>. فقط نیمه‌ی انتخاب‌شده را جلو می‌بریم؛ نیمه‌ی دیگر دور ریخته می‌شود.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Encoding · Latitude</div>
<h1 style="font-size:1.95rem">Split Latitude into Bits</h1>
<div class="sc-lead"><span class="sc-mono">37.7749°</span> · Range <span class="sc-mono">[−90°, +90°]</span> · Below = 0 · Above = 1</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <!-- vertical axis -->
  <line x1="160" y1="20" x2="160" y2="250" stroke="#2a3f5c" stroke-width="3" />
  <text x="148" y="28" text-anchor="end" fill="#93a6bd" style="font-size:12px" class="sc-mono">+90</text>
  <text x="148" y="140" text-anchor="end" fill="#93a6bd" style="font-size:12px" class="sc-mono">0</text>
  <text x="148" y="250" text-anchor="end" fill="#93a6bd" style="font-size:12px" class="sc-mono">−90</text>
  <rect x="168" y="20" width="54" height="115" rx="6" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
  <text x="260" y="55" fill="#fde68a" style="font-size:13px" font-weight="700">1 · mid 0 · Above → 1</text>
  <rect x="168" y="78" width="54" height="57" rx="6" fill="rgba(244,193,74,0.26)" stroke="#f4c14a" stroke-width="2.2" />
  <text x="260" y="100" fill="#fde68a" style="font-size:13px" font-weight="700">2 · mid 45 · Below → 0</text>
  <rect x="168" y="78" width="54" height="34" rx="6" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="2.4" />
  <text x="260" y="140" fill="#99f6e4" style="font-size:13px" font-weight="700">3 · mid 22.5 · Above → 1</text>
  <rect x="520" y="30" width="360" height="210" rx="14" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" />
  <text x="700" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Midpoints</text>
  <text x="700" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800" class="sc-mono">0 · 45 · 22.5 · 33.75 · 39.375</text>
  <text x="700" y="136" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Bits</text>
  <text x="700" y="168" text-anchor="middle" fill="#f4c14a" style="font-size:22px" font-weight="800" class="sc-mono">1 0 1 1 0</text>
  <text x="700" y="204" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800" class="sc-mono">→ 10110</text>
  <text x="700" y="236" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Final two splits tighten the latitude band</text>
</svg>

<!--
<div dir="rtl">

حالا عرض جغرافیایی: <bdi dir="ltr">37.7749°</bdi> در بازه‌ی <bdi dir="ltr">[−90°, +90°]</bdi>. زیر میانه بیت صفر، بالای میانه بیت یک.

سه تصمیم اول را سریع مرور کنید: بالای صفر → یک؛ زیر ۴۵ → صفر؛ بالای ۲۲٫۵ → یک. دو تصمیم آخر با میانه‌های <bdi dir="ltr">33.75</bdi> و <bdi dir="ltr">39.375</bdi> نوار latitude را تنگ‌تر می‌کنند و بیت‌های نهایی را می‌سازند: <bdi dir="ltr">10110</bdi>.

نکته‌ی آموزشی: longitude و latitude با هم یک مستطیل را قفل می‌کنند؛ هنوز دو رشته‌ی جدا نیستیم. اسلاید بعد این دو ردیف بیت را درهم می‌بافد.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Encoding · Interleave</div>
<h1 style="font-size:1.95rem">Interleave Longitude and Latitude</h1>
<div class="sc-lead">Longitude first · Morton code / Z-order</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <text x="60" y="42" fill="#93a6bd" style="font-size:14px" font-weight="700">LNG</text>
  <g class="sc-mono" style="font-size:22px">
    <rect x="120" y="18" width="48" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="144" y="46" text-anchor="middle" fill="#bae6fd" font-weight="800">0</text>
    <rect x="180" y="18" width="48" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="204" y="46" text-anchor="middle" fill="#bae6fd" font-weight="800">0</text>
    <rect x="240" y="18" width="48" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="264" y="46" text-anchor="middle" fill="#bae6fd" font-weight="800">1</text>
    <rect x="300" y="18" width="48" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="324" y="46" text-anchor="middle" fill="#bae6fd" font-weight="800">0</text>
    <rect x="360" y="18" width="48" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="384" y="46" text-anchor="middle" fill="#bae6fd" font-weight="800">1</text>
  </g>
  <text x="440" y="46" fill="#7dd3fc" style="font-size:16px" font-weight="800" class="sc-mono">00101</text>
  <text x="60" y="112" fill="#93a6bd" style="font-size:14px" font-weight="700">LAT</text>
  <g>
    <rect x="120" y="88" width="48" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="144" y="116" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800" class="sc-mono">1</text>
    <rect x="180" y="88" width="48" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="204" y="116" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800" class="sc-mono">0</text>
    <rect x="240" y="88" width="48" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="264" y="116" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800" class="sc-mono">1</text>
    <rect x="300" y="88" width="48" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="324" y="116" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800" class="sc-mono">1</text>
    <rect x="360" y="88" width="48" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="384" y="116" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800" class="sc-mono">0</text>
  </g>
  <text x="440" y="116" fill="#fb7185" style="font-size:16px" font-weight="800" class="sc-mono">10110</text>
  <g v-click="1">
    <text x="60" y="186" fill="#fde68a" style="font-size:14px" font-weight="800">First pair</text>
    <rect x="160" y="160" width="40" height="40" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="180" y="188" text-anchor="middle" fill="#bae6fd" style="font-size:20px" font-weight="800" class="sc-mono">0</text>
    <rect x="210" y="160" width="40" height="40" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="230" y="188" text-anchor="middle" fill="#fecaca" style="font-size:20px" font-weight="800" class="sc-mono">1</text>
    <text x="270" y="186" fill="#93a6bd" style="font-size:14px">then</text>
    <rect x="320" y="160" width="40" height="40" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="340" y="188" text-anchor="middle" fill="#bae6fd" style="font-size:20px" font-weight="800" class="sc-mono">0</text>
    <rect x="370" y="160" width="40" height="40" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="390" y="188" text-anchor="middle" fill="#fecaca" style="font-size:20px" font-weight="800" class="sc-mono">0</text>
    <text x="430" y="186" fill="#99f6e4" style="font-size:15px" font-weight="700">→ 0100…</text>
  </g>
  <g v-click="2">
    <rect x="40" y="220" width="840" height="42" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="248" text-anchor="middle" fill="#fde68a" style="font-size:20px" font-weight="800" class="sc-mono">0100110110</text>
  </g>
</svg>

<!--
<div dir="rtl">

قانون درهم‌بافی: اول بیت longitude، بعد بیت latitude، و همین‌طور تا آخر. بهش می‌گویند Morton code یا Z-order.

با اولین کلیک جفت اول را بکشید: صفر از LNG و یک از LAT می‌شود <bdi dir="ltr">01</bdi>؛ جفت دوم صفر و صفر می‌شود <bdi dir="ltr">00</bdi>.
کلیک دوم کل دنباله را نشان دهید: <bdi dir="ltr">0100110110</bdi>.

هر جفت متوالی هر دو بُعد را کمی تنگ‌تر می‌کند و در نهایت یک مقدار مرتب می‌سازد که نقاط نزدیک روی نقشه، معمولاً در فضای کلید هم نزدیک می‌مانند. همین locality برای ایندکس مفید است.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Encoding · Base32</div>
<h1 style="font-size:1.9rem">Five Bits Become One Character</h1>
<div class="sc-lead">Alphabet omits <span class="sc-mono">a i l o</span> · Same coords + same precision → same string</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700" class="sc-mono">0123456789bcdefghjkmnpqrstuvwxyz</text>
  <g>
    <rect x="80" y="50" width="280" height="56" rx="10" fill="rgba(21,35,56,0.95)" stroke="#7dd3fc" />
    <text x="220" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Group 1</text>
    <text x="220" y="96" text-anchor="middle" fill="#bae6fd" style="font-size:20px" font-weight="800" class="sc-mono">01001</text>
  </g>
  <g>
    <rect x="400" y="50" width="280" height="56" rx="10" fill="rgba(21,35,56,0.95)" stroke="#fb7185" />
    <text x="540" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Group 2</text>
    <text x="540" y="96" text-anchor="middle" fill="#fecaca" style="font-size:20px" font-weight="800" class="sc-mono">10110</text>
  </g>
  <g v-click="1">
    <text x="220" y="140" text-anchor="middle" fill="#f4c14a" style="font-size:28px" font-weight="800" class="sc-mono">→ 9</text>
    <text x="540" y="140" text-anchor="middle" fill="#f4c14a" style="font-size:28px" font-weight="800" class="sc-mono">→ q</text>
    <rect x="300" y="156" width="160" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="380" y="183" text-anchor="middle" fill="#fde68a" style="font-size:22px" font-weight="800" class="sc-mono">9q</text>
  </g>
  <g v-click="2">
    <rect x="120" y="214" width="680" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="245" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">
      <tspan class="sc-mono">(37.7749, −122.4194) → 9q8yyk8y</tspan>
    </text>
  </g>
</svg>

<!--
<div dir="rtl">

بیت‌های درهم‌بافته را پنج‌تا پنج‌تا گروه می‌کنیم. الفبای ۳۲ کاراکتری Geohash این است: <bdi dir="ltr">0123456789bcdefghjkmnpqrstuvwxyz</bdi>. حروف <bdi dir="ltr">a</bdi>، <bdi dir="ltr">i</bdi>، <bdi dir="ltr">l</bdi> و <bdi dir="ltr">o</bdi> حذف شده‌اند تا خوانایی و ابهام کمتر شود.

با کلیک اول نگاشت را نشان دهید: <bdi dir="ltr">01001 → 9</bdi> و <bdi dir="ltr">10110 → q</bdi>؛ پس ده بیت اول می‌شود <bdi dir="ltr">9q</bdi>.
کلیک دوم نتیجه را کامل کنید: با ادامه‌ی شکستن بازه‌ها به هشت کاراکتر می‌رسیم: <bdi dir="ltr">(37.7749, −122.4194) → 9q8yyk8y</bdi>.

اگر همان مختصات را با همان دقت encode کنید، همیشه همان رشته را می‌گیرید. حالا می‌رسیم به این‌که طول رشته اندازه‌ی فیزیکی سلول را چطور عوض می‌کند.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Precision</div>
<h1 style="font-size:1.95rem">Precision Sets Cell Size</h1>
<div class="sc-lead">+1 character = 5 bits = 32 child cells · Approximate near the equator</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem; align-items:start">
<table class="sc-table" style="font-size:0.92rem">
  <thead>
    <tr><th>Len</th><th>Width × Height</th></tr>
  </thead>
  <tbody>
    <tr><td class="sc-mono">4</td><td class="sc-mono">39.1 km × 19.5 km</td></tr>
    <tr><td class="sc-mono">5</td><td class="sc-mono">4.9 km × 4.9 km</td></tr>
    <tr><td class="sc-mono">6</td><td class="sc-mono">1.2 km × 0.61 km</td></tr>
    <tr><td class="sc-mono">7</td><td class="sc-mono">153 m × 153 m</td></tr>
    <tr><td class="sc-mono">8</td><td class="sc-mono">38 m × 19 m</td></tr>
  </tbody>
</table>

<svg viewBox="0 0 420 230" class="sc-svg">
  <rect x="30" y="20" width="360" height="190" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
  <text x="210" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Parent → 32 children</text>
  <rect x="70" y="70" width="280" height="120" rx="8" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
  <!-- 4x8 hint of 32 -->
  <g stroke="#5eead4" stroke-width="1" fill="rgba(94,234,212,0.08)">
    <rect x="82" y="82" width="30" height="22" /><rect x="116" y="82" width="30" height="22" /><rect x="150" y="82" width="30" height="22" /><rect x="184" y="82" width="30" height="22" />
    <rect x="218" y="82" width="30" height="22" /><rect x="252" y="82" width="30" height="22" /><rect x="286" y="82" width="30" height="22" /><rect x="320" y="82" width="30" height="22" />
    <rect x="82" y="110" width="30" height="22" /><rect x="116" y="110" width="30" height="22" /><rect x="150" y="110" width="30" height="22" /><rect x="184" y="110" width="30" height="22" />
    <rect x="218" y="110" width="30" height="22" /><rect x="252" y="110" width="30" height="22" /><rect x="286" y="110" width="30" height="22" /><rect x="320" y="110" width="30" height="22" />
    <rect x="82" y="138" width="30" height="22" /><rect x="116" y="138" width="30" height="22" /><rect x="150" y="138" width="30" height="22" /><rect x="184" y="138" width="30" height="22" />
    <rect x="218" y="138" width="30" height="22" /><rect x="252" y="138" width="30" height="22" /><rect x="286" y="138" width="30" height="22" /><rect x="320" y="138" width="30" height="22" />
    <rect x="82" y="166" width="30" height="22" /><rect x="116" y="166" width="30" height="22" /><rect x="150" y="166" width="30" height="22" /><rect x="184" y="166" width="30" height="22" />
    <rect x="218" y="166" width="30" height="22" /><rect x="252" y="166" width="30" height="22" /><rect x="286" y="166" width="30" height="22" /><rect x="320" y="166" width="30" height="22" />
  </g>
</svg>
</div>

<!--
<div dir="rtl">

هر کاراکتر اضافه پنج بیت است؛ یعنی هر سلول به ۳۲ فرزند شکسته می‌شود. جدول ابعاد تقریبی نزدیک استوا را بخوانید: طول ۴ تا ۸، از ده‌ها کیلومتر تا چند ده متر.

عرض سلول با زیاد شدن latitude کوچک‌تر می‌شود، در حالی که ارتفاع تقریباً پایدارتر می‌ماند. دور و بر San Francisco یک سلول شش‌کاراکتری نزدیکِ یک کیلومتر عرض دارد؛ برای سناریوی <bdi dir="ltr">500 m</bdi> همین مقیاس بعداً مهم می‌شود.

از این به بعد رشته فقط یک برچسب نیست؛ یک کلید ایندکس است که بازه‌اش را می‌توانیم اسکن کنیم.

</div>
-->

---
layout: default
class: sc
section: Indexing
---

<div class="sc-kicker">Indexing</div>
<h1 style="font-size:1.9rem">Prefixes Become Index Ranges</h1>
<div class="sc-lead">Shared prefix ⇒ recursive containment · Index the Geohash string</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <text x="40" y="36" fill="#eaf0f8" style="font-size:16px" font-weight="800" class="sc-mono">9q → 9q8 → 9q8y → 9q8yyk</text>
  <!-- sorted index band -->
  <rect x="40" y="58" width="840" height="70" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="60" y="88" fill="#93a6bd" style="font-size:12px" font-weight="700">Sorted index keys</text>
  <rect x="200" y="98" width="420" height="18" rx="4" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
  <text x="210" y="112" fill="#042f2e" style="font-size:11px" font-weight="800" class="sc-mono">9q8yyk… contiguous band</text>
  <text x="200" y="148" fill="#99f6e4" style="font-size:12px" font-weight="700">lower inclusive</text>
  <text x="520" y="148" fill="#fecaca" style="font-size:12px" font-weight="700">upper exclusive</text>
  <rect x="40" y="168" width="430" height="96" rx="12" fill="rgba(21,35,56,0.95)" stroke="#5eead4" />
  <text x="56" y="198" fill="#93a6bd" style="font-size:12px" font-weight="700">Prefix predicate</text>
  <text x="56" y="228" fill="#99f6e4" style="font-size:15px" font-weight="800" class="sc-mono">geohash LIKE '9q8yyk%'</text>
  <text x="56" y="252" fill="#64748b" style="font-size:11px">PostgreSQL: text_pattern_ops helps indexed LIKE</text>
  <rect x="490" y="168" width="390" height="96" rx="12" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" />
  <text x="506" y="198" fill="#93a6bd" style="font-size:12px" font-weight="700">Equivalent range span</text>
  <text x="506" y="224" fill="#fde68a" style="font-size:13px" font-weight="800" class="sc-mono">geohash &gt;= '9q8yyk'</text>
  <text x="506" y="248" fill="#fde68a" style="font-size:13px" font-weight="800" class="sc-mono">AND geohash &lt; '9q8yym'</text>
</svg>

<!--
<div dir="rtl">

پیشوند مشترک یعنی سلول کوچک‌تر داخل سلول بزرگ‌تر است: <bdi dir="ltr">9q</bdi> تا <bdi dir="ltr">9q8yyk</bdi>. در عمل Geohash را کنار latitude و longitude خام ذخیره می‌کنیم و روی رشته ایندکس می‌گذاریم.

نوار فیروزه‌ای را نشان دهید: کلیدهای مربوط در ایندکس مرتب، یک بازه‌ی پیوسته‌اند. حد پایین inclusive و حد بالا exclusive است؛ اسکن روی کران بالا متوقف می‌شود.

دو پیش‌بین کوتاه را بخوانید: <bdi dir="ltr">LIKE '9q8yyk%'</bdi> و بازه‌ی <bdi dir="ltr">&gt;= '9q8yyk' AND &lt; '9q8yym'</bdi>. در الفبای Geohash، بعد از <bdi dir="ltr">k</bdi> حرف <bdi dir="ltr">m</bdi> می‌آید. این هم‌ارزی برای مقادیر معتبر Geohash با ترتیب سازگار برقرار است؛ در PostgreSQL برای prefix <bdi dir="ltr">LIKE</bdi> ایندکس‌شده معمولاً به <bdi dir="ltr">text_pattern_ops</bdi> نیاز دارید و قواعد ایندکس در هر دیتابیس فرق می‌کند.

</div>
-->

---
layout: default
class: sc
section: Boundary Problem
---

<div class="sc-kicker">Failure Mode</div>
<h1 style="font-size:1.95rem">The Boundary Problem</h1>
<div class="sc-lead">Nearby across an edge can share little or no prefix</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <rect x="80" y="30" width="320" height="200" rx="8" fill="rgba(21,35,56,0.85)" stroke="#7dd3fc" stroke-width="2" />
  <text x="240" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Cell A</text>
  <rect x="400" y="30" width="320" height="200" rx="8" fill="rgba(21,35,56,0.85)" stroke="#fb7185" stroke-width="2" />
  <text x="560" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Cell B</text>
  <circle cx="360" cy="140" r="12" fill="#7dd3fc" stroke="#eaf0f8" stroke-width="2" />
  <text x="360" y="176" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">User</text>
  <rect x="430" y="128" width="18" height="18" rx="3" fill="#34d399" />
  <text x="439" y="176" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Restaurant · 50 m away</text>
  <line x1="372" y1="140" x2="430" y2="137" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
  <text x="400" y="122" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">50 m</text>
  <g v-click="1">
    <rect x="100" y="70" width="280" height="140" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2.4" stroke-dasharray="6 4" />
    <text x="240" y="250" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Center-only search misses it · different cell</text>
  </g>
</svg>

<!--
<div dir="rtl">

جهت استلزام مهم است: اگر دو نقطه پیشوند مشترک بلند داشته باشند، در یک سلول کوچک‌اند. ولی برعکسش همیشه درست نیست. مجاورت واقعی می‌تواند درست روی مرز باشد؛ با پیشوند کم یا حتی بدون پیشوند مشترک مفید.

کاربر را درست داخل لبه‌ی سلول A و رستوران را آن‌طرف مرز در سلول B نشان دهید؛ فاصله حدود <bdi dir="ltr">50 m</bdi>. با کلیک، ناحیه‌ی جستجوی فقط-مرکز را ظاهر کنید: رستوران بیرون می‌ماند.

منبع نزدیک یک تقسیم بزرگ‌تر، مثالی حدود دو متر هم می‌آورد؛ مختصات یا هش دقیق در دسترس نیست، پس روی اصل مسئله بمانید: فقط سلول مرکز کافی نیست. اسلاید بعد همسایه‌ها را اضافه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Coverage
---

<div class="sc-kicker">Coverage</div>
<h1 style="font-size:1.9rem">Search the Center and Eight Neighbors</h1>
<div class="sc-lead">9 candidate cells · north-up · one prefix lookup per cell</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <!-- 3x3 grid -->
  <g font-weight="800" class="sc-mono">
    <rect x="210" y="20" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="290" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:12px">NW</text>
    <text x="290" y="76" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yyj</text>
    <rect x="380" y="20" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="460" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:12px">N</text>
    <text x="460" y="76" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yym</text>
    <rect x="550" y="20" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="630" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:12px">NE</text>
    <text x="630" y="76" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yyt</text>
    <rect x="210" y="108" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="290" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">W</text>
    <text x="290" y="164" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yyh</text>
    <rect x="380" y="108" width="160" height="78" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="3" />
    <text x="460" y="140" text-anchor="middle" fill="#fde68a" style="font-size:12px">CENTER</text>
    <text x="460" y="164" text-anchor="middle" fill="#f4c14a" style="font-size:16px">9q8yyk</text>
    <rect x="550" y="108" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="630" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">E</text>
    <text x="630" y="164" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yys</text>
    <rect x="210" y="196" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="290" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SW</text>
    <text x="290" y="252" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yy5</text>
    <rect x="380" y="196" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">S</text>
    <text x="460" y="252" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yy7</text>
    <rect x="550" y="196" width="160" height="78" rx="10" fill="rgba(21,35,56,0.92)" stroke="#64748b" stroke-width="1.8" />
    <text x="630" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SE</text>
    <text x="630" y="252" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">9q8yye</text>
  </g>
</svg>

<!--
<div dir="rtl">

شبکه‌ی ۳×۳ را شمال‌بالا بخوانید و ردیف‌به‌ردیف بروید: بالا NW و N و NE، وسط W و CENTER و E، پایین SW و S و SE. مرکز <bdi dir="ltr">9q8yyk</bdi> را با حاشیه طلایی مشخص کنید.

چهار همسایه‌ی اصلی و چهار قطری، نقاطی را که درست آن‌سوی مرز نشسته‌اند برمی‌گردانند؛ همان مشکلی که اسلاید قبل دیدیم. برای هر سلول کاندید یک lookup پیشوندی می‌زنیم. کتابخانه‌های Geohash معمولاً همسایه را آماده می‌دهند؛ لازم نیست دستی بیت‌ها را بسازید.

شرط پوشش هنوز مانده: اندازه‌ی سلول باید با شعاع جور باشد. اگر سلول خیلی کوچک باشد، همین نه خانه هم کم می‌آید. اسلاید بعد برای <bdi dir="ltr">500 m</bdi> دقت را انتخاب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Coverage
---

<div class="sc-kicker">Coverage · Precision</div>
<h1 style="font-size:1.85rem">Pick a Precision for 500 m</h1>
<div class="sc-lead">Cell width ≥ radius · Cell height ≥ radius · sizes approximate</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-card-title" style="color:#fecaca">Too many candidates</div>
    <div class="sc-mono mt-2" style="font-size:1.05rem; color:#eaf0f8">5</div>
    <div class="sc-card-sub mt-1" style="font-size:0.92rem">4.9 km × 4.9 km</div>
    <div class="muted mt-2" style="font-size:0.85rem">Grid ≈ 15 km × 15 km</div>
  </div>
  <div class="sc-card good" style="padding:0.85rem; border-color:rgba(244,193,74,0.55); background:rgba(244,193,74,0.1)">
    <div class="sc-card-title" style="color:#fde68a">Fits this example</div>
    <div class="sc-mono mt-2" style="font-size:1.05rem; color:#f4c14a">6</div>
    <div class="sc-card-sub mt-1" style="font-size:0.92rem">1.2 km × 0.6 km</div>
    <div class="muted mt-2" style="font-size:0.85rem">Grid ≈ 3.6 km × 1.8 km</div>
  </div>
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-card-title" style="color:#fecaca">Can miss results</div>
    <div class="sc-mono mt-2" style="font-size:1.05rem; color:#eaf0f8">7</div>
    <div class="sc-card-sub mt-1" style="font-size:0.92rem">153 m × 153 m</div>
    <div class="muted mt-2" style="font-size:0.85rem">Grid ≈ 460 m × 460 m</div>
  </div>
</div>

<div class="mt-4 sc-chips" style="justify-content:center">
  <span class="sc-chip gold" style="font-size:0.85rem">Longest prefix whose local cell still covers the radius</span>
</div>

<!--
<div dir="rtl">

موقعیت کاربر داخل سلول مرکز مهم است. همسایه‌ی آن‌سوی لبه فقط یک سلول کامل در همان محور اضافه می‌کند؛ پس عرض و ارتفاع محلی سلول باید دست‌کم به اندازه‌ی شعاع باشد.

طولانی‌ترین پیشوندی را بردارید که هنوز این شرط را نگه می‌دارد. برای این درس، شش کاراکتر مناسب است. هفت کاراکتر می‌تواند رستوران ۴۰۰ متری را قبل از فیلتر فاصله از دست بدهد؛ پنج کاراکتر کاندیداها را زیاد می‌کند.

در عرض‌های جغرافیایی دیگر یا شعاع بزرگ‌تر، ابعاد محلی را چک کنید. اگر شبکه‌ی ثابت ۹تایی کافی نبود، همه‌ی سلول‌های متقاطع با دایره را پوشش دهید. تعداد کاندیدا را هم در مناطق شلوغ و خلوت اندازه بگیرید.

</div>
-->

---
layout: default
class: sc
section: Filter
---

<div class="sc-kicker">Distance Filter</div>
<h1 style="font-size:1.85rem">Filter Candidates by Actual Distance</h1>
<div class="sc-lead">Index coverage is rectangular · Keep distance ≤ 500 m · Sort nearest first</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <!-- faint 3x3 -->
  <g stroke="#2a3f5c" fill="rgba(21,35,56,0.55)" stroke-width="1.5">
    <rect x="250" y="20" width="120" height="70" rx="6" />
    <rect x="380" y="20" width="120" height="70" rx="6" />
    <rect x="510" y="20" width="120" height="70" rx="6" />
    <rect x="250" y="100" width="120" height="70" rx="6" />
    <rect x="380" y="100" width="120" height="70" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <rect x="510" y="100" width="120" height="70" rx="6" />
    <rect x="250" y="180" width="120" height="70" rx="6" />
    <rect x="380" y="180" width="120" height="70" rx="6" />
    <rect x="510" y="180" width="120" height="70" rx="6" />
  </g>
  <circle cx="440" cy="135" r="78" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2.4" stroke-dasharray="6 4" />
  <circle cx="440" cy="135" r="8" fill="#7dd3fc" stroke="#eaf0f8" stroke-width="2" />
  <text x="440" y="118" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">User</text>
  <g v-click="1">
    <!-- accepted square inside across boundary -->
    <rect x="502" y="118" width="14" height="14" rx="2" fill="#34d399" />
    <text x="560" y="130" fill="#a7f3d0" style="font-size:12px" font-weight="800">KEEP · cross-boundary</text>
    <!-- accepted in center -->
    <rect x="410" y="150" width="14" height="14" rx="2" fill="#34d399" />
    <text x="360" y="162" text-anchor="end" fill="#a7f3d0" style="font-size:12px" font-weight="800">KEEP</text>
    <!-- rejected corner outside circle: diamond -->
    <polygon points="300,210 310,200 320,210 310,220" fill="#fb7185" />
    <text x="250" y="214" text-anchor="end" fill="#fecaca" style="font-size:12px" font-weight="800">REJECT · corner</text>
    <!-- rejected far in NE -->
    <polygon points="580,48 590,38 600,48 590,58" fill="#fb7185" />
    <text x="610" y="52" fill="#fecaca" style="font-size:12px" font-weight="800">REJECT</text>
  </g>
</svg>

<!--
<div dir="rtl">

پوشش ایندکس یک ناحیه‌ی مستطیلی از سلول‌ها برمی‌گرداند، نه خود دایره. بنابراین با مختصات خام، فاصله را حساب می‌کنیم: Haversine یا تابع فاصله‌ی دیتابیس. فقط فاصله‌ی کمتر یا مساوی <bdi dir="ltr">500 m</bdi> را نگه می‌داریم و بر اساس فاصله مرتب می‌کنیم.

با کلیک، مارکرهای قبول و رد را نشان دهید. قبول‌ها مربع سبز: یکی آن‌سوی مرز ولی داخل دایره. ردها لوزی قرمز: یکی در گوشه‌ی شبکه بیرون دایره. شکل و برچسب هر دو فرق دارند تا روی ویدیو فقط به رنگ وابسته نباشیم.

</div>
-->

---
layout: default
class: sc
section: End to End
---

<div class="sc-kicker">Request Path</div>
<h1 style="font-size:1.8rem">The Restaurant Search End to End</h1>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <text x="40" y="28" fill="#99f6e4" style="font-size:14px" font-weight="800">Find candidates</text>
  <rect x="40" y="42" width="840" height="100" rx="14" fill="rgba(94,234,212,0.07)" stroke="#5eead4" />
  <g class="sc-mono" style="font-size:13px" font-weight="700">
    <rect x="58" y="62" width="140" height="60" rx="10" fill="rgba(21,35,56,0.95)" stroke="#7dd3fc" />
    <text x="128" y="88" text-anchor="middle" fill="#bae6fd">User location</text>
    <text x="128" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">encode</text>
    <text x="210" y="98" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="230" y="62" width="150" height="60" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" />
    <text x="305" y="88" text-anchor="middle" fill="#fde68a">6-char Geohash</text>
    <text x="305" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">center cell</text>
    <text x="392" y="98" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="412" y="62" width="170" height="60" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" />
    <text x="497" y="88" text-anchor="middle" fill="#fde68a">Center + 8</text>
    <text x="497" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">neighbors</text>
    <text x="594" y="98" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="614" y="62" width="240" height="60" rx="10" fill="rgba(21,35,56,0.95)" stroke="#5eead4" />
    <text x="734" y="88" text-anchor="middle" fill="#99f6e4">9 prefix lookups</text>
    <text x="734" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">candidate restaurants</text>
  </g>
  <text x="40" y="172" fill="#fde68a" style="font-size:14px" font-weight="800">Return results</text>
  <rect x="40" y="186" width="520" height="78" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
  <text x="60" y="222" fill="#eaf0f8" style="font-size:15px" font-weight="700">500 m distance filter</text>
  <text x="300" y="222" fill="#93a6bd" style="font-size:18px">→</text>
  <text x="330" y="222" fill="#eaf0f8" style="font-size:15px" font-weight="700">Sort nearest first</text>
  <rect x="580" y="186" width="300" height="78" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
  <text x="730" y="218" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Write path</text>
  <text x="730" y="242" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Restaurant added/moved</text>
  <text x="730" y="258" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Update coords + Geohash</text>
</svg>

<!--
<div dir="rtl">

یک‌بار کل درخواست را از روی دو نوار روایت کنید. اول Find candidates: موقعیت کاربر → Geohash شش‌کاراکتری → مرکز به‌اضافه‌ی هشت همسایه → نه lookup پیشوندی. بعد Return results: فیلتر <bdi dir="ltr">500 m</bdi> و مرتب‌سازی نزدیک‌ترین‌ها.

جعبه‌ی Write path را نشان دهید: وقتی رستوران اضافه یا جابه‌جا می‌شود، مختصات و Geohash با هم به‌روز می‌شوند تا ایندکس با واقعیت یکی بماند. بدون این به‌روزرسانی، پوشش سلول‌ها کاندیدای کهنه برمی‌گرداند. اپ واقعی معمولاً باز بودن رستوران یا محدوده‌ی ارسال را هم فیلتر می‌کند؛ آن لایه‌ها بعد از همین هسته‌ی مکانی می‌آیند.

</div>
-->

---
layout: default
class: sc
section: Writes
---

<div class="sc-kicker">Live Locations</div>
<h1 style="font-size:1.85rem">Moving Drivers Change the Write Path</h1>
<div class="sc-lead">GPS update → Recompute Geohash → Update live location</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <rect x="40" y="30" width="420" height="220" rx="14" fill="rgba(94,234,212,0.07)" stroke="#5eead4" stroke-width="2" />
  <text x="250" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Live driver state</text>
  <text x="250" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Redis · latest Geohash</text>
  <text x="250" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:13px">TTL / heartbeat expires stale entries</text>
  <text x="250" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Fast nearby lookups on active fleet</text>
  <rect x="120" y="186" width="260" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#5eead4" />
  <text x="250" y="212" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">driver → live cell</text>
  <rect x="500" y="30" width="380" height="220" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
  <text x="690" y="62" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Location-event history</text>
  <text x="690" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Separate store / log</text>
  <text x="690" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Append GPS samples over time</text>
  <text x="690" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Analytics, disputes, replay</text>
  <rect x="560" y="186" width="260" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" />
  <text x="690" y="212" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700" class="sc-mono">event stream ≠ live map</text>
</svg>

<!--
<div dir="rtl">

رستوران‌ها نسبتاً ثابت‌اند؛ راننده‌ها نه. هر چند ثانیه یک GPS update می‌آید، پس مسیر نوشتن مرکز طراحی می‌شود: دوباره Geohash را حساب کنید و موقعیت زنده را به‌روز کنید.

سمت چپ را نشان دهید: وضعیت زنده در فروشگاه سریع مثل Redis، با TTL یا heartbeat تا ورودی کهنه نماند. سمت راست: تاریخچه‌ی رویدادهای مکانی جداست؛ برای تحلیل، اختلاف‌ها و replay. وضعیت زنده برای «الان نزدیک کیست» است. قاطی‌کردن این دو، هم حافظه و هم کوئری را سنگین می‌کند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Edge Cases</div>
<h1 style="font-size:1.85rem">Where the Fixed Grid Gets Harder</h1>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem">Narrower toward poles</div>
    <svg viewBox="0 0 240 120" class="sc-svg mt-2">
      <line x1="40" y1="20" x2="120" y2="110" stroke="#7dd3fc" stroke-width="2" />
      <line x1="80" y1="20" x2="120" y2="110" stroke="#7dd3fc" stroke-width="2" />
      <line x1="120" y1="20" x2="120" y2="110" stroke="#f4c14a" stroke-width="2.4" />
      <line x1="160" y1="20" x2="120" y2="110" stroke="#7dd3fc" stroke-width="2" />
      <line x1="200" y1="20" x2="120" y2="110" stroke="#7dd3fc" stroke-width="2" />
      <text x="120" y="18" text-anchor="middle" fill="#93a6bd" style="font-size:11px">longitude lines</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem">Uneven candidate counts</div>
    <svg viewBox="0 0 240 120" class="sc-svg mt-2">
      <rect x="20" y="30" width="90" height="70" rx="6" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <circle cx="40" cy="50" r="3" fill="#34d399" /><circle cx="55" cy="58" r="3" fill="#34d399" />
      <circle cx="48" cy="70" r="3" fill="#34d399" /><circle cx="70" cy="48" r="3" fill="#34d399" />
      <circle cx="62" cy="78" r="3" fill="#34d399" /><circle cx="80" cy="66" r="3" fill="#34d399" />
      <text x="65" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">City</text>
      <rect x="130" y="30" width="90" height="70" rx="6" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <circle cx="175" cy="65" r="3" fill="#34d399" />
      <text x="175" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Rural</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem">Wraparound at ±180°</div>
    <svg viewBox="0 0 240 120" class="sc-svg mt-2">
      <rect x="20" y="35" width="70" height="55" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
      <rect x="150" y="35" width="70" height="55" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
      <text x="55" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">+179°</text>
      <text x="185" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">−179°</text>
      <text x="120" y="68" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">IDL</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

نزدیک قطب، خطوط longitude به هم می‌رسند و سلول‌ها باریک‌تر می‌شوند؛ همان شرط «عرض محلی ≥ شعاع» سخت‌تر می‌شود. شبکه‌ی ثابت در شهر شلوغ و روستای خلوت تعداد کاندیدای خیلی متفاوتی می‌دهد.

دور خط بین‌المللی تاریخ، نقاط مجاور روی نقشه می‌توانند دو سر بازه‌ی <bdi dir="ltr">±180°</bdi> باشند. سلول‌های قطبی هم باریک و ناخوشایندند. وقتی این لبه‌ها برای محصول مهم‌اند، گزینه‌هایی مثل S2 مطرح می‌شوند. اسلاید بعد نشان می‌دهد Geohash فقط برای nearby نیست.

</div>
-->

---
layout: default
class: sc
section: Beyond Search
---

<div class="sc-kicker">Other Uses</div>
<h1 style="font-size:1.85rem">Beyond Nearby Search</h1>
<div class="sc-lead">Heat maps · Group by cell · Roll up · Partition · Watch hot partitions</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <rect x="40" y="24" width="420" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="250" y="54" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Ride requests · roll up</text>
  <g>
    <rect x="70" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
    <rect x="128" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect x="186" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
    <rect x="244" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <rect x="302" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.28)" stroke="#5eead4" />
    <rect x="360" y="80" width="50" height="40" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="250" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">6-character cells</text>
    <text x="250" y="175" text-anchor="middle" fill="#fde68a" style="font-size:16px">↓ shorter prefix</text>
    <rect x="120" y="190" width="260" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="250" y="213" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Larger area aggregate</text>
  </g>
  <rect x="500" y="24" width="380" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="690" y="54" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Partition by prefix</text>
  <rect x="540" y="90" width="300" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
  <text x="690" y="132" text-anchor="middle" fill="#f4c14a" style="font-size:22px" font-weight="800" class="sc-mono">9q</text>
  <text x="690" y="200" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Hot partition → split / more servers</text>
</svg>

<!--
<div dir="rtl">

Geohash فقط برای nearby نیست. سمت چپ را نشان دهید: درخواست‌های سفر را در سلول‌های شش‌کاراکتری بشمارید؛ برای زوم‌اوت، پیشوند کوتاه‌تر را roll up کنید تا heat map ناحیه‌ی بزرگ‌تر ساخته شود.

سمت راست: داده‌ی راننده را می‌توان با پیشوند پارتیشن کرد؛ مثلاً <bdi dir="ltr">9q</bdi>. ترافیک نامتوازن یعنی بعضی پارتیشن‌ها داغ می‌شوند. همان‌جا یا منطقه را بشکنید یا سرور بیشتری بدهید. این کاربردها همان رشته‌ی سلولی را دوباره مصرف می‌کنند، فقط با هدف تحلیل و مقیاس به‌جای شعاع جستجو.

</div>
-->

---
layout: default
class: sc
section: Ecosystem
---

<div class="sc-kicker">In Practice</div>
<h1 style="font-size:1.85rem">Geohash in Existing Systems</h1>

<div class="sc-grid-3 mt-4" style="gap:0.8rem">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#fde68a">Redis</div>
    <div class="mt-3 sc-mono" style="font-size:1.05rem; font-weight:700; color:#eaf0f8">GEOSEARCH</div>
    <div class="sc-card-sub mt-3">Geohash-based scores in sorted sets · candidates then distance filter · prefer GEOSEARCH over GEORADIUS · memory bounds active data</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#99f6e4">Elasticsearch</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#eaf0f8">geohash grid aggregation</div>
    <div class="sc-card-sub mt-3">Grid buckets for heat maps · geo_point distance queries are a separate path</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#bae6fd">SQL</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#eaf0f8">Indexed string column</div>
    <div class="sc-card-sub mt-3">Same prefix-span idea · PostGIS / MongoDB 2dsphere can simplify nearby when already available</div>
  </div>
</div>

<!--
<div dir="rtl">

در Redis، موقعیت‌ها با امتیاز عددی مبتنی بر Geohash داخل sorted set می‌نشینند؛ سیستم کاندیدا می‌گیرد و فاصله را فیلتر می‌کند. ترجیح مستند فعلی <bdi dir="ltr">GEOSEARCH</bdi> است نه <bdi dir="ltr">GEORADIUS</bdi>، و داده‌ی فعال باید در حافظه جا شود.

در Elasticsearch، aggregation شبکه‌ی Geohash برای heat map است؛ کوئری فاصله روی <bdi dir="ltr">geo_point</bdi> مسیر جداگانه‌ای است. در SQL همان ایده‌ی بازه‌ی پیشوند روی ستون رشته‌ای ایندکس‌شده را دارید. اگر PostGIS یا MongoDB با <bdi dir="ltr">2dsphere</bdi> از قبل هست، جستجوی nearby می‌تواند ساده‌تر شود.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Choosing an Index</div>
<h1 style="font-size:1.75rem">Match the Spatial Index to the Job</h1>

<div class="mt-3" style="display:flex; flex-direction:column; gap:0.45rem">
  <div class="sc-row" style="padding:0.55rem 0.85rem">
    <span class="sc-chip gold" style="font-size:0.78rem; min-width:7.5rem; justify-content:center">Geohash</span>
    <span style="color:#eaf0f8; font-weight:600">Simple ordered key</span>
    <span class="muted" style="margin-left:auto; font-size:0.9rem">Boundary + distortion limits</span>
  </div>
  <div class="sc-row" style="padding:0.55rem 0.85rem">
    <span class="sc-chip teal" style="font-size:0.78rem; min-width:7.5rem; justify-content:center">Quadtree</span>
    <span style="color:#eaf0f8; font-weight:600">Uneven density</span>
    <span class="muted" style="margin-left:auto; font-size:0.9rem">Adaptive split · may rebalance</span>
  </div>
  <div class="sc-row" style="padding:0.55rem 0.85rem">
    <span class="sc-chip" style="font-size:0.78rem; min-width:7.5rem; justify-content:center; border-color:rgba(125,211,252,0.45); color:#bae6fd">S2</span>
    <span style="color:#eaf0f8; font-weight:600">Global coverage</span>
    <span class="muted" style="margin-left:auto; font-size:0.9rem">Stronger model · more complexity</span>
  </div>
  <div class="sc-row" style="padding:0.55rem 0.85rem">
    <span class="sc-chip" style="font-size:0.78rem; min-width:7.5rem; justify-content:center; border-color:rgba(216,180,254,0.45); color:#e9d5ff">H3</span>
    <span style="color:#eaf0f8; font-weight:600">Hexagonal analytics</span>
    <span class="muted" style="margin-left:auto; font-size:0.9rem">Great aggregates · imperfect nesting</span>
  </div>
  <div class="sc-row" style="padding:0.55rem 0.85rem">
    <span class="sc-chip" style="font-size:0.78rem; min-width:7.5rem; justify-content:center; border-color:rgba(251,113,133,0.45); color:#fecaca">R-tree</span>
    <span style="color:#eaf0f8; font-weight:600">Shapes and overlap</span>
    <span class="muted" style="margin-left:auto; font-size:0.9rem">Delivery zones · boundaries</span>
  </div>
</div>

<!--
<div dir="rtl">

Geohash را وقتی می‌خواهید که یک کلید مرتب ساده و ایندکس رشته‌ای کافی باشد؛ محدودیت مرز و اعوجاج را پذیرفته‌اید. Quadtree برای چگالی نامتوازن، با تقسیم تطبیقی و احتمال نیاز به rebalance. S2 برای پوشش جهانی قوی‌تر با پیچیدگی بیشتر. H3 برای تحلیل شش‌ضلعی عالی است ولی تودرتویی کامل نیست. R-tree وقتی شکل و هم‌پوشانی مهم است؛ مثل محدوده‌ی ارسال یا مرز پهنه‌ها.

انتخاب ایندکس مکانی تابع کار است، نه مد روز.

</div>
-->

---
layout: default
class: sc
section: Implementation
---

<div class="sc-kicker">Production Ops</div>
<h1 style="font-size:1.8rem">From the Algorithm to Production Code</h1>
<div class="sc-lead">Prefer a maintained library · mind the edge cases</div>

<div class="sc-grid-2 mt-3" style="gap:0.9rem; align-items:start">
  <div style="display:flex; flex-direction:column; gap:0.55rem">
    <div class="sc-card" style="padding:0.75rem 1rem"><div class="sc-card-title">Encode</div><div class="sc-card-sub">Coordinates → Geohash string at a precision</div></div>
    <div class="sc-card" style="padding:0.75rem 1rem"><div class="sc-card-title">Decode</div><div class="sc-card-sub">String → cell center / bounding box</div></div>
    <div class="sc-card" style="padding:0.75rem 1rem"><div class="sc-card-title">Find neighbors</div><div class="sc-card-sub">Build the covering set of cells</div></div>
    <div class="sc-card" style="padding:0.75rem 1rem"><div class="sc-card-title">Filter by distance</div><div class="sc-card-sub">Exact radius on raw coordinates</div></div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(244,193,74,0.45); background:rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a">Checklist</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.55rem; font-size:1.05rem; color:#eaf0f8; font-weight:600">
      <div>Precision</div>
      <div>Covering</div>
      <div>Date Line</div>
      <div>Poles</div>
    </div>
    <div class="mt-4 muted" style="font-size:0.9rem">Maintain library code for bit math and neighbors</div>
  </div>
</div>

<!--
<div dir="rtl">

چهار عملیات اصلی را بگویید: Encode، Decode، Find neighbors، Filter by distance. در پروداکشن ترجیح بدهید کتابخانه‌ی نگهداری‌شده این‌ها را انجام دهد؛ اشتباه در همسایه یا Base32 دیر و گران بیرون می‌زند.

چک‌لیست فصل را مرور کنید: دقت مناسب شعاع، پوشش کافی سلول‌ها، خط تاریخ، و قطب‌ها. پیاده‌سازی را در همین سطح عملیات نگه دارید؛ در extract کد TypeScript بازسازی‌شده یا بنچمارک نامعتبر نداریم، پس روی رفتار درست تأکید کنید نه روی یک فایل خاص.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.85rem">Cover the Area, Then Filter</h1>
<div class="sc-lead"><span class="sc-mono">Encode → Cover → Query → Filter</span></div>

<svg viewBox="0 0 920 250" class="sc-svg">
  <circle cx="360" cy="125" r="88" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2.4" stroke-dasharray="6 4" />
  <g stroke="#2a3f5c" fill="rgba(21,35,56,0.7)" stroke-width="1.5">
    <rect x="250" y="40" width="70" height="55" rx="5" />
    <rect x="325" y="40" width="70" height="55" rx="5" />
    <rect x="400" y="40" width="70" height="55" rx="5" />
    <rect x="250" y="100" width="70" height="55" rx="5" />
    <rect x="325" y="100" width="70" height="55" rx="5" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <rect x="400" y="100" width="70" height="55" rx="5" />
    <rect x="250" y="160" width="70" height="55" rx="5" />
    <rect x="325" y="160" width="70" height="55" rx="5" />
    <rect x="400" y="160" width="70" height="55" rx="5" />
  </g>
  <circle cx="360" cy="125" r="7" fill="#7dd3fc" />
  <text x="360" y="30" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coverage first</text>
  <text x="360" y="238" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Then exact distance test</text>
  <rect x="520" y="50" width="360" height="150" rx="14" fill="rgba(21,35,56,0.95)" stroke="#fb7185" />
  <text x="700" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Check understanding</text>
  <text x="700" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">For a 500 m search, what</text>
  <text x="700" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">can go wrong with seven</text>
  <text x="700" y="182" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">characters and only nine cells?</text>
</svg>

<!--
<div dir="rtl">

چند ثانیه سکوت بدهید تا بیننده جواب بدهد. مشکل این است: شبکه‌ی هفت‌کاراکتری با فقط نه سلول می‌تواند رستوران‌های معتبر را قبل از شروع فیلتر فاصله از قلم بیندازد؛ پوشش ناکافی است.

راه‌حل: سلول محلی بزرگ‌تر، یا پوشش وسیع‌تر از سلول‌هایی که با دایره برخورد می‌کنند. جمع‌بندی نهایی را ببندید: پیشوند رشته برای ایندکس، پوشش سلول برای کامل بودن کاندیداها، و تست دقیق شعاع برای دایره‌ی واقعی. با همین سه قطعه می‌توانید مسیر مختصات تا Geohash و جستجوی <bdi dir="ltr">500 m</bdi> را از اول تا آخر دنبال کنید.

ممنون که همراه بودید.

</div>
-->
