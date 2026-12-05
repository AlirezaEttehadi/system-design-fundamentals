---
theme: default
title: Transactional Outbox Pattern
info: |
  Transactional Outbox Pattern — System Design Fundamentals, Session 116.
  A Persian-narrated educational video covering the dual-write problem,
  atomic local persistence of business data and outbox events, polling and
  CDC relays, at-least-once delivery, idempotent consumers, per-entity
  ordering, retries and poison events, monitoring, cleanup, and when the
  pattern is worth the complexity.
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
  ogTitle: Transactional Outbox Pattern
  ogDescription: Reliable event publishing across a database and a message broker
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 116</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Reliable Messaging</div>
<h1 style="font-size: 2.15rem; line-height: 1.08">Transactional<br><span style="color:#f4c14a">Outbox Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Reliable event publishing across<br>a database and a message broker.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <ScGlyph kind="db" :x="90" :y="100" :scale="0.55" label="Database" :labelSize="12" />
    <rect x="55" y="175" width="70" height="36" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="90" y="198" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">orders</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="175" y="82" width="110" height="70" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="112" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Outbox</text>
    <text x="230" y="134" text-anchor="middle" fill="#93a6bd" style="font-size:11px">same TX</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="290" :y1="117" :x2="340" :y2="117" color="#f4c14a" :width="2.2" />
    <ScGlyph kind="queue" :x="385" :y="117" :scale="0.5" label="Broker" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="70" y="250" width="320" height="42" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="230" y="277" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Commit both · publish later</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و شانزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Transactional Outbox Pattern⁩ است: الگویی برای انتشار قابل‌اعتماد رویداد از پایگاه داده‌ی یک سرویس به ⁨Message Broker⁩.

وقتی سرویس باید هم داده را در پایگاه ذخیره کند و هم رویدادی مثل ⁨OrderCreated⁩ را منتشر کند، این دو کار روی سیستم‌های جدا هستند و یک تراکنش واحد آن‌ها را پوشش نمی‌دهد. اگر یکی موفق شود و دیگری نه، سیستم‌ها از هم فاصله می‌گیرند.

در حدود دوازده تا پانزده دقیقه‌ی آینده طراحی ⁨Outbox⁩، روش‌های انتشار با ⁨Polling⁩ و ⁨CDC⁩، رفتار تحویل ⁨at-least-once⁩، ⁨Idempotency⁩ در مصرف‌کننده، ترتیب رویدادها، ⁨Retry⁩، پایش، پاک‌سازی، و این‌که چه وقت این پیچیدگی ارزش دارد را می‌بینیم. بیایید از یک مثال سفارش شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Example</div>

# One Order, Several Downstream Effects

<div class="sc-lead">One write; several services need to react.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="120" :y="90" :scale="0.55" label="Order Service" :labelSize="12" />
    <ScGlyph kind="db" :x="120" :y="210" :scale="0.48" label="Order Database" :labelSize="11" />
    <ScArrow :x1="120" :y1="130" :x2="120" :y2="170" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="250" y="70" width="160" height="50" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="330" y="101" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">OrderCreated</text>
    <ScArrow :x1="170" :y1="90" :x2="245" :y2="90" color="#f4c14a" :width="2.2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="420" :y1="95" :x2="520" :y2="50" color="#5eead4" :width="2" />
    <ScArrow :x1="420" :y1="95" :x2="520" :y2="95" color="#7dd3fc" :width="2" />
    <ScArrow :x1="420" :y1="95" :x2="520" :y2="145" color="#a5b4fc" :width="2" />
    <ScGlyph kind="app" :x="590" :y="50" :scale="0.42" label="Inventory" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="95" :scale="0.42" label="Email" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="145" :scale="0.42" label="Analytics" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="480" y="220" width="360" height="55" rx="12" fill="rgba(148,163,184,0.1)" stroke="#94a3b8" />
    <text x="660" y="253" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="700">Database write must coordinate with event publication</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال فروشگاهی را در نظر بگیرید. وقتی سفارش ثبت می‌شود، ⁨Order Service⁩ ردیف سفارش را در پایگاه خودش می‌نویسد و رویداد ⁨OrderCreated⁩ را منتشر می‌کند تا سرویس‌های پایین‌دستی واکنش نشان دهند: ⁨Inventory⁩ موجودی را رزرو می‌کند، ⁨Email⁩ تأییدیه می‌فرستد، و ⁨Analytics⁩ فروش را ثبت می‌کند.

مشکل این است که نوشتن در پایگاه و انتشار به ⁨Broker⁩ باید هماهنگ بمانند. اگر سفارش ذخیره شود ولی رویداد نرسد، موجودی و ایمیل و تحلیل از سفارش خبر ندارند. اگر رویداد برسد ولی سفارش ذخیره نشود، پایین‌دستی‌ها روی چیزی کار می‌کنند که هرگز وجود نداشته. این همان شکافی است که ⁨Outbox⁩ می‌بندد.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Problem</div>

# The Dual-Write Problem

<div class="sc-lead">Two operations. No shared atomic transaction.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="340" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="210" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Write to database</text>
    <text x="210" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">local ACID commit</text>
    <ScGlyph kind="db" :x="210" :y="175" :scale="0.4" labelPos="none" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="420" y1="50" x2="420" y2="210" stroke="#fb7185" stroke-width="3" stroke-dasharray="8 6" />
    <text x="460" y="130" fill="#fecaca" style="font-size:12px" font-weight="800">Failure</text>
    <text x="460" y="150" fill="#fecaca" style="font-size:12px" font-weight="800">boundary</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="540" y="40" width="340" height="180" rx="16" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="710" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size:16px" font-weight="800">Publish to broker</text>
    <text x="710" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">separate system</text>
    <ScGlyph kind="queue" :x="710" :y="175" :scale="0.4" labelPos="none" />
  </g>
</svg>

