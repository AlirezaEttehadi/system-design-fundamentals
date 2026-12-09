---
theme: default
title: Log Aggregation
info: |
  Log Aggregation: Collect, process, and search logs across distributed fleets —
  System Design Fundamentals, Session 149. A Persian-narrated educational video
  covering the microservice debugging nightmare, the five-stage pipeline,
  collection topologies (DaemonSet, sidecar, direct), agent internals and Fluent
  Bit config, buffering and Kafka, parsing/normalization/enrichment/redaction,
  edge vs central processing, full-text vs label-based vs columnar storage,
  high-cardinality pitfalls, query and trace correlation, scale math (>8 TB/day),
  cost controls, pipeline reliability, and security. All slide text is English;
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
  ogTitle: Log Aggregation
  ogDescription: Collect, process, and search logs across distributed fleets
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 149</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Log Aggregation<br><span style="color:#f4c14a">Search Across Fleets</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Collect, process, and search logs across distributed fleets
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="18" y="28" width="52" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <rect x="78" y="28" width="52" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <rect x="138" y="28" width="52" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <rect x="18" y="74" width="52" height="36" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <rect x="78" y="74" width="52" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <rect x="138" y="74" width="52" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="104" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">~200 containers</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="200" :y1="70" :x2="250" :y2="70" color="#f4c14a" :width="2.2" flow />
    <rect x="260" y="40" width="170" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="345" y="76" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Central store</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="345" :y1="110" :x2="345" :y2="150" color="#5eead4" :width="2" />
    <rect x="230" y="160" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="330" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Unified search</text>
    <text x="330" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px">errors · request ID</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="40" y="250" width="380" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="230" y="274" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Scattered files → one query surface</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌ونهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Log Aggregation⁩ است: چطور لاگ‌های صدها یا هزاران کانتینر و سرویس را جمع کنیم، پردازش کنیم، و در یک جا جست‌وجو کنیم.

فرض کنید یک سفارش شکست خورده و درخواست از چند سرویس گذشته، در حالی که کانتینرها مدام عوض می‌شوند. فایل‌های لاگ پراکنده‌اند و ⁨SSH⁩ به هر ماشین دیگر جوابگو نیست. روی اسلاید مسیر را می‌بینید: ناوگان پراکنده به یک مخزن مرکزی می‌ریزد و بعد یک جست‌وجوی واحد دارید. در حدود چهارده دقیقه، پایپ‌لاین پنج‌مرحله‌ای، توپولوژی جمع‌آوری، بافر و ⁨Kafka⁩، ذخیره‌سازی، هزینه‌ها، و امنیت را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Nightmare
---

<div class="sc-kicker">Motivating Crisis</div>

# The Microservice Debugging Nightmare

<div class="sc-lead">20 services · 200 containers · one failed order touching 5 services</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="140" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="100" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Failed order</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="180" :y1="52" :x2="220" :y2="52" color="#3a4d68" :width="2" />
    <rect x="230" y="20" width="100" height="45" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="280" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Gateway</text>
    <ScArrow :x1="340" :y1="42" :x2="375" :y2="42" color="#3a4d68" :width="2" />
    <rect x="385" y="20" width="100" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="435" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Order</text>
    <ScArrow :x1="495" :y1="42" :x2="530" :y2="42" color="#3a4d68" :width="2" />
    <rect x="540" y="20" width="100" height="45" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="590" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Inventory</text>
    <ScArrow :x1="650" :y1="42" :x2="685" :y2="42" color="#3a4d68" :width="2" />
    <rect x="695" y="20" width="100" height="45" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="745" y="48" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Payment</text>
    <ScArrow :x1="805" :y1="42" :x2="835" :y2="42" color="#3a4d68" :width="2" />
    <rect x="845" y="20" width="55" height="45" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="872" y="48" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">Fraud</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="60" y="110" width="800" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">200 containers continuously replaced · log files scattered</text>
    <text x="460" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SSH + per-host grep = hours · often impossible</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="205" width="680" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="237" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Manual inspection cannot keep up with ephemeral fleets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بحران عملیاتی را تصور کنید: حدود بیست سرویس روی دویست کانتینر. یک سفارش شکست می‌خورد و همان درخواست از پنج سرویس عبور کرده—مثلاً ⁨Gateway⁩، سفارش، موجودی، پرداخت، و ⁨Fraud⁩. هم‌زمان کانتینرها مدام جایگزین می‌شوند و فایل لاگ محلی با مرگ کانتینر از بین می‌رود یا روی نود دیگری می‌ماند.

در این محیط، ⁨SSH⁩ به هر ماشین و ⁨grep⁩ دستی دیگر عملی نیست؛ گاهی ساعت‌ها طول می‌کشد و گاهی اصلاً ممکن نیست. مشکل کمبود لاگ نیست؛ مشکل پراکندگی و عمر کوتاه محل ذخیره است. همین انگیزه‌ی تجمیع مرکزی است.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is Log Aggregation?

<div class="sc-lead">Centralize logs from every service, server, and infra piece into one searchable system</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Order svc</text>
    <rect x="30" y="95" width="120" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="90" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Payment svc</text>
    <rect x="30" y="160" width="120" height="50" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="90" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Infra logs</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="160" :y1="120" :x2="250" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="260" y="70" width="200" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="360" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Aggregation</text>
    <text x="360" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">collect · unify</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="470" :y1="120" :x2="560" :y2="120" color="#5eead4" :width="2.2" flow />
    <rect x="570" y="45" width="310" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="725" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">errors · order + payment</text>
    <text x="725" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">last 15 minutes</text>
    <rect x="570" y="135" width="310" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="725" y="165" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">search by request ID</text>
    <text x="725" y="188" text-anchor="middle" fill="#93a6bd" style="font-size:12px">correlate the whole path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Log aggregation⁩ یعنی لاگ همه‌ی سرویس‌ها، سرورها، و اجزای زیرساخت را در یک سیستم مرکزی جمع کنید تا جست‌وجو، همبستگی، و تحلیل یکپارچه ممکن شود. به‌جای ده فایل پراکنده، یک سطح پرس‌وجو دارید.

