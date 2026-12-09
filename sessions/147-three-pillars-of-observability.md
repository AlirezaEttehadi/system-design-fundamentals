---
theme: default
title: Three Pillars of Observability
info: |
  Three Pillars of Observability: Use telemetry to understand what production
  is doing — System Design Fundamentals, Session 147. A Persian-narrated
  educational video covering monitoring vs observability, metrics (counters,
  gauges, histograms, labels, percentiles, golden signals, cardinality),
  structured and centralized logs, distributed traces (spans, W3C Trace
  Context, waterfalls, sampling), cross-pillar correlation with trace IDs and
  exemplars, instrumentation, and OpenTelemetry. Running example: a slow
  e-commerce checkout across gateway, order, inventory, payment, and fraud
  check. All slide text is English; speaker notes are Persian.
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
  ogTitle: Three Pillars of Observability
  ogDescription: Metrics, logs, and traces — connected telemetry for production
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 147</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.45rem; line-height: 1.12">Three Pillars of<br>Observability<br><span style="color:#f4c14a">Understand Production</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Use telemetry to understand what production is doing
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="26" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">One checkout request · three signals</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="155" y="48" width="150" height="52" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Checkout request</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="180" :y1="110" :x2="90" :y2="150" color="#3a4d68" :width="2" />
    <ScArrow :x1="230" :y1="110" :x2="230" :y2="150" color="#3a4d68" :width="2" />
    <ScArrow :x1="280" :y1="110" :x2="370" :y2="150" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="20" y="160" width="120" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="80" y="192" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Metrics</text>
    <text x="80" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Is something wrong?</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="170" y="160" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="192" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Logs</text>
    <text x="230" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:11px">What happened?</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="320" y="160" width="120" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="380" y="192" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Traces</text>
    <text x="380" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Where did time go?</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="50" y="250" width="360" height="36" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="230" y="274" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Collecting all three ≠ observability by itself</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌وهفتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز سه ستون ⁨Observability⁩ است: ⁨Metrics⁩، ⁨Logs⁩، و ⁨Traces⁩—و مهم‌تر، چطور این سیگنال‌ها را وصل کنیم تا بفهمیم پروداکشن چه می‌کند.

سناریو یک ⁨checkout⁩ فروشگاهی است: بعضی درخواست‌ها ده ثانیه طول می‌کشند، بعضی شکست می‌خورند، و یک درخواست از ⁨API Gateway⁩ تا سفارش، موجودی، پرداخت، و ⁨fraud check⁩ می‌رود. چالش فقط جمع‌آوری داده نیست؛ چالش پرسیدن سؤال‌های تازه هنگام مشکل غیرمنتظره است. در حدود چهارده دقیقه، ⁨monitoring⁩ در برابر ⁨observability⁩، سه ستون، همبستگی، و ⁨OpenTelemetry⁩ را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Incident
---

<div class="sc-kicker">Motivating Incident</div>

# A Checkout Request Crosses the System

<div class="sc-lead">Some requests take 10s · some fail · one path, many services</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="100" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="70" y="63" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Checkout</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="130" :y1="58" :x2="165" :y2="58" color="#3a4d68" :width="2" />
    <rect x="175" y="30" width="110" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="230" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">API Gateway</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="295" :y1="58" :x2="330" :y2="58" color="#3a4d68" :width="2" />
    <rect x="340" y="30" width="100" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="390" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Order</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="450" :y1="58" :x2="485" :y2="58" color="#3a4d68" :width="2" />
    <rect x="495" y="30" width="100" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="545" y="63" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Inventory</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="605" :y1="58" :x2="640" :y2="58" color="#3a4d68" :width="2" />
    <rect x="650" y="30" width="100" height="55" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2" />
    <text x="700" y="63" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Payment</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="760" :y1="58" :x2="795" :y2="58" color="#3a4d68" :width="2" />
    <rect x="805" y="30" width="95" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="852" y="63" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Fraud</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="175" y="130" width="110" height="50" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="230" y="161" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Cache</text>
    <rect x="495" y="130" width="100" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="545" y="161" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Database</text>
    <ScArrow :x1="230" :y1="95" :x2="230" :y2="120" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="545" :y1="95" :x2="545" :y2="120" color="#3a4d68" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="80" y="210" width="760" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="240" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Which service is slow? · Who is affected? · What changed?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک درخواست ⁨checkout⁩ را دنبال کنید: از ⁨API Gateway⁩ وارد می‌شود، به سرویس سفارش می‌رود، موجودی را چک می‌کند، پرداخت را شروع می‌کند، و ⁨fraud check⁩ را صدا می‌زند. در مسیر، ⁨cache⁩ و ⁨database⁩ هم درگیر می‌شوند. بعضی درخواست‌ها حدود ده ثانیه طول می‌کشند؛ بعضی شکست می‌خورند.

سؤال‌های فوری این‌اند: کدام سرویس کُند است؟ کدام کاربران یا سفارش‌ها آسیب دیده‌اند؟ چه چیزی اخیراً عوض شده؟ بدون تله‌متری متصل، هر تیم فقط تکه‌ی خودش را می‌بیند و تصویر کامل گم می‌شود. همین انگیزه‌ی ⁨observability⁩ است.

</div>
-->

---
layout: default
class: sc
section: Concepts
---

<div class="sc-kicker">Foundations</div>

# Monitoring and Observability

