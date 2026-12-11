---
theme: default
title: Rolling Deployments
info: |
  Rolling Deployments: Safe, Gradual Updates — System Design Fundamentals,
  Session 140. A Persian-narrated educational video covering batch size vs
  capacity, peak-load planning, Kubernetes maxUnavailable and maxSurge,
  readiness vs liveness, graceful shutdown, mixed-version compatibility,
  static assets, API/message compatibility, expand-and-contract schema
  migration, gradual rollback, zone-by-zone rollout, and when rolling fits
  versus blue-green or canary. Running example: ten-server fleet moving
  from v1 to v2. All slide text is English; speaker notes are Persian.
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
  ogTitle: Rolling Deployments — Safe, Gradual Updates
  ogDescription: Batch size, capacity, health checks, and compatibility
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 140</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Rolling Deployments<br><span style="color:#f4c14a">Safe, Gradual Updates</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Batch size, capacity, health checks, and compatibility
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Ten-server fleet · v1 → v2</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" stroke-width="1.5" />
    <text x="38" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="64" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" stroke-width="1.5" />
    <text x="82" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="108" y="50" width="36" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.5" />
    <text x="126" y="73" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="152" y="50" width="36" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.5" />
    <text x="170" y="73" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="196" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="214" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="240" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="258" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="284" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="302" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="328" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="346" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="372" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="390" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="416" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="434" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="50" y="120" width="140" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="149" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Traffic</text>
    <ScArrow :x1="200" :y1="144" :x2="270" :y2="144" color="#f4c14a" :width="2.2" flow />
    <rect x="280" y="120" width="130" height="48" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="345" y="149" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Users</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="70" y="200" width="320" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="233" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Stay online · avoid a second full env</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و چهلم ⁨System Design Fundamentals⁩. موضوع امروز ⁨Rolling Deployments⁩ه: چطور نسخه‌ی جدید رو دسته به دسته روی ناوگان سرورها بیاریم، بدون اینکه برای هر انتشار یه محیط کامل دوم بسازیم، و در عین حال سرویس رو تا حد ممکن آنلاین نگه داریم.

روی اسلاید یه ناوگان ده‌سروره می‌بینید. چند تا ⁨v2⁩ شدن، دو تا در حال ارتقا هستن، و بقیه هنوز ⁨v1⁩ ترافیک می‌دن. دو هدف هم‌زمان داریم. در دسترس موندن سرویس، و پرهیز از هزینه‌ی یه پروداکشن تکراری. چالش اصلی اینه که توی پنجره‌ی ارتقا ⁨v1⁩ و ⁨v2⁩ موقتاً هم‌زیست‌ان. توی این دوازده تا پانزده دقیقه‌ی بعدی اندازه‌ی دسته، ظرفیت در اوج بار، کنترل‌های ⁨Kubernetes⁩، ⁨readiness⁩، خاموشی آرام، سازگاری، و ⁨rollback⁩ تدریجی رو مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Rolling Deployment?

<div class="sc-lead">Replace old instances in batches — remaining healthy capacity keeps serving.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Fleet of 10 · updating 2 at a time</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="45" width="40" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <text x="60" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="90" y="45" width="40" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <text x="110" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="140" y="45" width="40" height="40" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="160" y="70" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="190" y="45" width="40" height="40" rx="8" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <text x="210" y="70" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="240" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="260" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="290" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="310" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="340" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="360" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="390" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="410" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="440" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="460" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="490" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="510" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="80" y="115" width="760" height="52" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="147" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Batch offline / upgrading · rest of the fleet still handles user requests</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="190" width="640" height="48" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="220" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">v1 and v2 coexist temporarily — not a second full production stack</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Rolling deployment⁩ یعنی نمونه‌های قدیم رو تدریجی و دسته‌ای با نمونه‌های جدید عوض کنیم، در حالی که بقیه‌ی نمونه‌های سالم همچنان درخواست کاربرها رو سرویس می‌دن. روی دیاگرام دو سرور در حال ارتقا هستن. چند تا قبلاً ⁨v2⁩ شدن و بقیه هنوز ⁨v1⁩ هستن.

نسخه‌ها موقتاً هم‌زیست‌ان. این فرق کلیدی با ساختن یه محیط کامل دوم مثل ⁨Blue-Green⁩ه. پلتفرم‌های ارکستراسیون مثل ⁨Kubernetes⁩ این الگو رو به‌صورت پیش‌فرض برای ⁨Deployment⁩ پشتیبانی می‌کنن، چون دقیقاً برای ناوگان چندنمونه‌ای طراحی شدن. قدم بعد: چرخه‌ی عمر یه نمونه رو جدا می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Per Instance</div>

# One Instance’s Rollout Lifecycle

