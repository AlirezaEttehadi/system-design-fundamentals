---
theme: default
title: Scalability
info: |
  Scalability — System Design Fundamentals.
  A Persian-narrated video that follows one social-media app as it outgrows its first server.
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
  ogTitle: Scalability
  ogDescription: System Design Fundamentals — scaling one social-media app, one bottleneck at a time
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 43%">
<div class="sc-kicker">One app · one bottleneck at a time</div>
<h1>Scalability</h1>
<div class="mt-4 text-2xl muted leading-snug">System Design Fundamentals</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 560 330" class="sc-svg">
<g class="sc-in" style="--d:.1s"><ScGlyph kind="app" :x="50" :y="165" :scale="1" label="One server" /></g>
<g class="sc-in" style="--d:.3s"><path d="M105 165 H150" stroke="#6d829b" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round" /><polygon points="162,165 150,158 150,172" fill="#6d829b" /></g>
<g class="sc-in" style="--d:.5s"><ScGlyph kind="lb" :x="215" :y="165" :scale="0.8" labelPos="none" /></g>
<g class="sc-in" style="--d:.7s">
<ScGlyph kind="app" :x="340" :y="60" :scale="0.8" labelPos="none" />
<ScGlyph kind="app" :x="340" :y="165" :scale="0.8" labelPos="none" />
<ScGlyph kind="app" :x="340" :y="270" :scale="0.8" labelPos="none" />
<ScArrow :x1="215" :y1="165" :x2="340" :y2="60" :gap="30" color="#475a73" />
<ScArrow :x1="215" :y1="165" :x2="340" :y2="165" :gap="30" color="#475a73" />
<ScArrow :x1="215" :y1="165" :x2="340" :y2="270" :gap="30" color="#475a73" />
</g>
<g class="sc-in" style="--d:.9s">
<ScGlyph kind="cache" :x="470" :y="60" :scale="0.8" labelPos="none" />
<ScGlyph kind="db" :x="470" :y="165" :scale="0.8" labelPos="none" />
<ScGlyph kind="queue" :x="470" :y="270" :scale="0.8" labelPos="none" />
<ScArrow :x1="340" :y1="165" :x2="470" :y2="60" :gap="30" color="#475a73" />
<ScArrow :x1="340" :y1="165" :x2="470" :y2="165" :gap="30" color="#475a73" />
<ScArrow :x1="340" :y1="165" :x2="470" :y2="270" :gap="30" color="#475a73" />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید. توی این ویدیو درباره‌ی Scalability در System Design صحبت می‌کنیم.

برای اینکه مفهوم‌ها ملموس بشن، یک social media app رو در نظر می‌گیریم که با یک server ساده شروع می‌کنه و کم‌کم رشد می‌کنه. توی هر مرحله می‌بینیم چه چیزی به limit خودش می‌رسه و چه تغییری لازمه.

همون‌طور که روی اسلاید می‌بینید، system از یک server شروع می‌شه و به مجموعه‌ای از components مختلف می‌رسه. بیایید از سؤال اصلی شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">The Core Question</div>

<h1 style="font-size: 2.7rem; max-width: 46rem">What happens when the system outgrows its first server?</h1>

<div class="sc-chips mt-3" style="height: 2.4rem">
<span v-click="1" class="sc-chip gold">More users</span>
<span v-click="2" class="sc-chip gold">More traffic</span>
<span v-click="3" class="sc-chip gold">More data</span>
</div>

<svg viewBox="0 0 880 270" class="sc-svg mt-2">
<g>
<ScGlyph kind="user" :x="40" :y="135" :scale="0.6" labelPos="none" />
<ScArrow :x1="40" :y1="135" :x2="740" :y2="135" :gap1="26" :gap2="62" color="#7dd3fc" flow />
</g>
<g v-click="1">
<ScGlyph kind="user" :x="40" :y="95" :scale="0.6" labelPos="none" />
<ScGlyph kind="user" :x="40" :y="175" :scale="0.6" labelPos="none" />
<ScArrow :x1="40" :y1="95" :x2="740" :y2="125" :gap1="26" :gap2="62" color="#7dd3fc" flow />
<ScArrow :x1="40" :y1="175" :x2="740" :y2="145" :gap1="26" :gap2="62" color="#7dd3fc" flow />
</g>
<g v-click="2">
<ScGlyph kind="user" :x="40" :y="55" :scale="0.6" labelPos="none" />
<ScGlyph kind="user" :x="40" :y="215" :scale="0.6" labelPos="none" />
<ScArrow :x1="40" :y1="55" :x2="740" :y2="115" :gap1="26" :gap2="62" color="#7dd3fc" flow />
<ScArrow :x1="40" :y1="215" :x2="740" :y2="155" :gap1="26" :gap2="62" color="#7dd3fc" flow />
<ScArrow :x1="40" :y1="135" :x2="740" :y2="135" :gap1="26" :gap2="62" color="#7dd3fc" flow />
</g>
<ScGlyph kind="app" :x="780" :y="135" :scale="1.3" :state="$clicks > 1 ? 'hot' : 'normal'" label="First server" />
</svg>

<!--
<div dir="rtl">

حالا به سؤال اصلی ویدیو می‌رسیم. server اولمون رو در نظر بگیرید: اول کار فقط چند user داره و همه‌چیز خوب کار می‌کنه.

اما وقتی app محبوب‌تر می‌شه، سه چیز با هم بزرگ می‌شن: تعداد users، traffic volume، و data volume. هر کدوم از این‌ها می‌تونه capacity همون settings اولیه رو پر کنه.

پس سؤال اینه: وقتی system از اولین server بزرگ‌تر می‌شه، چه اتفاقی می‌افته؟ برای جواب دادن، اول خود system کوچیک رو دقیق نگاه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">Where we start</div>

# A Small System

<div class="sc-lead">Everything runs on <b>one machine</b>.</div>

<svg viewBox="0 0 880 300" class="sc-svg mt-2">
<ScGlyph kind="user" :x="110" :y="130" :scale="1.2" label="Users" />
<rect x="300" y="20" width="520" height="240" rx="22" fill="rgba(147,166,189,0.06)" stroke="#6d829b" stroke-width="2.5" stroke-dasharray="9 7" />
<rect x="330" y="4" width="170" height="34" rx="17" fill="#152338" stroke="#6d829b" stroke-width="2" />
<text x="415" y="27" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#eaf0f8">Single Server</text>
<ScGlyph kind="app" :x="450" :y="130" :scale="1.2" label="Application" />
<ScGlyph kind="db" :x="670" :y="130" :scale="1.2" label="Database" />
<ScArrow :x1="110" :y1="130" :x2="450" :y2="130" :gap1="46" :gap2="46" color="#7dd3fc" flow />
<ScArrow :x1="450" :y1="130" :x2="670" :y2="130" :gap="46" color="#a5b4fc" both />
</svg>

<!--
<div dir="rtl">

شروع کار ساده‌ست: users به app request می‌فرستن، app از database می‌خونه و توش می‌نویسه، و هر دو روی یک machine هستن، یعنی یک server.

این طراحی اول کار منطقیه. چیزی برای هماهنگ کردن بین چند machine وجود نداره، فهمیدنش راحته، و debug کردنش هم ساده‌ست. تا وقتی traffic کمه، همین یک server کافیه.

ولی ببینیم وقتی load بالا می‌ره، روی همین server چه اتفاقی می‌افته.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">The same server, under pressure</div>

# When Load Grows

