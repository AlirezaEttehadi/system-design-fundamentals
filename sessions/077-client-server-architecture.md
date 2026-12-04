---
theme: default
title: Client-Server Architecture
info: |
  Client-Server Architecture — System Design Fundamentals, Session 77.
  A Persian-narrated educational video covering the request-response model,
  network roles (DNS, TCP, TLS, HTTPS, ports), trust boundaries, thin and
  thick clients, polling vs WebSockets, stateless servers, 1/2/3/n-tier
  designs, redundancy, latency, and security enforcement.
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
  ogTitle: Client-Server Architecture
  ogDescription: How clients and servers share work
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 77</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Client-Server<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-4 text-xl muted leading-snug">How clients and servers share work</div>
<div class="mt-6 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.14rem 0.55rem">Request → Response</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.55rem">Shared data</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.14rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Trust boundary</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
<g class="sc-in" style="--d:.08s">
  <ScGlyph kind="user" :x="70" :y="150" :scale="0.95" label="Client" :labelSize="15" />
</g>
<g class="sc-in" style="--d:.2s">
  <rect x="145" y="118" width="110" height="64" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.6" />
  <text x="200" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Network</text>
  <text x="200" y="165" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Protocol</text>
  <ScArrow :x1="98" :y1="150" :x2="145" :y2="150" color="#7dd3fc" :width="2.2" flow :gap1="28" :gap2="4" />
  <ScArrow :x1="255" :y1="150" :x2="310" :y2="150" color="#5eead4" :width="2.2" flow :gap1="4" :gap2="28" />
</g>
<g class="sc-in" style="--d:.35s">
  <ScGlyph kind="app" :x="340" :y="150" :scale="0.95" label="Server" :labelSize="15" />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هفتادوهفتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Client-Server Architecture⁩ است: اینکه کلاینت و سرور چطور کار را بین خودشان تقسیم می‌کنند.

سؤال مرکزی جلسه این است: وقتی چند دستگاه می‌خواهند از داده‌ی مشترک یک اپلیکیشن استفاده کنند، چطور این کار را قابل‌اعتماد انجام دهیم؟ در ادامه از انگیزه‌ی داده‌ی مشترک شروع می‌کنیم، چرخه‌ی ⁨Request-Response⁩ و نقش شبکه را می‌بینیم، بعد به مرز اعتماد، لایه‌بندی‌ها، مقیاس‌پذیری و امنیت می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# From One Device to Shared Data

<div class="sc-lead"><b>One device: UI + logic + data</b> → <b>Multiple devices: shared data needed</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="16" y="16" width="360" height="268" rx="18" fill="rgba(16,27,43,0.85)" stroke="#2a3f5c" stroke-width="1.8" />
    <text x="36" y="48" fill="#7dd3fc" style="font-size:14px" font-weight="800">ONE DEVICE</text>
    <rect x="70" y="78" width="250" height="170" rx="16" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" stroke-width="2" />
    <text x="195" y="118" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Local to-do app</text>
    <rect x="100" y="140" width="190" height="28" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="195" y="159" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="600">UI</text>
    <rect x="100" y="176" width="190" height="28" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="195" y="195" text-anchor="middle" fill="#a5b4fc" style="font-size:13px" font-weight="600">Logic</text>
    <rect x="100" y="212" width="190" height="28" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="195" y="231" text-anchor="middle" fill="#f4c14a" style="font-size:13px" font-weight="600">Data copy</text>
  </g>

  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="392" :y1="150" :x2="448" :y2="150" color="#f4c14a" :width="3" />
  </g>

  <g class="sc-in" style="--d:.32s">
    <rect x="464" y="16" width="440" height="268" rx="18" fill="rgba(94,234,212,0.06)" stroke="rgba(94,234,212,0.4)" stroke-width="1.8" />
    <text x="484" y="48" fill="#5eead4" style="font-size:14px" font-weight="800">MULTIPLE DEVICES</text>
    <ScGlyph kind="user" :x="520" :y="110" :scale="0.62" label="Phone" :labelSize="12" />
    <ScGlyph kind="user" :x="600" :y="110" :scale="0.62" label="Laptop" :labelSize="12" />
    <ScGlyph kind="user" :x="680" :y="110" :scale="0.62" label="Teammate" :labelSize="12" />
    <ScArrow :x1="600" :y1="145" :x2="600" :y2="190" color="#5eead4" :width="2" flow :gap1="28" :gap2="4" />
    <ScGlyph kind="app" :x="600" :y="230" :scale="0.72" label="Shared server" :labelSize="13" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک اپلیکیشن ⁨to-do list⁩ را تصور کنید که فقط روی یک دستگاه است: رابط کاربری، منطق، و داده‌ها همه محلی‌اند. برای یک نفر و یک دستگاه، این کافی است.

ولی وقتی گوشی، لپ‌تاپ، و همکار هم به همان فهرست نیاز دارند، اگر هر دستگاه کپی خودش را نگه دارد، نسخه‌ها از هم فاصله می‌گیرند و ناسازگار می‌شوند. برای همین به یک منبع مرکزی برای داده‌ی مشترک نیاز داریم—و همین انگیزه‌ی مدل ⁨Client-Server⁩ است.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Model</div>

# The Basic Client-Server Model

