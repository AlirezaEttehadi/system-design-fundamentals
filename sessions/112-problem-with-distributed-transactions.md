---
theme: default
title: The Problem with Distributed Transactions
info: |
  The Problem with Distributed Transactions — System Design Fundamentals, Session 112.
  A Persian-narrated educational video covering why local success can become global
  failure across independent services, local ACID boundaries, partial commits,
  network partitions, timeout ambiguity, safe retries, consistency trade-offs,
  CAP during partitions, real workflow consequences, coordination limits, recovery
  state, design questions, and the fit of Two-Phase Commit, Three-Phase Commit,
  Saga, and Outbox patterns.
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
  ogTitle: The Problem with Distributed Transactions
  ogDescription: Why local success can become global failure
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 112</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Distributed Workflows</div>
<h1 style="font-size: 2.2rem; line-height: 1.08">The Problem with<br><span style="color:#f4c14a">Distributed Transactions</span></h1>
<div class="mt-4 text-xl muted leading-snug">Why local success can<br>become global failure</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <ScGlyph kind="app" :x="55" :y="70" :scale="0.52" label="Order" :labelSize="12" />
    <ScGlyph kind="app" :x="165" :y="70" :scale="0.52" label="Inventory" :labelSize="12" />
    <ScGlyph kind="app" :x="275" :y="70" :scale="0.52" label="Payment" :labelSize="12" state="hot" />
    <ScGlyph kind="app" :x="385" :y="70" :scale="0.52" label="Shipping" :labelSize="12" state="dim" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="80" :y1="70" :x2="140" :y2="70" color="#5eead4" :width="2.2" />
    <ScArrow :x1="190" :y1="70" :x2="250" :y2="70" color="#5eead4" :width="2.2" />
    <ScArrow :x1="300" :y1="70" :x2="360" :y2="70" color="#fb7185" :width="2.2" dashed />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="150" width="100" height="36" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="90" y="173" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">committed</text>
    <rect x="150" y="150" width="100" height="36" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="200" y="173" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">committed</text>
    <rect x="260" y="150" width="100" height="36" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="310" y="173" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">failed</text>
    <rect x="370" y="150" width="70" height="36" rx="10" fill="rgba(148,163,184,0.1)" stroke="#64748b" stroke-dasharray="4 3" />
    <text x="405" y="173" text-anchor="middle" fill="#94a3b8" style="font-size:11px" font-weight="700">?</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="70" y="230" width="320" height="56" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="230" y="255" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">One business outcome</text>
    <text x="230" y="276" text-anchor="middle" fill="#93a6bd" style="font-size:12px">several independent commits</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و دوازدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨The Problem with Distributed Transactions⁩ است: چرا موفقیت محلی می‌تواند به شکست سراسری تبدیل شود.

در ظاهر، ثبت سفارش ساده به نظر می‌رسد. کاربر یک دکمه می‌زند و انتظار دارد یا کل جریان موفق شود یا هیچ‌چیز نیمه‌کاره نماند. اما پشت همان یک اقدام، چند سرویس مستقل مثل ⁨Order⁩، ⁨Inventory⁩، ⁨Payment⁩ و ⁨Shipping⁩ باید روی یک نتیجه‌ی کسب‌وکار توافق کنند—در حالی که هر کدام پایگاه داده و تصمیم محلی خودش را دارد.

در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم چرا تراکنش محلی داخل یک پایگاه داده با جریان چندسرویسی فرق دارد، ⁨timeout⁩ چه چیزی را پنهان می‌کند، و طراحی باید برای بازیابی فکر کند نه برای ناپدید شدن شکست. بیایید از همان یک اقدام کاربر شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Independent Commits
---

<div class="sc-kicker">One Action</div>

# One User Action, Many Independent Commits

<div class="sc-lead">“Place order” fans out across services — each with its own database.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="55" :y="120" :scale="0.55" label="Place order" :labelSize="12" />
    <ScArrow :x1="85" :y1="120" :x2="145" :y2="120" color="#f4c14a" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScGlyph kind="app" :x="190" :y="55" :scale="0.48" label="Orders" :labelSize="11" />
    <ScGlyph kind="db" :x="190" :y="145" :scale="0.42" label="Orders DB" :labelSize="11" />
    <ScGlyph kind="app" :x="340" :y="55" :scale="0.48" label="Inventory" :labelSize="11" />
    <ScGlyph kind="db" :x="340" :y="145" :scale="0.42" label="Inv DB" :labelSize="11" />
    <ScGlyph kind="app" :x="490" :y="55" :scale="0.48" label="Payments" :labelSize="11" />
    <ScGlyph kind="db" :x="490" :y="145" :scale="0.42" label="Pay DB" :labelSize="11" />
    <ScGlyph kind="app" :x="640" :y="55" :scale="0.48" label="Shipping" :labelSize="11" />
    <ScGlyph kind="db" :x="640" :y="145" :scale="0.42" label="Ship DB" :labelSize="11" />
    <ScGlyph kind="app" :x="790" :y="55" :scale="0.48" label="Notifications" :labelSize="11" />
    <ScGlyph kind="db" :x="790" :y="145" :scale="0.42" label="Notify DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="220" :y1="55" :x2="310" :y2="55" color="#5eead4" :width="2" />
    <ScArrow :x1="370" :y1="55" :x2="460" :y2="55" color="#5eead4" :width="2" />
    <ScArrow :x1="520" :y1="55" :x2="610" :y2="55" color="#5eead4" :width="2" />
    <ScArrow :x1="670" :y1="55" :x2="760" :y2="55" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="160" y="230" width="620" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="470" y="260" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Separate service-owned databases</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کاربر فقط یک کار می‌بیند: ⁨Place order⁩. اما پشت صحنه، مسیر سفارش از چند سرویس رد می‌شود—⁨Orders⁩، ⁨Inventory⁩، ⁨Payments⁩، ⁨Shipping⁩، و ⁨Notifications⁩. نکته‌ی کلیدی این است که هر سرویس پایگاه داده‌ی متعلق به خودش را دارد؛ یعنی چندین ⁨commit⁩ مستقل، نه یک تصمیم واحد.