<div class="sc-lead">Drain traffic · replace the process · warm up · prove readiness · rejoin the pool.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="10" y="40" width="140" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="80" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">1 · Stop new</text>
    <text x="80" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">routing</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="155" :y1="75" :x2="175" :y2="75" color="#3a4d68" :width="2" />
    <rect x="180" y="40" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="250" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · Drain</text>
    <text x="250" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">in-flight work</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="325" :y1="75" :x2="345" :y2="75" color="#3a4d68" :width="2" />
    <rect x="350" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="425" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · Stop v1</text>
    <text x="425" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">start v2 / surge</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="505" :y1="75" :x2="525" :y2="75" color="#3a4d68" :width="2" />
    <rect x="530" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="610" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">4 · Initialize</text>
    <text x="610" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">config · deps · cache</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="695" :y1="75" :x2="715" :y2="75" color="#3a4d68" :width="2" />
    <rect x="720" y="40" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="810" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">5 · Ready</text>
    <text x="810" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">then return to service</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="150" width="680" height="85" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">With surge: start v2 first, then stop v1 — capacity need not dip as hard</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Finish one instance (or batch) before the next wave advances</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای یه نمونه، ترتیب منطقی اینه. اول مسیریابی درخواست جدید رو قطع کنید. کار در حال پرواز رو خالی کنید. ⁨v1⁩ رو متوقف و ⁨v2⁩ رو شروع کنید. یا اگه ⁨surge⁩ دارید، اول ⁨v2⁩ رو بالا بیارید. بعد پیکربندی، اتصال به وابستگی‌ها و گرم کردن ⁨cache⁩. بعد ⁨readiness⁩. و فقط بعد از تأیید، بازگشت به سرویس.

این چرخه برای هر نمونه، یا هر دسته، تکرار می‌شه. هدف این نیست که «فرایند بالا اومده باشه». هدف اینه که نمونه‌ی جدید واقعاً آماده‌ی سرویس باشه قبل از اینکه دسته‌ی بعدی از ظرفیت خارج بشه. حالا به اندازه‌ی دسته می‌رسیم. جایی که سرعت و ظرفیت با هم معامله می‌شن.

</div>
-->

---
layout: default
class: sc
section: Batch Size
---

<div class="sc-kicker">Trade-Off</div>

# Batch Size: Speed vs. Capacity

<div class="sc-lead">Illustrative estimates — assume ~3 minutes per batch on a 10-server fleet.</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th>Batch size</th>
      <th>Approx. rollout time</th>
      <th>Capacity offline / batch</th>
      <th>Trade-off</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td style="color:#bae6fd">1 server</td>
      <td>~30 minutes</td>
      <td style="color:#fde68a">10%</td>
      <td>Slow · small blast radius</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#99f6e4">2 servers</td>
      <td>~15 minutes</td>
      <td style="color:#fde68a">20%</td>
      <td>Balanced for many fleets</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td style="color:#fecaca">5 servers</td>
      <td>~6 minutes</td>
      <td style="color:#fb7185">50%</td>
      <td>Fast · large capacity hit</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Larger batches finish sooner — and expose more users if v2 is faulty
</div>

<!--
<div dir="rtl" lang="fa">

فرض آموزشی درس اینه که هر دسته حدود سه دقیقه طول می‌کشه. با یه سرور توی هر دسته، ده دسته یعنی حدود سی دقیقه و هر بار فقط ده درصد ظرفیت خارجه. با دو سرور، حدود پانزده دقیقه و بیست درصد خارج. با پنج سرور، حدود شش دقیقه ولی پنجاه درصد ظرفیت از دست می‌ره.

این عددها تخمین آموزشی‌ان، تضمین واقعی هر خوشه نیستن. دسته‌ی بزرگ‌تر زمان رو کم می‌کنه، ولی هم ظرفیت زنده‌ی بیشتری برمی‌داره و هم اگه ⁨v2⁩ خراب باشه شعاع آسیب اولیه‌ی بزرگ‌تری می‌سازه. انتخاب دسته همیشه معامله‌ی سرعت در برابر ظرفیت و ریسکه. حالا ببینیم چرا برنامه‌ریزی ظرفیت توی اوج بار حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Capacity
---

<div class="sc-kicker">Peak Load</div>

# Capacity Planning at Peak Load

<div class="sc-lead">Ten × 1,000 req/s = 10,000 · peak 9,000 · two offline → only 8,000 left.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="280" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="170" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Fleet capacity</text>
    <text x="170" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">10 × 1,000 = 10,000</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="330" y="25" width="260" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Peak demand</text>
    <text x="460" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">9,000 req/s</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="610" y="25" width="280" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="750" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">With 2 offline</text>
    <text x="750" y="95" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">8,000 &lt; 9,000</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="80" y="150" width="360" height="85" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="260" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Remedy A · Start new first</text>
    <text x="260" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Surge replacements before removing old</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="150" width="360" height="85" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="660" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Remedy B · Spare capacity</text>
    <text x="660" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reserve headroom for the offline batch</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال درس رو دقیق ببینید. ده سرور، هر کدوم هزار درخواست در ثانیه، ظرفیت کل ده هزار. اوج بار نه هزاره. در ظاهر حاشیه هست. ولی اگه دو سرور هم‌زمان از چرخش خارج بشن، فقط هشت هزار ظرفیت می‌مونه. کمتر از اوج. ارتقایی که توی ساعت‌های کم‌ترافیک موفقِ، ممکنه توی اوج شکست بخوره.

دو علاج اصلی هست. یا قبل از برداشتن نمونه‌ی قدیم، نمونه‌ی جدید رو موقتاً بالا بیارید. یا از قبل ظرفیت رزرو نگه دارید تا خروج دسته، سرویس رو زیر بار نشکنه. همین منطق پشت ⁨maxUnavailable⁩ و ⁨maxSurge⁩ه که اسلاید بعد تعریف می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Kubernetes
---

<div class="sc-kicker">Kubernetes · Controls</div>

# `maxUnavailable` and `maxSurge`

