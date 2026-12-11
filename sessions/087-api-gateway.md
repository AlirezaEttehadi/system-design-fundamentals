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

سلام، خوش اومدید به جلسه‌ی هشتاد و هفتم از ⁨System Design Fundamentals⁩. امروز الگوی ⁨API Gateway⁩ـه. یه در ورودی پایدار برای کلاینت‌های بیرونی، وقتی پشت صحنه چند سرویس جدا دارید.

بدون این ورودی، کلاینت باید بدونه هر سرویس کجاست، چند بار روی شبکه رفت و برگشت کنه، و نگرانی مشترک مثل احراز هویت یا محدودیت نرخ رو خودش تکرار کنه. ⁨API Gateway⁩ دقیقاً برای همین شکاف طراحی شده.

تو حدود دوازده تا پونزده دقیقه از مشکل تماس مستقیم شروع می‌کنیم. نقش و مسئولیت درگاه رو می‌بینیم، ریسک و ⁨trade-off⁩ رو، الگوهای مرتبط مثل ⁨BFF⁩ و ⁨service mesh⁩ رو مقایسه می‌کنیم، و آخرش می‌پرسیم کی واقعاً می‌ارزه.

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

صفحه‌ی محصول روی موبایل رو فرض کنید. جزئیات محصول، نظرات، و آدرس‌های ذخیره‌شده. اگه کلاینت مستقیم به سرویس‌ها زنگ بزنه، برای یه صفحه باید چند تماس شبکه بزنه. روی شبکه‌ی موبایل این گرونه.

سه تا مشکل اصلی این‌جاست. اول، کلاینت باید آدرس چند سرویس رو بدونه و نگه داره. دوم، هر بخش صفحه یه ⁨round trip⁩ جدا می‌خواد. سوم، کلاینت باید شکست جزئی، ⁨retry⁩، و ⁨timeout⁩ رو برای هر تماس خودش هندل کنه.

عددهای تأخیر روی اسلاید فقط نمونه‌ی آموزشی‌ان، تضمین واقعی نیستن. نکته‌ی مهم همون الگوی تماس مستقیمه: کلاینت به ساختار داخلی بک‌اند گره می‌خوره. اسلاید بعدی نشون می‌ده این الگو چه کار تکراری و چه وابستگی‌ای می‌سازه.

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

وقتی هر سرویس خودش احراز هویت، محدودیت نرخ، ⁨TLS⁩، ⁨CORS⁩، و لاگ رو پیاده می‌کنه، کار تکراری زیاد می‌شه و احتمال ناهماهنگی بالا می‌ره. یه باگ یا سیاست ناقص توی یه سرویس، کل لبه‌ی عمومی رو ضعیف می‌کنه.

مشکل دوم اتصاله. اگه ⁨Product⁩ رو به ⁨Catalog⁩ و ⁨Pricing⁩ بشکنید، کلاینت‌هایی که مستقیم زنگ می‌زنن باید تغییر کنن. مخصوصاً نسخه‌های قدیمی اپ موبایل که هنوز دست کاربرهاست.

پس تماس مستقیم فقط شبکه رو شلوغ نمی‌کنه. ساختار داخلی رو هم به دنیای بیرون لو می‌ده. اسلاید بعدی راه‌حل الگوی ⁨API Gateway⁩ رو معرفی می‌کنه.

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

⁨API Gateway⁩ یه سرور بین کلاینت‌ها و سرویس‌های بک‌انده. کلاینت‌ها همه‌ی درخواست‌ها رو به یه ورودی واحد می‌فرستن. درگاه سرویس مناسب رو انتخاب می‌کنه و درخواست رو جلو می‌ده.

مثل میز پذیرش یه ساختمون ببینیدش. مهمان آدرس همه‌ی اتاق‌ها رو حفظ نمی‌کنه. پذیرش می‌دونه هر درخواست رو کجا بفرسته. کلاینت فقط با یه ⁨API⁩ عمومی حرف می‌زنه و ساختار داخلی پشت درگاه می‌مونه.

