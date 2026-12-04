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
<path d="M230 90 H268" stroke="#94a3b8" stroke-width="2" />
<polygon points="268,85 280,90 268,95" fill="#94a3b8" />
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
<path d="M160 214 H230" stroke="#5eead4" stroke-width="2" />
<polygon points="230,209 242,214 230,219" fill="#5eead4" />
<rect x="250" y="190" width="120" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="310" y="220" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Hits first</text>
<path d="M380 214 H410" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 3" opacity="0.55" />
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

سلام و خوش اومدید به جلسه‌ی پنجاه‌ویکم. موضوع امروز ⁨Cache Warming⁩ است: بارگذاری داده‌هایی که به‌احتمال زیاد لازم می‌شوند، قبل از این‌که ترافیک زنده به آن‌ها وابسته شود.

روی اسلاید تضاد را ببینید. ⁨Cache⁩ سرد اسلات‌های خالی دارد و تقریباً همه‌چیز ⁨Miss⁩ می‌شود. ⁨Cache⁩ گرم کلیدهای داغ را از قبل آماده دارد؛ کاربران اول ⁨Hit⁩ می‌گیرند و پایگاه داده فقط حاشیه‌ای درگیر می‌شود.

در حدود پانزده دقیقه می‌بینیم ⁨Warming⁩ چیست، چرا ⁨Cold Cache⁩ خطرناک است، چه وقت ارزش دارد، پنج استراتژی اصلی، انتخاب کلیدها، و ایمنی در پروداکشن.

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
<path d="M250 64 H310" stroke="#5eead4" stroke-width="2.2" />
<polygon points="310,59 322,64 310,69" fill="#5eead4" />
<rect x="330" y="28" width="200" height="72" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="430" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Cache</text>
<text x="430" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">partial, intentional fill</text>
<path d="M540 64 H600" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="5 3" />
<polygon points="600,59 612,64 600,69" fill="#f4c14a" />
<rect x="620" y="28" width="260" height="72" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="750" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database / services</text>
<text x="750" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">source of truth — not fully copied</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تعریف ⁨Cache Warming⁩: پیش‌بارگذاری داده‌هایی که به‌احتمال زیاد لازم می‌شوند. بدون گرم‌کردن، اولین درخواست‌های زنده ⁨Miss⁩ می‌خورند و زیر فشار، کلیدهای داغ را بازسازی می‌کنند. با گرم‌کردن، همان کلیدهای داغ از قبل ⁨Hit⁩ می‌دهند.

تأکید کلیدی: هدف کپی کردن کل پایگاه داده داخل حافظه نیست. کارگر گرم‌کننده یک مجموعه‌ی کوچک و باارزش را انتخاب می‌کند، از مسیر خواندن معمول یا مسیر کنترل‌شده می‌گیرد، و فقط همان بخش را در ⁨Cache⁩ می‌گذارد. منبع حقیقت همان پایگاه یا سرویس است؛ ⁨Warming⁩ فقط فشار موج اول را کم می‌کند.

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
<path d="M110 22 H220" stroke="#fb7185" stroke-width="2" />
<polygon points="220,17 232,22 220,27" fill="#fb7185" />
<text x="280" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">DB reads</text>
<path d="M340 22 H450" stroke="#fb7185" stroke-width="2" />
<polygon points="450,17 462,22 450,27" fill="#fb7185" />
<text x="520" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Latency</text>
<path d="M570 22 H680" stroke="#fb7185" stroke-width="2" />
<polygon points="680,17 692,22 680,27" fill="#fb7185" />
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

مشکل ⁨Cold Cache⁩ را به شکل یک زنجیره ببینید: ⁨Miss⁩ بیشتر، خواندن بیشتر از پایگاه، تأخیر بالاتر، سپس ⁨Timeout⁩ و خطا. اگر کلاینت‌ها ⁨Retry⁩ کنند، بار حتی بدتر می‌شود.

