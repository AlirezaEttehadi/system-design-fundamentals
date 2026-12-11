---
theme: default
title: Vector Clocks in Distributed Systems
info: |
  Vector Clocks in Distributed Systems — System Design Fundamentals, Session 103.
  A Persian-narrated educational video covering causality vs concurrency, vector
  history summaries, the three update rules, max-merge rationale, sparse maps,
  a three-process worked example, comparison algebra, version vectors, siblings,
  dotted version vectors, storage cost, pruning, limits, pitfalls, and when to
  choose which clock.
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
  ogTitle: Vector Clocks in Distributed Systems
  ogDescription: Distinguishing causal dependency from concurrency with one counter per participant
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 103</div>
<h1 style="font-size: 2.15rem; line-height: 1.08">Vector Clocks<br>in Distributed Systems</h1>
<div class="mt-4 text-xl muted leading-snug">Distinguishing Causal Dependency from Concurrency</div>
<div class="sc-chips mt-5" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.12s; white-space:normal">One Counter per Participant</div>
  <div class="sc-chip gold sc-in" style="--d:.2s; white-space:normal">Detect Happens-Before and Concurrency</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <circle cx="80" cy="110" r="36" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.5" />
    <text x="80" y="106" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">P₁</text>
    <text x="80" y="126" text-anchor="middle" fill="#93a6bd" style="font-size:12px">[0, 0, 0]</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="230" cy="110" r="36" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="230" y="106" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">P₂</text>
    <text x="230" y="126" text-anchor="middle" fill="#93a6bd" style="font-size:12px">[0, 0, 0]</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <circle cx="380" cy="110" r="36" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" stroke-width="2.5" />
    <text x="380" y="106" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">P₃</text>
    <text x="380" y="126" text-anchor="middle" fill="#93a6bd" style="font-size:12px">[0, 0, 0]</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <line x1="116" y1="110" x2="194" y2="110" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
    <line x1="266" y1="110" x2="344" y2="110" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
    <rect x="70" y="200" width="320" height="70" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="230" y="232" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Each process holds a vector Vᵢ</text>
    <text x="230" y="254" text-anchor="middle" fill="#93a6bd" style="font-size:13px">one entry for every participant</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سوم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Vector Clocks⁩ تو سیستم‌های توزیع‌شده.

جلسه‌ی لمپورت یه محدودیت جدی داشت. اگه ⁨A → B⁩ باشه، اون‌وقت ⁨L(A) < L(B)⁩. ولی برعکسش درست نیست. برچسب کوچک‌تر علیت رو ثابت نمی‌کنه. ممکنه دو تا رویداد مستقل باشن و فقط شمارنده‌ها این عددها رو ساخته باشن.

⁨Vector Clock⁩ دقیقاً همین مسئله رو حل می‌کنه. به‌جای یه شمارنده، برای هر شرکت‌کننده یه شمارنده نگه می‌داریم. مثلاً سه تا ⁨process⁩، سه تا ورودی تو بردار. با این خلاصه‌ی تاریخ می‌تونیم بگیم یه رویداد تاریخ اون یکی رو شامل شده، یا دو تا رویداد هم‌زمان بودن و روی هم اثر نداشتن. تو این ویدیو قواعد، یه مثال کامل، ⁨Version Vector⁩، و محدودیت‌های عملی رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# The Missing Piece: Causality vs. Concurrency

<div class="sc-lead">Scalar clocks preserve order one way—they cannot prove it.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#99f6e4">Lamport</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; line-height:1.4">If A caused B, then L(A) &lt; L(B)</div>
    <div class="sc-chip bad mt-4" style="white-space:normal; line-height:1.35">The catch: L(A) &lt; L(B) does NOT mean A caused B</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.95rem 1.05rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fde68a">Vector solution</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; line-height:1.4">Track each participant’s progress independently</div>
    <div class="sc-chip gold mt-4" style="white-space:normal; line-height:1.35">Did one event include the other’s history—or were they independent?</div>
  </div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <text x="200" y="22" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">causal chain</text>
    <circle cx="80" cy="70" r="18" fill="#5eead4" />
    <text x="80" y="75" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">A</text>
    <circle cx="200" cy="70" r="18" fill="#5eead4" />
    <text x="200" y="75" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">B</text>
    <circle cx="320" cy="70" r="18" fill="#5eead4" />
    <text x="320" y="75" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">C</text>
    <ScArrow :x1="98" :y1="70" :x2="182" :y2="70" color="#34d399" :width="2.3" />
    <ScArrow :x1="218" :y1="70" :x2="302" :y2="70" color="#34d399" :width="2.3" />
    <text x="200" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">history flows through messages</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="700" y="22" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">independent · misleading scalars</text>
    <circle cx="620" cy="70" r="18" fill="#5eead4" />
    <text x="620" y="75" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">X</text>
    <text x="620" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px">L=5</text>
    <circle cx="780" cy="70" r="18" fill="#f4c14a" />
    <text x="780" y="75" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">Y</text>
    <text x="780" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px">L=7</text>
    <path d="M640 70 H760" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" fill="none" />
    <text x="700" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no causal path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

انگیزه همین‌جاست. ساعت اسکالر لمپورت ترتیب علّی رو فقط از یه طرف حفظ می‌کنه. اگه ⁨A⁩ علت ⁨B⁩ باشه، برچسبش کوچک‌تره. ولی وقتی فقط دو تا عدد می‌بینید، مثلاً پنج و هفت، نمی‌دونید واقعاً یکی تاریخ اون یکی رو دیده، یا دو تا ⁨process⁩ مستقل جلو رفتن و عددها گمراه‌کننده‌ان.

تو سیستم‌های واقعی، وقتی باید بدونید دو تا ⁨update⁩ از هم خبر داشتن یا بدون اثر روی هم رخ دادن، اسکالر کافی نیست. سؤال درست اینه: آیا یه رویداد تاریخ اون یکی رو شامل کرده، یا مستقل بودن؟ جواب ⁨Vector Clock⁩ اینه که پیشرفت هر شرکت‌کننده رو جداگانه دنبال کنه.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Core Concept</div>

# A Vector Summarizes History

