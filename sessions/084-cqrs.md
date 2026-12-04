---
theme: default
title: CQRS
info: |
  CQRS (Command Query Responsibility Segregation) — System Design Fundamentals,
  Session 84. A Persian-narrated educational video covering single-model
  tensions, CQS foundations, command vs query contracts, single-database CQRS,
  polyglot read stores, event-driven projectors, dual-write hazards,
  transactional outbox and CDC, eventual consistency and read-your-own-writes,
  resilient projector design, CQRS vs Event Sourcing, costs, anti-patterns,
  and when to adopt CQRS. All slide text is English; speaker notes are Persian.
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
  ogTitle: CQRS — Command Query Responsibility Segregation
  ogDescription: Separating the model that changes data from the model that reads it
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 84</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">CQRS</h1>
<div class="mt-3 text-base muted leading-snug">Command Query Responsibility Segregation</div>
<div class="mt-4 text-lg" style="color:#d5e0ee; line-height:1.35">Separating the Model that Changes Data<br>from the Model that Reads It</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Write Model</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Read Model</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Projections</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="28" y="36" width="170" height="248" rx="18" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="113" y="68" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Commands</text>
    <text x="113" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">change data</text>
    <rect x="48" y="118" width="130" height="48" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="113" y="147" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Write Model</text>
    <rect x="48" y="188" width="130" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="113" y="218" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Normalized</text>
    <text x="113" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:11px">strict core</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="262" y="36" width="170" height="248" rx="18" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="347" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Queries</text>
    <text x="347" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">read data</text>
    <rect x="282" y="118" width="130" height="48" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="347" y="147" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Read Model</text>
    <rect x="282" y="188" width="130" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="347" y="218" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Projections</text>
    <text x="347" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:11px">query-optimized</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="210" :y1="160" :x2="250" :y2="160" color="#7dd3fc" :width="2" dashed />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هشتادوچهارم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨CQRS⁩ است؛ یعنی ⁨Command Query Responsibility Segregation⁩.

تقریباً هر پروژه‌ای با یک مدل داده‌ی مشترک برای خواندن و نوشتن شروع می‌شود. این انتخاب درست است—تا وقتی که مقیاس، تنوع کوئری‌ها، و نیاز به صحت سخت‌گیرانه روی نوشتن، دو فشار متضاد بسازند: از یک طرف صحت و یکپارچگی، از طرف دیگر بازیابی سریع و شکل‌گرفته برای رابط کاربری.

در حدود دوازده تا پانزده دقیقه می‌بینیم ⁨CQRS⁩ چیست، چطور از یک دیتابیس تا چند فروشگاه تخصصی تکامل پیدا می‌کند، ⁨Projector⁩ها چطور همگام می‌مانند، واقعیت ⁨Eventual Consistency⁩ چیست، و کی واقعاً ارزش پیچیدگی‌اش را دارد.

</div>
-->

---
layout: default
class: sc
section: Starting Point
---

<div class="sc-kicker">Starting Point · Shared Model</div>

# The Default Starting Point: A Shared Model

<div class="sc-lead">One schema · One transactional path · Commands and queries share the same store</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="120" :scale="0.7" label="Client" :labelSize="12" />
    <ScArrow :x1="120" :y1="120" :x2="220" :y2="120" color="#7dd3fc" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="230" y="70" width="220" height="100" rx="16" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="340" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Order API / Service</text>
    <text x="340" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reads + writes</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="460" :y1="120" :x2="560" :y2="120" color="#f4c14a" :width="2.2" flow />
    <ScGlyph kind="db" :x="660" :y="120" :scale="0.85" label="Single Orders Database" :labelSize="12" />
  </g>
</svg>

<div class="sc-grid-2 mt-1" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.58rem">Commands</div>
    <div class="mt-2" style="font-size:0.88rem; color:#fde68a; font-weight:700">place order · cancel order · update address</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.58rem">Queries</div>
    <div class="mt-2" style="font-size:0.88rem; color:#99f6e4; font-weight:700">order history · product pages · sales dashboard</div>
  </div>
</div>

<div class="mt-2 sc-card good" style="padding:0.55rem 0.9rem; text-align:center">
  <span style="color:#a7f3d0; font-weight:700">Simple, unified schema, single transactional path</span>
</div>

<!--
<div dir="rtl" lang="fa">