<div class="sc-lead">Two knobs: how many may leave rotation, and how many extra may start.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="25" width="400" height="195" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="240" y="65" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">maxUnavailable</text>
    <text x="240" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Max number or proportion of</text>
    <text x="240" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">desired instances that may be</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">unavailable during the rollout</text>
    <text x="240" y="190" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Pace vs serving capacity</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="25" width="400" height="195" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="680" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:18px" font-weight="800">maxSurge</text>
    <text x="680" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Max number or proportion of</text>
    <text x="680" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">extra instances temporarily</text>
    <text x="680" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">created above desired count</text>
    <text x="680" y="190" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Temporary capacity · cost</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨Kubernetes Deployment⁩ دو کنترل اصلی اندازه‌ی دسته و ظرفیت رو شکل می‌دن. ⁨maxUnavailable⁩ سقف تعداد یا نسبتی از نمونه‌های مطلوبه که در طول ⁨rollout⁩ می‌تونن در دسترس نباشن. مستقیم روی سرعت و ظرفیت سرویس‌دهی اثر می‌ذاره.

⁨maxSurge⁩ سقف نمونه‌های اضافه‌ی موقت بالاتر از تعداد مطلوبه. با ⁨surge⁩ می‌تونید قبل از کشتن قدیم، جدید رو بسازید. ولی خوشه باید منابع موقت داشته باشه. این دو، همون زبان رسمی برای معامله‌ی «چند تا از چرخش خارج بشن» و «چند تا اضافه‌ی موقت بیان» هستن. اسلاید بعد چند ترکیب رایج رو مقایسه می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Kubernetes
---

<div class="sc-kicker">Kubernetes · Policies</div>

# Common Rolling Configurations

<div class="sc-lead">Both settings cannot be zero — the rollout would never make progress.</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:28%">Setting</th>
      <th style="width:40%">Behavior</th>
      <th style="width:32%">Trade-off</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#a7f3d0"><code>maxUnavailable=0</code><br><code>maxSurge=25%</code></td>
      <td>Start new before terminating old</td>
      <td>Preserves capacity · needs extra resources</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fde68a"><code>maxUnavailable=25%</code><br><code>maxSurge=0</code></td>
      <td>No surge · old leave first</td>
      <td>Serving capacity drops during rollout</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#bae6fd"><code>maxUnavailable=25%</code><br><code>maxSurge=25%</code></td>
      <td>Old and new capacity can overlap</td>
      <td>Chapter-noted K8s default* · balanced</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#c7d2fe"><code>maxUnavailable=1</code><br><code>maxSurge=1</code></td>
      <td>One-at-a-time style</td>
      <td>Slower · gentler for small/fragile services</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip mt-2 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.3; font-size:0.75rem; border-color:rgba(147,166,189,0.45); color:#93a6bd; background:rgba(147,166,189,0.08)">
  *Default identified in the supplied chapter — not an unchanging guarantee across every Kubernetes version
</div>

<!--
<div dir="rtl" lang="fa">

چهار ترکیب درس رو مقایسه کنید. صفر و بیست‌وپنج درصد: اول جدید رو می‌سازید، ظرفیت حفظ می‌شه ولی منابع موقت لازمه. بیست‌وپنج و صفر: بدون ⁨surge⁩، ظرفیت سرویس‌دهی در حین ارتقا افت می‌کنه. بیست‌وپنج و بیست‌وپنج: هم‌پوشانی قدیم و جدید. توی فصل منبع به‌عنوان پیش‌فرض ⁨Kubernetes⁩ معرفی شده، ولی اون رو قانون ابدی همه‌ی نسخه‌ها ندونید.

یک و یک: سبک یکی‌یکی. کندتره، ولی برای سرویس کوچیک یا شکننده منطقی‌تره. هر دو مقدار نمی‌تونن صفر باشن. وگرنه ⁨rollout⁩ پیش نمی‌ره. سیاست امن از نظر ظرفیت معمولاً یعنی منابع موقت یا ظرفیت رزرو. بعد از کنترل ظرفیت، به سلامت نمونه می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Health
---

<div class="sc-kicker">Health Checks</div>

# Readiness vs. Liveness

<div class="sc-lead">Liveness asks “is it alive?” · Readiness asks “should it take traffic now?”</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem 1rem">
    <div class="sc-chip" style="font-size:0.72rem; border-color:rgba(251,113,133,0.45); color:#fecaca; background:rgba(251,113,133,0.1)">livenessProbe</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Is the instance running / working?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Failure → platform restarts the process</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#fecaca">Role in deploy: recover stuck processes</div>
  </div>
  <div class="sc-card sc-in good" style="--d:.14s; padding:0.95rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">readinessProbe</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Should it receive requests now?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Failure → keep traffic away</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#a7f3d0">Role in deploy: protect users · gate progress</div>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  During rollout, readiness — not mere process existence — protects traffic
</div>

<!--
<div dir="rtl" lang="fa">

⁨livenessProbe⁩ می‌پرسه آیا نمونه در حال کاره. شکستش معمولاً به ⁨restart⁩ می‌انجامه. ⁨readinessProbe⁩ می‌پرسه آیا الان باید درخواست بگیره. شکستش ترافیک رو دور نگه می‌داره بدون اینکه لزوماً فرایند رو بکشه.

توی ⁨rolling deployment⁩، ⁨readiness⁩ همون چیزیه که کاربر رو محافظت می‌کنه و به پلتفرم می‌گه آیا می‌تونه بره سراغ دسته‌ی بعد. فقط بالا بودن فرایند کافی نیست. اسلاید بعد نشون می‌ده ⁨readiness⁩ باید مسیر واقعی سرویس، مثل اتصال دیتابیس، رو منعکس کنه، نه فقط وجود پروسس رو.

