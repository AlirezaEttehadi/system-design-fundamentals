---
theme: default
title: Connection Pooling
info: |
  Connection Pooling — System Design Fundamentals, Session 72.
  A Persian-narrated educational video covering connection setup cost,
  pool internals (idle, active, wait queue, reaper, metrics), HikariCP
  sizing parameters, pool exhaustion, the myth of thousands of connections,
  fleet multiplier math, serverless proxies, pooling modes, timeouts and
  lifetimes, stale connections, leaks, transaction pinning, session reset,
  hold-time throughput math, monitoring, and a decision framework.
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
  ogTitle: Connection Pooling
  ogDescription: Database Internals · Resource Management · Concurrency · Proxies
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 72</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Connection<br><span style="color:#99f6e4">Pooling</span></h1>
<div class="mt-3 text-base muted leading-snug">Reusing Sockets, Reducing Latency, and Protecting the Database</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Database Internals</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Resource Management</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Concurrency</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Proxies</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">

<g class="sc-in" style="--d:.06s">
<rect x="12" y="36" width="88" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="56" y="59" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req A</text>
<rect x="12" y="86" width="88" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="56" y="109" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req B</text>
<rect x="12" y="136" width="88" height="36" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="56" y="159" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Req C</text>
<rect x="12" y="186" width="88" height="36" rx="8" fill="rgba(125,211,252,0.1)" stroke="#64748b" stroke-dasharray="4 3"/>
<text x="56" y="209" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Req …</text>
</g>
<ScArrow :x1="100" :y1="54" :x2="148" :y2="54" color="#5eead4" :width="2" flow />
<ScArrow :x1="100" :y1="104" :x2="148" :y2="104" color="#5eead4" :width="2" flow />
<ScArrow :x1="100" :y1="154" :x2="148" :y2="154" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.18s">
<rect x="148" y="48" width="150" height="184" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="223" y="78" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Connection Pool</text>
<rect x="168" y="98" width="50" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<rect x="228" y="98" width="50" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<rect x="168" y="138" width="50" height="28" rx="6" fill="rgba(251,113,133,0.22)" stroke="#fb7185"/>
<rect x="228" y="138" width="50" height="28" rx="6" fill="rgba(251,113,133,0.22)" stroke="#fb7185"/>
<rect x="168" y="178" width="110" height="28" rx="6" fill="rgba(168,85,247,0.18)" stroke="#c4b5fd"/>
<text x="223" y="197" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">wait / idle / active</text>
</g>
<ScArrow :x1="298" :y1="140" :x2="348" :y2="140" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.3s">
<rect x="348" y="88" width="96" height="104" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="396" y="128" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Database</text>
<text x="396" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">few sockets</text>
<circle cx="372" cy="172" r="5" fill="#34d399"/>
<circle cx="396" cy="172" r="5" fill="#34d399"/>
<circle cx="420" cy="172" r="5" fill="#34d399"/>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید. جلسه‌ی هفتاد و دوم. امروز می‌ریم سراغ ⁨Connection Pooling⁩.

خیلی ساده بگم. یه دسته‌ی مدیریت‌شده از کانکشن‌هایی که می‌شه دوباره ازشون استفاده کرد، و بین اپلیکیشن و دیتابیس نشسته.

ساختن کانکشن خام خیلی گرونه. ⁨Pool⁩ فقط تأخیر رو کم نمی‌کنه. مثل یه سپر، جلوی انفجار تعداد کانکشن‌ها رو می‌گیره و بار هم‌زمانی رو هم کنترل می‌کنه.

تو این حدود دوازده تا پانزده دقیقه با هم این‌ها رو می‌بینیم. هزینه‌ی بالا آوردن کانکشن. داخل ⁨Pool⁩. تنظیمات ⁨HikariCP⁩. وقتی ⁨Pool⁩ خسته می‌شه. مقیاس ناوگان. پراکسی‌های ⁨Serverless⁩. ⁨Timeout⁩ها. نشت کانکشن. و ریاضی توان عملیاتی.

</div>
-->

---
layout: default
class: sc
section: Cost
---

<div class="sc-kicker">Setup Cost · Before the Query</div>

# What Happens Before a Query Runs?

<div class="sc-lead" style="font-size: 0.86rem">Four heavy steps before a single millisecond of query work</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="200" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="120" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">1. Open TCP</text>
<text x="120" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">3-way handshake</text>
<text x="120" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">socket open</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="240" y="20" width="200" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="340" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">2. TLS Negotiate</text>
<text x="340" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">encryption handshake</text>
<text x="340" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">certs &amp; keys</text>
</g>
<g class="sc-in" style="--d:.19s">
<rect x="460" y="20" width="200" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="560" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">3. Auth Handshake</text>
<text x="560" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">credentials check</text>
<text x="560" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">DB protocol</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="680" y="20" width="200" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="780" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">4. Allocate Session</text>
<text x="780" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">memory &amp; structures</text>
<text x="780" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">client + server</text>
</g>
<ScArrow :x1="220" :y1="80" :x2="240" :y2="80" color="#fb7185" :width="2" />
<ScArrow :x1="440" :y1="80" :x2="460" :y2="80" color="#fb7185" :width="2" />
<ScArrow :x1="660" :y1="80" :x2="680" :y2="80" color="#fb7185" :width="2" />
<g class="sc-in" style="--d:.34s">
<rect x="280" y="160" width="360" height="40" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="186" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Tiny query exec · then teardown — setup often dominates!</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