<div class="sc-lead">Known alerts catch expected pain · telemetry enables new questions</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#bae6fd">Monitoring</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; color:#eaf0f8">Track known signals chosen in advance</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Alert when thresholds are crossed</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Best for expected failure modes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Observability</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; color:#eaf0f8">Ask new questions from emitted telemetry</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Investigate unexpected internal state</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Best when nobody anticipated the failure</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.24s; padding:0.75rem 1rem; border-color:rgba(244,193,74,0.4)">
  <div class="sc-card-sub" style="font-size:0.95rem; color:#fde68a">Both are needed: monitoring catches the expected; observability helps investigate the unexpected.</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Monitoring⁩ سیگنال‌هایی را که از قبل انتخاب کرده‌اید دنبال می‌کند و وقتی از آستانه رد شدند هشدار می‌دهد—مثلاً نرخ خطای پرداخت از دو درصد بیشتر شد. برای مشکلات قابل‌پیش‌بینی عالی است.

⁨Observability⁩ یعنی از روی تله‌متری منتشرشده بتوانید سؤال‌های تازه بپرسید؛ حتی سؤال‌هایی که موقع طراحی سیستم به ذهن کسی نرسیده بود. هر دو لازم‌اند: مانیتورینگ مشکل آشنا را زود می‌گیرد، ⁨observability⁩ کمک می‌کند علت غیرمنتظره را پیدا کنید. جمع کردن متریک و لاگ به‌تنهایی تضمین ⁨observability⁩ نیست؛ باید بتوانید با آن داده‌ها سؤال جدید بپرسید.

</div>
-->

---
layout: default
class: sc
section: Pillars
---

<div class="sc-kicker">The Three Pillars</div>

# One Question per Pillar

<div class="sc-lead">Each signal answers a different incident question</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem 0.9rem">
    <div class="sc-chip" style="margin-bottom:0.7rem; font-size:0.9rem">Metrics</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Is something wrong?</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Checkout errors: 0.5% → 8%</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.95rem 0.9rem">
    <div class="sc-chip teal" style="margin-bottom:0.7rem; font-size:0.9rem">Logs</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">What exactly happened?</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Payment timeout on order 9182</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.95rem 0.9rem">
    <div class="sc-chip gold" style="margin-bottom:0.7rem; font-size:0.9rem">Traces</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Where did the time go?</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Fraud check spent ~3.5 seconds</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه ستون، سه سؤال. ⁨Metrics⁩ می‌پرسد آیا چیزی خراب است؟ مثلاً نرخ خطای ⁨checkout⁩ از نیم‌درصد به هشت درصد جهیده. ⁨Logs⁩ می‌پرسد دقیقاً چه اتفاقی افتاد؟ مثلاً سرویس پرداخت برای یک سفارش خاص ⁨timeout⁩ داده. ⁨Traces⁩ می‌پرسد زمان کجا رفته؟ مثلاً بیشتر تأخیر داخل ⁨fraud check⁩ بوده.

این سه تا جایگزین هم نیستند؛ لایه‌های مکمل‌اند. متریک زود هشدار می‌دهد، ⁨trace⁩ محل را نشان می‌دهد، لاگ جزئیات رویداد را می‌دهد. از اسلاید بعد روی ⁨metrics⁩ دقیق می‌شویم.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Metrics</div>

# Metrics Are Measurements Over Time

<div class="sc-lead">A metric is a numeric measurement recorded across a time window</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="210" x2="880" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="30" x2="60" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <text x="40" y="40" fill="#93a6bd" style="font-size:11px">err%</text>
    <text x="860" y="235" fill="#93a6bd" style="font-size:11px">time</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <polyline points="80,180 160,175 240,178 320,170 400,165 480,160 560,90 640,55 720,50 800,48"
      fill="none" stroke="#7dd3fc" stroke-width="3" stroke-linejoin="round" />
    <circle cx="560" cy="90" r="6" fill="#f4c14a" />
    <text x="575" y="80" fill="#fde68a" style="font-size:12px" font-weight="700">spike</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="200" y="220" width="520" height="28" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="239" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Trend over a window — not one isolated event</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Metric⁩ یک اندازه‌گیری عددی در طول زمان است؛ مثلاً نرخ خطا یا تأخیر در یک بازه‌ی زمانی. یک رویداد تکی مثل «این درخواست شکست خورد» هنوز متریک نیست—متریک وقتی شکل می‌گیرد که همان اندازه‌ها را در پنجره‌ی زمان ثبت و دنبال کنید.

روی نمودار می‌بینید روند نسبتاً آرام است تا ناگهان جهش می‌کند. همین تغییر روند معمولاً اولین سیگنال «چیزی اشتباه است» است. متریک برای کشف سریع مناسب است، ولی جزئیات یک درخواست خاص را نگه نمی‌دارد—آن را بعداً با لاگ و ⁨trace⁩ جبران می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Metric Types</div>

# Counters, Gauges, and Histograms

<div class="sc-lead">Different shapes for different questions</div>

<table class="sc-table mt-2 sc-in" style="--d:.06s">
  <thead>
    <tr>
      <th>Type</th>
      <th>Behavior</th>
      <th>Example</th>
      <th>Common query</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#bae6fd">Counter</td>
      <td>Only increases</td>
      <td>http_requests_total</td>
      <td>Rate / increase</td>
    </tr>
    <tr>
      <td style="color:#99f6e4">Gauge</td>
      <td>Up or down</td>
      <td>active_connections</td>
      <td>Current value</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Histogram</td>
      <td>Buckets observed values</td>
      <td>request_duration_seconds</td>
      <td>p95 / p99 / average</td>
    </tr>
  </tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.16s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.9rem">A histogram summarizes observations into buckets — it does not keep every original request as a separately queryable record.</div>
</div>

<!--
<div dir="rtl" lang="fa">

