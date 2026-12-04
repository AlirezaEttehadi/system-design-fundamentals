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
<path d="M160 70 H300" stroke="#5eead4" stroke-width="2.2" />
<polygon points="300,65 312,70 300,75" fill="#5eead4" />
<text x="230" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Charge $50</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M300 95 H170" stroke="#fb7185" stroke-width="2.2" stroke-dasharray="7 5" />
<line x1="220" y1="82" x2="250" y2="108" stroke="#fb7185" stroke-width="2.4" />
<line x1="250" y1="82" x2="220" y2="108" stroke="#fb7185" stroke-width="2.4" />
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

سلام و خوش اومدید به جلسه‌ی چهل‌ودوم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Delivery Semantics⁩ است: وقتی پیام در شبکه گم می‌شود، تکرار می‌شود، یا بی‌جواب می‌ماند، چه تضمینی واقعاً داریم؟

فرض کنید سرویس سفارش از سرویس پرداخت می‌خواهد کارت را ⁨$50⁩ شارژ کند، ولی هیچ پاسخی برنمی‌گردد. از دید فرستنده، سکوت فقط سکوت است. سه حالت ممکن است: درخواست اصلاً نرسیده و شارژ اجرا نشده؛ شارژ انجام شده ولی پاسخ گم شده؛ یا سرویس پرداخت هنوز مشغول کار است. هر سه از بیرون یکسان به نظر می‌رسند.

در حدود دوازده دقیقه‌ی آینده سه تضمین تحویل، منشأ تکراری‌ها، تفاوت تحویل و پردازش، ابزارهای ⁨Kafka⁩، ⁨Idempotency⁩ سمت مصرف‌کننده، و تضمین انتهابه‌انتها را مرور می‌کنیم—فقط در مرزهایی که منبع درس مشخص کرده است.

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

سه برچسب رایج برای تضمین تحویل پیام این‌ها هستند: ⁨At-most-once⁩، ⁨At-least-once⁩، و ⁨Exactly-once⁩. هر کدام یک مبادله‌ی مشخص حول از‌دست‌رفتن و تکرار است، نه یک ارتقای رایگان.

در ⁨At-most-once⁩ پیام حداکثر یک‌بار می‌رسد؛ ⁨Retry⁩ و تحویل مجدد معمولاً نیست، و تأیید اغلب قبل از پردازش است—پس ممکن است پیام برای همیشه از دست برود. در ⁨At-least-once⁩ فرستنده تا دریافت ⁨ACK⁩ تکرار می‌کند و مصرف‌کننده بعد از پردازش تأیید می‌کند—از‌دست‌رفتن کم می‌شود، ولی تکراری‌ها طبیعی‌اند. ⁨Exactly-once⁩ چیزی است که خیلی‌ها می‌خواهند، ولی روی شبکه‌ی غیرقابل‌اعتماد باید دقیق بگوییم منظورمان تحویل است یا پردازش مؤثر.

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
<path d="M200 75 H270" stroke="#5eead4" stroke-width="2.2" />
<polygon points="270,70 282,75 270,80" fill="#5eead4" />
<rect x="290" y="40" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="390" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="390" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">reads batch</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M500 75 H560" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="560,70 572,75 560,80" fill="#f4c14a" />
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

⁨At-most-once⁩ یعنی پیام حداکثر یک‌بار تحویل داده می‌شود: یک‌بار بفرست، ⁨Retry⁩ نکن، و تأیید یا ⁨Commit⁩ را قبل از پردازش انجام بده. سربار کم است، ولی از‌دست‌رفتن پیام قابل بازیابی نیست.

مثال ⁨Kafka⁩ در منبع: مصرف‌کننده ⁨Offset⁩های ⁨100⁩ تا ⁨109⁩ را می‌خواند، بعد بلافاصله ⁨Offset⁩ ⁨110⁩ را ⁨Commit⁩ می‌کند، و هنگام پردازش بعد از ⁨102⁩ کرش می‌کند. چون پیشرفت از قبل ذخیره شده، پیام‌های ⁨103⁩ تا ⁨109⁩ دوباره تحویل داده نمی‌شوند—برای همیشه از دست رفته‌اند. این دقیقاً همان ریسک ⁨At-most-once⁩ است.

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

