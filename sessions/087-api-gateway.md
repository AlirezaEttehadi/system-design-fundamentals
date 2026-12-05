---
theme: default
title: API Gateway Pattern
info: |
  API Gateway Pattern — System Design Fundamentals, Session 87.
  A Persian-narrated educational video covering the client-facing problem in
  microservices, the gateway’s role and responsibilities, routing, auth vs
  authorization, rate limiting, aggregation, protocol translation, shared
  concerns, business-logic boundaries, availability, latency trade-offs,
  BFF, related patterns, implementation choices, and when to adopt a gateway.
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
  ogTitle: API Gateway Pattern
  ogDescription: One front door for many backend services
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 87</div>
<h1 style="font-size: 2.85rem; line-height: 1.05">API Gateway<br><span style="color:#99f6e4">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">One front door for many<br>backend services</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="55" :y="90" :scale="0.55" label="Web" :labelSize="12" />
    <ScGlyph kind="user" :x="55" :y="210" :scale="0.55" label="Mobile" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="55" :y1="90" :x2="210" :y2="150" color="#7dd3fc" :width="2" :gap1="24" :gap2="8" />
    <ScArrow :x1="55" :y1="210" :x2="210" :y2="150" color="#7dd3fc" :width="2" :gap1="24" :gap2="8" />
    <rect x="160" y="110" width="130" height="80" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="225" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API</text>
    <text x="225" y="168" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Gateway</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="290" :y1="130" :x2="380" :y2="55" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="22" />
    <ScArrow :x1="290" :y1="150" :x2="400" :y2="120" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="22" />
    <ScArrow :x1="290" :y1="160" :x2="400" :y2="190" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="22" />
    <ScArrow :x1="290" :y1="170" :x2="380" :y2="255" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="22" />
    <ScGlyph kind="app" :x="400" :y="50" :scale="0.42" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="420" :y="115" :scale="0.42" label="Product" :labelSize="11" />
    <ScGlyph kind="app" :x="420" :y="185" :scale="0.42" label="Order" :labelSize="11" />
    <ScGlyph kind="app" :x="400" :y="250" :scale="0.42" label="Review" :labelSize="11" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی هشتاد و هفتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوی ⁨API Gateway⁩ است: یک درِ ورودی پایدار برای کلاینت‌های خارجی، وقتی پشت صحنه چند سرویس جدا دارید.

بدون چنین ورودی‌ای، کلاینت باید بداند هر سرویس کجاست، چند بار روی شبکه رفت‌وبرگشت کند، و نگرانی‌های مشترک مثل احراز هویت یا محدودیت نرخ را خودش تکرار کند. ⁨API Gateway⁩ دقیقاً برای همین شکاف طراحی شده است.

در حدود دوازده تا پانزده دقیقه‌ی آینده، از مشکل تماس مستقیم شروع می‌کنیم، نقش و مسئولیت‌های درگاه را می‌بینیم، ریسک‌ها و بده‌بستان‌ها را مرور می‌کنیم، الگوهای مرتبط مثل ⁨BFF⁩ و ⁨service mesh⁩ را مقایسه می‌کنیم، و در پایان می‌پرسیم این الگو کی واقعاً می‌ارزد. بیایید از مشکل شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Problem</div>

# One Screen, Several Service Calls

<div class="sc-lead"><b>Product details · Reviews · Saved addresses</b> — each a separate backend call</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="150" :scale="0.7" label="Mobile app" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="90" :y1="150" :x2="340" :y2="55" color="#f87171" :width="2.1" :gap1="28" :gap2="22" label="~80ms" :lx="20" :ly="-18" labelColor="#fecaca" :labelSize="12" />
    <ScArrow :x1="90" :y1="150" :x2="380" :y2="150" color="#f87171" :width="2.1" :gap1="28" :gap2="22" label="~90ms" :lx="10" :ly="-16" labelColor="#fecaca" :labelSize="12" />
    <ScArrow :x1="90" :y1="150" :x2="340" :y2="245" color="#f87171" :width="2.1" :gap1="28" :gap2="22" label="~70ms" :lx="20" :ly="18" labelColor="#fecaca" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScGlyph kind="app" :x="380" :y="50" :scale="0.55" label="Product" :labelSize="12" />
    <ScGlyph kind="app" :x="420" :y="150" :scale="0.55" label="Review" :labelSize="12" />
    <ScGlyph kind="app" :x="380" :y="250" :scale="0.55" label="User" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="560" y="70" width="320" height="160" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="720" y="115" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Client must know</text>
    <text x="720" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">many service addresses</text>
    <text x="720" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">several network round trips</text>
    <text x="720" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">partial failures &amp; retries</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="460" y="295" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Illustrative example latencies — not guarantees</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

صفحه‌ی محصول روی موبایل را تصور کنید: جزئیات محصول، نظرات، و آدرس‌های ذخیره‌شده. اگر کلاینت مستقیم به سرویس‌ها زنگ بزند، برای یک صفحه باید چند تماس شبکه بزند—و این روی شبکه‌ی موبایل گران است.

سه مشکل اصلی اینجا دیده می‌شود. اول، کلاینت باید آدرس چند سرویس را بداند و نگه دارد. دوم، هر بخش صفحه یک ⁨round trip⁩ جدا می‌خواهد. سوم، کلاینت باید شکست جزئی، ⁨retry⁩، و ⁨timeout⁩ را برای هر تماس خودش مدیریت کند.

اعداد تأخیر روی اسلاید فقط نمونه‌ی آموزشی‌اند، نه تضمین واقعی. نکته‌ی مهم همان الگوی تماس مستقیم است: کلاینت به ساختار داخلی بک‌اند گره می‌خورد. در اسلاید بعد می‌بینیم این الگو چه کارهای تکراری و چه وابستگی‌هایی می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Coupling
---

<div class="sc-kicker">Coupling</div>

# Repeated Work and Backend Coupling