سه نوع رایج. ⁨Counter⁩ فقط بالا می‌رود؛ مثل تعداد کل درخواست‌های HTTP. معمولاً نرخ تغییر یا افزایش در بازه را می‌پرسید. ⁨Gauge⁩ می‌تواند بالا و پایین برود؛ مثل تعداد اتصال‌های فعال همین‌الان. ⁨Histogram⁩ مقادیر مشاهده‌شده را در سطل‌ها گروه‌بندی می‌کند تا بشود صدک‌هایی مثل ⁨p95⁩ و ⁨p99⁩ را حساب کرد.

دقت کنید: ⁨histogram⁩ خلاصه‌ی مشاهدات است، نه انبار تک‌تک درخواست‌ها. اگر جزئیات یک درخواست خاص را می‌خواهید، باید سراغ لاگ یا ⁨trace⁩ بروید—نه اینکه فرض کنید هر نمونه داخل متریک قابل جست‌وجوی جداگانه است.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Labels</div>

# Labels Make Metrics Queryable

<div class="sc-lead">Bounded dimensions enable filtering without exploding series count</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in sc-mono" style="--d:.06s; padding:0.9rem 1rem; font-size:0.92rem; line-height:1.55">
    <div style="color:#93a6bd"># Prometheus-style</div>
    <div style="color:#eaf0f8">http_requests_total{</div>
    <div style="color:#99f6e4; padding-left:1rem">service="checkout",</div>
    <div style="color:#99f6e4; padding-left:1rem">endpoint="/pay",</div>
    <div style="color:#99f6e4; padding-left:1rem">status="500"</div>
    <div style="color:#eaf0f8">}</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Query idea</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem; color:#eaf0f8">Checkout 500s over the last 10 minutes</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.85rem; color:#99f6e4">rate(...{status="500"}[10m])</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Filter by service · endpoint · status</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Label⁩ها ابعاد محدودی مثل سرویس، ⁨endpoint⁩، و کد وضعیت‌اند که به متریک می‌چسبند تا بتوانید فیلتر و تجمیع کنید. نمونه‌ی اسلاید شبیه سبک ⁨Prometheus⁩ است: درخواست‌های ⁨checkout⁩ روی ⁨/pay⁩ با وضعیت پانصد.

مفهوم کوئری این است: نرخ پاسخ‌های پانصد ⁨checkout⁩ در ده دقیقه‌ی اخیر. برچسب‌های محدود قدرت جست‌وجو می‌دهند؛ ولی اگر بُعد نامحدود مثل شناسه‌ی کاربر را بچسبانید، سری‌های زمانی منفجر می‌شوند—اسلاید ⁨cardinality⁩ همین را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Trade-offs</div>

# Why Metrics Are Cheap—and What They Hide

<div class="sc-lead">Compact aggregates · individual request detail is gone</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="380" height="180" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="230" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Compact aggregate</text>
    <text x="230" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">8%</text>
    <text x="230" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">error rate · last 5 min</text>
    <text x="230" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cheap to store · fast to query</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="30" width="380" height="180" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="690" y="65" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Collapsed requests</text>
    <text x="690" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">req A · req B · req C · …</text>
    <text x="690" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">which order? which span?</text>
    <text x="690" y="175" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Per-request detail discarded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

متریک‌ها ارزان‌اند چون هزاران درخواست را در چند عدد خلاصه می‌کنند. ذخیره‌سازی فشرده است و کوئری سریع. اما همان فشرده‌سازی جزئیات تک‌درخواست را دور می‌ریزد: نمی‌دانید کدام سفارش شکست خورده، یا کدام ⁨span⁩ کُند بوده.

پس متریک عالی است برای «آیا چیزی خراب است؟»، ضعیف است برای «دقیقاً برای این کاربر چه شد؟». به همین دلیل ستون‌های بعدی لازم‌اند—نه اینکه متریک بد باشد، بلکه نقشش محدود است.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Latency</div>

# Percentiles Beat Averages for Tail Latency

<div class="sc-lead">99 × 50 ms + 1 × 5 s → mean ≈ 100 ms · one user still waited 5 s</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="160" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="170" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">99 requests</text>
    <text x="170" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">50 ms</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">look healthy</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="330" y="40" width="260" height="160" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">1 request</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">5 s</text>
    <text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">severe delay</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="620" y="40" width="260" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="750" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Mean ≈ 100 ms</text>
    <text x="750" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Looks fine on average</text>
    <text x="750" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Prefer p95 / p99</text>
    <text x="750" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">see the tail</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نود و نه درخواست در پنجاه میلی‌ثانیه، یکی در پنج ثانیه. میانگین حدود صد میلی‌ثانیه می‌شود و داشبورد «سالم» به نظر می‌رسد، در حالی که یک کاربر هنوز پنج ثانیه منتظر مانده. برای تأخیر، میانگین اغلب دم توزیع را پنهان می‌کند.

⁨p95⁩ و ⁨p99⁩ معمولاً برای ⁨latency⁩ گویاترند چون همان دم دردناک را نشان می‌دهند. وقتی ⁨checkout p99⁩ از دو ثانیه بالاتر می‌رود، حتی اگر میانگین خوب باشد، سیگنال جدی دارید که باید دنبالش بروید.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Service Health</div>

# The Four Golden Signals

<div class="sc-lead">A practical overview of service health — not the only possible set</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Latency</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">How long requests take — prefer percentiles</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Traffic</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Demand on the system — requests / second</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fdba74">Errors</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Failed requests — rate and type</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Saturation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">How full the resource is — queues, CPU, pools</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار سیگنال طلایی یک نمای عملی از سلامت سرویس می‌دهند. ⁨Latency⁩ یعنی درخواست‌ها چقدر طول می‌کشند—ترجیحاً با صدک. ⁨Traffic⁩ یعنی تقاضا چقدر است؛ مثلاً درخواست بر ثانیه. ⁨Errors⁩ نرخ و نوع شکست‌هاست. ⁨Saturation⁩ می‌گوید منبع چقدر پر است؛ صف، پردازنده، یا ⁨connection pool⁩.

