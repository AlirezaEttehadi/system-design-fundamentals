---
theme: default
title: Circuit Breaker Pattern
info: |
  Circuit Breaker Pattern — System Design Fundamentals, Session 90.
  A Persian-narrated educational video covering cascading failures, limits of
  timeouts and retries, the three breaker states, thresholds and failure
  classification, fallbacks, breaker placement, tuning and monitoring,
  application vs infrastructure implementation, and how circuit breakers work
  with timeouts, retries, and bulkheads.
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
  ogTitle: Circuit Breaker Pattern
  ogDescription: Fail fast when a dependency is unhealthy
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 90</div>
<h1 style="font-size: 2.7rem; line-height: 1.05">Circuit Breaker<br><span style="color:#99f6e4">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Fail fast when a dependency<br>is unhealthy</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="120" width="110" height="80" rx="14" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="75" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order</text>
    <text x="75" y="176" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Service</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="138" :y1="160" :x2="178" :y2="160" color="#f4c14a" :width="2.2" :gap1="2" :gap2="2" />
    <rect x="182" y="105" width="120" height="110" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="242" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Circuit</text>
    <text x="242" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Breaker</text>
    <text x="242" y="188" text-anchor="middle" fill="#93a6bd" style="font-size:11px">wraps calls</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="310" :y1="160" :x2="350" :y2="160" color="#f4c14a" :width="2.2" :gap1="2" :gap2="2" />
    <rect x="354" y="120" width="90" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="399" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Payment</text>
    <text x="399" y="176" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Service</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="55" y="250" width="90" height="36" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="100" y="273" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Closed</text>
    <rect x="175" y="250" width="90" height="36" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="220" y="273" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Open</text>
    <rect x="295" y="250" width="110" height="36" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="350" y="273" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Half-open</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی نودم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوی ⁨Circuit Breaker⁩ است: وقتی یک وابستگی کند یا ناسالم است، چطور تماس‌ها را سریع شکست بدهیم تا فراخواننده پاسخ‌گو بماند.

در سیستم‌های توزیع‌شده، سرویس‌ها به وابستگی‌های دورافتاده تکیه می‌کنند—سرویس پرداخت، پایگاه‌داده، کش، یا ⁨API⁩ شخص‌ثالث. اگر آن وابستگی کند شود یا از کار بیفتد، فراخواننده‌ها ممکن است با نگه‌داشتن نخ‌ها و اتصال‌ها خودشان هم تحت فشار قرار بگیرند.

در حدود دوازده تا پانزده دقیقه‌ی آینده، از خرابی آبشاری شروع می‌کنیم، محدودیت ⁨timeout⁩ و ⁨retry⁩ را می‌بینیم، مدل سه‌حالته‌ی کلید مدار را مرور می‌کنیم، سپس آستانه‌ها، طبقه‌بندی خطا، ⁨fallback⁩، محل قرارگیری، تنظیم و پایش، و رابطه‌ی این الگو با بقیه‌ی الگوهای تاب‌آوری را جمع می‌کنیم. بیایید از مشکل شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Cascade
---

<div class="sc-kicker">Cascading Failure</div>

# A Slow Dependency Can Trigger a Cascading Failure

<div class="sc-lead"><b>30 seconds per call</b> · Threads and connections stay occupied</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="90" width="160" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="110" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Checkout</text>
    <text x="110" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Service</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="200" :y1="140" :x2="270" :y2="140" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" label="calls" :ly="-12" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="280" y="70" width="200" height="140" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="380" y="110" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Order Service</text>
    <text x="380" y="140" text-anchor="middle" fill="#fecaca" style="font-size:13px">Waiting requests pile up</text>
    <text x="380" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">threads · connections held</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="490" :y1="140" :x2="580" :y2="140" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" dashed label="slow" :ly="-12" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="590" y="70" width="300" height="140" rx="14" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2" />
    <text x="740" y="115" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Payment Service</text>
    <text x="740" y="145" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">~30s per call</text>
    <text x="740" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">unresponsive / overloaded</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="460" y="270" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Slowdown spreads upstream — otherwise healthy services suffer</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید سرویس سفارش برای هر خرید به سرویس پرداخت وابسته است. اگر پرداخت کند شود—مثلاً هر تماس حدود سی ثانیه طول بکشد—درخواست‌های سرویس سفارش روی همان تماس‌ها معطل می‌مانند.

نخ‌ها و اتصال‌ها تا پایان انتظار اشغال می‌مانند. ظرفیت سرویس سفارش کم می‌شود، حتی اگر منطق خودش سالم باشد. بعد سرویس تسویه که به سفارش وابسته است هم شروع به کند شدن می‌کند.

این همان خرابی آبشاری است: مشکل یک وابستگی دورافتاده به سرویس‌های بالادستی سالم سرایت می‌کند. اسلاید بعد نشان می‌دهد چرا فقط ⁨timeout⁩ و ⁨retry⁩ کافی نیستند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Timeouts &amp; Retries</div>

# Why Timeouts and Retries Are Not Enough