<div class="sc-chips mt-2 sc-in" style="--d:.36s">
  <div class="sc-chip bad">Separate systems</div>
  <div class="sc-chip bad">No shared atomic transaction</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Dual-Write Problem⁩ یعنی همین: شما باید در دو سیستم جدا بنویسید—پایگاه داده و ⁨Broker⁩—ولی یک تراکنش عادی پایگاه داده نمی‌تواند هر دو را اتمیک ⁨commit⁩ کند. ⁨Broker⁩ در آن تراکنش شرکت نمی‌کند.

پس دو عملیات می‌توانند از هم جدا بیفتند: یکی موفق، یکی ناموفق، یا یکی نامشخص. این مرز شکست بین دو سیستم همان جایی است که ناسازگاری شروع می‌شود. حالا سه سناریوی مشخص را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Failure · Database First</div>

# Database First: The Event Can Be Lost

<div class="sc-lead">Commit succeeds. Publish never happens.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">BEGIN</text>
    <text x="105" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">start TX</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="185" :y1="75" :x2="220" :y2="75" color="#5eead4" :width="2" />
    <rect x="225" y="40" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="310" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">INSERT order</text>
    <text x="310" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">business write</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="400" :y1="75" :x2="435" :y2="75" color="#34d399" :width="2" />
    <rect x="440" y="40" width="150" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="515" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">COMMIT</text>
    <text x="515" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">order exists</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="595" :y1="75" :x2="630" :y2="75" color="#fb7185" :width="2" dashed />
    <rect x="635" y="40" width="250" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="760" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Publish OrderCreated</text>
    <text x="760" y="92" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Service crashes</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="180" y="170" width="560" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="200" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Order saved · Inventory, Email, Analytics never notified</text>
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">event lost after a successful commit</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر اول: اول پایگاه، بعد انتشار. سرویس تراکنش را شروع می‌کند، سفارش را ⁨INSERT⁩ می‌کند، ⁨COMMIT⁩ می‌شود—حالا سفارش واقعاً وجود دارد. بعد می‌خواهد ⁨OrderCreated⁩ را منتشر کند، ولی سرویس قبل از انتشار کرش می‌کند.

نتیجه: سفارش در پایگاه هست، اما ⁨Inventory⁩، ⁨Email⁩ و بقیه‌ی سرویس‌ها از طریق رویداد مورد انتظار خبردار نمی‌شوند. سیستم کسب‌وکار از نظر داده محلی درست به نظر می‌رسد، ولی اثر پایین‌دستی گم شده است. این یکی از کلاسیک‌ترین شکست‌های دو‌نویسی است.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Failure · Publish First</div>

# Publish First: The Event Can Describe a Missing Order

<div class="sc-lead">Broker accepts the event. Database rolls back.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="200" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="120" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Publish OrderCreated</text>
    <text x="120" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sent to broker</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="225" :y1="65" :x2="260" :y2="65" color="#34d399" :width="2" />
    <rect x="265" y="30" width="160" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="345" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Broker ACK</text>
    <text x="345" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">event accepted</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="430" :y1="65" :x2="465" :y2="65" color="#5eead4" :width="2" />
    <rect x="470" y="30" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="550" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">INSERT order</text>
    <text x="550" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">in DB TX</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="635" :y1="65" :x2="670" :y2="65" color="#fb7185" :width="2" dashed />
    <rect x="675" y="30" width="220" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="785" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">ROLLBACK</text>
    <text x="785" y="82" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Database transaction fails</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="140" y="160" width="640" height="85" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="195" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Consumers may act on an order that was never saved</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Publishing inside a DB transaction does not undo a broker publish</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر دوم بدتر هم می‌تواند باشد: اول رویداد را منتشر کنید، بعد سفارش را ذخیره کنید. ⁨Broker⁩ رویداد را می‌پذیرد و ⁨ACK⁩ می‌دهد؛ بعد ⁨INSERT⁩ سفارش شکست می‌خورد و تراکنش ⁨ROLLBACK⁩ می‌شود. حالا مصرف‌کننده‌ها ممکن است روی سفارشی عمل کنند که هرگز ذخیره نشده است.

نکته‌ی مهم: حتی اگر انتشار را «داخل» تراکنش پایگاه صدا بزنید، مشکل حل نمی‌شود. ⁨Broker⁩ در آن تراکنش شرکت ندارد؛ اگر پایگاه ⁨rollback⁩ کند، رویدادِ منتشرشده را خودکار برنمی‌گرداند. پس ترتیب «انتشار اول» هم امن نیست.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Failure · Timeout</div>

# A Timeout Leaves the Outcome Unknown

<div class="sc-lead">No acknowledgement. Two risky choices.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="30" width="220" height="70" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="170" y="72" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Publish event</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="290" :y1="65" :x2="360" :y2="65" color="#f4c14a" :width="2.2" />
    <rect x="365" y="20" width="250" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="490" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Request times out</text>
    <text x="490" y="82" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Did the broker receive it?</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="160" width="340" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="250" y="200" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Retry</text>
    <text x="250" y="226" text-anchor="middle" fill="#93a6bd" style="font-size:13px">possible duplicate</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="500" y="160" width="340" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="670" y="200" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Do not retry</text>
    <text x="670" y="226" text-anchor="middle" fill="#93a6bd" style="font-size:13px">possible loss</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سومین سناریو مبهم‌تر است: درخواست انتشار ⁨timeout⁩ می‌شود و ⁨ACK⁩ نمی‌رسد. شاید ⁨Broker⁩ رویداد را پذیرفته و فقط تأیید گم شده؛ شاید هم هرگز نرسیده باشد. از روی ⁨timeout⁩ به‌تنهایی نمی‌توانید بفهمید کدام بوده.

اگر دوباره بفرستید، ممکن است تکراری بسازید. اگر نفرستید، ممکن است رویداد را از دست بدهید. هر دو انتخاب خطرناک‌اند. این ابهام یکی از دلایلی است که نمی‌خواهیم انتشار مستقیم بخشی از مسیر حیاتی درخواست کاربر باشد—مگر اینکه مکانیزم بادوام‌تری داشته باشیم.

