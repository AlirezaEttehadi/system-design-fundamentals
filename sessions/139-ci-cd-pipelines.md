---
theme: default
title: CI/CD Pipelines
info: |
  CI/CD Pipelines: From Commit to Production — System Design Fundamentals,
  Session 139. A Persian-narrated educational video covering manual release
  failure modes, Continuous Integration vs Continuous Delivery vs Continuous
  Deployment, pipeline stages (Trigger → Build → Test → Package → Staging →
  Production), PR and main dual triggers, reproducible builds and lock files,
  the Test Pyramid and fail-fast ordering, static checks, build-once promote
  everywhere, runtime config and secrets, staging gaps, production strategies
  with smoke tests and metric rollback, Pipeline as Code, pipeline speed
  optimization, and the four DORA metrics. All slide text is English; speaker
  notes are Persian.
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
  ogTitle: CI/CD Pipelines — From Commit to Production
  ogDescription: Automating the path from code change to reliable delivery
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 139</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">CI/CD Pipelines<br><span style="color:#f4c14a">From Commit to Production</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Automating the path from code change to reliable delivery
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="70" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="55" y="66" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">Commit</text>
    <ScArrow :x1="95" :y1="61" :x2="125" :y2="61" color="#7dd3fc" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="130" y="40" width="70" height="42" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="165" y="66" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">Build</text>
    <ScArrow :x1="205" :y1="61" :x2="235" :y2="61" color="#a5b4fc" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="240" y="40" width="70" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
    <text x="275" y="66" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">Test</text>
    <ScArrow :x1="315" :y1="61" :x2="345" :y2="61" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="350" y="40" width="90" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="395" y="66" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Package</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="230" :y1="95" :x2="230" :y2="130" color="#3a4d68" :width="2" />
    <rect x="80" y="140" width="120" height="48" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="1.8" />
    <text x="140" y="169" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Staging</text>
    <ScArrow :x1="210" :y1="164" :x2="260" :y2="164" color="#fb923c" :width="2" flow />
    <rect x="270" y="140" width="130" height="48" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8" />
    <text x="335" y="169" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Production</text>
  </g>
  <g class="sc-in" style="--d:.54s">
    <rect x="70" y="220" width="320" height="50" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="250" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Guarded conveyor belt · stop on failure</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سی و نهم ⁨System Design Fundamentals⁩. موضوع امروز ⁨CI/CD Pipelines⁩ه: چطور مسیر از یه تغییر کد تا تحویل قابل‌اعتماد به ⁨Production⁩ رو خودکار کنیم، نه اینکه به حافظه و حوصله‌ی آدم تکیه کنیم.

روی اسلاید یه جریان ساده می‌بینید: ⁨Commit⁩، ⁨Build⁩، ⁨Test⁩، ⁨Package⁩، بعد ⁨Staging⁩ و در آخر ⁨Production⁩. ایده‌ی اصلی اینه که انتشار دستی پر از خطای انسانیه. ⁨pipeline⁩ مثل یه نوار نقاله‌ی محافظت‌شده، هر مرحله رو به‌عنوان دروازه‌ی کیفیت اجرا می‌کنه و روی شکست متوقف می‌شه. توی این دوازده تا پانزده دقیقه‌ی بعدی سه مفهوم ⁨CI⁩، ⁨Continuous Delivery⁩ و ⁨Continuous Deployment⁩، هرم تست، قانون «یک‌بار بسازید و همه‌جا ارتقا بدید»، و متریک‌های ⁨DORA⁩ رو مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Why Automation Exists</div>

# The Problem with Manual Releases

<div class="sc-lead">Human execution · fragile scripts · unpredictable outcomes</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="130" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Local drift</text>
    <text x="130" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">“Works on my machine”</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="250" y="20" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="350" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Skipped steps</text>
    <text x="350" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Forgot a build or migrate</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="470" y="20" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="570" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Wrong branch</text>
    <text x="570" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Deployed feature/hotfix mix</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="690" y="20" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="790" y="58" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Script drift</text>
    <text x="790" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Tribal, unreviewed steps</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="160" y="160" width="600" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="202" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="700">Automation turns release into a repeatable, guarded conveyor belt</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

انتشار دستی یعنی یه آدم باید چند مرحله رو به ترتیب درست اجرا کنه: ساخت، تست، بسته‌بندی، انتخاب شاخه، و استقرار. در عمل محیط لوکال با سرور فرق داره، یه مرحله فراموش می‌شه، از شاخه‌ی اشتباه دیپلوی می‌شه، یا اسکریپت‌های قبیله‌ای هر کی نسخه‌ی خودش رو داره.

نتیجه باگ‌های غیرقابل‌پیش‌بینی و شب‌های استرس‌زاست. ⁨CI/CD⁩ این فرآیند رو از حافظه و شانس جدا می‌کنه و به یه نوار نقاله‌ی تکرارپذیر با نگهبان تبدیل می‌کنه. همون گام‌ها، هر بار، با توقف روی شکست. حالا سه اصطلاحی رو که اغلب با هم قاطی می‌شن جدا کنیم.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">Three Terms · One Spectrum</div>

# Defining CI, CD, and CD: The Three Tiers