<div class="grid items-center gap-6 mt-2" style="grid-template-columns: 1fr 1fr">
<svg viewBox="0 0 400 300" class="sc-svg">
<g v-click="1">
<rect v-for="i in 12" :key="i" :x="20 + ((i - 1) % 4) * 32" :y="40 + Math.floor((i - 1) / 4) * 26" width="26" height="18" rx="4" fill="#f4c14a" fill-opacity="0.8" />
<text x="84" y="26" text-anchor="middle" style="font-size:16px" font-weight="600" fill="#f4c14a">Requests waiting</text>
</g>
<ScArrow :x1="150" :y1="135" :x2="268" :y2="150" :gap1="0" :gap2="0" color="#f4c14a" flow />
<ScGlyph kind="app" :x="320" :y="150" :scale="1.6" state="hot" label="Single Server" />
</svg>
<div class="grid gap-3">
<div v-click="1" class="sc-row"><span class="dot"></span>Requests waiting</div>
<div v-click="2" class="sc-row"><span class="dot"></span>CPU at 100%<span class="sc-gauge"><i></i></span></div>
<div v-click="3" class="sc-row"><span class="dot"></span>Slow pages</div>
<div v-click="4" class="sc-row"><span class="dot"></span>Timeouts</div>
</div>
</div>

<!--
<div dir="rtl">

وقتی load از capacity یک server بیشتر می‌شه، چند علامت پشت سر هم ظاهر می‌شن. اول requestها توی queue منتظر می‌مونن، چون server نمی‌رسه سریع response بده.

بعد CPU به ۱۰۰ درصد می‌رسه. نتیجه‌ش برای user اینه که pages کند باز می‌شن، و اگه از یه حد بیشتر طول بکشه، requestها timeout می‌شن.

یعنی user مستقیم مشکل رو حس می‌کنه. حالا که مشکل رو دیدیم، باید دقیق بگیم scalability یعنی چی.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">Definition</div>

# What Scalability Means

<div class="sc-lead"><b>Handle more load by adding resources.</b></div>

<div class="flex items-stretch gap-4 mt-3">
<div class="sc-card flex-1">
<div class="text-sm muted uppercase tracking-widest mb-2">Before</div>
<div class="sc-big">1,000<small>requests/s</small></div>
<div class="mt-4 h-3 rounded-full" style="background: rgba(147,166,189,.2)"><div class="h-3 rounded-full" style="width: 20%; background: #a5b4fc"></div></div>
<div class="sc-chip good mt-5">50 ms response</div>
</div>
<div class="flex flex-col items-center justify-center" style="width: 8rem">
<svg viewBox="0 0 120 60" class="sc-svg"><ScArrow :x1="6" :y1="40" :x2="114" :y2="40" color="#f4c14a" :width="4" :head="14" /><text x="60" y="26" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#f4c14a">+ resources</text></svg>
</div>
<div class="sc-card good flex-1">
<div class="text-sm muted uppercase tracking-widest mb-2">After</div>
<div class="sc-big" style="color: #6ee7b7">5,000<small>requests/s</small></div>
<div class="mt-4 h-3 rounded-full" style="background: rgba(147,166,189,.2)"><div class="h-3 rounded-full" style="width: 100%; background: #34d399"></div></div>
<div class="sc-chip good mt-5">50 ms response</div>
</div>
</div>

<!--
<div dir="rtl">

Scalability یعنی بتونیم با اضافه کردن resources، load بیشتری رو تحمل کنیم. مثلاً از 1,000 requests/s به 5,000 requests/s برسیم.

نکته‌ی مهم اینه که فقط تحمل کردن load کافی نیست. response time هم باید در محدوده‌ی موردنیاز بمونه، اینجا همون 50 ms. یعنی resourceهای جدید باید واقعاً capacity مفید اضافه کنن.

حالا برای اینکه بدونیم چقدر resource لازمه، اول باید load رو measure کنیم.

</div>
-->

---
layout: default
class: sc
section: Measure
---

<div class="sc-kicker">Measure first</div>

# Measure the Load

<div class="sc-grid-3 mt-4">
<div v-click class="sc-card">
<svg viewBox="0 0 240 90" class="sc-svg">
<ScArrow :x1="10" :y1="25" :x2="150" :y2="45" :gap2="0" color="#7dd3fc" flow />
<ScArrow :x1="10" :y1="45" :x2="150" :y2="45" color="#7dd3fc" flow />
<ScArrow :x1="10" :y1="65" :x2="150" :y2="45" color="#7dd3fc" flow />
<ScGlyph kind="app" :x="195" :y="45" :scale="0.8" labelPos="none" />
</svg>
<div class="sc-card-title mt-3">Requests per second</div>
<div class="sc-card-sub">How much traffic arrives</div>
</div>
<div v-click class="sc-card">
<svg viewBox="0 0 240 90" class="sc-svg">
<ScGlyph v-for="i in 5" :key="i" kind="user" :x="30 + (i - 1) * 46" :y="45" :scale="0.7" labelPos="none" />
</svg>
<div class="sc-card-title mt-3">Concurrent users</div>
<div class="sc-card-sub">Active at the same time</div>
</div>
<div v-click class="sc-card">
<svg viewBox="0 0 240 90" class="sc-svg">
<ScGlyph kind="db" :x="40" :y="48" :scale="0.7" labelPos="none" />
<ScGlyph kind="db" :x="100" :y="48" :scale="0.85" labelPos="none" />
<ScGlyph kind="db" :x="175" :y="45" :scale="1.1" labelPos="none" />
</svg>
<div class="sc-card-title mt-3">Data volume</div>
<div class="sc-card-sub">How much is stored</div>
</div>
</div>

<div v-click class="mt-6 sc-chip teal" style="font-size: 1.25rem">Registered users ≠ active users</div>

<!--
<div dir="rtl">

Load فقط یک عدد نیست. سه metric اصلی داریم که انواع مختلف رشد رو نشون می‌دن. اولی Requests per second است، که می‌گه چقدر traffic می‌رسه.

دومی Concurrent users است، یعنی کسایی که همین الان active هستن. و سومی Data volume است، یعنی چقدر data store و جابه‌جا می‌شه.

یه نکته: Registered accounts با Active users یکی نیست. ممکنه تعداد accountهای registered خیلی بیشتر از تعداد active users باشه. پس همیشه ببینید دقیقاً چی رو اندازه می‌گیرید.

</div>
-->

---
layout: default
class: sc
section: Measure
---

<div class="sc-kicker">Request cost</div>

# Not All Requests Cost the Same

<div class="sc-grid-3 mt-6">
<div v-click class="sc-card">
<div class="sc-card-title">Profile read</div>
<div class="mt-5 text-3xl font-bold" style="color:#34d399">Low</div>
<div class="sc-meter lv1"><span></span><span></span><span></span></div>
</div>
<div v-click class="sc-card">
<div class="sc-card-title">Feed load</div>
<div class="mt-5 text-3xl font-bold" style="color:#f4c14a">Medium</div>
<div class="sc-meter lv2"><span></span><span></span><span></span></div>
</div>
<div v-click class="sc-card">
<div class="sc-card-title">Video upload</div>
<div class="mt-5 text-3xl font-bold" style="color:#f87171">High</div>
<div class="sc-meter lv3"><span></span><span></span><span></span></div>
</div>
</div>

<div v-click class="sc-chips mt-6">
<span class="sc-chip">CPU</span><span class="sc-chip">Storage</span><span class="sc-chip">Database work</span>
</div>

<!--
<div dir="rtl">

حتی اگه تعداد requestها رو بدونیم، هنوز تصویر کامل نیست، چون همه‌ی requestها cost‌ی یکسانی ندارن.

Profile read کار سبکیه. Feed load سنگین‌تره. و Video upload از همه سنگین‌تره. هر کدوم به شکل متفاوتی از CPU، Storage و database work استفاده می‌کنن.

پس هزار requests/s از نوع profile read، با هزار requests/s از نوع video upload خیلی فرق داره. برای همین فقط شمردن requestها کافی نیست و باید بفهمیم کدوم resource واقعاً داره پر می‌شه.

</div>
-->

---
layout: default
class: sc
section: Measure
---

<div class="sc-kicker">Diagnose before you scale</div>

# Find the Bottleneck