قبل از اینکه حتی یه ⁨Query⁩ اجرا بشه، چهار تا کار سنگین اتفاق می‌افته. اول سوکت ⁨TCP⁩ باز می‌شه، با همون ⁨Handshake⁩ سه‌مرحله‌ای. بعد ⁨TLS⁩ برای رمزنگاری مذاکره می‌کنه. بعدش احراز هویت و ⁨Handshake⁩ پروتکل دیتابیس. آخرش هم حافظه و ساختارهای ⁨Session⁩، هم سمت کلاینت هم سمت سرور، ساخته می‌شن.

برای ⁨Query⁩هایی که خودشون چند میلی‌ثانیه‌ان، همین بالا آوردن کانکشن معمولاً از خود اجرای ⁨Query⁩ بیشتر طول می‌کشه. اگه هر درخواست ⁨HTTP⁩ یه کانکشن تازه بسازه، بیشتر وقتتون می‌ره تو ⁨Handshake⁩، نه تو کار واقعی دیتابیس.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Core Idea · Reuse, Don't Recreate</div>

# Borrow, Execute, Return

<div class="sc-lead" style="font-size: 0.86rem">A managed cache of reusable, persistent database connections</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">

<g class="sc-in" style="--d:.06s">
<rect x="30" y="50" width="140" height="80" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="100" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Request</text>
<text x="100" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">borrow</text>
</g>
<ScArrow :x1="170" :y1="90" :x2="230" :y2="90" color="#5eead4" flow />
<g class="sc-in" style="--d:.14s">
<rect x="230" y="30" width="220" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="340" y="65" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Pool</text>
<rect x="255" y="85" width="70" height="36" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="290" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">idle</text>
<rect x="345" y="85" width="70" height="36" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="380" y="108" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">active</text>
</g>
<ScArrow :x1="450" :y1="90" :x2="510" :y2="90" color="#5eead4" flow />
<g class="sc-in" style="--d:.22s">
<rect x="510" y="50" width="140" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="580" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Execute</text>
<text x="580" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">query</text>
</g>
<ScArrow :x1="650" :y1="90" :x2="710" :y2="90" color="#5eead4" flow />
<g class="sc-in" style="--d:.3s">
<rect x="710" y="50" width="170" height="80" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="795" y="85" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Return</text>
<text x="795" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">close() ≠ disconnect</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.55rem 0.9rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700"><code>close()</code> does NOT disconnect — it releases the connection back to the pool</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایده‌ی ⁨Pool⁩ ساده‌ست. به‌جای اینکه هر درخواست کانکشن بسازید و بعد بندازیدش دور، یه کانکشن آماده‌ست. قرض می‌گیرید، ⁨Query⁩ رو اجرا می‌کنید، برش می‌گردونید.

تو درایورها، اگه روی کانکشنِ ⁨Pool⁩ شده ⁨<code>close()</code>⁩ بزنید، سوکت شبکه قطع نمی‌شه. فقط کانکشن برمی‌گرده به لیست بیکار. همین استفاده‌ی دوباره نمی‌ذاره ⁨Handshake⁩ها برای هر درخواست ⁨HTTP⁩ تکرار بشن.

</div>
-->

---
layout: default
class: sc
section: Internals
---

<div class="sc-kicker">Architecture · Five Core Parts</div>

# Inside the Connection Pool

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">Idle</div>
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:800; margin-top:0.4rem">Open sockets waiting for work</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Active</div>
<div style="font-size: 0.82rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Currently checked out by requests</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Wait Queue</div>
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:800; margin-top:0.4rem">Queued when pool is at capacity</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Housekeeper / Reaper</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Retires stale, expired, or dead sockets</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Metrics Engine</div>
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:800; margin-top:0.4rem">Tracks wait latency, timeouts, and errors</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

داخل ⁨Pool⁩ چند تا تیکه اصلی داریم. ⁨Idle Connections⁩ سوکت‌های بازن و آماده‌ی قرض دادنن. ⁨Active Connections⁩ اونایی‌ان که همین الان دست یه درخواستن. وقتی ظرفیت پره، درخواست جدید می‌ره تو ⁨Wait Queue⁩.

⁨Housekeeper⁩، یا همون ⁨Reaper⁩، تو پس‌زمینه کانکشن‌های منقضی، کهنه، یا ناسالم رو بازنشسته می‌کنه. متریک‌ها هم زمان انتظار، ⁨Timeout⁩ها و خطاها رو ثبت می‌کنن، تا بعداً ببینید ⁨Pool⁩ تحت فشاره یا نه.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Why It Matters · Three Pillars</div>

# Triple Benefits: Latency, Resources &amp; Concurrency

<div class="sc-grid-3 mt-3" style="gap: 0.6rem">
<div v-click class="sc-card" style="padding: 0.85rem 0.8rem; border-color: rgba(94,234,212,0.45); text-align:center">
<div class="sc-chip teal" style="font-size: 0.55rem">1 · Latency</div>
<div style="font-size: 1rem; color:#99f6e4; font-weight:800; margin-top:0.55rem; line-height:1.3">Lower Latency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Instant dispatch via pre-warmed sockets</div>
</div>
<div v-click class="sc-card" style="padding: 0.85rem 0.8rem; border-color: rgba(244,193,74,0.45); text-align:center">
<div class="sc-chip gold" style="font-size: 0.55rem">2 · Resources</div>
<div style="font-size: 1rem; color:#fde68a; font-weight:800; margin-top:0.55rem; line-height:1.3">Lower Resource Usage</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Cuts CPU, memory, and socket churn</div>
</div>
<div v-click class="sc-card" style="padding: 0.85rem 0.8rem; border-color: rgba(251,113,133,0.45); text-align:center">
<div class="sc-chip bad" style="font-size: 0.55rem">3 · Concurrency</div>
<div style="font-size: 1rem; color:#fecaca; font-weight:800; margin-top:0.55rem; line-height:1.3">Concurrency Limiter</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Caps max concurrent DB workload</div>
</div>
</div>

