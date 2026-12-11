---
theme: default
title: Message Queues
info: |
  Message Queues: Async Work Between Producers and Consumers —
  System Design Fundamentals, Session 39.
  A Persian-narrated educational video covering producer–queue–consumer,
  queue vs pub/sub, message lifecycle and acknowledgments, redelivery and
  duplicates, competing consumers, prefetch, load leveling for traffic spikes,
  backlog monitoring, poison messages and DLQs, ordering caveats and message
  groups, message design, and when queues fit.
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
duration: 10min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Message Queues
  ogDescription: Async Work Between Producers and Consumers
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 39</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Message Queues:<br><span style="color:#99f6e4">Slow Work Should Not Block Uploads</span></h1>
<div class="mt-3 text-base muted leading-snug">Transcoding, thumbnails, and content checks take time — do not tie them to the user’s request.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Producer</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Queue</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Consumer</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Timeouts</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="100" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="90" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">User</text>
<text x="90" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">uploads video</text>
<ScArrow :x1="140" :y1="58" :x2="200" :y2="58" color="#fb7185" :width="2.2" />
<rect x="212" y="20" width="180" height="76" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="302" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Request waits on</text>
<text x="302" y="70" text-anchor="middle" fill="#fda4af" style="font-size: 12px">transcode · thumbs · checks</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="40" y="130" width="110" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="95" y="156" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Long waits</text>
<rect x="165" y="130" width="110" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="220" y="156" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Timeouts</text>
<rect x="290" y="130" width="110" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="345" y="156" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Overload</text>
</g>
<g class="sc-in" style="--d:.36s">
<line x1="30" y1="196" x2="410" y2="196" stroke="#2a3f5c" />
<text x="220" y="222" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Better: accept upload, finish heavy work later</text>
<rect x="70" y="240" width="120" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="130" y="266" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Fast response</text>
<rect x="230" y="240" width="140" height="42" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="300" y="266" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Background jobs</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام، خوش اومدید. جلسه‌ی سی‌ونهم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨Message Queues⁩. چطور کار سنگین رو از مسیر درخواست کاربر جدا کنیم.

فرض کنید کاربر ویدیو آپلود می‌کنه. تبدیل فرمت، ساخت ⁨Thumbnail⁩، و بررسی محتوا ممکنه طول بکشه. اگه همه‌ی این کار‌ها رو به همون درخواست کاربر گره بزنید، کاربر منتظر می‌مونه، احتمال ⁨Timeout⁩ بالا می‌ره، سرور زیر بار شکننده می‌شه، و خود درخواست شکننده می‌مونه.

تو حدود ده دقیقه الگوی ⁨Producer–Queue–Consumer⁩، فرق صف با ⁨Pub/Sub⁩، چرخه‌ی عمر پیام، ⁨Acknowledgment⁩ و ⁨Redelivery⁩، مقیاس با چند ⁨Worker⁩، جذب موج ترافیک، ⁨Dead-Letter Queue⁩، محدودیت‌های ترتیب، و طراحی پیام رو مرور می‌کنیم. فقط توی مرز‌هایی که منبع درس مشخص کرده.

</div>
-->

---
layout: default
class: sc
section: Pattern
---

<div class="sc-kicker">Pattern · Producer → Queue → Consumer</div>

# The Producer–Queue–Consumer Pattern

