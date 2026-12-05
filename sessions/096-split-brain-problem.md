---
theme: default
title: Split Brain Problem
info: |
  Split Brain Problem — System Design Fundamentals, Session 96.
  A Persian-narrated educational video covering what split-brain is,
  why dual leadership breaks business rules, how unsafe failover creates
  two primaries, five prevention strategies (majority, leases, fencing,
  fencing tokens, witnesses), detection signals, careful recovery,
  data-matched repair, and availability trade-offs.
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
  ogTitle: Split Brain Problem
  ogDescription: Two Leaders, Two Histories, Broken Rules
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 96</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Split Brain<br><span style="color:#fb7185">Problem</span></h1>
<div class="mt-4 text-xl muted leading-snug">Two Leaders, Two Histories,<br>Broken Rules</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="16" y="24" width="200" height="120" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.8" />
    <text x="116" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800" letter-spacing="1">HEALTHY</text>
    <ScGlyph kind="app" :x="70" :y="95" :scale="0.48" label="A" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="116" :y="95" :scale="0.42" label="B" :labelSize="10" state="dim" />
    <ScGlyph kind="app" :x="162" :y="95" :scale="0.42" label="C" :labelSize="10" state="dim" />
    <text x="116" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:10px">one leader</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="230" :y1="84" :x2="270" :y2="84" color="#f4c14a" :width="2.4" />
    <text x="250" y="70" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">partition</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="284" y="24" width="160" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
    <text x="364" y="48" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800" letter-spacing="1">SPLIT-BRAIN</text>
    <ScGlyph kind="app" :x="328" :y="95" :scale="0.48" label="A" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="400" :y="95" :scale="0.48" label="B" :labelSize="11" state="hot" />
    <text x="364" y="132" text-anchor="middle" fill="#fda4af" style="font-size:10px">two leaders</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="40" y="168" width="380" height="128" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="230" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">WARNING</text>
    <text x="230" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Two sources of truth · diverging histories</text>
    <text x="230" y="258" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Business rules break — often discovered later</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی نود و ششم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Split Brain Problem⁩ است: وقتی دو یا چند نود هم‌زمان باور می‌کنند رهبرِ یک مسئولیت واحدند.

سیستم‌های مبتنی بر رهبر روی یک قانون ساده تکیه می‌کنند: در هر لحظه دقیقاً یک نود مسئول تصمیم‌های انحصاری است، و همه‌ی نودها یک تاریخچه‌ی مشترک از تغییرات دارند. وقتی این قانون می‌شکند، ⁨split-brain⁩ رخ می‌دهد. خطر معمولاً فوری و پرسر و صدا نیست؛ آسیب اغلب بعداً ظاهر می‌شود—وقتی شبکه ترمیم می‌شود و دو تاریخچه‌ی ناسازگار رو‌به‌روی هم قرار می‌گیرند.

در حدود دوازده تا پانزده دقیقه‌ی آینده تعریف، خطر برای قوانین کسب‌وکار، مسیر وقوع در ⁨failover⁩، پنج استراتژی پیشگیری، تشخیص، بازیابی، و سبک‌سنگین دسترسی را مرور می‌کنیم. بیایید از تعریف دقیق شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is Split-Brain?

<div class="sc-lead">Two or more nodes believe they are the <b>leader</b> for the <b>same responsibility</b>.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="20" width="260" height="230" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="170" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">ONE OWNER</text>
    <rect x="70" y="75" width="200" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="170" y="106" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Responsibility</text>
    <ScGlyph kind="app" :x="170" :y="175" :scale="0.62" label="Leader" :labelSize="12" state="ok" />
    <text x="170" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exactly one writer</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="330" :y1="140" :x2="390" :y2="140" color="#f87171" :width="2.6" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="420" y="20" width="460" height="230" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="650" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">TWO CO-LEADERS</text>
    <rect x="470" y="75" width="360" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="650" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Same responsibility</text>
    <ScGlyph kind="app" :x="540" :y="175" :scale="0.58" label="A writes" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="760" :y="175" :scale="0.58" label="B writes" :labelSize="11" state="hot" />
    <text x="650" y="230" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">two sources of truth</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Split-brain⁩ وقتی رخ می‌دهد که دو یا چند نود باور کنند رهبرِ همان مسئولیت‌اند. در سیستم سالم، در هر لحظه دقیقاً یک نود مسئول است و همه‌ی نودها یک تاریخچه‌ی مشترک از تغییرات دارند. اما در پارتیشن شبکه، تأخیر در تشخیص شکست، یا ⁨failover⁩ نادرست، رهبر قدیمی ممکن است همچنان نوشتن بپذیرد، در حالی که نود دیگری جایگزینش شده است—و حالا دو منبع حقیقت دارید.

این مسئولیت می‌تواند پذیرش نوشتن برای یک ⁨shard⁩ دیتابیس باشد، مالکیت یک ⁨distributed lock⁩، اجرای یک ⁨scheduled job⁩، تخصیص کار در صف، مدیریت عضویت کلاستر، یا نقش ⁨primary⁩ در یک سرویس تکثیرشده. مشترک همه‌ی این‌ها یک قانون است: باید دقیقاً یک مالک تصمیم داشته باشند.

</div>
-->

---
layout: default
class: sc
section: Clarification
---

<div class="sc-kicker">Clarification</div>

# The Problem Is Not Two Running Nodes

