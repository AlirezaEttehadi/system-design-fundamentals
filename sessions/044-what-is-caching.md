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
<ScArrow :x1="140" :y1="145" :x2="195" :y2="145" color="#5eead4" :width="2.2" flow />
<rect x="215" y="100" width="120" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="275" y="138" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="275" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fast copies</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="345" :y1="145" :x2="395" :y2="145" color="#f4c14a" :width="2.2" flow />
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

سلام. به جلسه‌ی چهل‌وچهارم از System Design Foundations خوش اومدید. موضوع این ویدیو ساده‌ست، ولی پایه‌ایه. Caching چیه؟

Cache یه نسخه از داده‌های پرتکرار رو تو فضای ذخیره‌سازی سریع‌تر نگه می‌داره، تا لازم نباشه هر بار برگردیم سراغ منبع اصلی، مثل دیتابیس. رابطه‌ی پایه رو روی اسلاید ببینید. کلاینت، Cache، و دیتابیس.

تو این حدود نُه دقیقه سه تا سؤال رو جلو می‌بریم. Caching چطور کار می‌کنه، چرا سیستم‌ها ازش استفاده می‌کنن، و کی واقعاً کمک می‌کنه. الگوهای نوشتن مثل Cache-aside رو فقط به‌عنوان موضوع بعدی اسم می‌بریم و وارد جزئیاتش نمی‌شیم.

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
<ScArrow :x1="170" :y1="68" :x2="520" :y2="68" color="#fb7185" :width="2" />
<ScArrow :x1="170" :y1="138" :x2="520" :y2="138" color="#fb7185" :width="2" />
<ScArrow :x1="170" :y1="208" :x2="520" :y2="208" color="#fb7185" :width="2" />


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

قبل از اینکه Cache رو تعریف کنیم، بذارید مشکل رو ببینیم. خوندن از دیتابیس، یا صدا زدن یه سرویس دیگه، زمان می‌بره. وقتی ترافیک زیاده، همون خوندنِ گرون بارها تکرار می‌شه.

روی اسلاید چند تا کلاینت رو می‌بینید که همه برای یه محصول، مثلاً product:42، مستقیم می‌رن سراغ دیتابیس. هر درخواست همون هزینه رو دوباره می‌پردازه. زیر بار سنگین، این تکرارها جمع می‌شن. تأخیر بالا می‌ره و فشار روی منبع اصلی زیاد می‌شه. Caching دقیقاً برای شکستن این الگوی تکرار میاد.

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
<ScArrow :x1="150" :y1="125" :x2="270" :y2="125" color="#34d399" :width="2.4" flow />
<ScArrow :x1="270" :y1="155" :x2="160" :y2="155" color="#34d399" :width="2.4" flow />
<rect x="160" y="40" width="220" height="44" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="270" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">HIT · return cached value · skip DB</text>
</g>

<!-- Miss path -->
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :points="[[150,155],[200,230],[420,230],[480,155]]" color="#fb7185" :width="2.2" />
<ScArrow :x1="420" :y1="140" :x2="710" :y2="140" color="#fb7185" :width="2.2" />
<ScArrow :x1="710" :y1="160" :x2="480" :y2="160" color="#f4c14a" :width="2.2" dashed />
<ScArrow :points="[[280,170],[250,230],[180,230],[150,170]]" color="#fb7185" :width="2.2" />
<rect x="430" y="210" width="340" height="56" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="600" y="234" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">MISS · fetch from DB · store copy · return</text>
<text x="600" y="254" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">next requests for the same key can hit</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هر درخواست به Cache دو تا مسیر داره. اول Hit. مقدار تو Cache هست، پس همونو برمی‌گردونیم و دیتابیس رو اصلاً صدا نمی‌زنیم. این مسیر ارزون و سریعه.

دوم Miss. مقدار نیست. پس از دیتابیس می‌خونیم، یه کپی تو Cache ذخیره می‌کنیم، و بعد پاسخ رو به کلاینت می‌دیم. Miss گرون‌تر از Hit ـه. ولی همین ذخیره‌سازی باعث می‌شه درخواست‌های بعدی برای همون کلید بتونن Hit بشن.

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
<ScArrow :x1="220" :y1="95" :x2="280" :y2="95" color="#93a6bd" :width="2" />
<rect x="300" y="50" width="140" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="370" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">2 · HIT</text>
<text x="370" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">from cache</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="460" :y1="95" :x2="520" :y2="95" color="#93a6bd" :width="2" />
<rect x="540" y="50" width="140" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="610" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">3 · HIT</text>
<text x="610" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">from cache</text>
</g>
<g class="sc-in" style="--d:.26s">
<ScArrow :x1="700" :y1="95" :x2="760" :y2="95" color="#93a6bd" :width="2" />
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

یه نکته‌ی ریز. حتی Miss هم بی‌هزینه نیست. برای فهمیدن Miss باید Cache رو چک کنیم. پس نسبت به درخواستی که اصلاً Cache نداره، ممکنه یه کم گرون‌تر تموم بشه.

