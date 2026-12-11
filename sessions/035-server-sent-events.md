---
theme: default
title: Server-Sent Events (SSE)
info: |
  Server-Sent Events (SSE): One-Way Real-Time Streams over HTTP —
  System Design Fundamentals, Session 35.
  A Persian-narrated educational video covering EventSource, text/event-stream,
  the SSE wire format, automatic reconnection, Last-Event-ID resume,
  multi-server pub/sub routing, Redis vs Kafka, backpressure, heartbeats,
  proxy unbuffering, connection draining, and LLM token streaming.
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
  ogTitle: Server-Sent Events (SSE)
  ogDescription: One-Way Real-Time Streams over HTTP
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 50%">
<div class="sc-kicker">System Design Foundations · Session 35</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Server-Sent Events:<br><span style="color:#99f6e4">One-Way Streams over HTTP</span></h1>
<div class="mt-3 text-base muted leading-snug">EventSource · text/event-stream · Last-Event-ID · Production Hardening</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">EventSource</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Wire Format</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Resume</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">LLM Stream</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="18" y="95" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="68" y="127" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<text x="68" y="147" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">EventSource</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="128" :y1="130" :x2="175" :y2="130" color="#5eead4" :width="2.2" flow />
<text x="150" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 10px" font-weight="700">GET</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="195" y="55" width="140" height="170" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="265" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Server</text>
<text x="265" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">text/event-stream</text>
<rect x="215" y="130" width="100" height="28" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.4" />
<text x="265" y="149" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">data: …</text>
<rect x="215" y="168" width="100" height="28" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.4" />
<text x="265" y="187" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">data: …</text>
</g>
<g class="sc-in" style="--d:.44s">
<ScArrow :x1="195" :y1="145" :x2="128" :y2="145" color="#f4c14a" :width="2" dashed />
<text x="158" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700">push</text>
</g>
<g class="sc-in" style="--d:.52s">
<rect x="40" y="240" width="340" height="30" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="210" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">One lasting HTTP response · many events</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام، خوش اومدید. جلسه‌ی سی‌وپنجم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨Server-Sent Events⁩، همون ⁨SSE⁩. جریان یک‌طرفه‌ی بلادرنگ از سرور به کلاینت، روی همون ⁨HTTP⁩ آشنا. بدون ارتقا به سوکت دوطرفه.

جلسه‌ی قبل دیدیم ⁨Long Polling⁩ چطور نزدیک به بلادرنگ بودن رو با زنجیره‌ی درخواست‌های نگه‌داشته‌شده می‌سازه. ⁨SSE⁩ یه قدم جلوتر می‌ره. یه پاسخ ⁨HTTP⁩ باز می‌مونه و سرور روی همون اتصال، رویداد پشت رویداد می‌فرسته. مرورگر با ⁨EventSource⁩ وصل می‌شه، قطعی رو خودش دوباره وصل می‌کنه، و با ⁨Last-Event-ID⁩ می‌تونه از جایی که جا مونده ادامه بده.

تو این دوازده تا پونزده دقیقه پروتکل، قالب سیمی، اتصال مجدد خودکار، مقیاس افقی با بروکر، فشار معکوس کلاینت‌های کند، ضربان قلب در برابر پروکسی، بافرینگ معکوس، تخلیه‌ی اتصال توی دیپلوی، و استریم توکن‌های ⁨LLM⁩ رو مرور می‌کنیم. تمرکز روی چیزهاییه که توی پروداکشن واقعاً می‌شکنن.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Push Without Full Duplex</div>

# Why Polling Still Feels Heavy

<div class="sc-lead">Short polls waste traffic. Long polls still open/close per batch. Continuous updates need a lasting stream.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.65rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Short Poll</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fecaca">Empty chatter</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Fixed interval · mostly empty responses · high RPS</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Long Poll</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">Reconnect churn</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Held request per wait · close &amp; reopen after each delivery</div>
</div>
<div class="sc-card good sc-in" style="--d:.28s; padding: 0.65rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">SSE Goal</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #a7f3d0">One open stream</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Server pushes many events on one lasting HTTP response</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2 sc-in" style="--d:.36s">
<text x="100" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<text x="520" y="28" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server</text>
<line x1="100" y1="40" x2="100" y2="120" stroke="#2a3f5c" />
<line x1="520" y1="40" x2="520" y2="120" stroke="#2a3f5c" />
<ScArrow :x1="110" :y1="55" :x2="500" :y2="55" color="#5eead4" :width="1.8" flow />
<text x="300" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="600">one GET · stay open</text>
<ScArrow :x1="500" :y1="78" :x2="110" :y2="78" color="#f4c14a" :width="1.6" dashed />
<ScArrow :x1="500" :y1="96" :x2="110" :y2="96" color="#f4c14a" :width="1.6" dashed />
<ScArrow :x1="500" :y1="114" :x2="110" :y2="114" color="#f4c14a" :width="1.6" dashed />
<text x="700" y="80" fill="#fde68a" style="font-size: 12px" font-weight="700">event · event · event…</text>
<text x="700" y="104" fill="#93a6bd" style="font-size: 11px">no reconnect between pushes</text>
</svg>
<!--
<div dir="rtl">

چرا هنوز از پولینگ حرف می‌زنیم؟ چون بیشتر تیم‌ها از همون‌جا شروع می‌کنن و درد رو حس می‌کنن. توی ⁨Short Polling⁩ فاصله‌ی ثابت یعنی بیشتر جواب‌ها خالین و نرخ درخواست بی‌جهت بالا می‌ره. توی ⁨Long Polling⁩ بار خالی کمتر می‌شه، ولی بعد از هر تحویل، اتصال بسته و دوباره باز می‌شه. برای جریان پیوسته‌ی رویدادها، این ⁨Churn⁩ هنوز هزینه داره.