این تضاد را نگه دارید: از دید کاربر یک اقدام، از دید سیستم چند مالکیت داده و چند مرز تراکنش. سؤال بعدی این است که اگر فقط بعضی از این عملیات‌ها موفق شوند چه می‌شود؟ برای فهمیدن آن، اول باید ببینیم داخل یک پایگاه داده‌ی واحد، تراکنش محلی چه قدرتی دارد.

</div>
-->

---
layout: default
class: sc
section: Local Transaction
---

<div class="sc-kicker">Local Boundary</div>

# A Local Transaction Has One Decision-Maker

<div class="sc-lead">One database · one transaction manager · one all-or-none decision.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem; align-items:stretch">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; font-family:var(--slidev-font-mono); font-size:0.95rem; line-height:1.55">
    <div style="color:#99f6e4">BEGIN TRANSACTION</div>
    <div style="color:#d5e0ee">INSERT INTO orders (...)</div>
    <div style="color:#d5e0ee">UPDATE inventory SET quantity = quantity - 1</div>
    <div style="color:#d5e0ee">INSERT INTO payments (...)</div>
    <div style="color:#a7f3d0; font-weight:700">COMMIT</div>
    <div style="color:#93a6bd; margin-top:0.35rem">— or —</div>
    <div style="color:#fecaca; font-weight:700">ROLLBACK</div>
  </div>
  <svg viewBox="0 0 420 250" class="sc-svg sc-in" style="--d:.18s">
    <rect x="30" y="20" width="360" height="210" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="210" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">ONE DATABASE</text>
    <rect x="70" y="75" width="280" height="120" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <text x="210" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Transaction boundary</text>
    <text x="210" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">orders · inventory · payments</text>
    <text x="210" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one manager decides</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

داخل یک پایگاه داده‌ی واحد، همه‌ی این تغییرات می‌توانند داخل یک مرز تراکنش باشند. ⁨BEGIN TRANSACTION⁩، چند ⁨INSERT⁩ و ⁨UPDATE⁩، و در پایان یا ⁨COMMIT⁩ یا ⁨ROLLBACK⁩. اینجا یک تصمیم‌گیرنده وجود دارد: مدیر تراکنش همان پایگاه داده.

اگر هر بخشی از کار شکست بخورد، کل مجموعه با هم برمی‌گردد. این دقیقاً همان چیزی است که کاربر از «یا همه یا هیچ» انتظار دارد—ولی فقط تا وقتی که همه‌ی داده‌ها زیر کنترل یک سیستم باشند. در اسلاید بعد می‌بینیم ⁨ACID⁩ همین مرز را توصیف می‌کند.

</div>
-->

---
layout: default
class: sc
section: ACID
---

<div class="sc-kicker">ACID</div>

# ACID Works Within the Database’s Boundary

<div class="sc-lead">One system controls the data — so these guarantees can hold together.</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem; padding:0.08rem 0.55rem">Atomicity</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">All or none</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.55rem">Consistency</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">Rules remain valid</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-chip" style="font-size:0.7rem; padding:0.08rem 0.55rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">Isolation</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">No unsafe half-finished view</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.85rem 1rem">
    <div class="sc-chip good" style="font-size:0.7rem; padding:0.08rem 0.55rem">Durability</div>
    <div class="sc-card-title mt-2" style="font-size:1.15rem">Committed changes survive crashes</div>
  </div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.34s; padding:0.7rem 1rem; text-align:center">
  <span style="color:#99f6e4; font-weight:700">Shared transaction boundary</span>
  <span class="muted" style="margin:0 0.5rem">·</span>
  <span class="muted">possible because one database owns the changes</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨ACID⁩ را در سطح بالا به خاطر بسپارید. ⁨Atomicity⁩ یعنی همه یا هیچ. ⁨Consistency⁩ یعنی قواعد داده بعد از تراکنش معتبر می‌مانند. ⁨Isolation⁩ یعنی دیگران نمای نیمه‌کاره‌ی ناامن نمی‌بینند. ⁨Durability⁩ یعنی بعد از ⁨commit⁩، تغییرات در برابر کرش دوام می‌آورند.

این تضمین‌ها ممکن‌اند چون یک سیستم روی داده‌ها کنترل دارد و می‌تواند مرز مشترک بسازد. وقتی مالکیت داده بین سرویس‌های مستقل پخش شود، همان مرز مشترک دیگر وجود ندارد—و جریان کسب‌وکار می‌تواند شکسته بماند حتی اگر هر سرویس محلی درست عمل کند.

</div>
-->

---
layout: default
class: sc
section: Broken Workflow
---

<div class="sc-kicker">Partial Success</div>

# Independent Services Can Leave a Broken Workflow

<div class="sc-lead">Locally correct decisions can still leave the business incomplete.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="120" :y="60" :scale="0.5" label="Order" :labelSize="12" />
    <ScGlyph kind="db" :x="120" :y="150" :scale="0.45" label="Orders DB" :labelSize="11" />
    <rect x="70" y="210" width="100" height="32" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="120" y="231" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">PENDING · committed</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScGlyph kind="app" :x="420" :y="60" :scale="0.5" label="Inventory" :labelSize="12" />
    <ScGlyph kind="db" :x="420" :y="150" :scale="0.45" label="Inv DB" :labelSize="11" />
    <rect x="370" y="210" width="100" height="32" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="420" y="231" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">reserved · committed</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="app" :x="720" :y="60" :scale="0.5" label="Payment" :labelSize="12" state="hot" />
    <ScGlyph kind="db" :x="720" :y="150" :scale="0.45" label="Pay DB" :labelSize="11" />
    <rect x="670" y="210" width="100" height="32" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="720" y="231" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">charge failed</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="155" :y1="60" :x2="385" :y2="60" color="#5eead4" :width="2.2" />
    <ScArrow :x1="455" :y1="60" :x2="685" :y2="60" color="#fb7185" :width="2.2" dashed />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="180" y="255" width="560" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="rgba(244,193,74,0.45)" />
    <text x="460" y="274" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Order exists · inventory reserved · payment did not complete</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حالا سناریوی واقعی را ببینید. سفارش با وضعیت ⁨PENDING⁩ کامیت شده، موجودی رزرو شده و کامیت شده، اما شارژ مشتری شکست خورده. هر سرویس تصمیم محلی درستی گرفته؛ ولی جریان کسب‌وکار ناقص مانده است.

