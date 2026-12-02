---
theme: default
title: API Styles
info: |
  API Styles — System Design Fundamentals, Session 22.
  A Persian-narrated educational video covering REST, GraphQL, RPC/gRPC,
  WebSockets, Webhooks, and other common communication patterns.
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
  ogTitle: API Styles
  ogDescription: Matching communication to the problem
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 22</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">API Styles</h1>
<div class="mt-3 text-xl muted leading-snug">Matching Communication to the Problem</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">REST</span>
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">GraphQL</span>
<span class="sc-chip" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">RPC / gRPC</span>
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">WebSockets</span>
<span class="sc-chip bad" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Webhooks</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="18" y="28" width="130" height="110" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="83" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">REST</text>
<text x="83" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">resources</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="175" y="28" width="130" height="110" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="240" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">GraphQL</text>
<text x="240" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">selected fields</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="332" y="28" width="130" height="110" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="397" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">RPC</text>
<text x="397" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">operations</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="96" y="170" width="130" height="110" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="161" y="214" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">WebSocket</text>
<text x="161" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">live two-way</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="254" y="170" width="130" height="110" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="319" y="214" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">Webhook</text>
<text x="319" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">event notify</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌ودوم از مجموعه‌ی ⁨System Design Foundations⁩. در جلسه‌ی قبل دیدیم ⁨API⁩ چیست؛ حالا می‌رویم سراغ سؤال بعدی: سیستم‌ها برای حرف زدن با هم، به یک سبک واحد بسنده نمی‌کنند.

گاهی باید یک پروفایل را بگیریم، گاهی یک عملیات مشخص را روی سرویس دیگری صدا بزنیم، گاهی پیام زنده رد و بدل کنیم، و گاهی فقط بگوییم «رویدادی اتفاق افتاد». هر کدام از این مسیرها الگوی ارتباطی خودش را می‌خواهد.

در این ویدیو پنج سبک اصلی را کنار هم می‌گذاریم: ⁨REST⁩، ⁨GraphQL⁩، ⁨RPC/gRPC⁩، ⁨WebSockets⁩ و ⁨Webhooks⁩. سؤال راهنما این است: برای هر مسیر ارتباطی، کدام سبک مناسب‌تر است؟

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Different Problems Need Different Conversations

<div class="sc-lead">Five interaction needs — five communication shapes.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.65rem; grid-template-columns: 1fr 1fr 1fr;">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Profile</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Fetch a profile</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Shape</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Request a specific data shape</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.9rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Operation</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Call a remote operation</div>
</div>
</div>
<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.26s; padding: 0.75rem 0.9rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Live</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Exchange live messages</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Event</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Notify another system about an event</div>
</div>
</div>

<svg viewBox="0 0 920 88" class="sc-svg mt-2">
<g class="sc-in" style="--d:.4s">
<rect x="20" y="18" width="160" height="52" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="100" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Client → Server</text>
<rect x="200" y="18" width="160" height="52" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="280" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Custom view</text>
<rect x="380" y="18" width="160" height="52" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Service → Service</text>
<rect x="560" y="18" width="160" height="52" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="640" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Chat / live</text>
<rect x="740" y="18" width="160" height="52" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="820" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Payment notify</text>
</g>
</svg>

<!--
<div dir="rtl">

بیایید از مثال‌های روزمره شروع کنیم. گاهی کلاینت فقط می‌خواهد پروفایل کاربر را بگیرد. گاهی برای یک صفحه، شکل خاصی از داده لازم است: نام، عکس پروفایل، و چند سفارش اخیر. گاهی یک سرویس باید عملیات مشخصی را روی سرویس دیگری صدا بزند. در چت، پیام‌ها باید زنده و دوطرفه رد و بدل شوند. و وقتی پرداخت موفق می‌شود، سیستم پرداخت باید سیستم دیگری را از آن رویداد مطلع کند—نه این‌که مدام پرس‌وجو کند.

این نیازهای متفاوت، سبک‌های ⁨API⁩ متفاوتی را توجیه می‌کنند. قبل از ورود به هر سبک، اول ببینیم اصلاً یک ⁨API Style⁩ چه چیزی را تعریف می‌کند.

</div>
-->

---
layout: default
class: sc
section: Framing
---

<div class="sc-kicker">Framing</div>

# What Does an API Style Define?

<div class="sc-lead">An API is how software communicates. Its <b>style</b> is the communication pattern.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<circle cx="460" cy="150" r="78" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="460" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Communication</text>
<text x="460" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">pattern</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="40" width="250" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="165" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">How data is requested</text>
<path d="M290 75 L372 120" stroke="#2a3f5c" stroke-width="1.6" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="630" y="40" width="250" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="755" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="700">How data is structured</text>
<path d="M630 75 L548 120" stroke="#2a3f5c" stroke-width="1.6" />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="40" y="200" width="250" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="165" y="232" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">Request–response</text>
<text x="165" y="252" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">or ongoing stream?</text>
<path d="M290 235 L372 180" stroke="#2a3f5c" stroke-width="1.6" />
</g>
<g class="sc-in" style="--d:.44s">
<rect x="630" y="200" width="250" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="755" y="242" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="700">Who initiates communication?</text>
<path d="M630 235 L548 180" stroke="#2a3f5c" stroke-width="1.6" />
</g>
</svg>

<!--
<div dir="rtl">

⁨API⁩ مشخص می‌کند نرم‌افزارها چطور با هم حرف بزنند؛ ولی ⁨API Style⁩ الگوی همان ارتباط را تعریف می‌کند. برای مقایسه‌ی سبک‌ها، این چهار سؤال را نگه دارید.

داده چطور درخواست می‌شود؟ ساختار پاسخ چگونه است؟ ارتباط یک ⁨Request–Response⁩ ساده است یا جریان مداوم؟ و چه کسی ارتباط را شروع می‌کند—کلاینت، سرور، یا هر دو؟

با این لنز، اول سراغ ⁨REST⁩ می‌رویم؛ سبکی که ⁨API⁩ را حول ⁨Resource⁩ سازمان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: REST
---

<div class="sc-kicker">REST</div>

# REST Organizes APIs Around Resources