اگه داشبورد زنده، فید نوتیفیکیشن پرتکرار، پیشرفت جاب با ده‌ها به‌روزرسانی، یا استریم توکن مدل زبانی دارید، می‌خواید سرور روی یه پاسخ باز، رویداد پشت رویداد بفرسته. نه این‌که برای هر بسته یه چرخه‌ی کامل درخواست و پاسخ تکرار بشه.

هدف ⁨SSE⁩ همینه. یه جریان یک‌طرفه روی ⁨HTTP⁩، با قرارداد مرورگر استاندارد، بدون این‌که مجبور شید از روز اول برید سراغ پیچیدگی کامل ⁨WebSocket⁩. وقتی کلاینت فقط باید دریافت کنه، این سادگی ارزش زیادی داره.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Concept · Definition</div>

# What Are Server-Sent Events?

<div class="sc-lead">A W3C standard: server → browser unidirectional event stream over plain HTTP.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-list" style="gap: 0.35rem">
<div class="item sc-in" style="--d:.08s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Client opens <code>EventSource('/events')</code></div>
<div class="item sc-in" style="--d:.16s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Server responds <code>Content-Type: text/event-stream</code></div>
<div class="item sc-in" style="--d:.24s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Response stays open; events arrive as chunks</div>
<div class="item sc-in" style="--d:.32s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Browser parses &amp; fires JS listeners</div>
</div>
<svg viewBox="0 0 440 200" class="sc-svg sc-in" style="--d:.2s">
<rect x="20" y="20" width="400" height="160" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="40" y="55" fill="#93a6bd" style="font-size: 12px" font-family="JetBrains Mono, monospace">HTTP/1.1 200 OK</text>
<text x="40" y="80" fill="#99f6e4" style="font-size: 12px" font-family="JetBrains Mono, monospace">Content-Type: text/event-stream</text>
<text x="40" y="105" fill="#93a6bd" style="font-size: 12px" font-family="JetBrains Mono, monospace">Cache-Control: no-cache</text>
<text x="40" y="130" fill="#fde68a" style="font-size: 12px" font-family="JetBrains Mono, monospace">Connection: keep-alive</text>
<text x="40" y="160" fill="#c7d2fe" style="font-size: 12px" font-family="JetBrains Mono, monospace">…stream body never closes…</text>
</svg>
</div>
<!--
<div dir="rtl">

⁨Server-Sent Events⁩ یه استاندارد ⁨W3C⁩ه. جریان رویداد یک‌طرفه از سرور به مرورگر، روی ⁨HTTP⁩ معمولی. کلاینت با ⁨EventSource⁩ به یه آدرس مثل ⁨/events⁩ وصل می‌شه. سرور با وضعیت دویست جواب می‌ده و مهم‌ترین هدر ⁨Content-Type: text/event-stream⁩ه. یعنی «این یه پاسخ کامل نیست. یه استریم رویداده».

پاسخ باز می‌مونه. سرور تکه‌تکه داده می‌نویسه. مرورگر قالب رو پارس می‌کنه و برای جاوااسکریپت شما رویداد شلیک می‌کنه. برخلاف ⁨WebSocket⁩، این‌جا ارتقای پروتکل و فریم دوطرفه ندارید. همون مدل درخواست و پاسخ ⁨HTTP⁩ه که عمداً بسته نمی‌شه.

همین سادگی دلیل جذابیت ⁨SSE⁩ه. با فایروال‌ها، پروکسی‌ها، و ابزار‌های مانیتورینگ ⁨HTTP⁩ سازگارتره. و برای سناریو‌هایی که کلاینت فقط باید بشنوه، نه مرتب پیام بفرسته، اغلب انتخاب درست‌تری از سوکت تمام‌دوطرفه‌ست.

</div>
-->

---
layout: default
class: sc
section: Client
---

<div class="sc-kicker">Client · EventSource</div>

# Opening the Stream with EventSource

<div class="sc-lead">Browser-native API: connect, listen, and let the platform handle retries.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div class="sc-in" style="--d:.08s; font-size: 0.72rem">

```js
const es = new EventSource('/events')
es.onmessage = (e) => render(JSON.parse(e.data))
es.addEventListener('price', (e) => updateTicker(JSON.parse(e.data)))
es.onerror = () => { /* browser retries */ }
```

</div>
<svg viewBox="0 0 440 200" class="sc-svg sc-in" style="--d:.2s">
<circle cx="70" cy="40" r="24" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="70" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">open</text>
<ScArrow :x1="70" :y1="70" :x2="70" :y2="95" color="#93a6bd" :width="1.6" />
<circle cx="70" cy="125" r="24" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.6" />
<text x="70" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">live</text>
<ScArrow :x1="70" :y1="155" :x2="70" :y2="175" color="#93a6bd" :width="1.6" />
<rect x="130" y="16" width="280" height="44" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="270" y="35" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">GET /events</text>
<text x="270" y="52" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stream · cookies/auth</text>
<rect x="130" y="78" width="280" height="44" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="270" y="97" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">onmessage / named events</text>
<text x="270" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">UI updates as chunks arrive</text>
<rect x="130" y="140" width="280" height="44" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="270" y="167" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">onerror → auto-retry</text>
</svg>
</div>
<!--
<div dir="rtl">

