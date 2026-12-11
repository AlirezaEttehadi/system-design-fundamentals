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

سلام، خوش اومدید به جلسه‌ی <bdi dir="ltr">Count-Min Sketch</bdi>. یه سؤال خیلی ساده هست که سیستم‌های استریم بزرگ مدام باهاش روبه‌رو می‌شن. این آیتم چند بار ظاهر شده؟ برای جریان کوچیک، یه <bdi dir="ltr">Hash Map</bdi> کافیه. ولی وقتی میلیون‌ها کلید یکتا میاد، نقشه باید هر کلید رو نگه داره و حافظه بی‌مرز رشد می‌کنه.

دو تا دنیا رو ببینید. این‌ور <bdi dir="ltr">Hash Map</bdi> هست که با هر هشتگ جدید بزرگ‌تر می‌شه. اون‌ور یه شبکه‌ی فشرده‌ی شمارنده‌ست که اندازه‌ش از قبل ثابته و به تعداد آیتم‌های یکتا وابسته نیست. <bdi dir="ltr">Count-Min Sketch</bdi> همین ایده‌ست. <bdi dir="ltr">Frequency Estimation</bdi> با حافظه‌ی ثابت، با خطای کنترل‌شده، و با یه ضمانت مهم که امروز دقیق بررسی می‌کنیم. هرگز کم‌برآورد نمی‌کنه.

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

سناریو رو باز کنیم. ویژگی هشتگ‌های ترند تو یه شبکه‌ی اجتماعی. هر دقیقه میلیون‌ها پست میاد و هر پست یه یا چند تا هشتگ داره. ساده‌ترین راه یه <bdi dir="ltr">Hash Map</bdi> هست. هشتگ می‌شه کلید، و مقدارش شمارنده.

تو مقیاس کوچیک خوب کار می‌کنه. ولی با رشد پلتفرم، تعداد هشتگ‌های یکتا منفجر می‌شه. بیشترشون فقط یه یا دو بار ظاهر می‌شن. غلط املایی، شوخی، یا رویداد یک‌باره. با این حال هر کلید یکتا هنوز یه ورودی تو نقشه می‌خواد، و ممکنه صدها میلیون کلید ذخیره کنید، در حالی که اکثرشون تقریباً به دردتون نمی‌خورن.

نکته اینه که لزوماً به شمارش دقیق همه نیاز ندارید. هدف اصلی پیدا کردن <bdi dir="ltr">Heavy Hitters</bdi> هست. هشتگ‌هایی که خیلی بیشتر از بقیه ظاهر می‌شن. بدون اینکه برای هر کلید حافظه اختصاص بدید.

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

<bdi dir="ltr">Count-Min Sketch</bdi> یه ساختار داده‌ی احتمالی فشرده برای <bdi dir="ltr">Frequency Estimation</bdi> هست. دو تا عملیات اصلی داره. <bdi dir="ltr">Add(item)</bdi> که رخداد رو ثبت می‌کنه، و <bdi dir="ltr">Query(item)</bdi> که برآورد تعداد رو برمی‌گردونه. رو اسلاید مسیر رو ببینید. جریان وارد می‌شه، شبکه به‌روز می‌شه، و پرس‌وجو یه تخمین بیرون می‌ده.

فرق حیاتی با نقشه اینه که خود آیتم‌ها رو ذخیره نمی‌کنه. فقط یه شبکه از شمارنده‌ها رو نگه می‌داره. برای همین حافظه‌ش به طول جریان یا تعداد کلیدهای یکتا وابسته نیست. نمی‌تونید از اسکچ بپرسید «الان چه کلیدهایی داخلن؟». فقط می‌تونید بگید «اگه این کلید رو قبلاً دیدم، تخمین تعدادش چیه؟»

تو اسلایدهای بعد می‌بینیم این شبکه چطور با هش‌های مستقل پر می‌شه، برخوردها چطور نویز مثبت می‌سازن، و چرا گرفتن حداقل، اسم ساختار رو می‌سازه.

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

معماری رو قدم‌به‌قدم باز کنیم. <bdi dir="ltr">Depth</bdi> یا <bdi dir="ltr">d</bdi> تعداد ردیف‌هاست. هر ردیف یه تابع هش مستقل داره. اینجا <bdi dir="ltr">h₁</bdi>، <bdi dir="ltr">h₂</bdi> و <bdi dir="ltr">h₃</bdi>. <bdi dir="ltr">Width</bdi> یا <bdi dir="ltr">w</bdi> تعداد ستون‌ها تو هر ردیفه. تو این مثال هشت ستون با اندیس صفر تا هفت.

