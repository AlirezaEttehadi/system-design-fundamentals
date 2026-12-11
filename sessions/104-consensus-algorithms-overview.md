---
theme: default
title: Consensus Algorithms Overview
info: |
  Consensus Algorithms Overview — System Design Fundamentals, Session 104.
  A Persian-narrated educational video covering consensus guarantees, FLP in the
  fully asynchronous model, production assumptions, quorums and odd-sized clusters,
  Paxos and Multi-Paxos, Raft, Viewstamped Replication, ZAB, crash vs Byzantine
  faults, BFT when distrust matters, choosing an approach, and performance scaling.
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
  ogTitle: Consensus Algorithms Overview
  ogDescription: How distributed machines agree on critical decisions
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 104</div>
<h1 style="font-size: 2.15rem; line-height: 1.08">Consensus Algorithms<br>Overview</h1>
<div class="mt-4 text-xl muted leading-snug">How Distributed Machines Agree<br>on Critical Decisions</div>
<div class="sc-chips mt-5" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.12s; white-space:normal">Leader · Next Log Entry · Transaction Commit</div>
  <div class="sc-chip gold sc-in" style="--d:.22s; white-space:normal">One decision that healthy nodes accept and keep</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <circle cx="80" cy="90" r="28" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="80" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">N1</text>
    <circle cx="230" cy="55" r="28" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="230" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">N2</text>
    <circle cx="380" cy="90" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="380" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">N3</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="100" y1="110" x2="200" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="83" x2="230" y2="195" stroke="#2a3f5c" stroke-width="2" />
    <line x1="360" y1="110" x2="260" y2="200" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="130" y="200" width="200" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="232" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Agreed Decision</text>
    <text x="230" y="254" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one value · accepted · kept</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و چهارم ⁨System Design Fundamentals⁩. امروز یه مرور روی ⁨Consensus Algorithms⁩ داریم.

⁨Consensus⁩ سازوکاریه که چند تا ماشین رو وادار می‌کنه روی یه تصمیم حیاتی به یه تصمیم مشترک برسن. با وجود ⁨crash⁩، تأخیر پیام، و ⁨partition⁩ شبکه. مثال‌های رایج: انتخاب ⁨Leader⁩، ورود بعدی تو ⁨replicated log⁩، یا ⁨commit⁩ یه تراکنش. اگه ⁨node⁩ها روی این تصمیم‌ها اختلاف داشته باشن، ممکنه ⁨split-brain⁩، تراکنش تکراری، یا تاریخچه‌های ⁨log⁩ واگرا پیش بیاد.

تو حدود دوازده تا پانزده دقیقه‌ی بعد، از ضمانت‌های توافق و محدودیت ⁨FLP⁩ شروع می‌کنیم، بلوک‌های سازنده مثل ⁨Quorum⁩ و ⁨log⁩ رو می‌بینیم، بعد ⁨Paxos⁩، ⁨Raft⁩، ⁨Viewstamped Replication⁩ و ⁨ZAB⁩ رو مرور می‌کنیم، و آخرش انتخاب عملی و مقیاس‌پذیری رو جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Guarantees
---

<div class="sc-kicker">Properties</div>

# What Consensus Guarantees

<div class="sc-lead">Safety says “never wrong.” Liveness says “eventually finish.”</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#a7f3d0">Safety</div>
    <div class="sc-card sc-in" style="--d:.14s; margin-top:0.7rem; padding:0.7rem 0.85rem; background:rgba(16,27,43,0.55)">
      <div style="color:#99f6e4; font-weight:700; font-size:1rem">Agreement</div>
      <div class="sc-card-sub" style="margin-top:0.35rem; line-height:1.35">Healthy nodes do not choose different values</div>
    </div>
    <div class="sc-card sc-in" style="--d:.2s; margin-top:0.55rem; padding:0.7rem 0.85rem; background:rgba(16,27,43,0.55)">
      <div style="color:#99f6e4; font-weight:700; font-size:1rem">Validity</div>
      <div class="sc-card-sub" style="margin-top:0.35rem; line-height:1.35">The chosen value was proposed by someone</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem 1.1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Liveness</div>
    <div class="sc-card sc-in" style="--d:.24s; margin-top:0.7rem; padding:0.7rem 0.85rem; background:rgba(16,27,43,0.55)">
      <div style="color:#fde68a; font-weight:700; font-size:1rem">Termination</div>
      <div class="sc-card-sub" style="margin-top:0.35rem; line-height:1.35">Healthy nodes eventually finish and choose a value</div>
    </div>
    <div class="sc-chip gold mt-5" style="white-space:normal; line-height:1.35">A protocol may keep safety while temporarily stopping progress</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا ضمانت اصلی ⁨Consensus⁩ رو ساده بگیم. ⁨Agreement⁩: ⁨node⁩های سالم مقدارهای متفاوت انتخاب نمی‌کنن. ⁨Validity⁩: مقدار انتخاب‌شده واقعاً توسط کسی پیشنهاد شده، از هوا نیومده. این دو تا معمولاً زیر چتر ⁨Safety⁩ میان. یعنی نتیجه‌ی متناقض یا نامعتبر نساز.

⁨Termination⁩ زیر ⁨Liveness⁩ هست. ⁨node⁩های سالم بالاخره تموم می‌کنن و مقداری انتخاب می‌کنن. فرق مهمه. یه پروتکل ممکنه تو شرایط بد ⁨Safety⁩ رو حفظ کنه ولی موقتاً پیشرفت رو متوقف کنه. توقف موقت پیشرفت، لزوماً یعنی شکستن صحت نیست.

</div>
-->

---
layout: default
class: sc
section: FLP
---

<div class="sc-kicker">Hardness</div>

# Why Consensus Is Hard: The FLP Dilemma

<div class="sc-lead">In a fully asynchronous model, silence is ambiguous — crash or merely slow?</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="10" width="860" height="48" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="40" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Fully asynchronous: no known bound on message delay or node pauses</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <circle cx="160" cy="145" r="36" fill="rgba(148,163,184,0.18)" stroke="#94a3b8" stroke-width="2.2" stroke-dasharray="5 4" />
    <text x="160" y="142" text-anchor="middle" fill="#cbd5e1" style="font-size:14px" font-weight="800">?</text>
    <text x="160" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">silent</text>
    <text x="160" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">crashed — or slow?</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <path d="M210 145 L300 100" stroke="#2a3f5c" stroke-width="2" />
    <path d="M210 145 L300 190" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="310" y="70" width="250" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="435" y="100" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Wait</text>
    <text x="435" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">risk waiting forever</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="310" y="170" width="250" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="435" y="200" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Proceed</text>
    <text x="435" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">risk excluding a slow node</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="590" y="95" width="300" height="120" rx="14" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="740" y="135" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">No fixed-rule algorithm</text>
    <text x="740" y="158" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">can guarantee progress</text>
    <text x="740" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">in the pure async model</text>
    <text x="740" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">if even one node may crash</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نتیجه‌ی ⁨FLP⁩ درباره‌ی مدل کاملاً ناهمزمانه. هیچ کران شناخته‌شده‌ای روی تأخیر پیام یا مکث ⁨node⁩ وجود نداره. وقتی یه ⁨node⁩ ساکته، نمی‌دونیم ⁨crash⁩ کرده یا فقط کنده. این دو تا از بیرون از هم جدا نمی‌شن.

