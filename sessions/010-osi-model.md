---
theme: default
title: The OSI Model
info: |
  The OSI Model — System Design Fundamentals, Session 10.
  A Persian-narrated educational video breaking down network communication into 7 layers, covering encapsulation, all 7 layers, system design components at Layer 7, tracing a full HTTPS request end-to-end, OSI vs TCP/IP, and troubleshooting by layer.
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
  ogTitle: The OSI Model
  ogDescription: Breaking Down Network Communication into 7 Layers
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 47%">
<div class="sc-kicker">System Design Fundamentals · Session 10</div>
<h1 style="font-size: 3.7rem; line-height: 1.02">The OSI Model</h1>
<div class="mt-3 text-xl muted leading-snug">Breaking Down Network Communication into 7 Layers</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Modular stack</span>
<span style="color: #d5e0ee">Splits complex networking into clear responsibilities</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Request path</span>
<span style="color: #d5e0ee">Wi-Fi / Ethernet → Routers (IP) → TCP → Server (HTTP)</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Mental model</span>
<span style="color: #d5e0ee">Helps design systems and diagnose network failures</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="14" y="34" width="118" height="118" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="73" :y="82" :scale="0.78" label="Client Laptop" :labelSize="12.5" />
<text x="73" y="142" text-anchor="middle" fill="#7dd3fc" style="font-size: 10.5px" font-weight="700">Wi-Fi / Ethernet</text>
</g>

<g class="sc-in" style="--d:.2s">
<ScArrow :x1="136" :y1="93" :x2="180" :y2="93" color="#5eead4" :width="2.4" flow />
<rect x="184" y="34" width="112" height="118" rx="16" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="lb" :x="240" :y="82" :scale="0.78" label="Routers" :labelSize="12.5" />
<text x="240" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 10.5px" font-weight="700">IP Routing</text>
</g>

<g class="sc-in" style="--d:.3s">
<ScArrow :x1="300" :y1="93" :x2="344" :y2="93" color="#f4c14a" :width="2.4" flow />
<rect x="348" y="34" width="118" height="118" rx="16" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<ScGlyph kind="app" :x="407" :y="82" :scale="0.78" label="Server" :labelSize="12.5" />
<text x="407" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size: 10.5px" font-weight="700">HTTP Service</text>
</g>

<!-- Transport connection arc -->
<g class="sc-in" style="--d:.45s">
<path d="M73 160 Q240 228 407 160" fill="none" stroke="#f4c14a" stroke-width="2.4" stroke-dasharray="6 5" />
<rect x="174" y="182" width="132" height="26" rx="13" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.5" />
<text x="240" y="199" text-anchor="middle" fill="#fde68a" style="font-size: 11.5px" font-weight="700">TCP Connection</text>
</g>

<!-- 7-layer mini bar -->
<g class="sc-in" style="--d:.6s">
<rect x="14" y="236" width="452" height="82" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="258" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px" font-weight="700" letter-spacing="1.4">SEVEN MODULAR LAYERS</text>
<rect x="28" y="270" width="56" height="32" rx="8" fill="rgba(165,180,252,0.18)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="56" y="290" text-anchor="middle" fill="#e0e7ff" style="font-size: 11px" font-weight="700">L7 App</text>
<rect x="90" y="270" width="56" height="32" rx="8" fill="rgba(216,180,254,0.16)" stroke="#d8b4fe" stroke-width="1.4" />
<text x="118" y="290" text-anchor="middle" fill="#f3e8ff" style="font-size: 11px" font-weight="700">L6 Pres</text>
<rect x="152" y="270" width="56" height="32" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.4" />
<text x="180" y="290" text-anchor="middle" fill="#ffe4e6" style="font-size: 11px" font-weight="700">L5 Sess</text>
<rect x="214" y="270" width="56" height="32" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="242" y="290" text-anchor="middle" fill="#fef3c7" style="font-size: 11px" font-weight="700">L4 Trans</text>
<rect x="276" y="270" width="56" height="32" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.4" />
<text x="304" y="290" text-anchor="middle" fill="#ccfbf1" style="font-size: 11px" font-weight="700">L3 Net</text>
<rect x="338" y="270" width="56" height="32" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="366" y="290" text-anchor="middle" fill="#e0f2fe" style="font-size: 11px" font-weight="700">L2 Link</text>
<rect x="400" y="270" width="54" height="32" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.4" />
<text x="427" y="290" text-anchor="middle" fill="#d1fae5" style="font-size: 11px" font-weight="700">L1 Phys</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی دهم از مجموعه‌ی System Design Fundamentals. توی این جلسه می‌خوایم سراغ یکی از پایه‌ای‌ترین مدل‌های ذهنی توی دنیای شبکه و طراحی سیستم بریم: OSI Model.

هر بار که شما از روی لپ‌تاپ یا گوشی‌تون یک درخواست ساده به یک وب‌سایت یا API می‌فرستید، پشت صحنه یک مسیر پیچیده طی می‌شه. داده اول از طریق Wi-Fi یا کابل Ethernet از دستگاه شما خارج می‌شه، بعد از طریق چند تا Router و با کمک آدرس‌های IP مسیرش رو توی اینترنت پیدا می‌کنه، یک اتصال TCP مطمئن بین دستگاه شما و سرور برقرار می‌شه و در نهایت درخواست HTTP به دست سرور می‌رسه.

اگه بخوایم همه‌ی این اتفاق‌ها رو یک‌جا و به شکل یک توده‌ی درهم‌تنیده بررسی کنیم، هم طراحی سیستم سخت می‌شه و هم عیب‌یابی. به همین دلیل OSI Model میاد این ارتباط پیچیده رو به ۷ لایه‌ی مجزا و ماژولار تقسیم می‌کنه. توی این ویدیو قراره تک‌تک این ۷ لایه رو ببینیم، بفهمیم Encapsulation چطور کار می‌کنه، یک درخواست واقعی رو قدم‌به‌قدم از کلاینت تا سرور دنبال کنیم، مقایسه‌ش رو با مدل TCP/IP ببینیم و در نهایت یاد بگیریم چطور ازش برای Troubleshooting استفاده کنیم.

</div>
-->

---
layout: default
class: sc
section: Overview
---

<div class="sc-kicker">The Big Picture</div>

# The 7 Layers of the OSI Model

<div class="sc-lead">Each layer provides a service to the layer above and relies on the layer below.</div>

<div class="flex items-center gap-6 mt-1">
<div style="flex: 1.45">
<svg viewBox="0 0 580 344" class="sc-svg">
<!-- Layer 7 -->
<rect x="8" y="6" width="564" height="42" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="34" y="32" fill="#c7d2fe" style="font-size: 14px" font-weight="800" class="sc-mono">L7</text>
<text x="74" y="32" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Application</text>
<text x="556" y="31" text-anchor="end" fill="#c7d2fe" style="font-size: 12.5px" font-weight="600">HTTP · HTTPS · DNS · WebSocket · gRPC</text>

<!-- Layer 6 -->
<rect x="8" y="54" width="564" height="42" rx="10" fill="rgba(216,180,254,0.13)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="34" y="80" fill="#e9d5ff" style="font-size: 14px" font-weight="800" class="sc-mono">L6</text>
<text x="74" y="80" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Presentation</text>
<text x="556" y="79" text-anchor="end" fill="#e9d5ff" style="font-size: 12.5px" font-weight="600">JSON · Protobuf · gzip · Brotli · UTF-8 · TLS</text>

<!-- Layer 5 -->
<rect x="8" y="102" width="564" height="42" rx="10" fill="rgba(251,113,133,0.13)" stroke="#fb7185" stroke-width="1.8" />
<text x="34" y="128" fill="#fecdd3" style="font-size: 14px" font-weight="800" class="sc-mono">L5</text>
<text x="74" y="128" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Session</text>
<text x="556" y="127" text-anchor="end" fill="#fecdd3" style="font-size: 12.5px" font-weight="600">Create, maintain &amp; close sessions</text>

<!-- Layer 4 -->
<rect x="8" y="150" width="564" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="34" y="176" fill="#fde68a" style="font-size: 14px" font-weight="800" class="sc-mono">L4</text>
<text x="74" y="176" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Transport</text>
<text x="556" y="175" text-anchor="end" fill="#fde68a" style="font-size: 12.5px" font-weight="600">TCP · UDP · Port numbers · Segments</text>

<!-- Layer 3 -->
<rect x="8" y="198" width="564" height="42" rx="10" fill="rgba(94,234,212,0.13)" stroke="#5eead4" stroke-width="1.8" />
<text x="34" y="224" fill="#99f6e4" style="font-size: 14px" font-weight="800" class="sc-mono">L3</text>
<text x="74" y="224" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Network</text>
<text x="556" y="223" text-anchor="end" fill="#99f6e4" style="font-size: 12.5px" font-weight="600">IP addresses · Packets · Routers</text>

<!-- Layer 2 -->
<rect x="8" y="246" width="564" height="42" rx="10" fill="rgba(125,211,252,0.13)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="34" y="272" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">L2</text>
<text x="74" y="272" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Data Link</text>
<text x="556" y="271" text-anchor="end" fill="#bae6fd" style="font-size: 12.5px" font-weight="600">MAC addresses · Frames · Switches</text>

<!-- Layer 1 -->
<rect x="8" y="294" width="564" height="42" rx="10" fill="rgba(52,211,153,0.13)" stroke="#34d399" stroke-width="1.8" />
<text x="34" y="320" fill="#a7f3d0" style="font-size: 14px" font-weight="800" class="sc-mono">L1</text>
<text x="74" y="320" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Physical</text>
<text x="556" y="319" text-anchor="end" fill="#a7f3d0" style="font-size: 12.5px" font-weight="600">Raw bits · Ethernet · Fiber · Wi-Fi</text>
</svg>
</div>

