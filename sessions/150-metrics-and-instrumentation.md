---
theme: default
title: Metrics & Instrumentation
info: |
  Metrics & Instrumentation: Measure system behavior over time — System Design
  Fundamentals, Session 150. A Persian-narrated educational video covering the
  checkout latency incident, metric time series and labels, metrics vs logs,
  counters/gauges/histograms, counter vs gauge pitfalls, histograms vs summaries,
  percentiles and fan-out, RED and USE methods, four golden signals, business
  metrics, instrumentation and finally-block safety, automatic vs manual
  instrumentation, label cardinality and route templates, pull vs push collection,
  time-series storage and downsampling, naming/units, dashboards, symptom-based
  alerts, and SLOs. All slide text is English; speaker notes are Persian.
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
  ogTitle: Metrics & Instrumentation
  ogDescription: Measure system behavior over time with counters, gauges, histograms, and bounded labels
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 150</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Metrics &amp;<br>Instrumentation<br><span style="color:#f4c14a">Measure Over Time</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Measure system behavior over time
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="24" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Checkout · 15 minutes</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="40" y1="200" x2="420" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="40" y1="60" x2="40" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <polyline points="50,185 120,180 190,170 260,145 330,95 400,70" fill="none" stroke="#fb7185" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
    <text x="50" y="215" fill="#93a6bd" style="font-size:11px">t0</text>
    <text x="390" y="215" fill="#93a6bd" style="font-size:11px">+15m</text>
    <text x="48" y="188" fill="#bae6fd" style="font-size:11px" font-weight="700">200 ms</text>
    <text x="360" y="62" fill="#fecaca" style="font-size:12px" font-weight="800">2 s</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="235" width="175" height="48" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="127" y="255" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">DB pool</text>
    <text x="127" y="273" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Near capacity</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="235" y="235" width="185" height="48" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="327" y="255" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Metric alert</text>
    <text x="327" y="273" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="800">Before complaints</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاهم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨Metrics & Instrumentation⁩ است: چطور رفتار سیستم را در طول زمان اندازه بگیریم تا قبل از اینکه مشتری‌ها فریاد بزنند، مشکل را ببینیم.

سناریوی انگیزشی این است: در حدود پانزده دقیقه، تأخیر ⁨checkout⁩ از دویست میلی‌ثانیه به دو ثانیه می‌رسد و استخر اتصال پایگاه‌داده به ظرفیت نزدیک می‌شود. اگر متریک و هشدار داشته باشید، مهندس‌ها زودتر از شکایت‌های گسترده خبردار می‌شوند. بدون متریک، معمولاً وقتی می‌فهمید که صندوق پشتیبانی پر شده—یعنی دیرتر و با درد بیشتر. در حدود چهارده دقیقه، انواع متریک، صدک‌ها، ⁨RED⁩ و ⁨USE⁩، ابزارگذاری، ⁨cardinality⁩، جمع‌آوری ⁨pull/push⁩، ذخیره‌سازی، داشبورد و ⁨SLO⁩ را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Definition</div>

# What Is a Metric?

<div class="sc-lead">Named numeric value over time · timestamp · optional key-value labels</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in sc-mono" style="--d:.06s; padding:0.85rem 1rem; font-size:0.88rem; line-height:1.55">
    <div style="color:#93a6bd"># One observation</div>
    <div style="color:#eaf0f8">http_requests_total</div>
    <div style="color:#99f6e4">value = 18421</div>
    <div style="color:#fde68a">ts = 12:04:15</div>
    <div style="color:#bae6fd">labels: endpoint, status</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Distinct time series</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.82rem; color:#99f6e4">…{endpoint="checkout", status="200"}</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#fecaca">…{endpoint="checkout", status="500"}</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Name + label set = one series</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

متریک یک مقدار عددی نام‌دار است که در طول زمان ثبت می‌شود؛ معمولاً با ⁨timestamp⁩ و اغلب با برچسب‌های کلید-مقدار. هر ترکیب یکتای نام متریک به‌علاوه‌ی مجموعه‌ی برچسب‌ها، یک ⁨time series⁩ جدا می‌سازد.

در اسلاید، ⁨http_requests_total⁩ با مقدار و زمان دیده می‌شود. برچسب‌هایی مثل ⁨endpoint⁩ و ⁨status⁩ اجازه می‌دهند برش بزنید: سری موفق ⁨checkout/200⁩ با سری خطای ⁨checkout/500⁩ فرق دارد. همین برش‌هاست که داشبورد و هشدار را مفید می‌کند—نه فقط یک عدد کلی برای کل سیستم.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Complementary Signals</div>

# Metrics vs. Logs

<div class="sc-lead">Compact trends for alerts · event detail for investigation</div>

<table class="sc-table mt-2" style="font-size:0.95rem">
  <thead>
    <tr>
      <th></th>
      <th style="color:#bae6fd">Metrics</th>
      <th style="color:#99f6e4">Logs</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td>Data type</td><td>Numeric time series</td><td>Event text / structured records</td></tr>
    <tr class="sc-in" style="--d:.08s"><td>Question</td><td>Is something wrong? Trends?</td><td>What specifically happened?</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Storage cost</td><td>Compact · cheaper</td><td>High volume · expensive</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Typical use</td><td>Dashboards · alerts</td><td>Deep investigation</td></tr>
    <tr class="sc-in" style="--d:.2s"><td>Retention</td><td>Longer (often rolled up)</td><td>Shorter / tiered</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

