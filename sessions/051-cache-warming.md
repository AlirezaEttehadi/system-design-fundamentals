---
theme: default
title: Cache Warming
info: |
  Cache Warming — System Design Fundamentals, Session 51.
  A Persian-narrated educational video covering cold-cache risk, when warming
  is worth the cost, five warming strategies (pre-deployment, instance startup,
  gradual traffic shift, shadow traffic, lazy warming with coalescing), hot-key
  selection and priority, production safeguards, and warmup monitoring.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Cache Warming
  ogDescription: Load likely-needed data before live traffic depends on it — strategies, key selection, and production safeguards
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 51</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Cache Warming</h1>
<div class="mt-3 text-base muted leading-snug">Load likely-needed data <b style="color:#99f6e4">before</b> live traffic depends on it.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Cold cache</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Warm keys</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Safe rollout</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="36" width="200" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="116" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Cold cache</text>
<rect x="46" y="86" width="48" height="28" rx="6" fill="rgba(42,63,92,0.9)" stroke="#5b7394" stroke-dasharray="4 3" />
<rect x="106" y="86" width="48" height="28" rx="6" fill="rgba(42,63,92,0.9)" stroke="#5b7394" stroke-dasharray="4 3" />
<rect x="166" y="86" width="28" height="28" rx="6" fill="rgba(42,63,92,0.9)" stroke="#5b7394" stroke-dasharray="4 3" />
<text x="116" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">empty slots → misses</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="230" :y1="90" :x2="268" :y2="90" color="#94a3b8" :width="2" />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="288" y="36" width="176" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="376" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Warmed cache</text>
<rect x="312" y="86" width="48" height="28" rx="6" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
<rect x="370" y="86" width="48" height="28" rx="6" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
<rect x="428" y="86" width="20" height="28" rx="6" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
<text x="376" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">hot keys ready</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="190" width="110" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="220" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Users</text>
<ScArrow :x1="160" :y1="214" :x2="230" :y2="214" color="#5eead4" :width="2" flow />
<rect x="250" y="190" width="120" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="310" y="220" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Hits first</text>
<ScArrow :x1="380" :y1="214" :x2="410" :y2="214" color="#f4c14a" :width="2" dashed />
<rect x="418" y="190" width="46" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="441" y="220" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">DB</text>
</g>
<g class="sc-in" style="--d:.36s">
<text x="240" y="278" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Warm before traffic depends on the cache</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام. به جلسه‌ی پنجاه‌ویکم خوش اومدید. موضوع امروز Cache Warming ـه. یعنی بارگذاری داده‌هایی که به‌احتمال زیاد لازم می‌شن، قبل از اینکه ترافیک زنده بهشون وابسته بشه.

روی اسلاید تضاد رو ببینید. Cache سرد اسلات‌های خالی داره و تقریباً همه‌چیز Miss می‌شه. Cache گرم کلیدهای داغ رو از قبل آماده داره. کاربرهای اول Hit می‌گیرن و دیتابیس فقط حاشیه‌ای درگیر می‌شه.

تو این حدود پانزده دقیقه می‌بینیم Warming چیه، چرا Cold Cache خطرناکه، کی ارزش داره، پنج تا استراتژی اصلی، انتخاب کلیدها، و ایمنی تو پروداکشن.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is Cache Warming?

<div class="sc-lead">Preload a <b>small, valuable</b> set of likely-needed keys — not the entire database.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Without warming</div>
<div style="font-size: 0.9rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">First requests miss</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Live traffic rebuilds every hot key under pressure.</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.55rem">With warming</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Hot keys already hit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Preloaded entries absorb the first wave of demand.</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
<g class="sc-in" style="--d:.12s">
<rect x="40" y="28" width="200" height="72" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="140" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Warming worker</text>
<text x="140" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">selected hot keys</text>
<ScArrow :x1="250" :y1="64" :x2="310" :y2="64" color="#5eead4" :width="2.2" flow />
<rect x="330" y="28" width="200" height="72" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="430" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Cache</text>
<text x="430" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">partial, intentional fill</text>
<ScArrow :x1="540" :y1="64" :x2="600" :y2="64" color="#f4c14a" :width="2.2" dashed />
<rect x="620" y="28" width="260" height="72" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="750" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database / services</text>
<text x="750" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">source of truth — not fully copied</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تعریف Cache Warming. پیش‌بارگذاری داده‌هایی که به‌احتمال زیاد لازم می‌شن. بدون گرم کردن، اولین درخواست‌های زنده Miss می‌خورن و زیر فشار، کلیدهای داغ رو بازسازی می‌کنن. با گرم کردن، همون کلیدهای داغ از قبل Hit می‌دن.