مجموع شمارنده‌ها برابر <bdi dir="ltr">d × w</bdi> هست. اینجا بیست‌وچهار خانه. و همه‌شون از صفر شروع می‌شن. هر تابع هش کلید رو به یکی از ستون‌های همون ردیف می‌نگاره. استقلال هش‌ها بعداً برای فیلتر کردن نویز برخورد حیاتی می‌شه.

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

درج رو با <bdi dir="ltr">#java</bdi> دنبال کنید. هر ردیف تابع هش خودش رو داره. <bdi dir="ltr">h₁</bdi> به ستون ۲ می‌ره، <bdi dir="ltr">h₂</bdi> به ستون ۵، و <bdi dir="ltr">h₃</bdi> به ستون ۰. تو هر ردیف فقط همون یه خانه یه واحد زیاد می‌شه.

اگه <bdi dir="ltr">#java</bdi> سه بار تو جریان بیاد، هر سه شمارنده‌ی متناظر به ۳ می‌رسن. هنوز برخوردی نداریم. خانه‌های سبز فقط سیگنال خود جاوا رو دارن. اسلاید بعد یه کلید دیگه میاد و برخورد رو می‌بینیم.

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

حالا <bdi dir="ltr">#python</bdi> دو بار میاد. تو ردیف اول هش به همون ستون ۲ می‌خوره که قبلاً جاوا اون رو به ۳ رسونده بود. این <bdi dir="ltr">collision</bdi> هست. اون خانه از ۳ به ۵ می‌ره، چون سیگنال هر دو کلید روی یه شمارنده جمع می‌شه.

ولی تو ردیف‌های دوم و سوم، پایتون به ستون‌های ۱ و ۶ می‌ره و از جاوا جدا می‌مونه. پس برخورد فقط بعضی ردیف‌ها رو آلوده می‌کنه، نه همه‌شون رو. همین <bdi dir="ltr">asymmetry</bdi> بعداً با گرفتن حداقل، نویز رو دور می‌ریزه.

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

برای پرس‌وجوی <bdi dir="ltr">#java</bdi> دوباره همون سه تا هش رو می‌زنید و سه تا شمارنده رو می‌خونید. ۵ از ردیف اول، ۳ از ردیف دوم، و ۳ از ردیف سوم. فرمول تخمین ساده‌ست. حداقل این مقدارها. اینجا حداقل برابر ۳ هست. همون تعداد واقعی جاوا.

ردیف اول به‌خاطر برخورد با پایتون باد کرده و ۵ نشون می‌ده، ولی ردیف‌های دیگه تمیز موندن. گرفتن حداقل دقیقاً نویز برخورد رو دور می‌ریزه و نزدیک‌ترین برآورد بالای عدد واقعی رو نگه می‌داره. اسم ساختار از همین عملیات میاد. <bdi dir="ltr">Count</bdi> برای شمارنده‌ها، <bdi dir="ltr">Min</bdi> برای این کاهش. اگه فقط یه ردیف داشتید، مجبور بودید همون ۵ آلوده رو باور کنید.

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

ضمانت پایه رو با ریاضی ببینیم. شمارنده‌ها فقط زیاد می‌شن و هیچ‌وقت کم نمی‌شن. هر برخورد فقط نویز مثبت اضافه می‌کنه. یعنی <bdi dir="ltr">+c</bdi> که بزرگ‌تر یا مساوی صفره. پس هر شمارنده‌ی متناظر با یه آیتم، حداقل برابر تعداد واقعی اون آیتمه.

وقتی حداقل رو بین ردیف‌ها می‌گیرید، باز هم زیر عدد واقعی نمی‌رید. فقط نزدیک‌ترین برآورد بالای عدد واقعی رو برمی‌دارید. به زبون دیگه، <bdi dir="ltr">Overestimation</bdi> ممکنه، ولی کم‌برآورد تو طراحی استاندارد پیش نمیاد. این خاصیت برای سیستم‌هایی که نباید چیزی رو «کمتر از واقعیت» ببینن، خیلی به درد می‌خوره.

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

حالا ببینید <bdi dir="ltr">Overestimation</bdi> از کجا میاد. <bdi dir="ltr">#golang</bdi> هیچ‌وقت تو جریان نبوده، ولی هش‌هاش اتفاقی به خانه‌های شلوغ می‌خورن. ستون ۲ با مقدار ۵، ستون ۱ با مقدار ۲، و ستون ۰ با مقدار ۳. حداقل برابر ۲ هست. یه شمارش شبح.

