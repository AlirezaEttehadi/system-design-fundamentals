---
theme: default
title: What’s an API?
info: |
  What’s an API? — System Design Fundamentals, Session 21.
  A Persian-narrated educational video covering API contracts, the request/response
  cycle, HTTP request and response parts, endpoints, access categories, and what
  makes a good API in system design.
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
  ogTitle: What’s an API?
  ogDescription: How software systems communicate
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 21</div>
<h1 style="font-size: 3.4rem; line-height: 1.02">What’s an API?</h1>
<div class="mt-4 text-xl muted leading-snug">How software systems communicate</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Contract</span>
<span style="color: #d5e0ee">Shared rules for exchange</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Request</span>
<span style="color: #d5e0ee">What the client sends</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Response</span>
<span style="color: #d5e0ee">What the server returns</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="18" y="90" width="130" height="130" rx="18" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="app" :x="83" :y="140" :scale="0.78" label="Client" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.25s">
<path d="M158 130 H250" stroke="#5eead4" stroke-width="2.4" />
<polygon points="250,125 262,130 250,135" fill="#5eead4" />
<text x="205" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Request</text>
<path d="M262 180 H158" stroke="#a5b4fc" stroke-width="2.4" />
<polygon points="158,175 146,180 158,185" fill="#a5b4fc" />
<text x="210" y="206" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Response</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="278" y="90" width="170" height="130" rx="18" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="363" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size: 18px" font-weight="800">API</text>
<text x="363" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">contract boundary</text>
</g>
<g class="sc-in" style="--d:.55s">
<rect x="60" y="260" width="360" height="48" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="290" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Two systems · one agreed exchange</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌ویکم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو یک سؤال خیلی بنیادی است: ⁨API⁩ چیست؟

تقریباً هر سیستم نرم‌افزاری بزرگ از چند بخش ساخته می‌شود: اپلیکیشن کاربر، سرویس سفارش، سرویس پرداخت، سرویس پیشنهاد، و اجزای دیگر. این بخش‌ها باید با هم حرف بزنند؛ وگرنه سیستم یکپارچه‌ای نخواهیم داشت. ⁨API⁩ همان قرارداد و زبان مشترکی است که مشخص می‌کند این ارتباط چطور انجام شود.

در این ویدیو می‌بینیم قرارداد ⁨API⁩ دقیقاً چه چیزی را روشن می‌کند، یک ⁨Request⁩ و ⁨Response⁩ از چه بخش‌هایی ساخته می‌شود، ⁨Endpoint⁩ یعنی چه، و چرا این قرارداد در طراحی سیستم این‌قدر مهم است. برای ملموس شدن موضوع، از یک مثال آشنا شروع می‌کنیم: اپلیکیشن سفارش غذا.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Everyday Example</div>

# One App, Many APIs

<div class="sc-lead">A food delivery app talks to several APIs — without knowing how each system works inside.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="330" y="105" width="260" height="90" rx="18" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2.2" />
<text x="460" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 20px" font-weight="800">Food Delivery App</text>
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">client</text>
</g>

<g class="sc-in" style="--d:.2s">
<path d="M390 105 L220 70" stroke="#5eead4" stroke-width="2" />
<path d="M460 105 L460 55" stroke="#f4c14a" stroke-width="2" />
<path d="M530 105 L700 70" stroke="#a5b4fc" stroke-width="2" />
<path d="M460 195 L460 235" stroke="#fb7185" stroke-width="2" />
</g>

<g class="sc-in" style="--d:.32s">
<rect x="40" y="18" width="240" height="78" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="160" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Restaurants API</text>
<text x="160" y="72" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Fetch nearby restaurants</text>

<rect x="340" y="8" width="240" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Orders API</text>
<text x="460" y="58" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Place the order</text>

<rect x="640" y="18" width="240" height="78" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="760" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Payments API</text>
<text x="760" y="72" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Process the payment</text>

<rect x="340" y="235" width="240" height="58" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="260" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Tracking API</text>
<text x="460" y="280" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Track the delivery</text>
</g>
</svg>

<!--
<div dir="rtl">

یک اپلیکیشن سفارش غذا را تصور کنید. روی صفحه ممکن است همه‌چیز یکپارچه به نظر برسد، ولی پشت صحنه معمولاً چند ⁨API⁩ جدا درگیر هستند.

با ⁨Restaurants API⁩ رستوران‌های نزدیک را می‌گیرد، با ⁨Orders API⁩ سفارش را ثبت می‌کند، با ⁨Payments API⁩ پرداخت را انجام می‌دهد، و با ⁨Tracking API⁩ مسیر تحویل را دنبال می‌کند. هر کدام یک وظیفه‌ی مشخص دارند.

