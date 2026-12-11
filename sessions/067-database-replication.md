---
theme: default
title: Database Replication
info: |
  Database Replication — System Design Fundamentals, Session 67.
  A Persian-narrated educational video covering primary-replica architecture,
  log-based change streams, synchronous vs asynchronous replication,
  replication lag and stale reads, read-after-write consistency, read scaling,
  failover, split brain safeguards, multi-primary replication, replication vs
  backups and sharding, and a practical adoption checklist.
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
  ogTitle: Database Replication
  ogDescription: Primary-Replica · Sync vs Async · Lag · Failover · Split Brain
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 67</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Database<br><span style="color:#99f6e4">Replication</span></h1>
<div class="mt-3 text-base muted leading-snug">High Availability, Read Scalability, and Distributed Trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Primary-Replica</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Sync vs. Async</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Replication Lag</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Failover &amp; Split Brain</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="150" y="18" width="160" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="230" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Primary</text>
<text x="230" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">writes + change stream</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="230" :y1="88" :x2="87" :y2="130" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="230" :y1="88" :x2="230" :y2="130" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="230" :y1="88" :x2="373" :y2="130" color="#5eead4" :width="2.2" flow />
<rect x="28" y="130" width="118" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="87" y="172" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Replica 1</text>
<text x="87" y="196" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same data</text>
<rect x="171" y="130" width="118" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="230" y="172" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Replica 2</text>
<text x="230" y="196" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same data</text>
<rect x="314" y="130" width="118" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="373" y="172" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Replica 3</text>
<text x="373" y="196" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same data</text>
</g>
<text x="230" y="262" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">one dataset · multiple machines</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی شصت‌وهفتم. امروز می‌ریم سراغ ⁨Database Replication⁩. یعنی نگه داشتن نسخه‌های یکسان از داده روی چند سرور دیتابیس، و ⁨trade-off⁩هایی که برای دسترس‌پذیری و مقیاس خوندن می‌پذیریم.

خیلی از اپلیکیشن‌ها اول فقط روی یه دیتابیس منفرد اجرا می‌شن. این شروع ساده‌ایه. ولی وقتی ترافیک بالا می‌ره یا همون یه سرور از کار می‌افته، کل سیستم یا قطع می‌شه یا زیر فشار خوندن و نوشتن همزمان نفس‌کم میاره. سؤال جلسه اینه. چطور همون داده رو روی چند ماشین نگه داریم تا هم در برابر خرابی دوام بیاریم، هم بار خوندن رو پخش کنیم؟

حدود دوازده تا پونزده دقیقه مدل ⁨Primary-Replica⁩، فرق ⁨Sync⁩ و ⁨Async⁩، ⁨Replication Lag⁩، ⁨Failover⁩ و ⁨Split Brain⁩، و مرز رپلیکیشن با بکاپ و ⁨Sharding⁩ رو با هم مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · One Server</div>

# The Single Database Dilemma

<div class="sc-lead" style="font-size: 0.86rem">One machine holds all reads, all writes, and all risk.</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="18" width="140" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="56" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Clients</text>
</g>
<ScArrow :x1="190" :y1="40" :x2="270" :y2="40" color="#f4c14a" :width="2" flow />
<ScArrow :x1="190" :y1="60" :x2="270" :y2="60" color="#5eead4" :width="2" flow />
<text x="230" y="28" text-anchor="middle" fill="#fde68a" style="font-size: 11px">writes</text>
<text x="230" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">reads</text>
<g class="sc-in" style="--d:.14s">
<rect x="280" y="10" width="360" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Single Database Server</text>
<text x="460" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">CPU · RAM · Disk under shared load</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="700" y="22" width="180" height="56" rx="12" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="790" y="56" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Server failure</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.6rem">SPOF</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Server outage = total data unavailability</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.6rem">Resource contention</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">High read and write traffic compete for CPU, RAM, and Disk</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">How do we survive crashes and scale read throughput?</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو شروع کار، یه سرور دیتابیس عالیه. ساده، روشنه، و برای ترافیک پایین کافی. ولی وقتی سیستم بزرگ می‌شه دو چالش بزرگ ظاهر می‌شه.

اول ⁨Single Point of Failure⁩. اگه همون سرور کرش کنه یا از شبکه قطع بشه، دسترسی به داده عملاً از بین می‌ره. دوم رقابت منابع. کوئری‌های خوندن و نوشتن همزمان روی همون ⁨CPU⁩، حافظه و دیسک فشار میارن و عملکرد افت می‌کنه.

سؤال این جلسه از همین‌جا شروع می‌شه. چطور هم در برابر خرابی سرور دوام بیاریم، هم توان پردازش خوندن رو بالا ببریم؟

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition · Multiple Copies</div>

# Core Concept: Multiple Copies Across Multiple Machines

<div class="sc-lead" style="font-size: 0.86rem">Each server holds a <b>replica</b> of the same dataset.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="70" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="115" y="100" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">User</text>
<text x="115" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">change email</text>
</g>
<ScArrow :x1="190" :y1="105" :x2="270" :y2="105" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.12s">
<rect x="290" y="55" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="400" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Database Server</text>
<text x="400" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">UPDATE email</text>
</g>
<ScArrow :x1="510" :y1="95" :x2="600" :y2="55" color="#5eead4" :width="2" flow />
<ScArrow :x1="510" :y1="105" :x2="600" :y2="155" color="#5eead4" :width="2" flow />
<text x="550" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">send change</text>
<g class="sc-in" style="--d:.22s">
<rect x="600" y="20" width="280" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="740" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Replica 1</text>
<text x="740" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local copy updated</text>
<rect x="600" y="120" width="280" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="740" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Replica 2</text>
<text x="740" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local copy updated</text>
</g>
</svg>

