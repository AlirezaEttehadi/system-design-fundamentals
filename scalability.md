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
سلام و خوش اومدید. توی این ویدیو می‌خوایم درباره‌ی مقیاس‌پذیری، یا همون Scalability، توی طراحی سیستم صحبت کنیم.

برای اینکه مفهوم‌ها ملموس بشن، یک اپلیکیشن شبکه‌ی اجتماعی رو در نظر می‌گیریم که با یک سرور ساده شروع می‌کنه و کم‌کم رشد می‌کنه. توی هر مرحله می‌بینیم چه چیزی به سقف خودش می‌رسه و چه تغییری لازمه.

همون‌طور که روی اسلاید می‌بینید، سیستم از یک سرور شروع می‌شه و به مجموعه‌ای از اجزای مختلف می‌رسه. بیایید از سؤال اصلی شروع کنیم.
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
حالا به سؤال اصلی ویدیو می‌رسیم. سرور اولمون رو در نظر بگیرید: اول کار فقط چند کاربر داره و همه‌چیز خوب کار می‌کنه.

اما اپلیکیشن که محبوب‌تر می‌شه، سه چیز با هم بزرگ می‌شن: تعداد کاربرها، حجم ترافیک، و حجم داده. هر کدوم از این‌ها می‌تونه ظرفیتِ همون تنظیمات اولیه رو پر کنه.

پس سؤال اینه: وقتی سیستم از اولین سرورش بزرگ‌تر می‌شه، چه اتفاقی می‌افته؟ برای جواب دادن، اول خودِ سیستم کوچیک رو دقیق نگاه می‌کنیم.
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
شروع کار ساده‌ست: کاربرها به اپلیکیشن درخواست می‌فرستن، اپلیکیشن از دیتابیس می‌خونه و می‌نویسه، و هر دو روی یک ماشین هستن، یعنی یک سرور.

این طراحی اول کار منطقیه. چیزی برای هماهنگ کردن بین چند ماشین وجود نداره، فهمیدنش راحته، و دیباگ کردنش هم ساده‌ست. تا وقتی بار کمه، همین یک سرور کافیه.

ولی ببینیم وقتی بار بالا می‌ره، روی همین سرور چه اتفاقی می‌افته.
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
وقتی بار از ظرفیت سرور بیشتر می‌شه، چند علامت پشت سر هم ظاهر می‌شن. اول درخواست‌ها توی صف منتظر می‌مونن، چون سرور نمی‌رسه سریع جواب بده.

بعد پردازنده، یا همون CPU، به صددرصد می‌رسه. نتیجه‌ش برای کاربر اینه که صفحه‌ها کند باز می‌شن، و اگه از یه حدی بیشتر طول بکشه، درخواست‌ها تایم‌اوت می‌شن.

یعنی کاربر مستقیم مشکل رو حس می‌کنه. حالا که مشکل رو دیدیم، باید دقیق بگیم مقیاس‌پذیری یعنی چی.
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
مقیاس‌پذیری یعنی بتونیم با اضافه کردن منابع، بار بیشتری رو تحمل کنیم. مثلاً از هزار درخواست در ثانیه به پنج هزار درخواست در ثانیه برسیم.

نکته‌ی مهم اینه که فقط تحمل کردن بار کافی نیست. زمان پاسخ هم باید در محدوده‌ی موردنیاز بمونه، اینجا همون پنجاه میلی‌ثانیه. یعنی منابع جدید باید واقعاً ظرفیت مفید اضافه کنن.

حالا برای اینکه بدونیم چقدر منبع لازمه، اول باید بار رو اندازه بگیریم.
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
بار فقط یک عدد نیست. سه معیار اصلی داریم که انواع مختلف رشد رو نشون می‌دن. اولی تعداد درخواست در ثانیه‌ست، که می‌گه چقدر ترافیک می‌رسه.

