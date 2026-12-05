---
theme: default
title: Service Mesh
info: |
  Service Mesh — System Design Fundamentals, Session 93.
  A Persian-narrated educational video covering why service-to-service calls need
  consistent networking behavior, limits of library approaches, data plane and
  control plane architecture, request flow, traffic management and retry safety,
  canaries, mTLS versus user authorization, observability limits, cost trade-offs,
  sidecarless designs, gateway comparison, implementation options, adoption
  criteria, and staged rollout.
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
  ogTitle: Service Mesh
  ogDescription: Consistent service-to-service networking
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 93</div>
<h1 style="font-size: 2.85rem; line-height: 1.05">Service<br><span style="color:#99f6e4">Mesh</span></h1>
<div class="mt-4 text-xl muted leading-snug">Consistent Service-to-Service<br>Networking</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="400" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="240" y="64" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Control plane</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <path d="M140 85 V115" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <path d="M340 85 V115" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="50" y="120" width="160" height="150" rx="14" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="6 4" />
    <rect x="70" y="140" width="120" height="55" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2" />
    <text x="130" y="174" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">App</text>
    <rect x="70" y="210" width="120" height="40" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="130" y="236" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Proxy</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="270" y="120" width="160" height="150" rx="14" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="6 4" />
    <rect x="290" y="140" width="120" height="55" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2" />
    <text x="350" y="174" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">App</text>
    <rect x="290" y="210" width="120" height="40" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="350" y="236" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Proxy</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <path d="M190 230 H270" stroke="#5eead4" stroke-width="2.2" fill="none" />
    <circle cx="190" cy="230" r="3.5" fill="#5eead4" />
    <circle cx="270" cy="230" r="3.5" fill="#5eead4" />
    <text x="240" y="300" text-anchor="middle" fill="#93a6bd" style="font-size:12px">apps beside proxies · control plane configures</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی نود و سوم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Service Mesh⁩ است: لایه‌ای برای شبکه‌ی سرویس‌به‌سرویس که رفتارهایی مثل ⁨timeout⁩، ⁨retry⁩، رمزنگاری، و مشاهده‌پذیری را به‌شکل یکنواخت فراهم می‌کند.

وقتی ده‌ها سرویس مستقل با هم حرف می‌زنند، هر تماس شبکه فقط «وصل شدن» نیست؛ باید قابل‌اعتماد، امن، و قابل‌اندازه‌گیری باشد. اگر این کارها را داخل هر برنامه تکرار کنیم، خیلی زود سیاست‌ها از هم فاصله می‌گیرند.

در حدود دوازده تا پانزده دقیقه‌ی آینده، معماری ⁨data plane⁩ و ⁨control plane⁩ را می‌بینیم، قابلیت‌ها و محدودیت‌ها را مرور می‌کنیم، هزینه‌ها و گزینه‌های بدون ⁨sidecar⁩ را بررسی می‌کنیم، و در پایان می‌پرسیم این پیچیدگی کی واقعاً می‌ارزد. بیایید از کار شبکه‌ای هر تماس شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Needs
---

<div class="sc-kicker">The Need</div>

# Service-to-Service Calls Need More Than Connectivity

<div class="sc-lead"><b>Timeouts · Retries · Load Balancing · Encryption · Metrics &amp; Tracing</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="120" :y="150" :scale="0.65" label="Order" :labelSize="13" />
    <ScGlyph kind="app" :x="460" :y="70" :scale="0.55" label="Payment" :labelSize="12" />
    <ScGlyph kind="app" :x="460" :y="230" :scale="0.55" label="Shipping" :labelSize="12" />
    <ScGlyph kind="app" :x="780" :y="150" :scale="0.55" label="Inventory" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="120" :y1="150" :x2="460" :y2="70" color="#7dd3fc" :width="2" :gap1="28" :gap2="22" />
    <ScArrow :x1="120" :y1="150" :x2="460" :y2="230" color="#7dd3fc" :width="2" :gap1="28" :gap2="22" />
    <ScArrow :x1="460" :y1="70" :x2="780" :y2="150" color="#a5b4fc" :width="1.8" :gap1="22" :gap2="22" />
    <ScArrow :x1="460" :y1="230" :x2="780" :y2="150" color="#a5b4fc" :width="1.8" :gap1="22" :gap2="22" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="250" y="20" width="110" height="32" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="305" y="41" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Timeouts</text>
    <rect x="200" y="250" width="100" height="32" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="250" y="271" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Retries</text>
    <rect x="560" y="20" width="130" height="32" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="625" y="41" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Load Balancing</text>
    <rect x="580" y="250" width="110" height="32" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="635" y="271" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Encryption</text>
    <rect x="380" y="135" width="150" height="32" rx="8" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="455" y="156" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Metrics &amp; Tracing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی سرویس سفارش به پرداخت، ارسال، یا موجودی زنگ می‌زند، فقط اتصال شبکه کافی نیست. هر تماس به رفتارهای مشترک نیاز دارد: ⁨timeout⁩ تا منتظر نماند، ⁨retry⁩ برای خطای موقت، ⁨load balancing⁩ بین نمونه‌های سالم، رمزنگاری ترافیک، و متریک و ⁨tracing⁩ برای دیدن سلامت مسیر.

نکته‌ی مهم این است که این‌ها منطق کسب‌وکار سرویس سفارش نیستند. سرویس سفارش می‌خواهد «پرداخت را شروع کن»؛ اینکه ⁨timeout⁩ چند ثانیه باشد یا چطور ⁨retry⁩ شود، نگرانی شبکه‌ای است که روی تقریباً همه‌ی یال‌های گراف سرویس‌ها تکرار می‌شود.

