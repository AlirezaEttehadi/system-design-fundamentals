---
theme: default
title: Time-Series Databases
info: |
  Time-Series Databases — System Design Fundamentals, Session 62.
  A Persian-narrated educational video covering timestamped measurements at scale:
  series identity and tags, time-chunked storage, compression (delta-of-delta, XOR),
  retention and downsampling, rollups, time-bucket queries and rates, ingestion
  (push vs pull), late data, cardinality traps, and when to choose a TSDB vs a
  relational table (including TimescaleDB).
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
  ogTitle: Time-Series Databases
  ogDescription: Timestamped measurements at scale — series, chunks, compression, retention, and trade-offs
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 62</div>
<h1 style="font-size: 2.15rem; line-height: 1.05">Time-Series Databases:<br><span style="color:#99f6e4">Timestamped Measurements at Scale</span></h1>
<div class="mt-3 text-base muted leading-snug">Series → Storage → Compression → Lifecycle → Queries → Trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Series</span>
<span class="sc-chip gold" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Time chunks</span>
<span class="sc-chip" style="font-size: 0.62rem; padding: 0.1rem 0.48rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Compression</span>
<span class="sc-chip good" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Retention</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<line x1="40" y1="200" x2="470" y2="200" stroke="#2a3f5c" stroke-width="2"/>
<text x="470" y="220" text-anchor="end" fill="#93a6bd" style="font-size:11px">time →</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M50 160 C90 140, 110 180, 150 120 S210 80, 250 100 S310 160, 350 90 S410 60, 450 70" fill="none" stroke="#5eead4" stroke-width="2.4"/>
<circle cx="150" cy="120" r="5" fill="#5eead4"/>
<circle cx="250" cy="100" r="5" fill="#5eead4"/>
<circle cx="350" cy="90" r="5" fill="#f4c14a"/>
<circle cx="450" cy="70" r="5" fill="#f4c14a"/>
</g>
<g class="sc-in" style="--d:.2s">
<text x="150" y="108" text-anchor="middle" fill="#99f6e4" style="font-size:10px" class="sc-mono">65%</text>
<text x="250" y="88" text-anchor="middle" fill="#99f6e4" style="font-size:10px" class="sc-mono">72%</text>
<text x="350" y="78" text-anchor="middle" fill="#fde68a" style="font-size:10px" class="sc-mono">58%</text>
<text x="255" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">metric samples over time</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی شصت‌ودوم. امروز می‌ریم سراغ ⁨Time-Series Databases⁩. یعنی دیتابیسی که اندازه‌گیری‌های زمان‌دار رو تو مقیاس بزرگ نگه می‌داره.

سؤال اصلی ساده‌ست. وقتی اندازه‌گیری‌ها هی پشت‌سرهم میان — ⁨CPU⁩، سنسور، قیمت، درخواست ⁨API⁩ — چرا یه روش تخصصی برای ذخیره و ⁨query⁩ لازم می‌شه؟ روی اسلاید مسیر رو می‌بینید. از ⁨Series⁩ تا ذخیره‌سازی، ⁨Compression⁩، چرخه‌ی عمر داده، ⁨query⁩ها، و ⁨trade-off⁩ها.

حدود دوازده تا پونزده دقیقه این مسیر رو با هم قدم‌به‌قدم می‌ریم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Monitoring Problem

<div class="sc-lead" style="font-size: 0.86rem">10,000 servers · 4 metrics / server · Every 10 seconds · A continuous stream of measurements</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="40" width="90" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="65" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Srv 1</text>
<rect x="20" y="100" width="90" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="65" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Srv N</text>
<text x="65" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:11px">10,000 hosts</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="120" :y1="90" :x2="165" :y2="90" color="#5eead4" :width="2" flow />
<rect x="185" y="35" width="200" height="120" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="285" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">4 metrics</text>
<text x="220" y="88" fill="#d5e0ee" style="font-size:11px" class="sc-mono">CPU · mem</text>
<text x="220" y="110" fill="#d5e0ee" style="font-size:11px" class="sc-mono">disk · net</text>
<text x="285" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">every 10 s</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="395" :y1="95" :x2="440" :y2="95" color="#f4c14a" :width="2" flow />
<line x1="470" y1="170" x2="890" y2="170" stroke="#2a3f5c" stroke-width="2"/>
<ScArrow :points="[[480,140],[540,100],[600,120],[660,70],[720,90],[780,55],[850,80]]" color="#f4c14a" :width="2.2" flow />
<circle cx="540" cy="100" r="4" fill="#f4c14a"/>
<circle cx="660" cy="70" r="4" fill="#f4c14a"/>
<circle cx="780" cy="55" r="4" fill="#f4c14a"/>
<text x="680" y="195" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">expanding timeline of samples</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسئله‌ی مانیتورینگ رو باز کنیم. ده‌هزار سرور. هر کدوم چهار متریک: ⁨CPU⁩، حافظه، دیسک، شبکه. هر ده ثانیه یه نمونه. این جریان پیوسته خیلی زود به میلیاردها ردیف می‌رسه.

اگه همه‌چیز رو بریزید تو یه جدول بزرگ معمولی، ⁨Index⁩ها باد می‌کنن، ⁨query⁩های بازه‌ی زمانی سنگین می‌شن، و پاک کردن داده‌ی قدیمی ردیف‌به‌ردیف دردناک می‌شه. همین درد، دلیل وجود پایگاه سری‌زمانیه.

</div>
-->

---
layout: default
class: sc
section: Shape
---

<div class="sc-kicker">Fundamentals</div>

# The Shape of Time-Series Data

