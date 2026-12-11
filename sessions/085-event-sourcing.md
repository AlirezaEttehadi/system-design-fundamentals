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

سلام، خوش اومدید به جلسه‌ی هشتاد و پنجم از ⁨System Design Fundamentals⁩. امروز ⁨Event Sourcing⁩ـه. تاریخچه می‌شه ⁨source of truth⁩ اصلی، و وضعیت فعلی از یه دنباله‌ی ⁨append-only⁩ از رویدادها حساب می‌شه. سه تا کلمه‌ی اسلاید: ⁨immutable ledger⁩، ⁨rehydration⁩، ⁨projection⁩.

توی بیشتر نرم‌افزارهای روزمره فقط آخرین ⁨snapshot⁩ وضعیت رو توی یه ردیف دیتابیس ذخیره می‌کنیم. ولی توی دامنه‌های باارزش، دونستن اینکه «الان موجودی چقدره» کافی نیست. باید بدونیم چرا و چطور به این نقطه رسیدیم.

تو حدود چهارده دقیقه می‌بینیم ⁨event sourcing⁩ چیه، مدل دفتر حسابداری چطور میاد توی نرم‌افزار، ⁨rehydration⁩ و ⁨snapshot⁩ چطور کار می‌کنن، همزمانی و تکامل ⁨schema⁩ رو چطور هندل می‌کنیم، تنش حریم خصوصی و ⁨GDPR⁩ چیه، و کی این هزینه‌ی عملیاتی می‌ارزه.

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

ایراد آپدیت درجا رو با یه حساب بانکی باز کنیم. وقتی موجودی رو با یه ⁨UPDATE⁩ ساده بازنویسی می‌کنید، مثلاً ⁨UPDATE accounts SET balance = $40 WHERE id = 123⁩، کل بافت تاریخی از بین می‌ره. مشتری می‌پرسه چرا موجودی ۴۰ دلاره نه ۱۴۰ دلار؟ دیتابیس نمی‌تونه بگه برداشت غیرمنتظره بوده، کارمزد تکراری، یا باگ نرم‌افزار.

اضافه کردن جدول ⁨audit log⁩ جدا هم تله‌ست. دو تا ⁨source of truth⁩ می‌سازید که ممکنه آروم از هم دور بشن. اگه باگ ردیف حساب رو آپدیت کنه ولی رکورد ممیزی رو ننویسه، دو نسخه‌ی متناقض از واقعیت دارید. اسلاید بعدی نشون می‌ده دفتر حسابداری قرن‌هاست همین مسئله رو جور دیگه‌ای حل کرده.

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

استعاره‌ی دفتر حسابداری رو جدی بگیرید. حسابدار وقتی پول جابه‌جا می‌شه مدخل رو با لاک سفید پاک نمی‌کنه. یه تراکنش جدید اضافه می‌کنه. ⁨Event sourcing⁩ همون قاعده‌ست، توی معماری نرم‌افزار. هر تغییر وضعیت یه رویداد دامنه‌ی تغییرناپذیره و به ترتیب ذخیره می‌شه.

تاریخچه‌ی رویدادها خودِ ⁨source of truth⁩ـه. وضعیت فعلی فقط یه محاسبه‌ی مشتق‌شده‌ست. توی جدول می‌بینید فرق رو. به‌جای ⁨UPDATE⁩ و عوض کردن ردیف، فقط ⁨APPEND⁩ داریم، یه رویداد تغییرناپذیر. ممیزی دیگه ضمیمه‌ی شکننده نیست. توی خود بناست.

قانون طلایی اسم‌گذاری: رویداد باید واقعیت کسب‌وکار در زمان گذشته باشه. مثل ⁨MoneyWithdrawn⁩. نه اسم مبهم ⁨CRUD⁩ مثل ⁨AccountUpdated⁩. حالا ببینیم وضعیت چطور از این تاریخچه حساب می‌شه.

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