<div v-click class="sc-card gold mt-4" style="padding: 0.6rem 0.9rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.92rem; color:#fde68a; font-weight:700">A pool is not just a cache — it is a resource barrier</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه تا فایده‌ی اصلی داریم. اول، ⁨Latency⁩ خیلی می‌افته. سوکت‌ها از قبل گرم‌ان، پس ⁨Query⁩ همون لحظه می‌ره. دوم، منابع هدر نمی‌ره. دیگه هر بار ⁨CPU⁩ و حافظه و سوکت رو از نو نمی‌سازید و دور نمی‌ریزید.

سوم، و شاید مهم‌ترین نقشش اینه. ⁨Pool⁩ یه محدودکننده‌ی هم‌زمانیه. یه سقف مشخص می‌ذاره روی بار هم‌زمان دیتابیس، و نمی‌ذاره تو ترافیک سنگین خفه بشه. ⁨Pool⁩ فقط ⁨Cache⁩ نیست. یه سد محافظ منابعه.

</div>
-->

---
layout: default
class: sc
section: Config
---

<div class="sc-kicker">HikariCP · Sizing Knobs</div>

# Sizing Settings: The HikariCP Standard

<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width:28%">Parameter</th>
<th>Role in the pool lifecycle</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td class="sc-mono" style="color:#99f6e4">minimumIdle</td>
<td>Warm connections kept alive during low traffic</td>
</tr>
<tr v-click>
<td class="sc-mono" style="color:#fde68a">maximumPoolSize</td>
<td>Strict upper limit on open database sockets</td>
</tr>
<tr v-click>
<td class="sc-mono" style="color:#fecaca">connectionTimeout</td>
<td>Max wait before failing fast (e.g. 2,000 ms)</td>
</tr>
<tr v-click>
<td class="sc-mono" style="color:#bae6fd">idleTimeout</td>
<td>Max time extra idle connections can sit unused</td>
</tr>
<tr v-click>
<td class="sc-mono" style="color:#e9d5ff">maxLifetime</td>
<td>Max age before a healthy socket is retired and refreshed</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

مدل رایج تنظیمات رو با ⁨HikariCP⁩ می‌بینیم، چون مرجع خوبیه. ⁨<code>minimumIdle</code>⁩ حداقل کانکشن‌های گرم رو تو ترافیک کم نگه می‌داره. ⁨<code>maximumPoolSize</code>⁩ سقف سخته. یعنی حداکثر سوکت باز روی دیتابیس.

⁨<code>connectionTimeout</code>⁩ حداکثر زمان انتظار برای گرفتن کانکشنه. مثلاً دو هزار میلی‌ثانیه. بعدش ⁨Fail Fast⁩ می‌کنه. ⁨<code>idleTimeout</code>⁩ می‌گه کانکشن‌های بیکارِ اضافه تا کی می‌تونن بدون استفاده بمونن. ⁨<code>maxLifetime</code>⁩ هم حداکثر سن کانکشنه، قبل از اینکه بازنشسته بشه و از نو ساخته بشه.

</div>
-->

---
layout: default
class: sc
section: Exhaustion
---

<div class="sc-kicker">Failure Mode · At Capacity</div>

# When Every Connection Is Busy

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="320" height="155" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="200" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Pool size = 10 · all active</text>
<rect x="60" y="70" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="118" y="70" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="176" y="70" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="234" y="70" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="292" y="70" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="60" y="112" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="118" y="112" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="176" y="112" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="234" y="112" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
<rect x="292" y="112" width="48" height="28" rx="6" fill="rgba(251,113,133,0.35)" stroke="#fb7185"/>
</g>
<ScArrow :x1="360" :y1="95" :x2="420" :y2="95" color="#c4b5fd" />
<g class="sc-in" style="--d:.16s">
<rect x="420" y="35" width="200" height="125" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="520" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Wait Queue</text>
<text x="520" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Request #11…</text>
<text x="520" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">awaits free slot</text>
</g>
<ScArrow :x1="620" :y1="95" :x2="680" :y2="95" color="#fb7185" />
<g class="sc-in" style="--d:.26s">
<rect x="680" y="45" width="200" height="105" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="780" y="85" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Timeout?</text>
<text x="780" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fail fast · exhaustion</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.45rem 0.85rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Causes: traffic spikes · slow queries · long transactions · connection leaks</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Pool Exhaustion⁩ وقتی پیش میاد که همه‌ی کانکشن‌ها مشغول باشن. فرض کنید سایز ⁨Pool⁩ ده تا باشه و ده تا درخواست هم مشغول باشن. درخواست یازدهم می‌ره تو صف انتظار.

اگه قبل از ⁨<code>connectionTimeout</code>⁩ یه کانکشن آزاد بشه، کار ادامه پیدا می‌کنه. وگرنه با خطای خسته شدن ⁨Pool⁩، ⁨Fail Fast⁩ می‌کنید. ریشه‌ش لزوماً این نیست که ⁨Pool⁩ کوچیکه. اغلب ⁨Spike⁩ ترافیکه، یا ⁨Query⁩ کنده، یا ⁨Transaction⁩ طولانیه، یا کانکشن نشت کرده.

</div>
-->

---
layout: default
class: sc
section: Myth
---

<div class="sc-kicker">Capacity Myth · Hardware Reality</div>