با هم، تصویر سریعی از «آیا سرویس تحت فشار است؟» می‌سازند. این تنها مجموعه‌ی ممکن نیست، ولی نقطه‌ی شروع مفیدی برای داشبورد و هشدار سرویس است—به‌خصوص وقتی هنوز علت ریشه‌ای را نمی‌دانید.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Cardinality</div>

# High Cardinality Can Overload Metrics

<div class="sc-lead">Unique label combinations create separate time series</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="280" height="170" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="170" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">user_id label</text>
    <text x="170" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">10M users</text>
    <text x="170" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">→ ~10M time series</text>
    <text x="170" y="180" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Do not use user / order IDs</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="350" y="35" width="540" height="170" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="620" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Bounded labels</text>
    <text x="450" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">service</text>
    <text x="560" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">region</text>
    <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">status</text>
    <text x="790" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">endpoint</text>
    <text x="620" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Finite combinations · queryable · affordable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ترکیب یکتای برچسب یک سری زمانی جدا می‌سازد. اگر روی متریک برچسب ⁨user_id⁩ بگذارید و ده میلیون کاربر داشته باشید، ممکن است حدود ده میلیون سری بسازید. ذخیره‌سازی و کوئری از پا درمی‌آید.

توصیه: برچسب‌های محدود مثل سرویس، منطقه، و کد وضعیت. شناسه‌ی کاربر یا سفارش را برچسب متریک نکنید—آن جزئیات را در لاگ یا ⁨trace attribute⁩ نگه دارید. ⁨High cardinality⁩ یکی از رایج‌ترین راه‌های خراب کردن سیستم متریک است.

</div>
-->

---
layout: default
class: sc
section: Logs
---

<div class="sc-kicker">Logs</div>

# Logs Capture Individual Events

<div class="sc-lead">Timestamped records once you know something is wrong</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="60" width="220" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="150" y="92" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Request received</text>
    <text x="150" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">12:01:04.120</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="270" :y1="95" :x2="320" :y2="95" color="#3a4d68" :width="2" />
    <rect x="330" y="60" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="440" y="92" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Payment retry</text>
    <text x="440" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">12:01:06.880</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <ScArrow :x1="560" :y1="95" :x2="610" :y2="95" color="#3a4d68" :width="2" />
    <rect x="620" y="60" width="240" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="740" y="92" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Timeout</text>
    <text x="740" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">12:01:11.010</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="160" y="180" width="600" height="45" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="208" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Event-level detail after metrics raise the alarm</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ‌ها رکوردهای زمان‌دار رویدادند: دریافت درخواست، تلاش دوباره‌ی پرداخت، ⁨timeout⁩، یا اتمام یک ⁨job⁩. وقتی متریک گفت «چیزی خراب است»، لاگ کمک می‌کند ببینید دقیقاً چه زنجیره‌ای از رویدادها رخ داده.

روی خط زمانی اسلاید سه رویداد پشت‌سرهم می‌بینید. این سطح جزئیات برای تشخیص علت بعد از شناسایی مشکل عالی است—ولی اگر از اول همه‌ی لاگ‌های خام را بدون ساختار و بدون مرکزیت بخوانید، غرق می‌شوید. اسلاید بعد ساختار را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Logs
---

<div class="sc-kicker">Structure</div>

# Structured Logs Are Easier to Search

<div class="sc-lead">Key-value fields beat free-form sentences for filtering</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Plain text</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; line-height:1.45; color:#d5e0ee">
      payment failed for order 9182 after 2 retries due to timeout
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Structured JSON</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.78rem; line-height:1.5; color:#d5e0ee">
      <div>{"ts":"12:01:11Z","level":"error",</div>
      <div>&nbsp;"service":"payment",</div>
      <div>&nbsp;"order_id":"9182",</div>
      <div>&nbsp;"error":"timeout","retries":2}</div>
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.22s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.9rem">Search example: payment-service timeouts in the last hour</div>
</div>

<!--
<div dir="rtl" lang="fa">

متن آزاد خواندنی است، ولی جست‌وجوی دقیق سخت می‌شود. لاگ ساخت‌یافته—معمولاً ⁨JSON⁩ با جفت کلید-مقدار—فیلدهایی مثل زمان، سطح، سرویس، شناسه‌ی سفارش، نوع خطا، و تعداد ⁨retry⁩ دارد.

با این فیلدها می‌توانید دقیق فیلتر کنید: مثلاً همه‌ی ⁨timeout⁩های سرویس پرداخت در یک ساعت اخیر. تجمیع هم ساده‌تر می‌شود. برای عملیات، ساختار مهم‌تر از زیبایی جمله است؛ چون در حادثه باید سریع برش بزنید، نه داستان بخوانید.

</div>
-->

---
layout: default
class: sc
section: Logs
---

<div class="sc-kicker">Operations</div>

# Log Volume Needs Centralization and Care

