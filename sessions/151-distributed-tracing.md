---
theme: default
title: Distributed Tracing
info: |
  Distributed Tracing: Track single request journeys across microservices —
  System Design Fundamentals, Session 151. A Persian-narrated educational video
  covering the 6-second checkout dilemma, traces and spans, span anatomy,
  attributes and events, span trees, W3C Trace Context propagation, async
  queues and thread/span-link boundaries, waterfall reading and the critical
  path, parallel vs serial duration, sequential and N+1 structural patterns,
  automatic vs manual instrumentation, the tracing pipeline, scale math and
  sampling (head, tail, combined), cardinality and privacy hygiene, triad
  correlation with logs and metrics, and operational challenges. All slide
  text is English; speaker notes are Persian.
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
  ogTitle: Distributed Tracing
  ogDescription: Track single request journeys across microservices with spans, propagation, and sampling
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 151</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Distributed<br>Tracing<br><span style="color:#f4c14a">One Request, Many Hops</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Track single request journeys across microservices
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">Checkout · 6.0 s → one waterfall</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="40" width="70" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="55" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">GW</text>
    <rect x="105" y="40" width="70" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="140" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">Order</text>
    <rect x="190" y="40" width="70" height="36" rx="8" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="225" y="63" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="800">Pay</text>
    <rect x="275" y="40" width="70" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="310" y="63" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">Fraud</text>
    <rect x="360" y="40" width="70" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="395" y="63" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">DB</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="20" y="115" fill="#bae6fd" style="font-size:11px" font-weight="700">GW</text>
    <rect x="70" y="100" width="360" height="18" rx="4" fill="#7dd3fc" />
    <text x="20" y="145" fill="#99f6e4" style="font-size:11px" font-weight="700">Ord</text>
    <rect x="85" y="130" width="340" height="18" rx="4" fill="#5eead4" />
    <text x="20" y="175" fill="#fdba74" style="font-size:11px" font-weight="700">Pay</text>
    <rect x="100" y="160" width="300" height="18" rx="4" fill="#fb923c" />
    <text x="20" y="205" fill="#fecaca" style="font-size:11px" font-weight="700">Frd</text>
    <rect x="115" y="190" width="270" height="18" rx="4" fill="#fb7185" />
    <text x="400" y="205" fill="#fecaca" style="font-size:11px" font-weight="800">5s</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="40" y="240" width="380" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="230" y="265" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Metrics blur · logs isolate · traces connect</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاه‌ویکم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨Distributed Tracing⁩ است: دنبال‌کردن سفر یک درخواست واحد میان میکروسرویس‌ها.

کاربر روی ⁨checkout⁩ می‌زند؛ درخواست از دروازه، سفارش، پرداخت، ⁨fraud check⁩ و پایگاه‌داده می‌گذرد—ولی ناگهان شش ثانیه طول می‌کشد. متریک‌ها فقط موج خفیف تأخیر می‌دهند و لاگ‌ها روی ماشین‌های جدا بدون شناسه‌ی مشترک‌اند. نه جمع‌ها و نه رویدادهای جدا می‌گویند آن شش ثانیه کجا رفته. در حدود چهارده دقیقه، ⁨span⁩، انتشار زمینه، آبشار، نمونه‌برداری، و وصل به لاگ و متریک را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Crisis
---

<div class="sc-kicker">Motivating Crisis</div>

# The 6-Second Checkout Dilemma

<div class="sc-lead">One request · many hops · metrics ripple · logs stay siloed</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="20" width="100" height="48" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="70" y="49" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Checkout</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="130" :y1="44" :x2="160" :y2="44" color="#3a4d68" :width="2" />
    <rect x="170" y="20" width="95" height="48" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="217" y="49" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Gateway</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="275" :y1="44" :x2="305" :y2="44" color="#3a4d68" :width="2" />
    <rect x="315" y="20" width="90" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="360" y="49" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Order</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="360" :y1="78" :x2="300" :y2="115" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="360" :y1="78" :x2="420" :y2="115" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="360" :y1="78" :x2="540" :y2="115" color="#3a4d68" :width="1.8" />
    <rect x="230" y="120" width="95" height="42" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="277" y="146" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">Inventory</text>
    <rect x="360" y="120" width="95" height="42" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="407" y="146" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="800">Payment</text>
    <rect x="490" y="120" width="100" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="540" y="146" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">Fraud</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="407" :y1="172" :x2="360" :y2="205" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="407" :y1="172" :x2="500" :y2="205" color="#3a4d68" :width="1.8" />
    <rect x="300" y="210" width="90" height="38" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="345" y="234" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Database</text>
    <rect x="450" y="210" width="90" height="38" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="495" y="234" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Queue</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="40" width="280" height="200" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="760" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">What you see</text>
    <text x="760" y="110" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">6.0 s</text>
    <text x="760" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Metrics: mild latency ↑</text>
    <text x="760" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Logs: per-machine silos</text>
    <text x="760" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">No shared request ID</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک کلیک ⁨checkout⁩ مسیر درازی را طی می‌کند: ⁨API Gateway⁩، سرویس سفارش، موجودی، پرداخت، ⁨fraud check⁩، پایگاه‌داده، و صف پیام. ناگهان همان مسیر شش ثانیه می‌شود.

متریک‌ها روی چند سرویس فقط افزایش ملایم تأخیر نشان می‌دهند—چون میانگین روی هزاران درخواست است، گلوگاه یک درخواست خاص محو می‌شود. لاگ‌ها هم روی ماشین‌های جدا هستند و شناسه‌ی مشترکی ندارند که خط‌ها را به هم بدوزد. نتیجه‌ی عملیاتی: نه متریک و نه لاگ به‌تنهایی نمی‌گوید آن شش ثانیه داخل کدام پرش صرف شده. این همان بحران دیباگ توزیع‌شده است که ⁨tracing⁩ برایش ساخته شده.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Definition</div>

# What Is Distributed Tracing?

<div class="sc-lead">Trace = end-to-end journey · Span = one timed operation · Dapper → Zipkin / Jaeger → OpenTelemetry</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Trace</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Complete record of one request across services</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#93a6bd">The whole checkout story</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Span</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Single operation: HTTP, RPC, or DB query</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#93a6bd">Start · duration · status</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="20" width="180" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="130" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Dapper</text>
    <text x="130" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Google · 2010</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="235" :y1="55" :x2="280" :y2="55" color="#3a4d68" :width="2" />
    <rect x="290" y="20" width="200" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="390" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Zipkin · Jaeger</text>
    <text x="390" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">open-source engines</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="505" :y1="55" :x2="550" :y2="55" color="#3a4d68" :width="2" />
    <rect x="560" y="20" width="300" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="710" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">OpenTelemetry</text>
    <text x="710" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">modern instrumentation standard</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Distributed tracing⁩ یعنی ثبت سفر سرتاسری یک درخواست واحد در چند سرویس. ⁨Trace⁩ همان رکورد کامل آن سفر است؛ ⁨Span⁩ یک عملیات محدود مثل مدیریت درخواست ⁨HTTP⁩، تماس ⁨RPC⁩، یا کوئری پایگاه‌داده است که زمان شروع، مدت، و وضعیت موفق یا خطا را نگه می‌دارد.

