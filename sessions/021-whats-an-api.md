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
<ScArrow :x1="158" :y1="130" :x2="250" :y2="130" color="#5eead4" :width="2.4" flow />
<text x="205" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Request</text>
<ScArrow :x1="262" :y1="180" :x2="158" :y2="180" color="#a5b4fc" :width="2.4" flow />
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

سلام، خوش اومدید به جلسه‌ی بیست‌ویکم ⁨System Design Foundations⁩. موضوع این ویدیو یه سؤال خیلی پایه‌ایه. ⁨API⁩ چیه؟

تقریباً هر سیستم نرم‌افزاری بزرگ از چند بخش ساخته می‌شه. اپلیکیشن کاربر، سرویس سفارش، سرویس پرداخت، سرویس پیشنهاد، و اجزای دیگه. این بخش‌ها باید با هم حرف بزنن. وگرنه سیستم یکپارچه‌ای نخواهیم داشت. ⁨API⁩ همون قرارداد و زبان مشترکی‌ـه که مشخص می‌کنه این ارتباط چطور انجام بشه.

توی این ویدیو می‌بینیم قرارداد ⁨API⁩ دقیقاً چی رو روشن می‌کنه، یه ⁨Request⁩ و ⁨Response⁩ از چه بخش‌هایی ساخته می‌شه، ⁨Endpoint⁩ یعنی چی، و چرا این قرارداد توی طراحی سیستم این‌قدر مهمه. برای این‌که موضوع ملموس بشه، از یه مثال آشنا شروع می‌کنیم. اپلیکیشن سفارش غذا.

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
<ScArrow :x1="390" :y1="105" :x2="220" :y2="70" color="#5eead4" :width="2" flow />
<ScArrow :x1="460" :y1="105" :x2="460" :y2="55" color="#f4c14a" :width="2" flow />
<ScArrow :x1="530" :y1="105" :x2="700" :y2="70" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="460" :y1="195" :x2="460" :y2="235" color="#fb7185" :width="2" />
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

یه اپلیکیشن سفارش غذا رو فرض کنید. روی صفحه ممکنه همه‌چیز یکپارچه به نظر برسه، ولی پشت صحنه معمولاً چند ⁨API⁩ جدا درگیرن.

با ⁨Restaurants API⁩ رستوران‌های نزدیک رو می‌گیره، با ⁨Orders API⁩ سفارش رو ثبت می‌کنه، با ⁨Payments API⁩ پرداخت رو انجام می‌ده، و با ⁨Tracking API⁩ مسیر تحویل رو دنبال می‌کنه. هر کدوم یه وظیفه‌ی مشخص دارن.

نکته‌ی کلیدی اینه. اپلیکیشن لازم نیست بدونه هر سیستم داخلش چطور کار می‌کنه. دیتابیسش چیه، چه الگوریتمی داره، یا چند سرویس دیگه پشتش ایستادن. فقط کافیه بدونه چطور باهاش حرف بزنه. همون «چطور حرف زدن» دقیقاً تعریف ⁨API⁩ ـه. حالا این ارتباط رو به‌صورت یه قرارداد ببینیم.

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

⁨API⁩ یه قرارداد مشترک بین کلاینت و سرور ـه. این قرارداد سه چیز رو روشن می‌کنه. چه عملیاتی در دسترس ـه، چه چیزی باید فرستاده بشه، و چه پاسخی باید انتظار داشت.

مثال ساده رو ببینید. کلاینت می‌گه ⁨GET /users/123⁩. یعنی کاربر شماره‌ی ۱۲۳ رو بیارید. پاسخ هم توی قالب مشخصی برمی‌گرده، مثلاً `{"id": 123, "name": "Alice"}`. کلاینت از قبل می‌دونه شکل پاسخ چیه و چطور باید اون رو بخونه.

مهمه که کلاینت لازم نیست بدونه داده‌ی کاربر از دیتابیس اومده، از ⁨Cache⁩، یا از سرویس دیگه. تا وقتی قرارداد ثابت بمونه، پیاده‌سازی داخلی می‌تونه عوض بشه. این جداسازی، پایه‌ی ارتباط پایدار بین اجزای سیستم ـه. قدم بعد اینه که نقش ⁨Client⁩ و ⁨Server⁩ رو دقیق‌تر تعریف کنیم.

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
<ScArrow :x1="230" :y1="46" :x2="360" :y2="46" color="#5eead4" :width="2.2" />
<ScArrow :x1="230" :y1="110" :x2="360" :y2="110" color="#5eead4" :width="2.2" />
<ScArrow :x1="230" :y1="174" :x2="360" :y2="174" color="#5eead4" :width="2.2" />
<ScArrow :x1="230" :y1="238" :x2="360" :y2="238" color="#5eead4" :width="2.2" />
<text x="295" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Request</text>
</g>