مثال عددی فصل را باز کنید. با ده هزار درخواست در ثانیه و نودوپنج درصد ⁨Hit Rate⁩، پایگاه حدود پانصد خواندن در ثانیه می‌بیند. همان ترافیک روی ⁨Cache⁩ سرد، ⁨Hit Rate⁩ صفر می‌شود و ده هزار خواندن در ثانیه به پایگاه می‌رسد—تقریباً بیست برابر بار مبدأ. سیستم برای حالت گرم سایز شده؛ حالت سرد می‌تواند حادثه بسازد.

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

پنج علت رایج را یکی‌یکی باز کنید. اینستنس‌های جدید اپلیکیشن ⁨L1⁩ محلی خالی دارند. ری‌استارت یا تعویض نود ⁨Cache⁩ مجموعه داغ را از بین می‌برد. نسخه‌ی جدید کلید فضا را عملاً خالی می‌کند. حذف یا ⁨Flush⁩ بزرگ، و انقضای هم‌زمان تعداد زیادی کلید، پنجره‌ی سرد چندکلیدی می‌سازند.

پیام مهم: سرویس ⁨Cache⁩ می‌تواند از نظر سلامت کاملاً سبز باشد، ولی هنوز برای ترافیک مفید سرد باشد. «بالا بودن» با «گرم بودن» یکی نیست.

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

⁨Warming⁩ رایگان نیست: ظرفیت مبدأ، پیچیدگی دیپلوی، و زمان را مصرف می‌کند. پس فقط وقتی ارزش دارد که خطر ⁨Cold Cache⁩ واقعی باشد.

نامزدهای خوب: ترافیک بالا با فضای کم روی پایگاه، مسیرهای حیاتی، داده‌ی داغ قابل‌پیش‌بینی، فضای کلید نسخه‌دار بعد از برش، و ⁨Cache⁩های محلی پروسس که هر بوت خالی می‌شوند. نامزدهای ضعیف: ترافیک کم با ظرفیت اضافه، داده خیلی شخصی یا زودتغییر، ⁨Working Set⁩ خیلی بزرگ که ⁨Eviction⁩ می‌سازد، و قابلیت‌های ⁨Best-effort⁩.

هدف آموزشی را بگویید: طوفان ⁨Miss⁩ خطرناک را کم کنید، نه این‌که هر ⁨Miss⁩ی را حذف کنید.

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
<path d="M160 75 H200" stroke="#94a3b8" stroke-width="2" />
<polygon points="200,70 212,75 200,80" fill="#94a3b8" />
<rect x="220" y="40" width="130" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="285" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Hot-key list</text>
<text x="285" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">identify targets</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M360 75 H400" stroke="#5eead4" stroke-width="2" />
<polygon points="400,70 412,75 400,80" fill="#5eead4" />
<rect x="420" y="40" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="495" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Warm via reads</text>
<text x="495" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">normal read path</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M580 75 H620" stroke="#f4c14a" stroke-width="2" />
<polygon points="620,70 632,75 620,80" fill="#f4c14a" />
<rect x="640" y="40" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="705" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Verify keys</text>
<text x="705" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">critical ready?</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M780 75 H810" stroke="#34d399" stroke-width="2" />
<polygon points="810,70 822,75 810,80" fill="#34d399" />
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

استراتژی اول: گرم‌کردن پیش از دیپلوی. نسخه جدید را با ترافیک کم یا صفر مستقر کنید، کلیدهای داغ را شناسایی کنید، تا حد امکان از مسیر خواندن عادی گرم کنید، کلیدهای حیاتی را بررسی کنید، و بعد ترافیک را جابه‌جا کنید.

مزیت‌ها: اثر کم روی کاربر و سیگنال آمادگی روشن قبل از برش. بده‌بستان‌ها: فهرست ایستا ممکن است تقاضای واقعی را از دست بدهد، و خود ⁨Warming⁩ برای ظرفیت بک‌اند رقابت می‌کند. پس نرخ گرم‌کردن را محدود نگه دارید.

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
<path d="M200 90 H250" stroke="#5eead4" stroke-width="2.2" />
<polygon points="250,85 262,90 250,95" fill="#5eead4" />
<rect x="270" y="50" width="170" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="355" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Local L1 cache</text>
<text x="355" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">small curated set</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M450 90 H500" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="500,85 512,90 500,95" fill="#f4c14a" />
<rect x="520" y="50" width="160" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="600" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Startup checks</text>
<text x="600" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">ready before traffic</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M690 90 H740" stroke="#7dd3fc" stroke-width="2.2" />
<polygon points="740,85 752,90 740,95" fill="#7dd3fc" />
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