از نظر تاریخچه، مقاله‌ی ⁨Dapper⁩ گوگل در سال ۲۰۱۰ مفهوم را عمومی کرد؛ بعد موتورهای متن‌باز ⁨Zipkin⁩ و ⁨Jaeger⁩ آمدند؛ و امروز استاندارد غالب ابزارگذاری ⁨OpenTelemetry⁩ است. وقتی این واژه‌ها را می‌شنوید، منظور همان ایده‌ی ساده است: یک درخواست، یک داستان متصل از ⁨span⁩ها.

</div>
-->

---
layout: default
class: sc
section: Spans
---

<div class="sc-kicker">Span Schema</div>

# Anatomy of a Span

<div class="sc-lead">IDs link the tree · timestamps bound work · status and metadata explain outcomes</div>

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th>Field</th>
      <th>Example</th>
      <th>Role</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.03s"><td class="sc-mono">Trace ID</td><td class="sc-mono" style="font-size:0.75rem">4bf92f3577b34da6a3ce929d0e0e4736</td><td>Shared by all spans in one trace</td></tr>
    <tr class="sc-in" style="--d:.06s"><td class="sc-mono">Span ID</td><td class="sc-mono">00f067aa0ba902b7</td><td>Uniquely identifies this operation</td></tr>
    <tr class="sc-in" style="--d:.09s"><td class="sc-mono">Parent Span ID</td><td>empty on root</td><td>Points to the causing span</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Name</td><td class="sc-mono">POST /checkout</td><td>Short operational label</td></tr>
    <tr class="sc-in" style="--d:.15s"><td>Start / End</td><td>exact timestamps</td><td>Bounds of the operation</td></tr>
    <tr class="sc-in" style="--d:.18s"><td>Status</td><td class="sc-mono">OK</td><td>or <span class="sc-mono">ERROR</span></td></tr>
    <tr class="sc-in" style="--d:.21s"><td>Attributes</td><td class="sc-mono">order.id=842</td><td>Key-value context</td></tr>
    <tr class="sc-in" style="--d:.24s"><td>Events</td><td>retry scheduled</td><td>Timestamped in-span notes</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

هر ⁨span⁩ چند فیلد کلیدی دارد. ⁨Trace ID⁩ برای همه‌ی ⁨span⁩های همان درخواست مشترک است—مثل ⁨4bf92f…4736⁩. ⁨Span ID⁩ این عملیات خاص را یکتا می‌کند. ⁨Parent Span ID⁩ به ⁨span⁩ مسبب اشاره می‌کند؛ برای اولین ⁨span⁩ خالی است و همان را ⁨root span⁩ می‌نامیم.

نام کوتاه عملیاتی است مثل ⁨POST /checkout⁩ یا ⁨SELECT orders⁩. زمان شروع و پایان مرز دقیق کار را می‌سازند. وضعیت ⁨OK⁩ یا ⁨ERROR⁩ است. ⁨Attributes⁩ جفت‌های کلید-مقدار زمینه‌اند، و ⁨Events⁩ یادداشت‌های زمان‌دار داخل همان ⁨span⁩. با همین اسکما، بعداً درخت و آبشار ساخته می‌شود.

</div>
-->

---
layout: default
class: sc
section: Spans
---

<div class="sc-kicker">Context Inside a Span</div>

# Span Attributes and Events

<div class="sc-lead">Attributes for search · events for in-span moments without a child span</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in sc-mono" style="--d:.06s; padding:0.9rem 1rem; font-size:0.78rem; line-height:1.55">
    <div style="color:#93a6bd">// span snippet</div>
    <div style="color:#eaf0f8">name: "POST /checkout"</div>
    <div style="color:#99f6e4">status: "ERROR"</div>
    <div style="color:#bae6fd">attributes:</div>
    <div style="color:#fde68a">&nbsp;&nbsp;http.response.status_code: 500</div>
    <div style="color:#fde68a">&nbsp;&nbsp;order.id: 842</div>
    <div style="color:#c7d2fe">events:</div>
    <div style="color:#fecaca">&nbsp;&nbsp;[t+120ms] retry scheduled</div>
    <div style="color:#fecaca">&nbsp;&nbsp;[t+340ms] exception thrown</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Attributes</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">Filter traces by status code or order ID</div>
    <div class="sc-card-title mt-5" style="font-size:1.1rem; color:#fecaca">Events</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">Annotate retries and exceptions without spawning a full child span</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Attributes⁩ زمینه را برای جست‌وجو می‌سازند: مثلاً ⁨http.response.status_code=500⁩ یا ⁨order.id=842⁩. وقتی در رابط کاربری می‌گردید «کدام سفارش ۵۰۰ داد؟»، همین فیلدها مسیر را کوتاه می‌کنند.

⁨Events⁩ یادداشت‌های زمان‌دار داخل همان ⁨span⁩اند—مثل «زمان‌بندی ⁨retry⁩» یا «پرتاب استثنا». نیازی نیست برای هر لحظه‌ی داخلی یک ⁨span⁩ فرزند بسازید؛ گاهی یک رویداد کافی است. این دو لایه، اسکمای خشک ⁨span⁩ را به داستان قابل‌تحقیق تبدیل می‌کنند بدون اینکه درخت را بیش از حد شلوغ کنند.

</div>
-->

---
layout: default
class: sc
section: Spans
---

<div class="sc-kicker">Causal Structure</div>

# How Spans Form a Directed Tree

<div class="sc-lead">Root at the gateway · children follow causal calls · siblings share a parent</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="320" y="10" width="280" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="460" y="37" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Gateway · root span</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="460" :y1="62" :x2="460" :y2="88" color="#3a4d68" :width="2" />
    <rect x="320" y="95" width="280" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="121" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Order service</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="400" :y1="145" :x2="240" :y2="175" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="145" :x2="680" :y2="175" color="#3a4d68" :width="2" />
    <rect x="130" y="185" width="200" height="38" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="230" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Inventory reserve</text>
    <rect x="580" y="185" width="200" height="38" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="680" y="210" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Payment service</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="640" :y1="233" :x2="560" :y2="250" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="720" :y1="233" :x2="800" :y2="250" color="#3a4d68" :width="1.8" />
    <rect x="470" y="248" width="150" height="22" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="545" y="264" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Fraud check</text>
    <rect x="740" y="248" width="120" height="22" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="800" y="264" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">DB query</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ارجاع والد-فرزند، درخت علّی اجرا را می‌سازد. ⁨Root span⁩ را ⁨API Gateway⁩ می‌سازد؛ فرزندش سرویس سفارش است؛ زیر سفارش دو هم‌نیا دارید: رزرو موجودی و سرویس پرداخت. زیر پرداخت، ⁨fraud check⁩ و کوئری پایگاه‌داده تو در تو می‌نشینند.