<div style="flex: 0.72" class="flex flex-col gap-3">
<div class="sc-card">
<div class="sc-card-title" style="font-size: 1.15rem; color: #f4c14a">Layered Contract</div>
<div class="sc-card-sub" style="font-size: 0.92rem; line-height: 1.45">
Each layer focuses on one job, exposes a clean service upward, and delegates lower-level details downward.
</div>
</div>

<div class="sc-card">
<div class="sc-card-title" style="font-size: 1.15rem; color: #5eead4">Two Directions</div>
<div class="sc-card-sub" style="font-size: 0.92rem; line-height: 1.45">
<b>Sending:</b> L7 → L1 (top-down)<br/>
<b>Receiving:</b> L1 → L7 (bottom-up)
</div>
</div>

<div class="sc-card">
<div class="sc-card-title" style="font-size: 1.15rem; color: #a5b4fc">Why It Matters</div>
<div class="sc-card-sub" style="font-size: 0.92rem; line-height: 1.45">
Application code sends HTTP without worrying about Wi-Fi radio waves or router hops.
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

اینجا کل تصویر ۷ لایه‌ی OSI Model رو کنار هم می‌بینیم، از بالا به پایین:
لایه‌ی ۷ یعنی Application، لایه‌ی ۶ Presentation، لایه‌ی ۵ Session، لایه‌ی ۴ Transport، لایه‌ی ۳ Network، لایه‌ی ۲ Data Link و در نهایت لایه‌ی ۱ Physical.

قانون اصلی توی این معماری خیلی ساده ولی فوق‌العاده قدرتمنده: هر لایه یک سرویس مشخص به لایه‌ی بالایی خودش ارائه می‌ده و برای انجام کارش به لایه‌ی پایینی تکیه می‌کنه.

به همین خاطره که وقتی شما توی کدتون یک درخواست HTTP می‌فرستید، اصلاً لازم نیست نگران این باشید که این داده قراره روی موج رادیویی Wi-Fi منتقل بشه یا پالس نوری فیبر نوری، یا از کدوم Router ها رد بشه. هر لایه فقط مسئولیت خودش رو می‌شناسه.

وقتی داده رو می‌فرستیم، از لایه‌ی ۷ حرکت می‌کنه به سمت لایه‌ی ۱؛ و وقتی به مقصد می‌رسه، دقیقاً برعکس از لایه‌ی ۱ بالا میاد تا به لایه‌ی ۷ برسه. حالا بیاید ببینیم توی این حرکت به سمت پایین دقیقاً چه اتفاقی برای داده می‌افته.

</div>
-->

---
layout: default
class: sc
section: Core Principle
---

<div class="sc-kicker">Core Principle</div>

# Encapsulation &amp; De-encapsulation

<div class="sc-lead">As data moves down the stack, each layer wraps it with its own header.</div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- L7 -->
<text x="12" y="34" fill="#c7d2fe" style="font-size: 13px" font-weight="800" class="sc-mono">L7 Application</text>
<rect x="400" y="12" width="210" height="36" rx="8" fill="rgba(165,180,252,0.22)" stroke="#a5b4fc" stroke-width="2" />
<text x="505" y="35" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">HTTP Request Data</text>
<text x="898" y="34" text-anchor="end" fill="#93a6bd" style="font-size: 12.5px" font-weight="600">Application payload</text>

<!-- L4 -->
<g v-click="1">
<text x="12" y="88" fill="#fde68a" style="font-size: 13px" font-weight="800" class="sc-mono">L4 Transport</text>
<rect x="310" y="66" width="90" height="36" rx="8" fill="rgba(244,193,74,0.24)" stroke="#f4c14a" stroke-width="2" />
<text x="355" y="89" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="700">TCP Hdr</text>
<rect x="400" y="66" width="210" height="36" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="505" y="89" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">HTTP Data</text>
<text x="898" y="88" text-anchor="end" fill="#fde68a" style="font-size: 13px" font-weight="700">TCP Segment</text>
</g>

<!-- L3 -->
<g v-click="2">
<text x="12" y="142" fill="#99f6e4" style="font-size: 13px" font-weight="800" class="sc-mono">L3 Network</text>
<rect x="220" y="120" width="90" height="36" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2" />
<text x="265" y="143" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="700">IP Hdr</text>
<rect x="310" y="120" width="90" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<text x="355" y="143" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="600">TCP Hdr</text>
<rect x="400" y="120" width="210" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="505" y="143" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">HTTP Data</text>
<text x="898" y="142" text-anchor="end" fill="#99f6e4" style="font-size: 13px" font-weight="700">IP Packet</text>
</g>

<!-- L2 -->
<g v-click="3">
<text x="12" y="196" fill="#bae6fd" style="font-size: 13px" font-weight="800" class="sc-mono">L2 Data Link</text>
<rect x="130" y="174" width="90" height="36" rx="8" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" stroke-width="2" />
<text x="175" y="197" text-anchor="middle" fill="#bae6fd" style="font-size: 12.5px" font-weight="700">Eth Hdr</text>
<rect x="220" y="174" width="90" height="36" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.6" />
<text x="265" y="197" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="600">IP Hdr</text>
<rect x="310" y="174" width="90" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.6" />
<text x="355" y="197" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="600">TCP Hdr</text>
<rect x="400" y="174" width="210" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="505" y="197" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">HTTP Data</text>
<rect x="610" y="174" width="66" height="36" rx="8" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" stroke-width="2" />
<text x="643" y="197" text-anchor="middle" fill="#bae6fd" style="font-size: 12.5px" font-weight="700">FCS</text>
<text x="898" y="196" text-anchor="end" fill="#bae6fd" style="font-size: 13px" font-weight="700">Ethernet Frame</text>
</g>

<!-- L1 -->
<g v-click="4">
<text x="12" y="246" fill="#a7f3d0" style="font-size: 13px" font-weight="800" class="sc-mono">L1 Physical</text>
<rect x="130" y="224" width="546" height="32" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="403" y="245" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700" class="sc-mono">01011001 11001010 00110111 10100101 01101100 ...</text>
<text x="898" y="245" text-anchor="end" fill="#a7f3d0" style="font-size: 12.5px" font-weight="700">Bits on the wire</text>
</g>
</svg>

<div v-click="4" class="sc-grid-2 mt-2">
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #5eead4">De-encapsulation at the Receiver</div>
<div class="sc-card-sub" style="font-size: 0.9rem">The receiving device strips each header in reverse order until only the HTTP request remains.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #f4c14a">Intermediate Routers Stop at Layer 3</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Routers only unwrap up to the IP Packet to route it — they do not open Layer 4 or Layer 7.</div>
</div>
</div>

<!--
<div dir="rtl">

یکی از مهم‌ترین مفاهیمی که باید توی OSI Model بشناسید، Encapsulation هست. وقتی داده از لایه‌ی بالا به سمت پایین حرکت می‌کنه، هر لایه مثل یک پاکت، یک Header مخصوص به خودش رو دور داده‌ی لایه‌ی قبلی می‌پیچه.

بیایید قدم‌به‌قدم ببینیم: توی لایه‌ی ۷ ما یک درخواست HTTP داریم. این داده می‌ره به لایه‌ی ۴ و یک TCP Header بهش اضافه می‌شه؛ حالا بهش می‌گیم TCP Segment.

بعد وارد لایه‌ی ۳ می‌شه و یک IP Header دورش قرار می‌گیره؛ اینجا تبدیل می‌شه به IP Packet.

در مرحله‌ی بعد توی لایه‌ی ۲ یک Ethernet Header اولش و یک FCS آخرش اضافه می‌شه و تبدیل می‌شه به Ethernet Frame.

و در نهایت توی لایه‌ی ۱، کل این Frame به شکل بیت‌های صفر و یک، از طریق سیگنال الکتریکی، نوری یا رادیویی روی بستر فیزیکی فرستاده می‌شه.

سمت گیرنده دقیقاً برعکس همین کار انجام می‌شه که بهش می‌گیم De-encapsulation؛ یعنی هر لایه Header خودش رو می‌خونه و برمی‌داره تا در نهایت درخواست HTTP خالص به اپلیکیشن برسه. یک نکته‌ی خیلی مهم هم اینه که Router های وسط راه فقط تا لایه‌ی ۳ بالا میان تا آدرس IP رو ببینن و اصلاً کاری به محتوای لایه‌ی ۴ یا ۷ ندارن.

</div>
-->

---
layout: default
class: sc
section: Bottom Layers
---

<div class="sc-kicker">Layer 1</div>

# Layer 1 — Physical Layer

<div class="sc-lead">Moves raw bits (0s and 1s) between devices over a physical medium.</div>

<svg viewBox="0 0 920 228" class="sc-svg mt-1">
<!-- Left bitstream source -->
<rect x="14" y="54" width="142" height="120" rx="16" fill="rgba(16,27,43,0.92)" stroke="#34d399" stroke-width="2" />
<text x="85" y="84" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800" letter-spacing="1.2">RAW BITSTREAM</text>
<text x="85" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800" class="sc-mono">01011010</text>
<text x="85" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700" class="sc-mono">11001001</text>

<!-- Channel 1: Ethernet -->
<rect x="210" y="10" width="500" height="60" rx="14" fill="rgba(21,35,56,0.9)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="232" y="35" fill="#bae6fd" style="font-size: 14px" font-weight="700">Ethernet Cable</text>
<text x="232" y="54" fill="#93a6bd" style="font-size: 11.5px">Electrical signals over copper wire</text>
<path d="M460 50 H482 V24 H508 V50 H534 V24 H560 V50 H586 V24 H612 V50 H638 V24 H664 V50 H686" fill="none" stroke="#7dd3fc" stroke-width="2.4" stroke-linejoin="round" />