<div class="sc-lead">Edge concerns duplicated · Backend splits reach public clients</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="200" y="28" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Repeated concerns</text>
    <rect x="30" y="45" width="100" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="80" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Auth</text>
    <rect x="145" y="45" width="100" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="195" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Rate limits</text>
    <rect x="260" y="45" width="100" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="310" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">TLS</text>
    <rect x="85" y="115" width="100" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="135" y="148" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">CORS</text>
    <rect x="200" y="115" width="100" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="250" y="148" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Logging</text>
    <text x="200" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reimplemented per service</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="400" y1="40" x2="400" y2="260" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="660" y="28" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Backend changes reach clients</text>
    <text x="520" y="70" fill="#93a6bd" style="font-size:12px">Before</text>
    <rect x="480" y="85" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="540" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Product</text>
    <ScArrow :x1="610" :y1="110" :x2="660" :y2="110" color="#f4c14a" :width="2" />
    <text x="720" y="70" fill="#93a6bd" style="font-size:12px">After</text>
    <rect x="670" y="70" width="110" height="40" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="725" y="95" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Catalog</text>
    <rect x="670" y="120" width="110" height="40" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="725" y="145" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Pricing</text>
    <rect x="500" y="200" width="300" height="55" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="650" y="233" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Direct clients must change</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی هر سرویس خودش احراز هویت، محدودیت نرخ، ⁨TLS⁩، ⁨CORS⁩ و لاگ را پیاده می‌کند، کار تکراری زیاد می‌شود و احتمال ناهماهنگی بالا می‌رود. یک باگ یا سیاست ناقص در یک سرویس، کل لبه‌ی عمومی را ضعیف می‌کند.

مشکل دوم اتصال است. اگر ⁨Product⁩ را به ⁨Catalog⁩ و ⁨Pricing⁩ بشکنید، کلاینت‌هایی که مستقیم زنگ می‌زنند باید تغییر کنند—به‌خصوص نسخه‌های قدیمی اپ موبایل که هنوز در دست کاربران‌اند.

پس تماس مستقیم نه فقط شبکه را شلوغ می‌کند، بلکه ساختار داخلی را به دنیای بیرون لو می‌دهد. اسلاید بعد راه‌حل الگوی ⁨API Gateway⁩ را معرفی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is an API Gateway?

<div class="sc-lead"><b>One client-facing API</b> · Gateway routes to backend services</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="80" :scale="0.55" label="Web" :labelSize="12" />
    <ScGlyph kind="user" :x="70" :y="210" :scale="0.55" label="Mobile" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="70" :y1="80" :x2="280" :y2="145" color="#7dd3fc" :width="2.1" :gap1="24" :gap2="8" />
    <ScArrow :x1="70" :y1="210" :x2="280" :y2="145" color="#7dd3fc" :width="2.1" :gap1="24" :gap2="8" />
    <rect x="220" y="100" width="160" height="90" rx="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.4" />
    <text x="300" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">API Gateway</text>
    <text x="300" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one entry point</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="380" :y1="120" :x2="520" :y2="40" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="380" :y1="135" :x2="560" :y2="95" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="380" :y1="150" :x2="580" :y2="150" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="380" :y1="165" :x2="560" :y2="210" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="380" :y1="180" :x2="520" :y2="265" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="555" :y="35" :scale="0.42" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="595" :y="90" :scale="0.42" label="Product" :labelSize="11" />
    <ScGlyph kind="app" :x="615" :y="150" :scale="0.42" label="Order" :labelSize="11" />
    <ScGlyph kind="app" :x="595" :y="205" :scale="0.42" label="Payment" :labelSize="11" />
    <ScGlyph kind="app" :x="555" :y="260" :scale="0.42" label="Review" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="780" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Kong · NGINX</text>
    <text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Envoy · Spring Cloud</text>
    <text x="780" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">AWS API Gateway</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨API Gateway⁩ یک سرور بین کلاینت‌ها و سرویس‌های بک‌اند است. کلاینت‌ها همه‌ی درخواست‌ها را به یک ورودی واحد می‌فرستند؛ درگاه سرویس مناسب را انتخاب می‌کند و درخواست را جلو می‌دهد.

می‌توانید آن را مثل میز پذیرش یک ساختمان تصور کنید: مهمان آدرس همه‌ی اتاق‌ها را حفظ نمی‌کند؛ پذیرش می‌داند هر درخواست را کجا بفرستد. کلاینت فقط با یک ⁨API⁩ عمومی حرف می‌زند و ساختار داخلی پشت درگاه می‌ماند.

نمونه‌هایی که در منبع آمده‌اند شامل ⁨Kong⁩، ⁨NGINX⁩، ⁨Envoy⁩، ⁨Spring Cloud Gateway⁩ و ⁨AWS API Gateway⁩ هستند. در اسلاید بعد مسیر یک درخواست را قدم‌به‌قدم داخل همین درگاه دنبال می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Request Flow
---

<div class="sc-kicker">Request Flow</div>

# A Request’s Path Through the Gateway

<div class="sc-lead"><b>GET /orders/456</b> · TLS → Authenticate → Rate limit → Route → Log → Respond</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="150" :scale="0.6" label="Mobile" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="70" :y1="150" :x2="200" :y2="150" color="#7dd3fc" :width="2.2" :gap1="26" :gap2="6" />
    <rect x="205" y="40" width="420" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="415" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API Gateway</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="230" y="90" width="110" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="285" y="116" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">1 TLS</text>
    <rect x="355" y="90" width="110" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="410" y="116" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2 Auth</text>
    <rect x="480" y="90" width="120" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="540" y="116" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">3 Rate limit</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="260" y="155" width="110" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="315" y="181" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">4 Route</text>
    <rect x="390" y="155" width="110" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="445" y="181" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">5 Log</text>
    <rect x="520" y="155" width="110" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="575" y="181" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">6 Respond</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <ScArrow :x1="625" :y1="150" :x2="760" :y2="150" color="#a5b4fc" :width="2.2" :gap1="4" :gap2="22" />
    <ScGlyph kind="app" :x="800" :y="150" :scale="0.6" label="Order Service" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.56s">
    <text x="415" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cheap rejections before backend work</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید اپ موبایل درخواست ⁨GET /orders/456⁩ را می‌فرستد. مسیر معمول از ⁨TLS termination⁩ شروع می‌شود، بعد احراز هویت، بعد محدودیت نرخ، سپس تطبیق مسیر، ثبت لاگ، ارسال به سرویس سفارش، و برگرداندن پاسخ.