<svg viewBox="0 0 880 190" class="sc-svg mt-3">
<g v-for="(s, i) in [['Measure'], ['Find the', 'bottleneck'], ['Change', 'one thing'], ['Measure', 'again']]" :key="i">
<rect :x="10 + i * 224" y="10" width="190" height="84" rx="16" :fill="i === 1 ? 'rgba(244,193,74,.15)' : 'rgba(21,35,56,.95)'" :stroke="i === 1 ? '#f4c14a' : '#2a3f5c'" stroke-width="2" />
<circle :cx="10 + i * 224 + 26" cy="34" r="13" fill="#f4c14a" />
<text :x="10 + i * 224 + 26" y="40" text-anchor="middle" style="font-size:16px" font-weight="800" fill="#0a141f">{{ i + 1 }}</text>
<text v-for="(t, j) in s" :key="j" :x="10 + i * 224 + 95" :y="(s.length === 1 ? 66 : 56) + j * 24" text-anchor="middle" style="font-size:20px" font-weight="700" fill="#eaf0f8">{{ t }}</text>
</g>
<ScArrow :x1="200" :y1="52" :x2="234" :y2="52" color="#6d829b" />
<ScArrow :x1="424" :y1="52" :x2="458" :y2="52" color="#6d829b" />
<ScArrow :x1="648" :y1="52" :x2="682" :y2="52" color="#6d829b" />
<ScArrow :points="[[802, 96], [802, 150], [105, 150], [105, 98]]" color="#f4c14a" dashed />
<text x="450" y="176" text-anchor="middle" style="font-size:16px" font-weight="600" fill="#f4c14a">Repeat</text>
</svg>

<div class="grid gap-3 mt-4" style="grid-template-columns: repeat(4, 1fr)">
<div v-click class="sc-card"><div class="sc-card-title">CPU</div><div class="sc-card-sub">Compute-bound</div></div>
<div v-click class="sc-card"><div class="sc-card-title">Memory</div><div class="sc-card-sub">Running out of RAM</div></div>
<div v-click class="sc-card"><div class="sc-card-title">Disk</div><div class="sc-card-sub">Slow reads and writes</div></div>
<div v-click class="sc-card"><div class="sc-card-title">Database query</div><div class="sc-card-sub">One slow query</div></div>
</div>

<!--
<div dir="rtl">

برای اینکه جای درست رو تقویت کنیم، یک loop ساده داریم: measure کن، bottleneck رو پیدا کن، فقط یک چیز رو تغییر بده، و دوباره measure کن.

bottleneck می‌تونه CPU باشه، memory، disk، یا حتی یک slow query در database. این تشخیص مهمه، چون راه‌حل‌ها فرق دارن. مثلاً اگه مشکل یک slow query توی database باشه، اضافه کردن app server اون رو درست نمی‌کنه.

و یادتون باشه: وقتی یک bottleneck رو رفع می‌کنید، ممکنه bottleneck بعدی خودش رو نشون بده. برای همین loop تکرار می‌شه. حالا اولین راه‌حل رو ببینیم: قوی‌تر کردن همین machine.

</div>
-->

---
layout: default
class: sc
section: Scale Up
---

<div class="sc-kicker">Vertical scaling</div>

# Vertical Scaling: Scale Up

<div class="sc-lead"><b>Make one machine more powerful.</b></div>

<svg viewBox="0 0 880 300" class="sc-svg">

<rect x="40" y="40" width="300" height="190" rx="18" fill="rgba(21,35,56,.95)" stroke="#a5b4fc" stroke-width="2.5" />
<rect v-for="i in 4" :key="'a' + i" :x="70 + (i - 1) * 56" y="65" width="42" height="42" rx="8" fill="#a5b4fc" fill-opacity="0.85" />
<text x="70" y="140" style="font-size:15px" font-weight="700" fill="#93a6bd">RAM</text>
<rect x="70" y="150" width="240" height="22" rx="6" fill="rgba(147,166,189,.2)" />
<rect x="70" y="150" width="120" height="22" rx="6" fill="#a5b4fc" />
<text x="190" y="262" text-anchor="middle" style="font-size:23px" font-weight="700" fill="#eaf0f8">4 cores / 16 GB RAM</text>

<ScArrow :x1="365" :y1="135" :x2="515" :y2="135" color="#f4c14a" :width="4" :head="14" label="Scale up" :ly="-14" :labelSize="19" />

<rect x="540" y="10" width="320" height="230" rx="18" fill="rgba(165,180,252,.1)" stroke="#a5b4fc" stroke-width="3" />
<rect v-for="i in 8" :key="'b' + i" :x="570 + ((i - 1) % 4) * 56" :y="35 + Math.floor((i - 1) / 4) * 54" width="42" height="42" rx="8" fill="#a5b4fc" fill-opacity="0.85" />
<text x="570" y="162" style="font-size:15px" font-weight="700" fill="#93a6bd">RAM</text>
<rect x="570" y="172" width="260" height="26" rx="6" fill="rgba(147,166,189,.2)" />
<rect x="570" y="172" width="240" height="26" rx="6" fill="#a5b4fc" />
<text x="700" y="272" text-anchor="middle" style="font-size:23px" font-weight="700" fill="#eaf0f8">8 cores / 32 GB RAM</text>
</svg>

<div v-click class="sc-chip gold mt-1">Match the upgrade to the saturated resource</div>

<!--
<div dir="rtl">

اولین راهکار، Vertical scaling یا Scale Up هست: همون یک machine رو قوی‌تر می‌کنیم. مثلاً از 4 cores و 16 GB RAM، به 8 cores و 32 GB RAM می‌رسیم.

این کار وقتی مفیده که resourceای که پر شده رو بزرگ‌تر کرده باشیم. اگه مشکل CPU بود، core بیشتر کمک می‌کنه. اگه memory بود، RAM بیشتر. upgradeای که به bottleneck ربط نداشته باشه، cost رو هدر می‌ده.

این روش ساده به نظر می‌رسه، ولی trade-offهای خودش رو داره.

</div>
-->

---
layout: default
class: sc
section: Scale Up
---

<div class="sc-kicker">Vertical scaling</div>

# Vertical Scaling: Trade-offs

<div class="sc-grid-2 mt-3">
<div v-click class="sc-card good">
<div class="sc-card-title" style="color:#6ee7b7">Pros</div>
<div class="sc-list pros">
<div class="item">Simple</div>
<div class="item">Few code changes</div>
<div class="item">No network between components</div>
</div>
</div>
<div v-click class="sc-card bad">
<div class="sc-card-title" style="color:#fca5a5">Cons</div>
<div class="sc-list cons">
<div class="item">Hardware ceiling</div>
<div class="item">Rising cost</div>
<div class="item">Possible downtime</div>
<div class="item">Single point of failure</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

مزیت اصلی Vertical scaling سادگیه. معمولاً تغییر زیادی توی code لازم نیست، و چون همه‌چیز روی یک machine است، communication بین components از طریق network نیست.

اما limit داره. بزرگ‌ترین machine موجود یک hardware ceiling مشخص داره و cost هم با بزرگ‌تر شدن بالا می‌ره. ممکنه برای upgrade مجبور بشیم service رو موقتاً قطع کنیم.

و مهم‌تر از همه، redundancy اضافه نمی‌کنه. اگه همین یک machine از کار بیفته، کل system از کار می‌افته. این همون single point of failure هست.

</div>
-->

---
layout: default
class: sc
section: Scale Up
---

<div class="sc-kicker">Still vertical scaling</div>

# Separate the Database

<svg viewBox="0 0 880 300" class="sc-svg mt-2">

<rect x="0" y="40" width="250" height="190" rx="18" fill="rgba(147,166,189,.06)" stroke="#6d829b" stroke-width="2.5" stroke-dasharray="9 7" />
<text x="125" y="30" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#93a6bd">One machine</text>
<ScGlyph kind="app" :x="62" :y="120" :scale="0.85" labelPos="none" />
<ScGlyph kind="db" :x="188" :y="120" :scale="0.85" labelPos="none" />
<ScArrow :x1="62" :y1="120" :x2="188" :y2="120" :gap="30" color="#f87171" both />
<text x="125" y="188" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#f87171">Competing for</text>
<text x="125" y="210" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#f87171">the same resources</text>
<ScArrow :x1="262" :y1="135" :x2="318" :y2="135" color="#f4c14a" :width="4" :head="13" />