با این حال، همون Miss اول کپی رو تو Cache می‌ذاره. بعدش، درخواست‌های بعدی برای همون مقدار می‌تونن Hit بشن و هزینه‌ی دیتابیس رو نپردازن. سود Caching معمولاً از همین دنباله میاد. یه Miss، و بعدش چند تا Hit. هر درخواستِ تکی لزوماً ارزون‌تر از حالت بدون Cache نمی‌شه.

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

سیستم‌ها به سه تا دلیل عملی می‌رن سراغ Caching. اول، کم شدن Latency. پاسخ از فضای سریع‌تر میاد، به‌جای اینکه منتظر دیتابیس یا سرویس پایین‌دستی بمونید.

دوم، کم شدن بار روی بک‌اند. خوندن‌های تکراری کمتر به دیتابیس یا سرویس‌های دیگه می‌رسن. سوم، بیشتر شدن Throughput. وقتی کار گرون کنار گذاشته می‌شه، سیستم می‌تونه تو واحد زمان کار بیشتری تموم کنه. این سه تا فایده وقتی معنا دارن که داده‌ی درست، خوب تو Cache نشسته باشه.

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

برای سنجیدن اثربخشی Cache از Hit Ratio استفاده می‌کنیم. تعداد Cache Hitها تقسیم بر کل درخواست‌ها.

مثال منبع رو ببینید. از یه میلیون درخواست، نهصدهزار تا Hit شدن. پس نسبت برخورد نود درصده. هرچی این نسبت بالاتر باشه، بخش بزرگ‌تری از ترافیک بدون رفتن به منبع اصلی جواب داده می‌شه. ولی همون‌طور که اسلاید بعد نشون می‌ده، درصد خوب به‌تنهایی کافی نیست.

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
<ScArrow :x1="320" :y1="80" :x2="380" :y2="80" color="#93a6bd" :width="2" />
<rect x="400" y="30" width="220" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="510" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">95% hits</text>
<text x="510" y="104" text-anchor="middle" fill="#eaf0f8" style="font-size: 22px" font-weight="800" class="sc-mono">9.5M /s</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="640" :y1="80" :x2="700" :y2="80" color="#93a6bd" :width="2" />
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

یه درصد خوب هنوز می‌تونه ترافیک سنگینی به بک‌اند بفرسته. فرض کنید ده میلیون درخواست در ثانیه دارید و Hit Ratio نود و پنج درصده. پنج درصد باقی‌مونده هنوز پانصدهزار درخواست در ثانیه‌ست که به بک‌اند می‌رسه.

پیام طراحی اینه. ظرفیت دیتابیس یا سرویس پایین‌دستی رو روی Missها اندازه بگیرید. کل ترافیک معیار ظرفیت نیست. اگه فقط به نود و پنج درصد Hit نگاه کنید، ممکنه فکر کنید بک‌اند تقریباً بیکاره. واقعیت اینه که هنوز زیر بار سنگینی‌ه.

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
<ScArrow :x1="180" :y1="130" :x2="210" :y2="130" color="#2a3f5c" :width="2" dashed />
<rect x="220" y="90" width="130" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="285" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">CDN</text>
<text x="285" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">edge</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="360" :y1="130" :x2="390" :y2="130" color="#2a3f5c" :width="2" dashed />
<rect x="400" y="90" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="475" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">App memory</text>
<text x="475" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">process-local</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="560" :y1="130" :x2="590" :y2="130" color="#2a3f5c" :width="2" dashed />
<rect x="600" y="90" width="150" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="675" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Distributed</text>
<text x="675" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Redis / Memcached</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="760" :y1="130" :x2="790" :y2="130" color="#2a3f5c" :width="2" dashed />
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

Caching می‌تونه تو چند تا لایه باشه. منبع این لایه‌های ممکن رو فهرست می‌کنه. Browser، CDN، حافظه‌ی داخل پروسه‌ی برنامه، Cache توزیع‌شده مثل Redis یا Memcached، و Cache داخلی خودِ دیتابیس.

اینا رو لایه‌های ممکن ببینید. معماری‌ها فرق دارن و هر درخواست از همه‌ی این لایه‌ها رد نمی‌شه. خط‌چین روی دیاگرام همین نکته رو یادآوری می‌کنه.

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

دو تا لایه‌ی نزدیک به کاربر رو جدا کنیم. Browser Cache می‌تونه دارایی‌های استاتیک و بعضی پاسخ‌های API رو نگه داره. هدرهای مرتبط HTTP اینجا Cache-Control و ETag هستن.

CDN محتوای قابل‌اشتراک رو از نقطه‌هایی نزدیک‌تر به کاربرها سرو می‌کنه. برای محتوای استاتیک، رسانه، و صفحه‌های عمومی به درد می‌خوره. وقتی خیلی از کاربرها می‌تونن از یه پاسخ مشترک استفاده کنن، این لایه‌های لبه بیشترین فایده رو دارن.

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

سه تا لایه‌ی داخل سیستم رو مقایسه کنیم. Cache داخل پروسه‌ی برنامه خیلی سریعه، ولی هر نمونه‌ی برنامه کپی خودش رو داره. ممکنه حافظه تکراری بشه و مقدارها بین نمونه‌ها فرق کنه.

