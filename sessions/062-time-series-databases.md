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

سلام و خوش اومدید به جلسه‌ی شصت‌ودوم. موضوع امروز ⁨Time-Series Databases⁩ است: اندازه‌گیری‌های زمان‌مهر در مقیاس.

سؤال مرکزی این فصل ساده است: وقتی اندازه‌گیری‌ها پیوسته از راه می‌رسند—مصرف ⁨CPU⁩، سنسور، قیمت، درخواست ⁨API⁩—چرا یک روش تخصصی برای ذخیره و پرسش لازم می‌شود؟ روی اسلاید مسیر آموزش را ببینید: از ⁨Series⁩ تا ذخیره‌سازی، فشرده‌سازی، چرخه‌ی عمر داده، پرسش‌ها، و معامله‌ها.

در حدود دوازده تا پانزده دقیقه این مسیر را قدم‌به‌قدم می‌رویم.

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
<path d="M120 90 H165" stroke="#5eead4" stroke-width="2"/>
<polygon points="165,85 177,90 165,95" fill="#5eead4"/>
<rect x="185" y="35" width="200" height="120" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="285" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">4 metrics</text>
<text x="220" y="88" fill="#d5e0ee" style="font-size:11px" class="sc-mono">CPU · mem</text>
<text x="220" y="110" fill="#d5e0ee" style="font-size:11px" class="sc-mono">disk · net</text>
<text x="285" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">every 10 s</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M395 95 H440" stroke="#f4c14a" stroke-width="2"/>
<polygon points="440,90 452,95 440,100" fill="#f4c14a"/>
<line x1="470" y1="170" x2="890" y2="170" stroke="#2a3f5c" stroke-width="2"/>
<path d="M480 140 L540 100 L600 120 L660 70 L720 90 L780 55 L850 80" fill="none" stroke="#f4c14a" stroke-width="2.2"/>
<circle cx="540" cy="100" r="4" fill="#f4c14a"/>
<circle cx="660" cy="70" r="4" fill="#f4c14a"/>
<circle cx="780" cy="55" r="4" fill="#f4c14a"/>
<text x="680" y="195" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">expanding timeline of samples</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسئله‌ی مانیتورینگ را باز کنید: ده‌هزار سرور، هر کدام چهار متریک—⁨CPU⁩، حافظه، دیسک، شبکه—و هر ده ثانیه یک نمونه. جریان پیوسته‌ی اندازه‌گیری‌ها به‌سرعت به میلیاردها ردیف می‌رسد.

اگر همه‌چیز را در یک جدول بزرگ معمولی بریزید، ایندکس‌ها باد می‌کنند، پرسش‌های بازه‌ی زمانی سنگین می‌شوند، و حذف ردیف‌به‌ردیفِ داده‌های قدیمی دردناک است. همین درد، انگیزه‌ی پایگاه سری‌زمانی است.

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
<path d="M200 70 V103" stroke="#5eead4" stroke-width="1.5" stroke-dasharray="3 3"/>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="300" y="155" width="160" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="380" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Rarely updated</text>
<path d="M380 155 V117" stroke="#7dd3fc" stroke-width="1.5" stroke-dasharray="3 3"/>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="480" y="20" width="200" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="580" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Range queries</text>
<text x="580" y="58" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">+ aggregates</text>
<path d="M560 70 V103" stroke="#f4c14a" stroke-width="1.5" stroke-dasharray="3 3"/>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="660" y="155" width="200" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="760" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Recent data matters most</text>
<path d="M740 155 V117" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3 3"/>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

داده‌ی سری‌زمانی اندازه‌گیری‌های زمان‌مهر است: مانیتورینگ سرور، سنسورهای ⁨IoT⁩، قیمت‌های بازار، شمارنده‌ی درخواست ⁨API⁩. چهار ویژگی تکراری را دور محور زمان ببینید: نوشتن عمدتاً الحاق است، به‌روزرسانی نقاط قدیمی نادر است، پرسش‌ها بازه‌ای و تجمیعی‌اند، و داده‌ی اخیر معمولاً مهم‌تر از گذشته‌ی دور است.