اگه منتظر بمونید، ممکنه تا ابد منتظر بمونید. اگه جلو برید، ممکنه ⁨node⁩ای رو که فقط کند بوده کنار بذارید. تو این مدل خالص، هیچ الگوریتم مبتنی بر قاعده‌ی ثابت نمی‌تونه پیشرفت رو تضمین کنه. حتی اگه فقط یه ⁨node⁩ ممکنه ⁨crash⁩ کنه.

دقت کنید. ⁨FLP⁩ ثابت نمی‌کنه سیستم‌های عملی ⁨Consensus⁩ کار نمی‌کنن. می‌گه تو مدل کاملاً ناهمزمانِ نظری، تضمین پیشرفت با قواعد ثابت ممکن نیست. سیستم‌های ⁨production⁩ با فرض‌های عملی جلو می‌رن. اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Progress
---

<div class="sc-kicker">Practice</div>

# How Production Systems Make Progress

<div class="sc-lead">Safety during failures · progress after stabilization</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="200" height="160" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="120" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Unstable</text>
    <text x="120" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">delays · partitions</text>
    <text x="120" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">silent nodes</text>
    <text x="120" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">writes may pause</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="230" :y1="100" :x2="290" :y2="100" color="#6d829b" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="300" y="20" width="280" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="440" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Practical assumptions</text>
    <text x="440" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Majority eventually reachable</text>
    <text x="440" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Delays become reasonable</text>
    <text x="440" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Timeouts support retries — not truth</text>
    <text x="440" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Nodes persist enough state</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="590" :y1="100" :x2="650" :y2="100" color="#6d829b" :width="2" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="660" y="20" width="240" height="160" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="780" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Stable majority</text>
    <text x="780" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Progress resumes</text>
    <text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no conflicting histories</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="80" y="210" width="760" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="240" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Keep safety in the storm · resume liveness when the network settles</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سیستم‌های ⁨production⁩ با فرض‌های عملی پیشرفت می‌کنن. اکثریت ⁨node⁩های رأی‌دهنده بالاخره در دسترس می‌شه. تأخیر پیام‌ها بالاخره معقول می‌شه. ⁨node⁩ها به‌اندازه‌ی کافی ⁨state⁩ رو ⁨durable⁩ ذخیره می‌کنن تا بعد از ⁨restart⁩ بازیابی بشن.

نکته‌ی منبع رو جدی بگیرید. ⁨timeout⁩ و ⁨retry⁩ به عملیات کمک می‌کنن، ولی حقایق مهم فقط با گذشتن زمان تصمیم گرفته نمی‌شن. تو یه ⁨partition⁩ بد، نوشتن‌ها ممکنه متوقف بشن. و این گاهی درسته. چیزی که نباید رخ بده، ⁨commit⁩ کردن تاریخچه‌های متناقضه. ⁨Safety⁩ تو شکست. پیشرفت بعد از پایدار شدن.

</div>
-->

---
layout: default
class: sc
section: Blocks
---

<div class="sc-kicker">Primitives</div>

# The Common Building Blocks

<div class="sc-lead">Most crash-fault consensus protocols reuse the same toolkit.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <circle cx="200" cy="130" r="70" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="200" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Leader</text>
    <text x="200" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">orders writes</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <circle cx="95" cy="55" r="22" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
    <text x="95" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">V1</text>
    <circle cx="305" cy="55" r="22" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
    <text x="305" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">V2</text>
    <circle cx="95" cy="205" r="22" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
    <text x="95" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">V3</text>
    <circle cx="305" cy="205" r="22" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
    <text x="305" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">V4</text>
    <text x="200" y="268" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Quorum · usually a majority</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="400" y="25" width="240" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="520" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Epoch / Term</text>
    <text x="520" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">leadership generation</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="400" y="115" width="240" height="70" rx="12" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="520" y="145" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Replicated Log</text>
    <text x="520" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">agreed command sequence</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="400" y="205" width="240" height="55" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="520" y="238" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Durable State</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="670" y="80" width="220" height="140" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="780" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Votes &amp; log entries</text>
    <text x="780" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">survive restart</text>
    <text x="780" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:12px">reject old messages</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بلوک‌های مشترک تقریباً تو همه‌ی این پروتکل‌ها تکرار می‌شن. ⁨Quorum⁩ حداقل رأی لازم برای تصمیمی. معمولاً اکثریت. ⁨Epoch⁩ یا ⁨Term⁩ نسل رهبریه و کمک می‌کنه پیام‌های قدیمی رد بشن. تو عملیات عادی، یه ⁨Leader⁩ یا ⁨Primary⁩ نوشتن‌ها رو مرتب می‌کنه.

⁨Replicated Log⁩ توالی فرمان‌های مورد توافق رو نگه می‌داره. ⁨Durable State⁩ یعنی رأی‌ها و ورودی‌های ⁨log⁩ روی دیسک ذخیره می‌شن تا بعد از ⁨crash⁩ و ⁨restart⁩، ⁨node⁩ اطلاعات حیاتی رو فراموش نکنه. این تکه‌ها با هم کار می‌کنن. رهبر پیشنهاد می‌ده، ⁨quorum⁩ تأیید می‌کنه، ⁨log⁩ ترتیب رو نگه می‌داره، و ⁨state⁩ بادوام بازیابی رو ممکن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Overlap
---

<div class="sc-kicker">Quorum</div>

# Why Majorities Overlap

