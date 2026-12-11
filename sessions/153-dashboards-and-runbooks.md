---
theme: default
title: Dashboards & Runbooks
info: |
  Dashboards & Runbooks: Bridging the gap from alert to mitigation — System
  Design Fundamentals, Session 153. A Persian-narrated educational video covering
  the 3 a.m. payment incident discovery gap, dashboard purpose and personas,
  four dashboard types and hierarchy, RED/USE service layout, visualization
  choices, percentiles vs averages, hygiene and time ranges, annotations,
  dashboards as code, runbook anatomy and payment walkthrough, actionable
  writing, mitigation-first response, freshness and game days, the alert–
  dashboard–runbook triad, and the automation continuum. All slide text is
  English; speaker notes are Persian.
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
  ogTitle: Dashboards & Runbooks
  ogDescription: Bridge the gap from alert to mitigation with focused dashboards and actionable runbooks
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 153</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Dashboards &amp;<br>Runbooks<br><span style="color:#f4c14a">Alert → Mitigation</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Bridging the gap from alert to mitigation
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="180" height="110" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="110" y="75" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">60 panels</text>
    <text x="110" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Guess for 20 min</text>
    <text x="110" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Which graph matters?</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="260" y="40" width="180" height="110" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="350" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Alert → links</text>
    <text x="350" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Focused dashboard</text>
    <text x="350" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Actionable runbook</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="100" y="190" width="260" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="220" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">See what’s wrong</text>
    <text x="230" y="242" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Know what to do next</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام. خوش اومدید به جلسه‌ی صد و پنجاه و سوم ⁨System Design Fundamentals⁩. امروز ⁨Dashboards & Runbooks⁩. هدف اینه که فاصله‌ی «هشدار اومد» تا «مشکل مهار شد» کوتاه بشه.

ساعت سه صبح هشدار نرخ خطای پرداخت میاد. داشبورد شصت تا پنل داره و معلوم نیست کدوم رو اول نگاه کنید. نویسنده‌ی اصلی هم خوابه. بیست دقیقه حدس می‌زنید تا ⁨deploy⁩ یک ساعت پیش پیدا بشه. خودِ ⁨rollback⁩ فقط دو دقیقه‌ست. داشبورد می‌گه چی خراب شده. ⁨runbook⁩ می‌گه چیکار کنید.

</div>
-->

---
layout: default
class: sc
section: Incident
---

<div class="sc-kicker">Opening Scenario</div>

# The 3 A.M. Mystery: Discovery vs. Mitigation

<div class="sc-lead">Finding the cause took 20 minutes · rolling back the deploy took 2</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="80" x2="860" y2="80" stroke="#2a3f5c" stroke-width="3" />
    <circle cx="80" cy="80" r="10" fill="#fb7185" />
    <text x="80" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">3:00</text>
    <text x="80" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Alert</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="140" y="55" width="420" height="50" rx="10" fill="rgba(251,146,60,0.16)" stroke="#fb923c" />
    <text x="350" y="85" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">20 min · 60 panels · blind triage</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="620" cy="80" r="10" fill="#f4c14a" />
    <text x="620" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">3:20</text>
    <text x="620" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Found deploy</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="680" y="55" width="160" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="760" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">2 min rollback</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="180" y="170" width="560" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="203" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Shorten discovery — mitigation was already fast</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خط زمان رو دنبال کنید. ساعت سه، هشدار نرخ خطای سرویس پرداخت میاد. داشبورد تیم پر از پنله. چند تا نمودار غیرعادی هست، ولی هیچ یادداشتی نیست که اول چی رو چک کنید. بیست دقیقه حدس و گشت‌وگذار طول می‌کشه تا بفهمید ⁨deploy⁩ یک ساعت پیش عامل بوده. بعدش ⁨rollback⁩ فقط دو دقیقه‌ست.

نکته‌ی درس این نیست که ⁨rollback⁩ سخته. کشف سخته. اگه لینک یه داشبورد جمع‌وجور و یه ⁨runbook⁩ روشن داشتید، همون دو دقیقه خیلی زودتر شروع می‌شد. هدف این جلسه کوتاه کردن همین شکاف کشفه.

</div>
-->

---
layout: default
class: sc
section: Dashboards
---

<div class="sc-kicker">Purpose</div>

# What a Dashboard Is For

<div class="sc-lead">Metric visualizations on one screen — answer triage questions in seconds</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="270" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="165" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Is it healthy now?</text>
    <text x="165" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Current status at a glance</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="325" y="40" width="270" height="160" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">When did it start?</text>
    <text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Timeline of the change</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="40" width="270" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="755" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Which part is broken?</text>
    <text x="755" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Scope the failure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داشبورد یعنی یه صفحه پر از تصویر متریک‌ها. مثل ⁨Grafana⁩، ⁨Datadog⁩ یا ⁨Kibana⁩. تو عملیات سه تا سؤال داره. الان سالمه؟ مشکل از کی شروع شده؟ کدوم بخش سیستم درگیره؟