<div class="sc-lead">Not wall-clock time — a compact summary of observed history.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:1rem 1.1rem; border-color: rgba(94,234,212,0.4)">
      <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Format · [P1, P2, P3]</div>
      <div style="margin-top:0.85rem; text-align:center">
        <div style="font-family:var(--slidev-font-mono); font-size:2.4rem; font-weight:800; color:#eaf0f8">[3, 2, 1]</div>
      </div>
    </div>
    <div class="sc-chip gold sc-in mt-3" style="--d:.28s; white-space:normal">Counters of witnessed progress—not seconds</div>
  </div>
  <div style="display:flex; flex-direction:column; gap:0.55rem">
    <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem 1rem">
      <div style="display:flex; justify-content:space-between; align-items:center">
        <div style="color:#99f6e4; font-weight:700">Known from P₁</div>
        <div style="font-family:var(--slidev-font-mono); color:#eaf0f8; font-size:1.25rem; font-weight:800">3 events</div>
      </div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.75rem 1rem; border-color: rgba(244,193,74,0.4)">
      <div style="display:flex; justify-content:space-between; align-items:center">
        <div style="color:#fde68a; font-weight:700">Known from P₂</div>
        <div style="font-family:var(--slidev-font-mono); color:#eaf0f8; font-size:1.25rem; font-weight:800">2 events</div>
      </div>
    </div>
    <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem 1rem; border-color: rgba(167,139,250,0.4)">
      <div style="display:flex; justify-content:space-between; align-items:center">
        <div style="color:#ddd6fe; font-weight:700">Known from P₃</div>
        <div style="font-family:var(--slidev-font-mono); color:#eaf0f8; font-size:1.25rem; font-weight:800">1 event</div>
      </div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

بردار یه خلاصه‌ی فشرده از تاریخِ دیده‌شده‌ست، نه ⁨wall clock⁩. فرمت ⁨[P1, P2, P3]⁩ یعنی برای هر ⁨process⁩ یه ورودی. بردار ⁨[3, 2, 1]⁩ یعنی این رویداد می‌دونه از ⁨P1⁩ سه تا رویداد، از ⁨P2⁩ دو تا، و از ⁨P3⁩ یکی رخ داده.

این عددها ثانیه یا میلی‌ثانیه نیستن. شمارنده‌ی پیشرفت هر شرکت‌کننده‌ان. یعنی این رویداد خاص تا این لحظه چقدر از تاریخ هر ⁨process⁩ رو دیده. همین فرق رو تو ذهن نگه دارید تا مقایسه‌ی بردارها معنی پیدا کنه.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Comparing Histories: Inclusion vs. Concurrency

<div class="sc-lead">Neither contains the other → neither knew about the other.</div>

<div style="display:flex; flex-direction:column; gap:0.7rem; margin-top:0.5rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1.05rem">
    <div style="display:flex; align-items:center; gap:1rem">
      <div style="font-family:var(--slidev-font-mono); color:#93a6bd; font-size:1.05rem">Base</div>
      <div style="font-family:var(--slidev-font-mono); color:#eaf0f8; font-size:1.35rem; font-weight:800">[3, 2, 1]</div>
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.85rem 1.05rem">
    <div style="display:flex; align-items:center; gap:1rem; flex-wrap:wrap">
      <div style="font-family:var(--slidev-font-mono); color:#a7f3d0; font-size:1.25rem; font-weight:800">[3, 2, 2]</div>
      <div style="color:#6d829b">→</div>
      <div style="flex:1; color:#eaf0f8; font-size:1.02rem; line-height:1.35">Includes all of [3, 2, 1] + 1 more from P3 · Happened-Before</div>
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.24s; padding:0.85rem 1.05rem">
    <div style="display:flex; align-items:center; gap:1rem; flex-wrap:wrap">
      <div style="font-family:var(--slidev-font-mono); color:#fecaca; font-size:1.25rem; font-weight:800">[4, 1, 1]</div>
      <div style="color:#6d829b">→</div>
      <div style="flex:1; color:#eaf0f8; font-size:1.02rem; line-height:1.35">More from P1, but less from P2 · Concurrent!</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.34s">
    <circle cx="200" cy="45" r="16" fill="#5eead4" />
    <text x="200" y="50" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">V</text>
    <ScArrow :x1="220" :y1="45" :x2="340" :y2="45" color="#34d399" :width="2.3" />
    <circle cx="360" cy="45" r="16" fill="#34d399" />
    <text x="360" y="50" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">+</text>
    <text x="280" y="28" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">builds on history</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <circle cx="620" cy="45" r="16" fill="#5eead4" />
    <text x="620" y="50" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">V</text>
    <path d="M640 35 Q700 10 760 35" stroke="#fb7185" stroke-width="2.3" fill="none" />
    <path d="M640 55 Q700 80 760 55" stroke="#f4c14a" stroke-width="2.3" fill="none" />
    <circle cx="780" cy="35" r="14" fill="#fb7185" />
    <circle cx="780" cy="55" r="14" fill="#f4c14a" />
    <text x="700" y="90" text-anchor="middle" fill="#fda4af" style="font-size:12px">independent branch</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حالا مقایسه‌ی تاریخ‌ها. از پایه‌ی ⁨[3, 2, 1]⁩ شروع می‌کنیم. بردار ⁨[3, 2, 2]⁩ همه‌ی تاریخ پایه رو داره، به‌علاوه‌ی یه رویداد بیشتر از ⁨P3⁩. پس این تاریخ شامل پایه‌ست. رابطه‌ی ⁨Happened-Before⁩.

ولی ⁨[4, 1, 1]⁩ از ⁨P1⁩ بیشتر دیده و از ⁨P2⁩ کمتر. هیچ‌کدوم اون یکی رو دربرنمی‌گیره. یعنی هیچ‌کدوم از تاریخ اون یکی خبر نداشته. این اثبات هم‌زمانیه. وقتی بردار ⁨A⁩ از یه ⁨node⁩ بیشتر دیده و بردار ⁨B⁩ از ⁨node⁩ دیگه، رویدادها مستقل رخ دادن.

</div>
-->

---
layout: default
class: sc
section: Rules
---

<div class="sc-kicker">Algorithm</div>

# The Three Algorithm Rules