اگر این نگرانی‌ها را یک‌دست نکنیم، هر تیم نسخه‌ی خودش را می‌نویسد و رفتار سیستم ناهمگون می‌شود. اسلاید بعد می‌بینیم گذاشتن این منطق داخل کتابخانه‌های برنامه چه محدودیت‌هایی دارد.

</div>
-->

---
layout: default
class: sc
section: Libraries
---

<div class="sc-kicker">Library Approach</div>

# Libraries Put Networking Logic in Every Codebase

<div class="sc-lead"><b>Java · Go · Python</b> — duplicated behavior · uneven policies · slow upgrades</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="25" width="260" height="250" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="170" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Java</text>
    <rect x="70" y="85" width="200" height="45" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="170" y="113" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order service</text>
    <rect x="70" y="150" width="200" height="95" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Networking lib</text>
    <text x="170" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retries · TLS · metrics</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="330" y="25" width="260" height="250" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="460" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Go</text>
    <rect x="360" y="85" width="200" height="45" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="460" y="113" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payment service</text>
    <rect x="360" y="150" width="200" height="95" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Networking lib</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">different defaults</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="620" y="25" width="260" height="250" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="750" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Python</text>
    <rect x="650" y="85" width="200" height="45" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="750" y="113" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Shipping service</text>
    <rect x="650" y="150" width="200" height="95" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Networking lib</text>
    <text x="750" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own upgrade cycle</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک راه‌حل رایج این است که رفتار شبکه را داخل کتابخانه‌های برنامه بگذاریم. در محیطی که همه با یک زبان کار می‌کنند، این روش می‌تواند خوب کار کند: یک کتابخانه مشترک، یک سیاست نسبتاً یکسان.

اما وقتی جاوا، ⁨Go⁩، و پایتون هم‌زمان در سیستم هستند، هر زبان کتابخانه‌ی خودش را می‌خواهد. رفتار تکراری می‌شود، سیاست‌ها ناهمگون می‌مانند، و ارتقای یک قابلیت شبکه—مثلاً تغییر سیاست ⁨retry⁩—ممکن است از تیم‌های مختلف بخواهد که به‌روز کنند، بیلد بگیرند، و دوباره دیپلوی کنند.

پس کتابخانه «کار می‌کند»، ولی مقیاس سیاست یکنواخت در سیستم چندزبانه سخت می‌شود. سؤال بعدی: اگر این نگرانی‌ها را از کد برنامه بیرون بکشیم چه می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Service Mesh?

<div class="sc-lead">Move networking concerns into infrastructure · apps make normal calls · proxies handle networking</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="340" height="220" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="230" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Service A</text>
    <rect x="95" y="95" width="270" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="230" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Business logic only</text>
    <text x="230" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ordinary network call</text>
    <rect x="95" y="185" width="270" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="230" y="219" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Proxy · networking</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <path d="M400 212 H520" stroke="#5eead4" stroke-width="2.4" fill="none" />
    <circle cx="400" cy="212" r="3.5" fill="#5eead4" />
    <circle cx="520" cy="212" r="3.5" fill="#5eead4" />
    <text x="460" y="198" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">mesh traffic</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="520" y="40" width="340" height="220" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="690" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Service B</text>
    <rect x="555" y="95" width="270" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="690" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Business logic only</text>
    <text x="690" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ordinary network call</text>
    <rect x="555" y="185" width="270" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="690" y="219" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Proxy · networking</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Service Mesh⁩ لایه‌ی زیرساختی اختصاصی برای ارتباط سرویس‌به‌سرویس است. ایده‌ی اصلی: نگرانی‌های شبکه را از کد برنامه به زیرساخت منتقل کنید.

برنامه همچنان تماس شبکه‌ی معمولی می‌زند—مثلاً به نام سرویس پرداخت. پراکسی‌های کنار سرویس، رفتارهایی مثل ⁨timeout⁩، ⁨retry⁩، رمزنگاری، و متریک را به‌جای برنامه انجام می‌دهند. منطق کسب‌وکار داخل اپ می‌ماند؛ منطق شبکه روی پراکسی می‌نشیند.

پس مش یک «جابه‌جایی مسئولیت» است، نه جادو. برنامه ساده‌تر می‌ماند، و سیاست شبکه یک‌جا و بیرون از کد زبان‌های مختلف مدیریت می‌شود. حالا دو بخش اصلی معماری را از هم جدا می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Architecture</div>

# Two Parts: Data Plane and Control Plane

<div class="sc-lead"><b>Data plane:</b> carries traffic · <b>Control plane:</b> configures proxies</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="200" y="15" width="520" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="49" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Control plane · configures proxies</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <path d="M300 70 V105" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <path d="M460 70 V105" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <path d="M620 70 V105" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="110" width="840" height="170" rx="16" fill="rgba(94,234,212,0.05)" stroke="#5eead4" stroke-dasharray="6 4" />
    <text x="460" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Data plane · carries service traffic</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="90" y="160" width="100" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="140" y="191" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">App</text>
    <rect x="210" y="165" width="100" height="40" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="260" y="191" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <path d="M310 185 H400" stroke="#5eead4" stroke-width="2.2" fill="none" />
    <rect x="400" y="165" width="100" height="40" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="450" y="191" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <rect x="520" y="160" width="100" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="570" y="191" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">App</text>
    <rect x="680" y="165" width="100" height="40" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="730" y="191" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <rect x="680" y="220" width="100" height="40" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="730" y="246" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">App</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ⁨service mesh⁩ را می‌توان به دو بخش فکر کرد. ⁨Data plane⁩ همان صفحه‌ی داده است: جایی که ترافیک واقعی سرویس‌ها جریان دارد—معمولاً از طریق پراکسی‌های کنار هر سرویس. ⁨Control plane⁩ صفحه‌ی کنترل است: سرویس‌ها و نمونه‌های سالم را می‌شناسد، قوانین مسیریابی و سیاست‌ها را پخش می‌کند، و پراکسی‌ها را پیکربندی می‌کند.