ترتیب این بررسی‌ها مهم است. چک‌های ارزان که می‌توانند ترافیک بد را زود رد کنند باید قبل از مصرف منابع بک‌اند انجام شوند—مثلاً توکن نامعتبر یا کلاینت بیش‌ازحد نباید تا سرویس سفارش جلو برود.

نکته‌ی عملی: روی اسلاید عمداً مقدار توکن نشان نمی‌دهیم؛ فقط مسیر منطقی درخواست را دنبال می‌کنیم. بعد از این جریان کلی، سراغ خود مسیریابی می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Routing</div>

# Request Routing

<div class="sc-lead">Match by path · method · version · header · hostname · traffic weight</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="160" height="80" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="110" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Gateway</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="190" :y1="55" :x2="280" :y2="40" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="4" />
    <ScArrow :x1="190" :y1="70" :x2="280" :y2="100" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="4" />
    <ScArrow :x1="190" :y1="85" :x2="280" :y2="160" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="4" />
    <ScArrow :x1="190" :y1="100" :x2="280" :y2="220" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="285" y="15" width="280" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="425" y="43" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">/orders/* → Order Service</text>
    <rect x="285" y="75" width="280" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="425" y="103" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">GET /orders → Query API</text>
    <rect x="285" y="135" width="280" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="425" y="163" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">POST /orders → Command API</text>
    <rect x="285" y="195" width="280" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="425" y="223" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">/v1 → old · /v2 → new</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="600" y="40" width="290" height="180" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="745" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Also match on</text>
    <text x="745" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Header · Hostname</text>
    <text x="745" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Traffic weight · Canary</text>
    <text x="745" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Use service discovery</text>
    <text x="745" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">not fixed instance IPs</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Route config needs clear ownership and review</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیریابی یعنی درگاه بر اساس ویژگی‌های درخواست تصمیم بگیرد درخواست به کدام سرویس برود. مسیر، متد ⁨HTTP⁩، نسخه‌ی ⁨API⁩، هدر، نام میزبان، یا حتی وزن ترافیک—مثلاً پنج درصد به ⁨canary⁩—همه می‌توانند معیار باشند.

مزیت بزرگ این است که تغییر داخلی از چشم کلاینت پنهان می‌ماند: کلاینت هنوز ⁨/orders⁩ را صدا می‌زند، حتی اگر پشت صحنه سرویس‌ها عوض شده باشند. معمولاً درگاه باید از ⁨service discovery⁩ استفاده کند، نه از آدرس ثابت نمونه‌ها؛ چون نمونه‌ها بالا و پایین می‌شوند.

کانفیگ مسیر هم خطرناک است: یک قانون اشتباه می‌تواند ترافیک را به جای غلط بفرستد. پس مالکیت روشن و بازبینی برای تغییرات مسیریابی لازم است. بعداً به همین ریسک در بخش دسترس‌پذیری برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: Auth
---

<div class="sc-kicker">Auth</div>

# Authenticate at the Edge; Authorize in Services

<div class="sc-lead"><b>Gateway: verify identity</b> · <b>Service: enforce domain permissions</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="140" :scale="0.55" label="Client" :labelSize="12" />
    <rect x="20" y="210" width="100" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="70" y="233" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">valid token</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="70" :y1="140" :x2="250" :y2="140" color="#7dd3fc" :width="2.1" :gap1="24" :gap2="6" />
    <rect x="255" y="70" width="220" height="140" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="365" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Gateway</text>
    <text x="365" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">verify identity</text>
    <text x="365" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">strip client headers</text>
    <text x="365" y="188" text-anchor="middle" fill="#93a6bd" style="font-size:12px">add trusted identity</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="475" :y1="140" :x2="600" :y2="140" color="#a5b4fc" :width="2.1" :gap1="4" :gap2="22" />
    <rect x="620" y="55" width="270" height="170" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="755" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order Service</text>
    <text x="755" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">User 42 → order 456?</text>
    <text x="755" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">domain authorization</text>
    <text x="755" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trust headers only</text>
    <text x="755" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">from the gateway</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

احراز هویت و مجوزدهی را قاطی نکنید. درگاه معمولاً هویت را در لبه بررسی می‌کند—مثلاً امضا و انقضای یک ⁨JWT⁩. گزینه‌های رایج در منبع شامل ⁨JWT⁩، ⁨OAuth 2.0/OIDC⁩، ⁨API key⁩ و ⁨mTLS⁩ هستند.

اما تصمیم دامنه‌ای مثل «آیا کاربر ۴۲ می‌تواند سفارش ۴۵۶ را ببیند؟» مال سرویس سفارش است؛ چون فقط آن سرویس قواعد مالکیت و کسب‌وکار را می‌داند.

اگر هویت را با هدرهای مورد اعتماد جلو می‌فرستید، درگاه باید نسخه‌ی کلاینت‌ساخته‌ی همان هدرها را اول حذف کند، بعد مقدار تأییدشده را بگذارد. سرویس‌ها هم باید این هدرها را فقط وقتی باور کنند که درخواست واقعاً از درگاه آمده باشد. در اسلاید بعد سراغ محدودیت نرخ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Rate Limits
---

<div class="sc-kicker">Rate Limiting</div>

# Protect Backends with Rate Limits

