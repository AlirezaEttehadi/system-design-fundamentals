---
theme: default
title: Content Delivery Network (CDN)
info: |
  Content Delivery Network (CDN) — System Design Fundamentals, Session 48.
  A Persian-narrated educational video covering edge vs origin, cache hit/miss
  flows, content suitability, HTTP caching headers, validation, purge vs
  versioned URLs, DNS/Anycast routing, pull vs push CDNs, origin shielding,
  stampede defenses, cache keys, API edge caching, byte-range media delivery,
  reliability/WAF/DDoS, monitoring, and provider selection.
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
  ogTitle: Content Delivery Network (CDN)
  ogDescription: Globally distributed edge caching for low-latency delivery
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 48</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">Content Delivery<br><span style="color:#99f6e4">Network (CDN)</span></h1>
<div class="mt-3 text-base muted leading-snug">Globally distributed edge caching for low-latency delivery</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Edge & Origin</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">HTTP Caching Headers</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Routing</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(244,193,74,0.45); color: #fde68a">Origin Shield</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Cache Keys</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<circle cx="240" cy="150" r="28" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.8" />
<text x="240" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">Origin</text>
<text x="240" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">US-East</text>
</g>
<g class="sc-in" style="--d:.16s">
<circle cx="90" cy="70" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="90" y="74" text-anchor="middle" fill="#99f6e4" style="font-size: 10px" font-weight="700">London</text>
<circle cx="390" cy="70" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="390" y="74" text-anchor="middle" fill="#99f6e4" style="font-size: 10px" font-weight="700">Tokyo</text>
<circle cx="90" cy="230" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="90" y="234" text-anchor="middle" fill="#99f6e4" style="font-size: 10px" font-weight="700">Mumbai</text>
<circle cx="390" cy="230" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="390" y="234" text-anchor="middle" fill="#99f6e4" style="font-size: 9px" font-weight="700">São Paulo</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M110 85 L215 135" stroke="#5eead4" stroke-width="1.4" stroke-dasharray="4 3" opacity="0.7" />
<path d="M370 85 L265 135" stroke="#5eead4" stroke-width="1.4" stroke-dasharray="4 3" opacity="0.7" />
<path d="M110 215 L215 165" stroke="#5eead4" stroke-width="1.4" stroke-dasharray="4 3" opacity="0.7" />
<path d="M370 215 L265 165" stroke="#5eead4" stroke-width="1.4" stroke-dasharray="4 3" opacity="0.7" />
</g>
<g class="sc-in" style="--d:.32s">
<circle cx="50" cy="40" r="8" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc" />
<circle cx="430" cy="40" r="8" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc" />
<circle cx="50" cy="260" r="8" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc" />
<circle cx="430" cy="260" r="8" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc" />
<path d="M58 44 L72 55" stroke="#7dd3fc" stroke-width="1.3" />
<path d="M422 44 L408 55" stroke="#7dd3fc" stroke-width="1.3" />
<path d="M58 256 L72 245" stroke="#7dd3fc" stroke-width="1.3" />
<path d="M422 256 L408 245" stroke="#7dd3fc" stroke-width="1.3" />
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

معرفی مبحث شبکه توزیع محتوا (CDN). به این نکته اشاره کنید که فاصله فیزیکی نور و سیگنال الکتریکی در فیبر نوری یک محدودیت فیزیکی است و نمی‌توان فاصله نیویورک تا توکیو را نادیده گرفت. سی‌دی‌ان با توزیع سرورها در لبه شبکه (Edge) محتوا را به کاربر نزدیک می‌کند و علاوه بر کاهش تأخیر، بار سرور اصلی (Origin) را به حداقل می‌رساند.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">The Distance Problem</div>

# Why Do We Need a CDN?

