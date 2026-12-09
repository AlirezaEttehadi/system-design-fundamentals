---
theme: default
title: Feature Flags
info: |
  Feature Flags: Decoupling Deployment from Release — System Design
  Fundamentals, Session 143. A Persian-narrated educational video covering
  runtime conditional evaluation, Deploy vs Release, SDK caching architecture,
  targeting rules, deterministic sticky hashing, four flag types, kill
  switches, client vs server vs edge evaluation, resilience and cold-start
  defaults, cross-service consistency, flag debt (2^n states), and lifecycle
  governance. All slide text is English; speaker notes are Persian.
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
  ogTitle: Feature Flags — Decoupling Deployment from Release
  ogDescription: Runtime control, deterministic targeting, resilience, and flag debt
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 143</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.4rem; line-height: 1.12">Feature Flags<br><span style="color:#f4c14a">Decoupling Deployment from Release</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Runtime control, deterministic targeting, resilience, and flag debt
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="30" width="380" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="230" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Single production build</text>
    <rect x="70" y="75" width="140" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="140" y="98" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Old path</text>
    <rect x="250" y="75" width="140" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="320" y="98" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">New path</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="230" :y1="130" :x2="230" :y2="165" color="#a5b4fc" :width="2.2" />
    <rect x="100" y="170" width="260" height="50" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Flag Service · dynamic rules</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="70" y="245" width="320" height="40" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="230" y="270" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Who sees what — without redeploying</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌وسوم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Feature Flags⁩ است: چطور استقرار کد را از نمایش قابلیت به کاربر جدا کنیم، بدون اینکه برای هر تغییر کوچک منتظر یک ⁨redeploy⁩ بمانیم.

مشکل کلاسیک را همه می‌شناسیم: برنچ ویژگی که شش هفته زنده می‌ماند، تداخل ادغام دردناک، و انتشار همه‌یا‌هیچ. روی اسلاید یک بیلد پروداکشن می‌بینید که هم‌زمان مسیر قدیم و جدید را دارد، و یک ⁨Flag Service⁩ پویا تصمیم می‌گیرد کدام مسیر برای کدام کاربر اجرا شود. در حدود دوازده تا پانزده دقیقه‌ی آینده معماری ارزیابی، هش قطعی، انواع پرچم، ⁨Kill Switch⁩، مرز امنیتی کلاینت و سرور، مقاومت در برابر قطعی سرویس پرچم، بدهی پرچم، و حکمرانی چرخه‌ی عمر را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Mechanic
---

<div class="sc-kicker">Core Mechanic</div>

# An Externalized Runtime Condition

<div class="sc-lead">Same conditional branch — evaluation comes from config, not a rebuild.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem 0.9rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Hardcoded</div>
    <pre class="sc-mono mt-2" style="font-size:0.72rem; line-height:1.45; color:#fecaca; margin:0; white-space:pre-wrap">if (user.plan === 'premium') {
  renderNewCheckout()
}</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Change needs rebuild + redeploy</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.75rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.72rem">Feature flag</div>
    <pre class="sc-mono mt-2" style="font-size:0.72rem; line-height:1.45; color:#a7f3d0; margin:0; white-space:pre-wrap">if (flags.isEnabled(
  'new-checkout', userContext
)) {
  renderNewCheckout()
}</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Toggle via runtime configuration</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ساده‌ترین شکل، ⁨Feature Flag⁩ همان شاخه‌ی شرطی است که همیشه در کد می‌نوشتیم—فقط منبع تصمیم عوض شده. به‌جای اینکه شرط داخل بیلد سخت‌کد شود، در زمان اجرا از پیکربندی خارجی خوانده می‌شود.

یعنی بدون ⁨rebuild⁩ و بدون ⁨redeploy⁩ می‌توانید برای گروهی از کاربران مسیر جدید را روشن کنید. این همان مکانیک هسته‌ای است که بقیه‌ی جلسه روی آن سوار می‌شود. اسلاید بعد مهم‌ترین پیامد معماری را جدا می‌کند: تفاوت ⁨Deploy⁩ و ⁨Release⁩.

</div>
-->

---
layout: default
class: sc
section: Deploy vs Release
---

<div class="sc-kicker">Fundamental Shift</div>

# Deploy vs. Release