<div class="sc-lead">All counters initialize at 0.</div>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div class="sc-chip teal" style="margin-bottom:0.65rem"><span class="n">1</span> Local</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4; line-height:1.3">Increment your own entry</div>
    <div class="sc-card-sub mt-3" style="font-family:var(--slidev-font-mono); font-size:0.95rem; line-height:1.4">Vᵢ[i] = Vᵢ[i] + 1</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="margin-bottom:0.65rem"><span class="n">2</span> Send</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a; line-height:1.3">Inc own entry, attach full vector</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem; line-height:1.4">Message carries complete Vᵢ—not just one counter</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.9rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-chip" style="margin-bottom:0.65rem; border-color:rgba(167,139,250,0.45); color:#ddd6fe"><span class="n">3</span> Receive</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe; line-height:1.3">Merge with max, then +1</div>
    <div class="sc-card-sub mt-3" style="font-family:var(--slidev-font-mono); font-size:0.88rem; line-height:1.45">Vᵢ[j] = max(Vᵢ[j], Vₘ[j]) ∀j<br>then Vᵢ[i] = Vᵢ[i] + 1</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا قاعده‌ی الگوریتم رو دقیق ببینید. همه‌ی شمارنده‌ها از صفر شروع می‌شن.

قاعده‌ی یک، رویداد محلی: فقط ورودی خودتون رو یکی زیاد کنید، ⁨Vᵢ[i] = Vᵢ[i] + 1⁩. قاعده‌ی دو، ارسال: اول ورودی خودتون رو زیاد کنید، بعد کل بردار ⁨Vᵢ⁩ رو به پیام بچسبونید. چرا کل بردار؟ چون گیرنده باید بدونه فرستنده تو کل سیستم چی دیده، نه فقط شمارنده‌ی محلی خودش.

قاعده‌ی سه، دریافت: اول برای هر اندیس ⁨j⁩، بیشینه‌ی مقدار محلی و مقدار پیام رو بگیرید. بعد ورودی خودتون رو یکی زیاد کنید تا خودِ رویداد دریافت ثبت بشه. منبع جای خالی برای کد داشت. ما کد ساختگی نمی‌نویسیم. همین قواعد صریح کافین.

</div>
-->

---
layout: default
class: sc
section: Max
---

<div class="sc-kicker">Receive Merge</div>

# Why Take the Maximum Across Entries?

<div class="sc-lead">Addition would double-count shared history.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#99f6e4">Each entry j</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Counts observed events from Pⱼ</div>
    <div class="sc-chip teal mt-4" style="white-space:normal; line-height:1.35">Receiver knows 3 · Sender knows 5 → 5 already includes the 3</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fde68a">Why max, not addition?</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Shared history from a third node would be counted twice if you add</div>
    <div class="sc-chip gold mt-4" style="white-space:normal; line-height:1.35">Final +1 records the receive event itself</div>
  </div>
</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="60" y="30" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Receiver</text>
    <text x="160" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">…, 3, …</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="360" y="30" width="200" height="90" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Sender</text>
    <text x="460" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">…, 5, …</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="260" :y1="75" :x2="350" :y2="75" color="#2a3f5c" :width="2" noHead />
    <ScArrow :x1="560" :y1="75" :x2="650" :y2="75" color="#f4c14a" :width="2.5" />
    <rect x="660" y="30" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="760" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Merged</text>
    <text x="760" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">max → 5</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا برای هر ورودی ⁨max⁩ می‌گیریم؟ چون هر ورودی ⁨j⁩ تعداد رویدادهای دیده‌شده از ⁨Pⱼ⁩ رو می‌شماره. اگه گیرنده سه تا رویداد از یه ⁨node⁩ رو می‌دونه و فرستنده پنج تا، اون پنج تا از قبل شامل اون سه تاست. پس نتیجه پنجه، نه هشت.

اگه جمع می‌کردیم، تاریخ مشترک از ⁨node⁩ سوم دوباره شمرده می‌شد. ⁨max⁩ مثل ادغام دو تا مجموعه از تاریخه. اجتماع، بدون تکرار. بعد از ادغام، ⁨+1⁩ روی ورودی خود گیرنده، وقوع خودِ رویداد دریافت رو ثبت می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Sparse
---

<div class="sc-kicker">Implementation</div>

# Implementation Detail: Sparse Maps

<div class="sc-lead">Missing entries are treated as 0.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Data structure</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Map from Participant ID → Counter</div>
    <div class="sc-chips mt-4" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
      <div class="sc-chip teal" style="white-space:normal">Avoids fixed-size arrays for idle or unknown nodes</div>
      <div class="sc-chip gold" style="white-space:normal">Serialize vector updates within each process</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem 1.1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Sparse example</div>
    <svg viewBox="0 0 400 180" class="sc-svg mt-2">
      <rect x="40" y="20" width="320" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="200" y="52" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800" font-family="monospace">{ P1: 2, P3: 4 }</text>
      <ScArrow :x1="200" :y1="80" :x2="200" :y2="110" color="#f4c14a" :width="2.3" />
      <rect x="70" y="120" width="260" height="45" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="200" y="149" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="700">missing P2 ≡ 0</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو پیاده‌سازی واقعی معمولاً آرایه‌ی ثابت و متراکم اختصاص نمی‌دن. ساختار داده یه ⁨Map⁩ از شناسه‌ی شرکت‌کننده به شمارنده‌ست. ⁨Sparse Map⁩. ورودی‌های غایب صفر حساب می‌شن. مثلاً ⁨{ P1: 2, P3: 4 }⁩ یعنی ⁨P2⁩ صفره.

این کار جلوی تخصیص آرایه‌ی ثابت برای ⁨node⁩های بیکار یا ناشناخته رو می‌گیره. یه نکته‌ی دیگه، ایمنی ⁨thread⁩: به‌روزرسانی بردار داخل هر ⁨process⁩ باید سریالی باشه تا دو تا رویداد هم‌زمان محلی، شمارنده‌ها رو خراب نکنن. باز هم کد ساختگی نمی‌نویسیم. همین قواعد ساختاری منبع کافین.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">Worked Example</div>

# Worked Example: The Execution Setup