<div class="sc-lead">Timeout limits one wait · Retry may amplify load</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Timeout</div>
<div class="mt-3 text-base" style="color:#eaf0f8">Limits how long <b>one</b> request waits</div>
<div class="mt-3 text-sm" style="color:#99f6e4; font-family:var(--slidev-font-mono)">100 req/s × 2s ≈ 200 waiting</div>
<div class="mt-2 text-sm muted">Resources stay occupied until expiry</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:1rem 1.1rem; border-color:rgba(251,113,133,0.4)">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Retry</div>
<div class="mt-3 text-base" style="color:#eaf0f8">May amplify load on a sick dependency</div>
<div class="mt-3 text-sm" style="color:#fda4af; font-family:var(--slidev-font-mono)">1 attempt + 3 retries → up to 4× calls</div>
<div class="mt-2 text-sm muted">100 order req/s → up to 400 payment calls/s</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.34s">
    <rect x="40" y="20" width="200" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="140" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Order Service</text>
    <text x="140" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">100 req/s</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="250" :y1="60" :x2="360" :y2="60" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" label="retries ×4" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="370" y="20" width="510" height="80" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="625" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Overloaded Payment Service</text>
    <text x="625" y="78" text-anchor="middle" fill="#fda4af" style="font-size:12px">up to 400 payment calls/s — more pressure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Timeout⁩ مدت انتظار یک درخواست را محدود می‌کند، اما تا لحظه‌ی انقضا هنوز منابع اشغال‌اند. در مثال منبع، اگر صد درخواست سفارش در ثانیه با ⁨timeout⁩ دو ثانیه به پرداخت بروند، تقریباً دویست درخواست ممکن است هم‌زمان منتظر سرویس پرداختِ بی‌پاسخ باشند.

⁨Retry⁩ می‌تواند بار را چند برابر کند. یک تلاش اولیه به‌علاوه‌ی سه تلاش مجدد یعنی تا چهار برابر تماس. همان صد درخواست سفارش در ثانیه می‌تواند تا چهارصد تماس پرداخت در ثانیه بسازد—دقیقاً وقتی وابستگی از قبل تحت فشار است.

پس به سازوکاری نیاز داریم که وقتی وابستگی بعید است پاسخ بدهد، اصلاً تماس را شروع نکند. اینجاست که ⁨Circuit Breaker⁩ وارد می‌شود.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Definition</div>

# What Is a Circuit Breaker?

<div class="sc-lead">Wrap · Monitor · Open on threshold · Fail fast · Test recovery</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="280" height="220" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="170" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Electrical analogy</text>
    <path d="M90 140 H130 M130 120 V160 M150 120 V160 M170 140 H210" stroke="#5eead4" stroke-width="3" fill="none" stroke-linecap="round" />
    <circle cx="130" cy="140" r="6" fill="#5eead4" />
    <circle cx="150" cy="140" r="6" fill="#5eead4" />
    <text x="170" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Trip to protect the circuit</text>
    <text x="170" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Stop overload · allow recovery</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="340" y="40" width="550" height="220" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" />
    <text x="615" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">In distributed systems</text>
    <rect x="370" y="110" width="110" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="425" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order</text>
    <ScArrow :x1="490" :y1="145" :x2="540" :y2="145" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="545" y="100" width="130" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="610" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Breaker</text>
    <text x="610" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">monitor outcomes</text>
    <ScArrow :x1="685" :y1="145" :x2="735" :y2="145" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="740" y="110" width="120" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="800" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Payment</text>
  </g>
</svg>

<div class="sc-chips mt-1" style="justify-content:center">
<span class="sc-chip teal">Services</span>
<span class="sc-chip gold">Databases</span>
<span class="sc-chip">Caches</span>
<span class="sc-chip bad">Third-party APIs</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Circuit Breaker⁩ تماس‌ها به یک وابستگی را می‌پیچد، نتیجه‌ها را پایش می‌کند، و وقتی شکست‌ها یا تماس‌های کند از آستانه رد شوند، موقتاً تماس‌های جدید را متوقف می‌کند. در حالت باز، تماس‌ها سریع شکست می‌خورند—بدون رفتن به شبکه—تا فراخواننده فرصت پاسخ‌گویی داشته باشد و وابستگی فرصت بازیابی.

ایده شبیه کلید برق خانه است: وقتی جریان خطرناک می‌شود، مدار قطع می‌شود تا آسیب بیشتر نرسد. این الگو را می‌توان برای تماس با سرویس‌ها، پایگاه‌داده‌ها، کش‌ها، و ⁨API⁩های شخص‌ثالث به‌کار برد.

وقتی بریکر باز است، فراخواننده می‌تواند خطای واضح برگرداند یا یک ⁨fallback⁩ مناسب انتخاب کند. اسلاید بعد سه حالت اصلی را معرفی می‌کند.

</div>
-->

---
layout: default
class: sc
section: States
---

<div class="sc-kicker">Three States</div>

# Closed → Open → Half-open

<div class="sc-lead">Pass and monitor · Block and fail fast · Allow limited trial calls</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="220" height="140" rx="16" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="150" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Closed</text>
    <text x="150" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Pass and monitor</text>
    <text x="150" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">record outcomes</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="270" :y1="100" :x2="350" :y2="100" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" label="Threshold crossed" :ly="-14" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="360" y="50" width="220" height="140" rx="16" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2.2" />
    <text x="470" y="100" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">Open</text>
    <text x="470" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Block and fail fast</text>
    <text x="470" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no network call</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="590" :y1="100" :x2="670" :y2="100" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" label="Wait period ends" :ly="-14" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="680" y="50" width="210" height="140" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="785" y="100" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Half-open</text>
    <text x="785" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Limited trial calls</text>
    <text x="785" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">probe recovery</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <path d="M785 195 V230 H150 V190" stroke="#34d399" stroke-width="2" fill="none" stroke-dasharray="6 5" marker-end="url(#cb-arrow-g)" />
    <text x="470" y="255" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Trials succeed → Closed</text>
    <path d="M785 195 V215 H470 V190" stroke="#fb7185" stroke-width="2" fill="none" stroke-dasharray="6 5" />
    <text x="630" y="210" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Trials fail → Open again</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه حالت اصلی داریم. در حالت ⁨Closed⁩ تماس‌ها عبور می‌کنند و بریکر نتیجه‌ها را ثبت می‌کند. وقتی آستانه رد شود، به ⁨Open⁩ می‌رود: تماس‌های جدید مسدود می‌شوند و بدون تماس شبکه‌ای سریع شکست می‌خورند.

