---
theme: default
title: A/B Testing Infrastructure
info: |
  A/B Testing Infrastructure: Reliable assignment, exposure, and analysis at
  scale — System Design Fundamentals, Session 144. A Persian-narrated
  educational video covering concurrent control/treatment comparison,
  experiment configuration and metric types, deterministic hashing and sticky
  ramp-up, randomization units, exposure vs assignment, event pipelines,
  conversion windows, statistical uncertainty, sample-size planning, peeking
  controls, guardrails, experiment layers, novelty and SRM pitfalls, and how
  A/B tests differ from canaries and feature flags. All slide text is English;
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
  ogTitle: A/B Testing Infrastructure — Reliable Experiments at Scale
  ogDescription: Assignment, exposure logging, pipelines, and trustworthy analysis
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 144</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Experimentation</div>
<h1 style="font-size: 1.4rem; line-height: 1.12">A/B Testing<br><span style="color:#f4c14a">Infrastructure</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Reliable assignment, exposure, and analysis at scale
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Same period · same outside world</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="20" y="50" width="190" height="180" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="115" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Control</text>
    <rect x="50" y="105" width="130" height="70" rx="10" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" />
    <text x="115" y="135" text-anchor="middle" fill="#7dd3fc" style="font-size:12px" font-weight="700">Checkout A</text>
    <text x="115" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Existing design</text>
    <text x="115" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Email · outage · holiday</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="250" y="50" width="190" height="180" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="345" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Treatment</text>
    <rect x="280" y="105" width="130" height="70" rx="10" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="345" y="135" text-anchor="middle" fill="#34d399" style="font-size:12px" font-weight="700">Checkout B</text>
    <text x="345" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Redesign</text>
    <text x="345" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Email · outage · holiday</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="70" y="250" width="320" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="230" y="273" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Compare concurrently — not before vs after</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و چهل‌وچهارم از مجموعه‌ی ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨A/B Testing Infrastructure⁩. چطور اثر یه ویژگی رو از نویز دنیای بیرون جدا کنیم.

فرض کنید طراحی جدید ⁨checkout⁩ رو دیروز منتشر کردید و نرخ خرید حدود سه درصد رفته بالا. واقعاً طراحی بهتر شده؟ شاید همون روز ایمیل تخفیف رفته، رقیب قطعی داشته، یا فصل تعطیلات شروع شده. مقایسه‌ی قبل و بعد این عامل‌ها رو قاطی می‌کنه. روی اسلاید دو تا تجربه‌ی هم‌زمان می‌بینید، ⁨Control⁩ و ⁨Treatment⁩، که هر دو زیر همون شرایط بیرونی‌ان. تو این دوازده تا پانزده دقیقه‌ی بعدی می‌بینیم این مقایسه با اختصاص تصادفی، ثبت ⁨exposure⁩، خط لوله‌ی رویداد، و تحلیل آماری چطور می‌شه بهش اعتماد کرد.

</div>
-->

---
layout: default
class: sc
section: Confounders
---

<div class="sc-kicker">Causal Confusion</div>

# Why Before-and-After Comparisons Mislead

<div class="sc-lead">A rising purchase line after launch does not isolate the redesign’s effect.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="60" y1="220" x2="880" y2="220" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="40" x2="60" y2="220" stroke="#2a3f5c" stroke-width="2" />
    <text x="40" y="50" fill="#93a6bd" style="font-size:11px">Rate</text>
    <path d="M80 190 C180 185, 250 170, 320 155 C400 135, 480 120, 560 95 C640 75, 740 70, 850 55" fill="none" stroke="#f4c14a" stroke-width="3" />
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <line x1="280" y1="50" x2="280" y2="220" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="6 4" />
    <text x="280" y="38" text-anchor="middle" fill="#7dd3fc" style="font-size:11px" font-weight="700">Redesign live</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="360" y="70" width="120" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="420" y="89" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Discount email</text>
    <rect x="520" y="110" width="130" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="585" y="129" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Competitor outage</text>
    <rect x="680" y="145" width="100" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="730" y="164" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Holiday</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <text x="490" y="255" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Temporal correlation ≠ causal contribution of the redesign</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این تله‌ی کلاسیکه. خط طلایی نرخ خرید بعد از انتشار می‌ره بالا، ولی هم‌زمان ایمیل تخفیف، قطعی رقیب، و تعطیلات هم هستن. هم‌زمان بودن روی تقویم، سهم علّی طراحی رو جدا نمی‌کنه. شاید کمپین بازاریابی کار کرده باشه.

برای جدا کردن اثر ویژگی، به مقایسه‌ی هم‌زمان نیاز داریم. گروه‌هایی توی یه بازه، زیر همون شرایط، با تجربه‌های متفاوت. اسلاید بعد همین مدل رو معرفی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Concurrent
---

<div class="sc-kicker">Core Idea</div>

# The A/B Test: A Concurrent Comparison

