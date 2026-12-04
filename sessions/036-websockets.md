---
theme: default
title: WebSockets
info: |
  WebSockets: Persistent, Full-Duplex Communication —
  System Design Fundamentals, Session 36.
  A Persian-narrated educational video covering the Upgrade handshake,
  framed messaging, single-server limits, horizontal scaling with pub/sub,
  Redis vs Kafka, load balancing, connection draining, reconnect backoff,
  proxy heartbeats, and when to choose WebSockets vs SSE vs HTTP.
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
  ogTitle: WebSockets
  ogDescription: Persistent Full-Duplex Communication over a Single TCP Connection
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 50%">
<div class="sc-kicker">System Design Foundations · Session 36</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">WebSockets:<br><span style="color:#99f6e4">Persistent, Full-Duplex</span></h1>
<div class="mt-3 text-base muted leading-snug">Beyond Request-Response · Bidirectional real-time messaging over a single TCP connection</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Upgrade</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Frames</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Pub/Sub</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Scale-Out</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="18" y="95" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="68" y="127" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<text x="68" y="147" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">send / receive</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="128" :y1="118" :x2="292" :y2="118" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="128" :y1="142" :x2="292" :y2="142" color="#f4c14a" :width="2.4" flow />


<text x="210" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">full-duplex</text>
<text x="210" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">one open pipe</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="302" y="95" width="100" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="352" y="127" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Server</text>
<text x="352" y="147" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">push / listen</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="40" y="230" width="340" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="210" y="253" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Persistent TCP · messages either way, any time</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی سی‌وششم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨WebSockets⁩ است: ارتباط پایدار و تمام‌دوطرفه روی یک اتصال ⁨TCP⁩.

تا اینجا دیدیم ⁨HTTP⁩ کلاسیک مدل درخواست-پاسخ دارد، ⁨Long Polling⁩ نزدیکِ بلادرنگ بودن را با نگه داشتن پاسخ می‌سازد، و ⁨SSE⁩ جریان یک‌طرفه از سرور به کلاینت می‌دهد. ولی خیلی از محصول‌های زنده—چت، قیمت لحظه‌ای، حرکت مکان‌نما در ویرایشگر هم‌زمان—رویدادهایی دارند که کلاینت نمی‌تواند پیش‌بینی کند کی باید بپرسد، و گاهی خود کلاینت هم باید فوراً پیام بفرستد.

⁨WebSocket⁩ دقیقاً برای همین است: یک لوله باز، و هر دو طرف هر لحظه می‌توانند بفرستند. در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده از دست‌دهی ارتقا، فریم‌ها، محدودیت سرور تکی، مقیاس افقی با ⁨Pub/Sub⁩، تخلیه‌ی اتصال، وصل مجدد با ⁨Backoff⁩ و ⁨Jitter⁩، و انتخاب بین ⁨HTTP⁩، ⁨SSE⁩ و ⁨WebSocket⁩ عبور می‌کنیم—با تمرکز روی معماری توزیع‌شده‌ای که در پروداکشن واقعاً می‌شکند یا دوام می‌آورد.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Request-Response Limits</div>

# Why Plain HTTP Falls Short

<div class="sc-lead">Unpredictable updates force awkward asking — or a lasting push channel.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.55rem 0.7rem" v-click>
<div class="sc-chip bad" style="font-size: 0.62rem">HTTP</div>
<div class="sc-card-title mt-1" style="font-size: 0.92rem; color: #fecaca">Client must initiate every request</div>
</div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.55rem 0.7rem" v-click>
<div class="sc-chip bad" style="font-size: 0.62rem">Short Polling</div>
<div class="sc-card-title mt-1" style="font-size: 0.92rem; color: #fecaca">High volume · mostly empty · latency = interval</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)" v-click>
<div class="sc-chip gold" style="font-size: 0.62rem">Long Polling</div>
<div class="sc-card-title mt-1" style="font-size: 0.92rem; color: #fde68a">Cuts latency · still terminates per update</div>
</div>
<div class="sc-card good sc-in" style="--d:.26s; padding: 0.55rem 0.7rem" v-click>
<div class="sc-chip good" style="font-size: 0.62rem">WebSockets</div>
<div class="sc-card-title mt-1" style="font-size: 0.92rem; color: #a7f3d0">Remove the asking · push either direction</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2 sc-in" style="--d:.34s">
<text x="80" y="22" fill="#93a6bd" style="font-size: 11px" font-weight="700">Polling cycles</text>
<rect x="20" y="36" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="38" y="51" text-anchor="middle" fill="#fecaca" style="font-size: 10px">?</text>
<rect x="64" y="36" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="82" y="51" text-anchor="middle" fill="#fecaca" style="font-size: 10px">∅</text>
<rect x="108" y="36" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="126" y="51" text-anchor="middle" fill="#fecaca" style="font-size: 10px">?</text>
<rect x="152" y="36" width="36" height="22" rx="5" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="170" y="51" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">OK</text>
<text x="250" y="51" fill="#93a6bd" style="font-size: 11px">ask · wait · ask again…</text>
<line x1="460" y1="20" x2="460" y2="110" stroke="#2a3f5c" />
<text x="560" y="22" fill="#93a6bd" style="font-size: 11px" font-weight="700">Persistent pipe</text>
<rect x="500" y="48" width="80" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="540" y="73" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="590" :y1="62" :x2="700" :y2="62" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="700" :y1="78" :x2="590" :y2="78" color="#f4c14a" :width="2.2" dashed />
<rect x="700" y="48" width="80" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="740" y="73" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server</text>
<text x="800" y="110" fill="#99f6e4" style="font-size: 11px" font-weight="600">open · push either way</text>
</svg>
<!--
<div dir="rtl">