اگه داشبورد سریع به اینا جواب نده، می‌شه انبار داده، نه ابزار تریاژ. وسط حادثه وقت گشتن تو نمودارهای تزئینی نیست. وقت اینه که محدوده‌ی مشکل رو پیدا کنید. اسلاید بعد می‌گه چرا یه صفحه‌ی شلوغ برای همه‌ی نقش‌ها شکست می‌خوره.

</div>
-->

---
layout: default
class: sc
section: Dashboards
---

<div class="sc-kicker">Audiences</div>

# Dashboard Personas: Avoiding the Cluttered Screen

<div class="sc-lead">Different jobs need different views · one-sentence purpose test</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">On-call</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Diagnose in seconds</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#93a6bd">Symptoms · scope · next action</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Service owner</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Deep diagnostic metrics</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#93a6bd">Dependencies · resources · trends</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Product manager</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Business outcomes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#93a6bd">Orders · signups · conversion</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.26s; padding:0.75rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#99f6e4; font-weight:700">One-sentence test</div>
  <div class="sc-card-sub mt-1" style="font-size:0.92rem">“Is checkout meeting its SLO right now?” — if you can’t say it, split the board</div>
</div>

<!--
<div dir="rtl" lang="fa">

سه جور آدم، سه تا داشبورد جدا می‌خوان. ⁨On-call⁩ تو چند ثانیه باید تشخیص بده. مالک سرویس متریک‌های عمیق تشخیصی می‌خواد. مدیر محصول به سفارش، ثبت‌نام و نرخ تبدیل نگاه می‌کنه. اگه همه‌رو بریزید رو یه صفحه‌ی غول‌پیکر، تریاژ ساعت سه صبح می‌ترکه.

یه آزمون یک‌جمله‌ای. اگه نتونید هدف داشبورد رو تو یه جمله بگید، مثلاً «آیا ⁨checkout⁩ همین الان ⁨SLO⁩ خودش رو نگه داشته؟»، احتمالاً باید بشکونیدش. نه اینکه پنل اضافه کنید.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Taxonomy</div>

# The Four Dashboard Types

<div class="sc-lead">Service · Infrastructure · Business · SLO — each answers a different question</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th>Type</th>
      <th>Primary signals</th>
      <th>Example panels</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#bae6fd">Service</td>
      <td>Health of one service</td>
      <td class="sc-mono">req rate · error rate · latency</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fdba74">Infrastructure</td>
      <td>Underlying compute</td>
      <td class="sc-mono">CPU · mem · disk · net · pools</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fde68a">Business</td>
      <td>Outcomes users pay for</td>
      <td class="sc-mono">orders/min · payment success</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#99f6e4">SLO</td>
      <td>Targets vs. status</td>
      <td class="sc-mono">reliability · error budget left</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

چهار نوع داشبورد، چهار جور سؤال. ⁨Service⁩ سلامت یه سرویس رو نشون می‌ده: نرخ درخواست، خطا، تأخیر. ⁨Infrastructure⁩ منابع زیرین رو می‌بینه: پردازنده، حافظه، دیسک، شبکه، و استخر اتصال. ⁨Business⁩ نتیجه‌ی کسب‌وکار رو رصد می‌کنه. سفارش در دقیقه، موفقیت پرداخت. ⁨SLO⁩ هدف قابلیت اطمینان رو با وضعیت الان و بودجه‌ی خطای باقی‌مونده مقایسه می‌کنه.

هر کدوم ارزش خودشو داره. قاطی کردنشون رو یه صفحه همون شلوغی شصت‌پنلی رو می‌سازه. اسلاید بعد جریان بین اینا رو نشون می‌ده، از بالا به پایین.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Navigation</div>

# The Dashboard Hierarchy

<div class="sc-lead">Wide anomaly → service symptoms → what explains them</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="220" y="20" width="480" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">System Overview</text>
    <text x="460" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Which service is unhealthy?</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="460" :y1="80" :x2="460" :y2="105" color="#3a4d68" :width="2.2" />
    <rect x="220" y="110" width="480" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="460" y="132" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Service Dashboard</text>
    <text x="460" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:12px">What is wrong with this service?</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="460" :y1="170" :x2="460" :y2="195" color="#3a4d68" :width="2.2" />
    <rect x="220" y="200" width="480" height="45" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="228" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Dependencies / Infrastructure · what explains it?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب داشبوردها پاسخ‌دهنده رو هدایت می‌کنه. همه‌ی نمودارها رو یه‌جا پرت نمی‌کنه. از ⁨System Overview⁩ شروع کنید. کدوم سرویس ناسالمه؟ بعد برید تو داشبورد همون سرویس. چی خراب شده؟ بعد برید سراغ وابستگی‌ها و زیرساخت تا علت رو توضیح بدید.

این مسیر از یه ناهنجاری کلی می‌رسه به ریشه‌ی محتمل. بدون اینکه مجبور باشید شصت تا پنل رو اسکن کنید. تو حادثه، ترتیب مهم‌تر از تعداد پنله.

</div>
-->

---
layout: default
class: sc
section: Layout
---

<div class="sc-kicker">Service Layout</div>

# Structuring a Service Dashboard: Top-to-Bottom Flow