# More Connections ≠ More Performance

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.55rem">Each connection costs</div>
<div class="sc-list cons mt-2" style="font-size: 0.8rem">
<div class="item">RAM &amp; OS socket buffers</div>
<div class="item">Transaction metadata</div>
<div class="item">Process / session overhead</div>
</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">8-core reality</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top:0.5rem; line-height:1.35">An 8-core CPU cannot run 1,000 queries in parallel</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Excess → context switching · lock contention · disk I/O thrashing</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<ScArrow :points="[[80,75],[180,70],[240,20],[340,25],[420,28],[480,55],[560,70],[640,82],[720,78],[840,85]]" color="#5eead4" :width="3" flow />
<circle cx="340" cy="25" r="7" fill="#f4c14a"/>
<text x="340" y="14" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">sweet spot</text>
<text x="120" y="92" fill="#93a6bd" style="font-size:11px">few conns</text>
<text x="780" y="92" fill="#fecaca" style="font-size:11px">thrashing</text>
<text x="460" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Typical start: 5–20 connections per instance</text>
</svg>
<!--
<div dir="rtl" lang="fa">

یه باور غلط رو بندازیم دور. اینکه «ده هزار کانکشن» مشکل رو حل می‌کنه. نه. هر کانکشن ⁨RAM⁩ می‌خوره، بافر سوکت سیستم‌عامل می‌خوره، متادیتای ⁨Transaction⁩ می‌خوره، و سربار پروسس داره.

یه ⁨CPU⁩ هشت‌هسته‌ای نمی‌تونه هزار تا ⁨Query⁩ رو واقعاً موازی اجرا کنه. هم‌زمانی بیش از حد یعنی ⁨Context Switch⁩، رقابت روی ⁨Lock⁩، و فشار دیسک. اغلب عملکرد بدتر می‌شه. قانون عملی اینه. از سایز کوچیک شروع کنید. معمولاً پنج تا بیست کانکشن برای هر ⁨Instance⁩. بعد با تست تنظیمش کنید.

</div>
-->

---
layout: default
class: sc
section: Fleet
---

<div class="sc-kicker">Horizontal Scale · Multiplier Effect</div>

# Fleet Pooling Math

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="200" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="140" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 App Instance</text>
<text x="140" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" class="sc-mono">× 50 pool max</text>
<text x="140" y="142" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">= 50 DB conns</text>
</g>
<ScArrow :x1="240" :y1="100" :x2="300" :y2="100" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.16s">
<rect x="300" y="40" width="260" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="430" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">20 App Instances</text>
<text x="430" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" class="sc-mono">× 50 pool max</text>
<text x="430" y="142" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">= 1,000 DB conns</text>
</g>
<ScArrow :x1="560" :y1="100" :x2="620" :y2="100" color="#fb7185" />
<g class="sc-in" style="--d:.26s">
<rect x="620" y="40" width="260" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="750" y="85" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Autoscaling burst</text>
<text x="750" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sudden DB exhaustion</text>
<text x="750" y="142" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">fleet ≫ safe capacity</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.5rem 0.9rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Total fleet connections must stay well below the DB’s safe capacity — not just <code>max_connections</code></div>
</div>
<!--
<div dir="rtl" lang="fa">

سایز ⁨Pool⁩ رو نمی‌شه تنهایی تنظیم کرد. یه سرور با سقف پنجاه، یعنی پنجاه کانکشن روی دیتابیس. ولی بیست تا ⁨Instance⁩ که ⁨Autoscale⁩ شدن، می‌شن هزار کانکشن.

لحظه‌ی ⁨Autoscaling⁩ دیتابیس ممکنه یهو با صدها کانکشن جدید غافلگیر بشه. مجموع ناوگان باید خیلی پایین‌تر از ظرفیت امن دیتابیس بمونه. نه فقط زیر ⁨<code>max_connections</code>⁩. چون اون عدد اغلب خیلی بالاتر از حد امن واقعیه.

</div>
-->

---
layout: default
class: sc
section: Serverless
---

<div class="sc-kicker">Ephemeral Scale · Proxy Needed</div>

# The Serverless Dilemma

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="100" y="20" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="180" y="20" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="20" y="75" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="100" y="75" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="180" y="75" width="70" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<rect x="20" y="130" width="70" height="40" rx="8" fill="rgba(125,211,252,0.1)" stroke="#64748b" stroke-dasharray="4 3"/>
<rect x="100" y="130" width="70" height="40" rx="8" fill="rgba(125,211,252,0.1)" stroke="#64748b" stroke-dasharray="4 3"/>
<rect x="180" y="130" width="70" height="40" rx="8" fill="rgba(125,211,252,0.1)" stroke="#64748b" stroke-dasharray="4 3"/>
<text x="135" y="188" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Thousands of functions</text>
</g>
<ScArrow :x1="250" :y1="95" :x2="320" :y2="95" color="#fb7185" />
<text x="285" y="80" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">direct?</text>
<g class="sc-in" style="--d:.16s">
<rect x="320" y="50" width="220" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2"/>
<text x="430" y="90" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Connection Proxy</text>
<text x="430" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">standalone multiplexer</text>
</g>
<ScArrow :x1="540" :y1="95" :x2="610" :y2="95" color="#5eead4" />
<g class="sc-in" style="--d:.26s">
<rect x="610" y="45" width="270" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="745" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Stable DB pool</text>
<text x="745" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">few real sockets survive</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.5rem 0.9rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Per-process pools fail in serverless — ephemeral lifecycles overwhelm the database</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو معماری ⁨Serverless⁩، مثل ⁨AWS Lambda⁩، تابع‌ها می‌تونن به هزاران ⁨Instance⁩ هم‌زمان ⁨Scale⁩ بشن. اگه هر فراخوانی سوکت خودش رو به دیتابیس باز کنه، دیتابیس تو چند ثانیه از پا می‌افته.