یه تأکید مهم. هدف کپی کردن کل دیتابیس داخل حافظه نیست. کارگر گرم‌کننده یه مجموعه‌ی کوچیک و باارزش رو انتخاب می‌کنه، از مسیر خوندن معمول یا مسیر کنترل‌شده می‌گیره، و فقط همون بخش رو تو Cache می‌ذاره. منبع حقیقت همون دیتابیس یا سرویس‌ـه. Warming فقط فشار موج اول رو کم می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Cold Problem
---

<div class="sc-kicker">Incident Shape</div>

# The Cold Cache Problem

<div class="sc-lead">An empty or partly empty cache turns ordinary traffic into a database or service storm.</div>

<svg viewBox="0 0 920 118" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<text x="70" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Misses</text>
<ScArrow :x1="110" :y1="22" :x2="220" :y2="22" color="#fb7185" :width="2" />
<text x="280" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">DB reads</text>
<ScArrow :x1="340" :y1="22" :x2="450" :y2="22" color="#fb7185" :width="2" />
<text x="520" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Latency</text>
<ScArrow :x1="570" :y1="22" :x2="680" :y2="22" color="#fb7185" :width="2" />
<text x="740" y="28" fill="#fecaca" style="font-size: 12px" font-weight="800">Timeouts / errors</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="40" y="52" width="840" height="52" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="84" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">More misses → more origin work → slower responses → retries amplify load</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.6rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.55rem">Warm · 10,000 req/s</div>
<div style="font-size: 0.95rem; color:#a7f3d0; font-weight:700; margin-top: 0.3rem">95% hit rate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem"><span class="sc-mono">500</span> database reads / sec</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.6rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Cold · same traffic</div>
<div style="font-size: 0.95rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">0% hit rate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem"><span class="sc-mono">10,000</span> database reads / sec — ~20× origin load</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مشکل Cold Cache رو مثل یه زنجیره ببینید. Miss بیشتر، خوندن بیشتر از دیتابیس، تأخیر بالاتر، بعد Timeout و خطا. اگه کلاینت‌ها Retry کنن، بار حتی بدتر می‌شه.

مثال عددی فصل رو باز کنیم. با ده هزار درخواست در ثانیه و نود و پنج درصد Hit Rate، دیتابیس حدود پانصد خوندن در ثانیه می‌بینه. همون ترافیک روی Cache سرد، Hit Rate صفر می‌شه و ده هزار خوندن در ثانیه به دیتابیس می‌رسه. تقریباً بیست برابر بار مبدأ. سیستم برای حالت گرم سایز شده. حالت سرد می‌تونه حادثه بسازه.

</div>
-->

---
layout: default
class: sc
section: Causes
---

<div class="sc-kicker">Root Causes</div>

# What Makes a Cache Cold?

<div class="sc-lead">The cache service can be healthy yet still empty of useful keys.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700">New app instances</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Process-local L1 caches start empty on every boot.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:700">Cache restart / replacement</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">A fresh node or cluster has no resident hot set.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">New cache-key version</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Versioned keys leave the old space unused overnight.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700">Large deletion or flush</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Bug fixes or mass invalidation clear useful entries.</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(168,85,247,0.4); text-align: center">
<div style="font-size: 0.86rem; color:#e9d5ff; font-weight:700">Many keys expire together</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Synchronized TTLs create a sudden multi-key cold window — even while Redis / Memcached stay “up”.</div>
</div>
<!--
<div dir="rtl" lang="fa">

