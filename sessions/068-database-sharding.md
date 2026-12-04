---
theme: default
title: Database Sharding
info: |
  Database Sharding — System Design Fundamentals, Session 68.
  A Persian-narrated educational video covering horizontal partitioning across
  independent database instances, sharding vs replication, shard key design,
  range/hash/directory strategies, query routing and scatter-gather, cross-shard
  aggregations and pagination, cross-shard transactions and data locality,
  hot shards, resharding and consistent hashing, failure isolation, operational
  complexity, and when to shard after exhausting simpler scaling options.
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
  ogTitle: Database Sharding
  ogDescription: Horizontal Scaling · Shard Keys · Routing · Resharding
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 68</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Database<br><span style="color:#99f6e4">Sharding</span></h1>
<div class="mt-3 text-base muted leading-snug">Horizontal Scaling, Shard Keys, and Distributed Data Trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Horizontal Partitioning</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Routing Layer</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Cross-Shard Queries</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Resharding</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="150" y="12" width="160" height="56" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.8" />
<text x="230" y="36" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Monolith DB</text>
<text x="230" y="54" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">all data · all writes</text>
</g>
<ScArrow :x1="230" :y1="68" :x2="230" :y2="88" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="155" y="88" width="150" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="230" y="113" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Shard Router</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="230" :y1="128" :x2="87" :y2="160" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="230" :y1="128" :x2="230" :y2="160" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="230" :y1="128" :x2="373" :y2="160" color="#5eead4" :width="2.2" flow />
<rect x="28" y="160" width="118" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="87" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Shard 1</text>
<text x="87" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">slice A</text>
<rect x="171" y="160" width="118" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="230" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Shard 2</text>
<text x="230" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">slice B</text>
<rect x="314" y="160" width="118" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="373" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Shard 3</text>
<text x="373" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">slice C</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌وهشتم. موضوع امروز ⁨Database Sharding⁩ است: تقسیم یک دیتاست بزرگ بین چند اینستنس مستقل پایگاه داده تا هم فضای ذخیره‌سازی و هم ظرفیت نوشتن مقیاس‌پذیر شود.

بیزنس‌ها معمولاً با یک سرور دیتابیس شروع می‌کنند. وقتی حجم داده و نرخ ⁨Write⁩ رشد می‌کند، در نقطه‌ای یک ماشین واحد دیگر پاسخگو نیست—دیسک پر می‌شود، ⁨Primary⁩ اشباع می‌شود، و ارتقای سخت‌افزار هم گران و محدود می‌شود. ⁨Sharding⁩ همان مقیاس‌پذیری افقی برای داده و نوشتن است.

در حدود دوازده تا پانزده دقیقه ⁨Shard Key⁩، سه استراتژی ⁨Range⁩ و ⁨Hash⁩ و ⁨Directory⁩، لایه‌ی ⁨Routing⁩، کوئری‌های بین شاردی، ⁨Resharding⁩، و هزینه‌های عملیاتی را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · Vertical Ceiling</div>

# When Vertical Scaling Reaches Its Ceiling

<div class="sc-lead" style="font-size: 0.86rem">Early wins help — until one machine cannot absorb the load.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.58rem">Before sharding</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="20" y="30" width="90" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="65" y="62" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">App</text>
<ScArrow :x1="110" :y1="58" :x2="150" :y2="58" color="#fb7185" :width="2" />
<rect x="150" y="18" width="190" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="245" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Single Primary</text>
<text x="245" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">at capacity</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip good" style="font-size: 0.58rem">After sharding</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="10" y="40" width="70" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="45" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">App</text>
<ScArrow :x1="80" :y1="60" :x2="115" :y2="60" color="#f4c14a" :width="2" />
<rect x="115" y="38" width="70" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="150" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700">Router</text>
<ScArrow :x1="185" :y1="50" :x2="215" :y2="50" color="#5eead4" :width="1.6" />
<ScArrow :x1="185" :y1="60" :x2="215" :y2="60" color="#5eead4" :width="1.6" />
<ScArrow :x1="185" :y1="70" :x2="215" :y2="70" color="#5eead4" :width="1.6" />
<rect x="215" y="18" width="44" height="32" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="237" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 9px" font-weight="700">S1</text>
<rect x="270" y="44" width="44" height="32" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="292" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 9px" font-weight="700">S2</text>
<rect x="215" y="72" width="44" height="32" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="237" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 9px" font-weight="700">S3</text>
</svg>
</div>
</div>

<div class="sc-list mt-2" style="gap: 0.22rem">
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Early steps: add CPU/RAM, faster NVMe drives, read replicas</div>
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Breaking points: dataset exceeds one machine · writes overwhelm one primary · hardware cost scales non-linearly</div>
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Solution: distribute data across independent servers</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر طبیعی رشد یک اپلیکیشن معمولاً این‌طور است: اول اسکیل عمودی—⁨CPU⁩ و رم بیشتر، دیسک ⁨NVMe⁩ سریع‌تر—و بعد ⁨Read Replica⁩ برای سبک کردن خواندن. این‌ها مدتی کار می‌کنند.

ولی سقف یک ماشین فرا می‌رسد: حجم داده از ظرفیت دیسک یک سرور بیشتر می‌شود، نرخ نوشتن ⁨Primary⁩ را اشباع می‌کند، و هزینه‌ی سخت‌افزار بزرگ‌تر به‌صورت غیرخطی بالا می‌رود. در این نقطه باید داده را بین چند سرور مستقل پخش کنیم—یعنی وارد دنیای ⁨Sharding⁩ شویم.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition · Horizontal Partitioning</div>

# Core Definition: Horizontal Partitioning Across Servers

<div class="sc-lead" style="font-size: 0.86rem">A <b>shard</b> is an independent database instance holding a slice of total data.</div>

