---
theme: default
title: What Is Caching?
info: |
  What Is Caching? — System Design Fundamentals, Session 44.
  A Persian-narrated educational video covering cache hits and misses,
  why systems cache, hit ratio and backend sizing, possible cache layers,
  what to cache, poor-fit data, cache keys, TTL trade-offs, and when to add
  a cache. Cache-aside is named only as the next topic.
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
duration: 9min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: What Is Caching?
  ogDescription: Faster copies of frequently used data — when they help and when they don’t
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 44</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">What Is Caching?</h1>
<div class="mt-3 text-base muted leading-snug">How it works, why systems use it, and when it actually helps.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Hit</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Miss</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Hit ratio</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Layers</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="110" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="75" y="142" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<text x="75" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">request</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M140 145 H195" stroke="#5eead4" stroke-width="2.2" />
<polygon points="195,140 207,145 195,150" fill="#5eead4" />
<rect x="215" y="100" width="120" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="275" y="138" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="275" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fast copies</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M345 145 H395" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="395,140 407,145 395,150" fill="#f4c14a" />
<rect x="415" y="110" width="50" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="440" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">DB</text>
<text x="440" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">source</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="230" width="400" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">A cache stores frequently used data in faster storage</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی چهل‌وچهارم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ساده ولی بنیادین است: ⁨Caching⁩ چیست؟

⁨Cache⁩ نسخه‌ای از داده‌های پرتکرار را در فضای ذخیره‌سازی سریع‌تر نگه می‌دارد تا لازم نباشد هر بار به منبع اصلی—مثل پایگاه داده—برگردیم. رابطه‌ی پایه‌ای را روی اسلاید ببینید: کلاینت، ⁨Cache⁩، و پایگاه داده.

در حدود نُه دقیقه‌ی آینده سه سؤال را جلو می‌بریم: ⁨Caching⁩ چطور کار می‌کند، چرا سیستم‌ها از آن استفاده می‌کنند، و چه وقت واقعاً کمک می‌کند. الگوهای نوشتن مثل ⁨Cache-aside⁩ را فقط به‌عنوان موضوع بعدی نام می‌بریم و وارد جزئیاتش نمی‌شویم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Cost of Repetition</div>

# The Problem: Repeated Expensive Reads

<div class="sc-lead">Reading a database or another service takes time — and under heavy traffic, the same read happens again and again.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="130" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="74" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Clients</text>
<rect x="30" y="110" width="130" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="144" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Clients</text>
<rect x="30" y="180" width="130" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="214" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Clients</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M170 68 H520" stroke="#fb7185" stroke-width="2" />
<path d="M170 138 H520" stroke="#fb7185" stroke-width="2" />
<path d="M170 208 H520" stroke="#fb7185" stroke-width="2" />
<polygon points="520,63 532,68 520,73" fill="#fb7185" />
<polygon points="520,133 532,138 520,143" fill="#fb7185" />
<polygon points="520,203 532,208 520,213" fill="#fb7185" />
<text x="340" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">GET product:42</text>
<text x="340" y="122" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">GET product:42</text>
<text x="340" y="192" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">GET product:42</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="550" y="80" width="320" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="710" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Database</text>
<text x="710" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">same expensive read, repeatedly</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

قبل از این‌که ⁨Cache⁩ را تعریف کنیم، مشکل را ببینیم. خواندن از پایگاه داده یا صدا زدن یک سرویس دیگر زمان می‌برد. وقتی ترافیک زیاد است، همان خواندنِ گران بارها تکرار می‌شود.

روی اسلاید چند کلاینت را می‌بینید که همه برای یک محصول—مثلاً ⁨product:42⁩—مستقیم به پایگاه داده می‌روند. هر درخواست همان هزینه را دوباره می‌پردازد. زیر بار سنگین، این تکرارها جمع می‌شوند: تأخیر بالا می‌رود و فشار روی منبع اصلی زیاد می‌شود. ⁨Caching⁩ دقیقاً برای شکستن این الگوی تکرار معرفی می‌شود.

</div>
-->

---
layout: default
class: sc
section: Hits & Misses
---

<div class="sc-kicker">Two Paths</div>

# Cache Hits and Misses