بهینه‌سازی‌های بعدی—تکه‌بندی زمانی، فشرده‌سازی، نگه‌داری، کاهش وضوح—همگی از همین شکل داده می‌آیند.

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

یک نقطه‌ی داده را باز کنید: نام متریک—اینجا ⁨cpu_usage⁩؛ زمان وقوع؛ مقدار یا فیلد—⁨65.0⁩؛ و برچسب‌ها یا ⁨Tags⁩ که معمولاً ایندکس می‌شوند—⁨host=server42⁩ و ⁨region=us-east⁩. برچسب‌ها را از خودِ مقدار اندازه‌گیری جدا نگه دارید؛ آن‌ها هویت سری را می‌سازند، نه عدد را.

برخی پایگاه‌ها اجازه‌ی چند فیلد در یک نقطه را هم می‌دهند، ولی ایده‌ی اصلی همین چهار بخش است.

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
<path d="M60 55 L140 40 L220 50 L300 35 L380 45 L460 30 L540 42 L620 28 L700 38 L780 25" fill="none" stroke="#5eead4" stroke-width="2"/>
<circle cx="140" cy="40" r="4" fill="#5eead4"/>
<circle cx="380" cy="45" r="4" fill="#5eead4"/>
<circle cx="620" cy="28" r="4" fill="#5eead4"/>
<text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">(t, v) → (t, v) → …</text>
</g>
<g class="sc-in" style="--d:.12s">
<text x="40" y="125" fill="#fde68a" style="font-size:13px" font-weight="800">server43</text>
<line x1="40" y1="155" x2="880" y2="155" stroke="#2a3f5c" stroke-width="1.5"/>
<path d="M60 145 L140 130 L220 148 L300 135 L380 150 L460 128 L540 142 L620 132 L700 145 L780 120" fill="none" stroke="#f4c14a" stroke-width="2"/>
<circle cx="140" cy="130" r="4" fill="#f4c14a"/>
<circle cx="380" cy="150" r="4" fill="#f4c14a"/>
<circle cx="620" cy="132" r="4" fill="#f4c14a"/>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یک ⁨Series⁩ برابر است با نام متریک به‌علاوه‌ی ترکیب مقادیر برچسب. روی اسلاید دو جریان موازی ببینید: ⁨server42⁩ و ⁨server43⁩—هر کدام یک سری جدا، مرتب‌شده بر اساس زمان، از جفت‌های ⁨(timestamp, value)⁩.

اگر مقدار یک برچسب عوض شود، سری جدیدی ساخته می‌شود. سری واحد مرکزی ذخیره‌سازی و ایندکس است؛ خیلی از بهینه‌سازی‌ها حول همین هویت می‌چرخند.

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
<path d="M620 100 H680" stroke="#5eead4" stroke-width="2"/>
<polygon points="680,95 692,100 680,105" fill="#5eead4"/>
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

ذخیره را بر اساس زمان تکه‌تکه کنید: تکه‌های قدیمی‌تر در سمت چپ، تکه‌ی اخیر در سمت راست. نوشتن‌های جدید به تکه‌ی اخیر می‌روند. با کلیک، پنجره‌ی پرسش «ساعت اخیر» را ببینید—فقط تکه‌های مرتبط خوانده می‌شوند و بقیه هرس می‌شوند.

مثال‌های منبع: ⁨TimescaleDB hypertables⁩ و بلاک‌های اولیه‌ی حدوداً دوساعته‌ی ⁨Prometheus⁩. مدت تکه در همه‌ی سیستم‌ها یکسان نیست؛ ایده همان پارتیشن زمانی است.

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
<path d="M20 70 H380" stroke="#2a3f5c" stroke-width="1.5"/>
<circle cx="50" cy="55" r="8" fill="#5eead4"/>
<circle cx="120" cy="40" r="8" fill="#5eead4"/>
<circle cx="190" cy="60" r="8" fill="#5eead4"/>
<circle cx="260" cy="35" r="8" fill="#5eead4"/>
<circle cx="330" cy="50" r="8" fill="#5eead4"/>
<path d="M50 55 L120 40 L190 60 L260 35 L330 50" fill="none" stroke="#5eead4" stroke-width="2"/>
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