متریک و لاگ مکمل‌اند، جایگزین هم نیستند. متریک اندازه‌گیری فشرده‌ی عددی است برای روند، داشبورد، و هشدار. لاگ رکورد رویداد با جزئیات بالاست برای اینکه بفهمید دقیقاً چه اتفاقی افتاده.

از نظر هزینه، متریک معمولاً ارزان‌تر و فشرده‌تر است؛ لاگ حجم زیاد می‌سازد. نگه‌داری متریک اغلب طولانی‌تر است—گاهی با ⁨rollup⁩—در حالی که لاگ‌ها کوتاه‌تر یا لایه‌بندی می‌شوند. الگوی عملی این است: متریک می‌گوید «چیزی غلط است»؛ لاگ کمک می‌کند «چرا و برای کدام درخواست» را باز کنید.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Metric Types · Counter</div>

# Counters: Measure Change

<div class="sc-lead">Monotonic totals · rates over a window beat lifetime totals</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">http_requests_total · scraped every 15s</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="55" width="140" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">1200</text>
    <text x="110" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">t = 0s</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="195" :y1="100" :x2="230" :y2="100" color="#3a4d68" :width="2" />
    <rect x="240" y="55" width="140" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="310" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">1245</text>
    <text x="310" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">t = 15s</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="395" :y1="100" :x2="430" :y2="100" color="#3a4d68" :width="2" />
    <rect x="440" y="55" width="140" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="510" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">1290</text>
    <text x="510" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">t = 30s</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="595" :y1="100" :x2="630" :y2="100" color="#3a4d68" :width="2" />
    <rect x="640" y="55" width="140" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="710" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">+3 /s</text>
    <text x="710" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rate over window</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Restarts reset counters · Prometheus-style rate() detects resets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Counter⁩ مجموعه‌ای یکنواخت افزایشی است: تعداد درخواست‌ها، خطاها، یا بایت‌ها. عدد عمر کل معمولاً کم‌فایده است؛ آنچه می‌خواهید نرخ در یک بازه است—مثلاً سه درخواست بر ثانیه از اختلاف نمونه‌های پانزده‌ثانیه‌ای.

وقتی فرایند ری‌استارت می‌شود، شمارنده به صفر برمی‌گردد. سیستم‌های شبیه ⁨Prometheus⁩ هنگام محاسبه‌ی نرخ، این ⁨reset⁩ را تشخیص می‌دهند تا جهش منفی ساختگی نسازند. پس برای رویدادهای انباشتی، شمارنده به‌علاوه‌ی کوئری نرخ، مدل درست است—نه نگاه کردن به عدد مطلق همیشگی.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Metric Types · Gauge</div>

# Gauges: Measure Current State

<div class="sc-lead">Values that rise and fall — memory, queues, connections, temperature</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">queue_size over time</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <line x1="60" y1="200" x2="860" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="50" x2="60" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <polyline points="80,170 180,140 280,90 380,110 480,70 580,120 680,150 780,100" fill="none" stroke="#5eead4" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" />
    <circle cx="280" cy="90" r="6" fill="#f4c14a" />
    <circle cx="480" cy="70" r="6" fill="#fb7185" />
    <circle cx="680" cy="150" r="6" fill="#7dd3fc" />
    <text x="280" y="75" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">peak</text>
    <text x="480" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">busy</text>
    <text x="680" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">draining</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="100" y="215" width="720" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="236" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Memory · queue depth · active connections · temperature</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Gauge⁩ مقدار فعلی را نشان می‌دهد و می‌تواند بالا و پایین برود. عمق صف نمونه‌ی کلاسیک است: شلوغ می‌شود، بعد خالی می‌شود. حافظه، تعداد اتصال‌های فعال، و حتی دما هم معمولاً ⁨gauge⁩ هستند.

برخلاف شمارنده، اینجا «نرخ افزایش همیشگی» معنا ندارد؛ سؤال این است که همین‌الان وضعیت منبع چقدر است. در اسلاید می‌بینید صف اوج می‌گیرد و دوباره پایین می‌آید—همان رفتاری که ⁨gauge⁩ برایش ساخته شده.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Pitfall</div>

# Counter or Gauge?

<div class="sc-lead">Do not use a gauge for per-interval event counts — short spikes disappear between scrapes</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Gauge of “events this interval”</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem; color:#eaf0f8">Spike between scrapes</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.85rem; color:#fdba74">scrape sees 0 again</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Burst can vanish from observations</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Counter of every event</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem; color:#eaf0f8">Each request increments once</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.85rem; color:#99f6e4">rate() preserves the change</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Spike survives for rate calculation</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اشتباه رایج: برای شمارش رویداد در هر بازه از ⁨gauge⁩ استفاده کنید. اگر ترافیک ناگهانی بین دو ⁨scrape⁩ بیاید و تا نمونه‌ی بعدی صفر شود، آن پیک ممکن است اصلاً دیده نشود.

⁨Counter⁩ هر رویداد را ثبت می‌کند و تغییر را نگه می‌دارد؛ بعد با محاسبه‌ی نرخ، همان جهش کوتاه هم در بازه ظاهر می‌شود. قاعده: اگر چیزی «اتفاق افتاد و تمام شد»، شمارنده؛ اگر چیزی «همین‌الان چقدر است»، ⁨gauge⁩.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Metric Types · Histogram</div>

# Histograms: Capture Distributions