دو مثال ملموس: خطاهای سرویس سفارش و پرداخت را در پانزده دقیقه‌ی اخیر ببینید؛ یا با یک ⁨request ID⁩ کل مسیر درخواست را دنبال کنید. بدون تجمیع، همین سؤال‌ها یا غیرممکن‌اند یا ساعت‌ها طول می‌کشند. حالا مدل ذهنی پایپ‌لاین را می‌سازیم.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Architecture</div>

# The Five-Stage Log Pipeline

<div class="sc-lead">Collect → Transport / Buffer → Process → Store / Index → Query</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="70" width="150" height="90" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="90" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 · Collect</text>
    <text x="90" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">from sources</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="175" :y1="115" :x2="200" :y2="115" color="#3a4d68" :width="2" />
    <rect x="210" y="70" width="150" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="285" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">2 · Transport</text>
    <text x="285" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">& Buffer</text>
    <text x="285" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">queues · disk</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="370" :y1="115" :x2="395" :y2="115" color="#3a4d68" :width="2" />
    <rect x="405" y="70" width="150" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="480" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">3 · Process</text>
    <text x="480" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">one schema</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="565" :y1="115" :x2="590" :y2="115" color="#3a4d68" :width="2" />
    <rect x="600" y="70" width="140" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="670" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">4 · Store</text>
    <text x="670" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">index</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="750" :y1="115" :x2="775" :y2="115" color="#3a4d68" :width="2" />
    <rect x="785" y="70" width="120" height="90" rx="14" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2" />
    <text x="845" y="110" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">5 · Query</text>
    <text x="845" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">engineers</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="195" width="680" height="45" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="224" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Mental model for the rest of this session</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کل داستان ⁨log aggregation⁩ را می‌توانید در پنج مرحله ببینید. اول جمع‌آوری از منابع؛ دوم حمل و بافر تا پشت‌صحنه کند یا قطع نشود؛ سوم پردازش به یک قالب واحد؛ چهارم ذخیره و ایندکس؛ پنجم پرس‌وجو توسط مهندس‌ها.

این ترتیب مدل ذهنی بقیه‌ی جلسه است. هر اسلاید بعدی یکی از همین مراحل را عمیق‌تر می‌کند: از کجا لاگ می‌آید، ایجنت چطور جمع می‌کند، چرا صف لازم است، پردازش و ذخیره‌سازی چه گزینه‌هایی دارند، و در نهایت چطور در حادثه جست‌وجو می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Sources
---

<div class="sc-kicker">Sources</div>

# Where Logs Originate

<div class="sc-lead">Apps · load balancers · DBs · brokers · OS · cloud — containers log to <code>stdout</code></div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="20" width="140" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="53" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">App services</text>
    <rect x="175" y="20" width="140" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="245" y="53" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">LB / web</text>
    <rect x="330" y="20" width="140" height="55" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="400" y="53" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Databases</text>
    <rect x="485" y="20" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="555" y="53" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Brokers</text>
    <rect x="640" y="20" width="120" height="55" rx="10" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="700" y="53" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">OS / K8s</text>
    <rect x="775" y="20" width="120" height="55" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="835" y="53" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Cloud svc</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="460" :y1="85" :x2="460" :y2="115" color="#3a4d68" :width="2" />
    <rect x="200" y="125" width="520" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="158" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Container practice: write to stdout</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="460" :y1="190" :x2="460" :y2="215" color="#f4c14a" :width="2" />
    <rect x="160" y="220" width="600" height="40" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="246" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700" class="sc-mono">runtime → /var/log/containers/*.log</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ فقط از کد برنامه نمی‌آید: ⁨load balancer⁩، وب‌سرور، دیتابیس، ⁨message broker⁩، سیستم‌عامل، پلتفرم کانتینر، و سرویس‌های ابری مدیریت‌شده هم لاگ تولید می‌کنند. برای جمع‌آوری، همه‌ی این منابع باید به پایپ‌لاین برسند.

