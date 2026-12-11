---
theme: default
title: Rate Limiting Fundamentals
info: |
  Rate Limiting Fundamentals & System Design — System Design Fundamentals, Session 28.
  A Persian-narrated educational video covering why rate limits matter, units of work,
  multi-layer enforcement, core state, five algorithms, distributed architectures,
  failure modes, HTTP 429 contracts, and AI workload specifics.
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
  ogTitle: Rate Limiting Fundamentals
  ogDescription: Algorithms, Distributed Architecture, Failure Modes & AI Workloads
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Foundations · Session 28</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Rate Limiting:<br>Protecting Shared Capacity</h1>
<div class="mt-3 text-base muted leading-snug">Algorithms, Distributed Architecture, Failure Modes &amp; AI Workloads</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.55); color: #c7d2fe">Control Capacity</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Enforce Fairness</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Prevent Cascades</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Expose Contracts</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="100" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="75" y="132" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Traffic</text>
<text x="75" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">incoming</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="140" :y1="135" :x2="195" :y2="135" color="#5eead4" :width="2.2" flow />
<rect x="215" y="100" width="100" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="265" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Limiter</text>
<text x="265" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">governor</text>
</g>
<g class="sc-in" style="--d:.34s">
<ScArrow :x1="325" :y1="115" :x2="360" :y2="115" color="#34d399" :width="2" />
<ScArrow :x1="325" :y1="135" :x2="360" :y2="135" color="#f4c14a" :width="2" />
<ScArrow :x1="325" :y1="155" :x2="360" :y2="155" color="#fb7185" :width="2" />
<rect x="365" y="88" width="45" height="28" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.4" />
<text x="387" y="107" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px" font-weight="700">Allow</text>
<rect x="365" y="122" width="45" height="28" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="387" y="141" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700">Delay</text>
<rect x="365" y="156" width="45" height="28" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.4" />
<text x="387" y="175" text-anchor="middle" fill="#fda4af" style="font-size: 10px" font-weight="700">429</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="40" y="210" width="340" height="42" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="237" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Active speed limit — not only a security block</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی بیست‌وهشتم از System Design Foundations. موضوع این ویدیو Rate Limiting هست: محافظت از ظرفیت مشترک، نه فقط بلاک کردن حمله‌کننده.

خیلی‌ها Rate Limit رو فقط یه دیوار امنیتی می‌بینن. توی عمل، این لایه یه Speed Limit فعاله و یه Governor معماری. ترافیک ورودی رو می‌سنجه و تصمیم می‌گیره Allow، Delay، یا Reject با 429.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده می‌بینیم چرا سیستم‌ها به این کنترل نیاز دارن، واحد کار چیه، محدودیت کجا اعمال می‌شه، پنج تا الگوریتم اصلی چطور کار می‌کنن، معماری توزیع‌شده و Failure Modeها چیان، قرارداد HTTP 429 چیه، و توی Workloadهای AI چه چیزهایی عوض می‌شه.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation · Why Limits Exist</div>

# What Rate Limiting Actually Protects

<div class="sc-lead">Guardrails for shared capacity — even when callers mean well.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; grid-template-columns: 1.05fr 0.95fr">
<div class="sc-card bad" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">Unconstrained callers</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Burst traffic → starved threads, DB pools, and shared queues</div>
</div>
<div class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-card-title" style="font-size: 1rem; color: #a7f3d0">Protected downstream</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Fair budgets, paced clients, dampened retry storms</div>
</div>
</div>

<div class="sc-grid-3 mt-3" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.75rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">1 · Shared Infra</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; color: #d5e0ee">Noisy neighbors starve threads &amp; DB pools</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · Fairness</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; color: #d5e0ee">60 rpm free vs 5,000 rpm enterprise</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">3 · Cost Control</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; color: #d5e0ee">Heavy queries, row scans, LLM inference</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.7rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">4 · Cascading Retries</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; color: #d5e0ee">Dampens retry storms during outages</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.7rem 0.75rem; grid-column: span 2">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">5 · Contract Predictability</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; color: #d5e0ee">Explicit client pacing — callers know the budget and can plan around it</div>
</div>
</div>

<!--
<div dir="rtl">

چرا اصلاً به Rate Limiting نیاز داریم؟ چون ظرفیت سیستم مشترکه. یه Caller پرسر‌وصدا می‌تونه Thread Pool و Connection Pool دیتابیس رو خالی کنه و همسایه‌ها رو گرسنه بذاره. همون مشکل Noisy Neighbor.

دوم، عدالت بین پلن‌هاست. مثلاً Free ممکنه 60 rpm بگیره و Enterprise تا 5,000 rpm. سوم، کنترل هزینه‌ست. یه کوئری سنگین، Scan می‌لیون‌ها ردیف، یا Inference مدل، خیلی گرون‌تر از یه Read ساده‌ست.

چهارم، توی قطعی‌ها Retry Storm می‌اد. محدودیت نرخ همون موج رو خفه می‌کنه. پنجم، قرارداد پیش‌بینی‌پذیر برای کلاینته تا بدونه با چه سرعتی باید Pace کنه.

حتی کلاینت‌های خوش‌نیت که توی Retry باگ دارن می‌تونن دیتابیس رو پایین بکشن. Rate Limit گاردریل می‌ذاره، نه اینکه فقط مهاجم رو رد کنه.

</div>
-->

---
layout: default
class: sc
section: Units
---

<div class="sc-kicker">Design · Unit of Work</div>

# Beyond Request Count: Units of Work

<div class="sc-lead">Rule of thumb: <b>limit the resource that actually runs out.</b></div>

<table class="sc-table flat mt-2" style="font-size: 0.95rem">
<thead>
<tr>
<th>Unit</th>
<th>When it fits</th>
<th>Example</th>
</tr>
</thead>
<tbody>
<tr class="sc-in" style="--d:.06s"><td>Request Count</td><td>Simple APIs, uniform cost</td><td>100 req / min</td></tr>
<tr class="sc-in" style="--d:.1s"><td>Weighted Requests</td><td>Uneven endpoint cost</td><td>Search = 5 · Metadata = 1</td></tr>
<tr class="sc-in" style="--d:.14s"><td>Bytes / Bandwidth</td><td>Media, exports</td><td>100 MB / hr</td></tr>
<tr class="sc-in" style="--d:.18s"><td>Concurrency</td><td>Active tasks / threads</td><td>10 parallel exports</td></tr>
<tr class="sc-in" style="--d:.22s"><td>Queue Depth</td><td>Background jobs</td><td>Worker backpressure</td></tr>
<tr class="sc-in" style="--d:.26s"><td>Tokens &amp; Money</td><td>AI prompts &amp; spend</td><td>$ / day · tokens / min</td></tr>
</tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.98rem; color: #fde68a; font-weight: 700">Treating every request as cost = 1 is dangerous when one call scans millions of rows or invokes an LLM.</div>
</div>