چرخه‌ی عمر ⁨ephemeral⁩ باعث می‌شه ⁨Pool⁩ داخل پروسس تقریباً بی‌اثر باشه. راه‌حل یه ⁨Connection Proxy⁩ جداست. هزاران کلاینت کوتاه‌عمر رو می‌گیره و ⁨multiplex⁩ می‌کنه روی یه استخر پایدار و محدود از کانکشن‌های واقعی دیتابیس.

</div>
-->

---
layout: default
class: sc
section: Proxies
---

<div class="sc-kicker">Tooling · Dedicated Multiplexers</div>

# Database Connection Proxies &amp; Tools

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">PostgreSQL</div>
<div style="font-size: 1rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">PgBouncer</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Lightweight PostgreSQL pooler</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">MySQL</div>
<div style="font-size: 1rem; color:#fde68a; font-weight:800; margin-top:0.4rem">ProxySQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">High-performance pooler &amp; query router</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Managed</div>
<div style="font-size: 1rem; color:#bae6fd; font-weight:800; margin-top:0.4rem">AWS RDS Proxy</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Fully managed pooling for RDS / Aurora</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">PostgreSQL+</div>
<div style="font-size: 1rem; color:#e9d5ff; font-weight:800; margin-top:0.4rem">Pgpool-II</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Pooling, load balancing &amp; high availability</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چند تا ابزار معروف برای این پراکسی داریم. ⁨PgBouncer⁩ یه ⁨Pooler⁩ سبکه برای ⁨PostgreSQL⁩. ⁨ProxySQL⁩ برای ⁨MySQL⁩ هم ⁨Pooling⁩ با کارایی بالا می‌ده، هم ⁨Query⁩ ⁨Routing⁩.

⁨AWS RDS Proxy⁩ نسخه‌ی مدیریت‌شده‌ست برای ⁨RDS⁩ و ⁨Aurora⁩. ⁨Pgpool-II⁩ علاوه بر ⁨Pooling⁩، ⁨Load Balancing⁩ و قابلیت‌های ⁨High⁩ ⁨Availability⁩ رو برای ⁨PostgreSQL⁩ داره. نقش مشترک‌شون یکیه. کانکشن‌های زیاد کلاینت رو جمع می‌کنن و ⁨multiplex⁩ می‌کنن روی تعداد کم سوکت واقعی دیتابیس.

</div>
-->

---
layout: default
class: sc
section: Modes
---

<div class="sc-kicker">Proxy Behavior · Checkout Lifetime</div>

# Three Proxy Pooling Models

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.55rem">Safest</div>
<div style="font-size: 0.92rem; color:#a7f3d0; font-weight:800; margin-top:0.4rem">Session Pooling</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Pinned for entire client session — lowest sharing</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">High sharing</div>
<div style="font-size: 0.92rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Transaction Pooling</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Returned after every <code>COMMIT</code>/<code>ROLLBACK</code> — breaks session state!</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.7rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.55rem">Most restrictive</div>
<div style="font-size: 0.92rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Statement Pooling</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Returned after every query — no multi-statement transactions</div>
</div>
</div>

<svg viewBox="0 0 920 80" class="sc-svg mt-3">
<text x="60" y="28" fill="#93a6bd" style="font-size:12px">hold →</text>
<rect x="110" y="12" width="240" height="28" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399"/>
<text x="230" y="31" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">session lifetime</text>
<rect x="380" y="12" width="160" height="28" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="460" y="31" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">one txn</text>
<rect x="570" y="12" width="100" height="28" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="620" y="31" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">1 stmt</text>
<text x="460" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shorter hold = more sharing · more restrictions</text>
</svg>
<!--
<div dir="rtl" lang="fa">

تو پراکسی‌ها سه تا مدل مهمه. تو ⁨Session Pooling⁩ کانکشن تا آخر ⁨Session⁩ کلاینت نگه داشته می‌شه. امن‌ترین حالته، ولی کمترین اشتراک رو دارید. تو ⁨Transaction Pooling⁩ بعد از هر ⁨<code>COMMIT</code>⁩ یا ⁨<code>ROLLBACK</code>⁩ کانکشن برمی‌گرده. اشتراک بالاست، ولی وضعیت ⁨Session⁩ می‌شکنه.

⁨Statement Pooling⁩ بعد از هر ⁨Query⁩ کانکشن رو آزاد می‌کنه. سخت‌گیرانه‌ترین حالته، و ⁨Transaction⁩ چنددستوری ندارید. هرچی نگه‌داشت کوتاه‌تر باشه، اشتراک بیشتره و محدودیت‌ها هم شدیدتر.

</div>
-->

---
layout: default
class: sc
section: Timeout
---

<div class="sc-kicker">Fail Fast · Protect the App</div>

# Never Let Requests Wait Forever

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card bad" style="padding: 0.75rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Indefinite wait</div>
<div class="sc-list cons mt-2" style="font-size: 0.8rem">
<div class="item">Queued threads pile up</div>
<div class="item">Memory pressure &amp; leaks</div>
<div class="item">Cascading outages</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.75rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.55rem">Acquisition timeout</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:800; margin-top:0.45rem; line-height:1.35">e.g. 2 s — fail the request when the pool is locked</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Pair with query timeout &amp; transaction timeout</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
<rect x="80" y="12" width="760" height="46" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Failing fast preserves application health during database saturation</text>
</svg>
<!--
<div dir="rtl" lang="fa">

اگه درخواست‌ها بی‌نهایت منتظر کانکشن بمونن، ⁨Thread⁩ها صف می‌کشن، حافظه پر می‌شه، و خرابی آبشاری کل اپ رو می‌گیره. ⁨Acquisition Timeout⁩، مثلاً دو ثانیه، وقتی ⁨Pool⁩ قفله درخواست رو سریع ⁨Fail⁩ می‌کنه.

