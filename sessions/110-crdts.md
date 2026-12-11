---
theme: default
title: Conflict-free Replicated Data Types
info: |
  Conflict-free Replicated Data Types — System Design Fundamentals, Session 110.
  A Persian-narrated educational video covering concurrent writes, why naive merges
  fail, CRDT fundamentals, strong eventual consistency, merge properties,
  G-Counter and PN-Counter, registers, G-Set / 2P-Set / OR-Set, state-based /
  operation-based / delta-state exchange, sequence CRDTs, use cases, metadata and
  business-rule trade-offs, and when to use existing libraries.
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
  ogTitle: Conflict-free Replicated Data Types
  ogDescription: How replicas converge without coordination
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 110</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Distributed Systems</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Conflict-free<br><span style="color:#f4c14a">Replicated Data Types</span></h1>
<div class="mt-4 text-xl muted leading-snug">How replicas converge<br>without coordination</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="130" height="110" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="85" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replica A</text>
    <text x="85" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local write</text>
    <path d="M85 120 L85 140" stroke="#f4c14a" stroke-width="2.2" marker-end="url(#arrGold)" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="165" y="40" width="130" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="78" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Replica B</text>
    <text x="230" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local write</text>
    <path d="M230 120 L230 140" stroke="#f4c14a" stroke-width="2.2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="310" y="40" width="130" height="110" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="375" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Replica C</text>
    <text x="375" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local write</text>
    <path d="M375 120 L375 140" stroke="#f4c14a" stroke-width="2.2" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <line x1="85" y1="155" x2="230" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="155" x2="230" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="375" y1="155" x2="230" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <rect x="110" y="210" width="240" height="70" rx="16" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="230" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Converged state</text>
    <text x="230" y="265" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same result on every replica</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و دهم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Conflict-free Replicated Data Types⁩، همون ⁨CRDT⁩.

سؤال مرکزی اینه. چند ⁨replica⁩ چطور می‌تونن حتی وقتی ارتباط قطعِ، ⁨write⁩ محلی بپذیرن و بعداً بدون از دست دادن ⁨update⁩های هم‌زمان، به یه نتیجه‌ی یکسان برسن؟ تو حدود دوازده تا پانزده دقیقه‌ی بعد از مسئله‌ی نوشتن هم‌زمان شروع می‌کنیم، انواع ⁨CRDT⁩ و مدل‌های همگام‌سازی رو می‌بینیم، و آخرش می‌رسیم به کاربردها و محدودیت‌ها.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# Two Replicas Accept Writes at the Same Time

<div class="sc-lead">A post starts with <b>100 likes</b>. Concurrent likes must not erase each other.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="340" y="8" width="240" height="48" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="38" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Post · 100 likes</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="360" height="100" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="220" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">US region</text>
    <text x="220" y="148" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">like → 101</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="520" y="80" width="360" height="100" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="700" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">EU region</text>
    <text x="700" y="148" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">like → 101</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="205" width="300" height="55" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="270" y="239" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">After sync: 101 ✕</text>
    <rect x="500" y="205" width="300" height="55" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="650" y="239" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Expected: 102</text>
  </g>
</svg>

<div v-click class="sc-chip bad mt-2 sc-in" style="--d:.08s">One update is lost</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید یه اپ تو دو منطقه‌ی ⁨US⁩ و ⁨EU⁩ اجرا می‌شه. برای سرعت، هر منطقه ⁨write⁩ها رو محلی می‌پذیره و بعداً ⁨sync⁩ می‌شه.

پست صد لایک داره. یه کاربر تو آمریکا لایک می‌زنه و شمارنده می‌شه ⁨101⁩. هم‌زمان کاربر دیگه‌ای تو اروپا لایک می‌زنه و اون‌جا هم می‌شه ⁨101⁩. اگه فقط عدد نهایی رو رد و بدل کنن، هر دو طرف ⁨101⁩ می‌بینن. در حالی که باید ⁨102⁩ باشه. هر ⁨replica⁩ به‌صورت محلی درست عمل کرده، ولی یکی از ⁨update⁩ها عملاً از بین رفته. این همون مسئله‌ی اصلی نوشتن هم‌زمانه که ⁨CRDT⁩ها براش ساخته شدن.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# Why the Naive Merge Fails

<div class="sc-lead">A scalar value cannot reveal two independent increments.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">US history</div>
    <div class="sc-mono mt-3" style="font-size:1.15rem; color:#fde68a">100 → 101</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">EU history</div>
    <div class="sc-mono mt-3" style="font-size:1.15rem; color:#fde68a">100 → 101</div>
  </div>
</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="20" width="400" height="110" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="240" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Value-based merge</text>
    <text x="240" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" class="sc-mono">max(101, 101) = 101</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="20" width="400" height="110" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">What really happened</text>
    <text x="680" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Two likes · Correct total: <tspan fill="#fde68a" font-weight="800">102</tspan></text>
  </g>
</svg>

<div class="sc-chip gold mt-2 sc-in" style="--d:.36s; white-space:normal">The history of independent increments is missing</div>

<!--
<div dir="rtl" lang="fa">

مشکل این نیست که یکی از ⁨replica⁩ها اشتباه حساب کرده. مشکل اینه که یه عدد تنها نمی‌گه دو تا افزایش مستقل رخ داده.