</div>
-->

---
layout: default
class: sc
section: Health
---

<div class="sc-kicker">Health · Serving Path</div>

# Readiness Must Reflect the Serving Path

<div class="sc-lead">Process up ≠ ready to serve. Check real dependencies — then optionally wait with `minReadySeconds`.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="35" width="150" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Process starts</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="175" :y1="62" :x2="200" :y2="62" color="#3a4d68" :width="2" />
    <rect x="205" y="35" width="190" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="300" y="68" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">DB / cache warming</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="400" :y1="62" :x2="425" :y2="62" color="#3a4d68" :width="2" />
    <rect x="430" y="35" width="160" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="510" y="68" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Not ready</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="595" :y1="62" :x2="620" :y2="62" color="#3a4d68" :width="2" />
    <rect x="625" y="35" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="695" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Ready</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="770" :y1="62" :x2="795" :y2="62" color="#3a4d68" :width="2" />
    <rect x="800" y="35" width="100" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="850" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="130" width="680" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">minReadySeconds</text>
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stay ready for a period before counting as available — catch quick flaps</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه ⁨probe⁩ فقط بگه «پروسس زنده‌ست»، ممکنه قبل از اتصال دیتابیس یا گرم شدن ⁨cache⁩ ترافیک برسه و کاربر خطای شروع ببینه. ⁨readiness⁩ باید وابستگی‌های واقعی مسیر سرویس رو چک کنه. مثلاً اتصال دیتابیس، نه فقط وجود فرایند.

⁨minReadySeconds⁩ یه لایه‌ی اضافه‌ست. نمونه باید مدتی ⁨ready⁩ بمونه تا «available» حساب بشه. این کمک می‌کنه نمونه‌هایی که سریع ناسالم می‌شن زودتر دیده بشن، قبل از اینکه ⁨rollout⁩ جلو بره. بعد از ورود امن به سرویس، خروج امن رو می‌بینیم: ⁨graceful shutdown⁩.

</div>
-->

---
layout: default
class: sc
section: Shutdown
---

<div class="sc-kicker">Graceful Shutdown</div>

# Graceful Shutdown: Drain Before Exit

<div class="sc-lead">Remove from routing · SIGTERM · finish in-flight work · exit before the grace period ends.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="15" y="40" width="160" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="95" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">1 · Unroute</text>
    <text x="95" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no new requests</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="180" :y1="75" :x2="205" :y2="75" color="#3a4d68" :width="2" />
    <rect x="210" y="40" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="285" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · SIGTERM</text>
    <text x="285" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">platform signal</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="365" :y1="75" :x2="390" :y2="75" color="#3a4d68" :width="2" />
    <rect x="395" y="40" width="170" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="480" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · Stop accept</text>
    <text x="480" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">finish in-flight</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="570" :y1="75" :x2="595" :y2="75" color="#3a4d68" :width="2" />
    <rect x="600" y="40" width="150" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="675" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">4 · Exit clean</text>
    <text x="675" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">within grace</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="780" y="40" width="120" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-dasharray="5 4" />
    <text x="840" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Else kill</text>
    <text x="840" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">forced</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="150" width="720" height="85" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Immediate kill can fail in-flight work — payments, writes, long handlers</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">App drains · platform enforces the grace period ceiling</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خاموشی ناگهانی می‌تونه درخواست‌های در حال پرواز رو بشکنه. مثلاً پرداخت نیمه‌کاره. ترتیب درست: از مسیریابی خارج شید، پلتفرم ⁨SIGTERM⁩ بفرسته، اپ کار جدید نپذیره و درخواست‌های فعال رو تموم کنه، و قبل از پایان ⁨grace period⁩ خارج بشه. اگه دیر بشه، پلتفرم ممکنه اجباری بکشه.

مسئولیت مشترکه. اپ باید ⁨drain⁩ رو پیاده کنه. پلتفرم سقف زمانی رو اعمال می‌کنه. این «توقف آنی بدون خطا» رو تضمین نمی‌کنه. فقط شانس تموم کردن کار فعال رو می‌ده. اسلاید بعد یه نمونه‌ی کوتاه ⁨Node.js⁩ میاره.

</div>
-->

---
layout: default
class: sc
section: Shutdown
---

<div class="sc-kicker">Shutdown · Example</div>

# Node.js Shutdown Example

<div class="sc-lead">Illustrative pattern: handle `SIGTERM`, call `server.close()`, exit when drains finish.</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem; align-items: start">
<div class="sc-in" style="--d:.08s; font-size:0.7rem">

```js
process.on('SIGTERM', () => {
  // mark not-ready / stop new work
  ready = false
  server.close(() => {
    process.exit(0)
  })
  // platform may force-kill after
  // terminationGracePeriodSeconds
})
```

</div>
<svg viewBox="0 0 440 230" class="sc-svg sc-in" style="--d:.18s">
  <rect x="20" y="20" width="400" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
  <text x="220" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">SIGTERM arrives</text>
  <ScArrow :x1="220" :y1="75" :x2="220" :y2="95" color="#3a4d68" :width="2" />
  <rect x="20" y="100" width="180" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
  <text x="110" y="130" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">ready = false</text>
  <rect x="240" y="100" width="180" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
  <text x="330" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">server.close()</text>
  <ScArrow :x1="220" :y1="155" :x2="220" :y2="175" color="#3a4d68" :width="2" />
  <rect x="40" y="180" width="360" height="40" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
  <text x="220" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Existing requests finish · then exit</text>
