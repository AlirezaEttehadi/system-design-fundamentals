---
theme: default
title: Logical Clocks in Distributed Systems
info: |
  Logical Clocks in Distributed Systems — System Design Fundamentals, Session 101.
  A Persian-narrated educational video covering physical versus logical time,
  happens-before, concurrency, partial versus total order, the clock condition,
  message-carried ordering, Lamport timestamps, vector clocks, hybrid logical
  clocks, applications, and common misunderstandings.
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
  ogTitle: Logical Clocks in Distributed Systems
  ogDescription: Reasoning about cause and effect across machines
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 101</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Logical Clocks<br>in Distributed Systems</h1>
<div class="mt-4 text-xl muted leading-snug">Reasoning about cause and effect<br>across machines</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="100" :scale="0.55" label="Process A" :labelSize="12" />
    <circle cx="90" cy="40" r="18" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="90" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">A</text>
    <text x="90" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">physical time?</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScGlyph kind="app" :x="370" :y="220" :scale="0.55" label="Process B" :labelSize="12" />
    <circle cx="370" cy="160" r="18" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="370" y="165" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">B</text>
    <text x="370" y="285" text-anchor="middle" fill="#93a6bd" style="font-size:11px">what caused this?</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="120" :y1="95" :x2="340" :y2="165" color="#a78bfa" :width="2.8" />
    <rect x="160" y="100" width="140" height="32" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="230" y="121" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">cause → effect</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="70" y="290" width="200" height="26" rx="8" fill="rgba(94,234,212,0.1)" stroke="rgba(94,234,212,0.35)" />
    <text x="170" y="308" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Physical clocks: when?</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و یکم از System Design Fundamentals. امروز می‌خوایم راجع به Logical Clocks in Distributed Systems حرف بزنیم. ساعت‌های منطقی توی سیستم‌های توزیع‌شده.

ساعت فیزیکی می‌پرسه: این رویداد چه زمانی رخ داد؟ ساعت منطقی سؤال دیگه‌ای می‌پرسه: چه چیزی می‌تونسته علت این رویداد باشه؟ خیلی از مسئله‌های سیستم توزیع‌شده کمتر درباره‌ی تقویمن و بیشتر درباره‌ی ترتیب و وابستگی.

توی جلسه‌ی قبل دیدیم که ساعت ماشین‌ها همگام نیست و ممکنه اختلاف داشته باشه. امروز می‌بینیم وقتی ترتیب علّی مهمه، چطور با زمان منطقی درباره‌ی علت و معلول استدلال می‌کنیم. بذارید از همین تمایز شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Logical Clocks: Cause and Effect

<div class="sc-lead">Two questions look similar — they solve different problems.</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem 1.15rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Physical clocks</div>
    <div class="sc-card-sub" style="font-size:1.05rem; margin-top:0.55rem; line-height:1.4">What time did this happen?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem 1.15rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Logical clocks</div>
    <div class="sc-card-sub" style="font-size:1.05rem; margin-top:0.55rem; line-height:1.4">What could have caused this event?</div>
  </div>
</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <line x1="80" y1="70" x2="840" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="200" cy="70" r="14" fill="#5eead4" />
    <text x="200" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">A</text>
    <circle cx="520" cy="70" r="14" fill="#f4c14a" />
    <text x="520" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">B</text>
    <ScArrow :x1="220" :y1="70" :x2="500" :y2="70" color="#a78bfa" :width="2.6" />
    <text x="360" y="50" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">influence path</text>
    <text x="80" y="40" fill="#93a6bd" style="font-size:12px">Process timeline</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمایزی که ساعت منطقی رو توجیه می‌کنه همینه. ساعت فیزیکی می‌گه تقریباً چه زمانی رخ داد. ساعت منطقی می‌گه چه رویدادی می‌تونسته روی رویداد دیگه اثر گذاشته باشه.

توی سیستم توزیع‌شده، ماشین‌ها ساعت‌های مستقل دارن و این ساعت‌ها دقیقاً یکی نیستن. بنابراین خیلی از مشکل‌ها، قبل از اینکه سؤال تقویم باشن، سؤال ترتیب و وابستگی‌ان. توی اسلاید بعدی چند سؤال مشخص می‌بینیم که ترتیب رویدادها براشون حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Why Order
---

<div class="sc-kicker">Why Order Matters</div>

# Why Event Order Matters