<div class="sc-lead">Three processes · all start at [0, 0, 0] · vector format [P1, P2, P3]</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="36" y="55" fill="#99f6e4" style="font-size:15px" font-weight="800">P₁</text>
    <line x1="70" y1="50" x2="880" y2="50" stroke="#2a3f5c" stroke-width="2.5" />
    <text x="36" y="145" fill="#fde68a" style="font-size:15px" font-weight="800">P₂</text>
    <line x1="70" y1="140" x2="880" y2="140" stroke="#2a3f5c" stroke-width="2.5" />
    <text x="36" y="235" fill="#ddd6fe" style="font-size:15px" font-weight="800">P₃</text>
    <line x1="70" y1="230" x2="880" y2="230" stroke="#2a3f5c" stroke-width="2.5" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="220" :y1="55" :x2="320" :y2="125" color="#a78bfa" :width="2.3" />
    <rect x="230" y="75" width="70" height="26" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" />
    <text x="265" y="93" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">m₁</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="420" :y1="145" :x2="520" :y2="215" color="#a78bfa" :width="2.3" />
    <rect x="430" y="165" width="70" height="26" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" />
    <text x="465" y="183" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">m₂</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="620" :y1="225" :x2="740" :y2="60" color="#a78bfa" :width="2.3" />
    <rect x="650" y="130" width="70" height="26" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" />
    <text x="685" y="148" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">m₃</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="120" y="265" width="680" height="30" rx="10" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="460" y="285" text-anchor="middle" fill="#93a6bd" style="font-size:13px">m₁: P₁→P₂ · m₂: P₂→P₃ · m₃: P₃→P₁ — a causal communication loop</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بذارید صحنه‌ی مثال عملی رو بچینیم. سه تا ⁨process⁩، ⁨P1⁩ و ⁨P2⁩ و ⁨P3⁩، همه از ⁨[0, 0, 0]⁩ شروع می‌کنن. فرمت بردار همیشه ⁨[P1, P2, P3]⁩ هست.

سه تا پیام رد و بدل می‌شه. ⁨m1⁩ از ⁨P1⁩ به ⁨P2⁩، ⁨m2⁩ از ⁨P2⁩ به ⁨P3⁩، و ⁨m3⁩ از ⁨P3⁩ به ⁨P1⁩. این یه حلقه‌ی ارتباطی علّی می‌سازه. تاریخ از یه ⁨node⁩ به ⁨node⁩ بعدی جریان پیدا می‌کنه تا در نهایت برگرده به ⁨P1⁩. اسلاید بعد رویداد به رویداد بردارها رو حساب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Trace
---

<div class="sc-kicker">Worked Example</div>

# Tracing Events Step-by-Step

<div class="sc-lead">Watch P₁ at J jump from [3, 0, 0] to [4, 3, 3].</div>

<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.45rem; margin-top:0.35rem; font-size:0.92rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.5rem 0.7rem">
    <span style="color:#99f6e4; font-weight:700">A</span> P₁ local → <span style="font-family:var(--slidev-font-mono)">[1, 0, 0]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.5rem 0.7rem">
    <span style="color:#fde68a; font-weight:700">D</span> P₂ local → <span style="font-family:var(--slidev-font-mono)">[0, 1, 0]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.11s; padding:0.5rem 0.7rem">
    <span style="color:#ddd6fe; font-weight:700">G</span> P₃ local → <span style="font-family:var(--slidev-font-mono)">[0, 0, 1]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.5rem 0.7rem">
    <span style="color:#99f6e4; font-weight:700">B</span> P₁ send m₁ → <span style="font-family:var(--slidev-font-mono)">[2, 0, 0]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
    <span style="color:#fde68a; font-weight:700">E</span> recv m₁: max([0,1,0],[2,0,0]) → +P₂ → <span style="font-family:var(--slidev-font-mono)">[2, 2, 0]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.5rem 0.7rem">
    <span style="color:#fde68a; font-weight:700">F</span> P₂ send m₂ → <span style="font-family:var(--slidev-font-mono)">[2, 3, 0]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.23s; padding:0.5rem 0.7rem; border-color: rgba(167,139,250,0.4)">
    <span style="color:#ddd6fe; font-weight:700">H</span> recv m₂: max([0,0,1],[2,3,0]) → +P₃ → <span style="font-family:var(--slidev-font-mono)">[2, 3, 2]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.5rem 0.7rem">
    <span style="color:#ddd6fe; font-weight:700">I</span> P₃ send m₃ → <span style="font-family:var(--slidev-font-mono)">[2, 3, 3]</span>
  </div>
  <div class="sc-card sc-in" style="--d:.29s; padding:0.5rem 0.7rem">
    <span style="color:#99f6e4; font-weight:700">C</span> P₁ local → <span style="font-family:var(--slidev-font-mono)">[3, 0, 0]</span>
  </div>
  <div class="sc-card good sc-in" style="--d:.32s; padding:0.5rem 0.7rem">
    <span style="color:#a7f3d0; font-weight:700">J</span> recv m₃: max([3,0,0],[2,3,3]) → +P₁ → <span style="font-family:var(--slidev-font-mono)">[4, 3, 3]</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رویدادها رو قدم‌به‌قدم بگیم. اول سه تا رویداد محلی مستقل. ⁨A⁩ روی ⁨P1⁩ می‌شه ⁨[1,0,0]⁩، ⁨D⁩ روی ⁨P2⁩ می‌شه ⁨[0,1,0]⁩، ⁨G⁩ روی ⁨P3⁩ می‌شه ⁨[0,0,1]⁩.

⁨B⁩ ارسال ⁨m1⁩ه. ⁨P1⁩ ورودی خودش رو زیاد می‌کنه و ⁨[2,0,0]⁩ رو می‌فرسته. ⁨E⁩ دریافت روی ⁨P2⁩: بیشینه‌ی ⁨[0,1,0]⁩ و ⁨[2,0,0]⁩ می‌شه ⁨[2,1,0]⁩، بعد ورودی ⁨P2⁩ زیاد می‌شه و می‌رسیم به ⁨[2,2,0]⁩. ⁨F⁩ ارسال ⁨m2⁩: ⁨[2,3,0]⁩.

⁨H⁩ دریافت روی ⁨P3⁩: ⁨max([0,0,1], [2,3,0])⁩ و بعد ⁨+1⁩ روی ⁨P3⁩، می‌شه ⁨[2,3,2]⁩. ⁨I⁩ ارسال ⁨m3⁩: ⁨[2,3,3]⁩. هم‌زمان ⁨C⁩ محلی روی ⁨P1⁩ هنوز فقط ⁨[3,0,0]⁩ه. از زنجیره‌ی ⁨P2⁩ و ⁨P3⁩ خبر نداره.

نقطه‌ی کلیدی ⁨J⁩ه. ⁨P1⁩ پیام ⁨m3⁩ رو می‌گیره. ⁨max([3,0,0], [2,3,3])⁩ می‌شه ⁨[3,3,3]⁩، بعد ورودی خودش رو زیاد می‌کنه و می‌رسیم به ⁨[4,3,3]⁩. یهو کل زنجیره‌ای که از ⁨P2⁩ و ⁨P3⁩ گذشته رو یاد می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Algebra
---