استراتژی دوم مناسب ⁨L1⁩ محلی داخل پروسس است. اینستنس جدید بالا می‌آید، مجموعه‌ی کوچکی را در ⁨Cache⁩ محلی بار می‌کند، چک‌های استارت‌آپ را پاس می‌کند، و فقط بعد ⁨Load Balancer⁩ ترافیک می‌دهد.

هشدار عملیاتی را پررنگ بگویید: گرم‌کردن بیش‌ازحد دیپلوی را کند و ⁨Autoscaling⁩ را بی‌ثبات می‌کند. بودجه‌ی زمانی و اندازه‌ی مجموعه را محدود نگه دارید؛ این استراتژی برای «همه‌چیز» نیست، برای چند کلید حیاتی است.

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
<path d="M190 77 H230" stroke="#94a3b8" stroke-width="2" />
<polygon points="230,72 242,77 230,82" fill="#94a3b8" />
<rect x="250" y="35" width="150" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="325" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Small %</text>
<text x="325" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">check metrics</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M410 77 H450" stroke="#94a3b8" stroke-width="2" />
<polygon points="450,72 462,77 450,82" fill="#94a3b8" />
<rect x="470" y="35" width="150" height="85" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="545" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">50%</text>
<text x="545" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cache + DB OK?</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M630 77 H670" stroke="#94a3b8" stroke-width="2" />
<polygon points="670,72 682,77 670,82" fill="#94a3b8" />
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

استراتژی سوم: جابه‌جایی تدریجی ترافیک. از صفر درصد شروع کنید، درصد کوچکی بدهید، متریک ⁨Cache⁩ و پایگاه را ببینید، بعد پنجاه درصد، بعد صد درصد. ترافیک واقعی خودش ⁨Cache⁩ را گرم می‌کند و در هر مرحله می‌توانید توقف یا ⁨Rollback⁩ کنید.

نقطه‌ی ضعف را با کلیک نشان دهید: بخشی از کاربران در طول رمپ هنوز ⁨Cache⁩ نیمه‌سرد می‌بینند. این استراتژی ریسک را پخش می‌کند، نه این‌که حذف کند.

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
<path d="M160 100 H210" stroke="#7dd3fc" stroke-width="2.2" />
<polygon points="210,95 222,100 210,105" fill="#7dd3fc" />
<rect x="230" y="70" width="150" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="305" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Load balancer</text>
<text x="305" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fork reads</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M390 85 H450" stroke="#34d399" stroke-width="2.2" />
<polygon points="450,80 462,85 450,90" fill="#34d399" />
<text x="420" y="72" fill="#a7f3d0" style="font-size: 11px" font-weight="700">live</text>
<rect x="470" y="40" width="180" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="560" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Current version</text>
<text x="560" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">serves responses</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M390 115 H450" stroke="#c4b5fd" stroke-width="2.2" stroke-dasharray="6 4" />
<polygon points="450,110 462,115 450,120" fill="#c4b5fd" />
<text x="420" y="140" fill="#e9d5ff" style="font-size: 11px" font-weight="700">shadow</text>
<rect x="470" y="120" width="180" height="55" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="560" y="145" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">New version</text>
<text x="560" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">warms cache only</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M660 147 H720" stroke="#5eead4" stroke-width="2" stroke-dasharray="5 3" />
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

استراتژی چهارم: ⁨Shadow Traffic⁩. ⁨Load Balancer⁩ خواندن‌های پروداکشن را فورک می‌کند: نسخه‌ی فعلی پاسخ کاربر را می‌دهد، نسخه‌ی جدید فقط برای گرم‌کردن ⁨Cache⁩ همان خواندن‌ها را مصرف می‌کند.

