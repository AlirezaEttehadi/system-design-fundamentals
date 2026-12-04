---
theme: default
title: Cache Stampede
info: |
  Cache Stampede (The Thundering Herd Problem) — System Design Fundamentals,
  Session 50. A Persian-narrated educational video covering concurrent hot-key
  misses, common triggers, the self-reinforcing failure loop, prevention
  strategies (per-key locking, request coalescing, stale-while-revalidate,
  early/probabilistic refresh, TTL jitter, background pre-warming), production
  practices, and stampede monitoring.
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
  ogTitle: Cache Stampede
  ogDescription: How concurrent misses on a hot key can overwhelm your database — and how to prevent it
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 50</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">Cache Stampede</h1>
<div class="mt-2 text-base muted leading-snug">The Thundering Herd Problem</div>
<div class="mt-3 text-sm muted leading-snug" style="max-width: 22rem">One hot-key miss can turn thousands of cheap cache reads into identical database queries.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Hot key miss</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Locking</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">SWR</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Single-flight</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="36" width="72" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="16" y="86" width="72" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="16" y="136" width="72" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<rect x="16" y="186" width="72" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="52" y="59" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800">Req</text>
<text x="52" y="109" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800">Req</text>
<text x="52" y="159" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800">Req</text>
<text x="52" y="209" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800">Req</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M96 54 H150" stroke="#fb7185" stroke-width="1.8" />
<path d="M96 104 H150" stroke="#fb7185" stroke-width="1.8" />
<path d="M96 154 H150" stroke="#fb7185" stroke-width="1.8" />
<path d="M96 204 H150" stroke="#fb7185" stroke-width="1.8" />
<rect x="156" y="95" width="100" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="206" y="126" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">MISS</text>
<text x="206" y="146" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">product:42</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M266 110 H320" stroke="#fb7185" stroke-width="1.8" />
<path d="M266 130 H320" stroke="#fb7185" stroke-width="1.8" />
<path d="M266 150 H320" stroke="#fb7185" stroke-width="1.8" />
<path d="M266 170 H320" stroke="#fb7185" stroke-width="1.8" />
<rect x="328" y="95" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="393" y="126" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database</text>
<text x="393" y="146" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">N × same query</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="40" y="250" width="400" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="273" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Thousands of requests → identical rebuild work</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاهم. موضوع امروز ⁨Cache Stampede⁩ یا همان ⁨Thundering Herd Problem⁩ است.

ایده‌ی مرکزی ساده و خطرناک است: یک ⁨Miss⁩ روی یک کلید داغ می‌تواند هزاران خواندن ارزان از حافظه را به هزاران کوئری تکراری روی پایگاه داده تبدیل کند. روی اسلاید می‌بینید که چندین درخواست هم‌زمان به یک کلید می‌خورند، همه ⁨MISS⁩ می‌گیرند، و همه‌شان همان کار بازسازی را به سمت پایگاه می‌فرستند.

در حدود چهارده دقیقه، تعریف مسئله، محرک‌ها، حلقه‌ی شکست، استراتژی‌های پیشگیری، و پایش تولیدی را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Cache Stampede?

<div class="sc-lead">Concurrent misses for the <b>same hot key</b> race to rebuild the value — duplicate work floods the dependency.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.55rem">Normal</div>
<div style="font-size: 0.92rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Thousands of memory hits / sec</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Cache serves the hot key. Database barely notices.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Stampede</div>
<div style="font-size: 0.92rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Thousands of duplicate DB reads / sec</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Every waiter rebuilds the same value independently.</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.08s; padding: 0.55rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">Critical window: from first miss until the rebuilt value is written back</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Every request that arrives in that rebuild window joins the herd.</div>
</div>
<!--
<div dir="rtl" lang="fa">

تعریف ⁨Stampede⁩: چند درخواست هم‌زمان برای یک کلید داغ، همگی ⁨Miss⁩ می‌گیرند و هم‌زمان برای بازسازی همان مقدار مسابقه می‌گذارند. کار تکراری به وابستگی پایین‌دست—معمولاً پایگاه داده—سرازیر می‌شود.

در حالت عادی همان کلید داغ هزاران ⁨Hit⁩ در ثانیه می‌دهد و پایگاه تقریباً بی‌خبر می‌ماند. در ⁨Stampede⁩ همان حجم ترافیک به هزاران خواندن تکراری از پایگاه تبدیل می‌شود.