این ساختار فقط زیبا نیست—نشان می‌دهد کدام کار کدام کار را شروع کرده. وقتی بعداً آبشار را می‌خوانید، تورفتگی همان سلسله‌مراتب درخت است. بدون ⁨Parent Span ID⁩، فقط مجموعه‌ای از میله‌های زمانی دارید؛ با آن، داستان علّی یکپارچه می‌شود.

</div>
-->

---
layout: default
class: sc
section: Propagation
---

<div class="sc-kicker">Cross-Service Identity</div>

# Context Propagation Fundamentals

<div class="sc-lead">Caller injects Trace ID + parent Span ID · receiver starts a child · drop the header and the trace splits</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="220" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="150" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Order</text>
    <text x="150" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">inject into headers</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="275" :y1="90" :x2="360" :y2="90" color="#f4c14a" :width="2.4" flow label="trace context" :ly="-16" labelColor="#fde68a" :labelSize="12" />
    <rect x="370" y="40" width="220" height="100" rx="14" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2" />
    <text x="480" y="80" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Payment</text>
    <text x="480" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">extract → child span</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="605" :y1="90" :x2="690" :y2="90" color="#f4c14a" :width="2.4" flow label="updated parent" :ly="-16" labelColor="#fde68a" :labelSize="12" />
    <rect x="700" y="40" width="190" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="795" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Fraud</text>
    <text x="795" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same Trace ID</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="208" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Drop the header → downstream starts a new root · fragmented traces</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرویس پایین‌دست از کجا می‌فهمد به کدام ⁨trace⁩ تعلق دارد؟ فراخواننده زمینه را—یعنی ⁨Trace ID⁩ و ⁨Span ID⁩ والد—داخل هدرهای درخواست تزریق می‌کند. گیرنده ⁨traceparent⁩ را می‌خواند، یک ⁨span⁩ فرزند با والدِ همان شناسه‌ی دریافتی می‌سازد، و برای تماس بعدی زمینه را به‌روز می‌کند.

اگر سرویسی هدر را دور بیندازد، پایین‌دست فکر می‌کند درخواست جدیدی شروع شده و یک ⁨root span⁩ تازه می‌سازد. آن‌وقت ⁨trace⁩ سرتاسری به تکه‌های بی‌ربط شکسته می‌شود و دوباره با پازل سرویس‌های جدا می‌مانید. انتشار زمینه، ستون فقرات ⁨tracing⁩ است.

</div>
-->

---
layout: default
class: sc
section: Propagation
---

<div class="sc-kicker">W3C Standard</div>

# The W3C Trace Context Standard

<div class="sc-lead"><span class="sc-mono">traceparent</span> carries identity · <span class="sc-mono">tracestate</span> passes vendor state unmodified</div>

<div class="sc-card sc-in sc-mono mt-2" style="--d:.06s; padding:0.95rem 1.1rem; font-size:0.9rem; line-height:1.7">
  <div style="color:#93a6bd">traceparent:</div>
  <div style="color:#fde68a; word-break:break-all">00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01</div>
  <div class="mt-3" style="color:#eaf0f8; font-family:Outfit,sans-serif; font-size:0.95rem">
    <span style="color:#bae6fd">version</span>
    · <span style="color:#99f6e4">trace_id</span>
    · <span style="color:#fdba74">parent_id</span>
    · <span style="color:#fecaca">trace_flags</span> <span style="color:#93a6bd">(sampled bit)</span>
  </div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">tracestate</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Optional vendor-specific state</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#93a6bd">App code passes it through unmodified</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Sampled flag</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Coordinates keep-or-drop across services</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.88rem; color:#fde68a">…-01 → sampled</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

استاندارد ⁨W3C Trace Context⁩ دو هدر دارد. ⁨traceparent⁩ به شکل ⁨version-trace_id-parent_id-trace_flags⁩ است؛ مثال اسلاید: ⁨00-4bf9…-00f0…-01⁩. چهار بخش یعنی نسخه، شناسه‌ی کل ⁨trace⁩، شناسه‌ی ⁨span⁩ والد، و پرچم‌ها که شامل بیت ⁨sampled⁩ است.

⁨tracestate⁩ اختیاری است و وضعیت فروشنده‌محور را حمل می‌کند؛ کد اپلیکیشن معمولاً آن را دست‌نخورده پاس می‌دهد. بیت نمونه‌برداری مهم است چون همه‌ی سرویس‌های مسیر باید روی «نگه دار یا دور بریز» هماهنگ باشند. بدون این استاندارد مشترک، هر فروشنده هدر خودش را اختراع می‌کرد و زنجیره می‌شکست.

</div>
-->

---
layout: default
class: sc
section: Async
---

<div class="sc-kicker">Async Boundaries</div>

# Async Propagation: Message Queues

<div class="sc-lead">Publish with context in message metadata · extract on consume · otherwise shipping starts a new trace</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="50" width="200" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="130" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Order</text>
    <text x="130" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">publish event</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="245" :y1="95" :x2="330" :y2="95" color="#f4c14a" :width="2.2" flow label="headers" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="340" y="40" width="240" height="110" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Queue</text>
    <text x="460" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">order placed</text>
    <text x="460" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ trace context metadata</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="595" :y1="95" :x2="680" :y2="95" color="#f4c14a" :width="2.2" flow label="extract" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="690" y="50" width="200" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="790" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shipping</text>
    <text x="790" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same Trace ID</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="185" width="680" height="50" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="216" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Omit context → consumer creates a brand-new root seconds later</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مرزهای ناهمگام، جایی‌اند که ⁨trace⁩ زیاد می‌شکند. سرویس سفارش رویداد ⁨order placed⁩ را منتشر می‌کند و ثانیه‌ها بعد سرویس ارسال آن را مصرف می‌کند. اگر زمینه داخل هدر یا متادیتای پیام نباشد، ارسال فکر می‌کند داستان تازه‌ای شروع شده و ⁨root span⁩ جدید می‌سازد.

درمان مشخص است: هنگام ⁨publish⁩ زمینه را در متادیتای پیام تزریق کنید و هنگام ⁨consume⁩ استخراج کنید تا کار ناهمگام به همان ⁨Trace ID⁩ وصل بماند. صف‌ها و ⁨broker⁩ها باید مثل تماس ⁨HTTP⁩، حامل هویت درخواست باشند—وگرنه آبشار سرتاسری قطع می‌شود.