<div class="sc-lead">Cumulative buckets of observations — approximate percentiles at query time</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <text x="460" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Latency buckets · cumulative counts</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="130" width="140" height="70" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="110" y="160" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">≤50 ms</text>
    <text x="110" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">45k</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="200" y="100" width="140" height="100" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="270" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">≤100 ms</text>
    <text x="270" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">77k</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="360" y="70" width="140" height="130" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="430" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">≤250 ms</text>
    <text x="430" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">95k</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="55" width="140" height="145" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="590" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">≤500 ms</text>
    <text x="590" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">99k</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="680" y="40" width="140" height="160" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="750" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">all</text>
    <text x="750" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">100k</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="215" width="720" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="236" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Bucket counts sum across instances · percentiles from cumulative shape</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Histogram⁩ مشاهدات را در سطل‌های تجمعی می‌ریزد. در مثال درس: کمتر-مساوی پنجاه میلی‌ثانیه چهل‌وپنج‌هزار؛ کمتر-مساوی صد، هفتادوهفت‌هزار؛ کمتر-مساوی دویست‌وپنجاه، نودوپنج‌هزار؛ کمتر-مساوی پانصد، نودونه هزار؛ و همه‌ی مشاهدات صدهزار.

چون سطل‌ها تجمعی‌اند، می‌توانید تقریبی از صدک‌ها را موقع کوئری بسازید و شمارش سطل‌ها را بین نمونه‌ها جمع کنید. دقت تقریبی به مرز سطل‌ها وابسته است—ولی برای تأخیر سرویس، همین مدل معمولاً پایه‌ی درست است.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Trade-offs</div>

# Histograms vs. Summaries

<div class="sc-lead">Histograms aggregate across instances · summaries fix percentiles in the app</div>

<table class="sc-table mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th></th>
      <th style="color:#bae6fd">Histogram</th>
      <th style="color:#fde68a">Summary</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td>Percentiles</td><td>Computed at query time</td><td>Computed in the application</td></tr>
    <tr class="sc-in" style="--d:.08s"><td>Across instances</td><td>Bucket counts combine correctly</td><td>Per-instance percentiles cannot merge correctly</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Choose later</td><td>Pick new percentiles in queries</td><td>Percentiles fixed in advance</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Precision</td><td>Approx. by bucket boundaries</td><td>Exact for chosen quantiles on that instance</td></tr>
  </tbody>
</table>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.85rem">
  Averaging per-instance p99 ≠ service-level p99 · histograms are the usual latency default
</div>

<!--
<div dir="rtl" lang="fa">

تفاوت کلیدی: ⁨histogram⁩ صدک را موقع کوئری از سطل‌های قابل‌تجمیع می‌سازد؛ ⁨summary⁩ صدک را داخل اپلیکیشن حساب می‌کند. میانگین گرفتن از ⁨p99⁩ چند نمونه، ⁨p99⁩ سطح سرویس نمی‌دهد—چون صدک‌ها قابل‌ادغام صحیح نیستند.

⁨Histogram⁩ اجازه می‌دهد بعداً صدک جدید انتخاب کنید؛ دقت تقریبی به مرز سطل وابسته است. ⁨Summary⁩ روی همان نمونه برای صدک‌های ازپیش‌انتخاب‌شده دقیق‌تر است، ولی انعطاف و تجمیع ضعیف‌تری دارد. برای اندازه‌گیری تأخیر، معمولاً ⁨histogram⁩ انتخاب پیش‌فرض بهتر است.

</div>
-->

---
layout: default
class: sc
section: Percentiles
---

<div class="sc-kicker">Why Percentiles</div>

# Percentiles Reveal Tail Latency

<div class="sc-lead">990 × 50 ms + 10 × 4 s → average &lt; 100 ms · p99 = 4 s</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">1,000 requests</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem; color:#eaf0f8">990 take 50 ms</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; color:#fecaca">10 take 4 seconds</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.9rem; color:#99f6e4">avg ≈ 89.5 ms</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Looks “fine” if you only watch the mean</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Tail view</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem"><span style="color:#99f6e4">p50</span> · median request ≈ 50 ms</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem"><span style="color:#fecaca">p99</span> · slowest 1% ≈ 4 s</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem; color:#fde68a">1M req/hour → 10,000 slow requests/hour</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">One percent is still a lot of users</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

میانگین به‌تنهایی دم توزیع را پنهان می‌کند. در مثال درس، از هزار درخواست، نهصدونود تا پنجاه میلی‌ثانیه طول می‌کشند و ده تا چهار ثانیه. میانگین زیر صد میلی‌ثانیه است—اما یک درصد کاربران چهار ثانیه منتظر می‌مانند.

⁨p50⁩ میانه‌ی درخواست است؛ ⁨p99⁩ کندترین یک درصد را نشان می‌دهد. اگر یک میلیون درخواست در ساعت داشته باشید، همان یک درصد می‌شود ده‌هزار درخواست کُند در هر ساعت. برای تجربه کاربر، چند صدک را ببینید—نه فقط میانگین.

</div>
-->

---
layout: default
class: sc
section: Percentiles
---

<div class="sc-kicker">Distributed Effect</div>

# Fan-Out Amplifies Slow Dependencies