نمونه‌هایی که توی منبع اومدن: ⁨Kong⁩، ⁨NGINX⁩، ⁨Envoy⁩، ⁨Spring Cloud Gateway⁩، و ⁨AWS API Gateway⁩. اسلاید بعدی مسیر یه درخواست رو قدم‌به‌قدم داخل همین درگاه دنبال می‌کنه.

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

فرض کنید اپ موبایل ⁨GET /orders/456⁩ می‌فرسته. مسیر معمول از ⁨TLS termination⁩ شروع می‌شه، بعد احراز هویت، بعد محدودیت نرخ، بعد تطبیق مسیر، ثبت لاگ، ارسال به سرویس سفارش، و برگردوندن پاسخ.

ترتیب این بررسی‌ها مهمه. چک ارزان که می‌تونه ترافیک بد رو زود رد کنه باید قبل از مصرف منابع بک‌اند انجام بشه. توکن نامعتبر یا کلاینت بیش‌ازحد نباید تا سرویس سفارش جلو بره.

نکته‌ی عملی: روی اسلاید عمداً مقدار توکن نشون نمی‌دیم. فقط مسیر منطقی درخواست رو دنبال می‌کنیم. بعد از این جریان کلی، می‌ریم سراغ خود مسیریابی.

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

مسیریابی یعنی درگاه بر اساس ویژگی‌های درخواست تصمیم بگیره درخواست به کدوم سرویس بره. مسیر، متد ⁨HTTP⁩، نسخه‌ی ⁨API⁩، هدر، نام میزبان، یا حتی وزن ترافیک. مثلاً پنج درصد به ⁨canary⁩. همه می‌تونن معیار باشن.

مزیت بزرگ اینه که تغییر داخلی از چشم کلاینت پنهان می‌مونه. کلاینت هنوز ⁨/orders⁩ رو صدا می‌زنه، حتی اگه پشت صحنه سرویس‌ها عوض شده باشن. معمولاً درگاه باید از ⁨service discovery⁩ استفاده کنه، نه از آدرس ثابت نمونه‌ها، چون نمونه‌ها بالا و پایین می‌شن.

کانفیگ مسیر هم خطرناکه. یه قانون اشتباه می‌تونه ترافیک رو به جای غلط بفرسته. پس مالکیت روشن و بازبینی برای تغییرات مسیریابی لازمه. بعداً به همین ریسک توی بخش دسترس‌پذیری برمی‌گردیم.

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

احراز هویت و مجوزدهی رو قاطی نکنید. درگاه معمولاً هویت رو لبه چک می‌کنه. مثلاً امضا و انقضای یه ⁨JWT⁩. گزینه‌های رایج توی منبع: ⁨JWT⁩، ⁨OAuth 2.0/OIDC⁩، ⁨API key⁩، و ⁨mTLS⁩.

تصمیم دامنه‌ای مثل «کاربر ۴۲ می‌تونه سفارش ۴۵۶ رو ببینه؟» مال سرویس سفارشه. فقط اون سرویس قاعده‌ی مالکیت و کسب‌وکار رو می‌دونه.

اگه هویت رو با هدرهای مورد اعتماد جلو می‌فرستید، درگاه باید نسخه‌ی کلاینت‌ساخته‌ی همون هدرها رو اول حذف کنه، بعد مقدار تأییدشده رو بذاره. سرویس‌ها هم باید این هدرها رو فقط وقتی باور کنن که درخواست واقعاً از درگاه اومده باشه. اسلاید بعدی می‌ریم سراغ محدودیت نرخ.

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

محدودیت نرخ بک‌اند رو در برابر ترافیک بیش‌ازحد محافظت می‌کنه. وقتی کلاینت از حد بگذره، پاسخ معمول ⁨HTTP 429⁩ـه.

اگه هر نمونه‌ی درگاه شمارنده‌ی محلی خودش رو داشته باشه، یه کلاینت می‌تونه با زدن چند نمونه، از حد کلیش بیشتر رد بشه. برای همین توی استقرار چندنمونه‌ای، شمارنده‌ی مشترک، مثلاً توی ⁨Redis⁩، کمک می‌کنه همه‌ی نمونه‌ها یه حد واحد رو اعمال کنن.

