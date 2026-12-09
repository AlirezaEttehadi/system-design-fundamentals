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

سلام و خوش آمدید به جلسه‌ی صد و پنجاه‌وسوم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨Dashboards & Runbooks⁩ است: کوتاه کردن فاصله‌ی «هشدار آمد» تا «مشکل مهار شد».

ساعت سه‌ی صبح هشدار نرخ خطای پرداخت می‌آید. داشبورد شصت پنل دارد و معلوم نیست اول کدام مهم است؛ نویسنده‌ی اصلی هم خواب است. بیست دقیقه حدس می‌زنید تا ⁨deploy⁩ یک‌ساعته‌ی پیش پیدا شود—⁨rollback⁩ فقط دو دقیقه است. داشبورد می‌گوید چه خراب است؛ ⁨runbook⁩ می‌گوید چه کار کنید.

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

خط زمان را دنبال کنید: ساعت سه هشدار نرخ خطای سرویس پرداخت می‌آید. داشبورد تیم پر از پنل است—چند نمودار غیرعادی—ولی یادداشتی نیست که اول چه چیزی را چک کنید. بیست دقیقه حدس و گشت‌وگذار طول می‌کشد تا بفهمید ⁨deploy⁩ یک‌ساعته‌ی پیش عامل بوده؛ بعد ⁨rollback⁩ فقط دو دقیقه است.

نکته‌ی درس این نیست که ⁨rollback⁩ سخت است—کشف سخت است. اگر لینک داشبورد متمرکز و ⁨runbook⁩ روشن داشتید، همان دو دقیقه خیلی زودتر شروع می‌شد. هدف جلسه کوتاه کردن همین شکاف کشف است.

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

داشبورد مجموعه‌ای از تجسم متریک‌ها روی یک صفحه است—مثل ⁨Grafana⁩، ⁨Datadog⁩ یا ⁨Kibana⁩. مأموریت عملیاتی‌اش این سه سؤال است: الان سالم است؟ مشکل از کی شروع شد؟ کدام بخش سیستم درگیر است؟

اگر داشبورد نتواند سریع به این‌ها جواب بدهد، تبدیل به انبار داده می‌شود نه ابزار تریاژ. در حادثه، زمان برای گشت‌زنی در نمودارهای تزئینی نیست؛ برای تشخیص محدوده‌ی مشکل است. اسلاید بعد می‌گوید چرا یک صفحه‌ی شلوغ برای همه‌ی نقش‌ها شکست می‌خورد.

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

سه پرسونای متفاوت، سه داشبورد متفاوت می‌خواهند. ⁨On-call⁩ در چند ثانیه باید تشخیص بدهد؛ مالک سرویس به متریک‌های عمیق تشخیصی نیاز دارد؛ مدیر محصول به سفارش، ثبت‌نام و نرخ تبدیل نگاه می‌کند. اگر همه را روی یک صفحه‌ی غول‌پیکر قاطی کنید، ساعت سه‌ی صبح تریاژ شکست می‌خورد.

آزمون یک‌جمله‌ای: اگر نتوانید هدف داشبورد را در یک جمله بگویید—مثلاً «آیا ⁨checkout⁩ همین الان ⁨SLO⁩ خود را برآورده می‌کند؟»—احتمالاً باید آن را بشکنید، نه اینکه پنل اضافه کنید.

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

چهار نوع داشبورد، چهار دامنه‌ی سؤال هستند. ⁨Service⁩ سلامت یک سرویس را با نرخ درخواست، خطا و تأخیر نشان می‌دهد. ⁨Infrastructure⁩ منابع زیرین را می‌بیند: پردازنده، حافظه، دیسک، شبکه و استخر اتصال. ⁨Business⁩ نتیجه‌ی کسب‌وکار را رصد می‌کند—سفارش در دقیقه، موفقیت پرداخت. ⁨SLO⁩ هدف قابلیت اطمینان را با وضعیت فعلی و بودجه‌ی خطای باقی‌مانده مقایسه می‌کند.

