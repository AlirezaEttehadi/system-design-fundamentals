---
theme: default
title: Event Sourcing
info: |
  Event Sourcing — System Design Fundamentals, Session 85.
  A Persian-narrated educational video covering mutable current-state flaws,
  the ledger metaphor, apply/rehydration, streams and event stores, optimistic
  concurrency control, command pipelines, compensating events, snapshots,
  projections and CQRS synergy, projection lag, time-travel replay, schema
  upcasting, GDPR and crypto-shredding, Event Sourcing vs EDA, operational
  complexity, and pragmatic adoption boundaries.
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
  ogTitle: Event Sourcing
  ogDescription: History as the Primary Source of Truth — deriving current state from an append-only sequence of events
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 85</div>
<h1 style="font-size: 2.6rem; line-height: 1.05">Event<br><span style="color:#99f6e4">Sourcing</span></h1>
<div class="mt-3 text-base muted leading-snug">History as the Primary Source of Truth</div>
<div class="mt-4 text-lg" style="color:#d5e0ee; line-height:1.35">Deriving Current State from an<br>Append-Only Sequence of Events</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Immutable Ledger</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Rehydration</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Projections</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="30" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">EVENT STREAM</text>
    <rect x="24" y="42" width="210" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="129" y="68" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">AccountOpened</text>
    <rect x="24" y="96" width="210" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="129" y="122" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">MoneyDeposited</text>
    <rect x="24" y="150" width="210" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="129" y="176" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">MoneyWithdrawn</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="250" :y1="130" :x2="310" :y2="130" color="#a5b4fc" :width="2.2" />
    <text x="280" y="116" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">apply</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="320" y="90" width="120" height="90" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="380" y="128" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Balance</text>
    <text x="380" y="154" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">$70</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <text x="230" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Source of truth = ordered immutable events</text>
    <text x="230" y="272" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Current state = derived calculation</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هشتادوپنجم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Event Sourcing⁩ است: تاریخچه را به‌عنوان منبع اصلی حقیقت نگه می‌داریم و وضعیت فعلی را از یک دنباله‌ی فقط‌افزودنی از رویدادها محاسبه می‌کنیم.

در بیشتر نرم‌افزارهای روزمره فقط آخرین اسنپ‌شات وضعیت را در یک ردیف دیتابیس ذخیره می‌کنیم. ولی در دامنه‌های باارزش، فقط دانستن «الان موجودی چقدر است» کافی نیست—باید بدانیم چرا و چطور به این نقطه رسیده‌ایم.

در حدود چهارده دقیقه می‌بینیم ⁨Event Sourcing⁩ چیست، چطور مدل دفتر حسابداری به نرم‌افزار ترجمه می‌شود، ⁨rehydration⁩ و ⁨snapshot⁩ چطور کار می‌کنند، همزمانی و تکامل اسکیما را چطور مدیریت می‌کنیم، چالش حریم خصوصی و ⁨GDPR⁩ چیست، و کی واقعاً ارزش پیچیدگی عملیاتی‌اش را دارد.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Mutable State</div>

# The Default Approach: In-Place Updates

<div class="sc-lead">Banking account balance · history destroyed on every write</div>

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div>
    <div class="sc-card" style="padding:0.75rem 0.9rem; border-color:rgba(251,113,133,0.4)">
      <div class="sc-chip bad" style="font-size:0.58rem">In-Place Update</div>
      <div class="mt-3 sc-mono" style="font-size:0.82rem; color:#fecaca; line-height:1.45">UPDATE accounts<br>SET balance = $40<br>WHERE id = 123;</div>
    </div>
    <svg viewBox="0 0 420 120" class="sc-svg mt-2">
      <g class="sc-in" style="--d:.1s">
        <rect x="10" y="20" width="100" height="70" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
        <text x="60" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">$140</text>
        <text x="60" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">v1</text>
      </g>
      <g class="sc-in" style="--d:.2s">
        <ScArrow :x1="120" :y1="55" :x2="155" :y2="55" color="#fb7185" :width="2" />
        <rect x="165" y="20" width="100" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
        <text x="215" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">$40</text>
        <text x="215" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">overwrite</text>
      </g>
      <g class="sc-in" style="--d:.3s">
        <text x="320" y="48" fill="#fda4af" style="font-size:12px" font-weight="700">Context</text>
        <text x="320" y="68" fill="#fda4af" style="font-size:12px" font-weight="700">gone forever</text>
      </g>
    </svg>
  </div>
  <div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(244,193,74,0.4)">
      <div class="sc-chip gold" style="font-size:0.58rem">The Dilemma</div>
      <div class="mt-2" style="font-size:0.88rem; color:#fde68a; font-weight:700; line-height:1.35">“Why is my balance $40 instead of $140?”</div>
      <div class="sc-card-sub mt-2" style="font-size:0.78rem">Unexpected withdrawal? Duplicate fee? Software bug?</div>
    </div>
    <div class="sc-card bad mt-2" style="padding:0.7rem 0.9rem">
      <div class="sc-chip bad" style="font-size:0.58rem">Audit Log Trap</div>
      <div class="mt-2" style="font-size:0.82rem; color:#fecaca; line-height:1.35">A separate audit table creates two sources of truth that can silently drift and disagree.</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ایراد بنیادی به‌روزرسانی‌های مبتنی بر وضعیت را باز کنیم. وقتی موجودی حساب را با یک ⁨UPDATE⁩ ساده بازنویسی می‌کنید، همه‌ی بافت تاریخی از بین می‌رود. اگر مشتری گزارش بدهد صد دلار کم شده، دیتابیس نمی‌تواند توضیح دهد موجودی چهل دلار چطور به‌دست آمده—برداشت غیرمنتظره؟ کارمزد تکراری؟ باگ نرم‌افزار؟