<div class="sc-lead">One page request · many backend calls · higher chance at least one is slow</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="20" width="200" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="54" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Page request</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="400" :y1="85" :x2="140" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="430" :y1="85" :x2="300" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="460" :y1="85" :x2="460" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="490" :y1="85" :x2="620" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="85" :x2="780" :y2="130" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="50" y="140" width="130" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="174" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Auth</text>
    <rect x="210" y="140" width="130" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="275" y="174" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Catalog</text>
    <rect x="370" y="140" width="180" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="174" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Recommendations</text>
    <rect x="580" y="140" width="130" height="55" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="645" y="174" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Cart</text>
    <rect x="740" y="140" width="130" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="805" y="174" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Ads</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="140" y="220" width="640" height="28" rx="8" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="240" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">More fan-out → higher chance the user waits on a slow dependency</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در سیستم‌های توزیع‌شده، یک درخواست صفحه اغلب به چند فراخوانی بک‌اند وابسته است. هر وابستگی تأخیر خودش را دارد؛ پس احتمال اینکه حداقل یکی کُند باشد بالا می‌رود—حتی اگر هر سرویس به‌تنهایی بیشتر وقت‌ها سریع باشد.

این همان دلیلی است که دم تأخیر مهم می‌شود: کاربر پایان مسیر را حس می‌کند، نه میانگین هر وابستگی را. منبع عددی احتمالی مشخصی برای این اسلاید نمی‌دهد؛ نکته‌ی مفهومی است: چند صدک را ببینید و فقط به میانگین اکتفا نکنید، مخصوصاً وقتی ⁨fan-out⁩ زیاد است.

</div>
-->

---
layout: default
class: sc
section: Frameworks
---

<div class="sc-kicker">Request-Driven Services</div>

# RED: Request Health

<div class="sc-lead">Rate · Errors · Duration — caller’s view of each service and important endpoint</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Rate</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Requests per second</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#99f6e4">http_requests_total</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Errors</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Failing requests</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#fdba74">status ≥ 500 / failed</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Duration</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Latency · histogram</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.82rem; color:#fde68a">p50 · p95 · p99</div>
  </div>
</div>

<div class="sc-chip teal mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.85rem">
  Apply RED per service and important endpoint to judge health from callers’ perspective
</div>

<!--
<div dir="rtl" lang="fa">

روش ⁨RED⁩ برای سرویس‌های درخواست‌محور است: ⁨Rate⁩ یعنی درخواست بر ثانیه؛ ⁨Errors⁩ درخواست‌های ناموفق؛ ⁨Duration⁩ تأخیر درخواست که معمولاً با ⁨histogram⁩ و صدک‌ها اندازه گرفته می‌شود.

این سه تا را روی هر سرویس و ⁨endpoint⁩ مهم اعمال کنید تا سلامت را از دید فراخواننده ببینید—نه فقط از دید منابع داخلی. اگر نرخ خطا بالا برود یا ⁨p99⁩ جهش کند، کاربر همان را حس می‌کند؛ ⁨RED⁩ دقیقاً همان علائم را قاب می‌کند.

</div>
-->

---
layout: default
class: sc
section: Frameworks
---

<div class="sc-kicker">Resources · Brendan Gregg</div>

# USE: Resource Health

<div class="sc-lead">Utilization · Saturation · Errors — for every resource that can bottleneck</div>

<table class="sc-table mt-1" style="font-size:0.82rem">
  <thead>
    <tr>
      <th>Resource</th>
      <th>Utilization</th>
      <th>Saturation</th>
      <th>Errors</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td>CPU</td><td>% busy</td><td>Run queue / load</td><td>Hardware / throttle faults</td></tr>
    <tr class="sc-in" style="--d:.07s"><td>Disk</td><td>% time busy / bandwidth</td><td>I/O wait queue</td><td>I/O errors</td></tr>
    <tr class="sc-in" style="--d:.1s"><td>Network</td><td>Bandwidth use</td><td>Dropped / queued packets</td><td>Retransmits · NIC errors</td></tr>
    <tr class="sc-in" style="--d:.13s"><td>Conn. pool</td><td>In-use / max</td><td>Waiters for a connection</td><td>Timeouts · acquire failures</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Thread pool</td><td>Active / max</td><td>Queued tasks</td><td>Rejected executions</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

روش ⁨USE⁩ که در منبع به ⁨Brendan Gregg⁩ نسبت داده شده، روی منابع تمرکز دارد: ⁨Utilization⁩ یعنی چقدر مشغول است؛ ⁨Saturation⁩ یعنی آیا کار صف شده یا اضافه بار شده؛ ⁨Errors⁩ یعنی آیا خود منبع شکست می‌خورد.

برای پردازنده، دیسک، شبکه، استخر اتصال، و استخر نخ مثال ببینید. فرق ظریف مهم است: شلوغ بودن با صف داشتن یکی نیست. صد درصد ⁨utilization⁩ ممکن است هنوز سالم باشد؛ وقتی صف انتظار یا رد شدن کار ظاهر می‌شود، ⁨saturation⁩ زنگ خطر است.

</div>
-->

---
layout: default
class: sc
section: Frameworks
---

<div class="sc-kicker">Google SRE</div>

# RED, USE, and the Four Golden Signals

<div class="sc-lead">Latency · Traffic · Errors · Saturation — related, not identical frameworks</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="200" height="80" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="140" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Latency</text>
    <text x="140" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ RED Duration</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="260" y="30" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="360" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Traffic</text>
    <text x="360" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ RED Rate</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="480" y="30" width="200" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="580" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Errors</text>
    <text x="580" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ RED Errors</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="700" y="30" width="180" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="790" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Saturation</text>
    <text x="790" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ USE focus</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="100" y="150" width="720" height="80" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">RED shows user-facing symptoms · USE helps find the constrained resource</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Golden signals bridge both views — frameworks overlap, they are not identical</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چهار سیگنال طلایی کتاب ⁨SRE⁩ گوگل عبارتند از: تأخیر، ترافیک، خطا، و ⁨saturation⁩. سه تای اول با ⁨RED⁩ هم‌پوشانی قوی دارند؛ ⁨saturation⁩ بیشتر به دنیای ⁨USE⁩ نزدیک است.

