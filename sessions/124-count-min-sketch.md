---
theme: default
title: Count-Min Sketch
info: |
  Count-Min Sketch — System Design Fundamentals, Session 124.
  A Persian-narrated educational video on fixed-memory frequency
  estimation for high-volume streams: 2D counter grids, row hash
  functions, zero underestimation, epsilon-delta sizing, conservative
  update, heavy hitters with Min-Heap, time windows, linear merging,
  and comparisons with Bloom Filters and HyperLogLog.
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
  ogTitle: Count-Min Sketch
  ogDescription: Frequency estimation in fixed space
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 124</div>
<h1 style="font-size: 2.85rem; line-height: 1.02">Count-Min Sketch</h1>
<div class="mt-3 text-xl muted leading-snug">Frequency Estimation in Fixed Space</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Tracking event counts in massive streaming data</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Fixed memory footprint (independent of unique items)</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Approximate counts · zero underestimation</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="16" y="24" width="190" height="272" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" />
    <text x="111" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Hash Map</text>
    <text x="111" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Grows with uniques</text>
    <rect x="36" y="95" width="150" height="28" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="111" y="114" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">#java → 3</text>
    <rect x="36" y="132" width="150" height="28" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="111" y="151" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">#python → 2</text>
    <rect x="36" y="169" width="150" height="28" rx="6" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="111" y="188" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">#typo42 → 1</text>
    <text x="111" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">… millions more</text>
    <text x="111" y="268" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Unbounded</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="230" y="24" width="214" height="272" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
    <text x="337" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Count-Min Sketch</text>
    <text x="337" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Fixed d × w grid</text>
    <g>
      <rect x="258" y="100" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="292" y="100" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="326" y="100" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="360" y="100" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="394" y="100" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="258" y="134" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="292" y="134" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="326" y="134" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="360" y="134" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="394" y="134" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="258" y="168" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="292" y="168" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="326" y="168" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
      <rect x="360" y="168" width="28" height="26" rx="4" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="394" y="168" width="28" height="26" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
    </g>
    <text x="337" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Counters only · no keys</text>
    <text x="337" y="268" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Fixed memory</text>
  </g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی <bdi dir="ltr">Count-Min Sketch</bdi>. سؤال خیلی ساده‌ای هست که سیستم‌های استریم بزرگ مدام باهاش روبه‌رو می‌شوند: این آیتم چند بار ظاهر شده؟ برای جریان کوچک، یک <bdi dir="ltr">Hash Map</bdi> کافی است. اما وقتی میلیون‌ها کلید یکتا می‌آید، نقشه باید هر کلید را نگه دارد و حافظه بی‌مرز رشد می‌کند.

روی اسلاید دو دنیا را ببینید. سمت چپ <bdi dir="ltr">Hash Map</bdi> است که با هر هشتگ جدید بزرگ‌تر می‌شود. سمت راست یک شبکه‌ی فشرده‌ی شمارنده است که اندازه‌اش از قبل ثابت است و به تعداد آیتم‌های یکتا وابسته نیست. <bdi dir="ltr">Count-Min Sketch</bdi> همین ایده است: <bdi dir="ltr">Frequency Estimation</bdi> با حافظه‌ی ثابت، با خطای کنترل‌شده، و با یک ضمانت مهم که امروز دقیق بررسی می‌کنیم—هرگز کم‌برآورد نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">The Challenge</div>
<h1 style="font-size:1.7rem">Trending Hashtags on Social Media</h1>
<div class="sc-lead">Millions of posts/minute · long-tail noise · find heavy hitters without every key</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="20" width="200" height="260" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="120" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Firehose</text>
    <text x="120" y="95" text-anchor="middle" fill="#34d399" style="font-size:13px" font-weight="700">#java</text>
    <text x="120" y="125" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="700">#python</text>
    <text x="120" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">#typo42</text>
    <text x="120" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">#joke99</text>
    <text x="120" y="215" text-anchor="middle" fill="#f4c14a" style="font-size:13px" font-weight="700">#golang</text>
    <text x="120" y="255" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">millions / min</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="150" :x2="300" :y2="150" color="#3a4d68" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="310" y="40" width="280" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="450" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Hash Map store</text>
    <text x="450" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Every unique key stored</text>
    <text x="450" y="155" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800">Gigabytes</text>
    <text x="450" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Mostly one-off tags</text>
    <text x="450" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">typos · jokes · long-tail</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <rect x="620" y="70" width="280" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="760" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Real goal</text>
    <text x="760" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Identify trending</text>
    <text x="760" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">heavy hitters</text>
    <text x="760" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Not store every key</text>
  </g>
</svg>
<!--
<div dir="rtl">

سناریوی عینی را باز کنید: ویژگی هشتگ‌های ترند در یک شبکه‌ی اجتماعی. هر دقیقه میلیون‌ها پست می‌آید و هر پست یک یا چند هشتگ دارد. ساده‌ترین راه یک <bdi dir="ltr">Hash Map</bdi> است: هشتگ کلید است و مقدارش شمارنده.

در مقیاس کوچک خوب کار می‌کند. اما با رشد پلتفرم، تعداد هشتگ‌های یکتا منفجر می‌شود. بیشترشان فقط یک یا دو بار ظاهر می‌شوند—غلط املایی، شوخی، یا رویداد یک‌باره. با این حال هر کلید یکتا هنوز یک ورودی در نقشه می‌خواهد و ممکن است صدها میلیون کلید ذخیره کنید، در حالی که اکثرشان تقریباً بی‌فایده‌اند.

نکته این است که لزوماً به شمارش دقیق همه نیاز ندارید. هدف اصلی پیدا کردن <bdi dir="ltr">Heavy Hitters</bdi> است—هشتگ‌هایی که خیلی بیشتر از بقیه ظاهر می‌شوند—بدون این که برای هر کلید حافظه اختصاص دهید.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Definition</div>
<h1 style="font-size:1.75rem">What Is a Count-Min Sketch?</h1>
<div class="sc-lead">Compact probabilistic structure · Add(item) + Query(item) · stores counters, not keys</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="240" height="210" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="150" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Stream</text>
    <text x="150" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">#java · #python · …</text>
    <text x="150" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unbounded volume</text>
    <text x="150" y="210" text-anchor="middle" fill="#7dd3fc" style="font-size:14px" font-weight="700">events in</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="280" :y1="145" :x2="360" :y2="145" color="#5eead4" :width="2" flow />
    <text x="320" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Add</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="370" y="40" width="260" height="210" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
    <text x="500" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Counter grid</text>
    <text x="500" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">d rows × w columns</text>
    <text x="500" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No raw items stored</text>
    <text x="500" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Fixed footprint</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <ScArrow :x1="640" :y1="145" :x2="720" :y2="145" color="#f4c14a" :width="2" flow />
    <text x="680" y="125" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Query</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="730" y="70" width="160" height="150" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="810" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Estimate</text>
    <text x="810" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">≈ frequency</text>
  </g>