نکته‌ی حیاتی: پایگاه ⁨Orders⁩ نمی‌تواند پایگاه ⁨Inventory⁩ را ⁨roll back⁩ کند. وقتی سرویس‌ها مستقل کامیت می‌کنند، دیگر یک ⁨rollback⁩ مشترک ندارند. در اسلاید بعد می‌پرسیم اصلاً چرا مالکیت داده را جدا می‌کنیم اگر این‌قدر سخت می‌شود.

</div>
-->

---
layout: default
class: sc
section: Why Split
---

<div class="sc-kicker">Ownership Trade-off</div>

# Why Split Ownership at All?

<div class="sc-lead">A shared database or modular monolith can be simpler — especially early on.</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">One database</div>
    <div class="sc-card-sub mt-2">Simpler local transactions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Service-owned data</div>
    <div class="sc-card-sub mt-2">Independent ownership · more coordination</div>
  </div>
</div>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.18s; font-size:0.85rem">Independent scaling</div>
  <div class="sc-chip sc-in" style="--d:.22s; font-size:0.85rem">Data ownership</div>
  <div class="sc-chip gold sc-in" style="--d:.26s; font-size:0.85rem">Technology fit</div>
  <div class="sc-chip sc-in" style="--d:.3s; font-size:0.85rem">Fault isolation</div>
  <div class="sc-chip sc-in" style="--d:.34s; font-size:0.85rem">Deployment independence</div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.4s; padding:0.65rem 1rem; text-align:center; border-color:rgba(251,113,133,0.35)">
  <span style="color:#fecaca; font-weight:700">Trade-off:</span>
  <span class="muted"> consistency work moves into application design</span>
</div>

<!--
<div dir="rtl" lang="fa">

جدا کردن مالکیت داده همیشه ضروری نیست. یک پایگاه داده‌ی مشترک یا ⁨modular monolith⁩، به‌خصوص در ابتدای مسیر، می‌تواند ساده‌تر باشد چون تراکنش محلی همانجا کار می‌کند.

دلایل جداسازی واقعی‌اند: مقیاس‌پذیری مستقل، مالکیت داده، تناسب فناوری، جداسازی خطا، و استقلال استقرار. اما بده‌بستان روشن است—کارِ سازگاری از لایه‌ی پایگاه به طراحی اپلیکیشن منتقل می‌شود. حالا ببینیم وقتی جریان وسط راه می‌ایستد، دقیقاً چه شکلی پیدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Halfway
---

<div class="sc-kicker">Timeline</div>

# Partial Commit: The Workflow Stops Halfway

<div class="sc-lead">Early steps did their job — the end-to-end business action did not finish.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="140" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="120" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">1</text>
    <text x="120" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Create Order</text>
    <text x="120" y="145" text-anchor="middle" fill="#34d399" style="font-size:13px" font-weight="700">committed</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="245" y="40" width="200" height="140" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="345" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">2</text>
    <text x="345" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Reserve Inventory</text>
    <text x="345" y="145" text-anchor="middle" fill="#34d399" style="font-size:13px" font-weight="700">committed</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="470" y="40" width="200" height="140" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="570" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">3</text>
    <text x="570" y="110" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Charge Payment</text>
    <text x="570" y="145" text-anchor="middle" fill="#fb7185" style="font-size:13px" font-weight="700">failed</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="695" y="40" width="200" height="140" rx="14" fill="rgba(148,163,184,0.08)" stroke="#64748b" stroke-dasharray="5 4" />
    <text x="795" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">4</text>
    <text x="795" y="110" text-anchor="middle" fill="#94a3b8" style="font-size:14px" font-weight="800">Confirm Order</text>
    <text x="795" y="145" text-anchor="middle" fill="#64748b" style="font-size:13px" font-weight="700">never reached</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <line x1="40" y1="220" x2="880" y2="220" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="120" cy="220" r="8" fill="#34d399" />
    <circle cx="345" cy="220" r="8" fill="#34d399" />
    <circle cx="570" cy="220" r="8" fill="#fb7185" />
    <circle cx="795" cy="220" r="8" fill="#64748b" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

روی محور زمان چهار قدم را ببینید: ایجاد سفارش کامیت شد، رزرو موجودی کامیت شد، شارژ پرداخت شکست خورد، و تأیید سفارش اصلاً نرسید. سرویس‌های اول دقیقاً همان کاری را کردند که ازشان خواسته شد.

مشکل این نیست که «کسی کارش را بلد نبوده»؛ مشکل این است که اقدام سرتاسری کسب‌وکار هنوز کامل نشده. این حالت نیمه‌راه، زمینه‌ی همه‌ی دردسرهای بعدی است—به‌خصوص وقتی شبکه قطع می‌شود و حتی تشخیص وضعیت هم سخت می‌شود.

</div>
-->

---
layout: default
class: sc
section: Partition
---

<div class="sc-kicker">Network</div>

# A Network Partition Separates Participants

<div class="sc-lead">Each side keeps local state — but loses certainty about the other.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="340" height="200" rx="16" fill="rgba(94,234,212,0.07)" stroke="#5eead4" />
    <text x="210" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">ZONE A</text>
    <ScGlyph kind="app" :x="140" :y="120" :scale="0.55" label="Order Service" :labelSize="12" />
    <ScGlyph kind="db" :x="280" :y="120" :scale="0.5" label="Orders DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="540" y="30" width="340" height="200" rx="16" fill="rgba(165,180,252,0.07)" stroke="#a5b4fc" />
    <text x="710" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">ZONE B</text>
    <ScGlyph kind="app" :x="640" :y="120" :scale="0.55" label="Payment Service" :labelSize="12" />
    <ScGlyph kind="db" :x="780" :y="120" :scale="0.5" label="Pay DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <line x1="400" y1="130" x2="520" y2="130" stroke="#fb7185" stroke-width="3" stroke-dasharray="8 6" />
    <text x="460" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Network partition</text>
    <text x="460" y="165" text-anchor="middle" fill="#fda4af" style="font-size:12px">link broken</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="120" y="250" width="680" height="28" rx="8" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="269" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Caller may not know: down · slow · isolated · or still working</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Network partition⁩ ارتباط بین شرکت‌کنندگان را قطع می‌کند. سرویس سفارش و سرویس پرداخت هر کدام وضعیت محلی خودشان را دارند، اما دیگر نمی‌توانند مطمئن باشند طرف مقابل زنده است، کند است، جدا افتاده، یا هنوز دارد کار می‌کند.