<div class="sc-lead"><b>Client sends request</b> · <b>Server processes request</b> · <b>Server returns response</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="70" :scale="0.58" label="Browser" :labelSize="12" />
    <ScGlyph kind="user" :x="70" :y="150" :scale="0.58" label="Mobile" :labelSize="12" />
    <ScGlyph kind="user" :x="70" :y="230" :scale="0.58" label="Desktop" :labelSize="12" />
    <text x="70" y="290" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="800">Client</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="170" y="100" width="130" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.6" />
    <text x="235" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Network</text>
    <text x="235" y="168" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Protocol</text>
    <ScArrow :x1="98" :y1="70" :x2="170" :y2="130" color="#7dd3fc" :width="1.8" :gap1="24" :gap2="4" />
    <ScArrow :x1="98" :y1="150" :x2="170" :y2="150" color="#7dd3fc" :width="1.8" flow :gap1="24" :gap2="4" />
    <ScArrow :x1="98" :y1="230" :x2="170" :y2="170" color="#7dd3fc" :width="1.8" :gap1="24" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="300" :y1="150" :x2="400" :y2="150" color="#5eead4" :width="2.2" flow label="request" :ly="-14" :labelSize="12" />
    <ScGlyph kind="app" :x="460" :y="150" :scale="0.9" label="Server" :labelSize="14" />
    <ScArrow :x1="400" :y1="175" :x2="300" :y2="175" color="#f4c14a" :width="2" dashed label="response" :ly="16" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="490" :y1="150" :x2="620" :y2="150" color="#f4c14a" :width="2" :gap1="28" :gap2="28" />
    <ScGlyph kind="db" :x="660" :y="150" :scale="0.85" label="Shared Data" :labelSize="14" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="760" y="90" width="140" height="120" rx="14" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="1.6" />
    <text x="830" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Production</text>
    <text x="830" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">many processes</text>
    <text x="830" y="178" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">behind a</text>
    <text x="830" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">load balancer</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در این مدل، ⁨Client⁩ و ⁨Server⁩ نقش‌های برنامه‌ای هستند، نه لزوماً یک گوشی و یک کامپیوتر فیزیکی. کلاینت درخواست می‌فرستد؛ سرور پردازش می‌کند و پاسخ برمی‌گرداند. بینشان ⁨Network⁩ و یک ⁨Protocol⁩ قرار دارد، و داده‌ی مشترک معمولاً پشت سرور می‌ماند.

در پروداکشن، چیزی که «سرور» می‌گوییم ممکن است چند فرایند پشت یک ⁨Load Balancer⁩ باشد، نه یک ماشین تنها. روی اسلاید چند نوع کلاینت را می‌بینید که به یک سرور و انبار داده‌ی مشترک می‌رسند.

</div>
-->

---
layout: default
class: sc
section: Request Cycle
---

<div class="sc-kicker">Request Cycle</div>

# The Request-Response Cycle

<div class="sc-lead" style="font-size:1.05rem"><b>Find server (DNS)</b> → <b>Connect</b> → <b>Send HTTP request</b> → <b>Process</b> → <b>Return HTTP response</b> → <b>Render</b></div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <ScGlyph kind="user" :x="70" :y="120" :scale="0.75" label="Browser" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="150" y="40" width="100" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="200" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">1 · DNS</text>
    <ScArrow :x1="100" :y1="100" :x2="175" :y2="90" color="#5eead4" :width="1.8" :gap1="28" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="280" y="40" width="100" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="330" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">2 · Connect</text>
    <ScArrow :x1="250" :y1="65" :x2="280" :y2="65" color="#94a3b8" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="410" y="40" width="130" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="475" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · HTTP request</text>
    <ScArrow :x1="380" :y1="65" :x2="410" :y2="65" color="#94a3b8" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="620" :y="80" :scale="0.72" label="Server" :labelSize="12" />
    <ScArrow :x1="540" :y1="65" :x2="590" :y2="70" color="#a5b4fc" :width="1.8" flow :gap2="28" />
    <text x="620" y="28" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">4 · Process</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScGlyph kind="db" :x="780" :y="80" :scale="0.65" label="Database" :labelSize="12" />
    <ScArrow :x1="650" :y1="80" :x2="750" :y2="80" color="#f4c14a" :width="1.8" both :gap="28" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="280" y="180" width="280" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
    <text x="420" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">5 · 200 OK + HTML</text>
    <text x="420" y="232" text-anchor="middle" fill="#93a6bd" style="font-size:12px">or 404 for a missing resource</text>
    <ScArrow :x1="580" :y1="110" :x2="480" :y2="180" color="#34d399" :width="1.8" :gap1="28" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="70" y="200" width="120" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="230" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">6 · Render</text>
    <ScArrow :x1="280" :y1="215" :x2="190" :y2="225" color="#7dd3fc" :width="1.8" :gap2="4" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی یک وب‌سایت را باز می‌کنید، مسیر تقریباً این‌طور است: اول با ⁨DNS⁩ نام را به آدرس پیدا می‌کنید، بعد اتصال برقرار می‌شود، درخواست ⁨HTTP⁩ فرستاده می‌شود، سرور پردازش می‌کند—گاهی با پرس‌وجو از پایگاه داده—و پاسخ ⁨HTTP⁩ برمی‌گردد؛ مثلاً ⁨200 OK + HTML⁩. مرورگر همان را ⁨Render⁩ می‌کند.

اگر منبع پیدا نشود، نمونه‌ی پاسخ در منبع همین درس ⁨404⁩ است. اسلاید بعد اجزای شبکه را جدا می‌کند تا نقش‌ها با هم قاطی نشوند.

</div>
-->

---
layout: default
class: sc
section: Network
---

<div class="sc-kicker">Network</div>

