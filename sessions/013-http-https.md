---
theme: default
title: HTTP & HTTPS
info: |
  HTTP & HTTPS — System Design Fundamentals, Session 13.
  A Persian-narrated educational video covering HTTP request–response, status codes,
  caching, methods and idempotency, HTTPS/TLS, certificates, HTTP/1.1 → HTTP/2 → HTTP/3,
  TLS termination, and operational choices for system design.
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
  ogTitle: HTTP & HTTPS
  ogDescription: Requests, security, and system design
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 13</div>
<h1 style="font-size: 3.5rem; line-height: 1.02">HTTP & HTTPS</h1>
<div class="mt-3 text-xl muted leading-snug">Requests, security, and system design</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">HTTP</span>
<span style="color: #d5e0ee">Request–response at the application layer</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">HTTPS</span>
<span style="color: #d5e0ee">HTTP over TLS for data in transit</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Design</span>
<span style="color: #d5e0ee">Retries, termination, and protocol choice</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="14" y="56" width="112" height="120" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="70" :y="100" :scale="0.76" label="Client" :labelSize="12.5" />
</g>

<g class="sc-in" style="--d:.25s">
<path d="M132 88 C190 48, 290 48, 348 88" fill="none" stroke="#93a6bd" stroke-width="2.2" stroke-dasharray="5 4" />
<path d="M132 128 C190 168, 290 168, 348 128" fill="none" stroke="#5eead4" stroke-width="2.4" />
<text x="240" y="56" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">HTTP (plain)</text>
<text x="240" y="168" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">HTTPS (TLS)</text>
<rect x="188" y="88" width="104" height="40" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="113" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="700">Network</text>
</g>

<g class="sc-in" style="--d:.4s">
<rect x="354" y="56" width="112" height="120" rx="16" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<ScGlyph kind="app" :x="410" :y="100" :scale="0.76" label="Server" :labelSize="12.5" />
</g>

<g class="sc-in" style="--d:.55s">
<rect x="40" y="230" width="400" height="78" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="240" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700" letter-spacing="1.2">FROM MESSAGES TO SECURITY</text>
<text x="240" y="286" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Requests · Status · TLS · HTTP/1.1 → 3</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی سیزدهم ⁦System Design Fundamentals⁩. جلسه‌های قبل لایه‌های شبکه و ⁦IP⁩ و ⁦Transport⁩ رو دیدیم. حالا می‌رسیم به چیزی که تقریباً همه‌ی سیستم‌های مدرن باهاش حرف می‌زنن: ⁦HTTP⁩ و ⁦HTTPS⁩.

⁦HTTP⁩ فقط برای باز کردن صفحه‌ی وب نیست. پایه‌ی ⁦API⁩ هاست، اپلیکیشن‌های موبایل، و حتی حرف زدن سرویس با سرویس داخل دیتاسنتر. توی این ویدیو از شکل پیام‌ها شروع می‌کنیم، بعد می‌ریم سراغ امنیت توی مسیر، و آخرش انتخاب‌های طراحی سیستم رو جمع می‌کنیم. مثل ⁦Termination⁩، ⁦Retry⁩، و نسخه‌های پروتکل.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Application Layer</div>

# HTTP Is a Request–Response Protocol

<div class="sc-lead"><b>Client request → Server response</b> — the same model for pages, APIs, apps, and services.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="40" width="200" height="140" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<ScGlyph kind="user" :x="140" :y="90" :scale="0.85" label="Client" :labelSize="14" />
</g>

<g class="sc-in" style="--d:.25s">
<ScArrow :x1="260" :y1="78" :x2="420" :y2="78" color="#5eead4" :width="2.6" flow />
<text x="340" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Request</text>
<ScArrow :x1="420" :y1="130" :x2="260" :y2="130" color="#f4c14a" :width="2.6" flow />
<text x="340" y="156" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Response</text>
</g>

<g class="sc-in" style="--d:.4s">
<rect x="440" y="40" width="200" height="140" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<ScGlyph kind="app" :x="540" :y="90" :scale="0.85" label="Server" :labelSize="14" />
</g>

<g class="sc-in" style="--d:.55s">
<rect x="680" y="40" width="200" height="140" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="780" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">USED BY</text>
<text x="780" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Web pages</text>
<text x="780" y="132" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">APIs</text>
<text x="780" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Mobile apps</text>
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip teal">Application layer</span>
<span class="sc-chip">Web pages · APIs · Mobile apps · Services</span>
</div>

<!--
<div dir="rtl">

⁦HTTP⁩ یه پروتکل ⁦Request-Response⁩ توی لایه‌ی ⁦Application⁩ ـه. کلاینت یه درخواست می‌فرسته و سرور یه پاسخ برمی‌گردونه. همین مدل ساده‌ست که صفحه‌ی وب، ⁦API⁩، اپ موبایل و ارتباط بین سرویس‌ها روش سوار می‌شن.

یه مثال روزمره. وقتی صفحه‌ای رو باز می‌کنید، مرورگر اول ⁦HTML⁩ رو می‌خواد. بعد برای تصویرها، اسکریپت‌ها و استایل‌شیت‌ها درخواست‌های بیشتری می‌فرسته. هر کدوم همون چرخه‌ی ⁦Request⁩ و ⁦Response⁩ رو طی می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Request Lifecycle</div>

# A Web Request Has Setup Steps

<div class="sc-lead">DNS and connection setup usually happen <b>before</b> the HTTP exchange.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="16" y="30" width="138" height="78" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="85" y="64" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">DNS lookup</text>
<text x="85" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">name → address</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M158 69 H186" stroke="#2a3f5c" stroke-width="2" />
<rect x="186" y="30" width="138" height="78" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="255" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">TCP connection</text>
<text x="255" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">HTTP/1.1 · HTTP/2</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M328 69 H356" stroke="#2a3f5c" stroke-width="2" />
<rect x="356" y="30" width="148" height="78" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="430" y="64" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">TLS handshake</text>
<text x="430" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">HTTPS only</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M508 69 H536" stroke="#2a3f5c" stroke-width="2" />
<rect x="536" y="30" width="138" height="78" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="605" y="64" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">HTTP request</text>
<text x="605" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">method · path</text>
</g>
<g class="sc-in" style="--d:.4s">
<path d="M678 69 H706" stroke="#2a3f5c" stroke-width="2" />
<rect x="706" y="30" width="198" height="78" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="805" y="64" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">App routing</text>
<text x="805" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">then HTTP response</text>
</g>