<div class="sc-lead">Any two majorities share at least one voter — that voter carries earlier decisions.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ellipse cx="280" cy="130" rx="195" ry="110" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2.5" />
    <text x="180" y="55" fill="#99f6e4" style="font-size:13px" font-weight="800">Majority 1 · A B C</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ellipse cx="480" cy="130" rx="195" ry="110" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="540" y="55" fill="#fde68a" style="font-size:13px" font-weight="800">Majority 2 · C D E</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <circle cx="200" cy="130" r="28" fill="rgba(94,234,212,0.25)" stroke="#5eead4" stroke-width="2" />
    <text x="200" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">A</text>
    <circle cx="280" cy="85" r="28" fill="rgba(94,234,212,0.25)" stroke="#5eead4" stroke-width="2" />
    <text x="280" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">B</text>
    <circle cx="380" cy="130" r="34" fill="rgba(167,139,250,0.28)" stroke="#a78bfa" stroke-width="3" />
    <text x="380" y="127" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">C</text>
    <text x="380" y="145" text-anchor="middle" fill="#c4b5fd" style="font-size:10px">shared</text>
    <circle cx="480" cy="85" r="28" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="2" />
    <text x="480" y="90" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">D</text>
    <circle cx="560" cy="130" r="28" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="2" />
    <text x="560" y="135" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">E</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="690" y="70" width="200" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="790" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">3 voters → 1 fault</text>
    <text x="790" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">5 voters → 2 faults</text>
    <text x="790" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">overlap carries history</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

شهود پشت تقاطع ⁨Quorum⁩ اینه. هر دو اکثریت حداقل تو یه رأی‌دهنده هم‌پوشانی دارن. تو مثال پنج‌⁨node⁩ای، اکثریت اول ⁨A B C⁩ و اکثریت دوم ⁨C D E⁩ه. ⁨node⁩ی ⁨C⁩ مشترکه و اطلاعات تصمیم‌های قبلی رو با خودش داره.

به همین دلیل تاریخچه‌های متناقض به‌راحتی ⁨commit⁩ نمی‌شن. اکثریت جدید با کسی حرف می‌زنه که تصمیم قبلی رو دیده. رقم‌های منبع: سه رأی‌دهنده یه ⁨failure⁩ رو تحمل می‌کنن. پنج رأی‌دهنده دو ⁨failure⁩ رو. اینجا وارد اثبات رسمی نمی‌شیم. شهود هم‌پوشانی کافیه.

</div>
-->

---
layout: default
class: sc
section: Odd Size
---

<div class="sc-kicker">Cluster Size</div>

# Why Odd-Sized Voting Clusters Are Common

<div class="sc-lead">A fourth voter often raises cost without improving fault tolerance.</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">3 voters</div>
    <div class="mt-3" style="font-size:1.05rem; color:#eaf0f8">Majority <b style="color:#99f6e4">2</b></div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Tolerates 1 failure</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(251,113,133,0.45)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fecaca">4 voters</div>
    <div class="mt-3" style="font-size:1.05rem; color:#eaf0f8">Majority <b style="color:#fda4af">3</b></div>
    <div class="sc-chip bad mt-4" style="white-space:normal">Still tolerates only 1</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35">Two failures break the cluster</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.24s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">5 voters</div>
    <div class="mt-3" style="font-size:1.05rem; color:#eaf0f8">Majority <b style="color:#99f6e4">3</b></div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Tolerates 2 failures</div>
  </div>
</div>

<div class="sc-card sc-in mt-4" style="--d:.34s; padding:0.75rem 1rem; text-align:center; border-color: rgba(244,193,74,0.4)">
  <div style="font-size:1.05rem; color:#fde68a">The fourth voter raises cost without improving fault tolerance</div>
</div>

<!--
<div dir="rtl" lang="fa">

مقایسه‌ی منبع رو دقیق ببینید. با سه رأی‌دهنده، اکثریت دوئه و یه ⁨failure⁩ تحمل می‌شه. با چهار رأی‌دهنده، اکثریت سه می‌شه. پس هنوز فقط یه ⁨failure⁩ رو تحمل می‌کنید. دو ⁨failure⁩ کلاستر رو می‌شکنه. با پنج رأی‌دهنده، اکثریت سه است و دو ⁨failure⁩ رو تحمل می‌کنید.

پس رأی‌دهنده‌ی چهارم هزینه رو بالا می‌بره بدون این‌که تحمل خطا رو بهتر کنه. تو چارچوب کلاسترهای مبتنی بر اکثریت که منبع توصیف می‌کنه. به همین دلیل کلاسترهای رأی‌دهی با تعداد فرد رایج‌ان.

</div>
-->

---
layout: default
class: sc
section: Paxos Roles
---

<div class="sc-kicker">Paxos</div>

# Paxos: A Classic Consensus Algorithm

<div class="sc-lead">Lamport introduced Paxos in the late 1980s · roles explain the algorithm.</div>

<div class="sc-grid-3 mt-3" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Proposer</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Suggests a value and drives the process</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Acceptor</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Votes and remembers promises</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:1rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#ddd6fe">Learner</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Finds out which value was chosen</div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.32s">
    <rect x="80" y="30" width="160" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Proposer</text>
    <ScArrow :x1="250" :y1="55" :x2="330" :y2="55" color="#6d829b" :width="2" label="propose" :ly="-12" labelColor="#93a6bd" :labelSize="11" />
    <rect x="340" y="30" width="160" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="420" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Acceptors</text>
    <ScArrow :x1="510" :y1="55" :x2="590" :y2="55" color="#6d829b" :width="2" label="chosen" :ly="-12" labelColor="#93a6bd" :labelSize="11" />
    <rect x="600" y="30" width="160" height="50" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="680" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="700">Learners</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">In real systems, one server may play multiple roles</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Basic Paxos⁩ یه الگوریتم کلاسیک توافقه که ⁨Lamport⁩ اواخر دهه‌ی ۱۹۸۰ معرفی کرد. سه تا نقش کمک می‌کنن الگوریتم رو بفهمید. ⁨Proposer⁩ مقدار رو پیشنهاد می‌ده و فرایند رو جلو می‌بره. ⁨Acceptor⁩ رأی می‌ده و ⁨promise⁩ها رو یادش می‌مونه. ⁨Learner⁩ می‌فهمه کدوم مقدار انتخاب شده.

تو سیستم‌های واقعی، یه سرور ممکنه چند تا نقش رو هم‌زمان بازی کنه. تقسیم نقش بیشتر برای توضیحه تا معماری اجباری. اسلاید بعد دو فاز اصلی رو در سطح مفهومی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Paxos Phases
---

<div class="sc-kicker">Paxos · Phases</div>

# Paxos: Prepare and Accept