# What Makes the Request Work?

<div class="sc-lead" style="font-size:1rem">Distinct roles on the path — not interchangeable labels</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.7rem; padding:0.12rem 0.55rem">DNS</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">name → IP</div>
    <div class="sc-card-sub">Find where the server is</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.7rem; padding:0.12rem 0.55rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">TCP</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">reliable, ordered bytes</div>
    <div class="sc-card-sub">Transport for the session</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.12rem 0.55rem">TLS</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">encrypted connection</div>
    <div class="sc-card-sub">Protect data in transit</div>
  </div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.22s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.7rem; padding:0.12rem 0.55rem">HTTPS</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">HTTP + encryption</div>
    <div class="sc-card-sub">Application messages over a protected channel</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.7rem; padding:0.12rem 0.55rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Port 443</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">common HTTPS port</div>
    <div class="sc-card-sub">Where the encrypted service is typically reached</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این‌ها لایه‌های جایگزین هم نیستند؛ هر کدام کار جداگانه‌ای دارد. ⁨DNS⁩ نام را به ⁨IP⁩ تبدیل می‌کند. ⁨TCP⁩ بایت‌های قابل‌اعتماد و مرتب را جابه‌جا می‌کند. ⁨TLS⁩ اتصال را رمزنگاری می‌کند. ⁨HTTPS⁩ همان ⁨HTTP⁩ است به‌همراه رمزنگاری. و ⁨Port 443⁩ پورت رایج برای ⁨HTTPS⁩ است.

در حد مقدمه همین کافی است: بدانید جست‌وجوی نام، انتقال، رمزنگاری، پروتکل پیام، و پورت نقش‌های متفاوتی دارند و نباید به‌جای هم به‌کار برده شوند.

</div>
-->

---
layout: default
class: sc
section: Clients
---

<div class="sc-kicker">Clients</div>

# Clients Are Requesting Programs

<div class="sc-lead">A client is the program making the request.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="95" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Browser</text>
    <text x="95" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">user-facing</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="20" y="145" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="95" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Mobile app</text>
    <text x="95" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">user-facing</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="210" y="30" width="150" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
    <text x="285" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Desktop app</text>
    <text x="285" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">user-facing</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="210" y="145" width="150" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="285" y="185" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Backend</text>
    <text x="285" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service → service</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="370" :y1="75" :x2="520" :y2="145" color="#7dd3fc" :width="1.8" :gap2="4" />
    <ScArrow :x1="370" :y1="190" :x2="520" :y2="155" color="#f4c14a" :width="1.8" flow :gap2="4" />
    <ScGlyph kind="app" :x="580" :y="150" :scale="1" label="Service" :labelSize="15" />
    <rect x="700" y="110" width="200" height="80" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="800" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">Any program that</text>
    <text x="800" y="168" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">issues the request</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کلاینت الزاماً یک دستگاه یا رابط کاربری نیست. کلاینت برنامه‌ای است که درخواست را می‌فرستد. مرورگر، اپ موبایل، و اپ دسکتاپ مثال‌های آشنا هستند؛ ولی یک سرویس بک‌اند هم وقتی سرویس دیگری را صدا می‌زند، نقش کلاینت را دارد.

این نکته بعداً وقتی به ارتباط سرویس‌به‌سرویس برسیم دوباره مهم می‌شود: نقش‌ها نسبت به هر درخواست تعریف می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Trust
---

<div class="sc-kicker">Trust Boundary</div>

# Server Responsibilities and the Trust Boundary

<div class="sc-lead"><b>Manage shared data</b> · <b>Run business rules</b> · <b>Authenticate</b> · <b>Check permissions</b></div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="250" height="200" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="145" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client request</text>
    <rect x="45" y="100" width="200" height="90" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="145" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">{"productId":"laptop-15",</text>
    <text x="145" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono"> "quantity":1}</text>
    <text x="145" y="220" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Not trusted: price $1</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="270" :y1="140" :x2="360" :y2="140" color="#5eead4" :width="2.4" flow />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="370" y="40" width="300" height="200" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="520" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Server</text>
    <text x="520" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Look up current price</text>
    <text x="520" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Apply discounts</text>
    <text x="520" y="175" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Auth + permissions</text>
    <rect x="410" y="195" width="220" height="30" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
    <text x="520" y="215" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Authoritative price</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="700" y="90" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="800" y="130" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Callout</text>
    <text x="800" y="158" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">The server calculates</text>
    <text x="800" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">the authoritative price.</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرور داده‌ی مشترک را مدیریت می‌کند، قوانین کسب‌وکار را اجرا می‌کند، هویت را احراز می‌کند، و مجوزها را بررسی می‌کند. در مثال خرید، کلاینت می‌تواند ⁨productId⁩ و ⁨quantity⁩ بفرستد؛ ولی قیمت معتبر را سرور از داده‌ی خودش حساب می‌کند و تخفیف‌ها را اعمال می‌کند.

اگر کلاینت قیمت ⁨$1⁩ بفرستد، نباید به‌عنوان حقیقت پذیرفته شود. بازخورد سمت کلاینت می‌تواند مفید باشد، ولی اعتبارسنجی و اعمال نهایی روی سرور است—این همان مرز اعتماد است.

</div>
-->

---
layout: default
class: sc
section: Why Server
---

<div class="sc-kicker">Centralization</div>

# Why Centralize on the Server?

