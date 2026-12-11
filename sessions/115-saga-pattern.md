---
theme: default
title: The Saga Pattern
info: |
  The Saga Pattern — System Design Fundamentals, Session 115.
  A Persian-narrated educational video covering local transactions across
  services, compensating business actions, Saga vs 2PC trade-offs, the order
  workflow happy path and payment-failure compensation, compensation vs
  rollback, choreography and orchestration, durable saga state, recovery,
  idempotency, timeouts, retries, the transactional outbox, intermediate
  states, pivot transactions, use cases, and an implementation checklist.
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
  ogTitle: The Saga Pattern
  ogDescription: Coordinating business workflows across services
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 115</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Distributed Workflows</div>
<h1 style="font-size: 2.25rem; line-height: 1.08">The Saga<br><span style="color:#f4c14a">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Coordinating business workflows<br>across services.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="130" y="12" width="200" height="48" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="42" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Saga Orchestrator</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="175" y1="60" x2="70" y2="105" stroke="#2a3f5c" stroke-width="2" />
    <line x1="210" y1="60" x2="170" y2="105" stroke="#2a3f5c" stroke-width="2" />
    <line x1="250" y1="60" x2="290" y2="105" stroke="#2a3f5c" stroke-width="2" />
    <line x1="285" y1="60" x2="390" y2="105" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="70" :y="135" :scale="0.42" label="Order" :labelSize="11" />
    <ScGlyph kind="app" :x="170" :y="135" :scale="0.42" label="Inventory" :labelSize="11" />
    <ScGlyph kind="app" :x="290" :y="135" :scale="0.42" label="Payment" :labelSize="11" />
    <ScGlyph kind="app" :x="390" :y="135" :scale="0.42" label="Shipping" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScGlyph kind="db" :x="70" :y="230" :scale="0.36" label="Order DB" :labelSize="10" />
    <ScGlyph kind="db" :x="170" :y="230" :scale="0.36" label="Inv DB" :labelSize="10" />
    <ScGlyph kind="db" :x="290" :y="230" :scale="0.36" label="Pay DB" :labelSize="10" />
    <ScGlyph kind="db" :x="390" :y="230" :scale="0.36" label="Ship DB" :labelSize="10" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="230" y="300" text-anchor="middle" fill="#93a6bd" style="font-size:11px">each service owns its database</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و پانزدهم ⁨System Design Fundamentals⁩. امروز ⁨The Saga Pattern⁩. یعنی هماهنگ کردن یه جریان کسب‌وکار بین چند تا سرویس که هر کدوم ⁨database⁩ جدا دارن.

فرض کنید سفارش فروشگاهی. باید سفارش ساخته بشه، موجودی ⁨reserve⁩ بشه، ⁨payment⁩ گرفته بشه، و ارسال برنامه‌ریزی بشه. از دید کاربر یه اقدامه. از دید سیستم چند تا سرویس مستقل با ⁨commit⁩های محلی جدا. سؤال اینه: اگه یکی از مرحله‌ها ⁨fail⁩ بشه، چطور نتیجه‌ی کسب‌وکار رو دوباره سازگار کنیم، بدون اینکه یه ⁨transaction⁩ واحد روی همه‌ی ⁨database⁩ها باز بمونه؟

تو این دوازده تا پونزده دقیقه تعریف ⁨Saga⁩، فرقش با ⁨2PC⁩، مسیر موفق و ⁨compensation⁩ شکست، ⁨choreography⁩ و ⁨orchestration⁩، ⁨state⁩ پایدار، ⁨idempotency⁩، ⁨outbox⁩، ⁨state⁩های میانی، و ⁨checklist⁩ پیاده‌سازی رو می‌بینیم. بذارید از همون سؤال شروع کنیم. چرا یه ⁨transaction⁩ توزیع‌شده‌ی واحد معمولاً کافی نیست؟

</div>
-->

---
layout: default
class: sc
section: Why Not 2PC
---

<div class="sc-kicker">Motivation</div>

# Why Not One Distributed Transaction?

<div class="sc-lead">One business action; multiple service-owned databases.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="10" width="400" height="120" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="240" y="40" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Global transaction boundary</text>
    <text x="110" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Order</text>
    <text x="220" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Inventory</text>
    <text x="340" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Payment</text>
    <text x="240" y="112" text-anchor="middle" fill="#fecaca" style="font-size:11px">participants wait for a shared decision</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="10" width="400" height="120" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="680" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Separate local commits</text>
    <text x="560" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Order</text>
    <text x="670" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Inventory</text>
    <text x="790" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Payment</text>
    <text x="680" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">each service commits on its own</text>
  </g>
</svg>

<div class="sc-grid-3 mt-3" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.24s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">2PC waits</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.4">Participants wait for a global decision; can block</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.3s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">External APIs</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.4">May not support prepare / commit</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.36s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Saga approach</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.4">Local transactions + business recovery actions</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چرا یه ⁨transaction⁩ واحد روی این سرویس‌ها کار نمی‌کنه؟ چون هر سرویس مالک ⁨database⁩ خودشه. ⁨2PC⁩ تلاش می‌کنه یه تصمیم سراسری بسازه. ⁨participant⁩ها ⁨prepare⁩ می‌کنن و منتظر تصمیم نهایی می‌مونن. تو این فاصله ⁨lock⁩ها نگه داشته می‌شن و اگه ⁨coordinator⁩ یا شبکه مشکل داشته باشه، ممکنه همه ⁨block⁩ بمونن.

علاوه بر این، خیلی از ⁨API⁩های خارجی اصلاً ⁨prepare/commit⁩ دوفازی رو پشتیبانی نمی‌کنن. مثلاً درگاه ⁨payment⁩ یا سرویس ارسال. پس برای جریان‌هایی با رقابت ⁨lock⁩، ⁨unavailable⁩ بودن موقت، یا تأمین‌کننده‌ی بیرونی، ⁨2PC⁩ اغلب ⁨fit⁩ ضعیفی داره.

⁨Saga⁩ مسیر دیگه‌ای می‌گیره. هر سرویس ⁨transaction⁩ محلی خودش رو ⁨commit⁩ می‌کنه، و اگه مرحله‌ی بعدی ⁨fail⁩ بشه، با اقدام‌های کسب‌وکار جبرانی اثر مرحله‌های قبلی رو ترمیم می‌کنیم. نه با یه ⁨rollback⁩ سراسری.

</div>
-->

---
layout: default
class: sc
section: What Is a Saga
---

<div class="sc-kicker">Definition</div>

# What Is a Saga?

<div class="sc-lead">A sequence of local transactions. Each step commits independently.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="185" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="112" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Create order</text>
    <ScArrow :x1="210" :y1="47" :x2="245" :y2="47" color="#5eead4" :width="2" />
    <rect x="250" y="20" width="185" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="342" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Reserve inventory</text>
    <ScArrow :x1="440" :y1="47" :x2="475" :y2="47" color="#5eead4" :width="2" />
    <rect x="480" y="20" width="185" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="572" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Charge payment</text>
    <ScArrow :x1="670" :y1="47" :x2="705" :y2="47" color="#5eead4" :width="2" />
    <rect x="710" y="20" width="185" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="802" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Schedule shipping</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="460" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">If a step fails → compensate completed steps</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="710" y="140" width="185" height="48" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="802" y="170" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Payment failed</text>
    <ScArrow :x1="705" :y1="164" :x2="440" :y2="164" color="#fb7185" :width="2" />
    <rect x="250" y="140" width="185" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="342" y="170" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Release inventory</text>
    <ScArrow :x1="245" :y1="164" :x2="210" :y2="164" color="#fb7185" :width="2" />
    <rect x="20" y="140" width="185" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="112" y="170" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Cancel order</text>
  </g>