<!--
<div dir="rtl">

قبل از انتخاب الگوریتم، باید بپرسید واحد کار چیه. شمردن خام Request فقط وقتی درسته که هزینه‌ی هر درخواست تقریباً یکی باشه.

توی API واقعی اغلب این‌طور نیست. یه Search ممکنه هزینه‌ی ۵ داشته باشه و یه Metadata Read هزینه‌ی ۱. برای آپلود رسانه یا پایپ‌لاین Export شاید 100 MB/hr محدودیت بهتری باشه. گاهی خودِ تعداد کارهای موازی مهمه. مثلاً حداکثر ۱۰ تا Export همزمان. برای Jobهای پس‌زمینه، عمق صف و Backpressure مهمه. توی AI هم Token و بودجه‌ی دلاری روز وارد بازی می‌شن.

قانون سرانگشتی ساده‌ست: همون منبعی رو محدود کنید که واقعاً تموم می‌شه. اگه همه‌چیز رو ۱ به ۱ بشمارید، یه کوئری سنگین یا یه فراخوانی مدل، کل بودجه رو بی‌صدا می‌بلعه.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Architecture · Defense in Depth</div>

# Where Rate Limits Are Enforced

<div class="sc-lead">Early coarse filters + deep domain-aware budgets.</div>

<svg viewBox="0 0 920 318" class="sc-svg mt-1">

<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="160" height="78" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="100" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">1 · Client SDK</text>
<text x="100" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Paces good clients</text>
<text x="100" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 10px">0 hostile protection</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="190" :y1="59" :x2="230" :y2="59" color="#5eead4" :width="2" flow />
<rect x="240" y="20" width="160" height="78" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="320" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">2 · CDN / WAF</text>
<text x="320" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">IP / bot / DDoS</text>
<text x="320" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 10px">No business context</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="410" :y1="59" :x2="450" :y2="59" color="#5eead4" :width="2" flow />
<rect x="460" y="20" width="180" height="78" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="550" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">3 · API Gateway</text>
<text x="550" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">User · tenant · plan · route</text>
<text x="550" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 10px">Shallow DB cost view</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="650" :y1="59" :x2="690" :y2="59" color="#5eead4" :width="2" flow />
<rect x="700" y="20" width="200" height="78" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="800" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">4 · Service Layer</text>
<text x="800" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">High-cost actions</text>
<text x="800" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 10px">Traffic already hit compute</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="800" :y1="110" :x2="800" :y2="150" color="#5eead4" :width="2" flow />
<rect x="240" y="160" width="660" height="78" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.6" />
<text x="570" y="192" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">5 · Worker / Dependency</text>
<text x="570" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Protects DBs, model pools, 3rd-party APIs — late, but domain-aware</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Client → CDN → Gateway → Backend → Worker</text>
</g>
</svg>

<!--
<div dir="rtl">

Rate Limit یه جا نیست. لایه‌به‌لایه اعمال می‌شه. Client SDK کلاینت خوش‌رفتار رو آروم می‌کنه، ولی در برابر مهاجم تقریباً هیچ حفاظتی نداره. CDN و WAF روی لبه، IP و بات و DDoS رو فیلتر می‌کنن، ولی زمینه‌ی کسب‌وکار و کاربر رو ندارن.

API Gateway جاییه که User، Tenant، پلن، API Key و مسیر وارد تصمیم می‌شن. ولی هنوز هزینه‌ی عمیق دیتابیس رو نمی‌بینه. لایه‌ی سرویس می‌تونه اکشن‌های گرون کسب‌وکار رو بودجه‌بندی کنه، هرچند ترافیک تا اون‌جا به Compute خورده. در نهایت Worker و وابستگی‌ها از دیتابیس، Model Pool، و APIهای شخص ثالث محافظت می‌کنن. دیرتر توی مسیر، ولی آگاه به دامنه.

تضاد اصلی همینه: فیلتر زود و درشت توی لبه، در برابر بودجه‌ی عمیق و دامنه‌آگاه توی داخل.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Core Model · State</div>

# Rate Limiting State: Key, Limit &amp; Window

<div class="sc-lead">Key derivation sets the blast radius of every decision.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div>
<svg viewBox="0 0 440 250" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="150" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="95" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">HTTP Request</text>
<text x="95" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">headers · route · body</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="180" :y1="65" :x2="230" :y2="65" color="#5eead4" :width="2.2" flow />
<rect x="250" y="20" width="170" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="335" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Extract Key</text>
<text x="335" y="78" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-family="var(--slidev-font-mono)">acme:/api/search</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="60" y="150" width="320" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="220" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Isolated limiter bucket</text>
<text x="220" y="202" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Limit · Window · Decision state</text>
</g>
</svg>
</div>
<div class="sc-list" style="gap: 0.45rem">
<div class="item sc-in" style="--d:.1s; font-size: 0.95rem; padding: 0.55rem 0.8rem 0.55rem 2.1rem !important">Key: IP · User ID · Tenant · API Key · Composite</div>
<div class="item sc-in" style="--d:.16s; font-size: 0.95rem; padding: 0.55rem 0.8rem 0.55rem 2.1rem !important">Composite e.g. <code>tenant_id + endpoint + model</code></div>
<div class="item sc-in" style="--d:.22s; font-size: 0.95rem; padding: 0.55rem 0.8rem 0.55rem 2.1rem !important">IP-only hurts shared NAT / offices</div>
<div class="item sc-in" style="--d:.28s; font-size: 0.95rem; padding: 0.55rem 0.8rem 0.55rem 2.1rem !important">User-only misses unauthenticated routes</div>
<div class="item sc-in" style="--d:.34s; font-size: 0.95rem; padding: 0.55rem 0.8rem 0.55rem 2.1rem !important">100 req / 1 min — short = surge · long = quota</div>
</div>
</div>

<!--
<div dir="rtl">

قلب Rate Limiter سه تا مفهومه: Key، Limit، و Window. Key شناسه‌ایه که بودجه رو ایزوله می‌کنه. IP، User ID، Tenant، API Key، یا ترکیبی مثل tenant_id + endpoint + model.

انتخاب Key یه تصمیم معماریه، نه جزئیات پیاده‌سازی. فقط IP برای دفترها و NAT مشترک ناعادلانه‌ست. فقط User مسیرهای بدون احراز هویت رو از دست می‌ده. Tenant از استخرهای مشترک بهتر محافظت می‌کنه و شعاع آسیب رو محدود می‌کنه.

Limit و Window هم معنی دارن. مثلاً 100 req / 1 min. پنجره‌ی کوتاه بیشتر کنترل موجِ. پنجره‌ی بلند بیشتر شبیه سهمیه و صورتحساب.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Core Model · Decision Flow</div>