این چارچوب‌ها را یکی فرض نکنید. ⁨RED⁩ علائم روبه‌کاربر را نشان می‌دهد؛ ⁨USE⁩ کمک می‌کند منبع محدود یا خراب را پیدا کنید. سیگنال‌های طلایی پلی بین این دو نگاه‌اند: هم علائم درخواست، هم فشار روی منابع. در عمل از هر سه نقشه برای پوشش کامل استفاده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Business
---

<div class="sc-kicker">Product Health</div>

# Business Metrics Matter

<div class="sc-lead">Infrastructure can look healthy while orders fall — measure product outcomes too</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Technical looks fine</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Error rate normal · p99 OK · CPU calm</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem; color:#fecaca">Orders drop 30%</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Checkout UI hides payment button in one browser</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Track outcomes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Orders per minute</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Signups</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Payment success rate</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Messages sent</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Compare before / after a deploy</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

متریک فنی می‌تواند کاملاً طبیعی بماند در حالی که کسب‌وکار آسیب دیده است. مثال درس: باگ رابط ⁨checkout⁩ دکمه‌ی پرداخت را در یک مرورگر پنهان می‌کند؛ سرورها سالم‌اند، ولی سفارش‌ها مثلاً سی درصد کم می‌شوند.

پس متریک‌های کسب‌وکار را هم اندازه بگیرید: سفارش بر دقیقه، ثبت‌نام، نرخ موفقیت پرداخت، پیام‌های ارسالی. ارزش‌شان در سلامت محصول است و در مقایسه‌ی قبل/بعد از انتشار—چون زمان ⁨deploy⁩ اغلب کلید تشخیص رگرسیون محصولی است که زیررادار زیرساخت می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Instrumentation
---

<div class="sc-kicker">Definition</div>

# What Is Instrumentation?

<div class="sc-lead">Code or tooling records measurements at meaningful points in the request path</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="70" width="150" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="105" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Start timer</text>
    <text x="105" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">request begins</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="195" :y1="115" :x2="235" :y2="115" color="#3a4d68" :width="2" flow />
    <rect x="245" y="70" width="150" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="320" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Handle</text>
    <text x="320" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business logic</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="410" :y1="115" :x2="450" :y2="115" color="#3a4d68" :width="2" flow />
    <rect x="460" y="70" width="150" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="535" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">+ Counter</text>
    <text x="535" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">endpoint · status</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="625" :y1="115" :x2="665" :y2="115" color="#3a4d68" :width="2" flow />
    <rect x="675" y="70" width="200" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="775" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Observe duration</text>
    <text x="775" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">latency histogram</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="160" y="195" width="600" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="221" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Instrumentation = recording observations where the work happens</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Instrumentation⁩ یعنی کد یا ابزار، اندازه‌گیری را در نقاط معنادار مسیر ثبت کند. برای یک ⁨handler⁩ درخواست HTTP: زمان شروع را بگیرید، درخواست را پردازش کنید، شمارنده‌ی درخواست را با برچسب ⁨endpoint⁩ و ⁨status⁩ افزایش دهید، مدت را در ⁨histogram⁩ تأخیر ثبت کنید، و شکست‌ها را هم شامل کنید.

بدون ابزارگذاری، سیستم متریک چیزی برای نشان دادن ندارد. اسلاید بعدی روی ایمنی ثبت—به‌خصوص بلوک ⁨finally⁩—تمرکز می‌کند تا درخواست‌های شکست‌خورده هم شمرده و زمان‌سنجی شوند.

</div>
-->

---
layout: default
class: sc
section: Instrumentation
---

<div class="sc-kicker">Safe Recording</div>

# Instrument Requests Safely

<div class="sc-lead">Record in finally · include failures · use route templates as labels</div>

<div class="sc-card sc-in sc-mono mt-2" style="--d:.06s; padding:0.85rem 1.1rem; font-size:0.82rem; line-height:1.55">
  <div style="color:#93a6bd"># Pseudocode</div>
  <div style="color:#eaf0f8">start = now()</div>
  <div style="color:#eaf0f8">status = "500"</div>
  <div style="color:#99f6e4">try:</div>
  <div style="color:#eaf0f8; padding-left:1.2rem">status = handle(request)</div>
  <div style="color:#fde68a">finally:</div>
  <div style="color:#bae6fd; padding-left:1.2rem">requests.inc(endpoint="/checkout", status=status)</div>
  <div style="color:#bae6fd; padding-left:1.2rem">latency.observe(now() - start, endpoint="/checkout")</div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.16s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Route template labels stay bounded · raw paths explode cardinality
</div>

<!--
<div dir="rtl" lang="fa">

ثبت را در ⁨finally⁩ بگذارید تا حتی وقتی استثنا رخ می‌دهد، شمارش و زمان‌سنجی انجام شود. اگر فقط مسیر موفق را ابزارگذاری کنید، داشبورد خطا را کم‌نشان می‌دهد و تأخیر شکست‌ها ناپدید می‌شود.