افزودن جدول ⁨Audit Log⁩ جداگانه هم تله است: دو منبع حقیقت می‌سازید که ممکن است بی‌صدا از هم دور شوند. اگر باگ ردیف حساب را آپدیت کند ولی رکورد ممیزی را ننویسد، حالا دو نسخه‌ی متناقض از واقعیت دارید. در اسلاید بعد می‌بینیم دفتر حسابداری چطور همین مسئله را قرن‌ها حل کرده.

</div>
-->

---
layout: default
class: sc
section: Ledger
---

<div class="sc-kicker">Concept · Ledger Metaphor</div>

# The Ledger Metaphor: Append-Only History

<div class="sc-lead">Every state change is captured as an immutable domain event and stored in order.</div>

<table class="sc-table mt-1" style="font-size:0.8rem">
<thead>
<tr>
<th style="width:22%">Aspect</th>
<th class="out" style="width:39%">State-Based Storage</th>
<th class="up" style="width:39%">Event Sourcing</th>
</tr>
</thead>
<tbody>
<tr>
<td>Source of truth</td>
<td class="out">Current state</td>
<td class="up">Event stream</td>
</tr>
<tr>
<td>Write</td>
<td class="out"><code>UPDATE</code> / replace row</td>
<td class="up"><code>APPEND</code> immutable event</td>
</tr>
<tr>
<td>Audit</td>
<td class="out">Separate &amp; drift-prone</td>
<td class="up">Built into the foundation</td>
</tr>
</tbody>
</table>

<div class="mt-3 sc-card" style="padding:0.7rem 1rem; text-align:center; border-color:rgba(94,234,212,0.4)">
  <span style="color:#99f6e4; font-weight:800">Golden Rule of Naming:</span>
  <span style="color:#eaf0f8"> Past-tense business facts — </span>
  <code>MoneyWithdrawn</code>
  <span class="muted">, not vague </span>
  <code>AccountUpdated</code>
</div>

<!--
<div dir="rtl" lang="fa">

استعاره‌ی دفتر حسابداری را جدی بگیریم. حسابدارها وقتی پول جابه‌جا می‌شود مدخل را با لاک سفید پاک نمی‌کنند؛ یک تراکنش جدید اضافه می‌کنند. ⁨Event Sourcing⁩ دقیقاً همین قاعده را به معماری نرم‌افزار می‌آورد.

تاریخچه‌ی رویدادها خودِ منبع اصلی حقیقت است، و وضعیت فعلی فقط یک محاسبه‌ی مشتق‌شده است. در جدول می‌بینید تفاوت را: به‌جای ⁨UPDATE⁩، فقط ⁨APPEND⁩ داریم؛ ممیزی دیگر ضمیمه‌ی شکننده نیست—در پی بناست.

و قانون طلایی نام‌گذاری: رویدادها باید حقایق کسب‌وکار در زمان گذشته باشند—مثل ⁨MoneyWithdrawn⁩—نه نام‌های مبهم ⁨CRUD⁩ مثل ⁨AccountUpdated⁩. حالا ببینیم وضعیت چطور از این تاریخچه محاسبه می‌شود.

</div>
-->

---
layout: default
class: sc
section: Apply
---

<div class="sc-kicker">Mechanic · Rehydration</div>

# Rehydrating State: The Replay Loop

<div class="sc-lead">Stream <code>account-123</code> · <code>apply(currentState, event) => newState</code></div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="200" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="120" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Initial</text>
    <text x="120" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Balance $0</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="230" :y1="55" :x2="270" :y2="55" color="#f4c14a" :width="2" />
    <rect x="280" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="380" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">1 · AccountOpened</text>
    <text x="380" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">→ $0</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="490" :y1="55" :x2="530" :y2="55" color="#5eead4" :width="2" />
    <rect x="540" y="20" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="640" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">2 · MoneyDeposited $100</text>
    <text x="640" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">→ $100</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="150" y="120" width="220" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="260" y="148" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">3 · MoneyWithdrawn $30</text>
    <text x="260" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">→ $70</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="380" :y1="155" :x2="420" :y2="155" color="#34d399" :width="2" />
    <rect x="430" y="120" width="240" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="550" y="148" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">4 · MoneyDeposited $50</text>
    <text x="550" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Current → $120</text>
  </g>
</svg>

<div class="mt-2 sc-card" style="padding:0.55rem 0.9rem; text-align:center; border-color:rgba(251,113,133,0.35)">
  <span style="color:#fecaca; font-weight:800">Critical Invariant:</span>
  <span style="color:#eaf0f8"> Apply logic must be strictly deterministic</span>
  <span class="muted"> — no clocks, no random numbers, no external API calls</span>
</div>

<!--
<div dir="rtl" lang="fa">

فرآیند محاسبه را قدم‌به‌قدم ببینیم؛ معمولاً به آن ⁨rehydration⁩ می‌گویند. از وضعیت اولیه‌ی صفر دلار شروع می‌کنیم و هر رویداد را به‌ترتیب از تابع ⁨apply⁩ عبور می‌دهیم: ⁨AccountOpened⁩، بعد ⁨MoneyDeposited⁩ صد دلار، بعد ⁨MoneyWithdrawn⁩ سی دلار، و در نهایت واریز پنجاه دلار—موجودی فعلی صدوبیست دلار.

