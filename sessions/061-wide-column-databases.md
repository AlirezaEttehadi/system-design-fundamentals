---
theme: default
title: Wide-Column Databases
info: |
  Wide-Column Databases — System Design Fundamentals, Session 61.
  A Persian-narrated educational video covering origins (Bigtable, HBase,
  Cassandra, ScyllaDB), wide-column vs columnar architectures, partition keys
  and clustering columns, sparse rows and column families, query-first design
  and deliberate denormalization, partition sizing and bucketing, peer-to-peer
  vs master/region architecture, tunable consistency and quorums, LSM write and
  read paths, tombstones and TTLs, limitations, adoption, and decision criteria.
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
  ogTitle: Wide-Column Databases
  ogDescription: Massive Scale and High-Velocity Writes — partition keys, LSM paths, and tunable consistency
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 61</div>
<h1 style="font-size: 2.05rem; line-height: 1.05">Wide-Column Databases:<br><span style="color:#99f6e4">Massive Scale and High-Velocity Writes</span></h1>
<div class="mt-3 text-base muted leading-snug">Partition · Cluster · Query-first · Peer-to-peer</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Partition key routing</span>
<span class="sc-chip gold" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Clustering column sorting</span>
<span class="sc-chip" style="font-size: 0.62rem; padding: 0.1rem 0.48rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Query-first modeling</span>
<span class="sc-chip good" style="font-size: 0.62rem; padding: 0.1rem 0.48rem">Peer-to-peer resilience</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="105" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6"/>
<text x="81" y="135" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Partition Key</text>
<text x="81" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">conversation_id</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="156" :y1="140" :x2="200" :y2="140" color="#5eead4" :width="2" flow />
<rect x="220" y="95" width="120" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8"/>
<text x="280" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Node</text>
<text x="280" y="152" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">assignment</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="350" :y1="140" :x2="390" :y2="140" color="#f4c14a" :width="2" flow />
<rect x="410" y="55" width="78" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="449" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">10:03</text>
<rect x="410" y="100" width="78" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="449" y="123" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">10:02</text>
<rect x="410" y="145" width="78" height="36" rx="8" fill="rgba(244,193,74,0.08)" stroke="#f4c14a"/>
<text x="449" y="168" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">10:01</text>
<text x="449" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sorted rows</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌ویکم. موضوع امروز ⁨Wide-Column Databases⁩ است: مقیاس عظیم و نوشتن‌های پرسرعت.

روی اسلاید مسیر را ببینید: ⁨Partition Key⁩ نود را مشخص می‌کند، و ردیف‌های داخل پارتیشن با ⁨Clustering Columns⁩ مرتب می‌مانند. چهار وعده‌ی اصلی این مدل را بگویید: مسیریابی با کلید پارتیشن، مرتب‌سازی با ستون‌های خوشه‌بندی، مدل‌سازی پرسش‌محور، و تاب‌آوری ⁨Peer-to-peer⁩.

در حدود دوازده تا پانزده دقیقه از مسئله‌ی مقیاس پیام‌رسان‌ها تا معماری، مدل داده، مسیر خواندن و نوشتن، و معامله‌های پروداکشن را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Problem: High-Volume Chat Workloads

<div class="sc-lead" style="font-size: 0.86rem">Millions of active users · Billions of daily messages · Fetch latest 50 in a conversation</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Single relational primary</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="10" y="10" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="45" y="29" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">writes</text>
<rect x="10" y="46" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="45" y="65" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">writes</text>
<rect x="10" y="82" width="70" height="28" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/>
<text x="45" y="101" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">writes</text>
<ScArrow :x1="90" :y1="60" :x2="140" :y2="60" color="#fb7185" :width="2" />
<rect x="150" y="30" width="220" height="60" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.8"/>
<text x="260" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">One primary</text>
<text x="260" y="76" text-anchor="middle" fill="#fda4af" style="font-size:11px">capacity wall · TB growth</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.52rem">Partition-based distribution</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="10" y="46" width="70" height="28" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399"/>
<text x="45" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">writes</text>
<ScArrow :x1="90" :y1="60" :x2="130" :y2="60" color="#5eead4" :width="2" />
<rect x="140" y="12" width="78" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="179" y="37" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">P1</text>
<rect x="235" y="40" width="78" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="274" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">P2</text>
<rect x="330" y="68" width="60" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="360" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">P3</text>
<text x="240" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="600">built-in distributed partitions</text>
</svg>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#d5e0ee">Common query: <span class="sc-mono" style="color:#99f6e4">Fetch latest 50 messages in conversation</span> · Manual sharding becomes complex</div>
</div>
<!--
<div dir="rtl" lang="fa">

دیوار مقیاس را با بار چت باز کنید—پلتفرم‌هایی مثل ⁨Discord⁩ یا ⁨WhatsApp⁩: میلیون‌ها کاربر فعال، میلیاردها پیام روزانه، و پرسش پرتکرار «۵۰ پیام آخر این گفتگو». در پایگاه رابطه‌ای، ظرفیت نوشتن روی یک ⁨Primary⁩ تمام می‌شود، حجم به چند ترابایت می‌رسد، و ⁨Sharding⁩ دستی پیچیده می‌شود.

سمت راست را نشان دهید: توزیع روی پارتیشن‌های داخلی، نه یک نود تحت فشار. انگیزه‌ی این جلسه همین است—پارتیشن‌بندی توزیع‌شده‌ی توکار برای نوشتن‌های پرسرعت با الگوی دسترسی قابل‌پیش‌بینی.

