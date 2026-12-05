---
theme: default
title: Two-Phase Commit (2PC)
info: |
  Two-Phase Commit (2PC) — System Design Fundamentals, Session 113.
  A Persian-narrated educational video covering prepare-then-decide, YES as a
  durable promise, coordinator and participant roles, log-ordering rules,
  prepare and decision phases, state machines, failure and recovery cases,
  blocking behavior, performance costs, XA and distributed-database usage,
  fit criteria, and presumed-abort / presumed-commit / read-only / one-phase
  optimizations.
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
  ogTitle: Two-Phase Commit (2PC)
  ogDescription: Coordinating one commit decision across multiple participants
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 113</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Atomic Commit</div>
<h1 style="font-size: 2.2rem; line-height: 1.08">Two-Phase Commit<br><span style="color:#f4c14a">(2PC)</span></h1>
<div class="mt-4 text-xl muted leading-snug">Coordinating one commit decision<br>across multiple participants.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="145" y="18" width="170" height="58" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="44" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="230" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">one final decision</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="185" y1="76" x2="70" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="76" x2="230" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="275" y1="76" x2="390" y2="120" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="db" :x="70" :y="165" :scale="0.48" label="Orders" :labelSize="12" />
    <ScGlyph kind="db" :x="230" :y="165" :scale="0.48" label="Payments" :labelSize="12" />
    <ScGlyph kind="db" :x="390" :y="165" :scale="0.48" label="Inventory" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="30" y="245" width="80" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="70" y="268" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">log</text>
    <rect x="190" y="245" width="80" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="230" y="268" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">log</text>
    <rect x="350" y="245" width="80" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="390" y="268" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">log</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و سیزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Two-Phase Commit⁩ یا همان ⁨2PC⁩ است: هماهنگ کردن یک تصمیم نهایی ⁨commit⁩ یا ⁨abort⁩ بین چند شرکت‌کننده.

مشکل اصلی موفقیت جزئی است. فرض کنید ⁨Orders⁩ کامیت کند، ولی ⁨Payments⁩ یا ⁨Inventory⁩ عقب‌گرد کند؛ نتیجه‌ی کسب‌وکار شکسته می‌ماند—سفارش ثبت شده بدون پرداخت معتبر، یا موجودی کم شده بدون سفارش قطعی. داخل یک پایگاه داده، تراکنش محلی این را با یک ⁨commit⁩ واحد حل می‌کند؛ بین چند منبع مستقل، آن مرز مشترک وجود ندارد.

هدف متمرکز ⁨2PC⁩ همین است: از همه‌ی شرکت‌کنندگان بپرسد آیا می‌توانند کامیت کنند، سپس یک تصمیم نهایی واحد اعلام کند تا همه یا با هم موفق شوند یا با هم عقب‌گرد کنند. در حدود دوازده تا پانزده دقیقه‌ی آینده فازها، نقش‌ها، قوانین لاگ، شکست‌ها، مسدود شدن، هزینه‌ها، و جایی که این پروتکل جا می‌افتد را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Core Idea
---

<div class="sc-kicker">Core Idea</div>

# Prepare, Then Decide

<div class="sc-lead">Ask readiness first — then announce one final outcome.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="430" height="260" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="235" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Phase 1: Prepare</text>
    <text x="235" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Can you commit if asked?</text>
    <rect x="70" y="110" width="130" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="135" y="138" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Coordinator</text>
    <ScArrow :x1="210" :y1="132" :x2="280" :y2="132" color="#5eead4" :width="2.2" />
    <text x="245" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">PREPARE</text>
    <rect x="290" y="100" width="130" height="64" rx="10" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" />
    <text x="355" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Participants</text>
    <text x="355" y="148" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">YES / NO</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="470" y="20" width="430" height="260" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
    <text x="685" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Phase 2: Decision</text>
    <text x="685" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Commit or abort</text>
    <rect x="520" y="110" width="130" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="585" y="138" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Coordinator</text>
    <ScArrow :x1="660" :y1="132" :x2="730" :y2="132" color="#f4c14a" :width="2.2" />
    <text x="695" y="120" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">COMMIT / ABORT</text>
    <rect x="740" y="100" width="130" height="64" rx="10" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" />
    <text x="805" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Participants</text>
    <text x="805" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">follow decision</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="235" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Votes collected first</text>
    <text x="685" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">One outcome for all</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایده‌ی هسته‌ای ⁨2PC⁩ ساده و دقیق است: اول آماده باش، بعد تصمیم بگیر. در فاز یک، ⁨Coordinator⁩ پیام ⁨PREPARE⁩ می‌فرستد و از هر شرکت‌کننده می‌پرسد: اگر از تو خواسته شود، می‌توانی کامیت کنی؟ شرکت‌کنندگان با ⁨YES⁩ یا ⁨NO⁩ رأی می‌دهند.

در فاز دو، بعد از جمع‌آوری رأی‌ها، هماهنگ‌کننده یک تصمیم نهایی اعلام می‌کند: ⁨COMMIT⁩ یا ⁨ABORT⁩. نکته‌ی مهم این است که شرکت‌کنندگان قبل از اعلام نتیجه‌ی نهایی فقط درباره‌ی آمادگی رأی می‌دهند؛ خودشان تصمیم سراسری را صادر نمی‌کنند. این تفکیک، پایه‌ی تمام قواعد ایمنی و بازیابی بعدی است.

</div>
-->

---
layout: default
class: sc
section: YES Promise
---

<div class="sc-kicker">Durable Promise</div>

# A YES Vote Is a Durable Promise

<div class="sc-lead">Before YES: save recovery state. After YES: cannot decide alone.</div>

<div class="grid grid-cols-[1.05fr_0.95fr] gap-4 mt-2 items-start">
<div>
<svg viewBox="0 0 480 280" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="115" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">WORKING</text>
    <text x="115" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local work</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="75" :x2="270" :y2="75" color="#5eead4" :width="2.4" />
    <text x="235" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">YES</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="280" y="40" width="160" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="360" y="72" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PREPARED</text>
    <text x="360" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">waiting</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="160" width="320" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Durable log record</text>
    <text x="240" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">prepared marker · recovery info</text>
  </g>
</svg>
</div>
<div class="sc-in" style="--d:.16s">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Before YES, save</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.4rem">
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start">Transaction ID</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start">Commit information</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start">Rollback information</div>
      <div class="sc-chip gold" style="font-size:0.85rem; justify-content:flex-start">Prepared marker</div>
    </div>
  </div>
  <div class="sc-chips mt-3" style="gap:0.4rem">
    <div class="sc-chip" style="font-size:0.82rem">May keep locks</div>
    <div class="sc-chip" style="font-size:0.82rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Cannot decide alone</div>
  </div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