پنجره‌ی حیاتی از اولین ⁨Miss⁩ تا لحظه‌ای است که مقدار بازسازی‌شده دوباره در ⁨Cache⁩ نوشته شود. هر درخواستی که در این پنجره برسد به گله می‌پیوندد.

</div>
-->

---
layout: default
class: sc
section: Triggers
---

<div class="sc-kicker">Root Causes</div>

# Why Stampedes Happen

<div class="sc-lead">Five common triggers open a rebuild window on a popular key — or many keys at once.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700">1 · TTL expiration</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">A popular key reaches TTL = 0 under live traffic.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">2 · Explicit invalidation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Delete-on-write clears the key and opens a miss window.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700">3 · Cold cache</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Deployments, restarts, or reshuffling leave keys empty.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700">4 · Hot-key node failure</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Failure or slowness treated as a miss → rebuild storm.</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.8rem; border-color: rgba(94,234,212,0.4); text-align: center">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:700">5 · Synchronized expiration</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Many keys written together expire together → multi-key miss spike.</div>
</div>
<!--
<div dir="rtl" lang="fa">

پنج محرک رایج را مرور کنید. اول: انقضای ⁨TTL⁩ روی یک کلید محبوب زیر ترافیک زنده. دوم: باطل‌سازی صریح؛ الگوی ⁨Delete-on-write⁩ کلید را پاک می‌کند و پنجره‌ی ⁨Miss⁩ باز می‌شود. سوم: ⁨Cache⁩ سرد بعد از دیپلوی، ری‌استارت، یا جابه‌جایی شاردها. چهارم: خرابی یا کندی نودی که کلید داغ روی آن است و سیستم آن را مثل ⁨Miss⁩ رفتار می‌کند. پنجم: انقضای هم‌زمان تعداد زیادی کلید که با هم نوشته شده‌اند و با هم تمام می‌شوند—موج ⁨Miss⁩ چندکلیدی.

تأکید کنید که بعضی محرک‌ها یک کلید داغ را هدف می‌گیرند، و بعضی کل لایه را هم‌زمان خالی می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Vicious Cycle
---

<div class="sc-kicker">Failure Loop</div>

# The Vicious Cycle

<div class="sc-lead">A stampede is self-reinforcing — the longer the rebuild takes, the wider the window becomes.</div>

<svg viewBox="0 0 920 168" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="8" y="50" width="130" height="68" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="73" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Missing key</text>
<text x="73" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">concurrent rebuilds</text>
</g>
<g class="sc-in" style="--d:.08s">
<path d="M148 84 H188" stroke="#93a6bd" stroke-width="2" />
<polygon points="188,79 200,84 188,89" fill="#93a6bd" />
<rect x="208" y="50" width="130" height="68" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="273" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">DB slows</text>
<text x="273" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">duplicate QPS</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M348 84 H388" stroke="#93a6bd" stroke-width="2" />
<polygon points="388,79 400,84 388,89" fill="#93a6bd" />
<rect x="408" y="50" width="140" height="68" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="478" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Rebuild longer</text>
<text x="478" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">window widens</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M558 84 H598" stroke="#93a6bd" stroke-width="2" />
<polygon points="598,79 610,84 598,89" fill="#93a6bd" />
<rect x="618" y="50" width="140" height="68" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
<text x="688" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">More join</text>
<text x="688" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">pool + retries</text>
</g>
<path d="M688 128 C688 155, 73 155, 73 118" fill="none" stroke="#fb7185" stroke-width="1.8" stroke-dasharray="5 4" />
<polygon points="68,118 73,106 78,118" fill="#fb7185" />
</svg>

<table v-click class="sc-table mt-2" style="font-size: 0.7rem">
<thead>
<tr>
<th style="width: 28%">Metric</th>
<th style="width: 36%">Normal</th>
<th style="width: 36%">Stampede</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Hit rate (hot key)</td>
<td style="color:#a7f3d0">≈ 100%</td>
<td style="color:#fecaca">Collapses during rebuild</td>
</tr>
<tr>
<td style="color:#93a6bd">DB QPS for that key</td>
<td style="color:#a7f3d0">Near zero</td>
<td style="color:#fecaca">Spikes to request rate</td>
</tr>
<tr>
<td style="color:#93a6bd">Latency</td>
<td style="color:#a7f3d0">Cache latency</td>
<td style="color:#fecaca">DB latency + queueing</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

