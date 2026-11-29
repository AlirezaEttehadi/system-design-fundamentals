---
theme: default
title: Latency vs Throughput vs Bandwidth
info: |
  Latency vs Throughput vs Bandwidth — System Design Fundamentals.
  A Persian-narrated educational video explaining how latency, throughput, and bandwidth differ; how they interact; why increasing bandwidth does not necessarily make a system faster; and practical ways to improve each metric.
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
  ogTitle: Latency vs Throughput vs Bandwidth
  ogDescription: Three performance metrics, three different questions
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 49%">
<div class="sc-kicker">System Design Fundamentals · Session 07</div>
<h1 style="font-size: 3.3rem; line-height: 1.04">Latency vs Throughput vs Bandwidth</h1>
<div class="mt-3 text-xl muted leading-snug">Three performance metrics, three different questions.</div>
<div class="mt-4 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Latency</span>
<span style="color: #d5e0ee">How long does one request take?</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Bandwidth</span>
<span style="color: #d5e0ee">How much data could the link carry?</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Throughput</span>
<span style="color: #d5e0ee">How much work is actually completed?</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<!-- Highway body -->
<g class="sc-in" style="--d:.1s">
<rect x="24" y="102" width="432" height="136" rx="16" fill="#101b2b" stroke="#2a3f5c" stroke-width="2" />
<!-- Lane dividers -->
<line x1="36" y1="147" x2="444" y2="147" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="14 10" />
<line x1="36" y1="193" x2="444" y2="193" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="14 10" />
<!-- Lane capacity bracket (Bandwidth) -->
<path d="M12 104 H6 V236 H12" fill="none" stroke="#f4c14a" stroke-width="2.2" />
<text x="240" y="88" text-anchor="middle" fill="#f4c14a" style="font-size: 12.5px" font-weight="700" letter-spacing="0.8">3 LANES = BANDWIDTH (MAX CAPACITY)</text>
</g>
<!-- Cars -->
<g class="sc-in" style="--d:.25s">
<!-- Lane 1 cars -->
<rect x="64" y="114" width="44" height="20" rx="6" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2" />
<rect x="210" y="114" width="44" height="20" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.8" />
<!-- Lane 2 cars -->
<rect x="140" y="160" width="44" height="20" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.8" />
<rect x="304" y="160" width="44" height="20" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.8" />
<!-- Lane 3 car -->
<rect x="245" y="206" width="44" height="20" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.8" />
<!-- Check gate (Throughput) -->
<line x1="382" y1="96" x2="382" y2="244" stroke="#34d399" stroke-width="2.5" stroke-dasharray="5 4" />
<rect x="320" y="256" width="136" height="36" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="388" y="272" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" font-weight="700">THROUGHPUT</text>
<text x="388" y="286" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">Cars passing a point</text>
</g>
<!-- Travel time arrow (Latency) -->
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="64" :y1="52" :x2="420" :y2="52" color="#5eead4" :width="2.4" flow />
<rect x="138" y="22" width="204" height="22" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.4" />
<text x="240" y="37" text-anchor="middle" fill="#99f6e4" style="font-size: 11.5px" font-weight="700">LATENCY: TRAVEL TIME (A → B)</text>
<!-- Footnote -->
<rect x="24" y="302" width="432" height="26" rx="8" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.2" />
<text x="240" y="319" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px" font-weight="600">Improving one metric does not automatically improve the others</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی هفتم از مجموعه‌ی System Design Fundamentals. توی این ویدیو می‌خوایم سراغ سه تا از پرتکرارترین مفاهیم دنیای طراحی سیستم و عملکرد بریم: Latency، Throughput و Bandwidth.

خیلی وقت‌ها توی گفتگوهای روزمره یا حتی جلسات فنی، این سه تا اصطلاح رو به جای هم استفاده می‌کنیم. مثلاً می‌گیم «اینترنت رو قوی‌تر کنیم تا سیستم سریع‌تر بشه»؛ در حالی که شاید اصلاً مشکل از Bandwidth نباشه و مشکل از Latency یا یک bottleneck داخلی باشه.

این سه تا معیار در واقع به سه سؤال کاملاً متفاوت جواب می‌دن:
Latency می‌گه یک درخواست تکی چقدر طول می‌کشه تا بره و کامل بشه.
Bandwidth می‌گه حداکثر ظرفیت انتقال داده در واحد زمان چقدره.
و Throughput می‌گه در عمل چقدر کار توی واحد زمان تکمیل می‌شه.

نکته‌ی کلیدی این جلسه اینه که بهبود دادن یکی از این سه تا، لزوماً باعث بهتر شدن دو تای دیگه نمی‌شه؛ حتی گاهی وقت‌ها بالا بردن یکی می‌تونه دیگری رو بدتر کنه. توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، اول با مثال آشنای بزرگراه این تفاوت رو جا می‌ندازیم، بعد می‌ریم سراغ فرمول‌ها، عددها، تعامل این معیارها با هم، و در نهایت راه‌های عملی بهبود هر کدوم رو بررسی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Analogy
---

<div class="sc-kicker">The Highway Analogy</div>

# One Highway, Three Metrics

<div class="sc-lead">More lanes expand capacity, but they do <b>not</b> necessarily make an individual car arrive sooner.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
<!-- City A -->
<rect x="14" y="64" width="110" height="106" rx="14" fill="rgba(21,35,56,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="69" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="700">City A</text>
<text x="69" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Origin</text>

<!-- City B -->
<rect x="796" y="64" width="110" height="106" rx="14" fill="rgba(21,35,56,0.92)" stroke="#34d399" stroke-width="2" />
<text x="851" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="700">City B</text>
<text x="851" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Destination</text>

<!-- Highway -->
<rect x="136" y="64" width="648" height="106" rx="10" fill="#101b2b" stroke="#2a3f5c" stroke-width="2" />
<line x1="146" y1="99" x2="774" y2="99" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="14 10" />
<line x1="146" y1="135" x2="774" y2="135" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="14 10" />

<!-- Highlighted car -->
<rect x="180" y="72" width="52" height="18" rx="6" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="2" />
<!-- Other cars -->
<rect x="330" y="72" width="48" height="18" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<rect x="255" y="108" width="48" height="18" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<rect x="445" y="108" width="48" height="18" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<rect x="595" y="108" width="48" height="18" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<rect x="385" y="144" width="48" height="18" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
<rect x="530" y="144" width="48" height="18" stroke="#34d399" rx="6" fill="rgba(52,211,153,0.2)" stroke-width="1.6" />

<!-- Latency Callout (top) -->
<g v-click="1">
<ScArrow :x1="136" :y1="34" :x2="784" :y2="34" color="#5eead4" :width="2.4" flow />
<rect x="318" y="8" width="284" height="24" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="460" y="24" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="700">LATENCY = Travel time from City A to City B</text>
</g>

<!-- Bandwidth Callout (left-bottom) -->
<g v-click="2">
<line x1="158" y1="68" x2="158" y2="166" stroke="#f4c14a" stroke-width="3" />
<line x1="152" y1="68" x2="164" y2="68" stroke="#f4c14a" stroke-width="2.2" />
<line x1="152" y1="166" x2="164" y2="166" stroke="#f4c14a" stroke-width="2.2" />
<line x1="158" y1="166" x2="158" y2="196" stroke="#f4c14a" stroke-width="1.6" stroke-dasharray="4 3" />
<rect x="30" y="196" width="258" height="32" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="159" y="216" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">BANDWIDTH = Number of lanes</text>
</g>

<!-- Throughput Callout (right-bottom) -->
<g v-click="3">
<line x1="726" y1="58" x2="726" y2="176" stroke="#34d399" stroke-width="2.6" stroke-dasharray="5 4" />
<line x1="726" y1="176" x2="726" y2="196" stroke="#34d399" stroke-width="1.6" stroke-dasharray="4 3" />
<rect x="576" y="196" width="310" height="32" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="731" y="216" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">THROUGHPUT = Cars arriving per hour</text>
</g>
</svg>

<div v-click="4" class="sc-grid-3 mt-3">
<div class="sc-card" style="padding: 0.7rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="text-xs uppercase tracking-widest gold font-bold">Lanes → Bandwidth</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Maximum traffic the road can theoretically carry.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.95rem; border-color: rgba(52,211,153,0.4)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Cars / Hour → Throughput</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Actual arrivals — drops during jams or roadwork.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.95rem; border-color: rgba(94,234,212,0.4)">
<div class="text-xs uppercase tracking-widest teal font-bold">Travel Time → Latency</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Time for one car to go from City A to City B.</div>
</div>
</div>

<!--
<div dir="rtl">

برای اینکه این سه تا مفهوم هیچ‌وقت توی ذهنمون قاطی نشن، بیاید از مثال بزرگراه بین دو شهر استفاده کنیم.

یک بزرگراه بین شهر A و شهر B در نظر بگیرید:
تعداد لاین‌های این بزرگراه می‌شه Bandwidth. یعنی حداکثر ظرفیتی که جاده می‌تونه هم‌زمان ماشین رد کنه.
تعداد ماشین‌هایی که واقعاً توی یک ساعت به شهر B می‌رسن می‌شه Throughput.
و مدتی که طول می‌کشه یک ماشین تکی از شهر A حرکت کنه و به شهر B برسه می‌شه Latency.

