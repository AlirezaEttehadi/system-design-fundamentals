---
theme: default
title: Blue-Green Deployments
info: |
  Blue-Green Deployments: Instant Cut-Over and Rapid Rollback — System Design
  Fundamentals, Session 141. A Persian-narrated educational video covering twin
  production environments, idle-environment smoke tests, load-balancer and
  Kubernetes selector cut-over versus DNS TTL lag, cold-start warming,
  connection draining, shared sessions, shared-database expand-and-contract,
  background-worker isolation, cost/IaC trade-offs, weighted routing, and when
  blue-green fits. All slide text is English; speaker notes are Persian.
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
  ogTitle: Blue-Green Deployments — Instant Cut-Over and Rapid Rollback
  ogDescription: Twin environments, router cut-over, shared DB, and fast rollback
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 141</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.45rem; line-height: 1.12">Blue-Green Deployments<br><span style="color:#f4c14a">Instant Cut-Over and Rapid Rollback</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Eliminating live-server mutation with twin production environments
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="26" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Twin fleets · one live</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="150" y="42" width="160" height="48" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="71" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Router</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="180" :y1="95" :x2="100" :y2="130" color="#7dd3fc" :width="2.2" flow />
    <ScArrow :x1="280" :y1="95" :x2="360" :y2="130" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="20" y="140" width="170" height="120" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="105" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Blue · v1</text>
    <text x="105" y="202" text-anchor="middle" fill="#7dd3fc" style="font-size:12px" font-weight="700">LIVE</text>
    <text x="105" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">User traffic</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="270" y="140" width="170" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" stroke-dasharray="6 4" />
    <text x="355" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Green · v2</text>
    <text x="355" y="202" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">IDLE</text>
    <text x="355" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Ready / standby</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌ویکم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Blue-Green Deployments⁩ است: چطور با دو محیط تولید یکسان، انتشار را بدون دست‌کاری سرورهای زنده‌ی در حال سرویس انجام دهیم، و وقتی حادثه رخ داد، سرویس را تقریباً فوری برگردانیم.

سؤال بنیادین این است: اگر نسخه‌ی جدید در پروداکشن خراب شود، چقدر سریع می‌توانیم سرویس را به وضعیت سالم قبلی برگردانیم؟ روی اسلاید دو خوشه‌ی هم‌شکل می‌بینید—آبی با ⁨v1⁩ زنده، سبز با ⁨v2⁩ بیکار—و یک ⁨Router⁩ که فعلاً فقط به آبی اشاره دارد. در حدود دوازده تا پانزده دقیقه‌ی آینده چرخه‌ی عمر انتشار، تست در محیط بیکار، سوییچ ترافیک، گرم‌کردن، ⁨Connection Draining⁩، پایگاه‌داده‌ی مشترک، و هزینه‌ی زیرساخت را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Core Concept</div>

# Two Identical Environments

<div class="sc-lead">Same hardware, config, and capacity — only one takes public user traffic.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem 1rem; border-color:rgba(125,211,252,0.45)">
    <div class="sc-chip" style="font-size:0.72rem; border-color:rgba(125,211,252,0.5); color:#bae6fd; background:rgba(125,211,252,0.12)">Blue</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem; color:#bae6fd">Production · v1</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Identical sizing and configuration</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#7dd3fc">Serves live user traffic now</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1rem; border-color:rgba(52,211,153,0.45)">
    <div class="sc-chip good" style="font-size:0.72rem">Green</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem; color:#a7f3d0">Standby · v2</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Mirrors Blue capacity exactly</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#34d399">Idle until the router flips</div>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Colors are labels, not permanence — next cycle Blue may host v3 while Green stays on standby
</div>

<!--
<div dir="rtl" lang="fa">

مفهوم اصلی ساده است: دو محیط تولید کاملاً یکسان دارید. آبی و سبز فقط برچسب هستند—سخت‌افزار، پیکربندی، و ظرفیت باید آینه‌ی یکدیگر باشند؛ وگرنه تست در محیط بیکار درباره‌ی رفتار واقعی پروداکشن حرف نمی‌زند.

در هر لحظه فقط یکی ترافیک عمومی کاربران را می‌گیرد. دیگری بیکار می‌ماند تا نسخه‌ی جدید را آنجا مستقر کنید، آزمایش کنید، و بعد سوییچ کنید. رنگ‌ها دائمی نیستند؛ در چرخه‌ی بعد ممکن است آبی میزبان ⁨v3⁩ شود و سبز در حالت آماده‌باش بماند. حالا کل چرخه‌ی انتشار را قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Release Lifecycle</div>

# The Release Lifecycle: Step-by-Step