<div class="sc-lead">A message queue is a buffer between producers and consumers. The broker runs the queue.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="160" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="110" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Producer</text>
<text x="110" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">sends task message</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="190" :y1="140" :x2="270" :y2="140" color="#d8b4fe" :width="2.6" flow />
<text x="230" y="122" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">enqueue</text>
<rect x="290" y="70" width="280" height="140" rx="18" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="430" y="108" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Message Queue</text>
<text x="430" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">stores the message</text>
<rect x="330" y="150" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<rect x="385" y="150" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<rect x="440" y="150" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<rect x="495" y="150" width="40" height="28" rx="5" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" stroke-dasharray="4 3" />
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="570" :y1="140" :x2="650" :y2="140" color="#34d399" :width="2.6" flow />
<text x="610" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">deliver</text>
<rect x="670" y="90" width="210" height="100" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="775" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Consumer</text>
<text x="775" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">process · acknowledge</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="220" y="240" width="480" height="44" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="268" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Broker = the system that hosts and runs the queue</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Message Queue⁩ یه بافر بین ⁨Producer⁩ و ⁨Consumer⁩ه. ⁨Producer⁩ یه پیام کار می‌فرسته. صف اون رو نگه می‌داره. ⁨Worker⁩ یا ⁨Consumer⁩ پیام رو می‌گیره، کار رو انجام می‌ده و تأیید می‌کنه.

به سیستمی که صف رو می‌زبانی و اجرا می‌کنه ⁨Broker⁩ می‌گیم. این جداسازی اجازه می‌ده فرستنده منتظر اتمام کار سنگین نمونه، و مصرف‌کننده با سرعت خودش پیش بره.

</div>
-->

---
layout: default
class: sc
section: Contrast
---

<div class="sc-kicker">Contrast · Queue vs Pub/Sub</div>

# Queue vs. Pub/Sub

<div class="sc-lead">Queues distribute each message to one consumer. Pub/Sub gives every subscriber its own copy.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="230" y="28" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Queue — work distribution</text>
<rect x="40" y="50" width="110" height="54" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="95" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<ScArrow :x1="150" :y1="77" :x2="210" :y2="77" color="#d8b4fe" :width="2.2" flow />
<rect x="230" y="48" width="140" height="58" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="300" y="82" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Queue</text>
<ScArrow :x1="575" :y1="104" :x2="300" :y2="130" color="#34d399" :width="2" flow />
<ScArrow :x1="575" :y1="104" :x2="785" :y2="170" color="#34d399" :width="2" flow />
<text x="300" y="162" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">one message → one worker</text>
<rect x="70" y="180" width="100" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="120" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Worker A</text>
<rect x="190" y="180" width="100" height="50" rx="10" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-dasharray="4 3" />
<text x="240" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Worker B</text>
<rect x="310" y="180" width="100" height="50" rx="10" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-dasharray="4 3" />
<text x="360" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Worker C</text>
<text x="230" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Workers compete; only one processes each message</text>
</g>
<g class="sc-in" style="--d:.22s">
<line x1="460" y1="40" x2="460" y2="280" stroke="#2a3f5c" />
<text x="690" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Pub/Sub — fan-out</text>
<rect x="520" y="50" width="110" height="54" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="575" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Publisher</text>
<ScArrow :x1="630" :y1="77" :x2="690" :y2="77" color="#5eead4" :width="2.2" flow />
<rect x="710" y="48" width="150" height="58" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="785" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic</text>
<ScArrow :points="[[745,106],[745,145],[570,145],[570,170]]" color="#7dd3fc" :width="1.8" flow />

<ScArrow :points="[[825,106],[825,145],[875,145],[875,170]]" color="#7dd3fc" :width="1.8" flow />
<rect x="520" y="170" width="100" height="46" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="570" y="198" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub A</text>
<rect x="735" y="170" width="100" height="46" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="785" y="198" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub B</text>
<rect x="850" y="170" width="50" height="46" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="875" y="198" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">…</text>
<text x="690" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Each subscriber gets its own copy</text>
</g>
</svg>
<!--
<div dir="rtl">

توی صف، هر پیام رو یه ⁨Consumer⁩ پردازش می‌کنه. حتی اگه چند ⁨Worker⁩ برای گرفتن پیام رقابت کنن. این برای توزیع کاره.

توی ⁨Pub/Sub⁩ هر ⁨Subscriber⁩ نسخه‌ی خودش رو می‌گیره. خلاصه: صف کار رو پخش می‌کنه. ⁨Pub/Sub⁩ چند سرویس مستقل رو از یه رویداد آگاه می‌کنه. این دو تا رو با هم قاطی نکنید.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Lifecycle · Delivery &amp; Ack</div>