درخواست کاربر یا سرویس معمولاً از ⁨control plane⁩ رد نمی‌شود؛ از پراکسی به پراکسی می‌رود. ⁨Control plane⁩ مثل مغز پیکربندی است، نه مثل یک ⁨hop⁩ اجباری در مسیر درخواست.

این تمایز را نگه دارید؛ چون بقیه‌ی جلسه روی همین دو لایه سوار می‌شود. اول جزئیات ⁨data plane⁩ و ⁨sidecar⁩ را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Data Plane
---

<div class="sc-kicker">Data Plane</div>

# The Data Plane: Sidecar Proxies

<div class="sc-lead">A proxy beside each service instance · traffic passes through the proxy</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="360" height="230" rx="16" fill="rgba(21,35,56,0.75)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="220" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Pod · Order</text>
    <rect x="80" y="80" width="140" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2" />
    <text x="150" y="122" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order app</text>
    <rect x="240" y="85" width="130" height="60" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="305" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Sidecar</text>
    <path d="M220 115 H240" stroke="#f4c14a" stroke-width="2" fill="none" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="30" width="360" height="230" rx="16" fill="rgba(21,35,56,0.75)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="700" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Pod · Payment</text>
    <rect x="560" y="85" width="130" height="60" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="625" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Sidecar</text>
    <rect x="710" y="80" width="140" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2" />
    <text x="780" y="122" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Payment app</text>
    <path d="M690 115 H710" stroke="#f4c14a" stroke-width="2" fill="none" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <path d="M370 115 H520" stroke="#5eead4" stroke-width="2.4" fill="none" marker-end="url(#arrow)" />
    <text x="445" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">request</text>
    <path d="M520 155 H370" stroke="#a5b4fc" stroke-width="2" stroke-dasharray="6 4" fill="none" />
    <text x="445" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">response</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Istio &amp; Consul: Envoy · Linkerd: lightweight Rust proxy</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در طراحی سنتی مش، ⁨data plane⁩ از ⁨sidecar proxy⁩ها ساخته می‌شود: یک پراکسی کنار هر نمونه‌ی سرویس—اغلب به‌صورت کانتینر دوم داخل همان ⁨pod⁩ در ⁨Kubernetes⁩. ترافیک به‌شکل شفاف از این پراکسی‌ها عبور می‌کند.

مسیر را دنبال کنید: سرویس سفارش درخواست را می‌فرستد؛ ⁨sidecar⁩ خودش آن را می‌گیرد؛ روی شبکه به ⁨sidecar⁩ پرداخت می‌رود؛ بعد به اپلیکیشن پرداخت می‌رسد. پاسخ هم دوباره از همان پراکسی‌ها برمی‌گردد.

در مثال‌های منبع، ⁨Istio⁩ و ⁨Consul⁩ معمولاً از ⁨Envoy⁩ استفاده می‌کنند؛ ⁨Linkerd⁩ پراکسی سبک خودش را با ⁨Rust⁩ دارد. مهم این است که اپ همچنان تماس معمولی می‌زند و پراکسی کار شبکه را برمی‌دارد.

</div>
-->

---
layout: default
class: sc
section: Control Plane
---

<div class="sc-kicker">Control Plane</div>

# The Control Plane: Configure Without Redeploying Apps

<div class="sc-lead">Services &amp; healthy instances · routing, retries &amp; timeouts · certificates &amp; policy · In Istio: <b>istiod</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="160" height="120" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="120" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Operator</text>
    <text x="120" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">update timeout</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="120" :y1="150" :x2="320" :y2="80" color="#f4c14a" :width="2" :gap1="28" :gap2="8" />
    <rect x="250" y="25" width="420" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Control plane · istiod</text>
    <text x="460" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">distribute configuration</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <path d="M340 95 V150" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <path d="M460 95 V150" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <path d="M580 95 V150" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <rect x="280" y="155" width="120" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="340" y="189" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy A</text>
    <rect x="400" y="155" width="120" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="460" y="189" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy B</text>
    <rect x="520" y="155" width="120" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="580" y="189" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy C</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="720" y="120" width="170" height="140" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="805" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Tracks</text>
    <text x="805" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">services</text>
    <text x="805" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">routing rules</text>
    <text x="805" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">certificates</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Control plane⁩ پراکسی‌ها را پیکربندی می‌کند بدون اینکه لازم باشد اپلیکیشن را دوباره بیلد یا دیپلوی کنید. سرویس‌ها و نمونه‌های سالم را دنبال می‌کند، قوانین مسیریابی و ⁨retry⁩ و ⁨timeout⁩ را پخش می‌کند، و گواهی‌ها و سیاست‌ها را مدیریت می‌کند.

تصویر را ببینید: اپراتور یک ⁨timeout⁩ را عوض می‌کند؛ ⁨control plane⁩ کانفیگ را به پراکسی‌های مرتبط می‌فرستد. کد سفارش و پرداخت دست‌نخورده می‌ماند.

در ⁨Istio⁩، مؤلفه‌ی فعلی ⁨control plane⁩ ⁨istiod⁩ نام دارد. مؤلفه‌های قدیمی‌تر مثل ⁨Pilot⁩، ⁨Citadel⁩، و ⁨Galley⁩ در آن ادغام شدند. پس وقتی از ⁨istiod⁩ می‌شنوید، منظور همان مغز پیکربندی امروز ⁨Istio⁩ است.