حلقه‌ی خودتقویت‌شونده را قدم‌به‌قدم بگویید: کلید نیست → بازسازی‌های هم‌زمان شروع می‌شود → پایگاه کند می‌شود → بازسازی طولانی‌تر می‌شود → پنجره بازتر می‌شود → درخواست‌های بیشتری وارد می‌شوند → استخر اتصال خالی می‌شود و کلاینت‌ها ⁨Retry⁩ می‌کنند، که خودش موج را بزرگ‌تر می‌کند.

جدول مقایسه را با کلیک نشان دهید: نرخ ⁨Hit⁩ کلید داغ سقوط می‌کند، ⁨QPS⁩ پایگاه برای همان کلید تا نرخ درخواست اوج می‌گیرد، و تأخیر از تأخیر حافظه به تأخیر پایگاه به‌علاوه‌ی صف تبدیل می‌شود. خطر واقعی فقط یک اسپایک کوتاه نیست؛ خطر حلقه‌ای است که خودش را تغذیه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Locking
---

<div class="sc-kicker">Strategy 1</div>

# Per-Key Distributed Locking

<div class="sc-lead">Only one requester rebuilds. Others wait, then re-read the cache.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="110" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Req 1</text>
<rect x="20" y="90" width="110" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Req 2</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="200" y="45" width="130" height="70" rx="12" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="265" y="78" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Lock Mgr</text>
<text x="265" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">key lock</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M140 45 H190" stroke="#34d399" stroke-width="2" />
<polygon points="190,40 200,45 190,50" fill="#34d399" />
<text x="165" y="36" fill="#a7f3d0" style="font-size: 11px" font-weight="700">acquire</text>
<path d="M140 115 H190" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
<polygon points="190,110 200,115 190,120" fill="#fb7185" />
<text x="165" y="140" fill="#fecaca" style="font-size: 11px" font-weight="700">wait</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M340 70 H400" stroke="#f4c14a" stroke-width="2" />
<polygon points="400,65 412,70 400,75" fill="#f4c14a" />
<rect x="420" y="40" width="110" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="475" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">DB rebuild</text>
<path d="M540 70 H590" stroke="#5eead4" stroke-width="2" />
<polygon points="590,65 602,70 590,75" fill="#5eead4" />
<rect x="610" y="40" width="120" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="670" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Cache SET</text>
<text x="670" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">then unlock</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M670 100 V155 H75 V115" fill="none" stroke="#34d399" stroke-width="1.8" stroke-dasharray="5 3" />
<polygon points="75,110 70,120 80,120" fill="#34d399" />
<text x="400" y="178" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Req 2 re-reads cache → HIT</text>
<rect x="760" y="120" width="140" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="830" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">1 rebuild only</text>
</g>
</svg>

<div v-click class="sc-chips mt-2" style="gap: 0.35rem; flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.62rem">Short lock TTL</span>
<span class="sc-chip" style="font-size: 0.62rem">Double-check after acquire</span>
<span class="sc-chip" style="font-size: 0.62rem">Caller wait timeout</span>
<span class="sc-chip" style="font-size: 0.62rem">Per-key scope</span>
<span class="sc-chip" style="font-size: 0.62rem">Verify ownership on delete</span>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی اول: قفل توزیع‌شده به ازای هر کلید. با کلیک اول مسیر بازسازی را ببینید: درخواست اول قفل را می‌گیرد، مقدار را از پایگاه می‌سازد، در ⁨Cache⁩ می‌نویسد، و قفل را آزاد می‌کند. با کلیک دوم مسیر انتظار مشخص می‌شود: درخواست دوم قفل را از دست می‌دهد، صبر می‌کند، بعد ⁨Cache⁩ را دوباره می‌خواند و معمولاً ⁨Hit⁩ می‌گیرد.