</div>
-->

---
layout: default
class: sc
section: Origins
---

<div class="sc-kicker">Lineage</div>

# Origins and Lineage: From Bigtable to ScyllaDB

<div class="sc-lead" style="font-size: 0.84rem">2006 paper → open-source lineage → today’s high-performance engines</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="18" width="160" height="36" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="100" y="42" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Bigtable · 2006</text>
<ScArrow :x1="190" :y1="36" :x2="230" :y2="36" color="#94a3b8" :width="2" />
<rect x="240" y="18" width="140" height="36" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="310" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">HBase</text>
<ScArrow :x1="390" :y1="36" :x2="430" :y2="36" color="#94a3b8" :width="2" />
<rect x="440" y="12" width="220" height="48" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2"/>
<text x="550" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Cassandra · focus</text>
<ScArrow :x1="670" :y1="36" :x2="710" :y2="36" color="#94a3b8" :width="2" />
<rect x="720" y="18" width="180" height="36" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="810" y="42" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">ScyllaDB</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Google Bigtable</div>
<div style="font-size: 0.74rem; color:#d5e0ee; margin-top: 0.35rem">2006 paper · foundation for web indexing &amp; Google Earth</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Apache HBase</div>
<div style="font-size: 0.74rem; color:#d5e0ee; margin-top: 0.35rem">Modeled on Bigtable · runs on HDFS</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.5)">
<div class="sc-chip teal" style="font-size: 0.5rem">Apache Cassandra</div>
<div style="font-size: 0.74rem; color:#d5e0ee; margin-top: 0.35rem">Facebook · Bigtable data model + Amazon Dynamo architecture</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">ScyllaDB</div>
<div style="font-size: 0.74rem; color:#d5e0ee; margin-top: 0.35rem">C++ high-performance rewrite of Cassandra</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

نسب را از ⁨Google Bigtable⁩ در ۲۰۰۶ شروع کنید: پایه‌ی ایندکس وب و ⁨Google Earth⁩. ⁨Apache HBase⁩ روی ⁨HDFS⁩ و با مدل ⁨Bigtable⁩ آمد. ⁨Apache Cassandra⁩ در ⁨Facebook⁩ مدل داده‌ی ⁨Bigtable⁩ را با معماری توزیع‌شده‌ی ⁨Amazon Dynamo⁩ ترکیب کرد—و تمرکز اصلی این جلسه است.

⁨ScyllaDB⁩ را به‌عنوان بازنویسی ⁨C++⁩ با کارایی بالاتر از ⁨Cassandra⁩ معرفی کنید. خط زمان را سریع بپیمایید تا شنونده بداند این خانواده از کجا آمده و چرا امروز ⁨Cassandra⁩ نقطه‌ی مرجع عملی است.

</div>
-->

---
layout: default
class: sc
section: Contrast
---

<div class="sc-kicker">Clarification</div>

# Wide-Column Is NOT Columnar

<div class="sc-lead" style="font-size: 0.82rem">Similar names · opposite storage goals</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.7rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Columnar · OLAP</div>
<div style="font-size: 0.72rem; color:#bae6fd; font-weight:700; margin-top: 0.3rem">ClickHouse · Redshift · BigQuery</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-2">
<rect x="20" y="10" width="40" height="70" rx="4" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/>
<rect x="70" y="10" width="40" height="70" rx="4" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/>
<rect x="120" y="10" width="40" height="70" rx="4" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc"/>
<rect x="170" y="10" width="40" height="70" rx="4" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
<text x="210" y="50" fill="#93a6bd" style="font-size:12px">vertical column slices</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">All values of a column together → OLAP aggregations across billions of rows</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.5rem">Wide-Column · Operational</div>
<div style="font-size: 0.72rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Cassandra · HBase</div>
<svg viewBox="0 0 400 90" class="sc-svg mt-2">
<rect x="20" y="15" width="200" height="28" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="120" y="34" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">partition A rows</text>
<rect x="20" y="50" width="200" height="28" rx="6" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="120" y="69" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">partition B rows</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Rows sharing a partition key together → point reads &amp; high-speed row writes</div>
</div>
</div>

<table class="sc-table mt-2" style="font-size: 0.68rem">
<thead>
<tr><th>Aspect</th><th>Columnar</th><th>Wide-Column</th></tr>
</thead>
<tbody>
<tr><td>Storage</td><td>Column slices</td><td>Partitioned row clusters</td></tr>
<tr><td>Speed focus</td><td>Aggregations</td><td>Point reads · fast writes</td></tr>
<tr><td>Typical use</td><td>Analytics / OLAP</td><td>Operational messaging · telemetry</td></tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

اشتباه رایج را صریح بشکنید: ⁨Wide-Column⁩ با ⁨Columnar⁩ یکی نیست. ⁨Columnar⁩ مثل ⁨ClickHouse⁩، ⁨Redshift⁩ و ⁨BigQuery⁩ مقادیر یک ستون را کنار هم نگه می‌دارد تا تجمیع ⁨OLAP⁩ روی میلیاردها ردیف سریع شود.

⁨Wide-Column⁩ مثل ⁨Cassandra⁩ و ⁨HBase⁩ همه‌ی ردیف‌های یک ⁨Partition Key⁩ را کنار هم می‌گذارد تا خواندن نقطه‌ای و نوشتن ردیف پرسرعت باشد. جدول را سریع مرور کنید: ذخیره‌سازی، تمرکز سرعت، و کاربرد معمول—تا شنونده این دو خانواده را قاطی نکند.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Data Model</div>