استراتژی‌هایی مثل ⁨fixed window⁩، ⁨sliding window⁩، ⁨token bucket⁩، و ⁨leaky bucket⁩ توی منبع اومدن. هیچ‌کدوم همیشه بهترین نیست. گاهی برای ⁨endpoint⁩ گرون، سهمیه‌ی ⁨tenant⁩، یا حد همزمانی، محدودیت دقیق‌تری لازمه. بعد می‌ریم سراغ تجمیع درخواست.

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

به‌جای سه تماس جدا از موبایل، کلاینت یه درخواست به درگاه می‌فرسته. درگاه موازی جزئیات محصول، نظرات، و آدرس‌های ذخیره‌شده رو می‌گیره و یه پاسخ ترکیبی برمی‌گردونه.

این کار ⁨round trip⁩ کلاینت رو کم می‌کنه، مخصوصاً روی شبکه‌ی موبایل. ولی منطق و تصمیم شکست جزئی رو می‌ندازه روی درگاه. اگه نظرات دیر جواب بدن، صفحه بدون اونا برگرده یا نه؟

تجمیع برای خوندن‌های مستقل مفیده، نه برای هر کاری. اسلاید بعدی مرز امن این الگو رو دقیق‌تر می‌کشه و به ⁨BFF⁩ هم اشاره می‌کنه.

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

تجمیع وقتی منطقیه که خوندن‌ها مستقل باشن و بتونن موازی اجرا بشن. محصول، نظرات، و آدرس‌ها کنار هم. ⁨timeout⁩ کوتاه به بک‌اند بذارید و از قبل تصمیم بگیرید پاسخ ناقص قابل قبوله یا نه.

گردش‌کار کسب‌وکار، نوشتن زنجیره‌ای، تراکنش چندمرحله‌ای، و قاعده‌ی دامنه رو داخل درگاه نذار. جاشون سرویس‌هاست، یا یه موتور گردش‌کار. اگه تجمیع سنگین شد، اغلب بهتره بره لایه‌ی ⁨BFF⁩، که بعداً جداگانه می‌بینیم.

قانون ساده: درگاه محل «چطور به سرویس برسیم»ـه، نه محل «کسب‌وکار چطور پیش بره».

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

کلاینت عمومی و سرویس داخلی لازم نیست یه پروتکل داشته باشن. درگاه می‌تونه درخواست ⁨REST/JSON⁩ رو بگیره، به ⁨gRPC⁩ داخلی تبدیلش کنه، و پاسخ باینری رو دوباره به ⁨JSON⁩ برگردونه.

این جداسازی به تیم داخلی اجازه می‌ده پروتکل کارآمدتری انتخاب کنه، بدون اینکه اپ موبایل یا وب مجبور بشه همون قرارداد رو یاد بگیره. ترجمه‌ی پروتکل یه مسئولیت لبه‌ایه، نه منطق کسب‌وکار. اسلاید بعدی بقیه‌ی نگرانی‌های مشترک لبه رو مرور می‌کنه.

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

درگاه جای مناسبی برای نگرانی عملیاتی مشترکه. شناسه‌ی درخواست برای ردیابی، متریک در سطح مسیر، کش وقتی صحت اجازه می‌ده، ⁨timeout⁩، اعتبارسنجی ورودی، و شکل‌دهی مکانیکی پاسخ.

شکل‌دهی پاسخ باید مکانیکی بمونه. مثلاً فیلدهای عمومی رو کم یا مرتب کنه. نه اینکه قاعده‌ی کسب‌وکار اعمال کنه. درباره‌ی لاگ بدنه‌ی درخواست و پاسخ هم احتیاط کنید. بدنه ممکنه داده‌ی شخصی، توکن، یا راز داشته باشه. سیاست روشن لازمه. معمولاً متادیتای مفید مثل ⁨request ID⁩، مسیر، تماس‌گیرنده، وضعیت، و تأخیر کافیه.

حالا به یه مرز حیاتی می‌رسیم. منطق کسب‌وکار نباید داخل درگاه زندگی کنه.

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