<div class="sc-lead">Never mutate servers while they are actively serving live user traffic.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="30" width="140" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="80" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">1 · Deploy v2</text>
    <text x="80" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">to idle Green</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="155" :y1="65" :x2="175" :y2="65" color="#3a4d68" :width="2" />
    <rect x="180" y="30" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="250" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · Smoke test</text>
    <text x="250" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">validate Green</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="325" :y1="65" :x2="345" :y2="65" color="#3a4d68" :width="2" />
    <rect x="350" y="30" width="140" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="420" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · Switch</text>
    <text x="420" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">router → Green</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="495" :y1="65" :x2="515" :y2="65" color="#3a4d68" :width="2" />
    <rect x="520" y="30" width="140" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="590" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">4 · Monitor</text>
    <text x="590" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">telemetry</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="665" :y1="65" :x2="685" :y2="65" color="#3a4d68" :width="2" />
    <rect x="690" y="30" width="100" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="740" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">5 · Keep</text>
    <text x="740" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Blue standby</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="795" :y1="65" :x2="815" :y2="65" color="#3a4d68" :width="2" />
    <rect x="820" y="30" width="90" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="865" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">6 · Reuse</text>
    <text x="865" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">next cycle</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="140" width="680" height="95" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">No live-server mutation</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Deploy only to the idle twin — then flip traffic when Green is proven</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی انتشار شش مرحله دارد: ⁨v2⁩ را روی سبزِ بیکار مستقر کنید؛ ⁨Smoke Tests⁩ بگیرید؛ ⁨Router⁩ را به سبز بچرخانید؛ تله‌متری را زیر نظر بگیرید؛ آبی را برای ⁨rollback⁩ نگه دارید؛ و در چرخه‌ی بعد همان محیط بیکار را دوباره استفاده کنید.

نکته‌ی کلیدی: هیچ سروری را وقتی ترافیک زنده‌ی کاربر را سرو می‌کند عوض نمی‌کنید. تغییر روی دوقلوی بیکار اتفاق می‌افتد؛ سوییچ فقط اشاره‌ی مسیریابی را عوض می‌کند. این همان چیزی است که ⁨Blue-Green Deployment⁩ را از «درجا پچ‌کردن سرور زنده» جدا می‌کند. حالا می‌رسیم به تست در همان زیرساخت واقعی پروداکشن—ولی هنوز بدون کاربر عمومی.

</div>
-->

---
layout: default
class: sc
section: Idle Testing
---

<div class="sc-kicker">Pre-Switch Validation</div>

# Testing in the Idle Environment

<div class="sc-lead">Smoke-test Green on real prod infra via an internal address before any public user arrives.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Internal probe</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">green.api.example.com</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="310" :y1="75" :x2="360" :y2="75" color="#f4c14a" :width="2.2" flow />
    <rect x="370" y="25" width="510" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="625" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Green · idle environment</text>
    <text x="625" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Real secrets · real network · real dependencies</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="60" y="155" width="250" height="80" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="185" y="190" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">DB connection</text>
    <text x="185" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pool opens · queries OK</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="335" y="155" width="250" height="80" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="190" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Auth path</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">login / token checks</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="610" y="155" width="250" height="80" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="735" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Critical endpoints</text>
    <text x="735" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">health · checkout · search</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قبل از اینکه حتی یک کاربر عمومی به سبز برسد، ⁨Smoke Tests⁩ را روی همان زیرساخت واقعی پروداکشن اجرا می‌کنید—مثلاً از آدرس داخلی ⁨green.api.example.com⁩. این یعنی سکرت‌ها، قوانین شبکه، و وابستگی‌ها واقعی‌اند، نه شبیه‌سازی آزمایشگاهی.

معمولاً اتصال پایگاه‌داده، مسیر احراز هویت، و چند ⁨endpoint⁩ حیاتی را چک می‌کنید. اگر سکرت جا مانده یا قانون فایروال اشتباه باشد، همین‌جا می‌گیرید—قبل از سوییچ. ولی یادتان باشد این تست‌ها هنوز بار سنگین کاربر واقعی را ندارند؛ بعداً به نقاط کور می‌رسیم. اول یک لایه‌ی مفید دیگر: مسیریابی کارکنان داخلی به سبز.

</div>
-->

---
layout: default
class: sc
section: Idle Testing
---

<div class="sc-kicker">Dogfooding</div>

# Employee Pre-Release Routing

<div class="sc-lead">Headers or dedicated hostnames send staff to Green while public users stay on Blue.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="20" width="240" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Router</text>
    <text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">inspect header / hostname</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="200" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="140" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Employee request</text>
    <ScArrow :x1="250" :y1="68" :x2="330" :y2="55" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="680" y="40" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="780" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Public user</text>
    <ScArrow :x1="670" :y1="68" :x2="590" :y2="55" color="#7dd3fc" :width="2" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="400" :y1="95" :x2="200" :y2="150" color="#34d399" :width="2.2" flow />
    <rect x="40" y="155" width="320" height="85" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="200" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Green · v2</text>
    <text x="200" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Internal dogfooding only</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="520" :y1="95" :x2="720" :y2="150" color="#7dd3fc" :width="2.2" flow />
    <rect x="560" y="155" width="320" height="85" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="720" y="190" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Blue · v1</text>
    <text x="720" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">External customers unchanged</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Router⁩ می‌تواند بر اساس ⁨header⁩ یا ⁨hostname⁩ اختصاصی، درخواست کارکنان را به سبز بفرستد و مشتریان عمومی را روی آبی نگه دارد. این ⁨dogfooding⁩ داخلی است: تیم‌ها ویژگی جدید را روی زیرساخت واقعی می‌بینند، بدون اینکه کاربر خارجی در معرض ⁨v2⁩ باشد.