<div class="sc-lead"><b>Many replicas is normal.</b> Two nodes making exclusive decisions is the bug.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="16" width="420" height="240" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="240" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">HEALTHY · MULTI-REPLICA</text>
    <ScGlyph kind="app" :x="120" :y="120" :scale="0.58" label="Primary" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="240" :y="120" :scale="0.52" label="Replica" :labelSize="11" />
    <ScGlyph kind="app" :x="360" :y="120" :scale="0.52" label="Replica" :labelSize="11" />
    <path d="M145 120 H215 M265 120 H335" stroke="#5eead4" stroke-width="1.6" fill="none" opacity="0.75" />
    <text x="240" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Replicas follow · one decision owner</text>
    <text x="240" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">intentional redundancy ✓</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="410" height="240" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="685" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">BUG · TWO CO-LEADERS</text>
    <ScGlyph kind="app" :x="580" :y="120" :scale="0.58" label="Leader A" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="790" :y="120" :scale="0.58" label="Leader B" :labelSize="11" state="hot" />
    <text x="685" y="175" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">both accept exclusive writes</text>
    <text x="685" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">decisions that need one owner</text>
    <text x="685" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">not “two replicas” — dual authority</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نکته‌ای که خیلی‌ها اشتباه می‌گیرند: مشکل ⁨split-brain⁩ این نیست که دو نود در حال اجرا هستند. بسیاری از سیستم‌ها عمداً چندین ⁨replica⁩ دارند و این کاملاً سالم است. ⁨Replica⁩ها معمولاً دنباله‌روی می‌کنند و تصمیم‌های انحصاری نمی‌گیرند.

خطر وقتی شروع می‌شود که دو نود مجاز شوند تصمیم‌هایی بگیرند که باید دقیقاً یک مالک داشته باشند: نوشتن روی همان ⁨shard⁩، اجرای همان ⁨job⁩، یا نگه‌داشتن همان قفل. پس تمرکز را از «چند نود روشن است؟» بردارید و بگذارید روی «چند نود حق تصمیم انحصاری دارند؟».

</div>
-->

---
layout: default
class: sc
section: Danger
---

<div class="sc-kicker">Danger Example</div>

# Why It Is Dangerous: One Broken Account Rule

<div class="sc-lead">Start: <b>$1000</b> · A: −$700 → $300 · B: −$500 → $500 · Outcome: <b>$1200 withdrawn from $1000</b>.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="180" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">START</text>
    <text x="120" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">$1000</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="230" :y1="70" :x2="270" :y2="70" color="#6d829b" :width="2" />
    <rect x="280" y="16" width="240" height="108" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="400" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">PRIMARY A</text>
    <text x="400" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">−$700 → $300</text>
    <text x="400" y="104" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cannot see B · locally safe</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="560" y="16" width="240" height="108" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="680" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">PRIMARY B</text>
    <text x="680" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">−$500 → $500</text>
    <text x="680" y="104" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cannot see A · locally safe</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="150" width="680" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="188" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">$1200 withdrawn from a $1000 account</text>
    <text x="460" y="218" text-anchor="middle" fill="#fda4af" style="font-size:13px">Neither local balance tells the whole truth</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید موجودی حساب هزار دلار است و هر دو ⁨primary⁩ همین نقطه را می‌بینند. ⁨Primary A⁩ یک برداشت هفتصد دلاری را می‌پذیرد و موجودی محلی‌اش سیصد می‌شود؛ ⁨B⁩ را نمی‌بیند. هم‌زمان ⁨Primary B⁩ یک برداشت پانصد دلاری را می‌پذیرد و موجودی محلی‌اش پانصد می‌شود؛ ⁨A⁩ را نمی‌بیند.

هر تصمیم به‌تنهایی از نظر محلی امن به‌نظر می‌رسد: هر کدام فکر می‌کند پول کافی هست. وقتی شبکه ترمیم می‌شود، هیچ‌کدام از موجودی‌های محلی کل حقیقت را نمی‌گویند. کاربر در مجموع هزار و دویست دلار از حسابی که هزار دلار داشت برداشته است. قانون کسب‌وکار شکسته—نه چون یک نود دیوانه شده، بلکه چون دو مالک برای یک مسئولیت وجود داشته است.

</div>
-->

---
layout: default
class: sc
section: Damage
---

<div class="sc-kicker">Impact</div>

# The Damage Across the Stack

<div class="sc-lead">Locally valid decisions can still break global business rules.</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s">
    <div class="sc-card-title" style="color:#fecaca">Divergent records</div>
    <div class="sc-card-sub">Different values for the same record</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s">
    <div class="sc-card-title" style="color:#fecaca">Duplicate side effects</div>
    <div class="sc-card-sub">Same job, email, or payment twice</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s">
    <div class="sc-card-title" style="color:#fecaca">Broken uniqueness</div>
    <div class="sc-card-sub">Same username, booking, invoice</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.24s">
    <div class="sc-card-title" style="color:#fecaca">Inventory & money</div>
    <div class="sc-card-sub">Stock below zero · spend twice</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.3s">
    <div class="sc-card-title" style="color:#fecaca">Silent discard</div>
    <div class="sc-card-sub">Recovery may drop one history</div>
  </div>
  <div class="sc-card gold sc-in" style="--d:.36s">
    <div class="sc-card-title" style="color:#fde68a">Human triage</div>
    <div class="sc-card-sub">Engineers decide which writes survive</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

خسارت فقط یک موجودی اشتباه نیست. ⁨Primary⁩های مختلف ممکن است برای یک رکورد مقادیر متفاوت ذخیره کنند. دو رهبر ممکن است همان ⁨job⁩ زمان‌بندی‌شده را اجرا کنند، همان ایمیل را بفرستند، یا همان پرداخت را دو بار شارژ کنند. دو کاربر ممکن است به یک نام کاربری، رزرو، یا شماره‌ی فاکتور برسند. موجودی انبار زیر صفر برود یا پول دو بار خرج شود.

بدتر از همه اینکه بازیابی ممکن است بی‌صدا نوشتن‌های یک تاریخچه را دور بیندازد. گاهی مهندسان مجبور می‌شوند لاگ‌ها را بخوانند و تصمیم بگیرند کدام نوشتن‌ها حفظ شوند. این یعنی ⁨split-brain⁩ فقط یک باگ توزیع‌شده نیست—یک حادثه‌ی عملیاتی و کسب‌وکاری است.

</div>
-->

---
layout: default
class: sc
section: Mergeability
---

<div class="sc-kicker">Conflict Types</div>

# Some Conflicts Are Mergeable, Some Are Not