قوانین حیاتی را با کلیک سوم بگویید: ⁨TTL⁩ کوتاه برای قفل تا گیر نکند؛ بعد از گرفتن قفل دوباره ⁨Cache⁩ را چک کنید؛ برای صبر فراخواننده تایم‌اوت بگذارید؛ قفل را فقط روی همان کلید بگیرید نه سراسری؛ و هنگام حذف قفل مالکیت را بررسی کنید تا قفل دیگری را تصادفی آزاد نکنید.

</div>
-->

---
layout: default
class: sc
section: Coalescing
---

<div class="sc-kicker">Strategy 2</div>

# Request Coalescing (Single-Flight)

<div class="sc-lead">Inside one process: join the in-flight rebuild instead of starting another.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="30" width="100" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="80" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Req 1</text>
<rect x="30" y="90" width="100" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="80" y="116" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Req 2</text>
<rect x="30" y="150" width="100" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="80" y="176" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Req 3</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="220" y="55" width="280" height="130" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="360" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">App process · single-flight map</text>
<path d="M140 51 H210" stroke="#34d399" stroke-width="2" />
<polygon points="210,46 220,51 210,56" fill="#34d399" />
<text x="175" y="40" fill="#a7f3d0" style="font-size: 11px" font-weight="700">starts</text>
<path d="M140 111 H210" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="4 3" />
<path d="M140 171 H210" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="4 3" />
<text x="175" y="132" fill="#bae6fd" style="font-size: 11px" font-weight="700">join</text>
<rect x="260" y="100" width="200" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="360" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">1 in-flight future</text>
<text x="360" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">key = product:42</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M510 120 H580" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="580,115 592,120 580,125" fill="#f4c14a" />
<rect x="600" y="85" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="670" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">One DB read</text>
<text x="670" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">shared result</text>
<rect x="780" y="95" width="120" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="840" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">N waiters</text>
</g>
</svg>

<div class="sc-card good mt-1" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:600">Lightweight · no external lock service · process-local boundary</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Request Coalescing⁩ یا ⁨Single-Flight⁩ دفاع سبک داخل یک پروسس است. درخواست اول بازسازی را شروع می‌کند؛ درخواست‌های هم‌زمان ۲ و ۳ به‌جای کوئری جدید، به همان کار در حال اجرا می‌پیوندند و نتیجه‌ی مشترک را می‌گیرند.

مزیت بزرگ: بدون وابستگی خارجی و بدون سرویس قفل جدا. محدودیت مهم را بگویید: مرز دفاع نودمحلی است؛ اگر چند نمونه‌ی اپلیکیشن دارید، هر نود ممکن است هنوز یک بازسازی جدا بزند. برای حفاظت بین‌نودی معمولاً قفل توزیع‌شده یا لایه‌ی بالاتر لازم است.

</div>
-->

---
layout: default
class: sc
section: SWR
---

<div class="sc-kicker">Strategy 3</div>

# Stale-While-Revalidate (SWR)

<div class="sc-lead">Serve the stale value immediately. Refresh asynchronously in the background.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="70" width="840" height="36" rx="8" fill="rgba(42,63,92,0.9)" stroke="#2a3f5c" />
<!-- Fresh window -->
<rect x="40" y="70" width="420" height="36" rx="8" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
<text x="250" y="93" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Fresh TTL</text>
<!-- Stale grace -->
<rect x="460" y="70" width="280" height="36" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
<text x="600" y="93" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Stale grace window</text>
<!-- Expired -->
<rect x="740" y="70" width="140" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="810" y="93" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Hard miss</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M560 70 V40" stroke="#5eead4" stroke-width="1.8" />
<polygon points="555,40 560,28 565,40" fill="#5eead4" />
<text x="560" y="22" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Serve stale now</text>
<path d="M620 106 V145" stroke="#f4c14a" stroke-width="1.8" />
<polygon points="615,145 620,157 625,145" fill="#f4c14a" />
<text x="620" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Background refresh (one rebuild)</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Best when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Latency-sensitive reads that tolerate brief staleness</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Trade-off</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Users may briefly see the previous value during refresh</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل دوپنجره‌ای ⁨SWR⁩ را توضیح دهید: تا وقتی ⁨Fresh TTL⁩ زنده است پاسخ تازه است. بعد از آن، در پنجره‌ی ⁨Stale Grace⁩ هنوز مقدار قبلی را فوری برمی‌گردانید و هم‌زمان یک بازسازی ناهم‌زمان در پس‌زمینه راه می‌اندازید. فقط وقتی از پنجره‌ی ⁨Grace⁩ هم رد شوید، ⁨Hard Miss⁩ واقعی دارید.