مزیتش این است که بازخورد انسانی واقعی می‌گیرید—ولی هنوز نمونه‌ی کوچکی از ترافیک است، نه بار کامل پروداکشن. پس این لایه‌ی مفید است، نه جایگزین تست بار یا مانیتورینگ بعد از سوییچ. حالا صریح می‌گوییم تست محیط بیکار چه چیزی را می‌گیرد و چه چیزی را از دست می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Blind Spots
---

<div class="sc-kicker">Limits</div>

# The Blind Spots of Idle Testing

<div class="sc-lead">Passing Green smoke tests ≠ guaranteed stability under real production load.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">Catches</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Misconfigured secrets</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Broken network / firewall rules</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Startup crashes on boot</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Obvious broken critical paths</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Misses</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">High-concurrency contention</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Subtle race conditions</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Edge-case production data shapes</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Load-dependent latency cliffs</div>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Idle validation reduces surprise — it does not erase all-at-once exposure after cut-over
</div>

<!--
<div dir="rtl" lang="fa">

تست محیط بیکار سکرت اشتباه، قانون شبکه‌ی خراب، کرش هنگام بالا آمدن، و شکست مسیرهای حیاتی آشکار را خوب می‌گیرد. اما رقابت هم‌زمانی بالا، ⁨race condition⁩های ظریف، شکل‌های عجیب داده‌ی واقعی پروداکشن، و لبه‌های تأخیری وابسته به بار را معمولاً نمی‌بیند.

پس سبز شدن ⁨Smoke Tests⁩ تضمین ثبات زیر ترافیک عظیم نیست. اعتبارسنجی بیکار غافلگیری را کم می‌کند، ولی ریسک مواجهه‌ی یک‌جای همه‌ی کاربران بعد از سوییچ را پاک نمی‌کند. برای همین بعد از سوییچ مانیتورینگ جدی لازم است—و گاهی ⁨Weighted Routing⁩. حالا مکانیزم اصلی سوییچ سریع را می‌بینیم: ⁨Load Balancer⁩.

</div>
-->

---
layout: default
class: sc
section: Switching
---

<div class="sc-kicker">Traffic Switch</div>

# Traffic Switching: Load Balancers and Upstream Pools

<div class="sc-lead">Retarget the live pool in seconds — AWS Target Groups · NGINX Upstream Pools.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="90" width="160" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Users</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="210" :y1="125" :x2="280" :y2="125" color="#f4c14a" :width="2.2" flow />
    <rect x="290" y="75" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="400" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Load Balancer</text>
    <text x="400" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">retarget pool</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="520" :y1="100" :x2="600" :y2="60" color="#3a4d68" :width="2" />
    <rect x="610" y="20" width="270" height="70" rx="12" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-dasharray="5 4" />
    <text x="745" y="50" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Blue Target Group</text>
    <text x="745" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">was live · now draining</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="520" :y1="150" :x2="600" :y2="200" color="#34d399" :width="2.2" flow />
    <rect x="610" y="165" width="270" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="745" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Green Target Group</text>
    <text x="745" y="225" text-anchor="middle" fill="#34d399" style="font-size:12px" font-weight="700">new live pool · seconds</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مکانیزم اصلی سوییچ کم‌تأخیر، ⁨Load Balancer⁩ است: ترافیک را از ⁨Target Group⁩ آبی به ⁨Target Group⁩ سبز می‌برید—یا در ⁨NGINX⁩ از یک ⁨Upstream Pool⁩ به دیگری. این کار معمولاً در حد چند ثانیه است، چون تصمیم مسیریابی سمت زیرساخت شماست، نه کش کلاینت‌های پراکنده در اینترنت.

به همین دلیل برای ⁨Blue-Green Deployment⁩ معمولاً ⁨Load Balancer⁩ را به ⁨DNS⁩ ترجیح می‌دهیم وقتی سرعت و کنترل مهم است. در ⁨Kubernetes⁩ هم ایده‌ی مشابهی با به‌روزرسانی ⁨Service Selector⁩ پیاده می‌شود—اسلاید بعد دقیقاً همان یک خط تغییر را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Switching
---

<div class="sc-kicker">Kubernetes</div>

# Kubernetes Service Selector Cut-Over

<div class="sc-lead">One label change retargets Endpoints — pods behind the Service flip immediately.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem; align-items:stretch">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem 0.9rem">
    <div class="sc-chip" style="font-size:0.68rem; border-color:rgba(125,211,252,0.45); color:#bae6fd">Before · v1</div>
<pre class="mt-2" style="font-size:0.72rem; line-height:1.35; margin:0; background:rgba(7,16,24,0.6); padding:0.65rem 0.75rem; border-radius:10px; border:1px solid #2a3f5c"><code>selector:
  app: api
  version: v1</code></pre>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">After · v2</div>