<div class="sc-lead">Split-brain is more than a replication problem — it can break real business rules.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="400" height="220" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="240" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">SHOPPING CART</text>
    <text x="240" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">A adds item X</text>
    <text x="240" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">B adds item Y</text>
    <rect x="100" y="160" width="280" height="48" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="240" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Often mergeable → {X, Y}</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="400" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="58" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">PAYMENT LEDGER</text>
    <text x="680" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">A: withdraw $700</text>
    <text x="680" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">B: withdraw $500</text>
    <rect x="540" y="160" width="280" height="48" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="680" y="190" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Cannot casually merge</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

همه‌ی تعارض‌ها یکسان نیستند. بعضی را می‌توان ادغام کرد؛ بسیاری را نه. سبد خرید اغلب قابل‌ادغام است: اگر یک طرف کالا ⁨X⁩ را اضافه کند و طرف دیگر ⁨Y⁩ را، معمولاً می‌توان مجموعه‌ی هر دو را نگه داشت—البته اگر قوانین کسب‌وکار اجازه دهند.

اما دفتر پرداخت را نمی‌توان سرسری ادغام کرد. دو برداشت متعارض را نمی‌شود فقط «با هم جمع کرد» و انتظار داشت قانون موجودی حفظ شود. درس کلیدی این است: ⁨split-brain⁩ صرفاً یک مشکل تکثیر نیست؛ می‌تواند قوانین واقعی کسب‌وکار را بشکند. طراحی پیشگیری و بازیابی باید نوع داده را بشناسد.

</div>
-->

---
layout: default
class: sc
section: How It Happens
---

<div class="sc-kicker">Unsafe Failover</div>

# How Split-Brain Happens: An Unsafe Failover

<div class="sc-lead">Usually during failover — when one node is replaced as leader.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="16" y="30" width="150" height="120" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="91" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">1</text>
    <text x="91" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">A is primary</text>
    <text x="91" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">clients → A</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="176" :y1="90" :x2="204" :y2="90" color="#6d829b" :width="2" />
    <rect x="214" y="30" width="150" height="120" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="289" y="60" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">2</text>
    <text x="289" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Partition</text>
    <text x="289" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">isolates A</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="374" :y1="90" :x2="402" :y2="90" color="#6d829b" :width="2" />
    <rect x="412" y="30" width="150" height="120" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="487" y="60" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">3</text>
    <text x="487" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">A still writes</text>
    <text x="487" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">clients succeed</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="572" :y1="90" :x2="600" :y2="90" color="#6d829b" :width="2" />
    <rect x="610" y="30" width="150" height="120" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="685" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">4</text>
    <text x="685" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">B elected</text>
    <text x="685" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">B also writes</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="770" :y1="90" :x2="798" :y2="90" color="#f87171" :width="2" />
    <rect x="808" y="30" width="96" height="120" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="856" y="75" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">5</text>
    <text x="856" y="105" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Two</text>
    <text x="856" y="125" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">primaries</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="80" y="180" width="760" height="55" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">Both A and B accept writes successfully — two active primaries</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Split-brain⁩ معمولاً هنگام ⁨failover⁩ ظاهر می‌شود—وقتی قرار است یک نود جای رهبر را بگیرد. در مثال منبع: ⁨A⁩ ⁨primary⁩ است. سپس یک پارتیشن ⁨A⁩ را جدا می‌کند، اما کلاینت‌ها همچنان با موفقیت به ⁨A⁩ می‌نویسند. هم‌زمان ⁨B⁩ به‌عنوان ⁨primary⁩ جدید انتخاب می‌شود و آن هم نوشتن می‌پذیرد. نتیجه: دو ⁨primary⁩ فعال.

نکته‌ی حیاتی این است که هر دو طرف فکر می‌کنند کارشان درست است؛ هر دو پاسخ موفقیت می‌دهند. بدون رأی اکثریت، ⁨lease⁩، یا ⁨fencing⁩، جمله‌ی «به بقیه نمی‌رسم» اطلاعات کافی برای ادامه‌ی امن نقش رهبر نیست.

</div>
-->

---
layout: default
class: sc
section: Ambiguity
---

<div class="sc-kicker">Ambiguity</div>

# Why the Old Primary Cannot Know

<div class="sc-lead">“I cannot reach the others” is not enough to keep acting as leader safely.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="140" :y="120" :scale="0.75" label="Old primary A" :labelSize="12" state="hot" />
    <rect x="40" y="200" width="200" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="140" y="228" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">No response…</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <path d="M220 100 C280 40, 320 40, 380 70" stroke="#6d829b" stroke-width="1.6" fill="none" />
    <path d="M220 120 H380" stroke="#6d829b" stroke-width="1.6" fill="none" />
    <path d="M220 140 C280 180, 320 180, 380 150" stroke="#6d829b" stroke-width="1.6" fill="none" />
    <path d="M220 160 C300 230, 340 230, 380 200" stroke="#6d829b" stroke-width="1.6" fill="none" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="400" y="20" width="480" height="50" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="640" y="52" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Replicas crashed?</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="400" y="82" width="480" height="50" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="640" y="114" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Network slow?</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="400" y="144" width="480" height="50" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="640" y="176" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Partitioned but alive?</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="400" y="206" width="480" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="640" y="238" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Already elected a new primary?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Primary⁩ قدیمی نمی‌تواند مطمئن بداند چه اتفاقی افتاده. سکوت بقیه می‌تواند یعنی ⁨replica⁩ها کرش کرده‌اند، شبکه کند است، نودها زنده‌اند ولی پشت پارتیشن گیر کرده‌اند، یا حتی یک ⁨primary⁩ جدید انتخاب شده است.

بدون رأی اکثریت، ⁨lease⁩، یا ⁨fencing⁩، «به دیگران نمی‌رسم» دلیل کافی برای ادامه‌ی نقش رهبر نیست. یکی از اشتباه‌های رایج همین است: اعتماد صرف به ⁨heartbeat⁩ و ⁨timeout⁩. تایم‌اوت ثابت نمی‌کند نود مرده است—فقط می‌گوید فعلاً پاسخی ندیده‌اید.

</div>
-->

---
layout: default
class: sc
section: Where
---

<div class="sc-kicker">Where It Shows Up</div>

# Where Split-Brain Appears

