---
theme: default
title: Challenges of Distribution
info: |
  Challenges of Distribution — System Design Fundamentals, Session 94.
  A Persian-narrated educational video covering why systems distribute,
  partial failure, timeout ambiguity, network unreliability, delivery
  semantics, clock skew and ordering alternatives, tail latency and fan-out,
  replicated state, consistency trade-offs, fallacies, and design questions.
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
  ogTitle: Challenges of Distribution
  ogDescription: Designing for uncertainty across machines
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 94</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Challenges of<br><span style="color:#99f6e4">Distribution</span></h1>
<div class="mt-4 text-xl muted leading-snug">Designing for Uncertainty Across Machines</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="16" y="40" width="160" height="240" rx="16" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" />
    <text x="96" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700" letter-spacing="1">ONE MACHINE</text>
    <ScGlyph kind="app" :x="96" :y="130" :scale="0.78" label="App" :labelSize="13" />
    <ScGlyph kind="db" :x="96" :y="220" :scale="0.78" label="Database" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="188" :y1="160" :x2="228" :y2="160" color="#f4c14a" :width="2.6" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="240" y="24" width="204" height="272" rx="16" fill="rgba(94,234,212,0.06)" stroke="rgba(94,234,212,0.35)" stroke-width="1.8" />
    <text x="342" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700" letter-spacing="1">DISTRIBUTED</text>
    <ScGlyph kind="app" :x="292" :y="100" :scale="0.62" label="Svc" :labelSize="12" />
    <ScGlyph kind="app" :x="392" :y="100" :scale="0.62" label="Svc" :labelSize="12" />
    <ScGlyph kind="db" :x="292" :y="200" :scale="0.62" label="Replica" :labelSize="12" />
    <ScGlyph kind="db" :x="392" :y="200" :scale="0.62" label="Replica" :labelSize="12" />
    <path d="M312 100 H372 M292 130 V170 M392 130 V170 M312 200 H372" stroke="#5eead4" stroke-width="1.6" fill="none" opacity="0.7" />
    <text x="342" y="270" text-anchor="middle" fill="#93a6bd" style="font-size:11px">network · replicas · regions</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی نود و چهارم از System Design Fundamentals. امروز می‌خوایم راجع به Challenges of Distribution حرف بزنیم. وقتی نرم‌افزار از یه ماشین خارج می‌شه و روی چند سرویس، چند replica، و چند منطقه پخش می‌شه، چه فرض‌هایی می‌شکنن؟

روی یه ماشین، صدا زدن تابع معمولاً یا جواب می‌ده، یا خطا می‌ندازه، یا کل فرایند می‌میره. ساعت همون ماشین مرجع زمانه، و وضعیت برنامه یک‌جا دیده می‌شه. توی سیستم توزیع‌شده این سادگی از بین می‌ره. تماس از شبکه رد می‌شه، داده کپی می‌شه، ساعت‌ها از هم فاصله می‌گیرن، و شکست می‌تونه جزئی باشه.

هدف این جلسه ساختن غریزه‌ی درست برای عدم‌قطعیتـه. قرار نیست همه‌ی پروتکل‌ها رو لیست کنیم. می‌خوایم بفهمیم چرا timeout به‌معنای شکست قطعی نیست، چطور retry امن می‌شه، و کی هماهنگی واقعاً لازم می‌شه. بذارید از خودِ سؤال شروع کنیم: اصلاً چرا توزیع می‌کنیم؟

</div>
-->

---
layout: default
class: sc
section: Why Distribute
---

<div class="sc-kicker">Motivations</div>

# Distribution Solves Real Constraints

<div class="sc-lead">Choose distribution because a need is real — not because it sounds modern.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="140" height="260" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="90" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">SINGLE BOX</text>
    <ScGlyph kind="app" :x="90" :y="120" :scale="0.75" label="App+DB" :labelSize="13" />
    <text x="90" y="210" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">CPU · RAM</text>
    <text x="90" y="232" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Disk · NIC</text>
    <text x="90" y="254" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hard ceilings</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="175" :y1="150" :x2="220" :y2="150" color="#f4c14a" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="235" y="18" width="665" height="264" rx="16" fill="rgba(94,234,212,0.05)" stroke="rgba(94,234,212,0.3)" />
    <ScGlyph kind="lb" :x="320" :y="90" :scale="0.62" label="LB" :labelSize="12" />
    <ScGlyph kind="app" :x="420" :y="70" :scale="0.55" label="Svc" :labelSize="11" />
    <ScGlyph kind="app" :x="420" :y="140" :scale="0.55" label="Svc" :labelSize="11" />
    <ScGlyph kind="db" :x="540" :y="70" :scale="0.55" label="Replica" :labelSize="11" />
    <ScGlyph kind="db" :x="540" :y="140" :scale="0.55" label="Replica" :labelSize="11" />
    <ScGlyph kind="queue" :x="660" :y="105" :scale="0.55" label="Queue" :labelSize="11" />
    <rect x="760" y="55" width="110" height="100" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="815" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Region</text>
    <text x="815" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">closer users</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="250" y="210" width="100" height="52" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="300" y="242" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Scale</text>
    <rect x="360" y="210" width="110" height="52" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="415" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Availability</text>
    <rect x="480" y="210" width="100" height="52" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="530" y="242" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Latency</text>
    <rect x="590" y="210" width="100" height="52" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="640" y="242" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Isolation</text>
    <rect x="700" y="210" width="90" height="52" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="745" y="232" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Team</text>
    <text x="745" y="250" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Autonomy</text>
    <rect x="800" y="210" width="85" height="52" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="842" y="232" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="800">Data</text>
    <text x="842" y="250" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="800">Residency</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توزیع رو به‌خاطر مد بودن انتخاب نمی‌کنیم. به‌خاطر محدودیت واقعی یه ماشین انتخابش می‌کنیم. Scale یعنی وقتی CPU، حافظه، دیسک، یا ظرفیت شبکه‌ی یه جعبه جوابگو نیست، بار رو روی چند نمونه پخش می‌کنیم.

