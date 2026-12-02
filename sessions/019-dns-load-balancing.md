---
theme: default
title: DNS Load Balancing
info: |
  DNS Load Balancing — System Design Fundamentals, Session 19.
  A Persian-narrated educational video covering how DNS distributes traffic across
  servers and regions, DNS caching and TTL, round-robin limits, managed health
  checks and failover, weighted routing, geo/latency policies, the resolver
  location problem, and how DNS works with regional load balancers.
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
  ogTitle: DNS Load Balancing
  ogDescription: Global routing before the connection
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 44%">
<div class="sc-kicker">System Design Fundamentals · Session 19</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">DNS Load Balancing</h1>
<div class="mt-4 text-xl muted leading-snug">Global routing before the connection</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">DNS</span>
<span style="color: #d5e0ee">Selects a destination</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Region</span>
<span style="color: #d5e0ee">Chooses where traffic lands</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">LB</span>
<span style="color: #d5e0ee">Regional load balancers distribute requests</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 520 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="55" :y="160" :scale="0.62" label="Client" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="95" :y1="160" :x2="165" :y2="160" color="#5eead4" :width="2.4" flow />
<rect x="170" y="125" width="88" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="214" y="155" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">DNS</text>
<text x="214" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">selects region</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="258" :y1="140" :x2="320" :y2="80" color="#a5b4fc" :width="2.1" flow />
<ScArrow :x1="258" :y1="180" :x2="320" :y2="240" color="#3a4d68" :width="2" />
<rect x="325" y="42" width="170" height="78" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
<text x="410" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Region A</text>
<text x="410" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Regional LB → Apps</text>
<rect x="325" y="210" width="170" height="78" rx="14" fill="rgba(21,35,56,0.92)" stroke="#3a4d68" stroke-width="1.6" />
<text x="410" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="800">Region B</text>
<text x="410" y="264" text-anchor="middle" fill="#64748b" style="font-size: 12px" font-weight="600">Regional LB → Apps</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی نوزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨DNS Load Balancing⁩ است: مسیریابی سراسری، قبل از اینکه اتصال برقرار شود.

⁨DNS⁩ مقصد را انتخاب می‌کند—معمولاً یک منطقه یا یک نقطه‌ی ورود. بعد از آن، ⁨Load Balancer⁩ منطقه‌ای درخواست‌ها را بین سرورهای اپلیکیشن همان منطقه توزیع می‌کند.

پس دو لایه‌ی متفاوت داریم: انتخاب منطقه با ⁨DNS⁩، و توزیع درخواست بین سرورها با ⁨Load Balancer⁩ منطقه‌ای. در ادامه می‌بینیم این لایه چه می‌تواند بکند، چه محدودیت‌هایی دارد، و چطور در کنار ⁨Load Balancer⁩های منطقه‌ای کار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Why DNS Routing</div>

# Why Route Traffic with DNS?

<div class="sc-lead">Choose a <b>region</b> before the request reaches its regional load balancer.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="16" width="420" height="218" rx="16" fill="rgba(21,35,56,0.94)" stroke="#f87171" stroke-width="1.8" />
<text x="230" y="44" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800" letter-spacing="1">ONE REGION</text>
<ScGlyph kind="user" :x="80" :y="120" :scale="0.5" label="Distant client" :labelSize="11" />
<ScArrow :x1="115" :y1="120" :x2="200" :y2="120" color="#f87171" :width="2.1" />
<ScGlyph kind="lb" :x="250" :y="120" :scale="0.58" state="hot" label="Only LB" :labelSize="11" />
<text x="230" y="195" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">One region can fail</text>
<text x="230" y="216" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Users may be far from a single DC</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="480" y="16" width="420" height="218" rx="16" fill="rgba(21,35,56,0.94)" stroke="#5eead4" stroke-width="1.8" />
<text x="690" y="44" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1">MULTI-REGION</text>
<ScGlyph kind="user" :x="540" :y="115" :scale="0.5" label="Client" :labelSize="11" />
<ScArrow :x1="575" :y1="100" :x2="650" :y2="70" color="#5eead4" :width="2" flow />
<ScArrow :x1="575" :y1="130" :x2="650" :y2="160" color="#3a4d68" :width="1.8" />
<rect x="655" y="42" width="210" height="58" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="760" y="66" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Region A · LB</text>
<text x="760" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">selected by DNS</text>
<rect x="655" y="132" width="210" height="58" rx="12" fill="rgba(21,35,56,0.9)" stroke="#3a4d68" stroke-width="1.5" />
<text x="760" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Region B · LB</text>
<text x="760" y="176" text-anchor="middle" fill="#64748b" style="font-size: 11px">backup / alternate</text>
<text x="690" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">DNS chooses region first</text>
</g>
</svg>

<!--
<div dir="rtl">