<div class="sc-lead">Random assignment → comparable groups under shared external conditions.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="80" width="160" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="110" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Eligible users</text>
    <text x="110" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same period</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="200" :y1="110" :x2="280" :y2="70" color="#7dd3fc" :width="2.2" />
    <ScArrow :x1="200" :y1="140" :x2="280" :y2="180" color="#34d399" :width="2.2" />
    <text x="235" y="125" fill="#fde68a" style="font-size:11px" font-weight="700">Random</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="290" y="30" width="220" height="85" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="400" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Control</text>
    <text x="400" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Existing design</text>
    <rect x="290" y="150" width="220" height="85" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="400" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Treatment</text>
    <text x="400" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">New design</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="560" y="70" width="330" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="725" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Shared confounders</text>
    <text x="725" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Marketing · competitor · season</text>
    <text x="725" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Stronger inference — not automatic proof</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایده‌ی هسته‌ای ⁨A/B test⁩ اینه. کاربرهای واجد شرایط رو تصادفی می‌دید به ⁨Control⁩ و ⁨Treatment⁩ و هر دو رو هم‌زمان اجرا می‌کنید. گروه‌ها شبیه می‌مونن و شرایط بیرونی روی هر دو اثر مشابه داره، پس اختلاف متریک بیشتر به خود تغییر نسبت داده می‌شه.

این نتیجه‌گیری رو قوی‌تر می‌کنه. یعنی هر نتیجه اثبات علّی مطلق نیست. طراحی آزمایش و کیفیت داده مهمن. برای مقیاس، فقط سوئیچ رابط کافی نیست. پلتفرم چندجزئی لازم دارید.

</div>
-->

---
layout: default
class: sc
section: Platform
---

<div class="sc-kicker">Platform Architecture</div>

# Five Components of the Platform

<div class="sc-lead">Beyond a UI toggle — configuration through trustworthy decisions.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="70" width="155" height="100" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="87" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Experiment</text>
    <text x="87" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Configuration</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="170" :y1="120" :x2="195" :y2="120" color="#93a6bd" :width="2" />
    <rect x="200" y="70" width="140" height="100" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="270" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Assignment</text>
    <text x="270" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Service</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="345" :y1="120" :x2="370" :y2="120" color="#93a6bd" :width="2" />
    <rect x="375" y="70" width="140" height="100" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="445" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Exposure</text>
    <text x="445" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Logging</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="520" :y1="120" :x2="545" :y2="120" color="#93a6bd" :width="2" />
    <rect x="550" y="55" width="160" height="130" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="630" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Event Pipeline</text>
    <text x="630" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Kafka → Warehouse</text>
    <text x="630" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">(example path)</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="715" :y1="120" :x2="740" :y2="120" color="#93a6bd" :width="2" />
    <rect x="745" y="70" width="155" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="822" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Analysis</text>
    <text x="822" y="130" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">System</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پلتفرم معمولاً پنج تا قطعه داره. ⁨Experiment Configuration⁩ اسم، واریانت‌ها، ترافیک، هدف‌گیری و متریک‌ها رو تعریف می‌کنه. ⁨Assignment Service⁩ واریانت رو انتخاب می‌کنه. ⁨Exposure Logging⁩ ثبت می‌کنه که کاربر واقعاً دیده.

رویدادها از صف، مثلاً ⁨Kafka⁩، می‌رن به ⁨Warehouse⁩. ⁨Kafka⁩ الزامی نیست، الگوی رایج حجم بالاست. ⁨Analysis System⁩ اکسپوژر رو به پیامد وصل می‌کنه. بدون این زنجیره، سوئیچ فقط ترافیک رو می‌شکافه. بعد می‌ریم سراغ پیکربندی.

</div>
-->

---
layout: default
class: sc
section: Config
---

<div class="sc-kicker">Experiment Spec</div>

# Experiment Configuration and Metrics

<div class="sc-lead">Declare variants, traffic, eligibility — and lock the primary metric before launch.</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#bae6fd">Example config</div>
    <div class="sc-card-sub mt-1" style="font-size:0.72rem; line-height:1.45">
      <span class="sc-mono">id:</span> checkout_redesign_q3<br>
      <span class="sc-mono">variants:</span> control · treatment<br>
      <span class="sc-mono">traffic:</span> 50% / 50% of eligible<br>
      <span class="sc-mono">eligibility:</span> logged-in · region=US<br>
      <span class="sc-mono">metrics:</span> predeclared before start
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.45rem 0.6rem">
    <table class="sc-table" style="font-size:0.72rem; width:100%">
      <thead>
        <tr><th>Type</th><th>Role</th></tr>
      </thead>
      <tbody>
        <tr><td style="color:#fde68a">Primary</td><td>Decision metric · pick first</td></tr>
        <tr><td style="color:#fecaca">Guardrail</td><td>Must not worsen harmfully</td></tr>
        <tr><td style="color:#bae6fd">Secondary</td><td>Supporting outcomes</td></tr>
        <tr><td style="color:#c7d2fe">Diagnostic</td><td>Explain how / where</td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پیکربندی مشخص می‌کنه چی رو می‌سنجید. شناسه، واریانت‌ها، سهم ترافیک، قانون‌های واجد شرایطی، و متریک‌های از پیش اعلام‌شده. ⁨Primary⁩ متریک تصمیمی و باید قبل از لانچ قفل بشه. گشتن بین ده‌ها متریک بعداً برد شانسی می‌سازه.

⁨Guardrail⁩ مرز آسیبه. ⁨Secondary⁩ پشتیبان. ⁨Diagnostic⁩ مسیر اثر رو توضیح می‌ده. اسلاید بعد اختصاص قطعی با هش رو نشون می‌ده، بدون پایگاه اختصاص.

</div>
-->

---
layout: default
class: sc
section: Hashing
---

<div class="sc-kicker">Assignment Engine</div>

# Deterministic Assignment by Hashing