<pre class="mt-2" style="font-size:0.72rem; line-height:1.35; margin:0; background:rgba(7,16,24,0.6); padding:0.65rem 0.75rem; border-radius:10px; border:1px solid #2a3f5c"><code>selector:
  app: api
  version: v2</code></pre>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Service stays stable · Endpoints refresh to Green pods · Blue Deployment remains for rollback
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨Kubernetes⁩، ⁨Blue-Green⁩ اغلب با دو ⁨Deployment⁩ جدا و یک ⁨Service⁩ پیاده می‌شود. سوییچ یعنی در ⁨service.yaml⁩ برچسب ⁨selector⁩ را از ⁨version: v1⁩ به ⁨version: v2⁩ عوض کنید. ⁨Service⁩ ثابت می‌ماند؛ ⁨Endpoints⁩ فوراً به پادهای سبز اشاره می‌کنند.

آبی را پاک نمی‌کنید—همان ⁨Deployment⁩ برای ⁨rollback⁩ می‌ماند تا اگر لازم شد، ⁨selector⁩ را برگردانید. این همان ایده‌ی ⁨Load Balancer⁩ است، فقط با زبان ⁨Service Selector⁩. حالا سوییچ ساده‌تر ولی کندتر را ببینیم: تغییر ⁨DNS⁩ و دردسر ⁨TTL⁩.

</div>
-->

---
layout: default
class: sc
section: Switching
---

<div class="sc-kicker">DNS Path</div>

# DNS Switching: Simplicity vs. Cache Latency

<div class="sc-lead">Simple across regions — but client and resolver TTL caching make cut-over slow and uneven.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="220" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="150" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">DNS record</text>
    <text x="150" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">api → Green IP</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="270" :y1="85" :x2="330" :y2="85" color="#3a4d68" :width="2" />
    <rect x="340" y="40" width="240" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Resolver cache</text>
    <text x="460" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TTL countdown…</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="590" :y1="70" :x2="660" :y2="50" color="#fb7185" :width="2" />
    <rect x="670" y="20" width="210" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="775" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Stale → still Blue</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="590" :y1="110" :x2="660" :y2="145" color="#34d399" :width="2" />
    <rect x="670" y="120" width="210" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="775" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Fresh → Green</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="175" width="680" height="65" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="215" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Clients may ignore short TTLs — cut-over is neither instant nor uniform</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سوییچ با ⁨DNS⁩ ساده است و گاهی برای جابه‌جایی در مقیاس منطقه مفید است: رکورد را به ⁨IP⁩ سبز تغییر می‌دهید. اما ⁨resolver⁩ها و حتی بعضی کلاینت‌ها پاسخ را با ⁨TTL⁩ کش می‌کنند؛ بعضی‌ها هنوز ⁨IP⁩ آبی را می‌گیرند، بعضی تازه سبز را می‌بینند.

حتی اگر ⁨TTL⁩ کوتاه بگذارید، بعضی کلاینت‌ها ممکن است آن را جدی نگیرند. نتیجه: سوییچ کند، ناهمزمان، و غیرقابل‌پیش‌بینی است—برخلاف ⁨Load Balancer⁩ که در چند ثانیه کنترل را دست شما می‌گذارد. بعد از اینکه فهمیدیم چطور سوییچ می‌کنیم، باید محیط بیکار را برای شوک ترافیک صددرصدی گرم کنیم.

</div>
-->

---
layout: default
class: sc
section: Warming
---

<div class="sc-kicker">Cold Start</div>

# The Cold Start Problem: Warming Up Green

<div class="sc-lead">A sudden 100% shift onto cold caches can stampede the database — pre-warm first.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="420" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="240" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Cold cut-over</text>
    <text x="240" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cache misses · DB query queues spike</text>
    <text x="240" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Latency cliff right after flip</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="25" width="410" height="110" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="685" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Pre-warm Green</text>
    <text x="685" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Preload caches · open DB pools</text>
    <text x="685" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Replay sample traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="160" width="640" height="75" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Warm before the router flip — idle capacity must feel “hot” under synthetic load</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر ترافیک صددرصد را یک‌باره روی سبزی بفرستید که ⁨cache⁩ سرد و استخر اتصال خالی دارد، ناگهان همه‌ی درخواست‌ها به پایگاه‌داده می‌خورند و صف کوئری بالا می‌رود—همان لبه‌ی تأخیر درست بعد از سوییچ.

پیش‌گرم کردن یعنی قبل از سوییچ ⁨cache⁩ را پر کنید، اتصالات پایگاه‌داده را باز کنید، و نمونه‌ای از ترافیک را ⁨replay⁩ کنید تا محیط بیکار زیر بار مصنوعی «داغ» شود. هدف این نیست که همه‌ی لبه‌های داده را کشف کنید؛ هدف جلوگیری از شوک شروع سرد است. حالا به درخواست‌هایی می‌رسیم که هنوز روی آبی در پروازند.

</div>
-->

---
layout: default
class: sc
section: Draining
---

<div class="sc-kicker">In-Flight Work</div>

# In-Flight Requests and Connection Draining

<div class="sc-lead">Stop new connections to Blue · let active requests finish · then mark Blue idle.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="240" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="160" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Router</text>
    <text x="160" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new → Green only</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="340" y="30" width="250" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="465" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Blue draining</text>
    <text x="465" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">⏱ finish in-flight</text>
    <text x="465" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no new accepts</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="640" y="40" width="240" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="760" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Green live</text>
    <text x="760" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">takes new traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="165" width="680" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="207" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Instant Blue shutdown drops active user transactions mid-flight</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Connection Draining⁩ یعنی ⁨Router⁩ دیگر اتصال جدید به آبی ندهد، ولی به درخواست‌های در حال اجرا فرصت بدهد تمام شوند؛ بعد آبی را بیکار اعلام کنید. برای ⁨HTTP⁩ کوتاه معمولاً چند ثانیه کافی است.