نکته‌ی کلیدی این است: اپلیکیشن لازم نیست بداند هر سیستم داخلش چطور کار می‌کند؛ دیتابیسش چیست، چه الگوریتمی دارد، یا چند سرویس دیگر پشت آن ایستاده‌اند. فقط کافی است بداند چطور با آن حرف بزند. همان «چطور حرف زدن» دقیقاً تعریف ⁨API⁩ است. حالا این ارتباط را به‌صورت یک قرارداد ببینیم.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">Definition</div>

# An API Is a Contract

<div class="sc-lead">Shared agreement: available operations · what to send · what to expect.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size: 1.15rem; color: #99f6e4">Available operations</div>
<div class="sc-card-sub" style="font-size: 0.95rem">What the client is allowed to ask for</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1.15rem; color: #fde68a">What to send</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Inputs the server expects</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 1.15rem; color: #c7d2fe">What to expect</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Response shape the client can rely on</div>
</div>
</div>

<div class="flex gap-4 mt-3 items-stretch">
<div class="sc-card sc-in" style="--d:.32s; flex: 1; padding: 0.9rem 1.05rem">
<div class="sc-chip teal" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Request</div>
<div class="sc-mono mt-2" style="font-size: 1.15rem; color: #99f6e4">GET /users/123</div>
</div>
<div class="flex items-center sc-in" style="--d:.38s; color: #93a6bd; font-weight: 700">→</div>
<div class="sc-card sc-in" style="--d:.44s; flex: 1.35; padding: 0.9rem 1.05rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Response</div>
<pre class="sc-mono mt-2" style="margin: 0; font-size: 1.05rem; line-height: 1.45; color: #c7d2fe">{ "id": 123, "name": "Alice" }</pre>
</div>
</div>

<!--
<div dir="rtl">

⁨API⁩ یک قرارداد مشترک بین کلاینت و سرور است. این قرارداد سه چیز را روشن می‌کند: چه عملیاتی در دسترس است، چه چیزی باید فرستاده شود، و چه پاسخی باید انتظار داشت.

مثال ساده را ببینید. کلاینت می‌گوید ⁨GET /users/123⁩؛ یعنی کاربر شماره‌ی ۱۲۳ را بیاور. پاسخ هم در قالب مشخصی برمی‌گردد، مثلاً ⁨{"id": 123, "name": "Alice"}⁩. کلاینت از قبل می‌داند شکل پاسخ چیست و چطور باید آن را بخواند.

مهم است که کلاینت لازم نیست بداند داده‌ی کاربر از دیتابیس آمده، از ⁨Cache⁩، یا از سرویس دیگری. تا وقتی قرارداد ثابت بماند، پیاده‌سازی داخلی می‌تواند عوض شود. این جداسازی، پایه‌ی ارتباط پایدار بین اجزای سیستم است. قدم بعد: نقش ⁨Client⁩ و ⁨Server⁩ را دقیق‌تر تعریف کنیم.

</div>
-->

---
layout: default
class: sc
section: Roles
---

<div class="sc-kicker">Participants</div>

# Clients and Servers

<div class="sc-lead">A <b>client</b> sends a request. A <b>server</b> receives it, does work, and returns a response.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="200" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="120" y="52" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Web App</text>
<rect x="20" y="84" width="200" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="120" y="116" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Mobile App</text>
<rect x="20" y="148" width="200" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="120" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Command-Line Tool</text>
<rect x="20" y="212" width="200" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="120" y="244" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Backend Service</text>
</g>

<g class="sc-in" style="--d:.22s">
<path d="M230 46 H360" stroke="#5eead4" stroke-width="2.2" />
<path d="M230 110 H360" stroke="#5eead4" stroke-width="2.2" />
<path d="M230 174 H360" stroke="#5eead4" stroke-width="2.2" />
<path d="M230 238 H360" stroke="#5eead4" stroke-width="2.2" />
<text x="295" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Request</text>
</g>

<g class="sc-in" style="--d:.36s">
<rect x="370" y="85" width="200" height="110" rx="18" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2.2" />
<text x="470" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size: 22px" font-weight="800">Server</text>
<text x="470" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">process &amp; reply</text>
</g>