</div>
-->

---
layout: default
class: sc
section: Outage
---

<div class="sc-kicker">Resilience</div>

# Control Plane Is Usually Not in the Request Path

<div class="sc-lead">Traffic flows between proxies · last configuration remains usable · updates wait while unavailable</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="280" y="20" width="360" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="460" y="45" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Control plane · temporarily unavailable</text>
    <text x="460" y="66" text-anchor="middle" fill="#93a6bd" style="font-size:12px">config changes · new instances · cert renewals wait</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <path d="M340 80 V120" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="4 4" fill="none" opacity="0.5" />
    <path d="M580 80 V120" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="4 4" fill="none" opacity="0.5" />
    <text x="460" y="110" text-anchor="middle" fill="#fda4af" style="font-size:11px">config path paused</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="80" y="140" width="130" height="55" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="145" y="174" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order app</text>
    <rect x="230" y="145" width="120" height="45" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="290" y="174" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <path d="M350 167 H520" stroke="#5eead4" stroke-width="2.6" fill="none" />
    <text x="435" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">live request path</text>
    <rect x="520" y="145" width="120" height="45" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="580" y="174" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <rect x="660" y="140" width="140" height="55" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="730" y="174" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Payment app</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="200" y="230" width="520" height="50" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="261" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Existing traffic continues under last received configuration</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نکته‌ی حیاتی: ⁨control plane⁩ معمولاً در مسیر درخواست نیست. ترافیک زنده بین پراکسی‌ها جریان دارد. اگر ⁨control plane⁩ موقتاً در دسترس نباشد، ترافیک موجود می‌تواند با آخرین کانفیگی که پراکسی‌ها گرفته‌اند ادامه پیدا کند.

آنچه متوقف می‌شود، تغییرات است: قوانین جدید، نمونه‌های تازه‌ای که باید شناخته شوند، و تمدید گواهی‌ها تا بازگشت ⁨control plane⁩ منتظر می‌مانند. مسیر داده و مسیر پیکربندی را از هم جدا فکر کنید.

این طراحی عمدی است: قطع کوتاه ⁨control plane⁩ نباید همه‌ی تماس‌های سرویس‌به‌سرویس را بکشد. حالا یک درخواست کامل را قدم‌به‌قدم از مش رد می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Request Flow
---

<div class="sc-kicker">Request Flow</div>

# Following One Request Through the Mesh

<div class="sc-lead">Call: <b>Order → Payment</b> · Intercept · Choose healthy instance · Secure &amp; observe · Authorize · Forward · Return</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="90" width="110" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="85" y="132" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">1 · Order</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M140 125 H200" stroke="#f4c14a" stroke-width="2" fill="none" />
    <rect x="200" y="90" width="130" height="70" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="265" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">2 · Sidecar</text>
    <text x="265" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">intercept · LB</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M330 125 H400" stroke="#5eead4" stroke-width="2.2" fill="none" />
    <rect x="400" y="70" width="150" height="110" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="475" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">3 · Pay sidecar</text>
    <text x="475" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">mTLS · metrics</text>
    <text x="475" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">authorize caller</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M550 125 H610" stroke="#a5b4fc" stroke-width="2" fill="none" />
    <rect x="610" y="90" width="130" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="675" y="122" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">4 · Payment</text>
    <text x="675" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">handle request</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M675 160 V210 H85 V160" stroke="#d8b4fe" stroke-width="1.8" stroke-dasharray="6 4" fill="none" />
    <text x="380" y="235" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">5 · Response · latency &amp; status metrics · safe retry on temporary error</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="800" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">forward</text>
    <text x="800" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">&amp; return</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک تماس از سفارش به پرداخت را تصور کنید. اول، درخواست از اپ سفارش خارج می‌شود و ⁨sidecar⁩ آن را رهگیری می‌کند؛ ⁨timeout⁩ و متریک از همین‌جا شروع می‌شوند. پراکسی تماس‌گیرنده یک نمونه‌ی سالم را انتخاب می‌کند.

ارتباط پراکسی‌به‌پراکسی می‌تواند با ⁨mTLS⁩ امن شود و هم‌زمان مشاهده‌پذیری ثبت شود. پراکسی مقصد بررسی می‌کند آیا سرویس فراخواننده اجازه‌ی تماس دارد یا نه. بعد درخواست به اپ پرداخت می‌رسد و پردازش می‌شود.

پاسخ از همان مسیر برمی‌گردد؛ متریک تأخیر و وضعیت ثبت می‌شود. اگر خطای موقت رخ دهد، ممکن است ⁨retry⁩ امن انجام شود—البته فقط وقتی عملیات برای تکرار امن باشد. این همان جریان کامل یک درخواست داخل مش است.

</div>
-->

---
layout: default
class: sc
section: Traffic
---

<div class="sc-kicker">Traffic Management</div>

# Balance, Time Out, Retry, and Eject