⁨At-most-once⁩ وقتی منطقی است که یک فاصله یا نمونه‌ی از‌دست‌رفته هزینه‌ی کمی داشته باشد: نمونه‌های ⁨Metrics⁩، ⁨Log⁩های دیباگ، به‌روزرسانی موقعیت زنده، نشانگر تایپ، و وضعیت حضور. ⁨Redis Pub/Sub⁩ مثال رایج منبع است: اگر مشترک قطع باشد، آن پیام را از دست می‌دهد و معمولاً کسی آن را دوباره نمی‌فرستد.

در مقابل، برای سفارش، پرداخت، تغییر حساب، و به‌روزرسانی موجودی، از‌دست‌رفتن پیام قابل‌قبول نیست. آنجا سراغ تضمین‌هایی می‌رویم که پیام را نگه می‌دارند—حتی اگر بهایش تکراری بودن باشد.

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
<path d="M170 60 H230" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="230,55 242,60 230,65" fill="#d8b4fe" />
<rect x="250" y="20" width="160" height="80" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="330" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Broker</text>
<text x="330" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stores message</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M420 60 H490" stroke="#34d399" stroke-width="2.2" />
<polygon points="490,55 502,60 490,65" fill="#34d399" />
<rect x="510" y="20" width="180" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="600" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="600" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">processes</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M510 70 H420" stroke="#5eead4" stroke-width="2" stroke-dasharray="6 4" />
<polygon points="420,65 408,70 420,75" fill="#5eead4" />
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

در ⁨At-least-once⁩ جریان عادی این است: ⁨Broker⁩ پیام را ذخیره می‌کند، مصرف‌کننده پردازش می‌کند، بعد ⁨ACK⁩ می‌فرستد. ⁨Producer⁩ تا وقتی تأیید نگیرد ⁨Retry⁩ می‌کند؛ مصرف‌کننده هم معمولاً بعد از پردازش موفق تأیید می‌دهد.

اگر مصرف‌کننده قبل از ⁨ACK⁩ کرش کند، ⁨Broker⁩ پیام را دوباره تحویل می‌دهد. مثال‌های منبع: صف‌های استاندارد ⁨SQS⁩، ⁨RabbitMQ⁩ با ⁨Acknowledgment⁩ دستی، مصرف‌کننده‌های ⁨Kafka⁩ که بعد از پردازش ⁨Offset⁩ را ⁨Commit⁩ می‌کنند، و بیشتر ارائه‌دهندگان ⁨Webhook⁩. پیام از دست نمی‌رود—ولی ممکن است بیش از یک‌بار برسد.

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

در ⁨At-least-once⁩ تکراری‌ها غیرعادی نیستند؛ چهار منشأ رایج در منبع آمده است.

اول: ⁨ACK⁩ ⁨Producer⁩ گم می‌شود، در حالی که ⁨Broker⁩ پیام را ذخیره کرده؛ ⁨Producer⁩ دوباره می‌فرستد. دوم: مصرف‌کننده کار کسب‌وکار را انجام می‌دهد ولی قبل از ⁨ACK⁩ یا ⁨Commit Offset⁩ کرش می‌کند؛ پیام دوباره می‌آید. سوم: در ⁨SQS⁩، ⁨Visibility Timeout⁩ تمام می‌شود در حالی که پردازش هنوز ادامه دارد و مصرف‌کننده‌ی دیگری همان پیام را می‌گیرد. چهارم: در ⁨Kafka⁩، ⁨Rebalance⁩ گروه‌مصرف‌کننده یک ⁨Partition⁩ را قبل از ⁨Commit Offset⁩ جابه‌جا می‌کند. طراحی درست فرض می‌کند تکراری‌ها رخ می‌دهند.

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

روی شبکه‌ی غیرقابل‌اعتماد، فرستنده‌ای که پاسخی نمی‌گیرد فقط دو راه دارد: ⁨Retry⁩ کند و خطر تکراری بپذیرد، یا ⁨Retry⁩ نکند و خطر از‌دست‌رفتن را بپذیرد. شبکه نمی‌تواند ⁨Exactly-once Delivery⁩ را تضمین کند.