یک ⁨Load Balancer⁩ منطقه‌ای فقط داخل همان منطقه کار می‌کند. اگر کل منطقه از کار بیفتد، یا کاربران خیلی دور از یک دیتاسنتر واحد باشند، همان ⁨LB⁩ به‌تنهایی کافی نیست.

انتخاب منطقه باید قبل از رسیدن درخواست به ⁨Load Balancer⁩ منطقه‌ای انجام شود. ⁨DNS⁩ دقیقاً همین کار را می‌کند: قبل از اتصال، مقصد را—معمولاً نقطه‌ی ورود یک منطقه—انتخاب می‌کند.

پس محدودیت تک‌منطقه این است که هم شکست منطقه و هم فاصله‌ی جغرافیایی را پوشش نمی‌دهد. برای مسیریابی سراسری، باید از لایه‌ی ⁨DNS⁩ شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">DNS Path</div>

# A DNS Lookup, in Brief

<div class="sc-lead"><b>Client → Recursive resolver → Authoritative DNS</b> — cache hit skips the hierarchy.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="10" width="430" height="230" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="235" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1">CACHE HIT</text>
<ScGlyph kind="user" :x="80" :y="110" :scale="0.48" label="Client" :labelSize="11" />
<ScArrow :x1="115" :y1="110" :x2="195" :y2="110" color="#5eead4" :width="2.1" flow />
<rect x="200" y="78" width="120" height="64" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="260" y="105" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Resolver</text>
<text x="260" y="126" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cached answer</text>
<ScArrow :x1="320" :y1="110" :x2="380" :y2="110" color="#34d399" :width="2.1" />
<text x="235" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">Return cached answer</text>
<text x="235" y="218" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">No new authoritative lookup</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="470" y="10" width="430" height="230" rx="16" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="1.8" />
<text x="685" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1">CACHE MISS</text>
<text x="540" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Resolver follows hierarchy</text>
<rect x="500" y="95" width="90" height="48" rx="10" fill="rgba(148,163,184,0.1)" stroke="#64748b" stroke-width="1.4" />
<text x="545" y="124" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Root</text>
<ScArrow :x1="590" :y1="119" :x2="620" :y2="119" color="#5eead4" :width="1.8" />
<rect x="620" y="95" width="90" height="48" rx="10" fill="rgba(148,163,184,0.1)" stroke="#64748b" stroke-width="1.4" />
<text x="665" y="124" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">TLD</text>
<ScArrow :x1="710" :y1="119" :x2="740" :y2="119" color="#5eead4" :width="1.8" />
<rect x="740" y="95" width="130" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="805" y="124" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Authoritative</text>
<text x="685" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Then answer is cached</text>
<text x="685" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Client ← Recursive resolver ← Authoritative DNS</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی کلاینت یک نام را resolve می‌کند، معمولاً اول به ⁨Recursive Resolver⁩ می‌رود—نه مستقیم به ⁨Authoritative DNS⁩.

اگر ⁨Resolver⁩ جواب را در ⁨Cache⁩ داشته باشد، همان را برمی‌گرداند و دوباره به سلسله‌مراتب ⁨DNS⁩ نمی‌رود. اگر ⁨Cache Miss⁩ باشد، مسیر ⁨Root → TLD → Authoritative DNS⁩ را دنبال می‌کند، جواب را می‌گیرد، و معمولاً آن را ⁨Cache⁩ می‌کند.

نقش ⁨Recursive Resolver⁩ این است که کار Lookup را از طرف کلاینت انجام دهد. در ⁨DNS Load Balancing⁩ همین ⁨Cache⁩ است که بعداً روی توزیع ترافیک و سرعت ⁨Failover⁩ اثر می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">Answers & Caching</div>

# Records and TTL

<div class="sc-lead"><b>A record → IPv4 address</b>. One hostname can have multiple A records. <b>TTL</b> limits cache lifetime.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="30" width="400" height="180" rx="18" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="2" />
<text x="60" y="62" fill="#93a6bd" style="font-size: 11px" font-weight="800" letter-spacing="1.2">EXAMPLE A RECORD</text>
<text x="240" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 20px" font-weight="800" class="sc-mono">api.example.com</text>
<ScArrow :x1="240" :y1="120" :x2="240" :y2="140" color="#5eead4" :width="2" />
<text x="240" y="168" text-anchor="middle" fill="#a7f3d0" style="font-size: 22px" font-weight="800" class="sc-mono">203.0.113.10</text>
<text x="240" y="195" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">TTL: 60 seconds</text>
</g>