<div class="sc-lead"><b>Deploy</b> puts bits on servers · <b>Release</b> makes the feature visible to users.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="50" width="200" height="90" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="130" y="88" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Deploy</text>
    <text x="130" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Code in production · flag OFF</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="240" :y1="95" :x2="310" :y2="95" color="#93a6bd" :width="2" dashed />
    <text x="275" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">days / weeks</text>
    <rect x="320" y="50" width="220" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="430" y="88" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Release</text>
    <text x="430" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Flag ON for targeted users</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="550" :y1="95" :x2="620" :y2="95" color="#93a6bd" :width="2" dashed />
    <rect x="630" y="50" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="760" y="88" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Cleanup</text>
    <text x="760" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Remove flag · delete dead path</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="180" width="680" height="55" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="214" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Shipping code ≠ exposing behavior — business decides when users see it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اینجا نقطه‌ی عطف داستان است. ⁨Deploy⁩ کار فنی گذاشتن بیت‌ها روی سرور است؛ ⁨Release⁩ تصمیم کسب‌وکاری است که قابلیت را به کاربر نشان دهد. با پرچم می‌توانید کد را امروز به پروداکشن بفرستید و روزها یا هفته‌ها بعد، وقتی آماده‌اید، پرچم را روشن کنید.

فشار از روی مهندس برداشته می‌شود: دیگر لازم نیست انتشار محصول را با پنجره‌ی استقرار قاطی کنید. بعد از تثبیت رفتار، مرحله‌ی ⁨Cleanup⁩ می‌آید—پرچم و مسیر مرده باید حذف شوند. اسلاید بعد می‌گوید همین جداسازی چطور کار روزانه روی ⁨trunk⁩ را ممکن می‌کند.

</div>
-->

---
layout: default
class: sc
section: Trunk
---

<div class="sc-kicker">Continuous Integration</div>

# Enabling Trunk-Based Work

<div class="sc-lead">Merge unfinished work daily — hide it behind a disabled flag until ready.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="400" height="210" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="230" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">6-week feature branch</text>
    <path d="M80 110 C140 70, 200 160, 260 100 C300 70, 340 140, 380 90" fill="none" stroke="#f87171" stroke-width="3" />
    <text x="230" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Diverges · painful merge conflicts</text>
    <text x="230" y="210" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">All-or-nothing release risk</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="490" y="30" width="400" height="210" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="690" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Trunk + disabled flag</text>
    <line x1="540" y1="120" x2="840" y2="120" stroke="#34d399" stroke-width="3" />
    <circle cx="580" cy="120" r="8" fill="#34d399" />
    <circle cx="660" cy="120" r="8" fill="#34d399" />
    <circle cx="740" cy="120" r="8" fill="#34d399" />
    <circle cx="820" cy="120" r="8" fill="#34d399" />
    <text x="690" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Frequent micro-merges into main</text>
    <text x="690" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Safe in production · flag OFF</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Feature Flag⁩ فقط ابزار انتشار نیست؛ موتور ⁨trunk-based development⁩ هم هست. به‌جای برنچ شش‌هفته‌ای که از ⁨main⁩ دور می‌شود و موقع ادغام جنگ می‌کند، کار ناتمام را هر روز پشت پرچم خاموش به تنه ادغام می‌کنید.

کد در پروداکشن هست، اما کاربر مسیر جدید را نمی‌بیند تا آماده باشید. این همان چیزی است که ⁨Continuous Integration⁩ واقعی را ممکن می‌کند: یکپارچه‌سازی مداوم بدون افشای نیمه‌کاره. حالا باید ببینیم این پرچم‌ها از کجا ارزیابی می‌شوند—معماری سرویس مرکزی تا ⁨SDK⁩.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Evaluation Architecture</div>

# Central Service to SDK

<div class="sc-lead">Rules live centrally · the SDK caches them in memory for sub-ms local checks.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="220" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="150" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Flag Service</text>
    <text x="150" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Dashboard · rules</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="270" :y1="100" :x2="350" :y2="100" color="#a5b4fc" :width="2.2" flow />
    <text x="310" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">Push / Poll</text>
    <rect x="360" y="40" width="220" height="120" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="470" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Application SDK</text>
    <text x="470" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">In-memory rules cache</text>
    <text x="470" y="135" text-anchor="middle" fill="#a5b4fc" style="font-size:11px" font-weight="700">Sub-millisecond eval</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="590" :y1="100" :x2="670" :y2="100" color="#34d399" :width="2.2" flow />
    <rect x="680" y="40" width="200" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="780" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">App code</text>
    <text x="780" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">isEnabled()</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="195" width="600" height="50" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="226" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Thousands of evals/sec — no network hop per check</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معماری سه‌لایه است: داشبورد و ⁨Flag Service⁩ قوانین را نگه می‌دارد؛ با ⁨Push⁩ یا ⁨Poll⁩ آن‌ها را به ⁨SDK⁩ اپلیکیشن می‌رساند؛ ⁨SDK⁩ قوانین را در حافظه کش می‌کند و کد فقط ⁨isEnabled()⁩ می‌زند.

چرا کش حافظه حیاتی است؟ چون اپلیکیشن‌های پرترافیک ممکن است در هر ثانیه هزاران ارزیابی پرچم داشته باشند. اگر هر چک یک درخواست شبکه باشد، تأخیر و بار سرویس پرچم غیرقابل‌تحمل می‌شود. ارزیابی محلی زیر میلی‌ثانیه است. اسلاید بعد می‌گوید این ارزیابی با چه ⁨context⁩ای انجام می‌شود.