<div class="sc-lead">Ship ephemeral logs · control levels · centralization alone is not correlation</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="130" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Order</text>
    <rect x="180" y="30" width="130" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="245" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Payment</text>
    <rect x="330" y="30" width="130" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="395" y="63" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Fraud</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="95" :y1="95" :x2="230" :y2="145" color="#3a4d68" :width="2" />
    <ScArrow :x1="245" :y1="95" :x2="245" :y2="145" color="#3a4d68" :width="2" />
    <ScArrow :x1="395" :y1="95" :x2="260" :y2="145" color="#3a4d68" :width="2" />
    <rect x="140" y="155" width="210" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="245" y="188" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Central log store</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="40" width="360" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="700" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Levels</text>
    <text x="580" y="120" fill="#93a6bd" style="font-size:13px">debug</text>
    <text x="680" y="120" fill="#bae6fd" style="font-size:13px">info</text>
    <text x="770" y="120" fill="#fde68a" style="font-size:13px">warning</text>
    <text x="620" y="155" fill="#fecaca" style="font-size:13px">error</text>
    <text x="700" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Debug often off in production</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حجم لاگ گران است: ذخیره‌سازی و ایندکس هزینه دارند. سطح‌هایی مثل ⁨debug⁩، ⁨info⁩، ⁨warning⁩، و ⁨error⁩ کمک می‌کنند نویز را کنترل کنید؛ در پروداکشن معمولاً ⁨debug⁩ را کم یا خاموش می‌گذارند.

کانتینرهای زودگذر فایل محلی قابل‌اعتماد برای سابقه‌ی مشترک نیستند—لاگ باید به یک سیستم مرکزی ارسال شود. اما مرکزیت به‌تنهایی رویدادهای چند سرویس را به هم وصل نمی‌کند؛ برای آن به سازوکار همبستگی مثل ⁨trace ID⁩ نیاز دارید. فقط جمع کردن لاگ‌ها کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Traces
---

<div class="sc-kicker">Traces</div>

# Traces Follow One Request

<div class="sc-lead">One request’s journey across services — not unrelated log piles</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="360" y="20" width="200" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="46" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Trace · one checkout</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="100" width="140" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="110" y="133" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Gateway</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="190" :y1="128" :x2="230" :y2="128" color="#f4c14a" :width="2.2" flow />
    <rect x="240" y="100" width="120" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="300" y="133" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Order</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="370" :y1="128" :x2="410" :y2="128" color="#f4c14a" :width="2.2" flow />
    <rect x="420" y="100" width="120" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="480" y="133" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Inventory</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="550" :y1="128" :x2="590" :y2="128" color="#f4c14a" :width="2.2" flow />
    <rect x="600" y="100" width="120" height="55" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="660" y="133" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Payment</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="730" :y1="128" :x2="770" :y2="128" color="#f4c14a" :width="2.2" flow />
    <rect x="780" y="100" width="120" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="840" y="133" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Fraud</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="180" y="195" width="560" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="221" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Same request identity across the hop chain</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Trace⁩ سفر یک درخواست واحد در چند سرویس است. فرق مهمی با انبوه لاگ‌های بی‌ربط سرویس‌ها دارد: اینجا هویت همان درخواست حفظ می‌شود و می‌بینید مسیر ⁨checkout⁩ از ⁨gateway⁩ تا سفارش، موجودی، پرداخت، و ⁨fraud check⁩ چگونه طی شده.

بدون ⁨trace⁩، هر سرویس فقط تکه‌ی خودش را دارد و وصل کردن داستان دستی و خطاست. با ⁨trace⁩، واحد تحلیل «یک درخواست» می‌شود—دقیقاً چیزی که در حادثه‌ی توزیع‌شده لازم دارید.

</div>
-->

---
layout: default
class: sc
section: Traces
---

<div class="sc-kicker">Spans</div>

# Spans Form a Trace Tree

<div class="sc-lead">Each span is a unit of work with timing, IDs, and parent links</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="20" width="240" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">gateway.handle</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="460" :y1="75" :x2="460" :y2="100" color="#3a4d68" :width="2" />
    <rect x="340" y="110" width="240" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="136" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">order.create</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="400" :y1="160" :x2="250" :y2="190" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="160" :x2="670" :y2="190" color="#3a4d68" :width="2" />
    <rect x="140" y="200" width="200" height="40" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="240" y="226" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">inventory.check</text>
    <rect x="580" y="200" width="200" height="40" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="680" y="226" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">payment.charge</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="20" y="20" width="250" height="150" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="145" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">Span anatomy</text>
    <text x="40" y="80" fill="#93a6bd" style="font-size:11px">operation · start/end</text>
    <text x="40" y="105" fill="#93a6bd" style="font-size:11px">status · parent</text>
    <text x="40" y="130" fill="#93a6bd" style="font-size:11px">trace ID · span ID</text>
    <text x="40" y="155" fill="#93a6bd" style="font-size:11px">useful attributes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ⁨span⁩ یک واحد کار است: نام عملیات، زمان شروع و پایان یا مدت، وضعیت، رابطه‌ی والد، ⁨trace ID⁩، ⁨span ID⁩، و ویژگی‌های مفید. ⁨span⁩ها یک درخت می‌سازند؛ فرزند زیر والد.

روی اسلاید ⁨gateway.handle⁩ والد است، زیرش ⁨order.create⁩، و بعد کارهایی مثل بررسی موجودی و شارژ پرداخت. لازم نیست همه‌ی فیلدها را روی دیاگرام شلوغ کنید؛ کافی است بدانید درخت زمان و وابستگی را نگه می‌دارد تا بعداً در آبشار ببینید کجا وقت تلف شده.

</div>
-->

---
layout: default
class: sc
section: Traces
---

<div class="sc-kicker">Propagation</div>

# Propagate Trace Context Across Services