در محیط کانتینر، عرف استاندارد این است که برنامه به ⁨stdout⁩ بنویسد. ⁨runtime⁩ آن را می‌گیرد و معمولاً زیر مسیرهایی مثل ⁨/var/log/containers/*.log⁩ روی نود نگه می‌دارد. این قرارداد یک رابط یکنواخت روی هر نود می‌سازد تا ایجنت‌ها بدون دانستن جزئیات هر اپ، لاگ را بخوانند.

</div>
-->

---
layout: default
class: sc
section: Topologies
---

<div class="sc-kicker">Collection</div>

# Collection Topologies

<div class="sc-lead">Node agent · sidecar · direct from app — different control vs. overhead</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.85rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.7rem">Common default</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#a7f3d0">Node agent</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">DaemonSet · one agent per node</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Collects all containers on that node</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#99f6e4">Efficient · app decoupled from backend</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 0.9rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Granular</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#fde68a">Sidecar</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Agent beside each app container</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Per-app control</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fdba74">High overhead · many agents</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 0.9rem">
    <div class="sc-chip bad" style="font-size:0.7rem">Coupled</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#fecaca">Direct from app</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Library ships over the network</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">No agent required</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fecaca">Backend coupling · crash loss risk</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه توپولوژی رایج داریم. ⁨Node agent⁩ به‌صورت ⁨DaemonSet⁩ در ⁨Kubernetes⁩: یک ایجنت روی هر نود، لاگ همه‌ی کانتینرهای همان نود را می‌خواند. معمولاً پیش‌فرض پروداکشن است چون منابع کمتری می‌خورد و اپ را از بک‌اند ذخیره جدا نگه می‌دارد.

⁨Sidecar⁩ کنترل ریزتر per-app می‌دهد، ولی تعداد ایجنت‌ها زیاد و سربار منابع بالاست. ارسال مستقیم از کتابخانه‌ی برنامه ایجنت نمی‌خواهد، اما اپ را به بک‌اند قفل می‌کند و اگر فرایند کرش کند، لاگ‌های بافرشده در حافظه ممکن است از دست بروند. به همین دلیل بیشتر ناوگان‌ها از ایجنت سطح نود شروع می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Agent
---

<div class="sc-kicker">Agent Internals</div>

# What a Collection Agent Does

<div class="sc-lead">Stateful streaming processor — not a dumb file copier</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Offset / checkpoint</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Track read position · survive restarts without dupes or gaps</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Log rotation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Follow renamed files seamlessly</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#c7d2fe">Metadata enrichment</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Pod · node · namespace · service tags</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Multiline assembly</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">30-line Java stack → one coherent event</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ایجنت فقط کپی‌کننده‌ی فایل نیست؛ یک پردازشگر جریانی با حالت است. موقعیت خواندن را با ⁨offset⁩ یا ⁨checkpoint⁩ نگه می‌دارد تا بعد از ری‌استارت، خطوط تکراری یا گم‌شده نداشته باشید. چرخش فایل را دنبال می‌کند وقتی فایل‌ها ⁨rename⁩ می‌شوند.

خطوط خام را با متادیتای محیطی غنی می‌کند: ⁨pod⁩، نود، ⁨namespace⁩، سرویس. و برای stack traceهای چندخطی جاوا—مثلاً سی خط—خطوط را به یک رویداد منسجم می‌چسباند، نه سی رویداد بی‌ربط. بدون این‌ها، جست‌وجوی بعدی ناقص یا گمراه‌کننده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Config
---

<div class="sc-kicker">Fluent Bit</div>

# Agent Configuration in Practice

<div class="sc-lead">Tail input · DB checkpoint · Kubernetes metadata · multiline regex</div>

```toml
[INPUT]
    Name              tail
    Path              /var/log/containers/*.log
    DB                /var/log/flb_kube.db
    Parser            docker
    Tag               kube.*
    Mem_Buf_Limit     50MB

[FILTER]
    Name              kubernetes
    Match             kube.*
    Merge_Log         On

[FILTER]
    Name              multiline
    Match             kube.*
    multiline.parser  java
```

<!--
<div dir="rtl" lang="fa">

این قطعه‌ی مفهومی ⁨Fluent Bit⁩ همان ایده‌ها را در تنظیمات نشان می‌دهد. ⁨INPUT tail⁩ فایل‌های ⁨/var/log/containers/*.log⁩ را دنبال می‌کند. ⁨DB⁩ موقعیت خواندن را روی دیسک چک‌پوینت می‌کند تا بعد از کرش ایجنت، از همان جا ادامه دهید—بدون تکرار یا پرش بی‌دلیل.

فیلتر ⁨kubernetes⁩ متادیتای ⁨pod⁩ و سرویس را اضافه می‌کند. فیلتر ⁨multiline⁩ با پارسر جاوا stack trace را یک رویداد می‌کند. ⁨Mem_Buf_Limit⁩ هم یادآوری می‌کند بافر محلی محدود است. جزئیات سینتکس نسخه‌به‌نسخه فرق می‌کند؛ اصل این است: ⁨tail⁩، چک‌پوینت، تگ متادیتا، و چندخطی.

</div>
-->

---
layout: default
class: sc
section: Buffer
---

<div class="sc-kicker">Transport</div>

# Transport and Local Buffering

<div class="sc-lead">Backends slow down or go offline — agents buffer in memory and on disk</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="160" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Agent</text>
    <text x="120" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reads logs</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="215" :y1="90" :x2="270" :y2="90" color="#3a4d68" :width="2" />
    <rect x="280" y="40" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="390" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Local buffer</text>
    <text x="390" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">memory + disk</text>
    <text x="390" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:11px">finite capacity</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="515" :y1="90" :x2="575" :y2="90" color="#3a4d68" :width="2" />
    <rect x="585" y="50" width="280" height="80" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="725" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Backend outage</text>
    <text x="725" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">slow · maintenance</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="175" width="640" height="55" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="460" y="210" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="700">When full: drop logs — never block user requests</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بافر محلی حیاتی است چون بک‌اند ذخیره گاهی کُند می‌شود یا در پنجره‌ی نگهداری از دسترس خارج است. ایجنت در حافظه و روی دیسک محلی نگه می‌دارد تا قطعی کوتاه را تحمل کند.

ولی بافر نامحدود نیست. وقتی پر شد، دو راه دارید: یا فشار را به عقب بفرستید و مسیر درخواست کاربر را قفل کنید، یا لاگ را دور بریزید. در عمل، دور ریختن لاگ بهتر از خراب کردن تجربه‌ی کاربر است. لاگ برای دیباگ است؛ نباید خودش سرویس را زمین بزند.

</div>
-->

---
layout: default
class: sc
section: Kafka
---

<div class="sc-kicker">At Scale</div>

# Buffering at Scale with Message Queues

<div class="sc-lead">Kafka absorbs spikes · decouples producers · enables replay · fans out consumers</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="40" width="130" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="85" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Agents × N</text>
    <rect x="20" y="110" width="130" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="85" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Agents …</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="160" :y1="90" :x2="230" :y2="90" color="#f4c14a" :width="2.2" flow />
    <rect x="240" y="50" width="200" height="120" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="340" y="100" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Kafka</text>
    <text x="340" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">hours–days buffer</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="450" :y1="70" :x2="530" :y2="45" color="#5eead4" :width="2" />
    <ScArrow :x1="450" :y1="110" :x2="530" :y2="110" color="#7dd3fc" :width="2" />
    <ScArrow :x1="450" :y1="150" :x2="530" :y2="175" color="#a5b4fc" :width="2" />
    <rect x="540" y="20" width="340" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="710" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Search backend</text>
    <rect x="540" y="85" width="340" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="710" y="113" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Object archive writer</text>
    <rect x="540" y="150" width="340" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="710" y="178" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">SIEM / security monitor</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="180" y="215" width="560" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="241" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Decouple spikes · durable replay · independent consumers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مقیاس بزرگ، صف پیام مثل ⁨Kafka⁩ بین هزاران ایجنت و مصرف‌کننده‌های مرکزی می‌نشیند. پیک ناگهانی حجم را جذب می‌کند، تولیدکننده را از مصرف‌کننده جدا می‌کند، و ساعت‌ها یا روزها بافر بادوام برای ⁨replay⁩ می‌سازد.

یک جریان می‌تواند هم‌زمان به چند مصرف‌کننده‌ی مستقل برود: بک‌اند جست‌وجو، نویسنده‌ی آرشیو شیء، و مانیتورینگ امنیتی یا ⁨SIEM⁩. بدون این لایه، هر کندی در ایندکس یا آرشیو مستقیم به ایجنت‌ها و در نهایت به فشار روی نودها برمی‌گردد.

</div>
-->

---
layout: default
class: sc
section: Parse
---

<div class="sc-kicker">Processing · Part 1</div>

# Log Processing: Parsing and Normalization

<div class="sc-lead">Unstructured text → structured fields · unify <code>lvl</code> / <code>severity</code> → <code>level</code></div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Parsing</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.72rem; line-height:1.45; color:#d5e0ee">
      10.1.2.3 GET /checkout 500 320ms
    </div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Grok / regex → client IP · path · status · latency</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Normalization</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.78rem; line-height:1.5">
      <div>level | severity | lvl → level</div>
      <div>timestamps → ISO 8601 UTC</div>
    </div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fde68a">Keep event time — not ingest time</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.2s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  During outage recovery, ingest time would scramble timelines — preserve generated timestamps
</div>

<!--
<div dir="rtl" lang="fa">

پردازش دو کار اول دارد. ⁨Parsing⁩ متن بی‌ساختار را با الگوهایی مثل ⁨grok⁩ یا ⁨regex⁩ به فیلد می‌شکند—مثلاً از لاگ دسترسی قدیمی، آی‌پی کلاینت، مسیر، وضعیت، و زمان پاسخ را درمی‌آورد.

⁨Normalization⁩ نام‌های ناهمگون را یکی می‌کند: ⁨level⁩، ⁨severity⁩، ⁨lvl⁩ همه می‌شوند ⁨level⁩؛ زمان‌ها به ⁨ISO 8601 UTC⁩. قانون حیاتی: زمان تولید رویداد را نگه دارید، نه زمان دریافت. وقتی بعد از قطعی، حجم انباشته یک‌باره وارد می‌شود، زمان اینجست خط زمانی را خراب می‌کند و ترتیب واقعی حادثه گم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Enrich
---

<div class="sc-kicker">Processing · Part 2</div>

# Log Processing: Enrichment and Redaction

<div class="sc-lead">Add triage context · mask secrets before they hit durable storage</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Enrichment</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Deployment version</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Service owner</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">GeoIP from client IP</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#99f6e4">Faster incident triage</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Filtering & redaction</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Drop health-check noise</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.8rem; color:#fdba74">Bearer eyJ… → Bearer [REDACTED]</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.8rem; color:#fdba74">4111-****-****-1111</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Security boundary before storage</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو زیرمرحله‌ی بعدی: غنی‌سازی و ویرایش. غنی‌سازی نسخه‌ی دیپلوی، صاحب سرویس، و مثلاً ⁨GeoIP⁩ از آی‌پی کلاینت را اضافه می‌کند تا وسط حادثه سریع‌تر بفهمید چه چیزی عوض شده و چه تیمی مسئول است.

فیلتر و ⁨redaction⁩ نویز مثل ⁨health check⁩ را حذف می‌کنند و توکن‌های ⁨Bearer⁩ یا شماره کارت را ماسک می‌کنند. این یک مرز امنیتی قبل از ذخیره‌ی بادوام است—اگر راز وارد ایندکس شود، پاک کردنش از همه نسخه‌ها سخت و پرهزینه است. پس زود ویرایش کنید.

</div>
-->

---
layout: default
class: sc
section: Where
---

<div class="sc-kicker">Where to Process</div>

# Edge Processing vs. Centralized Processing

<div class="sc-lead">Distribute CPU at the edge · or keep agents light and centralize rules</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="400" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Agent-side (edge)</text>
    <text x="230" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Distributed CPU · less network</text>
    <text x="230" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Early secret redaction</text>
    <text x="230" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Heavier agents</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="490" y="25" width="400" height="150" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="690" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Central tier</text>
    <text x="690" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Logstash · Fluentd · Vector</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">OpenTelemetry Collector gateway</text>
    <text x="690" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Central schema rules</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="200" width="680" height="45" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="229" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Hybrid: edge tag + mask · central parse + enrich</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پردازش کجا انجام شود؟ سمت ایجنت، بار سی‌پی‌یو را پخش می‌کند، ترافیک شبکه را کم می‌کند، و ویرایش راز را زود ممکن می‌سازد—ولی ایجنت سنگین‌تر می‌شود. لایه‌ی مرکزی مثل ⁨Logstash⁩، تجمیع‌کننده‌ی ⁨Fluentd⁩، ⁨Vector⁩، یا ⁨gateway⁩ی ⁨OpenTelemetry Collector⁩، ایجنت‌ها را سبک نگه می‌دارد و قوانین پارس و اسکیما را متمرکز می‌کند.

الگوی رایج ترکیبی است: روی نود فقط تگ سبک و ماسک اضطراری؛ پارس سنگین و غنی‌سازی در مرکز. این تعادل، هم امنیت لبه را می‌دهد هم کنترل عملیاتی روی قوانین پیچیده.

</div>
-->

---
layout: default
class: sc
section: FullText
---

<div class="sc-kicker">Storage · Full-Text</div>

# Full-Text Indexing Architecture

<div class="sc-lead">Elasticsearch / OpenSearch — inverted index maps every term to document IDs</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="280" height="160" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="180" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Log documents</text>
    <text x="180" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">doc1 · timeout payment</text>
    <text x="180" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">doc2 · timeout order</text>
    <text x="180" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">doc3 · auth failed</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="340" :y1="120" :x2="400" :y2="120" color="#f4c14a" :width="2.2" />
    <rect x="410" y="40" width="470" height="160" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="645" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Inverted index</text>
    <text x="645" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">timeout → {doc1, doc2}</text>
    <text x="645" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">payment → {doc1}</text>
    <text x="645" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fast arbitrary keyword search</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ذخیره‌ی تمام‌متنی مثل ⁨Elasticsearch⁩ یا ⁨OpenSearch⁩ از ⁨inverted index⁩ استفاده می‌کند: هر کلمه یا فیلد به شناسه‌ی اسناد نگاشت می‌شود. برای جست‌وجوی آزاد کلمه‌کلیدی خیلی سریع است—«timeout» فوری ⁨doc1⁩ و ⁨doc2⁩ را می‌آورد.

هزینه اینجاست: ایندکس‌کردن سنگین روی سی‌پی‌یو اینجست فشار می‌آورد و خود ایندکس فضای زیادی می‌گیرد—اغلب چند برابر متن خام، مخصوصاً با کپی و ⁨replica⁩. وقتی الگوی پرس‌وجو «هر چیزی را جست‌وجو کن» است، این معماری منطقی است؛ وقتی بیشتر فیلتر روی برچسب‌های محدود است، گزینه‌های ارزان‌تری هم هست.

</div>
-->

---
layout: default
class: sc
section: Loki
---

<div class="sc-kicker">Storage · Labels</div>

# Label-Based Indexing Architecture

<div class="sc-lead">Grafana Loki — index a few labels · compress chunks in object storage (S3)</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="260" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="170" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Small label index</text>
    <text x="170" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">service · env · namespace</text>
    <text x="170" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">bounded cardinality</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="320" :y1="90" :x2="390" :y2="90" color="#f4c14a" :width="2.2" />
    <rect x="400" y="30" width="480" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="640" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Compressed chunks → S3</text>
    <text x="640" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Log lines stored cheaply</text>
    <text x="640" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Low ops overhead vs full-text</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="100" y="180" width="720" height="60" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
    <text x="460" y="217" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="700">Trade-off: wide free-text scans across long windows are slower</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Grafana Loki⁩ فقط چند برچسب محدود را ایندکس می‌کند—مثل سرویس، محیط، ⁨namespace⁩—و خود خطوط لاگ را فشرده در تکه‌هایی روی ⁨object storage⁩ مثل ⁨S3⁩ می‌گذارد. ارزان‌تر است و سربار عملیاتی کمتری نسبت به ایندکس تمام‌متنی دارد.

معامله این است: جست‌وجوی آزاد متن روی بازه‌های زمانی وسیع، بدون کمک ایندکس کلمه، کندتر می‌شود چون باید تکه‌ها را اسکن کنید. برای تیم‌هایی که بیشتر با فیلتر برچسب و زمان کار می‌کنند، این تعادل هزینه‌ای جذاب است. ولی برچسب‌ها باید کم‌کاردینالیتی بمانند—اسلاید بعد همین تله را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Cardinality
---

<div class="sc-kicker">Anti-Pattern</div>

# High-Cardinality Pitfall in Label-Based Storage

<div class="sc-lead">Labels must stay low-cardinality — never index <code>request_id</code> or <code>user_id</code> as labels</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.95rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Good labels</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.9rem">service</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.9rem">env</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.9rem">cluster / namespace</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#99f6e4">Bounded streams</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.95rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Dangerous labels</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.9rem">user_id</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.9rem">request_id</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.9rem">any unique per-event key</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fecaca">Stream explosion · memory blowup</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ذخیره‌ی برچسب‌محور، هر ترکیب یکتای برچسب یک جریان می‌سازد. ⁨service⁩ و ⁨env⁩ و ⁨cluster⁩ محدودند و سالم‌اند. اما ⁨user_id⁩ یا ⁨request_id⁩ تقریباً برای هر رویداد مقدار تازه می‌سازند و انفجار جریان و فشار حافظه ایجاد می‌کنند.

قانون ساده: شناسه‌های پرتعداد را داخل بدنه‌ی پیام لاگ بگذارید و موقع نیاز با فیلتر متن جست‌وجو کنید—نه به‌عنوان برچسب ایندکس. این اشتباه یکی از رایج‌ترین علت‌های ناپایداری خوشه‌های ⁨Loki⁩-مانند است.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Storage Choices</div>

# Comparing Storage Approaches

<div class="sc-lead">Match index model to query patterns — managed options remove ops toil, not cost discipline</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th>Approach</th>
      <th>Strength</th>
      <th>Cost / ops</th>
      <th>Watch-out</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#bae6fd">Full-text<br>ES / OpenSearch</td>
      <td>Arbitrary keyword search</td>
      <td>High ingest CPU · heavy indexes</td>
      <td>Storage multiplies with replicas</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#99f6e4">Label-based<br>Loki</td>
      <td>Cheap chunks in object storage</td>
      <td>Low ops overhead</td>
      <td>Slow wide free-text scans · label cardinality</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#c7d2fe">Columnar<br>ClickHouse</td>
      <td>Fast SQL aggregations</td>
      <td>Structured columns · sparse indexes</td>
      <td>Best when fields are structured</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#fde68a">Managed<br>CloudWatch · Datadog · …</td>
      <td>Less operational toil</td>
      <td>Still pay for volume + retention</td>
      <td>Need quotas and retention controls</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول خلاصه را با الگوی پرس‌وجو بخوانید. تمام‌متنی برای جست‌وجوی آزاد قوی است ولی اینجست و ایندکس گران‌اند. برچسب‌محور ارزان و سبک است اگر کاردینالیتی را رعایت کنید. ستونی مثل ⁨ClickHouse⁩ برای تجمیع تحلیلی با ⁨SQL⁩ روی فیلدهای ساخت‌یافته عالی است.

سرویس‌های مدیریت‌شده—⁨CloudWatch⁩، ⁨Google Cloud Logging⁩، ⁨Datadog⁩، ⁨Splunk Cloud⁩، ⁨Elastic Cloud⁩، ⁨Grafana Cloud⁩—زحمت عملیات را کم می‌کنند، ولی هزینه‌ی حجم و نگه‌داری را حذف نمی‌کنند. هنوز باید سهمیه و سیاست نگه‌داری داشته باشید.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Query</div>

# Unified Querying and Incident Triage

<div class="sc-lead">Filter by service · level · host · time · aggregate errors · alert on rare anomalies</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="50" y="25" width="820" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="57" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700" class="sc-mono">service:order OR service:payment · level:error · last 15m</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="50" y="100" width="260" height="120" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="180" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Filters</text>
    <text x="180" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service · level · host</text>
    <text x="180" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">time window</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="100" width="260" height="120" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Correlation</text>
    <text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cross-service</text>
    <text x="460" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trace / request ID</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="610" y="100" width="260" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="740" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Aggregates</text>
    <text x="740" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">error counts over time</text>
    <text x="740" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">log-based alerts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در عمل، وسط حادثه فیلتر می‌کنید: سرویس، سطح، میزبان، بازه‌ی زمانی. با ⁨request ID⁩ یا ⁨trace ID⁩ مسیر چندسرویسی را هم‌تراز می‌کنید. تجمیع خطا در زمان روند را نشان می‌دهد و برای ناهنجاری‌های نادر می‌توان هشدار مبتنی بر لاگ ساخت.

ولی هشدار لاگ را جایگزین هشدار متریک نکنید. متریک‌ها معمولاً مسیر سبک‌تری دارند و وقتی خود پایپ‌لاین لاگ تحت فشار است، هنوز می‌توانند پیج کنند. لاگ برای عمق و داستان است؛ متریک برای «چیزی غلط است» زودتر و مطمئن‌تر.

</div>
-->

---
layout: default
class: sc
section: Correlate
---

<div class="sc-kicker">Three Pillars</div>

# Connecting Logs with Metrics and Traces

<div class="sc-lead">Metric alert → exemplar trace ID → waterfall → filter logs by that exact <code>trace_id</code></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="50" width="180" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="120" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Metric alert</text>
    <text x="120" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">error-rate spike</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="220" :y1="95" :x2="270" :y2="95" color="#f4c14a" :width="2.2" flow />
    <rect x="280" y="50" width="180" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="370" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Exemplar</text>
    <text x="370" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trace_id</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="470" :y1="95" :x2="520" :y2="95" color="#f4c14a" :width="2.2" flow />
    <rect x="530" y="50" width="160" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="610" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Trace</text>
    <text x="610" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">waterfall</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="700" :y1="95" :x2="750" :y2="95" color="#f4c14a" :width="2.2" flow />
    <rect x="760" y="50" width="130" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="825" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Logs</text>
    <text x="825" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">by trace_id</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="180" width="640" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">No more guessing timestamps across five services</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه ستون را این‌طور به هم وصل کنید: هشدار متریک می‌گوید نرخ خطا بالا رفته؛ یک ⁨exemplar⁩ شناسه‌ی ⁨trace⁩ را می‌دهد؛ در آبشار ⁨trace⁩ می‌بینید کجا زمان رفته؛ بعد در سیستم لاگ مرکزی دقیقاً با همان ⁨trace_id⁩ فیلتر می‌کنید.

این همبستگی حدس زدن بازه‌ی زمانی بین پنج سرویس را حذف می‌کند. بدون ⁨trace_id⁩ مشترک، باید ساعت‌ها و لاگ‌های پراکنده را دستی هم‌تراز کنید—دقیقاً همان کابوس ابتدای جلسه. شناسه‌ی مشترک، پل بین «چیزی غلط است» و «چرا غلط است» است.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Sizing Reality</div>

# The Scale of Log Data

<div class="sc-lead">2,000 containers × 100 lines/s × 500 B → 200k lines/s ≈ 100 MB/s → &gt;8 TB/day raw</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="30" y="35" width="200" height="85" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">2,000 × 100/s</text>
    <text x="130" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">200,000 lines/s</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="245" :y1="77" :x2="290" :y2="77" color="#3a4d68" :width="2" />
    <rect x="300" y="35" width="200" height="85" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">× 500 bytes</text>
    <text x="400" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">≈ 100 MB/s</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="515" :y1="77" :x2="560" :y2="77" color="#3a4d68" :width="2" />
    <rect x="570" y="35" width="320" height="85" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="730" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">&gt;8 TB / day raw</text>
    <text x="730" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">before index + replicas</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="155" width="680" height="75" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="190" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Log pipelines become large data systems</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cost controls must be designed up front</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

عدد درس را با هم حساب کنیم: دوهزار کانتینر، هر کدام صد خط در ثانیه، هر خط حدود پانصد بایت. می‌شود دویست‌هزار خط بر ثانیه؛ حدود صد مگابایت بر ثانیه؛ و بیش از هشت ترابایت لاگ خام در روز—قبل از اینکه ایندکس و ⁨replica⁩ حجم را چند برابر کنند.

یعنی پایپ‌لاین لاگ خیلی زود به یک سیستم داده‌ی بزرگ تبدیل می‌شود. اگر کنترل هزینه را از روز اول طراحی نکنید، قبض ذخیره و اینجست شما را غافلگیر می‌کند. اسلایدهای بعدی اهرم‌های کاهش حجم و لایه‌بندی نگه‌داری را می‌بینند.

</div>
-->

---
layout: default
class: sc
section: CostIngest
---

<div class="sc-kicker">Cost · Ingestion</div>

# Cost Control: Ingestion and Filtering

<div class="sc-lead">Do not pay to ship, parse, and index low-value noise</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Drop debug</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Keep DEBUG out of production shipping</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Filter health</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Repetitive probes add volume, little signal</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Sample success</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Sample high-volume OK paths · keep errors</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Pure counting belongs in metrics — not in “log every request then count lines”
</div>

<!--
<div dir="rtl" lang="fa">

اولین اهرم هزینه این است که چه چیزی را اصلاً نفرستید. در پروداکشن ⁨DEBUG⁩ را از مسیر ارسال حذف کنید. ⁨health check⁩های تکراری را فیلتر کنید. مسیرهای موفق پرحجم را نمونه‌برداری کنید و خطاها را کامل نگه دارید.

شمارش خالص نرخ درخواست کار متریک است؛ اگر هر درخواست را لاگ کنید تا بعداً بشمارید، برای اینجست، حمل، و ایندکس نویز پول می‌دهید. فیلتر در منبع ارزان‌ترین کنترل است چون هزینه‌های پایین‌دست را از ریشه قطع می‌کند.

</div>
-->

---
layout: default
class: sc
section: CostTiers
---

<div class="sc-kicker">Cost · Retention</div>

# Cost Control: Tiered Storage Architecture

<div class="sc-lead">Hot fast search briefly · cold object storage longer · then delete unless compliance says keep</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="30" width="760" height="55" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="65" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Hot · fast SSD search · e.g. 7 days</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="460" :y1="95" :x2="460" :y2="115" color="#3a4d68" :width="2" />
    <rect x="140" y="125" width="640" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="157" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Cold · object storage · weeks / months</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="460" :y1="185" :x2="460" :y2="205" color="#3a4d68" :width="2" />
    <rect x="220" y="210" width="480" height="40" rx="10" fill="rgba(93,106,125,0.25)" stroke="#6d829b" />
    <text x="460" y="237" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Deleted / archived · unless compliance requires keep</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لایه‌بندی نگه‌داری هزینه‌ی بلندمدت را می‌شکند. مثلاً هفت روز جست‌وجوی سریع روی دیسک داغ؛ بعد انتقال به ⁨object storage⁩ سرد برای هفته‌ها یا ماه‌ها؛ سپس حذف زمان‌بندی‌شده مگر الزام قانونی بگوید نگه دارید.

نگه‌داری می‌تواند بر اساس نوع لاگ فرق کند: ⁨debug⁩ چند روز، لاگ اپ هفته‌ها، لاگ ممیزی سال‌ها. سخت‌افزار را با سن لاگ جور کنید تا برای داده‌ی قدیمیِ کم‌پرس‌وجو، هزینه‌ی ایندکس داغ نپردازید. دیده‌بانی حجم و سهمیه‌ی per-service هم کمک می‌کند سرویس پرحرف را زود بگیرید.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Resilience</div>

# Pipeline Reliability During Production Outages

<div class="sc-lead">Error storms multiply log volume — the pipeline is busiest when you need it most</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="240" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="160" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Error storm</text>
    <text x="160" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cascading failures</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="295" :y1="90" :x2="350" :y2="90" color="#f4c14a" :width="2.2" />
    <rect x="360" y="40" width="240" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="480" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Queue buffer</text>
    <text x="480" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">absorb the surge</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="615" :y1="90" :x2="670" :y2="90" color="#5eead4" :width="2.2" />
    <rect x="680" y="40" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="780" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Apps stay up</text>
    <text x="780" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">non-blocking I/O</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="175" width="680" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Never block on logging — drop rather than degrade users</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بدترین بار پایپ‌لاین لاگ درست وقتی است که سیستم در حال آتش‌سوزی است: آبشار خطا حجم لاگ را چند برابر می‌کند. صف باید این پیک را جذب کند تا اپلیکیشن قفل نشود.

قانون غیرقابل‌مذاکره: برنامه هرگز روی لاگ بلاک نشود. خروجی ناهمزمان اجباری است؛ اگر بافر پر شد، لاگ را رها کنید تا کاربر آسیب نبیند. مانیتورینگ تأخیر اینجست و ⁨lag⁩ صف در همین لحظه حیاتی است—چون ممکن است لاگ‌ها با تأخیر برسند و تصویر حادثه ناقص به نظر برسد.

</div>
-->

---
layout: default
class: sc
section: Monitor
---

<div class="sc-kicker">Observe the Pipeline</div>

# Monitoring the Log Pipeline Itself

<div class="sc-lead">The observability pipeline must be observable — metrics remain the primary pager</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Received vs dropped</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Per stage · visibility into loss</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Kafka lag</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Consumer falling behind</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Ingestion delay</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Event time vs searchable time</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Parse / redact fails</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Schema drift · rule bugs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fdba74">Storage write fails</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Backend pressure</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.8rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Disk exhaustion</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Local agent buffers fill</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

خود پایپ‌لاین باید قابل‌مشاهده باشد. متریک‌های کلیدی: لاگ دریافتی در برابر رهاشده در هر مرحله، ⁨consumer lag⁩ در ⁨Kafka⁩، تأخیر اینجست، شکست پارس یا ⁨redaction⁩، شکست نوشتن در ذخیره، و پر شدن دیسک بافر محلی.

و یادتان باشد: پیج اصلی باید روی متریک‌های سلامت سرویس بماند. هشدار لاگ به همان پایپ‌لاینی وابسته است که ممکن است خودش آسیب دیده باشد. اگر فقط با لاگ پیج کنید، وقتی تجمیع لاگ می‌شکند، کور می‌شوید.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security & Compliance</div>

# Security, Privacy, and Access Control

<div class="sc-lead">Centralizing logs concentrates sensitive data — defend in depth</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="30" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">RBAC</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="210" y="40" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="290" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">TLS in transit</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="390" y="40" width="160" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="470" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Encrypt at rest</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="570" y="40" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="650" y="82" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Edge redaction</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="750" y="40" width="140" height="70" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="820" y="82" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Retention</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="100" y="150" width="720" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="180" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">User IDs · IPs · leaked credentials — one breach surface</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Align retention with legal / compliance mandates</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مرکزی کردن لاگ، سطح حمله‌ی داده‌ی حساس را هم متمرکز می‌کند: شناسه‌ی کاربر، آی‌پی، و گاهی اعتبارنامه‌ی لو‌رفته همه در یک جا جمع‌اند. دفاع چندلایه لازم است: ⁨RBAC⁩ برای دسترسی، ⁨TLS⁩ در مسیر، رمزنگاری در حالت سکون، ویرایش زودهنگام روی ایجنت لبه، و نگه‌داری هم‌راستا با الزامات حقوقی.

تجمیع بدون کنترل دسترسی و بدون ⁨redaction⁩، یک مخزن غنی برای نفوذ می‌سازد. امنیت لاگ بخشی از طراحی پایپ‌لاین است، نه افزودنی آخر.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Building Resilient Log Infrastructure

<div class="sc-lead">Collect · buffer · normalize · store for your queries · correlate · protect availability and budget</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="80" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Agents</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="150" :y1="75" :x2="175" :y2="75" color="#3a4d68" :width="2" />
    <rect x="185" y="40" width="120" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="245" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Queues</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="315" :y1="75" :x2="340" :y2="75" color="#3a4d68" :width="2" />
    <rect x="350" y="40" width="140" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="420" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Normalize</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="500" :y1="75" :x2="525" :y2="75" color="#3a4d68" :width="2" />
    <rect x="535" y="40" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="610" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Tiered store</text>
    <text x="610" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hot / cold</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="695" :y1="75" :x2="720" :y2="75" color="#3a4d68" :width="2" />
    <rect x="730" y="40" width="160" height="70" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="810" y="70" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Trace link</text>
    <text x="810" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ secure</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="150" width="760" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Decouple collection · match storage to queries</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Protect pipeline uptime and the budget that keeps logs searchable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی مبدأ: با ایجنت جمع کنید، با صف بافر کنید، اسکیما را نرمال و راز را ویرایش کنید، ذخیره‌سازی را با الگوی پرس‌وجو جور کنید، با ⁨trace ID⁩ به متریک و ⁨trace⁩ وصل شوید، و هم دسترس‌پذیری پایپ‌لاین و هم بودجه را محافظت کنید.

از کابوس ⁨SSH⁩ روی دویست کانتینر شروع کردیم و به یک زیرساخت لاگ رسیدیم که در حادثه قابل‌جست‌وجو می‌ماند بدون اینکه خودش سرویس را زمین بزند. ممنون که همراه بودید.

</div>
-->