رأی ⁨YES⁩ یک پاسخ معمولی نیست؛ یک وعده‌ی پایدار است. قبل از گفتن بله، شرکت‌کننده باید به اندازه‌ی کافی وضعیت بازیابی را روی دیسک ذخیره کند: شناسه‌ی تراکنش، اطلاعات لازم برای کامیت، اطلاعات لازم برای عقب‌گرد، و یک نشانه‌ی ⁨prepared⁩. بدون این لاگ، بعد از کرش نمی‌داند چه وعده‌ای داده است.

بعد از ⁨YES⁩، شرکت‌کننده وارد وضعیت ⁨PREPARED⁩ می‌شود و دیگر به‌تنهایی حق تصمیم ندارد. ممکن است قفل‌ها را نگه دارد و تا رسیدن تصمیم هماهنگ‌کننده مسدود بماند. اگر همین‌جا مستقلاً ⁨abort⁩ کند، ممکن است با شرکت‌کننده‌ای که قبلاً کامیت کرده ناسازگار شود. پس ⁨YES⁩ یعنی: من آماده و متعهدم؛ منتظر تصمیم نهایی می‌مانم.

</div>
-->

---
layout: default
class: sc
section: Roles
---

<div class="sc-kicker">Roles</div>

# Coordinator, Participants, and Logs

<div class="sc-lead">Who decides, who votes, and what survives a crash.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="70" :scale="0.5" label="Application" :labelSize="11" />
    <ScArrow :x1="105" :y1="70" :x2="175" :y2="70" color="#f4c14a" :width="2.2" />
    <rect x="185" y="40" width="170" height="60" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="270" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Transaction</text>
    <text x="270" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coordinator</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="365" :y1="55" :x2="455" :y2="35" color="#5eead4" :width="2" />
    <ScArrow :x1="365" :y1="70" :x2="455" :y2="70" color="#5eead4" :width="2" />
    <ScArrow :x1="365" :y1="85" :x2="455" :y2="105" color="#5eead4" :width="2" />
    <ScGlyph kind="db" :x="520" :y="30" :scale="0.38" label="Orders" :labelSize="10" />
    <ScGlyph kind="db" :x="520" :y="85" :scale="0.38" label="Payments" :labelSize="10" />
    <ScGlyph kind="db" :x="520" :y="140" :scale="0.38" label="Inventory" :labelSize="10" />
    <rect x="600" y="12" width="55" height="28" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="627" y="31" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">log</text>
    <rect x="600" y="67" width="55" height="28" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="627" y="86" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">log</text>
    <rect x="600" y="122" width="55" height="28" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="627" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">log</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 0.85rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Coordinator</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.35">starts, prepares, collects votes, logs decision, delivers decision</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.75rem 0.85rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Participants</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.35">do local work, vote, prepare, follow decision</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem 0.85rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Durable logs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.35">preserve state across crashes</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه نقش را جدا نگه دارید. برنامه درخواست تراکنش را شروع می‌کند، ولی ⁨Transaction Coordinator⁩ جریان را جلو می‌برد: ⁨prepare⁩ می‌فرستد، رأی‌ها را جمع می‌کند، تصمیم نهایی را لاگ می‌کند، و همان تصمیم را به همه می‌رساند.

شرکت‌کنندگان کار محلی را انجام می‌دهند، رأی می‌دهند، در صورت ⁨YES⁩ آماده می‌شوند، و در نهایت از تصمیم پیروی می‌کنند. لاگ‌های پایدار پل بازیابی‌اند؛ بدون آن‌ها بعد از کرش معلوم نیست چه وعده‌ای داده شده یا چه تصمیمی گرفته شده. پروتکل فرض می‌کند بازیابی معمولی از کرش، لاگ پایدار، و رسیدن یا تعمیر نهایی شرکت‌کنندگان وجود دارد—نه اینکه شرکت‌کننده‌ها دروغ بگویند یا عمداً پروتکل را نقض کنند.

</div>
-->

---
layout: default
class: sc
section: Log Ordering
---

<div class="sc-kicker">Safety Rules</div>

# Log Ordering Makes Recovery Possible

<div class="sc-lead">Persist the promise or decision before announcing it on the network.</div>

<div class="grid grid-cols-2 gap-4 mt-1">
<div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(94,234,212,0.35)">
  <div class="sc-chip teal" style="font-size:0.7rem; padding:0.05rem 0.55rem">Rule 1</div>
  <div class="mt-2" style="font-size:1.05rem; font-weight:700; color:#99f6e4; line-height:1.3">Participant logs PREPARED before voting YES</div>
  <svg viewBox="0 0 400 70" class="sc-svg mt-3">
    <rect x="10" y="18" width="110" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="65" y="41" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">log PREPARED</text>
    <text x="140" y="41" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="165" y="18" width="90" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="210" y="41" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">send YES</text>
  </svg>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
  <div class="sc-chip gold" style="font-size:0.7rem; padding:0.05rem 0.55rem">Rule 2</div>
  <div class="mt-2" style="font-size:1.05rem; font-weight:700; color:#fde68a; line-height:1.3">Coordinator logs final decision before sending it</div>
  <svg viewBox="0 0 400 70" class="sc-svg mt-3">
    <rect x="10" y="18" width="130" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="75" y="41" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">log COMMIT/ABORT</text>
    <text x="160" y="41" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="185" y="18" width="110" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="240" y="41" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">send decision</text>
  </svg>
</div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem 0.85rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.9rem">Coordinator log</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">transaction ID · participants · votes · final decision</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.7rem 0.85rem">
    <div style="color:#99f6e4; font-weight:800; font-size:0.9rem">Participant log</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">transaction ID · local state · prepared record · final outcome</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ترتیب نوشتن لاگ، بازیابی را ممکن می‌کند. قاعده‌ی اول: شرکت‌کننده قبل از فرستادن ⁨YES⁩ باید ⁨PREPARED⁩ را لاگ کند. اگر پیام ⁨YES⁩ برود ولی لاگ نوشته نشده باشد، کرش می‌تواند وعده را پاک کند در حالی که هماهنگ‌کننده فکر می‌کند رأی مثبت گرفته است.