هر نوع ارزش خودش را دارد؛ قاطی کردنشان روی یک صفحه، همان شلوغی شصت‌پنلی را می‌سازد. اسلاید بعد جریان سلسله‌مراتبی بین این‌ها را نشان می‌دهد.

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

سلسله‌مراتب داشبورد پاسخ‌دهنده را هدایت می‌کند، نه اینکه همه‌ی نمودارها را یک‌جا پرتاب کند. از ⁨System Overview⁩ شروع کنید: کدام سرویس ناسالم است؟ بعد وارد داشبورد همان سرویس شوید: چه چیزی خراب است؟ بعد به وابستگی‌ها و زیرساخت بروید تا علت را توضیح دهید.

این مسیر از تشخیص گسترده‌ی ناهنجاری به ریشه‌ی محتمل می‌رسد، بدون اینکه مجبور باشید شصت پنل را اسکن کنید. در حادثه، ترتیب مهم‌تر از تعداد پنل است.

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

چیدمان سرویس از بالا به پایین با مسیر ذهنی تریاژ جور است. ردیف اول علائم با روش ⁨RED⁩؛ ردیف میانی سلامت وابستگی‌ها؛ ردیف پایین منابع با روش ⁨USE⁩. چشم انسان از بالا می‌خواند—پس اول تأیید می‌کنید تجربه‌ی کاربر خراب است، بعد می‌پرسید منتظر کیستید، بعد می‌روید سراغ اشباع منابع.

این ترتیب تصادفی نیست: علائم، وابستگی، منابع. اگر منابع را بالای صفحه بگذارید، ممکن است قبل از فهمیدن درد کاربر در پردازنده غرق شوید. سه اسلاید بعد هر ردیف را باز می‌کند.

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

⁨RED⁩ یعنی ⁨Rate⁩، ⁨Errors⁩، ⁨Duration⁩. ردیف بالای داشبورد سرویس باید فوراً بگوید آیا تجربه‌ی کاربر آسیب دیده است: نرخ درخواست، نسبت خطای ⁨5xx⁩، و تأخیر در ⁨p50⁩، ⁨p95⁩ و ⁨p99⁩—با نشان وضعیت آستانه.

اگر خطا بالاست یا دم تأخیر بالا رفته، می‌دانید درد واقعی است و باید عمیق‌تر بروید. اگر نرخ صفر شده، شاید ترافیک نرسیده؛ اگر فقط منابع داغ‌اند ولی ⁨RED⁩ سبز است، شاید هنوز کاربر آسیب ندیده. ردیف اول تأیید علامت است، نه تحلیل ریشه.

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

ردیف دوم سلامت وابستگی‌های پایین‌دست را نشان می‌دهد: تأخیر و خطای پایگاه‌داده، ⁨cache hit/miss⁩، و سرویس‌های خارجی یا داخلی مثل احراز هویت یا تقلب. خیلی وقت‌ها پرداخت «کُند» است چون منتظر سرویس تقلب یا درگاه بیرونی مانده—نه چون منطق خودش سنگین شده.

وقتی پنل وابستگی‌ها کنار علائم باشد، انتشار تأخیر بین‌سرویسی سریع دیده می‌شود. بدون این ردیف، ممکن است ساعت‌ها روی کد پرداخت بگردید در حالی که طرف سوم گیر کرده است.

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

⁨USE⁩ برای منابع زیرساخت است: ⁨Utilization⁩، ⁨Saturation⁩، ⁨Errors⁩. پردازنده و حافظه، مکث‌های ⁨GC⁩، استخر نخ و اتصال—این‌ها توضیح می‌دهند چرا علائم ظاهر شده‌اند، ولی جایگزین علائم نیستند.

تفاوت مهم با تله‌متری علائم این است که ⁨USE⁩ گلوگاه سخت‌افزاری یا ظرفیتی را نشان می‌دهد؛ ⁨RED⁩ درد درخواست را. اول علائم را تأیید کنید، بعد اگر وابستگی‌ها تمیز بودند، به اشباع استخر یا پردازنده نگاه کنید—مثلاً وقتی اتصال پایگاه‌داده پر شده باشد.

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

