---
theme: default
title: Canary Releases
info: |
  Canary Releases: Test Safely in Production — System Design Fundamentals,
  Session 142. A Persian-narrated educational video covering small production
  traffic slices, the coal-mine early-warning analogy, twenty-server rollout
  stages, instance-count vs weighted routing, capacity scaling, sticky and
  targeted cohorts, technical and business metrics, sample-size limits,
  automated promotion with Argo Rollouts, Flagger, and Kayenta, traffic
  rollback vs persistent side effects, shared-database compatibility, fit
  criteria, and the relationship to feature flags. All slide text is English;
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
  ogTitle: Canary Releases — Test Safely in Production
  ogDescription: Small traffic slices, measurable signals, controlled rollout
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 142</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.45rem; line-height: 1.12">Canary Releases<br><span style="color:#f4c14a">Test Safely in Production</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Small traffic slices, measurable signals, controlled rollout
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="26" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Most traffic stays on stable</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="150" y="42" width="160" height="44" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Router</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="190" :y1="92" :x2="110" :y2="130" color="#7dd3fc" :width="2.4" flow />
    <ScArrow :x1="270" :y1="92" :x2="350" :y2="130" color="#f4c14a" :width="1.8" flow />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="20" y="140" width="180" height="120" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="110" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Stable · v1</text>
    <text x="110" y="205" text-anchor="middle" fill="#7dd3fc" style="font-size:22px" font-weight="800">95%</text>
    <text x="110" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Production majority</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="260" y="140" width="180" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="350" y="175" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Canary · v2</text>
    <text x="350" y="205" text-anchor="middle" fill="#f4c14a" style="font-size:22px" font-weight="800">5%</text>
    <text x="350" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Early-warning slice</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و چهل‌ودوم از مجموعه‌ی ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Canary Releases⁩. نسخه‌ی جدید رو کنار نسخه‌ی پایدار توی پروداکشن اجرا می‌کنیم، فقط یه تکه‌ی کوچیک از ترافیک واقعی رو می‌دیم بهش، و اگه سیگنال‌ها سالم بود سهمش رو بزرگ می‌کنیم.

راستش شکاف همیشگی اینه که ⁨staging⁩ هیچ‌وقت دقیقاً مثل پروداکشن نیست. حجم ترافیک فرق داره، داده‌ی واقعی فرق داره، رفتار کاربرها هم فرق داره. ⁨canary⁩ همون نقش هشدار زودهنگام رو بازی می‌کنه. قبل از اینکه همه برن روی نسخه‌ی جدید، یه برش باریک رو می‌سنجیم. روی اسلاید بیشتر ترافیک مونده روی ⁨stable v1⁩ و فقط همون برش باریک می‌ره سمت ⁨v2⁩. تو این دوازده تا پانزده دقیقه‌ی بعدی، مسیریابی وزنی، انتخاب کاربر، متریک‌ها، محدودیت نمونه‌گیری، اتوماسیون، ⁨rollback⁩، و رابطه‌ش با ⁨feature flags⁩ رو با هم رد می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Canary Release?

<div class="sc-lead">Run new code beside stable — start with a small share of real traffic, expand only if healthy.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="380" height="180" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="230" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Stable fleet · v1</text>
    <text x="230" y="125" text-anchor="middle" fill="#7dd3fc" style="font-size:28px" font-weight="800">Most users</text>
    <text x="230" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Keeps serving the majority</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="380" height="180" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="85" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Canary group · v2</text>
    <text x="690" y="125" text-anchor="middle" fill="#f4c14a" style="font-size:28px" font-weight="800">Small share</text>
    <text x="690" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Real production traffic</text>
  </g>
</svg>

<div v-click class="sc-chip gold mt-2 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Expand the canary share only when metrics look healthy against stable
</div>

<!--
<div dir="rtl" lang="fa">

خب ببینید، ⁨Canary release⁩ یعنی نسخه‌ی جدید رو هم‌زمان با نسخه‌ی پایدار اجرا کنید. اول فقط یه درصد کوچیک از ترافیک واقعی پروداکشن رو می‌دید به نسخه‌ی جدید، و فقط وقتی سالم به نظر رسید سهمش رو می‌برید بالا.

این دیپلوی آزمایشگاهی نیست. ترافیک واقعیه، ولی ⁨blast radius⁩ اولش محدوده. روی دیاگرام ناوگان ⁨stable⁩ بیشتر کاربرها رو نگه می‌داره و گروه ⁨canary⁩ همون برش کوچیک رو می‌گیره. گسترشش مرحله‌ایه، نه اینکه یهویی همه‌چیز رو سوییچ کنید. بعدش ریشه‌ی اسم «قناری» رو کوتاه می‌گیم که استعاره جا بیفته.

</div>
-->

---
layout: default
class: sc
section: Origin
---

<div class="sc-kicker">Etymology</div>

# Why “Canary”?