این الگو برای خواندن‌های حساس به تأخیر عالی است، به شرطی که کمی کهنگی کوتاه قابل قبول باشد. مبادله‌اش همین است: ممکن است برای چند لحظه نسخه‌ی قبلی دیده شود، ولی مسیر کاربر منتظر پایگاه نمی‌ماند و طوفان هم‌زمان کمتر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Early Refresh
---

<div class="sc-kicker">Strategy 4</div>

# Early Refresh: Scheduled & Probabilistic

<div class="sc-lead">Refresh <b>before</b> expiration so the user path rarely sees a miss.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Scheduled</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Background jobs for known keys</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.35">Homepages, top products, configs — refresh on a timer so TTL never becomes a cliff.</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="10" y="18" width="90" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="55" y="41" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Worker</text>
<path d="M110 36 H160" stroke="#5eead4" stroke-width="2" />
<polygon points="160,31 172,36 160,41" fill="#5eead4" />
<rect x="180" y="18" width="90" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="225" y="41" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Cache</text>
<path d="M280 36 H320" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<rect x="300" y="8" width="50" height="20" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="325" y="22" text-anchor="middle" fill="#fde68a" style="font-size: 9px" font-weight="700">DB</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Probabilistic · XFetch</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Higher chance as TTL shrinks</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.35">On each hit near expiry, randomly decide to rebuild early. Traffic itself spreads refresh work.</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="20" y="28" width="320" height="14" rx="7" fill="rgba(42,63,92,0.9)" />
<rect x="20" y="28" width="220" height="14" rx="7" fill="rgba(94,234,212,0.25)" />
<rect x="240" y="28" width="100" height="14" rx="7" fill="rgba(244,193,74,0.35)" />
<text x="120" y="22" fill="#99f6e4" style="font-size: 10px" font-weight="700">Fresh</text>
<text x="290" y="22" fill="#fde68a" style="font-size: 10px" font-weight="700">P(refresh)↑</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایده‌ی Early Refresh این است که قبل از انقضا بازسازی کنید تا مسیر کاربر کمتر ⁨Miss⁩ ببیند. دو شکل رایج را مقایسه کنید.

شکل زمان‌بندی‌شده: جاب‌های پس‌زمینه برای کلیدهای شناخته‌شده—صفحه‌ی اصلی، محصولات پرفروش، پیکربندی‌ها—به‌صورت دوره‌ای ⁨Cache⁩ را تازه نگه می‌دارند تا ⁨TTL⁩ تبدیل به پرتگاه نشود.

شکل احتمالی، مفهوم الگوریتم ⁨XFetch⁩: هرچه ⁨TTL⁩ باقی‌مانده کمتر شود، احتمال اینکه یک ⁨Hit⁩ همان‌جا بازسازی زودهنگام را شروع کند بالاتر می‌رود. خود ترافیک کار بازسازی را پخش می‌کند و همه هم‌زمان به لبه‌ی انقضا نمی‌خورند. هزینه‌اش کوئری‌های حدسیِ اضافه است.

</div>
-->

---
layout: default
class: sc
section: Jitter · Warm
---

<div class="sc-kicker">Strategies 5 &amp; 6</div>

# TTL Jitter and Background Pre-Warming

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">TTL Jitter</div>
<div class="sc-mono mt-2" style="font-size: 0.78rem; color:#bae6fd">base_ttl + random_jitter</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Smooths synchronized expiration across many keys written together.</div>
<div v-click class="sc-card bad mt-2" style="padding: 0.4rem 0.6rem">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:600">Does <b>not</b> fix a single hot-key stampede</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.65rem 0.8rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Background Pre-Warming</div>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700; margin-top: 0.4rem">Rebuild off the user path</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">For predictable high-traffic keys — homepages, top products, configs — aim for near-100% hits.</div>
<svg viewBox="0 0 340 80" class="sc-svg mt-2">
<rect x="10" y="20" width="80" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="50" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Worker</text>
<path d="M100 40 H150" stroke="#5eead4" stroke-width="2" />
<polygon points="150,35 162,40 150,45" fill="#5eead4" />
<rect x="170" y="20" width="80" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="210" y="44" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Warm</text>
<path d="M270 40 H300" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="4 3" />
<rect x="280" y="10" width="50" height="24" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="305" y="26" text-anchor="middle" fill="#bae6fd" style="font-size: 9px" font-weight="700">Users</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو استراتژی مکمل. ⁨TTL Jitter⁩ یعنی به ⁨TTL⁩ پایه یک افست تصادفی اضافه کنید تا کلیدهایی که با هم نوشته شده‌اند با هم منقضی نشوند و اسپایک چندکلیدی صاف شود. نکته‌ی مهم آموزشی: ⁨Jitter⁩ طوفان روی یک کلید داغِ واحد را حل نمی‌کند؛ فقط انقضای هم‌زمان مجموعه‌ای از کلیدها را پخش می‌کند.