</div>
-->

---
layout: default
class: sc
section: Context
---

<div class="sc-kicker">Runtime Evaluation</div>

# User Context Feeds the Rules Engine

<div class="sc-lead">SDK matches rules against request context locally — no per-eval network call.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="280" height="210" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="180" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">userContext</text>
    <text x="180" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">userId</text>
    <text x="180" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">country</text>
    <text x="180" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">plan</text>
    <text x="180" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">device · appVersion</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="330" :y1="140" :x2="420" :y2="140" color="#a5b4fc" :width="2.4" flow />
    <rect x="430" y="70" width="220" height="140" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="540" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">SDK</text>
    <text x="540" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rules engine</text>
    <text x="540" y="180" text-anchor="middle" fill="#a5b4fc" style="font-size:11px">In-memory</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="660" :y1="140" :x2="740" :y2="140" color="#34d399" :width="2.4" flow />
    <rect x="750" y="95" width="140" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="820" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">ON / OFF</text>
    <text x="820" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or variant</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر درخواست یک ⁨context⁩ می‌آورد: ⁨userId⁩، کشور، پلن، دستگاه، نسخه‌ی اپ. ⁨SDK⁩ همین زمینه را روی قوانین کش‌شده اعمال می‌کند و یک بولین یا مقدار واریانت برمی‌گرداند—بدون تماس شبکه برای هر ارزیابی.

این یعنی هدف‌گیری دقیق در زمان اجرا ممکن است: کارمند داخلی، کاربر بتا، کشور خاص، یا پلن پریمیوم. قوانین می‌توانند پیچیده باشند، ولی تصمیم هنوز محلی و سریع می‌ماند. اسلاید بعد ترتیب ارزیابی قوانین را نشان می‌دهد: اولین تطبیق برنده است.

</div>
-->

---
layout: default
class: sc
section: Targeting
---

<div class="sc-kicker">Targeting Rules</div>

# First Match Wins

<div class="sc-lead">Ordered waterfall · first matching rule decides · else the default.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="120" y="20" width="680" height="40" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="460" y="46" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">1 · Internal employees → ON</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="72" width="680" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="98" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">2 · Beta opt-in → ON</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="124" width="680" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">3 · Country = US → ON</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="176" width="680" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="202" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">4 · Plan = Premium → ON</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="228" width="680" height="40" rx="10" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" />
    <text x="460" y="254" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Fallback → OFF</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قوانین مثل آبشار مرتب‌اند: از بالا به پایین چک می‌شوند و اولین تطبیق برنده‌ی مطلق است. مثلاً کارمند داخلی حتی اگر کشورش آمریکا نباشد، همان قانون اول او را روشن می‌کند و بقیه نادیده گرفته می‌شوند.

لیست قوانین باید کوتاه و خوانا بماند؛ زنجیره‌ی طولانی اولویت را مبهم و خطاپذیر می‌کند. همین هدف‌گیری مرحله‌ای است که تست در پروداکشن را ممکن می‌کند—اول تیم داخلی، بعد بتا، بعد بازار محدود. وقتی نوبت به درصد ترافیک می‌رسد، تصادفی بودن ساده کافی نیست؛ اسلاید بعد مشکل چشمک‌زدن را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Rollout
---

<div class="sc-kicker">Percentage Rollouts</div>

# Sticky Experiences — No Flashing

<div class="sc-lead">Naive random can flip the UI every reload · sticky hashing keeps the same cohort.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.8rem 0.95rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Bad · Math.random()</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fecaca">Visit 1 → sees v2</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Visit 2 → sees v1</div>
    <div class="sc-card-sub mt-3" style="font-size:0.78rem">Flickering UX · broken experiments</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.8rem 0.95rem">
    <div class="sc-chip good" style="font-size:0.72rem">Good · Deterministic Hashing</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#a7f3d0">Visit 1 → bucket 12 → v2</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">Visit 2 → bucket 12 → v2</div>
    <div class="sc-card-sub mt-3" style="font-size:0.78rem">Same user · same experience</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اگر برای رول‌اوت پنج‌درصدی هر بار ⁨Math.random()⁩ بزنید، کاربر ممکن است در یک رفرش نسخه‌ی جدید ببیند و در رفرش بعد نسخه‌ی قدیم. این چشمک‌زدن هم تجربه‌ی کاربری را خراب می‌کند هم آزمایش‌ها را بی‌اعتبار.

راه‌حل ⁨Deterministic Hashing⁩ است: تصمیم برای همان کاربر پایدار می‌ماند تا درصد را عمداً عوض کنید. اسلاید بعد فرمول هش و گسترش تدریجی باکت‌ها را دقیق نشان می‌دهد—و چرا شناسه‌ی پایدار مهم است.