<div class="sc-lead">Coal miners used canaries as an early warning for toxic gas — a small slice plays that role for releases.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="35" width="400" height="200" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="240" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Coal mine · early warning</text>
    <text x="240" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Canary reacts first to toxic air</text>
    <text x="240" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Crew gets a signal before full exposure</text>
    <text x="240" y="200" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Analogy · not a perfect metaphor</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="35" width="400" height="200" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="85" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Production · small traffic slice</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">v2 sees limited real traffic first</text>
    <text x="680" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Problems surface before 100% exposure</text>
    <text x="680" y="200" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">Incremental production risk</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اسمش از معدن زغال‌سنگ میاد. قناری‌ها به گاز سمی حساس‌تر بودن و قبل از اینکه به کارگرها آسیب جدی برسه، هشدار می‌دادن. توی انتشار نرم‌افزار هم تکه‌ی کوچیک ترافیک پروداکشن همین کار رو می‌کنه. یه سیگنال زودهنگام، قبل از اینکه همه کاربرها در معرض نسخه‌ی جدید باشن.

ولی استعاره رو زیاد نکش. قناری آزمایشگاه نیست و ریسک رو صفر نمی‌کنه. فقط مواجهه رو کنترل‌شده می‌کنه و می‌تونید ببینیدش. اگه سیگنال بد بود زودتر وایمیستید. اگه خوب بود سهم رو مرحله‌به‌مرحله زیاد می‌کنید. ایده‌ی اصلی همون مواجهه‌ی تدریجیه با ترافیک واقعی. حالا چرخه‌ی انتشار رو روی یه مثال بیست‌سروره قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Stages
---

<div class="sc-kicker">Twenty-Server Example</div>

# The Release, Step by Step

<div class="sc-lead">Deploy v2 → 1% → 5% → 25% → 50% → 100%, with observe gates between stages.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="8" y="30" width="115" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="65" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">v1 stable</text>
    <text x="65" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">20 servers</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="128" :y1="65" :x2="145" :y2="65" color="#3a4d68" :width="2" />
    <rect x="150" y="30" width="115" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="207" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Deploy v2</text>
    <text x="207" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">few instances</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="270" :y1="65" :x2="287" :y2="65" color="#3a4d68" :width="2" />
    <rect x="292" y="30" width="90" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="337" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1%</text>
    <text x="337" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="387" :y1="65" :x2="404" :y2="65" color="#3a4d68" :width="2" />
    <rect x="409" y="30" width="90" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="454" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">5%</text>
    <text x="454" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="504" :y1="65" :x2="521" :y2="65" color="#3a4d68" :width="2" />
    <rect x="526" y="30" width="90" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="571" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">25%</text>
    <text x="571" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="621" :y1="65" :x2="638" :y2="65" color="#3a4d68" :width="2" />
    <rect x="643" y="30" width="90" height="70" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="688" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">50%</text>
    <text x="688" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="738" :y1="65" :x2="755" :y2="65" color="#3a4d68" :width="2" />
    <rect x="760" y="30" width="140" height="70" rx="12" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" />
    <text x="830" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">100%</text>
    <text x="830" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">if healthy</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="140" width="680" height="95" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="180" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Observe gates between every stage</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Total rollout may take minutes to hours — paced by observation time</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال درس یه ناوگان بیست‌سروره‌ست. اول ⁨v2⁩ رو روی چند تا نمونه بالا میارید، بعد از یک درصد شروع می‌کنید، و اگه سالم بود ممکنه برید پنج، بیست‌وپنج، پنجاه، تا برسید به صد. بین هر مرحله یه دروازه‌ی مشاهده دارید. بدون اون دروازه فقط ترافیک رو کم کردید، شواهد جمع نکردید.

کل انتشار ممکنه از چند دقیقه تا چند ساعت طول بکشه. زمان رو مشاهده تعیین می‌کنه، نه فقط سرعت دیپلوی. این عددها یه مسیر رایجن، قانون مقدس نیستن. نکته‌ی بعدی اینه: وقتی سهم ترافیک ⁨canary⁩ زیاد می‌شه، ظرفیتش هم باید رشد کنه.

</div>
-->

---
layout: default
class: sc
section: Capacity
---

<div class="sc-kicker">Capacity</div>

# Scaling the Canary’s Capacity

<div class="sc-lead">Raise traffic weight and canary instances together — one overloaded instance looks like bad code.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Traffic weight up · capacity must follow</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="50" width="260" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="170" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">5% traffic</text>
    <text x="170" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1–2 canary instances OK</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="315" :y1="100" :x2="355" :y2="100" color="#3a4d68" :width="2" />
    <rect x="370" y="50" width="260" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="500" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">25% traffic</text>
    <text x="500" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Scale the canary fleet</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="645" :y1="100" :x2="685" :y2="100" color="#3a4d68" :width="2" />
    <rect x="700" y="50" width="180" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="790" y="85" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">50% → 1 box</text>
    <text x="790" y="115" text-anchor="middle" fill="#fb7185" style="font-size:12px" font-weight="700">Overloaded!</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="180" width="680" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="222" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Healthy code + starved capacity = misleading failure signal</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه سهم ترافیک ⁨canary⁩ رو ببرید بالا ولی تعداد نمونه‌ها رو ثابت بذارید، یه نمونه ممکنه زیر بار له بشه. مثلاً پنجاه درصد ترافیک روی یه باکس، شکلش مثل باگه، در حالی که مشکل ظرفیته، نه کیفیت کد.