اگر آبی را فوری خاموش کنید، تراکنش‌های نیمه‌کاره‌ی کاربر قطع می‌شود—پرداخت ناتمام، آپلود شکست‌خورده، و تجربه‌ی بد. سوییچ تمیز یعنی مسیر جدید باز شود و مسیر قدیم با مهلت تخلیه بسته شود. برای اتصال‌های بلندمدت داستان سخت‌تر است؛ اسلاید بعد همان را جدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Draining
---

<div class="sc-kicker">Long-Lived Connections</div>

# Handling Long-Lived Connections

<div class="sc-lead">Short HTTP drains in seconds · WebSockets and gRPC streams need explicit timeouts and reconnect.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="400" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="240" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Short HTTP</text>
    <text x="240" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Drain window: seconds</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="480" y="35" width="400" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">WebSocket · gRPC stream</text>
    <text x="680" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Minutes / hours if left alone</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="160" width="720" height="75" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Signal timeout → clients reconnect → land on Green via the updated router</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درخواست ⁨HTTP⁩ کوتاه معمولاً در چند ثانیه تخلیه می‌شود. اما ⁨WebSocket⁩ و استریم ⁨gRPC⁩ ممکن است دقیقه یا ساعت باز بمانند؛ اگر فقط منتظر تمام‌شدن طبیعی بمانید، آبی تا ابد در حال ⁨drain⁩ می‌ماند.

راه عملی: سیاست قطع عمدی با مهلت مشخص، و کلاینتی که بعد از قطع، دوباره وصل شود و از طریق ⁨Router⁩ به‌روزشده روی سبز فرود بیاید. بدون ⁨reconnect⁩ خودکار، سوییچ برای کاربران استریم‌محور شبیه قطعی است. علاوه بر اتصال، وضعیت نشست کاربر هم نباید به حافظه‌ی محلی سرور گره بخورد.

</div>
-->

---
layout: default
class: sc
section: Sessions
---

<div class="sc-kicker">Session Continuity</div>

# Decoupling User Sessions from Server Memory

<div class="sc-lead">In-memory sessions break on switch/rollback · share external stores or validate client tokens on both fleets.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="420" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">In-memory session</text>
    <text x="240" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bound to one server / one env</text>
    <text x="240" y="125" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Switch or rollback → logout</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="30" width="410" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="685" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">External store / tokens</text>
    <text x="685" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Shared cache/DB · or client-held tokens</text>
    <text x="685" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Both fleets validate seamlessly</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="175" width="640" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="208" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Session affinity to a dying Blue box is not a blue-green strategy</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر نشست کاربر فقط در حافظه‌ی یک سرور آبی باشد، بعد از سوییچ به سبز—یا برعکس در ⁨rollback⁩—کاربر ناگهان از سیستم خارج می‌شود. راه‌حل: نشست را در ⁨cache⁩ یا پایگاه‌داده‌ی مشترک بیرونی نگه دارید، یا توکن سمت کلاینت را طوری طراحی کنید که هر دو محیط بتوانند اعتبارسنجی‌اش کنند.

⁨Session affinity⁩ به جعبه‌ای که در حال تخلیه است، استراتژی ⁨Blue-Green⁩ نیست؛ فقط مشکل را مخفی می‌کند. وضعیت کاربر باید از هویت محیط جدا باشد. حالا به بزرگ‌ترین مزیت می‌رسیم: ⁨rollback⁩ تقریباً آنی با برگرداندن ⁨Router⁩.

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">Primary Advantage</div>

# Instant Rollback: The Primary Advantage

<div class="sc-lead">Elevated Green errors → flip the router back to Blue → healthy v1 in seconds.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="280" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="180" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Green live · t+5 min</text>
    <text x="180" y="95" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Error rate ↑</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="330" :y1="80" :x2="390" :y2="80" color="#f4c14a" :width="2.2" flow />
    <rect x="400" y="35" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Router flip</text>
    <text x="500" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">back to Blue</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="610" :y1="80" :x2="670" :y2="80" color="#7dd3fc" :width="2.2" flow />
    <rect x="680" y="30" width="200" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="780" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Blue · v1</text>
    <text x="780" y="95" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="700">100% healthy</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="160" width="680" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="202" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">No rebuild · no redeploy batch · just a routing update</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تصور کنید پنج دقیقه بعد از سوییچ، نرخ خطای سبز بالا می‌رود. اگر آبی هنوز دست‌نخورده باشد، فقط ⁨Router⁩ را برمی‌گردانید و ترافیک دوباره روی ⁨v1⁩ سالم می‌نشیند—معمولاً در چند ثانیه.

