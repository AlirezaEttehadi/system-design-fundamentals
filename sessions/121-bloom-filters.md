---
theme: default
title: Bloom Filters
info: |
  Bloom Filters — System Design Fundamentals, Session 121.
  A Persian-narrated educational video on compact membership checks:
  bit arrays and hash functions, definitely-not vs possibly, false
  positives with no false negatives, sizing, deletion limits, counting
  and cuckoo variants, scalable filters, and database/cache uses.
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
  ogTitle: Bloom Filters
  ogDescription: A cheap membership check before expensive work
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 121</div>
<h1 style="font-size: 3.1rem; line-height: 1.02">Bloom Filters</h1>
<div class="mt-3 text-xl muted leading-snug">Probably, or Definitely Not</div>
<div class="mt-5 text-base" style="color:#eaf0f8; font-weight:700">A cheap membership check before expensive work</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Definitely not</span>
<span style="color:#d5e0ee">Skip the expensive lookup</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Possibly</span>
<span style="color:#d5e0ee">Verify with the real source</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <rect x="24" y="24" width="412" height="272" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.8" />
  <text x="230" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700" letter-spacing="1">BIT ARRAY</text>
  <g class="sc-in" style="--d:.1s">
    <g v-for="(b,i) in [0,1,1,0,1,1,0,1,0,0]" :key="i">
      <rect :x="48 + i*36" y="78" width="30" height="36" rx="6"
        :fill="b ? 'rgba(94,234,212,0.28)' : 'rgba(42,63,92,0.55)'"
        :stroke="b ? '#5eead4' : '#2a3f5c'" stroke-width="1.6" />
      <text :x="63 + i*36" y="101" text-anchor="middle"
        :fill="b ? '#99f6e4' : '#6d829b'" style="font-size:14px" font-weight="800">{{ b }}</text>
    </g>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="140" :y1="130" :x2="100" :y2="175" color="#34d399" :width="2" />
    <ScArrow :x1="320" :y1="130" :x2="360" :y2="175" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.45s">
    <rect x="40" y="180" width="150" height="88" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
    <text x="115" y="212" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Definitely not</text>
    <text x="115" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Skip lookup</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="270" y="180" width="150" height="88" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="345" y="212" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Possibly</text>
    <text x="345" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Verify next</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی <bdi dir="ltr">Bloom Filters</bdi>. سیستم‌های بزرگ زمان زیادی را صرف جست‌وجوی چیزهایی می‌کنند که اصلاً آنجا نیستند. ایده‌ی امروز یک پرسش ارزان قبل از کار گران است: آیا این آیتم اصلاً ممکن است وجود داشته باشد؟

روی اسلاید دو مسیر را ببینید. اگر فیلتر بگوید <bdi dir="ltr">Definitely not</bdi>، می‌توانید جست‌وجوی دیتابیس، دیسک، یا کش را رد کنید. اگر بگوید <bdi dir="ltr">Possibly</bdi>، باید با منبع واقعی تأیید کنید. در ادامه می‌بینیم این ساختار چطور با بیت‌ها—نه با خود آیتم‌ها—کار می‌کند، چرا گاهی اشتباه مثبت می‌دهد، و چرا اشتباه منفی در طراحی استاندارد رخ نمی‌دهد.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">The Problem</div>
<h1 style="font-size:1.85rem">Looking for What Isn’t There</h1>
<div class="sc-lead">1 billion usernames · ~20 GB for 20-byte names alone · Many checks confirm absence</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="160" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="110" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Sign-up</text>
    <rect x="50" y="80" width="120" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="110" y="103" text-anchor="middle" fill="#e0f2fe" style="font-size:12px" font-weight="700">username?</text>
    <text x="110" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">millions of</text>
    <text x="110" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">availability checks</text>
    <text x="110" y="210" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">1B users</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="200" :y1="140" :x2="290" :y2="140" color="#3a4d68" :width="2" flow />
    <text x="245" y="120" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">flood</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="300" y="40" width="280" height="200" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="440" y="72" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Database</text>
    <g fill="#fecaca" opacity="0.85">
      <rect x="330" y="95" width="220" height="22" rx="5" fill="rgba(251,113,133,0.15)" />
      <text x="440" y="110" text-anchor="middle" style="font-size:11px" font-weight="700">not found</text>
      <rect x="330" y="128" width="220" height="22" rx="5" fill="rgba(251,113,133,0.15)" />
      <text x="440" y="143" text-anchor="middle" style="font-size:11px" font-weight="700">not found</text>
      <rect x="330" y="161" width="220" height="22" rx="5" fill="rgba(251,113,133,0.15)" />
      <text x="440" y="176" text-anchor="middle" style="font-size:11px" font-weight="700">not found</text>
    </g>
    <text x="440" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Many queries only confirm absence</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <rect x="620" y="70" width="270" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="755" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Hash set alternative</text>
    <text x="755" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">~20 GB</text>
    <text x="755" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">20-byte names alone</text>
  </g>
</svg>

<!--
<div dir="rtl">

سناریوی ثبت‌نام را تصور کنید: یک میلیارد نام کاربری. ساده‌ترین راه این است که هنگام تایپ، دیتابیس را چک کنید؛ اما با میلیون‌ها ثبت‌نام، سیل پرس‌وجو می‌سازید. گزینه‌ی دیگر نگه‌داشتن همه‌ی نام‌ها در یک <bdi dir="ltr">hash set</bdi> داخل حافظه است. حتی اگر هر نام حدود ۲۰ بایت باشد، فقط خود نام‌ها حدود ۲۰ گیگابایت حافظه می‌خواهند—بدون سربار ساختار.

حالا به نام‌هایی که افراد امتحان می‌کنند فکر کنید: خیلی‌هایشان احتمالاً آزادند. یعنی بخش بزرگی از این پرس‌وجوها فقط غیاب را تأیید می‌کنند. سؤال این است: آیا می‌توانیم نام‌های غایب را سریع رد کنیم و فقط موارد مشکوک را به دیتابیس بفرستیم؟ همین کار <bdi dir="ltr">Bloom filter</bdi> است.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Definition</div>
<h1 style="font-size:1.9rem">What a Bloom Filter Does</h1>
<div class="sc-lead">Add an item · Check whether it might be present · Stores bits—not original items</div>

<div class="sc-grid-3 mt-4" style="gap:0.7rem">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">1 · Add</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Add an item</div>
    <div class="sc-card-sub mt-2">Mark a few bit positions for membership</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">2 · Check</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Might it be present?</div>
    <div class="sc-card-sub mt-2">Ask the filter before expensive work</div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(94,234,212,0.35)">
    <div class="sc-chip good" style="font-size:0.7rem">Storage</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Bits only</div>
    <div class="sc-card-sub mt-2">Original items are never stored</div>
  </div>
</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-3">
  <rect x="40" y="30" width="140" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
  <text x="110" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Item</text>
  <ScArrow :x1="190" :y1="65" :x2="260" :y2="65" color="#3a4d68" :width="2" />
  <rect x="270" y="20" width="200" height="90" rx="12" fill="rgba(21,35,56,0.95)" stroke="#5eead4" stroke-width="1.8" />
  <text x="370" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bloom filter</text>
  <text x="370" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:12px">compact bit array</text>
  <ScArrow :x1="480" :y1="50" :x2="560" :y2="40" color="#34d399" :width="2" />
  <ScArrow :x1="480" :y1="80" :x2="560" :y2="95" color="#f4c14a" :width="2" />
  <rect x="570" y="18" width="160" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
  <text x="650" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Definitely not</text>
  <rect x="570" y="78" width="160" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
  <text x="650" y="108" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Possibly</text>