باید ⁨Delivery⁩ را از ⁨Processing⁩ جدا کنیم. گاهی به پردازش مؤثر یک‌باره ⁨Effectively-once⁩ هم می‌گویند: حتی اگر پیام چندبار تحویل شود، با ترکیب ⁨At-least-once Delivery⁩ و ⁨Deduplication⁩ یا ⁨Idempotency⁩، اثر کسب‌وکار فقط یک‌بار اعمال می‌شود. از این به بعد، وقتی کسی می‌گوید دقیقاً یک‌بار، بپرسید منظورش تحویل است یا پردازش.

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
<path d="M220 120 H300" stroke="#d8b4fe" stroke-width="2.4" />
<polygon points="300,115 312,120 300,125" fill="#d8b4fe" />
<text x="260" y="105" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">1st send</text>
<rect x="320" y="60" width="240" height="140" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="440" y="115" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Kafka</text>
<text x="440" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">stores message once</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M320 150 H220" stroke="#fb7185" stroke-width="2.2" stroke-dasharray="7 5" />
<line x1="250" y1="138" x2="280" y2="162" stroke="#fb7185" stroke-width="2.2" />
<line x1="280" y1="138" x2="250" y2="162" stroke="#fb7185" stroke-width="2.2" />
<text x="270" y="185" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">ACK lost</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<path d="M220 200 H300" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="300,195 312,200 300,205" fill="#f4c14a" />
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

⁨Idempotent Producer⁩ در ⁨Kafka⁩ برای تکراری‌های ناشی از ⁨Retry⁩ ⁨Producer⁩ طراحی شده است. ⁨Producer⁩ یک شناسه دارد و هر پیام یک شماره‌ی ترتیب. اولین ارسال ذخیره می‌شود؛ اگر ⁨ACK⁩ گم شود و همان شناسه و همان شماره دوباره بیاید، ⁨Kafka⁩ تکراری را تشخیص می‌دهد و دور می‌اندازد.

منبع می‌گوید در نسخه‌های اخیر ⁨Kafka⁩ این قابلیت به‌صورت پیش‌فرض فعال است. دامنه‌ی ادعا را محدود نگه دارید: این جلوی تکراری ⁨Retry⁩ سمت ⁨Producer⁩ را می‌گیرد، نه همه‌ی مسیرهای تکراری در کل سیستم را.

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
<path d="M180 130 H240" stroke="#5eead4" stroke-width="2.2" />
<polygon points="240,125 252,130 240,135" fill="#5eead4" />
<rect x="260" y="70" width="200" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="360" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Stream processor</text>
<text x="360" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">one Kafka transaction</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M470 100 H540" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="540,95 552,100 540,105" fill="#d8b4fe" />
<rect x="560" y="40" width="320" height="70" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="720" y="82" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Output messages</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M470 160 H540" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="540,155 552,160 540,165" fill="#f4c14a" />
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

⁨Kafka Transactions⁩ برای پردازش جریان داخل خود ⁨Kafka⁩ است: پردازنده از ⁨Topic⁩ ورودی می‌خواند، پیام‌های خروجی می‌نویسد، و ⁨Offset⁩ ورودی را در همان تراکنش ⁨Commit⁩ می‌کند. یا هر دو موفق می‌شوند، یا هیچ‌کدام.

مصرف‌کننده‌های ⁨read_committed⁩ فقط خروجی تراکنش‌های کامل‌شده را می‌بینند. برای ⁨Kafka Streams⁩ منبع از ⁨processing.guarantee=exactly_once_v2⁩ نام می‌برد. محدوده‌ی این تضمین داده‌ی داخل ⁨Kafka⁩ است—نه نوشتن پایگاه‌داده خارجی، نه ایمیل، نه فراخوانی ⁨API⁩ پرداخت.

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

عملیات ⁨Idempotent⁩ عملیاتی است که نتیجه‌اش با یک‌بار اجرا یا چندبار اجرا یکی می‌ماند. این دفاع عملی در برابر تحویل‌های تکراری است، چون ⁨At-least-once⁩ را حذف نمی‌کند—اثر تکراری را بی‌ضرر می‌کند.

