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

سلام و خوش آمدید به جلسه‌ی صد و چهل‌ودوم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Canary Releases⁩ است: چطور نسخه‌ی جدید را کنار نسخه‌ی پایدار در پروداکشن اجرا کنیم، فقط تکه‌ی کوچکی از ترافیک واقعی را به آن بدهیم، و اگر سیگنال‌ها سالم بود سهمش را بزرگ کنیم.

شکاف همیشگی این است که ⁨staging⁩ هرگز کاملاً شبیه پروداکشن نیست—حجم ترافیک، داده‌ی واقعی، و رفتار کاربران متفاوت‌اند. ⁨canary⁩ همان نقش هشدار زودهنگام را بازی می‌کند: قبل از اینکه همه‌ی کاربران در معرض نسخهٔ جدید باشند، یک برش باریک را می‌سنجیم. روی اسلاید بیشتر ترافیک روی ⁨stable v1⁩ است و فقط برش باریک به ⁨v2⁩ می‌رود. در حدود دوازده تا پانزده دقیقه‌ی آینده مسیریابی وزنی، انتخاب کاربر، متریک‌ها، محدودیت نمونه‌گیری، اتوماسیون، ⁨rollback⁩، و رابطه‌اش با ⁨feature flags⁩ را مرور می‌کنیم.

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

⁨Canary release⁩ یعنی نسخه‌ی جدید را هم‌زمان با نسخه‌ی پایدار اجرا کنید، ابتدا فقط درصد کوچکی از ترافیک واقعی پروداکشن را به نسخه‌ی جدید بدهید، و فقط وقتی سالم به‌نظر رسید سهمش را افزایش دهید.

این استقرار آزمایشگاهی نیست—ترافیک واقعی است، ولی شعاع آسیب اولیه‌اش محدود است. روی دیاگرام ناوگان ⁨stable⁩ اکثر کاربران را نگه می‌دارد و گروه ⁨canary⁩ برش کوچک را می‌گیرد. گسترش مرحله‌ای است، نه سوییچ یک‌جا. قدم بعد ریشهٔ نام «قناری» را کوتاه مرور می‌کنیم تا استعاره روشن شود.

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

نام از معدن زغال‌سنگ می‌آید: قناری‌ها نسبت به گازهای سمی حساس‌تر بودند و قبل از آسیب جدی به کارگران، هشدار می‌دادند. در انتشار نرم‌افزار، تکه‌ی کوچک ترافیک پروداکشن نقش مشابهی دارد—سیگنال زودهنگام، قبل از مواجهه‌ی کامل همه‌ی کاربران.

استعاره را زیاد نکشید: قناری آزمایشگاه نیست و ریسک را صفر نمی‌کند؛ فقط مواجهه را کنترل‌شده و قابل‌مشاهده می‌کند. اگر سیگنال بد باشد زودتر متوقف می‌شوید؛ اگر خوب باشد سهم را مرحله‌به‌مرحله زیاد می‌کنید. ایده‌ی کلیدی همان مواجهه‌ی تدریجی با ترافیک واقعی است. حالا چرخه‌ی انتشار را روی مثال بیست‌سروره قدم‌به‌قدم می‌بینیم.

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

مثال درس: ناوگان بیست‌سروره. ابتدا ⁨v2⁩ را روی چند نمونه مستقر می‌کنید، بعد از یک درصد شروع می‌کنید و در صورت سلامت ممکن است از پنج، بیست‌وپنج و پنجاه درصد بگذرید تا به صد برسید. بین هر مرحله یک دروازه‌ی مشاهده دارید—بدون آن فقط ترافیک را کم کرده‌اید، نه اینکه شواهد گرفته باشید.

کل انتشار ممکن است از چند دقیقه تا چند ساعت طول بکشد؛ زمان را مشاهده تعیین می‌کند، نه فقط سرعت دیپلوی. این اعداد مسیر رایج‌اند، نه قانون مقدس. نکته‌ی بعدی: وقتی سهم ترافیک ⁨canary⁩ زیاد می‌شود، ظرفیتش هم باید رشد کند.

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

