---
theme: default
title: Three-Phase Commit (3PC)
info: |
  Three-Phase Commit (3PC) — System Design Fundamentals, Session 114.
  A Persian-narrated educational video covering 2PC’s blocking problem,
  CanCommit / PreCommit / DoCommit, PreCommitted state, coordinator and
  participant state machines, timeout rules, recovery before and after
  PreCommit, network-partition limitations, latency and operational costs,
  comparison with 2PC, replicated coordination, consensus and Saga/Outbox
  alternatives, and the historical lesson of 3PC.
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
  ogTitle: Three-Phase Commit (3PC)
  ogDescription: Reducing blocking by adding one more decision step
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 114</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Atomic Commit</div>
<h1 style="font-size: 2.15rem; line-height: 1.08">Three-Phase Commit<br><span style="color:#f4c14a">(3PC)</span></h1>
<div class="mt-4 text-xl muted leading-snug">Reducing blocking by adding<br>one more decision step.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="145" y="12" width="170" height="52" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="36" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="230" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:11px">three decision rounds</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="185" y1="64" x2="70" y2="105" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="64" x2="230" y2="105" stroke="#2a3f5c" stroke-width="2" />
    <line x1="275" y1="64" x2="390" y2="105" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="db" :x="70" :y="145" :scale="0.45" label="Orders" :labelSize="12" />
    <ScGlyph kind="db" :x="230" :y="145" :scale="0.45" label="Payments" :labelSize="12" />
    <ScGlyph kind="db" :x="390" :y="145" :scale="0.45" label="Inventory" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="30" y="230" width="120" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="90" y="256" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">1 · CanCommit</text>
    <rect x="170" y="230" width="120" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="256" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2 · PreCommit</text>
    <rect x="310" y="230" width="120" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="370" y="256" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">3 · DoCommit</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="230" y="300" text-anchor="middle" fill="#93a6bd" style="font-size:11px">extra phase highlighted in gold</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهاردهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Three-Phase Commit⁩ یا همان ⁨3PC⁩ است: پاسخ به مشکل مسدود شدن در ⁨2PC⁩ با افزودن یک گام تصمیم دیگر.

در ⁨2PC⁩، وقتی شرکت‌کنندگان ⁨YES⁩ می‌دهند و وارد وضعیت ⁨PREPARED⁩ می‌شوند، ممکن است هماهنگ‌کننده قبل از اعلام تصمیم نهایی ناپدید شود. آن‌ها می‌دانند خودشان آماده‌اند، ولی نمی‌دانند بقیه چه رأی داده‌اند و آیا تصمیم نهایی گرفته شده یا نه. پس نه امن می‌توانند کامیت کنند و نه abort—مسدود می‌مانند.

⁨3PC⁩ همین بلاتکلیفی را هدف می‌گیرد: بین رأی مثبت و دستور کامیت نهایی، یک فاز ⁨PreCommit⁩ اضافه می‌کند تا خبر «همه ⁨YES⁩ داده‌اند» به همه برسد. در حدود دوازده تا پانزده دقیقه‌ی آینده فازها، وضعیت‌ها، قوانین ⁨timeout⁩، بازیابی، محدودیت پارتیشن شبکه، هزینه‌ها، و جایگزین‌های عملی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: 2PC Problem
---

<div class="sc-kicker">Motivation</div>

# The 2PC Problem: Prepared but Uncertain

<div class="sc-lead">Prepared participants need the decision — and cannot safely choose alone.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="330" y="10" width="260" height="55" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="460" y="35" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Coordinator unavailable</text>
    <text x="460" y="53" text-anchor="middle" fill="#93a6bd" style="font-size:11px">failed before sharing the decision</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="90" width="250" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="165" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">P1 · PREPARED</text>
    <text x="165" y="142" text-anchor="middle" fill="#fecaca" style="font-size:11px">Cannot safely commit</text>
    <rect x="335" y="90" width="250" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">P2 · PREPARED</text>
    <text x="460" y="142" text-anchor="middle" fill="#fecaca" style="font-size:11px">Cannot safely abort</text>
    <rect x="630" y="90" width="250" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="755" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">P3 · PREPARED</text>
    <text x="755" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Waiting in doubt</text>
  </g>
</svg>

<div class="sc-grid-2 mt-3" style="gap:0.65rem">
  <div class="sc-card good sc-in" style="--d:.24s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">What they know</div>
    <div class="mt-2 muted" style="font-size:0.92rem; line-height:1.45">“I voted YES” · “I can commit if told”</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.3s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">What they do not know</div>
    <div class="mt-2 muted" style="font-size:0.92rem; line-height:1.45">“Did everyone vote YES?” · “Did the coordinator decide?”</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این اسلاید همان انگیزه‌ی ⁨3PC⁩ است. شرکت‌کننده‌ی ⁨PREPARED⁩ می‌داند خودش ⁨YES⁩ داده و اگر دستور برسد می‌تواند کامیت کند؛ اما دو سؤال حیاتی بی‌پاسخ مانده: آیا همه ⁨YES⁩ داده‌اند؟ و آیا هماهنگ‌کننده اصلاً تصمیم گرفته؟

بدون این اطلاعات، نه کامیت امن است—چون ممکن است کسی ⁨NO⁩ داده باشد—و نه abort امن است—چون ممکن است هماهنگ‌کننده قبلاً ⁨COMMIT⁩ را اعلام کرده و دیگری کامیت کرده باشد. همین کمبود اطلاعات است که فاز اضافی ⁨PreCommit⁩ را توجیه می‌کند: قبل از دستور نهایی، «همه رأی مثبت دادند» باید به اشتراک گذاشته شود.

</div>
-->

---
layout: default
class: sc
section: Three Phases
---

<div class="sc-kicker">Protocol Overview</div>

# 3PC’s Three Phases