<g class="sc-in" style="--d:.5s">
<path d="M570 140 H700" stroke="#f4c14a" stroke-width="2.4" />
<polygon points="700,135 712,140 700,145" fill="#f4c14a" />
<text x="640" y="126" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Response</text>
<rect x="720" y="95" width="180" height="90" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="810" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Result</text>
<text x="810" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">back to the client</text>
</g>
</svg>

<!--
<div dir="rtl">

در این تبادل دو نقش اصلی داریم. ⁨Client⁩ برنامه‌ای است که ⁨Request⁩ می‌فرستد. ⁨Server⁩ طرفی است که درخواست را می‌گیرد، کار لازم را انجام می‌دهد، و ⁨Response⁩ برمی‌گرداند.

کلاینت همیشه صفحه‌ی وب یا اپ موبایل نیست. می‌تواند ابزار خط فرمان باشد، یا حتی یک ⁨Backend Service⁩ دیگر که پشت صحنه سرویس دیگری را صدا می‌زند. پس ارتباط فقط کاربر با سرور نیست؛ خیلی وقت‌ها سرویس با سرویس است.

جهت‌ها را هم ساده نگه دارید: درخواست از کلاینت به سرور می‌رود، پاسخ از سرور به کلاینت برمی‌گردد. حالا که نقش‌ها روشن شد، داخل خودِ ⁨HTTP Request⁩ را باز می‌کنیم و می‌بینیم معمولاً از چه بخش‌هایی ساخته می‌شود.

</div>
-->

---
layout: default
class: sc
section: Request
---

<div class="sc-kicker">Request Map</div>

# The Five Parts of an HTTP Request

<div class="sc-lead">Core building blocks — <b>not every request uses every part</b>.</div>

<div class="flex flex-col gap-2.5 mt-2">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; display: flex; align-items: center; gap: 1rem">
<span class="sc-chip teal" style="min-width: 9.5rem; justify-content: center; font-size: 0.9rem">1 · HTTP method</span>
<span style="font-size: 1.15rem; color: #eaf0f8; font-weight: 600">The action the client wants</span>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; display: flex; align-items: center; gap: 1rem">
<span class="sc-chip gold" style="min-width: 9.5rem; justify-content: center; font-size: 0.9rem">2 · Endpoint</span>
<span style="font-size: 1.15rem; color: #eaf0f8; font-weight: 600">The resource or operation to reach</span>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; display: flex; align-items: center; gap: 1rem">
<span class="sc-chip" style="min-width: 9.5rem; justify-content: center; font-size: 0.9rem">3 · Headers</span>
<span style="font-size: 1.15rem; color: #eaf0f8; font-weight: 600">Extra information about the request</span>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; display: flex; align-items: center; gap: 1rem">
<span class="sc-chip good" style="min-width: 9.5rem; justify-content: center; font-size: 0.9rem">4 · Query parameters</span>
<span style="font-size: 1.15rem; color: #eaf0f8; font-weight: 600">Inputs added to the URL</span>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; display: flex; align-items: center; gap: 1rem">
<span class="sc-chip" style="min-width: 9.5rem; justify-content: center; font-size: 0.9rem; border-color: rgba(216,180,254,0.5)">5 · Request body</span>
<span style="font-size: 1.15rem; color: #eaf0f8; font-weight: 600">Data payload sent to the server</span>
</div>
</div>

<!--
<div dir="rtl">

قبل از این‌که جزئیات را یکی‌یکی ببینیم، یک نقشه‌ی کلی از ⁨HTTP Request⁩ داشته باشیم. پنج بخش رایج را می‌بینید: ⁨HTTP method⁩، ⁨Endpoint⁩، ⁨Headers⁩، ⁨Query parameters⁩، و ⁨Request body⁩.

این‌ها بلوک‌های اصلی‌اند، نه این‌که هر درخواست مجبور باشد همه‌ی پنج بخش را داشته باشد. بعضی درخواست‌ها بدنه ندارند؛ بعضی ⁨Query parameter⁩ ندارند. فقط باید بدانیم هر قطعه چه نقشی دارد تا وقتی یک درخواست واقعی می‌بینیم، ساختارش برای‌مان آشنا باشد.

از دو قطعه‌ی اول شروع می‌کنیم: ⁨Method⁩ و ⁨Endpoint⁩؛ یعنی عمل و هدف.

</div>
-->

---
layout: default
class: sc
section: Request
---

<div class="sc-kicker">Action + Target</div>

# Method + Endpoint: Action + Target

<div class="sc-lead">Together they form one request line: <span class="sc-mono" style="color: #99f6e4">POST /orders</span></div>