<div class="sc-lead">Same bug pattern: <b>two actors</b> making decisions that require <b>one owner</b>.</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s">
    <div class="sc-card-title">Primary-replica DB</div>
    <div class="sc-card-sub">Old primary + promoted replica both accept writes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s">
    <div class="sc-card-title">Distributed scheduler</div>
    <div class="sc-card-sub">Two schedulers run the same job</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s">
    <div class="sc-card-title">Queue consumer group</div>
    <div class="sc-card-sub">Two consumers claim the same partition</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s">
    <div class="sc-card-title">Distributed lock</div>
    <div class="sc-card-sub">Two clients believe they hold it</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s">
    <div class="sc-card-title">Cluster manager</div>
    <div class="sc-card-sub">Two controllers change membership / routing</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s">
    <div class="sc-card-title">Shared-storage HA</div>
    <div class="sc-card-sub">Two nodes mount and write the same disk</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Split-brain⁩ فقط مال دیتابیس نیست. در ⁨primary-replica DB⁩ ممکن است ⁨primary⁩ قدیمی و ⁨replica⁩ ارتقایافته هر دو نوشتن بپذیرند. در زمان‌بند توزیع‌شده دو زمان‌بند همان ⁨job⁩ را اجرا کنند. در گروه مصرف‌کننده‌ی صف، دو مصرف‌کننده فکر کنند مالک همان پارتیشن‌اند. در قفل توزیع‌شده دو کلاینت باور کنند قفل دست آن‌هاست. در مدیر کلاستر دو کنترلر عضویت یا مسیریابی را عوض کنند. در کلاستر ⁨HA⁩ با ذخیره‌سازی مشترک، دو نود همان دیسک را ⁨mount⁩ کنند و بنویسند.

الگوی مشترک یکی است: دو بازیگر تصمیم‌هایی می‌گیرند که باید یک مالک داشته باشند.

</div>
-->

---
layout: default
class: sc
section: Majority
---

<div class="sc-kicker">Prevention 1</div>

# Majority-Based Leadership

<div class="sc-lead">Only a majority of voting members can elect or keep a leader · <b>floor(N/2) + 1</b>.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="16" width="420" height="170" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="240" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">5 VOTERS · MAJORITY SIDE (3)</text>
    <circle cx="100" cy="110" r="26" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="2.2" /><text x="100" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">1</text>
    <circle cx="180" cy="110" r="26" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="2.2" /><text x="180" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">2</text>
    <circle cx="260" cy="110" r="26" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="2.2" /><text x="260" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">3</text>
    <rect x="310" y="88" width="120" height="44" rx="10" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="370" y="116" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">LEADER OK</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="460" y1="100" x2="500" y2="100" stroke="#f87171" stroke-width="2.5" stroke-dasharray="5 4" />
    <path d="M472 90 L488 110 M488 90 L472 110" stroke="#f87171" stroke-width="2.2" stroke-linecap="round" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="520" y="16" width="370" height="170" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="705" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">MINORITY SIDE (2)</text>
    <circle cx="620" cy="110" r="26" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2.2" /><text x="620" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">4</text>
    <circle cx="700" cy="110" r="26" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2.2" /><text x="700" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">5</text>
    <rect x="760" y="88" width="110" height="44" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="815" y="116" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">NO LEADER</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="205" width="760" height="40" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="231" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">3 nodes → 2 votes (tolerate 1) · 5 → 3 (tolerate 2) · 7 → 4 (tolerate 3)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در رهبری مبتنی بر اکثریت، یک نود فقط وقتی می‌تواند رهبر شود یا بماند که با اکثریت اعضای رأی‌دهنده ارتباط داشته باشد. دو پارتیشن مختلف نمی‌توانند هم‌زمان هر دو اکثریت داشته باشند؛ پس حداکثر یک پارتیشن می‌تواند رهبر معتبر انتخاب کند.

برای ⁨N⁩ نود رأی‌دهنده، اکثریت برابر است با ⁨floor(N/2) + 1⁩: سه نود به دو رأی نیاز دارند و یک شکست را تحمل می‌کنند؛ پنج نود به سه رأی و دو شکست؛ هفت نود به چهار رأی و سه شکست. این ایده‌ی مرکزی پشت ⁨Raft⁩ و ⁨Paxos⁩ است: انتخاب رهبر و نوشتن‌های ⁨commit⁩شده به توافق اکثریت نیاز دارند.

</div>
-->

---
layout: default
class: sc
section: Majority Limits
---

<div class="sc-kicker">Prevention 1 · Limits</div>

# What Majority Voting Does and Does Not Solve

<div class="sc-lead">Foundation, not a complete solution — production often adds fencing and tokens.</div>

<table class="sc-table mt-3">
  <thead>
    <tr>
      <th class="up" style="width:42%">Prevents</th>
      <th class="out">Does not solve alone</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="up">Two valid leaders at once</td>
      <td class="out">Minority partition unavailable for writes</td>
    </tr>
    <tr>
      <td class="up">Competing majority elections</td>
      <td class="out">Slow / overloaded node → unwanted election</td>
    </tr>
    <tr>
      <td class="up">Split with two majorities</td>
      <td class="out">Misconfigured membership breaks the math</td>
    </tr>
    <tr>
      <td class="up">Local “I’m alone → I’m leader”</td>
      <td class="out">External writers outside the consensus path</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

رأی اکثریت از دو رهبر معتبر هم‌زمان جلوگیری می‌کند—و این پایه‌ی خیلی مهمی است. اما همه‌ی مسائل عملیاتی را حل نمی‌کند: پارتیشن اقلیت برای نوشتن در دسترس نیست؛ یک نود کند یا تحت‌فشار می‌تواند انتخاب رهبر ناخواسته راه بیندازد؛ عضویت نادرست کلاستر ریاضی اکثریت را خراب می‌کند؛ و سیستم‌های خارجی که خارج از مسیر ⁨consensus⁩ می‌نویسند همچنان باید رهبر قدیمی را رد کنند.

سیستم‌های واقعی اغلب ⁨fencing⁩ و ⁨token⁩ را به‌عنوان لایه‌ی محافظ اضافه می‌کنند. اکثریت لازم است، کافی برای همه‌ی سناریوها نیست.