چرا ⁨HTTP⁩ معمولی برای رویدادهای غیرقابل‌پیش‌بینی کم می‌آورد؟ چون کلاینت باید هر درخواست را شروع کند. اگر ندانید پیام چت کی می‌آید، قیمت کی عوض می‌شود، یا مکان‌نمای همکار کی حرکت می‌کند، مجبورید مدام بپرسید—یا کانال پوش واقعی بسازید.

⁨Short Polling⁩ حجم درخواست را بالا می‌برد؛ بیشتر پاسخ‌ها خالی‌اند و تأخیر به فاصله‌ی پول بستگی دارد. ⁨Long Polling⁩ تأخیر را کم می‌کند، ولی بعد از هر به‌روزرسانی اتصال تمام می‌شود و چرخه‌ی بعدی از نو شروع می‌شود. ⁨WebSocket⁩ پرسیدن را حذف می‌کند: یک لوله باز می‌ماند و هر طرف فوراً می‌تواند بفرستد.

این تفاوت برای محصول‌های تعاملی حیاتی است. وقتی هر دو جهت باید کم‌تأخیر باشند، نگه داشتن درخواست یا پول تکراری جای اتصال پایدار را نمی‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Concept · Five Pillars</div>

# Core Properties of WebSockets

<div class="sc-lead">Five traits that make bidirectional real-time messaging practical.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.65rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.6rem">1 · Persistent</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">One connection stays open for minutes or hours</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">2 · Full-Duplex</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Client and server send independently at any time</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.65rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Low Overhead</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">No hundreds of bytes of repeated HTTP headers</div>
</div>
</div>
<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.26s; padding: 0.55rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.6rem">4 · Ordered &amp; Reliable</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Runs over TCP with packet retransmission</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.55rem 0.65rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.6rem">5 · Message-Based</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Delivers discrete text or binary messages — not raw byte streams</div>
</div>
</div>
<!--
<div dir="rtl">

پنج ویژگی بنیادین را سریع مرور کنیم. اول: پایدار بودن—یک اتصال می‌تواند دقیقه یا ساعت باز بماند و پیام‌های زیادی حمل کند. دوم: تمام‌دوطرفه—کلاینت و سرور مستقل از هم، هر لحظه می‌فرستند؛ لازم نیست نوبت بگیرند.

سوم: سربار کم—دیگر برای هر پیام صدها بایت هدر ⁨HTTP⁩ تکرار نمی‌شود. چهارم: مرتب و قابل‌اعتماد—چون روی ⁨TCP⁩ سوار است و بسته‌های گم‌شده بازارسال می‌شوند. پنجم: پیام‌محور—متن یا باینری را به‌صورت پیام‌های گسسته تحویل می‌دهد، نه جریان خام بایت بدون قاب‌بندی.

همین ترکیب است که ⁨WebSocket⁩ را برای ارتباط دوطرفه‌ی بلادرنگ مناسب می‌کند—البته با پیچیدگی عملیاتی که بعداً می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Handshake
---

<div class="sc-kicker">Protocol · Upgrade Handshake</div>

# The Upgrade Handshake: HTTP to WebSocket

<div class="sc-lead">Same TCP connection stays open. No new socket created. Prefer <code>wss://</code> in production.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div class="sc-in" style="--d:.08s; font-size: 0.68rem">

```http
GET /socket HTTP/1.1
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZS4=
```

</div>
<div class="sc-in" style="--d:.16s; font-size: 0.68rem">

```http
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBi…
```

</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-1 sc-in" style="--d:.28s">
<rect x="20" y="20" width="160" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="100" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">HTTP GET</text>
<ScArrow :x1="190" :y1="45" :x2="250" :y2="45" color="#5eead4" :width="2" flow />
<rect x="270" y="20" width="200" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="370" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">101 Switching</text>
<ScArrow :x1="480" :y1="45" :x2="540" :y2="45" color="#5eead4" :width="2" flow />
<rect x="560" y="20" width="340" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="730" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Framed WebSocket</text>
<text x="730" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same TCP socket · ws:// or wss://</text>
<text x="100" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">port 80 / 443 bootstrap</text>
</svg>
<!--
<div dir="rtl">

⁨WebSocket⁩ از صفر سوکت جدا نمی‌سازد؛ روی همان ⁨HTTP⁩ پورت ۸۰ یا ۴۴۳ بوت‌استرپ می‌شود. کلاینت یک ⁨GET⁩ معمولی می‌فرستد با ⁨Upgrade: websocket⁩ و ⁨Connection: Upgrade⁩، به‌همراه یک ⁨Sec-WebSocket-Key⁩ تصادفی. سرور آن را هش می‌کند، ⁨Sec-WebSocket-Accept⁩ می‌سازد، و با وضعیت ⁨101 Switching Protocols⁩ موافقت می‌کند.