نکته‌ی کلیدی اینه. خطای مثبت فقط وقتی ظاهر می‌شه که تو همه‌ی ردیف‌ها به شمارنده‌ی اشغال‌شده برخورد کنید. اگه حتی یه ردیف خانه‌ی خالی بده، حداقل صفر می‌شه و شبح از بین می‌ره. اسلاید بعد می‌بینیم چرا عمق بیشتر این احتمال رو سریع کم می‌کنه.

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

چرا چند تا ردیف مهمه؟ با یه ردیف، هر برخورد مستقیم خطا می‌سازه. با چند تا ردیف مستقل، دو تا آیتم باید تو همه‌ی توابع هش هم‌زمان به یه ستون بخورن تا حداقل رو خراب کنن. احتمال این هم‌پوشانی با هر ردیف اضافه، سریع کم می‌شه.

شهود مهندسی رو نگه دارید. <bdi dir="ltr">Width</bdi> مرز خطا رو کنترل می‌کنه. ستون‌های بیشتر یعنی برخورد کمتر تو هر ردیف. <bdi dir="ltr">Depth</bdi> اطمینان رو بالا می‌بره. ردیف‌های بیشتر یعنی احتمال شکست هم‌زمان تو همه ردیف‌ها کوچک‌تر می‌شه. اسلاید بعد همین رو با ε و δ فرمول می‌کنیم.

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

فرمول اندازه‌گذاری رسمی رو باز کنیم. می‌خوایم با احتمال حداقل <bdi dir="ltr">1 − δ</bdi>، تخمین از تعداد واقعی به‌علاوه‌ی <bdi dir="ltr">ε · N</bdi> بیشتر نشه. جایی که <bdi dir="ltr">N</bdi> حجم کل جریانه، نه تعداد یه آیتم.

<bdi dir="ltr">Width</bdi> از ثابت نپر و ε میاد. <bdi dir="ltr">w = ⌈e / ε⌉</bdi> که تقریباً <bdi dir="ltr">⌈2.718 / ε⌉</bdi> هست. <bdi dir="ltr">Depth</bdi> از لگاریتم طبیعی میاد. <bdi dir="ltr">d = ⌈ln(1 / δ)⌉</bdi>. ε سقف خطای نسبی به کل جریان رو می‌ذاره. δ احتمال شکست ضمانت رو. تنگ‌تر کردن ε جدول رو پهن‌تر می‌کنه. کوچیک کردن δ جدول رو عمیق‌تر می‌کنه.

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

عددهای مهندسی رو مرور کنیم. پیکربندی استاندارد، خطای یک‌دهم درصد و اطمینان نودونه درصد، عرض حدود ۲۷۱۹ و عمق ۵ می‌ده. با شمارنده‌ی چهاربایتی حدود ۵۴ کیلوبایت. پروفایل خشن حدود ۳٫۳ کیلوبایت هست و دقت خیلی بالا تا حدود ۱۰٫۹ مگابایت می‌ره.

دو برابر کردن عرض، مرز خطا رو تقریباً نصف می‌کنه. اضافه کردن عمق اطمینان رو بالا می‌بره. مهم‌تر از همه، این حافظه ثابته. چه هزار تا آیتم ببینید چه یه میلیارد. برعکس <bdi dir="ltr">Hash Map</bdi>، اسکچ با رشد کلیدهای یکتا باد نمی‌کنه.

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

یه <bdi dir="ltr">nuance</bdi> حیاتی. مرز خطا <bdi dir="ltr">ε · N</bdi> هست. نسبت به حجم کل جریان، نه نسبت به تعداد خود آیتم. اگه <bdi dir="ltr">N</bdi> صد میلیون باشه و ε یک‌دهم درصد، حداکثر خطا حدود صد هزاره.

برای یه هشتگ محبوب با پنج میلیون رخداد، صد هزار خطا حدود دو درصده و برای رتبه‌بندی ترند قابل قبوله. برای یه کلید دم‌بلند با پنجاه رخداد، همون صد هزار براش فاجعه‌ست. پس <bdi dir="ltr">Count-Min Sketch</bdi> برای <bdi dir="ltr">Heavy Hitters</bdi> عالیه و برای برآورد رویدادهای نادر نامطمئنه.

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

<bdi dir="ltr">Conservative Update</bdi> یه بهینه‌سازی باهوشه. به‌جای اینکه همه‌ی شمارنده‌های نگاشته‌شده رو کورکورانه زیاد کنید، اول اون‌ها رو می‌خونید، حداقل رو پیدا می‌کنید، و فقط خانه‌هایی رو که برابر همون حداقل‌ان یه واحد بالا می‌برید.