<div class="sc-lead"><span class="sc-mono" style="font-size:1.05rem; color:#fde68a">hash(experimentId + unitId) → bucket → variant</span></div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="280" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="170" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">hash(expId + unitId)</text>
    <text x="170" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Same inputs → same output everywhere</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="320" :y1="65" :x2="380" :y2="65" color="#93a6bd" :width="2" />
    <rect x="390" y="30" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="470" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Bucket 0–99</text>
    <text x="470" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Example mapping</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="560" :y1="65" :x2="610" :y2="65" color="#93a6bd" :width="2" />
    <rect x="620" y="20" width="270" height="90" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="755" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Map to variant</text>
    <text x="755" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">0–39 control · 40–79 treatment</text>
    <text x="755" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">80–99 not in experiment</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="80" y="150" width="760" height="80" rx="12" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="460" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">No assignment database required — any server recalculates the same variant</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Distinct experimentId → uncorrelated splits across experiments</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اختصاص قطعی با هش کار می‌کنه. ⁨hash(experimentId + unitId)⁩ رو به باکت نگاشت می‌کنید، مثلاً صفر تا نودونه، و بازه‌ی باکت‌ها رو می‌دید به واریانت. توی مثال ساده‌شده‌ی اسلاید، چهل باکت ⁨control⁩، چهل ⁨treatment⁩، و بیست تا خارج از آزمایشن. تخصیص واقعی ممکنه بازه‌های دیگه‌ای داشته باشه.

چون ورودی‌ها ثابتن، همه‌ی سرورها همون نتیجه رو حساب می‌کنن و پایگاه اختصاص لازم نیست. شناسه‌ی آزمایش متفاوت، شکاف آزمایش‌های مختلف رو ناهمبسته نگه می‌داره. اسلاید بعد می‌گه همین ثبات چطور ⁨ramp-up⁩ امن و ⁨holdout⁩ سراسری رو ممکن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Sticky
---

<div class="sc-kicker">Consistency</div>

# Sticky Assignments, Ramp-Up, and Holdouts

<div class="sc-lead">Keep exposed users stable · grow by adding buckets · reserve a global holdout.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="35" width="280" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="160" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Sticky across visits</text>
    <text x="160" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same unit → same variant</text>
    <text x="160" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">No flicker between A and B</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="320" y="35" width="280" height="100" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Stable ramp-up</text>
    <text x="460" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Add new buckets only</text>
    <text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Already-exposed users stay put</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="620" y="35" width="280" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="760" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Global holdout</text>
    <text x="760" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Enters no experiment</text>
    <text x="760" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Long-term combined effect</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="170" width="680" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Ramp mechanics vary by platform — principle: do not reshuffle exposed users</text>
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Holdout answers: what is the cumulative impact of shipping many wins?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اختصاص باید چسبنده باشه تا چشمک‌زدن و نویز اندازه‌گیری پیش نیاد. توی ⁨ramp-up⁩ امن، باکت جدید اضافه می‌کنید. کسایی که قبلاً دیدن جابه‌جا نمی‌شن. جزئیات پلتفرم‌ها فرق داره. اصل اینه که کاربرهای اکسپوزشده رو دوباره قاطی نکنید.

⁨Global holdout⁩ وارد هیچ آزمایشی نمی‌شه تا اثر بلندمدت مجموع انتشارها سنجیده بشه. بدون اون، خط پایه‌ی واقعی گم می‌شه. بعد واحد تصادفی‌سازی رو انتخاب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Unit
---

<div class="sc-kicker">Randomization Unit</div>

# Choosing the Randomization Unit

<div class="sc-lead">The experiment question picks the unit — analysis must respect it.</div>

<table class="sc-table mt-2 sc-in" style="--d:.06s; font-size:0.78rem">
  <thead>
    <tr>
      <th>Unit</th>
      <th>Best for</th>
      <th>Trade-off</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#bae6fd; font-weight:700">User ID</td>
      <td>Logged-in products</td>
      <td>Stable across devices · unavailable when anonymous</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0; font-weight:700">Device / cookie ID</td>
      <td>Anonymous visitors</td>
      <td>Same person, multiple devices → different assignments</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td style="color:#fde68a; font-weight:700">Session</td>
      <td>Session-specific tests (e.g. search ranking)</td>
      <td>Same person can switch variants across sessions</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

واحد رو عمداً انتخاب کنید. ⁨User ID⁩ برای محصول ورودکرده پایداره، ولی برای ناشناس در دسترس نیست. ⁨Device/cookie ID⁩ برای ناشناس کار می‌کنه. یه نفر روی چند دستگاه ممکنه اختصاص متفاوت بگیره.

⁨Session⁩ برای آزمون‌هایی مثل رتبه‌بندی جستجو مناسبه. همون فرد بین نشست‌ها می‌تونه واریانت عوض کنه. تحلیل باید همون واحد رو رعایت کنه. مرز بعدی: اختصاص با دیدن واقعی یکی نیست.

</div>
-->

---
layout: default
class: sc
section: Exposure
---

<div class="sc-kicker">Critical Distinction</div>

# Assignment Is Not Exposure