<g class="sc-in" style="--d:.3s">
<text x="680" y="48" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1">CACHE TIMELINE</text>
<line x1="500" y1="120" x2="860" y2="120" stroke="#2a3f5c" stroke-width="3" />
<circle cx="520" cy="120" r="8" fill="#5eead4" />
<text x="520" y="98" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">t = 0</text>
<text x="520" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cached</text>
<rect x="560" y="100" width="240" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.4" />
<text x="680" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Reusable for up to TTL</text>
<circle cx="840" cy="120" r="8" fill="#f4c14a" />
<text x="840" y="98" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">TTL ends</text>
<text x="840" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">may re-query</text>
<text x="680" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Authoritative chooses answers · resolvers cache them</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨A Record⁩ یک نام میزبان را به آدرس ⁨IPv4⁩ نگاشت می‌کند. یک ⁨Hostname⁩ می‌تواند چند ⁨A Record⁩ داشته باشد—یعنی چند آدرس ⁨IP⁩ برای یک نام.

⁨TTL⁩ می‌گوید جواب ⁨DNS⁩ تا چه مدت ممکن است در ⁨Cache⁩ بماند و دوباره استفاده شود. در مثال اسلاید، `api.example.com` به `203.0.113.10` اشاره می‌کند با ⁨TTL⁩ شصت ثانیه.

نکته‌ی مهم: ⁨Authoritative DNS⁩ جواب را انتخاب می‌کند؛ اما ⁨Resolver Cache⁩ کنترل می‌کند که همان جواب تا کی ممکن است دوباره استفاده شود. همین تفکیک بعداً برای ⁨Failover⁩ حیاتی است.

</div>
-->

---
layout: default
class: sc
section: Round Robin
---

<div class="sc-kicker">Basic Mechanism</div>

# Round-Robin DNS

<div class="sc-lead">Rotate the order of addresses. <b>Simple</b>; no HTTP proxy in the request path.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="200" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="130" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Authoritative</text>
<text x="130" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">DNS</text>
<text x="130" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">rotates IP order</text>
</g>

<g class="sc-in" style="--d:.22s">
<ScArrow :x1="230" :y1="80" :x2="300" :y2="55" color="#5eead4" :width="2" />
<ScArrow :x1="230" :y1="120" :x2="300" :y2="120" color="#5eead4" :width="2" />
<ScArrow :x1="230" :y1="160" :x2="300" :y2="185" color="#5eead4" :width="2" />

<rect x="310" y="22" width="200" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="410" y="45" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">QUERY 1</text>
<text x="410" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800" class="sc-mono">1, 2, 3</text>

<rect x="310" y="92" width="200" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="410" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">QUERY 2</text>
<text x="410" y="134" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800" class="sc-mono">2, 3, 1</text>

<rect x="310" y="162" width="200" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="410" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">QUERY 3</text>
<text x="410" y="204" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800" class="sc-mono">3, 1, 2</text>
</g>

<g class="sc-in" style="--d:.4s">
<ScArrow :x1="520" :y1="120" :x2="590" :y2="120" color="#a5b4fc" :width="2.2" flow />
<ScGlyph kind="user" :x="640" :y="70" :scale="0.45" labelPos="none" />
<ScGlyph kind="user" :x="640" :y="120" :scale="0.45" labelPos="none" />
<ScGlyph kind="user" :x="640" :y="170" :scale="0.45" labelPos="none" />
<ScArrow :x1="675" :y1="70" :x2="760" :y2="55" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="675" :y1="120" :x2="760" :y2="120" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="675" :y1="170" :x2="760" :y2="185" color="#a5b4fc" :width="1.8" />
<ScGlyph kind="app" :x="810" :y="55" :scale="0.42" label="IP 1" :labelSize="11" />
<ScGlyph kind="app" :x="810" :y="120" :scale="0.42" label="IP 2" :labelSize="11" />
<ScGlyph kind="app" :x="810" :y="185" :scale="0.42" label="IP 3" :labelSize="11" />
</g>
</svg>

<!--
<div dir="rtl">

در ⁨Round-Robin DNS⁩، سرور ⁨Authoritative⁩ برای هر پرس‌وجو ترتیب آدرس‌های ⁨IP⁩ را می‌چرخاند: اول `1, 2, 3`، بعد `2, 3, 1`، بعد `3, 1, 2`.

ایده‌ی ساده این است که با چرخش ترتیب، در طول زمان اتصال‌ها بین چند آدرس پخش شوند. کلاینت‌ها معمولاً مستقیم به یکی از آدرس‌های برگشتی وصل می‌شوند—یعنی در مسیر درخواست، یک ⁨HTTP Proxy⁩ یا ⁨Load Balancer⁩ جداگانه لازم نیست.

سادگی نقطه‌ی قوت این روش است. اما همین سادگی محدودیت‌های جدی هم دارد که در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Round Robin
---

<div class="sc-kicker">Limits</div>

# Why Round-Robin Is Not a Reliable Load Balancer