<g class="sc-in" style="--d:.55s">
<rect x="16" y="140" width="888" height="88" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="174" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">HTTP/1.1 &amp; HTTP/2 → TCP · HTTP/3 → QUIC over UDP</text>
<text x="460" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="600">Default ports: HTTP :80 · HTTPS :443 · Connection may be reused</text>
</g>
</svg>

<!--
<div dir="rtl">

قبل از این‌که خودِ تبادل ⁦HTTP⁩ شروع بشه، معمولاً چند قدم ⁦Setup⁩ داریم. اول ⁦DNS Lookup⁩ تا اسم دامنه به آدرس برسه. بعد اتصال ⁦Transport⁩ برقرار می‌شه. برای ⁦HTTPS⁩ یه ⁦TLS Handshake⁩ هم اضافه می‌شه. بعد تازه ⁦HTTP Request⁩ می‌ره، سرور اون رو ⁦Route⁩ می‌کنه و ⁦Response⁩ برمی‌گرده.

از نظر ⁦Transport⁩، ⁦HTTP/1.1⁩ و ⁦HTTP/2⁩ روی ⁦TCP⁩ هستن و ⁦HTTP/3⁩ روی ⁦QUIC⁩ روی ⁦UDP⁩. پورت پیش‌فرض ⁦HTTP⁩ معمولاً ۸۰ ـه و ⁦HTTPS⁩ معمولاً ۴۴۳. اینو یادتون باشه. اتصال می‌تونه دوباره استفاده بشه. هر درخواست لزوماً از صفر شروع نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Request Anatomy</div>

# Anatomy of an HTTP Request

<div class="sc-lead">Same conceptual parts across versions — wire format differs.</div>

<div class="flex gap-5 mt-1 items-stretch">
<div style="flex: 1.35">
<div class="sc-card" style="padding: 1rem 1.15rem; font-family: var(--slidev-font-mono, monospace); font-size: 0.98rem; line-height: 1.55">
<div style="color: #99f6e4"><span style="color: #93a6bd">Request line →</span> POST /api/orders HTTP/1.1</div>
<div style="color: #fde68a; margin-top: 0.55rem"><span style="color: #93a6bd">Headers →</span> Host: api.example.com</div>
<div style="color: #fde68a">Content-Type: application/json</div>
<div style="color: #fde68a">Authorization: [credentials]</div>
<div style="color: #c7d2fe; margin-top: 0.55rem"><span style="color: #93a6bd">Optional body →</span> [order details]</div>
</div>
</div>
<div style="flex: 0.85" class="flex flex-col gap-3">
<div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size: 1.1rem; color: #99f6e4">Request line</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Method · path · version</div>
</div>
<div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1.1rem; color: #fde68a">Headers</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Metadata for routing &amp; auth</div>
</div>
<div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 1.1rem; color: #c7d2fe">Optional body</div>
<div class="sc-card-sub" style="font-size: 0.9rem">GET usually has none</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

یه ⁦Request⁩ معمولاً سه بخش مفهومی داره. ⁦Request Line⁩ شامل ⁦Method⁩ و ⁦Path⁩ و نسخه‌ی پروتکل ـه. مثلاً ⁦POST /api/orders HTTP/1.1⁩. ⁦Header⁩ ها متادیتا هستن. دامنه، نوع محتوا، ⁦Credential⁩ و چیزهایی شبیه این. ⁦Body⁩ اختیاری‌ـه و جزئیات سفارش این‌جا می‌آد.

⁦GET⁩ معمولاً ⁦Body⁩ نداره، چون داده‌ای رو بازیابی می‌کنه و چیزی نمی‌فرسته. روی سیم، ⁦HTTP/1.1⁩ متنی‌ـه. ⁦HTTP/2⁩ و ⁦HTTP/3⁩ از ⁦Frame⁩ های باینری استفاده می‌کنن، ولی همون بخش‌های مفهومی رو نگه می‌دارن.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Status Codes</div>

# Responses: Status Codes Are Part of the API Contract

<div class="sc-lead">Status line · headers · body — and the number itself should communicate the outcome.</div>

<table class="sc-table mt-1" style="font-size: 1.02rem">
<thead>
<tr><th>Range</th><th>Meaning</th><th>Examples</th></tr>
</thead>
<tbody>
<tr><td style="color: #93a6bd">1xx</td><td>Informational</td><td class="sc-mono">100 Continue</td></tr>
<tr><td style="color: #34d399">2xx</td><td>Success</td><td class="sc-mono">200 OK · 201 Created</td></tr>
<tr><td style="color: #7dd3fc">3xx</td><td>Redirection</td><td class="sc-mono">301 · 304</td></tr>
<tr><td style="color: #f4c14a">4xx</td><td>Client error</td><td class="sc-mono">400 · 401 · 404 · 429</td></tr>
<tr><td style="color: #fb7185">5xx</td><td>Server error</td><td class="sc-mono">500 · 502 · 503</td></tr>
</tbody>
</table>

<div class="sc-chips mt-3">
<span class="sc-chip gold">4xx: usually fix the request</span>
<span class="sc-chip teal">5xx: retry later may succeed</span>
<span class="sc-chip bad">429: retry after a delay</span>
</div>

<!--
<div dir="rtl">

⁦Response⁩ هم مثل ⁦Request⁩ ساختار داره. ⁦Status Line⁩، ⁦Header⁩ ها و ⁦Body⁩. ⁦Status Code⁩ بخشی از قرارداد ⁦API⁩ ـه. فقط یه عدد تزئینی نیست. بازه‌ی ⁦2xx⁩ موفقیت ـه. ⁦4xx⁩ معمولاً یعنی کلاینت باید درخواست رو درست کنه. و ⁦5xx⁩ یعنی مشکل سمت سرور. گاهی ⁦Retry⁩ بعدی موفق می‌شه.

استثنای مهم ⁦429⁩ ـه. خطای کلاینت ـه، ولی بعد از یه تأخیر می‌شه دوباره تلاش کرد. برای همین وقتی خودِ ⁦Status⁩ باید ⁦Outcome⁩ رو بگه، همیشه ⁦200⁩ برنگردونید و ⁦Error⁩ رو فقط داخل ⁦Body⁩ قایم نکنید. کلاینت و ابزارها از روی ⁦Status⁩ تصمیم می‌گیرن.