<div class="sc-lead">Who pushes the final production button?</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:28%">Practice</th>
      <th style="width:42%">What it means</th>
      <th style="width:30%">Production trigger</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td style="color:#bae6fd">Continuous Integration</td>
      <td>Frequent merges to main · automated build &amp; tests · stops when safety is verified</td>
      <td style="color:#fecaca">No automatic prod deploy</td>
    </tr>
    <tr class="sc-in" style="--d:.14s">
      <td style="color:#fde68a">Continuous Delivery</td>
      <td>Every passing change yields a deployable artifact ready for production</td>
      <td style="color:#fdba74">Manual approval / gate</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td style="color:#a7f3d0">Continuous Deployment</td>
      <td>Removes the manual gate · pipeline itself ships every green change</td>
      <td style="color:#99f6e4">Fully automatic</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Confidence decides Delivery vs Deployment — not buzzwords
</div>

<!--
<div dir="rtl" lang="fa">

سه لایه رو دقیق جدا کنید. ⁨Continuous Integration⁩ یعنی ادغام مکرر توی ⁨main⁩، اغلب روزانه، با ساخت و تست خودکار. وقتی ایمنی تأیید شد متوقف می‌شه و خودکار به ⁨Production⁩ نمی‌ره.

⁨Continuous Delivery⁩ یه قدم جلوتره. هر تغییر سبز یه ⁨artifact⁩ قابل‌استقرار می‌سازه که آماده‌ی پروداکشنه، ولی قبل از انتشار نهایی یه تأیید دستی یا دروازه لازمه. ⁨Continuous Deployment⁩ همون دروازه‌ی دستی رو برمی‌داره. خودِ ⁨pipeline⁩ هر تغییر پاس‌شده رو مستقر می‌کنه. انتخاب بین ⁨Delivery⁩ و ⁨Deployment⁩ به میزان اعتماد تیم به تست‌ها و مانیتورینگ بستگی داره، نه به مد روز. حالا آناتومی ⁨pipeline⁩ مدرن رو ببینیم.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">Pipeline Anatomy</div>

# Anatomy of a Modern Pipeline

<div class="sc-lead">Sequential hard checkpoints · fail-fast on every stage</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="70" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="75" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Trigger</text>
    <text x="75" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:10px">PR / Push</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="150" :y1="105" :x2="175" :y2="105" color="#3a4d68" :width="2" />
    <rect x="185" y="70" width="110" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="240" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Build</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="305" :y1="105" :x2="330" :y2="105" color="#3a4d68" :width="2" />
    <rect x="340" y="70" width="110" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="395" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Test</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="460" :y1="105" :x2="485" :y2="105" color="#3a4d68" :width="2" />
    <rect x="495" y="70" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="555" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Package</text>
    <text x="555" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Artifact</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="625" :y1="105" :x2="650" :y2="105" color="#3a4d68" :width="2" />
    <rect x="660" y="70" width="110" height="70" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2" />
    <text x="715" y="110" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Staging</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="780" :y1="105" :x2="800" :y2="105" color="#3a4d68" :width="2" />
    <rect x="810" y="70" width="100" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="860" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Prod</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="200" y="180" width="520" height="55" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="214" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Fail-Fast · Stop on Failure — defective code never proceeds</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨pipeline⁩ مدرن یه زنجیره‌ی خطی از ایستگاه‌های سخته. ⁨Trigger⁩ با ⁨Pull Request⁩ یا ⁨Push⁩ شروع می‌شه، بعد ⁨Build⁩، ⁨Test⁩، ⁨Package⁩ برای ساخت ⁨Artifact⁩، بعد ⁨Staging⁩ و در آخر ⁨Production⁩.

هر مرحله یه دروازه‌ی کیفیته. اگه ⁨Build⁩ بشکنه، تست اجرا نمی‌شه. اگه تست قرمز بشه، بسته‌بندی و استقرار متوقف می‌مونه. این همون فلسفه‌ی ⁨Fail-Fast⁩ه. کد معیوب اجازه نداره جلوتر بره و هزینه و ریسک رو بزرگ‌تر کنه. از اسلاید بعد، از خودِ ⁨Trigger⁩ شروع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Trigger
---

<div class="sc-kicker">Stage · Trigger</div>

# Trigger: Pull Requests and Main Branch Protection

<div class="sc-lead">Green PR checks are necessary — not always sufficient</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="400" height="200" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="2" />
    <text x="230" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Pull Request path</text>
    <text x="230" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Branch opens PR</text>
    <text x="230" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Automated checks run</text>
    <text x="230" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Block merge if red</text>
    <text x="230" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">+ required code review</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="490" y="30" width="400" height="200" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
    <text x="690" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Protected main path</text>
    <text x="690" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Merge lands on main</text>
    <text x="690" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Pipeline re-runs on combined code</text>
    <text x="690" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Catch multi-PR conflicts</text>
    <text x="690" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Individually green ≠ jointly green</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Trigger⁩ دو مسیر داره. وقتی ⁨Pull Request⁩ باز می‌شه، چک‌های خودکار قبل از ادغام اجرا می‌شن تا تغییر بد وارد ⁨main⁩ نشه. قانون‌های حفاظت شاخه معمولاً چک‌های سبز به‌علاوه‌ی ⁨code review⁩ رو اجباری می‌کنن.