<div class="sc-lead">A <b>hit</b> returns the cached copy. A <b>miss</b> fetches from the database, stores a copy, then returns it.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<!-- Shared nodes -->
<g class="sc-in" style="--d:.06s">
<rect x="30" y="110" width="110" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="85" y="146" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<rect x="280" y="110" width="130" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="345" y="146" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<rect x="720" y="110" width="150" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="795" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Database</text>
</g>

<!-- Hit path -->
<g v-click class="sc-in" style="--d:.08s">
<path d="M150 125 H270" stroke="#34d399" stroke-width="2.4" />
<polygon points="270,120 282,125 270,130" fill="#34d399" />
<path d="M270 155 H160" stroke="#34d399" stroke-width="2.4" />
<polygon points="160,150 148,155 160,160" fill="#34d399" />
<rect x="160" y="40" width="220" height="44" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="270" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">HIT · return cached value · skip DB</text>
</g>

<!-- Miss path -->
<g v-click class="sc-in" style="--d:.1s">
<path d="M150 155 C200 230 420 230 480 155" fill="none" stroke="#fb7185" stroke-width="2.2" />
<path d="M420 140 H710" stroke="#fb7185" stroke-width="2.2" />
<polygon points="710,135 722,140 710,145" fill="#fb7185" />
<path d="M710 160 H480" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="6 4" />
<polygon points="480,155 468,160 480,165" fill="#f4c14a" />
<path d="M280 170 C250 230 180 230 150 170" fill="none" stroke="#fb7185" stroke-width="2.2" />
<rect x="430" y="210" width="340" height="56" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="600" y="234" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">MISS · fetch from DB · store copy · return</text>
<text x="600" y="254" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">next requests for the same key can hit</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هر درخواست به ⁨Cache⁩ دو مسیر دارد. اول ⁨Hit⁩: مقدار در ⁨Cache⁩ هست، پس همان را برمی‌گردانیم و پایگاه داده را اصلاً صدا نمی‌زنیم. این مسیر ارزان و سریع است.

دوم ⁨Miss⁩: مقدار نیست. پس از پایگاه داده می‌خوانیم، یک کپی در ⁨Cache⁩ ذخیره می‌کنیم، و بعد پاسخ را به کلاینت می‌دهیم. ⁨Miss⁩ گران‌تر از ⁨Hit⁩ است، ولی همین ذخیره‌سازی است که باعث می‌شود درخواست‌های بعدی برای همان کلید بتوانند ⁨Hit⁩ شوند.

</div>
-->

---
layout: default
class: sc
section: Miss Payoff
---

<div class="sc-kicker">First Cost, Later Gain</div>

# Why a Miss Can Still Pay Off

<div class="sc-lead">A miss includes a cache check and can cost <b>slightly more</b> than going straight to the source — the payoff is later hits.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="160" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
<text x="120" y="88" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">1 · MISS</text>
<text x="120" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">check + DB + store</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M220 95 H280" stroke="#93a6bd" stroke-width="2" />
<polygon points="280,90 292,95 280,100" fill="#93a6bd" />
<rect x="300" y="50" width="140" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="370" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">2 · HIT</text>
<text x="370" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">from cache</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M460 95 H520" stroke="#93a6bd" stroke-width="2" />
<polygon points="520,90 532,95 520,100" fill="#93a6bd" />
<rect x="540" y="50" width="140" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="610" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">3 · HIT</text>
<text x="610" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">from cache</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M700 95 H760" stroke="#93a6bd" stroke-width="2" />
<polygon points="760,90 772,95 760,100" fill="#93a6bd" />
<rect x="780" y="50" width="100" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="830" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">…</text>
<text x="830" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">more hits</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="80" y="190" width="760" height="56" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="224" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">One miss seeds the cache · later identical reads can hit</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

نکته‌ی ظریف این است که حتی ⁨Miss⁩ هم بی‌هزینه نیست. برای فهمیدن ⁨Miss⁩ باید ⁨Cache⁩ را چک کنیم؛ پس نسبت به درخواستی که اصلاً ⁨Cache⁩ ندارد، ممکن است کمی گران‌تر تمام شود.