</svg>
<!--
<div dir="rtl">

<bdi dir="ltr">Count-Min Sketch</bdi> یک ساختار داده‌ی احتمالی فشرده برای <bdi dir="ltr">Frequency Estimation</bdi> است. دو عملیات اصلی دارد: <bdi dir="ltr">Add(item)</bdi> که رخداد را ثبت می‌کند، و <bdi dir="ltr">Query(item)</bdi> که برآورد تعداد را برمی‌گرداند. روی اسلاید مسیر را ببینید: جریان وارد می‌شود، شبکه به‌روز می‌شود، و پرس‌وجو یک تخمین بیرون می‌دهد.

تفاوت حیاتی با نقشه این است که خود آیتم‌ها را ذخیره نمی‌کند—فقط یک شبکه از شمارنده‌ها را نگه می‌دارد. به همین دلیل حافظه‌اش به طول جریان یا تعداد کلیدهای یکتا وابسته نیست. شما نمی‌توانید از اسکچ بپرسید «الان چه کلیدهایی داخل‌اند؟»؛ فقط می‌توانید بگویید «اگر این کلید را قبلاً دیده‌ام، تخمین تعدادش چیست؟»

در اسلایدهای بعد می‌بینیم این شبکه چطور با هش‌های مستقل پر می‌شود، برخوردها چطور نویز مثبت می‌سازند، و چرا گرفتن حداقل نام ساختار را می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Architecture</div>
<h1 style="font-size:1.7rem">Depth, Width, and Hash Functions</h1>
<div class="sc-lead">Depth d = rows · Width w = columns · Total counters = d × w · all start at 0</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="70" y="55" fill="#93a6bd" style="font-size:12px" font-weight="700">cols →</text>
    <text x="140" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">0</text>
    <text x="192" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">1</text>
    <text x="244" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">2</text>
    <text x="296" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">3</text>
    <text x="348" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">4</text>
    <text x="400" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">5</text>
    <text x="452" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">6</text>
    <text x="504" y="55" text-anchor="middle" fill="#6d829b" style="font-size:11px">7</text>
    <text x="70" y="100" fill="#99f6e4" style="font-size:13px" font-weight="800">h₁</text>
<rect x="119" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="140" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="171" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="192" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="223" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="244" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="275" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="296" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="327" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="348" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="379" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="400" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="431" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="452" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="483" y="74" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="504" y="98" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="70" y="155" fill="#7dd3fc" style="font-size:13px" font-weight="800">h₂</text>
<rect x="119" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="140" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="171" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="192" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="223" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="244" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="275" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="296" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="327" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="348" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="379" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="400" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="431" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="452" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="483" y="129" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="504" y="153" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="70" y="210" fill="#f4c14a" style="font-size:13px" font-weight="800">h₃</text>
<rect x="119" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="140" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="171" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="192" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="223" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="244" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="275" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="296" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="327" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="348" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="379" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="400" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="431" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="452" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="483" y="184" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="504" y="208" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="580" y="50" width="310" height="210" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="735" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Geometry</text>
    <text x="735" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px">Depth d = 3 rows</text>
    <text x="735" y="160" text-anchor="middle" fill="#7dd3fc" style="font-size:13px">Width w = 8 columns</text>
    <text x="735" y="190" text-anchor="middle" fill="#fde68a" style="font-size:13px">24 counters · all zero</text>
    <text x="735" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Independent hash per row</text>
  </g>
</svg>
<!--
<div dir="rtl">

معماری را قدم‌به‌قدم باز کنید. <bdi dir="ltr">Depth</bdi> یا <bdi dir="ltr">d</bdi> تعداد ردیف‌هاست؛ هر ردیف یک تابع هش مستقل دارد—اینجا <bdi dir="ltr">h₁</bdi>، <bdi dir="ltr">h₂</bdi> و <bdi dir="ltr">h₃</bdi>. <bdi dir="ltr">Width</bdi> یا <bdi dir="ltr">w</bdi> تعداد ستون‌ها در هر ردیف است؛ در این مثال هشت ستون با اندیس صفر تا هفت.

مجموع شمارنده‌ها برابر <bdi dir="ltr">d × w</bdi> است—اینجا بیست‌وچهار خانه—و همه‌شان از صفر شروع می‌شوند. هر تابع هش کلید را به یکی از ستون‌های همان ردیف می‌نگارد. استقلال هش‌ها بعداً برای فیلتر کردن نویز برخورد حیاتی می‌شود.

</div>
-->

---
layout: default
class: sc
section: Add
---

<div class="sc-kicker">Add</div>
<h1 style="font-size:1.65rem">Adding an Item: Tracing #java</h1>
<div class="sc-lead">Add #java: h₁ → col 2 · h₂ → col 5 · h₃ → col 0 · after 3 hits, those counters = 3</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="30" width="130" height="70" rx="12" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
    <text x="85" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">#java ×3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="55" y="94" fill="#99f6e4" style="font-size:13px" font-weight="800">h₁</text>
<rect x="100" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="70" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="217" y="94" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="244" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="149" fill="#7dd3fc" style="font-size:13px" font-weight="800">h₂</text>
<rect x="100" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="125" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="361" y="149" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="388" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="204" fill="#f4c14a" style="font-size:13px" font-weight="800">h₃</text>
<rect x="100" y="180" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="121" y="204" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="148" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="520" y="70" width="370" height="180" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="705" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Hash routing</text>
    <text x="705" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">h₁(#java) → col 2</text>
    <text x="705" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">h₂(#java) → col 5</text>
    <text x="705" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">h₃(#java) → col 0</text>
    <text x="705" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Increment each mapped cell +1</text>
  </g>
</svg>
<!--
<div dir="rtl">

درج را با <bdi dir="ltr">#java</bdi> دنبال کنید. هر ردیف تابع هش خودش را دارد: <bdi dir="ltr">h₁</bdi> به ستون ۲ می‌رود، <bdi dir="ltr">h₂</bdi> به ستون ۵، و <bdi dir="ltr">h₃</bdi> به ستون ۰. در هر ردیف فقط همان یک خانه یک واحد زیاد می‌شود.

