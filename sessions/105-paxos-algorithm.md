---
theme: default
title: Paxos Algorithm
info: |
  Paxos Algorithm — System Design Fundamentals, Session 105.
  A Persian-narrated educational video covering single-value consensus guarantees,
  why simple designs fail, proposer/acceptor/learner roles, quorum intersection,
  proposal numbers, Prepare/Promise and Accept/Accepted phases, value selection
  safety, livelock, acceptor durability, learners, Multi-Paxos, log gaps,
  membership changes, Paxos variants, and production implementations.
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
  ogTitle: Paxos Algorithm
  ogDescription: The foundation of consensus in crash-prone distributed systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 105</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Paxos Algorithm</h1>
<div class="mt-4 text-xl muted leading-snug">The Foundation of Consensus in<br>Crash-Prone Distributed Systems</div>
<div class="sc-chips mt-5" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.12s; white-space:normal">Single-Value Consensus to Replicated Logs</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="110" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="75" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P₁</text>
    <text x="75" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Proposer</text>
    <rect x="160" y="20" width="110" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="215" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P₂</text>
    <text x="215" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Proposer</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="75" y1="90" x2="100" y2="145" stroke="#2a3f5c" stroke-width="2" />
    <line x1="215" y1="90" x2="230" y2="145" stroke="#2a3f5c" stroke-width="2" />
    <line x1="75" y1="90" x2="230" y2="145" stroke="#2a3f5c" stroke-width="2" opacity="0.5" />
    <line x1="215" y1="90" x2="360" y2="145" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <circle cx="100" cy="175" r="32" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="100" y="172" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₁</text>
    <text x="100" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:10px">promise</text>
    <circle cx="230" cy="175" r="32" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="172" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₂</text>
    <text x="230" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:10px">promise</text>
    <circle cx="360" cy="175" r="32" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="360" y="172" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₃</text>
    <text x="360" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:10px">promise</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <line x1="230" y1="207" x2="230" y2="245" stroke="#2a3f5c" stroke-width="2" />
    <rect x="130" y="250" width="200" height="50" rx="12" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" stroke-width="2" />
    <text x="230" y="272" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">Learners</text>
    <text x="230" y="290" text-anchor="middle" fill="#93a6bd" style="font-size:11px">discover chosen value</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و پنجم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ الگوریتم ⁨Paxos⁩. پایه‌ی کلاسیک توافق تو سیستم‌های توزیع‌شده‌ای که ⁨crash⁩ می‌کنن.

⁨Paxos⁩ الگوریتمیه که به یه گروه از ⁨node⁩ها اجازه می‌ده روی دقیقاً یه مقدار به یه تصمیم مشترک برسن. حتی وقتی پیام‌ها تأخیر دارن، ⁨node⁩ها ⁨crash⁩ می‌کنن، یا پیشنهاددهنده‌ها با هم رقابت می‌کنن. هسته‌ی پروتکل تک‌مقداری نسبتاً فشرده‌ست. چیزی که واقعاً مهمه اینه که ضمانت‌های ⁨Safety⁩ رو بفهمید، و این‌که چطور جلوی تصمیم‌های متناقض رو می‌گیره.

تو حدود دوازده تا پانزده دقیقه‌ی بعد، از مسئله‌ی تک‌مقداری شروع می‌کنیم، نقش‌ها و ⁨Quorum⁩ رو می‌بینیم، دو فاز ⁨Prepare⁩ و ⁨Accept⁩ رو با جزئیات طی می‌کنیم، بعد می‌رسیم به ⁨Multi-Paxos⁩، بازیابی ⁨log⁩، تغییر عضویت، واریانت‌ها و پیاده‌سازی‌های ⁨production⁩.

</div>
-->

---
layout: default
class: sc
section: Guarantees
---

<div class="sc-kicker">Single-Value Consensus</div>

# The Single-Value Problem & Guarantees

<div class="sc-lead">Goal: a group of nodes must agree on exactly one value</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Validity</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Only a proposed value can be chosen</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Agreement</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Two different values cannot both be chosen</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Termination</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">A value gets chosen once the system is stable enough</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <circle cx="120" cy="70" r="34" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="120" y="66" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">A</text>
    <text x="120" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:11px">propose</text>
    <circle cx="250" cy="70" r="34" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="250" y="66" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">B</text>
    <text x="250" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:11px">propose</text>
    <ScArrow :x1="290" :y1="70" :x2="420" :y2="70" color="#6d829b" :width="2" />
    <rect x="430" y="40" width="200" height="60" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="530" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Chosen: one</text>
    <text x="740" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:13px">never both</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="40" y="125" width="400" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="240" y="151" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Safety (Validity + Agreement) is ALWAYS protected</text>
    <rect x="470" y="125" width="410" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="675" y="151" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Progress depends on stability &amp; majority reachability</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مرز دقیق مسئله‌ی ⁨Single-Value Consensus⁩ اینه. یه گروه از ⁨node⁩ها باید روی دقیقاً یه مقدار توافق کنن. سه تا ضمانت داریم. ⁨Validity⁩: فقط مقداری که واقعاً پیشنهاد شده انتخاب بشه. ⁨Agreement⁩: دو تا مقدار متفاوت هم‌زمان انتخاب نشن. ⁨Termination⁩: وقتی سیستم به‌اندازه‌ی کافی پایدار شد، مقداری انتخاب بشه.

فرق حیاتی بین ⁨Safety⁩ و پیشرفته. ⁨Validity⁩ به‌علاوه‌ی ⁨Agreement⁩ همیشه محافظت می‌شن. حتی تو ⁨partition⁩ شبکه یا ⁨crash⁩. ولی پیشرفت و ⁨Termination⁩ به پایداری شبکه، دسترسی اکثریت، و یه پیشنهاددهنده‌ی بی‌وقفه وابسته‌ان. یعنی ⁨Paxos⁩ ممکنه موقتاً متوقف بشه، ولی هیچ‌وقت تصمیم متناقض نمی‌سازه.

</div>
-->

---
layout: default
class: sc
section: Failures of Simple Designs
---

<div class="sc-kicker">Motivation</div>

# Why Simple Designs Fail

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fda4af">Flaw 1 · Single Acceptor</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Easy to design, but a single point of failure</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">If the acceptor crashes before broadcasting, the chosen value is lost</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fda4af">Flaw 2 · First Proposal Wins</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Acceptors accept the first value received</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Split votes when proposals race — no clean recovery path</div>
  </div>
