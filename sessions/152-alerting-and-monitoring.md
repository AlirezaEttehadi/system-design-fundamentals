---
theme: default
title: Alerting & Monitoring
info: |
  Alerting & Monitoring: Notify people when the system needs them — System
  Design Fundamentals, Session 152. A Persian-narrated educational video covering
  the two failure extremes, monitoring vs alerting, four qualities of a good
  alert, symptoms vs causes, threshold alerts and sustained conditions,
  threshold selection, counts vs rates, rate-of-change/anomaly/absence alerts,
  SLIs/SLOs/error budgets, burn-rate policies, severity levels, routing and
  escalation, grouping/deduplication/inhibition/silences, useful alert messages,
  alert fatigue and review, dead man's switches, black-box monitoring, and the
  end-to-end Prometheus/Alertmanager pipeline. All slide text is English;
  speaker notes are Persian.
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
  ogTitle: Alerting & Monitoring
  ogDescription: Notify people promptly when important problems occur — and stay quiet otherwise
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 152</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Alerting &amp;<br>Monitoring<br><span style="color:#f4c14a">Notify When Needed</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Notify people when the system needs them
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="160" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="100" y="75" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Too few</text>
    <text x="100" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Payment down</text>
    <text x="100" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Sat night · silent</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="280" y="40" width="160" height="90" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="360" y="75" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Too many</text>
    <text x="360" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">40 nightly pages</text>
    <text x="360" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">CPU · disk noise</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="120" y="170" width="220" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">On-call engineer</text>
    <text x="230" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Loud when it matters</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="180" :y1="130" :x2="210" :y2="165" color="#3a4d68" :width="2" />
    <ScArrow :x1="280" :y1="130" :x2="250" :y2="165" color="#3a4d68" :width="2" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام. خوش اومدید به جلسه‌ی صد و پنجاه و دوم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Alerting & Monitoring⁩. یعنی کی باید آدم رو خبر کنیم، و کی سیستم سالمه و باید ساکت بمونیم.

دو تا حالت خراب داریم. یکی اینکه خیلی کم هشدار بدیم. پرداخت شنبه‌شب می‌میره و دوشنبه از شکایت مشتری می‌فهمید. یکی اینکه خیلی زیاد هشدار بدیم. هر شب چهل تا هشدار پر از نویز، درباره‌ی جهش پردازنده یا دیسکی که هفتاد درصد پر شده. اون‌قدر زیاد که صفحه‌ی واقعی گم می‌شه. هدف وسطه. برای مشکل مهم سریع، بقیه‌ی وقت آروم. تو حدود چهارده دقیقه آستانه، ⁨SLO⁩، ⁨burn rate⁩، مسیریابی، و خودِ نظارت روی هشدار رو با هم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Definitions</div>

# Monitoring vs. Alerting

<div class="sc-lead">Monitoring collects visibility · Alerting decides when a human must act</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="30" width="150" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="95" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Metrics</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="190" y="30" width="150" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="265" y="63" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Logs</text>
  </g>
  <g class="sc-in" style="--d:.11s">
    <rect x="360" y="30" width="150" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="435" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Health checks</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="530" y="30" width="150" height="55" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="605" y="63" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Dashboards</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="340" :y1="95" :x2="340" :y2="125" color="#f4c14a" :width="2.2" />
    <rect x="200" y="135" width="280" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="340" y="168" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Alert rules</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="250" :y1="200" :x2="160" :y2="230" color="#34d399" :width="2" />
    <ScArrow :x1="430" :y1="200" :x2="520" :y2="230" color="#93a6bd" :width="2" />
    <rect x="40" y="230" width="180" height="35" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="130" y="253" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Notify a human</text>
    <rect x="460" y="230" width="180" height="35" rx="10" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="550" y="253" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Stay quiet</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Monitoring⁩ یعنی مدام متریک، لاگ، ⁨health check⁩ و داشبورد رو جمع کنید و نشون بدید. یه دید پیوسته از سیستم. ⁨Alerting⁩ روی همون داده قانون می‌ذاره. اگه واقعاً باید یه آدم وارد بشه، خبرش می‌کنه. وگرنه ساکت می‌مونه.

داشبورد تنها کافی نیست. ساعت سه صبح اگه کسی نگاه نکنه، اون نمودار قشنگ هیچ کمکی نمی‌کنه. نظارت برای دیدنه. هشدار برای بیدار کردنه. اسلاید بعد می‌گیم یه هشدار خوب باید چه کیفیتی داشته باشه.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Good Alerts</div>

# The Four Qualities of a Good Alert

<div class="sc-lead">Earn attention · action · impact · urgency · clarity</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Actionable</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Recipient can do something now</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">User-impacting</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Real or imminent user pain — not just an odd number</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Urgency-matched</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">Overnight pages must not wait until morning</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fdba74">Clear</div>
    <div class="sc-card-sub mt-2" style="font-size:0.92rem">What is broken · severity · where to start</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار تا کیفیت هست که باعث می‌شه به سیستم هشدار اعتماد کنید. ⁨Actionable⁩ یعنی کسی که پیام رو می‌گیره همین الان یه کاری از دستش برمیاد. اگه فقط «جالبه» باشه، ارزش ⁨page⁩ کردن نداره. ⁨User-impacting⁩ یعنی کاربر واقعاً داره درد می‌کشه، یا داره به اون درد نزدیک می‌شه. نه اینکه فقط یه عدد عجیب دیده باشیم.

تحویل هم باید با فوریت جور باشه. صفحه‌ی شبانه نباید تا صبح تو صف ایمیل بمونه. و خود پیام باید واضح باشه. چی شکسته، شدت چقدره، از کجا شروع کنیم. وقتی این چهارتا سر جاش باشه، مهندس به هشدار اعتماد می‌کنه. وگرنه یاد می‌گیره دکمه‌ی بی‌صدا رو بزنه.

</div>
-->

---
layout: default
class: sc
section: Signals
---

<div class="sc-kicker">Signal Choice</div>

# Symptoms vs. Causes