خواندن باید همان چیزی باشد که پرسش می‌خواهد. چون نقاط یک سری به‌ترتیب زمان ذخیره می‌شوند، اسکن بازه‌ای کارآمد است. بسیاری از سیستم‌ها مقادیر را به‌صورت ستونی کنار هم نگه می‌دارند—پس برای ⁨avg(cpu)⁩ عمدتاً ستون مقادیر ⁨CPU⁩ را می‌خوانید، نه کل ردیف‌های پهن.

مرتب‌بودن به اسکن کمک می‌کند؛ هم‌جنس‌بودن مقادیر هم به تجمیع و هم به فشرده‌سازی کمک می‌کند. اسلاید بعد دقیقاً فشرده‌سازی زمان‌مهرهاست.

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

برای فشردن زمان‌مهرها، اولین زمان را کامل نگه می‌دارید؛ بعد فاصله‌ها را—⁨Delta⁩؛ بعد تغییرِ همان فاصله‌ها را—⁨Delta-of-delta⁩. با کلیک‌ها این سه ردیف را ببینید: فاصله‌های ⁨10s, 10s, 10s, 11s⁩، سپس ⁨Δ: 10, 10, 10, 11⁩، سپس ⁨ΔΔ: 0, 0, +1⁩.

نمونه‌های منظم اغلب صفر می‌دهند؛ لرزش زمان‌بندی چند بیت اضافه می‌خواهد. اسلاید بعد همین ایده را برای مقادیر با ⁨XOR⁩ می‌بینیم.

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

ایده‌ی فشرده‌سازی به‌سبک ⁨Gorilla⁩ برای مقادیر این است: مقدار قبلی را با مقدار فعلی ⁨XOR⁩ کنید. اگر مقدار عوض نشده، نتیجه‌ی ⁨XOR⁩ صفر است و بسیار ارزان ذخیره می‌شود. اگر بیت‌های مشترک زیاد باشند، فقط تفاوت را کد می‌کنید.

روی اسلاید دو الگوی بیتی شماتیک را ببینید—بیت‌های مشترک برجسته شده‌اند؛ با کلیک پیام «فقط تغییر را کد کن» ظاهر می‌شود. صرفه‌جویی واقعی به خودِ مقادیر بستگی دارد، نه به یک عدد ثابت.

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

نوار قبل و بعد را با قید ببینید: زمان‌مهر به‌علاوه‌ی مقدار بدون فشرده‌سازی حدود ۱۶ بایت؛ بعد از فشرده‌سازی اغلب حدود ۱ تا ۲ بایت برای هر نقطه. گزارش ⁨Gorilla⁩ روی داده‌ی پروداکشن خودش حدود ⁨1.37⁩ بایت برای هر نقطه را ذکر کرده—این تضمین جهانی نیست؛ به داده بستگی دارد.

متریک‌های منظم و برچسب‌های پایدار بهتر فشرده می‌شوند تا رویدادهای نامنظم. کنارش ⁨dictionary encoding⁩ و ⁨run-length encoding⁩ هم رایج‌اند. نتیجه‌ی عملی: فضای کمتر و خواندن دیسک کمتر.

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
<path d="M270 34 H310" stroke="#fb7185" stroke-width="2"/>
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
<path d="M145 52 H185" stroke="#34d399" stroke-width="2"/>
<polygon points="185,47 197,52 185,57" fill="#34d399"/>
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

نگه‌داری لازم است چون فضای دیسک و ارزش عملی داده‌ی خیلی قدیمی محدود است. سمت چپ درد جدول معمولی را نشان می‌دهد: حذف ردیف‌به‌ردیف و به‌روزرسانی ایندکس‌ها. با کلیک سمت راست را ببینید—تکه‌ی منقضی‌شده را یکجا ⁨drop⁩ می‌کنید.