قاعده‌ی دوم: هماهنگ‌کننده قبل از فرستادن تصمیم نهایی، آن را لاگ می‌کند. وقتی ⁨COMMIT⁩ روی دیسک نشست، نتیجه قطعی است و بازیابی باید همان تصمیم را دوباره برساند. لاگ هماهنگ‌کننده شناسه‌ی تراکنش، فهرست شرکت‌کنندگان، رأی‌ها و تصمیم نهایی را نگه می‌دارد؛ لاگ شرکت‌کننده وضعیت محلی، رکورد آماده، و نتیجه‌ی نهایی را. این ترتیب، ایمنی در برابر کرش معمولی است—نه حفاظت در برابر شرکت‌کننده‌ی متقلب.

</div>
-->

---
layout: default
class: sc
section: Phase 1
---

<div class="sc-kicker">Phase 1</div>

# Prepare

<div class="sc-lead">YES only when the participant can safely commit later.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="8" width="200" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="460" y="35" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator · PREPARE</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="400" :y1="55" :x2="120" :y2="85" color="#5eead4" :width="2" />
    <ScArrow :x1="460" :y1="55" :x2="460" :y2="85" color="#5eead4" :width="2" />
    <ScArrow :x1="520" :y1="55" :x2="800" :y2="85" color="#5eead4" :width="2" />
    <rect x="40" y="95" width="160" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" />
    <text x="120" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="380" y="95" width="160" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" />
    <text x="460" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Payments</text>
    <rect x="720" y="95" width="160" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" />
    <text x="800" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Inventory</text>
  </g>
</svg>

<div class="grid grid-cols-2 gap-3 mt-2">
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Vote YES path</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.45">Execute local work → check constraints → acquire locks → log PREPARED → vote YES</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.26s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Vote NO reasons</div>
    <div class="sc-chips mt-2" style="gap:0.3rem">
      <div class="sc-chip" style="font-size:0.75rem">Validation</div>
      <div class="sc-chip" style="font-size:0.75rem">Constraint</div>
      <div class="sc-chip" style="font-size:0.75rem">Lock conflict</div>
      <div class="sc-chip" style="font-size:0.75rem">Resource limit</div>
      <div class="sc-chip" style="font-size:0.75rem">Local error</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در فاز آماده‌سازی، هماهنگ‌کننده ⁨PREPARE⁩ را به شرکت‌کنندگان می‌فرستد. هر شرکت‌کننده کار محلی را اجرا می‌کند، قیدها را بررسی می‌کند، قفل‌های لازم را می‌گیرد، ⁨PREPARED⁩ را لاگ می‌کند، و فقط وقتی مطمئن است بعداً می‌تواند امن کامیت کند، ⁨YES⁩ می‌دهد.

اگر اعتبارسنجی شکست بخورد، قید نقض شود، تعارض قفل باشد، منابع کافی نباشد، یا خطای محلی رخ دهد، رأی ⁨NO⁩ است. اگر قبل از تصمیم کامیت، رأی ⁨prepare⁩ به‌موقع نرسد، هماهنگ‌کننده می‌تواند آن را مثل رأی منفی ببیند و امن ⁨abort⁩ کند. این ⁨timeout⁩ را با بلاتکلیفی بعد از لاگ شدن تصمیم نهایی اشتباه نگیرید—آن‌ها دو وضعیت کاملاً متفاوت‌اند.

</div>
-->

---
layout: default
class: sc
section: Commit Path
---

<div class="sc-kicker">Phase 2</div>

# Commit Path

<div class="sc-lead">All YES → log COMMIT → send COMMIT → participants commit and ACK.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="80" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Coordinator</text>
    <text x="320" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Participants</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="20" y="45" width="200" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="120" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">All voted YES</text>
    <rect x="20" y="105" width="200" height="40" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="130" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Log COMMIT</text>
    <rect x="20" y="165" width="200" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="190" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Send COMMIT</text>
    <rect x="20" y="225" width="200" height="40" rx="8" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="120" y="250" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Collect ACKs</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="125" :x2="310" :y2="125" color="#f4c14a" :width="2" />
    <text x="270" y="112" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">durable first</text>
    <rect x="320" y="95" width="560" height="160" rx="14" fill="rgba(16,27,43,0.7)" stroke="#2a3f5c" />
    <text x="420" y="130" fill="#c7d2fe" style="font-size:13px" font-weight="700">P1 / P2 / P3</text>
    <text x="420" y="160" fill="#a7f3d0" style="font-size:13px">1. Commit locally</text>
    <text x="420" y="188" fill="#a7f3d0" style="font-size:13px">2. Release locks</text>
    <text x="420" y="216" fill="#a7f3d0" style="font-size:13px">3. Send ACK</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر کامیت وقتی باز می‌شود که همه ⁨YES⁩ داده‌اند. هماهنگ‌کننده اول ⁨COMMIT⁩ را لاگ می‌کند، بعد پیام ⁨COMMIT⁩ را می‌فرستد. شرکت‌کنندگان محلی کامیت می‌کنند، قفل‌ها را آزاد می‌کنند، و ⁨ACK⁩ می‌فرستند.

از لحظه‌ای که ⁨COMMIT⁩ روی لاگ هماهنگ‌کننده نوشته شد، نتیجه ثابت است. اگر پیام گم شود، دوباره فرستاده می‌شود. اگر شرکت‌کننده‌ای ری‌استارت شود، از لاگ خودش می‌فهمد که ⁨PREPARED⁩ بوده و تصمیم را از هماهنگ‌کننده می‌گیرد. بازیابی نمی‌تواند بعد از لاگ شدن ⁨COMMIT⁩ مسیر را به ⁨ABORT⁩ عوض کند.

</div>
-->

---
layout: default
class: sc
section: Abort Path
---

<div class="sc-kicker">Phase 2</div>

# Abort Path

<div class="sc-lead">Any NO vote or prepare timeout → log ABORT → send ABORT.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="10" width="200" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="37" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coordinator</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="90" width="150" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="115" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Orders</text>
    <text x="115" y="133" text-anchor="middle" fill="#93a6bd" style="font-size:11px">YES</text>
    <rect x="385" y="90" width="150" height="55" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="460" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Payments</text>
    <text x="460" y="133" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">NO</text>
    <rect x="730" y="90" width="150" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Inventory</text>
    <text x="805" y="133" text-anchor="middle" fill="#93a6bd" style="font-size:11px">YES</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="250" y="180" width="420" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="210" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Log ABORT → Send ABORT to all</text>
    <text x="460" y="233" text-anchor="middle" fill="#93a6bd" style="font-size:12px">roll back · release locks · ACK</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر رأی ⁨NO⁩ یا ⁨timeout⁩ در فاز آماده‌سازی، قبل از وجود تصمیم کامیت، مسیر ⁨abort⁩ را باز می‌کند. هماهنگ‌کننده ⁨ABORT⁩ را لاگ می‌کند و به همه می‌فرستد. شرکت‌کنندگان محلی عقب‌گرد می‌کنند، قفل‌ها را آزاد می‌کنند، و ⁨ACK⁩ می‌دهند.