</svg>

<div class="sc-chips mt-3 sc-in" style="--d:.4s">
  <div class="sc-chip teal">Local commits</div>
  <div class="sc-chip gold">Independent steps</div>
  <div class="sc-chip bad">Compensate on failure</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Saga⁩ یه دنباله از ⁨transaction⁩های محلی‌ـه. هر مرحله توسط سرویس خودش مستقل ⁨commit⁩ می‌شه. وقتی یه مرحله موفق می‌شه، اثرش دیگه «باز» نیست. تو ⁨database⁩ همون سرویس ثبت شده. ⁨Saga⁩ جلو می‌ره تا یا تموم بشه، یا اگه مرحله‌ای ⁨fail⁩ بشه، اثر کسب‌وکار مرحله‌های تکمیل‌شده رو با اقدام‌های جبرانی، معمولاً به‌ترتیب معکوس، ترمیم کنه.

پس تعریف رو دقیق نگه دارید. ⁨Saga⁩ اتمی بودن یه ⁨transaction⁩ دیتابیس روی چند سرویس نیست. یه جریان کسب‌وکاره که با ⁨commit⁩های مستقل و ⁨recovery⁩ کسب‌وکار کار می‌کنه. حالا این رو کنار ⁨2PC⁩ بذاریم تا فرق‌ها روشن بشه.

</div>
-->

---
layout: default
class: sc
section: Saga vs 2PC A
---

<div class="sc-kicker">Trade-offs · 1 of 2</div>

# Saga vs. 2PC

<div class="sc-lead">Different consistency and locking models — not the same atomic commit.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th style="width:22%">Aspect</th>
      <th style="width:39%">2PC</th>
      <th style="width:39%">Saga</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Consistency</td>
      <td>Atomic commit</td>
      <td style="color:#fde68a">Eventual business consistency</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Locking</td>
      <td>Held while waiting</td>
      <td style="color:#fde68a">Local locks released after each step</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Availability</td>
      <td>May block</td>
      <td style="color:#fde68a">Retry and recover in background</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

تو ⁨2PC⁩ هدف ⁨atomic commit⁩ ـه. یا همه با هم ⁨commit⁩ می‌کنن یا هیچ‌کدوم. ⁨lock⁩ها تا تصمیم سراسری نگه داشته می‌شن و تو ⁨failure⁩ هماهنگ‌کننده ممکنه ⁨participant⁩ها ⁨block⁩ بمونن.

تو ⁨Saga⁩ سازگاری کسب‌وکار به‌صورت تدریجی و نهایی به دست میاد. هر مرحله ⁨lock⁩ محلی‌ش رو بعد از ⁨commit⁩ آزاد می‌کنه و ⁨recovery⁩ می‌تونه تو پس‌زمینه با ⁨retry⁩ و ⁨compensation⁩ پیش بره. یعنی ⁨atomicity⁩ یا ⁨isolation⁩ یه ⁨transaction⁩ دیتابیس رو ادعا نمی‌کنیم. عمداً مدل دیگه‌ای انتخاب کردیم. اسلاید بعدی سه تا جنبه‌ی دیگه رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Saga vs 2PC B
---

<div class="sc-kicker">Trade-offs · 2 of 2</div>

# Saga vs. 2PC — Isolation and Fit

<div class="sc-lead">Sagas tolerate visible intermediate states; 2PC aims to hide them.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th style="width:22%">Aspect</th>
      <th style="width:39%">2PC</th>
      <th style="width:39%">Saga</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Isolation</td>
      <td>No visible partial results</td>
      <td style="color:#fde68a">Intermediate states can be visible</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">External systems</td>
      <td>Require prepare / commit</td>
      <td style="color:#fde68a">Action + compensation can work</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Best fit</td>
      <td>Controlled transactional resources</td>
      <td style="color:#fde68a">Long-running service workflows</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

⁨2PC⁩ سعی می‌کنه نتیجه‌های جزئی دیده نشن. ⁨Saga state⁩های میانی رو قبول می‌کنه. مثلاً سفارش ⁨PENDING⁩ یا موجودی ⁨reserve⁩‌شده قبل از ⁨payment⁩. برای سیستم‌های بیرونی که ⁨prepare/commit⁩ ندارن، مسیر «اقدام به‌علاوه‌ی ⁨compensation⁩» اغلب واقعی‌تره.

پس ⁨fit⁩ رو این‌طور جمع کنید. ⁨2PC⁩ برای ⁨resource⁩های تراکنشی کنترل‌شده. ⁨Saga⁩ برای جریان‌های طولانی بین سرویس‌ها. ⁨Saga⁩ جایگزین همه‌جانبه برای ⁨2PC⁩ یا معادل ⁨atomic commit⁩ توزیع‌شده نیست. مدل ⁨consistency⁩ و ⁨recovery⁩ متفاوتی‌ـه. حالا مسیر موفق سفارش رو قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Happy Path
---

<div class="sc-kicker">Order Example</div>

# Example: The Order Saga Happy Path

<div class="sc-lead">Create PENDING → Reserve → Charge → Schedule → Mark CONFIRMED.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <text x="70" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Order</text>
    <text x="70" y="88" fill="#93a6bd" style="font-size:12px" font-weight="700">Inventory</text>
    <text x="70" y="148" fill="#93a6bd" style="font-size:12px" font-weight="700">Payment</text>
    <text x="70" y="208" fill="#93a6bd" style="font-size:12px" font-weight="700">Shipping</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <line x1="150" y1="22" x2="900" y2="22" stroke="#2a3f5c" stroke-width="1.5" />
    <line x1="150" y1="82" x2="900" y2="82" stroke="#2a3f5c" stroke-width="1.5" />
    <line x1="150" y1="142" x2="900" y2="142" stroke="#2a3f5c" stroke-width="1.5" />
    <line x1="150" y1="202" x2="900" y2="202" stroke="#2a3f5c" stroke-width="1.5" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="170" y="5" width="130" height="34" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="235" y="27" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">PENDING</text>
    <rect x="330" y="65" width="130" height="34" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="395" y="87" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Reserve items</text>
    <rect x="490" y="125" width="130" height="34" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="555" y="147" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Charge</text>
    <rect x="650" y="185" width="130" height="34" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="715" y="207" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Schedule</text>
    <rect x="760" y="5" width="130" height="34" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2" />
    <text x="825" y="27" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">CONFIRMED</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="260" text-anchor="middle" fill="#93a6bd" style="font-size:13px">One local commit per service — no open global transaction</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر موفق این‌طور پیش می‌ره. سرویس ⁨Order⁩ سفارش رو تو وضعیت ⁨PENDING⁩ می‌سازه و محلی ⁨commit⁩ می‌کنه. بعد ⁨Inventory⁩ اقلام رو ⁨reserve⁩ می‌کنه و ⁨commit⁩ می‌کنه. ⁨Payment⁩ مشتری رو ⁨charge⁩ می‌کنه و ⁨commit⁩ می‌کنه. ⁨Shipping⁩ ارسال رو زمان‌بندی می‌کنه و ⁨commit⁩ می‌کنه. آخرش سفارش ⁨CONFIRMED⁩ می‌شه.