Availability با replicaهایی توی availability zoneهای مختلف بهتر می‌شه. اگه یه منطقه از دست بره، کپی‌های دیگه هنوز کار می‌کنن. Latency با خدمت دادن از منطقه‌ی نزدیک‌تر به کاربر کم می‌شه. Isolation کمک می‌کنه اجزای سنگین منابع بقیه‌ی سیستم رو خفه نکنن.

Team Autonomy یعنی تیم‌ها مالکیت و استقرار مستقل داشته باشن و همدیگه رو قفل نکنن. و گاهی قانون یا قرارداد، Data Residency رو تحمیل می‌کنه. داده باید توی مرز جغرافیایی مشخص بمونه. اینا منفعت واقعی‌ان. ولی هر کدوم یه مرز جدید به سیستم اضافه می‌کنن.

</div>
-->

---
layout: default
class: sc
section: The Price
---

<div class="sc-kicker">Cost of Boundaries</div>

# Every New Boundary Adds Coordination

<div class="sc-lead"><b>More machines · More replicas · More network calls · More places for state to diverge</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="180" height="200" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="120" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">SIMPLE</text>
    <ScGlyph kind="app" :x="120" :y="140" :scale="0.85" label="Monolith" :labelSize="14" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="230" :y1="140" :x2="290" :y2="140" color="#f4c14a" :width="2.6" />
    <text x="260" y="120" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">grow</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="305" y="20" width="585" height="250" rx="16" fill="rgba(251,113,133,0.05)" stroke="rgba(251,113,133,0.35)" />
    <ScGlyph kind="app" :x="380" :y="80" :scale="0.58" label="Checkout" :labelSize="12" />
    <ScGlyph kind="app" :x="500" :y="80" :scale="0.58" label="Payment" :labelSize="12" />
    <ScGlyph kind="queue" :x="620" :y="80" :scale="0.58" label="Queue" :labelSize="12" />
    <ScGlyph kind="db" :x="440" :y="180" :scale="0.58" label="Replica A" :labelSize="12" />
    <ScGlyph kind="db" :x="560" :y="180" :scale="0.58" label="Replica B" :labelSize="12" />
    <ScGlyph kind="worker" :x="740" :y="130" :scale="0.58" label="Region 2" :labelSize="12" />
    <path d="M410 80 H470 M530 80 H590 M500 110 V150 M440 150 V150 M500 180 H530" stroke="#fb7185" stroke-width="1.8" fill="none" opacity="0.85" />
    <path d="M620 110 V150 M620 150 H560" stroke="#fb7185" stroke-width="1.8" fill="none" opacity="0.85" />
    <path d="M650 90 H710 M680 180 H710" stroke="#fb7185" stroke-width="1.8" stroke-dasharray="5 4" fill="none" />
    <text x="600" y="250" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">new sync points · new failure links</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

منفعت توزیع واقعیه، ولی قیمتش هم واقعیه. هر مرز جدید — سرویس جدا، صف، replica، منطقه — یعنی نقطه‌ی هماهنگی بیشتر و مسیر شکست بیشتر. ماشین‌های بیشتر، replicaهای بیشتر، تماس‌های شبکه‌ی بیشتر، و جاهای بیشتری که وضعیت می‌تونه از هم جدا بشه.

وقتی یه monolith ساده تبدیل می‌شه به چند سرویس، صف، و کپی توی مناطق مختلف، دیگه فقط «کد بیشتر» نداریم. باید همگام‌سازی، بازیابی، و اختلاف داده رو هم طراحی کنیم. لینک‌هایی که روی دیاگرام قرمز شدن همون جایی‌ان که پیام دیر می‌رسه، گم می‌شه، یا دو طرف تصویر متفاوتی از واقعیت دارن.

سؤال درست اینه که آیا نیاز واقعی، این پیچیدگی رو توجیه می‌کنه. و اگه آره، چطور با عدم‌قطعیتش زندگی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Partial Failure
---

<div class="sc-kicker">Defining Challenge</div>

# Some Parts Work While Others Fail

<div class="sc-lead">The system may be neither fully up nor fully down.</div>

<svg viewBox="0 0 920 295" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="240" height="230" rx="18" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="160" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">NODE A</text>
    <ScGlyph kind="app" :x="160" :y="130" :scale="0.9" label="Running" :labelSize="14" state="ok" />
    <rect x="80" y="210" width="160" height="28" rx="9" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="160" y="229" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Healthy</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="340" y="30" width="240" height="230" rx="18" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">NODE B</text>
    <ScGlyph kind="app" :x="460" :y="130" :scale="0.9" label="Crashed" :labelSize="14" state="hot" />
    <rect x="380" y="210" width="160" height="28" rx="9" fill="rgba(248,113,113,0.18)" stroke="#f87171" />
    <text x="460" y="229" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Failed</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="640" y="30" width="240" height="230" rx="18" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="760" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">NODE C</text>
    <ScGlyph kind="app" :x="760" :y="130" :scale="0.9" label="Degraded" :labelSize="14" />
    <rect x="680" y="210" width="160" height="28" rx="9" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="760" y="229" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Link flaky</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تعریف‌کننده‌ترین چالش توزیع، Partial Failureـه. توی یه فرایند واحد، معمولاً یا جواب می‌گیرید، یا exception می‌بینید، یا کل فرایند وایمیسته. سیستم یا بالاست یا پایینه. توی سیستم توزیع‌شده ممکنه بعضی جزءها سالم باشن، بعضی مرده باشن، و بعضی با اتصال خراب یا نیمه‌کاره هنوز «زنده» به نظر برسن.

نتیجه اینه که سیستم لزوماً کاملاً up یا کاملاً down نیست. تماس ممکنه جواب نده، در حالی که بخشی از کار واقعاً انجام شده باشه. یا یه گره به گره‌ی دیگه برسه، ولی از بقیه‌ی سیستم جدا باشه. وضعیت نهایی از بیرون مبهم می‌مونه.

همین ابهامه که طراحی رو عوض می‌کنه. باید فرض کنیم بعضی وقت‌ها نمی‌دونیم چی شده. طراحی رو فقط برای موفقیت تمیز یا شکست تمیز نذارید. برای همون حالت مبهم هم طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Timeouts
---

<div class="sc-kicker">Timeout Ambiguity</div>

# The Caller Stopped Waiting—Not Necessarily the Operation