<div class="sc-chips mt-2" style="justify-content:center; gap:0.5rem">
<span class="sc-chip teal" style="font-size: 0.72rem">Replica</span>
<span class="sc-chip gold" style="font-size: 0.72rem">Replication Stream</span>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Database Replication⁩ یعنی نسخه‌های یکسان از همون داده رو روی چند سرور مستقل نگه داریم. به هر نسخه ⁨Replica⁩ می‌گیم. هویت منطقی داده یکیه، فقط روی ماشین‌های جدا زندگی می‌کنه.

سناریوی ساده: کاربر ایمیلش رو عوض می‌کنه. یه سرور ⁨UPDATE⁩ رو اعمال می‌کنه، بعد همون تغییر رو برای بقیه‌ی رپلیکاها می‌فرسته تا کپی محلی‌شون رو به‌روز کنن. جریان این تغییرها رو معمولاً ⁨Replication Stream⁩ می‌نامیم.

نکته‌ی مهم: هدف کپی کردن «کل دیتابیس از صفر» تو هر نوشتن نیست. هدف هماهنگ نگه داشتن چند نسخه از یه مجموعه داده‌ست.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Roles · Leader and Followers</div>

# Primary (Leader) and Replica Model

<div class="sc-lead" style="font-size: 0.86rem">Writes stay centralized. Reads can be shared.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="70" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="100" y="106" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
</g>
<ScArrow :x1="160" :y1="85" :x2="250" :y2="85" color="#f4c14a" :width="2.2" flow />
<text x="205" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 11px">writes</text>
<ScArrow :x1="160" :y1="115" :x2="250" :y2="115" color="#5eead4" :width="2" dashed />
<text x="205" y="140" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">reads too</text>
<g class="sc-in" style="--d:.12s">
<rect x="270" y="50" width="200" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="370" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Primary</text>
<text x="370" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">INSERT · UPDATE · DELETE</text>
</g>
<ScArrow :x1="470" :y1="85" :x2="570" :y2="42" color="#5eead4" :width="2" flow />
<ScArrow :x1="470" :y1="100" :x2="570" :y2="100" color="#5eead4" :width="2" flow />
<ScArrow :x1="470" :y1="115" :x2="570" :y2="158" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.22s">
<rect x="570" y="18" width="310" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="725" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Replica 1 · apply + serve reads</text>
<rect x="570" y="76" width="310" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="725" y="106" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Replica 2 · apply + serve reads</text>
<rect x="570" y="134" width="310" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="725" y="164" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Replica 3 · apply + serve reads</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Primary (Leader)</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Exclusively handles all writes, then streams changes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Replicas (Followers)</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Apply the change stream locally; typically serve distributed reads</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

رایج‌ترین مدل، ⁨Primary-Replica⁩ یا ⁨Leader-Follower⁩ـه. سرور ⁨Primary⁩ به‌تنهایی همه‌ی نوشتن‌ها رو می‌پذیره. ⁨INSERT⁩، ⁨UPDATE⁩، ⁨DELETE⁩. این انحصار کمک می‌کنه چند نویسنده همزمان روی یه رکورد شاخه‌ی متضاد نسازن.

رپلیکاها جریان تغییرها رو از ⁨Primary⁩ می‌گیرن و روی ذخیره‌ی محلی‌شون اعمال می‌کنن. خوندن می‌تونه هنوز به ⁨Primary⁩ بره، ولی معمولاً بخشی از خوندن‌ها رو به رپلیکاها می‌دیم تا منابع ⁨Primary⁩ برای نوشتن آزادتر بمونه.

</div>
-->

---
layout: default
class: sc
section: Mechanism
---

<div class="sc-kicker">Mechanism · Change Streams</div>

# Log-Based Change Transmission

<div class="sc-lead" style="font-size: 0.86rem">Do not dump the whole database on every write.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="40" width="200" height="95" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="130" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Primary</text>
<text x="130" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">UPDATE order 42</text>
</g>
<ScArrow :x1="230" :y1="87" :x2="300" :y2="87" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="320" y="30" width="260" height="115" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="450" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Internal Change Log</text>
<text x="450" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">row changes · values · deletes</text>
<text x="450" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">physical or logical entries</text>
</g>
<ScArrow :x1="580" :y1="87" :x2="650" :y2="87" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.24s">
<rect x="670" y="40" width="220" height="95" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="780" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Replica</text>
<text x="780" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">replay locally</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Physical</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Low-level storage modifications are streamed</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.58rem">Logical</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Logical operation logs are streamed and applied</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سؤال فنی مهم: رپلیکیشن تو عمل چطور کار می‌کنه؟ معمولاً بعد از هر نوشتن کل دیتابیس رو دوباره کپی نمی‌کنیم. به‌جاش، سیستم تغییر رو تو یه ⁨Internal Change Log⁩ ثبت می‌کنه. تغییرهای ردیف، مقدارهای ویرایش‌شده، یا حذف‌ها.

بعد همون لاگ به رپلیکاها استریم می‌شه تا به‌صورت محلی بازپخش یا ⁨Replay⁩ بشن. بسته به سیستم، ممکنه تغییرهای سطح پایین ذخیره‌سازی فیزیکی منتقل بشن، یا لاگ عملیات منطقی. پیام اصلی یکیه. انتقال دلتا، نه کپی کامل پایگاه تو هر ⁨Write⁩.

</div>
-->

---
layout: default
class: sc
section: Motivations
---

<div class="sc-kicker">Why · Three Pillars</div>

# Why Implement Replication?