# The Request Evaluation Lifecycle

<div class="sc-lead">From key derivation to telemetry headers — one atomic decision.</div>

<div class="sc-chips mt-3" style="gap: 0.45rem; flex-wrap: wrap">
<span v-click class="sc-chip teal sc-step" style="font-size: 0.85rem"><span class="n">1</span> Derive Key</span>
<span class="muted" style="font-size: 1.1rem">→</span>
<span v-click class="sc-chip gold sc-step" style="font-size: 0.85rem"><span class="n">2</span> Load State</span>
<span class="muted" style="font-size: 1.1rem">→</span>
<span v-click class="sc-chip sc-step" style="font-size: 0.85rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe"><span class="n">3</span> Evaluate</span>
<span class="muted" style="font-size: 1.1rem">→</span>
<span v-click class="sc-chip good sc-step" style="font-size: 0.85rem"><span class="n">4</span> Atomic Update</span>
<span class="muted" style="font-size: 1.1rem">→</span>
<span v-click class="sc-chip sc-step" style="font-size: 0.85rem; border-color: rgba(251,113,133,0.45); color: #fda4af"><span class="n">5</span> Headers</span>
</div>

<div class="sc-grid-2 mt-4" style="gap: 0.8rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem">Example path</div>
<div class="sc-card-sub mt-2" style="font-size: 0.92rem; line-height: 1.45">
<code>acme:/api/search</code><br>
Load counter from Redis / cache<br>
Is counter &lt; limit — or tokens ≥ cost?<br>
Allow / Reject / Delay
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #a7f3d0">Allow decision</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; line-height: 1.5">
87 / 100 → <b style="color:#a7f3d0">Allow</b><br>
Record 88 · Remaining: <b style="color:#fde68a">12</b><br>
Attach <code>X-RateLimit-Remaining</code>, <code>Retry-After</code>
</div>
</div>
</div>

<!--
<div dir="rtl">

چرخه‌ی ارزیابی درخواست پنج قدم مشخص داره. اول Key رو درمیاریم. مثلاً acme:/api/search. بعد حالت رو از Cache یا Redis می‌خونیم: شمارنده یا Bucket. بعد در برابر Limit ارزیابی می‌کنیم. آیا شمارنده هنوز زیر سقفِ، یا Token کافی برای هزینه‌ی درخواست هست؟

قدم چهارم حیاتیه. به‌روزرسانی باید Atomic باشه. افزایش شمارنده یا کم کردن Token، و برگردوندن Allow، Reject، یا Delay. در آخر Headerهای تله‌متری مثل X-RateLimit-Remaining و Retry-After رو می‌چسبونیم.

مثال ملموس از منبع: اگه وضعیت 87/100 باشه، درخواست Allow می‌شه، مقدار 88 ثبت می‌شه، و Remaining برابر 12 هست. همین جریان ساده، قرارداد بین سرور و کلاینت رو می‌سازه.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Algorithm 1 · Fixed Window</div>

# Fixed Window Counter: Simple Bucketing

<div class="sc-lead">Calendar slices + one counter — cheap, but bursty at edges.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div>
<svg viewBox="0 0 440 240" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="180" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="110" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Window 12:00</text>
<text x="110" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size: 22px" font-weight="800">80</text>
<text x="110" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/ 100 · OK</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="240" y="40" width="180" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="330" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Window 12:01</text>
<text x="330" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size: 22px" font-weight="800">80</text>
<text x="330" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/ 100 · OK</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="220" :y1="30" :x2="220" :y2="180" color="#fb7185" :width="2" dashed />
<text x="220" y="210" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Boundary burst → up to 2× limit</text>
</g>
</svg>
</div>
<div>
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-card-sub" style="font-size: 0.9rem; line-height: 1.45">
Key + window timestamp: <code>acme:12:01</code><br>
Reject when count ≥ limit<br>
Redis: <code>INCR</code> + <code>EXPIRE</code>
</div>
</div>
<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card good" style="padding: 0.65rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Pros</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Minimal memory · single counter · simple ops</div>
</div>
<div class="sc-card bad" style="padding: 0.65rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Cons</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Severe boundary burst — up to 2× across edges</div>
</div>
</div>
</div>
</div>

```ts
// Fixed window: one counter per calendar slice
const key = `${tenant}:${windowStart}` // e.g. acme:12:01
const count = await redis.incr(key)
if (count === 1) await redis.expire(key, windowSec)
return count <= limit ? 'allow' : 'reject'
```

<!--
<div dir="rtl">

اولین الگوریتم Fixed Window Counter هست. زمان رو به برش‌های ثابت تقسیم می‌کنید. مثلاً دقیقه‌ی تقویمی. و برای هر برش یه شمارنده دارید. Key می‌شه چیزی مثل acme:12:01. وقتی شمارنده به Limit برسه، رد می‌کنید.

از نظر عملیاتی عالیه. حافظه‌ی خیلی کم، یه شمارنده، و توی Redis معمولاً INCR به‌علاوه‌ی EXPIRE. ولی آسیب‌پذیری لبه‌ی پنجره جدیه. درست قبل و بعد از مرز، تقریباً تا دو برابر Limit می‌تونه عبور کنه. همون‌جا انفجار مرزی شکل می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Algorithm 2 · Sliding Log</div>

# Sliding Window Log: Strict Rolling Precision

<div class="sc-lead">Exact timestamps — perfect accuracy, expensive memory.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div>
<svg viewBox="0 0 440 220" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<line x1="30" y1="120" x2="410" y2="120" stroke="#2a3f5c" stroke-width="3" />
<circle cx="70" cy="120" r="7" fill="#93a6bd" opacity="0.45" />
<circle cx="110" cy="120" r="7" fill="#93a6bd" opacity="0.45" />
<circle cx="160" cy="120" r="8" fill="#5eead4" />
<circle cx="210" cy="120" r="8" fill="#5eead4" />
<circle cx="250" cy="120" r="8" fill="#5eead4" />
<circle cx="300" cy="120" r="8" fill="#5eead4" />
<circle cx="360" cy="120" r="8" fill="#f4c14a" />
<rect x="145" y="70" width="230" height="100" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.6" stroke-dasharray="6 4" />
<text x="260" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">rolling window = now − W</text>
<text x="90" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">evict</text>
<text x="360" y="160" text-anchor="middle" fill="#fde68a" style="font-size: 11px">newest</text>
</g>
</svg>
<div class="sc-card mt-2" style="padding: 0.65rem 0.85rem">
<div class="sc-card-sub" style="font-size: 0.88rem">Best for: password resets, auth attempts, sensitive security actions</div>
</div>
</div>
<div>
<div class="sc-list pros" style="gap: 0.4rem">
<div class="item" style="font-size: 0.95rem; padding: 0.5rem 0.8rem 0.5rem 2.2rem !important">100% precision · zero boundary burst</div>
</div>
<div class="sc-list cons mt-3" style="gap: 0.4rem">
<div class="item" style="font-size: 0.95rem; padding: 0.5rem 0.8rem 0.5rem 2.2rem !important">Memory grows with request volume</div>
<div class="item" style="font-size: 0.95rem; padding: 0.5rem 0.8rem 0.5rem 2.2rem !important">High eviction / sorted-set cost</div>
</div>
<div class="sc-card mt-3" style="padding: 0.7rem 0.85rem">
<div class="sc-card-sub" style="font-size: 0.86rem; line-height: 1.4">
Store each accept timestamp in a sorted set / list.<br>
Drop older than <code>now - window</code>, then count remainder.
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