<div class="sc-lead">Analyze users who actually reached the experiment — not everyone merely assigned.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="40" width="800" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">100,000 assigned</text>
    <text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Example · hash says control or treatment</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="460" :y1="115" :x2="460" :y2="145" color="#93a6bd" :width="2" />
    <rect x="60" y="150" width="280" height="85" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="200" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">10,000 exposed</text>
    <text x="200" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reached checkout · saw a design</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="580" y="150" width="280" height="85" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="720" y="185" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">90,000 never saw it</text>
    <text x="720" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Dilute effect if analyzed as treated</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه مثال، نه قانون جهانی. صد هزار نفر اختصاص می‌گیرن، فقط ده هزار نفر به ⁨checkout⁩ می‌رسن و طراحی رو می‌بینن. نود هزار نفر هیچ‌کدوم رو ندیدن. اگه همه‌ی اختصاص‌یافته‌ها رو تحلیل کنید، اثر رقیق می‌شه.

محاسبه‌ی اختصاص یه چیزه. ثبت برخورد واقعی، همون ⁨exposure⁩، یه چیز دیگه‌ست. تحلیل باید روی اکسپوزشده‌ها تمرکز کنه. بعد حداقل فیلدهای رویداد اکسپوژر رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Telemetry</div>

# Exposure Event Schema

<div class="sc-lead">Log at the moment the experience is actually shown — not on every request.</div>

<div class="sc-card sc-in mt-2" style="--d:.06s; padding:0.85rem 1.1rem">
<pre class="sc-mono" style="font-size:0.9rem; line-height:1.55; margin:0; color:#a7f3d0; white-space:pre-wrap">exposure_event = {
  userId:       "u_18492",
  experimentId: "checkout_redesign_q3",
  variant:      "treatment",
  timestamp:    "2024-09-12T14:03:11Z"
}</pre>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Minimum join keys</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Who · which experiment · which variant · when</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Emit on encounter</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Checkout rendered · not homepage bounce</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رویداد ⁨exposure⁩ حداقل می‌گه کی، کدوم آزمایش، کدوم واریانت، و کی تجربه رو دیده. این پل اتصال به رفتار بعدیه. زمان ثبت باید لحظه‌ی نمایش واقعی باشه، مثلاً رندر ⁨checkout⁩، نه هر درخواست سایت.

لاگ زودهنگام دوباره نادیده‌ها رو می‌ندازه توی تحلیل. لاگ ناقص نمونه رو می‌سوزونه. با اکسپوژر درست، نوبت جمع‌آوری کارهایی می‌رسه که کاربر انجام می‌ده.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Behavioral Data</div>

# Event Collection and Data Flow

<div class="sc-lead">Actions flow through a queue into a warehouse — Kafka is a common example, not a mandate.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="150" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="95" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Browser</text>
    <text x="95" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">clicks · cart</text>
    <rect x="20" y="115" width="150" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="95" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Mobile</text>
    <text x="95" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">taps · purchase</text>
    <rect x="20" y="190" width="150" height="60" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="95" y="215" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Backend</text>
    <text x="95" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">orders · refunds</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="175" :y1="70" :x2="400" :y2="115" color="#93a6bd" :width="1.8" />
    <ScArrow :x1="175" :y1="145" :x2="400" :y2="130" color="#93a6bd" :width="1.8" />
    <ScArrow :x1="175" :y1="220" :x2="400" :y2="145" color="#93a6bd" :width="1.8" />
    <rect x="410" y="80" width="200" height="100" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="2" />
    <text x="510" y="120" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Event queue</text>
    <text x="510" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. Kafka</text>
    <text x="510" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">High-volume buffer</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="620" :y1="130" :x2="680" :y2="130" color="#93a6bd" :width="2" />
    <rect x="690" y="80" width="210" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="795" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Warehouse</text>
    <text x="795" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Join · aggregate</text>
    <text x="795" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Analysis-ready tables</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اقدامات از مرورگر، موبایل و بک‌اند میان. کلیک، سبد، خرید، رها کردن، مرجوعی. توی مقیاس بالا معمولاً از صف رد می‌شن. ⁨Kafka⁩ فقط نمونه‌ست. و توی ⁨Warehouse⁩ برای جوین آماده می‌شن.

صف، بافر حجم بالاست و انبار جوین تاریخی می‌ده. بدون این مسیر، تحلیل چیزی برای مقایسه نداره. مرحله‌ی بعد جوین اکسپوژر به پیامدهاست، با پنجره‌ی تبدیل.

</div>
-->

---
layout: default
class: sc
section: Join
---

<div class="sc-kicker">Outcome Linking</div>

# Joining Exposure to Outcomes

<div class="sc-lead">Count qualifying events after exposure inside a defined conversion window.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="240" height="90" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="160" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Exposure</text>
    <text x="160" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user · exp · variant · t0</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="290" :y1="95" :x2="360" :y2="95" color="#93a6bd" :width="2" />
    <rect x="370" y="50" width="240" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="490" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Downstream events</text>
    <text x="490" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Join on userId + time</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="620" :y1="95" :x2="690" :y2="95" color="#93a6bd" :width="2" />
    <rect x="700" y="50" width="190" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="795" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Metric rates</text>
    <text x="795" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Per variant</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="80" y="175" width="360" height="70" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="260" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Short window · e.g. 1 day</text>
    <text x="260" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Faster signal · may miss delayed effects</text>
    <rect x="480" y="175" width="360" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="660" y="205" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Longer window · e.g. 14 days</text>
    <text x="660" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Captures slow effects · more unrelated noise</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تحلیل، رویدادهای بعد از اکسپوژر رو داخل ⁨conversion window⁩ می‌شماره. جوین روی کاربر و زمان. پنجره‌ی کوتاه مثل یه روز سیگنال سریع می‌ده، ولی اثر دیررس رو از دست می‌ده. چهارده روز اثر کند رو می‌گیره، با نویز نامرتبط بیشتر.