اگه فقط مقدارها رو ⁨merge⁩ کنیم، مثلاً با ⁨max(101, 101)⁩، نتیجه ⁨101⁩ می‌شه، در حالی که دو لایک اتفاق افتاده و مجموع درست ⁨102⁩ه. ساختار داده باید اطلاعات کافی نگه داره تا ⁨merge⁩ بتونه تغییرات مستقل رو ترکیب کنه. نه فقط آخرین اسکالر رو نگه داره.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Alternatives</div>

# Traditional Approaches

<div class="sc-lead">Each common solution makes a different trade-off.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th>Approach</th>
      <th>Benefit</th>
      <th>Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#99f6e4">Single leader / consensus</td>
      <td>Consistent order</td>
      <td style="color:#fda4af">Latency; unavailable during disconnection</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Last write wins</td>
      <td>Simple</td>
      <td style="color:#fda4af">Valid updates can be lost</td>
    </tr>
    <tr>
      <td style="color:#c7d2fe">Keep all versions</td>
      <td>No immediate data loss</td>
      <td style="color:#fda4af">Application must resolve conflicts</td>
    </tr>
  </tbody>
</table>

<div class="sc-chip gold mt-4 sc-in" style="--d:.2s; white-space:normal">CRDTs take a different approach</div>

<!--
<div dir="rtl" lang="fa">

سه رویکرد سنتی رایجه. اول: همه‌ی ⁨update⁩ها از یه ⁨leader⁩ یا ⁨consensus⁩ بگذرن تا ترتیب یکسان بمونه. ولی تأخیر زیاد می‌شه و تو قطع ارتباط ممکنه ⁨write⁩ها از دسترس خارج بشن.

دوم: ⁨last write wins⁩ با ⁨timestamp⁩. ساده‌ست، ولی تو مثال لایک‌ها باز هم یکی از افزایش‌ها از بین می‌ره. سوم: نگه داشتن همه‌ی نسخه‌های متعارض و سپردن حل تعارض به ⁨application⁩ یا کاربر. داده فوراً از دست نمی‌ره، ولی پیچیدگی حل تعارض بالا می‌ره.

⁨CRDT⁩ها مسیر دیگه‌ای می‌رن. خود ساختار داده تعریف می‌کنه که تغییرات مستقل چطور ترکیب بشن.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a CRDT?

<div class="sc-lead"><b>CRDT</b> = Conflict-free Replicated Data Type</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="200" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="130" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Replica A</text>
    <text x="130" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px">Local writes</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="360" y="30" width="200" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Replica B</text>
    <text x="460" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px">Local writes</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="230" y1="90" x2="360" y2="90" stroke="#5eead4" stroke-width="2.4" />
    <text x="295" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exchange</text>
    <text x="295" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">state / ops</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="640" y="20" width="250" height="140" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2.2" />
    <text x="765" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Deterministic merge</text>
    <text x="765" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Same final state</text>
    <text x="765" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">on every replica</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="120" y="190" width="680" height="50" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Conflict handling is encoded in the data type</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨CRDT⁩ یعنی ⁨Conflict-free Replicated Data Type⁩. ساختار داده‌ای که به هر ⁨replica⁩ اجازه می‌ده بدون هماهنگی با بقیه، ⁨update⁩ محلی بپذیره. وقتی ⁨replica⁩ها ⁨state⁩ یا عملیات رو رد و بدل می‌کنن، خود ساختار داده می‌دونه چطور تغییرات رو ترکیب کنه تا همه به حالت یکسان برسن.

نکته‌ی کلیدی اینه که حل تعارض یه فرایند جداگانه‌ی دستی نیست. قواعد ترکیب داخل خود نوع داده تعریف شدن. نتیجه‌ی ⁨merge⁩ قطعیه و همه‌ی ⁨replica⁩ها به همون حالت نهایی می‌رسن.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency</div>

# Strong Eventual Consistency

<div class="sc-lead">Same updates → <b>equivalent state</b>, regardless of order or duplicates.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="360" height="150" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="220" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Replica A</text>
    <text x="220" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" class="sc-mono">A → B</text>
    <text x="220" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">order-independent path</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="520" y="20" width="360" height="150" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="700" y="55" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Replica B</text>
    <text x="700" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" class="sc-mono">B → A</text>
    <text x="700" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">+ duplicate delivery ignored</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="220" y="195" width="480" height="45" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="460" y="224" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Same final state · Strong eventual consistency</text>
  </g>
</svg>

<div class="sc-chips mt-2">
  <div class="sc-chip teal sc-in" style="--d:.34s">Order-independent</div>
  <div class="sc-chip gold sc-in" style="--d:.4s">Duplicate-safe</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨CRDT⁩ها تضمینی به نام ⁨strong eventual consistency⁩ می‌دن. تو ⁨eventual consistency⁩ معمولی، اگه ⁨update⁩ها متوقف بشن و ⁨replication⁩ ادامه پیدا کنه، ⁨replica⁩ها بالاخره یکسان می‌شن. ولی نحوه‌ی حل تعارض مشخص نیست.

⁨Strong eventual consistency⁩ یه قدم جلوتر می‌ره. هر دو ⁨replica⁩ای که مجموعه‌ی یکسانی از ⁨update⁩ها رو دریافت و اعمال کرده باشن، به حالت‌های معادل می‌رسن. ترتیب مهم نیست. یکی ممکنه ⁨A⁩ رو قبل از ⁨B⁩ ببینه و اون یکی برعکس. تکرار پیام هم مهم نیست. دریافت دوباره‌ی همون ⁨update⁩ نتیجه‌ی نهایی رو عوض نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Merge
---