</div>
-->

---
layout: default
class: sc
section: Async
---

<div class="sc-kicker">Threads &amp; Batches</div>

# Async Propagation: Threads and Span Links

<div class="sc-lead">Thread pools need explicit context · batches use span links instead of one misleading parent</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Thread pools</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.82rem; color:#fde68a">submit(task)</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Context is not ambient across threads</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#93a6bd">Propagate via thread-local copy or task wrappers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Batch consume</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">One worker handles many messages</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#fecaca">Single parent is misleading</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#fde68a">Use span links to many inbound contexts</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="20" width="160" height="55" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="120" y="52" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">msg A · B · C</text>
    <ScArrow :x1="215" :y1="48" :x2="300" :y2="48" color="#3a4d68" :width="2" />
    <rect x="310" y="15" width="280" height="65" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="450" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">batch.process span</text>
    <text x="450" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:11px">links → A, B, C contexts</text>
    <ScArrow :x1="605" :y1="48" :x2="690" :y2="48" color="#3a4d68" :width="2" />
    <rect x="700" y="20" width="180" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="790" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">not one parent</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داخل یک فرایند هم زمینه می‌تواند گم شود. وقتی کار را به ⁨thread pool⁩ یا نخ پس‌زمینه می‌سپارید، وضعیت ⁨thread-local⁩ به‌صورت خودکار نمی‌رود مگر صریح کپی یا در پوشش وظیفه بسته‌بندی شود.

در مصرف دسته‌ای، کارگر چند پیام را یکجا پردازش می‌کند. انتخاب یک پیام به‌عنوان تنها والد گمراه‌کننده است چون بقیه نادیده می‌مانند. سیستم‌های ⁨tracing⁩ از ⁨span links⁩ استفاده می‌کنند تا ⁨span⁩ پردازش دسته را به چند زمینه‌ی ورودی وصل کنند—رابطه‌ی چندبه‌یک بدون تحریف درخت والد-فرزند کلاسیک.

</div>
-->

---
layout: default
class: sc
section: Waterfall
---

<div class="sc-kicker">Reading Traces</div>

# Reading the Trace Waterfall

<div class="sc-lead">6.0 s total · Order 5.9 s · Payment 5.5 s · Fraud check 5.0 s — the bottleneck</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <text x="140" y="28" fill="#93a6bd" style="font-size:12px">Service</text>
    <text x="520" y="28" fill="#93a6bd" style="font-size:12px">0s ········································· 6s</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <text x="20" y="62" fill="#bae6fd" style="font-size:12px" font-weight="700">Gateway</text>
    <rect x="140" y="45" width="720" height="24" rx="5" fill="#7dd3fc" />
    <text x="870" y="62" fill="#bae6fd" style="font-size:11px" font-weight="700">6.0s</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="20" y="98" fill="#99f6e4" style="font-size:12px" font-weight="700">Order</text>
    <rect x="155" y="81" width="700" height="24" rx="5" fill="#5eead4" />
    <text x="870" y="98" fill="#99f6e4" style="font-size:11px" font-weight="700">5.9s</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="20" y="134" fill="#c7d2fe" style="font-size:12px" font-weight="700">Inventory</text>
    <rect x="170" y="117" width="40" height="24" rx="5" fill="#a5b4fc" />
    <text x="220" y="134" fill="#93a6bd" style="font-size:11px">80ms</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="20" y="170" fill="#fdba74" style="font-size:12px" font-weight="700">Payment</text>
    <rect x="210" y="153" width="620" height="24" rx="5" fill="#fb923c" />
    <text x="845" y="170" fill="#fdba74" style="font-size:11px" font-weight="700">5.5s</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="20" y="206" fill="#fecaca" style="font-size:12px" font-weight="700">Fraud</text>
    <rect x="230" y="189" width="560" height="24" rx="5" fill="#fb7185" />
    <text x="805" y="206" fill="#fecaca" style="font-size:11px" font-weight="800">5.0s</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="20" y="242" fill="#fde68a" style="font-size:12px" font-weight="700">DB</text>
    <rect x="240" y="225" width="30" height="24" rx="5" fill="#f4c14a" />
    <text x="280" y="242" fill="#93a6bd" style="font-size:11px">40ms</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آبشار میله‌های افقی است: موقعیت شروع زمان، طول برابر مدت، و تورفتگی برابر سلسله‌مراتب والد-فرزند. در مثال ⁨checkout⁩: کل مسیر شش ثانیه، سفارش حدود پنج و نه دهم، موجودی هشتاد میلی‌ثانیه، پرداخت پنج و نیم، کوئری پایگاه‌داده چهل میلی‌ثانیه، و ⁨fraud check⁩ پنج ثانیه.

تریاژ روشن است: گلوگاه سرویس ⁨fraud check⁩ یا مسیر شبکه به آن است—نه موجودی و نه پایگاه‌داده. بدون آبشار، فقط می‌دانستید «کند شدیم»؛ با آبشار می‌بینید پنج ثانیه کجا نشسته. قدم بعدی تحقیق همان سرویس است، نه بهینه‌سازی کور همه‌ی پرش‌ها.

</div>
-->

---
layout: default
class: sc
section: Waterfall
---

<div class="sc-kicker">Latency Math</div>

# The Critical Path

<div class="sc-lead">Gateway → Order → Payment → Fraud = 6.0 s · Halving Inventory (80→40 ms) changes nothing</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="840" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Critical path</text>
    <text x="460" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Gateway → Order → Payment → Fraud check = 6.0 s</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="125" width="400" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="240" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Non-critical</text>
    <text x="240" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Inventory = 80 ms</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="125" width="400" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="680" y="165" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Optimize Inventory → 40 ms</text>
    <text x="680" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">End-to-end still 6.0 s</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر بحرانی دنباله‌ی ⁨span⁩های وابسته است که مدت کل درخواست را تعیین می‌کنند: دروازه به سفارش به پرداخت به ⁨fraud check⁩—جمعاً همان شش ثانیه. موجودی روی مسیر بحرانی نیست؛ هم‌زمان یا بیرون از زنجیره‌ی تعیین‌کننده نشسته.

اگر موجودی را از هشتاد به چهل میلی‌ثانیه نصف کنید، مدت سرتاسری همچنان شش ثانیه می‌ماند. این درس عملیاتی حیاتی است: بهینه‌سازی غیرمسیر بحرانی، تأخیر کاربر را جابه‌جا نمی‌کند. اول آبشار را بخوانید، مسیر بحرانی را علامت بزنید، بعد همان زنجیره را هدف بگیرید.

</div>
-->