تعادل به ماهیت محصول بستگی داره، آستانه‌ی جادویی نیست. وقتی نرخ واریانت‌ها آماده شد، سؤال اینه: اختلاف واقعیه یا شانس نمونه‌گیری؟

</div>
-->

---
layout: default
class: sc
section: Stats
---

<div class="sc-kicker">Inference</div>

# From Variant Metrics to Statistical Uncertainty

<div class="sc-lead">Observed gaps can be noise — significance ≠ business importance.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="200" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="140" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Control</text>
    <text x="140" y="110" text-anchor="middle" fill="#7dd3fc" style="font-size:22px" font-weight="800">5.0%</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="270" y="40" width="200" height="100" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="370" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Treatment</text>
    <text x="370" y="110" text-anchor="middle" fill="#34d399" style="font-size:22px" font-weight="800">5.2%</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="520" y="30" width="360" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="700" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Difference · example</text>
    <line x1="580" y1="95" x2="820" y2="95" stroke="#2a3f5c" stroke-width="3" />
    <line x1="620" y1="95" x2="780" y2="95" stroke="#f4c14a" stroke-width="6" />
    <circle cx="700" cy="95" r="7" fill="#f4c14a" />
    <text x="700" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Confidence interval around the lift</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <text x="460" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">p-value: how surprising is this gap if there were no real effect?</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CI: plausible range for the underlying effect · not a shipping mandate</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی این مثال، ⁨Control⁩ پنج درصده و ⁨Treatment⁩ پنج و دو دهم درصد. حتی اگه رفتار واقعی یکسان باشه، نمونه‌ی محدود می‌تونه تصادفاً فرق کنه. ⁨p-value⁩ تقریباً می‌پرسه: اگه اثر واقعی صفر بود، این اختلاف چقدر عجیب به نظر می‌رسید؟ ⁨Confidence interval⁩ بازه‌ای از مقدارهای پذیرفتنی برای اثر زیربنایی می‌ده.

معناداری آماری به‌تنهایی اهمیت کسب‌وکاری یا علیت مطلق رو ثابت نمی‌کنه. قبل از لانچ باید بدونید چقدر نمونه لازم دارید تا اثر موردنظر رو از نویز جدا کنید.

</div>
-->

---
layout: default
class: sc
section: Sample Size
---

<div class="sc-kicker">Planning</div>

# Sample Size and Minimum Detectable Effect

<div class="sc-lead">Smaller lifts need larger samples — estimate before you launch.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem 0.9rem">
    <div class="sc-chip gold" style="font-size:0.7rem; margin-bottom:0.5rem">Example A</div>
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">5.00% → 5.25%</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem; line-height:1.4">
      5% relative lift<br>
      Absolute difference <span class="sc-mono">0.0025</span><br>
      ≈ <b style="color:#eaf0f8">120,000</b> users / variant
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem 0.9rem">
    <div class="sc-chip teal" style="font-size:0.7rem; margin-bottom:0.5rem">Example B</div>
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">5.00% → 5.50%</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem; line-height:1.4">
      Larger absolute lift<br>
      Easier to distinguish from noise<br>
      ≈ <b style="color:#eaf0f8">30,000</b> users / variant
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.18s; padding:0.55rem 0.85rem; text-align:center">
  <div class="sc-card-sub" style="font-size:0.8rem">Rough estimates under common assumptions — not universal thresholds</div>
</div>

<!--
<div dir="rtl" lang="fa">

اندازه‌ی نمونه رو قبل از شروع تخمین بزنید. با نرخ پایه‌ی خرید پنج درصد، اگه می‌خواید رشد نسبی پنج درصدی رو ببینید، از ۵٫۰۰٪ به ۵٫۲۵٪، یعنی اختلاف مطلق ۰٫۰۰۲۵، تحت فرض‌های رایج حدود صد و بیست هزار کاربر توی هر واریانت لازم دارید. اگه هدف دیدن رشد تا ۵٫۵٪ باشه، حدود سی هزار نفر توی هر واریانت کافی‌تره.

اثر کوچیک‌تر سخت‌تر از نویز جدا می‌شه و نمونه‌ی بزرگ‌تری می‌خواد. این عددها تخمین تقریبی‌ان، آستانه‌ی جهانی نیستن. خطر بعدی ⁨peeking⁩ه. نگاه روزبه‌روز و توقف با اولین برد ظاهری.

</div>
-->

---
layout: default
class: sc
section: Peeking
---

<div class="sc-kicker">False Positives</div>

# The Peeking Problem

<div class="sc-lead">Stopping at the first “win” while peeking daily inflates false-positive risk.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <line x1="70" y1="200" x2="860" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="70" y1="40" x2="70" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="70" y1="90" x2="860" y2="90" stroke="#f87171" stroke-width="2" stroke-dasharray="6 4" />
    <text x="880" y="95" fill="#fecaca" style="font-size:11px">p=0.05</text>
    <path d="M90 160 C150 140, 200 170, 250 120 C300 70, 340 100, 390 55 C450 130, 520 80, 580 110 C650 150, 720 100, 800 125" fill="none" stroke="#f4c14a" stroke-width="3" />
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="390" cy="55" r="8" fill="#f87171" />
    <text x="390" y="40" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Day 3 “significant”</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="800" cy="125" r="8" fill="#7dd3fc" />
    <text x="800" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Day 7 back above</text>
    <text x="460" y="240" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Early stop on noisy crossings → too many false wins</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خط طلایی یه ⁨p-value⁩ پرنویزه که روز سوم از آستانه‌ی پنج درصد رد می‌شه و روز هفتم برمی‌گرده. نگاه روزانه و قطع کردن با اولین «برد» خطر مثبت کاذب رو بالا می‌بره، چون چند بار چک بدون اصلاح، شانس رد تصادفی رو زیاد می‌کنه.