# The Data Model: Partition Key &amp; Clustering Columns

<div class="sc-lead" style="font-size: 0.8rem"><span class="sc-mono">PRIMARY KEY ((conversation_id), sent_at, message_id)</span></div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Partition Key</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top: 0.3rem" class="sc-mono">conversation_id</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Determines cluster node placement</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Clustering Columns</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top: 0.3rem" class="sc-mono">sent_at, message_id</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Dictate physical sort order inside the partition</div>
</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.14s">
<rect x="20" y="20" width="160" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="100" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">hash(PK)</text>
<text x="100" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ Node N</text>
<ScArrow :x1="190" :y1="70" :x2="240" :y2="70" color="#5eead4" :width="2" flow />
<rect x="260" y="15" width="640" height="115" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="280" y="42" fill="#fde68a" style="font-size:12px" font-weight="800">Partition conversation_id = C-77 · chronological order</text>
<rect x="280" y="55" width="170" height="55" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="365" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">10:01 · msg</text>
<text x="365" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">oldest</text>
<rect x="470" y="55" width="170" height="55" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="555" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">10:02 · msg</text>
<rect x="660" y="55" width="210" height="55" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="765" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">10:03 · latest 50 ←</text>
<text x="765" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">sequential read · no runtime sort</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کلید اصلی را بشکنید: ⁨PRIMARY KEY ((conversation_id), sent_at, message_id)⁩. ⁨Partition Key⁩ یعنی ⁨conversation_id⁩—نود خوشه را تعیین می‌کند. ⁨Clustering Columns⁩ یعنی ⁨sent_at⁩ و ⁨message_id⁩—ترتیب فیزیکی داخل پارتیشن را می‌سازند.

روی دیاگرام بگویید پیام‌ها به‌صورت زمانی مرتب‌اند؛ گرفتن ۵۰ ردیف آخر یک اسکن متوالی است، بدون مرتب‌سازی در زمان اجرا. همین تمایز باعث می‌شود خواندن‌های شناخته‌شده سریع و قابل‌پیش‌بینی شوند.

</div>
-->

---
layout: default
class: sc
section: Sparse
---

<div class="sc-kicker">Storage Shape</div>

# Sparse Rows and Column Families

<div class="sc-lead" style="font-size: 0.84rem">Missing attributes consume zero space · variable columns per row</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="400" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="60" y="48" fill="#99f6e4" style="font-size:13px" font-weight="800">Row A · 2 columns</text>
<rect x="60" y="65" width="140" height="50" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="130" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">col_x</text>
<rect x="220" y="65" width="140" height="50" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="290" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">col_y</text>
<text x="390" y="95" fill="#93a6bd" style="font-size:12px">no NULL padding</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="480" y="20" width="400" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="500" y="48" fill="#fde68a" style="font-size:13px" font-weight="800">Row B · 4 columns</text>
<rect x="500" y="65" width="80" height="50" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="540" y="95" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">a</text>
<rect x="590" y="65" width="80" height="50" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="630" y="95" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">b</text>
<rect x="680" y="65" width="80" height="50" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="720" y="95" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">c</text>
<rect x="770" y="65" width="80" height="50" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="810" y="95" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">d</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.78rem; color:#d5e0ee"><span style="color:#bae6fd; font-weight:700">Bigtable / HBase Column Families:</span> group related columns together; rows dynamically add columns within families — origin of the term <span style="color:#99f6e4; font-weight:700">wide-column</span></div>
</div>
<!--
<div dir="rtl" lang="fa">

ردیف‌های پراکنده را توضیح دهید: اگر ویژگی نباشد، فضای خالی یا نشانه‌ی ⁨NULL⁩ ذخیره نمی‌شود. ردیف ⁨A⁩ دو ستون دارد، ردیف ⁨B⁩ چهار ستون—بدون پدینگ خالی. ستون‌ها می‌توانند بین ردیف‌ها فرق کنند.

در ⁨Bigtable⁩ و ⁨HBase⁩، ⁨Column Families⁩ ستون‌های مرتبط را گروه‌بندی می‌کنند و ردیف‌ها می‌توانند داخل خانواده ستون اضافه کنند. همین انعطاف اسکیما و عرض متغیر ردیف، ریشه‌ی اصطلاح ⁨wide-column⁩ است.

</div>
-->

---
layout: default
class: sc
section: Query-First
---

<div class="sc-kicker">Modeling Philosophy</div>

# Query-First Data Modeling

<div class="sc-lead" style="font-size: 0.84rem">Efficient queries require known partition keys</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.05s; padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Entity-first · Relational</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color:#fecaca">Normalize entities first</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Design tables around users, messages, and conversations — construct queries later.</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="10" y="15" width="90" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="55" y="40" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">entities</text>
<ScArrow :x1="110" :y1="35" :x2="150" :y2="35" color="#94a3b8" :width="1.6" />
<rect x="160" y="15" width="90" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="205" y="40" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">queries</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.52rem">Query-first · Wide-Column</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color:#a7f3d0">Design tables around exact queries</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Start from access patterns. Every efficient read needs a known partition key.</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="10" y="15" width="90" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="55" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">queries</text>
<ScArrow :x1="110" :y1="35" :x2="150" :y2="35" color="#5eead4" :width="1.6" />
<rect x="160" y="15" width="90" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="205" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">tables</text>
</svg>
</div>
</div>