اگر <bdi dir="ltr">#java</bdi> سه بار در جریان بیاید، هر سه شمارنده‌ی متناظر به ۳ می‌رسند. هنوز برخوردی نداریم؛ خانه‌های سبز فقط سیگنال خود جاوا را دارند. در اسلاید بعد یک کلید دیگر می‌آید و برخورد را می‌بینید.

</div>
-->

---
layout: default
class: sc
section: Collisions
---

<div class="sc-kicker">Collisions</div>
<h1 style="font-size:1.6rem">Hash Collisions: The Arrival of #python</h1>
<div class="sc-lead">Add #python ×2: h₁ → col 2 (Collision!) · h₂ → col 1 · h₃ → col 6 · Row1 Col2: 3 → 5</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="20" width="120" height="50" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
    <text x="80" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">#java</text>
    <rect x="20" y="80" width="120" height="50" rx="10" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
    <text x="80" y="110" text-anchor="middle" fill="#e0f2fe" style="font-size:13px" font-weight="700">#python ×2</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="55" y="94" fill="#99f6e4" style="font-size:13px" font-weight="800">h₁</text>
<rect x="100" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="70" width="42" height="36" rx="5" fill="rgba(251,113,133,0.4)" stroke="#fb7185" stroke-width="1.5" />
      <text x="217" y="94" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">5</text>
<rect x="244" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="149" fill="#7dd3fc" style="font-size:13px" font-weight="800">h₂</text>
<rect x="100" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="125" width="42" height="36" rx="5" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" stroke-width="1.5" />
      <text x="169" y="149" text-anchor="middle" fill="#e0f2fe" style="font-size:14px" font-weight="800">2</text>
<rect x="196" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="125" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="361" y="149" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="388" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="204" fill="#f4c14a" style="font-size:13px" font-weight="800">h₃</text>
<rect x="100" y="180" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="121" y="204" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="148" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="180" width="42" height="36" rx="5" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" stroke-width="1.5" />
      <text x="409" y="204" text-anchor="middle" fill="#e0f2fe" style="font-size:14px" font-weight="800">2</text>
<rect x="436" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="520" y="55" width="370" height="210" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="705" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Collision at [0,2]</text>
    <text x="705" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Was 3 from #java</text>
    <text x="705" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">+#python ×2 → now 5</text>
    <text x="705" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Other rows stay isolated</text>
    <text x="705" y="235" text-anchor="middle" fill="#fde68a" style="font-size:12px">Counters merge stream signals</text>
  </g>
</svg>
<!--
<div dir="rtl">

حالا <bdi dir="ltr">#python</bdi> دو بار می‌آید. در ردیف اول هش به همان ستون ۲ می‌خورد که قبلاً جاوا آن را به ۳ رسانده بود—این <bdi dir="ltr">collision</bdi> است. آن خانه از ۳ به ۵ می‌رود چون سیگنال هر دو کلید روی یک شمارنده جمع می‌شود.

اما در ردیف‌های دوم و سوم، پایتون به ستون‌های ۱ و ۶ می‌رود و از جاوا جدا می‌ماند. پس برخورد فقط بعضی ردیف‌ها را آلوده می‌کند، نه همه را. همین asymmetry بعداً با گرفتن حداقل، نویز را دور می‌ریزد.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Query</div>
<h1 style="font-size:1.65rem">Querying Counts: Taking the Minimum</h1>
<div class="sc-lead">Query #java → counters [5, 3, 3] · Estimate = min = 3 · minimum discards collision noise</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="55" y="94" fill="#99f6e4" style="font-size:13px" font-weight="800">h₁</text>
<rect x="100" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="70" width="42" height="36" rx="5" fill="rgba(251,113,133,0.4)" stroke="#fb7185" stroke-width="1.5" />
      <text x="217" y="94" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">5</text>
<rect x="244" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="149" fill="#7dd3fc" style="font-size:13px" font-weight="800">h₂</text>
<rect x="100" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="125" width="42" height="36" rx="5" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" stroke-width="1.5" />
      <text x="169" y="149" text-anchor="middle" fill="#e0f2fe" style="font-size:14px" font-weight="800">2</text>
<rect x="196" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="125" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="361" y="149" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="388" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="204" fill="#f4c14a" style="font-size:13px" font-weight="800">h₃</text>
<rect x="100" y="180" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="121" y="204" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="148" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="180" width="42" height="36" rx="5" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" stroke-width="1.5" />
      <text x="409" y="204" text-anchor="middle" fill="#e0f2fe" style="font-size:14px" font-weight="800">2</text>
<rect x="436" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="520" y="40" width="370" height="240" rx="14" fill="rgba(21,35,56,0.95)" stroke="#5eead4" stroke-width="1.8" />
    <text x="705" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Query #java</text>
    <text x="705" y="120" text-anchor="middle" fill="#fecaca" style="font-size:15px">Row 1 → 5</text>
    <text x="705" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:15px">Row 2 → 3</text>
    <text x="705" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:15px">Row 3 → 3</text>
    <text x="705" y="220" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">min(5, 3, 3) = 3</text>
    <text x="705" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Exact count recovered</text>
  </g>
</svg>
<!--
<div dir="rtl">

برای پرس‌وجوی <bdi dir="ltr">#java</bdi> دوباره همان سه هش را می‌زنید و سه شمارنده را می‌خوانید: ۵ از ردیف اول، ۳ از ردیف دوم، و ۳ از ردیف سوم. فرمول تخمین ساده است: حداقل این مقادیر. اینجا حداقل برابر ۳ است—همان تعداد واقعی جاوا.

ردیف اول به‌خاطر برخورد با پایتون باد کرده و ۵ نشان می‌دهد، اما ردیف‌های دیگر تمیز مانده‌اند. گرفتن حداقل دقیقاً نویز برخورد را دور می‌ریزد و نزدیک‌ترین برآورد بالای حقیقت را نگه می‌دارد. اسم ساختار از همین عملیات می‌آید: <bdi dir="ltr">Count</bdi> برای شمارنده‌ها، <bdi dir="ltr">Min</bdi> برای این کاهش. اگر فقط یک ردیف داشتید، مجبور بودید همان ۵ آلوده را باور کنید.

</div>
-->

---
layout: default
class: sc
section: Guarantee
---