<!-- Channel 2: Fiber-Optic -->
<rect x="210" y="84" width="500" height="60" rx="14" fill="rgba(21,35,56,0.9)" stroke="#f4c14a" stroke-width="1.8" />
<text x="232" y="109" fill="#fde68a" style="font-size: 14px" font-weight="700">Fiber-Optic Cable</text>
<text x="232" y="128" fill="#93a6bd" style="font-size: 11.5px">Light pulses traveling through glass fiber</text>
<line x1="460" y1="114" x2="688" y2="114" stroke="rgba(244,193,74,0.28)" stroke-width="6" stroke-linecap="round" />
<circle cx="484" cy="114" r="6" fill="#f4c14a" />
<circle cx="524" cy="114" r="6" fill="#f4c14a" />
<circle cx="576" cy="114" r="6" fill="#f4c14a" />
<circle cx="614" cy="114" r="6" fill="#f4c14a" />
<circle cx="662" cy="114" r="6" fill="#f4c14a" />

<!-- Channel 3: Wi-Fi -->
<rect x="210" y="158" width="500" height="60" rx="14" fill="rgba(21,35,56,0.9)" stroke="#5eead4" stroke-width="1.8" />
<text x="232" y="183" fill="#99f6e4" style="font-size: 14px" font-weight="700">Wireless Wi-Fi</text>
<text x="232" y="202" fill="#93a6bd" style="font-size: 11.5px">Radio signals transmitted through the air</text>
<path d="M460 188 Q476 164 492 188 T524 188 T556 188 T588 188 T620 188 T652 188 T684 188" fill="none" stroke="#5eead4" stroke-width="2.4" />

<!-- Arrows left & right -->
<ScArrow :x1="158" :y1="82" :x2="206" :y2="40" color="#7dd3fc" :width="2" />
<ScArrow :x1="158" :y1="114" :x2="206" :y2="114" color="#f4c14a" :width="2" />
<ScArrow :x1="158" :y1="146" :x2="206" :y2="188" color="#5eead4" :width="2" />

<ScArrow :x1="714" :y1="40" :x2="762" :y2="82" color="#7dd3fc" :width="2" />
<ScArrow :x1="714" :y1="114" :x2="762" :y2="114" color="#f4c14a" :width="2" />
<ScArrow :x1="714" :y1="188" :x2="762" :y2="146" color="#5eead4" :width="2" />

<!-- Right receiver -->
<rect x="764" y="54" width="142" height="120" rx="16" fill="rgba(16,27,43,0.92)" stroke="#34d399" stroke-width="2" />
<text x="835" y="84" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800" letter-spacing="1.2">RECEIVED BITS</text>
<text x="835" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800" class="sc-mono">01011010</text>
<text x="835" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700" class="sc-mono">11001001</text>
</svg>

<div class="sc-grid-2 mt-3">
<div class="sc-card" style="padding: 0.75rem 1.05rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #34d399">Core Responsibility</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Translating binary 0s and 1s into physical signals and moving them across cables, fiber, or air.</div>
</div>
<div class="sc-card" style="padding: 0.75rem 1.05rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #f4c14a">System Design Context</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Managed by cloud infrastructure and hardware vendors — the physical foundation of every transfer.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا بیایید از پایین‌ترین لایه شروع کنیم: لایه‌ی ۱ یا Physical Layer.

نقش این لایه خیلی مشخصه: جابه‌جا کردن بیت‌های خام، یعنی همون صفرها و یک‌ها، بین دو دستگاه روی یک بستر فیزیکی. لایه‌ی فیزیکی هیچ درکی از اینکه این بیت‌ها یک درخواست HTTP هستن یا یک عکس نداره؛ فقط سیگنال می‌فرسته و سیگنال می‌گیره.

بسته به نوع بستر فیزیکی، این بیت‌ها به شکل‌های مختلفی منتقل می‌شن: روی کابل Ethernet به صورت سیگنال‌های الکتریکی، روی کابل فیبر نوری یا Fiber-Optic به صورت پالس‌های نور، و روی شبکه‌ی بی‌سیم Wi-Fi به صورت امواج رادیویی.

از دید System Design، ما معمولاً به عنوان مهندس نرم‌افزار مستقیماً با لایه‌ی ۱ سر و کار نداریم چون زیرساخت‌های کلود و تولیدکنندگان سخت‌افزار مدیریتش می‌کنن؛ اما مهمه که بدونیم کل ارتباط شبکه‌ای ما روی همین پایه‌ی فیزیکی بنا شده.

</div>
-->

---
layout: default
class: sc
section: Bottom Layers
---

<div class="sc-kicker">Layer 2</div>

# Layer 2 — Data Link Layer

<div class="sc-lead">Moves data between devices on the <b>same local network</b> using Frames and MAC addresses.</div>

<svg viewBox="0 0 920 246" class="sc-svg mt-1">
<!-- Laptop -->
<rect x="16" y="18" width="218" height="104" rx="14" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="60" :y="64" :scale="0.72" labelPos="none" />
<text x="98" y="54" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Laptop</text>
<text x="98" y="75" fill="#7dd3fc" style="font-size: 12px" font-weight="700" class="sc-mono">3c:22:fb:8a:10:01</text>
<text x="98" y="96" fill="#93a6bd" style="font-size: 11px">Switch Port 1</text>

<!-- Desktop -->
<rect x="16" y="138" width="218" height="92" rx="14" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" stroke-width="1.6" />
<ScGlyph kind="app" :x="60" :y="184" :scale="0.68" state="dim" labelPos="none" />
<text x="98" y="176" fill="#93a6bd" style="font-size: 14.5px" font-weight="700">Desktop</text>
<text x="98" y="196" fill="#6d829b" style="font-size: 11.5px" class="sc-mono">a4:83:e7:19:42:08</text>
<text x="98" y="214" fill="#6d829b" style="font-size: 11px">Switch Port 2 (idle)</text>

<!-- Switch in center -->
<rect x="334" y="34" width="252" height="178" rx="18" fill="rgba(21,35,56,0.95)" stroke="#5eead4" stroke-width="2.2" />
<text x="460" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1.4">LAYER 2 SWITCH</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">MAC-to-Port Table</text>
<rect x="352" y="94" width="216" height="98" rx="10" fill="rgba(7,16,24,0.65)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="366" y="117" fill="#7dd3fc" style="font-size: 11.5px" font-weight="700" class="sc-mono">Port 1 → 3c:22:fb:8a:10:01</text>
<text x="366" y="144" fill="#6d829b" style="font-size: 11.5px" class="sc-mono">Port 2 → a4:83:e7:19:42:08</text>
<text x="366" y="171" fill="#f4c14a" style="font-size: 11.5px" font-weight="700" class="sc-mono">Port 3 → f0:9f:c2:6b:3e:14</text>

<!-- Home Router -->
<rect x="686" y="72" width="218" height="104" rx="14" fill="rgba(16,27,43,0.92)" stroke="#f4c14a" stroke-width="2" />
<ScGlyph kind="lb" :x="730" :y="124" :scale="0.72" labelPos="none" />
<text x="768" y="110" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Home Router</text>
<text x="768" y="131" fill="#fde68a" style="font-size: 12px" font-weight="700" class="sc-mono">f0:9f:c2:6b:3e:14</text>
<text x="768" y="152" fill="#93a6bd" style="font-size: 11px">Switch Port 3</text>

<!-- Arrows -->
<ScArrow :x1="238" :y1="72" :x2="330" :y2="104" color="#7dd3fc" :width="2.6" flow label="Frame" :ly="-10" :labelSize="12.5" />
<ScArrow :x1="238" :y1="184" :x2="330" :y2="162" color="#2a3f5c" :width="1.8" dashed noHead />
<ScArrow :x1="590" :y1="124" :x2="682" :y2="124" color="#f4c14a" :width="2.6" flow label="Frame" :ly="-12" :labelSize="12.5" />
</svg>

<div class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip teal" style="font-size: 0.96rem">Unit: Frame</span>
<span class="sc-chip gold" style="font-size: 0.96rem">Addressing: MAC Address</span>
<span class="sc-chip" style="font-size: 0.96rem">Hardware: Switch (local network)</span>
</div>

<!--
<div dir="rtl">

یک پله میایم بالاتر: لایه‌ی ۲ یا Data Link Layer.

مسئولیت این لایه جابه‌جا کردن داده بین دستگاه‌هایی هست که توی یک شبکه‌ی محلی یا Local Network کنار هم قرار دارن. توی این لایه داده توی قالب‌هایی به اسم Frame بسته‌بندی می‌شه و هر سخت‌افزار شبکه با یک آدرس یکتا به اسم MAC Address شناسایی می‌شه.

سخت‌افزار اصلی این لایه Switch هست. Switch یاد می‌گیره که هر MAC Address به کدوم پورت فیزیکی وصل شده و یک جدول نگه می‌داره.

توی این مثال، لپ‌تاپ شما با MAC Address مشخص `3c:22:fb:8a:10:01` می‌خواد یک Frame به Home Router با آدرس `f0:9f:c2:6b:3e:14` بفرسته. Switch به جای اینکه Frame رو برای همه‌ی دستگاه‌ها از جمله Desktop بفرسته، مستقیم نگاه می‌کنه ببینه مقصد روی کدوم پورته و Frame رو دقیقاً همون‌جا ارسال می‌کنه. اما برای خروج از شبکه‌ی محلی و رفتن به اینترنت، به لایه‌ی بعدی نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: Bottom Layers
---

<div class="sc-kicker">Layer 3</div>

# Layer 3 — Network Layer

<div class="sc-lead">Moves data <b>across different networks</b> using Packets and IP addresses.</div>

