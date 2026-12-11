---
theme: default
title: Bulkhead Pattern
info: |
  Bulkhead Pattern — System Design Fundamentals, Session 91.
  A Persian-narrated educational video covering shared-resource failures,
  the ship-compartment analogy, thread-pool and semaphore isolation,
  handling capacity limits, connection pools, sizing, service- and
  tenant-level isolation, infrastructure examples, how bulkheads
  complement circuit breakers, trade-offs, monitoring, and when to use
  the pattern.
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
  ogTitle: Bulkhead Pattern
  ogDescription: Isolate resources to contain failure
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 91</div>
<h1 style="font-size: 2.7rem; line-height: 1.05">Bulkhead<br><span style="color:#99f6e4">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Isolate resources to<br>contain failure</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <!-- Ship compartments motif -->
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="120" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-width="2" />
    <text x="120" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Ship compartments</text>
    <rect x="36" y="82" width="40" height="58" rx="6" fill="rgba(251,113,133,0.22)" stroke="#fb7185" />
    <rect x="84" y="82" width="40" height="58" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <rect x="132" y="82" width="40" height="58" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <rect x="180" y="82" width="24" height="58" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
  </g>
  <!-- Service with isolated pools -->
  <g class="sc-in" style="--d:.24s">
    <rect x="240" y="40" width="200" height="240" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="340" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Product Service</text>
    <rect x="258" y="90" width="164" height="48" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="340" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Inventory pool</text>
    <rect x="258" y="150" width="164" height="48" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="340" y="180" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Pricing pool</text>
    <rect x="258" y="210" width="164" height="48" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="340" y="240" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Reviews pool</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="120" y="210" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Contain flooding</text>
    <text x="120" y="232" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ isolate capacity</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی نود و یکم از ⁨System Design Fundamentals⁩. امروز الگوی ⁨Bulkhead⁩ـه. چطور منابع رو طوری جدا کنیم که خرابی یا کندی یه بخش، کل سرویس رو از پا نندازه.

توی سیستم توزیع‌شده، سرویس‌ها اغلب از منابع محدود مشترک استفاده می‌کنن. نخ، اتصال، حافظه، یا سرور. اگه یه وابستگی کند بشه یا یه بار سنگین ظرفیت مشترک رو پر کنه، کارهای دیگه‌ی همون سرویس هم بی‌پاسخ می‌مونن، حتی وقتی خودشون سالمن.

تو حدود دوازده تا پونزده دقیقه از همین مشکل ظرفیت مشترک شروع می‌کنیم. تشبیه کشتی رو می‌بینیم، بعد ⁨thread-pool⁩ و ⁨semaphore bulkhead⁩، صف محدود، ⁨fallback⁩، استخر اتصال، اندازه‌گذاری، جداسازی سطح سرویس و مستأجر، مثال زیرساخت، و رابطه‌ی الگو با ⁨circuit breaker⁩.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Shared Capacity</div>

# One Slow Dependency Can Consume Shared Capacity

<div class="sc-lead"><b>200 shared threads</b> · Reviews: <b>50 ms → 10 s</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="260" height="220" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="160" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Product Service</text>
    <rect x="55" y="100" width="210" height="130" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="160" y="145" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Shared pool</text>
    <text x="160" y="172" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">200 threads</text>
    <text x="160" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">all occupied by reviews</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="300" :y1="100" :x2="400" :y2="70" color="#fb7185" :width="2" :gap1="4" :gap2="4" dashed />
    <ScArrow :x1="300" :y1="150" :x2="400" :y2="150" color="#fb7185" :width="2" :gap1="4" :gap2="4" dashed />
    <ScArrow :x1="300" :y1="200" :x2="400" :y2="230" color="#fb7185" :width="2" :gap1="4" :gap2="4" dashed />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="410" y="30" width="200" height="70" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="510" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Inventory</text>
    <text x="510" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no threads left</text>
    <rect x="410" y="115" width="200" height="70" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="510" y="145" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Pricing</text>
    <text x="510" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">blocked too</text>
    <rect x="410" y="200" width="200" height="70" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="510" y="230" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Reviews</text>
    <text x="510" y="252" text-anchor="middle" fill="#fecaca" style="font-size:12px">50 ms → 10 s · filling pool</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="650" y="100" width="240" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Non-critical dependency</text>
    <text x="770" y="168" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">takes down the whole page</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید سرویس محصول برای موجودی، قیمت‌گذاری، و نظرات از یه استخر مشترک دویست‌نخی استفاده می‌کنه. توی حالت عادی نظرات حدود پنجاه میلی‌ثانیه طول می‌کشن. اگه کند بشن و به ده ثانیه برسن، درخواست‌هایی که منتظر نظراتن می‌تونن هر دویست نخ رو اشغال کنن.

وقتی استخر پره، حتی درخواست موجودی و قیمت هم نخی برای اجرا ندارن. نظرات معمولاً غیرحیاتی‌ان، ولی چون ظرفیت مشترکه، مشکل اونا کل سرویس محصول رو تحت تأثیر می‌ذاره.

این همون الگوی خطرناک منابع مشترکه. یه وابستگی کند یا بار سنگین، ظرفیت لازم برای بقیه‌ی کارها رو می‌بلعه. اسلاید بعدی نشون می‌ده کشتی‌ها چطور با جداسازی محفظه همین نوع آسیب رو مهار می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Analogy
---

<div class="sc-kicker">Ship Compartments</div>

# Contain the Damage

