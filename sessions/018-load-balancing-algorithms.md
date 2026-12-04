---
theme: default
title: Load Balancing Algorithms
info: |
  Load Balancing Algorithms — System Design Fundamentals, Session 18.
  A Persian-narrated educational video covering how a load balancer chooses the
  next server: static vs dynamic algorithms, signal visibility by layer, round
  robin and weighted variants, random, least connections and least requests,
  slow start, response time, power of two choices, hash-based and consistent
  routing, locality-aware and adaptive policies, and how to choose and combine them.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Load Balancing Algorithms
  ogDescription: How a load balancer chooses the next server
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 18</div>
<h1 style="font-size: 3.05rem; line-height: 1.02">Load Balancing Algorithms</h1>
<div class="mt-4 text-xl muted leading-snug">How a load balancer chooses the next server</div>
<div class="sc-chips mt-6">
<span class="sc-chip teal">Static</span>
<span class="sc-chip gold">Dynamic</span>
<span class="sc-chip">Affinity</span>
<span class="sc-chip good">Locality</span>
<span class="sc-chip">Adaptive</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="55" :y="90" :scale="0.6" label="Clients" :labelSize="12" />
<ScGlyph kind="user" :x="55" :y="175" :scale="0.6" labelPos="none" />
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="90" :y1="95" :x2="175" :y2="135" color="#5eead4" :width="2.3" flow />
<ScArrow :x1="90" :y1="165" :x2="175" :y2="145" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="220" :y="140" :scale="0.85" state="ok" label="Load Balancer" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.45s">
<ScArrow :x1="265" :y1="115" :x2="345" :y2="55" color="#3a4d68" :width="2" />
<ScArrow :x1="265" :y1="140" :x2="345" :y2="140" color="#f4c14a" :width="2.8" flow />
<ScArrow :x1="265" :y1="165" :x2="345" :y2="225" color="#3a4d68" :width="2" />
<ScGlyph kind="app" :x="395" :y="55" :scale="0.58" state="dim" label="Server A" :labelSize="12" />
<ScGlyph kind="app" :x="395" :y="140" :scale="0.62" label="Server B" :labelSize="12" />
<ScGlyph kind="app" :x="395" :y="225" :scale="0.58" state="dim" label="Server C" :labelSize="12" />
<text x="320" y="120" fill="#fde68a" style="font-size: 11px" font-weight="700">chosen path</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی هجدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Load Balancing Algorithms⁩ هست: قوانینی که مشخص می‌کنن هر درخواست باید بره سراغ کدوم سرور.

هر درخواستی که به ⁨Load Balancer⁩ می‌رسه باید به یکی از سرورهای پشت صحنه هدایت بشه. سؤال مرکزی اینه: این انتخاب با چه قانونی انجام می‌شه؟ فقط اسم یک الگوریتم کافی نیست؛ باید بدونیم هر قانون چه فرضی داره، چه سیگنالی می‌بینه، و کجا ممکنه اشتباه کنه.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، الگوریتم‌های ⁨Static⁩ و ⁨Dynamic⁩ رو مقایسه می‌کنیم، بعد می‌رسیم به ⁨Affinity⁩، ⁨Locality⁩، و سیاست‌های ⁨Adaptive⁩. بیایید از خودِ تصمیم مسیریابی شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Routing Decision</div>

# The Decision Behind Every Request

<div class="sc-lead formula" style="font-size: 1.45rem; margin-bottom: 0.55rem">Request + Available Signals → Routing Decision</div>

<svg viewBox="0 0 920 210" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="65" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="95" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800">Request</text>
<text x="95" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">incoming work</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="170" :y1="110" :x2="250" :y2="110" color="#5eead4" :width="2.4" flow />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="250" y="50" width="250" height="120" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2.2" />
<text x="375" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Decision</text>
<text x="375" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">pick next backend</text>
<text x="375" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">uses visible signals</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="250" y="4" width="250" height="34" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="375" y="26" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Health · Connections · Latency · Key · Locality · Load</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="500" :y1="85" :x2="580" :y2="45" color="#a5b4fc" :width="2" />
<ScArrow :x1="500" :y1="110" :x2="580" :y2="110" color="#f4c14a" :width="2.6" flow />
<ScArrow :x1="500" :y1="135" :x2="580" :y2="175" color="#a5b4fc" :width="2" />
<rect x="590" y="20" width="140" height="48" rx="12" fill="rgba(21,35,56,0.92)" stroke="#3a4d68" stroke-width="1.8" />
<text x="660" y="49" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">Server A</text>
<rect x="590" y="87" width="140" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="660" y="116" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Server B</text>
<rect x="590" y="154" width="140" height="48" rx="12" fill="rgba(21,35,56,0.92)" stroke="#3a4d68" stroke-width="1.8" />
<text x="660" y="183" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">Server C</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.65rem 0.85rem"><div style="font-size: 1.05rem; font-weight: 600; color: var(--sc-ink)">Which server can accept traffic?</div></div>
<div class="sc-card" style="padding: 0.65rem 0.85rem"><div style="font-size: 1.05rem; font-weight: 600; color: var(--sc-ink)">Which server should receive this request?</div></div>
<div class="sc-card" style="padding: 0.65rem 0.85rem"><div style="font-size: 1.05rem; font-weight: 600; color: var(--sc-ink)">What does the balancer actually know?</div></div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip gold">An algorithm is only as useful as its inputs.</span>
</div>

<!--
<div dir="rtl">

انتخاب سرور فقط نوشتن یک اسم یا یک فرمول نیست. هر درخواست همراه با سیگنال‌هایی که لایه‌ی متعادل‌کننده واقعاً می‌بینه وارد یک تصمیم مسیریابی می‌شه.

سه سؤال مهم پشت این تصمیم هست: کدوم سرور اصلاً می‌تونه ترافیک بگیره؟ کدوم سرور باید این درخواست خاص رو بگیره؟ و ⁨Load Balancer⁩ واقعاً چه چیزی رو می‌دونه؟

بهترین الگوریتم با نوع ⁨workload⁩ و معماری سیستم عوض می‌شه. الگوریتم فقط به اندازه‌ی ورودی‌هاش مفیده. حالا اولین تقسیم‌بندی بزرگ رو می‌بینیم: ⁨Static⁩ در برابر ⁨Dynamic⁩.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">Algorithm Families</div>

# Static vs. Dynamic Algorithms

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(94,234,212,0.4); padding: 1rem 1.15rem">
<div class="sc-chip teal" style="font-size: 0.8rem">Static</div>
<div class="sc-card-title mt-2" style="font-size: 1.55rem; color: #99f6e4">Fixed selection rule</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Minimal state and overhead</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Does not react to live load</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Examples: Round Robin, Random</li>
</ul>
<svg viewBox="0 0 320 84" class="sc-svg mt-2">
<defs>
<marker id="arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<circle cx="60" cy="40" r="18" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
<text x="60" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">A</text>
<circle cx="160" cy="40" r="18" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
<text x="160" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">B</text>
<circle cx="260" cy="40" r="18" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
<text x="260" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">C</text>
<path d="M82 33 Q110 8 138 33" fill="none" stroke="#5eead4" stroke-width="2" marker-end="url(#arr)" />
<path d="M182 33 Q210 8 238 33" fill="none" stroke="#5eead4" stroke-width="2" marker-end="url(#arr)" />
<path d="M242 53 Q160 78 78 53" fill="none" stroke="#5eead4" stroke-width="2" stroke-dasharray="4 3" />
</svg>
</div>

<div class="sc-card sc-in" style="--d:.22s; border-color: rgba(244,193,74,0.4); padding: 1rem 1.15rem">
<div class="sc-chip gold" style="font-size: 0.8rem">Dynamic</div>
<div class="sc-card-title mt-2" style="font-size: 1.55rem; color: #fde68a">Uses current server state</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Adapts to changing conditions</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Requires metrics and bookkeeping</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Examples: Least Requests, Response Time</li>
</ul>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="12" width="80" height="48" rx="10" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="60" y="32" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">A</text>
<text x="60" y="48" text-anchor="middle" fill="#f87171" style="font-size: 10px" font-weight="700">busy</text>
<rect x="120" y="12" width="80" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="160" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">B</text>
<text x="160" y="48" text-anchor="middle" fill="#34d399" style="font-size: 10px" font-weight="700">light</text>
<rect x="220" y="12" width="80" height="48" rx="10" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="260" y="32" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">C</text>
<text x="260" y="48" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" font-weight="700">ok</text>
</svg>
</div>
</div>