انتخاب تجسم باید با سؤال جور باشد. سری زمانی برای نرخ، خطا و تأخیر در زمان؛ ⁨single stat⁩ برای وضعیت فعلی با رنگ آستانه؛ ⁨heatmap⁩ برای توزیع کامل تأخیر و خوشه‌های چندقله‌ای؛ جدول مرتب برای ده ⁨endpoint⁩ پرخطا؛ و برای ترکیب خطا، ناحیه‌ی انباشته یا جدول—نه پای چندبرشی.

در استرس حادثه، نمودار تزئینی هزینه دارد. پای برای نرخ درخواست گمراه‌کننده است؛ خط میانگین‌تنها دم دردناک را پنهان می‌کند؛ جدول نامرتب اولویت را نشان نمی‌دهد. اسلاید بعد روی صدک در برابر میانگین تمرکز می‌کند.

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

خطر میانگین این است که دم توزیع را محو می‌کند. در مثال فصل: ده درخواست سریع پنجاه میلی‌ثانیه‌ای و یک درخواست ده‌ثانیه‌ای، میانگین حدود نهصدوپنجاه میلی‌ثانیه می‌دهد—به‌ظاهر قابل‌قبول—در حالی که ⁨p99⁩ درد شدید کاربر را فاش می‌کند.

⁨p50⁩ تجربه‌ی معمول را می‌گوید؛ ⁨p95⁩ و ⁨p99⁩ درد دم را. روی داشبورد تأخیر، فقط خط میانگین نگذارید—چند صدک را با هم نشان دهید تا هم وضعیت عادی و هم بدترین کاربران دیده شوند.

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

در حادثه، نگهداری بد گران است: هشتاد پنل تریاژ را غیرممکن می‌کند؛ خط بدون واحد مبهم است—چهارصد یعنی میلی‌ثانیه، ⁨req/s⁩ یا مگابایت؟ فقط میانگین دم را پنهان می‌کند؛ نبود خط ⁨SLO⁩ و بازه‌های ناسازگار همبستگی جعلی می‌سازد.

این‌ها الگوی عملیاتی‌اند، نه دگم مطلق. اسلاید بعد بازه و وضوح هر کاربرد را جدول می‌کند.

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

بازه و وضوح را با هدف جور کنید: حادثه‌ی زنده سی دقیقه تا دو ساعت با وضوح ثانیه تا یک دقیقه؛ تحقیق سرویس شش تا دوازده ساعت با یک تا پنج دقیقه؛ بازبینی هفتگی هفت تا چهارده روز با سطل یک‌ساعته؛ ظرفیت سی تا صدوهشتاد روز با وضوح ساعت تا روز.

زوم اشتباه یا نویز را فاجعه جلوه می‌دهد یا قطعی را صاف می‌کند. در حادثه اول بازه‌ی کوتاه و ریز را بگذارید.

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

⁨Annotation⁩ نشانه‌هایی روی نمودار است که زمان رخدادها را مشخص می‌کند. باارزش‌ترین‌ها ⁨deploy⁩ هستند: نرخ خطا ساعت دو و ربع می‌پرد، نشانه‌ی استقرار دو و چهارده—همبستگی فوری. تغییر پیکربندی، روشن/خاموش ⁨feature flag⁩، مهاجرت پایگاه‌داده و شروع حوادث قبلی هم زمینه می‌دهند.

بهتر است خط لوله به‌صورت خودکار این نشانه‌ها را بفرستد، نه اینکه دستی یادداشت بگذارید. در داستان سه‌ی صبح، همین یک نشانه‌ی استقرار می‌توانست بیست دقیقه‌ی حدس را به دو دقیقه تبدیل کند.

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

ویرایش شکننده با کلیک‌و‌ذخیره در رابط کاربری، برای سرویس جدید بازآفرینی دستی می‌سازد و به‌مرور منحرف می‌شود. تعریف داشبورد را در کنترل نسخه نگه دارید—⁨JSON⁩، ⁨Terraform⁩، ⁨Jsonnet⁩—با بازبینی هم‌تیمی، بعد با ⁨CI⁩ به ⁨Grafana⁩ یا ⁨Datadog⁩ برسانید.