<div class="sc-lead"><b>Isolated compartments</b> · Flooding stays contained</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <path d="M80 80 L840 80 L800 240 L120 240 Z" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-width="2.5" />
    <text x="460" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Watertight hull</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="150" y="100" width="140" height="120" rx="8" fill="rgba(251,113,133,0.28)" stroke="#fb7185" stroke-width="2.2" />
    <text x="220" y="155" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Flooded</text>
    <text x="220" y="180" text-anchor="middle" fill="#fecaca" style="font-size:12px">damage here</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="310" y="100" width="140" height="120" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="380" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Dry</text>
    <text x="380" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still safe</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="470" y="100" width="140" height="120" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="540" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Dry</text>
    <text x="540" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still safe</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="630" y="100" width="140" height="120" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="700" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Dry</text>
    <text x="700" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still safe</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="460" y="280" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="700">One compartment floods — the rest of the hull stays afloat</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اسم الگو از کشتی‌ها میاد. کشتی بزرگ محفظه‌ی آب‌بندی‌شده داره تا اگه یه بخش آسیب ببینه و آب وارد بشه، سیلاب توی همون محفظه بمونه و کل بدنه رو پر نکنه.

توی تصویر، یه محفظه زیر آبه و سه محفظه‌ی دیگه خشک می‌مونن. آسیب محدود می‌شه. کشتی می‌تونه شناور بمونه.

توی نرم‌افزار هم ایده‌ی مشابهی داریم. منابع رو به استخر جدا تقسیم می‌کنیم تا مشکل یه ناحیه نتونه همه‌ی ظرفیت سیستم رو مصرف کنه. اسلاید بعدی خود الگوی ⁨Bulkhead⁩ رو تعریف می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Define
---

<div class="sc-kicker">Definition</div>

# Partition Resources · Limit the Blast Radius

<div class="sc-lead">Isolate capacity so one workload can exhaust only its own share</div>

<div class="sc-chips mt-1" style="justify-content:center">
<span class="sc-chip">Threads</span>
<span class="sc-chip">Connections</span>
<span class="sc-chip">Memory</span>
<span class="sc-chip">Servers</span>
</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="840" height="180" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Product Service — partitioned capacity</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="70" y="75" width="240" height="100" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="190" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Inventory</text>
    <text x="190" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own pool</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="340" y="75" width="240" height="100" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Pricing</text>
    <text x="460" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own pool</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="610" y="75" width="240" height="100" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="730" y="120" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Reviews</text>
    <text x="730" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own pool</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی ⁨Bulkhead⁩ منابع رو به استخر جدا تقسیم می‌کنه تا مشکل یه ناحیه نتونه همه‌ی ظرفیت موجود سیستم رو مصرف کنه. هدف اینه شعاع انفجار رو محدود کنیم. یه بار کاری فقط سهم خودش رو تموم کنه، نه همه‌ی سرویس رو.

⁨Bulkhead⁩ می‌تونه نخ، اتصال، حافظه، سرور، و ظرفیت‌های دیگه رو جدا کنه. توی مثال سرویس محصول، به‌جای یه استخر مشترک، برای موجودی، قیمت، و نظرات ظرفیت جدا می‌ذاریم.

نتیجه اینه که اگه نظرات استخر خودشون رو پر کنن، موجودی و قیمت هنوز ظرفیت خودشون رو دارن و صفحه‌ی محصول ممکنه بدون نظرات هم بارگذاری بشه. حالا می‌ریم سراغ شکل‌های رایج پیاده‌سازی. اول ⁨thread-pool bulkhead⁩.

</div>
-->

---
layout: default
class: sc
section: Thread Pool
---

<div class="sc-kicker">Thread-Pool Bulkhead</div>

# A Dedicated Pool per Dependency

<div class="sc-lead">Illustrative: Inventory <b>80</b> · Pricing <b>80</b> · Reviews <b>40</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="200" height="250" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="120" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Product</text>
    <text x="120" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Service</text>
    <rect x="45" y="100" width="150" height="40" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="120" y="126" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Inv · 80</text>
    <rect x="45" y="155" width="150" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="120" y="181" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Price · 80</text>
    <rect x="45" y="210" width="150" height="40" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="120" y="236" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Rev · 40 FULL</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="120" :x2="320" :y2="80" color="#34d399" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="230" :y1="175" :x2="320" :y2="175" color="#5eead4" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="230" :y1="230" :x2="320" :y2="250" color="#fb7185" :width="2" :gap1="4" :gap2="4" dashed />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="330" y="40" width="180" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="420" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Inventory</text>
    <text x="420" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still available</text>
    <rect x="330" y="135" width="180" height="80" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="420" y="170" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Pricing</text>
    <text x="420" y="193" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still available</text>
    <rect x="330" y="230" width="180" height="50" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="420" y="261" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Reviews · saturated</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="560" y="90" width="330" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="725" y="135" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Page can still load</text>
    <text x="725" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">stock + price without reviews</text>
    <text x="725" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">80 / 80 / 40 are illustrative</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨thread-pool bulkhead⁩ برای هر وابستگی یه استخر نخ اختصاصی می‌ذارید. توی مثال منبع، موجودی هشتاد نخ، قیمت‌گذاری هشتاد، و نظرات چهل نخ می‌گیرن. این عددها فقط طراحی رو نشون می‌دن. پیش‌فرض جهانی نیستن.

اگه تماس نظرات استخر چهل‌نخی خودشون رو پر کنن، موجودی و قیمت هنوز ظرفیت جدا دارن. صفحه‌ی محصول ممکنه بدون نظرات هم بارگذاری بشه. همون جداسازی قوی که می‌خوایم.