</div>
-->

---
layout: default
class: sc
section: Caching
---

<div class="sc-kicker">Caching</div>

# Caching: Reuse Responses Carefully

<div class="sc-lead">Freshness first; then validate — and separate variants when needed.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="28" width="200" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<ScGlyph kind="cache" :x="120" :y="70" :scale="0.72" label="Browser cache" :labelSize="13" />
<text x="120" y="128" text-anchor="middle" fill="#fecdd3" style="font-size: 11px" font-weight="600">max-age=60</text>
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="240" :y1="78" :x2="360" :y2="78" color="#f4c14a" :width="2.4" flow />
<text x="300" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">If-None-Match</text>
<text x="300" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">ETag check</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="380" y="28" width="200" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<ScGlyph kind="app" :x="480" :y="70" :scale="0.72" label="Server" :labelSize="13" />
<text x="480" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">304 Not Modified</text>
</g>
<g class="sc-in" style="--d:.55s">
<rect x="620" y="28" width="280" height="120" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="760" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">REUSE CACHED BODY</text>
<text x="760" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">No full payload again</text>
<text x="760" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="600">Vary: Accept-Language</text>
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip teal">Cache-Control: max-age=60</span>
<span class="sc-chip gold">ETag → 304</span>
<span class="sc-chip">private · no-store</span>
</div>

<!--
<div dir="rtl">

⁦Caching⁩ یعنی پاسخ رو با احتیاط دوباره استفاده کنیم. با ⁦Cache-Control: max-age=60⁩ پاسخ حدود ۶۰ ثانیه ⁦Fresh⁩ می‌مونه. بعد از انقضا، کلاینت می‌تونه با ⁦ETag⁩ یه ⁦Conditional Request⁩ بفرسته. اگه محتوا عوض نشده باشه، سرور ⁦304 Not Modified⁩ می‌ده و ⁦Body⁩ دوباره ارسال نمی‌شه.

⁦Vary: Accept-Language⁩ می‌گه نسخه‌های مختلف زبان باید جدا ⁦Cache⁩ بشن. برای پاسخ‌های شخصی یا حساس هم ممکنه ⁦private⁩ یا ⁦no-store⁩ لازم باشه تا داده جای نادرست ذخیره نشه.

</div>
-->

---
layout: default
class: sc
section: Methods
---

<div class="sc-kicker">Safety &amp; Idempotency</div>

# Methods: Safety and Idempotency

<div class="sc-lead"><b>Safe</b> does not change server state. <b>Idempotent</b> repeats like one request.</div>

<table class="sc-table mt-2" style="font-size: 1.05rem">
<thead>
<tr><th>Method</th><th>Typical use</th><th>Safe</th><th>Idempotent</th></tr>
</thead>
<tbody>
<tr><td class="sc-mono" style="color: #5eead4">GET</td><td>Retrieve</td><td style="color: #34d399">Yes</td><td style="color: #34d399">Yes</td></tr>
<tr><td class="sc-mono" style="color: #f4c14a">POST</td><td>Create / action</td><td style="color: #f87171">No</td><td style="color: #f87171">No by default</td></tr>
<tr><td class="sc-mono" style="color: #a5b4fc">PUT</td><td>Replace</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
<tr><td class="sc-mono" style="color: #d8b4fe">PATCH</td><td>Partial update</td><td style="color: #f87171">No</td><td style="color: #fde68a">Not guaranteed</td></tr>
<tr><td class="sc-mono" style="color: #fb7185">DELETE</td><td>Remove</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

دو تا واژه‌ی کلیدی این‌جا ⁦Safe⁩ و ⁦Idempotent⁩ هستن. ⁦Safe⁩ یعنی درخواست حالت سرور رو عوض نمی‌کنه. ⁦GET⁩ معمولاً ⁦Safe⁩ ـه. ⁦Idempotent⁩ یعنی چند بار فرستادن همون درخواست، از نظر اثر نهایی مثل یه بار ـه.

مثلاً ⁦DELETE⁩ می‌تونه ⁦Idempotent⁩ باشه حتی اگه ⁦Response⁩ دوم با اول یکی نباشه. منبع از قبل حذف شده، ولی اثر نهایی همونه. ⁦POST⁩ به‌صورت پیش‌فرض ⁦Idempotent⁩ نیست. ⁦PUT⁩ معمولاً هست. ⁦PATCH⁩ تضمین عمومی نداره.

</div>
-->

---
layout: default
class: sc
section: Methods
---

<div class="sc-kicker">Retries</div>

# Retries Need Idempotency

<div class="sc-lead">After a timeout, the client may not know whether the server processed the request.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="36" width="240" height="180" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="150" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">1. First attempt</text>
<text x="150" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Payment POST</text>
<text x="150" y="144" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Idempotency key = K</text>
<text x="150" y="176" text-anchor="middle" fill="#f87171" style="font-size: 13px" font-weight="700">Timeout: outcome unknown</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="310" y="36" width="280" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="450" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">2. Retry with same key</text>
<text x="450" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Same POST twice?</text>
<text x="450" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Without a key → duplicate charge</text>
<text x="450" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="600">With key → recognize retry</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="630" y="36" width="260" height="180" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="760" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">3. One charge</text>
<text x="760" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Store key + first result</text>
<text x="760" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Return stored result</text>
<text x="760" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Do not repeat the operation</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی ⁦Timeout⁩ می‌خورید، ممکنه ندونید سرور درخواست رو پردازش کرده یا نه. اگه همون ⁦POST⁩ رو دوباره بفرستید، ممکنه سفارش یا پرداخت تکراری بسازید. این‌جاست که ⁦Idempotency Key⁩ وارد می‌شه.

کلاینت یه کلید یکتا می‌فرسته. سرور کلید و نتیجه‌ی اول رو ذخیره می‌کنه. روی ⁦Retry⁩ همون کلید رو می‌بینه و به‌جای اجرای دوباره، همون نتیجه‌ی ذخیره‌شده رو برمی‌گردونه. پس یه ⁦Charge⁩ واقعی می‌مونه. دو تا نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Stateless Protocol</div>