<div class="sc-lead"><b>Over limit → HTTP 429</b> · Shared counters across gateway instances</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="150" :scale="0.5" label="Client" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="70" :y1="150" :x2="180" :y2="80" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="18" />
    <ScArrow :x1="70" :y1="150" :x2="180" :y2="150" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="18" />
    <ScArrow :x1="70" :y1="150" :x2="180" :y2="220" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="18" />
    <ScGlyph kind="app" :x="210" :y="75" :scale="0.4" label="GW-1" :labelSize="11" />
    <ScGlyph kind="app" :x="210" :y="150" :scale="0.4" label="GW-2" :labelSize="11" />
    <ScGlyph kind="app" :x="210" :y="225" :scale="0.4" label="GW-3" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="210" :y1="75" :x2="380" :y2="150" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScArrow :x1="210" :y1="150" :x2="380" :y2="150" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScArrow :x1="210" :y1="225" :x2="380" :y2="150" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScGlyph kind="cache" :x="420" :y="150" :scale="0.55" label="Shared counters" :labelSize="12" />
    <text x="420" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e.g. Redis</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="470" :y1="130" :x2="600" :y2="80" color="#5eead4" :width="2" :gap1="28" :gap2="20" />
    <ScArrow :x1="470" :y1="170" :x2="600" :y2="220" color="#fb7185" :width="2" :gap1="28" :gap2="20" />
    <ScGlyph kind="app" :x="640" :y="70" :scale="0.45" label="Services" :labelSize="11" />
    <rect x="580" y="195" width="140" height="50" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="650" y="225" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">HTTP 429</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="780" y="90" fill="#93a6bd" style="font-size:12px">Fixed window</text>
    <text x="780" y="115" fill="#93a6bd" style="font-size:12px">Sliding window</text>
    <text x="780" y="140" fill="#93a6bd" style="font-size:12px">Token bucket</text>
    <text x="780" y="165" fill="#93a6bd" style="font-size:12px">Leaky bucket</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

محدودیت نرخ از بک‌اند در برابر ترافیک بیش‌ازحد محافظت می‌کند. وقتی کلاینت از حد بگذرد، پاسخ معمول ⁨HTTP 429⁩ است.

اگر هر نمونه‌ی درگاه شمارنده‌ی محلی خودش را داشته باشد، یک کلاینت می‌تواند با زدن چند نمونه، از حد کلی‌اش بیشتر رد شود. برای همین در استقرار چندنمونه‌ای، شمارنده‌های مشترک—مثلاً در ⁨Redis⁩—کمک می‌کنند همه‌ی نمونه‌ها یک حد واحد را اعمال کنند.

استراتژی‌هایی مثل ⁨fixed window⁩، ⁨sliding window⁩، ⁨token bucket⁩ و ⁨leaky bucket⁩ در منبع آمده‌اند؛ هیچ‌کدام همیشه بهترین نیست. گاهی هم برای ⁨endpoint⁩های گران، سهمیه‌ی ⁨tenant⁩، یا حد همزمانی، محدودیت‌های دقیق‌تری لازم است. بعد سراغ تجمیع درخواست می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Aggregation
---

<div class="sc-kicker">Aggregation</div>

# Request Aggregation for a Product Page

<div class="sc-lead"><b>One client request</b> · Parallel backend reads · Combined response</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="150" :scale="0.6" label="Mobile" :labelSize="12" />
    <ScArrow :x1="80" :y1="150" :x2="250" :y2="150" color="#7dd3fc" :width="2.2" flow :gap1="26" :gap2="6" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="255" y="95" width="170" height="110" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="340" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API Gateway</text>
    <text x="340" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fan-out reads</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="425" :y1="120" :x2="560" :y2="50" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="425" :y1="150" :x2="580" :y2="150" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="425" :y1="180" :x2="560" :y2="250" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="600" :y="45" :scale="0.45" label="Product" :labelSize="11" />
    <ScGlyph kind="app" :x="620" :y="150" :scale="0.45" label="Reviews" :labelSize="11" />
    <ScGlyph kind="app" :x="600" :y="250" :scale="0.45" label="Addresses" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="720" y="110" width="170" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="805" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">One combined</text>
    <text x="805" y="168" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">response</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای سه تماس جدا از موبایل، کلاینت یک درخواست به درگاه می‌فرستد؛ درگاه به‌صورت موازی جزئیات محصول، نظرات، و آدرس‌های ذخیره‌شده را می‌گیرد و یک پاسخ ترکیبی برمی‌گرداند.

این کار ⁨round trip⁩های کلاینت را کم می‌کند—مخصوصاً روی شبکه‌ی موبایل—اما منطق و تصمیم‌گیری شکست جزئی را به درگاه منتقل می‌کند. اگر نظرات دیر جواب بدهند، آیا صفحه بدون آن‌ها برگردد؟

تجمیع برای خواندن‌های مستقل مفید است، نه برای هر کاری. در اسلاید بعد مرز امن این الگو را دقیق‌تر می‌کشیم و به ⁨BFF⁩ هم اشاره می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Boundaries</div>

# Where Aggregation Belongs—and Where It Does Not

<div class="sc-lead">Independent reads fit · Business workflows stay out · Plan partial responses</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.1rem 1.2rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.2rem">Good fit</div>
<div class="sc-card-sub" style="margin-top:0.85rem; font-size:1.05rem; color:#eaf0f8">Independent reads</div>
<div class="mt-3 text-sm muted">Product · Reviews · Addresses in parallel</div>
<div class="mt-2 text-sm muted">Tight backend timeouts</div>
<div class="mt-2 text-sm muted">Define acceptable partial responses</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.1rem 1.2rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.2rem">Keep out</div>
<div class="sc-card-sub" style="margin-top:0.85rem; font-size:1.05rem; color:#eaf0f8">Business workflows</div>
<div class="mt-3 text-sm muted">Chained writes</div>
<div class="mt-2 text-sm muted">Multi-step transactions</div>
<div class="mt-2 text-sm muted">Domain rules in the gateway</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.4s">
    <rect x="120" y="5" width="680" height="55" rx="12" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Heavy aggregation may belong in a BFF layer</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تجمیع وقتی منطقی است که خواندن‌ها مستقل باشند و بتوانند موازی اجرا شوند. گردش‌کارهای کسب‌وکار، نوشتن‌های زنجیره‌ای، تراکنش‌های چندمرحله‌ای، و قواعد دامنه را داخل درگاه نگذارید؛ جای آن‌ها سرویس‌ها یا یک موتور گردش‌کار است.