<div class="sc-lead" style="font-size: 0.86rem">Timestamped measurements — monitoring, sensors, prices, API requests</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<line x1="80" y1="110" x2="840" y2="110" stroke="#2a3f5c" stroke-width="2.5"/>
<polygon points="840,105 855,110 840,115" fill="#2a3f5c"/>
<text x="870" y="114" fill="#93a6bd" style="font-size:12px">time</text>
<circle cx="200" cy="110" r="7" fill="#5eead4"/>
<circle cx="380" cy="110" r="7" fill="#5eead4"/>
<circle cx="560" cy="110" r="7" fill="#f4c14a"/>
<circle cx="740" cy="110" r="7" fill="#f4c14a"/>
</g>
<g class="sc-in" style="--d:.08s">
<rect x="120" y="20" width="160" height="50" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="200" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Append-heavy</text>
<ScArrow :x1="200" :y1="70" :x2="200" :y2="103" color="#5eead4" :width="1.5" dashed />
</g>
<g class="sc-in" style="--d:.12s">
<rect x="300" y="155" width="160" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="380" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Rarely updated</text>
<ScArrow :x1="380" :y1="155" :x2="380" :y2="117" color="#7dd3fc" :width="1.5" dashed flow />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="480" y="20" width="200" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="580" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Range queries</text>
<text x="580" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">+ aggregates</text>
<ScArrow :x1="560" :y1="70" :x2="560" :y2="103" color="#f4c14a" :width="1.5" dashed />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="660" y="155" width="200" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="760" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Recent data matters most</text>
<ScArrow :x1="740" :y1="155" :x2="740" :y2="117" color="#34d399" :width="1.5" dashed />
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

داده‌ی سری‌زمانی یعنی اندازه‌گیری‌هایی که زمان دارن. مانیتورینگ سرور، سنسورهای ⁨IoT⁩، قیمت بازار، شمارنده‌ی درخواست ⁨API⁩. چهار ویژگی رو دور محور زمان ببینید. نوشتن بیشترش ⁨append⁩ـه. آپدیت نقطه‌های قدیمی خیلی کم پیش میاد. ⁨query⁩ها بازه‌ای و ⁨aggregate⁩ هستن. و داده‌ی تازه معمولاً مهم‌تر از گذشته‌ی دوره.

بهینه‌سازی‌های بعدی — تکه‌بندی زمانی، ⁨Compression⁩، ⁨Retention⁩، ⁨Downsampling⁩ — همه‌شون از همین شکل داده میان.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">Data Model</div>

# Anatomy of a Data Point

<div class="sc-lead" style="font-size: 0.86rem">One sample · Metric · Tags · Timestamp · Value</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="80" y="30" width="760" height="170" rx="18" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="2"/>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="110" y="55" width="300" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="130" y="78" fill="#93a6bd" style="font-size:11px">Metric</text>
<text x="130" y="98" fill="#99f6e4" style="font-size:16px" font-weight="800" class="sc-mono">cpu_usage</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="430" y="55" width="380" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="450" y="78" fill="#93a6bd" style="font-size:11px">Tags (indexed labels)</text>
<text x="450" y="98" fill="#fde68a" style="font-size:14px" font-weight="700" class="sc-mono">host=server42, region=us-east</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="110" y="130" width="340" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="130" y="152" fill="#93a6bd" style="font-size:11px">Timestamp</text>
<text x="130" y="170" fill="#bae6fd" style="font-size:14px" font-weight="700" class="sc-mono">2024-03-15 10:30:00</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="470" y="130" width="340" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="490" y="152" fill="#93a6bd" style="font-size:11px">Value / field</text>
<text x="490" y="170" fill="#a7f3d0" style="font-size:18px" font-weight="800" class="sc-mono">65.0</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یه نقطه‌ی داده رو باز کنیم. اسم متریک، اینجا ⁨cpu_usage⁩. زمان وقوع. مقدار یا ⁨field⁩، اینجا ⁨65.0⁩. و ⁨Tag⁩ها که معمولاً ⁨Index⁩ می‌شن: ⁨host=server42⁩ و ⁨region=us-east⁩. ⁨Tag⁩ها رو از خودِ عدد اندازه‌گیری جدا نگه دارید. اونا هویت ⁨Series⁩ رو می‌سازن، نه خودِ عدد رو.

بعضی دیتابیس‌ها اجازه می‌دن چند ⁨field⁩ تو یه نقطه داشته باشید. ولی ایده‌ی اصلی همین چهار بخشه.

</div>
-->

---
layout: default
class: sc
section: Series
---

<div class="sc-kicker">Identity</div>

# What Makes a Series?

<div class="sc-lead" style="font-size: 0.86rem">Series = metric name + tag values · Central storage and indexing unit</div>

<div class="sc-card mt-1" style="padding: 0.4rem 0.85rem; text-align: center">
<div class="sc-mono" style="font-size: 0.88rem; color:#99f6e4; font-weight:700">cpu_usage{host=server42, region=us-east}</div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-2">
<g class="sc-in" style="--d:.06s">
<text x="40" y="30" fill="#bae6fd" style="font-size:13px" font-weight="800">server42</text>
<line x1="40" y1="70" x2="880" y2="70" stroke="#2a3f5c" stroke-width="1.5"/>
<ScArrow :points="[[60,55],[140,40],[220,50],[300,35],[380,45],[460,30],[540,42],[620,28],[700,38],[780,25]]" color="#5eead4" :width="2" flow />
<circle cx="140" cy="40" r="4" fill="#5eead4"/>
<circle cx="380" cy="45" r="4" fill="#5eead4"/>
<circle cx="620" cy="28" r="4" fill="#5eead4"/>
<text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">(t, v) → (t, v) → …</text>
</g>
<g class="sc-in" style="--d:.12s">
<text x="40" y="125" fill="#fde68a" style="font-size:13px" font-weight="800">server43</text>
<line x1="40" y1="155" x2="880" y2="155" stroke="#2a3f5c" stroke-width="1.5"/>
<ScArrow :points="[[60,145],[140,130],[220,148],[300,135],[380,150],[460,128],[540,142],[620,132],[700,145],[780,120]]" color="#f4c14a" :width="2" flow />
<circle cx="140" cy="130" r="4" fill="#f4c14a"/>
<circle cx="380" cy="150" r="4" fill="#f4c14a"/>
<circle cx="620" cy="132" r="4" fill="#f4c14a"/>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یه ⁨Series⁩ یعنی اسم متریک به‌علاوه‌ی ترکیب مقدار ⁨Tag⁩ها. روی اسلاید دو جریان موازی می‌بینید: ⁨server42⁩ و ⁨server43⁩. هر کدوم یه ⁨Series⁩ جداست، مرتب‌شده بر اساس زمان، از جفت‌های ⁨(timestamp, value)⁩.

