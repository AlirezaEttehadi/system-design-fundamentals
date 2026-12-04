---
theme: default
title: Publish-Subscribe (Pub/Sub)
info: |
  Publish-Subscribe (Pub/Sub): Fan-Out Events Across Services —
  System Design Fundamentals, Session 40.
  A Persian-narrated educational video covering publishers, topics, and
  subscribers; fan-out versus queues; topic-plus-queue patterns; message
  lifecycle; independent progress and idempotency; push vs pull; ephemeral
  Redis Pub/Sub; durable messaging and Kafka replay; ordering keys; consumer
  groups; the dual-write problem; transactional outbox; event design; and
  when to use pub/sub.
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
duration: 12min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Publish-Subscribe (Pub/Sub)
  ogDescription: Fan-Out Events Across Independent Services
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 40</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">Publish-Subscribe:<br><span style="color:#99f6e4">One Order, Many Reactions</span></h1>
<div class="mt-3 text-base muted leading-snug">Inventory, email, analytics, and fraud checks should not all hang on direct calls from the order service.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Publisher</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(94,234,212,0.5); color: #99f6e4">Topic</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Subscriber</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Tight Coupling</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="130" y="20" width="180" height="56" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="220" y="46" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Order Service</text>
<text x="220" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">places order → calls everyone</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M160 76 V110" stroke="#fb7185" stroke-width="1.8" />
<path d="M200 76 V110" stroke="#fb7185" stroke-width="1.8" />
<path d="M240 76 V110" stroke="#fb7185" stroke-width="1.8" />
<path d="M280 76 V110" stroke="#fb7185" stroke-width="1.8" />
<rect x="20" y="118" width="95" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="67" y="147" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Inventory</text>
<rect x="125" y="118" width="95" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="172" y="147" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Email</text>
<rect x="230" y="118" width="95" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="277" y="147" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Analytics</text>
<rect x="335" y="118" width="90" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="380" y="147" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Fraud</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="40" y="196" width="360" height="84" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="220" y="228" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Coupling + latency stack</text>
<text x="220" y="252" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Every new reaction changes the order service</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی چهلم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Publish-Subscribe⁩ یا همان ⁨Pub/Sub⁩ است.

یک سفارش در فروشگاه آنلاین را تصور کنید: باید موجودی رزرو شود، ایمیل تأیید برود، ⁨Analytics⁩ ثبت شود، و ⁨Fraud Check⁩ هم انجام شود. اگر سرویس سفارش مستقیم به همه‌ی این سرویس‌ها ⁨Call⁩ بزند، هم ⁨Coupling⁩ سخت می‌شود و هم تأخیرها روی هم می‌نشینند. هر واکنش جدید یعنی تغییر در خودِ سرویس سفارش.

در حدود دوازده دقیقه‌ی آینده می‌بینیم ⁨Pub/Sub⁩ چطور یک رویداد را به چند ⁨Subscriber⁩ مستقل پخش می‌کند—بدون اینکه ناشر بداند چه کسانی گوش می‌دهند.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Basics · Roles</div>

# What Is Pub/Sub?

<div class="sc-lead">Publishers emit events to a topic. Subscribers receive copies via the broker — without knowing each other.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="170" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="115" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Publisher</text>
<text x="115" y="154" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Order Service</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M200 140 H280" stroke="#5eead4" stroke-width="2.6" />
<polygon points="280,135 292,140 280,145" fill="#5eead4" />
<text x="240" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">publish</text>
<rect x="300" y="70" width="260" height="140" rx="18" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="430" y="112" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">orders topic</text>
<text x="430" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Broker routes by topic</text>
<rect x="350" y="158" width="160" height="32" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="430" y="179" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-family="var(--slidev-font-mono)">OrderPlaced</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M560 110 H640" stroke="#7dd3fc" stroke-width="2" />
<path d="M560 140 H640" stroke="#7dd3fc" stroke-width="2" />
<path d="M560 170 H640" stroke="#7dd3fc" stroke-width="2" />
<polygon points="640,105 652,110 640,115" fill="#7dd3fc" />
<polygon points="640,135 652,140 640,145" fill="#7dd3fc" />
<polygon points="640,165 652,170 640,175" fill="#7dd3fc" />
<rect x="660" y="50" width="220" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="770" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Subscriber A</text>
<rect x="660" y="114" width="220" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="770" y="146" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Subscriber B</text>
<rect x="660" y="178" width="220" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="770" y="210" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Subscriber C</text>
</g>
<g class="sc-in" style="--d:.36s">
<text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Order service publishes once — without knowing who subscribes</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Pub/Sub⁩ سه نقش اصلی داریم: ⁨Publisher⁩ رویداد را می‌فرستد، ⁨Broker⁩ آن را روی یک ⁨Topic⁩ مدیریت می‌کند، و ⁨Subscriber⁩ها نسخه‌ی خودشان را می‌گیرند.