حتی برای خواندن‌ها هم باید ⁨timeout⁩های کوتاه به بک‌اند بگذارید و از قبل تصمیم بگیرید پاسخ ناقص قابل قبول است یا نه. اگر تجمیع سنگین شد، اغلب بهتر است به لایه‌ی ⁨BFF⁩ منتقل شود—که بعداً جداگانه می‌بینیم.

قانون ساده: درگاه محل «چطور به سرویس برسیم» است، نه محل «کسب‌وکار چطور پیش برود».

</div>
-->

---
layout: default
class: sc
section: Protocols
---

<div class="sc-kicker">Protocol Translation</div>

# Public Protocol vs Internal Protocol

<div class="sc-lead"><b>REST + JSON</b> → Gateway → <b>gRPC + binary</b> · Response returns as JSON</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="140" :scale="0.6" label="Public client" :labelSize="12" />
    <rect x="30" y="210" width="120" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="233" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">REST / JSON</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="90" :y1="140" :x2="320" :y2="140" color="#7dd3fc" :width="2.2" :gap1="26" :gap2="6" label="request" :ly="-16" labelColor="#93a6bd" :labelSize="12" />
    <rect x="325" y="85" width="200" height="110" rx="16" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="425" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Gateway</text>
    <text x="425" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:13px">translate</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="525" :y1="140" :x2="720" :y2="140" color="#a5b4fc" :width="2.2" :gap1="4" :gap2="22" label="gRPC" :ly="-16" labelColor="#93a6bd" :labelSize="12" />
    <ScGlyph kind="app" :x="770" :y="140" :scale="0.6" label="Internal service" :labelSize="12" />
    <rect x="710" y="210" width="140" height="36" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="780" y="233" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">gRPC binary</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <path d="M770 175 C700 250, 250 250, 150 175" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 4" />
    <text x="460" y="255" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">response shaped back to JSON</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کلاینت عمومی و سرویس داخلی لازم نیست یک پروتکل داشته باشند. درگاه می‌تواند درخواست ⁨REST/JSON⁩ را بگیرد، آن را به ⁨gRPC⁩ داخلی تبدیل کند، و پاسخ باینری را دوباره به ⁨JSON⁩ برگرداند.

این جداسازی به تیم‌های داخلی اجازه می‌دهد پروتکل کارآمدتری انتخاب کنند، بدون اینکه اپ موبایل یا وب مجبور شود همان قرارداد را یاد بگیرد. ترجمه‌ی پروتکل یک مسئولیت لبه‌ای است—نه منطق کسب‌وکار. در اسلاید بعد بقیه‌ی نگرانی‌های مشترک لبه را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Shared Concerns
---

<div class="sc-kicker">Shared Concerns</div>

# Other Cross-Cutting Concerns

<div class="sc-lead">Operational work at the edge — keep response shaping mechanical</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="340" y="100" width="240" height="100" rx="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.4" />
    <text x="460" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">API Gateway</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="30" width="160" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Request IDs</text>
    <rect x="230" y="30" width="140" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="300" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Metrics</text>
    <rect x="550" y="30" width="140" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="620" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Caching</text>
    <rect x="720" y="30" width="160" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="800" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Timeouts</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="220" width="160" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="160" y="250" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Validation</text>
    <rect x="280" y="220" width="200" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="380" y="250" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Response shaping</text>
    <rect x="520" y="220" width="340" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="690" y="250" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Log bodies only under a clear data policy</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درگاه جای مناسبی برای نگرانی‌های عملیاتی مشترک است: شناسه‌ی درخواست برای ردیابی، متریک در سطح مسیر، کش وقتی صحت اجازه می‌دهد، ⁨timeout⁩، اعتبارسنجی ورودی، و شکل‌دهی مکانیکی پاسخ.

شکل‌دهی پاسخ باید مکانیکی بماند—مثلاً فیلدهای عمومی را کم یا مرتب کند—نه اینکه قواعد کسب‌وکار را اعمال کند. درباره‌ی لاگ بدنه‌ی درخواست و پاسخ هم احتیاط کنید: بدنه‌ها ممکن است داده شخصی، توکن، یا راز داشته باشند. سیاست روشن لازم است؛ معمولاً متادیتای مفید مثل ⁨request ID⁩، مسیر، تماس‌گیرنده، وضعیت و تأخیر کافی است.

حالا به یک مرز حیاتی می‌رسیم: منطق کسب‌وکار نباید داخل درگاه زندگی کند.

</div>
-->

---
layout: default
class: sc
section: Business Logic
---

<div class="sc-kicker">Boundary Rule</div>

# Keep Business Logic Out of the Gateway

<div class="sc-lead">How a request reaches a service · Not what the service does with it</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1.15rem 1.25rem; border-color:rgba(94,234,212,0.45)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.25rem">Gateway</div>
<div class="mt-4 text-base" style="color:#eaf0f8">Route</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Authenticate</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Limit</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Shape response</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:1.15rem 1.25rem; border-color:rgba(165,180,252,0.45)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.25rem">Service</div>
<div class="mt-4 text-base" style="color:#eaf0f8">Discounts</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Cancellation rules</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Ownership checks</div>
<div class="mt-2 text-base" style="color:#eaf0f8">Database updates</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.4s">
    <rect x="100" y="5" width="720" height="55" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="460" y="40" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">A discount rule in the gateway duplicates domain logic and couples teams</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر قانون تخفیف را داخل درگاه بگذارید، منطق دامنه را تکرار کرده‌اید و همه‌ی تیم‌ها به یک نقطه‌ی مشترک حساس می‌شوند. لغو سفارش، مالکیت، و به‌روزرسانی پایگاه داده هم مال سرویس‌اند.