اگه مقدار یه ⁨Tag⁩ عوض بشه، ⁨Series⁩ جدیدی ساخته می‌شه. ⁨Series⁩ واحد مرکزی ذخیره‌سازی و ⁨Index⁩ـه. خیلی از بهینه‌سازی‌ها دور همین هویت می‌چرخن.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Storage</div>

# Partition Storage by Time

<div class="sc-lead" style="font-size: 0.86rem">Older chunks | Recent chunk · New writes → recent · Last-hour query → relevant chunks only</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<line x1="40" y1="160" x2="880" y2="160" stroke="#2a3f5c" stroke-width="2"/>
<text x="880" y="180" text-anchor="end" fill="#93a6bd" style="font-size:11px">time →</text>
</g>
<g class="sc-in" style="--d:.08s">
<rect x="50" y="70" width="120" height="70" rx="10" fill="rgba(148,163,184,0.12)" stroke="#64748b"/>
<text x="110" y="100" text-anchor="middle" fill="#94a3b8" style="font-size:12px" font-weight="700">Day −3</text>
<text x="110" y="120" text-anchor="middle" fill="#64748b" style="font-size:10px">older chunk</text>
<rect x="185" y="70" width="120" height="70" rx="10" fill="rgba(148,163,184,0.12)" stroke="#64748b"/>
<text x="245" y="100" text-anchor="middle" fill="#94a3b8" style="font-size:12px" font-weight="700">Day −2</text>
<text x="245" y="120" text-anchor="middle" fill="#64748b" style="font-size:10px">older chunk</text>
<rect x="320" y="70" width="120" height="70" rx="10" fill="rgba(148,163,184,0.16)" stroke="#94a3b8"/>
<text x="380" y="100" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Day −1</text>
<text x="380" y="120" text-anchor="middle" fill="#94a3b8" style="font-size:10px">older chunk</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="455" y="55" width="150" height="90" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="530" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Today</text>
<text x="530" y="118" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">recent chunk</text>
<ScArrow :x1="620" :y1="100" :x2="680" :y2="100" color="#5eead4" :width="2" flow />
<text x="780" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">New writes</text>
<text x="780" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ recent chunk</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="430" y="40" width="200" height="125" rx="14" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 4"/>
<text x="530" y="30" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Last-hour query window</text>
</g>
</svg>

<div class="mt-1" style="font-size: 0.72rem; color:#93a6bd; text-align: center">Examples: TimescaleDB hypertables · Prometheus initial ~2-hour blocks — durations vary by system</div>
<!--
<div dir="rtl" lang="fa">

ذخیره رو بر اساس زمان تکه‌تکه کنید. تکه‌های قدیمی‌تر این‌ورن، تکه‌ی تازه اون‌ور. نوشتن‌های جدید می‌رن تو تکه‌ی تازه. با کلیک، پنجره‌ی ⁨query⁩ ساعت اخیر رو می‌بینید. فقط تکه‌های مرتبط خونده می‌شن و بقیه ⁨prune⁩ می‌شن.

مثال‌های منبع: ⁨TimescaleDB hypertables⁩، و بلاک‌های اولیه‌ی حدوداً دوساعته‌ی ⁨Prometheus⁩. طول تکه تو همه‌ی سیستم‌ها یکی نیست. ایده همون پارتیشن زمانیه.

</div>
-->

---
layout: default
class: sc
section: Reads
---

<div class="sc-kicker">Read Path</div>

# Read What the Query Needs

<div class="sc-lead" style="font-size: 0.86rem">Series-local, time-ordered reads · Column-oriented values in many systems · avg(cpu) → CPU values</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Sequential series stream</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<line x1="20" y1="70" x2="380" y2="70" stroke="#2a3f5c" stroke-width="1.5"/>
<circle cx="50" cy="55" r="8" fill="#5eead4"/>
<circle cx="120" cy="40" r="8" fill="#5eead4"/>
<circle cx="190" cy="60" r="8" fill="#5eead4"/>
<circle cx="260" cy="35" r="8" fill="#5eead4"/>
<circle cx="330" cy="50" r="8" fill="#5eead4"/>
<ScArrow :points="[[50,55],[120,40],[190,60],[260,35],[330,50]]" color="#5eead4" :width="2" flow />
<text x="200" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">range scan in order</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Adjacent columns</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<rect x="40" y="25" width="140" height="80" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="110" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">timestamps</text>
<text x="110" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">t1 t2 t3 …</text>
<rect x="220" y="25" width="140" height="80" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="290" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">CPU values</text>
<text x="290" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">65 72 58 …</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

خوندن باید همون چیزی باشه که ⁨query⁩ می‌خواد. چون نقطه‌های یه ⁨Series⁩ به ترتیب زمان ذخیره می‌شن، ⁨range scan⁩ کارآمده. خیلی از سیستم‌ها مقدارها رو ستونی کنار هم نگه می‌دارن. پس برای ⁨avg(cpu)⁩ بیشتر ستون مقدارهای ⁨CPU⁩ رو می‌خونید، نه کل ردیف‌های پهن رو.

مرتب بودن به ⁨scan⁩ کمک می‌کنه. هم‌جنس بودن مقدارها هم به ⁨aggregate⁩ کمک می‌کنه، هم به ⁨Compression⁩. اسلاید بعد دقیقاً فشرده‌سازی زمان‌مهرهاست.

</div>
-->

---
layout: default
class: sc
section: Compression
---