دومی تعداد کاربرهای همزمانه، یعنی کسایی که همین الان فعال هستن. و سومی حجم داده‌ست، یعنی چقدر داده ذخیره و جابه‌جا می‌شه.

یه نکته: تعداد کاربرهای ثبت‌نام‌شده با کاربرهای فعال یکی نیست. ممکنه تعداد حساب‌های ثبت‌نام‌شده خیلی بیشتر از تعداد کاربرهای فعال باشه. پس همیشه ببینید دقیقاً چی رو اندازه می‌گیرید.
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
حتی اگه تعداد درخواست‌ها رو بدونیم، هنوز تصویر کامل نیست، چون همه‌ی درخواست‌ها هزینه‌ی یکسانی ندارن.

خوندن یک پروفایل کار سبکیه. بارگذاری فید سنگین‌تره. و آپلود ویدیو از همه سنگین‌تره. هر کدوم به شکل متفاوتی از CPU، فضای ذخیره‌سازی و کار دیتابیس استفاده می‌کنن.

پس هزار درخواست در ثانیه از نوع پروفایل، با هزار درخواست آپلود ویدیو خیلی فرق داره. برای همین فقط شمردن درخواست‌ها کافی نیست و باید بفهمیم کدوم منبع واقعاً داره پر می‌شه.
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
برای اینکه جای درستی رو تقویت کنیم، یک حلقه‌ی ساده داریم: اندازه بگیر، گلوگاه یا همون bottleneck رو پیدا کن، فقط یک چیز رو تغییر بده، و دوباره اندازه بگیر.

گلوگاه می‌تونه CPU باشه، حافظه، دیسک، یا حتی یک کوئری کند دیتابیس. این تشخیص مهمه، چون راه‌حل‌ها فرق دارن. مثلاً اگه مشکل یک کوئری کند توی دیتابیسه، اضافه کردن سرور اپلیکیشن اون رو درست نمی‌کنه.

و یادتون باشه: وقتی یک گلوگاه رو رفع می‌کنید، ممکنه گلوگاه بعدی خودش رو نشون بده. برای همین حلقه تکرار می‌شه. حالا اولین راه‌حل رو ببینیم: قوی‌تر کردن همین ماشین.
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
اولین راهکار، مقیاس‌دهی عمودی یا Scale Up هست: همون یک ماشین رو قوی‌تر می‌کنیم. مثلاً از چهار هسته و شانزده گیگابایت رم، به هشت هسته و سی‌ودو گیگابایت می‌رسیم.

این کار وقتی مفیده که منبعی که پر شده رو بزرگ‌تر کرده باشیم. اگه مشکل CPU بود، هسته‌ی بیشتر کمک می‌کنه. اگه حافظه بود، رم بیشتر. ارتقایی که به گلوگاه ربط نداشته باشه، پول رو هدر می‌ده.

این روش ساده به نظر می‌رسه، ولی مزایا و معایب خودش رو داره.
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
مزیت اصلی مقیاس‌دهی عمودی سادگیه. معمولاً تغییر زیادی توی کد لازم نیست، و چون همه‌چیز روی یک ماشینه، ارتباط بین اجزا از طریق شبکه نیست.

اما سقف داره. بزرگ‌ترین ماشین موجود یک حد مشخص داره و هزینه هم با بزرگ‌تر شدن بالا می‌ره. ممکنه برای ارتقا مجبور بشیم سرویس رو موقتاً قطع کنیم.

و مهم‌تر از همه، افزونگی اضافه نمی‌کنه. اگه همین یک ماشین از کار بیفته، کل سیستم از کار می‌افته. این همون single point of failure هست.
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
وقتی اپلیکیشن و دیتابیس روی یک ماشین هستن، سر منابع با هم رقابت می‌کنن. یکی CPU می‌خواد، اون یکی حافظه و دیسک.