<div class="sc-lead">Origin in US-East — distance becomes latency for global users.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#bae6fd">Scenario: Origin in Virginia</div>
<div class="sc-list mt-2" style="font-size: 0.8rem; gap: 0.3rem">
<div class="item"><span style="color:#a7f3d0; font-weight:700">New York</span> → ~10ms RTT</div>
<div class="item"><span style="color:#fda4af; font-weight:700">Mumbai / Tokyo</span> → ~200–300ms RTT</div>
</div>
</div>
<div class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">Repetitive Origin Workload</div>
<div class="sc-list mt-2" style="font-size: 0.8rem; gap: 0.3rem">
<div class="item">Millions download identical static assets</div>
<div class="item">Wastes origin CPU, memory, bandwidth</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="25" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Global Users</text>
<text x="140" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">identical assets</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M250 60 H340" stroke="#5eead4" stroke-width="2.2" />
<polygon points="340,55 352,60 340,65" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.18s">
<rect x="360" y="25" width="220" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="470" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Edge PoPs</text>
<text x="470" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cache near users</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M590 60 H680" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="680,55 692,60 680,65" fill="#f4c14a" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="700" y="25" width="180" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Less Origin Load</text>
<text x="790" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">serve locally</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

با مقایسه تأخیر زمانی کاربر نزدیک (نیویورک) و کاربر دور (بمبئی یا توکیو) نسبت به سرور مبدا ویرجینیا شروع کنید. نشان دهید که بدون CDN، سرور اصلی باید میلیون‌ها بار همان فایل‌های تکراری و سنگین را پردازش و ارسال کند که هم پهنای باند گران‌قیمتی مصرف می‌کند و هم سرور را زیر بار غیرضروری می‌برد.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Edge vs Origin</div>

# Edge Locations (PoPs) and the Origin

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.08rem 0.45rem">Edge / PoPs</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Data centers close to end-users worldwide</div>
<div class="item">Serve cached responses, terminate TLS</div>
</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.08rem 0.45rem">Origin</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Authoritative source of truth</div>
<div class="item">Handles misses, writes, uncacheable traffic</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-2">
<g class="sc-in" style="--d:.06s">
<text x="80" y="18" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">Users</text>
<circle cx="40" cy="45" r="14" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
<circle cx="80" cy="45" r="14" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
<circle cx="120" cy="45" r="14" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
</g>
<g class="sc-in" style="--d:.12s">
<path d="M80 62 V78" stroke="#5eead4" stroke-width="1.8" />
<polygon points="75,78 80,88 85,78" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="30" y="92" width="860" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="160" y="121" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">London</text>
<text x="340" y="121" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Tokyo</text>
<text x="520" y="121" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Mumbai</text>
<text x="700" y="121" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">São Paulo</text>
<text x="820" y="121" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">…</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M460 140 V155" stroke="#f4c14a" stroke-width="1.8" />
<polygon points="455,155 460,165 465,155" fill="#f4c14a" />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="310" y="168" width="300" height="24" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Origin · US-East · source of truth</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ساختار اساسی CDN را معرفی کنید: مفهوم PoP یا Points of Presence که سرورهای لبه (Edge) در نقاط مختلف دنیا هستند. تفاوت شفاف بین Edge (کش نزدیک کاربر) و Origin (سرور اصلی یا باکت آبجکت استور که منبع حقیقت است) را شرح دهید و تأکید کنید Origin بیشتر وظیفه پردازش درخواست‌های داینامیک، لاگین و میس‌ها را دارد.

</div>
-->

---
layout: default
class: sc
section: Hit vs Miss
---

<div class="sc-kicker">Request Lifecycle</div>