نکته‌ی کلیدی: اتصال ⁨TCP⁩ زیرین بسته نمی‌شود. همان سوکت باز می‌ماند و از این لحظه به ارتباط فریم‌دار ⁨WebSocket⁩ سوییچ می‌کند. برای پروداکشن ⁨wss://⁩ را ترجیح دهید—یعنی روی ⁨TLS⁩—و ⁨ws://⁩ را فقط برای محیط‌های محلی در نظر بگیرید.

اتصال تا وقتی باز می‌ماند که کلاینت یا سرور با فریم ⁨Close⁩ مؤدبانه ببندند، یا شبکه بی‌ادب قطع شود. برای قطعی‌های ناگهانی به ضربان قلب و منطق وصل مجدد نیاز دارید—که جلوتر می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Frames
---

<div class="sc-kicker">Protocol · Framing</div>

# Inside WebSocket Frames

<div class="sc-lead">Lightweight framing: <b>2–14 bytes</b> header vs. <b>500+</b> bytes typical HTTP headers.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<svg viewBox="0 0 440 170" class="sc-svg sc-in" style="--d:.08s">
<rect x="20" y="30" width="120" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="80" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Header</text>
<text x="80" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">2–14 B</text>
<ScArrow :x1="150" :y1="65" :x2="190" :y2="65" color="#93a6bd" :width="2" />
<rect x="200" y="20" width="220" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="310" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Payload</text>
<text x="310" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">text / binary data</text>
<text x="220" y="145" fill="#93a6bd" style="font-size: 12px">Large messages may span multiple frames</text>
</svg>
<div class="sc-grid-2" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.55rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color: #99f6e4; font-weight: 700">Text</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">UTF-8 · typically JSON</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.45rem 0.55rem; border-color: rgba(165,180,252,0.45)">
<div style="font-size: 0.8rem; color: #c7d2fe; font-weight: 700">Binary</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Images · audio · Protobuf</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.45rem 0.55rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color: #fde68a; font-weight: 700">Ping / Pong</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Heartbeats · health checks</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.45rem 0.55rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.8rem; color: #fecaca; font-weight: 700">Close</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Graceful termination</div>
</div>
</div>
</div>
<!--
<div dir="rtl">

بعد از ارتقا، داده داخل ⁨Frame⁩ رد و بدل می‌شود. هدر فریم معمولاً فقط ۲ تا ۱۴ بایت است—در برابر صدها بایت هدر ⁨HTTP⁩ در هر درخواست. همین سربار کم دلیل جذابیت ⁨WebSocket⁩ برای پیام‌های پرتکرار است.

انواع مهم: ⁨Text⁩ با ⁨UTF-8⁩ که معمولاً ⁨JSON⁩ است؛ ⁨Binary⁩ برای تصویر، صوت یا ⁨Protobuf⁩؛ فریم‌های کنترلی ⁨Ping⁩ و ⁨Pong⁩ برای ضربان قلب و سلامت اتصال؛ و ⁨Close⁩ برای پایان مؤدبانه. پیام‌های بزرگ می‌توانند به چند فریم شکسته شوند و مرورگر آن‌ها را دوباره به یک پیام کامل سرهم می‌کند.

فریم‌های کنترلی را جدی بگیرید: بدون ⁨Ping/Pong⁩، لایه‌های میانی و قطعی شبکه را دیر می‌فهمید. و بدون ⁨Close⁩ تمیز، قطعی‌ها اغلب شبیه شکست ناگهانی به نظر می‌رسند.

</div>
-->

---
layout: default
class: sc
section: Single Server
---

<div class="sc-kicker">Architecture · Single Node</div>

# Single-Server Architecture

<div class="sc-lead">Local in-memory map: <code>userId → connection socket</code> — simple, until scale and failure hit.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Alice</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="150" :y1="65" :x2="230" :y2="65" color="#5eead4" :width="2" flow />
<rect x="250" y="20" width="420" height="150" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="460" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">WebSocket Server</text>
<rect x="280" y="70" width="180" height="70" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="370" y="98" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Map</text>
<text x="370" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Alice · Bob → sockets</text>
<rect x="490" y="70" width="150" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="565" y="98" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">DB</text>
<text x="565" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">validate · store</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="670" :y1="65" :x2="750" :y2="65" color="#f4c14a" :width="2" flow />
<rect x="770" y="40" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="820" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Bob</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="160" y="195" width="600" height="32" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="216" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="600">Bottleneck: memory · sockets · FDs · CPU heartbeats · SPOF</text>
</g>
</svg>
<!--
<div dir="rtl">

در مدل تک‌سرور، همه چیز ساده است. یک نگاشت در حافظه دارید: ⁨userId⁩ به سوکت اتصال. آلیس پیام می‌فرستد؛ سرور اعتبارسنجی و ذخیره در دیتابیس می‌کند؛ باب را در نگاشت محلی پیدا می‌کند و فوراً به او پوش می‌دهد. برای نمونه‌ی اولیه عالی است.