<div class="sc-chips mt-4 justify-center">
<span class="sc-chip">Simplicity vs. adaptability</span>
</div>

<!--
<div dir="rtl">

اولین مرز مهم بین الگوریتم‌های ⁨Static⁩ و ⁨Dynamic⁩ هست. الگوریتم ⁨Static⁩ از یک قانون ازپیش‌تعیین‌شده پیروی می‌کنه و به بار زنده‌ی سرور نگاه نمی‌کنه؛ معمولاً ساده‌ست و ⁨state⁩ کمی داره. مثال‌هاش ⁨Round Robin⁩ و ⁨Random⁩ هستن.

الگوریتم ⁨Dynamic⁩ وضعیت فعلی سرورها رو بررسی می‌کنه و سعی می‌کنه خودش رو با شرایط متغیر وفق بده؛ اما برای این کار به متریک و حساب‌وکتاب نیاز داره. مثال‌هاش ⁨Least Requests⁩ و انتخاب بر اساس ⁨Response Time⁩ هستن.

نکته‌ی کلیدی: ⁨Dynamic⁩ بودن به‌تنهایی به‌معنی درست بودن نیست. اندازه‌گیری ممکنه ناقص یا کهنه باشه. برای فهمیدن اینکه هر الگوریتم اصلاً چه چیزی رو می‌تونه ببینه، باید لایه‌ی متعادل‌سازی رو بررسی کنیم.

</div>
-->

---
layout: default
class: sc
section: Signals
---

<div class="sc-kicker">Visible Inputs</div>

# The Algorithm Can Only Use What It Can See

<div class="flex flex-col gap-2 mt-2">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.95rem; border-color: rgba(125,211,252,0.35)">
<div class="flex items-center gap-4">
<div style="min-width: 9.5rem; font-weight: 800; color: #7dd3fc; font-size: 1.15rem">DNS</div>
<div style="flex:1">
<div style="font-size: 0.95rem; color: #a7f3d0; font-weight: 600">Sees: Resolver location, weights, health</div>
<div style="font-size: 0.9rem; color: #93a6bd; margin-top: 0.15rem">Misses: Active requests, exact path, request cost</div>
</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.16s; padding: 0.55rem 0.95rem; border-color: rgba(94,234,212,0.35)">
<div class="flex items-center gap-4">
<div style="min-width: 9.5rem; font-weight: 800; color: #5eead4; font-size: 1.15rem">Layer 4</div>
<div style="flex:1">
<div style="font-size: 0.95rem; color: #a7f3d0; font-weight: 600">Sees: IP, port, protocol, connections</div>
<div style="font-size: 0.9rem; color: #93a6bd; margin-top: 0.15rem">Misses: HTTP path, headers, tenant, method</div>
</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.24s; padding: 0.55rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="flex items-center gap-4">
<div style="min-width: 9.5rem; font-weight: 800; color: #f4c14a; font-size: 1.15rem">Layer 7</div>
<div style="flex:1">
<div style="font-size: 0.95rem; color: #a7f3d0; font-weight: 600">Sees: HTTP/gRPC details, active requests, backend latency</div>
<div style="font-size: 0.9rem; color: #93a6bd; margin-top: 0.15rem">Misses: Full business cost unless provided</div>
</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.32s; padding: 0.55rem 0.95rem; border-color: rgba(251,113,133,0.4)">
<div class="flex items-center gap-4">
<div style="min-width: 9.5rem; font-weight: 800; color: #fb7185; font-size: 1.05rem">Application Gateway</div>
<div style="flex:1">
<div style="font-size: 0.95rem; color: #a7f3d0; font-weight: 600">Sees: Tenant, model, queue depth, auth context, custom cost</div>
<div style="font-size: 0.9rem; color: #fde68a; margin-top: 0.15rem">Trade-off: More context, more complexity</div>
</div>
</div>
</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip gold">Signal quality defines algorithm quality.</span>
</div>

<!--
<div dir="rtl">

الگوریتم فقط از چیزهایی استفاده می‌کنه که لایه‌اش واقعاً می‌بینه. در ⁨DNS⁩ معمولاً موقعیت ⁨resolver⁩، وزن‌ها و سلامت دیده می‌شه؛ اما درخواست‌های فعال، مسیر دقیق، یا هزینه‌ی واقعی درخواست دیده نمی‌شه.

در ⁨Layer 4⁩، ⁨IP⁩، پورت، پروتکل و اتصالات قابل مشاهده‌ان؛ ولی مسیر ⁨HTTP⁩، هدرها، ⁨tenant⁩ یا متد دیده نمی‌شن. در ⁨Layer 7⁩ جزئیات ⁨HTTP/gRPC⁩، درخواست‌های فعال و تأخیر بک‌اند دیده می‌شه، اما هزینه‌ی کامل کسب‌وکاری مگر اینکه صریحاً داده بشه.

در ⁨Application Gateway⁩ زمینه غنی‌تری مثل ⁨tenant⁩، مدل، عمق صف و هزینه‌ی سفارشی دیده می‌شه؛ در عوض پیچیدگی بیشتر می‌شه. ⁨Least Connections⁩ فقط وقتی معنی‌داره که تعداد اتصال نماینده‌ی کار واقعی باشه، و مسیریابی مبتنی بر تأخیر فقط وقتی کمک می‌کنه که تأخیر اخیر آینده‌ی نزدیک را پیش‌بینی کند. هیچ الگوریتمی جای ⁨health check⁩، ⁨timeout⁩ خوب، یا ظرفیت کافی را نمی‌گیرد. حالا از ساده‌ترین قانون شروع می‌کنیم: ⁨Round Robin⁩.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Static · Round Robin</div>

# Round Robin: Equal Turns

<div class="sc-lead">Pick the next healthy server in order.</div>

<div class="sc-grid-2 mt-1" style="grid-template-columns: 1.15fr 1fr; gap: 1rem">
<div>
<svg viewBox="0 0 480 210" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="lb" :x="70" :y="105" :scale="0.7" label="LB" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="110" :y1="80" :x2="200" :y2="40" color="#5eead4" :width="2.2" flow label="1,4" :ly="-14" :labelSize="12" />
<ScArrow :x1="115" :y1="105" :x2="200" :y2="105" color="#f4c14a" :width="2.2" flow label="2,5" :ly="-14" :labelSize="12" />
<ScArrow :x1="110" :y1="130" :x2="200" :y2="170" color="#a5b4fc" :width="2.2" flow label="3,6" :ly="16" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.35s">
<ScGlyph kind="app" :x="255" :y="40" :scale="0.62" label="A" :labelSize="14" />
<ScGlyph kind="app" :x="255" :y="105" :scale="0.62" label="B" :labelSize="14" />
<ScGlyph kind="app" :x="255" :y="170" :scale="0.62" label="C" :labelSize="14" />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="330" y="55" width="140" height="100" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="400" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700" letter-spacing="1">REQUESTS</text>
<text x="400" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700" class="sc-mono">1 2 3 4 5 6</text>
<text x="400" y="138" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800" class="sc-mono">A B C A B C</text>
</g>
</svg>
</div>
<div class="flex flex-col gap-3">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Implementation idea</div>
<div class="formula mt-2" style="font-size: 1.05rem; color: #99f6e4">index = (index + 1) % servers.length</div>
</div>
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Works well when</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.45">
<div>Instances have similar capacity</div>
<div class="mt-1">Requests require similar work</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Round Robin⁩ یعنی نوبت‌به‌نوبت: درخواست بعدی می‌ره به سرور سالم بعدی در ترتیب. فهمیدنش و پیاده‌سازیش ساده‌ست؛ ایده‌ی پیاده‌سازی‌اش هم تقریباً همین یک خط است: ایندکس را یکی زیاد کن و به پیمانه‌ی تعداد سرورها بگیر.