نقطه‌ی شروع درست برای بیشتر پروژه‌ها یک مدل داده‌ی مشترک است. کلاینت به ⁨Order API⁩ وصل می‌شود، و هم فرمان‌هایی مثل ثبت سفارش یا لغو، و هم کوئری‌هایی مثل تاریخچه‌ی سفارش یا داشبورد فروش، به همان پایگاه‌داده می‌خورند.

این طراحی تراکنش را ساده نگه می‌دارد، فقط یک اسکما می‌خواهید، و خبری از همگام‌سازی بین فروشگاه‌ها نیست. ولی وقتی نیاز کسب‌وکار رشد می‌کند، همین مدل واحد مجبور می‌شود دو ارباب با خواسته‌های متضاد را همزمان راضی کند—و همین‌جا تنش شروع می‌شود.

</div>
-->

---
layout: default
class: sc
section: Tension
---

<div class="sc-kicker">Write Side vs. Read Side</div>

# Two Forces Pulling in Opposite Directions

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.62rem">Write Side</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem; color:#fde68a">Correctness &amp; Integrity</div>
    <div class="mt-3 sc-list" style="font-size:0.86rem">
      <div class="item">Strict constraints &amp; business rules</div>
      <div class="item">Normalized tables (3NF)</div>
      <div class="item">Transactional safety (ACID)</div>
      <div class="item">Lower request volume</div>
    </div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.62rem">Read Side</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem; color:#99f6e4">Fast Response Times</div>
    <div class="mt-3 sc-list" style="font-size:0.86rem">
      <div class="item">Pre-joined, display-friendly views</div>
      <div class="item">Denormalized &amp; indexed</div>
      <div class="item">Heavy aggregation (dashboards, search)</div>
      <div class="item">Much higher traffic volume</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

بیایید این تنش را باز کنیم. وقتی سفارش ثبت می‌شود باید موجودی را چک کنیم، از فروش بیش از حد جلوگیری کنیم، قوانین قیمت را اعمال کنیم، و پرداخت را ثبت کنیم—پس نرمال‌سازی و قفل‌های سخت‌گیرانه لازم است.

در مقابل، صفحه‌ی تاریخچه‌ی سفارش یا داشبورد ادمین می‌خواهد تصویر محصول، وضعیت ارسال، جزئیات مشتری و تجمیع‌ها را یک‌جا ببیند. ساختن این نماها در لحظه با جوین چندجدولی زیر ترافیک خواندن بالا، پایگاه‌داده را گرسنه می‌کند و ⁨Lock Contention⁩ می‌سازد. دو سمت سیستم به دو شکل داده‌ی متفاوت نیاز دارند.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Foundations · CQS → CQRS</div>

# The Core Principle: Bertrand Meyer's CQS to CQRS

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:1rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-chip" style="font-size:0.62rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe">CQS · Method Level</div>
    <div class="mt-3" style="font-size:1rem; color:#eaf0f8; font-weight:700; line-height:1.35">
      An operation should either change state or return data, but never both.
    </div>
    <div class="mt-3 muted" style="font-size:0.85rem">Command methods · Query methods</div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.62rem">CQRS · Architectural Level</div>
    <div class="mt-3" style="font-size:1rem; color:#eaf0f8; font-weight:700; line-height:1.35">
      Separate the system model that changes data from the model that serves reads.
    </div>
    <div class="mt-3 muted" style="font-size:0.85rem">Command handlers · Query handlers</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.15s">
    <rect x="60" y="25" width="280" height="60" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="200" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">In-memory method rule</text>
  </g>
  <ScArrow :x1="360" :y1="55" :x2="460" :y2="55" color="#5eead4" :width="2.2" />
  <g class="sc-in" style="--d:.25s">
    <rect x="480" y="25" width="380" height="60" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="670" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">System-level command &amp; query models</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ریشه‌ی ایده‌ی ⁨CQRS⁩ به ⁨Bertrand Meyer⁩ و اصل ⁨Command Query Separation⁩ یا ⁨CQS⁩ برمی‌گردد. در سطح متد، یک عملیات یا باید حالت را عوض کند، یا داده برگرداند—نه هر دو با هم.

⁨CQRS⁩ همین اصل را به سطح معماری سیستم بالا می‌برد: فرمان‌ها ⁨Handler⁩، مدل و قوانین اعتبارسنجی خودشان را دارند؛ کوئری‌ها هم ⁨Handler⁩ و نماهای داده‌ی بهینه‌شده‌ی خودشان را. جدایی از امضای متد شروع می‌شود و به جداسازی مدل سیستم می‌رسد.