# CDN Request Flow: Hit vs. Miss

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.06rem 0.4rem">Cache Hit · Fast Path</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">1. Client GET <span class="sc-mono">/logo.png</span> → nearest edge</div>
<div class="item">2. Edge finds valid unexpired copy</div>
<div class="item">3. Returns <span class="sc-mono">200</span> from edge · <span style="color:#a7f3d0">X-Cache: HIT</span></div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.06rem 0.4rem">Cache Miss · Origin Fetch</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.22rem">
<div class="item">1. Client GET <span class="sc-mono">/hero.png</span> → nearest edge</div>
<div class="item">2. No cached copy (or expired)</div>
<div class="item">3. Edge fetches from Origin</div>
<div class="item">4. Stores copy · returns to client · <span style="color:#fde68a">X-Cache: MISS</span></div>
<div class="item">5. Later regional requests become hits</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="20" width="120" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M160 48 H220" stroke="#5eead4" stroke-width="2" />
<polygon points="220,43 232,48 220,53" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.18s">
<rect x="240" y="20" width="160" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="320" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Edge PoP</text>
<text x="320" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">HIT or MISS?</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M410 48 H490" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
<polygon points="490,43 502,48 490,53" fill="#f4c14a" />
<text x="450" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 10px">miss only</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="510" y="20" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="590" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Origin</text>
</g>
<g class="sc-in" style="--d:.3s">
<text x="760" y="52" fill="#93a6bd" style="font-size: 12px">then cache at edge</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسیر حرکت درخواست را گام به گام در دو سناریوی Hit و Miss مرور کنید. وقتی فایل در لبه کش شده، درخواست اصلاً به سرور اصلی نمی‌رسد و سریع برمی‌گردد. وقتی Miss رخ می‌دهد، سرور لبه خودش درخواست را به Origin می‌فرستد، پاسخ را در کش ذخیره می‌کند و به کاربر تحویل می‌دهد تا کاربران بعدی همان منطقه سریع پاسخ بگیرند.

</div>
-->

---
layout: default
class: sc
section: Suitability
---

<div class="sc-kicker">What Belongs at the Edge?</div>

# Content Suitability: What to Cache at Edge

<div class="sc-grid-2 mt-2" style="gap: 0.6rem">
<div class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-card-title" style="font-size: 1rem; color:#a7f3d0">Good Candidates</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item"><b>Static assets:</b> images, CSS, JS, fonts, video segments</div>
<div class="item"><b>Shared public APIs:</b> catalog, config, exchange rates</div>
<div class="item">High read frequency · shared · tolerates bounded staleness</div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-card-title" style="font-size: 1rem; color:#fda4af">Poor Candidates</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item"><b>Personalized:</b> profiles, carts, checkout, order history</div>
<div class="item"><b>Secure:</b> auth tokens, password resets, payments</div>
<div class="item">Dynamic private writes · admin panels · mutation endpoints</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفکیک مهم داده‌های مناسب و نامناسب برای سی‌دی‌ان. دارایی‌های استاتیک و پاسخ‌های پابلیک API که برای همه یکسان هستند و تحمل چند ثانیه یا دقیقه کهنگی را دارند بهترین گزینه برای لبه هستند. در مقابل، داده‌های حساس، خصوصی، سبد خرید، فرآیند پرداخت و هر آنچه با کوکی و سشن اختصاصی کاربر مرتبط است نباید در کش اشتراکی لبه ذخیره شود.

</div>
-->

---
layout: default
class: sc
section: Headers
---

<div class="sc-kicker">HTTP Caching Headers</div>

# Controlling Edge Caching via HTTP Headers

<div class="sc-lead" style="font-size: 0.95rem">Origin governs CDN behavior via <span class="sc-mono">Cache-Control</span> directives.</div>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Directive</th>
<th>Meaning for the edge</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700"><span class="sc-mono">public</span></td>
<td>Shared caches (CDNs, proxies) may store the response</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700"><span class="sc-mono">private</span></td>
<td>Single-user only — shared CDNs MUST NOT store it</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700"><span class="sc-mono">max-age=&lt;sec&gt;</span></td>
<td>Freshness lifetime for all caches (browser &amp; CDN)</td>
</tr>
<tr>
<td style="color:#bae6fd; font-weight:700"><span class="sc-mono">s-maxage=&lt;sec&gt;</span></td>
<td>Overrides <span class="sc-mono">max-age</span> for shared caches only</td>
</tr>
<tr>
<td style="color:#fecaca; font-weight:700"><span class="sc-mono">no-store</span></td>
<td>Never store any part of the request/response</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700"><span class="sc-mono">stale-while-revalidate</span></td>
<td>Serve stale immediately while refreshing in background</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