سرویس سفارش یک رویداد ⁨OrderPlaced⁩ را روی ⁨Topic⁩ مربوط به سفارش‌ها ⁨Publish⁩ می‌کند—بدون اینکه بداند چه سرویس‌هایی ⁨Subscribe⁩ کرده‌اند. همین جداسازی، هسته‌ی الگوست: ناشر و مشترک یکدیگر را نمی‌شناسند؛ فقط روی یک نام ⁨Topic⁩ توافق دارند.

</div>
-->

---
layout: default
class: sc
section: Fan-out
---

<div class="sc-kicker">Delivery · One-to-Many</div>

# Fan-Out

<div class="sc-lead">One published event becomes a separate copy for every subscription — including ones added later.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="120" width="130" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="95" y="152" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Order Svc</text>
<text x="95" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">OrderPlaced</text>
<path d="M160 155 H230" stroke="#5eead4" stroke-width="2.2" />
<polygon points="230,150 242,155 230,160" fill="#5eead4" />
<rect x="250" y="115" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="325" y="152" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">orders topic</text>
<text x="325" y="174" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">broker</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M400 130 H470" stroke="#7dd3fc" stroke-width="1.8" />
<path d="M400 155 H470" stroke="#7dd3fc" stroke-width="1.8" />
<path d="M400 180 H470" stroke="#7dd3fc" stroke-width="1.8" />
<path d="M400 205 C430 230, 450 240, 470 245" stroke="#7dd3fc" stroke-width="1.8" fill="none" />
<polygon points="470,125 482,130 470,135" fill="#7dd3fc" />
<polygon points="470,150 482,155 470,160" fill="#7dd3fc" />
<polygon points="470,175 482,180 470,185" fill="#7dd3fc" />
<polygon points="470,240 482,245 470,250" fill="#7dd3fc" />
<rect x="490" y="40" width="130" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="555" y="69" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Inventory</text>
<text x="555" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy 1</text>
<rect x="490" y="112" width="130" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="555" y="141" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Email</text>
<text x="555" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy 2</text>
<rect x="490" y="184" width="130" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="555" y="213" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Analytics</text>
<text x="555" y="244" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy 3</text>
<rect x="490" y="256" width="130" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="555" y="282" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Fraud</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<rect x="660" y="100" width="230" height="110" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="775" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Later: Recommend</text>
<text x="775" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">subscribes without</text>
<text x="775" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">changing Order Svc</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Broker⁩ برای هر ⁨Subscription⁩ یک نسخه‌ی جدا می‌سازد و به موجودی، ایمیل، ⁨Analytics⁩ و ⁨Fraud⁩ می‌رساند. این تحویل یک‌به‌چند را ⁨Fan-out⁩ می‌نامیم.

نکته‌ی مهم: بعداً می‌توان سرویس پیشنهاد را هم ⁨Subscribe⁩ کرد—بدون تغییر در سرویس سفارش. ناشر فقط رویداد را می‌فرستد؛ فهرست مشترکین می‌تواند رشد کند.

</div>
-->

---
layout: default
class: sc
section: Contrast
---

<div class="sc-kicker">Contrast · Queue vs Pub/Sub</div>

# Pub/Sub vs. Message Queues

<div class="sc-lead">Queue: one worker gets the task. Pub/Sub: every subscriber gets the event.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="220" y="28" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Queue — distribute work</text>
<rect x="40" y="50" width="110" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="95" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<path d="M150 75 H210" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="210,70 222,75 210,80" fill="#d8b4fe" />
<rect x="230" y="48" width="140" height="54" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="300" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Queue</text>
<path d="M300 102 V130" stroke="#34d399" stroke-width="2" />
<polygon points="295,130 300,142 305,130" fill="#34d399" />
<text x="300" y="162" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">one message → one worker</text>
<rect x="80" y="180" width="120" height="46" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="140" y="208" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Worker A</text>
<rect x="220" y="180" width="120" height="46" rx="10" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-dasharray="4 3" />
<text x="280" y="208" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Worker B</text>
<text x="220" y="255" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">e.g. “transcode this video”</text>
</g>
<g class="sc-in" style="--d:.2s">
<line x1="460" y1="40" x2="460" y2="270" stroke="#2a3f5c" />
<text x="690" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Pub/Sub — broadcast events</text>
<rect x="520" y="50" width="110" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="575" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Publisher</text>
<path d="M630 75 H690" stroke="#5eead4" stroke-width="2.2" />
<polygon points="690,70 702,75 690,80" fill="#5eead4" />
<rect x="710" y="48" width="150" height="54" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="785" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic</text>
<path d="M745 102 V140 H580" stroke="#7dd3fc" stroke-width="1.8" />
<path d="M785 102 V140" stroke="#7dd3fc" stroke-width="1.8" />
<path d="M825 102 V140 H900" stroke="#7dd3fc" stroke-width="1.8" />
<polygon points="575,140 580,152 585,140" fill="#7dd3fc" />
<polygon points="780,140 785,152 790,140" fill="#7dd3fc" />
<polygon points="895,140 900,152 905,140" fill="#7dd3fc" />
<rect x="520" y="165" width="100" height="44" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="570" y="192" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub A</text>
<rect x="735" y="165" width="100" height="44" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="785" y="192" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub B</text>
<rect x="850" y="165" width="50" height="44" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="875" y="192" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">…</text>
<text x="690" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">e.g. “order placed” → every subscriber</text>
<text x="690" y="270" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Rule: queue for work · pub/sub for events</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تفاوت کلیدی را فراموش نکنید: ⁨Pub/Sub⁩ پیام را به هر ⁨Subscription⁩ می‌فرستد؛ صف کار را به یک ⁨Consumer⁩ از یک استخر می‌دهد.

