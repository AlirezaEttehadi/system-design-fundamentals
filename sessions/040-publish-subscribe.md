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
<ScArrow :x1="220" :y1="76" :x2="67" :y2="118" color="#fb7185" :width="1.8" flow />
<ScArrow :x1="220" :y1="76" :x2="172" :y2="118" color="#fb7185" :width="1.8" flow />
<ScArrow :x1="220" :y1="76" :x2="277" :y2="118" color="#fb7185" :width="1.8" flow />
<ScArrow :x1="220" :y1="76" :x2="380" :y2="118" color="#fb7185" :width="1.8" flow />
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

سلام، خوش اومدید. جلسه‌ی چهلم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨Publish-Subscribe⁩، همون ⁨Pub/Sub⁩.

فرض کنید یه سفارش توی فروشگاه آنلاین. باید موجودی رزرو بشه، ایمیل تأیید بره، ⁨Analytics⁩ ثبت بشه، و ⁨Fraud Check⁩ هم انجام بشه. اگه سرویس سفارش مستقیم به همه‌ی این سرویس‌ها ⁨Call⁩ بزنه، هم ⁨Coupling⁩ سخت می‌شه و هم تأخیر‌ها روی هم می‌شینن. هر واکنش جدید یعنی تغییر توی خود سرویس سفارش.

تو حدود دوازده دقیقه می‌بینیم ⁨Pub/Sub⁩ چطور یه رویداد رو به چند ⁨Subscriber⁩ مستقل پخش می‌کنه. بدون این‌که ناشر بدونه کی‌ها گوش می‌دن.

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
<ScArrow :x1="200" :y1="140" :x2="280" :y2="140" color="#5eead4" :width="2.6" flow />
<text x="240" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">publish</text>
<rect x="300" y="70" width="260" height="140" rx="18" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="430" y="112" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">orders topic</text>
<text x="430" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Broker routes by topic</text>
<rect x="350" y="158" width="160" height="32" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="430" y="179" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-family="var(--slidev-font-mono)">OrderPlaced</text>
</g>
<g class="sc-in" style="--d:.26s">
<ScArrow :x1="560" :y1="76" :x2="660" :y2="76" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="560" :y1="140" :x2="660" :y2="140" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="560" :y1="204" :x2="660" :y2="204" color="#7dd3fc" :width="2" flow />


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

توی ⁨Pub/Sub⁩ سه نقش اصلی داریم. ⁨Publisher⁩ رویداد رو می‌فرسته، ⁨Broker⁩ اون رو روی یه ⁨Topic⁩ مدیریت می‌کنه، و ⁨Subscriber⁩ها نسخه‌ی خودشون رو می‌گیرن.

سرویس سفارش یه رویداد ⁨OrderPlaced⁩ رو روی ⁨Topic⁩ مربوط به سفارش‌ها ⁨Publish⁩ می‌کنه. بدون این‌که بدونه چه سرویس‌هایی ⁨Subscribe⁩ کردن. همین جداسازی، هسته‌ی الگوست. ناشر و مشترک همدیگه رو نمی‌شناسن. فقط روی یه نام ⁨Topic⁩ جمع می‌شن.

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
<ScArrow :x1="160" :y1="155" :x2="230" :y2="155" color="#5eead4" :width="2.2" flow />
<rect x="250" y="115" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="325" y="152" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">orders topic</text>
<text x="325" y="174" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">broker</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="400" :y1="64" :x2="490" :y2="64" color="#7dd3fc" :width="1.8" flow />
<ScArrow :x1="400" :y1="136" :x2="490" :y2="136" color="#7dd3fc" :width="1.8" flow />
<ScArrow :x1="400" :y1="208" :x2="490" :y2="208" color="#7dd3fc" :width="1.8" flow />
<ScArrow :points="[[400,231],[430,250],[555,277]]" color="#7dd3fc" :width="1.8" flow />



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