پنج تا علت رایج رو یکی‌یکی باز کنیم. اینستنس‌های جدید اپلیکیشن، L1 محلی خالی دارن. ری‌استارت یا تعویض نود Cache مجموعه‌ی داغ رو از بین می‌بره. نسخه‌ی جدید کلید فضا رو عملاً خالی می‌کنه. حذف یا Flush بزرگ، و انقضای هم‌زمان تعداد زیادی کلید، پنجره‌ی سرد چندکلیدی می‌سازن.

پیام مهم. سرویس Cache می‌تونه از نظر سلامت سبز باشه، ولی هنوز برای ترافیک مفید سرد باشه. بالا بودن با گرم بودن یکی نیست.

</div>
-->

---
layout: default
class: sc
section: When
---

<div class="sc-kicker">Decision</div>

# When Is Warming Worth It?

<div class="sc-lead">Goal: reduce dangerous miss storms — not eliminate every miss.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.55rem">Good candidates</div>
<div class="sc-list pros mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">High traffic, low database headroom</div>
<div class="item">Critical paths (checkout, auth, pricing)</div>
<div class="item">Predictable hot data</div>
<div class="item">Versioned key spaces after cutover</div>
<div class="item">Process-local caches on every boot</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Poor candidates</div>
<div class="sc-list cons mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">Low traffic with spare origin capacity</div>
<div class="item">Highly personalized / fast-changing data</div>
<div class="item">Huge working sets that thrash the cache</div>
<div class="item">Best-effort features users can wait on</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Warming has operational cost — pay it only when cold-cache risk justifies it</div>
</div>
<!--
<div dir="rtl" lang="fa">

Warming رایگان نیست. ظرفیت مبدأ، پیچیدگی دیپلوی، و زمان رو مصرف می‌کنه. پس فقط وقتی ارزش داره که خطر Cold Cache واقعی باشه.

نامزدهای خوب. ترافیک بالا با فضای کم روی دیتابیس، مسیرهای حیاتی، داده‌ی داغ قابل‌پیش‌بینی، فضای کلید نسخه‌دار بعد از برش، و Cacheهای محلی پروسس که هر بوت خالی می‌شن. نامزدهای ضعیف. ترافیک کم با ظرفیت اضافه، داده‌ی خیلی شخصی یا زودتغییر، Working Set خیلی بزرگ که Eviction می‌سازه، و قابلیت‌های Best-effort.

هدف اینه که طوفان Miss خطرناک رو کم کنید. قرار نیست هر Missی حذف بشه.

</div>
-->

---
layout: default
class: sc
section: Pre-Deploy
---

<div class="sc-kicker">Strategy 1</div>

# Pre-Deployment Warming

<div class="sc-lead" style="font-size: 0.9rem">Warm the new version with little or no user traffic, then shift load when critical keys are ready.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="85" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Deploy vNext</text>
<text x="85" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">little / no traffic</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="160" :y1="75" :x2="200" :y2="75" color="#94a3b8" :width="2" />
<rect x="220" y="40" width="130" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="285" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Hot-key list</text>
<text x="285" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">identify targets</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="360" :y1="75" :x2="400" :y2="75" color="#5eead4" :width="2" flow />
<rect x="420" y="40" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="495" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Warm via reads</text>
<text x="495" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">normal read path</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="580" :y1="75" :x2="620" :y2="75" color="#f4c14a" :width="2" flow />
<rect x="640" y="40" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="705" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Verify keys</text>
<text x="705" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">critical ready?</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="780" :y1="75" :x2="810" :y2="75" color="#34d399" :width="2" flow />
<text x="860" y="80" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Shift</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Benefits</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Low user impact · clear readiness signal before cutover</div>
</div>
<div class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Trade-offs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Static lists can miss real demand · warming competes for backend capacity</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی اول: گرم کردن پیش از دیپلوی. نسخه‌ی جدید رو با ترافیک کم یا صفر مستقر کنید، کلیدهای داغ رو شناسایی کنید، تا حد امکان از مسیر خوندن عادی گرم کنید، کلیدهای حیاتی رو بررسی کنید، و بعد ترافیک رو جابه‌جا کنید.