<div class="sc-lead">Rotation at authoritative DNS does <b>not</b> guarantee even traffic or healthy destinations.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #fecaca">No health checks</div>
<div class="sc-card-sub">Unhealthy IPs can still be returned</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #fecaca">No view of server load</div>
<div class="sc-card-sub">Cannot steer away from busy hosts</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #fecaca">Resolver caching skews distribution</div>
<div class="sc-card-sub">Cached order may be reused for many clients</div>
</div>
<div class="sc-card bad sc-in" style="--d:.32s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #fecaca">Clients choose which address to use</div>
<div class="sc-card-sub">The returned list is not a request scheduler</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.42s">
<rect x="80" y="8" width="760" height="78" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="460" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Cached resolver repeatedly serves order 1, 2, 3</text>
<text x="460" y="64" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Illustrative outcome: Server 1 gets most traffic</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Round-Robin DNS⁩ به‌تنهایی یک ⁨Load Balancer⁩ قابل‌اعتماد نیست. چند محدودیت مهم دارد.

اول: ⁨Health Check⁩ ندارد؛ ممکن است آدرس ناسالم را هم برگرداند. دوم: دیدی از بار سرور ندارد؛ نمی‌تواند ترافیک را از میزبان شلوغ دور کند. سوم: ⁨Cache⁩ در ⁨Resolver⁩ توزیع را کج می‌کند—اگر یک ⁨Resolver⁩ مرتب ترتیب `1, 2, 3` را از ⁨Cache⁩ بدهد، ممکن است سرور ۱ بیشتر ترافیک بگیرد. چهارم: خود کلاینت انتخاب می‌کند از کدام آدرس استفاده کند؛ لیست برگشتی یک زمان‌بند درخواست نیست.

پس چرخش در ⁨Authoritative DNS⁩ نه ترافیک یکنواخت را تضمین می‌کند، نه مقصد سالم را.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Managed DNS</div>

# Health Checks and Regional Failover

<div class="sc-lead"><b>Healthy endpoints stay eligible</b>. Failed ones are removed from new answers. Primary → backup region.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1">HEALTH CHECKS</text>
<ScGlyph kind="app" :x="90" :y="100" :scale="0.5" state="ok" label="Server 1" :labelSize="11" />
<ScGlyph kind="app" :x="230" :y="100" :scale="0.5" state="hot" label="Server 2" :labelSize="11" />
<ScGlyph kind="app" :x="370" :y="100" :scale="0.5" state="ok" label="Server 3" :labelSize="11" />
<text x="230" y="160" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Server 2 marked unhealthy</text>
<rect x="80" y="180" width="300" height="48" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="230" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">DNS returns Servers 1 and 3</text>
</g>

<g class="sc-in" style="--d:.3s">
<text x="690" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1">REGIONAL FAILOVER</text>
<rect x="500" y="50" width="180" height="70" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="590" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Primary region</text>
<text x="590" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">fails</text>
<ScArrow :x1="680" :y1="85" :x2="740" :y2="85" color="#f4c14a" :width="2.2" flow />
<rect x="745" y="50" width="155" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="822" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Backup</text>
<text x="822" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">region</text>
<rect x="500" y="150" width="400" height="78" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="700" y="182" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Backup must be ready, current,</text>
<text x="700" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">and sufficiently provisioned</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨DNS⁩ مدیریت‌شده با ⁨Health Check⁩ از ⁨Round-Robin⁩ ساده جلوتر می‌رود. endpointهای سالم واجد شرایط می‌مانند؛ endpoint خراب از جواب‌های جدید حذف می‌شود. در مثال اسلاید، سرور ۲ ناسالم علامت می‌خورد و ⁨DNS⁩ فقط سرور ۱ و ۳ را برمی‌گرداند.

در سطح منطقه هم می‌توان ⁨Failover⁩ داشت: اگر منطقه‌ی اصلی از کار بیفتد، جواب‌های جدید به منطقه‌ی پشتیبان اشاره می‌کنند. اما منطقه‌ی پشتیبان باید آماده، به‌روز، و با ظرفیت کافی باشد—وگرنه فقط نقطه شکست را جابه‌جا کرده‌اید.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">TTL Trade-Off</div>

# TTL: The Failover Trade-Off