<div class="sc-lead">Carry forward any previously accepted value — do not casually overwrite.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Phase 1 — Prepare / Promise</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Requestors ask acceptors to ignore older proposal numbers</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Acceptors report any previously accepted value</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.95rem 1.05rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Phase 2 — Accept / Accepted</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Proposer requests acceptance</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">If an older accepted value was reported, the proposer carries that value forward</div>
  </div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.26s">
    <rect x="40" y="25" width="140" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proposer</text>
    <ScArrow :x1="190" :y1="40" :x2="320" :y2="40" color="#5eead4" :width="2" label="Prepare" :ly="-12" labelColor="#99f6e4" :labelSize="11" />
    <ScArrow :x1="320" :y1="70" :x2="190" :y2="70" color="#a5b4fc" :width="2" label="Promise + prior?" :ly="14" labelColor="#c7d2fe" :labelSize="11" />
    <rect x="330" y="20" width="220" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="440" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Acceptors</text>
    <text x="440" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">promises · prior values</text>
    <ScArrow :x1="560" :y1="40" :x2="690" :y2="40" color="#f4c14a" :width="2" label="Accept" :ly="-12" labelColor="#fde68a" :labelSize="11" />
    <ScArrow :x1="690" :y1="70" :x2="560" :y2="70" color="#34d399" :width="2" label="Accepted" :ly="14" labelColor="#a7f3d0" :labelSize="11" />
    <rect x="700" y="25" width="180" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="790" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Chosen path</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="100" y="110" width="720" height="30" rx="8" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="130" text-anchor="middle" fill="#ddd6fe" style="font-size:12px">A new proposer cannot casually overwrite a value that may have been chosen by a majority</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو فاز اول، ⁨Prepare / Promise⁩، پیشنهاددهنده از ⁨acceptor⁩ها می‌خواد شماره‌های پیشنهاد قدیمی‌تر رو نادیده بگیرن. ⁨acceptor⁩ها هر مقدار قبلاً پذیرفته‌شده رو گزارش می‌کنن. تو فاز دوم، ⁨Accept / Accepted⁩، پیشنهاددهنده درخواست پذیرش می‌ده. اگه مقدار پذیرفته‌شده‌ی قدیمی‌تری گزارش شده باشه، همون رو جلو می‌بره.

چرا؟ چون یه پیشنهاددهنده‌ی جدید نباید بی‌محابا مقداری رو بازنویسی کنه که ممکنه قبلاً با اکثریت انتخاب شده باشه. حمل کردن مقدار قبلی، ⁨Safety⁩ رو حفظ می‌کنه. اینجا وارد جزئیات مکانیکی بیشتر از منبع نمی‌شیم.

</div>
-->

---
layout: default
class: sc
section: Multi-Paxos
---

<div class="sc-kicker">Paxos · Logs</div>

# Multi-Paxos: From One Value to a Log

<div class="sc-lead">Basic Paxos chooses one value · real systems need a sequence.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="200" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="130" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Basic Paxos</text>
    <text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one value</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="245" :y1="80" :x2="310" :y2="80" color="#6d829b" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="320" y="20" width="560" height="120" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="600" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Multi-Paxos · stable leader across log positions</text>
    <rect x="360" y="70" width="70" height="45" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="395" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1</text>
    <rect x="450" y="70" width="70" height="45" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="485" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2</text>
    <rect x="540" y="70" width="70" height="45" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="575" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">3</text>
    <rect x="630" y="70" width="70" height="45" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="665" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">4</text>
    <rect x="720" y="70" width="70" height="45" rx="8" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-dasharray="4 3" />
    <text x="755" y="98" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">…</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="175" width="760" height="70" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Once leadership is established, normal writes can skip much of the prepare work</text>
    <text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Proven — but difficult to explain and implement correctly</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Basic Paxos⁩ یه مقدار رو انتخاب می‌کنه. سیستم‌های واقعی به توالی مقادیر نیاز دارن. یه ⁨log⁩ مرتب. ⁨Multi-Paxos⁩ از یه رهبر پایدار روی موقعیت‌های ⁨log⁩ استفاده می‌کنه. وقتی رهبری تثبیت شد، نوشتن‌های عادی می‌تونن بخش زیادی از کار ⁨prepare⁩ رو رد کنن.

منبع می‌گه این رویکرد اثبات‌شده‌ست، ولی توضیح و پیاده‌سازی درستش سخته. سیستم‌هایی که منبع به‌عنوان استفاده‌کننده از الگوریتم‌های شبیه ⁨Paxos⁩ نام می‌بره: ⁨Google Chubby⁩ و ⁨Spanner⁩. فقط به‌عنوان مثال‌های گزارش‌شده، نه تأیید محصول.

</div>
-->

---
layout: default
class: sc
section: Raft Structure
---

<div class="sc-kicker">Raft</div>

# Raft: A Clearer Structure for Replicated Logs

<div class="sc-lead">Designed for the same kind of replicated-log consensus as Multi-Paxos.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.9rem; margin-bottom:0.5rem">
      <div style="font-size:1.02rem"><span style="color:#fde68a; font-weight:800">1</span> · Leader Election</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.9rem; margin-bottom:0.5rem">
      <div style="font-size:1.02rem"><span style="color:#99f6e4; font-weight:800">2</span> · Log Replication</div>
    </div>
    <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem 0.9rem">
      <div style="font-size:1.02rem"><span style="color:#ddd6fe; font-weight:800">3</span> · Safety</div>
    </div>
  </div>
  <svg viewBox="0 0 440 230" class="sc-svg sc-in" style="--d:.18s">
    <circle cx="110" cy="115" r="42" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2.5" />
    <text x="110" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Follower</text>
    <text x="110" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:10px">default</text>

    <circle cx="330" cy="55" r="42" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="330" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Candidate</text>
    <text x="330" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:10px">campaign</text>

    <circle cx="330" cy="175" r="42" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2.5" />
    <text x="330" y="172" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Leader</text>
    <text x="330" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:10px">majority</text>

    <path d="M150 90 Q220 40 288 55" fill="none" stroke="#f4c14a" stroke-width="2" />
    <polygon points="288,55 276,48 278,62" fill="#f4c14a" />
    <text x="200" y="38" fill="#fde68a" style="font-size:10px">election timeout</text>

    <path d="M330 97 L330 133" fill="none" stroke="#5eead4" stroke-width="2" />
    <polygon points="330,133 324,121 336,121" fill="#5eead4" />
    <text x="350" y="120" fill="#99f6e4" style="font-size:10px">majority votes</text>

    <path d="M288 175 Q200 200 152 140" fill="none" stroke="#a5b4fc" stroke-width="2" />
    <polygon points="152,140 162,148 164,134" fill="#a5b4fc" />
    <text x="175" y="195" fill="#c7d2fe" style="font-size:10px">sees current leader</text>
    <text x="175" y="208" fill="#c7d2fe" style="font-size:10px">or higher term</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Raft⁩ برای همون نوع توافق روی ⁨replicated log⁩ طراحی شده که ⁨Multi-Paxos⁩ هدف می‌گیره، ولی ساختار واضح‌تری داره. سه بخش: انتخاب رهبر، تکثیر ⁨log⁩، و ⁨Safety⁩. هر ⁨node⁩ تو یکی از سه نقشِ: ⁨Follower⁩، ⁨Candidate⁩، یا ⁨Leader⁩.