سمت کلاینت، قلب ماجرا ⁨EventSource⁩ه. ⁨API⁩ بومی مرورگر. یه نمونه می‌سازید، به ⁨onmessage⁩ گوش می‌دید برای رویداد پیش‌فرض با نام ⁨message⁩، و با ⁨addEventListener⁩ برای انواع نام‌دار مثل ⁨price⁩ یا ⁨progress⁩. داده معمولاً متنه. خیلی‌ها ⁨JSON⁩ داخل فیلد ⁨data⁩ می‌فرستن و سمت کلاینت پارس می‌کنن.

روی خطا، مرورگر خودش تلاش مجدد می‌کنه. این فرق بزرگ با استریم دستی ⁨fetch⁩ یا سوکت سفارشیِه. منطق وصل مجدد پایه داخل استاندارده، نه داخل کد اپ شما. البته هنوز باید برای قطعی‌های طولانی، احراز هویت، و محدودیت‌های مرورگر فکر کنید. ولی نقطه‌ی شروع تمیزه.

یه نکته. ⁨EventSource⁩ فقط ⁨GET⁩ه و بدنه نداره. اگه به فیلتر پیچیده نیاز دارید، معمولاً از ⁨Query String⁩ یا کوکی و ⁨Header⁩های نشست استفاده می‌شه. برای ارسال مکرر از کلاینت به سرور، ⁨SSE⁩ کافی نیست و باید کانال جدا یا ⁨WebSocket⁩ در نظر بگیرید.

</div>
-->

---
layout: default
class: sc
section: Protocol
---

<div class="sc-kicker">Protocol · Wire Format</div>

# Anatomy of an SSE Event

<div class="sc-lead">Rule: double newline (blank line) ends an event. Multiple <code>data:</code> lines join with a newline.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem; align-items: start">
<div class="sc-in" style="--d:.08s">

```text
id: 100
event: price
data: {"symbol":"BTC","usd":64210}
retry: 5000
```

</div>
<div class="sc-grid-2" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.65rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color: #99f6e4; font-weight: 700">id</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.25rem">Cursor for Last-Event-ID resume</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.82rem; color: #fde68a; font-weight: 700">event</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.25rem">Named type for listeners</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.5rem 0.65rem; border-color: rgba(165,180,252,0.45)">
<div style="font-size: 0.82rem; color: #c7d2fe; font-weight: 700">data</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.25rem">Payload; multi-line → joined</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.5rem 0.65rem; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">retry</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.25rem">Client reconnect delay (ms)</div>
</div>
</div>
</div>
<!--
<div dir="rtl">

قالب سیمی ⁨SSE⁩ عمداً سبک و متنیه. هر رویداد مجموعه‌ایه از خطوط فیلد، و با یه خط خالی، یعنی دو ⁨Newline⁩ پشت سر هم، تموم می‌شه. اگه چند خط ⁨data:⁩ پشت هم بیاد، مرورگر اون‌ها رو با یه ⁨Newline⁩ به هم می‌چسبونه. همین قرارداد کوچیک، استریم رو هم برای آدم خوانا نگه می‌داره، هم پارسش رو ساده.

چهار فیلد اصلی رو بشناسید. ⁨id⁩ شناسه‌ی رویداده برای ازسرگیری. ⁨event⁩ نوع نام‌دار می‌سازه تا به‌جای فقط ⁨onmessage⁩، روی نام خاص گوش بدید. ⁨data⁩ محموله‌ست، اغلب ⁨JSON⁩. و ⁨retry⁩ به مرورگر می‌گه بعد از قطع، چند میلی‌ثانیه صبر کنه و دوباره وصل بشه.

نیازی به فریم باینری یا فشرده‌سازی اجباری توی خود پروتکل نیست. سادگی یعنی دیباگ با ⁨curl⁩ و لاگ متنی آسونه. و همین سبک بودن یکی از دلیل‌های محبوبیت ⁨SSE⁩ توی استریم توکن و نوتیفیکیشنه.

</div>
-->

---
layout: default
class: sc
section: Reconnect
---

<div class="sc-kicker">Resilience · Built-in Retry</div>

# Automatic Reconnection Out of the Box

<div class="sc-lead">Unlike WebSockets or custom fetch streams, EventSource retries are part of the browser standard.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 700">Connection drops → browser reconnects</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.86rem; color: #fde68a; font-weight: 700">Default retry interval: ~3 seconds</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.86rem; color: #99f6e4; font-weight: 700">Customizable via <code>retry: 5000</code></div>
</div>
<div class="sc-card good sc-in" style="--d:.26s; padding: 0.55rem 0.75rem">
<div style="font-size: 0.86rem; color: #a7f3d0; font-weight: 700">Zero custom client retry logic required</div>
</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2 sc-in" style="--d:.34s">
<rect x="20" y="40" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="100" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Connected</text>
<text x="100" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">streaming…</text>
<ScArrow :x1="190" :y1="75" :x2="250" :y2="75" color="#fb7185" :width="2" />
<text x="220" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">drop</text>
<rect x="260" y="40" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="360" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Countdown</text>
<text x="360" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">~3s or retry field</text>
<ScArrow :x1="470" :y1="75" :x2="530" :y2="75" color="#5eead4" :width="2" flow />
<rect x="550" y="40" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="650" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Reconnected</text>
<text x="650" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">transparent to app</text>
<text x="820" y="80" fill="#c7d2fe" style="font-size: 12px" font-weight="700">auto</text>
</svg>
<!--
<div dir="rtl">