حالا دو تا نتیجه‌ی خیلی مهم از همین مثال ساده می‌گیریم:
اول اینکه اگر بزرگراه رو از دو لاین به هشت لاین گسترش بدیم، یعنی Bandwidth رو چهار برابر کنیم، آیا یک ماشین تکی سریع‌تر از شهر A به شهر B می‌رسه؟ اگر جاده از قبل خلوت بوده باشه، نه! فاصله و محدودیت سرعت همونه، پس Latency یک ماشین تغییری نمی‌کنه.

دوم اینکه Bandwidth همیشه برابر با Throughput نیست. ممکنه بزرگراه ظرفیت خیلی بالایی داشته باشه، اما اگر یک ترافیک سنگین یا عملیات راه‌سازی وسط مسیر باشه، تعداد ماشین‌هایی که واقعاً در ساعت به مقصد می‌رسن، یعنی Throughput، خیلی پایین‌تر از ظرفیت اسمی جاده میاد. توی سیستم‌های کامپیوتری هم دقیقاً همین اتفاق می‌افته.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Latency: Time to Complete a Request</div>

# Understanding Latency

<div class="sc-lead">Latency measures the time for an individual request or data item to travel and complete — usually in <b>ms</b> or <b>µs</b>.</div>

<svg viewBox="0 0 920 225" class="sc-svg mt-1">
<!-- Nodes -->
<ScGlyph kind="user" :x="76" :y="98" :scale="0.88" label="Client" sub="Sends request" :labelSize="13.5" />
<ScGlyph kind="lb" :x="270" :y="98" :scale="0.84" label="Network" sub="Request travel" :labelSize="13.5" />
<ScGlyph kind="app" :x="476" :y="98" :scale="0.88" label="Server" sub="Processing + assembly" :labelSize="13.5" />
<ScGlyph kind="db" :x="690" :y="98" :scale="0.88" label="Database" sub="Query work" :labelSize="13.5" />
<ScGlyph kind="user" :x="852" :y="98" :scale="0.82" state="ok" label="Client" sub="Response received" :labelSize="13.5" />

<!-- Forward arrows -->
<g v-click="1">
<ScArrow :x1="112" :y1="90" :x2="234" :y2="90" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="306" :y1="90" :x2="440" :y2="90" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="512" :y1="90" :x2="654" :y2="90" color="#f4c14a" :width="2.4" flow />
</g>

<!-- Return arrows -->
<g v-click="2">
<ScArrow :x1="654" :y1="110" :x2="512" :y2="110" color="#f4c14a" :width="2.2" dashed />
<ScArrow :x1="512" :y1="126" :x2="818" :y2="126" color="#34d399" :width="2.4" label="Response over network" :ly="20" :labelSize="12" />
</g>

<!-- Total Elapsed Time bracket -->
<g v-click="3">
<line x1="76" y1="184" x2="852" y2="184" stroke="#5eead4" stroke-width="2.8" />
<line x1="76" y1="175" x2="76" y2="193" stroke="#5eead4" stroke-width="2.4" />
<line x1="852" y1="175" x2="852" y2="193" stroke="#5eead4" stroke-width="2.4" />
<rect x="292" y="192" width="344" height="28" rx="9" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.6" />
<text x="464" y="210" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">End-to-End Application Latency (Total Elapsed Time)</text>
</g>
</svg>

<div v-click="4" class="sc-grid-2 mt-3">
<div class="sc-card" style="padding: 0.78rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Network Latency (RTT)</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Time for packets to travel between two points on the network and return.</div>
</div>
<div class="sc-card" style="padding: 0.78rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Application Request Latency</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Network time + server processing + database work + response assembly.</div>
</div>
</div>

<!--
<div dir="rtl">

بیاید حالا هر معیار رو دقیق و مهندسی بررسی کنیم. اول از همه: Latency.

Latency به زبان ساده یعنی زمانی که طول می‌کشه یک داده یا یک درخواست تکی از یک نقطه به نقطه‌ی دیگه برسه و کارش کامل بشه. واحد رایجش میلی‌ثانیه یا ms و توی لایه‌های خیلی سریع‌تر، میکروثانیه یا µs هست.

یه تفکیک مهم اینجا وجود داره: Network Latency یا همون Round-Trip Time (RTT) فقط زمان رفت‌وبرگشت بسته‌ها روی شبکه رو اندازه می‌گیره. اما Application Latency — یعنی چیزی که کاربر واقعاً حس می‌کنه — از لحظه‌ای شروع می‌شه که کلاینت درخواست رو می‌فرسته تا لحظه‌ای که پاسخ کامل رو تحویل می‌گیره.

پس توی Application Latency، فقط زمان شبکه نیست؛ زمان پردازش روی سرور، زمان اجرای کوئری توی دیتابیس، و زمان آماده‌سازی و بسته‌بندی پاسخ هم جمع می‌شن. به همین خاطر ممکنه شبکه‌ی خیلی سریعی داشته باشید، ولی یک کوئری کند توی دیتابیس کل Latency درخواست رو بالا ببره.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Where Network Latency Comes From</div>

# Four Sources of Network Latency

<div class="sc-lead">Every packet pays four distinct delays on the wire — plus connection setup when a connection is new.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<!-- Step 1: Propagation -->
<g v-click="1">
<rect x="12" y="22" width="204" height="148" rx="14" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
<circle cx="42" cy="52" r="14" fill="#5eead4" />
<text x="42" y="57" text-anchor="middle" fill="#071018" style="font-size: 13px" font-weight="800">1</text>
<text x="64" y="57" fill="#99f6e4" style="font-size: 13px" font-weight="700">PROPAGATION</text>
<text x="28" y="92" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Signal travel distance</text>
<text x="28" y="118" fill="#93a6bd" style="font-size: 12.5px">Limited by physics</text>
<text x="28" y="136" fill="#93a6bd" style="font-size: 12.5px">and cable path length</text>
</g>

<!-- Step 2: Transmission -->
<g v-click="2">
<ScArrow :x1="218" :y1="96" :x2="244" :y2="96" color="#6d829b" :width="2.2" />
<rect x="246" y="22" width="204" height="148" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="2" />
<circle cx="276" cy="52" r="14" fill="#f4c14a" />
<text x="276" y="57" text-anchor="middle" fill="#071018" style="font-size: 13px" font-weight="800">2</text>
<text x="298" y="57" fill="#fde68a" style="font-size: 13px" font-weight="700">TRANSMISSION</text>
<text x="262" y="92" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Bits onto the link</text>
<text x="262" y="118" fill="#93a6bd" style="font-size: 12.5px">Time to push message</text>
<text x="262" y="136" fill="#93a6bd" style="font-size: 12.5px">bits onto the wire</text>
</g>

<!-- Step 3: Queuing -->
<g v-click="3">
<ScArrow :x1="452" :y1="96" :x2="478" :y2="96" color="#6d829b" :width="2.2" />
<rect x="480" y="22" width="204" height="148" rx="14" fill="rgba(21,35,56,0.92)" stroke="#fb923c" stroke-width="2" />
<circle cx="510" cy="52" r="14" fill="#fb923c" />
<text x="510" y="57" text-anchor="middle" fill="#071018" style="font-size: 13px" font-weight="800">3</text>
<text x="532" y="57" fill="#fed7aa" style="font-size: 13px" font-weight="700">QUEUING</text>
<text x="496" y="92" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Waiting in buffers</text>
<text x="496" y="118" fill="#93a6bd" style="font-size: 12.5px">Packets wait inside</text>
<text x="496" y="136" fill="#93a6bd" style="font-size: 12.5px">busy router buffers</text>
</g>

<!-- Step 4: Processing -->
<g v-click="4">
<ScArrow :x1="686" :y1="96" :x2="712" :y2="96" color="#6d829b" :width="2.2" />
<rect x="714" y="22" width="194" height="148" rx="14" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="2" />
<circle cx="744" cy="52" r="14" fill="#a5b4fc" />
<text x="744" y="57" text-anchor="middle" fill="#071018" style="font-size: 13px" font-weight="800">4</text>
<text x="766" y="57" fill="#c7d2fe" style="font-size: 13px" font-weight="700">PROCESSING</text>
<text x="730" y="92" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Inspect &amp; forward</text>
<text x="730" y="118" fill="#93a6bd" style="font-size: 12.5px">Devices examine headers</text>
<text x="730" y="136" fill="#93a6bd" style="font-size: 12.5px">and forward packets</text>
</g>

<!-- Extra setup bar -->
<g v-click="5">
<rect x="12" y="184" width="896" height="32" rx="10" fill="rgba(248,113,113,0.1)" stroke="rgba(248,113,113,0.45)" stroke-width="1.6" />
<text x="460" y="204" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">+ New connection setup adds extra round trips: DNS lookup → TCP handshake → TLS handshake</text>
</g>
</svg>

<div v-click="5" class="sc-chips mt-3">
<span class="sc-chip teal">Physics sets the propagation floor</span>
<span class="sc-chip gold">To cut propagation delay, move data closer to users</span>
</div>

<!--
<div dir="rtl">

حالا ببینیم خود Network Latency از کجا میاد. هر بسته‌ای که توی شبکه سفر می‌کنه با چهار منبع تأخیر روبه‌رو می‌شه:

اول: Propagation Delay، یعنی زمانی که طول می‌کشه سیگنال فیزیکی مسافتی رو طی کنه. این بخش مستقیماً به قوانین فیزیک محدوده. مثلاً فاصله‌ی نیویورک تا لندن حدود ۵۶۰۰ کیلومتره. نور توی فیبر نوری با سرعتی حدود ۲۰۰ هزار کیلومتر بر ثانیه حرکت می‌کنه. با این حال چون کابل‌ها خط مستقیم نیستن و مسیرهای واقعی طولانی‌ترن، RTT واقعی بین نیویورک و لندن اغلب حدود ۷۰ تا ۸۰ میلی‌ثانیه درمیاد. شما هرچقدر هم پهنای باند رو زیاد کنید، نمی‌تونید این محدودیت فیزیکی رو بشکنید؛ تنها راه مؤثر برای کم کردنش اینه که داده رو به کاربر نزدیک‌تر کنید.

دوم: Transmission Delay، یعنی زمانی که طول می‌کشه بیت‌های یک پیام روی لینک قرار بگیرن.
سوم: Queuing Delay، یعنی وقتی روترها شلوغ باشن و بسته‌ها توی بافر منتظر نوبت بمونن.
چهارم: Processing Delay، یعنی زمانی که تجهیزات شبکه هدر بسته رو بررسی و مسیرش رو مشخص می‌کنن.

علاوه بر این چهار تا، اگر اتصال جدید باشه، باید هزینه‌ی round tripهای راه‌اندازی مثل DNS، TCP و TLS رو هم بهش اضافه کنید.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Percentiles and Tail Latency</div>

# Why Averages Hide Slow Requests

<div class="sc-lead">Example: <b>98</b> requests finish in <b>50 ms</b>, and <b>2</b> requests take <b>2,000 ms (2 s)</b>.</div>

<svg viewBox="0 0 920 225" class="sc-svg mt-1">
<!-- Axes -->
<line x1="56" y1="176" x2="880" y2="176" stroke="#2a3f5c" stroke-width="2" />
<line x1="56" y1="24" x2="56" y2="176" stroke="#2a3f5c" stroke-width="2" />
<text x="468" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12.5px" font-weight="600">Requests sorted by response time (100 requests)</text>
<text x="38" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" transform="rotate(-90 38 102)">Latency</text>

<!-- 98 fast requests block -->
<rect x="64" y="148" width="760" height="28" rx="4" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="1.8" />
<text x="444" y="166" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">98 requests → 50 ms</text>

<!-- 2 slow requests spike -->
<g v-click="1">
<rect x="828" y="34" width="44" height="142" rx="4" fill="rgba(248,113,113,0.28)" stroke="#f87171" stroke-width="2" />
<text x="850" y="24" text-anchor="middle" fill="#fecaca" style="font-size: 12.5px" font-weight="800">2 reqs: 2 s</text>
</g>

<!-- Average line -->
<g v-click="2">
<line x1="56" y1="132" x2="880" y2="132" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 5" />
<rect x="614" y="104" width="176" height="24" rx="7" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="702" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="700">Average = 89 ms</text>
</g>

<!-- Percentile markers -->
<g v-click="3">
<!-- P50 -->
<line x1="444" y1="136" x2="444" y2="184" stroke="#34d399" stroke-width="2" />
<rect x="404" y="84" width="80" height="24" rx="7" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.4" />
<text x="444" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">P50: 50 ms</text>
<!-- P95 -->
<line x1="784" y1="136" x2="784" y2="184" stroke="#5eead4" stroke-width="2" />
<rect x="742" y="62" width="84" height="24" rx="7" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.4" />
<text x="784" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">P95: 50 ms</text>
<!-- P99 -->
<line x1="850" y1="34" x2="850" y2="184" stroke="#f87171" stroke-width="2" stroke-dasharray="3 3" />
<rect x="676" y="34" width="144" height="24" rx="7" fill="rgba(248,113,113,0.2)" stroke="#f87171" stroke-width="1.6" />
<text x="748" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 12.5px" font-weight="800">P99: 2,000 ms (2 s)</text>
</g>
</svg>

<div v-click="4" class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Average</div>
<div class="sc-big mt-1" style="font-size: 1.9rem">89 <small>ms</small></div>
<div class="sc-card-sub" style="font-size: 0.85rem">Looks acceptable at a glance</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">P50 &amp; P95</div>
<div class="sc-big mt-1" style="font-size: 1.9rem">50 <small>ms</small></div>
<div class="sc-card-sub" style="font-size: 0.85rem">Most requests are fast</div>
</div>
<div class="sc-card bad" style="padding: 0.7rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">P99 (Tail Latency)</div>
<div class="sc-big mt-1" style="font-size: 1.9rem; color: #fecaca">2 <small style="color: #fca5a5">s</small></div>
<div class="sc-card-sub" style="font-size: 0.85rem">Tail latency dominates UX</div>
</div>
</div>

<!--
<div dir="rtl">

یکی از بزرگ‌ترین اشتباه‌ها توی اندازه‌گیری Latency اینه که فقط به میانگین یا Average نگاه کنیم. میانگین خیلی راحت درخواست‌های کند رو پنهان می‌کنه.

این مثال رو ببینید: فرض کنید از ۱۰۰ تا درخواست، ۹۸ تاشون فقط ۵۰ میلی‌ثانیه طول می‌کشن و ۲ تاشون ۲ ثانیه، یعنی ۲۰۰۰ میلی‌ثانیه.
اگر میانگین بگیرید می‌شه ۸۹ میلی‌ثانیه؛ عددی که روی داشبورد کاملاً قابل قبول به نظر می‌رسه! حتی اگر به P50 و P95 نگاه کنید، هر دو ۵۰ میلی‌ثانیه هستن.

اما وقتی می‌رید سراغ P99، عدد ۲ ثانیه خودشو نشون می‌ده. به این بخش انتهایی توزیع می‌گیم Tail Latency. کاربرانی که با اون انتظارهای ۲ ثانیه‌ای روبه‌رو می‌شن، دقیقاً همون‌هایی هستن که حس می‌کنن سیستم کنده و ممکنه صفحه رو ببندن. برای همین توی سیستم‌های واقعی، اندازه‌گیری percentileها مثل P50، P95 و به‌خصوص P99 حیاتی‌ه.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Fan-Out Makes Tail Latency Worse</div>

# Tail Latency Across Many Dependencies

<div class="sc-lead">When a page calls <b>20 services in parallel</b>, it waits for the <b>slowest</b> call to finish.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
<!-- Page request -->
<ScGlyph kind="user" :x="76" :y="122" :scale="0.9" label="Page Load" sub="Waits for all 20" :labelSize="13.5" />

<!-- Fan-out arrows to services -->
<ScArrow :x1="112" :y1="106" :x2="262" :y2="34" color="#5eead4" :width="2" />
<ScArrow :x1="112" :y1="114" :x2="262" :y2="82" color="#5eead4" :width="2" />
<ScArrow :x1="112" :y1="122" :x2="262" :y2="130" color="#5eead4" :width="2" />
<ScArrow :x1="112" :y1="130" :x2="262" :y2="178" color="#f87171" :width="2.4" flow />
<ScArrow :x1="112" :y1="138" :x2="262" :y2="220" color="#5eead4" :width="2" />

<!-- Service timeline bars -->
<rect x="270" y="22" width="140" height="24" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.6" />
<text x="284" y="38" fill="#99f6e4" style="font-size: 12px" font-weight="700">Service 1 · fast</text>

<rect x="270" y="70" width="165" height="24" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.6" />
<text x="284" y="86" fill="#99f6e4" style="font-size: 12px" font-weight="700">Service 2 · fast</text>

<text x="335" y="134" fill="#93a6bd" style="font-size: 16px" font-weight="700">· · ·  17 more fast services  · · ·</text>

<!-- Slow service bar -->
<g v-click="1">
<rect x="270" y="166" width="446" height="26" rx="6" fill="rgba(248,113,113,0.24)" stroke="#f87171" stroke-width="2.2" />
<text x="284" y="183" fill="#fecaca" style="font-size: 12.5px" font-weight="800">Service 18 · SLOW TAIL CALL (blocks the whole page)</text>
</g>

<rect x="270" y="208" width="152" height="24" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.6" />
<text x="284" y="224" fill="#99f6e4" style="font-size: 12px" font-weight="700">Service 20 · fast</text>

<!-- Page ready line -->
<g v-click="2">
<line x1="716" y1="16" x2="716" y2="236" stroke="#f87171" stroke-width="2.4" stroke-dasharray="6 4" />
<rect x="734" y="88" width="174" height="68" rx="14" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2" />
<text x="821" y="114" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Page Ready</text>
<text x="821" y="136" text-anchor="middle" fill="#fca5a5" style="font-size: 12px" font-weight="600">Delayed by slowest call</text>
</g>
</svg>

<div v-click="3" class="sc-card mt-2" style="padding: 0.8rem 1.15rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="flex items-center justify-between gap-4">
<div>
<div class="text-xs uppercase tracking-widest gold font-bold">Compounding Tail Risk</div>
<div class="mt-0.5 text-base" style="color: var(--sc-ink)">
If each of <b>20</b> parallel calls independently has a <b>1%</b> chance of being slow, <b>nearly 1 in 5</b> page loads may hit a slow call.
</div>
</div>
<span class="sc-chip bad" style="flex: none">More fan-out → more tail exposure</span>
</div>
</div>

<!--
<div dir="rtl">

شاید با خودتون بگید «۱ درصد درخواست کند که خیلی کمه، ۹۹ درصد کاربرا سریع کارشون انجام می‌شه!» اما توی معماری‌های مدرن که یک صفحه به چندین سرویس وابسته‌ست، این عدد ۱ درصد خیلی سریع بزرگ می‌شه.