<div class="sc-lead">W3C Trace Context · <span class="sc-mono">traceparent</span> · prefer libraries over hand-rolled headers</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="200" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="140" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Order</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">creates trace ID</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="250" :y1="85" :x2="340" :y2="85" color="#f4c14a" :width="2.2" flow label="traceparent" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="350" y="40" width="200" height="90" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="450" y="75" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Payment</text>
    <text x="450" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">child span · same ID</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <ScArrow :x1="560" :y1="85" :x2="650" :y2="85" color="#f4c14a" :width="2.2" flow label="traceparent" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="660" y="40" width="220" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="770" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Fraud check</text>
    <text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">child span · same ID</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="208" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Broken propagation → fragmented traces</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اولین سرویس یک ⁨trace ID⁩ می‌سازد و آن را پایین‌دست پاس می‌دهد. استاندارد رایج ⁨W3C Trace Context⁩ است و هدر ⁨traceparent⁩ همان حامل است. هر سرویس زیر همان ⁨trace ID⁩ یک ⁨span⁩ فرزند می‌سازد.

اگر انتشار بشکند، ⁨trace⁩ تکه‌تکه می‌شود و دوباره با پازل سرویس‌های جدا می‌مانید. پیاده‌سازی دستی شکننده است؛ کتابخانه‌های ⁨instrumentation⁩ معمولاً امن‌تر و کامل‌تر از هدرنویسی دستی‌اند. بدون انتشار درست، بقیه‌ی داستان ⁨tracing⁩ ضعیف می‌شود.

</div>
-->

---
layout: default
class: sc
section: Traces
---

<div class="sc-kicker">Waterfall</div>

# A Waterfall Shows Where Time Went

<div class="sc-lead">4-second checkout · fraud check ≈ 3.5 s — timing, not automatic proof of cause</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <text x="120" y="35" fill="#93a6bd" style="font-size:12px">Service</text>
    <text x="520" y="35" fill="#93a6bd" style="font-size:12px">0s ································ 4s</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <text x="20" y="75" fill="#bae6fd" style="font-size:13px" font-weight="700">Order work</text>
    <rect x="160" y="55" width="40" height="28" rx="6" fill="#7dd3fc" />
    <text x="215" y="75" fill="#93a6bd" style="font-size:12px">~50 ms</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="20" y="120" fill="#c7d2fe" style="font-size:13px" font-weight="700">Inventory</text>
    <rect x="200" y="100" width="50" height="28" rx="6" fill="#a5b4fc" />
    <text x="265" y="120" fill="#93a6bd" style="font-size:12px">~100 ms</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="20" y="165" fill="#fdba74" style="font-size:13px" font-weight="700">Payment</text>
    <rect x="250" y="145" width="80" height="28" rx="6" fill="#fb923c" />
    <text x="345" y="165" fill="#93a6bd" style="font-size:12px">own work short</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="20" y="210" fill="#fecaca" style="font-size:13px" font-weight="700">Fraud check</text>
    <rect x="330" y="190" width="420" height="28" rx="6" fill="#fb7185" />
    <text x="765" y="210" fill="#fecaca" style="font-size:12px" font-weight="700">~3.5 s</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="160" y="235" width="600" height="22" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="251" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Next investigate fraud check · may also reveal serial work that could run in parallel</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آبشار یک ⁨checkout⁩ چهارثانیه‌ای را نشان می‌دهد: کار خود سرویس سفارش حدود پنجاه میلی‌ثانیه، موجودی حدود صد میلی‌ثانیه، و ⁨fraud check⁩ حدود سه و نیم ثانیه. واضح است کجا باید بعدی را بگردید.

⁨Trace⁩ زمان‌بندی و ساختار را آشکار می‌کند—حتی گاهی تماس‌های سریالی که می‌توانستند موازی شوند. اما به‌تنهایی اثبات خودکار علت ریشه‌ای نیست. می‌گوید زمان کجا صرف شده؛ نمی‌گوید حتماً باگ همان جاست. برای «چرا»، معمولاً لاگ‌های همان ⁨trace ID⁩ را می‌خوانید.

</div>
-->

---
layout: default
class: sc
section: Traces
---

<div class="sc-kicker">Sampling</div>

# Sampling Controls Trace Cost

<div class="sc-lead">Decide early for simplicity · or after completion to keep rare failures</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Head-based</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem; color:#eaf0f8">Decide at request start — e.g. 1%</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Simple and inexpensive</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#fecaca">Can miss rare failures</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Tail-based</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem; color:#eaf0f8">Decide after the trace completes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Keep errors · slow traces · sample of OK</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#fde68a">Must buffer spans until done</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

نمونه‌برداری هزینه‌ی ⁨trace⁩ را کنترل می‌کند. در ⁨head-based sampling⁩ تصمیم از ابتدای درخواست گرفته می‌شود؛ مثلاً یک درصد. ساده و ارزان است، ولی ممکن است شکست‌های نادر را از دست بدهد چون قبل از دانستن نتیجه تصمیم می‌گیرید.

در ⁨tail-based sampling⁩ بعد از اتمام ⁨trace⁩ تصمیم می‌گیرید: خطاها و نمونه‌های کُند را نگه می‌دارید، به‌علاوه‌ی نمونه‌ای از حالت عادی. قدرت بیشتری برای حادثه دارد، ولی باید ⁨span⁩ها را تا پایان بافر کنید. انتخاب بین سادگی و حفظ دم نادر است—نه یک قانون جهان‌شمول.

</div>
-->

---
layout: default
class: sc
section: Diagnosis
---

<div class="sc-kicker">Investigation</div>

# Use All Three Pillars to Diagnose Checkout

