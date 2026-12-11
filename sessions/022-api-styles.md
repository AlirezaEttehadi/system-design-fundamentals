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

سلام، خوش اومدید به جلسه‌ی بیست‌ودوم از System Design Foundations. جلسه‌ی قبل دیدیم API اصلاً چیه. حالا سؤال بعدی اینه: سیستم‌ها برای حرف زدن با هم، به یه سبک واحد بسنده نمی‌کنن.

گاهی باید یه پروفایل بگیرید. گاهی یه عملیات مشخص رو روی یه سرویس دیگه صدا بزنید. گاهی پیام زنده رد و بدل می‌شه. گاهی هم فقط باید بگید «یه رویداد اتفاق افتاد». هر کدوم از اینا الگوی ارتباطی خودش رو می‌خواد.

توی این ویدیو پنج تا سبک اصلی رو کنار هم می‌ذاریم: REST، GraphQL، RPC و gRPC، WebSocket، و Webhook. سؤال راهنما اینه: برای هر مسیر ارتباطی، کدوم سبک مناسب‌تره؟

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

بذارید از مثال‌های روزمره شروع کنیم. گاهی کلاینت فقط می‌خواد پروفایل کاربر رو بگیره. گاهی برای یه صفحه، شکل خاصی از داده لازمِ: اسم، عکس پروفایل، و چند تا سفارش اخیر. گاهی یه سرویس باید یه عملیات مشخص رو روی سرویس دیگه صدا بزنه. توی چت، پیام‌ها باید زنده و دوطرفه رد و بدل بشن. و وقتی پرداخت موفق می‌شه، سیستم پرداخت باید سیستم دیگه رو از اون رویداد خبر کنه، نه اینکه مدام بپرسه «شد یا نشد؟».

اینا نیازای متفاوتن، و برای همین سبک‌های API متفاوتی هم دارن. قبل از اینکه بریم سراغ هر سبک، ببینیم اصلاً یه API Style چه چیزی رو تعریف می‌کنه.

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
<ScArrow :x1="290" :y1="75" :x2="372" :y2="120" color="#2a3f5c" :width="1.6" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="630" y="40" width="250" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="755" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="700">How data is structured</text>
<ScArrow :x1="630" :y1="75" :x2="548" :y2="120" color="#2a3f5c" :width="1.6" />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="40" y="200" width="250" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="165" y="232" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">Request–response</text>
<text x="165" y="252" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">or ongoing stream?</text>
<ScArrow :x1="290" :y1="235" :x2="372" :y2="180" color="#2a3f5c" :width="1.6" />
</g>
<g class="sc-in" style="--d:.44s">
<rect x="630" y="200" width="250" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="755" y="242" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="700">Who initiates communication?</text>
<ScArrow :x1="630" :y1="235" :x2="548" :y2="180" color="#2a3f5c" :width="1.6" />
</g>
</svg>

<!--
<div dir="rtl">

API مشخص می‌کنه نرم‌افزارها چطور با هم حرف بزنن. ولی API Style الگوی همون ارتباط رو تعریف می‌کنه. برای مقایسه‌ی سبک‌ها، این چهار تا سؤال رو نگه دارید.

داده چطور درخواست می‌شه؟ ساختار جواب چطوره؟ ارتباط یه Request–Response ساده‌ست، یا یه جریان مداوم؟ و کی ارتباط رو شروع می‌کنه؟ کلاینت، سرور، یا هر دو؟

با همین لنز، اول می‌ریم سراغ REST. سبکی که API رو حول Resource سازمان می‌ده.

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
<ScArrow :x1="290" :y1="140" :x2="360" :y2="140" color="#5eead4" :width="2.4" flow />
<text x="330" y="124" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Resource → URL</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="390" y="70" width="230" height="140" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.7" />
<text x="505" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">User resource</text>
<text x="505" y="158" text-anchor="middle" fill="#5eead4" style="font-size: 22px" font-weight="800" font-family="var(--slidev-font-mono)">/users/123</text>
</g>
<g class="sc-in" style="--d:.45s">
<ScArrow :x1="640" :y1="140" :x2="700" :y2="140" color="#a5b4fc" :width="2.4" flow />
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