<div class="sc-lead">Think <b>resources</b>, then map each one to a URL and an HTTP method.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="40" width="240" height="200" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="150" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Resources</text>
<text x="150" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="700">users</text>
<text x="150" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="700">orders</text>
<text x="150" y="192" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="700">products</text>
</g>
<g class="sc-in" style="--d:.25s">
<path d="M290 140 H360" stroke="#5eead4" stroke-width="2.4" />
<polygon points="360,135 372,140 360,145" fill="#5eead4" />
<text x="330" y="124" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Resource → URL</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="390" y="70" width="230" height="140" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.7" />
<text x="505" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">User resource</text>
<text x="505" y="158" text-anchor="middle" fill="#5eead4" style="font-size: 22px" font-weight="800" font-family="var(--slidev-font-mono)">/users/123</text>
</g>
<g class="sc-in" style="--d:.45s">
<path d="M640 140 H700" stroke="#a5b4fc" stroke-width="2.4" />
<polygon points="700,135 712,140 700,145" fill="#a5b4fc" />
</g>
<g class="sc-in" style="--d:.55s">
<rect x="720" y="70" width="170" height="140" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="805" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">HTTP method</text>
<text x="805" y="158" text-anchor="middle" fill="#eaf0f8" style="font-size: 22px" font-weight="800" font-family="var(--slidev-font-mono)">GET</text>
<text x="805" y="186" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">expresses the operation</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨REST⁩ ذهنیت اصلی این است: اول ⁨Resource⁩ها را ببینید—کاربرها، سفارش‌ها، محصولات—نه مجموعه‌ای از اکشن‌های پراکنده. هر ⁨Resource⁩ به یک ⁨URL⁩ نگاشت می‌شود و متد ⁨HTTP⁩ نوع عملیات را بیان می‌کند.

مثال ساده: ⁨`GET /users/123`⁩ یعنی «⁨Resource⁩ کاربر با شناسه‌ی ۱۲۳ را بخوان». طراحی حول منبع است، نه حول نام یک تابع. حالا ببینیم خودِ متدها چه معنایی حمل می‌کنند.

</div>
-->

---
layout: default
class: sc
section: REST
---

<div class="sc-kicker">REST · Methods</div>

# HTTP Methods Carry Meaning

<div class="sc-lead"><b>Safe</b> = does not change server state · <b>Idempotent</b> = repeating has the same effect as once</div>

<table class="sc-table mt-2" style="font-size: 0.98rem">
<thead>
<tr><th>Method</th><th>Meaning</th><th>Safe</th><th>Idempotent</th></tr>
</thead>
<tbody>
<tr v-click><td class="sc-mono" style="color: #5eead4">GET</td><td>Read a resource</td><td style="color: #34d399">Yes</td><td style="color: #34d399">Yes</td></tr>
<tr v-click><td class="sc-mono" style="color: #f4c14a">POST</td><td>Create or trigger processing</td><td style="color: #f87171">No</td><td style="color: #f87171">No by default</td></tr>
<tr v-click><td class="sc-mono" style="color: #a5b4fc">PUT</td><td>Replace a resource</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
<tr v-click><td class="sc-mono" style="color: #d8b4fe">PATCH</td><td>Partially update a resource</td><td style="color: #f87171">No</td><td style="color: #fde68a">Depends on the patch</td></tr>
<tr v-click><td class="sc-mono" style="color: #fb7185">DELETE</td><td>Delete a resource</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

دو واژه‌ی کلیدی را دقیق نگه دارید. ⁨Safe⁩ یعنی درخواست حالت سرور را عوض نمی‌کند. ⁨Idempotent⁩ یعنی تکرار همان درخواست، از نظر اثر نهایی، مثل یک‌بار فرستادن است.

⁨GET⁩ خواندن است؛ هم ⁨Safe⁩ و هم ⁨Idempotent⁩. ⁨POST⁩ برای ایجاد یا شروع پردازش است؛ ⁨Safe⁩ نیست و به‌صورت پیش‌فرض ⁨Idempotent⁩ هم نیست. ⁨PUT⁩ جایگزینی کامل است و ⁨Idempotent⁩ است. برای ⁨PATCH⁩، ⁨Idempotent⁩ بودن به خودِ پَچ بستگی دارد. ⁨DELETE⁩ هم ⁨Safe⁩ نیست ولی ⁨Idempotent⁩ است.

این قرارداد معنایی، یکی از دلایلی است که ⁨REST⁩ روی ⁨HTTP⁩ این‌قدر خوانا و قابل‌ابزار شده. در اسلاید بعد، بی‌حالت بودن و پشتیبانی گسترده‌ی ⁨REST⁩ را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: REST
---

<div class="sc-kicker">REST · Properties</div>

# REST: Stateless and Widely Supported

<div class="sc-lead">Each request stands alone — any healthy server can handle it.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.8rem 1rem">
<div class="sc-card-title" style="font-size: 1.1rem">Each request carries the information needed to process it</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.2s; padding: 0.8rem 1rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-title" style="font-size: 1.1rem">Any server behind a load balancer can handle a request</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.8rem 1rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">HTTP status codes · cache headers · common tooling</div>
</div>
</div>
<div>
<svg viewBox="0 0 420 250" class="sc-svg">
<g class="sc-in" style="--d:.15s">
<rect x="20" y="30" width="100" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="70" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Client</text>
<path d="M120 55 H175" stroke="#5eead4" stroke-width="2" />
<polygon points="175,50 187,55 175,60" fill="#5eead4" />
<text x="150" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">+ token</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="195" y="20" width="90" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">LB</text>
<path d="M285 40 H320" stroke="#a5b4fc" stroke-width="1.8" />
<path d="M285 45 C300 80, 300 110, 320 130" fill="none" stroke="#a5b4fc" stroke-width="1.8" />
<path d="M285 50 C300 100, 300 160, 320 190" fill="none" stroke="#a5b4fc" stroke-width="1.8" />
</g>
<g class="sc-in" style="--d:.42s">
<rect x="320" y="18" width="80" height="44" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="360" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S1</text>
<rect x="320" y="108" width="80" height="44" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="360" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S2</text>
<rect x="320" y="178" width="80" height="44" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="360" y="205" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S3</text>
</g>
</svg>
<div class="sc-card sc-in mt-1" style="--d:.5s; padding: 0.65rem 0.85rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.92rem; color: #fda4af; font-weight: 700">Caveat</div>
<div style="font-size: 0.95rem; color: #d5e0ee; margin-top: 0.25rem">Strict REST includes HATEOAS; many practical “RESTful” APIs omit it</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