<div class="sc-kicker">Merge</div>

# The Three Merge Properties

<div class="sc-lead">State-based CRDT merges rely on three algebraic properties.</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div v-click class="sc-card sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Commutativity</div>
    <div class="sc-mono mt-4" style="font-size:0.95rem; color:#eaf0f8; line-height:1.45">merge(A, B)<br>= merge(B, A)</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.08s; padding:1.1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Associativity</div>
    <div class="sc-mono mt-4" style="font-size:0.88rem; color:#eaf0f8; line-height:1.45">merge(merge(A, B), C)<br>= merge(A, merge(B, C))</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.08s; padding:1.1rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">Idempotency</div>
    <div class="sc-mono mt-4" style="font-size:0.95rem; color:#eaf0f8; line-height:1.45">merge(A, A) = A</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو ⁨state-based CRDT⁩، ⁨replica⁩ها حالت‌شون رو رد و بدل می‌کنن و با یه ⁨merge function⁩ ترکیب می‌کنن. این تابع باید سه ویژگی داشته باشه.

⁨Commutativity⁩ یعنی ترتیب ادغام مهم نیست. ⁨merge(A, B)⁩ همون ⁨merge(B, A)⁩ه. ⁨Associativity⁩ یعنی گروه‌بندی مهم نیست. با سه حالت، هر ترتیبی از ادغام‌های دوتایی به یه نتیجه می‌رسه. ⁨Idempotency⁩ یعنی ادغام یه حالت با خودش تغییری نمی‌ده. دریافت مکرر همون ⁨state⁩ بی‌اثره. اینا دقیقاً با شبکه‌ای جور می‌شن که پیام‌ها رو جابه‌جا، تکرار، یا بی‌ترتیب می‌فرسته.

</div>
-->

---
layout: default
class: sc
section: Merge
---

<div class="sc-kicker">Merge</div>

# Merge Examples: Max and Set Union

<div class="sc-lead">State moves forward. Merge includes both inputs.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Maximum</div>
    <div class="sc-mono mt-3" style="font-size:1.05rem; line-height:1.7; color:#eaf0f8">
      max(3, 5) = 5<br>
      max(5, 3) = 5<br>
      max(5, 5) = 5
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Set union</div>
    <div class="sc-mono mt-3" style="font-size:1rem; line-height:1.55; color:#eaf0f8">
      {A, B} ∪ {B, C}<br>
      = {A, B, C}
    </div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="20" width="160" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Input A</text>
    <text x="280" y="55" fill="#93a6bd" style="font-size:22px">+</text>
    <rect x="320" y="20" width="160" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="400" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Input B</text>
    <text x="520" y="55" fill="#93a6bd" style="font-size:22px">→</text>
    <rect x="560" y="15" width="280" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="700" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Smallest state that includes both</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حداکثر دو عدد و ⁨set union⁩ این ویژگی‌ها رو ملموس می‌کنن. ⁨max(3, 5)⁩ همیشه ⁨5⁩ه، چه از این‌ور چه از اون‌ور. و ⁨max(5, 5)⁩ باز هم ⁨5⁩ه. اجتماع مجموعه‌ها هم هر دو ورودی رو در بر می‌گیره بدون این‌که ترتیب مهم باشه.

تو مدل رسمی، حالت‌های یه ⁨CRDT⁩ یه ⁨join-semilattice⁩ می‌سازن. لازم نیست برید تو ریاضیات. معنی عملی اینه که حالت فقط جلو می‌ره و ⁨merge⁩ کوچک‌ترین حالتی رو برمی‌گردونه که هر دو ورودی رو شامل بشه. برای ⁨max⁩ همون عدد بزرگ‌تر، برای مجموعه‌ها همون اجتماع.

</div>
-->

---
layout: default
class: sc
section: Counters
---

<div class="sc-kicker">Counters</div>

# G-Counter

<div class="sc-lead">Each replica increments only its own slot. Merge takes <b>max</b> per entry.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Initial · US: 100 · EU: 0</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="360" height="95" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="210" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">US replica</text>
    <text x="210" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" class="sc-mono">US: 101, EU: 0</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="530" y="40" width="360" height="95" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="710" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">EU replica</text>
    <text x="710" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" class="sc-mono">US: 100, EU: 1</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="160" width="680" height="85" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="192" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Merge · max(101,100)=101 · max(0,1)=1</text>
    <text x="460" y="222" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Total = 101 + 1 = 102</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨G-Counter⁩ یا ⁨grow-only counter⁩ به‌جای یه عدد، یه ⁨map⁩ با یه جایگاه برای هر ⁨replica⁩ نگه می‌داره. هر ⁨replica⁩ فقط جایگاه خودش رو افزایش می‌ده.

فرض کنید لایک‌ها از ۱۰۰ شروع شدن و همه تو جایگاه ⁨US⁩ ثبت شدن. کاربر آمریکایی لایک می‌زنه: ⁨US: 101, EU: 0⁩. هم‌زمان تو اروپا: ⁨US: 100, EU: 1⁩. موقع ⁨merge⁩، برای هر جایگاه جداگانه ⁨max⁩ می‌گیریم. ⁨US⁩ می‌شه ⁨101⁩ و ⁨EU⁩ می‌شه ⁨1⁩. مجموع ⁨102⁩ه و هر دو لایک حفظ شدن. چون ⁨merge⁩ با ⁨max⁩ه، تکراری و بی‌ترتیب بودن پیام‌ها هم بی‌خطره.