<div class="sc-lead">Correctness questions are often about dependency — not the wall clock.</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4; line-height:1.3">Did this read happen after the write?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a; line-height:1.3">Did this update know about the previous update?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe; line-height:1.3">Did the receiver get the message after it was sent?</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <text x="80" y="36" fill="#93a6bd" style="font-size:13px" font-weight="700">Sender</text>
    <line x1="80" y1="70" x2="420" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="160" cy="70" r="12" fill="#5eead4" />
    <text x="160" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">send</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <text x="520" y="36" fill="#93a6bd" style="font-size:13px" font-weight="700">Receiver</text>
    <line x1="520" y1="70" x2="860" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="760" cy="70" r="12" fill="#f4c14a" />
    <text x="760" y="100" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">receive</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :x1="175" :y1="70" :x2="745" :y2="70" color="#a78bfa" :width="2.5" />
    <text x="460" y="52" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">message</text>
    <rect x="250" y="125" width="420" height="36" rx="10" fill="rgba(251,113,133,0.12)" stroke="rgba(251,113,133,0.4)" />
    <text x="460" y="149" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">unsynchronized clocks make wall time unreliable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این سه سؤال از منبع‌ان و نشون می‌دن چرا ترتیب رویداد مهمه. آیا این خوندن بعد از نوشتن رخ داده؟ آیا این به‌روزرسانی از به‌روزرسانی قبلی خبر داشته؟ آیا گیرنده پیام رو بعد از ارسال دریافت کرده؟

اگه فقط به برچسب زمانی فیزیکی تکیه کنیم، وقتی ساعت ماشین‌ها drift می‌کنه و با هم اختلاف داره، جواب قابل‌اعتماد نیست. ممکنه برچسب زمانیِ خوندن کوچک‌تر از نوشتن به نظر برسه، در حالی که واقعاً بعد از اون بوده. یا برعکس. به ابزار دیگه‌ای برای استدلال درباره‌ی ترتیب نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: Not Wall Time
---

<div class="sc-kicker">What a Timestamp Means</div>

# Logical Timestamps Are Not Time of Day

<div class="sc-lead">A logical value marks a place in ordering rules — not a physical unit of time.</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Wall clock</div>
    <div class="mt-4" style="font-family: var(--slidev-font-mono); font-size:2rem; color:#eaf0f8; text-align:center">10:42:17</div>
    <div class="sc-card-sub mt-3" style="text-align:center">seconds · minutes · calendar time</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Logical timestamp</div>
    <div class="mt-4" style="font-family: var(--slidev-font-mono); font-size:2rem; color:#eaf0f8; text-align:center">42</div>
    <div class="sc-card-sub mt-3" style="text-align:center">position in the system’s ordering rules</div>
  </div>
</div>

<div class="sc-chip gold sc-in mt-4" style="--d:.3s">A logical timestamp of 42 is not 42 seconds</div>

<!--
<div dir="rtl" lang="fa">

برچسب زمانی منطقی، ساعت روز نیست. اگه عدد منطقی ۴۲ ببینید، معناش چهل‌ودو ثانیه نیست. جایگاهی توی قاعده‌های ترتیبی سیستم رو نشون می‌ده.

این عدد اطلاعات ترتیب رو حمل می‌کنه، واحد فیزیکی زمان رو نه. برای لاگ خوانا، داشبورد، یا زمان روبه‌کاربر همچنان به ساعت wall-clock نیاز دارید. ساعت منطقی جایگزین اون نیست. سؤال دیگه‌ای رو جواب می‌ده.

</div>
-->

---
layout: default
class: sc
section: Happens-Before
---

<div class="sc-kicker">Causal Relation</div>

# Happens-Before

<div class="sc-lead"><b>A → B</b> means A could have influenced B.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <line x1="120" y1="120" x2="800" y2="120" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="260" cy="120" r="28" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="3" />
    <text x="260" y="128" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800">A</text>
    <text x="260" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:14px">earlier event</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <circle cx="660" cy="120" r="28" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="3" />
    <text x="660" y="128" text-anchor="middle" fill="#fde68a" style="font-size:22px" font-weight="800">B</text>
    <text x="660" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:14px">later event</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="300" :y1="120" :x2="620" :y2="120" color="#a78bfa" :width="3.2" />
    <rect x="380" y="55" width="160" height="40" rx="12" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" />
    <text x="460" y="81" text-anchor="middle" fill="#ddd6fe" style="font-size:18px" font-weight="800">A → B</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <text x="460" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:16px">A could have influenced B</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رابطه‌ی happens-before که توی منبع با Leslie Lamport مرتبطه، پایه‌ی استدلال علّیه. وقتی می‌نویسیم A → B، یعنی A می‌تونسته روی B اثر گذاشته باشه.

این نماد یه ترتیب سراسری برای همه‌ی رویدادها نمی‌سازه. فقط می‌گه برای این جفت، مسیر تأثیر ممکن وجود داره. کمی بعد می‌بینیم همه‌ی جفت‌ها قابل‌مقایسه نیستن. بعضی رویدادها هم‌زمانِ علّی‌ان، مرتب‌شده نیستن.

</div>
-->

---
layout: default
class: sc
section: Three Rules
---

<div class="sc-kicker">Definition</div>

# Three Rules Define Happens-Before