</svg>

<!--
<div dir="rtl">

یک <bdi dir="ltr">Bloom filter</bdi> ساختار داده‌ای فشرده برای بررسی عضویت در مجموعه است. دو عمل اصلی دارد: افزودن آیتم، و پرسیدن اینکه آیا آیتم ممکن است از قبل باشد. جواب همیشه یکی از دو حالت محتاطانه است: قطعاً نیست، یا شاید باشد.

نکته‌ی کلیدی این است که فیلتر خود آیتم‌ها را ذخیره نمی‌کند؛ فقط آرایه‌ای فشرده از بیت‌ها را نگه می‌دارد. به همین دلیل حافظه‌ی کمی می‌گیرد، اما نمی‌تواند همیشه وجود را با قطعیت تأیید کند. جایی می‌درخشد که یک «نه» قطعی اجازه‌ی رد کردن کار گران را بدهد.

</div>
-->

---
layout: default
class: sc
section: Mechanics
---

<div class="sc-kicker">Building Blocks</div>
<h1 style="font-size:1.85rem">Bit Array + Hash Functions</h1>
<div class="sc-lead">Bit array: all 0s initially · k hash functions → k positions</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="120" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="100" y="76" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">item</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="170" :y1="70" :x2="230" :y2="50" color="#3a4d68" :width="1.6" />
    <ScArrow :x1="170" :y1="70" :x2="230" :y2="70" color="#3a4d68" :width="1.6" />
    <ScArrow :x1="170" :y1="70" :x2="230" :y2="90" color="#3a4d68" :width="1.6" />
    <rect x="240" y="28" width="110" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="295" y="47" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">hash₁</text>
    <rect x="240" y="62" width="110" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="295" y="81" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">hash₂</text>
    <rect x="240" y="96" width="110" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="295" y="115" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">hash₃</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <text x="480" y="36" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">10-bit array · positions 0–9</text>
    <g v-for="i in 10" :key="i">
      <rect :x="380 + (i-1)*48" y="55" width="42" height="42" rx="8" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.6" />
      <text :x="401 + (i-1)*48" y="82" text-anchor="middle" fill="#6d829b" style="font-size:16px" font-weight="800">0</text>
      <text :x="401 + (i-1)*48" y="118" text-anchor="middle" fill="#6d829b" style="font-size:11px">{{ i-1 }}</text>
    </g>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="40" y="180" width="840" height="90" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="218" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Same item → same positions while the filter and hashes stay stable</text>
    <text x="460" y="246" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Real systems may use millions or billions of bits—same idea</text>
  </g>
</svg>

<!--
<div dir="rtl">

دو قطعه‌ی سازنده داریم. اول آرایه‌ی بیت‌ها که همه‌شان در ابتدا صفرند. دوم مجموعه‌ای از توابع <bdi dir="ltr">hash</bdi>. هر تابع آیتم را به یک موقعیت در آرایه می‌برد؛ برای همان آیتم، همیشه همان موقعیت‌ها را می‌دهد.

مثال ساده‌ی فصل را دنبال می‌کنیم: آرایه‌ای با ۱۰ موقعیت از صفر تا نه، و سه تابع هش. در سیستم واقعی شاید میلیون‌ها یا میلیاردها بیت داشته باشیم، اما ایده یکی است. پایدار بودن فیلتر و هش‌ها مهم است؛ وگرنه بعداً نمی‌توانید همان موقعیت‌ها را دوباره پیدا کنید.

</div>
-->

---
layout: default
class: sc
section: Add
---

<div class="sc-kicker">Add</div>
<h1 style="font-size:1.85rem">Adding Items: alice and dave</h1>
<div class="sc-lead"><code>alice → [1, 4, 7]</code> · <code>dave → [2, 5, 7]</code> · Set selected bits to 1</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <!-- indices -->
  <g>
    <g v-for="i in 10" :key="'lab'+i">
      <text :x="86 + (i-1)*80" y="36" text-anchor="middle" fill="#6d829b" style="font-size:12px" font-weight="700">{{ i-1 }}</text>
    </g>
  </g>
  <!-- after alice -->
  <g v-click="1">
    <text x="40" y="78" fill="#bae6fd" style="font-size:13px" font-weight="800">alice</text>
    <g v-for="i in 10" :key="'a'+i">
      <rect :x="60 + (i-1)*80" y="55" width="52" height="48" rx="10"
        :fill="[1,4,7].includes(i-1) ? 'rgba(94,234,212,0.3)' : 'rgba(42,63,92,0.45)'"
        :stroke="[1,4,7].includes(i-1) ? '#5eead4' : '#2a3f5c'" stroke-width="1.8" />
      <text :x="86 + (i-1)*80" y="86" text-anchor="middle"
        :fill="[1,4,7].includes(i-1) ? '#99f6e4' : '#6d829b'" style="font-size:18px" font-weight="800">{{ [1,4,7].includes(i-1) ? 1 : 0 }}</text>
    </g>
  </g>
  <!-- after dave -->
  <g v-click="2">
    <text x="40" y="168" fill="#fde68a" style="font-size:13px" font-weight="800">+ dave</text>
    <g v-for="i in 10" :key="'d'+i">
      <rect :x="60 + (i-1)*80" y="145" width="52" height="48" rx="10"
        :fill="[1,2,4,5,7].includes(i-1) ? 'rgba(94,234,212,0.3)' : 'rgba(42,63,92,0.45)'"
        :stroke="(i-1)===7 ? '#f4c14a' : ([1,2,4,5,7].includes(i-1) ? '#5eead4' : '#2a3f5c')"
        :stroke-width="(i-1)===7 ? 2.6 : 1.8" />
      <text :x="86 + (i-1)*80" y="176" text-anchor="middle"
        :fill="[1,2,4,5,7].includes(i-1) ? '#99f6e4' : '#6d829b'" style="font-size:18px" font-weight="800">{{ [1,2,4,5,7].includes(i-1) ? 1 : 0 }}</text>
    </g>
    <text x="460" y="230" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Shared position 7 stays 1 — no usernames stored</text>
  </g>
  <g v-click="3">
    <rect x="180" y="250" width="560" height="40" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="276" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Ones at 1, 2, 4, 5, and 7 · bits only, not names</text>
  </g>
</svg>

<!--
<div dir="rtl">

اول <bdi dir="ltr">alice</bdi> را اضافه می‌کنیم. سه هش موقعیت‌های ۱، ۴ و ۷ را می‌دهند و آن بیت‌ها را یک می‌کنیم. بعد <bdi dir="ltr">dave</bdi>: موقعیت‌های ۲، ۵ و ۷. موقعیت ۷ از قبل یک است؛ همان‌طور می‌ماند. در پایان بیت‌های ۱، ۲، ۴، ۵ و ۷ روشن‌اند.

دقت کنید: هیچ نام کاربری‌ای داخل فیلتر ذخیره نشده—فقط چند بیت. بیت مشترک نشان می‌دهد موقعیت‌ها مالِ یک آیتم واحد نیستند؛ بین آیتم‌ها به اشتراک گذاشته می‌شوند. همین اشتراک بعداً برای حذف و مثبت کاذب مهم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Check
---