این شکل جداسازی قوی می‌ده، ولی حافظه و تأخیر انتقال بین نخ‌ها رو اضافه می‌کنه، و چند استخر یعنی پیچیدگی پیکربندی و عملیات بیشتر. برای تماس مسدودکننده مناسبه. مثل بعضی ⁨HTTP client⁩های قدیمی، ⁨JDBC driver⁩، یا کتابخونه‌ای که نمی‌تونید غیرمسدودش کنید. اسلاید بعدی نکته‌ی مهمی درباره‌ی ⁨timeout⁩ و نخ کارگر می‌گه.

</div>
-->

---
layout: default
class: sc
section: Timeout
---

<div class="sc-kicker">Timeout Behavior</div>

# A Timeout Does Not Free a Blocked Worker

<div class="sc-lead">Request stops waiting after <b>500 ms</b> · Pool thread may remain blocked</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="220" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="150" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Request thread</text>
    <text x="150" y="108" text-anchor="middle" fill="#fde68a" style="font-size:13px">stops waiting @ 500 ms</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="270" :y1="90" :x2="360" :y2="90" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" label="timeout" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="370" y="30" width="240" height="120" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="490" y="70" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Review-pool worker</text>
    <text x="490" y="98" text-anchor="middle" fill="#fecaca" style="font-size:13px">still blocked</text>
    <text x="490" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">waiting on Reviews</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="620" :y1="90" :x2="720" :y2="90" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" dashed label="~10 s" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="730" y="40" width="150" height="100" rx="14" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2" />
    <text x="805" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Reviews</text>
    <text x="805" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">slow</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="180" y="200" width="560" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="700">Caller can render without reviews — worker stays in the review pool</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨thread-pool bulkhead⁩، نخ درخواست و نخ کارگر دو چیز جدان. درخواست می‌تونه با ⁨timeout⁩ منتظر نتیجه بمونه. مثلاً پونصد میلی‌ثانیه. بعد از ⁨timeout⁩، نخ درخواست دیگه منتظر نمی‌مونه و می‌تونه صفحه رو بدون نظرات رندر کنه.

ولی نخ کارگر داخل استخر نظرات ممکنه تا وقتی سرویس نظرات جواب بده، که حدود ده ثانیه طول می‌کشه، مسدود بمونه. ⁨Timeout⁩ فراخواننده، نخ کارگر رو آزاد نمی‌کنه.

همین‌جاست که جداسازی استخر مهم می‌شه. اون نخ‌های مسدود فقط سهم نظرات رو می‌گیرن، نه ظرفیت موجودی یا قیمت رو. اسلاید بعدی شکل سبک‌تر رو می‌بینیم: ⁨semaphore bulkhead⁩.

</div>
-->

---
layout: default
class: sc
section: Semaphore
---

<div class="sc-kicker">Semaphore Bulkhead</div>

# Limit Concurrent Calls with Permits

<div class="sc-lead"><b>Acquire → call → release</b> · Reject when all permits are used</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="200" height="190" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="140" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Caller threads</text>
    <text x="140" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">T1 · T2 · T3 …</text>
    <text x="140" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">run the call</text>
    <text x="140" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">themselves</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="250" :y1="145" :x2="340" :y2="145" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" label="acquire" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="350" y="40" width="240" height="210" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="470" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Semaphore</text>
    <text x="470" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">up to 40 permits</text>
    <circle cx="410" cy="150" r="14" fill="rgba(52,211,153,0.3)" stroke="#34d399" />
    <circle cx="450" cy="150" r="14" fill="rgba(52,211,153,0.3)" stroke="#34d399" />
    <circle cx="490" cy="150" r="14" fill="rgba(52,211,153,0.3)" stroke="#34d399" />
    <circle cx="530" cy="150" r="14" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
    <text x="470" y="200" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">all permits used</text>
    <text x="470" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">next call → reject</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="600" :y1="145" :x2="690" :y2="145" color="#5eead4" :width="2.2" :gap1="4" :gap2="4" label="call" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="700" y="90" width="180" height="110" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="790" y="135" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Reviews</text>
    <text x="790" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:12px">release on finish</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Semaphore bulkhead⁩ هم‌زمانی رو با مجوز محدود می‌کنه، بدون ساختن استخر نخ جدا. فراخواننده قبل از تماس یه مجوز می‌گیره، تماس رو روی نخ خودش اجرا می‌کنه، و بعد از تموم شدن مجوز رو آزاد می‌کنه. اگه همه‌ی مجوزها در حال استفاده باشن، تماس جدید می‌تونه رد بشه.

سربار کمتره. در اصل یه شمارنده. ولی جداسازی ضعیف‌تره، چون تماس روی نخ خود فراخواننده اجرا می‌شه. برای همین ⁨timeout⁩ مناسب حیاتیه تا نخ فراخواننده برای همیشه گیر نکنه.

⁨Resilience4j⁩ هم ⁨semaphore⁩ و هم ⁨thread-pool bulkhead⁩ رو پشتیبانی می‌کنه. توی مثال رفتاری منبع، نظرات با سقف چهل مجوز و انتظار تا صد میلی‌ثانیه برای گرفتن مجوز کار می‌کنن. موجودی تا هشتاد نخ و صف تا بیست درخواست داره. محتوا یا جزئیات ⁨YAML⁩ توی منبع نیست، پس فقط همین رفتار رو یادتون باشه. اسلاید بعدی این دو شکل رو کنار هم می‌ذاره.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Thread Pool vs. Semaphore

<div class="sc-lead">Choose by call behavior and isolation needs — not a universal winner</div>