اینجا خبری از کامپایل دوباره، استقرار مجدد دسته‌ای، یا منتظر ماندن برای تخلیه‌ی تدریجی ناوگان نیست؛ فقط به‌روزرسانی مسیریابی. همین سرعت، دلیل اصلی انتخاب ⁨Blue-Green Deployment⁩ برای سرویس‌های حیاتی مثل پرداخت یا ورود است. اما این تور ایمنی فقط وقتی وجود دارد که آبی را زود نابود نکنید.

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">Safety Window</div>

# The Rollback Grace Window

<div class="sc-lead">Keep Blue running and untouched until peak-traffic stability on Green is confirmed.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="180" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="130" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Cut-over</text>
    <text x="130" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Green live</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="230" :y1="90" :x2="280" :y2="90" color="#3a4d68" :width="2" />
    <rect x="290" y="40" width="340" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Grace window</text>
    <text x="460" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Blue standby · observe peak load</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="640" :y1="90" :x2="690" :y2="90" color="#3a4d68" :width="2" />
    <rect x="700" y="50" width="180" height="80" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="790" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Then recycle</text>
    <text x="790" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">tear down / reuse</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="170" width="680" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="203" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Destroying Blue immediately after flip destroys the rollback safety net</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بعد از سوییچ، آبی را فوری خاموش یا بازنویسی نکنید. یک پنجره‌ی مهلت نگه دارید تا پایداری سبز را—ترجیحاً زیر اوج بار—تأیید کنید؛ بعد برای صرفه‌جویی هزینه، آبی را جمع کنید یا برای چرخه‌ی بعد آماده کنید.

اگر آبی را همان لحظه‌ی سوییچ نابود کنید، تور ایمنی ⁨rollback⁩ از بین می‌رود و دیگر «سوییچ سریع به ⁨v1⁩» ندارید. سرعت برگشت به اندازه‌ی نگهداری محیط قبلی است. حالا به محدودیت بزرگ‌تری می‌رسیم که حتی سوییچ سریع را پیچیده می‌کند: پایگاه‌داده‌ی مشترک.

</div>
-->

---
layout: default
class: sc
section: Shared DB
---

<div class="sc-kicker">Shared State</div>

# The Shared Database Reality

<div class="sc-lead">Typical apps do not run two live production databases — Blue and Green share one.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="280" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="200" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Blue · v1</text>
    <text x="200" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">app fleet</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="580" y="30" width="280" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="720" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Green · v2</text>
    <text x="720" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">app fleet</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="135" :x2="460" :y2="185" color="#a5b4fc" :width="2.2" />
    <ScArrow :x1="720" :y1="135" :x2="460" :y2="185" color="#a5b4fc" :width="2.2" />
    <rect x="300" y="185" width="320" height="60" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="222" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shared relational database</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در بیشتر برنامه‌های واقعی، آبی و سبز دو پایگاه‌داده‌ی تولید جدا و هم‌زمان همگام ندارند. نگه داشتن دو پایگاه زنده‌ی پروداکشن در همگام‌سازی دائمی عملاً دشوار و پرریسک است؛ بنابراین هر دو ناوگان به همان پایگاه رابطه‌ای مشترک وصل می‌شوند.

یعنی وضعیت مشترک—نه فقط کد—مرز واقعی ⁨rollback⁩ را تعیین می‌کند. برگرداندن ترافیک اپلیکیشن، تغییرات پایگاه‌داده یا داده‌ی تازه‌ی نوشته‌شده توسط سبز را برنمی‌گرداند. اسلاید بعد نشان می‌دهد چرا تغییر اسکیمای خام، کل ایده‌ی سوییچ امن را می‌شکند.

</div>
-->

---
layout: default
class: sc
section: Shared DB
---

<div class="sc-kicker">Schema Hazard</div>

# Why Naive Schema Migrations Break Blue-Green

<div class="sc-lead">Rolling back app traffic does not roll back database changes — or Green’s new writes.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="25" width="410" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="245" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Rename before cut-over</text>
    <text x="245" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">name → full_name while Blue still live</text>
    <text x="245" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Blue v1 queries fail immediately</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="480" y="25" width="400" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Rename after cut-over only</text>
    <text x="680" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rollback needs Blue to read full_name</text>
    <text x="680" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Blue cannot — rollback breaks</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="150" width="680" height="85" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Breaking schema changes are incompatible with a safe Blue standby</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Shared DB makes backward-compatible migrations non-negotiable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ستون ⁨name⁩ را به ⁨full_name⁩ تغییر نام می‌دهید. اگر قبل از سوییچ این کار را بکنید، آبیِ هنوز زنده که ⁨name⁩ می‌خواند فوراً می‌شکند. اگر فقط بعد از سوییچ تغییر دهید، ⁨rollback⁩ به آبی ممکن نیست چون آبی ⁨full_name⁩ را نمی‌شناسد.

پیام روشن است: تغییر اسکیمای شکننده با ایده‌ی «آبیِ سالم برای برگشت سریع» سازگار نیست. برگرداندن کد، اسکیما و داده‌ی جدید سبز را عقب نمی‌کشد. راه‌حل استاندارد همان الگوی ⁨Expand and Contract⁩ است که قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Shared DB
---

<div class="sc-kicker">Expand and Contract</div>

# Expand and Contract for Blue-Green Compatibility