از دست رفتن ارتباط، عدم‌قطعیت می‌سازد—حتی اگر هر سرویس و پایگاه‌اش سالم باشد. فراخواننده فقط سکوت یا خطا می‌بیند. اسلاید بعد این سکوت را دقیق‌تر باز می‌کند: ⁨timeout⁩ یعنی چه؟

</div>
-->

---
layout: default
class: sc
section: Timeout
---

<div class="sc-kicker">Ambiguity</div>

# A Timeout Is an Unknown Outcome

<div class="sc-lead">Stopping the wait proves nothing about what the remote side did.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="180" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="130" y="142" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Payment request</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="235" :y1="135" :x2="320" :y2="135" color="#f4c14a" :width="2.4" />
    <rect x="330" y="100" width="160" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="410" y="142" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Timeout</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="505" :y1="135" :x2="560" :y2="70" color="#93a6bd" :width="2" />
    <ScArrow :x1="505" :y1="135" :x2="560" :y2="135" color="#93a6bd" :width="2" />
    <ScArrow :x1="505" :y1="135" :x2="560" :y2="200" color="#93a6bd" :width="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="570" y="30" width="310" height="55" rx="12" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
    <text x="725" y="63" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">Request never arrived</text>
    <rect x="570" y="105" width="310" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="725" y="138" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Service processed it</text>
    <rect x="570" y="180" width="310" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="725" y="213" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Response was lost</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <text x="410" y="260" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">What might have happened? → Unknown</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Timeout⁩ فقط یعنی فراخواننده دیگر منتظر نماند. ثابت نمی‌کند عملیات راه دور شکست خورده، هرگز نرسیده، یا اصلاً اجرا نشده. ممکن است درخواست نرسیده باشد، سرویس پردازش کرده باشد، یا پاسخ در راه گم شده باشد.

این سه حالت از بیرون یک شکل دارند: سکوت. اگر بعد از ⁨timeout⁩ بدون محافظت دوباره تلاش کنید، در یکی از این حالت‌ها خطر جدی دارید. اسلاید بعد دقیقاً همین جدول را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Retry
---

<div class="sc-kicker">Retries</div>

# Retrying Needs Protection

<div class="sc-lead">The same retry can be safe in one case — and double-charge in another.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1rem">
  <thead>
    <tr>
      <th>What happened</th>
      <th>Customer state</th>
      <th>Retry?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Never arrived</td>
      <td>Not charged</td>
      <td style="color:#a7f3d0; font-weight:700">Retry safe</td>
    </tr>
    <tr>
      <td>Failed before commit</td>
      <td>Not charged</td>
      <td style="color:#a7f3d0; font-weight:700">Usually safe</td>
    </tr>
    <tr style="background:rgba(251,113,133,0.08)">
      <td style="color:#fecaca">Succeeded; response lost</td>
      <td style="color:#fecaca">Charged</td>
      <td style="color:#fecaca; font-weight:700">May double-charge</td>
    </tr>
  </tbody>
</table>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.18s; font-size:0.82rem">Idempotency keys</div>
  <div class="sc-chip gold sc-in" style="--d:.22s; font-size:0.82rem">Saved request records</div>
  <div class="sc-chip sc-in" style="--d:.26s; font-size:0.82rem">Unique constraints</div>
  <div class="sc-chip sc-in" style="--d:.3s; font-size:0.82rem">Reconciliation jobs</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Retry⁩ لازم است، چون بدون تلاش مجدد خیلی از خطاهای گذرا بازیابی نمی‌شوند. اما تلاش مجدد بدون محافظت می‌تواند یک عملیات موفق را تکرار کند.

اگر درخواست هرگز نرسیده، مشتری شارژ نشده و ⁨retry⁩ امن است. اگر قبل از ⁨commit⁩ شکست خورده، معمولاً امن است. اما اگر عملیات موفق شده و فقط پاسخ گم شده، مشتری از قبل شارژ شده—و ⁨retry⁩ ممکن است دوبار شارژ کند.

سیستم‌های واقعی از ⁨Idempotency keys⁩، ثبت درخواست‌های ذخیره‌شده، ⁨Unique constraints⁩، و ⁨Reconciliation jobs⁩ استفاده می‌کنند. جزئیات پیاده‌سازی را اینجا باز نمی‌کنیم؛ پیام این است که ⁨retry⁩ بدون این محافظت‌ها خطرناک است. کرش سرویس هم می‌تواند از بیرون شبیه همین ابهام باشد.

</div>
-->

---
layout: default
class: sc
section: Crash
---

<div class="sc-kicker">Crash Timing</div>

# A Service Crash Can Look the Same from Outside

<div class="sc-lead">Silence does not reveal whether the local transaction committed.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="120" :y="80" :scale="0.55" label="Payment Service" :labelSize="12" />
    <ScGlyph kind="db" :x="120" :y="190" :scale="0.5" label="Payment DB" :labelSize="12" />
    <ScArrow :x1="120" :y1="115" :x2="120" :y2="155" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="220" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="2" />
    <text x="550" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">TRANSACTION TIMELINE</text>
    <circle cx="360" cy="80" r="7" fill="#f4c14a" />
    <text x="360" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px">work</text>
    <circle cx="560" cy="80" r="7" fill="#34d399" />
    <text x="560" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">COMMIT</text>
    <circle cx="760" cy="80" r="7" fill="#a5b4fc" />
    <text x="760" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:12px">response</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="250" y="145" width="280" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="390" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Crash before COMMIT</text>
    <text x="390" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local transaction rolls back</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="560" y="145" width="300" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="710" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Crash after COMMIT</text>
    <text x="710" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">before response · caller may time out</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

با مثال پرداخت دو حالت را جدا کنید. اگر سرویس قبل از ⁨COMMIT⁩ کرش کند، تراکنش محلی برمی‌گردد و مشتری شارژ نشده. اگر بعد از ⁨COMMIT⁩ و قبل از ارسال پاسخ کرش کند، شارژ انجام شده ولی فراخواننده ممکن است ⁨timeout⁩ ببیند.

از بیرون، هر دو می‌توانند سکوت به نظر برسند. فراخواننده فقط از روی سکوت یا ⁨timeout⁩ نمی‌تواند بفهمد وضعیت کامیت‌شده چیست. همین ابهام به انتخاب بین سازگاری قوی و سازگاری نهایی گره می‌خورد—که در اسلاید بعد مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Trade-offs</div>