یکی از بزرگ‌ترین مزیت‌های ⁨SSE⁩ همینه. اتصال مجدد خودکار، خارج از جعبه. اگه شبکه بلرزه یا سرور پاسخ رو ببنده، مرورگر خودش دوباره ⁨GET⁩ می‌زنه. فاصله‌ی پیش‌فرض معمولاً حدود سه ثانیه‌ست، و سرور می‌تونه با فیلد ⁨retry⁩ عوضش کنه. مثلاً ⁨retry: 5000⁩ برای پنج ثانیه.

توی ⁨WebSocket⁩ یا استریم دستی با ⁨fetch⁩، معمولاً خودتون باید حلقه‌ی تلاش مجدد، تایمر، و مدیریت وضعیت رو بنویسید. این‌جا استاندارد مرورگر اون رو پوشش می‌ده. اپ بیشتر روی رندر رویداد تمرکز می‌کنه تا روی مهندسی وصل مجدد.

البته «خودکار» یعنی «کامل و بی‌نقص برای همه سناریو‌ها» نیست. برای قطعی‌های طولانی، صفحه‌ی پس‌زمینه، یا نیاز به هدر‌های سفارشی احراز هویت، ممکنه هنوز منطق کمکی لازم باشه. ولی نقطه‌ی شروع شما صفر نیست. و همین برای محصول‌های ساده خیلی ارزشمنده.

</div>
-->

---
layout: default
class: sc
section: Resume
---

<div class="sc-kicker">Reliability · Resume</div>

# Resuming Streams: Last-Event-ID

<div class="sc-lead">True at-least-once delivery needs durable storage — the browser only carries the cursor.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="200" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="120" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">1 · Receive</text>
<text x="120" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">id: 100</text>
</g>
<ScArrow :x1="230" :y1="47" :x2="270" :y2="47" color="#93a6bd" :width="1.6" />
<g class="sc-in" style="--d:.16s">
<rect x="280" y="20" width="200" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="380" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">2 · Drop</text>
<text x="380" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">connection lost</text>
</g>
<ScArrow :x1="490" :y1="47" :x2="530" :y2="47" color="#93a6bd" :width="1.6" />
<g class="sc-in" style="--d:.24s">
<rect x="540" y="20" width="360" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="720" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">3 · Reconnect</text>
<text x="720" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">GET /events · Last-Event-ID: 100</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="120" y="110" width="680" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
<text x="460" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">4 · Server queries durable storage</text>
<text x="460" y="172" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Replay events 101+</text>
<text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">DB / append-only log · at-least-once delivery</text>
</g>
</svg>
<!--
<div dir="rtl">

وصل مجدد به‌تنهایی رویداد‌های از دست رفته رو برنمیگردونه. مگر این‌که کرسر داشته باشید. وقتی سرور ⁨id⁩ می‌فرسته، مرورگر آخرین شناسه رو نگه می‌داره. بعد از قطع، توی درخواست بعدی هدر ⁨Last-Event-ID⁩ رو می‌ذاره. مثلاً صد. سرور باید بفهمه «از صد به بعد رو بده».

این فقط وقتی کار می‌کنه که رویداد‌ها توی انبار پایدار مونده باشن. دیتابیس، یا لاگ ⁨append-only⁩. اگه رویداد فقط توی حافظه‌ی همون فرآیندی بوده که مرده، چیزی برای ⁨Replay⁩ نیست. پس تحویل واقعاً ⁨at-least-once⁩ یه قرارداد سمت سروره، نه جادوی مرورگر.

ترتیب عملی: کلاینت ⁨id: 100⁩ می‌گیره. اتصال می‌افته. مرورگر با ⁨Last-Event-ID: 100⁩ برمیگرده. سرور از انبار ۱۰۱ به بعد رو پخش می‌کنه. اگه تکرار ممکن باشه، کلاینت باید ⁨idempotent⁩ باشه یا شناسه‌ها رو برای حذف تکرار نگه داره.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Distributed · Routing</div>

# Horizontal Scaling: The Multi-Server Routing Problem

<div class="sc-lead">Stateful HTTP streams complicate scale-out — producers rarely sit on the connection-holding node.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<ScGlyph kind="user" :x="70" :y="40" :scale="0.65" label="Client A" :labelSize="11" />
<ScGlyph kind="user" :x="70" :y="120" :scale="0.65" label="Client B" :labelSize="11" />
<ScArrow :x1="110" :y1="40" :x2="175" :y2="40" color="#5eead4" :width="1.8" />
<ScArrow :x1="110" :y1="120" :x2="175" :y2="100" color="#f4c14a" :width="1.8" />
<ScGlyph kind="lb" :x="220" :y="70" :scale="0.7" label="LB" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="300" y="20" width="110" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="355" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">SSE S1</text>
<text x="355" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">holds A</text>
<rect x="300" y="95" width="110" height="50" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="355" y="117" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">SSE S2</text>
<text x="355" y="133" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">holds B</text>
<ScArrow :x1="260" :y1="55" :x2="300" :y2="55" color="#5eead4" :width="1.5" />
<ScArrow :x1="260" :y1="90" :x2="300" :y2="90" color="#f4c14a" :width="1.5" />
</g>
<g class="sc-in" style="--d:.34s">
<ScGlyph kind="queue" :x="520" :y="80" :scale="0.75" label="Broker" :labelSize="12" />
<rect x="620" y="50" width="140" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="690" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Backend</text>
<text x="690" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">event for B</text>
<ScArrow :x1="620" :y1="85" :x2="560" :y2="85" color="#d8b4fe" :width="2" />
<ScArrow :points="[[520,115],[520,170],[400,170],[355,150]]" color="#d8b4fe" :width="1.8" dashed flow />
</g>
<g class="sc-in" style="--d:.46s">
<rect x="80" y="200" width="760" height="42" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="226" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Publish → broker broadcast → Server 2 delivers to Client B</text>
</g>
</svg>
<!--
<div dir="rtl">