<div class="sc-lead">Share “everyone voted YES” before asking anyone to commit.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="280" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="160" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">1. CanCommit</text>
    <text x="160" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Can you commit?</text>
    <rect x="55" y="115" width="210" height="50" rx="10" fill="rgba(16,27,43,0.9)" stroke="#5eead4" />
    <text x="160" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Vote YES / NO</text>
    <text x="160" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">like 2PC prepare</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="320" y="20" width="280" height="220" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">2. PreCommit</text>
    <text x="460" y="82" text-anchor="middle" fill="#fde68a" style="font-size:13px">Everyone voted YES</text>
    <rect x="355" y="115" width="210" height="50" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="460" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">New shared knowledge</text>
    <text x="460" y="200" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">the addition beyond 2PC</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="620" y="20" width="280" height="220" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
    <text x="760" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">3. DoCommit</text>
    <text x="760" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Commit now</text>
    <rect x="655" y="115" width="210" height="50" rx="10" fill="rgba(16,27,43,0.9)" stroke="#34d399" />
    <text x="760" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Final commit instruction</text>
    <text x="760" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">complete the transaction</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان ⁨3PC⁩ سه فاز دارد. اول ⁨CanCommit⁩: هماهنگ‌کننده می‌پرسد آیا می‌توانید کامیت کنید؟ این از نظر نقش شبیه ⁨prepare⁩ در ⁨2PC⁩ است. دوم ⁨PreCommit⁩: اگر همه ⁨YES⁩ داده باشند، هماهنگ‌کننده همین واقعیت را اعلام می‌کند—«همه رأی مثبت دادند». سوم ⁨DoCommit⁩: حالا دستور نهایی کامیت صادر می‌شود.

ایده‌ی مرکزی همین فاز میانی است. قبل از اینکه کسی واقعاً کامیت کند، همه باید بدانند که گروه از رأی‌گیری عبور کرده است. همین دانش مشترک قرار است بعداً قوانین ⁨timeout⁩ و بازیابی را ممکن کند—البته فقط زیر فرض‌هایی که بعداً دقیق بررسی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: PreCommitted
---

<div class="sc-kicker">New State</div>

# The New State: PreCommitted

<div class="sc-lead">PreCommit means everyone voted YES — timeout progress is conditional.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">CanCommit YES</text>
    <text x="105" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local readiness</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="205" y="78" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="235" y="40" width="170" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="320" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">PreCommit</text>
    <text x="320" y="92" text-anchor="middle" fill="#fde68a" style="font-size:11px">group passed vote</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="420" y="78" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="450" y="40" width="170" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="535" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">DoCommit</text>
    <text x="535" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">commit now</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <path d="M320 110 L320 135 L535 135 L535 110" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
    <text x="430" y="152" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">timeout → commit · only under protocol assumptions</text>
  </g>
</svg>

<div class="sc-chips mt-4" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.32s; font-size:0.88rem">PreCommit means everyone voted YES</div>
  <div class="sc-chip gold sc-in" style="--d:.36s; font-size:0.88rem">PreCommitted participants know the group passed the vote</div>
  <div class="sc-chip sc-in" style="--d:.4s; font-size:0.88rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Timeout behavior depends on reliable failure detection</div>
</div>

<!--
<div dir="rtl" lang="fa">

وضعیت جدید ⁨PreCommitted⁩ یعنی شرکت‌کننده ⁨PreCommit⁩ را دریافت کرده و می‌داند گروه از رأی‌گیری عبور کرده است—همه ⁨YES⁩ داده‌اند. هنوز کامیت نهایی نکرده، ولی دانشش از وضعیت ⁨Uncertain⁩ بعد از رأی ⁨YES⁩ خیلی بیشتر است.

اگر ⁨DoCommit⁩ نرسد، تحت فرض‌های پروتکل ممکن است بعد از ⁨timeout⁩ به سمت کامیت برود. کلمه‌ی «ممکن است» مهم است: این پیشرفت به تشخیص شکست قابل‌اعتماد وابسته است. اگر ⁨timeout⁩ اشتباه باشد—مثلاً پیام فقط دیر شده—همان قوانینی که برای جلوگیری از مسدود شدن طراحی شده‌اند می‌توانند خطرناک شوند. این شکنندگی را تا پایان جلسه نگه می‌داریم.

</div>
-->

---
layout: default
class: sc
section: CanCommit
---

<div class="sc-kicker">Phase 1</div>

# Phase 1: CanCommit

<div class="sc-lead">YES means local readiness — not proof that everyone else voted YES.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="355" y="10" width="210" height="48" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="400" :y1="58" :x2="120" :y2="95" color="#5eead4" :width="2" />
    <ScArrow :x1="460" :y1="58" :x2="460" :y2="95" color="#5eead4" :width="2" />
    <ScArrow :x1="520" :y1="58" :x2="800" :y2="95" color="#5eead4" :width="2" />
    <text x="460" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">CanCommit</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="105" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="120" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Orders · YES</text>
    <text x="120" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">uncertain after YES</text>
    <rect x="380" y="105" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Payments · YES</text>
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">uncertain after YES</text>
    <rect x="720" y="105" width="160" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="800" y="135" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Inventory · NO</text>
    <text x="800" y="155" text-anchor="middle" fill="#fecaca" style="font-size:11px">→ send ABORT</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.4rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.28s; font-size:0.85rem">Coordinator asks every participant</div>
  <div class="sc-chip good sc-in" style="--d:.32s; font-size:0.85rem">YES: I can commit</div>
  <div class="sc-chip sc-in" style="--d:.36s; font-size:0.85rem; border-color:rgba(251,113,133,0.45); color:#fecaca">NO or no response: send ABORT</div>
  <div class="sc-chip gold sc-in" style="--d:.4s; font-size:0.85rem">YES does not prove everyone else voted YES</div>
</div>

<!--
<div dir="rtl" lang="fa">

در فاز اول، هماهنگ‌کننده از هر شرکت‌کننده می‌پرسد: می‌توانی کامیت کنی؟ ⁨YES⁩ یعنی آمادگی محلی؛ ⁨NO⁩ یا نبود پاسخ به‌موقع مسیر ⁨ABORT⁩ را باز می‌کند. از نظر نقش، شبیه رأی ⁨prepare⁩ در ⁨2PC⁩ است.

تفاوت مهم اینجاست: حتی بعد از ⁨YES⁩، شرکت‌کننده هنوز نمی‌داند آیا بقیه هم ⁨YES⁩ داده‌اند. او وارد وضعیت ⁨Uncertain⁩ می‌شود. اگر هماهنگ‌کننده قبل از ⁨PreCommit⁩ خراب شود، تحت قواعد پروتکل، شرکت‌کننده‌ی نامطمئن بعد از ⁨timeout⁩ می‌تواند abort کند—چون هنوز اثباتی نگرفته که همه رأی مثبت داده‌اند. این آزادی abort دقیقاً به خاطر نبود همان دانش گروهی است که فاز دوم می‌سازد.