با این حال، همان ⁨Miss⁩ اول کپی را در ⁨Cache⁩ می‌گذارد. بعد از آن، درخواست‌های بعدی برای همان مقدار می‌توانند ⁨Hit⁩ شوند و هزینه‌ی پایگاه داده را نپردازند. سود ⁨Caching⁩ معمولاً از همین دنباله‌ی یک ⁨Miss⁩ و چند ⁨Hit⁩ بعدی می‌آید، نه از این‌که هر درخواستِ تکی لزوماً ارزان‌تر باشد.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Why Cache?</div>

# Why Systems Use Caching

<div class="sc-lead">Three practical benefits when the right data is cached well.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.05rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem">1 · Latency</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">Lower latency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.92rem; line-height: 1.4">Serve from faster storage instead of waiting on the database or a downstream service.</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 1rem 1.05rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem">2 · Load</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">Reduced backend load</div>
<div class="sc-card-sub mt-2" style="font-size: 0.92rem; line-height: 1.4">Fewer repeated reads reach the database or other services.</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 1rem 1.05rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.65rem">3 · Throughput</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">Higher throughput</div>
<div class="sc-card-sub mt-2" style="font-size: 0.92rem; line-height: 1.4">The system can complete more work per unit time when expensive work is skipped.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سیستم‌ها به سه دلیل عملی سراغ ⁨Caching⁩ می‌روند. اول، کاهش ⁨Latency⁩: پاسخ از فضای سریع‌تر می‌آید، نه از انتظار برای پایگاه داده یا سرویس پایین‌دستی.

دوم، کاهش بار روی بک‌اند: خواندن‌های تکراری کمتر به پایگاه داده یا سرویس‌های دیگر می‌رسند. سوم، افزایش ⁨Throughput⁩: وقتی کار گران کنار گذاشته می‌شود، سیستم می‌تواند در واحد زمان کار بیشتری تمام کند. این سه فایده وقتی معنا دارند که داده‌ی درست، به‌خوبی در ⁨Cache⁩ نشسته باشد.

</div>
-->

---
layout: default
class: sc
section: Hit Ratio
---

<div class="sc-kicker">Measure Effectiveness</div>

# Measure the Hit Ratio

<div class="sc-lead">How often requests find what they need in the cache.</div>

<div v-click class="sc-card sc-in mt-4" style="--d:.08s; padding: 1.35rem 1.5rem; text-align: center; border-color: rgba(94,234,212,0.45)">
<div class="text-xs uppercase tracking-widest teal font-bold mb-2">Formula</div>
<div class="sc-mono" style="font-size: 1.85rem; color: #99f6e4; font-weight: 700">Hit Ratio = Cache Hits / Total Requests</div>
</div>

<div v-click class="sc-grid-3 mt-4 sc-in" style="--d:.1s; gap: 0.75rem">
<div class="sc-card" style="padding: 0.9rem 1rem; text-align: center">
<div class="text-xs uppercase tracking-widest muted font-bold">Hits</div>
<div class="sc-big mt-2" style="font-size: 1.8rem; color: #a7f3d0">900,000</div>
</div>
<div class="sc-card" style="padding: 0.9rem 1rem; text-align: center">
<div class="text-xs uppercase tracking-widest muted font-bold">Requests</div>
<div class="sc-big mt-2" style="font-size: 1.8rem">1,000,000</div>
</div>
<div class="sc-card good" style="padding: 0.9rem 1rem; text-align: center">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Hit ratio</div>
<div class="sc-big mt-2" style="font-size: 1.8rem; color: #a7f3d0">90%</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای سنجش اثربخشی ⁨Cache⁩ از ⁨Hit Ratio⁩ استفاده می‌کنیم: تعداد ⁨Cache Hit⁩ها تقسیم بر کل درخواست‌ها.

مثال منبع را ببینید: از یک میلیون درخواست، نهصدهزار تا ⁨Hit⁩ شده‌اند. پس نسبت برخورد نود درصد است. هرچه این نسبت بالاتر باشد، بخش بزرگ‌تری از ترافیک بدون رفتن به منبع اصلی پاسخ داده می‌شود—ولی همان‌طور که در اسلاید بعد می‌بینیم، درصد خوب به‌تنهایی کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Backend Sizing
---

<div class="sc-kicker">Misses Still Matter</div>

# A Good Percentage Can Still Mean Heavy Backend Traffic