<svg viewBox="0 0 920 300" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="280" height="200" rx="16" fill="rgba(94,234,212,0.10)" stroke="#5eead4" stroke-width="1.8" />
    <text x="160" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">One source of truth</text>
    <text x="160" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Same data across</text>
    <text x="160" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">phones, laptops,</text>
    <text x="160" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">and teammates</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="320" y="30" width="280" height="200" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="460" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:17px" font-weight="800">Protected systems</text>
    <text x="460" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:17px" font-weight="800">stay behind backend</text>
    <text x="460" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">DB passwords and</text>
    <text x="460" y="175" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">private API keys stay</text>
    <text x="460" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">off the mobile app</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="30" width="280" height="200" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="760" y="80" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Update logic centrally</text>
    <text x="760" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Fix server-side rules</text>
    <text x="760" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">once for all clients</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="200" y="250" width="520" height="40" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="275" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Compatible API → old clients can keep working</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمرکز روی سرور سه فایده‌ی روشن دارد. اول، یک منبع حقیقت برای داده‌ی مشترک بین دستگاه‌ها. دوم، سیستم‌های حساس پشت بک‌اند می‌مانند؛ پس رمز پایگاه داده و کلیدهای خصوصی ⁨API⁩ نباید داخل اپ موبایل پخش شوند. سوم، منطق را یک‌جا به‌روز می‌کنید.

اگر ⁨API⁩ سازگار بماند، کلاینت‌های قدیمی هم می‌توانند کار کنند، در حالی که اصلاح قوانین سمت سرور برای همه اعمال می‌شود.

</div>
-->

---
layout: default
class: sc
section: Thin vs Thick
---

<div class="sc-kicker">Client Shape</div>

# Thin Clients and Thick Clients

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="400" height="220" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="220" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Thin client</text>
    <text x="220" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Most logic on server</text>
    <text x="220" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Server-rendered website</text>
    <text x="220" y="170" text-anchor="middle" fill="#fda4af" style="font-size:14px">More network round trips</text>
    <text x="220" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Central maintenance ↑</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="20" width="400" height="220" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="700" y="55" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Thick client</text>
    <text x="700" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">More logic on device</text>
    <text x="700" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Single-page app / video editor</text>
    <text x="700" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size:14px">More local responsiveness</text>
    <text x="700" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Client complexity ↑</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="220" y="255" width="480" height="36" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="278" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Most applications combine both</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Thin client⁩ بیشتر منطق را روی سرور می‌گذارد—مثل وب‌سایت ⁨server-rendered⁩—و معمولاً رفت‌وبرگشت شبکه‌ی بیشتری دارد، ولی نگهداری مرکزی ساده‌تر است. ⁨Thick client⁩ منطق بیشتری روی دستگاه دارد—مثل ⁨single-page app⁩ یا ویرایشگر ویدیو—و پاسخ‌گویی محلی بهتر می‌دهد، ولی پیچیدگی کلاینت بالا می‌رود.

بیشتر اپلیکیشن‌ها ترکیبی از هر دو هستند. حتی وقتی کلاینت ضخیم است، قوانین مهم مثل قیمت و مجوزها همچنان مسئولیت سرور باقی می‌مانند.

</div>
-->

---
layout: default
class: sc
section: Updates
---

<div class="sc-kicker">Server → Client</div>

# When the Server Needs to Send Updates

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="16" width="420" height="268" rx="16" fill="rgba(16,27,43,0.85)" stroke="#2a3f5c" stroke-width="1.8" />
    <text x="230" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Polling</text>
    <ScGlyph kind="user" :x="100" :y="130" :scale="0.7" label="Client" :labelSize="12" />
    <ScGlyph kind="app" :x="320" :y="130" :scale="0.7" label="Server" :labelSize="12" />
    <ScArrow :x1="130" :y1="110" :x2="290" :y2="110" color="#7dd3fc" :width="1.8" flow label="ask" :ly="-12" :labelSize="11" />
    <ScArrow :x1="130" :y1="130" :x2="290" :y2="130" color="#7dd3fc" :width="1.6" dashed />
    <ScArrow :x1="130" :y1="150" :x2="290" :y2="150" color="#7dd3fc" :width="1.6" dashed />
    <text x="230" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Client asks repeatedly</text>
    <text x="230" y="235" text-anchor="middle" fill="#fda4af" style="font-size:13px">May waste requests</text>
    <text x="230" y="260" text-anchor="middle" fill="#fda4af" style="font-size:13px">Update waits for next poll</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="16" width="420" height="268" rx="16" fill="rgba(94,234,212,0.06)" stroke="rgba(94,234,212,0.4)" stroke-width="1.8" />
    <text x="690" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">WebSocket</text>
    <ScGlyph kind="user" :x="560" :y="130" :scale="0.7" label="Client" :labelSize="12" />
    <ScGlyph kind="app" :x="780" :y="130" :scale="0.7" label="Server" :labelSize="12" />
    <ScArrow :x1="590" :y1="130" :x2="750" :y2="130" color="#5eead4" :width="2.2" both flow label="open pipe" :ly="-14" :labelSize="11" />
    <text x="690" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Client opens connection</text>
    <text x="690" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Persistent connection</text>
    <text x="690" y="260" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Either side can send</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در اپ پیام‌رسان، سرور گاهی باید به‌روزرسانی را بدون منتظر ماندن برای درخواست بعدی برساند. در ⁨Polling⁩ کلاینت مدام می‌پرسد؛ ممکن است خیلی از درخواست‌ها خالی برگردند و پیام تا دوره‌ی بعدی تأخیر بخورد.

