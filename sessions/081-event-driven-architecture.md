---
theme: default
title: Event-Driven Architecture
info: |
  Event-Driven Architecture — System Design Fundamentals, Session 81.
  A Persian-narrated educational video covering synchronous call bottlenecks,
  events vs commands vs queries, producers/brokers/consumers, thin vs fat
  events, queues vs streams, eventual consistency, at-least-once delivery and
  idempotency, partition ordering, the dual-write problem, transactional
  outbox, dead letter queues, schema evolution, choreography vs orchestration,
  observability, and when to adopt event-driven design.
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
  ogTitle: Event-Driven Architecture
  ogDescription: Decoupling Systems with Asynchronous Facts, Streams, and Eventual Consistency
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 81</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Event-Driven<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-4 text-base muted leading-snug">Decoupling Systems with Asynchronous Facts,<br>Streams, and Eventual Consistency</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Producer</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Broker</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Consumer</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Eventual Consistency</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <circle cx="230" cy="150" r="42" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="146" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Event</text>
    <text x="230" y="166" text-anchor="middle" fill="#93a6bd" style="font-size:11px">OrderPlaced</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <circle cx="230" cy="150" r="78" fill="none" stroke="rgba(94,234,212,0.35)" stroke-width="1.4" stroke-dasharray="4 5" />
    <circle cx="230" cy="150" r="118" fill="none" stroke="rgba(125,211,252,0.25)" stroke-width="1.2" stroke-dasharray="3 6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="28" y="28" width="100" height="46" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="78" y="56" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Email</text>
    <rect x="332" y="28" width="100" height="46" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="382" y="56" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Shipping</text>
    <rect x="28" y="230" width="100" height="46" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="78" y="258" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Inventory</text>
    <rect x="332" y="230" width="100" height="46" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="382" y="258" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Analytics</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="195" :y1="120" :x2="120" :y2="70" color="#5eead4" :width="1.8" />
    <ScArrow :x1="265" :y1="120" :x2="340" :y2="70" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="195" :y1="180" :x2="120" :y2="230" color="#a5b4fc" :width="1.8" />
    <ScArrow :x1="265" :y1="180" :x2="340" :y2="230" color="#34d399" :width="1.8" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هشتادویکم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Event-Driven Architecture⁩ یا همان معماری رویدادمحور است.

فراخوانی مستقیم سرویس‌به‌سرویس در ابتدا ساده به‌نظر می‌رسد، ولی با رشد تیم‌ها و سیستم‌ها به گلوگاه تبدیل می‌شود: تأخیر روی هم جمع می‌شود، انتشار هر واکنش جدید سخت می‌شود، و شکست یک سرویس غیرحیاتی می‌تواند کل مسیر کاربر را خراب کند.

در حدود چهارده دقیقه، از تعریف رویداد و تفاوتش با ⁨Command⁩ شروع می‌کنیم، به ⁨Broker⁩، طراحی ⁨Payload⁩، ⁨Eventual Consistency⁩، تکراری‌ها و ⁨Idempotency⁩، ترتیب رویدادها، مسئله‌ی ⁨Dual-Write⁩ و ⁨Outbox Pattern⁩، ⁨DLQ⁩، تکامل اسکیما، و انتخاب بین ⁨Choreography⁩ و ⁨Orchestration⁩ می‌رسیم—همراه با چالش‌های واقعی duplicate، ordering و consistency.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Checkout Flow</div>

# The Problem with Direct Synchronous Calls

<div class="sc-lead"><b>Order Service</b> calls four dependencies sequentially · User waits for the sum</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="140" :scale="0.65" label="User" :labelSize="12" />
    <ScArrow :x1="110" :y1="140" :x2="190" :y2="140" color="#7dd3fc" :width="2.2" flow />
    <rect x="200" y="100" width="140" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="270" y="138" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Order Service</text>
    <text x="270" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">waiting…</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="120" :x2="430" :y2="55" color="#fb7185" :width="2" flow label="1 · 200 ms" :ly="-12" :labelSize="11" />
    <rect x="440" y="20" width="150" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="515" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Inventory</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="135" :x2="430" :y2="120" color="#fb7185" :width="2" flow label="2 · 200 ms" :ly="-12" :labelSize="11" />
    <rect x="440" y="95" width="150" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="515" y="127" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Email</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="150" :x2="430" :y2="185" color="#fb7185" :width="2" flow label="3 · 200 ms" :ly="-12" :labelSize="11" />
    <rect x="440" y="170" width="150" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="515" y="202" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Shipping</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="165" :x2="430" :y2="250" color="#fb7185" :width="2" flow label="4 · 200 ms" :ly="-12" :labelSize="11" />
    <rect x="440" y="245" width="150" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="515" y="277" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Analytics</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <rect x="640" y="90" width="250" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#fb7185" stroke-width="1.8" />
    <text x="765" y="135" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">User waits ~800 ms+</text>
    <text x="765" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">If Email fails,</text>
    <text x="765" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">does the whole order fail?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد سنتی را باز کنیم. در ⁨Checkout Flow⁩، سرویس سفارش به‌صورت همزمان و پشت‌سرهم چهار سرویس را صدا می‌زند: ⁨Inventory⁩، ⁨Email⁩، ⁨Shipping⁩ و ⁨Analytics⁩. هر کدام حدود ۲۰۰ میلی‌ثانیه طول می‌کشد، پس کاربر تقریباً جمع این تأخیرها—حدود ۸۰۰ میلی‌ثانیه یا بیشتر—را منتظر می‌ماند.

بدتر از تأخیر، شکست است. اگر ⁨Email⁩ که سرویس غیرحیاتی است کرش کند یا تایم‌اوت بدهد، آیا کل سفارش باید شکست بخورد؟ آیا باید ⁨Rollback⁩ پیچیده بنویسیم؟ همین‌جاست که زنجیره‌ی همزمان هم کند است، هم شکننده، و هم برای هر شنونده‌ی جدید نیاز به تغییر در سرویس سفارش دارد.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is Event-Driven Architecture?

<div class="sc-lead"><b>Core principle:</b> Components announce facts; other components react independently.</div>