<div class="sc-kicker">Formal Rules</div>

# Mathematical Comparison Rules

<div class="sc-lead">Every component must be ≤ — and at least one strictly smaller — for causal precedence.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; margin-bottom:0.55rem">
      <div style="font-family:var(--slidev-font-mono); font-size:1.05rem; color:#99f6e4; line-height:1.45">V<sub>A</sub> ≤ V<sub>B</sub> ⇔ ∀k, V<sub>A</sub>[k] ≤ V<sub>B</sub>[k]</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
      <div style="font-family:var(--slidev-font-mono); font-size:0.98rem; color:#fde68a; line-height:1.45">V<sub>A</sub> &lt; V<sub>B</sub> ⇔ V<sub>A</sub> ≤ V<sub>B</sub> and V<sub>A</sub> ≠ V<sub>B</sub></div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe; margin-bottom:0.55rem">Four outcomes</div>
    <div style="display:flex; flex-direction:column; gap:0.4rem; font-size:0.95rem">
      <div><span style="color:#a7f3d0; font-weight:700">V<sub>A</sub> &lt; V<sub>B</sub></span> → A → B</div>
      <div><span style="color:#a7f3d0; font-weight:700">V<sub>B</sub> &lt; V<sub>A</sub></span> → B → A</div>
      <div><span style="color:#93a6bd; font-weight:700">V<sub>A</sub> == V<sub>B</sub></span> → identical history</div>
      <div><span style="color:#fda4af; font-weight:700">Neither</span> → A ∥ B · Concurrent</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="20" width="200" height="70" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="140" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Compare entry-by-entry</text>
    <text x="140" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">all ≤ ?</text>
  </g>
  <ScArrow :x1="250" :y1="55" :x2="310" :y2="55" color="#6d829b" :width="2" />
  <g class="sc-in" style="--d:.38s">
    <rect x="320" y="10" width="160" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="400" y="36" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Yes + strict → &lt;</text>
    <rect x="320" y="60" width="160" height="40" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="400" y="86" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Mixed → Concurrent</text>
  </g>
  <ScArrow :x1="490" :y1="55" :x2="550" :y2="55" color="#6d829b" :width="2" />
  <g class="sc-in" style="--d:.46s">
    <rect x="560" y="20" width="320" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="720" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Decide: → · ← · == · ∥</text>
    <text x="720" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">partial order over events</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تعریف صوری نابرابری بردار اینه. ⁨V_A ≤ V_B⁩ اگه و فقط اگه برای همه‌ی اندیس‌ها، ورودی ⁨A⁩ کوچک‌تر یا مساوی ⁨B⁩ باشه. برای ⁨V_A < V_B⁩ علاوه بر اون، حداقل یه ورودی باید اکیداً کوچک‌تر باشه. یعنی بردارها برابر نباشن.

چهار تا نتیجه ممکنه. اگه ⁨V_A < V_B⁩ اون‌وقت ⁨A → B⁩. برعکسش برای ⁨B → A⁩. برابری یعنی تاریخِ دیده‌شده‌ی یکسان. و اگه هیچ‌کدوم کوچک‌تر نباشه، رویدادها هم‌زمان‌ان، ⁨A ∥ B⁩. تأکید اینه: تک‌تک مؤلفه‌ها باید بررسی بشن. جمع یا میانگین معنی نداره.

</div>
-->

---
layout: default
class: sc
section: Proof
---

<div class="sc-kicker">On Real Events</div>

# Comparing Real Events: Causality vs. Concurrency

<div class="sc-lead">Same algebra · two different outcomes from the worked example.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#a7f3d0">Causal · B and E</div>
    <div class="sc-card-sub mt-3" style="font-family:var(--slidev-font-mono); font-size:1.05rem; line-height:1.5">
      B = [2, 0, 0]<br>
      E = [2, 2, 0]
    </div>
    <div class="sc-chip good mt-4" style="white-space:normal; line-height:1.35">Every entry of B ≤ E · 0 &lt; 2 → B → E</div>
    <div class="sc-card-sub mt-2">Matches m₁ send / receive</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fecaca">Concurrent · C and F</div>
    <div class="sc-card-sub mt-3" style="font-family:var(--slidev-font-mono); font-size:1.05rem; line-height:1.5">
      C = [3, 0, 0] · P₁ saw 3<br>
      F = [2, 3, 0] · P₂ saw 3
    </div>
    <div class="sc-chip bad mt-4" style="white-space:normal; line-height:1.35">C higher on P₁ · F higher on P₂ → C ∥ F</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

حالا اثبات روی رویدادهای واقعی مثال. جفت ⁨B⁩ و ⁨E⁩: ⁨B = [2,0,0]⁩ و ⁨E = [2,2,0]⁩. همه‌ی ورودی‌های ⁨B⁩ کوچک‌تر یا مساوی ⁨E⁩ان و حداقل یکی اکیداً کوچک‌تره. پس ⁨B → E⁩. دقیقاً با ارسال و دریافت ⁨m1⁩ جور درمیاد.

جفت ⁨C⁩ و ⁨F⁩: ⁨C = [3,0,0]⁩ روی ⁨P1⁩ سه تا رویداد دیده. ⁨F = [2,3,0]⁩ روی ⁨P2⁩ سه تا رویداد دیده. ⁨C⁩ تو ⁨P1⁩ بالاتره، ⁨F⁩ تو ⁨P2⁩. هیچ‌کدوم اون یکی رو شامل نمی‌شه، پس ⁨C ∥ F⁩. ساعت اسکالر هیچ‌وقت نمی‌تونست این هم‌زمانی رو تشخیص بده.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">From Clocks to Data</div>

# From Event Clocks to Version Vectors

<div class="sc-lead">Track versions of a specific data item—not every CPU or network event.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Event clocks</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Track all internal events across a cluster</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Version vectors</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Track versions of a specific data item, record, or key</div>
  </div>
</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="30" width="680" height="110" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <rect x="150" y="55" width="280" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="290" y="92" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">payload · user:123</text>
    <rect x="460" y="55" width="300" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="610" y="82" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">version vector</text>
    <text x="610" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">metadata tag travels with the object</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه فرق معماری مهم. ساعت رویداد عمومی همه‌ی رویدادهای داخلی خوشه رو دنبال می‌کنه. تو دیتابیس‌های ⁨production⁩ عملی نیست. ⁨Version Vector⁩ نسخه‌های یه آیتم داده، رکورد، یا کلید مشخص رو دنبال می‌کنه.