<div class="sc-lead">Repeated errors → temporarily stop routing to that instance</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="110" width="140" height="70" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="110" y="152" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Order proxy</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <path d="M180 145 H280" stroke="#5eead4" stroke-width="2.2" fill="none" />
    <rect x="280" y="30" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="370" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Payment · healthy</text>
    <text x="370" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">in rotation</text>
    <rect x="280" y="115" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="370" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Payment · healthy</text>
    <text x="370" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">in rotation</text>
    <rect x="280" y="200" width="180" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-dasharray="5 4" />
    <text x="370" y="230" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Payment · errors</text>
    <text x="370" y="252" text-anchor="middle" fill="#fda4af" style="font-size:12px">temporarily ejected</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <path d="M180 130 C230 80, 250 65, 280 65" stroke="#34d399" stroke-width="2" fill="none" />
    <path d="M180 145 H280" stroke="#34d399" stroke-width="2" fill="none" />
    <path d="M180 160 C230 220, 250 235, 280 235" stroke="#fb7185" stroke-width="1.8" stroke-dasharray="5 4" fill="none" opacity="0.55" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="520" y="60" width="360" height="180" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="700" y="100" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Retry caution</text>
    <text x="700" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Retries can multiply load in outages</text>
    <text x="700" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Unsafe for non-idempotent ops</text>
    <text x="700" y="200" text-anchor="middle" fill="#fda4af" style="font-size:13px">e.g. payment charges</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مش می‌تواند ترافیک را بین نمونه‌های سالم متوازن کند، ⁨timeout⁩ و ⁨retry⁩ را طبق سیاست اعمال کند، و با ⁨outlier detection⁩ نمونه‌ای را که مدام خطا می‌دهد موقتاً از چرخش خارج کند—رفتاری شبیه ⁨circuit breaker⁩.

اما ⁨retry⁩ شمشیر دولبه است. در قطعی، تکرار درخواست‌ها می‌تواند بار را چند برابر کند. و اگر عملیات ⁨idempotent⁩ نباشد—مثل شارژ پرداخت—تکرار ممکن است ناامن باشد.

پس تعداد ⁨retry⁩ را کم نگه دارید، فقط عملیات امن برای تکرار را دوباره بزنید، و تغییر سیاست ⁨retry⁩ را به‌اندازه‌ی تغییر کد جدی بگیرید. اسلاید بعد سراغ انتشار تدریجی و تقسیم ترافیک می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Canary
---

<div class="sc-kicker">Canary Releases</div>

# Start Small, Observe, Increase or Roll Back

<div class="sc-lead">Example split: <b>95% → v1</b> · <b>5% → v2</b> · tester requests → v2</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="110" width="140" height="70" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="110" y="152" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Mesh route</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M180 130 C260 70, 320 55, 400 55" stroke="#a5b4fc" stroke-width="2.4" fill="none" />
    <text x="280" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">95% → v1</text>
    <rect x="400" y="25" width="180" height="70" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="490" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Payment v1</text>
    <text x="490" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stable</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M180 160 C260 220, 320 235, 400 235" stroke="#f4c14a" stroke-width="2.2" fill="none" />
    <text x="280" y="250" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">5% → v2</text>
    <rect x="400" y="200" width="180" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="490" y="230" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Payment v2</text>
    <text x="490" y="253" text-anchor="middle" fill="#93a6bd" style="font-size:12px">canary</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="640" y="80" width="240" height="140" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="760" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Observe errors &amp; latency</text>
    <text x="760" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">healthy → increase v2</text>
    <text x="760" y="185" text-anchor="middle" fill="#fda4af" style="font-size:13px">problems → roll back to v1</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدیریت ترافیک در مش برای انتشار تدریجی عالی است. مثلاً نودوپنج درصد ترافیک به نسخه‌ی یک پرداخت برود و فقط پنج درصد به نسخه‌ی دو. خطا و تأخیر را نگاه می‌کنید؛ اگر سالم بود سهم ⁨v2⁩ را بالا می‌برید، اگر مشکل بود همه‌چیز را به ⁨v1⁩ برمی‌گردانید.

مسیریابی می‌تواند به ویژگی‌های درخواست هم وابسته باشد—مثلاً یک ⁨header⁩ داخلی برای تسترها که ترافیک آزمایشی را مستقیم به ⁨v2⁩ بفرستد. اینجا هدف مفهوم است؛ جزئیات نحوی کانفیگ را از منبع این جلسه نداریم و اختراع نمی‌کنیم.

پس ⁨canary⁩ یعنی ریسک را کوچک نگه دارید، مشاهده کنید، بعد افزایش دهید یا ⁨rollback⁩ کنید. حالا سراغ امنیت هویت سرویس می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security</div>

# mTLS: Both Services Prove Identity

<div class="sc-lead">Certificates · service-to-service authorization · not end-user business auth</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="140" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order</text>
    <text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service identity</text>
    <rect x="40" y="170" width="200" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="140" y="210" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Recommendation</text>
    <text x="140" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service identity</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <path d="M240 85 H380" stroke="#34d399" stroke-width="2.4" fill="none" />
    <text x="310" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">mTLS · allowed</text>
    <path d="M240 215 H380" stroke="#fb7185" stroke-width="2.2" stroke-dasharray="6 4" fill="none" />
    <text x="310" y="200" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">rejected</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="380" y="90" width="220" height="120" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="490" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Payment</text>
    <text x="490" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">accepts Order only</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="640" y="70" width="250" height="160" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="765" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Still app’s job</text>
    <text x="765" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">May this customer</text>
    <text x="765" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">pay for this order?</text>
    <text x="765" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">user-level authorization</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨mTLS⁩ یعنی هر دو طرف هویت خودشان را ثابت می‌کنند. گواهی‌ها می‌توانند توسط ⁨control plane⁩ صادر و چرخانده شوند. با هویت سرویس می‌توان مجوز سرویس‌به‌سرویس ساخت: سفارش اجازه‌ی تماس به پرداخت دارد، ولی توصیه‌گر رد می‌شود.