قالب‌های قابل‌استفاده‌ی مجدد با متغیرهایی مثل نام سرویس، منطقه و خوشه، یک الگوی استاندارد می‌دهند بدون کپی‌پیست. داشبورد به‌عنوان کد، همان انضباطی را به مشاهده‌پذیری می‌آورد که به زیرساخت داده‌اید.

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

⁨Runbook⁩ راهنمای عملیاتی مکتوب برای یک هشدار، سناریوی شکست، یا کار مشخص است—مثل هشدار نرخ خطای پرداخت، دیسک پر، یا چرخش گواهی. استرس یادآوری را ضعیف می‌کند؛ مهندس ممکن است تازه‌کار، خسته، یا ناآشنا با سرویس باشد.

دانش ارشد را از وابستگی به یک نفر جدا می‌کند و تریاژ را تکرارپذیر می‌کند. قانون طلایی فصل: اگر هشدار آن‌قدر مهم است که کسی را بیدار کند، آن‌قدر مهم هست که ⁨runbook⁩ داشته باشد. پل از هشدار تا تشخیص، مهار و تشدید است.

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

ساختار شش‌بخشی: توضیح معنا هشدار—مثلاً وقتی بیش از پنج درصد درخواست‌های پرداخت پنج دقیقه شکست بخورد؛ تأثیر روی مشتری و کسب‌وکار؛ قدم‌های تشخیص مرتب با لینک پنل و فرمان دقیق؛ قدم‌های مهار برای توقف درد کاربر؛ تشدید با مخاطب و کانال مشخص اگر تا زمان معین—مثلاً پانزده دقیقه—حل نشد؛ و در آخر پیش‌زمینه‌ی معماری و پسامورتِم‌ها.

پس‌زمینه آخر می‌آید تا پاسخ‌دهنده مستقیم به اقدام برود، نه اینکه اول طراحی سیستم را بخواند. ترتیب عمدی است: اول عمل، بعد زمینه.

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

مثال فصل را قدم‌به‌قدم ببینید: اول محدوده—خطا سراسری است یا یک منطقه؟ دوم، استقرار ساعت اخیر—اگر هم‌بسته است فوراً ⁨rollback⁩. سوم، اگر ⁨timeout⁩ به درگاه بیرونی است صفحه‌ی وضعیت را ببینید و در صورت لزوم مسیر پشتیبان را روشن کنید. چهارم، اگر استخر اتصال اشباع است فرمان دقیق راه‌اندازی مجدد را بزنید.

بعد از پانزده دقیقه بدون مهار، به لید تیم پرداخت تشدید کنید. هر قدم شرط و اقدام دارد.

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

بهترین تمرین نوشتن: برای مهندس خسته و ناآشنای سه‌ی صبح بنویسید. به‌جای «لاگ را چک کن»، فرمان دقیق، پرچم‌ها، و خروجی سالم مورد انتظار را بگذارید—و خروجی بد را هم توصیف کنید. فرمان‌های مخرب را برگشت‌پذیر کنید و پیامد را واضح بنویسید.

مختصر و عملیاتی باشید؛ سند بیست‌صفحه‌ی طراحی جایگزین ⁨runbook⁩ نیست. اختصاصی بودن، حدس را حذف می‌کند؛ وقتی استرس بالاست، حدس گران‌ترین اشتباه است.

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

فلسفه‌ی ⁨SRE⁩ این است: اول خون‌ریزی کاربر را بند بیاورید، بعد ریشه‌یابی کنید. در فاز حادثه ⁨rollback⁩، تغییر مسیر به ارائه‌دهنده‌ی پشتیبان، یا کاهش ترافیک؛ در فاز بعد از حادثه بررسی عمیق لاگ، وصله، و پسامورتِم.

حادثه‌ی جاری را برای دیباگ زنده‌ی ریشه باز نگه ندارید اگر مهار روشن در دسترس است. در مثال پرداخت، وقتی ⁨deploy⁩ هم‌بسته بود، برگشت فوری درست بود—تحلیل باگ می‌تواند بعد از برگشت سلامت انجام شود.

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