# The Life of a Message

<div class="sc-lead">Store durably, hide while in flight, remove only after acknowledgment.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="40" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="85" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<text x="85" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">1 · sends</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="150" :y1="75" :x2="210" :y2="75" color="#d8b4fe" :width="2.2" flow />
<rect x="230" y="30" width="200" height="90" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="330" y="62" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Broker</text>
<text x="330" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">2 · stores durably</text>
<text x="330" y="106" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">disk / replicas</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="230" :y1="95" :x2="150" :y2="95" color="#f4c14a" :width="2" dashed />
<text x="190" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">3 · confirm</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<ScArrow :x1="430" :y1="75" :x2="500" :y2="75" color="#34d399" :width="2.2" flow />
<rect x="520" y="30" width="180" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="610" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="610" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">4 · receives</text>
<text x="610" y="106" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">5 · temporarily hidden</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="740" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="815" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">6 · process</text>
<ScArrow :x1="700" :y1="75" :x2="740" :y2="75" color="#a5b4fc" :width="2" flow />
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="200" y="170" width="520" height="110" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="210" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">7 · Acknowledge → message removed</text>
<text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Example: Amazon SQS deletes the message on acknowledgment</text>
<ScArrow :x1="610" :y1="120" :x2="610" :y2="170" color="#5eead4" :width="2" dashed />
</g>
</svg>
<!--
<div dir="rtl">

چرخه‌ی عمر پیام رو مرحله‌به‌مرحله ببینید. ⁨Producer⁩ می‌فرسته. ⁨Broker⁩ بادوام ذخیره می‌کنه، مثلاً روی دیسک یا با ⁨Replica⁩ها. بعد دریافت رو تأیید می‌کنه. ⁨Consumer⁩ پیام رو می‌گیره. پیام موقتاً پنهان می‌شه تا بقیه همون رو برندارن. کار انجام می‌شه. با ⁨Acknowledgment⁩ پیام از صف حذف می‌شه.

مثال منبع درس: توی ⁨Amazon SQS⁩ با تأیید، پیام حذف می‌شه. این مراحل کمک می‌کنن کار گم نشه. ولی هنوز باید با تحویل تکراری کنار بیاین. اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Failure
---

<div class="sc-kicker">Failure · Redelivery &amp; Duplicates</div>

# Failure, Redelivery, and Duplicates

<div class="sc-lead">Crash before ack → message returns. Work may already be done — processing must tolerate repeats.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="140" y="78" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Queue</text>
<text x="140" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">message in flight</text>
<ScArrow :x1="240" :y1="85" :x2="320" :y2="85" color="#34d399" :width="2.2" flow />
<rect x="340" y="40" width="220" height="90" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="450" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Consumer A</text>
<text x="450" y="100" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">crashes before ack</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="40" y="160" width="520" height="64" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="300" y="188" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">SQS: visibility timeout expires → message visible again</text>
<text x="300" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RabbitMQ: connection closes → message can be requeued</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :points="[[240,100],[280,130],[560,130],[620,85]]" color="#d8b4fe" :width="2.2" dashed flow />
<rect x="620" y="40" width="250" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="745" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Consumer B</text>
<text x="745" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">receives same message</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="580" y="160" width="300" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="730" y="200" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Possible duplicate work</text>
<text x="730" y="228" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">A may have finished before crash</text>
<text x="730" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Consumers must tolerate repeats</text>
</g>
</svg>
<!--
<div dir="rtl">

اگه ⁨Consumer⁩ قبل از ⁨Acknowledgment⁩ از کار بیفته، پیام برمیگرده. توی ⁨SQS⁩ با تموم شدن ⁨Visibility Timeout⁩ پیام دوباره دیده می‌شه. توی ⁨RabbitMQ⁩ با بسته شدن اتصال ⁨Consumer⁩، پیام می‌تونه دوباره وارد صف بشه. بعد ⁨Consumer⁩ دیگه‌ای همون پیام رو می‌گیره.