اگه دیتابیس رو به یک سرور جدا ببریم، هر ماشین رو می‌تونیم دقیقاً برای کار خودش بزرگ کنیم. سرور اپلیکیشن بیشتر به CPU نیاز داره، و سرور دیتابیس به حافظه و دیسک.

یک نکته: این هنوز مقیاس‌دهی عمودیه. تعداد سرورهای اپلیکیشن همون یکی مونده و فقط کارها بین دو ماشین تقسیم شده. برای اینکه از سقف یک ماشین رد بشیم، باید به سراغ مقیاس‌دهی افقی بریم.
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
حالا به جای قوی‌تر کردن یک سرور، چند سرور اضافه می‌کنیم و یک load balancer جلوشون می‌ذاریم.

کاربرها به load balancer درخواست می‌دن، و اون ترافیک رو بین سرورهای اپلیکیشن پخش می‌کنه. هر وقت ظرفیت بیشتری لازم داشتیم، یک سرور دیگه به مجموعه اضافه می‌کنیم.

شنیدن ماجرا ساده‌ست، ولی یک مشکل پنهان داره که سر راه ما قرار می‌گیره: اگه درخواست بعدی یک کاربر به سرور دیگه‌ای برسه، چه اتفاقی می‌افته؟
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
فرض کنید کاربر لاگین می‌کنه و درخواستش به سرور شماره‌ی یک می‌رسه. اطلاعات نشست یا session، مثلاً اینکه این کاربر لاگین کرده، توی حافظه‌ی همون سرور ذخیره می‌شه.

درخواست بعدی همین کاربر ممکنه توسط load balancer به سرور شماره‌ی دو برسه. اون سرور هیچ اطلاعاتی از این نشست نداره، پس کاربر ناگهان از حساب خودش خارج شده به نظر می‌رسه.

ریشه‌ی مشکل اینه که وضعیت، یعنی state، روی هر سرور به‌صورت محلی نگه داشته شده. این با ایده‌ی «هر سروری که سالمه می‌تونه درخواست رو جواب بده» نمی‌خونه. راه‌حلش رو در اسلاید بعد می‌بینیم.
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
راه‌حل اینه که سرورهای اپلیکیشن رو stateless کنیم. یعنی نشست‌ها رو توی یک مخزن مشترک مثل Redis نگه می‌داریم، و فایل‌ها، مثل عکس‌ها و ویدیوهای آپلودشده، رو توی یک ذخیره‌ساز مشترک مثل S3.

نتیجه اینه که هر سرور سالمی می‌تونه هر درخواستی رو جواب بده، چون هیچ اطلاعات منحصربه‌فردی روی خودش نداره.

یک نکته‌ی مهم: stateless بودن سرورهای اپلیکیشن به این معنی نیست که کل سیستم هیچ state ای نداره. state هنوز هست، فقط از سرورهای اپلیکیشن بیرون رفته و توی اجزای مشترک نگه داشته می‌شه.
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
بیایید دو روش رو کنار هم بذاریم. مقیاس‌دهی عمودی یعنی یک ماشین رو بزرگ‌تر کنیم، و افقی یعنی ماشین‌های بیشتری اضافه کنیم.

عمودی ساده‌تره و معمولاً کد کمتری عوض می‌شه، اما به سقف سخت‌افزار می‌خوره و یک نقطه‌ی شکست واحد داره. افقی جای بیشتری برای رشد می‌ده و تحمل خطای بهتری داره، چون اگه یک سرور از کار بیفته، بقیه به کارشون ادامه می‌دن.

در عوض، باید ماشین‌های بیشتری رو مدیریت کنیم و اجزای مشترک، مثل نشست‌ها و ذخیره‌سازی، رو هم نگه داریم. هیچ‌کدوم همیشه بهتر نیست؛ انتخاب به نیاز بستگی داره. حالا بریم سراغ کم کردن کار تکراری با کش.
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
حالا بیایید ببینیم چطور می‌شه کار تکراری رو کم کرد. بسیاری از درخواست‌ها یک داده‌ی یکسان رو بارها می‌خونن، و هر بار رفتن سراغ دیتابیس هزینه داره. اینجا کش به کمکمون میاد.