</div>
-->

---
layout: default
class: sc
section: PreCommit
---

<div class="sc-kicker">Phase 2</div>

# Phase 2: PreCommit

<div class="sc-lead">All YES votes received — share that fact before anyone commits.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="320" y="10" width="280" height="70" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="460" y="62" text-anchor="middle" fill="#fde68a" style="font-size:12px">logs PRECOMMIT · sends PreCommit</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="380" :y1="80" :x2="120" :y2="120" color="#f4c14a" :width="2.2" />
    <ScArrow :x1="460" :y1="80" :x2="460" :y2="120" color="#f4c14a" :width="2.2" />
    <ScArrow :x1="540" :y1="80" :x2="800" :y2="120" color="#f4c14a" :width="2.2" />
    <text x="460" y="105" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">PRECOMMIT</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="130" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="155" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Orders</text>
    <text x="120" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:11px">log PRECOMMITTED</text>
    <rect x="380" y="130" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="155" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Payments</text>
    <text x="460" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:11px">log PRECOMMITTED</text>
    <rect x="720" y="130" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="800" y="155" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Inventory</text>
    <text x="800" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:11px">log PRECOMMITTED</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="120" :y1="185" :x2="400" :y2="220" color="#5eead4" :width="2" />
    <ScArrow :x1="460" :y1="185" :x2="460" :y2="220" color="#5eead4" :width="2" />
    <ScArrow :x1="800" :y1="185" :x2="520" :y2="220" color="#5eead4" :width="2" />
    <rect x="355" y="220" width="210" height="28" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="239" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">ACK · PreCommit received</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨PreCommit⁩ یعنی هماهنگ‌کننده از همه ⁨YES⁩ گرفته است. او ⁨PRECOMMIT⁩ را لاگ می‌کند و برای شرکت‌کنندگان می‌فرستد. هر شرکت‌کننده ⁨PRECOMMITTED⁩ را لاگ می‌کند و ⁨ACK⁩ می‌دهد.

هنوز کسی کامیت نکرده. اما حالا همه می‌دانند گروه قادر به کامیت بوده است. شرکت‌کنندگان باید حالت لازم برای تمام کردن کار را نگه دارند—چون یا ⁨DoCommit⁩ می‌آید، یا تحت فرض‌های پروتکل بعد از ⁨timeout⁩ ممکن است به سمت کامیت بروند. این فاز همان دانش گم‌شده‌ی اسلاید مشکل ⁨2PC⁩ را پر می‌کند.

</div>
-->

---
layout: default
class: sc
section: DoCommit
---

<div class="sc-kicker">Phase 3</div>

# Phase 3: DoCommit

<div class="sc-lead">Wait for all PreCommit acknowledgments — then send the final commit.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="260" y="10" width="400" height="60" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="35" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator · all PreCommit ACKs received</text>
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px">logs COMMIT · sends DOCOMMIT</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="380" :y1="70" :x2="120" :y2="110" color="#34d399" :width="2.2" />
    <ScArrow :x1="460" :y1="70" :x2="460" :y2="110" color="#34d399" :width="2.2" />
    <ScArrow :x1="540" :y1="70" :x2="800" :y2="110" color="#34d399" :width="2.2" />
    <text x="460" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">DOCOMMIT</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="40" y="120" width="160" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="120" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Orders</text>
    <text x="120" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Commit</text>
    <text x="120" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Release locks · Done</text>
    <rect x="380" y="120" width="160" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Payments</text>
    <text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Commit</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Release locks · Done</text>
    <rect x="720" y="120" width="160" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="800" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Inventory</text>
    <text x="800" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Commit</text>
    <text x="800" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Release locks · Done</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فاز نهایی وقتی شروع می‌شود که هماهنگ‌کننده همه‌ی ⁨ACK⁩های ⁨PreCommit⁩ را گرفته باشد. او ⁨COMMIT⁩ را لاگ می‌کند و ⁨DOCOMMIT⁩ می‌فرستد. شرکت‌کنندگان تراکنش محلی را کامل می‌کنند، قفل‌ها را آزاد می‌کنند، و کار تمام می‌شود.

چرا قبل از ⁨DoCommit⁩ منتظر همه‌ی ⁨ACK⁩ها می‌ماند؟ منبع توضیح می‌دهد که هدف این است هیچ شرکت‌کننده‌ای قبل از اینکه همه به ⁨precommit⁩ رسیده باشند کامیت نکند. این مرز، اساس منطق ایمنی بعدی است: تا وقتی همه ⁨PreCommitted⁩ نشده‌اند، دستور نهایی صادر نمی‌شود.

</div>
-->

---
layout: default
class: sc
section: Coordinator States
---

<div class="sc-kicker">State Machine</div>

# Coordinator States

<div class="sc-lead">Waiting → PreCommitting shares “everyone voted YES” before DoCommit.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="110" height="48" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="75" y="50" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Initial</text>
    <text x="145" y="48" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="170" y="20" width="130" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="235" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Waiting</text>
    <text x="235" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Send CanCommit</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="320" y="35" fill="#a7f3d0" style="font-size:11px" font-weight="700">All YES</text>
    <text x="320" y="55" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="350" y="15" width="160" height="58" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="430" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">PreCommitting</text>
    <text x="430" y="58" text-anchor="middle" fill="#fde68a" style="font-size:10px">new transition</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="530" y="35" fill="#a7f3d0" style="font-size:11px" font-weight="700">PreCommit ACKs</text>
    <text x="530" y="55" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="640" y="20" width="120" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="700" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Committing</text>
    <text x="700" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">DoCommit</text>
    <text x="775" y="48" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="800" y="20" width="100" height="48" rx="10" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="850" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Committed</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <path d="M235 68 L235 130 L430 130" fill="none" stroke="#fb7185" stroke-width="2" />
    <text x="280" y="120" fill="#fecaca" style="font-size:11px" font-weight="700">Any NO or timeout</text>
    <rect x="350" y="145" width="160" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="430" y="167" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Aborting</text>
    <text x="430" y="183" text-anchor="middle" fill="#93a6bd" style="font-size:10px">send ABORT</text>
    <text x="530" y="172" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="560" y="145" width="120" height="48" rx="10" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
    <text x="620" y="175" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Aborted</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Triggers: Send CanCommit · All YES · Any NO or timeout · PreCommit ACKs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی عمر هماهنگ‌کننده را دنبال کنید: از ⁨Initial⁩ با ارسال ⁨CanCommit⁩ به ⁨Waiting⁩ می‌رود. اگر همه ⁨YES⁩ بدهند، وارد ⁨PreCommitting⁩ می‌شود—همین انتقال جدید است که «همه رأی مثبت دادند» را قبل از دستور نهایی پخش می‌کند. بعد از گرفتن ⁨ACK⁩های ⁨PreCommit⁩، وارد ⁨Committing⁩ می‌شود و در نهایت ⁨Committed⁩.