⁨Broker⁩ برای هر ⁨Subscription⁩ یه نسخه‌ی جدا می‌سازه و به موجودی، ایمیل، ⁨Analytics⁩ و ⁨Fraud⁩ می‌رسونه. این تحویل یک‌به‌چند رو ⁨Fan-out⁩ می‌گیم.

نکته‌ی مهم: بعداً می‌تونید سرویس پیشنهاد رو هم ⁨Subscribe⁩ کنید. بدون تغییر توی سرویس سفارش. ناشر فقط رویداد رو می‌فرسته. فهرست مشترکین می‌تونه رشد کنه.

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
<ScArrow :x1="150" :y1="75" :x2="210" :y2="75" color="#d8b4fe" :width="2.2" flow />
<rect x="230" y="48" width="140" height="54" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="300" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Queue</text>
<ScArrow :x1="300" :y1="102" :x2="300" :y2="130" color="#34d399" :width="2" flow />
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
<ScArrow :x1="630" :y1="75" :x2="690" :y2="75" color="#5eead4" :width="2.2" flow />
<rect x="710" y="48" width="150" height="54" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="785" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic</text>
<ScArrow :points="[[745,102],[745,192],[570,192]]" color="#7dd3fc" :width="1.8" flow />
<ScArrow :points="[[785,102],[785,165]]" color="#7dd3fc" :width="1.8" flow />
<ScArrow :points="[[825,102],[825,192],[875,192]]" color="#7dd3fc" :width="1.8" flow />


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

فرق کلیدی رو فراموش نکنید. ⁨Pub/Sub⁩ پیام رو به هر ⁨Subscription⁩ می‌فرسته. صف کار رو به یه ⁨Consumer⁩ از یه استخر می‌ده.

هدف صف توزیع کاره. مثلاً «این ویدیو رو ⁨Transcode⁩ کن». هدف ⁨Pub/Sub⁩ پخش رویداده. مثلاً «سفارش ثبت شد» تا همه واکنش نشون بدن. قاعده‌ی سرانگشتی: صف برای توزیع کار. ⁨Pub/Sub⁩ برای پخش رویداد.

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
<ScArrow :x1="160" :y1="145" :x2="230" :y2="145" color="#5eead4" :width="2.2" flow />
<rect x="250" y="100" width="160" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.7" />
<text x="330" y="135" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">SNS Topic</text>
<text x="330" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">fan-out</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="410" :y1="69" :x2="500" :y2="69" color="#d8b4fe" :width="1.8" flow />
<ScArrow :x1="410" :y1="145" :x2="500" :y2="145" color="#d8b4fe" :width="1.8" flow />
<ScArrow :x1="410" :y1="221" :x2="500" :y2="221" color="#d8b4fe" :width="1.8" flow />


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
<ScArrow :x1="650" :y1="69" :x2="740" :y2="69" color="#34d399" :width="1.8" flow />
<ScArrow :x1="650" :y1="145" :x2="740" :y2="145" color="#34d399" :width="1.8" flow />
<ScArrow :x1="650" :y1="221" :x2="740" :y2="221" color="#34d399" :width="1.8" flow />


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

الگوی رایج اینه که یه ⁨Topic⁩ به چند صف جدا، یکی برای هر ⁨Subscriber⁩، وصل بشه. مثلاً ⁨SNS⁩ که به صف‌های ⁨SQS⁩ تغذیه می‌کنه.