# Stateless HTTP, Stateful Applications

<div class="sc-lead">Each HTTP request is independent — applications may still carry or look up session state.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="90" :y="90" :scale="0.8" label="Client" :labelSize="13" />
<text x="90" y="150" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700">Cookie / token</text>
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="150" :y1="90" :x2="250" :y2="90" color="#5eead4" :width="2.4" flow />
<rect x="260" y="40" width="180" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<ScGlyph kind="lb" :x="350" :y="78" :scale="0.7" label="Load balancer" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="450" :y1="70" :x2="540" :y2="50" color="#a5b4fc" :width="2.2" />
<ScArrow :x1="450" :y1="90" :x2="540" :y2="90" color="#a5b4fc" :width="2.2" />
<ScArrow :x1="450" :y1="110" :x2="540" :y2="130" color="#a5b4fc" :width="2.2" />
<ScGlyph kind="app" :x="600" :y="40" :scale="0.55" label="S1" :labelSize="11" />
<ScGlyph kind="app" :x="600" :y="90" :scale="0.55" label="S2" :labelSize="11" />
<ScGlyph kind="app" :x="600" :y="140" :scale="0.55" label="S3" :labelSize="11" />
</g>
<g class="sc-in" style="--d:.55s">
<rect x="700" y="48" width="190" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<ScGlyph kind="db" :x="795" :y="88" :scale="0.65" label="Shared store" :labelSize="12" />
<text x="795" y="148" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="600">Redis / database</text>
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip">Each request is independent</span>
<span class="sc-chip gold">Protocol stateless · system may hold state</span>
</div>

<!--
<div dir="rtl">

خودِ ⁦HTTP⁩ درخواست‌های قبلی رو خودکار یادش نمی‌مونه. هر ⁦Request⁩ از دید پروتکل مستقل ـه. همین استقلال کمک می‌کنه ⁦Load Balancer⁩ ترافیک رو بین چند سرور پخش کنه، بدون این‌که الزاماً به یه ماشین خاص بچسبه.

ولی اپلیکیشن هنوز می‌تونه کاربر رو بشناسه. با ⁦Cookie⁩ یا ⁦Authorization Token⁩ هویت رو می‌فرسته، و اگه ⁦Session State⁩ بیشتری لازم باشه از یه ⁦Shared Store⁩ مثل ⁦Redis⁩ یا دیتابیس می‌خونه. پس پروتکل ⁦Stateless⁩ ـه، و سیستم اطراف می‌تونه ⁦Stateful⁩ باشه.

</div>
-->

---
layout: default
class: sc
section: Risks
---

<div class="sc-kicker">Plain HTTP</div>

# Plain HTTP Has Three Risks

<div class="sc-lead">Traffic crosses routers, providers, and networks — intermediaries can observe or alter it.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="90" :y="110" :scale="0.75" label="Client" :labelSize="13" />
<path d="M140 110 H780" stroke="#2a3f5c" stroke-width="2.4" stroke-dasharray="6 5" />
<ScGlyph kind="app" :x="830" :y="110" :scale="0.75" label="Server" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.3s">
<rect x="220" y="40" width="180" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.6" />
<text x="310" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Eavesdropping</text>
<text x="310" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Read credentials</text>
</g>
<g class="sc-in" style="--d:.45s">
<rect x="430" y="40" width="180" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="520" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Tampering</text>
<text x="520" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Modify a response</text>
</g>
<g class="sc-in" style="--d:.6s">
<rect x="430" y="160" width="220" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="540" y="188" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Impersonation</text>
<text x="540" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Redirect to a fake site</text>
</g>
</svg>

<!--
<div dir="rtl">

توی ⁦HTTP⁩ ساده، ترافیک از ⁦Router⁩ ها، ⁦Provider⁩ ها و شبکه‌های میانی رد می‌شه. سه تا ریسک کلاسیک داریم. ⁦Eavesdropping⁩ یعنی کسی روی ⁦Wi-Fi⁩ عمومی ⁦Credential⁩ یا داده‌ی حساس رو بخونه. ⁦Tampering⁩ یعنی ⁦Response⁩ رو توی مسیر تغییر بده. ⁦Impersonation⁩ یعنی کاربر رو به یه سایت شبیه اصل منحرف کنه.

بدون محافظت توی مسیر، کلاینت نمی‌تونه مطمئن باشه چیزی که دیده همون چیزیه که سرور فرستاده، یا اصلاً با سرور درست حرف می‌زنه.

</div>
-->

---
layout: default
class: sc
section: HTTPS
---

<div class="sc-kicker">HTTPS = HTTP over TLS</div>

# HTTPS Adds Protection—Not Total Security

<div class="sc-lead">Three guarantees in transit — and clear limits outside that scope.</div>

<div class="sc-grid-2 mt-2">
<div class="flex flex-col gap-2.5">
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #a7f3d0">Encryption</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Helps prevent eavesdropping</div>
</div>
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #a7f3d0">Integrity</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Helps detect tampering</div>
</div>
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: #a7f3d0">Authentication</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Helps verify the server</div>
</div>
</div>
<div class="flex flex-col gap-2.5">
<div class="sc-card bad" style="padding: 0.75rem 1rem">
<div class="sc-card-sub" style="font-size: 0.98rem; color: #fecaca; margin: 0">Does not authenticate the user</div>
</div>
<div class="sc-card bad" style="padding: 0.75rem 1rem">
<div class="sc-card-sub" style="font-size: 0.98rem; color: #fecaca; margin: 0">Does not fix a vulnerable API</div>
</div>
<div class="sc-card bad" style="padding: 0.75rem 1rem">
<div class="sc-card-sub" style="font-size: 0.98rem; color: #fecaca; margin: 0">Does not hide the destination server</div>
</div>
<div class="sc-card bad" style="padding: 0.75rem 1rem">
<div class="sc-card-sub" style="font-size: 0.98rem; color: #fecaca; margin: 0">Does not protect a compromised endpoint</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁦HTTPS⁩ یعنی ⁦HTTP⁩ روی یه اتصال امن‌شده با ⁦TLS⁩. جایگزین ⁦HTTP⁩ نیست. همون پروتکل رو روی کانال محافظت‌شده می‌بره. سه تا تضمین اصلی‌ش اینان. ⁦Encryption⁩ برای جلوگیری از شنود، ⁦Integrity⁩ برای تشخیص دستکاری، و ⁦Authentication⁩ برای کمک به تأیید هویت سرور. ⁦SSL⁩ قدیمی شده و ⁦TLS⁩ جاش رو گرفته.