Sliding Window Log دقیق‌ترین شکل غلتانه. زمان دقیق هر درخواست پذیرفته‌شده رو توی یه Sorted Set یا لیست نگه می‌دارید. موقع ارزیابی، مهرهای قدیمی‌تر از now - window رو دور می‌ریزید و باقی‌مانده رو می‌شمارید.

مزیت بزرگ: دقت تقریباً صددرصد، و نبود آسیب‌پذیری انفجار مرزی. هزینه‌ش هم روشنه. حافظه با حجم درخواست رشد خطی داره و Eviction گرون می‌شه. برای همین معمولاً برای اکشن‌های امنیتی حساس مثل Password Reset و تلاش‌های احراز هویت انتخاب می‌شه. جایی که دقت از هزینه‌ی حافظه مهم‌تره.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Algorithm 3 · Sliding Counter</div>

# Sliding Window Counter: Weighted Approximation

<div class="sc-lead">Two counters + overlap weight — gateway favorite.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div>
<svg viewBox="0 0 440 230" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="50" width="190" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="115" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Previous</text>
<text x="115" y="112" text-anchor="middle" fill="#d5e0ee" style="font-size: 18px" font-weight="800">countₚ</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="230" y="50" width="190" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="325" y="85" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Current</text>
<text x="325" y="112" text-anchor="middle" fill="#d5e0ee" style="font-size: 18px" font-weight="800">countᶜ</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="40" y="165" width="360" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="220" y="195" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">At 25% into minute → weight previous by 75%</text>
</g>
</svg>
</div>
<div>
<div class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-mono" style="font-size: 0.82rem; color: #99f6e4; line-height: 1.45">
Estimated =<br>
(Prev × (1 − overlap)) + Curr
</div>
</div>
<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card good" style="padding: 0.65rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Pros</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Smooths boundary · O(1) memory · 2 counters</div>
</div>
<div class="sc-card bad" style="padding: 0.65rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Cons</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem">Approximate · assumes uniform prior window</div>
</div>
</div>
</div>
</div>

```ts
const overlap = 1 - (elapsedInCurrent / windowMs)
const estimated = previousCount * overlap + currentCount
return estimated < limit ? 'allow' : 'reject'
```

<!--
<div dir="rtl">

Sliding Window Counter بین دقت و حافظه مصالحه می‌کنه. به‌جای نگهداری همه‌ی زمان‌ها، فقط دو تا شمارنده‌ی پنجره‌ی قبلی و فعلی رو نگه می‌دارید و با نسبت هم‌پوشانی وزن می‌دید.

فرمول اینه: Estimated Count = (Previous Count × (1 − Overlap Ratio)) + Current Count. مثال: اگه ۲۵٪ داخل دقیقه‌ی فعلی باشید، دقیقه‌ی قبلی رو با وزن ۷۵٪ حساب می‌کنید. نتیجه انفجار مرزی رو نرم می‌کنه و حافظه O(1) می‌مونه.

عیبش تقریبی بودنه، و فرض توزیع یکنواخت توی پنجره‌ی قبل. با این حال برای خیلی از API Gatewayها انتخاب اصلیه. دقت کافی، هزینه‌ی عملیاتی کم.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Algorithm 4 · Token Bucket</div>

# Token Bucket: Regulated Bursts &amp; Average Rates

<div class="sc-lead">Burst up to capacity C — long-term average locked to refill rate r.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.8rem">
<div>
<svg viewBox="0 0 420 250" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<path d="M150 40 L270 40 L300 200 L120 200 Z" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
<text x="210" y="30" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">capacity C</text>
<!-- tokens -->
<rect x="160" y="120" width="100" height="14" rx="3" fill="#5eead4" opacity="0.85" />
<rect x="160" y="140" width="100" height="14" rx="3" fill="#5eead4" opacity="0.7" />
<rect x="160" y="160" width="100" height="14" rx="3" fill="#5eead4" opacity="0.55" />
<text x="210" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">tokens</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="210" :y1="10" :x2="210" :y2="35" color="#f4c14a" :width="2" flow />
<circle cx="210" cy="8" r="5" fill="#f4c14a" />
<text x="275" y="18" fill="#fde68a" style="font-size: 11px">refill r / sec</text>
</g>
<g class="sc-in" style="--d:.3s">
<ScArrow :x1="210" :y1="200" :x2="210" :y2="230" color="#fb7185" :width="2" />
<text x="210" y="248" text-anchor="middle" fill="#fda4af" style="font-size: 11px">burst drains · empty → reject / delay</text>
</g>
</svg>
</div>
<div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-sub" style="font-size: 0.88rem; line-height: 1.4">
Request costs <code>N</code> tokens.<br>
If enough tokens → allow immediately.<br>
Else → reject or delay.<br>
Weighted ops: cost = 5 tokens.
</div>
</div>
<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card good" style="padding: 0.6rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Pros</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Natural bursts · stable average · weighted costs</div>
</div>
<div class="sc-card bad" style="padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Cons</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Tune C vs r · needs atomic scripts under concurrency</div>
</div>
</div>
</div>
</div>

```ts
tokens = min(C, tokens + (now - last) * r)
if (tokens < cost) return 'reject'
tokens -= cost; last = now; return 'allow'
```

<!--
<div dir="rtl">

Token Bucket برای Burst کنترل‌شده و نرخ می‌انگین عالیه. سطل تا ظرفیت C تا Token نگه می‌داره و با نرخ r به‌طور پیوسته پر می‌شه. هر درخواست N تا Token برمی‌داره. اگه موجود باشه فوراً Allow، وگرنه Reject یا Delay.

این مدل اجازه‌ی موج‌های طبیعی تا سقف ظرفیت رو می‌ده، ولی می‌انگین بلندمدت رو به نرخ پر شدن قفل می‌کنه. هزینه‌ی وزنی هم ساده‌ست. مثلاً یه عملیات ۵ Token. چالش‌ها: تنظیم C در برابر r، و اجرای Atomic زیر همزمانی، معمولاً با Lua Script توی Redis.