<div class="sc-lead">Page on user-facing pain · keep causes for dashboards and predictive tickets</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="25" width="400" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="230" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Symptoms · page</text>
    <text x="230" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Requests fail</text>
    <text x="230" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Pages are slow</text>
    <text x="230" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Orders not processed</text>
    <text x="230" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">User feels it</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="490" y="25" width="400" height="200" rx="16" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="2" />
    <text x="690" y="60" text-anchor="middle" fill="#fdba74" style="font-size:15px" font-weight="800">Causes · warn / dash</text>
    <text x="690" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">High CPU</text>
    <text x="690" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Disk filling</text>
    <text x="690" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Replica lag</text>
    <text x="690" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">May or may not hurt users</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Symptom⁩ یعنی همون چیزی که کاربر می‌بینه. درخواست خطا می‌ده، صفحه کنده، سفارش پردازش نمی‌شه. ⁨Cause⁩ یه شرط زیرساختیه که ممکنه پشتش باشه. پردازنده‌ی بالا، دیسک، ⁨replica lag⁩. بهتره روی علامت‌هایی ⁨page⁩ کنید که کاربر رو تحت تأثیر می‌ذارن. چون پردازنده می‌تونه بالا باشه و کاربر هیچی نبینه. و همه‌ی علت‌های شکست رو هم از قبل نمی‌تونید حدس بزنید.

سیگنال‌های علت رو دور نریزید. برای داشبورد و تیکت کم‌فوریت به درد می‌خورن. مثلاً پیش‌بینی کنید دیسک تا دو روز دیگه پر می‌شه. صفحه‌ی شبانه رو برای درد کاربر نگه دارید، نه برای هر انحراف داخلی.

</div>
-->

---
layout: default
class: sc
section: Thresholds
---

<div class="sc-kicker">Threshold Alerts</div>

# Threshold Alerts and Sustained Conditions

<div class="sc-lead">Fixed threshold · add <span class="sc-mono">for</span> duration to ignore brief spikes · detection delays by at least that window</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="40" x2="60" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="200" x2="880" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="90" x2="880" y2="90" stroke="#fb7185" stroke-width="1.5" stroke-dasharray="6 4" />
    <text x="895" y="94" fill="#fecaca" style="font-size:11px" font-weight="700">5%</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <polyline points="70,170 150,165 220,160 280,55 340,155 420,150 500,145 580,40 660,35 740,30 820,28"
      fill="none" stroke="#7dd3fc" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="255" y="210" width="100" height="28" rx="8" fill="rgba(147,166,189,0.15)" stroke="#93a6bd" />
    <text x="305" y="229" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">spike · ignore</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="560" y="210" width="220" height="28" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="670" y="229" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">&gt; 0.05 for 5m · fire</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ساده‌ترین شکلش آستانه‌ی ثابته. مثلاً نرخ خطای ⁨checkout⁩ بالای پنج درصد. ولی یه دقیقه‌ی بد، یا یه ⁨scrape⁩ خراب، می‌تونه الکی آتیش روشن کنه. برای همین یه شرط پایدار اضافه می‌کنید. بالای پنج درصد، به‌مدت پنج دقیقه. جهش کوتاه نادیده گرفته می‌شه. وقتی خط قرمز موند، ⁨alert⁩ می‌ره تو حالت ⁨firing⁩.

یه ⁨trade-off⁩ این وسط هست. ⁨duration⁩ نویز رو کم می‌کنه، ولی تشخیص رو حداقل همون پنج دقیقه عقب می‌ندازه. برای مسیرهای حیاتی، گاهی مدت کوتاه‌تر با آستانه‌ی بالاتر انتخاب می‌شه تا شکست شدید زودتر دیده بشه. اسلاید بعد همین رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Thresholds
---

<div class="sc-kicker">Critical Paths</div>

# Critical-Path Thresholds

<div class="sc-lead">Trade early detection against false positives according to severity</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem 1.05rem">
    <div class="sc-chip" style="font-size:0.72rem; border-color:rgba(125,211,252,0.45); color:#bae6fd; background:rgba(125,211,252,0.1)">Normal path</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem; color:#bae6fd">Longer duration</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.9rem; color:#99f6e4">&gt; 5% for 5m</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Fewer false positives · slower to notice mild pain</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem 1.05rem; border-color:rgba(251,113,133,0.45)">
    <div class="sc-chip bad" style="font-size:0.72rem">Critical path</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem; color:#fecaca">Shorter · higher bar</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.9rem; color:#fecaca">&gt; 20% for 1m</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Catch severe failure quickly · still ignore tiny blips</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

برای مسیر عادی، مدت طولانی‌تر نویز رو فیلتر می‌کنه. برای مسیر حیاتی، مثل پرداخت، تیم‌ها اغلب مدت کوتاه‌تر با آستانه‌ی بالاتر می‌ذارن. شکست شدید زود دیده می‌شه، ولی جهش‌های خیلی کوتاه هنوز نادیده می‌مونن.

این یه قانون جهانی نیست. ⁨trade-off⁩ تشخیص زودهنگام در برابر مثبت کاذبه، و به شدت سرویس بستگی داره. عددهای روی اسلاید نمونه‌ی مفهومی‌ان، که منطق رو ببینید. قرار نیست همه‌جا همون درصدها رو کپی کنید. بعد می‌رسیم به اینکه اصلاً آستانه رو از کجا انتخاب کنیم.

</div>
-->

---
layout: default
class: sc
section: Thresholds
---

<div class="sc-kicker">Baselines</div>

# Choosing Thresholds from History