<div class="sc-kicker">Compression</div>

# Compress Timestamps

<div class="sc-lead" style="font-size: 0.86rem">First timestamp in full · Then intervals · Then changes of intervals · Delta-of-delta</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<text x="40" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">gaps</text>
<rect x="120" y="18" width="160" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="200" y="44" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800" class="sc-mono">10s, 10s, 10s, 11s…</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<text x="40" y="100" fill="#93a6bd" style="font-size:13px" font-weight="700">Δ</text>
<rect x="120" y="78" width="280" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="260" y="104" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800" class="sc-mono">10, 10, 10, 11</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<text x="40" y="160" fill="#93a6bd" style="font-size:13px" font-weight="700">ΔΔ</text>
<rect x="120" y="138" width="320" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="280" y="164" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800" class="sc-mono">0, 0, +1</text>
<text x="480" y="164" fill="#a7f3d0" style="font-size:14px" font-weight="700">Delta-of-delta</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#d5e0ee">Regular samples → many zeros · Timing jitter → a few extra bits</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای فشردن ⁨timestamp⁩ها، اولین زمان رو کامل نگه می‌دارید. بعد فاصله‌ها رو، یعنی ⁨Delta⁩. بعد تغییر همون فاصله‌ها رو، یعنی ⁨Delta-of-delta⁩. با کلیک‌ها این سه ردیف رو ببینید. فاصله‌های ⁨10s, 10s, 10s, 11s⁩. بعد ⁨Δ: 10, 10, 10, 11⁩. بعد ⁨ΔΔ: 0, 0, +1⁩.

نمونه‌های منظم اغلب صفر می‌دن. لرزش زمان‌بندی فقط چند بیت اضافه می‌خواد. اسلاید بعد همین ایده رو برای مقدارها با ⁨XOR⁩ می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Compression
---

<div class="sc-kicker">Compression</div>

# Compress Values with XOR

<div class="sc-lead" style="font-size: 0.86rem">Previous value XOR current value · Unchanged → XOR = 0 · Changed bits → encode the difference</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<text x="60" y="40" fill="#93a6bd" style="font-size:12px">previous</text>
<rect x="60" y="55" width="360" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="80" y="78" fill="#64748b" style="font-size:13px" class="sc-mono">████████</text>
<text x="175" y="78" fill="#bae6fd" style="font-size:13px" class="sc-mono" font-weight="800">████████</text>
<text x="270" y="78" fill="#64748b" style="font-size:13px" class="sc-mono">████</text>
<text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">shared leading bits</text>
</g>
<g class="sc-in" style="--d:.12s">
<text x="500" y="40" fill="#93a6bd" style="font-size:12px">current</text>
<rect x="500" y="55" width="360" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="520" y="78" fill="#64748b" style="font-size:13px" class="sc-mono">████████</text>
<text x="615" y="78" fill="#99f6e4" style="font-size:13px" class="sc-mono" font-weight="800">████████</text>
<text x="710" y="78" fill="#fde68a" style="font-size:13px" class="sc-mono">██░░</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="200" y="145" width="520" height="45" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="460" y="173" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">XOR difference → encode only what changed</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ایده‌ی فشرده‌سازی به سبک ⁨Gorilla⁩ برای مقدارها اینه. مقدار قبلی رو با مقدار فعلی ⁨XOR⁩ کنید. اگه مقدار عوض نشده، نتیجه‌ی ⁨XOR⁩ صفره و خیلی ارزون ذخیره می‌شه. اگه بیت‌های مشترک زیاد باشن، فقط تفاوت رو ⁨encode⁩ می‌کنید.

روی اسلاید دو الگوی بیتی شماتیک رو ببینید. بیت‌های مشترک برجسته‌ان. با کلیک پیام "فقط تغییر رو کد کن" میاد. صرفه‌جویی واقعی به خودِ مقدارها بستگی داره، نه به یه عدد ثابت.

</div>
-->

---
layout: default
class: sc
section: Compression
---

<div class="sc-kicker">Compression</div>

# Compression: Benefit and Boundary

<div class="sc-lead" style="font-size: 0.84rem">Illustrative figures from reported / production-style data — not universal guarantees</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<text x="80" y="30" fill="#fecaca" style="font-size:12px" font-weight="700">Uncompressed</text>
<rect x="80" y="45" width="320" height="40" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">timestamp + value · 16 bytes</text>
</g>
<g class="sc-in" style="--d:.1s">
<text x="80" y="115" fill="#a7f3d0" style="font-size:12px" font-weight="700">Often after compression</text>
<rect x="80" y="130" width="80" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="120" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">1–2 B</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="480" y="50" width="400" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="680" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Gorilla report ≈ 1.37 bytes / point</text>
<text x="680" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">(its production data)</text>
<text x="680" y="132" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Depends on the data</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem; text-align: center">
<div style="font-size: 0.74rem; color:#bae6fd">Also used: dictionary encoding</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.7rem; text-align: center">
<div style="font-size: 0.74rem; color:#e9d5ff">Also used: run-length encoding</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

نوار قبل و بعد رو با قید ببینید. ⁨timestamp⁩ به‌علاوه‌ی مقدار، بدون فشرده‌سازی، حدود ۱۶ بایت. بعد از فشرده‌سازی اغلب حدود ۱ تا ۲ بایت برای هر نقطه. گزارش ⁨Gorilla⁩ روی داده‌ی ⁨production⁩ خودش حدود ⁨1.37⁩ بایت برای هر نقطه رو گفته. این تضمین جهانی نیست. به داده بستگی داره.

متریک‌های منظم و ⁨Tag⁩های پایدار بهتر فشرده می‌شن تا ⁨event⁩های نامنظم. کنارش ⁨dictionary encoding⁩ و ⁨run-length encoding⁩ هم رایجن. نتیجه‌ی عملی: فضای کمتر، و خوندن دیسک کمتر.

</div>
-->

---
layout: default
class: sc
section: Retention
---