نحوه فرمان دادن سرور اصلی به CDN از طریق هدرهای HTTP. دایرکتیوهای کلیدی Cache-Control را باز کنید: تفاوت public و private، تفاوت max-age با s-maxage (که مخصوص کش‌های اشتراکی مثل CDN است)، no-store برای داده‌های حساس، و stale-while-revalidate برای تحویل سریع کشِ کهنه هم‌زمان با آپدیت در پس‌زمینه.

</div>
-->

---
layout: default
class: sc
section: Validation
---

<div class="sc-kicker">Conditional Requests</div>

# Cache Validation: Revalidating Expired Content

<div class="sc-lead" style="font-size: 0.95rem">When edge TTL expires — validate instead of re-downloading the whole asset.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700"><span class="sc-mono">Last-Modified</span></div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Timestamp of last file mutation</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700"><span class="sc-mono">ETag</span></div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Hash representing file contents</div>
</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="40" width="160" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="100" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Edge</text>
<text x="100" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">TTL expired</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M190 70 H280" stroke="#7dd3fc" stroke-width="2" />
<polygon points="280,65 292,70 280,75" fill="#7dd3fc" />
<text x="235" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 10px">If-None-Match</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="300" y="40" width="160" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="380" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Origin</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M470 55 H560" stroke="#a7f3d0" stroke-width="2" />
<path d="M470 85 H560" stroke="#fda4af" stroke-width="2" />
<polygon points="560,50 572,55 560,60" fill="#a7f3d0" />
<polygon points="560,80 572,85 560,90" fill="#fda4af" />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="580" y="20" width="310" height="50" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="735" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">304 Not Modified → reset TTL</text>
<rect x="580" y="80" width="310" height="50" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="735" y="110" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">200 OK → full new body</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

بعد از اتمام TTL چه رخ می‌دهد؟ برای اینکه لازم نباشد تمام حجم فایل دوباره از اول دانلود شود، از اعتبارسنجی مشروط استفاده می‌کنیم. لبه مقدار ETag یا Last-Modified را با هدر If-None-Match به مبدا می‌فرستد. اگر تغییری نکرده باشد، مبدا فقط با یک پاسخ سبک ۳۰۴ می‌گوید تغییر نکرده و کش لبه تمدید می‌شود.

</div>
-->

---
layout: default
class: sc
section: Invalidation
---

<div class="sc-kicker">Purge vs Versioning</div>

# Invalidation at the Edge: Purge vs. Versioning

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.06rem 0.4rem">Option A · Global Purge</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">API purge by URL, wildcard, or cache tags</div>
<div class="item">Latency across hundreds of PoPs</div>
<div class="item">Rate limits · cold-miss spike on origin</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.06rem 0.4rem">Option B · Versioned URLs · Recommended</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item"><span class="sc-mono">app.js</span> → <span class="sc-mono">app.a7b9.js</span></div>
<div class="item">New HTML references the hashed URL</div>
<div class="item">Immutable → <span class="sc-mono">max-age=31536000, immutable</span></div>
<div class="item">Zero purge latency · no mixed versions</div>
</div>
</div>
</div>

<div class="sc-card gold mt-2" style="padding: 0.45rem 0.75rem; text-align: center">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:600">Prefer content hashing over waiting for global purges to propagate</div>
</div>
<!--
<div dir="rtl" lang="fa">

مقایسه Purge دستی در برابر Versioning. پاک کردن کش در CDN (Purge) ممکن است چندین ثانیه یا دقیقه طول بکشد و سقف درخواست API دارد و بعد از آن هجوم درخواست‌ها به سمت Origin می‌رود. در مقابل، فایل‌های هش‌شده (Content Hashing) رویکرد ایده‌آل وب مدرن است؛ محتوای فایل تغییر کند اسمش عوض می‌شود، پس می‌توان TTL یک‌ساله و immutable برایش گذاشت.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Finding the Nearest Edge</div>

# CDN Request Routing Mechanisms

