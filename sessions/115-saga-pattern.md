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

سلام و خوش آمدید به جلسه‌ی صد و پانزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨The Saga Pattern⁩ است: هماهنگ کردن یک جریان کسب‌وکار بین چند سرویس که هر کدام پایگاه داده‌ی جداگانه‌ای دارند.

تصور کنید سفارش فروشگاهی: باید سفارش ساخته شود، موجودی رزرو شود، پرداخت گرفته شود، و ارسال برنامه‌ریزی شود. از دید کاربر یک اقدام است؛ از دید سیستم چند سرویس مستقل با ⁨commit⁩های محلی جدا. سؤال این است: اگر یکی از مراحل شکست بخورد، چطور نتیجه‌ی کسب‌وکار را دوباره سازگار کنیم—بدون اینکه یک تراکنش واحد روی همه‌ی پایگاه‌ها باز بماند؟

در حدود دوازده تا پانزده دقیقه‌ی آینده تعریف ⁨Saga⁩، تفاوتش با ⁨2PC⁩، مسیر موفق و جبران شکست، ⁨choreography⁩ و ⁨orchestration⁩، وضعیت پایدار، ⁨idempotency⁩، ⁨outbox⁩، وضعیت‌های میانی، و چک‌لیست پیاده‌سازی را می‌بینیم. بیایید از همان سؤال شروع کنیم: چرا یک تراکنش توزیع‌شده‌ی واحد معمولاً کافی نیست؟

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

چرا یک تراکنش پایگاه‌داده‌ی واحد روی این سرویس‌ها کار نمی‌کند؟ چون هر سرویس مالک پایگاه خودش است. ⁨2PC⁩ تلاش می‌کند یک تصمیم سراسری بسازد: شرکت‌کنندگان آماده‌سازی می‌کنند و منتظر تصمیم نهایی می‌مانند. در این فاصله قفل‌ها نگه داشته می‌شوند و اگر هماهنگ‌کننده یا شبکه مشکل داشته باشد، ممکن است همه مسدود بمانند.

علاوه بر این، بسیاری از ⁨API⁩های خارجی اصلاً ⁨prepare/commit⁩ دوفازی را پشتیبانی نمی‌کنند—مثلاً درگاه پرداخت یا سرویس ارسال. پس برای جریان‌هایی با رقابت قفل، در دسترس‌نبودن موقت، یا تأمین‌کننده‌ی بیرونی، ⁨2PC⁩ اغلب fit ضعیفی است.

⁨Saga⁩ مسیر دیگری می‌گیرد: هر سرویس تراکنش محلی خودش را ⁨commit⁩ می‌کند، و اگر مرحله‌ی بعدی شکست بخورد، با اقدام‌های کسب‌وکار جبرانی اثر مراحل قبلی را ترمیم می‌کنیم—نه با یک ⁨rollback⁩ سراسری.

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

⁨Saga⁩ یک دنباله از تراکنش‌های محلی است. هر مرحله توسط سرویس خودش به‌طور مستقل ⁨commit⁩ می‌شود. وقتی یک مرحله موفق می‌شود، اثرش دیگر «باز» نیست—در پایگاه همان سرویس ثبت شده است. ⁨Saga⁩ جلو می‌رود تا یا تمام شود، یا اگر مرحله‌ای شکست بخورد، اثر کسب‌وکار مراحل تکمیل‌شده را با اقدام‌های جبرانی—معمولاً به‌ترتیب معکوس—ترمیم کند.

پس تعریف را دقیق نگه دارید: ⁨Saga⁩ اتمی بودن یک تراکنش پایگاه داده روی چند سرویس نیست. یک جریان کسب‌وکار است که با ⁨commit⁩های مستقل و بازیابی کسب‌وکار کار می‌کند. حالا این را کنار ⁨2PC⁩ بگذاریم تا تفاوت‌ها روشن شود.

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

در ⁨2PC⁩ هدف ⁨atomic commit⁩ است: یا همه با هم کامیت می‌کنند یا هیچ‌کدام. قفل‌ها تا تصمیم سراسری نگه داشته می‌شوند و در شکست هماهنگ‌کننده ممکن است شرکت‌کنندگان مسدود بمانند.