مثال پیکربندی منبع: ⁨--storage.tsdb.retention.time=15d⁩ برای نگه‌داشتن داده‌ی خام پانزده روز. حذف پارتیشن زمانی خیلی ارزان‌تر از حذف تک‌تک نقاط است.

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
<path d="M55 130 H255" stroke="#5eead4" stroke-width="3"/>
<circle cx="70" cy="130" r="3" fill="#5eead4"/>
<circle cx="100" cy="125" r="3" fill="#5eead4"/>
<circle cx="130" cy="135" r="3" fill="#5eead4"/>
<circle cx="160" cy="128" r="3" fill="#5eead4"/>
<circle cx="190" cy="132" r="3" fill="#5eead4"/>
<circle cx="220" cy="126" r="3" fill="#5eead4"/>
<text x="155" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">8,640 pts/day</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<path d="M290 105 H330" stroke="#f4c14a" stroke-width="2"/>
<polygon points="330,100 342,105 330,110" fill="#f4c14a"/>
<rect x="350" y="40" width="250" height="130" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="475" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1-minute summaries</text>
<text x="475" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px">keep 30 days</text>
<path d="M380 130 H570" stroke="#f4c14a" stroke-width="2.5"/>
<circle cx="410" cy="130" r="4" fill="#f4c14a"/>
<circle cx="475" cy="125" r="4" fill="#f4c14a"/>
<circle cx="540" cy="132" r="4" fill="#f4c14a"/>
<text x="475" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">1,440 pts/day</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<path d="M610 105 H650" stroke="#7dd3fc" stroke-width="2"/>
<polygon points="650,100 662,105 650,110" fill="#7dd3fc"/>
<rect x="670" y="40" width="220" height="130" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="780" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1-hour summaries</text>
<text x="780" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:12px">keep 1 year+</text>
<path d="M710 130 H850" stroke="#7dd3fc" stroke-width="2"/>
<circle cx="740" cy="130" r="5" fill="#7dd3fc"/>
<circle cx="820" cy="128" r="5" fill="#7dd3fc"/>
<text x="780" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">24 pts/day</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کاهش وضوح یا ⁨Downsampling⁩ یعنی داده‌ی خام را برای افق کوتاه نگه می‌دارید و برای افق بلند خلاصه می‌سازید. روی اسلاید ابتدا لایه‌ی خام را می‌بینید: هر ۱۰ ثانیه تا ۷ روز، حدود ⁨8,640⁩ نقطه در روز. با کلیک اول خلاصه‌ی دقیقه‌ای ظاهر می‌شود—حدود ⁨1,440⁩ نقطه در روز تا ۳۰ روز. با کلیک دوم خلاصه‌ی ساعتی می‌آید—⁨24⁩ نقطه در روز تا یک سال و بیشتر.

این دوره‌های نگه‌داری مثال‌اند، نه پیش‌فرض ثابت محصول. ایده‌ی کلیدی: جزئیات اخیر در برابر روند بلندمدت.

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
<path d="M450 80 H500" stroke="#7dd3fc" stroke-width="2"/>
<polygon points="500,75 512,80 500,85" fill="#7dd3fc"/>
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

برای ⁨Rollup⁩ درست، میانگین به‌تنهایی کافی نیست—حداقل و حداکثر را هم نگه دارید، و مهم‌تر: ⁨sample_count⁩ یا مجموع‌ها را حفظ کنید تا میانگین‌های ترکیبی درست ساخته شوند. روی اسلاید دو گروه با اندازه‌ی نابرابر را ببینید؛ با کلیک اشتباه میانگینِ میانگین‌ها در برابر محاسبه‌ی وزن‌دار با شمارش نمونه‌ها روشن می‌شود.

برای تأخیر درخواست، میانگین تنها درخواست‌های کند را پنهان می‌کند؛ شکل توزیع را با هیستوگرام یا ⁨percentile sketches⁩ نگه دارید.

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
<path d="M115 110 L205 95 L295 85 L385 75 L475 65 L565 58 L650 55" fill="none" stroke="#f4c14a" stroke-width="2.5"/>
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

داشبورد معمولاً بازه‌ای مثل شش ساعت اخیر را می‌خواهد، نمونه‌ها را در سطل‌های پنج‌دقیقه‌ای می‌ریزد، و میانگین ⁨CPU⁩ هر سطل را به‌صورت یک خط زمانی می‌کشد. با کلیک اول سطل‌ها ظاهر می‌شوند؛ با کلیک دوم میانگین‌های سطل به نمودار تبدیل می‌شوند.