<div class="sc-lead">Symptoms first · then dependencies · then raw resources</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="25" width="760" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Row 1 · Symptoms · RED</text>
    <text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rate · Errors · Duration</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="80" y="100" width="760" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="123" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Row 2 · Dependencies</text>
    <text x="460" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">DB · cache · external / internal services</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="175" width="760" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="460" y="198" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Row 3 · Resources · USE</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · memory · GC · pools</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چیدمان سرویس از بالا به پایین با مسیر ذهنی تریاژ جور درمیاد. ردیف اول علائم، با روش ⁨RED⁩. ردیف وسط سلامت وابستگی‌ها. ردیف پایین منابع، با روش ⁨USE⁩. چشم آدم از بالا می‌خونه. پس اول مطمئن می‌شید تجربه‌ی کاربر خراب شده. بعد می‌پرسید منتظر کی هستید. بعد می‌رید سراغ اشباع منابع.

این ترتیب تصادفی نیست. علائم، وابستگی، منابع. اگه منابع رو بذارید بالای صفحه، ممکنه قبل از فهمیدن درد کاربر تو پردازنده غرق شید. سه تا اسلاید بعد هر ردیف رو باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Layout
---

<div class="sc-kicker">Row 1 · RED</div>

# Row 1: The RED Method for Symptoms

<div class="sc-lead">Confirm user experience is compromised before drilling deeper</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Rate</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.95rem">req/s</div>
    <div class="sc-chip good mt-3" style="font-size:0.85rem">Traffic present</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fecaca">Errors</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.95rem">5xx ratio</div>
    <div class="sc-chip bad mt-3" style="font-size:0.85rem">Above threshold</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Duration</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.95rem">p50 · p95 · p99</div>
    <div class="sc-chip gold mt-3" style="font-size:0.85rem">Tail rising</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨RED⁩ یعنی ⁨Rate⁩، ⁨Errors⁩، ⁨Duration⁩. ردیف بالای داشبورد سرویس باید فوراً بگه آیا تجربه‌ی کاربر آسیب دیده. نرخ درخواست، نسبت خطای ⁨5xx⁩، و تأخیر تو ⁨p50⁩، ⁨p95⁩ و ⁨p99⁩. با یه نشان وضعیت آستانه.

اگه خطا بالاست یا دم تأخیر رفته بالا، می‌دونید درد واقعیه و باید عمیق‌تر برید. اگه نرخ صفر شده، شاید ترافیک نرسیده. اگه فقط منابع داغن ولی ⁨RED⁩ سبزه، شاید هنوز کاربر آسیب ندیده. ردیف اول تأیید علامته، نه تحلیل ریشه.

</div>
-->

---
layout: default
class: sc
section: Layout
---

<div class="sc-kicker">Row 2 · Dependencies</div>

# Row 2: Dependency Health

<div class="sc-lead">Payment may be “slow” because fraud or the gateway is slow</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="20" width="240" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Payment service</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="380" :y1="80" :x2="160" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="460" :y1="80" :x2="460" :y2="120" color="#3a4d68" :width="2" />
    <ScArrow :x1="540" :y1="80" :x2="760" :y2="120" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="130" width="220" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="165" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Database</text>
    <text x="150" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">query latency · errors</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="350" y="130" width="220" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Cache</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hit / miss latency</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="660" y="130" width="220" height="90" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="770" y="165" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Fraud / gateway</text>
    <text x="770" y="190" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">errors · timeouts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ردیف دوم سلامت وابستگی‌های پایین‌دست رو نشون می‌ده. تأخیر و خطای پایگاه‌داده، ⁨cache hit/miss⁩، و سرویس‌های خارجی یا داخلی مثل احراز هویت یا تقلب. خیلی وقت‌ها پرداخت «کُند»ه چون منتظر سرویس تقلب یا درگاه بیرونی مونده. نه چون منطق خودش سنگین شده.

وقتی پنل وابستگی‌ها کنار علائم باشه، انتشار تأخیر بین سرویس‌ها زود دیده می‌شه. بدون این ردیف، ممکنه ساعت‌ها رو کد پرداخت بگردید، در حالی که طرف سوم گیر کرده.

</div>
-->

---
layout: default
class: sc
section: Layout
---

<div class="sc-kicker">Row 3 · USE</div>

# Row 3: Resource Health with the USE Method

<div class="sc-lead">Utilization · Saturation · Errors — for bottlenecks under the symptoms</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Utilization</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">How busy is the resource?</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#99f6e4">CPU · memory · disk</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Saturation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">How much queued / waiting?</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#fdba74">thread · connection pools</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Errors</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Resource-level failures</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#fecaca">GC pauses · pool rejects</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨USE⁩ برای منابع زیرساختیه. ⁨Utilization⁩، ⁨Saturation⁩، ⁨Errors⁩. پردازنده و حافظه، مکث‌های ⁨GC⁩، استخر نخ و اتصال. اینا توضیح می‌دن چرا علائم ظاهر شدن. ولی جای علائم رو نمی‌گیرن.