در محیط واقعی، این چرخش باید روی بک‌اندهایی انجام بشه که سالم و آماده‌ی دریافت ترافیک هستن؛ نه روی هر ماشینی که فقط در لیست آمده.

وقتی ظرفیت نمونه‌ها شبیه هم باشه و درخواست‌ها تقریباً کار مشابهی بخواهند، تعداد مساوی درخواست می‌تونه تقریب معقولی از بار مساوی باشه. اما این فرض همیشه درست نیست—اسلاید بعدی دقیقاً همین نقطه ضعف را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Round Robin Limits</div>

# Equal Requests ≠ Equal Work

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Uneven request cost</div>
<div class="mt-2 flex gap-2 flex-wrap">
<span class="sc-chip teal" style="font-size: 0.85rem">Fast: 10 ms</span>
<span class="sc-chip" style="font-size: 0.85rem; border-color: rgba(248,113,113,0.45); color: #fecaca">Report: 5 s</span>
</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-3">
<rect x="20" y="20" width="110" height="80" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
<text x="75" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">A</text>
<text x="75" y="72" text-anchor="middle" fill="#f87171" style="font-size: 11px" font-weight="700">reports queued</text>
<rect x="145" y="20" width="110" height="80" rx="12" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="200" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">B</text>
<text x="200" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">normal share</text>
<rect x="270" y="20" width="110" height="80" rx="12" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="325" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">C</text>
<text x="325" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">normal share</text>
</svg>
<div class="mt-2" style="font-size: 0.95rem; color: #d5e0ee; font-weight: 600">Server A receives several reports but still gets its normal share.</div>
</div>

<div class="sc-card sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Heterogeneous capacity</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<rect x="30" y="20" width="100" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
<text x="80" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">A</text>
<text x="80" y="78" text-anchor="middle" fill="#5eead4" style="font-size: 13px" font-weight="700">16 CPU</text>
<text x="80" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">⅓ traffic</text>
<rect x="150" y="45" width="100" height="75" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
<text x="200" y="72" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">B</text>
<text x="200" y="92" text-anchor="middle" fill="#f87171" style="font-size: 12px" font-weight="700">4 CPU</text>
<text x="200" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">⅓ traffic</text>
<rect x="270" y="45" width="100" height="75" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
<text x="320" y="72" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">C</text>
<text x="320" y="92" text-anchor="middle" fill="#f87171" style="font-size: 12px" font-weight="700">4 CPU</text>
<text x="320" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">⅓ traffic</text>
</svg>
<div class="mt-1" style="font-size: 0.95rem; color: #d5e0ee; font-weight: 600">Equal one-third split underuses A.</div>
</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip" style="border-color: rgba(248,113,113,0.45); color: #fecaca">Round robin balances counts, not cost or capacity.</span>
</div>

<!--
<div dir="rtl">

اینجا دو شکست مهم ⁨Round Robin⁩ را می‌بینیم. اول: هزینه‌ی نابرابر درخواست‌ها. یک درخواست سریع ممکن است ۱۰ میلی‌ثانیه طول بکشد، و یک گزارش ۵ ثانیه. اگر سرور A چند گزارش بگیرد، هنوز سهم عادی‌اش از درخواست‌ها را دریافت می‌کند—در حالی که صف کارش سنگین شده.

دوم: ظرفیت ناهمگن. سرور A شانزده هسته‌ی ⁨CPU⁩ دارد و B و C هر کدام چهار هسته. تقسیم یک‌سومی ترافیک، A را کم‌استفاده می‌گذارد و B و C را بیش از ظرفیت تحت فشار می‌گذارد.

پس الگوریتم ممکن است از نظر تعداد درخواست‌ها عادلانه به نظر برسد، اما توزیع کار واقعی ناعادلانه باشد. ⁨Round Robin⁩ شمارش را متعادل می‌کند، نه هزینه یا ظرفیت را. راه‌حل بعدی برای ظرفیت متفاوت، وزن‌دهی است.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Static · Weighted</div>

# Weighted Round Robin

<div class="sc-lead">Configured share based on expected capacity or rollout intent.</div>

<div class="sc-grid-2 mt-2" style="grid-template-columns: 1.2fr 1fr; gap: 1rem">
<div>
<svg viewBox="0 0 500 200" class="sc-svg">
<rect x="20" y="40" width="220" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2.2" />
<text x="130" y="85" text-anchor="middle" fill="#99f6e4" style="font-size: 28px" font-weight="800">A</text>
<text x="130" y="115" text-anchor="middle" fill="#5eead4" style="font-size: 16px" font-weight="700">weight 4</text>
<text x="130" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">4/6 share</text>
<rect x="260" y="55" width="100" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="310" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size: 22px" font-weight="800">B</text>
<text x="310" y="120" text-anchor="middle" fill="#a5b4fc" style="font-size: 13px" font-weight="700">weight 1</text>
<rect x="380" y="55" width="100" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="430" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size: 22px" font-weight="800">C</text>
<text x="430" y="120" text-anchor="middle" fill="#a5b4fc" style="font-size: 13px" font-weight="700">weight 1</text>
</svg>
<div class="sc-card mt-2" style="padding: 0.7rem 0.9rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Six-request sequence idea</div>
<div class="formula mt-2" style="font-size: 1.15rem; color: #eaf0f8">A gets four turns · B one · C one</div>
</div>
</div>
<div class="flex flex-col gap-3">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Expected share</div>
<div class="mt-2 formula" style="font-size: 1.2rem; color: #fde68a">A 4/6 · B 1/6 · C 1/6</div>
</div>
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Uses</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.5">
<div>Heterogeneous server capacity</div>
<div>Canary traffic</div>
<div>Gradual regional ramp-up</div>
</div>
</div>
<div class="sc-chip" style="align-self: flex-start">Fixed weights, not live load</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Weighted Round Robin⁩ مشکل ظرفیت ناهمگن را با وزن‌های پیکربندی‌شده حل می‌کند. اگر A وزن ۴ داشته باشد و B و C وزن ۱، در بلندمدت تقریباً چهار ششم ترافیک به A می‌رسد.

وزن‌ها فقط برای ظرفیت سخت‌افزاری نیستند. برای ⁨canary⁩، یا افزایش تدریجی ترافیک در یک منطقه هم استفاده می‌شوند: عمداً سهم کمی از ترافیک را به یک مسیر جدید می‌دهید.

نکته‌ی مهم: این وزن‌ها ثابت‌اند، نه بار زنده. مگر اینکه یک سیستم بیرونی آن‌ها را به‌روز کند، الگوریتم به کند شدن یا شلوغ شدن آنی یک سرور واکنش نشان نمی‌دهد. حالا می‌بینیم همان نسبت چطور می‌تواند نرم‌تر توزیع شود.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Static · Smooth Weighted</div>

# Smooth Weighted Round Robin

<div class="sc-lead">Same long-term ratio, fewer short-term bursts.</div>

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card" style="padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Burst-like · weights 4:1:1</div>
<div class="mt-3 flex gap-2 flex-wrap">
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">B</span>
<span class="sc-chip" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">C</span>
</div>
<div class="formula mt-2" style="font-size: 0.95rem; color: #93a6bd">A  A  A  A  B  C</div>
</div>
<div class="sc-card good" style="padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Smoothed · weights 4:1:1</div>
<div class="mt-3 flex gap-2 flex-wrap">
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">B</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
<span class="sc-chip" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">C</span>
<span class="sc-chip teal" style="font-size: 1rem; min-width: 2.4rem; justify-content: center">A</span>
</div>
<div class="formula mt-2" style="font-size: 0.95rem; color: #a7f3d0">A  A  B  A  C  A</div>
</div>
</div>

<div class="sc-card mt-3" style="padding: 0.85rem 1.1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Algorithm sketch</div>
<ol class="mt-2" style="margin: 0; padding-left: 1.2rem; font-size: 1.1rem; font-weight: 600; line-height: 1.55; color: var(--sc-ink)">
<li>Add each server’s weight to its score</li>
<li>Pick the highest score</li>
<li>Subtract total weight from the winner</li>
</ol>
</div>

<!--
<div dir="rtl">