</div>
-->

---
layout: default
class: sc
section: Contracts
---

<div class="sc-kicker">Contracts · Commands &amp; Queries</div>

# Defining Commands and Queries

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.9rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-chip bad" style="font-size:0.62rem">Commands · Mutating</div>
    <div class="mt-2" style="font-size:0.95rem; color:#fecaca; font-weight:800">Action-oriented</div>
    <div class="muted mt-1" style="font-size:0.82rem"><code>PlaceOrder</code> · <code>CancelOrder</code></div>
    <div class="mt-3 sc-list" style="font-size:0.82rem">
      <div class="item">Can fail validation or rule checks</div>
      <div class="item">Returns minimal payload (status, ID)</div>
      <div class="item">Needs safety: idempotency keys for retry</div>
    </div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem; border-color:rgba(52,211,153,0.45)">
    <div class="sc-chip good" style="font-size:0.62rem">Queries · Safe</div>
    <div class="mt-2" style="font-size:0.95rem; color:#a7f3d0; font-weight:800">Data retrieval</div>
    <div class="muted mt-1" style="font-size:0.82rem"><code>GetOrderHistory</code> · <code>SearchProducts</code></div>
    <div class="mt-3 sc-list" style="font-size:0.82rem">
      <div class="item">Zero side effects — never mutates state</div>
      <div class="item">No emails, no inventory changes</div>
      <div class="item">Idempotent by definition · safe to cache</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قرارداد هر سمت را دقیق کنیم. ⁨Command⁩ها بیانگر نیت هستند—مثل ⁨PlaceOrder⁩ یا ⁨CancelOrder⁩. ممکن است به‌خاطر کمبود موجودی یا شکست پرداخت رد شوند، و باید از ⁨Idempotency Key⁩ پشتیبانی کنند تا ⁨Retry⁩ شبکه شارژ تکراری نسازد. پاسخ‌شان معمولاً حداقلی است: وضعیت و شناسه.

⁨Query⁩ها فقط داده برمی‌گردانند—مثل ⁨GetOrderHistory⁩ یا ⁨SearchProducts⁩. نباید هیچ ⁨Side Effect⁩ داشته باشند: ده بار صدا زدن یک کوئری نباید موجودیت را عوض کند، ایمیل بفرستد، یا موجودی را کم کند. به‌همین دلیل ذاتاً ⁨Idempotent⁩اند و برای کش تهاجمی امن‌اند. در اسلاید بعد ساده‌ترین شکل معماری این جدایی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Level 1
---

<div class="sc-kicker">Level 1 · Same Database</div>

# Level 1: Separate Code, Single Database

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="400" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="230" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Command Flow</text>
    <rect x="55" y="70" width="140" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="125" y="96" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Commands</text>
    <ScArrow :x1="205" :y1="91" :x2="245" :y2="91" color="#f4c14a" :width="1.8" />
    <rect x="250" y="70" width="150" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="325" y="96" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Command Handlers</text>
    <ScArrow :x1="325" :y1="120" :x2="325" :y2="145" color="#f4c14a" :width="1.8" />
    <rect x="250" y="150" width="150" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="325" y="172" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Domain Logic</text>
    <text x="325" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Normalized Tables</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="490" y="20" width="400" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
    <text x="690" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Query Flow</text>
    <rect x="515" y="70" width="140" height="42" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="585" y="96" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Queries</text>
    <ScArrow :x1="665" :y1="91" :x2="705" :y2="91" color="#5eead4" :width="1.8" />
    <rect x="710" y="70" width="150" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="785" y="96" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Query Handlers</text>
    <ScArrow :x1="785" :y1="120" :x2="785" :y2="145" color="#5eead4" :width="1.8" />
    <rect x="710" y="150" width="150" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="785" y="172" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Direct SQL / Views</text>
    <text x="785" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Bypasses Domain</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="200" y="235" width="520" height="28" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="254" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Same DB · Zero sync lag · Immediate consistency · No brokers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نکته‌ی مهم: ⁨CQRS⁩ از روز اول به دو دیتابیس یا ⁨Kafka⁩ نیاز ندارد. ساده‌ترین و مؤثرترین قدم، جداسازی در سطح کد است.