<div class="sc-lead">Shorter TTL can speed up change visibility — at the cost of more queries.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(94,234,212,0.4); padding: 1rem 1.1rem">
<div class="sc-chip teal" style="font-size: 0.85rem">30–60 seconds</div>
<div class="sc-card-title mt-3" style="font-size: 1.15rem; color: #99f6e4">Faster visibility</div>
<div class="sc-card-sub mt-2" style="line-height: 1.45">Changes may reach many clients within a minute or two</div>
<div class="sc-card-sub mt-2" style="line-height: 1.45; color: #fde68a">More queries; some added lookup latency</div>
</div>
<div class="sc-card sc-in" style="--d:.25s; border-color: rgba(244,193,74,0.4); padding: 1rem 1.1rem">
<div class="sc-chip gold" style="font-size: 0.85rem">1 hour</div>
<div class="sc-card-title mt-3" style="font-size: 1.15rem; color: #fde68a">Cheaper cached lookups</div>
<div class="sc-card-sub mt-2" style="line-height: 1.45">Fewer queries; faster cached lookups; lower DNS costs</div>
<div class="sc-card-sub mt-2" style="line-height: 1.45; color: #fecaca">A failed-region IP may remain cached for up to an hour</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
<g class="sc-in" style="--d:.4s">
<line x1="60" y1="30" x2="860" y2="30" stroke="#2a3f5c" stroke-width="3" />
<circle cx="100" cy="30" r="7" fill="#f87171" />
<text x="100" y="58" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">outage starts</text>
<rect x="160" y="12" width="520" height="36" rx="8" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.3" />
<text x="420" y="35" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Answers cached just before outage can remain valid nearly full TTL</text>
<circle cx="820" cy="30" r="7" fill="#34d399" />
<text x="820" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">caches expire</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨TTL⁩ یک مصالحه است. با ⁨TTL⁩ حدود ۳۰ تا ۶۰ ثانیه، تغییر ممکن است ظرف یکی‌دو دقیقه به بسیاری از کلاینت‌ها برسد؛ اما تعداد پرس‌وجوها بیشتر می‌شود و کمی تأخیر Lookup اضافه می‌شود.

با ⁨TTL⁩ یک‌ساعته، پرس‌وجو کمتر، Lookup از ⁨Cache⁩ سریع‌تر، و هزینه‌ی ⁨DNS⁩ پایین‌تر است؛ اما آدرس یک منطقه‌ی خراب ممکن است تا یک ساعت در ⁨Cache⁩ بماند.

مهم: همه‌ی کاربران دقیقاً هم‌زمان عوض نمی‌شوند. اگر جوابی درست قبل از قطعی ⁨Cache⁩ شده باشد، تقریباً تا پایان همان ⁨TTL⁩ می‌تواند معتبر بماند.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Gradual Change</div>

# Why Short TTL Does Not Mean Instant Failover

<div class="sc-lead">DNS failover is <b>gradual</b> — not a millisecond-guaranteed cutover.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="30" width="260" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="170" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1 · RECORD CHANGES</text>
<text x="170" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Authoritative answer</text>
<text x="170" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">now points elsewhere</text>
<text x="170" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">DNS record updated</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="330" y="30" width="260" height="190" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="70" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">2 · CACHES REMAIN</text>
<text x="460" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Resolvers may cache longer</text>
<text x="460" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Apps may keep their own</text>
<text x="460" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">DNS cache</text>
<text x="460" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">e.g. Java runtime cache</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="620" y="30" width="260" height="190" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="750" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">3 · CONNECTIONS LIVE</text>
<text x="750" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Open connections do not</text>
<text x="750" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">need a new lookup</text>
<text x="750" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">They keep using the old path</text>
</g>
</svg>

<!--
<div dir="rtl">

حتی با ⁨TTL⁩ کوتاه، ⁨Failover⁩ آنی نیست. بعضی ⁨Resolver⁩ها ممکن است بیشتر از ⁨TTL⁩ ⁨Cache⁩ نگه دارند. خود اپلیکیشن‌ها هم گاهی ⁨DNS Cache⁩ جدا دارند—مثلاً ⁨Cache⁩ زمان اجرای ⁨Java⁩ می‌تواند جواب قدیمی را نگه دارد.

علاوه بر این، اتصال‌های باز برای ادامه‌ی کار لزوماً Lookup جدید نمی‌خواهند؛ همان مسیر قبلی را نگه می‌دارند.

پس ترتیب تقریبی این است: رکورد عوض می‌شود → بخشی از جواب‌های ⁨Cache⁩شده می‌مانند → اتصال‌های موجود ادامه می‌دهند. نتیجه‌گیری: ⁨DNS Failover⁩ تدریجی است، نه تضمین‌شده در مقیاس میلی‌ثانیه.

</div>
-->

---
layout: default
class: sc
section: Weighted Routing
---

<div class="sc-kicker">Traffic Shifting</div>

# Weighted Routing

<div class="sc-lead">Weights influence <b>how often</b> endpoints appear in DNS responses — not an exact HTTP request split.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="60" y="40" width="360" height="170" rx="18" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="240" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Old cluster</text>
<text x="240" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size: 42px" font-weight="800">90</text>
<text x="240" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">weight</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="500" y="40" width="360" height="170" rx="18" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="680" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">New cluster</text>
<text x="680" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size: 42px" font-weight="800">10</text>
<text x="680" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">weight</text>
</g>
</svg>