پس هم‌زمان با بالا بردن وزن ترافیک، ظرفیت ⁨canary⁩ رو هم مقیاس کنید. وگرنه متریک‌های خطا و تأخیر گمراهتون می‌کنن و ممکنه یه نسخه‌ی سالم رو اشتباهی ⁨rollback⁩ کنید. حالا دو تا روش رایج شکستن ترافیک رو از هم جدا می‌کنیم: شمارش نمونه در برابر مسیریابی وزنی.

</div>
-->

---
layout: default
class: sc
section: Instance Split
---

<div class="sc-kicker">Coarse Split</div>

# Splitting by Instance Count

<div class="sc-lead">With even balancing, 1 of 20 instances ≈ 5% — not 1%. True 1% needs a much larger fleet.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">19 × v1 + 1 × v2 · even LB</text>
    <!-- 19 small v1 + 1 v2 -->
    <rect x="30" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="62" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="94" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="126" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="158" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="190" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="222" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="254" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="286" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="318" y="50" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="30" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="62" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="94" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="126" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="158" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="190" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="222" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="254" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="286" y="86" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="318" y="86" width="28" height="28" rx="6" fill="rgba(244,193,74,0.3)" stroke="#f4c14a" stroke-width="2" />
    <text x="332" y="105" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">v2</text>
    <text x="230" y="145" text-anchor="middle" fill="#f4c14a" style="font-size:22px" font-weight="800">≈ 5%</text>
    <text x="230" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Simple · coarse granularity</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="200" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="680" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Want ~1% by count?</text>
    <text x="680" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Need ~99 old + 1 new</text>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Instance math ≠ precise weights</text>
    <text x="680" y="205" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Fleet size limits the step size</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه فقط با تعداد نمونه ترافیک رو بشکنید و بالانسر درخواست‌ها رو تقریباً یکنواخت پخش کنه، یه ⁨v2⁩ از بیست تا حدود پنج درصد می‌گیره، نه یک درصد. برای رسیدن به حدود یک درصد با شمارش نمونه، ناوگان باید خیلی بزرگ‌تر باشه. مثلاً نودونه تا قدیمی و یکی جدید. برای خیلی از سرویس‌ها این عملی نیست.

این روش ساده‌ست ولی دانه‌درشته. اندازه‌ی قدم‌های ⁨canary⁩ رو اندازه‌ی ناوگان محدود می‌کنه. نمی‌تونید آزادانه از یک بپرید به پنج و بعد بیست‌وپنج، مگر اینکه تعداد نمونه‌ها همون رو پشتیبانی کنه. وقتی درصد دقیق می‌خواید و نمی‌خواید به شمارش نمونه وابسته باشید، باید برید سراغ ⁨weighted routing⁩.

</div>
-->

---
layout: default
class: sc
section: Weighted
---

<div class="sc-kicker">Precise Split</div>

# Precise Weighted Routing

<div class="sc-lead">Load balancer, API gateway, or service mesh sets an explicit ratio — independent of instance count.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="20" width="240" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="52" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Router · 95 / 5</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="400" :y1="78" :x2="200" :y2="120" color="#7dd3fc" :width="2.4" flow />
    <ScArrow :x1="520" :y1="78" :x2="720" :y2="120" color="#f4c14a" :width="2" flow />
    <rect x="80" y="130" width="240" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="200" y="165" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Stable v1 · 95%</text>
    <rect x="600" y="130" width="240" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="720" y="165" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Canary v2 · 5%</text>
  </g>
</svg>

```yaml
# Conceptual Istio-style weights (not a full config)
route:
  - destination: { host: reviews, subset: v1 }
    weight: 95
  - destination: { host: reviews, subset: v2 }
    weight: 5
```

<!--
<div dir="rtl" lang="fa">

با ⁨weighted routing⁩ روی ⁨load balancer⁩، ⁨API gateway⁩، یا ⁨service mesh⁩ می‌تونید نسبت دقیق رو مستقل از تعداد نمونه تنظیم کنید. مثال مفهومی ⁨Istio⁩ روی اسلاید وزن نودوپنج به پنج رو نشون می‌ده. یعنی مجبور نیستید دقیقاً همین ابزار رو انتخاب کنید.

بدون مسیریابی نسخه‌آگاه یا وزنی، «⁨canary⁩» فقط یه برچسب دیپلویه و لزوماً شعاع آسیب رو محدود نمی‌کنه. ظرفیت نمونه‌های ⁨canary⁩ رو همچنان با سهم ترافیک هماهنگ نگه دارید. سؤال بعدی: کدوم کاربرها میان توی اون برش پنج‌درصدی؟

</div>
-->

---
layout: default
class: sc
section: Selection
---