بی‌حالت بودن یعنی هر درخواست، اطلاعات لازم برای پردازش را با خودش می‌آورد—مثلاً ⁨Auth Token⁩. سرور لازم نیست «جلسه‌ی قبلی این کلاینت» را در حافظه نگه دارد؛ بنابراین هر سرور پشت ⁨Load Balancer⁩ می‌تواند همان درخواست را هندل کند. این ویژگی، مقیاس‌پذیری افقی را ساده‌تر می‌کند.

⁨REST⁩ محبوب شد چون مدل ذهنی ساده‌ای دارد، دیباگش آسان است، ابزارهای زیادی از آن پشتیبانی می‌کنند، و اکوسیستم ⁨HTTP⁩—مثل کدهای وضعیت و هدرهای کش—رایگان همراهش می‌آید.

یک نکته‌ی مهم: ⁨REST⁩ سخت‌گیرانه به تعریف ⁨Fielding⁩ شامل ⁨HATEOAS⁩ است؛ یعنی لینک‌هایی که گام بعدی را در خود پاسخ می‌آورند. اما بسیاری از ⁨API⁩هایی که عملاً «⁨RESTful⁩» نامیده می‌شوند، این بخش را کنار می‌گذارند و اغلب با ⁨OpenAPI⁩ مستند می‌شوند. در اسلاید بعد می‌رسیم به هزینه‌ی رایج ⁨REST⁩: وقتی پاسخ با نیاز صفحه‌ی کلاینت جور درنمی‌آید.

</div>
-->

---
layout: default
class: sc
section: REST
---

<div class="sc-kicker">REST · Trade-off</div>

# REST Trade-off: The Response May Not Fit the Screen

<div class="sc-lead">Over-fetching and under-fetching both cost latency — especially on mobile.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="20" width="420" height="235" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.7" />
<text x="230" y="55" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">Over-fetching</text>
<text x="230" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">more data than needed</text>
<rect x="55" y="105" width="140" height="120" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="125" y="160" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Profile</text>
<text x="125" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">screen</text>
<path d="M210 165 H250" stroke="#fb7185" stroke-width="2" />
<rect x="255" y="115" width="155" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#fb7185" stroke-width="1.5" />
<text x="332" y="150" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Oversized</text>
<text x="332" y="175" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">response</text>
<text x="332" y="198" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">unused fields</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="480" y="20" width="420" height="235" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.7" />
<text x="690" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Under-fetching</text>
<text x="690" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">multiple requests to assemble a view</text>
<rect x="520" y="110" width="100" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="1.4" />
<text x="570" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">/users</text>
<rect x="640" y="110" width="100" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="1.4" />
<text x="690" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">/orders</text>
<rect x="760" y="110" width="100" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="1.4" />
<text x="810" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">/…</text>
<text x="690" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">More round trips → more latency</text>
<text x="690" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">GraphQL was designed to address this problem</text>
</g>
</svg>

<!--
<div dir="rtl">

صفحه‌ی پروفایل را تصور کنید. اگر یک ⁨Endpoint⁩ ⁨REST⁩ خیلی بیشتر از نیاز صفحه داده برگرداند، ⁨Over-fetching⁩ دارید. اگر برای ساختن همان صفحه چند درخواست جدا لازم باشد—کاربر، سفارش‌ها، و چیزهای دیگر—⁨Under-fetching⁩ دارید.

هر ⁨Round Trip⁩ اضافه یعنی تأخیر بیشتر؛ و روی شبکه‌ی موبایل این هزینه می‌تواند خیلی ملموس باشد. ⁨GraphQL⁩ دقیقاً برای همین مسئله طراحی شد: کلاینت شکل داده‌ی موردنیازش را بگوید. البته هیچ سبکی بدون هزینه نیست—ولی اول ببینیم ⁨GraphQL⁩ چطور این مشکل را حل می‌کند.

</div>
-->

---
layout: default
class: sc
section: GraphQL
---

<div class="sc-kicker">GraphQL</div>

# GraphQL: The Client Selects the Fields

<div class="sc-lead">One query · matching response shape — illustrative example.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.8rem; align-items: start">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.75rem">One query</div>
<pre class="sc-mono mt-3" style="font-size: 0.92rem; line-height: 1.45; color: #eaf0f8; margin: 0; white-space: pre-wrap">user(id: "123") {
  name
  profilePicture
  orders(first: 5) {
    id
    total
  }
}</pre>
</div>
<div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.75rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem">User: name + profile picture</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.32s; padding: 0.75rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem">Five recent orders: id + total</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.42s; padding: 0.75rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size: 1.1rem; color: #99f6e4">The response follows the requested shape</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

همان صفحه‌ی پروفایل را با ⁨GraphQL⁩ ببینید. به‌جای چند درخواست ⁨REST⁩، کلاینت در یک ⁨Query⁩ می‌گوید: برای کاربر ۱۲۳، فقط ⁨name⁩ و ⁨profilePicture⁩ را می‌خواهم، و از سفارش‌ها فقط پنج مورد اخیر با ⁨id⁩ و ⁨total⁩.

پاسخ هم دقیقاً همان شکلی را دنبال می‌کند که درخواست شده. کلاینت فیلدهای لازم را انتخاب می‌کند و این نما را در یک رفت‌وبرگشت می‌گیرد. حالا سراغ قابلیت‌ها و هزینه‌های ⁨GraphQL⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: GraphQL
---

<div class="sc-kicker">GraphQL · Capabilities &amp; Costs</div>

# GraphQL Schema, Capabilities, and Costs