هدف صف توزیع کار است—مثلاً «این ویدیو را ⁨Transcode⁩ کن». هدف ⁨Pub/Sub⁩ پخش رویداد است—مثلاً «سفارش ثبت شد» تا همه واکنش نشان دهند. قاعده‌ی سرانگشتی: صف برای توزیع کار؛ ⁨Pub/Sub⁩ برای پخش رویداد.

</div>
-->

---
layout: default
class: sc
section: Hybrid
---

<div class="sc-kicker">Pattern · Topic + Queues</div>

# Combining a Topic with Subscriber Queues

<div class="sc-lead">Topic fans out; each subscriber queue buffers work for one service — e.g. SNS → SQS.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="110" width="130" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="95" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Publisher</text>
<text x="95" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">OrderPlaced</text>
<path d="M160 145 H230" stroke="#5eead4" stroke-width="2.2" />
<polygon points="230,140 242,145 230,150" fill="#5eead4" />
<rect x="250" y="100" width="160" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.7" />
<text x="330" y="135" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">SNS Topic</text>
<text x="330" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">fan-out</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M410 120 H480" stroke="#d8b4fe" stroke-width="1.8" />
<path d="M410 145 H480" stroke="#d8b4fe" stroke-width="1.8" />
<path d="M410 170 H480" stroke="#d8b4fe" stroke-width="1.8" />
<polygon points="480,115 492,120 480,125" fill="#d8b4fe" />
<polygon points="480,140 492,145 480,150" fill="#d8b4fe" />
<polygon points="480,165 492,170 480,175" fill="#d8b4fe" />
<rect x="500" y="40" width="150" height="58" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="575" y="68" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">SQS · Inventory</text>
<text x="575" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">own backlog</text>
<rect x="500" y="116" width="150" height="58" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="575" y="144" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">SQS · Email</text>
<text x="575" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">own backlog</text>
<rect x="500" y="192" width="150" height="58" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="575" y="220" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">SQS · Analytics</text>
<text x="575" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">own backlog</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M650 69 H720" stroke="#34d399" stroke-width="1.8" />
<path d="M650 145 H720" stroke="#34d399" stroke-width="1.8" />
<path d="M650 221 H720" stroke="#34d399" stroke-width="1.8" />
<polygon points="720,64 732,69 720,74" fill="#34d399" />
<polygon points="720,140 732,145 720,150" fill="#34d399" />
<polygon points="720,216 732,221 720,226" fill="#34d399" />
<rect x="740" y="40" width="150" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="815" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Inventory svc</text>
<rect x="740" y="116" width="150" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="815" y="151" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Email svc</text>
<rect x="740" y="192" width="150" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="815" y="227" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Analytics svc</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

الگوی رایج این است که یک ⁨Topic⁩ به چند صف جدا—یکی برای هر ⁨Subscriber⁩—وصل شود؛ مثلاً ⁨SNS⁩ که به صف‌های ⁨SQS⁩ تغذیه می‌کند.

⁨Topic⁩ کار ⁨Fan-out⁩ را انجام می‌دهد؛ هر صف کار همان سرویس را بافر می‌کند. در نتیجه هر سرویس با سرعت خودش پیش می‌رود و پس‌ماند یکی، دیگری را قفل نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Lifecycle · Store · Deliver · Ack</div>

# The Life of a Pub/Sub Message