<div class="flex gap-4 mt-3 items-stretch">
<div class="sc-card sc-in" style="--d:.1s; flex: 1; padding: 1.1rem 1.2rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.8rem">HTTP method</div>
<div class="sc-mono mt-3" style="font-size: 2.4rem; color: #99f6e4; font-weight: 800">POST</div>
<div class="mt-3" style="font-size: 1.15rem; color: #d5e0ee; line-height: 1.35">Create something or perform an action</div>
</div>
<div class="flex items-center sc-in" style="--d:.2s; font-size: 2rem; color: #93a6bd; font-weight: 700">+</div>
<div class="sc-card sc-in" style="--d:.3s; flex: 1.15; padding: 1.1rem 1.2rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.8rem">Endpoint</div>
<div class="sc-mono mt-3" style="font-size: 2.4rem; color: #fde68a; font-weight: 800">/orders</div>
<div class="mt-3" style="font-size: 1.15rem; color: #d5e0ee; line-height: 1.35">Resource or operation</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.45s; padding: 0.85rem 1.2rem; text-align: center">
<span style="color: #93a6bd; font-size: 0.95rem; font-weight: 700; letter-spacing: 0.08em">REQUEST LINE</span>
<div class="sc-mono mt-1" style="font-size: 1.6rem; color: #eaf0f8">POST /orders</div>
</div>

<!--
<div dir="rtl">

⁨Method⁩ می‌گوید کلاینت چه کاری می‌خواهد انجام دهد؛ ⁨Endpoint⁩ می‌گوید روی چه منبع یا عملیاتی. با هم یک خط درخواست می‌سازند.

مثال سفارش غذا را ببینید: ⁨POST /orders⁩. اینجا ⁨POST⁩ یعنی چیزی بساز یا یک عمل را انجام بده، و ⁨/orders⁩ هدف را مشخص می‌کند—منبع سفارش‌ها. کلاینت نمی‌گوید «داخل دیتابیس فلان جدول را بنویس»؛ فقط می‌گوید روی ⁨/orders⁩ یک ⁨POST⁩ بزن.

پس ترکیب عمل و هدف، هسته‌ی درخواست است. در اسلاید بعد می‌بینیم ⁨Header⁩ها چه اطلاعات اضافه‌ای همراه همین درخواست می‌آورند.

</div>
-->

---
layout: default
class: sc
section: Request
---

<div class="sc-kicker">Metadata</div>

# Headers Carry Extra Information

<div class="sc-lead">Common examples — not an exhaustive list of every possible header.</div>

<div class="flex flex-col gap-3 mt-2">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.9rem 1.15rem; display: grid; grid-template-columns: 1.4fr 0.7fr; gap: 1rem; align-items: center">
<div>
<div class="sc-chip" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Authentication</div>
<pre class="sc-mono mt-2" style="margin: 0; font-size: 1.15rem; color: #99f6e4">Authorization: Bearer &lt;token&gt;</pre>
</div>
<div style="color: #93a6bd; font-size: 1.05rem; text-align: right">Who is calling?</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.9rem 1.15rem; display: grid; grid-template-columns: 1.4fr 0.7fr; gap: 1rem; align-items: center">
<div>
<div class="sc-chip gold" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Request format</div>
<pre class="sc-mono mt-2" style="margin: 0; font-size: 1.15rem; color: #fde68a">Content-Type: application/json</pre>
</div>
<div style="color: #93a6bd; font-size: 1.05rem; text-align: right">What am I sending?</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding: 0.9rem 1.15rem; display: grid; grid-template-columns: 1.4fr 0.7fr; gap: 1rem; align-items: center">
<div>
<div class="sc-chip teal" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Expected response format</div>
<pre class="sc-mono mt-2" style="margin: 0; font-size: 1.15rem; color: #c7d2fe">Accept: application/json</pre>
</div>
<div style="color: #93a6bd; font-size: 1.05rem; text-align: right">What should come back?</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Header⁩ها اطلاعات اضافه‌ی درخواست‌اند؛ جزئیاتی که به خودِ عمل و مسیر ضمیمه می‌شوند. سه مثال رایج را ببینید.

⁨Authorization: Bearer &lt;token&gt;⁩ برای احراز هویت است: کلاینت نشان می‌دهد چه کسی دارد درخواست می‌زند. ⁨Content-Type: application/json⁩ می‌گوید داده‌ای که می‌فرستم چه قالبی دارد. ⁨Accept: application/json⁩ می‌گوید چه قالب پاسخی را انتظار دارم.

