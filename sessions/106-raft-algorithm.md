---
theme: default
title: Raft Algorithm
info: |
  Raft Algorithm — System Design Fundamentals, Session 106.
  A Persian-narrated educational video covering Raft’s purpose, replicated logs,
  server states and terms, RequestVote and AppendEntries, persistent state,
  leader election with randomized timeouts, log replication and commitment,
  log matching and repair, election restriction and Leader Completeness,
  the current-term commit rule, client retries, reads and leadership
  confirmation, snapshots, membership changes, performance, and production use.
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
  ogTitle: Raft Algorithm
  ogDescription: Understandable consensus for replicated logs
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 106</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Raft Algorithm</h1>
<div class="mt-4 text-xl muted leading-snug">Understandable Consensus for<br>Replicated Logs</div>
<div class="sc-chips mt-5" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.12s; white-space:normal">Election · Replication · Safety</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="160" y="18" width="140" height="58" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="44" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader</text>
    <text x="230" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">S1</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="180" y1="76" x2="90" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="76" x2="230" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="280" y1="76" x2="370" y2="120" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="30" y="120" width="110" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="85" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Follower S2</text>
    <rect x="175" y="120" width="110" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Follower S3</text>
    <rect x="320" y="120" width="110" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="375" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Follower S4</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="50" y="210" width="360" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shared Ordered Log</text>
    <text x="230" y="268" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-family="var(--slidev-font-mono)">[1] set x=5 · [2] delete y · [3] …</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و ششم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوریتم ⁨Raft⁩ است—توافق قابل‌فهم برای لاگ‌های تکراری.

هدف ⁨Raft⁩ این است که چند سرور یک لاگ مرتب مشترک نگه دارند تا همان فرمان‌ها را به همان ترتیب اعمال کنند، حتی وقتی بعضی سرورها کرش می‌کنند. اگر لاگ‌ها یکسان بمانند، ماشین‌های حالت قطعی به یک وضعیت مشترک می‌رسند.

در حدود دوازده تا پانزده دقیقه‌ی آینده سه محور را می‌بینیم: انتخاب ⁨Leader⁩، تکثیر لاگ، و ⁨Safety⁩. این سه بخش اسکلت کل پروتکل‌اند.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Why Raft?

<div class="sc-lead">Same safety guarantees as classic consensus · designed to be easier to understand</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Same data across servers</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Replicas converge on one shared state</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Same command order</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Deterministic application of the log</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Majority available</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Continue while a majority is reachable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.85rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Understandability</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Easier to implement and reason about</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding:0.75rem 1rem; text-align:center">
  <span style="color:#eaf0f8">2014 paper by </span>
  <span style="color:#fde68a; font-weight:700">Diego Ongaro</span>
  <span style="color:#eaf0f8"> and </span>
  <span style="color:#fde68a; font-weight:700">John Ousterhout</span>
  <span class="muted"> · Stanford</span>
</div>

<!--
<div dir="rtl" lang="fa">

چرا ⁨Raft⁩؟ وقتی پیکربندی خوشه یا داده‌ی حیاتی باید روی چند سرور یکسان بماند، نیاز به توافق داریم. هدف: همان داده، همان ترتیب فرمان‌ها، و ادامه‌ی کار تا وقتی اکثریت در دسترس است.

طبق منبع، ⁨Raft⁩ همان ضمانت‌های بنیادی ⁨Safety⁩ را می‌دهد که ⁨Paxos⁩ می‌دهد؛ تفاوت اصلی این است که ⁨Understandability⁩ هدف طراحی مرکزی‌اش بوده—تا پیاده‌سازی و استدلال درباره‌اش آسان‌تر شود. مقاله‌ی ۲۰۱۴ را ⁨Diego Ongaro⁩ و ⁨John Ousterhout⁩ در ⁨Stanford⁩ نوشته‌اند.

</div>
-->

---
layout: default
class: sc
section: Replicated Log
---

<div class="sc-kicker">Replicated State Machine</div>

# The Replicated Log

<div class="sc-lead">Same log + same application order → same state</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="28" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">S1 Leader</text>
    <rect x="20" y="40" width="70" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="55" y="63" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="var(--slidev-font-mono)">1 · t1</text>
    <rect x="98" y="40" width="70" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="133" y="63" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="var(--slidev-font-mono)">2 · t1</text>
    <text x="55" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:10px">set x=5</text>
    <text x="133" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:10px">delete y</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="340" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">S2 Follower</text>
    <rect x="280" y="40" width="70" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="315" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-family="var(--slidev-font-mono)">1 · t1</text>
    <rect x="358" y="40" width="70" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="393" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-family="var(--slidev-font-mono)">2 · t1</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="600" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">S3 Follower</text>
    <rect x="540" y="40" width="70" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="575" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-family="var(--slidev-font-mono)">1 · t1</text>
    <rect x="618" y="40" width="70" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="653" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-family="var(--slidev-font-mono)">2 · t1</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="20" y="120" width="880" height="70" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="700">Each entry: Index · Term · Command</text>
    <text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stored on a majority → committed · then applied to the state machine</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ تکراری قلب ⁨Raft⁩ است. هر ورودی سه بخش دارد: ⁨Index⁩، ⁨Term⁩، و ⁨Command⁩—مثل ⁨set x = 5⁩ یا ⁨delete y⁩. اگر همه‌ی کپی‌ها همان لاگ را به همان ترتیب اعمال کنند، چون ماشین حالت قطعی است، به همان وضعیت می‌رسند.