در ⁨Saga⁩ سازگاری کسب‌وکار به‌صورت تدریجی و نهایی به‌دست می‌آید. هر مرحله قفل محلی‌اش را بعد از ⁨commit⁩ آزاد می‌کند و بازیابی می‌تواند در پس‌زمینه با ⁨retry⁩ و جبران پیش برود. این یعنی اتمی بودن یا ایزولاسیون یک تراکنش پایگاه داده را ادعا نمی‌کنیم—عمداً مدل دیگری انتخاب کرده‌ایم. در اسلاید بعد سه جنبه‌ی دیگر را می‌بینیم.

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

⁨2PC⁩ سعی می‌کند نتایج جزئی دیده نشوند؛ ⁨Saga⁩ وضعیت‌های میانی را می‌پذیرد—مثلاً سفارش ⁨PENDING⁩ یا موجودی رزروشده قبل از پرداخت. برای سیستم‌های بیرونی که ⁨prepare/commit⁩ ندارند، مسیر «اقدام به‌علاوه‌ی جبران» اغلب واقعی‌تر است.

پس fit را این‌طور جمع کنید: ⁨2PC⁩ برای منابع تراکنشی کنترل‌شده؛ ⁨Saga⁩ برای جریان‌های طولانی بین سرویس‌ها. ⁨Saga⁩ جایگزین همه‌جانبه برای ⁨2PC⁩ یا معادل کامیت اتمی توزیع‌شده نیست—مدل سازگاری و بازیابی متفاوتی است. حالا مسیر موفق سفارش را گام‌به‌گام می‌بینیم.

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

مسیر موفق این‌طور پیش می‌رود: سرویس ⁨Order⁩ سفارش را در وضعیت ⁨PENDING⁩ می‌سازد و محلی ⁨commit⁩ می‌کند. بعد ⁨Inventory⁩ اقلام را رزرو می‌کند و ⁨commit⁩ می‌کند. ⁨Payment⁩ مشتری را شارژ می‌کند و ⁨commit⁩ می‌کند. ⁨Shipping⁩ ارسال را زمان‌بندی می‌کند و ⁨commit⁩ می‌کند. در پایان سفارش ⁨CONFIRMED⁩ می‌شود.

نکته‌ی حیاتی: هیچ سرویسی تراکنشش را باز نگه نمی‌دارد تا بقیه تمام شوند. هر مرحله در پایگاه متعلق به همان سرویس بسته می‌شود، بعد مرحله‌ی بعد شروع می‌شود. این همان مدلی است که ⁨Saga⁩ می‌سازد—و همان‌جایی که اگر پرداخت شکست بخورد، باید جبران طراحی کرده باشیم.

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

فرض کنید سفارش ⁨PENDING⁩ ساخته شده و موجودی رزرو شده، ولی پرداخت رد می‌شود. دیگر نمی‌توانیم «تراکنش سراسری را ⁨rollback⁩ کنیم» چون آن دو مرحله قبلاً محلی ⁨commit⁩ شده‌اند. به‌جایش جبران می‌کنیم: رزرو موجودی را آزاد می‌کنیم، بعد سفارش را ⁨CANCELLED⁩ می‌کنیم—معمولاً به‌ترتیب معکوس مراحل موفق.

نتیجه‌ی کسب‌وکار روشن می‌شود: پولی گرفته نشده، موجودی دوباره در دسترس است، و سفارش صریحاً لغو شده. این همان «سازگاری کسب‌وکار از طریق بازیابی» است—نه اتمی بودن یک تراکنش واحد. حالا برای هر اثر کسب‌وکار باید جبران متناظرش را از قبل طراحی کنیم.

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

قبل از پیاده‌سازی باید برای هر اثر کسب‌وکار یک مسیر جبران داشته باشید. ساخت سفارش با لغو سفارش جفت می‌شود؛ رزرو موجودی با آزاد کردن؛ شارژ با بازپرداخت؛ زمان‌بندی ارسال با لغو ارسال—اگر هنوز حرکت نکرده باشد؛ و ایمیل تأیید با ایمیل لغو.

جبران به معنای کسب‌وکاری هر اقدام بستگی دارد، نه فقط به ساختار جدول. بعضی جبران‌ها مشروط‌اند—مثل لغو ارسال فقط اگر هنوز خارج نشده. این جفت‌ها را از قبل طراحی کنید؛ وقتی شکست رخ داده، دیر است که بفهمید اثر قبلی را چطور ترمیم کنید.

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