محاسبه‌ی وضعیت رو معمولاً ⁨rehydration⁩ می‌گن. از وضعیت اولیه‌ی صفر دلار شروع می‌کنید و هر رویداد رو به ترتیب از تابع ⁨apply⁩ رد می‌کنید. ⁨apply(currentState, event) => newState⁩. برای استریم ⁨account-123⁩: اول ⁨AccountOpened⁩، بعد ⁨MoneyDeposited⁩ صد دلار، بعد ⁨MoneyWithdrawn⁩ سی دلار، بعد واریز پنجاه دلار. موجودی فعلی می‌شه صد و بیست دلار.

دو تا قاعده‌ی حیاتی. اول، ⁨apply⁩ هیچ‌وقت قانون کسب‌وکار رو اعتبارسنجی نمی‌کنه و استثنا پرتاب نمی‌کنه، چون رویداد چیزیه که قبلاً اتفاق افتاده. دوم، ⁨apply⁩ باید قطعی باشه. ⁨Date.now()⁩، ⁨UUID⁩ تصادفی، یا صدا زدن ⁨API⁩ بیرونی داخل ⁨apply⁩، بازپخش مطمئن تاریخچه رو خراب می‌کنه. نه ساعت، نه عدد رندوم، نه شبکه‌ی خارجی. حالا ببینیم این رویدادها توی ⁨event store⁩ چطور چیده می‌شن.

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

رویدادها از نظر فیزیکی به استریم تقسیم می‌شن. هر استریم یه ⁨aggregate⁩ کسب‌وکاره، مثل یه حساب بانکی. ترتیب فقط داخل همون استریم تضمین می‌شه، نه لزوماً توی کل دیتابیس.

پاکت رویداد این فیلدها رو داره. ⁨eventId⁩، معمولاً ⁨UUID⁩، برای ردیابی و حذف تکرار امن. ⁨streamId⁩ و ⁨streamVersion⁩ برای هویت و ترتیب یکنواخت. ⁨eventType⁩ و ⁨eventSchemaVersion⁩ برای اسم کسب‌وکار و نسخه‌ی ⁨schema⁩. ⁨metadata⁩ تشخیصی مثل زمان، ⁨correlationId⁩، و ⁨userId⁩.

ابزار تخصصی هست، مثل ⁨KurrentDB⁩ یا همون ⁨EventStoreDB⁩. جدول معمولی ⁨PostgreSQL⁩ با ⁨JSONB⁩ و قید یکتا روی ⁨(stream_id, stream_version)⁩ هم خیلی خوب کار می‌کنه. ⁨DynamoDB⁩ هم یه گزینه‌ست. حالا می‌ریم سر همزمانی نوشتن.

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

⁨Event sourcing⁩ بدون قفل ردیف دیتابیس، نوشتن همزمان رو با نسخه‌ی استریم و ⁨optimistic concurrency control⁩ هندل می‌کنه.

فرض کنید دو تا برداشت روی ⁨account-123⁩ مسابقه می‌دن. هر دو موجودی رو در نسخه‌ی ۴ می‌خونن، مثلاً ۱۲۰ دلار، و هر دو تأیید می‌کنن موجودی کافیه. هر کدوم زودتر بنویسه، نسخه می‌ره روی ۵. درخواست دوم هنوز انتظار نسخه‌ی ۴ رو داره، ولی قید یکتای نسخه فوری ردش می‌کنه. باید استریم رو دوباره بارگذاری کنه، قانون کسب‌وکار رو روی موجودی جدید بسنجه، و فقط اگه هنوز موجودی کافی بود دوباره تلاش کنه. اسلاید بعدی کل پایپ‌لاین فرمان رو نشون می‌ده.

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

فرق فرمان و رویداد رو روشن کنیم. ⁨Command⁩ مثل ⁨WithdrawMoney⁩ یه قصده، یه تلاش. ممکنه رد بشه، اعتبارسنجیش شکست بخوره، و هیچ‌وقت به‌عنوان حقیقت ذخیره نمی‌شه. گذراست. ⁨Event⁩ مثل ⁨MoneyWithdrawn⁩ یه واقعیت تاریخیه که قبلاً رخ داده. تغییرناپذیره و به استریم ⁨append⁩ می‌شه. نمی‌شه برش گردوند.