این ⁨Fail Fast⁩ سلامت اپ رو تو اشباع دیتابیس حفظ می‌کنه. ⁨Timeout⁩ خود ⁨Query⁩ و ⁨Timeout⁩ خود ⁨Transaction⁩ رو هم کنارش بذارید، تا هیچ لایه‌ای برای همیشه گیر نکنه.

</div>
-->

---
layout: default
class: sc
section: Lifetime
---

<div class="sc-kicker">Lifecycle · Graceful Refresh</div>

# Why Retire Healthy Connections?

<svg viewBox="0 0 920 175" class="sc-svg mt-1">

<!-- timeline -->
<line x1="60" y1="90" x2="860" y2="90" stroke="#2a3f5c" stroke-width="3"/>
<g class="sc-in" style="--d:.06s">
<circle cx="120" cy="90" r="10" fill="#34d399"/>
<text x="120" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Created</text>
</g>
<g class="sc-in" style="--d:.14s">
<circle cx="380" cy="90" r="10" fill="#f4c14a"/>
<text x="380" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">maxLifetime</text>
<text x="380" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retire &amp; refresh</text>
</g>
<g class="sc-in" style="--d:.22s">
<circle cx="620" cy="90" r="10" fill="#fb7185"/>
<text x="620" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">LB / firewall idle drop</text>
<text x="620" y="125" text-anchor="middle" fill="#fecaca" style="font-size:11px">abrupt socket kill</text>
</g>
<ScArrow :x1="390" :y1="90" :x2="610" :y2="90" color="#fb7185" :width="2" dashed />
</svg>

<div class="sc-card mt-1" style="padding: 0.55rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Best practice: set <code>maxLifetime</code> slightly below infrastructure / NAT / LB timeouts</div>
</div>

<div class="sc-card-sub mt-2" style="font-size: 0.78rem; text-align:center">Also covers credential rotations and database failovers that need fresh handshakes</div>
<!--
<div dir="rtl" lang="fa">

چرا کانکشن سالم رو بازنشسته می‌کنیم؟ چون سوییچ‌های شبکه، ⁨Load Balancer⁩ها و فایروال‌ها سوکت‌های قدیمی و بیکار رو یهو قطع می‌کنن. چرخش ⁨Credential⁩ و ⁨Failover⁩ دیتابیس هم ⁨Handshake⁩ تازه می‌خوان.

بهترین کار اینه. ⁨<code>maxLifetime</code>⁩ رو یه کم پایین‌تر از ⁨Timeout⁩ زیرساخت، ⁨NAT⁩، یا ⁨LB⁩ بذارید. این‌جوری ⁨Pool⁩ قبل از اینکه شبکه وسط ترافیک زنده سوکت رو بکشه، خودش منظم عوضش می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Stale
---

<div class="sc-kicker">Ghost Sockets · After Restarts</div>

# Handling Ghost Sockets

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="240" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="160" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">App Pool</text>
<circle cx="110" cy="120" r="12" fill="rgba(251,113,133,0.5)" stroke="#fb7185"/>
<circle cx="160" cy="120" r="12" fill="rgba(251,113,133,0.5)" stroke="#fb7185"/>
<circle cx="210" cy="120" r="12" fill="rgba(251,113,133,0.5)" stroke="#fb7185"/>
<text x="160" y="155" text-anchor="middle" fill="#fecaca" style="font-size:11px">look alive · are dead</text>
</g>
<ScArrow :x1="280" :y1="100" :x2="340" :y2="100" color="#94a3b8" :width="2" dashed />
<g class="sc-in" style="--d:.14s">
<rect x="340" y="55" width="220" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="450" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">DB restarted</text>
<text x="450" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">old sockets orphaned</text>
</g>
<ScArrow :x1="560" :y1="100" :x2="620" :y2="100" color="#5eead4" />
<g class="sc-in" style="--d:.24s">
<rect x="620" y="40" width="260" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="750" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Health probes</text>
<text x="750" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">validate on borrow</text>
<text x="750" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">background checks</text>
<text x="750" y="148" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">evict on socket errors</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

بعد از ⁨Restart⁩ یا ⁨Crash⁩ دیتابیس، سوکت‌های داخل ⁨Pool⁩ اپ هنوز زنده به نظر می‌رسن، ولی در واقع مرده‌ان. بهشون می‌گیم ⁨Ghost Sockets⁩ یا ⁨Stale Connections⁩. اگه یکی از اینا رو قرض بگیرید، کاربر همون لحظه خطا می‌بینه.

⁨Pool⁩ باید قبل از تحویل، کانکشن رو چک کنه که سالمه. تو پس‌زمینه ⁨Health Probe⁩ بزنه. و با خطای سوکت، کانکشن رو بندازه بیرون. بدون این لایه‌ها، هر ⁨Restart⁩ دیتابیس یه موج خطای ناگهانی می‌فرسته سمت اپ.

</div>
-->

---
layout: default
class: sc
section: Leaks
---

<div class="sc-kicker">Silent Killer · Never Returned</div>