<g v-click="1">
<rect x="330" y="40" width="250" height="200" rx="18" fill="rgba(165,180,252,.08)" stroke="#a5b4fc" stroke-width="2.5" />
<text x="455" y="75" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#eaf0f8">App server: CPU</text>
<ScGlyph kind="app" :x="455" :y="135" :scale="1.1" labelPos="none" />
<text x="355" y="213" style="font-size:14px" font-weight="700" fill="#93a6bd">CPU</text>
<rect x="395" y="201" width="165" height="14" rx="5" fill="rgba(147,166,189,.2)" />
<rect x="395" y="201" width="140" height="14" rx="5" fill="#a5b4fc" />
</g>
<g v-click="1">
<ScArrow :x1="580" :y1="135" :x2="620" :y2="135" color="#6d829b" :gap="0" both :head="9" />
<rect x="620" y="40" width="260" height="200" rx="18" fill="rgba(244,193,74,.08)" stroke="#f4c14a" stroke-width="2.5" />
<text x="750" y="75" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#eaf0f8">Database server: Memory + Disk</text>
<ScGlyph kind="db" :x="750" :y="130" :scale="1" labelPos="none" />
<text x="640" y="197" style="font-size:14px" font-weight="700" fill="#93a6bd">Memory</text>
<rect x="715" y="185" width="145" height="14" rx="5" fill="rgba(147,166,189,.2)" />
<rect x="715" y="185" width="125" height="14" rx="5" fill="#f4c14a" />
<text x="640" y="223" style="font-size:14px" font-weight="700" fill="#93a6bd">Disk</text>
<rect x="715" y="211" width="145" height="14" rx="5" fill="rgba(147,166,189,.2)" />
<rect x="715" y="211" width="130" height="14" rx="5" fill="#f4c14a" />
</g>
</svg>

<div v-click="2" class="sc-chip gold mt-3">Each machine sized for its own workload</div>

<!--
<div dir="rtl">

وقتی app و database روی یک machine هستن، سر resourceها با هم رقابت می‌کنن. یکی CPU می‌خواد، اون یکی memory و disk.

اگه database رو به یک server جدا ببریم، هر machine رو می‌تونیم دقیقاً برای کار خودش بزرگ کنیم. app server بیشتر به CPU نیاز داره، و database server به memory و disk.

یک نکته: این هنوز Vertical scaling است. تعداد app serverها همون یکی مونده و فقط کارها بین دو machine تقسیم شده. برای اینکه از limit یک machine رد بشیم، باید به سراغ Horizontal scaling بریم.

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">Horizontal scaling</div>

# Horizontal Scaling: Scale Out

<div class="sc-lead"><b>Add servers behind a load balancer.</b></div>

<svg viewBox="0 0 880 330" class="sc-svg">
<ScGlyph kind="user" :x="60" :y="150" :scale="0.95" label="Users" />
<ScGlyph kind="lb" :x="250" :y="150" :scale="0.95" label="Load Balancer" />
<ScGlyph kind="app" :x="500" :y="45" :scale="0.85" label="App Server 1" />
<ScGlyph kind="app" :x="500" :y="150" :scale="0.85" label="App Server 2" />
<ScGlyph kind="app" :x="500" :y="255" :scale="0.85" label="App Server 3" />
<ScGlyph kind="db" :x="790" :y="150" :scale="0.95" label="Database" />
<ScArrow :x1="60" :y1="150" :x2="250" :y2="150" :gap="40" color="#7dd3fc" flow />
<ScArrow :x1="250" :y1="150" :x2="500" :y2="45" :gap="40" color="#5eead4" flow />
<ScArrow :x1="250" :y1="150" :x2="500" :y2="150" :gap="40" color="#5eead4" flow />
<ScArrow :x1="250" :y1="150" :x2="500" :y2="255" :gap="40" color="#5eead4" flow />
<ScArrow :x1="500" :y1="45" :x2="790" :y2="150" :gap="40" color="#a5b4fc" />
<ScArrow :x1="500" :y1="150" :x2="790" :y2="150" :gap="40" color="#a5b4fc" />
<ScArrow :x1="500" :y1="255" :x2="790" :y2="150" :gap="40" color="#a5b4fc" />
</svg>

<!--
<div dir="rtl">

حالا به جای قوی‌تر کردن یک server، چند server اضافه می‌کنیم و یک load balancer جلوشون می‌ذاریم.

users به load balancer request می‌دن، و اون traffic رو بین app serverها پخش می‌کنه. هر وقت capacity بیشتری لازم داشتیم، یک server دیگه به مجموعه اضافه می‌کنیم.

شنیدن ماجرا ساده‌ست، ولی یک مشکل پنهان داره که سر راه ما قرار می‌گیره: اگه request بعدی یک user به server دیگه‌ای برسه، چه اتفاقی می‌افته؟

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">A hidden catch</div>

# The Session Problem

<div class="sc-chips mt-2">
<span v-click="1" class="sc-chip sc-step"><span class="n">1</span>Login on Server 1</span>
<span class="muted">→</span>
<span v-click="2" class="sc-chip sc-step"><span class="n">2</span>Next request reaches Server 2</span>
<span class="muted">→</span>
<span v-click="3" class="sc-chip sc-step bad"><span class="n" style="background:#f87171">3</span>Session missing</span>
</div>

<svg viewBox="0 0 880 280" class="sc-svg mt-2">
<ScGlyph kind="user" :x="60" :y="130" :scale="0.95" label="User" />
<ScGlyph kind="lb" :x="270" :y="130" :scale="0.95" label="Load Balancer" />
<ScGlyph kind="app" :x="540" :y="50" :scale="0.85" label="Server 1" />
<ScGlyph kind="app" :x="540" :y="205" :scale="0.85" label="Server 2" />
<ScArrow :x1="60" :y1="130" :x2="270" :y2="130" :gap="40" color="#7dd3fc" />
<g v-click="1">
<ScArrow :x1="270" :y1="130" :x2="540" :y2="50" :gap="40" color="#34d399" :width="3.5" />
<rect x="620" y="22" width="240" height="56" rx="14" fill="rgba(52,211,153,.14)" stroke="#34d399" stroke-width="2" />
<text x="740" y="46" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#a7f3d0">Session saved</text>
<text x="740" y="67" text-anchor="middle" style="font-size:15px" fill="#93a6bd">stored on Server 1 only</text>
</g>
<g v-click="2">
<ScArrow :x1="270" :y1="130" :x2="540" :y2="205" :gap="40" color="#f4c14a" :width="3.5" />
</g>
<g v-click="3">
<rect x="620" y="177" width="240" height="56" rx="14" fill="rgba(248,113,113,.14)" stroke="#f87171" stroke-width="2" />
<text x="740" y="201" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#fecaca">Please log in</text>
<text x="740" y="222" text-anchor="middle" style="font-size:15px" fill="#93a6bd">No session found here</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید user login می‌کنه و requestش به server شماره‌ی یک می‌رسه. اطلاعات session، مثلاً اینکه این user login کرده، توی memory همون server store می‌شه.

request بعدی همین user ممکنه توسط load balancer به server شماره‌ی دو برسه. اون server هیچ اطلاعاتی از این session نداره، پس user ناگهان از account خودش خارج شده به نظر می‌رسه.

ریشه‌ی مشکل اینه که state روی هر server به‌صورت local نگه داشته شده. این با ایده‌ی «هر serverای که healthy می‌تونه request رو جواب بده» نمی‌خونه. راه‌حلش رو در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">Make servers interchangeable</div>

# Stateless App Servers