مزیت‌ها. اثر کم روی کاربر، و سیگنال آمادگی روشن قبل از برش. بده‌بستان‌ها. فهرست ایستا ممکنه تقاضای واقعی رو از دست بده، و خودِ Warming برای ظرفیت بک‌اند رقابت می‌کنه. پس نرخ گرم کردن رو محدود نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Startup
---

<div class="sc-kicker">Strategy 2</div>

# Instance Startup Warming

<div class="sc-lead">A new instance loads a small local cache and passes startup checks before receiving traffic.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="50" width="150" height="80" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="115" y="85" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">New instance</text>
<text x="115" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">boot</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="200" :y1="90" :x2="250" :y2="90" color="#5eead4" :width="2.2" flow />
<rect x="270" y="50" width="170" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="355" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Local L1 cache</text>
<text x="355" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">small curated set</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="450" :y1="90" :x2="500" :y2="90" color="#f4c14a" :width="2.2" flow />
<rect x="520" y="50" width="160" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="600" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Startup checks</text>
<text x="600" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">ready before traffic</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="690" :y1="90" :x2="740" :y2="90" color="#7dd3fc" :width="2.2" flow />
<rect x="760" y="50" width="120" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="820" y="85" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">LB admits</text>
<text x="820" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">instance</text>
</g>
</svg>

<div v-click class="sc-card mt-1" style="padding: 0.5rem 0.85rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700">Watch the budget</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Oversized warmups slow deploys and destabilize autoscaling — keep the startup set small and time-bounded.</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی دوم مناسب L1 محلی داخل پروسسه. اینستنس جدید بالا میاد، یه مجموعه‌ی کوچیک رو تو Cache محلی بار می‌کنه، چک‌های استارت‌آپ رو پاس می‌کنه، و فقط بعد Load Balancer بهش ترافیک می‌ده.

یه هشدار عملیاتی. گرم کردن بیش از حد دیپلوی رو کند می‌کنه و Autoscaling رو بی‌ثبات. بودجه‌ی زمانی و اندازه‌ی مجموعه رو محدود نگه دارید. این استراتژی برای همه‌چیز نیست. برای چند تا کلید حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Gradual
---

<div class="sc-kicker">Strategy 3</div>

# Gradual Traffic Shift

<div class="sc-lead">Real traffic warms the cache while rollout can pause or roll back at each stage.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="35" width="150" height="85" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="105" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">0%</text>
<text x="105" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">deploy only</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="190" :y1="77" :x2="230" :y2="77" color="#94a3b8" :width="2" />
<rect x="250" y="35" width="150" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="325" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Small %</text>
<text x="325" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">check metrics</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="410" :y1="77" :x2="450" :y2="77" color="#94a3b8" :width="2" />
<rect x="470" y="35" width="150" height="85" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="545" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">50%</text>
<text x="545" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cache + DB OK?</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="630" :y1="77" :x2="670" :y2="77" color="#94a3b8" :width="2" />
<rect x="690" y="35" width="190" height="85" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="785" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">100%</text>
<text x="785" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">full admit</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Strength</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Natural warming · pause / rollback with live signal</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Cost</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Some users still see a partly cold cache during the ramp</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی سوم: جابه‌جایی تدریجی ترافیک. از صفر درصد شروع کنید، درصد کوچیکی بدید، متریک Cache و دیتابیس رو ببینید، بعد پنجاه درصد، بعد صد درصد. ترافیک واقعی خودش Cache رو گرم می‌کنه و تو هر مرحله می‌تونید توقف یا Rollback کنید.

نقطه‌ی ضعف. بخشی از کاربرها تو طول رمپ هنوز Cache نیمه‌سرد می‌بینن. این استراتژی ریسک رو پخش می‌کنه. حذفش نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Shadow
---