</div>
-->

---
layout: default
class: sc
section: Counters
---

<div class="sc-kicker">Counters</div>

# PN-Counter: Supporting Decrements

<div class="sc-lead">Two G-Counters · <span class="sc-mono" style="color:#fde68a">value = positive total − negative total</span></div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="25" width="380" height="140" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="230" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Positive counter (P)</text>
    <text x="230" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Like → increment P</text>
    <text x="230" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">merge with max per replica</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="25" width="380" height="140" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="690" y="65" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Negative counter (N)</text>
    <text x="690" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Unlike → increment N</text>
    <text x="690" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">merge with max per replica</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="200" y="190" width="520" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="222" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Merge P and N independently with max</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨G-Counter⁩ فقط رشد می‌کنه. پس نمی‌تونه مستقیماً ⁨unlike⁩ رو نشون بده. ⁨PN-Counter⁩ یا ⁨positive-negative counter⁩ این کار رو با دو ⁨G-Counter⁩ حل می‌کنه. یکی برای افزایش‌ها و یکی برای کاهش‌ها.

لایک، جایگاه خودِ ⁨replica⁩ رو تو شمارنده‌ی مثبت بالا می‌بره. آن‌لایک، جایگاه مربوط رو تو شمارنده‌ی منفی بالا می‌بره. مقدار قابل‌مشاهده برابره با مجموع مثبت منهای مجموع منفی. موقع ⁨sync⁩، ⁨P⁩ و ⁨N⁩ جداگانه با همون قاعده‌ی ⁨max⁩ به‌ازای هر ⁨replica⁩ ادغام می‌شن. پس همون تضمین‌های همگرایی حفظ می‌شه و هم افزایش و هم کاهش پشتیبانی می‌شه.

</div>
-->

---
layout: default
class: sc
section: Registers
---

<div class="sc-kicker">Registers</div>

# Registers: One Value, Different Policies

<div class="sc-lead">Registers store one logical value—the conflict policy matters.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">LWW Register</div>
    <div class="sc-card-sub mt-3" style="line-height:1.45">highest timestamp wins</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">fixed tie-breaker</div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3">
      <text x="70" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:12px">t=5 · Alice</text>
      <text x="180" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:12px">t=7 · Bob</text>
      <text x="290" y="30" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">→ Bob</text>
      <line x1="100" y1="40" x2="250" y2="40" stroke="#34d399" stroke-width="2" />
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Multi-Value Register</div>
    <div class="sc-card-sub mt-3" style="line-height:1.45">preserve concurrent values</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">application decides</div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3">
      <rect x="40" y="15" width="120" height="40" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="100" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px">Alice</text>
      <rect x="200" y="15" width="120" height="40" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="260" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px">Bob</text>
    </svg>
  </div>
</div>

<div class="sc-chip bad mt-3 sc-in" style="--d:.24s; white-space:normal">Convergence ≠ no data loss</div>

<!--
<div dir="rtl" lang="fa">

برای مقداری مثل نام نمایشی کاربر، از ⁨register⁩ استفاده می‌کنیم. ⁨LWW Register⁩ یا ⁨last-writer-wins register⁩ مقدار با بالاترین ⁨timestamp⁩ رو نگه می‌داره. اگه زمان‌ها برابر باشن، یه ⁨tie-breaker⁩ ثابت مثل شناسه‌ی ⁨replica⁩ برنده‌ها رو مشخص می‌کنه. همه به یه مقدار می‌رسن، ولی ممکنه ⁨write⁩های هم‌زمان بی‌صدا دور ریخته بشن و اختلاف ساعت‌ها حتی باعث بشه ⁨update⁩ قدیمی‌تر برنده بشه.

⁨Multi-Value Register⁩ به‌جای انتخاب یه برنده، مقدارهای هم‌زمان رو نگه می‌داره و حل تعارض رو به ⁨application⁩ می‌سپاره. همگرایی تضمین می‌شه، ولی معنیش از دست نرفتن داده نیست. سیاست انتخاب مهمه.

</div>
-->

---
layout: default
class: sc
section: Sets
---

<div class="sc-kicker">Sets</div>

# Sets: G-Set and 2P-Set

<div class="sc-lead">Supporting removals adds structure—and lasting constraints.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">G-Set</div>
    <div class="sc-card-sub mt-3" style="line-height:1.45">add only</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">merge = union</div>
    <div class="sc-chip teal mt-4" style="white-space:normal">Cannot remove elements</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">2P-Set</div>
    <div class="sc-card-sub mt-3" style="line-height:1.45">Added · Removed</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">present if in Added and not in Removed</div>
    <div class="sc-chip bad mt-4" style="white-space:normal">Tombstones remain · Cannot re-add after removal</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.24s">
    <rect x="80" y="15" width="200" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Added</text>
    <text x="320" y="50" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="360" y="15" width="200" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="50" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Removed · tombstone</text>
    <text x="600" y="50" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="640" y="15" width="220" height="60" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="750" y="50" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">re-add blocked</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ساده‌ترین مجموعه‌ی ⁨CRDT⁩، ⁨G-Set⁩ یا ⁨grow-only set⁩ه. عنصرها مستقل اضافه می‌شن و ⁨merge⁩ فقط اجتماع می‌گیره. حذف پشتیبانی نمی‌شه.