مرز مهم را فراموش نکنید: ⁨mTLS⁩ می‌گوید «کدام سرویس» زنگ زده؛ نمی‌گوید «آیا این کاربر نهایی اجازه دارد این عمل کسب‌وکار را انجام دهد». اینکه مشتری اجازه دارد برای یک سفارش خاص پول بدهد، هنوز مسئولیت خود برنامه است.

پس امنیت هویت سرویس لایه‌ی جدا از مجوز کاربر است. هر دو لازم‌اند؛ هیچ‌کدام جای دیگری را نمی‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Observability</div>

# Useful, but Not the Whole Story

<div class="sc-lead">Request rate · error rate · latency · access logs · traces — mesh cannot explain internal decisions</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="160" height="55" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="120" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order</text>
    <rect x="260" y="40" width="160" height="55" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="340" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Payment</text>
    <rect x="480" y="40" width="160" height="55" rx="12" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="560" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shipping</text>
    <path d="M200 67 H260" stroke="#5eead4" stroke-width="2" fill="none" />
    <path d="M420 67 H480" stroke="#5eead4" stroke-width="2" fill="none" />
    <text x="340" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">distributed trace</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="130" width="400" height="140" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="170" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Proxies can see</text>
    <text x="240" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">rate · errors · latency · access logs</text>
    <text x="240" y="235" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">trace support across hops</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="480" y="130" width="400" height="140" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="170" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">App must still help</text>
    <text x="680" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">forward trace headers</text>
    <text x="680" y="235" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">e.g. OpenTelemetry library</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="700" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px">app log: fraud rule → 403</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پراکسی‌ها نرخ درخواست، نرخ خطا، تأخیر، لاگ دسترسی، و پشتیبانی از ⁨tracing⁩ را فراهم می‌کنند. این دید شبکه‌ای بسیار مفید است—اما کل داستان نیست.

برای پیوسته‌ماندن یک ⁨trace⁩ بین سرویس‌ها، برنامه هنوز ممکن است لازم باشد ⁨header⁩های ⁨trace⁩ را بین تماس‌ها جلو بفرستد؛ اغلب با کتابخانه‌ای مثل ⁨OpenTelemetry⁩. و مهم‌تر: مش نمی‌تواند تصمیم داخلی برنامه را توضیح دهد—مثلاً کدام قانون تقلب باعث ⁨403⁩ شده است.

پس مشاهده‌پذیری مش لایه‌ی شبکه و مرز سرویس را روشن می‌کند؛ منطق داخل اپ هنوز به لاگ و متریک خود برنامه نیاز دارد. حالا هزینه‌های این لایه را می‌سنجیم.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Trade-offs</div>

# The Costs: Latency, Resources, Operations

<div class="sc-lead">Every call may cross two proxies · CPU &amp; memory per sidecar · more systems to configure and debug · measure</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="90" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="85" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">App A</text>
    <rect x="150" y="50" width="90" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="195" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Proxy</text>
    <path d="M240 75 H300" stroke="#f4c14a" stroke-width="2" fill="none" />
    <rect x="300" y="50" width="90" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="345" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Proxy</text>
    <rect x="410" y="50" width="90" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="455" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">App B</text>
    <text x="270" y="35" text-anchor="middle" fill="#fde68a" style="font-size:12px">+ proxy hops</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="140" width="260" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="170" y="185" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Latency</text>
    <text x="170" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">often ~1ms or less / proxy</text>
    <text x="170" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:12px">depends — measure it</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="330" y="140" width="260" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">CPU &amp; memory</text>
    <text x="460" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">sidecar resources</text>
    <text x="460" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:12px">adds up at scale</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="620" y="140" width="260" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="750" y="185" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Operations</text>
    <text x="750" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">more to configure</text>
    <text x="750" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:12px">and debug</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر تماس سرویس‌به‌سرویس ممکن است از دو پراکسی رد شود—یکی سمت فراخواننده و یکی سمت مقصد. منبع می‌گوید سربار تأخیر اغلب حدود یک میلی‌ثانیه یا کمتر به‌ازای هر پراکسی است، اما تأکید می‌کند که عدد واقعی به مش، پراکسی، و ترافیک بستگی دارد و باید در محیط خودتان اندازه‌گیری شود.

علاوه بر تأخیر، هر ⁨sidecar⁩ ⁨CPU⁩ و حافظه مصرف می‌کند و در مقیاس جمع می‌شود. پیچیدگی عملیاتی هم هست: سیستم‌های بیشتری برای پیکربندی، پایش، و اشکال‌زدایی.

پس مش رایگان نیست. ارزشش وقتی روشن می‌شود که هزینه‌ها را در برابر یکنواختی امنیت، سیاست، و مشاهده‌پذیری بسنجید. اسلاید بعد سراغ رویکردهای بدون ⁨sidecar⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Sidecarless
---

<div class="sc-kicker">Sidecarless</div>

# Sidecarless Options: Ambient Mode and eBPF

<div class="sc-lead">Reduce per-pod proxy overhead · ztunnel · waypoint · Cilium eBPF</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="240" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="230" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Node A</text>
    <rect x="70" y="80" width="100" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="120" y="111" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Pod</text>
    <rect x="190" y="80" width="100" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="240" y="111" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Pod</text>
    <rect x="310" y="80" width="80" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="350" y="111" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Pod</text>
    <rect x="100" y="170" width="260" height="60" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="207" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">ztunnel · node-level</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="500" y="30" width="380" height="240" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="690" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Shared advanced path</text>
    <rect x="560" y="100" width="260" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="135" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Waypoint proxy</text>
    <text x="690" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">optional advanced policies</text>
    <text x="690" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">HTTP path/header rules need L7 visibility</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکردهای جدیدتر بدون ⁨sidecar⁩ می‌خواهند سربار پراکسیِ هر ⁨pod⁩ را کم کنند. در حالت ⁨ambient⁩ی ⁨Istio⁩، ⁨ztunnel⁩ در سطح نود شبکه‌ی پایه و رمزنگاری را انجام می‌دهد؛ و برای قابلیت‌های پیشرفته‌تر، ⁨waypoint proxy⁩ اختیاری می‌آید.

