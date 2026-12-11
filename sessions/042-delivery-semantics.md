---
theme: default
title: Delivery Semantics
info: |
  Delivery Semantics — System Design Fundamentals, Session 42.
  A Persian-narrated educational video covering ambiguous silence,
  at-most-once, at-least-once, exactly-once delivery vs processing,
  Kafka idempotent producers and transactions, idempotent consumers,
  deduplication, external side effects, windows, and end-to-end guarantees.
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
  ogTitle: Delivery Semantics
  ogDescription: At-most-once, at-least-once, and effectively-once processing
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 42</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Delivery Semantics:<br><span style="color:#99f6e4">Silence Is Ambiguous</span></h1>
<div class="mt-3 text-base muted leading-snug">Order service asks Payment to charge $50 — and hears nothing back.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Producer</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Network</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Payment</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">No reply</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="130" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="85" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Order</text>
<text x="85" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">sender</text>
<rect x="310" y="40" width="130" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="375" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Payment</text>
<text x="375" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">charge $50</text>
<ScArrow :x1="160" :y1="70" :x2="300" :y2="70" color="#5eead4" :width="2.2" flow />
<text x="230" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Charge $50</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="300" :y1="95" :x2="170" :y2="95" color="#fb7185" :width="2.2" dashed />
<ScArrow :x1="220" :y1="82" :x2="250" :y2="108" color="#fb7185" :width="2.4" />
<ScArrow :x1="250" :y1="82" :x2="220" :y2="108" color="#fb7185" :width="2.4" />
<text x="230" y="128" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">No response</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="20" y="160" width="420" height="40" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="230" y="186" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">1 · Request lost — charge never ran</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="20" y="212" width="420" height="40" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="230" y="238" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">2 · Charge ran — response lost</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="20" y="264" width="420" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="230" y="290" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">3 · Payment still working</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام. به جلسه‌ی چهل‌ودوم از System Design Foundations خوش اومدید. امروز می‌ریم سراغ Delivery Semantics. یعنی وقتی یه پیام تو شبکه گم می‌شه، دوباره می‌رسه، یا بی‌جواب می‌مونه، واقعاً چه تضمینی داریم؟

فرض کنید سرویس سفارش از سرویس پرداخت می‌خواد کارت رو $50 شارژ کنه، ولی هیچ پاسخی برنمی‌گرده. از دید فرستنده، سکوت فقط سکوته. سه تا حالت ممکنه: درخواست اصلاً نرسیده و شارژ اجرا نشده. شارژ انجام شده ولی جواب گم شده. یا سرویس پرداخت هنوز مشغول کاره. از بیرون هر سه تا یکی به نظر میان.

تو این حدود دوازده دقیقه سه تا تضمین تحویل رو می‌بینیم، می‌گیم تکراری‌ها از کجا میان، فرق Delivery و Processing چیه، ابزارهای Kafka چی هستن، Idempotency سمت مصرف‌کننده چطور کار می‌کنه، و تضمین انتها به انتها یعنی چی. فقط همون مرزهایی که خودِ درس مشخص کرده.

</div>
-->

---
layout: default
class: sc
section: Guarantees
---

<div class="sc-kicker">Guarantees · Three Choices</div>

# Three Delivery Guarantees

<div class="sc-lead">Each guarantee is a trade-off around loss and duplication — not a free upgrade.</div>

<table class="sc-table mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 22%">Guarantee</th>
<th style="width: 26%">Retry</th>
<th style="width: 28%">Acknowledgment</th>
<th style="width: 24%">Main risk</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a; font-weight:700">At-most-once</td>
<td>No retry / no redelivery</td>
<td>Before processing</td>
<td class="out">Unrecoverable loss</td>
</tr>
<tr>
<td style="color:#99f6e4; font-weight:700">At-least-once</td>
<td>Retry until ACK</td>
<td>After processing</td>
<td class="out">Duplicates</td>
</tr>
<tr>
<td style="color:#e9d5ff; font-weight:700">Exactly-once</td>
<td>Retry + dedupe</td>
<td>Processing effectively once</td>
<td class="up">Hard across systems</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card sc-in mt-3" style="--d:.12s; padding: 0.65rem 1rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.95rem; color: #fde68a; font-weight: 700">Loss vs duplication — you choose which failure mode you can live with</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه تا برچسب معروف برای تضمین تحویل پیام اینا هستن: At-most-once، At-least-once، و Exactly-once. هر کدوم یه trade-off مشخصه دورِ از دست رفتن و تکرار. ارتقای رایگان نیست.