<table class="sc-table flat mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th></th>
      <th class="up">Thread pool</th>
      <th class="out">Semaphore</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Call runs on</td>
      <td class="up">Pool thread</td>
      <td class="out">Caller thread</td>
    </tr>
    <tr>
      <td>Isolation</td>
      <td class="up">Stronger</td>
      <td class="out">Weaker · depends on timeout</td>
    </tr>
    <tr>
      <td>Overhead</td>
      <td class="up">Extra threads, memory, handoff</td>
      <td class="out">Just a permit counter</td>
    </tr>
    <tr>
      <td>Good fit</td>
      <td class="up">Blocking calls &amp; libraries</td>
      <td class="out">Non-blocking / async calls</td>
    </tr>
  </tbody>
</table>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1rem">Thread-pool flow</div>
<div class="mt-2 text-sm muted">Request → handoff → pool worker → dependency</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding:0.75rem 1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1rem">Semaphore flow</div>
<div class="mt-2 text-sm muted">Request acquires permit → call on same thread → release</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

مقایسه‌ی منبع روشنه و برنده‌ی جهانی وجود نداره. انتخاب به رفتار تماس و نیاز جداسازی بستگی داره.

توی ⁨thread pool⁩ تماس روی نخ استخر اجرا می‌شه. مسیرش اینه: درخواست، بعد ⁨handoff⁩، بعد کارگر استخر، بعد وابستگی. جداسازی قوی‌تره، ولی نخ و حافظه و انتقال اضافه میاره. برای تماس مسدودکننده و کتابخونه‌ای که غیرمسدود نیست مناسب‌تره.

توی ⁨semaphore⁩ تماس روی نخ فراخواننده می‌مونه. مسیرش اینه: درخواست مجوز می‌گیره، روی همون نخ تماس می‌زنه، بعد مجوز رو آزاد می‌کنه. جداسازی ضعیف‌تره و به ⁨timeout⁩ وابسته‌ست. سربار فقط یه شمارنده‌ی مجازه. برای تماس غیرمسدود یا ناهمزمان معمولاً انتخاب بهتریه.

حالا ببینیم وقتی ⁨bulkhead⁩ پره چه گزینه‌هایی داریم.

</div>
-->

---
layout: default
class: sc
section: Full
---

<div class="sc-kicker">Capacity Limit</div>

# What Happens When a Bulkhead Is Full?

<div class="sc-lead"><b>Reject immediately</b> or <b>wait briefly</b> · Keep queues bounded</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="150" height="80" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="115" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">New call</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="200" :y1="130" :x2="260" :y2="130" color="#f4c14a" :width="2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="270" y="70" width="180" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="360" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Permit / slot</text>
    <text x="360" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">available?</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="460" :y1="100" :x2="540" :y2="60" color="#34d399" :width="2" :gap1="4" :gap2="4" label="yes" :ly="-12" />
    <ScArrow :x1="460" :y1="150" :x2="540" :y2="200" color="#fb7185" :width="2" :gap1="4" :gap2="4" label="no" :ly="14" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="550" y="20" width="330" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="715" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Call the service</text>
    <text x="715" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">within the bulkhead</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="550" y="140" width="330" height="120" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="715" y="175" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Short bounded queue → wait</text>
    <text x="715" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">then reject + fallback</text>
    <text x="715" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Avoid unbounded queues</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی ⁨bulkhead⁩ پره، سیستم می‌تونه فوری رد کنه یا کوتاه توی یه صف محدود منتظر بمونه. صف کوچیک می‌تونه جهش کوتاه رو جذب کنه. ولی صف نامحدود فقط اضافه‌بار رو به حافظه منتقل می‌کنه، تأخیر رو بالا می‌بره، و کاربر رو بیشتر معطل می‌کنه.

معمولاً صف کوچیک محدود و انتظار کوتاه امن‌تره. یا جا باز می‌شه، یا سریع رد می‌شید و می‌رید سراغ ⁨fallback⁩ مناسب. اسلاید بعدی نشون می‌ده ⁨fallback⁩ باید با نوع عملیات جور باشه.

</div>
-->

---
layout: default
class: sc
section: Fallback
---

<div class="sc-kicker">Fallbacks</div>

# Choose a Safe Fallback

<div class="sc-lead">Match the fallback to the operation — never fake success</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:0.95rem 1.05rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">Safer degradations</div>
<div class="mt-3 text-sm" style="color:#eaf0f8"><b>Optional:</b> omit reviews</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b>Stale OK:</b> serve cached data</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b>Later work:</b> durable queue</div>
</div>
<div class="sc-card bad sc-in" style="--d:.22s; padding:0.95rem 1.05rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.1rem">Must not lie</div>
<div class="mt-3 text-sm" style="color:#eaf0f8"><b>Required payment:</b></div>
<div class="mt-2 text-sm" style="color:#fecaca">clear retryable error</div>
<div class="mt-2 text-sm muted">Never report success if the call was never made</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.34s">
    <rect x="40" y="20" width="400" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Product page</text>
    <text x="240" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">stock + price · reviews omitted</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="480" y="20" width="400" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="680" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Payment rejected by bulkhead</text>
    <text x="680" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">fail clearly — do not mark paid</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Fallback⁩ باید با عملیات جور باشه. هیچ‌وقت موفقیت رو جعل نکنید.

تنزل امن‌تر این‌جوریه. نظرات یا پیشنهاد اختیاری رو می‌تونید حذف کنید. اگه نتیجه‌ی کمی کهنه قابل قبوله، داده‌ی کش‌شده رو برگردونید. کاری مثل ارسال ایمیل رو می‌تونید به صف پایدار بسپارید تا بعداً انجام بشه.