⁨Runbook⁩ کهنه می‌شود. مالکیت روشن تیم سرویس، به‌روزرسانی اجباری در بازبینی پس از حادثه—مخصوصاً اگر دستور غلط یا غایب بود—برچسب آخرین بازبینی، و ⁨game day⁩های شبیه‌سازی‌شده اعتبار را زنده نگه می‌دارند.

متریک اصطکاک تریاژ هم ساده است: اگر کسی می‌پرسد «لینک کجاست؟» یا «فرمان چیست؟»، همان لحظه باید ⁨runbook⁩ را درست کنید. سند مرده از نبود سند خطرناک‌تر است، چون اعتماد کاذب می‌سازد.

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

سه‌گانه‌ی پاسخ وقتی کار می‌کند که لینک دوطرفه باشد: اعلان هشدار به داشبورد مشخص و ⁨runbook⁩ مشخص می‌رود؛ ⁨runbook⁩ به پنل‌ها و کوئری‌های دقیق برمی‌گردد؛ پنل‌ها به تعریف هشدار و ⁨runbook⁩ وصل‌اند. حلقه: هشدار شلیک می‌کند، داشبورد محدوده و زمان را می‌بندد، ⁨runbook⁩ فرمان می‌دهد، مهار می‌کنید و بهبود را تأیید می‌کنید.

جست‌وجوی ویکی حذف می‌شود و دقیقه‌های حیاتی از ⁨MTTM⁩ کم می‌گردد. بدون لینک، حتی بهترین سند هم در استرس پیدا نمی‌شود.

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

پیوستار خودکارسازی سه مرحله دارد. مرحله‌ی یک: تشخیص خودکار—اسکریپت‌ها استقرار اخیر، وضعیت پاد و نرخ خطا را جمع می‌کنند بدون تغییر وضعیت. مرحله‌ی دو: اصلاح یک‌کلیکی—انسان بعد از اعتبارسنجی دکمه یا اسکریپت را می‌زند. مرحله‌ی سه: خودترمیمی کامل—سیستم با شلیک هشدار خودش عمل می‌کند؛ احتیاط زیاد لازم است چون می‌تواند حادثه را بدتر کند.

قانون: اول تشخیص را خودکار کنید؛ مداخله‌ی تغییردهنده‌ی وضعیت را فقط وقتی ایمن و اثبات‌شده است. عجله برای مرحله‌ی سه بدون پایه‌ی یک و دو، خطرناک است.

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

قبل از تحویل ⁨on-call⁩، این چک‌لیست را روی سرویس جدید اعمال کنید: آیا هدف داشبورد در یک جمله گفته می‌شود؟ آیا ردیف بالای ⁨RED⁩ هست؟ آیا خط مبنا‌ی ⁨SLO⁩ دیده می‌شود؟ آیا هر هشدار بیدارکننده به ⁨runbook⁩ لینک دارد؟ آیا فرمان ⁨rollback⁩ یا ⁨failover⁩ واقعاً تست شده؟

این جمع‌بندی عملی فصل است—نه ایده‌آل انتزاعی. اگر یکی منفی است، قبل از اینکه پیجر شبانه روشن شود همان را درست کنید.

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

جمع‌بندی پرانرژی: داشبورد نشان می‌دهد چه چیزی خراب است؛ ⁨runbook⁩ می‌گوید چه کار کنید؛ سلسله‌مراتب از اضافه‌بار شناختی جلوگیری می‌کند؛ کد و آزمون هر دو را زنده نگه می‌دارند. سه‌گانه‌ی هشدار–داشبورد–⁨runbook⁩ و خودکارسازی محتاطانه‌ی تشخیص، دقیقه‌های کشف را می‌کاهد.

مشاهده‌پذیری متفکرانه هم عقل مهندس را در سه‌ی صبح حفظ می‌کند هم اعتماد کاربر را. ممنون که همراه بودید—اگر یک کار بعد از این ویدیو بکنید، لینک ⁨runbook⁩ را به یک هشدار بیدارکننده‌ی واقعی‌تان اضافه کنید و فرمان مهار را یک‌بار در محیط امن تمرین کنید.

</div>
-->