توی REST ذهنیت اصلی اینه: اول Resourceها رو ببینید. کاربرها، سفارش‌ها، محصول‌ها. نه یه مشت اکشن پراکنده. هر Resource به یه URL وصل می‌شه، و متد HTTP نوع عملیات رو می‌گه.

یه مثال ساده: `GET /users/123` یعنی «Resource کاربر با شناسه‌ی ۱۲۳ رو بخون». طراحی حول منبعه، نه حول اسم یه تابع. حالا ببینیم خودِ متدها چه معنایی با خودشون دارن.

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

دو تا واژه‌ی کلیدی رو دقیق نگه دارید. Safe یعنی درخواست حالت سرور رو عوض نمی‌کنه. Idempotent یعنی اگه همون درخواست رو تکرار کنید، اثر نهایی‌ش مثل یه بار فرستادنه.

GET خوندنه. هم Safe هست، هم Idempotent. POST برای ساختن یا شروع پردازشه. Safe نیست، و به‌صورت پیش‌فرض Idempotent هم نیست. PUT جایگزینی کامله و Idempotent هست. برای PATCH، Idempotent بودن به خودِ پَچ بستگی داره. DELETE هم Safe نیست، ولی Idempotent هست.

همین قرارداد معنایی یکی از دلیل‌هاییه که REST روی HTTP این‌قدر خوناست و ابزارهای زیادی روش سوار می‌شن. اسلاید بعد، بی‌حالت بودن و پشتیبانی گسترده‌ی REST رو می‌بینیم.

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
<ScArrow :x1="120" :y1="55" :x2="175" :y2="55" color="#5eead4" :width="2" flow />
<text x="150" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">+ token</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="195" y="20" width="90" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">LB</text>
<ScArrow :x1="285" :y1="40" :x2="320" :y2="40" color="#a5b4fc" :width="1.8" />
<ScArrow :points="[[285,45],[300,80],[300,110],[320,130]]" color="#a5b4fc" :width="1.8" flow />
<ScArrow :points="[[285,50],[300,100],[300,160],[320,190]]" color="#a5b4fc" :width="1.8" flow />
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

بی‌حالت بودن یعنی هر درخواست، اطلاعات لازم برای پردازش رو با خودش می‌اره. مثلاً Auth Token. سرور لازم نیست «جلسه‌ی قبلی این کلاینت» رو توی حافظه نگه داره. برای همین هر سرور پشت Load Balancer می‌تونه همون درخواست رو هندل کنه. این ویژگی مقیاس‌پذیری افقی رو ساده‌تر می‌کنه.

REST محبوب شد چون مدل ذهنی ساده‌ای داره، دیباگش راحته، ابزارهای زیادی ازش پشتیبانی می‌کنن، و اکوسیستم HTTP هم رایگان همراهشه. کدهای وضعیت، هدرهای Cache، اینا.

یه نکته‌ی مهم: REST سخت‌گیرانه، طبق تعریف Fielding، شامل HATEOAS هم می‌شه. یعنی لینک‌هایی که گام بعدی رو توی خودِ جواب می‌ارن. ولی خیلی از APIهایی که عملاً بهشون می‌گیم RESTful، این بخش رو کنار می‌ذارن و اغلب با OpenAPI مستند می‌شن. اسلاید بعد می‌رسیم به هزینه‌ی رایج REST: وقتی جواب با نیاز صفحه‌ی کلاینت جور درنمی‌اد.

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
<ScArrow :x1="210" :y1="165" :x2="250" :y2="165" color="#fb7185" :width="2" />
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

فرض کنید صفحه‌ی پروفایل. اگه یه Endpoint از نوع REST خیلی بیشتر از نیاز صفحه داده برگردونه، Over-fetching دارید. اگه برای ساختن همون صفحه چند تا درخواست جدا لازم باشه، کاربر، سفارش‌ها، و چیزای دیگه، Under-fetching دارید.

