---
theme: default
title: Reliability
info: |
  Reliability — System Design Fundamentals.
  A Persian-narrated video explaining what reliability means, how it differs from availability, fault tolerance, and durability, how to measure it, why systems become unreliable, and practical techniques to build reliable systems.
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
  ogTitle: Reliability
  ogDescription: System Design Fundamentals — doing what the system should, even when things fail
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 05</div>
<h1>Reliability</h1>
<div class="mt-4 text-2xl muted leading-snug">Doing What the System Should, Even When Things Fail</div>
<div class="sc-chips mt-6">
<span class="sc-chip gold">Correctness Over Time</span>
<span class="sc-chip good">Fault Resilience</span>
<span class="sc-chip teal">Safe Recovery</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<circle cx="250" cy="170" r="138" fill="rgba(244,193,74,0.06)" stroke="rgba(244,193,74,0.22)" stroke-width="2" stroke-dasharray="6 8" />
<circle cx="250" cy="170" r="98" fill="rgba(52,211,153,0.07)" stroke="rgba(52,211,153,0.32)" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.25s">
<path d="M250 82 L316 108 V168 C316 216 287 248 250 262 C213 248 184 216 184 168 V108 Z" fill="rgba(16,27,43,0.95)" stroke="#f4c14a" stroke-width="3" stroke-linejoin="round" />
<path d="M222 170 L242 190 L282 146" fill="none" stroke="#34d399" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" />
</g>
<g class="sc-in" style="--d:.45s">
<ScGlyph kind="user" :x="78" :y="170" :scale="0.72" label="Request" :labelSize="14" />
<ScGlyph kind="app" :x="422" :y="112" :scale="0.68" label="Correct Output" :labelSize="13" />
<ScGlyph kind="db" :x="422" :y="228" :scale="0.68" label="Consistent State" :labelSize="13" />
<ScArrow :x1="108" :y1="170" :x2="180" :y2="170" color="#5eead4" flow />
<ScArrow :x1="320" :y1="150" :x2="390" :y2="118" color="#34d399" flow />
<ScArrow :x1="320" :y1="190" :x2="390" :y2="222" color="#f4c14a" flow />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی پنجم. توی این ویدیو می‌خوایم درباره‌ی یکی از مهم‌ترین و در عین حال ظریف‌ترین مفاهیم System Design صحبت کنیم: Reliability.

توی جلسه‌ی قبل درباره‌ی Availability حرف زدیم؛ یعنی اینکه سیستم بالا بمونه و به درخواست‌ها جواب بده. اما اینجا یه پارادوکس خیلی مهم وجود داره: یه سیستم می‌تونه کاملاً بالا باشه، سریع جواب بده، حتی HTTP 200 برگردونه، اما باز هم برای کاربراش شکست بخوره! چطور؟ وقتی جواب اشتباه می‌ده.

تصور کنید یه سیستم پرداخت که پول کاربر رو دو بار کم می‌کنه، یا یه پیام‌رسان که پیام‌ها رو به هم‌ریخته و خارج از ترتیب نشون می‌ده. توی هر دو حالت سیستم «در دسترس» هست، اما «قابل اعتماد» نیست.

یه واقعیت خیلی مهم توی دنیای واقعی اینه: کاربرا اعتمادشون رو به سیستمی که جواب غلط می‌ده خیلی سریع‌تر از سیستمی که گاهی قطع می‌شه از دست می‌دن. اگر یه سرویس چند دقیقه در دسترس نباشه، کاربر صبر می‌کنه و دوباره امتحان می‌کنه؛ اما اگر موجودی حسابش اشتباه نشون داده بشه یا دو بار از کارتش کم بشه، اعتمادش از بین می‌ره.

توی این جلسه دقیقاً بررسی می‌کنیم Reliability چیه، چه فرقی با مفاهیم مشابه داره، چطور اندازه‌گیریش می‌کنیم، چرا سیستم‌ها غیرقابل اعتماد می‌شن، و چه تکنیک‌های عملی برای ساختن سیستم‌های reliable داریم.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">The Core Definition</div>

# What is Reliability?

<div class="sc-card" style="padding: 0.95rem 1.3rem; border-color: rgba(244, 193, 74, 0.45); background: rgba(244, 193, 74, 0.08)">
<div class="text-xs uppercase tracking-widest gold font-bold">Formal Definition</div>
<div class="mt-1 text-xl leading-snug" style="color: var(--sc-ink)">
The probability that a system performs its intended function <b>correctly</b> over a <b>given period of time</b>, under <b>specified conditions</b>.
</div>
</div>

<div class="sc-grid-3 mt-4">
<div v-click="1" class="sc-card">
<div class="sc-chip good" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Pillar 1</div>
<div class="sc-card-title mt-3">"Correctly"</div>
<div class="sc-card-sub">Produces the right output — not just any output.</div>
</div>

<div v-click="2" class="sc-card">
<div class="sc-chip teal" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Pillar 2</div>
<div class="sc-card-title mt-3">"Over a given period"</div>
<div class="sc-card-sub">Measured continuously across time, not a single snapshot.</div>
</div>

<div v-click="3" class="sc-card">
<div class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Pillar 3</div>
<div class="sc-card-title mt-3">"Under specified conditions"</div>
<div class="sc-card-sub">Defines the normal expected operating environment.</div>
</div>
</div>

<div v-click="4" class="sc-chips mt-4">
<span class="sc-chip teal">Available responds</span>
<span class="sc-chip good">Reliable responds correctly</span>
</div>

<!--
<div dir="rtl">

بیایید اول تعریف دقیق و رسمی Reliability رو ببینیم و تکه به تکه بازش کنیم.

Reliability یعنی احتمال اینکه یک سیستم، وظیفه‌ی مورد نظرش رو به‌درستی، در طول یک بازه‌ی زمانی مشخص، و تحت شرایط تعریف‌شده انجام بده. این تعریف سه تا ستون کلیدی داره که هر کدوم خیلی مهم‌ان.