تو At-most-once پیام حداکثر یه بار می‌رسه. معمولاً Retry و تحویل دوباره نداریم، و تأیید اغلب قبل از پردازشه. پس ممکنه پیام برای همیشه گم بشه. تو At-least-once فرستنده تا وقتی ACK نگیره Retry می‌کنه، و مصرف‌کننده بعد از پردازش تأیید می‌کنه. از دست رفتن کم می‌شه، ولی تکراری‌ها طبیعین. Exactly-once همون چیزیه که خیلی‌ها می‌خوان. ولی روی شبکه‌ی غیرقابل‌اعتماد باید دقیق بگیم منظورمون تحویله یا پردازش مؤثر.

</div>
-->

---
layout: default
class: sc
section: At-most-once
---

<div class="sc-kicker">At-most-once · Kafka Batch</div>

# At-Most-Once: Commit Before Process

<div class="sc-lead">Send once, no retry. Acknowledge or commit first — then process. Crash can lose work forever.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="160" height="70" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="110" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Kafka log</text>
<text x="110" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">offsets 100–109</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="200" :y1="75" :x2="270" :y2="75" color="#5eead4" :width="2.2" flow />
<rect x="290" y="40" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="390" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="390" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">reads batch</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="500" :y1="75" :x2="560" :y2="75" color="#f4c14a" :width="2.2" flow />
<rect x="580" y="40" width="310" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="735" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Commit offset 110</text>
<text x="735" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">before finishing work</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="120" y="150" width="680" height="56" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Process 100 → 101 → 102 · then crash</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="120" y="230" width="680" height="56" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="265" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">103–109 never redelivered · permanent loss</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

At-most-once یعنی پیام حداکثر یه بار تحویل داده می‌شه. یه بار بفرستید، Retry نکنید، و تأیید یا Commit رو قبل از پردازش انجام بدید. سربار کمه. ولی اگه پیام گم بشه، دیگه برنمی‌گرده.

مثال Kafka تو منبع اینه. مصرف‌کننده Offsetهای 100 تا 109 رو می‌خونه، بعد بلافاصله Offset 110 رو Commit می‌کنه، و وسط پردازش، بعد از 102، کرش می‌کنه. چون پیشرفت از قبل ذخیره شده، پیام‌های 103 تا 109 دیگه دوباره تحویل داده نمی‌شن. برای همیشه رفتن. این دقیقاً همون ریسک At-most-once ـه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">At-most-once · When It Fits</div>

# When At-Most-Once Makes Sense

<div class="sc-lead">Gaps are fine for signals. Loss is unacceptable for money, stock, and account changes.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.65rem">Acceptable gaps</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.55">
Metrics samples · debug logs · live location · typing indicators · presence
</div>
<div class="mt-3 sc-chip teal" style="font-size: 0.62rem">Redis Pub/Sub</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">Disconnected subscriber misses the message</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.75rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.65rem">Loss unacceptable</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.55">
Orders · payments · account changes · inventory updates
</div>
<div class="mt-3" style="font-size: 0.85rem; color: #fda4af; font-weight: 700">Do not choose at-most-once here</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

At-most-once وقتی منطقیه که یه فاصله یا یه نمونه‌ی از دست رفته هزینه‌ش کم باشه. نمونه‌های Metrics، Logهای دیباگ، به‌روزرسانی موقعیت زنده، نشانگر تایپ، و وضعیت حضور. Redis Pub/Sub مثال رایجه تو منبع. اگه مشترک قطع باشه، اون پیام رو از دست می‌ده و معمولاً کسی دوباره نمی‌فرستتش.