مثال‌های امن منبع: گذاشتن وضعیت سفارش روی ⁨SHIPPED⁩، ⁨Upsert⁩ پروفایل با شناسه‌ی کاربر، حذف نشست با شناسه، و قرار دادن شیء در یک کلید مشخص. مثال‌های ناامن: افزودن ⁨$10⁩ به موجودی، درج با شناسه‌ی تصادفی، افزایش شمارنده، و شارژ کارت. اگر عملیات ذاتاً ⁨Idempotent⁩ نیست، باید در مرز برنامه ⁨Deduplication⁩ یا کلید ⁨Idempotency⁩ اضافه کنید.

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
<path d="M190 130 H250" stroke="#5eead4" stroke-width="2.2" />
<polygon points="250,125 262,130 250,135" fill="#5eead4" />
<rect x="270" y="70" width="220" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="380" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Consumer</text>
<text x="380" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">lookup ID</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M500 100 H560" stroke="#fb7185" stroke-width="2" />
<polygon points="560,95 572,100 560,105" fill="#fb7185" />
<rect x="580" y="40" width="310" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="735" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Already present</text>
<text x="735" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">skip · ACK</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M500 160 H560" stroke="#34d399" stroke-width="2" />
<polygon points="560,155 572,160 560,165" fill="#34d399" />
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

یک الگوی رایج: شناسه‌ی پیام که ⁨Producer⁩ اختصاص داده را در جدول ⁨processed_messages⁩ چک کنید. اگر قبلاً هست، تکراری را رد کنید و ⁨ACK⁩ بدهید. اگر نیست، به‌روزرسانی کسب‌وکار و درج شناسه را در همان تراکنش پایگاه‌داده انجام دهید، بعد ⁨ACK⁩ کنید.

قید یکتایی روی شناسه‌ی پیام لایه‌ی محافظ اضافه می‌کند. شناسه باید در ⁨Retry⁩های ⁨Producer⁩ ثابت بماند؛ وگرنه سیستم تکراری را پیام تازه می‌بیند. کد ⁨SQL⁩ در منبع نیامده—اینجا هم اختراع نمی‌کنیم؛ فقط جریان منطقی را نگه می‌داریم.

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
<path d="M400 100 H470" stroke="#34d399" stroke-width="2.4" />
<polygon points="470,95 482,100 470,105" fill="#34d399" />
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

جایگزین منبع این است: به‌روزرسانی را فقط وقتی اعمال کنید که نسخه‌ی فعلی همان نسخه‌ی مورد انتظار باشد—مثلاً تغییر از ⁨41⁩ به ⁨42⁩. وقتی پیام تکراری می‌رسد، نسخه دیگر ⁨41⁩ نیست؛ شرط برقرار نیست و به‌روزرسانی هیچ کاری نمی‌کند.

این هم بدون اختراع جزئیات ⁨SQL⁩ حذف‌شده‌ی منبع، یک ⁨No-op⁩ امن برای تکرار می‌سازد. وقتی موجودیت نسخه‌دار دارید، شرط روی نسخه می‌تواند جای جدول جداگانه‌ی شناسه‌ی پیام را بگیرد—یا کنار آن کار کند.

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
<path d="M190 65 H250" stroke="#fb7185" stroke-width="2.2" />
<polygon points="250,60 262,65 250,70" fill="#fb7185" />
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

اثر جانبی خارجی سخت‌تر است. مثال منبع: مصرف‌کننده کارت را شارژ می‌کند، قبل از ثبت شناسه‌ی پیام کرش می‌کند، بعد ⁨Retry⁩ می‌آید. اگر ارائه‌دهنده ⁨Idempotency Key⁩ پشتیبانی کند—مثال منبع ⁨Stripe⁩ است—همان شناسه‌ی پیام را به‌عنوان کلید بدهید تا به‌جای شارژ دوباره، نتیجه‌ی اصلی برگردد؛ با محدودیت نگهداری کلید نزد ارائه‌دهنده، که در منبع «تعدادی ساعت» آمده، نه یک عدد جهانی.

اگر سرویس چنین پشتیبانی‌ای ندارد، باید سبک‌سنگین کنید: قبل از ارسال ثبت کنید و خطر عملِ از‌دست‌رفته را بپذیرید، یا بعد از ارسال ثبت کنید و خطر تکراری را. برای اعلان ارسال کالا، منبع می‌گوید گاهی یک اعلان تکراری بهتر از اعلان از‌دست‌رفته است—قضاوت کسب‌وکاری است.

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