<svg viewBox="0 0 920 170" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="260" y="8" width="400" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="460" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">100M users total</text>
</g>
<ScArrow :x1="460" :y1="56" :x2="135" :y2="90" color="#5eead4" :width="2" flow />
<ScArrow :x1="460" :y1="56" :x2="350" :y2="90" color="#5eead4" :width="2" flow />
<ScArrow :x1="460" :y1="56" :x2="565" :y2="90" color="#5eead4" :width="2" flow />
<ScArrow :x1="460" :y1="56" :x2="780" :y2="90" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.18s">
<rect x="40" y="90" width="190" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="135" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 1</text>
<text x="135" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">25M users</text>
<rect x="255" y="90" width="190" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="350" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 2</text>
<text x="350" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">25M users</text>
<rect x="470" y="90" width="190" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="565" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 3</text>
<text x="565" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">25M users</text>
<rect x="685" y="90" width="190" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="780" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 4</text>
<text x="780" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">25M users</text>
</g>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Each shard handles ~25% of storage and query workload</div>
</div>
<!--
<div dir="rtl" lang="fa">

تعریف دقیق: ⁨Sharding⁩ یعنی یک دیتاست بزرگ را بین چند سرور یا اینستنس مجزای پایگاه داده تجزیه کنیم. هر ⁨Shard⁩ فقط بخشی از کل داده را نگه می‌دارد—نه کپی کامل.

مثال صد میلیون کاربر را ببینید: چهار شارد، هر کدام حدود بیست‌وپنج میلیون کاربر. هیچ سروری کل داده را نگه نمی‌دارد؛ هر شارد تقریباً یک‌چهارم بار ذخیره‌سازی و کوئری را تحمل می‌کند. این همان مقیاس‌پذیری افقی برای حجم داده و نوشتن است.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Boundaries · Copy vs Divide</div>

# Sharding vs. Replication: Solving Different Problems

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Replication copies data</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="20" y="15" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="65" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="65" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M</text>
<rect x="135" y="15" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="180" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="180" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M</text>
<rect x="250" y="15" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="295" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">ALL</text>
<text x="295" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">100M</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem">Sharding divides data</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="20" y="15" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="65" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">25M</text>
<text x="65" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">slice</text>
<rect x="135" y="15" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="180" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">25M</text>
<text x="180" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">slice</text>
<rect x="250" y="15" width="90" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="295" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">25M</text>
<text x="295" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">slice</text>
</svg>
</div>
</div>

<table class="sc-table mt-2" style="font-size: 0.74rem">
<thead>
<tr>
<th>Metric</th>
<th style="color:#99f6e4">Replication</th>
<th style="color:#fecaca">Sharding</th>
</tr>
</thead>
<tbody>
<tr>
<td>Stored data</td>
<td style="color:#99f6e4">Full copy on every server</td>
<td style="color:#fecaca">Unique portion per server</td>
</tr>
<tr>
<td>100M users</td>
<td style="color:#99f6e4">Every node stores all 100M</td>
<td style="color:#fecaca">Each node stores a slice (e.g. 25M)</td>
</tr>
<tr>
<td>Primary benefit</td>
<td style="color:#99f6e4">HA &amp; read scaling</td>
<td style="color:#fecaca">Storage &amp; write scaling</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

مرز را دقیق بکشید. در ⁨Replication⁩ همه‌ی سرورها تمام داده‌ها را کپی دارند تا خواندن مقیاس‌پذیر و دسترس‌پذیری بالا بماند. در ⁨Sharding⁩ هر سرور بخشی از کل داده را نگه می‌دارد تا ظرفیت نوشتن و فضای دیسک افزایش یابد.

با صد میلیون کاربر: در رپلیکیشن هر نود هر صد میلیون را دارد؛ در شاردینگ هر نود مثلاً بیست‌وپنج میلیون را. دو شغل متفاوت—کپی در برابر تقسیم.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Hybrid · Scale Writes + HA</div>

# Enterprise Architecture: Sharded &amp; Replicated

<div class="sc-lead" style="font-size: 0.86rem">Data is divided into shards; each shard runs as a Primary with its own Replicas.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="10" width="400" height="180" rx="16" fill="rgba(16,27,43,0.6)" stroke="#2a3f5c" />
<text x="240" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Shard 1 · Users 1–50M</text>
<rect x="120" y="52" width="160" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="200" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Primary</text>
<ScArrow :x1="200" :y1="102" :x2="135" :y2="128" color="#5eead4" :width="2" flow />
<ScArrow :x1="200" :y1="102" :x2="285" :y2="128" color="#5eead4" :width="2" flow />
<rect x="70" y="128" width="130" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="135" y="155" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replica</text>
<rect x="220" y="128" width="130" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="285" y="155" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replica</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="480" y="10" width="400" height="180" rx="16" fill="rgba(16,27,43,0.6)" stroke="#2a3f5c" />
<text x="680" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Shard 2 · Users 50M–100M</text>
<rect x="560" y="52" width="160" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="640" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Primary</text>
<ScArrow :x1="640" :y1="102" :x2="575" :y2="128" color="#5eead4" :width="2" flow />
<ScArrow :x1="640" :y1="102" :x2="725" :y2="128" color="#5eead4" :width="2" flow />
<rect x="510" y="128" width="130" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="575" y="155" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replica</text>
<rect x="660" y="128" width="130" height="44" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="725" y="155" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Replica</text>
</g>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Write scaling across shards · Read scaling &amp; HA within each shard</div>
</div>
<!--
<div dir="rtl" lang="fa">

در سیستم‌های بزرگ واقعی، شاردینگ و رپلیکیشن معمولاً با هم ترکیب می‌شوند. داده بین شاردها تقسیم می‌شود تا نوشتن مقیاس بگیرد؛ داخل هر شارد یک ⁨Primary⁩ با چند ⁨Replica⁩ کار می‌کند تا هم خواندن سبک شود هم در برابر کرش سرور مقاوم بمانیم.

شارد به‌تنهایی ریسک از دست رفتن داده دارد—اگر همان یک نود شارد بخوابد، آن برش داده در خطر است. پس هر شارد برای ⁨HA⁩ باید رپلیکیت شود. نتیجه: مقیاس نوشتن بین شاردها، مقیاس خواندن و دسترس‌پذیری داخل هر شارد.

</div>
-->

---
layout: default
class: sc
section: Shard Key
---

<div class="sc-kicker">Design · Critical Choice</div>

# The Shard Key: Determining Data Placement