هر Round Trip اضافه یعنی تأخیر بیشتر. و روی شبکه‌ی موبایل این هزینه می‌تونه خیلی ملموس باشه. GraphQL دقیقاً برای همین مسئله طراحی شد: کلاینت شکل داده‌ای که لازم داره رو خودش بگه. البته هیچ سبکی بدون هزینه نیست. ولی اول ببینیم GraphQL چطور این مشکل رو حل می‌کنه.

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

همون صفحه‌ی پروفایل رو با GraphQL ببینید. به‌جای چند تا درخواست REST، کلاینت توی یه Query می‌گه: برای کاربر ۱۲۳، فقط name و profilePicture رو می‌خوام، و از سفارش‌ها فقط پنج تا مورد اخیر با id و total.

جواب هم دقیقاً همون شکلی رو دنبال می‌کنه که درخواست شده. کلاینت فیلدهای لازم رو انتخاب می‌کنه و این نما رو توی یه رفت‌وبرگشت می‌گیره. حالا بریم سراغ قابلیت‌ها و هزینه‌های GraphQL.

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

GraphQL یه Schema قوی داره. تایپ‌ها، فیلدها، و عملیات‌ها مشخصن. کلاینت می‌تونه ببینه چه داده‌هایی در دسترسه. برای خوندن از Query استفاده می‌کنیم، برای نوشتن از Mutation، و برای به‌روزرسانی زنده از Subscription.

انعطاف کلاینت هزینه هم داره. برای اینکه Queryهای خیلی عمیق سیستم رو قفل نکنن، معمولاً محدودیت عمق یا هزینه می‌ذارن. مشکل N+1 هم رایجه: یه Query برای کاربرها، بعد برای هر کاربر یه Query جدا برای سفارش. مثلاً ۱ به‌علاوه‌ی ۱۰۰ می‌شه ۱۰۱. برای کم کردنش اغلب از DataLoader و Batching استفاده می‌کنن. Cache کردن هم نسبت به Cache ساده‌ی روی URLهای REST سرراست‌تر نیست.

جمع‌بندی این بخش: GraphQL برای نیازای داده‌ای متنوع کلاینت و رابطه‌های پیچیده مناسبه. ولی اگه چند تا Endpoint پایدار REST کافی باشه، اغلب امن‌سازی، Cache، و کار روزمره ساده‌تر می‌مونه. سبک بعدی: فکر کردن به عملیات، نه منبع. یعنی RPC.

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
<ScArrow :x1="470" :y1="130" :x2="560" :y2="130" color="#a5b4fc" :width="2.2" flow />
<text x="625" y="136" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">remote execution</text>
<ScArrow :x1="690" :y1="130" :x2="780" :y2="130" color="#f4c14a" :width="2.2" flow />
<text x="625" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">→ result</text>
<text x="625" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">JSON-RPC: JSON over HTTP</text>
</g>
</svg>

<!--
<div dir="rtl">

RPC یعنی Remote Procedure Call. جوری با سرویس دور حرف می‌زنید که انگار یه تابع محلی رو صدا می‌زنید. اسم تابع، پارامترها، اجرا اون‌ور، و برگشت نتیجه.

فرق اصلی با REST اینه که اینجا ذهنیت عملیات‌محوره، نه منبع‌محور. سؤال از «کدوم Resource؟» می‌ره سمت «کدوم عملیات؟». RPC می‌تونه روی transportها و فرمت‌های serialization مختلف پیاده بشه. یه نمونه‌ی آشنا JSON-RPC هست: JSON روی HTTP. نسخه‌ی مدرن‌تر و قراردادی‌تر این ایده، gRPC هست.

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
<ScArrow :x1="460" :y1="110" :x2="380" :y2="145" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="460" :y1="110" :x2="540" :y2="145" color="#a5b4fc" :width="2" flow />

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

gRPC یه فریم‌ورک مدرن RPC هست. تعریف سرویس، معمولاً توی فایل `.proto`، مشخص می‌کنه چه عملیات‌هایی وجود داره، چه داده‌ای به‌عنوان درخواست می‌اد، و چه جوابی برمی‌گرده. مثلاً UserService با عملیات GetUser، از GetUserRequest به GetUserResponse.