<div class="sc-lead" style="font-size: 0.86rem">Not merely for backups — for live operational goals.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.58rem">1 · Availability</div>
<svg viewBox="0 0 280 70" class="sc-svg mt-2">
<rect x="20" y="15" width="90" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="65" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Primary ↓</text>
<ScArrow :x1="120" :y1="35" :x2="150" :y2="35" color="#34d399" :width="2" flow />
<rect x="170" y="15" width="90" height="40" rx="8" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
<text x="215" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Standby</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.35">A standby replica can take over if the active server fails</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">2 · Read Scalability</div>
<svg viewBox="0 0 280 70" class="sc-svg mt-2">
<rect x="20" y="20" width="50" height="30" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="45" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 10px">W</text>
<rect x="100" y="10" width="45" height="50" rx="6" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<rect x="155" y="10" width="45" height="50" rx="6" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<rect x="210" y="10" width="45" height="50" rx="6" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.35">Offload read queries from one node to many read nodes</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">3 · Geographic Distribution</div>
<svg viewBox="0 0 280 70" class="sc-svg mt-2">
<circle cx="60" cy="35" r="18" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
<text x="60" y="39" text-anchor="middle" fill="#bae6fd" style="font-size: 10px">US</text>
<circle cx="140" cy="35" r="18" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<text x="140" y="39" text-anchor="middle" fill="#99f6e4" style="font-size: 10px">EU</text>
<circle cx="220" cy="35" r="18" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<text x="220" y="39" text-anchor="middle" fill="#fde68a" style="font-size: 10px">APAC</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.35">Place replicas near regional users to cut read latency</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه انگیزه‌ی اصلی رپلیکیشن رو از هم جدا کنید. اول ⁨Availability⁩. اگه سرور فعال خراب بشه، یه رپلیکای آماده می‌تونه جایگزین بشه تا سیستم زنده بمونه.

دوم ⁨Read Scalability⁩. بار خوندن رو از یه نود به چند نود خوندن منتقل می‌کنیم. سوم توزیع جغرافیایی. رپلیکا رو نزدیک کاربرهای هر منطقه می‌ذاریم تا تأخیر خوندن شبکه کمتر بشه.

پس رپلیکیشن فقط «نسخه‌ی پشتیبان» نیست. ابزاری عملیاتیه برای دسترس‌پذیری لحظه‌ای، مقیاس خوندن، و کم کردن ⁨Latency⁩ منطقه‌ای.

</div>
-->

---
layout: default
class: sc
section: Sync
---

<div class="sc-kicker">Sync · Safety First</div>

# Synchronous Replication Workflow

<div class="sc-lead" style="font-size: 0.84rem">Primary waits for replica confirmation before answering the client.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<text x="80" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Client</text>
<text x="320" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Primary</text>
<text x="620" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Replica</text>
<line x1="80" y1="40" x2="80" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="320" y1="40" x2="320" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="620" y1="40" x2="620" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<g class="sc-in" style="--d:.05s">
<ScArrow :x1="90" :y1="55" :x2="300" :y2="55" color="#f4c14a" :width="2" flow />
<text x="195" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 11px">1. write</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="330" :y1="85" :x2="600" :y2="85" color="#5eead4" :width="2" flow />
<text x="465" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">2. forward update</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="600" :y1="115" :x2="330" :y2="115" color="#34d399" :width="2" flow />
<text x="465" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">3. confirm stored</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="300" :y1="145" :x2="90" :y2="145" color="#7dd3fc" :width="2" flow />
<text x="195" y="138" text-anchor="middle" fill="#bae6fd" style="font-size: 11px">4. success</text>
</g>
<rect x="700" y="70" width="190" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="795" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Blocking wait</text>
<text x="795" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">until replica ACKs</text>
</svg>

<div v-click class="sc-card good mt-1" style="padding: 0.45rem 0.85rem; text-align:center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Benefit: zero data loss if Primary crashes right after acknowledgment</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو ⁨Synchronous Replication⁩ ترتیب کار اینه. کلاینت نوشتن رو به ⁨Primary⁩ می‌فرسته. ⁨Primary⁩ محلی می‌نویسه و آپدیت رو برای رپلیکا می‌فرسته. بعد صبر می‌کنه تا رپلیکا ذخیره رو تأیید کنه. تازه بعد از اون به کلاینت موفقیت رو برمی‌گردونه.

این انتظار هزینه داره، ولی مزیت بزرگی می‌سازه. اگه بلافاصله بعد از پاسخ موفقیت، ⁨Primary⁩ کرش کنه، تغییر قبلاً روی حداقل یه رپلیکا ثبت شده و از دست نمی‌ره. یعنی دوام داده یا ⁨Durability⁩ قوی‌تره.

</div>
-->

---
layout: default
class: sc
section: Sync
---

<div class="sc-kicker">Sync · Hidden Costs</div>

# Trade-offs of Synchronous Replication

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Write latency</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height:1.4">Every write depends on network round-trip time (RTT) to the replica</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Fragile availability</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height:1.4">If the designated replica is slow or down, writes fail or hang — even when Primary is healthy</div>
</div>
<div v-click class="sc-card" style="padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Geographic sensitivity</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height:1.4">Cross-region synchronous links multiply latency</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
<g class="sc-in" style="--d:.05s">
<rect x="80" y="25" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="180" y="66" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Healthy Primary</text>
</g>
<ScArrow :x1="280" :y1="60" :x2="420" :y2="60" color="#fb7185" dashed />
<circle cx="350" cy="60" r="16" fill="#1a1118" stroke="#fb7185" stroke-width="2" />
<ScArrow :points="[[344,54],[356,66],[356,54],[344,66]]" color="#fb7185" />
<g class="sc-in" style="--d:.14s">
<rect x="430" y="25" width="200" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="530" y="66" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Replica unavailable</text>
</g>
<ScArrow :x1="630" :y1="60" :x2="720" :y2="60" color="#fb7185" :width="2" />
<g class="sc-in" style="--d:.22s">
<rect x="730" y="30" width="150" height="60" rx="12" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="805" y="66" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Write rejected</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی سینکرونوس رو روشن ببینید. هر نوشتن به زمان رفت‌وبرگشت شبکه تا رپلیکا وابسته می‌شه. پس ⁨Write Latency⁩ بالاتر می‌ره. اگه لینک بین‌قاره‌ای باشه، این تأخیر چند برابر حس می‌شه.

خطر بزرگ‌تر روی دسترس‌پذیری نوشتنه. اگه رپلیکای لازم کند یا داون باشه، نوشتن ممکنه بلاک یا ناموفق بشه. حتی وقتی خود ⁨Primary⁩ هنوز سالمه. پس ایمنی بیشتر دوام داده، در ازای حساسیت بیشتر به شبکه و سلامت رپلیکا میاد.