الگوی cache-aside این‌طوریه: اول سرور اپلیکیشن کش رو چک می‌کنه. اگه داده اونجا نبود، که بهش miss می‌گیم، از دیتابیس می‌خونه. بعد نتیجه رو توی کش ذخیره می‌کنه تا دفعه‌ی بعد سریع‌تر جواب بده.

ولی یادتون باشه که داده‌ی کش‌شده می‌تونه قدیمی بشه. پس باید یک استراتژی برای انقضا یا به‌روزرسانی داشته باشیم تا نتیجه‌ی کهنه به کاربر نرسه.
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
وقتی یک کش دیگه کافی نیست، می‌تونیم چند گره‌ی کش داشته باشیم و کلیدها رو بینشون پخش کنیم. هر کلید مثلاً user:42 به یکی از گره‌ها تعلق می‌گیره.

نتیجه‌ش اینه که ظرفیت کل کش بیشتر می‌شه، چون هر گره بخشی از داده رو نگه می‌داره. علاوه بر اون، گره‌های مختلف می‌تونن درخواست‌ها رو موازی جواب بدن.

حالا که کش رو پوشش دادیم، به خودِ دیتابیس برگردیم، چون خوندن‌های زیاد هنوز می‌تونن فشار بیارن.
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
یکی از ساده‌ترین راه‌ها برای مقیاس‌دهی دیتابیس وقتی خوندن‌ها زیاد هستن، read replica هست. یک دیتابیس اصلی داریم که primary نام داره و همه‌ی نوشتن‌ها به اون می‌رن. تغییرات از طریق replication به نسخه‌های دیگه کپی می‌شه، و خوندن‌ها رو می‌تونیم به اون نسخه‌ها بفرستیم.

نتیجه اینه که ظرفیت خوندن بیشتر می‌شه، اما ظرفیت نوشتن primary تغییری نمی‌کنه. همه‌ی نوشتن‌ها هنوز از یک جا عبور می‌کنن.

یک نکته‌ی مهم هم داریم: replication lag. ممکنه replica ها کمی از primary عقب باشن. پس اگه جایی لازمه آخرین نوشته‌ی کاربر حتماً دیده بشه، باید اون خوندن رو از primary انجام بدیم.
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
وقتی نوشتن‌ها یا حجم داده از ظرفیت یک دیتابیس بیشتر می‌شن، read replica ها کافی نیستن. اینجا sharding وارد می‌شه: داده رو با یک کلید، که بهش shard key می‌گیم، بین چند دیتابیس تقسیم می‌کنیم.

مثلاً بر اساس user_id تصمیم می‌گیریم رکورد هر کاربر توی کدوم shard ذخیره بشه. سرورهای اپلیکیشن هم باید درخواست رو به shard درست بفرستن. نتیجه اینه که هم داده‌ی ذخیره‌شده و هم بار نوشتن بین چند دیتابیس پخش می‌شه.

اما هزینه هم داره. کوئری‌هایی که چند shard رو درگیر می‌کنن پیچیده‌تر می‌شن، چون باید از چند جا داده جمع کنیم. پس sharding رو با فکر انتخاب کنید.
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
فرض کنید کاربر یک پست منتشر می‌کنه. ما باید پست رو ذخیره کنیم، و بعد برای دنبال‌کننده‌ها نوتیفیکیشن بفرستیم. لازم نیست کاربر منتظر بمونه تا همه‌ی نوتیفیکیشن‌ها ارسال بشن.

پس سرور اپلیکیشن پست رو توی دیتابیس ذخیره می‌کنه، یک job توی صف می‌ذاره، و فوراً به کاربر جواب می‌ده. بعد، workerها اون job ها رو از صف برمی‌دارن و نوتیفیکیشن‌ها رو می‌فرستن.