<div class="sc-lead" style="font-size: 0.86rem">Column value used to route writes and lookups to the right shard.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="25" width="220" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="150" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">User record</text>
<text x="150" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 12px" class="sc-mono">user_id = 123</text>
</g>
<ScArrow :x1="260" :y1="65" :x2="340" :y2="65" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="360" y="35" width="160" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="440" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Router</text>
</g>
<ScArrow :x1="520" :y1="50" :x2="590" :y2="50" color="#94a3b8" :width="1.5" dashed />
<ScArrow :x1="520" :y1="65" :x2="590" :y2="65" color="#5eead4" />
<ScArrow :x1="520" :y1="80" :x2="590" :y2="80" color="#94a3b8" :width="1.5" dashed />
<g class="sc-in" style="--d:.24s">
<rect x="600" y="10" width="100" height="36" rx="8" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
<text x="650" y="33" text-anchor="middle" fill="#64748b" style="font-size: 11px">Shard 1</text>
<rect x="600" y="52" width="100" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="650" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800">Shard 2</text>
<rect x="600" y="94" width="100" height="36" rx="8" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
<text x="650" y="117" text-anchor="middle" fill="#64748b" style="font-size: 11px">Shard 3</text>
</g>
</svg>

<div class="sc-card mt-1" style="padding: 0.4rem 0.75rem; text-align:center">
<code style="font-size: 0.78rem; color:#bae6fd">SELECT * FROM users WHERE user_id = 123</code>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">1 · Even Distribution</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Balances both data volume and traffic load</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">2 · Query Alignment</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Routes high-frequency queries to a single shard</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Shard Key⁩ مهم‌ترین تصمیم طراحی در سیستم شاردشده است. این ستون مشخص می‌کند هر رکورد در کدام دیتابیس ذخیره شود و کوئری‌های بعدی کجا بروند.

دو ویژگی حیاتی دارد: اول توزیع مساوی داده و ترافیک بین شاردها؛ دوم هم‌راستایی با کوئری‌های پرتکرار برنامه تا بتوانند مستقیم به یک شارد منفرد بروند—مثل ⁨user_id = 123⁩ که فقط ⁨Shard 2⁩ را لمس می‌کند. انتخاب بدِ کلید، کل معماری را خراب می‌کند.

</div>
-->

---
layout: default
class: sc
section: Range
---

<div class="sc-kicker">Strategy 1 · Contiguous Ranges</div>

# Range-Based Sharding

<div class="sc-lead" style="font-size: 0.86rem">Divides continuous key space into contiguous ranges mapped to shards.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="200" height="110" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="140" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 1</text>
<text x="140" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">1 → 1,000,000</text>
<text x="140" y="105" text-anchor="middle" fill="#64748b" style="font-size: 11px">user_id range</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="280" y="20" width="200" height="110" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="380" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Shard 2</text>
<text x="380" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 12px" class="sc-mono">1M+1 → 2M</text>
<text x="380" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">user_id = 1,500,000</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="520" y="20" width="200" height="110" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="620" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 3</text>
<text x="620" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">2M+1 → 3M</text>
</g>
<ScArrow :x1="720" :y1="75" :x2="780" :y2="75" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.3s">
<rect x="800" y="45" width="100" height="60" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="850" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Range</text>
<text x="850" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">index</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem">Strength</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Simple to reason about · excellent for range queries (users 1.2M–1.3M stay on Shard 2)</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی اول: شاردینگ بر اساس بازه یا ⁨Range-based⁩. فضای کلید را به بازه‌های پیوسته‌ی عددی یا زمانی تقسیم می‌کنیم—مثلاً کاربران یک تا یک میلیون روی ⁨Shard 1⁩، بعدی‌ها روی ⁨Shard 2⁩.

مزیت اصلی سادگی درک و بهینگی برای کوئری‌های بازه‌ای است: کاربران یک‌میلیون‌دویست‌هزار تا یک‌میلیون‌سیصدهزار همگی روی همان شارد می‌مانند. داده‌های همسایه کنار هم می‌مانند—⁨Locality⁩ حفظ می‌شود.

</div>
-->

---
layout: default
class: sc
section: Hot Shard
---

<div class="sc-kicker">Pitfall · Uneven Writes</div>

# Range Sharding Bottleneck: Uneven Write Load

<div class="sc-lead" style="font-size: 0.86rem">Auto-incrementing IDs and timestamps push all new work onto the newest range.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="40" width="160" height="90" rx="12" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c" />
<text x="120" y="78" text-anchor="middle" fill="#64748b" style="font-size: 14px" font-weight="800">Shard 1</text>
<text x="120" y="102" text-anchor="middle" fill="#475569" style="font-size: 12px">cold · idle</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="240" y="40" width="160" height="90" rx="12" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c" />
<text x="320" y="78" text-anchor="middle" fill="#64748b" style="font-size: 14px" font-weight="800">Shard 2</text>
<text x="320" y="102" text-anchor="middle" fill="#475569" style="font-size: 12px">cold · idle</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="440" y="20" width="200" height="120" rx="14" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
<text x="540" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Shard 3</text>
<text x="540" y="85" text-anchor="middle" fill="#fb7185" style="font-size: 13px" font-weight="700">HOT SHARD</text>
<text x="540" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">all new signups</text>
</g>
<ScArrow :x1="700" :y1="40" :x2="780" :y2="40" color="#fb7185" :width="2" />
<ScArrow :x1="700" :y1="80" :x2="780" :y2="80" color="#fb7185" :width="2" />
<ScArrow :x1="700" :y1="120" :x2="780" :y2="120" color="#fb7185" :width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="780" y="25" width="120" height="110" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="840" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">New writes</text>
<text x="840" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">signups</text>
<text x="840" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">recent users</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Outcome</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Latest shard overheats · older shards sit cold · locality preserved at the expense of load balance</div>
</div>
<!--
<div dir="rtl" lang="fa">

پاشنه‌ی آشیل ⁨Range-based⁩ پدیده‌ی ⁨Hot Shard⁩ است. اگر کلیدها افزایشی یا زمانی باشند، همه‌ی ثبت‌نام‌های جدید فقط به آخرین بازه—یعنی آخرین شارد—می‌روند. کاربران تازه معمولاً فعال‌ترین‌ها هم هستند؛ پس هم نوشتن و هم ترافیک روی همان شارد جمع می‌شود.