<div class="sc-kicker">Check · Miss</div>
<h1 style="font-size:1.85rem">Checking an Item: Definitely Not</h1>
<div class="sc-lead"><code>bob → [0, 4, 8]</code> · Bit 0 = 0 · At least one 0 → definitely not</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g>
    <g v-for="i in 10" :key="'b'+i">
      <rect :x="60 + (i-1)*80" y="40" width="52" height="52" rx="10"
        :fill="[1,2,4,5,7].includes(i-1) ? 'rgba(94,234,212,0.22)' : 'rgba(42,63,92,0.45)'"
        :stroke="[1,2,4,5,7].includes(i-1) ? '#5eead4' : '#2a3f5c'" stroke-width="1.6" />
      <text :x="86 + (i-1)*80" y="73" text-anchor="middle"
        :fill="[1,2,4,5,7].includes(i-1) ? '#99f6e4' : '#6d829b'" style="font-size:18px" font-weight="800">{{ [1,2,4,5,7].includes(i-1) ? 1 : 0 }}</text>
      <text :x="86 + (i-1)*80" y="112" text-anchor="middle" fill="#6d829b" style="font-size:12px">{{ i-1 }}</text>
    </g>
  </g>
  <g v-click="1">
    <rect x="40" y="140" width="200" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="171" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">bob → 0, 4, 8</text>
  </g>
  <g v-click="2">
    <!-- highlight checked bits -->
    <rect x="56" y="36" width="60" height="60" rx="12" fill="none" stroke="#fb7185" stroke-width="3" />
    <rect x="376" y="36" width="60" height="60" rx="12" fill="none" stroke="#f4c14a" stroke-width="3" />
    <rect x="696" y="36" width="60" height="60" rx="12" fill="none" stroke="#fb7185" stroke-width="3" />
    <text x="86" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">0</text>
    <text x="406" y="28" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">1</text>
    <text x="726" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">0</text>
  </g>
  <g v-click="3">
    <rect x="280" y="150" width="480" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="520" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:22px" font-weight="800">Definitely not</text>
    <text x="520" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Skip the database lookup · username available</text>
  </g>
</svg>

<!--
<div dir="rtl">

حالا کسی <bdi dir="ltr">bob</bdi> را امتحان می‌کند. همان سه هش موقعیت‌های ۰، ۴ و ۸ را می‌دهند. بیت ۴ یک است، اما ۰ و ۸ هنوز صفرند. اگر <bdi dir="ltr">bob</bdi> قبلاً اضافه شده بود، هر سه بیت باید یک می‌بودند. چون حداقل یکی صفر است، با قطعیت می‌دانیم هرگز اضافه نشده.

با فرض به‌روز بودن فیلتر، می‌توانید بدون پرس‌وجوی دیتابیس بگویید نام آزاد است. این همان جایی است که «قطعاً نه» کار گران را حذف می‌کند.

</div>
-->

---
layout: default
class: sc
section: False Positive
---

<div class="sc-kicker">False Positive</div>
<h1 style="font-size:1.85rem">Possibly Present</h1>
<div class="sc-lead"><code>carol → [1, 2, 5]</code> · All bits are 1 · Carol was never added</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g>
    <g v-for="i in 10" :key="'c'+i">
      <rect :x="60 + (i-1)*80" y="40" width="52" height="52" rx="10"
        :fill="[1,2,4,5,7].includes(i-1) ? 'rgba(94,234,212,0.22)' : 'rgba(42,63,92,0.45)'"
        :stroke="[1,2,4,5,7].includes(i-1) ? '#5eead4' : '#2a3f5c'" stroke-width="1.6" />
      <text :x="86 + (i-1)*80" y="73" text-anchor="middle"
        :fill="[1,2,4,5,7].includes(i-1) ? '#99f6e4' : '#6d829b'" style="font-size:18px" font-weight="800">{{ [1,2,4,5,7].includes(i-1) ? 1 : 0 }}</text>
      <text :x="86 + (i-1)*80" y="112" text-anchor="middle" fill="#6d829b" style="font-size:12px">{{ i-1 }}</text>
    </g>
  </g>
  <g v-click="1">
    <rect x="40" y="140" width="220" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="150" y="171" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">carol → 1, 2, 5</text>
  </g>
  <g v-click="2">
    <rect x="136" y="36" width="60" height="60" rx="12" fill="none" stroke="#f4c14a" stroke-width="3" />
    <rect x="216" y="36" width="60" height="60" rx="12" fill="none" stroke="#f4c14a" stroke-width="3" />
    <rect x="456" y="36" width="60" height="60" rx="12" fill="none" stroke="#f4c14a" stroke-width="3" />
    <text x="166" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">alice</text>
    <text x="246" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">dave</text>
    <text x="486" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">dave</text>
  </g>
  <g v-click="3">
    <rect x="300" y="140" width="520" height="130" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="560" y="185" text-anchor="middle" fill="#fde68a" style="font-size:20px" font-weight="800">False positive · Possibly present</text>
    <text x="560" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Bits set by alice and dave · carol was never added</text>
    <text x="560" y="248" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Safe here: confirm against the database</text>
  </g>
</svg>

<!--
<div dir="rtl">

حالا <bdi dir="ltr">carol</bdi>: هش‌ها موقعیت‌های ۱، ۲ و ۵ را می‌دهند. بیت ۱ را <bdi dir="ltr">alice</bdi> روشن کرده؛ ۲ و ۵ را <bdi dir="ltr">dave</bdi>. هر سه یک‌اند، پس فیلتر می‌گوید شاید وجود دارد—در حالی که هرگز <bdi dir="ltr">carol</bdi> را اضافه نکردیم. این <bdi dir="ltr">false positive</bdi> است.

فیلتر نمی‌فهمد آن بیت‌ها مالِ خود کارول بوده‌اند یا ترکیب دیگران. در مثال نام کاربری این امن است: وقتی جواب «شاید» است، به دیتابیس می‌رویم و فقط وقتی مطمئن نیستیم هزینه می‌پردازیم.

</div>
-->

---
layout: default
class: sc
section: Safety
---

<div class="sc-kicker">Safety</div>
<h1 style="font-size:1.8rem">When a False Positive Is Safe—and When It Isn’t</h1>
<div class="sc-lead">Safe: extra lookup or read · Risky: definite access, payment, or legal decision</div>

<div class="sc-grid-2 mt-4" style="gap:0.85rem">
  <div class="sc-card good" style="padding:1rem 1.1rem">
    <div class="sc-chip good" style="font-size:0.72rem">Safe · verify next</div>
    <div class="mt-4 flex flex-col gap-3 text-sm" style="color:#d5e0ee">
      <div>“This file might contain the key, so read it.”</div>
      <div>“This username might be taken, so check the database.”</div>
      <div>“This key might be cached, so do the cache lookup.”</div>
    </div>
  </div>
  <div class="sc-card bad" style="padding:1rem 1.1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Risky · treat as certain</div>
    <div class="mt-4 flex flex-col gap-3 text-sm" style="color:#d5e0ee">
      <div>“This user is definitely blocked.”</div>
      <div>“This payment has definitely been processed.”</div>
      <div>“This customer has definitely accepted the legal agreement.”</div>
    </div>
  </div>
</div>

<div class="sc-card mt-4" style="padding:0.75rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#eaf0f8; font-weight:700">A false positive is safe only when it causes extra work—not a wrong final decision</div>
</div>

<!--
<div dir="rtl">