نکته‌ی حیاتی: هیچ سرویسی ⁨transaction⁩ش رو باز نگه نمی‌داره تا بقیه تموم بشن. هر مرحله تو ⁨database⁩ مال همون سرویس بسته می‌شه، بعد مرحله‌ی بعد شروع می‌شه. این همون مدلیه که ⁨Saga⁩ می‌سازه. و همون‌جاییه که اگه ⁨payment fail⁩ بشه، باید ⁨compensation⁩ طراحی کرده باشیم.

</div>
-->

---
layout: default
class: sc
section: Payment Fails
---

<div class="sc-kicker">Failure Path</div>

# Failure: Payment Declined

<div class="sc-lead">Forward steps stop; completed effects are compensated in reverse.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="160" height="48" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="110" y="49" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">PENDING order</text>
    <ScArrow :x1="195" :y1="44" :x2="230" :y2="44" color="#5eead4" :width="2" />
    <rect x="235" y="20" width="160" height="48" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="315" y="49" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Reserve items</text>
    <ScArrow :x1="400" :y1="44" :x2="435" :y2="44" color="#5eead4" :width="2" />
    <rect x="440" y="20" width="200" height="48" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2.2" />
    <text x="540" y="49" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Payment fails</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="460" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Compensation (reverse order)</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="235" y="145" width="200" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="335" y="174" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Release reservation</text>
    <ScArrow :x1="230" :y1="169" :x2="195" :y2="169" color="#fb7185" :width="2" />
    <rect x="30" y="145" width="160" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="110" y="174" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Mark CANCELLED</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="500" y="145" width="380" height="80" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="690" y="178" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Business outcome</text>
    <text x="690" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no payment · inventory free · order cancelled</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید سفارش ⁨PENDING⁩ ساخته شده و موجودی ⁨reserve⁩ شده، ولی ⁨payment⁩ رد می‌شه. دیگه نمی‌تونیم ⁨transaction⁩ سراسری رو ⁨rollback⁩ کنیم، چون اون دو مرحله قبلاً محلی ⁨commit⁩ شدن. به‌جاش ⁨compensate⁩ می‌کنیم. ⁨reserve⁩ موجودی رو آزاد می‌کنیم، بعد سفارش رو ⁨CANCELLED⁩ می‌کنیم. معمولاً به‌ترتیب معکوس مرحله‌های موفق.

نتیجه‌ی کسب‌وکار روشن می‌شه. پولی گرفته نشده، موجودی دوباره در دسترسه، و سفارش صریحاً لغو شده. این همون سازگاری کسب‌وکار از طریق ⁨recovery⁩ ـه. نه اتمی بودن یه ⁨transaction⁩ واحد. حالا برای هر اثر کسب‌وکار باید ⁨compensation⁩ متناظرش رو از قبل طراحی کنیم.

</div>
-->

---
layout: default
class: sc
section: Compensations
---

<div class="sc-kicker">Design Rule</div>

# Design a Compensation for Every Business Effect

<div class="sc-lead">Forward action paired with its recovery action — designed up front.</div>

<div class="sc-grid-2 mt-3" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.9rem; display:flex; justify-content:space-between; align-items:center">
    <span style="color:#99f6e4; font-weight:700; font-size:0.95rem">Create order</span>
    <span style="color:#93a6bd">→</span>
    <span style="color:#fecaca; font-weight:700; font-size:0.95rem">Cancel order</span>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem 0.9rem; display:flex; justify-content:space-between; align-items:center">
    <span style="color:#99f6e4; font-weight:700; font-size:0.95rem">Reserve inventory</span>
    <span style="color:#93a6bd">→</span>
    <span style="color:#fecaca; font-weight:700; font-size:0.95rem">Release inventory</span>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem 0.9rem; display:flex; justify-content:space-between; align-items:center">
    <span style="color:#99f6e4; font-weight:700; font-size:0.95rem">Charge payment</span>
    <span style="color:#93a6bd">→</span>
    <span style="color:#fecaca; font-weight:700; font-size:0.95rem">Issue refund</span>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem 0.9rem; display:flex; justify-content:space-between; align-items:center">
    <span style="color:#99f6e4; font-weight:700; font-size:0.95rem">Schedule shipping</span>
    <span style="color:#93a6bd">→</span>
    <span style="color:#fecaca; font-weight:700; font-size:0.92rem">Cancel shipment, if not left</span>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; grid-column:1 / -1; padding:0.7rem 0.9rem; display:flex; justify-content:space-between; align-items:center">
    <span style="color:#99f6e4; font-weight:700; font-size:0.95rem">Send confirmation email</span>
    <span style="color:#93a6bd">→</span>
    <span style="color:#fecaca; font-weight:700; font-size:0.95rem">Send cancellation email</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از پیاده‌سازی باید برای هر اثر کسب‌وکار یه مسیر ⁨compensation⁩ داشته باشید. ساخت سفارش با لغو سفارش جفت می‌شه. ⁨reserve⁩ موجودی با آزاد کردن. ⁨charge⁩ با ⁨refund⁩. زمان‌بندی ارسال با لغو ارسال، اگه هنوز حرکت نکرده باشه. و ایمیل تأیید با ایمیل لغو.

⁨compensation⁩ به معنای کسب‌وکاری هر اقدام بستگی داره، نه فقط به ساختار جدول. بعضی ⁨compensation⁩ها مشروطن. مثل لغو ارسال فقط اگه هنوز خارج نشده. این جفت‌ها رو از قبل طراحی کنید. وقتی ⁨failure⁩ رخ داده، دیره که بفهمید اثر قبلی رو چطور ترمیم کنید.

</div>
-->

---
layout: default
class: sc
section: Not Rollback
---

<div class="sc-kicker">Important Distinction</div>

# Compensation Is Not Rollback

<div class="sc-lead">A compensation is a new operation after commit — it does not erase history.</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Rollback</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.45">Undo uncommitted changes</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">History of the change disappears with the aborted transaction</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.18s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Compensation</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.45">A new operation after commit</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">Restores business consistency; does not erase what happened</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="15" width="200" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Charge recorded</text>
    <ScArrow :x1="250" :y1="42" :x2="320" :y2="42" color="#fb7185" :width="2.2" />
    <rect x="325" y="15" width="200" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="425" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Refund issued</text>
    <ScArrow :x1="535" :y1="42" :x2="605" :y2="42" color="#f4c14a" :width="2.2" />
    <rect x="610" y="15" width="270" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="745" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Both remain in history</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Rollback⁩ تغییرهای هنوز ⁨commit⁩‌نشده رو خنثی می‌کنه. انگار اون تغییر تو ⁨transaction⁩ی که ⁨abort⁩ شده هیچ‌وقت ثبت نشده. ⁨Compensation⁩ بعد از ⁨commit⁩ اتفاق می‌افته و یه عملیات جدیده.