<div class="grid grid-cols-2 gap-4 mt-3">
  <div class="sc-card bad" style="padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fda4af">Command</div>
    <div class="mt-3 text-lg" style="color:#fecaca; font-weight:700">“Please send this email”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Sender decides the action</div>
  </div>
  <div class="sc-card good" style="padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Event</div>
    <div class="mt-3 text-lg" style="color:#99f6e4; font-weight:700">“Order 456 was placed”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Consumers decide their reactions</div>
  </div>
</div>

<div class="mt-4 sc-card" style="padding:0.85rem 1.1rem">
  <div style="font-size:0.95rem; color:#d5e0ee"><b style="color:#fde68a">Event</b> = immutable record of something that already happened</div>
  <div class="mt-2 muted" style="font-size:0.9rem">Named in the past tense: <code>OrderPlaced</code> · <code>PaymentCompleted</code> · <code>UserSignedUp</code></div>
  <div class="mt-2" style="font-size:0.95rem; color:#99f6e4">Paradigm shift: “I did this” instead of “You do that”</div>
</div>

<!--
<div dir="rtl" lang="fa">

تعریف اصلی رویداد این است: یک رکورد تغییرناپذیر از چیزی که <b>قبلاً</b> رخ داده. رویداد دستور نیست؛ یک واقعیت تاریخی است که نمی‌توانید آن را «لغو» کنید—فقط می‌توانید رویداد جبرانی دیگری مثل ⁨OrderCancelled⁩ منتشر کنید.

نام‌گذاری با زمان گذشته حیاتی است: ⁨OrderPlaced⁩، ⁨PaymentCompleted⁩، ⁨UserSignedUp⁩. این قرارداد ذهن توسعه‌دهنده را از کنترل دستوری («تو این کار را بکن») به مشاهده‌ی واکنشی («این اتفاق افتاد») جابه‌جا می‌کند. معماری رویدادمحور یعنی اجزا واقعیت‌ها را اعلام می‌کنند و بقیه مستقل واکنش نشان می‌دهند.

</div>
-->

---
layout: default
class: sc
section: Message Types
---

<div class="sc-kicker">Message Types</div>

# Message Types: Events vs. Commands vs. Queries

<table class="sc-table mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th>Type</th>
      <th>Meaning</th>
      <th>Example</th>
      <th>Who decides</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Command</td>
      <td>Request for a specific receiver to act</td>
      <td><code>SendConfirmationEmail</code></td>
      <td>Sender decides</td>
    </tr>
    <tr>
      <td>Event</td>
      <td>Fact that already occurred</td>
      <td><code>OrderPlaced</code></td>
      <td>Consumer decides</td>
    </tr>
    <tr>
      <td>Query</td>
      <td>Request for information</td>
      <td><code>GetOrderStatus</code></td>
      <td>No state changes</td>
    </tr>
  </tbody>
</table>

<div class="mt-4 sc-card bad" style="padding:0.85rem 1.1rem">
  <div style="font-size:0.95rem; color:#fda4af; font-weight:700">Warning: Avoid “Events as Hidden Commands”</div>
  <div class="mt-1 muted" style="font-size:0.9rem">Publishing <code>OrderPlaced</code> while quietly expecting only Payment to charge = tight coupling in disguise</div>
</div>

<!--
<div dir="rtl" lang="fa">

سه نوع پیام را از هم جدا کنید. ⁨Command⁩ درخواست عمل به گیرنده‌ی مشخص است و فرستنده تصمیم می‌گیرد چه کاری انجام شود. ⁨Event⁩ واقعیت رخ‌داده است و مصرف‌کننده خودش تصمیم می‌گیرد چه واکنشی نشان دهد. ⁨Query⁩ فقط اطلاعات می‌خواهد و نباید وضعیت را عوض کند.

آنتی‌الگوی خطرناک «رویداد به‌عنوان فرمان پنهان» است: اگر ⁨Producer⁩ رویدادی مثل ⁨OrderPlaced⁩ را منتشر کند ولی در عمل انتظار داشته باشد فقط سرویس پرداخت فوراً کارت را شارژ کند و هیچ‌کس دیگری حق واکنش نداشته باشد، هنوز به‌شکل پنهان ⁨Coupling⁩ سخت دارید. رویداد باید اجازه دهد مصرف‌کنندگان مستقل تصمیم بگیرند.

</div>
-->

---
layout: default
class: sc
section: Components
---

<div class="sc-kicker">Core Components</div>

# Producers, Brokers, and Consumers

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="160" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="140" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Producer</text>
    <text x="120" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Order Service</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="210" :y1="145" :x2="300" :y2="145" color="#f4c14a" :width="2.2" flow label="publish" :ly="-14" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="310" y="85" width="200" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="410" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Event Broker</text>
    <text x="410" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Kafka · RabbitMQ</text>
    <text x="410" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SNS / SQS</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="520" :y1="110" :x2="620" :y2="55" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="520" :y1="145" :x2="620" :y2="145" color="#a5b4fc" :width="1.8" />
    <ScArrow :x1="520" :y1="180" :x2="620" :y2="235" color="#34d399" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="630" y="20" width="250" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="755" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Email · Inventory</text>
    <rect x="630" y="115" width="250" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="755" y="147" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Shipping · Analytics</text>
    <rect x="630" y="210" width="250" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="755" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Consumers · own pace</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه‌گانه‌ی بنیادین را ببینید: ⁨Producer⁩ رویداد را می‌سازد و منتشر می‌کند—مثلاً سرویس سفارش. ⁨Event Broker⁩ رویدادها را بافر، مسیریابی و با دوام ذخیره می‌کند؛ مثال‌ها ⁨Kafka⁩، ⁨RabbitMQ⁩ و ⁨AWS SNS/SQS⁩ هستند. ⁨Consumer⁩ مشترک می‌شود و با سرعت خودش واکنش نشان می‌دهد—ایمیل، موجودی، ارسال، آنالیتیکس.

نکته‌ی کلیدی: ⁨Producer⁩ هیچ دانشی از شنوندگان ندارد. ماه‌ها بعد می‌توانید سرویس ⁨Loyalty Points⁩ را اضافه کنید بدون اینکه حتی یک خط از کد سرویس سفارش عوض شود. همین جداسازی تیم‌ها را آزاد می‌کند و انتشار را شکننده‌تر نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Checkout
---

<div class="sc-kicker">Walkthrough · Checkout</div>