<div class="sc-kicker">Strategy 4</div>

# Shadow Traffic Warming

<div class="sc-lead">Copy production reads to the new version while responses still come from the current version.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="70" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="106" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Users</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="160" :y1="100" :x2="210" :y2="100" color="#7dd3fc" :width="2.2" flow />
<rect x="230" y="70" width="150" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="305" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Load balancer</text>
<text x="305" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fork reads</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="390" :y1="85" :x2="450" :y2="85" color="#34d399" :width="2.2" flow />
<text x="420" y="72" fill="#a7f3d0" style="font-size: 11px" font-weight="700">live</text>
<rect x="470" y="40" width="180" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="560" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Current version</text>
<text x="560" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">serves responses</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="390" :y1="115" :x2="450" :y2="115" color="#c4b5fd" :width="2.2" dashed flow />
<text x="420" y="140" fill="#e9d5ff" style="font-size: 11px" font-weight="700">shadow</text>
<rect x="470" y="120" width="180" height="55" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="560" y="145" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">New version</text>
<text x="560" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">warms cache only</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="660" :y1="147" :x2="720" :y2="147" color="#5eead4" :width="2" dashed />
<rect x="730" y="120" width="150" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="805" y="145" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">New cache</text>
<text x="805" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">real access patterns</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Strength</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Reveals real access patterns without user-facing cutover</div>
</div>
<div class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Trade-offs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Extra backend read load · use read-only paths / disable side effects</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی چهارم: Shadow Traffic. Load Balancer خوندن‌های پروداکشن رو فورک می‌کنه. نسخه‌ی فعلی پاسخ کاربر رو می‌ده. نسخه‌ی جدید فقط برای گرم کردن Cache همون خوندن‌ها رو مصرف می‌کنه.

قدرتش اینه که الگوی دسترسی واقعی رو نشون می‌ده، نه فهرست حدسی. هزینه‌ش بار خوندن اضافه روی بک‌انده. فقط مسیرهای امنِ فقط‌خواندنی رو سایه کنید، یا عوارض جانبی رو خاموش کنید. سایه نباید دوبار بنویسه یا دو بار ایمیل بفرسته.

</div>
-->

---
layout: default
class: sc
section: Lazy
---

<div class="sc-kicker">Strategy 5</div>

# Lazy Warming with Request Coalescing

<div class="sc-lead">Several misses for one key join a <b>single</b> in-flight fetch — then share the result.</div>

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="30" width="90" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="30" y="78" width="90" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="30" y="126" width="90" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="53" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Miss</text>
<text x="75" y="101" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Miss</text>
<text x="75" y="149" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Miss</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="130" :y1="48" :x2="190" :y2="48" color="#fb7185" :width="1.8" />
<ScArrow :x1="130" :y1="96" :x2="190" :y2="96" color="#c4b5fd" :width="1.8" dashed />
<ScArrow :x1="130" :y1="144" :x2="190" :y2="144" color="#c4b5fd" :width="1.8" dashed />
<rect x="200" y="70" width="200" height="60" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="300" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Single-flight</text>
<text x="300" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">one rebuild / key</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="410" :y1="100" :x2="470" :y2="100" color="#f4c14a" :width="2.2" flow />
<rect x="490" y="70" width="150" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="565" y="105" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="650" :y1="100" :x2="700" :y2="100" color="#5eead4" :width="2.2" flow />
<rect x="720" y="70" width="160" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="800" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Cache fill</text>
<text x="800" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">waiters share</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Strength</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Handles unknown patterns · prevents duplicate rebuilds</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Limits</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">First caller still pays the miss · slow rebuild makes waiters wait</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی پنجم: گرم کردن تنبل با Request Coalescing. چند تا Miss برای یه کلید به یه واکشی در حال اجرا می‌پیوندن. یکی به دیتابیس می‌ره و بقیه منتظر همون نتیجه می‌مونن.