<div class="sc-lead">Local order · message order · chain rule.</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div v-click class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Local order</div>
    <div class="sc-card-sub" style="font-size:0.9rem; margin-top:0.45rem; line-height:1.35">Earlier event → later event in one process</div>
    <svg viewBox="0 0 220 70" class="sc-svg mt-2">
      <line x1="20" y1="35" x2="200" y2="35" stroke="#2a3f5c" stroke-width="2" />
      <circle cx="55" cy="35" r="10" fill="#5eead4" />
      <circle cx="165" cy="35" r="10" fill="#5eead4" />
      <text x="55" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px">e1</text>
      <text x="165" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px">e2</text>
      <path d="M70 35 H150" stroke="#a78bfa" stroke-width="2" fill="none" marker-end="url(#arrow)" />
    </svg>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Message order</div>
    <div class="sc-card-sub" style="font-size:0.9rem; margin-top:0.45rem; line-height:1.35">Send → receive</div>
    <svg viewBox="0 0 220 70" class="sc-svg mt-2">
      <line x1="20" y1="22" x2="100" y2="22" stroke="#2a3f5c" stroke-width="2" />
      <line x1="120" y1="52" x2="200" y2="52" stroke="#2a3f5c" stroke-width="2" />
      <circle cx="55" cy="22" r="9" fill="#f4c14a" />
      <circle cx="165" cy="52" r="9" fill="#f4c14a" />
      <path d="M60 28 L160 48" stroke="#a78bfa" stroke-width="2" fill="none" />
      <text x="55" y="12" text-anchor="middle" fill="#fde68a" style="font-size:10px">send</text>
      <text x="165" y="68" text-anchor="middle" fill="#fde68a" style="font-size:10px">recv</text>
    </svg>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1rem; color:#ddd6fe">Chain rule</div>
    <div class="sc-card-sub" style="font-size:0.9rem; margin-top:0.45rem; line-height:1.35">A → B and B → C, therefore A → C</div>
    <svg viewBox="0 0 220 70" class="sc-svg mt-2">
      <circle cx="40" cy="35" r="10" fill="#a78bfa" />
      <circle cx="110" cy="35" r="10" fill="#a78bfa" />
      <circle cx="180" cy="35" r="10" fill="#a78bfa" />
      <text x="40" y="40" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">A</text>
      <text x="110" y="40" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">B</text>
      <text x="180" y="40" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">C</text>
      <path d="M52 35 H98 M122 35 H168" stroke="#ddd6fe" stroke-width="2" fill="none" />
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه قاعده happens-before رو می‌سازن. اول، ترتیب محلی. توی یه فرایند، رویداد زودتر قبل از رویداد دیرتر اتفاق می‌افته. یعنی می‌تونه روی اون اثر بذاره.

دوم، ترتیب پیام. ارسال قبل از دریافته. گیرنده نمی‌تونه پیش از ارسال پیام از اون اثر بگیره. سوم، قاعده‌ی زنجیره. اگه A قبل از B و B قبل از C باشه، اون‌وقت A قبل از Cـه. تأثیر علّی می‌تونه از زنجیره‌ای از رویدادهای محلی و پیام‌ها عبور کنه.

</div>
-->

---
layout: default
class: sc
section: Concurrent
---

<div class="sc-kicker">No Causal Path</div>

# Concurrent Events

<div class="sc-lead"><b>A || B</b> — neither event could have influenced the other.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="120" y="36" fill="#99f6e4" style="font-size:14px" font-weight="700">Process P</text>
    <line x1="80" y1="80" x2="420" y2="80" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="220" cy="80" r="16" fill="#5eead4" />
    <text x="220" y="86" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">A</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="560" y="36" fill="#fde68a" style="font-size:14px" font-weight="700">Process Q</text>
    <line x1="500" y1="80" x2="840" y2="80" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="700" cy="80" r="16" fill="#f4c14a" />
    <text x="700" y="86" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">B</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="300" y="120" width="320" height="48" rx="12" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="460" y="150" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">A || B · no connecting message path</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="80" y="210" fill="#93a6bd" style="font-size:13px">Contrast — causal chain:</text>
    <line x1="80" y1="235" x2="300" y2="235" stroke="#2a3f5c" stroke-width="2" />
    <line x1="360" y1="235" x2="580" y2="235" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="140" cy="235" r="10" fill="#5eead4" />
    <circle cx="480" cy="235" r="10" fill="#f4c14a" />
    <ScArrow :x1="155" :y1="235" :x2="465" :y2="235" color="#34d399" :width="2.2" />
    <text x="310" y="220" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">A → B</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هم‌زمانی علّی یعنی بین دو رویداد مسیر علت و معلولی شناخته‌شده‌ای نیست. نه A می‌تونسته روی B اثر بذاره، نه برعکس. نماد A || B همین رو می‌گه.