ولی سقف عمودی سریع می‌رسد: حافظه برای نگه‌داری سوکت‌ها، محدودیت تعداد سوکت و ⁨File Descriptor⁩، و ⁨CPU⁩ برای ضربان قلب همه‌ی اتصال‌ها. بدتر از آن، یک ⁨Single Point of Failure⁩ دارید—اگر همین ماشین بیفتد، همه قطع می‌شوند.

پس وقتی ترافیک و تحمل خطا مهم شد، باید افقی مقیاس کنید. و همین‌جاست که ⁨WebSocket⁩ از ⁨HTTP⁩ بی‌حالت جدا می‌شود.

</div>
-->

---
layout: default
class: sc
section: Scale-Out
---

<div class="sc-kicker">Scale · Horizontal Reality</div>

# The Challenge of Horizontal Scaling

<div class="sc-lead">Long-lived sockets are pinned. Local maps no longer see every user.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="90" width="90" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="65" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Alice</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="120" :y1="115" :x2="180" :y2="115" color="#5eead4" :width="2" flow />
<rect x="180" y="85" width="120" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="240" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">LB</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="310" :y1="100" :x2="370" :y2="70" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="310" :y1="130" :x2="360" :y2="130" color="#93a6bd" :width="1.4" dashed />
<rect x="370" y="30" width="150" height="80" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="445" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Server 1</text>
<text x="445" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Alice socket ✓</text>
<rect x="370" y="130" width="150" height="60" rx="12" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
<text x="445" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Server 2</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="370" y="210" width="150" height="30" rx="8" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
<text x="445" y="230" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px">Server 3 · Bob ✓</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="310" :y1="225" :x2="170" :y2="225" color="#f4c14a" :width="1.6" dashed />
<rect x="20" y="200" width="90" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="65" y="230" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Bob</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="560" y="80" width="340" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="730" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Routing Dilemma</text>
<text x="730" y="148" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Server 1 has Alice’s message</text>
<text x="730" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">but no local socket for Bob</text>
</g>
</svg>
<!--
<div dir="rtl">

مقیاس افقی ⁨WebSocket⁩ مثل ⁨HTTP⁩ بی‌حالت نیست. لود بالانسر اتصال‌های بلندمدت را بین چند سرور پخش می‌کند، و هر سوکت روی همان سروری که پذیرفته‌اش می‌ماند—یعنی پین می‌شود. آلیس روی سرور ۱ است، باب روی سرور ۳.

حالا معما: آلیس پیام می‌فرستد و سرور ۱ آن را می‌گیرد، ولی سوکت باب روی سرور ۳ است. نگاشت محلی سرور ۱ باب را ندارد. بدون مسیر بین‌سروری، پیام گیرنده را پیدا نمی‌کند.

پس مقیاس‌کردن یعنی حل مسئله‌ی مسیریابی بین سرورها—نه فقط اضافه‌کردن ماشین بیشتر پشت لود بالانسر.

</div>
-->

---
layout: default
class: sc
section: Registry
---

<div class="sc-kicker">Routing · Shared Registry</div>

# Routing Option 1: Shared Connection Registry

<div class="sc-lead">Global lookup <code>userId → serverId</code> — then direct server-to-server forward.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<svg viewBox="0 0 440 210" class="sc-svg sc-in" style="--d:.08s">
<rect x="20" y="20" width="100" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="70" y="47" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server 1</text>
<ScArrow :x1="130" :y1="42" :x2="180" :y2="42" color="#f4c14a" :width="1.8" />
<rect x="190" y="15" width="140" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="260" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Redis</text>
<text x="260" y="56" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">user → server</text>
<ScArrow :x1="260" :y1="80" :x2="260" :y2="110" color="#93a6bd" :width="1.6" />
<ScArrow :x1="70" :y1="75" :x2="70" :y2="150" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="70" :y1="150" :x2="300" :y2="150" color="#5eead4" :width="1.6" dashed />
<rect x="310" y="130" width="110" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="365" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server 3</text>
<text x="220" y="195" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">lookup → direct hop</text>
</svg>
<div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.5rem 0.65rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">High write churn</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Connects · disconnects · multi-tab updates</div>
</div>
<div class="sc-card bad sc-in mt-1" style="--d:.2s; padding: 0.5rem 0.65rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">Stale routing records</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">User already moved; registry still points elsewhere</div>
</div>
<div class="sc-card bad sc-in mt-1" style="--d:.26s; padding: 0.5rem 0.65rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">Direct S2S coupling</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Servers must know how to call each other</div>
</div>
</div>
</div>
<!--
<div dir="rtl">

اولین راه‌حل رایج: یک رجیستری مشترک—مثلاً در ⁨Redis⁩—که ⁨userId⁩ را به ⁨serverId⁩ نگاشت می‌کند. سرور ۱ از ⁨Redis⁩ می‌پرسد باب کجاست، می‌فهمد سرور ۳، و پیام را مستقیم به سرور ۳ فوروارد می‌کند.

روی کاغذ تمیز است؛ در عمل شکننده می‌شود. اتصال و قطع و تب‌های متعدد، نوشتن مداوم روی رجیستری می‌سازند—⁨Write Churn⁩ بالا. رکوردهای کهنه زیاد می‌شوند: کاربر جابه‌جا شده ولی جدول هنوز به سرور قبلی اشاره می‌کند. و سرورها باید مستقیماً همدیگر را صدا بزنند—یعنی کوپلینگ شبکه‌ی سرور-به-سرور.