قاعده‌ی ایمنی را روشن بگویید: <bdi dir="ltr">false positive</bdi> وقتی قابل‌قبول است که فقط کار اضافه ایجاد کند، نه تصمیم نهایی غلط. خواندن فایل مشکوک، چک دیتابیس برای نام کاربری، یا یک نگاه به کش—همه امن‌اند چون مرحله‌ی بعد حقیقت را مشخص می‌کند.

اما اگر فیلتر را به‌تنهایی مبنای مسدود کردن کاربر، تکمیل پرداخت، یا پذیرش توافق حقوقی بگیرید، خطرناک است. <bdi dir="ltr">Bloom filter</bdi> به‌تنهایی نباید مجوز، پرداخت، یا توافق قانونی را قطعی اعلام کند. همیشه برای قطعیت به منبع دقیق تکیه کنید.

</div>
-->

---
layout: default
class: sc
section: Guarantee
---

<div class="sc-kicker">Guarantee</div>
<h1 style="font-size:1.8rem">The No-False-Negative Guarantee</h1>
<div class="sc-lead">Inserted item → all its bits set · Standard filter bits only move 0 → 1 · No false negatives</div>

<div class="sc-grid-2 mt-3" style="gap:0.8rem">
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Inserted item</div>
    <svg viewBox="0 0 400 140" class="sc-svg mt-2">
      <text x="200" y="28" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">alice bits 1, 4, 7</text>
      <g v-for="(on,i) in [0,1,0,0,1,0,0,1,0,0]" :key="i">
        <rect :x="20 + i*36" y="50" width="30" height="34" rx="6"
          :fill="on ? 'rgba(94,234,212,0.35)' : 'rgba(42,63,92,0.45)'"
          :stroke="on ? '#5eead4' : '#2a3f5c'" />
        <text :x="35 + i*36" y="73" text-anchor="middle" :fill="on ? '#99f6e4' : '#6d829b'" style="font-size:13px" font-weight="800">{{ on }}</text>
      </g>
      <text x="200" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bits never clear in the standard design</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.6rem 0.8rem">
    <table style="width:100%; font-size:0.82rem; border-collapse:collapse">
      <thead>
        <tr style="color:#93a6bd; text-align:left">
          <th style="padding:0.45rem 0.35rem">Filter says</th>
          <th style="padding:0.45rem 0.35rem">Meaning</th>
          <th style="padding:0.45rem 0.35rem">Action</th>
        </tr>
      </thead>
      <tbody>
        <tr style="border-top:1px solid #2a3f5c">
          <td style="padding:0.55rem 0.35rem; color:#a7f3d0; font-weight:700">Definitely not</td>
          <td style="padding:0.55rem 0.35rem; color:#d5e0ee">Never added</td>
          <td style="padding:0.55rem 0.35rem; color:#d5e0ee">Skip lookup</td>
        </tr>
        <tr style="border-top:1px solid #2a3f5c">
          <td style="padding:0.55rem 0.35rem; color:#fde68a; font-weight:700">Might be</td>
          <td style="padding:0.55rem 0.35rem; color:#d5e0ee">Added, or false positive</td>
          <td style="padding:0.55rem 0.35rem; color:#d5e0ee">Exact check</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>

<!--
<div dir="rtl">

اشتباه مخالف—<bdi dir="ltr">false negative</bdi>—در طراحی استاندارد رخ نمی‌دهد. فیلتر برای آیتمی که واقعاً اضافه شده «قطعاً نیست» نمی‌گوید. دلیلش ساده است: هنگام افزودن، همه‌ی بیت‌های متناظر یک می‌شوند؛ و در فیلتر استاندارد بیت‌ها فقط از صفر به یک می‌روند، هرگز برنمی‌گردند. پس هر آیتم افزوده‌شده همیشه همه‌ی بیت‌هایش یک است.

همین ضمانت باعث می‌شود وقتی فیلتر می‌گوید نیست، بتوانید با خیال راحت جست‌وجوی گران را رد کنید. وقتی می‌گوید شاید، اگر قطعیت می‌خواهید باید تأیید دقیق انجام دهید.

</div>
-->

---
layout: default
class: sc
section: Error Rate
---

<div class="sc-kicker">False-Positive Rate</div>
<h1 style="font-size:1.8rem">What Determines False-Positive Rate?</h1>
<div class="sc-lead">Bit-array size (m) · Number of items (n) · Hash functions (k) · More occupied bits → more false positives</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g>
    <rect x="40" y="30" width="400" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="240" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Sparse · selective</text>
    <g v-for="i in 12" :key="'s'+i">
      <rect :x="70 + (i-1)*28" y="100" width="22" height="28" rx="4"
        :fill="[1,4,8].includes(i-1) ? 'rgba(94,234,212,0.35)' : 'rgba(42,63,92,0.5)'"
        :stroke="[1,4,8].includes(i-1) ? '#5eead4' : '#2a3f5c'" />
    </g>
    <text x="240" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Absent item often finds a 0</text>
    <rect x="120" y="195" width="240" height="36" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="240" y="218" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Definitely not</text>
  </g>
  <g>
    <rect x="480" y="30" width="400" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Crowded · less selective</text>
    <g v-for="i in 12" :key="'c'+i">
      <rect :x="510 + (i-1)*28" y="100" width="22" height="28" rx="4"
        :fill="i%3!==0 ? 'rgba(244,193,74,0.35)' : 'rgba(42,63,92,0.5)'"
        :stroke="i%3!==0 ? '#f4c14a' : '#2a3f5c'" />
    </g>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Absent item may see all 1s</text>
    <rect x="560" y="195" width="240" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="218" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">False positive likely</text>
  </g>
</svg>

<!--
<div dir="rtl">

نرخ مثبت کاذب به سه چیز بستگی دارد: اندازه‌ی آرایه‌ی بیت‌ها یا <bdi dir="ltr">m</bdi>، تعداد آیتم‌های اضافه‌شده یا <bdi dir="ltr">n</bdi>، و تعداد توابع هش یا <bdi dir="ltr">k</bdi>. هرچه آیتم بیشتری اضافه کنید، بیت‌های بیشتری یک می‌شوند. هرچه آرایه شلوغ‌تر شود، احتمال اینکه آیتم غایب همه‌ی موقعیت‌هایش را از قبل روشن ببیند بیشتر می‌شود.

اگر فیلتر برای تعداد آیتم‌ها خیلی کوچک باشد، سریع پر می‌شود و تقریباً برای هر بررسی «شاید» می‌گوید. پس انتخابی بودن فیلتر با نسبت فضا به تعداد آیتم گره خورده است.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">Sizing</div>
<h1 style="font-size:1.8rem">Sizing by Target Error Rate</h1>
<div class="sc-lead">About 5 more bits/item → about 10× lower false-positive rate</div>