<div class="sc-kicker">Guarantee</div>
<h1 style="font-size:1.65rem">The Core Guarantee: No Underestimation</h1>
<div class="sc-lead">Counters only increment · collisions add +c ≥ 0 · Estimate ≥ True Count always</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="50" width="400" height="200" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="240" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Counter[i] = True Count + Collisions</text>
    <text x="240" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Collisions ≥ 0 · never negative noise</text>
    <text x="240" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Counter[i] ≥ True Count</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="50" width="400" height="200" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
    <text x="680" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Therefore</text>
    <text x="680" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">min across rows</text>
    <text x="680" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">still ≥ true count</text>
    <text x="680" y="220" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Estimate ≥ True Count</text>
  </g>
</svg>
<!--
<div dir="rtl">

ضمانت بنیادی را ریاضی کنید. شمارنده‌ها فقط زیاد می‌شوند و هرگز کم نمی‌شوند. هر برخورد فقط نویز مثبت اضافه می‌کند—یعنی <bdi dir="ltr">+c</bdi> که بزرگ‌تر یا مساوی صفر است. پس هر شمارنده‌ی متناظر با یک آیتم حداقل برابر تعداد واقعی آن آیتم است.

وقتی حداقل را بین ردیف‌ها می‌گیرید، باز هم زیر حقیقت نمی‌روید؛ فقط نزدیک‌ترین برآورد بالای حقیقت را برمی‌دارید. به زبان دیگر: <bdi dir="ltr">Overestimation</bdi> ممکن است، اما کم‌برآورد در طراحی استاندارد رخ نمی‌دهد. این خاصیت برای سیستم‌هایی که نباید چیزی را «کمتر از واقعیت» ببینند، بسیار ارزشمند است.

</div>
-->

---
layout: default
class: sc
section: Overestimate
---

<div class="sc-kicker">Overestimation</div>
<h1 style="font-size:1.55rem">The Anatomy of Overestimates: Querying #golang</h1>
<div class="sc-lead">#golang never appeared · h₁→2 (5), h₂→1 (2), h₃→0 (3) · min = 2 · ghost count</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="140" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="90" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">#golang</text>
    <text x="90" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">never inserted</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="55" y="94" fill="#99f6e4" style="font-size:13px" font-weight="800">h₁</text>
<rect x="100" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="70" width="42" height="36" rx="5" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" stroke-width="1.5" />
      <text x="217" y="94" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">5</text>
<rect x="244" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="70" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="94" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="149" fill="#7dd3fc" style="font-size:13px" font-weight="800">h₂</text>
<rect x="100" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="121" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="148" y="125" width="42" height="36" rx="5" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" stroke-width="1.5" />
      <text x="169" y="149" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">2</text>
<rect x="196" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="125" width="42" height="36" rx="5" fill="rgba(52,211,153,0.35)" stroke="#34d399" stroke-width="1.5" />
      <text x="361" y="149" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3</text>
<rect x="388" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="409" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="436" y="125" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="149" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
    <text x="55" y="204" fill="#f4c14a" style="font-size:13px" font-weight="800">h₃</text>
<rect x="100" y="180" width="42" height="36" rx="5" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" stroke-width="1.5" />
      <text x="121" y="204" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">3</text>
<rect x="148" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="169" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="196" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="217" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="244" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="265" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="292" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="313" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="340" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="361" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
<rect x="388" y="180" width="42" height="36" rx="5" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" stroke-width="1.5" />
      <text x="409" y="204" text-anchor="middle" fill="#e0f2fe" style="font-size:14px" font-weight="800">2</text>
<rect x="436" y="180" width="42" height="36" rx="5" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" stroke-width="1.5" />
      <text x="457" y="204" text-anchor="middle" fill="#6d829b" style="font-size:14px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="520" y="55" width="370" height="210" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="705" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Ghost query</text>
    <text x="705" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Hits busy cells in EVERY row</text>
    <text x="705" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">min(5, 2, 3) = 2</text>
    <text x="705" y="215" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">True count = 0</text>
    <text x="705" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Overestimate = +2</text>
  </g>
</svg>
<!--
<div dir="rtl">

حالا ببینید <bdi dir="ltr">Overestimation</bdi> از کجا می‌آید. <bdi dir="ltr">#golang</bdi> هرگز در جریان نبوده، اما هش‌هایش اتفاقی به خانه‌های شلوغ می‌خورند: ستون ۲ با مقدار ۵، ستون ۱ با مقدار ۲، و ستون ۰ با مقدار ۳. حداقل برابر ۲ است—یک شمارش شبح.

نکته‌ی کلیدی: خطای مثبت فقط وقتی ظاهر می‌شود که در همه‌ی ردیف‌ها به شمارنده‌ی اشغال‌شده برخورد کنید. اگر حتی یک ردیف خانه‌ی خالی بدهد، حداقل صفر می‌شود و شبح از بین می‌رود. در اسلاید بعد می‌بینیم چرا عمق بیشتر این احتمال را سریع کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Depth
---

<div class="sc-kicker">Why Depth Matters</div>
<h1 style="font-size:1.6rem">Why Multiple Rows Suppress Error</h1>
<div class="sc-lead">Single row: every collision is error · Many rows: collide in ALL hashes · Width → error · Depth → confidence</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="260" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="170" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">1 row</text>
    <text x="170" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Any collision</text>
    <text x="170" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">= direct error</text>
    <text x="170" y="210" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">High noise</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="330" y="40" width="260" height="220" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">3 rows</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Must collide in</text>
    <text x="460" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">h₁ AND h₂ AND h₃</text>
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Overlap shrinks</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="620" y="40" width="260" height="220" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="750" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Roles</text>
    <text x="750" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Width w → error bound</text>
    <text x="750" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Depth d → confidence</text>
    <text x="750" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Exponential filter</text>
  </g>
</svg>
<!--
<div dir="rtl">

چرا چند ردیف مهم است؟ با یک ردیف، هر برخورد مستقیماً خطا می‌سازد. با چند ردیف مستقل، دو آیتم باید در همه‌ی توابع هش هم‌زمان به یک ستون بخورند تا حداقل را خراب کنند. احتمال این هم‌پوشانی با هر ردیف اضافه به‌سرعت کم می‌شود.