برای همین تیم‌های پروداکشن معمولاً سراغ الگوی دوم می‌روند: جداسازی با ⁨Pub/Sub⁩.

</div>
-->

---
layout: default
class: sc
section: Pub/Sub
---

<div class="sc-kicker">Routing · Preferred Pattern</div>

# Routing Option 2: Shared Pub/Sub Infrastructure

<div class="sc-lead">Servers decouple via a broker. Zero direct coupling between WebSocket nodes.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="80" height="40" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="60" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Clients</text>
<ScArrow :x1="110" :y1="50" :x2="155" :y2="50" color="#5eead4" :width="1.8" />
<rect x="165" y="25" width="90" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="210" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">LB</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="265" :y1="40" :x2="310" :y2="40" color="#a5b4fc" :width="1.5" />
<ScArrow :x1="265" :y1="55" :x2="310" :y2="55" color="#a5b4fc" :width="1.5" />
<ScArrow :x1="265" :y1="70" :x2="310" :y2="70" color="#a5b4fc" :width="1.5" />
<rect x="320" y="10" width="100" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="370" y="33" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server 1</text>
<rect x="320" y="54" width="100" height="36" rx="8" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
<text x="370" y="77" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server 2</text>
<rect x="320" y="98" width="100" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="370" y="121" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server 3</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="430" :y1="28" :x2="500" :y2="28" color="#f4c14a" :width="1.8" />
<ScArrow :x1="430" :y1="116" :x2="500" :y2="116" color="#f4c14a" :width="1.8" />
<text x="465" y="20" fill="#fde68a" style="font-size: 10px" font-weight="700">publish</text>
<text x="465" y="145" fill="#fde68a" style="font-size: 10px" font-weight="700">subscribe</text>
<rect x="510" y="40" width="200" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="610" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Pub/Sub Broker</text>
<text x="610" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">channel per user / room</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="720" :y1="80" :x2="780" :y2="80" color="#34d399" :width="2" flow />
<rect x="800" y="55" width="100" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="850" y="85" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Bob</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="198" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Server 1 publishes → broker routes → Server 3 (Bob’s channel) pushes</text>
<text x="460" y="218" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Servers never call each other directly</text>
</g>
</svg>
<!--
<div dir="rtl">

الگوی ترجیحی پروداکشن این است: سرورها از طریق یک بروکر پیام با هم حرف می‌زنند، نه مستقیم. سرور ۳ روی کانال باب—یا کانال اتاق—مشترک می‌شود. وقتی سرور ۱ پیام آلیس را می‌گیرد، رویداد را به بروکر ⁨Publish⁩ می‌کند؛ بروکر آن را به مشترکین کانال می‌رساند؛ سرور ۳ به باب پوش می‌دهد.

نتیجه: صفر کوپلینگ مستقیم بین گره‌های ⁨WebSocket⁩. هر سرور فقط به بروکر و به سوکت‌های محلی خودش وابسته است. کانال می‌تواند per-user یا per-room باشد؛ منطق اپ مشخص می‌کند چه کسی چه چیزی را می‌شنود.

این همان معماری استاندارد برای چت و همکاری بلادرنگ در مقیاس است—و انتخاب بروکر، موضوع اسلاید بعد است.

</div>
-->

---
layout: default
class: sc
section: Brokers
---

<div class="sc-kicker">Brokers · Durability Trade-off</div>

# Pub/Sub Broker Selection: Redis vs. Kafka

<div class="sc-lead">Match the broker to your durability and ordering requirements.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.6rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem">Redis Pub/Sub</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fde68a">Transient · fire-and-forget</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Ultra-low latency. Messages are not stored. If Server 3 is not subscribed at publish time, the message is lost.</div>
<svg viewBox="0 0 340 70" class="sc-svg mt-2">
<circle cx="40" cy="35" r="16" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<ScArrow :x1="60" :y1="35" :x2="160" :y2="35" color="#f4c14a" :width="2" />
<text x="110" y="25" text-anchor="middle" fill="#fde68a" style="font-size: 10px">broadcast now</text>
<circle cx="180" cy="35" r="16" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="250" y="40" fill="#fecaca" style="font-size: 11px">no replay</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem">Kafka</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #99f6e4">Durable append-only log</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Offset replay, partitioned scale, ordering. Survives server reboots and temporary disconnections.</div>
<svg viewBox="0 0 340 70" class="sc-svg mt-2">
<rect x="20" y="18" width="220" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="130" y="41" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">log · offset · replay</text>
<text x="270" y="41" fill="#a7f3d0" style="font-size: 11px">durable</text>
</svg>
</div>
</div>
<!--
<div dir="rtl">

دو انتخاب رایج را کنار هم بگذاریم. ⁨Redis Pub/Sub⁩ تأخیر خیلی کم دارد و مدلش گذرا و ⁨Fire-and-Forget⁩ است: پیام ذخیره نمی‌شود. اگر سرور ۳ هنگام ⁨Publish⁩ مشترک نباشد، پیام از دست می‌رود. برای پخش سریع رویدادهای زنده‌ای که تکرارشان حیاتی نیست، اغلب کافی است.