<div class="sc-lead">A timeout proves nothing about the final outcome.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Checkout</text>
    <text x="105" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">idempotency key</text>
    <rect x="250" y="40" width="150" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="325" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Payment</text>
    <text x="325" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">charge</text>
    <ScArrow :x1="190" :y1="75" :x2="240" :y2="75" color="#5eead4" :width="2.2" flow />
    <text x="215" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">charge?</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="250" :y1="105" :x2="190" :y2="105" color="#fb7185" :width="2.2" dashed />
    <text x="215" y="128" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">TIMEOUT</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="460" y="20" width="430" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="675" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">1 · Request never arrived</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <rect x="460" y="80" width="430" height="48" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="675" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">2 · Operation completed; response lost</text>
  </g>
  <g v-click class="sc-in" style="--d:.12s">
    <rect x="460" y="140" width="430" height="48" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="675" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">3 · Still processing</text>
  </g>
  <g v-click class="sc-in" style="--d:.14s">
    <rect x="460" y="200" width="430" height="48" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="675" y="230" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">4 · Stopped partway through</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید Checkout درخواست شارژ رو با یه idempotency key به Payment می‌فرسته و بعد timeout می‌شه. از دید تماس‌گیرنده فقط سکوته. ولی چهار حالت خیلی متفاوت ممکنه پشت همون سکوت باشه.

ممکنه درخواست اصلاً نرسیده باشه. ممکنه شارژ کامل شده باشه ولی پاسخ توی شبکه گم شده باشه. ممکنه پرداخت هنوز در حال پردازش باشه. یا سرویس نیمه‌راه متوقف شده باشه. Timeout فقط می‌گه تماس‌گیرنده دیگه منتظر نمونه. ثابت نمی‌کنه عملیات شکست خورده.

اگه بعد از timeout کورکورانه «ناموفق» فرض کنید و دوباره شارژ بزنید، بدون حفاظت ممکنه مشتری دو بار پول بده. برای همین ابهام timeout یکی از مهم‌ترین درس‌های توزیعه.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Recovery Patterns</div>

# Use Several Safeguards Together

<div class="sc-lead">No single pattern is a universal fix.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="50" width="150" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="95" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Timeout</text>
    <text x="95" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stop waiting</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="180" :y1="85" :x2="220" :y2="85" color="#5eead4" :width="2.2" />
    <rect x="230" y="50" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="305" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Safe retry</text>
    <text x="305" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">same key</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="390" :y1="85" :x2="430" :y2="85" color="#5eead4" :width="2.2" />
    <rect x="440" y="50" width="170" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="525" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Idempotency</text>
    <text x="525" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">repeat safely</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="620" :y1="85" :x2="660" :y2="85" color="#5eead4" :width="2.2" />
    <rect x="670" y="50" width="220" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="780" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Durable state</text>
    <text x="780" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">known progress point</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="180" y="170" width="560" height="90" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Reconciliation jobs</text>
    <text x="460" y="238" text-anchor="middle" fill="#93a6bd" style="font-size:13px">fix mismatches later, when more facts are available</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای مدیریت این ابهام، چند لایه‌ی حفاظتی رو با هم به‌کار می‌بریم. یه جادوی واحد نیست. Timeout جلوی انتظار بی‌پایان رو می‌گیره. Retry برای شکست‌های کوتاه‌مدت مفیده، ولی به‌تنهایی کافی نیست. Idempotency key کمک می‌کنه درخواست تکراری اثر دوبل نسازه.

وضعیت بادوام، یا همون durable state، اجازه می‌ده بازیابی از یه نقطه‌ی معلوم ادامه پیدا کنه، حتی اگه تماس‌گیرنده‌ی اصلی دیگه منتظر نباشه. و کارهای reconciliation بعداً، وقتی واقعیت‌های بیشتری روشن شد، ناسازگاری‌ها رو درست می‌کنن.

نکته‌ی کلیدی اینه. هیچ‌کدوم به‌تنهایی همه‌ی حالت‌ها رو نمی‌پوشونه. سیستم خوب این الگوها رو ترکیب می‌کنه و فرض می‌کنه بازیابی ممکنه بعد از اینکه تماس‌گیرنده‌ی اول قطع امید کرد هم ادامه پیدا کنه.

</div>
-->

---
layout: default
class: sc
section: Network
---

<div class="sc-kicker">Network Behavior</div>

# Messages Are Not Guaranteed to Arrive Once, Quickly, or in Order

<div class="sc-lead">Loss · delay · duplication · reordering — and partial connectivity.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="140" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="110" y="148" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Service A</text>
    <rect x="740" y="100" width="140" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="810" y="148" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Service B</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <path d="M190 120 C320 40, 600 40, 730 120" stroke="#fb7185" stroke-width="2.2" fill="none" stroke-dasharray="6 5" />
    <text x="460" y="48" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Lost</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <path d="M190 140 C340 100, 580 100, 730 140" stroke="#f4c14a" stroke-width="2.2" fill="none" />
    <text x="460" y="108" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Delayed</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <path d="M190 160 C340 160, 580 160, 730 160" stroke="#a5b4fc" stroke-width="2.2" fill="none" />
    <path d="M190 172 C340 190, 580 190, 730 172" stroke="#a5b4fc" stroke-width="2.2" fill="none" opacity="0.7" />
    <text x="460" y="198" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Duplicated</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <path d="M190 185 C320 250, 600 250, 730 185" stroke="#d8b4fe" stroke-width="2.2" fill="none" />
    <text x="460" y="258" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">Reordered</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بین دو سرویس لایه‌های زیادی هست. سیستم‌عامل، پشته‌ی شبکه، سوئیچ‌ها، load balancerها، و گاهی صف یا broker. توی این مسیر پیام می‌تونه دیر برسه، گم بشه، تکراری بشه، یا ترتیبش عوض بشه. Retry خودش یکی از دلایل تحویل چندباره‌ی یه عملیاته.

علاوه بر این، اتصال می‌تونه جزئی باشه. بعضی گره‌ها همدیگه رو می‌بینن، در حالی که از بخش دیگه‌ای از سیستم جدا شدن. پس فرض «شبکه یا کاملاً وصله یا کاملاً قطع» هم غلطه.