شهود مهندسی را حفظ کنید: <bdi dir="ltr">Width</bdi> مرز خطا را کنترل می‌کند—ستون‌های بیشتر یعنی برخورد کمتر در هر ردیف. <bdi dir="ltr">Depth</bdi> اطمینان را بالا می‌برد—ردیف‌های بیشتر یعنی احتمال شکست هم‌زمان در همه ردیف‌ها کوچک‌تر می‌شود. در اسلاید بعد همین را با ε و δ فرمول می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">Math</div>
<h1 style="font-size:1.55rem">Mathematical Sizing: Epsilon and Delta</h1>
<div class="sc-lead">Estimate ≤ True + ε·N with probability ≥ 1 − δ · size from e and ln</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Guarantee</div>
    <div class="mt-4 text-center" style="font-size:1.25rem; color:#eaf0f8; font-weight:800">
      Estimate ≤ True Count + ε · N
    </div>
    <div class="mt-3 text-center" style="font-size:1.05rem; color:#99f6e4; font-weight:700">
      with probability ≥ 1 − δ
    </div>
    <div class="mt-3 text-center muted" style="font-size:0.85rem">N = total stream volume</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Sizing formulas</div>
    <div class="mt-4 text-center" style="font-size:1.2rem; color:#fde68a; font-weight:800">
      w = ⌈ e / ε ⌉ ≈ ⌈ 2.718 / ε ⌉
    </div>
    <div class="mt-4 text-center" style="font-size:1.2rem; color:#a7f3d0; font-weight:800">
      d = ⌈ ln(1 / δ) ⌉
    </div>
    <div class="mt-3 text-center muted" style="font-size:0.85rem">ε = error · δ = failure probability</div>
  </div>
</div>
<!--
<div dir="rtl">

فرمول اندازه‌گذاری رسمی را باز کنید. می‌خواهیم با احتمال حداقل <bdi dir="ltr">1 − δ</bdi>، تخمین از تعداد واقعی به‌علاوه‌ی <bdi dir="ltr">ε · N</bdi> بیشتر نشود؛ جایی که <bdi dir="ltr">N</bdi> حجم کل جریان است، نه تعداد یک آیتم.

<bdi dir="ltr">Width</bdi> از ثابت نپر و ε می‌آید: <bdi dir="ltr">w = ⌈e / ε⌉</bdi> که تقریباً <bdi dir="ltr">⌈2.718 / ε⌉</bdi> است. <bdi dir="ltr">Depth</bdi> از لگاریتم طبیعی می‌آید: <bdi dir="ltr">d = ⌈ln(1 / δ)⌉</bdi>. ε سقف خطای نسبی به کل جریان را می‌گذارد؛ δ احتمال شکست ضمانت را. تنگ‌تر کردن ε جدول را پهن‌تر می‌کند؛ کوچک کردن δ جدول را عمیق‌تر.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">In Practice</div>
<h1 style="font-size:1.55rem">Sizing in Practice: Fixed Memory Tables</h1>
<div class="sc-lead">Standard: 0.1% error, 99% confidence → w = 2,719 · d = 5 → ~54 KB · 4-byte counters</div>

<div class="sc-card mt-2" style="padding:0.45rem 0.55rem; overflow:hidden">
  <table style="width:100%; border-collapse:collapse; font-size:0.78rem">
    <thead>
      <tr style="color:#93a6bd; text-align:left">
        <th style="padding:0.4rem 0.4rem">Profile</th>
        <th style="padding:0.4rem 0.4rem">ε</th>
        <th style="padding:0.4rem 0.4rem">δ</th>
        <th style="padding:0.4rem 0.4rem">w</th>
        <th style="padding:0.4rem 0.4rem">d</th>
        <th style="padding:0.4rem 0.4rem">Memory</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.4rem; color:#fecaca; font-weight:700">Rough</td>
        <td style="padding:0.4rem; color:#d5e0ee">1%</td>
        <td style="padding:0.4rem; color:#d5e0ee">5%</td>
        <td style="padding:0.4rem; color:#d5e0ee">272</td>
        <td style="padding:0.4rem; color:#d5e0ee">3</td>
        <td style="padding:0.4rem; color:#fde68a; font-weight:700">~3.3 KB</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.4rem; color:#99f6e4; font-weight:700">Standard</td>
        <td style="padding:0.4rem; color:#d5e0ee">0.1%</td>
        <td style="padding:0.4rem; color:#d5e0ee">1%</td>
        <td style="padding:0.4rem; color:#d5e0ee">2,719</td>
        <td style="padding:0.4rem; color:#d5e0ee">5</td>
        <td style="padding:0.4rem; color:#a7f3d0; font-weight:700">~54 KB</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.4rem; color:#7dd3fc; font-weight:700">High</td>
        <td style="padding:0.4rem; color:#d5e0ee">0.01%</td>
        <td style="padding:0.4rem; color:#d5e0ee">1%</td>
        <td style="padding:0.4rem; color:#d5e0ee">27,183</td>
        <td style="padding:0.4rem; color:#d5e0ee">5</td>
        <td style="padding:0.4rem; color:#d5e0ee">~544 KB</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.4rem; color:#f4c14a; font-weight:700">Very High</td>
        <td style="padding:0.4rem; color:#d5e0ee">0.001%</td>
        <td style="padding:0.4rem; color:#d5e0ee">0.01%</td>
        <td style="padding:0.4rem; color:#d5e0ee">271,828</td>
        <td style="padding:0.4rem; color:#d5e0ee">10</td>
        <td style="padding:0.4rem; color:#fde68a; font-weight:700">~10.9 MB</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="sc-card good mt-3" style="padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#a7f3d0; font-weight:700">Fixed memory whether handling 1,000 or 1,000,000,000 items · doubling width halves the error bound</div>
</div>
<!--
<div dir="rtl">

اعداد مهندسی را مرور کنید. پیکربندی استاندارد—خطای یک‌دهم درصد و اطمینان نودونه درصد—عرض حدود ۲۷۱۹ و عمق ۵ می‌دهد؛ با شمارنده‌ی چهاربایتی حدود ۵۴ کیلوبایت. پروفایل خشن حدود ۳٫۳ کیلوبایت است و دقت خیلی بالا تا حدود ۱۰٫۹ مگابایت می‌رود.

دو برابر کردن عرض، مرز خطا را تقریباً نصف می‌کند. اضافه کردن عمق اطمینان را بالا می‌برد. مهم‌تر از همه: این حافظه ثابت است—چه هزار آیتم ببینید چه یک میلیارد. برخلاف <bdi dir="ltr">Hash Map</bdi>، اسکچ با رشد کلیدهای یکتا باد نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Nuance
---

<div class="sc-kicker">Critical Nuance</div>
<h1 style="font-size:1.5rem">Error Is Relative to Total Stream (N)</h1>
<div class="sc-lead">Bound = ε · N · with N = 100M and ε = 0.1% → max error = 100,000</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="400" height="220" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Heavy hitter</text>
    <text x="240" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">5,000,000</text>
    <text x="240" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">true hits</text>
    <text x="240" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">±100,000 ≈ 2% relative</text>
    <text x="240" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Negligible for ranking</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="40" width="400" height="220" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Long-tail item</text>
    <text x="680" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">50</text>
    <text x="680" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">true hits</text>
    <text x="680" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">±100,000 ≫ truth</text>
    <text x="680" y="235" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Catastrophic for rare events</text>
  </g>