⁨Kafka⁩ لاگ ماندگار و فقط‌الحاقی است: ⁨Offset Replay⁩، مقیاس‌پذیری پارتیشنی، و ترتیب. ری‌بوت سرور یا قطعی موقت را بهتر تحمل می‌کند چون می‌توان از جایی که مانده ادامه داد. توان عملیاتی بالا برای جریان‌های سنگین هم نقطه‌ی قوتش است.

قانون طراحی ساده است: بروکر را با نیاز دوام و ترتیب هماهنگ کنید. هر دو می‌توانند ⁨WebSocket⁩ را تغذیه کنند؛ تفاوت در ازدست‌رفتن در برابر بازپخش است.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations · LB &amp; Draining</div>

# Load Balancing &amp; Connection Draining

<div class="sc-lead">Prefer <code>least-connections</code>. Drain before shutdown — or face a reconnect stampede.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.84rem; color: #99f6e4; font-weight: 700">Balancing: <code>least-connections</code> &gt; round-robin</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">Long-lived sockets skew unevenly under RR</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color: #fde68a; font-weight: 700">Sticky sessions: only for HTTP fallback</div>
<div class="sc-card-sub" style="font-size: 0.72rem; margin-top: 0.2rem">e.g. Socket.IO polling · plain WS already pinned</div>
</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.22s">
<rect x="20" y="25" width="200" height="100" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="120" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">1 · Stop new</text>
<text x="120" y="80" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Deregister from LB</text>
<text x="120" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no fresh sockets</text>
</g>
<ScArrow :x1="230" :y1="75" :x2="270" :y2="75" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.34s">
<rect x="280" y="25" width="220" height="100" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="390" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">2 · Drain</text>
<text x="390" y="80" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Natural close / batched</text>
<text x="390" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Close frames</text>
</g>
<ScArrow :x1="510" :y1="75" :x2="550" :y2="75" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.46s">
<rect x="560" y="25" width="200" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="660" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">3 · Migrate</text>
<text x="660" y="80" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">Clients land on</text>
<text x="660" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">healthy servers</text>
</g>
<ScArrow :x1="770" :y1="75" :x2="810" :y2="75" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.58s">
<rect x="820" y="40" width="80" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="860" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Stop</text>
</g>
</svg>
<!--
<div dir="rtl">

برای بالانس، ⁨Least-Connections⁩ معمولاً از ⁨Round-Robin⁩ برای سوکت‌های بلندمدت بهتر است؛ چون اتصال‌ها عمر طولانی دارند و ⁨RR⁩ می‌تواند توزیع را کج کند. ⁨Sticky Session⁩ فقط وقتی لازم است که به پولینگ ⁨HTTP⁩ برگردید—مثل ⁨Fallback⁩ در ⁨Socket.IO⁩. خود ⁨WebSocket⁩ خالص بعد از برقراری، طبیعی پین شده است.

خطر دیپلوی: خاموشی ناگهانی ده‌ها هزار کلاینت را هم‌زمان قطع می‌کند و ⁨Reconnect Stampede⁩ می‌سازد. ⁨Connection Draining⁩ یعنی اول اتصال جدید نپذیرید، بعد بگذارید کلاینت‌ها طبیعی ببندند یا فریم ⁨Close⁩ را دسته‌ای بفرستید، و بعد امن خاموش کنید. بدون تخلیه، هر رولینگ دیپلوی تبدیل به آزمایش تحمل موج وصل مجدد می‌شود.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Resilience · Stateless Recovery</div>

# Handling Disconnects and Failures

<div class="sc-lead">Disconnects are normal. Keep business state shared — only rebuildable socket handles locally.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="160" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="100" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Client drops</text>
<text x="100" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Wi-Fi · sleep · idle</text>
</g>
<ScArrow :x1="190" :y1="85" :x2="240" :y2="85" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="250" y="40" width="180" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="340" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Reconnect ANY</text>
<text x="340" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">re-auth · re-subscribe</text>
</g>
<ScArrow :x1="440" :y1="85" :x2="490" :y2="85" color="#93a6bd" :width="2" />
<g class="sc-in" style="--d:.32s">
<rect x="500" y="30" width="200" height="110" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="600" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Shared store</text>
<text x="600" y="90" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">history · unread</text>
<text x="600" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">profile · last msg ID</text>
</g>
<ScArrow :x1="710" :y1="85" :x2="760" :y2="85" color="#34d399" :width="2" />
<g class="sc-in" style="--d:.44s">
<rect x="770" y="40" width="130" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="835" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Resume</text>
</g>
<g class="sc-in" style="--d:.52s">
<rect x="120" y="180" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Local memory = sockets only · durable state lives in DB / cache</text>
</g>
</svg>
<!--
<div dir="rtl">

قطع شدن اتصال غیرعادی نیست: تعویض شبکه‌ی موبایل، خواب لپ‌تاپ، تایم‌اوت بی‌کاری. اگر تاریخچه چت، پیام‌های نخوانده، یا اشتراک‌های پایدار را فقط در حافظه‌ی محلی سرور نگه دارید، بعد از وصل مجدد به سرور دیگر همه‌چیز از بین می‌رود.