تو مثال <bdi dir="ltr">[5, 3, 3]</bdi>، فقط دو تا خانه‌ی ۳ به ۴ می‌رن و ۵ دست‌نخورده می‌مونه. این کار تورم برخورد رو کم می‌کنه. بهایش اینه که قبل از نوشتن باید بخونید، و ادغام دقیق اسکچ‌های توزیع‌شده یه کم سخت‌تر می‌شه، چون به‌روزرسانی دیگه خطیِ ساده نیست.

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

محدودیت مهم اسکچ رو حل کنیم. تخمین می‌ده، ولی نمی‌تونه لیست آیتم‌ها رو برگردونه، چون کلیدها رو نگه نمی‌داره. راه‌حل کلاسیک جفت کردنش با یه <bdi dir="ltr">Min-Heap</bdi> کوچیک برای <bdi dir="ltr">Top-K</bdi> هست. مثلاً ده یا پنجاه تا کاندیدا.

جریان هم به اسکچ می‌ره هم به هیپ کاندیدا. بعد از هر <bdi dir="ltr">Add</bdi>، برآورد رو از اسکچ می‌پرسید. اگه از حداقل هیپ بیشتر باشه، ریشه عوض می‌شه و هویت جدید وارد می‌شه. هیپ هویت‌ها رو نگه می‌داره. اسکچ شمارش تقریبی رو. حافظه‌ی اضافه ناچیزه و برای ترندهای زنده کافیه. بدون این جفت، اسکچ به‌تنهایی هیچ‌وقت نمی‌گه «الان چه چیزی ترندِ؟»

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

مشکل زمان. شمارنده‌ها فقط زیاد می‌شن، پس محبوبیت قدیمی تا ابد می‌مونه و ترند تازه رو خفه می‌کنه. برای سیستم ترند این قابل قبول نیست.

دو تا راه‌حل رایج تو منبع اومده. اول، آرایه‌ای از اسکچ‌های پنجره‌ای. مثلاً شصت تا اسکچ یک‌دقیقه‌ای که برای یه ساعت با هم جمع می‌شن، و سطل منقضی دور ریخته می‌شه. دوم، زوال دوره‌ای. همه‌ی شمارنده‌ها رو بر دو تقسیم کنید تا گذشته کم‌رنگ بشه. هر دو <bdi dir="ltr">Time Window</bdi> رو تازه نگه می‌دارن.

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

ادغام توزیع‌شده یکی از قشنگ‌ترین خاصیت‌های <bdi dir="ltr">Count-Min Sketch</bdi> هست. ساختار خطی و جمع‌پذیره. شرطش اینه که همه‌ی سرورها <bdi dir="ltr">w</bdi>، <bdi dir="ltr">d</bdi> و توابع هش یکسان داشته باشن.

فرمول ساده‌ست. هر خانه تو اسکچ سراسری برابر مجموع همون خانه تو اسکچ سرورهاست. به‌جای فرستادن گیگابایت رویداد خام، اسکچ‌های کوچیک، مثلاً ۵۴ کیلوبایت، رو به تجمیع‌کننده می‌فرستید. برای <bdi dir="ltr">map-reduce</bdi> و پردازش ناحیه‌ای عالیه. یادتون باشه <bdi dir="ltr">Conservative Update</bdi> این ادغامِ دقیقِ خطی رو یه کم پیچیده می‌کنه.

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

سه‌گانه‌ی احتمالی رو کنار هم بذارید تا اشتباه نکنید کدوم رو کجا بذارید. <bdi dir="ltr">Bloom Filter</bdi> عضویت رو جواب می‌ده. آیا این آیتم دیده شده؟ <bdi dir="ltr">HyperLogLog</bdi> کاردینالیتی رو. تو کل چند تا آیتم یکتا دیدیم؟ <bdi dir="ltr">Count-Min Sketch</bdi> فراوانی رو. این آیتم مشخص چند بار اومده؟

از نظر مفهومی هم‌خانواده‌ان و اغلب تو یه سامانه‌ی استریم کنار هم زندگی می‌کنن. حتی می‌شه گفت یه <bdi dir="ltr">Count-Min Sketch</bdi> تک‌ردیفه با شمارنده‌ی یک‌بیتی مثل یه <bdi dir="ltr">Bloom filter</bdi> با یه هش رفتار می‌کنه. ولی برای شمارش واقعی به شمارنده‌های چندبیتی و چند ردیف نیاز دارید. انتخاب ساختار رو همیشه با سؤال سیستم شروع کنید، نه با مد روز یا اسم آشنای الگوریتم.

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