⁨Rollback⁩ تغییرات هنوز ⁨commit⁩نشده را خنثی می‌کند؛ انگار آن تغییر در تراکنش abort‌شده هرگز ثبت نشده. ⁨Compensation⁩ بعد از ⁨commit⁩ اتفاق می‌افتد و یک عملیات جدید است.

بازپرداخت، شارژ اصلی را از تاریخچه پاک نمی‌کند—هر دو می‌مانند. ایمیلی که فرستاده شده را نمی‌توان «نفرستاد»؛ حداکثر ایمیل لغو می‌فرستید. جبران ممکن است وضعیت کسب‌وکار قابل‌قبولی بسازد، بدون اینکه آنچه رخ داده را پاک کند. گاهی جبران ناقص است یا اصلاً ممکن نیست—و همان‌جا تصمیم کسب‌وکار لازم می‌شود.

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

فرض کنید پرواز رزرو شده و ⁨commit⁩ شده، ولی رزرو هتل شکست می‌خورد. جبران اینجا فقط «حذف یک ردیف» نیست. آیا پرواز را لغو می‌کنید و هزینه‌ی کنسلی می‌پردازید؟ یا از مشتری می‌خواهید هتل دیگری انتخاب کند؟

پاسخ به الزامات کسب‌وکار، تجربه‌ی مشتری، و اثراتی که قبلاً رخ داده بستگی دارد. ⁨Compensation⁩ تصمیم کسب‌وکار است: وضعیت هدفی که جریان باید به آن برسد، نه فقط معکوس کردن ⁨SQL⁩. حالا دو سبک هماهنگی را می‌بینیم: ⁨choreography⁩ و ⁨orchestration⁩.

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

در ⁨choreography⁩ کنترل‌کننده‌ی مرکزی جریان وجود ندارد. سرویس ⁨Order⁩ رویداد ⁨OrderCreated⁩ را منتشر می‌کند؛ ⁨Inventory⁩ واکنش نشان می‌دهد، رزرو می‌کند و ⁨InventoryReserved⁩ می‌فرستد؛ ⁨Payment⁩ بعد از آن شارژ می‌کند و ⁨PaymentCompleted⁩ می‌فرستد؛ ⁨Shipping⁩ زمان‌بندی می‌کند و ⁨ShippingScheduled⁩ می‌فرستد؛ و در نهایت سفارش تأیید می‌شود.

هر سرویس به رویدادها واکنش نشان می‌دهد و عمل خودش را انجام می‌دهد. کل جریان در یک جا نوشته نشده—در واکنش‌های پخش‌شده بین سرویس‌ها زندگی می‌کند. برای جریان‌های کوچک این مدل می‌تواند ساده باشد؛ ولی محدودیت‌هایی هم دارد که در اسلاید بعد می‌بینیم.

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

نقاط قوت ⁨choreography⁩ روشن است: هماهنگ‌کننده‌ی جدا ندارید، اتصال از طریق رویدادها شل‌تر است، و افزودن شنونده‌ی جدید آسان‌تر به نظر می‌رسد. برای جریان چندگامی کوچک، این مدل می‌تواند شفاف بماند.

اما وقتی سرویس‌ها، مسیرهای رویداد، و شاخه‌های شکست زیاد می‌شوند، کل جریان در سرویس‌ها پخش می‌شود. دنبال کردن مسیر شکست سخت‌تر می‌شود، وابستگی‌های دایره‌ای ممکن است ظاهر شوند، و عیب‌یابی به ردیابی رویدادها نیاز دارد. به‌همین دلیل برای جریان‌های طولانی‌تر اغلب به سمت ⁨orchestration⁩ می‌رویم.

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

در ⁨orchestration⁩ یک مؤلفه‌ی مرکزی—⁨Saga Orchestrator⁩—هم توالی عادی و هم مسیرهای جبران را تعریف می‌کند. فرمان‌هایی مثل ⁨ReserveInventory⁩، ⁨ChargePayment⁩، ⁨ScheduleShipping⁩ و ⁨ConfirmOrder⁩ می‌فرستد و نتایج را دریافت می‌کند. سرویس‌های شرکت‌کننده عملیات محول‌شده را اجرا می‌کنند؛ منطق کل جریان در ارکستراتور می‌ماند.