</div>
-->

---
layout: default
class: sc
section: Core Idea
---

<div class="sc-kicker">Solution</div>

# The Core Idea: Save the Event Locally

<div class="sc-lead">Order row + outbox event in one local database transaction.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="160" y="25" width="600" height="230" rx="18" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order Database · one local transaction</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="210" y="90" width="220" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Order row</text>
    <text x="320" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business change</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <text x="460" y="150" text-anchor="middle" fill="#f4c14a" style="font-size:22px" font-weight="800">+</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="490" y="90" width="220" height="110" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="600" y="135" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Outbox event</text>
    <text x="600" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">what to publish</text>
  </g>
</svg>

<div class="sc-chips mt-3 sc-in" style="--d:.4s">
  <div class="sc-chip good">Commit both or roll back both</div>
  <div class="sc-chip gold">Same database</div>
</div>

<!--
<div dir="rtl" lang="fa">

ایده‌ی مرکزی ⁨Transactional Outbox⁩ ساده است: تغییر کسب‌وکار و اطلاعات لازم برای انتشار رویداد را در همان تراکنش محلی پایگاه ذخیره کنید. مثلاً ردیف سفارش و ردیف ⁨outbox⁩ با هم نوشته می‌شوند.

اگر ⁨commit⁩ موفق شود، هر دو ماندگارند. اگر ⁨rollback⁩ شود، هیچ‌کدام نمی‌مانند. دیگر لازم نیست هم‌زمان به ⁨Broker⁩ بنویسید تا اتمیک بودن محلی حفظ شود. پایگاه محلی منبع قابل اعتماد شماست؛ انتشار به بیرون بعداً انجام می‌شود.

</div>
-->

---
layout: default
class: sc
section: Core Idea
---

<div class="sc-kicker">Workflow</div>

# Commit First, Publish Asynchronously

<div class="sc-lead">Success after commit. Event delivery shortly after.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="80" :y="80" :scale="0.45" label="Order Service" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="125" :y1="80" :x2="185" :y2="80" color="#5eead4" :width="2" />
    <rect x="190" y="40" width="200" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="290" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Database TX</text>
    <text x="290" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">order + outbox</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="395" :y1="80" :x2="450" :y2="80" color="#f4c14a" :width="2" />
    <rect x="455" y="40" width="140" height="80" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="525" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Outbox</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="600" :y1="80" :x2="655" :y2="80" color="#34d399" :width="2" />
    <ScGlyph kind="worker" :x="700" :y="80" :scale="0.42" label="Relay" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="745" :y1="80" :x2="800" :y2="80" color="#d8b4fe" :width="2" />
    <ScGlyph kind="queue" :x="855" :y="80" :scale="0.42" label="Broker" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="80" y="175" width="300" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="230" y="208" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Success after commit</text>
    <rect x="460" y="175" width="380" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="650" y="208" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Event delivery · shortly after commit</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان کار این‌طور می‌شود: درخواست مشتری می‌آید، سرویس تراکنش پایگاه را ⁨commit⁩ می‌کند—سفارش و رویداد ⁨outbox⁩ با هم—و بعد به کاربر موفقیت برمی‌گرداند. دیگر لازم نیست در همان درخواست مستقیماً به ⁨Kafka⁩ یا هر ⁨Broker⁩ دیگری منتشر کنید.

یک ⁨Relay⁩ در پس‌زمینه رویداد را از ⁨outbox⁩ می‌خواند و به ⁨Broker⁩ می‌فرستد. تحویل معمولاً کمی بعد از ⁨commit⁩ است، نه لزوماً فوری. پایگاه رکورد مورد اعتماد است؛ رویداد در لحظه‌ی ⁨commit⁩ امن ذخیره شده و بعداً به سرویس‌های دیگر می‌رسد.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Outbox Row</div>

# What an Outbox Row Contains

<div class="sc-lead">Enough information to publish the event later.</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Sample event</div>
    <div class="mt-3" style="font-family:var(--slidev-font-mono); font-size:0.95rem; line-height:1.7; color:#d5e0ee">
      <div><span class="muted">event_id</span> · unique ID</div>
      <div><span class="muted">aggregate_type</span> · <code>Order</code></div>
      <div><span class="muted">aggregate_id</span> · <code>order-123</code></div>
      <div><span class="muted">event_type</span> · <code>OrderCreated</code></div>
      <div><span class="muted">payload</span> · JSON body</div>
      <div><span class="muted">created_at</span> · timestamp</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Why these fields</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Unique ID for duplicate detection.<br>
      Aggregate identity for routing and order.<br>
      Event type for consumers.<br>
      Payload carries the business facts.<br>
      Timestamp supports auditing and ordering help.
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یک ردیف ⁨outbox⁩ معمولاً حداقل این‌ها را دارد: ⁨event_id⁩ یکتا، نوع و شناسه‌ی ⁨aggregate⁩ مثل ⁨Order⁩ و ⁨order-123⁩، نوع رویداد مثل ⁨OrderCreated⁩، ⁨payload⁩ معمولاً به صورت ⁨JSON⁩، و ⁨created_at⁩.

شناسه‌ی یکتا به مصرف‌کننده‌ها کمک می‌کند تحویل تکراری را تشخیص دهند. هویت ⁨aggregate⁩ برای مسیریابی و ترتیب مهم است. نوع رویداد می‌گوید چه اتفاقی افتاده، و ⁨payload⁩ واقعیت‌های کسب‌وکار را حمل می‌کند. این فیلدها همان چیزی هستند که ⁨Relay⁩ بعداً برای انتشار نیاز دارد—بدون این‌که دوباره به منطق اصلی درخواست وابسته باشد.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Contracts</div>

# Metadata and Event Contracts