</div>
-->

---
layout: default
class: sc
section: Leases
---

<div class="sc-kicker">Prevention 2</div>

# Leader Leases

<div class="sc-lead">Time-limited permission to act as leader · must renew before expiry; else stop accepting writes.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="800" letter-spacing="1">LEASE TIMELINE</text>
    <line x1="60" y1="90" x2="860" y2="90" stroke="#2a3f5c" stroke-width="3" />
    <rect x="60" y="70" width="320" height="40" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="220" y="96" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Lease valid · renew OK</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="380" y="70" width="160" height="40" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-dasharray="4 3" />
    <text x="460" y="96" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Renew fails</text>
    <text x="460" y="50" text-anchor="middle" fill="#f87171" style="font-size:11px" font-weight="700">partition</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="540" y="70" width="100" height="40" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="590" y="96" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Expires</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="660" y="70" width="200" height="40" rx="8" fill="rgba(16,27,43,0.92)" stroke="#fb7185" />
    <text x="760" y="96" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Stop writes</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="100" y="150" width="720" height="80" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">Leadership expires automatically</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Old leader need not know who replaced it — only that its lease is invalid</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Lease⁩ یک اجازه‌ی زمان‌محدود برای ایفای نقش رهبر است. رهبر باید قبل از انقضا آن را تمدید کند؛ اگر نتواند، باید نوشتن را متوقف کند. فایده‌ی بزرگ این است که رهبری خودش منقضی می‌شود: رهبر قدیمی لازم نیست بداند چه کسی جایش را گرفته—فقط باید بداند ⁨lease⁩ دیگر معتبر نیست.

این دقیقاً جایی کمک می‌کند که پارتیشن یا سکوت شبکه تشخیص را مبهم کرده. به‌جای حدس زدن وضعیت دیگران، زمان اجازه‌ی محلی تمام می‌شود و رهبر باید عقب بکشد.

</div>
-->

---
layout: default
class: sc
section: Lease Caveats
---

<div class="sc-kicker">Prevention 2 · Caveats</div>

# Lease Caveats

<div class="sc-lead">A safe lease implementation must be conservative: <b>if in doubt, step down</b>.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="460" :y="120" :scale="0.7" label="Leader" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="30" width="220" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="150" y="72" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Slow clock</text>
    <path d="M200 100 L420 125" stroke="#6d829b" stroke-width="1.4" fill="none" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="660" y="30" width="220" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="770" y="72" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">GC pause past expiry</text>
    <path d="M720 100 L500 125" stroke="#6d829b" stroke-width="1.4" fill="none" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="40" y="170" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="150" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Late / duplicated</text>
    <text x="150" y="220" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">renewals</text>
    <path d="M200 170 L420 140" stroke="#6d829b" stroke-width="1.4" fill="none" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="660" y="170" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Clients with old</text>
    <text x="770" y="220" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">routing still write</text>
    <path d="M720 170 L500 140" stroke="#6d829b" stroke-width="1.4" fill="none" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Lease⁩ هم بدون دقت خطرناک است. ساعت کند می‌تواند رهبر را قانع کند که هنوز وقت دارد. یک توقف طولانی پردازش—مثلاً ⁨GC⁩ طولانی—ممکن است از انقضا رد شود و فرایند طوری از سر بگیرد که انگار هیچ‌چیز نشده. پاسخ‌های تمدید ممکن است دیر برسند یا تکراری شوند. کلاینت‌هایی با مسیریابی قدیمی ممکن است بعد از از دست رفتن اجازه، همچنان به رهبر قدیمی بنویسند.

قانون امن از منبع این است: محافظه‌کار باشید؛ اگر شک دارید، رهبر کنار بکشد. فرض نکنید ⁨lease⁩ به‌تنهایی، بدون دقت روی ساعت‌ها و توقف‌ها، همیشه کافی است.

</div>
-->

---
layout: default
class: sc
section: Fencing
---

<div class="sc-kicker">Prevention 3</div>

# Fencing

<div class="sc-lead">Fencing changes the environment so the old leader cannot do damage.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="280" height="200" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="170" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">STORAGE</text>
    <text x="170" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Remove write ability</text>
    <text x="170" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SCSI reservation</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Volume detach</text>
    <text x="170" y="195" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Not optional for shared disk</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="330" y="20" width="280" height="200" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="470" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">NETWORK</text>
    <text x="470" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Block serving traffic</text>
    <text x="470" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Switch ACL</text>
    <text x="470" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">LB removal</text>
    <text x="470" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cut client path</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="630" y="20" width="260" height="200" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="760" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">POWER</text>
    <text x="760" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Power off / reboot</text>
    <text x="760" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">IPMI · iLO</text>
    <text x="760" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cloud instance stop</text>
    <text x="760" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Hard isolation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Fencing⁩ محیط را طوری عوض می‌کند که رهبر قدیمی نتواند آسیب بزند—چون یک نود ممکن است درباره‌ی نقش خودش اشتباه کند: پارتیشن‌شده، متوقف‌شده، باگ‌دار، یا بی‌خبر از جایگزینی.

سه شکل رایج: ⁨storage fencing⁩ توانایی نوشتن روی ذخیره‌سازی مشترک را می‌گیرد—مثل ⁨SCSI reservation⁩ یا جدا کردن ⁨volume⁩. ⁨Network fencing⁩ مسیر ترافیک را می‌بندد—⁨ACL⁩ سوئیچ یا حذف از ⁨load balancer⁩. ⁨Power fencing⁩ نود را خاموش یا ری‌استارت می‌کند—⁨IPMI⁩، ⁨iLO⁩، یا توقف اینستنس ابری.

برای سیستم‌های ذخیره‌سازی مشترک، ⁨fencing⁩ اختیاری نیست: اگر دو نود هم‌زمان همان دیسک را بنویسند، فایل‌سیستم یا دیتابیس خیلی سریع خراب می‌شود.

</div>
-->

---
layout: default
class: sc
section: STONITH
---