اگر سهم ترافیک ⁨canary⁩ را بالا ببرید ولی تعداد نمونه‌ها را ثابت بگذارید، یک نمونه ممکن است زیر بار له شود. مثلاً پنجاه درصد ترافیک روی یک باکس ظاهر می‌شود مثل باگ، در حالی که مشکل ظرفیت است نه کیفیت کد.

پس هم‌زمان با افزایش وزن ترافیک، ظرفیت ⁨canary⁩ را هم مقیاس کنید. وگرنه متریک‌های خطا و تأخیر گمراه‌کننده می‌شوند و ممکن است نسخه‌ی سالم را به‌اشتباه ⁨rollback⁩ کنید. حالا دو روش متداول شکستن ترافیک را از هم جدا می‌کنیم: شمارش نمونه در برابر مسیریابی وزنی.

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

اگر فقط با تعداد نمونه ترافیک را بشکنید و بالانسر درخواست‌ها را تقریباً یکنواخت پخش کند، یک ⁨v2⁩ از بیست تا حدود پنج درصد می‌گیرد—نه یک درصد. برای رسیدن به حدود یک درصد با شمارش نمونه، ناوگان باید خیلی بزرگ‌تر باشد؛ مثلاً نودونه قدیم و یکی جدید—که برای خیلی از سرویس‌ها عملی نیست.

این روش ساده است ولی دانه‌درشت. اندازه‌ی قدم‌های ⁨canary⁩ را اندازه‌ی ناوگان محدود می‌کند؛ نمی‌توانید آزادانه از یک به پنج به بیست‌وپنج بپرید مگر اینکه تعداد نمونه‌ها همان را پشتیبانی کند. وقتی به درصد دقیق و مستقل از شمارش نمونه نیاز دارید، باید به ⁨weighted routing⁩ بروید.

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

با ⁨weighted routing⁩ روی ⁨load balancer⁩، ⁨API gateway⁩، یا ⁨service mesh⁩ می‌توانید نسبت دقیق را مستقل از تعداد نمونه تنظیم کنید. مثال مفهومی ⁨Istio⁩ روی اسلاید وزن نودوپنج به پنج را نشان می‌دهد—نه اینکه مجبور باشید دقیقاً همین ابزار را انتخاب کنید.

بدون مسیریابی نسخه‌آگاه یا وزنی، «⁨canary⁩» فقط برچسب استقرار است و لزوماً شعاع آسیب را محدود نمی‌کند. ظرفیت نمونه‌های ⁨canary⁩ را همچنان با سهم ترافیک هماهنگ نگه دارید. حالا سؤال بعدی: کدام کاربران وارد آن برش پنج‌درصدی می‌شوند؟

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

سه الگوی رایج انتخاب کاربر داریم. ⁨Random routing⁩ ساده است ولی ممکن است همان کاربر در درخواست‌های متوالی بین نسخه‌ها بپرد و تجربه‌اش ناسازگار شود. ⁨Sticky routing⁩ با هش‌کردن ⁨user ID⁩ کاربر را روی یک نسخه نگه می‌دارد.

⁨Targeted cohorts⁩ عمداً گروهی را انتخاب می‌کنند—کارمندان، یک منطقه، یا مشتریان کم‌حساس‌تر. سادگی، ثبات تجربه، و کنترل مواجهه با هم معامله می‌شوند. ولی اگر گروه خیلی باریک یا غیرنماینده باشد، باگ‌های واقعی را از دست می‌دهید—اسلاید بعد همین را نشان می‌دهد.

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