ستون اول، کلمه‌ی «به‌درستی» یا Correctly هست. هدف فقط این نیست که سیستم یه خروجی تولید کنه؛ باید خروجیِ درست رو تولید کنه. اگر یک سیستم پرداخت به‌جای یک بار، دو بار پول کم کنه، یا پیام‌ها خارج از ترتیب به دست کاربر برسن، سیستم جواب داده ولی کارش رو درست انجام نداده.

ستون دوم، «در طول یک بازه‌ی زمانی مشخص» یا Over a given period هست. Reliability چیزی نیست که توی یک لحظه یا با یک تست ساده بسنجیمش؛ باید در طول زمان، روزها و ماه‌ها، به‌طور مداوم درست کار کنه.

ستون سوم، «تحت شرایط تعریف‌شده» یا Under specified conditions هست. هر سیستمی برای یک محیط و محدوده‌ی کاری مشخص طراحی می‌شه؛ مثلاً یک بازه‌ی ترافیک یا شرایط محیطی مشخص.

پس یک جمله‌ی طلایی رو همیشه یادتون باشه: سیستمی که Available هست فقط جواب می‌ده، اما سیستمی که Reliable هست جواب درست می‌ده.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Precise Distinctions</div>

# Reliability vs. Availability vs. Fault Tolerance vs. Durability

<table class="sc-table mt-2" style="font-size: 1.08rem">
<thead>
<tr>
<th style="width: 22%">Concept</th>
<th style="width: 36%">Core Question</th>
<th style="width: 42%">Concrete Example</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td><span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.2rem 0.65rem">Availability</span></td>
<td>Is the system responding?</td>
<td>Returns <span class="sc-mono teal">HTTP 200</span></td>
</tr>
<tr v-click="2">
<td><span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.65rem">Reliability</span></td>
<td>Is the response correct over time?</td>
<td>Account balance returned is accurate</td>
</tr>
<tr v-click="3">
<td><span class="sc-chip good" style="font-size: 0.85rem; padding: 0.2rem 0.65rem">Fault Tolerance</span></td>
<td>Does it keep working on component failure?</td>
<td>Operates with 1 DB replica down</td>
</tr>
<tr v-click="4">
<td><span class="sc-chip" style="font-size: 0.85rem; padding: 0.2rem 0.65rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Durability</span></td>
<td>Is data preserved despite failures?</td>
<td>Data survives a disk crash</td>
</tr>
</tbody>
</table>

<div v-click="5" class="sc-card bad mt-4" style="padding: 0.8rem 1.15rem">
<div class="sc-card-title" style="font-size: 1.08rem; color: #fecaca">Trade-off Warning</div>
<div class="sc-card-sub" style="color: #e2e8f0">Aggressive caching boosts <b>Availability</b>, but can serve stale data — quietly sacrificing <b>Reliability</b>.</div>
</div>

<!--
<div dir="rtl">

توی مصاحبه‌ها و بحث‌های System Design، چهار تا مفهوم خیلی زیاد با هم قاطی می‌شن: Availability، Reliability، Fault Tolerance و Durability. بیایید مرز دقیق هر کدوم رو مشخص کنیم.

اول Availability: می‌پرسه آیا سیستم داره جواب می‌ده؟ مثالش اینه که وقتی درخواست می‌فرستید، سرور HTTP 200 برمی‌گردونه.

دوم Reliability: می‌پرسه آیا این جواب در طول زمان درست هست و کار مورد نظر رو انجام می‌ده؟ مثلاً توی یه سیستم بانکی، موجودی حسابی که برگردونده می‌شه واقعاً دقیق و درسته.

سوم Fault Tolerance: می‌پرسه اگر یکی از componentها خراب بشه، آیا سیستم همچنان به کارش ادامه می‌ده؟ مثلاً یکی از replicaهای دیتابیس از کار می‌افته، ولی سیستم بدون توقف کار می‌کنه.

چهارم Durability: می‌پرسه آیا داده‌ها با وجود خرابی حفظ می‌شن و از بین نمی‌رن؟ مثلاً اگر یک دیسک خراب بشه، داده‌ها همچنان سالم و دست‌نخورده باقی می‌مونن.

اما یه نکته‌ی خیلی ظریف اینجا هست: بهینه‌سازی یکی از این‌ها می‌تونه مخفیانه به یکی دیگه ضربه بزنه! مثلاً اگر برای بالا بردن Availability از caching خیلی تهاجمی استفاده کنید، سیستم همیشه سریع جواب می‌ده؛ اما ممکنه داده‌ی قدیمی و stale به کاربر نشون بده و در نتیجه Reliability رو قربانی کنه.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Measuring Time &amp; Recovery</div>

# Reliability Metrics: MTBF &amp; MTTR

<div class="sc-grid-2 mt-2">
<div class="sc-card">
<div class="flex items-center justify-between">
<span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">MTBF</span>
<span class="text-xs muted uppercase tracking-wider">Mean Time Between Failures</span>
</div>
<div class="sc-mono mt-3 p-3 rounded-xl text-base font-bold" style="background: rgba(7,16,24,0.65); color: var(--cache-teal); border: 1px solid rgba(94,234,212,0.25)">
MTBF = Total Operating Time / Number of Failures
</div>
<div v-click="1" class="mt-3">
<div class="text-xs muted uppercase tracking-wider">Example</div>
<div class="sc-mono text-base mt-1" style="color: var(--sc-ink)">10,000 hrs / 5 failures = <b class="teal">2,000 hrs</b> (~83 days)</div>
</div>
<div v-click="2" class="sc-card bad mt-3" style="padding: 0.7rem 0.9rem">
<div class="text-xs uppercase tracking-wider font-bold" style="color: #fecaca">Fleet Impact at Scale</div>
<div class="text-sm mt-1" style="color: #e2e8f0">100 servers × 2,000h MTBF ≈ <b>1 server failure / day</b></div>
</div>
</div>