شرکت‌کننده‌ای که قبلاً ⁨PREPARED⁩ شده باید منتظر ⁨ABORT⁩ بماند تا وضعیت آماده را پاک کند. اما کسی که خودش ⁨NO⁩ داده، معمولاً می‌تواند فوراً عقب‌گرد محلی کند چون هرگز وعده‌ی کامیت نداده است. این تفاوت مهم است: قبل از تصمیم نهایی، ⁨timeout⁩ می‌تواند به ⁨abort⁩ امن منجر شود؛ بعد از لاگ شدن تصمیم، دیگر همان آزادی وجود ندارد.

</div>
-->

---
layout: default
class: sc
section: Coordinator States
---

<div class="sc-kicker">Coordinator</div>

# Coordinator States

<div class="sc-lead">Once COMMIT is logged, recovery must keep delivering COMMIT.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="120" width="110" height="50" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="75" y="150" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Initial</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="135" :y1="145" :x2="185" :y2="145" color="#5eead4" :width="2" />
    <text x="160" y="132" text-anchor="middle" fill="#99f6e4" style="font-size:10px">PREPARE</text>
    <rect x="195" y="120" width="130" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="260" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Preparing</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="260" :y1="120" :x2="260" :y2="55" color="#34d399" :width="2" />
    <text x="310" y="85" fill="#a7f3d0" style="font-size:10px" font-weight="700">All YES</text>
    <rect x="195" y="10" width="130" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="260" y="37" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Committing</text>
    <text x="340" y="28" fill="#fde68a" style="font-size:10px">+ durable COMMIT</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="260" :y1="170" :x2="260" :y2="225" color="#fb7185" :width="2" />
    <text x="320" y="205" fill="#fecaca" style="font-size:10px" font-weight="700">Any NO / timeout</text>
    <rect x="195" y="235" width="130" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="260" y="261" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Aborting</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="330" :y1="31" :x2="450" :y2="31" color="#34d399" :width="2" />
    <text x="390" y="18" text-anchor="middle" fill="#a7f3d0" style="font-size:10px">All ACKs</text>
    <rect x="460" y="10" width="130" height="42" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="525" y="37" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Committed</text>
    <ScArrow :x1="330" :y1="256" :x2="450" :y2="256" color="#fb7185" :width="2" />
    <text x="390" y="243" text-anchor="middle" fill="#fecaca" style="font-size:10px">All ACKs</text>
    <rect x="460" y="235" width="130" height="42" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="525" y="261" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="800">Aborted</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="640" y="90" width="260" height="110" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="770" y="130" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Logged COMMIT</text>
    <text x="770" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">decision is final</text>
    <text x="770" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">recovery keeps delivering it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی عمر هماهنگ‌کننده از ⁨Initial⁩ شروع می‌شود، با فرستادن ⁨PREPARE⁩ وارد ⁨Preparing⁩ می‌شود، و بسته به رأی‌ها به ⁨Committing⁩ یا ⁨Aborting⁩ می‌رود. وقتی همه‌ی ⁨ACK⁩ها رسید، به ⁨Committed⁩ یا ⁨Aborted⁩ می‌رسد.

تأکید روی انتقال به ⁨Committing⁩ است: اینجا رکورد پایدار ⁨COMMIT⁩ نوشته می‌شود. از آن لحظه تصمیم عوض‌شدنی نیست. اگر هماهنگ‌کننده کرش کند، بازیابی باید همان ⁨COMMIT⁩ را دوباره به شرکت‌کنندگان آماده برساند، نه اینکه مسیر را عوض کند. این همان نقطه‌ای است که قطعیت سراسری شکل می‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Participant States
---

<div class="sc-kicker">Participant</div>

# Participant States and the In-Doubt State

<div class="sc-lead">Prepared = YES already voted; waiting for the coordinator decision.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="110" width="140" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="110" y="143" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Working</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="190" :y1="125" :x2="270" :y2="70" color="#34d399" :width="2.2" />
    <text x="220" y="85" fill="#a7f3d0" style="font-size:11px" font-weight="700">YES</text>
    <rect x="280" y="35" width="200" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="380" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Prepared / In Doubt</text>
    <text x="380" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">waiting for decision</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="190" :y1="150" :x2="270" :y2="220" color="#fb7185" :width="2.2" />
    <text x="210" y="195" fill="#fecaca" style="font-size:11px" font-weight="700">NO</text>
    <rect x="280" y="200" width="160" height="50" rx="12" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="360" y="230" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="800">Aborted</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="490" :y1="55" :x2="600" :y2="55" color="#34d399" :width="2.2" />
    <text x="545" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="700">COMMIT</text>
    <rect x="610" y="30" width="150" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="685" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Committed</text>
    <ScArrow :x1="490" :y1="90" :x2="600" :y2="170" color="#fb7185" :width="2.2" />
    <text x="530" y="140" fill="#fecaca" style="font-size:10px" font-weight="700">ABORT</text>
    <rect x="610" y="155" width="150" height="50" rx="12" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="685" y="185" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="800">Aborted</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وضعیت حیاتی شرکت‌کننده ⁨Prepared / In Doubt⁩ است. کار محلی ذخیره شده ولی هنوز کامیت نشده؛ رأی ⁨YES⁩ داده شده و منتظر تصمیم هماهنگ‌کننده است. در این حالت ممکن است قفل‌ها نگه داشته شوند و شرکت‌کننده خودش نمی‌تواند نتیجه را انتخاب کند.

مسیر ⁨NO⁩ متفاوت است: بدون ورود به ⁨Prepared⁩، مستقیم به عقب‌گرد محلی می‌رود. از ⁨Prepared⁩ فقط با ⁨COMMIT⁩ به ⁨Committed⁩ یا با ⁨ABORT⁩ به ⁨Aborted⁩ می‌رسیم. این بلاتکلیفی همان ریشه‌ی رفتار مسدودکننده‌ی ⁨2PC⁩ است که بعداً جداگانه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Crash Before Vote
---

<div class="sc-kicker">Failure 1</div>

