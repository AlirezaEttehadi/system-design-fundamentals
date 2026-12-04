---
theme: default
title: Cache Eviction Policies
info: |
  Cache Eviction Policies — System Design Fundamentals, Session 46.
  A Persian-narrated educational video covering why bounded caches must
  evict, eviction vs expiration, LRU, LFU, FIFO, Random, MRU, TTL-based
  expiration, Redis-style volatile/allkeys/noeviction choices, object size,
  cache pollution, admission control, and how to measure and choose a policy.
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
duration: 12min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Cache Eviction Policies
  ogDescription: How bounded caches decide what stays and what leaves
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 46</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Cache<br><span style="color:#99f6e4">Eviction Policies</span></h1>
<div class="mt-3 text-base muted leading-snug">How bounded caches decide what stays and what leaves</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">LRU</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">LFU</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">FIFO</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Random</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(244,193,74,0.45); color: #fde68a">TTL</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Admission</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="70" width="400" height="120" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="240" y="105" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Bounded Cache</text>
<rect x="70" y="125" width="70" height="42" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<text x="105" y="152" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">A</text>
<rect x="155" y="125" width="70" height="42" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<text x="190" y="152" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">B</text>
<rect x="240" y="125" width="70" height="42" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
<text x="275" y="152" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">C</text>
<rect x="325" y="125" width="70" height="42" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-dasharray="4 3" />
<text x="360" y="152" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">?</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M360 55 V70" stroke="#fb7185" stroke-width="2.2" />
<polygon points="355,70 360,80 365,70" fill="#fb7185" />
<text x="360" y="42" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">new entry D</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="60" y="220" width="360" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="250" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Full cache → who leaves so D can enter?</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این اسلاید مقدمه فصل است. بگویید وقتی درباره ⁨Cache⁩ حرف می‌زنیم، فقط گذاشتن داده داخل ⁨Cache⁩ مهم نیست؛ لحظه‌ای که ⁨Cache⁩ پر می‌شود، تصمیم‌گیری درباره اینکه چه چیزی باید حذف شود، مستقیماً روی ⁨latency⁩، ⁨hit ratio⁩ و فشار روی ⁨backend⁩ اثر می‌گذارد. این فصل دقیقاً درباره همین تصمیم است.

</div>
-->

---
layout: default
class: sc
section: Why Eviction
---

<div class="sc-kicker">Why Eviction Exists</div>

# Bounded Memory Forces a Choice

<div class="sc-lead">Every cache fills up. When a new item arrives, the system must <b>reject</b> it or <b>replace</b> something already stored.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Two options</div>
<div class="sc-list cons mt-2" style="font-size: 0.84rem; gap: 0.35rem">
<div class="item">Reject the new item</div>
<div class="item">Remove an existing item and admit the new one</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#a7f3d0">Most systems choose</div>
<div style="font-size: 0.9rem; color:#d5e0ee; margin-top: 0.55rem; line-height: 1.4">Replacement, not rejection.<br><span style="color:#99f6e4; font-weight:700">Core question:</span> which entry should leave?</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
<g class="sc-in" style="--d:.06s">
<rect x="10" y="28" width="180" height="54" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="100" y="60" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Cache full</text>
<path d="M200 55 H235" stroke="#93a6bd" stroke-width="2" />
<polygon points="235,50 247,55 235,60" fill="#93a6bd" />
<rect x="255" y="28" width="180" height="54" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="345" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">New entry arrives</text>
<path d="M445 55 H480" stroke="#93a6bd" stroke-width="2" />
<polygon points="480,50 492,55 480,60" fill="#93a6bd" />
<rect x="500" y="28" width="200" height="54" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="600" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Policy picks victim</text>
<path d="M710 55 H745" stroke="#93a6bd" stroke-width="2" />
<polygon points="745,50 757,55 745,60" fill="#93a6bd" />
<rect x="765" y="28" width="145" height="54" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="837" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Store new</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

توضیح دهید که حافظه ⁨Cache⁩ محدود است، حتی اگر همه آیتم‌ها مفید باشند. بنابراین دیر یا زود به نقطه‌ای می‌رسیم که جای خالی نداریم. در این لحظه سیاست ⁨eviction⁩ تعیین می‌کند چه داده‌ای قربانی شود. تأکید کنید که هدف فقط خالی کردن فضا نیست؛ هدف این است که کم‌ارزش‌ترین داده نسبت به آینده حذف شود.