<div class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#fecaca"><span class="sc-mono" style="color:#fde68a">messages_by_conversation</span> cannot efficiently answer “all messages sent by user”</div>
</div>
<!--
<div dir="rtl" lang="fa">

فلسفه‌ی مدل‌سازی را مقابل هم بگذارید. در رابطه‌ای اول موجودیت‌ها را نرمال می‌کنید و بعد پرسش می‌سازید. در ⁨Wide-Column⁩ جدول را حول پرسش دقیق طراحی می‌کنید؛ خواندن کارآمد بدون دانستن ⁨Partition Key⁩ ممکن نیست.

تعارض مثال را بگویید: جدول ⁨messages_by_conversation⁩ برای پیام‌های یک گفتگو عالی است، اما «همه‌ی پیام‌های یک کاربر» را کارآمد جواب نمی‌دهد. اسلاید بعد راه‌حل عمدی را می‌بینیم: دنرمال‌سازی و جدول‌های جدا برای هر پرسش.

</div>
-->

---
layout: default
class: sc
section: Denorm
---

<div class="sc-kicker">Denormalization</div>

# Deliberate Denormalization and Logged Batches

<div class="sc-lead" style="font-size: 0.8rem">Duplicate for query speed · application owns cross-table consistency</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="50" width="160" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="100" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Incoming</text>
<text x="100" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">message</text>
</g>
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="190" :y1="78" :x2="250" :y2="78" color="#5eead4" :width="2" flow />
<rect x="270" y="45" width="200" height="65" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="370" y="72" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Logged Batch</text>
<text x="370" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">BEGIN … APPLY BATCH</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<ScArrow :x1="480" :y1="60" :x2="530" :y2="60" color="#5eead4" :width="2" flow />
<rect x="550" y="20" width="340" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="720" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">messages_by_conversation</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="480" :y1="95" :x2="530" :y2="95" color="#f4c14a" :width="2" flow />
<rect x="550" y="90" width="340" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="720" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700" class="sc-mono">messages_by_user</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.72rem; color:#d5e0ee">Dual writes once into both query-optimized tables</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.72rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">Logged Batch</span> → eventual atomic application across nodes · not instantaneous isolation</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دنرمال‌سازی عمدی را توضیح دهید: دو جدول ⁨messages_by_conversation⁩ و ⁨messages_by_user⁩ می‌سازید و هر پیام را یک‌بار به هر دو می‌نویسید. با کلیک دو مسیر نوشتن را نشان دهید.

⁨Logged Batch⁩ با ⁨BEGIN BATCH … APPLY BATCH⁩ تضمین می‌کند اعمال اتمی در نهایت روی نودها رخ دهد—نه ایزولاسیون آنی. دیسک ارزان و نوشتن سریع، تکرار داده را توجیه می‌کند؛ سازگاری بین‌جدولی بر عهده‌ی اپلیکیشن است.

</div>
-->

---
layout: default
class: sc
section: Hotspots
---

<div class="sc-kicker">Partition Health</div>

# Choosing Partition Keys: Hotspots and Size Limits

<div class="sc-lead" style="font-size: 0.82rem">Even distribution · keep partitions well under 100 MB (Cassandra guideline)</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.05s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.52rem">Balanced load</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="40" width="100" height="55" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="70" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Node A</text>
<rect x="150" y="40" width="100" height="55" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="200" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Node B</text>
<rect x="280" y="40" width="100" height="55" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="330" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Node C</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Reads/writes spread evenly across nodes</div>
</div>
<div class="sc-card bad sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Hot partition</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="20" width="140" height="85" rx="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2"/>
<text x="90" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">OVERLOADED</text>
<text x="90" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px">hot PK</text>
<rect x="190" y="45" width="85" height="45" rx="8" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c"/>
<text x="232" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:12px">idle</text>
<rect x="295" y="45" width="85" height="45" rx="8" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c"/>
<text x="337" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:12px">idle</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Unbounded partitions → sluggish reads · failing compaction</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو قاعده‌ی کلید سالم را بگویید: اول، خواندن و نوشتن را یکنواخت روی نودها پخش کنید تا ⁨Hot Partition⁩ نسازید. دوم، اندازه را محدود کنید—راهنمای ⁨Cassandra⁩ این است که پارتیشن‌ها را خیلی زیر ⁨100 MB⁩ نگه دارید.

حالت شکست را توضیح دهید: پارتیشن بدون کران، خواندن را کند و ⁨Compaction⁩ پس‌زمینه را دچار مشکل می‌کند. انتخاب ⁨Partition Key⁩ فقط طراحی اسکیما نیست؛ سلامت خوشه است. اسلاید بعد ⁨Bucketing⁩ را برای کنترل رشد نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Bucketing
---

<div class="sc-kicker">Bounded Partitions</div>

# Partition Bucketing