در ⁨WebSocket⁩ هم کلاینت اتصال را باز می‌کند؛ ولی اتصال ماندگار می‌ماند و بعد از آن هر دو طرف می‌توانند پیام بفرستند. پس «پوش» سمت سرور یعنی روی اتصالی که کلاینت شروع کرده، نه اینکه سرور خودش اول به کلاینت وصل شود.

</div>
-->

---
layout: default
class: sc
section: Stateless
---

<div class="sc-kicker">Scaling</div>

# Stateless Servers Make Scaling Easier

<div class="sc-lead" style="font-size:1rem"><b>Stateless:</b> each request carries what it needs · <b>Stateful:</b> server keeps client-specific state · <b>Shared session data:</b> external store</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="120" :scale="0.75" label="Client" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="100" :y1="120" :x2="200" :y2="120" color="#7dd3fc" :width="2.2" flow :gap1="28" :gap2="28" />
    <ScGlyph kind="lb" :x="240" :y="120" :scale="0.8" label="Load balancer" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="240" :y1="120" :x2="380" :y2="55" color="#5eead4" :width="1.8" :gap="28" />
    <ScArrow :x1="240" :y1="120" :x2="380" :y2="120" color="#5eead4" :width="1.8" flow :gap="28" />
    <ScArrow :x1="240" :y1="120" :x2="380" :y2="185" color="#5eead4" :width="1.8" :gap="28" />
    <ScGlyph kind="app" :x="430" :y="55" :scale="0.68" label="App" :labelSize="12" />
    <ScGlyph kind="app" :x="430" :y="120" :scale="0.68" label="App" :labelSize="12" />
    <ScGlyph kind="app" :x="430" :y="185" :scale="0.68" label="App" :labelSize="12" />
    <text x="430" y="235" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">stateless instances</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="460" :y1="120" :x2="620" :y2="120" color="#fb7185" :width="2" both :gap="28" />
    <ScGlyph kind="cache" :x="680" :y="120" :scale="0.85" label="Session Store (Redis)" :labelSize="13" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر نشست کاربر فقط در حافظه‌ی یک سرور بماند، مسیریابی سخت می‌شود و خرابی آن سرور نشست را از بین می‌برد. الگوی منبع این است: سرورهای اپلیکیشن را ⁨stateless⁩ نگه دارید—هر درخواست آنچه لازم دارد همراهش باشد—و داده‌ی نشست مشترک را در یک انبار بیرونی مثل ⁨Redis⁩ بگذارید.

با ⁨Load Balancer⁩، درخواست‌ها می‌توانند بین چند نمونه‌ی بی‌وضعیت پخش شوند، چون وضعیت اختصاصی کلاینت روی خودِ نمونه‌ها قفل نشده است.

</div>
-->

---
layout: default
class: sc
section: 1-Tier
---

<div class="sc-kicker">Tiers · 1</div>

# 1-Tier: Everything in One Place

<div class="sc-lead">UI + business logic + data on one machine</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="260" y="20" width="400" height="200" rx="18" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" stroke-width="2" />
    <text x="460" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">One machine</text>
    <rect x="310" y="80" width="300" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="103" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">UI</text>
    <rect x="310" y="125" width="300" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="148" text-anchor="middle" fill="#a5b4fc" style="font-size:14px" font-weight="700">Business logic</text>
    <rect x="310" y="170" width="300" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="193" text-anchor="middle" fill="#f4c14a" style="font-size:14px" font-weight="700">Data storage</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="240" width="400" height="32" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="240" y="261" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Pros: simple · offline · little to operate</text>
    <rect x="480" y="240" width="400" height="32" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="680" y="261" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Cons: hard to share · hard to manage centrally · limited for many users</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در معماری ⁨1-tier⁩ همه چیز روی یک ماشین است: رابط، منطق کسب‌وکار، و داده. مثال‌های منبع: فهرست کارهای محلی، صفحه‌گسترده، یا نرم‌افزار حسابداری تک‌کاربره‌ی دسکتاپ.

مزیت‌ها سادگی، کار آفلاین، و عملیات کم است. محدودیت‌ها اشتراک سخت، مدیریت مرکزی ضعیف، و مقیاس محدود برای کاربران زیاد است. برای استفاده‌ی محلی و تک‌نفره مناسب‌تر از همکاری چندنفره است.

</div>
-->

---
layout: default
class: sc
section: 2-Tier
---

<div class="sc-kicker">Tiers · 2</div>

# 2-Tier: Client Connects Directly to the Database

<div class="sc-lead"><b>Desktop client ↔ Database server</b></div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="60" width="240" height="140" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="200" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Desktop client</text>
    <text x="200" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">UI + some rules</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="320" :y1="130" :x2="520" :y2="130" color="#fb7185" :width="2.6" both flow label="direct DB path" :ly="-16" :labelSize="13" labelColor="#fecaca" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="db" :x="620" :y="130" :scale="1" label="PostgreSQL / SQL Server" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="40" y="230" width="400" height="40" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="240" y="255" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Pros: simple for small internal systems</text>
    <rect x="480" y="230" width="400" height="40" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="680" y="255" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Risks: client credentials · duplicated rules · schema breaks</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨2-tier⁩ کلاینت دسکتاپ مستقیم به سرور پایگاه داده وصل می‌شود—مثلاً ⁨PostgreSQL⁩ یا ⁨SQL Server⁩. برای سیستم‌های داخلی کوچک و کنترل‌شده گاهی ساده‌تر است؛ ولی برای سیستم‌های رو به اینترنت عمومی معمولاً انتخاب ضعیفی است.