</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.24s">
    <text x="200" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Acceptor crash</text>
    <rect x="80" y="40" width="100" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="130" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">P</text>
    <ScArrow :x1="190" :y1="62" :x2="250" :y2="62" color="#6d829b" :width="2" />
    <circle cx="300" cy="62" r="28" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
    <text x="300" y="58" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="800">A</text>
    <text x="300" y="74" text-anchor="middle" fill="#fda4af" style="font-size:10px">crash</text>
    <text x="200" y="120" text-anchor="middle" fill="#fda4af" style="font-size:12px">value lost before broadcast</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <line x1="460" y1="20" x2="460" y2="175" stroke="#2a3f5c" stroke-width="1.5" />
    <text x="700" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Split vote · 4 acceptors</text>
    <circle cx="560" cy="70" r="26" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="560" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">A</text>
    <circle cx="640" cy="70" r="26" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="640" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">A</text>
    <circle cx="720" cy="70" r="26" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="720" y="75" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="800">B</text>
    <circle cx="800" cy="70" r="26" fill="rgba(148,163,184,0.16)" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3" />
    <text x="800" y="75" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="800">?</text>
    <text x="700" y="125" text-anchor="middle" fill="#fde68a" style="font-size:13px">2 accept A · 1 accepts B</text>
    <text x="700" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">later nodes cannot tell if a majority already formed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا طراحی‌های شهودی شکست می‌خورن؟ اول، یه ⁨Acceptor⁩ واحد. طراحی آسونه، ولی ⁨SPOF⁩ه. اگه ⁨acceptor⁩ قبل از پخش مقدار ⁨crash⁩ کنه، مقدار انتخاب‌شده از بین می‌ره.

دوم، قانون «اولین پیشنهاد برنده‌ست» با چند تا ⁨acceptor⁩. هر ⁨acceptor⁩ اولین مقداری که می‌بینه رو قبول می‌کنه. وقتی پیشنهادها مسابقه می‌دن، رأی‌ها می‌شکنن. مثلاً از چهار ⁨acceptor⁩، دو تا ⁨A⁩ و یکی ⁨B⁩. مسیر بازیابی تمیز نیست. ⁨node⁩های بعدی نمی‌فهمن آیا قبلاً اکثریتی شکل گرفته یا نه. چیزی که کم داریم، راهیه که تازه‌وارد بفهمه آیا مقدار قبلی ممکنه انتخاب شده باشه.

</div>
-->

---
layout: default
class: sc
section: Roles
---

<div class="sc-kicker">Roles</div>

# Paxos Roles: The Safety Boundary

<div class="sc-lead">Logical roles, not necessarily separate machines</div>