این الگو برای الگوهای دسترسی ناشناخته عالیه و بازسازی تکراری رو قطع می‌کنه. محدودیت‌ها. اولین درخواست‌کننده هنوز هزینه‌ی Miss رو می‌پردازه. و اگه بازسازی کند باشه، همه‌ی انتظارکننده‌ها معطل می‌مونن. اغلب این لایه رو کنار گرم کردن پیش‌دستانه نگه می‌دارید تا دمِ توزیع رو پوشش بدید.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-offs</div>

# Compare the Warming Strategies

<div class="sc-lead" style="font-size: 0.9rem">Proactive warming suits known keys; lazy coalescing covers what predictions miss.</div>

<table class="sc-table mt-1" style="font-size: 0.58rem">
<thead>
<tr>
<th style="width: 24%">Strategy</th>
<th style="width: 22%">User impact</th>
<th style="width: 22%">Complexity</th>
<th style="width: 32%">Best fit</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="color:#99f6e4; font-weight:700">Pre-deployment</td>
<td style="color:#a7f3d0">Very low</td>
<td style="color:#fde68a">Medium</td>
<td style="color:#d5e0ee">Known hot set before cutover</td>
</tr>
<tr v-click>
<td style="color:#bae6fd; font-weight:700">Instance startup</td>
<td style="color:#a7f3d0">Low if bounded</td>
<td style="color:#fde68a">Low–medium</td>
<td style="color:#d5e0ee">Process-local L1 caches</td>
</tr>
<tr v-click>
<td style="color:#fde68a; font-weight:700">Gradual shift</td>
<td style="color:#fecaca">Some users cold</td>
<td style="color:#a7f3d0">Low–medium</td>
<td style="color:#d5e0ee">Need live signal + rollback</td>
</tr>
<tr v-click>
<td style="color:#e9d5ff; font-weight:700">Shadow traffic</td>
<td style="color:#a7f3d0">Users unaffected</td>
<td style="color:#fecaca">Higher</td>
<td style="color:#d5e0ee">Discover real access patterns</td>
</tr>
<tr v-click>
<td style="color:#c7d2fe; font-weight:700">Lazy + coalescing</td>
<td style="color:#fecaca">First callers wait</td>
<td style="color:#a7f3d0">Low–medium</td>
<td style="color:#d5e0ee">Unknown / long-tail keys</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

جدول رو ردیف‌به‌ردیف باز کنیم. گرم کردن پیش از دیپلوی اثر کاربری خیلی کم داره و برای مجموعه‌ی داغِ شناخته‌شده مناسبه. استارت‌آپ اینستنس برای L1 محلی خوبه، اگه محدود بمونه. جابه‌جایی تدریجی سیگنال زنده و Rollback می‌ده، ولی بعضی کاربرها Cache سرد می‌بینن. Shadow کاربر رو لمس نمی‌کنه، ولی پیچیده‌تره و الگوی واقعی رو کشف می‌کنه. تنبل به‌علاوه‌ی Coalescing دم توزیع و کلیدهای ناشناخته رو پوشش می‌ده، با اینکه اولین تماس‌گیرنده‌ها منتظر می‌مونن.

جمع اسلاید. گرم کردن پیش‌دستانه برای کلیدهای شناخته‌شده. Coalescing تنبل برای چیزی که پیش‌بینی از دست می‌ده. تو پروداکشن اغلب ترکیب می‌شن.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Hot-Key Selection</div>

# Choose the Right Keys to Warm

<div class="sc-lead" style="font-size: 0.88rem">Discover hot keys from logs, analytics, samples, business rules, and targeted queries — then prioritize.</div>

<div class="sc-chips mt-1" style="gap: 0.28rem; flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.58rem">Cache access logs</span>
<span class="sc-chip" style="font-size: 0.58rem">App analytics</span>
<span class="sc-chip" style="font-size: 0.58rem">Sampled request logs</span>
<span class="sc-chip" style="font-size: 0.58rem">Business rules</span>
<span class="sc-chip" style="font-size: 0.58rem">Targeted DB queries</span>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.4rem 0.65rem; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Critical</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Feature flags · pricing rules · checkout config — failure may pause rollout</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">High</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Homepage modules · popular products · category pages</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Medium</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Profile summaries · organization metadata</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.65rem; border-color: rgba(148,163,184,0.45)">
<div style="font-size: 0.78rem; color:#cbd5e1; font-weight:700">Low</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Recommendations · analytics widgets · secondary panels — do not block rollout</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