⁨Command Handler⁩ها قوانین کسب‌وکار را اعمال می‌کنند و جداول نرمال را عوض می‌کنند. ⁨Query Handler⁩ها لایه‌ی دامنه را دور می‌زنند و مستقیم ⁨SQL⁩ سریع می‌زنند یا از ⁨Database View⁩ می‌خوانند. نتیجه‌اش سازگاری فوری است—بدون تأخیر ⁨Eventual Consistency⁩—در حالی که مدل نوشتن از فیلدهای فقط‌نمایشی تمیز می‌ماند. وقتی ترافیک از یک دیتابیس جلو بزند، سطح بعدی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Level 2
---

<div class="sc-kicker">Level 2 · Polyglot Persistence</div>

# Polyglot Persistence: Specialized Read Stores

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="200" height="100" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="140" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PostgreSQL</text>
    <text x="140" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Normalized · ACID</text>
    <text x="140" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business integrity</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="250" :y1="140" :x2="340" :y2="140" color="#7dd3fc" :width="2.2" flow label="Event Stream / CDC" :ly="-14" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="360" y="20" width="220" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="470" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Elasticsearch</text>
    <text x="470" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Full-text product search</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="360" y="110" width="220" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="470" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Document DB</text>
    <text x="470" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Pre-joined order history</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="360" y="200" width="220" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="470" y="228" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Redis</text>
    <text x="470" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Dashboards &amp; counters</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <ScArrow :x1="590" :y1="55" :x2="700" :y2="55" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="590" :y1="145" :x2="700" :y2="145" color="#5eead4" :width="1.8" />
    <ScArrow :x1="590" :y1="235" :x2="700" :y2="235" color="#34d399" :width="1.8" />
    <text x="800" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Search UI</text>
    <text x="800" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Customer App</text>
    <text x="800" y="228" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Ops Dashboard</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قدم تکاملی بعدی وقتی است که ترافیک و تنوع کوئری از یک دیتابیس جلو بزند. سمت نوشتن ⁨PostgreSQL⁩ نرمال و ⁨ACID⁩ را برای یکپارچگی کسب‌وکار نگه می‌دارد.

سمت خواندن موتورهای تخصصی می‌گیرد: ⁨Elasticsearch⁩ برای جستجوی متنی محصول، ⁨Document DB⁩ برای تایم‌لاین ازپیش‌جوین‌شده‌ی مشتری، و ⁨Redis⁩ برای متریک‌های لحظه‌ای. همگام‌سازی از طریق ⁨Event Stream⁩ یا ⁨CDC⁩ انجام می‌شود. خواندن‌ها تبدیل می‌شوند به جستجوی مستقیم کلید-مقدار یا سند—بدون جوین زمان اجرا. حالا ببینیم این نماها چطور از رویداد ساخته می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Projectors
---

<div class="sc-kicker">Synchronization · Projectors</div>

# Event-Driven Projections

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="160" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">1 · PlaceOrder</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="200" :y1="45" :x2="260" :y2="45" color="#f4c14a" :width="2" />
    <rect x="270" y="20" width="220" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="380" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2 · Validate &amp; commit Write DB</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="500" :y1="45" :x2="560" :y2="45" color="#5eead4" :width="2" />
    <rect x="570" y="20" width="200" height="50" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="670" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">3 · OrderPlaced event</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="670" :y1="80" :x2="670" :y2="110" color="#7dd3fc" :width="2" />
    <text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">4 · Specialized Projectors</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="40" y="155" width="260" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="170" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">OrderHistoryProjector</text>
    <text x="170" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:11px">adds pre-formatted order</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="330" y="155" width="260" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">SalesMetricsProjector</text>
    <text x="460" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:11px">increments daily totals</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="620" y="155" width="260" height="70" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="750" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">SearchIndexProjector</text>
    <text x="750" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:11px">decrements available stock</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <rect x="160" y="250" width="600" height="40" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="276" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Independent workers · each view shaped for its UI</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مکانیسم ⁨Projection⁩ را قدم‌به‌قدم ببینیم. کلاینت ⁨PlaceOrder⁩ می‌فرستد. ⁨Command Handler⁩ اعتبارسنجی می‌کند و در ⁨Write DB⁩ کامیت می‌کند. بعد رویداد ⁨OrderPlaced⁩ منتشر می‌شود.