ولی تست سبز روی ⁨PR⁩ لازمه، کافی نیست. دو تا ⁨PR⁩ ممکنه جداگانه سبز باشن و بعد از ادغام هم‌زمان با هم تداخل داشته باشن. برای همین بعد از ادغام، روی ⁨main⁩ محافظت‌شده ⁨pipeline⁩ دوباره اجرا می‌شه تا وضعیت ترکیب‌شده‌ی کد رو بسنجه. بعد می‌رسیم به مرحله‌ی ⁨Build⁩ و بازتولیدپذیری.

</div>
-->

---
layout: default
class: sc
section: Build
---

<div class="sc-kicker">Stage · Build</div>

# Build: Achieving Reproducible Builds

<div class="sc-lead">Same inputs · same environment · identical output every time</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="180" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Source Code</text>
    <text x="130" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">commit SHA</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <text x="250" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:22px" font-weight="700">+</text>
    <rect x="280" y="50" width="180" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="370" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Lock File</text>
    <text x="370" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exact dependency pins</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="490" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:22px" font-weight="700">+</text>
    <rect x="520" y="50" width="200" height="110" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="620" y="88" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Ephemeral</text>
    <text x="620" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Container</text>
    <text x="620" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">clean · isolated</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <text x="750" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:22px" font-weight="700">=</text>
    <rect x="780" y="60" width="120" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="840" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Identical</text>
    <text x="840" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">build</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Example: prefer <tspan class="sc-mono" fill="#99f6e4">npm ci</tspan> over <tspan class="sc-mono" fill="#fecaca">npm install</tspan> — honor the Lock File strictly</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ساخت باید توی زمان‌های مختلف و روی ماشین‌های مختلف قابل‌بازتولید باشه. فرمول ساده‌ست: کد منبع به‌علاوه‌ی ⁨Lock File⁩ که نسخه‌ی دقیق وابستگی‌ها رو قفل می‌کنه، به‌علاوه‌ی محیط ایزوله‌ی موقت مثل یه کانتینر ⁨ephemeral⁩، خروجی یکسانی می‌ده.

بدون قفل وابستگی، ممکنه نیمه‌شب یه پکیج بالادستی نسخه‌ی جزئی عوض کنه و بیلد بشکنه. همون کابوس «روی ماشین من کار می‌کنه». مثال عملی توی اکوسیستم ⁨Node⁩: ⁨npm ci⁩ دقیقاً از ⁨Lock File⁩ پیروی می‌کنه، در حالی که ⁨npm install⁩ ممکنه قفل رو بازنویسی یا نرم کنه. بعد از ساخت مطمئن، نوبت لایه‌بندی تست‌هاست.

</div>
-->

---
layout: default
class: sc
section: Test
---

<div class="sc-kicker">Stage · Test</div>

# The Test Stage: The Test Pyramid

<div class="sc-lead">Optimize speed, coverage, and stability together</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <polygon points="460,30 560,100 360,100" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="460" y="72" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">E2E</text>
    <text x="700" y="70" text-anchor="start" fill="#fecaca" style="font-size:12px" font-weight="700">Minutes · few · critical journeys</text>
    <text x="700" y="90" text-anchor="start" fill="#93a6bd" style="font-size:11px">Full browser · most fragile</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <polygon points="340,115 580,115 640,185 280,185" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="158" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Integration</text>
    <text x="700" y="145" text-anchor="start" fill="#fde68a" style="font-size:12px" font-weight="700">Seconds–minutes · fewer</text>
    <text x="700" y="165" text-anchor="start" fill="#93a6bd" style="font-size:11px">App + real database, etc.</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <polygon points="260,200 660,200 740,260 180,260" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="238" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Unit</text>
    <text x="700" y="225" text-anchor="start" fill="#99f6e4" style="font-size:12px" font-weight="700">Milliseconds · thousands</text>
    <text x="700" y="245" text-anchor="start" fill="#93a6bd" style="font-size:11px">Small isolated logic</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Test Pyramid⁩ تعادل سرعت، پوشش و پایداری رو شکل می‌ده. قاعده‌ی وسیع ⁨Unit tests⁩ه: منطق کوچیک و ایزوله، توی میلی‌ثانیه، هزاران تست. لایه‌ی میانی ⁨Integration tests⁩ تعامل اجزا رو می‌سنجه. مثلاً اپ با یه دیتابیس واقعی. توی مقیاس ثانیه تا دقیقه و تعداد کمتر.

قله‌ی باریک ⁨End-to-end⁩ یا ⁨E2E⁩ه: جریان کامل کاربر توی مرورگر واقعی، کندترین و شکننده‌ترین لایه، فقط برای سفرهای حیاتی. اگه همه‌چیز رو ⁨E2E⁩ کنید، فیدبک دیر می‌رسه و تست‌ها شکننده می‌شن. اسلاید بعد ترتیب اجرا و فلسفه‌ی ⁨fail-fast⁩ رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Test
---

<div class="sc-kicker">Fail-Fast Ordering</div>

# Fail-Fast Execution Ordering