دو قاعده‌ی معماری حیاتی هست. اول: ⁨apply⁩ هرگز قوانین کسب‌وکار را اعتبارسنجی نمی‌کند و استثنا پرتاب نمی‌کند، چون رویدادها چیزهایی‌اند که قبلاً اتفاق افتاده‌اند. دوم: ⁨apply⁩ باید کاملاً قطعی باشد—استفاده از ⁨Date.now()⁩، یو‌یو‌آی‌دی تصادفی، یا فراخوانی شبکه‌ی خارجی داخل ⁨apply⁩، توانایی بازپخش مطمئن تاریخچه را نابود می‌کند. حالا ببینیم این رویدادها در فروشگاه رویداد چطور سازمان‌دهی می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Event Store
---

<div class="sc-kicker">Storage · Streams &amp; Metadata</div>

# Anatomy of an Event &amp; Event Streams

<div class="sc-lead">Events partitioned by aggregate stream · order guaranteed per stream</div>

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.7rem 0.85rem">
    <div class="sc-chip gold" style="font-size:0.58rem">Event Envelope</div>
    <div class="mt-2 sc-mono" style="font-size:0.72rem; line-height:1.55; color:#bae6fd">
      eventId: UUID<br>
      streamId + streamVersion<br>
      eventType + eventSchemaVersion<br>
      metadata: ts, correlationId, userId
    </div>
  </div>
  <div>
    <svg viewBox="0 0 420 160" class="sc-svg">
      <g class="sc-in" style="--d:.1s">
        <text x="10" y="22" fill="#fde68a" style="font-size:12px" font-weight="700">account-123 · v4</text>
        <rect x="10" y="32" width="70" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
        <text x="45" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px">v1</text>
        <rect x="90" y="32" width="70" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
        <text x="125" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:11px">v2</text>
        <rect x="170" y="32" width="70" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
        <text x="205" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:11px">v3</text>
        <rect x="250" y="32" width="70" height="36" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
        <text x="285" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">v4</text>
      </g>
      <g class="sc-in" style="--d:.22s">
        <text x="10" y="100" fill="#c7d2fe" style="font-size:12px" font-weight="700">account-456 · v2</text>
        <rect x="10" y="110" width="70" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
        <text x="45" y="133" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">v1</text>
        <rect x="90" y="110" width="70" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
        <text x="125" y="133" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">v2</text>
      </g>
    </svg>
  </div>
</div>

<div class="mt-2 sc-card" style="padding:0.55rem 0.9rem; text-align:center">
  <span class="muted" style="font-size:0.85rem">Storage:</span>
  <span style="color:#fde68a; font-weight:700; font-size:0.85rem"> KurrentDB / EventStoreDB</span>
  <span class="muted"> · </span>
  <span style="color:#99f6e4; font-weight:700; font-size:0.85rem">Postgres + JSONB + unique constraint</span>
  <span class="muted"> · </span>
  <span style="color:#bae6fd; font-weight:700; font-size:0.85rem">DynamoDB</span>
</div>

<!--
<div dir="rtl" lang="fa">

رویدادها از نظر فیزیکی چطور سازمان‌دهی می‌شوند؟ به «استریم»ها تقسیم می‌شوند؛ هر استریم یک ⁨Aggregate⁩ کسب‌وکار را نشان می‌دهد—مثل یک حساب بانکی. ترتیب فقط داخل همان استریم باید تضمین شود، نه لزوماً در کل دیتابیس.

پاکت رویداد فیلدهای کلیدی دارد: ⁨eventId⁩ برای ردیابی و حذف تکرار امن، ⁨streamId⁩ و ⁨streamVersion⁩ برای هویت و ترتیب یکنواخت، ⁨eventType⁩ و ⁨eventSchemaVersion⁩ برای نام کسب‌وکار و نسخه‌ی اسکیما، و ⁨metadata⁩ تشخیصی مثل ⁨correlationId⁩.

ابزارهای تخصصی مثل ⁨KurrentDB⁩ یا همان ⁨EventStoreDB⁩ وجود دارند، ولی جدول معمولی ⁨PostgreSQL⁩ با محدودیت یکتا روی ⁨(stream_id, stream_version)⁩ هم فوق‌العاده خوب کار می‌کند. حالا به همزمانی نوشتن‌ها می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: OCC
---

<div class="sc-kicker">Concurrency · Optimistic Versioning</div>

# Optimistic Concurrency Control (OCC)

<div class="sc-lead">Two withdrawals race on <code>account-123</code> at <b>Version 4</b> · balance $120</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="340" y="10" width="240" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Event Store · account-123</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="160" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="120" y="114" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Request A</text>
    <text x="120" y="134" text-anchor="middle" fill="#93a6bd" style="font-size:11px">expects v4</text>
    <rect x="720" y="90" width="160" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="800" y="114" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Request B</text>
    <text x="800" y="134" text-anchor="middle" fill="#93a6bd" style="font-size:11px">expects v4</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="210" :y1="110" :x2="330" :y2="50" color="#34d399" :width="2.2" flow label="append OK → v5" :ly="-10" :labelSize="11" />
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="710" :y1="110" :x2="590" :y2="50" color="#fb7185" :width="2.2" label="reject · now v5" :ly="-10" :labelSize="11" />
    <rect x="260" y="165" width="400" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">B reloads v5 · re-checks rules · retries if valid</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Event Sourcing⁩ بدون قفل ردیف دیتابیس، نوشتن همزمان را چطور مدیریت می‌کند؟ با نسخه‌ی استریم و ⁨Optimistic Concurrency Control⁩.