اگر در ⁨Waiting⁩ هر ⁨NO⁩ یا ⁨timeout⁩ بیاید، مسیر ⁨Aborting⁩ و ⁨Aborted⁩ باز می‌شود. مفید بودن ⁨PreCommitting⁩ به قابل‌اعتماد بودن رفتار ⁨timeout⁩ وابسته است؛ بدون آن، دانش مشترک فاز میانی شکننده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Participant States
---

<div class="sc-kicker">State Machine</div>

# Participant States and Timeout Rules

<div class="sc-lead">Knowledge changes from uncertain to precommitted — timeout rules follow.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="100" height="45" rx="10" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="70" y="58" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Initial</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="135" y="45" fill="#a7f3d0" style="font-size:10px" font-weight="700">YES</text>
    <text x="140" y="62" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="165" y="25" width="130" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="230" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Uncertain</text>
    <text x="230" y="66" text-anchor="middle" fill="#93a6bd" style="font-size:10px">voted YES</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="310" y="45" fill="#fde68a" style="font-size:10px" font-weight="700">PRECOMMIT</text>
    <text x="315" y="62" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="360" y="25" width="150" height="55" rx="10" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="435" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">PreCommitted</text>
    <text x="435" y="66" text-anchor="middle" fill="#fde68a" style="font-size:10px">group passed vote</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="530" y="45" fill="#a7f3d0" style="font-size:10px" font-weight="700">DOCOMMIT</text>
    <text x="535" y="62" fill="#93a6bd" style="font-size:14px">→</text>
    <rect x="590" y="30" width="120" height="45" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="650" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Committed</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <path d="M70 75 L70 150 L230 150" fill="none" stroke="#fb7185" stroke-width="2" />
    <text x="100" y="140" fill="#fecaca" style="font-size:10px" font-weight="700">NO / ABORT</text>
    <rect x="165" y="165" width="130" height="45" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="230" y="193" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Aborted</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="340" y="115" width="250" height="42" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="5 4" />
    <text x="465" y="141" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Uncertain + timeout → Abort</text>
    <rect x="620" y="115" width="280" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-dasharray="5 4" />
    <text x="760" y="141" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">PreCommitted + timeout → Commit*</text>
    <text x="760" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">* if failure detection is reliable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دانش شرکت‌کننده از ⁨Uncertain⁩ به ⁨PreCommitted⁩ تغییر می‌کند. بعد از ⁨YES⁩ هنوز فقط آمادگی خودش را می‌داند؛ بعد از ⁨PRECOMMIT⁩ می‌داند گروه از رأی عبور کرده است. ⁨DOCOMMIT⁩ او را به ⁨Committed⁩ می‌برد؛ ⁨NO⁩ یا ⁨ABORT⁩ به ⁨Aborted⁩.

دو قاعده‌ی ⁨timeout⁩ را دقیق نگه دارید: ⁨Uncertain + timeout → Abort⁩؛ و ⁨PreCommitted + timeout → Commit⁩ فقط اگر تشخیص شکست قابل‌اعتماد باشد. شرکت‌کننده فقط در ⁨PreCommitted⁩ و فقط زیر آن فرض ممکن است بعد از انتظار کامیت کند—نه در وضعیت نامطمئن.

</div>
-->

---
layout: default
class: sc
section: Safety Logic
---

<div class="sc-kicker">Intended Safety</div>

# Why the Timeout Rules Are Supposed to Avoid Mixed Outcomes

<div class="sc-lead">No one commits before everyone reaches PreCommit.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="420" height="160" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="230" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Before PreCommit boundary</text>
    <rect x="60" y="75" width="150" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="135" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Uncertain</text>
    <rect x="250" y="75" width="150" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="325" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Uncertain</text>
    <text x="230" y="155" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">abort can still be possible</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="420" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">After PreCommit boundary</text>
    <rect x="520" y="75" width="150" height="50" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="595" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">PreCommitted</text>
    <rect x="710" y="75" width="150" height="50" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="785" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">PreCommitted</text>
    <text x="690" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">commit is the expected outcome</text>
  </g>
</svg>

<div class="sc-card mt-3 sc-in" style="--d:.26s; padding:0.75rem 1rem">
  <div style="font-size:0.98rem; color:#d5e0ee; line-height:1.4">Recovery may move uncertain participants to PreCommit, then commit — if everyone shares a consistent view.</div>
</div>

<!--
<div dir="rtl" lang="fa">

منطق ایمنی موردنظر پروتکل این است: هماهنگ‌کننده قبل از ⁨DoCommit⁩ منتظر همه‌ی ⁨ACK⁩های ⁨PreCommit⁩ می‌ماند، پس کسی قبل از رسیدن همه به ⁨PreCommit⁩ کامیت نمی‌کند. در سمت نامطمئن، abort هنوز ممکن است؛ در سمت ⁨PreCommitted⁩، نتیجه‌ی مورد انتظار کامیت است.

بازیابی هم از وضعیت‌های مشاهده‌شده استفاده می‌کند تا شرکت‌کنندگان را به سمت یک نتیجه‌ی مشترک ببرد—مثلاً شرکت‌کنندگان نامطمئن را به ⁨precommit⁩ و بعد کامیت بکشاند. اما همه‌ی این‌ها به یک پیش‌فرض وابسته است: همه باید تصویر سازگاری از جهان داشته باشند. اگر شبکه گروه را دو تکه کند، همین منطق می‌تواند بشکند—و آن را جداگانه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Fail Before PreCommit
---

<div class="sc-kicker">Recovery</div>

# Recovery: Failure Before PreCommit