<div class="sc-lead">Surface defects early — never burn twenty minutes of E2E on a unit failure</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="840" height="36" rx="8" fill="rgba(42,63,92,0.55)" />
    <rect x="40" y="40" width="160" height="36" rx="8" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
    <text x="120" y="63" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Unit · 30s</text>
    <text x="320" y="63" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Integration cancelled</text>
    <text x="620" y="63" text-anchor="middle" fill="#93a6bd" style="font-size:12px">E2E never started</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="120" :y1="90" :x2="120" :y2="130" color="#fb7185" :width="2.2" />
    <rect x="40" y="140" width="280" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="180" y="175" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Unit suite fails</text>
    <text x="180" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Pipeline stops immediately</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="360" y="140" width="520" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="620" y="175" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Save developer time + compute cost</text>
    <text x="620" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fast tests first · expensive layers last</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب اجرا مهمه. اول تست‌های سریع ⁨Unit⁩. اگه توی سی ثانیه قرمز شدن، ⁨pipeline⁩ فوراً متوقف می‌شه و اجراهای گرون ⁨Integration⁩ و بیست دقیقه‌ی ⁨E2E⁩ اصلاً شروع نمی‌شن.

این ⁨fail-fast⁩ هم زمان توسعه‌دهنده رو حفظ می‌کنه هم هزینه‌ی محاسبات رو. فیدبک زود برسه تا دیباگ توی همون کانتکست ذهنی انجام بشه، نه بعد از یه ساعت انتظار. کنار تست‌های اجرایی، چک‌های ایستا هم سریع و کم‌هزینه خطا می‌گیرن. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Non-Executing Checks</div>

# Static Checks: Catching Errors Without Running Code

<div class="sc-lead">Fast guards that run beside unit tests — before human review</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#7dd3fc; color:#bae6fd">Linters</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Style &amp; syntax</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Catch formatting and obvious mistakes early</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Type Checkers</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Type safety</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Mismatch catches without executing paths</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.06s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Dependency Scanners</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Known CVEs</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Flag vulnerable packages before merge</div>
  </div>
  <div v-click class="sc-card bad sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Secret Scanners</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Leaked credentials</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Stop accidental API keys and tokens</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌های ایستا کد رو اجرا نمی‌کنن، ولی سریع و ارزون جلوی خیلی از خطاها رو می‌گیرن. ⁨Linters⁩ سبک و نحو رو نگه می‌دارن. ⁨Type checkers⁩ ناسازگاری نوع رو قبل از اجرای مسیرها پیدا می‌کنن.

اسکنر آسیب‌پذیری وابستگی‌ها ⁨CVE⁩های شناخته‌شده رو علامت می‌زنه. اسکنر ⁨Secret⁩ جلوی نشت تصادفی کلید ⁨API⁩ و توکن رو می‌گیره، قبل از اینکه توی تاریخچه‌ی گیت ماندگار بشه. اینا معمولاً کنار ⁨Unit tests⁩ اول ⁨pipeline⁩ میان تا بازبینی انسانی روی نویز پیش‌پاافتاده تلف نشه. حالا به قانون بسته‌بندی می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Package
---

<div class="sc-kicker">Stage · Package</div>

# Package: Build Once, Deploy Everywhere

<div class="sc-lead">One immutable artifact · promote the exact same bits</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="220" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="150" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Commit abc123</text>
    <text x="150" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-family="var(--slidev-font-mono)">my-app:abc123</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="275" :y1="85" :x2="330" :y2="85" color="#f4c14a" :width="2.2" flow />
    <rect x="340" y="40" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="440" y="78" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Registry</text>
    <text x="440" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Push once</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="440" :y1="145" :x2="440" :y2="175" color="#3a4d68" :width="2" />
    <rect x="80" y="185" width="140" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="216" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Dev</text>
    <rect x="280" y="185" width="140" height="50" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="350" y="216" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Staging</text>
    <rect x="480" y="185" width="140" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="550" y="216" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Production</text>
    <text x="720" y="216" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Same image · abc123</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قانون طلایی انتشار مدرن: ⁨Build Once, Deploy Everywhere⁩. از ⁨commit SHA⁩ یه ایمیج یا ⁨artifact⁩ تغییرناپذیر می‌سازید. مثلاً ⁨my-app:abc123⁩. یک‌بار به رجیستری پوش می‌کنید، و دقیقاً همون بایت‌ها رو از ⁨Dev⁩ به ⁨Staging⁩ و ⁨Production⁩ ارتقا می‌دید.

اگه برای هر محیط دوباره بیلد کنید، اختلاف‌های غیرقابل‌ردیابی ظاهر می‌شن: وابستگی، پرچم کامپایل، یا کش متفاوت. چیزی که توی استیجینگ تست شد دیگه همون چیزی نیست که به پروداکشن می‌ره. پیکربندی جدا می‌مونه. اسلاید بعد توضیح می‌ده چطور بدون پختن تنظیمات داخل ایمیج جلو برید.

</div>
-->

---
layout: default
class: sc
section: Package
---

<div class="sc-kicker">Config &amp; Secrets</div>

# Runtime Configuration &amp; Secret Separation