ریسک‌ها روشن‌اند: اعتبارنامه‌ی پایگاه روی کلاینت، تکرار قوانین کسب‌وکار در کلاینت‌ها، شکست کلاینت‌ها با تغییر ⁨schema⁩، و نگرانی‌های مقیاس. مسیر مستقیم به پایگاه را روی اسلاید به‌عنوان نگرانی امنیتی و نگه‌داری علامت زده‌ایم.

</div>
-->

---
layout: default
class: sc
section: 3-Tier
---

<div class="sc-kicker">Tiers · 3</div>

# 3-Tier: Separate Presentation, Application, and Data

<div class="sc-lead"><b>Presentation tier</b> · <b>Application tier</b> · <b>Data tier</b></div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="200" height="160" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="120" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Presentation</text>
    <text x="120" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Browser /</text>
    <text x="120" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">mobile app</text>
    <text x="120" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">View order history</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="120" :x2="300" :y2="120" color="#5eead4" :width="2.2" flow />
    <rect x="310" y="40" width="240" height="160" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="430" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <text x="430" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Authenticate /</text>
    <text x="430" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">authorize</text>
    <text x="430" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Enforce rules</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="550" :y1="120" :x2="620" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="630" y="20" width="270" height="200" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="765" y="55" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Data tier</text>
    <ScGlyph kind="db" :x="700" :y="110" :scale="0.55" label="Database" :labelSize="11" />
    <ScGlyph kind="cache" :x="780" :y="110" :scale="0.5" label="Cache" :labelSize="11" />
    <ScGlyph kind="storage" :x="765" :y="175" :scale="0.5" label="Object storage" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="120" y="235" width="680" height="36" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="258" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">View order history → authenticate / authorize → retrieve orders</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨3-tier⁩ لایه‌ی ارائه، لایه‌ی اپلیکیشن، و لایه‌ی داده جدا می‌شوند. مثال تاریخچه‌ی سفارش: کلاینت تاریخچه را می‌بیند؛ سرور احراز هویت و مجوز را اعمال می‌کند؛ بعد سفارش‌ها را از داده بازیابی می‌کند. کلاینت به پایگاه مستقیم دسترسی ندارد.

جداسازی به امنیت، نگه‌داری، و مقیاس مستقل کمک می‌کند؛ ولی قطعات متحرک بیشتر، تأخیر شبکه، و احتمال فراخوانی‌های ⁨API⁩ زیاد را هم می‌آورد. کش و ⁨object storage⁩ هم می‌توانند بخشی از لایه‌ی داده باشند.

</div>
-->

---
layout: default
class: sc
section: N-Tier
---

<div class="sc-kicker">Tiers · N</div>

# N-Tier: Add Layers When They Earn Their Cost

<div class="sc-lead">More boundaries—and more complexity</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <ScGlyph kind="user" :x="50" :y="140" :scale="0.6" label="Client" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="110" y="95" width="110" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="165" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Edge</text>
    <text x="165" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">CDN / WAF /</text>
    <text x="165" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reverse proxy</text>
    <ScArrow :x1="78" :y1="140" :x2="110" :y2="140" color="#7dd3fc" :width="1.6" :gap1="24" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="250" y="95" width="130" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="315" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">API gateway</text>
    <text x="315" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">/ BFF</text>
    <ScArrow :x1="220" :y1="140" :x2="250" :y2="140" color="#94a3b8" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="410" y="40" width="150" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="485" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Orders</text>
    <rect x="410" y="110" width="150" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="485" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Payments</text>
    <rect x="410" y="180" width="150" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="485" y="212" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Search</text>
    <text x="485" y="255" text-anchor="middle" fill="#a5b4fc" style="font-size:11px" font-weight="700">Application services</text>
    <ScArrow :x1="380" :y1="140" :x2="410" :y2="140" color="#94a3b8" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="queue" :x="640" :y="80" :scale="0.55" label="Queues" :labelSize="11" />
    <ScGlyph kind="worker" :x="640" :y="170" :scale="0.55" label="Workers" :labelSize="11" />
    <text x="640" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">email / reports</text>
    <ScArrow :x1="560" :y1="100" :x2="610" :y2="80" color="#d8b4fe" :width="1.5" :gap2="24" />
    <ScArrow :x1="560" :y1="160" :x2="610" :y2="170" color="#34d399" :width="1.5" :gap2="24" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScGlyph kind="db" :x="800" :y="100" :scale="0.55" label="Data" :labelSize="11" />
    <ScGlyph kind="storage" :x="800" :y="180" :scale="0.5" label="systems" :labelSize="11" />
    <ScArrow :x1="670" :y1="140" :x2="770" :y2="140" color="#f4c14a" :width="1.5" :gap="24" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨N-tier⁩ لایه‌های بیشتری اضافه می‌کند وقتی هزینه را جبران کنند: مقیاس، امنیت، بارهای تخصصی، یا مرز تیم‌ها. مثال‌ها: لبه‌ی ⁨CDN / WAF / reverse proxy⁩، ⁨API gateway / BFF⁩، سرویس‌های سفارش و پرداخت و جستجو، صف و ⁨worker⁩ برای ایمیل یا گزارش، و سیستم‌های داده.

هر مرز جدید پیچیدگی عملیاتی، اشکال‌زدایی سخت‌تر، تأخیر بیشتر، و نیاز به قرارداد ⁨API⁩ دقیق و سازگاری عقب‌رو می‌آورد. لایه‌ها را وقتی اضافه کنید که واقعاً ارزش‌شان را داشته باشند.