⁨refund⁩، ⁨charge⁩ اصلی رو از تاریخچه پاک نمی‌کنه. هر دو می‌مونن. ایمیلی که فرستاده شده رو نمی‌تونید نفرستاده حساب کنید. حداکثر ایمیل لغو می‌فرستید. ⁨compensation⁩ ممکنه وضعیت کسب‌وکار قابل‌قبولی بسازه، بدون اینکه چیزی که رخ داده رو پاک کنه. گاهی ⁨compensation⁩ ناقصه یا اصلاً ممکن نیست. و همون‌جا تصمیم کسب‌وکار لازم می‌شه.

</div>
-->

---
layout: default
class: sc
section: Business Decisions
---

<div class="sc-kicker">Business Reality</div>

# Compensation Requires Business Decisions

<div class="sc-lead">Not merely reversing SQL — choose the business state the workflow should reach.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="220" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="150" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Flight booked</text>
    <text x="150" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">committed locally</text>
    <ScArrow :x1="270" :y1="65" :x2="340" :y2="65" color="#5eead4" :width="2.2" />
    <rect x="345" y="30" width="230" height="70" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Hotel booking fails</text>
    <text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">decision required</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="420" :y1="105" :x2="250" :y2="160" color="#f4c14a" :width="2" />
    <ScArrow :x1="500" :y1="105" :x2="670" :y2="160" color="#f4c14a" :width="2" />
    <rect x="80" y="165" width="340" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="250" y="202" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Cancel flight + pay cancellation fee?</text>
    <rect x="500" y="165" width="340" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="670" y="202" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Ask customer to choose another hotel?</text>
  </g>
</svg>

<div class="sc-chip gold sc-in mt-2" style="--d:.34s">What business state should the workflow move to?</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید پرواز ⁨reserve⁩ شده و ⁨commit⁩ شده، ولی رزرو هتل ⁨fail⁩ می‌شه. ⁨compensation⁩ اینجا فقط حذف یه ردیف نیست. آیا پرواز رو لغو می‌کنید و هزینه‌ی کنسلی می‌دید؟ یا از مشتری می‌خواید هتل دیگه‌ای انتخاب کنه؟

جواب به الزامات کسب‌وکار، تجربه‌ی مشتری، و اثراتی که قبلاً رخ داده بستگی داره. ⁨Compensation⁩ تصمیم کسب‌وکاره. وضعیت هدفی که جریان باید بهش برسه، نه فقط معکوس کردن ⁨SQL⁩. حالا دو تا سبک هماهنگی رو می‌بینیم. ⁨choreography⁩ و ⁨orchestration⁩.

</div>
-->

---
layout: default
class: sc
section: Choreography
---

<div class="sc-kicker">Style 1</div>

# Choreography: Services React to Events

<div class="sc-lead">No central workflow controller — each service reacts and publishes the next event.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="100" width="300" height="55" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="460" y="133" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Event Bus</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScGlyph kind="app" :x="100" :y="50" :scale="0.42" label="Order" :labelSize="11" />
    <ScGlyph kind="app" :x="320" :y="50" :scale="0.42" label="Inventory" :labelSize="11" />
    <ScGlyph kind="app" :x="540" :y="50" :scale="0.42" label="Payment" :labelSize="11" />
    <ScGlyph kind="app" :x="760" :y="50" :scale="0.42" label="Shipping" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <line x1="100" y1="75" x2="360" y2="110" stroke="#5eead4" stroke-width="1.8" />
    <line x1="320" y1="75" x2="420" y2="100" stroke="#5eead4" stroke-width="1.8" />
    <line x1="540" y1="75" x2="500" y2="100" stroke="#5eead4" stroke-width="1.8" />
    <line x1="760" y1="75" x2="560" y2="110" stroke="#5eead4" stroke-width="1.8" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">OrderCreated → InventoryReserved → PaymentCompleted → ShippingScheduled</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">then Order confirmed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو ⁨choreography⁩ کنترل‌کننده‌ی مرکزی جریان نیست. سرویس ⁨Order⁩ رویداد ⁨OrderCreated⁩ رو منتشر می‌کنه. ⁨Inventory⁩ واکنش نشون می‌ده، ⁨reserve⁩ می‌کنه و ⁨InventoryReserved⁩ می‌فرسته. ⁨Payment⁩ بعد از اون ⁨charge⁩ می‌کنه و ⁨PaymentCompleted⁩ می‌فرسته. ⁨Shipping⁩ زمان‌بندی می‌کنه و ⁨ShippingScheduled⁩ می‌فرسته. و در نهایت سفارش تأیید می‌شه.

هر سرویس به ⁨event⁩ها واکنش نشون می‌ده و کار خودش رو انجام می‌ده. کل جریان تو یه جا نوشته نشده. تو واکنش‌های پخش‌شده بین سرویس‌ها زندگی می‌کنه. برای جریان‌های کوچک این مدل می‌تونه ساده باشه. ولی محدودیت‌هایی هم داره که اسلاید بعدی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Choreography Limits
---

<div class="sc-kicker">Style 1</div>

# Choreography: Strengths and Limits

<div class="sc-grid-2 mt-4" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Strengths</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      No separate coordinator<br>
      Loose coupling through events<br>
      Easy to add listeners
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Limits</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Workflow spread across services<br>
      Harder to trace failure paths<br>
      Circular dependencies can appear<br>
      Troubleshooting needs event tracing
    </div>
  </div>
</div>

<svg viewBox="0 0 920 90" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="15" width="380" height="55" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="230" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Small event workflow — easy to follow</text>
    <rect x="500" y="15" width="380" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="690" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Large event map — hard to reason about</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نقطه‌قوت‌های ⁨choreography⁩ روشنن. ⁨coordinator⁩ جدا ندارید، اتصال از طریق ⁨event⁩ها شل‌تره، و اضافه کردن شنونده‌ی جدید راحت‌تر به نظر می‌رسه. برای جریان چندگامی کوچک، این مدل می‌تونه قابل فهم بمونه.

ولی وقتی سرویس‌ها، مسیرهای ⁨event⁩، و شاخه‌های ⁨failure⁩ زیاد می‌شن، کل جریان تو سرویس‌ها پخش می‌شه. دنبال کردن مسیر ⁨failure⁩ سخت‌تر می‌شه، وابستگی‌های دایره‌ای ممکنه ظاهر بشن، و عیب‌یابی به ردیابی ⁨event⁩ها نیاز داره. برای همین برای جریان‌های طولانی‌تر اغلب می‌ریم سمت ⁨orchestration⁩.

</div>
-->

---
layout: default
class: sc
section: Orchestration
---

<div class="sc-kicker">Style 2</div>

# Orchestration: One Component Drives the Workflow