⁨2P-Set⁩ یا ⁨two-phase set⁩ دو مجموعه‌ی فقط‌افزایشی داره: ⁨Added⁩ و ⁨Removed⁩. عنصر وقتی حاضره که تو ⁨Added⁩ باشه و تو ⁨Removed⁩ نباشه. مجموعه‌ی حذف‌شده مثل ⁨tombstone⁩ عمل می‌کنه و جلوی زنده‌شدن دوباره‌ی داده از ⁨replica⁩های قدیمی رو می‌گیره. ولی محدودیت بزرگش اینه که بعد از حذف، همون عنصر رو دیگه نمی‌شه دوباره اضافه کرد. برای سبد خرید مشکل‌سازه.

</div>
-->

---
layout: default
class: sc
section: Sets
---

<div class="sc-kicker">Sets</div>

# OR-Set: Tags and Add-Wins

<div class="sc-lead">Every addition gets a unique tag. Concurrent add beats unseen remove.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="300" y="8" width="320" height="40" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="34" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">milk [tag A]</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="30" y="70" width="380" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="220" y="105" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Replica 1</text>
    <text x="220" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">remove milk · removes tag A</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="510" y="70" width="380" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="700" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replica 2</text>
    <text x="700" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">add milk · creates tag B</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="160" y="185" width="600" height="60" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="212" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Tag A removed · Tag B remains · milk is present</text>
    <text x="460" y="235" text-anchor="middle" fill="#fde68a" style="font-size:12px">Add-wins semantics</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨OR-Set⁩ یا ⁨observed-remove set⁩ به هر اضافه کردن یه ⁨tag⁩ یکتا می‌ده. حذف فقط ⁨tag⁩هایی رو برمی‌داره که همون ⁨replica⁩ قبلاً دیده.

فرض کنید شیر با ⁨tag A⁩ اضافه شده. ⁨Replica 1⁩ شیر رو حذف می‌کنه و فقط ⁨tag A⁩ رو برمی‌داره. هم‌زمان ⁨Replica 2⁩ دوباره شیر رو با ⁨tag B⁩ اضافه می‌کنه. بعد از ⁨merge⁩، ⁨tag A⁩ حذف شده، ولی ⁨tag B⁩ می‌مونه چون ⁨Replica 1⁩ موقع حذف اون رو ندیده بود. نتیجه: شیر هنوز تو مجموعه‌ست. این ⁨add-wins semantics⁩ه. تو سبد خرید مفیده چون اضافه‌ی یه ⁨replica⁩ با حذف هم‌زمان دیگری به‌اشتباه پاک نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: Exchange
---

<div class="sc-kicker">Exchange</div>

# Three Ways to Exchange CRDT Data

<div class="sc-lead">Same goal: <b>replicas converge</b>. Different payloads and delivery needs.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1rem">
  <thead>
    <tr>
      <th>Model</th>
      <th>What is sent</th>
      <th>Main delivery property</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#99f6e4">State-based</td>
      <td>Full state</td>
      <td>Handles duplicates and reordering</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Operation-based</td>
      <td>Individual operations</td>
      <td>Reliable causal delivery and deduplication</td>
    </tr>
    <tr>
      <td style="color:#c7d2fe">Delta-state</td>
      <td>Recent changes</td>
      <td>Smaller state-based updates</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="20" width="240" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">large state</text>
    <rect x="340" y="30" width="100" height="35" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="390" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">ops</text>
    <rect x="500" y="28" width="140" height="40" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="570" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">deltas</text>
    <text x="760" y="52" text-anchor="middle" fill="#93a6bd" style="font-size:13px">relative size only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه مدل مبادله داریم. تو ⁨state-based CRDT⁩ کل ⁨state⁩ فرستاده می‌شه. به‌طور طبیعی با تکرار و بی‌ترتیبی کنار میاد، ولی با بزرگ شدن داده گرون می‌شه.

تو ⁨operation-based CRDT⁩ عملیات‌های کوچک مثل «یکی اضافه کن» یا «شیر با ⁨tag B⁩ اضافه بشه» فرستاده می‌شن. پیام‌ها معمولاً کوچک‌ترن، ولی لایه‌ی ارتباطی باید ⁨reliable causal delivery⁩ و ⁨deduplication⁩ فراهم کنه تا هر عملیات دقیقاً یک‌بار و بعد از وابستگی‌هاش اعمال بشه.

⁨Delta-state CRDT⁩ تکه‌های کوچک‌تری از تغییرات اخیر رو می‌فرسته. همون قواعد ⁨merge⁩ مبتنی بر ⁨state⁩ رو داره، ولی حجم انتقال کمتره. هدف هر سه مدل یکیه: همگرایی ⁨replica⁩ها.

</div>
-->

---
layout: default
class: sc
section: Text
---

<div class="sc-kicker">Text</div>

# Collaborative Text Editing