# Anatomy of an Event-Driven Checkout

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <ScGlyph kind="user" :x="60" :y="70" :scale="0.55" label="User" :labelSize="11" />
    <rect x="140" y="40" width="130" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="205" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Order Service</text>
    <ScGlyph kind="queue" :x="400" :y="70" :scale="0.55" label="Broker" :labelSize="11" />
    <rect x="520" y="20" width="100" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="570" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Email</text>
    <rect x="640" y="20" width="100" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="690" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Shipping</text>
    <rect x="760" y="20" width="100" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="810" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Inventory</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="130" width="840" height="32" rx="8" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="460" y="151" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">1 · User submits checkout</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="170" width="840" height="32" rx="8" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="460" y="191" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2 · Order Service saves order locally &amp; publishes OrderPlaced</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="210" width="840" height="32" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="231" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">3 · Order Service immediately confirms to User (fast response)</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="250" width="840" height="32" rx="8" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="271" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">4 · Broker delivers OrderPlaced to subscribers</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="290" width="840" height="32" rx="8" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="460" y="311" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">5 · Email, Shipping, Inventory consume at their own pace</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی عمر یک سفارش را در این معماری دنبال کنیم و با مدل همزمان قبلی مقایسه کنیم. کاربر ⁨Checkout⁩ را می‌فرستد؛ سرویس سفارش سفارش را محلی ذخیره می‌کند و ⁨OrderPlaced⁩ را به ⁨Broker⁩ می‌فرستد؛ سپس فوراً به کاربر تأیید می‌دهد—بدون اینکه منتظر ایمیل یا ارسال بماند.

بعد ⁨Broker⁩ رویداد را به مشترکین می‌رساند و هر سرویس با سرعت خودش کار می‌کند. تجربه‌ی کاربر سریع است چون کارهای پس‌زمینه از مسیر بحرانی ⁨HTTP⁩ خارج شده‌اند. این همان تفاوت عملی معماری رویدادمحور در ⁨Checkout⁩ است.

</div>
-->

---
layout: default
class: sc
section: Payload
---

<div class="sc-kicker">Payload Design</div>

# Designing Event Payloads: Thin vs. Fat Events

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Thin Event</div>
    <div class="sc-card-sub" style="font-size:0.85rem">Event Notification</div>
    <div class="mt-2" style="font-family:var(--slidev-font-mono); font-size:0.72rem; line-height:1.4; color:#99f6e4; background:rgba(7,16,24,0.6); padding:0.65rem 0.75rem; border-radius:10px">
      &#123;<br>
      &nbsp;&nbsp;"eventId": "evt-1",<br>
      &nbsp;&nbsp;"type": "OrderPlaced",<br>
      &nbsp;&nbsp;"orderId": 123<br>
      &#125;
    </div>
    <div class="mt-2" style="font-size:0.85rem; color:#a7f3d0">+ Small messages, fresh data</div>
    <div style="font-size:0.85rem; color:#fda4af">− Consumer must query producer API</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Fat Event</div>
    <div class="sc-card-sub" style="font-size:0.85rem">Event-Carried State Transfer</div>
    <div class="mt-2" style="font-family:var(--slidev-font-mono); font-size:0.72rem; line-height:1.4; color:#fde68a; background:rgba(7,16,24,0.6); padding:0.65rem 0.75rem; border-radius:10px">
      &#123;<br>
      &nbsp;&nbsp;"orderId": 123,<br>
      &nbsp;&nbsp;"items": […],<br>
      &nbsp;&nbsp;"total": 99.00,<br>
      &nbsp;&nbsp;"customer": &#123;…&#125;<br>
      &#125;
    </div>
    <div class="mt-2" style="font-size:0.85rem; color:#a7f3d0">+ Full autonomy; no callback queries</div>
    <div style="font-size:0.85rem; color:#fda4af">− Schema overhead · PII leak risk</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

طراحی ⁨Payload⁩ یک بده‌بستان واقعی است. در ⁨Thin Event⁩ یا ⁨Event Notification⁩ فقط شناسه و نوع رویداد می‌آید؛ پیام کوچک است و داده همیشه تازه از ⁨API⁩ گرفته می‌شود، ولی مصرف‌کننده مجبور است به ⁨API⁩ تولیدکننده ⁨Callback⁩ بزند—و دوباره به دسترس‌پذیری تولیدکننده وابسته می‌شود.

در ⁨Fat Event⁩ یا ⁨Event-Carried State Transfer⁩ خود رویداد وضعیت لازم را حمل می‌کند؛ مصرف‌کننده مستقل است و نیازی به پرس‌وجوی برگشتی ندارد. هزینه‌اش مدیریت سخت‌تر اسکیما و خطر نشت ⁨PII⁩ حساس مشتری است. انتخاب را بر اساس استقلال، حساسیت داده، و هزینه‌ی تکامل قرارداد انجام دهید.

</div>
-->

---
layout: default
class: sc
section: Brokers
---

<div class="sc-kicker">Broker Models</div>

# Message Queues vs. Event Streams

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Message Queue</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">RabbitMQ · Amazon SQS</div>
    <svg viewBox="0 0 380 110" class="sc-svg mt-2" style="height:90px">
      <rect x="20" y="30" width="70" height="40" rx="8" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" />
      <text x="55" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">msg</text>
      <ScArrow :x1="100" :y1="50" :x2="150" :y2="50" color="#a5b4fc" :width="1.8" />
      <rect x="160" y="20" width="100" height="60" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <text x="210" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Queue</text>
      <ScArrow :x1="270" :y1="50" :x2="320" :y2="50" color="#fb7185" :width="1.8" />
      <text x="345" y="55" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">⌫</text>
    </svg>
    <div style="font-size:0.88rem; color:#d5e0ee; line-height:1.45">Deleted once acknowledged<br>Broker tracks delivery state<br>Best for discrete worker-pool tasks</div>
  </div>
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Event Stream</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Kafka · Pulsar · Kinesis</div>
    <svg viewBox="0 0 380 110" class="sc-svg mt-2" style="height:90px">
      <rect x="20" y="25" width="340" height="50" rx="10" fill="rgba(21,35,56,0.9)" stroke="#5eead4" />
      <circle cx="60" cy="50" r="10" fill="#5eead4" />
      <circle cx="110" cy="50" r="10" fill="#5eead4" />
      <circle cx="160" cy="50" r="10" fill="#5eead4" />
      <circle cx="210" cy="50" r="10" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
      <circle cx="260" cy="50" r="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <text x="60" y="95" text-anchor="middle" fill="#fde68a" style="font-size:11px">offset A</text>
      <text x="160" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:11px">offset B</text>
    </svg>
    <div style="font-size:0.88rem; color:#d5e0ee; line-height:1.45">Append-only log · retained days/weeks<br>Consumer tracks its own offset<br>Best for multi-reader history &amp; replay</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