انتخاب کلید درست از کشف شروع می‌شه. لاگ دسترسی Cache، آنالیتیکس اپلیکیشن، نمونه‌ی لاگ درخواست، قواعد کسب‌وکار، و کوئری‌های هدفمند روی دیتابیس. بعد نردبان اولویت رو باز کنید.

حیاتی: فلگ قابلیت، قواعد قیمت‌گذاری، کانفیگ تسویه‌حساب. شکست اینا ممکنه رول‌اوت رو متوقف کنه. بالا: ماژول‌های صفحه‌ی اصلی، محصولات محبوب، صفحات دسته. متوسط: خلاصه‌ی پروفایل و متادیتای سازمان. پایین: پیشنهادها، ویجت آنالیتیکس، پنل‌های ثانویه. اینا نباید رول‌اوت رو مسدود کنن. پیام: همه‌ی کلیدها برابر نیستن.

</div>
-->

---
layout: default
class: sc
section: Safety Load
---

<div class="sc-kicker">Production Safety</div>

# Control Load and Preserve Correctness

<div class="sc-lead">A successful warmup must not create the next outage — or the next synchronized expiry.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Throttle</div>
<div class="sc-list cons mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">Rate-limit the warmer</div>
<div class="item">Start with low concurrency</div>
<div class="item">Watch backend capacity continuously</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Correctness</div>
<div class="sc-list pros mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">Prefer the real application read path</div>
<div class="item">Add TTL jitter on warmed keys</div>
<div class="item">Avoid writing a synchronized expiry bomb</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.12s">
<rect x="40" y="25" width="140" height="50" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="110" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Warmer</text>
<ScArrow :x1="190" :y1="50" :x2="250" :y2="50" color="#fb7185" :width="2" />
<rect x="260" y="25" width="160" height="50" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="340" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Rate limit</text>
<ScArrow :x1="430" :y1="50" :x2="490" :y2="50" color="#f4c14a" :width="2" />
<rect x="500" y="25" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="580" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Backend</text>
<ScArrow :x1="670" :y1="50" :x2="730" :y2="50" color="#5eead4" :width="2" />
<rect x="740" y="25" width="140" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="810" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Cache</text>
<text x="810" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">TTL + jitter</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ایمنی پروداکشن دو وجه داره. کنترل بار، و حفظ درستی. گرم‌کننده رو Rate Limit کنید، با هم‌زمانی کم شروع کنید، و ظرفیت بک‌اند رو مدام ببینید. مسیر رو روی اسلاید دنبال کنید. Warmer، بعد Rate Limit، بعد Backend، بعد Cache.

برای درستی، تا حد امکان از مسیر خوندن واقعی اپلیکیشن استفاده کنید تا همون serialization و منطق کسب‌وکار اعمال بشه. روی کلیدهای گرم‌شده TTL Jitter بذارید تا یه Warmup موفق، انقضای هم‌زمان بعدی نسازه. یعنی بمب انقضای هم‌زمان نکارید.

</div>
-->

---
layout: default
class: sc
section: Safety Scope
---

<div class="sc-kicker">Production Safety</div>

# Scope, Retries, and Failure Policy

<div class="sc-lead">Warm the smallest useful set. Make warmers safe to retry. Decide what may block a rollout.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Warming too much</div>
<div class="sc-list cons mt-2" style="font-size: 0.72rem; gap: 0.2rem">
<div class="item">Deployment delays</div>
<div class="item">Database overload</div>
<div class="item">Cache eviction of hotter keys</div>
<div class="item">Wasted memory</div>
<div class="item">Hides application inefficiencies</div>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">Tiered failure policy</div>
<div class="sc-list pros mt-2" style="font-size: 0.72rem; gap: 0.2rem">
<div class="item">Critical keys must warm</div>
<div class="item">Limited high-priority failures OK</div>
<div class="item">Low-priority never blocks rollout</div>
<div class="item">Pause warming if DB overloads</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Retry-safe warmers + scoped sets beat “warm everything” every time</div>
</div>
<!--
<div dir="rtl" lang="fa">