<div class="sc-kicker">User Selection</div>

# Who Gets the Canary?

<div class="sc-lead">Random is simple; sticky hashing keeps experience consistent; cohorts target a group on purpose.</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.9rem; border-color:rgba(125,211,252,0.4)">
    <div class="sc-chip" style="font-size:0.7rem; border-color:rgba(125,211,252,0.5); color:#bae6fd; background:rgba(125,211,252,0.12)">Random</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#bae6fd">Simple routing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Easy to start</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fde68a">Same user may flip versions across requests</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.9rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.7rem">Sticky</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#fde68a">Hash user ID</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Consistent experience</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">User stays on one version</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.06s; padding:0.85rem 0.9rem; border-color:rgba(52,211,153,0.45)">
    <div class="sc-chip good" style="font-size:0.7rem">Targeted</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#a7f3d0">Chosen cohort</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Employees · region · lower-risk customers</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Intentional exposure</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا الگوی رایج برای انتخاب کاربر داریم. ⁨Random routing⁩ ساده‌ست، ولی ممکنه همون کاربر توی درخواست‌های پشت‌سرهم بین نسخه‌ها بپره و تجربه‌ش ناسازگار بشه. ⁨Sticky routing⁩ با هش کردن ⁨user ID⁩ کاربر رو روی یه نسخه نگه می‌داره.

⁨Targeted cohorts⁩ عمداً یه گروه رو انتخاب می‌کنن. کارمندها، یه منطقه، یا مشتری‌های کم‌حساس‌تر. سادگی، ثبات تجربه، و کنترل مواجهه با هم ⁨trade-off⁩ دارن. ولی اگه گروه خیلی باریک یا غیرنماینده باشه، باگ‌های واقعی رو از دست می‌دید. اسلاید بعد همین رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Representativeness
---

<div class="sc-kicker">Sampling Bias</div>

# Representativeness Matters

<div class="sc-lead">A biased cohort can hide bugs — seek traffic that mirrors the real user base.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="35" width="400" height="200" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="240" y="80" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Biased canary cohort</text>
    <text x="240" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Employees only · one region</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Misses paths used elsewhere</text>
    <text x="240" y="195" text-anchor="middle" fill="#fb7185" style="font-size:13px" font-weight="700">Bug stays invisible</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="35" width="400" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Representative cohort</text>
    <text x="680" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Mix of real behaviors</text>
    <text x="680" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Broader code paths exercised</text>
    <text x="680" y="195" text-anchor="middle" fill="#34d399" style="font-size:13px" font-weight="700">Signals closer to production truth</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه فقط کارمندها یا فقط یه منطقه رو بذارید روی ⁨canary⁩، ممکنه باگی که توی مسیرهای دیگه ظاهر می‌شه اصلاً دیده نشه. حتی ⁨sticky assignment⁩ اگه روی یه گروه غیرنماینده بیفته، نمونه‌تون از واقعیت فاصله می‌گیره.

هدف این نیست که «هر کسی» فوراً در معرض باشه. هدف اینه که اون برش کوچیک، تا جایی که می‌شه، رفتار واقعی پایگاه کاربر رو منعکس کنه. بدون نمایندگی، ⁨canary⁩ بهتون احساس امنیت کاذب می‌ده. حالا می‌رسیم به اینکه اصلاً چی رو باید اندازه بگیرید.

</div>
-->

---
layout: default
class: sc
section: Tech Metrics
---

<div class="sc-kicker">Signals · Technical</div>

# What to Measure: Technical Health

<div class="sc-lead">Compare canary vs stable — errors, average and p99 latency, CPU, memory, DB connections.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fb7185">Error rate</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Canary vs stable side-by-side</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Latency · avg + p99</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Averages hide slow tails</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#7dd3fc">CPU · memory</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">May worsen only at higher share</div>
  </div>
</div>

<div v-click class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem 0.85rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">DB connections</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Resource pressure is a release signal too</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">Always compare to stable</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Absolute numbers without a baseline mislead</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سلامت فنی رو با مقایسه‌ی ⁨canary⁩ و ⁨stable⁩ بسنج، نه با یه عدد مطلق توی خلأ. نرخ خطا، میانگین تأخیر و مخصوصاً ⁨p99⁩، به‌علاوه‌ی مصرف ⁨CPU⁩، حافظه، و اتصال‌های دیتابیس مهمن.

میانگین می‌تونه درخواست‌های کند رو قایم کنه. برای همین دم توزیع لازمه. بعضی مشکلات منابع فقط وقتی سهم ترافیک بالا می‌ره ظاهر می‌شن، پس توی مراحل بعدی دوباره نگاه کنید. ولی متریک فنی همه‌چیز نیست. اسلاید بعد یه مثال کسب‌وکاری معروف رو میاره.

</div>
-->

---
layout: default
class: sc
section: Biz Metrics
---

<div class="sc-kicker">Signals · Business</div>

# What to Measure: Business Outcomes