دقت کنید که صف کار رو از بین نمی‌بره. فقط کاری رو که فوری نیست از مسیر درخواست کاربر بیرون می‌بره. هنوز باید workerها ظرفیت کافی برای انجام اون کارها داشته باشن.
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
بعد از هر تغییر باید بررسی کنیم که واقعاً کار کرده یا نه. اینجا یک مثال داریم: قبل از تغییر، هزار درخواست در ثانیه با میانه‌ی تأخیر پنجاه میلی‌ثانیه، p99 برابر پانصد میلی‌ثانیه و دو درصد خطا. بعد از تغییر، پنج هزار درخواست در ثانیه، چهل‌وپنج میلی‌ثانیه، صدوبیست میلی‌ثانیه برای p99، و صفر ممیز یک درصد خطا.

دقت کنید که فقط توان عملیاتی مهم نیست. تأخیر دُم، یعنی p99، نشون می‌ده کندترین درخواست‌ها چه حالی دارن. درصد خطا، هزینه، و درستی نتایج هم مهم هستن.

این اعداد فقط یک مثال از منبع آموزشی هستن و نتیجه‌ی همگانی نیستن. همیشه باید با یک بار کاری نماینده‌ی سیستم واقعی خودتون آزمایش کنید و نتیجه رو اندازه بگیرید.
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
یک اشتباه رایج اینه که فکر کنیم برای هر تعداد کاربر یک معماری ثابت وجود داره، مثلاً «با ده هزار کاربر باید کش بذاری». این‌طوری نیست و هیچ تعداد کاربر ثابتی برای هر مرحله‌ی مقیاس‌دهی وجود نداره.

معماری مناسب به بار کاری و نیازمندی‌های سیستم بستگی داره. مسیر واقعی اینه: یک گلوگاه پیدا می‌کنیم، یک تغییر هدفمند می‌دیم، نتیجه رو اندازه می‌گیریم، و بعد گلوگاه بعدی رو پیدا می‌کنیم.

حالا بیایید ببینیم اپلیکیشن ما در طول این مسیر به چه چیزی تبدیل شد.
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
بیایید مسیر رو مرور کنیم. شروع کار با یک سرور بود. وقتی اپلیکیشن بزرگ شد، load balancer و چند سرور اپلیکیشن اضافه کردیم، و برای اینکه سرورها قابل جایگزینی باشن، نشست‌ها رو توی Redis و فایل‌ها رو توی ذخیره‌ساز اشیا بردیم.

برای کم کردن کار تکراری، گره‌های کش اضافه کردیم. برای فشار خوندن و نوشتن، read replica و shard کردن داده رو داریم. و برای کارهای غیرفوری، صف و workerها وارد شدن.

نکته اینه که هر جزء جواب یک گلوگاه مشخص بود. هیچ‌کدوم رو از اول بی‌دلیل اضافه نکردیم. معماری نهایی نتیجه‌ی حل یک مشکل در هر مرحله‌ست.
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
حالا نوبت شماست. یک اپلیکیشن واقعی انتخاب کنید، مثلاً یک فروشگاه آنلاین، یک پیام‌رسان یا یک سرویس ویدیو. بعد از خودتون بپرسید: اول از همه چه چیزی به سقفش می‌رسه؟ چه تغییری می‌دید؟ و چطور موفقیت اون تغییر رو اندازه می‌گیرید؟

نیازی نیست جواب کامل باشه؛ مهم اینه که به‌جای حدس زدن، با گلوگاه و اندازه‌گیری فکر کنید.

ایده‌ی اصلی این ویدیو رو یادتون باشه: گلوگاه رو پیدا کنید، با یک تغییر هدفمند بهش جواب بدید، و نتیجه رو اندازه بگیرید. ممنون که تا آخر همراه بودید.
-->