دو تا راه معتبر دارید. افق ثابت که از قبل برنامه‌ریزی شده، یا روش ⁨sequential⁩ که تکرار نگاه‌ها رو حساب می‌کنه. اسلاید بعد این دو تا رو کنار هم می‌ذاره.

</div>
-->

---
layout: default
class: sc
section: Monitoring Plans
---

<div class="sc-kicker">Valid Plans</div>

# Two Valid Monitoring Plans

<div class="sc-lead">Either wait for the planned end — or use sequential methods built for repeated looks.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.72rem; margin-bottom:0.55rem">Fixed horizon</div>
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Predefine N / duration</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; line-height:1.4">
      Choose sample size or end date up front.<br>
      Evaluate once at the planned end.<br>
      Do not stop on an early lucky day.
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.12s; padding:0.85rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem; margin-bottom:0.55rem">Sequential testing</div>
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Account for peeks</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; line-height:1.4">
      Inspect repeatedly on purpose.<br>
      Use methods designed for multiple looks.<br>
      Not ordinary fixed tests checked daily.
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Fixed horizon⁩ یعنی اندازه یا مدت رو از قبل تعیین می‌کنید و فقط توی پایان برنامه‌ریزی‌شده ارزیابی می‌کنید. نه روی یه روز خوش‌شانس. ⁨Sequential testing⁩ عمداً چند بار نگاه می‌کنه، با روش‌هایی که تکرار رو توی آستانه لحاظ می‌کنن. همون تست افق‌ثابتِ تکرارشونده نیست.

انتخاب به سرعت تصمیم و ابزار تیم بستگی داره. جدا از متریک اصلی، ⁨guardrail⁩ها رو هم باید پایش کنید.

</div>
-->

---
layout: default
class: sc
section: Guardrails
---

<div class="sc-kicker">Safety Nets</div>

# Guardrails Protect the Product

<div class="sc-lead">A purchase-rate “winner” should not ship if reliability or users are harmed.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="40" width="260" height="90" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="160" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Purchase ↑</text>
    <text x="160" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Primary looks better</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="330" y="40" width="260" height="90" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="460" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Latency · errors · refunds ↑</text>
    <text x="460" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Guardrails breached</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="600" :y1="85" :x2="670" :y2="85" color="#f4c14a" :width="2.2" />
    <rect x="680" y="40" width="210" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="785" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Alert / stop</text>
    <text x="785" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rollback toward control</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="170" width="680" height="60" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="205" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Monitor continuously — harm thresholds can trigger warnings or automated stops</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نرخ خرید ممکنه بهتر بشه ولی تأخیر، خطا یا مرجوعی بدتر بشه. برنده‌ی متریک اصلی رو کورکورانه منتشر نکنید. ⁨Guardrail⁩ مرز آسیبه و باید پیوسته پایش بشه. اگه از آستانه رد شد می‌تونید هشدار بدید، یا آزمایش رو متوقف کنید و برگردید سمت ⁨control⁩.

این بخش عملیاتی پلتفرمه، نه فقط گزارش پایان کار. توی عمل ده‌ها آزمایش هم‌زمان اجرا می‌شن. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Concurrent Experiments
---

<div class="sc-kicker">Scale</div>

# Running Many Experiments at Once

<div class="sc-lead">Independent per-experiment assignment conserves traffic — interactions still matter.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <circle cx="160" cy="120" r="55" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
    <text x="160" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">One user</text>
    <text x="160" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">u_18492</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="220" :y1="90" :x2="320" :y2="55" color="#7dd3fc" :width="2" />
    <ScArrow :x1="220" :y1="120" :x2="320" :y2="120" color="#34d399" :width="2" />
    <ScArrow :x1="220" :y1="150" :x2="320" :y2="185" color="#a5b4fc" :width="2" />
    <rect x="330" y="25" width="250" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="455" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Checkout · expId A</text>
    <rect x="330" y="95" width="250" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="455" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Search · expId B</text>
    <rect x="330" y="165" width="250" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="455" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Homepage · expId C</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="620" y="70" width="270" height="110" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="755" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Overlap saves traffic</text>
    <text x="755" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Other changes average out</text>
    <text x="755" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">But interactions can bias</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه کاربر می‌تونه هم‌زمان توی ⁨checkout⁩، جستجو و صفحه‌ی اصلی باشه، چون هر آزمایش ⁨experimentId⁩ خودش رو داره. هم‌پوشانی ترافیک رو حفظ می‌کنه و توی میانگین، تغییرات دیگه متعادل می‌شن.

ولی تعامل واقعیه. مخصوصاً وقتی دو آزمایش همون سطح رابط رو عوض کنن. برای تعارض، از لایه‌ها استفاده می‌شه. اسلاید بعد، با اشاره‌ی درس به زیرساخت هم‌پوشان گوگل.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Traffic Orthogonality</div>