ولی برای سفارش، پرداخت، تغییر حساب، و به‌روزرسانی موجودی، گم شدن پیام قابل قبول نیست. اونجا می‌ریم سراغ تضمین‌هایی که پیام رو نگه می‌دارن. حتی اگه بهایش این باشه که گاهی تکراری بشه.

</div>
-->

---
layout: default
class: sc
section: At-least-once
---

<div class="sc-kicker">At-least-once · Normal &amp; Crash</div>

# At-Least-Once: ACK After Processing

<div class="sc-lead">Broker stores → consumer processes → consumer ACKs. Crash before ACK means redelivery.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="140" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="90" y="66" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Producer</text>
<ScArrow :x1="170" :y1="60" :x2="230" :y2="60" color="#d8b4fe" :width="2.2" flow />
<rect x="250" y="20" width="160" height="80" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="330" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Broker</text>
<text x="330" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stores message</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="420" :y1="60" :x2="490" :y2="60" color="#34d399" :width="2.2" flow />
<rect x="510" y="20" width="180" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="600" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="600" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">processes</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="510" :y1="70" :x2="420" :y2="70" color="#5eead4" :width="2" dashed />
<text x="465" y="98" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">ACK after work</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="80" y="140" width="760" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="176" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">Crash before ACK → broker redelivers the same message</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="40" y="230" width="840" height="52" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="262" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">
SQS standard · RabbitMQ manual ACK · Kafka commit-after-process · most webhooks
</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو At-least-once جریان عادی اینه. Broker پیام رو ذخیره می‌کنه، مصرف‌کننده پردازش می‌کنه، بعد ACK می‌فرسته. Producer تا وقتی تأیید نگیره Retry می‌کنه. مصرف‌کننده هم معمولاً بعد از پردازش موفق تأیید می‌ده.

اگه مصرف‌کننده قبل از ACK کرش کنه، Broker پیام رو دوباره تحویل می‌ده. مثال‌های منبع: صف‌های استاندارد SQS، RabbitMQ با Acknowledgment دستی، مصرف‌کننده‌های Kafka که Offset رو بعد از پردازش Commit می‌کنن، و بیشتر ارائه‌دهنده‌های Webhook. پیام گم نمی‌شه. ولی ممکنه بیشتر از یه بار برسه.

</div>
-->

---
layout: default
class: sc
section: Duplicates
---

<div class="sc-kicker">At-least-once · Duplicate Paths</div>

# Four Common Sources of Duplicates

<div class="sc-lead">Under at-least-once delivery, duplicates are a normal operational condition.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="430" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="235" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">1 · Producer retry after lost ACK</text>
<text x="235" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Broker stored it · ACK never arrived</text>
<text x="235" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Producer sends again</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="470" y="20" width="430" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="685" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">2 · Crash after work, before ACK</text>
<text x="685" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Business effect done</text>
<text x="685" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Offset / ACK not committed</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="20" y="160" width="430" height="120" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="235" y="195" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">3 · SQS visibility timeout</text>
<text x="235" y="225" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Still processing · timeout expires</text>
<text x="235" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Another consumer receives it</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="470" y="160" width="430" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="685" y="195" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">4 · Kafka rebalance</text>
<text x="685" y="225" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Partition reassigned</text>
<text x="685" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Offsets not yet committed</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو At-least-once تکراری‌ها عجیب نیستن. منبع چهار تا منشأ رایج آورده.

اول: ACK مربوط به Producer گم می‌شه، در حالی که Broker پیام رو ذخیره کرده. Producer دوباره می‌فرسته. دوم: مصرف‌کننده کار کسب‌وکار رو انجام می‌ده، ولی قبل از ACK یا Commit Offset کرش می‌کنه. پیام دوباره میاد. سوم: تو SQS، Visibility Timeout تموم می‌شه در حالی که پردازش هنوز ادامه داره، و یه مصرف‌کننده‌ی دیگه همون پیام رو برمی‌داره. چهارم: تو Kafka، Rebalance گروه مصرف‌کننده یه Partition رو قبل از Commit Offset جابه‌جا می‌کنه. طراحی درست فرض می‌کنه تکراری‌ها اتفاق می‌افتن.