⁨Background Pre-Warming⁩ بازسازی را کاملاً از مسیر کاربر خارج می‌کند. برای کلیدهای پرترافیکِ قابل‌پیش‌بینی—صفحه‌ی اصلی، محصولات برتر، کانفیگ‌ها—کارگر پس‌زمینه ⁨Cache⁩ را گرم نگه می‌دارد تا مسیر کاربر تقریباً همیشه ⁨Hit⁩ ببیند. هزینه‌اش این است که باید از قبل بدانید کدام کلیدها ارزش گرم‌کردن دارند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-offs</div>

# Mitigation Strategy Comparison

<div class="sc-lead" style="font-size: 0.95rem">Pick layers that cover each other’s blind spots — production usually combines 2–3.</div>

<table class="sc-table mt-1" style="font-size: 0.62rem">
<thead>
<tr>
<th style="width: 22%">Strategy</th>
<th style="width: 39%">Strength</th>
<th style="width: 39%">Limit</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="color:#e9d5ff; font-weight:700">Per-key locking</td>
<td style="color:#a7f3d0">Cross-process protection</td>
<td style="color:#fecaca">Lock-wait complexity</td>
</tr>
<tr v-click>
<td style="color:#99f6e4; font-weight:700">Request coalescing</td>
<td style="color:#a7f3d0">In-process traffic suppression</td>
<td style="color:#fecaca">Node-local boundary</td>
</tr>
<tr v-click>
<td style="color:#fde68a; font-weight:700">Stale-while-revalidate</td>
<td style="color:#a7f3d0">Instant low latency</td>
<td style="color:#fecaca">Brief staleness</td>
</tr>
<tr v-click>
<td style="color:#bae6fd; font-weight:700">Early refresh</td>
<td style="color:#a7f3d0">Proactive freshness</td>
<td style="color:#fecaca">Extra speculative queries</td>
</tr>
<tr v-click>
<td style="color:#c7d2fe; font-weight:700">TTL jitter</td>
<td style="color:#a7f3d0">Eliminates sync spikes</td>
<td style="color:#fecaca">Doesn’t fix single hot keys</td>
</tr>
<tr v-click>
<td style="color:#a7f3d0; font-weight:700">Background refresh</td>
<td style="color:#a7f3d0">Near-100% cache hits</td>
<td style="color:#fecaca">Requires key pre-selection</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

جدول مقایسه را ردیف‌به‌ردیف باز کنید. قفل به‌ازای کلید حفاظت بین‌پروسسی می‌دهد ولی پیچیدگی انتظار قفل دارد. ⁨Coalescing⁩ ترافیک داخل پروسس را جمع می‌کند ولی مرزش نودمحلی است. ⁨SWR⁩ تأخیر را فوری پایین نگه می‌دارد با کمی کهنگی. Early Refresh تازگی پیش‌دستانه می‌آورد با کوئری‌های حدسی. ⁨Jitter⁩ اسپایک هم‌زمان چندکلیدی را حذف می‌کند ولی کلید داغِ واحد را درمان نمی‌کند. Background Refresh نزدیک به صددرصد ⁨Hit⁩ می‌سازد اگر کلیدها از قبل انتخاب شده باشند.

پیام نهایی: در پروداکشن معمولاً دو یا سه لایه را ترکیب می‌کنید تا نقاط کور همدیگر را بپوشانند—مثلاً ⁨Coalescing⁩ به‌علاوه‌ی ⁨SWR⁩ به‌علاوه‌ی ⁨Jitter⁩.