<div class="sc-card">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">MTTR</span>
<span class="text-xs muted uppercase tracking-wider">Mean Time To Recovery</span>
</div>
<div class="sc-mono mt-3 p-3 rounded-xl text-base font-bold" style="background: rgba(7,16,24,0.65); color: var(--cache-gold); border: 1px solid rgba(244,193,74,0.25)">
MTTR = Total Downtime / Number of Failures
</div>
<div v-click="3" class="mt-3">
<div class="text-xs muted uppercase tracking-wider">Example</div>
<div class="sc-mono text-base mt-1" style="color: var(--sc-ink)">10 hrs downtime / 5 failures = <b class="gold">2 hrs / failure</b></div>
</div>
<div v-click="4" class="sc-card good mt-3" style="padding: 0.7rem 0.9rem">
<div class="text-xs uppercase tracking-wider font-bold" style="color: #a7f3d0">Key Tactical Insight</div>
<div class="text-sm mt-1" style="color: #e2e8f0">Reducing <b>MTTR</b> often beats trying to prevent every failure.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

برای اینکه Reliability رو از یک حس کلی تبدیل کنیم به چیزی که بشه روش کار کرد، باید اندازه‌گیریش کنیم. دو تا از معروف‌ترین متریک‌ها MTBF و MTTR هستن.

اول MTBF یا Mean Time Between Failures: فرمولش می‌شه مجموع زمان کارکرد سیستم تقسیم بر تعداد خرابی‌ها. مثلاً اگر یک سرور در طول ۱۰٬۰۰۰ ساعت کارکرد، ۵ بار خراب بشه، MTBF می‌شه ۲٬۰۰۰ ساعت؛ یعنی به‌طور میانگین حدود ۸۳ روز یک بار خراب می‌شه. برای یک سرور تکی عدد خوبی به نظر می‌رسه، درسته؟ اما حالا مقیاس رو بزرگ کنید: اگر ۱۰۰ تا سرور داشته باشید که هر کدوم MTBF دو هزار ساعته دارن، به‌طور میانگین تقریباً هر روز یک سرور خراب می‌شه! پس در مقیاس بالا، خرابی استثنا نیست؛ یک اتفاق روزمره‌ست.

متریک دوم MTTR یا Mean Time To Recovery هست: فرمولش می‌شه مجموع زمان Downtime تقسیم بر تعداد خرابی‌ها. مثلاً اگر در طول ۵ خرابی، جمعاً ۱۰ ساعت از کار افتاده باشیم، MTTR می‌شه ۲ ساعت به ازای هر خرابی.

نکته‌ی استراتژیک خیلی مهم اینجاست: تلاش برای اینکه MTBF رو به بی‌نهایت برسونیم و جلوی همه‌ی خرابی‌ها رو بگیریم هم خیلی گرونه و هم غیرممکن. در عوض، کم کردن MTTR—یعنی سریع‌تر کشف کردن خطا، سریع‌تر تشخیص دادن علت، سریع‌تر تعمیر کردن و سریع‌تر تأیید کردن—خیلی وقت‌ها بیشترین بازده رو برای بالا بردن Reliability داره.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Loud vs. Silent Failures</div>

# Error Rate vs. Data Correctness

<div class="sc-grid-2 mt-2">
<div class="sc-card">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Loud Failures</span>
<span class="text-xs muted uppercase tracking-wider">Error Rate</span>
</div>
<div class="sc-mono mt-3 p-3 rounded-xl text-sm font-bold" style="background: rgba(7,16,24,0.65); color: #fecaca; border: 1px solid rgba(248,113,113,0.3)">
Error Rate = (Failed Requests / Total Requests) × 100%
</div>
<div v-click="1" class="mt-3 space-y-2">
<div class="flex items-center justify-between px-3 py-2 rounded-lg" style="background: rgba(7,16,24,0.5)">
<span class="text-sm font-semibold">Critical systems</span>
<span class="sc-mono text-sm good" style="color: var(--sc-good)">&lt; 0.01% <span class="muted">(1 in 10,000)</span></span>
</div>
<div class="flex items-center justify-between px-3 py-2 rounded-lg" style="background: rgba(7,16,24,0.5)">
<span class="text-sm font-semibold">Standard systems</span>
<span class="sc-mono text-sm gold">&lt; 0.1% <span class="muted">(1 in 1,000)</span></span>
</div>
<div class="flex items-center justify-between px-3 py-2 rounded-lg" style="background: rgba(7,16,24,0.5)">
<span class="text-sm font-semibold">Tolerant systems</span>
<span class="sc-mono text-sm teal">&lt; 1% <span class="muted">(1 in 100)</span></span>
</div>
</div>
</div>

<div class="sc-card" style="border-color: rgba(244, 193, 74, 0.45)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Silent Failures</span>
<span class="text-xs muted uppercase tracking-wider">Data Correctness</span>
</div>
<div class="sc-mono mt-3 p-3 rounded-xl text-sm font-bold" style="background: rgba(7,16,24,0.65); color: var(--cache-gold); border: 1px solid rgba(244,193,74,0.3)">
Data Correctness = (Correct Responses / Total Responses) × 100%
</div>
<div v-click="2" class="sc-card bad mt-3" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-wider font-bold" style="color: #fecaca">The Silent Failure Trap</div>
<div class="mt-2 flex gap-2 flex-wrap">
<span class="sc-chip good" style="font-size: 0.82rem; padding: 0.18rem 0.6rem">99.99% Availability</span>
<span class="sc-chip good" style="font-size: 0.82rem; padding: 0.18rem 0.6rem">0.01% Error Rate</span>
</div>
<div class="text-sm mt-2 leading-snug" style="color: #e2e8f0">
Dashboard looks green — yet the system <b>still fails</b> if <b>1%</b> of successful responses return wrong data.
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