نکته‌ی مهم: ممکنه کار قبل از کرش تموم شده باشه. پس ⁨Redelivery⁩ می‌تونه پردازش تکراری بسازه. مصرف‌کننده باید تحمل تحویل مکرر رو داشته باشه. کار باید برای تکرار امن باشه.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scale · Competing Consumers</div>

# Competing Consumers and Scaling

<div class="sc-lead">Many workers read one queue in parallel. Scale with depth — until a shared dependency bottlenecks.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="180" height="100" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="130" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Shared Queue</text>
<text x="130" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">separate messages</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="220" :y1="110" :x2="320" :y2="110" color="#34d399" :width="2.2" flow />
<ScArrow :x1="220" :y1="140" :x2="320" :y2="140" color="#34d399" :width="2.2" flow />
<ScArrow :x1="220" :y1="170" :x2="320" :y2="170" color="#34d399" :width="2.2" flow />
<rect x="320" y="50" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="390" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Worker 1</text>
<rect x="320" y="120" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="390" y="152" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Worker 2</text>
<rect x="320" y="190" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="390" y="222" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Worker 3</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="520" y="50" width="360" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="700" y="88" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Scale workers with queue depth</text>
<text x="700" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">More depth → add workers; less → scale down</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="520" y="160" width="360" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="700" y="198" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Limit: shared dependency</text>
<text x="700" y="226" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Database or third-party API can bottleneck</text>
<text x="700" y="246" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">More workers may only add pressure</text>
</g>
</svg>
<!--
<div dir="rtl">

چند ⁨Worker⁩ از یه صف می‌خونن و پیام‌های جدا رو موازی پردازش می‌کنن. الگوی ⁨Competing Consumers⁩. معمولاً بر اساس عمق صف، تعداد ⁨Worker⁩ رو بالا یا پایین می‌برید.

ولی اضافه کردن ⁨Worker⁩ فقط تا جایی کمک می‌کنه که وابستگی مشترک، مثل یه ⁨Database⁩ یا ⁨API⁩ ثالث، گلوگاه نشه. از اون نقطه به بعد، ⁨Worker⁩ بیشتر فقط فشار روی همون وابستگی رو زیاد می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Prefetch
---

<div class="sc-kicker">Tuning · Prefetch</div>

# Prefetch

<div class="sc-lead">Fetch several messages at once to cut round trips — fairness depends on task length.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="70" width="160" height="140" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.7" />
<text x="120" y="120" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Queue</text>
<text x="120" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">batch fetch</text>
<ScArrow :x1="200" :y1="140" :x2="280" :y2="140" color="#5eead4" :width="2.4" flow />
<text x="240" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">prefetch</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="300" y="50" width="240" height="180" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="420" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Worker holds N msgs</text>
<rect x="340" y="115" width="50" height="36" rx="6" fill="rgba(216,180,254,0.3)" stroke="#d8b4fe" />
<rect x="405" y="115" width="50" height="36" rx="6" fill="rgba(216,180,254,0.3)" stroke="#d8b4fe" />
<rect x="470" y="115" width="50" height="36" rx="6" fill="rgba(216,180,254,0.3)" stroke="#d8b4fe" />
<text x="420" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">fewer network round trips</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="580" y="40" width="300" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="730" y="78" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Large prefetch</text>
<text x="730" y="108" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Uneven work if tasks are long</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="580" y="160" width="300" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="730" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Small prefetch</text>
<text x="730" y="228" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Fairer for long-running tasks</text>
<text x="730" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Larger helps quick, light work</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Prefetch⁩ یعنی چند پیام رو یکجا بگیرید تا رفت و برگشت شبکه کمتر بشه. بده‌بستان این‌جاست. ⁨Prefetch Count⁩ بزرگ می‌تونه توزیع کار رو نامتوازن کنه. مخصوصاً اگه کار‌ها طولانی باشن. مقدار کوچک برای کار‌های طولانی‌تر عادلانه‌تره.