اگر فقط کارمندان یا فقط یک منطقه را ⁨canary⁩ کنید، ممکن است باگی که در مسیرهای دیگر ظاهر می‌شود اصلاً دیده نشود. حتی ⁨sticky assignment⁩ اگر روی گروهی غیرنماینده بیفتد، نمونه‌ی شما از واقعیت فاصله می‌گیرد.

هدف این نیست که «هر کسی» فوراً در معرض باشد؛ هدف این است که برش کوچک تا حد ممکن رفتار واقعی پایگاه کاربر را منعکس کند. بدون نمایندگی، ⁨canary⁩ احساس امنیت کاذب می‌دهد. حالا می‌رسیم به اینکه اصلاً چه چیزی را باید اندازه بگیرید.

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

سلامت فنی را با مقایسه‌ی ⁨canary⁩ و ⁨stable⁩ بسنجید، نه با یک عدد مطلق در خلأ. نرخ خطا، میانگین تأخیر و به‌ویژه ⁨p99⁩، به‌علاوه‌ی مصرف ⁨CPU⁩، حافظه، و اتصالات پایگاه‌داده مهم‌اند.

میانگین می‌تواند درخواست‌های کند را پنهان کند؛ برای همین دم توزیع لازم است. بعضی مشکلات منابع فقط وقتی سهم ترافیک بالا می‌رود ظاهر می‌شوند—پس در مراحل بعدی دوباره نگاه کنید. ولی متریک فنی همه‌چیز نیست؛ اسلاید بعد یک مثال کسب‌وکاری معروف را می‌آورد.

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

مثال درس را حفظ کنید: داشبورد فنی سبز است، اما نرخ تکمیل خرید از چهل درصد به سی‌ودو درصد افت می‌کند. یعنی کاربران آسیب می‌بینند بدون اینکه خطا یا تأخیر فریاد بزند.

متریک‌های کسب‌وکار مثل تکمیل ⁨checkout⁩، ثبت‌نام، و موفقیت پرداخت مکمل ضروری‌اند. بدون آن‌ها ⁨canary⁩ ممکن است نسخه‌ی مضر را سالم اعلام کند. قدم بعد محدودیت آماری است: اصلاً چقدر داده در آن یک درصد جمع می‌شود؟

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

حساب درس را دقیق نگه دارید: صد درخواست در ثانیه، یک درصد ⁨canary⁩ یعنی حدود یک درخواست در ثانیه؛ در پنج دقیقه تقریباً سیصد درخواست. اگر فقط دو تا شکست بخورند، تفکیک باگ واقعی از نوسان تصادفی سخت است.

باگی که از هر هزار درخواست یکی را بزند ممکن است در این نمونه اصلاً دیده نشود. سرویس کم‌ترافیک برای قضاوت ⁨canary⁩ تقلا می‌کند چون نمونه‌ی معنادار دیر جمع می‌شود. پس بین اطمینان آماری و میزان مواجهه باید معامله کنید.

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

دو محور اصلی دارید. افزایش ترافیک ⁨canary⁩ نمونه‌ی بزرگ‌تری می‌سازد ولی کاربران بیشتری را در معرض می‌گذارد. طولانی‌کردن هر مرحله اطمینان را بالا می‌برد ولی کل انتشار را کند می‌کند.

هیچ انتخابی رایگان نیست؛ تیم باید با توجه به شدت شکست احتمالی، حجم ترافیک، و تحمل ریسک، این معامله را صریح روی کاغذ بیاورد—نه اینکه پیش‌فرض پنج دقیقه را کورکورانه تکرار کند. هنوز یک محدودیت دیگر هست: بعضی مشکلات اصلاً در پنجره‌ی کوتاه ظاهر نمی‌شوند، حتی اگر درصد را کمی بالا ببرید.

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

مسیرهای کد نادر—مثل یک شاخه‌ی خاص صورت‌حساب—ممکن است در پنجره‌ی کوتاه اصلاً اجرا نشوند. نشت حافظه‌ی آهسته هم ممکن است ساعت‌ها بعد ظاهر شود، خیلی بعد از اینکه مرحله‌ی پنج‌دقیقه‌ای سبز شده باشد.