کنار MTBF و MTTR، دو تا متریک دیگه داریم که یکی خطاهای پرسرصدا رو نشون می‌ده و اون یکی خطاهای بی‌صدا رو: Error Rate و Data Correctness.

Error Rate یعنی تعداد درخواست‌های ناموفق تقسیم بر کل درخواست‌ها ضربدر صد. بسته به حساسیت سیستم، آستانه‌های قابل قبول متفاوته: توی سیستم‌های حیاتی و critical معمولاً باید کمتر از ۰٫۰۱ درصد باشه، یعنی کمتر از ۱ خطا در هر ۱۰٬۰۰۰ درخواست. توی سیستم‌های استاندارد کمتر از ۰٫۱ درصد یا ۱ در ۱٬۰۰۰. و توی سیستم‌هایی که تحمل خطای بیشتری دارن، کمتر از ۱ درصد یا ۱ در ۱۰۰.

اما خطرناک‌ترین متریک که خیلی وقت‌ها توی سیستم‌های توزیع‌شده نادیده گرفته می‌شه، Data Correctness هست: تعداد پاسخ‌های درست تقسیم بر کل پاسخ‌ها ضربدر صد.

به این تله دقت کنید: فرض کنید داشبورد مانیتورینگ شما کاملاً سبزه؛ ۹۹٫۹۹ درصد Availability دارید و فقط ۰٫۰۱ درصد Error Rate. همه فکر می‌کنن اوضاع عالیه! اما اگر فقط ۱ درصد از همین پاسخ‌های «موفق»، داده‌ی اشتباه برگردونن، سیستم شما در سکوت کامل داره شکست می‌خوره. خطای پرسرصدا سریع آلارم می‌زنه و پیداش می‌کنیم، اما خطای بی‌صدا می‌تونه هفته‌ها ادامه پیدا کنه و به اعتماد کاربرا و داده‌ها آسیب جدی بزنه.

</div>
-->

---
layout: default
class: sc
section: Failure Modes
---

<div class="sc-kicker">Root Causes</div>

# Sources of Unreliability

<div class="sc-grid-3 mt-2">
<div v-click="1" class="sc-card">
<div class="sc-chip bad" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">1 · Hardware</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Hardware Failures</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Wear, bad sectors, overheated CPUs — a statistical certainty at scale.</div>
</div>

<div v-click="2" class="sc-card">
<div class="sc-chip bad" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">2 · Software</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Software Bugs</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Systematic failures; silent data corruptions are far more dangerous than crashes.</div>
</div>

<div v-click="3" class="sc-card">
<div class="sc-chip gold" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">3 · Config</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Configuration Errors</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Single typos bringing down fleets (e.g., <b>AWS S3 2017</b> command outage).</div>
</div>
</div>

<div class="sc-grid-2 mt-3">
<div v-click="4" class="sc-card">
<div class="sc-chip gold" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">4 · Operations</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Human Error</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Bad deployments, mistyped commands, and rushed incident triage under pressure.</div>
</div>

<div v-click="5" class="sc-card bad">
<div class="sc-chip bad" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">5 · Traffic</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Overload &amp; Cascades</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Slowdowns turn into queues, timeouts, retry storms, and total system collapse.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا بپرسیم اصلاً چرا سیستم‌ها غیرقابل اعتماد می‌شن؟ پنج تا منبع اصلی وجود داره که باید بشناسیمشون.

اول، خرابی سخت‌افزار: دیسک‌ها فرسوده می‌شن و bad sector می‌گیرن، CPUها داغ می‌کنن و قطعات از کار می‌افتن. این خرابی‌ها تصادفی هستن و همون‌طور که با MTBF دیدیم، وقتی تعداد سرورها زیاد می‌شه، رخ دادنشون از نظر آماری قطعیه.

دوم، باگ‌های نرم‌افزاری: برخلاف سخت‌افزار که معمولاً یک ماشین رو درگیر می‌کنه، باگ نرم‌افزاری systematic هست و می‌تونه همه‌ی نودها رو هم‌زمان تحت تأثیر قرار بده. بدتر از همه، باگی که باعث crash می‌شه سریع دیده می‌شه، اما باگی که بی‌صدا داده رو خراب می‌کنه خیلی خطرناک‌تره.

سوم، خطاهای پیکربندی یا Configuration Errors: یک اشتباه تایپی ساده توی تنظیمات می‌تونه کل یک ناوگان سرور رو از کار بندازه. مثال معروفش حادثه‌ی AWS S3 در سال ۲۰۱۷ هست که یک دستور اشتباه باعث قطعی گسترده شد.

چهارم، خطای انسانی: دیپلویمنت‌های اشتباه، دستورهای غلط و تصمیم‌های عجولانه موقع مدیریت بحران.

و پنجم، Overload و خرابی‌های زنجیره‌ای یا Cascades: وقتی فشار زیاد می‌شه، پاسخ‌ها کند می‌شن، صف‌ها پر می‌شن، timeoutها شروع می‌شن، کاربرا و سرویس‌ها پشت سر هم retry می‌کنن و یک طوفان retry کل سیستم رو زمین می‌زنه.

</div>
-->

---
layout: default
class: sc
section: Principles
---

<div class="sc-kicker">Defensive System Engineering</div>

# Key Principles of Reliable Systems

<div class="sc-lead">Don't assume components won't break — <b>design the system to survive when they do</b>.</div>

<div class="sc-grid-3 mt-2">
<div v-click="1" class="sc-card">
<div class="flex items-center gap-2">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#5eead4" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="8" height="16" rx="2"/><rect x="13" y="4" width="8" height="16" rx="2"/></svg>
<div class="sc-card-title" style="font-size: 1.12rem">Redundancy</div>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Spare components ready to take over immediately.</div>
</div>

<div v-click="2" class="sc-card">
<div class="flex items-center gap-2">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 2l4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/></svg>
<div class="sc-card-title" style="font-size: 1.12rem">Failover Mechanisms</div>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Automatic failure detection and seamless cutover.</div>
</div>

