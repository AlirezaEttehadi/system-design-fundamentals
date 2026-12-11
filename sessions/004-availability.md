---
theme: default
title: Availability
info: |
  Availability — System Design Fundamentals.
  A Persian-narrated video explaining what availability means, how to measure it, and how to keep an online store online during failures.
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
  ogTitle: Availability
  ogDescription: System Design Fundamentals — keeping systems online during failures
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 04</div>
<h1>Availability</h1>
<div class="mt-4 text-2xl muted leading-snug">Keeping systems online during failures</div>
<div class="sc-chips mt-6">
<span class="sc-chip good">Uptime</span>
<span class="sc-chip teal">Redundancy</span>
<span class="sc-chip gold">Failover</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<circle cx="250" cy="170" r="138" fill="rgba(52,211,153,0.06)" stroke="rgba(52,211,153,0.22)" stroke-width="2" stroke-dasharray="6 8" />
<circle cx="250" cy="170" r="98" fill="rgba(52,211,153,0.08)" stroke="rgba(52,211,153,0.35)" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.25s">
<path d="M250 86 L312 112 V168 C312 214 285 244 250 258 C215 244 188 214 188 168 V112 Z" fill="rgba(16,27,43,0.94)" stroke="#34d399" stroke-width="3" stroke-linejoin="round" />
<path d="M206 172 H224 L236 144 L252 198 L266 158 L276 172 H294" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
</g>
<g class="sc-in" style="--d:.45s">
<ScGlyph kind="lb" :x="84" :y="170" :scale="0.72" label="Traffic" :labelSize="14" />
<ScGlyph kind="app" :x="416" :y="112" :scale="0.68" label="Node A" :labelSize="14" />
<ScGlyph kind="app" :x="416" :y="228" :scale="0.68" label="Node B" :labelSize="14" />
<ScArrow :x1="114" :y1="170" :x2="184" :y2="170" color="#5eead4" flow />
<ScArrow :x1="316" :y1="150" :x2="386" :y2="118" color="#34d399" flow />
<ScArrow :x1="316" :y1="190" :x2="386" :y2="222" color="#34d399" flow />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی چهارم. توی این ویدیو می‌خوایم درباره‌ی Availability توی System Design حرف بزنیم.

جلسه‌ی قبل دیدیم چطور یه سیستم رو scale کنیم تا ترافیک بیشتری رو تحمل کنه. ولی تحمل کردن ترافیک بیشتر، و آنلاین موندن وقتی یه بخشی از سیستم خراب می‌شه، دو تا مسئله‌ی جدا هستن.

Availability یعنی مطمئن بشیم وقتی userها به سرویس ما نیاز دارن، سیستم در دسترسه و جواب می‌ده. حتی وقتی یه سخت‌افزار از کار می‌افته، یه سرور crash می‌کنه، یا یکی از dependencyها کند می‌شه.

برای اینکه مفهوم‌ها به هم وصل بمونن، کل این جلسه یه مثال رو جلو می‌بریم: یه online store. بذارید اول ببینیم مسئله‌ی Availability دقیقاً از کجا شروع می‌شه.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">The Online Store</div>

# The Availability Problem

<div class="sc-lead">One component fails — and the <b>entire store goes offline</b>.</div>

<svg viewBox="0 0 880 265" class="sc-svg mt-2">
<ScGlyph kind="user" :x="85" :y="125" :scale="1.15" label="Shoppers" />
<ScArrow :x1="85" :y1="108" :x2="395" :y2="108" :gap1="46" :gap2="52" color="#f87171" dashed label="Requests failing" :ly="-14" />
<ScArrow :x1="85" :y1="142" :x2="395" :y2="142" :gap1="46" :gap2="52" color="#f87171" dashed />
<g>
<ScGlyph kind="app" :x="445" :y="125" :scale="1.2" state="hot" label="1 App Server" sub="Crashed" />
<circle cx="484" cy="88" r="16" fill="#ef4444" stroke="#071018" stroke-width="3" />
<path d="M477 81 L491 95 M491 81 L477 95" stroke="#fff" stroke-width="3" stroke-linecap="round" />
</g>
<ScArrow :x1="445" :y1="125" :x2="755" :y2="125" :gap="52" color="#475a73" dashed label="No traffic" :ly="-14" />
<g>
<ScGlyph kind="db" :x="755" :y="125" :scale="1.2" label="1 Database" sub="Healthy" />
<circle cx="794" cy="88" r="16" fill="#34d399" stroke="#071018" stroke-width="3" />
<path d="M786 88 L792 94 L803 82" fill="none" stroke="#071018" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
</g>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip">1 App Server · 1 Database</span>
<span class="sc-chip bad">Server crashes → Store offline</span>
<span class="sc-chip good">Goal: Stay online during component failures</span>
</div>

<!--
<div dir="rtl">

فرض کنید یه online store ساده داریم. فقط یه App Server و یه Database. توی حالت عادی، خریدارها request می‌فرستن، App Server درخواست رو پردازش می‌کنه و از Database می‌خونه یا توش می‌نویسه.

حالا فرض کنید همین یه App Server کرش کنه. توی این لحظه Database سالمه. اطلاعات محصول‌ها و سفارش‌ها سر جاشه و مشکلی نداره. ولی برای user چی می‌شه؟ فروشگاه offline شده و هیچ requestای جواب نمی‌گیره.

این همون هسته‌ی Availability هست. توی سیستم واقعی، componentها دیر یا زود خراب می‌شن. هدف ما اینه که حتی وقتی یه component از کار می‌افته، سرویس همچنان در دسترس بمونه.