بعد از یک دوره‌ی انتظار، بریکر وارد ⁨Half-open⁩ می‌شود و تعداد محدودی تماس آزمایشی اجازه می‌دهد تا ببیند وابستگی بازیابی شده یا نه. اگر آزمایش‌ها موفق باشند، دوباره ⁨Closed⁩ می‌شود؛ اگر شکست بخورند، دوباره ⁨Open⁩ می‌شود و صبر می‌کند.

در اسلایدهای بعد هر حالت را جداگانه باز می‌کنیم—اول از ⁨Closed⁩ شروع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Closed
---

<div class="sc-kicker">State · Closed</div>

# Closed: Pass Requests and Observe

<div class="sc-lead"><b>Requests pass through</b> · Record successes, failures, and timeouts · Sliding window</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="140" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="100" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Caller</text>
    <text x="100" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new request</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="180" :y1="85" :x2="250" :y2="85" color="#34d399" :width="2.2" :gap1="2" :gap2="2" flow />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="255" y="30" width="160" height="110" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="335" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Closed</text>
    <text x="335" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">pass through</text>
    <text x="335" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:11px">record outcome</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="425" :y1="85" :x2="500" :y2="85" color="#34d399" :width="2.2" :gap1="2" :gap2="2" flow />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="510" y="40" width="140" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="580" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Dependency</text>
    <text x="580" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">handles call</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="680" y="30" width="210" height="220" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" />
    <text x="785" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Sliding window</text>
    <rect x="705" y="80" width="160" height="36" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="785" y="103" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">✓ success</text>
    <rect x="705" y="128" width="160" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="785" y="151" text-anchor="middle" fill="#fda4af" style="font-size:12px">✗ failure / timeout</text>
    <rect x="705" y="176" width="160" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="785" y="199" text-anchor="middle" fill="#fde68a" style="font-size:12px">slow success</text>
    <text x="785" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">last N calls or N seconds</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="335" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Count-based → steady traffic</text>
    <text x="335" y="230" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Time-based → varying traffic</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بریکر معمولاً از حالت ⁨Closed⁩ شروع می‌کند: درخواست‌ها عبور می‌کنند و موفقیت، شکست، و ⁨timeout⁩ ثبت می‌شوند. این نتایج معمولاً در یک پنجره‌ی لغزان نگه داشته می‌شوند.

پنجره‌ی مبتنی بر تعداد آخرین ⁨N⁩ تماس را نگه می‌دارد و برای ترافیک پایدار مناسب است. پنجره‌ی مبتنی بر زمان تماس‌های ⁨N⁩ ثانیه‌ی اخیر را نگه می‌دارد و وقتی ترافیک در طول زمان تغییر می‌کند می‌تواند مفیدتر باشد.

تا وقتی نرخ شکست یا کندی از آستانه رد نشود، ترافیک عادی ادامه دارد. اسلاید بعد می‌گوید چه چیزی بریکر را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Threshold
---

<div class="sc-kicker">Opening Rules</div>

# When the Breaker Opens

<div class="sc-lead"><b>Example settings — not universal defaults</b> · Tune to dependency and traffic</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.05rem">Example thresholds</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">50% failure rate</div>
<div class="mt-1 text-sm" style="color:#eaf0f8">Minimum 20 calls before rate</div>
<div class="mt-1 text-sm" style="color:#eaf0f8">Slow call &gt; 2s · 50% slow-call rate</div>
<div class="mt-1 text-sm" style="color:#eaf0f8">30s open wait · 5 half-open trials</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem; border-color:rgba(251,113,133,0.35)">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Example · last 100 calls</div>
<div class="mt-3 text-center" style="font-size:1.6rem; color:#fecaca; font-weight:800; font-family:var(--slidev-font-mono)">60 / 100 failed</div>
<div class="mt-2 text-center text-sm" style="color:#fda4af">60% &gt; 50% threshold → Open</div>
<div class="mt-3 text-sm muted">Minimum call count avoids quiet-period noise</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Slow success still counts unhealthy</span>
<span class="sc-chip teal">Illustrative values only</span>
</div>

<!--
<div dir="rtl" lang="fa">

بریکر وقتی آستانه‌ی پیکربندی‌شده رد شود باز می‌شود. اعدادی که می‌بینید مثال‌های منبع‌اند، نه پیش‌فرض‌های جهانی: نرخ شکست پنجاه درصد، حداقل بیست تماس قبل از محاسبه‌ی نرخ، تماس کند بیشتر از دو ثانیه، نرخ تماس کند پنجاه درصد، انتظار سی‌ثانیه‌ای در حالت باز، و پنج تماس آزمایشی در ⁨Half-open⁩.

حداقل تعداد تماس مهم است تا در دوره‌ی خلوت، نمونه‌ی کوچک نرخ شکست غیرقابل‌اعتماد نسازد. و یک درخواست موفقِ کند هم می‌تواند ناسالم شمرده شود—چون انتظار طولانی هنوز منابع را اشغال می‌کند.

این مقادیر باید برای هر وابستگی و الگوی ترافیک تنظیم شوند. حالا ببینیم در حالت ⁨Open⁩ چه اتفاقی می‌افتد.