<div class="sc-grid-2 mt-3" style="gap:0.8rem">
  <div class="sc-card" style="padding:0.55rem 0.75rem">
    <table style="width:100%; font-size:0.92rem; border-collapse:collapse">
      <thead>
        <tr style="color:#93a6bd; text-align:left">
          <th style="padding:0.5rem 0.4rem">Target FP</th>
          <th style="padding:0.5rem 0.4rem">Bits / item</th>
          <th style="padding:0.5rem 0.4rem">Hashes</th>
        </tr>
      </thead>
      <tbody>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.55rem 0.4rem; color:#d5e0ee">10%</td><td style="padding:0.55rem 0.4rem; color:#fde68a; font-weight:700">~4.8</td><td style="padding:0.55rem 0.4rem; color:#99f6e4; font-weight:700">~3</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.55rem 0.4rem; color:#d5e0ee">1%</td><td style="padding:0.55rem 0.4rem; color:#fde68a; font-weight:700">~9.6</td><td style="padding:0.55rem 0.4rem; color:#99f6e4; font-weight:700">~7</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.55rem 0.4rem; color:#d5e0ee">0.1%</td><td style="padding:0.55rem 0.4rem; color:#fde68a; font-weight:700">~14.4</td><td style="padding:0.55rem 0.4rem; color:#99f6e4; font-weight:700">~10</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.55rem 0.4rem; color:#d5e0ee">0.01%</td><td style="padding:0.55rem 0.4rem; color:#fde68a; font-weight:700">~19.2</td><td style="padding:0.55rem 0.4rem; color:#99f6e4; font-weight:700">~13</td></tr>
      </tbody>
    </table>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Rule of thumb</div>
    <div class="mt-4" style="font-size:1.05rem; color:#eaf0f8; font-weight:700; line-height:1.45">~10 bits/item ≈ 1% false positives</div>
    <div class="mt-3 muted" style="font-size:0.92rem; line-height:1.45">~15 bits/item ≈ about 1 in 1,000</div>
    <div class="mt-5 sc-card good" style="padding:0.65rem 0.8rem">
      <div style="font-size:0.88rem; color:#a7f3d0; font-weight:700">+5 bits/item → ~10× fewer false positives</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

جدول تقریبی فصل را مرور کنید. برای نرخ خطای حدود ده درصد تقریباً ۴٫۸ بیت به ازای هر آیتم و حدود سه هش کافی است. برای یک درصد حدود ۹٫۶ بیت و هفت هش. برای یک‌دهم درصد حدود ۱۴٫۴ بیت و ده هش. برای یک‌صدم درصد حدود ۱۹٫۲ بیت و سیزده هش.

قاعده‌ی کلی: حدود پنج بیت بیشتر به ازای هر آیتم، نرخ مثبت کاذب را تقریباً ده برابر کم می‌کند. تنظیم بهینه به تعداد مورد انتظار آیتم‌ها و نرخ خطای مطلوب بستگی دارد. کتابخانه‌ها معمولاً با همین دو ورودی، اندازه‌ی آرایه و تعداد هش را حساب می‌کنند. فرمول‌های دقیق در منبع به‌صورت کامل نیامده‌اند؛ پس همین مقادیر تقریبی را مبنا می‌گیریم.

</div>
-->

---
layout: default
class: sc
section: Hashes
---

<div class="sc-kicker">Hash Functions</div>
<h1 style="font-size:1.75rem">Choosing Hash Functions</h1>
<div class="sc-lead">Too few: more chance matches · Too many: array fills faster · Stable hashes · Double hashing</div>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Too few</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem">More chance matches</div>
    <div class="sc-card-sub mt-2">Few bits set → easier accidental overlap</div>
  </div>
  <div class="sc-card good" style="padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.68rem">Balanced</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem">~7 hashes at ~1%</div>
    <div class="sc-card-sub mt-2">Matches a well-sized array</div>
  </div>
  <div class="sc-card" style="padding:0.85rem; border-color:rgba(244,193,74,0.35)">
    <div class="sc-chip gold" style="font-size:0.68rem">Too many</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem">Array fills faster</div>
    <div class="sc-card-sub mt-2">More ones → more false positives</div>
  </div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Practical needs</div>
    <div class="sc-card-sub mt-2">Fast · even distribution · not cryptographic</div>
    <div class="muted mt-2" style="font-size:0.85rem">Common choice: MurmurHash</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Stability + double hashing</div>
    <div class="sc-card-sub mt-2">Same item → same positions across processes</div>
    <div class="muted mt-2" style="font-size:0.85rem">Two base hashes can derive k positions</div>
  </div>
</div>

<!--
<div dir="rtl">

تعداد هش هم معامله دارد. خیلی کم: هر آیتم بیت‌های کمی روشن می‌کند و تطابق تصادفی—یعنی مثبت کاذب—آسان‌تر می‌شود. خیلی زیاد: هر آیتم بیت‌های بیشتری را یک می‌کند، آرایه زودتر پر می‌شود و باز مثبت کاذب بالا می‌رود. برای حدود یک درصد خطا، با اندازه‌ی مناسب آرایه، حدود هفت هش بهینه است.

هش‌ها باید سریع و با توزیع یکنواخت باشند؛ طبق منبع لازم نیست رمزنگاری‌شده باشند—به همین دلیل <bdi dir="ltr">MurmurHash</bdi> رایج است. اگر فیلتر روی دیسک ذخیره شود یا بین سرویس‌ها به اشتراک گذاشته شود، هش‌ها باید پایدار باشند. برای مثال <bdi dir="ltr">hash()</bdi> داخلی پایتون به‌صورت پیش‌فرض بین فرایندها عوض می‌شود. لازم نیست <bdi dir="ltr">k</bdi> تابع جدا داشته باشید؛ بیشتر پیاده‌سازی‌ها با دو هش پایه همه‌ی موقعیت‌ها را می‌سازند—به این می‌گویند <bdi dir="ltr">double hashing</bdi>.

</div>
-->

---
layout: default
class: sc
section: Memory
---

<div class="sc-kicker">Memory</div>
<h1 style="font-size:1.7rem">Memory Savings and Username Flow</h1>
<div class="sc-lead">1B names · Hash set ≥ 20 GB · Bloom filter at 1%: ~10 bits/item ≈ 1.2 GB · ~1 in 100 may still check</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="30" y="20" width="200" height="120" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="130" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Hash set</text>
    <text x="130" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:26px" font-weight="800">≥ 20 GB</text>
  </g>
  <g>
    <rect x="260" y="20" width="200" height="120" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="360" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Bloom · 1% FP</text>
    <text x="360" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:26px" font-weight="800">≈ 1.2 GB</text>
  </g>
  <g>
    <rect x="490" y="20" width="400" height="120" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="690" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Independent of item length</text>
    <text x="690" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Long URL ≈ short username · same ~10 bits</text>
    <text x="690" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Local copy on every application server</text>
  </g>
  <g>
    <rect x="30" y="160" width="860" height="110" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <rect x="55" y="185" width="160" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="135" y="220" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Request</text>
    <ScArrow :x1="225" :y1="215" :x2="280" :y2="215" color="#3a4d68" :width="2" />
    <rect x="290" y="185" width="180" height="60" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="380" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Local Bloom filter</text>
    <ScArrow :x1="480" :y1="200" :x2="545" :y2="185" color="#34d399" :width="2" />
    <ScArrow :x1="480" :y1="230" :x2="545" :y2="245" color="#f4c14a" :width="2" />
    <rect x="555" y="168" width="150" height="42" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="630" y="194" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Skip DB</text>
    <rect x="555" y="220" width="150" height="42" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="630" y="246" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Confirm in DB</text>
    <text x="780" y="220" fill="#93a6bd" style="font-size:12px">~1 / 100</text>
    <text x="780" y="238" fill="#93a6bd" style="font-size:11px">extra checks</text>
  </g>
</svg>

<!--
<div dir="rtl">

برگردیم به یک میلیارد نام کاربری. <bdi dir="ltr">Hash set</bdi> حداقل حدود ۲۰ گیگابایت می‌خواهد. فیلتر با نرخ مثبت کاذب یک درصد فقط حدود ۱۰ بیت به ازای هر نام می‌گیرد—یعنی تقریباً ۱٫۲ گیگابایت. اندازه‌ی فیلتر به طول آیتم وابسته نیست؛ یک <bdi dir="ltr">URL</bdi> بلند همان حدود ۱۰ بیت را می‌گیرد که یک نام کوتاه.