<div class="sc-lead">Coordinator fails before PRECOMMIT — uncertain participants may abort.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="20" width="200" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">CanCommit replies</text>
    <text x="260" y="48" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="290" y="20" width="280" height="50" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="430" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Coordinator fails before PRECOMMIT</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="180" y="100" width="560" height="130" rx="14" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" />
    <rect x="230" y="125" width="200" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="330" y="158" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Participant · Uncertain</text>
    <text x="330" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no proof all voted YES</text>
    <rect x="490" y="125" width="200" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="590" y="158" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Timeout → ABORT</text>
    <text x="590" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">under protocol assumptions</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی اول بازیابی: هماهنگ‌کننده بعد از گرفتن پاسخ‌های ⁨CanCommit⁩، ولی قبل از فرستادن ⁨PRECOMMIT⁩، خراب می‌شود. شرکت‌کننده هنوز ⁨Uncertain⁩ است و اثباتی نگرفته که همه ⁨YES⁩ داده‌اند.

تحت فرض‌های گفته‌شده‌ی پروتکل، abort در این وضعیت امن می‌ماند: هنوز کسی نباید به مرحله‌ای رسیده باشد که کامیت را انتظار داشته باشد، چون مرز ⁨PreCommit⁩ رد نشده است. شرکت‌کننده بعد از ⁨timeout⁩ abort می‌کند و منتظر دانش گروهی نمی‌ماند—چون آن دانش هرگز نرسیده است.

</div>
-->

---
layout: default
class: sc
section: Fail After PreCommit
---

<div class="sc-kicker">Recovery</div>

# Recovery: Failure After PreCommit

<div class="sc-lead">PreCommitted participants know everyone voted YES — progress may be possible.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="200" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="130" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">PRECOMMIT ACKs done</text>
    <text x="250" y="48" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="280" y="20" width="300" height="50" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="430" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Coordinator fails before DoCommit</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="120" y="100" width="680" height="130" rx="14" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" />
    <rect x="170" y="125" width="240" height="80" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="290" y="158" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Participants · PRECOMMITTED</text>
    <text x="290" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">everyone voted YES</text>
    <rect x="470" y="125" width="270" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="605" y="158" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Timeout → Commit</text>
    <text x="605" y="180" text-anchor="middle" fill="#fde68a" style="font-size:11px">if failure detection is reliable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی دوم: شرکت‌کنندگان ⁨PRECOMMIT⁩ را گرفته و ⁨ACK⁩ داده‌اند، سپس هماهنگ‌کننده قبل از ⁨DoCommit⁩ خراب می‌شود. آن‌ها می‌دانند همه ⁨YES⁩ داده‌اند؛ دانش گروهی رسیده است.

تحت فرض‌های ⁨timeout⁩ قابل‌اعتماد، ممکن است بعد از انتظار به سمت کامیت بروند—چون نتیجه‌ی مورد انتظار در این سمت مرز، کامیت است. دوباره قید «اگر تشخیص شکست قابل‌اعتماد باشد» را جدی بگیرید: اگر فقط تأخیر شبکه باشد و نه شکست واقعی، پیشرفت زودهنگام می‌تواند با مشاهدات گروه دیگر ناسازگار شود.

</div>
-->

---
layout: default
class: sc
section: Recovery Map
---

<div class="sc-kicker">Recovery</div>

# Recovery Rules from Participant States

<div class="sc-lead">Observed states guide the outcome — only with a shared view of the world.</div>

<div class="grid grid-cols-2 gap-3 mt-2">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(52,211,153,0.4)">
    <div class="sc-chip good" style="font-size:0.68rem; padding:0.05rem 0.5rem">Any participant committed</div>
    <div class="mt-3" style="font-size:1.1rem; font-weight:700; color:#a7f3d0">→ Commit</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-chip" style="font-size:0.68rem; padding:0.05rem 0.5rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Any participant aborted</div>
    <div class="mt-3" style="font-size:1.1rem; font-weight:700; color:#fecaca">→ Abort</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.05rem 0.5rem">Any participant precommitted</div>
    <div class="mt-3" style="font-size:1rem; font-weight:700; color:#fde68a; line-height:1.35">→ Move uncertain to precommit, then commit</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem; border-color:rgba(148,163,184,0.4)">
    <div class="sc-chip" style="font-size:0.68rem; padding:0.05rem 0.5rem">All participants uncertain</div>
    <div class="mt-3" style="font-size:1.1rem; font-weight:700; color:#cbd5e1">→ Abort</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این نگاشت وضعیت به تصمیم، راهی برای فهم پروتکل است: اگر کسی کامیت کرده، نتیجه کامیت است؛ اگر کسی abort کرده، abort؛ اگر کسی ⁨precommitted⁩ است، شرکت‌کنندگان نامطمئن را به ⁨precommit⁩ ببرید و بعد کامیت کنید؛ و اگر همه نامطمئن‌اند، abort.

محدودیت را فراموش نکنید: این قواعد فقط وقتی امن‌اند که شرکت‌کنندگان در حال بازیابی همان جهان را ببینند و شبکه مشاهداتشان را دو تکه نکرده باشد. اگر یک گروه فقط ⁨PreCommitted⁩ ببیند و گروه دیگر فقط ⁨Uncertain⁩، همین جدول می‌تواند دو نتیجه‌ی متضاد بسازد.

</div>
-->

---
layout: default
class: sc
section: Partitions
---

<div class="sc-kicker">Limitation</div>

# Network Partitions Can Split the Outcome

<div class="sc-lead">Different groups can observe different states — and choose conflicting outcomes.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="400" height="200" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
    <text x="220" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Partition A</text>
    <rect x="70" y="80" width="300" height="55" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="220" y="113" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">sees PreCommitted</text>
    <rect x="70" y="155" width="300" height="45" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="220" y="183" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">→ COMMIT</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <line x1="450" y1="40" x2="450" y2="200" stroke="#fb7185" stroke-width="3" stroke-dasharray="8 6" />
    <text x="450" y="230" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">network split</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="500" y="20" width="400" height="200" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="700" y="55" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Partition B</text>
    <rect x="550" y="80" width="300" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="700" y="113" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">sees only Uncertain</text>
    <rect x="550" y="155" width="300" height="45" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="700" y="183" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">→ ABORT</text>
  </g>
</svg>

<div class="sc-card mt-2 sc-in" style="--d:.26s; padding:0.7rem 1rem; border-color:rgba(251,113,133,0.4)">
  <div style="font-size:0.98rem; color:#fecaca; font-weight:600">When the network heals, the transaction may have two outcomes.</div>