⁨Topic⁩ کار ⁨Fan-out⁩ رو انجام می‌ده. هر صف کار همون سرویس رو بافر می‌کنه. در نتیجه هر سرویس با سرعت خودش پیش می‌ره و پس‌ماند یکی، اون یکی رو قفل نمی‌کنه.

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
<ScArrow :x1="150" :y1="85" :x2="210" :y2="85" color="#5eead4" :width="2.2" flow />
<rect x="230" y="35" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="330" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Topic / Broker</text>
<text x="330" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">2 · durable store</text>
<text x="330" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">then ack publisher</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<ScArrow :x1="430" :y1="47" :x2="520" :y2="47" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="430" :y1="112" :x2="520" :y2="112" color="#7dd3fc" :width="2" flow />
<rect x="520" y="20" width="170" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="605" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub · Inventory</text>
<text x="605" y="63" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy available</text>
<rect x="520" y="85" width="170" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="605" y="110" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Sub · Email</text>
<text x="605" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">copy available</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :x1="690" :y1="47" :x2="760" :y2="47" color="#34d399" :width="1.8" flow />
<ScArrow :x1="690" :y1="112" :x2="760" :y2="112" color="#34d399" :width="1.8" flow />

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

مسیر زندگی پیام رو ببینید. ⁨Publisher⁩ به ⁨Topic⁩ می‌فرسته. ⁨Broker⁩ قبل از تأیید به ناشر، پیام رو بادوام ذخیره می‌کنه. بعد برای هر ⁨Subscription⁩ یه کپی در دسترس می‌شه. و هر ⁨Consumer⁩ بعد از پردازش خودش ⁨Acknowledge⁩ می‌کنه.

مسیر‌ها مستقلن. همین استقلال باعث می‌شه پیشرفت هر ⁨Subscription⁩ جدا باشه. موضوع اسلاید بعد.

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
<ScArrow :x1="170" :y1="55" :x2="250" :y2="55" color="#34d399" :width="1.8" />
<ScArrow :x1="170" :y1="85" :x2="250" :y2="85" color="#fb7185" :width="1.8" />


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

هر ⁨Subscription⁩ پیشرفت خودش رو جداگانه ردیابی می‌کنه. اگه ⁨Analytics⁩ کند باشه، پس‌ماند خودش بزرگ می‌شه. ولی ایمیل می‌تونه ادامه بده. پس‌ماند یه ⁨Subscriber⁩ کند نباید ⁨Subscription⁩های مستقل رو مسدود کنه.

تحویل ممکنه تکرار بشه. اگه قبل از ⁨Acknowledgment⁩ کرش رخ بده، پیام می‌تونه دوباره برسه. پس ⁨Subscriber⁩ها باید ⁨Idempotent⁩ باشن. پردازش تکراری نباید اثر مخرب بسازه.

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
<ScArrow :x1="180" :y1="75" :x2="250" :y2="75" color="#f4c14a" :width="2.4" flow />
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
<ScArrow :x1="680" :y1="75" :x2="750" :y2="75" color="#7dd3fc" :width="2.4" flow />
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

توی ⁨Push⁩، ⁨Broker⁩ به ⁨Endpoint⁩ مشترک ⁨Call⁩ می‌زنه. راه‌اندازی ساده‌تره و سرعت رو ⁨Broker⁩ کنترل می‌کنه. ولی ⁨Endpoint⁩ باید در دسترس باشه. مثال‌های فصل: ⁨Amazon SNS⁩ و ⁨Google Cloud Pub/Sub push⁩.

توی ⁨Pull⁩، ⁨Subscriber⁩ خودش دسته پیام می‌خواد. نرخ و ⁨Batching⁩ دست خودشه، ولی باید ⁨Worker⁩های ⁨Polling⁩ اجرا کنه. مثال‌ها: ⁨Kafka⁩ و ⁨Google Cloud Pub/Sub pull⁩. معمولاً ⁨Pull⁩ برای پردازش پرحجم بک‌اند مناسب‌تره و ⁨Push⁩ برای ⁨Serverless⁩ و یکپارچه‌سازی ساده‌تر. اینا تنها حالت‌های پشتیبانی‌شده نیستن. فقط مثال‌های هم‌راستا با منبع درسن.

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
<ScArrow :x1="180" :y1="115" :x2="250" :y2="115" color="#5eead4" :width="2.2" flow />
<rect x="270" y="70" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="360" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Redis Pub/Sub</text>
<text x="360" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no retention</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<ScArrow :x1="450" :y1="80" :x2="540" :y2="80" color="#34d399" :width="1.8" flow />
<ScArrow :points="[[450,135],[500,135],[500,160],[540,160]]" color="#fb7185" :width="1.8" dashed />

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