# Strong and Eventual Consistency Make Different Trade-offs

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.06rem 0.5rem">Strong consistency</div>
    <div class="mt-3" style="font-size:0.98rem; line-height:1.45; color:#d5e0ee">Reads return the latest committed value</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.45; color:#d5e0ee">Coordination before confirmation or serving a read</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#fde68a">More latency · lower availability when required participants cannot communicate</div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3">
      <rect x="20" y="15" width="90" height="40" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <text x="65" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Write v2</text>
      <ScArrow :x1="120" :y1="35" :x2="170" :y2="35" color="#5eead4" :width="2" />
      <rect x="180" y="15" width="150" height="40" rx="8" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
      <text x="255" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Read → v2</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.06rem 0.5rem">Eventual consistency</div>
    <div class="mt-3" style="font-size:0.98rem; line-height:1.45; color:#d5e0ee">Temporary disagreement</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.45; color:#d5e0ee">Replicas/services catch up if updates stop and messages are delivered</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#fde68a">Lower latency · better availability · app handles intermediate states</div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3">
      <rect x="20" y="15" width="90" height="40" rx="8" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="65" y="40" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Write v2</text>
      <ScArrow :x1="120" :y1="35" :x2="170" :y2="35" color="#f4c14a" :width="2" dashed />
      <rect x="180" y="15" width="150" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
      <text x="255" y="40" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Read → stale v1</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Strong consistency⁩ یعنی خواندن آخرین مقدار کامیت‌شده را برمی‌گرداند، و معمولاً قبل از تأیید نوشتن یا قبل از سرو کردن خواندن، هماهنگی لازم است. هزینه‌اش تأخیر بیشتر و در دسترس‌بودن کمتر است وقتی شرکت‌کنندگان لازم نتوانند حرف بزنند.

⁨Eventual consistency⁩ اختلاف موقت را می‌پذیرد. اگر به‌روزرسانی‌ها متوقف شوند و پیام‌ها برسد، ⁨replica⁩ها یا سرویس‌ها هم‌گرا می‌شوند. تأخیر کمتر و در دسترس‌بودن بهتر می‌گیرید، ولی اپلیکیشن باید وضعیت‌های میانی را تحمل و مدیریت کند. ⁨CAP⁩ همین انتخاب را هنگام پارتیشن تیزتر می‌کند.

</div>
-->

---
layout: default
class: sc
section: CAP
---

<div class="sc-kicker">CAP</div>

# CAP: Choose What to Preserve During a Partition

<div class="sc-lead">During a network partition, you cannot always keep both a consistent answer and an available answer.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="300" y="20" width="320" height="70" rx="16" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="62" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Network partition</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="380" :y1="100" :x2="220" :y2="140" color="#5eead4" :width="2.2" />
    <ScArrow :x1="540" :y1="100" :x2="700" :y2="140" color="#f4c14a" :width="2.2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="40" y="150" width="360" height="100" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="220" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Preserve consistency</text>
    <text x="220" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Reject or delay some operations</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="520" y="150" width="360" height="100" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="700" y="190" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Preserve availability</text>
    <text x="700" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Accept operations that may conflict</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨CAP⁩ اینجا به‌صورت یک انتخاب عملی هنگام پارتیشن مطرح می‌شود: سیستم نمی‌تواند همیشه هم پاسخ سازگار بدهد و هم در دسترس بماند. یا سازگاری را حفظ می‌کنید و بعضی عملیات را رد یا دیر می‌کنید، یا در دسترس‌بودن را حفظ می‌کنید و عملیاتی را می‌پذیرید که ممکن است تعارض بسازند.

پارتیشن بخشی از کار کردن سیستم‌های توزیع‌شده است، نه غافلگیری‌ای که بشود نادیده گرفت. این انتخاب بعداً در پیامدهای واقعی دیده می‌شود: شارژ تکراری، سفارش مبهم، موجودی گیرکرده، و تصمیم‌های متعارض.

</div>
-->

---
layout: default
class: sc
section: Impact
---

<div class="sc-kicker">Customer Impact</div>

# Real Consequences: Duplicate Charges and Unclear Orders

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.65rem; padding:0.05rem 0.45rem">Double charge</div>
    <svg viewBox="0 0 380 150" class="sc-svg mt-3">
      <text x="20" y="28" fill="#fecaca" style="font-size:12px" font-weight="700">1. Payment succeeds</text>
      <text x="20" y="58" fill="#fda4af" style="font-size:12px" font-weight="700">2. Response is lost</text>
      <text x="20" y="88" fill="#fde68a" style="font-size:12px" font-weight="700">3. Caller retries</text>
      <text x="20" y="118" fill="#fb7185" style="font-size:13px" font-weight="800">4. Payment charged again</text>
      <circle cx="340" cy="75" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
      <text x="340" y="80" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">$$</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.05rem 0.45rem">Unconfirmed order</div>
    <svg viewBox="0 0 380 150" class="sc-svg mt-3">
      <text x="20" y="28" fill="#fde68a" style="font-size:12px" font-weight="700">1. Payment captured</text>
      <text x="20" y="58" fill="#fda4af" style="font-size:12px" font-weight="700">2. Order confirmation fails</text>
      <text x="20" y="88" fill="#93a6bd" style="font-size:12px" font-weight="700">3. Order stays PENDING</text>
      <text x="20" y="118" fill="#f4c14a" style="font-size:13px" font-weight="800">or lacks payment reference</text>
      <rect x="290" y="45" width="70" height="60" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="325" y="80" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">?</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ابهام پیامد مشتری دارد. در شارژ تکراری: پرداخت موفق می‌شود، پاسخ گم می‌شود، فراخواننده دوباره تلاش می‌کند، و مشتری دوباره شارژ می‌شود. در سفارش تأییدنشده: پول گرفته شده، اما تأیید سفارش شکست می‌خورد و سفارش ⁨PENDING⁩ می‌ماند یا ارجاع پرداخت ندارد.

توجه کنید که بعد از ⁨commit⁩ موفق، «برگرداندن» دیگر ⁨rollback⁩ مشترک نیست؛ یک اقدام کسب‌وکار جدید است—مثل لغو، آزاد کردن رزرو، باطل کردن مجوز، یا بازپرداخت. اسلاید بعد دو پیامد دیگر را نشان می‌دهد: موجودی یتیم و تصمیم‌های متعارض.