<svg viewBox="0 0 920 242" class="sc-svg mt-1">
<!-- Home LAN box -->
<rect x="10" y="34" width="166" height="156" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="93" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="800" letter-spacing="1.2">HOME LAN</text>
<ScGlyph kind="user" :x="93" :y="108" :scale="0.82" label="Laptop" :labelSize="13.5" />
<text x="93" y="176" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700" class="sc-mono">192.168.1.10</text>

<!-- Router 1: Home Router -->
<ScGlyph kind="lb" :x="266" :y="108" :scale="0.82" label="Home Router" sub="Gateway" :labelSize="13" />

<!-- Router 2: ISP Router -->
<ScGlyph kind="lb" :x="440" :y="108" :scale="0.82" label="ISP Router" sub="Local ISP" :labelSize="13" />

<!-- Router 3: Backbone Router -->
<ScGlyph kind="lb" :x="614" :y="108" :scale="0.82" label="Backbone" sub="Transit Network" :labelSize="13" />

<!-- Remote Datacenter box -->
<rect x="738" y="34" width="172" height="156" rx="16" fill="rgba(165,180,252,0.09)" stroke="#a5b4fc" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="824" y="56" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="800" letter-spacing="1.2">DATA CENTER</text>
<ScGlyph kind="app" :x="824" :y="108" :scale="0.82" label="Server" :labelSize="13.5" />
<text x="824" y="176" text-anchor="middle" fill="#a5b4fc" style="font-size: 12px" font-weight="700" class="sc-mono">203.0.113.10</text>

<!-- Forwarding arrows -->
<ScArrow :x1="130" :y1="108" :x2="230" :y2="108" color="#5eead4" :width="2.5" flow />
<ScArrow :x1="302" :y1="108" :x2="404" :y2="108" color="#5eead4" :width="2.5" flow />
<ScArrow :x1="476" :y1="108" :x2="578" :y2="108" color="#5eead4" :width="2.5" flow />
<ScArrow :x1="650" :y1="108" :x2="788" :y2="108" color="#5eead4" :width="2.5" flow />

<!-- Packet callout -->
<rect x="234" y="202" width="452" height="32" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="460" y="222" text-anchor="middle" fill="#ccfbf1" style="font-size: 12.5px" font-weight="700" class="sc-mono">IP Packet · Src: 192.168.1.10 → Dst: 203.0.113.10</text>
</svg>

<div class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip teal" style="font-size: 0.96rem">Unit: Packet</span>
<span class="sc-chip gold" style="font-size: 0.96rem">Addressing: IP Address</span>
<span class="sc-chip" style="font-size: 0.96rem">Hardware: Router (inter-network routing)</span>
</div>

<!--
<div dir="rtl">

لایه‌ی ۳ یا Network Layer جاییه که ارتباط از شبکه‌ی محلی خارج می‌شه و بین شبکه‌های مختلف حرکت می‌کنه؛ یعنی همون چیزی که بهش می‌گیم Inter-network Routing.

توی این لایه، واحد داده Packet هست و هر ماشین با یک IP Address شناسایی می‌شه. سخت‌افزار اصلی لایه‌ی ۳ هم Router هست. Router ها به آدرس IP مقصد توی Packet نگاه می‌کنن و تصمیم می‌گیرن قدم بعدی به سمت کدوم شبکه باشه.

مثلاً لپ‌تاپ شما با آدرس `192.168.1.10` توی شبکه‌ی خونگی می‌خواد با یک سرور روی آدرس `203.0.113.10` توی یک دیتاسنتر دوردست صحبت کنه. Packet شما از Home Router خارج می‌شه، می‌ره به Router مربوط به ISP محلی، بعد از Router های شبکه‌ی Backbone عبور می‌کنه و در نهایت به دیتاسنتر و سرور مقصد می‌رسه.

حالا Packet به ماشین مقصد رسیده؛ ولی روی اون سرور ممکنه چندین برنامه‌ی مختلف هم‌زمان در حال اجرا باشن. اینجا دقیقاً کار لایه‌ی ۴ شروع می‌شه.

</div>
-->

---
layout: default
class: sc
section: Transport Layer
---

<div class="sc-kicker">Layer 4</div>

# Layer 4 — Transport Layer

<div class="sc-lead">End-to-end communication between applications running on different machines.</div>

<div class="sc-grid-2 mt-2">
<!-- TCP Card -->
<div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="color: #fde68a">TCP</div>
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.6rem">Reliable · Ordered</span>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem; margin-bottom: 0.6rem">Transmission Control Protocol</div>

<svg viewBox="0 0 400 132" class="sc-svg">
<text x="48" y="18" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700">Client</text>
<line x1="48" y1="26" x2="48" y2="126" stroke="#2a3f5c" stroke-width="2" />
<text x="352" y="18" text-anchor="middle" fill="#a5b4fc" style="font-size: 12px" font-weight="700">Server</text>
<line x1="352" y1="26" x2="352" y2="126" stroke="#2a3f5c" stroke-width="2" />

<ScArrow :x1="54" :y1="40" :x2="346" :y2="54" color="#f4c14a" :width="2.2" label="1. SYN" :ly="-8" :labelSize="11.5" />
<ScArrow :x1="346" :y1="72" :x2="54" :y2="86" color="#5eead4" :width="2.2" label="2. SYN-ACK" :ly="-8" :labelSize="11.5" />
<ScArrow :x1="54" :y1="104" :x2="346" :y2="118" color="#34d399" :width="2.2" label="3. ACK" :ly="-8" :labelSize="11.5" />
</svg>

<ul class="list-tight mt-2" style="font-size: 0.9rem">
<li>Connection-oriented (3-way handshake)</li>
<li>Ordered delivery of segments</li>
<li>Retransmits lost segments automatically</li>
</ul>
</div>

<!-- UDP Card -->
<div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="color: #99f6e4">UDP</div>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.6rem">Fast · Low Overhead</span>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem; margin-bottom: 0.6rem">User Datagram Protocol</div>

<svg viewBox="0 0 400 132" class="sc-svg">
<text x="48" y="18" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700">Client</text>
<line x1="48" y1="26" x2="48" y2="126" stroke="#2a3f5c" stroke-width="2" />
<text x="352" y="18" text-anchor="middle" fill="#a5b4fc" style="font-size: 12px" font-weight="700">Server</text>
<line x1="352" y1="26" x2="352" y2="126" stroke="#2a3f5c" stroke-width="2" />

<ScArrow :x1="54" :y1="44" :x2="346" :y2="44" color="#5eead4" :width="2.2" flow label="Datagram 1" :ly="-8" :labelSize="11.5" />
<ScArrow :x1="54" :y1="78" :x2="232" :y2="78" color="#f87171" :width="2.2" dashed noHead label="Datagram 2 (dropped)" :ly="-8" :labelSize="11" />
<text x="242" y="83" fill="#f87171" style="font-size: 14px" font-weight="800">✕</text>
<ScArrow :x1="54" :y1="112" :x2="346" :y2="112" color="#5eead4" :width="2.2" flow label="Datagram 3 (no retry)" :ly="-8" :labelSize="11.5" />
</svg>

<ul class="list-tight mt-2" style="font-size: 0.9rem">
<li>Connectionless — no handshake required</li>
<li>No delivery or ordering guarantees</li>
<li>Minimal overhead for latency-sensitive workloads</li>
</ul>
</div>
</div>

<!--
<div dir="rtl">

لایه‌ی ۴ یعنی Transport Layer مسئول ارتباط End-to-End بین اپلیکیشن‌هایی هست که روی ماشین‌های مختلف اجرا می‌شن. توی این لایه دو پروتکل اصلی داریم: TCP و UDP.

اول TCP یا Transmission Control Protocol. این پروتکل Connection-oriented هست؛ یعنی قبل از ارسال داده، یک اتصال مطمئن با 3-way handshake شامل پیام‌های SYN، SYN-ACK و ACK برقرار می‌کنه. TCP تضمین می‌کنه که Segment ها به ترتیب درست به مقصد برسن و اگه قطعه‌ای وسط راه گم بشه، دوباره ارسال یا retransmit می‌شه.

در مقابل، UDP یا User Datagram Protocol رو داریم. UDP کاملاً Connectionless هست؛ هیچ Handshake ای نداره، هیچ تضمینی برای رسیدن یا ترتیب بسته‌ها نمی‌ده و اگه بسته‌ای گم بشه دوباره فرستاده نمی‌شه. مزیتش چیه؟ سربار خیلی کم و سرعت بالا. به همین دلیل برای کارهایی که به تاخیر یا latency خیلی حساسن، UDP انتخاب ایده‌آلیه.

</div>
-->

---
layout: default
class: sc
section: Transport Layer
---

<div class="sc-kicker">Layer 4 · Addressing Services</div>

# Ports: Routing to the Right Application

<div class="sc-lead">An <b>IP address</b> identifies the machine; a <b>Port number</b> identifies the specific service on it.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
<!-- Incoming traffic -->
<ScGlyph kind="user" :x="68" :y="130" :scale="0.88" label="Clients" sub="Internet Traffic" :labelSize="13.5" />

<!-- Server box -->
<rect x="292" y="14" width="606" height="232" rx="20" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<text x="318" y="44" fill="#c7d2fe" style="font-size: 13px" font-weight="800" letter-spacing="1.4">SINGLE SERVER MACHINE</text>
<rect x="698" y="24" width="178" height="28" rx="9" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="787" y="42" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700" class="sc-mono">IP: 203.0.113.10</text>

<!-- Port 443 -->
<rect x="318" y="66" width="114" height="44" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.8" />
<text x="375" y="93" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800" class="sc-mono">:443</text>
<ScArrow :x1="436" :y1="88" :x2="514" :y2="88" color="#5eead4" :width="2.2" />
<rect x="520" y="66" width="356" height="44" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="540" y="93" fill="#eaf0f8" style="font-size: 14.5px" font-weight="700">Web Application (HTTPS)</text>