با ⁨election timeout⁩، ⁨follower⁩ کاندیدا می‌شه. با اکثریت آرا رهبر می‌شه. و اگه رهبر جاری یا ⁨term⁩ بالاتر ببینه، برمی‌گرده به ⁨follower⁩. ⁨Term⁩ها نسل‌های رهبری‌ان. این مدل ذهنی کمک می‌کنه پروتکل رو یاد بدید، تست کنید، و درباره‌ش استدلال کنید.

</div>
-->

---
layout: default
class: sc
section: Raft Write
---

<div class="sc-kicker">Raft · Normal Path</div>

# Raft in Normal Operation

<div class="sc-lead">Client → leader → followers → majority store → commit → apply in order</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="90" :scale="0.45" label="Client" :labelSize="11" />
    <ScArrow :x1="100" :y1="90" :x2="175" :y2="90" color="#5eead4" :width="2" label="write" :ly="-12" labelColor="#99f6e4" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScGlyph kind="app" :x="220" :y="90" :scale="0.5" label="Leader" :labelSize="11" state="ok" />
    <text x="220" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">append to log</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="255" :y1="70" :x2="360" :y2="40" color="#a5b4fc" :width="2" />
    <ScArrow :x1="255" :y1="90" :x2="360" :y2="90" color="#a5b4fc" :width="2" />
    <ScArrow :x1="255" :y1="110" :x2="360" :y2="140" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScGlyph kind="worker" :x="400" :y="35" :scale="0.38" label="F1" :labelSize="10" />
    <ScGlyph kind="worker" :x="400" :y="90" :scale="0.38" label="F2" :labelSize="10" />
    <ScGlyph kind="worker" :x="400" :y="145" :scale="0.38" label="F3" :labelSize="10" />
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="500" y="40" width="380" height="130" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="690" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Majority stores entry</text>
    <text x="690" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Leader commits</text>
    <text x="690" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Followers apply in log order</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="gap:0.45rem">
  <div class="sc-chip sc-in" style="--d:.44s; font-size:0.85rem">Term</div>
  <div class="sc-chip sc-in" style="--d:.48s; font-size:0.85rem">Commit Index</div>
  <div class="sc-chip teal sc-in" style="--d:.52s; font-size:0.85rem">Log Matching Rule</div>
  <div class="sc-chip gold sc-in" style="--d:.56s; font-size:0.85rem">Randomized Election Timeout</div>
</div>

<!--
<div dir="rtl" lang="fa">

مسیر نوشتن عادی تو ⁨Raft⁩ اینه. کلاینت نوشتن رو به رهبر می‌فرسته. رهبر فرمان رو به ⁨log⁩ خودش اضافه می‌کنه و به ⁨follower⁩ها می‌فرسته. وقتی اکثریت ورودی رو ذخیره کرد، رهبر ⁨commit⁩ می‌کنه. ⁨follower⁩ها ورودی‌های ⁨commit⁩شده رو به ترتیب ⁨log⁩ اعمال می‌کنن.

مفهوم‌های کلیدی منبع: ⁨Term⁩ نسل رهبریه. ⁨Commit Index⁩ تا کجا امنه. ⁨Log Matching Rule⁩ هم‌خوانی ⁨log⁩ها رو نگه می‌داره. ⁨Randomized Election Timeout⁩ به جلوگیری از رقابت مداوم کمک می‌کنه. اگه ⁨node⁩ای ⁨term⁩ بالاتر ببینه، کنار می‌کشه تا رهبر قدیمی به‌عنوان رهبر جاری عمل نکنه.

</div>
-->

---
layout: default
class: sc
section: Raft Ops
---

<div class="sc-kicker">Raft · Reality</div>

# Raft: Benefits and Operational Reality

<div class="sc-lead">Easier to teach, test, and operate than Paxos — still hard in production.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Benefits</div>
    <div class="sc-card-sub mt-3" style="line-height:1.45">Clearer structure for replicated-log consensus</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Easier to teach, test, and operate than Paxos</div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Prefer a mature implementation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fecaca">Production challenges</div>
    <div class="sc-chips mt-3" style="gap:0.4rem">
      <div class="sc-chip" style="font-size:0.82rem">Disk writes</div>
      <div class="sc-chip" style="font-size:0.82rem">Snapshots</div>
      <div class="sc-chip" style="font-size:0.82rem">Membership changes</div>
      <div class="sc-chip" style="font-size:0.82rem">Slow followers</div>
      <div class="sc-chip" style="font-size:0.82rem">Timeout tuning</div>
      <div class="sc-chip" style="font-size:0.82rem">Client retries</div>
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.7rem 1rem">
  <div style="font-size:0.92rem; color:#93a6bd; margin-bottom:0.35rem">Cited as using Raft or Raft-inspired replication</div>
  <div style="font-size:0.95rem; color:#eaf0f8; line-height:1.45">etcd · Consul · CockroachDB · TiKV · YugabyteDB · RabbitMQ quorum queues · Kafka KRaft</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Raft⁩ معمولاً از ⁨Paxos⁩ آسون‌تر یاد داده می‌شه، تست می‌شه، و بهره‌برداری می‌شه. ولی جزئیات ⁨production⁩ سخت‌ان. نوشتن دیسک، ⁨snapshot⁩، تغییر عضویت، ⁨follower⁩های کند، تنظیم ⁨timeout⁩، و ⁨retry⁩ کلاینت. منبع توصیه می‌کنه به‌جای نوشتن پیاده‌سازی خودتون، از یه پیاده‌سازی بالغ استفاده کنید.

سیستم‌هایی که منبع به‌عنوان استفاده‌کننده از ⁨Raft⁩ یا تکثیر الهام‌گرفته از ⁨Raft⁩ نام می‌بره: ⁨etcd⁩، ⁨Consul⁩، ⁨CockroachDB⁩، ⁨TiKV⁩، ⁨YugabyteDB⁩، ⁨quorum queue⁩های ⁨RabbitMQ⁩، و ⁨KRaft⁩ تو ⁨Kafka⁩. اینا مثال‌های گزارش‌شده‌ان، نه تأیید محصول.

</div>
-->

---
layout: default
class: sc
section: VR
---