</div>

<!--
<div dir="rtl" lang="fa">

پیام تأخیری یا پارتیشن شبکه می‌تواند گروه‌ها را با واقعیت‌های متفاوت روبه‌رو کند. گروه ⁨A⁩ فقط ⁨PreCommitted⁩ می‌بیند و طبق قاعده به سمت ⁨COMMIT⁩ می‌رود؛ گروه ⁨B⁩ فقط ⁨Uncertain⁩ می‌بیند و abort می‌کند.

وقتی شبکه خوب شود، تراکنش ممکن است دو نتیجه داشته باشد—دقیقاً همان چیزی که کامیت اتمی باید جلویش را بگیرد. این نشان می‌دهد ⁨3PC⁩ تحت شرایط واقعی شبکه، به‌طور کلی غیرمسدودکننده یا امن نیست. رفتار غیرمسدودکننده‌اش مشروط است و به فرض‌هایی وابسته است که پارتیشن آن‌ها را نقض می‌کند.

</div>
-->

---
layout: default
class: sc
section: Rare in Production
---

<div class="sc-kicker">Why Rare</div>

# Why 3PC Is Rare in Production

<div class="sc-lead">Non-blocking behavior depends on predictable network and failure behavior.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="70" width="300" height="70" rx="14" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="800">3PC timeout decisions</text>
    <text x="460" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">need all four guarantees</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="20" y="15" width="250" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="145" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Messages not delayed forever</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="650" y="15" width="250" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="775" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Failures detected reliably</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="20" y="145" width="250" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="145" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Crashes stop cleanly</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="650" y="145" width="250" height="55" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="775" y="168" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">No network split</text>
    <text x="775" y="186" text-anchor="middle" fill="#fecaca" style="font-size:11px">partition violates this</text>
  </g>
</svg>

<div class="sc-card mt-3 sc-in" style="--d:.32s; padding:0.75rem 1rem; border-color:rgba(251,113,133,0.35)">
  <div style="font-size:1.05rem; font-weight:700; color:#fecaca">Real systems rarely get all of these guarantees.</div>
</div>

<!--
<div dir="rtl" lang="fa">

مدل شکست محدود ⁨3PC⁩ را ببینید: پیام‌ها برای همیشه دیر نمی‌شوند، شکست‌ها قابل‌اعتماد تشخیص داده می‌شوند، ماشین‌های کرش‌کرده تمیز متوقف می‌شوند، و شبکه به گروه‌های ایزوله شکسته نمی‌شود. تصمیم‌های مبتنی بر ⁨timeout⁩ فقط وقتی معنا دارند که این‌ها برقرار باشند.

شبکه‌های معمولی این ضمانت‌ها را یک‌جا نمی‌دهند. پارتیشن دقیقاً فرض «بدون شکاف شبکه» را نقض می‌کند و ⁨timeout⁩ را پرریسک می‌کند. پس ادعای غیرمسدود بودن را مثل منبع مشروط نگه دارید: تحت فرض‌های قوی ممکن است؛ در شرایط واقعی شبکه به‌طور کلی نه.

</div>
-->

---
layout: default
class: sc
section: Latency Cost
---

<div class="sc-kicker">Cost</div>

# Cost: More Latency and More Coordination

<div class="sc-lead">2PC needs two round trips; 3PC needs three — plus durable work each phase.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="20" y="30" fill="#99f6e4" style="font-size:14px" font-weight="800">2PC</text>
    <rect x="20" y="45" width="200" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Prepare / vote</text>
    <text x="235" y="75" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="260" y="45" width="200" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="360" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Decision / ack</text>
    <text x="500" y="75" fill="#93a6bd" style="font-size:13px" font-weight="700">2 round trips</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="20" y="130" fill="#fde68a" style="font-size:14px" font-weight="800">3PC</text>
    <rect x="20" y="145" width="170" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="105" y="175" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">CanCommit / vote</text>
    <text x="205" y="175" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="230" y="145" width="170" height="50" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="315" y="175" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">PreCommit / ack</text>
    <text x="415" y="175" fill="#93a6bd" style="font-size:16px">→</text>
    <rect x="440" y="145" width="170" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="525" y="175" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">DoCommit / done</text>
    <text x="650" y="175" fill="#fde68a" style="font-size:13px" font-weight="700">3 round trips</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.26s; font-size:0.88rem">Each phase may require log writes</div>
  <div class="sc-chip gold sc-in" style="--d:.3s; font-size:0.88rem">Across regions, the extra phase can be expensive</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨2PC⁩ معمولاً دو رفت‌وبرگشت هماهنگ‌کننده–شرکت‌کننده می‌خواهد؛ ⁨3PC⁩ سه تا. فاز اضافی یعنی یک دور هماهنگی بیشتر، و هر فاز ممکن است نوشتن لاگ پایدار هم داشته باشد.

به‌خصوص بین مناطق جغرافیایی، همان فاز اضافه می‌تواند گران باشد—بدون اینکه عدد دقیقی برای تأخیر ادعا کنیم. هزینه فقط پیام نیست؛ پایداری روی دیسک و فاصله‌ی شبکه هم جمع می‌شوند. برای کاهش مسدود شدن، تأخیر بیشتری می‌پردازید.

</div>
-->

---
layout: default
class: sc
section: Ops Cost
---

<div class="sc-kicker">Cost</div>

# Cost: More States, Recovery, and Operations

<div class="sc-lead">The price is not only extra code — operators must reason about more edge cases.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="85" width="300" height="60" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="122" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Operational complexity</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="20" width="240" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">States</text>
    <text x="160" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">uncertain &amp; precommitted behavior</text>
    <line x1="200" y1="90" x2="340" y2="100" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="640" y="20" width="240" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="760" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Messages</text>
    <text x="760" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">PreCommit and acknowledgment</text>
    <line x1="720" y1="90" x2="580" y2="100" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="160" width="240" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="160" y="188" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Recovery</text>
    <text x="160" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">participants may query each other</text>
    <line x1="200" y1="160" x2="340" y2="145" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="640" y="160" width="240" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="760" y="188" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Operations</text>
    <text x="760" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">more timeout tuning &amp; edge cases</text>
    <line x1="720" y1="160" x2="580" y2="145" stroke="#2a3f5c" stroke-width="2" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هزینه فقط چند خط کد اضافه نیست. وضعیت‌های ⁨uncertain⁩ و ⁨precommitted⁩ رفتار متفاوت می‌خواهند؛ پیام ⁨PreCommit⁩ و ⁨ACK⁩ مسیرهای بیشتری می‌سازند؛ بازیابی ممکن است شرکت‌کنندگان را به پرس‌وجو از یکدیگر وادارد؛ و عملیات باید ⁨timeout⁩ها و حالت‌های مرزی بیشتری تنظیم و درک کند.