<div class="sc-lead">Technical dashboards can look fine while users quietly fail a critical journey.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Technical dashboard</text>
    <text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Errors · normal</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Latency · normal</text>
    <text x="240" y="190" text-anchor="middle" fill="#34d399" style="font-size:14px" font-weight="700">Looks healthy</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="190" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="680" y="85" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Checkout completion</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stable 40% → Canary 32%</text>
    <text x="680" y="170" text-anchor="middle" fill="#fb7185" style="font-size:18px" font-weight="800">Silent user harm</text>
    <text x="680" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Also watch sign-ups · payment success</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این مثال درس رو نگه دارید. داشبورد فنی سبزه، ولی نرخ تکمیل خرید از چهل درصد افت کرده به سی‌ودو درصد. یعنی کاربرها دارن آسیب می‌بینن، بدون اینکه خطا یا تأخیر داد بزنه.

متریک‌های کسب‌وکار مثل تکمیل ⁨checkout⁩، ثبت‌نام، و موفقیت پرداخت مکمل ضروری‌ان. بدون اونا ⁨canary⁩ ممکنه یه نسخه‌ی مضر رو سالم اعلام کنه. قدم بعد محدودیت آماریه: اصلاً توی اون یک درصد چقدر داده جمع می‌شه؟

</div>
-->

---
layout: default
class: sc
section: Sample Size
---

<div class="sc-kicker">Statistics</div>

# Getting Enough Data

<div class="sc-lead">At 100 req/s, a 1% canary ≈ 1 req/s — about 300 requests in five minutes.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="270" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="175" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">100 req/s total</text>
    <text x="175" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">production rate</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="325" :y1="85" :x2="365" :y2="85" color="#3a4d68" :width="2" />
    <rect x="380" y="35" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="490" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">1% → ~1 req/s</text>
    <text x="490" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">canary intake</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="615" :y1="85" :x2="655" :y2="85" color="#3a4d68" :width="2" />
    <rect x="670" y="35" width="210" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="775" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">≈ 300 in 5 min</text>
    <text x="775" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">small sample</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="160" width="680" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Two failures? Hard to tell signal from noise</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">A 1-in-1,000 bug may never appear in this window</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حساب درس رو دقیق نگه دارید. صد درخواست در ثانیه، یک درصد ⁨canary⁩ یعنی حدود یک درخواست در ثانیه. توی پنج دقیقه تقریباً سیصد درخواست. اگه فقط دو تا شکست بخورن، جدا کردن باگ واقعی از نوسان تصادفی سخته.

باگی که از هر هزار درخواست یکی رو بزنه ممکنه توی این نمونه اصلاً دیده نشه. سرویس کم‌ترافیک برای قضاوت ⁨canary⁩ تقلا می‌کنه، چون نمونه‌ی معنادار دیر جمع می‌شه. پس بین اطمینان آماری و میزان مواجهه باید ⁨trade-off⁩ کنید.

</div>
-->

---
layout: default
class: sc
section: Trade-off
---

<div class="sc-kicker">Trade-off</div>

# Confidence vs. Exposure

<div class="sc-lead">More traffic → more samples and more users at risk. Longer stages → more confidence and a slower rollout.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="400" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="240" y="90" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">↑ Canary traffic</text>
    <text x="240" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">+ Better sample size</text>
    <text x="240" y="165" text-anchor="middle" fill="#fb7185" style="font-size:13px">+ Higher user exposure</text>
    <text x="240" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Faster evidence · larger blast radius</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="190" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="680" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">↑ Stage duration</text>
    <text x="680" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">+ More confidence</text>
    <text x="680" y="165" text-anchor="middle" fill="#fde68a" style="font-size:13px">+ Slower full rollout</text>
    <text x="680" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Wait longer · ship later</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو تا محور اصلی دارید. اگه ترافیک ⁨canary⁩ رو ببرید بالا، نمونه‌تون بزرگ‌تر می‌شه ولی کاربرهای بیشتری در معرض قرار می‌گیرن. اگه هر مرحله رو طولانی‌تر کنید، اطمینان می‌ره بالا ولی کل انتشار کند می‌شه.

هیچ انتخابی رایگان نیست. تیم باید با توجه به شدت شکست احتمالی، حجم ترافیک، و تحمل ریسک، این معامله رو صریح روی کاغذ بیاره. پیش‌فرض پنج دقیقه رو کورکورانه تکرار نکنید. هنوز یه محدودیت دیگه هست: بعضی مشکلات اصلاً توی پنجره‌ی کوتاه ظاهر نمی‌شن، حتی اگه درصد رو یه کم ببرید بالا.

</div>
-->

---
layout: default
class: sc
section: Slow Bugs
---

<div class="sc-kicker">Observation Windows</div>

# Time-Dependent and Rare Problems