<div class="sc-kicker">Viewstamped Replication</div>

# Viewstamped Replication

<div class="sc-lead">Same recurring ideas · different vocabulary · Oki and Liskov, 1988 (later revised).</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <table class="sc-table sc-in" style="--d:.08s">
    <thead>
      <tr>
        <th style="width:48%">VR term</th>
        <th>Raft analogue</th>
      </tr>
    </thead>
    <tbody>
      <tr><td style="color:#fde68a; font-weight:700">View</td><td>Term</td></tr>
      <tr><td style="color:#99f6e4; font-weight:700">Primary</td><td>Leader</td></tr>
      <tr><td style="color:#c7d2fe; font-weight:700">Backups</td><td>Followers</td></tr>
      <tr><td style="color:#ddd6fe; font-weight:700">View change</td><td>Leader election</td></tr>
      <tr><td style="color:#a7f3d0; font-weight:700">Operation number</td><td>Log index</td></tr>
    </tbody>
  </table>
  <svg viewBox="0 0 420 240" class="sc-svg sc-in" style="--d:.18s">
    <ScGlyph kind="app" :x="210" :y="55" :scale="0.48" label="Primary" :labelSize="11" state="ok" />
    <ScArrow :x1="210" :y1="85" :x2="100" :y2="150" color="#a5b4fc" :width="2" />
    <ScArrow :x1="210" :y1="85" :x2="210" :y2="150" color="#a5b4fc" :width="2" />
    <ScArrow :x1="210" :y1="85" :x2="320" :y2="150" color="#a5b4fc" :width="2" />
    <ScGlyph kind="worker" :x="100" :y="175" :scale="0.36" label="Backup" :labelSize="10" />
    <ScGlyph kind="worker" :x="210" :y="175" :scale="0.36" label="Backup" :labelSize="10" />
    <ScGlyph kind="worker" :x="320" :y="175" :scale="0.36" label="Backup" :labelSize="10" />
    <text x="210" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Quorum confirmation → commit</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Viewstamped Replication⁩ همون ایده‌های تکراری توافق رو با واژگان متفاوت نشون می‌ده. ⁨View⁩ تقریباً معادل ⁨Term⁩ تو ⁨Raft⁩ه. ⁨Primary⁩ همون رهبر. ⁨Backup⁩ها ⁨follower⁩. ⁨view change⁩ انتخاب رهبر. و شماره‌ی عملیات معادل اندیس ⁨log⁩. تأیید ⁨quorum⁩ به ⁨commit⁩ می‌رسه.

منبع اون رو به ⁨Oki⁩ و ⁨Liskov⁩ در ۱۹۸۸ نسبت می‌ده و بعداً بازنگری شده. اهمیتش اینه که نشون می‌ده ایده‌های ⁨quorum⁩، رهبری، نسل، و ⁨log⁩ بارها ظاهر شدن. نه فقط تو یه پروتکل معروف.

</div>
-->

---
layout: default
class: sc
section: ZAB
---

<div class="sc-kicker">ZooKeeper</div>

# ZAB: ZooKeeper Atomic Broadcast

<div class="sc-lead">Keeps ZooKeeper replicas applying state changes in the same order.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="160" :y="80" :scale="0.52" label="Leader" :labelSize="12" state="ok" />
    <text x="160" y="135" text-anchor="middle" fill="#fde68a" style="font-size:11px">zxid = epoch + counter</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="200" :y1="60" :x2="340" :y2="40" color="#5eead4" :width="2" />
    <ScArrow :x1="200" :y1="80" :x2="340" :y2="80" color="#5eead4" :width="2" />
    <ScArrow :x1="200" :y1="100" :x2="340" :y2="130" color="#5eead4" :width="2" />
    <ScArrow :x1="200" :y1="100" :x2="340" :y2="190" color="#a5b4fc" :width="2" dashed />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="worker" :x="390" :y="35" :scale="0.4" label="Follower" :labelSize="10" state="ok" />
    <ScGlyph kind="worker" :x="390" :y="95" :scale="0.4" label="Follower" :labelSize="10" state="ok" />
    <ScGlyph kind="worker" :x="390" :y="155" :scale="0.4" label="Follower" :labelSize="10" />
    <ScGlyph kind="cache" :x="390" :y="215" :scale="0.36" label="Observer" :labelSize="10" state="dim" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="520" y="40" width="360" height="180" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="700" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Ordered broadcast</text>
    <text x="700" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Writes go through the leader</text>
    <text x="700" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Followers confirm · quorum commits</text>
    <text x="700" y="166" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Catch-up before normal writes</text>
    <text x="700" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Observer: non-voting · scale reads</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨ZAB⁩ یا ⁨ZooKeeper Atomic Broadcast⁩ کپی‌های ⁨ZooKeeper⁩ رو وادار می‌کنه تغییرات ⁨state⁩ رو به یه ترتیب اعمال کنن. به همین دلیل اغلب به‌عنوان ⁨atomic broadcast⁩ توصیف می‌شه. نوشتن‌ها از رهبر می‌گذرن. تراکنش‌ها ⁨zxid⁩ دارن که از یه ⁨epoch⁩ و شمارنده ساخته می‌شه. ⁨follower⁩ها پیشنهادها رو تأیید می‌کنن و تأیید ⁨quorum⁩، ⁨commit⁩ می‌کنه.

تو بازیابی رهبر، ⁨follower⁩ها قبل از ازسرگیری نوشتن‌های عادی ⁨sync⁩ می‌شن. نقش‌ها: ⁨Leader⁩، ⁨Follower⁩، و ⁨Observer⁩. ⁨Observer⁩ رأی نمی‌ده. می‌تونه خواندن رو مقیاس کنه بدون این‌که ⁨quorum⁩ رأی‌دهی رو تغییر بده. احتیاط‌های عملیاتی منبع: اندازه‌ی ⁨quorum⁩، ⁨session timeout⁩، تأخیر دیسک، و رفتار کلاینت.

</div>
-->

---
layout: default
class: sc
section: Faults
---

<div class="sc-kicker">Fault Models</div>

# Crash Faults vs. Byzantine Faults