حتی وقتی نسبت بلندمدت درست باشد، زمان‌بندی وزن‌دار معمولی می‌تواند چند درخواست پشت‌سرهم به یک سرور بفرستد: مثل ⁨A A A A B C⁩.

⁨Smooth Weighted Round Robin⁩ با یک امتیاز جاری کار می‌کند: به امتیاز هر سرور وزنش را اضافه می‌کنید، بالاترین امتیاز را انتخاب می‌کنید، و وزن کل را از برنده‌ها کم می‌کنید. نتیجه برای همان نسبت ۴:۱:۱ می‌تواند چیزی شبیه ⁨A A B A C A⁩ باشد.

نسبت بلندمدت یکی است، اما انفجارهای کوتاه‌مدت کمتر می‌شود. محدودیت باقی‌مانده این است که اگر یک سرور کند شود، همچنان سهم پیکربندی‌شده‌اش را می‌گیرد—چون هنوز به بار زنده نگاه نمی‌کند. بعد می‌رسیم به انتخاب تصادفی.

</div>
-->

---
layout: default
class: sc
section: Static
---

<div class="sc-kicker">Static · Random</div>

# Random Selection

<div class="sc-lead formula" style="font-size: 1.25rem">pick = floor(random() × N)</div>

<div class="sc-grid-2 mt-2" style="grid-template-columns: 1.15fr 1fr; gap: 1rem">
<div class="sc-card" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Short sample · 10 requests · 4 servers</div>
<svg viewBox="0 0 440 150" class="sc-svg mt-2">
<rect x="15" y="20" width="95" height="110" rx="12" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="62" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">A</text>
<circle cx="40" cy="75" r="8" fill="#5eead4" /><circle cx="62" cy="75" r="8" fill="#5eead4" /><circle cx="84" cy="75" r="8" fill="#5eead4" />
<circle cx="51" cy="100" r="8" fill="#5eead4" /><circle cx="73" cy="100" r="8" fill="#5eead4" />
<rect x="120" y="20" width="95" height="110" rx="12" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="167" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">B</text>
<circle cx="145" cy="80" r="8" fill="#5eead4" />
<rect x="225" y="20" width="95" height="110" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
<text x="272" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">C</text>
<circle cx="250" cy="75" r="8" fill="#f4c14a" /><circle cx="272" cy="75" r="8" fill="#f4c14a" /><circle cx="294" cy="75" r="8" fill="#f4c14a" />
<circle cx="261" cy="100" r="8" fill="#f4c14a" />
<rect x="330" y="20" width="95" height="110" rx="12" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="377" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">D</text>
<circle cx="377" cy="80" r="8" fill="#5eead4" />
</svg>
</div>
<div class="flex flex-col gap-3">
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Strengths</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.5">
<div>No counter</div>
<div>No shared scheduling state</div>
<div>Independent load balancer instances</div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Limitations</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.5">
<div>Uneven in short runs</div>
<div>Ignores current backend load</div>
</div>
</div>
</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip gold">Lumpy nearby, fairer at scale</span>
</div>

<!--
<div dir="rtl">

انتخاب تصادفی برای ⁨Load Balancer⁩های توزیع‌شده جذاب است: هر نمونه می‌تواند مستقلاً تصمیم بگیرد، بدون شمارنده یا ⁨state⁩ مشترک زمان‌بندی.

در نمونه‌های کوتاه، توزیع می‌تواند ناصاف باشد—مثل ده درخواست که نامتوازن روی چهار سطل می‌افتند. در مقیاس بزرگ‌تر معمولاً عادلانه‌تر به نظر می‌رسد.

محدودیت بزرگ این است که بار فعلی بک‌اند را نادیده می‌گیرد؛ پس سرور ازقبل‌شلوغ را عمداً دور نمی‌زند. برای واکنش به کار فعال، باید سراغ خانواده‌ی ⁨Least Connections⁩ و ⁨Least Requests⁩ برویم.

</div>
-->

---
layout: default
class: sc
section: Dynamic
---

<div class="sc-kicker">Dynamic · Active Work</div>

# Least Connections and Least Requests

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.9rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.8rem">Least Connections</div>
<div class="formula mt-3" style="font-size: 1.05rem; color: #99f6e4">pick = argmin(active connections)</div>
<svg viewBox="0 0 380 100" class="sc-svg mt-3">
<text x="40" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">A</text>
<line x1="60" y1="24" x2="140" y2="24" stroke="#5eead4" stroke-width="3" />
<line x1="60" y1="36" x2="160" y2="36" stroke="#5eead4" stroke-width="3" />
<line x1="60" y1="48" x2="120" y2="48" stroke="#5eead4" stroke-width="3" />
<text x="40" y="78" fill="#93a6bd" style="font-size: 12px" font-weight="700">B</text>
<line x1="60" y1="74" x2="100" y2="74" stroke="#f4c14a" stroke-width="3" />
<text x="180" y="55" fill="#fde68a" style="font-size: 13px" font-weight="700">← fewer connections</text>
</svg>
<div class="mt-2" style="font-size: 0.98rem; font-weight: 600; line-height: 1.45; color: var(--sc-ink)">
Long-lived connections · Uploads · Database connections · WebSockets
</div>
</div>

<div class="sc-card sc-in" style="--d:.22s; padding: 0.9rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.8rem">Least Requests</div>
<div class="formula mt-3" style="font-size: 1.05rem; color: #fde68a">pick = argmin(active requests)</div>
<svg viewBox="0 0 380 100" class="sc-svg mt-3">
<rect x="30" y="25" width="140" height="55" rx="10" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="100" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">One HTTP/2 / gRPC</text>
<text x="100" y="66" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">connection</text>
<path d="M180 40 H250" stroke="#f4c14a" stroke-width="2" />
<path d="M180 52 H270" stroke="#f4c14a" stroke-width="2" />
<path d="M180 64 H240" stroke="#f4c14a" stroke-width="2" />
<text x="300" y="55" fill="#fde68a" style="font-size: 12px" font-weight="700">many reqs</text>
</svg>
<div class="mt-2" style="font-size: 0.98rem; font-weight: 600; line-height: 1.45; color: var(--sc-ink)">
HTTP/2 · gRPC · Multiplexed requests
</div>
</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip" style="border-color: rgba(248,113,113,0.45); color: #fecaca">One connection can carry many concurrent requests.</span>
</div>

<!--
<div dir="rtl">

ایده‌ی این خانواده ساده است: سروری را انتخاب کن که الان کمترین کار فعال را دارد. کار کند، شمارنده‌ی فعال را بالا نگه می‌دارد و ترافیک جدید را منحرف می‌کند.

اما ⁨connection⁩ با ⁨request⁩ یکی نیست. در ⁨HTTP/2⁩ و ⁨gRPC⁩ یک اتصال می‌تواند هم‌زمان درخواست‌های زیادی حمل کند. برای اتصال‌های بلندمدت، آپلود، اتصال دیتابیس یا ⁨WebSocket⁩، ⁨Least Connections⁩ مناسب‌تر است؛ برای پروتکل‌های چندگانه، ⁨Least Requests⁩ معمولاً سیگنال درست‌تری است.

پیاده‌سازی واقعی باید تکمیل، خطا، ⁨timeout⁩، حذف سرور و همزمانی را درست مدیریت کند. یک تله‌ی معروف هم هست: سرور تازه‌وارد با شمارنده‌ی صفر.

</div>
-->

---
layout: default
class: sc
section: Dynamic
---

<div class="sc-kicker">Dynamic · Warm-up</div>

# The New-Server Trap

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Problem</div>
<div class="sc-card-title mt-2" style="font-size: 1.35rem; color: #fecaca">New backend = zero active work</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; color: #fecaca">Sudden traffic burst</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-3">
<text x="20" y="30" fill="#93a6bd" style="font-size: 12px" font-weight="700">traffic</text>
<path d="M60 70 L140 70 L160 20 L220 20 L360 20" fill="none" stroke="#f87171" stroke-width="3" />
<text x="240" y="55" fill="#fecaca" style="font-size: 12px" font-weight="700">spike on new server</text>
</svg>
<div class="mt-2" style="font-size: 0.95rem; color: #d5e0ee; font-weight: 600; line-height: 1.4">
Warm-up needs: empty caches · cold connection pools · JIT warm-up
</div>
</div>