فیلتر برچسب—مثلاً ⁨region = 'us-east'⁩—قبل از تجمیع، سری‌های مرتبط را تنگ می‌کند تا فقط همان‌ها وارد محاسبه شوند.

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
<path d="M300 85 H360" stroke="#5eead4" stroke-width="2.5"/>
<polygon points="360,80 372,85 360,90" fill="#5eead4"/>
<text x="336" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px">10 s</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="390" y="40" width="220" height="90" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="500" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">10:00:10</text>
<text x="500" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800" class="sc-mono">12,500</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<path d="M630 85 H680" stroke="#f4c14a" stroke-width="2.5"/>
<polygon points="680,80 692,85 680,90" fill="#f4c14a"/>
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

کل درخواست‌های سرو‌شده کمتر از «درخواست بر ثانیه» اطلاع می‌دهد. دو خواندن شمارنده را ببینید: از ⁨12,000⁩ در ⁨10:00:00⁩ به ⁨12,500⁩ در ⁨10:00:10⁩؛ با کلیک نرخ ⁨50 requests/s⁩ ظاهر می‌شود—تفاضل تقسیم بر زمان سپری‌شده.

پنجره‌ی ⁨lookback⁩ محاسبه‌ی نرخ—مثلاً ⁨[5m]⁩—با بازه‌ی کلی نمایش داشبورد یکی نیست؛ یکی برای مشتق‌گرفتن است، دیگری برای محدوده‌ی نمودار.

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
<path d="M150 65 H210" stroke="#f4c14a" stroke-width="2.5"/>
<polygon points="210,60 222,65 210,70" fill="#f4c14a"/>
<rect x="235" y="40" width="145" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="307" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Database</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Pull · e.g. Prometheus</div>
<svg viewBox="0 0 400 130" class="sc-svg mt-2">
<rect x="20" y="40" width="145" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="92" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Database</text>
<path d="M175 65 H230" stroke="#5eead4" stroke-width="2.5"/>
<polygon points="230,60 242,65 230,70" fill="#5eead4"/>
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

برای حجم بالا، خیلی از نقاط را در یک درخواست دسته‌ای بفرستید تا سربار شبکه و پروتکل کم شود. دو مسیر را کنار هم ببینید: ⁨Push⁩—اپلیکیشن یا ایجنت به پایگاه می‌نویسد، و ⁨InfluxDB⁩ اغلب این‌گونه است؛ ⁨Pull⁩—پایگاه خودش ⁨/metrics⁩ را اسکرپ می‌کند، مثل ⁨Prometheus⁩.

شکست اسکرپ می‌تواند نشانه‌ی مفیدِ در‌دسترس‌نبودن هدف باشد. مزیت ⁨Push⁩ برای منابع کوتاه‌عمر یا سخت‌دسترس‌پذیر روشن‌تر است.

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
<path d="M700 50 Q580 20 400 55" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 3"/>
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

گاهی داده دیر می‌رسد: دستگاه قطع می‌شود و بعد از اتصال مجدد، اندازه‌گیری‌های قدیمی را می‌فرستد. زمان رویداد از زمان ورود جداست. با کلیک نمونه‌ی دیررس را ببینید که روی محور زمان در جای زودتر—بین نقاط قبلی—جا می‌گیرد؛ این یعنی نوشتن خارج از ترتیب.

خارج‌ازترتیب بودن می‌تواند کارایی بلعیدن داده را پایین بیاورد، و اگر از قبل ⁨rollup⁩ ساخته باشید، ممکن است نیاز به اصلاح داشته باشد.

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
<path d="M180 105 H210" stroke="#94a3b8" stroke-width="2"/>
<rect x="220" y="55" width="170" height="100" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="305" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">host + region</text>
<text x="305" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">still ~10,000</text>
<text x="305" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:10px">if one region / host</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M400 105 H430" stroke="#f4c14a" stroke-width="2"/>
<rect x="440" y="40" width="180" height="120" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="530" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">+ user_id</text>
<text x="530" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">potentially huge</text>
<text x="530" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:10px">bound depends on</text>
<text x="530" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:10px">real combinations</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<path d="M630 105 H660" stroke="#fb7185" stroke-width="2"/>
<rect x="670" y="30" width="220" height="140" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185"/>
<text x="780" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">request_id</text>
<text x="780" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">≈ one series / request</text>
<text x="780" y="120" text-anchor="middle" fill="#fda4af" style="font-size:11px">prefer logs / traces</text>
<text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:10px">not metric tags</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تله‌ی برچسب این است: هر ترکیب یکتای متریک و برچسب یک سری جدید است. ⁨host⁩ به‌تنهایی ده‌هزار سری می‌سازد؛ ⁨host + region⁩ اگر هر میزبان یک منطقه داشته باشد هنوز حدود همان است. ولی ⁨user_id⁩ می‌تواند خیلی بزرگ شود—و اگر از کران ترکیبی ⁨host × user_id⁩ تا حدود صد میلیارد حرف می‌زنید، آن را صریحاً به‌عنوان کران بالای ممکن بگویید، نه تعداد قطعی سری‌های واقعی؛ بستگی دارد کدام ترکیب‌ها واقعاً رخ دهند.