<div class="sc-lead">Size the backend for <b>cache misses</b>, not for total traffic.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="260" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="170" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Total traffic</text>
<text x="170" y="104" text-anchor="middle" fill="#eaf0f8" style="font-size: 22px" font-weight="800" class="sc-mono">10M req/s</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M320 80 H380" stroke="#93a6bd" stroke-width="2" />
<polygon points="380,75 392,80 380,85" fill="#93a6bd" />
<rect x="400" y="30" width="220" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="510" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">95% hits</text>
<text x="510" y="104" text-anchor="middle" fill="#eaf0f8" style="font-size: 22px" font-weight="800" class="sc-mono">9.5M /s</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M640 80 H700" stroke="#93a6bd" stroke-width="2" />
<polygon points="700,75 712,80 700,85" fill="#93a6bd" />
<rect x="720" y="30" width="160" height="100" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
<text x="800" y="72" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">5% misses</text>
<text x="800" y="104" text-anchor="middle" fill="#fecaca" style="font-size: 20px" font-weight="800" class="sc-mono">500K /s</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="80" y="170" width="760" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="207" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="700">Backend must handle the miss rate — here, 500,000 requests per second</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یک درصد خوب هنوز می‌تواند ترافیک سنگینی به بک‌اند بفرستد. فرض کنید ده میلیون درخواست در ثانیه دارید و ⁨Hit Ratio⁩ نودوپنج درصد است. پنج درصد باقی‌مانده هنوز پانصدهزار درخواست در ثانیه است که به بک‌اند می‌رسد.

پیام طراحی این است: ظرفیت پایگاه داده یا سرویس پایین‌دستی را برای ⁨Miss⁩ها ببندید، نه برای کل ترافیک. اگر فقط به نودوپنج درصد ⁨Hit⁩ نگاه کنید، ممکن است فکر کنید بک‌اند تقریباً بیکار است—در حالی که هنوز زیر بار سنگینی است.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Where Caching Can Live</div>

# Caching Can Exist at Multiple Layers

<div class="sc-lead">These are <b>possible</b> layers — architectures differ, and not every request traverses every one.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="90" width="150" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="125" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Browser</text>
<text x="95" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">client-side</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M180 130 H210" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
<rect x="220" y="90" width="130" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="285" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">CDN</text>
<text x="285" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">edge</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M360 130 H390" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
<rect x="400" y="90" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="475" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">App memory</text>
<text x="475" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">process-local</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M560 130 H590" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
<rect x="600" y="90" width="150" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="675" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Distributed</text>
<text x="675" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Redis / Memcached</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M760 130 H790" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
<rect x="800" y="90" width="100" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="850" y="125" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">DB</text>
<text x="850" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">internal</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="100" y="210" width="720" height="44" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="238" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Dashed path = possible hops · not a mandatory pipeline for every request</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Caching⁩ می‌تواند در چند لایه وجود داشته باشد. منبع این لایه‌های ممکن را فهرست می‌کند: ⁨Browser⁩، ⁨CDN⁩، حافظه‌ی داخل پروسه‌ی برنامه، ⁨Cache⁩ توزیع‌شده مثل ⁨Redis⁩ یا ⁨Memcached⁩، و ⁨Cache⁩ داخلی خود پایگاه داده.

مهم است این‌ها را لایه‌های ممکن ببینیم، نه یک لوله‌ی اجباری. معماری‌ها فرق دارند و هر درخواست لزوماً از همه‌ی این لایه‌ها عبور نمی‌کند. خط‌چین روی دیاگرام همین نکته را یادآوری می‌کند.

</div>
-->

---
layout: default
class: sc
section: Edge Caches
---

<div class="sc-kicker">Closer to the User</div>

# Browser and CDN Caches

<div class="sc-lead">Client-side and edge caches reduce round-trips for shareable or previously fetched content.</div>