برچسب‌های ⁨endpoint⁩ و ⁨status⁩ مفید و معمولاً محدودند. مهم: از قالب مسیر مثل ⁨/checkout⁩ یا ⁨/users/:id⁩ استفاده کنید، نه مسیر خام با شناسه‌های یکتا. جزئیات هر کاربر را به لاگ و ⁨trace⁩ بسپارید؛ متریک باید سری‌های پایدار و قابل‌تجمیع بسازد.

</div>
-->

---
layout: default
class: sc
section: Instrumentation
---

<div class="sc-kicker">Coverage Strategy</div>

# Automatic and Manual Instrumentation

<div class="sc-lead">Frameworks cover generic ops · business concepts still need hand-written metrics</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Automatic</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Frameworks · HTTP clients</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">DB drivers · queue libraries</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">OpenTelemetry plugins</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Generic request / query / publish ops</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Manual</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Orders created</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Payment provider success</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Domain-specific funnels</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fde68a">Business meaning auto tools cannot infer</div>
  </div>
</div>

<div class="sc-chip teal mt-3 sc-in" style="--d:.24s">Most production systems use both</div>

<!--
<div dir="rtl" lang="fa">

خیلی از فریم‌ورک‌ها، کلاینت‌های HTTP، درایور پایگاه‌داده، و کتابخانه‌های صف متریک توکار یا پلاگین دارند. ⁨OpenTelemetry⁩ هم برای کتابخانه‌های رایج ⁨auto-instrumentation⁩ می‌دهد و عملیات عمومی را پوشش می‌دهد.

اما مفاهیم کسب‌وکار مثل سفارش ساخته‌شده یا موفقیت پرداخت نزد یک ⁨provider⁩ خاص را ابزار خودکار حدس نمی‌زند—باید دستی ثبت شوند. سیستم‌های پروداکشن معمولاً هر دو را با هم دارند: خودکار برای پوشش پایه، دستی برای معنای محصول.

</div>
-->

---
layout: default
class: sc
section: Cardinality
---

<div class="sc-kicker">Series Explosion</div>

# Label Cardinality

<div class="sc-lead">Each unique label combination creates a time series — keep values bounded</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="400" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="240" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Manageable</text>
    <text x="240" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">10 × 20 × 5</text>
    <text x="240" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:22px" font-weight="800">≈ 1,000 series</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="40" width="400" height="160" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="680" y="85" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Dangerous</text>
    <text x="680" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">+ user_id × 1,000,000</text>
    <text x="680" y="160" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800">up to ≈ 1B series</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ترکیب یکتای برچسب یک سری زمانی می‌سازد. مثال مدیریت‌پذیر درس: ده سرویس در بیست ⁨endpoint⁩ در پنج کد وضعیت—تا حدود هزار سری. قابل‌قبول است.

اگر ⁨user_id⁩ با یک میلیون کاربر اضافه شود، تا حدود یک میلیارد سری ممکن است رشد کند. این به هزینه، کارایی کوئری، و حتی پایداری سیستم مانیتورینگ آسیب می‌زند. قانون طلایی: مقادیر برچسب را محدود نگه دارید؛ جزئیات تک‌کاربر را به لاگ و ⁨trace⁩ بفرستید.

</div>
-->

---
layout: default
class: sc
section: Cardinality
---

<div class="sc-kicker">Label Hygiene</div>

# Route Templates, Not Raw Paths

<div class="sc-lead">/users/123 is unbounded · /users/:id stays one series · details go to logs/traces</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.95rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Unsafe</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:1rem; color:#fecaca">/users/123</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.9rem; color:#fdba74">/users/456</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.9rem; color:#fdba74">/users/789</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">One series per user ID</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.95rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Bounded</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:1rem; color:#a7f3d0">/users/:id</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">One series for the route</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Per-user detail → logs &amp; traces</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مسیر خام مثل ⁨/users/123⁩ برای هر کاربر یک سری جدید می‌سازد—یعنی ⁨cardinality⁩ نامحدود. قالب مسیر ⁨/users/:id⁩ یک سری پایدار برای همان ⁨route⁩ می‌سازد.

تقسیم کار این است: متریک روند و سلامت مسیر را نشان می‌دهد؛ لاگ و ⁨trace⁩ جزئیات یک کاربر یا یک درخواست را نگه می‌دارند. اگر شناسه‌ی کاربر را برچسب متریک کنید، سیستم مانیتورینگ را با سری‌های یکتا خفه می‌کنید بدون اینکه ارزش داشبورد بیشتری بگیرید.

</div>
-->

---
layout: default
class: sc
section: Collection
---

<div class="sc-kicker">Collection Models</div>

# Pull vs. Push Collection

<div class="sc-lead">Prometheus scrapes /metrics · StatsD/OTel can push · short jobs often need push</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Pull</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">App exposes <span class="sc-mono">/metrics</span></div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Scrape every 15–30 seconds</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#99f6e4">Failed scrape ⇒ target unreachable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Push</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">App sends to a collector</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">StatsD model · OTel can push</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fde68a">Fits short-lived batch jobs</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Long-running service: pull works well · 20-second batch job may finish before a scrape
</div>

<!--
<div dir="rtl" lang="fa">

در مدل ⁨pull⁩، اپلیکیشن مقادیر را روی یک ⁨endpoint⁩ مثل ⁨/metrics⁩ در معرض می‌گذارد و سیستم مانیتورینگ—مثلاً ⁨Prometheus⁩—هر پانزده یا سی ثانیه ⁨scrape⁩ می‌کند. شکست ⁨scrape⁩ خودش سیگنال است: هدف در دسترس نیست.