اتصال‌های طولانی‌مدت ⁨HTTP⁩ مقیاس افقی رو سخت می‌کنن، چون حالت روی همون سروریه که استریم رو نگه داشته. فرض کنید ⁨Client A⁩ روی ⁨Server 1⁩ باشه و ⁨Client B⁩ روی ⁨Server 2⁩. بک‌اند رویدادی برای ⁨B⁩ تولید می‌کنه، ولی نمی‌دونه استریم باز ⁨B⁩ کجاست.

راه‌حل کلاسیک: لایه‌ی ⁨Pub/Sub⁩ توزیع‌شده. بک‌اند رویداد رو منتشر می‌کنه. بروکر پخش می‌کنه. سرور‌هایی که مشترکن می‌شنون. و همون ⁨Server 2⁩ که اتصال ⁨B⁩ رو داره، اون رو روی استریم می‌نویسه. تولیدکننده از دارنده‌ی اتصال جدا می‌شه.

بدون این لایه، یا باید ⁨Sticky Session⁩ شکننده بسازید، یا رویداد رو از دست بدید تا کلاینت با ⁨Last-Event-ID⁩ از انبار بخونه. که تأخیر زنده رو بدتر می‌کنه. بروکر بیدارباش سریع می‌ده. صحت همچنان به انبار پایدار گره می‌خوره.

</div>
-->

---
layout: default
class: sc
section: Messaging
---

<div class="sc-kicker">Messaging · Trade-offs</div>

# Choosing the Messaging Layer: Redis vs. Kafka

<div class="sc-lead">Simplicity and speed versus durable, ordered replay for Last-Event-ID workloads.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.05rem 0.4rem; border-color: rgba(251,113,133,0.55); color: #fecaca">Redis Pub/Sub</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fecaca">Lightweight · ultra-fast</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Fire-and-forget fanout. Best for ephemeral live updates when replay lives elsewhere.</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<circle cx="50" cy="35" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="50" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="800">Pub</text>
<ScArrow :x1="72" :y1="35" :x2="120" :y2="35" color="#fb7185" :width="1.5" />
<rect x="125" y="14" width="70" height="42" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="160" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">now</text>
<ScArrow :x1="200" :y1="35" :x2="248" :y2="35" color="#93a6bd" :width="1.4" dashed />
<text x="285" y="40" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">∅ later</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; color: #fda4af">Con: missed subscribers get nothing</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.9rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.55); color: #c7d2fe">Apache Kafka</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #c7d2fe">Persistent commit log</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Partition-ordered. Best when durable replay and high-throughput logs back Last-Event-ID.</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="18" width="280" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="50" y="42" fill="#c7d2fe" style="font-size: 11px" font-weight="700">e1</text>
<text x="110" y="42" fill="#c7d2fe" style="font-size: 11px" font-weight="700">e2</text>
<text x="170" y="42" fill="#c7d2fe" style="font-size: 11px" font-weight="700">e3</text>
<text x="230" y="42" fill="#c7d2fe" style="font-size: 11px" font-weight="700">e4…</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; color: #a5b4fc">Con: more ops weight than Redis fanout</div>
</div>
</div>
<!--
<div dir="rtl">

انتخاب لایه‌ی پیام برای زیرساخت ⁨SSE⁩ معمولاً بین سادگی و دوامه. ⁨Redis Pub/Sub⁩ سبک و خیلی سریعه و مدلش ⁨Fire-and-Forget⁩ه. اگه مشترک لحظه‌ی پخش آنلاین نباشه، پیام رو از دست می‌ده. برای به‌روزرسانی زنده‌ی موقت عالیه. به شرطی که ⁨Replay⁩ رو جای دیگه، مثلاً دیتابیس، نگه دارید.

⁨Apache Kafka⁩ لاگ پایداره با ترتیب توی ⁨Partition⁩. وقتی برای ⁨Last-Event-ID⁩ به بازپخش بادوام و توان عملیاتی بالا نیاز دارید، کافکا یا لاگ مشابه اغلب انتخاب بهتریه. چون رویداد بعد از پخش هم قابل خوندن می‌مونه.

قانون سرانگشتی: اگه بروکر فقط بیدارباشه و انبار جدا منبع حقیقت باشه، ⁨Redis⁩ کافی و ساده‌تره. اگه خود لاگ پیام باید منبع بازپخش باشه، برید سراغ کافکا و هزینه‌ی عملیاتی‌ش رو بپذیرید. خیلی از سیستم‌ها هر دو رو ترکیب می‌کنن. پخش سریع، به‌علاوه‌ی انبار پایدار.

</div>
-->

---
layout: default
class: sc
section: Backpressure
---

<div class="sc-kicker">Runtime · Slow Consumers</div>

# Slow Clients &amp; Backpressure Strategies