کارگرهای پس‌زمینه‌ی مستقل به‌نام ⁨Projector⁩ این رویداد را مصرف می‌کنند. یکی نمای تاریخچه‌ی سفارش را می‌سازد، یکی مجموع فروش روزانه را زیاد می‌کند، یکی ایندکس جستجو و موجودی را به‌روز می‌کند. چون مستقل‌اند، هر نما دقیقاً برای همان ⁨UI⁩ی که مصرفش می‌کند شکل می‌گیرد. ولی انتشار مطمئن رویداد خودش یک دام دارد—در اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Reliability · Dual-Write</div>

# The Dual-Write Problem &amp; Solutions

<div class="sc-lead rose">What if the DB commits, but the event publisher crashes? <span class="muted">(or vice versa)</span></div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.6rem">Pattern 1 · Transactional Outbox</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.4; color:#d5e0ee">
      Write business state <b style="color:#99f6e4">AND</b> event to an <code>outbox</code> table in the <b style="color:#fde68a">same DB transaction</b>.
    </div>
    <div class="mt-2 muted" style="font-size:0.82rem">Relay worker reads outbox and publishes reliably.</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(125,211,252,0.4)">
    <div class="sc-chip" style="font-size:0.6rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">Pattern 2 · Change Data Capture</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.4; color:#d5e0ee">
      Tool (e.g. <b style="color:#bae6fd">Debezium</b>) reads DB commit logs directly and creates event streams.
    </div>
    <div class="mt-2 muted" style="font-size:0.82rem">No application-level second write to a broker.</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.15s">
    <rect x="40" y="20" width="240" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="160" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Unsafe split write</text>
  </g>
  <ScArrow :x1="300" :y1="47" :x2="380" :y2="47" color="#5eead4" :width="2" />
  <g class="sc-in" style="--d:.25s">
    <rect x="400" y="20" width="220" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="510" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Outbox · same TX</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="660" y="20" width="220" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="770" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">CDC · commit logs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دام کلاسیک سیستم‌های توزیع‌شده: ⁨Dual-Write⁩. اگر پایگاه‌داده را به‌روز کنید و بعد رویداد را روی ⁨HTTP⁩ یا ⁨TCP⁩ به باس بفرستید، یکی می‌تواند موفق شود و دیگری شکست بخورد—و واگرایی دائمی داده بسازد.

دو راه‌حل صنعتی استاندارد داریم. ⁨Transactional Outbox⁩: رویداد را در همان تراکنش ⁨ACID⁩ کنار موجودیت دامنه در جدول ⁨outbox⁩ می‌نویسید؛ بعد یک ⁨Relay⁩ آن را منتشر می‌کند. ⁨CDC⁩: ابزاری مثل ⁨Debezium⁩ مستقیم از لاگ کامیت پایگاه‌داده جریان رویداد می‌سازد. هر دو اتمی‌بودن تغییر حالت و انتشار رویداد را حفظ می‌کنند—ولی همگام‌سازی همچنان ناهمزمان است.

</div>
-->

---
layout: default
class: sc
section: Eventual Consistency
---

<div class="sc-kicker">Trade-Off · Eventual Consistency</div>

# The Main Trade-Off: Eventual Consistency

<div class="sc-lead">The Read-Your-Own-Writes Problem</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="200" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="140" y="72" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">UpdateShippingAddress</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="250" :y1="67" :x2="320" :y2="67" color="#34d399" :width="2" />
    <rect x="330" y="40" width="160" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="410" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">200 OK · Success</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="500" :y1="67" :x2="580" :y2="67" color="#fb7185" :width="2" dashed />
    <rect x="590" y="40" width="280" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="730" y="72" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Reload → old address shown!</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <line x1="80" y1="160" x2="840" y2="160" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="140" cy="160" r="8" fill="#f4c14a" />
    <text x="140" y="190" text-anchor="middle" fill="#fde68a" style="font-size:11px">Command done</text>
    <circle cx="410" cy="160" r="8" fill="#34d399" />
    <text x="410" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">Response returned</text>
    <circle cx="620" cy="160" r="8" fill="#fb7185" />
    <text x="620" y="190" text-anchor="middle" fill="#fda4af" style="font-size:11px">User reloads</text>
    <circle cx="800" cy="160" r="8" fill="#5eead4" />
    <text x="800" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:11px">Projector done</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <rect x="480" y="210" width="280" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="620" y="240" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Projection lag: ms → seconds</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آزاردهنده‌ترین پیامد ⁨CQRS⁩ برای کاربر و توسعه‌دهنده، ⁨Eventual Consistency⁩ است—مخصوصاً مسئله‌ی کلاسیک ⁨Read-Your-Own-Writes⁩.