<div class="sc-lead">Short stages miss rare billing paths and slow leaks that appear hours later.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="50" width="220" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">5-minute gate</text>
    <text x="170" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">common default</text>
    <ScArrow :x1="295" :y1="90" :x2="355" :y2="90" color="#3a4d68" :width="2" />
    <rect x="370" y="40" width="240" height="100" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="490" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Rare billing path</text>
    <text x="490" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">May never be hit</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="650" y="40" width="230" height="100" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="765" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Memory leak</text>
    <text x="765" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Shows after hours</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="175" width="640" height="65" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="215" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Stage duration should match the slowest failure mode you care about</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیرهای کدی که کم پیش میان، مثل یه شاخه‌ی خاص صورت‌حساب، ممکنه توی پنجره‌ی کوتاه اصلاً اجرا نشن. نشت حافظه‌ی آروم هم ممکنه ساعت‌ها بعد ظاهر بشه، خیلی بعد از اینکه مرحله‌ی پنج‌دقیقه‌ای سبز شده.

پس مدت هر مرحله باید با کندترین حالت شکست مهمی که می‌خواید شکار کنید جور باشه، نه فقط با عجله‌ی انتشار. ⁨canary⁩ همه‌ی باگ‌ها رو پیدا نمی‌کنه. فقط شانس دیدن بعضی‌ها رو توی شعاع کوچیک‌تر بالا می‌بره. حالا می‌شه این تصمیم ارتقا یا برگشت رو خودکار کرد.

</div>
-->

---
layout: default
class: sc
section: Automation
---

<div class="sc-kicker">Decision Loop</div>

# Automating the Promotion Decision

<div class="sc-lead">Define thresholds → wait → compare canary and stable over the same window → promote or route back.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="180" height="75" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="110" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1 · Thresholds</text>
    <text x="110" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">error · p99 · biz</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="210" :y1="78" :x2="235" :y2="78" color="#3a4d68" :width="2" />
    <rect x="245" y="40" width="180" height="75" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="335" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">2 · Wait stage</text>
    <text x="335" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">collect samples</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="435" :y1="78" :x2="460" :y2="78" color="#3a4d68" :width="2" />
    <rect x="470" y="40" width="200" height="75" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="570" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">3 · Same window</text>
    <text x="570" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">canary vs stable</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="680" :y1="78" :x2="705" :y2="78" color="#3a4d68" :width="2" />
    <rect x="715" y="30" width="180" height="95" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="805" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">4 · Promote</text>
    <text x="805" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or route back</text>
    <text x="805" y="108" text-anchor="middle" fill="#fecaca" style="font-size:11px">if breached</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="160" width="680" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Same-window compare avoids mistaking a lunchtime spike for a release effect</text>
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Automation helps — it does not detect every defect</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حلقه‌ی تصمیم این‌جوریه. آستانه‌ها رو تعریف می‌کنید، توی هر مرحله صبر می‌کنید، ⁨canary⁩ و ⁨stable⁩ رو توی همون بازه‌ی زمانی مقایسه می‌کنید، و اگه داخل آستانه بود ارتقا می‌دید. اگه شکست، ترافیک رو برمی‌گردونید به پایدار.

مقایسه‌ی هم‌زمان مهمه، تا اوج طبیعی ترافیک، مثلاً شلوغی ناهار، رو با اثر انتشار قاطی نکنید. اتوماسیون سرعت و نظم می‌ده، ولی ادعا نمی‌کنه همه‌ی نقص‌ها رو کشف می‌کنه. حالا چند تا ابزار معروف این حلقه رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Tools
---

<div class="sc-kicker">Tooling</div>

# Tools and Metrics Gates

<div class="sc-lead">Examples — not mandates: Argo Rollouts, Flagger, and Kayenta with Spinnaker.</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.85rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.7rem">Kubernetes</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#fde68a">Argo Rollouts</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Progressive delivery on K8s</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem 0.9rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.7rem">Mesh / ingress</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#99f6e4">Flagger</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Automates canary analysis</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.85rem 0.9rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-chip" style="font-size:0.7rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe; background:rgba(165,180,252,0.12)">Spinnaker</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#c7d2fe">Kayenta</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Automated canary analysis</div>
  </div>
</div>

<table v-click class="sc-table mt-3 sc-in" style="--d:.08s; font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:40%">Example gate</th>
      <th style="width:30%">Stable</th>
      <th style="width:30%">Canary limit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Error rate</td>
      <td>0.4%</td>
      <td style="color:#fde68a">≤ 0.6%</td>
    </tr>
    <tr>
      <td>p99 latency</td>
      <td>180 ms</td>
      <td style="color:#fde68a">≤ 220 ms</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

⁨Argo Rollouts⁩، ⁨Flagger⁩، و ⁨Kayenta⁩ که با ⁨Spinnaker⁩ کار می‌کنه، نمونه‌های شناخته‌شده‌ان، انتخاب اجباری نیستن. همه‌شون روی تعریف متریک و آستانه زنده‌ان. بدون سیگنال معنادار، فقط تشریفات اتوماسیون می‌مونه.

جدول نمونه نشون می‌ده چطور دروازه‌ی نرخ خطا و ⁨p99⁩ می‌تونه نسبی به ⁨stable⁩ تنظیم بشه. ابزار کار رو سریع‌تر می‌کنه. قضاوت طراحی متریک هنوز با تیمه. وقتی آستانه بشکنه، برگشت ترافیک چطوره؟

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">Fast Traffic Undo</div>