<div class="sc-lead">Immutable artifact · inject config at runtime · never bake secrets in</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="50" y="40" width="280" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="190" y="90" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Immutable image</text>
    <text x="190" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">my-app:abc123</text>
    <text x="190" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No DB URLs</text>
    <text x="190" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No credentials baked in</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="360" :y1="130" :x2="430" :y2="130" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="450" y="40" width="420" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="660" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Runtime injection</text>
    <text x="660" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Env vars per environment</text>
    <text x="660" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Secrets manager</text>
    <text x="660" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Vault · AWS Secrets Manager · …</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایمیج باید ثابت بمونه. آدرس دیتابیس، اعتبارنامه‌ها و تنظیمات محیطی موقع اجرا تزریق می‌شن. معمولاً با متغیر محیطی و یه ⁨secrets manager⁩ مثل ⁨Vault⁩ یا ⁨AWS Secrets Manager⁩.

رمزها نباید داخل ریپو، لایه‌ی ⁨Docker image⁩، یا تاریخچه‌ی گیت زندگی کنن. جدا کردن ⁨artifact⁩ از پیکربندی همون چیزیه که «یک‌بار بسازید، همه‌جا ارتقا بدید» رو ممکن می‌کنه. بایت‌های یکسان، رفتار محیطی متفاوت. بعد از بسته‌بندی امن، نوبت لباس‌تمرین پیش از پروداکشنه: ⁨Staging⁩.

</div>
-->

---
layout: default
class: sc
section: Staging
---

<div class="sc-kicker">Stage · Staging</div>

# Staging Environment: Verification &amp; Promotion

<div class="sc-lead">Pre-production dress rehearsal · deeper checks before the final gate</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="140" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Artifact abc123</text>
    <text x="140" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Promoted from registry</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="100" :x2="310" :y2="100" color="#fb923c" :width="2.2" flow />
    <rect x="320" y="40" width="260" height="120" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2" />
    <text x="450" y="80" text-anchor="middle" fill="#fdba74" style="font-size:15px" font-weight="800">Staging replica</text>
    <text x="450" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">E2E · performance · smoke</text>
    <text x="450" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Mirrors prod infrastructure</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="595" :y1="100" :x2="650" :y2="100" color="#3a4d68" :width="2" />
    <rect x="660" y="50" width="220" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="770" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Manual approval</text>
    <text x="770" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Continuous Delivery gate</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Passing staging lowers risk — then promote the same artifact</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Staging⁩ لباس‌تمرین پیش از پروداکشنه: زیرساخت شبیه پروداکشن، همون ⁨artifact⁩ از رجیستری، و چک‌های عمیق‌تر مثل ⁨E2E⁩، عملکرد، و ⁨smoke⁩. هدف اینه قبل از مواجهه‌ی واقعی کاربرها، یکپارچگی رو با اطمینان بالاتر بسنجید.

توی ⁨Continuous Delivery⁩ معمولاً بعد از استیجینگ یه دروازه‌ی تأیید دستی میاد. آدم دکمه‌ی نهایی رو می‌زنه. توی ⁨Continuous Deployment⁩ همین ارتقا می‌تونه خودکار باشه. مهم اینه که همون ایمیج ارتقا پیدا کنه، نه اینکه از نو بیلد بشه. ولی استیجینگ محدودیت داره. اسلاید بعد صادقانه می‌گه چرا استیجینگ پروداکشن نیست.

</div>
-->

---
layout: default
class: sc
section: Staging
---

<div class="sc-kicker">Honest Limits</div>

# Staging Gaps: Why Staging Is Not Production

<div class="sc-lead">Passing staging reduces risk — it does not eliminate it</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="400" height="200" rx="16" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="2" />
    <text x="240" y="70" text-anchor="middle" fill="#fdba74" style="font-size:16px" font-weight="800">Staging</text>
    <text x="240" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Synthetic / smaller datasets</text>
    <text x="240" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Little or no real traffic</text>
    <text x="240" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Simplified dependencies</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="30" width="400" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="680" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Production</text>
    <text x="680" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Real users · peak load</text>
    <text x="680" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">In-flight jobs · edge cases</text>
    <text x="680" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Messy real-world patterns</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

استیجینگ معمولاً داده‌ی مصنوعی یا کوچیک‌تر داره، ترافیک واقعی نداره، و وابستگی‌ها ساده‌ترن. پروداکشن کاربر واقعی، اوج بار، ⁨job⁩های در حال اجرا، و الگوهای لبه‌ای دنیای واقعی رو داره. چیزهایی که توی استیجینگ کامل بازسازی نمی‌شن.

پس سبز شدن استیجینگ ریسک رو کم می‌کنه، حذف نمی‌کنه. برای همین استراتژی استقرار توی پروداکشن و تأیید بعد از استقرار مهم‌ان. باید فرض کنیم هنوز ممکنه چیزی توی دنیای واقعی بشکنه. اسلاید بعد سه الگوی رایج کنترل شعاع آسیب رو مرور می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Stage · Production</div>

# Deploy to Production: Strategies &amp; Release

<div class="sc-lead">How you roll out matters as much as what you built</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Rolling</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Gradual replace</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Instances update in batches · limited blast radius per step</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.06s; padding:0.85rem; border-color:rgba(125,211,252,0.45)">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#7dd3fc; color:#bae6fd">Blue-Green</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Environment flip</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Idle green ready · cut traffic · fast traffic rollback</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.1s; padding:0.85rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.62rem">Canary</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Slice of traffic</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Expose a small % first · expand if healthy</div>
  </div>