<div class="sc-lead">A central saga orchestrator sends commands and tracks progress.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="310" y="15" width="300" height="55" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Saga Orchestrator</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="380" y1="70" x2="140" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="430" y1="70" x2="340" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="490" y1="70" x2="580" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="540" y1="70" x2="780" y2="120" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="app" :x="140" :y="155" :scale="0.45" label="Inventory" :labelSize="11" />
    <ScGlyph kind="app" :x="340" :y="155" :scale="0.45" label="Payment" :labelSize="11" />
    <ScGlyph kind="app" :x="580" :y="155" :scale="0.45" label="Shipping" :labelSize="11" />
    <ScGlyph kind="app" :x="780" :y="155" :scale="0.45" label="Order" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <text x="460" y="235" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">ReserveInventory → ChargePayment → ScheduleShipping → ConfirmOrder</text>
    <text x="460" y="258" text-anchor="middle" fill="#fecaca" style="font-size:12px">On failure: ReleaseInventory → CancelOrder</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو ⁨orchestration⁩ یه مؤلفه‌ی مرکزی، ⁨Saga Orchestrator⁩، هم توالی عادی و هم مسیرهای ⁨compensation⁩ رو تعریف می‌کنه. فرمان‌هایی مثل ⁨ReserveInventory⁩، ⁨ChargePayment⁩، ⁨ScheduleShipping⁩ و ⁨ConfirmOrder⁩ می‌فرسته و نتیجه‌ها رو می‌گیره. سرویس‌های شرکت‌کننده عملیات محول‌شده رو اجرا می‌کنن. منطق کل جریان تو ⁨orchestrator⁩ می‌مونه.

اگه ⁨failure⁩ رخ بده، ⁨orchestrator⁩ جبران رو هدایت می‌کنه. مثلاً ⁨ReleaseInventory⁩ و بعد ⁨CancelOrder⁩. این تمرکز، نظارت و تغییر جریان رو ساده‌تر می‌کنه. ولی مسئولیت ⁨recovery⁩ خود ⁨orchestrator⁩ رو هم سنگین‌تر می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Orchestration Limits
---

<div class="sc-kicker">Style 2</div>

# Orchestration: Strengths and Limits

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Strengths</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Workflow and compensation paths in one place<br>
      Easier progress monitoring<br>
      Workflow changes are centralized
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Limits</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Orchestrator must recover<br>
      Risk of concentrating too much business logic
    </div>
  </div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="200" y="15" width="220" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="310" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Orchestrator</text>
    <text x="310" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">state · progress</text>
    <rect x="500" y="25" width="280" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="5 3" />
    <text x="640" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">If unavailable:</text>
    <text x="640" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">active sagas wait for recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Orchestration⁩ جریان و مسیرهای ⁨compensation⁩ رو یه‌جا جمع می‌کنه، پیشرفت رو راحت‌تر قابل مانیتور می‌کنه، و تغییر ⁨workflow⁩ رو متمرکز می‌کنه. برای جریان‌های پیچیده‌تر این روشنی ارزشمنده.

ولی ⁨orchestrator⁩ خودش باید قابل‌⁨recovery⁩ باشه. اگه ⁨available⁩ نباشه، ⁨saga⁩های فعال منتظر ⁨recovery⁩ش می‌مونن. همچنین خطر این هست که منطق کسب‌وکار بیش از حد تو ⁨orchestrator⁩ جمع بشه. نباید همه‌ی تصمیم‌های دامنه به اونجا مهاجرت کنن. سرویس‌ها همچنان مالک عملیات محلی خودشونن.

</div>
-->

---
layout: default
class: sc
section: Compare Styles
---

<div class="sc-kicker">Choosing a Style</div>

# Choreography vs. Orchestration

<table class="sc-table mt-3 sc-in" style="--d:.08s; font-size:1.02rem">
  <thead>
    <tr>
      <th style="width:24%">Aspect</th>
      <th style="width:38%">Choreography</th>
      <th style="width:38%">Orchestration</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Coordination</td>
      <td>Event reactions</td>
      <td style="color:#fde68a">Central commands</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Workflow location</td>
      <td>Spread across services</td>
      <td style="color:#fde68a">In one place</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Failure handling</td>
      <td>Service reactions</td>
      <td style="color:#fde68a">Orchestrator-driven retries &amp; compensation</td>
    </tr>
    <tr>
      <td style="color:#93a6bd; font-weight:700">Best fit</td>
      <td>Simple, few-step workflows</td>
      <td style="color:#fde68a">Longer, complex workflows</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

انتخاب بین ⁨choreography⁩ و ⁨orchestration⁩ یه قانون مطلق نیست. یه ⁨trade-off⁩ ـه. ⁨Choreography⁩ هماهنگی رو با واکنش به ⁨event⁩ها انجام می‌ده و جریان رو بین سرویس‌ها پخش می‌کنه. برای جریان‌های ساده‌ی چندگامی اغلب مناسب‌تره.

⁨Orchestration⁩ با فرمان‌های مرکزی کار می‌کنه، جریان رو یه‌جا نگه می‌داره، و ⁨retry⁩ و ⁨compensation⁩ رو هدایت می‌کنه. برای فرآیندهای طولانی‌تر با ⁨failure⁩های پیچیده‌تر معمولاً ⁨fit⁩ بهتری داره. حالا فارغ از سبک، به موضوع مشترک می‌رسیم. ⁨state⁩ ساگا باید پایدار و قابل‌⁨recovery⁩ باشه.

</div>
-->

---
layout: default
class: sc
section: Durable State
---

<div class="sc-kicker">Reliability</div>

# Track Saga State Durably

<div class="sc-lead">Persist current step, completed operations, and information needed to resume.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="130" height="45" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="85" y="68" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">PENDING</text>
    <ScArrow :x1="155" :y1="62" :x2="195" :y2="62" color="#5eead4" :width="2" />
    <rect x="200" y="40" width="170" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="285" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">INVENTORY_RESERVED</text>
    <ScArrow :x1="375" :y1="62" :x2="415" :y2="62" color="#5eead4" :width="2" />
    <rect x="420" y="40" width="180" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="510" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">PAYMENT_COMPLETED</text>
    <ScArrow :x1="605" :y1="62" :x2="645" :y2="62" color="#5eead4" :width="2" />
    <rect x="650" y="40" width="140" height="45" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="720" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">CONFIRMED</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="285" :y1="90" :x2="285" :y2="140" color="#fb7185" :width="2" />
    <rect x="180" y="150" width="150" height="45" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="255" y="178" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">COMPENSATING</text>
    <ScArrow :x1="335" :y1="172" :x2="405" :y2="172" color="#fb7185" :width="2" />
    <rect x="410" y="150" width="140" height="45" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="480" y="178" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">CANCELLED</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="620" y="140" width="270" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="755" y="170" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Durable storage</text>
    <text x="755" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:11px">step · completed ops · resume data</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨state⁩ ساگا باید پایدار ذخیره بشه. مرحله‌ی فعلی، عملیات‌های تکمیل‌شده، و اطلاعاتی که برای ازسرگیری لازمه. مسیر موفق ممکنه از ⁨PENDING⁩ به ⁨INVENTORY_RESERVED⁩، ⁨PAYMENT_COMPLETED⁩ و ⁨CONFIRMED⁩ بره. مسیر ⁨failure⁩ از ⁨COMPENSATING⁩ به ⁨CANCELLED⁩.