برای کار‌های سریع و سبک، ⁨Prefetch⁩ بزرگ‌تر معمولاً کمک می‌کنه. پس عدد رو با ماهیت کار تنظیم کنید، نه با یه مقدار ثابت برای همه.

</div>
-->

---
layout: default
class: sc
section: Spikes
---

<div class="sc-kicker">Load Leveling · Traffic Spikes</div>

# Absorbing Traffic Spikes

<div class="sc-lead">Flash sale: orders jump 100/s → 5,000/s for ten minutes; fulfillment handles 1,000/s.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="160" y="28" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Incoming orders</text>
<rect x="40" y="50" width="120" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="100" y="80" text-anchor="middle" fill="#fecaca" style="font-size: 18px" font-weight="800">5,000/s</text>
<text x="100" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">for ~10 minutes</text>
<text x="100" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">was 100/s</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="160" :y1="85" :x2="230" :y2="85" color="#d8b4fe" :width="2.4" flow />
<rect x="250" y="40" width="220" height="120" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.7" />
<text x="360" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Queue buffers excess</text>
<text x="360" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">load leveling</text>
<rect x="280" y="125" width="160" height="20" rx="4" fill="rgba(216,180,254,0.35)" />
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :x1="470" :y1="100" :x2="540" :y2="100" color="#34d399" :width="2.4" flow />
<rect x="560" y="50" width="200" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="660" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Fulfillment</text>
<text x="660" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">steady 1,000/s</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="40" y="200" width="720" height="80" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="400" y="234" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">After traffic drops, backlog clears at the workers’ rate</text>
<text x="400" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Unsuitable when the caller needs an immediate result</text>
<rect x="780" y="210" width="110" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="835" y="245" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Not for</text>
<text x="835" y="262" text-anchor="middle" fill="#fda4af" style="font-size: 11px">instant reply</text>
</g>
</svg>
<!--
<div dir="rtl">

مثال فروش لحظه‌ای منبع درس. ورود سفارش از ۱۰۰ بر ثانیه به ۵۰۰۰ بر ثانیه برای حدود ده دقیقه می‌رسه، در حالی که انجام سفارش حدود ۱۰۰۰ بر ثانیه ظرفیت داره. صف مازاد رو بافر می‌کنه. ⁨Worker⁩ها با نرخ خودشون ادامه می‌دن. بعد از افت ترافیک، پس‌ماند با همون نرخ پاک می‌شه.

به این می‌گیم ⁨Load Leveling⁩. محدودیت مهم: وقتی تماس‌گیرنده نتیجه‌ی فوری می‌خواد، صف مناسب نیست. کار رو به تأخیر می‌ندازه، نه این‌که فوراً جواب بده.

</div>
-->

---
layout: default
class: sc
section: Monitor
---

<div class="sc-kicker">Ops · Backlog Signals</div>

<h1 style="font-size: 2.1rem; line-height: 1.1; margin-bottom: 0.2rem">Monitoring Backlog</h1>

<div class="sc-lead" style="font-size: 1.05rem">Watch queue depth and age of the oldest message — depth alone can hide delay.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1" style="max-height: 17rem">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="400" height="160" rx="16" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.7" />
<text x="240" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size: 17px" font-weight="800">Queue depth</text>
<text x="240" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">How many messages are waiting</text>
<rect x="80" y="115" width="320" height="44" rx="12" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" />
<text x="240" y="142" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="700">count of pending work</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="480" y="20" width="400" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="680" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 17px" font-weight="800">Age of oldest message</text>
<text x="680" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">How long the oldest wait has been</text>
<rect x="510" y="110" width="340" height="52" rx="12" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<text x="680" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">reveals delay even when</text>
<text x="680" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">depth looks modest</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="40" y="205" width="840" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="460" y="235" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">A continually growing backlog can exhaust queue storage and raise user wait time</text>
</g>
</svg>
<!--
<div dir="rtl">