<g class="sc-in" style="--d:.36s">
<rect x="370" y="85" width="200" height="110" rx="18" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2.2" />
<text x="470" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size: 22px" font-weight="800">Server</text>
<text x="470" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">process &amp; reply</text>
</g>

<g class="sc-in" style="--d:.5s">
<ScArrow :x1="570" :y1="140" :x2="700" :y2="140" color="#f4c14a" :width="2.4" flow />
<text x="640" y="126" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Response</text>
<rect x="720" y="95" width="180" height="90" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="810" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Result</text>
<text x="810" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">back to the client</text>
</g>
</svg>

<!--
<div dir="rtl">

توی این تبادل دو تا نقش اصلی داریم. ⁨Client⁩ برنامه‌ایه که ⁨Request⁩ می‌فرسته. ⁨Server⁩ طرفی‌ـه که درخواست رو می‌گیره، کار لازم رو انجام می‌ده، و ⁨Response⁩ برمی‌گردونه.

کلاینت همیشه صفحه‌ی وب یا اپ موبایل نیست. می‌تونه ابزار خط فرمان باشه، یا حتی یه ⁨Backend Service⁩ دیگه که پشت صحنه سرویس دیگه‌ای رو صدا می‌زنه. پس ارتباط فقط کاربر با سرور نیست. خیلی وقت‌ها سرویس با سرویس ـه.

جهت‌ها رو هم ساده نگه دارید. درخواست از کلاینت به سرور می‌ره، پاسخ از سرور به کلاینت برمی‌گرده. حالا که نقش‌ها روشن شد، داخل خودِ ⁨HTTP Request⁩ رو باز می‌کنیم و می‌بینیم معمولاً از چه بخش‌هایی ساخته می‌شه.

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

قبل از این‌که جزئیات رو یکی‌یکی ببینیم، یه نقشه‌ی کلی از ⁨HTTP Request⁩ داشته باشیم. پنج بخش رایج رو می‌بینید. ⁨HTTP method⁩، ⁨Endpoint⁩، ⁨Headers⁩، ⁨Query parameters⁩، و ⁨Request body⁩.

اینا بلوک‌های اصلی‌ان. هر درخواست مجبور نیست هر پنج بخش رو داشته باشه. بعضی درخواست‌ها بدنه ندارن. بعضی ⁨Query parameter⁩ ندارن. فقط باید بدونیم هر قطعه چه نقشی داره تا وقتی یه درخواست واقعی می‌بینیم، ساختارش برامون آشنا باشه.

از دو قطعه‌ی اول شروع می‌کنیم. ⁨Method⁩ و ⁨Endpoint⁩. یعنی عمل و هدف.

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

⁨Method⁩ می‌گه کلاینت چه کاری می‌خواد انجام بده. ⁨Endpoint⁩ می‌گه روی چه منبع یا عملیاتی. با هم یه خط درخواست می‌سازن.

مثال سفارش غذا رو ببینید. ⁨POST /orders⁩. این‌جا ⁨POST⁩ یعنی چیزی بسازید یا یه عمل رو انجام بدید، و ⁨/orders⁩ هدف رو مشخص می‌کنه. منبع سفارش‌ها. کلاینت نمی‌گه «داخل دیتابیس فلان جدول رو بنویس». فقط می‌گه روی ⁨/orders⁩ یه ⁨POST⁩ بزن.

پس ترکیب عمل و هدف، هسته‌ی درخواست ـه. اسلاید بعد می‌بینیم ⁨Header⁩ ها چه اطلاعات اضافه‌ای همراه همین درخواست می‌آرن.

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

⁨Header⁩ ها اطلاعات اضافه‌ی درخواست‌ان. جزئیاتی که به خودِ عمل و مسیر ضمیمه می‌شن. سه تا مثال رایج رو ببینید.

⁨Authorization: Bearer &lt;token&gt;⁩ برای احراز هویته. کلاینت نشون می‌ده کی داره درخواست می‌زنه. ⁨Content-Type: application/json⁩ می‌گه داده‌ای که می‌فرستم چه قالبی داره. ⁨Accept: application/json⁩ می‌گه چه قالب پاسخی رو انتظار دارم.