با این حجم کم می‌توانید روی هر سرور اپلیکیشن یک کپی محلی نگه دارید. بیشتر بررسی‌های در دسترس بودن نام بدون دست زدن به دیتابیس انجام می‌شود. برای نام‌هایی که واقعاً آزادند، تقریباً از هر صد تا یکی ممکن است هنوز پرس‌وجوی بیهوده به دیتابیس بفرستد—همان هزینه‌ی مثبت کاذب یک‌درصدی.

</div>
-->

---
layout: default
class: sc
section: Deletion
---

<div class="sc-kicker">Deletion Limit</div>
<h1 style="font-size:1.75rem">Why Standard Filters Cannot Remove Items</h1>
<div class="sc-lead">Shared bit positions · Clearing a bit can cause a false negative · No individual deletion</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g v-click="1">
    <text x="460" y="36" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">alice [1,4,7] and dave [2,5,7] share bit 7</text>
    <g v-for="i in 10" :key="'del'+i">
      <rect :x="70 + (i-1)*80" y="55" width="56" height="48" rx="10"
        :fill="[1,2,4,5,7].includes(i-1) ? 'rgba(94,234,212,0.28)' : 'rgba(42,63,92,0.45)'"
        :stroke="(i-1)===7 ? '#f4c14a' : ([1,2,4,5,7].includes(i-1) ? '#5eead4' : '#2a3f5c')"
        :stroke-width="(i-1)===7 ? 2.8 : 1.6" />
      <text :x="98 + (i-1)*80" y="86" text-anchor="middle"
        :fill="[1,2,4,5,7].includes(i-1) ? '#99f6e4' : '#6d829b'" style="font-size:18px" font-weight="800">{{ [1,2,4,5,7].includes(i-1) ? 1 : 0 }}</text>
    </g>
  </g>
  <g v-click="2">
    <text x="460" y="145" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Clear alice bits 1, 4, 7 → breaks dave</text>
    <g v-for="i in 10" :key="'bad'+i">
      <rect :x="70 + (i-1)*80" y="160" width="56" height="48" rx="10"
        :fill="[2,5].includes(i-1) ? 'rgba(94,234,212,0.28)' : ((i-1)===7 ? 'rgba(251,113,133,0.2)' : 'rgba(42,63,92,0.45)')"
        :stroke="(i-1)===7 ? '#fb7185' : ([2,5].includes(i-1) ? '#5eead4' : '#2a3f5c')"
        :stroke-width="(i-1)===7 ? 2.8 : 1.6" />
      <text :x="98 + (i-1)*80" y="191" text-anchor="middle"
        :fill="[2,5].includes(i-1) ? '#99f6e4' : ((i-1)===7 ? '#fecaca' : '#6d829b')" style="font-size:18px" font-weight="800">{{ [2,5].includes(i-1) ? 1 : 0 }}</text>
    </g>
  </g>
  <g v-click="3">
    <rect x="160" y="235" width="600" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="262" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">False negative for dave · rebuild or use a deletion-capable variant</text>
  </g>
</svg>

<!--
<div dir="rtl">

فرض کنید حساب <bdi dir="ltr">alice</bdi> حذف شود و بخواهید بیت‌های ۱، ۴ و ۷ را صفر کنید. اما موقعیت ۷ مالِ <bdi dir="ltr">dave</bdi> هم هست. اگر آن را پاک کنید، فیلتر می‌گوید <bdi dir="ltr">dave</bdi> قطعاً نیست—در حالی که قبلاً اضافه شده بود. این <bdi dir="ltr">false negative</bdi> است و مهم‌ترین ضمانت فیلتر را می‌شکند.

به همین دلیل فیلتر استاندارد حذف تکی ندارد؛ فقط افزودن. اگر داده زیاد عوض می‌شود، یا فیلتر را از داده‌ی اصلی دوباره بسازید، یا از گونه‌ای استفاده کنید که حذف را پشتیبانی کند.

</div>
-->

---
layout: default
class: sc
section: Variants
---

<div class="sc-kicker">Variants</div>
<h1 style="font-size:1.7rem">Counting Bloom Filters and Cuckoo Filters</h1>
<div class="sc-lead">Counters enable deletion · 4-bit counters ≈ 4× memory · Cuckoo: short fingerprints</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Counting Bloom Filter</div>
    <svg viewBox="0 0 420 150" class="sc-svg mt-2">
      <text x="210" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Position 7 after alice + dave</text>
      <rect x="70" y="50" width="110" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="125" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">count</text>
      <text x="125" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">2</text>
      <ScArrow :x1="195" :y1="85" :x2="245" :y2="85" color="#3a4d68" :width="2" />
      <text x="220" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px">−alice</text>
      <rect x="255" y="50" width="110" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
      <text x="310" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">count</text>
      <text x="310" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">1</text>
    </svg>
    <div class="sc-card-sub">Remove only items actually added · typically 4× memory</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Cuckoo filter</div>
    <div class="sc-card-title mt-4" style="font-size:1.05rem">Short fingerprints</div>
    <div class="sc-card-sub mt-3" style="line-height:1.5">Stores a compact fingerprint per item instead of shared bits, so an item can be deleted by removing its fingerprint.</div>
    <div class="muted mt-4" style="font-size:0.88rem">Often less memory when adds and removes are frequent</div>
  </div>
</div>

<!--
<div dir="rtl">

در <bdi dir="ltr">Counting Bloom Filter</bdi> به‌جای یک بیت، یک شمارنده‌ی کوچک داریم. افزودن شمارنده را زیاد می‌کند؛ حذف کم می‌کند. موقعیت تا وقتی شمارنده‌اش بزرگ‌تر از صفر است «روشن» محسوب می‌شود. بعد از افزودن آلیس و دیو، موقعیت ۷ شمارنده‌ی ۲ دارد؛ با حذف آلیس به ۱ می‌رسد و دیو هنوز پیدا می‌شود.

هزینه معمولاً حدود چهار برابر حافظه است—چون هر شمارنده غالباً ۴ بیت است نه ۱. فقط آیتم‌هایی را کم کنید که واقعاً اضافه شده‌اند؛ وگرنه شمارنده‌ی غلط کم می‌شود و منفی کاذب پیش می‌آید. جایگزین دیگر <bdi dir="ltr">Cuckoo filter</bdi> است: به‌جای بیت مشترک، اثرانگشت کوتاه هر آیتم را نگه می‌دارد و با حذف همان اثرانگشت، آیتم را برمی‌دارد؛ اغلب وقتی افزودن و حذف زیاد است حافظه‌ی کمتری می‌خواهد.

</div>
-->

---
layout: default
class: sc
section: Capacity
---