<div class="sc-chips mt-1 justify-center">
<span class="sc-chip gold">About 10% of eligible DNS responses point to the new cluster</span>
</div>

<!--
<div dir="rtl">

در ⁨Weighted Routing⁩، وزن‌ها مشخص می‌کنند endpointها چند وقت یک‌بار در جواب‌های ⁨DNS⁩ برگردند. در مثال اسلاید، خوشه‌ی قدیم وزن ۹۰ و خوشه‌ی جدید وزن ۱۰ دارد؛ یعنی حدود ۱۰٪ از جواب‌های واجد شرایط ⁨DNS⁩ به خوشه‌ی جدید اشاره می‌کنند.

این روش برای جابه‌جایی کنترل‌شده‌ی ترافیک مفید است. اما وزن‌ها تقسیم دقیق درخواست‌های ⁨HTTP⁩ را تضمین نمی‌کنند—فقط روی جواب‌های ⁨DNS⁩ اثر می‌گذارند. ⁨Cache⁩ و رفتار کلاینت می‌توانند ترافیک واقعی را متفاوت کنند.

</div>
-->

---
layout: default
class: sc
section: Weighted Routing
---

<div class="sc-kicker">Controlled Migration</div>

# Migration and Canary Rollouts

<div class="sc-lead">Shift gradually: <b>90/10 → 50/50 → 0/100</b>. Monitor, then roll back by shifting weights.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<line x1="80" y1="90" x2="840" y2="90" stroke="#2a3f5c" stroke-width="3" />
<circle cx="160" cy="90" r="14" fill="#a5b4fc" />
<text x="160" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">90/10</text>
<text x="160" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">start</text>
<circle cx="460" cy="90" r="14" fill="#f4c14a" />
<text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">50/50</text>
<text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">midway</text>
<circle cx="760" cy="90" r="14" fill="#34d399" />
<text x="760" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">0/100</text>
<text x="760" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">complete</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1.05rem">Canary rollout</div>
<div class="sc-card-sub">Small weight first, then expand</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1.05rem">Monitor latency & errors</div>
<div class="sc-card-sub">Watch before each next step</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1.05rem">Different cluster capacities</div>
<div class="sc-card-sub">Weights can match capacity</div>
</div>
</div>

<!--
<div dir="rtl">

برای مهاجرت تدریجی می‌توان وزن‌ها را مرحله‌به‌مرحله عوض کرد: مثلاً ۹۰/۱۰، بعد ۵۰/۵۰، و در نهایت ۰/۱۰۰. در هر مرحله ⁨Latency⁩ و نرخ خطا را مانیتور کنید؛ اگر مشکل بود، با برگرداندن وزن‌ها ⁨Roll Back⁩ کنید.

همین الگو برای ⁨Canary Rollout⁩ هم به کار می‌آید: اول وزن کوچک به نسخه‌ی جدید، بعد گسترش. وزن‌ها همچنین می‌توانند ظرفیت متفاوت خوشه‌ها را منعکس کنند.

یادتان باشد: این تقسیم درباره‌ی جواب‌های ⁨DNS⁩ است، نه تک‌تک درخواست‌ها. به‌خاطر ⁨Cache⁩ و رفتار کلاینت، ترافیک واقعی ممکن است با نسبت تنظیم‌شده یکی نباشد.

</div>
-->

---
layout: default
class: sc
section: Geo Routing
---

<div class="sc-kicker">Region Selection</div>

# Choose a Region: Geography or Latency

<div class="sc-lead"><b>Closest is not always fastest.</b> Geolocation ≠ latency-based routing.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="10" width="430" height="230" rx="16" fill="rgba(21,35,56,0.94)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="235" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800" letter-spacing="1">GEOLOCATION</text>
<text x="235" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Route by query location</text>
<rect x="50" y="95" width="370" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="235" y="126" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Europe → Frankfurt</text>
<rect x="50" y="160" width="370" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="235" y="191" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">India → Mumbai</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="470" y="10" width="430" height="230" rx="16" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="1.8" />
<text x="685" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1">LATENCY-BASED</text>
<text x="685" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Use estimated network latency</text>
<text x="685" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Example: query from Singapore</text>
<text x="560" y="132" fill="#93a6bd" style="font-size: 13px">Virginia</text>
<text x="780" y="132" text-anchor="end" fill="#fda4af" style="font-size: 13px" font-weight="700">~220 ms</text>
<text x="560" y="160" fill="#93a6bd" style="font-size: 13px">Frankfurt</text>
<text x="780" y="160" text-anchor="end" fill="#fde68a" style="font-size: 13px" font-weight="700">~160 ms</text>
<text x="560" y="188" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Mumbai</text>
<text x="780" y="188" text-anchor="end" fill="#a7f3d0" style="font-size: 13px" font-weight="800">~60 ms</text>
<text x="685" y="220" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">DNS returns Mumbai</text>
</g>
</svg>