کاربر آدرس ارسال را عوض می‌کند و موفقیت می‌گیرد. اگر قبل از پردازش رویداد توسط ⁨Projector⁩ صفحه را رفرش کند، آدرس قدیمی را می‌بیند و فکر می‌کند سیستم آپدیتش را گم کرده. ریشه‌اش تأخیر ⁨Projection⁩ زیر بار است—از چند میلی‌ثانیه تا چند ثانیه. سیستم باید عمداً برای این فاصله طراحی شود. در اسلاید بعد چهار راهکار عملی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Mitigations
---

<div class="sc-kicker">Mitigations · Stale Reads</div>

# Strategies for Read-Your-Own-Writes

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.75rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.58rem">1 · Command Response</div>
    <div class="mt-2" style="font-size:0.88rem; color:#fde68a; font-weight:700; line-height:1.3">Return updated state in the response</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">UI renders the payload — no immediate read query</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.58rem">2 · Optimistic UI</div>
    <div class="mt-2" style="font-size:0.88rem; color:#99f6e4; font-weight:700; line-height:1.3">Update UI on 200 OK</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Best for low-risk profile edits</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem; border-color:rgba(125,211,252,0.4)">
    <div class="sc-chip" style="font-size:0.58rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">3 · Write-Store Routing</div>
    <div class="mt-2" style="font-size:0.88rem; color:#bae6fd; font-weight:700; line-height:1.3">Route that user's reads to Write DB</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Temporary window of a few seconds</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-chip" style="font-size:0.58rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe">4 · Version-Aware Queries</div>
    <div class="mt-2" style="font-size:0.88rem; color:#c7d2fe; font-weight:700; line-height:1.3">Return <code>version: 42</code></div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Client waits or shows “syncing” until read model ≥ v42</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

راه‌حل‌های مهندسی عملی برای این فاصله را مرور کنیم. برگرداندن حالت به‌روز در پاسخ فرمان، به فرانت‌اند اجازه می‌دهد کش محلی را فوراً آپدیت کند بدون کوئری خواندن فوری.

⁨Optimistic UI⁩ برای ویرایش‌های کم‌ریسک پروفایل خوب است. برای جریان‌های حساس، مسیریابی موقت خواندن همان کاربر به ⁨Write DB⁩ برای چند ثانیه، یا پاس‌دادن شماره‌ی نسخه—مثلاً ⁨version: 42⁩—و صبر یا نشان‌دادن «در حال همگام‌سازی» تا مدل خواندن به همان نسخه برسد، تضمین می‌کند کاربر حالت کهنه نبیند. حالا به خود ⁨Projector⁩ها برگردیم: باید مقاوم باشند.

</div>
-->

---
layout: default
class: sc
section: Resilience
---

<div class="sc-kicker">Operations · Resilient Projectors</div>

# Designing Resilient Projectors

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Idempotency</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Same event → identical state (<code>status = shipped</code>, not blind increments)</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Checkpoints</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Track last-processed offset / event ID · resume after restarts</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Dead-Letter Queues</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Isolate poison-pill events so they don't halt the pipeline</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Disposable Read Models</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Drop corrupted views · replay historical events · rebuild anytime</div>
  </div>
</div>

<div class="mt-3 sc-card bad" style="padding:0.75rem 1rem; text-align:center">
  <span style="color:#fecaca; font-weight:800">Golden Rule:</span>
  <span style="color:#eaf0f8"> Rebuilding projections must NEVER re-trigger external side effects</span>
  <span class="muted"> — no duplicate emails or charges</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Projector⁩ها باید عملیاتی مقاوم داشته باشند. چون صف‌های توزیع‌شده معمولاً ⁨At-Least-Once⁩ هستند، باید ⁨Idempotent⁩ باشند: اعمال دوباره‌ی همان رویداد باید حالت یکسان بسازد—مثلاً ⁨status = shipped⁩، نه افزایش کور شمارنده.