این به‌معنای رخ دادن توی یه لحظه‌ی فیزیکی دقیق نیست. ممکنه ساعت دیواری یکی رو زودتر نشون بده، بدون اینکه علیت ثابت بشه. نبود مسیر پیام یا زنجیره‌ی تأثیر، هم‌زمانی منطقی می‌سازه. لزوماً تساوی زمان واقعی نیست.

</div>
-->

---
layout: default
class: sc
section: Partial Order
---

<div class="sc-kicker">Order Shape</div>

# Causal Order Is a Partial Order

<div class="sc-lead">Some pairs compare · concurrent pairs are incomparable.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="200" cy="70" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="200" y="76" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">A</text>
    <circle cx="360" cy="160" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="360" y="166" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">B</text>
    <circle cx="200" cy="230" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="200" y="236" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">C</text>
    <ScArrow :x1="215" :y1="90" :x2="345" :y2="145" color="#a78bfa" :width="2.4" />
    <ScArrow :x1="345" :y1="175" :x2="215" :y2="215" color="#a78bfa" :width="2.4" />
    <text x="290" y="100" fill="#ddd6fe" style="font-size:12px" font-weight="700">ordered</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <circle cx="620" cy="100" r="22" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="620" y="106" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">X</text>
    <circle cx="780" cy="200" r="22" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="780" y="206" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Y</text>
    <path d="M645 115 L755 185" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="6 5" fill="none" />
    <text x="720" y="130" fill="#fda4af" style="font-size:13px" font-weight="700">X || Y</text>
    <text x="700" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">incomparable</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="480" y="20" width="200" height="36" rx="10" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="580" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">partial order graph</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

happens-before یه ترتیب جزئی می‌سازه. بعضی جفت رویدادها از نظر علّی مرتب‌ان و قابل‌مقایسه‌ان. جفت‌های هم‌زمان قابل‌مقایسه نیستن.

یعنی علیت همه‌ی رویدادها رو روی یه خط واحد نمی‌چینه. بعضی‌ها زنجیره‌ی تأثیر دارن. بعضی‌ها نه. این تفاوت برای فهم ساعت‌های منطقی و بعداً برای تمایز ترتیب جزئی و ترتیب کامل حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Total Order
---

<div class="sc-kicker">Agreement Beyond Causality</div>

# A Total Order May Choose Concurrent Events

<div class="sc-lead">Causal order discovers dependency · a total order assigns every event one place.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="200" y="36" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Causal view</text>
    <circle cx="140" cy="110" r="20" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="140" y="116" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">A</text>
    <circle cx="260" cy="110" r="20" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="260" y="116" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">B</text>
    <path d="M165 110 H235" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" fill="none" />
    <text x="200" y="160" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">A || B</text>
    <text x="200" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no causal arrow</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="340" :y1="110" :x2="420" :y2="110" color="#f4c14a" :width="2.8" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="650" y="36" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">System-chosen sequence</text>
    <rect x="460" y="75" width="400" height="70" rx="14" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <circle cx="530" cy="110" r="18" fill="#5eead4" />
    <text x="530" y="116" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">A</text>
    <circle cx="650" cy="110" r="18" fill="#f4c14a" />
    <text x="650" y="116" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">B</text>
    <circle cx="770" cy="110" r="18" fill="#a78bfa" />
    <text x="770" y="116" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">C</text>
    <path d="M550 110 H630 M670 110 H750" stroke="#ddd6fe" stroke-width="2.2" fill="none" />
    <text x="650" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">one position for every event</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <text x="460" y="230" fill="#93a6bd" style="font-size:13px">Tie-breaker · leader · consensus may choose the order</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب علّی می‌گه چه چیزی می‌تونه به چه چیزی وابسته باشه. ترتیب کامل برای هر رویداد یه جایگاه می‌سازه. حتی اگه دو رویداد هم‌زمانِ علّی باشن.

سیستم‌هایی مثل لاگ تکراری، صف قفل، پارتیشن‌های جریان مرتب، و تاریخچه‌ی consensus اغلب به یه توالی نیاز دارن که نودها روش جمع بشن. وقتی رویدادهای هم‌زمان پشت‌سرهم قرار می‌گیرن، اون ترتیب رو سیستم انتخاب می‌کنه. از علیت کشف نمی‌شه. یه tie-breaker، رهبر، یا consensus ممکنه این انتخاب رو انجام بده.

</div>
-->

---
layout: default
class: sc
section: Right Clock
---

<div class="sc-kicker">Tool Choice</div>

# Choose the Right Kind of Clock

<div class="sc-lead">Match the question to the tool — logical clocks do not replace wall time.</div>