ولی اقدام الزامی مثل پرداخت باید با خطای روشن و قابل تلاش مجدد شکست بخوره. اگه تماس پرداخت اصلاً انجام نشده، هیچ‌وقت موفقیت گزارش نکنید. این تمایز حیاتیه. تنزل کنترل‌شده برای ویژگی اختیاری خوبه. دروغ گفتن درباره‌ی پرداخت خطرناکه.

حالا می‌ریم سراغ شکل دیگه‌ای از جداسازی: استخر اتصال.

</div>
-->

---
layout: default
class: sc
section: Connections
---

<div class="sc-kicker">Connection Pools</div>

# Separate User Traffic from Reporting

<div class="sc-lead">Illustrative: User pool <b>40</b> · Reporting pool <b>10</b> · DB limit <b>50</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="200" height="90" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="140" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">User traffic</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">customer requests</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="160" width="200" height="90" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="140" y="195" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Reporting</text>
    <text x="140" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">heavy queries</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="250" :y1="85" :x2="340" :y2="85" color="#34d399" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="250" :y1="205" :x2="340" :y2="205" color="#fb7185" :width="2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="350" y="30" width="200" height="100" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="450" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">User pool</text>
    <text x="450" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">40</text>
    <text x="450" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still available</text>
    <rect x="350" y="150" width="200" height="100" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="450" y="190" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Reporting pool</text>
    <text x="450" y="215" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">10 FULL</text>
    <text x="450" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:11px">saturated</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="560" :y1="85" :x2="650" :y2="140" color="#34d399" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="560" :y1="200" :x2="650" :y2="160" color="#fb7185" :width="2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="660" y="80" width="220" height="120" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="770" y="125" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Database</text>
    <text x="770" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">limit 50 total</text>
    <text x="770" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:11px">40 + 10 ≤ 50</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Connection-pool bulkhead⁩ اتصال دیتابیس یا ⁨HTTP⁩ خروجی رو جدا می‌کنه. توی مثال، برای ترافیک کاربرمحور حدود چهل اتصال و برای گزارش‌گیری حدود ده اتصال می‌ذاریم تا گزارش سنگین نتونه اتصال لازم برای درخواست مشتری رو مصرف کنه.

نکته‌ی مهم: استخر جدا باید محدودیت زیرین رو رعایت کنه. اگه دیتابیس فقط پنجاه اتصال اجازه می‌ده، مجموع استخر کاربر و گزارش باید داخل همون حد بمونه. وگرنه جداسازی فقط ظاهریه.

عدد چهل و ده و پنجاه مثال منبعن، توصیه‌ی جهانی نیستن. حالا می‌ریم سراغ اندازه‌گذاری ظرفیت.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">Sizing</div>

# In-Flight Work ≈ Arrival Rate × Duration

<div class="sc-lead">Example: <b>100 calls/s × 0.2 s ≈ 20</b> in flight · <b>30–40</b> illustrative headroom</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="20" width="800" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:20px" font-weight="800" font-family="var(--slidev-font-mono)">L ≈ λ × W</text>
  </g>
</svg>

<div class="sc-grid-2 mt-3" style="gap:0.9rem">
<div class="sc-card bad sc-in" style="--d:.22s; padding:0.9rem 1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Too small</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Rejects healthy traffic</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.05rem">Too large</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Weakens protection · wastes capacity · may hide overload</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Use real traffic, latency, monitoring, and slow-dependency tests</span>
</div>

<!--
<div dir="rtl" lang="fa">

برای شروع اندازه‌گذاری می‌تونید از قانون لیتل استفاده کنید. کار در جریان تقریباً برابره با نرخ ورود ضرب‌در مدت هر درخواست. مثال منبع: صد تماس موجودی در ثانیه ضرب‌در دو دهم ثانیه، تقریباً بیست تماس هم‌زمان. سقف سی یا چهل ممکنه برای جهش جا بذاره. اینا فقط مثالن، توصیه برای همه‌ی سیستم‌ها نیستن.

اگه محدودیت هم‌زمانی، استخر، یا صف خیلی کوچیک باشه، ترافیک سالم رد می‌شه. اگه خیلی بزرگ باشه، وابستگی کند می‌تونه ظرفیت زیادی بگیره، هزینه‌ی حافظه و زمان‌بندی بالا بره، دیتابیس زیر فشار بره، یا اضافه‌بار توی صف‌ها پنهان بشه. حفاظت ضعیف می‌شه و ظرفیت هدر می‌ره.

سقف نهایی باید از ترافیک واقعی، تأخیر، پایش پروداکشن، و آزمایش رفتار وابستگی کند بیاد. نه از کپی کردن عدد اسلاید. حالا جداسازی رو یه سطح بالاتر می‌بریم: سطح سرویس.

</div>
-->

---
layout: default
class: sc
section: Service
---

<div class="sc-kicker">Service Level</div>

# Separate Critical Workloads