# Rollback by Removing Canary Traffic

<div class="sc-lead">Set canary weight to 0% — stable stays running, so you avoid rebuild and redeploy.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="30" width="320" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Canary errors rise at 5%</text>
    <text x="240" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">v2 weight still small</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="420" :y1="75" :x2="480" :y2="75" color="#3a4d68" :width="2" />
    <rect x="500" y="30" width="340" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="670" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Set v2 weight → 0%</text>
    <text x="670" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">All traffic → stable v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="150" width="640" height="85" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Stable remains hot and ready</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Exposure limited to the canary’s traffic share — not the whole fleet</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه توی پنج درصد خطاها بره بالا، وزن ⁨v2⁩ رو صفر می‌کنید و ترافیک برمی‌گرده به ⁨stable v1⁩. نسخه‌ی پایدار همچنان در حال اجراست. معمولاً لازم نیست دوباره بسازید یا از نو دیپلوی کنید.

شعاع آسیب همون سهم ⁨canary⁩ می‌مونه، به شرطی که مسیریابی واقعاً وزنی و نسخه‌آگاه باشه. این یکی از جذابیت‌های اصلی الگوعه. ولی یه هشدار مهم داریم: برگشت ترافیک، اثرهای جانبی رو پاک نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Side Effects
---

<div class="sc-kicker">Persistence</div>

# Rollback Does Not Undo Side Effects

<div class="sc-lead">Traffic returns to v1 — database writes, emails, webhooks, and messages from v2 remain.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="40" width="280" height="90" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="200" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Traffic → v1 again</text>
    <text x="200" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Routing fixed</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="400" y="30" width="480" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="640" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Still out in the world</text>
    <text x="640" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">DB write from v2</text>
    <text x="640" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Email · webhook · queue message</text>
    <text x="640" y="180" text-anchor="middle" fill="#fb7185" style="font-size:13px" font-weight="700">Not reversed by weight = 0</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی وزن ⁨canary⁩ صفر می‌شه، فقط مواجهه‌ی ترافیک برمی‌گرده عقب. نوشتن توی دیتابیس، ایمیل، ⁨webhook⁩، یا پیام صف که ⁨v2⁩ فرستاده، سر جاش می‌مونه. کاربر ممکنه دوباره ⁨v1⁩ رو ببینه، ولی اثر بیرونی قبلاً اتفاق افتاده.

پس ⁨rollback⁩ اپلیکیشن رو با ⁨rollback⁩ داده قاطی نکنید. دومی خودکار نیست و اغلب دستی، جبرانی، یا اصلاً تمیز برنمی‌گرده. طراحی انتشار باید از اول فرض کنه بعضی اثرهای جانبی می‌مونن. همین نکته ما رو می‌بره به سازگاری دیتابیس مشترک در طول انتشار.

</div>
-->

---
layout: default
class: sc
section: Database
---

<div class="sc-kicker">Shared State</div>

# Shared Database Compatibility

<div class="sc-lead">v1 and v2 share one database for the whole rollout — schema must stay backward compatible for hours.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="40" width="220" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="190" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Stable v1</text>
    <text x="190" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Still reading / writing</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="620" y="40" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="730" y="85" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Canary v2</text>
    <text x="730" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Also reading / writing</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="300" :y1="90" :x2="400" :y2="170" color="#7dd3fc" :width="2" />
    <ScArrow :x1="620" :y1="90" :x2="520" :y2="170" color="#f4c14a" :width="2" />
    <rect x="340" y="175" width="240" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="205" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared database</text>
    <text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Compatible for the whole window</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در طول ⁨canary⁩، که ممکنه ساعت‌ها طول بکشه، هر دو نسخه به یه دیتابیس وصلن. حتی بعد از برگشت ترافیک به ⁨v1⁩، داده‌هایی که ⁨v2⁩ نوشته ممکنه بمونه. پس ⁨schema⁩ باید تا آخر پنجره برای هر دو نسخه قابل‌فهم بمونه.

تغییراتی که فقط ⁨v2⁩ می‌فهمه، ⁨rollback⁩ ترافیک رو خطرناک می‌کنه. سازگاری رو به عقب اینجا پیش‌نیازه، جزئیات اختیاری نیست. حالا محدودیت‌هایی که خود الگو رو ضعیف می‌کنن رو مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Caveats</div>

# Limitations and Failure Modes