شاردهای قدیمی سرد و بیکار می‌مانند. همجواری داده حفظ شده، ولی توازن بار از بین رفته—دقیقاً خلاف هدف توزیع بار.

</div>
-->

---
layout: default
class: sc
section: Hash
---

<div class="sc-kicker">Strategy 2 · Uniform Spread</div>

# Hash-Based Sharding: Uniform Distribution

<div class="sc-lead" style="font-size: 0.86rem">Formula: <code>shard = hash(shard_key) % num_shards</code></div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="70" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="55" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" class="sc-mono">1001</text>
<rect x="20" y="70" width="70" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="55" y="95" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" class="sc-mono">1002</text>
<rect x="20" y="120" width="70" height="28" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="55" y="139" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" class="sc-mono">1003</text>
</g>
<ScArrow :x1="90" :y1="40" :x2="150" :y2="40" color="#f4c14a" :width="1.6" />
<ScArrow :x1="90" :y1="90" :x2="150" :y2="90" color="#f4c14a" :width="1.6" />
<ScArrow :x1="90" :y1="134" :x2="150" :y2="134" color="#f4c14a" :width="1.6" />
<g class="sc-in" style="--d:.14s">
<rect x="150" y="50" width="220" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="260" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">hash(key) % 4</text>
<text x="260" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">e.g. hash(12345) % 4 → Shard 1</text>
</g>
<ScArrow :x1="370" :y1="65" :x2="450" :y2="23" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="370" :y1="77" :x2="450" :y2="68" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="370" :y1="90" :x2="450" :y2="113" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="370" :y1="77" :x2="580" :y2="68" color="#5eead4" :width="1.6" flow />
<g class="sc-in" style="--d:.24s">
<rect x="450" y="5" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="500" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 0</text>
<rect x="450" y="50" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="500" y="73" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 1</text>
<rect x="450" y="95" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="500" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 2</text>
<rect x="580" y="50" width="100" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="630" y="73" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 3</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Strengths</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Consecutive IDs scatter · even storage &amp; write traffic</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Cost</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Loss of locality — range queries must touch every shard</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی دوم: شاردینگ بر اساس هش یا ⁨Hash-based⁩. تابع هش را روی کلید اعمال می‌کنیم و باقیمانده بر تعداد شاردها می‌گیریم—مثلاً ⁨hash(12345) % 4⁩ ممکن است به ⁨Shard 1⁩ برسد.

شناسه‌های پشت‌سرهم بین همه‌ی شاردها پخش می‌شوند؛ ظرفیت ذخیره و ترافیک نوشتن معمولاً خیلی متوازن‌تر است. بهایش از بین رفتن همجواری داده است: کوئری بازه‌ای دیگر یک شارد را پیدا نمی‌کند و باید همه‌ی شاردها را لمس کند.

</div>
-->

---
layout: default
class: sc
section: Directory
---

<div class="sc-kicker">Strategy 3 · Lookup Table</div>

# Directory-Based Sharding: The Lookup Table

<div class="sc-lead" style="font-size: 0.86rem">Decouples key values from physical shard math via a central directory.</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="50" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="120" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Request</text>
<text x="120" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Customer A</text>
</g>
<ScArrow :x1="200" :y1="80" :x2="270" :y2="80" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="290" y="20" width="280" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="430" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Directory Service</text>
<text x="430" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">A → Shard 3</text>
<text x="430" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">B → Shard 7</text>
<text x="430" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">C → Shard 2</text>
</g>
<ScArrow :x1="570" :y1="80" :x2="640" :y2="80" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.24s">
<rect x="660" y="45" width="220" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="770" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 3</text>
<text x="770" y="97" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Customer A data</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem">Strength</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Maximum flexibility — migrate a high-growth tenant to an isolated shard by updating one directory record</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی سوم: شاردینگ دایرکتوری‌محور یا ⁨Directory-based⁩. به‌جای فرمول ریاضی روی کلید، یک جدول یا سرویس ⁨Lookup⁩ نگاشت هر مشتری به شارد را نگه می‌دارد—مثل ⁨Customer A → Shard 3⁩.

انعطاف فوق‌العاده است: می‌توانید یک مستأجر پرترافیک را به شارد اختصاصی منتقل کنید فقط با به‌روزرسانی یک رکورد در دایرکتوری، بدون عوض کردن الگوریتم شاردینگ. برای ⁨Multi-tenant SaaS⁩ این قدرت خیلی جذاب است.

</div>
-->

---
layout: default
class: sc
section: Directory Cost
---

<div class="sc-kicker">Trade-off · Critical Dependency</div>

# The Cost of Flexibility in Directory Sharding

<div class="sc-lead" style="font-size: 0.86rem">Every database query depends on the lookup service first.</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
<rect x="40" y="30" width="120" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="100" y="62" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Query</text>
<ScArrow :x1="160" :y1="58" :x2="230" :y2="58" color="#fb7185" :width="2" />
<g class="sc-in" style="--d:.1s">
<rect x="230" y="15" width="280" height="85" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
<text x="370" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Directory · Choke Point</text>
<text x="370" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">latency · SPOF · consistency risk</text>
</g>
<ScArrow :x1="510" :y1="58" :x2="580" :y2="58" color="#5eead4" :width="2" />
<rect x="580" y="30" width="120" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="640" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Shards</text>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Ultra-fast</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Caching is mandatory</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.6rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Highly available</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">If directory is down, all routing fails</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Consistent</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Wrong entry corrupts app state</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی انعطاف را ببینید. هر کوئری باید اول از سرویس ⁨Lookup⁩ عبور کند. اگر این دایرکتوری کند باشد یا از دسترس خارج شود، کل مسیریابی پایگاه داده قفل می‌شود—یک ⁨SPOF⁩ واقعی.

پس باید فوق‌سریع باشد—کش اجباری است—دسترس‌پذیری خیلی بالا داشته باشد، و نگاشتش درست بماند؛ یک رکورد اشتباه در جدول مسیریابی می‌تواند وضعیت اپلیکیشن را خراب کند. انعطاف رایگان نیست.

</div>
-->

---
layout: default
class: sc
section: Compare Strategies
---

<div class="sc-kicker">Overview · Three Strategies</div>