</div>
-->

---
layout: default
class: sc
section: Hashing
---

<div class="sc-kicker">Sticky Hashing</div>

# Deterministic Sticky Mechanics

<div class="sc-lead"><span class="sc-mono" style="font-size:1.05rem; color:#c7d2fe">hash(flagName + userId) % 100 &lt; target%</span></div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Buckets 0–99 · sticky by user</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="60" y="50" width="80" height="70" rx="8" fill="rgba(52,211,153,0.35)" stroke="#34d399" />
    <rect x="145" y="50" width="715" height="70" rx="8" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="100" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">0–4</text>
    <text x="500" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:13px">5% rollout · user stays in cohort</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="60" y="145" width="240" height="70" rx="8" fill="rgba(52,211,153,0.35)" stroke="#34d399" />
    <rect x="305" y="145" width="555" height="70" rx="8" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="180" y="187" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">0–19</text>
    <text x="580" y="187" text-anchor="middle" fill="#93a6bd" style="font-size:13px">20% rollout · prior 5% still included</text>
  </g>
</svg>

<div v-click class="sc-chip gold mt-1 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.78rem">
  Stable IDs: userId / deviceId · Avoid: sessionId / IP (unstable across visits)
</div>

<!--
<div dir="rtl" lang="fa">

فرمول این است: ⁨hash(flagName + userId) % 100⁩ را با درصد هدف مقایسه می‌کنید. اگر زیر آستانه باشد کاربر داخل کوهورت است. وقتی از پنج درصد به بیست درصد می‌روید، باکت‌های صفر تا چهار همچنان داخل‌اند—کاربر قبلی بیرون پرتاب نمی‌شود.

شناسه باید پایدار باشد: ⁨userId⁩ یا ⁨deviceId⁩. ⁨sessionId⁩ و ⁨IP⁩ بین بازدیدها عوض می‌شوند و چسبندگی را می‌شکنند. نکته‌ی حیاتی بعدی: چرا ⁨flagName⁩ حتماً داخل هش باشد؟ اسلاید بعد خطر حذف آن را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Flag Name
---

<div class="sc-kicker">Hash Design</div>

# Why Include the Flag Name?

<div class="sc-lead">Without it, the same users become the guinea pig for every experiment.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="420" height="210" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="240" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">hash(userId) only</text>
    <text x="240" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">User A → always bucket 3</text>
    <text x="240" y="145" text-anchor="middle" fill="#fecaca" style="font-size:12px">Flag X · Flag Y · Flag Z</text>
    <text x="240" y="180" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Same 5% suffers every risk</text>
    <text x="240" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Biased · unfair · correlated pain</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="30" width="410" height="210" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="685" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">hash(flagName + userId)</text>
    <text x="685" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">User A → bucket 3 / 71 / 44</text>
    <text x="685" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Independent per feature</text>
    <text x="685" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Risk spread across cohorts</text>
    <text x="685" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fair · uncorrelated experiments</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر فقط ⁨userId⁩ را هش کنید، کاربر الف همیشه در باکت سه می‌افتد. یعنی همان پنج درصد بدشانس برای هر آزمایش پرریسک شرکت، خوکچه‌ی هندی می‌شوند. نتایج آزمایش‌ها هم هم‌بسته و سوگیرانه می‌شود.

با ترکیب ⁨flagName + userId⁩، همان کاربر برای هر پرچم باکت مستقلی می‌گیرد. ریسک پخش می‌شود و آزمایش‌ها از هم استقلال دارند. این جزئیات کوچک، کیفیت کل سیستم رول‌اوت را عوض می‌کند. حالا طبقه‌بندی خود پرچم‌ها: چهار نوع با عمر و هدف متفاوت.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">Flag Taxonomy</div>

# Four Types of Feature Flags

<div class="sc-lead">Type dictates ownership, lifetime, and when cleanup is mandatory.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:18%">Type</th>
      <th style="width:28%">Purpose</th>
      <th style="width:32%">Example</th>
      <th style="width:22%">Lifetime</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#a7f3d0">Release</td>
      <td>Ship dark · expose later</td>
      <td>new-checkout</td>
      <td style="color:#fde68a">Temporary</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#c7d2fe">Experiment</td>
      <td>A/B · measure variants</td>
      <td>home-layout-v3</td>
      <td style="color:#fde68a">Experiment window</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fde68a">Operational</td>
      <td>Runtime knobs · mitigation</td>
      <td>recs-kill-switch</td>
      <td style="color:#fdba74">Can be long-lived</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#bae6fd">Permission</td>
      <td>Entitlements · roles</td>
      <td>admin-analytics</td>
      <td style="color:#93a6bd">Often permanent</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