اینا همه‌ی ⁨Header⁩ های ممکن نیستن. فقط نمونه‌هایی‌ان که نقش «اطلاعات اضافه» رو روشن می‌کنن. حالا دو راه دیگه برای فرستادن ورودی می‌مونه. ⁨Query parameters⁩ و ⁨Request body⁩.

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

⁨Query parameters⁩ ورودی رو به خودِ ⁨URL⁩ اضافه می‌کنن. توی مثال ⁨/products?category=books&limit=20⁩، دسته‌ی کتاب‌ها و سقف بیست نتیجه مشخص شدن. یعنی ورودی رو باریک‌تر و دقیق‌تر کردن، بدون این‌که بدنه‌ی جداگانه‌ای لازم باشه.

⁨Request body⁩ داده‌ایه که معمولاً همراه ⁨POST⁩، ⁨PUT⁩ و ⁨PATCH⁩ فرستاده می‌شه. توی مثال سفارش غذا، بدنه‌ی ⁨JSON⁩ شامل ⁨restaurantId⁩ و لیست آیتم‌هاست. همون داده‌ای که سرور برای ساخت سفارش نیاز داره.

پس تا این‌جا می‌دونیم درخواست چه عملی می‌خواد، کجا می‌ره، و داده رو چطور حمل می‌کنه. اسلاید بعد نشون می‌ده یه مسیر واحد چطور با ⁨Method⁩ های مختلف، عملیات‌های متفاوت می‌سازه.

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

⁨Endpoint⁩ یه ⁨URL⁩ ـه که کلاینت برای تعامل با یه منبع یا انجام یه عملیات صدا می‌زنه. خیلی وقت‌ها مسیر، منبع رو نشون می‌ده و ⁨Method⁩ عمل درخواستی رو جدا می‌کنه.

سه ردیف با مسیر ⁨/users/123⁩ رو ببینید. ⁨GET⁩ می‌خونه، ⁨PATCH⁩ بخشی رو به‌روز می‌کنه، ⁨DELETE⁩ حذف می‌کنه. ⁨POST /users⁩ هم کاربر جدید می‌سازه. مسیر یکیه. عمل فرق می‌کنه.

یه بک‌اند می‌تونه تعداد زیادی ⁨Endpoint⁩ داشته باشه. هر کدوم یه قابلیت برای کلاینت‌ها. حالا طرف دیگه‌ی تبادل رو ببینیم. ⁨API Response⁩ از چه بخش‌هایی ساخته می‌شه؟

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

پاسخ هم معمولاً سه بخش داره. ⁨Status code⁩، ⁨Headers⁩، و بدنه‌ی پاسخ که اختیاری‌ـه.

توی مثال موفق می‌بینید ⁨200 OK⁩، هدر ⁨Content-Type: application/json⁩، و بدنه‌ی `{"id": 123, "name": "Alice"}`. کلاینت از ⁨Status code⁩ می‌فهمه نتیجه چی بوده، از هدرها متادیتای پاسخ رو می‌گیره، و اگه بدنه باشه محتوای اصلی رو می‌خونه.

ولی بدنه همیشه لازم نیست. مثلاً یه ⁨DELETE⁩ موفق ممکنه فقط با ⁨Status code⁩ جواب بده و بدنه نداشته باشه. پس وقتی می‌گیم «پاسخ»، منظورمون فقط ⁨JSON⁩ نیست. اول از همه اینه که چه اتفاقی افتاده. اسلاید بعد چند ⁨Status code⁩ رایج رو دسته‌بندی می‌کنه.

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

⁨Status code⁩ می‌گه چه شد. بازه‌ی ⁨2xx⁩ یعنی کار انجام شد. مثل ⁨200 OK⁩ برای موفقیت، و ⁨201 Created⁩ وقتی منبعی ساخته شده.

بازه‌ی ⁨4xx⁩ یعنی درخواست کلاینت پذیرفته نشد. ⁨400 Bad Request⁩ برای درخواست نامعتبر، ⁨401 Unauthorized⁩ وقتی احراز هویت لازم ـه، و ⁨404 Not Found⁩ وقتی منبع پیدا نشد.