<div class="sc-grid-2 mt-3" style="gap: 0.9rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.65rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Browser cache</div>
<div class="sc-card-sub mt-3" style="font-size: 0.95rem; line-height: 1.45; color: #d5e0ee">
Can cache assets and some API responses.<br>
Relevant HTTP headers: <code>Cache-Control</code>, <code>ETag</code>.
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">CDN cache</div>
<div class="sc-card-sub mt-3" style="font-size: 0.95rem; line-height: 1.45; color: #d5e0ee">
Serves shareable content from locations closer to users.<br>
Useful for static content, media, and public pages.
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.2s; padding: 0.7rem 1rem; text-align: center">
<div style="font-size: 0.9rem; color: #93a6bd">Edge layers help when many users can reuse the same response</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو لایه‌ی نزدیک به کاربر را جدا کنیم. ⁨Browser Cache⁩ می‌تواند دارایی‌های استاتیک و بعضی پاسخ‌های ⁨API⁩ را نگه دارد. هدرهای مرتبط ⁨HTTP⁩ اینجا ⁨Cache-Control⁩ و ⁨ETag⁩ هستند.

⁨CDN⁩ محتوای قابل‌اشتراک را از نقاطی نزدیک‌تر به کاربران سرو می‌کند و برای محتوای استاتیک، رسانه، و صفحات عمومی مفید است. وقتی خیلی از کاربران می‌توانند از یک پاسخ مشترک استفاده کنند، این لایه‌های لبه بیشترین فایده را دارند.

</div>
-->

---
layout: default
class: sc
section: App Layers
---

<div class="sc-kicker">Inside the System</div>

# Application Memory, Distributed Cache, and Database Cache

<div class="sc-lead">Speed, sharing, and who manages the layer all differ.</div>

<table class="sc-table mt-3" style="font-size: 0.88rem">
<thead>
<tr>
<th style="width: 22%">Layer</th>
<th>Strength</th>
<th>Trade-off</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">App-process memory</td>
<td>Very fast local access</td>
<td>Each instance has its own copy — may duplicate memory and diverge</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Distributed cache</td>
<td>Shared across servers; can hold more data</td>
<td>Requires network access</td>
</tr>
<tr>
<td style="color:#fecaca; font-weight:700">Database internal</td>
<td>Frequently accessed pages / query data in memory</td>
<td>Managed by the database itself</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

سه لایه‌ی داخل سیستم را مقایسه کنیم. ⁨Cache⁩ داخل پروسه‌ی برنامه خیلی سریع است، ولی هر نمونه‌ی برنامه کپی خودش را دارد؛ ممکن است حافظه تکراری شود و مقدارها بین نمونه‌ها فرق کند.

⁨Cache⁩ توزیع‌شده بین سرورها مشترک است و می‌تواند داده بیشتری نگه دارد، اما دسترسی به آن از طریق شبکه است. در نهایت، پایگاه داده خودش صفحات یا داده‌ی پرس‌وجوهای پرتکرار را در حافظه نگه می‌دارد و مدیریت این لایه با خود پایگاه داده است. انتخاب لایه به نیاز سرعت، اشتراک‌گذاری، و کنترل بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Good Fits
---

<div class="sc-kicker">What Belongs in Cache</div>

# What Should We Cache?

<div class="sc-lead">Prefer data with <b>repeated access</b> and <b>expensive</b> retrieval or computation.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.8rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Product details</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Frequently viewed catalog items</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.8rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Expensive queries</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Heavy reads that many requests repeat</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.8rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">API responses</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Reusable downstream results</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Configuration</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Read often, change rarely</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">User sessions</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Looked up on many requests</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Complex results</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Costly computation worth reusing</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چه چیزهایی کاندیدای خوب ⁨Cache⁩ هستند؟ منبع چند نمونه می‌دهد: جزئیات محصولاتی که زیاد دیده می‌شوند، پرس‌وجوهای گران، پاسخ‌های ⁨API⁩، پیکربندی، نشست‌های کاربر، و نتایج محاسبات پیچیده.

نکته‌ی مشترک این‌ها دسترسی تکراری و هزینه‌ی بالای بازیابی یا محاسبه است. اگر داده کمتر خوانده شود یا تقریباً رایگان باشد، سود ⁨Cache⁩ کوچک می‌شود.

</div>
-->

---
layout: default
class: sc
section: Poor Fits
---

<div class="sc-kicker">Handle with Care</div>

# When Is Data a Poor Fit?