قبل از راه‌حل‌ها، بذارید مرز Availability رو با دو تا مفهوم نزدیکش جدا کنیم.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Three Distinct Properties</div>

# Availability vs. Scalability vs. Reliability

<table class="sc-table mt-2" style="font-size: 1.2rem">
<thead>
<tr>
<th>Property</th>
<th>Core Question</th>
<th>Online Store Example</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td style="color: var(--sc-app)">Scalability</td>
<td>Can it handle more load?</td>
<td>Handling a traffic spike during a sale</td>
</tr>
<tr v-click="2">
<td style="color: var(--sc-good)">Availability</td>
<td>Can users access the system?</td>
<td>Surviving an app server crash</td>
</tr>
<tr v-click="3">
<td style="color: var(--cache-gold)">Reliability</td>
<td>Does it behave correctly?</td>
<td>Calculating correct order totals</td>
</tr>
</tbody>
</table>

<div v-click="4" class="sc-grid-2 mt-5">
<div class="sc-card bad">
<div class="sc-card-title">Available, not Reliable</div>
<div class="sc-card-sub">Store is online and responding, but computes wrong order totals.</div>
</div>
<div class="sc-card bad">
<div class="sc-card-title">Scalable, not Available</div>
<div class="sc-card-sub">Handles heavy sale traffic well, but one server crash brings it down.</div>
</div>
</div>

<!--
<div dir="rtl">

سه تا کلمه‌ی Scalability، Availability و Reliability خیلی وقت‌ها کنار هم میان، ولی هر کدوم یه سؤال جدا رو جواب می‌ده.

Scalability می‌پرسه: سیستم می‌تونه load بیشتر رو تحمل کنه؟ مثلاً توی فروشگاه آنلاین ما، وقتی یه sale برگزار می‌شه و ترافیک بالا می‌ره، سیستم کشش داره؟

Availability می‌پرسه: userها می‌تونن به سیستم دسترسی داشته باشن؟ مثلاً اگه یه App Server کرش کنه، فروشگاه هنوز بالاست؟

Reliability می‌پرسه: سیستم کارش رو درست انجام می‌ده؟ مثلاً جمع مبلغ سفارش‌ها رو دقیق و بدون خطا حساب می‌کنه؟

حواستون باشه اینا یکی نیستن. یه سیستم می‌تونه available باشه، سایت باز بشه و جواب بده، ولی reliable نباشه، چون مبلغ سفارش رو اشتباه حساب می‌کنه. یه سیستم دیگه می‌تونه سریع و scalable باشه، ولی با خراب شدن یه سرور کلش از کار بیفته و available نباشه.

حالا که تعریف Availability روشنه، ببینیم چطور اندازه‌گیریش کنیم.

</div>
-->

---
layout: default
class: sc
section: Measuring
---

<div class="sc-kicker">Measuring Uptime</div>

# Measuring Availability

<div class="sc-card flex items-center justify-between gap-4" style="padding: 0.9rem 1.4rem">
<div class="text-sm muted uppercase tracking-widest">Formula</div>
<div class="sc-mono text-2xl font-bold" style="color: var(--cache-gold)">Availability = Uptime / (Uptime + Downtime)</div>
</div>

<div class="sc-lead mt-4">Measure <b>per operation</b> — a whole-store average hides outages.</div>

<table class="sc-table mt-2" style="font-size: 1.15rem">
<thead>
<tr>
<th>Store Operation</th>
<th>Status</th>
<th>User Impact</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color: var(--sc-ink)">Browse</td>
<td><span class="sc-chip good" style="font-size: 0.9rem; padding: 0.2rem 0.7rem">Up</span></td>
<td>Shoppers can view products</td>
</tr>
<tr>
<td style="color: var(--sc-ink)">Add to Cart</td>
<td><span class="sc-chip good" style="font-size: 0.9rem; padding: 0.2rem 0.7rem">Up</span></td>
<td>Shoppers can add items</td>
</tr>
<tr v-click="1">
<td style="color: #fecaca">Checkout</td>
<td><span class="sc-chip bad" style="font-size: 0.9rem; padding: 0.2rem 0.7rem">Down</span></td>
<td style="color: #fecaca">No orders can be completed</td>
</tr>
</tbody>
</table>

<div v-click="1" class="sc-chips mt-3">
<span class="sc-chip bad">Whole-store average looks healthy — yet Checkout is broken</span>
</div>

<!--
<div dir="rtl">

فرمول پایه‌ی Availability ساده‌ست. Uptime تقسیم بر مجموع Uptime و Downtime. یعنی چه درصدی از زمان، سیستم در دسترس بوده.

یه نکته‌ی مهم این وسط هست. یه عدد میانگین برای کل فروشگاه می‌تونه گمراه‌کننده باشه. بهتره Availability رو برای هر operation جدا اندازه بگیرید.

فروشگاه خودمون رو ببینید. سه تا operation اصلی داریم: Browse، Add to Cart و Checkout. فرض کنید Browse و Add to Cart سالمن، ولی Checkout از کار افتاده.

چون بیشتر ترافیک فروشگاه روی Browse هست، اگه یه میانگین کلی برای کل سایت بگیرید، عدد Availability ممکنه خیلی خوب به نظر بیاد. در حالی که توی عمل هیچ مشتری‌ای نمی‌تونه خریدش رو نهایی کنه و فروشگاه هیچ فروشی نداره.

پس همیشه Availability رو per operation اندازه بگیرید، تا outage روی مسیرهای حیاتی مثل Checkout زیر میانگین قایم نشه.

</div>
-->

---
layout: default
class: sc
section: Measuring
---

<div class="sc-kicker">The Nines Scale</div>