محدودیت‌ها رو هم ببینید. کاربر رو ⁦Authenticate⁩ نمی‌کنه. منطق ناامن ⁦API⁩ رو درست نمی‌کنه. مقصد رو معمولاً پنهان نمی‌کنه، چون ⁦IP⁩ و اغلب ⁦Hostname⁩ دیده می‌شه. و اگه خود ⁦Endpoint⁩ ⁦Compromise⁩ شده باشه، ⁦HTTPS⁩ نجاتش نمی‌ده.

</div>
-->

---
layout: default
class: sc
section: TLS
---

<div class="sc-kicker">TLS 1.3</div>

# TLS 1.3 Handshake: Agree on Keys, Then Protect HTTP

<div class="sc-lead">Key shares on the first exchange — typically a <b>one-RTT</b> handshake after TCP.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
<text x="140" y="28" text-anchor="middle" fill="#7dd3fc" style="font-size: 14px" font-weight="800">Client</text>
<text x="780" y="28" text-anchor="middle" fill="#a5b4fc" style="font-size: 14px" font-weight="800">Server</text>
<line x1="140" y1="40" x2="140" y2="248" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="780" y1="40" x2="780" y2="248" stroke="#2a3f5c" stroke-width="1.5" />

<g class="sc-in" style="--d:.1s">
<text x="460" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">TCP connection established</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M160 88 H760" stroke="#5eead4" stroke-width="2.2" />
<text x="460" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">ClientHello: options + key share + SNI</text>
</g>
<g class="sc-in" style="--d:.35s">
<path d="M760 128 H160" stroke="#f4c14a" stroke-width="2.2" />
<text x="460" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">ServerHello: chosen options + key share</text>
<text x="460" y="148" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="600">Certificate + signature · Finished</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="250" y="178" width="420" height="56" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="460" y="212" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Encrypted HTTP</text>
</g>
</svg>

<!--
<div dir="rtl">

بعد از برقراری ⁦TCP⁩، ⁦Handshake⁩ مربوط به ⁦TLS 1.3⁩ معمولاً توی یه ⁦Round Trip⁩ جمع می‌شه. کلاینت توی ⁦ClientHello⁩ گزینه‌های پشتیبانی‌شده، یه ⁦Key Share⁩ و ⁦SNI⁩ رو می‌فرسته. سرور توی ⁦ServerHello⁩ گزینه‌ها رو انتخاب می‌کنه و ⁦Share⁩ خودش رو می‌ده.

هر دو طرف، بدون این‌که خودِ ⁦Secret⁩ رو روی سیم بفرستن، همون ⁦Shared Secret⁩ رو مستقل می‌سازن. بعد ⁦Certificate⁩ و ⁦Signature⁩ و پیام‌های ⁦Finished⁩ صحت رو چک می‌کنن. از این‌جا به بعد داده‌ی ⁦HTTP⁩ می‌تونه رمز بشه.

</div>
-->

---
layout: default
class: sc
section: TLS
---

<div class="sc-kicker">Certificates</div>

# Certificates: Verify the Server’s Identity

<div class="sc-lead">A certificate binds a domain to a public key — possession of the private key must still be proven.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="30" width="280" height="190" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="170" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Certificate checks</text>
<text x="170" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Domain match</text>
<text x="170" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Not expired</text>
<text x="170" y="168" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Trusted CA chain</text>
<text x="170" y="198" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">(+ intermediates)</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="340" y="30" width="260" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="470" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Private-key proof</text>
<text x="470" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Server signature</text>
<text x="470" y="152" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Copy alone is not enough</text>
<text x="470" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Must control private key</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="630" y="30" width="260" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="760" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Forward secrecy</text>
<text x="760" y="124" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Fresh key shares</text>
<text x="760" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Past traffic stays protected</text>
<text x="760" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">if private key later compromised</text>
</g>
</svg>

<!--
<div dir="rtl">

⁦Certificate⁩ دامنه رو به یه ⁦Public Key⁩ وصل می‌کنه و یه ⁦Certificate Authority⁩ مورد اعتماد امضاش می‌کنه. گاهی هم از طریق ⁦Intermediate Certificate⁩ ها. کلاینت چک می‌کنه دامنه ⁦Match⁩ باشه، منقضی نشده باشه، و زنجیره ⁦Trusted⁩ باشه.

صرفِ داشتن کپی ⁦Certificate⁩ کافی نیست. سرور باید با ⁦Signature⁩ ثابت کنه ⁦Private Key⁩ رو در اختیار داره. ⁦Forward Secrecy⁩ هم از این می‌آد که ⁦Key Share⁩ های تازه استفاده شدن. اگه بعداً ⁦Private Key⁩ سرور ⁦Compromise⁩ بشه، ترافیک ضبط‌شده‌ی قبلی همچنان محافظت می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Setup Cost
---

<div class="sc-kicker">Round Trips</div>

# Connection Setup Costs Round Trips

<div class="sc-lead"><b>RTT</b> = a trip to the other endpoint and back — before the first request.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<!-- TCP + TLS 1.2 -->
<g class="sc-in" style="--d:.1s">
<text x="155" y="36" text-anchor="middle" fill="#f87171" style="font-size: 13px" font-weight="800">TCP + TLS 1.2 — 3 RTT</text>
<rect x="40" y="52" width="70" height="28" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.4" /><text x="75" y="71" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">TCP</text>
<rect x="120" y="52" width="70" height="28" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.4" /><text x="155" y="71" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">TLS</text>
<rect x="200" y="52" width="70" height="28" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.4" /><text x="235" y="71" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">TLS</text>
<rect x="40" y="92" width="230" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="155" y="111" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">then first request</text>
</g>
<!-- TCP + TLS 1.3 -->
<g class="sc-in" style="--d:.3s">
<text x="460" y="36" text-anchor="middle" fill="#f4c14a" style="font-size: 13px" font-weight="800">TCP + TLS 1.3 — 2 RTT</text>
<rect x="345" y="52" width="90" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" /><text x="390" y="71" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">TCP</text>
<rect x="445" y="52" width="90" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" /><text x="490" y="71" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">TLS 1.3</text>
<rect x="345" y="92" width="190" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="440" y="111" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">then first request</text>
</g>
<!-- QUIC -->
<g class="sc-in" style="--d:.5s">
<text x="760" y="36" text-anchor="middle" fill="#34d399" style="font-size: 13px" font-weight="800">QUIC / HTTP/3 — 1 RTT</text>
<rect x="670" y="52" width="180" height="28" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.4" /><text x="760" y="71" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">secure setup</text>
<rect x="670" y="92" width="180" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="760" y="111" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">then first request</text>
</g>