<div v-click="3" class="sc-card">
<div class="flex items-center gap-2">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#a5b4fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="19" cy="12" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M7.5 12L16.5 6M7.5 12H16.5M7.5 12L16.5 18"/></svg>
<div class="sc-card-title" style="font-size: 1.12rem">Load Balancing</div>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Spreading load and eliminating single points of failure.</div>
</div>
</div>

<div class="sc-grid-2 mt-3">
<div v-click="4" class="sc-card">
<div class="flex items-center gap-2">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#f4c14a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg>
<div class="sc-card-title" style="font-size: 1.12rem">Monitoring &amp; Alerting</div>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Real-time health visibility to catch issues before they escalate.</div>
</div>

<div v-click="5" class="sc-card">
<div class="flex items-center gap-2">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fb923c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L4 5v6c0 5.5 3.4 10.4 8 11.8 4.6-1.4 8-6.3 8-11.8V5l-8-3z"/><path d="M9 12l2 2 4-4"/></svg>
<div class="sc-card-title" style="font-size: 1.12rem">Graceful Degradation</div>
</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Preserving core functions when non-critical parts fail.</div>
</div>
</div>

<!--
<div dir="rtl">

فلسفه‌ی اصلی طراحی سیستم‌های reliable این نیست که فرض کنیم هیچ‌چیز خراب نمی‌شه؛ برعکس، فرض می‌کنیم همه‌چیز بالاخره خراب می‌شه، و سیستم رو طوری طراحی می‌کنیم که با وجود این خرابی‌ها به کارش ادامه بده. این فلسفه روی پنج اصل کلیدی استواره.

اصل اول، Redundancy: یعنی قطعات و سرورهای اضافه داشته باشیم که آماده باشن در لحظه جایگزین بخش خراب بشن.

اصل دوم، Failover Mechanisms: فقط داشتن سرور اضافه کافی نیست؛ سیستم باید بتونه به‌طور خودکار خرابی رو تشخیص بده و بدون وقفه ترافیک یا مسئولیت رو منتقل کنه.

اصل سوم، Load Balancing: پخش کردن بار بین چندین سرور تا هم فشار روی یک نقطه جمع نشه و هم Single Point of Failure از بین بره.

اصل چهارم، Monitoring & Alerting: دید لحظه‌ای از سلامت سیستم داشته باشیم تا مشکلات رو قبل از اینکه بزرگ بشن و به کاربر برسن، پیدا کنیم.

و اصل پنجم، Graceful Degradation: یعنی وقتی بخش‌های غیرحیاتی سیستم از کار می‌افتن، به جای اینکه کل سرویس خاموش بشه، قابلیت‌های اصلی و حیاتی رو حفظ کنیم.

حالا بریم سراغ تکنیک‌های عملی که این اصول رو توی معماری پیاده می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Techniques
---

<div class="sc-kicker">Surviving Hardware &amp; Datacenter Faults</div>

# Redundant Architectures &amp; Data Replication

<svg viewBox="0 0 900 285" class="sc-svg mt-1">
<!-- Tier 1: Redundant Web Tier -->
<rect x="12" y="12" width="435" height="258" rx="16" fill="rgba(21,35,56,0.45)" stroke="rgba(94,234,212,0.28)" stroke-width="1.5" />
<text x="30" y="38" style="font-size:13px" font-weight="700" fill="#5eead4" letter-spacing="1.4">REDUNDANT WEB TIER</text>

<ScGlyph kind="user" :x="72" :y="148" :scale="0.82" label="Users" :labelSize="14" />
<ScArrow :x1="72" :y1="148" :x2="195" :y2="148" :gap="34" color="#5eead4" flow />
<ScGlyph kind="lb" :x="195" :y="148" :scale="0.88" label="Load Balancer" :labelSize="13" />

<ScArrow :x1="226" :y1="132" :x2="340" :y2="82" color="#34d399" flow />
<ScArrow :x1="226" :y1="148" :x2="340" :y2="148" color="#f87171" dashed />
<ScArrow :x1="226" :y1="164" :x2="340" :y2="214" color="#34d399" flow />

<ScGlyph kind="app" :x="375" :y="78" :scale="0.72" label="Web 1" :labelSize="13" />
<g>
<ScGlyph kind="app" :x="375" :y="148" :scale="0.72" state="hot" label="Web 2" :labelSize="13" />
<circle cx="399" cy="126" r="11" fill="#ef4444" stroke="#071018" stroke-width="2.5" />
<path d="M394 121 L404 131 M404 121 L394 131" stroke="#fff" stroke-width="2.2" stroke-linecap="round" />
</g>
<ScGlyph kind="app" :x="375" :y="218" :scale="0.72" label="Web 3" :labelSize="13" />

<!-- Bridge from Web Tier to Primary DB -->
<ScArrow :x1="418" :y1="148" :x2="545" :y2="148" :gap2="36" color="#f4c14a" flow label="Writes" :ly="-12" :labelSize="13" />

<!-- Tier 2: Multi-Location Data Replication -->
<rect x="485" y="12" width="403" height="258" rx="16" fill="rgba(21,35,56,0.45)" stroke="rgba(244,193,74,0.3)" stroke-width="1.5" />
<text x="503" y="38" style="font-size:13px" font-weight="700" fill="#f4c14a" letter-spacing="1.4">MULTI-LOCATION REPLICATION</text>

<ScGlyph kind="db" :x="568" :y="148" :scale="0.88" label="Primary DB" :labelSize="13" />

<ScArrow :x1="600" :y1="130" :x2="740" :y2="92" color="#f4c14a" flow label="Replicate" :ly="-12" :labelSize="12" />
<ScArrow :x1="600" :y1="166" :x2="740" :y2="204" color="#f4c14a" flow label="Replicate" :ly="20" :labelSize="12" />