⁨Cilium⁩ هم برای بخشی از کارهای شبکه از ⁨eBPF⁩ در هسته‌ی لینوکس استفاده می‌کند. نکته‌ی دقیق منبع: قوانینی که به مسیر یا ⁨header⁩ی ⁨HTTP⁩ وابسته‌اند، به مؤلفه‌ای نیاز دارند که واقعاً آن فیلدها را ببیند.

پس هدف کم‌کردن سربار است، نه حذف کامل نیاز به دید لایه‌ی هفت وقتی سیاست‌های ⁨HTTP⁩ می‌خواهید. حالا مش را با ⁨API Gateway⁩ مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Gateway
---

<div class="sc-kicker">Comparison</div>

# Service Mesh vs. API Gateway

<div class="sc-lead"><b>Gateway: North–South</b> · <b>Mesh: East–West</b> · many architectures use both</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="80" :scale="0.5" label="Browser" :labelSize="11" />
    <ScGlyph kind="user" :x="70" :y="200" :scale="0.5" label="Mobile" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="70" :y1="80" :x2="230" :y2="140" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <ScArrow :x1="70" :y1="200" :x2="230" :y2="140" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <rect x="235" y="100" width="150" height="80" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="310" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">API Gateway</text>
    <text x="310" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">north–south</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="385" :y1="140" :x2="500" :y2="140" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="8" />
    <rect x="480" y="30" width="400" height="240" rx="16" fill="rgba(165,180,252,0.06)" stroke="#a5b4fc" stroke-dasharray="6 4" />
    <text x="680" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Service mesh · east–west</text>
    <rect x="520" y="90" width="130" height="55" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="585" y="124" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order</text>
    <rect x="700" y="70" width="130" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="765" y="101" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Payment</text>
    <rect x="700" y="150" width="130" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="765" y="181" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Shipping</text>
    <path d="M650 117 H700" stroke="#5eead4" stroke-width="2" fill="none" />
    <path d="M650 140 C680 160, 690 170, 700 175" stroke="#5eead4" stroke-width="2" fill="none" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨API Gateway⁩ معمولاً ترافیک خارجی ⁨north-south⁩ را مدیریت می‌کند: احراز هویت کاربر یا کلاینت، محدودیت نرخ، و ⁨API⁩های عمومی. ⁨Service Mesh⁩ معمولاً ترافیک داخلی ⁨east-west⁩ بین سرویس‌ها را مدیریت می‌کند: ⁨mTLS⁩، مجوز سرویس‌به‌سرویس، ⁨retry⁩، ⁨timeout⁩، تقسیم ترافیک، و متریک.

بسیاری از معماری‌ها هر دو را با هم دارند. درگاه درخواست خارجی را می‌گیرد؛ بعد تماس‌های داخلی بین سفارش، پرداخت، و ارسال زیر مش مدیریت می‌شوند.

پس این‌ها رقیب جایگزین هم نیستند؛ لایه‌های مکمل‌اند با تمرکز متفاوت. حالا پیاده‌سازی‌های رایج را فقط در حد گفته‌های منبع مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Implementations
---

<div class="sc-kicker">Implementations</div>

# Service Mesh Implementations

<div class="sc-lead">Compare only the stated implementation traits — no universal ranking</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.95rem 1.1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.15rem">Istio</div>
<div class="sc-card-sub">Envoy sidecars or ambient mode with ztunnel and waypoints</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding:0.95rem 1.1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.15rem">Linkerd</div>
<div class="sc-card-sub">Its own lightweight Rust proxy</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:0.95rem 1.1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Consul</div>
<div class="sc-card-sub">Envoy</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding:0.95rem 1.1rem; border-color:rgba(52,211,153,0.4)">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Cilium</div>
<div class="sc-card-sub">eBPF, plus Envoy for some features</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار پیاده‌سازی که منبع ذکر می‌کند: ⁨Istio⁩ با ⁨sidecar⁩های ⁨Envoy⁩ یا حالت ⁨ambient⁩ شامل ⁨ztunnel⁩ و ⁨waypoint⁩؛ ⁨Linkerd⁩ با پراکسی سبک ⁨Rust⁩ خودش؛ ⁨Consul⁩ با ⁨Envoy⁩؛ و ⁨Cilium⁩ با ⁨eBPF⁩ به‌علاوه‌ی ⁨Envoy⁩ برای برخی قابلیت‌ها.

این‌ها رتبه‌بندی جهانی نیستند. فقط ویژگی‌های پیاده‌سازی گفته‌شده در منبع را کنار هم می‌گذاریم تا ببینید فضا یکدست نیست: بعضی‌ها روی ⁨Envoy⁩ سوارند، بعضی پراکسی خودشان را دارند، بعضی سراغ ⁨eBPF⁩ و مدل بدون ⁨sidecar⁩ رفته‌اند.

انتخاب واقعی به تیم، پلتفرم، و نیازهای سیاست شما بستگی دارد—نه به یک جدول برنده‌ی مطلق. حالا می‌پرسیم این پیچیدگی کی ارزش دارد.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision</div>

# When the Complexity Is Worth It