<!-- Port 5432 -->
<rect x="318" y="124" width="114" height="44" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="375" y="151" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800" class="sc-mono">:5432</text>
<ScArrow :x1="436" :y1="146" :x2="514" :y2="146" color="#f4c14a" :width="2.2" />
<rect x="520" y="124" width="356" height="44" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="540" y="151" fill="#eaf0f8" style="font-size: 14.5px" font-weight="700">Database (PostgreSQL)</text>

<!-- Port 22 -->
<rect x="318" y="182" width="114" height="44" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="375" y="209" text-anchor="middle" fill="#fecdd3" style="font-size: 15px" font-weight="800" class="sc-mono">:22</text>
<ScArrow :x1="436" :y1="204" :x2="514" :y2="204" color="#fb7185" :width="2.2" />
<rect x="520" y="182" width="356" height="44" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="540" y="209" fill="#eaf0f8" style="font-size: 14.5px" font-weight="700">Remote Administration (SSH)</text>

<!-- Incoming arrows -->
<ScArrow :x1="108" :y1="116" :x2="312" :y2="88" color="#5eead4" :width="2.3" flow label=":443" :ly="-8" :labelSize="12" />
<ScArrow :x1="108" :y1="130" :x2="312" :y2="146" color="#f4c14a" :width="2.3" flow label=":5432" :ly="-8" :labelSize="12" />
<ScArrow :x1="108" :y1="144" :x2="312" :y2="204" color="#fb7185" :width="2.3" flow label=":22" :ly="16" :labelSize="12" />
</svg>

<div class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip gold" style="font-size: 1rem">Full Address Format: <span class="sc-mono">203.0.113.10:443</span></span>
</div>

<!--
<div dir="rtl">

یکی دیگه از کارهای حیاتی لایه‌ی ۴، استفاده از Port Number هاست. یک آدرس IP فقط به ما می‌گه ترافیک باید به کدوم ماشین برسه؛ اما روی همون یک سرور ممکنه هم‌زمان چند تا سرویس مختلف در حال اجرا باشن. اینجاست که Port مشخص می‌کنه بسته باید تحویل کدوم سرویس یا Process داده بشه.

برای مثال روی سرور `203.0.113.10`:
- ترافیکی که روی Port 443 میاد می‌ره سراغ اپلیکیشن وب با HTTPS،
- ترافیک Port 5432 می‌ره به دیتابیس PostgreSQL،
- و ترافیک Port 22 برای مدیریت از راه دور با SSH استفاده می‌شه.

وقتی آدرس ماشین و شماره پورت رو کنار هم می‌ذاریم، به فرمت کامل `203.0.113.10:443` می‌رسیم که دقیقاً هم ماشین و هم سرویس مقصد رو مشخص می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Upper Layers
---

<div class="sc-kicker">Layers 5 &amp; 6</div>

# Layers 5 &amp; 6 — Session &amp; Presentation

<div class="sc-lead">Often handled directly inside application libraries and protocols rather than distinct OS layers.</div>

<div class="sc-grid-2 mt-1">
<div class="sc-card" style="border-color: rgba(251,113,133,0.4)">
<div class="sc-card-title" style="color: #fecdd3; font-size: 1.2rem">Layer 5 — Session</div>
<div class="sc-card-sub" style="font-size: 0.94rem; line-height: 1.45">
Establishing, maintaining, synchronizing, and closing communication sessions between applications.
</div>
</div>

<div class="sc-card" style="border-color: rgba(216,180,254,0.4)">
<div class="sc-card-title" style="color: #e9d5ff; font-size: 1.2rem">Layer 6 — Presentation</div>
<div class="sc-card-sub" style="font-size: 0.94rem; line-height: 1.45">
<b>Serialization:</b> JSON, Protobuf · <b>Encoding:</b> UTF-8<br/>
<b>Compression:</b> gzip, Brotli · <b>Encryption:</b> TLS
</div>
</div>
</div>

<svg viewBox="0 0 920 144" class="sc-svg mt-3">
<rect x="6" y="8" width="908" height="128" rx="16" fill="rgba(16,27,43,0.88)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="460" y="32" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="800" letter-spacing="1.4">DATA PREPARATION PIPELINE</text>

<!-- Step 1 -->
<rect x="24" y="48" width="144" height="68" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="96" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">In-Memory</text>
<text x="96" y="96" text-anchor="middle" fill="#c7d2fe" style="font-size: 11.5px">App Object</text>

<ScArrow :x1="172" :y1="82" :x2="206" :y2="82" color="#d8b4fe" :width="2.2" />

<!-- Step 2 -->
<rect x="210" y="48" width="144" height="68" rx="12" fill="rgba(216,180,254,0.16)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="282" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Serialize</text>
<text x="282" y="96" text-anchor="middle" fill="#e9d5ff" style="font-size: 11.5px" class="sc-mono">JSON / Protobuf</text>

<ScArrow :x1="358" :y1="82" :x2="392" :y2="82" color="#5eead4" :width="2.2" />

<!-- Step 3 -->
<rect x="396" y="48" width="132" height="68" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="462" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Encode</text>
<text x="462" y="96" text-anchor="middle" fill="#99f6e4" style="font-size: 11.5px" class="sc-mono">UTF-8</text>

<ScArrow :x1="532" :y1="82" :x2="566" :y2="82" color="#f4c14a" :width="2.2" />

<!-- Step 4 -->
<rect x="570" y="48" width="144" height="68" rx="12" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="1.8" />
<text x="642" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Compress</text>
<text x="642" y="96" text-anchor="middle" fill="#fde68a" style="font-size: 11.5px" class="sc-mono">gzip / Brotli</text>

<ScArrow :x1="718" :y1="82" :x2="752" :y2="82" color="#34d399" :width="2.2" />

<!-- Step 5 -->
<rect x="756" y="48" width="140" height="68" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.8" />
<text x="826" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Encrypt</text>
<text x="826" y="96" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" class="sc-mono">TLS</text>
</svg>

<!--
<div dir="rtl">

وقتی به لایه‌های ۵ و ۶ می‌رسیم، یعنی Session و Presentation، توی دنیای واقعی معمولاً این دو لایه رو به شکل لایه‌های جداگانه توی سیستم‌عامل نمی‌بینیم؛ بلکه کارهاشون مستقیم داخل کتابخانه‌ها و پروتکل‌های اپلیکیشن انجام می‌شه.

لایه‌ی ۵ یعنی Session Layer وظیفه‌ش ایجاد، نگهداری، همگام‌سازی و بستن نشست‌های ارتباطی یا session ها بین اپلیکیشن‌هاست.

لایه‌ی ۶ یعنی Presentation Layer مسئول آماده‌سازی و ترجمه‌ی داده برای ارسال روی شبکه هست. توی این پایپ‌لاین می‌بینید که یک آبجکت داخل حافظه‌ی برنامه چطور آماده می‌شه: اول با فرمت‌هایی مثل JSON یا Protobuf به رشته یا بایت تبدیل می‌شه که بهش می‌گیم Serialization، با استانداردهایی مثل UTF-8 کدگذاری یا Encode می‌شه، با الگوریتم‌هایی مثل gzip یا Brotli فشرده‌سازی یا Compress می‌شه و در نهایت با TLS رمزنگاری یا Encrypt می‌شه تا امن منتقل بشه.

</div>
-->

---
layout: default
class: sc
section: Upper Layers
---

<div class="sc-kicker">Layer 7</div>

# Layer 7 — Application Layer

<div class="sc-lead">The interface closest to software and end-users — defining request &amp; response semantics.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<!-- Client App UI -->
<rect x="14" y="34" width="194" height="168" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="111" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800" letter-spacing="1.2">CLIENT APP UI</text>
<ScGlyph kind="user" :x="111" :y="114" :scale="0.86" label="Browser / Mobile" :labelSize="13" />
<text x="111" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Initiates structured calls</text>

<!-- Request / Response payload card in middle -->
<rect x="284" y="14" width="352" height="106" rx="14" fill="rgba(21,35,56,0.94)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="304" y="38" fill="#c7d2fe" style="font-size: 11px" font-weight="800" letter-spacing="1.2">REQUEST SEMANTICS</text>
<text x="304" y="62" fill="#eaf0f8" style="font-size: 14px" font-weight="700" class="sc-mono">GET /users HTTP/1.1</text>
<text x="304" y="83" fill="#93a6bd" style="font-size: 12px" class="sc-mono">Host: api.example.com</text>
<text x="304" y="102" fill="#93a6bd" style="font-size: 12px" class="sc-mono">Accept: application/json</text>

<rect x="284" y="136" width="352" height="86" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="304" y="160" fill="#a7f3d0" style="font-size: 11px" font-weight="800" letter-spacing="1.2">RESPONSE SEMANTICS</text>
<text x="304" y="184" fill="#eaf0f8" style="font-size: 14px" font-weight="700" class="sc-mono">200 OK</text>
<text x="304" y="205" fill="#a7f3d0" style="font-size: 12px" class="sc-mono">{ "users": [...] }</text>

<!-- Backend Service -->
<rect x="712" y="34" width="194" height="168" rx="16" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<text x="809" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800" letter-spacing="1.2">BACKEND SERVICE</text>
<ScGlyph kind="app" :x="809" :y="114" :scale="0.86" label="API Server" :labelSize="13" />
<text x="809" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Processes HTTP / gRPC</text>

<!-- Arrows -->
<ScArrow :x1="212" :y1="68" :x2="278" :y2="68" color="#a5b4fc" :width="2.4" flow />
<ScArrow :x1="640" :y1="68" :x2="706" :y2="68" color="#a5b4fc" :width="2.4" flow />
<ScArrow :x1="706" :y1="178" :x2="640" :y2="178" color="#34d399" :width="2.4" flow />
<ScArrow :x1="278" :y1="178" :x2="212" :y2="178" color="#34d399" :width="2.4" flow />
</svg>