چهار خانواده را از هم جدا کنید. ⁨Release flags⁩ موقتی‌اند: کد را تاریک می‌فرستید و بعد آشکار می‌کنید، سپس باید پاک شوند. ⁨Experiment flags⁩ عمر آزمایش را دارند و بعد از نتیجه‌گیری حذف می‌شوند.

⁨Operational flags⁩ می‌توانند طولانی‌عمر باشند—دکمه‌های عملیاتی و کاهش خسارت. ⁨Permission flags⁩ اغلب دائمی‌اند و entitlement را کنترل می‌کنند. دانستن نوع، مالک و مهلت پاکسازی را مشخص می‌کند. قوی‌ترین عضو عملیاتی، ⁨Kill Switch⁩ است—اسلاید بعد صحنه‌ی حادثه را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Kill Switch
---

<div class="sc-kicker">Incident Mitigation</div>

# Kill Switches Under Fire

<div class="sc-lead">Pre-instrumented operational flags cut damage without a redeploy mid-outage.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="200" height="100" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="130" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Sale traffic spike</text>
    <text x="130" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Recs engine timeouts</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="240" :y1="85" :x2="300" :y2="85" color="#f87171" :width="2" flow />
    <rect x="310" y="35" width="200" height="100" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="410" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Latency spikes</text>
    <text x="410" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Product page degrades</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="520" :y1="85" :x2="580" :y2="85" color="#f4c14a" :width="2" flow />
    <rect x="590" y="35" width="300" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="740" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">On-call toggles kill switch</text>
    <text x="740" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Instant · no redeploy</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="180" y="175" width="560" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="208" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Expensive widget → static list · page stays up</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تصور کنید فروش بزرگ است، موتور پیشنهاد زمان‌بر می‌شود، تأخیر صفحه بالا می‌رود. اگر از قبل ⁨Kill Switch⁩ ابزار شده باشد، آن‌کال فقط پرچم را می‌زند و ویجت گران با لیست استاتیک عوض می‌شود—بدون استقرار وسط حادثه.

اگر بخواهید وسط اوتج پرچم اضافه کنید، باید کد بنویسید و ⁨deploy⁩ کنید؛ همان کاری که دقیقاً وقتش را ندارید. قدرت ⁨Kill Switch⁩ در پیش‌ابزار شدن است، نه در نبوغ لحظه‌ای. حالا مرز ارزیابی: سرور در برابر کلاینت.

</div>
-->

---
layout: default
class: sc
section: Client vs Server
---

<div class="sc-kicker">Evaluation Boundary</div>

# Server-Side vs. Client-Side Flags

<div class="sc-lead">Where the decision runs changes security, latency, and what you can safely expose.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="400" height="195" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Server-side</text>
    <text x="240" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Private rules · trusted backend</text>
    <text x="240" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Returns user-specific results</text>
    <text x="240" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Safe for sensitive targeting</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="35" width="400" height="195" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="680" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Client-side</text>
    <text x="680" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Browser / mobile UI toggles</text>
    <text x="680" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">User-controlled environment</text>
    <text x="680" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Great for UX · not for secrets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ارزیابی سمت سرور یعنی قوانین خصوصی می‌مانند و بک‌اند فقط نتیجه‌ی مخصوص کاربر را برمی‌گرداند. ارزیابی سمت کلاینت برای تغییر ظاهر رابط سریع و راحت است، اما محیط تحت کنترل کاربر است—مرورگر یا موبایل قابل دستکاری‌اند.

این دو مرز محدودیت و بردار حمله‌ی متفاوت دارند. اسلاید بعد مشخصاً نشت اطلاعات را نشان می‌دهد: اگر کل موتور قوانین را به مرورگر بفرستید چه لو می‌رود. بعد از آن قاعده‌ی طلایی مجوز را می‌گوییم.

</div>
-->

---
layout: default
class: sc
section: Leaks
---

<div class="sc-kicker">Client Security</div>

# Information Leaks in the Browser

<div class="sc-lead">Full rule sets in DevTools reveal unreleased features and beta cohorts.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="800" height="130" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="460" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Network payload · full rules downloaded</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Upcoming launch names · beta user lists · country gates</text>
    <text x="460" y="140" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Anyone with DevTools can read the plan</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="190" width="640" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="223" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Evaluate on backend · send only this user’s flag results</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرستادن موتور کامل قوانین به مرورگر خطرناک است. با ⁨DevTools⁩ می‌توان نام قابلیت‌های محرمانه‌ی آینده، لیست کاربران بتا، و دروازه‌های جغرافیایی را دید. رقبا و کنجکاوان نقشه‌ی محصولتان را می‌خوانند.