<div class="sc-lead">Search capacity ≠ Checkout capacity</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="180" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="130" y="135" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Load balancer</text>
    <text x="130" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">routes by path</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="120" :x2="330" :y2="70" color="#fb7185" :width="2" :gap1="4" :gap2="4" label="/search" :ly="-12" />
    <ScArrow :x1="230" :y1="160" :x2="330" :y2="210" color="#34d399" :width="2" :gap1="4" :gap2="4" label="/checkout" :ly="14" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="340" y="20" width="260" height="110" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="470" y="60" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Search servers</text>
    <text x="470" y="88" text-anchor="middle" fill="#fecaca" style="font-size:13px">overloaded spike</text>
    <text x="470" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own capacity</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="340" y="160" width="260" height="110" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="470" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Checkout servers</text>
    <text x="470" y="228" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">healthy</text>
    <text x="470" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">protected capacity</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="640" y="80" width="250" height="120" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="765" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Also isolate sources</text>
    <text x="765" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">public API partners</text>
    <text x="765" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">vs company mobile app</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Bulkhead⁩ سطح سرویس می‌تونه جست‌وجو و تسویه رو روی گروه‌های سرور جدا اجرا کنه تا جهش ترافیک جست‌وجو نتونه ظرفیت لازم برای تسویه رو مصرف کنه. ظرفیت جست‌وجو با ظرفیت تسویه یکی نیست. توی تصویر، ⁨load balancer⁩ مسیر ⁨/search⁩ رو به یه گروه و ⁨/checkout⁩ رو به گروه دیگه می‌فرسته. جست‌وجو اشباعه، تسویه سالم می‌مونه.

همین ایده برای منابع ترافیک مختلف هم کاربرد داره. مثلاً شریک ⁨API⁩ عمومی در برابر اپ موبایل خود شرکت. جدا کردن ظرفیت، جریان حیاتی رو از موج کم‌اهمیت‌تر محافظت می‌کنه.

اسلاید بعدی می‌ره سراغ جداسازی مستأجر و معماری سلولی.

</div>
-->

---
layout: default
class: sc
section: Tenants
---

<div class="sc-kicker">Tenant Isolation</div>

# Contain Noisy Neighbors

<div class="sc-lead">Separate tenant pools · Cell 1 / Cell 2 / Cell 3</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="90" width="180" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="130" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Tenant router</text>
    <text x="130" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">assigns customers</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="110" :x2="320" :y2="60" color="#fb7185" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="230" :y1="140" :x2="320" :y2="140" color="#34d399" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="230" :y1="170" :x2="320" :y2="220" color="#34d399" :width="2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="330" y="20" width="220" height="80" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="440" y="55" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Cell 1</text>
    <text x="440" y="78" text-anchor="middle" fill="#fecaca" style="font-size:12px">incident · affected only</text>
    <rect x="330" y="110" width="220" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="440" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Cell 2</text>
    <text x="440" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">operating normally</text>
    <rect x="330" y="200" width="220" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="440" y="230" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Cell 3</text>
    <text x="440" y="252" text-anchor="middle" fill="#93a6bd" style="font-size:12px">operating normally</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="590" y="70" width="290" height="140" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="735" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Isolation options</text>
    <text x="735" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Limits for shared pools</text>
    <text x="735" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Dedicated for large / premium</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جداسازی مستأجر اثر همسایه‌ی پرسر‌وصدا رو کم می‌کنه. مشتری بزرگ یا ویژه ممکنه منابع اختصاصی بگیره. مشتری کوچیک‌تر یه استخر مشترک داشته باشه و با سقف محدودیت، یه مستأجر نتونه بقیه رو از پا بندازه.

معماری مبتنی بر سلول سیستم رو به چند نسخه‌ی مستقل، ⁨cell⁩، تقسیم می‌کنه و مشتری‌ها رو به سلول‌ها اختصاص می‌ده. سلول یک، دو، سه. حادثه توی یه سلول فقط مشتری همون سلول رو تحت تأثیر می‌ذاره. بقیه به کار خودشون ادامه می‌دن.

این همون اصل ⁨bulkhead⁩ـه، توی مقیاس چندمستأجری. اسلاید بعدی نشون می‌ده همین اصل توی زیرساخت هم ظاهر می‌شه.

</div>
-->

---
layout: default
class: sc
section: Infra
---

<div class="sc-kicker">Infrastructure</div>

# Bulkheads Throughout Infrastructure

<div class="sc-lead">Same isolation idea · broader boundaries</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 0.9rem; border-color:rgba(94,234,212,0.35)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1rem">Containers</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">CPU / memory limits</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 0.9rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1rem">AZs</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Contain zone failure</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 0.9rem; border-color:rgba(165,180,252,0.35)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1rem">Databases</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Separate load &amp; failures</div>
</div>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
<div class="sc-card sc-in" style="--d:.28s; padding:0.85rem 1rem; border-color:rgba(52,211,153,0.35)">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1rem">Node pools</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Keep batch jobs away from API pods</div>
</div>
<div class="sc-card sc-in" style="--d:.34s; padding:0.85rem 1rem; border-color:rgba(216,180,254,0.35)">
<div class="sc-card-title" style="color:#e9d5ff; font-size:1rem">Queues / topics</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Prevent one message category from blocking another</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Infra isolates capacity — app chooses optional features &amp; fallbacks</span>
</div>

<!--
<div dir="rtl" lang="fa">

همین اصل جداسازی توی زیرساخت هم دیده می‌شه. محدودیت پردازنده و حافظه‌ی کانتینر. چند ⁨availability zone⁩ برای مهار خرابی یه منطقه. دیتابیس جدا برای ایزوله کردن بار و خرابی سرویس‌ها. استخر گره‌ی جدا تا کار دسته‌ای از پاد ⁨API⁩ دور بمونه. و صف یا موضوع جدا تا یه دسته‌ی پیام پشت دسته‌ی دیگه معطل نمونه.