# Layers Prevent Conflicting Experiments

<div class="sc-lead">Mutually exclusive inside a layer · may overlap across layers.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="260" height="200" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="170" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Homepage layer</text>
    <rect x="70" y="85" width="200" height="45" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="170" y="113" text-anchor="middle" fill="#7dd3fc" style="font-size:12px" font-weight="700">Hero test</text>
    <text x="170" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Exclusive within layer</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="330" y="30" width="260" height="200" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Search layer</text>
    <rect x="360" y="85" width="200" height="45" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="460" y="113" text-anchor="middle" fill="#34d399" style="font-size:12px" font-weight="700">Ranking test</text>
    <text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">May overlap homepage</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="620" y="30" width="260" height="200" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="750" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Checkout layer</text>
    <rect x="650" y="80" width="200" height="40" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <text x="750" y="105" text-anchor="middle" fill="#f4c14a" style="font-size:11px" font-weight="700">Button color A/B</text>
    <rect x="650" y="135" width="200" height="40" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="750" y="160" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Button copy A/B</text>
    <text x="750" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Mutually exclusive</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داخل یه لایه، آزمایش‌ها متقابلاً انحصاری‌ان. دو تا تست دکمه‌ی ⁨checkout⁩ هم‌زمان روی یه کاربر نمی‌رن. بین لایه‌های صفحه‌ی اصلی، جستجو و ⁨checkout⁩ هم‌پوشانی مجازه.

درس این رویکرد لایه‌ای رو با مثال زیرساخت آزمایش‌های هم‌پوشان گوگل مطرح می‌کنه. جزئیات اختصاصی‌شون رو ادعا نمی‌کنیم. اصل اینه: انحصار درون‌لایه، اجازه بین لایه‌ها. حالا دام‌ها: تازگی، چرخه‌ی هفتگی، تداخل، ⁨SRM⁩.

</div>
-->

---
layout: default
class: sc
section: Novelty
---

<div class="sc-kicker">Pitfalls · Part 1</div>

# Pitfalls: Novelty and Weekly Cycles

<div class="sc-lead">Run long enough for novelty to fade — and cover full weekly behavior.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="400" height="190" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="240" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Novelty spike</text>
    <path d="M80 170 C120 80, 160 70, 200 90 C260 130, 300 150, 380 155" fill="none" stroke="#f4c14a" stroke-width="3" />
    <text x="240" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Early lift may fade as users adapt</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="480" y="30" width="400" height="190" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="680" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Weekday / weekend pattern</text>
    <path d="M520 140 L560 100 L600 130 L640 90 L680 125 L720 85 L760 140 L800 110" fill="none" stroke="#7dd3fc" stroke-width="3" />
    <text x="680" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Prefer complete weeks in the window</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اثر تازگی اینه که واکنش روزهای اول ممکنه محو بشه. آزمایش خیلی کوتاه، جهش موقت رو برد پایدار نشون می‌ده. مدت رو طوری بگیرید که ماندگاری اثر دیده بشه. رفتار میانه‌ی هفته با آخر هفته فرق داره. معمولاً هفته‌های کامل رو پوشش بدید تا الگوی هفتگی توی هر دو گروه باشه.

اسلاید بعد: تداخل بین کاربرها و ⁨Sample Ratio Mismatch⁩.

</div>
-->

---
layout: default
class: sc
section: Interference
---

<div class="sc-kicker">Pitfalls · Part 2</div>

# Pitfalls: Interference and Sample Ratio Mismatch

<div class="sc-lead">Users can affect each other — and a skewed split is a red flag, not a footnote.</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Interference</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem; line-height:1.4">
      Ride-sharing example: treatment demand can change driver supply available to control users.<br><br>
      May need larger units — cities or time periods.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Sample Ratio Mismatch</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem; line-height:1.4">
      Expected <span class="sc-mono">50/50</span><br>
      Observed <span class="sc-mono">52/48</span> · example<br><br>
      Investigate crashes, missing exposures, dropped events before trusting results.
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تداخل: توی حمل‌ونقل اشتراکی، تقاضای ⁨treatment⁩ می‌تونه عرضه‌ی راننده رو برای ⁨control⁩ عوض کنه و استقلال واحدها رو بشکنه. گاهی واحد بزرگ‌تر لازمه، شهر یا بازه‌ی زمانی. ⁨SRM⁩ وقتی انتظار ۵۰/۵۰ دارید ولی مثلاً ۵۲/۴۸ می‌بینید. ممکنه کرش، اکسپوژر گم‌شده یا رویداد افتاده باشه. قبل از اعتماد بررسی کنید.

حالا سه تا ابزار مرتبط رو از هم جدا می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Related Tools
---

<div class="sc-kicker">Tooling Clarity</div>

# Three Related but Different Tools

<div class="sc-lead">Similar routing machinery — different operational questions.</div>

<table class="sc-table mt-2 sc-in" style="--d:.06s; font-size:0.8rem">
  <thead>
    <tr>
      <th>Tool</th>
      <th>Core question</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#bae6fd; font-weight:700">Canary release</td>
      <td>Is this build safe to roll out further?</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0; font-weight:700">Feature flag</td>
      <td>Who can access this behavior?</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td style="color:#fde68a; font-weight:700">A/B test</td>
      <td>Does this change improve a specified metric?</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