</div>
-->

---
layout: default
class: sc
section: Exactly-once
---

<div class="sc-kicker">Exactly-once · Delivery vs Processing</div>

# Exactly-Once: Delivery vs Processing

<div class="sc-lead">No response forces a choice: retry and risk a duplicate, or skip and risk loss.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="380" height="100" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="230" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Unreliable network</text>
<text x="230" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Sender sees silence — not truth</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="500" y="30" width="180" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="590" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Retry</text>
<text x="590" y="98" text-anchor="middle" fill="#fda4af" style="font-size: 12px">duplicate risk</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="700" y="30" width="180" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">No retry</text>
<text x="790" y="98" text-anchor="middle" fill="#fda4af" style="font-size: 12px">loss risk</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="40" y="160" width="400" height="110" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="240" y="205" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Exactly-once delivery</text>
<text x="240" y="235" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Network cannot guarantee this</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="480" y="160" width="400" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="680" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Exactly-once processing</text>
<text x="680" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Effectively-once via dedupe / idempotency</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

روی شبکه‌ی غیرقابل‌اعتماد، فرستنده‌ای که جواب نمی‌گیره فقط دو تا راه داره. یا Retry کنه و ریسک تکراری رو بپذیره، یا Retry نکنه و ریسک از دست رفتن رو بپذیره. خودِ شبکه نمی‌تونه Exactly-once Delivery رو تضمین کنه.

باید Delivery رو از Processing جدا کنیم. گاهی به پردازش مؤثرِ یه‌باره می‌گن Effectively-once. یعنی حتی اگه پیام چند بار تحویل بشه، با ترکیب At-least-once Delivery و Deduplication یا Idempotency، اثر کسب‌وکار فقط یه بار اعمال می‌شه. از این به بعد اگه کسی گفت دقیقاً یه بار، بپرسید منظورش تحویله یا پردازش.

</div>
-->

---
layout: default
class: sc
section: Kafka Producer
---

<div class="sc-kicker">Kafka · Idempotent Producer</div>

# Kafka Idempotent Producer

<div class="sc-lead">Same producer ID + sequence number on retry — Kafka stores once and discards the duplicate.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="80" width="180" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="120" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Producer</text>
<text x="120" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ID + seq N</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="220" :y1="120" :x2="300" :y2="120" color="#d8b4fe" :width="2.4" flow />
<text x="260" y="105" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">1st send</text>
<rect x="320" y="60" width="240" height="140" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="440" y="115" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Kafka</text>
<text x="440" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">stores message once</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="320" :y1="150" :x2="220" :y2="150" color="#fb7185" :width="2.2" dashed />
<ScArrow :x1="250" :y1="138" :x2="280" :y2="162" color="#fb7185" :width="2.2" />
<ScArrow :x1="280" :y1="138" :x2="250" :y2="162" color="#fb7185" :width="2.2" />
<text x="270" y="185" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">ACK lost</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="220" :y1="200" :x2="300" :y2="200" color="#f4c14a" :width="2.2" flow />
<text x="260" y="222" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">retry same ID+seq</text>
<rect x="600" y="90" width="290" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="745" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Duplicate discarded</text>
<text x="745" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">producer-retry only</text>
</g>
</svg>
<div v-click class="sc-card sc-in mt-1" style="--d:.16s; padding: 0.45rem 0.9rem; text-align: center">
<div style="font-size: 0.85rem; color: #99f6e4">Recent Kafka versions enable idempotent producer by default</div>
</div>
<!--
<div dir="rtl" lang="fa">

Idempotent Producer تو Kafka برای تکراری‌هایی ساخته شده که از Retry خودِ Producer میان. Producer یه شناسه داره و هر پیام یه شماره‌ی ترتیب. ارسال اول ذخیره می‌شه. اگه ACK گم بشه و همون شناسه و همون شماره دوباره بیاد، Kafka تکراری رو می‌شناسه و دور می‌ندازه.