طراحی تماس راه‌دور یعنی پذیرفتن همین رفتار. عملیات رو جوری بنویسید که اگه پیام دو بار رسید یا جواب نیومد، سیستم هنوز درست بمونه. مسیر خوش‌بینانه به‌تنهایی کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Certainty Limits</div>

# Confirmations Cannot Eliminate Uncertainty

<div class="sc-lead">Protocols manage trade-offs under assumptions — they do not erase them.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="380" height="240" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="210" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">TWO GENERALS</text>
    <circle cx="90" cy="140" r="36" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="90" y="146" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">G1</text>
    <circle cx="330" cy="140" r="36" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="330" y="146" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">G2</text>
    <path d="M130 130 H290" stroke="#5eead4" stroke-width="2" fill="none" />
    <path d="M290 150 H130" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4" fill="none" />
    <text x="210" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:11px">attack at dawn?</text>
    <text x="210" y="178" text-anchor="middle" fill="#fda4af" style="font-size:11px">ACK arrived?</text>
    <text x="210" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">every confirmation needs another</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="430" y="30" width="470" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="450" y="58" fill="#fecaca" style="font-size:14px" font-weight="800">At-most-once</text>
    <text x="450" y="80" fill="#93a6bd" style="font-size:12px">may skip · should not run more than once</text>
    <rect x="430" y="115" width="470" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="450" y="143" fill="#fde68a" style="font-size:14px" font-weight="800">At-least-once</text>
    <text x="450" y="165" fill="#93a6bd" style="font-size:12px">aims to run · may run multiple times</text>
    <rect x="430" y="200" width="470" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="450" y="228" fill="#a7f3d0" style="font-size:14px" font-weight="800">Effectively exactly-once</text>
    <text x="450" y="250" fill="#93a6bd" style="font-size:12px">retries inside · visible effect once in a defined part</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسئله‌ی دو ژنرال نشون می‌ده روی کانال غیرقابل‌اعتماد، هیچ تعداد ثابتی از تأییدها قطعیت کامل نمی‌سازه. چون هر تأیید خودش این سؤال رو می‌سازه که آیا رسید یا نه. سیستم‌های واقعی از TCP، retry، تأیید، message broker، لاگ تکرار، و پروتکل‌های consensus استفاده می‌کنن. ولی زیر فرض‌های مشخص و با trade-off. عدم‌قطعیت رو کامل حذف نمی‌کنن.

سه رفتار تحویل رو دقیق بفهمید. At-most-once ممکنه عملیات رو رد کنه ولی نباید بیش از یک‌بار اجرا کنه. At-least-once می‌کوشه اجرا بشه، ولی ممکنه چند بار اجرا بشه. Effectively exactly-once یعنی داخل یه بخش تعریف‌شده از سیستم، retry داخلی رخ می‌ده ولی اثر قابل‌مشاهده یک‌بار ظاهر می‌شه.

پس وقتی کسی «exactly-once» می‌گه، بپرسید: توی کدوم مرز سیستم، و با چه فرضی؟

</div>
-->

---
layout: default
class: sc
section: Clocks
---

<div class="sc-kicker">Time Across Machines</div>

# Each Machine Has Its Own Clock

<div class="sc-lead">Clock drift makes wall-clock ordering risky.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="30" width="340" height="230" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" />
    <text x="230" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">SERVER A</text>
    <text x="230" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:42px" font-weight="800" font-family="var(--slidev-font-mono)">12:00:05</text>
    <rect x="110" y="160" width="240" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="230" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Event X</text>
    <text x="230" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ts = 12:00:05</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="30" width="340" height="230" rx="16" fill="rgba(16,27,43,0.92)" stroke="#f4c14a" />
    <text x="690" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">SERVER B</text>
    <text x="690" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:42px" font-weight="800" font-family="var(--slidev-font-mono)">12:00:01</text>
    <rect x="570" y="160" width="240" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="690" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Event Y</text>
    <text x="690" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ts = 12:00:01</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="280" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Y may be later in reality, yet looks earlier by timestamp</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ماشین ساعت خودش رو داره. ساعت‌ها drift می‌کنن یا تنظیم می‌شن. NTP و ابزارهای مشابه برای لاگ، مانیتورینگ، انقضای توکن، و دیباگ کمک می‌کنن، ولی برای مرتب کردن امنِ همه‌ی رویدادهای مهم بین ماشین‌ها کافی نیستن.

توی دیاگرام، سرور A ساعت جلوتری نشون می‌ده و رویداد X رو با برچسب زمانی بزرگ‌تر ثبت می‌کنه. سرور B رویداد Y رو با زمان کوچک‌تر ثبت می‌کنه. اگه فقط به wall-clock اعتماد کنید، ممکنه فکر کنید X بعد از Y اومده، در حالی که ترتیب واقعی چیز دیگه‌ای بوده.

پس ساعت‌های فیزیکی برای مشاهده‌ی تقریبی مفیدن. برای تعریف ترتیب توی سیستم توزیع‌شده، اگه تنها معیار باشن، خطرناکن.

</div>
-->

---
layout: default
class: sc
section: LWW Risk
---

<div class="sc-kicker">Wall-Clock Ordering</div>

# A Larger Timestamp Is Not Proof of a Later Event

<div class="sc-lead">Clock skew can hide valid writes.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="80" :scale="0.7" label="User 1" :labelSize="12" />
    <ScGlyph kind="user" :x="90" :y="200" :scale="0.7" label="User 2" :labelSize="12" />
    <rect x="200" y="40" width="160" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="280" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server A</text>
    <text x="280" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">clock ahead</text>
    <rect x="200" y="160" width="160" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="280" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Server B</text>
    <text x="280" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:11px">true-ish time</text>
    <ScArrow :x1="120" :y1="80" :x2="190" :y2="80" color="#7dd3fc" :width="2" />
    <ScArrow :x1="120" :y1="200" :x2="190" :y2="200" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="420" y="70" width="220" height="140" rx="14" fill="rgba(16,27,43,0.95)" stroke="#2a3f5c" />
    <text x="530" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Profile DB</text>
    <text x="530" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:12px">Write A · larger ts</text>
    <text x="530" y="165" text-anchor="middle" fill="#fde68a" style="font-size:12px">Write B · smaller ts</text>
    <text x="530" y="195" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">LWW keeps A</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="680" y="50" width="210" height="180" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="785" y="90" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Also at risk</text>
    <text x="785" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Distributed locks</text>
    <text x="785" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Cache expiration</text>
    <text x="785" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Incident timelines</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید دو کاربر پروفایل رو از دو سرور به‌روز می‌کنن. ساعت سرور A جلوه، پس timestamp نوشتن اول بزرگ‌تر می‌شه. قانون «آخرین برچسب زمانی برنده است» ممکنه نوشتن معتبر دوم رو دور بندازه. دلیلش اینه که ساعت‌ها یکی نبودن. دیرتر اومدن واقعی توی کار نیست.