<div class="sc-lead">Numeric positions become unstable under concurrent edits.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="10" width="200" height="45" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="40" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800" class="sc-mono">cat</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="80" width="380" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">User A</text>
    <text x="230" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">insert "s" at position 3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="500" y="80" width="380" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="690" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">User B</text>
    <text x="690" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">insert "The" at position 0</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="180" y="195" width="560" height="50" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="460" y="226" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Positions shift · Position 3 no longer identifies the same place</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یکی از کاربردهای جذاب ⁨CRDT⁩ ویرایش مشارکتی متنه. سند کلمه‌ی ⁨cat⁩ رو داره. یه نفر ⁨s⁩ رو تهش اضافه می‌کنه تا ⁨cats⁩ بشه. هم‌زمان نفر دیگه ⁨The⁩ رو اولش درج می‌کنه.

اگه ویرایش‌ها رو با موقعیت عددی بیان کنیم، مشکل پیش میاد. عملیات اول می‌گه «تو موقعیت ⁨3⁩ حرف ⁨s⁩ رو بذار». ولی درج متن تو ابتدا، موقعیت همه‌ی نویسه‌های بعدی رو جابه‌جا می‌کنه. دیگه موقعیت ⁨3⁩ به همون جا اشاره نمی‌کنه. این انگیزه‌ی رفتن به سمت ⁨sequence CRDT⁩هاست.

</div>
-->

---
layout: default
class: sc
section: Text
---

<div class="sc-kicker">Text</div>

# Sequence CRDTs

<div class="sc-lead">Stable identifiers make concurrent text edits mergeable.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Stable, unique identifiers</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Edits reference identifiers—not positions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Deterministic ordering</div>
    <div class="sc-card-sub mt-2" style="line-height:1.4">Consistent merged document</div>
  </div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <rect x="60" y="30" width="90" height="55" rx="12" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="105" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">c</text>
    <text x="105" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">id₁</text>
    <rect x="180" y="30" width="90" height="55" rx="12" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="225" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">a</text>
    <text x="225" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">id₂</text>
    <rect x="300" y="30" width="90" height="55" rx="12" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="345" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">t</text>
    <text x="345" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">id₃</text>
    <rect x="420" y="20" width="100" height="75" rx="12" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
    <text x="470" y="50" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">s</text>
    <text x="470" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">id₄ · after id₃</text>
    <rect x="560" y="20" width="120" height="75" rx="12" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
    <text x="620" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">The</text>
    <text x="620" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before id₁</text>
    <text x="780" y="60" fill="#a7f3d0" style="font-size:13px" font-weight="700">same order</text>
  </g>
</svg>

<div class="sc-chips mt-2">
  <div class="sc-chip teal sc-in" style="--d:.3s">Yjs</div>
  <div class="sc-chip gold sc-in" style="--d:.36s">Automerge</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Sequence CRDT⁩ها به نویسه‌ها یا عنصرهای سند، شناسه‌های پایدار و یکتا می‌دن. ویرایش‌ها به‌جای موقعیت عددی، به این شناسه‌ها ارجاع می‌دن و با قواعد قطعی مرتب می‌شن.

نتیجه اینه که ⁨replica⁩ها بدون نیاز به تبدیل مداوم موقعیت‌ها، تغییرات هم‌زمان رو یکسان ادغام می‌کنن. کتابخونه‌هایی مثل ⁨Yjs⁩ و ⁨Automerge⁩ از همین ایده‌ها برای ویرایش مشارکتی بلادرنگ و اپ‌های آفلاین که بعداً ⁨sync⁩ می‌شن استفاده می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Use Cases</div>

# Where CRDTs Are Used

<div class="sc-lead">Local availability now · deterministic convergence later.</div>

<div class="sc-grid-3 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Multi-region databases</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Local writes near users</div>
    <div class="sc-chip teal mt-4" style="white-space:normal; font-size:0.9rem">Riak · Redis Enterprise Active-Active</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Offline-first applications</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Work without a connection</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:1rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Collaborative editors</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Concurrent changes</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <rect x="100" y="20" width="720" height="60" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:14px">accept locally → synchronize later → converge</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی مشترک همه‌ی این کاربردها یکیه. به‌روزرسانی محلی، ⁨sync⁩ با تأخیر، و همگرایی قطعی.

تو دیتابیس‌های چندمنطقه‌ای، ⁨Riak⁩ انواع داخلی ⁨CRDT⁩ مثل شمارنده، مجموعه و ⁨map⁩ داره. و ⁨Redis Enterprise Active-Active⁩ با ⁨replication⁩ مبتنی بر ⁨CRDT⁩ به چند منطقه اجازه می‌ده مستقل بنویسن. تو اپ‌های ⁨offline-first⁩ کاربر روی گوشی یا لپ‌تاپ بدون اینترنت کار می‌کنه و بعد از اتصال، تغییرات ادغام می‌شن. ویرایشگرهای مشارکتی هم چند نفر رو هم‌زمان روی یه سند نگه می‌دارن بدون از دست دادن تغییرات.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# Trade-off: Metadata and Tombstones

<div class="sc-lead">CRDTs do not remove replication cost—they move it into structure.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">What users see</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4; font-size:1.2rem; color:#eaf0f8">likes = 102</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">What the CRDT stores</div>
    <ul class="sc-list cons mt-3">
      <li class="item" style="font-size:0.95rem">G-Counter: one slot per replica</li>
      <li class="item" style="font-size:0.95rem">OR-Set: unique addition tags</li>
      <li class="item" style="font-size:0.95rem">Sequence CRDT: element identifiers</li>
      <li class="item" style="font-size:0.95rem">Deleted elements may need tombstones</li>
    </ul>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.22s; white-space:normal">Metadata can exceed the user-visible data</div>