<div class="sc-lead">Weak signal or hard control — know where canaries stop helping.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.8rem 0.9rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Low traffic</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Tiny samples · slow confidence</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.8rem 0.9rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Rare code paths</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">May never hit the canary window</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.05s; padding:0.8rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Multi-service change</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Coordinated rollouts blur attribution</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.09s; padding:0.8rem 0.9rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Ops / telemetry gaps</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">No per-version metrics → blind canary</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ترافیک کم، نمونه‌ی ضعیف می‌سازه. مسیرهایی که کم پیش میان ممکنه توی پنجره دیده نشن. تغییر هماهنگ چند سرویس، پیدا کردن علت رو تار می‌کنه. نمی‌فهمید کدوم سرویس متریک رو خراب کرد. پیچیدگی عملیاتی و نبود تله‌متری نسخه‌محور هم خطرناکه. بدون مانیتورینگ درست و آستانه‌ی روشن، ⁨canary⁩ خراب می‌تونه بی‌صدا بمونه و فقط بعد از گسترش کامل دیده بشه.

اینا شکست الگو نیستن. مرزهاشن. اگه سیگنال یا کنترل مسیریابی ندارید، درصد کم به‌تنهایی ایمنی نمیاره. حالا جمع می‌کنیم کی مناسبه و کی نه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision Guide</div>

# When Canary Releases Fit

<div class="sc-lead">Enough traffic, serious blast risk, production-only defects, and real routing plus metrics control.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">Good fit</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Meaningful traffic for samples</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">High impact if the release fails</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Bugs likely only in production</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Reliable monitoring + traffic control</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Poor fit</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Very low traffic volume</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Change must reach everyone at once</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">No version-split metrics</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Prefer rolling / blue-green + health checks</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Canary⁩ وقتی خوب می‌شینه که ترافیک برای متریک معنادار کافی باشه، شکست انتشار جدی باشه، نقص‌ها احتمالاً فقط توی پروداکشن دیده بشن، و مانیتورینگ به‌همراه کنترل ترافیک قابل‌اتکا باشه.

اگه ترافیک خیلی کمه، یا تغییر باید هم‌زمان به همه برسه، یا متریک نسخه‌جدا ندارید، الگو ضعیف‌تره. اون‌وقت ⁨Rolling⁩ یا ⁨Blue-Green⁩ با ⁨health checks⁩ مناسب ممکنه ساده‌تر و صادقانه‌تر باشه. آخرش رابطه‌ی ⁨canary⁩ با ⁨feature flags⁩ رو روشن می‌کنیم که قاطی نشن.

</div>
-->

---
layout: default
class: sc
section: Flags
---

<div class="sc-kicker">Related Control</div>

# Canary Releases and Feature Flags

<div class="sc-lead">Canary tests whether new code is safe under real traffic; a flag controls whether users see the new behavior.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="180" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="240" y="90" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Canary · deployment traffic</text>
    <text x="240" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Routes a % of requests to v2</text>
    <text x="240" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Tests code under production load</text>
    <text x="240" y="200" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">Needs redeploy / weight change</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="180" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="680" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Feature flag · behavior</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Who sees the new feature</text>
    <text x="680" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Disable without redeploying</text>
    <text x="680" y="200" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Orthogonal control plane</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این دو تا رو یکی ندون. ⁨Canary⁩ می‌پرسه آیا کد جدید زیر ترافیک واقعی امن اجرا می‌شه. مسیریابی استقرار رو کنترل می‌کنه. ⁨Feature flag⁩ می‌پرسه آیا کاربر رفتار جدید رو می‌بینه. می‌تونه بدون ⁨redeploy⁩ خاموش بشه.

می‌تونید هر دو رو ترکیب کنید. کد رو با ⁨canary⁩ امتحان کنید و ویژگی حساس رو پشت پرچم نگه دارید. لایه‌ها مکمل هم هستن، جای هم رو نمی‌گیرن. اسلاید آخر حلقه‌ی بازخورد کنترل‌شده رو جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: A Controlled Feedback Loop

<div class="sc-lead">Deploy → small representative slice → compare metrics → promote or rollback → keep data compatible.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">1 · Representative slice</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Real traffic · not a biased toy cohort</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">2 · Enough evidence</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Sample size and stage time matter</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">3 · Version-specific signals</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Tech + business · canary vs stable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">4 · Staged exposure</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Weights + capacity · promote or zero out</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.7rem 0.9rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">5 · Side effects persist</div>
  <div class="sc-card-sub mt-1" style="font-size:0.8rem">Traffic rollback ≠ data undo · keep shared DB compatible for the whole window</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی حلقه‌ی ⁨canary⁩ اینه. مستقر کنید. برش نماینده و کوچیک بدید. متریک فنی و کسب‌وکار رو با ⁨stable⁩ مقایسه کنید. ارتقا بدید یا وزن رو صفر کنید. و سازگاری داده رو توی کل پنجره حفظ کنید.

اصول وسط کار ایناست: ترافیک نماینده، شواهد کافی، سیگنال نسخه‌محور، مواجهه‌ی مرحله‌ای، و حواستون به اثرهای جانبی که می‌مونن باشه. بدون مسیریابی درست و مانیتورینگ، درصد کم فقط یه برچسبه. ممنون که همراه بودید. بگید توی تیمتون دروازه‌ی ⁨canary⁩ رو بیشتر با متریک فنی می‌بندید یا با سیگنال کسب‌وکار.

</div>
-->