<div class="sc-lead">Chapter example: normal ~0.5% · rarely &gt;1% · alert at 5% — not a universal default</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="80" y1="40" x2="80" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="80" y1="200" x2="860" y2="200" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="120" y="160" width="70" height="40" fill="rgba(94,234,212,0.45)" />
    <rect x="200" y="145" width="70" height="55" fill="rgba(94,234,212,0.55)" />
    <rect x="280" y="155" width="70" height="45" fill="rgba(94,234,212,0.4)" />
    <rect x="360" y="170" width="70" height="30" fill="rgba(125,211,252,0.4)" />
    <rect x="440" y="180" width="70" height="20" fill="rgba(125,211,252,0.3)" />
    <rect x="520" y="185" width="50" height="15" fill="rgba(251,146,60,0.35)" />
    <text x="280" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">error rate distribution</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="600" y1="50" x2="600" y2="200" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
    <text x="610" y="70" fill="#fde68a" style="font-size:13px" font-weight="800">alert @ 5%</text>
    <text x="150" y="50" fill="#99f6e4" style="font-size:12px" font-weight="700">normal ~0.5%</text>
    <text x="400" y="50" fill="#fdba74" style="font-size:12px" font-weight="700">rarely &gt;1%</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آستانه رو از تاریخچه شروع کنید، نه از حس درونی. تو مثال این فصل، خطای عادی حدود نیم درصده. خیلی کم پیش میاد از یک درصد بالاتر بره. پس آستانه‌ی پنج درصد یه فاصله‌ی ایمنی می‌ده، بدون اینکه هر نوسان کوچیک رو ⁨page⁩ کنه.

این عددها قانون جهانی نیستن. فقط نمونه‌ی درسن. یه سرویس دیگه ممکنه پایه‌ی متفاوتی داشته باشه. کار درست اینه: توزیع تاریخی رو ببینید، آستانه رو جایی بذارید که واقعاً غیرعادی و قابل اقدام باشه، بعد با ⁨duration⁩ نویز رو مهار کنید. حالا می‌ریم سراغ دام شمارش در برابر نرخ.

</div>
-->

---
layout: default
class: sc
section: Thresholds
---

<div class="sc-kicker">Traffic Awareness</div>

# Counts, Rates, and Minimum Traffic

<div class="sc-lead">Counts mislead across peak vs 4 a.m. · rates adapt · require a minimum request volume</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Fixed count</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.85rem">&gt;100 errors/min</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Peak: maybe normal</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">4 a.m.: catastrophic</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Low-traffic rate</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.85rem">2 / 3 = 67%</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Looks catastrophic</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Sample too small</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.18s; padding:0.85rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Rate + gate</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Use a rate that adapts</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Require min request volume</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">before the alert can fire</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

آستانه‌ی شمارشی، مثل بیش از صد خطا در دقیقه، تو اوج ترافیک ممکنه عادی باشه. ولی ساعت چهار صبح فاجعه‌ست. نرخ با تغییر ترافیک بهتر جور می‌شه. اما نرخ تو ترافیک پایین ناپایداره. دو شکست از سه درخواست می‌شه شصت و هفت درصد. ظاهرش ترسناکه، در حالی که نمونه خیلی کوچیکه.

راه‌حل درس اینه: قبل از اینکه هشدار اجازه‌ی شلیک داشته باشه، حداقل حجم درخواست رو شرط کنید. این‌طوری هم از دام شمارش ثابت تو اوج و شب دور می‌شید، هم از نرخ‌های بی‌معنی تو ترافیک خیلی کم.

</div>
-->

---
layout: default
class: sc
section: Alert Types
---

<div class="sc-kicker">Beyond Fixed Thresholds</div>

# Rate-of-Change, Anomaly, and Absence Alerts

<div class="sc-lead">Catch fast change · pattern breaks · and silence that must not look healthy</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.8rem 0.85rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Rate-of-change</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#fde68a">Disk filling fast</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Fires before a fixed full threshold</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.8rem 0.85rem">
    <div class="sc-chip" style="font-size:0.68rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe; background:rgba(165,180,252,0.12)">Anomaly</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#c7d2fe">Traffic ~50% low</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">5.8k/min now vs ~12k same-hour baseline</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem; color:#93a6bd">Noisy · harder to explain</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.8rem 0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Absence</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#99f6e4">Billing success missing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">No nightly success by 2 a.m.</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem; color:#93a6bd">Silence ≠ health</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه نوع مکمل برای آستانه‌ی ثابت. ⁨Rate-of-change⁩ وقتی مقدار تند عوض می‌شه شلیک می‌کنه. مثلاً دیسک با سرعت غیرعادی پر می‌شه، قبل از اینکه به آستانه‌ی پر شدن برسید. ⁨Anomaly detection⁩ با الگوی تاریخی مقایسه می‌کنه. حدود پنج هزار و هشتصد درخواست در دقیقه الان، در برابر پایه‌ی حدود دوازده هزار تو همون ساعت. یعنی حدود پنجاه درصد زیر انتظار. افت ترافیک رو می‌گیره، ولی می‌تونه نویزی باشه و توضیحش سخت باشه.

⁨Absence alert⁩ وقتی داده‌ی مورد انتظار غایبه آتش می‌گیره. جاب شبانه‌ی صورتحساب تا دو صبح موفقیت گزارش نکرده. سکوت نباید سالم به نظر برسه.

</div>
-->

---
layout: default
class: sc
section: SLO
---

<div class="sc-kicker">Reliability Language</div>

# SLIs, SLOs, and Error Budgets

<div class="sc-lead">99.9% checkout success / 30 days · 0.1% budget ≈ 43 minutes full downtime</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="270" height="180" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="165" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">SLI</text>
    <text x="165" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">User experience measure</text>
    <text x="165" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">% successful checkouts</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="325" y="35" width="270" height="180" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">SLO</text>
    <text x="460" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Target over a window</text>
    <text x="460" y="155" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">99.9% / 30 days</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <rect x="620" y="35" width="270" height="180" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="755" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Error budget</text>
    <text x="755" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Allowed failure share</text>
    <text x="755" y="150" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">0.1%</text>
    <text x="755" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ 43 min downtime / 30d</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨SLI⁩ اندازه‌ی تجربه‌ی کاربره. مثل درصد ⁨checkout⁩ موفق. ⁨SLO⁩ هدف روی یه پنجره‌ست. نود و نه ممیز نه درصد تو سی روز. ⁨Error budget⁩ سهم مجاز شکسته. یک‌دهم درصد. تو مثال فصل تقریباً چهل و سه دقیقه قطعی کامل تو سی روز.