</div>
-->

---
layout: default
class: sc
section: Algorithms
---

<div class="sc-kicker">Algorithm 5 · Leaky Bucket</div>

# Leaky Bucket: Traffic Shaping &amp; Smooth Egress

<div class="sc-lead">Erratic in · constant-rate out. Token Bucket bursts; Leaky Bucket smooths.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div>
<svg viewBox="0 0 420 250" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="80" :y1="30" :x2="120" :y2="30" color="#7dd3fc" :width="2" />
<ScArrow :x1="100" :y1="30" :x2="160" :y2="70" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="200" :y1="20" :x2="180" :y2="70" color="#7dd3fc" :width="2" flow />
<ScArrow :x1="240" :y1="35" :x2="200" :y2="70" color="#7dd3fc" :width="2" flow />
<text x="160" y="18" fill="#bae6fd" style="font-size: 11px">bursty ingress</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M120 70 L300 70 L260 170 L160 170 Z" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="210" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">FIFO queue</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="210" :y1="170" :x2="210" :y2="210" color="#34d399" :width="3" flow />
<circle cx="210" cy="220" r="6" fill="#34d399" />
<circle cx="210" cy="238" r="4" fill="#34d399" opacity="0.6" />
<text x="275" y="225" fill="#a7f3d0" style="font-size: 11px">constant leak tick</text>
</g>
</svg>
</div>
<div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1rem">Two modes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.45">
<b style="color:#99f6e4">Queueing / shaping:</b> caller waits for its slot<br>
<b style="color:#fda4af">Non-blocking:</b> schedule future slots; reject when full
</div>
</div>
<div class="sc-grid-2 mt-3" style="gap: 0.55rem">
<div class="sc-card good" style="padding: 0.6rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Pros</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Silky-smooth egress · protects fragile backends</div>
</div>
<div class="sc-card bad" style="padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Cons</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Added latency · inflexible for spiky clients</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

Leaky Bucket کار رو وارد یه صف FIFO می‌کنه و با نرخ ثابت بیرون می‌ریزه. ورودی می‌تونه نامنظم باشه. خروجی تیک‌به‌تیک ثابته.

دو حالت داره. Queueing یا Traffic Shaping که کلاینت منتظر نوبتش می‌مونه. و حالت غیرمسدود که اسلات‌های آینده زمان‌بندی می‌شن و وقتی صف پر باشه Reject می‌کنید.

نقطه‌ی تمایز با Token Bucket همینه. Token Bucket موج رو فوراً تا ظرفیت اجازه می‌ده. Leaky Bucket سرعت ثابت رو به بک‌اند تحمیل می‌کنه. برای سرویس‌های شکننده‌ی قدیمی عالیه، ولی تأخیر اضافه می‌کنه و برای کلاینت‌های خیلی Spiky انعطاف کمتری داره.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trace · Boundary Burst</div>

# Trace: 160 Requests across Window Boundary

<div class="sc-lead">Limit = 100 req/min · 80 at 12:00:59 + 80 at 12:01:00</div>

<div class="sc-grid-3 mt-3" style="gap: 0.65rem">
<div v-click class="sc-card bad" style="padding: 0.8rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Fixed Window</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.4; color: #d5e0ee">
12:00 → 80/100 OK<br>
12:01 → 80/100 OK<br>
<span style="color:#fecaca; font-weight:700">All 160 pass · 2× limit</span>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.8rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Sliding Counter</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.4; color: #d5e0ee">
Blends prev 80 + curr 80<br>
Estimate hits ~160 early<br>
<span style="color:#fde68a; font-weight:700">Starts rejecting</span>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.8rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Token Bucket</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.4; color: #d5e0ee">
C=100 · refill 100/min<br>
Spend 80 → leave 20<br>
+~1.6 in 1s → allow ~21<br>
<span style="color:#a7f3d0; font-weight:700">Reject the rest</span>
</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
<g class="sc-in" style="--d:.1s">
<line x1="60" y1="55" x2="860" y2="55" stroke="#2a3f5c" stroke-width="3" />
<ScArrow :x1="460" :y1="25" :x2="460" :y2="85" color="#fb7185" :width="2" dashed />
<text x="460" y="18" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">12:01:00</text>
<circle cx="380" cy="55" r="10" fill="#a5b4fc" />
<text x="380" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px">80 @ 12:00:59</text>
<circle cx="540" cy="55" r="10" fill="#5eead4" />
<text x="540" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 12px">80 @ 12:01:00</text>
</g>
</svg>

<!--
<div dir="rtl">

حالا همون سناریوی مرزی رو رد کنیم. Limit برابر 100 req/min هست. کلاینت ۸۰ درخواست توی 12:00:59 می‌فرسته و یه ثانیه بعد، توی 12:01:00، ۸۰ تای دیگه. جمعاً ۱۶۰ درخواست توی حدود دو ثانیه.

توی Fixed Window هر دو پنجره جداگانه زیر سقفن. هر دو OK می‌شن و هر ۱۶۰ تا عبور می‌کنن. عملاً دو برابر Limit. توی Sliding Counter ترکیب وزنی ۸۰ قبلی و ۸۰ فعلی تخمین رو زود به حدود ۱۶۰ می‌رسونه و رد کردن شروع می‌شه.

توی Token Bucket با ظرفیت ۱۰۰ و پر شدن 100/min، اول ۸۰ تا خرج می‌شه و ۲۰ تا می‌مونه. حدود یه ثانیه بعد تقریباً ۱٫۶ Token برمی‌گرده، پس حدود ۲۱ درخواست دیگه Allow می‌شه و بقیه رد. همین ردپا نشون می‌ده انتخاب الگوریتم فقط سلیقه نیست.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Selection · Decision Matrix</div>

# Practical Algorithm Selection Guide

<div class="sc-lead">Pick for accuracy, memory, and the traffic shape you must protect.</div>

<table class="sc-table flat mt-2" style="font-size: 0.88rem">
<thead>
<tr>
<th>Algorithm</th>
<th>Boundary</th>
<th>Memory</th>
<th>Good for</th>
</tr>
</thead>
<tbody>
<tr class="sc-in" style="--d:.06s">
<td>Fixed Window</td>
<td><span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Low accuracy</span></td>
<td><span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Minimal</span></td>
<td>Simple billing quotas</td>
</tr>
<tr class="sc-in" style="--d:.1s">
<td>Sliding Log</td>
<td><span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">High</span></td>
<td><span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">High</span></td>
<td>Sensitive security / low volume</td>
</tr>
<tr class="sc-in" style="--d:.14s">
<td>Sliding Counter</td>
<td><span class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Med–High</span></td>
<td><span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Low</span></td>
<td>General API gateways</td>
</tr>
<tr class="sc-in" style="--d:.18s">
<td>Token Bucket</td>
<td><span class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Burst/rate</span></td>
<td><span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Low</span></td>
<td>Public APIs &amp; weighted costs</td>
</tr>
<tr class="sc-in" style="--d:.22s">
<td>Leaky Bucket</td>
<td><span class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(125,211,252,0.45); color: #bae6fd">Constant egress</span></td>
<td><span class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Queue</span></td>
<td>Fragile downstream backends</td>
</tr>
</tbody>
</table>