# Participant Crashes Before Voting

<div class="sc-lead">No YES promise yet — prepare timeout can safely become ABORT.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="15" width="200" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="43" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coordinator</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="400" :y1="65" :x2="140" :y2="110" color="#5eead4" :width="2" />
    <ScArrow :x1="460" :y1="65" :x2="460" :y2="110" color="#5eead4" :width="2" />
    <ScArrow :x1="520" :y1="65" :x2="780" :y2="110" color="#5eead4" :width="2" />
    <text x="250" y="90" fill="#99f6e4" style="font-size:11px" font-weight="700">PREPARE</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="50" y="120" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="130" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">P1 · YES</text>
    <text x="130" y="163" text-anchor="middle" fill="#93a6bd" style="font-size:11px">ok</text>
    <rect x="380" y="120" width="160" height="55" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="5 3" />
    <text x="460" y="145" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">P2 · crash</text>
    <text x="460" y="163" text-anchor="middle" fill="#fecaca" style="font-size:11px">no vote</text>
    <rect x="710" y="120" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="790" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">P3 · YES</text>
    <text x="790" y="163" text-anchor="middle" fill="#93a6bd" style="font-size:11px">ok</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="220" y="205" width="480" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="238" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Prepare timeout → log ABORT → deliver ABORT</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اولین سناریوی شکست: شرکت‌کننده قبل از رأی دادن کرش می‌کند. پیام ⁨PREPARE⁩ بی‌پاسخ می‌ماند، ⁨prepare timeout⁩ رخ می‌دهد، و هماهنگ‌کننده ⁨ABORT⁩ را لاگ و ارسال می‌کند.

چرا امن است؟ چون آن شرکت‌کننده هنوز ⁨YES⁩ نداده و وعده‌ی کامیت نداده، و هماهنگ‌کننده هم هنوز تصمیم کامیت نگرفته است. پس عقب‌گرد سراسری با قواعد ترتیب لاگ سازگار است. این را با کرش بعد از ⁨YES⁩ اشتباه نگیرید—آنجا وعده قبلاً ثبت شده و آزادی عمل فرق دارد.

</div>
-->

---
layout: default
class: sc
section: Crash After YES
---

<div class="sc-kicker">Failure 2</div>

# Participant Crashes After YES

<div class="sc-lead">PREPARED survives the crash — recovery must ask for the decision.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="140" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="100" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">log PREPARED</text>
    <text x="190" y="55" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="215" y="30" width="110" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="270" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">vote YES</text>
    <text x="345" y="55" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="370" y="30" width="150" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="445" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">crash in doubt</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="30" y="110" width="860" height="150" rx="14" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" />
    <text x="60" y="150" fill="#fde68a" style="font-size:14px" font-weight="800">On restart</text>
    <text x="60" y="185" fill="#d5e0ee" style="font-size:13px">1. Read PREPARED from durable log</text>
    <text x="60" y="215" fill="#d5e0ee" style="font-size:13px">2. Ask coordinator for the final decision</text>
    <text x="60" y="245" fill="#d5e0ee" style="font-size:13px">3. Follow COMMIT or ABORT — do not choose alone</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی دوم: شرکت‌کننده بعد از لاگ ⁨PREPARED⁩ و رأی ⁨YES⁩ کرش می‌کند، در حالی که هنوز در شک است. وقتی برمی‌گردد، لاگ می‌گوید قبلاً بله داده است. نمی‌تواند فقط محلی ⁨abort⁩ کند؛ باید تصمیم نهایی هماهنگ‌کننده را بپرسد و همان را اجرا کند.

رکورد پایدار ⁨PREPARED⁩ همان چیزی است که وعده را از کرش عبور می‌دهد. بدون آن، بازیابی نمی‌دانست آیا رأی مثبت داده شده یا نه. با آن، شرکت‌کننده می‌فهمد هنوز متعهد است و تا دانستن تصمیم، در وضعیت بلاتکلیف می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Coordinator Pre-Decision
---

<div class="sc-kicker">Failure 3</div>

# Coordinator Crashes Before Logging a Decision

<div class="sc-lead">Participants may be PREPARED — but no COMMIT was sent under the ordering rule.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="180" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="130" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">YES votes in</text>
    <text x="130" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:11px">P1 · P2 · P3</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="250" y="60" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="285" y="30" width="220" height="55" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="395" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Coordinator crash</text>
    <text x="395" y="73" text-anchor="middle" fill="#fecaca" style="font-size:11px">before decision log</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="530" y="60" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="565" y="30" width="320" height="55" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="725" y="55" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">No COMMIT / ABORT in log</text>
    <text x="725" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:11px">recovery may choose ABORT</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="120" y="130" width="680" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="175" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Participants remain PREPARED</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:13px">After restart: log ABORT and deliver it</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Ordering rule: COMMIT is logged before it is sent</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سومین شکست: هماهنگ‌کننده بعد از گرفتن رأی‌های ⁨YES⁩، ولی قبل از لاگ کردن تصمیم، کرش می‌کند. شرکت‌کنندگان ممکن است هنوز ⁨PREPARED⁩ باشند و منتظر بمانند.

چون طبق قاعده‌ی ترتیب، ⁨COMMIT⁩ قبل از ارسال لاگ می‌شود، نبودن تصمیم ذخیره‌شده یعنی هیچ ⁨COMMIT⁩ای تحت این پروتکل ارسال نشده است. بنابراین بازیابی می‌تواند ⁨ABORT⁩ را انتخاب کند، لاگ کند، و برساند. شرکت‌کنندگان آماده باید منتظر همین تصمیم بمانند؛ خودشان نمی‌توانند حدس بزنند. اینجاست که تفاوت ⁨timeout⁩ قبل از تصمیم با قطعیت بعد از لاگ ⁨COMMIT⁩ روشن می‌شود.

</div>
-->

---
layout: default
class: sc
section: Coordinator After COMMIT
---

<div class="sc-kicker">Failure 4</div>

# Coordinator Crashes After Logging COMMIT