</div>
-->

---
layout: default
class: sc
section: Why It Matters
---

<div class="sc-kicker">Impact</div>

# Why the Choice Matters

<div class="sc-lead">Eviction quality shapes hit ratio, backend load, and latency — by protecting or destroying the <b>working set</b>.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.65rem">
<div v-click class="sc-card bad sc-in" style="--d:.06s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#fda4af">Lower hit ratio</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Useful entries leave too early → more misses</div>
</div>
<div v-click class="sc-card bad sc-in" style="--d:.08s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#fda4af">Higher backend traffic</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Misses bounce to the database or origin service</div>
</div>
<div v-click class="sc-card bad sc-in" style="--d:.1s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#fda4af">Higher latency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Slow path becomes the common path</div>
</div>
</div>

<div class="sc-card good mt-4" style="padding: 0.75rem 1rem; text-align: center">
<div style="font-size: 0.92rem; color:#a7f3d0; font-weight:700">Good eviction preserves the working set</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Working set = data likely to be requested again soon</div>
</div>
<!--
<div dir="rtl" lang="fa">

بگویید انتخاب سیاست ⁨eviction⁩ فقط یک جزئیات پیاده‌سازی نیست. اگر آیتم‌های مفید را زود حذف کنیم، نرخ ⁨hit⁩ پایین می‌آید، درخواست‌ها به دیتابیس یا سرویس اصلی برمی‌گردند و ⁨latency⁩ بالا می‌رود. مفهوم ⁨working set⁩ را معرفی کنید: مجموعه داده‌ای که احتمال دارد در آینده نزدیک دوباره درخواست شود.

</div>
-->

---
layout: default
class: sc
section: Eviction vs Expiration
---

<div class="sc-kicker">Concepts · Separated</div>

# Eviction vs. Expiration

<div class="sc-lead">Same outcome — entry gone — but different reasons, triggers, and goals.</div>

<table class="sc-table mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Aspect</th>
<th style="width: 36%">Expiration</th>
<th style="width: 36%">Eviction</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Why removed</td>
<td style="color:#fde68a; font-weight:600">No longer valid</td>
<td style="color:#99f6e4; font-weight:600">Memory needed</td>
</tr>
<tr>
<td style="color:#93a6bd">Trigger</td>
<td>TTL / time</td>
<td>Memory pressure</td>
</tr>
<tr>
<td style="color:#93a6bd">Main concern</td>
<td>Freshness</td>
<td>Memory management</td>
</tr>
<tr>
<td style="color:#93a6bd">Still logically correct?</td>
<td class="out">Possibly stale / invalid</td>
<td>Often still valid</td>
</tr>
</tbody>
</table>

<div class="sc-grid-3 mt-3" style="gap: 0.5rem">
<div class="sc-card gold sc-in" style="--d:.06s; padding: 0.5rem 0.7rem; text-align: center">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Expiration → freshness</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; text-align: center; border-color: rgba(94,234,212,0.35)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Eviction → limited memory</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.5rem 0.7rem; text-align: center">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">Real caches usually use both</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

اینجا تفاوت مفهومی مهم را خیلی شفاف بیان کنید. ⁨expiration⁩ یعنی داده از نظر اعتبار زمانی تمام شده. ⁨eviction⁩ یعنی داده هنوز درست است اما به خاطر کمبود حافظه حذف می‌شود. این تفکیک در مصاحبه‌ها خیلی مهم است چون خیلی‌ها ⁨TTL⁩ را با ⁨eviction⁩ یکی می‌گیرند.

</div>
-->

---
layout: default
class: sc
section: Good Policy
---

<div class="sc-kicker">Signals</div>

# What Makes a Good Policy?

<div class="sc-lead">No policy predicts the future perfectly. Each one bets on a different signal to maximize usefulness of limited memory.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title">Signals policies optimize</div>
<div class="sc-list mt-2" style="font-size: 0.86rem; gap: 0.32rem">
<div class="item">Recency</div>
<div class="item">Frequency</div>
<div class="item">Insertion order</div>
<div class="item">No history at all</div>
</div>
</div>
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title">Policy → signal</div>
<div class="sc-list mt-2" style="font-size: 0.86rem; gap: 0.32rem">
<div class="item"><span style="color:#99f6e4; font-weight:700">LRU</span> → recency</div>
<div class="item"><span style="color:#fde68a; font-weight:700">LFU</span> → frequency</div>
<div class="item"><span style="color:#bae6fd; font-weight:700">FIFO</span> → insertion order</div>
<div class="item"><span style="color:#fda4af; font-weight:700">Random</span> → no tracking</div>
</div>
</div>
</div>