</div>
-->

---
layout: default
class: sc
section: Conflicts
---

<div class="sc-kicker">Inventory Impact</div>

# Real Consequences: Reserved Stock and Conflicting Decisions

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(216,180,254,0.45)">
    <div class="sc-chip" style="font-size:0.65rem; padding:0.05rem 0.45rem; border-color:rgba(216,180,254,0.5); color:#e9d5ff">Orphaned reservation</div>
    <svg viewBox="0 0 380 155" class="sc-svg mt-2">
      <text x="10" y="28" fill="#e9d5ff" style="font-size:12px" font-weight="700">1. Inventory reserved</text>
      <text x="10" y="56" fill="#fda4af" style="font-size:12px" font-weight="700">2. Payment declined</text>
      <text x="10" y="84" fill="#93a6bd" style="font-size:12px" font-weight="700">3. Release step never runs</text>
      <text x="10" y="118" fill="#d8b4fe" style="font-size:13px" font-weight="800">Items unavailable until cleanup</text>
      <rect x="250" y="30" width="110" height="90" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
      <text x="305" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">stock</text>
      <text x="305" y="95" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="700">held</text>
    </svg>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.65rem; padding:0.05rem 0.45rem">Conflicting decisions</div>
    <svg viewBox="0 0 380 155" class="sc-svg mt-2">
      <rect x="10" y="20" width="160" height="70" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <text x="90" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Workflow A</text>
      <text x="90" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sees last item</text>
      <rect x="210" y="20" width="160" height="70" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
      <text x="290" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Workflow B</text>
      <text x="290" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sees last item</text>
      <text x="190" y="125" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Both reserve &amp; pay · only one can fulfill</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رزرو یتیم وقتی رخ می‌دهد که موجودی رزرو شده، پرداخت رد شده، و قدم آزادسازی هرگز اجرا نشده؛ تا زمان ⁨cleanup⁩ کالا در دسترس به نظر نمی‌رسد. تصمیم‌های متعارض وقتی پیش می‌آید که دو جریان، آخرین قلم را موجود ببینند، هر دو رزرو و پرداخت کنند، ولی فقط یکی قابل تحویل است.

بازیابی ناقص و تصمیم‌های محلی بر اساس اطلاعات کهنه، هر دو از نبود مرز تراکنش مشترک می‌آیند. حالا یک قدم عقب‌تر برویم: چرا اصلاً هماهنگی بین سرویس‌ها مثل فراخوانی تابع داخل یک فرایند نیست؟

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Coordination</div>

# No Shared Memory: Services Coordinate Through Messages

<div class="sc-lead">No shared local variables, process memory, or database locks across services.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="120" :y="120" :scale="0.6" label="Service A" :labelSize="13" />
    <ScGlyph kind="app" :x="800" :y="120" :scale="0.6" label="Service B" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <path d="M180 90 C360 20, 560 20, 740 90" stroke="#5eead4" stroke-width="2" fill="none" stroke-dasharray="6 5" />
    <text x="460" y="35" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">delayed</text>
    <path d="M180 120 C400 120, 520 120, 740 120" stroke="#fb7185" stroke-width="2" fill="none" stroke-dasharray="2 8" />
    <text x="460" y="145" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">lost</text>
    <path d="M180 150 C360 210, 560 210, 740 150" stroke="#f4c14a" stroke-width="2" fill="none" />
    <text x="360" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">duplicated</text>
    <text x="600" y="205" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">reordered</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="160" y="230" width="600" height="32" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="251" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Messages may arrive after the caller gives up</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرویس‌ها حافظه‌ی محلی مشترک، متغیر مشترک، یا قفل پایگاه داده‌ی مشترک ندارند. هماهنگی از طریق پیام انجام می‌شود—و پیام‌ها می‌توانند دیر برسند، گم شوند، تکراری شوند، جابه‌جا شوند، یا حتی بعد از اینکه فراخواننده دست از انتظار کشیده برسد.

به همین دلیل فراخوانی بین سرویس‌ها مثل فراخوانی تابع داخل یک فرایند نیست. محدودیت‌های ارتباطی، خودِ طراحی بازیابی را شکل می‌دهند. اسلاید بعد یک محدودیت هم‌خانواده را می‌گوید: آشکارساز شکست کامل وجود ندارد.

</div>
-->

---
layout: default
class: sc
section: Failure Detector
---

<div class="sc-kicker">Observation Limits</div>

# No Perfect Failure Detector

<div class="sc-lead">No response does not tell you why — timeouts are useful tools, not proof of failure.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="140" :y="130" :scale="0.6" label="Caller" :labelSize="13" />
    <text x="140" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">waiting…</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="185" :y1="130" :x2="320" :y2="130" color="#f4c14a" :width="2.4" dashed />
    <rect x="340" y="100" width="160" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="420" y="136" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Timeout</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="560" y="20" width="320" height="48" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="720" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Crashed</text>
    <rect x="560" y="80" width="320" height="48" rx="10" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
    <text x="720" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">Paused</text>
    <rect x="560" y="140" width="320" height="48" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Network trouble</text>
    <rect x="560" y="200" width="320" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="230" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Work completed; response lost</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نبود پاسخ نمی‌گوید چرا. ممکن است سرویس کرش کرده، مکث کرده، شبکه مشکل دارد، یا کار تمام شده و فقط پاسخ گم شده باشد. مشاهده‌ی بیرونی نمی‌تواند این‌ها را قابل‌اطمینان از هم جدا کند.

پس ⁨timeout⁩ ابزار مفیدی برای محدود کردن انتظار است، نه مدرک شکست. طراحی ⁨retry⁩ و بازیابی باید با همین ابهام زندگی کند—نه با فرض اینکه سکوت یعنی «حتماً انجام نشده». محدودیت بعدی ساعت سراسری قابل‌اعتماد است.

</div>
-->

---
layout: default
class: sc
section: Clocks
---

<div class="sc-kicker">Time</div>

# No Reliable Global Clock