ولی ⁨bulkhead⁩ زیرساختی جایگزین دانش سطح برنامه نمی‌شه. زیرساخت نمی‌دونه کدوم ویژگی اختیاریه و کدوم ⁨fallback⁩ کسب‌وکاری درسته. اون تصمیم‌ها هنوز توی منطق برنامه می‌مونن.

حالا رابطه‌ی ⁨bulkhead⁩ با ⁨circuit breaker⁩ رو روشن می‌کنیم. اغلب با هم به‌کار می‌رن و کار متفاوتی می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Breaker
---

<div class="sc-kicker">Resilience Toolbox</div>

# Bulkhead vs. Circuit Breaker

<div class="sc-lead">Bulkhead limits capacity · Breaker stops calls after unhealthy outcomes</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="160" height="100" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="100" y="70" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Reviews</text>
    <text x="100" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px">slows down</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="190" :y1="80" :x2="250" :y2="80" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="260" y="30" width="160" height="100" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="340" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Bulkhead</text>
    <text x="340" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">caps at 40</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="430" :y1="80" :x2="490" :y2="80" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="500" y="30" width="180" height="100" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="590" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Fail / timeout</text>
    <text x="590" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">outcomes observed</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="690" :y1="80" :x2="750" :y2="80" color="#fb7185" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="760" y="30" width="140" height="100" rx="12" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
    <text x="830" y="70" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Breaker</text>
    <text x="830" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px">opens</text>
  </g>
</svg>

<table class="sc-table flat mt-2" style="font-size:0.9rem">
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Question</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="up">Timeout</td>
      <td>How long one call can wait</td>
    </tr>
    <tr>
      <td style="color:#c7d2fe">Bulkhead</td>
      <td>How much capacity a dependency can use</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Circuit breaker</td>
      <td>Whether to call a dependency right now</td>
    </tr>
    <tr>
      <td class="out">Rate limiter</td>
      <td>How much traffic a client can send over time</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

⁨Bulkhead⁩ و ⁨circuit breaker⁩ مسئله‌ی متفاوتی رو حل می‌کنن. ⁨Bulkhead⁩ محدود می‌کنه یه وابستگی، سالم یا ناسالم، چقدر از منابع رو مصرف کنه. ⁨Circuit breaker⁩ نتیجه‌ها رو پایش می‌کنه و بعد از شکست یا پاسخ کند کافی، تماس‌ها رو متوقف می‌کنه.

توی مثال، ⁨bulkhead⁩ تماس نظرات رو در چهل نگه می‌داره. وقتی تماس‌ها شکست می‌خورن یا ⁨timeout⁩ می‌شن، بریکر ممکنه باز بشه و تماس جدید رو بدون تلاش شبکه‌ای رد کنه. ⁨Bulkhead⁩ ممکنه حتی وقتی وابستگی سالمه هم تماس رو رد کنه، فقط چون استخر محلی پره. این رفتار مورد انتظاره. از ظرفیت فراخواننده محافظت می‌کنه، نه از وابستگی.

جدول چهار الگو رو کنار هم می‌ذاره. ⁨Timeout⁩ می‌پرسه یه تماس چقدر می‌تونه منتظر بمونه. ⁨Bulkhead⁩ می‌پرسه وابستگی چقدر ظرفیت می‌تونه استفاده کنه. ⁨Circuit breaker⁩ می‌پرسه الان به وابستگی زنگ بزنیم یا نه. ⁨Rate limiter⁩ می‌پرسه یه کلاینت در طول زمان چقدر ترافیک می‌تونه بفرسته. اسلاید بعدی هزینه و اشتباه رایج رو می‌بینه.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# Isolation Trades Utilization for Resilience

<div class="sc-lead">Stronger containment · less pooling efficiency · more configuration</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding:0.9rem 1rem; border-color:rgba(52,211,153,0.4)">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">You gain</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Contained blast radius</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Critical work keeps capacity</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">You pay</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Idle capacity cannot always be borrowed</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Every pool needs size, timeout, rejection policy</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center; gap:0.55rem">
<span class="sc-chip bad">Avoid unbounded queues</span>
<span class="sc-chip bad">Don’t skip timeouts</span>
<span class="sc-chip bad">Watch hidden shared limits</span>
<span class="sc-chip gold">Start with the riskiest deps</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Bulkhead⁩ بخشی از بهره‌وری اشتراک منابع رو با جداسازی قوی‌تر عوض می‌کنه. چیزی که به دست میارید شعاع انفجار مهارشده‌ست و کار حیاتی ظرفیت خودش رو نگه می‌داره. چیزی که می‌دید اینه که ظرفیت بیکار یه استخر معمولاً خودکار به استخر دیگه قرض داده نمی‌شه. هر استخر به اندازه، ⁨timeout⁩، و سیاست رد نیاز داره. استخر زیاد و کوچیک پیچیدگی و هدررفت ظرفیت میاره. استخر بداندازه خودش می‌تونه ترافیک سالم رو رد کنه.

شروع کنید با وابستگی یا باری که بیشتر احتمال کند شدن یا اضافه‌بار داره. نه با جدا کردن همه‌چیز با عدد حدسی. از صف نامحدود، نبود ⁨timeout⁩، محدودیت مشترک پنهان زیر استخر ظاهراً جدا، و ایزوله کردن همه‌چیز یک‌جا دور بمونید.

اسلاید بعدی نشون می‌ده چی رو باید پایش کنید تا این مبادله رو درست نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Monitor
---

<div class="sc-kicker">Observability</div>

# Monitoring Bulkheads