<div class="sc-kicker">Lifecycle</div>

# Retention: Drop Old Chunks

<div class="sc-lead" style="font-size: 0.86rem">Retain raw data: 15 days · Dropping a time partition beats deleting points one by one</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Plain table</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="20" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="55" y="39" text-anchor="middle" fill="#fecaca" style="font-size:11px">row</text>
<rect x="100" y="20" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="135" y="39" text-anchor="middle" fill="#fecaca" style="font-size:11px">row</text>
<rect x="180" y="20" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="215" y="39" text-anchor="middle" fill="#fecaca" style="font-size:11px">row</text>
<ScArrow :x1="270" :y1="34" :x2="310" :y2="34" color="#fb7185" :width="2" />
<text x="340" y="30" fill="#fecaca" style="font-size:11px" font-weight="700">delete</text>
<text x="340" y="48" fill="#fda4af" style="font-size:10px">+ indexes</text>
<text x="200" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="600">row-by-row work</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.5rem">Time chunks</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="30" y="25" width="100" height="55" rx="10" fill="rgba(148,163,184,0.2)" stroke="#94a3b8" stroke-dasharray="4 3"/>
<text x="80" y="50" text-anchor="middle" fill="#94a3b8" style="font-size:12px" font-weight="700">expired</text>
<text x="80" y="68" text-anchor="middle" fill="#64748b" style="font-size:10px">chunk</text>
<ScArrow :x1="145" :y1="52" :x2="185" :y2="52" color="#34d399" :width="2" flow />
<rect x="210" y="25" width="150" height="55" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="285" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">drop chunk</text>
</svg>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div class="sc-mono" style="font-size: 0.78rem; color:#99f6e4">--storage.tsdb.retention.time=15d</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Retention⁩ لازمه، چون فضای دیسک محدوده و داده‌ی خیلی قدیمی ارزش عملی کمتری داره. یه کارت درد جدول معمولی رو نشون می‌ده: حذف ردیف‌به‌ردیف و آپدیت ⁨Index⁩ها. با کلیک، کارت تکه‌های زمانی رو ببینید. تکه‌ی منقضی‌شده رو یکجا ⁨drop⁩ می‌کنید.

مثال ⁨config⁩ منبع: ⁨--storage.tsdb.retention.time=15d⁩ برای نگه داشتن داده‌ی خام پانزده روز. حذف پارتیشن زمانی خیلی ارزون‌تر از حذف تک‌تک نقطه‌هاست.

</div>
-->

---
layout: default
class: sc
section: Downsample
---

<div class="sc-kicker">Lifecycle</div>

# Downsample for the Long View

<div class="sc-lead" style="font-size: 0.84rem">Example retention periods — not fixed product defaults · Recent detail vs long-term trends</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="40" width="250" height="130" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="155" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Raw · 10s</text>
<text x="155" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">keep 7 days</text>
<ScArrow :x1="55" :y1="130" :x2="255" :y2="130" color="#5eead4" :width="3" flow />
<circle cx="70" cy="130" r="3" fill="#5eead4"/>
<circle cx="100" cy="125" r="3" fill="#5eead4"/>
<circle cx="130" cy="135" r="3" fill="#5eead4"/>
<circle cx="160" cy="128" r="3" fill="#5eead4"/>
<circle cx="190" cy="132" r="3" fill="#5eead4"/>
<circle cx="220" cy="126" r="3" fill="#5eead4"/>
<text x="155" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">8,640 pts/day</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<ScArrow :x1="290" :y1="105" :x2="330" :y2="105" color="#f4c14a" :width="2" flow />
<rect x="350" y="40" width="250" height="130" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="475" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1-minute summaries</text>
<text x="475" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px">keep 30 days</text>
<ScArrow :x1="380" :y1="130" :x2="570" :y2="130" color="#f4c14a" flow />
<circle cx="410" cy="130" r="4" fill="#f4c14a"/>
<circle cx="475" cy="125" r="4" fill="#f4c14a"/>
<circle cx="540" cy="132" r="4" fill="#f4c14a"/>
<text x="475" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">1,440 pts/day</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<ScArrow :x1="610" :y1="105" :x2="650" :y2="105" color="#7dd3fc" :width="2" flow />
<rect x="670" y="40" width="220" height="130" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="780" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1-hour summaries</text>
<text x="780" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:12px">keep 1 year+</text>
<ScArrow :x1="710" :y1="130" :x2="850" :y2="130" color="#7dd3fc" :width="2" flow />
<circle cx="740" cy="130" r="5" fill="#7dd3fc"/>
<circle cx="820" cy="128" r="5" fill="#7dd3fc"/>
<text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">24 pts/day</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Downsampling⁩ یعنی داده‌ی خام رو برای افق کوتاه نگه می‌دارید، و برای افق بلند خلاصه می‌سازید. روی اسلاید اول لایه‌ی خام رو می‌بینید. هر ۱۰ ثانیه تا ۷ روز، حدود ⁨8,640⁩ نقطه در روز. با کلیک اول خلاصه‌ی دقیقه‌ای میاد. حدود ⁨1,440⁩ نقطه در روز تا ۳۰ روز. با کلیک دوم خلاصه‌ی ساعتی میاد. ⁨24⁩ نقطه در روز تا یه سال و بیشتر.

این دوره‌های نگه‌داری مثالن، نه پیش‌فرض ثابت محصول. ایده‌ی کلیدی: جزئیات تازه در برابر روند بلندمدت.

</div>
-->

---
layout: default
class: sc
section: Rollups
---

<div class="sc-kicker">Rollups</div>

# Rollups Need the Right Summary