<div class="sc-card good mt-3" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:600">Goal: keep the most useful data in the limited memory you have</div>
</div>
<!--
<div dir="rtl" lang="fa">

توضیح دهید که هر سیاست ⁨eviction⁩ در واقع یک حدس درباره آینده است. ما آینده را نمی‌دانیم، پس از سیگنال‌های غیرمستقیم استفاده می‌کنیم. بعضی سیاست‌ها به تازه بودن دسترسی نگاه می‌کنند، بعضی به تعداد دفعات استفاده، و بعضی تقریباً هیچ سیگنالی را دنبال نمی‌کنند.

</div>
-->

---
layout: default
class: sc
section: LRU
---

<div class="sc-kicker">LRU · Least Recently Used</div>

# Evict What Has Been Idle Longest

<div class="sc-lead">Assumption: recent data is likely to be reused soon — a strong default for many read-heavy workloads.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.06s">
<text x="40" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="600">Least recent</text>
<text x="760" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="600">Most recent</text>
<path d="M40 55 H880" stroke="#2a3f5c" stroke-width="3" />
<circle cx="120" cy="55" r="28" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" />
<text x="120" y="60" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">B</text>
<circle cx="360" cy="55" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
<text x="360" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">A</text>
<circle cx="600" cy="55" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
<text x="600" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">C</text>
<text x="800" y="60" fill="#fde68a" style="font-size: 14px" font-weight="700">→ insert D</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="180" y="100" width="560" height="36" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="123" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Insert D → evict B (least recently used)</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Typical implementation: <span style="color:#99f6e4; font-weight:700">hash map + doubly linked list</span></div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Practical systems often use <span style="color:#fde68a; font-weight:700">approximations</span></div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨LRU⁩ را با شهود ساده توضیح دهید: چیزی که مدت بیشتری استفاده نشده، احتمالاً کم‌ارزش‌تر است. به ⁨temporal locality⁩ اشاره کنید. سپس خیلی کوتاه ساختار کلاسیک پیاده‌سازی یعنی ⁨hash map⁩ به‌همراه ⁨doubly linked list⁩ را بگویید و ذکر کنید که در سیستم‌های واقعی معمولاً ⁨approximation⁩ هم دیده می‌شود.

</div>
-->

---
layout: default
class: sc
section: LRU Fits
---

<div class="sc-kicker">LRU · Strengths</div>

# Where LRU Works Well

<div class="sc-lead">Great when workloads have <b>temporal locality</b> — recent access predicts near-future reuse.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.65rem">
<div v-click class="sc-card sc-in" style="--d:.06s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#99f6e4">Popular product page</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Same SKU hit many times in a short window</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#99f6e4">Hot API response</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Repeated reads of a config or feed payload</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 0.9rem">
<div class="sc-card-title" style="color:#99f6e4">Burst reuse</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Repeated reads in a short time window</div>
</div>
</div>

<div class="sc-card good mt-4" style="padding: 0.7rem 1rem; text-align: center">
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700">Every hit refreshes the item’s survival chance</div>
</div>
<!--
<div dir="rtl" lang="fa">

بگویید اگر داده‌ای که همین حالا درخواست شده احتمالاً چند لحظه بعد دوباره درخواست شود، ⁨LRU⁩ معمولاً عملکرد خوبی دارد. مثال محصول پربازدید یا ⁨endpoint⁩ داغ را بزنید. مفهوم این را جا بیندازید که هر ⁨hit⁩ آیتم را دوباره «جوان» می‌کند.

</div>
-->

---
layout: default
class: sc
section: Scan Pollution
---

<div class="sc-kicker">LRU · Weakness</div>

# LRU Can Be Polluted by One-Time Scans