اگر شکست رخ دهد، ارکستراتور جبران را هدایت می‌کند—مثلاً ⁨ReleaseInventory⁩ و بعد ⁨CancelOrder⁩. این تمرکز، نظارت و تغییر جریان را ساده‌تر می‌کند؛ ولی مسئولیت بازیابی خود ارکستراتور را هم سنگین‌تر می‌کند.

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

⁨Orchestration⁩ جریان و مسیرهای جبران را یک‌جا جمع می‌کند، پیشرفت را راحت‌تر قابل‌مانیتور می‌کند، و تغییر workflow را متمرکز می‌کند. برای جریان‌های پیچیده‌تر این شفافیت ارزشمند است.

اما ارکستراتور خودش باید قابل‌بازیابی باشد. اگر در دسترس نباشد، ⁨saga⁩های فعال منتظر بازیابی‌اش می‌مانند. همچنین خطر تمرکز بیش از حد منطق کسب‌وکار در ارکستراتور وجود دارد—نباید همه‌ی تصمیم‌های دامنه به آنجا مهاجرت کنند. سرویس‌ها همچنان مالک عملیات محلی خودشان هستند.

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

انتخاب بین ⁨choreography⁩ و ⁨orchestration⁩ یک قانون مطلق نیست—یک مبادله است. ⁨Choreography⁩ هماهنگی را با واکنش به رویدادها انجام می‌دهد و جریان را بین سرویس‌ها پخش می‌کند؛ برای جریان‌های ساده‌ی چندگامی اغلب مناسب‌تر است.

⁨Orchestration⁩ با فرمان‌های مرکزی کار می‌کند، جریان را یک‌جا نگه می‌دارد، و ⁨retry⁩ و جبران را هدایت می‌کند؛ برای فرآیندهای طولانی‌تر با شکست‌های پیچیده‌تر معمولاً fit بهتری دارد. حالا فارغ از سبک، به موضوع مشترک می‌رسیم: وضعیت ⁨saga⁩ باید پایدار و قابل‌بازیابی باشد.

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

وضعیت ⁨saga⁩ باید پایدار ذخیره شود: مرحله‌ی فعلی، عملیات‌های تکمیل‌شده، و اطلاعاتی که برای ازسرگیری لازم است. مسیر موفق ممکن است از ⁨PENDING⁩ به ⁨INVENTORY_RESERVED⁩، ⁨PAYMENT_COMPLETED⁩ و ⁨CONFIRMED⁩ برود؛ مسیر شکست از ⁨COMPENSATING⁩ به ⁨CANCELLED⁩.

چرا پایدار؟ چون بعد از کرش باید بدانیم چه چیزی قبلاً موفق شده و از کجا ادامه دهیم—بدون اینکه کار تکمیل‌شده را بی‌دلیل تکرار کنیم. وضعیت در حافظه کافی نیست؛ ماشین وضعیت باید از ذخیره‌ی بادوام قابل‌بازیابی باشد.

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

فرض کنید ارکستراتور فرمان ⁨ReserveInventory⁩ را فرستاده، پاسخ را نگرفته، و کرش کرده. بعد از ری‌استارت، وضعیت ذخیره‌شده را می‌خواند تا بفهمد چه کاری قبلاً تمام شده و از کجا امن ادامه دهد.

بدون وضعیت پایدار، ارکستراتور نمی‌داند رزرو موجودی واقعاً موفق شده یا نه—و ممکن است دوباره بفرستد یا مسیر اشتباه برود. ماشین وضعیت بادوام همان چیزی است که بازیابی را ممکن می‌کند وقتی نتیجه‌ی عملیات راه دور نامشخص است. برای همین، فرمان‌ها باید ⁨idempotent⁩ باشند و برای نتیجه‌ی نامشخص باید وضعیت عملیات را چک کنیم—موضوع اسلاید بعد.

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

سه نوع شکست را جدا کنید. شکست موقت—مثل خطای شبکه گذرا—با ⁨retry⁩ و ⁨backoff⁩ مدیریت می‌شود. شکست کسب‌وکار—مثل کارت ردشده—باید جبران شود، نه دوباره تلاش شود. نتیجه‌ی نامشخص—مثلاً ⁨timeout⁩ بعد از ارسال فرمان—قبل از تصمیم، وضعیت عملیات را چک کنید؛ شاید کار قبلاً موفق شده باشد.