هر دو درخواست موجودی را در نسخه‌ی چهار می‌خوانند و هر دو تأیید می‌کنند موجودی کافی است. هر کدام زودتر بنویسد، نسخه را به پنج می‌رساند. درخواست دوم هنوز انتظار نسخه‌ی چهار را دارد، ولی محدودیت یکتای نسخه فوراً ردش می‌کند. باید استریم را دوباره بارگذاری کند، قوانین کسب‌وکار را روی موجودی جدید ارزیابی کند، و فقط اگر هنوز موجودی کافی بود دوباره تلاش کند. در اسلاید بعد کل پایپ‌لاین فرمان را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Commands
---

<div class="sc-kicker">Pipeline · Intent vs Fact</div>

# The Command Pipeline: Decision vs. Fact

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.75rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.58rem">1 · Rebuild State</div>
    <div class="mt-2" style="font-size:0.82rem; color:#fde68a; font-weight:700; line-height:1.35">Load stream / snapshot → replay → balance $120</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.58rem">2 · Enforce Invariants</div>
    <div class="mt-2" style="font-size:0.82rem; color:#99f6e4; font-weight:700; line-height:1.35">Active account? Balance ≥ $60?</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; border-color:rgba(52,211,153,0.4)">
    <div class="sc-chip good" style="font-size:0.58rem">3 · Append Event</div>
    <div class="mt-2" style="font-size:0.82rem; color:#a7f3d0; font-weight:700; line-height:1.35">Append <code>MoneyWithdrawn($60)</code> with expected version — or reject</div>
  </div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-chip bad" style="font-size:0.58rem">Command · WithdrawMoney</div>
    <div class="mt-2 sc-list" style="font-size:0.8rem">
      <div class="item">Intent — can fail or be rejected</div>
      <div class="item">Transient — never stored as truth</div>
    </div>
  </div>
  <div class="sc-card good" style="padding:0.7rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.58rem">Event · MoneyWithdrawn</div>
    <div class="mt-2 sc-list pros" style="font-size:0.8rem">
      <div class="item">Historical fact — cannot be undone</div>
      <div class="item">Immutable append to the stream</div>
    </div>
  </div>
</div>

<div class="mt-2 sc-card" style="padding:0.5rem 0.9rem; text-align:center">
  <span style="color:#bae6fd; font-weight:700">Safety:</span>
  <span class="muted"> Idempotency keys prevent duplicate events on client timeouts</span>
</div>

<!--
<div dir="rtl" lang="fa">

تفاوت فرمان و رویداد را شفاف کنیم. ⁨Command⁩ مثل ⁨WithdrawMoney⁩ یک قصد یا تلاش است—ممکن است رد شود، اعتبارسنجی‌اش شکست بخورد، و هرگز به‌عنوان حقیقت ذخیره نمی‌شود. ⁨Event⁩ مثل ⁨MoneyWithdrawn⁩ یک واقعیت تاریخی است که قبلاً رخ داده و تغییرناپذیر است.

پایپ‌لاین کامل: اول وضعیت را با ⁨rehydration⁩ یا ⁨snapshot⁩ بازسازی می‌کنیم، بعد اینورینت‌های دامنه را چک می‌کنیم—حساب فعال است؟ موجودی کافی است؟—و اگر تأیید شد رویداد را با نسخه‌ی موردانتظار می‌نویسیم. برای ایمنی، ⁨idempotency key⁩ جلوی رویداد تکراری در تایم‌اوت کلاینت را می‌گیرد. سؤال بعدی: اگر اشتباه رخ داد، تاریخچه را چطور اصلاح می‌کنیم؟

</div>
-->

---
layout: default
class: sc
section: Compensate
---

<div class="sc-kicker">Corrections · Compensating Events</div>

# Correcting Errors Without Rewriting History

<div class="sc-lead rose">Never edit, delete, or overwrite past events.</div>

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div class="sc-card bad" style="padding:0.75rem 0.9rem">
    <div class="sc-chip bad" style="font-size:0.58rem">❌ Bad</div>
    <div class="mt-2" style="font-size:0.88rem; color:#fecaca; font-weight:700; line-height:1.35">Delete the second charge from the stream</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Rewrites history · destroys the audit trail</div>
  </div>
  <div class="sc-card good" style="padding:0.75rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.58rem">✅ Event Sourcing</div>
    <div class="mt-2" style="font-size:0.88rem; color:#a7f3d0; font-weight:700; line-height:1.35">Append compensating event → <code>ChargeReversed($20)</code></div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Preserves error + correction timestamps</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="240" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="160" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">MoneyWithdrawn($20)</text>
    <text x="160" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">v3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="320" y="20" width="260" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="450" y="42" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">MoneyWithdrawn($20)</text>
    <text x="450" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">v4 · duplicate mistake</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="620" y="20" width="260" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="750" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">ChargeReversed($20)</text>
    <text x="750" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">v5 · compensating</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر رویدادها تغییرناپذیرند، باگ یا خطای انسانی را چطور درست می‌کنیم؟ با رویدادهای جبرانی—⁨Compensating Events⁩.