چرا پایدار؟ چون بعد از ⁨crash⁩ باید بدونیم چی قبلاً موفق شده و از کجا ادامه بدیم. بدون اینکه کار تکمیل‌شده رو بی‌دلیل تکرار کنیم. ⁨state⁩ تو حافظه کافی نیست. ⁨state machine⁩ باید از ذخیره‌ی ⁨durable⁩ قابل‌⁨recovery⁩ باشه.

</div>
-->

---
layout: default
class: sc
section: Crash Recovery
---

<div class="sc-kicker">Recovery</div>

# Recovery After an Orchestrator Crash

<div class="sc-lead">Command sent; response not received; orchestrator crashes — then resume from saved state.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="380" height="100" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="230" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Before crash</text>
    <text x="230" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ReserveInventory command sent</text>
    <text x="230" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">response not received</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="500" y="20" width="380" height="100" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="690" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">After restart</text>
    <text x="690" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Read saved saga state</text>
    <text x="690" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Determine completed work → resume safely</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="200" y="160" width="520" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="190" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Durable saga storage</text>
    <text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">knows whether inventory reservation already succeeded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨orchestrator⁩ فرمان ⁨ReserveInventory⁩ رو فرستاده، جواب رو نگرفته، و ⁨crash⁩ کرده. بعد از ⁨restart⁩، ⁨state⁩ ذخیره‌شده رو می‌خونه تا بفهمه چه کاری قبلاً تموم شده و از کجا امن ادامه بده.

بدون ⁨state⁩ پایدار، ⁨orchestrator⁩ نمی‌دونه ⁨reserve⁩ موجودی واقعاً موفق شده یا نه. و ممکنه دوباره بفرسته یا مسیر اشتباه بره. ⁨state machine⁩ بادوام همون چیزیه که ⁨recovery⁩ رو ممکن می‌کنه وقتی نتیجه‌ی عملیات ⁨remote⁩ نامشخصه. برای همین، فرمان‌ها باید ⁨idempotent⁩ باشن و برای نتیجه‌ی نامشخص باید وضعیت عملیات رو چک کنیم. موضوع اسلاید بعدی.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Reliability</div>

# Reliability: Idempotency, Timeouts, and Retries

<div class="sc-lead">Temporary failure · business failure · unknown outcome — different responses.</div>

<div class="sc-grid-2 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem 0.85rem">
    <div style="color:#99f6e4; font-weight:700; font-size:0.92rem">Idempotency</div>
    <div class="mt-1 muted" style="font-size:0.85rem; line-height:1.35">Repeated command does not repeat its effect</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.85rem">
    <div style="color:#99f6e4; font-weight:700; font-size:0.92rem">Timeouts</div>
    <div class="mt-1 muted" style="font-size:0.85rem; line-height:1.35">Choose an action; do not wait forever</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem 0.85rem">
    <div style="color:#fde68a; font-weight:700; font-size:0.92rem">Retry temporary failures</div>
    <div class="mt-1 muted" style="font-size:0.85rem; line-height:1.35">With backoff — not forever-blind waits</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.65rem 0.85rem">
    <div style="color:#fde68a; font-weight:700; font-size:0.92rem">Unknown outcome</div>
    <div class="mt-1 muted" style="font-size:0.85rem; line-height:1.35">Check operation status before deciding</div>
  </div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.28s">
    <rect x="30" y="20" width="270" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="165" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Temporary failure</text>
    <text x="165" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ retry with backoff</text>
    <rect x="325" y="20" width="270" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Business failure</text>
    <text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">declined card → compensate</text>
    <rect x="620" y="20" width="270" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="755" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Unknown outcome</text>
    <text x="755" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">check status, then decide</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه نوع ⁨failure⁩ رو جدا کنید. ⁨failure⁩ موقت، مثل خطای شبکه‌ی گذرا، با ⁨retry⁩ و ⁨backoff⁩ مدیریت می‌شه. ⁨failure⁩ کسب‌وکار، مثل کارت ردشده، باید ⁨compensate⁩ بشه، نه اینکه دوباره تلاش بشه. نتیجه‌ی نامشخص، مثلاً ⁨timeout⁩ بعد از ارسال فرمان: قبل از تصمیم، وضعیت عملیات رو چک کنید. شاید کار قبلاً موفق شده باشه.

⁨Idempotency⁩ یعنی تکرار همون فرمان اثر رو دوباره اعمال نکنه. معمولاً با شناسه‌ی فرمان و ذخیره‌ی نتیجه‌ی قبلی. ⁨Timeout⁩ یعنی برای همیشه منتظر نمون. یه اقدام انتخاب کنید. ⁨compensation⁩ها هم باید ⁨idempotent⁩ باشن و ممکنه خودشون به ⁨retry⁩ نیاز داشته باشن. حالا انتشار قابل‌اعتماد ⁨event⁩ رو با ⁨outbox⁩ می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Outbox
---

<div class="sc-kicker">Messaging</div>

# Reliable Event Publishing with the Outbox

<div class="sc-lead">Local database change + outgoing event saved in one local transaction.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="360" height="180" rx="16" fill="rgba(16,27,43,0.7)" stroke="#2a3f5c" />
    <text x="220" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Service database</text>
    <rect x="70" y="85" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Business data</text>
    <rect x="230" y="85" width="140" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="300" y="118" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Outbox event</text>
    <text x="220" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one local transaction</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="410" :y1="120" :x2="500" :y2="120" color="#f4c14a" :width="2.4" />
    <text x="455" y="105" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">deliver</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="510" y="55" width="180" height="130" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="600" y="105" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Delivery</text>
    <text x="600" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">process</text>
    <text x="600" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">publishes reliably</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="700" :y1="120" :x2="780" :y2="120" color="#5eead4" :width="2.4" />
    <ScGlyph kind="app" :x="840" :y="120" :scale="0.45" label="Next step" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مشکلی که ⁨outbox⁩ حل می‌کنه اینه. سرویس ممکنه تغییر ⁨database⁩ رو ⁨commit⁩ کنه و قبل از انتشار ⁨event⁩ کرش کنه. در نتیجه مرحله‌ی بعدی ⁨saga⁩ هیچ‌وقت شروع نمی‌شه.

راه‌حل: تغییر داده و ⁨event⁩ خروجی رو تو یه ⁨transaction⁩ محلی ذخیره کنید. یه فرآیند جدا ⁨event⁩ رو از جدول ⁨outbox⁩ می‌خونه و به‌صورت قابل‌اعتماد منتشر می‌کنه. اگه انتشار ⁨fail⁩ بشه، دوباره تلاش می‌کنه. چون ⁨event⁩ همراه داده پایدار شده، ⁨commit⁩ بدون ⁨message⁩ رخ نمی‌ده. این الگو برای ⁨choreography⁩ و برای هر جایی که گام بعدی به ⁨event⁩ وابسته‌ست حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Intermediate States
---

<div class="sc-kicker">Isolation</div>

# Intermediate States and Isolation