<div class="sc-grid-3 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Proposer</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Starts a proposal and drives the protocol</div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Tracks: proposal number</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Acceptor</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Votes and remembers promises / values</div>
    <div class="sc-chip gold mt-4" style="white-space:normal">Tracks: highest promise, last accepted</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:1rem; border-color: rgba(167,139,250,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#ddd6fe">Learner</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Discovers and applies the chosen value</div>
    <div class="sc-chip" style="white-space:normal; border-color:rgba(167,139,250,0.45); color:#ddd6fe">Reads the decided outcome</div>
  </div>
</div>

<div class="sc-card sc-in mt-4" style="--d:.36s; padding:0.85rem 1.1rem; text-align:center">
  <span style="color:#fde68a; font-weight:700">Acceptors form the safety boundary of the cluster</span>
  <span class="muted"> — their persisted state protects earlier decisions</span>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا نقش منطقی داریم. ⁨Proposer⁩ پیشنهاد رو شروع می‌کنه و پروتکل رو جلو می‌بره. شماره‌ی پیشنهاد رو نگه می‌داره. ⁨Acceptor⁩ رأی می‌ده و ⁨promise⁩ها و مقدارها رو یادش می‌مونه. بالاترین ⁨Promise⁩ و آخرین پیشنهاد پذیرفته‌شده رو دنبال می‌کنه. ⁨Learner⁩ مقدار انتخاب‌شده رو کشف می‌کنه و اعمال می‌کنه.

اینا نقش‌های منطقی‌ان، نه لزوماً ماشین‌های جدا. تو ⁨production⁩ اغلب داخل یه سرور چند تا نقش با هم زندگی می‌کنن. نکته‌ی کلیدی: ⁨Acceptor⁩ها مرز ⁨Safety⁩ خوشه‌ان. چون ⁨state⁩ پایدارشون تضمین می‌کنه تصمیم‌های قبلی هیچ‌وقت بازنویسی نشن.

</div>
-->

---
layout: default
class: sc
section: Quorums
---

<div class="sc-kicker">Quorum Intersection</div>

# Quorums & Failure Tolerance ($2f + 1$)

<div class="sc-lead">Any two majorities must overlap — at least one acceptor in every future quorum knows the past</div>

<div class="sc-grid-2 mt-2" style="gap:1rem; align-items:start">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 0.95rem; margin-bottom:0.55rem">
      <div style="font-size:1rem"><span style="color:#fde68a; font-weight:800">$2f+1$</span> acceptors tolerate <span style="color:#99f6e4; font-weight:700">$f$</span> crash failures</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.9rem; margin-bottom:0.45rem">
      <div class="sc-card-sub" style="line-height:1.4">3 acceptors → tolerate 1 · Quorum = 2</div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.9rem; margin-bottom:0.45rem">
      <div class="sc-card-sub" style="line-height:1.4">5 acceptors → tolerate 2 · Quorum = 3</div>
    </div>
    <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem 0.9rem">
      <div class="sc-card-sub" style="line-height:1.4">7 acceptors → tolerate 3 · Quorum = 4</div>
    </div>
  </div>
  <svg viewBox="0 0 420 250" class="sc-svg sc-in" style="--d:.2s">
    <circle cx="150" cy="130" r="95" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2.5" />
    <circle cx="270" cy="130" r="95" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2.5" />
    <circle cx="100" cy="100" r="18" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
    <text x="100" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">A₁</text>
    <circle cx="100" cy="160" r="18" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
    <text x="100" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">A₂</text>
    <circle cx="210" cy="130" r="22" fill="rgba(167,139,250,0.3)" stroke="#a78bfa" stroke-width="2.5" />
    <text x="210" y="135" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">A₃</text>
    <circle cx="320" cy="100" r="18" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <text x="320" y="105" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">A₄</text>
    <circle cx="320" cy="160" r="18" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <text x="320" y="165" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">A₅</text>
    <text x="130" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px">Quorum Q₁</text>
    <text x="300" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px">Quorum Q₂</text>
    <text x="210" y="235" text-anchor="middle" fill="#ddd6fe" style="font-size:12px">Overlap at A₃ · 5-node cluster</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

اندازه‌ی ⁨Quorum⁩ و تحمل شکست. خوشه‌ای با $2f+1$ تا ⁨acceptor⁩، $f$ تا ⁨crash⁩ رو تحمل می‌کنه. سه ⁨acceptor⁩ یه ⁨failure⁩ رو با ⁨Quorum⁩ دوتایی. پنج تا، دو ⁨failure⁩ رو با سه. هفت تا، سه ⁨failure⁩ رو با چهار.

اصل مرکزی: هر دو اکثریت باید هم‌پوشانی داشته باشن. ضمانت ریاضی اینه که هر ⁨Quorum⁩ اکثریت آینده به اندازه‌ی $f+1$، حداقل یه ⁨node⁩ از هر ⁨Quorum⁩ اکثریت گذشته به اندازه‌ی $f+1$ رو تو خودش داره. پس حداقل یه ⁨acceptor⁩ تو هر ⁨Quorum⁩ آینده، گذشته رو می‌دونه. و همین ⁨Safety⁩ رو نگه می‌داره.

</div>
-->

---
layout: default
class: sc
section: Proposal Numbers
---

<div class="sc-kicker">Ordering</div>

# Proposal Numbers: Safe Logical Ordering

<div class="sc-lead">Every proposal needs a unique, monotonically increasing number $n$</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="160" y="25" width="600" height="90" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="2" />
    <rect x="190" y="45" width="250" height="50" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="315" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Counter</text>
    <text x="315" y="88" text-anchor="middle" fill="#99f6e4" style="font-size:20px" font-weight="800">42</text>
    <text x="460" y="78" text-anchor="middle" fill="#6d829b" style="font-size:22px" font-weight="700">|</text>
    <rect x="490" y="45" width="240" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="610" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Proposer ID</text>
    <text x="610" y="88" text-anchor="middle" fill="#fde68a" style="font-size:20px" font-weight="800">2</text>
  </g>
</svg>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.22s; padding:0.85rem 1rem">
    <div class="sc-card-sub" style="line-height:1.4"><span style="color:#99f6e4; font-weight:700">Proposer ID</span> guarantees global uniqueness</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4"><span style="color:#fde68a; font-weight:700">Counter</span> ensures forward progress</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.85rem 1rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-sub" style="line-height:1.4">If a proposer sees a higher number, it must jump above it before retrying</div>
    <div class="sc-chip mt-3" style="white-space:normal">Not timestamps — safe logical ordering</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هر پیشنهاد به یه شماره‌ی یکتا و یکنواخت افزایشی $n$ نیاز داره. ساختار رایج جفت ⁨(Counter, Proposer ID)⁩ه. ⁨Proposer ID⁩ یکتایی سراسری رو تضمین می‌کنه. ⁨Counter⁩ پیشرفت رو به جلو رو. اگه پیشنهاددهنده‌ای شماره‌ی بالاتری ببینه، قبل از تلاش مجدد باید از اون بالاتر بپره.

مهم: شماره‌های پیشنهاد ⁨timestamp⁩ نیستن. ساختارهای ترتیب منطقی‌ان. همین باعث می‌شه پیشنهاددهنده‌های هم‌زمان هیچ‌وقت شماره‌ی برخوردی نسازن و بتونن تمیز تلاش‌های قدیمی‌تر رو ⁨preempt⁩ کنن.

</div>
-->

---
layout: default
class: sc
section: Two Phases
---

<div class="sc-kicker">Protocol Overview</div>

# The Two Phases Overview

<div class="sc-lead">A value is chosen when a majority accepts the same proposal $(n,\ \text{value})$</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="400" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="240" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Phase 1 · Prepare / Promise</text>
    <text x="240" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:13px">The Discovery Step</text>
    <text x="240" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Has anyone already accepted</text>
    <text x="240" y="152" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">a value I need to respect?</text>
    <text x="240" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Reserve proposal number $n$</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="480" y="20" width="400" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
    <text x="680" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Phase 2 · Accept / Accepted</text>
    <text x="680" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:13px">The Write Step</text>
    <text x="680" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Acceptors, please commit</text>
    <text x="680" y="152" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">to this safe value</text>
    <text x="680" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Issue value to acceptors</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="450" :y1="120" :x2="470" :y2="120" color="#a78bfa" :width="2.5" />
    <rect x="120" y="240" width="680" height="32" rx="8" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="261" text-anchor="middle" fill="#ddd6fe" style="font-size:13px">Discovery &amp; reserve → then propose &amp; commit</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل ذهنی دو فاز. فاز اول ⁨Prepare / Promise⁩ گام کشفه. آیا کسی قبلاً مقداری پذیرفته که باید محترم بشمارم؟ پیشنهاددهنده شماره‌ی $n$ رو رزرو می‌کنه. فاز دوم ⁨Accept / Accepted⁩ گام نوشتنه. ⁨acceptor⁩ها لطفاً به این مقدار امن متعهد بشین.

مقدار وقتی انتخاب می‌شه که اکثریت همون پیشنهاد $(n, value)$ رو بپذیرن. فاز اول دقیقاً برای اینه که پیشنهاددهنده کورکورانه تصمیم‌های گذشته رو بازنویسی نکنه. اول بخونید و رزرو کنید، بعد پیشنهاد بدید و ⁨commit⁩ کنید.

</div>
-->

---
layout: default
class: sc
section: Phase 1
---

<div class="sc-kicker">Phase 1 Detail</div>

# Phase 1: Prepare & Promise

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Proposer</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Pick $n &gt;$ any seen number</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Send <span class="sc-mono" style="color:#99f6e4">Prepare(n)</span> to acceptors</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Acceptor on Prepare(n)</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35">If $n &gt;$ highest promised → update &amp; reply</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35"><span class="sc-mono" style="color:#fde68a; font-size:0.9rem">Promise(n, last_accepted_proposal, last_accepted_value)</span></div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Else: reject or ignore</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.24s">
    <rect x="30" y="50" width="130" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="95" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Proposer</text>
    <text x="280" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Prepare(n=5)</text>
    <ScArrow :x1="175" :y1="60" :x2="300" :y2="40" color="#5eead4" :width="2" />
    <ScArrow :x1="175" :y1="75" :x2="450" :y2="75" color="#5eead4" :width="2" />
    <ScArrow :x1="175" :y1="90" :x2="600" :y2="110" color="#5eead4" :width="2" />
    <circle cx="340" cy="40" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="340" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₁</text>
    <circle cx="490" cy="75" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="490" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₂</text>
    <circle cx="640" cy="110" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="640" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A₃</text>
    <text x="780" y="80" text-anchor="middle" fill="#a5b4fc" style="font-size:12px">Promise(5, none)</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="80" y="140" width="760" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="159" text-anchor="middle" fill="#fde68a" style="font-size:13px">Promise: I will not accept any proposal numbered &lt; n</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قرارداد ⁨Promise⁩ رو دقیق بگیم. پیشنهاددهنده $n$ بزرگ‌تر از هر شماره‌ی دیده‌شده رو انتخاب می‌کنه و ⁨Prepare(n)⁩ می‌فرسته. ⁨acceptor⁩ اگه $n$ از بالاترین ⁨promise⁩ بزرگ‌تر باشه، ⁨promise⁩ رو به‌روز می‌کنه و با ⁨Promise(n, last_accepted_proposal, last_accepted_value)⁩ جواب می‌ده. وگرنه رد می‌کنه یا نادیده می‌گیره.

⁨acceptor⁩ دو تا ضمانت حیاتی می‌ده. اول، هیچ پیشنهادی با شماره‌ی کمتر از $n$ رو نخواهد پذیرفت. دوم، بالاترین پیشنهادی رو که قبلاً پذیرفته، اگه باشه، برمی‌گردونه. همین اطلاعاتیه که فاز دوم روش تصمیم می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Phase 2
---

<div class="sc-kicker">Phase 2 Detail</div>

# Phase 2: Accept & Accepted

<div class="sc-lead">Value selection is the cornerstone of Paxos safety</div>

<svg viewBox="0 0 920 155" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="10" width="380" height="130" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="230" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">No accepted value reported</text>
    <text x="230" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Proposer can pick its</text>
    <text x="230" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">own value</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="10" width="380" height="130" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="690" y="42" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Any accepted value reported</text>
    <text x="690" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">MUST pick value with the</text>
    <text x="690" y="98" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">highest proposal number</text>
  </g>
</svg>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.24s; padding:0.8rem 0.95rem">
    <div class="sc-card-sub" style="line-height:1.4">Send <span class="sc-mono" style="color:#fde68a">Accept(n, value)</span> to acceptors</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.8rem 0.95rem">
    <div class="sc-card-sub" style="line-height:1.35">If $n \ge$ highest promised → accept, store, reply <span class="sc-mono" style="color:#a7f3d0">Accepted</span></div>
    <div class="sc-card-sub mt-1" style="line-height:1.35">Else → reject</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قانون سخت‌گیرانه‌ی انتخاب مقدار، سنگ‌بنای ⁨Safety⁩ تو ⁨Paxos⁩ه. اگه هیچ ⁨Promise⁩ای مقدار پذیرفته‌شده‌ای گزارش نکرد، پیشنهاددهنده می‌تونه مقدار خودش رو بذاره. اگه حتی یکی مقدار پذیرفته‌شده گزارش کرد، باید مقداری رو برداره که بالاترین شماره‌ی پیشنهاد رو داره.

بعد ⁨Accept(n, value)⁩ می‌فرسته. ⁨acceptor⁩ اگه $n$ حداقل به اندازه‌ی بالاترین ⁨promise⁩ باشه، می‌پذیره، ذخیره می‌کنه و ⁨Accepted⁩ می‌فرسته. وگرنه رد می‌کنه. حتی اگه پیشنهاددهنده می‌خواست $X$ رو پیشنهاد بده، اگه اکثریت ⁨Promise⁩ نشون بده $Y$ قبلاً پذیرفته شده، مجبوره $Y$ رو پیشنهاد کنه.

</div>
-->

---
layout: default
class: sc
section: Preserve Past
---

<div class="sc-kicker">Safety Example</div>

# Why Phase 1 Is Necessary

<div class="sc-lead">3 acceptors · Proposal 3 (RED) already accepted by $A_1, A_2$ — majority!</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="30" fill="#93a6bd" style="font-size:12px">Past</text>
    <circle cx="140" cy="80" r="30" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" />
    <text x="140" y="76" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">A₁</text>
    <text x="140" y="94" text-anchor="middle" fill="#fda4af" style="font-size:10px">RED</text>
    <circle cx="240" cy="80" r="30" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" />
    <text x="240" y="76" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">A₂</text>
    <text x="240" y="94" text-anchor="middle" fill="#fda4af" style="font-size:10px">RED</text>
    <circle cx="340" cy="80" r="30" fill="rgba(148,163,184,0.14)" stroke="#94a3b8" stroke-width="2" />
    <text x="340" y="85" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="800">A₃</text>
    <text x="240" y="135" text-anchor="middle" fill="#fda4af" style="font-size:13px">(3, RED) majority reached</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="400" height="200" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="680" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">New P₂ wants BLUE · n=10</text>
    <text x="680" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Contacts A₁ and A₂</text>
    <text x="680" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px">A₁ reports accepted: (3, RED)</text>
    <text x="680" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Must abandon BLUE → propose RED</text>
    <text x="680" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Possibility alone makes it binding</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال مشخص منبع رو مرور کنیم. خوشه‌ی سه ⁨acceptor⁩ای. پیشنهاد ۳ با مقدار ⁨RED⁩ توسط $A_1$ و $A_2$ پذیرفته شده. اکثریت رسیده. حالا $P_2$ می‌خواد با شماره‌ی ۱۰ مقدار ⁨BLUE⁩ رو انتخاب کنه. $P_2$ با $A_1$ و $A_2$ تماس می‌گیره. $A_1$ گزارش می‌ده ⁨accepted: (3, RED)⁩. پس $P_2$ مجبوره ⁨BLUE⁩ رو رها کنه و ⁨RED⁩ رو پیشنهاد بده.

نکته‌ی ظریف: پیشنهاددهنده‌ی جدید لازم نیست مطمئن باشه ⁨RED⁩ واقعاً کامل ⁨commit⁩ شده. صرفِ این امکان که اکثریتی اون رو انتخاب کرده باشه، برای همه‌ی شماره‌های پیشنهاد بعدی الزام‌آوره.

</div>
-->

---
layout: default
class: sc
section: Highest Number
---

<div class="sc-kicker">Value Selection</div>

# Why Highest-Numbered Accepted Value?

<div class="sc-lead">What if promises return multiple different accepted values?</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="80" y="30" width="220" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="190" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">A₁ reports (2, X)</text>
    <text x="190" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">older</text>
    <rect x="360" y="30" width="220" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="470" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">A₂ reports (4, Y)</text>
    <text x="470" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px">highest → choose Y</text>
    <ScArrow :x1="600" :y1="70" :x2="700" :y2="70" color="#a78bfa" :width="2.5" />
    <rect x="710" y="40" width="150" height="60" rx="12" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" />
    <text x="785" y="75" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">Pick Y</text>
  </g>
</svg>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.22s; padding:0.75rem">
    <div class="sc-card-sub" style="line-height:1.35">At most one value could have reached a majority</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.75rem">
    <div class="sc-card-sub" style="line-height:1.35">If an earlier value was chosen, later proposals already carried it forward</div>
  </div>
  <div class="sc-card sc-in" style="--d:.34s; padding:0.75rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-sub" style="line-height:1.35">Highest-numbered accepted value cannot contradict past decisions</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سؤال ظریف. اگه ⁨Promise⁩ها مقدارهای پذیرفته‌شده‌ی متفاوت برگردونن چی؟ مثلاً $A_1$ گزارش $(2, X)$ و $A_2$ گزارش $(4, Y)$. قانون: باید مقدار با بالاترین شماره‌ی پیشنهاد رو انتخاب کنید. اینجا $Y$.

چرا؟ حداکثر یه مقدار می‌تونسته به اکثریت رسیده باشه. اگه مقدار قدیمی‌تری انتخاب شده بود، پیشنهادهای بعدی مجبور بودن اون رو جلو ببرن. پس بالاترین مقدار پذیرفته‌شده، تنها انتخابیه که تضمین می‌کنه با تصمیم‌های گذشته در تضاد نباشه. مقدارهای شماره‌ی پایین‌تر یا هیچ‌وقت انتخاب نشدن، یا اگه شدن، بعداً تو پیشنهادهای بالاتر حمل شدن.

</div>
-->

---
layout: default
class: sc
section: Livelock
---

<div class="sc-kicker">Progress Hazard</div>

# Competing Proposers & Livelock

<div class="sc-grid-2 mt-1" style="gap:0.85rem">
  <div>
    <div class="sc-card good sc-in" style="--d:.08s; padding:0.7rem 0.9rem; margin-bottom:0.5rem">
      <div style="color:#a7f3d0; font-weight:700">Clean Preemption</div>
      <div class="sc-card-sub mt-1" style="line-height:1.35">Higher numbers safely override lower ones</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.9rem; margin-bottom:0.5rem">
      <div style="color:#99f6e4; font-weight:700">Prior Accepted Value</div>
      <div class="sc-card-sub mt-1" style="line-height:1.35">Preempting proposers must adopt previously accepted values</div>
    </div>
    <div class="sc-card bad sc-in" style="--d:.2s; padding:0.7rem 0.9rem">
      <div style="color:#fda4af; font-weight:700">Livelock Hazard</div>
      <div class="sc-card-sub mt-1" style="line-height:1.35">System is active, but no proposal ever commits</div>
    </div>
  </div>
  <svg viewBox="0 0 440 250" class="sc-svg sc-in" style="--d:.18s">
    <text x="80" y="28" fill="#99f6e4" style="font-size:12px" font-weight="700">P₁</text>
    <text x="360" y="28" fill="#fde68a" style="font-size:12px" font-weight="700">P₂</text>
    <text x="40" y="60" fill="#93a6bd" style="font-size:11px">Prepare(1)</text>
    <line x1="100" y1="55" x2="220" y2="55" stroke="#5eead4" stroke-width="2" />
    <text x="280" y="60" fill="#93a6bd" style="font-size:11px">promised</text>
    <text x="300" y="95" fill="#fde68a" style="font-size:11px">Prepare(2)</text>
    <line x1="340" y1="90" x2="220" y2="90" stroke="#f4c14a" stroke-width="2" />
    <text x="40" y="130" fill="#fda4af" style="font-size:11px">Accept(1) ✕</text>
    <line x1="100" y1="125" x2="220" y2="125" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
    <text x="40" y="165" fill="#99f6e4" style="font-size:11px">Prepare(3)…</text>
    <line x1="100" y1="160" x2="220" y2="160" stroke="#5eead4" stroke-width="2" />
    <text x="300" y="195" fill="#fde68a" style="font-size:11px">Prepare(4)…</text>
    <line x1="340" y1="190" x2="220" y2="190" stroke="#f4c14a" stroke-width="2" />
    <rect x="60" y="215" width="320" height="28" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="220" y="234" text-anchor="middle" fill="#fda4af" style="font-size:12px">bounce forever · no commit</text>
  </svg>
</div>

<div class="sc-chip gold sc-in mt-2" style="--d:.34s; white-space:normal">Solutions: randomized backoff · elect a single stable leader</div>

<!--
<div dir="rtl" lang="fa">

رقابت پیشنهاددهنده‌ها و ⁨Livelock⁩. ⁨Preemption⁩ تمیزه. شماره‌های بالاتر بدون شکستن ⁨Safety⁩، پایین‌ترها رو کنار می‌زنن. و پیشنهاددهنده‌ای که پیشی می‌گیره باید مقدارهای قبلاً پذیرفته‌شده رو بپذیره.

خطر ⁨Livelock⁩: $P_1$ می‌فرسته ⁨Prepare(1)⁩ و ⁨promise⁩ می‌گیره. $P_2$ می‌فرسته ⁨Prepare(2)⁩ و $P_1$ رو ⁨preempt⁩ می‌کنه. $P_1$ می‌فرسته ⁨Accept(1)⁩ و رد می‌شه، پس ⁨Prepare(3)⁩ می‌زنه. سیستم فعاله ولی هیچ پیشنهادی ⁨commit⁩ نمی‌شه. ⁨Safety⁩ سالمه. پیشرفت گیر کرده. راه‌حل‌های ⁨production⁩: ⁨backoff⁩ تصادفی، یا انتخاب یه ⁨Leader⁩ پایدار برای کانال کردن همه‌ی پیشنهادها.

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">Persistence</div>

# Acceptor Durability: State Must Survive Crashes

<div class="sc-lead">Disk write must sync before sending Promise or Accepted</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; margin-bottom:0.55rem">
      <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Must persist</div>
      <div class="sc-card-sub mt-3" style="line-height:1.45"><span class="sc-mono">highest_promised_number</span></div>
      <div class="sc-card-sub mt-2" style="line-height:1.45"><span class="sc-mono">last_accepted_number</span></div>
      <div class="sc-card-sub mt-2" style="line-height:1.45"><span class="sc-mono">last_accepted_value</span></div>
    </div>
    <div class="sc-card bad sc-in" style="--d:.18s; padding:0.75rem 0.95rem">
      <div class="sc-card-sub" style="line-height:1.4">If forgotten after reboot → may accept a conflicting lower proposal and break safety</div>
    </div>
  </div>
  <svg viewBox="0 0 420 250" class="sc-svg sc-in" style="--d:.16s">
    <rect x="40" y="20" width="140" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="110" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Acceptor</text>
    <ScArrow :x1="110" :y1="90" :x2="110" :y2="125" color="#5eead4" :width="2" label="fsync" :ly="-2" labelColor="#99f6e4" :labelSize="11" />
    <rect x="40" y="135" width="140" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="168" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Disk state</text>
    <path d="M220 50 Q280 50 280 100" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4" />
    <text x="310" y="70" fill="#fda4af" style="font-size:12px">crash</text>
    <text x="310" y="90" fill="#fda4af" style="font-size:12px">reboot</text>
    <ScArrow :x1="280" :y1="120" :x2="190" :y2="155" color="#a78bfa" :width="2" label="reload" :ly="-10" labelColor="#ddd6fe" :labelSize="11" />
    <rect x="200" y="195" width="190" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="295" y="220" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">verify before reply</text>
  </svg>
</div>

<div class="sc-chip gold sc-in mt-2" style="--d:.3s; white-space:normal">Cost: disk sync latency — mitigated by batching &amp; group commits</div>

<!--
<div dir="rtl" lang="fa">

پایداری دیسک حیاتیه. هر ⁨Acceptor⁩ باید اینا رو روی حافظه‌ی پایدار نگه داره: ⁨highest_promised_number⁩، ⁨last_accepted_number⁩، و ⁨last_accepted_value⁩. نوشتن دیسک باید قبل از فرستادن ⁨Promise⁩ یا ⁨Accepted⁩، ⁨sync⁩ بشه.

اگه بعد از ⁨reboot⁩ فراموش بشه، ⁨acceptor⁩ ممکنه پیشنهاد پایین‌ترِ متناقض رو بپذیره و ⁨Safety⁩ خوشه رو بشکنه. یعنی ⁨promise⁩ای که تو ⁨RAM⁩ داده، بعد از ⁨crash⁩ از بین رفته. هزینه‌ش تأخیر ⁨disk sync⁩ه. یکی از گلوگاه‌های اصلی، که با ⁨batching⁩ و ⁨group commit⁩ کمتر می‌شه.

</div>
-->

---
layout: default
class: sc
section: Learners
---

<div class="sc-kicker">Discovery</div>

# Learners: Discovering the Chosen Value

<div class="sc-lead">How do nodes find out a value was chosen?</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.02rem; color:#99f6e4">1 · Proposer notifies</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35">Simple</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Proposer crash delays delivery</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.02rem; color:#fde68a">2 · Acceptors notify</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35">High resilience</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">$O(M \times N)$ messages</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.02rem; color:#ddd6fe">3 · Main learner</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35">Fewer messages</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Needs a failover path</div>
  </div>
</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="30" width="100" height="45" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="90" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Proposer</text>
    <ScArrow :x1="150" :y1="52" :x2="220" :y2="52" color="#5eead4" :width="2" />
    <rect x="230" y="30" width="100" height="45" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="280" y="58" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">Learners</text>
    <text x="170" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Strategy 1</text>

    <rect x="400" y="15" width="90" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="445" y="40" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Acceptors</text>
    <line x1="490" y1="35" x2="560" y2="25" stroke="#f4c14a" stroke-width="1.5" />
    <line x1="490" y1="40" x2="560" y2="40" stroke="#f4c14a" stroke-width="1.5" />
    <line x1="490" y1="45" x2="560" y2="55" stroke="#f4c14a" stroke-width="1.5" />
    <rect x="570" y="15" width="80" height="55" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="610" y="48" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="700">Learners</text>
    <text x="520" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Strategy 2</text>

    <rect x="720" y="20" width="90" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="765" y="45" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Votes</text>
    <ScArrow :x1="765" :y1="70" :x2="765" :y2="100" color="#a78bfa" :width="2" />
    <rect x="720" y="105" width="90" height="35" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="765" y="127" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="700">Main L</text>
  </g>
</svg>

<div class="sc-chip teal sc-in" style="--d:.4s; white-space:normal">Production: leader notifies · replicas catch up via log replay</div>

<!--
<div dir="rtl" lang="fa">

⁨Learner⁩ها چطور می‌فهمن مقدار انتخاب شده؟ سه تا استراتژی. اول: پیشنهاددهنده به ⁨Learner⁩ها خبر می‌ده. ساده‌ست، ولی ⁨crash⁩ پیشنهاددهنده تحویل رو عقب می‌ندازه. دوم: ⁨acceptor⁩ها خبر می‌دن. مقاوم‌تره، ولی پیام‌های $O(M \times N)$. سوم: یه ⁨Learner⁩ اصلی رأی‌ها رو جمع می‌کنه. پیام کمتر، ولی مسیر ⁨failover⁩ لازم داره.

استاندارد ⁨production⁩: تو مسیر عادی ⁨Leader⁩ اطلاع می‌ده. کپی‌ها از طریق ⁨log replay⁩ عقب‌افتادگی رو جبران می‌کنن. یعنی تعادل بین سربار پیام و مقاومت، با اتکا به ⁨log⁩ برای بازیابی.

</div>
-->

---
layout: default
class: sc
section: Multi-Paxos
---

<div class="sc-kicker">Replicated Log</div>

# Multi-Paxos: From Single Value to Replicated Log

<div class="sc-lead">Basic Paxos chooses one value · databases need an ordered log of slots</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="280" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="170" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Naive: Phase 1 + 2 per slot</text>
    <text x="170" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Heavy overhead</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="350" y="15" width="540" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="620" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Multi-Paxos Optimization</text>
    <text x="620" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Stable leader runs Phase 1 once for all future slots</text>
    <rect x="390" y="100" width="70" height="50" rx="10" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <text x="425" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">1</text>
    <rect x="480" y="100" width="70" height="50" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="515" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">2</text>
    <rect x="570" y="100" width="70" height="50" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="605" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3</text>
    <rect x="660" y="100" width="70" height="50" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="695" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">…</text>
    <text x="620" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px">Normal writes: Phase 2 only · one RTT</text>
    <text x="620" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Leader fail → new leader runs Phase 1 + recovers slots</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

از ⁨Basic Paxos⁩ به ⁨Multi-Paxos⁩ پل بزنیم. ⁨Basic Paxos⁩ یه مقدار انتخاب می‌کنه. دیتابیس‌ها به ⁨log⁩ مرتب اسلات‌ها نیاز دارن. رویکرد خام: برای هر اسلات فاز ۱ و ۲ کامل. سربار سنگینه.

بهینه‌سازی ⁨Multi-Paxos⁩: ⁨Leader⁩ پایدار یه‌بار فاز ۱ رو برای همه‌ی اسلات‌های آینده اجرا می‌کنه. نوشتن‌های عادی فقط فاز ۲. یه ⁨round trip⁩ شبکه. اگه رهبر بیفته، رهبر جدید فاز ۱ رو برای تثبیت رهبری و بازیابی اسلات‌های ناتمام اجرا می‌کنه. نتیجه‌ش اینه که مسیر عادی تقریباً به‌سرعت یه ⁨replicated log⁩ مبتنی بر رهبر مثل ⁨Raft⁩ می‌شه.

</div>
-->

---
layout: default
class: sc
section: Log Gaps
---

<div class="sc-kicker">Recovery</div>

# Log Gaps and Recovery in Multi-Paxos

<div class="sc-lead">Slots can be chosen out of order · state machine applies strictly in sequence</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="40" width="140" height="70" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2" />
    <text x="130" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Slot 1</text>
    <text x="130" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">chosen</text>
    <rect x="240" y="40" width="140" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4" />
    <text x="310" y="70" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Slot 2</text>
    <text x="310" y="92" text-anchor="middle" fill="#fda4af" style="font-size:12px">pending</text>
    <rect x="420" y="40" width="140" height="70" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2" />
    <text x="490" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Slot 3</text>
    <text x="490" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">chosen</text>
    <ScArrow :x1="570" :y1="75" :x2="650" :y2="75" color="#a78bfa" :width="2.5" />
    <rect x="660" y="40" width="200" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="760" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Slot 2 → no-op</text>
    <text x="760" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fill the gap</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="140" width="760" height="45" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="168" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Phase 1 on gaps · commit accepted values · no-op if none · then apply in order</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اسلات‌ها می‌تونن نامرتب انتخاب بشن. مثلاً اسلات ۱ و ۳ انتخاب شدن، اسلات ۲ معلقه. قانون ⁨state machine⁩: ورودی‌ها رو فقط به ترتیب متوالی ⁨log⁩ اعمال کنید. نمی‌تونید اسلات ۳ رو قبل از ۲ اجرا کنید.

تعمیر شکاف توسط رهبر: روی اسلات‌های ناتمام فاز ۱ رو اجرا کنید. اگه مقداری پذیرفته شده بود، اون رو ⁨commit⁩ کنید. اگه هیچ مقداری پذیرفته نشده بود، یه ورودی ⁨no-op⁩ پیشنهاد بدید تا شکاف پر بشه. فقط بعد از حل کامل همه‌ی اسلات‌های قبلی، اعمال کنید. این مکانیزم استاندارد بازیابیه که ترتیب کل رو حفظ می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Membership
---

<div class="sc-kicker">Configuration</div>

# Dynamic Membership Changes

<div class="sc-lead">Changing the cluster configuration is dangerous</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <text x="200" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Old majority &#123;B, C&#125;</text>
    <circle cx="120" cy="100" r="28" fill="rgba(148,163,184,0.14)" stroke="#94a3b8" />
    <text x="120" y="105" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="800">A</text>
    <circle cx="200" cy="100" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2.5" />
    <text x="200" y="105" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">B</text>
    <circle cx="280" cy="100" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2.5" />
    <text x="280" y="105" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">C</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="340" :y1="100" :x2="420" :y2="100" color="#6d829b" :width="2" label="careless" :ly="-12" labelColor="#fda4af" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="620" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:13px">New majority &#123;D, E&#125;</text>
    <circle cx="500" cy="100" r="28" fill="rgba(148,163,184,0.14)" stroke="#94a3b8" />
    <text x="500" y="105" text-anchor="middle" fill="#cbd5e1" style="font-size:13px" font-weight="800">C</text>
    <circle cx="580" cy="100" r="28" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="580" y="105" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">D</text>
    <circle cx="660" cy="100" r="28" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="660" y="105" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">E</text>
    <text x="750" y="105" fill="#fda4af" style="font-size:13px" font-weight="700">no overlap!</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="100" y="155" width="720" height="35" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="178" text-anchor="middle" fill="#fda4af" style="font-size:13px">Concurrent decisions → split-brain and conflicting values</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.42s">Joint consensus</div>
  <div class="sc-chip gold sc-in" style="--d:.48s">Membership as log entries</div>
  <div class="sc-chip sc-in" style="--d:.54s; border-color:rgba(167,139,250,0.45); color:#ddd6fe">Overlapping transition phases</div>
</div>

<!--
<div dir="rtl" lang="fa">

تغییر پیکربندی خوشه خطرناکه. ریسک: اکثریت قدیمی $\{B, C\}$ و اکثریت جدید $\{D, E\}$ هم‌پوشانی ندارن. اگه هر دو مجموعه هم‌زمان تصمیم بگیرن، ⁨split-brain⁩ و مقدارهای متناقض پیش میاد. و ضمانت پایه‌ی هم‌پوشانی اکثریت‌ها می‌شکنه.

راه‌حل‌ها: ⁨Joint consensus⁩، تکرار تغییرات عضویت به‌عنوان ورودی‌های ⁨log⁩، و فازهای گذار با هم‌پوشانی سخت‌گیرانه. بدون اینا، الگوریتم مبتنی بر اکثریت می‌تونه دو تا تاریخچه‌ی ناسازگار بسازه.

</div>
-->

---
layout: default
class: sc
section: Variants
---

<div class="sc-kicker">Ecosystem</div>

# Paxos Variants Ecosystem

<div class="sc-lead">Same safety core · different latency, leader, and complexity trade-offs</div>

<table class="sc-in mt-3" style="--d:.1s; width:100%; border-collapse:collapse; font-size:0.95rem">
  <thead>
    <tr style="color:#93a6bd; text-align:left">
      <th style="padding:0.45rem 0.6rem; border-bottom:1px solid #2a3f5c">Variant</th>
      <th style="padding:0.45rem 0.6rem; border-bottom:1px solid #2a3f5c">Focus</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.14s">
      <td style="padding:0.5rem 0.6rem; color:#99f6e4; font-weight:700">Multi-Paxos</td>
      <td style="padding:0.5rem 0.6rem; color:#d5e0ee">Stable leader + replicated log · fast common path</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td style="padding:0.5rem 0.6rem; color:#fde68a; font-weight:700">Fast Paxos</td>
      <td style="padding:0.5rem 0.6rem; color:#d5e0ee">Clients propose directly · lower latency, larger quorums</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td style="padding:0.5rem 0.6rem; color:#a5b4fc; font-weight:700">Cheap Paxos</td>
      <td style="padding:0.5rem 0.6rem; color:#d5e0ee">Auxiliary backups only during failures · lower resource cost</td>
    </tr>
    <tr class="sc-in" style="--d:.26s">
      <td style="padding:0.5rem 0.6rem; color:#34d399; font-weight:700">Generalized Paxos</td>
      <td style="padding:0.5rem 0.6rem; color:#d5e0ee">Relaxes ordering for commutative ops · higher complexity</td>
    </tr>
    <tr class="sc-in" style="--d:.3s">
      <td style="padding:0.5rem 0.6rem; color:#fb7185; font-weight:700">EPaxos</td>
      <td style="padding:0.5rem 0.6rem; color:#d5e0ee">Any replica proposes · decentralized, complex dependency tracking</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

مروری کوتاه روی واریانت‌های منبع. ⁨Multi-Paxos⁩: رهبر پایدار و ⁨replicated log⁩ با مسیر عادی سریع. ⁨Fast Paxos⁩: کلاینت‌ها مستقیم به ⁨acceptor⁩ها پیشنهاد می‌دن. تأخیر کمتر، ولی ⁨Quorum⁩ بزرگ‌تر. ⁨Cheap Paxos⁩: ⁨node⁩های پشتیبان کمکی فقط تو ⁨failure⁩. هزینه‌ی منابع کمتر.

⁨Generalized Paxos⁩ ترتیب رو برای عملیات جابه‌جایی‌پذیر شل می‌کنه. پیچیدگی پروتکل بالاتره. ⁨EPaxos⁩ یا ⁨Egalitarian Paxos⁩: هر کپی می‌تونه پیشنهاد بده. غیرمتمرکز، با ردیابی وابستگی پیچیده. این واریانت‌ها برای کم کردن تأخیر یا حذف گلوگاه رهبر وجود دارن، و هزینه‌شون پیچیدگی مهندسیه.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">In the Wild</div>

# Production Implementations: Where Paxos Lives

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Google Chubby</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Distributed lock and coarse metadata service</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Small data volume · critical correctness</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Google Spanner</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Sharded Paxos groups for data replication</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">TrueTime for cross-shard transaction order</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:1rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#ddd6fe">Cassandra LWT</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Single-partition conditional writes</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4"><span class="sc-mono" style="font-size:0.85rem">INSERT … IF NOT EXISTS</span> via Paxos</div>
  </div>
</div>

<div class="sc-card sc-in mt-4" style="--d:.36s; padding:0.9rem 1.1rem; text-align:center">
  <span style="color:#eaf0f8">Production systems embed Paxos into broader storage architectures</span>
  <span class="muted"> — not textbook single-value code in isolation</span>
</div>

<!--
<div dir="rtl" lang="fa">

سیستم‌های واقعی که ⁨Paxos⁩ رو به کار می‌گیرن. ⁨Google Chubby⁩: سرویس قفل توزیع‌شده و ⁨metadata⁩ درشت‌دانه. حجم داده کم، صحت حیاتی. ⁨Google Spanner⁩: گروه‌های ⁨Paxos⁩ تکه‌تکه برای تکرار داده، همراه با ⁨TrueTime⁩ برای ترتیب تراکنش‌های بین‌تکه.

⁨Cassandra Lightweight Transactions⁩ یا ⁨LWT⁩: نوشتن‌های شرطی تک‌پارتیشن مثل ⁨INSERT … IF NOT EXISTS⁩ از طریق ⁨Paxos⁩. نکته‌ی کلیدی: سیستم‌های ⁨production⁩، ⁨Paxos⁩ رو داخل معماری‌های ذخیره‌سازی وسیع‌تر جاسازی می‌کنن، نه به‌صورت کد درسی تک‌مقداری جدا. معمولاً برای ⁨shard⁩های هماهنگی حیاتی یا تراکنش‌های شرطیه، نه جریان خام داده‌ی پرتوان‌دهی.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: The Structure Behind Consensus

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="190" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="115" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Quorum Overlap</text>
    <text x="115" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">discover the past</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="75" :x2="260" :y2="75" color="#6d829b" :width="2" />
    <rect x="270" y="40" width="190" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="365" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Phase 1 Discovery</text>
    <text x="365" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reserve &amp; learn</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="470" :y1="75" :x2="510" :y2="75" color="#6d829b" :width="2" />
    <rect x="520" y="40" width="190" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="615" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Phase 2 Accept</text>
    <text x="615" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">propose &amp; commit</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="720" :y1="75" :x2="760" :y2="75" color="#6d829b" :width="2" />
    <rect x="770" y="40" width="130" height="70" rx="14" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="835" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">Multi-Paxos</text>
    <text x="835" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">log slots</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="135" width="760" height="32" rx="8" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="156" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Safety always · progress when stable · production complexity in recovery &amp; ops</text>
  </g>
</svg>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.4s; padding:0.7rem 0.85rem">
    <div class="sc-card-sub" style="line-height:1.35">Safety via Agreement + Validity through crashes and delays</div>
  </div>
  <div class="sc-card sc-in" style="--d:.44s; padding:0.7rem 0.85rem">
    <div class="sc-card-sub" style="line-height:1.35">Two phases: reserve &amp; discover, then propose &amp; accept</div>
  </div>
  <div class="sc-card sc-in" style="--d:.48s; padding:0.7rem 0.85rem">
    <div class="sc-card-sub" style="line-height:1.35">Multi-Paxos: Phase 2 alone on the stable-leader path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.52s; padding:0.7rem 0.85rem">
    <div class="sc-card-sub" style="line-height:1.35">Hard parts: disk sync, log repair, membership, livelock</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨Paxos⁩، ⁨Safety⁩ یعنی ⁨Agreement⁩ به‌علاوه‌ی ⁨Validity⁩ رو در برابر ⁨crash⁩ و تأخیر حفظ می‌کنه. هم‌پوشانی ⁨Quorum⁩ تضمین می‌کنه پیشنهاددهنده‌های آینده تصمیم‌های گذشته رو کشف کنن. دو فاز: فاز ۱ رزرو و کشف. فاز ۲ پیشنهاد و پذیرش. ⁨Multi-Paxos⁩ نوشتن عادی رو با رهبر پایدار به فقط فاز ۲ تبدیل می‌کنه.

خود الگوریتم فشرده‌ست. پیچیدگی ⁨production⁩ تو بازیابی، ⁨disk sync⁩، تعمیر ⁨log⁩، و عضویته. ⁨Paxos⁩ نشون می‌ده توافق توزیع‌شده می‌تونه زیر ⁨crash fault⁩ امن بمونه. و زمینه‌ی مفهومی تقریباً همه‌ی پروتکل‌های توافق مدرن رو می‌سازه. مرسی که تا آخر همراه بودید.

</div>
-->