پایپ‌لاین کامل سه قدمه. اول وضعیت رو با ⁨rehydration⁩ یا ⁨snapshot⁩ بازسازی می‌کنید. مثلاً موجودی ۱۲۰ دلار. بعد ⁨invariant⁩ دامنه رو چک می‌کنید. حساب فعاله؟ موجودی از ۶۰ دلار بیشتر یا مساویه؟ اگه تأیید شد، رویداد رو با نسخه‌ی موردانتظار می‌نویسید. مثلاً ⁨MoneyWithdrawn($60)⁩. وگرنه رد می‌شه. برای ایمنی، ⁨idempotency key⁩ جلوی رویداد تکراری موقع ⁨timeout⁩ کلاینت رو می‌گیره. سوال بعدی: اگه اشتباه شد، تاریخچه رو چطور درست می‌کنیم؟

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

رویدادها تغییرناپذیرن. باگ یا خطای انسانی رو با رویداد جبرانی درست می‌کنید، ⁨compensating event⁩. هیچ‌وقت رویداد گذشته رو ویرایش، حذف، یا بازنویسی نکنید.

توی حسابداری اگه شارژ اشتباه ثبت بشه، صفحه‌ی دفتر رو پاره نمی‌کنن. یه مدخل تعدیل معکوس می‌زنن. این‌جا هم بد اینه که شارژ دوم رو از استریم پاک کنید. تاریخ رو بازنویسی می‌کنه و رد ممیزی از بین می‌ره. درست اینه که رویداد جدید اضافه کنید، مثل ⁨ChargeReversed($20)⁩. خط زمانی، خود خطا، زمانش، و برگشت بعدی رو نگه می‌داره. یه رد ممیزی که دستکاری نشده از چیزی که واقعاً رخ داده. حالا می‌ریم سر مقیاس ⁨rehydration⁩ برای استریم‌های خیلی بلند.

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

موجودیت با عمر بلند رو چطور مقیاس می‌دیم؟ اگه یه حساب فعال ده‌ها هزار رویداد داشته باشه، مثلاً پنجاه هزار تا، بازپخش از رویداد صفر روی هر فرمان تأخیر رو خراب می‌کنه.

⁨Snapshot⁩ نقطه‌ی بازرسی سریال‌شده‌ی وضعیت در نسخه‌های مشخص استریمه. مثلاً هر صد رویداد. توی مثال، اسنپ‌شات در نسخه‌ی ۴۹٬۹۰۰ موجودی ۸٬۴۲۰ دلار رو نگه می‌داره و فقط ۳۷ رویداد بعدی رو بازپخش می‌کنیم. کارگرهای پس‌زمینه می‌تونن این اسنپ‌شات رو async بسازن.

تأکید کلیدی: اسنپ‌شات کش دورریختنیه، بهینه‌سازیه، ⁨source of truth⁩ نیست. اگه کد اسنپ‌شات عوض شد یا ⁨schema⁩ش کهنه شد، حذفش کنید و هر وقت خواستید از ⁨event store⁩ دوباره بسازید. حالا می‌ریم سمت خوندن داده و ⁨CQRS⁩.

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

چرا ⁨event sourcing⁩ تقریباً همیشه به ⁨CQRS⁩ نیاز داره؟ استریم‌ها بر اساس موجودیت پارتیشن شدن. کوئری بین‌موجودیتی مثل «همه‌ی حساب‌های بالای ده‌هزار دلار» روی میلیون‌ها استریم خام اون‌قدر کنده که عملاً نمی‌شه.

راه‌کار ⁨projection⁩ـه. کارگر پس‌زمینه لاگ رویداد رو مصرف می‌کنه و جدول خوندن ⁨denormalize⁩ می‌سازه. ⁨BalancesProjector⁩ جدول موجودی، ⁨StatementsProjector⁩ صورتحساب ماهانه، ⁨FraudProjector⁩ سیگنال تقلب.

⁨Projector⁩ باید ⁨idempotent⁩ باشه. آخرین نسخه‌ی اعمال‌شده رو برای هر ردیف ذخیره کنه تا تحویل تکراری رویداد رو امن رد کنه. ولی این ناهمزمانی یه هزینه‌ی مهم داره.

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