قانون راهنما ساده است: درگاه مسئول ⁨چگونه⁩ درخواست به سرویس می‌رسد؛ سرویس مسئول ⁨چه کارهایی⁩ با آن درخواست می‌کند. این مرز را نگه دارید تا درگاه به مونولیت جدید تبدیل نشود.

تا اینجا مسئولیت‌ها را دیدیم. حالا می‌رویم سراغ اینکه خود درگاه چطور باید در تولید پایدار بماند.

</div>
-->

---
layout: default
class: sc
section: Availability
---

<div class="sc-kicker">Availability</div>

# Availability and Safe Operation

<div class="sc-lead"><b>Multiple stateless instances</b> · Shared state outside · Validate and roll out config carefully</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="60" :y="140" :scale="0.5" label="Clients" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="60" :y1="140" :x2="170" :y2="140" color="#7dd3fc" :width="2" :gap1="22" :gap2="20" />
    <ScGlyph kind="lb" :x="210" :y="140" :scale="0.55" label="Load balancer" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="60" color="#5eead4" :width="1.8" :gap1="24" :gap2="18" />
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="140" color="#5eead4" :width="1.8" :gap1="24" :gap2="18" />
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="220" color="#5eead4" :width="1.8" :gap1="24" :gap2="18" />
    <rect x="300" y="20" width="200" height="250" rx="14" fill="rgba(94,234,212,0.06)" stroke="#2a3f5c" stroke-dasharray="5 4" />
    <text x="400" y="45" text-anchor="middle" fill="#93a6bd" style="font-size:11px">across availability zones</text>
    <ScGlyph kind="app" :x="400" :y="80" :scale="0.42" label="GW A" :labelSize="11" />
    <ScGlyph kind="app" :x="400" :y="150" :scale="0.42" label="GW B" :labelSize="11" />
    <ScGlyph kind="app" :x="400" :y="220" :scale="0.42" label="GW C" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="400" :y1="80" :x2="560" :y2="80" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScArrow :x1="400" :y1="150" :x2="560" :y2="80" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScArrow :x1="400" :y1="220" :x2="560" :y2="80" color="#f4c14a" :width="1.7" :gap1="18" :gap2="8" />
    <ScGlyph kind="cache" :x="600" :y="80" :scale="0.45" label="Rate-limit store" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <ScArrow :x1="400" :y1="150" :x2="700" :y2="200" color="#a5b4fc" :width="1.8" :gap1="18" :gap2="20" />
    <ScGlyph kind="app" :x="750" :y="200" :scale="0.5" label="Backends" :labelSize="12" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درگاه یک قطعه‌ی حیاتی است. اگر فقط یک نمونه داشته باشید، می‌تواند به یک نقطه‌ی شکست واحد تبدیل شود و کل اپلیکیشن از بیرون غیرقابل دسترس شود.

در تولید معمولاً چند نمونه‌ی تقریباً بدون‌حالت، پشت یک لودبالانسر و اغلب در چند ⁨availability zone⁩ اجرا می‌شوند. وضعیت مشترک مثل شمارنده‌ی محدودیت نرخ را بیرون—در یک فروشگاه خارجی—نگه دارید.

چند نمونه همه‌ی حالت‌های شکست را حذف نمی‌کند. کانفیگ مسیریابی بد می‌تواند ترافیک را خراب کند؛ پس تغییرات را اعتبارسنجی کنید و به‌تدریج منتشر کنید. در اسلاید بعد هزینه‌ی تأخیر و گلوگاه شدن درگاه را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Latency &amp; Capacity</div>

# Added Latency and Bottlenecks

<div class="sc-lead">Extra hop + gateway processing · Monitor · Load test · Scale</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="90" :scale="0.5" label="Client" :labelSize="11" />
    <ScArrow :x1="70" :y1="90" :x2="230" :y2="90" color="#7dd3fc" :width="2" :gap1="22" :gap2="6" />
    <rect x="235" y="50" width="150" height="80" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="310" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Gateway</text>
    <text x="310" y="108" text-anchor="middle" fill="#fde68a" style="font-size:12px">+ hop</text>
    <ScArrow :x1="385" :y1="90" :x2="520" :y2="90" color="#a5b4fc" :width="2" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="560" :y="90" :scale="0.5" label="Service" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="170" width="520" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="300" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Decrypt · token checks · rate limits · logging</text>
    <text x="300" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Often a few milliseconds — can grow with plugins</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="600" y="50" width="290" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="745" y="95" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">If capacity is short</text>
    <text x="745" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">queue forms</text>
    <text x="745" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">throughput bottleneck</text>
    <text x="745" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Connection pooling</text>
    <text x="745" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Short plugin chains</text>
    <text x="745" y="260" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Careful caching</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درگاه یک پرش شبکه‌ی اضافه و کار پردازشی می‌آورد: رمزگشایی، بررسی توکن، محدودیت نرخ، لاگ، و احتمالاً افزونه‌ها. طبق راهنمای عمومی منبع، سربار اغلب چند میلی‌ثانیه است—اما این تضمین نیست و با زنجیره‌ی پلاگین می‌تواند رشد کند.

اگر ظرفیت کافی نباشد، درگاه خودش گلوگاه ⁨throughput⁩ می‌شود و صف تشکیل می‌شود. ⁨Connection pooling⁩، زنجیره‌ی کوتاه افزونه‌ها، و کش جایی که صحت اجازه می‌دهد کمک می‌کنند؛ ولی پایش، ⁨load test⁩ و مقیاس‌دهی ضروری‌اند.

پس درگاه هم باید مثل هر مسیر حیاتی دیگر مشاهده‌پذیر و مقیاس‌پذیر باشد. حالا می‌پرسیم: آیا همیشه یک درگاه برای همه‌ی کلاینت‌ها کافی است؟

</div>
-->