<div class="sc-lead">Durable store before publisher ack; a copy per subscription; each consumer acks after processing.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="50" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="85" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Publisher</text>
<text x="85" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">1 · publish</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M150 85 H210" stroke="#5eead4" stroke-width="2.2" />
<polygon points="210,80 222,85 210,90" fill="#5eead4" />
<rect x="230" y="35" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="330" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic / Broker</text>
<text x="330" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">2 · durable store</text>
<text x="330" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">then ack publisher</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M430 85 H500" stroke="#7dd3fc" stroke-width="2" />
<polygon points="500,80 512,85 500,90" fill="#7dd3fc" />
<rect x="520" y="20" width="170" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="605" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub · Inventory</text>
<text x="605" y="63" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy available</text>
<rect x="520" y="85" width="170" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="605" y="110" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub · Email</text>
<text x="605" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy available</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<path d="M690 47 H740" stroke="#34d399" stroke-width="1.8" />
<path d="M690 112 H740" stroke="#34d399" stroke-width="1.8" />
<polygon points="740,42 752,47 740,52" fill="#34d399" />
<polygon points="740,107 752,112 740,117" fill="#34d399" />
<rect x="760" y="20" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="830" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Consumer</text>
<rect x="760" y="85" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="830" y="117" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Consumer</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="160" y="180" width="600" height="100" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="220" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Each consumer acknowledges after processing</text>
<text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Independent subscriptions · separate delivery paths</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسیر زندگی پیام را ببینید: ⁨Publisher⁩ به ⁨Topic⁩ می‌فرستد؛ ⁨Broker⁩ قبل از تأیید به ناشر، پیام را به‌صورت بادوام ذخیره می‌کند؛ سپس برای هر ⁨Subscription⁩ یک کپی در دسترس می‌شود؛ و هر ⁨Consumer⁩ بعد از پردازش خودش ⁨Acknowledge⁩ می‌کند.

مسیرها مستقل‌اند. همین استقلال باعث می‌شود پیشرفت هر ⁨Subscription⁩ جدا باشد—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Independence
---

<div class="sc-kicker">Progress · Idempotency</div>

# Independent Progress and Duplicate Delivery

<div class="sc-lead">A slow subscriber’s backlog must not block others. Crash before ack → redelivery → design for idempotency.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="140" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="100" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M170 55 H250" stroke="#34d399" stroke-width="1.8" />
<path d="M170 85 H250" stroke="#fb7185" stroke-width="1.8" />
<polygon points="250,50 262,55 250,60" fill="#34d399" />
<polygon points="250,80 262,85 250,90" fill="#fb7185" />
<rect x="270" y="20" width="220" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="380" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Email subscription</text>
<text x="380" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">keeps up · low backlog</text>
<rect x="270" y="105" width="220" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="380" y="135" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Analytics subscription</text>
<text x="380" y="157" text-anchor="middle" fill="#fda4af" style="font-size: 12px">slow · own backlog grows</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="540" y="20" width="350" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="715" y="58" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Independent progress</text>
<text x="715" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Email continues while Analytics lags</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="540" y="140" width="350" height="130" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="715" y="180" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Crash before acknowledgment</text>
<text x="715" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">→ message can be redelivered</text>
<text x="715" y="238" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Subscribers should be idempotent</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هر ⁨Subscription⁩ پیشرفت خودش را جداگانه ردیابی می‌کند. اگر ⁨Analytics⁩ کند باشد، پس‌ماند خودش بزرگ می‌شود—ولی ایمیل می‌تواند ادامه دهد. پس‌ماند یک ⁨Subscriber⁩ کند نباید ⁨Subscription⁩های مستقل را مسدود کند.

تحویل ممکن است تکرار شود: اگر قبل از ⁨Acknowledgment⁩ کرش رخ دهد، پیام می‌تواند دوباره برسد. بنابراین ⁨Subscriber⁩ها باید ⁨Idempotent⁩ باشند—پردازش تکراری نباید اثر مخرب بسازد.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Modes · Push vs Pull</div>

# Push vs. Pull