قانون: سرور نسبت به وضعیت کسب‌وکار بی‌حالت بماند. فقط هندل سوکت‌های قابل‌بازسازی را محلی نگه دارید؛ بقیه‌ی وضعیت حیاتی در دیتابیس یا کش مشترک باشد. کلاینت به هر سروری وصل می‌شود، دوباره احراز هویت می‌کند، دوباره روی کانال‌ها مشترک می‌شود، و از آخرین شناسه‌ی پیام ادامه می‌دهد.

این طراحی است که خوشه را در برابر قطعی و دیپلوی مقاوم می‌کند—نه امید به اینکه همان سوکت تا ابد زنده بماند.

</div>
-->

---
layout: default
class: sc
section: Backoff
---

<div class="sc-kicker">Resilience · Thundering Herd</div>

# Preventing Reconnect Storms: Backoff &amp; Jitter

<div class="sc-lead">Smooth synchronized spikes into a manageable curve.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div>
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color: #fecaca; font-weight: 700">Danger: 1,000,000 clients reconnect at once</div>
</div>
<div class="sc-in mt-2" style="--d:.16s; font-size: 0.72rem">

```text
delay = min(initialDelay * 2^attempt, maxDelay)
finalDelay = delay + random_jitter
```

</div>
<div class="sc-card good sc-in mt-2" style="--d:.24s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color: #a7f3d0; font-weight: 700">Exponential backoff + jitter = smoothed wave</div>
</div>
</div>
<svg viewBox="0 0 440 210" class="sc-svg sc-in" style="--d:.2s">
<text x="20" y="24" fill="#fecaca" style="font-size: 12px" font-weight="700">Synchronized spike</text>
<ScArrow :points="[[20,160],[80,160],[100,40],[120,160],[400,160]]" color="#fb7185" :width="2.2" />
<text x="20" y="195" fill="#99f6e4" style="font-size: 12px" font-weight="700">With jitter</text>
<path d="M20 175 Q80 150 140 130 T260 110 T400 95" fill="none" stroke="#5eead4" stroke-width="2.2" />
</svg>
</div>
<!--
<div dir="rtl">

فرض کنید یک میلیون کلاینت هم‌زمان قطع شوند و همه بلافاصله دوباره وصل شوند. سرورهایی که تازه دارند بالا می‌آیند زیر موج له می‌شوند—همین ⁨Thundering Herd⁩ یا طوفان وصل مجدد است.

⁨Exponential Backoff⁩ فاصله‌ی تلاش را نمایی زیاد می‌کند: ⁨delay = min(initialDelay * 2^attempt, maxDelay)⁩. ولی اگر همه از یک فرمول ثابت استفاده کنند، باز هم هم‌زمان می‌مانند. ⁨Jitter⁩ یک آفست تصادفی اضافه می‌کند: ⁨finalDelay = delay + random_jitter⁩ تا قله‌ها به یک منحنی قابل‌مدیریت صاف شوند.

بدون این دو، خوشه‌ی شما بعد از هر قطعی بزرگ یا دیپلوی بد، دوباره سقوط می‌کند. با آن‌ها، وصل مجدد تدریجی و زنده ماندن سیستم واقعی می‌شود.

</div>
-->

---
layout: default
class: sc
section: Infra
---

<div class="sc-kicker">Infrastructure · Proxies &amp; Timeouts</div>

# Infrastructure &amp; Proxy Requirements

<div class="sc-lead">Every hop must honor <code>Upgrade</code> — and heartbeats must beat the shortest idle timeout.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1 sc-in" style="--d:.08s">
<rect x="20" y="30" width="120" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="80" y="62" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Client</text>
<ScArrow :x1="150" :y1="55" :x2="195" :y2="55" color="#5eead4" :width="2" />
<rect x="205" y="30" width="110" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="260" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">CDN</text>
<ScArrow :x1="325" :y1="55" :x2="370" :y2="55" color="#5eead4" :width="2" />
<rect x="380" y="30" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="450" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Nginx / Envoy</text>
<text x="450" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Upgrade · timeouts</text>
<ScArrow :x1="530" :y1="55" :x2="575" :y2="55" color="#5eead4" :width="2" />
<rect x="585" y="30" width="100" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="635" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">ALB</text>
<ScArrow :x1="695" :y1="55" :x2="740" :y2="55" color="#5eead4" :width="2" />
<rect x="750" y="30" width="150" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="825" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">App Server</text>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.6rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color: #99f6e4; font-weight: 700">Forward Upgrade</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Proxy, CDN, ALB must pass handshake headers</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.5rem 0.6rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color: #fde68a; font-weight: 700">Idle ≈ 60s</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Silent connections get closed by intermediaries</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.5rem 0.6rem; border-color: rgba(165,180,252,0.45)">
<div style="font-size: 0.8rem; color: #c7d2fe; font-weight: 700">App-level ping</div>
<div class="sc-card-sub" style="font-size: 0.7rem; margin-top: 0.2rem">Browsers can’t send raw Ping frames from JS</div>
</div>
</div>
<!--
<div dir="rtl">