---
layout: default
class: sc
section: Waterfall
---

<div class="sc-kicker">Concurrency</div>

# Parallel Spans vs. Serial Duration

<div class="sc-lead">Trace duration ≠ sum of span durations · five 200 ms calls can finish in ~250 ms</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="230" y="30" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Serial · 200 ms × 5 = 1000 ms</text>
    <rect x="40" y="50" width="80" height="22" rx="4" fill="#fb7185" />
    <rect x="130" y="50" width="80" height="22" rx="4" fill="#fb7185" />
    <rect x="220" y="50" width="80" height="22" rx="4" fill="#fb7185" />
    <rect x="310" y="50" width="80" height="22" rx="4" fill="#fb7185" />
    <rect x="400" y="50" width="80" height="22" rx="4" fill="#fb7185" />
    <text x="500" y="66" fill="#fecaca" style="font-size:12px" font-weight="700">1000 ms</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="230" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Parallel · finish ≈ 250 ms</text>
    <rect x="40" y="140" width="80" height="18" rx="4" fill="#5eead4" />
    <rect x="40" y="162" width="80" height="18" rx="4" fill="#5eead4" />
    <rect x="40" y="184" width="80" height="18" rx="4" fill="#5eead4" />
    <rect x="40" y="206" width="80" height="18" rx="4" fill="#5eead4" />
    <rect x="40" y="228" width="80" height="18" rx="4" fill="#5eead4" />
    <text x="140" y="190" fill="#99f6e4" style="font-size:12px" font-weight="700">~250 ms wall time</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="520" y="110" width="360" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="700" y="155" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Do not sum bars blindly</text>
    <text x="700" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Overlap shrinks wall-clock</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدت ⁨trace⁩ برابر جمع ساده‌ی مدت همه‌ی ⁨span⁩ها نیست—مخصوصاً وقتی کار موازی انجام می‌شود. پنج تماس دویست میلی‌ثانیه‌ای اگر سریالی باشند هزار میلی‌ثانیه می‌شوند؛ اگر موازی باشند، زمان دیوار تقریباً دویست و پنجاه میلی‌ثانیه است نه هزار.

روی آبشار، هم‌پوشانی میله‌ها را ببینید. اگر کسی جمع طول میله‌ها را به‌عنوان تأخیر کاربر گزارش کند، تصویر غلط می‌سازد. واحد درست برای تجربه‌ی کاربر، زمان دیوار از شروع ⁨root⁩ تا پایان آخرین کار وابسته است—همان چیزی که مسیر بحرانی خلاصه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Anti-Patterns</div>

# Structural Patterns: Unnecessary Sequential Work

<div class="sc-lead">Independent inventory, pricing, and shipping calls run serially — parallelize them</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="250" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Before · sequential</text>
    <text x="40" y="60" fill="#c7d2fe" style="font-size:11px">Inv</text>
    <rect x="90" y="45" width="120" height="22" rx="4" fill="#a5b4fc" />
    <text x="40" y="95" fill="#fdba74" style="font-size:11px">Price</text>
    <rect x="220" y="80" width="120" height="22" rx="4" fill="#fb923c" />
    <text x="40" y="130" fill="#99f6e4" style="font-size:11px">Ship</text>
    <rect x="350" y="115" width="120" height="22" rx="4" fill="#5eead4" />
    <text x="490" y="130" fill="#fecaca" style="font-size:12px" font-weight="700">~3× longer</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="700" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">After · parallel</text>
    <text x="540" y="70" fill="#c7d2fe" style="font-size:11px">Inv</text>
    <rect x="590" y="55" width="120" height="18" rx="4" fill="#a5b4fc" />
    <text x="540" y="100" fill="#fdba74" style="font-size:11px">Price</text>
    <rect x="590" y="85" width="120" height="18" rx="4" fill="#fb923c" />
    <text x="540" y="130" fill="#99f6e4" style="font-size:11px">Ship</text>
    <rect x="590" y="115" width="120" height="18" rx="4" fill="#5eead4" />
    <text x="730" y="130" fill="#99f6e4" style="font-size:12px" font-weight="700">max(span)</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Traces expose design flaws that metrics alone hide</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Trace⁩ها فقط گلوگاه را نشان نمی‌دهند؛ الگوی ساختاری بد را هم فاش می‌کنند. سرویس سفارش ممکن است موجودی، قیمت‌گذاری، و ارسال را پشت‌سرهم صدا بزند در حالی که مستقل‌اند و می‌توانند موازی شوند.

روی آبشار، سه میله‌ی پشت‌هم می‌بینید که هر کدام منتظر قبلی است. بعد از موازی‌سازی، مدت تقریباً برابر طولانی‌ترین فرزند می‌شود نه جمع سه تا. متریک میانگین شاید فقط «کمی کند» بگوید؛ آبشار دقیقاً می‌گوید طراحی سریالی کجا وقت می‌سوزاند. همین دیدن ساختار، ارزش ⁨tracing⁩ برای بازطراحی است.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Anti-Patterns</div>

# Structural Patterns: The N+1 Query Problem

<div class="sc-lead">1 order query + 50 item queries vs. one batched query — repetitive waterfall cascades</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="280" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">N+1 cascade</text>
    <text x="40" y="58" fill="#fde68a" style="font-size:11px">Order</text>
    <rect x="100" y="42" width="100" height="20" rx="4" fill="#f4c14a" />
    <text x="40" y="90" fill="#bae6fd" style="font-size:11px">Item1</text>
    <rect x="210" y="74" width="50" height="16" rx="3" fill="#7dd3fc" />
    <rect x="270" y="74" width="50" height="16" rx="3" fill="#7dd3fc" />
    <rect x="330" y="74" width="50" height="16" rx="3" fill="#7dd3fc" />
    <rect x="390" y="74" width="50" height="16" rx="3" fill="#7dd3fc" />
    <rect x="450" y="74" width="50" height="16" rx="3" fill="#7dd3fc" />
    <text x="520" y="88" fill="#93a6bd" style="font-size:11px">… ×50</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="700" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Batched</text>
    <text x="580" y="70" fill="#fde68a" style="font-size:11px">Order</text>
    <rect x="640" y="54" width="90" height="20" rx="4" fill="#f4c14a" />
    <text x="580" y="110" fill="#99f6e4" style="font-size:11px">Items</text>
    <rect x="640" y="94" width="180" height="20" rx="4" fill="#5eead4" />
    <text x="740" y="130" fill="#99f6e4" style="font-size:11px" font-weight="700">1 query</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="80" y="165" width="760" height="65" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Same pattern appears in RPC fan-out: 1 list + N detail calls</text>
    <text x="460" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Also watch hidden retries and uncontrolled fan-out</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مشکل کلاسیک ⁨N+1⁩ روی آبشار مثل آبشار ریزه‌ای تکراری دیده می‌شود: یک کوئری سفارش، بعد پنجاه کوئری تکی برای اقلام، به‌جای یک کوئری دسته‌ای. همان الگو در ⁨RPC⁩ هم هست: یک فهرست و بعد انبوه تماس جزئیات.