<div class="sc-lead" style="font-size: 0.82rem">Unbounded sensor stream → compound key <span class="sc-mono">(sensor_id, day)</span></div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="200" height="125" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="120" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">sensor_id only</text>
<text x="120" y="85" text-anchor="middle" fill="#fda4af" style="font-size:12px">grows forever</text>
<text x="120" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">sensor_001</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="240" :y1="82" :x2="290" :y2="82" color="#5eead4" :width="2" flow />
<text x="270" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">bucket</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="310" y="15" width="280" height="55" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="450" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">sensor_001 : 2024-03-15</text>
<rect x="310" y="85" width="280" height="55" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="450" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">sensor_001 : 2024-03-14</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="620" y="40" width="280" height="85" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="760" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Multi-day query</text>
<text x="760" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">scan + merge buckets</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#d5e0ee">Daily boundary isolates time ranges into bounded units — trade multi-partition reads for healthy size</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسئله‌ی سنسور بدون کران را باز کنید: فقط ⁨sensor_id⁩ داده را تا ابد جمع می‌کند. استراتژی ⁨Bucketing⁩ کلید مرکب ⁨(sensor_id, day)⁩ است—مثل ⁨sensor_001 : 2024-03-15⁩ و روز قبل.

هر روز یک پارتیشن محدود می‌سازد و رشد را مهار می‌کند. معامله را بگویید: پرسش چندروزه باید چند پارتیشن را اسکن و ادغام کند. در ⁨IoT⁩ این الگوی رایج است: اندازه را کنترل کنید، حتی اگر خواندن چندسطلی گران‌تر شود.

</div>
-->

---
layout: default
class: sc
section: Cluster
---

<div class="sc-kicker">Topology</div>

# Cluster Architecture: Peer-to-Peer Ring vs Master

<div class="sc-lead" style="font-size: 0.8rem">Cassandra ring · no SPOF · HBase uses HMaster + Region Servers</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Cassandra · Peer-to-Peer</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-1">
<circle cx="200" cy="75" r="58" fill="none" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="4 3"/>
<circle cx="200" cy="22" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.6"/>
<text x="200" y="26" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">N1</text>
<circle cx="268" cy="95" r="22" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="1.6"/>
<text x="268" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">N2</text>
<circle cx="132" cy="95" r="22" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="132" y="99" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">C</text>
<ScArrow :x1="150" :y1="105" :x2="185" :y2="115" color="#f4c14a" :width="1.4" flow />
<ScArrow :x1="150" :y1="105" :x2="230" :y2="115" color="#f4c14a" :width="1.4" flow />
<ScArrow :x1="150" :y1="105" :x2="200" :y2="50" color="#f4c14a" :width="1.4" flow />
<text x="200" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:10px">coordinator → 3 replicas</text>
</svg>
<div style="font-size: 0.68rem; color:#d5e0ee; line-height: 1.35">Consistent hashing ring · Gossip · any node can coordinate</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">HBase · Master / Regions</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-1">
<rect x="120" y="10" width="160" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="200" y="33" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">HMaster</text>
<ScArrow :x1="200" :y1="46" :x2="200" :y2="62" color="#94a3b8" :width="1.5" />
<ScArrow :x1="80" :y1="62" :x2="320" :y2="62" color="#94a3b8" :width="1.5" />
<ScArrow :x1="80" :y1="62" :x2="80" :y2="75" color="#94a3b8" :width="1.5" />
<ScArrow :x1="200" :y1="62" :x2="200" :y2="75" color="#94a3b8" :width="1.5" />
<ScArrow :x1="320" :y1="62" :x2="320" :y2="75" color="#94a3b8" :width="1.5" />
<rect x="20" y="78" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="80" y="103" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Region Srv</text>
<rect x="140" y="78" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="200" y="103" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Region Srv</text>
<rect x="260" y="78" width="120" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="320" y="103" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Region Srv</text>
<text x="200" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:10px">shared HDFS storage</text>
</svg>
<div style="font-size: 0.68rem; color:#d5e0ee; line-height: 1.35">HMaster assigns regions across servers on HDFS</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

معماری ⁨Cassandra⁩ را با حلقه‌ی ⁨Peer-to-Peer⁩ و ⁨Consistent Hashing⁩ توضیح دهید: ⁨Master⁩ ندارد، پس ⁨SPOF⁩ صفر است. ⁨Gossip Protocol⁩ وضعیت خوشه را نگه می‌دارد و هر نود می‌تواند برای هر خواندن یا نوشتن ⁨Coordinator⁩ باشد و درخواست را به رپلیکاها بفرستد.

در مقابل، ⁨HBase⁩ با ⁨HMaster⁩ تخصیص ⁨Region⁩ها را روی ⁨Region Servers⁩ و ⁨HDFS⁩ مشترک هماهنگ می‌کند. تمرکز این جلسه روی مدل غیرمتمرکز ⁨Cassandra⁩ است، ولی شنونده باید بداند خانواده‌ی ستون‌پهن همه‌جا یک توپولوژی ندارد.

</div>
-->

---
layout: default
class: sc
section: Quorum
---

<div class="sc-kicker">Consistency</div>

# Tunable Consistency and Quorums