<div class="sc-lead">Flexible client views — with guardrails and operational trade-offs.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.75rem 0.95rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-chip gold" style="font-size: 0.72rem">Schema</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">types · fields · operations</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.18s; padding: 0.75rem 0.95rem">
<div class="sc-card-title" style="font-size: 1.05rem">Queries · mutations · subscriptions</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.75rem 0.95rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">Flexible client views</div>
</div>
</div>
<div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.95rem; color: #fda4af; font-weight: 700">Guardrails: query depth / cost</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.7rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.95rem; color: #fda4af; font-weight: 700">N+1: 1 users query + 100 order queries = 101</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.4s; padding: 0.7rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.95rem; color: #fda4af; font-weight: 700">HTTP caching is less straightforward</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨GraphQL⁩ یک ⁨Schema⁩ قوی دارد: تایپ‌ها، فیلدها، و عملیات‌ها مشخص‌اند؛ کلاینت می‌تواند ببیند چه داده‌هایی در دسترس است. برای خواندن از ⁨Query⁩، برای نوشتن از ⁨Mutation⁩، و برای به‌روزرسانی زنده از ⁨Subscription⁩ استفاده می‌شود.

انعطاف کلاینت هزینه هم دارد. برای جلوگیری از پرس‌وجوهای خیلی عمیق، معمولاً محدودیت عمق یا هزینه می‌گذارند. مشکل ⁨N+1⁩ هم رایج است: یک پرس‌وجوی کاربران، بعد برای هر کاربر یک پرس‌وجوی سفارش—مثلاً ۱ به‌علاوه‌ی ۱۰۰ می‌شود ۱۰۱. برای کاهشش اغلب از ⁨DataLoader⁩ و ⁨Batching⁩ استفاده می‌شود. کش کردن هم نسبت به کش ساده روی ⁨URL⁩های ⁨REST⁩ سرراست‌تر نیست.

جمع‌بندی منبع: ⁨GraphQL⁩ برای نیازهای داده‌ای متنوع کلاینت و رابطه‌های پیچیده مناسب است؛ ولی اگر چند ⁨Endpoint⁩ پایدار ⁨REST⁩ کافی باشد، اغلب امن‌سازی، کش، و عملیات روزمره ساده‌تر می‌ماند. حالا سبک بعدی: فکر کردن به عملیات، نه منبع—یعنی ⁨RPC⁩.

</div>
-->

---
layout: default
class: sc
section: RPC
---

<div class="sc-kicker">RPC</div>

# RPC: Think in Operations

<div class="sc-lead"><b>REST:</b> Which resource? · <b>RPC:</b> Which operation?</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="30" width="280" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.7" />
<text x="170" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">REST</text>
<text x="170" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Which resource?</text>
<rect x="70" y="140" width="200" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="170" y="174" text-anchor="middle" fill="#5eead4" style="font-size: 16px" font-weight="800" font-family="var(--slidev-font-mono)">GET /users/123</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="360" y="30" width="530" height="200" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="625" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">RPC — Call a remote function</text>
<text x="625" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Function name + parameters</text>
<path d="M470 130 H560" stroke="#a5b4fc" stroke-width="2.2" />
<polygon points="560,125 572,130 560,135" fill="#a5b4fc" />
<text x="625" y="136" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">remote execution</text>
<path d="M690 130 H780" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="780,125 792,130 780,135" fill="#f4c14a" />
<text x="625" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">→ result</text>
<text x="625" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">JSON-RPC: JSON over HTTP</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨RPC⁩ یعنی ⁨Remote Procedure Call⁩: طوری با سرویس دور حرف بزنید که انگار یک تابع محلی را صدا می‌زنید. نام تابع، پارامترها، اجرا در سمت دیگر، و برگشت نتیجه.

تفاوت اصلی با ⁨REST⁩ این است که اینجا ذهنیت عملیات‌محور است، نه منبع‌محور. سؤال از «کدام ⁨Resource⁩؟» به «کدام عملیات؟» جابه‌جا می‌شود. ⁨RPC⁩ می‌تواند روی ترنسپورت‌ها و فرمت‌های سریال‌سازی مختلف پیاده شود؛ یک نمونه‌ی آشنا ⁨JSON-RPC⁩ است: ⁨JSON⁩ روی ⁨HTTP⁩. نسخه‌ی مدرن و قراردادی‌تر این ایده، ⁨gRPC⁩ است.

</div>
-->

---
layout: default
class: sc
section: gRPC
---

<div class="sc-kicker">gRPC</div>

# gRPC: A Contract That Generates Code

<div class="sc-lead">One <b>.proto</b> contract → generated clients and servers across languages.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="300" y="20" width="320" height="90" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">.proto contract</text>
<text x="460" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">UserService · GetUser</text>
</g>
<g class="sc-in" style="--d:.25s">
<path d="M380 110 V145" stroke="#a5b4fc" stroke-width="2" />
<path d="M540 110 V145" stroke="#5eead4" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.35s">
<rect x="80" y="155" width="280" height="95" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="220" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Generated client</text>
<text x="220" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Java client</text>
</g>
<g class="sc-in" style="--d:.45s">
<rect x="560" y="155" width="280" height="95" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.7" />
<text x="700" y="195" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Generated server</text>
<text x="700" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Go or Python service</text>
</g>
<g class="sc-in" style="--d:.55s">
<rect x="340" y="175" width="240" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">GetUserRequest → GetUserResponse</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨gRPC⁩ یک فریم‌ورک مدرن ⁨RPC⁩ است. تعریف سرویس—معمولاً در فایل ⁨`.proto`⁩—مشخص می‌کند چه عملیات‌هایی وجود دارد، چه داده‌ای به‌عنوان درخواست می‌آید، و چه پاسخی برمی‌گردد. مثلاً ⁨UserService⁩ با عملیات ⁨GetUser⁩، از ⁨GetUserRequest⁩ به ⁨GetUserResponse⁩.

از روی همین قرارداد، کد کلاینت و سرور تولید می‌شود. بنابراین یک کلاینت ⁨Java⁩ می‌تواند با سرویسی به زبان ⁨Go⁩ یا ⁨Python⁩ حرف بزند، چون هر دو طرف همان قرارداد را اجرا می‌کنند. در اسلاید بعد می‌بینیم چرا این مدل برای ارتباط داخلی سرویس‌ها کارآمد است.

</div>
-->

---
layout: default
class: sc
section: gRPC
---

<div class="sc-kicker">gRPC · Efficiency</div>

# Why gRPC Is Efficient