<div class="sc-lead">Alert → locate → explain</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="35" width="280" height="150" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="160" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 · Metrics</text>
    <text x="160" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Checkout p99 &gt; 2s</text>
    <text x="160" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Payment latency ↑</text>
    <text x="160" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">~20 min earlier</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="310" :y1="110" :x2="350" :y2="110" color="#3a4d68" :width="2" />
    <rect x="360" y="35" width="280" height="150" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="500" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">2 · Traces</text>
    <text x="500" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Payment → fraud</text>
    <text x="500" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">calls &gt; 3 seconds</text>
    <text x="500" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Where time went</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <ScArrow :x1="650" :y1="110" :x2="690" :y2="110" color="#3a4d68" :width="2" />
    <rect x="700" y="35" width="200" height="150" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="800" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3 · Logs</text>
    <text x="800" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Pool exhausted</text>
    <text x="800" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">waiting on DB</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="210" width="760" height="35" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="233" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metrics: when · Traces: where · Logs: what / why</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تشخیص کندی ⁨checkout⁩ با هر سه ستون. متریک هشدار می‌دهد که ⁨p99⁩ از دو ثانیه گذشته و تأخیر پرداخت از حدود بیست دقیقه قبل بالا رفته. ⁨Trace⁩ نشان می‌دهد تماس پرداخت به ⁨fraud check⁩ بیش از سه ثانیه طول می‌کشد. لاگ‌های همان مسیر می‌گویند ⁨connection pool⁩ دیتابیس ⁨fraud-check⁩ خالی شده و درخواست‌ها منتظر اتصال‌اند.

تفکیک نقش‌ها را حفظ کنید: متریک می‌گوید کی و اینکه چیزی خراب است؛ ⁨trace⁩ می‌گوید کجا؛ لاگ توضیح می‌دهد چه شد یا چرا. این همان الگوی عملی اتصال ستون‌هاست، نه جمع‌آوری جداگانه‌ی سه سیلو.

</div>
-->

---
layout: default
class: sc
section: Correlation
---

<div class="sc-kicker">Correlation</div>

# Metrics, Traces, and Logs Need Links

<div class="sc-lead">Trace IDs on logs · exemplars on metrics · less timestamp guessing</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="220" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="150" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Metric spike</text>
    <text x="150" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exemplar → trace ID</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="270" :y1="85" :x2="340" :y2="85" color="#f4c14a" :width="2.2" flow />
    <rect x="350" y="40" width="220" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Trace</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">waterfall view</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <ScArrow :x1="580" :y1="85" :x2="650" :y2="85" color="#f4c14a" :width="2.2" flow />
    <rect x="660" y="40" width="220" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="770" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Logs</text>
    <text x="770" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">filter by trace ID</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Without links: manual timestamp matching across concurrent requests</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

همبستگی ستون‌ها کار تحقیق را تند می‌کند. ⁨Trace ID⁩ را روی خطوط لاگ بنویسید تا از یک ⁨trace⁩ مستقیم به لاگ‌های مرتبط بروید. ⁨Exemplar⁩ روی متریک یعنی نمونه‌ی ⁨trace ID⁩ چسبیده به یک اندازه‌گیری؛ از روی جهش نمودار به یک ⁨trace⁩ نمایندگی می‌رسید.

بدون این پیوندها مجبورید با تطبیق دستی زمان‌مهرها بین سیستم‌های جدا و درخواست‌های هم‌زمان حدس بزنید—کُند و خطاست. ارزش واقعی ⁨observability⁩ بیشتر از جمع‌آوری سه نوع داده، در اتصال آن‌هاست.

</div>
-->

---
layout: default
class: sc
section: Instrumentation
---

<div class="sc-kicker">Instrumentation</div>

# Instrumentation Creates Telemetry

<div class="sc-lead">Libraries cover common paths · business metrics often need manual code</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="250" height="160" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="165" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Auto from libraries</text>
    <text x="165" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">HTTP servers</text>
    <text x="165" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">DB clients</text>
    <text x="165" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Message queues</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="335" y="40" width="250" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Manual in app code</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">orders / minute</text>
    <text x="460" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">business metric</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="630" y="40" width="250" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="755" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Instrumentation</text>
    <text x="755" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">code that emits</text>
    <text x="755" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">metrics · logs · traces</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Instrumentation⁩ یعنی افزودن کدی که متریک، لاگ، و ⁨trace⁩ تولید می‌کند. برای مسیرهای رایج—سرور ⁨HTTP⁩، کلاینت دیتابیس، صف پیام—کتابخانه‌ها اغلب تله‌متری را خودکار می‌سازند.

ولی متریک‌های کسب‌وکار مثل «سفارش بر دقیقه» معمولاً باید دستی در کد برنامه تعریف شوند؛ چون کتابخانه نمی‌داند «سفارش موفق» از نظر دامنه‌ی شما چیست. ترکیب هوشمندانه: خودکار برای زیرساخت مشترک، دستی برای سیگنال‌های دامنه‌ای که در حادثه برایتان مهم‌اند.

</div>
-->

---
layout: default
class: sc
section: OpenTelemetry
---

<div class="sc-kicker">OpenTelemetry</div>

# OpenTelemetry Separates Instrumentation from Backends