# The Nines Scale

<div class="sc-lead">Each extra nine cuts allowed downtime by <b>~10×</b> — and raises cost and complexity.</div>

<div class="grid items-center gap-6 mt-2" style="grid-template-columns: 1.25fr 1fr">
<svg viewBox="0 0 520 275" class="sc-svg">
<!-- 99.9% -->
<text x="10" y="38" style="font-size:18px" font-weight="700" fill="#fde68a">99.9%</text>
<text x="10" y="58" style="font-size:13px" fill="#93a6bd">3 nines</text>
<rect x="115" y="18" width="380" height="44" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2" />
<text x="305" y="46" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#fde68a">~8.8 hours / year</text>

<!-- ~10x -->
<text x="150" y="92" style="font-size:13px" font-weight="700" fill="#5eead4">↓ ~10× less downtime</text>

<!-- 99.99% -->
<g v-click="1">
<text x="10" y="132" style="font-size:18px" font-weight="700" fill="#99f6e4">99.99%</text>
<text x="10" y="152" style="font-size:13px" fill="#93a6bd">4 nines</text>
<rect x="115" y="112" width="170" height="44" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
<text x="298" y="140" style="font-size:17px" font-weight="700" fill="#99f6e4">~53 minutes / year</text>
<text x="150" y="186" style="font-size:13px" font-weight="700" fill="#34d399">↓ ~10× less downtime</text>
</g>

<!-- 99.999% -->
<g v-click="2">
<text x="10" y="226" style="font-size:18px" font-weight="700" fill="#a7f3d0">99.999%</text>
<text x="10" y="246" style="font-size:13px" fill="#93a6bd">5 nines</text>
<rect x="115" y="206" width="36" height="44" rx="8" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="2" />
<text x="166" y="234" style="font-size:17px" font-weight="700" fill="#a7f3d0">~5 minutes / year</text>
</g>
</svg>

<div class="grid gap-3">
<div class="sc-card">
<div class="sc-card-title" style="color: var(--cache-gold)">3 Nines · Monitoring</div>
<div class="sc-card-sub">Alerting and recovery can still involve humans.</div>
</div>
<div v-click="1" class="sc-card">
<div class="sc-card-title" style="color: var(--cache-teal)">4 Nines · Auto-Failover</div>
<div class="sc-card-sub">Redundancy and automated failover are needed.</div>
</div>
<div v-click="2" class="sc-card good">
<div class="sc-card-title" style="color: var(--sc-good)">5 Nines · No Human in the Loop</div>
<div class="sc-card-sub">High cost &amp; complexity: automated recovery everywhere.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

توی صنعت معمولاً Availability رو با مقیاس «nines» می‌گن. هر نُه‌ای که به درصد اضافه می‌شه، زمان مجاز downtime توی سال رو تقریباً ده برابر کمتر می‌کنه.

۹۹.۹ درصد یعنی ۳ نُه، حدود ۸.۸ ساعت downtime مجاز در سال. توی این سطح، monitoring خوب و مداخله‌ی سریع تیم مهندسی هنوز می‌تونه جواب بده.

۹۹.۹۹ درصد یعنی ۴ نُه، حدود ۵۳ دقیقه در سال. اینجا دیگه نمی‌شه منتظر بمونید یکی بیدار بشه و دستی سرور رو برگردونه. به redundancy و automated failover نیاز داریم.

و ۹۹.۹۹۹ درصد یعنی ۵ نُه، فقط حدود ۵ دقیقه توی کل یه سال. توی این سطح تقریباً جایی برای human-in-the-loop نمی‌مونه، و هزینه و پیچیدگی سیستم برای redundancy، automation و monitoring خیلی بالا می‌ره.

حالا ببینیم وقتی چند component کنار هم قرار می‌گیرن، عدد Availability کل سیستم چطور حساب می‌شه.

</div>
-->

---
layout: default
class: sc
section: Failure Math
---

<div class="sc-kicker">Dependent Chain</div>

# Components in Series

<div class="sc-lead">Every required component is a <b>point of failure</b>.</div>

<svg viewBox="0 0 880 230" class="sc-svg mt-2">
<ScGlyph kind="user" :x="60" :y="105" :scale="0.85" label="User" :labelSize="15" />
<ScArrow :x1="60" :y1="105" :x2="230" :y2="105" :gap="38" color="#7dd3fc" flow />

<ScGlyph kind="lb" :x="230" :y="105" :scale="1" label="Web" sub="99.9%" />
<text x="340" y="114" text-anchor="middle" style="font-size:28px" font-weight="800" fill="#f4c14a">×</text>
<ScArrow :x1="230" :y1="105" :x2="450" :y2="105" :gap="44" color="#6d829b" />

<ScGlyph kind="app" :x="450" :y="105" :scale="1" label="App" sub="99.9%" />
<text x="560" y="114" text-anchor="middle" style="font-size:28px" font-weight="800" fill="#f4c14a">×</text>
<ScArrow :x1="450" :y1="105" :x2="670" :y2="105" :gap="44" color="#6d829b" />

<ScGlyph kind="db" :x="670" :y="105" :scale="1" label="Database" sub="99.9%" />

<g v-click="1">
<rect x="745" y="70" width="128" height="72" rx="14" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2" />
<text x="809" y="102" text-anchor="middle" style="font-size:14px" font-weight="700" fill="#fecaca">TOTAL</text>
<text x="809" y="128" text-anchor="middle" style="font-size:22px" font-weight="800" fill="#f87171">≈ 99.7%</text>
</g>
</svg>