</svg>
<!--
<div dir="rtl">

یک nuance حیاتی: مرز خطا <bdi dir="ltr">ε · N</bdi> است—نسبت به حجم کل جریان، نه نسبت به تعداد خود آیتم. اگر <bdi dir="ltr">N</bdi> صد میلیون باشد و ε یک‌دهم درصد، حداکثر خطا حدود صد هزار است.

برای یک هشتگ محبوب با پنج میلیون رخداد، صد هزار خطا حدود دو درصد است و برای رتبه‌بندی ترند قابل‌قبول. برای یک کلید دم‌بلند با پنجاه رخداد، همان صد هزار فاجعه است. پس <bdi dir="ltr">Count-Min Sketch</bdi> برای <bdi dir="ltr">Heavy Hitters</bdi> عالی است و برای برآورد رویدادهای نادر نامطمئن.

</div>
-->

---
layout: default
class: sc
section: Optimize
---

<div class="sc-kicker">Optimization</div>
<h1 style="font-size:1.55rem">Conservative Update: Smarter Increments</h1>
<div class="sc-lead">Read mapped counters → find min → increment only cells equal to min</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="35" width="420" height="230" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="240" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Standard update</text>
    <text x="240" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">[5, 3, 3] → [6, 4, 4]</text>
    <text x="240" y="160" text-anchor="middle" fill="#fecaca" style="font-size:13px">Blind +1 on every mapped cell</text>
    <text x="240" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Inflates already-noisy counters</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="35" width="410" height="230" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
    <text x="685" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Conservative update</text>
    <text x="685" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">min = 3 · only bump mins</text>
    <text x="685" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">[5, 3, 3] → [5, 4, 4]</text>
    <text x="685" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Leave the 5 untouched</text>
  </g>
</svg>
<!--
<div dir="rtl">

<bdi dir="ltr">Conservative Update</bdi> یک بهینه‌سازی هوشمند است. به‌جای این که همه‌ی شمارنده‌های نگاشته‌شده را کورکورانه زیاد کنید، اول آن‌ها را می‌خوانید، حداقل را پیدا می‌کنید، و فقط خانه‌هایی را که برابر همان حداقل‌اند یک واحد بالا می‌برید.

در مثال <bdi dir="ltr">[5, 3, 3]</bdi>، فقط دو خانه‌ی ۳ به ۴ می‌روند و ۵ دست‌نخورده می‌ماند. این کار تورم برخورد را کم می‌کند. بهایش این است که قبل از نوشتن باید بخوانید، و ادغام دقیق اسکچ‌های توزیع‌شده کمی سخت‌تر می‌شود چون به‌روزرسانی دیگر خطیِ ساده نیست.

</div>
-->

---
layout: default
class: sc
section: Heavy Hitters
---

<div class="sc-kicker">Heavy Hitters</div>
<h1 style="font-size:1.55rem">Tracking Heavy Hitters: Pairing with a Min-Heap</h1>
<div class="sc-lead">Sketch estimates counts but cannot list items · Stream → CMS → Top-K Min-Heap</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="90" width="160" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Stream</text>
    <text x="110" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">events</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="200" :y1="145" :x2="270" :y2="145" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="280" y="70" width="220" height="150" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="390" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Count-Min Sketch</text>
    <text x="390" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">estimates only</text>
    <text x="390" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no key listing</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="510" :y1="145" :x2="580" :y2="145" color="#f4c14a" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="590" y="55" width="300" height="180" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="740" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Top-10 Min-Heap</text>
    <text x="740" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">holds candidate items</text>
    <text x="740" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">replace root if new estimate</text>
    <text x="740" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">exceeds heap minimum</text>
    <text x="740" y="215" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Tiny identity store</text>
  </g>
</svg>
<!--
<div dir="rtl">

محدودیت مهم اسکچ را حل کنید: تخمین می‌دهد، اما نمی‌تواند لیست آیتم‌ها را برگرداند چون کلیدها را نگه نمی‌دارد. راه‌حل کلاسیک جفت کردن با یک <bdi dir="ltr">Min-Heap</bdi> کوچک برای <bdi dir="ltr">Top-K</bdi> است—مثلاً ده یا پنجاه کاندیدا.

جریان هم به اسکچ می‌رود هم به هیپ کاندیدا. بعد از هر <bdi dir="ltr">Add</bdi>، برآورد را از اسکچ می‌پرسید؛ اگر از حداقل هیپ بیشتر باشد، ریشه عوض می‌شود و هویت جدید وارد می‌شود. هیپ هویت‌ها را نگه می‌دارد؛ اسکچ شمارش تقریبی را. حافظه‌ی اضافه ناچیز است و برای ترندهای زنده کافی است. بدون این جفت، اسکچ به‌تنهایی هرگز نمی‌گوید «الان چه چیزی ترند است؟»

</div>
-->

---
layout: default
class: sc
section: Time
---

<div class="sc-kicker">Freshness</div>
<h1 style="font-size:1.55rem">Sliding Time Windows: Keeping Trends Fresh</h1>
<div class="sc-lead">Counters only rise · rolling 1-minute sketches · or periodic decay (÷2)</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="460" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Rolling window · 60 × 1-minute sketches → 1 hour</text>
    <rect x="40" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="54" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="68" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="82" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="96" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="110" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="124" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="138" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="152" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="166" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="180" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="194" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="208" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="222" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="236" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="250" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="264" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="278" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="292" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="306" y="70" width="12" height="70" rx="3"
      fill="rgba(42,63,92,0.55)"
      stroke="#2a3f5c" />
    <rect x="320" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="334" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="348" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="362" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="376" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="390" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="404" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="418" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="432" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="446" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="460" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="474" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="488" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="502" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="516" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="530" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="544" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="558" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="572" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="586" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="600" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="614" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="628" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="642" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="656" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="670" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="684" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="698" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="712" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="726" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="740" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="754" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="768" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="782" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="796" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="810" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="824" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="838" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="852" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <rect x="866" y="70" width="12" height="70" rx="3"
      fill="rgba(94,234,212,0.35)"
      stroke="#5eead4" />
    <text x="180" y="165" text-anchor="middle" fill="#6d829b" style="font-size:11px">expired</text>
    <text x="620" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:11px">active hour</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="80" y="195" width="350" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="255" y="238" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Solution 1: merge current buckets</text>
    <rect x="490" y="195" width="350" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="665" y="238" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Solution 2: periodic decay ÷2</text>
  </g>