<div class="sc-lead">Compact messages, shared contracts, and HTTP/2 features.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.8rem">
<div>
<svg viewBox="0 0 440 230" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="10" y="20" width="190" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="105" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">JSON-like</text>
<text x="105" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">"name": "Ada"</text>
<text x="105" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">"id": "123"</text>
<text x="105" y="146" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">field names repeated</text>
</g>
<g class="sc-in" style="--d:.25s">
<rect x="240" y="20" width="190" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="335" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Protobuf</text>
<text x="335" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">compact binary</text>
<text x="335" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">names in contract</text>
<text x="335" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">not in every message</text>
</g>
</svg>
</div>
<div>
<div class="sc-card sc-in" style="--d:.15s; padding: 0.7rem 0.95rem">
<div class="sc-card-title" style="font-size: 1.05rem">Protocol Buffers: compact binary messages</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.25s; padding: 0.7rem 0.95rem">
<div class="sc-card-title" style="font-size: 1.05rem">Field names are defined in the contract</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.35s; padding: 0.7rem 0.95rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem">HTTP/2: multiplexing · streaming</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.45s; padding: 0.7rem 0.95rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">Deadlines: caller sets how long it will wait</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Protocol Buffers⁩ پیام‌ها را به‌صورت باینری فشرده می‌فرستد. چون هر دو طرف نام فیلدها را از قرارداد می‌دانند، لازم نیست آن نام‌ها در هر پیام تکرار شوند. نتیجه‌ای که منبع می‌گوید معمولاً این است: پیلود کوچک‌تر و سریال‌سازی سریع‌تر.

روی ⁨HTTP/2⁩ چند درخواست می‌توانند هم‌زمان روی یک اتصال ⁨Multiplex⁩ شوند و ⁨Streaming⁩ هم پشتیبانی می‌شود. ⁨Deadline⁩ هم به فراخواننده اجازه می‌دهد مشخص کند چقدر منتظر می‌ماند. این ویژگی‌ها ⁨gRPC⁩ را برای ارتباط داخلی بین سرویس‌ها جذاب می‌کند—ولی هزینه‌هایی هم دارد که در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: gRPC
---

<div class="sc-kicker">gRPC · Trade-offs</div>

# gRPC Trade-offs and Common Placement

<div class="sc-lead">Often inside the system — with REST or GraphQL at the edge.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.8rem">
<div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.75rem 0.95rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">Binary is harder to inspect manually</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.2s; padding: 0.75rem 0.95rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">Browsers need gRPC-Web and a proxy</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.75rem 0.95rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-card-title" style="font-size: 1.05rem">Both sides need the Protobuf definitions</div>
</div>
</div>
<div>
<svg viewBox="0 0 440 250" class="sc-svg">
<g class="sc-in" style="--d:.2s">
<rect x="20" y="30" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="80" y="66" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Clients</text>
<path d="M140 55 H185" stroke="#f4c14a" stroke-width="2" />
<rect x="185" y="20" width="140" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="255" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">API layer</text>
<text x="255" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">REST / GraphQL</text>
</g>
<g class="sc-in" style="--d:.4s">
<path d="M255 100 V130" stroke="#a5b4fc" stroke-width="2" />
<text x="300" y="122" fill="#c7d2fe" style="font-size: 11px" font-weight="700">gRPC</text>
<rect x="80" y="140" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="130" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Orders</text>
<rect x="200" y="140" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="250" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Users</text>
<rect x="320" y="140" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="370" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Payments</text>
<text x="255" y="225" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Common pattern — not a universal rule</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

پیام باینری برای بازرسی دستی سخت‌تر است. مرورگرها مستقیم با ⁨gRPC⁩ راحت کار نمی‌کنند و معمولاً به ⁨gRPC-Web⁩ و یک ⁨Proxy⁩ نیاز دارند. و هر دو طرف باید تعریف‌های ⁨Protobuf⁩ را داشته باشند.

یک الگوی رایج—نه قانون همه‌جایی—این است که بیرون سیستم ⁨REST⁩ یا ⁨GraphQL⁩ باشد و داخل سیستم سرویس‌ها با ⁨gRPC⁩ حرف بزنند. تا اینجا بیشتر درباره‌ی ⁨Request–Response⁩ حرف زدیم. حالا می‌رویم سراغ اتصال پایدار و دوطرفه: ⁨WebSockets⁩.

</div>
-->

---
layout: default
class: sc
section: WebSockets
---

<div class="sc-kicker">WebSockets</div>

# WebSockets Keep the Conversation Open

<div class="sc-lead">Upgrade once — then both sides can send whenever needed.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="40" width="160" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="120" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Client</text>
<text x="120" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Upgrade request</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M210 75 H340" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="340,70 352,75 340,80" fill="#f4c14a" />
<text x="275" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">HTTP Upgrade</text>
<path d="M340 105 H210" stroke="#34d399" stroke-width="2.2" />
<polygon points="210,100 198,105 210,110" fill="#34d399" />
<text x="275" y="132" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">101 Switching Protocols</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="370" y="40" width="160" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="450" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Server</text>
<text x="450" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">persistent socket</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="60" y="170" width="800" height="85" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Persistent, bidirectional connection</text>
<text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Send chat message · New message from Bob · Bob is typing…</text>
</g>
</svg>

<div class="sc-chips mt-2 justify-center">
<span class="sc-chip teal" style="font-size: 0.85rem">Chat</span>
<span class="sc-chip gold" style="font-size: 0.85rem">Notifications</span>
<span class="sc-chip" style="font-size: 0.85rem">Multiplayer</span>
<span class="sc-chip good" style="font-size: 0.85rem">Live dashboards</span>
</div>

<!--
<div dir="rtl">

در ⁨HTTP⁩ معمولی، کلاینت درخواست می‌فرستد، پاسخ می‌گیرد، و آن تعامل تمام می‌شود. ⁨WebSocket⁩ این مدل را عوض می‌کند: اول یک درخواست ⁨Upgrade⁩ می‌رود و سرور با ⁨101 Switching Protocols⁩ موافقت می‌کند؛ بعد یک اتصال پایدار و دوطرفه باز می‌ماند.