<div class="sc-card good sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Solution · Slow Start</div>
<div class="sc-card-title mt-2" style="font-size: 1.25rem; color: #a7f3d0">Small share → Increasing share → Full share</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-3">
<path d="M60 70 L120 70 L180 50 L240 35 L300 22 L360 18" fill="none" stroke="#34d399" stroke-width="3" />
<text x="200" y="78" fill="#a7f3d0" style="font-size: 12px" font-weight="700">gradual ramp</text>
</svg>
<div class="sc-chip teal mt-2" style="font-size: 0.95rem">Example warm-up: 30–60 seconds</div>
</div>
</div>

<!--
<div dir="rtl">

الگوریتم‌های شبیه ⁨Least Connections⁩ سرور جدید را ایده‌آل می‌بینند، چون کار فعالش صفر است. نتیجه می‌تواند هجوم ناگهانی ترافیک باشد.

در حالی که آن سرور تازه ممکن است هنوز به گرم شدن نیاز داشته باشد: کش خالی، ⁨connection pool⁩ سرد، یا ⁨JIT warm-up⁩.

⁨Slow Start⁩ سهم ترافیک را به‌تدریج زیاد می‌کند: از سهم کوچک تا سهم کامل. یک دوره‌ی گرم‌شدن نمونه حدود ۳۰ تا ۶۰ ثانیه است. بعد از کنترل ورود سرور جدید، می‌رسیم به سیگنال تأخیر.

</div>
-->

---
layout: default
class: sc
section: Dynamic
---

<div class="sc-kicker">Dynamic · Latency</div>

# Least Response Time

<div class="sc-lead">Prefer lower observed latency — stabilize with a moving average.</div>

<div class="sc-grid-2 mt-1" style="gap: 1rem">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="flex justify-between items-center">
<div>
<div style="font-size: 1.3rem; font-weight: 800; color: #99f6e4">Server A</div>
<div class="formula mt-1" style="font-size: 0.95rem">10 active · 20 ms</div>
</div>
<svg viewBox="0 0 90 54" width="90" height="54">
<circle cx="45" cy="27" r="22" fill="none" stroke="#2a3f5c" stroke-width="6" />
<circle cx="45" cy="27" r="22" fill="none" stroke="#34d399" stroke-width="6" stroke-dasharray="40 100" stroke-linecap="round" transform="rotate(-90 45 27)" />
<text x="45" y="31" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">20ms</text>
</svg>
</div>
<div class="sc-card bad mt-3" style="padding: 0.85rem 1rem">
<div class="flex justify-between items-center">
<div>
<div style="font-size: 1.3rem; font-weight: 800; color: #fecaca">Server B</div>
<div class="formula mt-1" style="font-size: 0.95rem">10 active · 200 ms</div>
</div>
<svg viewBox="0 0 90 54" width="90" height="54">
<circle cx="45" cy="27" r="22" fill="none" stroke="#2a3f5c" stroke-width="6" />
<circle cx="45" cy="27" r="22" fill="none" stroke="#f87171" stroke-width="6" stroke-dasharray="90 100" stroke-linecap="round" transform="rotate(-90 45 27)" />
<text x="45" y="31" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">200ms</text>
</svg>
</div>
</div>
</div>

<div class="flex flex-col gap-3">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Stabilization</div>
<div class="formula mt-2" style="font-size: 1.05rem; color: #fde68a">EWMA = recent signal + smoothed history</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<path d="M10 40 L40 20 L70 50 L100 15 L130 55 L160 25 L190 48 L220 18 L250 52 L280 22 L310 45 L350 30" fill="none" stroke="#f87171" stroke-width="1.8" opacity="0.7" />
<path d="M10 38 L60 35 L110 36 L160 33 L210 34 L260 32 L310 33 L350 31" fill="none" stroke="#5eead4" stroke-width="2.5" />
<text x="280" y="18" fill="#99f6e4" style="font-size: 11px" font-weight="700">smoothed</text>
</svg>
</div>
<div class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Caveats</div>
<div class="mt-2" style="font-size: 1rem; font-weight: 600; line-height: 1.45; color: var(--sc-ink)">
<div>One slow request can be misleading</div>
<div>Quiet-server data can become stale</div>
<div>Request type affects latency</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

شمارش فعال به‌تنهایی ممکن است دیسک کند یا توقف ⁨garbage collection⁩ را نبیند. در مثال اسلاید، هر دو سرور ۱۰ کار فعال دارند، اما تأخیر مشاهده‌شده‌ی یکی ۲۰ میلی‌ثانیه و دیگری ۲۰۰ میلی‌ثانیه است.

برای پایدار کردن سیگنال، از میانگین متحرک وزن‌دار نمایی یا ⁨EWMA⁩ استفاده می‌شود: سیگنال اخیر با تاریخچه‌ی هموار ترکیب می‌شود تا یک نمونه‌ی پرنویز کل تصمیم را منحرف نکند.

احتیاط‌ها مهم‌اند: یک درخواست خیلی کند می‌تواند گمراه‌کننده باشد؛ داده‌ی سرور خلوت کهنه می‌شود و گاهی باید گاه‌به‌گاه آن را ⁨probe⁩ کرد؛ و نوع درخواست روی تأخیر اثر می‌گذارد—نباید سرور سالم را به‌خاطر درخواست ذاتاً گران مقصر دانست.

</div>
-->

---
layout: default
class: sc
section: Dynamic
---

<div class="sc-kicker">Dynamic · Sampling</div>

# Power of Two Choices

<div class="sc-lead formula" style="font-size: 1.05rem; margin-bottom: 0.25rem">pick = min(sample(server pool, 2), by load)</div>

<div>
<div class="sc-grid-2" style="gap: 0.7rem">
<div class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Herding risk</div>
<svg viewBox="0 0 400 112" class="sc-svg mt-1">
<ScGlyph kind="lb" :x="42" :y="24" :scale="0.36" labelPos="none" />
<ScGlyph kind="lb" :x="42" :y="56" :scale="0.36" labelPos="none" />
<ScGlyph kind="lb" :x="42" :y="88" :scale="0.36" labelPos="none" />
<ScArrow :x1="64" :y1="24" :x2="200" :y2="56" color="#f87171" :width="1.9" />
<ScArrow :x1="64" :y1="56" :x2="200" :y2="56" color="#f87171" :width="1.9" />
<ScArrow :x1="64" :y1="88" :x2="200" :y2="56" color="#f87171" :width="1.9" />
<ScGlyph kind="app" :x="238" :y="24" :scale="0.36" state="dim" labelPos="none" />
<ScGlyph kind="app" :x="238" :y="56" :scale="0.4" state="hot" labelPos="none" />
<ScGlyph kind="app" :x="238" :y="88" :scale="0.36" state="dim" labelPos="none" />
<text x="280" y="60" fill="#fecaca" style="font-size: 13px" font-weight="700">same target</text>
</svg>
</div>

<div class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Independent samples</div>
<svg viewBox="0 0 400 112" class="sc-svg mt-1">
<ScGlyph kind="lb" :x="42" :y="24" :scale="0.36" labelPos="none" />
<ScGlyph kind="lb" :x="42" :y="56" :scale="0.36" labelPos="none" />
<ScGlyph kind="lb" :x="42" :y="88" :scale="0.36" labelPos="none" />
<ScArrow :x1="64" :y1="24" :x2="200" :y2="24" color="#34d399" :width="1.9" flow />
<ScArrow :x1="64" :y1="56" :x2="200" :y2="56" color="#5eead4" :width="1.9" flow />
<ScArrow :x1="64" :y1="88" :x2="200" :y2="88" color="#f4c14a" :width="1.9" flow />
<ScGlyph kind="app" :x="238" :y="24" :scale="0.38" labelPos="none" />
<ScGlyph kind="app" :x="238" :y="56" :scale="0.38" labelPos="none" />
<ScGlyph kind="app" :x="238" :y="88" :scale="0.38" labelPos="none" />
<text x="280" y="28" fill="#a7f3d0" style="font-size: 12px" font-weight="700">pick</text>
<text x="280" y="60" fill="#99f6e4" style="font-size: 12px" font-weight="700">pick</text>
<text x="280" y="92" fill="#fde68a" style="font-size: 12px" font-weight="700">pick</text>
</svg>
</div>
</div>