فرق مهم با تله‌متری علائم اینه که ⁨USE⁩ گلوگاه سخت‌افزار یا ظرفیت رو نشون می‌ده. ⁨RED⁩ درد درخواست رو. اول علائم رو تأیید کنید. بعد اگه وابستگی‌ها تمیز بودن، برید سراغ اشباع استخر یا پردازنده. مثلاً وقتی اتصال پایگاه‌داده پر شده باشه.

</div>
-->

---
layout: default
class: sc
section: Viz
---

<div class="sc-kicker">Chart Choice</div>

# Choosing the Right Visualization

<div class="sc-lead">Match the question to the format — avoid decorative charts under stress</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th>Format</th>
      <th>Use for</th>
      <th>Avoid</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#bae6fd">Time series</td>
      <td>Rates · errors · latency over time</td>
      <td>Pie charts for rates</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fde68a">Single stat</td>
      <td>Current value · green/yellow/red</td>
      <td>Dense lines for “now”</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#99f6e4">Heatmap</td>
      <td>Full latency distribution · clusters</td>
      <td>Average-only lines</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#fdba74">Sorted table</td>
      <td>Top offenders · ranked lists</td>
      <td>Unsorted tables</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#c7d2fe">Stacked area / table</td>
      <td>Error composition</td>
      <td>Multi-slice pies</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

انتخاب نمودار باید با سؤال جور باشه. سری زمانی برای نرخ، خطا و تأخیر در طول زمان. ⁨single stat⁩ برای وضعیت الان، با رنگ آستانه. ⁨heatmap⁩ برای توزیع کامل تأخیر و خوشه‌های چندقله‌ای. جدول مرتب برای ده تا ⁨endpoint⁩ پرخطا. برای ترکیب خطا، ناحیه‌ی انباشته یا جدول. نه نمودار دایره‌ای.

وسط استرس حادثه، نمودار تزئینی هزینه داره. دایره برای نرخ درخواست گمراه‌کننده‌ست. خط میانگینِ تنها، دم دردناک رو قایم می‌کنه. جدول نامرتب اولویت رو نشون نمی‌ده. اسلاید بعد روی صدک در برابر میانگین تمرکز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Viz
---

<div class="sc-kicker">Latency Truth</div>

# Why Percentiles Beat Averages

<div class="sc-lead">10 × 50 ms + 1 × 10 s → average ≈ 950 ms · p99 shows the pain</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Average-only view</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem; color:#eaf0f8">10 requests at 50 ms</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; color:#fecaca">1 request at 10 seconds</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.95rem; color:#99f6e4">avg ≈ 950 ms</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Looks “okay” · hides the outlier</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Percentile view</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem"><span style="color:#99f6e4">p50</span> · typical ≈ 50 ms</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem"><span style="color:#fdba74">p95 / p99</span> · user pain</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem; color:#fecaca">Tail latency is what users feel</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Show p50 and p95/p99 together</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

خطر میانگین اینه که دم توزیع رو محو می‌کنه. تو مثال فصل: ده تا درخواست سریع پنجاه میلی‌ثانیه‌ای، و یه درخواست ده‌ثانیه‌ای. میانگین حدود نهصد و پنجاه میلی‌ثانیه می‌شه. ظاهرش قابل قبوله. در حالی که ⁨p99⁩ درد شدید کاربر رو لو می‌ده.

⁨p50⁩ تجربه‌ی معمول رو می‌گه. ⁨p95⁩ و ⁨p99⁩ درد دم رو. رو داشبورد تأخیر فقط خط میانگین نذارید. چند تا صدک رو با هم نشون بدید تا هم وضعیت عادی دیده بشه، هم بدترین کاربرها.

</div>
-->

---
layout: default
class: sc
section: Hygiene
---

<div class="sc-kicker">Anti-Patterns</div>

# Dashboard Hygiene: Common Anti-Patterns

<div class="sc-lead">Under incident stress, clutter and ambiguity burn minutes</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Panel creep</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">80+ panels over a year → triage impossible</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.75rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fdba74">Missing units / labels</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">A line at 400 — ms? req/s? MB?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.75rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Averages only</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Tail latency disappears</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.75rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">No SLO reference lines</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">No visible horizontal target</div>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.75rem 0.95rem; grid-column: 1 / -1">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Mismatched time windows</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Panels on different ranges → false correlations</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو حادثه، نگهداری بد گرونه. هشتاد تا پنل تریاژ رو غیرممکن می‌کنه. خط بدون واحد مبهمه. چهارصد یعنی میلی‌ثانیه، ⁨req/s⁩، یا مگابایت؟ فقط میانگین، دم رو قایم می‌کنه. نبود خط ⁨SLO⁩ و بازه‌های ناسازگار همبستگی الکی می‌سازه.

اینا الگوی عملیاتی‌ان، نه قانون مطلق. اسلاید بعد بازه و وضوح هر کاربرد رو جدول می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Hygiene
---

<div class="sc-kicker">Defaults</div>

# Time Range & Resolution Alignment