الگوی امن‌تر: بک‌اند قوانین را ارزیابی کند و فقط نتایج مخصوص همان کاربر را به کلاینت بفرستد. کلاینت دیگر نمی‌داند «چرا» روشن شده—فقط می‌داند برای او چیست. اسلاید بعد حتی از این سخت‌گیرانه‌تر است: پرچم کلاینت هرگز جای مجوز سرور را نمی‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Auth
---

<div class="sc-kicker">Authorization Rule</div>

# Never Trust Client-Side Flags Alone

<div class="sc-lead">UI flags shape experience · payments, admin, and premium must be enforced on the server.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="180" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="240" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Tampered client</text>
    <text x="240" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Bypasses UI flag check</text>
    <text x="240" y="165" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Shows “premium” controls</text>
    <text x="240" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Looks unlocked locally</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="180" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Backend API</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Strict permission check</text>
    <text x="680" y="165" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Rejects unauthorized action</text>
    <text x="680" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">UI state is irrelevant</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قاعده‌ی حیاتی امنیتی: پرچم سمت کلاینت فقط برای تجربه‌ی کاربری است. پرداخت، اکشن ادمین، و قابلیت پریمیوم باید روی سرور اعتبارسنجی شوند—صرف‌نظر از اینکه رابط چه نشان می‌دهد.

مهاجم می‌تواند کد کلاینت را دستکاری کند و چک پرچم را دور بزند. اگر ⁨API⁩ همان چک را تکرار نکند، دروازه باز است. پس ⁨Client-side Evaluation⁩ را با ⁨authorization⁩ قاطی نکنید. دو حوزه‌ی مفید دیگر هم داریم: ⁨Edge⁩ و کنترل از راه دور اپ موبایل.

</div>
-->

---
layout: default
class: sc
section: Edge Mobile
---

<div class="sc-kicker">Edge &amp; Mobile</div>

# Edge Flags and Mobile Remote Control

<div class="sc-lead">Low-latency regional decisions at the edge · mobile toggles without App Store delays.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="185" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">CDN / Edge</text>
    <text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Regional rules before origin</text>
    <text x="240" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Lower latency · geo targeting</text>
    <text x="240" y="195" text-anchor="middle" fill="#5eead4" style="font-size:12px" font-weight="700">Still not a substitute for auth</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="185" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="680" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Mobile app</text>
    <text x="680" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Broken feature? Toggle OFF</text>
    <text x="680" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No App Store re-review wait</text>
    <text x="680" y="195" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Remote mitigation in hours, not days</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پرچم روی ⁨Edge⁩ برای قوانین منطقه‌ای با تأخیر کم عالی است—قبل از رسیدن به بک‌اند اصلی تصمیم گرفته می‌شود. باز هم جایگزین احراز هویت نیست، ولی برای هدف‌گیری جغرافیایی و مسیریابی سبک ارزشمند است.

در موبایل ارزش استراتژیک‌تر است: اگر قابلیتی بشکند، بدون انتظار چندروزه‌ی بازبینی ⁨App Store⁩ می‌توانید از راه دور خاموشش کنید. همان‌جا که استقرار کلاسیک گیر می‌کند، پرچم نجات می‌دهد. حالا سؤال مقاومت: اگر خود سرویس پرچم از کار بیفتد چه؟

</div>
-->

---
layout: default
class: sc
section: Resilience
---

<div class="sc-kicker">Resilience</div>

# When the Flag Service Fails

<div class="sc-lead">Running instances keep cached rules · cold starts fall back to hardcoded defaults.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="190" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">1 · Running instance</text>
    <text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">In-memory cache still valid</text>
    <text x="240" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Keeps serving last-known rules</text>
    <text x="240" y="195" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">Users barely notice the outage</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="190" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">2 · Cold start</text>
    <text x="680" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No cache yet · service down</text>
    <text x="680" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Use hardcoded code defaults</text>
    <text x="680" y="195" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">Defaults must be chosen wisely</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قطع شدن ⁨Flag Service⁩ نباید کل محصول را بخواباند. اینستنس در حال اجرا معمولاً آخرین قوانین را در حافظه دارد و همان را ادامه می‌دهد. مشکل واقعی ⁨cold start⁩ است: سرور تازه بالا آمده، کش خالی است، و سرویس پرچم هم در دسترس نیست.

اینجاست که پیش‌فرض‌های سخت‌کد در کد اپلیکیشن وارد می‌شوند. انتخاب آن پیش‌فرض‌ها تصادفی نیست—اشتباه‌شان می‌تواند فاجعه بسازد. اسلاید بعد دو کارت تصمیم حیاتی را روبه‌روی هم می‌گذارد: ویژگی ناتمام در برابر ⁨Kill Switch⁩.

</div>
-->

---
layout: default
class: sc
section: Defaults
---

<div class="sc-kicker">Hardcoded Defaults</div>

# Choosing Safe Code Defaults