بازه‌ی ⁨5xx⁩ یعنی شکست سمت سرور. مثل ⁨500 Internal Server Error⁩. یه عادت خوب اینه که اول بازه رو بخونید، بعد کد مشخص رو. حالا ببینیم چرا خودِ ⁨API⁩ پیچیدگی داخلی سیستم رو از کلاینت پنهان می‌کنه.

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
<ScArrow :x1="200" :y1="137" :x2="290" :y2="137" color="#5eead4" :width="2.4" flow />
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

کلاینت فقط ⁨GET /recommendations⁩ رو صدا می‌زنه. پشت مرز ⁨API⁩ ممکنه پاسخ از ⁨Cache⁩ بیاد، از دیتابیس، از سرویس دیگه، یا حتی از یه ⁨ML Model⁩. این مسیرها صرفاً نمونه‌ان. یعنی هر درخواست لزوماً از همه‌شون رد نمی‌شه.

مزیت بزرگ اینه. تیم‌ها می‌تونن پیاده‌سازی داخلی رو عوض کنن، ولی قرارداد ⁨API⁩ رو ثابت نگه دارن. وابستگی بین اجزا کم می‌شه و بخش‌های سیستم می‌تونن مستقل‌تر رشد کنن. قرارداد پایدار، داخلِ منعطف. سؤال بعدی. اصلاً کیا اجازه‌ی استفاده از یه ⁨API⁩ رو دارن؟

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

سه دسته‌ی دسترسی رو از هم جدا کنیم. فرق اصلی‌شون اینه که کی اجازه‌ی دسترسی داره.

⁨Public API⁩ برای توسعه‌دهنده‌های بیرونیه. پس به مستندات روشن، احراز هویت، محدودیت نرخ درخواست، و برنامه‌ریزی دقیق برای تغییر رفتار نیاز داره. وقتی بقیه به قرارداد شما وابسته‌ان، تغییر ناگهانی هزینه‌ی زیادی داره.

⁨Private / Internal API⁩ داخل سازمان استفاده می‌شه. «داخلی» یعنی غیررسمی نیست. هنوز باید مالک مشخص، ⁨Timeout⁩، شکل پایدار ⁨Request/Response⁩، و رفتار شکست واضح داشته باشه. سیستم‌های بزرگ اغلب ⁨API⁩ های داخلی زیادی دارن، چون سرویس‌ها پشت صحنه با هم حرف می‌زنن.

⁨Partner API⁩ هم برای شرکت‌های بیرونیِ منتخب ـه، برای همه نیست. حالا ببینیم جدای از دسترسی، یه ⁨API⁩ خوب چه ویژگی‌هایی داره.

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

یه ⁨API⁩ فقط وقتی «کار می‌کنه» کافی نیست. سه تا اصل رو کنار هم ببینید. یکدستی، وضوح، و تکامل ایمن.

توسعه‌دهنده‌ها وقتی نام‌گذاری و ساختارش یکدست باشه سریع‌تر یاد می‌گیرن. وقتی خطاها واضح باشه می‌فهمن چی اشتباه بوده. و وقتی تغییرات با دقت و سازگار با گذشته انجام بشه، می‌تونن با خیال راحت به قرارداد تکیه کنن.

هدف اینه که ⁨API⁩ قابل‌فهم، قابل‌پیش‌بینی، و سخت برای سوءاستفاده باشه. کلاینت به یه قرارداد روشن و قابل‌اعتماد نیاز داره. این‌که یه درخواست گاهی جواب درست بده، به‌تنهایی کافی نیست. توی اسلاید آخر، ایده‌ی مرکزی این درس رو جمع می‌کنیم.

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

جمع‌بندی این درس کوتاهه و مفهوم تازه‌ای اضافه نمی‌کنه. ⁨API⁩ قرارداد ارتباط ـه. کلاینت ⁨Request⁩ می‌فرسته. سرور پردازش می‌کنه و ⁨Response⁩ می‌ده. و خودِ قرارداد شکل این تبادل رو تعریف می‌کنه.

درخواست و پاسخ بخش‌های آشنایی دارن. ⁨Endpoint⁩ هدف رو با عمل ترکیب می‌کنه. و قرارداد، پیاده‌سازی داخلی رو از کلاینت جدا نگه می‌داره تا اجزای سیستم مستقل‌تر تکامل پیدا کنن.

سؤال پایانی برای فکر کردن. اگه خودتون یه ⁨API Contract⁩ طراحی کنید، دوست دارید چه چیزهایی رو صریح و روشن کنه؟ جلسه‌ی بعد می‌ریم سراغ ⁨Types of APIs⁩.

</div>
-->