---
layout: default
class: sc
section: BFF
---

<div class="sc-kicker">BFF</div>

# One Gateway or a BFF per Client?

<div class="sc-lead"><b>Web BFF → richer responses</b> · <b>Mobile BFF → smaller payloads</b> · Optional thin shared edge</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="70" :scale="0.5" label="Web" :labelSize="11" />
    <ScGlyph kind="user" :x="70" :y="220" :scale="0.5" label="Mobile" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="70" :y1="70" :x2="200" :y2="140" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <ScArrow :x1="70" :y1="220" :x2="200" :y2="140" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <rect x="205" y="100" width="150" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="280" y="135" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Thin shared</text>
    <text x="280" y="158" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">edge gateway</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="355" :y1="120" :x2="470" :y2="60" color="#5eead4" :width="1.8" :gap1="4" :gap2="6" />
    <ScArrow :x1="355" :y1="160" :x2="470" :y2="220" color="#5eead4" :width="1.8" :gap1="4" :gap2="6" />
    <rect x="475" y="25" width="150" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="550" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web BFF</text>
    <text x="550" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">richer responses</text>
    <rect x="475" y="190" width="150" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="550" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Mobile BFF</text>
    <text x="550" y="243" text-anchor="middle" fill="#93a6bd" style="font-size:11px">smaller payloads</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="625" :y1="60" :x2="760" :y2="120" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="20" />
    <ScArrow :x1="625" :y1="225" :x2="760" :y2="160" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="800" :y="100" :scale="0.42" label="Product" :labelSize="11" />
    <ScGlyph kind="app" :x="800" :y="180" :scale="0.42" label="Order" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک درگاه واحد همیشه برای همه‌ی کلاینت‌ها مناسب نیست. وب ممکن است پاسخ غنی‌تر بخواهد؛ موبایل اغلب به ⁨payload⁩ کوچک‌تر نیاز دارد. الگوی ⁨Backend for Frontend⁩ برای هر نوع کلاینت یک لایه‌ی درگاه اختصاصی می‌سازد.

⁨BFF⁩ها می‌توانند مال تیم کلاینت باشند و تجمیع سنگین‌تر را میزبانی کنند. هزینه‌اش تعداد بیشتر اجزا و کمی منطق تکراری است. یک درگاه لبه‌ی نازک مشترک هم می‌تواند جلوی ⁨BFF⁩ها بنشیند و نگرانی‌های مشترک لبه را نگه دارد.

پس انتخاب «یک درگاه یا چند ⁨BFF⁩» به تنوع کلاینت‌ها و محل مالکیت بستگی دارد. حالا سه الگوی مرتبط را از هم جدا می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Related Patterns
---

<div class="sc-kicker">Related Patterns</div>

# Gateway vs Load Balancer vs Service Mesh

<div class="sc-lead">Related problems · Distinct roles · Large systems may use all three</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="60" :y="150" :scale="0.45" label="External" :labelSize="11" />
    <ScArrow :x1="60" :y1="150" :x2="150" :y2="150" color="#7dd3fc" :width="1.8" :gap1="20" :gap2="18" />
    <ScGlyph kind="lb" :x="185" :y="150" :scale="0.45" label="LB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="185" :y1="150" :x2="300" :y2="150" color="#5eead4" :width="1.8" :gap1="20" :gap2="6" />
    <rect x="305" y="105" width="150" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="380" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">API Gateway</text>
    <text x="380" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">north-south</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="455" :y1="150" :x2="560" :y2="90" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="455" :y1="150" :x2="560" :y2="210" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <rect x="520" y="30" width="360" height="240" rx="16" fill="rgba(165,180,252,0.06)" stroke="#a5b4fc" stroke-dasharray="6 4" />
    <text x="700" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Service mesh · east-west</text>
    <ScGlyph kind="app" :x="620" :y="120" :scale="0.42" label="Svc A" :labelSize="11" />
    <ScGlyph kind="app" :x="780" :y="120" :scale="0.42" label="Svc B" :labelSize="11" />
    <ScGlyph kind="app" :x="700" :y="210" :scale="0.42" label="Svc C" :labelSize="11" />
    <ScArrow :x1="620" :y1="120" :x2="780" :y2="120" color="#d8b4fe" :width="1.6" both :gap1="18" :gap2="18" />
    <ScArrow :x1="700" :y1="185" :x2="700" :y2="145" color="#d8b4fe" :width="1.5" :gap1="4" :gap2="18" />
  </g>
</svg>

<div class="sc-chips mt-1" style="justify-content:center">
<span class="sc-chip gold">LB: instances of one service</span>
<span class="sc-chip teal">Gateway: external API traffic</span>
<span class="sc-chip">Mesh: internal service calls</span>
</div>

<!--
<div dir="rtl" lang="fa">

سه نقش را جدا نگه دارید. ⁨Load balancer⁩ درخواست‌ها را بین نمونه‌های سالمِ یک سرویس پخش می‌کند. ⁨API Gateway⁩ ترافیک خارجی شمال‌جنوب را بر اساس ⁨API⁩ مسیر می‌دهد و ممکن است هنگام ارسال به بک‌اند خودش هم بین نمونه‌ها تعادل بار کند.

⁨Service mesh⁩ روی ارتباط داخلی شرق‌غرب تمرکز دارد و می‌تواند هویت، ⁨mTLS⁩، ⁨retry⁩ و متریک بین سرویس‌ها را تأمین کند. سیستم‌های بزرگ گاهی هر سه را با هم دارند؛ مهم این است نقش‌ها را قاطی نکنید و هر ابزار را برای مسئله‌ی خودش به‌کار ببرید.

</div>
-->

---
layout: default
class: sc
section: Implementations
---

<div class="sc-kicker">Implementations</div>

# Choosing an Implementation