# Comparison of Sharding Strategies

<table class="sc-table mt-1" style="font-size: 0.68rem">
<thead>
<tr>
<th>Feature</th>
<th style="color:#fde68a">Range-Based</th>
<th style="color:#99f6e4">Hash-Based</th>
<th style="color:#bae6fd">Directory-Based</th>
</tr>
</thead>
<tbody>
<tr>
<td>Shard assignment</td>
<td style="color:#fde68a">Value interval</td>
<td style="color:#99f6e4" class="sc-mono">hash(key) % N</td>
<td style="color:#bae6fd">Central lookup table</td>
</tr>
<tr>
<td>Distribution</td>
<td style="color:#fecaca">Often uneven (hot shards)</td>
<td style="color:#a7f3d0">Usually uniform</td>
<td style="color:#bae6fd">Controlled manually</td>
</tr>
<tr>
<td>Range queries</td>
<td style="color:#a7f3d0">Efficient (single shard)</td>
<td style="color:#fecaca">Inefficient (all shards)</td>
<td style="color:#93a6bd">Depends on mapping</td>
</tr>
<tr>
<td>Moving data</td>
<td style="color:#fde68a">Split / move ranges</td>
<td style="color:#fecaca">Complex with plain modulo</td>
<td style="color:#a7f3d0">Update directory record</td>
</tr>
<tr>
<td>Extra infra</td>
<td style="color:#a7f3d0">None</td>
<td style="color:#a7f3d0">None</td>
<td style="color:#fecaca">Fast, HA lookup service</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">No single winner — pick for range locality, uniform load, or tenant flexibility</div>
</div>
<!--
<div dir="rtl" lang="fa">

حالا سه استراتژی را کنار هم ببینید. فرمول واحدی وجود ندارد: ⁨Range⁩ برای کوئری‌های بازه‌ای و همجواری داده؛ ⁨Hash⁩ برای توازن یکنواخت بار؛ ⁨Directory⁩ برای انعطاف مدیریت مشتریان بزرگ در ⁨Multi-tenant SaaS⁩.

هر ستون یک معامله است—توزیع، کوئری بازه‌ای، جابه‌جایی داده، و زیرساخت اضافه. انتخاب باید از الگوی دسترسی واقعی اپلیکیشن بیاید، نه از مد روز.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Query Path · Router Layer</div>

# Query Routing Layer

<div class="sc-lead" style="font-size: 0.84rem">Lives in application code, a DAL library, a proxy, or the DB cluster layer.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Ideal · Single-Shard</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-1">
<text x="170" y="18" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">user_id = 123</text>
<rect x="10" y="28" width="70" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="45" y="53" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Router</text>
<ScArrow :x1="80" :y1="48" :x2="130" :y2="48" color="#5eead4" :width="2" />
<rect x="130" y="28" width="80" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="170" y="53" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Shard 1</text>
<rect x="230" y="28" width="50" height="40" rx="8" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c" />
<text x="255" y="53" text-anchor="middle" fill="#64748b" style="font-size: 10px">S2</text>
<rect x="290" y="28" width="40" height="40" rx="8" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c" />
<text x="310" y="53" text-anchor="middle" fill="#64748b" style="font-size: 10px">S3</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Degraded · Scatter-Gather</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-1">
<text x="170" y="18" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">signup_date = today</text>
<rect x="10" y="28" width="70" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="45" y="53" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Router</text>
<ScArrow :x1="80" :y1="38" :x2="130" :y2="38" color="#fb7185" :width="1.5" />
<ScArrow :x1="80" :y1="48" :x2="130" :y2="48" color="#fb7185" :width="1.5" />
<ScArrow :x1="80" :y1="58" :x2="130" :y2="58" color="#fb7185" :width="1.5" />
<rect x="130" y="20" width="55" height="28" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="157" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 10px">S1</text>
<rect x="200" y="35" width="55" height="28" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="227" y="53" text-anchor="middle" fill="#fecaca" style="font-size: 10px">S2</text>
<rect x="270" y="50" width="55" height="28" rx="6" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="297" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 10px">S3</text>
</svg>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.4rem 0.75rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">No shard key → broadcast to ALL shards → merge results → return</div>
</div>
<!--
<div dir="rtl" lang="fa">

لایه‌ی ⁨Routing⁩ می‌تواند در کد اپلیکیشن، کتابخانه‌ی دسترسی به داده، یک ⁨Proxy⁩، یا لایه‌ی خوشه‌ی دیتابیس باشد. کارش این است که کوئری را به شارد درست بفرستد.

سناریوی ایده‌آل: ⁨Shard Key⁩ در شرط هست—مثل ⁨user_id = 123⁩—و فقط یک شارد لمس می‌شود. سناریوی ضعیف: کلید شارد نیست—مثل ثبت‌نام‌های امروز—آن‌وقت کوئری ⁨Scatter-Gather⁩ می‌شود: به همه‌ی شاردها برودکست، نتایج ادغام، بعد پاسخ به کلاینت.

</div>
-->

---
layout: default
class: sc
section: Scatter Cost
---

<div class="sc-kicker">Cost · Multiplier Effect</div>

# The Multiplier Effect of Scatter-Gather

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.58rem">Workload explosion</div>
<div class="sc-list mt-2" style="gap: 0.2rem">
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.76rem">4 shards → 4× query work</div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.76rem">100 shards → 100× query work</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Latency penalty</div>
<svg viewBox="0 0 340 90" class="sc-svg mt-1">
<rect x="20" y="20" width="40" height="20" rx="4" fill="rgba(94,234,212,0.3)" />
<rect x="70" y="20" width="55" height="20" rx="4" fill="rgba(94,234,212,0.3)" />
<rect x="135" y="20" width="35" height="20" rx="4" fill="rgba(94,234,212,0.3)" />
<rect x="180" y="20" width="140" height="20" rx="4" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
<text x="250" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">slowest shard (p99)</text>
<text x="170" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">total time bounded by the slowest node</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Golden rule: design shard keys around dominant query patterns</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی ⁨Scatter-Gather⁩ با تعداد شاردها ضرب می‌شود. با چهار شارد، چهار برابر کار؛ با صد شارد، صد برابر کار پردازشی برای همان یک کوئری منطقی.