</div>
-->

---
layout: default
class: sc
section: Async
---

<div class="sc-kicker">Async · High Performance</div>

# Asynchronous Replication Workflow

<div class="sc-lead" style="font-size: 0.84rem">Primary answers immediately; replicas catch up shortly after.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<text x="80" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Client</text>
<text x="320" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Primary</text>
<text x="620" y="28" fill="#93a6bd" style="font-size: 12px" font-weight="700">Replica</text>
<line x1="80" y1="40" x2="80" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="320" y1="40" x2="320" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="620" y1="40" x2="620" y2="180" stroke="#2a3f5c" stroke-width="1.5" />
<g class="sc-in" style="--d:.05s">
<ScArrow :x1="90" :y1="55" :x2="300" :y2="55" color="#f4c14a" :width="2" flow />
<text x="195" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 11px">1. write</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="300" :y1="90" :x2="90" :y2="90" color="#7dd3fc" :width="2" flow />
<text x="195" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 11px">2. success now</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="330" :y1="140" :x2="600" :y2="140" color="#5eead4" :width="2" dashed />
<text x="465" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">3. stream later (background)</text>
</g>
<rect x="700" y="70" width="190" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="795" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">No replica wait</text>
<text x="795" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">minimal write latency</text>
</svg>

<div v-click class="sc-card good mt-1" style="padding: 0.45rem 0.85rem; text-align:center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Benefit: client does not wait for secondary network hops</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو ⁨Asynchronous Replication⁩ مسیر فرق می‌کنه. کلاینت به ⁨Primary⁩ می‌نویسه. ⁨Primary⁩ روی دیسک محلی ⁨Commit⁩ می‌کنه و فوراً موفقیت رو برمی‌گردونه. ارسال تغییر به رپلیکا کمی بعد، تو پس‌زمینه، انجام می‌شه.

نتیجه برای پرفورمنس واضحه. تأخیر نوشتن عمدتاً به کار محلی بستگی داره، نه به ⁨hop⁩ شبکه‌ی دوم. کلاینت برای تأیید رپلیکا معطل نمی‌مونه. و همین، سرعت ظاهری سیستم رو بالا می‌بره.

</div>
-->

---
layout: default
class: sc
section: Async
---

<div class="sc-kicker">Async · Durability Risk</div>

# Durability Trade-off in Asynchronous Mode

<div class="sc-lead" style="font-size: 0.84rem">Acknowledged success can still race ahead of the replicas.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="40" width="180" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="130" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
<text x="130" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">got Success</text>
</g>
<ScArrow :x1="220" :y1="75" :x2="300" :y2="75" color="#7dd3fc" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="310" y="30" width="220" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="420" y="65" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Primary crashes</text>
<text x="420" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">before stream arrives</text>
</g>
<ScArrow :x1="530" :y1="75" :x2="610" :y2="75" color="#fb7185" :width="2" dashed />
<g class="sc-in" style="--d:.22s">
<rect x="620" y="40" width="260" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="750" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Latest writes lost</text>
<text x="750" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">replicas never received them</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Failure window</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Success → Primary fails → recent acknowledged writes disappear on failover</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Write availability</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">If a replica is down, the primary keeps accepting writes</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

ریسک اصلی حالت ⁨Asynchronous⁩ همین پنجره‌ی زمانیه. کلاینت ⁨Success⁩ گرفته، ولی تغییر هنوز به رپلیکا نرسیده. اگه تو همین فاصله ⁨Primary⁩ از کار بیفته، آخرین نوشتن‌های تأییدشده ممکنه برای همیشه از دست برن.

در عوض، دسترس‌پذیری نوشتن بالا می‌مونه. اگه یه رپلیکا داون باشه، ⁨Primary⁩ همچنان نوشتن می‌پذیره. پس معامله روشنه. تأخیر کمتر و ادامه‌ی نوشتن، در برابر احتمال از دست رفتن داده‌ی تازه.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Compare · Sync vs Async</div>

# Synchronous vs. Asynchronous

<div class="sc-chips mb-2" style="gap:0.4rem">
<span class="sc-chip good" style="font-size: 0.68rem">Safe</span>
<span class="sc-chip" style="font-size: 0.68rem; border-color: rgba(244,193,74,0.5); color:#fde68a">High latency</span>
<span class="sc-chip teal" style="font-size: 0.68rem">Fast</span>
<span class="sc-chip" style="font-size: 0.68rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Low latency</span>
</div>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th>Metric</th>
<th style="color:#a7f3d0">Synchronous</th>
<th style="color:#99f6e4">Asynchronous</th>
</tr>
</thead>
<tbody>
<tr>
<td>Client response</td>
<td style="color:#a7f3d0">After replica confirms</td>
<td style="color:#99f6e4">Immediately after local write</td>
</tr>
<tr>
<td>Write latency</td>
<td style="color:#fecaca">Higher (network bound)</td>
<td style="color:#a7f3d0">Lower (local disk bound)</td>
</tr>
<tr>
<td>Primary failure</td>
<td style="color:#a7f3d0">Change preserved on replica</td>
<td style="color:#fecaca">Recent changes may be lost</td>
</tr>
<tr>
<td>Replica failure</td>
<td style="color:#fecaca">Writes may block or fail</td>
<td style="color:#a7f3d0">Writes continue uninterrupted</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

حالا دو مدل رو کنار هم بذارید. تو ⁨Synchronous⁩ کلاینت بعد از تأیید رپلیکا جواب می‌گیره. تأخیر نوشتن بالاتره، ولی بعد از خرابی ⁨Primary⁩ تغییر روی رپلیکا حفظ شده. اگه رپلیکا از کار بیفته، نوشتن ممکنه متوقف بشه.