<!--
<div dir="rtl" lang="fa">

⁨CRDT⁩ها هزینه‌ی ⁨replication⁩ رو حذف نمی‌کنن. اون رو به طراحی نوع داده و ⁨metadata⁩ منتقل می‌کنن. مقدار منطقی ممکنه کوچک باشه، ولی ساختار داخلی می‌تونه خیلی بزرگ‌تر باشه.

⁨G-Counter⁩ برای هر ⁨replica⁩ یه جایگاه داره. ⁨OR-Set⁩ برای هر اضافه کردن ⁨tag⁩ یکتا نگه می‌داره. ⁨Sequence CRDT⁩ شناسه و ⁨metadata⁩ عنصرهای سند رو ذخیره می‌کنه. بعضی ⁨CRDT⁩ها اطلاعات عنصرهای حذف‌شده رو هم نگه می‌دارن تا ⁨replica⁩های قدیمی اونا رو برنگردونن. پاک کردن امن ⁨tombstone⁩ها سخته، چون معمولاً باید بدونیم همه‌ی ⁨replica⁩های مرتبط حذف رو دیدن. و این خودش ممکنه هماهنگی بخواد.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# Convergence Does Not Enforce Business Rules

<div class="sc-lead">A CRDT can converge correctly while producing an unacceptable business result.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="24" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Initial balance: $100</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="45" width="380" height="95" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replica 1</text>
    <text x="230" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">withdraw $80 → $20</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="500" y="45" width="380" height="95" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="690" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Replica 2</text>
    <text x="690" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">withdraw $80 → $20</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="200" y="165" width="520" height="70" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="460" y="195" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">After merge: −$60</text>
    <text x="460" y="220" text-anchor="middle" fill="#fda4af" style="font-size:13px">Converged ≠ valid business state</text>
  </g>
</svg>

<div class="sc-chip gold mt-2 sc-in" style="--d:.34s; white-space:normal">Need coordination or per-replica limits</div>

<!--
<div dir="rtl" lang="fa">

همگرایی تضمین نمی‌کنه که هر قاعده‌ی کسب‌وکار برقرار بمونه. حساب بانکی ۱۰۰ دلار داره. دو ⁨replica⁩ قطع‌شده، هرکدوم بر اساس موجودی محلی، برداشت ۸۰ دلاری رو تأیید می‌کنن و محلی به ۲۰ دلار می‌رسن.

بعد از ⁨merge⁩ هر دو برداشت حفظ می‌شن و موجودی می‌شه منفی شصت دلار. یه شمارنده‌ی پایه‌ی ⁨CRDT⁩ این ⁨update⁩ها رو درست ادغام می‌کنه، ولی نمی‌تونه جلوی منفی شدن موجودی رو بگیره. برای اعمال اون قاعده به سازوکارهای اضافه نیاز داریم. مثل هماهنگی، یا سقف برداشت برای هر ⁨replica⁩. همگرایی قوی به‌تنهایی قیود سراسری رو تضمین نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Policy
---

<div class="sc-kicker">Policy</div>

# Choosing the Right Conflict Policy

<div class="sc-lead">Convergence is necessary—but not sufficient.</div>

<div class="sc-grid-3 mt-3" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Last-writer-wins</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">One value kept</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Multi-value</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Conflicts preserved</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:1rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#a7f3d0">Add-wins</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">New adds survive</div>
  </div>
</div>

<div class="sc-card sc-in mt-4" style="--d:.28s; padding:1rem 1.2rem; border-color: rgba(244,193,74,0.45)">
  <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Which result matches the product's semantics?</div>
  <div class="sc-card-sub mt-2" style="font-size:1.05rem">Choose behavior for the application · Expected result matters</div>
</div>

<!--
<div dir="rtl" lang="fa">

سیاست‌هایی مثل ⁨last-writer-wins⁩ و ⁨add-wins⁩ قطعی‌ان، ولی در واقع تصمیم محصول رو کد می‌کنن. همگرایی لازمه، ولی کافی نیست.

باید رفتاری رو انتخاب کنید که کاربر و محصول واقعاً انتظار دارن. این انتخاب جدا از تضمین فنی همگرایی ⁨replica⁩هاست. برای هر نوع داده بپرسید: اگه دو ⁨update⁩ هم‌زمان رخ بده، کدوم نتیجه درسته؟

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When to Use CRDTs

<div class="sc-lead">Prioritize availability, low latency, and offline support—or strict global constraints.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#a7f3d0">Good fit</div>
    <ul class="sc-list pros mt-3">
      <li class="item" style="font-size:1.05rem">Multi-region writes</li>
      <li class="item" style="font-size:1.05rem">Offline-first workflows</li>
      <li class="item" style="font-size:1.05rem">Collaborative editing</li>
      <li class="item" style="font-size:1.05rem">Temporary disconnection is acceptable</li>
    </ul>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#fecaca">Poor fit</div>
    <ul class="sc-list cons mt-3">
      <li class="item" style="font-size:1.05rem">Strict global constraints</li>
      <li class="item" style="font-size:1.05rem">Balance must never go negative</li>
      <li class="item" style="font-size:1.05rem">Username must be globally unique</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨CRDT⁩ها وقتی مفیدن که ⁨availability⁩، تأخیر کم، و پشتیبانی آفلاین مهم‌تر از یکسان بودن فوری همه‌ی ⁨replica⁩ها باشه. نوشتن چندمنطقه‌ای نزدیک کاربر، کار آفلاین و ⁨sync⁩ بعدی، و ویرایش مشارکتی هم‌زمان.