<div class="sc-lead">Microservices alone do not automatically justify a mesh</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Consider a mesh when</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Many services communicate</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Multiple languages or teams</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Consistent mTLS, policies, metrics, canaries</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:1.05rem 1.15rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Smaller systems</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Few services</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Simpler libraries may suffice</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Load balancers &amp; monitoring may be enough</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

مش وقتی بیشترین سود را دارد که سرویس‌های زیادی با هم حرف بزنند—به‌خصوص با چند زبان یا چند تیم—و به رمزنگاری یکنواخت، کنترل دسترسی، متریک، سیاست، و انتشار تدریجی نیاز داشته باشید.

اگر فقط چند سرویس دارید، کتابخانه‌های ساده‌تر، لودبالانسر، و مانیتورینگ ممکن است کافی باشند. داشتن میکروسرویس به‌تنهایی دلیل خودکار برای مش نیست؛ سؤال این است که آیا ارتباط سرویس‌به‌سرویس واقعاً به یک مشکل عملیاتی تبدیل شده یا نه.

تصمیم را با درد واقعی سیستم بسنجید، نه با مد معماری. اگر تصمیم به پذیرش گرفتید، اسلاید بعد می‌گوید چطور مرحله‌به‌مرحله پیش بروید.

</div>
-->

---
layout: default
class: sc
section: Adoption
---

<div class="sc-kicker">Adoption</div>

# Adopt in Stages

<div class="sc-lead">Safer than enabling every capability everywhere at once</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="30" y="50" width="160" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="110" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1 · Service group</text>
    <text x="110" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">start focused</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M190 95 H220" stroke="#93a6bd" stroke-width="2" fill="none" />
    <rect x="220" y="50" width="160" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="300" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">2 · Metrics</text>
    <text x="300" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">inspect traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M380 95 H410" stroke="#93a6bd" stroke-width="2" fill="none" />
    <rect x="410" y="50" width="160" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="490" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">3 · mTLS</text>
    <text x="490" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">encrypt calls</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M570 95 H600" stroke="#93a6bd" stroke-width="2" fill="none" />
    <rect x="600" y="50" width="140" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="670" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4 · Access</text>
    <text x="670" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">add rules</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <path d="M740 95 H770" stroke="#93a6bd" stroke-width="2" fill="none" />
    <rect x="770" y="50" width="120" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="830" y="85" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="800">5 · Policy</text>
    <text x="830" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">timeouts</text>
    <text x="830" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retries · canaries</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="180" y="190" width="560" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="222" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Permissive mTLS during migration</text>
    <text x="460" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">accept encrypted and plain traffic while transitioning</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پذیرش مش را مرحله‌ای کنید، نه یک‌جا برای همه‌ی قابلیت‌ها و همه‌ی سرویس‌ها. اول یک گروه سرویس را انتخاب کنید. بعد متریک را روشن کنید و ترافیک واقعی را ببینید—قبل از اینکه قوانین دسترسی سخت بنویسید.

سپس ⁨mTLS⁩ را فعال کنید؛ در مهاجرت می‌توان از حالت ⁨permissive⁩ استفاده کرد که هم ترافیک رمزشده و هم ساده را می‌پذیرد تا انتقال نرم‌تر شود. بعد قوانین دسترسی را اضافه کنید، و در نهایت ⁨timeout⁩، ⁨retry⁩، و ⁨canary⁩ را بیاورید.

دلیل این ترتیب ساده است: اول بفهمید سیستم واقعاً چطور حرف می‌زند، بعد سیاست سخت‌گیرانه بگذارید. اسلاید آخر جمع‌بندی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing</div>

# Infrastructure for Service Communication

<div class="sc-lead">Consistent networking outside application code · benefits have operational costs</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="200" y="15" width="520" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="47" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Control plane configures proxies</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="90" width="140" height="55" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="150" y="124" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Apps</text>
    <rect x="240" y="95" width="120" height="45" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="300" y="124" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxies</text>
    <path d="M360 117 H500" stroke="#5eead4" stroke-width="2.2" fill="none" />
    <text x="430" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:11px">data plane</text>
    <rect x="500" y="95" width="120" height="45" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="560" y="124" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxies</text>
    <rect x="640" y="90" width="140" height="55" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="710" y="124" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Apps</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="60" y="180" width="250" height="85" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="185" y="215" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Security</text>
    <text x="185" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">mTLS · service authz</text>
    <rect x="335" y="180" width="250" height="85" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="215" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Traffic policy</text>
    <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retries · canaries · timeouts</text>
    <rect x="610" y="180" width="250" height="85" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="735" y="215" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Observability</text>
    <text x="735" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">balanced vs cost</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨Service Mesh⁩ شبکه‌ی یکنواخت سرویس‌به‌سرویس را بیرون از کد برنامه می‌گذارد. ⁨Data plane⁩ ترافیک را حمل می‌کند؛ ⁨Control plane⁩ پراکسی‌ها را پیکربندی می‌کند. امنیت هویت سرویس، سیاست ترافیک، و مشاهده‌پذیری قوی می‌شوند—اما تأخیر پراکسی، منابع ⁨sidecar⁩، و پیچیدگی عملیاتی هزینه‌ی واقعی‌اند.

اصل تصمیم ساده است: وقتی مشکل ارتباط سرویس‌به‌سرویس آن‌قدر بزرگ شده که زیرساخت و سربار عملیاتی مش را توجیه کند، بپذیریدش—و مرحله‌ای. اگر سیستم کوچک است، ابزار ساده‌تر اغلب انتخاب درست‌تری است.

از اینکه تا پایان همراه بودید ممنونم. در جلسه‌های بعد، الگوهای مرتبط را عمیق‌تر دنبال می‌کنیم. موفق باشید.

</div>
-->