همین نوع clock skew می‌تونه قفل توزیع‌شده رو ناامن کنه، انقضای کش رو عجیب کنه، و خط زمانی رخدادها توی حادثه رو درهم نشون بده. همه‌ی سیستم‌ها یکسان آسیب نمی‌بینن، ولی الگوی خطر مشترکه. عدد بزرگ‌تر روی ساعت، اثباتِ «بعدتر بودن» نیست.

اگه ترتیب برای درستی کسب‌وکار مهمه، به wall-clock به‌تنهایی تکیه نکنید.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering Alternatives</div>

# Beyond Wall-Clock Time

<div class="sc-lead">Each tool answers a different question — with a different cost.</div>

<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 22%">Approach</th>
<th style="width: 40%">Strength</th>
<th style="width: 38%">Limit</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#bae6fd; font-weight:700">Monotonic clock</td>
<td>Elapsed time on one machine</td>
<td class="out">Not comparable across machines</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Lamport timestamp</td>
<td>Tracks cause-and-effect</td>
<td class="out">Cannot identify every concurrent case</td>
</tr>
<tr>
<td style="color:#99f6e4; font-weight:700">Vector clock</td>
<td>Detects concurrent events</td>
<td class="out">Metadata grows with the system</td>
</tr>
<tr>
<td style="color:#c7d2fe; font-weight:700">Hybrid logical clock</td>
<td>Physical time + logical order</td>
<td class="out">More complex</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700">Consensus log</td>
<td>Strongly agreed order</td>
<td class="out">Coordination and latency cost</td>
</tr>
</tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.12s; padding: 0.55rem 1rem; text-align: center">
<div style="font-size: 0.9rem; color: #93a6bd">Wall-clock remains useful for approximate time and observation — not as sole truth for every critical order.</div>
</div>

<!--
<div dir="rtl" lang="fa">

برای ترتیب رویدادها ابزارهای مختلفی داریم و هر کدوم حد خودش رو داره. ساعت یکنوا، یا monotonic clock، مدت سپری‌شده رو روی یه ماشین خوب اندازه می‌گیره، ولی بین ماشین‌ها قابل‌مقایسه نیست. Lamport timestamp رابطه‌ی علت و معلول رو دنبال می‌کنه، ولی همه‌ی حالت‌های همزمان رو شناسایی نمی‌کنه.

Vector clock همزمانی رو تشخیص می‌ده، ولی فراداده‌ش با رشد سیستم بزرگ می‌شه. Hybrid logical clock زمان فیزیکی رو با ترتیب منطقی ترکیب می‌کنه و پیچیده‌تره. لاگ consensus یه ترتیب قوی می‌سازه که نودها روش جمع شدن، ولی هماهنگی و تأخیر هزینه داره.

پس wall-clock برای زمان تقریبی و مشاهده مناسبه. برای هر رویداد حیاتی، ابزار رو با سؤال واقعی و هزینه‌ش انتخاب کنید. همه‌جا یه مکانیزم رو اجباری ندونید.

</div>
-->

---
layout: default
class: sc
section: Tail Latency
---

<div class="sc-kicker">Unpredictable Latency</div>

# The Average Hides the Slow Requests

<div class="sc-lead">Track <b>tail latency</b> — users feel the slow ones.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="840" height="240" rx="16" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" />
    <!-- axes -->
    <line x1="100" y1="220" x2="820" y2="220" stroke="#2a3f5c" stroke-width="2" />
    <line x1="100" y1="220" x2="100" y2="50" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">request latency →</text>
    <!-- bars suggesting a distribution with a long tail -->
    <rect x="130" y="160" width="36" height="60" rx="4" fill="rgba(94,234,212,0.35)" />
    <rect x="175" y="120" width="36" height="100" rx="4" fill="rgba(94,234,212,0.5)" />
    <rect x="220" y="90" width="36" height="130" rx="4" fill="rgba(94,234,212,0.7)" />
    <rect x="265" y="70" width="36" height="150" rx="4" fill="#5eead4" />
    <rect x="310" y="85" width="36" height="135" rx="4" fill="rgba(94,234,212,0.75)" />
    <rect x="355" y="110" width="36" height="110" rx="4" fill="rgba(94,234,212,0.55)" />
    <rect x="400" y="140" width="36" height="80" rx="4" fill="rgba(94,234,212,0.4)" />
    <rect x="445" y="165" width="36" height="55" rx="4" fill="rgba(244,193,74,0.45)" />
    <rect x="490" y="180" width="36" height="40" rx="4" fill="rgba(244,193,74,0.55)" />
    <rect x="535" y="190" width="36" height="30" rx="4" fill="rgba(251,113,133,0.45)" />
    <rect x="580" y="195" width="36" height="25" rx="4" fill="rgba(251,113,133,0.55)" />
    <rect x="625" y="200" width="36" height="20" rx="4" fill="rgba(251,113,133,0.65)" />
    <rect x="670" y="205" width="36" height="15" rx="4" fill="#fb7185" />
    <rect x="715" y="208" width="36" height="12" rx="4" fill="#fb7185" />
    <rect x="760" y="210" width="36" height="10" rx="4" fill="#f87171" />
    <line x1="265" y1="60" x2="265" y2="220" stroke="#f4c14a" stroke-width="1.6" stroke-dasharray="4 4" />
    <text x="265" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">typical</text>
    <text x="700" y="70" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">long tail</text>
    <path d="M620 90 H780" stroke="#fb7185" stroke-width="2" marker-end="url(#none)" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تماس راه‌دور معمولاً خیلی سریعه، ولی گاهی خیلی طول می‌کشه. میانگین، این دمِ طولانی رو پنهان می‌کنه. کاربر و سرویس بالادستی بیشتر همون درخواست‌های کند رو حس می‌کنن. میانگین خوش‌بینانه رو حس نمی‌کنن.