دو سیگنال کلیدی. عمق صف، چند پیام منتظرن. و سن قدیمی‌ترین پیام، قدیمی‌ترین پیام چقدر منتظر مونده. سن قدیمی‌ترین پیام می‌تونه مشکل رو نشون بده حتی وقتی عمق صف متوسط به نظر می‌رسه. مثلاً چند پیام گیرکرده ولی قدیمی.

اگه پس‌ماند مدام رشد کنه، ممکنه فضای ذخیره‌ی صف تموم بشه و زمان انتظار کاربر بالا بره. صف موج موقت رو جذب می‌کنه. پس‌ماند در حال رشد پایدار هنوز نیاز به رسیدگی داره.

</div>
-->

---
layout: default
class: sc
section: DLQ
---

<div class="sc-kicker">Poison · Dead-Letter Queue</div>

# Poison Messages and Dead-Letter Queues

<div class="sc-lead">A poison message fails repeatedly. Cap retries, then park it in a DLQ for investigation.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="100" width="140" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="100" y="132" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Main queue</text>
<text x="100" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">poison msg</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="170" :y1="135" :x2="230" :y2="135" color="#f4c14a" :width="2.2" flow />
<rect x="250" y="55" width="280" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="390" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Retry attempts</text>
<rect x="280" y="115" width="70" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="315" y="140" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">1</text>
<rect x="365" y="115" width="70" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="400" y="140" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">2</text>
<rect x="450" y="115" width="70" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="485" y="140" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">N</text>
<text x="390" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">retry limit reached</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :x1="530" :y1="135" :x2="600" :y2="135" color="#fb7185" :width="2.4" />
<rect x="620" y="70" width="260" height="130" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.7" />
<text x="750" y="115" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">Dead-Letter Queue</text>
<text x="750" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">investigate · fix cause</text>
<text x="750" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">then reprocess safely</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="200" y="240" width="520" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="271" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Example: SQS maxReceiveCount before moving to a DLQ</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Poison Message⁩ پیامیه که بار‌ها شکست می‌خوره. براش سقف ⁨Retry⁩ بذارید. بعد بره توی ⁨Dead-Letter Queue⁩ تا بررسی کنید، علت اصلی رو درست کنید، و بعد با احتیاط دوباره پردازش کنید.

مثال منبع درس: توی ⁨SQS⁩ پارامتر ⁨maxReceiveCount⁩ مشخص می‌کنه بعد از چند دریافت ناموفق، پیام بره توی ⁨DLQ⁩. بدون این مسیر، پیام معیوب می‌تونه برای همیشه دور بزنه و ظرفیت رو هدر بده.

</div>
-->

---
layout: default
class: sc
section: Order
---

<div class="sc-kicker">Ordering · Not Automatic</div>

<h1 style="font-size: 2.1rem; line-height: 1.1; margin-bottom: 0.2rem">Ordering Is Not Automatic</h1>