<div class="sc-lead" style="font-size: 0.84rem">average + minimum + maximum · Keep sample_count (or sums) · Latency: average alone hides slow requests</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="200" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="140" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Group A</text>
<text x="140" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">avg = 10 · n = 100</text>
<text x="140" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:11px">large sample</text>
<rect x="270" y="45" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="350" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Group B</text>
<text x="350" y="98" text-anchor="middle" fill="#fde68a" style="font-size:12px">avg = 50 · n = 10</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<ScArrow :x1="450" :y1="80" :x2="500" :y2="80" color="#7dd3fc" :width="2" flow />
<rect x="520" y="25" width="360" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="700" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Combined rollup</text>
<text x="700" y="82" text-anchor="middle" fill="#fecaca" style="font-size:12px">wrong: (10+50)/2 = 30</text>
<text x="700" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">right: use counts / sums → ≈ 13.6</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#e9d5ff">For latency shape: histograms / percentile sketches — not average alone</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای ⁨Rollup⁩ درست، میانگین به‌تنهایی کافی نیست. حداقل و حداکثر رو هم نگه دارید. مهم‌تر از اون، ⁨sample_count⁩ یا مجموع‌ها رو حفظ کنید تا میانگین‌های ترکیبی درست ساخته بشن. روی اسلاید دو گروه با اندازه‌ی نابرابر رو ببینید. با کلیک، اشتباهِ میانگینِ میانگین‌ها در برابر محاسبه‌ی وزن‌دار با شمارش نمونه‌ها روشن می‌شه.

برای تأخیر درخواست، میانگین تنها درخواست‌های کند رو قایم می‌کنه. شکل توزیع رو با ⁨histogram⁩ یا ⁨percentile sketches⁩ نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Queries
---

<div class="sc-kicker">Queries</div>

# Query by Time Bucket

<div class="sc-lead" style="font-size: 0.86rem">Last 6 hours · 5-minute buckets · Average CPU per bucket · Filter: region = 'us-east'</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<line x1="60" y1="160" x2="700" y2="160" stroke="#2a3f5c" stroke-width="2"/>
<!-- samples -->
<circle cx="90" cy="120" r="3" fill="#5eead4"/>
<circle cx="110" cy="100" r="3" fill="#5eead4"/>
<circle cx="130" cy="110" r="3" fill="#5eead4"/>
<circle cx="180" cy="90" r="3" fill="#5eead4"/>
<circle cx="200" cy="105" r="3" fill="#5eead4"/>
<circle cx="250" cy="80" r="3" fill="#5eead4"/>
<circle cx="280" cy="95" r="3" fill="#5eead4"/>
<circle cx="330" cy="70" r="3" fill="#5eead4"/>
<circle cx="360" cy="85" r="3" fill="#5eead4"/>
<circle cx="410" cy="60" r="3" fill="#5eead4"/>
<circle cx="450" cy="75" r="3" fill="#5eead4"/>
<circle cx="500" cy="55" r="3" fill="#5eead4"/>
<circle cx="540" cy="70" r="3" fill="#5eead4"/>
<circle cx="590" cy="50" r="3" fill="#5eead4"/>
<circle cx="640" cy="65" r="3" fill="#5eead4"/>
</g>
<g v-click class="sc-in" style="--d:.04s">
<rect x="75" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="165" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="255" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="345" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="435" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="525" y="40" width="80" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<rect x="615" y="40" width="70" height="120" rx="6" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="3 2"/>
<text x="380" y="30" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">5-minute buckets</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<ScArrow :points="[[115,110],[205,95],[295,85],[385,75],[475,65],[565,58],[650,55]]" color="#f4c14a" flow />
<circle cx="115" cy="110" r="5" fill="#f4c14a"/>
<circle cx="295" cy="85" r="5" fill="#f4c14a"/>
<circle cx="475" cy="65" r="5" fill="#f4c14a"/>
<circle cx="650" cy="55" r="5" fill="#f4c14a"/>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="730" y="50" width="170" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="815" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Filter</text>
<text x="815" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" class="sc-mono">region=us-east</text>
<text x="815" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">narrow series</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Dashboard⁩ معمولاً بازه‌ای مثل شش ساعت اخیر رو می‌خواد. نمونه‌ها رو می‌ریزه تو سطل‌های پنج‌دقیقه‌ای، و میانگین ⁨CPU⁩ هر سطل رو به‌صورت یه خط زمانی می‌کشه. با کلیک اول سطل‌ها میان. با کلیک دوم میانگین‌های سطل به نمودار تبدیل می‌شن.

فیلتر ⁨Tag⁩ — مثلاً ⁨region = 'us-east'⁩ — قبل از ⁨aggregate⁩، ⁨Series⁩های مرتبط رو تنگ می‌کنه تا فقط همونا وارد محاسبه بشن.

</div>
-->

---
layout: default
class: sc
section: Rates
---

<div class="sc-kicker">Queries</div>

# Turn Counters into Rates

<div class="sc-lead" style="font-size: 0.86rem">Totals inform less than rates · Lookback window ≠ dashboard display range</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="60" y="40" width="220" height="90" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="170" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">10:00:00</text>
<text x="170" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800" class="sc-mono">12,000</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="300" :y1="85" :x2="360" :y2="85" color="#5eead4" flow />
<text x="336" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px">10 s</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="390" y="40" width="220" height="90" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="500" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">10:00:10</text>
<text x="500" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800" class="sc-mono">12,500</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<ScArrow :x1="630" :y1="85" :x2="680" :y2="85" color="#f4c14a" flow />
<rect x="700" y="40" width="190" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="795" y="75" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">rate</text>
<text x="795" y="105" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">50 req/s</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#d5e0ee">(12,500 − 12,000) / 10 s = 50 requests/s · Lookback window: <span class="sc-mono" style="color:#99f6e4">[5m]</span></div>
</div>
<!--
<div dir="rtl" lang="fa">

کل درخواست‌های سرو‌شده کمتر از "درخواست بر ثانیه" بهتون می‌گه. دو تا خوندن شمارنده رو ببینید. از ⁨12,000⁩ در ⁨10:00:00⁩ به ⁨12,500⁩ در ⁨10:00:10⁩. با کلیک نرخ ⁨50 requests/s⁩ میاد. تفاضل تقسیم بر زمان سپری‌شده.