صف پیام سنتی مثل ⁨RabbitMQ⁩ و ⁨Amazon SQS⁩ را با جریان رویداد مثل ⁨Kafka⁩، ⁨Pulsar⁩ و ⁨Kinesis⁩ مقایسه کنید. در صف، بعد از ⁨ACK⁩ پیام معمولاً حذف می‌شود و خود ⁨Broker⁩ وضعیت تحویل را نگه می‌دارد—مناسب توزیع کار بین ⁨Worker Pool⁩.

در ⁨Event Stream⁩ یک لاگ تغییرناپذیر داریم که روزها یا هفته‌ها نگه داشته می‌شود؛ مصرف‌کننده خودش ⁨Offset⁩ را جلو می‌برد. پیام بعد از مصرف پاک نمی‌شود، پس سرویس جدید می‌تواند تاریخچه را بخواند یا بعد از رفع باگ ⁨Replay⁩ کند. البته در ⁨Replay⁩ مراقب باشید: دوباره شارژ کارت یا ارسال ایمیل تکراری خطرناک است—مصرف‌کننده باید ⁨Idempotent⁩ باشد.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Benefits</div>

# Why Choose Event-Driven Architecture?

<div class="grid grid-cols-5 gap-3 mt-4">
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.92rem; line-height:1.35; color:#fde68a">Loose Coupling</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; line-height:1.35">Share schemas, not locations or uptime</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.92rem; line-height:1.35; color:#99f6e4">Extensibility</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; line-height:1.35">Add consumers without touching producers</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.92rem; line-height:1.35; color:#a7f3d0">Resilience</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; line-height:1.35">Broker buffers while consumers are offline</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.92rem; line-height:1.35; color:#bae6fd">Independent Scale</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; line-height:1.35">Scale Analytics alone during peaks</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.92rem; line-height:1.35; color:#c7d2fe">Fast UX Path</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; line-height:1.35">Offload work from the HTTP critical path</div>
  </div>
</div>

<div class="mt-5 sc-card good" style="padding:0.9rem 1.1rem; text-align:center">
  <div style="font-size:0.95rem; color:#a7f3d0">If notifications are down for 20 minutes, messages are buffered — then the consumer catches up</div>
</div>

<!--
<div dir="rtl" lang="fa">

مزایای معماری را جمع کنیم. ⁨Loose Coupling⁩ یعنی سرویس‌ها فقط قرارداد رویداد را به‌اشتراک می‌گذارند، نه آدرس شبکه و نه آپ‌تایم همدیگر را. توسعه‌پذیری بالاست چون مصرف‌کننده‌ی جدید بدون دست زدن به تولیدکننده اضافه می‌شود.

تاب‌آوری سیستم مهم است: اگر سرویس اعلان برای بیست دقیقه قطع باشد، پیام‌ها در ⁨Broker⁩ بافر می‌مانند و بعد از برگشت سرویس، عقب‌افتادگی جبران می‌شود. مقیاس‌پذیری مستقل هم دارید—مثلاً فقط ⁨Analytics⁩ را در پیک ترافیک بالا می‌برید—و تأخیر مسیر کاربر کم می‌شود چون کارهای پس‌زمینه از مسیر بحرانی ⁨HTTP⁩ خارج شده‌اند.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency</div>

# The Reality of Eventual Consistency

<div class="sc-lead"><b>Order confirmed ≠</b> points updated or parcel shipped yet</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="160" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="120" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PENDING</text>
    <text x="120" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">order accepted</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="210" :y1="75" :x2="280" :y2="75" color="#f4c14a" :width="2" />
    <rect x="290" y="40" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="390" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">PAYMENT_CONFIRMED</text>
    <text x="390" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">async payment done</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="500" :y1="75" :x2="570" :y2="75" color="#7dd3fc" :width="2" />
    <rect x="580" y="40" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="660" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">PREPARING</text>
    <text x="660" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">warehouse</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="750" :y1="75" :x2="800" :y2="75" color="#5eead4" :width="2" />
    <rect x="810" y="40" width="80" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="850" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">SHIPPED</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="160" width="760" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">UI: show intermediate states · “Your points will appear shortly”</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Keep critical gates synchronous: pre-auth or stock reservation when immediate guarantee is required</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Eventual Consistency⁩ واقعیت این معماری است. وقتی عملیات ناهمزمان‌اند، وضعیت سیستم در همه‌ی سرویس‌ها فوراً هم‌خوان نیست: سفارش تأیید شده، ولی امتیاز وفاداری یا ارسال بسته هنوز به‌روز نشده.

طراحان نرم‌افزار با حالت‌های میانی صریح مثل ⁨PENDING⁩، ⁨PAYMENT_CONFIRMED⁩ و ⁨PREPARING⁩ و بازخورد شفاف در رابط کاربری این فاصله را مدیریت می‌کنند—نه با تظاهر به به‌روزرسانی آنی سیستم‌های توزیع‌شده. اگر ضمانت فوری لازم است—مثل پیش‌مجوز پرداخت یا رزرو موجودی—آن گیت را همزمان نگه دارید و بقیه‌ی کارها را به رویداد بسپارید.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Delivery Guarantees</div>