</div>
-->

---
layout: default
class: sc
section: Open
---

<div class="sc-kicker">State · Open</div>

# Open: Reject Calls Without a Network Request

<div class="sc-lead"><b>Fail fast</b> · No call to the dependency · Protect caller · Give recovery time</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="160" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="120" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order Service</text>
    <text x="120" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new payment request</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="210" :y1="130" :x2="300" :y2="130" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="310" y="55" width="220" height="150" rx="14" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2.2" />
    <text x="420" y="100" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">OPEN</text>
    <text x="420" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Reject · fail fast</text>
    <text x="420" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">configured wait period</text>
    <text x="420" y="182" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">e.g. 30 seconds</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <path d="M540 130 H620" stroke="#6d829b" stroke-width="2" stroke-dasharray="6 5" />
    <ScArrow :x1="600" :y1="115" :x2="640" :y2="95" color="#fb7185" :width="2.4" />
    <ScArrow :x1="600" :y1="145" :x2="640" :y2="165" color="#fb7185" :width="2.4" />
    <text x="580" y="210" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">blocked</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="660" y="80" width="220" height="100" rx="14" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="7 5" />
    <text x="770" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:14px" font-weight="700">Payment Service</text>
    <text x="770" y="148" text-anchor="middle" fill="#6d829b" style="font-size:12px">no new call arrives</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در حالت ⁨Open⁩ بریکر تماس جدید را بدون درخواست شبکه رد می‌کند. شکست سریع یعنی نخ و اتصال فراخواننده برای انتظار بیهوده هدر نمی‌رود، و ترافیک اضافه به وابستگیِ ازقبل پرفشار هم نمی‌رسد.

بریکر برای یک دوره‌ی انتظار پیکربندی‌شده—در مثال منبع سی ثانیه—باز می‌ماند. در این فاصله فراخواننده می‌تواند خطا برگرداند یا ⁨fallback⁩ اجرا کند، و وابستگی فرصت بازیابی دارد.

بعد از پایان انتظار، بریکر همه‌ی ترافیک را یک‌جا برنمی‌گرداند. اسلاید بعد حالت ⁨Half-open⁩ را توضیح می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Half-open
---

<div class="sc-kicker">State · Half-open</div>

# Half-open: Test Carefully

<div class="sc-lead"><b>Allow a small number of trial calls</b> · Success → Closed · Failure → Open again</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="260" height="210" rx="14" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" />
    <text x="170" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Full traffic held back</text>
    <rect x="70" y="100" width="90" height="50" rx="10" fill="rgba(165,180,252,0.1)" stroke="#6d829b" stroke-dasharray="5 4" />
    <text x="115" y="130" text-anchor="middle" fill="#6d829b" style="font-size:12px">req</text>
    <rect x="175" y="100" width="90" height="50" rx="10" fill="rgba(165,180,252,0.1)" stroke="#6d829b" stroke-dasharray="5 4" />
    <text x="220" y="130" text-anchor="middle" fill="#6d829b" style="font-size:12px">req</text>
    <rect x="70" y="165" width="90" height="50" rx="10" fill="rgba(165,180,252,0.1)" stroke="#6d829b" stroke-dasharray="5 4" />
    <text x="115" y="195" text-anchor="middle" fill="#6d829b" style="font-size:12px">req</text>
    <rect x="175" y="165" width="90" height="50" rx="10" fill="rgba(165,180,252,0.1)" stroke="#6d829b" stroke-dasharray="5 4" />
    <text x="220" y="195" text-anchor="middle" fill="#6d829b" style="font-size:12px">req</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="340" y="70" width="200" height="150" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="440" y="120" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Half-open</text>
    <text x="440" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">e.g. 5 trial calls</text>
    <text x="440" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:12px">probe only</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="550" :y1="145" :x2="630" :y2="145" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" flow label="trials" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="640" y="70" width="240" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="760" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Dependency</text>
    <text x="760" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Success → Closed</text>
    <text x="760" y="178" text-anchor="middle" fill="#fda4af" style="font-size:13px">Failure → Open again</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بعد از دوره‌ی انتظار، بریکر بلافاصله همه‌ی ترافیک را برنمی‌گرداند. در ⁨Half-open⁩ فقط تعداد محدودی تماس آزمایشی—مثلاً پنج تا—اجازه می‌یابند تا سلامت وابستگی را بسنجند؛ بقیه‌ی ترافیک هنوز عقب نگه داشته می‌شود.

اگر آزمایش‌ها موفق باشند، بریکر ⁨Closed⁩ می‌شود و ترافیک عادی ازسرگرفته می‌شود. اگر شکست بخورند، دوباره ⁨Open⁩ می‌شود و قبل از آزمایش بعدی دوباره صبر می‌کند.

این کار جلوی هجوم ناگهانی به سرویسی را می‌گیرد که هنوز در حال بازیابی است. حالا مهم است بدانیم کدام نتیجه‌ها اصلاً «شکست وابستگی» شمرده می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Failure Classification</div>

# Decide What Counts as a Failure

<div class="sc-lead">Count dependency health signals — not bad requests or business outcomes</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Usually count</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Timeout</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Connection refused / reset</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">HTTP 500 / 502 / 503 / 504</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Often HTTP 429 — back off</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Usually do not count</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">HTTP 400 / 404</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">HTTP 401 / 403</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Business validation result</div>
<div class="mt-2 text-sm muted">e.g. declined card — service is working</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