<div style="display:grid; grid-template-columns:1fr; gap:0.45rem; margin-top:0.6rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.9rem">
    <div style="font-size:1.02rem"><span style="color:#99f6e4; font-weight:700">Human or audit time</span> <span style="color:#6d829b">→</span> physical clock</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.9rem">
    <div style="font-size:1.02rem"><span style="color:#bae6fd; font-weight:700">Elapsed duration</span> <span style="color:#6d829b">→</span> monotonic clock</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.9rem">
    <div style="font-size:1.02rem"><span style="color:#fde68a; font-weight:700">Causal dependency</span> <span style="color:#6d829b">→</span> logical clock</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.9rem">
    <div style="font-size:1.02rem"><span style="color:#a7f3d0; font-weight:700">Concurrent update detection</span> <span style="color:#6d829b">→</span> vector clock or version vector</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.9rem">
    <div style="font-size:1.02rem"><span style="color:#ddd6fe; font-weight:700">Agreed order of committed writes</span> <span style="color:#6d829b">→</span> replicated log or consensus</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ساعت فیزیکی، ساعت یکنوا، و ساعت منطقی مسئله‌های متفاوتی رو حل می‌کنن. برای زمان انسانی یا ممیزی، ساعت فیزیکی. برای مدت سپری‌شده، ساعت یکنوا. برای وابستگی علّی، ساعت منطقی.

برای تشخیص به‌روزرسانی هم‌زمان، vector clock یا version vector. برای ترتیب نوشتن‌های commitشده که نودها روش جمع شدن، لاگ تکراری یا consensus. ساعت منطقی جایگزین برچسب wall-clock برای لاگ، داشبورد، یا زمان روبه‌کاربر نیست. ابزار درست رو برای سؤال درست انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Clock Condition
---

<div class="sc-kicker">Core Guarantee</div>

# The Clock Condition

<div class="sc-lead">If A → B, then timestamp(A) &lt; timestamp(B). The reverse is not guaranteed by every clock.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <line x1="80" y1="90" x2="700" y2="90" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="160" cy="90" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="160" y="96" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">A</text>
    <text x="160" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">ts = 3</text>
    <circle cx="360" cy="90" r="22" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" stroke-width="2.5" />
    <text x="360" y="96" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">B</text>
    <text x="360" y="140" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">ts = 5</text>
    <circle cx="560" cy="90" r="22" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="560" y="96" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">C</text>
    <text x="560" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">ts = 8</text>
    <ScArrow :x1="185" :y1="90" :x2="335" :y2="90" color="#34d399" :width="2.4" />
    <ScArrow :x1="385" :y1="90" :x2="535" :y2="90" color="#34d399" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="740" y="40" width="150" height="140" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="815" y="85" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Caution</text>
    <text x="815" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">ts(A) &lt; ts(B)</text>
    <text x="815" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">does not always</text>
    <text x="815" y="168" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">prove A → B</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

شرط ساعت اینه. اگه A → B، اون‌وقت برچسب زمانی A از برچسب زمانی B کوچک‌تره. حفظ ترتیب علت و معلول، تضمین پایه‌ی ساعت منطقیه.

ولی برعکس همیشه برقرار نیست. دیدن برچسب‌های صعودی لزوماً ترتیب علّی رو ثابت نمی‌کنه. جواب به نوع ساعت منطقی بستگی داره. کمی بعد برای Lamport timestamps می‌بینیم که مقایسه به‌تنهایی هم‌زمانی رو نشون نمی‌ده و علیت رو توی جهت عکس اثبات نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Propagation</div>

# Messages Carry Ordering Information

<div class="sc-lead">Send clock info · merge knowledge · record receive as a new event.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="160" y="30" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Sender</text>
    <line x1="40" y1="80" x2="320" y2="80" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="90" cy="80" r="14" fill="#5eead4" />
    <text x="90" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">local = 5</text>
    <circle cx="200" cy="80" r="14" fill="#5eead4" />
    <text x="200" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">send = 6</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="220" :y1="80" :x2="520" :y2="80" color="#a78bfa" :width="2.6" />
    <rect x="300" y="40" width="160" height="32" rx="10" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" />
    <text x="380" y="61" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">carries clock = 6</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <text x="720" y="30" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Receiver</text>
    <line x1="560" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="620" cy="80" r="14" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" stroke-width="2" />
    <text x="620" y="115" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">before = 2</text>
    <circle cx="780" cy="80" r="14" fill="#f4c14a" />
    <text x="780" y="115" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">after &gt; 6</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="140" y="155" width="640" height="80" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="460" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">1 · Send current clock information</text>
    <text x="460" y="218" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">2 · Merge both sides · 3 · Advance for the receive event</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اطلاعات ترتیبی با پیام سفر می‌کنه. الگوی مشترک اینه. فرستنده اطلاعات ساعت فعلی رو می‌فرسته. گیرنده آنچه می‌دونه رو با آنچه پیام میاره ادغام می‌کنه. بعد دریافت رو به‌عنوان رویداد جدید ثبت می‌کنه و ساعت رو جلو می‌بره.