<div class="sc-chips mt-2 flex-wrap justify-center" style="gap: 0.4rem">
<span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.22rem 0.65rem">Avoids full-pool scans</span>
<span class="sc-chip" style="font-size: 0.85rem; padding: 0.22rem 0.65rem">Reduces correlated choices</span>
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.22rem 0.65rem">Limits herding</span>
<span class="sc-chip good" style="font-size: 0.85rem; padding: 0.22rem 0.65rem">Constant comparison cost</span>
</div>
</div>

<!--
<div dir="rtl">

وقتی چند ⁨Load Balancer⁩ توزیع‌شده دارید، ممکن است دیدشان متفاوت یا کهنه باشد و همه به سمت همان سروری هجوم ببرند که در نگاه جهانی «کم‌بارترین» به نظر می‌رسد—این همان ⁨herding⁩ است.

⁨Power of Two Choices⁩ دو سرور را تصادفی نمونه‌برداری می‌کند، بارشان را مقایسه می‌کند، و سبک‌تر را انتخاب می‌کند. تصادفی بودن هماهنگی را کم می‌کند، و مقایسه‌ی سبک هنوز از بار استفاده می‌کند.

هزینه‌ی مقایسه به‌ازای هر درخواست ثابت می‌ماند و لازم نیست کل استخر اسکن شود. اگر ظرفیت سرورها متفاوت باشد، می‌توان از امتیاز وزن‌دار استفاده کرد. حالا به مسیریابی مبتنی بر کلید می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Affinity
---

<div class="sc-kicker">Affinity · Hashing</div>

# Hash-Based Routing and Affinity

<div class="sc-lead formula" style="font-size: 1.25rem">server = hash(key) % N</div>

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div>
<svg viewBox="0 0 440 180" class="sc-svg">
<rect x="20" y="20" width="120" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="80" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="800" class="sc-mono">key=user:42</text>
<ScArrow :x1="140" :y1="45" :x2="220" :y2="45" color="#5eead4" :width="2.2" flow />
<ScGlyph kind="lb" :x="255" :y="45" :scale="0.55" labelPos="none" />
<ScArrow :x1="285" :y1="45" :x2="360" :y2="45" color="#f4c14a" :width="2.4" flow />
<ScGlyph kind="app" :x="400" :y="45" :scale="0.55" label="same server" :labelSize="11" />
<rect x="20" y="100" width="400" height="60" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.8" />
<text x="220" y="125" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Many users behind one public IP</text>
<text x="220" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ one backend gets an unfair share</text>
</svg>
<div class="mt-2 flex gap-2 flex-wrap">
<span class="sc-chip" style="font-size: 0.85rem">Client IP</span>
<span class="sc-chip" style="font-size: 0.85rem">User / session ID</span>
<span class="sc-chip" style="font-size: 0.85rem">Tenant ID</span>
<span class="sc-chip" style="font-size: 0.85rem">URL / cache key</span>
</div>
</div>
<div class="flex flex-col gap-3">
<div class="sc-card good" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Benefits</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.45">
<div>Session affinity</div>
<div>Better local-cache reuse</div>
<div>No session routing table required</div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Risks</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.45">
<div>Shared public IPs</div>
<div>Client IP changes</div>
<div>Hot keys</div>
<div>Pool-size changes remap keys</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

گاهی مهم‌تر از توزیع مساوی این است که یک کلید همیشه به همان سرور برود: برای ⁨session affinity⁩ یا استفاده‌ی بهتر از ⁨cache⁩ محلی. ⁨hash(key) % N⁩ بدون جدول مسیریابی نشست این کار را می‌کند.

کلید می‌تواند ⁨Client IP⁩، شناسه‌ی کاربر یا نشست، ⁨Tenant ID⁩، یا کلید کش/⁨URL⁩ باشد. ⁨IP⁩ مبدأ اغلب شکننده است: پشت ⁨NAT⁩ خیلی‌ها یک ⁨IP⁩ عمومی دارند، و در شبکه‌ی موبایل ⁨IP⁩ عوض می‌شود.

اگر کلید سطح اپلیکیشن در دسترس باشد، معمولاً قابل‌اعتمادتر است. اما تغییر اندازه‌ی استخر با modulo کلیدها را جابه‌جا می‌کند—اسلاید بعدی همین هزینه را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Affinity
---

<div class="sc-kicker">Affinity · Remapping</div>

# Why Modulo Hashing Remaps Too Much

<div class="sc-lead">Before: <span class="formula">hash(key) % 4</span> · After: <span class="formula">hash(key) % 5</span></div>

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">4 servers</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<text x="30" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k1</text>
<line x1="55" y1="24" x2="120" y2="24" stroke="#5eead4" stroke-width="2" />
<rect x="125" y="10" width="50" height="28" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="1.5" /><text x="150" y="29" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">A</text>
<text x="30" y="60" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k2</text>
<line x1="55" y1="56" x2="200" y2="56" stroke="#a5b4fc" stroke-width="2" />
<rect x="205" y="42" width="50" height="28" rx="8" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" /><text x="230" y="61" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">B</text>
<text x="30" y="92" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k3</text>
<line x1="55" y1="88" x2="280" y2="88" stroke="#f4c14a" stroke-width="2" />
<rect x="285" y="74" width="50" height="28" rx="8" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="1.5" /><text x="310" y="93" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">C</text>
</svg>
</div>
<div class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">5 servers · most mappings change</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<text x="30" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k1</text>
<line x1="55" y1="24" x2="200" y2="24" stroke="#f87171" stroke-width="2" />
<rect x="205" y="10" width="50" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" stroke-width="1.5" /><text x="230" y="29" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">B</text>
<text x="30" y="60" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k2</text>
<line x1="55" y1="56" x2="280" y2="56" stroke="#f87171" stroke-width="2" />
<rect x="285" y="42" width="50" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" stroke-width="1.5" /><text x="310" y="61" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">D</text>
<text x="30" y="92" fill="#93a6bd" style="font-size: 12px" font-weight="700" class="sc-mono">k3</text>
<line x1="55" y1="88" x2="340" y2="88" stroke="#f87171" stroke-width="2" />
<rect x="345" y="74" width="45" height="28" rx="8" fill="rgba(248,113,113,0.15)" stroke="#f87171" stroke-width="1.5" /><text x="367" y="93" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">E</text>
</svg>
</div>
</div>

<div class="sc-chips mt-3 justify-center flex-wrap">
<span class="sc-chip" style="border-color: rgba(248,113,113,0.45); color: #fecaca">4 → 5 servers: roughly 80% of keys move</span>
<span class="sc-chip gold">Cache hit rate can drop after a small topology change</span>
</div>

<!--
<div dir="rtl">

در ⁨modulo hashing⁩ تعداد کل سرورها بخشی از هر نگاشت است. وقتی از ۴ سرور به ۵ سرور می‌روید، فرمول از ⁨hash(key) % 4⁩ به ⁨hash(key) % 5⁩ عوض می‌شود.

نتیجه: بیشتر نگاشت‌های کلید-به-سرور تغییر می‌کنند. با توزیع یکنواخت تقریبی، حدود ۸۰٪ کلیدها جابه‌جا می‌شوند.

برای کش محلی این هزینه سنگین است: حتی یک تغییر کوچک در توپولوژی می‌تواند نرخ ⁨cache hit⁩ را پایین بیاورد. راه‌حل‌های پایدارتر، ⁨Consistent Hashing⁩ و ⁨Rendezvous Hashing⁩ هستند.

</div>
-->

---
layout: default
class: sc
section: Affinity
---

<div class="sc-kicker">Affinity · Stable Mapping</div>

# Consistent and Rendezvous Hashing