</div>
-->

---
layout: default
class: sc
section: Redundancy
---

<div class="sc-kicker">Resilience</div>

# Redundancy Reduces Single Points of Failure

<div class="sc-lead" style="font-size:1rem"><b>Multiple app instances</b> · <b>Load balancer checks health</b> · <b>Database replica / failover</b> · <b>Shared components also need redundancy</b></div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="60" :y="120" :scale="0.65" label="Client" :labelSize="12" />
    <ScArrow :x1="90" :y1="120" :x2="180" :y2="120" color="#7dd3fc" :width="2" flow :gap1="24" :gap2="24" />
    <ScGlyph kind="lb" :x="220" :y="120" :scale="0.7" label="LB + health" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="120" :x2="360" :y2="55" color="#5eead4" :width="1.8" :gap="24" />
    <ScArrow :x1="220" :y1="120" :x2="360" :y2="120" color="#5eead4" :width="1.8" flow :gap="24" />
    <ScArrow :x1="220" :y1="120" :x2="360" :y2="185" color="#475a73" :width="1.6" dashed :gap="24" />
    <ScGlyph kind="app" :x="400" :y="55" :scale="0.62" label="App · ok" :labelSize="11" />
    <ScGlyph kind="app" :x="400" :y="120" :scale="0.62" label="App · ok" :labelSize="11" />
    <ScGlyph kind="app" :x="400" :y="185" :scale="0.62" state="hot" label="App · down" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="430" :y1="90" :x2="560" :y2="100" color="#f4c14a" :width="1.6" :gap="24" />
    <ScGlyph kind="db" :x="620" :y="90" :scale="0.7" label="Primary DB" :labelSize="12" />
    <ScArrow :x1="620" :y1="120" :x2="620" :y2="175" color="#34d399" :width="1.6" dashed label="replica" :lx="40" :ly="0" :labelSize="11" />
    <ScGlyph kind="db" :x="620" :y="210" :scale="0.65" label="Failover replica" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="720" y="80" width="180" height="100" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="810" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Also redundant:</text>
    <text x="810" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">load balancer</text>
    <text x="810" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">cache · queue</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید سرور تحویل غذا از کار بیفتد. با چند نمونه‌ی اپ و بررسی سلامت در ⁨Load Balancer⁩، ترافیک روی نمونه‌های سالم ادامه پیدا می‌کند. برای داده هم ⁨replica⁩ و ⁨failover⁩ کمک می‌کند.

نکته‌ی مهم: خودِ ⁨Load Balancer⁩، کش، یا صف هم اگر تنها باشند می‌توانند نقطه‌ی شکست واحد شوند و به افزونگی نیاز دارند. از دید کلاینت، همچنان یک سرویس منطقی دیده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Networks</div>

# Networks Add Latency and Dependency

<div class="sc-lead" style="font-size:1.05rem"><b>5 sequential requests × 250 ms each &gt; 1 second</b></div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">SEQUENTIAL ROUND TRIPS</text>
    <rect x="40" y="60" width="140" height="28" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="110" y="79" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req 1 · 250 ms</text>
    <rect x="200" y="60" width="140" height="28" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="270" y="79" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req 2 · 250 ms</text>
    <rect x="360" y="60" width="140" height="28" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="430" y="79" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req 3 · 250 ms</text>
    <rect x="520" y="60" width="140" height="28" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="590" y="79" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req 4 · 250 ms</text>
    <rect x="680" y="60" width="140" height="28" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="750" y="79" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req 5 · 250 ms</text>
    <rect x="40" y="110" width="780" height="36" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="430" y="133" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Total wait &gt; 1 second · illustrative example, not a universal benchmark</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="175" width="260" height="80" rx="14" fill="rgba(52,211,153,0.10)" stroke="#34d399" />
    <text x="170" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Local caching</text>
    <text x="170" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reuse loaded content</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="330" y="175" width="260" height="80" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">CDNs</text>
    <text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Closer static assets</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="620" y="175" width="260" height="80" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="750" y="210" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Fewer round trips</text>
    <text x="750" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Design leaner APIs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

محاسبه‌ی ⁨۵ × ۲۵۰ میلی‌ثانیه⁩ در منبع یک مثال آموزشی است، نه معیار جهانی. وقتی درخواست‌ها پشت‌سرهم باشند، تأخیر شبکه جمع می‌شود و از یک ثانیه هم بیشتر می‌شود. قطع اتصال هم وابستگی به شبکه را برجسته می‌کند.

کاهش اثر: کش محلی برای محتوای قبلاً بارگذاری‌شده، سرو کردن دارایی‌های ایستا از ⁨CDN⁩ نزدیک‌تر، و طراحی ⁨API⁩ طوری که رفت‌وبرگشت‌های متوالی غیرضروری کمتر شود.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security</div>

# Security Is Enforced Across the Trust Boundary