تو ⁨Asynchronous⁩ پاسخ فوریه و تأخیر کمتر. ولی با خرابی ⁨Primary⁩ ممکنه آخرین تغییرها از دست برن، در حالی که اگه رپلیکا داون باشه نوشتن ادامه پیدا می‌کنه. جادویی در کار نیست. یا ⁨Durability⁩ قوی‌تر می‌خواید، یا ⁨Latency⁩ و ادامه‌ی نوشتن. انتخاب به نوع داده و نیاز بیزنس بستگی داره.

</div>
-->

---
layout: default
class: sc
section: Lag
---

<div class="sc-kicker">Lag · Temporal Gap</div>

# Replication Lag: The Temporal Gap

<div class="sc-lead" style="font-size: 0.86rem">In asynchronous setups, replicas trail slightly behind the primary.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="30" width="340" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="230" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Primary timeline</text>
<text x="230" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" class="sc-mono">T + 50ms</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="520" y="30" width="340" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="690" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Replica timeline</text>
<text x="690" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" class="sc-mono">T + 0ms</text>
</g>
<ScArrow :x1="400" :y1="75" :x2="520" :y2="75" color="#fb7185" />
<text x="460" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Lag</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Normal</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">A few milliseconds — nearly imperceptible</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Degraded</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Write bursts, slow networks, or resource exhaustion stretch lag into seconds or minutes</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Replication Lag⁩ یعنی شکاف زمانی بین وضعیت ⁨Primary⁩ و رپلیکا. داده روی رپلیکا لزوماً «خراب» نیست. فقط هنوز آپدیت نشده و تو صف اعماله.

تو حالت عادی این تأخیر چند میلی‌ثانیه‌ست و تقریباً حس نمی‌شه. ولی با فوران نوشتن، شبکه‌ی کند، یا اشباع منابع، شکاف می‌تونه به ثانیه یا حتی دقیقه برسه. هرچه این فاصله بزرگ‌تر بشه، احتمال خوندن وضعیت کهنه بیشتر می‌شه. موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Lag
---

<div class="sc-kicker">UX · Stale Reads</div>

# User Experience Anomaly: Stale Reads

<div class="sc-lead" style="font-size: 0.84rem">A successful write can still look like a failed update.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-list" style="gap: 0.28rem">
<div v-click class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">1. User updates profile picture → Primary confirms success</div>
<div v-click class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">2. User immediately refreshes the profile page</div>
<div v-click class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">3. Read routes to a Replica that has not received the update</div>
<div v-click class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.6rem !important; font-size: 0.78rem">4. User sees the old picture and assumes the update failed</div>
</div>
<svg viewBox="0 0 420 210" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="80" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">User</text>
</g>
<ScArrow :x1="140" :y1="40" :x2="200" :y2="40" color="#f4c14a" :width="2" />
<rect x="200" y="15" width="180" height="60" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="290" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Primary · new pic</text>
<text x="290" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">Success</text>
<ScArrow :x1="80" :y1="70" :x2="310" :y2="95" color="#5eead4" :width="2" flow />
<rect x="220" y="95" width="180" height="60" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="310" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Replica · old pic</text>
<text x="310" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stale read</text>
<text x="210" y="190" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Looks broken to the user</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

این همون باگ تجربه‌ی کاربری ناشی از ⁨Replication Lag⁩ـه. کاربر آواتار یا نام کاربری رو عوض می‌کنه، ⁨Primary⁩ موفقیت رو تأیید می‌کنه، و کاربر فوراً صفحه رو رفرش می‌کنه.

اگه خوندن بعدی به رپلیکایی بره که هنوز آپدیت رو نگرفته، تصویر قبلی برمی‌گرده. داده روی ⁨Primary⁩ درسته، ولی کاربر فکر می‌کنه ذخیره شکست خورده. لحظه‌ی ⁨Read-after-write⁩ دقیقاً جاییه که لگ خودش رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency · Read-After-Write</div>

# Read-After-Write Consistency Strategies

<div class="sc-lead" style="font-size: 0.84rem">Hide lag for users who just wrote.</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="160" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">User read</text>
</g>
<ScArrow :x1="200" :y1="55" :x2="270" :y2="55" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="270" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="370" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Wrote recently?</text>
<text x="370" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">decision gate</text>
</g>
<ScArrow :x1="470" :y1="40" :x2="540" :y2="40" color="#f4c14a" :width="2" />
<ScArrow :x1="470" :y1="70" :x2="540" :y2="70" color="#5eead4" :width="2" />
<text x="505" y="30" fill="#fde68a" style="font-size: 11px">Yes</text>
<text x="505" y="90" fill="#99f6e4" style="font-size: 11px">No</text>
<g class="sc-in" style="--d:.2s">
<rect x="550" y="10" width="150" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="625" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Primary</text>
<rect x="550" y="65" width="150" height="45" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="625" y="93" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replica pool</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Strategy A · User routing</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height:1.4">Send recent writers' reads temporarily to Primary; switch back once the expected lag window elapses</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Strategy B · Progress tracking</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height:1.4">Track transaction version or log position; query only replicas known to hold the user's latest update</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای ⁨Stale Read⁩ دو استراتژی رایج تو منبع مطرح شده. اول، مسیریابی کاربرمحور. تا وقتی پنجره‌ی مورد انتظار لگ تموم نشده، خوندن‌های همون کاربری که تازه نوشته رو موقتاً به خود ⁨Primary⁩ بفرستید. بعد دوباره به استخر رپلیکا برگردید.

دوم، ردیابی پیشرفت رپلیکا. نسخه‌ی تراکنش یا موقعیت لاگ رو دنبال کنید و فقط از رپلیکاهایی بخونید که تأیید شده آپدیت همون کاربر رو دارن. هر دو هدف یکیه. ⁨Read-After-Write Consistency⁩. بدون اینکه همه‌ی خوندن‌ها برای همیشه روی ⁨Primary⁩ قفل بشن.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scale · Read-Heavy Workloads</div>

# Scaling Read-Heavy Workloads