تأخیر کل هم معطل کندترین شارد می‌ماند—همان ⁨Tail Latency⁩ یا ⁨p99⁩. یک نود کند کل پاسخ را عقب می‌اندازد. به همین دلیل قانون طلایی این است: ⁨Shard Key⁩ را حول الگوهای غالب دسترسی اپلیکیشن طراحی کنید تا بیشتر کوئری‌ها تک‌شارد بمانند.

</div>
-->

---
layout: default
class: sc
section: Aggregations
---

<div class="sc-kicker">Cross-Shard · Aggregate &amp; Sort</div>

# Complex Queries: Global Aggregation &amp; Sorting

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.58rem">Aggregations</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height:1.45">Count active users: each shard returns a partial count → sum at the app / router layer</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Global ORDER BY</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height:1.45"><code>ORDER BY created_at DESC LIMIT 100</code> — local top 100 from each shard, then merge</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="20" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="110" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 1 · Top 100</text>
<rect x="210" y="20" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="280" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 2 · Top 100</text>
<rect x="380" y="20" width="140" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="450" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Shard 3 · Top 100</text>
</g>
<ScArrow :x1="110" :y1="75" :x2="560" :y2="65" color="#f4c14a" :width="2" flow />
<ScArrow :x1="280" :y1="75" :x2="560" :y2="65" color="#f4c14a" :width="2" flow />
<ScArrow :x1="450" :y1="75" :x2="560" :y2="65" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.22s">
<rect x="560" y="15" width="320" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="720" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Router merges 300</text>
<text x="720" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">sort globally → keep Top 100</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تجمیع سراسری مثل شمارش کاربران فعال یعنی از هر شارد یک جمع جزئی بگیریم و در لایه‌ی اپلیکیشن یا روتینگ جمع بزنیم. برای مرتب‌سازی سراسری مثل صد سفارش اخیر هم داستان سخت‌تر است.

هر شارد صد رکورد اول محلی‌اش را می‌دهد—جمعاً سیصد رکورد—روتینگ آن‌ها را ادغام و سورت می‌کند و صد تای نهایی را نگه می‌دارد. هیچ شاردی به‌تنهایی «صد تای جهانی» را نمی‌شناسد؛ باید جزئی‌ها را ترکیب کنیم.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Cross-Shard · Deep Pages</div>

# The Cost of Cross-Shard Pagination

<div class="sc-lead" style="font-size: 0.84rem">Page 2 (<code>LIMIT 100 OFFSET 100</code>) cannot simply ask each shard for rows 101–200.</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="15" width="160" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="110" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 1</text>
<text x="110" y="65" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fetch top 200</text>
<rect x="210" y="15" width="160" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="290" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 2</text>
<text x="290" y="65" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fetch top 200</text>
<rect x="390" y="15" width="160" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="470" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 3</text>
<text x="470" y="65" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fetch top 200</text>
</g>
<ScArrow :x1="110" :y1="85" :x2="580" :y2="70" color="#f4c14a" :width="2" flow />
<ScArrow :x1="290" :y1="85" :x2="580" :y2="70" color="#f4c14a" :width="2" flow />
<ScArrow :x1="470" :y1="85" :x2="580" :y2="70" color="#f4c14a" :width="2" flow />
<g class="sc-in" style="--d:.2s">
<rect x="580" y="20" width="300" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="730" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Merge buffer · 600 rows</text>
<text x="730" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">sort · skip 100 · return 100</text>
</g>
</svg>

<div class="sc-list mt-1" style="gap: 0.2rem">
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Shards have uneven shares of global rank positions</div>
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Deeper pages multiply memory and network consumption</div>
</div>
<!--
<div dir="rtl" lang="fa">

صفحه‌بندی بین شاردی واقعاً دردسرساز است. برای صفحه‌ی دوم نمی‌توانید ساده‌لوحانه از هر شارد ردیف‌های ۱۰۱ تا ۲۰۰ را بخواهید؛ چون سهم هر شارد از رتبه‌های سراسری مشخص نیست.

باید از هر شارد به اندازه‌ی کل آفست به‌علاوه‌ی لیمیت—اینجا دویست رکورد—بخوانید، در بافر روتینگ ادغام و سورت کنید، صد تای اول را دور بریزید و صد تای بعدی را برگردانید. هرچه صفحه‌ی عمیق‌تری بخواهید، حافظه و شبکه بیشتر می‌سوزد.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Transactions · Boundaries</div>

# Cross-Shard Transactions: The Boundary Problem

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Cross-shard transfer</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-1">
<rect x="10" y="20" width="130" height="60" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="75" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 2</text>
<text x="75" y="65" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">A −$100</text>
<text x="170" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">?</text>
<rect x="200" y="20" width="130" height="60" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="265" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Shard 6</text>
<text x="265" y="65" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">B +$100</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Distributed commit or Saga + compensating actions</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Data Locality</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-1">
<rect x="40" y="15" width="260" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="170" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Shard 2 · co-located</text>
<text x="170" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">orders + order_items via user_id</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Shared shard key keeps related tables together</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.4rem 0.75rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Single-shard commits stay local · cross-shard adds latency and failure modes</div>
</div>
<!--
<div dir="rtl" lang="fa">

تراکنش داخل یک شارد مثل همیشه توسط موتور محلی دیتابیس ⁨Commit⁩ می‌شود. اما اگر پول از حساب روی ⁨Shard 2⁩ به حساب روی ⁨Shard 6⁩ برود، تراکنش ساده‌ی ⁨ACID⁩ دیگر کافی نیست.

نیاز به پروتکل‌های تراکنش توزیع‌شده یا الگوهایی مثل ⁨Saga⁩ با اکشن‌های جبرانی دارید—با تأخیر بیشتر و حالت‌های خطای پیچیده‌تر. راه طلایی ⁨Data Locality⁩ است: جداول وابسته را با ⁨Shard Key⁩ مشترک—مثلاً افزودن ⁨user_id⁩ به ⁨order_items⁩—روی یک شارد نگه دارید تا از تراکنش بین شاردی اجتناب کنید.

</div>
-->

---
layout: default
class: sc
section: Hot Traffic
---