پس مدت هر مرحله باید با کندترین حالت شکست مهمی که می‌خواهید شکار کنید هم‌خوان باشد؛ نه فقط با عجله‌ی انتشار. ⁨canary⁩ همه‌ی باگ‌ها را پیدا نمی‌کند—فقط شانس دیدن بعضی‌ها را در شعاع کوچک‌تر بالا می‌برد. حالا می‌توان این تصمیم ارتقا یا برگشت را خودکار کرد.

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

حلقه‌ی تصمیم این‌گونه است: آستانه‌ها را تعریف کنید، در هر مرحله صبر کنید، ⁨canary⁩ و ⁨stable⁩ را در همان بازه‌ی زمانی مقایسه کنید، و اگر داخل آستانه بود ارتقا دهید؛ اگر شکست، ترافیک را به پایدار برگردانید.

مقایسه‌ی هم‌زمان مهم است تا اوج طبیعی ترافیک—مثلاً شلوغی ناهار—را با اثر انتشار اشتباه نگیرید. اتوماسیون سرعت و نظم می‌دهد، ولی ادعای کشف همه‌ی نقص‌ها را ندارد. حالا چند ابزار معروف این حلقه را می‌بینیم.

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

⁨Argo Rollouts⁩، ⁨Flagger⁩، و ⁨Kayenta⁩—که با ⁨Spinnaker⁩ کار می‌کند—نمونه‌های شناخته‌شده‌اند، نه انتخاب اجباری. همه‌شان روی تعریف متریک و آستانه زنده‌اند؛ بدون سیگنال معنادار، فقط تشریفات اتوماسیون می‌ماند.

جدول نمونه نشان می‌دهد چطور دروازه‌ی نرخ خطا و ⁨p99⁩ می‌تواند نسبی به ⁨stable⁩ تنظیم شود. ابزار کار را سریع‌تر می‌کند؛ قضاوت طراحی متریک هنوز با تیم است. وقتی آستانه بشکند، برگشت ترافیک چگونه است؟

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

اگر در پنج درصد خطاها بالا برود، وزن ⁨v2⁩ را صفر می‌کنید و ترافیک به ⁨stable v1⁩ برمی‌گردد. نسخه‌ی پایدار همچنان در حال اجراست؛ معمولاً نیازی به بازسازی یا دیپلوی دوباره نیست.

شعاع آسیب به همان سهم ⁨canary⁩ محدود می‌ماند—به‌شرطی که مسیریابی واقعاً وزنی و نسخه‌آگاه باشد. این یکی از جذابیت‌های اصلی الگو است. ولی یک هشدار مهم داریم: برگشت ترافیک، اثرهای جانبی را پاک نمی‌کند.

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

وقتی وزن ⁨canary⁩ صفر می‌شود، فقط مواجهه‌ی ترافیک معکوس می‌شود. نوشتن در پایگاه‌داده، ایمیل، ⁨webhook⁩، یا پیام صف که ⁨v2⁩ فرستاده، سر جایش می‌ماند—کاربر ممکن است دوباره ⁨v1⁩ را ببیند، ولی اثر بیرونی قبلاً رخ داده است.

پس ⁨rollback⁩ اپلیکیشن را با ⁨rollback⁩ داده اشتباه نگیرید؛ دومی خودکار نیست و اغلب دستی، جبرانی، یا اصلاً غیرممکنِ تمیز است. طراحی انتشار باید از ابتدا فرض کند بعضی اثرهای جانبی ماندگار می‌مانند. همین نکته ما را به سازگاری پایگاه‌داده‌ی مشترک در طول انتشار می‌برد.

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