<div class="sc-lead">Sequential scans insert many never-reused items — and those items look “recent” just because they were touched.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">What goes wrong</div>
<div class="sc-list cons mt-2" style="font-size: 0.82rem; gap: 0.3rem">
<div class="item">One-time keys become “recent”</div>
<div class="item">Valuable hot entries get pushed out</div>
<div class="item">Hit ratio drops after the scan</div>
</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<svg viewBox="0 0 360 150" class="sc-svg">
<rect x="20" y="20" width="70" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="55" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">hot</text>
<rect x="110" y="20" width="70" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="145" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">hot</text>
<rect x="200" y="20" width="70" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="235" y="45" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">scan₁</text>
<rect x="270" y="20" width="70" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="305" y="45" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">scan₂</text>
<path d="M55 70 V95" stroke="#fb7185" stroke-width="2" />
<path d="M145 70 V95" stroke="#fb7185" stroke-width="2" />
<text x="180" y="115" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">scan keys push hot keys out</text>
<text x="180" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cache pollution</text>
</svg>
</div>
</div>

<div class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:600">Scan-resistant variants often require a second hit before treating data as hot</div>
</div>
<!--
<div dir="rtl" lang="fa">

این یکی از مهم‌ترین ضعف‌های ⁨LRU⁩ است. توضیح دهید که اگر یک ⁨job⁩ پس‌زمینه میلیون‌ها رکورد یکتا را یک بار بخواند، ⁨LRU⁩ آن‌ها را فقط به‌خاطر جدید بودن ارزشمند فرض می‌کند. در نتیجه داده‌های واقعاً داغ بیرون می‌افتند. این همان ⁨cache pollution⁩ است. در پایان اشاره کنید که برخی طراحی‌ها برای مقابله با این مشکل، ⁨admission⁩ یا ⁨windowing⁩ دارند.

</div>
-->

---
layout: default
class: sc
section: LFU
---

<div class="sc-kicker">LFU · Least Frequently Used</div>

# Evict the Entry with the Fewest Accesses

<div class="sc-lead">Assumption: repeatedly used items are more valuable. Better at protecting stable hot keys. Tie-breaker is often recency.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title">Mini example</div>
<div class="sc-list mt-2" style="font-size: 0.88rem; gap: 0.35rem">
<div class="item"><span style="color:#99f6e4; font-weight:700">A</span> · 100 hits</div>
<div class="item"><span style="color:#99f6e4; font-weight:700">B</span> · 50 hits</div>
<div class="item"><span style="color:#fda4af; font-weight:700">C</span> · 2 hits</div>
</div>
<div class="sc-card bad mt-3" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Insert D → evict C</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="color:#a7f3d0">Why it helps</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.45">One-time keys stay low-frequency.<br><br>Stable popular keys keep high counts and survive under pressure.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨LFU⁩ را در مقابل ⁨LRU⁩ معرفی کنید. اینجا دیگر تازگی مهم‌ترین سیگنال نیست، بلکه تعداد دفعات استفاده مهم است. اگر چند کلید دائماً محبوب باشند، ⁨LFU⁩ بهتر از ⁨LRU⁩ می‌تواند از آن‌ها محافظت کند.

</div>
-->

---
layout: default
class: sc
section: LFU Trade-offs
---

<div class="sc-kicker">LFU · Trade-offs</div>

# Strength Against Scans — Weakness Against Change

<div class="sc-lead">LFU resists one-time scans, but old popularity can linger too long unless the system ages counts.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="color:#a7f3d0">Strength</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Resistant to one-time scans — scanned keys rarely accumulate high frequency</div>
</div>
<div class="sc-card bad" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="color:#fda4af">Weakness</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Old popularity can linger too long after demand disappears</div>
</div>
</div>

<div class="sc-card gold mt-3" style="padding: 0.65rem 0.9rem">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700; margin-bottom: 0.35rem">Real systems often add</div>
<div class="sc-chips" style="justify-content: flex-start">
<span class="sc-chip gold" style="font-size: 0.75rem">Aging</span>
<span class="sc-chip gold" style="font-size: 0.75rem">Decay</span>
<span class="sc-chip gold" style="font-size: 0.75rem">Approximate counters</span>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#d5e0ee">Yesterday’s viral item may remain cached long after demand is gone</div>
</div>
<!--
<div dir="rtl" lang="fa">