<div class="sc-lead" style="font-size: 0.84rem">Workload: <b>1,000 writes/sec</b> vs. <b>50,000 reads/sec</b></div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="55" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="115" y="95" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Application</text>
</g>
<ScArrow :x1="190" :y1="75" :x2="280" :y2="55" color="#f4c14a" :width="2.2" flow />
<g class="sc-in" style="--d:.12s">
<rect x="280" y="30" width="200" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="380" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Primary · 1,000 w/s</text>
</g>
<ScArrow :x1="380" :y1="80" :x2="140" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="380" :y1="80" :x2="300" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="380" :y1="80" :x2="460" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="380" :y1="80" :x2="620" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="380" :y1="80" :x2="780" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="190" :y1="105" :x2="140" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="190" :y1="105" :x2="300" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="190" :y1="105" :x2="460" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="190" :y1="105" :x2="620" :y2="125" color="#5eead4" :width="2" flow />
<ScArrow :x1="190" :y1="105" :x2="780" :y2="125" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.22s">
<rect x="80" y="125" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="140" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">~10k r/s</text>
<rect x="240" y="125" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="300" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">~10k r/s</text>
<rect x="400" y="125" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="460" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">~10k r/s</text>
<rect x="560" y="125" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="620" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">~10k r/s</text>
<rect x="720" y="125" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="780" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">~10k r/s</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align:center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700">Critical caveat: read replicas do NOT scale write throughput</div>
</div>
<!--
<div dir="rtl" lang="fa">

الگوی ترافیک ⁨Read-heavy⁩ رو با عددهای منبع ببینید. هزار نوشتن در ثانیه در برابر پنجاه‌هزار خوندن در ثانیه. ⁨Primary⁩ همون هزار نوشتن رو نگه می‌داره. پنج رپلیکای خوندن، پنجاه‌هزار خوندن رو تقریباً هر کدوم حدود ده‌هزار تا تقسیم می‌کنن.

نکته‌ی حیاتی: رپلیکاها ظرفیت نوشتن رو خودکار بالا نمی‌برن. همه‌ی ⁨Write⁩ها همچنان روی شانه‌ی ⁨Primary⁩ می‌مونن. رپلیکیشن برای مقیاس خوندنه، نه جادوی مقیاس نوشتن.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Failover · Restore Writes</div>

# Failover: Restoring System Write Capability

<div class="sc-lead" style="font-size: 0.84rem">Automated by orchestrators — or handled manually.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-list" style="gap: 0.3rem">
<div v-click class="item" style="padding: 0.38rem 0.55rem 0.38rem 1.6rem !important; font-size: 0.8rem">1. Detection — primary is unresponsive</div>
<div v-click class="item" style="padding: 0.38rem 0.55rem 0.38rem 1.6rem !important; font-size: 0.8rem">2. Selection — healthy replica with the latest log state</div>
<div v-click class="item" style="padding: 0.38rem 0.55rem 0.38rem 1.6rem !important; font-size: 0.8rem">3. Promotion — chosen replica becomes the new primary</div>
<div v-click class="item" style="padding: 0.38rem 0.55rem 0.38rem 1.6rem !important; font-size: 0.8rem">4. Redirection — write traffic moves to the new primary</div>
</div>
<svg viewBox="0 0 420 200" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="130" y="8" width="160" height="36" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="210" y="31" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Detect</text>
</g>
<ScArrow :x1="210" :y1="44" :x2="210" :y2="56" color="#94a3b8" :width="2" />
<rect x="130" y="56" width="160" height="36" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="210" y="79" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Select</text>
<ScArrow :x1="210" :y1="92" :x2="210" :y2="104" color="#94a3b8" :width="2" />
<rect x="130" y="104" width="160" height="36" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="210" y="127" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Promote</text>
<ScArrow :x1="210" :y1="140" :x2="210" :y2="152" color="#94a3b8" :width="2" />
<rect x="130" y="152" width="160" height="36" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="210" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Redirect</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Failover⁩ فرآینديه که وقتی ⁨Primary⁩ از کار می‌افته، قابلیت نوشتن سیستم رو برمی‌گردونه. چهار مرحله‌ی اصلی. تشخیص اینکه ⁨Primary⁩ پاسخگو نیست. انتخاب رپلیکای سالم، ترجیحاً با تازه‌ترین وضعیت لاگ. ترفیع همون رپلیکا به ⁨Primary⁩ جدید. و هدایت ترافیک نوشتن اپلیکیشن به سرور جدید.

این کار می‌تونه خودکار با ⁨Orchestrator⁩ها باشه یا دستی انجام بشه. چالش‌های بعدی جلسه دقیقاً از همین‌جا شروع می‌شن. مطمئن شدن از مرگ واقعی ⁨Primary⁩، انتخاب درست‌ترین رپلیکا، و جلوگیری از چند ⁨Primary⁩ همزمان.

</div>
-->

---
layout: default
class: sc
section: Split Brain
---

<div class="sc-kicker">Danger · Two Writers</div>

# Split Brain: Two Primaries at Once

<div class="sc-lead" style="font-size: 0.84rem">Network partition · old Primary still alive · replica promotes itself.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="20" width="360" height="160" rx="16" fill="rgba(16,27,43,0.55)" stroke="#f4c14a" stroke-width="1.8" />
<text x="210" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Side A</text>
<rect x="60" y="70" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="100" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Clients A</text>
<rect x="220" y="70" width="140" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="290" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Old Primary</text>
<text x="290" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">still accepting writes</text>
</g>
<!-- partition -->
<ScArrow :x1="460" :y1="20" :x2="460" :y2="180" color="#fb7185" :width="3" dashed />
<text x="460" y="198" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">NETWORK PARTITION</text>
<g class="sc-in" style="--d:.16s">
<rect x="530" y="20" width="360" height="160" rx="16" fill="rgba(16,27,43,0.55)" stroke="#5eead4" stroke-width="1.8" />
<text x="710" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Side B</text>
<rect x="560" y="70" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="620" y="100" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Clients B</text>
<rect x="710" y="70" width="150" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="785" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">New Primary</text>
<text x="785" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">promoted replica</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align:center">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Two divergent histories — reconciling conflicting writes is extremely difficult</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Split Brain⁩ سناریوی کابوس‌وار ⁨Failover⁩ـه. شبکه قطع می‌شه. رپلیکاها فکر می‌کنن ⁨Primary⁩ مرده، در حالی که سرور قدیمی هنوز زنده‌ست و فقط از دید اونا دور مونده. یه رپلیکا خودش رو ترفیع می‌ده.