طبقه‌بندی شکست مهم است. معمولاً ⁨timeout⁩، رد یا قطع اتصال، و خطاهای سرور مثل ⁨HTTP 500⁩، ⁨502⁩، ⁨503⁩ و ⁨504⁩ را می‌شماریم. ⁨HTTP 429⁩ را هم اغلب می‌شماریم، چون از فراخواننده می‌خواهد عقب بنشیند.

در مقابل، معمولاً ⁨HTTP 400⁩، ⁨404⁩، ⁨401⁩ یا ⁨403⁩ را شکست وابستگی نمی‌شماریم؛ این‌ها معمولاً درخواست بد یا مشکل احراز هویت/مجوز هستند. نتیجه‌ی اعتبارسنجی کسب‌وکار مثل رد شدن کارت هم، وقتی سرویس درست کار می‌کند، نباید بریکر را برای یک وابستگی سالم غلط بیاندازد.

اگر این مرز اشتباه باشد، بریکر یا دیر واکنش می‌دهد یا بی‌خودی باز می‌شود. اسلاید بعد سراغ ⁨fallback⁩ می‌رود.

</div>
-->

---
layout: default
class: sc
section: Fallback
---

<div class="sc-kicker">Fallbacks</div>

# Fallbacks: Preserve Useful Behavior

<div class="sc-lead">Choose a fallback that fits the operation</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
<div class="sc-card sc-in" style="--d:.1s; padding:0.95rem 1.05rem; border-color:rgba(94,234,212,0.35)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Read / optional features</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Cached data</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Default / popular data</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Omit optional section</div>
<div class="mt-2 text-sm muted">Risk: stale or less relevant results</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:0.95rem 1.05rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Writes / payments</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Save order as pending</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Clear error to the user</div>
<div class="mt-2 text-sm muted">Do not pretend a payment succeeded</div>
<div class="mt-2 text-sm muted">Pending steps must be safe to retry</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Keep fallbacks simple and reliable</span>
<span class="sc-chip bad">Do not lean on another fragile service</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Fallback⁩ به فراخواننده اجازه می‌دهد وقتی بریکر باز است همچنان رفتار مفیدی نشان دهد—اما انتخاب به عملیات بستگی دارد.

برای توصیه‌ها یا بخش‌های اختیاری، داده‌ی کش‌شده، داده‌ی پیش‌فرض، یا حذف بخش می‌تواند مناسب باشد؛ با این ریسک که نتیجه کهنه یا کم‌ربط باشد. برای بعضی جریان‌های پرداخت، ذخیره کردن سفارش به‌صورت درانتظار می‌تواند کار کند، به شرطی که مرحله‌ی بعدی برای تلاش مجدد امن باشد.

برای نوشتن‌های مهم مثل پرداخت، خطای واضح اغلب امن‌تر از تظاهر به موفقیت است. و ⁨fallback⁩ باید ساده و قابل‌اعتماد باشد؛ تکیه به سرویس شکننده‌ی دیگر ممکن است خود ⁨fallback⁩ را هم از کار بیندازد.

</div>
-->

---
layout: default
class: sc
section: Timeline
---

<div class="sc-kicker">Recovery Timeline</div>

# End-to-End Recovery Timeline

<div class="sc-lead">Healthy → Overloaded → Open → Trial fails → Wait → Trials succeed → Closed</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="115" height="100" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="77" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Healthy</text>
    <text x="77" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Closed</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="140" :y1="90" :x2="170" :y2="90" color="#6d829b" :width="1.8" :gap1="2" :gap2="2" />
    <rect x="175" y="40" width="115" height="100" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
    <text x="232" y="75" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Overloaded</text>
    <text x="232" y="98" text-anchor="middle" fill="#fda4af" style="font-size:11px">&gt;50% fail</text>
    <text x="232" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">DB pressure</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="295" :y1="90" :x2="325" :y2="90" color="#6d829b" :width="1.8" :gap1="2" :gap2="2" />
    <rect x="330" y="40" width="115" height="100" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="387" y="75" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="800">Open 30s</text>
    <text x="387" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">fail fast</text>
    <text x="387" y="120" text-anchor="middle" fill="#fde68a" style="font-size:11px">orders pending</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="450" :y1="90" :x2="480" :y2="90" color="#6d829b" :width="1.8" :gap1="2" :gap2="2" />
    <rect x="485" y="40" width="115" height="100" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="542" y="75" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">5 trials</text>
    <text x="542" y="98" text-anchor="middle" fill="#fda4af" style="font-size:11px">fail → reopen</text>
    <text x="542" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still recovering</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="605" :y1="90" :x2="635" :y2="90" color="#6d829b" :width="1.8" :gap1="2" :gap2="2" />
    <rect x="640" y="40" width="115" height="100" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="697" y="80" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="800">Wait again</text>
    <text x="697" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">30s open</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="760" :y1="90" :x2="790" :y2="90" color="#6d829b" :width="1.8" :gap1="2" :gap2="2" />
    <rect x="795" y="40" width="105" height="100" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="847" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">5 succeed</text>
    <text x="847" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">→ Closed</text>
    <text x="847" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">process pending</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="80" y="190" width="760" height="80" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" />
    <text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">While open: payment calls fail fast · new orders marked pending</text>
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Failed half-open test returns to Open — do not flood a recovering service</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خط زمان مثال منبع این‌طور است: پرداخت سالم است و بریکر ⁨Closed⁩. پایگاه‌داده پرداخت اشباع می‌شود و نرخ شکست از پنجاه درصد رد می‌شود. بریکر سی ثانیه ⁨Open⁩ می‌ماند؛ تماس‌ها سریع شکست می‌خورند و سفارش‌های جدید به‌صورت درانتظار علامت می‌خورند.