در طول ⁨canary⁩—که ممکن است ساعت‌ها طول بکشد—هر دو نسخه به یک پایگاه‌داده وصل‌اند. حتی بعد از برگشت ترافیک به ⁨v1⁩، داده‌هایی که ⁨v2⁩ نوشته ممکن است بماند؛ پس اسکیما باید تا پایان پنجره برای هر دو نسخه قابل‌فهم بماند.

تغییرات شکننده که فقط ⁨v2⁩ می‌فهمد، ⁨rollback⁩ ترافیک را خطرناک می‌کند. سازگاری روبه‌عقب اینجا پیش‌نیاز است، نه جزئیات اختیاری. حالا محدودیت‌هایی که خود الگو را ضعیف می‌کنند مرور می‌کنیم.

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

ترافیک کم نمونه‌ی ضعیف می‌سازد. مسیرهای نادر ممکن است در پنجره دیده نشوند. تغییر هماهنگ چند سرویس انتساب علت را تار می‌کند—نمی‌فهمید کدام سرویس متریک را خراب کرد. پیچیدگی عملیاتی و نبود تله‌متری نسخه‌محور هم خطرناک است؛ بدون مانیتورینگ درست و آستانه‌ی روشن، ⁨canary⁩ خراب می‌تواند بی‌صدا بماند و فقط بعد از گسترش کامل دیده شود.

این‌ها شکست الگو نیستند؛ مرزهایش هستند. اگر سیگنال یا کنترل مسیریابی ندارید، درصد کم به‌تنهایی ایمنی نمی‌آورد. حالا جمع می‌کنیم کِی مناسب است و کِی نه.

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

⁨Canary⁩ وقتی خوب می‌نشیند که ترافیک برای متریک معنادار کافی باشد، شکست انتشار جدی باشد، نقص‌ها احتمالاً فقط در پروداکشن دیده شوند، و مانیتورینگ به‌همراه کنترل ترافیک قابل‌اتکا باشد.

اگر ترافیک خیلی کم است، تغییر باید هم‌زمان به همه برسد، یا متریک نسخه‌جدا ندارید، الگوی ضعیف‌تری است. در آن حالت ⁨Rolling⁩ یا ⁨Blue-Green⁩ با ⁨health checks⁩ مناسب ممکن است ساده‌تر و صادقانه‌تر باشد. در پایان، رابطه‌ی ⁨canary⁩ با ⁨feature flags⁩ را روشن می‌کنیم تا قاطی نشوند.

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

این دو تا را یکی ندانید. ⁨Canary⁩ می‌پرسد آیا کد جدید زیر ترافیک واقعی امن اجرا می‌شود؛ مسیریابی استقرار را کنترل می‌کند. ⁨Feature flag⁩ می‌پرسد آیا کاربر رفتار جدید را می‌بیند؛ می‌تواند بدون ⁨redeploy⁩ خاموش شود.

می‌توانید هر دو را ترکیب کنید: کد را با ⁨canary⁩ امتحان کنید و ویژگی حساس را پشت پرچم نگه دارید. لایه‌ها مکمل‌اند، جایگزین هم نیستند. اسلاید آخر حلقه‌ی بازخورد کنترل‌شده را جمع می‌کند.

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

جمع‌بندی حلقه‌ی ⁨canary⁩: مستقر کنید؛ برش نماینده و کوچک بدهید؛ متریک فنی و کسب‌وکار را با ⁨stable⁩ مقایسه کنید؛ ارتقا دهید یا وزن را صفر کنید؛ و سازگاری داده را در کل پنجره حفظ کنید.

اصول مرکزی: ترافیک نماینده، شواهد کافی، سیگنال نسخه‌محور، مواجهه‌ی مرحله‌ای، و آگاهی از اثرهای جانبی ماندگار. بدون مسیریابی درست و مانیتورینگ، درصد کم فقط برچسب است. ممنون که همراه بودید؛ بگویید در تیمتان دروازه‌ی ⁨canary⁩ را بیشتر با متریک فنی می‌بندید یا با سیگنال کسب‌وکار.

</div>
-->