در حسابداری اگر شارژ اشتباه ثبت شود، صفحه‌ی دفتر را پاره نمی‌کنند؛ یک مدخل تعدیل معکوس می‌زنند. در ⁨Event Sourcing⁩ هم رویداد جدیدی مثل ⁨ChargeReversed⁩ اضافه می‌کنیم. خط زمانی تاریخی، خود خطا، زمانش، و برگشت بعدی را نگه می‌دارد—یک مسیر ممیزی غیرقابل‌تحریف از آنچه واقعاً رخ داده. حالا به مقیاس‌پذیری ⁨rehydration⁩ برای استریم‌های خیلی بلند می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Scale · Long Streams</div>

# Snapshots: Accelerating Long Streams

<div class="sc-lead">50,000 events is too slow to replay on every write</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="420" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="240" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Snapshot @ v49,900</text>
    <text x="240" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Balance: $8,420 · covers events 1…49,900</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="460" :y1="65" :x2="510" :y2="65" color="#5eead4" :width="2.2" />
    <rect x="520" y="25" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="555" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:11px">…01</text>
    <rect x="600" y="25" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="635" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:11px">…20</text>
    <rect x="680" y="25" width="70" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="715" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:11px">…37</text>
    <rect x="770" y="75" width="120" height="45" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="830" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">37 events</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Disposable</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Optimizations — NOT the source of truth</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">Async Workers</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Generate snapshots in the background</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Rebuild Freely</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Stale schemas → discard &amp; rebuild from events</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

موجودیت‌هایی با چرخه‌ی عمر بلند را چطور مقیاس می‌دهیم؟ اگر یک حساب فعال ده‌ها هزار رویداد داشته باشد، بازپخش از رویداد صفر در هر فرمان به تأخیر لطمه می‌زند.

⁨Snapshot⁩ها نقاط بازرسی سریال‌شده‌ی وضعیت در نسخه‌های مشخص استریم‌اند—مثلاً هر صد رویداد. در مثال، اسنپ‌شات در نسخه‌ی ۴۹٬۹۰۰ موجودی ۸٬۴۲۰ دلار را نگه می‌دارد و فقط ۳۷ رویداد بعدی را بازپخش می‌کنیم.

تأکید کلیدی: اسنپ‌شات‌ها کش دورریختنی‌اند، نه منبع حقیقت. اگر کد اسنپ‌شات عوض یا خراب شد، حذفشان کنید و هر وقت خواستید از فروشگاه رویداد دوباره بسازید. حالا به سمت خواندن داده و ⁨CQRS⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Projections
---

<div class="sc-kicker">Reads · Projections &amp; CQRS</div>

# Projections: Querying Across Streams

<div class="sc-lead">“Find all accounts with balance &gt; $10,000” cannot scan millions of raw streams</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="180" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="130" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Event Store</text>
    <text x="130" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">append-only truth</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="235" :y1="80" :x2="300" :y2="45" color="#5eead4" :width="1.8" />
    <ScArrow :x1="235" :y1="80" :x2="300" :y2="80" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="235" :y1="80" :x2="300" :y2="115" color="#a5b4fc" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="310" y="15" width="200" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="410" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">BalancesProjector</text>
    <rect x="310" y="68" width="200" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="410" y="96" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">StatementsProjector</text>
    <rect x="310" y="121" width="200" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="410" y="149" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">FraudProjector</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="520" :y1="38" :x2="580" :y2="38" color="#5eead4" :width="1.6" />
    <ScArrow :x1="520" :y1="90" :x2="580" :y2="90" color="#7dd3fc" :width="1.6" />
    <ScArrow :x1="520" :y1="143" :x2="580" :y2="143" color="#a5b4fc" :width="1.6" />
    <rect x="590" y="15" width="280" height="45" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="730" y="43" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">account_balances</text>
    <rect x="590" y="68" width="280" height="45" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="730" y="96" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">monthly_statements</text>
    <rect x="590" y="121" width="280" height="45" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="730" y="149" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">fraud_signals</text>
  </g>
</svg>

<div class="mt-2 sc-card" style="padding:0.5rem 0.9rem; text-align:center">
  <span style="color:#fde68a; font-weight:700">Projector idempotency:</span>
  <span class="muted"> store last processed version per row · skip duplicate deliveries safely</span>
</div>

<!--
<div dir="rtl" lang="fa">

چرا ⁨Event Sourcing⁩ تقریباً همیشه به ⁨CQRS⁩ نیاز دارد؟ استریم‌ها بر اساس موجودیت پارتیشن شده‌اند؛ پس کوئری بین‌موجودیتی مثل «همه‌ی حساب‌های بالای ده‌هزار دلار» روی رویداد خام غیرممکن‌کُند است.

راهکار: ⁨Projection⁩ها—کارگرهای پس‌زمینه که لاگ رویداد را مصرف می‌کنند و جداول خواندن دنرمال‌شده می‌سازند. ⁨BalancesProjector⁩ جدول موجودی، ⁨StatementsProjector⁩ صورتحساب ماهانه، ⁨FraudProjector⁩ سیگنال تقلب.

و ⁨Projector⁩ها باید ⁨Idempotent⁩ باشند: آخرین نسخه‌ی اعمال‌شده را ذخیره کنند تا تحویل تکراری رویداد را امن نادیده بگیرند. ولی این ناهمزمانی یک هزینه‌ی مهم دارد…

</div>
-->

---
layout: default
class: sc
section: Lag
---

<div class="sc-kicker">Trade-Off · Eventual Consistency</div>

# The Projection Trade-Off: Eventual Consistency