<div class="sc-lead">Optional relay fields · design payloads deliberately.</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.05rem 0.5rem; margin-bottom:0.55rem">Event identity / version</div>
    <div style="font-family:var(--slidev-font-mono); font-size:0.95rem; line-height:1.7; color:#d5e0ee">
      <div><code>event_version</code></div>
    </div>
    <div class="sc-chip teal mt-4" style="font-size:0.7rem; padding:0.05rem 0.5rem; margin-bottom:0.55rem">Relay state / retry</div>
    <div style="font-family:var(--slidev-font-mono); font-size:0.92rem; line-height:1.65; color:#d5e0ee">
      <div><code>status</code> · <code>attempts</code></div>
      <div><code>available_at</code> · <code>locked_until</code></div>
      <div><code>published_at</code> · <code>last_error</code></div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Design payloads deliberately</div>
    <div class="mt-3 muted" style="font-size:0.98rem; line-height:1.55">
      An event payload is a service-to-service contract.<br><br>
      Do not expose an entire database row by default.<br><br>
      Version the payload and keep it small enough to scan efficiently.
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

فیلدهای اختیاری برای ⁨Relay⁩ مفیدند: ⁨event_version⁩ نسخه‌ی قرارداد رویداد را نشان می‌دهد؛ ⁨status⁩، ⁨attempts⁩، ⁨available_at⁩ و ⁨locked_until⁩ وضعیت انتشار، زمان تلاش بعدی و قفل موقتی را پیگیری می‌کنند؛ ⁨published_at⁩ و ⁨last_error⁩ برای عیب‌یابی‌اند.

مهم‌تر از فیلدها، قرارداد ⁨payload⁩ است. رویداد یک قرارداد سرویس‌به‌سرویس است؛ کل ردیف پایگاه را به‌صورت پیش‌فرض افشا نکنید. ⁨payload⁩ را عمداً طراحی و نسخه‌بندی کنید و آن را کوچک نگه دارید تا اسکن و انتشار کارآمد بماند. حالا دو شیوه‌ی رایج ⁨Relay⁩ را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Polling
---

<div class="sc-kicker">Relay · Polling</div>

# Polling Relay: Read, Publish, Mark

<div class="sc-lead">Select unpublished events · publish · mark or retry.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="200" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="120" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Select unpublished</text>
    <text x="120" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">events</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="225" :y1="80" :x2="270" :y2="80" color="#5eead4" :width="2" />
    <rect x="275" y="40" width="180" height="80" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="365" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Publish to</text>
    <text x="365" y="98" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">broker</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="460" :y1="80" :x2="505" :y2="80" color="#f4c14a" :width="2" />
    <rect x="510" y="40" width="170" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="595" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Broker ACK?</text>
    <text x="595" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">decision</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="595" :y1="125" :x2="520" :y2="175" color="#34d399" :width="2" />
    <ScArrow :x1="595" :y1="125" :x2="690" :y2="175" color="#fb7185" :width="2" />
    <rect x="360" y="180" width="220" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="470" y="222" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Mark published</text>
    <rect x="620" y="180" width="220" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="730" y="222" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Schedule retry</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Polling Relay⁩ یک فرآیند پس‌زمینه دوره‌ای رویدادهای منتشرنشده را انتخاب می‌کند، به ⁨Broker⁩ می‌فرستد، و بعد از ⁨ACK⁩ آن‌ها را به‌عنوان منتشرشده علامت می‌زند. اگر انتشار شکست بخورد، تلاش بعدی را زمان‌بندی می‌کند—مثلاً با ⁨available_at⁩.

مزیت این روش سادگی و سازگاری گسترده با پایگاه‌های رابطه‌ای است. هزینه هم مشخص است: باید جدول را مکرر بخوانید و بین موفقیت و شکست، مسیر ⁨retry⁩ را مدیریت کنید. حالا می‌بینیم وقتی چند ⁨Worker⁩ همزمان کار می‌کنند چه می‌شود.

</div>
-->

---
layout: default
class: sc
section: Polling
---

<div class="sc-kicker">Relay · Concurrency</div>

# Multiple Polling Workers

<div class="sc-lead">Claim different rows · skip locked work · recover expired locks.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="200" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="180" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared Outbox</text>
    <rect x="70" y="85" width="220" height="36" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="180" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">row A · locked by W1</text>
    <rect x="70" y="130" width="220" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="180" y="153" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">row B · locked by W2</text>
    <rect x="70" y="175" width="220" height="36" rx="8" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" stroke-dasharray="4 3" />
    <text x="180" y="198" text-anchor="middle" fill="#94a3b8" style="font-size:12px" font-weight="700">row C · pending</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScGlyph kind="worker" :x="450" :y="90" :scale="0.45" label="Worker 1" :labelSize="11" />
    <ScGlyph kind="worker" :x="450" :y="190" :scale="0.45" label="Worker 2" :labelSize="11" />
    <ScArrow :x1="330" :y1="100" :x2="400" :y2="90" color="#34d399" :width="2" />
    <ScArrow :x1="330" :y1="150" :x2="400" :y2="190" color="#7dd3fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="560" y="40" width="320" height="180" rx="14" fill="rgba(16,27,43,0.7)" stroke="#2a3f5c" />
    <text x="720" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">PostgreSQL</text>
    <text x="720" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">FOR UPDATE SKIP LOCKED</text>
    <text x="720" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Workers claim different rows</text>
    <text x="720" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Expired locked_until → pending</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی چند ⁨Worker⁩ همزمان ⁨outbox⁩ را می‌خوانند، نباید روی یک ردیف با هم بجنگند. در ⁨PostgreSQL⁩، ⁨FOR UPDATE SKIP LOCKED⁩ کمک می‌کند هر ⁨Worker⁩ ردیف‌هایی را بردارد که هنوز قفل نشده‌اند و ردیف‌های قفل‌شده‌ی دیگری را رد کند.