قدرتش این است که الگوی دسترسی واقعی را نشان می‌دهد، نه فهرست حدسی. هزینه‌اش بار خواندن اضافه روی بک‌اند است. فقط مسیرهای امنِ فقط‌خواندنی را سایه کنید یا عوارض جانبی را خاموش کنید—سایه نباید دوبار بنویسد یا دو بار ایمیل بفرستد.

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
<path d="M130 48 H190" stroke="#fb7185" stroke-width="1.8" />
<path d="M130 96 H190" stroke="#c4b5fd" stroke-width="1.8" stroke-dasharray="5 3" />
<path d="M130 144 H190" stroke="#c4b5fd" stroke-width="1.8" stroke-dasharray="5 3" />
<rect x="200" y="70" width="200" height="60" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="300" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Single-flight</text>
<text x="300" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">one rebuild / key</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M410 100 H470" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="470,95 482,100 470,105" fill="#f4c14a" />
<rect x="490" y="70" width="150" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="565" y="105" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M650 100 H700" stroke="#5eead4" stroke-width="2.2" />
<polygon points="700,95 712,100 700,105" fill="#5eead4" />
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

استراتژی پنجم: گرم‌کردن تنبل با ⁨Request Coalescing⁩. چند ⁨Miss⁩ برای یک کلید به یک واکشی در حال اجرا می‌پیوندند؛ یکی به پایگاه می‌رود و بقیه منتظر همان نتیجه می‌مانند.

این الگو برای الگوهای دسترسی ناشناخته عالی است و بازسازی تکراری را قطع می‌کند. محدودیت‌ها را بگویید: اولین درخواست‌کننده هنوز هزینه‌ی ⁨Miss⁩ را می‌پردازد، و اگر بازسازی کند باشد، همه‌ی انتظارکنندگان معطل می‌مانند. اغلب این لایه را کنار گرم‌کردن پیش‌دستانه نگه می‌دارید تا دمِ توزیع را پوشش دهد.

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

جدول را ردیف‌به‌ردیف باز کنید. گرم‌کردن پیش از دیپلوی اثر کاربری خیلی کم دارد و برای مجموعه‌ی داغِ شناخته‌شده مناسب است. استارت‌آپ اینستنس برای ⁨L1⁩ محلی خوب است اگر محدود بماند. جابه‌جایی تدریجی سیگنال زنده و ⁨Rollback⁩ می‌دهد ولی بعضی کاربران ⁨Cache⁩ سرد می‌بینند. ⁨Shadow⁩ کاربر را لمس نمی‌کند ولی پیچیده‌تر است و الگوی واقعی را کشف می‌کند. تنبل به‌علاوه‌ی ⁨Coalescing⁩ دم توزیع و کلیدهای ناشناخته را پوشش می‌دهد، با این‌که اولین تماس‌گیرنده‌ها منتظر می‌مانند.

جمع‌بندی اسلاید: گرم‌کردن پیش‌دستانه برای کلیدهای شناخته‌شده؛ ⁨Coalescing⁩ تنبل برای چیزی که پیش‌بینی از دست می‌دهد. در پروداکشن اغلب ترکیب می‌شوند.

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

انتخاب کلید درست از کشف شروع می‌شود: لاگ دسترسی ⁨Cache⁩، آنالیتیکس اپلیکیشن، نمونه‌ی لاگ درخواست، قواعد کسب‌وکار، و کوئری‌های هدفمند روی پایگاه. بعد نردبان اولویت را باز کنید.