<div class="sc-lead">Events commit instantly · read projections update milliseconds later</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="140" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">User</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="190" :y1="70" :x2="260" :y2="70" color="#f4c14a" :width="2" flow label="deposit $100" :ly="-12" :labelSize="11" />
    <rect x="270" y="40" width="160" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="350" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Event Store</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="440" :y1="55" :x2="520" :y2="30" color="#5eead4" :width="1.8" dashed label="async" :ly="-10" :labelSize="11" />
    <rect x="530" y="10" width="160" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="610" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Projector…</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="190" :y1="90" :x2="530" :y2="110" color="#fb7185" :width="1.8" dashed />
    <rect x="540" y="95" width="320" height="45" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="700" y="123" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Refresh → still sees old balance!</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.65rem 0.8rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.55rem">1</div>
    <div class="mt-2" style="font-size:0.8rem; color:#fde68a; font-weight:700; line-height:1.3">Read critical latest state from the event stream</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.8rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.55rem">2</div>
    <div class="mt-2" style="font-size:0.8rem; color:#99f6e4; font-weight:700; line-height:1.3">Return updated balance in the command response</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.8rem; border-color:rgba(125,211,252,0.4)">
    <div class="sc-chip" style="font-size:0.55rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">3</div>
    <div class="mt-2" style="font-size:0.8rem; color:#bae6fd; font-weight:700; line-height:1.3">Monitor <b>Projection Lag</b> aggressively</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چالش اصلی تجربه‌ی کاربری در ⁨Projection⁩های ناهمزمان: ⁨Eventual Consistency⁩ و ⁨projection lag⁩. کاربر پول واریز می‌کند و فوراً داشبورد را رفرش می‌کند؛ ممکن است ⁨Projector⁩ هنوز در حال پردازش باشد و رابط کاربری داده‌ی کهنه نشان دهد.

استراتژی‌های مهندسی: برای عملیات‌های حیاتی مستقیم از استریم رویداد بخوانید؛ موجودی به‌روز را در پاسخ فرمان برگردانید؛ و سن قدیمی‌ترین رویداد پردازش‌نشده—یعنی ⁨Projection Lag⁩—را جدی مانیتور کنید. حالا به ابرقدرت‌هایی می‌رسیم که این پیچیدگی را توجیه می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Superpowers
---

<div class="sc-kicker">Capabilities · Replay &amp; Time Travel</div>

# Superpowers of Event Sourcing

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.6rem">1 · Retroactive Projections</div>
    <div class="mt-3" style="font-size:0.9rem; color:#fde68a; font-weight:700; line-height:1.35">“How many users deposited then withdrew within 1 hour?”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Build a new projector · replay all events from day 1 · generate the report</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.6rem">2 · Point-in-Time Reconstruction</div>
    <div class="mt-3" style="font-size:0.9rem; color:#99f6e4; font-weight:700; line-height:1.35">“What was account 123’s state on March 1st?”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Replay events with <code>timestamp ≤ 2026-03-01</code></div>
  </div>
</div>

<svg viewBox="0 0 920 90" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.15s">
    <rect x="40" y="15" width="280" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="180" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Historical Event Log</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="335" :y1="42" :x2="410" :y2="42" color="#a5b4fc" :width="2" flow />
    <rect x="420" y="15" width="220" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="530" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">New Projector</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <ScArrow :x1="655" :y1="42" :x2="720" :y2="42" color="#34d399" :width="2" />
    <rect x="730" y="15" width="150" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="805" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Report</text>
  </g>
</svg>

<div class="mt-1 sc-card bad" style="padding:0.55rem 0.9rem; text-align:center">
  <span style="color:#fecaca; font-weight:800">Golden Replay Rule:</span>
  <span style="color:#eaf0f8"> Replaying must NEVER re-send emails or charge cards</span>
</div>

<!--
<div dir="rtl" lang="fa">

ارزش کسب‌وکاری عظیمی که ⁨Event Sourcing⁩ را ارزشمند می‌کند همین‌جاست. اول، ⁨Retroactive Projections⁩: اگر تیم محصول سال‌ها بعد سؤال تحلیلی جدیدی بپرسد، می‌توانید کل لاگ تاریخی را از روز اول بازپخش کنید و نمای جدید را پر کنید.

دوم، سفر در زمان: وضعیت دقیق یک ⁨Aggregate⁩ را در هر برچسب زمانی گذشته برای ممیزی یا دیباگ بازسازی می‌کنید. و قانون طلایی بازپخش: بازپخش فقط باید نماهای خواندن را به‌روز کند و هرگز عوارض جانبی خارجی مثل ارسال ⁨SMS⁩ یا شارژ کارت را دوباره اجرا نکند. در ادامه یکی از سخت‌ترین جنبه‌های عملیاتی را می‌بینیم: تکامل اسکیما.

</div>
-->

---
layout: default
class: sc
section: Upcasting
---

<div class="sc-kicker">Evolution · Immutable Schemas</div>

# Schema Evolution in an Immutable World

<div class="sc-lead">Events are immutable · business formats still change over years</div>

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-chip bad" style="font-size:0.58rem">Old · v1</div>
    <div class="mt-2 sc-mono" style="font-size:0.8rem; color:#fecaca">MoneyDeposited { amount: 100 }</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">implicit USD</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(52,211,153,0.4)">
    <div class="sc-chip good" style="font-size:0.58rem">New · current</div>
    <div class="mt-2 sc-mono" style="font-size:0.8rem; color:#a7f3d0">MoneyDeposited { amount: 100, currency: 'USD' }</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="30" y="20" width="120" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="90" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">v1 raw</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="160" :y1="45" :x2="210" :y2="45" color="#a5b4fc" :width="2" />
    <rect x="220" y="20" width="280" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="360" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Upcaster chain · v1→v2→v3</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="510" :y1="45" :x2="560" :y2="45" color="#34d399" :width="2" />
    <rect x="570" y="20" width="160" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="650" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">v3 normalized</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="740" :y1="45" :x2="790" :y2="45" color="#5eead4" :width="2" />
    <text x="850" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">apply</text>
  </g>