# Duplicate Deliveries: Why Idempotency Is Mandatory

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="270" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="165" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:12px">At-most-once</text>
    <text x="165" y="70" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Fire &amp; forget · risk of loss</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="325" y="20" width="270" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px">At-least-once</text>
    <text x="460" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Retries · duplicates will occur</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="620" y="20" width="270" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="755" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:12px">“Exactly-once”</text>
    <text x="755" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Broker-scoped · side effects still duplicate</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScGlyph kind="queue" :x="120" :y="180" :scale="0.6" label="Broker" :labelSize="11" />
    <ScArrow :x1="170" :y1="180" :x2="280" :y2="180" color="#5eead4" :width="2" flow label="deliver" :ly="-14" :labelSize="11" />
    <rect x="290" y="145" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="370" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Consumer</text>
    <text x="370" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sends email ✓</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="370" :y1="220" :x2="370" :y2="255" color="#fb7185" :width="2" />
    <text x="370" y="275" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Crash before ACK</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <ScArrow :x1="170" :y1="200" :x2="280" :y2="230" color="#fb7185" :width="2" dashed label="redeliver" :ly="14" :labelSize="11" />
    <rect x="500" y="145" width="380" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="690" y="175" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Same event arrives again</text>
    <text x="690" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Without idempotency → duplicate email</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معناشناسی تحویل را روشن کنیم. ⁨At-most-once⁩ یعنی شلیک‌و‌فراموش با خطر از دست رفتن داده. در دنیای واقعی، بیشتر ⁨Broker⁩ها ⁨At-least-once⁩ می‌دهند: در شکست یا تایم‌اوت دوباره می‌فرستند، پس تکراری اجتناب‌ناپذیر است. «⁨Exactly-once⁩» معمولاً داخل مرز ⁨Broker⁩ محدود است؛ عوارض جانبی بیرونی مثل ایمیل یا شارژ کارت همچنان می‌توانند تکراری شوند.

سناریوی شکست کلاسیک: مصرف‌کننده رویداد را پردازش می‌کند، ایمیل می‌فرستد، ولی قبل از ⁨ACK⁩ کرش می‌کند. ⁨Broker⁩ همان رویداد را دوباره می‌فرستد. بدون تدبیر دفاعی، ایمیل دو بار می‌رود. پس ⁨Idempotency⁩ اجباری است، نه اختیاری.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Idempotent Consumers</div>

# Making Consumers Idempotent

<div class="sc-lead"><b>Idempotent Consumer Pattern</b> · Unique event ID · Dedup table · Same local transaction</div>

<div class="grid grid-cols-2 gap-4 mt-3">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1rem">Pattern steps</div>
    <div class="mt-3" style="font-size:0.95rem; color:#d5e0ee; line-height:1.7">
      1. Assign every event a global <code>event_id</code><br>
      2. Track processed IDs in a deduplication table<br>
      3. Mutate state + record ID in <b style="color:#fde68a">one local transaction</b><br>
      4. On conflict → skip processing
    </div>
  </div>
  <div class="sc-card good" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">SQL sketch</div>
    <div class="mt-3" style="font-family:var(--slidev-font-mono); font-size:0.78rem; line-height:1.45; color:#99f6e4; background:rgba(7,16,24,0.65); padding:0.75rem; border-radius:10px">
      INSERT INTO processed_events (event_id)<br>
      VALUES ('evt-901')<br>
      ON CONFLICT DO NOTHING;<br>
      <span class="muted" style="font-size:0.72rem">-- conflict → skip; else mutate + commit</span>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مصرف‌کننده را ⁨Idempotent⁩ کنید. به هر رویداد یک ⁨event_id⁩ یکتا بدهید، شناسه‌های پردازش‌شده را در جدول ⁨Deduplication⁩ نگه دارید، و تغییر وضعیت کسب‌وکار را با ثبت همان شناسه در <b>یک تراکنش محلی ⁨ACID⁩</b> انجام دهید.

اگر رویداد دوبار برسد، بار دوم با ⁨ON CONFLICT DO NOTHING⁩ هیچ عملی انجام نمی‌شود. اگر شناسه را بعد از کار بیرونی جدا ثبت کنید، باز هم پنجره‌ی تکراری باز می‌ماند. پیام این اسلاید ساده است: تکراری را در مرز مصرف‌کننده خنثی کنید، چون تحویل حداقل‌یک‌بار را نمی‌توانید حذف کنید.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering</div>

# Event Ordering: The Partition Key Solution

<div class="sc-lead"><b>Global ordering</b> limits scale · <b>Per-partition ordering</b> preserves entity sequence</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="160" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Topic: orders</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="50" width="240" height="200" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="160" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Partition 0</text>
    <text x="160" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-123 · OrderPlaced</text>
    <text x="160" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-123 · Paid</text>
    <text x="160" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-123 · Cancelled</text>
    <text x="160" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">strict sequence</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="340" y="50" width="240" height="200" rx="14" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="460" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Partition 1</text>
    <text x="460" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-456 · OrderPlaced</text>
    <text x="460" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-456 · Shipped</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">parallel to P0</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="640" y="50" width="240" height="200" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="760" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Partition 2</text>
    <text x="760" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-789 · OrderPlaced</text>
    <text x="760" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order-789 · Paid</text>
    <text x="760" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">key = order_id</text>
  </g>
</svg>

<div class="text-center text-sm muted mt-1">Never rely on timestamps alone — clock drift and retries reorder them</div>

<!--
<div dir="rtl" lang="fa">

ترتیب رویدادها چالش مقیاس است. یک صف جهانی که همه‌ی پیام‌های دنیا را مرتب کند، گلوگاه غیرقابل‌مقیاس می‌سازد. جریان‌های مدرن تضمین ترتیب را در سطح ⁨Partition⁩ می‌دهند.

با هش کردن روی کلید موجودیت مثل ⁨order_id⁩، همه‌ی رویدادهای یک سفارش به یک پارتیشن می‌روند و ترتیب ⁨OrderPlaced⁩ قبل از ⁨OrderCancelled⁩ حفظ می‌شود؛ در عین حال سفارش‌های مختلف روی پارتیشن‌های مختلف موازی پیش می‌روند. هرگز فقط به ⁨Timestamp⁩ تکیه نکنید: ⁨Clock Drift⁩ و ⁨Retry⁩ شبکه ترتیب زمانی ظاهری را به‌هم می‌زنند.

</div>
-->

---
layout: default
class: sc
section: Dual-Write
---

<div class="sc-kicker">Reliability · Dual-Write</div>

# The Dual-Write Problem