شیفت ذهنی اینه: هشدار فقط این نیست که «نرخ الان بالاست؟». سؤال اینه که «بودجه انقدر تند می‌سوزه که ⁨SLO⁩ در خطره؟». اسلاید بعد همین رو با ⁨burn rate⁩ باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: SLO
---

<div class="sc-kicker">Budget Pace</div>

# Burn Rate: Understanding Budget Consumption

<div class="sc-lead">Burn rate 1 = exhaust the 30-day budget exactly on schedule · 10 = ten times too fast</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="80" y="40" width="340" height="175" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="250" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Burn rate 1</text>
    <text x="250" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Uses full budget by day 30</text>
    <rect x="130" y="150" width="240" height="28" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <text x="250" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">on-pace consumption</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="340" height="175" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="670" y="85" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Burn rate 10</text>
    <text x="670" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Fails 10× faster than allowed</text>
    <rect x="550" y="150" width="240" height="28" rx="8" fill="rgba(251,113,133,0.3)" stroke="#fb7185" />
    <text x="670" y="170" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">budget gone in ~3 days</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Burn rate⁩ یک یعنی بودجه تا پایان پنجره‌ی سی‌روزه تموم بشه. ده یعنی ده برابر سریع‌تر از مجاز دارید شکست می‌خورید و بودجه زودتر می‌سوزه.

با این زبون، به‌جای آستانه‌ی لحظه‌ای، سرعت خطر برای ⁨SLO⁩ رو می‌بینید. خطای کوتاه نرخ رو بالا می‌بره، ولی بودجه رو تهدید نمی‌کنه. سوختن آهسته‌ی پایدار می‌تونه بی‌سروصدا ⁨SLO⁩ رو از بین ببره. اسلاید بعد سیاست چندپنجره‌ای فصل رو میاره.

</div>
-->

---
layout: default
class: sc
section: SLO
---

<div class="sc-kicker">Multi-Window Policy</div>

# Burn-Rate Alert Policies

<div class="sc-lead">Short window confirms the long window · avoids paging on a problem that already stopped</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th>Burn</th>
      <th>Threshold</th>
      <th>Long</th>
      <th>Short</th>
      <th>Budget used</th>
      <th>Response</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fecaca">Fast</td>
      <td class="sc-mono">&gt;14.4</td>
      <td>1 hour</td>
      <td>5 min</td>
      <td>2% in 1h</td>
      <td style="color:#fecaca">Page</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fdba74">Medium</td>
      <td class="sc-mono">&gt;6</td>
      <td>6 hours</td>
      <td>30 min</td>
      <td>5% in 6h</td>
      <td style="color:#fecaca">Page</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#fde68a">Slow</td>
      <td class="sc-mono">&gt;1</td>
      <td>3 days</td>
      <td>6 hours</td>
      <td>10% in 3d</td>
      <td style="color:#bae6fd">Ticket</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

سه تا سیاست نمونه‌ی فصل. سوختن سریع، بالای چهارده ممیز چهار، پنجره‌ی یک ساعت و پنج دقیقه، حدود دو درصد بودجه تو یک ساعت. این می‌شه ⁨page⁩. متوسط، بالای شش، شش ساعت و سی دقیقه، پنج درصد تو شش ساعت. باز ⁨page⁩. آهسته، بالای یک، سه روز و شش ساعت، ده درصد تو سه روز. این می‌شه ⁨ticket⁩.

پنجره‌ی کوتاه کنار بلند تأیید می‌کنه مشکل هنوز فعاله. وگرنه ممکنه برای حادثه‌ای که تموم شده هنوز صفحه بزنید. این جدول سیاست مصور درسه، نه پیکربندی اجباری همه‌ی تیم‌ها.

</div>
-->

---
layout: default
class: sc
section: Severity
---

<div class="sc-kicker">Response Urgency</div>

# Severity Levels

<div class="sc-lead">Match delivery to urgency · lowers fatigue · clarifies expectations</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="260" height="195" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="170" y="70" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Page</text>
    <text x="170" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">On-call · any hour</text>
    <text x="170" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">User-impacting or</text>
    <text x="170" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">imminent serious risk</text>
    <text x="170" y="200" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Wake someone now</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="330" y="30" width="260" height="195" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Ticket</text>
    <text x="460" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Team queue · work hours</text>
    <text x="460" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cert in 10 days</text>
    <text x="460" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Disk full in 48h · slow burn</text>
    <text x="460" y="200" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Act soon · not at 3 a.m.</text>
  </g>
  <g class="sc-in" style="--d:.19s">
    <rect x="620" y="30" width="260" height="195" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="750" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Informational</text>
    <text x="750" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Record context · no action</text>
    <text x="750" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Deploy finished</text>
    <text x="750" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Scaling · config change</text>
    <text x="750" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Audit trail only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه پله‌ی شدت تو این فصل. ⁨Page⁩ یعنی فوراً ⁨on-call⁩ رو خبر کنید، هر ساعتی که باشه. تأثیر کاربر، یا خطر جدی که داره نزدیک می‌شه. ⁨Ticket⁩ می‌ره تو صف تیم، تو ساعات کاری. گواهی ده روزه، دیسکی که تا چهل و هشت ساعت پر می‌شه، یا سوختن آهسته.

⁨Informational⁩ فقط زمینه رو ثبت می‌کنه. اتمام استقرار، مقیاس‌دهی، تغییر پیکربندی. اگه شدت رو با فوریت جور کنید، خستگی کمتر می‌شه. حالا شدت باید به آدم درست برسه. مسیریابی و تشدید.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Ownership</div>

# Routing and Escalation