<div class="sc-kicker">Prevention 3 · STONITH</div>

# STONITH: Fence Before Promoting

<div class="sc-lead"><b>Shoot The Other Node In The Head</b> — confirm the old primary cannot still write.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="80" width="150" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="95" y="122" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Failover needed</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="180" :y1="115" :x2="220" :y2="115" color="#6d829b" :width="2" />
    <rect x="230" y="80" width="160" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="310" y="112" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Fence old</text>
    <text x="310" y="132" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">primary</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="400" :y1="115" :x2="440" :y2="115" color="#6d829b" :width="2" />
    <rect x="450" y="70" width="170" height="90" rx="12" fill="rgba(16,27,43,0.92)" stroke="#f4c14a" />
    <text x="535" y="108" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Fencing</text>
    <text x="535" y="130" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">confirmed?</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <path d="M620 90 H660" stroke="#34d399" stroke-width="2" />
    <text x="640" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">yes</text>
    <rect x="670" y="55" width="220" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="780" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Promote standby</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <path d="M620 140 H660" stroke="#fb7185" stroke-width="2" />
    <text x="640" y="160" text-anchor="middle" fill="#fecaca" style="font-size:11px">no</text>
    <rect x="670" y="140" width="220" height="55" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="780" y="173" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Do not promote</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨STONITH⁩ مخفف جمله‌ای صریح است: ⁨Shoot The Other Node In The Head⁩. ایده‌اش این است که قبل از اینکه ⁨standby⁩ ⁨primary⁩ شود، مطمئن شوید ⁨primary⁩ قدیمی دیگر نمی‌تواند بنویسد. جریان درست: نیاز به ⁨failover⁩ → ⁨fence⁩ کردن قدیمی → تأیید موفقیت ⁨fencing⁩ → فقط بعد از آن ارتقا. اگر ⁨fencing⁩ تأیید نشد، ارتقا نکنید.

اشتباه رایج: ارتقای ⁨replica⁩ قبل از ⁨fencing⁩ ⁨primary⁩ قدیمی. در ابر، معادل‌ها عوض می‌شوند—توقف اینستنس، جدا کردن ⁨volume⁩، لغو ⁨lease⁩، یا حذف از مسیریابی—ولی نیاز ایمنی یکی است: رهبر قدیمی باید اجازه‌ی نوشتن را از دست بدهد.

</div>
-->

---
layout: default
class: sc
section: Tokens
---

<div class="sc-kicker">Prevention 4</div>

# Fencing Tokens

<div class="sc-lead">Token increases on each leadership grant · every write includes it · storage rejects older tokens.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="180" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="180" y="65" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">OLD LEADER</text>
    <text x="180" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">write · token = 7</text>
    <ScArrow :x1="180" :y1="125" :x2="180" :y2="155" color="#fb7185" :width="2" />
    <rect x="90" y="160" width="180" height="36" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="180" y="183" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">REJECTED</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="360" y="70" width="200" height="100" rx="14" fill="rgba(16,27,43,0.95)" stroke="#2a3f5c" />
    <text x="460" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="800">STORAGE</text>
    <text x="460" y="140" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">highest = 8</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="600" y="30" width="280" height="180" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="740" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">NEW LEADER</text>
    <text x="740" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">write · token = 8</text>
    <ScArrow :x1="740" :y1="125" :x2="740" :y2="155" color="#34d399" :width="2" />
    <rect x="650" y="160" width="180" height="36" rx="10" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="740" y="183" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">ACCEPTED</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر بار رهبری اعطا می‌شود، رهبر یک شماره‌ی ⁨token⁩ می‌گیرد که فقط رو به بالا می‌رود. هر نوشتن این ⁨token⁩ را همراه دارد؛ لایه‌ی ذخیره‌سازی بالاترین ⁨token⁩ پذیرفته‌شده را به یاد می‌سپارد و نوشتن با ⁨token⁩ قدیمی‌تر را رد می‌کند.

این برای پیام‌های تأخیری و فرایندهای متوقف‌شده عالی است: حتی اگر رهبر قدیمی بعداً بیدار شود و بنویسد، ذخیره‌سازی ردش می‌کند. یک شرط حیاتی: منبعی که نوشتن را دریافت می‌کند باید ⁨token⁩ را اعمال کند. بررسی فقط سمت کلاینت ⁨fencing⁩ نیست. اشتباه رایج همین است: صدور ⁨token⁩ بدون اعمال آن جایی که نوشتن واقعاً فرود می‌آید.

</div>
-->

---
layout: default
class: sc
section: Witness
---

<div class="sc-kicker">Prevention 5</div>

# Witness Nodes

<div class="sc-lead">A witness breaks ties without storing the full dataset.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="180" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="230" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">2-NODE · 1–1 SPLIT</text>
    <ScGlyph kind="app" :x="130" :y="130" :scale="0.55" label="A" :labelSize="12" />
    <line x1="180" y1="130" x2="260" y2="130" stroke="#f87171" stroke-width="2.2" stroke-dasharray="5 4" />
    <ScGlyph kind="app" :x="330" :y="130" :scale="0.55" label="B" :labelSize="12" />
    <text x="230" y="190" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">No majority · no safe tie-breaker</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="460" y="30" width="420" height="180" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="670" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">+ WITNESS → 2–1 DECISION</text>
    <ScGlyph kind="app" :x="540" :y="120" :scale="0.5" label="A" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="670" :y="120" :scale="0.42" label="W" :labelSize="11" />
    <ScGlyph kind="app" :x="800" :y="120" :scale="0.5" label="B" :labelSize="11" state="dim" />
    <path d="M565 120 H645" stroke="#34d399" stroke-width="1.8" fill="none" />
    <line x1="695" y1="120" x2="775" y2="120" stroke="#f87171" stroke-width="2" stroke-dasharray="4 3" />
    <text x="670" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">3 voters · majority without full replica</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Witness⁩ یک رأی‌دهنده‌ی سبک است برای شکستن تساوی. در کلاستر دو‌نودی، شکاف ۱–۱ اکثریت ندارد؛ اضافه‌کردن ⁨witness⁩ سه عضو رأی‌دهنده می‌سازد بدون اینکه یک ⁨replica⁩ کامل داده اضافه کند. حالا یک طرف می‌تواند ۲–۱ شود و تصمیم بگیرد.