<svg viewBox="0 0 880 345" class="sc-svg">
<ScGlyph kind="user" :x="45" :y="165" :scale="0.8" label="Users" :labelSize="16" />
<ScGlyph kind="lb" :x="165" :y="165" :scale="0.8" label="Load Balancer" :labelSize="16" />
<ScGlyph kind="app" :x="395" :y="50" :scale="0.8" label="App Server" sub="stateless" :labelSize="16" />
<ScGlyph kind="app" :x="395" :y="165" :scale="0.8" label="App Server" sub="stateless" :labelSize="16" />
<ScGlyph kind="app" :x="395" :y="280" :scale="0.8" label="App Server" sub="stateless" :labelSize="16" />
<ScArrow :x1="45" :y1="165" :x2="165" :y2="165" :gap="34" color="#7dd3fc" />
<ScArrow :x1="165" :y1="165" :x2="395" :y2="50" :gap1="34" :gap2="34" color="#5eead4" />
<ScArrow :x1="165" :y1="165" :x2="395" :y2="165" :gap1="34" :gap2="34" color="#5eead4" />
<ScArrow :x1="165" :y1="165" :x2="395" :y2="280" :gap1="34" :gap2="34" color="#5eead4" />
<path d="M431 50 H510 M431 165 H510 M431 280 H510 M510 50 V280" stroke="#6d829b" stroke-width="2.5" fill="none" stroke-linecap="round" />
<ScArrow :points="[[510, 50], [585, 50]]" color="#6d829b" />
<ScArrow :points="[[510, 165], [585, 165]]" color="#6d829b" />
<ScArrow :points="[[510, 280], [585, 280]]" color="#6d829b" />
<ScGlyph kind="cache" :x="615" :y="50" :scale="0.8" labelPos="none" />
<ScGlyph kind="storage" :x="615" :y="165" :scale="0.8" labelPos="none" />
<ScGlyph kind="db" :x="615" :y="280" :scale="0.8" labelPos="none" />
<text x="655" y="57" style="font-size:18px" font-weight="700" fill="#fda4af">Shared sessions: Redis</text>
<text x="655" y="172" style="font-size:18px" font-weight="700" fill="#fdba74">Shared files: S3</text>
<text x="655" y="287" style="font-size:18px" font-weight="700" fill="#fde68a">Database</text>
</svg>

<div class="sc-chip teal">Any healthy server can handle any request</div>

<!--
<div dir="rtl">

راه‌حل اینه که app serverها رو stateless کنیم. یعنی sessionها رو توی یک shared store مثل Redis نگه می‌داریم، و files، مثل photos و videos uploaded، رو توی یک shared storage مثل S3.

نتیجه اینه که هر server healthy می‌تونه هر request رو جواب بده، چون هیچ اطلاعات منحصربه‌فردی روی خودش نداره.

یک نکته‌ی مهم: stateless بودن app serverها به این معنی نیست که کل system هیچ state ای نداره. state هنوز هست، فقط از app serverها بیرون رفته و توی components shared نگه داشته می‌شه.

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">Summary</div>

# Vertical vs. Horizontal Scaling

<table class="sc-table mt-2">
<thead>
<tr><th></th><th class="up">Vertical · Scale up</th><th class="out">Horizontal · Scale out</th></tr>
</thead>
<tbody>
<tr><td>How it works</td><td>Make one machine bigger</td><td>Add more machines</td></tr>
<tr><td>Code changes</td><td>Few</td><td>Often needed (state)</td></tr>
<tr><td>Limit</td><td>Hardware ceiling</td><td>More room to grow</td></tr>
<tr><td>Failure behavior</td><td>Single point of failure</td><td>Other servers keep serving</td></tr>
<tr><td>Cost</td><td>Rising per upgrade</td><td>More machines to pay for</td></tr>
<tr><td>Operational complexity</td><td>Lower</td><td>Higher: more machines + shared parts</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

بیایید دو روش رو کنار هم بذاریم. Vertical scaling یعنی یک machine رو بزرگ‌تر کنیم، و Horizontal scaling یعنی machineهای بیشتری اضافه کنیم.

Vertical ساده‌تره و معمولاً code کمتری عوض می‌شه، اما به hardware ceiling می‌خوره و یک single point of failure داره. Horizontal جای بیشتری برای رشد می‌ده و failure behavior بهتری داره، چون اگه یک server از کار بیفته، بقیه به کارشون ادامه می‌دن.

در عوض، باید machineهای بیشتری رو مدیریت کنیم و shared partsهایی مثل sessionها و storage رو هم نگه داریم. هیچ‌کدوم همیشه بهتر نیست؛ انتخاب به نیاز بستگی داره. حالا بریم سراغ کم کردن کار تکراری با cache.

</div>
-->

---
layout: default
class: sc
section: Data & Work
---

<div class="sc-kicker">Caching</div>

# Caching: Avoid Repeated Work

<div class="grid items-center gap-6 mt-1" style="grid-template-columns: 0.8fr 1.2fr">
<div class="grid gap-3">
<div class="sc-lead" style="margin:0"><b>Cache-aside</b></div>
<div v-click="1" class="sc-chip sc-step" style="font-size:1.25rem"><span class="n">1</span>Check cache</div>
<div v-click="2" class="sc-chip sc-step" style="font-size:1.25rem"><span class="n">2</span>On miss, read database</div>
<div v-click="3" class="sc-chip sc-step" style="font-size:1.25rem"><span class="n">3</span>Store result</div>
</div>
<svg viewBox="0 0 520 310" class="sc-svg">
<ScGlyph kind="app" :x="60" :y="150" :scale="1" label="App Server" />
<ScGlyph kind="cache" :x="440" :y="55" :scale="1" label="Cache" />
<ScGlyph kind="db" :x="440" :y="250" :scale="1" label="Database" />
<g v-click="1">
<ScArrow :points="[[100, 138], [405, 62]]" color="#fb7185" :width="3" />
<circle cx="230" cy="106" r="14" fill="#f4c14a" /><text x="230" y="112" text-anchor="middle" style="font-size:16px" font-weight="800" fill="#0a141f">1</text>
</g>
<g v-click="2">
<ScArrow :x1="60" :y1="168" :x2="440" :y2="250" :gap1="42" :gap2="42" color="#f4c14a" :width="3" />
<circle cx="250" cy="215" r="14" fill="#f4c14a" /><text x="250" y="221" text-anchor="middle" style="font-size:16px" font-weight="800" fill="#0a141f">2</text>
</g>
<g v-click="3">
<ScArrow :points="[[104, 156], [410, 80]]" color="#34d399" :width="3" dashed />
<circle cx="310" cy="105" r="14" fill="#f4c14a" /><text x="310" y="111" text-anchor="middle" style="font-size:16px" font-weight="800" fill="#0a141f">3</text>
</g>
</svg>
</div>

<div v-click="4" class="sc-chip gold mt-2">Cached data needs an expiration or update strategy</div>

<!--
<div dir="rtl">

حالا بیایید ببینیم چطور می‌شه کار تکراری رو کم کرد. بسیاری از requestها یک data‌ی یکسان رو بارها می‌خونن، و هر بار رفتن سراغ database cost داره. اینجا cache به کمکمون میاد.

الگوی cache-aside این‌طوریه: اول app server، cache رو چک می‌کنه. اگه data اونجا نبود، که بهش cache miss می‌گیم، از database می‌خونه. بعد نتیجه رو توی cache store می‌کنه تا دفعه‌ی بعد سریع‌تر جواب بده.

ولی یادتون باشه که data‌ی cache‌شده می‌تونه stale بشه. پس باید یک expiration یا update strategy داشته باشیم تا نتیجه‌ی stale به user نرسه.

</div>
-->

---
layout: default
class: sc
section: Data & Work
---

<div class="sc-kicker">Caching at scale</div>

# Scaling the Cache

<div class="sc-lead"><b>Spread keys across cache nodes.</b></div>