<div class="sc-lead">Wrong zoom either invents spikes or smooths outages away</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th>Use case</th>
      <th>Default window</th>
      <th>Resolution</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fecaca">Live incident</td>
      <td>30 min – 2 hours</td>
      <td class="sc-mono">seconds – 1 min</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fdba74">Service investigation</td>
      <td>6 – 12 hours</td>
      <td class="sc-mono">1 – 5 min</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#fde68a">Weekly reliability review</td>
      <td>7 – 14 days</td>
      <td class="sc-mono">1 hour</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#99f6e4">Capacity planning</td>
      <td>30 – 180 days</td>
      <td class="sc-mono">hours – days</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

بازه و وضوح رو با هدف جور کنید. حادثه‌ی زنده: سی دقیقه تا دو ساعت، با وضوح ثانیه تا یک دقیقه. تحقیق سرویس: شش تا دوازده ساعت، با یک تا پنج دقیقه. بازبینی هفتگی: هفت تا چهارده روز، با سطل یک‌ساعته. ظرفیت: سی تا صد و هشتاد روز، با وضوح ساعت تا روز.

زوم اشتباه یا نویز رو فاجعه جلوه می‌ده، یا قطعی رو صاف می‌کنه. تو حادثه اول بازه‌ی کوتاه و ریز رو بذارید.

</div>
-->

---
layout: default
class: sc
section: Context
---

<div class="sc-kicker">Annotations</div>

# Event Annotations: Contextualizing Telemetry

<div class="sc-lead">Markers connect symptoms to recent changes — deploys are highest value</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="40" x2="60" y2="190" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="190" x2="880" y2="190" stroke="#2a3f5c" stroke-width="2" />
    <polyline points="70,160 180,155 280,150 360,145 420,40 520,35 620,38 720,42 820,45"
      fill="none" stroke="#fb7185" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
    <text x="40" y="50" fill="#fecaca" style="font-size:11px" font-weight="700">5xx</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <line x1="300" y1="50" x2="300" y2="190" stroke="#a5b4fc" stroke-width="2" stroke-dasharray="5 4" />
    <text x="300" y="30" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Flag 2:10</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="400" y1="50" x2="400" y2="190" stroke="#f4c14a" stroke-width="2.5" />
    <text x="400" y="30" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Deploy 2:14</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <circle cx="420" cy="40" r="6" fill="#fb7185" />
    <text x="500" y="55" fill="#fecaca" style="font-size:12px" font-weight="800">Errors jump 2:15</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Also mark: config · migrations · past incident starts · pipeline-emitted</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Annotation⁩ نشونه روی نموداره که زمان رخدادها رو مشخص می‌کنه. باارزش‌ترین‌ها ⁨deploy⁩ هستن. نرخ خطا ساعت دو و ربع می‌پره، نشانه‌ی استقرار دو و چهارده. همبستگی فوری. تغییر پیکربندی، روشن و خاموش ⁨feature flag⁩، مهاجرت پایگاه‌داده، و شروع حوادث قبلی هم زمینه می‌دن.

بهتره خط لوله خودش این نشانه‌ها رو بفرسته، نه اینکه دستی یادداشت بذارید. تو داستان ساعت سه صبح، همین یه نشانه‌ی استقرار می‌تونست بیست دقیقه‌ی حدس رو بکنه دو دقیقه.

</div>
-->

---
layout: default
class: sc
section: As Code
---

<div class="sc-kicker">Version Control</div>

# Dashboards as Code

<div class="sc-lead">Stop fragile click-and-save drift · review reusable templates</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="80" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">JSON / Jsonnet</text>
    <text x="130" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Terraform · Git</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="245" :y1="115" :x2="300" :y2="115" color="#3a4d68" :width="2.2" />
    <rect x="310" y="80" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="410" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">PR + review</text>
    <text x="410" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Peer feedback</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="525" :y1="115" :x2="580" :y2="115" color="#3a4d68" :width="2.2" />
    <rect x="590" y="80" width="280" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="730" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">CI → Grafana / Datadog</text>
    <text x="730" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Templated vars</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="180" y="185" width="560" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">service · region · cluster as parameters</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ویرایش شکننده با کلیک و ذخیره تو رابط کاربری، برای سرویس جدید یعنی ساختن دستی دوباره. و کم‌کم منحرف می‌شه. تعریف داشبورد رو تو کنترل نسخه نگه دارید. ⁨JSON⁩، ⁨Terraform⁩، ⁨Jsonnet⁩. با بازبینی هم‌تیمی. بعد با ⁨CI⁩ برسون به ⁨Grafana⁩ یا ⁨Datadog⁩.

قالب‌های قابل استفاده‌ی دوباره، با متغیرهایی مثل نام سرویس، منطقه و خوشه، یه الگوی استاندارد می‌دن. بدون کپی‌پیست. داشبورد به‌عنوان کد، همون انضباطی رو به مشاهده‌پذیری میاره که به زیرساخت دادید.

</div>
-->

---
layout: default
class: sc
section: Runbooks
---

<div class="sc-kicker">Definition</div>

# What Is a Runbook?