</svg>

<div class="mt-1 sc-card" style="padding:0.5rem 0.9rem; text-align:center">
  <span class="muted">Stored raw events remain untouched · prefer additive changes · always record </span>
  <code>eventSchemaVersion</code>
</div>

<!--
<div dir="rtl" lang="fa">

یکی از سخت‌ترین جنبه‌های عملیاتی ⁨Event Sourcing⁩: تکامل اسکیما. چون رویدادهای ذخیره‌شده را نمی‌توان با یک ⁨ALTER TABLE⁩ ساده جهش داد، اسکیماهای قدیمی باید برای همیشه خوانا بمانند.

الگوی ⁨Upcasting⁩: یک لایه‌ی تبدیل در حافظه که هنگام خواندن از دیسک، ⁨Payload⁩ رویدادهای قدیمی را رهگیری می‌کند و در پرواز به آخرین نسخه ارتقا می‌دهد—قبل از رسیدن به منطق دامنه یا ⁨Projector⁩ها. زنجیره‌ی ⁨v1 → v2 → v3⁩ می‌سازید، ولی رویداد خام روی دیسک دست‌نخورده می‌ماند. تغییرات افزودنی را ترجیح دهید و همیشه ⁨eventSchemaVersion⁩ را ثبت کنید. حالا تنش حریم خصوصی با دفتر تغییرناپذیر.

</div>
-->

---
layout: default
class: sc
section: Privacy
---

<div class="sc-kicker">Compliance · GDPR</div>

# GDPR &amp; Privacy vs. Immutable Ledgers

<div class="sc-lead rose">“Right to be Forgotten” vs. append-only immutable events</div>

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.8rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.58rem">Strategy 1 · Reference Separation</div>
    <div class="mt-2" style="font-size:0.85rem; color:#fde68a; font-weight:700; line-height:1.35">Keep PII in a mutable external store</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Events store only <code>userId</code> — never name or email</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 0.9rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.58rem">Strategy 2 · Crypto-Shredding</div>
    <div class="mt-2" style="font-size:0.85rem; color:#99f6e4; font-weight:700; line-height:1.35">Encrypt PII with per-user keys</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Erase request → destroy the key → ciphertext becomes noise</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="15" width="200" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="160" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Encrypted PII fields</text>
    <text x="160" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">inside events</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="275" :y1="45" :x2="350" :y2="45" color="#fb7185" :width="2.2" label="wipe key" :ly="-12" :labelSize="11" />
    <rect x="360" y="15" width="200" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Key Store · deleted</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="575" :y1="45" :x2="650" :y2="45" color="#93a6bd" :width="2" dashed />
    <rect x="660" y="15" width="200" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="760" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Undecryptable</text>
    <text x="760" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">permanent noise</text>
  </g>
</svg>

<div class="mt-1 sc-card bad" style="padding:0.5rem 0.9rem; text-align:center">
  <span style="color:#fecaca; font-weight:700">Caveat:</span>
  <span class="muted"> Backups, logs, and projection stores must also honor erasure</span>
</div>

<!--
<div dir="rtl" lang="fa">

تنش مقررات حریم خصوصی مثل ⁨GDPR⁩ با فروشگاه رویداد تغییرناپذیر را جدی بگیریم. اگر قانون حذف داده‌ی شخصی را اجبار کند، چطور بدون شکستن هش یا تغییرناپذیری استریم رعایت کنیم؟

دو الگوی اثبات‌شده: اول، جداسازی ارجاع—⁨PII⁩ را در فروشگاه خارجی قابل‌تغییر نگه دارید و در رویدادها فقط ⁨userId⁩ بگذارید. دوم، ⁨crypto-shredding⁩: فیلدهای شخصی را با کلید مخصوص هر کاربر رمز کنید و هنگام درخواست حذف، آن کلید را امن نابود کنید؛ داده‌ی رمزشده برای همیشه نویز غیرقابل‌خواندن می‌شود. یادتان باشد پشتیبان‌ها، لاگ‌ها و فروشگاه‌های ⁨Projection⁩ هم باید حذف را رعایت کنند. حالا دو مفهومی را که مدام قاطی می‌شوند جدا می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Vs EDA
---

<div class="sc-kicker">Clarification · Related Patterns</div>

# Event Sourcing ≠ Event-Driven Architecture

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.6rem">Event Sourcing · Storage</div>
    <div class="mt-2" style="font-size:0.88rem; color:#fde68a; font-weight:700; line-height:1.35">How a single service stores and reconstructs its internal state</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Private event store = source of truth</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.6rem">EDA · Communication</div>
    <div class="mt-2" style="font-size:0.88rem; color:#99f6e4; font-weight:700; line-height:1.35">How distributed services publish and react across boundaries</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Notification mechanism across systems</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="15" width="280" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="180" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Service A · Event Sourced</text>
    <text x="180" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">internal stream stays private</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="335" :y1="55" :x2="420" :y2="55" color="#7dd3fc" :width="2" label="Integration Event" :ly="-12" :labelSize="11" />
    <rect x="430" y="25" width="200" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="530" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">AccountBalanceChanged</text>
    <text x="530" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Kafka / broker</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="645" :y1="55" :x2="720" :y2="55" color="#34d399" :width="2" />
    <rect x="730" y="25" width="150" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Service B</text>
  </g>