<div class="sc-grid-2 mt-2">
<div class="sc-card">
<div class="text-sm muted uppercase tracking-widest">Series Formula</div>
<div class="sc-mono text-xl font-bold mt-2" style="color: var(--cache-gold)">Total = A₁ × A₂ × A₃ ...</div>
</div>
<div v-click="1" class="sc-card bad">
<div class="text-sm muted uppercase tracking-widest">Compounding Effect</div>
<div class="sc-mono text-xl font-bold mt-2" style="color: #fecaca">99.9% × 99.9% × 99.9% ≈ 99.7%</div>
</div>
</div>

<!--
<div dir="rtl">

وقتی یه request برای انجام شدن مجبوره از چند component پشت سر هم رد بشه، مثلاً Web، بعد App، بعد Database، می‌گیم این componentها series هستن، یعنی سری.

توی حالت سری، اگه حتی یکی از اینا از کار بیفته، کل request fail می‌شه. پس Availability کل می‌شه حاصل‌ضرب Availability تک‌تک componentها. A1 ضربدر A2 ضربدر A3.

بذارید عدد بذاریم. اگه هر کدوم از Web، App و Database به تنهایی ۹۹.۹ درصد available باشن، ترکیب سریشون می‌شه ۹۹.۹ ضربدر ۹۹.۹ ضربدر ۹۹.۹، که تقریباً می‌شه ۹۹.۷ درصد.

یعنی با اضافه کردن هر component اجباری توی مسیر، یه point of failure جدید اضافه می‌شه و Availability کل میاد پایین‌تر. برای بالا بردن Availability، باید بریم سراغ ساختار parallel.

</div>
-->

---
layout: default
class: sc
section: Failure Math
---

<div class="sc-kicker">Redundant Paths</div>

# Components in Parallel

<div class="sc-lead">Both must fail together for the service to go down.</div>

<div class="grid items-center gap-6 mt-2" style="grid-template-columns: 1.15fr 1fr">
<svg viewBox="0 0 470 280" class="sc-svg">
<ScGlyph kind="user" :x="42" :y="140" :scale="0.8" label="Users" :labelSize="14" />
<ScGlyph kind="lb" :x="175" :y="140" :scale="0.95" label="Load Balancer" :labelSize="14" />
<ScGlyph kind="app" :x="365" :y="72" :scale="0.95" label="App Server 1" sub="99.9%" :labelSize="15" />
<ScGlyph kind="app" :x="365" :y="208" :scale="0.95" label="App Server 2" sub="99.9%" :labelSize="15" />
<ScArrow :x1="42" :y1="140" :x2="175" :y2="140" :gap="38" color="#7dd3fc" flow />
<ScArrow :x1="175" :y1="140" :x2="365" :y2="72" :gap="40" color="#5eead4" flow />
<ScArrow :x1="175" :y1="140" :x2="365" :y2="208" :gap="40" color="#5eead4" flow />
</svg>

<div class="grid gap-3">
<div class="sc-card">
<div class="text-sm muted uppercase tracking-widest">Each Server</div>
<div class="sc-mono text-xl font-bold mt-1" style="color: var(--sc-ink)">99.9% up · 0.1% down</div>
</div>
<div v-click="1" class="sc-card">
<div class="text-sm muted uppercase tracking-widest">Both Fail Together</div>
<div class="sc-mono text-xl font-bold mt-1" style="color: var(--cache-gold)">0.1% × 0.1% = 0.0001%</div>
</div>
<div v-click="2" class="sc-card good">
<div class="text-sm muted uppercase tracking-widest">Combined Availability</div>
<div class="sc-mono text-2xl font-bold mt-1" style="color: #6ee7b7">99.9999%</div>
</div>
</div>
</div>

<div v-click="3" class="sc-chips mt-3">
<span class="sc-chip gold">Assumption 1: Independent failures</span>
<span class="sc-chip gold">Assumption 2: Spare capacity on the survivor</span>
</div>

<!--
<div dir="rtl">

حالا اگه دو تا App Server رو parallel پشت یه Load Balancer بذاریم، سرویس فقط وقتی از کار می‌افته که هر دو سرور هم‌زمان خراب بشن.

اگه هر سرور ۹۹.۹ درصد available باشه، احتمال خراب بودنش ۰.۱ درصده. احتمال اینکه هر دو هم‌زمان خراب بشن می‌شه ۰.۱ درصد ضربدر ۰.۱ درصد، یعنی ۰.۰۰۰۱ درصد. روی کاغذ این به ما ۹۹.۹۹۹۹ درصد Availability می‌ده.

ولی دو تا assumption خیلی حیاتی هست که اگه برقرار نباشن، این عدد روی کاغذ دیگه واقعی نیست.

اول، خرابی‌ها باید مستقل باشن، independent. دوم، سرور سالم باقی‌مونده باید spare capacity کافی داشته باشه تا وقتی رفیقش از کار افتاد، بتونه کل ترافیک رو تنهایی تحمل کنه.

بذارید دقیق‌تر ببینیم چرا independence این‌قدر مهمه.

</div>
-->

---
layout: default
class: sc
section: Failure Math
---

<div class="sc-kicker">Correlated Failures</div>

# Why Independence Matters

<div class="sc-lead">Adding machines does not help if a <b>shared cause</b> takes them all down together.</div>

<div class="grid items-center gap-6 mt-2" style="grid-template-columns: 1fr 1.15fr">
<svg viewBox="0 0 420 280" class="sc-svg">
<rect x="115" y="18" width="190" height="58" rx="14" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="2.5" />
<text x="210" y="45" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#fecaca">Shared Cause</text>
<text x="210" y="64" text-anchor="middle" style="font-size:13px" fill="#f87171">Single failure hits all</text>