بردار همراه خودِ شیء داده سفر می‌کنه. مثلاً کلید ⁨user:123⁩. وقتی نوشتن جدیدی می‌رسه، سیستم مقایسه می‌کنه: آیا نسخه‌ی ورودی، نسخه‌ی ذخیره‌شده رو ⁨supersede⁩ می‌کنه، یا باهاش ⁨conflict⁩ داره؟ همین جابه‌جایی از «همه‌ی رویدادها» به «نسخه‌های یه کلید» هست که ⁨Version Vector⁩ رو تو سیستم‌های ذخیره‌سازی قابل استفاده می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Siblings
---

<div class="sc-kicker">Conflicts</div>

# Handling Concurrent Writes & Siblings

<div class="sc-lead">The vector detects conflicts — it does NOT resolve them.</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0; line-height:1.3">Incoming dominates</div>
    <div class="sc-card-sub mt-2">Overwrite / Replace</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#93a6bd; line-height:1.3">Stored dominates</div>
    <div class="sc-card-sub mt-2">Ignore / Stale write</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca; line-height:1.3">Neither dominates</div>
    <div class="sc-card-sub mt-2">Concurrent Conflict!</div>
  </div>
</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <circle cx="460" cy="30" r="16" fill="#5eead4" />
    <text x="460" y="35" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">V</text>
    <path d="M460 50 L360 100" stroke="#fb7185" stroke-width="2.3" fill="none" />
    <path d="M460 50 L560 100" stroke="#f4c14a" stroke-width="2.3" fill="none" />
    <circle cx="360" cy="115" r="18" fill="#fb7185" />
    <text x="360" y="120" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">S1</text>
    <circle cx="560" cy="115" r="18" fill="#f4c14a" />
    <text x="560" y="120" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">S2</text>
    <text x="460" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">siblings under a common parent</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="40" y="40" width="240" height="80" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="160" y="75" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Dynamo · Riak</text>
    <text x="160" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">preserve as Siblings</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="640" y="40" width="240" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="760" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">App resolves</text>
    <text x="760" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">union · merge carts · user</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی نسخه‌ی ورودی با نسخه‌ی ذخیره‌شده مقایسه می‌شه، سه تا حالت هست. ورودی غالبه: جایگزین کنید. ذخیره‌شده غالبه: نوشتن کهنه رو نادیده بگیرید. هیچ‌کدوم غالب نیست: تعارض هم‌زمان.

سیستم‌هایی مثل ⁨Dynamo⁩ و ⁨Riak⁩ نوشتن‌های هم‌زمان رو به‌عنوان ⁨Sibling⁩ نگه می‌دارن. نکته‌ی طراحی اینه: بردار تعارض رو تشخیص می‌ده، ولی حلش نمی‌کنه. حلش به منطق سطح ⁨application⁩ نیاز داره. اجتماع مجموعه‌ها، ادغام سبد خرید، یا دخالت کاربر. دامنه مشخص می‌کنه چطور دو تا ⁨payload⁩ رو با هم ترکیب کنید.

</div>
-->

---
layout: default
class: sc
section: DVV
---

<div class="sc-kicker">Refinement</div>

# Dotted Version Vectors

<div class="sc-lead">Separate observed causal context from this update’s unique event tag.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#99f6e4">The challenge</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Distinguish multiple concurrent writes from the same baseline</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fde68a">Two parts</div>
    <div style="margin-top:0.7rem; display:flex; flex-direction:column; gap:0.45rem">
      <div class="sc-chip teal" style="white-space:normal">Context — historical causal vector observed</div>
      <div class="sc-chip gold" style="white-space:normal">Dot — unique event id (Pᵢ, counter)</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="25" width="360" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="260" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Context</text>
    <text x="260" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-family="monospace" font-weight="700">[P1:2, P2:1]</text>
  </g>
  <text x="460" y="75" text-anchor="middle" fill="#6d829b" style="font-size:22px" font-weight="800">+</text>
  <g class="sc-in" style="--d:.36s">
    <rect x="500" y="25" width="340" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="670" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Dot</text>
    <text x="670" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-family="monospace" font-weight="700">(P2, 2)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Dotted Version Vector⁩ یه چالش رو حل می‌کنه که تو منبع اومده. تشخیص چند تا نوشتن هم‌زمان که از یه پایه‌ی مشترک اومدن. ساختار دو بخش داره.

⁨Context⁩ همون بردار علّی تاریخیه که نوشتن دیده. ⁨Dot⁩ شناسه‌ی یکتای همین ⁨update⁩ه. جفت ⁨(Pᵢ, counter)⁩. با جدا کردن بافتِ دیده‌شده از برچسب رویداد خاص، دیتابیس‌های توزیع‌شده می‌تونن نسخه‌های خواهر رو جدا نگه دارن، بدون این‌که فهرست‌های بی‌پایان از تاریخ‌های تکراری نگه دارن.

</div>
-->

---
layout: default
class: sc
section: Cost
---

<div class="sc-kicker">Scalability</div>

# The Storage Cost: Vectors Grow with Participants