شناسه‌های پردازش‌شده را لزوماً نمی‌توان برای همیشه نگه داشت؛ پس به یک پنجره‌ی ⁨Deduplication⁩ نیاز دارید که از حداکثر تأخیرِ معقول برای یک تکراری طولانی‌تر باشد. عوامل منبع: سیاست ⁨Retry⁩، ⁨Visibility Timeout⁩، و قطعی بودن مصرف‌کننده.

پنجره‌ی پنج‌دقیقه‌ای ⁨SQS FIFO⁩ مثال فصل است، نه مدت جهانی. پاک‌سازی پایگاه‌داده یا انقضای ⁨Redis⁩ از رویکردهای ممکن‌اند. پنجره‌ی کوتاه ذخیره کمتر می‌خواهد ولی تکراری دیر ممکن است رد شود؛ پنجره‌ی بلند امن‌تر و پرهزینه‌تر است؛ نگهداری دائمی برای عملیات مهم مثل پرداخت می‌تواند نقش ⁨Audit Trail⁩ هم داشته باشد.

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
<path d="M170 75 H210" stroke="#d8b4fe" stroke-width="2" />
<polygon points="210,70 222,75 210,80" fill="#d8b4fe" />
<rect x="230" y="40" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="290" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Publish</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M360 75 H400" stroke="#d8b4fe" stroke-width="2" />
<polygon points="400,70 412,75 400,80" fill="#d8b4fe" />
<rect x="420" y="40" width="160" height="70" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="500" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Broker store</text>
<text x="500" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">+ replication</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M590 75 H630" stroke="#34d399" stroke-width="2" />
<polygon points="630,70 642,75 630,80" fill="#34d399" />
<rect x="650" y="40" width="120" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="710" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Process</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M780 75 H810" stroke="#34d399" stroke-width="2" />
<polygon points="810,70 822,75 810,80" fill="#34d399" />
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

تضمین واقعی مسیر کامل است: نوشتن پایگاه‌داده‌ی ⁨Producer⁩، ⁨Publish⁩، ذخیره‌سازی و ⁨Replication⁩ در ⁨Broker⁩، پردازش مصرف‌کننده، و به‌روزرسانی وضعیت مصرف‌کننده.

ریسک‌ها و کاهش‌های منبع: کرش بین نوشتن پایگاه‌داده و ⁨Publish⁩—⁨Transactional Outbox⁩، یعنی رویداد را در همان تراکنش ذخیره کنید و از ⁨Outbox⁩ منتشر کنید. ⁨ACK⁩ ⁨Broker⁩ قبل از ⁨Replication⁩—منتظر تأیید ⁨Replication⁩ بمانید. مصرف‌کننده‌ی غیر ⁨Idempotent⁩—اثر جانبی تکراری. تضمین فقط به‌اندازه‌ی ضعیف‌ترین حلقه قوی است؛ تنظیمات ⁨Broker⁩ به‌تنهایی کافی نیست.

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

انتخاب منبع را جمع‌بندی کنیم: برای ⁨Metrics⁩، ⁨Log⁩، حضور، نشانگر تایپ، و موقعیت زنده—وقتی فاصله قابل‌قبول است—⁨At-most-once⁩. برای سفارش، موجودی، و بیشتر جریان‌های کسب‌وکار: ⁨At-least-once⁩ به‌علاوه‌ی مصرف‌کننده‌ی ⁨Idempotent⁩. برای پرداخت: ⁨At-least-once⁩ به‌علاوه‌ی ⁨Idempotency Key⁩. برای اعلان‌ها: ⁨At-least-once⁩، چون گاهی تکراری بهتر از از‌دست‌رفتن است. ⁨Kafka Transactions⁩ برای پردازش جریان ⁨Broker-to-Broker⁩ مثل تجمیع‌ها، در حالی که اثرهای خارجی همچنان ⁨Idempotent⁩ بمانند.

چک‌لیست پایانی: مصرف‌کننده‌ها را ⁨Idempotent⁩ کنید؛ جایی که ارائه‌دهنده پشتیبانی می‌کند از کلید خارجی استفاده کنید؛ رکوردهای ⁨Deduplication⁩ را به‌اندازه‌ی کافی نگه دارید؛ و کل مسیر پیام را ببینید، نه فقط تنظیمات ⁨Broker⁩. ممنون که تا پایان همراه بودید.

</div>
-->