<g class="sc-in" style="--d:.65s">
<rect x="40" y="160" width="840" height="70" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="202" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Fewer round trips → earlier encrypted application data</text>
</g>
</svg>

<!--
<div dir="rtl">

⁦Setup⁩ اتصال هزینه‌ی ⁦Round Trip⁩ داره. ⁦RTT⁩ یعنی یه رفت‌وبرگشت تا طرف مقابل و برگشت. طبق مقایسه‌ی منبع، ⁦TCP⁩ به‌علاوه‌ی ⁦TLS 1.2⁩ معمولاً سه ⁦Round Trip⁩ قبل از اولین ⁦Request⁩ می‌گیره. ⁦TCP⁩ به‌علاوه‌ی ⁦TLS 1.3⁩ دو تا. و ⁦QUIC⁩ با ⁦HTTP/3⁩ می‌تونه اتصال امن جدید رو توی یه ⁦Round Trip⁩ برقرار کنه.

هرچی ⁦Setup⁩ کوتاه‌تر باشه، داده‌ی ⁦Application⁩ زودتر می‌تونه رمزشده ارسال بشه. برای فاصله‌های جغرافیایی بزرگ، همین تفاوت ⁦RTT⁩ خیلی محسوس می‌شه.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">HTTP/1.1 vs HTTP/2</div>

# HTTP/1.1 and HTTP/2: Reuse and Multiplexing

<div class="sc-lead">Persistent connections help — multiplexing goes further, but TCP-level blocking remains.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="24" width="420" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.7" />
<text x="240" y="56" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">HTTP/1.1 · TCP · Text</text>
<rect x="70" y="84" width="340" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.3" /><text x="240" y="103" text-anchor="middle" fill="#fef3c7" style="font-size: 12px" font-weight="700">Req A ············ waiting</text>
<rect x="70" y="122" width="340" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.2" stroke-dasharray="4 3" /><text x="240" y="141" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">Req B blocked on same connection</text>
<text x="240" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">One request at a time · ~6 connections workaround</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="480" y="24" width="410" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.7" />
<text x="685" y="56" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">HTTP/2 · TCP · Binary frames</text>
<rect x="520" y="84" width="100" height="22" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.2" /><text x="570" y="99" text-anchor="middle" fill="#ccfbf1" style="font-size: 11px" font-weight="700">A</text>
<rect x="630" y="84" width="100" height="22" rx="6" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="1.2" /><text x="680" y="99" text-anchor="middle" fill="#e0e7ff" style="font-size: 11px" font-weight="700">B</text>
<rect x="740" y="84" width="100" height="22" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.2" /><text x="790" y="99" text-anchor="middle" fill="#fef3c7" style="font-size: 11px" font-weight="700">A</text>
<rect x="520" y="116" width="100" height="22" rx="6" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="1.2" /><text x="570" y="131" text-anchor="middle" fill="#e0e7ff" style="font-size: 11px" font-weight="700">B</text>
<rect x="630" y="116" width="100" height="22" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.2" /><text x="680" y="131" text-anchor="middle" fill="#ccfbf1" style="font-size: 11px" font-weight="700">A</text>
<rect x="740" y="116" width="100" height="22" rx="6" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="1.2" /><text x="790" y="131" text-anchor="middle" fill="#e0e7ff" style="font-size: 11px" font-weight="700">B</text>
<text x="685" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Multiplexing + HPACK</text>
<text x="685" y="196" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">TCP-level blocking remains</text>
</g>
</svg>

<!--
<div dir="rtl">

⁦HTTP/1.1⁩ اتصال‌های ⁦Persistent⁩ یا ⁦Keep-Alive⁩ داره، ولی روی هر اتصال معمولاً یه ⁦Request⁩ در یه زمان. اگه یه ⁦Response⁩ کند باشه، ⁦Request⁩ های بعدی روی همون اتصال معطل می‌مونن. مرورگرها معمولاً با باز کردن حدود شش اتصال موازی این رو دور می‌زنن.

⁦HTTP/2⁩ روی همون ⁦TCP⁩ می‌مونه، ولی پیام‌ها ⁦Frame⁩ باینری می‌شن. ⁦Multiplexing⁩ اجازه می‌ده ⁦Stream⁩ ها درهم برن، و ⁦HPACK⁩ هدرها رو فشرده می‌کنه. با این حال اگه توی سطح ⁦TCP⁩ یه ⁦Packet Loss⁩ رخ بده، داده‌های بعدی همون اتصال همچنان می‌تونن ⁦Block⁩ بشن.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">HTTP/3</div>

# HTTP/3: QUIC Changes the Transport

<div class="sc-lead">Independent streams over UDP — with a real-world caveat about network support.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="24" width="420" height="200" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="1.7" />
<text x="240" y="56" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">TCP loss blocks later data</text>
<rect x="70" y="90" width="80" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.3" /><text x="110" y="113" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">ok</text>
<rect x="170" y="90" width="80" height="36" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.4" stroke-dasharray="4 3" /><text x="210" y="113" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">lost</text>
<rect x="270" y="90" width="80" height="36" rx="8" fill="rgba(147,166,189,0.14)" stroke="#93a6bd" stroke-width="1.3" /><text x="310" y="113" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">held</text>
<rect x="370" y="90" width="50" height="36" rx="8" fill="rgba(147,166,189,0.14)" stroke="#93a6bd" stroke-width="1.3" /><text x="395" y="113" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">…</text>
<text x="240" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Later bytes wait on recovery</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="480" y="24" width="410" height="200" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.7" />
<text x="685" y="56" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">QUIC: loss stays on its stream</text>
<rect x="520" y="84" width="90" height="30" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.3" /><text x="565" y="104" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">S1 ok</text>
<rect x="630" y="84" width="90" height="30" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.3" stroke-dasharray="4 3" /><text x="675" y="104" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">S2 lost</text>
<rect x="740" y="84" width="90" height="30" rx="8" fill="rgba(165,180,252,0.18)" stroke="#a5b4fc" stroke-width="1.3" /><text x="785" y="104" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S3 ok</text>
<text x="685" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Connection ID · mobility</text>
<text x="685" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">UDP may be blocked or slowed</text>
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip teal">QUIC over UDP</span>
<span class="sc-chip gold">Integrated TLS 1.3</span>
<span class="sc-chip">HTTP/2 remains a fallback</span>
</div>