اگر یک ⁨Worker⁩ وسط دسته بمیرد، ردیف‌ها نباید برای همیشه غیرقابل دسترس بمانند. با منقضی شدن ⁨locked_until⁩ می‌توان آن‌ها را دوباره به حالت ⁨pending⁩ برگرداند تا ⁨Worker⁩ دیگری بردارد. این جزئیات عملیاتی برای مقیاس‌پذیری ⁨Polling⁩ حیاتی‌اند.

</div>
-->

---
layout: default
class: sc
section: CDC
---

<div class="sc-kicker">Relay · CDC</div>

# CDC Relay: Read the Database Change Log

<div class="sc-lead">Detect committed outbox inserts from the database log.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="90" :y="80" :scale="0.45" label="Order Service" :labelSize="11" />
    <ScArrow :x1="90" :y1="120" :x2="90" :y2="165" color="#f4c14a" :width="2" />
    <ScGlyph kind="db" :x="90" :y="210" :scale="0.45" label="Database" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="200" y="160" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="310" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Change log</text>
    <text x="310" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">PostgreSQL WAL</text>
    <text x="310" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">MySQL binlog</text>
    <ScArrow :x1="140" :y1="210" :x2="195" :y2="210" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="425" :y1="210" :x2="500" :y2="140" color="#34d399" :width="2.2" />
    <rect x="505" y="70" width="220" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="615" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">CDC connector</text>
    <text x="615" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g., Debezium</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="730" :y1="115" :x2="790" :y2="115" color="#d8b4fe" :width="2.2" />
    <ScGlyph kind="queue" :x="850" :y="115" :scale="0.48" label="Kafka" :labelSize="12" />
    <text x="615" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Outbox insert → Kafka</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Change Data Capture⁩ یا ⁨CDC⁩ مسیر دیگری است: به‌جای این‌که مرتب جدول ⁨outbox⁩ را پرس‌وجو کنید، از لاگ تغییرات پایگاه استفاده می‌کنید—مثل ⁨PostgreSQL WAL⁩ یا ⁨MySQL binlog⁩. یک کانکتور ⁨CDC⁩، مثلاً ⁨Debezium⁩، درج‌های ⁨commit⁩شده‌ی ⁨outbox⁩ را می‌بیند و به ⁨Kafka⁩ منتشر می‌کند.

ایده‌ی کلیدی همان است: رویداد اول با تراکنش محلی ذخیره شده؛ ⁨CDC⁩ فقط روش کشف و انتشار بعد از ⁨commit⁩ را عوض می‌کند. ⁨Debezium⁩ اینجا فقط مثال نام‌برده در منبع است، نه تنها گزینه‌ی دنیا.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Trade-Off</div>

# Polling or CDC?

<div class="sc-lead">Choose for your constraints — neither is universally best.</div>

<div class="mt-3" style="display:grid; grid-template-columns: 1.1fr 1fr 1fr; gap:0.55rem">
  <div class="sc-card" style="padding:0.55rem 0.7rem; background:transparent; border-color:transparent">
    <div class="muted" style="font-size:0.85rem; font-weight:700">Dimension</div>
  </div>
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.7rem; border-color:rgba(244,193,74,0.4)">
    <div style="color:#fde68a; font-weight:800; font-size:0.95rem">Polling</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.7rem; border-color:rgba(52,211,153,0.4)">
    <div style="color:#a7f3d0; font-weight:800; font-size:0.95rem">CDC</div>
  </div>

  <div class="muted" style="font-size:0.9rem; padding:0.35rem 0.5rem; font-weight:700">Discovery</div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Timed table queries</div></div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Database change log</div></div>

  <div class="muted" style="font-size:0.9rem; padding:0.35rem 0.5rem; font-weight:700">Latency</div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Up to polling interval</div></div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Usually lower</div></div>

  <div class="muted" style="font-size:0.9rem; padding:0.35rem 0.5rem; font-weight:700">Database load</div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Repeated queries</div></div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">No polling queries</div></div>

  <div class="muted" style="font-size:0.9rem; padding:0.35rem 0.5rem; font-weight:700">Complexity</div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Low</div></div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.9rem">Medium to high</div></div>

  <div class="muted" style="font-size:0.9rem; padding:0.35rem 0.5rem; font-weight:700">Operations</div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.88rem; line-height:1.35">Relay workers and claims</div></div>
  <div class="sc-card" style="padding:0.5rem 0.7rem"><div style="font-size:0.88rem; line-height:1.35">Connector health, offsets, log retention, permissions</div></div>
</div>

<!--
<div dir="rtl" lang="fa">

مقایسه را ساده نگه داریم. ⁨Polling⁩ با پرس‌وجوی زمان‌بندی‌شده جدول را کشف می‌کند؛ تأخیر تا بازه‌ی ⁨poll⁩ است؛ بار تکراری روی پایگاه دارد؛ پیچیدگی‌اش کم است؛ و عملیاتش حول ⁨Worker⁩ها و ⁨claim⁩ ردیف‌ها می‌چرخد.

⁨CDC⁩ از لاگ تغییرات می‌خواند؛ معمولاً تأخیر کمتری دارد و پرس‌وجوی تکراری ندارد؛ ولی پیچیدگی‌اش متوسط تا بالاست و سلامت کانکتور، ⁨offset⁩، نگهداری لاگ و مجوزها را هم باید اداره کنید. ⁨Polling⁩ ساده‌تر و سازگارتر است؛ ⁨CDC⁩ می‌تواند بار و تأخیر را کم کند. هیچ‌کدام برای همه‌ی سیستم‌ها بهترین نیست.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Semantics</div>

# The Outbox Provides At-Least-Once Delivery