<div class="sc-lead">The saved COMMIT is final — recovery continues the same delivery.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="25" width="160" height="50" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">COMMIT logged</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="220" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="250" y="25" width="150" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="325" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">P1 notified</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="420" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="450" y="25" width="200" height="50" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="550" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Crash before P2</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="110" width="760" height="140" rx="14" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" />
    <rect x="120" y="140" width="200" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="220" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">P1 · Committed</text>
    <text x="220" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:11px">already done</text>
    <rect x="400" y="140" width="200" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="500" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">P2 · PREPARED</text>
    <text x="500" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still waiting</text>
    <rect x="680" y="140" width="120" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="740" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Recovery</text>
    <text x="740" y="198" text-anchor="middle" fill="#99f6e4" style="font-size:11px">resend COMMIT</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی چهارم نقطه‌ی مقابل قبلی است: ⁨COMMIT⁩ لاگ شده، ⁨P1⁩ مطلع شده و کامیت کرده، ولی هماهنگ‌کننده قبل از رسیدن به ⁨P2⁩ کرش می‌کند. ⁨P2⁩ هنوز ⁨PREPARED⁩ است.

تصمیم ذخیره‌شده‌ی ⁨COMMIT⁩ نهایی است. بازیابی باید همان تصمیم را بخواند و به همه‌ی شرکت‌کنندگان آماده ادامه دهد—نه اینکه به ⁨ABORT⁩ سوییچ کند. اگر یکی کامیت کرده و دیگری abort کند، همان موفقیت جزئی‌ای پیش می‌آید که ⁨2PC⁩ برای جلوگیری از آن ساخته شده است.

</div>
-->

---
layout: default
class: sc
section: Blocking
---

<div class="sc-kicker">Trade-off</div>

# Why 2PC Blocks

<div class="sc-lead">Prepared participants cannot safely commit or abort without the decision.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="330" y="15" width="260" height="55" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="460" y="40" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Coordinator unavailable</text>
    <text x="460" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or decision-knowing peer unreachable</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="80" y="100" width="280" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="220" y="135" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">P1 · PREPARED</text>
    <text x="220" y="158" text-anchor="middle" fill="#fecaca" style="font-size:12px">locks may remain held</text>
    <rect x="560" y="100" width="280" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="700" y="135" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">P2 · PREPARED</text>
    <text x="700" y="158" text-anchor="middle" fill="#fecaca" style="font-size:12px">cannot choose alone</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.24s; font-size:0.85rem">Locks may remain held</div>
  <div class="sc-chip sc-in" style="--d:.28s; font-size:0.85rem">Other transactions may wait</div>
  <div class="sc-chip gold sc-in" style="--d:.32s; font-size:0.85rem">Recovery or a decision-knowing participant must become reachable</div>
</div>

<!--
<div dir="rtl" lang="fa">

چرا ⁨2PC⁩ مسدود می‌کند؟ چون شرکت‌کننده‌ی ⁨PREPARED⁩ بدون دانستن تصمیم نهایی، نه امن می‌تواند کامیت کند و نه abort. اگر یکی حدس بزند و دیگری قبلاً نتیجه‌ی مخالف را اجرا کرده باشد، تراکنش دو تکه می‌شود.

تا وقتی هماهنگ‌کننده یا هر شرکت‌کننده‌ای که تصمیم را می‌داند در دسترس نشود، قفل‌ها ممکن است بمانند و تراکنش‌های دیگر منتظر بمانند. این بده‌بستان صحت در برابر در دسترس‌بودن است: پروتکل اتمی بودن را حفظ می‌کند، ولی ممکن است پیشرفت را متوقف کند تا بازیابی یا مسیر تصمیم دوباره قابل‌دسترسی شود.

</div>
-->

---
layout: default
class: sc
section: Latency Cost
---

<div class="sc-kicker">Cost</div>

# Messages, Logs, and Latency

<div class="sc-lead">Two network round trips — plus durable writes that often dominate.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="180" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">1 · PREPARE</text>
    <text x="110" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">coordinator → all</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="215" y="80" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="245" y="40" width="180" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="335" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">2 · Votes</text>
    <text x="335" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">participants → coord</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="440" y="80" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="470" y="40" width="180" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="560" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">3 · COMMIT</text>
    <text x="560" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">after durable log</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="665" y="80" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="695" y="40" width="200" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="795" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">4 · ACKs</text>
    <text x="795" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">participants → coord</text>
  </g>
</svg>

<div class="sc-card mt-3 sc-in" style="--d:.32s; padding:0.85rem 1rem">
  <div style="font-size:1.05rem; font-weight:700; color:#fde68a">Two network round trips</div>
  <div class="mt-2 muted" style="font-size:0.98rem; line-height:1.4">Durable log writes · retries · replication · disk flushes · cross-region latency can dominate</div>
  <div class="mt-2" style="font-size:0.95rem; color:#fecaca; font-weight:600">Cross-region 2PC can add hundreds of milliseconds.</div>
</div>

<!--
<div dir="rtl" lang="fa">

حداقل مسیر کامیت چهار گام دارد: ⁨PREPARE⁩، رأی‌ها، ⁨COMMIT⁩، و ⁨ACK⁩ها—یعنی دو رفت‌وبرگشت شبکه‌ای. روی کاغذ این ساده به نظر می‌رسد، ولی نوشتن پایدار لاگ، ⁨retry⁩، تکثیر، ⁨flush⁩ دیسک، و تأخیر بین‌منطقه‌ای اغلب زمان بیشتری می‌گیرند.

عبارت منبع را دقیق نگه دارید: ⁨2PC⁩ بین‌منطقه‌ای می‌تواند صدها میلی‌ثانیه اضافه کند—نه اینکه همیشه همین مقدار باشد. وقتی شرکت‌کنندگان در مناطق مختلف‌اند، هماهنگی و پایداری روی دیسک می‌تواند به تأخیر قابل‌توجهی منجر شود. این هزینه قبل از بحث قفل و تعداد شرکت‌کنندگان است.

</div>
-->

---
layout: default
class: sc
section: Lock Cost
---

<div class="sc-kicker">Cost</div>

# Lock Duration and Participant Count

<div class="sc-lead">Locks may span prepare through the final decision — keep the set small.</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="25" width="140" height="45" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="80" y="53" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Local work</text>
    <text x="160" y="53" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="180" y="25" width="120" height="45" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="240" y="53" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Acquire locks</text>
    <text x="310" y="53" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="330" y="25" width="130" height="45" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="395" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Log PREPARED</text>
    <text x="470" y="53" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="490" y="25" width="150" height="45" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="565" y="53" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Wait for decision</text>
    <text x="650" y="53" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="670" y="25" width="230" height="45" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="785" y="53" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Commit/abort · release locks</text>
  </g>
</svg>