<svg viewBox="0 0 880 320" class="sc-svg">
<ScGlyph kind="app" :x="70" :y="160" :scale="0.95" label="App Server" />
<rect x="190" y="136" width="130" height="48" rx="24" fill="rgba(244,193,74,.15)" stroke="#f4c14a" stroke-width="2.5" />
<text x="255" y="167" text-anchor="middle" style="font-size:19px" font-weight="700" class="sc-mono" fill="#fde68a">user:42</text>
<ScArrow :x1="98" :y1="160" :x2="190" :y2="160" color="#6d829b" :gap1="4" />
<ScArrow :x1="320" :y1="160" :x2="600" :y2="60" color="#6d829b" dashed :gap1="6" :gap2="42" />
<ScArrow :x1="320" :y1="160" :x2="600" :y2="260" color="#6d829b" dashed :gap1="6" :gap2="42" />
<ScArrow :x1="320" :y1="160" :x2="600" :y2="160" color="#f4c14a" :width="4" :gap1="6" :gap2="42" flow />
<g v-for="(n, i) in [60, 160, 260]" :key="n">
<ScGlyph kind="cache" :x="620" :y="n" :scale="0.85" :state="i === 1 ? 'normal' : 'dim'" labelPos="none" />
<text x="665" :y="n - 8" font-weight="700" fill="#eaf0f8" :style="{ fontSize: '18px', opacity: i === 1 ? 1 : 0.5 }">Cache Node {{ i + 1 }}</text>
</g>
<g style="opacity:.55">
<rect x="665" y="64" width="90" height="26" rx="13" fill="rgba(147,166,189,.15)" stroke="#2a3f5c" /><text x="710" y="82" text-anchor="middle" style="font-size:14px" class="sc-mono" fill="#93a6bd">feed:3</text>
<rect x="665" y="264" width="90" height="26" rx="13" fill="rgba(147,166,189,.15)" stroke="#2a3f5c" /><text x="710" y="282" text-anchor="middle" style="font-size:14px" class="sc-mono" fill="#93a6bd">user:7</text>
</g>
<rect x="665" y="164" width="96" height="26" rx="13" fill="rgba(244,193,74,.2)" stroke="#f4c14a" /><text x="713" y="182" text-anchor="middle" style="font-size:14px" class="sc-mono" fill="#fde68a">user:42</text>
</svg>

<div class="sc-chips"><span class="sc-chip">More total cache capacity</span><span class="sc-chip">Nodes work in parallel</span></div>

<!--
<div dir="rtl">

وقتی یک cache دیگه کافی نیست، می‌تونیم چند cache node داشته باشیم و keyها رو بینشون پخش کنیم. هر key مثلاً user:42 به یکی از nodeها تعلق می‌گیره.

نتیجه‌ش اینه که total cache capacity بیشتر می‌شه، چون هر node بخشی از data رو نگه می‌داره. علاوه بر اون، nodeهای مختلف می‌تونن requestها رو به‌صورت parallel جواب بدن.

حالا که cache رو پوشش دادیم، به خود database برگردیم، چون readهای زیاد هنوز می‌تونن فشار بیارن.

</div>
-->

---
layout: default
class: sc
section: Data & Work
---

<div class="sc-kicker">Database scaling</div>

# Read Replicas

<svg viewBox="0 0 880 330" class="sc-svg">
<ScGlyph kind="app" :x="80" :y="160" :scale="0.95" label="App Server" />
<ScGlyph kind="db" :x="470" :y="50" :scale="0.85" label="Primary" labelPos="none" />
<ScGlyph kind="db" :x="470" :y="160" :scale="0.85" labelPos="none" :dashed="true" />
<ScGlyph kind="db" :x="470" :y="270" :scale="0.85" labelPos="none" :dashed="true" />
<text x="515" y="45" style="font-size:19px" font-weight="700" fill="#fde68a">Primary</text>
<text x="515" y="155" style="font-size:19px" font-weight="700" fill="#eaf0f8">Replica 1</text>
<text x="515" y="265" style="font-size:19px" font-weight="700" fill="#eaf0f8">Replica 2</text>
<ScArrow :x1="80" :y1="160" :x2="470" :y2="50" :gap1="44" :gap2="42" color="#f87171" :width="3.5" />
<text x="250" y="86" style="font-size:18px" font-weight="700" fill="#fca5a5" transform="rotate(-16 250 86)" text-anchor="middle">Writes → Primary</text>
<ScArrow :x1="80" :y1="160" :x2="470" :y2="160" :gap1="44" :gap2="42" color="#5eead4" :width="3.5" />
<ScArrow :x1="80" :y1="160" :x2="470" :y2="270" :gap1="44" :gap2="42" color="#5eead4" :width="3.5" />
<text x="290" y="146" style="font-size:18px" font-weight="700" fill="#5eead4" text-anchor="middle">Reads → Replicas</text>

<path d="M492 50 H700 V270 H492 M700 160 H492" stroke="#f4c14a" stroke-width="2.5" stroke-dasharray="7 6" fill="none" class="sc-flow" />
<polygon points="492,160 506,153 506,167" fill="#f4c14a" /><polygon points="492,270 506,263 506,277" fill="#f4c14a" />
<text x="722" y="160" style="font-size:19px" font-weight="700" fill="#f4c14a">Replication</text>
<text x="722" y="184" style="font-size:15px" fill="#93a6bd">Replicas may lag</text>
</svg>

<!--
<div dir="rtl">

یکی از ساده‌ترین راه‌ها برای scale کردن database وقتی readها زیاد هستن، read replica هست. یک database اصلی داریم که primary نام داره و همه‌ی writeها به اون می‌رن. تغییرات از طریق replication به copies دیگه کپی می‌شه، و readها رو می‌تونیم به اون replicaها بفرستیم.

نتیجه اینه که read capacity بیشتر می‌شه، اما write capacity خود primary تغییری نمی‌کنه. همه‌ی writeها هنوز از یک جا عبور می‌کنن.

یک نکته‌ی مهم هم داریم: replication lag. ممکنه replicaها کمی از primary عقب باشن. پس اگه جایی لازمه آخرین write user حتماً دیده بشه، باید اون read رو از primary انجام بدیم.

</div>
-->

---
layout: default
class: sc
section: Data & Work
---

<div class="sc-kicker">Database scaling</div>

# Sharding

<div class="sc-lead"><b>Partition data by shard key.</b></div>

<svg viewBox="0 0 880 320" class="sc-svg">
<ScGlyph kind="app" :x="70" :y="95" :scale="0.85" label="App Server" :labelSize="16" />
<ScGlyph kind="app" :x="70" :y="235" :scale="0.85" label="App Server" :labelSize="16" />
<rect x="250" y="125" width="170" height="70" rx="16" fill="rgba(244,193,74,.12)" stroke="#f4c14a" stroke-width="2.5" />
<text x="335" y="153" text-anchor="middle" style="font-size:16px" font-weight="600" fill="#93a6bd">Route by</text>
<text x="335" y="179" text-anchor="middle" style="font-size:22px" font-weight="700" class="sc-mono" fill="#fde68a">user_id</text>
<ScArrow :x1="70" :y1="95" :x2="250" :y2="150" :gap1="40" :gap2="4" color="#6d829b" />
<ScArrow :x1="70" :y1="235" :x2="250" :y2="170" :gap1="40" :gap2="4" color="#6d829b" />
<ScArrow :x1="420" :y1="160" :x2="640" :y2="50" :gap1="2" :gap2="40" color="#f4c14a" />
<ScArrow :x1="420" :y1="160" :x2="640" :y2="160" :gap1="2" :gap2="40" color="#f4c14a" />
<ScArrow :x1="420" :y1="160" :x2="640" :y2="270" :gap1="2" :gap2="40" color="#f4c14a" />
<g v-for="(n, i) in [50, 160, 270]" :key="n">
<ScGlyph kind="db" :x="670" :y="n" :scale="0.85" labelPos="none" />
<text x="712" :y="n - 6" style="font-size:19px" font-weight="700" fill="#eaf0f8">Shard {{ i + 1 }}</text>
<rect x="712" :y="n + 4" width="136" height="26" rx="13" fill="rgba(244,193,74,.15)" stroke="#f4c14a" stroke-opacity=".6" />
<text x="780" :y="n + 22" text-anchor="middle" style="font-size:14px" class="sc-mono" fill="#fde68a">{{ ['user_id: 12', 'user_id: 47', 'user_id: 81'][i] }}</text>
</g>
</svg>