<rect x="738" y="54" width="132" height="90" rx="12" fill="rgba(52,211,153,0.06)" stroke="rgba(52,211,153,0.35)" stroke-dasharray="5 4" />
<ScGlyph kind="db" :x="804" :y="90" :scale="0.68" label="Replica (DC A)" :labelSize="12" />

<rect x="738" y="162" width="132" height="90" rx="12" fill="rgba(94,234,212,0.06)" stroke="rgba(94,234,212,0.35)" stroke-dasharray="5 4" />
<ScGlyph kind="db" :x="804" :y="198" :scale="0.68" label="Replica (DC B)" :labelSize="12" />
</svg>

<div class="sc-grid-2 mt-2">
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1rem">Redundant Web Tier</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Load Balancer detects crashed servers and reroutes traffic automatically.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1rem">Cross-Datacenter Survival</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Primary DB replicates to DC A &amp; DC B — storage survives local &amp; DC failures.</div>
</div>
</div>

<!--
<div dir="rtl">

اولین تکنیک عملی، ترکیب معماری Redundant با Data Replication در چند مکان مجزاست.

سمت چپ، لایه‌ی وب رو می‌بینید: به جای یک وب‌سرور، چند تا وب‌سرور پشت یک Load Balancer قرار می‌دیم. اگر یکی از سرورها—مثلاً Web 2—از کار بیفته، Load Balancer سریع متوجه می‌شه و ترافیک رو به‌صورت خودکار بین سرورهای سالم پخش می‌کنه، بدون اینکه کاربر قطعی حس کنه. یعنی همیشه بیشتر از حداقلِ مورد نیاز، component آماده داریم.

سمت راست، لایه‌ی داده رو داریم: یک Primary DB که داده‌هاش رو به replicaهایی در مکان‌های جداگانه، یعنی Data Center A و Data Center B، replicate می‌کنه.

فایده‌ی این جداسازی چیه؟ اگر فقط یک دیسک یا یک سرور دیتابیس خراب بشه، یا حتی اگر کل یک Data Center دچار قطعی بشه، داده‌ها همچنان توی دیتاسنتر دیگه سالم هستن و سیستم می‌تونه به کارش ادامه بده.

</div>
-->

---
layout: default
class: sc
section: Techniques
---

<div class="sc-kicker">Preventing Catastrophic Blackouts</div>

# Graceful Degradation: 4 Service Levels

<div class="sc-lead">As load spikes or components fail, <b>shed non-essential features</b> to keep core commerce alive.</div>

<div class="space-y-2.5 mt-2">
<div v-click="1" class="sc-card flex items-center gap-4" style="padding: 0.72rem 1.1rem; border-color: rgba(52,211,153,0.45); background: rgba(52,211,153,0.08)">
<span class="sc-chip good" style="min-width: 11.5rem; justify-content: center; font-size: 0.9rem">Level 1 · Full Service</span>
<div class="text-sm" style="color: var(--sc-ink)">Personalized recommendations · Real-time inventory · All payment methods</div>
</div>

<div v-click="2" class="sc-card flex items-center gap-4" style="padding: 0.72rem 1.1rem; border-color: rgba(94,234,212,0.4); background: rgba(94,234,212,0.07)">
<span class="sc-chip teal" style="min-width: 11.5rem; justify-content: center; font-size: 0.9rem">Level 2 · Partial Service</span>
<div class="text-sm" style="color: var(--sc-ink)">Generic recommendations · Cached inventory · Primary payment options</div>
</div>

<div v-click="3" class="sc-card flex items-center gap-4" style="padding: 0.72rem 1.1rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<span class="sc-chip gold" style="min-width: 11.5rem; justify-content: center; font-size: 0.9rem">Level 3 · Core Only</span>
<div class="text-sm" style="color: var(--sc-ink)">Browse products · Checkout with basic payment</div>
</div>

<div v-click="4" class="sc-card flex items-center gap-4" style="padding: 0.72rem 1.1rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.08)">
<span class="sc-chip bad" style="min-width: 11.5rem; justify-content: center; font-size: 0.9rem">Level 4 · Emergency Mode</span>
<div class="text-sm" style="color: var(--sc-ink)">Cached product pages · Accept orders for later processing</div>
</div>
</div>

<div v-click="4" class="sc-chips mt-3">
<span class="sc-chip good">Controlled step-down</span>
<span class="sc-chip bad">Avoids total blackout</span>
</div>

<!--
<div dir="rtl">

تکنیک دوم، Graceful Degradation هست. به جای اینکه سیستم فقط دو حالت «صددرصد کار می‌کنه» یا «کاملاً خاموشه» داشته باشه، چند سطح سرویس تعریف می‌کنیم و هر وقت فشار زیاد شد یا بخشی از سیستم خراب شد، پله‌پله پایین می‌آیم.

بیایید این رو روی یک فروشگاه آنلاین در چهار سطح ببینیم:

سطح ۱، Full Service: حالت عادیه؛ پیشنهادهای شخصی‌سازی‌شده داریم، موجودی انبار لحظه‌ایه و همه‌ی روش‌های پرداخت فعال‌ان.

سطح ۲، Partial Service: فشار بالا رفته یا سرویس پیشنهاددهنده دچار مشکل شده. به جای پیشنهادهای شخصی‌سازی‌شده، پیشنهادهای عمومی نشون می‌دیم، موجودی رو از کش می‌خونیم و فقط روش‌های پرداخت اصلی رو نگه می‌داریم.

سطح ۳، Core Only: شرایط سخت‌تر شده. فقط هسته‌ی اصلی رو نگه می‌داریم: کاربر بتونه محصولات رو ببینه و با یک روش پرداخت پایه خریدش رو نهایی کنه.

سطح ۴، Emergency Mode: در شدیدترین بحران، صفحات محصول رو از کش نشون می‌دیم و سفارش‌ها رو ثبت می‌کنیم تا بعداً پردازش بشن.