<div class="sc-kicker">Skew · Traffic Hotspots</div>

# Hot Shards: Even Data, Uneven Traffic

<div class="sc-lead" style="font-size: 0.86rem">Data volume can be balanced while access frequency is heavily skewed.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="220" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="150" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 1</text>
<text x="150" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">regular users · light</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="320" y="15" width="280" height="130" rx="14" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
<text x="460" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Shard 2</text>
<text x="460" y="82" text-anchor="middle" fill="#fb7185" style="font-size: 13px" font-weight="700">Celebrity account</text>
<text x="460" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">massive spike · red alert</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="660" y="30" width="220" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="770" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard 3</text>
<text x="770" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">regular users · light</text>
</g>
</svg>

<div class="sc-chips mt-2" style="justify-content:center; gap:0.45rem">
<span v-click class="sc-chip bad" style="font-size: 0.7rem">Influencer / celebrity load</span>
<span v-click class="sc-chip bad" style="font-size: 0.7rem">Low-cardinality keys: region · status · plan_type</span>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Hot Shard⁩ فقط از حجم داده نمی‌آید؛ گاهی حجم روی شاردها متوازن است ولی ترافیک به‌شدت کج است. یک حساب سلبریتی با میلیون‌ها تعامل می‌تواند یک شارد را خفه کند در حالی که بقیه بیکارند.

کلیدهای کم‌کاردینالیتی هم خطرناکند: شاردینگ بر اساس ⁨region⁩، ⁨status⁩ یا ⁨plan_type⁩. یک مقدار پرتکرار همه‌ی بار را روی یک شارد جمع می‌کند و هدف توزیع بار نقض می‌شود. انتخاب کلید باید هم حجم و هم الگوی دسترسی را ببیند.

</div>
-->

---
layout: default
class: sc
section: Resharding
---

<div class="sc-kicker">Growth · Live Migration</div>

# Resharding: Scaling Out as Data Grows

<div class="sc-lead" style="font-size: 0.86rem">Adding shards (e.g. 4 → 8) means migrating live data while traffic continues.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="40" width="80" height="55" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="70" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S1</text>
<rect x="120" y="40" width="80" height="55" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="160" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S2</text>
<rect x="210" y="40" width="80" height="55" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="250" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S3</text>
<rect x="300" y="40" width="80" height="55" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="340" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S4</text>
</g>
<ScArrow :x1="390" :y1="55" :x2="450" :y2="55" color="#f4c14a" :width="2" dashed />
<ScArrow :x1="390" :y1="75" :x2="450" :y2="75" color="#f4c14a" :width="2" dashed />
<text x="420" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 11px">copy</text>
<g class="sc-in" style="--d:.18s">
<rect x="460" y="40" width="80" height="55" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="500" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">S5</text>
<rect x="550" y="40" width="80" height="55" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="590" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">S6</text>
<rect x="640" y="40" width="80" height="55" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="680" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">S7</text>
<rect x="730" y="40" width="80" height="55" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="770" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">S8</text>
</g>
<rect x="250" y="115" width="420" height="28" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="134" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">In-flight live traffic remains active</text>
</svg>

<div class="sc-list mt-1" style="gap: 0.2rem">
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Route reads/writes correctly while data is mid-move</div>
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Prevent write loss while records are copying</div>
<div v-click class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.55rem !important; font-size: 0.76rem">Avoid inconsistent query responses during migration</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Resharding⁩ یعنی وقتی تعداد شاردها را زیاد می‌کنید—مثلاً از چهار به هشت—باید داده‌های موجود را در حین سرویس‌دهی ترافیک زنده جابه‌جا کنید. این یکی از سخت‌ترین کارهای عملیاتی است.

باید خواندن و نوشتن را درست مسیریابی کنید، جلوی از دست رفتن نوشتن هنگام کپی را بگیرید، و پاسخ‌های ناسازگار ندهید. گاهی بازتعادل خودکار است؛ گاهی هماهنگی مهندسی دستی لازم است. هر دو مسیر نیاز به دقت بالا دارند.

</div>
-->

---
layout: default
class: sc
section: Consistent Hash
---

<div class="sc-kicker">Data Movement · Modulo vs Ring</div>

# Data Movement: Modulo vs. Consistent Hashing

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Plain Modulo</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height:1.45"><code>hash(key) % N</code><br/>4 → 5 shards reshuffles ~80% of keys<br/>Massive, unnecessary migration storm</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Consistent Hashing</div>
<svg viewBox="0 0 300 90" class="sc-svg mt-1">
<circle cx="150" cy="48" r="36" fill="none" stroke="#5eead4" stroke-width="2" />
<circle cx="150" cy="12" r="6" fill="#f4c14a" />
<circle cx="186" cy="48" r="6" fill="#99f6e4" />
<circle cx="150" cy="84" r="6" fill="#99f6e4" />
<circle cx="114" cy="48" r="6" fill="#99f6e4" />
<text x="150" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700">new</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.74rem">New shard takes roughly its proportional share (~20%)</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

با ⁨Modulo⁩ ساده‌ی ⁨hash(key) % N⁩، وقتی از چهار شارد به پنج می‌روید نگاشت تقریباً هشتاد درصد کلیدها عوض می‌شود—طوفان جابه‌جایی غیرضروری. بیشتر داده مجبور است حرکت کند، حتی اگر شارد جدید فقط یک‌پنجم ظرفیت را بخواهد.

⁨Consistent Hashing⁩ کلیدها و شاردها را روی یک حلقه‌ی هش می‌گذارد. اضافه شدن شارد جدید فقط تقریباً همان سهم متناسب خودش را جابه‌جا می‌کند—حدود بیست درصد—نه تقریباً همه‌ی سیستم را. برای رشد تدریجی خوشه، این تفاوت حیاتی است.

</div>
-->

---
layout: default
class: sc
section: Isolation
---

<div class="sc-kicker">Reliability · Blast Radius</div>

# Blast Radius and Fault Isolation