</svg>

<div class="mt-1 sc-card" style="padding:0.5rem 0.9rem; text-align:center">
  <span style="color:#99f6e4; font-weight:700">Best practice:</span>
  <span class="muted"> keep store events private · publish stable </span>
  <b style="color:#eaf0f8">Integration Events</b>
</div>

<!--
<div dir="rtl" lang="fa">

دو مفهومی را که مدام در مهندسی بک‌اند قاطی می‌شوند از هم جدا کنیم. ⁨Event Sourcing⁩ یک الگوی پایداری داخل یک سرویس است. ⁨Event-Driven Architecture⁩ یا ⁨EDA⁩ یک الگوی ارتباط ناهمزمان بین سرویس‌های مختلف است.

یک سرویس می‌تواند داخل خودش ⁨Event Sourcing⁩ داشته باشد بدون اینکه هرگز به سرویس‌های دیگر رویداد منتشر کند. هشدار مهم: رویدادهای داخلی فروشگاه را مستقیم به میکروسرویس‌های خارجی در معرض نگذارید—همیشه ⁨Integration Event⁩ پایدار مثل ⁨AccountBalanceChanged⁩ منتشر کنید تا وقتی اسکیمای داخلی عوض شد تیم‌های دیگر نشکنند. حالا واقع‌گرایی: این معماری چقدر هزینه دارد؟

</div>
-->

---
layout: default
class: sc
section: Tax
---

<div class="sc-kicker">Reality · Operational Cost</div>

# The Architectural Tax of Event Sourcing

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="80" y="20" width="320" height="80" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Auditability · Time Travel</text>
    <text x="240" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Retroactive reports · full history</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="460" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:22px" font-weight="800">⚖</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="520" y="20" width="320" height="80" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="680" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Ops Overhead · Cognitive Load</text>
    <text x="680" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Lag · upcasters · eventual consistency</text>
  </g>
</svg>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Cognitive Shift</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Abandon simple table updates for commands, events, and rehydration</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fda4af">Operational Footprint</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Event stores · snapshot workers · projection pipelines</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Debugging Overhead</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Spans handlers, streams, upcasters, and projectors</div>
  </div>
  <div class="sc-card" style="padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">Storage &amp; Query Friction</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Events grow forever · even basic lookups need projections</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تعادل صادقانه‌ی مهندسی را حفظ کنیم. ⁨Event Sourcing⁩ گلوله‌ی نقره‌ای نیست—مالیات معماری سنگینی دارد. ذهنیت توسعه‌دهنده باید از آپدیت ساده‌ی جدول به فرمان، رویداد و ⁨rehydration⁩ تغییر کند.

زیرساخت اضافه می‌خواهد: فروشگاه رویداد، کارگر اسنپ‌شات، پایپ‌لاین ⁨Projection⁩. دیباگ از یک ⁨Stack Trace⁩ به ردیابی در ⁨Command Handler⁩، استریم، ⁨Upcaster⁩ و ⁨Projector⁩ گسترش می‌یابد. رویدادها مدام رشد می‌کنند و حتی جست‌وجوی ساده‌ی موردی به ⁨Projection⁩ نیاز دارد. اگر تیم واقعاً به ممیزی عمیق یا بازپخش تاریخی نیاز ندارد، این پیچیدگی می‌تواند تحویل را کُند کند. پس کی ارزشش را دارد؟

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Framework · Wrap-Up</div>

# Pragmatic Adoption Guidelines

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Ideal Fit</div>
    <div class="mt-3 sc-list pros" style="font-size:0.84rem">
      <div class="item">Financial ledgers, banking, payments</div>
      <div class="item">Regulated audit (insurance, medical)</div>
      <div class="item">Retroactive reporting or time-travel debugging</div>
    </div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Poor Fit</div>
    <div class="mt-3 sc-list" style="font-size:0.84rem">
      <div class="item">Standard CRUD (blogs, admin dashboards)</div>
      <div class="item">No genuine business need for history</div>
      <div class="item">Strict instant deletion + simple workflows</div>
    </div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.9rem 1.1rem; text-align:center; border-color:rgba(244,193,74,0.45)">
  <div style="font-size:1.05rem; color:#fde68a; font-weight:800">Pragmatic Advice</div>
  <div class="mt-2" style="font-size:0.95rem; color:#eaf0f8; line-height:1.4">
    Apply it selectively. Event-source core financial transactions;<br>
    use ordinary relational tables for user profiles and preferences.
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

راهنمای پذیرش را جمع کنیم. ⁨Event Sourcing⁩ را برای دامنه‌هایی توصیه می‌کنم که تاریخچه خودِ محصول است: بانکداری، بیمه، معاملات، و ممیزی‌های پرریسک. برای اپلیکیشن‌های ⁨CRUD⁩ معمولی که تاریخچه بی‌ربط است، قویاً منعش می‌کنم.

معماری هیبرید را جدی بگیرید: لازم نیست کل شرکت را ⁨Event Source⁩ کنید. جایی که حفظ و بازپخش حقایق کسب‌وکار ارزش عظیمی دارد از آن استفاده کنید، و برای ماژول‌های ساده‌ی ⁨CRUD⁩ مثل تنظیمات کاربر جداول رابطه‌ای معمولی نگه دارید. ممنون که تا آخر این جلسه‌ی ⁨Event Sourcing⁩ همراه بودید.

</div>
-->