<div class="sc-lead">Problem: fast server + slow client = unbounded server memory buffer.</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-1 sc-in" style="--d:.08s">
<rect x="40" y="25" width="200" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="140" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Fast events in</text>
<ScArrow :x1="250" :y1="50" :x2="340" :y2="50" color="#f4c14a" :width="2" flow />
<rect x="360" y="15" width="200" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="460" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Server buffer</text>
<text x="460" y="66" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="600">can grow forever</text>
<ScArrow :x1="570" :y1="50" :x2="660" :y2="50" color="#fb7185" :width="2" />
<rect x="680" y="25" width="200" height="50" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="780" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Slow TCP client</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.84rem; color: #99f6e4; font-weight: 700">1 · Bounded buffer</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Absorbs short bursts</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color: #fde68a; font-weight: 700">2 · Drop oldest</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Discards stale events</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.5rem 0.7rem; border-color: rgba(165,180,252,0.45)">
<div style="font-size: 0.84rem; color: #c7d2fe; font-weight: 700">3 · Conflate / latest-only</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Send newest price/state</div>
</div>
<div class="sc-card bad sc-in" style="--d:.28s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color: #fecaca; font-weight: 700">4 · Disconnect</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Drop client; resume via Last-Event-ID</div>
</div>
</div>
<!--
<div dir="rtl">

کلاینت کند خطرناکه. مخصوصاً وقتی سرور سریعه. اگه مصرف‌کننده‌ی ⁨TCP⁩ عقب بمونه و شما بدون سقف توی حافظه بافر کنید، حافظه‌ی سرور بی‌کران رشد می‌کنه. یه تب موبایل روی شبکه‌ی ضعیف می‌تونه گره رو تحت فشار بذاره.

چهار استراتژی عملی رایجه. اول: بافر محدود که انفجار‌های کوتاه رو جذب می‌کنه. دوم: دور انداختن قدیمی‌ترین‌ها وقتی صف پره. برای فید‌هایی که کهنه می‌شن. سوم: ادغام یا فقط‌آخرین. مثل قیمت لحظه‌ای که فقط وضعیت تازه مهمه. چهارم: قطع کلاینت و اجازه‌ی ازسرگیری با ⁨Last-Event-ID⁩.

کدوم رو انتخاب کنید به دامنه‌ی محصول بستگی داره. برای تیکر مالی، ⁨Conflate⁩ طبیعیه. برای لاگ حسابرسی، قطع و بازپخش امن‌تر از حذف خاموشه. مهم اینه که سیاست صریح داشته باشید. نه بافر بی‌سقف پیش‌فرض.

</div>
-->

---
layout: default
class: sc
section: Heartbeats
---

<div class="sc-kicker">Infrastructure · Keep-Alive</div>

# Infrastructure Challenges: Timeouts &amp; Heartbeats

<div class="sc-lead">Idle streams die at proxies — comment heartbeats keep the path warm without client events.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-list" style="gap: 0.35rem">
<div class="item sc-in" style="--d:.08s; font-size: 0.84rem; padding: 0.38rem 0.5rem 0.38rem 1.7rem !important">Problem: idle connections closed by proxies/ALBs</div>
<div class="item sc-in" style="--d:.14s; font-size: 0.84rem; padding: 0.38rem 0.5rem 0.38rem 1.7rem !important">Solution: periodic heartbeats <code>: heartbeat</code></div>
<div class="item sc-in" style="--d:.2s; font-size: 0.84rem; padding: 0.38rem 0.5rem 0.38rem 1.7rem !important">Lines starting with <code>:</code> are ignored by the browser</div>
<div class="item sc-in" style="--d:.26s; font-size: 0.84rem; padding: 0.38rem 0.5rem 0.38rem 1.7rem !important">Rule: heartbeat interval &lt; shortest idle timeout</div>
</div>
<svg viewBox="0 0 440 200" class="sc-svg sc-in" style="--d:.2s">
<line x1="40" y1="100" x2="400" y2="100" stroke="#2a3f5c" stroke-width="2" />
<text x="40" y="30" fill="#93a6bd" style="font-size: 11px">proxy idle timer</text>
<rect x="40" y="40" width="360" height="14" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<circle cx="90" cy="100" r="10" fill="#34d399" class="sc-in" style="--d:.28s" />
<circle cx="180" cy="100" r="10" fill="#34d399" class="sc-in" style="--d:.34s" />
<circle cx="270" cy="100" r="10" fill="#34d399" class="sc-in" style="--d:.4s" />
<circle cx="360" cy="100" r="10" fill="#34d399" class="sc-in" style="--d:.46s" />
<text x="90" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">beat</text>
<text x="180" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">beat</text>
<text x="270" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">beat</text>
<text x="360" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">beat</text>
<text x="220" y="170" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">resets idle timeout each pulse</text>
</svg>
</div>
<!--
<div dir="rtl">

پروکسی‌ها و ⁨ALB⁩ها اتصال‌های بی‌صدا رو دوست ندارن. اگه مدتی روی استریم رویدادی نره، لایه‌ی میانی ممکنه اتصال رو قطع کنه. در حالی که هم سرور و هم کلاینت هنوز فکر می‌کنن زنده‌ان. نتیجه‌ش قطعی مرموز و وصل مجدد‌های غیرمنتظره‌ست.

راه‌حل استاندارد ⁨SSE⁩: ضربان قلب با خط توضیح. خط‌هایی که با دونقطه شروع می‌شن، مثل ⁨: heartbeat⁩ و بعد خط خالی، توسط مرورگر نادیده گرفته می‌شن و رویداد جاوااسکریپت نمی‌سازن. ولی برای شبکه ترافیک کافی‌ان تا تایمر بی‌کاری پروکسی ریست بشه.