<!--
<div dir="rtl">

دو سیاست رایج برای انتخاب منطقه وجود دارد. در ⁨Geolocation⁩، مسیر بر اساس محل تقریبی پرس‌وجو انتخاب می‌شود—مثلاً اروپا به فرانکفورت، هند به بمبئی.

در مسیریابی مبتنی بر ⁨Latency⁩، از برآورد تأخیر شبکه استفاده می‌شود، نه اندازه‌گیری تازه برای هر پرس‌وجو. در مثال سنگاپور: ویرجینیا حدود ۲۲۰ میلی‌ثانیه، فرانکفورت حدود ۱۶۰، بمبئی حدود ۶۰—پس ⁨DNS⁩ بمبئی را برمی‌گرداند.

نزدیک‌ترین از نظر جغرافیا همیشه سریع‌ترین نیست. و یادآوری مهم: مسیریابی ⁨DNS⁩ به‌تنهایی انطباق با الزامات ⁨Data Residency⁩ را تضمین نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Geo Routing
---

<div class="sc-kicker">Location Accuracy</div>

# The Resolver Location Problem

<div class="sc-lead">Authoritative DNS often sees the <b>resolver’s IP</b> — not always the end user.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="90" :y="100" :scale="0.55" label="User" :labelSize="12" />
<ScArrow :x1="130" :y1="100" :x2="230" :y2="100" color="#7dd3fc" :width="2.2" flow />
<rect x="240" y="65" width="160" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="320" y="95" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Recursive</text>
<text x="320" y="116" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">resolver</text>
<ScArrow :x1="400" :y1="100" :x2="500" :y2="100" color="#f4c14a" :width="2.2" flow />
<rect x="510" y="55" width="180" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="600" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Authoritative</text>
<text x="600" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">DNS</text>
<text x="600" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">sees resolver IP</text>
</g>

<g class="sc-in" style="--d:.3s">
<rect x="40" y="175" width="400" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="200" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">EDNS Client Subnet</text>
<text x="240" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Example: IPv4 /24 prefix · not all resolvers share it</text>
<rect x="480" y="175" width="400" height="60" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="680" y="212" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Configure a default region</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Authoritative DNS⁩ اغلب ⁨IP⁩ خود ⁨Resolver⁩ را می‌بیند، نه لزوماً کاربر نهایی را. اگر کاربر از یک ⁨Public Resolver⁩ دور استفاده کند، تخمین محل ممکن است نادرست شود و منطقه اشتباه انتخاب شود.

⁨EDNS Client Subnet⁩ می‌تواند بخشی از ⁨IP⁩ کلاینت را به اشتراک بگذارد—مثلاً پیشوند ⁨IPv4 /24⁩—تا تصمیم مکانی بهتر شود. اما همه‌ی ⁨Resolver⁩ها آن را نمی‌فرستند؛ محدودیت‌های مرتبط با حریم خصوصی هم در میان است.

پس همیشه یک منطقه‌ی پیش‌فرض پیکربندی کنید تا وقتی محل نامشخص است، باز هم جواب معقولی برگردد.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Two Layers</div>

# DNS + Regional Load Balancers

<div class="sc-lead"><b>DNS chooses the region.</b> The regional load balancer chooses the server.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="360" y="8" width="200" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">DNS · region choice</text>
</g>

<g class="sc-in" style="--d:.22s">
<rect x="40" y="75" width="400" height="165" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="240" y="105" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Frankfurt (example)</text>
<ScGlyph kind="lb" :x="140" :y="155" :scale="0.55" label="Regional LB" :labelSize="11" />
<ScArrow :x1="185" :y1="145" :x2="250" :y2="125" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="185" :y1="155" :x2="250" :y2="155" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="185" :y1="165" :x2="250" :y2="185" color="#a5b4fc" :width="1.8" />
<ScGlyph kind="app" :x="300" :y="125" :scale="0.4" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="300" :y="155" :scale="0.4" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="300" :y="185" :scale="0.4" label="App" :labelSize="10" />
</g>

<g class="sc-in" style="--d:.36s">
<rect x="480" y="75" width="400" height="165" rx="16" fill="rgba(21,35,56,0.92)" stroke="#3a4d68" stroke-width="1.6" />
<text x="680" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="800">Other region</text>
<ScGlyph kind="lb" :x="580" :y="155" :scale="0.55" state="dim" label="Regional LB" :labelSize="11" />
<ScGlyph kind="app" :x="720" :y="130" :scale="0.4" state="dim" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="720" :y="175" :scale="0.4" state="dim" label="App" :labelSize="10" />
</g>
</svg>