باید ⁨Checkpoint⁩ داشته باشند تا بعد از ری‌استارت از همان ⁨Offset⁩ ادامه دهند، و رویدادهای مسموم را به ⁨DLQ⁩ بفرستند تا کل پایپ‌لاین نایستد. یکی از قوی‌ترین قابلیت‌های ⁨CQRS⁩ این است که مدل‌های خواندن کاملاً دورریختنی‌اند: اگر باگ اسکما خورد، جدول را بیندازید، کد ⁨Projector⁩ را درست کنید، و رویدادهای تاریخی را دوباره پخش کنید. قانون طلایی: بازسازی هرگز نباید ایمیل یا شارژ تکراری بسازد.

</div>
-->

---
layout: default
class: sc
section: Event Sourcing
---

<div class="sc-kicker">Clarification · Related Patterns</div>

# CQRS ≠ Event Sourcing

<table class="sc-table mt-2" style="font-size:0.82rem">
<thead>
<tr>
<th style="width:28%">Pattern</th>
<th>What it does</th>
<th style="width:32%">Key point</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a">CQRS</td>
<td>Segregates write model from read model</td>
<td style="color:#a7f3d0">Can use standard relational tables on the write side</td>
</tr>
<tr>
<td style="color:#bae6fd">Event Sourcing</td>
<td>Stores every change as an append-only sequence of immutable events</td>
<td style="color:#fda4af">Current snapshots are not the primary source of truth</td>
</tr>
</tbody>
</table>

<div class="mt-3 sc-card" style="padding:0.85rem 1.1rem; text-align:center; border-color:rgba(94,234,212,0.4)">
  <div style="font-size:0.95rem; color:#99f6e4; font-weight:700">Why they combine</div>
  <div class="mt-2 muted" style="font-size:0.88rem">Event Sourcing naturally needs CQRS — querying a raw event log for screen displays is too slow</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.15s">
    <rect x="80" y="10" width="280" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="220" y="40" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">CQRS without ES ✓</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="420" y="10" width="420" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="630" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">ES almost always needs CQRS ✓</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک سوءتفاهم رایج صنعت را روشن کنیم: خیلی‌ها فکر می‌کنند ⁨CQRS⁩ یعنی ⁨Event Sourcing⁩. این دو الگوی متمایزند.

می‌توانید ⁨CQRS⁩ را با جداول معمولی ⁨PostgreSQL⁩ برای نوشتن و ⁨View⁩ یا ⁨Redis⁩ برای خواندن پیاده کنید—بدون لاگ رویداد به‌عنوان منبع حقیقت. ولی اگر ⁨Event Sourcing⁩ را بپذیرید، تقریباً مجبورید ⁨CQRS⁩ داشته باشید؛ چون برای نشان‌دادن موجودی حساب، جوین روی پانصد رویداد خام غیرممکن‌کُند است. ⁨CQRS⁩ بدون ⁨ES⁩ ممکن است؛ ⁨ES⁩ بدون ⁨CQRS⁩ تقریباً نه.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Trade-Offs · Complexity Tax</div>

# The Overhead &amp; Complexity Tax

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Multiple Schemas &amp; Models</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Duplicate structures · continuous mapping logic</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fda4af">Infrastructure Footprint</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Brokers · projectors · multiple DB clusters · monitoring</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Schema Evolution</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Coordinated migrations across write tables, events, and projection stores</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Debugging Friction</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Tracing corruption across handlers, queues, and projectors</div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.75rem 1rem; text-align:center; border-color:rgba(251,113,133,0.35)">
  <span style="color:#fecaca; font-weight:700">Data Privacy &amp; Security:</span>
  <span class="muted"> Sensitive data duplicated across caches and search engines needs identical GDPR / deletion policies</span>
</div>

<!--
<div dir="rtl" lang="fa">

واقع‌گرایی مهندسی لازم است. ⁨CQRS⁩ پیچیدگی جدی می‌آورد: چند اسکمای داده، نگاشت مداوم، مدیریت ⁨Broker⁩، مانیتورینگ ⁨Projector⁩، و مهاجرت هماهنگ بین جداول نوشتن، رویدادها و فروشگاه‌های خواندن.

دیباگ از ⁨Stack Trace⁩ ساده به ردیابی ناهمزمان توزیع‌شده تبدیل می‌شود. و تکرار داده‌ی مشتری در موتورهای جستجو و کش، کنترل دسترسی و الزامات حذف ⁨GDPR⁩ را پیچیده‌تر می‌کند. مقیاس‌پذیری معماری را با هزینه‌ی نگهداری عملیاتی بسنجید—نه فقط با دیاگرام زیبا.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Anti-Patterns · Common Traps</div>