<div class="sc-grid-2 mt-1" style="gap: 0.9rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.75rem">Consistent Hashing</div>
<svg viewBox="0 0 400 190" class="sc-svg mt-1">
<ScRing :cx="200" :cy="100" :r="70" center="ring" :centerSize="12">
<ScRingArc :from="50" :to="200" color="#5eead4" :width="10" :opacity="0.35" />
<ScRingArc :from="200" :to="450" color="#a5b4fc" :width="10" :opacity="0.28" />
<ScRingArc :from="450" :to="750" color="#f4c14a" :width="10" :opacity="0.28" />
<ScRingArc :from="750" :to="50" color="#d8b4fe" :width="10" :opacity="0.22" />
<ScRingNode :pos="200" label="A" color="#5eead4" :size="12" :textSize="10" />
<ScRingNode :pos="450" label="B" color="#a5b4fc" :size="12" :textSize="10" />
<ScRingNode :pos="750" label="C" color="#f4c14a" :size="12" :textSize="10" />
<ScRingNode :pos="120" kind="key" label="k" color="#eaf0f8" :size="6" />
</ScRing>
</svg>
<div style="font-size: 0.92rem; font-weight: 600; line-height: 1.4; color: var(--sc-ink)">
Servers and keys on a hash ring · first server clockwise · virtual nodes improve distribution
</div>
</div>

<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.75rem">Rendezvous Hashing</div>
<svg viewBox="0 0 400 190" class="sc-svg mt-1">
<rect x="130" y="20" width="140" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="200" y="43" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="800" class="sc-mono">key</text>
<text x="80" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">score(A)</text>
<text x="200" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">score(B)</text>
<text x="320" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">score(C)</text>
<rect x="40" y="110" width="80" height="40" rx="10" fill="rgba(21,35,56,0.9)" stroke="#3a4d68" stroke-width="1.5" />
<text x="80" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">A</text>
<rect x="160" y="105" width="80" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="200" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">B ✓</text>
<rect x="280" y="110" width="80" height="40" rx="10" fill="rgba(21,35,56,0.9)" stroke="#3a4d68" stroke-width="1.5" />
<text x="320" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">C</text>
<text x="200" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">highest score wins · no ring required</text>
</svg>
</div>
</div>

<div class="sc-chips mt-2 justify-center flex-wrap">
<span class="sc-chip teal">4 → 5 servers: about 20% of keys move</span>
<span class="sc-chip" style="border-color: rgba(248,113,113,0.45); color: #fecaca">Stable mapping does not solve hot keys</span>
</div>

<!--
<div dir="rtl">

در ⁨Consistent Hashing⁩ سرورها و کلیدها روی یک حلقه‌ی هش قرار می‌گیرند و هر کلید به اولین سرور در جهت ساعت‌گرد می‌رود. وقتی سرور جدید اضافه می‌شود، فقط یک قطعه‌ی محلی جابه‌جا می‌شود؛ با حذف سرور هم فقط کلیدهای همان سرور هدایت مجدد می‌شوند. ⁨Virtual nodes⁩ توزیع را بهتر می‌کنند.

⁨Rendezvous Hashing⁩ برای هر کلید به هر سرور امتیاز می‌دهد و بالاترین امتیاز را برمی‌گزیند؛ حلقه لازم نیست. در هر دو روش، با توزیع یکنواخت تقریبی، رفتن از ۴ به ۵ سرور حدود ۲۰٪ کلیدها را جابه‌جا می‌کند—نه حدود ۸۰٪.

⁨Maglev⁩ هم یک گونه‌ی مرتبط برای ⁨Load Balancer⁩های بزرگ است. و هشدار پایانی: نگاشت پایدار مشکل ⁨hot key⁩ را حل نمی‌کند. حالا به ترجیح محلی می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Locality
---

<div class="sc-kicker">Topology · Zones</div>

# Locality-Aware Routing

<div class="sc-lead">Prefer local zone · balance inside it · spill over when needed.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<rect x="20" y="20" width="420" height="190" rx="16" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="2" />
<text x="40" y="48" fill="#99f6e4" style="font-size: 16px" font-weight="800">Zone A · local</text>
<ScGlyph kind="user" :x="80" :y="120" :scale="0.55" label="Request" :labelSize="11" />
<ScArrow :x1="115" :y1="120" :x2="175" :y2="120" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="210" :y="120" :scale="0.6" labelPos="none" />
<ScArrow :x1="245" :y1="100" :x2="310" :y2="70" color="#34d399" :width="2.2" flow />
<ScArrow :x1="245" :y1="140" :x2="310" :y2="160" color="#34d399" :width="2.2" flow />
<ScGlyph kind="app" :x="355" :y="70" :scale="0.5" label="healthy" :labelSize="11" />
<ScGlyph kind="app" :x="355" :y="160" :scale="0.5" label="healthy" :labelSize="11" />

<rect x="480" y="20" width="420" height="190" rx="16" fill="rgba(165,180,252,0.06)" stroke="#a5b4fc" stroke-width="2" />
<text x="500" y="48" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Zone B · spillover</text>
<ScArrow :x1="430" :y1="120" :x2="560" :y2="120" color="#f4c14a" :width="2.2" dashed />
<text x="495" y="105" fill="#fde68a" style="font-size: 11px" font-weight="700">if local capacity low</text>
<ScGlyph kind="app" :x="620" :y="90" :scale="0.5" labelPos="none" />
<ScGlyph kind="app" :x="620" :y="150" :scale="0.5" labelPos="none" />
<rect x="700" y="85" width="170" height="70" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.8" stroke-dasharray="5 4" />
<text x="785" y="115" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Policy boundary</text>
<text x="785" y="135" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">some traffic must stay</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card good" style="padding: 0.7rem 0.9rem">
<div style="font-size: 1.05rem; font-weight: 700; color: #a7f3d0">Benefits: lower latency · less cross-zone traffic</div>
</div>
<div class="sc-card bad" style="padding: 0.7rem 0.9rem">
<div style="font-size: 1.05rem; font-weight: 700; color: #fecaca">Risks: imbalance · local overload · data-location rules</div>
</div>
</div>

<!--
<div dir="rtl">

آگاهی از محل می‌تواند تصمیم مرحله‌ی اول باشد: اول منطقه‌ی محلی، بعد تعادل داخل همان منطقه، و اگر ظرفیت محلی کافی نبود، سرریز به منطقه‌ی دیگر.

مزیت‌ها تأخیر کمتر و ترافیک بین‌منطقه‌ای کمتر است. داخل منطقه‌ی انتخاب‌شده می‌توانید همچنان ⁨Round Robin⁩ یا ⁨Least Requests⁩ اجرا کنید.

ریسک‌ها را جدی بگیرید: ترافیک و ظرفیت مناطق برابر نیست، منطقه‌ی محلی ممکن است اشباع شود، و بعضی داده‌ها به‌صورت قانونی نباید از یک منطقه خارج شوند. بعد می‌رسیم به تنظیم وزن بر اساس بار گزارش‌شده.

</div>
-->

---
layout: default
class: sc
section: Adaptive
---

<div class="sc-kicker">Adaptive · Load-Aware</div>

# Adaptive and Load-Aware Routing

<div class="sc-lead">Continuously adjust routing weights from backend signals.</div>

<div class="sc-grid-2 mt-1" style="gap: 1rem">
<div>
<svg viewBox="0 0 440 200" class="sc-svg">
<ScGlyph kind="app" :x="80" :y="55" :scale="0.55" labelPos="none" />
<rect x="115" y="30" width="100" height="50" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.8" />
<text x="165" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">A · 90% CPU</text>
<text x="165" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">less traffic</text>
<ScGlyph kind="app" :x="80" :y="145" :scale="0.55" labelPos="none" />
<rect x="115" y="120" width="100" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="165" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">B · 30% CPU</text>
<text x="165" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">more traffic</text>
<ScArrow :x1="220" :y1="55" :x2="300" :y2="100" color="#f87171" :width="1.8" />
<ScArrow :x1="220" :y1="145" :x2="300" :y2="110" color="#34d399" :width="3" flow />
<ScGlyph kind="lb" :x="350" :y="105" :scale="0.7" label="adjust weights" :labelSize="11" />
</svg>
<div class="flex gap-2 flex-wrap mt-1">
<span class="sc-chip" style="font-size: 0.8rem">CPU</span>
<span class="sc-chip" style="font-size: 0.8rem">Memory</span>
<span class="sc-chip" style="font-size: 0.8rem">Queue depth</span>
<span class="sc-chip" style="font-size: 0.8rem">Request rate</span>
<span class="sc-chip" style="font-size: 0.8rem">Latency</span>
</div>
</div>
<div class="flex flex-col gap-3">
<div v-click class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Instability loop</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 700; color: #fecaca; line-height: 1.45">
low load → more traffic → high load → traffic shifts away
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest muted font-bold">Stability controls</div>
<div class="mt-2" style="font-size: 1.05rem; font-weight: 600; line-height: 1.5">
<div>Smooth measurements</div>
<div>Limit weight-change rate</div>
<div>Fall back when metrics disappear</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