حالا دو ⁨Primary⁩ همزمان داریم. بعضی کلاینت‌ها به قدیمی می‌نویسن، بعضی به جدید. دو تاریخچه‌ی واگرا ساخته می‌شه و حل تعارض این شاخه‌ها خیلی سخته. برای همین تشخیص «واقعاً داون بودن» و تضمین تک‌نویسنده بودن، حیاتیه.

</div>
-->

---
layout: default
class: sc
section: Split Brain
---

<div class="sc-kicker">Safeguards · One Writer</div>

# Safeguards Against Split Brain

<div class="sc-lead" style="font-size: 0.84rem">Core rule: guarantee only <b>ONE</b> authoritative writer at any instant.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="flex flex-col gap-2">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Quorum rules</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Majority agreement required before promotion decisions</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Leader election &amp; consensus</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Structured voting mechanisms for choosing a leader</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Fencing (STONITH)</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Isolate or revoke the old primary's authority</div>
</div>
</div>
<svg viewBox="0 0 420 220" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<circle cx="90" cy="60" r="28" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" />
<circle cx="170" cy="60" r="28" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" />
<circle cx="250" cy="60" r="28" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" />
<circle cx="130" cy="130" r="28" fill="rgba(148,163,184,0.12)" stroke="#64748b" stroke-width="2" />
<circle cx="210" cy="130" r="28" fill="rgba(148,163,184,0.12)" stroke="#64748b" stroke-width="2" />
<text x="170" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">3 of 5 · quorum</text>
</g>
<rect x="300" y="40" width="100" height="120" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="350" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Fence</text>
<text x="350" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">old</text>
<text x="350" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">primary</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

برای جلوگیری از ⁨Split Brain⁩ چند سازوکار پیشگیرانه مطرح می‌شه. ⁨Quorum⁩ یعنی قبل از تصمیم ترفیع، اکثریت خوشه باید موافق باشن. مثلاً سه از پنج. ⁨Leader Election⁩ و پروتکل‌های اجماع، رأی‌گیری ساخت‌یافته برای انتخاب لیدر فراهم می‌کنن.

⁨Fencing⁩، گاهی با نام ⁨STONITH⁩، قدرت نوشتن ⁨Primary⁩ قدیمی رو صریح قطع یا باطل می‌کنه تا اگه هنوز زنده بود، نتونه به پذیرش نوشتن ادامه بده. قانون مرکزی ساده‌ست. تو هر لحظه فقط یه نویسنده‌ی معتبر وجود داشته باشه.

</div>
-->

---
layout: default
class: sc
section: Multi-Primary
---

<div class="sc-kicker">Multi-Leader · Regional Writes</div>

# Multi-Primary Replication

<div class="sc-lead" style="font-size: 0.84rem">Multiple servers across regions accept writes.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="20" width="320" height="120" rx="16" fill="rgba(16,27,43,0.55)" stroke="#f4c14a" stroke-width="1.8" />
<text x="220" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">US Primary</text>
<text x="220" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">US users write locally</text>
<text x="220" y="108" text-anchor="middle" fill="#bae6fd" style="font-size: 12px">low write latency</text>
</g>
<ScArrow :x1="390" :y1="70" :x2="530" :y2="70" color="#5eead4" />
<ScArrow :x1="530" :y1="90" :x2="390" :y2="90" color="#7dd3fc" />
<text x="460" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">cross-replicate</text>
<text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">conflict resolution</text>
<g class="sc-in" style="--d:.16s">
<rect x="540" y="20" width="320" height="120" rx="16" fill="rgba(16,27,43,0.55)" stroke="#5eead4" stroke-width="1.8" />
<text x="700" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">EU Primary</text>
<text x="700" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">EU users write locally</text>
<text x="700" y="108" text-anchor="middle" fill="#bae6fd" style="font-size: 12px">low write latency</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Advantage</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Low-latency local writes across geographic boundaries</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Challenge</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Concurrent updates to the same record need conflict detection and resolution</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو ⁨Multi-Primary⁩ یا ⁨Multi-Leader⁩ چند سرور تو مناطق مختلف همزمان نوشتن می‌پذیرن. مثال منبع: کاربرهای آمریکا به ⁨Primary⁩ آمریکا می‌نویسن، کاربرهای اروپا به ⁨Primary⁩ اروپا. و نودها بین خود ⁨Cross-replicate⁩ می‌کنن تا داده هم‌گرا بشه.

مزیت، تأخیر کم نوشتن محلیه. بهایش پیچیدگیه. اگه دو کاربر تو دو نقطه یه رکورد رو همزمان ویرایش کنن، تعارض به‌وجود میاد و باید الگوریتم تشخیص و حل تعارض داشته باشید. سرعت نوشتن منطقه‌ای ارزون نیست.

</div>
-->

---
layout: default
class: sc
section: Backups
---

<div class="sc-kicker">Myth · Not a Backup</div>

# Replication vs. Backups

<div class="sc-lead" style="font-size: 0.84rem">Bad changes replicate as fast as good ones.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="220" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="150" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800" class="sc-mono">DROP TABLE users</text>
<text x="150" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">on Primary</text>
</g>
<ScArrow :x1="260" :y1="65" :x2="495" :y2="35" color="#fb7185" :width="2" flow />
<ScArrow :x1="260" :y1="65" :x2="495" :y2="85" color="#fb7185" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="430" y="15" width="130" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="495" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Replica 1</text>
<rect x="430" y="65" width="130" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="495" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Replica 2</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="620" y="25" width="260" height="80" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="750" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Timestamped backup</text>
<text x="750" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">isolated historical snapshot</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Replication protects</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Physical hardware and server node failures</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Backups protect</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Human error, bugs, corruption, and previous versions of data</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.4rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Production rule: high availability needs BOTH</div>
</div>
<!--
<div dir="rtl" lang="fa">