</svg>
</div>

<!--
<div dir="rtl" lang="fa">

توی این الگوی کوتاه، با رسیدن ⁨SIGTERM⁩ پرچم آمادگی رو پایین میارید تا ⁨readinessProbe⁩ ترافیک جدید نفرسته، بعد ⁨server.close()⁩ رو صدا می‌زنید. ⁨Node.js⁩ دیگه اتصال جدید نمی‌پذیره و وقتی درخواست‌های موجود تموم شدن ⁨callback⁩ اجرا می‌شه و فرایند خارج می‌شه.

سقف زمانی رو پلتفرم با چیزی مثل ⁨terminationGracePeriodSeconds⁩ می‌ذاره. هیچ تأخیر ثابتی مثل «پنج ثانیه همیشه کافیه» رو این‌جا ادعا نمی‌کنیم. این فقط اسکلت چرخه‌ست. اتصال‌های بلندعمر مثل ⁨WebSocket⁩ و استریم ⁨gRPC⁩ نیاز بیشتری دارن. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Shutdown
---

<div class="sc-kicker">Long-Lived Connections</div>

# Long-Lived Connections

<div class="sc-lead">WebSockets and gRPC streams do not vanish cleanly when an instance dies — close and reconnect.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="200" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">WebSocket / gRPC</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="250" :y1="80" :x2="340" :y2="80" color="#f4c14a" :width="2.2" flow />
    <rect x="350" y="40" width="200" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="450" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Instance A · v1</text>
    <text x="450" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">being drained</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="350" y="145" width="200" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="450" y="178" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Close connection</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="560" :y1="80" :x2="650" :y2="80" color="#34d399" :width="2.2" />
    <path d="M 450 200 C 450 230, 700 230, 700 120" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 4" />
    <rect x="660" y="40" width="220" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="770" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Instance B · healthy</text>
    <text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">client reconnects here</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Short HTTP requests drain naturally · streams need explicit close + retry</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درخواست کوتاه ⁨HTTP⁩ معمولاً با ⁨drain⁩ تموم می‌شه. ولی ⁨WebSocket⁩ و استریم ⁨gRPC⁩ اتصال بلندعمر دارن. با رفتن نمونه، اتصال «ناپدید» می‌شه مگر اینکه صریحاً بسته بشه و کلاینت بدونه دوباره به نمونه‌ی سالم وصل بشه.

پس توی ⁨shutdown⁩ باید این اتصال‌ها رو ببندید و سمت کلاینت منطق ⁨reconnect⁩ داشته باشید. بدون این کار، ⁨rolling⁩ برای سرویس‌های بلادرنگ می‌تونه قطع‌های پراکنده بسازه حتی وقتی ⁨HTTP⁩ کوتاه سالمه. حالا به چالش مرکزی می‌رسیم: پنجره‌ی نسخه‌های مخلوط.

</div>
-->

---
layout: default
class: sc
section: Compatibility
---

<div class="sc-kicker">Compatibility</div>

# The Mixed-Version Window

<div class="sc-lead">Half the fleet on v1, half on v2 — consecutive requests may hit different versions.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="70" height="50" rx="10" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" />
    <text x="75" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <rect x="125" y="40" width="70" height="50" rx="10" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
    <text x="160" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">v2</text>
    <rect x="210" y="40" width="70" height="50" rx="10" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" />
    <text x="245" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <rect x="295" y="40" width="70" height="50" rx="10" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
    <text x="330" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">v2</text>
    <rect x="380" y="40" width="70" height="50" rx="10" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" />
    <text x="415" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <rect x="465" y="40" width="70" height="50" rx="10" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
    <text x="500" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">v2</text>
    <text x="620" y="70" fill="#93a6bd" style="font-size:13px">… mixed fleet</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="80" y="120" width="200" height="100" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="180" y="160" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Request N</text>
    <text x="180" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lands on v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="360" y="120" width="200" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Request N+1</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lands on v2</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="640" y="120" width="200" height="100" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="740" y="160" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Must both work</text>
    <text x="740" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">APIs · assets · schema</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پنجره‌ی نسخه‌ی مخلوط قلب چالش ⁨rolling⁩ه. وقتی نیمی از ناوگان ⁨v1⁩ و نیمی ⁨v2⁩ه، دو درخواست پشت‌سرهم یه کاربر می‌تونه به دو نسخه‌ی مختلف برسه. هیچ تضمینی نیست که «جلسه‌ی من همیشه روی یه نسخه بمونه»، مگر اینکه خودتون ⁨affinity⁩ بسازید. و اون هم معمولاً هدف ⁨rolling⁩ نیست.

پس ⁨API⁩، دارایی‌های استاتیک، پیام صف، و اسکیمای دیتابیس باید هر دو نسخه رو تحمل کنن. اگه نتونن، خودِ ⁨rolling⁩ منبع خطا می‌شه. سه اسلاید بعد همین رو توی دارایی‌ها، ⁨API⁩، و دیتابیس باز می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Compatibility
---

<div class="sc-kicker">Compatibility · Assets</div>

# Static Assets Across Versions