<div class="sc-lead">Vendor-neutral APIs · SDKs · export format — backends are examples only</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="50" width="110" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="75" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Order</text>
    <rect x="145" y="50" width="110" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="200" y="80" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Payment</text>
    <rect x="270" y="50" width="110" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="325" y="80" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">Fraud</text>
    <text x="200" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">OTel SDKs</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="200" :y1="140" :x2="200" :y2="165" color="#3a4d68" :width="2" />
    <rect x="95" y="175" width="210" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="200" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">OTel Collector</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="320" :y1="200" :x2="420" :y2="90" color="#3a4d68" :width="2" />
    <ScArrow :x1="320" :y1="200" :x2="420" :y2="160" color="#3a4d68" :width="2" />
    <ScArrow :x1="320" :y1="200" :x2="420" :y2="230" color="#3a4d68" :width="2" />
    <rect x="430" y="55" width="220" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="540" y="83" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Prometheus · metrics</text>
    <rect x="430" y="125" width="220" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="540" y="153" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Loki / ES · logs</text>
    <rect x="430" y="195" width="220" height="45" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="540" y="223" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Jaeger · traces</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="680" y="100" width="210" height="80" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="785" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Swap backends</text>
    <text x="785" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">keep app instrumentation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨OpenTelemetry⁩ مجموعه‌ای متن‌باز و فروشنده‌خنثی از ⁨API⁩، ⁨SDK⁩، و قالب داده برای تولید و صدور تله‌متری است. سرویس‌ها با ⁨SDK⁩ سیگنال می‌فرستند؛ ⁨Collector⁩ آن را به بک‌اندها فوروارد می‌کند.

⁨Prometheus⁩ برای متریک، ⁨Loki⁩ یا ⁨Elasticsearch⁩ برای لاگ، و ⁨Jaeger⁩ برای ⁨trace⁩ فقط مثال‌اند—نه محصولات اجباری. فایده‌ی خنثی بودن این است که با عوض کردن بک‌اند، کمتر مجبور می‌شوید ⁨instrumentation⁩ برنامه را بازنویسی کنید. قرارداد تولید داده از مقصد ذخیره‌سازی جدا می‌شود.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Design Rule</div>

# Design Instrumentation for Incidents

<div class="sc-lead">If this breaks during an incident, what will I need to know to fix it?</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="30" width="760" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="64" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Incident question → default telemetry</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="120" width="260" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="165" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Useful fields</text>
    <text x="170" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">status · latency · IDs</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="330" y="120" width="260" height="100" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Correlation IDs</text>
    <text x="460" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trace ID on logs</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="120" width="260" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Actionable signals</text>
    <text x="750" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">golden signals · alerts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قاعده‌ی عملی فصل این است: اگر این سرویس وسط حادثه بشکند، برای درست کردنش به چه چیزی نیاز دارم؟ همان چیزها را به‌صورت پیش‌فرض در تله‌متری بگذارید—فیلدهای مفید، شناسه‌های همبستگی، و سیگنال‌های قابل‌اقدام.

این سؤال جلوی متریک‌های تزئینی و لاگ‌های پرحجم بی‌فایده را می‌گیرد. هدف داشبورد زیبا نیست؛ هدف این است که در ساعت سه صبح، مسیر از هشدار به علت کوتاه باشد. ⁨Instrumentation⁩ را برای روز آفتابی طراحی نکنید؛ برای نیمه‌شب حادثه طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Limits</div>

# Common Limits and Practical Choices

<div class="sc-lead">Each pillar’s cost points back to a design choice from this lesson</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Metric cardinality</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Unique labels explode series</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#a7f3d0">Use bounded labels</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Log volume</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Storage and index cost</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#a7f3d0">Levels · centralize · structure</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Trace cost</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Propagation + sampling</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#a7f3d0">Libraries · head or tail sample</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه محدودیت رایج را جمع‌بندی کنیم—بدون توصیه‌ی تازه فراتر از منبع. ⁨Cardinality⁩ متریک با برچسب‌های محدود مهار می‌شود. حجم لاگ با سطح‌بندی، ساختار، و ارسال مرکزی مدیریت می‌شود؛ و مرکزیت هنوز همبستگی نیست. هزینه‌ی ⁨trace⁩ با انتشار درست زمینه و نمونه‌برداری کنترل می‌شود.

هر محدودیت به یک انتخاب طراحی وصل است. اگر فقط «هر سه را جمع کنید» بگویید و این انتخاب‌ها را نکنید، هزینه می‌پردازید بدون اینکه در حادثه سریع‌تر شوید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Connect the Three Pillars

<div class="sc-lead">Collecting all three is not enough — link them</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="30" y="35" width="200" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Metric alert</text>
    <text x="130" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">aggregated · compact</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="240" :y1="75" :x2="290" :y2="75" color="#f4c14a" :width="2.2" />
    <rect x="300" y="35" width="200" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Trace location</text>
    <text x="400" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">needs context + sampling</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="510" :y1="75" :x2="560" :y2="75" color="#f4c14a" :width="2.2" />
    <rect x="570" y="35" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="670" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Log explanation</text>
    <text x="670" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">detailed · costly at scale</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="790" y="35" width="100" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="840" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">IDs</text>
    <text x="840" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:10px">exemplars</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="150" width="760" height="80" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Metrics show when · traces show where · logs show what</text>
    <text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Observability depends on connecting signals — not merely collecting them</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: متریک‌ها تجمیعی و فشرده‌اند؛ لاگ‌ها جزئی‌اند و در مقیاس گران؛ ⁨trace⁩ها کار را بین سرویس‌ها وصل می‌کنند و به انتشار زمینه و نمونه‌برداری نیاز دارند. ⁨Observability⁩ به اتصال سیگنال‌ها با ⁨trace ID⁩ و ⁨exemplar⁩ وابسته است—نه فقط به جمع کردن هر سه.

متریک می‌گوید کی چیزی خراب است، ⁨trace⁩ محل را نشان می‌دهد، لاگ جزئیات رویداد را می‌دهد. ارزش واقعی وقتی است که از هشدار به آبشار و به لاگ، بدون حدس زمان‌مهر، حرکت کنید. ممنون که همراه بودید.

</div>
-->