اما ⁨witness⁩ جایگزین ⁨fencing⁩ نیست. اگر ⁨primary⁩ قدیمی بعد از باختن رأی هنوز جایی بتواند بنویسد، همچنان به راهی برای متوقف کردنش نیاز دارید. اشتباه رایج: کلاستر دو‌نودی بدون ⁨witness⁩—در شکاف ۱–۱ هیچ شکننده‌ی امن تساوی ندارید.

</div>
-->

---
layout: default
class: sc
section: Detection
---

<div class="sc-kicker">Detection</div>

# Detecting Split-Brain

<div class="sc-lead">Monitoring still matters — bugs, manual failovers, and incomplete fencing still create symptoms.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="380" height="210" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="230" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">CLEAREST SIGNAL</text>
    <text x="230" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Multiple leaders</text>
    <text x="230" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">advertised at once</text>
    <text x="230" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same role · same responsibility</text>
    <rect x="100" y="200" width="260" height="16" rx="8" fill="rgba(251,113,133,0.35)" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="460" y="20" width="420" height="210" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="670" y="52" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">SOFTER SIGNALS</text>
    <text x="490" y="90" fill="#d5e0ee" style="font-size:13px">Frequent elections / lease changes</text>
    <text x="490" y="120" fill="#d5e0ee" style="font-size:13px">Rejects of old fencing tokens</text>
    <text x="490" y="150" fill="#d5e0ee" style="font-size:13px">Drifting logs across nodes</text>
    <text x="490" y="180" fill="#d5e0ee" style="font-size:13px">Conflict spikes after failover</text>
    <text x="490" y="210" fill="#d5e0ee" style="font-size:13px">Duplicate job execution</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حتی با پیشگیری، پایش لازم است—چون باگ پیکربندی، ⁨failover⁩ دستی، و ⁨fencing⁩ ناقص هنوز می‌توانند علائم بسازند. روشن‌ترین سیگنال این است که بیش از یک نود هم‌زمان نقش رهبر یکسان را تبلیغ کند.

سیگنال‌های نرم‌تر: انتخاب رهبر یا تعویض ⁨lease⁩ مکرر؛ رد شدن ⁨token⁩های قدیمی در ذخیره‌سازی یا سرویس‌های خارجی؛ لاگ‌هایی که بین نودها از هم فاصله می‌گیرند؛ اوج‌گرفتن تعارض‌های تکثیر بعد از پارتیشن یا ⁨failover⁩؛ و اجرای تکراری همان ⁨job⁩. هشدارها باید ⁨shard⁩، منبع، نقش رهبر، یا مالک ⁨job⁩ را مشخص کنند—نه فقط بگویند «کلاستر ناسالم است». بدون آلارم دقیق، بازیابی ⁨split-brain⁩ خیلی سخت‌تر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Recovery</div>

# Recovery: The Careful Sequence

<div class="sc-lead">Do not reconnect everything and hope replication fixes it.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="10" y="40" width="105" height="70" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="62" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">1 Stop</text>
    <text x="62" y="90" text-anchor="middle" fill="#fecaca" style="font-size:10px">damage</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="125" y="40" width="105" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="177" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">2 Choose</text>
    <text x="177" y="90" text-anchor="middle" fill="#fde68a" style="font-size:10px">truth</text>
  </g>
  <g class="sc-in" style="--d:.11s">
    <rect x="240" y="40" width="105" height="70" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="292" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">3 Preserve</text>
    <text x="292" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:10px">evidence</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="355" y="40" width="105" height="70" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="407" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="800">4 Compare</text>
    <text x="407" y="90" text-anchor="middle" fill="#ddd6fe" style="font-size:10px">histories</text>
  </g>
  <g class="sc-in" style="--d:.17s">
    <rect x="470" y="40" width="105" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="522" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">5 Classify</text>
    <text x="522" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:10px">conflicts</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="585" y="40" width="105" height="70" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="637" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">6 Repair</text>
    <text x="637" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:10px">/ compensate</text>
  </g>
  <g class="sc-in" style="--d:.23s">
    <rect x="700" y="40" width="100" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">7 Rejoin</text>
    <text x="750" y="90" text-anchor="middle" fill="#fde68a" style="font-size:10px">carefully</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="810" y="40" width="100" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="860" y="70" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">8 Fix</text>
    <text x="860" y="90" text-anchor="middle" fill="#fecaca" style="font-size:10px">the cause</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="150" width="760" height="80" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">Freeze writes · pick trusted history · keep logs · compare · classify</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Then repair · catch up before traffic · close the failover / fencing gap</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بازیابی باید دقیق باشد. اول آسیب را متوقف کنید: نوشتن را فریز کنید یا یک طرف را ایزوله کنید. منبع حقیقت را انتخاب کنید—کدام رهبر، لاگ، یا اکثریت قابل‌اعتماد است. شواهد را حفظ کنید: لاگ‌ها، ⁨WAL⁩، ⁨binlog⁩، رویدادهای ممیزی، ⁨snapshot⁩. تاریخچه‌ها را مقایسه کنید و نوشتن‌های هر طرف را پیدا کنید. تعارض‌ها را طبقه‌بندی کنید: قابل‌ادغام در برابر ناامن. بعد تعمیر یا جبران کنید؛ نودهای عقب‌مانده را قبل از سرویس ترافیک ⁨catch up⁩ کنید؛ و علت را درست کنید—شکاف ⁨failover⁩، رأی اکثریت، ⁨fencing⁩، یا پایش.

هرگز همه‌چیز را دوباره وصل نکنید به امید اینکه تکثیر خودش درستش کند. تاریخچه‌های مستقل ممکن است نوشتن‌های متعارضِ معتبر داشته باشند.

</div>
-->

---
layout: default
class: sc
section: Data Match
---

<div class="sc-kicker">Recovery · Data</div>

# Recovery Must Match the Data