<div class="sc-lead">If an alert is worth a wake-up, it is worth a runbook</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="85" width="130" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="85" y="118" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Alert</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="160" :y1="112" :x2="195" :y2="112" color="#3a4d68" :width="2" />
    <rect x="205" y="85" width="130" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="270" y="118" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Runbook</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="345" :y1="112" :x2="380" :y2="112" color="#3a4d68" :width="2" />
    <rect x="390" y="85" width="130" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="455" y="118" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Diagnose</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="530" :y1="112" :x2="565" :y2="112" color="#3a4d68" :width="2" />
    <rect x="575" y="85" width="130" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="640" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Mitigate</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="715" :y1="112" :x2="750" :y2="112" color="#3a4d68" :width="2" />
    <rect x="760" y="85" width="130" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="825" y="118" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Escalate</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Cognitive offload for junior, tired, or unfamiliar responders</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Runbook⁩ راهنمای عملیاتی نوشته‌شده‌ست برای یه هشدار، یه سناریوی شکست، یا یه کار مشخص. مثل هشدار نرخ خطای پرداخت، دیسک پر، یا چرخش گواهی. استرس حافظه رو ضعیف می‌کنه. مهندس ممکنه تازه‌کار باشه، خسته باشه، یا سرویس رو نشناسه.

دانش ارشد رو از وابستگی به یه نفر جدا می‌کنه و تریاژ رو تکرارپذیر می‌کنه. قانون طلایی فصل: اگه هشدار انقدر مهمه که یکی رو بیدار کنه، انقدر مهم هست که ⁨runbook⁩ داشته باشه. پل از هشدار تا تشخیص، مهار، و تشدید.

</div>
-->

---
layout: default
class: sc
section: Runbooks
---

<div class="sc-kicker">Template</div>

# The Anatomical Structure of a Good Runbook

<div class="sc-lead">Action sections first · architecture background last</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">1. Description</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">&gt;5% payment fails for 5m</div>
  </div>
  <div class="sc-card sc-in" style="--d:.07s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fdba74">2. Impact</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Purchases fail · revenue</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">3. Diagnosis</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Ordered checks · links · queries</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">4. Mitigation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Stop user impact first</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">5. Escalation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Who · where · after 15 min</div>
  </div>
  <div class="sc-card sc-in" style="--d:.19s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">6. Background</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Architecture · postmortems last</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ساختار شش‌بخشی. اول توضیح معنا. مثلاً وقتی بیش از پنج درصد درخواست‌های پرداخت، پنج دقیقه شکست بخورن. بعد تأثیر روی مشتری و کسب‌وکار. بعد قدم‌های تشخیص، مرتب، با لینک پنل و فرمان دقیق. بعد قدم‌های مهار برای توقف درد کاربر. بعد تشدید، با مخاطب و کانال مشخص، اگه تا یه زمان معین، مثلاً پانزده دقیقه، حل نشد. آخرش پیش‌زمینه‌ی معماری و پسامورتِم‌ها.

پس‌زمینه آخر میاد تا پاسخ‌دهنده مستقیم بره سراغ اقدام. نه اینکه اول طراحی سیستم رو بخونه. ترتیب عمدیه. اول عمل، بعد زمینه.

</div>
-->

---
layout: default
class: sc
section: Runbooks
---

<div class="sc-kicker">Example</div>

# Runbook Walkthrough: Payment Error Rate

<div class="sc-lead">Conditional branches · mitigate early when evidence is clear</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="200" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1. Scope</text>
    <text x="120" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Global vs one region</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="250" y="30" width="200" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2. Deploys</text>
    <text x="350" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Last hour → rollback</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="480" y="30" width="200" height="70" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="580" y="58" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">3. Gateway</text>
    <text x="580" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Status → failover</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="710" y="30" width="190" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="805" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">4. DB pool</text>
    <text x="805" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Saturated → restart</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="180" y="140" width="560" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="175" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Escalation</text>
    <text x="460" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Unmitigated after 15 minutes → payments team lead</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال فصل رو قدم‌به‌قدم ببینید. اول محدوده. خطا سراسریه یا مال یه منطقه؟ دوم، استقرار ساعت اخیر. اگه هم‌بسته بود، فوراً ⁨rollback⁩. سوم، اگه ⁨timeout⁩ به درگاه بیرونی بود، صفحه‌ی وضعیت رو ببینید و اگه لازم شد مسیر پشتیبان رو روشن کنید. چهارم، اگه استخر اتصال اشباع بود، فرمان دقیق راه‌اندازی مجدد رو بزنید.

بعد از پانزده دقیقه بدون مهار، به لید تیم پرداخت تشدید کنید. هر قدم شرط داره و اقدام.

</div>
-->

---
layout: default
class: sc
section: Writing
---

<div class="sc-kicker">Specificity</div>

# Writing Actionable Runbook Steps

<div class="sc-lead">Write for a tired stranger at 3 a.m. — exact commands, expected output</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Bad</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">“Check the logs”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#93a6bd">Vague · no query · no healthy baseline</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Good</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; color:#99f6e4; line-height:1.45">kubectl logs deploy/payments --since=15m | grep ERROR</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Expected healthy: few/no ERROR lines</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Rollback cmd + consequences stated</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