<div class="grid grid-cols-2 gap-3 mt-3">
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">While locks are held</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">Lower concurrency · more lock waits · higher deadlock risk · greater impact from slow participants</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Participant count</div>
    <div class="mt-2" style="font-size:0.9rem; line-height:1.45">
      <div><span style="color:#a7f3d0; font-weight:700">2–3:</span> <span class="muted">often manageable</span></div>
      <div class="mt-1"><span style="color:#fde68a; font-weight:700">5–10:</span> <span class="muted">more latency and recovery paths</span></div>
      <div class="mt-1"><span style="color:#fecaca; font-weight:700">Dozens:</span> <span class="muted">transaction boundary may be too large</span></div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

شرکت‌کنندگان ممکن است از گرفتن قفل تا رسیدن تصمیم نهایی قفل نگه دارند: کار محلی، گرفتن قفل، لاگ ⁨PREPARED⁩، انتظار، سپس کامیت یا abort و آزادسازی. در این بازه همزمانی کمتر می‌شود، انتظار قفل بیشتر می‌شود، ریسک بن‌بست بالاتر می‌رود، و یک شرکت‌کننده‌ی کند همه را متأثر می‌کند.

تعداد شرکت‌کنندگان هم مهم است. دو یا سه نفر اغلب قابل‌مدیریت است؛ پنج تا ده نفر تأخیر و مسیرهای بازیابی بیشتری می‌سازد؛ ده‌ها نفر معمولاً یعنی مرز تراکنش بیش از حد بزرگ شده. پیام عملی: تراکنش را کوتاه نگه دارید و فهرست شرکت‌کنندگان را کوچک.

</div>
-->

---
layout: default
class: sc
section: Where Used
---

<div class="sc-kicker">Usage</div>

# Where 2PC Is Used: XA and Distributed Databases

<div class="sc-lead">Conceptual contexts — production systems often add more than textbook 2PC.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.05rem 0.5rem">XA Transactions</div>
    <div class="mt-3" style="font-size:1rem; font-weight:700; color:#99f6e4">Coordinate XA resources</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">Short transactions · configuration and recovery matter</div>
    <svg viewBox="0 0 380 90" class="sc-svg mt-3">
      <rect x="120" y="8" width="140" height="28" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="190" y="27" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">XA Manager</text>
      <rect x="20" y="55" width="90" height="28" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="65" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:10px" font-weight="700">DB</text>
      <rect x="145" y="55" width="90" height="28" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="190" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:10px" font-weight="700">Queue</text>
      <rect x="270" y="55" width="90" height="28" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="315" y="74" text-anchor="middle" fill="#c7d2fe" style="font-size:10px" font-weight="700">Resource</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.05rem 0.5rem">Distributed Databases</div>
    <div class="mt-3" style="font-size:1rem; font-weight:700; color:#fde68a">2PC-like atomic commit</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.4">Across shards or ranges</div>
    <svg viewBox="0 0 380 90" class="sc-svg mt-3">
      <rect x="120" y="8" width="140" height="28" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="190" y="27" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">SQL Gateway</text>
      <rect x="40" y="55" width="80" height="28" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="80" y="74" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">Shard A</text>
      <rect x="150" y="55" width="80" height="28" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="190" y="74" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">Shard B</text>
      <rect x="260" y="55" width="80" height="28" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="300" y="74" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">Shard C</text>
    </svg>
  </div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.28s; padding:0.7rem 0.9rem; text-align:center">
  <div style="font-size:0.95rem; color:#d5e0ee; line-height:1.4">Production systems may combine atomic commit with replication, consensus, timestamp ordering, transaction records, and optimizations.</div>
</div>

<!--
<div dir="rtl" lang="fa">

دو بستر مفهومی از منبع مهم‌اند. ⁨XA Transactions⁩ منابعی را که از ⁨XA⁩ پشتیبانی می‌کنند هماهنگ می‌کند؛ برای تراکنش‌های کوتاه مناسب‌تر است و پیکربندی، تنظیمات بازیابی، ⁨connection pooling⁩، ⁨timeout⁩ها و قواعد بازیابی دستی در عمل اهمیت دارند—به همین دلیل ⁨XA⁩ ممکن است در عمل شکننده باشد.

در پایگاه‌های توزیع‌شده، کامیت اتمی شبیه ⁨2PC⁩ ممکن است روی ⁨shard⁩ها یا بازه‌ها استفاده شود. اما سیستم‌های تولیدی اغلب کامیت اتمی را با تکثیر، اجماع، مرتب‌سازی مبتنی بر زمان، رکوردهای تراکنش و بهینه‌سازی‌ها ترکیب می‌کنند. ⁨2PC⁩ کتاب درسی را تنها مکانیزم آن‌ها ندانید.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision Guide</div>

# When 2PC Fits — and When It Does Not

<div class="sc-lead">Strong atomic commit under controlled conditions — not for long human or external workflows.</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Can fit</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.45rem">
      <div class="sc-chip good" style="font-size:0.85rem; justify-content:flex-start">Small participant set</div>
      <div class="sc-chip good" style="font-size:0.85rem; justify-content:flex-start">Short transactions</div>
      <div class="sc-chip good" style="font-size:0.85rem; justify-content:flex-start">Controlled infrastructure</div>
      <div class="sc-chip good" style="font-size:0.85rem; justify-content:flex-start">Strong atomic commit required</div>
      <div class="sc-chip good" style="font-size:0.85rem; justify-content:flex-start">Transactional resources</div>
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fecaca">Poor fit</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.45rem">
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start; border-color:rgba(251,113,133,0.35); color:#fecaca">Human steps</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start; border-color:rgba(251,113,133,0.35); color:#fecaca">External APIs</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start; border-color:rgba(251,113,133,0.35); color:#fecaca">Long-running workflows</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start; border-color:rgba(251,113,133,0.35); color:#fecaca">Slow services</div>
      <div class="sc-chip" style="font-size:0.85rem; justify-content:flex-start; border-color:rgba(251,113,133,0.35); color:#fecaca">Cannot hold prepared state safely</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨2PC⁩ وقتی منطقی است که مجموعه‌ی شرکت‌کنندگان کوچک باشد، تراکنش‌ها کوتاه باشند، زیرساخت کنترل‌شده باشد، منابع تراکنشی باشند، و کامیت اتمی قوی لازم باشد—مخصوصاً وقتی موفقیت جزئی از مسدود شدن بدتر است.

در مقابل، گام‌های انسانی، ⁨API⁩های خارجی، جریان‌های طولانی، سرویس‌های کند، یا شرکت‌کنندگانی که نمی‌توانند وضعیت ⁨prepared⁩ را امن نگه دارند، معمولاً تناسب ضعیفی دارند. قفل و انتظار طولانی، ریسک مسدود شدن و شکنندگی عملیاتی را بالا می‌برد. ابزار را با شکل جریان کاری جور کنید، نه برعکس.