اپراتورها باید درباره‌ی ⁨timeout⁩، پارتیشن، ری‌استارت، و دیسک‌های کند هم فکر کنند. هر فرض شکننده‌ی پروتکل، یک سؤال عملیاتی می‌شود: اگر تشخیص شکست اشتباه باشد، سیستم چه می‌کند؟

</div>
-->

---
layout: default
class: sc
section: 3PC vs 2PC
---

<div class="sc-kicker">Comparison</div>

# 3PC vs 2PC

<div class="sc-lead">Conservative blocking versus progress under stronger assumptions.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.65rem 0.85rem; border-color:rgba(94,234,212,0.35)">
    <div class="sc-chip teal" style="font-size:0.65rem; padding:0.02rem 0.45rem">2PC</div>
    <div class="mt-2" style="font-size:0.88rem; line-height:1.45">
      <div><span style="color:#93a6bd">Goal:</span> <span style="color:#d5e0ee">atomic commit</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Phases:</span> <span style="color:#99f6e4; font-weight:700">2</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Coordinator failure:</span> <span style="color:#fecaca">prepared participants can block</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Partitions:</span> <span style="color:#d5e0ee">blocks rather than guessing</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Production:</span> <span style="color:#d5e0ee">common in some DB / XA contexts</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Value:</span> <span style="color:#99f6e4">practical baseline</span></div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.85rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.02rem 0.45rem">3PC</div>
    <div class="mt-2" style="font-size:0.88rem; line-height:1.45">
      <div><span style="color:#93a6bd">Goal:</span> <span style="color:#d5e0ee">atomic commit with less blocking</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Phases:</span> <span style="color:#fde68a; font-weight:700">3</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Coordinator failure:</span> <span style="color:#fde68a">progress may be possible with reliable timeouts</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Partitions:</span> <span style="color:#fecaca">may make conflicting decisions</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Production:</span> <span style="color:#fecaca">rare</span></div>
      <div class="mt-1"><span style="color:#93a6bd">Value:</span> <span style="color:#fde68a">teaching coordination limits</span></div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

بده‌بستان را خلاصه کنید: ⁨2PC⁩ محافظه‌کار است و ممکن است مسدود شود، ولی به‌جای حدس زدن منتظر می‌ماند. ⁨3PC⁩ می‌کوشد مسدود شدن را کم کند، اما به فرض‌هایی تکیه می‌کند که در شبکه‌های واقعی سخت تضمین می‌شوند و در پارتیشن ممکن است تصمیم‌های متضاد بسازد.

⁨2PC⁩ هنوز در برخی زمینه‌های پایگاه داده و ⁨XA⁩ دیده می‌شود؛ ⁨3PC⁩ در تولید نادر است. ارزش ماندگارش بیشتر آموزشی است: نشان می‌دهد کاهش مسدود شدن رایگان نیست و به ضمانت‌های قوی زمان‌بندی، شکست و ارتباط وابسته است.

</div>
-->

---
layout: default
class: sc
section: Replicated Coord
---

<div class="sc-kicker">Practical Alternative</div>

# Practical Alternative: 2PC with Replicated Coordination

<div class="sc-lead">Keep atomic commit; make the decision point recoverable with replication.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="280" y="20" width="360" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Coordinator decision state</text>
    <text x="460" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px">replicated across nodes</text>
    <text x="460" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:11px">consensus · replication · transaction records</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="80" y="140" width="180" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="170" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Replica A</text>
    <rect x="370" y="140" width="180" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Replica B</text>
    <rect x="660" y="140" width="180" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Replica C</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="350" y1="110" x2="170" y2="140" stroke="#2a3f5c" stroke-width="2" />
    <line x1="460" y1="110" x2="460" y2="140" stroke="#2a3f5c" stroke-width="2" />
    <line x1="570" y1="110" x2="750" y2="140" stroke="#2a3f5c" stroke-width="2" />
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.28s; font-size:0.85rem">Keep atomic commit</div>
  <div class="sc-chip gold sc-in" style="--d:.32s; font-size:0.85rem">Coordination still has costs</div>
  <div class="sc-chip sc-in" style="--d:.36s; font-size:0.85rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Some parts may remain unavailable during a partition</div>
</div>

<!--
<div dir="rtl" lang="fa">

یک مسیر عملی این است که کامیت اتمی را نگه دارید، ولی وضعیت تصمیم هماهنگ‌کننده را با اجماع، تکثیر، یا رکوردهای تراکنش تکثیر کنید تا نقطه‌ی تصمیم قابل‌بازیابی شود—بدون اتکا به قوانین ⁨timeout⁩ی ⁨3PC⁩.

هماهنگی همچنان هزینه دارد. و در پارتیشن، ممکن است بخش‌هایی از سیستم همچنان در دسترس نباشند. این جایگزین مشکل را جادویی حل نمی‌کند؛ نقطه‌ی تصمیم را مقاوم‌تر می‌کند، ولی بهای هماهنگی و محدودیت دسترسی در شکاف شبکه را حذف نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Consensus & Saga
---

<div class="sc-kicker">Practical Alternative</div>

# Practical Alternative: Consensus and Service Workflow Patterns