<div class="sc-lead">Timestamps help — but are not a perfect global ordering source.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="240" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Service 1</text>
    <text x="160" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700" font-family="var(--slidev-font-mono)">10:00:00.000</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="340" y="40" width="240" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Service 2</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700" font-family="var(--slidev-font-mono)">10:00:00.003</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="640" y="40" width="240" height="140" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="760" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Service 3</text>
    <text x="760" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700" font-family="var(--slidev-font-mono)">09:59:59.998</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="160" y="210" width="600" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="241" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Which event happened first?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ساعت سرویس‌ها کمی از هم فاصله دارند: یکی ⁨10:00:00.000⁩، یکی چند میلی‌ثانیه جلوتر، یکی کمی عقب‌تر. سؤال ساده است: کدام رویداد زودتر رخ داد؟ فقط با این برچسب‌های زمانی نمی‌توانید ترتیب کامل و بی‌نقص سراسری بسازید.

زمان‌مهرها برای لاگ و بعضی ترتیب‌دهی‌ها یا حل تعارض مفیدند، ولی منبع کامل ترتیب تراکنش بین‌سرویسی نیستند. وقتی توافق سخت است، به وضعیت بازیابی پایدار نیاز دارید—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Recovery State
---

<div class="sc-kicker">Durable State</div>

# Agreement Needs Durable Recovery State

<div class="sc-lead">A coordinator’s request is not enough — participants need recoverable local state.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="340" y="20" width="240" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="62" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Coordinator</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="400" :y1="100" :x2="180" :y2="140" color="#5eead4" :width="2" />
    <ScArrow :x1="460" :y1="100" :x2="460" :y2="140" color="#5eead4" :width="2" />
    <ScArrow :x1="520" :y1="100" :x2="740" :y2="140" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="60" y="150" width="220" height="100" rx="14" fill="rgba(16,27,43,0.92)" stroke="#5eead4" />
    <text x="170" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Participant A</text>
    <text x="170" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">durable local state</text>
    <rect x="350" y="150" width="220" height="100" rx="14" fill="rgba(16,27,43,0.92)" stroke="#5eead4" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Participant B</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">durable local state</text>
    <rect x="640" y="150" width="220" height="100" rx="14" fill="rgba(16,27,43,0.92)" stroke="#5eead4" />
    <text x="750" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Participant C</text>
    <text x="750" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">durable local state</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.3s; font-size:0.82rem">Durable logs</div>
  <div class="sc-chip gold sc-in" style="--d:.34s; font-size:0.82rem">Transaction IDs</div>
  <div class="sc-chip sc-in" style="--d:.38s; font-size:0.82rem">Retries</div>
  <div class="sc-chip sc-in" style="--d:.42s; font-size:0.82rem">Duplicate-message handling</div>
</div>

<!--
<div dir="rtl" lang="fa">

توافق فقط با یک درخواست از ⁨Coordinator⁩ ساخته نمی‌شود. هر شرکت‌کننده به وضعیت محلی قابل‌بازیابی نیاز دارد: ⁨Durable logs⁩، ⁨Transaction IDs⁩، ⁨Retries⁩، و مدیریت پیام تکراری.

سخت‌ترین بخش، بازیابی بعد از کرش در هر نقطه‌ی جریان است. باید بتوانید از هر شکست میان‌راه بلند شوید و بدانید چه چیزی قبلاً قطعی شده. این نیاز، سؤال‌هایی را می‌سازد که هر طراحی عملی باید جواب بدهد—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Design Questions
---

<div class="sc-kicker">Checklist</div>

# Questions a Practical Design Must Answer

<div class="sc-lead">Recovery, duplicates, temporary states, and unavailability are design inputs.</div>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">1</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">Who decides the final outcome?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">2</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">What is saved safely?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">3</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">Are retries safe?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">4</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">What states can users see?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">5</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">How are failures repaired?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.75rem 0.85rem">
    <div style="color:#f4c14a; font-weight:800; font-size:0.85rem">6</div>
    <div class="sc-card-title mt-1" style="font-size:1rem">What can become unavailable?</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این شش سؤال را جدی بگیرید. چه کسی نتیجه‌ی نهایی را تعیین می‌کند؟ چه چیزی به‌صورت پایدار ذخیره می‌شود تا بعد از کرش بازیابی ممکن باشد؟ آیا ⁨retry⁩ امن است یا درخواست تکراری می‌سازد؟

کاربر چه وضعیت‌های موقتی معتبری می‌بیند؟ شکست‌ها چطور تعمیر می‌شوند—با ⁨compensation⁩، ⁨reconciliation⁩، یا بررسی دستی؟ و در مسیر حفظ سازگاری، چه چیزی ممکن است در دسترس نباشد یا منتظر بماند؟ این سؤال‌ها پل می‌زنند به چهار رویکرد رایج که هرکدام fit متفاوتی دارند.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Pattern Map</div>

# Four Approaches, Four Different Fits

<div class="sc-lead">Different trade-offs — none solves every distributed-transaction problem alone.</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Two-Phase Commit</div>
    <div class="sc-card-sub mt-2">All-or-nothing commit · blocking risk</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#c7d2fe">Three-Phase Commit</div>
    <div class="sc-card-sub mt-2">Adds a phase · depends on strict network behavior</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Saga</div>
    <div class="sc-card-sub mt-2">Eventual consistency with compensation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Outbox</div>
    <div class="sc-card-sub mt-2">Reliable event publishing with local transactions</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار رویکرد را مثل نقشه‌ی بده‌بستان ببینید، نه مثل چهار راه جادویی. ⁨Two-Phase Commit⁩ به‌دنبال کامیت همه-یا-هیچ است ولی ریسک مسدود شدن دارد. ⁨Three-Phase Commit⁩ یک فاز اضافه می‌کند و به رفتار شبکه‌ی سخت‌گیرانه‌ای وابسته است.

⁨Saga⁩ سازگاری نهایی با جبران را می‌پذیرد. ⁨Outbox⁩ انتشار رویداد قابل‌اعتماد را با تراکنش محلی گره می‌زند. هیچ‌کدام همزمان اتمی کامل، ایزولاسیون کامل، در دسترس‌بودن بالا، تأخیر کم، و عملیات ساده روی همه‌ی سرویس‌ها را تضمین نمی‌کند. حالا fit و محدودیت ⁨2PC⁩ و ⁨3PC⁩ را دقیق‌تر می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: 2PC & 3PC
---

<div class="sc-kicker">Commit Protocols</div>