</svg>
<!--
<div dir="rtl">

مشکل زمانی: شمارنده‌ها فقط زیاد می‌شوند، پس محبوبیت قدیمی تا ابد می‌ماند و ترند تازه را خفه می‌کند. برای سیستم ترند این قابل‌قبول نیست.

دو راه‌حل رایج در منبع آمده. اول، آرایه‌ای از اسکچ‌های پنجره‌ای—مثلاً شصت اسکچ یک‌دقیقه‌ای که برای یک ساعت با هم جمع می‌شوند و سطل منقضی دور ریخته می‌شود. دوم، زوال دوره‌ای: همه‌ی شمارنده‌ها را بر دو تقسیم کنید تا گذشته کم‌رنگ شود. هر دو <bdi dir="ltr">Time Window</bdi> را تازه نگه می‌دارند.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Distributed</div>
<h1 style="font-size:1.5rem">Distributed Processing: Exact Linear Merging</h1>
<div class="sc-lead">Identical w, d, hashes · Sketch_Global[i][j] = Σ Sketch_Server[i][j] · ship 54 KB not raw events</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="170" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server 1</text>
    <text x="115" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">54 KB sketch</text>
    <rect x="30" y="160" width="170" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server 2</text>
    <text x="115" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">54 KB sketch</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="230" y="100" width="170" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="315" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server 3</text>
    <text x="315" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">54 KB sketch</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <ScArrow :x1="410" :y1="150" :x2="500" :y2="150" color="#5eead4" :width="2" flow />
    <text x="455" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">sum cells</text>
  </g>
  <g class="sc-in" style="--d:.45s">
    <rect x="510" y="70" width="380" height="160" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
    <text x="700" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Aggregator</text>
    <text x="700" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Element-wise addition</text>
    <text x="700" y="190" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Linear Merging · Map-Reduce ready</text>
  </g>
</svg>
<!--
<div dir="rtl">

ادغام توزیع‌شده یکی از زیباترین خواص <bdi dir="ltr">Count-Min Sketch</bdi> است: ساختار خطی و جمع‌پذیر است. شرطش این است که همه‌ی سرورها <bdi dir="ltr">w</bdi>، <bdi dir="ltr">d</bdi> و توابع هش یکسان داشته باشند.

فرمول ساده است: هر خانه در اسکچ سراسری برابر مجموع همان خانه در اسکچ سرورهاست. به‌جای فرستادن گیگابایت رویداد خام، اسکچ‌های کوچک—مثلاً ۵۴ کیلوبایت—را به تجمیع‌کننده می‌فرستید. برای <bdi dir="ltr">map-reduce</bdi> و پردازش ناحیه‌ای عالی است. یادتان باشد <bdi dir="ltr">Conservative Update</bdi> این ادغامِ دقیقِ خطی را کمی پیچیده می‌کند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Probabilistic Trio</div>
<h1 style="font-size:1.45rem">Bloom Filter vs HyperLogLog vs Count-Min Sketch</h1>
<div class="sc-lead">Membership · Cardinality · Frequency — three different questions</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip" style="font-size:0.68rem">Bloom Filter</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Set Membership</div>
    <div class="sc-card-sub">Has item appeared?</div>
    <div class="mt-3 text-sm" style="color:#d5e0ee">Bit array · definitely not / possibly</div>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">HyperLogLog</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Cardinality</div>
    <div class="sc-card-sub">How many UNIQUE items?</div>
    <div class="mt-3 text-sm" style="color:#d5e0ee">Registers · distinct count</div>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Count-Min Sketch</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Frequency</div>
    <div class="sc-card-sub">How MANY TIMES?</div>
    <div class="mt-3 text-sm" style="color:#d5e0ee">Counter grid · estimate ≥ truth</div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.9rem; color:#eaf0f8">A 1-row, 1-bit Count-Min Sketch behaves like a single-hash Bloom filter</div>
</div>
<!--
<div dir="rtl">

سه‌گانه‌ی احتمالی را کنار هم بگذارید تا اشتباه نکنید کدام را کجا بگذارید. <bdi dir="ltr">Bloom Filter</bdi> عضویت را جواب می‌دهد: آیا این آیتم دیده شده؟ <bdi dir="ltr">HyperLogLog</bdi> کاردینالیتی را: در کل چند آیتم یکتا دیده‌ایم؟ <bdi dir="ltr">Count-Min Sketch</bdi> فراوانی را: این آیتم مشخص چند بار آمده؟

از نظر مفهومی هم‌خانواده‌اند و اغلب در یک سامانه‌ی استریم کنار هم زندگی می‌کنند. حتی می‌شود گفت یک <bdi dir="ltr">Count-Min Sketch</bdi> تک‌ردیفه با شمارنده‌ی یک‌بیتی مثل یک <bdi dir="ltr">Bloom filter</bdi> با یک هش رفتار می‌کند—ولی برای شمارش واقعی به شمارنده‌های چندبیتی و چند ردیف نیاز دارید. انتخاب ساختار را همیشه با سؤال سیستم شروع کنید، نه با مد روز یا نام آشنای الگوریتم.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">In Production</div>
<h1 style="font-size:1.5rem">Network Monitoring, Caching, and Redis</h1>
<div class="sc-lead">DDoS heavy-hitter IPs · rate limiters · Caffeine TinyLFU · Redis · Spark</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.8rem 0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Network Security</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.92rem">DDoS & heavy-hitter IP tracking in routers</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 0.95rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Rate Limiting</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.92rem">Client metering without per-client state</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 0.95rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Caffeine Cache</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.92rem">4-bit sketch estimates admission frequency (TinyLFU)</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 0.95rem">
    <div class="sc-chip good" style="font-size:0.68rem">Engines</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.92rem">Redis probabilistic module & Apache Spark</div>
  </div>
</div>
<!--
<div dir="rtl">

نمونه‌های تولید را سریع مرور کنید. در امنیت شبکه، روترها برای ردیابی آی‌پی‌های سنگین و تشخیص <bdi dir="ltr">DDoS</bdi> از اسکچ استفاده می‌کنند. در <bdi dir="ltr">rate limiting</bdi> می‌توان بدون نگه‌داشتن حالت برای هر کلاینت، درخواست‌ها را اندازه‌گیری کرد.