<div class="sc-chips"><span class="sc-chip">Data + write load spread</span><span class="sc-chip bad">Cross-shard queries are harder</span></div>

<!--
<div dir="rtl">

وقتی writeها یا data volume از capacity یک database بیشتر می‌شن، read replicaها کافی نیستن. اینجا Sharding وارد می‌شه: data رو با یک key، که بهش shard key می‌گیم، بین چند database تقسیم می‌کنیم.

مثلاً بر اساس user_id تصمیم می‌گیریم record هر user توی کدوم shard store بشه. app serverها هم باید request رو به shard درست بفرستن. نتیجه اینه که هم data stored و هم write load بین چند database پخش می‌شه.

اما cost هم داره. queryهایی که چند shard رو درگیر می‌کنن پیچیده‌تر می‌شن، چون باید از چند جا data جمع کنیم. پس sharding رو با فکر انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Data & Work
---

<div class="sc-kicker">Background work</div>

# Queues and Background Work

<div class="sc-chips mt-2">
<span v-click="1" class="sc-chip sc-step"><span class="n">1</span>Save post</span>
<span class="muted">→</span>
<span v-click="2" class="sc-chip sc-step"><span class="n">2</span>Enqueue job</span>
<span class="muted">→</span>
<span v-click="3" class="sc-chip sc-step"><span class="n">3</span>Respond</span>
</div>

<svg viewBox="0 0 880 330" class="sc-svg mt-1">
<ScGlyph kind="user" :x="55" :y="150" :scale="0.8" label="User" :labelSize="16" />
<ScGlyph kind="app" :x="270" :y="150" :scale="0.8" label="App Server" :labelSize="16" />
<ScGlyph kind="db" :x="500" :y="50" :scale="0.8" label="Database" :labelSize="16" />
<ScGlyph kind="queue" :x="500" :y="250" :scale="0.8" label="Queue" :labelSize="16" />
<ScGlyph kind="worker" :x="740" :y="195" :scale="0.8" labelPos="none" />
<text x="785" y="202" style="font-size:16px" font-weight="700" fill="#eaf0f8">Worker 1</text>
<ScGlyph kind="worker" :x="740" :y="285" :scale="0.8" labelPos="none" />
<text x="785" y="292" style="font-size:16px" font-weight="700" fill="#eaf0f8">Worker 2</text>
<ScArrow :x1="55" :y1="140" :x2="270" :y2="140" :gap="34" color="#7dd3fc" />
<g v-click="1"><ScArrow :x1="270" :y1="150" :x2="500" :y2="50" :gap="34" color="#f4c14a" :width="3.5" /></g>
<g v-click="2"><ScArrow :x1="270" :y1="150" :x2="500" :y2="250" :gap="34" color="#d8b4fe" :width="3.5" /></g>
<g v-click="3"><ScArrow :x1="270" :y1="172" :x2="55" :y2="172" :gap="34" color="#34d399" :width="3.5" label="Respond" :ly="22" /></g>
<ScArrow :x1="500" :y1="250" :x2="740" :y2="195" :gap="34" color="#d8b4fe" dashed />
<ScArrow :x1="500" :y1="250" :x2="740" :y2="285" :gap="34" color="#d8b4fe" dashed />
<g v-click="4">
<rect x="620" y="105" width="240" height="44" rx="22" fill="rgba(52,211,153,.14)" stroke="#34d399" stroke-width="2" />
<text x="740" y="133" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#a7f3d0">Workers send notifications</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید user یک post منتشر می‌کنه. ما باید post رو store کنیم، و بعد برای followerها notification بفرستیم. لازم نیست user منتظر بمونه تا همه‌ی notificationها ارسال بشن.

پس app server، post رو توی database store می‌کنه، یک job توی queue می‌ذاره، و فوراً به user جواب می‌ده. بعد، workerها اون jobها رو از queue برمی‌دارن و notificationها رو می‌فرستن.

دقت کنید که queue کار رو از بین نمی‌بره. فقط کاری رو که فوری نیست از مسیر request user بیرون می‌بره. هنوز باید workerها capacity کافی برای انجام اون کارها داشته باشن.

</div>
-->

---
layout: default
class: sc
section: Verify & Iterate
---

<div class="sc-kicker">Validate with measurements</div>

# Verify the Change

<table class="sc-table mt-2" style="font-size: 1.3rem">
<thead>
<tr><th>Metric</th><th>Before</th><th>After</th></tr>
</thead>
<tbody>
<tr><td>Requests/s</td><td class="muted">1,000 requests/s</td><td style="color:#6ee7b7; font-weight:700">5,000 requests/s</td></tr>
<tr><td>Median latency</td><td class="muted">50 ms median</td><td style="color:#6ee7b7; font-weight:700">45 ms median</td></tr>
<tr><td>p99 latency</td><td class="muted">500 ms p99</td><td style="color:#6ee7b7; font-weight:700">120 ms p99</td></tr>
<tr><td>Failed requests</td><td class="muted">2% failures</td><td style="color:#6ee7b7; font-weight:700">0.1% failures</td></tr>
<tr><td>Cost</td><td colspan="2" class="gold">Weigh it against the gains</td></tr>
</tbody>
</table>

<div class="sc-chips mt-4"><span class="sc-chip teal">Representative workload</span><span class="sc-chip teal">Correctness still verified</span><span class="sc-chip">Example values</span></div>

<!--
<div dir="rtl">

نکته‌ی آخر: هر تغییری رو باید با measurement بسنجیم. این مثال از منبع آموزشی آمده: قبل از تغییر، 1,000 requests/s با median latency برابر 50 ms، p99 latency برابر 500 ms و 2% failed requests. بعد از تغییر، 5,000 requests/s، median 45 ms، p99 120 ms و 0.1% failed requests.

دقت کنید که فقط throughput مهم نیست. tail latency یعنی p99 نشون می‌ده کندترین requestها چه حالی دارن. failed requests، cost، و correctness هم مهم هستن.

این اعداد فقط یک مثال از منبع آموزشی هستن و نتیجه‌ی همگانی نیستن. همیشه باید با یک representative workload از system واقعی خودتون test کنید و نتیجه رو measure کنید.

</div>
-->

---
layout: default
class: sc
section: Verify & Iterate
---

<div class="sc-kicker">The big picture</div>

# Scaling Is Iterative

<div class="sc-lead"><b>There is no fixed user count for each scaling step.</b></div>

<svg viewBox="0 0 880 300" class="sc-svg">
<g v-click="1"><rect x="350" y="10" width="180" height="56" rx="16" fill="rgba(248,113,113,.14)" stroke="#f87171" stroke-width="2.5" /><text x="440" y="46" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fecaca">Bottleneck</text></g>
<g v-click="2"><rect x="610" y="122" width="210" height="56" rx="16" fill="rgba(244,193,74,.14)" stroke="#f4c14a" stroke-width="2.5" /><text x="715" y="158" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fde68a">Targeted change</text>
<path d="M535 38 C650 38, 715 70, 715 118" fill="none" stroke="#6d829b" stroke-width="3" stroke-linecap="round" /><polygon points="715,120 707,104 723,104" fill="#6d829b" /></g>
<g v-click="3"><rect x="350" y="234" width="180" height="56" rx="16" fill="rgba(94,234,212,.12)" stroke="#5eead4" stroke-width="2.5" /><text x="440" y="270" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#99f6e4">Measure</text>
<path d="M715 182 C715 230, 650 262, 535 262" fill="none" stroke="#6d829b" stroke-width="3" stroke-linecap="round" /><polygon points="531,262 547,254 547,270" fill="#6d829b" /></g>
<g v-click="4"><rect x="60" y="122" width="210" height="56" rx="16" fill="rgba(248,113,113,.14)" stroke="#f87171" stroke-width="2.5" stroke-dasharray="8 6" /><text x="165" y="158" text-anchor="middle" style="font-size:21px" font-weight="700" fill="#fecaca">Next bottleneck</text>
<path d="M345 262 C230 262, 165 230, 165 182" fill="none" stroke="#6d829b" stroke-width="3" stroke-linecap="round" /><polygon points="165,178 157,194 173,194" fill="#6d829b" />
<path d="M165 118 C165 70, 230 38, 345 38" fill="none" stroke="#6d829b" stroke-width="3" stroke-linecap="round" stroke-dasharray="3 8" /><polygon points="349,38 333,30 333,46" fill="#6d829b" /></g>
</svg>