منبع می‌گه تو نسخه‌های اخیر Kafka این قابلیت به‌صورت پیش‌فرض فعاله. دامنه‌ی این ادعا رو کوچیک نگه دارید. این جلوی تکراریِ Retry سمت Producer رو می‌گیره. نه همه‌ی مسیرهای تکراریِ کل سیستم رو.

</div>
-->

---
layout: default
class: sc
section: Kafka TX
---

<div class="sc-kicker">Kafka · Transactions</div>

# Kafka Transactions: Broker-to-Broker

<div class="sc-lead">Output writes and input offset commits succeed together — or neither does. External side effects are out of scope.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="90" width="150" height="80" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="95" y="128" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Input topic</text>
<text x="95" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">read</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="180" :y1="130" :x2="240" :y2="130" color="#5eead4" :width="2.2" flow />
<rect x="260" y="70" width="200" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="360" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Stream processor</text>
<text x="360" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">one Kafka transaction</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="470" :y1="100" :x2="540" :y2="100" color="#d8b4fe" :width="2.2" flow />
<rect x="560" y="40" width="320" height="70" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="720" y="82" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Output messages</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="470" :y1="160" :x2="540" :y2="160" color="#f4c14a" :width="2.2" flow />
<rect x="560" y="140" width="320" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="720" y="182" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Commit input offsets</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="80" y="240" width="760" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="270" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">
read_committed · processing.guarantee=exactly_once_v2 · not DB / email / payments
</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

Kafka Transactions برای پردازش جریان داخل خودِ Kafka ـه. پردازنده از Topic ورودی می‌خونه، پیام‌های خروجی می‌نویسه، و Offset ورودی رو تو همون تراکنش Commit می‌کنه. یا هر دو موفق می‌شن، یا هیچ‌کدوم.

مصرف‌کننده‌های read_committed فقط خروجی تراکنش‌های کامل‌شده رو می‌بینن. برای Kafka Streams منبع از processing.guarantee=exactly_once_v2 اسم می‌بره. محدوده‌ی این تضمین داده‌ی داخل Kafka ـه. نه نوشتن دیتابیس خارجی، نه ایمیل، نه فراخوانی API پرداخت.

</div>
-->

---
layout: default
class: sc
section: Idempotent
---

<div class="sc-kicker">Consumers · Idempotency</div>

# Idempotent Consumers

<div class="sc-lead">Same result whether the operation runs once or repeatedly — the practical defense against redelivery.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.7rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.65rem">Safe to repeat</div>
<ul class="sc-list pros mt-2" style="font-size: 0.8rem; gap: 0.35rem">
<li class="item">Set order status to <code>SHIPPED</code></li>
<li class="item">Upsert profile by user ID</li>
<li class="item">Delete session by ID</li>
<li class="item">Put object at a known key</li>
</ul>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.7rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.65rem">Not safe to repeat</div>
<ul class="sc-list cons mt-2" style="font-size: 0.8rem; gap: 0.35rem">
<li class="item">Add $10 to a balance</li>
<li class="item">Insert with a random ID</li>
<li class="item">Increment a counter</li>
<li class="item">Charge a card</li>
</ul>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

عملیات Idempotent عملیاتی‌ه که نتیجه‌ش با یه بار اجرا یا چند بار اجرا یکی می‌مونه. این دفاع عملی در برابر تحویل‌های تکراریه. چون At-least-once رو حذف نمی‌کنه. اثر تکراری رو بی‌ضرر می‌کنه.

مثال‌های امن منبع: گذاشتن وضعیت سفارش روی SHIPPED، Upsert پروفایل با شناسه‌ی کاربر، حذف نشست با شناسه، و گذاشتن شیء روی یه کلید مشخص. مثال‌های ناامن: اضافه کردن $10 به موجودی، درج با شناسه‌ی تصادفی، افزایش شمارنده، و شارژ کارت. اگه عملیات ذاتاً Idempotent نیست، باید تو مرز برنامه Deduplication یا Idempotency Key اضافه کنید.