<div class="sc-lead">Database save + Broker publish are <b>not</b> one ACID transaction across systems</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="280" y="20" width="160" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="360" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Order Service</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="300" :y1="90" :x2="160" :y2="140" color="#f4c14a" :width="2" label="1 · write DB" :ly="-10" :labelSize="12" />
    <ScGlyph kind="db" :x="120" :y="190" :scale="0.7" label="Orders DB" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="420" :y1="90" :x2="560" :y2="140" color="#5eead4" :width="2" label="2 · publish" :ly="-10" :labelSize="12" />
    <ScGlyph kind="queue" :x="600" :y="190" :scale="0.7" label="Broker" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <text x="360" y="125" text-anchor="middle" fill="#fb7185" style="font-size:28px" font-weight="800">⚡</text>
    <rect x="200" y="250" width="520" height="40" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="276" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">No 2-phase commit across DB + Broker</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <text x="120" y="250" text-anchor="middle" fill="#fda4af" style="font-size:11px">DB ok · event lost</text>
    <text x="600" y="250" text-anchor="middle" fill="#fda4af" style="font-size:11px">Event sent · ghost order</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسئله‌ی ⁨Dual-Write⁩ یکی از رایج‌ترین باگ‌های توزیع‌شده است. سرویس سفارش باید دو کار انجام دهد: نوشتن سفارش در پایگاه داده محلی، و انتشار ⁨OrderPlaced⁩ به ⁨Broker⁩. این دو را نمی‌توانید داخل یک تراکنش ⁨ACID⁩ مشترک بین موتورهای ذخیره‌سازی مختلف بپیچید—⁨Two-Phase Commit⁩ بین آن‌ها در عمل وجود ندارد.

اگر بعد از ⁨Commit⁩ پایگاه داده شبکه قطع شود یا سرویس بمیرد، رویداد هرگز نمی‌رود. اگر اول رویداد منتشر شود و بعد ⁨Commit⁩ پایگاه شکست بخورد، رویدادی برای سفارش ناموجود می‌فرستید—رویداد شبح. پایگاه داده و ⁨Broker⁩ برای همیشه از هم جدا می‌شوند مگر الگویی درست داشته باشید.

</div>
-->

---
layout: default
class: sc
section: Outbox
---

<div class="sc-kicker">Pattern · Transactional Outbox</div>

# Solving Dual-Writes: Transactional Outbox Pattern

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="150" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="115" y="62" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Order Service</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="115" :y1="95" :x2="115" :y2="130" color="#f4c14a" :width="2" />
    <rect x="30" y="140" width="260" height="140" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="160" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Orders DB · one TX</text>
    <rect x="50" y="190" width="100" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="100" y="225" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Orders</text>
    <rect x="170" y="190" width="100" height="60" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="220" y="225" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Outbox</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="160" y="300" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">2 · Atomic commit: both or neither</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="300" :y1="220" :x2="400" :y2="220" color="#5eead4" :width="2" flow />
    <rect x="410" y="175" width="180" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="500" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Outbox Relay</text>
    <text x="500" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or CDC · Debezium</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="600" :y1="220" :x2="700" :y2="220" color="#5eead4" :width="2" flow />
    <ScGlyph kind="queue" :x="780" :y="220" :scale="0.75" label="Event Broker" :labelSize="12" />
    <text x="780" y="290" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">4 · Publish · mark sent on ACK</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Transactional Outbox Pattern⁩ راه‌حل استاندارد صنعت است. سرویس در همان تراکنش محلی ⁨ACID⁩ هم ردیف سفارش و هم ردیف رویداد را در جدول ⁨Outbox⁩ می‌نویسد. یا هر دو کامیت می‌شوند یا هیچ‌کدام—پس نه رویداد برای نوشتن ناموفق دارید، نه نوشتن موفق فراموش‌شده.

بعد یک ⁨Outbox Relay⁩ مستقل—یا ⁨CDC⁩ با ⁨Debezium⁩—جدول ⁨Outbox⁩ را می‌خواند، رویداد را به ⁨Broker⁩ منتشر می‌کند، و بعد از ⁨ACK⁩ ردیف را ارسال‌شده علامت می‌زند. اگر ⁨Relay⁩ بین انتشار و علامت‌زدن کرش کند ممکن است دوباره بفرستد؛ پس مصرف‌کننده‌ها همچنان باید ⁨Idempotent⁩ بمانند. این الگو دو سیستم را بدون ⁨2PC⁩ هم‌راستا نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: DLQ
---

<div class="sc-kicker">Failure Handling</div>

# Handling Bad Events: Dead Letter Queues

<div class="sc-lead"><b>Poison message:</b> invalid event or bug that fails continuously and blocks the consumer</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="100" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Event</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="170" :y1="120" :x2="240" :y2="120" color="#7dd3fc" :width="2" />
    <rect x="250" y="80" width="160" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="330" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Consumer</text>
    <text x="330" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retry + backoff</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="330" :y1="170" :x2="330" :y2="210" color="#fb7185" :width="2" />
    <text x="330" y="235" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">retry limit exceeded</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="420" :y1="120" :x2="520" :y2="120" color="#fb7185" :width="2" flow />
    <rect x="530" y="80" width="160" height="80" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="610" y="115" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">DLQ</text>
    <text x="610" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">quarantine</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <ScArrow :x1="700" :y1="120" :x2="780" :y2="120" color="#f4c14a" :width="2" />
    <rect x="790" y="70" width="100" height="100" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="840" y="110" text-anchor="middle" fill="#fde68a" style="font-size:22px">🔔</text>
    <text x="840" y="140" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Alert</text>
    <text x="840" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">inspect · fix</text>
    <text x="840" y="174" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replay</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <rect x="200" y="250" width="520" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="273" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Operational rule: always alert on DLQ depth</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Poison Message⁩ رویدادی نامعتبر یا باگی است که مدام شکست می‌خورد و اگر برای همیشه ⁨Retry⁩ شود، کل ⁨Partition⁩ را مسدود می‌کند. چرخه‌ی تاب‌آوری این است: اول با ⁨Exponential Backoff⁩ و تأخیر برای خطاهای گذرا دوباره تلاش کنید؛ بعد از عبور از آستانه، پیام را به ⁨Dead Letter Queue⁩ یا ⁨DLQ⁩ منتقل کنید تا مصرف‌کننده بتواند رویدادهای بعدی را ادامه دهد.