به همین دلیل باید tail latency رو دنبال کنید. فقط میانگین کافی نیست. یک درصد کند می‌تونه تجربه‌ی محصول رو خراب کنه، صف‌ها رو پر کنه، و فشار رو به بقیه‌ی سیستم منتقل کنه. حتی وقتی «به‌طور متوسط» همه چیز خوب به نظر می‌رسه.

توی اسلاید بعدی می‌بینیم چطور fan-out همین ریسک دم رو چند برابر می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Fan-out
---

<div class="sc-kicker">Fan-Out Risk</div>

# One Slow Dependency Can Delay the Whole Request

<div class="sc-lead">1% slow per call → about <b>3.9%</b> chance at least one is slow across four independent calls.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="140" :scale="0.75" label="User" :labelSize="13" />
    <rect x="200" y="100" width="140" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="270" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">API</text>
    <text x="270" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fan-out ×4</text>
    <ScArrow :x1="125" :y1="140" :x2="190" :y2="140" color="#7dd3fc" :width="2.2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="350" :y1="120" :x2="430" :y2="55" color="#5eead4" :width="2" />
    <ScArrow :x1="350" :y1="135" :x2="430" :y2="115" color="#5eead4" :width="2" />
    <ScArrow :x1="350" :y1="150" :x2="430" :y2="175" color="#fb7185" :width="2.4" />
    <ScArrow :x1="350" :y1="165" :x2="430" :y2="235" color="#5eead4" :width="2" />
    <rect x="440" y="25" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="520" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Dep 1 · ok</text>
    <rect x="440" y="90" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="520" y="123" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Dep 2 · ok</text>
    <rect x="440" y="155" width="160" height="55" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="520" y="188" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Dep 3 · slow</text>
    <rect x="440" y="220" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="520" y="253" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Dep 4 · ok</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="650" y="100" width="240" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="140" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Whole request waits</text>
    <text x="770" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one slow path is enough</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Fan-out یعنی یه درخواست کاربر به چند وابستگی شاخه می‌شه و معمولاً باید منتظر همه‌شون بمونه. اگه فقط یکی کند باشه، کل درخواست کند می‌شه.

مثال منبع رو با فرض‌هاش بگید. اگه هر تماس مستقل یک درصد شانس کند بودن داشته باشه، با چهار تماس مستقل شانس اینکه حداقل یکی کند باشه حدود ۳٫۹ درصده. این عدد جادویی نیست. نتیجه‌ی همون فرض استقلاله و همون احتمال یک درصدی.

پیام عملی روشنه. هر وابستگی اضافه روی مسیر بحرانی، شانس برخورد با دمِ کند رو بالا می‌بره. پس fan-out غیرضروری رو کم کنید.

</div>
-->

---
layout: default
class: sc
section: Latency Reliability
---

<div class="sc-kicker">Latency → Reliability</div>

# Waiting Consumes Threads, Connections, Memory, and Queue Space

<div class="sc-lead">Slow dependencies can exhaust the callers that wait on them.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="280" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="rgba(251,113,133,0.4)" />
    <text x="160" y="58" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">PRESSURE BUILDS</text>
    <rect x="50" y="80" width="220" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#fb7185" />
    <text x="160" y="103" text-anchor="middle" fill="#fecaca" style="font-size:12px">waiting threads</text>
    <rect x="50" y="126" width="220" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#fb7185" />
    <text x="160" y="149" text-anchor="middle" fill="#fecaca" style="font-size:12px">open connections</text>
    <rect x="50" y="172" width="220" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#fb7185" />
    <text x="160" y="195" text-anchor="middle" fill="#fecaca" style="font-size:12px">memory · queue capacity</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="320" :y1="140" :x2="380" :y2="140" color="#f4c14a" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="395" y="25" width="500" height="235" rx="16" fill="rgba(52,211,153,0.06)" stroke="rgba(52,211,153,0.35)" />
    <text x="645" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">DEFENSES</text>
    <rect x="420" y="75" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="490" y="108" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Timeouts</text>
    <rect x="575" y="75" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="645" y="108" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Deadlines</text>
    <rect x="730" y="75" width="140" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="800" y="108" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Backpressure</text>
    <rect x="475" y="155" width="160" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="555" y="178" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Circuit breakers</text>
    <text x="555" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:11px">unhealthy deps</text>
    <rect x="655" y="155" width="200" height="55" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="755" y="178" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Less critical-path</text>
    <text x="755" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fan-out</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

علل تأخیر زیادن. شلوغی شبکه، retry بسته، صف شدن، garbage collection و توقف‌های runtime، محدودیت CPU، دیسک یا کوئری کند، کش سرد بعد از راه‌اندازی مجدد، و فاصله‌ی بین مناطق. مشکل فقط «کندی» نیست. تماس‌گیرنده‌ی منتظر، ریسمان، اتصال، حافظه، یا ظرفیت صف رو اشغال می‌کنه.

دفاع‌ها از منبع روشن‌ان. برای هر تماس راه‌دور timeout واقعی بذارید. deadline رو توی تماس‌های تو در تو منتشر کنید. backpressure اعمال کنید. برای وابستگی آشکارا ناسالم از circuit breaker استفاده کنید. fan-out غیرضروری روی مسیر بحرانی رو کم کنید. و دمِ تأخیر رو مانیتور کنید. فقط میانگین رو نگاه نکنید.

تأخیرِ مدیریت‌نشده خیلی زود به مسئله‌ی قابلیت اطمینان تبدیل می‌شه.

</div>
-->

---
layout: default
class: sc
section: Global State
---

<div class="sc-kicker">No Free Global View</div>

# Replicas Can Disagree Temporarily