چالش اصلی تجربه کاربری توی ⁨projection⁩ ناهمزمان، ⁨eventual consistency⁩ و ⁨projection lag⁩ـه. رویداد فوری کامیت می‌شه. نمای خوندن چند میلی‌ثانیه، گاهی بیشتر، عقب‌تر به‌روز می‌شه. کاربر پول واریز می‌کنه و فوری داشبورد رو رفرش می‌کنه. ممکنه ⁨projector⁩ هنوز در حال پردازش باشه و ⁨UI⁩ داده‌ی کهنه نشون بده.

سه تا کار مهندسی. برای عملیات حیاتی مستقیم از استریم رویداد بخونید. موجودی به‌روز رو توی جواب فرمان برگردون. و سن قدیمی‌ترین رویداد پردازش‌نشده، همون ⁨projection lag⁩، رو جدی مانیتور کنید. حالا می‌ریم سر قابلیت‌هایی که این پیچیدگی رو توجیه می‌کنن.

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

ارزش کسب‌وکاری که ⁨event sourcing⁩ رو ارزشمند می‌کنه همین‌جاست.

اول، ⁨retroactive projection⁩. تیم محصول سال‌ها بعد می‌پرسه چند کاربر توی یک ساعت واریز کردن و بعد برداشت کردن. یه ⁨projector⁩ جدید می‌سازید، کل لاگ رو از روز اول بازپخش می‌کنید، و گزارش رو پر می‌کنید.

دوم، سفر در زمان. وضعیت دقیق یه ⁨aggregate⁩ رو در هر زمان گذشته برای ممیزی یا دیباگ بازسازی می‌کنید. مثلاً وضعیت حساب ۱۲۳ در اول مارس، با بازپخش رویدادهایی که ⁨timestamp⁩شون حداکثر ⁨2026-03-01⁩ـه.

قانون طلایی بازپخش: بازپخش فقط باید نمای خوندن رو به‌روز کنه. هیچ‌وقت ⁨side effect⁩ بیرونی مثل ارسال ⁨SMS⁩ یا شارژ کارت رو دوباره اجرا نکنید. جلوتر یکی از سخت‌ترین بخش‌های عملیاتی رو می‌بینیم: تکامل ⁨schema⁩.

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

یکی از سخت‌ترین بخش‌های عملیاتی ⁨event sourcing⁩ تکامل ⁨schema⁩ست. رویداد ذخیره‌شده رو نمی‌تونید با یه ⁨ALTER TABLE⁩ ساده جهش بدید. قالب کسب‌وکار طی سال‌ها عوض می‌شه، ولی ⁨schema⁩ قدیمی باید برای همیشه خونده بشه.

الگوی ⁨upcasting⁩: یه لایه‌ی تبدیل توی حافظه که موقع خوندن از دیسک، ⁨payload⁩ رویداد قدیمی رو می‌گیره و در پرواز به آخرین نسخه ارتقا می‌ده، قبل از اینکه به منطق دامنه یا ⁨projector⁩ برسه. مثلاً نسخه‌ی یک ⁨MoneyDeposited⁩ فقط ⁨amount: 100⁩ داره و دلار بودنش ضمنیه. نسخه‌ی فعلی ⁨currency: USD⁩ رو هم داره. زنجیره‌ی ⁨v1⁩ به ⁨v2⁩ به ⁨v3⁩ می‌سازید، ولی رویداد خام روی دیسک دست نمی‌خوره. تغییر افزودنی رو ترجیح بدید و همیشه ⁨eventSchemaVersion⁩ رو ثبت کنید. حالا تنش حریم خصوصی با دفتر تغییرناپذیر.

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

مقررات حریم خصوصی مثل ⁨GDPR⁩ با ⁨event store⁩ تغییرناپذیر تنش دارن. اگه قانون حذف داده‌ی شخصی رو اجبار کنه، حق فراموش شدن، چطور بدون شکستن هش یا تغییرناپذیری استریم رعایتش کنید؟