<bdi dir="ltr">Caffeine Cache</bdi> با اسکچ چهاربیتی در <bdi dir="ltr">TinyLFU</bdi> فرکانس پذیرش را تخمین می‌زند. موتورهایی مثل ماژول احتمالی <bdi dir="ltr">Redis</bdi> و <bdi dir="ltr">Apache Spark</bdi> هم اسکچ را برای تحلیل جریان و ستون‌های بزرگ در اختیار می‌گذارند. همه‌جا پیام یکی است: حافظه‌ی ثابت برای تخمین فراوانی در مقیاس.

</div>
-->

---
layout: default
class: sc
section: Anti-patterns
---

<div class="sc-kicker">When NOT</div>
<h1 style="font-size:1.55rem">When NOT to Use Count-Min Sketch</h1>
<div class="sc-lead">Exact billing · rare/long-tail items · full enumeration · tiny key sets</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card bad" style="padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Avoid</div>
    <div class="sc-list cons mt-3">
      <div class="item">Exact counts mandatory (billing, payments)</div>
      <div class="item">Tracking rare or long-tail items (error ≫ truth)</div>
    </div>
  </div>
  <div class="sc-card bad" style="padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Avoid</div>
    <div class="sc-list cons mt-3">
      <div class="item">Complete item enumeration required</div>
      <div class="item">Unique keys fit comfortably in a hash map</div>
    </div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.7rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#fde68a; font-weight:700">Use CMS for approximate heavy hitters — not for ledgers</div>
</div>
<!--
<div dir="rtl">

ضدالگوها را صریح بگویید. اگر شمارش دقیق اجباری است—صورتحساب، پرداخت، حسابداری—اسکچ را کنار بگذارید. اگر می‌خواهید رویداد نادر یا دم‌بلند را دقیق اندازه بگیرید، مرز خطای <bdi dir="ltr">ε · N</bdi> معمولاً از خود حقیقت بزرگ‌تر است.

اگر باید لیست کامل آیتم‌ها را پیمایش کنید، اسکچ کلید ندارد. و اگر همه‌ی کلیدهای یکتا راحت در یک <bdi dir="ltr">Hash Map</bdi> جا می‌شوند، پیچیدگی احتمالی ارزشش را ندارد. <bdi dir="ltr">Count-Min Sketch</bdi> برای تقریبیِ سنگین‌زن‌هاست، نه برای دفترکل.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Software Shape</div>
<h1 style="font-size:1.5rem">Code Architecture: Increment, Query, Merge</h1>
<div class="sc-lead">Row hashing · counter matrix · min query · linear merge · heap holds identities</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="50" width="190" height="190" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="125" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Hash</text>
    <text x="125" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">deterministic</text>
    <text x="125" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">per-row routing</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="250" y="50" width="190" height="190" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="345" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Matrix</text>
    <text x="345" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">increment cells</text>
    <text x="345" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">or merge by +</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="470" y="50" width="190" height="190" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="565" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Query</text>
    <text x="565" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">read d cells</text>
    <text x="565" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">return minimum</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="690" y="50" width="200" height="190" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="790" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Heap</text>
    <text x="790" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">external identities</text>
    <text x="790" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Top-K candidates</text>
  </g>
</svg>
<!--
<div dir="rtl">

معماری نرم‌افزاری را بدون اختراع کد خام جمع‌بندی کنید. هسته سه کار می‌کند: هش قطعیِ هر ردیف، افزایش خانه‌های ماتریس شمارنده، و پرس‌وجویی که به یافتن حداقل کاهش می‌یابد. ادغام هم جمع عنصر‌به‌عنصر ماتریس‌هاست.

جداسازی حالت را جدی بگیرید: اسکچ فقط شمارش را نگه می‌دارد؛ هیپ بیرونی هویت کاندیداها را. در سیستم‌های واقعی—از ماژول احتمالی ردیس تا اسکچ ستون در اسپارک—همین مرز تمیز تکرار می‌شود. بدنه‌ی کد منبع در فصل به‌صورت placeholder آمده؛ ما الگوریتم و ساختار را آموزش می‌دهیم، نه کتابخانه‌ی جعلی.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.45rem">Summary: Frequency Estimation at Scale</h1>
<div class="sc-lead">d × w grid · never underestimates · error ≤ ε·N with confidence 1−δ · powers streaming analytics</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Structure</div>
    <div class="sc-card-sub mt-2">d × w counters · row-independent hashes</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Guarantee</div>
    <div class="sc-card-sub mt-2">Never underestimates · collisions add noise ≥ 0</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Bounds</div>
    <div class="sc-card-sub mt-2">Error ≤ ε · N with confidence 1 − δ</div>
  </div>
  <div class="sc-card" style="padding:0.7rem 0.9rem">
    <div class="sc-chip" style="font-size:0.68rem">Systems</div>
    <div class="sc-card-sub mt-2">Heavy hitters · caching · stream analytics</div>
  </div>
</div>

<div class="sc-card good mt-3" style="padding:0.7rem 1rem; text-align:center">
  <div style="font-size:1.05rem; color:#a7f3d0; font-weight:800">Where do fixed-memory streaming counters fit in your stack?</div>
</div>
<!--
<div dir="rtl">

جمع‌بندی را در چند جمله‌ی سخن‌پذیر ببندید. <bdi dir="ltr">Count-Min Sketch</bdi> یک شبکه‌ی <bdi dir="ltr">d × w</bdi> با هش مستقل در هر ردیف است. شمارنده‌ها فقط بالا می‌روند؛ برخورد فقط نویز مثبت می‌گذارد؛ پس تخمین هرگز زیر حقیقت نمی‌آید. با گرفتن حداقل، نویز ردیف‌های آلوده کنار می‌رود.

اندازه را با <bdi dir="ltr">w = ⌈e / ε⌉</bdi> و <bdi dir="ltr">d = ⌈ln(1 / δ)⌉</bdi> ثابت می‌کنید تا خطا در حد <bdi dir="ltr">ε · N</bdi> با اطمینان <bdi dir="ltr">1 − δ</bdi> بماند. برای ترند زنده آن را با <bdi dir="ltr">Min-Heap</bdi> و پنجره‌ی زمانی جفت کنید؛ برای خوشه‌ها با <bdi dir="ltr">Linear Merging</bdi> اسکچ‌های کوچک را جمع کنید.

سؤال پایانی را بپرسید و کمی مکث کنید: در معماری خودشان، شمارنده‌های استریم با حافظه‌ی ثابت کجا جا دارند—مانیتورینگ شبکه، محدودیت نرخ، پذیرش کش، یا تحلیل جریان؟ ممنون که همراه بودید.

</div>
-->