<div class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #e0e7ff">HTTP</span>
<span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #e0e7ff">HTTPS</span>
<span class="sc-chip teal">DNS</span>
<span class="sc-chip gold">WebSocket</span>
<span class="sc-chip good">gRPC</span>
</div>

<!--
<div dir="rtl">

و می‌رسیم به بالاترین لایه: لایه‌ی ۷ یا Application Layer. این لایه نزدیک‌ترین سطح به نرم‌افزار و کاربر نهایی هست.

توی لایه‌ی ۷ دیگه درباره‌ی بیت یا Packet یا MAC Address صحبت نمی‌کنیم؛ اینجا تمرکز روی ساختار و معنای درخواست‌های کلاینت و پاسخ‌های سروره. مثلاً یک درخواست `GET /users` با Header ها و Payload مشخص ارسال می‌شه و سرور با یک پاسخ ساختاریافته مثل `200 OK` جواب می‌ده.

پروتکل‌های معروف و پرکاربرد این لایه شامل HTTP، HTTPS، DNS، WebSocket و gRPC هستن. اما اهمیت لایه‌ی ۷ توی System Design فقط به خود اپلیکیشن ختم نمی‌شه؛ بخش بزرگی از زیرساخت‌های مدرن دقیقاً در همین لایه کار می‌کنن.

</div>
-->

---
layout: default
class: sc
section: System Design
---

<div class="sc-kicker">Layer 7 in Practice</div>

# System Design at Layer 7

<div class="sc-lead">Edge and routing components inspect hostnames, URL paths, and HTTP headers.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<!-- Client -->
<ScGlyph kind="user" :x="44" :y="110" :scale="0.76" label="Client" :labelSize="12.5" />

<!-- CDN / Caching -->
<ScGlyph kind="cache" :x="176" :y="110" :scale="0.78" label="CDN / Cache" sub="Edge HTTP" :labelSize="12.5" />

<!-- Reverse Proxy / API Gateway -->
<rect x="274" y="54" width="154" height="112" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="1.8" />
<text x="351" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="800">Reverse Proxy</text>
<text x="351" y="98" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">&amp; API Gateway</text>
<text x="351" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">Auth · Rate Limit</text>
<text x="351" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">Inspection · Routing</text>

<!-- L7 Load Balancer -->
<ScGlyph kind="lb" :x="536" :y="110" :scale="0.86" label="L7 Load Balancer" sub="Host / Path / Headers" :labelSize="12.5" />

<!-- Microservices -->
<rect x="726" y="14" width="180" height="52" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="816" y="45" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Users Service</text>

<rect x="726" y="84" width="180" height="52" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="816" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Orders Service</text>

<rect x="726" y="154" width="180" height="52" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="816" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Images Service</text>

<!-- Arrows -->
<ScArrow :x1="78" :y1="110" :x2="142" :y2="110" color="#fb7185" :width="2.2" flow />
<ScArrow :x1="210" :y1="110" :x2="270" :y2="110" color="#f4c14a" :width="2.2" flow />
<ScArrow :x1="432" :y1="110" :x2="498" :y2="110" color="#5eead4" :width="2.2" flow />

<ScArrow :x1="572" :y1="96" :x2="722" :y2="40" color="#a5b4fc" :width="2.2" flow label="/users" :ly="-10" :labelSize="12" />
<ScArrow :x1="572" :y1="110" :x2="722" :y2="110" color="#5eead4" :width="2.2" flow label="/orders" :ly="-10" :labelSize="12" />
<ScArrow :x1="572" :y1="124" :x2="722" :y2="180" color="#f4c14a" :width="2.2" flow label="/images" :ly="16" :labelSize="12" />
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #5eead4">L7 Load Balancer</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Routes requests using URL paths, hostnames, and HTTP headers.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #f4c14a">Proxy &amp; API Gateway</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Request inspection, authentication, rate limiting, and edge routing.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fb7185">CDN &amp; Caching</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Edge services operating directly at the HTTP layer to serve responses fast.</div>
</div>
</div>

<!--
<div dir="rtl">

توی طراحی سیستم‌های واقعی، بخش زیادی از ابزارهایی که هر روز ازشون حرف می‌زنیم دقیقاً در لایه‌ی ۷ کار می‌کنن، چون نیاز دارن محتوای HTTP رو بخونن و بفهمن.

مثلاً یک Layer 7 Load Balancer فقط به IP و Port نگاه نمی‌کنه؛ بلکه Hostname، مسیر URL و Header های HTTP رو بررسی می‌کنه. به همین خاطر می‌تونه درخواست `/users` رو بفرسته به Users Service، درخواست `/orders` رو بفرسته به Orders Service و `/images` رو هدایت کنه به Images Service.

کنارش، Reverse Proxy و API Gateway رو داریم که کارهایی مثل بررسی درخواست، احراز هویت یا Authentication، محدود کردن نرخ درخواست یا Rate Limiting و مسیریابی لبه رو انجام می‌دن. همچنین CDN ها و سیستم‌های Web Caching هم در همین لایه‌ی HTTP عمل می‌کنن تا پاسخ‌ها رو سریع‌تر به دست کاربر برسونن.

</div>
-->

---
layout: default
class: sc
section: Request Lifecycle
---

<div class="sc-kicker">End-to-End Trace · Part 1</div>

# Tracing a Request: The Client Journey

<div class="sc-lead">Scenario: User navigates to <span class="sc-mono" style="color: #5eead4">https://api.example.com/users</span></div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Timeline spine -->
<line x1="20" y1="36" x2="900" y2="36" stroke="#2a3f5c" stroke-width="3" />

<!-- Step 1: DNS -->
<g>
<circle cx="112" cy="36" r="16" fill="#101b2b" stroke="#5eead4" stroke-width="2.5" />
<text x="112" y="41" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">1</text>
<rect x="14" y="68" width="198" height="184" rx="14" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="1.8" />
<text x="113" y="94" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">DNS Lookup</text>
<text x="113" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">LAYER 7 · APPLICATION</text>
<rect x="28" y="130" width="170" height="44" rx="8" fill="rgba(7,16,24,0.65)" stroke="#2a3f5c" />
<text x="113" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 11.5px" class="sc-mono">api.example.com</text>
<text x="113" y="166" text-anchor="middle" fill="#5eead4" style="font-size: 12px" font-weight="700" class="sc-mono">→ 203.0.113.10</text>
<text x="113" y="206" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">Resolves domain name</text>
<text x="113" y="224" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">to server IP address</text>
</g>

<!-- Step 2: TCP Handshake -->
<g v-click="1">
<circle cx="344" cy="36" r="16" fill="#101b2b" stroke="#f4c14a" stroke-width="2.5" />
<text x="344" y="41" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2</text>
<rect x="244" y="68" width="198" height="184" rx="14" fill="rgba(16,27,43,0.92)" stroke="#f4c14a" stroke-width="1.8" />
<text x="343" y="94" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">TCP Handshake</text>
<text x="343" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">LAYER 4 · TRANSPORT</text>
<rect x="258" y="130" width="170" height="58" rx="8" fill="rgba(7,16,24,0.65)" stroke="#2a3f5c" />
<text x="343" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700" class="sc-mono">SYN → SYN-ACK → ACK</text>
<text x="343" y="172" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" class="sc-mono">Port :443</text>
<text x="343" y="212" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">Establishes reliable</text>
<text x="343" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">ordered connection</text>
</g>

<!-- Step 3: TLS Handshake -->
<g v-click="2">
<circle cx="576" cy="36" r="16" fill="#101b2b" stroke="#d8b4fe" stroke-width="2.5" />
<text x="576" y="41" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">3</text>
<rect x="476" y="68" width="198" height="184" rx="14" fill="rgba(16,27,43,0.92)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="575" y="94" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">TLS Handshake</text>
<text x="575" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">LAYER 6 / 7 · SECURITY</text>
<rect x="490" y="130" width="170" height="58" rx="8" fill="rgba(7,16,24,0.65)" stroke="#2a3f5c" />
<text x="575" y="154" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Encrypted Channel</text>
<text x="575" y="174" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Keys &amp; Identity Verified</text>
<text x="575" y="212" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">Secures traffic before</text>
<text x="575" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">sending HTTP data</text>
</g>

<!-- Step 4: Encapsulation -->
<g v-click="3">
<circle cx="808" cy="36" r="16" fill="#101b2b" stroke="#34d399" stroke-width="2.5" />
<text x="808" y="41" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">4</text>
<rect x="708" y="68" width="198" height="184" rx="14" fill="rgba(16,27,43,0.92)" stroke="#34d399" stroke-width="1.8" />
<text x="807" y="94" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Encapsulate &amp; Send</text>
<text x="807" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">L7 → L4 → L3 → L2 → L1</text>
<rect x="722" y="130" width="170" height="72" rx="8" fill="rgba(7,16,24,0.65)" stroke="#2a3f5c" />
<text x="807" y="149" text-anchor="middle" fill="#eaf0f8" style="font-size: 11.5px" font-weight="700" class="sc-mono">HTTP GET /users</text>
<text x="807" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 11px">→ TCP Segment → IP Packet</text>
<text x="807" y="187" text-anchor="middle" fill="#7dd3fc" style="font-size: 11px">→ Eth Frame → Signals</text>
<text x="807" y="226" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" font-weight="600">Leaves the client NIC</text>
</g>
</svg>

<!--
<div dir="rtl">

حالا بیایید همه‌ی این لایه‌ها رو توی یک سناریوی واقعی کنار هم ببینیم. فرض کنید کاربر آدرس `https://api.example.com/users` رو باز می‌کنه. توی سمت کلاینت دقیقاً چه مراحلی طی می‌شه؟