سپس مهندسان ⁨DLQ⁩ را بررسی می‌کنند، باگ را درست می‌کنند، و پیام‌ها را ⁨Replay⁩ می‌کنند. قانون عملیاتی ساده و حیاتی: همیشه روی عمق صف ⁨DLQ⁩ هشدار بگذارید—صف ساکت یعنی از دست رفتن بی‌صدای کار کسب‌وکار.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Schema Evolution</div>

# Evolving Event Schemas Without Breaking Consumers

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="160" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="120" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Producer</text>
    <text x="120" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:12px">OrderPlaced v2</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="210" :y1="120" :x2="320" :y2="120" color="#5eead4" :width="2" flow />
    <rect x="330" y="60" width="200" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="430" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Schema Registry</text>
    <text x="430" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Avro · Protobuf</text>
    <text x="430" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">compat checks</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="540" :y1="100" :x2="650" :y2="70" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="540" :y1="140" :x2="650" :y2="170" color="#a5b4fc" :width="1.8" />
    <rect x="660" y="30" width="220" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="770" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">New consumer</text>
    <text x="770" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reads optional fields</text>
    <rect x="660" y="140" width="220" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="770" y="170" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Older consumer</text>
    <text x="770" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">ignores unknown fields</text>
  </g>
</svg>

<div class="mt-2 grid grid-cols-2 gap-3">
  <div class="sc-card good" style="padding:0.7rem 0.9rem; font-size:0.88rem">Adding optional fields → safe (backward compatible)</div>
  <div class="sc-card bad" style="padding:0.7rem 0.9rem; font-size:0.88rem">Renaming / deleting fields → breaking</div>
</div>

<!--
<div dir="rtl" lang="fa">

اسکیمای رویداد یک قرارداد عمومی بین تیم‌های مستقل است. افزودن فیلد اختیاری معمولاً سازگار با عقب است؛ تغییر نام یا حذف فیلد، مشترکین پایین‌دست را می‌شکند. برای کنترل این خطر از قالب‌های سخت‌گیرانه مثل ⁨Apache Avro⁩، ⁨Protocol Buffers⁩ یا ⁨JSON Schema⁩ و یک ⁨Schema Registry⁩ استفاده کنید تا سازگاری را اجباری کند.

تغییرات بزرگ را به‌صورت نسخه‌ی صریح معرفی کنید—مثل ⁨OrderPlaced v2⁩. رویداد را به واقعیت کسب‌وکار نام‌گذاری کنید (⁨OrderPlaced⁩)، نه به جزئیات جدول پایگاه داده (⁨OrderRowInserted⁩). قرارداد رویداد مثل ⁨API⁩ پایدار است؛ بی‌مبالاتی در آن همه‌ی مصرف‌کنندگان را می‌شکند.

</div>
-->

---
layout: default
class: sc
section: Coordination
---

<div class="sc-kicker">Coordination Models</div>

# Coordinating Complex Flows: Choreography vs. Orchestration

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Choreography</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Decentralized · dancers react to each other</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-2" style="height:100px">
      <rect x="10" y="40" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="55" y="65" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Order</text>
      <ScArrow :x1="105" :y1="60" :x2="145" :y2="60" color="#5eead4" :width="1.6" />
      <rect x="150" y="40" width="90" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="195" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Payment</text>
      <ScArrow :x1="245" :y1="60" :x2="285" :y2="60" color="#5eead4" :width="1.6" />
      <rect x="290" y="40" width="90" height="40" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
      <text x="335" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Ship</text>
      <text x="200" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:10px">OrderPlaced → PaymentCompleted → OrderShipped</text>
    </svg>
    <div style="font-size:0.85rem; color:#a7f3d0">+ High decoupling</div>
    <div style="font-size:0.85rem; color:#fda4af">− Hard to visualize the whole workflow</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Orchestration</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Central coordinator · Temporal · Step Functions · Camunda</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-2" style="height:100px">
      <rect x="150" y="10" width="100" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
      <text x="200" y="33" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Orchestrator</text>
      <ScArrow :x1="170" :y1="50" :x2="55" :y2="85" color="#f4c14a" :width="1.5" />
      <ScArrow :x1="200" :y1="50" :x2="200" :y2="85" color="#f4c14a" :width="1.5" />
      <ScArrow :x1="230" :y1="50" :x2="345" :y2="85" color="#f4c14a" :width="1.5" />
      <rect x="10" y="90" width="90" height="28" rx="6" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="55" y="108" text-anchor="middle" fill="#bae6fd" style="font-size:11px">Order</text>
      <rect x="155" y="90" width="90" height="28" rx="6" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="200" y="108" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">Payment</text>
      <rect x="300" y="90" width="90" height="28" rx="6" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
      <text x="345" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">Ship</text>
    </svg>
    <div style="font-size:0.85rem; color:#a7f3d0">+ Easy state, timeouts, retries</div>
    <div style="font-size:0.85rem; color:#fda4af">− Coordinator coupled to all steps</div>
  </div>
</div>

<div class="mt-3 text-center text-sm muted">Rule of thumb: Choreography for simple flows · Orchestration for complex multi-step transactions</div>

<!--
<div dir="rtl" lang="fa">

⁨Choreography⁩ و ⁨Orchestration⁩ را مقایسه کنید. در رقص‌آرایی، هر سرویس مستقل به رویدادها واکنش نشان می‌دهد—مثل ⁨OrderPlaced⁩ که به ⁨PaymentCompleted⁩ و بعد ⁨OrderShipped⁩ می‌رسد. جداسازی بالاست، ولی دیدن و ردیابی کل گردش‌کار سخت می‌شود.

در ارکستراسیون، یک هماهنگ‌کننده‌ی مرکزی مثل ⁨Temporal⁩، ⁨AWS Step Functions⁩ یا ⁨Camunda⁩ هر گام را فرمان می‌دهد. وضعیت، تایم‌اوت و ⁨Retry⁩ شفاف‌اند، ولی هماهنگ‌کننده به همه‌ی گام‌ها وابسته می‌شود. قاعده‌ی سرانگشتی: برای جریان‌های ساده‌ی دو-سه مرحله‌ای ⁨Choreography⁩؛ برای تراکنش‌های چندمرحله‌ای پیچیده با جبران، ارکستراسیون منبع حقیقت واحدتری می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Observability</div>