ولی وقتی هر ⁨update⁩ باید فوراً قیود سراسری سخت رو رعایت کنه، مثل موجودی که هیچ‌وقت منفی نشه یا نام کاربری که باید یکتا باشه، ⁨CRDT⁩ انتخاب مناسبی نیست. تو اون موارد به هماهنگی قوی‌تری نیاز دارید.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Practice</div>

# Practical Recommendation

<div class="sc-lead">Prefer an existing CRDT library or database feature.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="280" y="10" width="360" height="50" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Need CRDT behavior?</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="460" y1="60" x2="460" y2="90" stroke="#2a3f5c" stroke-width="2" />
    <rect x="220" y="90" width="480" height="50" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Existing library or database feature?</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <line x1="460" y1="140" x2="460" y2="170" stroke="#2a3f5c" stroke-width="2" />
    <rect x="180" y="170" width="560" height="55" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Use and understand its semantics</text>
  </g>
</svg>

<div class="sc-chips mt-3">
  <div class="sc-chip sc-in" style="--d:.3s">Metadata</div>
  <div class="sc-chip sc-in" style="--d:.34s">Tombstones</div>
  <div class="sc-chip sc-in" style="--d:.38s">Synchronization</div>
  <div class="sc-chip gold sc-in" style="--d:.42s">Conflict semantics</div>
</div>

<!--
<div dir="rtl" lang="fa">

توصیه‌ی عملی منبع روشنه. معمولاً بهتره از یه کتابخونه یا قابلیت دیتابیس موجود برای ⁨CRDT⁩ استفاده کنید تا این‌که از صفر بسازید.

ایده‌های پایه نسبتاً ساده‌ان، ولی مدیریت درست ⁨metadata⁩، ⁨tombstone⁩ها، ⁨sync⁩، و معنای تعارض تو عمل خیلی پیچیده‌تره. ساختن از صفر فریبنده به نظر می‌رسه. درک دقیق معناشناسی راه‌حل موجود معمولاً مسیر امن‌تریه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>

# Summary

<div class="sc-lead">Local writes · deterministic merge · strong eventual consistency.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="25" width="180" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Local update</text>
    <text x="215" y="58" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="245" y="25" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="325" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Exchange</text>
    <text x="430" y="58" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="460" y="25" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="540" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Merge</text>
    <text x="645" y="58" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="675" y="25" width="220" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="785" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Converged state</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.16s">Counters, registers, sets, sequences</div>
  <div class="sc-chip gold sc-in" style="--d:.22s">Availability and low latency</div>
  <div class="sc-chip bad sc-in" style="--d:.28s; white-space:normal">Metadata and business-rule trade-offs</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی مدل ذهنی. ⁨CRDT⁩ها به ⁨replica⁩ها اجازه می‌دن مستقل بنویسن، تغییرات رو قطعی ادغام کنن، و به ⁨strong eventual consistency⁩ برسن. ⁨merge⁩ مبتنی بر ⁨state⁩ به ⁨commutativity⁩، ⁨associativity⁩ و ⁨idempotency⁩ تکیه داره.

انواع رایج، شمارنده‌ها، ⁨register⁩ها، مجموعه‌ها و دنباله‌ها، هرکدوم شکل داده‌ی متفاوتی رو پوشش می‌دن. مزیت اصلی، نوشتن محلی بدون هماهنگی تو هر ⁨write⁩ه که ⁨availability⁩ رو بالا و تأخیر رو کم می‌کنه. ولی ⁨metadata⁩، ⁨tombstone⁩، ⁨sync⁩ و محدودیت قواعد کسب‌وکار هزینه‌ی این انتخاب‌ان.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing</div>

# Design Question

<div class="sc-lead" style="font-size:1.45rem; color:#fde68a; font-weight:700">Which parts of your system can safely converge later?</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="400" height="180" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Can merge later</text>
    <text x="240" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">local writes acceptable</text>
    <text x="240" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">delayed convergence OK</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="400" height="180" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="680" y="70" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">Must coordinate now</text>
    <text x="680" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">strict global invariants</text>
    <text x="680" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Which invariants require coordination?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آخرش این سؤال طراحی رو برای سیستم خودتون بپرسید. کدوم بخش‌ها می‌تونن بعداً با خیال راحت همگرا بشن، و کدوم قیود کسب‌وکار همین الآن به هماهنگی سراسری نیاز دارن؟

انتخاب ⁨CRDT⁩ فقط یه تکنیک ⁨replication⁩ نیست. یه تصمیم مدل‌سازیه. جایی که ⁨update⁩ محلی و همگرایی تأخیری پذیرفتنیه، ⁨CRDT⁩ ابزار قوی‌ایه. جایی که قاعده باید فوراً و سراسری برقرار باشه، به هماهنگی نیاز دارید. با این تفکیک، می‌تونید از ⁨CRDT⁩ درست و جای درست استفاده کنید.

</div>
-->