<div class="sc-lead">Push: broker calls you. Pull: you ask for batches. Choice depends on pace control and reachability.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="220" y="28" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Push</text>
<rect x="40" y="48" width="140" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="110" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Broker</text>
<path d="M180 75 H250" stroke="#f4c14a" stroke-width="2.4" />
<polygon points="250,70 262,75 250,80" fill="#f4c14a" />
<text x="215" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">HTTP call</text>
<rect x="270" y="48" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="350" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Subscriber</text>
<text x="350" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">endpoint</text>
<rect x="40" y="125" width="390" height="150" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="235" y="158" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Simple setup · broker paces</text>
<text x="235" y="186" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Endpoint must be reachable</text>
<text x="235" y="214" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Examples: Amazon SNS</text>
<text x="235" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Google Cloud Pub/Sub push</text>
<text x="235" y="262" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Fits serverless &amp; simple integrations</text>
</g>
<g class="sc-in" style="--d:.2s">
<line x1="470" y1="40" x2="470" y2="280" stroke="#2a3f5c" />
<text x="700" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Pull</text>
<rect x="520" y="48" width="160" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="600" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Subscriber</text>
<text x="600" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">asks for batches</text>
<path d="M680 75 H750" stroke="#7dd3fc" stroke-width="2.4" />
<polygon points="750,70 762,75 750,80" fill="#7dd3fc" />
<text x="715" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">poll</text>
<rect x="770" y="48" width="120" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="830" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Broker</text>
<rect x="500" y="125" width="390" height="150" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="695" y="158" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Controls rate &amp; batching</text>
<text x="695" y="186" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Must run polling workers</text>
<text x="695" y="214" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Examples: Kafka</text>
<text x="695" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Google Cloud Pub/Sub pull</text>
<text x="695" y="262" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Often fits high-throughput backends</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Push⁩، ⁨Broker⁩ به ⁨Endpoint⁩ مشترک ⁨Call⁩ می‌زند. راه‌اندازی ساده‌تر است و سرعت را ⁨Broker⁩ کنترل می‌کند؛ ولی ⁨Endpoint⁩ باید در دسترس باشد. مثال‌های فصل: ⁨Amazon SNS⁩ و ⁨Google Cloud Pub/Sub push⁩.

در ⁨Pull⁩، ⁨Subscriber⁩ خودش دسته پیام می‌خواهد. نرخ و ⁨Batching⁩ دست خودش است، ولی باید ⁨Worker⁩های ⁨Polling⁩ اجرا کند. مثال‌ها: ⁨Kafka⁩ و ⁨Google Cloud Pub/Sub pull⁩. معمولاً ⁨Pull⁩ برای پردازش پرحجم بک‌اند مناسب‌تر است و ⁨Push⁩ برای ⁨Serverless⁩ و یکپارچه‌سازی ساده‌تر. این‌ها تنها حالت‌های پشتیبانی‌شده نیستند—فقط مثال‌های هم‌راستا با منبع درس‌اند.

</div>
-->

---
layout: default
class: sc
section: Ephemeral
---

<div class="sc-kicker">Ephemeral · No Backlog</div>

# Ephemeral Pub/Sub

<div class="sc-lead">Redis Pub/Sub delivers only to subscribers connected at publish time — then the message is gone.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="80" width="140" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="110" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Publisher</text>
<text x="110" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">publish now</text>
<path d="M180 115 H250" stroke="#5eead4" stroke-width="2.2" />
<polygon points="250,110 262,115 250,120" fill="#5eead4" />
<rect x="270" y="70" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="360" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Redis Pub/Sub</text>
<text x="360" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no retention</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M450 95 H520" stroke="#34d399" stroke-width="1.8" />
<path d="M450 135 H520" stroke="#fb7185" stroke-width="1.8" stroke-dasharray="5 3" />
<polygon points="520,90 532,95 520,100" fill="#34d399" />
<rect x="540" y="50" width="160" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="620" y="76" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Connected</text>
<text x="620" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">receives message</text>
<rect x="540" y="130" width="160" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="620" y="156" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Disconnected</text>
<text x="620" y="176" text-anchor="middle" fill="#fda4af" style="font-size: 11px">no backlog · no replay</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="740" y="50" width="150" height="200" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
<text x="815" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Good fit</text>
<text x="815" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Cursor positions</text>
<text x="815" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Typing indicators</text>
<text x="815" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Live presence</text>
<text x="815" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">transient signals</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Redis Pub/Sub⁩ از نوع زودگذر است: پیام فقط به کسانی می‌رسد که در لحظه‌ی ⁨Publish⁩ متصل‌اند و بعد ناپدید می‌شود. ⁨Subscriber⁩ قطع‌شده نه پس‌ماند می‌گیرد و نه ⁨Replay⁩.

برای سیگنال‌های گذرا مناسب است—مثل موقعیت نشانگر، نشانه‌ی تایپ، و حضور زنده. اگر نیاز به نگه داشتن و بازپخش دارید، سراغ سیستم بادوام بروید.

</div>
-->

---
layout: default
class: sc
section: Durable
---

<div class="sc-kicker">Durable · Retention &amp; Replay</div>

# Durable Messaging and Replay