</div>
-->

---
layout: default
class: sc
section: Dedup
---

<div class="sc-kicker">Deduplication · Message ID</div>

# Deduplication by Message ID

<div class="sc-lead">Check a producer-assigned ID in <code>processed_messages</code>. Skip if seen; otherwise update and record in one DB transaction, then ACK.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="150" height="80" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="105" y="128" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Message</text>
<text x="105" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stable ID</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="190" :y1="130" :x2="250" :y2="130" color="#5eead4" :width="2.2" flow />
<rect x="270" y="70" width="220" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="380" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="380" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">lookup ID</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="500" :y1="100" :x2="560" :y2="100" color="#fb7185" :width="2" />
<rect x="580" y="40" width="310" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="735" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Already present</text>
<text x="735" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">skip · ACK</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<ScArrow :x1="500" :y1="160" :x2="560" :y2="160" color="#34d399" :width="2" flow />
<rect x="580" y="130" width="310" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="735" y="165" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">New ID</text>
<text x="735" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">business update + insert ID</text>
<text x="735" y="208" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same DB transaction · then ACK</text>
</g>
</svg>
<div v-click class="sc-card sc-in mt-1" style="--d:.14s; padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color: #fde68a">Unique constraint on message ID · ID must stay identical across producer retries</div>
</div>
<!--
<div dir="rtl" lang="fa">

یه الگوی رایج اینه. شناسه‌ی پیامی که Producer داده رو تو جدول processed_messages چک کنید. اگه قبلاً هست، تکراری رو رد کنید و ACK بدید. اگه نیست، به‌روزرسانی کسب‌وکار و درج شناسه رو تو همون تراکنش دیتابیس انجام بدید، بعد ACK کنید.

قید یکتایی روی شناسه‌ی پیام یه لایه‌ی محافظ اضافه‌ست. شناسه باید تو Retryهای Producer ثابت بمونه. وگرنه سیستم تکراری رو پیام تازه می‌بینه. کد SQL تو منبع نیومده. اینجا هم از خودمون اختراعش نمی‌کنیم. فقط جریان منطقی رو نگه می‌داریم.

</div>
-->

---
layout: default
class: sc
section: Version
---

<div class="sc-kicker">Deduplication · Conditional Update</div>

# Conditional Updates with a Version

<div class="sc-lead">Apply the change only if the current version is the expected one — a stale retry becomes a no-op.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="50" width="320" height="100" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="220" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Entity version = 41</text>
<text x="220" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">expected next: 42</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="400" :y1="100" :x2="470" :y2="100" color="#34d399" :width="2.4" flow />
<rect x="490" y="50" width="370" height="100" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="675" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">First apply: 41 → 42</text>
<text x="675" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">update succeeds</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="160" y="190" width="600" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="225" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Retry still says “expect 41”</text>
<text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">current is 42 · conditional update does nothing</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

جایگزین منبع اینه. به‌روزرسانی رو فقط وقتی اعمال کنید که نسخه‌ی فعلی همون نسخه‌ی مورد انتظار باشه. مثلاً تغییر از 41 به 42. وقتی پیام تکراری می‌رسه، نسخه دیگه 41 نیست. شرط برقرار نیست و به‌روزرسانی هیچ کاری نمی‌کنه.

این هم، بدون اینکه جزئیات SQL حذف‌شده‌ی منبع رو از خودمون بسازیم، یه No-op امن برای تکرار می‌سازه. وقتی موجودیت نسخه‌دار دارید، شرط روی نسخه می‌تونه جای جدول جداگانه‌ی شناسه‌ی پیام رو بگیره. یا کنارش کار کنه.

</div>
-->

---
layout: default
class: sc
section: Side effects
---

<div class="sc-kicker">External · Payments &amp; Notifications</div>

# External Side Effects