<div class="sc-lead" style="font-size: 0.86rem">With 10 shards, an isolated failure affects only ~10% of users.</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="55" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S1</text>
<rect x="105" y="25" width="90" height="80" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.8" />
<text x="150" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">S2 fail</text>
<text x="150" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">replica ↑</text>
<rect x="210" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="245" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S3</text>
<rect x="295" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="330" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S4</text>
<rect x="380" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="415" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S5</text>
<rect x="465" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="500" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S6</text>
<rect x="550" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="585" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S7</text>
<rect x="635" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="670" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S8</text>
<rect x="720" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="755" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S9</text>
<rect x="805" y="40" width="70" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="840" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">S10</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Reduced blast radius</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">90% of users continue operating normally</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Caveat</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Each shard still needs primary–replica failover — alone it is a SPOF for its slice</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یکی از مزایای شاردینگ ایزوله‌سازی خطاست—⁨Blast Radius⁩ کوچک‌تر. با ده شارد، خرابی یک سرور فقط حدود ده درصد کاربران را درگیر می‌کند؛ نوده‌ی درصد بقیه عادی کار می‌کنند.

ولی مراقب باشید: هر شارد بدون رپلیکیشن محلی خودش یک نقطه‌ی شکست برای همان برش داده است. بهترین کار این است که پشت هر شارد جفت ⁨Primary-Replica⁩ با ⁨Failover⁩ بگذارید تا حتی همان ده درصد هم سریع بازیابی شود.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations · Hidden Cost</div>

# The Hidden Operational Burden

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Schema Migrations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">DDL across dozens/hundreds of nodes without partial drift</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Monitoring</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Global averages hide a saturated or failing shard</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Point-in-Time Backups</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Coordinating consistent distributed restore points</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(168,85,247,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(196,181,253,0.5); color:#e9d5ff">Debugging</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Same request shape hits completely different physical databases</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<rect x="40" y="15" width="400" height="45" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="240" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Cluster avg looks healthy</text>
<ScArrow :x1="440" :y1="38" :x2="500" :y2="38" color="#fb7185" :width="2" />
<rect x="500" y="10" width="380" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="690" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Zoom in: one shard 100% disk · schema drift</text>
</svg>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی پنهان شاردینگ عملیاتی است. میگریشن اسکیما باید روی ده‌ها یا صدها نود اجرا شود بدون اینکه بعضی شاردها عقب بمانند. میانگین‌های مانیتورینگ یک شارد اشباع‌شده را پنهان می‌کنند.

بکاپ و بازیابی نقطه‌ای در زمان باید بین شاردها هماهنگ باشد. دیباگ سخت است چون یک درخواست منطقی یکسان ممکن است به دیتابیس‌های فیزیکی کاملاً متفاوت بخورد. به‌علاوه بازتعادل داده‌ی مداوم و باگ‌هایی که سخت بازتولید می‌شوند. شاردینگ فقط تقسیم داده نیست—تیم عملیات را هم چند برابر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Hierarchy
---

<div class="sc-kicker">Decision · Last Resort</div>

# Exhaust Simpler Options Before Sharding

<div class="sc-list mt-1" style="gap: 0.22rem">
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">1. Optimize slow queries &amp; refine execution plans</div>
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">2. Add appropriate database indexes</div>
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">3. Implement caching layers (e.g. Redis)</div>
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">4. Vertical scaling — more CPU, RAM, NVMe</div>
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">5. Add Read Replicas</div>
<div v-click class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.78rem">6. Archive cold data &amp; implement Table Partitioning</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Shard only when single-node write/storage limits are exhausted</div>
</div>
<!--
<div dir="rtl" lang="fa">

شاردینگ اولین قدم نیست—آخرین سنگر است. قبلش کوئری‌ها را تیون کنید، ایندکس درست بگذارید، لایه‌ی کش مثل ⁨Redis⁩ اضافه کنید، اسکیل عمودی کنید، ⁨Read Replica⁩ بگیرید، داده‌ی سرد را آرشیو کنید و ⁨Table Partitioning⁩ را امتحان کنید.

فقط وقتی یک نود دیگر توان جذب ترافیک نوشتن یا حجم داده را ندارد—و معمولاً وقتی ⁨Shard Key⁩ طبیعی دارید، مثل ⁨Multi-tenant SaaS⁩—سراغ شاردینگ بروید. پیچیدگی‌اش را زودتر از موعد نخرید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Summary &amp; Key Takeaways

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800">Divide data to scale storage &amp; writes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Independent shards · combine with replication for HA</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:800">Pick a balanced, query-aligned Shard Key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Even traffic · single-shard routing for common filters</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:800">Guard hot shards, scatter-gather, resharding</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Skew, broadcast cost, and live data movement hurt</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:800">Exhaust simpler scaling first</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Tune · index · cache · scale up · replicas · partition</div>
</div>
</div>

<svg viewBox="0 0 920 55" class="sc-svg mt-2">
<rect x="20" y="10" width="160" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="100" y="32" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Shard Key</text>
<ScArrow :x1="180" :y1="28" :x2="220" :y2="28" color="#94a3b8" :width="2" />
<rect x="220" y="10" width="180" height="35" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="310" y="32" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Single-Shard Routing</text>
<ScArrow :x1="400" :y1="28" :x2="440" :y2="28" color="#94a3b8" :width="2" />
<rect x="440" y="10" width="160" height="35" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="520" y="32" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Replication HA</text>
<ScArrow :x1="600" :y1="28" :x2="640" :y2="28" color="#94a3b8" :width="2" />
<rect x="640" y="10" width="160" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="720" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Scalable Writes</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Does your application workload have a natural, clean shard key for horizontal growth?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: شاردینگ داده را بین اینستنس‌ها تقسیم می‌کند تا ذخیره و نوشتن مقیاس بگیرد؛ معمولاً با رپلیکیشن برای ⁨HA⁩ ترکیب می‌شود. ⁨Shard Key⁩ باید ترافیک را متوازن کند و با فیلترهای رایج هم‌راستا باشد.

مراقب ⁨Hot Shard⁩، هزینه‌ی ⁨Scatter-Gather⁩، تراکنش‌های بین شاردی، و سربار ⁨Resharding⁩ باشید. اول گزینه‌های ساده‌تر را تمام کنید. سؤال پایانی برای کامنت‌ها: آیا در سیستم شما یک ⁨Shard Key⁩ طبیعی و تمیز برای رشد افقی وجود دارد؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