از آن به بعد هر دو طرف می‌توانند وقتی لازم شد پیام بفرستند—مثلاً ارسال پیام چت، پیام جدید از باب، یا «باب در حال تایپ است…». کاربردهای رایج همین‌اند: چت، نوتیفیکیشن، بازی چندنفره، و داشبورد زنده. البته نگه‌داشتن این اتصال‌ها پیچیدگی عملیاتی دارد.

</div>
-->

---
layout: default
class: sc
section: WebSockets
---

<div class="sc-kicker">WebSockets · Operations</div>

# WebSockets Add Operational Complexity

<div class="sc-lead">Long-lived connections need reconnects, routing, and shared fan-out.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="30" width="120" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="100" y="63" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Alice</text>
<rect x="40" y="160" width="120" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="100" y="193" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Bob</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M160 55 H240" stroke="#7dd3fc" stroke-width="2" />
<path d="M160 185 H240" stroke="#7dd3fc" stroke-width="2" />
<rect x="240" y="25" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="315" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Server A</text>
<text x="315" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Alice → Server A</text>
<rect x="240" y="150" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="315" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Server B</text>
<text x="315" y="203" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Bob → Server B</text>
</g>
<g class="sc-in" style="--d:.38s">
<path d="M390 60 H470" stroke="#fb7185" stroke-width="2" />
<path d="M390 185 H470" stroke="#fb7185" stroke-width="2" />
<rect x="470" y="80" width="220" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.7" />
<text x="580" y="118" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Shared pub/sub</text>
<text x="580" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">e.g. Redis</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="720" y="80" width="160" height="90" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="800" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Keep open</text>
<text x="800" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Reconnect</text>
<text x="800" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Route messages</text>
</g>
</svg>

<!--
<div dir="rtl">

اتصال‌های طولانی‌عمر مسئولیت‌هایی دارند: باید باز بمانند، قطع و وصل را مدیریت کنید، و هر پیام را به اتصال درست برسانید. وقتی آلیس به سرور ⁨A⁩ وصل است و باب به سرور ⁨B⁩، مسیریابی سخت‌تر می‌شود؛ برای همین اغلب یک لایه‌ی مشترک ⁨Pub/Sub⁩ مثل ⁨Redis⁩ می‌گذارند. ⁨Load Balancer⁩ هم باید از اتصال‌های طولانی‌عمر پشتیبانی کند.

جمع‌بندی: ⁨WebSocket⁩ برای تعامل دوطرفه‌ی کم‌تأخیر مناسب است؛ ولی اگر ⁨Request–Response⁩ معمولی کافی است، ⁨HTTP⁩ ساده‌تر می‌ماند. سبک بعدی برعکسِ پرس‌وجوی مداوم است: وقتی رویداد رخ داد، خودِ فرستنده خبر می‌دهد—⁨Webhook⁩.

</div>
-->

---
layout: default
class: sc
section: Webhooks
---

<div class="sc-kicker">Webhooks</div>

# Webhooks: Notify When an Event Happens

<div class="sc-lead">Register a URL — the sender calls it when the event occurs.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="70" width="200" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="140" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Stripe</text>
<text x="140" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Payment succeeds</text>
</g>
<g class="sc-in" style="--d:.25s">
<path d="M260 115 H360" stroke="#fb7185" stroke-width="2.4" />
<polygon points="360,110 372,115 360,120" fill="#fb7185" />
<text x="315" y="95" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">sender-initiated</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="390" y="50" width="320" height="150" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="550" y="90" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Registered URL</text>
<text x="550" y="122" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" font-family="var(--slidev-font-mono)">POST /webhooks/stripe</text>
<text x="550" y="155" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700" font-family="var(--slidev-font-mono)">payment_intent.succeeded</text>
<text x="550" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Receiver: verify event → respond 200 OK</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="740" y="85" width="140" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="810" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Not polling</text>
<text x="810" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">event push</text>
</g>
</svg>

<!--
<div dir="rtl">

به‌جای این‌که مدام بپرسید «پرداخت انجام شد؟»، یک ⁨URL⁩ ثبت می‌کنید. وقتی رویداد رخ می‌دهد—مثلاً پرداخت موفق—فرستنده خودش به همان آدرس درخواست می‌زند. در مثال ⁨Stripe⁩، یک ⁨POST⁩ به ⁨`/webhooks/stripe`⁩ با رویداد ⁨`payment_intent.succeeded`⁩ می‌آید.

گیرنده رویداد را بررسی می‌کند و معمولاً با ⁨200 OK⁩ پاسخ می‌دهد؛ پردازش سنگین‌تر اغلب ناهمگام است. کاربردها از پرداخت و به‌روزرسانی‌های ⁨GitHub⁩ تا نوتیفیکیشن ایمیل، پایپ‌لاین‌های ⁨CI/CD⁩ و یکپارچه‌سازی‌ها گسترده است. اما قابل‌اعتماد بودن و امنیت ⁨Webhook⁩ داستان جداگانه‌ای دارد.

</div>
-->

---
layout: default
class: sc
section: Webhooks
---

<div class="sc-kicker">Webhooks · Reliability &amp; Security</div>

# Webhooks: Reliability and Security

<div class="sc-lead">Acknowledge fast · process later · verify the sender · stay idempotent.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.95rem; display: flex; align-items: center; gap: 0.8rem">
<span class="sc-chip teal" style="min-width: 2rem; justify-content: center">1</span>
<div class="sc-card-title" style="font-size: 1.05rem">Store event → return 200 OK → background job</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.16s; padding: 0.7rem 0.95rem; display: flex; align-items: center; gap: 0.8rem">
<span class="sc-chip gold" style="min-width: 2rem; justify-content: center">2</span>
<div class="sc-card-title" style="font-size: 1.05rem">Retries can create duplicates</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.24s; padding: 0.7rem 0.95rem; display: flex; align-items: center; gap: 0.8rem">
<span class="sc-chip" style="min-width: 2rem; justify-content: center">3</span>
<div class="sc-card-title" style="font-size: 1.05rem">Idempotency: store and check event ID</div>
</div>
</div>
<div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-chip teal" style="font-size: 0.75rem">Security</div>
<div class="sc-card-title mt-3" style="font-size: 1.1rem">Verify sender: signature / shared secret</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem">Example: Stripe-Signature HMAC</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.35s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-chip gold" style="font-size: 0.75rem">Replay protection</div>
<div class="sc-card-title mt-3" style="font-size: 1.1rem">Timestamp</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem">Reject old replayed events</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