</div>
-->

---
layout: default
class: sc
section: Practices
---

<div class="sc-kicker">Production Practices</div>

# Robustness & Negative Caching

<div class="sc-lead">Small implementation details decide whether a mitigation actually holds under load.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.6rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">After lock</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Recheck cache</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Another waiter may have filled the value while you waited for the lock.</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.52rem">Everywhere</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Tight timeouts</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Lock acquire · waiter · DB query · background task — none unbounded.</div>
</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.6rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.52rem">Missing keys</div>
<div style="font-size: 0.86rem; color:#fecaca; font-weight:700; margin-top: 0.35rem">Negative caching</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Cache “Not Found” briefly — e.g. <span class="sc-mono">product:999</span> — so absences don’t stampede either.</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:600">Keep negative TTLs short — wrong “not found” must expire quickly</div>
</div>
<!--
<div dir="rtl" lang="fa">

جزئیات پیاده‌سازی در پروداکشن مهم‌تر از اسم الگو هستند. بعد از گرفتن قفل حتماً دوباره ⁨Cache⁩ را بخوانید؛ ممکن است در همان انتظار، کس دیگری مقدار را نوشته باشد و شما دارید کار تکراری می‌کنید.

تایم‌اوت سخت برای همه چیز: گرفتن قفل، انتظار فراخواننده، کوئری پایگاه، و کار پس‌زمینه. هیچ مسیری نباید بی‌کران بماند.

⁨Negative Caching⁩ یعنی نبودن را هم کوتاه‌مدت ⁨Cache⁩ کنید—مثلاً ⁨product:999⁩ که وجود ندارد. بدون آن، درخواست‌های مکرر برای کلید ناموجود همان طوفان را روی پایگاه می‌سازند. ⁨TTL⁩ منفی را کوتاه نگه دارید تا «پیدا نشد» غلط سریع منقضی شود.

</div>
-->

---
layout: default
class: sc
section: Protect Deps
---

<div class="sc-kicker">Production Practices</div>

# Protecting Downstream Dependencies

<div class="sc-lead">When stampedes still leak through, the database and other deps need hard ceilings.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.6rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Saturation controls</div>
<div class="sc-list cons mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Circuit breakers on rebuild path</div>
<div class="item">Connection pool ceilings</div>
<div class="item">Per-key rebuild rate limits</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.75rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Graceful degradation</div>
<div class="sc-list pros mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Serve static / last-known data</div>
<div class="item">Degrade noncritical features</div>
<div class="item">Fail fast instead of unbounded wait</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="25" width="140" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="57" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">App</text>
<path d="M190 52 H250" stroke="#fb7185" stroke-width="2" />
<polygon points="250,47 262,52 250,57" fill="#fb7185" />
<rect x="270" y="25" width="160" height="55" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="350" y="48" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Circuit / limit</text>
<text x="350" y="66" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">rebuild gate</text>
<path d="M440 52 H500" stroke="#f4c14a" stroke-width="2" />
<polygon points="500,47 512,52 500,57" fill="#f4c14a" />
<rect x="520" y="25" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="590" y="57" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Database</text>
<path d="M350 90 H350 90" />
<path d="M350 80 V95 H750" stroke="#34d399" stroke-width="1.8" stroke-dasharray="5 3" />
<rect x="760" y="70" width="120" height="32" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="820" y="91" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Fallback</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

حتی با دفاع خوب، گاهی طوفان نشت می‌کند. پس وابستگی پایین‌دست باید سقف سخت داشته باشد: ⁨Circuit Breaker⁩ روی مسیر بازسازی، سقف استخر اتصال، و محدودیت نرخ بازسازی به‌ازای کلید.

روی اسلاید مسیر را ببینید: اپلیکیشن از یک دروازه‌ی ⁨Circuit / Limit⁩ رد می‌شود و فقط بعد به پایگاه می‌رسد؛ اگر اشباع شد، به‌جای انتظار بی‌کران به ⁨Fallback⁩ می‌روید—داده ایستا یا آخرین مقدار شناخته‌شده، ساده‌سازی قابلیت‌های غیرحیاتی، و شکست سریع. هدف این است که ⁨Stampede⁩ پایگاه را کامل نبلعد.