<ScArrow :x1="175" :y1="76" :x2="105" :y2="168" color="#f87171" :width="3" flow />
<ScArrow :x1="245" :y1="76" :x2="315" :y2="168" color="#f87171" :width="3" flow />

<ScGlyph kind="app" :x="105" :y="206" :scale="1" state="hot" label="Server 1" sub="Down" />
<ScGlyph kind="app" :x="315" :y="206" :scale="1" state="hot" label="Server 2" sub="Down" />
</svg>

<div class="sc-grid-2">
<div v-click="1" class="sc-card bad">
<div class="sc-card-title">Hardware</div>
<div class="sc-card-sub">Shared power supply or same rack</div>
</div>
<div v-click="2" class="sc-card bad">
<div class="sc-card-title">Software</div>
<div class="sc-card-sub">Same bug or memory leak on both nodes</div>
</div>
<div v-click="3" class="sc-card bad">
<div class="sc-card-title">Network</div>
<div class="sc-card-sub">Shared network path or DNS failure</div>
</div>
<div v-click="4" class="sc-card bad">
<div class="sc-card-title">Human Error</div>
<div class="sc-card-sub">Bad config or faulty deployment</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

اضافه کردن چند ماشین به‌تنهایی تضمین Availability بالا نیست. اگه دو تا سرور به یه چیز مشترک وابسته باشن، همون یه مشکل می‌تونه هر دو رو با هم از کار بندازه.

چهار دسته‌ی اصلی از shared cause داریم.

اول Hardware. مثلاً هر دو سرور توی یه rack باشن یا از یه منبع برق تغذیه کنن. برق اون rack بره، هر دو با هم خاموش می‌شن.

دوم Software. هر دو سرور دقیقاً یه کد رو اجرا می‌کنن. پس یه bug یا memory leak مشترک می‌تونه هر دو رو هم‌زمان crash کنه.

سوم Network. اگه مسیر شبکه یا DNS مشترک مشکل پیدا کنه، هیچ‌کدوم در دسترس نیستن.

چهارم Human Error. یه تنظیم اشتباه یا یه deployment خراب که روی همه‌ی سرورها اعمال بشه.

پس توی طراحی redundancy، همیشه بپرسید چه وابستگی مشترکی بین componentها باقی مونده. حالا بریم سراغ الگوهای redundancy.

</div>
-->

---
layout: default
class: sc
section: Redundancy
---

<div class="sc-kicker">Primary &amp; Standby</div>

# Active-Passive Redundancy

<div class="sc-lead">One active writer simplifies data coordination — standby takes over on failure.</div>

<svg viewBox="0 0 880 220" class="sc-svg mt-1">
<ScGlyph kind="app" :x="95" :y="105" :scale="1" label="App Server" />
<ScArrow :x1="95" :y1="105" :x2="365" :y2="105" :gap="44" color="#f4c14a" :width="3" flow label="Active traffic" :ly="-14" />

<ScGlyph kind="db" :x="365" :y="105" :scale="1.1" label="Primary DB" sub="Active (writes)" />
<ScArrow :x1="365" :y1="105" :x2="685" :y2="105" :gap="48" color="#5eead4" dashed flow label="Replication" :ly="-14" />
<ScGlyph kind="db" :x="685" :y="105" :scale="1.1" :dashed="true" label="Standby DB" sub="Passive" />
</svg>

<div v-click="1" class="sc-card mt-2" style="padding: 0.9rem 1.2rem">
<div class="text-sm muted uppercase tracking-widest mb-2">Failover Process</div>
<div class="sc-chips">
<span class="sc-chip sc-step"><span class="n">1</span>Detect failure</span>
<span class="muted font-bold">→</span>
<span class="sc-chip sc-step"><span class="n">2</span>Promote standby</span>
<span class="muted font-bold">→</span>
<span class="sc-chip sc-step"><span class="n">3</span>Redirect traffic</span>
</div>
</div>

<div v-click="2" class="sc-chips mt-3">
<span class="sc-chip gold">Trade-off: Failover time vs. complexity</span>
</div>

<!--
<div dir="rtl">

اولین الگوی redundancy، Active-Passive هست. برای Database فروشگاه آنلاین ما خیلی رایجه.

توی این مدل یه Primary داریم که Active هست و همه‌ی writeها رو انجام می‌ده، و یه Standby که Passive هست و داده‌ها رو از طریق replication می‌گیره. مزیت مهمش اینه که فقط یه writer داریم و هماهنگ کردن داده‌ها ساده‌تر می‌مونه.

حالا اگه Primary از کار بیفته، Failover توی سه مرحله اجرا می‌شه. اول Detect کردن خرابی. دوم Promote کردن Standby به Primary جدید. سوم Redirect کردن ترافیک App Server به سمت Primary جدید.

اینجا همیشه یه trade-off هست بین زمان failover و پیچیدگی سیستم. اینکه Standby چقدر سریع می‌تونه جایگزین بشه، به سطح آمادگیش بستگی داره. اسلاید بعد همون رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Redundancy
---

<div class="sc-kicker">Recovery Trade-offs</div>

# Standby Readiness

<div class="sc-lead">Faster recovery requires keeping the standby closer to <b>production-ready</b>.</div>