این‌ها همه‌ی ⁨Header⁩های ممکن نیستند؛ فقط نمونه‌هایی‌اند که نقش «اطلاعات اضافه» را روشن می‌کنند. حالا دو راه دیگر برای فرستادن ورودی می‌ماند: ⁨Query parameters⁩ و ⁨Request body⁩.

</div>
-->

---
layout: default
class: sc
section: Request
---

<div class="sc-kicker">Inputs</div>

# Query Parameters and Request Body

<div class="sc-lead">Two common ways to send data with a request.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.1rem">
<div class="sc-chip teal" style="font-size: 0.78rem">Query parameters</div>
<div class="mt-3 sc-mono" style="font-size: 1.05rem; color: #eaf0f8; line-height: 1.5; word-break: break-all">
/products?<span style="color: #99f6e4">category=books</span>&amp;<span style="color: #fde68a">limit=20</span>
</div>
<div class="mt-3" style="font-size: 1.1rem; color: #d5e0ee">Query parameters narrow the input</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.78rem">Request body</div>
<pre class="sc-mono mt-3" style="margin: 0; font-size: 0.98rem; line-height: 1.45; color: #c7d2fe">{
  "restaurantId": 42,
  "items": [{ "itemId": 101, "quantity": 2 }]
}</pre>
<div class="mt-3" style="font-size: 1.05rem; color: #d5e0ee">POST, PUT, and PATCH often include a body</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Query parameters⁩ ورودی را به خودِ ⁨URL⁩ اضافه می‌کنند. در مثال ⁨/products?category=books&limit=20⁩، دسته‌ی کتاب‌ها و سقف بیست نتیجه مشخص شده‌اند؛ یعنی ورودی را باریک‌تر و دقیق‌تر کرده‌اند بدون این‌که بدنه‌ی جداگانه‌ای لازم باشد.

⁨Request body⁩ داده‌ای است که معمولاً همراه ⁨POST⁩، ⁨PUT⁩ و ⁨PATCH⁩ فرستاده می‌شود. در مثال سفارش غذا، بدنه‌ی ⁨JSON⁩ شامل ⁨restaurantId⁩ و لیست آیتم‌هاست—همان داده‌ای که سرور برای ساخت سفارش نیاز دارد.

پس تا اینجا می‌دانیم درخواست چه عملی می‌خواهد، کجا می‌رود، و داده را چطور حمل می‌کند. اسلاید بعد نشان می‌دهد یک مسیر واحد چطور با ⁨Method⁩های مختلف، عملیات‌های متفاوت می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Endpoints
---

<div class="sc-kicker">Endpoints</div>

# Same Path, Different Operations

<div class="sc-lead"><b>Path = resource</b> · <b>Method = requested action</b></div>

<div class="flex flex-col gap-2.5 mt-2">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 1.05rem; display: grid; grid-template-columns: 1.15fr 1fr; gap: 1rem; align-items: center; border-color: rgba(94,234,212,0.35)">
<div class="sc-mono" style="font-size: 1.2rem; color: #99f6e4">GET /users/123</div>
<div style="font-size: 1.1rem; color: #d5e0ee">Fetch user 123</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 1.05rem; display: grid; grid-template-columns: 1.15fr 1fr; gap: 1rem; align-items: center">
<div class="sc-mono" style="font-size: 1.2rem; color: #fde68a">POST /users</div>
<div style="font-size: 1.1rem; color: #d5e0ee">Create a user</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.75rem 1.05rem; display: grid; grid-template-columns: 1.15fr 1fr; gap: 1rem; align-items: center; border-color: rgba(94,234,212,0.35)">
<div class="sc-mono" style="font-size: 1.2rem; color: #a5b4fc">PATCH /users/123</div>
<div style="font-size: 1.1rem; color: #d5e0ee">Update part of user 123</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.75rem 1.05rem; display: grid; grid-template-columns: 1.15fr 1fr; gap: 1rem; align-items: center; border-color: rgba(94,234,212,0.35)">
<div class="sc-mono" style="font-size: 1.2rem; color: #fb7185">DELETE /users/123</div>
<div style="font-size: 1.1rem; color: #d5e0ee">Remove that user</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Endpoint⁩ یک ⁨URL⁩ است که کلاینت برای تعامل با یک منبع یا انجام یک عملیات صدا می‌زند. خیلی وقت‌ها مسیر، منبع را نشان می‌دهد و ⁨Method⁩ عمل درخواستی را جدا می‌کند.