<div class="sc-lead">Different tools for replicated state versus multi-service workflows.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.05rem 0.5rem">Paxos / Raft</div>
    <div class="mt-3" style="font-size:1rem; font-weight:700; color:#99f6e4; line-height:1.35">Agreement on replicated state</div>
    <div class="mt-3 muted" style="font-size:0.9rem; line-height:1.4">A majority can continue safely. Consensus does not make every partition available.</div>
    <svg viewBox="0 0 380 70" class="sc-svg mt-3">
      <circle cx="80" cy="35" r="22" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
      <circle cx="190" cy="35" r="22" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
      <circle cx="300" cy="35" r="22" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3" />
      <text x="190" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">majority continues</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.05rem 0.5rem">Saga / Outbox</div>
    <div class="mt-3" style="font-size:1rem; font-weight:700; color:#fde68a; line-height:1.35">Eventual consistency for service workflows</div>
    <div class="mt-3 muted" style="font-size:0.9rem; line-height:1.4">Local transactions, compensation, and reliable event publishing.</div>
    <svg viewBox="0 0 380 70" class="sc-svg mt-3">
      <rect x="20" y="15" width="90" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="65" y="38" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">local tx</text>
      <text x="125" y="38" fill="#93a6bd" style="font-size:14px">→</text>
      <rect x="145" y="15" width="90" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="190" y="38" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">events</text>
      <text x="250" y="38" fill="#93a6bd" style="font-size:14px">→</text>
      <rect x="270" y="15" width="90" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="315" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size:10px" font-weight="700">compensate</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو جایگزین دیگر را از هم جدا کنید. ⁨Paxos⁩ و ⁨Raft⁩ برای توافق روی وضعیت تکثیرشده‌اند؛ اکثریت می‌تواند امن ادامه دهد، ولی اجماع هر پارتیشنی را در دسترس نمی‌کند. این ابزار متادیتای تکثیرشده است، نه جایگزین عمومی برای هر تراکنش چندسرویسی.

⁨Saga⁩ و ⁨Outbox⁩ برای جریان‌های کاری سرویس‌ها سازگاری نهایی می‌خواهند: تراکنش محلی، جبران، و انتشار قابل‌اطمینان رویداد. این الگوها وضعیت‌های میانی و بازیابی بر اساس معنای کسب‌وکار را می‌پذیرند—نه کامیت اتمی همزمان در همه‌ی سرویس‌ها. جزئیات پروتکل فراتر از منبع را اضافه نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: History & Lesson
---

<div class="sc-kicker">Context</div>

# Historical Context and Main Lesson

<div class="sc-lead">An elegant protocol can still be the wrong production tool.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="220" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="130" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Early 1980s</text>
    <text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">research improvement</text>
    <text x="130" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">over 2PC</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="260" y="90" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="290" y="25" width="180" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="380" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Databases</text>
    <text x="380" y="66" text-anchor="middle" fill="#93a6bd" style="font-size:10px">optimized 2PC-style commit</text>
    <rect x="500" y="25" width="200" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="600" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Distributed systems</text>
    <text x="600" y="66" text-anchor="middle" fill="#93a6bd" style="font-size:10px">consensus-backed metadata</text>
    <rect x="730" y="25" width="170" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="815" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Services</text>
    <text x="815" y="66" text-anchor="middle" fill="#93a6bd" style="font-size:10px">sagas · outbox · reconcile</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="290" y="105" width="610" height="55" rx="12" fill="rgba(16,27,43,0.85)" stroke="#2a3f5c" />
    <text x="595" y="138" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">Avoiding blocking requires strong timing, failure, and communication guarantees</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.4rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.3s; font-size:0.82rem">Databases: optimized 2PC-style commit</div>
  <div class="sc-chip sc-in" style="--d:.34s; font-size:0.82rem">Distributed systems: consensus-backed metadata</div>
  <div class="sc-chip sc-in" style="--d:.38s; font-size:0.82rem">Service architectures: sagas, idempotency, outbox, reconciliation</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨3PC⁩ در اوایل دهه‌ی ۱۹۸۰ به‌عنوان بهبود پژوهشی نسبت به ⁨2PC⁩ معرفی شد. ارزش ماندگارش بیشتر این درس است: برای اجتناب از مسدود شدن، به ضمانت‌های قوی درباره‌ی زمان‌بندی، شکست‌ها و ارتباط نیاز دارید.

صنعت مسیرهای دیگری رفت: پایگاه‌داده‌ها اغلب کامیت به سبک ⁨2PC⁩ی بهینه‌شده؛ سیستم‌های توزیع‌شده متادیتای پشتوانه‌ی اجماع؛ و معماری سرویس‌ها ⁨saga⁩، ⁨idempotency⁩، ⁨outbox⁩ و reconciliation. یک پروتکل زیبا وقتی فرض‌هایش برقرار نباشد، هنوز می‌تواند ابزار اشتباه تولید باشد.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary — Less Blocking Has a Cost

<div class="sc-lead">Extra shared knowledge enables conditional progress — and partition risk.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="15" y="25" width="160" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="95" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Extra phase</text>
    <text x="95" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">PreCommit</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="190" y="70" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="215" y="25" width="180" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="305" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">More shared knowledge</text>
    <text x="305" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">everyone voted YES</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="410" y="70" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="435" y="25" width="200" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="535" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Progress under assumptions</text>
    <text x="535" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reliable failure detection</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="650" y="70" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="675" y="25" width="225" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="787" y="58" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Risk under partitions</text>
    <text x="787" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">split outcomes possible</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.4rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.3s; font-size:0.8rem">CanCommit → PreCommit → DoCommit</div>
  <div class="sc-chip gold sc-in" style="--d:.34s; font-size:0.8rem">PreCommit tells participants everyone voted YES</div>
  <div class="sc-chip sc-in" style="--d:.38s; font-size:0.8rem">Timeout recovery depends on reliable failure detection</div>
  <div class="sc-chip sc-in" style="--d:.42s; font-size:0.8rem; border-color:rgba(251,113,133,0.45); color:#fecaca">Partitions can split outcomes</div>
  <div class="sc-chip sc-in" style="--d:.46s; font-size:0.8rem">3PC is mainly useful for understanding coordination limits</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨CanCommit⁩، بعد ⁨PreCommit⁩، بعد ⁨DoCommit⁩. ⁨PreCommit⁩ به شرکت‌کنندگان می‌گوید همه ⁨YES⁩ داده‌اند. بازیابی مبتنی بر ⁨timeout⁩ به تشخیص شکست قابل‌اعتماد وابسته است. پارتیشن می‌تواند نتایج را دو تکه کند. و ⁨3PC⁩ عمدتاً برای فهم محدودیت‌های هماهنگی مفید است.

نتیجه‌ی منبع را با خود ببرید: اجتناب از مسدود شدن رایگان نیست و به فرض‌های قوی درباره‌ی زمان‌بندی، شکست‌ها و ارتباط وابسته است. ممنون که تا پایان همراه بودید.

</div>
-->