<div class="sc-lead">Both fleets must safely read and write during cut-over — and during a possible rollback.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · Add</text>
    <text x="90" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">full_name keep name</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="175" :y1="75" :x2="195" :y2="75" color="#3a4d68" :width="2" />
    <rect x="200" y="40" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="275" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · Dual-write</text>
    <text x="275" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">both columns</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="355" :y1="75" :x2="375" :y2="75" color="#3a4d68" :width="2" />
    <rect x="380" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="455" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · Backfill</text>
    <text x="455" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">existing rows</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="535" :y1="75" :x2="555" :y2="75" color="#3a4d68" :width="2" />
    <rect x="560" y="40" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="640" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">4 · Read new</text>
    <text x="640" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">switch to full_name</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="725" :y1="75" :x2="745" :y2="75" color="#3a4d68" :width="2" />
    <rect x="750" y="40" width="155" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="827" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">5 · Drop old</text>
    <text x="827" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">later release</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="145" width="640" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Expand first · contract only when v1 is gone</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">During the blue-green window, both versions must coexist on one schema</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی ⁨Expand and Contract⁩ برای ⁨name⁩ به ⁨full_name⁩ این‌طور پیش می‌رود: اول ستون جدید را اضافه کنید و قدیم را نگه دارید؛ دوگانه بنویسید؛ ردیف‌های قدیمی را ⁨backfill⁩ کنید؛ خواندن را به ⁨full_name⁩ منتقل کنید؛ و حذف ⁨name⁩ را به انتشار بعدی موکول کنید—وقتی دیگر به آبیِ ⁨v1⁩ نیاز ندارید.

در پنجره‌ی ⁨Blue-Green⁩ هر دو نسخه باید روی یک اسکیما هم‌زیست باشند. انبساط اول می‌آید؛ انقباض فقط وقتی که نسخه‌ی قدیم واقعاً رفته باشد. همین منطق برای منابع اشتراکی دیگر هم لازم است—به‌ویژه ⁨worker⁩ها و صف‌ها.

</div>
-->

---
layout: default
class: sc
section: Workers
---

<div class="sc-kicker">Shared Resources</div>

# Background Workers, Queues, and Cron Jobs

<div class="sc-lead">Never run duplicate jobs in both fleets — workers belong only to the live environment.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="420" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="240" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Dual workers · bad</text>
    <text x="240" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Blue + Green both consume / cron</text>
    <text x="240" y="115" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Duplicate midnight emails</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="25" width="410" height="110" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="685" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Active / passive · good</text>
    <text x="685" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Workers only in the live env</text>
    <text x="685" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Flip workers with the router</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="160" width="720" height="75" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="205" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Queue message formats must stay backward compatible across both versions</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر ⁨worker⁩های پس‌زمینه، مصرف‌کننده‌های صف، یا ⁨cron⁩ نیمه‌شب هم‌زمان در آبی و سبز فعال باشند، کار تکراری می‌سازید—مثلاً دو بار ایمیل نیمه‌شب. الگوی درست: کارگران فقط در محیط زنده اجرا شوند و همراه سوییچ ترافیک، فعال/غیرفعال شوند.

فرمت پیام صف هم باید بین دو نسخه سازگار روبه‌عقب بماند؛ وگرنه مصرف‌کننده‌ی قدیم یا جدید پیام را نمی‌فهمد. منابع اشتراکی فقط پایگاه‌داده نیستند—هر چیزی که اثر جانبی یک‌بارمصرف دارد باید با سوییچ هماهنگ شود. حالا هزینه‌ی نگه‌داشتن آن دوقلوی ظرفیت را حساب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Cost
---

<div class="sc-kicker">Economics</div>

# The Infrastructure Cost Trade-Off

<div class="sc-lead">Roughly 2× capacity during the rollout window — constrain it with on-demand IaC.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:28%">Phase</th>
      <th style="width:36%">Capacity</th>
      <th style="width:36%">Relative cost</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#bae6fd">Steady state</td>
      <td>One live fleet</td>
      <td>1×</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fde68a">Release window</td>
      <td>Blue + Green twin</td>
      <td style="color:#fde68a">≈ 2×</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#a7f3d0">Post-cleanup</td>
      <td>Recycle idle env</td>
      <td>Back to 1×</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Provision on demand with IaC — avoid permanent twin spend and configuration drift
</div>

<!--
<div dir="rtl" lang="fa">

در حالت پایدار تقریباً یک برابر هزینه دارید. در پنجره‌ی انتشار، آبی به‌علاوه‌ی سبز یعنی حدود دو برابر ظرفیت و هزینه. بعد از پاک‌سازی محیط بیکار، دوباره به یک برابر برمی‌گردید.

برای مهار هزینه، محیط دوم را دائمی روشن نگذارید: با ⁨IaC⁩ به‌صورت ⁨on-demand⁩ بالا بیاورید و بعد از پنجره‌ی اطمینان جمع کنید. اتوماسیون زیرساخت ضمناً از ⁨drift⁩ پیکربندی بین دو محیط جلوگیری می‌کند—چون اگر دوقلوها واقعاً یکسان نباشند، تست بیکار بی‌معنی می‌شود. هنوز یک ریسک عملیاتی بزرگ مانده: مواجهه‌ی هم‌زمان همه‌ی کاربران.