⁨Trace⁩ همچنین ⁨retry⁩های پنهان، وابستگی‌های غیرمنتظره، و ⁨fan-out⁩ کنترل‌نشده را نشان می‌دهد—چیزهایی که در متریک میانگین گم می‌شوند. وقتی میله‌های هم‌شکل پشت‌سرهم ردیف می‌شوند، زنگ خطر طراحی دیتابیس یا کلاینت را بشنوید و به دسته‌بندی یا جوین فکر کنید.

</div>
-->

---
layout: default
class: sc
section: Instrumentation
---

<div class="sc-kicker">Instrumentation</div>

# Automatic vs. Manual Instrumentation

<div class="sc-lead">Libraries cover frameworks and clients · manual spans name business work for incidents</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Automatic</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">OpenTelemetry + libraries</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">HTTP / gRPC clients</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">DB drivers · message queues</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem; color:#93a6bd">Plumbing out of the box</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Manual spans</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">Business logic is opaque to auto</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.9rem; color:#99f6e4">discount calculation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Address validation · pricing (2s)</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem; color:#fecaca">Name in incident vocabulary</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ابزارگذاری خودکار با ⁨OpenTelemetry⁩ و کتابخانه‌ها، چارچوب‌ها، کلاینت‌های ⁨HTTP/gRPC⁩، درایور پایگاه‌داده، و صف پیام را پوشش می‌دهد—لولهکشی شبکه و ⁨I/O⁩ از جعبه بیرون می‌آید.

اما منطق کسب‌وکار برای ابزار خودکار اغلب یک بلوک مات است: محاسبه‌ی دوثانیه‌ای قیمت یا اعتبارسنجی آدرس دیده نمی‌شود مگر ⁨span⁩ دستی بسازید. نام دستی را با واژگان حادثه بگذارید—مثل ⁨discount calculation⁩—نه با مقادیر پرتکراری که در نام جا می‌گیرند. خودکار و دستی مکمل‌اند: یکی زیرساخت را می‌بیند، دیگری دامنه‌ی محصول را.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Ingestion Path</div>

# End-to-End Tracing Architecture

<div class="sc-lead">App library + async exporter → Collector → Backend → Search / waterfall UI</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="15" y="55" width="190" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="110" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1 · Applications</text>
    <text x="110" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">library · bg exporter</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="220" :y1="105" :x2="255" :y2="105" color="#3a4d68" :width="2" flow />
    <rect x="265" y="55" width="190" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="360" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">2 · Collector</text>
    <text x="360" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">batch · filter</text>
    <text x="360" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">enrich · sample</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="470" :y1="105" :x2="505" :y2="105" color="#3a4d68" :width="2" flow />
    <rect x="515" y="55" width="190" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="610" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">3 · Backend</text>
    <text x="610" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Jaeger · Zipkin</text>
    <text x="610" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Tempo · vendors</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="720" :y1="105" :x2="755" :y2="105" color="#3a4d68" :width="2" flow />
    <rect x="765" y="55" width="140" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="835" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">4 · UI</text>
    <text x="835" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">waterfall</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="100" y="185" width="720" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="216" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Exporter must not block user requests · backend joins spans by Trace ID</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معماری پایپ‌لاین چهار لایه دارد. در اپلیکیشن، کتابخانه‌ی ⁨tracing⁩ ⁨span⁩ها را در حافظه ثبت می‌کند و ⁨exporter⁩ پس‌زمینه دسته‌ها را ناهمگام می‌فرستد—بدون مسدود کردن درخواست کاربر. ⁨Collector⁩ مثل ⁨OpenTelemetry Collector⁩ دسته‌بندی، فیلتر، غنی‌سازی، و نمونه‌برداری می‌کند.

بک‌اند—⁨Jaeger⁩، ⁨Zipkin⁩، ⁨Grafana Tempo⁩، یا فروشنده‌ی مدیریت‌شده—⁨span⁩ها را ذخیره و با ⁨Trace ID⁩ به هم می‌چسباند، چون هر سرویس مستقل export می‌کند. رابط کاربری جست‌وجو و آبشار را نشان می‌دهد. درک این مسیر کمک می‌کند بفهمید تأخیر مشاهده‌پذیری از کجا می‌آید و کجا باید نمونه بردارید.

</div>
-->

---
layout: default
class: sc
section: Sampling
---

<div class="sc-kicker">Scale</div>

# The High-Scale Tracing Dilemma

<div class="sc-lead">50,000 req/s × 20 spans/req = 1,000,000 spans/s · 1% sampling → 10,000 spans/s</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="260" height="160" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="170" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Full capture</text>
    <text x="170" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">1M spans/s</text>
    <text x="170" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cost-prohibitive</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="330" y="40" width="260" height="160" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Math</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">50k req/s</text>
    <text x="460" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">× 20 spans</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="40" width="260" height="160" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="750" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">1% sample</text>
    <text x="750" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">10k spans/s</text>
    <text x="750" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">representative · cheaper</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مقیاس بزرگ، نگهداری صددرصد ⁨trace⁩ها عملاً غیرممکن است. حساب ساده: پنجاه هزار درخواست در ثانیه، ضرب در بیست ⁨span⁩ برای هر درخواست، می‌شود یک میلیون ⁨span⁩ در ثانیه. ذخیره‌سازی کامل هم گران است و هم اغلب زائد—چون بیشتر ⁨trace⁩های موفق و سریع شبیه هم‌اند.

نمونه‌برداری نماینده نگه می‌دارد با کسری از هزینه: یک درصد، همان جریان را به ده هزار ⁨span⁩ در ثانیه می‌رساند. سؤال بعدی این نیست «آیا نمونه برداری کنیم؟» بلکه «کی و با چه قانونی تصمیم بگیریم؟»—و دو پاسخ اصلی ⁨head-based⁩ و ⁨tail-based⁩ هستند.

</div>
-->

---
layout: default
class: sc
section: Sampling
---

<div class="sc-kicker">Sampling</div>

# Head-Based Sampling