<table class="sc-table mt-3" style="font-size: 1.18rem">
<thead>
<tr>
<th>Standby Type</th>
<th>State</th>
<th>Cost</th>
<th>Recovery Time</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td style="color: var(--sc-user)">Cold</td>
<td>Not running</td>
<td><span class="sc-chip good" style="font-size: 0.9rem; padding: 0.15rem 0.7rem">Low</span></td>
<td>Minutes to recover</td>
</tr>
<tr v-click="2">
<td style="color: var(--cache-gold)">Warm</td>
<td>Running</td>
<td><span class="sc-chip gold" style="font-size: 0.9rem; padding: 0.15rem 0.7rem">Medium</span></td>
<td>Seconds to minutes</td>
</tr>
<tr v-click="3">
<td style="color: var(--sc-bad)">Hot</td>
<td>Running &amp; synced</td>
<td><span class="sc-chip bad" style="font-size: 0.9rem; padding: 0.15rem 0.7rem">High</span></td>
<td>Immediate recovery</td>
</tr>
</tbody>
</table>

<div v-click="4" class="sc-card good mt-4" style="padding: 0.85rem 1.2rem">
<div class="sc-card-title" style="font-size: 1.15rem">Operational rule: Test failover under production load</div>
<div class="sc-card-sub">An untested standby can fail at the exact moment you need it most.</div>
</div>

<!--
<div dir="rtl">

Standbyها رو معمولاً بر اساس سطح آمادگی به سه دسته تقسیم می‌کنن: Cold، Warm و Hot.

توی Cold standby، سرور جایگزین اصلاً روشن یا در حال اجرا نیست. هزینه‌ش کمه، ولی موقع خرابی باید راه بیفته و داده بازیابی بشه، پس چند دقیقه زمان می‌بره.

توی Warm standby، سرور در حال اجراست، هزینه‌ش متوسطه، و بازیابی می‌تونه از چند ثانیه تا چند دقیقه طول بکشه.

توی Hot standby، سرور هم در حال اجراست و هم لحظه‌به‌لحظه sync نگه داشته می‌شه. هزینه‌ش بالاست، ولی recovery تقریباً فوریه.

یه نکته‌ی عملیاتی مهم: فقط داشتن standby کافی نیست. باید backupها و failover رو زیر بار واقعی، همون production load، تست کنید. چون یه standby تست‌نشده ممکنه دقیقاً همون لحظه‌ای که لازم دارید کار نکنه.

</div>
-->

---
layout: default
class: sc
section: Redundancy
---

<div class="sc-kicker">All Nodes Serving</div>

# Active-Active Redundancy

<div class="sc-lead">Both nodes serve live traffic — <b>no failover delay</b> when one drops.</div>

<div class="grid items-center gap-6 mt-2" style="grid-template-columns: 1.25fr 1fr">
<svg viewBox="0 0 540 280" class="sc-svg">
<ScGlyph kind="lb" :x="62" :y="140" :scale="0.9" label="Load Balancer" :labelSize="14" />

<ScGlyph kind="app" :x="250" :y="74" :scale="0.9" label="App Server 1" sub="Active" :labelSize="14" />
<ScGlyph kind="app" :x="250" :y="206" :scale="0.9" label="App Server 2" sub="Active" :labelSize="14" />

<ScArrow :x1="62" :y1="140" :x2="250" :y2="74" :gap="38" color="#5eead4" flow />
<ScArrow :x1="62" :y1="140" :x2="250" :y2="206" :gap="38" color="#5eead4" flow />

<ScGlyph kind="cache" :x="445" :y="90" :scale="0.88" label="Shared State" sub="Sessions / Carts" :labelSize="14" />
<ScGlyph kind="db" :x="445" :y="205" :scale="0.88" label="Database" :labelSize="14" />

<ScArrow :x1="250" :y1="74" :x2="445" :y2="90" :gap="38" color="#fb7185" />
<ScArrow :x1="250" :y1="206" :x2="445" :y2="90" :gap="38" color="#fb7185" />
<ScArrow :x1="250" :y1="74" :x2="445" :y2="205" :gap="38" color="#f4c14a" />
<ScArrow :x1="250" :y1="206" :x2="445" :y2="205" :gap="38" color="#f4c14a" />
</svg>

<div class="grid gap-3">
<div class="sc-card good">
<div class="sc-card-title">Zero Failover Delay</div>
<div class="sc-card-sub">Load balancer simply stops routing to the failed server.</div>
</div>
<div v-click="1" class="sc-card">
<div class="sc-card-title" style="color: var(--cache-gold)">Requirement 1: Spare Capacity</div>
<div class="sc-card-sub">Remaining servers must absorb the extra traffic safely.</div>
</div>
<div v-click="2" class="sc-card">
<div class="sc-card-title" style="color: var(--cache-rose)">Requirement 2: Shared State</div>
<div class="sc-card-sub">Keep sessions and shopping carts outside the app servers.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

الگوی Active-Active فرق داره. اینجا همه‌ی nodeها هم‌زمان به ترافیک واقعی جواب می‌دن. برای App Serverهای فروشگاه ما این مدل خیلی مناسبه.

مزیت اصلی اینه که اگه یکی از سرورها crash کنه، تأخیر failover برای promote کردن نداریم. Load Balancer خیلی ساده دیگه ترافیک رو به سرور خراب نمی‌فرسته و سرورهای سالم ادامه می‌دن.

ولی دو تا شرط مهم داره.

اول Spare Capacity. اگه هر دو سرور روی ۹۰ درصد ظرفیت کار کنن و یکی بیفته، دومی زیر فشار کل ترافیک از پا درمیاد. پس باید ظرفیت اضافه داشته باشیم.

دوم، سرورها باید stateless باشن. یعنی state مشترک مثل session کاربر یا سبد خرید، همون cart، نباید داخل حافظه‌ی خود App Server بمونه. باید بیرون از سرورها توی یه shared state ذخیره بشه، تا هر سروری بتونه درخواست بعدی کاربر رو جواب بده.