<div class="sc-lead">Business work outside your database needs an external idempotency key — or a conscious trade-off.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="100" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Consumer</text>
<text x="100" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">charge card</text>
<ScArrow :x1="190" :y1="65" :x2="250" :y2="65" color="#fb7185" :width="2.2" />
<rect x="270" y="30" width="180" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="360" y="62" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Payment API</text>
<text x="360" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Stripe example</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="480" y="30" width="420" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="690" y="62" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Crash before recording message ID</text>
<text x="690" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">retry arrives → charge risk</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="40" y="130" width="840" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="460" y="166" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">Use message ID as provider idempotency key · original result returned</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="40" y="210" width="400" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="240" y="240" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Record before send</text>
<text x="240" y="262" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">risk: missing action</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="480" y="210" width="400" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="680" y="240" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Record after send</text>
<text x="680" y="262" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">risk: duplicate · e.g. shipping notice</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اثر جانبی خارجی سخت‌تره. مثال منبع: مصرف‌کننده کارت رو شارژ می‌کنه، قبل از ثبت شناسه‌ی پیام کرش می‌کنه، بعد Retry میاد. اگه ارائه‌دهنده Idempotency Key رو پشتیبانی کنه، مثال منبع Stripe ـه، همون شناسه‌ی پیام رو به‌عنوان کلید بدید تا به‌جای شارژ دوباره، نتیجه‌ی اصلی برگرده. با این محدودیت که ارائه‌دهنده کلید رو نگه می‌داره. تو منبع گفته تعدادی ساعت، نه یه عدد ثابت برای همه.

اگه سرویس همچین پشتیبانی‌ای نداره، باید سبک‌سنگین کنید. یا قبل از ارسال ثبت کنید و ریسک عملِ از دست رفته رو بپذیرید، یا بعد از ارسال ثبت کنید و ریسک تکراری رو. برای اعلان ارسال کالا، منبع می‌گه گاهی یه اعلان تکراری بهتر از اعلان از دست رفته‌ست. این قضاوت کسب‌وکاریه.

</div>
-->

---
layout: default
class: sc
section: Window
---

<div class="sc-kicker">Retention · Deduplication Window</div>

# The Deduplication Window

<div class="sc-lead">Keep processed IDs longer than the maximum plausible delay for a duplicate — forever is not always required.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.6rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.8rem">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Window drivers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">Retry policy · visibility timeouts · consumer downtime</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.6rem">Chapter example</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">SQS FIFO five-minute deduplication window — not a universal duration</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.6rem">Approaches</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">Database cleanup · Redis expiration</div>
</div>
</div>

<table class="sc-table mt-3" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Retention</th>
<th>Trade-off</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fda4af; font-weight:700">Short</td>
<td>Lower storage · late duplicate may slip through</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Long</td>
<td>Safer against delayed retries · more storage</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700">Permanent</td>
<td>Audit trail for important ops such as payments</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

شناسه‌های پردازش‌شده رو نمی‌شه تا ابد نگه داشت. پس به یه پنجره‌ی Deduplication نیاز دارید که از حداکثر تأخیرِ معقول برای یه تکراری طولانی‌تر باشه. عوامل منبع: سیاست Retry، Visibility Timeout، و مدت قطع بودن مصرف‌کننده.

پنجره‌ی پنج‌دقیقه‌ای SQS FIFO مثال این فصله، نه یه مدت جهانی. پاک‌سازی دیتابیس یا انقضای Redis از راه‌های ممکنن. پنجره‌ی کوتاه ذخیره کمتر می‌خواد، ولی تکراری دیر ممکنه رد بشه. پنجره‌ی بلند امن‌تره و گرون‌تر. نگهداری دائمی برای عملیات مهم مثل پرداخت می‌تونه نقش Audit Trail هم داشته باشه.

</div>
-->

---
layout: default
class: sc
section: End-to-end
---

<div class="sc-kicker">End-to-end · Weakest Link</div>

# End-to-End Guarantees