<div class="sc-lead" style="font-size: 0.78rem"><span class="sc-mono">ONE</span> · <span class="sc-mono">QUORUM</span> · <span class="sc-mono">ALL</span> · <span class="sc-mono">LOCAL_QUORUM</span> · guarantee: <span class="sc-mono">R + W &gt; RF</span></div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="200" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">RF = 3 · Write QUORUM (2) · Read QUORUM (2)</text>
<rect x="40" y="40" width="110" height="80" rx="12" fill="rgba(52,211,153,0.18)" stroke="#34d399"/>
<text x="95" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">R1</text>
<text x="95" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px">v2</text>
<rect x="170" y="40" width="110" height="80" rx="12" fill="rgba(52,211,153,0.18)" stroke="#34d399"/>
<text x="225" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">R2</text>
<text x="225" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px">v2</text>
<rect x="300" y="40" width="110" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="355" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">R3</text>
<text x="355" y="98" text-anchor="middle" fill="#fecaca" style="font-size:13px">v1 lag</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="460" y="40" width="430" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="675" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Read of 2 replicas captures v2</text>
<text x="675" y="98" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">overlap with latest write · LWW via timestamps</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.7rem; color:#99f6e4; font-weight:700">Faster · weaker</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.62rem">ONE</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.7rem; color:#a7f3d0; font-weight:700">Balanced overlap</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.62rem">QUORUM</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.7rem; color:#fde68a; font-weight:700">Strongest · slowest</div>
<div class="sc-card-sub sc-mono mt-1" style="font-size: 0.62rem">ALL</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سطح‌های سازگاری را معرفی کنید: ⁨ONE⁩، ⁨QUORUM⁩، ⁨ALL⁩، و برای چند مرکز داده ⁨LOCAL_QUORUM⁩. ضمانت ریاضی: ⁨R + W &gt; RF⁩ هم‌پوشانی خواندن و نوشتن را می‌سازد.

با ⁨RF = 3⁩، نوشتن ⁨QUORUM⁩ دو تأیید می‌خواهد و خواندن ⁨QUORUM⁩ دو پاسخ. حتی اگر یک رپلیکا ⁨v1⁩ عقب مانده باشد، هم‌پوشانی ⁨v2⁩ را می‌گیرد. حل تعارض با ⁨Last-Write-Wins⁩ و زمان‌مهر کلاینت یا ⁨Coordinator⁩ است—نکته‌ی احتیاط: ساعت‌ها باید معقول باشند. سرعت در برابر سازگاری را صریح بگویید.

</div>
-->

---
layout: default
class: sc
section: Write Path
---

<div class="sc-kicker">LSM Write Path</div>

# The Fast Write Path: LSM Tree Mechanics

<div class="sc-lead" style="font-size: 0.78rem">No read-before-write · inserts and updates are identical Upserts</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">

<g class="sc-in" style="--d:.04s">
<rect x="20" y="60" width="100" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="70" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Client</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<ScArrow :x1="130" :y1="45" :x2="170" :y2="45" color="#5eead4" :width="2" flow />
<rect x="180" y="20" width="150" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="255" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">1 · Commit Log</text>
<text x="255" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">sequential append</text>
</g>
<g v-click class="sc-in" style="--d:.04s">
<ScArrow :x1="130" :y1="115" :x2="170" :y2="115" color="#5eead4" :width="2" flow />
<rect x="180" y="90" width="150" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="255" y="112" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">2 · Memtable</text>
<text x="255" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">in-memory</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<ScArrow :x1="340" :y1="85" :x2="380" :y2="85" color="#5eead4" :width="2" flow />
<rect x="390" y="60" width="130" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
<text x="455" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">3 · ACK</text>
<text x="455" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">to client</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="530" :y1="85" :x2="570" :y2="85" color="#f4c14a" :width="2" />
<rect x="580" y="40" width="140" height="50" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="650" y="62" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">4 · SSTable</text>
<text x="650" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">immutable flush</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="580" y="105" width="140" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="650" y="132" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">5 · Compaction</text>
<ScArrow :x1="730" :y1="85" :x2="745" :y2="85" color="#94a3b8" :width="2" />
<rect x="750" y="55" width="150" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="825" y="82" text-anchor="middle" fill="#d5e0ee" style="font-size:12px" font-weight="700">merge + clean</text>
<text x="825" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">obsolete cells</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسیر نوشتن ⁨LSM Tree⁩ را قدم‌به‌قدم با کلیک‌ها بگویید. کلیک اول: الحاق ترتیبی به ⁨Commit Log⁩ روی دیسک برای بازیابی از کرش. کلیک دوم: نوشتن در ⁨Memtable⁩ حافظه. کلیک سوم: تأیید فوری به کلاینت. کلیک چهارم: ⁨Flush⁩ به ⁨SSTable⁩ تغییرناپذیر. کلیک پنجم: ⁨Compaction⁩ پس‌زمینه که فایل‌ها را ادغام و سلول‌های منسوخ را پاک می‌کند.

نکته‌ی کلیدی: ⁨Read-before-write⁩ نیست؛ ⁨Insert⁩ و ⁨Update⁩ هر دو ⁨Upsert⁩اند. همین مسیر ترتیبی توان نوشتن بسیار بالا می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Read Path
---

<div class="sc-kicker">LSM Read Path</div>

# The Read Path: Finding Data Across SSTables

<div class="sc-lead" style="font-size: 0.8rem">Latest cell may live in Memtable or across many SSTables</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="60" width="110" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="75" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Read req</text>
</g>
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="140" :y1="85" :x2="175" :y2="85" color="#5eead4" :width="2" />
<rect x="185" y="20" width="140" height="45" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="255" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Memtable</text>
<rect x="185" y="80" width="140" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="255" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Bloom Filters</text>
<text x="255" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:10px">skip definite misses</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="335" :y1="105" :x2="370" :y2="105" color="#5eead4" :width="2" />
<rect x="380" y="40" width="160" height="100" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="460" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Candidate</text>
<text x="460" y="98" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">SSTables</text>
<text x="460" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:10px">partition indexes</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="550" :y1="90" :x2="585" :y2="90" color="#f4c14a" :width="2" />
<rect x="595" y="45" width="290" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="740" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Merge by latest timestamp</text>
<text x="740" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">caches + compaction help</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.68rem; color:#99f6e4; font-weight:700">Memtable check</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.68rem; color:#fde68a; font-weight:700">Bloom Filters</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.68rem; color:#e9d5ff; font-weight:700">Partition Indexes</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چالش خواندن را بگویید: آخرین مقدار سلول ممکن است در ⁨Memtable⁩ یا در چند ⁨SSTable⁩ باشد. لایه‌های بهینه‌سازی را مرور کنید: اول بررسی حافظه، بعد ⁨Bloom Filter⁩ روی هر فایل تا فایل‌هایی که قطعاً پارتیشن را ندارند رد شوند، سپس ⁨Partition Index⁩ برای افست دقیق داخل فایل‌های کاندید.