# Common Pitfalls to Avoid

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.58rem">Pitfall 1</div>
    <div class="mt-2" style="font-size:0.92rem; color:#fecaca; font-weight:800; line-height:1.3">CQRS as a Blanket Architecture</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Applying it to basic CRUD that only does simple lookups</div>
    <div class="mt-3" style="font-size:0.82rem; color:#a7f3d0; font-weight:700">Use only where read/write friction is real</div>
  </div>
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.58rem">Pitfall 2</div>
    <div class="mt-2" style="font-size:0.92rem; color:#fecaca; font-weight:800; line-height:1.3">Jumping Prematurely to Separate DBs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Brokers and NoSQL before proving write DB saturation</div>
    <div class="mt-3" style="font-size:0.82rem; color:#a7f3d0; font-weight:700">Start with code separation + views</div>
  </div>
  <div class="sc-card bad" style="padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.58rem">Pitfall 3</div>
    <div class="mt-2" style="font-size:0.92rem; color:#fecaca; font-weight:800; line-height:1.3">Business Logic in Projectors</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Projectors transform data into views — never validate or price</div>
    <div class="mt-3" style="font-size:0.82rem; color:#a7f3d0; font-weight:700">Keep projectors dumb</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

از تله‌های رایج دوری کنید. بزرگ‌ترین اشتباه، اعمال ⁨CQRS⁩ روی کل سیستم است وقتی فقط دو تا از سی فیچر واقعاً از اصطکاک خواندن/نوشتن رنج می‌برند.

تله‌ی دوم پریدن زودهنگام به زیرساخت توزیع‌شده با چند دیتابیس است، در حالی که یک دیتابیس با جداسازی تمیز فرمان/کوئری یا ⁨Database View⁩ گلوگاه را حل می‌کرد. و سوم: ⁨Projector⁩ها را احمق نگه دارید—فقط نما می‌سازند؛ هرگز تصمیم کسب‌وکار، اعتبارسنجی یا قیمت‌گذاری نگیرند. حالا با چارچوب تصمیم جمع‌بندی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Framework · Wrap-Up</div>

# When to Adopt CQRS

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Strong Fit</div>
    <div class="mt-3 sc-list pros" style="font-size:0.84rem">
      <div class="item">Asymmetric traffic (100x reads vs. writes)</div>
      <div class="item">Complex write logic · high-speed customized reads</div>
      <div class="item">Diverse client views (Mobile, Partner APIs, BI)</div>
      <div class="item">Paired with Event Sourcing</div>
    </div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Poor Fit</div>
    <div class="mt-3 sc-list" style="font-size:0.84rem">
      <div class="item">Simple CRUD apps</div>
      <div class="item">Uniform access patterns</div>
      <div class="item">Tight-knit small teams</div>
      <div class="item">Prototypes</div>
    </div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.9rem 1.1rem; text-align:center; border-color:rgba(244,193,74,0.45)">
  <div style="font-size:1.05rem; color:#fde68a; font-weight:800">Core Takeaway</div>
  <div class="mt-2" style="font-size:0.95rem; color:#eaf0f8; line-height:1.4">
    Start simple. Separate in code first. Introduce separate stores only when distinct scaling or shaping pressures demand it.
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

معیار ارزیابی را جمع کنیم. اگر اپلیکیشن ⁨CRUD⁩ است، حجم خواندن و نوشتن متقارن است، یا با ایندکس و کش کوئری‌ها را راضی می‌کنید، ⁨CQRS⁩ فقط تحویل را کُند می‌کند.

ولی اگر رقابت سنگین روی نوشتن، اینورینت‌های غنی کسب‌وکار، و مسیرهای خواندن با تجمیع‌های متنوع دارید، ⁨CQRS⁩ جداسازی تمیز و مقیاس نامحدود خواندن می‌دهد. توصیه‌ی عملی پایانی: با یک دیتابیس شروع کنید، فرمان و کوئری را در کد جدا کنید، و فقط وقتی گلوگاه واقعی ظاهر شد فروشگاه ذخیره‌سازی را جدا کنید. ممنون که تا آخر همراه بودید.

</div>
-->