</div>

<div v-click class="mt-3 sc-chip good sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Pipeline delivers the artifact — deployment strategy controls exposure
</div>

<!--
<div dir="rtl" lang="fa">

وقتی ⁨artifact⁩ به پروداکشن می‌رسه، «چطور» مستقر می‌شه به‌اندازه‌ی «چی» ساختید مهمه. ⁨Rolling⁩ نمونه‌ها رو دسته‌دسته عوض می‌کنه و شعاع آسیب هر گام رو محدود نگه می‌داره. ⁨Blue-Green⁩ یه محیط آماده‌ی موازی داره و با سوییچ ترافیک جابه‌جا می‌شه. برگشت ترافیک هم سریعه.

⁨Canary⁩ اول تکه‌ی کوچیکی از ترافیک رو در معرض نسخه‌ی جدید می‌ذاره و اگه سالم موند گسترش می‌ده. ⁨pipeline⁩ ⁨artifact⁩ رو می‌رسونه. استراتژی استقرار میزان مواجهه و شعاع انفجار رو کنترل می‌کنه. ولی کار ⁨pipeline⁩ با بالا اومدن کانتینر تموم نمی‌شه. اسلاید بعد حلقه‌ی تأیید زنده رو می‌بنده.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Verify Live</div>

# Post-Deployment Verification &amp; Metric Rollback

<div class="sc-lead">The pipeline is not done when the container starts</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="70" width="170" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="115" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Deploy done</text>
    <text x="115" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Artifact live</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="215" :y1="110" :x2="255" :y2="110" color="#3a4d68" :width="2" />
    <rect x="265" y="70" width="190" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="360" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Smoke tests</text>
    <text x="360" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Critical endpoints</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="470" :y1="110" :x2="510" :y2="110" color="#3a4d68" :width="2" />
    <rect x="520" y="70" width="190" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="615" y="105" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Watch metrics</text>
    <text x="615" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Errors · latency</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="725" :y1="110" :x2="760" :y2="110" color="#3a4d68" :width="2" />
    <rect x="770" y="70" width="120" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="830" y="105" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Rollback</text>
    <text x="830" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">On breach</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Automated rollback when error-rate or latency thresholds break</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بعد از استقرار، ⁨smoke tests⁩ روی اندپوینت‌های حیاتی می‌زنن تا سرویس واقعاً پاسخ‌گو باشه. هم‌زمان ⁨pipeline⁩ یا سیستم نظارتی متریک‌های زنده مثل نرخ خطا و تأخیر پاسخ رو می‌پایه.

اگه آستانه‌ها شکسته بشن، ⁨rollback⁩ خودکار حلقه رو می‌بنده. سریع برگردید به نسخه‌ی سالم قبلی. کار ⁨pipeline⁩ فقط «بالا آوردن کانتینر» نیست. تأیید سلامت سرویس زنده و بازیابی سریع بخشی از همون جریان تحویله. حالا از «چی اجرا می‌شه» می‌ریم به «تعریف ⁨pipeline⁩ کجا زندگی می‌کنه».

</div>
-->

---
layout: default
class: sc
section: As Code
---

<div class="sc-kicker">Pipeline as Code</div>

# Pipeline as Code

<div class="sc-lead">Version-controlled workflows · reviewed with application code</div>

<div class="mt-2" style="display:grid; grid-template-columns: 1.15fr 0.85fr; gap:0.85rem; align-items:stretch">
<pre class="sc-in" style="--d:.08s; margin:0; padding:0.85rem 1rem; border-radius:14px; border:1px solid #2a3f5c; background:rgba(16,27,43,0.95); font-size:0.72rem; line-height:1.45; overflow:hidden"><code style="color:#d5e0ee; font-family:var(--slidev-font-mono)"># .github/workflows/ci.yml
name: ci
on: [push, pull_request]
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - run: npm run lint
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - run: npm test
  build:
    needs: [lint, test]
    runs-on: ubuntu-latest
    steps:
      - run: npm ci && npm run build</code></pre>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Why it matters</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">Workflow lives in git</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.45">Same peer review as app code</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.45">Triggers: <span class="sc-mono" style="color:#99f6e4">push</span> / <span class="sc-mono" style="color:#99f6e4">pull_request</span></div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.45">Jobs: lint · test · build</div>
    <div class="mt-2 muted" style="font-size:0.88rem; line-height:1.45"><span class="sc-mono" style="color:#99f6e4">npm ci</span> honors Lock File</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Pipeline as Code⁩ یعنی تعریف ⁨pipeline⁩، مثل فایل ⁨.github/workflows/ci.yml⁩ توی ⁨GitHub Actions⁩، کنار کد اپ نسخه‌بندی می‌شه. تریگرها ⁨push⁩ و ⁨pull_request⁩ هستن. ⁨job⁩هایی مثل ⁨lint⁩، ⁨test⁩ و ⁨build⁩ با ⁨npm ci⁩ وابستگی‌ها رو قفل‌شده نصب می‌کنن.