دو الگوی ثابت‌شده. اول، جداسازی ارجاع. ⁨PII⁩ رو توی یه ⁨store⁩ بیرونی قابل تغییر نگه دارید. توی رویداد فقط ⁨userId⁩ بذارید، نه اسم و نه ایمیل. دوم، ⁨crypto-shredding⁩. فیلد شخصی رو با کلید مخصوص هر کاربر رمز کنید. موقع درخواست حذف، اون کلید رو امن نابود کنید. متن رمزشده برای همیشه نویز غیرقابل‌خوندن می‌شه.

یادتون باشه پشتیبان، لاگ، و ⁨store⁩ مربوط به ⁨projection⁩ هم باید حذف رو رعایت کنن. حالا دو مفهومی رو که مدام قاطی می‌شن جدا می‌کنیم.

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

دو مفهومی که توی بک‌اند مدام قاطی می‌شن رو جدا کنیم. ⁨Event sourcing⁩ الگوی ذخیره‌سازی داخل یک سرویسه. چطور یه سرویس وضعیت داخلیش رو ذخیره و بازسازی می‌کنه. ⁨event store⁩ خصوصی همون ⁨source of truth⁩ـه.

⁨Event-driven architecture⁩، یا ⁨EDA⁩، الگوی ارتباط ناهمزمان بین سرویس‌های مختلفه. مکانیزم خبر دادن از این‌ور مرز به اون‌ور.

یه سرویس می‌تونه داخل خودش ⁨event sourcing⁩ داشته باشه و هیچ‌وقت به سرویس دیگه رویداد منتشر نکنه. هشدار مهم: رویداد داخلی ⁨store⁩ رو مستقیم به میکروسرویس بیرونی نشون نده. همیشه ⁨integration event⁩ پایدار منتشر کنید، مثل ⁨AccountBalanceChanged⁩، تا وقتی ⁨schema⁩ داخلی عوض شد تیم‌های دیگه نشکنن. حالا واقع‌بینی: این معماری چقدر هزینه داره؟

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

تعادل رو روراست نگه داریم. ⁨Event sourcing⁩ گلوله‌ی نقره‌ای نیست. مالیات معماری سنگینی داره.

تغییر ذهنیت: از آپدیت ساده‌ی جدول می‌رید سمت فرمان، رویداد، و ⁨rehydration⁩. ردپای عملیاتی: ⁨event store⁩، کارگر اسنپ‌شات، پایپ‌لاین ⁨projection⁩. دیباگ از یه ⁨stack trace⁩ پهن می‌شه روی ⁨command handler⁩، استریم، ⁨upcaster⁩، و ⁨projector⁩. رویدادها مدام رشد می‌کنن و حتی جست‌وجوی ساده‌ی موردی به ⁨projection⁩ نیاز داره.

اگه تیم واقعاً به ممیزی عمیق یا بازپخش تاریخی نیاز نداره، این پیچیدگی می‌تونه تحویل رو کند کنه. پس کی می‌ارزه؟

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

راهنمای پذیرش رو جمع کنیم. جای مناسب: دفتر مالی، بانک، پرداخت، ممیزی تنظیم‌شده مثل بیمه و پزشکی، و جایی که گزارش گذشته‌نگر یا دیباگ سفر در زمان خودِ محصوله. تاریخچه این‌جا خودِ محصوله.

جای نامناسب: ⁨CRUD⁩ معمولی مثل بلاگ و داشبورد ادمین، جایی که تاریخچه واقعاً به کسب‌وکار نمیاد، و جریان ساده که حذف فوری و سخت می‌خواد.

معماری هیبرید رو جدی بگیرید. لازم نیست کل شرکت رو ⁨event source⁩ کنید. تراکنش مالی هسته رو با رویداد نگه دارید، و برای ماژول ساده‌ی ⁨CRUD⁩ مثل پروفایل و تنظیمات کاربر جدول رابطه‌ای معمولی بذارید.

مرسی که تا آخر این جلسه‌ی ⁨event sourcing⁩ موندید.

</div>
-->