<div class="sc-lead">Sagas allow visible intermediate states; they do not provide full transaction isolation.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Last unit reserved</text>
    <text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">for customer A</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="250" :y1="65" :x2="310" :y2="65" color="#f4c14a" :width="2" />
    <rect x="315" y="30" width="250" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="440" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Customer B sees out of stock</text>
    <text x="440" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">temporary unavailability</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="575" :y1="65" :x2="635" :y2="65" color="#fb7185" :width="2" />
    <rect x="640" y="30" width="240" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="760" y="60" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Payment fails</text>
    <text x="760" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reservation released</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="200" y="150" width="520" height="60" rx="12" fill="rgba(148,163,184,0.1)" stroke="#94a3b8" />
    <text x="460" y="186" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="700">Eventual business consistency ≠ full transaction isolation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چون هر مرحله مستقل ⁨commit⁩ می‌شه، ⁨state⁩های میانی دیده می‌شن. مثال: آخرین واحد برای مشتری الف ⁨reserve⁩ می‌شه. مشتری ب موقتاً موجودی رو تمام‌شده می‌بینه. بعد ⁨payment⁩ الف ⁨fail⁩ می‌شه و ⁨reserve⁩ آزاد می‌شه. تو این فاصله، ب یه وضعیت موقت واقعی رو دیده.

⁨Saga isolation⁩ کامل یه ⁨transaction⁩ سنتی ⁨database⁩ رو فراهم نمی‌کنه. سازگاری کسب‌وکار نهایی‌ـه. آخرش نتیجه درست می‌شه، ولی وسط کار ممکنه وضعیت‌های جزئی دیده بشن. طراحی باید این رو بپذیره و اثرش رو کم کنه. نه اینکه وانمود کنه وجود نداره.

</div>
-->

---
layout: default
class: sc
section: Reduce Problems
---

<div class="sc-kicker">Mitigations</div>

# Reduce Problems from Intermediate States

<div class="sc-lead">Helpful practices — still not full transaction isolation.</div>

<div class="sc-grid-3 mt-4" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem 0.95rem">
    <div class="sc-chip teal" style="font-size:0.7rem; padding:0.05rem 0.45rem; margin-bottom:0.55rem">1</div>
    <div class="sc-card-title" style="font-size:1rem">Semantic lock</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; line-height:1.4">Keep order PENDING until completion</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 0.95rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.05rem 0.45rem; margin-bottom:0.55rem">2</div>
    <div class="sc-card-title" style="font-size:1rem">Careful step ordering</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; line-height:1.4">Do likely-to-fail work before expensive or hard-to-compensate actions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.85rem 0.95rem">
    <div class="sc-chip teal" style="font-size:0.7rem; padding:0.05rem 0.45rem; margin-bottom:0.55rem">3</div>
    <div class="sc-card-title" style="font-size:1rem">Re-read + versions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; line-height:1.4">Re-read current data; reject stale updates with version numbers</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا تکنیک کمک می‌کنه اثر ⁨state⁩های میانی کمتر بشه. ⁨semantic lock⁩: سفارش رو تا تکمیل تو ⁨PENDING⁩ نگه دارید تا بقیه‌ی عملیات روی یه سفارش نیمه‌کاره تصمیم اشتباه نگیرن. ترتیب مرحله‌ها: کارهایی که احتمال ⁨failure⁩ بالاتری دارن رو قبل از اقدام‌های گرون یا سخت‌جبران انجام بدید. و داده‌ی جاری رو دوباره بخونید. با شماره‌ی نسخه، ⁨update⁩ کهنه رو رد کنید.

اینا احتمال عمل نادرست روی وضعیت موقت یا کهنه رو کم می‌کنن. ولی صریح بگیم: ⁨isolation⁩ کامل ⁨transaction⁩ رو فراهم نمی‌کنن. فقط طراحی رو در برابر واقعیت ⁨commit⁩های مستقل مقاوم‌تر می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Failure Scenarios
---

<div class="sc-kicker">Design for Failure</div>

# Failure Scenarios to Design For

<div class="sc-grid-2 mt-3" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 0.9rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.85rem; margin-bottom:0.35rem">1 · Lost response</div>
    <div class="muted" style="font-size:0.9rem; line-height:1.4">Step succeeds; response is lost → retry idempotently</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem 0.9rem">
    <div style="color:#fecaca; font-weight:800; font-size:0.85rem; margin-bottom:0.35rem">2 · Failed compensation</div>
    <div class="muted" style="font-size:0.9rem; line-height:1.4">Compensation fails → retry with backoff; record and alert</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.9rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.85rem; margin-bottom:0.35rem">3 · Duplicate event</div>
    <div class="muted" style="font-size:0.9rem; line-height:1.4">Duplicate event → detect and avoid repeating the effect</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 0.9rem">
    <div style="color:#fecaca; font-weight:800; font-size:0.85rem; margin-bottom:0.35rem">4 · Irreversible operation</div>
    <div class="muted" style="font-size:0.9rem; line-height:1.4">Operation is irreversible → use an appropriate later business process</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار تا سناریو رو از قبل طراحی کنید. اول: مرحله موفق می‌شه ولی ⁨response⁩ گم می‌شه. مثلاً نتیجه‌ی ⁨payment⁩. با ⁨retry idempotent⁩ همون نتیجه رو امن بازپخش کنید، نه ⁨charge⁩ دوباره. دوم: ⁨compensation fail⁩ می‌شه. مثل ⁨refund⁩ ناموفق. با ⁨backoff⁩ دوباره تلاش کنید، ثبت کنید و ⁨alert⁩ بدید. ⁨saga⁩ نباید بی‌صدا غیب بشه و گاهی رسیدگی دستی لازمه.

سوم: ⁨event⁩ تکراری. مثل دو بار ⁨InventoryReserved⁩. باید تکرار رو تشخیص بدید و اثر رو دوباره اعمال نکنید. چهارم: عملیات برگشت‌ناپذیر. مثلاً بعد از تحویل محموله به ارسال، لغو ممکن نیست. اون‌وقت فرآیند کسب‌وکار بعدی مناسب لازمه، نه ⁨compensation⁩ ساده. اسلاید بعدی همین نقطه‌ی برگشت‌ناپذیری رو با مفهوم ⁨pivot⁩ روشن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Pivot
---

<div class="sc-kicker">Point of No Easy Undo</div>

# The Pivot: When the Saga Must Move Forward

<div class="sc-lead">Hand over to shipping marks the pivot in this order workflow.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="120" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="80" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Create order</text>
    <ScArrow :x1="145" :y1="65" :x2="175" :y2="65" color="#5eead4" :width="2" />
    <rect x="180" y="40" width="130" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="245" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Reserve inv.</text>
    <ScArrow :x1="315" :y1="65" :x2="345" :y2="65" color="#5eead4" :width="2" />
    <rect x="350" y="40" width="130" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="415" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Charge pay.</text>
    <ScArrow :x1="485" :y1="65" :x2="515" :y2="65" color="#5eead4" :width="2" />
    <rect x="520" y="30" width="170" height="70" rx="12" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="605" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Hand over to shipping</text>
    <text x="605" y="80" text-anchor="middle" fill="#f4c14a" style="font-size:11px" font-weight="800">PIVOT</text>
    <ScArrow :x1="695" :y1="65" :x2="725" :y2="65" color="#34d399" :width="2" />
    <rect x="730" y="40" width="150" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="805" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Confirm order</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="40" y="150" width="400" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Before pivot</text>
    <text x="240" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">compensation may be possible</text>
    <rect x="480" y="150" width="400" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="175" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">After pivot</text>
    <text x="680" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">move forward with retries and recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو این مثال سفارش، تحویل به ارسال نقطه‌ی ⁨pivot⁩ ـه. قبل از ⁨pivot⁩، ⁨compensation⁩ مرحله‌های قبلی ممکنه هنوز ممکن باشه. لغو، آزاد کردن موجودی، ⁨refund⁩. بعد از تحویل به ارسال، ⁨saga⁩ طوری طراحی می‌شه که به جلو بره. با ⁨retry⁩ و ⁨recovery⁩ به سمت تأیید سفارش، نه اینکه کار قبلی رو خنثی کنه.