فرض کنید باز شدن یک صفحه به ۲۰ تا سرویس مختلف به صورت موازی درخواست می‌فرسته و صفحه تا وقتی همه‌شون جواب ندن کامل نمی‌شه؛ یعنی منتظر کندترین سرویس می‌مونه.
اگر هر کدوم از این ۲۰ تا سرویس به طور مستقل فقط ۱ درصد احتمال داشته باشه که کند بشه، احتمال اینکه حداقل یکی از اون ۲۰ تا کند باشه و کل صفحه رو معطل کنه، تقریباً به ۱ از هر ۵ بار بارگذاری صفحه می‌رسه!

پس هرچقدر fan-out یا تعداد وابستگی‌های یک درخواست بیشتر بشه، سیستم بیشتر در معرض Tail Latency قرار می‌گیره و یک مشکل کوچیک در P99 تک‌تک سرویس‌ها، توی سطح کل صفحه کاملاً به چشم کاربر میاد.

</div>
-->

---
layout: default
class: sc
section: Bandwidth & Throughput
---

<div class="sc-kicker">Bandwidth: Maximum Capacity</div>

# Understanding Bandwidth

<div class="sc-lead">Bandwidth is the <b>maximum</b> data a link can carry per unit time — typically measured in <b>Mbps</b> or <b>Gbps</b>.</div>

<svg viewBox="0 0 920 225" class="sc-svg mt-1">
<!-- Pipe / Link gauge -->
<rect x="28" y="34" width="520" height="116" rx="18" fill="#101b2b" stroke="#f4c14a" stroke-width="2.4" />
<text x="52" y="64" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1">LINK CAPACITY CEILING</text>
<!-- Capacity bar -->
<rect x="52" y="80" width="472" height="32" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<rect x="52" y="80" width="472" height="32" rx="8" fill="url(#bwGrad)" opacity="0.55" />
<defs>
<linearGradient id="bwGrad" x1="0" y1="0" x2="1" y2="0">
<stop offset="0%" stop-color="#f4c14a" stop-opacity="0.35" />
<stop offset="100%" stop-color="#f4c14a" stop-opacity="0.85" />
</linearGradient>
</defs>
<text x="288" y="101" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="800">1 Gbps (1,000,000,000 bits / second)</text>
<text x="52" y="136" fill="#93a6bd" style="font-size: 12.5px">Theoretical maximum — not actual delivered rate or request speed</text>

<!-- Conversion box -->
<g v-click="1">
<ScArrow :x1="554" :y1="92" :x2="594" :y2="92" color="#f4c14a" :width="2.6" />
<rect x="598" y="24" width="298" height="136" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="747" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="800" letter-spacing="1">BITS VS BYTES</text>
<text x="747" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="700" class="sc-mono">1 byte = 8 bits</text>
<line x1="628" y1="98" x2="866" y2="98" stroke="#2a3f5c" stroke-width="1.5" />
<text x="747" y="124" text-anchor="middle" fill="#f4c14a" style="font-size: 19px" font-weight="800" class="sc-mono">1 Gbps ≈ 125 MB/s</text>
<text x="747" y="146" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">(theoretical maximum)</text>
</g>

<!-- Units row -->
<g v-click="2">
<rect x="28" y="174" width="420" height="40" rx="10" fill="rgba(244,193,74,0.09)" stroke="rgba(244,193,74,0.4)" stroke-width="1.5" />
<text x="238" y="199" text-anchor="middle" fill="#fde68a" style="font-size: 13.5px" font-weight="700">Network speeds use bits (Mbps, Gbps)</text>
<rect x="476" y="174" width="420" height="40" rx="10" fill="rgba(94,234,212,0.09)" stroke="rgba(94,234,212,0.4)" stroke-width="1.5" />
<text x="686" y="199" text-anchor="middle" fill="#99f6e4" style="font-size: 13.5px" font-weight="700">File sizes use bytes (KB, MB, GB)</text>
</g>
</svg>

<!--
<div dir="rtl">

حالا بریم سراغ معیار دوم: Bandwidth.
Bandwidth یعنی حداکثر حجم داده‌ای که یک لینک شبکه می‌تونه توی واحد زمان حمل کنه. واحدهای رایجش Mbps و Gbps هستن.

یک نکته‌ی خیلی مهم که توی محاسبات همیشه باید حواسمون بهش باشه تفاوت بیت و بایته: سرعت‌های شبکه بر حسب بیت بیان می‌شن (با b کوچیک مثل Gbps)، اما حجم فایل‌ها بر حسب بایت (با B بزرگ مثل MB و GB). چون هر بایت ۸ بیته، یک لینک ۱ گیگابیت بر ثانیه، یعنی 1 Gbps، از نظر تئوری حداکثر حدود ۱۲۵ مگابایت بر ثانیه (125 MB/s) ظرفیت داره.

تأکید مهم اینجاست: Bandwidth فقط یک سقف ظرفیتی و یک قابلیت حداکثریه. نه نشون می‌ده الان واقعاً چقدر داده داره منتقل می‌شه، و نه نشون می‌ده یک درخواست تکی چقدر سریع به مقصد می‌رسه.

</div>
-->

---
layout: default
class: sc
section: Bandwidth & Throughput
---

<div class="sc-kicker">Throughput: Actual Completed Work</div>

# Understanding Throughput

<div class="sc-lead">Throughput measures <b>work actually completed</b> per unit time — and network throughput is usually below bandwidth.</div>

<svg viewBox="0 0 920 205" class="sc-svg mt-1">
<!-- Ceiling bar -->
<rect x="24" y="20" width="872" height="104" rx="16" fill="#101b2b" stroke="#2a3f5c" stroke-width="2" />
<!-- Bandwidth ceiling line -->
<line x1="48" y1="54" x2="872" y2="54" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="8 6" />
<text x="868" y="44" text-anchor="end" fill="#fde68a" style="font-size: 12.5px" font-weight="800">BANDWIDTH CEILING (Maximum Capacity)</text>

<!-- Actual throughput fill -->
<g v-click="1">
<rect x="48" y="68" width="620" height="36" rx="8" fill="rgba(52,211,153,0.24)" stroke="#34d399" stroke-width="2" />
<text x="358" y="91" text-anchor="middle" fill="#a7f3d0" style="font-size: 14.5px" font-weight="800">ACTUAL THROUGHPUT (Successfully Completed Work)</text>
<!-- Gap annotation -->
<rect x="678" y="68" width="194" height="36" rx="8" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.5" stroke-dasharray="4 4" />
<text x="775" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Overhead &amp; Losses</text>
</g>

<!-- Why below bandwidth chips -->
<g v-click="2">
<rect x="24" y="142" width="276" height="46" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="162" y="169" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Protocol Overhead</text>

<rect x="322" y="142" width="276" height="46" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="460" y="169" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Retransmissions</text>

<rect x="620" y="142" width="276" height="46" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="758" y="169" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Congestion Control</text>
</g>
</svg>

<div v-click="3" class="sc-grid-2 mt-3">
<div class="sc-card good" style="padding: 0.78rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Network Throughput</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Useful data successfully delivered per second across the link.</div>
</div>
<div class="sc-card" style="padding: 0.78rem 1rem; border-color: rgba(165,180,252,0.45)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #c7d2fe">Application Throughput</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Measured in <b>requests/s</b>, <b>transactions/s</b>, or <b>messages/s</b>.</div>
</div>
</div>

<!--
<div dir="rtl">

معیار سوم، Throughput هست؛ یعنی کاری که واقعاً توی واحد زمان تکمیل می‌شه.

توی لایه‌ی شبکه، Throughput یعنی مقدار داده‌ی مفیدی که با موفقیت در هر ثانیه تحویل داده می‌شه. توی لایه‌ی اپلیکیشن هم معمولاً با واحدهایی مثل requests per second، transactions per second یا messages per second اندازه‌گیری می‌شه.

یه نکته‌ی خیلی مهم اینه که Network Throughput تقریباً همیشه از Bandwidth در دسترس پایین‌تره. چرا؟ چون بخشی از ظرفیت لینک صرف protocol overhead (مثل هدرهای TCP و IP) می‌شه، گاهی بسته‌ها گم می‌شن و نیاز به retransmission یا ارسال مجدد هست، و مکانیزم‌های congestion control برای جلوگیری از شلوغی بیش از حد، سرعت ارسال رو محدود می‌کنن. پس Bandwidth سقفه و Throughput نتیجه‌ی واقعی.

</div>
-->

---
layout: default
class: sc
section: Bandwidth & Throughput
---

<div class="sc-kicker">The Bottleneck Sets the Limit</div>

# Throughput Follows the Bottleneck

<div class="sc-lead">Overall system throughput is often determined by the <b>biggest bottleneck</b> — which may not be the network.</div>

<svg viewBox="0 0 920 225" class="sc-svg mt-1">
<!-- Network Stage -->
<rect x="20" y="42" width="230" height="136" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="lb" :x="135" :y="92" :scale="0.82" labelPos="none" />
<text x="135" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Network Link</text>
<text x="135" y="160" text-anchor="middle" fill="#5eead4" style="font-size: 14px" font-weight="800" class="sc-mono">10 Gbps ≈ 1,250 MB/s</text>

<!-- Arrow 1 -->
<ScArrow :x1="254" :y1="110" :x2="338" :y2="110" color="#5eead4" :width="3.4" flow />