قانون عملی: فاصله‌ی ضربان قلب باید کوتاه‌تر از کوتاه‌ترین تایم‌اوت بی‌کاری توی مسیر باشه. پروکسی، ⁨Load Balancer⁩، ⁨CDN⁩. اگه ⁨ALB⁩ شصت ثانیه‌ست، ضربان سی یا چهل‌وپنج ثانیه‌ای حاشیه می‌ده. این جزئی کوچیک، یکی از پرتکرارترین رفع‌اشکال‌های پروداکشن ⁨SSE⁩ه.

</div>
-->

---
layout: default
class: sc
section: Buffering
---

<div class="sc-kicker">Production Pitfall · Proxies</div>

# Eliminating Response Buffering

<div class="sc-lead">Nginx, reverse proxies, and CDNs often buffer chunks — killing real-time delivery.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Before · Buffered</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fecaca">Events stuck in proxy</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Chunks wait for a full buffer or response end — UI freezes, then jumps.</div>
<svg viewBox="0 0 300 70" class="sc-svg mt-2">
<rect x="10" y="20" width="80" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="50" y="43" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Server</text>
<rect x="110" y="12" width="90" height="52" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="155" y="35" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Proxy</text>
<text x="155" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 10px">holding…</text>
<rect x="220" y="20" width="70" height="36" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-dasharray="4 2" />
<text x="255" y="43" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Client</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">After · Unbuffered</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #a7f3d0">Immediate streaming</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35"><code>X-Accel-Buffering: no</code> · chunked transfer passes through.</div>
<svg viewBox="0 0 300 70" class="sc-svg mt-2">
<rect x="10" y="20" width="70" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="45" y="43" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Srv</text>
<ScArrow :x1="85" :y1="38" :x2="120" :y2="38" color="#34d399" :width="2" />
<ScArrow :x1="85" :y1="48" :x2="120" :y2="48" color="#34d399" :width="2" />
<rect x="125" y="20" width="70" height="36" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="160" y="43" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Proxy</text>
<ScArrow :x1="200" :y1="38" :x2="235" :y2="38" color="#34d399" :width="2" />
<ScArrow :x1="200" :y1="48" :x2="235" :y2="48" color="#34d399" :width="2" />
<rect x="240" y="20" width="50" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="265" y="43" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">OK</text>
</svg>
</div>
</div>
<!--
<div dir="rtl">

یکی از رایج‌ترین دام‌های پروداکشن ⁨SSE⁩ بافرینگ پاسخ توی ⁨Nginx⁩، پروکسی معکوس، و بعضی ⁨CDN⁩هاست. سرور رویداد رو نوشته، ولی لایه میانی تکه‌ها رو جمع می‌کنه تا بافر پر بشه یا پاسخ تموم بشه. کاربر حس می‌کنه استریم زنده نیست. بعد یک‌باره همه رویداد‌ها با هم می‌رسن.

راه‌حل: بافرینگ رو صریحاً خاموش کنید. هدر معروف برای ⁨Nginx⁩ اینه: ⁨X-Accel-Buffering: no⁩. تنظیمات پروکسی رو هم چک کنید تا ⁨Chunked Transfer Encoding⁩ شفاف عبور کنه و فشرده‌سازی ناسازگار استریم رو خفه نکنه.

قبل و بعد رو توی تست ببینید. با ⁨curl -N⁩ باید رویداد‌ها بلافاصله ظاهر بشن. اگه فقط وقتی اتصال رو می‌بندید میان، هنوز جایی توی مسیر بافر می‌کنه. این چک باید بخشی از ⁨Smoke Test⁩ دیپلوی استریم باشه.

</div>
-->

---
layout: default
class: sc
section: Deploy
---

<div class="sc-kicker">Operations · Graceful Restart</div>

# Zero-Downtime Deployments &amp; Connection Draining

<div class="sc-lead">Abrupt restart = mass disconnection = reconnect storm. Drain first.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="200" height="160" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="120" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">1 · Deregister</text>
<text x="120" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Remove from LB</text>
<text x="120" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no new streams</text>
<text x="120" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">keep existing</text>
</g>
<ScArrow :x1="230" :y1="110" :x2="270" :y2="110" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="280" y="30" width="200" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="380" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 · Drain</text>
<text x="380" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Streams close</text>
<text x="380" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">naturally / idle</text>
<text x="380" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">or soft timeout</text>
</g>
<ScArrow :x1="490" :y1="110" :x2="530" :y2="110" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.32s">
<rect x="540" y="30" width="200" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="640" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">3 · Reconnect</text>
<text x="640" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Clients resume</text>
<text x="640" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">on remaining</text>
<text x="640" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">via Last-Event-ID</text>
</g>
<ScArrow :x1="750" :y1="110" :x2="790" :y2="110" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.44s">
<rect x="800" y="55" width="100" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="850" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">4</text>
<text x="850" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">Stop</text>
<text x="850" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">when idle</text>
</g>
</svg>
<!--
<div dir="rtl">

استریم‌های طولانی‌مدت دیپلوی رو پیچیده می‌کنن. اگه سرور رو ناگهانی بکشید، همه اتصال‌ها یک‌جا می‌افتن و موج وصل مجدد، ⁨Reconnect Storm⁩، به بقیه‌ی خوشه هجوم می‌بره. حتی با تلاش مجدد خودکار مرورگر، همزمانی می‌تونه ظرفیت رو بشکنه.

لوله‌ی تخلیه‌ی مؤدبانه اینه. اول سرور رو از ⁨Load Balancer⁩ خارج کنید تا استریم جدید نگیره. بعد بذارید استریم‌های موجود طبیعی بسته بشن یا با تایم‌اوت نرم تموم بشن. کلاینت‌ها با ⁨Last-Event-ID⁩ به سرور‌های باقی‌مونده وصل می‌شن. وقتی گره بیکار شد، امن خاموشش کنید.