<div class="sc-lead">Best suited for small replica sets — problematic for massive dynamic client fleets.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card-title sc-in" style="--d:.06s; font-size:1.05rem; color:#93a6bd; margin-bottom:0.5rem">64-bit raw counter overhead</div>
    <div style="display:flex; flex-direction:column; gap:0.4rem">
      <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; display:flex; justify-content:space-between">
        <span>10 nodes</span><span style="font-family:var(--slidev-font-mono); color:#99f6e4; font-weight:800">80 B</span>
      </div>
      <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.85rem; display:flex; justify-content:space-between">
        <span>100 nodes</span><span style="font-family:var(--slidev-font-mono); color:#99f6e4; font-weight:800">800 B</span>
      </div>
      <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.85rem; display:flex; justify-content:space-between; border-color: rgba(244,193,74,0.4)">
        <span>1,000 nodes</span><span style="font-family:var(--slidev-font-mono); color:#fde68a; font-weight:800">8 KB</span>
      </div>
      <div class="sc-card bad sc-in" style="--d:.22s; padding:0.55rem 0.85rem; display:flex; justify-content:space-between">
        <span>10,000 nodes</span><span style="font-family:var(--slidev-font-mono); color:#fecaca; font-weight:800">80 KB</span>
      </div>
    </div>
  </div>
  <div>
    <svg viewBox="0 0 420 260" class="sc-svg sc-in" style="--d:.2s">
      <rect x="60" y="180" width="50" height="40" rx="6" fill="#5eead4" opacity="0.7" />
      <rect x="140" y="150" width="50" height="70" rx="6" fill="#5eead4" opacity="0.85" />
      <rect x="220" y="90" width="50" height="130" rx="6" fill="#f4c14a" />
      <rect x="300" y="20" width="50" height="200" rx="6" fill="#fb7185" />
      <text x="85" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:11px">10</text>
      <text x="165" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:11px">100</text>
      <text x="245" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:11px">1K</text>
      <text x="325" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:11px">10K</text>
      <text x="210" y="15" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">metadata explosion</text>
    </svg>
    <div class="sc-chip gold sc-in mt-1" style="--d:.3s; white-space:normal; line-height:1.35">Real metadata also carries node IDs, serialization, protocol overhead</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هزینه‌ی ذخیره‌سازی با تعداد شرکت‌کننده‌ها رشد می‌کنه. فقط برای شمارنده‌ی خام ۶۴ بیتی: ده ⁨node⁩ حدود هشتاد بایت، صد ⁨node⁩ هشتصد بایت، هزار ⁨node⁩ هشت کیلوبایت، و ده هزار ⁨node⁩ هشتاد کیلوبایت. ⁨metadata⁩ واقعی شناسه‌ی ⁨node⁩، سریال‌سازی، و سربار پروتکل رو هم داره.

به همین دلیل ساعت برداری برای مجموعه‌ی کوچک ⁨replica⁩ عالیه. مثلاً سه، پنج، یا هفت ⁨node⁩ ذخیره‌سازی. ولی وقتی هر کلاینت موبایل یا تب مرورگر یه اسلات تو بردار بگیره، شکست می‌خوره. مقیاس‌پذیری عضویت رو جدی بگیرید.

</div>
-->

---
layout: default
class: sc
section: Hygiene
---

<div class="sc-kicker">Operations</div>

# Managing Identity, Trimming, and Pruning

<div class="sc-lead">Bound size carefully — aggressive drops lose precision.</div>

<div style="display:flex; flex-direction:column; gap:0.55rem; margin-top:0.5rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Stable participant identity</div>
    <div class="sc-card-sub mt-1" style="line-height:1.35">Use replica IDs or append generation numbers</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Trimming trade-off</div>
    <div class="sc-card-sub mt-1" style="line-height:1.35">Dropping old entries bounds size, but may produce false conflicts or miss concurrency</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Safe compaction via lower bound</div>
    <div class="sc-card-sub mt-1" style="line-height:1.35">If all replicas observed a common baseline → history before that point can be pruned</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.3s">
    <line x1="80" y1="50" x2="840" y2="50" stroke="#2a3f5c" stroke-width="3" />
    <rect x="80" y="35" width="220" height="30" rx="6" fill="rgba(148,163,184,0.25)" />
    <text x="190" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px">prunable past</text>
    <line x1="300" y1="25" x2="300" y2="75" stroke="#f4c14a" stroke-width="3" />
    <text x="300" y="18" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">shared lower bound</text>
    <rect x="310" y="35" width="530" height="30" rx="6" fill="rgba(94,234,212,0.15)" />
    <text x="575" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px">active history still compared</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بهداشت عملیاتی سه تا محور داره. هویت پایدار شرکت‌کننده: از شناسه‌ی ⁨replica⁩ استفاده کنید، یا شماره‌ی ⁨generation⁩ برای ⁨crash⁩ و ⁨restart⁩ اضافه کنید تا اسلات‌های قدیمی با اسلات‌های جدید قاطی نشن.

حذف عجولانه‌ی ورودی‌های قدیمی اندازه رو محدود می‌کنه، ولی دقت رو از دست می‌دید. ممکنه تعارض کاذب بسازید یا هم‌زمانی واقعی رو از دست بدید. فشرده‌سازی امن از طریق کران پایین: اگه همه‌ی ⁨replica⁩ها تا یه بردار پایه‌ی مشترک پیش رفتن، تاریخ قبل از اون نقطه قابل هرسه. به شرطی که نسخه‌های قدیمی‌تر دیگه خونده یا مقایسه نشن.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Boundaries</div>

# What Vector Clocks Are NOT

<div class="sc-lead">Know the boundaries so you do not ask the wrong question of the metadata.</div>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fecaca">NOT a Total Order</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Produces a partial order; concurrent events need arbitrary tie-breakers</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fecaca">NOT Wall-Clock Time</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Tells what was observed—not what time of day it happened</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.24s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fecaca">NOT a Merge Function</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Detects V<sub>A</sub> ∥ V<sub>B</sub>, but cannot combine payload A and payload B</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مرزها رو روشن کنیم. ساعت برداری ترتیب کامل نیست. یه ترتیب جزئی می‌سازه. رویدادهای هم‌زمان ترتیب ذاتی ندارن. اگه شناسه‌ی کوچک‌تر ⁨node⁩ رو به‌عنوان ⁨tie-breaker⁩ بذارید، اون یه سیاست دلخواهه، نه اثبات علیت.

ساعت دیواری هم نیست. می‌گه چی مشاهده شده، نه ساعت چند بوده. و تابع ادغام هم نیست. ⁨V_A ∥ V_B⁩ رو تشخیص می‌ده، ولی نمی‌تونه تصمیم بگیره ⁨payload⁩های ⁨A⁩ و ⁨B⁩ چطور ترکیب بشن. این سه تا برداشت غلط رو کنار بذارید تا از ⁨metadata⁩ انتظار اشتباه نداشته باشید.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Pitfalls</div>

# Common Production Pitfalls

<div class="sc-lead">Concurrency is normal — do not treat detection as a bug report.</div>

<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.65rem; margin-top:0.5rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.02rem; color:#fecaca">1 · Comparing sums</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Equal sums ≠ identical history · [3,0,0] vs [0,3,0] are concurrent</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.02rem; color:#fecaca">2 · Treating concurrency as a bug</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Concurrency is normal in distributed environments</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.02rem; color:#fecaca">3 · Dropping client context</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Writing without the base version turns sequential updates into false conflicts</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.26s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.02rem; color:#fecaca">4 · Unbounded growth</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Running without sparse storage or compaction rules</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اشتباه‌های تکراری ⁨production⁩ رو ببینید. اول، مقایسه‌ی جمع‌ها. جمع برابر تاریخ یکسان نیست. ⁨[3,0,0]⁩ و ⁨[0,3,0]⁩ هم‌زمان‌ان. دوم، هم‌زمانی رو باگ ندونید. تو محیط توزیع‌شده طبیعیه.