سه ردیف با مسیر ⁨/users/123⁩ را ببینید: ⁨GET⁩ می‌خواند، ⁨PATCH⁩ بخشی را به‌روز می‌کند، ⁨DELETE⁩ حذف می‌کند. ⁨POST /users⁩ هم کاربر جدید می‌سازد. مسیر یکی است؛ عمل فرق می‌کند.

یک بک‌اند می‌تواند تعداد زیادی ⁨Endpoint⁩ داشته باشد؛ هر کدام یک قابلیت برای کلاینت‌ها. حالا طرف دیگر تبادل را ببینیم: ⁨API Response⁩ از چه بخش‌هایی ساخته می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Response
---

<div class="sc-kicker">Response Anatomy</div>

# Anatomy of an API Response

<div class="sc-lead">Status · headers · <b>optional</b> body.</div>

<div class="flex gap-4 mt-2 items-stretch">
<div class="sc-card sc-in" style="--d:.1s; flex: 1; padding: 1rem 1.1rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.78rem">Status code</div>
<div class="sc-mono mt-3" style="font-size: 1.7rem; color: #34d399; font-weight: 800">200 OK</div>
<div class="mt-2" style="color: #93a6bd; font-size: 1rem">Did it work?</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; flex: 1.15; padding: 1rem 1.1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.78rem">Headers</div>
<pre class="sc-mono mt-3" style="margin: 0; font-size: 1.05rem; color: #fde68a; line-height: 1.4">Content-Type: application/json</pre>
<div class="mt-2" style="color: #93a6bd; font-size: 1rem">Response metadata</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; flex: 1.25; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.78rem">Optional response body</div>
<pre class="sc-mono mt-3" style="margin: 0; font-size: 1.05rem; color: #c7d2fe; line-height: 1.4">{ "id": 123, "name": "Alice" }</pre>
<div class="mt-2" style="color: #93a6bd; font-size: 1rem">May be absent</div>
</div>
</div>

<div class="sc-chips mt-4 justify-center">
<span class="sc-chip" style="font-size: 0.95rem">A successful DELETE may return a status with no body</span>
</div>

<!--
<div dir="rtl">

پاسخ هم معمولاً سه بخش دارد: ⁨Status code⁩، ⁨Headers⁩، و بدنه‌ی پاسخ که اختیاری است.

در مثال موفق می‌بینید ⁨200 OK⁩، هدر ⁨Content-Type: application/json⁩، و بدنه‌ی ⁨{"id": 123, "name": "Alice"}⁩. کلاینت از ⁨Status code⁩ می‌فهمد نتیجه چه بوده، از هدرها متادیتای پاسخ را می‌گیرد، و اگر بدنه باشد محتوای اصلی را می‌خواند.

اما بدنه همیشه لازم نیست. مثلاً یک ⁨DELETE⁩ موفق ممکن است فقط با ⁨Status code⁩ جواب بدهد و بدنه نداشته باشد. پس وقتی می‌گوییم «پاسخ»، منظورمان فقط ⁨JSON⁩ نیست؛ اول از همه این است که چه اتفاقی افتاده. اسلاید بعد چند ⁨Status code⁩ رایج را دسته‌بندی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Response
---

<div class="sc-kicker">Outcomes</div>

# Status Codes: What Happened?

<div class="sc-lead">Read the range first — then the specific code.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.95rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.75rem">2xx: worked</div>
<div class="mt-3 flex flex-col gap-2.5">
<div>
<div class="sc-mono" style="color: #34d399; font-size: 1.05rem">200 OK</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Request succeeded</div>
</div>
<div>
<div class="sc-mono" style="color: #34d399; font-size: 1.05rem">201 Created</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Resource created</div>
</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.75rem">4xx: client request could not be accepted</div>
<div class="mt-3 flex flex-col gap-2.5">
<div>
<div class="sc-mono" style="color: #fde68a; font-size: 1.05rem">400 Bad Request</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Invalid request</div>
</div>
<div>
<div class="sc-mono" style="color: #fde68a; font-size: 1.05rem">401 Unauthorized</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Authentication required</div>
</div>
<div>
<div class="sc-mono" style="color: #fde68a; font-size: 1.05rem">404 Not Found</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Resource not found</div>
</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.85rem 0.95rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.75rem">5xx: server failed</div>
<div class="mt-3 flex flex-col gap-2.5">
<div>
<div class="sc-mono" style="color: #fda4af; font-size: 1.05rem">500 Internal Server Error</div>
<div style="color: #d5e0ee; font-size: 0.98rem">Server-side failure</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Status code⁩ می‌گوید چه شد. بازه‌ی ⁨2xx⁩ یعنی کار انجام شد؛ مثل ⁨200 OK⁩ برای موفقیت، و ⁨201 Created⁩ وقتی منبعی ساخته شده است.