قدم اول: در لایه‌ی ۷ یک درخواست DNS فرستاده می‌شه تا دامنه‌ی `api.example.com` به آدرس IP سرور یعنی `203.0.113.10` ترجمه بشه.

قدم دوم: حالا که کلاینت IP رو می‌دونه، در لایه‌ی ۴ یک 3-way handshake با TCP روی پورت 443 انجام می‌ده؛ یعنی SYN، SYN-ACK و ACK تا اتصال مطمئن برقرار بشه.

قدم سوم: چون آدرس ما HTTPS هست، یک TLS Handshake انجام می‌شه تا یک کانال رمزنگاری‌شده و امن بین کلاینت و سرور شکل بگیره.

قدم چهارم: حالا درخواست `HTTP GET /users` آماده می‌شه و فرآیند Encapsulation شروع می‌شه؛ تبدیل می‌شه به TCP Segment، بعد IP Packet، بعد Ethernet Frame محلی و در نهایت به شکل سیگنال‌های فیزیکی از کارت شبکه‌ی کلاینت خارج می‌شه.

</div>
-->

---
layout: default
class: sc
section: Request Lifecycle
---

<div class="sc-kicker">End-to-End Trace · Part 2</div>

# Across the Internet: Routers &amp; Frames

<div class="sc-lead">The <b>IP packet</b> stays intact across the journey; the <b>Layer 2 frame</b> is swapped at every hop.</div>

<svg viewBox="0 0 920 258" class="sc-svg mt-1">
<!-- Nodes -->
<ScGlyph kind="user" :x="56" :y="74" :scale="0.72" label="Laptop" :labelSize="12" />
<ScGlyph kind="lb" :x="258" :y="74" :scale="0.72" label="Home Router" :labelSize="12" />
<ScGlyph kind="lb" :x="460" :y="74" :scale="0.72" label="ISP Router" :labelSize="12" />
<ScGlyph kind="lb" :x="662" :y="74" :scale="0.72" label="Datacenter" sub="Router" :labelSize="12" />
<ScGlyph kind="app" :x="864" :y="74" :scale="0.72" label="Server" :labelSize="12" />

<!-- Hop arrows -->
<ScArrow :x1="88" :y1="74" :x2="226" :y2="74" color="#7dd3fc" :width="2.5" flow label="Frame 1" :ly="-12" :labelSize="12" />
<ScArrow :x1="290" :y1="74" :x2="428" :y2="74" color="#5eead4" :width="2.5" flow label="Frame 2" :ly="-12" :labelSize="12" />
<ScArrow :x1="492" :y1="74" :x2="630" :y2="74" color="#f4c14a" :width="2.5" flow label="Frame 3" :ly="-12" :labelSize="12" />
<ScArrow :x1="694" :y1="74" :x2="832" :y2="74" color="#a5b4fc" :width="2.5" flow label="Frame 4" :ly="-12" :labelSize="12" />

<!-- Hop descriptions -->
<rect x="82" y="138" width="150" height="44" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="157" y="157" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Frame 1 (L2)</text>
<text x="157" y="173" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Wi-Fi / Ethernet</text>

<rect x="284" y="138" width="150" height="44" rx="9" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.4" />
<text x="359" y="157" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Frame 2 (L2)</text>
<text x="359" y="173" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Home → ISP Link</text>

<rect x="486" y="138" width="150" height="44" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="561" y="157" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Frame 3 (L2)</text>
<text x="561" y="173" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">ISP → Backbone</text>

<rect x="688" y="138" width="150" height="44" rx="9" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="763" y="157" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">Frame 4 (L2)</text>
<text x="763" y="173" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Datacenter → Server</text>

<!-- Persistent IP Packet bar -->
<rect x="56" y="204" width="808" height="42" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
<text x="460" y="229" text-anchor="middle" fill="#a7f3d0" style="font-size: 13.5px" font-weight="700" class="sc-mono">IP Packet Unchanged End-to-End · Src: 192.168.1.10 → Dst: 203.0.113.10</text>
</svg>

<div class="sc-chips mt-2" style="justify-content: center">
<span class="sc-chip gold" style="font-size: 0.94rem">Routers inspect up to Layer 3 only — they never open Layer 4 or Layer 7</span>
</div>

<!--
<div dir="rtl">

این اسلاید یکی از زیباترین نکات شبکه رو نشون می‌ده: تفاوت بین IP Packet و Layer 2 Frame در طول مسیر اینترنت.

وقتی درخواست شما از لپ‌تاپ حرکت می‌کنه، IP Packet داخلی که آدرس مبدا و مقصد دائمی رو داره، در کل مسیر دست‌نخورده باقی می‌مونه. اما توی هر قدم یا Hop، لایه‌ی ۲ عوض می‌شه!

یعنی Frame اول فقط بین لپ‌تاپ و Home Router اعتبار داره (روی Wi-Fi یا Ethernet). وقتی به Home Router می‌رسه، Router اون Frame رو باز می‌کنه، آدرس IP لایه‌ی ۳ رو می‌خونه و همون IP Packet رو داخل Frame دوم می‌ذاره تا به ISP Router بفرسته. بعد ISP Router دوباره Frame رو عوض می‌کنه و توی Frame سوم می‌فرسته به سمت Backbone، و در نهایت Datacenter Router اون رو داخل Frame چهارم تحویل سرور می‌ده.

یادتون باشه همه‌ی این Router ها فقط تا لایه‌ی ۳ بالا میان؛ هیچ‌کدومشون وارد Payload لایه‌ی ۴ یا داده‌ی لایه‌ی ۷ نمی‌شن.

</div>
-->

---
layout: default
class: sc
section: Request Lifecycle
---

<div class="sc-kicker">End-to-End Trace · Part 3</div>

# Tracing a Request: The Server Side

<div class="sc-lead">The server de-encapsulates layer by layer, processes <span class="sc-mono" style="color: #5eead4">GET /users</span>, and replies <span class="sc-mono" style="color: #34d399">200 OK</span>.</div>

<svg viewBox="0 0 920 278" class="sc-svg mt-1">
<!-- Left upward arrow -->
<ScArrow :x1="34" :y1="258" :x2="34" :y2="24" color="#5eead4" :width="3" />
<text x="18" y="148" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800" transform="rotate(-90 18 148)" letter-spacing="1.4">DE-ENCAPSULATION</text>

<!-- L7 -->
<g v-click="4">
<rect x="64" y="10" width="600" height="44" rx="10" fill="rgba(165,180,252,0.18)" stroke="#a5b4fc" stroke-width="2" />
<text x="86" y="37" fill="#c7d2fe" style="font-size: 13px" font-weight="800" class="sc-mono">L6 / L7</text>
<text x="172" y="37" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">TLS decrypted → App consumes HTTP GET /users</text>
</g>

<!-- L4 -->
<g v-click="3">
<rect x="64" y="64" width="600" height="44" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="86" y="91" fill="#fde68a" style="font-size: 13px" font-weight="800" class="sc-mono">L4 TCP</text>
<text x="172" y="91" fill="#eaf0f8" style="font-size: 13.5px" font-weight="600">Reassembles byte stream &amp; routes to Port 443</text>
</g>

<!-- L3 -->
<g v-click="2">
<rect x="64" y="118" width="600" height="44" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="1.8" />
<text x="86" y="145" fill="#99f6e4" style="font-size: 13px" font-weight="800" class="sc-mono">L3 IP</text>
<text x="172" y="145" fill="#eaf0f8" style="font-size: 13.5px" font-weight="600">Verifies destination IP (203.0.113.10) → unwraps TCP Segment</text>
</g>

<!-- L2 -->
<g v-click="1">
<rect x="64" y="172" width="600" height="44" rx="10" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="86" y="199" fill="#bae6fd" style="font-size: 13px" font-weight="800" class="sc-mono">L2 Link</text>
<text x="172" y="199" fill="#eaf0f8" style="font-size: 13.5px" font-weight="600">Checks MAC address → strips Ethernet header &amp; FCS → IP Packet</text>
</g>

<!-- L1 -->
<g>
<rect x="64" y="226" width="600" height="44" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="1.8" />
<text x="86" y="253" fill="#a7f3d0" style="font-size: 13px" font-weight="800" class="sc-mono">L1 Phys</text>
<text x="172" y="253" fill="#eaf0f8" style="font-size: 13.5px" font-weight="600">Physical interface receives signals → parses raw bits into Frame</text>
</g>

<!-- Right side: Response box -->
<g v-click="4">
<rect x="702" y="34" width="206" height="212" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
<text x="805" y="64" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800" letter-spacing="1.2">RESPONSE PATH</text>
<rect x="724" y="80" width="162" height="40" rx="9" fill="rgba(16,27,43,0.9)" stroke="#34d399" stroke-width="1.5" />
<text x="805" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="800" class="sc-mono">200 OK</text>
<ScArrow :x1="805" :y1="126" :x2="805" :y2="188" color="#34d399" :width="2.6" flow />
<text x="805" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Encapsulated back</text>
<text x="805" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">down L7 → L1 to client</text>
<ScArrow :x1="668" :y1="32" :x2="700" :y2="56" color="#34d399" :width="2.2" />
</g>
</svg>

<!--
<div dir="rtl">

وقتی سیگنال‌ها به کارت شبکه‌ی سرور مقصد می‌رسن، فرآیند De-encapsulation از پایین به بالا شروع می‌شه.

اول توی لایه‌ی ۱، رابط فیزیکی سیگنال‌ها رو می‌گیره و به بیت تبدیل می‌کنه تا Frame لایه‌ی ۲ ساخته بشه.

بعد لایه‌ی ۲ آدرس MAC رو چک می‌کنه، مطمئن می‌شه Frame برای همین سروره و Header و FCS اترنت رو جدا می‌کنه تا IP Packet به دست بیاد.