<!-- Server Stage -->
<rect x="344" y="42" width="210" height="136" rx="16" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="2" />
<ScGlyph kind="app" :x="449" :y="92" :scale="0.82" labelPos="none" />
<text x="449" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Server</text>
<text x="449" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Receives &amp; writes</text>

<!-- Arrow 2 (narrowed) -->
<ScArrow :x1="558" :y1="110" :x2="642" :y2="110" color="#f87171" :width="2.2" flow />

<!-- Disk Bottleneck -->
<g v-click="1">
<rect x="648" y="22" width="252" height="176" rx="16" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2.6" />
<rect x="708" y="34" width="132" height="22" rx="11" fill="rgba(248,113,113,0.25)" stroke="#f87171" stroke-width="1.4" />
<text x="774" y="49" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="800" letter-spacing="1">BOTTLENECK</text>
<ScGlyph kind="storage" :x="774" :y="96" :scale="0.84" state="hot" labelPos="none" />
<text x="774" y="144" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Disk Storage</text>
<text x="774" y="168" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800" class="sc-mono">200 MB/s max</text>
<text x="774" y="186" text-anchor="middle" fill="#fca5a5" style="font-size: 11.5px">Caps overall write throughput</text>
</g>
</svg>

<div v-click="2" class="sc-card mt-2" style="padding: 0.78rem 1.1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Other Common Throughput Limiters</div>
<div class="sc-chips mt-2">
<span class="sc-chip">CPU</span>
<span class="sc-chip">Memory</span>
<span class="sc-chip">Disk / I/O</span>
<span class="sc-chip">Connection Pools</span>
<span class="sc-chip">Lock Contention</span>
</div>
</div>

<!--
<div dir="rtl">

یک اصل اساسی توی طراحی سیستم اینه که Throughput کل سیستم معمولاً توسط بزرگ‌ترین گلوگاه یا bottleneck تعیین می‌شه، و این گلوگاه خیلی وقت‌ها اصلاً شبکه نیست.

این مثال رو ببینید: فرض کنید یک لینک شبکه‌ی ۱۰ گیگابیتی دارید که حدود ۱۲۵۰ مگابایت بر ثانیه ظرفیت داره، اما دیسکی که قراره داده‌ها روش نوشته بشن فقط ۲۰۰ مگابایت بر ثانیه سرعت نوشتن داره. اینجاست که هرچقدر هم شبکه سریع باشه، نمی‌تونه دیسک رو وادار کنه سریع‌تر بنویسه! پس Throughput نوشتن کل سیستم روی همون ۲۰۰ مگابایت بر ثانیه قفل می‌شه.

غیر از دیسک و I/O، گلوگاه‌های دیگه‌ای مثل CPU، حافظه یا Memory، محدودیت تعداد connectionها، و contention یا رقابت روی قفل‌ها هم می‌تونن سقف Throughput رو مشخص کنن. پس قبل از ارتقای شبکه، همیشه باید ببینید گلوگاه واقعی کجاست.

</div>
-->

---
layout: default
class: sc
section: How They Interact
---

<div class="sc-kicker">Which Factor Dominates?</div>

# Small Requests vs Large Transfers

<div class="sc-card mt-1" style="padding: 0.72rem 1.15rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="text-xs uppercase tracking-widest gold font-bold">Approximate Transfer Time</div>
<div class="big-formula mt-1" style="color: var(--sc-ink); font-size: 1.25rem">
Transfer Time ≈ Network Latency + Data Size / Bandwidth
</div>
</div>

<div class="sc-grid-2 mt-3">
<!-- Small request -->
<div v-click="1" class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(94,234,212,0.5)">
<div class="flex items-center justify-between">
<span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">1 KB API Call · 1 Gbps</span>
<span class="text-xs font-bold teal">LATENCY DOMINATES</span>
</div>
<svg viewBox="0 0 400 128" class="sc-svg mt-3">
<!-- RTT bar -->
<text x="0" y="18" fill="#99f6e4" style="font-size: 12.5px" font-weight="700">RTT (Network Latency)</text>
<rect x="0" y="26" width="380" height="26" rx="6" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="1.8" />
<text x="190" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="800" class="sc-mono">50 ms (50,000 µs)</text>
<!-- Transmission bar -->
<text x="0" y="76" fill="#fde68a" style="font-size: 12.5px" font-weight="700">Data Transmission (1 KB @ 1 Gbps)</text>
<rect x="0" y="84" width="6" height="26" rx="2" fill="#f4c14a" />
<text x="18" y="101" fill="#fde68a" style="font-size: 13px" font-weight="800" class="sc-mono">≈ 8 µs (tiny sliver!)</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.9rem">Upgrading bandwidth barely changes total time.</div>
</div>

<!-- Large transfer -->
<div v-click="2" class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(244,193,74,0.5)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">10 GB Backup · 1 Gbps</span>
<span class="text-xs font-bold gold">BANDWIDTH DOMINATES</span>
</div>
<svg viewBox="0 0 400 128" class="sc-svg mt-3">
<!-- RTT bar -->
<text x="0" y="18" fill="#99f6e4" style="font-size: 12.5px" font-weight="700">RTT (Network Latency)</text>
<rect x="0" y="26" width="6" height="26" rx="2" fill="#5eead4" />
<text x="18" y="43" fill="#99f6e4" style="font-size: 13px" font-weight="800" class="sc-mono">50 ms (0.05 s)</text>
<!-- Transmission bar -->
<text x="0" y="76" fill="#fde68a" style="font-size: 12.5px" font-weight="700">Data Transfer (10 GB @ 125 MB/s)</text>
<rect x="0" y="84" width="380" height="26" rx="6" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="1.8" />
<text x="190" y="101" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="800" class="sc-mono">≈ 80 seconds</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.9rem">More bandwidth directly shrinks transfer time.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا سؤال کلیدی: چرا زیاد کردن Bandwidth همیشه سیستم رو سریع‌تر نمی‌کنه؟ جوابش توی این فرمول تقریبی و خیلی کاربردیه:
زمان انتقال تقریباً برابره با Network Latency به‌علاوه‌ی حجم داده تقسیم بر Bandwidth.

بیاید این فرمول رو روی دو تا کار کاملاً متفاوت روی یک لینک ۱ گیگابیتی (1 Gbps) تست کنیم:

مثال اول: یک فراخوانی API کوچیک به حجم ۱ کیلوبایت (1 KB) با RTT برابر ۵۰ میلی‌ثانیه.
قرار دادن ۱ کیلوبایت روی لینک ۱ گیگابیتی فقط حدود ۸ میکروثانیه طول می‌کشه! در مقایسه با ۵۰ میلی‌ثانیه (یعنی ۵۰ هزار میکروثانیه)، اون ۸ میکروثانیه عملاً هیچ‌ه. اینجا Latency کاملاً مسلطه؛ اگر لینک رو ۱۰ برابر هم قوی‌تر کنید، کاربر تقریباً هیچ تغییری حس نمی‌کنه.

مثال دوم: انتقال یک بکاپ ۱۰ گیگابایتی روی همون لینک ۱ گیگابیتی (حدود ۱۲۵ مگابایت بر ثانیه).
اینجا انتقال داده حدود ۸۰ ثانیه طول می‌کشه، در حالی که ۵۰ میلی‌ثانیه‌ی RTT در برابر ۸۰ ثانیه ناچیزه. پس برای انتقال‌های بزرگ، Bandwidth عامل تعیین‌کننده‌ست و ارتقاش واقعاً زمان انتقال رو کم می‌کنه.

</div>
-->

---
layout: default
class: sc
section: How They Interact
---

<div class="sc-kicker">TCP Window and Bandwidth-Delay Product</div>

# Why High Latency Can Leave Bandwidth Unused

<div class="sc-lead">TCP limits unacknowledged data in flight using a <b>window</b> — if the window is too small, a fast link sits idle waiting for ACKs.</div>

<svg viewBox="0 0 920 208" class="sc-svg mt-1">
<!-- Sender & Receiver -->
<ScGlyph kind="app" :x="68" :y="98" :scale="0.82" label="Sender" :labelSize="13" />
<ScGlyph kind="app" :x="852" :y="98" :scale="0.82" label="Receiver" :labelSize="13" />

<!-- Link pipe -->
<rect x="122" y="34" width="676" height="128" rx="14" fill="#101b2b" stroke="#2a3f5c" stroke-width="2" />
<text x="460" y="24" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">HIGH-CAPACITY, HIGH-LATENCY PIPE (1 Gbps · 100 ms RTT)</text>

<!-- Small TCP window packets -->
<g v-click="1">
<rect x="142" y="52" width="110" height="36" rx="8" fill="rgba(248,113,113,0.24)" stroke="#f87171" stroke-width="2" />
<text x="197" y="74" text-anchor="middle" fill="#fecaca" style="font-size: 12.5px" font-weight="800">64 KB Window</text>
<!-- Idle space -->
<rect x="262" y="52" width="516" height="36" rx="8" fill="rgba(147,166,189,0.06)" stroke="#2a3f5c" stroke-width="1.5" stroke-dasharray="6 5" />
<text x="520" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 12.5px" font-weight="600">Unused capacity while sender waits for ACKs</text>
</g>

<!-- ACK return -->
<ScArrow :x1="780" :y1="112" :x2="142" :y2="112" color="#5eead4" :width="2" dashed label="ACKs return after 1 RTT (100 ms)" :ly="-8" :labelSize="12" />