<div class="sc-chips mt-1 justify-center" style="gap: 0.55rem">
<span class="sc-chip good">Server failure → handle locally</span>
<span class="sc-chip gold">Region failure → DNS for new lookups</span>
</div>

<!--
<div dir="rtl">

⁨DNS⁩ و ⁨Load Balancer⁩ منطقه‌ای مکمل هم‌اند. ⁨DNS⁩ منطقه را انتخاب می‌کند؛ ⁨Load Balancer⁩ منطقه‌ای سرور را.

در مثال فرانکفورت: ⁨DNS⁩ ⁨Load Balancer⁩ آن منطقه را برمی‌گرداند، و آن ⁨LB⁩ درخواست را به یک سرور اپلیکیشن در دسترس می‌فرستد. اگر یک سرور داخل منطقه خراب شود، معمولاً همان ⁨LB⁩ محلی جایش را پر می‌کند—نیازی به به‌روزرسانی فوری ⁨DNS⁩ نیست.

شکست سرور را محلی مدیریت کنید؛ شکست کل منطقه را برای Lookupهای جدید با ⁨DNS⁩. این تفکیک مسئولیت، اساس معماری چندمنطقه‌ای است.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Guidance</div>

# When to Use It: Practical Checklist

<div class="sc-grid-2 mt-3" style="gap: 1rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.15rem; border-color: rgba(94,234,212,0.4)">
<div class="text-xs uppercase tracking-widest teal font-bold mb-3">Use cases</div>
<div class="sc-list pros" style="gap: 0.55rem">
<div class="item" style="font-size: 1.05rem">Multi-region applications</div>
<div class="item" style="font-size: 1.05rem">Regional failover</div>
<div class="item" style="font-size: 1.05rem">Gradual cluster or provider migration</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.25s; padding: 1rem 1.15rem; border-color: rgba(244,193,74,0.4)">
<div class="text-xs uppercase tracking-widest gold font-bold mb-3">Reliability practices</div>
<div class="sc-list" style="gap: 0.55rem">
<div class="item" style="font-size: 1.05rem">Health checks</div>
<div class="item" style="font-size: 1.05rem">Short TTL when changes matter</div>
<div class="item" style="font-size: 1.05rem">Keep old endpoints running</div>
<div class="item" style="font-size: 1.05rem">Use highly available regional LBs</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨DNS Load Balancing⁩ وقتی مفید است که اپلیکیشن چندمنطقه‌ای دارید، به ⁨Failover⁩ منطقه‌ای نیاز دارید، یا می‌خواهید مهاجرت تدریجی بین خوشه یا ارائه‌دهنده انجام دهید.

برای قابلیت اطمینان: ⁨Health Check⁩ بگذارید؛ وقتی تغییر مهم است ⁨TTL⁩ را کوتاه کنید—مثلاً یک یا دو روز قبل از مهاجرت برنامه‌ریزی‌شده ⁨TTL⁩ را پایین بیاورید؛ در دوره‌ی انتقال endpointهای قدیمی را روشن نگه دارید؛ و از ⁨Load Balancer⁩های منطقه‌ای با دسترسی بالا استفاده کنید.

این‌ها چک‌لیست عملی‌اند، نه جادو. لایه‌ی ⁨DNS⁩ مکمل ⁨LB⁩ منطقه‌ای است، جایگزین کامل آن نیست.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# Recap: Two Layers, Different Jobs

<div class="sc-lead"><b>DNS</b> decides at region level. <b>Regional LB</b> decides at server level.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="20" width="400" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="240" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">DNS</text>
<text x="240" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="600">Region-level decisions</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="480" y="20" width="400" height="110" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="680" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">Regional load balancer</text>
<text x="680" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="600">Server-level decisions</text>
</g>
</svg>

<div class="sc-grid-3 mt-3" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.05rem">Caching makes DNS changes gradual</div>
</div>
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.05rem">Weights shape DNS answers, not exact request counts</div>
</div>
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.05rem">Pick the right layer for each failure</div>
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی: دو لایه، دو شغل متفاوت. ⁨DNS⁩ تصمیم‌های سطح منطقه می‌گیرد؛ ⁨Load Balancer⁩ منطقه‌ای تصمیم‌های سطح سرور.

⁨Cache⁩ باعث می‌شود تغییرهای ⁨DNS⁩ تدریجی باشند، نه آنی. وزن‌ها شکل جواب‌های ⁨DNS⁩ را عوض می‌کنند، نه شمارش دقیق درخواست‌ها را.

سؤال عملی برای سناریوی شکست بعدی‌تان: آیا تصمیم درست در لایه‌ی ⁨DNS⁩ است، یا در لایه‌ی ⁨Load Balancer⁩ منطقه‌ای؟

</div>
-->