<div class="sc-lead" style="font-size: 1.0rem">FIFO wording does not guarantee end-to-end processing order with multiple consumers, delays, and retries.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1" style="max-height: 17rem">
<g class="sc-in" style="--d:.08s">
<text x="200" y="22" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Delivered as M1 → M2 → M3</text>
<rect x="40" y="38" width="64" height="36" rx="8" fill="rgba(216,180,254,0.25)" stroke="#d8b4fe" />
<text x="72" y="61" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">M1</text>
<rect x="120" y="38" width="64" height="36" rx="8" fill="rgba(216,180,254,0.25)" stroke="#d8b4fe" />
<text x="152" y="61" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">M2</text>
<rect x="200" y="38" width="64" height="36" rx="8" fill="rgba(216,180,254,0.25)" stroke="#d8b4fe" />
<text x="232" y="61" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">M3</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="72" :y1="74" :x2="72" :y2="100" color="#34d399" :width="1.8" flow />
<ScArrow :x1="152" :y1="74" :x2="152" :y2="128" color="#34d399" :width="1.8" flow />
<ScArrow :x1="232" :y1="74" :x2="232" :y2="100" color="#34d399" :width="1.8" flow />
<rect x="28" y="104" width="88" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="72" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Worker A</text>
<rect x="108" y="132" width="88" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="152" y="158" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Worker B</text>
<rect x="188" y="104" width="88" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="232" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Worker C</text>
<text x="160" y="198" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Finish order may be M2 → M3 → M1</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<line x1="340" y1="28" x2="340" y2="220" stroke="#2a3f5c" />
<rect x="370" y="28" width="510" height="78" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="625" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Order often does not matter</text>
<text x="625" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Independent video transcodes</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="370" y="124" width="510" height="96" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="625" y="155" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Order-sensitive work</text>
<text x="625" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Update shipping address, then ship</text>
<text x="625" y="202" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Retries can let newer messages overtake older ones</text>
</g>
</svg>
<!--
<div dir="rtl">

چند ⁨Consumer⁩ می‌تونن پیام‌ها رو با ترتیبی متفاوت از تحویل تموم کنن. ⁨Retry⁩ هم می‌تونه بذاره پیام جدیدتر از پیام قدیمی‌تر جلو بزنه. واژه‌ی ⁨FIFO⁩ به‌تنهایی ترتیب پردازش سرتاسری رو با چند مصرف‌کننده، تأخیر و ⁨Retry⁩ تضمین نمی‌کنه.

جایی که کار‌ها مستقلن، مثل تبدیل ویدیو‌های جدا، ترتیب اتمام معمولاً مهم نیست. جایی که حساسه، مثلاً اول به‌روزرسانی آدرس ارسال، بعد ارسال، باید ترتیب رو عمداً طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Groups
---

<div class="sc-kicker">Ordering · Message Groups</div>

# Ordering Within a Group

<div class="sc-lead">Same group stays ordered; different groups can run in parallel. Order only where needed.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="280" height="230" rx="16" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="180" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">SQS FIFO queue</text>
<text x="180" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">message group IDs</text>
<rect x="70" y="125" width="100" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="120" y="155" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Order A</text>
<text x="120" y="180" text-anchor="middle" fill="#fde68a" style="font-size: 11px">A1</text>
<text x="120" y="200" text-anchor="middle" fill="#fde68a" style="font-size: 11px">A2</text>
<text x="120" y="220" text-anchor="middle" fill="#fde68a" style="font-size: 11px">A3</text>
<rect x="190" y="125" width="100" height="120" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="240" y="155" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Order B</text>
<text x="240" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">B1</text>
<text x="240" y="200" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">B2</text>
<text x="240" y="220" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">B3</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<ScArrow :x1="320" :y1="185" :x2="400" :y2="185" color="#d8b4fe" :width="2.2" flow />
<rect x="420" y="40" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="530" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Group A in order</text>
<text x="530" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">A1 → A2 → A3</text>
<rect x="420" y="160" width="220" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="530" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Group B in order</text>
<text x="530" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">B1 → B2 → B3</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="680" y="80" width="210" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="785" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Parallel across</text>
<text x="785" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">different groups</text>
<text x="785" y="190" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Scales better than</text>
<text x="785" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">strict global order</text>
</g>
</svg>
<!--
<div dir="rtl">

توی صف ⁨SQS FIFO⁩ با ⁨Message Group ID⁩، پیام‌های یه سفارش به‌ترتیب تحویل می‌شن. گروه‌های سفارش متفاوت می‌تونن موازی پیش برن. ترتیب فقط جایی حفظ می‌شه که لازم باشه.

اعمال ترتیب سخت روی کل صف معمولاً مقیاس‌پذیری رو محدود می‌کنه. حفظ ترتیب داخل گروه مرتبط، و موازی کردن گروه‌های مختلف، تعادل بهتری بین صحت و توان عملیاتی می‌ده.