<div class="sc-lead"><b>Authentication: who are you?</b> · <b>Authorization: what may you do?</b> · <b>Input validation</b> · <b>HTTPS in transit</b></div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="200" height="160" rx="16" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="120" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Client</text>
    <text x="120" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">UI can hide a button</text>
    <text x="120" y="155" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">not access control</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="250" y="20" width="24" height="200" rx="8" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <text x="262" y="250" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Trust</text>
    <text x="262" y="268" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">boundary</text>
    <ScArrow :x1="220" :y1="120" :x2="250" :y2="120" color="#7dd3fc" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="300" y="40" width="360" height="160" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="480" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Server-side checks</text>
    <text x="480" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Authenticate · Authorize</text>
    <text x="480" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Validate input</text>
    <text x="480" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">HTTPS protects transit</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="660" :y1="120" :x2="740" :y2="120" color="#f4c14a" :width="2" :gap2="24" />
    <ScGlyph kind="db" :x="800" :y="120" :scale="0.75" label="Protected data" :labelSize="12" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کد کلاینت—حتی در اپ رسمی—قابل بررسی یا تغییر است. پس مخفی کردن یک دکمه کنترل دسترسی نیست. ⁨Authentication⁩ می‌پرسد کیستی؛ ⁨Authorization⁩ می‌پرسد چه کاری مجاز است؛ ⁨Input validation⁩ ورودی را بررسی می‌کند؛ و ⁨HTTPS⁩ داده را در مسیر محافظت می‌کند.

اعمال واقعی دسترسی باید روی سرور و پس از عبور از مرز اعتماد باشد، نه با تکیه بر ظاهر رابط کاربری.

</div>
-->

---
layout: default
class: sc
section: Roles
---

<div class="sc-kicker">Roles</div>

# Client and Server Are Roles, Not Permanent Labels

<div class="sc-lead"><b>Order Service</b> → <b>Payment Service</b> → <b>Fraud Detection Service</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="200" height="100" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="140" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Order Service</text>
    <text x="140" y="150" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="700">client</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="240" :y1="120" :x2="330" :y2="120" color="#5eead4" :width="2.2" flow label="charge" :ly="-14" :labelSize="12" />
    <rect x="340" y="80" width="220" height="100" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="450" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Payment Service</text>
    <text x="450" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">server · then client</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="560" :y1="120" :x2="650" :y2="120" color="#f4c14a" :width="2.2" flow label="risk check" :ly="-14" :labelSize="12" />
    <rect x="660" y="80" width="220" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="770" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Fraud Detection</text>
    <text x="770" y="150" text-anchor="middle" fill="#f4c14a" style="font-size:13px" font-weight="700">server</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="160" y="220" width="600" height="40" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="245" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Same idea: websites · database clients · email clients</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Payment Service⁩ برای درخواست شارژ از ⁨Order Service⁩ نقش سرور را دارد؛ بعد برای بررسی ریسک، خودش کلاینت ⁨Fraud Detection Service⁩ می‌شود. پس کلاینت و سرور برچسب دائمی نیستند؛ نقش نسبت به هر تعامل‌اند.

همین الگو را در وب‌سایت‌ها، کلاینت‌های پایگاه داده، و کلاینت‌های ایمیل هم می‌بینید: یک جزء می‌تواند برای یک درخواست سرور باشد و در تعامل بعدی کلاینت.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision</div>

# When Does Client-Server Fit?

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="420" height="200" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="230" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Good fit</text>
    <text x="230" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Shared data</text>
    <text x="230" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Common rules</text>
    <text x="230" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Multiple users / devices</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="420" height="200" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="690" y="60" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Plan for</text>
    <text x="690" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Scaling</text>
    <text x="690" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Availability</text>
    <text x="690" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Network dependency</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="240" width="680" height="40" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="265" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Monoliths, microservices, and serverless can all use the client-server model</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی داده‌ی مشترک، قوانین یکسان، و چند کاربر یا دستگاه دارید، مدل ⁨Client-Server⁩ معمولاً خوب می‌نشیند. در عوض باید برای مقیاس‌پذیری، دسترس‌پذیری، و وابستگی به شبکه برنامه داشته باشید.

طبق بیان منبع، ⁨Monolith⁩، ⁨Microservices⁩، و ⁨Serverless⁩ همگی می‌توانند روی همین مدل کلاینت-سرور بنا شوند؛ فقط سازمان‌دهی سمت سرور فرق می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Takeaways</div>

# Recap: Follow the Request, the Data, and the Trust Boundary

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Clients request</text>
    <text x="120" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">programs that ask</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="220" :y1="80" :x2="270" :y2="80" color="#94a3b8" :width="1.8" />
    <rect x="280" y="30" width="240" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Servers enforce</text>
    <text x="400" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">and respond</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="520" :y1="80" :x2="570" :y2="80" color="#94a3b8" :width="1.8" />
    <rect x="580" y="30" width="150" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="655" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Tiers separate</text>
    <text x="655" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">responsibilities</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="730" :y1="80" :x2="770" :y2="80" color="#94a3b8" :width="1.8" />
    <rect x="780" y="30" width="120" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="840" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Redundancy</text>
    <text x="840" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">&amp; caching</text>
    <text x="840" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">trade-offs</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="180" y="160" width="560" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.6" />
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Closing question</text>
    <text x="460" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Where should each responsibility live?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی بدون مطلب جدید: کلاینت‌ها درخواست می‌دهند؛ سرورها اعمال می‌کنند و پاسخ می‌دهند؛ لایه‌ها مسئولیت‌ها را جدا می‌کنند؛ افزونگی و کش با مبادله‌های شبکه و مقیاس روبه‌رو می‌شوند. همیشه درخواست، داده، و مرز اعتماد را دنبال کنید.

سؤال پایانی برای یک اپ مشترک بین دستگاه‌ها: رابط، قوانین کسب‌وکار، داده‌ی معتبر، و بررسی‌های امنیتی هر کدام کجا باید زندگی کنند؟ ممنون که تا پایان همراه بودید.

</div>
-->