با این طراحی پله‌ای، حتی در بدترین شرایط هم به جای یک خاموشی کامل و فاجعه‌بار، سیستم همچنان ارزش اصلیش رو به کاربر می‌ده.

</div>
-->

---
layout: default
class: sc
section: Techniques
---

<div class="sc-kicker">Containing Failing Dependencies</div>

# Circuit Breaker Pattern

<div class="sc-lead">Stop calling a failing dependency — <b>prevent thread pool exhaustion</b> and let it recover.</div>

<svg viewBox="0 0 880 225" class="sc-svg mt-1">
<!-- Closed -->
<rect x="35" y="72" width="195" height="82" rx="16" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.5" />
<text x="132" y="106" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#a7f3d0">Closed</text>
<text x="132" y="132" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Normal operation · counts failures</text>

<!-- Closed -> Open -->
<ScArrow :x1="230" :y1="113" :x2="342" :y2="113" color="#f87171" :width="3" label="5 failures / 30s" :ly="-14" :labelSize="13" />

<!-- Open -->
<g v-click="1">
<rect x="342" y="72" width="195" height="82" rx="16" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2.5" />
<text x="440" y="106" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fecaca">Open</text>
<text x="440" y="132" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Fail fast · dependency recovers</text>
</g>

<!-- Open -> Half-Open -->
<g v-click="2">
<ScArrow :x1="537" :y1="113" :x2="650" :y2="113" color="#f4c14a" :width="3" label="30s cooldown" :ly="-14" :labelSize="13" />
<rect x="650" y="72" width="195" height="82" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.5" />
<text x="747" y="106" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fde68a">Half-Open</text>
<text x="747" y="132" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Limited probe requests</text>

<!-- Half-Open -> Closed -->
<ScArrow :points="[[747, 72], [747, 20], [132, 20], [132, 72]]" color="#34d399" :width="2.5" label="Probes succeed" :ly="-8" :labelSize="13" />

<!-- Half-Open -> Open -->
<ScArrow :points="[[747, 154], [747, 204], [440, 204], [440, 154]]" color="#f87171" :width="2.5" dashed label="Probe fails" :ly="-8" :labelSize="13" />
</g>
</svg>

<div v-click="3" class="sc-chips mt-3">
<span class="sc-chip bad">Without it: Threads block &amp; exhaust pool</span>
<span class="sc-chip good">With it: Fast failure protects callers &amp; lets dependency heal</span>
</div>

<!--
<div dir="rtl">

تکنیک سوم، الگوی Circuit Breaker هست. تصور کنید سرویس شما به یک dependency بیرونی وصل می‌شه و اون dependency خراب شده یا خیلی کند جواب می‌ده. اگر مدام بهش درخواست بفرستید و منتظر timeout بمونید، threadهای خودتون قفل می‌شن، thread pool پر می‌شه و خرابی به کل سیستم شما سرایت می‌کنه.

Circuit Breaker دقیقاً مثل فیوز برق عمل می‌کنه و یک ماشین حالتِ سه‌مرحله‌ای داره:

حالت اول، Closed: مدار بسته‌ست و سیستم به‌طور عادی کار می‌کنه، اما تعداد خطاها رو می‌شماره.

وقتی خطاها از یک آستانه بگذرن—مثلاً ۵ خطا در ۳۰ ثانیه—مدار وارد حالت Open می‌شه. توی حالت Open، درخواست‌ها اصلاً به سرویس خراب فرستاده نمی‌شن و فوراً fail fast می‌شن. این کار دو تا فایده داره: هم منابع و threadهای خودمون هدر نمی‌ره، هم به سرویس خراب فرصت می‌دیم خودش رو بازیابی کنه.

بعد از تموم شدن زمان cooldown—مثلاً ۳۰ ثانیه—مدار وارد حالت Half-Open می‌شه. اینجا فقط تعداد محدودی درخواست آزمایشی یا probe می‌فرسته تا سلامت سرویس رو تست کنه. اگر این درخواست‌ها موفق بودن، مدار دوباره Closed می‌شه؛ و اگر شکست خوردن، دوباره به حالت Open برمی‌گرده.

</div>
-->

---
layout: default
class: sc
section: Techniques
---

<div class="sc-kicker">Preventing Duplicate Side Effects</div>

# Idempotency: Making Retries Safe

<div class="sc-lead">When the network drops a response, a blind retry can charge <b>$200 instead of $100</b>.</div>

<svg viewBox="0 0 900 245" class="sc-svg mt-1">
<!-- Lifelines -->
<ScGlyph kind="user" :x="120" :y="34" :scale="0.62" label="Client" :labelSize="13" labelPos="above" />
<ScGlyph kind="app" :x="450" :y="34" :scale="0.62" label="Payment Server" :labelSize="13" labelPos="above" />
<ScGlyph kind="db" :x="780" :y="34" :scale="0.62" label="Database" :labelSize="13" labelPos="above" />

<line x1="120" y1="54" x2="120" y2="236" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 5" />
<line x1="450" y1="54" x2="450" y2="236" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 5" />
<line x1="780" y1="54" x2="780" y2="236" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 5" />

<!-- 1st Request -->
<ScArrow :x1="126" :y1="82" :x2="444" :y2="82" color="#5eead4" :width="2.5" label="1. Transfer $100 · ID: abc123" :ly="-9" :labelSize="13" />
<ScArrow :x1="456" :y1="100" :x2="774" :y2="100" color="#f4c14a" :width="2.5" label="Execute &amp; store abc123 + result" :ly="-9" :labelSize="13" />

<!-- Dropped Response -->
<g v-click="1">
<ScArrow :x1="444" :y1="130" :x2="255" :y2="130" color="#f87171" :width="2.5" dashed label="Response lost in network" :ly="-9" :labelSize="13" />
<circle cx="242" cy="130" r="11" fill="#ef4444" stroke="#071018" stroke-width="2.5" />
<path d="M237 125 L247 135 M247 125 L237 135" stroke="#fff" stroke-width="2.2" stroke-linecap="round" />
</g>