توضیح دهید که ⁨LFU⁩ مشکل ⁨scan⁩ را بهتر مدیریت می‌کند چون داده‌های اسکن‌شده فرکانس پایینی دارند. اما مشکل تازه‌ای می‌سازد: محبوبیت قدیمی ممکن است بیش از حد اثرگذار بماند. بنابراین ⁨decay⁩ یا ⁨aging⁩ لازم است تا دسترسی‌های قدیمی به مرور کم‌اثر شوند.

</div>
-->

---
layout: default
class: sc
section: LRU vs LFU
---

<div class="sc-kicker">Compare</div>

# LRU vs. LFU

<div class="sc-lead">Same goal — different bets about what “valuable” means.</div>

<table class="sc-table mt-2" style="font-size: 0.76rem">
<thead>
<tr>
<th style="width: 28%">Dimension</th>
<th style="width: 36%">LRU</th>
<th style="width: 36%">LFU</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Main signal</td>
<td style="color:#99f6e4; font-weight:600">Time since last access</td>
<td style="color:#fde68a; font-weight:600">Number of accesses</td>
</tr>
<tr>
<td style="color:#93a6bd">Reacts to trend changes</td>
<td>Fast</td>
<td>Slower unless decayed</td>
</tr>
<tr>
<td style="color:#93a6bd">Handles one-time scans</td>
<td class="out">Worse</td>
<td class="up">Better</td>
</tr>
<tr>
<td style="color:#93a6bd">Metadata</td>
<td>Recency ordering</td>
<td>Counters + aging</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.8rem; text-align: center">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Choose recency when popularity changes quickly</div>
</div>
<div class="sc-card gold sc-in" style="--d:.08s; padding: 0.55rem 0.8rem; text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Choose frequency when hot keys are stable</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در این اسلاید جمع‌بندی مقایسه‌ای انجام دهید. بگویید اگر الگوی محبوبیت سریع عوض می‌شود، ⁨recency⁩ سیگنال بهتری است. اگر یک مجموعه کوچک از کلیدها در بازه طولانی همیشه داغ هستند، ⁨frequency⁩ بهتر عمل می‌کند. همچنین اشاره کنید که سیستم‌های مدرن معمولاً ترکیبی‌اند، نه کاملاً خالص.

</div>
-->

---
layout: default
class: sc
section: FIFO Random
---

<div class="sc-kicker">Simpler Policies</div>

# Simpler Policies: FIFO and Random

<div class="sc-lead">Simplicity is the main advantage — hit ratio is often weaker than smarter policies.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.8rem 0.95rem">
<div class="sc-card-title" style="color:#bae6fd">FIFO</div>
<div class="sc-list mt-2" style="font-size: 0.84rem; gap: 0.3rem">
<div class="item">Evict oldest inserted item</div>
<div class="item">Reads do not change order</div>
<div class="item">Very simple, but ignores usage</div>
</div>
</div>
<div class="sc-card" style="padding: 0.8rem 0.95rem">
<div class="sc-card-title" style="color:#fda4af">Random</div>
<div class="sc-list mt-2" style="font-size: 0.84rem; gap: 0.3rem">
<div class="item">Evict any item at random</div>
<div class="item">Almost zero bookkeeping</div>
<div class="item">Useful baseline for benchmarking</div>
</div>
</div>
</div>

<div class="sc-card mt-3" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#d5e0ee">Cheap to implement — rarely the best hit-ratio choice for production traffic</div>
</div>
<!--
<div dir="rtl" lang="fa">

توضیح دهید که ⁨FIFO⁩ فقط ترتیب ورود را می‌بیند، نه میزان استفاده را. بنابراین ممکن است یک آیتم بسیار مفید صرفاً چون قدیمی است حذف شود. درباره ⁨Random⁩ هم بگویید شاید بد به نظر برسد، اما هزینه نگهداری تقریباً ندارد و ⁨baseline⁩ خوبی برای مقایسه است.

</div>
-->

---
layout: default
class: sc
section: MRU
---

<div class="sc-kicker">MRU · Special Case</div>

# MRU and Narrow Special Cases

<div class="sc-lead"><b>MRU</b> = Most Recently Used — evict the item touched most recently. Usually a bad default.</div>