<div class="sc-lead">Durable systems retain messages. Kafka’s log plus consumer-group offsets enable replay.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="280" height="220" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="160" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Durable pub/sub</text>
<text x="160" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">GCP Pub/Sub · SNS+SQS</text>
<text x="160" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Retention until ack</text>
<text x="160" y="175" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">or policy expiry</text>
<text x="160" y="215" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Subscriber ack progress</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="330" y="40" width="560" height="220" rx="16" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="610" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Kafka — append-only log</text>
<rect x="360" y="95" width="50" height="36" rx="6" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="385" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">0</text>
<rect x="420" y="95" width="50" height="36" rx="6" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="445" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">1</text>
<rect x="480" y="95" width="50" height="36" rx="6" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="505" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">2</text>
<rect x="540" y="95" width="50" height="36" rx="6" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="565" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">3</text>
<rect x="600" y="95" width="50" height="36" rx="6" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" stroke-dasharray="4 3" />
<text x="625" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">…</text>
<text x="610" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Consumer groups track offsets</text>
<text x="610" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Replay: reprocess after bug fix · rebuild state</text>
<text x="610" y="220" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Replay can reprocess → stay idempotent</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

سیستم‌های بادوام مثل ⁨Google Cloud Pub/Sub⁩ یا ⁨SNS⁩ با ⁨SQS⁩ پیام را نگه می‌دارند و پیشرفت را با ⁨Acknowledgment⁩ مشترک دنبال می‌کنند.

در ⁨Kafka⁩ پیام‌ها در یک لاگ فقط‌الحاقی ⁨Retain⁩ می‌شوند و ⁨Consumer Group⁩ها ⁨Offset⁩ را ردیابی می‌کنند؛ به همین دلیل ⁨Replay⁩ ممکن است—مثلاً بعد از رفع باگ یا برای بازسازی وضعیت یک سرویس جدید. ⁨Replay⁩ می‌تواند پردازش تکراری بسازد؛ پس باز هم ⁨Idempotency⁩ لازم است.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering · Keys &amp; Versions</div>

<h1 style="font-size: 2.1rem; line-height: 1.1; margin-bottom: 0.2rem">Ordering and Ordering Keys</h1>

<div class="sc-lead" style="font-size: 1.0rem">Global topic order is generally not guaranteed. Same key → same partition → ordered; hot keys cost parallelism.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1" style="max-height: 17rem">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="18" width="280" height="96" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="160" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Whole-topic order</text>
<text x="160" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Partitions / servers + retries</text>
<text x="160" y="96" text-anchor="middle" fill="#fda4af" style="font-size: 12px">can deliver out of order</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="330" y="12" width="560" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="610" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Kafka key → same partition</text>
<rect x="360" y="58" width="150" height="72" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="435" y="86" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">order-42</text>
<text x="435" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">e1 → e2 → e3</text>
<rect x="530" y="58" width="150" height="72" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="605" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">order-99</text>
<text x="605" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">parallel track</text>
<rect x="700" y="58" width="160" height="72" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="780" y="86" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Trade-off</text>
<text x="780" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">hot key ↓ parallelism</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<rect x="20" y="168" width="870" height="82" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="455" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">When order is not assured: version numbers help ignore stale events</text>
<text x="455" y="226" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Same-key ordering reduces parallelism for messages with that key</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ترتیب سراسری روی یک ⁨Topic⁩ معمولاً تضمین نمی‌شود: ⁨Partition⁩ها یا سرورهای مختلف و ⁨Retry⁩ می‌توانند تحویل را به‌هم بریزند.

در مثال ⁨Kafka⁩، رویدادهای یک سفارش با یک ⁨Key⁩ به همان ⁨Partition⁩ می‌روند و می‌توانند به‌ترتیب پردازش شوند؛ سفارش‌های متفاوت موازی می‌مانند. بده‌بستان: ترتیب برای یک ⁨Key⁩ داغ، موازی‌سازی همان کلید را کم می‌کند. وقتی ترتیب تضمین نیست، شماره‌ی نسخه کمک می‌کند رویداد کهنه را نادیده بگیرید.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scale · Consumer Groups</div>

# Scaling Subscribers

<div class="sc-lead">Every group gets every event; workers inside a group share the work. Partitions cap group parallelism.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="110" width="140" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="100" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<path d="M170 130 H240" stroke="#f4c14a" stroke-width="1.8" />
<path d="M170 160 H240" stroke="#7dd3fc" stroke-width="1.8" />
<polygon points="240,125 252,130 240,135" fill="#f4c14a" />
<polygon points="240,155 252,160 240,165" fill="#7dd3fc" />
<rect x="260" y="30" width="280" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="400" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Email consumer group</text>
<rect x="285" y="78" width="100" height="48" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
<text x="335" y="107" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Worker 1</text>
<rect x="410" y="78" width="100" height="48" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
<text x="460" y="107" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Worker 2</text>
<rect x="260" y="170" width="280" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="400" y="200" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Analytics consumer group</text>
<text x="400" y="235" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">independent · gets every event</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<rect x="580" y="40" width="310" height="220" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="735" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Kafka partition rule</text>
<text x="735" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">One partition → one consumer</text>
<text x="735" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">in a group at a time</text>
<text x="735" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Partitions cap parallel</text>
<text x="735" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">consumers in that group</text>
<text x="735" y="235" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Watch consumer lag</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Consumer Group⁩ها: هر گروه همه‌ی رویدادها را می‌گیرد؛ ⁨Worker⁩های داخل یک گروه کار همان ⁨Subscription⁩ را بین خودشان تقسیم می‌کنند. ایمیل و ⁨Analytics⁩ می‌توانند گروه‌های مستقل باشند.