</div>
-->

---
layout: default
class: sc
section: Design
---

<div class="sc-kicker">Payload · Message Design</div>

# Designing Messages

<div class="sc-lead">Keep messages small. Store large files in object storage; put a reference in the message.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="240" height="200" rx="16" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="1.6" />
<text x="160" y="100" text-anchor="middle" fill="#fdba74" style="font-size: 16px" font-weight="800">Object storage</text>
<text x="160" y="130" text-anchor="middle" fill="#fdba74" style="font-size: 14px" font-weight="700">e.g. Amazon S3</text>
<text x="160" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">large file lives here</text>
<text x="160" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">video · image · report</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="280" :y1="150" :x2="340" :y2="150" color="#d8b4fe" :width="2.4" flow />
<text x="310" y="132" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">reference</text>
<rect x="360" y="50" width="280" height="200" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="500" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Small message</text>
<rect x="395" y="120" width="210" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="500" y="143" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-family="var(--slidev-font-mono)">unique message ID</text>
<rect x="395" y="165" width="210" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="500" y="188" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-family="var(--slidev-font-mono)">message type</text>
<rect x="395" y="210" width="210" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="500" y="233" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-family="var(--slidev-font-mono)">version</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="680" y="80" width="200" height="140" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="780" y="130" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Versioning</text>
<text x="780" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">helps consumers</text>
<text x="780" y="182" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">interpret format</text>
<text x="780" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">changes safely</text>
</g>
</svg>
<!--
<div dir="rtl">

پیام‌ها رو کوچیک نگه دارید. برای فایل‌های بزرگ، داده رو توی ⁨Object Storage⁩ مثل ⁨Amazon S3⁩ بذارید و فقط یه ارجاع داخل پیام بفرستید.

شناسه‌ی یکتای پیام، نوع پیام، و نسخه رو همراه داشته باشید. ⁨Versioning⁩ کمک می‌کنه وقتی قالب پیام عوض شد، ⁨Consumer⁩ بدونه چطور تفسیرش کنه. توی منبع درس جای یه مثال ⁨JSON⁩ خالی مونده. ما اون رو اختراع نمی‌کنیم. اصول طراحی همین‌هاست.

</div>
-->

---
layout: default
class: sc
section: When
---

<div class="sc-kicker">Fit · Practices</div>

# When to Use Queues

<div class="sc-lead">Use queues for slow or unreliable downstream work — not for immediate answers like login password checks.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Good fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">
Video / image processing<br>
Email and notifications<br>
Reports · background payments<br>
Webhook events
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Poor fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">
Immediate results required<br>
e.g. password verification<br>
during login<br>
Prefer a direct request
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.55rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.82rem; color: #99f6e4; font-weight: 700; line-height: 1.45; text-align: center">
Acknowledgments · duplicate-safe processing · competing consumers · retries / DLQs · order where needed · small versioned messages · backlog monitoring
</div>
</div>
<!--
<div dir="rtl">

صف کجا مناسبه؟ پردازش ویدیو و تصویر، ایمیل و اعلان، گزارش‌ها، جریان‌های پرداخت پس‌زمینه، و رویداد‌های ⁨Webhook⁩. وقتی کار کنده یا سرویس پایین‌دستی ناپایداره، صف کمک می‌کنه.

کجا نه؟ کار فوری مثل تأیید رمز عبور هنگام ورود. اون‌جا درخواست مستقیم ساده‌تره. جمع‌بندی تمرین‌های کلیدی: ⁨Acknowledgment⁩، پردازش امن در برابر تکرار، ⁨Competing Consumers⁩، ⁨Retry⁩ و ⁨DLQ⁩، ترتیب فقط جایی که لازمه، پیام‌های کوچیک و نسخه‌دار، و پایش پس‌ماند. مرسی که تا آخر همراه بودید.

</div>
-->