<div class="sc-lead">Labels route by team · service · severity · escalate if unacked in ~15 minutes</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="90" width="160" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="100" y="120" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Alert labels</text>
    <text x="100" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">team · service · sev</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="190" :y1="125" :x2="240" :y2="125" color="#f4c14a" :width="2.2" flow />
    <rect x="250" y="90" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="325" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Router</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="410" :y1="100" :x2="470" :y2="50" color="#3a4d68" :width="2" />
    <ScArrow :x1="410" :y1="125" :x2="470" :y2="125" color="#3a4d68" :width="2" />
    <ScArrow :x1="410" :y1="150" :x2="470" :y2="200" color="#3a4d68" :width="2" />
    <rect x="480" y="20" width="200" height="45" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="580" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Payments on-call</text>
    <rect x="480" y="100" width="200" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="580" y="128" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Platform on-call</text>
    <rect x="480" y="180" width="200" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="580" y="208" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Team queue / Slack</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="720" y="90" width="180" height="70" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="810" y="120" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Escalate 15m</text>
    <text x="810" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">secondary · manager</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر رو با برچسب‌هایی مثل ⁨team⁩، ⁨service⁩ و ⁨severity⁩ مشخص کنید. مشکل پرداخت می‌ره پیش ⁨on-call⁩ پرداخت، نه پیش همه‌ی مهندس‌ها. ابزارهای نمونه‌ی فصل برای مسیریابی ⁨Alertmanager⁩، ⁨PagerDuty⁩ و ⁨Opsgenie⁩ هستن. الگو یکیه: مالکیت روشن.

اگه ⁨primary on-call⁩ تو بازه‌ی تنظیم‌شده، مثلاً پانزده دقیقه، تأیید نکرد، برید سراغ ⁨secondary⁩ و اگه لازم شد مدیر. بدون مسیریابی درست، یا هیچ‌کس بیدار نمی‌شه یا همه بیدار می‌شن. هر دو بده.

</div>
-->

---
layout: default
class: sc
section: Noise Control
---

<div class="sc-kicker">Cascades</div>

# Alert Storms: Deduplication, Grouping, and Inhibition

<div class="sc-lead">One DB outage → many dependent pages · condense the cascade</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="90" width="140" height="55" rx="12" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="2" />
    <text x="100" y="123" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">DatabaseDown</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="180" :y1="100" :x2="250" :y2="50" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="180" :y1="118" :x2="250" :y2="118" color="#3a4d68" :width="1.8" />
    <ScArrow :x1="180" :y1="135" :x2="250" :y2="185" color="#3a4d68" :width="1.8" />
    <rect x="260" y="25" width="120" height="40" rx="8" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="320" y="50" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">svc A errors</text>
    <rect x="260" y="95" width="120" height="40" rx="8" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="320" y="120" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">svc B errors</text>
    <rect x="260" y="165" width="120" height="40" rx="8" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="320" y="190" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">… ~50 pages</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="400" :y1="118" :x2="470" :y2="118" color="#f4c14a" :width="2.2" flow />
    <rect x="480" y="70" width="180" height="95" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="570" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alertmanager</text>
    <text x="570" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">dedupe · group</text>
    <text x="570" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">inhibit · silence</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="670" :y1="118" :x2="730" :y2="118" color="#34d399" :width="2" />
    <rect x="740" y="85" width="150" height="65" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="815" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">One root page</text>
    <text x="815" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ context</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قطع پایگاه‌داده می‌تونه حدود پنجاه سرویس وابسته رو همزمان به هشدار خطا بندازه. پنجاه صفحه تو دو دقیقه. ⁨Deduplication⁩ نمونه‌های تکراری همون هشدار رو به یه اعلان فشرده می‌کنه. ⁨Grouping⁩ هشدارهای مرتبط، مثلاً یه خوشه، رو تو یه اعلان جمع می‌کنه.

⁨Inhibition⁩ وقتی هشدار علت ریشه‌ای مثل ⁨DatabaseDown⁩ فعاله، هشدارهای وابسته‌ی نرخ خطا رو ساکت می‌کنه. ⁨Silence⁩ موقتاً تو نگهداری برنامه‌ریزی‌شده هشدارها رو قطع می‌کنه. هدف اینه که طوفان رو به یه سیگنال قابل اقدام تبدیل کنید، نه اینکه ⁨on-call⁩ رو دفن کنید.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Human Interface</div>

# Write Useful Alert Messages

<div class="sc-lead">Vague pages waste the first minutes of response</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Vague</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">“Checkout alert firing.”</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#93a6bd">Responder starts searching</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Actionable</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Checkout error rate is 12% over the last 10 minutes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#99f6e4">service · region · env</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fde68a">value vs threshold · dashboard · runbook</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

از متن مبهم مثل «⁨Checkout alert firing⁩» دور شو. پیام خوب یه خلاصه‌ی کوتاه داره و تأثیر رو اندازه گرفته. مثلاً نرخ خطای ⁨checkout⁩ دوازده درصد تو ده دقیقه‌ی اخیر. به‌همراه سرویس، منطقه، محیط، مقدار فعلی در برابر آستانه، لینک داشبورد مرتبط، و لینک ⁨runbook⁩ با قدم‌های اول.

فرقی که می‌کنه اینه: پاسخ‌دهنده تو دقیقه‌ی اول گیج نمی‌شه که کجا رو باز کنه. پیام هشدار همون رابط انسانی سیستم نظارته. اگه مبهم باشه، حتی بهترین قانون هم دیر اثر می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Fatigue
---

<div class="sc-kicker">Attention Debt</div>

# How Alert Fatigue Develops

<div class="sc-lead">Individually plausible alerts accumulate into a harmful system</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="150" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="95" y="70" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Flapping</text>
  </g>
  <g class="sc-in" style="--d:.07s">
    <rect x="185" y="40" width="150" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="260" y="70" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Cause pages</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="350" y="40" width="150" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="425" y="70" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Duplicates</text>
  </g>
  <g class="sc-in" style="--d:.13s">
    <rect x="515" y="40" width="150" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="590" y="70" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">No action</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="680" y="40" width="200" height="50" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="780" y="70" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Thresholds too low</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="460" :y1="100" :x2="460" :y2="130" color="#f4c14a" :width="2.2" />
    <rect x="280" y="140" width="360" height="45" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="168" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Ignored notifications</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="460" :y1="195" :x2="460" :y2="215" color="#fb7185" :width="2.2" />
    <rect x="300" y="215" width="320" height="30" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="460" y="235" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Real outage page missed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خستگی هشدار یه‌شبه نمیاد. علت‌های رایج این فصل: هشدارهای بال‌زن، صفحه‌هایی که روی علت زده می‌شن، تکراری‌ها، هشدار بدون اقدام، و آستانه‌های خیلی پایین. هرکدوم به‌تنهایی موجه به نظر می‌رسن. با هم اعلان‌ها رو به نویز تبدیل می‌کنن.