در ⁨Kafka⁩، هر ⁨Partition⁩ در یک زمان به یک ⁨Consumer⁩ از گروه اختصاص می‌یابد؛ پس تعداد ⁨Partition⁩ سقف موازی‌سازی آن گروه است. ⁨Consumer Lag⁩ نشان می‌دهد پردازش عقب افتاده است.

</div>
-->

---
layout: default
class: sc
section: Dual-write
---

<div class="sc-kicker">Reliability · Dual-Write</div>

# Reliable Publishing: The Dual-Write Problem

<div class="sc-lead">Saving an order and publishing an event are two steps — a crash between them creates inconsistency.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="380" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.5" />
<text x="230" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Path A · DB then publish</text>
<rect x="80" y="100" width="140" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="150" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">1 · Save order</text>
<path d="M220 125 H260" stroke="#f4c14a" stroke-width="2" />
<polygon points="260,120 272,125 260,130" fill="#f4c14a" />
<rect x="280" y="100" width="110" height="50" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="335" y="130" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">2 · Publish?</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<text x="230" y="190" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Crash here → order saved,</text>
<text x="230" y="215" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">event never published</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="500" y="40" width="380" height="220" rx="16" fill="rgba(251,146,60,0.08)" stroke="#fb923c" stroke-width="1.5" />
<text x="690" y="75" text-anchor="middle" fill="#fdba74" style="font-size: 14px" font-weight="800">Path B · Publish then DB</text>
<rect x="540" y="100" width="140" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="610" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">1 · Publish</text>
<path d="M680 125 H720" stroke="#f4c14a" stroke-width="2" />
<polygon points="720,120 732,125 720,130" fill="#f4c14a" />
<rect x="740" y="100" width="110" height="50" rx="10" fill="rgba(251,146,60,0.18)" stroke="#fb923c" />
<text x="795" y="130" text-anchor="middle" fill="#fdba74" style="font-size: 12px" font-weight="700">2 · Save?</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<text x="690" y="190" text-anchor="middle" fill="#fdba74" style="font-size: 13px" font-weight="700">Crash here → event exists,</text>
<text x="690" y="215" text-anchor="middle" fill="#fdba74" style="font-size: 13px" font-weight="700">order never saved</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسئله‌ی ⁨Dual-write⁩ اینجاست: اول سفارش را در ⁨Database⁩ ذخیره می‌کنید و بعد ⁨Publish⁩ می‌کنید—اگر بین این دو کرش کنید، سفارش هست ولی رویداد نیست.

اگر اول ⁨Publish⁩ کنید و بعد ذخیره، ممکن است رویدادی برای سفارشی بروید که هرگز ذخیره نشده. دو نوشتن جدا روی دو سیستم، مرز خرابی می‌سازد. راه‌حل رایج را در اسلاید بعد می‌بینیم: ⁨Transactional Outbox⁩.

</div>
-->

---
layout: default
class: sc
section: Outbox
---

<div class="sc-kicker">Pattern · Transactional Outbox</div>

# Transactional Outbox

<div class="sc-lead">One DB transaction writes the order and the outbox row. A relay publishes later — duplicates still possible.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="280" height="220" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="170" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Single DB transaction</text>
<rect x="60" y="100" width="220" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="170" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">orders table</text>
<rect x="60" y="170" width="220" height="50" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="170" y="200" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">outbox table</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M310 150 H380" stroke="#5eead4" stroke-width="2.2" />
<polygon points="380,145 392,150 380,155" fill="#5eead4" />
<rect x="400" y="70" width="200" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="500" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Background relay</text>
<text x="500" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reads outbox</text>
<text x="500" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">publishes to broker</text>
<text x="500" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">resumes after crash</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<path d="M600 150 H660" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="660,145 672,150 660,155" fill="#d8b4fe" />
<rect x="680" y="40" width="210" height="100" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="785" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Broker / topic</text>
<text x="785" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">event published</text>
<rect x="680" y="160" width="210" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="785" y="195" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Still may duplicate</text>
<text x="785" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">crash after publish,</text>
<text x="785" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">before mark sent</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Transactional Outbox⁩، یک ⁨Transaction⁩ در ⁨Database⁩ هم سفارش و هم ردیف ⁨Outbox⁩ را می‌نویسد. بعد یک ⁨Relay⁩ پس‌زمینه رویداد را به ⁨Broker⁩ می‌فرستد و بعد از کرش می‌تواند ادامه دهد.