<div class="sc-lead">Duplicates are possible. Exactly-once is not the claim.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="25" width="200" height="60" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="120" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Broker accepts event</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="225" :y1="55" :x2="265" :y2="55" color="#fb7185" :width="2" dashed />
    <rect x="270" y="25" width="260" height="60" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="400" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Relay crashes before mark</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="535" :y1="55" :x2="575" :y2="55" color="#f4c14a" :width="2" />
    <rect x="580" y="25" width="200" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="680" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Event still pending</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="180" y="130" width="560" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="164" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Relay restarts → publishes again → duplicates are possible</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="220" y="215" width="480" height="45" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="244" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">At-least-once · not exactly-once</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Outbox⁩ رویداد را همراه تراکنش کسب‌وکار بادوام می‌کند. اگر ⁨Relay⁩ سالم بماند و ⁨retry⁩ کند، رویداد در نهایت به ⁨Broker⁩ می‌رسد. اما اگر ⁨Broker⁩ رویداد را بپذیرد و ⁨Relay⁩ قبل از علامت‌زدن «منتشر شد» کرش کند، بعد از راه‌اندازی دوباره همان رویداد را می‌فرستد.

پس این الگو عموماً ⁨at-least-once delivery⁩ می‌دهد، نه ⁨exactly-once⁩. تکراری‌ها ممکن‌اند. این محدودیت را باید در طراحی مصرف‌کننده بپذیرید—نه این‌که وانمود کنید ⁨Outbox⁩ به‌تنهایی دقیقاً یک‌بار تحویل می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Consumers</div>

# Make Consumers Idempotent

<div class="sc-lead">Check event ID · apply effect · record ID · one local transaction.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="180" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="130" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">OrderCreated</text>
    <text x="130" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">event arrives</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="225" :y1="75" :x2="280" :y2="75" color="#5eead4" :width="2" />
    <ScGlyph kind="app" :x="340" :y="75" :scale="0.42" label="Inventory" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="460" y="20" width="420" height="230" rx="16" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" />
    <text x="670" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">One consumer database transaction</text>
    <rect x="490" y="80" width="360" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="670" y="106" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1 · Check event ID</text>
    <rect x="490" y="135" width="360" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="670" y="161" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2 · Apply business effect</text>
    <rect x="490" y="190" width="360" height="40" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="670" y="216" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">3 · Record event ID · processed_events</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Idempotency⁩ یعنی پردازش چندباره‌ی همان درخواست، همان اثری را بگذارد که یک‌بار پردازش کرده. در عمل، مصرف‌کننده شناسه‌ی رویداد را چک می‌کند؛ اگر قبلاً دیده شده، رد می‌شود؛ وگرنه اثر کسب‌وکار را اعمال می‌کند و شناسه را در جدولی مثل ⁨processed_events⁩ ثبت می‌کند.

این سه کار باید در یک تراکنش محلی پایگاه مصرف‌کننده باشند. اگر اثر را اعمال کنید ولی شناسه را ثبت نکنید، تکرار بعدی دوباره اثر می‌گذارد. اگر شناسه را زود ثبت کنید و بعد شکست بخورید، ممکن است اثر را از دست بدهید. پس چک، اعمال، و ثبت باید با هم ⁨commit⁩ شوند.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Together</div>

# Outbox + Inbox: Effectively-Once Business Effects

<div class="sc-lead">At-least-once on the wire · effectively-once in business effects.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="180" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="120" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Producer</text>
    <text x="120" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Outbox</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="85" :x2="280" :y2="85" color="#d8b4fe" :width="2.2" />
    <rect x="285" y="40" width="200" height="90" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="385" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Broker</text>
    <text x="385" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">at-least-once delivery</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="495" :y1="85" :x2="555" :y2="85" color="#5eead4" :width="2.2" />
    <rect x="560" y="40" width="320" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Consumer</text>
    <text x="720" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Inbox / processed events</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="180" y="175" width="560" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="209" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Effectively-once business effects</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Outbox⁩ در سمت تولیدکننده و ردیابی رویدادهای پردازش‌شده به سبک ⁨Inbox⁩ در سمت مصرف‌کننده مکمل هم‌اند. روی سیم تحویل معمولاً ⁨at-least-once⁩ است؛ اثر کسب‌وکار می‌تواند عملاً یک‌بار شود اگر مصرف‌کننده تکراری‌ها را دفع کند.

بعضی عملیات ذاتاً ⁨idempotent⁩اند—مثل تنظیم وضعیت روی ⁨SHIPPED⁩. بعضی‌ها نیستند—مثل افزایش شمارنده یا اضافه کردن پول به موجودی—و نیاز به محافظت صریح از تکرار دارند. پشتیبانی ⁨exactly-once⁩ توصیف‌شده برای ⁨Kafka⁩ وقتی از یک ⁨topic⁩ می‌خوانید و در تراکنش ⁨Kafka⁩ به ⁨topic⁩ دیگری می‌نویسید، داخل ⁨Kafka⁩ می‌ماند؛ به‌روزرسانی پایگاه، ایمیل، یا فراخوانی ⁨API⁩ پرداخت را دقیقاً یک‌بار نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering</div>

# Ordering Usually Matters Per Entity

<div class="sc-lead">Preserve order for the same aggregate. Different aggregates can proceed independently.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="420" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="250" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">order-123</text>
    <rect x="70" y="90" width="110" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="125" y="116" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Created</text>
    <ScArrow :x1="185" :y1="111" :x2="215" :y2="111" color="#5eead4" :width="2" />
    <rect x="220" y="90" width="110" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="275" y="116" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Updated</text>
    <ScArrow :x1="335" :y1="111" :x2="365" :y2="111" color="#5eead4" :width="2" />
    <rect x="370" y="90" width="70" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="405" y="116" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Cancel</text>
    <text x="250" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">OrderCreated → OrderUpdated → OrderCancelled</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="500" y="30" width="380" height="180" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="690" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">order-456</text>
    <rect x="560" y="95" width="260" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="690" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Independent events</text>
    <text x="690" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">can proceed without waiting</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب معمولاً برای یک موجودیت مهم است، نه لزوماً برای کل سیستم. اگر ⁨OrderCancelled⁩ قبل از ⁨OrderCreated⁩ به مصرف‌کننده برسد، ممکن است گیج شود یا وضعیت نادرست بسازد. برای همان سفارش، دنباله‌ی ⁨Created → Updated → Cancelled⁩ باید حفظ شود.