<!--
<div dir="rtl">

⁦HTTP/3⁩ خود ⁦Transport⁩ رو عوض می‌کنه. ⁦QUIC⁩ روی ⁦UDP⁩. تحویل ⁦Reliable⁩ می‌تونه برای هر ⁦Stream⁩ مستقل باشه، پس از دست رفتن یه ⁦Packet⁩ لزوماً ⁦Stream⁩ های نامرتبط رو نگه نمی‌داره. ⁦TLS 1.3⁩ داخل خود ⁦QUIC⁩ یکپارچه‌ست و با ⁦Connection ID⁩ می‌شه موقع تغییر ⁦Wi-Fi⁩ یا شبکه‌ی موبایل تداوم داشت.

همیشه سریع‌تر نیست. بعضی شبکه‌ها ⁦UDP⁩ رو ⁦Block⁩ می‌کنن یا کندش می‌کنن. برای همین ⁦HTTP/2⁩ همچنان یه ⁦Fallback⁩ مهمه.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">0-RTT</div>

# 0-RTT Resumption: Faster, With a Replay Caveat

<div class="sc-lead">Application data may be sent immediately on reconnect — only if safe to repeat.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="40" width="400" height="170" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="240" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Reconnect with 0-RTT</text>
<text x="240" y="128" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Application data may go immediately</text>
<text x="240" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Lower delay on resumption</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="480" y="40" width="400" height="170" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.7" />
<text x="680" y="84" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Replay warning</text>
<text x="680" y="128" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">0-RTT data can be replayed</text>
<text x="680" y="164" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Accept only safe-to-repeat requests, such as GET</text>
</g>
</svg>

<!--
<div dir="rtl">

گاهی ⁦QUIC⁩ با ⁦0-RTT Resumption⁩ اجازه می‌ده موقع اتصال مجدد، داده‌ی ⁦Application⁩ بلافاصله فرستاده بشه. تأخیر کمتر می‌شه، ولی ریسک ⁦Replay⁩ می‌آد. همون داده‌ی ⁦0-RTT⁩ ممکنه دوباره پخش بشه.

پس سرور باید فقط درخواست‌هایی رو روی ⁦0-RTT⁩ بپذیره که تکرارشون امن ـه. مثل ⁦GET⁩. عملیات حساس یا غیرقابل‌تکرار جای این مسیر نیستن.

</div>
-->

---
layout: default
class: sc
section: Edge
---

<div class="sc-kicker">TLS Termination</div>

# TLS Termination at the Edge

<div class="sc-lead">The client’s HTTPS often ends at a load balancer, reverse proxy, or CDN.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="90" :y="110" :scale="0.75" label="Client" :labelSize="13" />
<ScArrow :x1="150" :y1="110" :x2="280" :y2="110" color="#5eead4" :width="2.6" flow />
<text x="215" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">HTTPS</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="290" y="40" width="240" height="140" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<ScGlyph kind="lb" :x="410" :y="90" :scale="0.78" label="LB / Proxy / CDN" :labelSize="12" />
<text x="410" y="158" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">TLS terminates here</text>
</g>
<g class="sc-in" style="--d:.45s">
<ScArrow :x1="540" :y1="80" :x2="640" :y2="55" color="#a5b4fc" :width="2.2" />
<ScArrow :x1="540" :y1="110" :x2="640" :y2="140" color="#a5b4fc" :width="2.2" />
<ScGlyph kind="app" :x="710" :y="45" :scale="0.62" label="Service A" :labelSize="12" />
<ScGlyph kind="app" :x="710" :y="140" :scale="0.62" label="Service B" :labelSize="12" />
<text x="820" y="50" fill="#93a6bd" style="font-size: 12px" font-weight="600">HTTP</text>
<text x="820" y="75" fill="#93a6bd" style="font-size: 12px" font-weight="600">New TLS</text>
<text x="820" y="145" fill="#93a6bd" style="font-size: 12px" font-weight="600">mTLS</text>
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip gold">Route by HTTP path or headers</span>
<span class="sc-chip">Downstream: HTTP · new TLS · mTLS</span>
</div>

<!--
<div dir="rtl">

⁦TLS Termination⁩ یعنی اتصال ⁦HTTPS⁩ کلاینت اغلب روی ⁦Load Balancer⁩، ⁦Reverse Proxy⁩ یا ⁦CDN⁩ تموم می‌شه. مزیت‌ها ایناست. مدیریت متمرکز ⁦Certificate⁩، کمتر شدن کار رمزنگاری روی ⁦Application Server⁩ ها، و بعد از رمزگشایی امکان ⁦Routing⁩ آگاه از ⁦HTTP⁩ بر اساس ⁦Path⁩ یا ⁦Header⁩.

ترافیک داخلی می‌تونه روی شبکه‌ی خصوصی به‌صورت ⁦HTTP⁩ بره، یا یه ⁦TLS⁩ جدید برقرار بشه، یا ⁦mTLS⁩. انتخاب به نیاز امنیتی بستگی داره.

</div>
-->

---
layout: default
class: sc
section: Edge
---

<div class="sc-kicker">Internal Identity</div>

# Internal Identity and Forwarded Headers