<div class="sc-lead">Fit and trade-offs from the source — not a ranking</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
<div class="sc-card sc-in" style="--d:.06s; padding:0.85rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Managed cloud</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.92rem; color:#eaf0f8">Less to operate</div>
<div class="mt-2 text-sm muted">Provider limits &amp; pricing</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding:0.85rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Kong / APISIX</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.92rem; color:#eaf0f8">Plugin-based</div>
<div class="mt-2 text-sm muted">Operate control plane &amp; plugins</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding:0.85rem; border-color:rgba(125,211,252,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">NGINX / HAProxy</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.92rem; color:#eaf0f8">Thin routing &amp; TLS</div>
<div class="mt-2 text-sm muted">Fewer API-mgmt features without extensions</div>
</div>
</div>
<div class="sc-grid-2 mt-3" style="gap:0.7rem">
<div class="sc-card sc-in" style="--d:.26s; padding:0.85rem 1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Envoy / Envoy Gateway</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.92rem; color:#eaf0f8">Kubernetes and mesh-friendly</div>
<div class="mt-2 text-sm muted">More concepts to operate</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding:0.85rem 1rem; border-color:rgba(216,180,254,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#e9d5ff">Spring Cloud Gateway</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.92rem; color:#eaf0f8">Natural fit for Spring teams</div>
<div class="mt-2 text-sm muted">Tied to JVM and Spring ecosystem</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

انتخاب پیاده‌سازی به تیم و زمینه‌ی عملیاتی بستگی دارد، نه به یک رتبه‌بندی جهان‌شمول. درگاه مدیریت‌شده‌ی ابری عملیات کمتری می‌خواهد، ولی محدودیت و قیمت‌گذاری ارائه‌دهنده را می‌پذیرد.

⁨Kong⁩ و ⁨Apache APISIX⁩ مدل افزونه‌ای دارند و باید ⁨control plane⁩ و افزونه‌ها را اداره کنید. ⁨NGINX⁩ و ⁨HAProxy⁩ برای مسیریابی نازک و ⁨TLS⁩ قوی‌اند، اما بدون گسترش‌ها ویژگی‌های مدیریت ⁨API⁩ کمتری دارند.

⁨Envoy⁩ و ⁨Envoy Gateway⁩ با ⁨Kubernetes⁩ و ⁨mesh⁩ سازگارترند، ولی مفاهیم عملیاتی بیشتری دارند. ⁨Spring Cloud Gateway⁩ برای تیم‌های ⁨Spring⁩ طبیعی است و به اکوسیستم ⁨JVM⁩ گره می‌خورد. منبع این گزینه‌ها را با همین بده‌بستان‌ها معرفی می‌کند—بدون برتری قطعی. حالا کی اصلاً به درگاه نیاز دارید؟

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">When to Use</div>

# When Should You Use an API Gateway?

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.2rem">Gateway may help</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Several external services</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Shared edge rules</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Backend changes often</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Fewer mobile round trips</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Different public / internal protocols</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.2rem">Keep it simpler</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Monolith or one–two services</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">A proxy or load balancer may be enough</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Internal calls: discovery or mesh</div>
<div class="mt-2 text-sm muted">Don’t route everything through the public gateway</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

درگاه وقتی مفید است که کلاینت خارجی باید به چند سرویس برسد، قوانین مشترک باید یکدست در لبه اعمال شوند، ساختار بک‌اند زیاد عوض می‌شود، موبایل از کمتر شدن ⁨round trip⁩ سود می‌برد، یا پروتکل عمومی و داخلی فرق دارند.

برای یک مونولیت یا فقط یکی‌دو سرویس، درگاه ممکن است پیچیدگی بیشتری از سودش بیاورد؛ یک ⁨reverse proxy⁩ یا لودبالانسر ساده اغلب کافی است. تماس‌های داخلی سرویس‌به‌سرویس معمولاً با ⁨service discovery⁩ یا ⁨service mesh⁩ بهتر حل می‌شوند تا اینکه همه‌چیز از درگاه عمومی رد شود.

پس سؤال درست این نیست که «آیا مد روز است؟» بلکه این است که کدام درد را حل می‌کند و کدام پیچیدگی را اضافه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>

# One Entry Point · Shared Edge Concerns · Business Logic Stays in Services

<svg viewBox="0 0 920 260" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="120" :scale="0.5" label="Clients" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="80" :y1="120" :x2="230" :y2="120" color="#7dd3fc" :width="2.1" :gap1="22" :gap2="6" />
    <rect x="235" y="70" width="200" height="100" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="335" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API Gateway</text>
    <text x="335" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">edge rules only</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="435" :y1="120" :x2="560" :y2="70" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScArrow :x1="435" :y1="120" :x2="560" :y2="170" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="600" :y="60" :scale="0.45" label="Services" :labelSize="12" />
    <ScGlyph kind="app" :x="600" :y="170" :scale="0.45" label="Domain rules" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="700" y="80" width="190" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="795" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Business logic</text>
    <text x="795" y="138" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">stays here</text>
  </g>
</svg>

<div class="sc-kicker mt-2" style="justify-content:center; letter-spacing:0.08em">Closing Question</div>

# What Should Your Gateway Own?

<!--
<div dir="rtl" lang="fa">

⁨API Gateway⁩ یک ورودی پایدار برای کلاینت و جایی برای قوانین مشترک لبه است—مسیریابی، احراز هویت، محدودیت نرخ، ترجمه‌ی پروتکل، و نگرانی‌های عملیاتی. در عوض، یک پرش حیاتی اضافه می‌کند که باید دسترس‌پذیر، مشاهده‌پذیر، و متمرکز بر لبه بماند؛ منطق کسب‌وکار مال سرویس‌هاست.

سؤال پایانی برای سیستم خودتان: درگاه شما واقعاً باید مالک چه چیزی باشد؟ کدام کارها لبه‌ای‌اند و کدام‌ها باید داخل دامنه بمانند؟ به تعداد سرویس‌های خارجی، تنوع کلاینت‌ها، و ظرفیت عملیاتی‌تان فکر کنید.

ممنون که تا پایان همراه بودید.

</div>
-->