</div>
-->

---
layout: default
class: sc
section: Risk
---

<div class="sc-kicker">Blast Radius</div>

# Mitigating All-at-Once Risk with Weighted Routing

<div class="sc-lead">Classic blue-green flips everyone at once — layer Weighted Routing for a safer ramp.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="140" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">5% Green</text>
    <text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="250" :y1="85" :x2="290" :y2="85" color="#3a4d68" :width="2" />
    <rect x="300" y="40" width="200" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="400" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">25% Green</text>
    <text x="400" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">observe</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="510" :y1="85" :x2="550" :y2="85" color="#3a4d68" :width="2" />
    <rect x="560" y="40" width="200" height="90" rx="14" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="2" />
    <text x="660" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">100% Green</text>
    <text x="660" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full cut-over</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="160" width="680" height="70" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="202" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Keep full Blue capacity warm for instant weighted rollback at any step</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Blue-Green⁩ کلاسیک همه‌ی کاربران را یک‌جا جابه‌جا می‌کند؛ ⁨rollback⁩ سریع است، ولی شعاع آسیب اولیه‌ی سوییچ هم بزرگ است. با لایه‌کردن ⁨Weighted Routing⁩—مثلاً پنج درصد، بعد بیست‌وپنج، بعد صد—می‌توانید مثل ⁨canary⁩ پیش بروید و هنوز ظرفیت کامل آبی را برای برگشت آنی نگه دارید.

این ترکیب ریسک مواجهه‌ی یک‌جا را کم می‌کند، بدون اینکه ایده‌ی دوقلوی آماده را دور بیندازید. ⁨Blue-Green⁩ به‌تنهایی ریسک انتشار را صفر نمی‌کند؛ سرعت برگشت می‌دهد، نه ایمنی مطلق. حالا جمع می‌کنیم کِی این استراتژی مناسب است و کِی نه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision Guide</div>

# When to Use (and When to Avoid) Blue-Green

<div class="sc-lead">Match the strategy to rollback speed needs, budget, state locality, and schema constraints.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.72rem">Good fit</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Critical payments / login paths</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Rollback speed outweighs twin cost</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Automated env spin-up via IaC</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Compatible shared-state changes</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Poor fit</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; color:#eaf0f8">Tight infrastructure budget</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">State tied to local disks</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Non-expandable breaking DB changes</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; color:#eaf0f8">Prefer gradual coexistence → rolling</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Blue-Green⁩ وقتی خوب می‌نشیند که مسیرهای حیاتی مثل پرداخت یا ورود دارید، سرعت ⁨rollback⁩ از هزینه‌ی دوقلو مهم‌تر است، ساخت محیط با ⁨IaC⁩ خودکار است، و تغییرات وضعیت مشترک سازگارند.

اگر بودجه‌ی زیرساخت تنگ است، وضعیت به دیسک محلی گره خورده، یا مجبورید اسکیمای شکننده‌ی غیرقابل‌گسترش بدهید، انتخاب ضعیفی است. اگر می‌خواهید نسخه‌ها تدریجی هم‌زیست شوند و ظرفیت اضافه نخواهید، ⁨Rolling⁩ اغلب منطقی‌تر است. استراتژی را با نیاز برگشت و محدودیت وضعیت انتخاب کنید، نه با مد روز. اسلاید آخر نقشه‌ی معماری را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Blue-Green Architecture Blueprint

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">1 · Twin identical fleets</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Deploy only to the idle env — never mutate live</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">2 · Instant router cut-over</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Prefer LB / selector over DNS TTL lag</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">3 · Warm + smoke before flip</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Idle tests help — load still surprises</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.65rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">4 · External sessions · shared DB</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Expand-and-contract · compatible queues</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.7rem 0.9rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">5 · On-demand IaC · optional weights</div>
  <div class="sc-card-sub mt-1" style="font-size:0.8rem">Pay ~2× only in the window · keep Blue for rollback · ramp 5% → 25% → 100% when blast radius matters</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی نقشه‌ی ⁨Blue-Green⁩: دو ناوگان یکسان؛ استقرار فقط روی بیکار؛ سوییچ سریع با ⁨Router⁩ یا ⁨Load Balancer⁩ یا ⁨Service Selector⁩، نه اتکای کور به ⁨DNS⁩؛ گرم‌کردن و ⁨Smoke Tests⁩ قبل از سوییچ؛ نشست بیرونی و اسکیمای سازگار با ⁨Expand and Contract⁩؛ کارگران فقط روی محیط زنده؛ و هزینه‌ی تقریبی دو برابر فقط در پنجره‌ی انتشار با ⁨IaC⁩.

به خاطر بسپارید: برگشت ترافیک سریع است، ولی تغییرات پایگاه‌داده و داده‌ی جدید سبز را عقب نمی‌کشد؛ و بدون ⁨Weighted Routing⁩ همه‌ی کاربران یک‌جا جابه‌جا می‌شوند. ممنون که همراه بودید؛ تجربه‌ی ⁨cut-over⁩ و تله‌های اسکیمای مشترکتان را در نظرات بنویسید.

</div>
-->