مسیریابی تطبیقی مستقیم از بار گزارش‌شده‌ی سرور استفاده می‌کند: ⁨CPU⁩، حافظه، عمق صف، نرخ درخواست، تأخیر. وقتی ماشین‌های ظاهراً یکسان عملکرد متفاوتی دارند، این سیگنال کمک می‌کند. وزن‌های مسیریابی پیوسته تنظیم می‌شوند—مثلاً سرور با ۹۰٪ ⁨CPU⁩ ترافیک کمتر و سرور با ۳۰٪ ترافیک بیشتر می‌گیرد.

یک مثال منبع، ⁨gRPC weighted round robin⁩ است. اما حلقه‌ی ناپایدار را جدی بگیرید: بار کم، ترافیک بیشتر، بار زیاد، جابه‌جایی ترافیک به جای دیگر، و دوباره همین دور.

برای پایداری باید اندازه‌گیری‌ها را هموار کرد، نرخ تغییر وزن را محدود کرد، و وقتی متریک ناپدید شد به رفتار جایگزین برگشت. حالا این مفاهیم را به یک نقطه‌ی شروع عملی تبدیل می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Selection
---

<div class="sc-kicker">Practical Mapping</div>

# Choosing a Starting Point

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.65rem 0.85rem; border-color: rgba(94,234,212,0.35)">
<div class="text-xs uppercase tracking-widest teal font-bold mb-2">Work shape</div>
<div style="font-size: 0.98rem; font-weight: 600; line-height: 1.55; color: var(--sc-ink)">
<div>Equal stateless instances → <span class="teal">Round Robin or P2C</span></div>
<div class="mt-1">Uneven request duration → <span class="teal">Least Requests or P2C</span></div>
<div class="mt-1">Long-lived connections → <span class="teal">Least Connections</span></div>
</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.85rem; border-color: rgba(244,193,74,0.35)">
<div class="text-xs uppercase tracking-widest gold font-bold mb-2">Capacity and rollout</div>
<div style="font-size: 0.98rem; font-weight: 600; line-height: 1.55; color: var(--sc-ink)">
<div>Heterogeneous instances → <span class="gold">Weighted routing</span></div>
<div class="mt-1">Canary release → <span class="gold">Weighted routing</span></div>
</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.85rem; border-color: rgba(165,180,252,0.4)">
<div class="text-xs uppercase tracking-widest font-bold mb-2" style="color:#a5b4fc">Affinity and topology</div>
<div style="font-size: 0.98rem; font-weight: 600; line-height: 1.55; color: var(--sc-ink)">
<div>Cache cluster → <span style="color:#a5b4fc">Consistent / Rendezvous / Maglev</span></div>
<div class="mt-1">Multi-zone service → <span style="color:#a5b4fc">Locality-aware + spillover</span></div>
</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.85rem; border-color: rgba(251,113,133,0.35)">
<div class="text-xs uppercase tracking-widest rose font-bold mb-2">Rich application signals</div>
<div style="font-size: 0.98rem; font-weight: 600; line-height: 1.55; color: var(--sc-ink)">
<div>AI inference gateway → <span class="rose">Queue/load-aware behind L7</span></div>
</div>
</div>
</div>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip gold">Start with the workload, not the algorithm name.</span>
</div>

<!--
<div dir="rtl">

این‌ها نقطه‌ی شروع معقول‌اند، نه قانون جهانی. از شکل کار شروع کنید: نمونه‌های ⁨stateless⁩ برابر → ⁨Round Robin⁩ یا ⁨P2C⁩؛ مدت درخواست نابرابر → ⁨Least Requests⁩ یا ⁨P2C⁩؛ اتصال‌های بلندمدت → ⁨Least Connections⁩.

برای ظرفیت و انتشار: نمونه‌های ناهمگن یا ⁨canary⁩ → مسیریابی وزن‌دار. برای وابستگی و توپولوژی: خوشه‌ی کش → ⁨Consistent⁩ / ⁨Rendezvous⁩ / ⁨Maglev⁩؛ سرویس چندمنطقه‌ای → آگاهی از محل به‌همراه سرریز.

اگر سیگنال غنی سطح اپلیکیشن دارید—مثل درگاه استنتاج ⁨AI⁩—مسیریابی صف/بارآگاه پشت ⁨L7⁩ منطقی‌تر است. تصمیم را سیگنال‌های موجود، پروتکل، مدت ⁨workload⁩، توپولوژی و نیاز به ⁨affinity⁩ باید هدایت کند. در سیستم واقعی این سیاست‌ها معمولاً ترکیب می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Production Reality</div>

# Real Systems Combine Policies

<div class="sc-chips mt-2 flex-wrap justify-center" style="gap: 0.45rem">
<span v-click class="sc-chip teal sc-step"><span class="n">1</span> Health Check</span>
<span class="muted" style="font-size: 1.2rem">→</span>
<span v-click class="sc-chip gold sc-step"><span class="n">2</span> Choose Nearby Zone</span>
<span class="muted" style="font-size: 1.2rem">→</span>
<span v-click class="sc-chip sc-step"><span class="n">3</span> Sample Two Backends</span>
<span class="muted" style="font-size: 1.2rem">→</span>
<span v-click class="sc-chip good sc-step"><span class="n">4</span> Pick Lower Load</span>
<span class="muted" style="font-size: 1.2rem">→</span>
<span v-click class="sc-chip sc-step" style="border-color: rgba(251,113,133,0.45); color: #fda4af"><span class="n">5</span> Apply Slow Start</span>
</div>

<div class="sc-grid-2 mt-4" style="gap: 0.75rem">
<div class="sc-card" style="padding: 0.75rem 0.9rem"><div style="font-size: 1.08rem; font-weight: 700">Match the signal to the workload</div></div>
<div class="sc-card" style="padding: 0.75rem 0.9rem"><div style="font-size: 1.08rem; font-weight: 700">Expect measurements to be stale</div></div>
<div class="sc-card" style="padding: 0.75rem 0.9rem"><div style="font-size: 1.08rem; font-weight: 700">Stabilize adaptive feedback</div></div>
<div class="sc-card" style="padding: 0.75rem 0.9rem"><div style="font-size: 1.08rem; font-weight: 700">Route only to healthy, ready capacity</div></div>
</div>

<div class="sc-chips mt-4 justify-center">
<span class="sc-chip gold" style="font-size: 1.05rem">What does your load balancer know—and what is it missing?</span>
</div>

<!--
<div dir="rtl">

در تولید، مسیریابی معمولاً لایه‌لایه است نه یک الگوریتم تنها. یک خط لوله‌ی نمونه می‌تواند این باشد: اول ⁨Health Check⁩، بعد انتخاب منطقه‌ی نزدیک، بعد نمونه‌برداری از دو بک‌اند، بعد انتخاب بار کمتر، و در نهایت اعمال ⁨Slow Start⁩ برای سرورهای تازه‌وارد.

چهار قانون پایانی را با خود ببرید: سیگنال را با ⁨workload⁩ جور کنید؛ انتظار داشته باشید اندازه‌گیری‌ها کهنه باشند؛ بازخورد تطبیقی را پایدار کنید؛ و فقط به ظرفیت سالم و آماده مسیر بدهید.

هیچ الگوریتمی جای ⁨health check⁩، ⁨timeout⁩ خوب، یا ظرفیت کافی را نمی‌گیرد. سؤال عملی برای سیستم خودتان این است: ⁨Load Balancer⁩ شما چه چیزی را می‌داند—و چه چیزی از دیدش غایب است؟

</div>
-->