هر سه می‌تونن کاربر رو بفرستن سمت رفتار متفاوت و حتی هش مشابه داشته باشن، ولی سؤال‌شون فرق داره. ⁨Canary⁩ می‌پرسه آیا بیلد برای گسترش امنه. ⁨Feature flag⁩ می‌پرسه چه کسانی دسترسی دارن. ⁨A/B test⁩ می‌پرسه آیا متریک مشخص بهتر می‌شه.

⁨Canary⁩ موفق یعنی ایمنی استقرار، نه لزوماً بهبود کسب‌وکار. پرچم فقط دسترسی می‌ده. اسلاید بعد کل مسیر داده رو یه بار مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">Lifecycle</div>

# End-to-End System Walkthrough

<div class="sc-lead">Assignment alone is not enough — exposure, outcomes, and guardrails close the loop.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.03s">
    <rect x="15" y="80" width="130" height="70" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="80" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">Config</text>
    <text x="80" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">metrics · traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="150" :y1="115" :x2="175" :y2="115" color="#93a6bd" :width="1.8" />
    <rect x="180" y="80" width="130" height="70" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="245" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">Assign</text>
    <text x="245" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">deterministic hash</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="315" :y1="115" :x2="340" :y2="115" color="#93a6bd" :width="1.8" />
    <rect x="345" y="80" width="130" height="70" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="410" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Expose</text>
    <text x="410" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">real encounter</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="480" :y1="115" :x2="505" :y2="115" color="#93a6bd" :width="1.8" />
    <rect x="510" y="80" width="130" height="70" rx="10" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="575" y="110" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Events</text>
    <text x="575" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">stream → warehouse</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="645" :y1="115" :x2="670" :y2="115" color="#93a6bd" :width="1.8" />
    <rect x="675" y="55" width="220" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="785" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Decide</text>
    <text x="785" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Joined metrics</text>
    <text x="785" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Stats + guardrails</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه اینه. پیکربندی با متریک از پیش اعلام‌شده، اختصاص قطعی، اکسپوژر موقع برخورد واقعی، رویداد به‌سمت انبار، جوین متریک‌ها، تصمیم آماری به‌همراه ⁨guardrail⁩. فقط اختصاص، بدون دیدن و بدون پیامد، تصمیم قابل‌اعتمادی نمی‌سازه.

همین مسیر، «زیرساخت آزمایش» رو از سوئیچ ساده جدا می‌کنه. بعد چک‌لیست عملیاتی قبل از لانچ. استاندارد جامع نیست، مرور همین فصله.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Launch Review</div>

# Operational Checklist

<div class="sc-lead">A practical pre-flight — not an exhaustive industry standard.</div>

<div class="sc-grid-2 mt-1" style="gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#bae6fd"><b>1.</b> Predefine primary metric + sample plan</div>
  </div>
  <div class="sc-card sc-in" style="--d:.07s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#c7d2fe"><b>2.</b> Choose the correct randomization unit</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#a7f3d0"><b>3.</b> Log real exposure, not only assignment</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#99f6e4"><b>4.</b> Define the conversion window</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#fde68a"><b>5.</b> Monitor guardrails continuously</div>
  </div>
  <div class="sc-card sc-in" style="--d:.19s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#fdba74"><b>6.</b> Avoid uncorrected peeking</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#fecaca"><b>7.</b> Check SRM and interference risks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.5rem 0.7rem">
    <div class="sc-card-sub" style="font-size:0.78rem; color:#e9d5ff"><b>8.</b> Account for overlapping experiments</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هشت تا مورد پیش از لانچ. متریک اصلی و برنامه‌ی نمونه رو قفل کنید. واحد تصادفی‌سازی درست. لاگ اکسپوژر واقعی. تعریف پنجره‌ی تبدیل. پایش پیوسته‌ی ⁨guardrail⁩. پرهیز از ⁨peeking⁩ اصلاح‌نشده. بررسی ⁨SRM⁩ و تداخل. در نظر گرفتن هم‌پوشانی آزمایش‌ها.

فهرست جامع صنعت نیست. خلاصه‌ی عملی همین فصله. تعیین متریک از قبل، و جدا کردن اختصاص از اکسپوژر، خیلی از اشتباه‌های رایج رو کم می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Trustworthy Experiments Need Infrastructure

<div class="sc-lead">Splitting traffic is easy — reliable conclusions need the full system.</div>

<div class="sc-grid-2 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#bae6fd">1 · Concurrent comparison</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Shared outside world · comparable groups</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#c7d2fe">2 · Stable assignment</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Deterministic hash · sticky ramp · holdouts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#a7f3d0">3 · Exposure-aware measurement</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Analyze who actually saw the experience</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fde68a">4 · Valid analysis + guardrails</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Uncertainty, sample plan, peeking control, harm checks</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. آزمایشی که بشه بهش اعتماد کرد فقط شکافتن ترافیک نیست. مقایسه‌ی هم‌زمان، اختصاص پایدار با هش، اندازه‌گیری آگاه از اکسپوژر، و تحلیلی با عدم‌قطعیت، برنامه‌ی نمونه، کنترل ⁨peeking⁩ و ⁨guardrail⁩ با هم نتیجه می‌سازن.

توی مقیاس، ⁨A/B testing⁩ یه پلتفرمه. بدون اون، عددهای قشنگ روی داشبورد می‌تونن گمراهتون کنن. ممنون که همراه بودید.

</div>
-->