با این حال اگر ⁨Relay⁩ بعد از ⁨Publish⁩ و قبل از علامت «ارسال‌شده» کرش کند، ممکن است دوباره ⁨Publish⁩ کند—پس ⁨Subscriber⁩ها همچنان باید ⁨Idempotent⁩ بمانند. ⁨Debezium⁩ می‌تواند به‌جای ⁨Polling⁩ مکرر جدول ⁨Outbox⁩، تغییرات را از ⁨Transaction Log⁩ پایگاه‌داده بخواند.

</div>
-->

---
layout: default
class: sc
section: Design
---

<div class="sc-kicker">Design · Events &amp; Topics</div>

# Designing Events and Topics

<div class="sc-lead">Name what happened, not what to do. Evolve schemas safely; name topics by domain.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.58rem">Event names</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">
<span style="color:#99f6e4">OrderPlaced</span> — what happened<br>
Not <span style="color:#fda4af">SendEmail</span> — an instruction
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Common fields</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">
Event ID · type · timestamp<br>
Schema version · payload
</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Schema evolution</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">
Add optional fields<br>
Avoid remove / rename<br>
Schema registries · Avro / Protobuf
</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.55rem 0.75rem">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Topics</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">
Predictable domain names<br>
Broker-side attribute filtering
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

نام رویداد باید بگوید چه اتفاقی افتاده—مثل ⁨OrderPlaced⁩—نه اینکه به سرویس دیگر دستور بدهد—مثل ⁨SendEmail⁩.

فیلدهای رایج: شناسه‌ی رویداد، نوع، زمان، نسخه‌ی ⁨Schema⁩، و ⁨Payload⁩. برای تکامل امن ⁨Schema⁩، فیلد اختیاری اضافه کنید و از حذف یا تغییرنام فیلدهای موجود بپرهیزید؛ ⁨Schema Registry⁩ و قالب‌هایی مثل ⁨Avro⁩ یا ⁨Protocol Buffers⁩ کمک می‌کنند. نام ⁨Topic⁩ها را دامنه‌محور و قابل پیش‌بینی بگذارید و در صورت نیاز از فیلتر ویژگی سمت ⁨Broker⁩ استفاده کنید. مثال کامل ⁨JSON⁩ در منبع درس جای خالی دارد—آن را اختراع نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: When
---

<div class="sc-kicker">Fit · Trade-offs · Reliability</div>

# When to Use Pub/Sub

<div class="sc-lead">Broadcast domain events when many services react — not when you need an immediate answer.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">Good fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">
Order / payment events<br>
Activity tracking · notifications<br>
Cache invalidation<br>
Messages among WebSocket servers
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Trade-offs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">
Eventual consistency<br>
Harder cross-service debugging<br>
→ distributed tracing helps<br>
No immediate response
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.24s; padding: 0.5rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.78rem; color: #99f6e4; font-weight: 700; line-height: 1.45; text-align: center">
Durability · at-least-once + idempotent subscribers · ordering keys · dead-letter handling · transactional outbox
</div>
<div style="font-size: 0.72rem; color: #93a6bd; text-align: center; margin-top: 0.35rem">
Need an immediate result? A direct request is usually simpler.
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Pub/Sub⁩ کجا مناسب است؟ رویدادهای سفارش و پرداخت، ردیابی فعالیت، اعلان‌ها، باطل‌سازی ⁨Cache⁩، و تبادل پیام بین سرورهای ⁨WebSocket⁩.

بده‌بستان‌ها: پردازش ناهمگام ⁨Eventual Consistency⁩ می‌آورد؛ اشکال‌زدایی بین‌سرویسی سخت‌تر است و ⁨Distributed Tracing⁩ ارزش پیدا می‌کند؛ و پاسخ فوری ندارید. اگر نتیجه‌ی فوری لازم است، معمولاً درخواست مستقیم ساده‌تر است.

برای قابلیت اطمینان به این‌ها فکر کنید: دوام پیام، تحویل حداقل‌یک‌بار با ⁨Subscriber⁩های ⁨Idempotent⁩، ⁨Ordering Key⁩، مدیریت ⁨Dead Letter⁩، و ⁨Transactional Outbox⁩. ممنون که تا پایان همراه بودید.

</div>
-->