<div class="sc-lead" style="font-size: 0.95rem">How does a global client reach the best edge PoP?</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#bae6fd">1 · DNS-Based (Geo-DNS)</div>
<div class="sc-list mt-2" style="font-size: 0.76rem; gap: 0.26rem">
<div class="item">Client resolves <span class="sc-mono">cdn.example.com</span></div>
<div class="item">Authoritative DNS inspects resolver IP</div>
<div class="item">Returns IP of nearest edge</div>
</div>
</div>
<div class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#99f6e4">2 · Anycast (BGP)</div>
<div class="sc-list mt-2" style="font-size: 0.76rem; gap: 0.26rem">
<div class="item">All PoPs advertise the <b>same IP</b> via BGP</div>
<div class="item">ISP routing sends packets to closest PoP</div>
<div class="item">Seamless failover when a PoP drops</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="60" y="20" width="140" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="130" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M210 45 H290" stroke="#f4c14a" stroke-width="2" />
<polygon points="290,40 302,45 290,50" fill="#f4c14a" />
<text x="250" y="32" text-anchor="middle" fill="#fde68a" style="font-size: 10px">DNS / Anycast</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="310" y="15" width="130" height="28" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="375" y="34" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Nearest PoP</text>
<rect x="310" y="50" width="130" height="28" rx="8" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
<text x="375" y="69" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Far PoP</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M450 29 H520" stroke="#5eead4" stroke-width="2" />
<polygon points="520,24 532,29 520,34" fill="#5eead4" />
<rect x="540" y="15" width="300" height="55" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="690" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Serve from local edge cache</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کاربر چطور به نزدیک‌ترین سرور لبه وصل می‌شود؟ دو روش اصلی وجود دارد: مسیریابی مبتنی بر DNS که سرور نام CDN بر اساس IP درخواست‌کننده، آدرس نود نزدیک را می‌دهد؛ و روش Anycast که در آن تمام PoPهای جهان یک IP یکسان را روی پروتکل BGP اعلام می‌کنند و اینترنت ترافیک را خودکار به نزدیک‌ترین نقطه هدایت می‌کند.

</div>
-->

---
layout: default
class: sc
section: Pull vs Push
---

<div class="sc-kicker">Content Ingestion</div>

# How Content Enters the Edge: Pull vs. Push

<table class="sc-table mt-1" style="font-size: 0.7rem">
<thead>
<tr>
<th style="width: 22%">Dimension</th>
<th style="width: 39%" class="up">Pull CDN (Passive)</th>
<th style="width: 39%" class="out">Push CDN (Active)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Edge ingestion</td>
<td class="up">Fetched on first regional request</td>
<td class="out">Pre-uploaded by build/deploy</td>
</tr>
<tr>
<td>First request</td>
<td>Cold miss · higher latency</td>
<td>Warm hit · immediate</td>
</tr>
<tr>
<td>Management</td>
<td class="up">Zero · CDN-managed</td>
<td>High · track what goes where</td>
</tr>
<tr>
<td>Edge storage</td>
<td class="up">Only popular requested objects</td>
<td>Entire uploaded catalog</td>
</tr>
<tr>
<td>Ideal use</td>
<td class="up">Web content, APIs, standard sites</td>
<td class="out">Game patches, software launches</td>
</tr>
</tbody>
</table>

<div class="sc-card good mt-2" style="padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:600">Rule: Pull CDN is the de facto standard for modern web applications</div>
</div>
<!--
<div dir="rtl" lang="fa">

جدول مقایسه دو شیوه ورود داده به کش: Pull CDN و Push CDN. در Pull، فایل‌ها تنها زمانی در لبه ذخیره می‌شوند که کاربری در آن منطقه درخواست بدهد. در Push، خود تیم قبل از لانچ فایل‌ها را به سرورهای CDN آپلود می‌کند. برای بازی‌ها یا دانلودهای بزرگ و حجیم Push عالی است، اما استاندارد وب و پروژه‌های عادی معمولاً Pull است.