توی مثال روی صفحه، رویداد محلی فرستنده ساعت رو به پنج می‌رسونه، ارسال به شش می‌ره، پیام عدد شش رو حمل می‌کنه، گیرنده‌ی قبل از دریافت روی دوئه، و بعد از دریافت ساعتش از شش بزرگ‌تر می‌شه. قاعده‌ی دقیق به‌روزرسانی به نوع ساعت بستگی داره، ولی ایده‌ی ادغامِ تازه‌ترین دانش مشترکه.

</div>
-->

---
layout: default
class: sc
section: Lamport
---

<div class="sc-kicker">Scalar Logical Clock</div>

# Lamport Timestamps

<div class="sc-lead">One counter per process — compact ordering signal, no concurrency detection.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#eaf0f8">One counter per process</div>
    </div>
    <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#eaf0f8">Local event: increment</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#eaf0f8">Send: attach the counter</div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#99f6e4">Receive: max(local, received) + 1</div>
    </div>
    <div class="sc-card good sc-in" style="--d:.22s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.95rem; color:#a7f3d0">Preserves: A → B implies L(A) &lt; L(B)</div>
    </div>
    <div class="sc-card bad sc-in" style="--d:.26s; padding:0.55rem 0.85rem">
      <div style="font-size:0.95rem; color:#fecaca">Cannot detect concurrency</div>
    </div>
  </div>
  <svg viewBox="0 0 420 280" class="sc-svg sc-in" style="--d:.2s">
    <text x="80" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">P</text>
    <line x1="30" y1="60" x2="180" y2="60" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="70" cy="60" r="12" fill="#5eead4" />
    <text x="70" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:12px">1</text>
    <circle cx="140" cy="60" r="12" fill="#5eead4" />
    <text x="140" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:12px">2</text>
    <text x="300" y="28" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Q</text>
    <line x1="220" y1="60" x2="390" y2="60" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="260" cy="60" r="12" fill="#f4c14a" />
    <text x="260" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px">1</text>
    <circle cx="340" cy="60" r="12" fill="#f4c14a" />
    <text x="340" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px">3</text>
    <ScArrow :x1="150" :y1="60" :x2="330" :y2="60" color="#a78bfa" :width="2.2" />
    <text x="240" y="48" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="700">msg · 2</text>
    <text x="210" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">receive: max(1, 2) + 1 = 3</text>
    <rect x="60" y="175" width="300" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="rgba(251,113,133,0.35)" />
    <text x="210" y="205" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">L(A) &lt; L(B) alone</text>
    <text x="210" y="228" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">does not prove A → B</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

توی Lamport timestamps هر فرایند یه شمارنده داره. رویداد محلی شمارنده رو زیاد می‌کنه. هنگام ارسال، شمارنده به پیام می‌چسبه. هنگام دریافت، گیرنده بیشینه‌ی مقدار محلی و مقدار دریافتی رو می‌گیره و یکی اضافه می‌کنه.

این طراحی تضمین می‌کنه اگه A → B باشه، L(A) < L(B). فشرده و مفیده به‌عنوان سیگنال ترتیب. ولی مقایسه‌ی برچسب به‌تنهایی هم‌زمانی رو تشخیص نمی‌ده و علیت رو توی جهت عکس ثابت نمی‌کنه. برای تشخیص هم‌زمانی به اطلاعات غنی‌تری نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: Vector
---

<div class="sc-kicker">Per-Participant Knowledge</div>

# Vector Clocks

<div class="sc-lead">Enough per-participant information to distinguish causal order and concurrency.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.65rem 0.9rem; margin-bottom:0.45rem">
      <div style="font-size:1.02rem; color:#eaf0f8">One counter per participant</div>
    </div>
    <div class="sc-card good sc-in" style="--d:.12s; padding:0.65rem 0.9rem; margin-bottom:0.45rem">
      <div style="font-size:1rem; color:#a7f3d0; line-height:1.35">Can distinguish: A → B · B → A · concurrent</div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem 0.9rem; margin-bottom:0.45rem; border-color: rgba(244,193,74,0.4)">
      <div style="font-size:1rem; color:#fde68a; line-height:1.35">Useful for detecting replicated-write conflicts</div>
    </div>
    <div class="sc-card bad sc-in" style="--d:.24s; padding:0.65rem 0.9rem">
      <div style="font-size:1rem; color:#fecaca; line-height:1.35">Cost: clock data grows with participant count</div>
    </div>
  </div>
  <svg viewBox="0 0 420 260" class="sc-svg sc-in" style="--d:.16s">
    <rect x="40" y="30" width="340" height="200" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="210" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Participant counters</text>
    <rect x="70" y="90" width="80" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">P1</text>
    <text x="110" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-family="monospace">·</text>
    <rect x="170" y="90" width="80" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="210" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">P2</text>
    <text x="210" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-family="monospace">·</text>
    <rect x="270" y="90" width="80" height="70" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="310" y="120" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">P3</text>
    <text x="310" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-family="monospace">·</text>
    <text x="210" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">compare vectors → order or concurrency</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