توصیه‌ی عملی این است: رویداد را ذخیره کنید، سریع ⁨200 OK⁩ برگردانید، و کار سنگین را به یک ⁨Background Job⁩ بسپارید. اگر دیر جواب بدهید، فرستنده ممکن است دوباره تلاش کند.

همین ⁨Retry⁩ها می‌توانند تحویل تکراری بسازند؛ پس باید ⁨Idempotent⁩ باشید: شناسه‌ی رویداد را نگه دارید و قبل از پردازش دوباره چک کنید. برای امنیت، فرستنده را با امضا یا ⁨Shared Secret⁩ تأیید کنید—مثل هدر ⁨Stripe-Signature⁩ با ⁨HMAC⁩. ⁨Timestamp⁩ هم کمک می‌کند رویدادهای قدیمیِ بازپخش‌شده را رد کنید.

علاوه بر این سبک‌های اصلی، چند الگوی دیگر هم در سیستم‌های واقعی دیده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Other
---

<div class="sc-kicker">Other Styles</div>

# Other Styles: SSE, Message-Driven APIs, SOAP

<div class="sc-lead">Three more patterns you will meet in real systems.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 0.95rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip good" style="font-size: 0.75rem">SSE</div>
<div class="sc-card-title mt-3" style="font-size: 1.1rem">One-way server-to-browser stream</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem">EventSource</div>
<div class="mt-3" style="color: #d5e0ee; font-size: 0.95rem; line-height: 1.35">Notifications · progress · LLM token streaming</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.85rem 0.95rem; border-color: rgba(216,180,254,0.4)">
<div class="sc-chip" style="font-size: 0.75rem; border-color: rgba(216,180,254,0.5)">Message-driven</div>
<div class="sc-card-title mt-3" style="font-size: 1.1rem">Producer → Kafka / Pub/Sub → consumers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem">Independent consumers</div>
<div class="mt-3" style="color: #fda4af; font-size: 0.95rem; line-height: 1.35">Trade-off: debugging, ordering, schema changes</div>
</div>
<div class="sc-card sc-in" style="--d:.34s; padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-chip gold" style="font-size: 0.75rem">SOAP</div>
<div class="sc-card-title mt-3" style="font-size: 1.1rem">XML + WSDL</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem">Older integrations</div>
<div class="mt-3" style="color: #d5e0ee; font-size: 0.95rem; line-height: 1.35">Banking · insurance · healthcare · government</div>
<div class="mt-2" style="color: #fde68a; font-size: 0.9rem; font-weight: 700">May be required by a partner</div>
</div>
</div>

<!--
<div dir="rtl">

⁨SSE⁩ یک جریان یک‌طرفه از سرور به مرورگر است و با ⁨EventSource⁩ کار می‌کند. برای نوتیفیکیشن، نمایش پیشرفت، یا استریم توکن‌های ⁨LLM⁩ اغلب از ⁨WebSocket⁩ ساده‌تر است. ولی اگر کلاینت هم باید مرتب پیام بفرستد، ⁨WebSocket⁩ مناسب‌تر می‌ماند. ⁨SSE⁩ دوطرفه نیست.

در ⁨API⁩های پیام‌محور، تولیدکننده پیام را به ⁨Kafka⁩ یا ⁨Pub/Sub⁩ می‌فرستد و مصرف‌کننده‌ها مستقل واکنش نشان می‌دهند. این الگو وقتی خوب است که تولیدکننده نباید منتظر تک‌تک مصرف‌کننده‌ها بماند؛ هزینه‌اش پیچیدگی دیباگ، ترتیب پیام‌ها، و تغییر ⁨Schema⁩ است.

⁨SOAP⁩ با ⁨XML⁩ و ⁨WSDL⁩ در ⁨API⁩های جدید کمتر دیده می‌شود، ولی هنوز در بانکداری، بیمه، سلامت و دولت وجود دارد؛ و اگر شریک یکپارچه‌سازی همان را بخواهد، همان را استفاده می‌کنید. حالا ببینیم سیستم‌های واقعی چطور این سبک‌ها را ترکیب می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Combined
---

<div class="sc-kicker">Real Systems</div>

# Real Systems Combine API Styles

<div class="sc-lead">An e-commerce path map — each style serves a different communication need.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="160" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="100" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Web / Mobile</text>
<text x="100" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Client</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M180 60 H250" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="250,55 262,60 250,65" fill="#f4c14a" />
<text x="215" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">REST / GraphQL</text>
<rect x="270" y="25" width="170" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="355" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">API Gateway</text>
<text x="355" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">external edge</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M440 55 H500" stroke="#a5b4fc" stroke-width="2" />
<path d="M440 70 H500" stroke="#a5b4fc" stroke-width="2" />
<path d="M440 85 H500" stroke="#a5b4fc" stroke-width="2" />
<text x="470" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">gRPC</text>
<rect x="510" y="10" width="120" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="570" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Order</text>
<rect x="510" y="65" width="120" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="570" y="93" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">User</text>
<rect x="510" y="120" width="120" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="570" y="148" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Payment</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="700" y="20" width="180" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="790" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Stripe</text>
<text x="790" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Webhook → Backend</text>
<path d="M700 70 C660 90, 660 130, 630 140" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4" />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="270" y="200" width="200" height="65" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="370" y="230" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Live Updates Server</text>
<text x="370" y="252" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">WebSocket → Client</text>
<path d="M270 220 H180" stroke="#5eead4" stroke-width="2.2" />
<polygon points="180,215 168,220 180,225" fill="#5eead4" />
<path d="M100 100 V200" stroke="#5eead4" stroke-width="1.6" stroke-dasharray="4 3" />
</g>
</svg>

<!--
<div dir="rtl">