<div class="sc-grid-2 mt-3" style="gap: 0.7rem">
<div class="sc-card bad" style="padding: 0.85rem 0.95rem">
<div class="sc-card-title" style="color:#fda4af">Usually wrong for web/API</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Hot keys are the ones you just touched — throwing them out fights temporal locality.</div>
</div>
<div class="sc-card gold" style="padding: 0.85rem 0.95rem">
<div class="sc-card-title" style="color:#fde68a">Narrow fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Can help only in sequential-loop patterns where the newest read is least likely to be reused.</div>
</div>
</div>

<div class="sc-card mt-3" style="padding: 0.6rem 0.95rem; text-align: center">
<div style="font-size: 0.86rem; color:#d5e0ee">“If the newest read is least likely to be reused, MRU may fit”</div>
</div>
<!--
<div dir="rtl" lang="fa">

بگویید ⁨MRU⁩ عمداً خلاف شهود رایج است و در اکثر ⁨workload⁩های وب مناسب نیست. فقط در سناریوهای خاص، مثل پردازش ترتیبی روی یک مجموعه بزرگ که تازه‌ترین آیتم احتمال ⁨reuse⁩ کمی دارد، ممکن است مفید باشد. هدف این اسلاید بیشتر آشنایی است، نه توصیه عملی.

</div>
-->

---
layout: default
class: sc
section: TTL
---

<div class="sc-kicker">TTL · Freshness Tool</div>

# TTL-Based Expiration

<div class="sc-lead">TTL removes entries by age. Good for freshness — <b>not sufficient</b> for memory pressure alone.</div>

<div class="sc-list mt-3" style="font-size: 0.92rem; gap: 0.45rem">
<div v-click class="item">TTL removes entries by age</div>
<div v-click class="item">Good for freshness</div>
<div v-click class="item">Not sufficient for memory pressure</div>
</div>

<div class="sc-card bad mt-3" style="padding: 0.6rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color:#fecaca; font-weight:700">If the cache fills before TTL ends, another policy is still needed</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.75rem">
<div style="font-size: 0.78rem; color:#d5e0ee">Expired keys may be removed lazily or by background cleanup</div>
</div>
<div class="sc-card gold sc-in" style="--d:.1s; padding: 0.5rem 0.75rem">
<div style="font-size: 0.78rem; color:#fde68a">Add TTL jitter to avoid synchronized expiration waves</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تأکید کنید که ⁨TTL⁩ بیشتر ابزار ⁨freshness⁩ است تا ⁨memory management⁩. اگر ⁨Cache⁩ قبل از پایان ⁨TTL⁩ پر شود، هنوز به سیاست ⁨eviction⁩ نیاز داریم. همچنین درباره ⁨expiration storm⁩ یا هم‌زمان منقضی شدن تعداد زیادی کلید توضیح دهید و بگویید ⁨jitter⁩ کمک می‌کند بار ⁨refresh⁩ روی ⁨backend⁩ پخش شود.

</div>
-->

---
layout: default
class: sc
section: Volatile Policies
---

<div class="sc-kicker">Redis-Style Choices</div>

# Which Keys Are Allowed to Be Evicted?

<div class="sc-lead">Separate “how we pick a victim” from “which keys are eligible.”</div>

<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 24%">Policy family</th>
<th style="width: 34%">Eligible keys</th>
<th style="width: 42%">Selection idea</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">allkeys-*</td>
<td>Any key</td>
<td>LRU / LFU / Random</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">volatile-*</td>
<td>Only keys with TTL</td>
<td>LRU / LFU / Random / shortest TTL</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">noeviction</td>
<td>None</td>
<td class="out">Reject writes when full</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.8rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Volatile policies protect non-TTL data</div>
</div>
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.55rem 0.8rem">
<div style="font-size: 0.8rem; color:#fecaca">Risk: if no TTL keys remain, writes can fail</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در این اسلاید توضیح دهید که بعضی سیستم‌ها بین «چگونه انتخاب کنیم» و «از بین کدام کلیدها انتخاب کنیم» تفکیک قائل می‌شوند. سیاست‌های ⁨volatile⁩ فقط سراغ کلیدهایی می‌روند که ⁨TTL⁩ دارند. این برای حفاظت از داده‌های خاص مفید است، اما اگر همه حافظه با داده‌های غیرقابل‌⁨evict⁩ پر شود، نوشتن جدید ممکن است ⁨fail⁩ شود. ⁨Redis⁩ این خانواده‌ها را در تنظیمات ⁨maxmemory-policy⁩ نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Beyond Policy
---