مزیت بزرگ اینه که تغییر زیرساخت تحویل هم ⁨code review⁩ می‌شه، قابل‌ردیابیه، و از اسکریپت‌های مخفی روی لپ‌تاپ یه نفر جدا می‌شه. وقتی تعریف ⁨pipeline⁩ کد شد، سرعتش هم به یه دغدغه‌ی مهندسی تبدیل می‌شه. اسلاید بعد هزینه‌ی ⁨pipeline⁩ کند رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Speed
---

<div class="sc-kicker">Feedback Loop</div>

# The Cost of a Slow Pipeline

<div class="sc-lead">Target roughly 10–15 minutes — an hour invites risky batching</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="400" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">~10 minute feedback</text>
    <text x="240" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Quick fixes · small PRs</text>
    <text x="240" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stay in flow</text>
    <text x="240" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Debug while context is fresh</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="30" width="400" height="190" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="680" y="70" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">~60 minute feedback</text>
    <text x="680" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Context switching</text>
    <text x="680" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Batched mega-commits</text>
    <text x="680" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Delayed, harder debugging</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هدف عملی برای حلقه‌ی فیدبک حدود ده تا پانزده دقیقه‌ست. اگه ⁨pipeline⁩ حدود ده دقیقه باشه، ⁨PR⁩ها کوچیک می‌مونن، اصلاح سریعِ، و توسعه‌دهنده توی همون جریان ذهنی می‌مونه.

اگه فیدبک شصت دقیقه طول بکشه، آدما سوییچ کانتکست می‌کنن، تغییرها رو دسته‌بندی می‌کنن و «مگا‌کامیت»های پرریسک می‌سازن. دیباگ هم دیر و سخت‌تر می‌شه. سرعت ⁨pipeline⁩ فقط راحتی نیست. روی کیفیت انتشار اثر مستقیم داره. اسلاید بعد سه اهرم مشخص برای تندتر کردنش رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Speed
---

<div class="sc-kicker">Optimization Levers</div>

# Keeping Pipelines Fast: Optimization Tactics

<div class="sc-lead">Shave minutes until the loop stays in the 10–15 minute band</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.62rem">1</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Dependency Caching</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Reuse downloaded packages across runs instead of cold installs</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip teal" style="font-size:0.62rem">2</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Parallel Test Sharding</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Split suites across workers so wall-clock time collapses</div>
  </div>
  <div v-click class="sc-card sc-in" style="--d:.1s; padding:0.9rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#7dd3fc; color:#bae6fd">3</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Impacted Tests Only</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Run selective suites tied to changed code paths</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه اهرم رایج برای تند کردن ⁨pipeline⁩. اول ⁨Dependency Caching⁩ تا هر اجرا از صفر پکیج دانلود نکنه. دوم ⁨Parallel Test Sharding⁩ تا سوئیت‌ها روی چند ورکر موازی بشکنن و زمان ساعت‌دیواری کم بشه.

سوم اجرای گزینشی تست‌های تحت‌تأثیر. فقط مسیرهایی که تغییر کردن. تا روی هر ⁨PR⁩ کل دنیای تست رو بی‌دلیل نسوزونید. هدف این نیست که کیفیت رو فدا کنید. هدف نگه داشتن فیدبک توی باند ده تا پانزده دقیقه‌ایه تا تیم رفتار سالم انتشار رو حفظ کنه. وقتی سرعت رو جدی گرفتید، باید بسنجید. این‌جا ⁨DORA⁩ وارد می‌شه.

</div>
-->

---
layout: default
class: sc
section: DORA
---

<div class="sc-kicker">Industry Benchmarks</div>

# Measuring CI/CD: The DORA Metrics

<div class="sc-lead">Four metrics · two axes — speed and stability</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="25" width="410" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="245" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Deployment Frequency</text>
    <text x="245" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">How often you ship to production</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="470" y="25" width="410" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="675" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Lead Time for Changes</text>
    <text x="675" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Commit → production elapsed time</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="145" width="410" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="245" y="180" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Change Failure Rate</text>
    <text x="245" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">% of releases causing prod incidents</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="470" y="145" width="410" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="675" y="180" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Time to Restore Service</text>
    <text x="675" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">MTTR · recovery speed after failure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چهار متریک ⁨DORA⁩ چارچوب استاندارد سنجش عملکرد تحویل نرم‌افزارن. روی محور سرعت: ⁨Deployment Frequency⁩ یعنی چند وقت یک‌بار به پروداکشن می‌رسید، و ⁨Lead Time for Changes⁩ فاصله‌ی ⁨commit⁩ تا پروداکشنه.

روی محور پایداری: ⁨Change Failure Rate⁩ درصد انتشارهاییه که حادثه‌ی پروداکشن می‌سازن، و ⁨Time to Restore Service⁩ یا ⁨MTTR⁩ سرعت بازیابی بعد از شکسته. اینا با هم تصویر بلوغ ⁨CI/CD⁩ رو می‌سازن. نه فقط «چند ⁨deploy⁩ در روز». اسلاید بعد مهم‌ترین کشف ⁨DORA⁩ رو می‌گه: سرعت و پایداری تضاد جعلی‌ان.

</div>
-->

---
layout: default
class: sc
section: DORA
---

<div class="sc-kicker">Key Insight</div>

# Speed vs. Stability: The False Trade-Off