اگه قانون تخفیف رو داخل درگاه بذارید، منطق دامنه رو تکرار کردید و همه‌ی تیم‌ها به یه نقطه‌ی مشترک حساس می‌شن. لغو سفارش، چک مالکیت، و آپدیت دیتابیس هم مال سرویس‌ان.

روی اسلاید مرز روشنِ. سمت درگاه: مسیریابی، احراز هویت، محدودیت، شکل‌دادن پاسخ. سمت سرویس: تخفیف، قاعده‌ی لغو، چک مالکیت، آپدیت دیتابیس.

قانون راهنما: درگاه مسئول چگونه‌ست، یعنی درخواست چطور به سرویس می‌رسه. سرویس مسئول چیسته، یعنی با اون درخواست چه کار می‌کنه. این مرز رو نگه دارید تا درگاه به مونولیت جدید تبدیل نشه.

تا اینجا مسئولیت‌ها رو دیدیم. حالا می‌ریم سراغ اینکه خود درگاه چطور باید توی پروداکشن پایدار بمونه.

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

درگاه یه قطعه‌ی حیاتیه. اگه فقط یه نمونه داشته باشید، می‌تونه ⁨single point of failure⁩ بشه و کل اپ از بیرون از دسترس بره.

توی پروداکشن معمولاً چند نمونه‌ی تقریباً بدون‌حالت، پشت یه لودبالانسر، و اغلب توی چند ⁨availability zone⁩ اجرا می‌شن. وضعیت مشترک مثل شمارنده‌ی محدودیت نرخ رو بیرون نگه دارید، توی یه ⁨store⁩ خارجی.

چند نمونه همه‌ی حالت‌های شکست رو حذف نمی‌کنه. کانفیگ مسیریابی بد می‌تونه ترافیک رو خراب کنه. پس تغییرات رو اعتبارسنجی کنید و آروم منتشر کنید. اسلاید بعدی هزینه‌ی تأخیر و گلوگاه شدن درگاه رو می‌بینه.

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

درگاه یه پرش شبکه‌ی اضافه و کار پردازشی میاره. رمزگشایی، بررسی توکن، محدودیت نرخ، لاگ، و احتمالاً افزونه. طبق راهنمای عمومی منبع، سربار اغلب چند میلی‌ثانیه‌ست. این تضمین نیست و با زنجیره‌ی پلاگین می‌تونه رشد کنه.

اگه ظرفیت کافی نباشه، درگاه خودش گلوگاه ⁨throughput⁩ می‌شه و صف تشکیل می‌شه. ⁨Connection pooling⁩، زنجیره‌ی کوتاه افزونه‌ها، و کش جایی که صحت اجازه می‌ده کمک می‌کنن. ولی پایش، ⁨load test⁩، و مقیاس‌دهی ضروری‌ان.

پس درگاه هم باید مثل هر مسیر حیاتی دیگه مشاهده‌پذیر و مقیاس‌پذیر باشه. حالا می‌پرسیم: همیشه یه درگاه برای همه‌ی کلاینت‌ها کافیه؟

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

یه درگاه واحد همیشه برای همه‌ی کلاینت‌ها مناسب نیست. وب ممکنه پاسخ غنی‌تر بخواد. موبایل اغلب به ⁨payload⁩ کوچیک‌تر نیاز داره. الگوی ⁨Backend for Frontend⁩ برای هر نوع کلاینت یه لایه‌ی درگاه اختصاصی می‌سازه.

⁨BFF⁩ها می‌تونن مال تیم کلاینت باشن و تجمیع سنگین‌تر رو میزبانی کنن. هزینه‌ش تعداد بیشتر اجزا و کمی منطق تکرارشه. یه درگاه لبه‌ی نازک مشترک هم می‌تونه جلوی ⁨BFF⁩ها بشینه و نگرانی مشترک لبه رو نگه داره.

پس انتخاب «یه درگاه یا چند ⁨BFF⁩» به تنوع کلاینت‌ها و محل مالکیت بستگی داره. حالا سه الگوی مرتبط رو از هم جدا می‌کنیم.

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