⁨Idempotency⁩ یعنی تکرار همان فرمان اثر را دوباره اعمال نکند—معمولاً با شناسه‌ی فرمان و ذخیره‌ی نتیجه‌ی قبلی. ⁨Timeout⁩ یعنی برای همیشه منتظر نمانید؛ یک اقدام انتخاب کنید. جبران‌ها هم باید ⁨idempotent⁩ باشند و ممکن است خودشان به ⁨retry⁩ نیاز داشته باشند. حالا انتشار قابل‌اعتماد رویداد را با ⁨outbox⁩ می‌بینیم.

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

مشکلی که ⁨outbox⁩ حل می‌کند این است: سرویس ممکن است تغییر پایگاه داده را ⁨commit⁩ کند و قبل از انتشار رویداد کرش کند—در نتیجه مرحله‌ی بعدی ⁨saga⁩ هرگز شروع نمی‌شود.

راه‌حل: تغییر داده و رویداد خروجی را در یک تراکنش محلی ذخیره کنید. یک فرآیند جدا رویداد را از جدول ⁨outbox⁩ می‌خواند و به‌صورت قابل‌اعتماد منتشر می‌کند. اگر انتشار شکست بخورد، دوباره تلاش می‌کند؛ چون رویداد همراه داده پایدار شده، «کامیت بدون پیام» رخ نمی‌دهد. این الگو برای ⁨choreography⁩ و برای هر جایی که گام بعدی به رویداد وابسته است حیاتی است.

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

چون هر مرحله مستقلاً ⁨commit⁩ می‌شود، وضعیت‌های میانی دیده می‌شوند. مثال: آخرین واحد برای مشتری الف رزرو می‌شود؛ مشتری ب موقتاً موجودی را تمام‌شده می‌بیند؛ بعد پرداخت الف شکست می‌خورد و رزرو آزاد می‌شود. در این فاصله، ب یک وضعیت موقت واقعی را دیده است.

⁨Saga⁩ ایزولاسیون کامل یک تراکنش سنتی پایگاه داده را فراهم نمی‌کند. سازگاری کسب‌وکار نهایی است: در پایان نتیجه درست می‌شود، ولی در میانه ممکن است وضعیت‌های جزئی مشاهده شوند. طراحی باید این را بپذیرد و اثرش را کم کند—نه اینکه وانمود کند وجود ندارد.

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

سه تکنیک کمک می‌کند اثر وضعیت‌های میانی کمتر شود. ⁨Semantic lock⁩: سفارش را تا تکمیل در ⁨PENDING⁩ نگه دارید تا بقیه‌ی عملیات روی یک سفارش «نیمه‌کاره» تصمیم اشتباه نگیرند. ترتیب مراحل: کارهایی که احتمال شکست بالاتری دارند را قبل از اقدام‌های گران یا سخت‌جبران انجام دهید. و داده‌ی جاری را دوباره بخوانید؛ با شماره‌ی نسخه، به‌روزرسانی کهنه را رد کنید.

این‌ها احتمال عمل نادرست روی وضعیت موقت یا کهنه را کم می‌کنند. ولی صریح بگوییم: ایزولاسیون کامل تراکنش را فراهم نمی‌کنند. فقط طراحی را در برابر واقعیت ⁨commit⁩های مستقل مقاوم‌تر می‌کنند.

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

چهار سناریو را از قبل طراحی کنید. اول: مرحله موفق می‌شود ولی پاسخ گم می‌شود—مثلاً نتیجه‌ی پرداخت. با ⁨retry⁩ ⁨idempotent⁩ همان نتیجه را امن بازپخش کنید، نه شارژ دوباره. دوم: جبران شکست می‌خورد—مثل بازپرداخت ناموفق. با ⁨backoff⁩ دوباره تلاش کنید، ثبت و ⁨alert⁩ کنید؛ ⁨saga⁩ نباید بی‌صدا ناپدید شود و گاهی رسیدگی دستی لازم است.