از روی همین قرارداد، کد کلاینت و سرور تولید می‌شه. برای همین یه کلاینت Java می‌تونه با سرویسی به زبان Go یا Python حرف بزنه، چون هر دو طرف همون قرارداد رو اجرا می‌کنن. اسلاید بعد می‌بینیم چرا این مدل برای ارتباط داخلی سرویس‌ها کارآمدِ.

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

Protocol Buffers پیام‌ها رو به‌صورت باینری فشرده می‌فرسته. چون هر دو طرف اسم فیلدها رو از قرارداد می‌دونن، لازم نیست اون اسم‌ها توی هر پیام تکرار بشن. نتیجه‌ای که معمولاً می‌بینیم اینه: payload کوچیک‌تر و serialization سریع‌تر.

روی HTTP/2 چند تا درخواست می‌تونن هم‌زمان روی یه اتصال Multiplex بشن، و Streaming هم پشتیبانی می‌شه. Deadline هم به فراخواننده اجازه می‌ده مشخص کنه چقدر منتظر می‌مونه. اینا gRPC رو برای ارتباط داخلی بین سرویس‌ها جذاب می‌کنه. ولی هزینه‌هایی هم داره که اسلاید بعد می‌بینیم.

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
<ScArrow :x1="140" :y1="55" :x2="185" :y2="55" color="#f4c14a" :width="2" />
<rect x="185" y="20" width="140" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="255" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">API layer</text>
<text x="255" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">REST / GraphQL</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="255" :y1="100" :x2="255" :y2="130" color="#a5b4fc" :width="2" flow />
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

پیام باینری برای بازرسی دستی سخت‌تره. مرورگرها مستقیم با gRPC راحت کار نمی‌کنن و معمولاً به gRPC-Web و یه Proxy نیاز دارن. و هر دو طرف باید تعریف‌های Protobuf رو داشته باشن.

یه الگوی رایج، نه یه قانون همه‌جایی، اینه که بیرون سیستم REST یا GraphQL باشه و داخل سیستم سرویس‌ها با gRPC حرف بزنن. تا اینجا بیشتر درباره‌ی Request–Response حرف زدیم. حالا می‌ریم سراغ اتصال پایدار و دوطرفه: WebSocket.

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
<ScArrow :x1="210" :y1="75" :x2="340" :y2="75" color="#f4c14a" :width="2.2" flow />
<text x="275" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">HTTP Upgrade</text>
<ScArrow :x1="340" :y1="105" :x2="210" :y2="105" color="#34d399" :width="2.2" flow />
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

توی HTTP معمولی، کلاینت درخواست می‌فرسته، جواب می‌گیره، و اون تعامل تموم می‌شه. WebSocket این مدل رو عوض می‌کنه. اول یه درخواست Upgrade می‌ره و سرور با 101 Switching Protocols موافقت می‌کنه. بعد یه اتصال پایدار و دوطرفه باز می‌مونه.

از اون به بعد هر دو طرف می‌تونن هر وقت لازم شد پیام بفرستن. مثلاً ارسال پیام چت، پیام جدید از باب، یا «باب داره تایپ می‌کنه…». کاربردهای رایج همینان: چت، نوتیفیکیشن، بازی چندنفره، و داشبورد زنده. البته نگه داشتن این اتصال‌ها پیچیدگی عملیاتی داره.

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
<ScArrow :x1="160" :y1="55" :x2="240" :y2="55" color="#7dd3fc" :width="2" />
<ScArrow :x1="160" :y1="185" :x2="240" :y2="185" color="#7dd3fc" :width="2" />
<rect x="240" y="25" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="315" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Server A</text>
<text x="315" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Alice → Server A</text>
<rect x="240" y="150" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="315" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Server B</text>
<text x="315" y="203" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Bob → Server B</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="390" :y1="60" :x2="470" :y2="60" color="#fb7185" :width="2" />
<ScArrow :x1="390" :y1="185" :x2="470" :y2="185" color="#fb7185" :width="2" />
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