</div>
-->

---
layout: default
class: sc
section: Monitoring
---

<div class="sc-kicker">Observability</div>

# Monitoring, Detection, and Alerting

<div class="sc-lead">A healthy <b>global</b> hit rate can hide a catastrophic hot-key failure.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Misleading</div>
<div style="font-size: 0.9rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">95% global hit rate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">One hot key at 0% can still melt the database.</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.52rem">Granular</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700; margin-top: 0.3rem">Slice by key pattern</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Hit rate, misses, and rebuilds where traffic concentrates.</div>
</div>
</div>

<div v-click class="sc-chips mt-2" style="gap: 0.3rem; flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.6rem">Hit rate by key pattern</span>
<span class="sc-chip" style="font-size: 0.6rem">Misses per key</span>
<span class="sc-chip" style="font-size: 0.6rem">DB QPS spikes</span>
<span class="sc-chip" style="font-size: 0.6rem">Rebuild duration</span>
<span class="sc-chip" style="font-size: 0.6rem">Lock wait time</span>
<span class="sc-chip" style="font-size: 0.6rem">Active single-flight rebuilds</span>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Alert early</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Sudden miss spikes on hot patterns · rebuild latency rising · lock waits climbing · DB QPS for cached keys surging</div>
</div>
<!--
<div dir="rtl" lang="fa">

چرا ⁨Hit Rate⁩ سراسری گمراه‌کننده است: ممکن است نودوپنج درصد سراسری سالم به نظر برسد، در حالی که یک کلید داغ روی صفر درصد ⁨Hit⁩ است و پایگاه را ذوب می‌کند. باید برش‌های دانه‌درشت‌تر ببینید—به‌ویژه الگوی کلید.

متریک‌های کلیدی را با کلیک نشان دهید: ⁨Hit Rate⁩ بر اساس الگوی کلید، ⁨Miss⁩ به‌ازای کلید، اسپایک ⁨QPS⁩ پایگاه، مدت بازسازی، زمان انتظار قفل، و تعداد بازسازی‌های فعال ⁨Single-Flight⁩.

هشدارهای زودهنگام: جهش ناگهانی ⁨Miss⁩ روی الگوهای داغ، بالا رفتن تأخیر بازسازی، رشد انتظار قفل، و افزایش ⁨QPS⁩ پایگاه برای کلیدهایی که باید از ⁨Cache⁩ سرو شوند. هدف تشخیص قبل از خاموشی کامل است.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Blueprint</div>

# Summary & Architecture Blueprint

<div class="sc-lead" style="font-size: 0.95rem">Stampede = duplicate rebuild work. Defense = concurrency control + latency shields + smooth expiry + telemetry.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:700">Concurrency control</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Coalescing and/or per-key locking — one rebuild, many waiters</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Latency shield</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">SWR / early refresh — users rarely wait on the rebuild path</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">Expiration smoothing</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">TTL jitter + selective background pre-warming</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Granular telemetry</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Key-pattern metrics and early stampede alerts</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.08s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700">Treat the cache as a fragile performance booster — not an unbreakable shield.</div>
</div>

<div style="margin-top: 0.45rem; font-size: 0.62rem; color:#6d829b; text-align: center">Source: Cache Stampede (Thundering Herd) chapter</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨Stampede⁩ یعنی کار بازسازی تکراری. نقشه‌ی دفاعی چهار لایه دارد: کنترل هم‌زمانی با ⁨Coalescing⁩ یا قفل به‌ازای کلید؛ سپر تأخیر با ⁨SWR⁩ یا بازسازی زودهنگام؛ صاف‌کردن انقضا با ⁨Jitter⁩ و گرم‌کردن انتخابی؛ و تلمتری دانه‌درشت با هشدار زودهنگام.

پیام پایانی را پررنگ بگویید: ⁨Cache⁩ یک تقویت‌کننده‌ی شکننده‌ی کارایی است، نه سپری نشکن. وقتی ⁨Miss⁩ روی کلید داغ رخ می‌دهد، سیستم باید طوری طراحی شده باشد که پایگاه را نبلعد. منبع این جلسه فصل ⁨Cache Stampede (Thundering Herd)⁩ است. ممنون که همراه بودید.

</div>
-->