<div class="sc-lead">Clients may see different values — there is no instant, free, always-correct global state.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="40" width="200" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="180" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">REPLICA A</text>
    <text x="180" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">v = 7</text>
    <ScGlyph kind="user" :x="180" :y="230" :scale="0.55" label="Client 1 reads 7" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="360" y="40" width="200" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">REPLICA B</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">v = 7</text>
    <ScGlyph kind="user" :x="460" :y="230" :scale="0.55" label="Client 2 reads 7" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="640" y="40" width="200" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="740" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">REPLICA C</text>
    <text x="740" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">v = 6</text>
    <text x="740" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lagging</text>
    <ScGlyph kind="user" :x="740" :y="230" :scale="0.55" label="Client 3 reads 6" :labelSize="12" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وضعیت رو می‌شه کپی کرد، پارتیشن کرد، کش کرد، صف کرد، و تکرار کرد. ولی نمای لحظه‌ای، رایگان، و همیشه درست از کل سیستم وجود نداره. هماهنگی یعنی ارتباط و انتظار. تا وقتی پیام‌ها برسن و اعمال بشن، replicaها، کش‌ها، شاردها، یا مناطق می‌تونن مقدارهای متفاوت نشون بدن.

توی دیاگرام دو replica مقدار ۷ رو دارن و سومی هنوز ۶ـه. کلاینت‌های مختلف، بسته به اینکه کدوم کپی رو بخونن، واقعیت متفاوت می‌بینن. این باگ عجیب نیست. نتیجه‌ی طبیعی توزیع وضعیته.

سؤال طراحی اینه که آیا کسب‌وکار این اختلاف موقت رو تحمل می‌کنه یا نه.

</div>
-->

---
layout: default
class: sc
section: State Bugs
---

<div class="sc-kicker">Business Impact</div>

# State Bugs Depend on the Business Rule

<div class="sc-lead">A stale recommendation ≠ a stale bank balance during withdrawal.</div>

<div class="grid grid-cols-5 gap-2 mt-3">
  <div class="sc-card" style="padding: 0.7rem 0.55rem">
    <div class="sc-card-title" style="font-size: 0.85rem; color: #bae6fd">Stale read</div>
    <div class="sc-card-sub">Outdated value from a replica or cache</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.55rem">
    <div class="sc-card-title" style="font-size: 0.85rem; color: #fde68a">Lost update</div>
    <div class="sc-card-sub">Separate read-modify-write races</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.55rem">
    <div class="sc-card-title" style="font-size: 0.85rem; color: #fda4af">Duplicate side effect</div>
    <div class="sc-card-sub">Orders or emails after retries</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.55rem">
    <div class="sc-card-title" style="font-size: 0.85rem; color: #c7d2fe">Conflicting writes</div>
    <div class="sc-card-sub">Regions diverge during a partition</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.55rem">
    <div class="sc-card-title" style="font-size: 0.85rem; color: #e9d5ff">Stale cache</div>
    <div class="sc-card-sub">DB updated; cache not yet</div>
  </div>
</div>

<div class="grid grid-cols-2 gap-3 mt-3">
  <div class="sc-card good" style="padding: 0.75rem 1rem">
    <div class="sc-card-title" style="color: #a7f3d0">Stale recommendation</div>
    <div class="sc-card-sub">Often tolerable for a short window</div>
  </div>
  <div class="sc-card bad" style="padding: 0.75rem 1rem">
    <div class="sc-card-title" style="color: #fecaca">Stale balance on withdrawal</div>
    <div class="sc-card-sub">Can break a hard money invariant</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مشکل‌های وضعیت توزیع‌شده همه‌شون به یه اندازه جدی نیستن. خوندن کهنه، به‌روزرسانی ازدست‌رفته توی read-modify-write جدا، side effect تکراری مثل سفارش یا ایمیل بعد از retry، نوشتن‌های متعارض توی مناطق هنگام partition، و کش کهنه بعد از به‌روزرسانی دیتابیس. همه واقعی‌ان، ولی تأثیر کسب‌وکارشون فرق داره.

یه توصیه‌ی کهنه معمولاً قابل تحمله. موجودی کهنه هنگام برداشت می‌تونه فاجعه باشه. اینجاست که invariant وارد می‌شه. قانونی که نباید شکسته بشه. مثل «مشتری رو دو بار شارژ نکنید» یا «بیش از صندلی‌های موجود نفروشید».

طراحی رو از قانون کسب‌وکار شروع کنید. از ایده‌ی مبهمِ «همه چیز همیشه یکسان باشه» شروع نکنید.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Coordination Cost</div>

# Stronger Guarantees Need More Coordination

<div class="sc-lead">Trade-offs: latency · throughput · availability during failures · operational complexity.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="210" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="230" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PRESERVE CONSISTENCY</text>
    <text x="230" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Reject some operations</text>
    <text x="230" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">during a partition</text>
    <text x="230" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">messages · locks · quorums</text>
    <text x="230" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">transactions · consensus</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="500" y="30" width="380" height="210" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="690" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">STAY AVAILABLE</text>
    <text x="690" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Accept independent ops</text>
    <text x="690" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">reconcile conflicts later</text>
    <text x="690" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">faster · more available</text>
    <text x="690" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">app must tolerate repair</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تضمین قوی‌تر یعنی هماهنگی بیشتر. پیام، انتظار برای replica، انتخاب رهبر، قفل، تراکنش، quorum، یا consensus. هزینه‌ش latency بیشتر، توان عملیاتی کمتر، availability پایین‌تر هنگام شکست، و پیچیدگی عملیاتیه. تضمین ضعیف‌تر می‌تونه سریع‌تر و در دسترس‌تر باشه، ولی برنامه باید ناسازگاری موقت رو تحمل کنه یا بعداً تعمیرش کنه.

هنگام partition، سیستم ممکنه بعضی عملیات رو رد کنه تا سازگاری حفظ بشه، یا عملیات مستقل رو بپذیره و بعداً تعارض رو آشتی بده. هیچ‌کدوم همیشه درست نیست. دفتر پرداخت معمولاً به هماهنگی سخت‌گیرانه‌تر نیاز داره. فید اجتماعی یا نشانگر حضور آنلاین اغلب اختلاف موقت رو می‌پذیره.

انتخاب رو قانون کسب‌وکار تعیین می‌کنه. مد معماری تعیینش نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Fallacies
---

<div class="sc-kicker">Classic Warnings</div>

# The Fallacies of Distributed Computing

<div class="sc-lead">Cloud convenience does not make distributed reasoning free.</div>