پنج تماس آزمایشی شکست می‌خورند، پس بریکر دوباره باز می‌شود. بعد از یک انتظار دیگر، پنج آزمایش موفق می‌شوند، بریکر ⁨Closed⁩ می‌شود، و سفارش‌های درانتظار قابل پردازش می‌شوند.

یک آزمایش ناموفق در ⁨Half-open⁩ باید بریکر را به ⁨Open⁩ برگرداند؛ وگرنه سرویسِ در حال بازیابی زیر ترافیک کامل له می‌شود. اسلاید بعد محل درست قرار دادن بریکرها را می‌گوید.

</div>
-->

---
layout: default
class: sc
section: Scope
---

<div class="sc-kicker">Placement</div>

# Place Breakers Around the Right Dependency

<div class="sc-lead"><b>Separate breaker per dependency</b> · Endpoint isolation · Usually per caller instance</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="80" width="160" height="120" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="110" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order Service</text>
    <text x="110" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">caller instance</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="200" :y1="100" :x2="300" :y2="70" color="#fb7185" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="200" :y1="140" :x2="300" :y2="140" color="#34d399" :width="2" :gap1="4" :gap2="4" />
    <ScArrow :x1="200" :y1="180" :x2="300" :y2="210" color="#34d399" :width="2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="310" y="20" width="200" height="70" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="410" y="50" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Payment · OPEN</text>
    <text x="410" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">charge / refund breakers</text>
    <rect x="310" y="105" width="200" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="410" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Inventory · Closed</text>
    <text x="410" y="157" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still callable</text>
    <rect x="310" y="190" width="200" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="410" y="220" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Shipping · Closed</text>
    <text x="410" y="242" text-anchor="middle" fill="#93a6bd" style="font-size:11px">unaffected</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="560" y="70" width="330" height="160" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" />
    <text x="725" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Scope tips</text>
    <text x="725" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px"><tspan font-family="var(--slidev-font-mono)">payment-charge</tspan> · <tspan font-family="var(--slidev-font-mono)">payment-refund</tspan></text>
    <text x="725" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">One failing dependency must not</text>
    <text x="725" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">block calls to another</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بریکرها باید دور یک وابستگی مشخص باشند. اگر سرویس سفارش به پرداخت، موجودی، و ارسال تماس می‌گیرد، معمولاً باید سه بریکر جدا داشته باشد تا خرابی یکی تماس‌های دیگری را مسدود نکند.

تیم‌ها گاهی برای ⁨endpoint⁩هایی مثل ⁨payment-charge⁩ و ⁨payment-refund⁩ هم بریکر جدا می‌گذارند. و معمولاً هر نمونه‌ی فراخواننده وضعیت بریکر خودش را نگه می‌دارد؛ بنابراین نمونه‌ها ممکن است در زمان‌های کمی متفاوت تغییر حالت بدهند.

اسلاید بعد به تنظیم آستانه‌ها و پایش می‌پردازد.

</div>
-->

---
layout: default
class: sc
section: Tuning
---

<div class="sc-kicker">Tuning &amp; Monitoring</div>

# Tune and Monitor

<div class="sc-lead">Sensitivity · Wait duration · Low traffic · Observability</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Threshold &amp; wait trade-offs</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Too sensitive → flapping</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Too loose → late reaction</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Wait too short → test too early</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Wait too long → prolonged fallback</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:0.9rem 1rem; border-color:rgba(125,211,252,0.35)">
<div class="sc-card-title" style="color:#bae6fd; font-size:1.1rem">Monitor</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">State changes</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Failure / slow-call rates</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Rejected calls</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Fallbacks</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Low traffic: time window + minimum calls</span>
<span class="sc-chip teal">Alert if important breaker stays open</span>
</div>

<!--
<div dir="rtl" lang="fa">

اگر آستانه خیلی حساس باشد، بریکر بی‌خودی باز می‌شود و مدام بین حالت‌ها نوسان می‌کند—همان ⁨flapping⁩. اگر خیلی شل باشد، دیر واکنش می‌دهد. انتظار کوتاه ممکن است وابستگیِ هنوز در حال بازیابی را آزمایش کند؛ انتظار طولانی کاربران را بعد از بازیابی روی ⁨fallback⁩ نگه می‌دارد.

سرویس‌های کم‌ترافیک نیاز به دقت دارند: نمونه‌ی کوچک نرخ را غیرقابل‌اعتماد می‌کند؛ پنجره‌ی زمانی و حداقل تعداد تماس معقول کمک می‌کند.

پایش باید تغییر حالت، نرخ شکست و تماس کند، تماس‌های ردشده، و ⁨fallback⁩ها را پوشش دهد. تیم‌ها معمولاً تغییر حالت را لاگ می‌کنند و اگر بریکر مهمی زیاد باز بماند هشدار می‌دهند؛ فوریت هشدار به اهمیت وابستگی بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Impl
---

<div class="sc-kicker">Implementation</div>

# Application Library or Infrastructure Proxy?

<div class="sc-lead">Business-aware fallbacks vs consistent external policy</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Application library</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Wraps outgoing calls in code</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Business-aware fallbacks</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Requires code changes</div>
<div class="mt-3 text-sm muted">Examples: Resilience4j · Polly</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:1rem 1.1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.1rem">Service mesh / proxy</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Consistent policy across services</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">No app-code wrapping</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Cannot choose business fallbacks</div>
<div class="mt-3 text-sm muted">Istio outlier detection · Envoy CB</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Popularized by Michael Nygard · Release It!</span>
<span class="sc-chip">Hystrix: historical · not actively developed</span>
</div>