دامنه رو کوچیک نگه دارید و گرم‌کننده رو برای Retry امن طراحی کنید. اجرای دوباره نباید داده‌ی غلط یا بار انفجاری بسازه.

گرم کردن بیش از حد خطرناکه. دیپلوی دیر می‌شه، دیتابیس اشباع می‌شه، کلیدهای داغ‌تر Evict می‌شن، حافظه تلف می‌شه، و ناکارآمدی‌های اپلیکیشن پنهان می‌مونه. سیاست شکست رو لایه‌بندی کنید. کلیدهای حیاتی باید گرم بشن. شکست محدود تو اولویت بالا ممکنه قابل قبول باشه. اولویت پایین هیچ‌وقت رول‌اوت رو مسدود نکنه. و اگه دیتابیس اشباع شد، خودِ Warming رو متوقف کنید.

</div>
-->

---
layout: default
class: sc
section: Monitoring
---

<div class="sc-kicker">Observability</div>

# Monitoring the Warmup

<div class="sc-lead">Measure readiness and backend health — not just “job finished.”</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Metrics</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">Keys warmed vs. planned</div>
<div class="item">Warmup failures and duration</div>
<div class="item">Cache hit rate by route</div>
<div class="item">Database QPS and latency</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Alert when</div>
<div class="sc-list cons mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">Critical warmup fails</div>
<div class="item">Post-rollout hit rate unexpectedly low</div>
<div class="item">Backend load / latency climbs</div>
<div class="item">Warmup exceeds deployment budget</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایش Warmup یعنی آمادگی و سلامت بک‌اند رو بسنجید، نه فقط اینکه جاب تموم شده. متریک‌ها: کلیدهای گرم‌شده در برابر برنامه، شکست‌ها و مدت Warmup، Hit Rate بر اساس مسیر، و QPS و تأخیر دیتابیس.

هشدارها رو ببینید. شکست Warmup حیاتی، Hit Rate غیرمنتظره پایین بعد از رول‌اوت، افزایش بار یا تأخیر بک‌اند، و طولانی شدن Warmup از بودجه‌ی دیپلوی. بدون این سیگنال‌ها، گرم کردن کور می‌شه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Blueprint</div>

# Summary: Make Cold Starts Boring

<div class="sc-lead" style="font-size: 0.92rem">Warm important data before users depend on it — only when cold-cache risk justifies the cost.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">1 · Small prioritized set</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Critical → high → medium → low</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:700">2 · Matching strategy</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Pre-deploy · startup · ramp · shadow · lazy coalesce</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">3 · Throttle & monitor</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Rate limits, TTL jitter, readiness metrics, alerts</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">4 · Shift on readiness</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Admit traffic by key readiness and backend health</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.08s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700">Cold starts should be routine operations — not surprise incidents.</div>
</div>

<div style="margin-top: 0.45rem; font-size: 0.62rem; color:#6d829b; text-align: center">Source: Cache Warming chapter</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی. داده‌ی مهم رو قبل از وابستگی کاربر گرم کنید. فقط وقتی خطر Cold Cache هزینه‌ی عملیاتی رو توجیه می‌کنه. نقشه‌ی عملی چهار قدم داره. مجموعه‌ی کوچیک اولویت‌بندی‌شده. استراتژی متناسب. محدودسازی نرخ و پایش. و جابه‌جایی ترافیک بر اساس آمادگی کلیدها و سلامت بک‌اند.

شروع سرد باید عملیات روزمره و کسل‌کننده باشه، نه حادثه‌ی غافلگیرکننده. منبع این جلسه فصل Cache Warming ـه. ممنون که همراه بودید.

</div>
-->