بهترین تمرین نوشتن: برای مهندس خسته و ناآشنای ساعت سه صبح بنویسید. به‌جای «لاگ رو چک کنید»، فرمان دقیق، پرچم‌ها، و خروجی سالم مورد انتظار رو بذارید. خروجی بد رو هم توصیف کنید. فرمان‌های مخرب رو برگشت‌پذیر کنید و پیامد رو واضح بنویسید.

مختصر و عملیاتی باش. سند بیست‌صفحه‌ی طراحی جای ⁨runbook⁩ رو نمی‌گیره. مشخص بودن، حدس رو حذف می‌کنه. وقتی استرس بالاست، حدس گرون‌ترین اشتباهه.

</div>
-->

---
layout: default
class: sc
section: Writing
---

<div class="sc-kicker">Priorities</div>

# Mitigation First, Root Cause Later

<div class="sc-lead">Stop user bleeding now · postmortem and patch after recovery</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Incident phase</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">Rollback deploy</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Fail over provider</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Shed traffic</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Stop user pain first</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem 1.05rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#c7d2fe">Post-incident</div>
    <div class="sc-card-sub mt-3" style="font-size:0.92rem">Inspect logs deeply</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Patch the bug</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Write the postmortem</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#93a6bd">Learn after recovery</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

فلسفه‌ی ⁨SRE⁩ اینه: اول خون‌ریزی کاربر رو بند بیارید، بعد ریشه‌یابی کنید. تو فاز حادثه ⁨rollback⁩، تغییر مسیر به ارائه‌دهنده‌ی پشتیبان، یا کم کردن ترافیک. تو فاز بعد از حادثه، بررسی عمیق لاگ، وصله، و پسامورتِم.

حادثه‌ی جاری رو برای دیباگ زنده‌ی ریشه باز نگه ندار، اگه مهار روشن دم دسته. تو مثال پرداخت، وقتی ⁨deploy⁩ هم‌بسته بود، برگشت فوری درست بود. تحلیل باگ می‌تونه بعد از برگشت سلامت انجام بشه.

</div>
-->

---
layout: default
class: sc
section: Freshness
---

<div class="sc-kicker">Maintenance</div>

# Keeping Runbooks Alive & Tested

<div class="sc-lead">Docs decay · ownership and drills keep them trustworthy</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="190" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="135" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Clear owner</text>
    <text x="135" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Service team</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="260" y="40" width="190" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="355" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Post-incident</text>
    <text x="355" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Mandatory update</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="480" y="40" width="190" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="575" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Last-reviewed</text>
    <text x="575" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Visible timestamp</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="700" y="40" width="180" height="80" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="790" y="75" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Game days</text>
    <text x="790" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Chaos simulations</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="160" y="160" width="600" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="193" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">“Where’s the link?” / “What command?” → fix the runbook now</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Runbook⁩ کهنه می‌شه. مالکیت روشن تیم سرویس، به‌روزرسانی اجباری تو بازبینی بعد از حادثه، مخصوصاً اگه دستور غلط یا غایب بود، برچسب آخرین بازبینی، و ⁨game day⁩های شبیه‌سازی‌شده اعتبار رو زنده نگه می‌دارن.

متریک اصطکاک تریاژ هم ساده‌ست. اگه یکی می‌پرسه «لینک کجاست؟» یا «فرمان چیه؟»، همون لحظه باید ⁨runbook⁩ رو درست کنید. سند مرده از نبود سند خطرناک‌تره. چون اعتماد الکی می‌سازه.

</div>
-->

---
layout: default
class: sc
section: Triad
---

<div class="sc-kicker">Closed Loop</div>

# The Response Triad: Alerts, Dashboards, and Runbooks

<div class="sc-lead">Bidirectional deep links cut minutes off mean time to mitigate</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="220" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="170" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Alert</text>
    <text x="170" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">URLs to dash + runbook</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="350" y="30" width="220" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Dashboard</text>
    <text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Scope · timeline · links out</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <rect x="640" y="30" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="750" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Runbook</text>
    <text x="750" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Panels · exact queries</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="280" :y1="65" :x2="340" :y2="65" color="#3a4d68" :width="2" />
    <ScArrow :x1="570" :y1="65" :x2="630" :y2="65" color="#3a4d68" :width="2" />
    <ScArrow :x1="750" :y1="110" :x2="460" :y2="155" color="#3a4d68" :width="2" />
    <ScArrow :x1="170" :y1="110" :x2="400" :y2="155" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="220" y="165" width="480" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="198" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Fire → scope → mitigate → verify recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه‌گانه‌ی پاسخ وقتی کار می‌کنه که لینک دوطرفه باشه. اعلان هشدار می‌ره به یه داشبورد مشخص و یه ⁨runbook⁩ مشخص. ⁨runbook⁩ برمی‌گرده به پنل‌ها و کوئری‌های دقیق. پنل‌ها وصلن به تعریف هشدار و ⁨runbook⁩. حلقه اینه: هشدار شلیک می‌کنه، داشبورد محدوده و زمان رو می‌بنده، ⁨runbook⁩ فرمان می‌ده، مهار می‌کنید و بهبود رو تأیید می‌کنید.