در مدل ⁨push⁩، اپلیکیشن متریک را به یک ⁨collector⁩ می‌فرستد؛ ⁨StatsD⁩ این مدل را دارد و ⁨OpenTelemetry⁩ هم می‌تواند به ⁨collector⁩ ⁨push⁩ کند. برای سرویس‌های بلندمدت ⁨pull⁩ خوب کار می‌کند؛ ولی جاب دسته‌ای بیست‌ثانیه‌ای ممکن است قبل از رسیدن ⁨scraper⁩ تمام شود—آنجا ⁨push⁩ مناسب‌تر است.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">TSDB · Retention</div>

# Time-Series Storage and Downsampling

<div class="sc-lead">Recent detail for incidents · coarser rollups for trends and capacity planning</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="280" height="120" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="180" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Last 2 weeks</text>
    <text x="180" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">15-second</text>
    <text x="180" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full resolution</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="340" y="50" width="260" height="120" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="470" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">2 weeks → 3 months</text>
    <text x="470" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">1-minute</text>
    <text x="470" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rollups</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <rect x="620" y="50" width="260" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="750" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3 months → 2 years</text>
    <text x="750" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">5-minute</text>
    <text x="750" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rollups</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="100" y="195" width="720" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="221" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Prometheus · InfluxDB · VictoriaMetrics — compress similar consecutive values</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پایگاه‌های سری زمانی مثل ذخیره‌ی داخلی ⁨Prometheus⁩، ⁨InfluxDB⁩، و ⁨VictoriaMetrics⁩ برای نوشتن مقادیر زمان‌دار و کوئری بازه‌ای بهینه‌اند؛ فشرده‌سازی از شباهت مقادیر متوالی سود می‌برد.

مبادله‌ی نگه‌داری و وضوح در مثال درس: دو هفته‌ی اخیر با وضوح کامل پانزده‌ثانیه برای دیباگ حادثه؛ از دو هفته تا سه ماه با ⁨rollup⁩ یک‌دقیقه‌ای برای مقایسه؛ از سه ماه تا دو سال با ⁨rollup⁩ پنج‌دقیقه‌ای برای روند و ظرفیت‌سنجی. داده‌ی قدیمی‌تر می‌تواند نمونه‌کاهش شود در حالی که داده‌ی اخیر جزئی می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Naming
---

<div class="sc-kicker">Conventions</div>

# Metric Naming and Units

<div class="sc-lead">Put units in the name · prefer base units · keep label names consistent across services</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card good sc-in sc-mono" style="--d:.06s; padding:0.9rem 1rem; font-size:0.88rem; line-height:1.55">
    <div style="color:#a7f3d0">http_request_duration_seconds</div>
    <div style="color:#a7f3d0">response_size_bytes</div>
    <div style="color:#a7f3d0">http_requests_total</div>
    <div class="mt-3" style="color:#93a6bd; font-family:Outfit,sans-serif; font-size:0.85rem">Base units · counters often end in _total</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Consistency</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">Normalize label names across services</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Share naming guides</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Prefer shared instrumentation libraries</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Less drift · easier cross-service dashboards</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

واحد را در نام متریک بگذارید: ⁨http_request_duration_seconds⁩ و ⁨response_size_bytes⁩. واحدهای پایه مثل ثانیه و بایت را ترجیح دهید تا تبدیل‌های پنهان سردرگم نکنند. در سبک ⁨Prometheus⁩، شمارنده‌ها معمولاً به ⁨_total⁩ ختم می‌شوند—مثل ⁨http_requests_total⁩.

نام برچسب‌ها را بین سرویس‌ها یکسان کنید و از راهنمای نام‌گذاری و کتابخانه‌های مشترک ابزارگذاری استفاده کنید. این کار رانش نام‌ها را کم می‌کند و ساخت داشبوردهای چندسرویسی را ساده‌تر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Dashboards</div>

# Dashboards for Service Health

<div class="sc-lead">Start with caller experience · then resource signals that explain the pain</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="800" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="65" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">1 · Request rate · Error rate · Latency percentiles</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="460" :y1="95" :x2="460" :y2="120" color="#3a4d68" :width="2" />
    <rect x="120" y="130" width="680" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="162" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">2 · CPU · Memory · Connection-pool use</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="180" y="205" width="560" height="35" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="228" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Symptoms first · likely resource causes next</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داشبورد سرویس معمولاً با نرخ درخواست، نرخ خطا، و صدک‌های تأخیر شروع می‌شود—یعنی تجربه‌ی فراخواننده. بعد سیگنال‌های منبع مثل پردازنده، حافظه، و استفاده از استخر اتصال می‌آیند تا علت محتمل را نشان دهند.

این ترتیب عمدی است: اول ببینید کاربر درد می‌کشد یا نه؛ بعد بروید سراغ اینکه کدام منبع ممکن است توضیح‌دهنده باشد. داشبوردی که فقط با پردازنده شروع می‌شود، ممکن است علائم واقعی را دیر نشان دهد.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Alerting</div>

# Alert on User Symptoms