</div>
-->

---
layout: default
class: sc
section: Origin Shield
---

<div class="sc-kicker">Protecting the Backend</div>

# Origin Shielding: Adding an Intermediate Layer

<div class="sc-lead" style="font-size: 0.92rem">Problem: 100 PoPs miss at once → 100 concurrent origin fetches.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="70" y="43" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">PoP A</text>
<rect x="140" y="20" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="190" y="43" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">PoP B</text>
<rect x="260" y="20" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="310" y="43" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">PoP …</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M70 56 V90" stroke="#5eead4" stroke-width="1.6" />
<path d="M190 56 V90" stroke="#5eead4" stroke-width="1.6" />
<path d="M310 56 V90" stroke="#5eead4" stroke-width="1.6" />
<path d="M70 90 H310" stroke="#5eead4" stroke-width="1.6" />
<path d="M190 90 V105" stroke="#5eead4" stroke-width="1.6" />
<polygon points="185,105 190,115 195,105" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.18s">
<rect x="90" y="120" width="200" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="190" y="142" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Origin Shield</text>
<text x="190" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">mid-tier cache</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M300 145 H400" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="400,140 412,145 400,150" fill="#f4c14a" />
<text x="350" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 10px">1 fetch</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="420" y="120" width="180" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="510" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Origin</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="640" y="115" width="250" height="60" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="765" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">100 misses → 1 origin hit</text>
<text x="765" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">shields DB &amp; egress</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مفهوم Origin Shield یا لایه میانی کش. اگر ۱۰۰ تا نود در نقاط مختلف دنیا هم‌زمان یک فایل جدید را درخواست کنند، ۱۰۰ درخواست هم‌زمان به سمت Origin می‌رود. با قرار دادن Origin Shield، لبه‌ها ابتدا از شیلد می‌پرسند و شیلد فقط با یک درخواست فایل را از سرور اصلی دریافت و بین لبه‌ها توزیع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Stampede
---

<div class="sc-kicker">Thundering Herd</div>

# Defending Against Cache Stampedes

<div class="sc-lead" style="font-size: 0.92rem">High-traffic object expires across global edges at the same second?</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">TTL Jitter</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Add variance (e.g. 300s ± 15s) to avoid synchronized expirations</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:700">Stale-While-Revalidate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Serve stale immediately; one background fetch refreshes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700">Request Coalescing</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">50 concurrent requests → hold 49, send 1 fetch to origin</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Origin Shielding</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Funnel regional misses through an intermediate layer</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

طوفان درخواست یا Cache Stampede در CDN. تکنیک‌های دفاعی شامل افزودن Jitter برای جلوگیری از انقضای هم‌زمان، فعال کردن stale-while-revalidate برای پاسخ‌دهی با کپی قبلی در زمان فچ پس‌زمینه، Request Coalescing که در آن چند درخواست هم‌زمانِ یک نود در یک درخواست ادغام می‌شوند، و سپر مبدا (Origin Shield).

</div>
-->

---
layout: default
class: sc
section: Cache Keys
---

<div class="sc-kicker">Key Design</div>

# CDN Cache Key Architecture

<div class="sc-lead" style="font-size: 0.9rem"><span class="sc-mono">Cache Key = Host + Path + [Query Params] + [Headers]</span></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fda4af">Too Narrow</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Key includes too much — <span class="sc-mono">?utm_source</span>, random cookies → every request unique → hit ratio ≈ 0%</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">Too Broad</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Key includes too little — ignore <span class="sc-mono">?w=400</span> vs <span class="sc-mono">?w=1200</span> or <span class="sc-mono">Accept-Language</span> → wrong asset / language</div>
</div>
</div>

<div class="sc-card good mt-2" style="padding: 0.5rem 0.75rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:600">Best practice: whitelist query params · strip unused cookies from edge keys</div>
</div>
<!--
<div dir="rtl" lang="fa">