<!-- BDP full pipe -->
<g v-click="2">
<rect x="142" y="128" width="636" height="24" rx="6" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="1.8" />
<text x="460" y="144" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">BDP = 1 Gbps × 100 ms ≈ 12.5 MB needed in flight to fill the link</text>
</g>
</svg>

<div v-click="3" class="sc-grid-2 mt-2">
<div class="sc-card bad" style="padding: 0.78rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">TCP Throughput Cap</div>
<div class="sc-mono text-base font-bold mt-1" style="color: var(--sc-ink)">≈ TCP Window / RTT</div>
<div class="sc-card-sub" style="font-size: 0.9rem">64 KB ÷ 100 ms ≈ <b>640 KB/s</b> (about <b>5 Mbps</b>)</div>
</div>
<div class="sc-card good" style="padding: 0.78rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Bandwidth-Delay Product (BDP)</div>
<div class="sc-mono text-base font-bold mt-1" style="color: var(--sc-ink)">BDP = Bandwidth × RTT</div>
<div class="sc-card-sub" style="font-size: 0.9rem">1 Gbps × 100 ms → about <b>12.5 MB</b> in flight</div>
</div>
</div>

<!--
<div dir="rtl">

یه تعامل خیلی جالب و مهم بین Latency و Bandwidth توی پروتکل TCP اتفاق می‌افته: Latency بالا می‌تونه کاری کنه که بخش بزرگی از Bandwidth شما اصلاً استفاده نشه!

TCP برای کنترل ارسال، یک پنجره یا TCP Window داره که مشخص می‌کنه فرستنده چقدر داده می‌تونه بفرسته قبل از اینکه تاییدیه یا ACK بگیره. بنابراین سقف تقریبی Throughput یک اتصال TCP می‌شه TCP Window تقسیم بر RTT.

بیاید عدد بذاریم: اگر TCP Window برابر ۶۴ کیلوبایت باشه و RTT برابر ۱۰۰ میلی‌ثانیه، حداکثر سرعت می‌شه ۶۴ کیلوبایت تقسیم بر ۰.۱ ثانیه، یعنی حدود ۶۴۰ کیلوبایت بر ثانیه یا تقریباً ۵ مگابیت بر ثانیه — حتی اگر لینک شما ۱ گیگابیتی باشه!

اینجاست که مفهوم Bandwidth-Delay Product یا BDP میاد وسط: BDP برابره با Bandwidth ضربدر RTT. برای یک لینک ۱ گیگابیتی با RTT صدمیلی‌ثانیه‌ای، BDP حدود ۱۲.۵ مگابایت می‌شه؛ یعنی برای اینکه لوله کامل پر بشه، باید حدود ۱۲.۵ مگابایت داده هم‌زمان در حال حرکت روی شبکه باشه. خوشبختانه TCP مدرن می‌تونه از پنجره‌های بزرگ‌تر و پویا استفاده کنه، و برای بعضی انتقال‌های بزرگ، استفاده از چند اتصال موازی هم کمک می‌کنه ظرفیت لینک بهتر پر بشه.

</div>
-->

---
layout: default
class: sc
section: How They Interact
---

<div class="sc-kicker">Little's Law Inside a Service</div>

# Latency, Throughput, and Concurrency

<div class="sc-card mt-1" style="padding: 0.68rem 1.15rem; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div class="text-xs uppercase tracking-widest teal font-bold">Little's Law</div>
<div class="big-formula mt-0.5" style="color: var(--sc-ink); font-size: 1.25rem">
Requests in Progress (Concurrency) = Throughput × Latency
</div>
</div>

<svg viewBox="0 0 920 198" class="sc-svg mt-2">
<!-- Incoming rate -->
<rect x="16" y="42" width="178" height="106" rx="14" fill="rgba(21,35,56,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="105" y="78" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="800" letter-spacing="0.8">INCOMING</text>
<text x="105" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" class="sc-mono">1,000 req/s</text>
<text x="105" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Steady arrival rate</text>

<ScArrow :x1="198" :y1="95" :x2="254" :y2="95" color="#7dd3fc" :width="2.6" flow />

<!-- Growing queue -->
<g v-click="2">
<rect x="260" y="34" width="186" height="122" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" stroke-dasharray="6 4" />
<text x="353" y="58" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">GROWING QUEUE</text>
<ScGlyph kind="queue" :x="353" :y="98" :scale="0.78" state="hot" labelPos="none" />
<text x="353" y="142" text-anchor="middle" fill="#fca5a5" style="font-size: 11.5px" font-weight="600">Extra wait raises latency</text>
</g>

<ScArrow :x1="450" :y1="95" :x2="504" :y2="95" color="#f4c14a" :width="2.6" flow />

<!-- Service pool -->
<rect x="510" y="24" width="394" height="146" rx="16" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="2" />
<text x="707" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="800" letter-spacing="0.8">SERVICE WORKER / CONNECTION POOL (LIMIT: 200)</text>

<!-- Healthy row -->
<g v-click="1">
<rect x="524" y="62" width="366" height="42" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.6" />
<text x="538" y="81" fill="#a7f3d0" style="font-size: 12px" font-weight="800">At 200 ms latency:</text>
<text x="538" y="97" fill="#eaf0f8" style="font-size: 11px" class="sc-mono">1,000 req/s × 0.2 s = 200 concurrent (fits)</text>
</g>

<!-- Degraded row -->
<g v-click="2">
<rect x="524" y="114" width="366" height="44" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.8" />
<text x="538" y="133" fill="#fecaca" style="font-size: 12px" font-weight="800">At 1 s latency:</text>
<text x="538" y="149" fill="#eaf0f8" style="font-size: 11px" class="sc-mono">1,000 req/s × 1 s = 1,000 needed (overflows 200!)</text>
</g>
</svg>

<div v-click="3" class="sc-chips mt-2">
<span class="sc-chip bad">Slower requests hold threads &amp; connections longer</span>
<span class="sc-chip gold">Fixed pools turn a latency spike into a queue cascade</span>
</div>

<!--
<div dir="rtl">

حالا بریم داخل خود یک سرویس و ببینیم Latency و Throughput چطور از طریق همزمانی یا Concurrency به هم گره می‌خورن. این رابطه رو Little's Law توضیح می‌ده:
تعداد درخواست‌های در حال اجرا (requests in progress) برابره با Throughput ضربدر Latency.

بیاید با عدد ببینیم چه اتفاقی می‌افته. فرض کنید سرویستون ۱۰۰۰ درخواست در ثانیه می‌گیره و هر درخواست ۲۰۰ میلی‌ثانیه طول می‌کشه. طبق Little's Law، به طور هم‌زمان ۲۰۰ درخواست در حال اجرا دارید: ۱۰۰۰ ضربدر ۰.۲ می‌شه ۲۰۰.

حالا فرض کنید یک مشکل باعث می‌شه Latency هر درخواست بشه ۱ ثانیه. برای حفظ همون ۱۰۰۰ درخواست در ثانیه، حالا به ۱۰۰۰ درخواست هم‌زمان نیاز دارید! اما اگر سرویس شما فقط یک thread pool یا connection pool با سقف ۲۰۰ تا داشته باشه، بقیه‌ی درخواست‌ها پشت صف می‌مونن. صف رشد می‌کنه، انتظار بیشتر می‌شه، و یک کندی ساده تبدیل به یک بحران آبشاری می‌شه.

از همین قانون برای capacity planning هم استفاده می‌کنیم: مثلاً برای ۵۰۰۰ درخواست در ثانیه با Latency برابر ۲۰ میلی‌ثانیه، به طور متوسط حدود ۱۰۰ درخواست هم‌زمان در حال اجرا خواهید داشت.

</div>
-->

---
layout: default
class: sc
section: How They Interact
---

<div class="sc-kicker">Latency and Throughput Trade-offs</div>

# Batching and Utilization

<div class="sc-grid-2 mt-2" style="gap: 1.1rem">
<!-- Left: Batching -->
<div v-click="1" class="sc-card" style="padding: 1rem 1.15rem">
<div class="flex items-center justify-between">
<span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">Trade-off 1</span>
<span class="text-xs font-bold teal">BATCHING</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.25rem">Higher Throughput, Added Wait</div>
<div class="sc-card-sub" style="font-size: 0.94rem">Grouping items reduces per-item overhead, but individual items wait while a batch fills.</div>

<svg viewBox="0 0 400 120" class="sc-svg mt-3">
<!-- Items waiting -->
<rect x="6" y="18" width="136" height="84" rx="10" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="74" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 11.5px" font-weight="700">Wait for batch</text>
<rect x="20" y="48" width="22" height="22" rx="4" fill="#5eead4" opacity="0.7" />
<rect x="48" y="48" width="22" height="22" rx="4" fill="#5eead4" opacity="0.7" />
<rect x="76" y="48" width="22" height="22" rx="4" fill="#5eead4" opacity="0.7" />
<rect x="104" y="48" width="22" height="22" rx="4" fill="#5eead4" opacity="0.3" stroke="#5eead4" stroke-dasharray="3 2" />
<text x="74" y="90" text-anchor="middle" fill="#fca5a5" style="font-size: 11px" font-weight="700">+ Latency</text>

<ScArrow :x1="148" :y1="60" :x2="206" :y2="60" color="#34d399" :width="2.4" flow />