⁨Redis Pub/Sub⁩ از نوع زودگذره. پیام فقط به کسایی می‌رسه که لحظه‌ی ⁨Publish⁩ متصلن و بعد ناپدید می‌شه. ⁨Subscriber⁩ قطع‌شده نه پس‌ماند می‌گیره و نه ⁨Replay⁩.

برای سیگنال‌های گذرا مناسبه. مثل موقعیت نشانگر، نشانه‌ی تایپ، و حضور زنده. اگه نیاز به نگه داشتن و بازپخش دارید، برید سراغ سیستم بادوام.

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

سیستم‌های بادوام مثل ⁨Google Cloud Pub/Sub⁩ یا ⁨SNS⁩ با ⁨SQS⁩ پیام رو نگه می‌دارن و پیشرفت رو با ⁨Acknowledgment⁩ مشترک دنبال می‌کنن.

توی ⁨Kafka⁩ پیام‌ها توی یه لاگ فقط‌الحاقی ⁨Retain⁩ می‌شن و ⁨Consumer Group⁩ها ⁨Offset⁩ رو ردیابی می‌کنن. برای همین ⁨Replay⁩ ممکنه. مثلاً بعد از رفع باگ یا برای بازسازی وضعیت یه سرویس جدید. ⁨Replay⁩ می‌تونه پردازش تکراری بسازه. پس باز هم ⁨Idempotency⁩ لازمه.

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

ترتیب سراسری روی یه ⁨Topic⁩ معمولاً تضمین نمی‌شه. ⁨Partition⁩ها یا سرور‌های مختلف و ⁨Retry⁩ می‌تونن تحویل رو به‌هم بریزن.

توی مثال ⁨Kafka⁩، رویداد‌های یه سفارش با یه ⁨Key⁩ به همون ⁨Partition⁩ می‌رن و می‌تونن به‌ترتیب پردازش بشن. سفارش‌های متفاوت موازی می‌مونن. بده‌بستان: ترتیب برای یه ⁨Key⁩ داغ، موازی‌سازی همون کلید رو کم می‌کنه. وقتی ترتیب تضمین نیست، شماره‌ی نسخه کمک می‌کنه رویداد کهنه رو نادیده بگیرید.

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
<ScArrow :x1="170" :y1="130" :x2="240" :y2="130" color="#f4c14a" :width="1.8" />
<ScArrow :x1="170" :y1="160" :x2="240" :y2="160" color="#7dd3fc" :width="1.8" />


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

توی ⁨Consumer Group⁩ها: هر گروه همه‌ی رویداد‌ها رو می‌گیره. ⁨Worker⁩های داخل یه گروه کار همون ⁨Subscription⁩ رو بین خودشون تقسیم می‌کنن. ایمیل و ⁨Analytics⁩ می‌تونن گروه‌های مستقل باشن.

توی ⁨Kafka⁩، هر ⁨Partition⁩ در یه زمان به یه ⁨Consumer⁩ از گروه اختصاص پیدا می‌کنه. پس تعداد ⁨Partition⁩ سقف موازی‌سازی اون گروهه. ⁨Consumer Lag⁩ نشون می‌ده پردازش عقب افتاده.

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
<ScArrow :x1="220" :y1="125" :x2="260" :y2="125" color="#f4c14a" :width="2" flow />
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
<ScArrow :x1="680" :y1="125" :x2="720" :y2="125" color="#f4c14a" :width="2" flow />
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

مسئله‌ی ⁨Dual-write⁩ این‌جاست. اول سفارش رو توی ⁨Database⁩ ذخیره می‌کنید و بعد ⁨Publish⁩ می‌کنید. اگه بین این دو کرش کنید، سفارش هست ولی رویداد نیست.