<table class="sc-table mt-1" style="font-size: 0.68rem">
<thead>
<tr>
<th style="width: 38%">Assumption</th>
<th style="width: 62%">Reality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fda4af; font-weight:700">The network is reliable</td>
<td>Messages can be lost, delayed, duplicated, or reordered</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Latency is zero</td>
<td>Remote calls take time</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Bandwidth is unlimited</td>
<td>Payloads and fan-out consume network capacity</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">The network is secure</td>
<td>Traffic needs authentication, authorization, and encryption</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Topology never changes</td>
<td>Nodes, routes, and dependencies change</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">There is one administrator</td>
<td>Teams and vendors control different parts</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Moving data is free</td>
<td>It costs money, CPU, and time</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Every network behaves the same</td>
<td>Regions, devices, protocols, and links differ</td>
</tr>
</tbody>
</table>

<!--
<div dir="rtl" lang="fa">

این هشت فرض کلاسیک هنوز هم می‌شکنن. شبکه قابل‌اعتماد نیست. تأخیر صفر نیست. پهنای باند نامحدود نیست. شبکه به‌خودی‌خود امن نیست. توپولوژی ثابت نیست. یه مدیر واحد وجود نداره. جابه‌جایی داده رایگان نیست. و همه‌ی شبکه‌ها یکسان رفتار نمی‌کنن.

ابزارهای ابری ساختن سیستم توزیع‌شده رو آسون‌تر کردن، ولی استدلال درباره‌ش رو آسون نکردن. اگه این فرض‌ها رو خاموش وارد طراحی کنید، با باگ‌هایی روبه‌رو می‌شید که فقط زیر بار، توی partition، یا توی دمِ تأخیر ظاهر می‌شن.

چک‌لیست اسلاید بعدی کمک می‌کنه این فرض‌ها رو با سؤال‌های عملی جایگزین کنید.

</div>
-->

---
layout: default
class: sc
section: Design Questions
---

<div class="sc-kicker">Mental Model Shift</div>

# Change the Questions You Ask

<div class="sc-lead">Identify the invariant that must never break — then design around uncertainty.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="420" height="245" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="250" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800">ASK IN REVIEW</text>
    <text x="70" y="95" fill="#d5e0ee" style="font-size:14px">What if the request is lost?</text>
    <text x="70" y="128" fill="#d5e0ee" style="font-size:14px">What if the response is lost?</text>
    <text x="70" y="161" fill="#d5e0ee" style="font-size:14px">What if the operation runs twice?</text>
    <text x="70" y="194" fill="#d5e0ee" style="font-size:14px">What if state is stale?</text>
    <text x="70" y="227" fill="#d5e0ee" style="font-size:14px">What if a node stops halfway?</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="500" y="60" width="380" height="165" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="120" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Which invariant</text>
    <text x="690" y="150" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">must never break?</text>
    <text x="690" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:13px">anchor every consistency choice</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی مدل تک‌ماشینه اغلب فرض می‌کنیم فراخوانی نتیجه‌ی معلوم داره، وضعیت مشترک یک‌جاست، و ساعت‌ها یکی‌ان. توی سیستم توزیع‌شده باید فرض‌ها رو عوض کنید. تماس راه‌دور ممکنه نتیجه‌ی نامعلوم داشته باشه. وضعیت تکرارشده ممکنه فرق کنه. ساعت‌ها ممکنه اختلاف داشته باشن. شکست ممکنه جزئی باشه. retry می‌تونه side effect رو تکرار کنه. و هماهنگی هزینه‌بره.

تماس راه‌دور رو مثل فراخوانی تابع محلی نبینید. اون رو تعامل با سیستمی مستقل بدونید. تا جای ممکن عملیات رو idempotent کنید، timeout بذارید، لاگ و متریک و trace مفید فراهم کنید، و کار نیمه‌تمام رو قابل بازیابی کنید.

مهم‌تر از اینکه «همه چیز همیشه یکسان باشه»، اینه که کدوم invariant هرگز نباید بشکنه.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Expect Uncertainty

<div class="sc-lead">Make operations safe to retry · coordinate only when the business rule requires it.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="460" cy="130" r="70" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Distributed</text>
    <text x="460" y="148" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">system</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="40" width="160" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="120" y="73" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Timeouts</text>
    <rect x="40" y="120" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="153" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Idempotency</text>
    <rect x="40" y="200" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="233" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Durable state</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="720" y="40" width="160" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="800" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Observability</text>
    <rect x="720" y="120" width="160" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="800" y="153" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">Reconciliation</text>
    <rect x="720" y="200" width="160" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="800" y="225" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Deliberate</text>
    <text x="800" y="243" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">consistency</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <path d="M210 67 H380" stroke="#2a3f5c" stroke-width="1.6" />
    <path d="M210 147 H380" stroke="#2a3f5c" stroke-width="1.6" />
    <path d="M210 227 H390" stroke="#2a3f5c" stroke-width="1.6" />
    <path d="M540 67 H710" stroke="#2a3f5c" stroke-width="1.6" />
    <path d="M540 147 H710" stroke="#2a3f5c" stroke-width="1.6" />
    <path d="M530 227 H710" stroke="#2a3f5c" stroke-width="1.6" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. توزیع می‌تونه مقیاس، availability، latency، ایزوله بودن، مالکیت تیمی، و data residency رو بهتر کنه، ولی فرض‌های ساده‌ی تک‌ماشینه رو حذف می‌کنه. سیستم خوب عدم‌قطعیت رو پنهان نمی‌کنه. اون رو آشکار و قابل مدیریت می‌کنه. با timeout، retry امن، idempotency، وضعیت بادوام، observability، reconciliation، و انتخاب آگاهانه‌ی تضمین سازگاری.

عملیات رو جوری بسازید که تکرارشون امن باشه، و فقط وقتی هماهنگی سنگین بیارید که قانون کسب‌وکار واقعاً اون رو بخواد. انتظارِ عدم‌قطعیت، اولین قدم طراحی درسته.

مرسی که تا آخر همراه بودید. توی جلسه‌های بعد، این غریزه‌ها رو روی الگوهای مشخص‌تر عمیق‌تر می‌کنیم.

</div>
-->