<div class="sc-lead">Root decides at start · e.g. random 1% · sampled flag in <span class="sc-mono">traceparent</span> · downstream inherits</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="40" width="240" height="120" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="180" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Root service</text>
    <text x="180" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px">coin flip · 1%</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="320" :y1="100" :x2="400" :y2="100" color="#f4c14a" :width="2.2" flow label="flags=01" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="410" y="40" width="220" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="520" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Downstream</text>
    <text x="520" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">inherit decision</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="660" y="40" width="220" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="770" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Miss risk</text>
    <text x="770" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">1-in-10,000 error</text>
    <text x="770" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">almost never kept</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="100" y="190" width="720" height="45" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="218" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Pros: simple · cheap · predictable · no work on unsampled paths</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨head-based sampling⁩ تصمیم از همان شروع درخواست در سرویس ریشه گرفته می‌شود—مثلاً تصادفی یک درصد. نتیجه در بیت ⁨sampled⁩ داخل ⁨traceparent⁩ ثبت می‌شود و سرویس‌های پایین‌دست همان تصمیم را به ارث می‌برند.

مزایا واضح‌اند: ساده، ارزان، هزینه‌ی قابل‌پیش‌بینی، و روی درخواست‌های نمونه‌نشده عملاً هیچ سربار ⁨tracing⁩ نیست. ضعف بزرگ: تصمیم قبل از دانستن خطا یا تأخیر گرفته می‌شود. خطای نادر یک‌در‌ده‌هزار تقریباً همیشه از نمونه‌ی یک‌درصدی می‌افتد. برای دم نادر، به روش دیگری نیاز دارید.

</div>
-->

---
layout: default
class: sc
section: Sampling
---

<div class="sc-kicker">Sampling</div>

# Tail-Based Sampling

<div class="sc-lead">Collector buffers until the trace ends · keep 100% errors · 100% &gt;2s · 1% normal</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="160" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="110" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">All services</text>
    <text x="110" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">export spans</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="205" :y1="75" :x2="250" :y2="75" color="#3a4d68" :width="2" />
    <rect x="260" y="25" width="220" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="370" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Collector buffer</text>
    <text x="370" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">wait for full trace</text>
    <text x="370" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">trace-ID routing</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="495" :y1="75" :x2="545" :y2="75" color="#3a4d68" :width="2" />
    <rect x="555" y="25" width="335" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="722" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Rules</text>
    <text x="722" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">100% errors · 100% &gt;2s</text>
    <text x="722" y="102" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">1% of normal traces</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="155" width="760" height="75" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
    <text x="460" y="185" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="700">Cost: memory buffer + sticky routing + every service still records</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Pros: guarantees anomalies, errors, and tail latency are kept</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨tail-based sampling⁩ تصمیم بعد از اتمام کامل ⁨trace⁩ در لایه‌ی ⁨collector⁩ گرفته می‌شود. سرویس‌ها ⁨span⁩ را می‌فرستند؛ ⁨collector⁩ در حافظه بافر می‌کند تا ⁨trace⁩ تمام شود؛ بعد قوانین را اعمال می‌کند: صددرصد خطاها، صددرصد ⁨trace⁩های طولانی‌تر از دو ثانیه، و یک درصد ترافیک عادی.

قدرتش در گرفتن ناهنجاری و دم تأخیر است. هزینه‌اش سنگین‌تر است: بافر حافظه تا پایان ⁨trace⁩، مسیریابی مبتنی بر ⁨Trace ID⁩ تا همه‌ی ⁨span⁩های یک ⁨trace⁩ به یک نمونه‌ی ⁨collector⁩ برسند، و اینکه همه‌ی سرویس‌ها همچنان باید ⁨span⁩ را ثبت و export کنند. سادگی ⁨head⁩ را ندارید، ولی حادثه‌ی نادر را از دست نمی‌دهید.

</div>
-->

---
layout: default
class: sc
section: Sampling
---

<div class="sc-kicker">Trade-offs</div>

# Comparing Sampling Strategies

<div class="sc-lead">Enterprises often combine light head sampling with collector tail rules</div>

<table class="sc-table mt-2" style="font-size:0.8rem">
  <thead>
    <tr>
      <th></th>
      <th style="color:#fecaca">No sampling</th>
      <th style="color:#bae6fd">Head-based</th>
      <th style="color:#99f6e4">Tail-based</th>
      <th style="color:#fde68a">Combined</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td>Decision timing</td><td>Keep all</td><td>At request start</td><td>After trace ends</td><td>Early drop + late rules</td></tr>
    <tr class="sc-in" style="--d:.08s"><td>Anomaly capture</td><td>Complete</td><td>Misses rare errors</td><td>Keeps errors &amp; slow</td><td>Keeps critical anomalies</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Cost</td><td>Highest</td><td>Low · predictable</td><td>Buffer + full export</td><td>Balanced</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Complexity</td><td>Low ops</td><td>Simple</td><td>Routing + memory</td><td>Highest to operate</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول چهار راه را کنار هم می‌گذارد. بدون نمونه‌برداری همه چیز را دارید ولی هزینه غیرممکن می‌شود. ⁨Head-based⁩ ارزان و ساده است ولی نادرها را از دست می‌دهد. ⁨Tail-based⁩ ناهنجاری را نگه می‌دارد ولی بافر و مسیریابی می‌خواهد. ⁨Combined⁩ اغلب در سازمان‌های بزرگ دیده می‌شود: یک ⁨head⁩ سبک ترافیک پایه را کم می‌کند، بعد قوانین ⁨tail⁩ روی ⁨collector⁩ خطا و کندی را حفظ می‌کنند.

انتخاب نهایی بده‌بستان هزینه، پیچیدگی، و پوشش حادثه است—نه یک برند جادویی. اگر حجم بالا و دم نادر دارید، ترکیب معمولاً منطقی‌ترین نقطه‌ی عملیاتی است.

</div>
-->

---
layout: default
class: sc
section: Hygiene
---

<div class="sc-kicker">Cardinality</div>

# Span Naming and Cardinality Hygiene

<div class="sc-lead">Low-cardinality names · high-cardinality IDs belong in attributes, not the span name</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem 1.05rem; border-color:rgba(251,113,133,0.45)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fecaca">Bad names</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.82rem; color:#fecaca">GET /users/123</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.78rem; color:#fecaca">SELECT * FROM orders WHERE id=842</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem; color:#93a6bd">Explodes unique operation names</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1.05rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Good names</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.82rem; color:#99f6e4">GET /users/:id</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#99f6e4">SELECT orders</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#99f6e4">orders.process</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem; color:#fde68a">Put order.id / user_id in attributes</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

نام ⁨span⁩ باید کم‌کاردینالیتی باشد: قالب مسیر مثل ⁨GET /users/:id⁩، ⁨SELECT orders⁩، یا ⁨orders.process⁩. نام‌هایی با پارامتر خام—⁨GET /users/123⁩ یا ⁨SELECT … WHERE id = 842⁩—فضای نام عملیات را منفجر می‌کنند و تجمیع و داشبورد را خراب می‌کنند.