در نهایت نتایج با تازه‌ترین زمان‌مهر ادغام می‌شوند؛ کش و ⁨Compaction⁩ پس‌زمینه تکه‌تکه شدن چندفایلی را کم می‌کنند. مسیر خواندن، هزینه‌ی نوشتن سریع ⁨LSM⁩ را جبران می‌کند.

</div>
-->

---
layout: default
class: sc
section: Tombstones
---

<div class="sc-kicker">Deletes</div>

# Deletes, Tombstones, and TTLs

<div class="sc-lead" style="font-size: 0.8rem">Immutable files → delete markers · grace period prevents resurrection</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="20" y="30" width="180" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="110" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Active row</text>
</g>
<g v-click class="sc-in" style="--d:.05s">
<ScArrow :x1="210" :y1="60" :x2="250" :y2="60" color="#fb7185" :width="2" />
<rect x="260" y="30" width="180" height="60" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185"/>
<text x="350" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Tombstone</text>
<text x="350" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">delete marker</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<ScArrow :x1="450" :y1="60" :x2="490" :y2="60" color="#f4c14a" :width="2" />
<rect x="500" y="30" width="180" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="590" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Grace period</text>
<text x="590" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">gc_grace_seconds</text>
</g>
<g v-click class="sc-in" style="--d:.07s">
<ScArrow :x1="690" :y1="60" :x2="730" :y2="60" color="#5eead4" :width="2" />
<rect x="740" y="30" width="160" height="60" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="820" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Compaction</text>
<text x="820" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">purge</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card bad" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.72rem; color:#fecaca; font-weight:700">Anti-pattern</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">High-velocity queue deletions → tombstone swamps · query timeouts</div>
</div>
<div class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:700">TTL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Automatic cell/row expiration · pairs well with time-window compaction</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فایل‌های تغییرناپذیر را نمی‌توان ویرایش کرد؛ حذف یک ⁨Tombstone⁩ می‌نویسد. دوره‌ی مهلت ⁨gc_grace_seconds⁩—پیش‌فرض ده روز—جلو می‌گیرد رپلیکای آفلاین ردیف حذف‌شده را دوباره زنده کند. بعد از مهلت، ⁨Compaction⁩ نشانه‌ها را پاک می‌کند.

الگوی بد: حذف پرسرعت صف‌ها باتلاق ⁨Tombstone⁩ و تایم‌اوت پرسش می‌سازد. ⁨TTL⁩ انقضای خودکار سلول یا ردیف است بدون حذف دستی اپلیکیشن—و با ⁨Time-window Compaction⁩ خوب جور می‌شود. با کلیک‌ها چرخه‌ی عمر را قدم‌به‌قدم نشان دهید.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Boundaries</div>

# Architectural Limitations and Anti-Patterns

<div class="sc-lead" style="font-size: 0.8rem">Brilliant at known writes · harsh on flexible analytics</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card good sc-in" style="--d:.04s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.5rem">Brilliant at</div>
<div style="font-size: 0.74rem; color:#a7f3d0; margin-top: 0.4rem; line-height: 1.45">
High-velocity partitioned writes<br>
Point reads by partition key<br>
Multi-datacenter availability
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.5rem">Forbid or penalize</div>
<div style="font-size: 0.72rem; color:#fecaca; margin-top: 0.35rem; line-height: 1.4">
No Joins — denormalize or app-level joins<br>
No unrestricted ad-hoc queries<br>
Secondary indexes: limited scalability<br>
<span class="sc-mono">COUNT(*)</span> across a large cluster is expensive
</div>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.5rem 0.85rem">
<div style="font-size: 0.74rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">LWT / Paxos</span> via <span class="sc-mono" style="color:#99f6e4">IF</span> clauses: single-partition lightweight transactions — extra latency rounds</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Queries lacking a partition key need cluster-wide scans — refused without <span class="sc-mono">ALLOW FILTERING</span></div>
</div>
<!--
<div dir="rtl" lang="fa">

محدودیت‌ها را صادقانه بگویید. ⁨Join⁩ نیست—دنرمال کنید یا جوین سطح اپلیکیشن بزنید. پرسش موردی بدون ⁨Partition Key⁩ اسکن سراسری می‌خواهد و بدون ⁨ALLOW FILTERING⁩ رد می‌شود. ایندکس ثانویه مقیاس محدود دارد و جایگزین جدول خوب‌مدل‌شده نیست.

⁨LWT⁩ با ⁨Paxos⁩ و بند ⁨IF⁩ برای تک‌پارتیشن وجود دارد ولی دورهای تأخیر اضافه می‌کند. ⁨COUNT(*)⁩ روی خوشه‌ی بزرگ کند و گران است. ماتریس را خلاصه کنید: جایی که درخشان است، و جایی که عمداً سخت یا ممنوع شده.