# Observability in Asynchronous Architectures

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Correlation IDs</div>
    <div class="mt-3" style="font-family:var(--slidev-font-mono); font-size:0.82rem; line-height:1.4; color:#99f6e4; background:rgba(7,16,24,0.65); padding:0.75rem; border-radius:10px">
      &#123;<br>
      &nbsp;&nbsp;"correlationId": "req-7f3a",<br>
      &nbsp;&nbsp;"eventId": "evt-1",<br>
      &nbsp;&nbsp;"type": "OrderPlaced"<br>
      &#125;
    </div>
    <div class="mt-3" style="font-size:0.88rem; color:#d5e0ee; line-height:1.45">
      Inject at the root request · forward in every event envelope and log · rebuild the timeline in Jaeger / OpenTelemetry / Grafana
    </div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Consumer Lag</div>
    <svg viewBox="0 0 360 140" class="sc-svg mt-2" style="height:120px">
      <rect x="40" y="40" width="280" height="24" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <rect x="40" y="40" width="180" height="24" rx="8" fill="rgba(94,234,212,0.35)" />
      <text x="60" y="57" fill="#99f6e4" style="font-size:11px" font-weight="700">consumer offset</text>
      <circle cx="220" cy="52" r="7" fill="#f4c14a" />
      <text x="300" y="57" text-anchor="end" fill="#fde68a" style="font-size:11px" font-weight="700">head</text>
      <text x="180" y="100" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">lag = head − offset</text>
      <text x="180" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Growing lag → overwhelmed or blocked</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در سیستم ناهمزمان، وقتی چیزی بی‌صدا در پنج سرویس شکست می‌خورد، یک ⁨Stack Trace⁩ واحد کافی نیست. ⁨Correlation ID⁩ یا ⁨Request ID⁩ را از درخواست ریشه تزریق کنید، در هر پاکت رویداد و لاگ پایین‌دست جلو ببرید، و با ⁨Jaeger⁩، ⁨OpenTelemetry⁩ یا ⁨Grafana⁩ خط زمانی توزیع‌شده را دوباره بسازید.

متریک عملیاتی حیاتی دیگر ⁨Consumer Lag⁩ است: فاصله‌ی ⁨Offset⁩ مصرف‌کننده از سرِ لاگ ⁨Broker⁩. اگر ⁨Lag⁩ رشد کند، مصرف‌کننده یا اشباع شده یا مسدود است—مثلاً روی یک ⁨Poison Message⁩ گیر کرده. بدون این دو ابزار، اشکال‌زدایی رویدادمحور کور است.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When Should You Use Event-Driven Architecture?

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="260" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="240" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Great Fit</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">One event → many independent services</text>
    <text x="240" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Future consumers must be attachable</text>
    <text x="240" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Background work: fulfill · notify · analytics · IoT</text>
    <text x="240" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Traffic spikes needing queue buffering</text>
    <text x="240" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Decouple the critical path</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="410" height="260" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="685" y="60" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Poor Fit</text>
    <text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Client needs immediate query/response</text>
    <text x="685" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Small apps with few components</text>
    <text x="685" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Broker becomes needless operational tax</text>
    <text x="685" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">No observability / alerting readiness</text>
    <text x="685" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Direct sync APIs are often simpler</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Event-Driven Architecture⁩ گلوله‌ی جادویی نیست. وقتی یک رویداد باید کار را در چند سرویس مستقل راه بیندازد، توسعه‌پذیری آینده مهم است، کار پس‌زمینه دارید—ارسال، اعلان، آنالیتیکس، ⁨IoT⁩—یا پیک ترافیک به بافر صف نیاز دارد، تناسب خوبی دارد.

وقتی کلاینت جواب فوری می‌خواهد، اپلیکیشن کوچک با چند جزء است، یا تیم هنوز زیرساخت مشاهده‌پذیری و هشدار ندارد، ⁨Broker⁩ و ⁨Schema Registry⁩ و جدول ⁨Outbox⁩ فقط مالیات عملیاتی اضافه می‌کنند. برای پاسخ فوری از ⁨API⁩ همزمان مستقیم استفاده کنید و رویداد را برای کار ناهمزمان و جداسازی نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Takeaways
---

<div class="sc-kicker">Summary Checklist</div>

# Event-Driven Architecture: Summary Checklist

<div class="grid grid-cols-2 gap-4 mt-2">
  <div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.92rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">1 ·</span> Events are immutable past facts — name them accordingly</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.92rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">2 ·</span> Design consumers to be idempotent (at-least-once)</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.92rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">3 ·</span> Guarantee consistency with Transactional Outbox</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.92rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">4 ·</span> Route with partition keys for entity ordering</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem">
      <div style="font-size:0.92rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">5 ·</span> Protect with DLQs and Correlation IDs</div>
    </div>
  </div>
  <div class="sc-card good" style="padding:1rem; height:100%">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Practical takeaway</div>
    <svg viewBox="0 0 360 180" class="sc-svg mt-3" style="height:160px">
      <rect x="20" y="20" width="140" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="90" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Sync APIs</text>
      <text x="90" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">critical gates</text>
      <rect x="200" y="20" width="140" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="270" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Events</text>
      <text x="270" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">background work</text>
      <rect x="60" y="105" width="240" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="180" y="130" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Hybrid architecture</text>
      <text x="180" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">prerequisites sync · autonomy async</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی قوانین طلایی: رویداد را واقعیت تغییرناپذیر کسب‌وکار بدانید و با زمان گذشته نام بگذارید؛ در برابر تکراری با ⁨Idempotency⁩ دفاع کنید؛ از دوگانگی نوشتن با ⁨Transactional Outbox Pattern⁩ جلوگیری کنید؛ ترتیب موجودیت را با ⁨Partition Key⁩ حفظ کنید؛ و خط لوله را با ⁨DLQ⁩ و ⁨Correlation ID⁩ محافظت کنید.

نتیجه‌ی عملی: پیش‌نیازهای حیاتی را با ⁨API⁩ همزمان نگه دارید و کار پس‌زمینه‌ی مستقل را به رویداد بسپارید. معماری خودتان را مرور کنید—کجا زنجیره‌ی همزمان سفت شده و رویداد می‌تواند ⁨Coupling⁩ را کم کند؟ ممنون که تا پایان همراه بودید.

</div>
-->