<div class="sc-lead">Page on rising errors or high p99 · high CPU alone may not deserve a page</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.95rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Page-worthy</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Error rate rising</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">p99 latency high</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Users are feeling pain</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1rem; border-color:rgba(251,146,60,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fdba74">Maybe warn only</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">CPU high</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">Users still unaffected</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fdba74">Investigate · do not always page</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ترجیح بدهید روی علائم قابل‌مشاهده‌ی کاربر هشدار بدهید: افزایش نرخ خطا یا ⁨p99⁩ بالا. پردازنده‌ی بالا به‌تنهایی اگر کاربر آسیب ندیده، لزوماً ارزش بیدار کردن شبانه ندارد—شاید فقط یک هشدار روزانه یا تیکت باشد.

هدف ⁨paging⁩ این است که وقتی کاربر درد می‌کشد وارد عمل شوید، نه برای هر انحراف داخلی. این کار هم خستگی هشدار را کم می‌کند هم تمرکز تیم را روی تأثیر واقعی نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Reliability Targets</div>

# Service Level Objectives

<div class="sc-lead">99.9% of checkout requests succeed over 30 days — metrics show distance to the goal</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="80" y="40" width="360" height="160" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="260" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">SLO</text>
    <text x="260" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">99.9% success</text>
    <text x="260" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">checkout · 30 days</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="40" width="360" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="660" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Metrics track</text>
    <text x="660" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Error budget burn</text>
    <text x="660" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">distance to the objective</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨SLO⁩ هدف قابل‌اندازه‌گیری روبه‌کاربر است. مثال درس: نود و نه ممیز نه درصد درخواست‌های ⁨checkout⁩ در سی روز باید موفق شوند. متریک‌ها نشان می‌دهند چقدر به این هدف نزدیکید یا چقدر از بودجه‌ی خطا سوزانده‌اید.

هشدار بدون ⁨SLO⁩ فقط یک آستانه است؛ با ⁨SLO⁩، هشدار در چارچوب تعهد قابلیت‌اطمینان معنا پیدا می‌کند. متریک همان پلی است که از اندازه‌گیری خام به هدف محصولی وصل می‌شود.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">End-to-End</div>

# Putting Instrumentation Together

<div class="sc-lead">Code → collector → TSDB → dashboards &amp; alerts · auto + manual · bounded labels</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="55" width="150" height="85" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="95" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">App code</text>
    <text x="95" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">auto + manual</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="185" :y1="97" :x2="220" :y2="97" color="#3a4d68" :width="2" flow />
    <rect x="230" y="55" width="160" height="85" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="310" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Pull / Push</text>
    <text x="310" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">collector</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="405" :y1="97" :x2="440" :y2="97" color="#3a4d68" :width="2" flow />
    <rect x="450" y="55" width="160" height="85" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="530" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">TSDB</text>
    <text x="530" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">store · roll up</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="625" :y1="97" :x2="660" :y2="97" color="#3a4d68" :width="2" flow />
    <rect x="670" y="55" width="220" height="85" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="780" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Dashboards</text>
    <text x="780" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ symptom alerts</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="175" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="207" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Bounded labels keep the pipeline useful at scale</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان کامل این است: کد اپلیکیشن—با ابزارگذاری خودکار و دستی—اندازه‌گیری می‌کند؛ ⁨pull⁩ یا ⁨push⁩ داده را به ⁨collector⁩ می‌رساند؛ پایگاه سری زمانی ذخیره و در صورت نیاز ⁨rollup⁩ می‌کند؛ داشبورد و هشدارهای مبتنی بر علامت، خروجی عملیاتی می‌سازند.

انتخاب‌های پیاده‌سازی مستقیماً به نتیجه‌ی عملیاتی وصل‌اند: برچسب محدود، واحد یکسان، و هشدار روی علائم کاربر، سیستم را مفید نگه می‌دارند. اگر ⁨cardinality⁩ منفجر شود یا فقط پردازنده را صفحه کنید، همان پایپ‌لاین گران و کم‌اثر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Useful Metrics, Reliable Decisions

<div class="sc-lead">Measure request behavior · resource constraints · and business outcomes</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="170" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Counter · Gauge</text>
    <text x="105" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Histogram</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="210" y="30" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="295" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Percentiles</text>
    <text x="295" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">not averages alone</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="400" y="30" width="170" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="485" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">RED · USE</text>
    <text x="485" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ business metrics</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="590" y="30" width="140" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="660" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Bounded</text>
    <text x="660" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">labels</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="750" y="30" width="140" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="820" y="60" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Symptom</text>
    <text x="820" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">alerts</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="140" width="760" height="85" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Time series in · decisions out</text>
    <text x="460" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Instrument carefully · collect · store · alert on what users feel</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی مبدأ: متریک‌ها سری زمانی‌اند؛ شمارنده، ⁨gauge⁩، و ⁨histogram⁩ معنای جدا دارند؛ صدک‌ها دم تأخیر را نشان می‌دهند؛ ⁨RED⁩ و ⁨USE⁩ و متریک کسب‌وکار می‌گویند چه چیزی را اندازه بگیرید؛ ابزارگذاری داده می‌سازد؛ ⁨pull/push⁩ جمع می‌کند؛ پایگاه سری زمانی نگه می‌دارد؛ و برچسب محدود، واحد یکسان، و هشدار مبتنی بر علامت، سیستم را مفید نگه می‌دارند.

جمله‌ی به‌یادماندنی جلسه: رفتار درخواست، محدودیت منبع، و نتیجه‌ی کسب‌وکار را اندازه بگیرید—نه فقط یک عدد میانگین روی داشبورد. ممنون که همراه بودید.

</div>
-->