پنجره‌ی ⁨lookback⁩ برای محاسبه‌ی نرخ — مثلاً ⁨[5m]⁩ — با بازه‌ی کلی نمایش ⁨Dashboard⁩ یکی نیست. یکی برای مشتق گرفتنه، اون یکی برای محدوده‌ی نموداره.

</div>
-->

---
layout: default
class: sc
section: Ingestion
---

<div class="sc-kicker">Ingestion</div>

# High-Volume Ingestion

<div class="sc-lead" style="font-size: 0.86rem">Batch many points per request · Push vs pull are both common</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Push · e.g. InfluxDB commonly</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<rect x="20" y="40" width="120" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="80" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">App / agent</text>
<ScArrow :x1="150" :y1="65" :x2="210" :y2="65" color="#f4c14a" flow />
<rect x="235" y="40" width="145" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="307" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Database</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Pull · e.g. Prometheus</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<rect x="20" y="40" width="145" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="92" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Database</text>
<ScArrow :x1="175" :y1="65" :x2="230" :y2="65" color="#5eead4" flow />
<rect x="255" y="40" width="125" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="317" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">/metrics</text>
<text x="317" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">scrape</text>
</svg>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#d5e0ee">Batching cuts overhead · Scrape failure can signal an unavailable target · Push fits short-lived / hard-to-reach sources</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای حجم بالا، خیلی از نقطه‌ها رو تو یه درخواست ⁨batch⁩ بفرستید تا ⁨overhead⁩ شبکه و پروتکل کم بشه. دو مسیر رو کنار هم ببینید. ⁨Push⁩: اپلیکیشن یا ⁨agent⁩ به دیتابیس می‌نویسه، و ⁨InfluxDB⁩ اغلب این‌جوریه. ⁨Pull⁩: خودِ دیتابیس ⁨/metrics⁩ رو ⁨scrape⁩ می‌کنه، مثل ⁨Prometheus⁩.

شکست ⁨scrape⁩ می‌تونه نشانه‌ی مفیدی باشه که هدف در دسترس نیست. مزیت ⁨Push⁩ برای منبع‌های کوتاه‌عمر یا سخت‌دسترس روشن‌تره.

</div>
-->

---
layout: default
class: sc
section: Late Data
---

<div class="sc-kicker">Edge Cases</div>

# What If Data Arrives Late?

<div class="sc-lead" style="font-size: 0.86rem">Event timestamp &lt; arrival time · Out-of-order writes · Previously calculated rollups may need correction</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<line x1="80" y1="140" x2="840" y2="140" stroke="#2a3f5c" stroke-width="2"/>
<text x="860" y="145" fill="#93a6bd" style="font-size:11px">time</text>
<circle cx="180" cy="100" r="8" fill="#5eead4"/>
<circle cx="320" cy="85" r="8" fill="#5eead4"/>
<circle cx="460" cy="95" r="8" fill="#5eead4"/>
<circle cx="700" cy="70" r="8" fill="#5eead4"/>
<text x="180" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t1</text>
<text x="320" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t2</text>
<text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t3</text>
<text x="700" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">now</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<ScArrow :points="[[700,50],[580,20],[400,55]]" color="#fb7185" :width="2" dashed />
<circle cx="390" cy="100" r="10" fill="#fb7185"/>
<text x="390" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">late sample</text>
<text x="390" y="50" text-anchor="middle" fill="#fda4af" style="font-size:11px">event time &lt; arrival</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#d5e0ee">Reconnecting device example · Distinguishes when a reading occurred from when it arrived</div>
</div>
<!--
<div dir="rtl" lang="fa">

گاهی داده دیر می‌رسه. دستگاه قطع می‌شه و بعد از وصل شدن دوباره، اندازه‌گیری‌های قدیمی رو می‌فرسته. زمان ⁨event⁩ از زمان ورود جداست. با کلیک نمونه‌ی دیررس رو ببینید که روی محور زمان تو جای زودتر — بین نقطه‌های قبلی — جا می‌گیره. یعنی نوشتن ⁨out-of-order⁩.

⁨out-of-order⁩ بودن می‌تونه کارایی ⁨ingestion⁩ رو پایین بیاره. و اگه از قبل ⁨rollup⁩ ساخته باشید، ممکنه لازم بشه اصلاحش کنید.

</div>
-->

---
layout: default
class: sc
section: Cardinality
---

<div class="sc-kicker">Trade-offs</div>

# Cardinality: The Tag Trap

<div class="sc-lead" style="font-size: 0.84rem">Series = unique metric + tag combination · High cardinality inflates indexes and memory</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="30" y="70" width="140" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="100" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">host</text>
<text x="100" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">10,000</text>
</g>
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="180" :y1="105" :x2="210" :y2="105" color="#94a3b8" :width="2" />
<rect x="220" y="55" width="170" height="100" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="305" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">host + region</text>
<text x="305" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">still ~10,000</text>
<text x="305" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:10px">if one region / host</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="400" :y1="105" :x2="430" :y2="105" color="#f4c14a" :width="2" />
<rect x="440" y="40" width="180" height="120" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="530" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">+ user_id</text>
<text x="530" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">potentially huge</text>
<text x="530" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:10px">bound depends on</text>
<text x="530" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:10px">real combinations</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<ScArrow :x1="630" :y1="105" :x2="660" :y2="105" color="#fb7185" :width="2" />
<rect x="670" y="30" width="220" height="140" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185"/>
<text x="780" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">request_id</text>
<text x="780" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">≈ one series / request</text>
<text x="780" y="120" text-anchor="middle" fill="#fda4af" style="font-size:11px">prefer logs / traces</text>
<text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:10px">not metric tags</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تله‌ی ⁨Tag⁩ اینه. هر ترکیب یکتای متریک و ⁨Tag⁩ یه ⁨Series⁩ جدیده. ⁨host⁩ به‌تنهایی ده‌هزار ⁨Series⁩ می‌سازه. ⁨host + region⁩ اگه هر میزبان یه ⁨region⁩ داشته باشه هنوز حدود همونه. ولی ⁨user_id⁩ می‌تونه خیلی بزرگ بشه. و اگه از کران ترکیبی ⁨host × user_id⁩ تا حدود صد میلیارد حرف می‌زنید، اون رو صریح بگید به‌عنوان کران بالای ممکن، نه تعداد قطعی ⁨Series⁩های واقعی. بستگی داره کدوم ترکیب‌ها واقعاً رخ بدن.