مسیر واقعی کلاینت تا اپ اغلب از ⁨CDN⁩، پروکسی معکوس مثل ⁨Nginx⁩ یا ⁨Envoy⁩، و ⁨ALB⁩ می‌گذرد. همه‌ی این لایه‌ها باید دست‌دهی ⁨Upgrade⁩ را بفهمند و هدرها را عبور دهند؛ وگرنه اتصال هرگز به ⁨WebSocket⁩ ارتقا پیدا نمی‌کند.

دوم: تایم‌اوت بی‌کاری. واسطه‌ها اتصال ساکت را می‌بندند—اغلب پیش‌فرض حدود ۶۰ ثانیه. ضربان قلب ⁨Ping/Pong⁩ باید کوتاه‌تر از کوتاه‌ترین تایم‌اوت مسیر باشد. نکته‌ی مرورگر: جاوااسکریپت معمولاً نمی‌تواند فریم خام ⁨Ping⁩ بفرستد؛ پس پینگ سطح اپلیکیشن بفرستید تا مسیر زنده بماند.

تنظیمات ⁨Nginx⁩ برای بافر و تایم‌اوت پروکسی را صریحاً برای سوکت بلندمدت چک کنید. خیلی از «باگ‌های تصادفی قطع شدن» در واقع پروکسی گرسنه‌ی ترافیک است، نه باگ منطق اپ.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision · Right Tool</div>

# Architectural Decision: WebSockets vs. SSE vs. HTTP

<div class="sc-lead">WebSockets add substantial operational and stateful complexity — use them when you need them.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.6rem 0.7rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Plain HTTP</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #bae6fd">Request-response</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Forms · caching · static content · standard APIs</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.62rem">SSE</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">One-way push</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Dashboards · notifications · AI token streaming</div>
</div>
<div class="sc-card good sc-in" style="--d:.24s; padding: 0.6rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem">WebSockets</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #a7f3d0">Bidirectional low-latency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Chat · multiplayer · collaborative editors</div>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.34s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 600">Warning: do not adopt WebSockets for one-way updates or ordinary request-response</div>
</div>
<!--
<div dir="rtl">

حالا انتخاب را زمین‌گیر کنیم تا بیش‌مهندسی نکنید. ⁨HTTP⁩ معمولی برای درخواست-پاسخ استاندارد، کش، فرم، و محتوای ایستا هنوز بهترین ابزار است. ⁨SSE⁩ وقتی عالی است که جریان عمدتاً یک‌طرفه از سرور به کلاینت باشد—داشبورد، نوتیفیکیشن، استریم توکن ⁨AI⁩—با سادگی بیشتر نسبت به سوکت دوطرفه.

⁨WebSocket⁩ وقتی ضروری است که تبادل پرتکرار، دوطرفه، و کم‌تأخیر لازم دارید: چت، بازی چندنفره، ویرایش هم‌زمان. هشدار جدی: پیچیدگی عملیاتی و حالت‌دار بودن آن کم نیست—مسیریابی، ضربان قلب، تخلیه، وصل مجدد، و زیرساخت ⁨Upgrade⁩.

اگر فقط سرور باید به کلاینت بگوید «چیزی عوض شد»، معمولاً ⁨SSE⁩ نصف دردسر عملیاتی را می‌آورد. سوکت را برای نیاز واقعی دوطرفه نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Checklist</div>

# Summary &amp; Architectural Checklist

<div class="sc-lead">From handshake to production scale — remember the operational spine.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">101 Switching Protocols → full-duplex over the same TCP</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">Low-overhead frames for text and binary payloads</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">Pub/sub broker decouples multi-server socket routing</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">Connection draining avoids deployment stampedes</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">Stateless servers + shared state → seamless reconnects</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.42rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.76rem">Exponential backoff + jitter prevents server collapse</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.34s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 0.88rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Are your real-time requirements truly bidirectional, or could an SSE stream solve your problem with half the operational complexity?
</div>
</div>
<!--
<div dir="rtl">

جمع‌بندی مسیر کامل: با ⁨101 Switching Protocols⁩ همان ⁨TCP⁩ به کانال تمام‌دوطرفه تبدیل می‌شود؛ فریم‌های سبک متن و باینری را حمل می‌کنند؛ در مقیاس چندسرور، بروکر ⁨Pub/Sub⁩ مسیریابی سوکت‌ها را از هم جدا می‌کند؛ تخلیه‌ی اتصال از هجوم دیپلوی جلوگیری می‌کند؛ سرورهای بی‌حالت به‌همراه وضعیت مشترک، وصل مجدد تمیز می‌سازند؛ و ⁨Exponential Backoff⁩ با ⁨Jitter⁩ از فروپاشی زیر موج وصل مجدد محافظت می‌کند.

سؤال پایانی را جدی بگیرید: آیا نیاز بلادرنگ شما واقعاً دوطرفه است، یا یک استریم ⁨SSE⁩ همان مسئله را با تقریباً نصف پیچیدگی عملیاتی حل می‌کند؟ اگر پاسخ «دوطرفه و پرتکرار» است، ⁨WebSocket⁩ ابزار درست است—به‌شرطی که ستون‌های عملیاتی‌اش را از روز اول طراحی کنید. ممنون که تا پایان همراه بودید.

</div>
-->