<!--
<div dir="rtl">

برای انتخاب عملی: اگه سهمیه‌ی صورتحساب ساده‌ایه و انفجار مرزی قابل تحمله، Fixed Window کافیه. برای امنیت حساس و حجم پایین، Sliding Log. برای API Gateway عمومی، Sliding Counter تعادل خوبی می‌ده.

برای APIهای عمومی و هزینه‌ی وزنی، Token Bucket پیش‌فرض قویه. اگه بک‌اند شکننده دارید و خروجی کاملاً صاف می‌خواید، Leaky Bucket. توی مصاحبه‌ی طراحی سیستم هم همین ماتریس رو به‌عنوان پیش‌فرض‌های قابل دفاع به خاطر بسپارید.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Distributed · Central Store</div>

# Distributed Limiting: Centralized Stores

<div class="sc-lead">Local counters split the budget — callers spray nodes and bypass limits.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="140" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="110" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">GW node A</text>
<rect x="40" y="110" width="140" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="110" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">GW node B</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="190" :y1="60" :x2="320" :y2="60" color="#5eead4" :width="2" />
<ScArrow :x1="190" :y1="140" :x2="320" :y2="140" color="#5eead4" :width="2" />
<rect x="330" y="55" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Shared store</text>
<text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Redis · Memcached · DynamoDB · FoundationDB</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="600" :y1="100" :x2="700" :y2="100" color="#34d399" :width="2" />
<rect x="710" y="60" width="170" height="80" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="795" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Atomic txn</text>
<text x="795" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">INCR / Lua scripts</text>
</g>
</svg>

<div class="sc-grid-2 mt-3" style="gap: 0.7rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-sub" style="font-size: 0.88rem; line-height: 1.4">
Fixed Window → <code>INCR</code> + <code>EXPIRE</code><br>
Token Bucket &amp; Sliding Window → atomic Redis Lua
</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-card-sub" style="font-size: 0.88rem; line-height: 1.4">
Trade-off: global consistency vs <b style="color:#fde68a">+1–3 ms</b> and central availability risk
</div>
</div>
</div>

<!--
<div dir="rtl">

توی دنیای چند نمونه‌ای، وضعیت محلی کافی نیست. هر نود شمارنده‌ی خودش رو داره و کلاینت با پاشیدن ترافیک بین نودها سقف رو دور می‌زنه. راه‌حل رایج یه لایه‌ی کش مشترکه: Redis، Memcached، DynamoDB، یا FoundationDB.

برای Fixed Window معمولاً INCR و EXPIRE کافیه. برای Token Bucket و Sliding Window به اسکریپت Lua اتمی توی Redis نیاز دارید تا Race نخوره. بهایش هم روشنه: سازگاری سراسری سخت‌گیرانه، در ازای حدود ۱ تا ۳ می‌لی‌ثانیه تأخیر شبکه، و ریسک در دسترس نبودن همون مرکز.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Distributed · Scale Patterns</div>

# Scaling Beyond a Single Central Store

<div class="sc-lead">Exact global consistency across regions is rarely worth the latency tax.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.95rem">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.05rem 0.4rem">Local + periodic sync</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.45; color: #d5e0ee">
Nodes get local sub-budgets<br>
Sync with a coordinator periodically<br>
Low latency · high resilience<br>
Allows minor transient overages
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.95rem">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.05rem 0.4rem">Sharded limiters</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.45; color: #d5e0ee">
Hash key → rate-limiting shard<br>
High throughput<br>
Risk: hot tenant keys bottleneck one shard
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.26s; padding: 0.8rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem; color: #c7d2fe">Multi-region pragmatism</div>
<div class="sc-card-sub mt-2" style="font-size: 0.92rem; line-height: 1.45">
Cross-region locking on every request is prohibitive.
Prefer region-local quotas, home-region pinning, or global coordination only for high-value / billing limits.
</div>
</div>

<!--
<div dir="rtl">

وقتی یه فروشگاه مرکزی کافی نیست، دو تا الگوی رایج می‌اد. اول: Limiterهای محلی با همگام‌سازی دوره‌ای. هر نود یه زیربودجه می‌گیره، گاه‌به‌گاه با هماهنگ‌کننده Sync می‌کنه. تأخیر کم، تاب‌آوری بالا، و کمی اضافه‌مصرف گذرا قابل قبوله.

دوم: Sharded Limiter. Key رو hash می‌کنید روی شاردهای مخصوص محدودیت نرخ. توان عملیاتی بالا، ولی Hot Key یه Tenant بزرگ می‌تونه یه شارد رو گلوگاه کنه.

توی چند منطقه، قفل سراسری روی هر درخواست معمولاً ارزشش رو نداره. راه‌حل عملی: سهمیه‌ی منطقه‌ای، پین کردن به Home Region، یا هماهنگی سراسری فقط برای محدودیت‌های باارزش و صورتحساب.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Production · State Failures</div>

# Production Failure Modes: State &amp; Concurrency

<div class="sc-lead">The bugs that quietly melt rate-limiting clusters.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div v-click class="sc-card bad" style="padding: 0.75rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Race · naive</div>

```ts
// BROKEN: read → check → write
const n = await get(key)
if (n < limit) await set(key, n + 1) // race!
```
</div>
<div v-click class="sc-card good" style="padding: 0.75rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Atomic fix</div>

```ts
// OK: single atomic script / txn
return await redis.eval(lua, key, cost)
```
</div>
</div>

<div class="sc-grid-3 mt-3" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem">Missing TTL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Keys without expiry stay forever → eventual OOM</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.95rem">Hot keys</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Huge tenants / shared NAT overwhelm one partition</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.7rem 0.75rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-card-title" style="font-size: 0.95rem; color: #a7f3d0">Mitigations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Local cache dampening · dynamic sub-key splitting</div>
</div>
</div>

<!--
<div dir="rtl">

توی production، سه تا Failure Mode کلاسیک دیده می‌شه. اول Race Condition: خوندن، چک کردن، بعد نوشتن غیراتمی، اجازه می‌ده چند تا درخواست همزمان سقف رو رد کنن. درمان: اسکریپت یا تراکنش اتمی.