<div class="sc-kicker">Capacity</div>
<h1 style="font-size:1.7rem">Fixed Capacity and Scalable Bloom Filters</h1>
<div class="sc-lead">Designed for 100M, grew to 300M → rising false positives · Rebuild larger or add sub-filters</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="40" y="40" width="200" height="140" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="140" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Filter 1</text>
    <text x="140" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">100M · full</text>
    <text x="140" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cannot resize in place</text>
  </g>
  <g>
    <rect x="280" y="40" width="200" height="140" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="380" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Filter 2</text>
    <text x="380" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">200M · full</text>
    <text x="380" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Larger sub-filter</text>
  </g>
  <g>
    <rect x="520" y="40" width="200" height="140" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="620" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Filter 3</text>
    <text x="620" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">New additions</text>
    <text x="620" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Active intake</text>
  </g>
  <g>
    <rect x="760" y="70" width="120" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="820" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Query</text>
    <text x="820" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">check chain</text>
  </g>
  <ScArrow :x1="240" :y1="110" :x2="270" :y2="110" color="#3a4d68" :width="1.8" />
  <ScArrow :x1="480" :y1="110" :x2="510" :y2="110" color="#3a4d68" :width="1.8" />
  <text x="460" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Or rebuild one larger filter from original data</text>
  <text x="460" y="258" text-anchor="middle" fill="#93a6bd" style="font-size:13px">RedisBloom adds sub-filters as capacity is reached · sizing up front is cheaper</text>
</svg>

<!--
<div dir="rtl">

اندازه‌ی فیلتر هنگام ساخت ثابت است. اگر برای ۱۰۰ میلیون آیتم طراحی کنید و مجموعه به ۳۰۰ میلیون برسد، آرایه از یک‌ها پر می‌شود و نرخ مثبت کاذب تند بالا می‌رود. نمی‌توانید فقط آن را بزرگ‌تر کنید؛ چون آیتم‌های اصلی ذخیره نشده‌اند، چیزی برای هشِ دوباره‌ی به آرایه‌ی بزرگ‌تر ندارید.

دو راه رایج: بازسازی از داده‌ی اصلی با آرایه‌ی بزرگ‌تر، یا فیلتر مقیاس‌پذیر—وقتی فیلتر فعلی پر شد، فیلتر بزرگ‌تری برای آیتم‌های جدید می‌سازید و هر جست‌وجو زنجیره‌ی فیلترها را چک می‌کند. جست‌وجو کمی کندتر می‌شود چون فیلترهای بیشتری را می‌بیند. <bdi dir="ltr">RedisBloom</bdi> همین‌طور کار می‌کند؛ با این حال اندازه‌گذاری درست از ابتدا ارزان‌تر از تکیه به زیر‌فیلترهای اضافه است.

</div>
-->

---
layout: default
class: sc
section: Databases
---

<div class="sc-kicker">Databases</div>
<h1 style="font-size:1.75rem">Avoiding Disk Reads</h1>
<div class="sc-lead">Cassandra / HBase / RocksDB · One Bloom filter per immutable file · Definitely not → skip disk read</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <text x="460" y="36" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Lookup key K</text>
  <g v-click="1">
    <rect x="40" y="60" width="260" height="160" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="170" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">File 1</text>
    <text x="170" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bloom filter</text>
    <rect x="80" y="145" width="180" height="42" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="170" y="172" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Definitely not → skip</text>
  </g>
  <g v-click="2">
    <rect x="330" y="60" width="260" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">File 2</text>
    <text x="460" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bloom filter</text>
    <rect x="370" y="145" width="180" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="460" y="172" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Possibly → read disk</text>
  </g>
  <g v-click="3">
    <rect x="620" y="60" width="260" height="160" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="750" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">File 3</text>
    <text x="750" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bloom filter</text>
    <rect x="660" y="145" width="180" height="42" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="750" y="172" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Definitely not → skip</text>
  </g>
  <g v-click="4">
    <text x="460" y="260" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Cassandra: bloom_filter_fp_chance · lower rate → more memory</text>
  </g>
</svg>

<!--
<div dir="rtl">

یکی از رایج‌ترین کاربردها داخل موتورهای ذخیره‌سازی است: <bdi dir="ltr">Cassandra</bdi>، <bdi dir="ltr">HBase</bdi> و <bdi dir="ltr">RocksDB</bdi> داده را در فایل‌های تغییرناپذیر روی دیسک نگه می‌دارند. یک کلید ممکن است در هر کدام باشد؛ چک کردن همه یعنی چند خواندن دیسک، که خیلی‌هایشان پوچ‌اند.

پس هر فایل یک <bdi dir="ltr">Bloom filter</bdi> در حافظه دارد. قبل از خواندن فایل، فیلتر را می‌پرسند. اگر بگوید کلید قطعاً نیست، آن فایل رد می‌شود. اگر بگوید شاید، فایل خوانده می‌شود. بیشترین سود برای کلیدهایی است که اصلاً وجود ندارند و وگرنه باید همه‌ی فایل‌ها را می‌خواندید. در کاساندرا با تنظیم <bdi dir="ltr">bloom_filter_fp_chance</bdi> نرخ مثبت کاذب هر جدول را کنترل می‌کنید؛ نرخ پایین‌تر حافظه‌ی بیشتر می‌خواهد.

</div>
-->

---
layout: default
class: sc
section: Caching
---

<div class="sc-kicker">Caching</div>
<h1 style="font-size:1.7rem">Caching Use Cases</h1>
<div class="sc-lead">One-hit wonders: cache only after a repeat · Cache penetration: reject definitely missing keys</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">One-hit wonders</div>
    <svg viewBox="0 0 400 160" class="sc-svg mt-2">
      <rect x="20" y="20" width="160" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="100" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">1st request</text>
      <text x="100" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">add to filter · no cache</text>
      <rect x="220" y="20" width="160" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="300" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2nd request</text>
      <text x="300" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">maybe seen → cache it</text>
      <text x="200" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Akamai CDN pattern</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Cache penetration</div>
    <svg viewBox="0 0 400 160" class="sc-svg mt-2">
      <rect x="20" y="30" width="110" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="75" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Invalid key</text>
      <ScArrow :x1="140" :y1="55" :x2="175" :y2="55" color="#3a4d68" :width="1.6" />
      <rect x="185" y="30" width="110" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
      <text x="240" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Valid-key BF</text>
      <ScArrow :x1="305" :y1="55" :x2="340" :y2="55" color="#34d399" :width="1.6" />
      <rect x="345" y="30" width="45" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
      <text x="367" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">✕</text>
      <text x="200" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Reject before DB · update filter on new keys</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

در کش هم دو الگوی مهم داریم. اول، اشیای یک‌بارمصرف یا <bdi dir="ltr">one-hit wonders</bdi>. آکamai دید خیلی از آبجکت‌ها فقط یک‌بار درخواست می‌شوند؛ کش کردنشان فضا را هدر می‌دهد و آبجکت‌های محبوب را بیرون می‌اندازد. پس با فیلتر، درخواست اول فقط ثبت می‌شود و کش نمی‌شود؛ اگر دوباره آمد، فیلتر می‌گوید شاید قبلاً دیده شده و آن‌وقت کش می‌شود.

دوم، جلوگیری از <bdi dir="ltr">cache penetration</bdi>: سیل درخواست برای کلیدهایی که وجود ندارند، کش را رد می‌کنند و به دیتابیس می‌زنند. با نگه‌داشتن فیلتری از همه‌ی کلیدهای معتبر، درخواست‌هایی که قطعاً غایب‌اند سریع رد می‌شوند. وقتی کلید معتبر جدید ساخته می‌شود باید فیلتر به‌روز شود؛ وگرنه درخواست واقعی را هم رد می‌کند.

</div>
-->

---
layout: default
class: sc
section: Related
---