شناسه‌های پرتکرار مثل ⁨order.id⁩ و ⁨user_id⁩ در ⁨attributes⁩ امن‌اند چون ⁨span⁩ها رکوردهای گسسته‌اند، نه کلید سری زمانی. قانون ساده: نام برای گروه‌بندی، ویژگی برای جزئیات. این همان بهداشت نام‌گذاری است که هزینه و وضوح را با هم نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: Hygiene
---

<div class="sc-kicker">Privacy</div>

# Security and Data Privacy in Spans

<div class="sc-lead">No passwords, tokens, card numbers, or raw bodies · store safe summaries instead</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="400" height="170" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="240" y="85" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Never put in attributes</text>
    <text x="240" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">passwords · tokens</text>
    <text x="240" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">credit card numbers</text>
    <text x="240" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">raw request / response bodies</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="40" width="400" height="170" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="680" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Safe summaries</text>
    <text x="680" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">cart.item_count=3</text>
    <text x="680" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">customer.tier=gold</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ویژگی‌های ⁨span⁩ اغلب در سازمان وسیع دیده می‌شوند—تیم‌های مختلف، فروشنده، و گاهی لاگ طولانی‌مدت. پسورد، توکن، شماره کارت، و بدنه‌ی خام درخواست یا پاسخ را داخل ⁨attributes⁩ نگذارید.

به‌جایش خلاصه‌ی امن ذخیره کنید: ⁨cart.item_count=3⁩ یا ⁨customer.tier=gold⁩. پاکسازی باید زود در مسیر ابزارگذاری اتفاق بیفتد، نه بعد از نشت. امنیت ⁨tracing⁩ بخشی از طراحی است؛ اگر صبر کنید تا حادثه پیش بیاید، معمولاً دیر شده.

</div>
-->

---
layout: default
class: sc
section: Triad
---

<div class="sc-kicker">Correlation</div>

# Connecting Traces with Logs and Metrics

<div class="sc-lead">Metrics → Exemplar Trace ID → Waterfall → Logs filtered by <span class="sc-mono">trace_id</span></div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="40" width="200" height="110" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="120" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Metrics</text>
    <text x="120" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">latency spike</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="235" :y1="95" :x2="285" :y2="95" color="#f4c14a" :width="2.2" flow label="exemplar" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="295" y="40" width="200" height="110" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="395" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Trace</text>
    <text x="395" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">waterfall · where</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="510" :y1="95" :x2="560" :y2="95" color="#f4c14a" :width="2.2" flow label="trace_id" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="570" y="40" width="200" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="670" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Logs</text>
    <text x="670" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">why it failed</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="800" y="55" width="100" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="850" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">fix</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="180" width="760" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="211" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Metrics: what changed · Traces: where · Logs: why</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه‌گانه‌ی مشاهده‌پذیری وقتی قوی است که به هم وصل باشند. ⁨trace_id⁩ و ⁨span_id⁩ را داخل لاگ ساخت‌یافته تزریق کنید تا از یک ⁨span⁩ کُند در آبشار مستقیم به خط لاگ علت بپرید. روی داشبورد متریک، ⁨exemplar⁩ یک ⁨trace_id⁩ نماینده به نمونه‌ی متریک می‌چسباند.

فرمول تریاژ یکپارچه این است: متریک می‌گوید چیزی عوض شده، ⁨trace⁩ نشان می‌دهد کجا، لاگ توضیح می‌دهد چرا. بدون این پل‌ها، سه سیلو جدا دارید؛ با آن‌ها، یک مسیر تشخیص از هشدار تا علت ریشه‌ای.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Real-World Friction</div>

# Operational Challenges of Distributed Tracing

<div class="sc-lead">Coverage gaps · clock skew · instrumentation overhead</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Coverage gaps</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Weakest hop wins</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Missing propagation splits traces</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fde68a">Staging E2E smoke tests</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Clock skew</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Machine clocks drift</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Child may appear before parent</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#93a6bd">Trust structure more than absolute walls</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fdba74">Overhead</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Avoid micro-spans in loops</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Prefer events · metrics · logs</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#93a6bd">for fine-grained per-item data</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در عمل سه اصطکاک رایج دارید. شکاف پوشش: ⁨trace⁩ فقط به اندازه‌ی ضعیف‌ترین سرویس ابزارگذاری‌شده کامل است؛ اگر انتشار بشکند، تکه‌تکه می‌شود. درمان: تست دود سرتاسری در ⁨staging⁩ که پیوستگی ⁨trace⁩ را تأیید کند.

انحراف ساعت: ساعت ماشین‌ها می‌لرزد و گاهی ⁨span⁩ فرزند قبل از والد شروع به نظر می‌رسد. ساختار والد-فرزند را بیشتر از دیواره‌ی زمانی مطلق باور کنید. سربار: روی حلقه‌های جزئی ⁨micro-span⁩ نسازید؛ برای داده‌ی ریزِ هر آیتم از رویداد، متریک، یا لاگ استفاده کنید تا پردازنده و حافظه را بی‌دلیل نسوزانید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Observability Through Distributed Tracing

<div class="sc-lead">Trees · W3C propagation · critical path · smart sampling · triad debugging</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="25" width="170" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Span trees</text>
    <text x="105" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">causal structure</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="210" y="25" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="295" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">W3C context</text>
    <text x="295" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">all async hops</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="400" y="25" width="170" height="70" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="485" y="55" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Critical path</text>
    <text x="485" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">waterfall triage</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="590" y="25" width="150" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="665" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Sampling</text>
    <text x="665" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cost ↔ signal</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="760" y="25" width="140" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="830" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Triad</text>
    <text x="830" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">logs · metrics</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="130" width="760" height="95" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Instrument key paths · propagate every boundary · sample smartly</text>
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Connect Trace IDs to logs and metrics for unified observability</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی جلسه: ⁨span⁩ها درخت می‌سازند؛ انتشار زمینه‌ی ⁨W3C⁩ قدم‌های توزیع‌شده را به هم می‌دوزد—حتی روی صف و نخ؛ آبشار مسیر بحرانی را نشان می‌دهد؛ نمونه‌برداری هزینه و دید را متعادل می‌کند؛ و وصل ⁨Trace ID⁩ به لاگ و متریک، مشاهده‌پذیری را یکپارچه می‌کند.

کار عملی بعد از این ویدیو: مسیرهای کلیدی را ابزارگذاری کنید، هدرها را روی همه‌ی مرزهای ناهمگام پاس بدهید، هوشمندانه نمونه بردارید، و تریاژ را از متریک به ⁨trace⁩ به لاگ تمرین کنید. ممنون که همراه بودید—دفعه‌ی بعد وقتی ⁨checkout⁩ شش ثانیه شد، دیگر در تاریکی متریک‌های مبهم نمی‌مانید.

</div>
-->