سفارش‌های مختلف می‌توانند مستقل جلو بروند. بسیاری از سیستم‌ها به ترتیب سراسری روی همه‌ی رویدادهای برنامه نیاز ندارند؛ ترتیب به‌ازای ⁨aggregate⁩ کافی است. این تمایز طراحی ⁨Relay⁩ و پارتیشن‌بندی ⁨Kafka⁩ را ساده‌تر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering · Techniques</div>

# Preserve Per-Entity Order

<div class="sc-lead">Kafka key helps · the relay must still publish in sequence.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div>
    <svg viewBox="0 0 440 220" class="sc-svg">
      <g class="sc-in" style="--d:.08s">
        <rect x="20" y="20" width="400" height="180" rx="14" fill="rgba(16,27,43,0.7)" stroke="#2a3f5c" />
        <text x="220" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Kafka key = aggregate ID</text>
        <rect x="50" y="80" width="340" height="45" rx="10" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
        <text x="220" y="108" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">same key → same partition · append order kept</text>
        <text x="220" y="165" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">The relay must still publish in sequence</text>
      </g>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Techniques</div>
    <div class="mt-3" style="font-size:0.95rem; line-height:1.7; color:#d5e0ee">
      <div>• Kafka key = aggregate ID</div>
      <div>• Per-entity sequence number</div>
      <div>• One worker per entity at a time</div>
      <div>• Hold later events if an earlier one fails</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Kafka⁩ پیام‌هایی با کلید یکسان را به یک ⁨partition⁩ می‌فرستد و ترتیب افزودن در همان ⁨partition⁩ را حفظ می‌کند. ولی این کافی نیست: ⁨Relay⁩ هنوز باید رویدادها را به ترتیب درست منتشر کند. فقط مرتب‌سازی با ⁨timestamp⁩ ممکن است با تراکنش‌ها یا ⁨Worker⁩های همزمان کافی نباشد.

تکنیک‌های منبع: کلید ⁨Kafka⁩ را برابر شناسه‌ی ⁨aggregate⁩ بگذارید؛ شماره‌ی توالی به‌ازای موجودیت نگه دارید؛ در یک زمان یک ⁨Worker⁩ روی یک موجودیت کار کند؛ و اگر رویداد قبلی شکست خورد، رویدادهای بعدی همان موجودیت را نگه دارید. پارتیشن ترتیب را حفظ می‌کند فقط اگر شما به ترتیب درست منتشر کرده باشید.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Failure Handling</div>

# Retries, Backoff, and Poison Events

<div class="sc-lead">Retry temporary failures. Stop looping on poison events.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="400" height="200" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Temporary failure</text>
    <text x="240" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">broker / network blip</text>
    <ScArrow :x1="140" :y1="145" :x2="340" :y2="145" color="#5eead4" :width="2" />
    <text x="240" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Exponential backoff → Retry</text>
    <text x="240" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">schedule with available_at</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="30" width="400" height="200" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="70" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Poison event</text>
    <text x="680" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">consistently invalid / rejected</text>
    <text x="680" y="160" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Mark failed · Record error · Alert</text>
    <text x="680" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">do not retry forever</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

شکست موقت ⁨Broker⁩ یا شبکه را با ⁨retry⁩ و ⁨exponential backoff⁩ مدیریت کنید تا به ⁨Broker⁩ تحت فشار فشار بیشتری نیاورید. زمان تلاش بعدی را با ⁨available_at⁩ زمان‌بندی کنید.

رویداد سمی یا ⁨poison event⁩ داستان دیگری است: اگر رویداد همیشه نامعتبر یا غیرقابل قبول باشد، تکرار بی‌پایان درستش نمی‌کند. آن را ⁨failed⁩ علامت بزنید، خطا را ثبت کنید، و به مهندس ⁨alert⁩ بدهید. اگر ترتیب مهم است، رویدادهای بعدی همان موجودیت ممکن است باید مسدود بمانند، در حالی که موجودیت‌های دیگر ادامه می‌دهند.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Observability</div>

# Monitor the Outbox Backlog

<div class="sc-lead">Two signals that surface a stalled or lagging relay.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="30" width="760" height="200" rx="18" fill="rgba(16,27,43,0.8)" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Outbox monitoring</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="130" y="100" width="300" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="280" y="140" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Number of</text>
    <text x="280" y="165" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">unpublished events</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="490" y="100" width="300" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="640" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Age of oldest</text>
    <text x="640" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">unpublished event</text>
  </g>
</svg>

<div class="sc-chips mt-3 sc-in" style="--d:.36s">
  <div class="sc-chip bad">Alert example: oldest unpublished event exceeds a few minutes</div>
</div>

<!--
<div dir="rtl" lang="fa">

اگر تعداد رویدادهای منتشرنشده رشد کند، یا قدیمی‌ترین رویداد منتشرنشده خیلی دیر بماند، احتمال دارد ⁨Relay⁩ متوقف شده یا عقب افتاده باشد. دو سیگنال توصیه‌شده همین‌ها هستند: تعداد رویدادهای منتشرنشده، و سن قدیمی‌ترین رویداد منتشرنشده.

مثال ⁨alert⁩ در منبع: اگر قدیمی‌ترین رویداد منتشرنشده از چند دقیقه بیشتر شود، زودتر متوجه مشکل می‌شوید. این پایش ساده است، ولی جلوی خاموشی بی‌صدای مسیر انتشار را می‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Lifecycle</div>

# Clean Up Safely