نحوه ساخت Cache Key در CDN. این کلید مشخص می‌کند آیا پاسخ دو کاربر می‌تواند یکی باشد یا نه. کلید بیش از حد جزئی (مثلاً قرار دادن تمام پارامترهای تبلیغاتی و کوکی‌ها) باعث می‌شود هیچ دو درخواستی مشابه هم نشوند و Hit Ratio سقوط کند. کلید بیش از حد کلی هم باعث می‌شود مثلاً سایز عکس موبایل به کاربر دسکتاپ یا زبان اشتباه تحویل داده شود.

</div>
-->

---
layout: default
class: sc
section: API Caching
---

<div class="sc-kicker">Beyond Static Files</div>

# Edge Caching for API Responses

<div class="sc-lead" style="font-size: 0.92rem">Public, read-heavy APIs thrive at the edge.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center">
<div class="sc-mono" style="font-size: 0.72rem; color:#99f6e4">/api/v1/config</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center">
<div class="sc-mono" style="font-size: 0.72rem; color:#99f6e4">/api/v1/catalog/…</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center">
<div class="sc-mono" style="font-size: 0.72rem; color:#99f6e4">/api/v1/locales</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.9rem; color:#bae6fd">Requirements</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">Idempotent &amp; safe: <span class="sc-mono">GET</span> / <span class="sc-mono">HEAD</span></div>
<div class="item">Public data only — no user account state</div>
<div class="item"><span class="sc-mono">Cache-Control: public, s-maxage=60, stale-while-revalidate=30</span></div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.9rem; color:#fda4af">Never Cache</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">Endpoints with PII or JWT payloads</div>
<div class="item">Responses that set <span class="sc-mono">Set-Cookie</span></div>
<div class="item">Auth-gated personalized resources</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کش کردن پاسخ‌های API در لبه. اندپوینت‌های پابلیک که داده‌های مشترک و کم‌تغییر ارائه می‌دهند (مثل لیست شهرها، مشخصات عمومی کالا) می‌توانند چند ثانیه تا چند دقیقه در لبه کش شوند تا latency اپلیکیشن نزدیک به صفر شود. اما اگر اندپوینتی هدر احراز هویت، کوکی یا داده شخصی دارد باید اکیداً از کش لبه خارج شود.

</div>
-->

---
layout: default
class: sc
section: Large Files
---

<div class="sc-kicker">Media & Streaming</div>

# Large Media Delivery & Range Requests

<div class="sc-lead" style="font-size: 0.92rem">4K video, podcasts, OS installers — don't download the whole file upfront.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="200" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="140" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Client</text>
<text x="140" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Range: bytes=0-1M</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M250 60 H330" stroke="#5eead4" stroke-width="2" />
<polygon points="330,55 342,60 330,65" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="350" y="30" width="220" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="460" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">CDN Edge</text>
<text x="460" y="74" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">206 Partial Content</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M580 60 H660" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<polygon points="660,55 672,60 660,65" fill="#f4c14a" />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="680" y="30" width="200" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="780" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Origin</text>
<text x="780" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">chunk if needed</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.78rem; color:#d5e0ee">Player buffers chunks while watching</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.78rem; color:#d5e0ee">Seeking skips re-downloading the whole GB</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.6rem">
<div style="font-size: 0.78rem; color:#d5e0ee">Edges cache byte ranges → less origin egress</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدیریت فایل‌های حجیم و استریم ویدیو در CDN. کاربر نباید برای تماشای چند ثانیه اول یک فیلم یا گوش دادن به پادکست، کل فایل چند گیگابایتی را دانلود کند. با استفاده از Range Requests و پاسخ ۲۰۶، کلاینت تکه‌های مشخصی از بایت‌ها را می‌گیرد و CDN همین تکه‌ها را کش می‌کند که مصرف پهنای باند سرور اصلی را نجات می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Beyond Caching</div>