با کلیک ⁨request_id⁩ رو ببینید. تقریباً یه ⁨Series⁩ برای هر درخواست. معمولاً جاش ⁨logs⁩ یا ⁨traces⁩ـه، نه ⁨Tag⁩ متریک. ⁨Tag⁩های کران‌دار انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Time-Series DB or Relational DB?

<div class="sc-lead" style="font-size: 0.84rem">A workload choice — relational databases can store timestamps; specialization pays at scale</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<line x1="80" y1="100" x2="840" y2="100" stroke="#2a3f5c" stroke-width="3"/>
<circle cx="150" cy="100" r="14" fill="#7dd3fc"/>
<circle cx="460" cy="100" r="14" fill="#f4c14a"/>
<circle cx="770" cy="100" r="14" fill="#5eead4"/>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="40" y="20" width="220" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="150" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Small volume</text>
<text x="150" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">table + time index</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="340" y="130" width="240" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="460" y="155" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">TimescaleDB</text>
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">PostgreSQL extension</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="660" y="20" width="240" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="780" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">At scale</text>
<text x="780" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">chunks · compression · rollups</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

این طیف تصمیم رو به‌عنوان انتخاب ⁨workload⁩ ببینید، نه این ادعا که دیتابیس رابطه‌ای نمی‌تونه سری‌زمانی نگه داره. تو حجم کم، یه جدول ⁨timestamp⁩ با ⁨Index⁩ زمانی ممکنه کافی باشه. تو مقیاس بالا، تکه‌های زمانی، ⁨Compression⁩، ⁨Retention⁩ و ⁨rollup⁩ ارزش تخصصی شدن رو می‌سازن.

وسط طیف: ⁨TimescaleDB⁩ به‌عنوان ⁨extension⁩ ⁨PostgreSQL⁩. پل ⁨SQL⁩ و مدل رابطه‌ای با قابلیت‌های سری‌زمانی.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Use Cases</div>

# Where It Fits

<div class="sc-lead" style="font-size: 0.84rem">Continuous timestamped measurements queried by time</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="40" width="140" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="90" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Monitoring</text>
<rect x="180" y="40" width="100" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="230" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">IoT</text>
<rect x="300" y="40" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="380" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Market data</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="470" :y1="75" :x2="520" :y2="75" color="#94a3b8" :width="2" />
<path d="M545 40 L700 55 L850 35 L850 115 L700 100 L545 115 Z" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="700" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">timestamped stream</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.76rem; color:#d5e0ee">Also: product analytics · energy usage</div>
</div>
<div class="sc-card bad" style="padding: 0.4rem 0.7rem">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:600">Not for frequently updated records or multi-record transactions</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

الگوی مشترک همه‌ی این کاربردها یکیه. اندازه‌گیری‌های زمان‌دار پیوسته که بر اساس زمان ⁨query⁩ می‌شن. مانیتورینگ، ⁨IoT⁩، داده‌ی بازار مالی، تحلیل محصول، مصرف انرژی. همه‌شون به جریان ⁨timestamp⁩ می‌ریزن.

اون‌ور ماجرا: پروفایل کاربر، وضعیت سفارش، و تراکنش‌های رابطه‌ای چندردیفی. اینا جای آپدیت مکرر و تراکنش پیچیده‌ان، نه تخصص سری‌زمانی. جا برای هشدار روی اسلاید بازه. اون رو با مکث بخونید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# The Mental Model

<div class="sc-lead" style="font-size: 0.82rem">Series → Time chunks → Compression → Retention + Downsampling → Time-based queries</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="15" y="35" width="130" height="55" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="80" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Series</text>
<ScArrow :x1="150" :y1="62" :x2="175" :y2="62" color="#94a3b8" :width="2" />
<rect x="180" y="35" width="130" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="245" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Time chunks</text>
<ScArrow :x1="315" :y1="62" :x2="340" :y2="62" color="#94a3b8" :width="2" />
<rect x="345" y="35" width="140" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="415" y="68" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Compression</text>
<ScArrow :x1="490" :y1="62" :x2="515" :y2="62" color="#94a3b8" :width="2" />
<rect x="520" y="35" width="180" height="55" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="610" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Retention +</text>
<text x="610" y="76" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Downsampling</text>
<ScArrow :x1="705" :y1="62" :x2="730" :y2="62" color="#94a3b8" :width="2" />
<rect x="735" y="35" width="165" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="817" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Time queries</text>
</g>
</svg>

<div class="sc-card bad mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Watch cardinality</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">What should be a tag, a value, or a log?</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل ذهنی فصل رو جمع کنیم. ⁨Series⁩ به‌عنوان واحد هویت. تکه‌های زمانی برای نوشتن و ⁨prune⁩. ⁨Compression⁩ برای فضا و خوندن. ⁨Retention⁩ و ⁨Downsampling⁩ برای چرخه‌ی عمر. و ⁨query⁩های زمان‌محور برای ⁨Dashboard⁩ و نرخ. متریک‌ها رو از رکوردهای اصلی کسب‌وکار تو دیتابیس رابطه‌ای جدا نگه دارید.

هشدار ⁨cardinality⁩ رو جدی بگیرید. با کلیک سؤال پایانی رو بخونید. این شناسه باید ⁨Tag⁩ باشه، مقدار باشه، یا بهتره تو ⁨log⁩ بشینه؟ ممنون که تا آخر همراه بودید.

</div>
-->