<div class="sc-kicker">Size · Pollution · Admission</div>

# Beyond the Policy Itself

<div class="sc-lead">The eviction rule is only one lever. Object size, pollution, and admission often matter as much.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#bae6fd">1 · Object size</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">A 100 MB object and a 1 KB object are not equal.<br><br>Limit caches by <b>memory</b>, not item count.</div>
</div>
<div class="sc-card bad" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#fda4af">2 · Cache pollution</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Low-value unique data can evict high-value hot data — especially under scans and one-off exports.</div>
</div>
<div class="sc-card good" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#a7f3d0">3 · Admission control</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Not every miss should enter the cache.<br><br>Skip one-time exports, scans, backfills.<br><br><span style="color:#99f6e4; font-weight:700">TinyLFU-style</span> admission prefers items likely to be reused — as in libraries like Caffeine.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این اسلاید خیلی مهم است چون نشان می‌دهد تصمیم درست فقط انتخاب ⁨LRU⁩ یا ⁨LFU⁩ نیست. اندازه آبجکت‌ها مهم است، چون یک آبجکت بزرگ می‌تواند به اندازه هزاران آبجکت کوچک جا بگیرد. بعد ⁨cache pollution⁩ را دوباره جمع‌بندی کنید و ⁨admission control⁩ را به‌عنوان دفاع اصلی معرفی کنید: هر ⁨miss⁩ لزوماً نباید ⁨cache⁩ شود. مثال مفهومی: رویکردهایی مثل ⁨TinyLFU⁩ در کتابخانه‌هایی مثل ⁨Caffeine⁩.

</div>
-->

---
layout: default
class: sc
section: Measure Choose
---

<div class="sc-kicker">Decision Framework</div>

# Measure Before You Declare Victory

<div class="sc-lead">There is no universally best policy — match the workload and measure on real traffic.</div>

<div class="sc-chips mt-1" style="justify-content: flex-start; flex-wrap: wrap; gap: 0.35rem">
<span class="sc-chip teal" style="font-size: 0.7rem">Hit ratio</span>
<span class="sc-chip" style="font-size: 0.7rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Eviction rate</span>
<span class="sc-chip gold" style="font-size: 0.7rem">Memory usage</span>
<span class="sc-chip bad" style="font-size: 0.7rem">Backend request rate</span>
<span class="sc-chip" style="font-size: 0.7rem; border-color: rgba(244,193,74,0.45); color:#fde68a">Latency</span>
<span class="sc-chip good" style="font-size: 0.7rem">Expired entry rate</span>
</div>

<table class="sc-table mt-2" style="font-size: 0.68rem">
<thead>
<tr>
<th style="width: 48%">Workload</th>
<th style="width: 52%">Good starting point</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">General web/API reads</td>
<td style="color:#99f6e4; font-weight:600">LRU</td>
</tr>
<tr>
<td style="color:#93a6bd">Stable hot keys</td>
<td style="color:#fde68a; font-weight:600">LFU</td>
</tr>
<tr>
<td style="color:#93a6bd">Strict freshness</td>
<td>TTL + LRU/LFU</td>
</tr>
<tr>
<td style="color:#93a6bd">Large one-time scans</td>
<td>Scan-resistant LRU or admission control</td>
</tr>
<tr>
<td style="color:#93a6bd">Very low tracking budget</td>
<td>FIFO or Random</td>
</tr>
</tbody>
</table>

<div class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">No universally best policy — match policy to workload and measure on real traffic</div>
</div>
<!--
<div dir="rtl" lang="fa">

این اسلاید پایانی است. بگویید هیچ سیاستی ذاتاً بهترین نیست. معیار موفقیت، رفتار روی ⁨workload⁩ واقعی است. ⁨hit ratio⁩، ⁨eviction rate⁩، ⁨memory pressure⁩ و ⁨backend load⁩ را با هم ببینید. اگر لازم بود، اشاره کنید که مشکل گاهی نه الگوریتم ⁨eviction⁩ بلکه کوچک بودن ⁨cache⁩، ⁨TTL⁩ نامناسب، یا ⁨cache⁩ کردن داده‌های کم‌ارزش است. ممنون که همراه بودید.

</div>
-->