توی لایه‌ی ۳، سرور آدرس IP مقصد یعنی `203.0.113.10` رو تایید می‌کنه و IP Header رو برمی‌داره تا به TCP Segment برسه.

توی لایه‌ی ۴، TCP جریان بایت‌ها رو دوباره مرتب و سرهم می‌کنه و می‌بینه مقصد Port 443 هست، پس داده رو تحویل وب‌سرور می‌ده.

در نهایت رمزنگاری TLS باز می‌شه و اپلیکیشن درخواست خالص `HTTP GET /users` رو می‌خونه، پاسخ `200 OK` رو می‌سازه و دوباره همون مسیر رو از لایه‌ی ۷ به سمت لایه‌ی ۱ طی می‌کنه تا به دست کلاینت برسه.

</div>
-->

---
layout: default
class: sc
section: Models Compared
---

<div class="sc-kicker">Theory vs Implementation</div>

# OSI vs. TCP/IP Model

<div class="sc-lead">OSI gives us 7 layers for conceptual clarity; TCP/IP maps them into 4 practical layers.</div>

<svg viewBox="0 0 920 296" class="sc-svg mt-1">
<!-- Column headers -->
<text x="220" y="22" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1.4">OSI MODEL (7 LAYERS · CONCEPTUAL)</text>
<text x="700" y="22" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1.4">TCP/IP MODEL (4 LAYERS · REAL-WORLD)</text>

<!-- OSI 7, 6, 5 -->
<rect x="30" y="36" width="380" height="34" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="52" y="58" fill="#c7d2fe" style="font-size: 13px" font-weight="800" class="sc-mono">L7</text>
<text x="92" y="58" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Application</text>

<rect x="30" y="76" width="380" height="34" rx="8" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="52" y="98" fill="#e9d5ff" style="font-size: 13px" font-weight="800" class="sc-mono">L6</text>
<text x="92" y="98" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Presentation</text>

<rect x="30" y="116" width="380" height="34" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="52" y="138" fill="#fecdd3" style="font-size: 13px" font-weight="800" class="sc-mono">L5</text>
<text x="92" y="138" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Session</text>

<!-- TCP/IP Application -->
<rect x="510" y="36" width="380" height="114" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2" />
<text x="700" y="88" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="800">Application</text>
<text x="700" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 12.5px">Maps to OSI Layers 7, 6, 5</text>

<!-- Connector 1 -->
<path d="M416 53 H448 V133 H416 M448 93 H504" fill="none" stroke="#a5b4fc" stroke-width="2" />

<!-- OSI 4 -->
<rect x="30" y="160" width="380" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.6" />
<text x="52" y="183" fill="#fde68a" style="font-size: 13px" font-weight="800" class="sc-mono">L4</text>
<text x="92" y="183" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Transport</text>

<!-- TCP/IP Transport -->
<rect x="510" y="160" width="380" height="36" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
<text x="700" y="183" text-anchor="middle" fill="#eaf0f8" style="font-size: 15.5px" font-weight="800">Transport <tspan fill="#fde68a" style="font-size: 12px" font-weight="600">(OSI Layer 4)</tspan></text>
<line x1="416" y1="178" x2="504" y2="178" stroke="#f4c14a" stroke-width="2" />

<!-- OSI 3 -->
<rect x="30" y="204" width="380" height="36" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="1.6" />
<text x="52" y="227" fill="#99f6e4" style="font-size: 13px" font-weight="800" class="sc-mono">L3</text>
<text x="92" y="227" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Network</text>

<!-- TCP/IP Internet -->
<rect x="510" y="204" width="380" height="36" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
<text x="700" y="227" text-anchor="middle" fill="#eaf0f8" style="font-size: 15.5px" font-weight="800">Internet <tspan fill="#99f6e4" style="font-size: 12px" font-weight="600">(OSI Layer 3)</tspan></text>
<line x1="416" y1="222" x2="504" y2="222" stroke="#5eead4" stroke-width="2" />

<!-- OSI 2 & 1 -->
<rect x="30" y="248" width="380" height="20" rx="6" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="52" y="262" fill="#bae6fd" style="font-size: 11.5px" font-weight="800" class="sc-mono">L2</text>
<text x="92" y="262" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">Data Link</text>

<rect x="30" y="272" width="380" height="20" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.5" />
<text x="52" y="286" fill="#a7f3d0" style="font-size: 11.5px" font-weight="800" class="sc-mono">L1</text>
<text x="92" y="286" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">Physical</text>

<!-- TCP/IP Network Access -->
<rect x="510" y="248" width="380" height="44" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
<text x="700" y="275" text-anchor="middle" fill="#eaf0f8" style="font-size: 15.5px" font-weight="800">Network Access <tspan fill="#bae6fd" style="font-size: 12px" font-weight="600">(OSI Layers 2, 1)</tspan></text>
<path d="M416 258 H448 V282 H416 M448 270 H504" fill="none" stroke="#7dd3fc" stroke-width="2" />
</svg>

<!--
<div dir="rtl">

خیلی وقت‌ها این سؤال پیش میاد که آیا اینترنت واقعی دقیقاً طبق ۷ لایه‌ی OSI پیاده‌سازی شده؟ جوابش اینه که OSI یک مدل تئوری و آموزشی عالی برای شفافیت ذهنیه، اما مدلی که در عمل پیاده‌سازی شده، مدل TCP/IP هست که ۴ لایه‌ی کاربردی داره.

نگاشت بین این دو مدل خیلی سرراسته:
- لایه‌های ۷، ۶ و ۵ در OSI یعنی Application، Presentation و Session، توی TCP/IP با هم ترکیب می‌شن و می‌شن لایه‌ی Application.
- لایه‌ی ۴ در OSI دقیقاً معادل لایه‌ی Transport در TCP/IP هست.
- لایه‌ی ۳ در OSI یعنی Network، توی TCP/IP بهش می‌گیم Internet.
- و لایه‌های ۲ و ۱ در OSI یعنی Data Link و Physical، توی TCP/IP کنار هم قرار می‌گیرن و می‌شن Network Access.

با این حال هنوز هم مهندس‌ها توی مکالمات روزمره از شماره‌های OSI استفاده می‌کنن؛ مثلاً می‌گن Layer 4 یا Layer 7 Load Balancer.

</div>
-->

---
layout: default
class: sc
section: Troubleshooting
---

<div class="sc-kicker">Practical Mental Framework</div>

# Troubleshooting Framework using OSI

<div class="sc-lead">Pinpoint network failures faster by mapping symptoms to their exact layer.</div>

<table class="sc-table mt-2" style="font-size: 1.02rem">
<thead>
<tr>
<th style="width: 34%">Symptom</th>
<th style="width: 18%">Layer</th>
<th>Where to Look</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color: #eaf0f8">Hostname won't resolve?</td>
<td><span class="sc-chip teal" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">Layer 7</span></td>
<td>DNS configuration and domain resolution</td>
</tr>
<tr>
<td style="color: #eaf0f8">Packets cannot reach host?</td>
<td><span class="sc-chip" style="font-size: 0.82rem; padding: 0.16rem 0.65rem; border-color: rgba(94,234,212,0.5); color: #99f6e4">Layer 3</span></td>
<td>IP addresses, routing tables, subnets</td>
</tr>
<tr>
<td style="color: #eaf0f8">Host reachable, connection refused?</td>
<td><span class="sc-chip gold" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">Layer 4</span></td>
<td>Port closed, TCP backlog, firewall rule</td>
</tr>
<tr>
<td style="color: #eaf0f8">Connection open, handshake fails?</td>
<td><span class="sc-chip" style="font-size: 0.82rem; padding: 0.16rem 0.65rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Layer 6 / 7</span></td>
<td>TLS certificate mismatch, cipher error</td>
</tr>
<tr>
<td style="color: #eaf0f8">Request arrives, reaches wrong service?</td>
<td><span class="sc-chip" style="font-size: 0.82rem; padding: 0.16rem 0.65rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Layer 7</span></td>
<td>Path routing, reverse proxy, API gateway</td>
</tr>
</tbody>
</table>

<div class="sc-chips mt-4" style="justify-content: center">
<span class="sc-chip good" style="font-size: 0.94rem">Isolate the failing layer first — then inspect its protocols and config</span>
</div>

<!--
<div dir="rtl">

در نهایت، بزرگ‌ترین ارزش عملی OSI Model توی کار روزمره، Troubleshooting هست. به جای اینکه کورکورانه همه‌چیز رو چک کنید، علائم مشکل رو به لایه‌ی مربوطه‌ش وصل می‌کنید:

- اگه Hostname اصلاً Resolve نمی‌شه، مشکل توی لایه‌ی ۷ و تنظیمات DNS هست.
- اگه Packet ها اصلاً به سرور مقصد نمی‌رسن، باید سراغ لایه‌ی ۳ برید؛ یعنی آدرس‌های IP، جداول Routing و Subnet ها.
- اگه سرور در دسترسه ولی اتصال رد می‌شه یا Connection Refused می‌گیرید، مشکل توی لایه‌ی ۴ هست؛ ممکنه Port بسته باشه، TCP Backlog پر شده باشه یا یک قانون Firewall جلوش رو گرفته باشه.
- اگه اتصال TCP باز می‌شه ولی Handshake شکست می‌خوره، باید لایه‌ی ۶ و ۷ رو ببینید؛ مثل عدم تطابق گواهی TLS یا خطای Cipher.
- و در نهایت اگه درخواست به سرور می‌رسه ولی می‌ره سراغ سرویس اشتباه، مشکل توی لایه‌ی ۷ هست؛ یعنی تنظیمات Path Routing، Reverse Proxy یا API Gateway.

ممنون که تا آخر این جلسه همراه بودید. اگه این ویدیو براتون مفید بود، لایک و سابسکرایب یادتون نره و توی جلسه‌ی بعدی می‌بینمتون!

</div>
-->