این الگو همون ⁨Connection Draining⁩ه که برای ⁨HTTP⁩ کوتاه‌عمر هم هست، ولی برای ⁨SSE⁩ حیاتی‌تره چون عمر اتصال دقیقه تا ساعته. بدون تخلیه، هر دیپلوی تبدیل به آزمایش تحمل موج وصل مجدد می‌شه.

</div>
-->

---
layout: default
class: sc
section: AI
---

<div class="sc-kicker">Modern Frontier · AI UX</div>

# Modern Frontier: Streaming LLM Responses

<div class="sc-lead">One prompt upstream, continuous tokens downstream — SSE is the industry default.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div>
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.45rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Traditional</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Wait <span style="color:#fecaca; font-weight:700">5–10s</span> for full completion</div>
</div>
<div class="sc-card good sc-in mt-1" style="--d:.14s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem">SSE streaming</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Progressive tokens · perceived <span style="color:#a7f3d0; font-weight:700">&lt; 500ms</span></div>
</div>
<div class="sc-in mt-1" style="--d:.22s; font-size: 0.7rem">

```text
data: {"token":"Hello"}
data: {"token":" world"}
data: [DONE]
```

</div>
</div>
<svg viewBox="0 0 440 210" class="sc-svg sc-in" style="--d:.2s">
<rect x="30" y="16" width="380" height="178" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="50" y="42" fill="#93a6bd" style="font-size: 12px" font-weight="700">Chat UI</text>
<rect x="50" y="56" width="200" height="32" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="60" y="77" fill="#bae6fd" style="font-size: 12px">Explain SSE briefly…</text>
<rect x="150" y="104" width="240" height="70" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="165" y="130" fill="#99f6e4" style="font-size: 13px" font-weight="600">SSE pushes tokens</text>
<text x="165" y="152" fill="#99f6e4" style="font-size: 13px" font-weight="600">one by one…█</text>
</svg>
</div>
<!--
<div dir="rtl">

امروز یکی از آشناترین کاربرد‌های ⁨SSE⁩ استریم پاسخ مدل‌های زبانیه. توی مدل سنتی، کاربر پنج تا ده ثانیه منتظر می‌مونه تا کل پاسخ آماده بشه. حس کندی، حتی اگه مدل در حال تولید باشه. با استریم، توکن‌ها به‌تدریج با چیزی شبیه ⁨data: {"token": "word"⁩} میان و تأخیر ادراک‌شده اغلب به زیر پانصد میلی‌ثانیه می‌رسه.

این الگو با طبیعت ⁨SSE⁩ جورِه. یه درخواست بالادستی، پرامپت، و جریان پیوسته‌ی پایین‌دستی. کلاینت لازم نیست پیام کنترلی مداوم بفرسته. فقط می‌خونه و رندر می‌کنه. برای همین صنعت، از ⁨ChatGPT⁩ تا خیلی از ⁨API⁩های مدل، برای توکن استریم سراغ ⁨SSE⁩ یا قالب‌های خیلی نزدیک به اون رفتن.

نکته‌ی معماری: همین استریم هم به ضربان قلب، ضدبافر پروکسی، و سیاست قطع مؤدبانه نیاز داره. ⁨AI UX⁩ براق، زیرساخت استریم ضعیف رو جبران نمی‌کنه. اگه بافر پروکسی روشن باشه، توکن‌ها باز هم یک‌جا می‌رسن و جادوی ادراک از بین می‌ره.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Takeaways</div>

# Architectural Summary &amp; When to Use SSE

<div class="sc-lead">Prefer SSE when the client mostly receives — and HTTP ecosystem simplicity matters.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.78rem">Ideal: dashboards, notifications, feeds, job progress, LLM streaming</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.78rem">vs WebSockets: choose SSE for receive-only or HTTP-path simplicity</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.78rem">Pillars: EventSource · text/event-stream · Last-Event-ID · unbuffering</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.78rem">Ops: heartbeats, bounded buffers, pub/sub fanout, connection draining</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.75rem 1rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 0.92rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Where in your stack could you replace fragile polling with a clean Server-Sent Event stream?
</div>
</div>
<!--
<div dir="rtl">

جمع‌بندی رو کوتاه نگه داریم. ⁨SSE⁩ برای داشبورد، نوتیفیکیشن، فید، پیشرفت جاب، و استریم ⁨LLM⁩ ایده‌آله. در برابر ⁨WebSocket⁩، وقتی کلاینت عمدتاً باید دریافت کنه یا سادگی اکوسیستم ⁨HTTP⁩ مهمه، ⁨SSE⁩ رو انتخاب کنید.

چهار ستون رو فراموش نکنید. ⁨EventSource⁩ سمت کلاینت، ⁨text/event-stream⁩ سمت سرور، بازپخش با ⁨Last-Event-ID⁩ روی انبار پایدار، و خاموش کردن بافر پروکسی. توی عملیات: ضربان قلب، بافر محدود، پخش با بروکر، و تخلیه‌ی اتصال توی دیپلوی.

یه سؤال پایانی. کجای استک شما هنوز با پولینگ شکننده زندگی می‌کنه و می‌تونه با یه استریم تمیز ⁨Server-Sent Events⁩ عوض بشه؟ اگه مسیر عمدتاً یک‌طرفه باشه، احتمالاً پیچیدگی کمتری از سوکت دوطرفه به سیستم اضافه می‌کنید. مرسی که تا آخر همراه بودید.

</div>
-->