<!--
<div dir="rtl" lang="fa">

پیاده‌سازی می‌تواند در کد برنامه با کتابخانه باشد، یا در زیرساخت مثل ⁨service mesh⁩ و پراکسی کنار سرویس. کتابخانه‌ی برنامه تماس خروجی را می‌پیچد و اجازه می‌دهد ⁨fallback⁩ آگاه از کسب‌وکار انتخاب شود—مثل علامت‌گذاری سفارش به‌صورت درانتظار. نمونه‌ها: ⁨Resilience4j⁩ برای جاوا و ⁨Polly⁩ برای ⁨.NET⁩.

حفاظت سطح زیرساخت را می‌توان بدون تغییر کد برنامه یکدست روی سرویس‌ها اعمال کرد. منبع به تشخیص نمونه‌ی ناسالم در ⁨Istio⁩ اشاره می‌کند که نمونه‌ی ناسالم را موقتاً از استخر ⁨load balancing⁩ حذف می‌کند. اما پراکسی عملیات کسب‌وکار را نمی‌فهمد و نمی‌تواند تصمیم بگیرد سفارش را درانتظار بگذارد یا کدام توصیه را نشان دهد.

بعضی سیستم‌ها حفاظت زیرساخت را با بریکر و ⁨fallback⁩ سطح برنامه ترکیب می‌کنند. ⁨Netflix Hystrix⁩ در رواج الگو در میکروسرویس‌ها نقش داشت، اما دیگر فعال توسعه داده نمی‌شود؛ پروژه‌های جاوای جدید معمولاً ⁨Resilience4j⁩ را به‌کار می‌برند.

</div>
-->

---
layout: default
class: sc
section: Together
---

<div class="sc-kicker">Resilience Toolbox</div>

# Circuit Breaker, Timeout, Retry, and Bulkhead

<div class="sc-lead">Different questions — complementary protections</div>

<table class="sc-table flat mt-2" style="font-size:0.95rem">
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Question it answers</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="up">Timeout</td>
      <td>How long to wait for one attempt?</td>
    </tr>
    <tr>
      <td class="out">Retry</td>
      <td>Should this attempt be tried again?</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Circuit breaker</td>
      <td>Should we call this dependency now?</td>
    </tr>
    <tr>
      <td style="color:#c7d2fe">Bulkhead</td>
      <td>How much caller capacity can it use?</td>
    </tr>
  </tbody>
</table>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Always set a timeout</span>
<span class="sc-chip bad">Stop retries when open</span>
<span class="sc-chip teal">Limit retries · random delay</span>
<span class="sc-chip">Bulkhead caps concurrency</span>
</div>

<!--
<div dir="rtl" lang="fa">

این الگوها مسائل متفاوتی را حل می‌کنند و مکمل هم هستند. ⁨Timeout⁩ می‌پرسد برای یک تلاش چقدر صبر کنیم. ⁨Retry⁩ می‌پرسد بعد از یک شکست کوتاه‌عمر دوباره تلاش کنیم یا نه. ⁨Circuit Breaker⁩ می‌پرسد اصلاً الان به این وابستگی زنگ بزنیم یا نه. ⁨Bulkhead⁩ محدود می‌کند وابستگی چقدر از ظرفیت فراخواننده را مصرف کند.

همیشه ⁨timeout⁩ بگذارید: وقتی بریکر ⁨Closed⁩ است تماس‌ها هنوز عبور می‌کنند؛ بدون ⁨timeout⁩ ممکن است مدت‌ها بلاک شوند قبل از آنکه بریکر شکست کافی برای واکنش جمع کند. وقتی بریکر ⁨Open⁩ است، ⁨retry⁩ را متوقف کنید. تعداد ⁨retry⁩ را محدود کنید و بین آن‌ها تأخیر تصادفی بگذارید. و ⁨bulkhead⁩ می‌تواند هم‌زمانی را محدود کند تا وقتی بریکر هنوز در حال جمع‌کردن شکست برای باز شدن است، ظرفیت فراخواننده تمام نشود.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">When It Helps</div>

# When Circuit Breakers Are a Good Fit

<div class="sc-lead">Synchronous dependency calls · High failure impact · Useful fallback</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Strong fit</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Synchronous calls</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Third-party APIs</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Payment providers</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Heavily loaded internal services</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Useful fallback available</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:1.05rem 1.15rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Why it helps</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Caller stays responsive</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Dependency gets breathing room</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Fallback keeps partial value</div>
<div class="mt-2 text-sm muted">Especially powerful with a clear fallback</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Circuit Breaker⁩ بیشتر برای تماس‌های همزمان به سرویس‌ها، ⁨API⁩های شخص‌ثالث، ارائه‌دهندگان پرداخت، و سرویس‌های داخلی پربار مفید است—به‌ویژه وقتی ⁨fallback⁩ مفیدی وجود دارد.

در این موقعیت‌ها، شکست سریع جلوی اشغال منابع فراخواننده را می‌گیرد و به وابستگی فرصت بازیابی می‌دهد. اگر ⁨fallback⁩ خوبی داشته باشید—مثل داده‌ی کش‌شده برای توصیه یا سفارش درانتظار برای بعضی جریان‌های پرداخت—کاربر همچنان ارزش جزئی می‌بیند.

اسلاید بعد محدودیت الگو را نشان می‌دهد، از جمله ارتباط ناهمزمان از طریق صف پیام.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Limits</div>

# Asynchronous Messaging and the Pattern’s Limits