<div class="sc-lead">Retain briefly for recovery · then delete without losing capture.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="200" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="140" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Published</text>
    <text x="140" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">mark success</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="245" :y1="85" :x2="295" :y2="85" color="#f4c14a" :width="2" />
    <rect x="300" y="50" width="240" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="420" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Retention period</text>
    <text x="420" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">debug / recovery</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="545" :y1="85" :x2="595" :y2="85" color="#5eead4" :width="2" />
    <rect x="600" y="50" width="260" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="730" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Delete / drop partition</text>
    <text x="730" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">after capture is safe</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="100" y="160" width="720" height="70" rx="14" fill="rgba(148,163,184,0.1)" stroke="#94a3b8" />
    <text x="460" y="190" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="700">Partition by time for high volume · Never delete before reliable capture</text>
    <text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CDC may delete after the insert is captured from the log</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ردیف‌های ⁨outbox⁩ انباشته می‌شوند؛ پاک‌سازی جلوی رشد مداوم را می‌گیرد و می‌تواند از کند شدن پرس‌وجو و نوشتن جلوگیری کند. ردیف‌های منتشرشده را موقتاً نگه دارید—مثلاً چند روز—تا عیب‌یابی و بازیابی آسان‌تر باشد؛ بعد حذف کنید.

در حجم بالا، پارتیشن‌بندی زمانی و حذف پارتیشن‌های قدیمی کارآمدتر از حذف تک‌تک ردیف‌هاست. سیستم‌های ⁨CDC⁩ ممکن است استراتژی دیگری داشته باشند، از جمله حذف ردیف بعد از این‌که درج از لاگ گرفته شد. هرگز قبل از این‌که مکانیزم انتشار رویداد را به‌طور قابل‌اعتماد گرفته باشد، حذف نکنید.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">When to Use</div>

# When the Outbox Is Worth the Complexity

<div class="sc-lead">More reliability, more components, and delivery delay.</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Useful when</div>
    <div class="mt-3" style="font-size:0.92rem; line-height:1.65; color:#d5e0ee">
      <div>• Event-driven services</div>
      <div>• Saga workflows</div>
      <div>• Keeping indexes, caches, or downstream stores in sync</div>
      <div>• Lost events could cause serious inconsistency</div>
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">May not be worthwhile when</div>
    <div class="mt-3" style="font-size:0.92rem; line-height:1.65; color:#d5e0ee">
      <div>• Loss of non-critical analytics or telemetry events is acceptable</div>
      <div>• All operations fit in one database transaction</div>
    </div>
  </div>
</div>

<div class="sc-chips mt-3 sc-in" style="--d:.28s">
  <div class="sc-chip gold">More reliability · more components · delivery delay</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Outbox⁩ وقتی ارزش دارد که اطلاع‌رسانی قابل‌اعتماد مهم باشد: سرویس‌های رویدادمحور، جریان‌های ⁨Saga⁩، همگام‌ماندن ایندکس و کش و فروشگاه‌های پایین‌دستی، یا جایی که گم شدن رویداد ناسازگاری جدی می‌سازد.

اگر از دست رفتن رویدادهای غیرحیاتی ⁨analytics⁩ یا ⁨telemetry⁩ پذیرفتنی است، یا همه‌ی عملیات در یک تراکنش پایگاه جا می‌شوند، شاید این پیچیدگی به‌صرفه نباشد. هزینه واقعی است: جدول ⁨outbox⁩، ⁨Relay⁩ یا پایپ‌لاین ⁨CDC⁩، پایش، پاک‌سازی، مصرف‌کننده‌های ⁨idempotent⁩، و تأخیر قبل از رسیدن رویداد به سرویس‌های پایین‌دستی.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Summary</div>

# A Reliable Event Pipeline

<div class="sc-lead">Close the commit-to-publish gap — then operate the rest carefully.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="25" width="160" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="100" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Business TX</text>
    <text x="100" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ outbox row</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="185" :y1="70" :x2="220" :y2="70" color="#f4c14a" :width="2" />
    <rect x="225" y="25" width="140" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="295" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Relay</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="370" :y1="70" :x2="405" :y2="70" color="#d8b4fe" :width="2" />
    <rect x="410" y="25" width="140" height="90" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="480" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Broker</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="555" :y1="70" :x2="590" :y2="70" color="#34d399" :width="2" />
    <rect x="595" y="25" width="290" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="740" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Idempotent consumer</text>
    <text x="740" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">processed event IDs</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.45rem">
  <div class="sc-chip good" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Commit business data + event atomically</div>
  <div class="sc-chip teal" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Publish asynchronously</div>
  <div class="sc-chip bad" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Expect duplicates</div>
  <div class="sc-chip good" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Use idempotent consumers</div>
  <div class="sc-chip gold" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Protect ordering when needed</div>
  <div class="sc-chip" style="font-size:0.78rem; white-space:normal; height:auto; padding:0.45rem 0.65rem; line-height:1.3">Retry, monitor, and clean up safely</div>
</div>

<div class="mt-3 sc-in" style="--d:.4s; text-align:center">
  <div style="font-size:1.15rem; color:#fde68a; font-weight:700">Which failure window would an outbox remove in your system?</div>
</div>

<!--
<div dir="rtl" lang="fa">

درس اصلی این است: ⁨Outbox⁩ شکاف بین ⁨commit⁩ داده‌ی کسب‌وکار و ثبت رویداد برای انتشار را می‌بندد. داده و رویداد با هم ماندگار می‌شوند؛ انتشار ناهمزمان است؛ تکراری محتمل است؛ مصرف‌کننده باید ⁨idempotent⁩ باشد؛ ترتیب در صورت نیاز محافظت شود؛ و ⁨retry⁩، پایش و پاک‌سازی ایمن بخشی از همان پایپ‌لاین قابل‌اعتمادند.

قابلیت اطمینان فقط به جدول ⁨outbox⁩ ختم نمی‌شود—به ⁨Relay⁩ سالم، مصرف‌کننده‌ی امن در برابر تکرار، و عملیات درست هم وابسته است. سؤال پایانی اسلاید را برای سیستم خودتان جدی بگیرید: کدام پنجره‌ی شکست را ⁨Outbox⁩ از بین می‌برد؟

</div>
-->