یک فروشگاه آنلاین را دنبال کنیم. کلاینت وب یا موبایل از طریق ⁨API Gateway⁩ با ⁨REST⁩ یا ⁨GraphQL⁩ صحبت می‌کند. خودِ ⁨Gateway⁩ با سرویس‌های سفارش، کاربر و پرداخت از ⁨gRPC⁩ استفاده می‌کند. وقتی ⁨Stripe⁩ پرداخت را تأیید کرد، با ⁨Webhook⁩ به بک‌اند خبر می‌دهد. و برای به‌روزرسانی زنده روی کلاینت، سرور لایو از ⁨WebSocket⁩ استفاده می‌کند.

نکته‌ی اصلی: سبک‌های ⁨API⁩ مکمل هم‌اند؛ هر کدام یک مسیر ارتباطی جدا را پوشش می‌دهد. پس سؤال درست این نیست که «بهترین سبک کدام است؟» بلکه این است که برای این مسیر خاص کدام را انتخاب کنیم.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>

# Choose for the Communication Path

<div class="sc-lead">Match the style to the path — and know when to avoid it.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem; align-items: start">
<div>
<table class="sc-table" style="font-size: 0.9rem">
<tbody>
<tr><td style="width: 62%; color: #d5e0ee; font-weight: 600">Public resource API</td><td style="color: #99f6e4">REST</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Clients need varied data views</td><td style="color: #fde68a">GraphQL</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Internal service calls</td><td style="color: #c7d2fe">gRPC</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Two-way real-time interaction</td><td style="color: #bae6fd">WebSocket</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">One-way live browser updates</td><td style="color: #a7f3d0">SSE</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Another system reports an event</td><td style="color: #fda4af">Webhook</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Many services react independently</td><td style="color: #d8b4fe">Message-driven</td></tr>
</tbody>
</table>
</div>
<div>
<div class="sc-card sc-in" style="--d:.15s; padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.3)">
<div style="font-size: 0.88rem; color: #fda4af; line-height: 1.4">Avoid GraphQL if a few stable REST endpoints are sufficient</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.22s; padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.3)">
<div style="font-size: 0.88rem; color: #fda4af; line-height: 1.4">Avoid WebSockets if request–response is enough</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.29s; padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.3)">
<div style="font-size: 0.88rem; color: #fda4af; line-height: 1.4">Avoid SSE if the client must send frequent messages</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.36s; padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.3)">
<div style="font-size: 0.88rem; color: #fda4af; line-height: 1.4">Avoid webhooks if the caller needs an immediate result</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.43s; padding: 0.55rem 0.8rem; border-color: rgba(251,113,133,0.3)">
<div style="font-size: 0.88rem; color: #fda4af; line-height: 1.4">Avoid message-driven flow if the caller needs responses from every consumer</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

انتخاب را برای کل سیستم یک‌جا نکنید؛ برای هر مسیر ارتباطی جدا فکر کنید. ⁨API⁩ عمومیِ منبع‌محور معمولاً ⁨REST⁩ است. اگر کلاینت‌ها نماهای داده‌ای خیلی متفاوت می‌خواهند، ⁨GraphQL⁩. تماس داخلی سرویس‌ها اغلب ⁨gRPC⁩. تعامل زنده‌ی دوطرفه ⁨WebSocket⁩. به‌روزرسانی یک‌طرفه‌ی مرورگر ⁨SSE⁩. وقتی سیستم دیگری رویداد را گزارش می‌کند ⁨Webhook⁩. و وقتی چند سرویس باید مستقل واکنش بدهند، ⁨Message-driven API⁩.

شرط‌های «اجتناب» را هم جدی بگیرید: اگر چند ⁨Endpoint⁩ پایدار ⁨REST⁩ کافی است، سراغ ⁨GraphQL⁩ نروید. اگر ⁨Request–Response⁩ کافی است، ⁨WebSocket⁩ اضافه نکنید. اگر کلاینت باید زیاد پیام بفرستد، ⁨SSE⁩ کافی نیست. اگر فراخواننده نتیجه‌ی فوری می‌خواهد، ⁨Webhook⁩ ابزار درستی نیست. و اگر باید از هر مصرف‌کننده پاسخ بگیرید، جریان پیام‌محور مناسب نیست. بهترین انتخاب به نیاز همان مسیر بستگی دارد، نه به اعلام یک برنده‌ی همیشگی.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# The Main Idea: Match the Style to the Need

<div class="sc-lead">Real systems combine styles. Choose per communication path.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="10" y="20" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="95" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">REST</text>
<text x="95" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ resources</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="195" y="20" width="170" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="280" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">GraphQL</text>
<text x="280" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ client-selected fields</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="380" y="20" width="170" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="465" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">gRPC</text>
<text x="465" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ contracted ops</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="565" y="20" width="170" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="650" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">WebSocket</text>
<text x="650" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ bidirectional live</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="750" y="20" width="160" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="830" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Webhook</text>
<text x="830" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ event notification</text>
</g>
<g class="sc-in" style="--d:.45s">
<rect x="140" y="115" width="640" height="50" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="700">Which communication path are you designing?</text>
</g>
</svg>

<!--
<div dir="rtl">

جمع‌بندی کوتاه است. ⁨REST⁩ حول ⁨Resource⁩ سازمان می‌دهد؛ ساده و با پشتیبانی وسیع است، ولی ممکن است بیش‌ازحد یا کمتر از نیاز داده بیاورد. ⁨GraphQL⁩ به کلاینت اجازه می‌دهد فیلدها را انتخاب کند؛ انعطاف می‌آورد و هزینه‌ی عملیاتی خودش را دارد. ⁨gRPC⁩ عملیات قراردادی و کارآمد برای ارتباط داخلی است، با پیام باینری و نیاز به قرارداد مشترک. ⁨WebSocket⁩ اتصال زنده‌ی دوطرفه می‌سازد و پیچیدگی نگه‌داری اتصال را اضافه می‌کند. ⁨Webhook⁩ وقتی رویداد رخ داد خبر می‌دهد و به تأیید، ⁨Idempotency⁩ و پردازش سریع پاسخ نیاز دارد.

سیستم‌های واقعی این سبک‌ها را ترکیب می‌کنند. سؤال پایانی برای طراحی یا بازبینی سیستمتان این است: دقیقاً کدام مسیر ارتباطی را طراحی می‌کنید—و کدام سبک با نیاز همان مسیر جور درمی‌آید؟

</div>
-->