بازه‌ی ⁨4xx⁩ یعنی درخواست کلاینت پذیرفته نشد: ⁨400 Bad Request⁩ برای درخواست نامعتبر، ⁨401 Unauthorized⁩ وقتی احراز هویت لازم است، و ⁨404 Not Found⁩ وقتی منبع پیدا نشد.

بازه‌ی ⁨5xx⁩ یعنی شکست سمت سرور؛ مثل ⁨500 Internal Server Error⁩. یک عادت خوب این است که اول بازه را بخوانید، بعد کد مشخص را. حالا ببینیم چرا خودِ ⁨API⁩ پیچیدگی داخلی سیستم را از کلاینت پنهان می‌کند.

</div>
-->

---
layout: default
class: sc
section: Design
---

<div class="sc-kicker">Decoupling</div>

# The API Hides Internal Complexity

<div class="sc-lead">One call. Many possible internals. <b>Stable contract, flexible internals.</b></div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="90" width="180" height="95" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="110" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800">Client</text>
<text x="110" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">sees only the contract</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M200 137 H290" stroke="#5eead4" stroke-width="2.4" />
<polygon points="290,132 302,137 290,142" fill="#5eead4" />
<text x="245" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">GET /recommendations</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="310" y="30" width="580" height="215" rx="18" fill="rgba(16,27,43,0.55)" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="600" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1.2">BEHIND THE API BOUNDARY</text>
<rect x="340" y="80" width="130" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="405" y="122" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Cache</text>
<rect x="490" y="80" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="555" y="122" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Database</text>
<rect x="640" y="80" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="715" y="122" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Another Service</text>
<rect x="490" y="170" width="200" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="590" y="204" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">ML Model</text>
</g>
</svg>

<!--
<div dir="rtl">

کلاینت فقط ⁨GET /recommendations⁩ را صدا می‌زند. پشت مرز ⁨API⁩ ممکن است پاسخ از ⁨Cache⁩ بیاید، از دیتابیس، از سرویس دیگر، یا حتی از یک ⁨ML Model⁩. این مسیرها صرفاً نمونه‌اند؛ یعنی هر درخواست لزوماً از همه‌ی آن‌ها رد نمی‌شود.

مزیت بزرگ این است: تیم‌ها می‌توانند پیاده‌سازی داخلی را عوض کنند، ولی قرارداد ⁨API⁩ را ثابت نگه دارند. وابستگی بین اجزا کم می‌شود و بخش‌های سیستم می‌توانند مستقل‌تر رشد کنند. قرارداد پایدار، داخلِ منعطف. سؤال بعدی: اصلاً چه کسانی اجازه‌ی استفاده از یک ⁨API⁩ را دارند؟

</div>
-->

---
layout: default
class: sc
section: Access
---

<div class="sc-kicker">Access Model</div>

# Who Can Use the API?

<div class="sc-lead">Main difference: <b>who is allowed to access it</b>.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.05rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.78rem">Public API</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">External developers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.98rem; line-height: 1.4">Open beyond the organization — needs clear docs and controls</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 1rem 1.05rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.78rem">Private / Internal API</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">Used inside an organization</div>
<div class="sc-card-sub mt-2" style="font-size: 0.98rem; line-height: 1.4">Still needs ownership, timeouts, and stable shapes</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding: 1rem 1.05rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.78rem">Partner API</div>
<div class="sc-card-title mt-3" style="font-size: 1.25rem">Selected external companies</div>
<div class="sc-card-sub mt-2" style="font-size: 0.98rem; line-height: 1.4">Shared with chosen partners, not everyone</div>
</div>
</div>

<!--
<div dir="rtl">

سه دسته‌ی دسترسی را از هم جدا کنیم. تفاوت اصلی‌شان این است که چه کسی اجازه‌ی دسترسی دارد.

⁨Public API⁩ برای توسعه‌دهندگان بیرونی است؛ پس به مستندات روشن، احراز هویت، محدودیت نرخ درخواست، و برنامه‌ریزی دقیق برای تغییر رفتار نیاز دارد. وقتی دیگران به قرارداد شما وابسته‌اند، تغییر ناگهانی هزینه‌ی زیادی دارد.