<div class="sc-lead">These cases are awkward fits — not absolute bans — and often need extra care or a different strategy.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.95rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.6rem">Constantly changing</div>
<div class="sc-card-sub mt-3" style="font-size: 0.9rem; line-height: 1.4">Entries expire or go stale almost as soon as they are stored, so hits stay rare.</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.95rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.6rem">Must be fresh</div>
<div class="sc-card-sub mt-3" style="font-size: 0.9rem; line-height: 1.4">Account balances and similar values tolerate little staleness.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.95rem 1rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.6rem">Huge &amp; rare</div>
<div class="sc-card-sub mt-3" style="font-size: 0.9rem; line-height: 1.4">Large objects that are rarely read waste scarce cache space.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چه داده‌هایی تناسب ضعیفی دارند؟ سه حالت را منبع برجسته می‌کند. داده‌ای که مدام عوض می‌شود: تقریباً به‌محض ذخیره منقضی یا کهنه می‌شود و ⁨Hit⁩ کم می‌ماند.

داده‌ای که باید تازه باشد—مثل موجودی حساب—تحمل کمی برای کهنگی دارد. و اشیای خیلی بزرگ که کم خوانده می‌شوند فضای محدود ⁨Cache⁩ را هدر می‌دهند. این‌ها ممنوعیت مطلق نیستند؛ اغلب یا نیاز به مراقبت ویژه دارند یا استراتژی دیگری بهتر جواب می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Naming the Result</div>

# Design Cache Keys for the Result

<div class="sc-lead">A cache key identifies a cached value. Include <b>every parameter that changes the result</b>.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.9rem 1rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div class="sc-mono" style="font-size: 1.15rem; color: #99f6e4; font-weight: 700">product:123</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">One product’s details</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.9rem 1rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div class="sc-mono" style="font-size: 1.15rem; color: #99f6e4; font-weight: 700">user:456</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">One user’s data</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.9rem 1rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div class="sc-mono" style="font-size: 1.05rem; color: #fde68a; font-weight: 700">search:shoes:page:2</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Term + page (+ sort if needed)</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.2s; padding: 0.7rem 1rem; text-align: center">
<div style="font-size: 0.92rem; color: #d5e0ee">Search term, page, and sort order all belong in the key when they change the result</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید ⁨Cache⁩ شناسه‌ی مقدار ذخیره‌شده است. مثال‌های منبع را ببینید: ⁨product:123⁩، ⁨user:456⁩، و ⁨search:shoes:page:2⁩.

قاعده این است: هر پارامتری که نتیجه‌ی محاسبه‌شده را عوض می‌کند باید داخل کلید باشد—مثل عبارت جستجو، شماره صفحه، و ترتیب مرتب‌سازی. اگر پارامتری را جا بیندازید، ممکن است پاسخ اشتباه را برای درخواست دیگری برگردانید.

</div>
-->

---
layout: default
class: sc
section: Key Scope
---

<div class="sc-kicker">Too Broad vs Too Specific</div>

# Too Broad vs. Too Specific

<div class="sc-lead">Wrong scope either leaks data across users or wastes cache capacity.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.6rem">Too broad</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.4; color: #d5e0ee">
Different users can receive the same cached value.<br>
Example: one key for two users’ carts.
</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">Too specific</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.4; color: #d5e0ee">
Unnecessary variations create duplicates and reduce hits.<br>
Example: putting a timestamp into <code>product:123</code>.
</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.9rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Namespaces</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Organize keys into clear groups</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.7rem 0.9rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Versioned keys</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Stop using a group of old entries after a format change</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید خیلی گسترده خطرناک است: کاربران یا درخواست‌های مختلف ممکن است همان مقدار ⁨Cache⁩شده را بگیرند. مثال کلاسیک منبع: یک کلید مشترک برای سبد خرید دو کاربر.

کلید خیلی خاص هم مشکل‌ساز است: تنوعهای غیرضروری—مثل گذاشتن ⁨timestamp⁩ داخل ⁨product:123⁩—ورودی‌های تکراری می‌سازند و ⁨Hit⁩ را کم می‌کنند. برای سازمان‌دهی، می‌توان از ⁨Namespace⁩ها استفاده کرد؛ و با کلیدهای نسخه‌دار، بعد از تغییر قالب، گروهی از ورودی‌های قدیمی را کنار گذاشت.

</div>
-->

---
layout: default
class: sc
section: TTL
---

<div class="sc-kicker">Expiration</div>