Cache توزیع‌شده بین سرورها مشترکه و می‌تونه داده‌ی بیشتری نگه داره، اما دسترسی بهش از طریق شبکه‌ست. در آخر، خودِ دیتابیس صفحه‌ها یا داده‌ی پرس‌وجوهای پرتکرار رو تو حافظه نگه می‌داره و مدیریت این لایه با خودِ دیتابیسه. انتخاب لایه به نیاز سرعت، اشتراک‌گذاری، و کنترل بستگی داره.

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

چه چیزهایی کاندیدای خوب Cache هستن؟ منبع چند تا نمونه می‌ده. جزئیات محصولاتی که زیاد دیده می‌شن، پرس‌وجوهای گرون، پاسخ‌های API، پیکربندی، نشست‌های کاربر، و نتیجه‌ی محاسبات پیچیده.

نکته‌ی مشترک اینا دسترسی تکراری و هزینه‌ی بالای بازیابی یا محاسبه‌ست. اگه داده کمتر خونده بشه یا تقریباً رایگان باشه، سود Cache کوچیک می‌شه.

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

چه داده‌هایی تناسب ضعیفی دارن؟ منبع سه تا حالت رو برجسته می‌کنه. داده‌ای که مدام عوض می‌شه. تقریباً به‌محض ذخیره منقضی یا کهنه می‌شه و Hit کم می‌مونه.

داده‌ای که باید تازه باشه، مثل موجودی حساب، تحمل کمی برای کهنگی داره. و اشیای خیلی بزرگ که کم خونده می‌شن فضای محدود Cache رو هدر می‌دن. اینا ممنوعیت مطلق نیستن. اغلب یا نیاز به مراقبت ویژه دارن، یا یه استراتژی دیگه بهتر جواب می‌ده.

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

کلید Cache شناسه‌ی مقدار ذخیره‌شده‌ست. مثال‌های منبع رو ببینید. product:123، user:456، و search:shoes:page:2.

قاعده اینه. هر پارامتری که نتیجه‌ی محاسبه‌شده رو عوض می‌کنه باید داخل کلید باشه. مثل عبارت جستجو، شماره صفحه، و ترتیب مرتب‌سازی. اگه پارامتری رو جا بندازید، ممکنه پاسخ اشتباه رو برای درخواست دیگه‌ای برگردونید.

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

کلید خیلی گسترده خطرناکه. کاربرها یا درخواست‌های مختلف ممکنه همون مقدار Cacheشده رو بگیرن. مثال کلاسیک منبع: یه کلید مشترک برای سبد خرید دو تا کاربر.

کلید خیلی خاص هم دردسرسازه. تنوع‌های غیرضروری، مثل گذاشتن timestamp داخل product:123، ورودی‌های تکراری می‌سازن و Hit رو کم می‌کنن. برای سازمان‌دهی می‌تونید از Namespaceها استفاده کنید. و با کلیدهای نسخه‌دار، بعد از تغییر قالب، یه گروه از ورودی‌های قدیمی رو کنار بذارید.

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
<ScArrow :x1="460" :y1="40" :x2="460" :y2="100" color="#f4c14a" :width="2" dashed />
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

TTL می‌گه یه ورودی Cache تا کی معتبر می‌مونه و بعد منقضی می‌شه. تو مثال محصول، داده برای پنج دقیقه Cache می‌شه. درخواست تو دقیقه‌ی دوم می‌تونه Hit بشه، و بعد از انقضا ممکنه Miss بشه و داده‌ی تازه از منبع بیاد.

مبادله روشنه. TTL کوتاه داده رو تازه‌تر نگه می‌داره ولی Miss رو زیاد می‌کنه. TTL بلند می‌تونه Hit Ratio رو بهتر کنه ولی احتمال داده‌ی کهنه رو بالا می‌بره. منبع برای پیکربندی استاتیک ساعت‌ها رو مطرح می‌کنه، برای داده‌ی محصول چند دقیقه، و برای داده‌ی خیلی پویا TTL خیلی کوتاه یا یه استراتژی باطل‌سازی دیگه.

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

جمع تصمیم. وقتی مشکل عملکرد واقعی دارید، داده بارها خونده می‌شه و بازیابی یا محاسبه‌ش گرونه، و یه کم کهنگی قابل قبوله، اضافه کردن Cache معنا داره. هم‌زمان پیچیدگی‌هایی مثل انقضا، باطل‌سازی، داده‌ی کهنه، خرابی‌ها و سازگاری هم اضافه می‌شه.

تو این فصل دیدیم Hit و Miss چیه، Hit Ratio چطور اندازه گرفته می‌شه و چرا باید بک‌اند رو برای Missها سایز کرد، لایه‌های ممکن Cache کدومان، چه چیزی رو Cache کنیم، و کلیدها و TTL چه مبادله‌هایی دارن. موضوع بعدی Cache-aside ـه. اینکه برنامه چطور از طریق Cache می‌خونه. جزئیات مکانیکش رو تو این جلسه باز نمی‌کنیم. ممنون که همراه بودید.

</div>
-->