⁨pivot⁩ رو از همین مثال بفهمید و فراتر از اون تعمیم کلی ندید. معناش اینه که بعد از یه نقطه‌ی کسب‌وکار مشخص، سیاست جریان عوض می‌شه. از ⁨compensation⁩ به عقب، به پیشروی به جلو. حالا جمع می‌کنیم ⁨Saga⁩ کجا مفیده و کجا نه.

</div>
-->

---
layout: default
class: sc
section: When to Use
---

<div class="sc-kicker">Fit</div>

# When to Use Sagas — and When Not To

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Useful when</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Several services and databases<br>
      Long-running workflow<br>
      External systems<br>
      Event-driven architecture
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Costs to accept</div>
    <div class="mt-3 muted" style="font-size:0.95rem; line-height:1.55">
      Design compensation<br>
      Idempotent retries<br>
      Tolerate temporary inconsistency<br>
      Test failure paths
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.75rem 1rem; border-color:rgba(244,193,74,0.45)">
  <div style="color:#fde68a; font-weight:700; font-size:1rem">If one database can own the changes, a local transaction is usually simpler.</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Saga⁩ وقتی مفیده که چند سرویس و ⁨database⁩ درگیرن، جریان طولانیه، سیستم‌های بیرونی هستن، یا معماری ⁨event-driven⁩ دارید و یه ⁨transaction⁩ محلی عملاً ممکن نیست. هزینه‌هایی که باید بپذیرید: طراحی ⁨compensation⁩، ⁨retry⁩های ⁨idempotent⁩، تحمل ⁨inconsistency⁩ موقت، و تست مسیرهای ⁨failure⁩.

اگه همون تغییرها رو یه ⁨database⁩ بتونه مالک بشه، ⁨transaction⁩ محلی معمولاً ساده‌تره. ⁨Saga⁩ جایگزین خودکار هر هماهنگی نیست و معادل ⁨atomic commit⁩ توزیع‌شده هم نیست. ابزاریه برای وقتی مرزهای سرویس، ⁨transaction⁩ واحد رو غیرعملی می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Before Launch</div>

# Before You Ship a Saga

<div class="sc-grid-2 mt-3" style="gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Named, persisted saga states</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Compensations designed up front</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Idempotent commands, events, compensations</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Durable state and recovery</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Timeouts and retry policies with backoff</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#99f6e4; font-weight:700">Outbox for reliable event publication</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#fecaca; font-weight:700">Alert on unresolved failures</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem 0.8rem">
    <div style="font-size:0.88rem; color:#fde68a; font-weight:700">Monitor completion, failure, compensation, stuck sagas, oldest running age</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از انتشار، این ⁨checklist⁩ رو جدی بگیرید. ⁨state⁩های نام‌دار و پایدار. ⁨compensation⁩های ازپیش‌طراحی‌شده. فرمان‌ها، ⁨event⁩ها و ⁨compensation⁩های ⁨idempotent⁩. ⁨state⁩ بادوام و ⁨recovery⁩. ⁨timeout⁩ و سیاست ⁨retry⁩ با ⁨backoff⁩. ⁨outbox⁩ برای انتشار قابل‌اعتماد. و ⁨alert⁩ روی ⁨failure⁩های حل‌نشده.

مانیتور کنید: نرخ تکمیل، ⁨failure⁩، ⁨compensation⁩، ⁨saga⁩های گیرکرده، و سن قدیمی‌ترین ⁨saga⁩ در حال اجرا. هدف اینه که ⁨failure⁩ بی‌صدا غیب نشه. اگه ⁨compensation⁩ گیر کرد یا جریان خیلی طولانی شد، باید دیده بشه و رسیدگی بشه. نه اینکه سیستم وانمود کنه همه‌چیز تموم شده.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Consistency Through Business Recovery

<div class="sc-chips mt-2 sc-in" style="--d:.08s">
  <div class="sc-chip teal">Local transactions</div>
  <div class="sc-chip gold">Compensating actions</div>
  <div class="sc-chip teal">Choreography or orchestration</div>
  <div class="sc-chip gold">Durable state</div>
  <div class="sc-chip teal">Idempotent retries</div>
  <div class="sc-chip bad">Visible intermediate states</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="20" width="160" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Local commits</text>
    <ScArrow :x1="210" :y1="47" :x2="255" :y2="47" color="#5eead4" :width="2" />
    <rect x="260" y="20" width="160" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="340" y="53" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Detect failure</text>
    <ScArrow :x1="430" :y1="47" :x2="475" :y2="47" color="#fb7185" :width="2" />
    <rect x="480" y="20" width="180" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="570" y="53" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Compensate / retry</text>
    <ScArrow :x1="670" :y1="47" :x2="715" :y2="47" color="#34d399" :width="2" />
    <rect x="720" y="20" width="160" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="800" y="53" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Business outcome</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="100" width="680" height="40" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="126" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">If payment succeeds but the response is lost, what state must the saga recover?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درس اصلی جلسه اینه. ⁨Saga⁩ کارهایی رو که مستقل ⁨commit⁩ شدن از طریق اقدام‌های ⁨recovery⁩ کسب‌وکار هماهنگ می‌کنه. ⁨transaction⁩ باز روی چند سرویس نگه نمی‌داره، ولی به طراحی دقیق ⁨state⁩، ⁨retry⁩، ⁨messaging⁩، ⁨compensation⁩، و ⁨state⁩های میانی نیاز داره.

جمع‌بندی کوتاه: ⁨transaction⁩های محلی، اقدام‌های جبرانی، ⁨choreography⁩ یا ⁨orchestration⁩، ⁨state⁩ بادوام، ⁨retry⁩های ⁨idempotent⁩، و پذیرش ⁨state⁩های میانی قابل‌مشاهده. سؤال پایانی رو برای خودتون نگه دارید. اگه ⁨payment⁩ موفق بشه ولی ⁨response⁩ گم بشه، ⁨saga⁩ باید به کدوم ⁨state⁩ برگرده، و چطور بدون ⁨charge⁩ دوباره به نتیجه‌ی درست برسه؟

مرسی که تا آخر موندید. جلسه‌های بعدی، جزئیات بیشتری از الگوهای هماهنگی ⁨distributed⁩ رو ادامه می‌دیم.

</div>
-->