حیاتی: فلگ قابلیت، قواعد قیمت‌گذاری، کانفیگ تسویه‌حساب—شکست این‌ها ممکن است رول‌اوت را متوقف کند. بالا: ماژول‌های صفحه‌ی اصلی، محصولات محبوب، صفحات دسته. متوسط: خلاصه‌ی پروفایل و متادیتای سازمان. پایین: پیشنهادها، ویجت آنالیتیکس، پنل‌های ثانویه—این‌ها نباید رول‌اوت را مسدود کنند. پیام: همه‌ی کلیدها برابر نیستند.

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
<path d="M190 50 H250" stroke="#fb7185" stroke-width="2" />
<rect x="260" y="25" width="160" height="50" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="340" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Rate limit</text>
<path d="M430 50 H490" stroke="#f4c14a" stroke-width="2" />
<rect x="500" y="25" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="580" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Backend</text>
<path d="M670 50 H730" stroke="#5eead4" stroke-width="2" />
<rect x="740" y="25" width="140" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="810" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Cache</text>
<text x="810" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">TTL + jitter</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ایمنی پروداکشن دو وجه دارد: کنترل بار و حفظ درستی. گرم‌کننده را ⁨Rate Limit⁩ کنید، با هم‌زمانی کم شروع کنید، و ظرفیت بک‌اند را مدام ببینید. مسیر را روی اسلاید دنبال کنید: ⁨Warmer → Rate Limit → Backend → Cache⁩.

برای درستی، تا حد امکان از مسیر خواندن واقعی اپلیکیشن استفاده کنید تا همان سریالایزیشن و منطق کسب‌وکار اعمال شود. روی کلیدهای گرم‌شده ⁨TTL Jitter⁩ بگذارید تا یک ⁨Warmup⁩ موفق، انقضای هم‌زمان بعدی نسازد—یعنی بمب انقضای هم‌زمان نکارید.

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

دامنه را کوچک نگه دارید و گرم‌کننده را برای ⁨Retry⁩ امن طراحی کنید—اجرای دوباره نباید داده‌ی غلط یا بار انفجاری بسازد.

گرم‌کردن بیش‌ازحد خطرناک است: دیپلوی دیر می‌شود، پایگاه اشباع می‌شود، کلیدهای داغ‌تر ⁨Evict⁩ می‌شوند، حافظه تلف می‌شود، و ناکارآمدی‌های اپلیکیشن پنهان می‌ماند. در مقابل، سیاست شکست لایه‌بندی‌شده تعریف کنید: کلیدهای حیاتی باید گرم شوند؛ شکست محدود در اولویت بالا ممکن است قابل قبول باشد؛ اولویت پایین هرگز رول‌اوت را مسدود نکند؛ و اگر پایگاه اشباع شد، خود ⁨Warming⁩ را متوقف کنید.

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

پایش ⁨Warmup⁩ یعنی آمادگی و سلامت بک‌اند را بسنجید، نه فقط این‌که جاب تمام شده. متریک‌ها: کلیدهای گرم‌شده در برابر برنامه، شکست‌ها و مدت ⁨Warmup⁩، ⁨Hit Rate⁩ بر اساس مسیر، و ⁨QPS⁩ و تأخیر پایگاه.

هشدارها را با کلیک نشان دهید: شکست ⁨Warmup⁩ حیاتی، ⁨Hit Rate⁩ غیرمنتظره پایین بعد از رول‌اوت، افزایش بار یا تأخیر بک‌اند، و طولانی‌شدن ⁨Warmup⁩ از بودجه‌ی دیپلوی. بدون این سیگنال‌ها، گرم‌کردن کور می‌شود.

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

جمع‌بندی: داده‌ی مهم را قبل از وابستگی کاربر گرم کنید—فقط وقتی خطر ⁨Cold Cache⁩ هزینه‌ی عملیاتی را توجیه می‌کند. نقشه‌ی عملی چهار قدم دارد: مجموعه‌ی کوچک اولویت‌بندی‌شده؛ استراتژی متناسب؛ محدودسازی نرخ و پایش؛ و جابه‌جایی ترافیک بر اساس آمادگی کلیدها و سلامت بک‌اند.

پیام پایانی را بگویید: شروع سرد باید عملیات روزمره و کسل‌کننده باشد، نه حادثه‌ی غافلگیرکننده. منبع این جلسه فصل ⁨Cache Warming⁩ است. ممنون که همراه بودید.

</div>
-->