# TTL: Freshness vs. Hit Ratio

<div class="sc-lead"><b>TTL</b> is how long an entry stays valid before it expires.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="840" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<rect x="40" y="50" width="420" height="36" rx="10" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<text x="250" y="74" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Valid · TTL = 5 minutes (product example)</text>
<text x="700" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Expired</text>
<line x1="460" y1="40" x2="460" y2="100" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<text x="460" y="32" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">expires</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="120" y="120" width="160" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="200" y="142" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">t = 2 min</text>
<text x="200" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">HIT possible</text>
<rect x="560" y="120" width="200" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="660" y="142" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">after expiry</text>
<text x="660" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">MISS · fetch fresh</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.65rem 0.9rem; border-color: rgba(94,234,212,0.35)">
<div style="font-size: 0.88rem; color: #99f6e4; font-weight: 700">Short TTL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Fresher data · more misses</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.9rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.88rem; color: #fde68a; font-weight: 700">Long TTL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Better hit ratio · higher chance of stale data</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨TTL⁩ می‌گوید یک ورودی ⁨Cache⁩ تا کی معتبر می‌ماند و بعد منقضی می‌شود. در مثال محصول، داده برای پنج دقیقه ⁨Cache⁩ می‌شود؛ درخواست در دقیقه‌ی دوم می‌تواند ⁨Hit⁩ شود، و بعد از انقضا ممکن است ⁨Miss⁩ شود و داده‌ی تازه از منبع بیاید.

مبادله روشن است: ⁨TTL⁩ کوتاه داده را تازه‌تر نگه می‌دارد ولی ⁨Miss⁩ را زیاد می‌کند؛ ⁨TTL⁩ بلند می‌تواند ⁨Hit Ratio⁩ را بهتر کند ولی احتمال داده‌ی کهنه را بالا می‌برد. منبع برای پیکربندی استاتیک ساعت‌ها، برای داده محصول چند دقیقه، و برای داده بسیار پویا ⁨TTL⁩ خیلی کوتاه یا استراتژی باطل‌سازی دیگر را مطرح می‌کند.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Close · Next Steps</div>

# When to Add a Cache—and What Comes Next

<div class="sc-lead">Cache when there is a real problem, repeated expensive reads, and acceptable staleness.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.75rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.52rem">Add when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">Performance problem · repeated reads · expensive fetch/compute · staleness OK</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.52rem">Adds complexity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">Expiration · invalidation · stale data · failures · consistency</div>
</div>
</div>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.6rem; text-align: center">
<div style="font-size: 0.72rem; color: #99f6e4; font-weight: 700">Hits / misses</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.6rem; text-align: center">
<div style="font-size: 0.72rem; color: #fde68a; font-weight: 700">Hit ratio &amp; sizing</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.6rem; text-align: center">
<div style="font-size: 0.72rem; color: #c7d2fe; font-weight: 700">Layers · keys · TTL</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.16s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color: #a7f3d0; font-weight: 700">Next topic: <span class="sc-mono">cache-aside</span> — how applications read through a cache</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی تصمیم: وقتی مشکل عملکرد واقعی دارید، داده بارها خوانده می‌شود و بازیابی یا محاسبه‌اش گران است، و کمی کهنگی قابل قبول است، اضافه کردن ⁨Cache⁩ معنا دارد. هم‌زمان پیچیدگی‌هایی مثل انقضا، باطل‌سازی، داده کهنه، خرابی‌ها و سازگاری هم اضافه می‌شود.

در این فصل دیدیم ⁨Hit⁩ و ⁨Miss⁩ چیست، ⁨Hit Ratio⁩ چطور اندازه گرفته می‌شود و چرا باید بک‌اند را برای ⁨Miss⁩ها سایز کرد، لایه‌های ممکن ⁨Cache⁩ کدام‌اند، چه چیزی را ⁨Cache⁩ کنیم، کلیدها و ⁨TTL⁩ چه مبادله‌هایی دارند. موضوع بعدی ⁨Cache-aside⁩ است—این‌که برنامه چطور از طریق ⁨Cache⁩ می‌خواند—و جزئیات مکانیک آن را در این جلسه باز نمی‌کنیم. ممنون که همراه بودید.

</div>
-->