<div class="sc-lead">A v2 page asking for `app-v2.js` must not 404 when a v1 server answers.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="400" height="100" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="240" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Unsafe path</text>
    <text x="240" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">v2 HTML → request app-v2.js</text>
    <text x="240" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">hits v1 server → 404</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="30" width="400" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Safe path</text>
    <text x="680" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Upload assets to CDN / object storage</text>
    <text x="680" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">before app rollout</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="160" width="640" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="202" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Asset availability becomes independent of which version serves HTML</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی کلاسیک: صفحه‌ی ⁨v2⁩ به ⁨app-v2.js⁩ نیاز داره، ولی درخواست فایل به سرور ⁨v1⁩ می‌خوره و ⁨404⁩ می‌گیرید. مشکل این نیست که ⁨HTML⁩ غلطه. مشکل اینه که دارایی نسخه‌دار هنوز فقط روی بعضی سرورهاست.

راه امن درس: قبل از ⁨rollout⁩ اپ، فایل‌های استاتیک رو روی ⁨CDN⁩ یا ⁨object storage⁩ بذارید تا صرف‌نظر از اینکه کدوم نسخه ⁨HTML⁩ رو سرو می‌کنه، فایل در دسترس باشه. با این کار دسترسی دارایی رو از نسخه‌ی سرور جدا می‌کنید. همین منطق سازگاری رو برای ⁨API⁩ و پیام‌ها هم لازم داریم.

</div>
-->

---
layout: default
class: sc
section: Compatibility
---

<div class="sc-kicker">Compatibility · APIs &amp; Queues</div>

# API and Message Compatibility

<div class="sc-lead">Add fields before removing old ones · consumers must handle new formats before producers send them.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="260" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="170" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">v1 understands</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:13px">{ name } only</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="330" y="30" width="260" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">v2 understands</text>
    <text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:13px">{ name, full_name }</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="620" y="30" width="260" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="750" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Queue message</text>
    <text x="750" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:13px">old + new formats</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="155" width="720" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Safe order: support both → deploy consumers → then producers / drop old</text>
    <text x="460" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Removing old fields too early breaks remaining v1 instances</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای ⁨API⁩ و پیام صف، ترتیب امن اینه. اول فیلد جدید رو اضافه کنید و هر دو فرمت رو پشتیبانی کنید. مصرف‌کننده‌ها رو طوری مستقر کنید که فرمت جدید رو بفهمن. بعد تولیدکننده‌ها رو عوض کنید. و فیلد قدیم رو خیلی دیرتر بردارید.

اگه زود فیلد قدیم رو حذف کنید، نمونه‌های باقی‌مونده‌ی ⁨v1⁩ می‌شکنن. همین اصل برای ⁨request/response⁩ و پیام‌های صف صادقه. توی پنجره‌ی مخلوط، هر دو طرف باید هر دو شکل رو تحمل کنن. خطرناک‌ترین تله اغلب تغییر اسکیمای دیتابیسِ. به‌خصوص ⁨rename⁩.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Database · Trap</div>

# Database Schema Changes: The Rename Trap

<div class="sc-lead">Renaming `name` → `full_name` in one step breaks whichever version is still online.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="400" height="90" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Rename before mixed rollout</text>
    <text x="240" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px">v1 still reads name → broken</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="480" y="35" width="400" height="90" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Rename after mixed rollout starts</text>
    <text x="680" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px">v2 expects full_name → broken</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="155" width="600" height="75" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Immediate rename/drop has no safe moment during coexistence</text>
    <text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Need a compatibility sequence — expand and contract</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ستون ⁨name⁩ رو یک‌جا به ⁨full_name⁩ تغییر اسم می‌دید. اگه قبل از ⁨rollout⁩ مخلوط این کار رو بکنید، ⁨v1⁩ که هنوز ⁨name⁩ می‌خونه می‌شکنه. اگه وسط هم‌زیستی یا بعد از شروع مخلوط این کار رو بکنید، ⁨v2⁩ که ⁨full_name⁩ می‌خواد می‌شکنه. بسته به زمان‌بندی.

نکته اینه: توی پنجره‌ی ⁨rolling⁩، برای ⁨rename⁩ یا ⁨drop⁩ فوری لحظه‌ی امنی وجود نداره. باید توالی سازگاری داشته باشید. الگوی درس دقیقاً همینه: ⁨expand and contract⁩.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Database · Migration</div>

# Expand and Contract

<div class="sc-lead">Add and dual-write · switch reads · remove the old column only after v1 is gone.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="35" width="280" height="110" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="160" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">1 · Expand</text>
    <text x="160" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Add full_name · keep name</text>
    <text x="160" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Backfill · dual-write</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="310" :y1="90" :x2="335" :y2="90" color="#3a4d68" :width="2" />
    <rect x="340" y="35" width="280" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="480" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">2 · Switch reads</text>
    <text x="480" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Deploy code reading full_name</text>
    <text x="480" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Compatibility still maintained</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="630" :y1="90" :x2="655" :y2="90" color="#3a4d68" :width="2" />
    <rect x="660" y="35" width="240" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="780" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">3 · Contract</text>
    <text x="780" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Later remove name</text>
    <text x="780" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Only after no v1 depends</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="175" width="680" height="60" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="212" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Cleanup belongs in a later release — not the mixed-version window</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨expand and contract⁩ سه فاز داره. اول ⁨expand⁩: ستون ⁨full_name⁩ رو اضافه کنید، ⁨name⁩ رو نگه دارید، داده رو ⁨backfill⁩ کنید و هر دو رو بنویسید. دوم: کدی مستقر کنید که ⁨full_name⁩ می‌خونه، در حالی که سازگاری هنوز برقراره. سوم ⁨contract⁩: ⁨name⁩ رو فقط وقتی هیچ کد در حال اجرایی بهش وابسته نیست حذف کنید. معمولاً توی انتشاری جدا و دیرتر.