نتیجه اینه که اعلان‌ها نادیده گرفته می‌شن. وقتی صفحه‌ی واقعی قطعی می‌رسه، کسی جدی نمی‌گیره. درمان بعد از تشخیص علته. بازبینی منظم، نه فقط اضافه کردن قانون جدید. اسلاید بعد همون حلقه‌ی بازبینی رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Fatigue
---

<div class="sc-kicker">Continuous Improvement</div>

# Review and Improve Alerts

<div class="sc-lead">After each on-call rotation · ask if anyone acted · tune, downgrade, or delete</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Quality scorecard</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">Pages per shift</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Pages without action</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Night pages</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">User-detected before alert</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Review loop</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">Review → tune threshold</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">or change severity</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">or delete the alert</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fde68a">After incidents: did the right alert fire on time?</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

بعد از هر چرخش ⁨on-call⁩ هشدارها رو مرور کنید. برای هر شلیک بپرسید آیا کسی عمل کرد. اگه معمولاً نه، آستانه یا شدت رو عوض کنید، یا حذفش کنید. سیگنال‌های فصل: صفحات در هر شیفت، بدون اقدام، شبانه، و حوادثی که کاربر زودتر فهمیده.

اگه اینا بدتر می‌شن، یا کاربر اول می‌فهمه، باید درستش کنید. بعد از هر حادثه چک کنید هشدار درست، تو زمان درست، شلیک کرده. سیستم هشدار مثل کد محصول نگهداری می‌خواد.

</div>
-->

---
layout: default
class: sc
section: Meta
---

<div class="sc-kicker">Watch the Watcher</div>

# Dead Man’s Switch

<div class="sc-lead">If the metrics server or alert pipeline fails, silence must not look like health</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="70" width="220" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Alert pipeline</text>
    <text x="150" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">always-on watchdog</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="280" :y1="120" :x2="360" :y2="120" color="#f4c14a" :width="2.4" flow label="heartbeat" :ly="-14" labelColor="#fde68a" :labelSize="12" />
    <rect x="370" y="70" width="240" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="490" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">External service</text>
    <text x="490" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">expects the pulse</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="630" :y1="120" :x2="700" :y2="120" color="#fb7185" :width="2.4" />
    <rect x="710" y="70" width="180" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="800" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Missing pulse</text>
    <text x="800" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">external page</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه سرور متریک یا لوله‌ی هشدار بمیره، سکوت ممکنه با سلامتی اشتباه گرفته بشه. این خطرناک‌ترین حالته. ⁨Dead man's switch⁩ یا ⁨watchdog⁩ هشداریه که پیوسته به یه سرویس خارجی فرستاده می‌شه. اگه سرویس خارجی دیگه اون رو نگیره، خودش صفحه می‌زنه. چون ممکنه پایپ‌لاین هشدار شکسته باشه.

نکته‌ی اصلی اینه: ناظر باید بیرون از همون زیرساختی باشه که ممکنه همزمان خراب بشه. بدون این لایه، شکست سیستم نظارت نامرئی می‌مونه. مکملش ⁨black-box⁩ هست. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Meta
---

<div class="sc-kicker">Outside-In</div>

# Black-Box and Synthetic Monitoring

<div class="sc-lead">External checks catch DNS and load-balancer failures internal metrics can miss</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="85" width="160" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="110" y="115" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">External checker</text>
    <text x="110" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">another location</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="205" :y1="120" :x2="270" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="280" y="40" width="140" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="350" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">DNS</text>
    <rect x="280" y="110" width="140" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="350" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Load balancer</text>
    <rect x="280" y="180" width="140" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="350" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Application</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="435" :y1="120" :x2="520" :y2="120" color="#34d399" :width="2.2" />
    <rect x="530" y="70" width="170" height="45" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="615" y="98" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700" class="sc-mono">GET /</text>
    <rect x="530" y="135" width="170" height="45" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="615" y="163" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700" class="sc-mono">POST /checkout</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="740" y="85" width="150" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="815" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">User path</text>
    <text x="815" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">from the outside</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Black-box⁩ یا ⁨synthetic monitoring⁩ از بیرون زیرساخت، درخواست واقعی دوره‌ای می‌فرسته. مثل ⁨GET /⁩ به صفحه‌ی اصلی، یا ⁨POST /checkout⁩ به رابط پرداخت. این مسیر از ⁨DNS⁩ و ⁨load balancer⁩ و خود برنامه رد می‌شه.

متریک داخلی ممکنه سالم به نظر برسه، در حالی که کاربر از بیرون به‌خاطر ⁨DNS⁩ یا بالانسر به سرویس نمی‌رسه. ترکیب ⁨dead man's switch⁩ و چک‌های بیرونی یه لایه می‌سازه که سکوت خطرناک رو می‌شکنه. حالا همه‌ی اینا رو تو یه پایپ‌لاین انتها به انتها جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">End-to-End</div>

# End-to-End Alerting Pipeline