اشتباه رایج: رپلیکیشن رو جایگزین بکاپ دونستن. اگه کسی اشتباهاً جدولی رو حذف کنه، یا اسکریپت خراب داده رو فاسد کنه، همون تغییر مخرب فوراً به همه‌ی رپلیکاها می‌رسه. رپلیکیشن از خرابی سخت‌افزار و نود سرور محافظت می‌کنه.

بکاپ از خطای انسانی، باگ، فساد داده، و نسخه‌های تاریخی محافظت می‌کنه. قانون عملیاتی ساده‌ست. برای دسترس‌پذیری واقعی، هم رپلیکیشن لازمه هم بکاپ. نه یکی به‌جای اون یکی.

</div>
-->

---
layout: default
class: sc
section: Sharding
---

<div class="sc-kicker">Boundaries · Copy vs Slice</div>

# Replication vs. Sharding: Clear Separation

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Replication</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="20" y="20" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="65" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="65" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M users</text>
<rect x="135" y="20" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="180" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="180" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M users</text>
<rect x="250" y="20" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="295" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="295" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M users</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.4">Every server holds ALL the data → scales reads and availability</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem">Sharding</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="40" y="20" width="120" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="100" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 1</text>
<text x="100" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">A–M</text>
<rect x="200" y="20" width="120" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="260" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 2</text>
<text x="260" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">N–Z</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height:1.4">Each server holds a SUBSET → scales storage and writes</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Hybrid: shards spread slices · each shard replicates for high availability</div>
</div>
<!--
<div dir="rtl" lang="fa">

مرز رو دقیق بکشید. رپلیکیشن یعنی همه‌ی داده روی هر سرور کپی می‌شه. مثلاً صد میلیون کاربر روی هر ماشین. و هدفش دسترس‌پذیری و مقیاس خوندنه.

⁨Sharding⁩ یعنی هر سرور فقط زیرمجموعه‌ای از داده رو داره. مثلاً شارد یک ⁨A⁩ تا ⁨M⁩ و شارد دو ⁨N⁩ تا ⁨Z⁩. و هدفش مقیاس ذخیره‌سازی و نوشتنه. سیستم‌های بزرگ اغلب هر دو رو ترکیب می‌کنن. داده رو شارد می‌کنن و داخل هر شارد برای دسترس‌پذیری رپلیکا می‌سازن.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Checklist · When to Adopt</div>

# When Should You Adopt Replication?

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Consider yes when</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">High availability required — cannot tolerate single-server downtime</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">Workload is heavily read-dominated</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.76rem">Users are geographically dispersed and need low read latency</div>
</div>
</div>
<div class="flex flex-col gap-2">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Trade-off warning</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height:1.4">Adds operational complexity: lag management, failover logic, and connection routing</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Keep it simple</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height:1.4">Small dataset, low traffic, or non-critical SLA? A single well-tuned instance is enough</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چک‌لیست تصمیم. اگه قطعی یه سرور قابل تحمل نیست، اگه بار به‌شدت خوندن‌محوره، یا اگه کاربرهای پراکنده‌ی جغرافیایی به تأخیر کم خوندن نیاز دارن، رپلیکیشن ارزش بررسی داره.

ولی پیچیدگی عملیاتی رو دست‌کم نگیرید. مدیریت لگ، منطق ⁨Failover⁩، و مسیریابی اتصال. اگه داده کوچیک، ترافیک پایین، و ⁨SLA⁩ غیربحرانیه، یه اینستنس خوب‌تنظیم‌شده، همراه بکاپ منظم، ساده‌تر و ارزون‌تر از رپلیکیشن زودهنگامه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Executive Summary & Architectural Takeaway

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:800">Primary writes · Replicas read &amp; standby</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Centralized writes; shared reads and failover capacity</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:800">Sync durability · Async throughput</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Pick the latency vs. data-loss trade-off deliberately</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:800">Watch lag · Guard failover</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Stale reads and Split Brain are the operational dragons</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:800">Not backup · Not sharding</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Complement both; do not confuse the jobs</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<rect x="20" y="15" width="140" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="160" :y1="35" :x2="210" :y2="35" color="#94a3b8" :width="2" />
<rect x="210" y="15" width="140" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="280" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Primary</text>
<ScArrow :x1="350" :y1="35" :x2="400" :y2="35" color="#94a3b8" :width="2" />
<rect x="400" y="15" width="160" height="40" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="480" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Sync / Async</text>
<ScArrow :x1="560" :y1="35" :x2="610" :y2="35" color="#94a3b8" :width="2" />
<rect x="610" y="15" width="140" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="680" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replicas</text>
<ScArrow :x1="750" :y1="35" :x2="800" :y2="35" color="#94a3b8" :width="2" />
<rect x="800" y="15" width="100" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="850" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Guards</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.55rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700">In your system, would you prioritize zero-data-loss durability or ultra-fast write throughput?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی جلسه. ⁨Primary⁩ نوشتن رو می‌گیره. رپلیکاها خوندن و آماده‌باش رو. ⁨Synchronous⁩ دوام داده رو قوی می‌کنه. ⁨Asynchronous⁩ توان عملیاتی نوشتن رو. مراقب ⁨Replication Lag⁩ باشید و تو ⁨Failover⁩ از ⁨Split Brain⁩ محافظت کنید. رپلیکیشن بکاپ نیست و ⁨Sharding⁩ هم نیست. هر کدوم شغل خودش رو داره.

سؤال پایانی برای کامنت‌ها: تو سیستم شما اولویت با دوام بدون از دست رفتن داده‌ست، یا با نوشتن فوق‌سریع؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