<div class="sc-lead">BFT needs more nodes because faulty nodes can lie.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Crash fault</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Node stops, restarts, or misses messages — it does not lie</div>
    <svg viewBox="0 0 380 90" class="sc-svg mt-3">
      <circle cx="60" cy="40" r="22" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
      <text x="60" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">OK</text>
      <circle cx="160" cy="40" r="22" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3" />
      <text x="160" y="45" text-anchor="middle" fill="#94a3b8" style="font-size:12px" font-weight="700">∅</text>
      <circle cx="260" cy="40" r="22" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
      <text x="260" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">OK</text>
      <text x="190" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">silent / stopped</text>
    </svg>
    <div class="sc-chip teal mt-1" style="white-space:normal">2f + 1 nodes for f faults</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem; border-color: rgba(251,113,133,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Byzantine fault</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">May send conflicting messages, claim false state, or split honest nodes</div>
    <svg viewBox="0 0 380 90" class="sc-svg mt-3">
      <circle cx="60" cy="40" r="22" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
      <text x="60" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">OK</text>
      <circle cx="160" cy="40" r="22" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
      <text x="160" y="45" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">!</text>
      <circle cx="260" cy="40" r="22" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
      <text x="260" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">OK</text>
      <text x="100" y="78" fill="#fda4af" style="font-size:10px">v=A</text>
      <text x="220" y="78" fill="#fda4af" style="font-size:10px">v=B</text>
    </svg>
    <div class="sc-chip bad mt-1" style="white-space:normal">3f + 1 nodes for f faults</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

طبق منبع، ⁨Paxos⁩، ⁨Raft⁩، ⁨VR⁩ و ⁨ZAB⁩ فرض ⁨crash fault⁩ دارن. ⁨node⁩ متوقف می‌شه، ⁨restart⁩ می‌شه، یا پیام رو از دست می‌ده. دروغ نمی‌گه. ⁨Byzantine fault⁩ بدتره. ممکنه پیام‌های متناقض بفرسته، ⁨state⁩ غلط ادعا کنه، یا ⁨node⁩های صادق رو به اختلاف بکشونه.

تحمل ⁨crash⁩ معمولاً به ⁨2f + 1⁩ تا ⁨node⁩ برای ⁨f⁩ تا خطا نیاز داره. ⁨Byzantine Fault Tolerance⁩ به ⁨3f + 1⁩ نیاز داره چون ⁨node⁩های خراب می‌تونن دروغ بگن. باید بتونید رفتار بد رو بشکنید، نه فقط سکوت رو. شهود اینه: به رأی بیشتری برای خنثی کردن ادعاهای متناقض نیاز دارید، بدون ورود به اثبات اختصاصی یه پروتکل.

</div>
-->

---
layout: default
class: sc
section: BFT
---

<div class="sc-kicker">Byzantine</div>

# BFT Protocols and When BFT Is Needed

<div class="sc-lead">Useful when participants do not fully trust each other.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Trusted internal cluster</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Company-owned infrastructure usually uses crash-fault-tolerant consensus</div>
    <div class="sc-chips mt-4" style="gap:0.4rem">
      <div class="sc-chip teal" style="font-size:0.82rem">AuthN / AuthZ</div>
      <div class="sc-chip teal" style="font-size:0.82rem">Auditing</div>
      <div class="sc-chip teal" style="font-size:0.82rem">Isolation</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(167,139,250,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe">Multi-org / public validators</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Public blockchains and some permissioned multi-organization systems</div>
    <div class="sc-chips mt-4" style="gap:0.4rem">
      <div class="sc-chip" style="font-size:0.82rem">PBFT</div>
      <div class="sc-chip" style="font-size:0.82rem">Tendermint</div>
      <div class="sc-chip" style="font-size:0.82rem">HotStuff</div>
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.75rem 1rem; text-align:center; border-color: rgba(244,193,74,0.4)">
  <div style="font-size:1.02rem; color:#fde68a">BFT costs more: it must outvote bad behavior, not just silence</div>
</div>

<!--
<div dir="rtl" lang="fa">

مثال‌های پروتکل ⁨BFT⁩ تو منبع: ⁨PBFT⁩، ⁨Tendermint⁩، ⁨HotStuff⁩. وقتی شرکت‌کننده‌ها کاملاً به هم اعتماد ندارن مفیده. مثل بلاکچین‌های عمومی یا بعضی سیستم‌های چندسازمانی ⁨permissioned⁩.

⁨BFT⁩ گرون‌تره چون باید رفتار بد رو بشکنه، نه فقط سکوت رو. توصیه‌ی منبع: زیرساخت متعلق به یه شرکت معمولاً از توافق تحمل‌کننده‌ی ⁨crash⁩ استفاده می‌کنه و به‌جای پرداخت هزینه‌ی ⁨BFT⁩ برای هر تصمیم، روی ⁨authentication⁩، ⁨authorization⁩، ⁨audit⁩ و جداسازی تکیه می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">Selection</div>

# Choosing an Approach

<div class="sc-lead">Consensus is not the default path for every user request.</div>

<div class="sc-grid-2 mt-1" style="gap:0.85rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.8rem; margin-bottom:0.35rem; display:flex; gap:0.6rem; align-items:flex-start">
      <div style="color:#fde68a; font-weight:800">1</div>
      <div style="font-size:0.9rem; line-height:1.3"><span style="color:#eaf0f8">Existing service?</span> <span style="color:#93a6bd">→ etcd, Consul, ZooKeeper, or a database</span></div>
    </div>
    <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.8rem; margin-bottom:0.35rem; display:flex; gap:0.6rem; align-items:flex-start">
      <div style="color:#fde68a; font-weight:800">2</div>
      <div style="font-size:0.9rem; line-height:1.3"><span style="color:#eaf0f8">Embedded replicated state?</span> <span style="color:#93a6bd">→ Mature Raft implementation</span></div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.8rem; margin-bottom:0.35rem; display:flex; gap:0.6rem; align-items:flex-start">
      <div style="color:#fde68a; font-weight:800">3</div>
      <div style="font-size:0.9rem; line-height:1.3"><span style="color:#eaf0f8">Nodes distrust one another?</span> <span style="color:#93a6bd">→ Mature BFT or blockchain framework</span></div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.8rem; display:flex; gap:0.6rem; align-items:flex-start">
      <div style="color:#fde68a; font-weight:800">4</div>
      <div style="font-size:0.9rem; line-height:1.3"><span style="color:#eaf0f8">No consensus requirement?</span> <span style="color:#93a6bd">→ Replication, leases, or idempotent retries</span></div>
    </div>
  </div>
  <table class="sc-table sc-in" style="--d:.2s; font-size:0.82rem">
    <thead>
      <tr>
        <th>Use case</th>
        <th>Approach</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>Kubernetes cluster data</td><td style="color:#99f6e4">etcd</td></tr>
      <tr><td>Service discovery / KV coordination</td><td style="color:#99f6e4">Consul or etcd</td></tr>
      <tr><td>ZooKeeper-style coordination</td><td style="color:#99f6e4">ZooKeeper</td></tr>
      <tr><td>Strongly consistent distributed SQL</td><td style="color:#fde68a">DB with Raft or Paxos</td></tr>
      <tr><td>Kafka replicated metadata</td><td style="color:#ddd6fe">KRaft</td></tr>
      <tr><td>Untrusted validators</td><td style="color:#fecaca">Mature BFT / blockchain</td></tr>
    </tbody>
  </table>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Consensus⁩ نباید مسیر پیش‌فرض هر درخواست کاربر باشه. اول بپرسید: آیا یه سرویس موجود حلش می‌کنه؟ ⁨etcd⁩، ⁨Consul⁩، ⁨ZooKeeper⁩، یا یه دیتابیس. اگه به ⁨state⁩ تکراری توکار نیاز دارید، پیاده‌سازی بالغ ⁨Raft⁩. اگه ⁨node⁩ها به هم بی‌اعتمادن، چارچوب بالغ ⁨BFT⁩ یا بلاکچین. اگه اصلاً نیاز به توافق نیست، ⁨replication⁩، ⁨lease⁩، یا ⁨retry⁩ ایدمپوتنت رو در نظر بگیرید.

مرز نسخه‌ی ⁨Kafka⁩ رو دقیق نگه دارید. از ⁨Kafka 4.0⁩ به بعد، ⁨KRaft⁩ تنها حالت ⁨metadata⁩ه. جدول اسلاید نگاشت‌های گزارش‌شده‌ی منبعه. نه رتبه‌بندی محصول.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Performance</div>

# Performance and Scaling

<div class="sc-lead">A write waits for a quorum before it commits.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="15" width="280" height="140" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="160" y="45" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Constraints</text>
    <text x="160" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Leader CPU · disk sync</text>
    <text x="160" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Network bandwidth</text>
    <text x="160" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Follower lag · entry size</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="320" y="15" width="280" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Latency note</text>
    <text x="460" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Cross-region quorum waits</text>
    <text x="460" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">pay cross-region RTT</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="620" y="15" width="280" height="140" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="760" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Scaling tools</text>
    <text x="760" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Batching · Pipelining</text>
    <text x="760" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Snapshots · Non-voting replicas</text>
    <text x="760" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Sharding / Multi-Raft</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="80" y="175" width="160" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="208" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Group A</text>
    <rect x="280" y="175" width="160" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="360" y="208" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Group B</text>
    <rect x="480" y="175" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="560" y="208" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Group C</text>
    <rect x="680" y="175" width="160" height="55" rx="10" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="760" y="208" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Group D</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه نوشتن قبل از ⁨commit⁩ منتظر ⁨quorum⁩ می‌مونه. اگه ⁨quorum⁩ بین‌منطقه‌ای باشه، تأخیر رفت‌وبرگشت بین‌منطقه‌ای رو می‌پردازی. محدودیت‌های اصلی منبع: ⁨CPU⁩ رهبر، تأخیر ⁨sync⁩ دیسک، پهنای باند شبکه، عقب‌افتادگی ⁨follower⁩، و اندازه و فرکانس ورودی ⁨log⁩.

ابزارهای مقیاس: ⁨Batching⁩ و ⁨Pipelining⁩ برای بهره‌وری بهتر. ⁨Snapshot⁩. کپی‌های بدون رأی. و ⁨Sharding⁩ یا ⁨Multi-Raft⁩. یعنی چند گروه مستقل توافق که داده رو روی ماشین‌ها پخش می‌کنن. منبع ⁨CockroachDB⁩ و ⁨TiKV⁩ رو به‌عنوان مثال‌هایی که از گروه‌های ⁨Raft⁩ زیاد استفاده می‌کنن نام می‌بره.

</div>
-->

---
layout: default
class: sc
section: Takeaways
---

<div class="sc-kicker">Takeaway</div>

# Final Takeaways

<div class="sc-lead">Protect critical shared decisions — keep consensus small and intentional.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.95rem; color:#eaf0f8">Consensus protects critical shared decisions</div>
    </div>
    <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.95rem; color:#eaf0f8">Safety through failures · liveness needs practical assumptions</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.95rem; color:#eaf0f8">Paxos, Raft, VR, and ZAB share quorum, leadership, epochs, and logs</div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.85rem; margin-bottom:0.4rem; border-color: rgba(251,113,133,0.4)">
      <div style="font-size:0.95rem; color:#fecaca">BFT handles malicious behavior at higher cost</div>
    </div>
    <div class="sc-card good sc-in" style="--d:.22s; padding:0.55rem 0.85rem">
      <div style="font-size:0.95rem; color:#a7f3d0">Use mature components · keep consensus intentional</div>
    </div>
  </div>
  <svg viewBox="0 0 420 260" class="sc-svg sc-in" style="--d:.2s">
    <rect x="40" y="15" width="340" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="210" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Guarantees</text>
    <ScArrow :x1="210" :y1="57" :x2="210" :y2="75" color="#6d829b" :width="2" />
    <rect x="40" y="78" width="340" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="210" y="105" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Quorum · Leadership · Log</text>
    <ScArrow :x1="210" :y1="120" :x2="210" :y2="138" color="#6d829b" :width="2" />
    <rect x="40" y="141" width="340" height="42" rx="10" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="210" y="168" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">Protocol choice · CFT or BFT</text>
    <ScArrow :x1="210" :y1="183" :x2="210" :y2="201" color="#6d829b" :width="2" />
    <rect x="40" y="204" width="340" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="210" y="231" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Scale with care · Multi-Raft</text>
  </svg>
</div>

<div class="sc-card sc-in mt-2" style="--d:.32s; padding:0.65rem 1rem; text-align:center; border-color: rgba(244,193,74,0.45)">
  <div style="font-size:1.05rem; color:#fde68a">The cheapest consensus is often the consensus you do not write yourself.</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨Consensus⁩ از تصمیم‌های حیاتی مشترک محافظت می‌کنه. ⁨Safety⁩ باید تو ⁨failure⁩ها برقرار بمونه. ⁨Liveness⁩ به فرض‌های عملی نیاز داره. ⁨Paxos⁩، ⁨Raft⁩، ⁨VR⁩ و ⁨ZAB⁩ تو ⁨quorum⁩، رهبری، نسل‌ها و ⁨log⁩ اشتراک دارن. ⁨BFT⁩ رفتار مخرب رو با هزینه‌ی بالاتر مدیریت می‌کنه.

از مؤلفه‌های بالغ استفاده کنید و توافق رو کوچک و هدفمند نگه دارید. ارزون‌ترین ⁨consensus⁩ اغلب همونیه که خودتون نمی‌نویسید. مرسی که تا آخر همراه بودید.

</div>
-->