<div class="sc-lead">Metrics → Prometheus rules → Alertmanager → PagerDuty / on-call</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="15" y="85" width="130" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="80" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Metrics</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="155" :y1="115" :x2="195" :y2="115" color="#3a4d68" :width="2" />
    <rect x="205" y="70" width="170" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="290" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Prometheus</text>
    <text x="290" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">for: 5m</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="385" :y1="115" :x2="425" :y2="115" color="#3a4d68" :width="2" />
    <rect x="435" y="70" width="200" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="535" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Alertmanager</text>
    <text x="535" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:10px" class="sc-mono">group_by: [alertname,</text>
    <text x="535" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:10px" class="sc-mono">service]</text>
    <text x="535" y="154" text-anchor="middle" fill="#93a6bd" style="font-size:10px" class="sc-mono">group_wait: 30s</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="645" :y1="115" :x2="690" :y2="115" color="#3a4d68" :width="2" />
    <rect x="700" y="85" width="200" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="800" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">PagerDuty / on-call</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر فصل اینه. متریک‌ها جمع می‌شن. ⁨Prometheus⁩ قانون رو دوره‌ای ارزیابی می‌کنه و با ⁨for: 5m⁩ فقط وقتی شرط پایدار موند می‌ره تو حالت ⁨firing⁩. ⁨Alertmanager⁩ با ⁨group_by: [alertname, service]⁩ و ⁨group_wait: 30s⁩ گروه‌بندی و مسیریابی می‌کنه. بعد ⁨PagerDuty⁩ یا ⁨on-call⁩.

سه لایه رو جدا کنید. ارزیابی قانون، حالت هشدار، رفتار اعلان. قاطی کردنشون تشخیص رو گمراه می‌کنه. حالا خود قانون آستانه رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Rule Example</div>

# Threshold Alert Rule in Practice

<div class="sc-lead">Prometheus evaluates periodically · marks firing only after the sustained condition holds</div>

<div class="sc-card sc-in sc-mono mt-2" style="--d:.06s; padding:1rem 1.2rem; font-size:0.95rem; line-height:1.7">
  <div style="color:#93a6bd"># Conceptual Prometheus rule</div>
  <div><span style="color:#c7d2fe">alert:</span> HighErrorRate</div>
  <div><span style="color:#c7d2fe">expr:</span> <span style="color:#99f6e4">error_ratio &gt; 0.05</span></div>
  <div><span style="color:#c7d2fe">for:</span> <span style="color:#fde68a">5m</span></div>
  <div><span style="color:#c7d2fe">labels:</span></div>
  <div style="padding-left:1.2rem"><span style="color:#c7d2fe">severity:</span> <span style="color:#fecaca">page</span></div>
</div>

<!--
<div dir="rtl" lang="fa">

این قطعه‌ی مفهومی انگلیسی همون ایده‌ی آستانه‌ی پایداره. ⁨HighErrorRate⁩ وقتی ⁨error_ratio⁩ بالای پنجصدم باشه و پنج دقیقه دوام بیاره، با برچسب ⁨severity: page⁩ شلیک می‌شه. ⁨Prometheus⁩ عبارت رو دوره‌ای ارزیابی می‌کنه. تا وقتی ⁨for⁩ پر نشده، فقط تو حالت انتظاره، نه ⁨firing⁩.

یعنی یه جهش یک‌دقیقه‌ای صفحه نمی‌سازه. عمداً. اگه مسیر حیاتی باشه، ممکنه ⁨for⁩ کوتاه‌تر و آستانه بالاتر بذارید، همون‌طور که پیش‌تر گفتیم. قدم بعد: همین برچسب‌ها چطور مسیر اعلان رو تعیین می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Route Example</div>

# Alert Routing in Practice

<div class="sc-lead">Labels are routing keys · configs differ by org — this is a clear fallback pattern</div>

<div class="sc-card sc-in sc-mono mt-1" style="--d:.06s; padding:0.85rem 1.05rem; font-size:0.78rem; line-height:1.55">
  <div style="color:#93a6bd"># Conceptual Alertmanager route</div>
  <div><span style="color:#c7d2fe">route:</span></div>
  <div style="padding-left:1rem"><span style="color:#c7d2fe">receiver:</span> fallback-team</div>
  <div style="padding-left:1rem"><span style="color:#c7d2fe">group_by:</span> <span style="color:#99f6e4">['alertname', 'service']</span></div>
  <div style="padding-left:1rem"><span style="color:#c7d2fe">group_wait:</span> <span style="color:#fde68a">30s</span></div>
  <div style="padding-left:1rem"><span style="color:#c7d2fe">routes:</span></div>
  <div style="padding-left:2rem">- <span style="color:#c7d2fe">matchers:</span> <span style="color:#99f6e4">[team="payments", severity="page"]</span></div>
  <div style="padding-left:3rem"><span style="color:#c7d2fe">receiver:</span> payments-oncall</div>
  <div style="padding-left:2rem">- <span style="color:#c7d2fe">matchers:</span> <span style="color:#99f6e4">[severity="ticket"]</span></div>
  <div style="padding-left:3rem"><span style="color:#c7d2fe">receiver:</span> team-queue</div>
</div>

<!--
<div dir="rtl" lang="fa">

مسیر مفهومی ⁨Alertmanager⁩ رو ببینید. گیرنده‌ی پیش‌فرض، ⁨group_by⁩ و ⁨group_wait⁩، بعد مسیرهای فرعی بر اساس ⁨team⁩ و ⁨severity⁩. پرداختِ ⁨page⁩ می‌ره به ⁨payments-oncall⁩. ⁨ticket⁩ می‌ره به صف تیم. برچسب‌ها کلید مسیریابی‌ان.

یعنی لازم نیست همه‌ی تیم‌ها یه پیکربندی یکسان داشته باشن. الگو مالکیت و شدته. اگه برچسب‌ها ناقص یا ناسازگار باشن، همه‌چیز می‌افته رو ⁨fallback⁩ یا گم می‌شه. پس قرارداد برچسب‌گذاری به اندازه‌ی خود قانون مهمه.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Decision Flow</div>

# Combining Burn Rates, Severity, and Routing