⁨Private / Internal API⁩ داخل سازمان استفاده می‌شود. «داخلی» به‌معنی غیررسمی نیست: هنوز باید مالک مشخص، ⁨Timeout⁩، شکل پایدار ⁨Request/Response⁩، و رفتار شکست واضح داشته باشد. سیستم‌های بزرگ اغلب ⁨API⁩های داخلی زیادی دارند، چون سرویس‌ها پشت صحنه با هم حرف می‌زنند.

⁨Partner API⁩ هم برای شرکت‌های بیرونیِ منتخب است، نه برای همه. حالا ببینیم جدای از دسترسی، یک ⁨API⁩ خوب چه ویژگی‌هایی دارد.

</div>
-->

---
layout: default
class: sc
section: Quality
---

<div class="sc-kicker">Quality</div>

# What Makes a Good API?

<div class="sc-lead">Consistency · clarity · safe evolution.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.78rem">Consistency</div>
<div class="sc-card-title mt-3" style="font-size: 1.2rem">Consistent naming and structure</div>
<div class="mt-3" style="color: #d5e0ee; font-size: 1.05rem">Easy to understand</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 1rem 1.1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.78rem">Clarity</div>
<div class="sc-card-title mt-3" style="font-size: 1.2rem">Clear errors</div>
<div class="mt-3" style="color: #d5e0ee; font-size: 1.05rem">Difficult to misuse</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.78rem">Safe evolution</div>
<div class="sc-card-title mt-3" style="font-size: 1.2rem">Careful, backward-compatible changes</div>
<div class="mt-3" style="color: #d5e0ee; font-size: 1.05rem">Predictable</div>
</div>
</div>

<!--
<div dir="rtl">

یک ⁨API⁩ فقط وقتی «کار می‌کند» کافی نیست. سه اصل را کنار هم ببینید: یکدستی، وضوح، و تکامل ایمن.

توسعه‌دهندگان وقتی نام‌گذاری و ساختارش یکدست باشد سریع‌تر یاد می‌گیرند؛ وقتی خطاها واضح باشد می‌فهمند چه چیزی اشتباه بوده؛ و وقتی تغییرات با دقت و سازگار با گذشته انجام شود، می‌توانند با خیال راحت به قرارداد تکیه کنند.

هدف این است که ⁨API⁩ قابل‌فهم، قابل‌پیش‌بینی، و سخت برای سوءاستفاده باشد. کلاینت به یک قرارداد شفاف و قابل‌اعتماد نیاز دارد—نه فقط به این‌که یک درخواست گاهی جواب درست بدهد. در اسلاید آخر، ایده‌ی مرکزی این درس را جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# The Core Idea

<div class="sc-lead">APIs are communication contracts that separate clients from implementation.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="250" height="85" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="145" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="800">Client sends a request</text>
<text x="145" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">method · endpoint · data</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="270" :y1="72" :x2="320" :y2="72" color="#a5b4fc" :width="2.2" flow />
<rect x="330" y="30" width="260" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">API contract defines</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">the exchange</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="590" :y1="72" :x2="640" :y2="72" color="#a5b4fc" :width="2.2" flow />
<rect x="650" y="30" width="250" height="85" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="775" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Server processes</text>
<text x="775" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">and responds</text>
</g>
</svg>

<div class="sc-card sc-in mt-2" style="--d:.4s; padding: 0.85rem 1.15rem; text-align: center">
<div style="font-size: 1.2rem; color: #eaf0f8; font-weight: 700">The contract separates clients from implementation</div>
<div class="mt-2" style="font-size: 1.05rem; color: #fde68a">What would you want an API contract to make explicit?</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip teal" style="font-size: 0.95rem">Next: Types of APIs</span>
</div>

<!--
<div dir="rtl">

جمع‌بندی این درس کوتاه است و مفهوم تازه‌ای اضافه نمی‌کند. ⁨API⁩ قرارداد ارتباط است. کلاینت ⁨Request⁩ می‌فرستد؛ سرور پردازش می‌کند و ⁨Response⁩ می‌دهد؛ و خودِ قرارداد شکل این تبادل را تعریف می‌کند.

درخواست و پاسخ بخش‌های آشنایی دارند؛ ⁨Endpoint⁩ هدف را با عمل ترکیب می‌کند؛ و قرارداد، پیاده‌سازی داخلی را از کلاینت جدا نگه می‌دارد تا اجزای سیستم مستقل‌تر تکامل پیدا کنند.

سؤال پایانی برای فکر کردن: اگر خودتان یک ⁨API Contract⁩ طراحی کنید، دوست دارید چه چیزهایی را صریح و روشن کند؟ در جلسه‌ی بعد سراغ ⁨Types of APIs⁩ می‌رویم.

</div>
-->