<div class="sc-lead">A circuit breaker limits impact — it does not fix the dependency</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="420" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="240" y="65" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Synchronous path</text>
    <rect x="60" y="95" width="100" height="60" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="110" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Caller</text>
    <ScArrow :x1="170" :y1="125" :x2="230" :y2="125" color="#fb7185" :width="2" :gap1="2" :gap2="2" />
    <rect x="235" y="95" width="90" height="60" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="280" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Breaker</text>
    <ScArrow :x1="335" :y1="125" :x2="385" :y2="125" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="390" y="95" width="40" height="60" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="240" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Caller waits on the dependency</text>
    <text x="240" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Breaker contains the blast radius</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="480" y="30" width="410" height="220" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="685" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Async · message queue</text>
    <rect x="510" y="100" width="90" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="555" y="132" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Producer</text>
    <ScArrow :x1="610" :y1="127" :x2="660" :y2="127" color="#d8b4fe" :width="2" :gap1="2" :gap2="2" />
    <rect x="665" y="100" width="70" height="55" rx="10" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="700" y="132" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Queue</text>
    <ScArrow :x1="745" :y1="127" :x2="790" :y2="127" color="#d8b4fe" :width="2" :gap1="2" :gap2="2" />
    <rect x="795" y="100" width="70" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="830" y="132" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Consumer</text>
    <text x="685" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Queue already separates sides</text>
    <text x="685" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Retries + backoff + DLQ often fit better</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک نکته‌ی کلیدی: ⁨Circuit Breaker⁩ وابستگیِ خراب را درست نمی‌کند؛ فقط اثر خرابی را محدود می‌کند تا وابستگی فرصت بازیابی داشته باشد.

برای ارتباط ناهمزمان از طریق صف پیام، بریکر سنتی اغلب کمتر مفید است. صف خودش تولیدکننده و مصرف‌کننده را جدا می‌کند و می‌تواند پیام‌ها را نگه دارد وقتی مصرف‌کننده در دسترس نیست. مصرف‌کننده‌ها معمولاً به ⁨retry⁩ با ⁨backoff⁩ و صف پیام‌های مرده متکی‌اند.

پس الگو را جایی به‌کار ببرید که تماس همزمان واقعاً ظرفیت فراخواننده را گروگان می‌گیرد. اسلاید بعد یک چک‌لیست عملی کوتاه است.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Checklist</div>

# A Compact Operating Checklist

<div class="sc-lead">Configuration · Behavior · Monitoring — no universal defaults</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.05rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Configure</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Define counted failures</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Set thresholds</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Set minimum calls</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:1rem 1.05rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Behave</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Choose a useful fallback</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Scope per dependency</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Keep fallbacks simple</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding:1rem 1.05rem; border-color:rgba(125,211,252,0.4)">
<div class="sc-card-title" style="color:#bae6fd; font-size:1.1rem">Watch</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Monitor state changes</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Track rejected calls</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Alert on long open</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع عملیاتی کوتاه این است: مشخص کنید کدام شکست‌ها شمرده می‌شوند؛ آستانه‌ها و حداقل تعداد تماس را برای همان وابستگی تنظیم کنید؛ ⁨fallback⁩ مفید انتخاب کنید؛ بریکر را per-dependency محدود کنید؛ و تغییر حالت و تماس‌های ردشده را پایش کنید.

این‌ها همان ملاحظاتی‌اند که در این جلسه دیدیم—نه قوانین پیاده‌سازی جدید، و نه این‌که اعداد مثال منبع پیش‌فرض جهانی باشند. هر وابستگی ترافیک، اهمیت، و گزینه‌ی ⁨fallback⁩ خودش را دارد.

اسلاید آخر ارزش الگو و سؤال پایانی را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing</div>

# Protect the Caller While the Dependency Recovers

<div class="sc-lead">Closed: pass and observe · Open: fail fast · Half-open: test recovery</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="50" y="40" width="240" height="110" rx="16" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="170" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Closed</text>
    <text x="170" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Pass and observe</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="300" :y1="95" :x2="360" :y2="95" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="370" y="40" width="240" height="110" rx="16" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2.2" />
    <text x="490" y="85" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">Open</text>
    <text x="490" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Fail fast</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="620" :y1="95" :x2="680" :y2="95" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="690" y="40" width="200" height="110" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="790" y="85" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Half-open</text>
    <text x="790" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Test recovery</text>
  </g>
</svg>

<div class="mt-3 text-center text-xl" style="color:#eaf0f8; font-weight:600">
What should this caller do when its dependency slows down?
</div>

<!--
<div dir="rtl" lang="fa">

⁨Circuit Breaker⁩ فراخواننده را وقتی وابستگی ناسالم است محافظت می‌کند: در ⁨Closed⁩ عبور و مشاهده، در ⁨Open⁩ شکست سریع، در ⁨Half-open⁩ آزمایش محتاطانه‌ی بازیابی. الگو وابستگی را تعمیر نمی‌کند؛ شعاع انفجار را محدود می‌کند و با ⁨timeout⁩، ⁨retry⁩ و ⁨bulkhead⁩ کامل می‌شود.

مبادله‌ها را به یاد داشته باشید: آستانه‌ی درست، طبقه‌بندی شکست، ⁨fallback⁩ متناسب با عملیات، و پایش تغییر حالت. اعداد مثال را برای سیستم خودتان تنظیم کنید.

سؤال پایانی این است: وقتی وابستگی کند می‌شود، این فراخواننده باید چه کند؟ شکست سریع، ⁨fallback⁩، یا ترکیب هر دو—بسته به اهمیت عملیات. ممنون که تا پایان همراه بودید.

</div>
-->