با کلیک ⁨request_id⁩ را ببینید: تقریباً یک سری برای هر درخواست—معمولاً جای ⁨logs⁩ یا ⁨traces⁩ است، نه برچسب متریک. برچسب‌های کران‌دار انتخاب کنید.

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

این طیف تصمیم را به‌عنوان انتخاب بار کاری ببینید، نه این ادعا که پایگاه رابطه‌ای نمی‌تواند سری‌زمانی نگه دارد. در حجم کم، یک جدول زمان‌مهر با ایندکس زمانی ممکن است کافی باشد. در مقیاس بالا، تکه‌های زمانی، فشرده‌سازی، نگه‌داری و ⁨rollup⁩ ارزش تخصصی‌شدن را می‌سازند.

وسط طیف: ⁨TimescaleDB⁩ به‌عنوان افزونه‌ی ⁨PostgreSQL⁩—پل ⁨SQL⁩ و مدل رابطه‌ای با قابلیت‌های سری‌زمانی.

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
<path d="M470 75 H520" stroke="#94a3b8" stroke-width="2"/>
<polygon points="520,70 532,75 520,80" fill="#94a3b8"/>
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

الگوی مشترک همه‌ی این کاربردها یکی است: اندازه‌گیری‌های زمان‌مهر پیوسته که بر اساس زمان پرس‌وجو می‌شوند—مانیتورینگ، ⁨IoT⁩، داده‌ی بازار مالی، تحلیل محصول، مصرف انرژی. همه‌شان به جریان زمان‌مهر می‌ریزند.

در مقابل: پروفایل کاربر، وضعیت سفارش، و تراکنش‌های رابطه‌ای چندردیفی—این‌ها جای به‌روزرسانی مکرر و تراکنش پیچیده‌اند، نه تخصص سری‌زمانی. جا برای هشدار روی اسلاید باز گذاشته شده؛ آن را با مکث بخوانید.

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
<path d="M150 62 H175" stroke="#94a3b8" stroke-width="2"/>
<rect x="180" y="35" width="130" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="245" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Time chunks</text>
<path d="M315 62 H340" stroke="#94a3b8" stroke-width="2"/>
<rect x="345" y="35" width="140" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="415" y="68" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Compression</text>
<path d="M490 62 H515" stroke="#94a3b8" stroke-width="2"/>
<rect x="520" y="35" width="180" height="55" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="610" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Retention +</text>
<text x="610" y="76" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="800">Downsampling</text>
<path d="M705 62 H730" stroke="#94a3b8" stroke-width="2"/>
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

مدل ذهنی فصل را جمع کنید: سری به‌عنوان واحد هویت؛ تکه‌های زمانی برای نوشتن و هرس؛ فشرده‌سازی برای فضا و خواندن؛ نگه‌داری و کاهش وضوح برای چرخه‌ی عمر؛ و پرسش‌های زمان‌محور برای داشبورد و نرخ. متریک‌ها را از رکوردهای اصلی کسب‌وکار در پایگاه رابطه‌ای جدا نگه دارید.

هشدار کاردینالیتی را جدی بگیرید. با کلیک سؤال پایانی را بخوانید: این شناسه باید برچسب باشد، مقدار باشد، یا بهتر است در لاگ بنشیند؟ ممنون که تا پایان همراه بودید.

</div>
-->