<div class="sc-lead">Unreleased features default OFF · kill switches default to normal operation ON.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">New / unfinished feature</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem; color:#a7f3d0">Default OFF</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Cold start hides unfinished work</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#a7f3d0">Safe · users keep the old path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem; border-color:rgba(244,193,74,0.45); background:rgba(244,193,74,0.08)">
    <div class="sc-chip gold" style="font-size:0.72rem">Kill switch · vital path</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem; color:#fde68a">Default ON / normal</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Outage must not disable the feature</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#fecaca">Default OFF = catastrophic cascade</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

منطق پیش‌فرض روشن است. برای ویژگی ناتمام، پیش‌فرض ⁨OFF⁩ امن است: اگر سرویس پرچم نباشد، کاربر مسیر قدیم را می‌بیند. برای ⁨Kill Switch⁩ روی قابلیت حیاتی، پیش‌فرض باید ⁨ON⁩ یا حالت عادی باشد—یعنی قابلیت روشن بماند.

اگر پیش‌فرض ⁨Kill Switch⁩ را ⁨OFF⁩ بگذارید و سرور هنگام قطعی سرویس پرچم ری‌استارت شود، خودِ سوئیچ نجات همه‌ی کاربران را به حالت اضطراری می‌برد و فاجعه می‌سازد. پیش‌فرض، بخشی از طراحی مقاومت است. حالا یک چالش توزیع‌شده: وقتی چند سرویس هم‌زمان پرچم را ارزیابی می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Distributed Systems</div>

# Cross-Service Consistency Risks

<div class="sc-lead">Async cache updates can make two services disagree about the same user’s flag.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="260" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="170" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Frontend</text>
    <text x="170" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">new-checkout = ON</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="310" :y1="110" :x2="400" :y2="110" color="#f87171" :width="2.2" flow />
    <text x="355" y="90" text-anchor="middle" fill="#fecaca" style="font-size:11px">payload v2</text>
    <rect x="410" y="50" width="280" height="120" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="550" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Order Service</text>
    <text x="550" y="130" text-anchor="middle" fill="#fecaca" style="font-size:13px">new-checkout = OFF</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="720" y="70" width="160" height="80" rx="12" fill="rgba(248,113,113,0.15)" stroke="#f87171" />
    <text x="800" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Order fails</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="205" width="600" height="45" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="233" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Race: caches refreshed at different times</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در میکروسرویس‌ها کش قوانین هم‌زمان به‌روز نمی‌شود. فرانت ممکن است ⁨new-checkout=ON⁩ ببیند و پیلود نسخه‌ی دو بفرستد، در حالی که سرویس سفارش هنوز ⁨OFF⁩ است و فیلدهای جدید را نمی‌شناسد—سفارش شکست می‌خورد.

این یک رقابت کلاسیک توزیع‌شده است، نه باگ منطق کسب‌وکار. کاربر یک نفر است، ولی دو سرویس دو حقیقت می‌بینند. اسلاید بعد دو الگوی معماری برای هماهنگی را نشان می‌دهد: یک‌بار ارزیابی کن و پاس بده، یا سازگاری عقب‌رو در ⁨API⁩.

</div>
-->

---
layout: default
class: sc
section: Coordination
---

<div class="sc-kicker">Multi-Service Patterns</div>

# Solutions for Coordination

<div class="sc-lead">Evaluate once and propagate · or keep payloads backward-compatible across both worlds.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="400" height="185" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">1 · Evaluate once</text>
    <text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Gateway decides the flag</text>
    <text x="240" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Pass decision in headers / token</text>
    <text x="240" y="195" text-anchor="middle" fill="#a5b4fc" style="font-size:12px" font-weight="700">One truth for the whole request</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="40" width="400" height="185" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="680" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">2 · Compatible payloads</text>
    <text x="680" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Old and new fields coexist</text>
    <text x="680" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Either evaluation still works</text>
    <text x="680" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Tolerates temporary disagreement</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی اول: در دروازه یا نقطه‌ی ورود یک‌بار ارزیابی کنید و تصمیم را در هدر یا توکن به پایین‌دست بفرستید—همه‌ی سرویس‌ها همان حقیقت را می‌بینند. الگوی دوم: پیلود ⁨API⁩ را عقب‌سازگار نگه دارید تا حتی اگر ارزیابی‌ها موقتاً فرق کنند، هیچ سرویسی نشکند.

اغلب هر دو را با هم لازم دارید: انتشار تدریجی پرچم به‌علاوه‌ی قراردادهای سازگار. بدون این‌ها، پرچم از ابزار سرعت به منبع خطای متناوب تبدیل می‌شود. خطر بعدی حتی وقتی همه‌چیز هماهنگ است رخ می‌دهد: انفجار فضای حالت و ⁨Flag Debt⁩.

</div>
-->

---
layout: default
class: sc
section: Debt
---

<div class="sc-kicker">Technical Debt</div>

# The Compounding Trap of Flag Debt