</div>
-->

---
layout: default
class: sc
section: Geography
---

<div class="sc-kicker">Physical Isolation</div>

# Spreading Across Locations

<div class="sc-lead">Separate infrastructure physically to survive data-center or regional outages.</div>

<svg viewBox="0 0 880 215" class="sc-svg mt-1">
<!-- Region A -->
<rect x="20" y="16" width="365" height="182" rx="18" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="2" />
<text x="40" y="42" style="font-size:15px" font-weight="700" fill="#99f6e4">Region A</text>
<rect x="40" y="56" width="152" height="124" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="116" y="78" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#93a6bd">AZ-1</text>
<ScGlyph kind="app" :x="84" :y="128" :scale="0.65" labelPos="none" />
<ScGlyph kind="db" :x="148" :y="128" :scale="0.65" labelPos="none" />

<rect x="212" y="56" width="152" height="124" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="288" y="78" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#93a6bd">AZ-2</text>
<ScGlyph kind="app" :x="256" :y="128" :scale="0.65" labelPos="none" />
<ScGlyph kind="db" :x="320" :y="128" :scale="0.65" labelPos="none" />

<!-- Replication between regions -->
<ScArrow :x1="385" :y1="110" :x2="495" :y2="110" color="#f4c14a" :width="3" flow label="Replication" :ly="-14" />

<!-- Region B -->
<rect x="495" y="16" width="365" height="182" rx="18" fill="rgba(165,180,252,0.06)" stroke="#a5b4fc" stroke-width="2" />
<text x="515" y="42" style="font-size:15px" font-weight="700" fill="#c7d2fe">Region B (Geographic Separation)</text>
<rect x="515" y="56" width="152" height="124" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="591" y="78" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#93a6bd">AZ-1</text>
<ScGlyph kind="app" :x="559" :y="128" :scale="0.65" labelPos="none" />
<ScGlyph kind="db" :x="623" :y="128" :scale="0.65" labelPos="none" />

<rect x="687" y="56" width="152" height="124" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="763" y="78" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#93a6bd">AZ-2</text>
<ScGlyph kind="app" :x="731" :y="128" :scale="0.65" labelPos="none" />
<ScGlyph kind="db" :x="795" :y="128" :scale="0.65" labelPos="none" />
</svg>

<div class="sc-grid-2 mt-2">
<div class="sc-card" style="padding: 0.85rem 1.1rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: var(--cache-teal)">Availability Zones vs. Regions</div>
<div class="sc-card-sub"><b>AZs</b>: separate data centers in one region (low latency).<br /><b>Regions</b>: geographic separation (disaster protection).</div>
</div>
<div v-click="1" class="sc-card" style="padding: 0.85rem 1.1rem">
<div class="sc-card-title" style="font-size: 1.15rem; color: var(--cache-gold)">Synchronous vs. Asynchronous Replication</div>
<div class="sc-card-sub"><b>Synchronous</b>: no data loss, higher write latency.<br /><b>Asynchronous</b>: fast writes, potential data loss.</div>
</div>
</div>

<!--
<div dir="rtl">

قبلاً گفتیم اگه سرورها روی یه rack یا توی یه data center باشن، یه خرابی مشترک همه‌شون رو می‌زنه. برای حل این، سیستم رو توی مکان‌های فیزیکی جدا پخش می‌کنیم.

سطح اول Availability Zone هست. چند data center جدا توی یه region که به هم نزدیکن و latency بین‌شون کمه. اگه یه data center برق یا شبکه‌ش قطع بشه، zoneهای دیگه ادامه می‌دن.

سطح بالاتر Region هست. از نظر جغرافیایی از هم دورن و در برابر بحران‌های منطقه‌ای محافظت می‌کنن.

ولی پخش کردن داده بین مکان‌ها یه trade-off مهم توی replication درست می‌کنه. توی Synchronous replication، تا داده روی مقصد هم نوشته نشه write تأیید نمی‌شه. پس data loss نداریم، ولی latency بالا می‌ره. توی Asynchronous replication، write سریع جواب می‌ده، ولی اگه مبدأ قبل از تموم شدن ارسال داده از کار بیفته، ممکنه آخرین تغییرات از دست برن.

</div>
-->

---
layout: default
class: sc
section: Resilience
---

<div class="sc-kicker">Containing Dependencies</div>

# Cascading Failures &amp; Circuit Breakers

<div class="sc-lead">One slow dependency exhausts threads — and drags down the <b>entire system</b>.</div>

<svg viewBox="0 0 880 215" class="sc-svg mt-1">
<!-- Closed -->
<rect x="40" y="68" width="190" height="80" rx="16" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.5" />
<text x="135" y="102" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#a7f3d0">Closed</text>
<text x="135" y="128" text-anchor="middle" style="font-size:14px" fill="#93a6bd">Normal operation</text>

<!-- Closed -> Open -->
<ScArrow :x1="230" :y1="108" :x2="345" :y2="108" color="#f87171" :width="3" label="Failures" :ly="-14" />

<!-- Open -->
<g v-click="1">
<rect x="345" y="68" width="190" height="80" rx="16" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2.5" />
<text x="440" y="102" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fecaca">Open</text>
<text x="440" y="128" text-anchor="middle" style="font-size:14px" fill="#93a6bd">Fail fast</text>
</g>