اگه اول ⁨Publish⁩ کنید و بعد ذخیره، ممکنه رویدادی برای سفارشی بره که هرگز ذخیره نشده. دو نوشتن جدا روی دو سیستم، مرز خرابی می‌سازه. راه‌حل رایج رو اسلاید بعد می‌بینیم. ⁨Transactional Outbox⁩.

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
<ScArrow :x1="310" :y1="150" :x2="380" :y2="150" color="#5eead4" :width="2.2" flow />
<rect x="400" y="70" width="200" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="500" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Background relay</text>
<text x="500" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reads outbox</text>
<text x="500" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">publishes to broker</text>
<text x="500" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">resumes after crash</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<ScArrow :x1="600" :y1="150" :x2="660" :y2="150" color="#d8b4fe" :width="2.2" flow />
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

توی ⁨Transactional Outbox⁩، یه ⁨Transaction⁩ توی ⁨Database⁩ هم سفارش و هم ردیف ⁨Outbox⁩ رو می‌نویسه. بعد یه ⁨Relay⁩ پس‌زمینه رویداد رو به ⁨Broker⁩ می‌فرسته و بعد از کرش می‌تونه ادامه بده.

با این حال اگه ⁨Relay⁩ بعد از ⁨Publish⁩ و قبل از علامت «ارسال‌شده» کرش کنه، ممکنه دوباره ⁨Publish⁩ کنه. پس ⁨Subscriber⁩ها همچنان باید ⁨Idempotent⁩ بمونن. ⁨Debezium⁩ می‌تونه به‌جای ⁨Polling⁩ مکرر جدول ⁨Outbox⁩، تغییرات رو از ⁨Transaction Log⁩ پایگاه داده بخونه.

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

نام رویداد باید بگه چه اتفاقی افتاده. مثل ⁨OrderPlaced⁩. نه این‌که به سرویس دیگه دستور بده. مثل ⁨SendEmail⁩.

فیلد‌های رایج: شناسه‌ی رویداد، نوع، زمان، نسخه‌ی ⁨Schema⁩، و ⁨Payload⁩. برای تکامل امن ⁨Schema⁩، فیلد اختیاری اضافه کنید و از حذف یا تغییرنام فیلد‌های موجود بپرهیزید. ⁨Schema Registry⁩ و قالب‌هایی مثل ⁨Avro⁩ یا ⁨Protocol Buffers⁩ کمک می‌کنن. نام ⁨Topic⁩ها رو دامنه‌محور و قابل پیش‌بینی بذارید و در صورت نیاز از فیلتر ویژگی سمت ⁨Broker⁩ استفاده کنید. مثال کامل ⁨JSON⁩ توی منبع درس جای خالی داره. اون رو اختراع نمی‌کنیم.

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

⁨Pub/Sub⁩ کجا مناسبه؟ رویداد‌های سفارش و پرداخت، ردیابی فعالیت، اعلان‌ها، باطل‌سازی ⁨Cache⁩، و تبادل پیام بین سرور‌های ⁨WebSocket⁩.

بده‌بستان‌ها: پردازش ناهمگام ⁨Eventual Consistency⁩ می‌اره. اشکال‌زدایی بین‌سرویسی سخت‌تره و ⁨Distributed Tracing⁩ ارزش پیدا می‌کنه. و پاسخ فوری ندارید. اگه نتیجه‌ی فوری لازم باشه، معمولاً درخواست مستقیم ساده‌تره.

برای قابلیت اطمینان به اینا فکر کنید. دوام پیام، تحویل حداقل یک‌بار با ⁨Subscriber⁩های ⁨Idempotent⁩، ⁨Ordering Key⁩، مدیریت ⁨Dead Letter⁩، و ⁨Transactional Outbox⁩. مرسی که تا آخر همراه بودید.

</div>
-->