<div class="sc-lead">Budget burn + impact → page or ticket → owning team destination</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="90" width="160" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="110" y="125" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Budget burn</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="200" :y1="120" :x2="250" :y2="120" color="#3a4d68" :width="2" />
    <rect x="260" y="90" width="140" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="330" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">+ impact</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="410" :y1="105" :x2="470" :y2="60" color="#fb7185" :width="2" />
    <ScArrow :x1="410" :y1="135" :x2="470" :y2="180" color="#f4c14a" :width="2" />
    <rect x="480" y="30" width="160" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="560" y="60" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Page</text>
    <rect x="480" y="155" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="560" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Ticket</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="650" :y1="55" :x2="720" :y2="55" color="#3a4d68" :width="2" />
    <ScArrow :x1="650" :y1="180" :x2="720" :y2="180" color="#3a4d68" :width="2" />
    <rect x="730" y="30" width="160" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="810" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Owning on-call</text>
    <rect x="730" y="155" width="160" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="810" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Team queue</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه ایده‌ی فصل رو وصل کنید، بدون سیاست تازه. سوختن بودجه به‌علاوه‌ی تأثیر، شدت رو می‌سازه. ⁨page⁩ یا ⁨ticket⁩. برچسب مالکیت مقصد رو مشخص می‌کنه. سوختن سریع یا متوسط با درد کاربر معمولاً صفحه‌ست. آهسته یا پیش‌بینانه معمولاً تیکته.

این جریان خستگی رو کم می‌کنه. فوریت بر اساس ⁨SLO⁩، شدت درست، آدم درست. اگه فقط نرخ لحظه‌ای رو صفحه کنید، یا بی‌جهت بیدار می‌شید، یا سوختن آهسته رو از دست می‌دید.

</div>
-->

---
layout: default
class: sc
section: Response
---

<div class="sc-kicker">First Minutes</div>

# Alert Message to Runbook Workflow

<div class="sc-lead">A good notification shrinks the time from page to first useful action</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="80" width="130" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="80" y="113" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Notify</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="155" :y1="107" :x2="185" :y2="107" color="#3a4d68" :width="2" />
    <rect x="195" y="80" width="130" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="260" y="113" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Summary</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="335" :y1="107" :x2="365" :y2="107" color="#3a4d68" :width="2" />
    <rect x="375" y="80" width="130" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="440" y="113" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Dashboard</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="515" :y1="107" :x2="545" :y2="107" color="#3a4d68" :width="2" />
    <rect x="555" y="80" width="130" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="620" y="113" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Runbook</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="695" :y1="107" :x2="725" :y2="107" color="#3a4d68" :width="2" />
    <rect x="735" y="70" width="165" height="75" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="817" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Ack / escalate</text>
    <text x="817" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">15m chain</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گردش کار دقیقه‌ی اول اینه. اعلان میاد، خلاصه‌ی روشن وضعیت رو می‌گه، لینک داشبورد زمینه می‌ده، ⁨runbook⁩ قدم‌های اول رو نشون می‌ده، بعد تأیید یا تشدید. اگه هر حلقه گم باشه، پاسخ‌دهنده وقتش رو تو جست‌وجو می‌سوزونه، نه تو مهار.

پیام خوب فقط ادب نوشتاری نیست. زمان تا اقدام مفید رو کم می‌کنه. همون پانزده دقیقه‌ی تشدید وقتی معنا داره که ⁨primary⁩ بدونه از کجا شروع کنه. وگرنه تشدید فقط آدم دوم گیج رو بیدار می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Quiet When Healthy, Loud When It Matters

<div class="sc-lead">Protect users — and the attention of the engineers who protect them</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="280" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="160" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">User-impacting signals</text>
    <text x="160" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sustained thresholds</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="320" y="30" width="280" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Error-budget context</text>
    <text x="460" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">burn-rate policies</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="620" y="30" width="280" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="760" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Clean routing</text>
    <text x="760" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">group · inhibit · silence</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="100" y="130" width="320" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="260" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Prune noise regularly</text>
    <text x="260" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">scorecard after each rotation</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="500" y="130" width="320" height="70" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="660" y="160" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Watch the watcher</text>
    <text x="660" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">dead man's switch · black-box</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨monitoring⁩ دید می‌ده. ⁨alerting⁩ می‌گه انسان کی وارد بشه. هشدار باید قابل اقدام باشه و به تأثیر گره بخوره. آستانه‌ی پایدار، ⁨SLO⁩ و ⁨burn rate⁩. مسیر بر اساس مالکیت و شدت. مهار آبشار با گروه و ⁨inhibit⁩. هرس نویز. و پایش بیرونی خودِ هشدار.

اصلش اینه: وقتی سالمه ساکت، وقتی مهمه بلند. هم کاربر حفظ می‌شه، هم توجه مهندس. اسلاید آخر چک‌لیست تمرین روی یه هشدار واقعیه.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Discussion</div>

# Discussion: Review One Alert

<div class="sc-lead">Apply the chapter’s criteria to a real alert from your own system</div>

<div class="sc-card sc-in mt-2" style="--d:.06s; padding:1rem 1.15rem">
  <div class="sc-list" style="gap:0.55rem">
    <div class="item" style="font-size:1.05rem">Who acts?</div>
    <div class="item" style="font-size:1.05rem">What user impact?</div>
    <div class="item" style="font-size:1.05rem">When should it page?</div>
    <div class="item" style="font-size:1.05rem">What is the first step?</div>
    <div class="item" style="font-size:1.05rem">Can duplicate alerts be suppressed?</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یکی از هشدارهای واقعی خودتون رو بردارید و همین پنج سؤال رو بپرسید. چه کسی عمل می‌کنه؟ تأثیر کاربر چیه؟ کی باید صفحه بزنه؟ قدم اول چیه؟ آیا تکراری‌ها سرکوب‌پذیرن؟ اگه جواب‌ها مبهمه، آستانه، شدت، پیام یا مسیریابی رو درست کنید. یا حذفش کنید.

ممنون که همراه بودید. اگه بعد از این ویدیو فقط یه کار بکنید، یه هشدار پرنویز رو با همین چک‌لیست بازبینی کنید. سیستم هشدار خوب هم کاربر رو حفظ می‌کنه، هم توجه ⁨on-call⁩ رو.

</div>
-->