<div class="sc-lead">Ten independent flags → <span class="sc-mono" style="color:#fecaca">2<sup>10</sup> = 1,024</span> states · dormant paths rot.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="50" y="40" width="240" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 flag</text>
    <text x="170" y="105" text-anchor="middle" fill="#7dd3fc" style="font-size:18px" font-weight="800">2 states</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="340" y="40" width="240" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">5 flags</text>
    <text x="460" y="105" text-anchor="middle" fill="#f4c14a" style="font-size:18px" font-weight="800">32 states</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="630" y="40" width="240" height="90" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="750" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">10 flags</text>
    <text x="750" y="105" text-anchor="middle" fill="#f87171" style="font-size:18px" font-weight="800">1,024 states</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="170" width="680" height="55" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="203" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Legacy OFF path untouched for months ≠ safe emergency toggle</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر پرچم مستقل فضای حالت را دو برابر می‌کند: یک پرچم دو حالت، پنج پرچم سی‌ودو، ده پرچم هزار و بیست‌وچهار—دقیقاً ⁨2^10⁩. تست و استدلال درباره‌ی همه‌ی ترکیب‌ها عملاً غیرممکن می‌شود.

خطر پنهان‌تر: مسیر کدی که ماه‌ها خاموش مانده می‌پوسد. وابستگی‌ها عوض شده‌اند، فرضیات کهنه شده‌اند. توهم خطرناک این است که در اضطرار می‌توانید دوباره ⁨OFF⁩ کنید و همه‌چیز مثل قبل کار می‌کند—اغلب نمی‌کند. پس حکمرانی چرخه‌ی عمر اجباری است؛ اسلاید بعد چک‌لیست عملی است.

</div>
-->

---
layout: default
class: sc
section: Governance
---

<div class="sc-kicker">Lifecycle Governance</div>

# Best Practices for Flag Hygiene

<div class="sc-lead">Changing a production flag is as impactful as deploying code — treat it that way.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">1 · Owner</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Named human accountable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">2 · Expiry</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Date + cleanup ticket</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">3 · Never reuse names</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Old semantics linger</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">4 · Audit Log</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Who changed what when</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">5 · RBAC limits</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Prod toggles restricted</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">6 · Delete dead code</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Flag gone → path gone</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

شش عادت عملی: برای هر پرچم مالک تعیین کنید؛ تاریخ انقضا و تیکت پاکسازی اجباری باشد؛ هرگز نام پرچم قدیمی را دوباره استفاده نکنید چون معنا و کش‌های کهنه می‌مانند؛ ⁨Audit Log⁩ داشته باشید؛ دسترسی تغییر پروداکشن را با ⁨RBAC⁩ محدود کنید؛ و وقتی پرچم رفت، مسیر کد مرده را هم حذف کنید.

تغییر پرچم در پروداکشن به‌اندازه‌ی استقرار کد اثر دارد—باید با همان جدیت رفتار شود. بدون این انضباط، سیستم پرچم از اهرم سرعت به انبار بدهی تبدیل می‌شود. اسلاید آخر کل نقشه را در پنج اصل جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Mastering Feature Flags

<div class="sc-lead">Velocity with control — without debt, leaks, or brittle distributed surprises.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">1 · Deploy ≠ Release</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Ship code dark · expose when ready</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">2 · In-memory SDK</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Cache rules · sub-ms local evaluation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">3 · Sticky hashing</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">flagName + userId · fair cohorts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">4 · Pre-built kill switches</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Mitigate instantly · defaults matter</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.7rem 0.9rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">5 · Lifecycle hygiene is mandatory</div>
  <div class="sc-card-sub mt-1" style="font-size:0.8rem">Owners, expiry, audit, RBAC, never reuse names, delete dead paths — or 2^n debt wins</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨Deploy⁩ را از ⁨Release⁩ جدا کنید؛ قوانین را در ⁨SDK⁩ حافظه ارزیابی کنید؛ با ⁨Deterministic Hashing⁩ و ترکیب ⁨flagName + userId⁩ کوهورت چسبنده و عادلانه بسازید؛ ⁨Kill Switch⁩ را از قبل ابزار کنید و پیش‌فرض سرد را درست انتخاب کنید؛ و حکمرانی چرخه‌ی عمر را جدی بگیرید تا ⁨Flag Debt⁩ و ⁨2^n⁩ حالت‌ها شما را نبلعند.

پرچم ابزار سرعت و ایمنی است—به‌شرطی که مرز سرور و کلاینت، هماهنگی بین سرویس‌ها، و پاکسازی را فراموش نکنید. ممنون که همراه بودید؛ بگویید در تیمتان دردناک‌ترین بخش پرچم‌ها هدف‌گیری است، بدهی انباشته، یا هماهنگی میکروسرویس‌ها.

</div>
-->