<div class="sc-lead">A guarantee is only as strong as the weakest step on the path.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="10" y="40" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="85" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Producer DB</text>
<text x="85" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">write</text>
</g>
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="170" :y1="75" :x2="210" :y2="75" color="#d8b4fe" :width="2" flow />
<rect x="230" y="40" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="290" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Publish</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="360" :y1="75" :x2="400" :y2="75" color="#d8b4fe" :width="2" flow />
<rect x="420" y="40" width="160" height="70" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="500" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Broker store</text>
<text x="500" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">+ replication</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="590" :y1="75" :x2="630" :y2="75" color="#34d399" :width="2" flow />
<rect x="650" y="40" width="120" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="710" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Process</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="780" :y1="75" :x2="810" :y2="75" color="#34d399" :width="2" flow />
<rect x="820" y="40" width="90" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="865" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">State</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="20" y="140" width="280" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="160" y="170" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Crash: DB write → publish</text>
<text x="160" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">→ transactional outbox</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="320" y="140" width="280" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="170" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">ACK before replication</text>
<text x="460" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">→ wait for replication confirm</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="620" y="140" width="280" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="760" y="170" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Non-idempotent consumer</text>
<text x="760" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">→ duplicate side effects</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="120" y="235" width="680" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="265" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Weakest step defines the real guarantee</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تضمین واقعی، مسیر کامله. نوشتن دیتابیس Producer، Publish، ذخیره‌سازی و Replication تو Broker، پردازش مصرف‌کننده، و به‌روزرسانی وضعیت مصرف‌کننده.

ریسک‌ها و کاهش‌های منبع اینان. کرش بین نوشتن دیتابیس و Publish: Transactional Outbox. یعنی رویداد رو تو همون تراکنش ذخیره کنید و از Outbox منتشر کنید. ACK از Broker قبل از Replication: منتظر تأیید Replication بمون. مصرف‌کننده‌ی غیر Idempotent: اثر جانبی تکراری. تضمین فقط به‌اندازه‌ی ضعیف‌ترین حلقه قویه. تنظیمات Broker به‌تنهایی کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">Close · Choose &amp; Checklist</div>

# Choosing a Guarantee

<div class="sc-lead">Pick the failure mode you can afford — then harden the whole path, not only the broker.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.45rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.52rem">At-most-once</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Metrics · logs · presence · typing · live location</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">At-least-once + idempotent consumers</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Orders · inventory · most business workflows</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.52rem">At-least-once + idempotency key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Payments</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.7rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">At-least-once for notifications</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Occasional duplicate beats a missing one</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.14s; padding: 0.45rem 0.75rem; text-align: center">
<div style="font-size: 0.78rem; color: #e9d5ff">Kafka transactions for broker-to-broker streams · keep external side effects idempotent</div>
</div>

<div v-click class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card good sc-in" style="--d:.16s; padding: 0.4rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.5rem">Checklist</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Idempotent consumers · external keys where supported</div>
</div>
<div class="sc-card good sc-in" style="--d:.18s; padding: 0.4rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.5rem">Checklist</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Long enough dedupe records · examine the whole path</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

انتخاب منبع رو جمع کنیم. برای Metrics، Log، حضور، نشانگر تایپ، و موقعیت زنده، وقتی یه فاصله قابل قبوله، At-most-once. برای سفارش، موجودی، و بیشتر جریان‌های کسب‌وکار: At-least-once به‌علاوه‌ی مصرف‌کننده‌ی Idempotent. برای پرداخت: At-least-once به‌علاوه‌ی Idempotency Key. برای اعلان‌ها: At-least-once، چون گاهی تکراری بهتر از گم شدنه. Kafka Transactions برای پردازش جریان Broker-to-Broker مثل تجمیع‌ها، در حالی که اثرهای خارجی همچنان Idempotent بمونن.

چک‌لیست آخر: مصرف‌کننده‌ها رو Idempotent کنید. جایی که ارائه‌دهنده پشتیبانی می‌کنه از کلید خارجی استفاده کنید. رکوردهای Deduplication رو به‌اندازه‌ی کافی نگه دارید. و کل مسیر پیام رو ببینید، نه فقط تنظیمات Broker. ممنون که تا آخر همراه بودید.

</div>
-->