سه نقش رو جدا نگه دارید. مسئله‌ها به هم مربوطن، نقش‌ها یکی نیستن، و سیستم بزرگ گاهی هر سه رو با هم داره.

⁨Load balancer⁩ درخواست‌ها رو بین نمونه‌های سالمِ یک سرویس پخش می‌کنه. ⁨API Gateway⁩ ترافیک خارجی شمال‌جنوب رو بر اساس ⁨API⁩ مسیر می‌ده، و ممکنه موقع ارسال به بک‌اند خودش هم بین نمونه‌ها تعادل بار کنه.

⁨Service mesh⁩ روی ارتباط داخلی شرق‌غرب تمرکز داره و می‌تونه هویت، ⁨mTLS⁩، ⁨retry⁩، و متریک بین سرویس‌ها رو تأمین کنه. مهم اینه نقش‌ها رو قاطی نکنید و هر ابزار رو برای مسئله‌ی خودش به‌کار ببرید.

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

انتخاب پیاده‌سازی به تیم و زمینه‌ی عملیاتی بستگی داره، نه به یه رتبه‌بندی جهانی. منبع این گزینه‌ها رو با همین ⁨trade-off⁩ها معرفی می‌کنه، بدون برتری قطعی.

درگاه مدیریت‌شده‌ی ابری عملیات کمتری می‌خواد، ولی محدودیت و قیمت‌گذاری ارائه‌دهنده رو می‌پذیرید. ⁨Kong⁩ و ⁨Apache APISIX⁩ مدل افزونه‌ای دارن و باید ⁨control plane⁩ و افزونه‌ها رو اداره کنید. ⁨NGINX⁩ و ⁨HAProxy⁩ برای مسیریابی نازک و ⁨TLS⁩ قوی‌ان، ولی بدون گسترش، ویژگی مدیریت ⁨API⁩ کمتری دارن.

⁨Envoy⁩ و ⁨Envoy Gateway⁩ با ⁨Kubernetes⁩ و ⁨mesh⁩ سازگارترن، ولی مفهوم عملیاتی بیشتری دارن. ⁨Spring Cloud Gateway⁩ برای تیم‌های ⁨Spring⁩ طبیعیه و به اکوسیستم ⁨JVM⁩ گره می‌خوره. حالا کی اصلاً به درگاه نیاز دارید؟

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

درگاه وقتی مفیده که کلاینت خارجی باید به چند سرویس برسه، قانون مشترک باید یکدست لبه اعمال بشه، ساختار بک‌اند زیاد عوض می‌شه، موبایل از کمتر شدن ⁨round trip⁩ سود می‌بره، یا پروتکل عمومی و داخلی فرق دارن.

برای یه مونولیت، یا فقط یکی‌دو سرویس، درگاه ممکنه پیچیدگی بیشتری از سودش بیاره. یه ⁨reverse proxy⁩ یا لودبالانسر ساده اغلب کافیه. تماس داخلی سرویس‌به‌سرویس معمولاً با ⁨service discovery⁩ یا ⁨service mesh⁩ بهتر حل می‌شه، تا اینکه همه‌چیز از درگاه عمومی رد بشه.

سوال درست این نیست که مد روزه یا نه. سوال اینه کدوم درد رو حل می‌کنه و کدوم پیچیدگی رو اضافه می‌کنه.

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

⁨API Gateway⁩ یه ورودی پایدار برای کلاینته و جایی برای قانون مشترک لبه. مسیریابی، احراز هویت، محدودیت نرخ، ترجمه‌ی پروتکل، و نگرانی عملیاتی. در عوض یه پرش حیاتی اضافه می‌کنه که باید در دسترس، مشاهده‌پذیر، و متمرکز بر لبه بمونه. منطق کسب‌وکار مال سرویس‌هاست.

سوال پایانی برای سیستم خودتون: درگاه شما واقعاً باید مالک چی باشه؟ کدوم کارها لبه‌ای‌ان و کدوم‌ها باید داخل دامنه بمونن؟ به تعداد سرویس‌های خارجی، تنوع کلاینت‌ها، و ظرفیت عملیاتیتون فکر کنید.

مرسی که تا آخر موندید.

</div>
-->