<div class="sc-kicker">Related Structures</div>
<h1 style="font-size:1.65rem">Combining Filters and Choosing Alternatives</h1>
<div class="sc-lead">Compatible filters: bitwise OR · Hash Set · HyperLogLog · Count-Min Sketch</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.7rem 0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Merge</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-1">
      <g v-for="i in 8" :key="'m1'+i">
        <rect :x="20 + (i-1)*22" y="20" width="18" height="22" rx="3"
          :fill="[0,2,5].includes(i-1) ? 'rgba(94,234,212,0.4)' : 'rgba(42,63,92,0.5)'" stroke="#2a3f5c" />
      </g>
      <text x="108" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">OR</text>
      <g v-for="i in 8" :key="'m2'+i">
        <rect :x="20 + (i-1)*22" y="70" width="18" height="22" rx="3"
          :fill="[1,2,6].includes(i-1) ? 'rgba(244,193,74,0.4)' : 'rgba(42,63,92,0.5)'" stroke="#2a3f5c" />
      </g>
      <ScArrow :x1="210" :y1="55" :x2="250" :y2="55" color="#3a4d68" :width="1.6" />
      <g v-for="i in 8" :key="'m3'+i">
        <rect :x="260 + (i-1)*16" y="44" width="14" height="22" rx="3"
          :fill="[0,1,2,5,6].includes(i-1) ? 'rgba(125,211,252,0.45)' : 'rgba(42,63,92,0.5)'" stroke="#2a3f5c" />
      </g>
    </svg>
    <div class="sc-card-sub">Same size + same hashes → bitwise OR as if all items were inserted together</div>
  </div>
  <div class="sc-card" style="padding:0.55rem 0.7rem">
    <table style="width:100%; font-size:0.72rem; border-collapse:collapse">
      <thead>
        <tr style="color:#93a6bd; text-align:left">
          <th style="padding:0.35rem">Structure</th>
          <th style="padding:0.35rem">Answers</th>
        </tr>
      </thead>
      <tbody>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.35rem; color:#fde68a; font-weight:700">Hash Set</td><td style="padding:0.35rem; color:#d5e0ee">Exact membership</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.35rem; color:#99f6e4; font-weight:700">Bloom Filter</td><td style="padding:0.35rem; color:#d5e0ee">Probably present?</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.35rem; color:#bae6fd; font-weight:700">HyperLogLog</td><td style="padding:0.35rem; color:#d5e0ee">Distinct count</td></tr>
        <tr style="border-top:1px solid #2a3f5c"><td style="padding:0.35rem; color:#fecaca; font-weight:700">Count-Min Sketch</td><td style="padding:0.35rem; color:#d5e0ee">Frequencies</td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
<div dir="rtl">

اگر دو فیلتر اندازه‌ی آرایه و توابع هش یکسان داشته باشند، می‌توانید با <bdi dir="ltr">bitwise OR</bdi> ادغامشان کنید؛ نتیجه مثل این است که همه‌ی آیتم‌های هر دو سرور را در یک فیلتر ریخته باشید. خلاصه‌ی فشرده‌ای از مجموعه را هم می‌توان روی شبکه فرستاد، بدون ارسال تک‌تک کلیدها.

برای انتخاب ساختار، بپرسید سیستم چه سؤالی دارد. عضویت دقیق؟ <bdi dir="ltr">Hash Set</bdi>. عضویت احتمالی فشرده؟ <bdi dir="ltr">Bloom filter</bdi>. تعداد متمایز؟ <bdi dir="ltr">HyperLogLog</bdi>. فراوانی؟ <bdi dir="ltr">Count-Min Sketch</bdi>. هر کدام سؤال متفاوتی را جواب می‌دهند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Limits</div>
<h1 style="font-size:1.7rem">When Not to Use a Bloom Filter</h1>
<div class="sc-lead">Need a definite yes? · List or retrieve items? · Frequent deletions? · Full set fits in memory?</div>

<div class="mt-3" style="display:grid; grid-template-columns:1fr 1fr; gap:0.65rem">
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Need a definite yes?</div>
    <div class="sc-card-sub mt-2">Never grant access from the filter alone</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Need to list or retrieve?</div>
    <div class="sc-card-sub mt-2">Original items are not stored</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Frequent deletions?</div>
    <div class="sc-card-sub mt-2">Standard form has no individual delete</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Set fits in memory?</div>
    <div class="sc-card-sub mt-2">Prefer an exact hash set</div>
  </div>
</div>

<div class="sc-card good mt-3" style="padding:0.75rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#a7f3d0; font-weight:700">Use a hash set when exact in-memory membership is practical</div>
</div>

<!--
<div dir="rtl">

محدودیت‌ها را جمع کنید. اگر «بله»ی قطعی می‌خواهید، فیلتر به‌تنهایی کافی نیست—مثلاً هرگز فقط به‌خاطر فیلتر به کسی دسترسی ندهید. اگر باید آیتم‌ها را لیست یا بازیابی کنید، فیلتر کمکی نمی‌کند چون اصل داده را نگه نمی‌دارد. حذف پرتکرار برای فرم استاندارد مناسب نیست. و اگر کل مجموعه راحت در حافظه جا می‌شود، <bdi dir="ltr">hash set</bdi> معمولاً بهتر است: نتیجه‌ی دقیق بدون پیچیدگی اضافه.

فیلتر بهترین است وقتی بیشتر جست‌وجوها برای غایب‌هاست و می‌توانید برای «شاید» یک چک دقیق کندتر انجام دهید. هش خوب و پایدار هم شرط اعتماد است.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.7rem">A Compact Negative Check</h1>
<div class="sc-lead">Any 0 → definitely not · All 1s → possibly · No false negatives · ~10 bits/item for ~1% FP</div>

<svg viewBox="0 0 920 260" class="sc-svg">
  <rect x="40" y="20" width="260" height="200" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="170" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 · Add</text>
  <text x="170" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Set k bit positions</text>
  <text x="170" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bits only · 0 → 1</text>
  <g fill="#5eead4">
    <circle cx="120" cy="175" r="8" /><circle cx="170" cy="175" r="8" /><circle cx="220" cy="175" r="8" />
  </g>
  <rect x="330" y="20" width="260" height="200" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">2 · Check</text>
  <rect x="360" y="80" width="200" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
  <text x="460" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Any 0 → skip</text>
  <rect x="360" y="140" width="200" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
  <text x="460" y="165" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">All 1s → verify</text>
  <rect x="620" y="20" width="260" height="200" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="750" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3 · Use</text>
  <text x="750" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">DB / disk / cache</text>
  <text x="750" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">skip expensive misses</text>
  <text x="750" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">~1.2 GB vs ~20 GB</text>
</svg>

<!--
<div dir="rtl">

جمع‌بندی: هر صفر یعنی قطعاً نیست؛ همه‌ی یک‌ها یعنی شاید. در استفاده استاندارد منفی کاذب نداریم. با حدود ۱۰ بیت به ازای هر آیتم به نرخ مثبت کاذب حدود یک درصد می‌رسید—برای یک میلیارد نام تقریباً ۱٫۲ گیگابایت در برابر حداقل ۲۰ گیگابایت مجموعه‌ی دقیق. کاربردهای رایج: رد فایل‌های دیسک در دیتابیس، جلوگیری از پر شدن کش با یک‌بارمصرف‌ها، و سد کردن کلیدهای قطعاً غایب.

سؤال پایانی را بپرسید و کمی مکث کنید: در سیستم شما کدام جست‌وجوی گران را می‌توان وقتی فیلتر فشرده می‌گوید «قطعاً نیست» با خیال راحت رد کرد؟ ممنون که همراه بودید.

</div>
-->