<!-- Batch sent -->
<rect x="212" y="24" width="180" height="72" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2" />
<text x="302" y="54" text-anchor="middle" fill="#a7f3d0" style="font-size: 13.5px" font-weight="800">1 Batch Sent</text>
<text x="302" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Higher Throughput</text>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip sc-mono" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">Kafka: linger.ms / batch.size</span>
<span class="sc-chip" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">DB Group Commit</span>
</div>
</div>

<!-- Right: Utilization curve -->
<div v-click="2" class="sc-card" style="padding: 1rem 1.15rem">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">Trade-off 2</span>
<span class="text-xs font-bold" style="color: #fecaca">UTILIZATION</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.25rem">Latency Spikes Near Capacity</div>
<div class="sc-card-sub" style="font-size: 0.94rem">Higher utilization builds queues; latency rises sharply as you approach saturation.</div>

<svg viewBox="0 0 400 148" class="sc-svg mt-2">
<!-- Axes -->
<line x1="42" y1="120" x2="380" y2="120" stroke="#2a3f5c" stroke-width="2" />
<line x1="42" y1="14" x2="42" y2="120" stroke="#2a3f5c" stroke-width="2" />
<text x="210" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px" font-weight="600">Utilization (%)</text>
<text x="16" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px" transform="rotate(-90 16 70)">Latency</text>

<!-- Danger zone -->
<rect x="296" y="14" width="84" height="106" fill="rgba(248,113,113,0.12)" />
<text x="338" y="30" text-anchor="middle" fill="#fecaca" style="font-size: 10.5px" font-weight="800">SATURATION</text>

<!-- Queueing curve -->
<path d="M 46 112 Q 190 110, 265 96 T 335 58 T 366 18" fill="none" stroke="#f4c14a" stroke-width="3" stroke-linecap="round" />
<!-- Markers -->
<circle cx="198" cy="107" r="4.5" fill="#34d399" />
<text x="198" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">50%</text>
<circle cx="296" cy="84" r="4.5" fill="#f4c14a" />
<text x="296" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 10px">80%</text>
<circle cx="336" cy="56" r="4.5" fill="#fb923c" />
<text x="336" y="132" text-anchor="middle" fill="#fed7aa" style="font-size: 10px">90%</text>
<circle cx="362" cy="24" r="5" fill="#f87171" />
<text x="364" y="132" text-anchor="middle" fill="#fecaca" style="font-size: 10px">95%</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.88rem">Keep spare capacity and scale <b>before</b> saturation.</div>
</div>
</div>

<!--
<div dir="rtl">

خیلی وقت‌ها بین Latency و Throughput یک trade-off مستقیم وجود داره. دو تا نمونه‌ی کلاسیکش Batching و Utilization هستن.

اول Batching: وقتی درخواست‌ها یا پیام‌ها رو دسته‌بندی می‌کنیم و یکجا می‌فرستیم، سربار هر آیتم کم می‌شه و Throughput بالا می‌ره. نمونه‌هاش تنظیمات linger.ms و batch.size توی Kafka producer یا group commit توی دیتابیس‌هاست. اما هزینه‌ش چیه؟ آیتم‌هایی که زودتر رسیدن باید منتظر بمونن تا batch پر بشه؛ پس Latency می‌تونه بیشتر بشه.

دوم Utilization: وقتی یک سیستم رو نزدیک به سقف ظرفیتش اجرا می‌کنید، صف‌ها سریع تشکیل می‌شن و Latency به شکل خیلی تندی بالا می‌ره. توی یک مدل صف ساده‌ی آموزشی (که فقط برای درک شکل منحنی‌ه، چون سیستم‌های واقعی متفاوتن)، نسبت زمان انتظار به زمان پردازش در ۵۰ درصد استفاده حدود ۱ برابره، در ۸۰ درصد حدود ۴ برابر، در ۹۰ درصد حدود ۹ برابر، و در ۹۵ درصد به حدود ۱۹ برابر می‌رسه!
پیام کلیدی شکل این منحنی‌ه: همیشه ظرفیت خالی نگه دارید و قبل از رسیدن به اشباع، سیستم رو scale کنید.

</div>
-->

---
layout: default
class: sc
section: Optimization
---

<div class="sc-kicker">Improving Latency</div>

# How to Reduce Latency

<div class="sc-lead">Attack the sources of delay: shorten distance, cut round trips, and move work off the critical path.</div>

<svg viewBox="0 0 920 156" class="sc-svg mt-1">
<!-- Before -->
<rect x="14" y="10" width="892" height="58" rx="12" fill="rgba(248,113,113,0.08)" stroke="rgba(248,113,113,0.4)" stroke-width="1.6" />
<text x="30" y="44" fill="#fecaca" style="font-size: 12.5px" font-weight="800" letter-spacing="0.8">BEFORE</text>
<rect x="116" y="24" width="84" height="30" rx="8" fill="#152338" stroke="#7dd3fc" stroke-width="1.5" />
<text x="158" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="204" :y1="39" :x2="344" :y2="39" color="#f87171" :width="2" label="Far origin + many RTTs" :ly="-8" :labelSize="11" />
<rect x="350" y="24" width="110" height="30" rx="8" fill="#152338" stroke="#a5b4fc" stroke-width="1.5" />
<text x="405" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700">Far Origin</text>
<ScArrow :x1="464" :y1="39" :x2="564" :y2="39" color="#f87171" :width="2" label="Sequential" :ly="-8" :labelSize="11" />
<rect x="570" y="24" width="126" height="30" rx="8" fill="#152338" stroke="#f4c14a" stroke-width="1.5" />
<text x="633" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700">Slow Queries</text>
<ScArrow :x1="700" :y1="39" :x2="756" :y2="39" color="#f87171" :width="2" />
<rect x="762" y="24" width="128" height="30" rx="8" fill="#152338" stroke="#fb923c" stroke-width="1.5" />
<text x="826" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700">Sync Extras</text>

<!-- After -->
<g v-click="1">
<rect x="14" y="84" width="892" height="62" rx="12" fill="rgba(52,211,153,0.08)" stroke="rgba(52,211,153,0.45)" stroke-width="1.8" />
<text x="30" y="119" fill="#a7f3d0" style="font-size: 12.5px" font-weight="800" letter-spacing="0.8">AFTER</text>
<rect x="116" y="99" width="84" height="32" rx="8" fill="#152338" stroke="#7dd3fc" stroke-width="1.5" />
<text x="158" y="119" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="204" :y1="115" :x2="274" :y2="115" color="#34d399" :width="2.4" flow />
<rect x="280" y="99" width="150" height="32" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.8" />
<text x="355" y="119" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">CDN / Nearby Region</text>
<ScArrow :x1="434" :y1="115" :x2="494" :y2="115" color="#34d399" :width="2.4" flow />
<rect x="500" y="99" width="144" height="32" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="572" y="119" text-anchor="middle" fill="#fecdd3" style="font-size: 12px" font-weight="800">Cache + Parallel</text>
<ScArrow :x1="648" :y1="115" :x2="718" :y2="115" color="#d8b4fe" :width="2" dashed label="Async" :ly="-8" :labelSize="11" />
<rect x="724" y="99" width="166" height="32" rx="8" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="807" y="119" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Queue Non-Critical</text>
</g>
</svg>

<div v-click="2" class="sc-grid-3 mt-3" style="gap: 0.75rem">
<div class="sc-card" style="padding: 0.68rem 0.9rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Distance &amp; Cache</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Use <b>CDN</b>, multi-region deployments, and cache frequently accessed data.</div>
</div>
<div class="sc-card" style="padding: 0.68rem 0.9rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Round Trips &amp; Flow</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Reduce round trips, reuse connections, parallelize independent calls, queue non-critical work.</div>
</div>
<div class="sc-card" style="padding: 0.68rem 0.9rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Work &amp; Tail Safety</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Optimize queries &amp; processing; watch <b>P99</b> and set <b>timeouts</b> for dependencies.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا که می‌دونیم Latency از کجا میاد، ببینیم چطور کمش کنیم. هر تکنیک دقیقاً یکی از منابع تأخیر رو هدف می‌گیره:

اول، برای کم کردن propagation delay، داده رو به کاربر نزدیک‌تر کنید: از CDN و استقرار multi-region استفاده کنید.
دوم، داده‌های پرتکرار رو کش کنید تا اصلاً نیازی به رفتن سراغ دیتابیس یا محاسبه‌ی مجدد نباشه.
سوم، تعداد round tripها رو کم کنید: اتصال‌ها رو reuse کنید تا هر بار هزینه‌ی handshake ندید، و از پروتکل‌های جدیدتر مثل TLS 1.3 و HTTP/3 استفاده کنید که برای برقراری اتصال به round tripهای کمتری نیاز دارن. همچنین فراخوانی‌های مستقل رو به جای پشت‌سرهم، به صورت موازی اجرا کنید.
چهارم، کارهای غیرحیاتی رو از مسیر پاسخ‌دهی جدا کنید و بفرستید توی queue تا کاربر معطلشون نشه.
پنجم، خود پردازش و کوئری‌های دیتابیس رو بهینه کنید.
و ششم، همیشه حواستون به P99 باشه و برای وابستگی‌ها timeout بذارید تا یک سرویس کند کل درخواست رو قفل نکنه.

</div>
-->

---
layout: default
class: sc
section: Optimization
---

<div class="sc-kicker">Improving Throughput &amp; Bandwidth Efficiency</div>

# Improve Throughput; Send Less Data