</div>
-->

---
layout: default
class: sc
section: Presumed Outcomes
---

<div class="sc-kicker">Optimization</div>

# Presumed Abort and Presumed Commit

<div class="sc-lead">Recovery assumptions that change what must be logged.</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-chip" style="font-size:0.7rem; padding:0.05rem 0.55rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Presumed Abort</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#fecaca; line-height:1.3">No saved COMMIT decision means treat as ABORT</div>
    <div class="mt-3 muted" style="font-size:0.92rem; line-height:1.4">Can reduce abort-related log writes and simplify incomplete-transaction cleanup</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.95rem 1rem; border-color:rgba(52,211,153,0.4)">
    <div class="sc-chip good" style="font-size:0.7rem; padding:0.05rem 0.55rem">Presumed Commit</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#a7f3d0; line-height:1.3">Assume COMMIT unless an ABORT record exists</div>
    <div class="mt-3 muted" style="font-size:0.92rem; line-height:1.4">May help commit-heavy workloads, but recovery rules are easier to get wrong</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو بهینه‌سازی بازیابی را از منبع بشناسید. در ⁨Presumed Abort⁩، نبودن تصمیم ⁨COMMIT⁩ ذخیره‌شده یعنی برخورد مثل ⁨ABORT⁩. این می‌تواند نوشتن لاگ‌های مرتبط با abort را کم کند و پاکسازی تراکنش‌های ناقص را ساده‌تر کند.

در ⁨Presumed Commit⁩، به اندازه‌ی کافی ذخیره می‌شود تا بتوان فرض کرد نتیجه ⁨COMMIT⁩ است مگر اینکه رکورد ⁨ABORT⁩ وجود داشته باشد. ممکن است برای بارهایی که بیشتر کامیت می‌شوند مفید باشد، ولی قواعد بازیابی‌اش راحت‌تر اشتباه می‌شوند. اینجا وارد جزئیات پیاده‌سازی فراتر از منبع نمی‌شویم؛ فقط فرض و فایده یا هشدار گفته‌شده را نگه می‌داریم.

</div>
-->

---
layout: default
class: sc
section: Special Cases
---

<div class="sc-kicker">Optimization</div>

# Read-Only Participants and One-Phase Commit

<div class="sc-lead">Skip work that cannot change the atomic outcome.</div>

<div class="grid grid-cols-1 gap-3 mt-2">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem 1rem">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.05rem 0.5rem">Read-only participant</div>
    <div class="mt-2" style="font-size:0.98rem; color:#d5e0ee">No local changes to commit — can release resources during prepare</div>
    <svg viewBox="0 0 860 70" class="sc-svg mt-2">
      <rect x="40" y="15" width="160" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="120" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Coordinator</text>
      <rect x="280" y="15" width="180" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
      <text x="370" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Writer · needs decision</text>
      <rect x="540" y="15" width="260" height="40" rx="8" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
      <text x="670" y="40" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Read-only · done at prepare</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem 1rem">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.05rem 0.5rem">One participant</div>
    <div class="mt-2" style="font-size:0.98rem; color:#d5e0ee">No distributed agreement problem — coordinator can request direct local commit</div>
    <svg viewBox="0 0 860 70" class="sc-svg mt-2">
      <rect x="220" y="15" width="160" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="300" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Coordinator</text>
      <text x="410" y="40" fill="#93a6bd" style="font-size:16px">→</text>
      <rect x="440" y="15" width="220" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
      <text x="550" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Single participant · direct COMMIT</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو حالت خاص هم از منبع می‌آیند. شرکت‌کننده‌ی فقط‌خواندنی تغییر محلی برای کامیت ندارد؛ می‌تواند در فاز ⁨prepare⁩ منابع را آزاد کند و لازم نیست منتظر تصمیمی بماند که داده‌ی محلی‌اش را عوض نمی‌کند. فقط نویسنده‌ها به تصمیم نهایی نیاز دارند.

اگر فقط یک شرکت‌کننده باشد، مسئله‌ی توافق چندطرفه اساساً وجود ندارد؛ هماهنگ‌کننده می‌تواند مستقیم درخواست کامیت محلی بدهد. این ⁨one-phase commit⁩ یک بهینه‌سازی برای حالت خاص است، نه جایگزینی عمومی برای ⁨2PC⁩ چندشرکت‌کننده‌ای.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# One Decision, Durable Recovery, and Blocking

<div class="sc-lead">Atomic commit through crashes — at the cost of latency and availability.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="200" height="85" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">PREPARED</text>
    <text x="120" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">durable promise</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="240" y="75" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="270" y="30" width="220" height="85" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="380" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Logged decision</text>
    <text x="380" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">final for recovery</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="510" y="75" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="540" y="30" width="160" height="85" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="620" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Committed</text>
    <text x="620" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or Aborted</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="730" y="30" width="170" height="85" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="815" y="65" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">May block</text>
    <text x="815" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">while in doubt</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.4rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.34s; font-size:0.82rem">Prepare → Decision</div>
  <div class="sc-chip teal sc-in" style="--d:.38s; font-size:0.82rem">YES = durable promise</div>
  <div class="sc-chip gold sc-in" style="--d:.42s; font-size:0.82rem">Coordinator’s logged decision is final</div>
  <div class="sc-chip sc-in" style="--d:.46s; font-size:0.82rem">Prepared participants may block</div>
  <div class="sc-chip sc-in" style="--d:.5s; font-size:0.82rem">Use for short, controlled, transactional work</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی منطق صحت و هزینه‌ی عملیاتی ⁨2PC⁩ این است: اول ⁨Prepare⁩، بعد ⁨Decision⁩؛ ⁨YES⁩ وعده‌ی پایدار است؛ تصمیم لاگ‌شده‌ی هماهنگ‌کننده نهایی است؛ شرکت‌کنندگان آماده ممکن است مسدود بمانند؛ و بهترین جا برای استفاده، کار کوتاه، کنترل‌شده و تراکنشی است.

درس اصلی منبع را با خود ببرید: ⁨2PC⁩ می‌تواند کامیت اتمی را از میان کرش و بازیابی عبور دهد، ولی تأخیر و در دسترس‌بودن هزینه می‌دهد. پروتکل را با شکل جریان کاری جور کنید. ممنون که تا پایان همراه بودید.

</div>
-->