<div class="sc-lead">High performers get both — frequent small batches are safer</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="80" y1="210" x2="860" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <line x1="80" y1="210" x2="80" y2="40" stroke="#2a3f5c" stroke-width="2" />
    <text x="470" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Deployment Frequency →</text>
    <text x="30" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px" transform="rotate(-90 30 130)">Stability →</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <path d="M120,180 C260,170 420,140 560,100 C680,70 780,55 820,48" fill="none" stroke="#5eead4" stroke-width="3.5" />
    <circle cx="820" cy="48" r="8" fill="#34d399" />
    <text x="700" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">High performers</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="200" y="120" width="480" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="440" y="154" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Small batches · easier to test, monitor, and roll back</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کشف کلیدی ⁨DORA⁩ اینه که تیم‌های با عملکرد بالا هم‌زمان سرعت و پایداری بالا دارن. مجبور نیستن یکی رو فدای اون یکی کنن. انتشار مکرر توی دسته‌های کوچیک در واقع امن‌تره، چون تغییر کوچیک رو راحت‌تر تست می‌کنید، متریک‌ها رو می‌خونید، و در صورت نیاز سریع ⁨rollback⁩ می‌کنید.

دسته‌های غول‌پیکر هفتگی یا ماهانه برعکسن. دیباگ سخت، شعاع آسیب بزرگ، و ترس از انتشار. پس ⁨CI/CD⁩ خوب فقط «سریع‌تر کشتی» نیست. ریسک رو با کوچیک کردن تغییر مدیریت می‌کنه. اسلاید بعد کل مسیر رو از چشم یه مهندس جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">End-to-End</div>

# End-to-End Walkthrough: A Change's Journey

<div class="sc-lead">One commit · every gate · one promoted artifact</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="110" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="75" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">1 · Commit</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="135" :y1="67" :x2="155" :y2="67" color="#3a4d68" :width="2" />
    <rect x="160" y="40" width="110" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="215" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">2 · PR green</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="275" :y1="67" :x2="295" :y2="67" color="#3a4d68" :width="2" />
    <rect x="300" y="40" width="110" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="355" y="73" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">3 · Merge</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="415" :y1="67" :x2="435" :y2="67" color="#3a4d68" :width="2" />
    <rect x="440" y="40" width="140" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="510" y="73" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">4 · Image push</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="585" :y1="67" :x2="605" :y2="67" color="#3a4d68" :width="2" />
    <rect x="610" y="40" width="130" height="55" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="675" y="73" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="800">5 · Staging</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="745" :y1="67" :x2="765" :y2="67" color="#3a4d68" :width="2" />
    <rect x="770" y="40" width="130" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="835" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">6 · Canary</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="140" width="600" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">7 · Smoke + metrics · DORA telemetry logged</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same artifact abc123 · verified live · lead time &amp; failure signals recorded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داستان رو از چشم یه مهندس جمع کنیم. ⁨commit⁩ می‌زنه، ⁨Pull Request⁩ چک‌ها رو سبز می‌کنه، به ⁨main⁩ ادغام می‌شه، ایمیج با تگ ⁨SHA⁩ ساخته و پوش می‌شه، توی ⁨Staging⁩ تأیید می‌شه، بعد با ⁨Canary⁩ تکه‌ای از پروداکشن رو می‌بینه.

در پایان ⁨smoke⁩ و متریک‌های زنده سلامت رو می‌سنجن و سیگنال‌های ⁨DORA⁩ مثل ⁨Lead Time for Changes⁩ ثبت می‌شن. همه‌ی قطعه‌ها، تریگر دوگانه، ⁨fail-fast⁩، یک‌بار ساختن، ارتقای همون ⁨artifact⁩، و تأیید زنده، یه جریان پیوسته‌ی خودکار می‌سازن، نه مجموعه‌ای از اسکریپت‌های جدا. اسلاید آخر اصول رو توی چند کارت جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary &amp; Core Principles

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Automate commit → production</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Replace manual ritual with guarded stages</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Build once · inject config · promote</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Identical artifact through every environment</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Layered tests · fail-fast first</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Pyramid order protects time and signal</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fdba74">Verify in production</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Smoke tests + metric-driven rollbacks</div>
  </div>
</div>

<div class="mt-2 sc-chip gold sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Optimize for 10–15 minute feedback loops — that is how DORA speed and stability rise together
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی کوتاه. هر گام از ⁨commit⁩ تا ⁨Production⁩ رو خودکار کنید. یک‌بار بسازید، پیکربندی رو موقع اجرا تزریق کنید، و همون ⁨artifact⁩ رو ارتقا بدید. تست رو لایه‌لایه با اولویت ⁨fail-fast⁩ بچین. توی پروداکشن با ⁨smoke tests⁩ و ⁨rollback⁩ مبتنی بر متریک تأیید کنید.

حلقه‌ی فیدبک رو توی باند ده تا پانزده دقیقه نگه دارید تا تیم‌ها هم سریع بفرستن هم پایدار بمونن. همون بینش ⁨DORA⁩. ⁨CI/CD⁩ خوب انتشار رو از آیین دستی پرخطا به مزیت رقابتی مهندسی تبدیل می‌کنه. مرسی که همراه بودید. تجربه‌ی ⁨pipeline⁩تون رو توی نظرات بنویسید.

</div>
-->