نمونه‌های تولید رو سریع مرور کنیم. تو امنیت شبکه، روترها برای ردیابی آی‌پی‌های سنگین و تشخیص <bdi dir="ltr">DDoS</bdi> از اسکچ استفاده می‌کنن. تو <bdi dir="ltr">rate limiting</bdi> می‌شه بدون نگه داشتن حالت برای هر کلاینت، درخواست‌ها رو اندازه گرفت.

<bdi dir="ltr">Caffeine Cache</bdi> با اسکچ چهاربیتی تو <bdi dir="ltr">TinyLFU</bdi> فرکانس پذیرش رو تخمین می‌زنه. موتورهایی مثل ماژول احتمالی <bdi dir="ltr">Redis</bdi> و <bdi dir="ltr">Apache Spark</bdi> هم اسکچ رو برای تحلیل جریان و ستون‌های بزرگ در اختیار می‌ذارن. همه‌جا پیام یکیه. حافظه‌ی ثابت برای تخمین فراوانی تو مقیاس.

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

ضدالگوها رو واضح بگیم. اگه شمارش دقیق اجباریه، صورتحساب، پرداخت، حسابداری، اسکچ رو کنار بذارید. اگه می‌خواید رویداد نادر یا دم‌بلند رو دقیق اندازه بگیرید، مرز خطای <bdi dir="ltr">ε · N</bdi> معمولاً از خود عدد واقعی بزرگ‌تره.

اگه باید لیست کامل آیتم‌ها رو پیمایش کنید، اسکچ کلید نداره. و اگه همه‌ی کلیدهای یکتا راحت تو یه <bdi dir="ltr">Hash Map</bdi> جا می‌شن، پیچیدگی احتمالی ارزشش رو نداره. <bdi dir="ltr">Count-Min Sketch</bdi> برای تقریبیِ سنگین‌زن‌هاست، نه برای دفترکل.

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

معماری نرم‌افزاری رو بدون اختراع کد خام جمع کنیم. هسته سه تا کار می‌کنه. هش قطعیِ هر ردیف، افزایش خانه‌های ماتریس شمارنده، و پرس‌وجویی که به پیدا کردن حداقل کاهش پیدا می‌کنه. ادغام هم جمع عنصر‌به‌عنصر ماتریس‌هاست.

جداسازی حالت رو جدی بگیرید. اسکچ فقط شمارش رو نگه می‌داره. هیپ بیرونی هویت کاندیداها رو. تو سیستم‌های واقعی، از ماژول احتمالی ردیس تا اسکچ ستون تو اسپارک، همین مرز تمیز تکرار می‌شه. بدنه‌ی کد منبع تو فصل به‌صورت <bdi dir="ltr">placeholder</bdi> اومده. ما الگوریتم و ساختار رو درس می‌دیم، نه کتابخانه‌ی جعلی.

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

جمع کنیم. <bdi dir="ltr">Count-Min Sketch</bdi> یه شبکه‌ی <bdi dir="ltr">d × w</bdi> هست با هش مستقل تو هر ردیف. شمارنده‌ها فقط بالا می‌رن. برخورد فقط نویز مثبت می‌ذاره. پس تخمین هیچ‌وقت زیر عدد واقعی نمیاد. با گرفتن حداقل، نویز ردیف‌های آلوده کنار می‌ره.

اندازه رو با <bdi dir="ltr">w = ⌈e / ε⌉</bdi> و <bdi dir="ltr">d = ⌈ln(1 / δ)⌉</bdi> ثابت می‌کنید تا خطا تو حد <bdi dir="ltr">ε · N</bdi> با اطمینان <bdi dir="ltr">1 − δ</bdi> بمونه. برای ترند زنده اون رو با <bdi dir="ltr">Min-Heap</bdi> و پنجره‌ی زمانی جفت کنید. برای خوشه‌ها با <bdi dir="ltr">Linear Merging</bdi> اسکچ‌های کوچیک رو جمع کنید.

این سؤال رو از خودتون بپرسید و یه لحظه مکث کنید. تو معماری خودتون، شمارنده‌های استریم با حافظه‌ی ثابت کجا جا دارن؟ مانیتورینگ شبکه، محدودیت نرخ، پذیرش کش، یا تحلیل جریان؟ ممنون که همراه بودید.

</div>
-->