<!-- Retry with same key -->
<g v-click="2">
<ScArrow :x1="126" :y1="172" :x2="444" :y2="172" color="#a5b4fc" :width="2.5" label="2. Retry · Transfer $100 · ID: abc123" :ly="-9" :labelSize="13" />
<ScArrow :x1="456" :y1="190" :x2="774" :y2="190" color="#34d399" :width="2.5" both label="Key abc123 exists → skip execution" :ly="-9" :labelSize="13" />
<ScArrow :x1="444" :y1="220" :x2="126" :y2="220" color="#34d399" :width="2.5" label="Return stored success ($100 once)" :ly="-9" :labelSize="13" />
</g>
</svg>

<div v-click="2" class="sc-chips mt-2">
<span class="sc-chip gold">Idempotency Key: abc123</span>
<span class="sc-chip good">Safe retries · Charged once</span>
<span class="sc-chip teal">Standard in payment systems (Stripe, PayPal)</span>
</div>

<!--
<div dir="rtl">

تکنیک چهارم یکی از کلیدی‌ترین مفاهیم برای حفظ Data Correctness هست: Idempotency.

مشکل از کجا شروع می‌شه؟ فرض کنید کاربر می‌خواد ۱۰۰ دلار انتقال بده. کلاینت درخواست رو می‌فرسته، سرور عملیات رو با موفقیت انجام می‌ده و توی دیتابیس ثبت می‌کنه، اما درست وقتی می‌خواد جواب رو برگردونه، شبکه قطع می‌شه و پاسخ به دست کلاینت نمی‌رسه. حالا کلاینت هیچ راهی نداره بفهمه عملیات انجام شده یا نه! اگر کورکورانه دوباره درخواست رو بفرسته، ممکنه به جای ۱۰۰ دلار، ۲۰۰ دلار از حساب کاربر کم بشه.

راه‌حل چیه؟ استفاده از یک کلید یکتا به اسم Idempotency Key، مثلاً با شناسه‌ی abc123.

توی درخواست اول، سرور می‌بینه این کلید قبلاً ثبت نشده؛ پس انتقال ۱۰۰ دلار رو انجام می‌ده و کلید abc123 رو همراه با نتیجه‌ی عملیات توی دیتابیس ذخیره می‌کنه. حالا اگر جواب توی شبکه گم شد و کلاینت با همون کلید abc123 دوباره retry کرد، سرور چک می‌کنه و می‌بینه این کلید از قبل وجود داره؛ پس عملیات رو دوباره اجرا نمی‌کنه و همون نتیجه‌ی موفق ذخیره‌شده رو برمی‌گردونه.

به همین دلیل Idempotency یک استاندارد اصلی توی سیستم‌های پرداخت مثل Stripe و PayPal هست؛ چون تضمین می‌کنه درخواست‌های تکراری هرگز اثر تکراری توی دنیای واقعی ایجاد نکنن.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways &amp; The Practical Test</div>

# Summary: Building for Reliability

<div class="sc-grid-2 mt-2">
<div v-click="1" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">1</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Correctness Over Time</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Reliability means performing the intended function correctly under faults — not merely responding.</div>
</div>
</div>

<div v-click="2" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">2</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Measure What Matters</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Track MTBF, MTTR, Error Rate, and especially Data Correctness to catch silent failures.</div>
</div>
</div>

<div v-click="3" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">3</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Contain &amp; Degrade</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Use Redundancy, Replication, Circuit Breakers, and Graceful Degradation to avoid cascades.</div>
</div>
</div>

<div v-click="4" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">4</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Safeguard State with Idempotency</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Use unique Idempotency Keys so retries never corrupt state or double-charge users.</div>
</div>
</div>
</div>

<div v-click="5" class="sc-card mt-4" style="padding: 0.95rem 1.25rem; border-color: rgba(244, 193, 74, 0.55); background: rgba(244, 193, 74, 0.1)">
<div class="text-xs uppercase tracking-widest gold font-bold">The Golden Question</div>
<div class="mt-1 text-lg leading-snug font-semibold" style="color: var(--sc-ink)">
"If a dependency returns wrong data, responds slow, or fails entirely — what does the user see, and does the system recover on its own?"
</div>
</div>

<!--
<div dir="rtl">

بیایید کل این جلسه رو در چهار نکته‌ی کلیدی جمع‌بندی کنیم:

اول، Reliability یعنی درست کار کردن سیستم در طول زمان و در برابر خرابی‌ها؛ صرفاً جواب دادن کافی نیست، جواب باید درست باشه.

دوم، باید متریک‌های درست رو اندازه بگیریم: MTBF و MTTR برای فهمیدن الگوی خرابی و سرعت بازیابی، Error Rate برای خطاهای آشکار، و از همه مهم‌تر Data Correctness برای شکار کردن خطاهای بی‌صدا.

سوم، با Redundancy، Replication، Circuit Breaker و Graceful Degradation جلوی گسترش خرابی‌ها رو می‌گیریم تا یک مشکل محلی به خاموشی کامل تبدیل نشه.

چهارم، با Idempotency از پول و وضعیت داده‌های کاربر در برابر retryهای شبکه محافظت می‌کنیم.

در نهایت، هر وقت یک سیستم طراحی می‌کنید، این سؤال طلایی رو از خودتون بپرسید: «اگر یکی از dependencyها داده‌ی غلط برگردونه، کند جواب بده یا کلاً از کار بیفته، کاربر دقیقاً چی می‌بینه و آیا سیستم خودش به‌تنهایی برمی‌گرده به حالت عادی؟»

Reliability یک ویژگی اتفاقی نیست؛ نتیجه‌ی طراحی آگاهانه برای خرابی، اندازه‌گیری دقیق و واکنش کنترل‌شده‌ست. ممنون که تا پایان این جلسه همراه بودید.

</div>
-->