<!--
<div dir="rtl">

یک اشتباه رایج اینه که فکر کنیم برای هر تعداد user یک architecture ثابت وجود داره، مثلاً «با ده هزار user باید cache بذاری». این‌طوری نیست و هیچ تعداد user ثابتی برای هر مرحله‌ی scaling وجود نداره.

architecture مناسب به workload و requirementها بستگی داره. مسیر واقعی اینه: یک bottleneck پیدا می‌کنیم، یک تغییر هدفمند می‌دیم، نتیجه رو measure می‌کنیم، و بعد bottleneck بعدی رو پیدا می‌کنیم.

حالا بیایید ببینیم app ما در طول این مسیر به چه چیزی تبدیل شد.

</div>
-->

---
layout: default
class: sc
section: Verify & Iterate
---

<div class="sc-kicker">The Evolution of Our App</div>

# One bottleneck at a time

<svg viewBox="0 0 880 345" class="sc-svg" style="margin-top: 0.2rem">

<ScGlyph kind="user" :x="45" :y="150" :scale="0.75" label="Users" :labelSize="16" />
<ScGlyph kind="lb" :x="165" :y="150" :scale="0.75" label="Load Balancer" :labelSize="15" />
<ScGlyph kind="app" :x="310" :y="70" :scale="0.62" labelPos="none" />
<ScGlyph kind="app" :x="310" :y="150" :scale="0.62" labelPos="none" />
<ScGlyph kind="app" :x="310" :y="230" :scale="0.62" labelPos="none" />
<text x="310" y="283" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#eaf0f8">Stateless</text>
<text x="310" y="303" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#eaf0f8">App Servers</text>
<ScArrow :x1="45" :y1="150" :x2="165" :y2="150" :gap="32" color="#7dd3fc" />
<ScArrow :x1="165" :y1="150" :x2="310" :y2="70" :gap="30" color="#5eead4" />
<ScArrow :x1="165" :y1="150" :x2="310" :y2="150" :gap="30" color="#5eead4" />
<ScArrow :x1="165" :y1="150" :x2="310" :y2="230" :gap="30" color="#5eead4" />
<path d="M338 70 H420 M338 150 H420 M338 230 H420 M420 70 V230" stroke="#6d829b" stroke-width="2.5" fill="none" stroke-linecap="round" />

<g v-click="1">
<ScArrow :points="[[420, 120], [452, 120]]" color="#6d829b" />
<ScArrow :points="[[420, 175], [452, 175]]" color="#6d829b" />
<ScGlyph kind="cache" :x="472" :y="120" :scale="0.62" labelPos="none" />
<ScGlyph kind="storage" :x="472" :y="175" :scale="0.62" labelPos="none" />
<text x="500" y="126" style="font-size:16px" font-weight="700" fill="#fda4af">Redis Sessions</text>
<text x="500" y="181" style="font-size:16px" font-weight="700" fill="#fdba74">Object Storage</text>
</g>

<g v-click="2">
<ScArrow :points="[[420, 70], [452, 70]]" color="#6d829b" />
<ScGlyph kind="cache" :x="472" :y="70" :scale="0.62" labelPos="none" />
<text x="500" y="76" style="font-size:16px" font-weight="700" fill="#fda4af">Cache Nodes</text>
</g>

<g v-click="3">
<ScArrow :points="[[420, 70], [420, 14], [730, 14], [730, 48]]" color="#6d829b" />
<ScGlyph kind="db" :x="730" :y="70" :scale="0.58" labelPos="none" />
<ScGlyph kind="db" :x="730" :y="130" :scale="0.58" labelPos="none" />
<ScGlyph kind="db" :x="730" :y="190" :scale="0.58" labelPos="none" />
<ScGlyph kind="db" :x="800" :y="70" :scale="0.45" labelPos="none" :dashed="true" />
<ScGlyph kind="db" :x="800" :y="130" :scale="0.45" labelPos="none" :dashed="true" />
<ScGlyph kind="db" :x="800" :y="190" :scale="0.45" labelPos="none" :dashed="true" />
<text x="765" y="238" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#fde68a">Sharded Primaries</text>
<text x="765" y="258" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#fde68a">+ Read Replicas</text>
</g>

<g v-click="4">
<ScArrow :points="[[420, 230], [420, 305], [452, 305]]" color="#6d829b" />
<ScGlyph kind="queue" :x="472" :y="305" :scale="0.62" labelPos="none" />
<text x="500" y="311" style="font-size:16px" font-weight="700" fill="#e9d5ff">Queue</text>
<ScArrow :x1="560" :y1="305" :x2="680" :y2="305" :gap2="22" color="#d8b4fe" />
<ScGlyph kind="worker" :x="702" :y="305" :scale="0.62" labelPos="none" />
<text x="730" y="311" style="font-size:16px" font-weight="700" fill="#a7f3d0">Workers</text>
</g>
</svg>

<!--
<div dir="rtl">

بیایید مسیر رو مرور کنیم. شروع کار با یک server بود. وقتی app بزرگ شد، load balancer و چند app server اضافه کردیم، و برای اینکه serverها قابل جایگزینی باشن، sessionها رو توی Redis و files رو توی object storage بردیم.

برای کم کردن کار تکراری، cache node اضافه کردیم. برای فشار read و write، read replica و sharding data رو داریم. و برای کارهای غیرفوری، queue و workerها وارد شدن.

نکته اینه که هر جزء جواب یک bottleneck مشخص بود. هیچ‌کدوم رو از اول بی‌دلیل اضافه نکردیم. architecture نهایی نتیجه‌ی حل یک مشکل در هر مرحله‌ست.

</div>
-->

---
layout: center
class: sc
section: Verify & Iterate
---

<div class="sc-kicker">Closing Exercise</div>

# Pick a real-world application.

<div class="mt-5 grid gap-3" style="width: 40rem">
<div v-click class="sc-card flex items-center gap-4" style="padding: 0.8rem 1.2rem"><span class="sc-chip" style="padding:0"><span class="n">1</span></span><span class="text-2xl font-semibold">What reaches its limit first?</span></div>
<div v-click class="sc-card flex items-center gap-4" style="padding: 0.8rem 1.2rem"><span class="sc-chip" style="padding:0"><span class="n">2</span></span><span class="text-2xl font-semibold">What would you change?</span></div>
<div v-click class="sc-card flex items-center gap-4" style="padding: 0.8rem 1.2rem"><span class="sc-chip" style="padding:0"><span class="n">3</span></span><span class="text-2xl font-semibold">How would you measure success?</span></div>
</div>

<!--
<div dir="rtl">

حالا نوبت شماست. یک real-world application انتخاب کنید، مثلاً یک online store، یک messaging app یا یک video service. بعد از خودتون بپرسید: اول از همه چه چیزی به limit می‌رسه؟ چه تغییری می‌دید؟ و چطور موفقیت اون تغییر رو measure می‌کنید؟

نیازی نیست جواب کامل باشه؛ مهم اینه که به‌جای حدس زدن، با bottleneck و measurement فکر کنید.

ایده‌ی اصلی این ویدیو رو یادتون باشه: bottleneck رو پیدا کنید، با یک تغییر هدفمند بهش جواب بدید، و نتیجه رو measure کنید. ممنون که تا آخر همراه بودید.

</div>
-->