<div class="sc-lead">Scale processing capacity to raise <b>throughput</b>, and shrink payloads to make better use of <b>bandwidth</b>.</div>

<div class="sc-grid-2 mt-2" style="gap: 1.1rem">
<!-- Throughput column -->
<div v-click="1" class="sc-card good" style="padding: 1rem 1.2rem">
<div class="flex items-center justify-between">
<span class="sc-chip good" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">More Completed Work</span>
<span class="text-xs font-bold" style="color: #a7f3d0">THROUGHPUT</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.3rem">Add &amp; Smooth Processing Capacity</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Horizontal scaling &amp; partitioning</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Parallel processing</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Batching work to amortize overhead</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Queues to absorb traffic spikes</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Connection pooling</li>
</ul>
</div>

<!-- Bandwidth efficiency column -->
<div v-click="2" class="sc-card" style="padding: 1rem 1.2rem; border-color: rgba(244,193,74,0.48); background: rgba(244,193,74,0.07)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.8rem; padding: 0.16rem 0.65rem">Use Links Well</span>
<span class="text-xs font-bold gold">BANDWIDTH EFFICIENCY</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.3rem">Send Less Data Over the Wire</div>
<ul class="sc-list mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Compress responses</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Omit unnecessary fields from payloads</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Paginate large result sets</li>
<li class="item" style="font-size: 1.02rem; padding: 0.48rem 0.85rem 0.48rem 2.2rem !important">Serve static files through a CDN</li>
</ul>
</div>
</div>

<!--
<div dir="rtl">

برای بهبود Throughput و استفاده‌ی بهتر از Bandwidth، دو دسته‌ی متفاوت از کارها رو انجام می‌دیم: یکی اضافه کردن ظرفیت پردازش، و دیگری کم کردن حجم داده‌ای که روی شبکه می‌فرستیم.

برای بالا بردن Throughput:
از horizontal scaling و partitioning استفاده می‌کنیم تا بار بین چند نود تقسیم بشه. پردازش موازی و batching سربار رو کم می‌کنن. connection pooling از هزینه‌ی مداوم ساختن اتصال‌های جدید جلوگیری می‌کنه. و خیلی مهم: استفاده از queueها باعث می‌شه موج‌های ناگهانی ترافیک جذب بشن و consumerها بتونن کار رو با یک نرخ پایدار و قابل مدیریت پردازش کنن.

اما برای استفاده‌ی بهینه از Bandwidth، خیلی وقت‌ها به جای خرید لینک بزرگ‌تر، بهتره داده‌ی کمتری بفرستیم: پاسخ‌ها رو فشرده کنیم، فیلدهای اضافی رو از payload حذف کنیم، نتایج بزرگ رو صفحه‌بندی یا paginate کنیم، و فایل‌های استاتیک رو از طریق CDN تحویل بدیم تا بار از روی origin برداشته بشه.

</div>
-->

---
layout: default
class: sc
section: Priorities
---

<div class="sc-kicker">Which Metric Matters Most?</div>

# Match the Metric to the Workload

<div class="sc-lead">Priorities depend on what users or jobs need — many user-facing systems require <b>both</b> low latency and high throughput.</div>

<div class="sc-card mt-2" style="padding: 0.65rem 1rem">
<table class="sc-table">
<thead>
<tr>
<th style="width: 34%">Workload</th>
<th style="width: 30%">Primary Metric</th>
<th>Why It Matters</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td>Trading Platform / Multiplayer Game</td>
<td><span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.16rem 0.65rem">Latency</span></td>
<td>Immediate response determines outcome and feel</td>
</tr>
<tr v-click="2">
<td>Data Pipeline / Nightly Backup</td>
<td><span class="sc-chip good" style="font-size: 0.85rem; padding: 0.16rem 0.65rem">Throughput</span></td>
<td>Total volume completed in the job window matters most</td>
</tr>
<tr v-click="3">
<td>Video Streaming</td>
<td><span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.16rem 0.65rem">Bandwidth + Throughput</span></td>
<td>Sustained high-rate delivery keeps playback smooth</td>
</tr>
<tr v-click="4">
<td>Most User-Facing Apps</td>
<td><span class="sc-chip" style="font-size: 0.85rem; padding: 0.16rem 0.65rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Latency + Throughput</span></td>
<td>Fast individual requests under peak concurrent load</td>
</tr>
</tbody>
</table>
</div>

<div v-click="5" class="sc-card mt-3" style="padding: 0.8rem 1.15rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.08)">
<div class="flex items-center justify-between gap-4">
<div>
<div class="text-xs uppercase tracking-widest gold font-bold">Example Service Target</div>
<div class="mt-0.5 text-lg font-bold sc-mono" style="color: var(--sc-ink)">
P99 &lt; 200 ms <span class="muted" style="font-family: inherit; font-weight: 500">while handling</span> 10,000 requests/s
</div>
</div>
<span class="sc-chip gold" style="flex: none">Pair latency &amp; load targets</span>
</div>
</div>

<!--
<div dir="rtl">

اینجا یک سؤال مهم پیش میاد: توی طراحی یک سیستم واقعی، کدوم معیار از همه مهم‌تره؟ جوابش اینه که کاملاً به نوع workload و نیاز کاربر بستگی داره.

توی یک پلتفرم معاملاتی یا یک بازی آنلاین چندنفره، Latency اولویت اوله؛ چون حتی چند ده میلی‌ثانیه تأخیر مستقیماً روی نتیجه و تجربه‌ی کاربری اثر می‌ذاره.
توی یک data pipeline یا بکاپ شبانه، Throughput مهم‌تره؛ برامون مهم نیست یک رکورد تکی چقدر سریع می‌ره، بلکه مهمه کل حجم داده توی بازه‌ی زمانی مشخص تموم بشه.
توی استریم ویدیو، Bandwidth و Throughput هر دو حیاتی هستن تا ویدیو بدون قطع و وصل و با نرخ پایدار به دست کاربر برسه.

اما توی اغلب اپلیکیشن‌های کاربرمحور، به هر دو نیاز دارید: هم Latency پایین برای هر درخواست تکی، و هم Throughput کافی زیر بار اوج. به همین خاطر اهداف عملکردی واقعی معمولاً دوتایی تعریف می‌شن؛ مثلاً: P99 زیر ۲۰۰ میلی‌ثانیه، در حالی که سیستم داره ۱۰ هزار درخواست در ثانیه رو پردازش می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>

# Diagnose the Real Performance Limit

<div class="sc-grid-3 mt-1" style="gap: 0.85rem">
<div v-click="1" class="sc-card" style="padding: 0.82rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="text-xs uppercase tracking-widest teal font-bold">Latency</div>
<div class="sc-card-title mt-1" style="font-size: 1.15rem">Time for one request</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Measure percentiles (P50, P95, P99); watch tail latency.</div>
</div>

<div v-click="2" class="sc-card" style="padding: 0.82rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="text-xs uppercase tracking-widest gold font-bold">Bandwidth</div>
<div class="sc-card-title mt-1" style="font-size: 1.15rem">Maximum capacity</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Theoretical link ceiling; bit/byte units matter.</div>
</div>

<div v-click="3" class="sc-card good" style="padding: 0.82rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Throughput</div>
<div class="sc-card-title mt-1" style="font-size: 1.15rem">Work actually completed</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Often capped by the biggest bottleneck, not the network.</div>
</div>
</div>

<div v-click="4" class="sc-grid-2 mt-3" style="gap: 0.85rem">
<div class="sc-card" style="padding: 0.78rem 1.05rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Small, Chatty Requests</div>
<div class="mt-1 text-base font-semibold" style="color: var(--sc-ink)">Reduce latency, distance, and round trips.</div>
</div>
<div class="sc-card" style="padding: 0.78rem 1.05rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Large Data Transfers</div>
<div class="mt-1 text-base font-semibold" style="color: var(--sc-ink)">Improve bandwidth, TCP windowing, and throughput.</div>
</div>
</div>

<div v-click="5" class="sc-card mt-3" style="padding: 0.95rem 1.25rem; border-color: rgba(244,193,74,0.58); background: rgba(244,193,74,0.1)">
<div class="text-xs uppercase tracking-widest gold font-bold">Start Every Performance Investigation With</div>
<div class="mt-1 text-2xl leading-snug font-bold" style="color: var(--sc-ink)">
"What becomes the bottleneck first?"
</div>
</div>

<!--
<div dir="rtl">

بیایید همه‌ی نکات جلسه‌ی هفتم رو سریع جمع‌بندی کنیم:

Latency زمان انجام یک درخواست تکی‌ه.
Bandwidth حداکثر ظرفیت انتقال داده در واحد زمانه.
و Throughput کاریه که واقعاً در واحد زمان تکمیل می‌شه.

یادتون باشه که همیشه به جای میانگین، سراغ percentileها برید و حواستون به Tail Latency باشه. قبل از اینکه هر بهینه‌سازی‌ای انجام بدید، اول گلوگاه واقعی رو پیدا کنید؛ چون برای درخواست‌های کوچیک باید روی کم کردن Latency و round tripها تمرکز کنید، و برای انتقال‌های حجیم روی Bandwidth و Throughput.

در نهایت، هر وقت خواستید عملکرد یک سیستم رو تحلیل یا بهینه کنید، کار رو با این سؤال شروع کنید:
«اول از همه چه چیزی تبدیل به bottleneck می‌شه؟»

ممنون که تا پایان جلسه‌ی هفتم همراه بودید.

</div>
-->