# Two-Phase Commit and Three-Phase Commit

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.06rem 0.5rem">Two-Phase Commit</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#99f6e4">Best fit</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.4; color:#d5e0ee">Databases or tightly controlled transactional resources</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#fecaca">Trade-off</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.4; color:#d5e0ee">Participants can block while holding locks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-chip" style="font-size:0.68rem; padding:0.06rem 0.5rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe">Three-Phase Commit</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#c7d2fe">Useful for learning</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.4; color:#d5e0ee">Why distributed commit is hard</div>
    <div class="mt-3" style="font-size:1.05rem; font-weight:700; color:#fde68a">Caveat</div>
    <div class="mt-2" style="font-size:0.98rem; line-height:1.4; color:#d5e0ee">Adds a phase, but relies on network behavior that rarely holds in production</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Two-Phase Commit⁩ بهترین تناسب را با پایگاه‌داده‌ها یا منابع تراکنشی tightly controlled دارد؛ بده‌بستانش این است که شرکت‌کنندگان ممکن است در حالی که قفل نگه داشته‌اند مسدود بمانند.

⁨Three-Phase Commit⁩ بیشتر برای یادگیریِ سختی کامیت توزیع‌شده مفید است: یک فاز اضافه می‌کند، اما به رفتار شبکه‌ای وابسته است که در محیط واقعی به‌ندرت برقرار می‌ماند. جزئیات گام‌به‌گام پروتکل را اینجا اختراع نمی‌کنیم؛ پیام همان fit و caveat است. حالا ⁨Saga⁩ و ⁨Outbox⁩ را جدا می‌کنیم—چون مسئله‌های متفاوتی را حل می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Saga & Outbox
---

<div class="sc-kicker">Workflow vs Publishing</div>

# Saga and Outbox Solve Different Problems

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.06rem 0.5rem">Saga</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#d5e0ee">Long-running business workflows across services</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#fde68a">Higher availability · temporary states and compensation are visible</div>
    <svg viewBox="0 0 380 95" class="sc-svg mt-3">
      <rect x="10" y="20" width="70" height="40" rx="8" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
      <text x="45" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Step</text>
      <text x="90" y="45" fill="#93a6bd" style="font-size:16px">→</text>
      <rect x="110" y="20" width="70" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
      <text x="145" y="45" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Fail</text>
      <text x="190" y="45" fill="#93a6bd" style="font-size:16px">→</text>
      <rect x="210" y="20" width="150" height="40" rx="8" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="285" y="45" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Compensate</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem 1rem; border-color:rgba(52,211,153,0.4)">
    <div class="sc-chip good" style="font-size:0.68rem; padding:0.06rem 0.5rem">Outbox</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#d5e0ee">Reliable event publishing from a service database</div>
    <div class="mt-2" style="font-size:0.95rem; line-height:1.4; color:#a7f3d0">Does not solve the whole business transaction by itself</div>
    <svg viewBox="0 0 380 95" class="sc-svg mt-3">
      <rect x="20" y="15" width="150" height="65" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="95" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Local TX</text>
      <text x="95" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">data + outbox row</text>
      <text x="185" y="50" fill="#93a6bd" style="font-size:16px">→</text>
      <rect x="210" y="15" width="150" height="65" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
      <text x="285" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Publish event</text>
      <text x="285" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">reliably</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Saga⁩ برای جریان‌های کسب‌وکار طولانی بین سرویس‌هاست: در دسترس‌بودن بالاتر می‌گیرید، ولی وضعیت‌های موقت و ⁨compensation⁩ دیده می‌شوند. جبران یعنی اقدام کسب‌وکار جدید—نه ⁨rollback⁩ مشترک پایگاه داده.

⁨Outbox⁩ مسئله‌ی دیگری را حل می‌کند: انتشار قابل‌اعتماد رویداد از پایگاه یک سرویس، هم‌راستا با تراکنش محلی. به‌تنهایی کل تراکنش کسب‌وکار چندسرویسی را حل نمی‌کند. این تمایز مهم است تا الگوی درست را برای مسئله‌ی درست انتخاب کنید. حالا جمع‌بندی نهایی.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Design for Recovery</div>

# Design for Recovery, Not for Failure to Disappear

<div class="sc-lead">Distributed workflows do not behave like one local database transaction.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="10" y="30" width="150" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="85" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Local commits</text>
    <text x="170" y="63" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="195" y="30" width="170" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="280" y="63" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Failure / uncertainty</text>
    <text x="375" y="63" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="400" y="30" width="500" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="650" y="63" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Coordinate · compensate · retry · reconcile</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.45rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.16s; font-size:0.8rem">Independent commits</div>
  <div class="sc-chip sc-in" style="--d:.2s; font-size:0.8rem">Uncertain outcomes</div>
  <div class="sc-chip teal sc-in" style="--d:.24s; font-size:0.8rem">Safe retries</div>
  <div class="sc-chip gold sc-in" style="--d:.28s; font-size:0.8rem">Valid temporary states</div>
  <div class="sc-chip sc-in" style="--d:.32s; font-size:0.8rem">Compensation &amp; reconciliation</div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.4s; padding:0.85rem 1rem; text-align:center; border-color:rgba(244,193,74,0.5)">
  <div style="color:#fde68a; font-size:1.15rem; font-weight:800; line-height:1.35">
    Payment succeeded, but the response was lost.<br />
    What must the system know and do next?
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

درس مرکزی جلسه این است: جریان‌های توزیع‌شده مثل یک تراکنش محلی داخل یک پایگاه داده رفتار نمی‌کنند. کامیت‌های مستقل، پیامدهای نامشخص، ⁨retry⁩ امن، وضعیت‌های موقت معتبر، و مسیرهای ⁨compensation⁩ و ⁨reconciliation⁩ باید طراحی شوند—نه اینکه فرض کنیم شکست ناپدید می‌شود.

سؤال پایانی را با خودتان نگه دارید: پرداخت موفق شده، ولی پاسخ گم شده. سیستم باید چه چیزی بداند و بعد چه کند؟ این سؤال دعوت به مکانیزم جدید نیست؛ دعوت به طراحی مسیر بازیابی روشن است تا سیستم به‌سمت نتیجه‌ی درست کسب‌وکار هدایت شود. ممنون که تا پایان همراه بودید.

</div>
-->