# Beyond Caching: Reliability, WAF & DDoS Shield

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.6rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#a7f3d0">Origin Failover</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">Serve stale via <span class="sc-mono">stale-if-error</span></div>
<div class="item">Site stays up during origin outages</div>
</div>
</div>
<div class="sc-card" style="padding: 0.6rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">DDoS Absorption</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">Global capacity absorbs multi-Tbps floods</div>
<div class="item">Attack traffic never reaches origin DC</div>
</div>
</div>
<div class="sc-card" style="padding: 0.6rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#bae6fd">WAF & Edge Rules</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item">Rate limit · bot mitigation · TLS terminate</div>
<div class="item">Edge compute: redirects, header rewrites</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مزایای فراتر از کش در CDN: قابلیت اطمینان، سپر DDoS و امنیت. در صورت قطعی کامل سرور اصلی، CDN می‌تواند با کمک stale-if-error پاسخ‌های کش‌شده قبلی را نشان دهد تا کاربر صفحه خطا نبیند. به علاوه، ظرفیت عظیم شبکه CDN حملات سنگین DDoS را جذب می‌کند و فایروال لبه (WAF) جلوی ترافیک مخرب و بات‌ها را می‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Monitoring
---

<div class="sc-kicker">Observability</div>

# Monitoring & Observability at the Edge

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#99f6e4">Key Metrics</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item"><b>Cache Hit Ratio</b> — target &gt; 85–95% for static</div>
<div class="item"><b>Origin request volume &amp; egress</b></div>
<div class="item"><b>TTFB</b> — edge hits → single-digit ms</div>
<div class="item"><b>Invalidation time</b> — global purge latency</div>
</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">Debug Headers</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.24rem">
<div class="item"><span class="sc-mono">X-Cache</span>: HIT · MISS · EXPIRED · REVALIDATED</div>
<div class="item"><span class="sc-mono">Age</span>: seconds cached at this edge node</div>
<div class="item"><span class="sc-mono">Server-Timing</span>: edge vs origin time breakdown</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایش عملکرد سی‌دی‌ان. متریک اصلی Cache Hit Ratio است که برای فایل‌های استاتیک باید بالای ۸۵ تا ۹۵ درصد باشد. همچنین حجم درخواست‌ها و ترافیک خروجی Origin باید مانیتور شود. برای دیباگ، هدرهایی مثل X-Cache (که هیت یا میس بودن را می‌گوید) و Age (مدت زمان ذخیره در کش لبه بر حسب ثانیه) بسیار پرکاربرد هستند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways</div>

# Summary & Selecting a CDN Provider

<div class="sc-card mt-1" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#93a6bd; margin-bottom: 0.25rem">Major providers</div>
<div style="font-size: 0.82rem; color:#d5e0ee">Cloudflare · Fastly · Amazon CloudFront · Akamai · Google Cloud CDN · Azure Front Door</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.5rem 0.65rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#bae6fd">Selection Criteria</div>
<div class="sc-list mt-1" style="font-size: 0.72rem; gap: 0.2rem">
<div class="item">PoP presence near your users</div>
<div class="item">Ecosystem fit (e.g. CloudFront + S3)</div>
<div class="item">Edge compute · purge speed · origin shield</div>
<div class="item">Bandwidth &amp; request pricing</div>
</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.65rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#99f6e4">Core Principles</div>
<div class="sc-list mt-1" style="font-size: 0.72rem; gap: 0.2rem">
<div class="item">CDN = globally distributed shared cache</div>
<div class="item">Versioned URLs + long TTLs &gt; slow purges</div>
<div class="item">Whitelist cache keys carefully</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

اسلاید جمع‌بندی نهایی و معیارهای انتخاب ارائه‌دهنده CDN. ارائه‌دهندگان بزرگی مثل Cloudflare، Fastly، CloudFront و Akamai را نام ببرید و توضیح دهید که نزدیکی به کاربران، ادغام با کلاود سازمان و پشتیبانی از ابزارهای مثل Origin Shield و سرعت ابطال، عوامل تعیین‌کننده هستند. سه اصل طلایی را هم مرور کنید: کش نسخه به نسخه با نام فایل هش‌شده، تنظیم دقیق Cache Key و تفکیک داده‌های خصوصی.

</div>
-->