<!-- Open -> Half-Open -->
<g v-click="2">
<ScArrow :x1="535" :y1="108" :x2="650" :y2="108" color="#f4c14a" :width="3" label="Cooldown" :ly="-14" />
<rect x="650" y="68" width="190" height="80" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.5" />
<text x="745" y="102" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fde68a">Half-Open</text>
<text x="745" y="128" text-anchor="middle" style="font-size:14px" fill="#93a6bd">Probe for recovery</text>
<!-- Half-Open -> Closed (top arc) -->
<ScArrow :points="[[745, 68], [745, 18], [135, 18], [135, 68]]" color="#34d399" :width="2.5" label="Probe succeeds" :ly="-10" />
<!-- Half-Open -> Open (bottom arc) -->
<ScArrow :points="[[745, 148], [745, 196], [440, 196], [440, 148]]" color="#f87171" :width="2.5" dashed label="Probe fails" :ly="-10" />
</g>
</svg>

<div v-click="3" class="sc-grid-2 mt-2">
<div class="sc-card bad" style="padding: 0.8rem 1.1rem">
<div class="sc-card-title" style="font-size: 1.1rem">Without Protection</div>
<div class="sc-card-sub">Slow dependency → threads stuck waiting → whole store slows down.</div>
</div>
<div class="sc-card good" style="padding: 0.8rem 1.1rem">
<div class="sc-card-title" style="font-size: 1.1rem">Timeouts + Fallback</div>
<div class="sc-card-sub">Fail fast and degrade gracefully (e.g., show product page without recommendations).</div>
</div>
</div>

<!--
<div dir="rtl">

گاهی مشکل این نیست که یه سرور کامل خاموش بشه. یکی از dependencyها خیلی کند می‌شه. توی این حالت threadهای App Server منتظر جواب می‌مونن و خیلی زود همه‌ی threadها پر می‌شن. نتیجه اینه که یه مشکل کوچیک به کل فروشگاه سرایت می‌کنه و cascading failure می‌سازه.

برای جلوگیری از این، از timeout، fallback و الگوی Circuit Breaker استفاده می‌کنیم.

Circuit Breaker سه تا حالت داره. توی Closed همه‌چیز عادیه و درخواست‌ها رد می‌شن. وقتی خطاها یا کندی از یه حد گذشت، می‌ره روی Open و درخواست‌ها رو سریع fail می‌کنه. هم منابع خودمون آزاد می‌مونه، هم به سرویس خراب فرصت بازیابی می‌ده. بعد از یه مدت می‌ره روی Half-Open و با چند درخواست آزمایشی چک می‌کنه سرویس برگشته یا نه. اگه موفق بود دوباره Closed می‌شه. اگه نه، برمی‌گرده به Open.

کنار اینا، fallback باعث می‌شه تجربه‌ی کاربر خراب نشه. مثلاً اگه سرویس recommendations کند شد، صفحه‌ی محصول فروشگاه رو بدون بخش recommendations نشون می‌دیم.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways</div>

# Availability Strategy

<div class="sc-lead">Design for failure — protect critical paths and contain dependencies.</div>

<div class="sc-grid-2 mt-3">
<div v-click="1" class="sc-card flex items-start gap-4">
<span class="sc-chip" style="padding: 0"><span class="n">1</span></span>
<div>
<div class="sc-card-title">Measure per operation</div>
<div class="sc-card-sub">Track Browse, Add to Cart, and Checkout separately so averages never hide outages.</div>
</div>
</div>

<div v-click="2" class="sc-card flex items-start gap-4">
<span class="sc-chip" style="padding: 0"><span class="n">2</span></span>
<div>
<div class="sc-card-title">Redundancy for critical paths</div>
<div class="sc-card-sub">Use active-passive, active-active, and independent failure domains with spare capacity.</div>
</div>
</div>

<div v-click="3" class="sc-card flex items-start gap-4">
<span class="sc-chip" style="padding: 0"><span class="n">3</span></span>
<div>
<div class="sc-card-title">Queues for background work</div>
<div class="sc-card-sub">Keep non-essential work off the critical user request path.</div>
</div>
</div>

<div v-click="4" class="sc-card flex items-start gap-4">
<span class="sc-chip" style="padding: 0"><span class="n">4</span></span>
<div>
<div class="sc-card-title">Timeouts &amp; Circuit breakers</div>
<div class="sc-card-sub">Stop slow dependencies from triggering cascading failures; degrade with fallbacks.</div>
</div>
</div>
</div>

<div v-click="4" class="sc-chips mt-5">
<span class="sc-chip good">Components will fail</span>
<span class="sc-chip teal">Design the store to stay online anyway</span>
</div>

<!--
<div dir="rtl">

بذارید کل استراتژی Availability رو توی چهار تا اصل جمع کنیم.

اول، همیشه Availability رو per operation اندازه بگیرید، تا یه outage حیاتی مثل خراب شدن Checkout زیر میانگین کل سایت قایم نشه.

دوم، برای مسیرهای حیاتی redundancy بسازید. برای database با Active-Passive، برای app serverها با Active-Active. و حواستون به استقلال خرابی‌ها و ظرفیت اضافه باشه.

سوم، کارهای پس‌زمینه و غیرفوری رو با queue از مسیر اصلی request کاربر جدا کنید، تا فشار یا خرابی اون‌ها مسیر اصلی فروشگاه رو نیاره پایین.

چهارم، برای هر dependency از timeout، fallback و Circuit Breaker استفاده کنید، تا یه سرویس کند نتونه کل سیستم رو با خودش بکشونه پایین.

حرف اصلی این جلسه اینه: خرابی همیشه اتفاق می‌افته، ولی با طراحی درست می‌تونیم مسیرهای حیاتی رو آنلاین نگه داریم و اثر خرابی‌ها رو مهار کنیم. ممنون که تا اینجا همراه بودید.

</div>
-->