# Always Return What You Borrow

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Bug path</div>
<div style="font-size: 0.86rem; color:#fecaca; font-weight:800; margin-top:0.45rem; line-height:1.35">Exception skips <code>close()</code></div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Connection stays active forever → pool exhausts completely</div>
</div>
<div class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.55rem">Safe idioms</div>
<div class="sc-list pros mt-2" style="font-size: 0.78rem">
<div class="item"><span class="sc-mono">Java:</span> try-with-resources</div>
<div class="item"><span class="sc-mono">Python:</span> with statement</div>
<div class="item"><span class="sc-mono">C#:</span> using block</div>
<div class="item"><span class="sc-mono">Go:</span> defer conn.Close()</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Connection Leak⁩ قاتل خاموشه. اگه وسط منطق بیزنس یه ⁨Exception⁩ بیفته و ⁨<code>close()</code>⁩ اجرا نشه، اون کانکشن برای همیشه ⁨Active⁩ می‌مونه. یکی‌یکی قفل می‌شن تا ⁨Pool⁩ تا آخر خالی بشه و ⁨Exhaustion⁩ رخ بده.

راه‌حل اینه. همیشه از ساختارهای ⁨Scoped⁩ زبان استفاده کنید. ⁨try-with-resources⁩ تو ⁨Java⁩، ⁨with⁩ تو ⁨Python⁩، ⁨using⁩ تو ⁨C#⁩، و ⁨<code>defer conn.Close()</code>⁩ تو ⁨Go⁩. این‌جوری حتی تو مسیر خطا هم کانکشن برمی‌گرده به ⁨Pool⁩.

</div>
-->

---
layout: default
class: sc
section: Txn
---

<div class="sc-kicker">Atomicity · Same Socket</div>

# Transactions Must Pin the Connection

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="520" height="120" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
<text x="300" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">One connection pinned</text>
<rect x="70" y="80" width="100" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="120" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">BEGIN</text>
<ScArrow :x1="170" :y1="100" :x2="230" :y2="100" color="#5eead4" :width="2" />
<rect x="230" y="80" width="120" height="40" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/>
<text x="290" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">DB work</text>
<ScArrow :x1="350" :y1="100" :x2="410" :y2="100" color="#5eead4" :width="2" />
<rect x="410" y="80" width="120" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="470" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">COMMIT</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="600" y="30" width="280" height="120" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="740" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Never do this</text>
<text x="740" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">external API call</text>
<text x="740" y="128" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">inside open txn</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.5rem 0.9rem; text-align: center; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Keep transactions tiny · releasing early mixes ops with other requests</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Transaction⁩ باید از ⁨BEGIN⁩ تا ⁨COMMIT⁩ یا ⁨ROLLBACK⁩ روی دقیقاً همون کانکشن بمونه. اگه وسط کار آزادش کنید، عملیات با درخواست‌های دیگه قاطی می‌شه و ⁨Atomicity⁩ از بین می‌ره.

یه قانون حیاتی. ⁨Transaction⁩ها رو کوتاه نگه دارید. و هیچ‌وقت فراخوانی ⁨API⁩ خارجی، یا کار کند دیگه، رو داخل ⁨Transaction⁩ باز دیتابیس انجام ندید. کانکشن رو بی‌دلیل قفل می‌کنید و ⁨Pool⁩ رو خفه می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Reset
---

<div class="sc-kicker">Hygiene · Before Reuse</div>

# Preventing Cross-Request Contamination

<div class="sc-lead" style="font-size: 0.86rem">Connections accumulate session state between borrowers</div>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Dirty</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:800; margin-top:0.35rem">Uncommitted transactions</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Changed</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Modified isolation levels</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Leftovers</div>
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:800; margin-top:0.35rem">Temp tables &amp; session vars</div>
</div>
</div>

<svg viewBox="0 0 920 75" class="sc-svg mt-3">
<rect x="60" y="15" width="180" height="45" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="150" y="43" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Dirty return</text>
<ScArrow :x1="240" :y1="37" :x2="310" :y2="37" color="#5eead4" :width="2" />
<rect x="310" y="15" width="300" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="460" y="43" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Rollback + sanitize</text>
<ScArrow :x1="610" :y1="37" :x2="680" :y2="37" color="#5eead4" :width="2" />
<rect x="680" y="15" width="180" height="45" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399"/>
<text x="770" y="43" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Clean idle</text>
</svg>
<!--
<div dir="rtl" lang="fa">

کانکشن‌ها بین قرض‌گیرنده‌ها وضعیت ⁨Session⁩ جمع می‌کنن. ⁨Transaction⁩ ناتمام، سطح ⁨Isolation⁩ عوض‌شده، جدول موقت، متغیر ⁨Session⁩. اگه ⁨Pool⁩ اینا رو پاک نکنه، آلودگی می‌ره به درخواست بعدی. هم باگ منطقی، هم حتی باگ امنیتی.

کار درایور و ⁨Pool⁩ اینه که قبل از تحویل دوباره، کار ناتمام رو ⁨Rollback⁩ کنه و وضعیت رو ⁨Sanitize⁩ کنه. تا هر کسی که قرض می‌گیره، یه کانکشن تمیز ببینه.

</div>
-->

---
layout: default
class: sc
section: Throughput
---

<div class="sc-kicker">Math · Hold Time = Capacity</div>

# Throughput Math: Hold Time Dictates Capacity

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.75rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.55rem">Fast · 100 ms hold</div>
<div style="font-size: 0.95rem; color:#a7f3d0; font-weight:800; margin-top:0.5rem">1 conn = 10 ops/sec</div>
<div style="font-size: 1.15rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">20 conns ≈ <span style="color:#34d399">200 ops/sec</span></div>
</div>
<div v-click class="sc-card bad" style="padding: 0.75rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Slow · 1,000 ms hold</div>
<div style="font-size: 0.95rem; color:#fecaca; font-weight:800; margin-top:0.5rem">1 conn = 1 op/sec</div>
<div style="font-size: 1.15rem; color:#fecaca; font-weight:800; margin-top:0.35rem">20 conns ≈ <span style="color:#fb7185">20 ops/sec</span></div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">10× collapse — same pool size!</div>
</div>
</div>