Vector clockها برای هر شرکت‌کننده یه شمارنده نگه می‌دارن. با این اطلاعات می‌شه سه حالت رو از هم جدا کرد. A → B، B → A، یا هم‌زمانی. همین قابلیت اون‌ها رو برای تشخیص تعارض نوشتن‌های تکراری مفید می‌کنه.

هزینه اینه که داده‌ی ساعت با تعداد شرکت‌کننده‌ها رشد می‌کنه. منبع تأکید می‌کنه بهترین عملکرد وقتی‌ـه که مجموعه‌ی شرکت‌کننده‌ها محدود باشه، یا ورودی‌های قدیمی پاک‌سازی بشن. فشردگی Lamport رو ندارن، ولی قدرت تشخیص هم‌زمانی رو می‌دن.

</div>
-->

---
layout: default
class: sc
section: HLC
---

<div class="sc-kicker">Hybrid Approach</div>

# Hybrid Logical Clocks

<div class="sc-lead">Wall-clock reading plus a logical counter — close to real time, still ordered.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="280" height="160" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="200" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Wall-clock reading</text>
    <text x="200" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-family="monospace">physical part</text>
    <text x="200" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">close to real time</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="390" y="125" text-anchor="middle" fill="#f4c14a" style="font-size:28px" font-weight="800">+</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="440" y="40" width="280" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="580" y="95" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Logical counter</text>
    <text x="580" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-family="monospace">ordering part</text>
    <text x="580" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">helps when wall time corrects</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="760" y="70" width="120" height="100" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="820" y="115" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">HLC</text>
    <text x="820" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">compact</text>
    <text x="820" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sortable</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.5rem">
  <div class="sc-chip teal sc-in" style="--d:.44s; font-size:0.95rem">Preserves cause-and-effect ordering</div>
  <div class="sc-chip bad sc-in" style="--d:.5s; font-size:0.95rem">Does not detect concurrency by itself</div>
</div>

<!--
<div dir="rtl" lang="fa">

ساعت منطقی ترکیبی، خوندن wall-clock رو با یه شمارنده‌ی منطقی کنار هم می‌ذاره. نتیجه نزدیک به زمان واقعی می‌مونه، فشرده و قابل‌مرتب‌سازیه، و جزء منطقی کمک می‌کنه وقتی زمان دیواری اصلاح می‌شه ترتیب علت و معلول حفظ بشه.

به‌تنهایی هم‌زمانی رو تشخیص نمی‌ده. این ارائه عمیق وارد HLC نمی‌شه. تمرکز بعدی معمولاً روی Lamport و vector clockهاست. ایده‌ی سطح‌بالا همین ترکیب نزدیکی به زمان واقعی و حفظ ترتیب منطقیه.

</div>
-->

---
layout: default
class: sc
section: Applications
---

<div class="sc-kicker">Where They Help</div>

# Where Logical Clocks Help

<div class="sc-lead">They reason about order — they do not by themselves create one committed sequence.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#99f6e4; line-height:1.3">Replicated data</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Order versions or detect conflicts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#bae6fd; line-height:1.3">Event pipelines</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Preserve related-event order</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#fde68a; line-height:1.3">Distributed debugging</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Reconstruct request movement</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#a7f3d0; line-height:1.3">Causal consistency</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Reads see dependent writes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#ddd6fe; line-height:1.3">Terms, epochs, ballots</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Reject old consensus messages</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#fda4af; line-height:1.3">Multi-writer systems</div>
    <div class="sc-card-sub" style="font-size:0.82rem; margin-top:0.35rem">Find concurrent writes</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ساعت منطقی توی این حوزه‌ها کمک می‌کنه. داده‌ی تکراری برای مرتب کردن نسخه‌ها یا تشخیص تعارض. خطوط لوله‌ی رویداد برای حفظ ترتیب رویدادهای مرتبط. دیباگ توزیع‌شده برای بازسازی حرکت درخواست. سازگاری علّی تا خوندن‌ها نوشتن‌های وابسته رو ببینن. ترم‌ها، دوره‌ها و ballotهای مرتبط با consensus برای رد پیام‌های قدیمی. و سیستم‌های چندنویسنده برای پیدا کردن نوشتن‌های هم‌زمان.

محدودیت مهم: ساعت منطقی به‌تنهایی همه‌ی گره‌ها رو روی یه ترتیب commitشده جمع نمی‌کنه. برای اون معمولاً به لاگ، رهبر، یا consensus نیازه. ساعت منطقی ابزار استدلال درباره‌ی ترتیبه، جایگزین توافق نیست.

</div>
-->