دوم، کلید بدون TTL. توی RAM می‌مونه و کم‌کم خوشه‌ی Rate Limiter رو با OOM می‌کشه. سوم، Hot Key. یه Tenant سازمانی عظیم یا IPهای NAT مشترک یه پارتیشن Redis رو له می‌کنن.

کم کردن ریسک Hot Key: محدودیت دوطبقه با Cache محلی برای دمپ کردن موج، یا شکستن پویای کلید به زیرکلیدها. اینا همون ریسک‌های عملیاتی‌ان که خوشه‌ها رو شب‌ها از کار می‌ندازن.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Resilience · Policy</div>

# Resilience: Clock Skew &amp; Limiter Failures

<div class="sc-lead">Fail open vs fail closed must be an intentional policy — never a timeout accident.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="180" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="130" y="122" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Limiter timeout</text>
<text x="130" y="144" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">store unreachable</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="230" :y1="125" :x2="300" :y2="125" color="#5eead4" :width="2" />
<rect x="310" y="80" width="220" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="420" y="115" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Policy check</text>
<text x="420" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Public read vs Auth / Pay / AI</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="540" :y1="100" :x2="600" :y2="100" color="#34d399" :width="2" />
<ScArrow :x1="540" :y1="150" :x2="600" :y2="150" color="#fb7185" :width="2" />
<rect x="610" y="55" width="270" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.5" />
<text x="745" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Fail Open · allow</text>
<text x="745" y="106" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">uptime for public reads</text>
<rect x="610" y="140" width="270" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="745" y="170" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Fail Closed · reject</text>
<text x="745" y="191" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">payments · login · AI APIs</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.65rem 0.8rem">
<div class="sc-card-sub" style="font-size: 0.86rem">Clock skew: prefer store timestamps + monotonic local clocks</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-sub" style="font-size: 0.86rem">Hybrid: fall back to local in-memory emergency budgets</div>
</div>
</div>

<!--
<div dir="rtl">

Clock Skew بین نودها محاسبه‌ی پنجره رو کج می‌کنه. بهتره به زمان فروشگاه مرکزی و ساعت‌های یکنوای محلی تکیه کنید، نه دیوارساعت‌های ناهم‌تراز.

وقتی خودِ فروشگاه Rate Limiter می‌میره، دو تا سیاست دارید. Fail Open ترافیک رو راه می‌ده. برای APIهای خواندنی عمومی uptime رو حفظ می‌کنه، ولی پایین‌دست رو در معرض اضافه‌بار می‌ذاره. Fail Closed رد می‌کنه. برای تراکنش مالی، ورود، و APIهای AI امن‌تره، ولی دسترسی کاربر رو می‌بُره.

دفاع ترکیبی: وقتی مرکز در دسترس نیست، به بودجه‌ی اضطراری In-Memory محلی برگرد. مهم اینه که Fail Open یا Fail Closed تصمیم معماری باشه، نه تصادف Timeout.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">HTTP · Client Contract</div>

# The 429 Contract &amp; Standard Headers

<div class="sc-lead">Throttled clients need a clear, machine-readable pacing protocol.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card" style="padding: 0.75rem 0.9rem; font-family: var(--slidev-font-mono); font-size: 0.78rem; line-height: 1.55; color: #d5e0ee">
<div style="color:#fda4af; font-weight:700">HTTP/1.1 429 Too Many Requests</div>
<div style="color:#93a6bd">Retry-After: 12</div>
<div style="color:#93a6bd">RateLimit-Limit: 100</div>
<div style="color:#93a6bd">RateLimit-Remaining: 0</div>
<div style="color:#93a6bd">RateLimit-Reset: 12</div>
<div style="color:#5eead4">RateLimit / RateLimit-Policy</div>
<div class="mt-2" style="color:#c7d2fe">{ "error": "rate_limited" }</div>
</div>
<div>
<div class="sc-list" style="gap: 0.4rem">
<div class="item" style="font-size: 0.92rem; padding: 0.5rem 0.8rem 0.5rem 2.1rem !important">Status: <code>429 Too Many Requests</code></div>
<div class="item" style="font-size: 0.92rem; padding: 0.5rem 0.8rem 0.5rem 2.1rem !important"><code>Retry-After</code>: date or delta-seconds</div>
<div class="item" style="font-size: 0.92rem; padding: 0.5rem 0.8rem 0.5rem 2.1rem !important">Limit · Remaining · Reset headers</div>
<div class="item" style="font-size: 0.92rem; padding: 0.5rem 0.8rem 0.5rem 2.1rem !important">Client duty: jittered exponential backoff</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

قرارداد کلاینت با سرور محدودشده، 429 Too Many Requests هست. Retry-After می‌گه چه زمانی می‌شه دوباره زد. به‌صورت تاریخ مطلق یا ثانیه‌ی دلتا. هدرهای مدرن ساخت‌یافته مثل RateLimit و RateLimit-Policy، و هدرهای سنتی RateLimit-Limit، RateLimit-Remaining، و RateLimit-Reset بودجه‌ی باقی‌مانده رو روشن می‌کنن.

وظیفه‌ی کلاینت فقط خوندن اینا نیست. باید Exponential Backoff با Jitter داشته باشه تا همه‌ی کلاینت‌ها هم‌زمان به سرور نکوبن و Retry Storm نسازن. این قرارداد همون چیزیه که از چکش‌کاری بی‌وقفه‌ی سرور جلوگیری می‌کنه.

</div>
-->

---
layout: default
class: sc
section: AI
---

<div class="sc-kicker">AI Workloads · Cost Asymmetry</div>

# Rate Limiting AI Workloads: Cost Asymmetry

<div class="sc-lead">One heavy LLM call can outweigh hundreds of tiny metadata reads.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card" style="padding: 0.85rem 0.95rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.04rem 0.4rem; border-color: rgba(125,211,252,0.45); color: #bae6fd">Request A</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">200 input tokens</div>
<div class="sc-card-sub mt-1" style="font-size: 0.9rem">Cheap classification · ~20 ms</div>
</div>
<div class="sc-card bad" style="padding: 0.85rem 0.95rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Request B</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem; color: #fecaca">200,000 tokens</div>
<div class="sc-card-sub mt-1" style="font-size: 0.9rem">+ RAG + tools + 4,000 streamed tokens · minutes</div>
</div>
</div>

<div class="sc-chips mt-4" style="gap: 0.45rem">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">Input tokens / min</span>
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">Output tokens / min</span>
<span class="sc-chip" style="font-size: 0.78rem; padding: 0.2rem 0.65rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Concurrency slots</span>
<span class="sc-chip" style="font-size: 0.78rem; padding: 0.2rem 0.65rem; border-color: rgba(251,113,133,0.45); color: #fda4af">Vector / tool calls</span>
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">$ / day guardrails</span>
</div>