<div class="sc-lead">Utilization · Rejected requests · Queue wait · Timeouts per dependency</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="420" height="220" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-width="2" />
    <text x="250" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Pool utilization (illustrative)</text>
    <rect x="70" y="80" width="360" height="28" rx="6" fill="rgba(42,63,92,0.8)" />
    <rect x="70" y="80" width="250" height="28" rx="6" fill="rgba(52,211,153,0.55)" />
    <text x="250" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Inventory 70%</text>
    <rect x="70" y="125" width="360" height="28" rx="6" fill="rgba(42,63,92,0.8)" />
    <rect x="70" y="125" width="220" height="28" rx="6" fill="rgba(94,234,212,0.55)" />
    <text x="250" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Pricing 60%</text>
    <rect x="70" y="170" width="360" height="28" rx="6" fill="rgba(42,63,92,0.8)" />
    <rect x="70" y="170" width="340" height="28" rx="6" fill="rgba(251,113,133,0.65)" />
    <text x="250" y="190" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Reviews 95% · near full</text>
    <text x="250" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Example dashboard values only</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="500" y="20" width="380" height="220" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-width="2" />
    <text x="690" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Watch for</text>
    <text x="690" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Rejected request rate</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Queue length &amp; wait time</text>
    <text x="690" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Timeouts per dependency</text>
    <text x="690" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Alert urgency ≠ same for all pools</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پایش مفید ⁨bulkhead⁩ شامل بهره‌برداریه. نخ، مجوز، یا اتصال در برابر سقف. به‌علاوه‌ی درخواست ردشده، طول صف و زمان انتظار، و ⁨timeout⁩ به‌ازای هر وابستگی. عدد داشبورد این اسلاید فقط برای تصویرسازیِ.

اگه استخری توی ترافیک عادی مدام نزدیک پر باشه، شاید خیلی کوچیکه. جهش ناگهانی رد شدن‌ها می‌تونه نشانه‌ی وابستگی کند یا ترافیک غیرمنتظره باشه. فوریت هشدار باید با اهمیت کار جور باشه. پر شدن استخر نظرات معمولاً کمتر اضطراریه از پر شدن استخر تسویه یا پرداخت.

با این سیگنال‌ها می‌فهمید استخر رو بزرگ‌تر کنید، وابستگی رو بررسی کنید، یا ترافیک رو مدیریت کنید. اسلاید بعدی جمع می‌کنه کجا این الگو بیشترین ارزش رو داره.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">When It Helps</div>

# When Should You Use the Pattern?

<div class="sc-lead">Isolate where criticality or reliability differs</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1rem 1.1rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Strong fit</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Several deps, different criticality</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Optional features beside checkout</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">User-facing + background work</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Shared multi-tenant resources</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:1rem 1.1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Less benefit</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Only one dependency</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">All work equally critical</div>
<div class="mt-2 text-sm muted">Splitting capacity may add complexity without much gain</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Bulkhead⁩ وقتی بیشترین فایده رو داره که سرویس چند وابستگی با اهمیت یا قابلیت اطمینان متفاوت داشته باشه. وقتی ویژگی اختیاری نباید جریان حیاتی مثل تسویه رو بخوابونه. وقتی درخواست کاربرمحور با کار پس‌زمینه منابع مشترک داره. یا وقتی مستأجرها زیرساخت مشترک دارن.

اگه سرویس فقط یه وابستگی داره، یا همه‌ی کارها به یک اندازه حیاتی‌ان، جدا کردن ظرفیت ممکنه پیچیدگی اضافه کنه بدون سود زیاد. اون‌جا اول روی ⁨timeout⁩ و شاید ⁨circuit breaker⁩ تمرکز کنید، و فقط وقتی تفاوت اهمیت یا ریسک روشن شد ⁨bulkhead⁩ اضافه کنید.

اسلاید آخر مبادله‌ی مرکزی الگو رو جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing</div>

# Contain the Failure, Preserve the Rest

<div class="sc-lead"><b>Isolate capacity</b> · Limit the blast radius · Size, monitor, and pair with timeouts</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="200" height="140" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="140" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Inventory</text>
    <text x="140" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">operating</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="270" y="30" width="200" height="140" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="370" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Pricing</text>
    <text x="370" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">operating</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="500" y="30" width="200" height="140" rx="14" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="600" y="85" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Reviews</text>
    <text x="600" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px">pool full</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="730" y="30" width="150" height="140" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="805" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Checkout</text>
    <text x="805" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">protected</text>
  </g>
</svg>

<div class="mt-3 text-center text-xl" style="color:#eaf0f8; font-weight:600">
Which dependency or workload should you isolate first?
</div>

<!--
<div dir="rtl" lang="fa">

مبادله‌ی مرکزی ⁨Bulkhead⁩ اینه. مهار بهتر خرابی، در برابر کمی کاهش بهره‌وری اشتراک منابع، و کار عملیاتی بیشتر برای اندازه‌گذاری، ⁨timeout⁩، و پایش. استخر نظرات پر می‌شه. موجودی، قیمت، و تسویه به کار ادامه می‌دن.

الگو رو با ⁨timeout⁩ جفت کنید، در صورت نیاز کنار ⁨circuit breaker⁩ بذارید، صف‌ها رو محدود نگه دارید، و عدد مثال رو برای سیستم خودتون با داده و آزمایش تنظیم کنید. نه به‌عنوان پیش‌فرض جهانی.

سوال پایانی برای سیستم شماست. کدوم وابستگی یا بار کاری رو باید اول جدا کنید؟ همون‌جا که اهمیت متفاوته یا خطر کند شدن بالاست، معمولاً بهترین نقطه‌ی شروعه.

مرسی که تا آخر موندید.

</div>
-->