<div class="sc-lead">Best: never need it · Second best: logs that survive crashes + retry-safe operations.</div>

<table class="sc-table mt-2">
  <thead>
    <tr>
      <th style="width:32%">Data type</th>
      <th>Recovery approach</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Audit events</td>
      <td>Deduplicate by event ID · replay in safe order</td>
    </tr>
    <tr>
      <td>Cart items</td>
      <td>Merge if business rules allow</td>
    </tr>
    <tr>
      <td>Account balances</td>
      <td>Rebuild from ledger entries — never guess from final balances</td>
    </tr>
    <tr>
      <td>Unique usernames</td>
      <td>Choose a winner · repair path for the other user</td>
    </tr>
    <tr>
      <td>Payments / emails</td>
      <td>Check with provider or undo with a compensating action</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

بازیابی باید با نوع داده جور باشد. رویدادهای ممیزیِ فقط‌الحاقی را می‌توان با شناسه‌ی رویداد تکراری‌زدایی کرد و با ترتیب امن بازپخش کرد. اقلام سبد خرید را اگر قوانین اجازه دهند می‌توان ادغام کرد. موجودی حساب را باید از ورودی‌های دفتر بازسازی کرد—هرگز از موجودی نهایی هیچ‌کدام از طرف‌ها حدس نزنید. برای نام کاربری یکتا باید برنده انتخاب شود و مسیر تعمیر برای کاربر دیگر تعریف شود. اثرات جانبی خارجی مثل پرداخت یا ایمیل را باید با ارائه‌دهنده‌ی خارجی چک کرد یا با عمل جبرانی خنثی کرد.

بهترین نتیجه این است که اصلاً به بازیابی نیاز نباشد چون ⁨split-brain⁩ پیشگیری شده. دومین بهترین، فرایندی مبتنی بر لاگ‌هایی است که از کرش جان سالم به در می‌برند و عملیاتی که بازآزمایی‌شان امن است.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Availability</div>

# The Availability Trade-Off

<div class="sc-lead">Prevention usually means some writes stop during failures — choose by the rule you protect.</div>

<table class="sc-table mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th style="width:28%">Choice</th>
      <th class="up" style="width:36%">Benefit</th>
      <th class="out">Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Require majority</td>
      <td class="up">No competing leaders</td>
      <td class="out">Minority cannot write</td>
    </tr>
    <tr>
      <td>Use leases</td>
      <td class="up">Old leadership expires</td>
      <td class="out">Careful timing & renewals</td>
    </tr>
    <tr>
      <td>Fence before promote</td>
      <td class="up">Old primary cannot write</td>
      <td class="out">Failover waits / may fail</td>
    </tr>
    <tr>
      <td>Use fencing tokens</td>
      <td class="up">Storage rejects old writes</td>
      <td class="out">Every writer must enforce</td>
    </tr>
    <tr>
      <td>Allow both sides to write</td>
      <td class="up">Writes stay available</td>
      <td class="out">Conflicts may break rules</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

پیشگیری از ⁨split-brain⁩ معمولاً یعنی در شکست‌ها بخشی از سیستم نوشتن را متوقف کند. اکثریت مانع رهبرهای رقیب می‌شود، ولی اقلیت نمی‌تواند بنویسد. ⁨Lease⁩ رهبری قدیمی را محدود می‌کند، ولی زمان‌بندی و تمدید دقیق می‌خواهد. ⁨Fence⁩ قبل از ارتقا جلوی نوشتن ⁨primary⁩ قدیمی را می‌گیرد، ولی ⁨failover⁩ ممکن است منتظر بماند یا اگر ⁨fencing⁩ تأیید نشود شکست بخورد. ⁨Token⁩ نوشتن‌های قدیمی را در ذخیره‌سازی می‌بندد، ولی هر نویسنده باید آن را اعمال کند. اجازه‌ی نوشتن به هر دو طرف دسترسی را نگه می‌دارد، اما حل تعارض می‌خواهد و ممکن است قوانین کسب‌وکار را بشکند.

انتخاب درست به قانونی که محافظت می‌کنید بستگی دارد: دفتر پرداخت معمولاً باید نوشتن را متوقف کند؛ شمارنده‌ی واکنش اجتماعی شاید بتواند بنویسد و بعداً آشتی کند؛ اجرای تکراری یک ⁨job⁩ بسته به این‌که دو بار اجرا شدنش امن است یا نه، قابل‌قبول یا غیرقابل‌قبول است.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Make Sure the Old Leader Cannot Still Write

<div class="sc-lead">Before a new leader starts writing, make sure the old leader cannot still write.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="860" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="62" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Prevention: majority · leases · fencing · tokens · witnesses</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="30" y="110" width="410" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="235" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Monitoring still needed</text>
    <text x="235" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">bugs · manual failover · incomplete fence</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="460" y="110" width="430" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="675" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Guiding rule</text>
    <text x="675" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Fence / expire / reject the old writer first</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨split-brain⁩ یعنی دو مالک برای یک مسئولیت. خطرش شکستن قوانین کسب‌وکار است، نه فقط دو ⁨replica⁩ روشن. پیشگیری روی اکثریت، ⁨lease⁩، ⁨fencing⁩، ⁨token⁩، و ⁨witness⁩ بنا می‌شود—و هیچ‌کدام به‌تنهایی برای همه‌ی سیستم‌ها کافی نیست. پایش همچنان لازم است.

اشتباه‌های رایج را به‌خاطر بسپارید: ارتقا قبل از ⁨fencing⁩، اعتماد صرف به ⁨heartbeat⁩، کلاستر دو‌نودی بدون ⁨witness⁩، ⁨lease⁩ بدون دقت ساعت، ⁨token⁩ بدون اعمال در مقصد نوشتن، و بازیابی به‌عنوان فقط ⁨catch-up⁩ تکثیر.

قانون راهنما ساده و سخت‌گیرانه است: قبل از اینکه رهبر جدید شروع به نوشتن کند، مطمئن شوید رهبر قدیمی دیگر نمی‌تواند بنویسد. از همراهی‌تان تا پایان ممنونم. موفق باشید.

</div>
-->