<!--
<div dir="rtl">

توی Workloadهای AI، شمردن درخواست کاملاً می‌شکنه. درخواست A ممکنه ۲۰۰ Token ورودی برای یه دسته‌بندی ارزون توی ۲۰ می‌لی‌ثانیه باشه. درخواست B دویست‌هزار Token به‌علاوه‌ی RAG، اجرای Tool، و چهارهزار Token استریم‌شده توی چند دقیقه.

اگه هر دو رو یه واحد بشمارید، بودجه‌تون بی‌معنی می‌شه. محدودیت چندبُعدی لازمه: Input Tokens بر دقیقه، Output Tokens بر دقیقه، همزمانی اسلات‌های اجرای مدل، کوئری‌های Vector Search و فراخوانی ابزار خارجی، و گاردریل مالی مثل دلار بر روز برای هر Workspace. هزینه‌ی نامتقارن، قلب طراحی Rate Limit برای Generative AI هست.

</div>
-->

---
layout: default
class: sc
section: AI
---

<div class="sc-kicker">AI Workloads · Streaming &amp; Privacy</div>

# AI Streaming &amp; Rate Limit Observability

<div class="sc-lead">Long-lived streams hold compute — and logs must never leak prompts.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="240" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="160" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Admission gate</text>
<text x="160" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">arrival rate · start limit</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="295" :y1="105" :x2="370" :y2="105" color="#5eead4" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="390" y="50" width="260" height="110" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="520" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Active stream slots</text>
<text x="520" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">SSE / chunked · concurrency</text>
</g>
<g class="sc-in" style="--d:.34s">
<ScArrow :x1="665" :y1="105" :x2="730" :y2="105" color="#a5b4fc" :width="2.2" />
<rect x="740" y="60" width="140" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="810" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Metadata</text>
<text x="810" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no raw prompts</text>
</g>
</svg>

<div class="sc-card mt-3" style="padding: 0.7rem 0.95rem">
<div class="sc-card-sub" style="font-size: 0.9rem; line-height: 1.45">
Log only: <code>tenant_id</code>, <code>model</code>, <code>input_tokens</code>, <code>output_tokens</code>, <code>decision</code>, <code>request_id</code>
— never raw prompts, completions, or embeddings.
</div>
</div>

<!--
<div dir="rtl">

استریم SSE یا جواب Chunked، اتصال و Compute رو برای مدت طولانی اشغال می‌کنه. فقط محدود کردن نرخ ورود کافی نیست. باید دو تا سقف داشته باشید: نرخ ورود برای شروع کار، و همزمانی اسلات‌های استریم فعال.

توی مشاهده‌پذیری هم خطر حریم خصوصی جدیه. برای دیباگ Rate Limit هرگز پرامپت خام، Completion، یا Embedding رو لاگ نکنید. فقط فراداده: tenant_id، model، input_tokens، output_tokens، decision، و request_id. اتصال طولانی‌عمر و نشت PII دو تا دام عملیاتی رایج توی سیستم‌های AI هستن.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Design · Checklist</div>

# Rate Limiting Design Checklist

<div class="sc-lead">Ten questions before you ship a limiter to production.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem 1rem; font-size: 0.92rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">1.</b> What exact resource is constrained?</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">2.</b> What is the limiter key?</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">3.</b> What is the unit of work?</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">4.</b> Overflow: 429 · queue · drop priority?</div>
<div class="sc-card sc-in" style="--d:.17s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">5.</b> Are retries safe (idempotent)?</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">6.</b> Do failed requests count?</div>
<div class="sc-card sc-in" style="--d:.23s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">7.</b> Scope: global · regional · local?</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">8.</b> Fail open or fail closed?</div>
<div class="sc-card sc-in" style="--d:.29s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">9.</b> Headers &amp; telemetry exposed?</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.55rem 0.75rem"><b style="color:#fde68a">10.</b> Dashboards for drops &amp; hot keys?</div>
</div>

<!--
<div dir="rtl">

این چک‌لیست رو مثل چارچوب خلاصه‌ی پیاده‌سازی production بخونید. اول بپرسید دقیقاً کدوم منبع تنگه. Key چیه؟ IP، کاربر، Tenant، یا مرکب؟ واحد کار شمارشِ، وزن، بایت، Token، یا دلار؟

روی سرریز چیکار می‌کنید: 429، صف و تأخیر، یا افت اولویت؟ آیا Retry امن و Idempotent هست؟ درخواست‌های شکست‌خورده از سهمیه کم می‌شن؟ دامنه سراسریه، منطقه‌ای، یا محلی سرویس؟ سیاست شکست Fail Open هست یا Fail Closed؟ هدر و تله‌متری به کلاینت می‌دید؟ و آیا داشبورد و هشدار برای نرخ حذف و Hot Key دارید؟

اگه این ده سؤال جواب روشن داشته باشن، Rate Limiter شما دیگه یه شمارنده‌ی اتفاقی نیست. یه قرارداد معماریه.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing · Takeaways</div>

# Synthesis &amp; Architectural Takeaways

<div class="sc-lead">Capacity protection · cost defense · API contract.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.8rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Default APIs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; color: #d5e0ee">Token Bucket for public APIs</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.8rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.04rem 0.4rem">Strict gateways</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; color: #d5e0ee">Sliding Counter when edges matter</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.8rem 0.85rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.04rem 0.4rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Distributed</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; color: #d5e0ee">Atomic updates · explicit FO/FC · Retry-After</div>
</div>
</div>

<div class="sc-card sc-in mt-4" style="--d:.3s; padding: 0.95rem 1.1rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Challenge: In a B2B SaaS with multi-tenant AI agents, how would you structure<br>
the composite limiter key and the failure policy?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی: Rate Limiting محافظت از ظرفیته، دفاع هزینه است، و یه قرارداد API. برای API عمومی پیش‌فرض خوب Token Bucket هست. برای دروازه‌های سخت‌گیرتر Sliding Counter. از روز اول برای شکست توزیع‌شده طراحی کنید: به‌روزرسانی اتمی، سیاست صریح Fail Open یا Fail Closed، و هدر Retry-After.

سؤال پایانی برای شما: توی یه B2B SaaS با Agentهای AI چندمستأجری، Key مرکب محدودیت رو چطور می‌چینید و سیاست شکست رو چی می‌ذارید؟ روی Tenant، مدل، مسیر، و بودجه‌ی دلاری فکر کنید. و بگید وقتی فروشگاه مرکزی قطع شد، کدوم مسیرها باز می‌مونن و کدوم‌ها باید بسته بشن.

ممنون که تا پایان همراه بودید. برید همین چارچوب رو روی سیستم خودتون پیاده کنید.

</div>
-->