جست‌وجوی ویکی حذف می‌شه و دقیقه‌های حیاتی از ⁨MTTM⁩ کم می‌شه. بدون لینک، حتی بهترین سند هم تو استرس پیدا نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: Automation
---

<div class="sc-kicker">Maturity</div>

# The Runbook Automation Spectrum

<div class="sc-lead">Automate diagnosis first · mutate only when safe and proven</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.95rem">
    <div class="sc-chip teal" style="font-size:0.8rem; margin-bottom:0.5rem">Stage 1</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Automated diagnosis</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Collect deploys · pods · error rates</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#93a6bd">Read-only · no state change</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 0.95rem">
    <div class="sc-chip gold" style="font-size:0.8rem; margin-bottom:0.5rem">Stage 2</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">One-click fixes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Scripts / buttons after human check</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#93a6bd">Responder triggers intentionally</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 0.95rem">
    <div class="sc-chip bad" style="font-size:0.8rem; margin-bottom:0.5rem">Stage 3</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Self-healing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">System acts on alert alone</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#93a6bd">High caution · can worsen incidents</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پیوستار خودکارسازی سه مرحله داره. مرحله‌ی یک: تشخیص خودکار. اسکریپت‌ها استقرار اخیر، وضعیت پاد، و نرخ خطا رو جمع می‌کنن، بدون تغییر وضعیت. مرحله‌ی دو: اصلاح یک‌کلیکی. آدم بعد از اعتبارسنجی دکمه یا اسکریپت رو می‌زنه. مرحله‌ی سه: خودترمیمی کامل. سیستم با شلیک هشدار خودش عمل می‌کنه. احتیاط زیاد لازم داره، چون می‌تونه حادثه رو بدتر کنه.

قانون: اول تشخیص رو خودکار کنید. مداخله‌ای که وضعیت رو عوض می‌کنه فقط وقتی ایمن و اثبات‌شده‌ست. عجله برای مرحله‌ی سه، بدون پایه‌ی یک و دو، خطرناکه.

</div>
-->

---
layout: default
class: sc
section: Readiness
---

<div class="sc-kicker">Audit</div>

# Production Readiness Checklist

<div class="sc-lead">Before on-call handoff, can you answer yes to each item?</div>

<div class="sc-card sc-in mt-2" style="--d:.06s; padding:1rem 1.15rem">
  <div class="sc-list" style="gap:0.5rem">
    <div class="item" style="font-size:1rem">Single-sentence dashboard purpose</div>
    <div class="item" style="font-size:1rem">RED top row on the service board</div>
    <div class="item" style="font-size:1rem">SLO baseline reference lines visible</div>
    <div class="item" style="font-size:1rem">Every wake-up alert links a runbook</div>
    <div class="item" style="font-size:1rem">Rollback / failover command tested</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از تحویل ⁨on-call⁩، این چک‌لیست رو روی سرویس جدید اعمال کنید. آیا هدف داشبورد تو یه جمله گفته می‌شه؟ آیا ردیف بالا ⁨RED⁩ هست؟ آیا خط مبنای ⁨SLO⁩ دیده می‌شه؟ آیا هر هشدار بیدارکننده به ⁨runbook⁩ لینک داره؟ آیا فرمان ⁨rollback⁩ یا ⁨failover⁩ واقعاً تست شده؟

این جمع‌بندی عملی فصله. نه یه ایده‌آل روی کاغذ. اگه یکی‌شون جوابش منفیه، قبل از اینکه پیجر شبانه روشن بشه همون رو درست کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Reducing Mean Time to Mitigation

<div class="sc-lead">See what’s wrong · know what to do · keep both alive under stress</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="430" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="235" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Dashboards show what’s wrong</text>
    <text x="235" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Hierarchy · RED/USE · right viz</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="470" y="30" width="430" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="685" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Runbooks dictate what to do</text>
    <text x="685" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Specific steps · mitigate first</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="20" y="125" width="430" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="235" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Hierarchy prevents overload</text>
    <text x="235" y="177" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Overview → service → dependencies</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="470" y="125" width="430" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="685" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Code &amp; tests keep both alive</text>
    <text x="685" y="177" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Git · reviews · game days · triad links</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. داشبورد نشون می‌ده چی خراب شده. ⁨runbook⁩ می‌گه چیکار کنید. ترتیب داشبوردها از اضافه‌بار ذهنی جلوگیری می‌کنه. کد و آزمون هر دو رو زنده نگه می‌دارن. سه‌گانه‌ی هشدار، داشبورد، ⁨runbook⁩، و خودکارسازی محتاطانه‌ی تشخیص، دقیقه‌های کشف رو کم می‌کنه.

مشاهده‌پذیری حساب‌شده هم عقل مهندس رو ساعت سه صبح حفظ می‌کنه، هم اعتماد کاربر رو. ممنون که همراه بودید. اگه بعد از این ویدیو فقط یه کار بکنید، لینک ⁨runbook⁩ رو به یه هشدار بیدارکننده‌ی واقعی خودتون اضافه کنید، و فرمان مهار رو یه‌بار تو محیط امن تمرین کنید.

</div>
-->