سوم، خطرناک‌ترین: حذف ⁨context⁩ کلاینت. اگه بدون نسخه‌ی پایه بنویسید، به‌روزرسانی‌های متوالی عادی به تعارض کاذب تبدیل می‌شن و دیتابیس ⁨Sibling⁩های جعلی می‌سازه. چهارم، رشد بی‌کران بدون ⁨Sparse Map⁩ یا قواعد فشرده‌سازی. این چهار تا رو تو بازبینی طراحی چک کنید.

</div>
-->

---
layout: default
class: sc
section: Decide
---

<div class="sc-kicker">Decision Framework</div>

# When to Use Which Clock

<div class="sc-lead">Vector clocks are heavier — choose them when conflict detection is required.</div>

<div style="display:flex; flex-direction:column; gap:0.45rem; margin-top:0.45rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.65rem 0.9rem; display:flex; gap:0.8rem; align-items:center">
    <div style="flex:1.4; color:#eaf0f8; font-size:0.98rem; line-height:1.3">Replicated writes to same key / offline sync</div>
    <div style="color:#6d829b">→</div>
    <div style="flex:1; color:#fde68a; font-weight:700; font-size:0.98rem">Vector Clocks / Version Vectors</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem 0.9rem; display:flex; gap:0.8rem; align-items:center">
    <div style="flex:1.4; color:#eaf0f8; font-size:0.98rem; line-height:1.3">Small deterministic ordering metadata</div>
    <div style="color:#6d829b">→</div>
    <div style="flex:1; color:#99f6e4; font-weight:700; font-size:0.98rem">Lamport + Tie-Breaker</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.65rem 0.9rem; display:flex; gap:0.8rem; align-items:center">
    <div style="flex:1.4; color:#eaf0f8; font-size:0.98rem; line-height:1.3">User logs, SLAs, dashboards</div>
    <div style="color:#6d829b">→</div>
    <div style="flex:1; color:#93a6bd; font-weight:700; font-size:0.98rem">Physical / Wall Clocks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem 0.9rem; display:flex; gap:0.8rem; align-items:center">
    <div style="flex:1.4; color:#eaf0f8; font-size:0.98rem; line-height:1.3">Measuring local request duration</div>
    <div style="color:#6d829b">→</div>
    <div style="flex:1; color:#93a6bd; font-weight:700; font-size:0.98rem">Monotonic Clocks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.65rem 0.9rem; display:flex; gap:0.8rem; align-items:center; border-color: rgba(167,139,250,0.4)">
    <div style="flex:1.4; color:#eaf0f8; font-size:0.98rem; line-height:1.3">Strict transactional commitment</div>
    <div style="color:#6d829b">→</div>
    <div style="flex:1; color:#ddd6fe; font-weight:700; font-size:0.98rem">Consensus / Replicated Log</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چارچوب انتخاب معماری: ساعت برداری همیشه برتر نیست. سنگین‌تره و فقط وقتی انتخابش کنید که تشخیص تعارض هم‌زمان واقعاً لازم باشه. نوشتن‌های تکراری روی یه کلید، یا همگام‌سازی آفلاین.

برای ⁨metadata⁩ فشرده‌ی ترتیب قطعی، ⁨Lamport⁩ به‌علاوه‌ی ⁨tie-breaker⁩ کافیه. برای لاگ کاربر، ⁨SLA⁩، و داشبورد، ساعت فیزیکی. برای اندازه‌گیری مدت درخواست محلی، ساعت یکنواخت. و برای ⁨commit⁩ تراکنشی سخت، ⁨Consensus⁩ یا لاگ تکراری. ابزار رو با سؤال جور کنید، نه برعکس.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# Summary & Takeaways

<div class="sc-lead">Exact answers to causality and concurrency — at the cost of metadata and membership.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#eaf0f8">One counter per participant</div>
    </div>
    <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#eaf0f8">Inc local · attach full vector on send · max + inc on receive</div>
    </div>
    <div class="sc-card good sc-in" style="--d:.14s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#a7f3d0">V<sub>A</sub> &lt; V<sub>B</sub> ⇒ causality · neither ⇒ concurrency</div>
    </div>
    <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.85rem; margin-bottom:0.4rem; border-color: rgba(244,193,74,0.4)">
      <div style="font-size:0.98rem; color:#fde68a">Version vectors detect · applications resolve</div>
    </div>
    <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.85rem; border-color: rgba(167,139,250,0.4)">
      <div style="font-size:0.98rem; color:#ddd6fe">Manage growth: replica vectors · sparse maps · compaction</div>
    </div>
  </div>
  <svg viewBox="0 0 420 280" class="sc-svg sc-in" style="--d:.2s">
    <rect x="40" y="20" width="340" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="210" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3 rules · local / send / receive</text>
    <ScArrow :x1="210" :y1="70" :x2="210" :y2="95" color="#6d829b" :width="2" />
    <rect x="40" y="100" width="340" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="210" y="132" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">compare → / ← / == / ∥</text>
    <ScArrow :x1="210" :y1="150" :x2="210" :y2="175" color="#6d829b" :width="2" />
    <rect x="40" y="180" width="340" height="70" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="210" y="212" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">version vectors · siblings</text>
    <text x="210" y="234" text-anchor="middle" fill="#93a6bd" style="font-size:12px">detect conflict · app merges</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨Vector Clock⁩ برای هر شرکت‌کننده یه شمارنده نگه می‌داره. قواعد این‌ان. رویداد محلی ورودی خودشو زیاد می‌کنه. ارسال کل بردار رو حمل می‌کنه. دریافت ⁨max⁩ می‌گیره و بعد ورودی خودشو زیاد می‌کنه.

اگه ⁨V_A < V_B⁩ علیته. اگه هیچ‌کدوم، هم‌زمانیه. ⁨Version Vector⁩ تعارض رو تشخیص می‌ده ولی ⁨application⁩ باید حل کنه. رشد رو با بردار مبتنی بر ⁨replica⁩، ⁨Sparse Map⁩، و فشرده‌سازی مدیریت کنید. جواب دقیق به علیت و هم‌زمانی، به قیمت اندازه‌ی ⁨metadata⁩ و مدیریت عضویته. مرسی که همراه بودید.

</div>
-->