</div>
-->

---
layout: default
class: sc
section: Adoption
---

<div class="sc-kicker">Production</div>

# Production Case Studies

<div class="sc-lead" style="font-size: 0.84rem">Real workloads that match the model</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.5rem">Netflix</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Customer viewing history</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Massive scale on Cassandra</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.5rem">Discord</div>
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700; margin-top: 0.35rem">Billions of messages</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">MongoDB → Cassandra → ScyllaDB for p99 latency &amp; throughput</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">IoT &amp; Telemetry</div>
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700; margin-top: 0.35rem">High-frequency sensor streams</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Partition by device · bucket by day</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.55rem 0.75rem">
<div class="sc-chip" style="font-size: 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">HBase &amp; Hadoop</div>
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">Massive distributed datasets</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Batch analytics over HDFS-backed storage</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

نمونه‌های پروداکشن را زمینه‌ی مفاهیم کنید. ⁨Netflix⁩ تاریخچه‌ی تماشای مشتری را در مقیاس عظیم روی ⁨Cassandra⁩ نگه می‌دارد. ⁨Discord⁩ میلیاردها پیام را از ⁨MongoDB⁩ به ⁨Cassandra⁩ برد و بعد برای بهبود ⁨p99 latency⁩ و توان عملیاتی به ⁨ScyllaDB⁩ مهاجرت کرد.

⁨IoT⁩ و تلمتری: جریان سنسور با پارتیشن دستگاه و باکت روز. ⁨HBase⁩ کنار ⁨Hadoop⁩ برای مجموعه‌داده‌های عظیم توزیع‌شده و تحلیل دسته‌ای. این‌ها اثبات می‌کنند مدل وقتی الگوی دسترسی مشخص است، در دنیای واقعی دوام می‌آورد.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">When</div>

# Decision Matrix: When to Adopt

<div class="sc-lead" style="font-size: 0.82rem">Choose from write volume, dataset size, and query predictability</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="300" y="8" width="320" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="460" y="32" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Extreme writes · multi-TB · fixed queries?</text>
<ScArrow :points="[[300,44],[300,58],[160,58],[160,70]]" color="#5eead4" :width="1.8" flow />
<ScArrow :points="[[620,44],[620,58],[760,58],[760,70]]" color="#f4c14a" :width="1.8" flow />
<rect x="40" y="75" width="240" height="45" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="160" y="103" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Wide-Column</text>
<rect x="640" y="75" width="240" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="760" y="103" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Stay on PostgreSQL</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card good" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.76rem; color:#a7f3d0; font-weight:700">Ideal fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem; line-height: 1.4">Extreme multi-node write volume · multi-TB to PB · multi-DC HA · fixed, predictable query patterns</div>
</div>
<div class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.76rem; color:#fecaca; font-weight:700">Poor fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem; line-height: 1.4">Fits on one relational DB · dynamic ad-hoc reporting · heavy ACID multi-table transactions</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چک‌لیست تصمیم را راهنمایی کنید. اگر حجم نوشتن روی چند نود بسیار بالاست، داده چند ترابایت تا پتابایت است، ⁨HA⁩ چند مرکز داده می‌خواهید، و الگوهای پرسش از قبل ثابت‌اند—⁨Cassandra⁩ یا خانواده‌اش منطقی است.

اگر داده راحت روی یک ⁨PostgreSQL⁩ جا می‌شود، گزارش موردی پویا دارید، یا به تراکنش ⁨ACID⁩ چندجدولی وابسته‌اید—بمانید روی رابطه‌ای. سؤال عملی: آیا پیچیدگی عملیاتی ارزش مقیاس نوشتن را دارد؟

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Recap: The Scale-Flexibility Bargain

<div class="sc-lead" style="font-size: 0.82rem">Trade flexible ad-hoc querying for virtually unbounded write scale and uptime</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<polygon points="460,15 560,110 360,110" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8"/>
<text x="460" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Scale</text>
<text x="390" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Availability</text>
<text x="530" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Query flex</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="40" y="35" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="165" y="65" text-anchor="middle" fill="#d5e0ee" style="font-size:12px" font-weight="700">Query-first tables</text>
<text x="165" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">PK + clustering</text>
<rect x="630" y="35" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="755" y="65" text-anchor="middle" fill="#d5e0ee" style="font-size:12px" font-weight="700">LSM + P2P ring</text>
<text x="755" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fast writes · no SPOF</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">What are your primary query patterns, and can your domain model accept deliberate denormalization?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی معامله‌ی مقیاس و انعطاف: جدول‌های پرسش‌محور با ⁨Partition Key⁩ و ⁨Clustering Columns⁩؛ ذخیره‌ی ⁨LSM⁩ برای نوشتن ترتیبی بسیار سریع؛ حلقه‌ی ⁨Peer-to-peer⁩ بدون ⁨SPOF⁩. در ازای آن، پرسش موردی آزاد را قربانی مقیاس نوشتن و آپتایم تقریباً بی‌کران می‌کنید.

با کلیک سؤال پایانی را بخوانید: الگوهای پرسش اصلی شما چیست، و آیا مدل دامنه می‌تواند دنرمال‌سازی عمدی را بپذیرد؟ ممنون که تا پایان همراه بودید.

</div>
-->