برای همین هر دو نسخه می‌تونن توی پنجره‌ی ⁨rolling⁩ زنده بمونن. پاک‌سازی مال همون لحظه‌ی ارتقا نیست. اگه اسکیما سازگار روبه‌عقب بمونه، ⁨rollback⁩ کد هم ساده‌تر می‌شه. موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">Rollback</div>

# Rolling Back a Rolling Deployment

<div class="sc-lead">Rollback is another gradual rollout to v1 — not an instant traffic flip.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="24" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Rollout paused · defect on v2</text>
    <rect x="70" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="114" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="158" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="202" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="246" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="290" y="40" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="334" y="40" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="378" y="40" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="422" y="40" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="466" y="40" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="460" :y1="95" :x2="460" :y2="125" color="#fb7185" :width="2.2" />
    <rect x="140" y="130" width="640" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="161" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Restore v1 batch by batch — another mixed-version window</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="200" width="680" height="45" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="228" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Kubernetes example: kubectl rollout undo → previous Deployment revision</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Rollback⁩ توی ⁨rolling⁩ معمولاً خودش یه ⁨rolling deployment⁩ دیگه به سمت ⁨v1⁩ه. دسته به دسته، نه سوییچ آنی ترافیک. تا وقتی برگرده، بخشی از ترافیک ممکنه هنوز به ⁨v2⁩ برسه. یعنی دوباره پنجره‌ی نسخه‌ی مخلوط دارید.

توی ⁨Kubernetes⁩، ⁨kubectl rollout undo⁩ می‌تونه ⁨Deployment⁩ رو به ⁨revision⁩ قبلی برگردونه. ولی باز هم تدریجیه، جادوی لحظه‌ای نیست. اگه تغییر اسکیما سازگار روبه‌عقب بوده، برگردوندن کد اغلب نیازی به برگردوندن دیتابیس نداره. برای محدود کردن شعاع آسیب از اول، می‌تونید منطقه به منطقه جلو برید.

</div>
-->

---
layout: default
class: sc
section: Zones
---

<div class="sc-kicker">Blast Radius</div>

# Roll Out by Zone or Region

<div class="sc-lead">Update Zone A, observe, then B, then C — untouched zones keep serving capacity.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="250" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="165" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Zone A</text>
    <text x="165" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Updating · observe</text>
    <text x="165" y="130" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">metrics · errors · lag</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="300" :y1="95" :x2="340" :y2="95" color="#3a4d68" :width="2" />
    <rect x="350" y="35" width="220" height="120" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Zone B</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Waiting</text>
    <text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">still on v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="580" :y1="95" :x2="620" :y2="95" color="#3a4d68" :width="2" />
    <rect x="630" y="35" width="250" height="120" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="755" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Zone C · regions</text>
    <text x="755" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Later</text>
    <text x="755" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">after evidence</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="185" width="680" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="218" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Limits blast radius · preserves capacity if another zone has an outage</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای به‌روزرسانی هم‌زمان همه‌ی ⁨zone⁩ها یا ⁨region⁩ها، اول منطقه‌ی ⁨A⁩ رو ارتقا بدید، متریک و خطا رو ببینید، بعد ⁨B⁩، بعد ⁨C⁩ و بقیه‌ی منطقه‌ها. منطقه‌های دست‌نخورده همچنان ظرفیت سرویس می‌دن.

این کار شعاع آسیب رو محدود می‌کنه و اگه منطقه‌ی دیگه‌ای قطعی داشته باشه، ظرفیت باقی‌مونده رو بهتر حفظ می‌کنه. درس صریح می‌گه همه‌ی منطقه‌ها رو یک‌جا جلو نبرید. حالا جمع می‌کنیم کی ⁨rolling⁩ مناسبه و کی استراتژی دیگه بهتره.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">When to Use</div>

# When Rolling Deployments Fit

<div class="sc-lead">Choose the strategy that matches rollback needs, risk, and coexistence constraints.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">Suitable</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; color:#eaf0f8">Stateless multi-instance service</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem; color:#eaf0f8">No separate full environment required</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem; color:#eaf0f8">Platform supports rolling (e.g. Kubernetes)</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Prefer another approach</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Need near-instant traffic rollback → blue-green</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Risky change · small real-user sample → canary</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Single instance · or incompatible coexistence</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Rolling⁩ وقتی خوب می‌شینه که سرویس بدون‌وضعیت و چندنمونه‌ای باشه، محیط کامل تکراری نخواید، و پلتفرم از ارتقای تدریجی پشتیبانی کنه. اگه ⁨rollback⁩ تقریباً آنی روی ترافیک می‌خواید، ⁨Blue-Green⁩ مناسب‌تره. اگه تغییر پرریسکه و فقط نمونه‌ی کوچیکی از کاربر واقعی لازم دارید، ⁨Canary⁩ بهتره.

سرویس تک‌نمونه ناوگانی برای غلتاندن نداره، مگر اینکه اول جایگزین رو بالا بیارید. و اگه قدیم و جدید اصلاً نمی‌تونن هم‌زیست باشن، ⁨rolling⁩ خودش خطا می‌سازه. استراتژی رو با محدودیت سازگاری و نیاز ⁨rollback⁩ انتخاب کنید، نه با عادت. اسلاید بعد یه ⁨walkthrough⁩ سرتاسریه.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">End-to-End</div>

# End-to-End Rollout Walkthrough