<div v-click class="sc-card gold mt-3" style="padding: 0.55rem 0.9rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">Fix slow queries before blindly expanding pool size</div>
</div>
<!--
<div dir="rtl" lang="fa">

ظرفیت ⁨Pool⁩ مستقیم به زمان نگه‌داشت کانکشن وابسته‌ست. ⁨Query⁩ صد میلی‌ثانیه‌ای یعنی هر کانکشن حدود ده عملیات در ثانیه. با بیست کانکشن می‌شید حدود دویست ⁨ops/sec⁩.

اگه نگه‌داشت برسه به یه ثانیه، هر کانکشن فقط یه عملیات در ثانیه می‌ده. همون بیست کانکشن می‌شن حدود بیست ⁨ops/sec⁩. افت ده برابری، بدون اینکه سایز ⁨Pool⁩ رو عوض کرده باشید. اول ⁨Query⁩های کند رو درست کنید. بزرگ کردن کورکورانه‌ی ⁨Pool⁩ معمولاً جواب اشتباهه.

</div>
-->

---
layout: default
class: sc
section: Monitor
---

<div class="sc-kicker">Operations · What to Watch</div>

# Vital Pool Health Indicators

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800">Active vs. Idle</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Utilization headroom</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800">Waiting &amp; Acquisition Time</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Pressure gauge on the pool</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:800">Connection Creation Rate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Detects flapping / restarts</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800">Timeouts &amp; Errors</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Exhaustion alerts</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
<rect x="80" y="12" width="760" height="46" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Correlate pool metrics with DB CPU, memory, and lock contention</text>
</svg>
<!--
<div dir="rtl" lang="fa">

تو ⁨Production⁩ این متریک‌ها حیاتی‌ان. نسبت ⁨Active⁩ به ⁨Idle⁩، تا ببینید چقدر جا خالی دارید. طول صف انتظار و زمان ⁨Acquisition⁩، که فشارسنجن. نرخ ساخت کانکشن جدید، برای اینکه ⁨Flapping⁩ یا ⁨Restart⁩ رو بگیرید. و ⁨Timeout⁩ها و خطاها، برای هشدار ⁨Exhaustion⁩.

همیشه آمار ⁨Pool⁩ رو با ⁨CPU⁩، حافظه، و رقابت ⁨Lock⁩ تو دیتابیس کنار هم ببینید. بدون این هم‌بستگی، ریشه‌ی بحران نصفه می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Framework · Architect Checklist</div>

# When to Use Connection Pools

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">1</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Is connection setup expensive?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">TCP + TLS + Auth</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">2</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">How many concurrent connections can the backend safely handle?</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">3</div>
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800; margin-top:0.35rem">How long does each query hold the socket?</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">4</div>
<div style="font-size: 0.86rem; color:#e9d5ff; font-weight:800; margin-top:0.35rem">How many app instances / workers share the target backend?</div>
</div>
</div>

<div v-click class="sc-card mt-3" style="padding: 0.5rem 0.9rem; text-align: center; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Applicable to databases, microservices, and persistent network RPCs</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای تصمیم، چهار تا سؤال دارید. بالا آوردن کانکشن گرونه؟ بک‌اند چند تا کانکشن هم‌زمان رو ایمن تحمل می‌کنه؟ هر ⁨Query⁩ چقدر سوکت رو نگه می‌داره؟ و چند تا ⁨Instance⁩ یا ⁨Worker⁩ به همون بک‌اند وصل‌ان؟

با جواب اینا می‌فهمید ⁨Pool⁩ داخل پروسس کافیه، یا باید پراکسی بذارید، و سایز ناوگان رو چطور حساب کنید. این منطق فقط برای دیتابیس نیست. برای میکروسرویس‌ها و ⁨RPC⁩های پایدار شبکه هم به کارتون میاد.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Key Takeaways

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800">Setup is expensive</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Reuse persistent sockets instead of handshaking every request</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:800">Concurrency limiter</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Pools protect the database from unbounded connection spikes</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:800">Fleet math</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">instances × pool size = total DB load</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:800">Proxies &amp; hold time</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">PgBouncer / RDS Proxy for serverless · fix slow queries first</div>
</div>
</div>

<svg viewBox="0 0 920 55" class="sc-svg mt-2">
<rect x="40" y="10" width="200" height="35" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="140" y="32" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">App Fleet</text>
<ScArrow :x1="240" :y1="28" :x2="300" :y2="28" color="#94a3b8" :width="2" />
<rect x="300" y="10" width="280" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="440" y="32" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Pool / Proxy</text>
<ScArrow :x1="580" :y1="28" :x2="640" :y2="28" color="#94a3b8" :width="2" />
<rect x="640" y="10" width="240" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="760" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Database</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">What is your total fleet connection count right now relative to your database limit?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی. بالا آوردن کانکشن گرونه. سوکت‌های پایدار رو دوباره استفاده کنید. ⁨Pool⁩ محدودکننده‌ی هم‌زمانیه و از دیتابیس محافظت می‌کنه. سایز ناوگان رو ضرب کنید. تعداد ⁨Instance⁩ ضربدر سایز ⁨Pool⁩. برای ⁨Serverless⁩ و ناوگان شلوغ، از پراکسی‌هایی مثل ⁨PgBouncer⁩ و ⁨RDS Proxy⁩ استفاده کنید. و قبل از بزرگ کردن ⁨Pool⁩، ⁨Query⁩های کند رو درست کنید.

سؤال آخر برای کامنت‌ها. مجموع کانکشن ناوگان شما الان، نسبت به حد امن دیتابیس، چقدره؟ تا جلسه‌ی بعد.

</div>
-->