اتصال‌های طولانی‌عمر مسئولیت دارن. باید باز بمونن، قطع و وصل رو مدیریت کنید، و هر پیام رو به اتصال درست برسونید. وقتی آلیس به سرور A وصله و باب به سرور B، مسیریابی سخت‌تر می‌شه. برای همین اغلب یه لایه‌ی مشترک Pub/Sub مثل Redis می‌ذارن. Load Balancer هم باید از اتصال‌های طولانی‌عمر پشتیبانی کنه.

جمع‌بندی: WebSocket برای تعامل دوطرفه‌ی کم‌تأخیر خوبه. ولی اگه Request–Response معمولی کافی باشه، HTTP ساده‌تر می‌مونه. سبک بعدی برعکسِ پرس‌وجوی مداومه: وقتی رویداد رخ داد، خودِ فرستنده خبر می‌ده. Webhook.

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
<ScArrow :x1="260" :y1="115" :x2="360" :y2="115" color="#fb7185" :width="2.4" />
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

به‌جای اینکه مدام بپرسید «پرداخت انجام شد؟»، یه URL ثبت می‌کنید. وقتی رویداد رخ می‌ده، مثلاً پرداخت موفق، فرستنده خودش به همون آدرس درخواست می‌زنه. توی مثال Stripe، یه POST به `/webhooks/stripe` با رویداد `payment_intent.succeeded` می‌اد.

گیرنده رویداد رو بررسی می‌کنه و معمولاً با 200 OK جواب می‌ده. پردازش سنگین‌تر اغلب ناهمگامه. کاربردها از پرداخت و به‌روزرسانی‌های GitHub تا نوتیفیکیشن ایمیل، پایپ‌لاین‌های CI/CD و یکپارچه‌سازی‌ها گسترده است. ولی اینکه Webhook قابل اعتماد باشه و امن باشه، داستان جداییه.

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

توصیه‌ی عملی اینه: رویداد رو ذخیره کنید، سریع 200 OK برگردونید، و کار سنگین رو بسپارید به یه Background Job. اگه دیر جواب بدید، فرستنده ممکنه دوباره تلاش کنه.

همین Retryها می‌تونن تحویل تکراری بسازن. پس باید Idempotent باشید: شناسه‌ی رویداد رو نگه دارید و قبل از پردازش دوباره چک کنید. برای امنیت، فرستنده رو با امضا یا Shared Secret تأیید کنید. مثل هدر Stripe-Signature با HMAC. Timestamp هم کمک می‌کنه رویدادهای قدیمیِ بازپخش‌شده رو رد کنید.

علاوه بر این سبک‌های اصلی، چند تا الگوی دیگه هم توی سیستم‌های واقعی دیده می‌شه.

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

SSE یه جریان یک‌طرفه‌ست از سرور به مرورگر و با EventSource کار می‌کنه. برای نوتیفیکیشن، نمایش پیشرفت، یا استریم توکن‌های LLM اغلب از WebSocket ساده‌تره. ولی اگه کلاینت هم باید مرتب پیام بفرسته، WebSocket مناسب‌تر می‌مونه. SSE دوطرفه نیست.

توی APIهای پیام‌محور، تولیدکننده پیام رو به Kafka یا Pub/Sub می‌فرسته و مصرف‌کننده‌ها مستقل واکنش نشون می‌دن. این الگو وقتی خوبه که تولیدکننده نباید منتظر تک‌تک مصرف‌کننده‌ها بمونه. هزینه‌ش پیچیدگی دیباگ، ترتیب پیام‌ها، و تغییر Schema هست.

SOAP با XML و WSDL توی APIهای جدید کمتر دیده می‌شه، ولی هنوز توی بانکداری، بیمه، سلامت و دولت وجود داره. و اگه شریک یکپارچه‌سازی همون رو بخواد، همون رو استفاده می‌کنید. حالا ببینیم سیستم‌های واقعی چطور این سبک‌ها رو ترکیب می‌کنن.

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
<ScArrow :x1="180" :y1="60" :x2="250" :y2="60" color="#f4c14a" :width="2.2" flow />
<text x="215" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">REST / GraphQL</text>
<rect x="270" y="25" width="170" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="355" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">API Gateway</text>
<text x="355" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">external edge</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="440" :y1="55" :x2="500" :y2="55" color="#a5b4fc" :width="2" />
<ScArrow :x1="440" :y1="70" :x2="500" :y2="70" color="#a5b4fc" :width="2" />
<ScArrow :x1="440" :y1="85" :x2="500" :y2="85" color="#a5b4fc" :width="2" />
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
<ScArrow :points="[[700,70],[660,90],[660,130],[630,140]]" color="#fb7185" :width="2" dashed />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="270" y="200" width="200" height="65" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="370" y="230" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Live Updates Server</text>
<text x="370" y="252" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">WebSocket → Client</text>
<ScArrow :x1="270" :y1="220" :x2="180" :y2="220" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="100" :y1="100" :x2="100" :y2="200" color="#5eead4" :width="1.6" dashed />
</g>
</svg>