<div class="sc-lead">One batch: drain → start v2 → warm → ready → traffic · then next batch with checkpoints.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="35" width="130" height="55" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="80" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">1 · Drain</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="150" :y1="62" :x2="170" :y2="62" color="#3a4d68" :width="2" />
    <rect x="175" y="35" width="130" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">2 · Start v2</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="310" :y1="62" :x2="330" :y2="62" color="#3a4d68" :width="2" />
    <rect x="335" y="35" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="405" y="68" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">3 · Warm deps</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="480" :y1="62" :x2="500" :y2="62" color="#3a4d68" :width="2" />
    <rect x="505" y="35" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="575" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">4 · Readiness</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="650" :y1="62" :x2="670" :y2="62" color="#3a4d68" :width="2" />
    <rect x="675" y="35" width="110" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="730" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">5 · Traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="790" :y1="62" :x2="810" :y2="62" color="#3a4d68" :width="2" />
    <rect x="815" y="35" width="90" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="860" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Next</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="80" y="120" width="360" height="110" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="260" y="160" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Capacity checkpoint</text>
    <text x="260" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Peak headroom · surge / spare</text>
    <text x="260" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">before advancing batches</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="120" width="360" height="110" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="660" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Compatibility + monitoring</text>
    <text x="660" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Assets · schema · error rate</text>
    <text x="660" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">latency · saturation signals</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه دسته رو از اول تا آخر فرض کنید: ⁨drain⁩، شروع ⁨v2⁩، گرم کردن وابستگی‌ها، عبور از ⁨readiness⁩، بازگشت ترافیک، بعد دسته‌ی بعد. قبل از جلو رفتن، دو نقطه‌ی کنترل مهم دارید. آیا ظرفیت برای اوج بار کافیه؟ و آیا سیگنال‌های سازگاری و مانیتورینگ سبزن؟

اگه ⁨readiness⁩ رد بشه یا خطا بالا بره، نباید کورکورانه دسته‌ی بعد رو باز کنید. ⁨Rolling⁩ فقط یه حلقه‌ی تعویض پروسس نیست. تصمیم‌های ظرفیت و سلامت توی هر موج، سرنوشت انتشار رو عوض می‌کنن. اسلاید بعد شکست‌های رایج رو به همون کنترل‌ها وصل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Safeguards
---

<div class="sc-kicker">Failure Modes</div>

# Common Failure Modes and Safeguards

<div class="sc-lead">Controls reduce risk — they do not erase every deployment hazard.</div>

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th style="width:42%">Problem</th>
      <th style="width:58%">Safeguard</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#fecaca">Capacity shortfall at peak</td>
      <td>Reserve headroom or use surge (start new first)</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fecaca">False-ready startup</td>
      <td>Meaningful readiness · optional minReadySeconds</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fecaca">Dropped in-flight requests</td>
      <td>Graceful shutdown · SIGTERM drain</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#fecaca">Broken assets / schema</td>
      <td>Pre-publish assets · expand-and-contract</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td style="color:#fecaca">Broad early impact</td>
      <td>Smaller batches · staged zones</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

هر شکست رایج یه کنترل متناظر داره. کمبود ظرفیت، رزرو یا ⁨surge⁩. آمادگی جعلی، ⁨readiness⁩ واقعی و در صورت نیاز ⁨minReadySeconds⁩. درخواست‌های قطع‌شده، ⁨graceful shutdown⁩. دارایی یا اسکیمای شکسته، انتشار زودتر فایل‌ها و ⁨expand-and-contract⁩. اثر گسترده‌ی زودهنگام، دسته‌ی کوچیک‌تر و ⁨zone⁩ به ⁨zone⁩.

این محافظ‌ها ریسک رو کم می‌کنن، ولی تضمین مطلق «بدون خرابی» نیستن. ⁨Rolling⁩ امن یعنی ظرفیت، چرخه‌ی عمر، و سازگاری رو عمداً طراحی کنید. نه اینکه فقط دکمه‌ی ⁨rollout⁩ رو بزنید. اسلاید آخر اصول رو توی پنج جمله جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: What Makes Rolling Safe?

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">1 · Plan capacity</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Peak load must survive the offline batch</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">2 · Control batch size</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Speed vs capacity vs blast radius</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">3 · Gate on readiness</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Serving-path checks · not process-only</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">4 · Drain gracefully</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">SIGTERM · finish in-flight · watch streams</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.7rem 0.9rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">5 · Keep versions compatible</div>
  <div class="sc-card-sub mt-1" style="font-size:0.8rem">Assets, APIs, messages, expand-and-contract schema — rollback stays gradual, unlike a fast blue-green flip</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ظرفیت رو برای اوج بار برنامه‌ریزی کنید. اندازه‌ی دسته رو آگاهانه کنترل کنید. ورود به سرویس رو با ⁨readiness⁩ واقعی دروازه‌بانی کنید. با ⁨SIGTERM⁩ و ⁨drain⁩ آرام خارج شید. و نسخه‌ها رو توی پنجره‌ی مخلوط سازگار نگه دارید، از دارایی‌ها تا ⁨expand-and-contract⁩.

یادتون باشه: ⁨rollback⁩ توی ⁨rolling⁩ تدریجیه، برخلاف سوییچ سریع ترافیک توی ⁨Blue-Green⁩. در دسترس موندن به اندازه‌ی خودِ استراتژی، به انضباط ظرفیت و چرخه‌ی عمر بستگی داره. مرسی که همراه بودید. تجربه‌ی ⁨rolling⁩ و تله‌های سازگاری‌تون رو توی نظرات بنویسید.

</div>
-->