<div class="sc-lead">Authenticate services to each other — and trust proxy headers only when your infrastructure sets them.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="36" width="380" height="180" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="230" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">mTLS</text>
<ScGlyph kind="app" :x="130" :y="130" :scale="0.7" label="Caller" :labelSize="12" />
<ScGlyph kind="app" :x="330" :y="130" :scale="0.7" label="Receiver" :labelSize="12" />
<path d="M175 130 H285" stroke="#5eead4" stroke-width="2.2" />
<path d="M285 130 H175" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="5 4" />
<text x="230" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="600">both authenticate</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="460" y="36" width="420" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="670" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Forwarded headers</text>
<text x="670" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700" class="sc-mono">X-Forwarded-For</text>
<text x="670" y="142" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700" class="sc-mono">X-Forwarded-Proto</text>
<text x="670" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Trust only if set by your infrastructure</text>
</g>
</svg>

<!--
<div dir="rtl">

⁦mTLS⁩ یعنی احراز هویت دوطرفه با ⁦Certificate⁩. ⁦Caller⁩ سرویس گیرنده رو ⁦Verify⁩ می‌کنه و ⁦Receiver⁩ هم ⁦Caller⁩ رو. ⁦Service Mesh⁩ هایی مثل ⁦Istio⁩ و ⁦Linkerd⁩ می‌تونن این رو خودکار کنن.

⁦Proxy⁩ ها جزئیات کلاینت اصلی رو توی هدرهایی مثل ⁦X-Forwarded-For⁩ و ⁦X-Forwarded-Proto⁩ جلو می‌فرستن. اپلیکیشن فقط وقتی باید به این هدرها اعتماد کنه که زیرساخت خودش اون‌ها رو ست کرده باشه. وگرنه قابل جعل‌ان.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Checklist</div>

# Operational Choices: Reuse, Certificates, Retries

<div class="sc-lead">Avoid needless handshakes, prevent cert outages, and retry with discipline.</div>

<div class="sc-grid-3 mt-3">
<div class="sc-card" style="padding: 1rem 1rem; min-height: 220px; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #99f6e4">Connections</div>
<div class="sc-card-sub" style="font-size: 0.98rem; margin-top: 0.85rem; line-height: 1.45">
Reuse connections / pools<br/><br/>
CDN edge locations
</div>
</div>
<div class="sc-card" style="padding: 1rem 1rem; min-height: 220px; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #fde68a">Certificates</div>
<div class="sc-card-sub" style="font-size: 0.98rem; margin-top: 0.85rem; line-height: 1.45">
Automate issuance &amp; renewal<br/><br/>
Monitor expiry
</div>
</div>
<div class="sc-card" style="padding: 1rem 1rem; min-height: 220px; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #c7d2fe">Retries</div>
<div class="sc-card-sub" style="font-size: 0.98rem; margin-top: 0.85rem; line-height: 1.45">
Set timeouts<br/>
Retry idempotent requests<br/>
POST: idempotency key<br/>
Backoff + jitter
</div>
</div>
</div>

<!--
<div dir="rtl">

از نظر عملیاتی، ⁦Handshake⁩ های مکرر ⁦Latency⁩ می‌سازن. مخصوصاً روی فاصله‌های طولانی. ⁦Connection Pooling⁩ و ⁦Persistent Connection⁩ از ⁦Setup⁩ های غیرضروری جلوگیری می‌کنن. ⁦CDN⁩ می‌تونه ⁦TLS⁩ رو نزدیک‌تر به کاربر ⁦Terminate⁩ کنه.

انقضای ⁦Certificate⁩ یه ⁦Outage⁩ قابل‌پیشگیری‌ـه. صدور و تمدید رو با ⁦ACME⁩ و ⁦Let's Encrypt⁩ یا ⁦AWS Certificate Manager⁩ خودکار کنید و ⁦Expiry⁩ رو مانیتور کنید. در نهایت ⁦Timeout⁩ بذارید و ⁦Retry⁩ رو منضبط کنید. فقط برای درخواست‌های ⁦Idempotent⁩، برای ⁦POST⁩ از ⁦Idempotency Key⁩، و با ⁦Backoff⁩ به‌همراه ⁦Jitter⁩.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# A Practical Mental Model

<div class="sc-lead">From exchange → protection → protocol evolution → design decisions.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="20" width="210" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="125" y="58" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">HTTP exchange</text>
<text x="125" y="88" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Methods · status codes</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M236 70 H268" stroke="#2a3f5c" stroke-width="2" />
<rect x="270" y="20" width="210" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="375" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">TLS in transit</text>
<text x="375" y="88" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Encrypt · integrity · server auth</text>
</g>
<g class="sc-in" style="--d:.3s">
<path d="M486 70 H518" stroke="#2a3f5c" stroke-width="2" />
<rect x="520" y="20" width="180" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="610" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">HTTP/1.1 → 2 → 3</text>
<text x="610" y="88" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Reuse · mux · QUIC</text>
</g>
<g class="sc-in" style="--d:.4s">
<path d="M706 70 H738" stroke="#2a3f5c" stroke-width="2" />
<rect x="740" y="20" width="160" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="820" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Design</text>
<text x="820" y="88" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Edge · internal · pools</text>
</g>
<g class="sc-in" style="--d:.55s">
<rect x="20" y="148" width="880" height="68" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="460" y="190" text-anchor="middle" fill="#fecdd3" style="font-size: 16px" font-weight="800">Where should TLS terminate in your system?</text>
</g>
</svg>

<!--
<div dir="rtl">

جمع‌بندی این فصل کوتاهه. ⁦HTTP⁩ شکل تبادل ⁦Request⁩ و ⁦Response⁩ رو تعریف می‌کنه. معنای ⁦Method⁩ ها و ⁦Status Code⁩ ها برای ⁦Retry⁩ و قرارداد ⁦API⁩ مهمه. ⁦TLS⁩ داده‌ی در حال انتقال رو محافظت می‌کنه. کل امنیت سیستم باهاش حل نمی‌شه. مسیر ⁦HTTP/1.1⁩ به ⁦HTTP/2⁩ و ⁦HTTP/3⁩ داستان ⁦Reuse⁩ و ⁦Multiplexing⁩ و ⁦Transport⁩ رو جلو می‌بره.

توی طراحی سیستم باید تصمیم بگیرید ⁦TLS⁩ کجا ⁦Terminate⁩ بشه، ترافیک داخلی چطور محافظت بشه، و چطور از ⁦Setup⁩ اتصال بیهوده پرهیز کنید. سؤال عملی برای پایان اینه. ⁦TLS⁩ سیستم شما باید کجا ⁦Terminate⁩ بشه؟ ممنون که تا آخر همراه بودید.

</div>
-->