<!--
<div dir="rtl">

یه فروشگاه آنلاین رو دنبال کنیم. کلاینت وب یا موبایل از طریق API Gateway با REST یا GraphQL حرف می‌زنه. خودِ Gateway با سرویس‌های سفارش، کاربر و پرداخت از gRPC استفاده می‌کنه. وقتی Stripe پرداخت رو تأیید کرد، با Webhook به بک‌اند خبر می‌ده. و برای به‌روزرسانی زنده روی کلاینت، سرور لایو از WebSocket استفاده می‌کنه.

نکته‌ی اصلی: سبک‌های API مکمل هم‌ان. هر کدوم یه مسیر ارتباطی جدا رو پوشش می‌ده. پس سؤال درست این نیست که «بهترین سبک کدومه؟». سؤال اینه که برای این مسیر خاص کدوم رو انتخاب کنیم.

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

انتخاب رو برای کل سیستم یه‌جا نکنید. برای هر مسیر ارتباطی جدا فکر کنید. API عمومیِ منبع‌محور معمولاً REST هست. اگه کلاینت‌ها نماهای داده‌ای خیلی متفاوت می‌خوان، GraphQL. تماس داخلی سرویس‌ها اغلب gRPC. تعامل زنده‌ی دوطرفه WebSocket. به‌روزرسانی یک‌طرفه‌ی مرورگر SSE. وقتی سیستم دیگه‌ای رویداد رو گزارش می‌کنه، Webhook. و وقتی چند تا سرویس باید مستقل واکنش بدن، Message-driven API.

شرط‌های «اجتناب» رو هم جدی بگیرید. اگه چند تا Endpoint پایدار REST کافی باشه، سراغ GraphQL نرید. اگه Request–Response کافی باشه، WebSocket اضافه نکنید. اگه کلاینت باید زیاد پیام بفرسته، SSE کافی نیست. اگه فراخواننده نتیجه‌ی فوری می‌خواد، Webhook ابزار درستی نیست. و اگه باید از هر مصرف‌کننده جواب بگیرید، جریان پیام‌محور مناسب نیست. بهترین انتخاب به نیاز همون مسیر بستگی داره، نه به اعلام یه برنده‌ی همیشگی.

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

جمع‌بندی کوتاهه. REST حول Resource سازمان می‌ده. ساده است و پشتیبانی وسیع داره، ولی ممکنه بیشتر یا کمتر از نیاز داده بیاره. GraphQL به کلاینت اجازه می‌ده فیلدها رو انتخاب کنه. انعطاف می‌اره و هزینه‌ی عملیاتی خودش رو هم داره. gRPC عملیات قراردادی و کارآمد برای ارتباط داخلیه، با پیام باینری و نیاز به قرارداد مشترک. WebSocket اتصال زنده‌ی دوطرفه می‌سازه و پیچیدگی نگهداری اتصال رو هم اضافه می‌کنه. Webhook وقتی رویداد رخ داد خبر می‌ده و به تأیید، Idempotency، و پردازش سریع جواب نیاز داره.

سیستم‌های واقعی این سبک‌ها رو ترکیب می‌کنن. سؤال پایانی برای طراحی یا بازبینی سیستمتون اینه: دقیقاً کدوم مسیر ارتباطی رو دارید طراحی می‌کنید، و کدوم سبک با نیاز همون مسیر جور درمیاد؟

</div>
-->