سوم: رویداد تکراری—مثل دو بار ⁨InventoryReserved⁩. باید تکرار را تشخیص دهید و اثر را دوباره اعمال نکنید. چهارم: عملیات برگشت‌ناپذیر—مثلاً بعد از تحویل محموله به ارسال، لغو ممکن نیست. آن‌وقت فرآیند کسب‌وکار بعدی مناسب لازم است، نه جبران ساده. اسلاید بعد همین نقطه‌ی برگشت‌ناپذیری را با مفهوم ⁨pivot⁩ روشن می‌کند.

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

در این مثال سفارش، «تحویل به ارسال» نقطه‌ی ⁨pivot⁩ است. قبل از ⁨pivot⁩، جبران مراحل قبلی ممکن است هنوز ممکن باشد—لغو، آزاد کردن موجودی، بازپرداخت. بعد از تحویل به ارسال، ⁨saga⁩ طوری طراحی می‌شود که به جلو برود: با ⁨retry⁩ و بازیابی به سمت تأیید سفارش، نه اینکه کار قبلی را خنثی کند.

⁨Pivot⁩ را از همین مثال بفهمید و فراتر از آن تعمیم کلی ندهید. معنایش این است که بعد از یک نقطه‌ی کسب‌وکار مشخص، سیاست جریان عوض می‌شود: از «جبران به عقب» به «پیشروی به جلو». حالا جمع‌بندی می‌کنیم که ⁨Saga⁩ کجا مفید است و کجا نه.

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

⁨Saga⁩ وقتی مفید است که چند سرویس و پایگاه داده درگیرند، جریان طولانی است، سیستم‌های بیرونی هستند، یا معماری رویدادمحور دارید و یک تراکنش محلی عملاً ممکن نیست. هزینه‌هایی که باید بپذیرید: طراحی جبران، ⁨retry⁩های ⁨idempotent⁩، تحمل ناسازگاری موقت، و تست مسیرهای شکست.

اگر همان تغییرات را یک پایگاه داده بتواند مالک شود، تراکنش محلی معمولاً ساده‌تر است. ⁨Saga⁩ جایگزین خودکار هر هماهنگی نیست و معادل کامیت اتمی توزیع‌شده هم نیست—ابزاری است برای وقتی مرزهای سرویس، تراکنش واحد را غیرعملی می‌کنند.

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

قبل از انتشار، این چک‌لیست را جدی بگیرید: وضعیت‌های نام‌دار و پایدار؛ جبران‌های ازپیش‌طراحی‌شده؛ فرمان‌ها، رویدادها و جبران‌های ⁨idempotent⁩؛ وضعیت بادوام و بازیابی؛ ⁨timeout⁩ و سیاست ⁨retry⁩ با ⁨backoff⁩؛ ⁨outbox⁩ برای انتشار قابل‌اعتماد؛ و ⁨alert⁩ روی شکست‌های حل‌نشده.

مانیتور کنید: نرخ تکمیل، شکست، جبران، ⁨saga⁩های گیرکرده، و سنِ قدیمی‌ترین ⁨saga⁩ در حال اجرا. هدف این است که شکست بی‌صدا ناپدید نشود. اگر جبران گیر کرد یا جریان خیلی طولانی شد، باید دیده و رسیدگی شود—نه اینکه سیستم وانمود کند همه‌چیز تمام شده.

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

درس اصلی جلسه این است: ⁨Saga⁩ کارهایی را که مستقلاً ⁨commit⁩ شده‌اند از طریق اقدام‌های بازیابی کسب‌وکار هماهنگ می‌کند. تراکنش باز روی چند سرویس نگه نمی‌دارد، ولی به طراحی دقیق وضعیت، ⁨retry⁩، پیام‌رسانی، جبران، و وضعیت‌های میانی نیاز دارد.

جمع‌بندی کوتاه: تراکنش‌های محلی، اقدام‌های جبرانی، ⁨choreography⁩ یا ⁨orchestration⁩، وضعیت بادوام، ⁨retry⁩های ⁨idempotent⁩، و پذیرش وضعیت‌های میانی قابل‌مشاهده. سؤال پایانی را برای خودتان نگه دارید: اگر پرداخت موفق شود ولی پاسخ گم شود، ⁨saga⁩ باید به کدام وضعیت بازیابی کند—و چطور بدون شارژ دوباره به نتیجه‌ی درست برسد؟

ممنون که تا پایان همراه بودید. در جلسه‌های بعدی، جزئیات بیشتری از الگوهای هماهنگی توزیع‌شده را ادامه می‌دهیم.

</div>
-->