---
layout: default
class: sc
section: Myths
---

<div class="sc-kicker">Misunderstandings · 1 of 2</div>

# Common Misunderstandings

<div class="sc-lead">Separate physical time, causal order, concurrency, and agreement.</div>

<div style="display:grid; grid-template-columns:1fr; gap:0.55rem; margin-top:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Logical clocks tell real time”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">They track causal order</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Lower timestamp always means happened-before”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">Not true for Lamport timestamps</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Concurrent means simultaneous”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">It means no causal relation is known</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چند بدفهمی رایج رو روشن کنیم. ساعت منطقی زمان واقعی رو نمی‌گه. ترتیب علّی رو دنبال می‌کنه. برچسب کوچک‌تر همیشه به‌معنای happens-before نیست. به‌خصوص برای Lamport timestamps این ادعا درست نیست.

هم‌زمانی یعنی رابطه‌ی علّی شناخته‌شده‌ای نیست، لزوماً رخ دادن توی یه لحظه‌ی فیزیکی یکسان نیست. توی اسلاید بعدی سه بدفهمی دیگه رو می‌بینیم. درباره‌ی ترتیب کامل، consensus، و هزینه‌ی vector clockها.

</div>
-->

---
layout: default
class: sc
section: Myths
---

<div class="sc-kicker">Misunderstandings · 2 of 2</div>

# Common Misunderstandings

<div class="sc-lead">Order and agreement are related — they are not the same tool.</div>

<div style="display:grid; grid-template-columns:1fr; gap:0.55rem; margin-top:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Total order means causal order”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">A total order can choose between concurrent events</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Logical clocks replace consensus”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">They do not make nodes agree by themselves</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.95rem">
    <div style="display:flex; gap:1rem; align-items:center">
      <div style="flex:1; color:#fda4af; font-size:1rem">“Vector clocks scale without cost”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1rem">Stored data grows with participants unless cleaned up</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ترتیب کامل با ترتیب علّی یکی نیست. ترتیب کامل می‌تونه بین رویدادهای هم‌زمان انتخاب کنه. ساعت منطقی جایگزین consensus نیست و به‌تنهایی گره‌ها رو روی یه تصمیم جمع نمی‌کنه.

Vector clockها هم بدون هزینه مقیاس نمی‌شن. داده‌ی ذخیره‌شده با تعداد شرکت‌کننده‌ها رشد می‌کنه، مگر اینکه ورودی‌های قدیمی پاک بشن. این شش اصلاح، مرز میان زمان فیزیکی، علیت، هم‌زمانی، ترتیب کامل، و توافق رو روشن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaway</div>

# Synthesis: Time, Cause, and Agreement

<div class="sc-lead">Three tools · two relations · one design question.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="10" width="280" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Physical time</text>
    <text x="160" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">roughly when</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="320" y="10" width="280" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Logical time</text>
    <text x="460" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">possible cause-and-effect</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="10" width="280" height="100" rx="14" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="760" y="50" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">Consensus / log</text>
    <text x="760" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">one agreed committed order</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <circle cx="260" cy="180" r="18" fill="#5eead4" />
    <text x="260" y="186" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">A</text>
    <circle cx="420" cy="180" r="18" fill="#f4c14a" />
    <text x="420" y="186" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">B</text>
    <ScArrow :x1="280" :y1="180" :x2="400" :y2="180" color="#34d399" :width="2.4" />
    <text x="340" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">A → B · influence</text>
    <circle cx="580" cy="180" r="18" fill="#a78bfa" />
    <text x="580" y="186" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">X</text>
    <circle cx="720" cy="180" r="18" fill="#fb7185" />
    <text x="720" y="186" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">Y</text>
    <path d="M600 180 H700" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" fill="none" />
    <text x="650" y="160" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">X || Y · concurrent</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. زمان فیزیکی تقریباً می‌گه چه زمانی. زمان منطقی درباره‌ی علت و معلول ممکن حرف می‌زنه. consensus یا لاگ تکراری یه ترتیب commitشده می‌سازه که نودها روش جمع شدن. A → B یعنی A می‌تونسته روی B اثر بذاره. A || B یعنی هیچ‌کدوم شناخته‌شده نیست که روی دیگری اثر گذاشته باشه.

ترتیب علّی جزئیه. ترتیب کامل ممکنه بین رویدادهای هم‌زمان انتخاب کنه. Lamport ساده و فشرده‌ست ولی هم‌زمانی رو تشخیص نمی‌ده. vector clockها هم‌زمانی رو با هزینه‌ی ذخیره‌سازی بیشتر تشخیص می‌دن. HLC ترتیب منطقی رو با برچسب نزدیک به زمان واقعی ترکیب می‌کنه. وقتی گره‌ها باید روی یه ترتیب commitشده جمع بشن، consensus همچنان لازمه. مرسی که همراه بودید.

</div>
-->