دو مرحله را جدا نگه دارید: وقتی ورودی روی اکثریت ذخیره شد، ⁨committed⁩ است؛ بعد سرورها ورودی‌های ⁨commit⁩شده را به ماشین حالت ⁨apply⁩ می‌کنند. ذخیره روی اکثریت با اعمال روی ماشین حالت یکی نیست.

</div>
-->

---
layout: default
class: sc
section: States & Terms
---

<div class="sc-kicker">Basics</div>

# Server States and Terms

<div class="sc-grid-3 mt-1" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Follower</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Responds to leader and candidate requests</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.8rem; border-color: rgba(167,139,250,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe">Candidate</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Attempts to become leader</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.8rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Leader</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Handles clients and coordinates replication</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="30" y="30" width="150" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Follower</text>
    <ScArrow :x1="190" :y1="55" :x2="250" :y2="55" color="#6d829b" :width="2" />
    <rect x="260" y="30" width="150" height="50" rx="12" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="335" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Candidate</text>
    <ScArrow :x1="420" :y1="55" :x2="480" :y2="55" color="#6d829b" :width="2" />
    <rect x="490" y="30" width="150" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="565" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader</text>
    <text x="720" y="55" fill="#93a6bd" style="font-size:12px">timeout → election</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="40" y="110" width="100" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="90" y="136" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Term 3</text>
    <rect x="160" y="110" width="100" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="210" y="136" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Term 4</text>
    <rect x="280" y="110" width="130" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="345" y="136" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Term 5 · no leader</text>
    <rect x="430" y="110" width="100" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="480" y="136" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Term 6</text>
    <text x="680" y="125" fill="#93a6bd" style="font-size:12px">Higher term → follower</text>
    <text x="680" y="145" fill="#93a6bd" style="font-size:12px">Lower-term msg → reject</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر نود در یکی از سه حالت است: ⁨Follower⁩ به درخواست‌های رهبر و کاندیدا پاسخ می‌دهد؛ ⁨Candidate⁩ برای رهبری تلاش می‌کند؛ ⁨Leader⁩ درخواست کلاینت را می‌گیرد و تکثیر را هماهنگ می‌کند.

⁨Term⁩ یک دوره‌ی شماره‌دار رهبری است. انتخابات بر اساس ⁨Term⁩ جلو می‌رود؛ بعضی ⁨Term⁩ها ممکن است بدون رهبر تمام شوند. پیام با ⁨Term⁩ بالاتر باعث می‌شود نود ⁨Term⁩ را به‌روز کند و ⁨Follower⁩ شود؛ پیام با ⁨Term⁩ پایین‌تر رد می‌شود تا رهبر یا کاندیدای کهنه ادامه ندهد.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">RPCs</div>

# Two Core Messages

<div class="sc-lead">Election and replication ride on a small message set</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="160" height="70" rx="14" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" stroke-width="2" />
    <text x="120" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Candidate</text>
    <text x="120" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">starts election</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="210" :y1="75" :x2="300" :y2="75" color="#a78bfa" :width="2.2" />
    <rect x="310" y="30" width="220" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="420" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">RequestVote</text>
    <text x="420" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">used during elections</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="540" :y1="75" :x2="630" :y2="75" color="#6d829b" :width="2" />
    <rect x="640" y="40" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="720" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Followers</text>
    <text x="720" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">grant / deny votes</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="40" y="140" width="160" height="60" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="175" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader</text>
    <ScArrow :x1="210" :y1="170" :x2="300" :y2="170" color="#f4c14a" :width="2.2" />
    <rect x="310" y="130" width="220" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="420" y="160" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">AppendEntries</text>
    <text x="420" y="184" text-anchor="middle" fill="#93a6bd" style="font-size:12px">replicate · empty = heartbeat</text>
    <ScArrow :x1="540" :y1="170" :x2="630" :y2="170" color="#6d829b" :width="2" />
    <rect x="640" y="140" width="220" height="60" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="750" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">InstallSnapshot</text>
    <text x="750" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">far-behind follower</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو پیام اصلی تقریباً همه‌ی کار را می‌کنند. ⁨RequestVote⁩ را کاندیداها در انتخابات می‌فرستند. ⁨AppendEntries⁩ را رهبر برای تکثیر ورودی‌ها می‌فرستد. اگر ⁨AppendEntries⁩ خالی باشد، همان ⁨heartbeat⁩ است و تایمر انتخابات دنباله‌رو را ریست می‌کند.

برای دنباله‌روی که خیلی عقب مانده، ⁨InstallSnapshot⁩ داده‌ی ⁨snapshot⁩ را منتقل می‌کند تا مجبور نباشیم کل تاریخچه‌ی لاگ را دوباره بفرستیم. پس انتخابات، تکثیر عادی، و بازیابی عقب‌ماندگی هر کدام پیام مشخص خودشان را دارند.

</div>
-->

---
layout: default
class: sc
section: Persistence
---

<div class="sc-kicker">Durability</div>

# Persistent and Rebuilt Server State

<div class="sc-lead">Persist before replying — forgotten votes or log entries break safety</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Persist to disk</div>
    <div class="sc-card-sub mt-3" style="line-height:1.5">
      <span class="sc-mono" style="color:#99f6e4">currentTerm</span><br>
      <span class="sc-mono" style="color:#99f6e4">votedFor</span><br>
      <span class="sc-mono" style="color:#99f6e4">log[]</span>
    </div>
    <div class="sc-chip gold mt-4" style="white-space:normal">Survive crashes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:1rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Rebuilt after restart</div>
    <div class="sc-card-sub mt-3" style="line-height:1.5">
      <span class="sc-mono" style="color:#fde68a">commitIndex</span><br>
      <span class="sc-mono" style="color:#fde68a">lastApplied</span>
    </div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Recovered from durable log + peers</div>
  </div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.32s">
    <rect x="80" y="10" width="760" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="40" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Durable storage boundary · write before you reply</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا بعضی حالت‌ها باید روی دیسک بمانند؟ ⁨currentTerm⁩، ⁨votedFor⁩ و ⁨log[]⁩ باید از کرش جان سالم به‌در ببرند. اگر سرور بعد از ری‌استارت رأی یا ورودی لاگ را فراموش کند، ممکن است دوباره رأی بدهد یا ورودی متعهدشده را از دست بدهد و ⁨Safety⁩ انتخابات یا ⁨commit⁩ را بشکند.

طبق منبع، ⁨commitIndex⁩ و ⁨lastApplied⁩ بعد از ری‌استارت بازسازی می‌شوند—نه لزوماً مثل سه مورد اول روی دیسک پایدار. قانون عملی: قبل از پاسخ شبکه، پایدارسازی را تمام کنید.

</div>
-->

---
layout: default
class: sc
section: Election
---

<div class="sc-kicker">Leader Election</div>

# Leader Election: Timeout and Majority

<div class="sc-lead">Followers reset timers on heartbeats · timeout → candidate · majority → leader</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="28" fill="#93a6bd" style="font-size:12px">S1</text>
    <text x="140" y="28" fill="#93a6bd" style="font-size:12px">S2</text>
    <text x="220" y="28" fill="#fde68a" style="font-size:12px" font-weight="800">S3</text>
    <text x="300" y="28" fill="#93a6bd" style="font-size:12px">S4</text>
    <text x="380" y="28" fill="#fb7185" style="font-size:12px">S5 ↓</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <circle cx="60" cy="70" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <circle cx="140" cy="70" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <circle cx="220" cy="70" r="24" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <circle cx="300" cy="70" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <circle cx="380" cy="70" r="22" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-dasharray="4 3" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="480" y="20" width="400" height="190" rx="14" fill="rgba(16,27,43,0.7)" stroke="#2a3f5c" />
    <text x="680" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Five-server example</text>
    <text x="520" y="85" fill="#fda4af" style="font-size:13px">1. Server 5 fails</text>
    <text x="520" y="115" fill="#ddd6fe" style="font-size:13px">2. Server 3 times out first</text>
    <text x="520" y="145" fill="#fde68a" style="font-size:13px">3. Term 4 → 5 · votes for itself</text>
    <text x="520" y="175" fill="#99f6e4" style="font-size:13px">4. RequestVote · wins with 3 votes</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="30" y="120" width="400" height="90" rx="12" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="230" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Election timeout example: 150–300 ms</text>
    <text x="230" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">From the Raft paper discussed in the source · not universal</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

انتخاب رهبر از تایمر شروع می‌شود. دنباله‌روها با رسیدن ⁨heartbeat⁩ تایمر انتخابات را ریست می‌کنند. اگر تایمر تمام شود، دنباله‌رو ⁨Candidate⁩ می‌شود: ⁨Term⁩ را زیاد می‌کند، به خودش رأی می‌دهد، و ⁨RequestVote⁩ می‌فرستد. اکثریت آرا یعنی رهبر.

مثال منبع با پنج سرور: سرور ۵ از کار می‌افتد؛ تایمر سرور ۳ زودتر تمام می‌شود؛ از ⁨Term⁩ ۴ به ۵ می‌رود، به خودش رأی می‌دهد، رأی می‌خواهد، و با سه رأی از پنج تا برنده می‌شود. بازه‌ی ۱۵۰ تا ۳۰۰ میلی‌ثانیه مثال مقاله‌ی ⁨Raft⁩ در منبع است—نه تنظیم جهانی برای همه‌ی خوشه‌ها. تایمر تصادفی هم تضمین نمی‌کند هر انتخاباتی فوراً برنده داشته باشد.

</div>
-->

---
layout: default
class: sc
section: Split Votes
---

<div class="sc-kicker">Election · Ties</div>

# Split Votes and Randomized Timeouts

<div class="sc-lead">No winner → retry in a later term · randomization makes repeated ties rare in practice</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Split election</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Server 2: 2 votes — no majority</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Server 3: 2 votes — no majority</div>
    <div class="sc-chip bad mt-4" style="white-space:normal">Neither becomes leader</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Later term</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Randomized timeouts stagger candidates</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">One candidate usually reaches majority first</div>
    <div class="sc-chip good mt-4" style="white-space:normal">Retry until a leader wins</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.32s">
    <circle cx="80" cy="45" r="20" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" />
    <text x="80" y="50" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">S2</text>
    <circle cx="160" cy="45" r="20" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" />
    <text x="160" y="50" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">S3</text>
    <text x="280" y="50" fill="#fda4af" style="font-size:13px">2 + 2 in five nodes → no majority</text>
    <ScArrow :x1="520" :y1="45" :x2="600" :y2="45" color="#6d829b" :width="2" />
    <circle cx="660" cy="45" r="24" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="660" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">S3</text>
    <text x="780" y="50" fill="#a7f3d0" style="font-size:13px">later majority</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر چند دنباله‌رو هم‌زمان تایم‌اوت شوند، رأی‌ها ممکن است شکسته شود. در خوشه‌ی پنج‌نودی، اگر سرور ۲ و سرور ۳ هر کدام فقط دو رأی بگیرند، هیچ‌کدام اکثریت ندارند و رهبری انتخاب نمی‌شود؛ باید در ⁨Term⁩ بعدی دوباره تلاش کنند.

تایم‌اوت‌های تصادفی احتمال تکرار این بن‌بست را در عمل کم می‌کنند—نه اینکه هر انتخابات تضمینی برنده داشته باشد. معمولاً یک نود زودتر تایم‌اوت می‌شود، اکثریت را می‌گیرد، و قبل از بقیه ⁨heartbeat⁩ می‌فرستد.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Log Replication</div>

# From Client Write to Commit

<div class="sc-lead">Append → replicate → majority store → commit → apply → reply</div>

<svg viewBox="0 0 920 240" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="100" height="44" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="70" y="57" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="800">Client</text>
    <ScArrow :x1="130" :y1="52" :x2="190" :y2="52" color="#6d829b" :width="2" />
    <rect x="200" y="20" width="160" height="64" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="280" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Leader</text>
    <text x="280" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-family="var(--slidev-font-mono)">append idx 7 · term 5</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="280" :y1="90" :x2="280" :y2="120" color="#f4c14a" :width="2" />
    <text x="400" y="115" fill="#93a6bd" style="font-size:12px">AppendEntries · set x = 5</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="120" y="130" width="120" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Follower A ✓</text>
    <rect x="270" y="130" width="120" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="330" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Follower B ✓</text>
    <rect x="420" y="130" width="120" height="50" rx="10" fill="rgba(148,163,184,0.12)" stroke="#64748b" stroke-dasharray="4 3" />
    <text x="480" y="160" text-anchor="middle" fill="#94a3b8" style="font-size:12px">Follower C slow</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="580" y="40" width="300" height="160" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="730" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Majority stored</text>
    <text x="730" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Leader commits</text>
    <text x="730" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Applies · returns result</text>
    <text x="730" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Followers apply in log order</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر نوشتن عادی را با مثال منبع دنبال کنیم: کلاینت فرمان ⁨set x = 5⁩ را به رهبر می‌فرستد. رهبر آن را در لاگ خودش اضافه می‌کند—مثلاً اندیس ۷ در ⁨Term⁩ ۵—بعد ⁨AppendEntries⁩ می‌فرستد.

وقتی اکثریت ورودی را ذخیره کرد، رهبر آن را ⁨commit⁩ می‌کند، روی ماشین حالت اعمال می‌کند، و نتیجه را به کلاینت برمی‌گرداند. دنباله‌روها هم ورودی‌های ⁨commit⁩شده را به ترتیب لاگ اعمال می‌کنند. دنباله‌روی کند جلوی پیشرفت را نمی‌گیرد، اگر اکثریت پاسخ بدهد. دوباره: تکثیر، ⁨commit⁩، و ⁨apply⁩ سه مرحله‌ی جدا هستند.

</div>
-->

---
layout: default
class: sc
section: Log Matching
---

<div class="sc-kicker">Consistency Check</div>

# Consistency Check: Log Matching

<div class="sc-lead">Follower accepts new entries only if the previous entry matches</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <text x="200" y="30" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader log</text>
    <rect x="40" y="50" width="80" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="80" y="77" text-anchor="middle" fill="#fde68a" style="font-size:12px">1 · t1</text>
    <rect x="130" y="50" width="80" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="170" y="77" text-anchor="middle" fill="#fde68a" style="font-size:12px">2 · t1</text>
    <rect x="220" y="50" width="80" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="260" y="77" text-anchor="middle" fill="#fde68a" style="font-size:12px">3 · t2</text>
    <rect x="310" y="50" width="80" height="44" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="350" y="77" text-anchor="middle" fill="#99f6e4" style="font-size:12px">4 · t3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="200" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Follower log</text>
    <rect x="40" y="150" width="80" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="80" y="177" text-anchor="middle" fill="#99f6e4" style="font-size:12px">1 · t1</text>
    <rect x="130" y="150" width="80" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="170" y="177" text-anchor="middle" fill="#99f6e4" style="font-size:12px">2 · t1</text>
    <rect x="220" y="150" width="80" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="260" y="177" text-anchor="middle" fill="#99f6e4" style="font-size:12px">3 · t2</text>
    <rect x="310" y="150" width="80" height="44" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.5" />
    <text x="350" y="177" text-anchor="middle" fill="#99f6e4" style="font-size:12px">4 · t3</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="460" y="50" width="420" height="140" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="670" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">AppendEntries carries</text>
    <text x="670" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">previous log index + previous log term</text>
    <text x="670" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Log Matching Property</text>
    <text x="670" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same index &amp; term → identical preceding entries</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ⁨AppendEntries⁩ اندیس و ⁨Term⁩ ورودی قبلی را همراه دارد. دنباله‌رو ورودی جدید را فقط وقتی می‌پذیرد که آن ورودی قبلی در لاگش مطابقت داشته باشد. این چک برای این است که لاگ‌ها از یک پیشوند مشترک جدا نشوند.

⁨Log Matching Property⁩ می‌گوید: اگر دو لاگ در یک اندیس، همان ⁨Term⁩ را داشته باشند، همه‌ی ورودی‌های قبل از آن هم یکسان‌اند. یعنی مطابقت در یک نقطه، تضمین پیشوند است—نه فقط همان یک خانه.

</div>
-->

---
layout: default
class: sc
section: Log Repair
---

<div class="sc-kicker">Divergence</div>

# Repairing an Inconsistent Follower Log

<div class="sc-lead">Leader keeps its log · follower discards the conflicting suffix</div>

<div class="sc-grid-2 mt-1" style="gap:0.8rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.85rem; margin-bottom:0.5rem">
      <div style="font-size:0.95rem; color:#fde68a; font-weight:700">Leader terms 1–5</div>
      <div class="sc-mono mt-2" style="font-size:1.05rem; color:#eaf0f8">[1, 1, 2, 3, 3]</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.85rem">
      <div style="font-size:0.95rem; color:#99f6e4; font-weight:700">Follower terms 1–4</div>
      <div class="sc-mono mt-2" style="font-size:1.05rem; color:#eaf0f8">[1, 1, 2, 2]</div>
    </div>
  </div>
  <div>
    <div v-click class="sc-card bad sc-in" style="--d:.2s; padding:0.65rem 0.85rem; margin-bottom:0.45rem">
      <div class="sc-card-sub" style="line-height:1.35">Previous index 4, term 3 → <span style="color:#fda4af">reject</span></div>
    </div>
    <div v-click class="sc-card sc-in" style="--d:.26s; padding:0.65rem 0.85rem; margin-bottom:0.45rem; border-color: rgba(244,193,74,0.4)">
      <div class="sc-card-sub" style="line-height:1.35">Back up to index 3, term 2 → <span style="color:#fde68a">match</span></div>
    </div>
    <div v-click class="sc-card good sc-in" style="--d:.32s; padding:0.65rem 0.85rem">
      <div class="sc-card-sub" style="line-height:1.35">Replace follower’s conflicting suffix (entries 4–5)</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 85" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.4s">
    <text x="40" y="30" fill="#93a6bd" style="font-size:12px">After repair, follower matches leader prefix:</text>
    <rect x="40" y="45" width="60" height="30" rx="6" fill="rgba(52,211,153,0.15)" stroke="#34d399" /><text x="70" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">1</text>
    <rect x="108" y="45" width="60" height="30" rx="6" fill="rgba(52,211,153,0.15)" stroke="#34d399" /><text x="138" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">1</text>
    <rect x="176" y="45" width="60" height="30" rx="6" fill="rgba(52,211,153,0.15)" stroke="#34d399" /><text x="206" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">2</text>
    <rect x="244" y="45" width="60" height="30" rx="6" fill="rgba(52,211,153,0.15)" stroke="#34d399" /><text x="274" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">3</text>
    <rect x="312" y="45" width="60" height="30" rx="6" fill="rgba(52,211,153,0.15)" stroke="#34d399" /><text x="342" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">3</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال دقیق منبع: لاگ رهبر از نظر ⁨Term⁩ در اندیس‌های ۱ تا ۵ برابر است با ⁨[1, 1, 2, 3, 3]⁩؛ دنباله‌رو تا اندیس ۴ دارد ⁨[1, 1, 2, 2]⁩. وقتی رهبر قبلی را اندیس ۴ با ⁨Term⁩ ۳ اعلام می‌کند، دنباله‌رو رد می‌کند چون آنجا ⁨Term⁩ ۲ دارد.

رهبر لاگ خودش را بازنویسی نمی‌کند؛ عقب می‌رود تا پیشوند مشترک را پیدا کند—اینجا اندیس ۳ با ⁨Term⁩ ۲. بعد دنباله‌رو پسوند متناقض را دور می‌ریزد و ورودی‌های رهبر را از آن نقطه به بعد می‌گیرد. تعمیر از سمت رهبر هدایت می‌شود، نه با ادغام دوطرفه.

</div>
-->

---
layout: default
class: sc
section: Safety
---

<div class="sc-kicker">Election Restriction</div>

# Election Restriction and Leader Completeness

<div class="sc-lead">Every new leader already has all committed entries</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe">Up-to-date vote rule</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Vote only for a candidate with an up-to-date log</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Compare last-entry term first; if equal, compare log length</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Quorum overlap</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Committed entry is on a majority</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Election also needs a majority</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Overlapping majorities protect committed entries</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <circle cx="200" cy="55" r="55" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <circle cx="300" cy="55" r="55" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <circle cx="250" cy="55" r="18" fill="rgba(167,139,250,0.35)" stroke="#a78bfa" stroke-width="2" />
    <text x="250" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="800">has it</text>
    <text x="120" y="55" fill="#99f6e4" style="font-size:12px">commit majority</text>
    <text x="380" y="55" fill="#fde68a" style="font-size:12px">election majority</text>
    <rect x="520" y="25" width="360" height="60" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="700" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Leader Completeness</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

محدودیت انتخابات جلوی رهبر شدن کاندیدای عقب‌مانده را می‌گیرد. رأی فقط به کاندیدایی داده می‌شود که لاگش به‌روز باشد: اول ⁨Term⁩ آخرین ورودی مقایسه می‌شود؛ اگر برابر بود، طول لاگ. ورودی ⁨commit⁩شده روی یک اکثریت است؛ انتخابات هم اکثریت می‌خواهد؛ هم‌پوشانی این دو اکثریت از ورودی‌های متعهد محافظت می‌کند.

نتیجه همان ⁨Leader Completeness⁩ است: هر رهبر تازه‌انتخاب‌شده از قبل همه‌ی ورودی‌های قبلاً ⁨commit⁩شده را دارد. رأی‌دهنده‌ای که ورودی متعهد را دارد، به کاندیدای عقب‌تر رأی نمی‌دهد.

</div>
-->

---
layout: default
class: sc
section: Commit Rule
---

<div class="sc-kicker">Subtle Rule</div>

# Commit Rule for Earlier-Term Entries

<div class="sc-lead">Count replicas for commitment of entries from the leader’s current term</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="90" height="50" rx="10" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" />
    <text x="85" y="70" text-anchor="middle" fill="#cbd5e1" style="font-size:12px">t3</text>
    <rect x="140" y="40" width="90" height="50" rx="10" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" />
    <text x="185" y="70" text-anchor="middle" fill="#cbd5e1" style="font-size:12px">t3</text>
    <rect x="240" y="40" width="90" height="50" rx="10" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="285" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">t5 now</text>
    <text x="185" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Older-term entries · current-term entry</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="400" y="30" width="480" height="170" rx="14" fill="rgba(16,27,43,0.65)" stroke="#2a3f5c" />
    <text x="640" y="65" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Earlier-term entry on a majority</text>
    <text x="640" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">is not, by itself, enough to mark committed</text>
    <text x="640" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Commit a current-term entry</text>
    <text x="640" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">→ preceding entries become committed too</text>
    <text x="640" y="180" text-anchor="middle" fill="#ddd6fe" style="font-size:12px">New leader may append an empty entry at term start</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این قانون ظریف را حفظ کنید: رهبر برای ⁨commit⁩، تکرار ورودی‌های ⁨Term⁩ جاری خودش را می‌شمارد. اینکه یک ورودی از ⁨Term⁩ قبلی روی اکثریت باشد، به‌تنهایی برای علامت‌زدن ⁨committed⁩ کافی نیست—منبع می‌گوید چنین ورودی‌ای هنوز ممکن است در سناریوهایی بازنویسی شود.

وقتی یک ورودی ⁨Term⁩ جاری ⁨commit⁩ شود، ورودی‌های قبلی‌اش هم ⁨committed⁩ می‌شوند. برای همین رهبر جدید گاهی در ابتدای ⁨Term⁩ یک ورودی خالی اضافه می‌کند تا با ⁨commit⁩ آن، پیشوند قدیمی را هم ایمن کند. جزئیات گام‌به‌گام شکست در منبع حذف شده؛ روی خود قانون تمرکز کنید.

</div>
-->

---
layout: default
class: sc
section: Clients
---

<div class="sc-kicker">Client Protocol</div>

# Client Requests, Retries, and Duplicate Protection

<div class="sc-lead">Uncertain response → retry · unique request ID skips duplicates</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="110" height="44" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="85" y="67" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="800">Client</text>
    <ScArrow :x1="150" :y1="62" :x2="210" :y2="62" color="#6d829b" :width="2" />
    <rect x="220" y="30" width="150" height="64" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="295" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Leader</text>
    <text x="295" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">commits write</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="295" :y1="100" :x2="295" :y2="130" color="#fb7185" :width="2" />
    <rect x="220" y="140" width="150" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="295" y="170" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">crashes before reply</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="460" y="40" width="420" height="160" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="670" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Client retries via new leader</text>
    <text x="670" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Follower redirects / points to leader</text>
    <text x="670" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px">Unique request ID</text>
    <text x="670" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">State machine skips the duplicate</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کلاینت‌ها نوشتن را به رهبر می‌فرستند. اگر به دنباله‌رو برسند، دنباله‌رو هدایت می‌کند یا رهبر را نشان می‌دهد. مشکل مبهم این است: رهبر فرمان را ⁨commit⁩ می‌کند ولی قبل از پاسخ کرش می‌کند. کلاینت نمی‌داند آیا اعمال شده یا نه، پس ⁨retry⁩ می‌کند.

با شناسه‌ی یکتای درخواست برای هر کلاینت، ماشین حالت تکرار را تشخیص می‌دهد و ⁨duplicate⁩ را دوباره اجرا نمی‌کند. بدون این محافظت، ⁨retry⁩ می‌تواند اثر جانبی را دو بار اعمال کند.

</div>
-->

---
layout: default
class: sc
section: Reads
---

<div class="sc-kicker">Linearizable Reads</div>

# Reads and Leadership Confirmation

<div class="sc-lead">A partitioned old leader may return stale data</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="30" width="280" height="150" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="180" y="60" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Old leader (partitioned)</text>
    <text x="180" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Thinks it is still leader</text>
    <text x="180" y="125" text-anchor="middle" fill="#fda4af" style="font-size:13px">May serve a stale read</text>
    <text x="180" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unaware of new election</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="380" y="30" width="500" height="150" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="630" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Options from the source</text>
    <text x="630" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">1. Confirm leadership with a majority before the read</text>
    <text x="630" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px">2. Leader lease · timing assumptions (bounded clock drift)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خواندن نیاز به مراقبت ویژه دارد. رهبر قدیمی که از اکثریت جدا شده ممکن است نداند رهبر جدیدی انتخاب شده، و داده‌ی کهنه برگرداند. پس نمی‌توان فرض کرد هر رهبری بدون تأیید اضافه، هر خواندنی را ایمن سرو می‌کند.

منبع دو راه می‌گوید: قبل از سرو خواندن، رهبری را با اکثریت تأیید کنید؛ یا از ⁨leader lease⁩ استفاده کنید که به فرض‌های زمانی مثل کران روی ⁨clock drift⁩ وابسته است—نه یک ضمانت رایگان بدون فرض. انتخاب بین تأخیر تأیید اکثریت و اتکا به زمان‌بندی است.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Log Compaction</div>

# Snapshots and Log Compaction

<div class="sc-lead">Save state-machine state · discard earlier log · catch up lagging followers</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="30" y="40" width="50" height="36" rx="6" fill="rgba(148,163,184,0.2)" stroke="#94a3b8" />
    <rect x="88" y="40" width="50" height="36" rx="6" fill="rgba(148,163,184,0.2)" stroke="#94a3b8" />
    <rect x="146" y="40" width="50" height="36" rx="6" fill="rgba(148,163,184,0.2)" stroke="#94a3b8" />
    <rect x="204" y="40" width="50" height="36" rx="6" fill="rgba(148,163,184,0.2)" stroke="#94a3b8" />
    <text x="160" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Long log</text>
    <ScArrow :x1="280" :y1="58" :x2="340" :y2="58" color="#6d829b" :width="2" />
    <rect x="360" y="25" width="180" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="450" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Snapshot</text>
    <text x="450" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">last index + term</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="580" y="25" width="80" height="36" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <rect x="668" y="25" width="80" height="36" rx="6" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="660" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px">New entries after snapshot</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="120" y="130" width="680" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Far-behind follower → InstallSnapshot → continue with new entries</text>
    <text x="460" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">After safe snapshot storage, earlier log entries can be discarded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ برای همیشه رشد نمی‌کند. ⁨Snapshot⁩ وضعیت فعلی ماشین حالت را ذخیره می‌کند؛ بعد از ذخیره‌ی ایمن، ورودی‌های قدیمی‌تر لاگ دور ریخته می‌شوند. خود ⁨snapshot⁩ آخرین اندیس و ⁨Term⁩ شامل‌شده را نگه می‌دارد تا چک سازگاری بعدی ممکن بماند.

اگر دنباله‌رو خیلی عقب باشد، رهبر به‌جای هزاران ورودی قدیمی، ⁨InstallSnapshot⁩ می‌فرستد؛ دنباله‌رو ⁨snapshot⁩ را نصب می‌کند و بعد با تکثیر عادی ورودی‌های جدید ادامه می‌دهد. نتیجه: فضای کمتر و ری‌استارت سریع‌تر، بدون از دست دادن سازگاری.

</div>
-->

---
layout: default
class: sc
section: Membership
---

<div class="sc-kicker">Configuration Changes</div>

# Safe Membership Changes

<div class="sc-lead">A careless transition can create separate old and new majorities</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="30" y="30" width="200" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="130" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Old config</text>
    <text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">majority of Cold</text>
  </g>
  <g v-click class="sc-in" style="--d:.2s">
    <rect x="280" y="20" width="280" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="420" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Joint Consensus</text>
    <text x="420" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Majority of Cold AND Cnew</text>
    <text x="420" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Combined configuration stage</text>
  </g>
  <g v-click class="sc-in" style="--d:.3s">
    <rect x="610" y="30" width="200" height="100" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="710" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">New config</text>
    <text x="710" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">majority of Cnew</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.4s; white-space:normal">Joint Consensus: both majorities</div>
  <div class="sc-chip gold sc-in" style="--d:.46s; white-space:normal">Single-server changes: one add/remove at a time</div>
</div>

<!--
<div dir="rtl" lang="fa">

تغییر عضویت خطرناک است. اگر مجموعه‌ی قدیمی و جدید هم‌زمان پیکربندی‌های متفاوتی داشته باشند، ممکن است دو اکثریت جدا ساخته شود و تصمیم‌های متناقض بگیرند.

⁨Joint Consensus⁩ در مرحله‌ی میانی برای هر تصمیم، اکثریت پیکربندی قدیمی و اکثریت پیکربندی جدید را با هم لازم می‌داند. منبع بعداً رویکرد تغییر تک‌سروره را هم مطرح می‌کند: هر بار فقط یک سرور اضافه یا حذف شود تا اکثریت‌ها هم‌پوشانی داشته باشند. همه‌ی پیاده‌سازی‌ها لزوماً یک روش را استفاده نمی‌کنند؛ هر دو در منبع به‌عنوان مسیر ایمن آمده‌اند.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Scaling</div>

# Performance and Scaling

<div class="sc-lead">One leader limits throughput per Raft group · shard into many groups</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Latency</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Commit waits for a leader-to-majority round trip</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Cross-region distance increases latency</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Throughput tools</div>
    <div class="sc-chips mt-3" style="gap:0.4rem">
      <div class="sc-chip teal" style="font-size:0.9rem">Batching</div>
      <div class="sc-chip teal" style="font-size:0.9rem">Pipelining</div>
      <div class="sc-chip teal" style="font-size:0.9rem; white-space:normal">Parallel Disk Writes</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="20" width="280" height="75" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="180" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Raft group A</text>
    <text x="180" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Leader on Server 1 · range X</text>
    <rect x="400" y="20" width="280" height="75" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="540" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Raft group B</text>
    <text x="540" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Leader on Server 3 · range Y</text>
    <text x="780" y="60" fill="#ddd6fe" style="font-size:12px">Independent groups</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل عملکرد منبع ساده است: ⁨commit⁩ معمولاً منتظر یک رفت‌وبرگشت رهبر تا اکثریت می‌ماند. فاصله‌ی بین‌منطقه‌ای این تأخیر را بالا می‌برد. مثال‌های تأخیر تک‌مرکز داده و بین‌منطقه‌ای در منبع تقریبی‌اند—نه تضمین جهانی.

برای توان‌دهی: ⁨Batching⁩، ⁨Pipelining⁩، و نوشتن موازی دیسک. یک رهبر، توان‌دهی هر گروه ⁨Raft⁩ را محدود می‌کند؛ برای همین سیستم‌ها داده را به بازه‌های زیاد می‌شکنند و هر بازه گروه ⁨Raft⁩ مستقل دارد تا رهبرها و ترافیک روی ماشین‌های مختلف پخش شوند.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">In the Wild</div>

# Raft in Production

<div class="sc-lead">Examples named by the source · understandability + strong consistency with fault tolerance</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">etcd</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Cluster configuration and Kubernetes backing store</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Consul</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Service catalog and key-value data</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe">CockroachDB · TiKV</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Replicate data ranges</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.85rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Kafka (KRaft)</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Cluster metadata</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.85rem; border-color: rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">RabbitMQ quorum queues</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Replicated messages</div>
  </div>
  <div class="sc-card sc-in" style="--d:.38s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#eaf0f8">Why teams choose it</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Understandable · strongly consistent · fault tolerant</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این‌ها مثال‌هایی‌اند که منبع نام می‌برد—نه فهرست کامل صنعت و نه تأیید محصول. ⁨etcd⁩ برای پیکربندی خوشه و پشتوانه‌ی ⁨Kubernetes⁩؛ ⁨Consul⁩ برای کاتالوگ سرویس و داده‌ی کلید-مقدار؛ ⁨CockroachDB⁩ و ⁨TiKV⁩ برای تکرار بازه‌های داده؛ ⁨KRaft⁩ در ⁨Kafka⁩ برای فراداده‌ی خوشه؛ و ⁨quorum queue⁩های ⁨RabbitMQ⁩ برای پیام‌های تکراری.

دلیل انتخاب ⁨Raft⁩ در منبع روشن است: قابل‌فهم بودن، به‌همراه سازگاری قوی و تحمل خرابی. جزئیات پیاده‌سازی هر محصول را فراتر از آنچه منبع گفته اضافه نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: The Raft Safety Story

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="25" width="160" height="55" rx="12" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="100" y="57" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">Election</text>
    <ScArrow :x1="190" :y1="52" :x2="230" :y2="52" color="#6d829b" :width="2" />
    <rect x="240" y="25" width="160" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="320" y="57" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Replication</text>
    <ScArrow :x1="410" :y1="52" :x2="450" :y2="52" color="#6d829b" :width="2" />
    <rect x="460" y="25" width="160" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="540" y="57" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Commit</text>
    <ScArrow :x1="630" :y1="52" :x2="670" :y2="52" color="#6d829b" :width="2" />
    <rect x="680" y="25" width="200" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="780" y="57" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Apply</text>
  </g>
</svg>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.2s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">Terms and randomized timeouts elect a leader</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">AppendEntries replicates ordered log entries</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">Majorities commit entries</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">Log matching repairs divergent suffixes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.36s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">Election restriction preserves committed entries</div>
  </div>
  <div class="sc-card sc-in" style="--d:.4s; padding:0.6rem 0.8rem">
    <div class="sc-card-sub" style="line-height:1.3">Snapshots and safe membership changes support long-lived clusters</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی داستان ⁨Safety⁩ در ⁨Raft⁩: ⁨Term⁩ها و تایم‌اوت تصادفی یک نقطه‌ی ترتیب می‌سازند—رهبر. ⁨AppendEntries⁩ ورودی‌های مرتب را تکثیر می‌کند؛ اکثریت آن‌ها را ⁨commit⁩ می‌کند؛ بعد اعمال روی ماشین حالت انجام می‌شود.

⁨Log Matching⁩ پسوندهای واگرا را تعمیر می‌کند و محدودیت انتخابات ورودی‌های متعهد را حفظ می‌کند. ⁨Snapshot⁩، ⁨retry⁩ کلاینت، خواندن با تأیید رهبری، و تغییر عضویت امن، بخش‌های ضروری سیستم واقعی‌اند—نه حاشیه‌ی اختیاری. ممنون که تا پایان همراه بودید.

</div>
-->
