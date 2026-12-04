---
theme: default
title: Distributed File Systems
info: |
  Distributed File Systems — System Design Fundamentals, Session 74.
  A Persian-narrated educational video covering DFS architecture with HDFS
  as the primary model: NameNode/DataNode separation, large blocks, write
  pipelines, rack awareness, heartbeats, checksums, NameNode HA, Federation,
  the small-files problem, consistency semantics, data locality, and how DFS
  compares to object storage in cloud architectures.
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
  ogTitle: Distributed File Systems
  ogDescription: Scaling Storage Across Thousands of Machines with Unified Paths
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 74</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Distributed<br><span style="color:#99f6e4">File Systems</span></h1>
<div class="mt-3 text-base muted leading-snug">Scaling Storage Across Thousands of Machines with Unified Paths</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">HDFS</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Storage Architecture</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Fault Tolerance</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Data Locality</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<defs>
<marker id="cov-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="40" y="18" width="380" height="44" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="230" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800" class="sc-mono">/logs/2026/05/24/app.log</text>
</g>
<path d="M120 62 V95" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M230 62 V95" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M340 62 V95" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<g class="sc-in" style="--d:.16s">
<rect x="55" y="98" width="70" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="90" y="121" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">B0</text>
<rect x="165" y="98" width="70" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="200" y="121" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">B1</text>
<rect x="275" y="98" width="70" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="310" y="121" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">B2</text>
</g>
<path d="M90 134 V168" stroke="#94a3b8" stroke-width="1.5"/>
<path d="M200 134 V168" stroke="#94a3b8" stroke-width="1.5"/>
<path d="M310 134 V168" stroke="#94a3b8" stroke-width="1.5"/>
<g class="sc-in" style="--d:.26s">
<rect x="20" y="170" width="200" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6"/>
<text x="120" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Rack 1</text>
<rect x="40" y="210" width="70" height="32" rx="6" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="75" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">DN A</text>
<rect x="130" y="210" width="70" height="32" rx="6" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="165" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">DN B</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="240" y="170" width="200" height="90" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="1.6"/>
<text x="340" y="195" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Rack 2</text>
<rect x="260" y="210" width="70" height="32" rx="6" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="295" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">DN C</text>
<rect x="350" y="210" width="70" height="32" rx="6" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="385" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">DN D</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید. موضوع امروز ⁨Distributed File Systems⁩ یا فایل‌سیستم‌های توزیع‌شده است.

فایل‌سیستم توزیع‌شده با حفظ اینترفیس آشنای مسیرها و دایرکتوری‌ها—مثل ⁨/logs/2026/05/24/app.log⁩—داده‌ها را روی صدها سرور پخش می‌کند و در مواجهه با خرابی‌های مداوم سخت‌افزار، داده را دردسترس نگه می‌دارد. تمرکز این ارائه بر معماری استاندارد ⁨HDFS⁩ است: جداسازی متادیتا از داده، بلوک‌های بزرگ، پایپ‌لاین نوشتن، آگاهی از رک، و محدودیت‌های مقیاس.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Single Machine · Hard Ceilings</div>

# Why Can't We Store Massive Datasets on One Machine?

<div class="sc-lead" style="font-size: 0.86rem">Enterprise challenge: terabytes of new logs per day → hundreds of TB yearly</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.7rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Capacity</div>
<div style="font-size: 0.9rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Disk bay ceiling</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Physical volume and bay limits on one chassis</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(251,146,60,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(251,146,60,0.5); color:#fdba74">Throughput</div>
<div style="font-size: 0.9rem; color:#fdba74; font-weight:800; margin-top:0.4rem">Bus &amp; NIC saturated</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Petabyte-scale analytics overwhelm one pipe</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Availability</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Single point of failure</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Server down = entire dataset unreachable</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="280" height="65" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="180" y="42" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Overloaded single server</text>
<text x="180" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">disk · bus · NIC · SPOF</text>
</g>
<path d="M340 48 H420" stroke="#5eead4" stroke-width="2.2"/>
<polygon points="420,43 432,48 420,53" fill="#5eead4"/>
<g class="sc-in" style="--d:.36s">
<rect x="440" y="15" width="440" height="65" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="660" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Distributed cluster</text>
<text x="660" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">capacity · bandwidth · replicas across machines</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

چالش ذخیره‌سازی داده‌های حجیم را تصور کنید: هر روز چند ترابایت لاگ جدید، که در طول سال به صدها ترابایت می‌رسد. یک ماشین فیزیکی سقف تعداد دیسک دارد؛ پهنای باند باس و کارت شبکه برای تحلیل‌های پتابایتی اشباع می‌شود؛ و اگر همان یک سرور از کار بیفتد، کل دیتاست از دسترس خارج می‌شود.

پس به‌جای یک دیسک‌خانهٔ غول‌پیکر، به کلاستری نیاز داریم که ظرفیت، پهنای باند و تاب‌آوری را روی صدها ماشین پخش کند.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition · Unified Namespace</div>

# Unified Namespace Across Independent Machines

<div class="sc-lead" style="font-size: 0.86rem">One logical tree · transparent block split · familiar <span class="sc-mono" style="color:#99f6e4">/path/to/file</span></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#bae6fd">What clients see</div>
<div class="sc-list mt-1" style="font-size: 0.78rem; gap: 0.25rem">
<div class="item">Single logical directory tree</div>
<div class="item">Files split into blocks across nodes</div>
</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#fde68a">Real-world implementations</div>
<div class="sc-list mt-1" style="font-size: 0.74rem; gap: 0.2rem">
<div class="item"><b style="color:#99f6e4">GFS (2003)</b> — Google’s foundational paper</div>
<div class="item"><b style="color:#99f6e4">HDFS</b> — Hadoop &amp; MapReduce foundation</div>
<div class="item"><b style="color:#99f6e4">CephFS &amp; GlusterFS</b> — on-prem enterprise</div>
<div class="item"><b style="color:#99f6e4">Lustre</b> — HPC shared storage</div>
<div class="item"><b style="color:#99f6e4">Cloud managed</b> — EFS, Filestore, Azure Files</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="20" width="200" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="130" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Client view</text>
<text x="130" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">/data/… folders</text>
</g>
<path d="M240 50 H300" stroke="#5eead4" stroke-width="2"/>
<polygon points="300,45 312,50 300,55" fill="#5eead4"/>
<g class="sc-in" style="--d:.18s">
<rect x="320" y="15" width="560" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="600" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Blocks distributed under the hood</text>
<text x="600" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Server A · Server B · Server C · Server D</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨DFS⁩ یک درخت دایرکتوری منطقی واحد نشان می‌دهد—مسیرهایی مثل ⁨/path/to/file⁩—در حالی که فایل‌ها شفاف به بلوک‌هایی روی نودهای ذخیره‌سازی شکسته می‌شوند.

نمونه‌های برجسته: مقاله‌ی جریان‌ساز ⁨GFS⁩ در ۲۰۰۳، پیاده‌سازی متن‌باز ⁨HDFS⁩ برای ⁨Hadoop⁩ و ⁨MapReduce⁩، ⁨CephFS⁩ و ⁨GlusterFS⁩ در انترپرایز آن‌پرمیس، ⁨Lustre⁩ در ابررایانه‌ها، و سرویس‌های ابری مدیریت‌شده مثل ⁨Amazon EFS⁩، ⁨Google Filestore⁩ و ⁨Azure Files⁩.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Core Architecture · Control vs Data Plane</div>

# Decoupling Control Plane from Data Plane

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Metadata · NameNode / Master</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Directory hierarchy, filenames, ownership, permissions, block mapping</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Storage · DataNodes / Chunkservers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Store raw blocks on local disks and serve byte streams</div>
</div>
</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-2">
<defs>
<marker id="arch-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#f4c14a"/></marker>
<marker id="arch-b" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="50" width="130" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="95" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client</text>
</g>
<path d="M170 70 H250" stroke="#f4c14a" stroke-width="2" marker-end="url(#arch-a)"/>
<text x="210" y="58" text-anchor="middle" fill="#fde68a" style="font-size:10px">metadata</text>
<g class="sc-in" style="--d:.28s">
<rect x="260" y="40" width="160" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2"/>
<text x="340" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">NameNode</text>
<text x="340" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">locations only</text>
</g>
<path d="M95 105 V130 H520" stroke="#5eead4" stroke-width="2" fill="none"/>
<path d="M520 130 V100" stroke="#5eead4" stroke-width="2" marker-end="url(#arch-b)"/>
<path d="M650 130 V100" stroke="#5eead4" stroke-width="2" marker-end="url(#arch-b)"/>
<path d="M780 130 V100" stroke="#5eead4" stroke-width="2" marker-end="url(#arch-b)"/>
<text x="200" y="122" fill="#99f6e4" style="font-size:10px">direct data streams</text>
<g class="sc-in" style="--d:.36s">
<rect x="460" y="40" width="100" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="510" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN A</text>
<rect x="590" y="40" width="100" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="640" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN B</text>
<rect x="720" y="40" width="100" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="770" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN C</text>
</g>
</svg>

<div v-click class="sc-card gold mt-1" style="padding: 0.4rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Data transfers never pass through the metadata server!</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفکیک اساسی متادیتا از دیتای خام: ⁨NameNode⁩ یا مستر فقط سلسله‌مراتب دایرکتوری، نام فایل، مالکیت، مجوزها و نگاشت بلوک‌ها را مدیریت می‌کند. ⁨DataNode⁩ها یا ⁨Chunkserver⁩ها بلوک‌های خام را روی دیسک محلی نگه می‌دارند و استریم بایت سرو می‌کنند.

اصل کلیدی: کلاینت از ⁨NameNode⁩ محل بلوک‌ها را می‌پرسد، بعد مستقیماً با ⁨DataNode⁩ها استریم می‌کند—دیتای حجیم از مسیر متادیتا عبور نمی‌کند تا مستر گلوگاه ترافیک شبکه نشود.

</div>
-->

---
layout: default
class: sc
section: Blocks
---

<div class="sc-kicker">File Splitting · Large Chunks</div>

# Splitting Files into Massive Chunks

<div class="sc-lead" style="font-size: 0.86rem">Default block size: <b style="color:#fde68a">128 MB</b> via <span class="sc-mono" style="color:#99f6e4">dfs.blocksize</span> · vs ~4 KB local OS blocks</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#bae6fd">Example</div>
<div class="sc-list mt-1" style="font-size: 0.76rem; gap: 0.22rem">
<div class="item">1 GB file → <b>8</b> blocks on different DataNodes</div>
<div class="item">300 MB file → 128 + 128 + <b>44 MB</b> (last block fits)</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#a7f3d0">Why so large?</div>
<div class="sc-list mt-1" style="font-size: 0.76rem; gap: 0.22rem">
<div class="item">Fewer NameNode metadata entries</div>
<div class="item">10 TB ≈ ~80,000 entries vs billions at 4 KB</div>
<div class="item">Maximizes sequential disk streaming</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="25" width="110" height="70" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="75" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 GB file</text>
<text x="75" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">8 × 128 MB</text>
</g>
<path d="M140 60 H175" stroke="#5eead4" stroke-width="2"/>
<g v-click class="sc-in" style="--d:.14s">
<rect x="180" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="215" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B0</text>
<text x="215" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN A</text>
<rect x="260" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="295" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B1</text>
<text x="295" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN B</text>
<rect x="340" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="375" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B2</text>
<text x="375" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN C</text>
<rect x="420" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="455" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B3</text>
<text x="455" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN D</text>
<rect x="500" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="535" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B4</text>
<text x="535" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN E</text>
<rect x="580" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="615" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B5</text>
<text x="615" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN F</text>
<rect x="660" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="695" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B6</text>
<text x="695" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN A</text>
<rect x="740" y="30" width="70" height="55" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="775" y="55" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">B7</text>
<text x="775" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:9px">DN C</text>
</g>
<text x="850" y="62" fill="#93a6bd" style="font-size:18px" font-weight="700">…</text>
</svg>
<!--
<div dir="rtl" lang="fa">

دلیل بلوک‌های بزرگ ۱۲۸ مگابایتی—تنظیم‌شدنی با ⁨dfs.blocksize⁩—این است که برخلاف فایل‌سیستم لوکال با بلوک‌های حدود چهار کیلوبایت، تعداد رکوردهای متادیتا در رم ⁨NameNode⁩ به‌شدت کم می‌شود. برای ده ترابایت داده تقریباً هشتاد هزار ورودی داریم، نه میلیاردها.

خواندن ترتیبی سریع‌تر می‌شود و بلوک آخر فقط به اندازه‌ی باقیمانده فضا می‌گیرد—مثلاً سیصد مگابایت می‌شود ۱۲۸ به‌علاوه ۱۲۸ به‌علاوه ۴۴ مگابایت.

</div>
-->

---
layout: default
class: sc
section: NameNode
---

<div class="sc-kicker">NameNode Internals · Persistence</div>

# How Metadata Survives Crashes

<div class="sc-lead" style="font-size: 0.86rem">All namespace metadata lives in <b style="color:#fde68a">RAM</b> for microsecond lookups</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Fsimage</div>
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">Point-in-time snapshot</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Complete filesystem namespace on disk</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Edit Log</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Append-only journal</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Every create, rename, delete recorded</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
<g class="sc-in" style="--d:.22s">
<rect x="40" y="20" width="260" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
<text x="170" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">In-memory namespace</text>
<text x="170" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fast lookups</text>
</g>
<path d="M310 65 H370" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.3s">
<rect x="380" y="15" width="220" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="490" y="43" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Edit Log (append)</text>
<rect x="380" y="70" width="220" height="45" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="490" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Fsimage (checkpoint)</text>
</g>
<path d="M610 65 H670" stroke="#f4c14a" stroke-width="2"/>
<g class="sc-in" style="--d:.38s">
<rect x="680" y="25" width="200" height="80" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c"/>
<text x="780" y="55" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Restart recovery</text>
<text x="780" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fsimage + replay edits</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

داخل ⁨NameNode⁩ تمام درخت دایرکتوری‌ها برای تأخیر میکروثانیه‌ای در رم نگه داشته می‌شود. پایداری روی دیسک با دو قطعه تأمین می‌شود: ⁨Fsimage⁩ که تصویر لحظه‌ای کل فضای نام است، و ⁨Edit Log⁩ که هر تغییر—ساخت، تغییر نام، حذف—را به‌صورت لاگ فقط‌الحاقی ثبت می‌کند.

موقع ری‌استارت، آخرین ⁨fsimage⁩ لود می‌شود و ادیت‌های بعدی دوباره پخش می‌شوند تا حالت کامل برگردد.

</div>
-->

---
layout: default
class: sc
section: Block Reports
---

<div class="sc-kicker">Block Locations · Dynamic Truth</div>

# DataNodes Are the Source of Truth for Block Locations

<div class="sc-lead" style="font-size: 0.86rem">NameNode does <b style="color:#fecaca">not</b> persist block locations on disk</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#bae6fd">Block Reports</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Sent on registration and periodically — locations rebuilt in memory</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Avoids a disk write on NameNode every time a block moves</div>
</div>
<div v-click class="sc-card gold" style="padding: 0.6rem 0.75rem; background: rgba(244,193,74,0.08)">
<div class="sc-card-title" style="font-size: 0.88rem; color:#fde68a">Safe Mode</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Read-only startup until enough blocks report a valid replica</div>
<div class="mt-2" style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Default threshold: <span class="sc-mono">99.9%</span></div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="40" y="20" width="100" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="90" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN A</text>
<rect x="160" y="20" width="100" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="210" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN B</text>
<rect x="280" y="20" width="100" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="330" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN C</text>
</g>
<path d="M90 70 V95 H520 V70" stroke="#f4c14a" stroke-width="1.8" fill="none"/>
<path d="M210 70 V85" stroke="#f4c14a" stroke-width="1.8"/>
<path d="M330 70 V85" stroke="#f4c14a" stroke-width="1.8"/>
<text x="300" y="110" fill="#fde68a" style="font-size:11px">block reports ↑</text>
<g class="sc-in" style="--d:.28s">
<rect x="540" y="20" width="340" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="710" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">NameNode · Safe Mode</text>
<rect x="580" y="58" width="260" height="18" rx="6" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<rect x="580" y="58" width="250" height="18" rx="6" fill="rgba(52,211,153,0.55)"/>
<text x="710" y="71" text-anchor="middle" fill="#eaf0f8" style="font-size:10px" font-weight="700">99.9%</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

محل فیزیکی بلوک‌ها روی دیسک ⁨NameNode⁩ ذخیره نمی‌شود؛ ⁨DataNode⁩ها منبع حقیقت‌اند و با ⁨Block Report⁩ موقع ثبت‌نام و به‌صورت دوره‌ای موقعیت‌ها را اعلام می‌کنند. این طراحی از نوشتن دیسک روی مستر به ازای هر جابه‌جایی بلوک جلوگیری می‌کند.

در شروع، کلاستر وارد ⁨Safe Mode⁩ فقط‌خواندنی می‌شود تا وقتی که به‌طور پیش‌فرض ۹۹٫۹ درصد بلوک‌ها حداقل یک رپلیکای معتبر گزارش کنند.

</div>
-->

---
layout: default
class: sc
section: Read
---

<div class="sc-kicker">Read Path · Direct Streaming</div>

# Zero Data Bottleneck on the Metadata Server

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-list" style="font-size: 0.78rem; gap: 0.28rem">
<div v-click class="item"><b style="color:#fde68a">1.</b> Request block locations for <span class="sc-mono" style="color:#99f6e4">/logs/app.log</span></div>
<div v-click class="item"><b style="color:#fde68a">2.</b> NameNode returns sorted DataNode lists per block</div>
<div v-click class="item"><b style="color:#fde68a">3.</b> Client connects to the nearest DataNode</div>
<div v-click class="item"><b style="color:#fde68a">4.</b> Stream blocks sequentially with checksum checks</div>
<div v-click class="item"><b style="color:#fde68a">5.</b> On failure, switch to another replica automatically</div>
<div v-click class="item"><b style="color:#fde68a">6.</b> Cache locations to skip repetitive NameNode lookups</div>
</div>
<svg viewBox="0 0 420 210" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="20" width="90" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="65" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Client</text>
</g>
<path d="M115 40 H175" stroke="#f4c14a" stroke-width="2"/>
<text x="145" y="28" text-anchor="middle" fill="#fde68a" style="font-size:9px">lookup</text>
<g class="sc-in" style="--d:.18s">
<rect x="180" y="15" width="110" height="50" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="235" y="45" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">NameNode</text>
</g>
<path d="M65 60 V100 H160" stroke="#5eead4" stroke-width="2" fill="none"/>
<path d="M160 100 V130" stroke="#5eead4" stroke-width="2"/>
<text x="100" y="90" fill="#99f6e4" style="font-size:9px">stream</text>
<g class="sc-in" style="--d:.26s">
<rect x="120" y="135" width="80" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="160" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN A</text>
</g>
<path d="M210 155 H250" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3"/>
<text x="230" y="145" text-anchor="middle" fill="#fecaca" style="font-size:9px">fail</text>
<g class="sc-in" style="--d:.34s">
<rect x="260" y="135" width="80" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="300" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DN C</text>
</g>
<text x="300" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:10px">failover → next replica</text>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

مراحل خواندن: کلاینت محل بلوک‌های ⁨/logs/app.log⁩ را از ⁨NameNode⁩ می‌گیرد؛ لیست مرتب‌شده‌ی ⁨DataNode⁩ها برمی‌گردد؛ به نزدیک‌ترین نود وصل می‌شود و بلوک‌ها را با اعتبارسنجی چکسام استریم می‌کند.

اگر یک ⁨DataNode⁩ پاسخ ندهد، فوراً سراغ رپلیکای بعدی می‌رود. آدرس‌ها کش می‌شوند تا برای خواندن‌های بعدی دوباره به مستر فشار نیاید—دیتای حجیم هرگز از ⁨NameNode⁩ عبور نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Write
---

<div class="sc-kicker">Write Path · Replication Pipeline</div>

# Pipelined Writes Minimize Client Egress

<div class="sc-lead" style="font-size: 0.86rem">Client transmits each byte <b style="color:#fde68a">once</b> · acknowledgments flow backward</div>

<svg viewBox="0 0 920 125" class="sc-svg mt-1">
<defs>
<marker id="pipe-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
<marker id="pipe-b" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#f4c14a"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="20" y="35" width="110" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="75" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Client</text>
</g>
<path d="M140 55 H200" stroke="#5eead4" stroke-width="2.5" marker-end="url(#pipe-a)"/>
<text x="170" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:10px">data</text>
<g v-click class="sc-in" style="--d:.12s">
<rect x="210" y="30" width="130" height="60" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2"/>
<text x="275" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">DataNode 1</text>
<text x="275" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:10px">store + forward</text>
</g>
<path d="M350 55 H410" stroke="#5eead4" stroke-width="2.5" marker-end="url(#pipe-a)"/>
<g v-click class="sc-in" style="--d:.2s">
<rect x="420" y="30" width="130" height="60" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2"/>
<text x="485" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">DataNode 2</text>
<text x="485" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:10px">store + forward</text>
</g>
<path d="M560 55 H620" stroke="#5eead4" stroke-width="2.5" marker-end="url(#pipe-a)"/>
<g v-click class="sc-in" style="--d:.28s">
<rect x="630" y="30" width="130" height="60" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2"/>
<text x="695" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">DataNode 3</text>
<text x="695" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:10px">store</text>
</g>
<path d="M695 95 H275" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 3" fill="none" marker-end="url(#pipe-b)"/>
<path d="M275 95 H75" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 3" fill="none" marker-end="url(#pipe-b)"/>
<text x="480" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px">ACKs: 3 → 2 → 1 → Client</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.86rem; color:#fecaca; font-weight:800">Parallel push</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Client uploads 3 copies — wastes client upload bandwidth</div>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:800">HDFS pipeline</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Client uploads <b>1 copy</b>; cluster bandwidth handles replication</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پایپ‌لاین نوشتن: به‌جای اینکه کلاینت سه بار دیتا را آپلود کند، آن را به ⁨DataNode 1⁩ می‌فرستد؛ آن نود محلی ذخیره می‌کند و به ⁨DataNode 2⁩ فوروارد می‌کند؛ دومی هم به ⁨DataNode 3⁩. تصدیق‌ها برعکس برمی‌گردند: سه به دو به یک به کلاینت.

نتیجه: کلاینت هر بایت را یک‌بار می‌فرستد و پهنای باند داخلی کلاستر کار تکثیر را انجام می‌دهد—صرفه‌جویی عظیم در آپلود کلاینت نسبت به ⁨parallel push⁩.

</div>
-->

---
layout: default
class: sc
section: Rack Awareness
---

<div class="sc-kicker">Replica Placement · Rack Topology</div>

# Balancing Fault Tolerance and Network Traffic

<div class="sc-lead" style="font-size: 0.86rem">Replication factor: <b style="color:#fde68a">3</b> via <span class="sc-mono" style="color:#99f6e4">dfs.replication</span></div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div>
<div class="sc-list" style="font-size: 0.78rem; gap: 0.28rem">
<div v-click class="item"><b style="color:#fde68a">Replica 1:</b> Local writer node (or random)</div>
<div v-click class="item"><b style="color:#fde68a">Replica 2:</b> A node in a <i>different</i> rack</div>
<div v-click class="item"><b style="color:#fde68a">Replica 3:</b> Different node in the <i>same</i> rack as #2</div>
</div>
<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Survives entire rack failure</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Cross-rack write traffic happens only once</div>
</div>
</div>
<svg viewBox="0 0 440 200" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="20" width="180" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8"/>
<text x="110" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Rack 1</text>
<rect x="50" y="70" width="120" height="50" rx="10" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2"/>
<text x="110" y="92" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Node A</text>
<text x="110" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Copy 1</text>
</g>
<path d="M200 95 H240" stroke="#fb923c" stroke-width="2.5"/>
<text x="220" y="82" text-anchor="middle" fill="#fdba74" style="font-size:9px">1×</text>
<g class="sc-in" style="--d:.2s">
<rect x="250" y="20" width="170" height="160" rx="14" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="1.8"/>
<text x="335" y="48" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Rack 2</text>
<rect x="275" y="65" width="120" height="42" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="335" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Node B · Copy 2</text>
<rect x="275" y="120" width="120" height="42" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="335" y="137" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Node C · Copy 3</text>
</g>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

سیاست جای‌گذاری با ضریب تکثیر پیش‌فرض سه—⁨dfs.replication⁩: رپلیکای اول روی نود نویسنده یا یک نود تصادفی؛ دومی روی رک دیگر؛ سومی روی نود دیگری در همان رک دوم.

این طراحی در برابر سوختن کامل یک سوئیچ یا قطع برق یک رک مقاوم است، در حالی که ترافیک عبوری از سوئیچ‌های گران‌قیمت بین‌رکی در زمان نوشتن فقط یک‌بار اتفاق می‌افتد.

</div>
-->

---
layout: default
class: sc
section: Failure
---

<div class="sc-kicker">Failure Detection · Self-Healing</div>

# Automated Healing in Commodity Clusters

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Heartbeats</div>
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">Every 3 seconds</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">DataNodes ping the NameNode</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Dead threshold</div>
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800; margin-top:0.35rem">~10 minutes of silence</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Avoids multi-TB re-replication on blips</div>
</div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<text x="60" y="28" fill="#93a6bd" style="font-size:11px">t=0</text>
<circle cx="60" cy="55" r="8" fill="#5eead4"/>
<text x="60" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:10px">HB</text>
<circle cx="140" cy="55" r="8" fill="#5eead4"/>
<text x="140" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:10px">HB</text>
<circle cx="220" cy="55" r="8" fill="#5eead4"/>
<text x="220" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:10px">HB</text>
<circle cx="300" cy="55" r="8" fill="rgba(148,163,184,0.4)" stroke="#64748b"/>
<text x="300" y="85" text-anchor="middle" fill="#94a3b8" style="font-size:10px">miss</text>
<path d="M320 55 H480" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4"/>
<text x="400" y="42" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">~10 min timer</text>
<rect x="490" y="30" width="140" height="50" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="560" y="60" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Mark dead</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="660" y="15" width="230" height="100" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="775" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Re-replication</text>
<text x="775" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Priority: 1 surviving copy</text>
<text x="775" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Throttled background copies</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨DataNode⁩ها هر سه ثانیه به ⁨NameNode⁩ ⁨heartbeat⁩ می‌زنند، اما نود فقط بعد از حدود ده دقیقه سکوت مرده اعلام می‌شود. چرا این‌قدر طولانی؟ تا در قطعی‌های موقت شبکه یا ری‌بوت کوتاه، تکثیر دوباره‌ی چندترابایتی بیهوده شروع نشود.

بعد از اعلام مرگ، بلوک‌هایی که کمتر از سه رپلیکای سالم دارند شناسایی می‌شوند؛ بلوک‌های تک‌نسخه‌ای اولویت می‌گیرند؛ و نرخ کپی تعمیرات محدود می‌شود تا جاب‌های پروداکشن آسیب نبینند.

</div>
-->

---
layout: default
class: sc
section: Integrity
---

<div class="sc-kicker">Data Integrity · Silent Corruption</div>

# Guarding Against Silent Disk Corruption

<div class="sc-grid-2 mt-2" style="gap: 0.6rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Client-side validation</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Checksum every <b style="color:#fde68a">512-byte</b> chunk</div>
<div class="item">Verified on read; bad replicas reported &amp; purged</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Background block scanner</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Runs periodically on DataNodes</div>
<div class="item">Checks cold data untouched for months</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
<g class="sc-in" style="--d:.2s">
<rect x="40" y="25" width="70" height="50" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a"/>
<text x="75" y="48" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">512 B</text>
<text x="75" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:9px">Σ</text>
<rect x="120" y="25" width="70" height="50" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a"/>
<text x="155" y="48" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">512 B</text>
<text x="155" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:9px">Σ</text>
<rect x="200" y="25" width="70" height="50" rx="6" fill="rgba(244,193,74,0.18)" stroke="#f4c14a"/>
<text x="235" y="48" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="700">512 B</text>
<text x="235" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:9px">Σ</text>
<text x="290" y="55" fill="#93a6bd" style="font-size:18px">…</text>
</g>
<path d="M320 50 H400" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.28s">
<rect x="410" y="20" width="470" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="645" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Scanner · bit-rot defense for archival blocks</text>
<text x="645" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Client verifies on read · DataNode scans in background</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مقابله با خرابی خاموش دیسک یا ⁨bit rot⁩: به ازای هر تکه‌ی پیش‌فرض ۵۱۲ بایتی چکسام محاسبه می‌شود؛ کلاینت موقع خواندن آن را بررسی می‌کند و رپلیکای خراب گزارش و پاک می‌شود.

همزمان اسکنر پس‌زمینه روی ⁨DataNode⁩ها دوره‌ای اجرا می‌شود تا داده‌های سردی که ماه‌ها خوانده نشده‌اند هم قبل از اینکه دیر شود شناسایی شوند.

</div>
-->

---
layout: default
class: sc
section: HA
---

<div class="sc-kicker">NameNode HA · Quorum Journaling</div>

# Eliminating the Single Point of Failure

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800">Active NameNode</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Serves all client reads &amp; writes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:800">Standby NameNode</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Keeps in-memory state hot</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:800">JournalNodes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Quorum edits, e.g. 2 of 3</div>
</div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="40" y="20" width="140" height="50" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2"/>
<text x="110" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Active NN</text>
<rect x="40" y="85" width="140" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="110" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Standby NN</text>
</g>
<path d="M190 45 H250" stroke="#f4c14a" stroke-width="2"/>
<path d="M190 105 H250" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="4 3"/>
<g class="sc-in" style="--d:.28s">
<rect x="260" y="30" width="90" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="305" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">JN 1</text>
<rect x="365" y="30" width="90" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="410" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">JN 2</text>
<rect x="470" y="30" width="90" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="515" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">JN 3</text>
<text x="410" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">quorum edit log</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="620" y="25" width="260" height="95" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c"/>
<text x="750" y="55" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">ZooKeeper + FC</text>
<text x="750" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">auto failover on Active crash</text>
<text x="750" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">DNs report to both NNs</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

برای حذف نقطه‌ی تکی خرابی ⁨NameNode⁩: یک ⁨Active⁩ همه‌ی خواندن و نوشتن کلاینت را سرو می‌کند؛ یک ⁨Standby⁩ حالت رم را داغ نگه می‌دارد. ادیت‌لاگ‌ها به اکثریت ⁨JournalNode⁩ها—مثلاً دو از سه—نوشته می‌شود و ⁨Standby⁩ مدام آن‌ها را دنبال و اعمال می‌کند.

⁨ZooKeeper⁩ به‌همراه کنترلرهای فیل‌اور، ارتقای فوری ⁨Standby⁩ را خودکار می‌کند. ⁨DataNode⁩ها هم‌زمان به هر دو ⁨NameNode⁩ گزارش بلوک می‌فرستند تا بعد از جابه‌جایی، نقشه بلوک از دست نرود.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Metadata Scale · Beyond One NameNode</div>

# When NameNode RAM Hits the Ceiling

<div class="sc-lead" style="font-size: 0.86rem">A single NameNode’s RAM caps total files and blocks</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">HDFS Federation</div>
<div class="sc-list mt-1" style="font-size: 0.74rem; gap: 0.2rem">
<div class="item">Independent NameNodes partition the namespace</div>
<div class="item"><span class="sc-mono" style="color:#99f6e4">/user</span> → NN1 · <span class="sc-mono" style="color:#99f6e4">/warehouse</span> → NN2</div>
<div class="item">All DataNodes shared across NameNodes</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Alternative approaches</div>
<div class="sc-list mt-1" style="font-size: 0.74rem; gap: 0.2rem">
<div class="item"><b>Ceph (CRUSH):</b> clients compute locations</div>
<div class="item"><b>Google Colossus:</b> distributed metadata DB</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.22s">
<rect x="40" y="20" width="160" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="120" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">NN 1 · /user</text>
<text x="120" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:11px">namespace slice</text>
<rect x="220" y="20" width="180" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="310" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">NN 2 · /warehouse</text>
<text x="310" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:11px">namespace slice</text>
</g>
<path d="M120 90 V105 H560" stroke="#5eead4" stroke-width="1.8" fill="none"/>
<path d="M310 90 V105" stroke="#5eead4" stroke-width="1.8"/>
<g class="sc-in" style="--d:.3s">
<rect x="420" y="20" width="460" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="650" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Shared DataNode pool</text>
<text x="650" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">DN A · DN B · DN C · DN D · …</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

رم یک ⁨NameNode⁩ سقف تعداد فایل و بلوک است. ⁨HDFS Federation⁩ فضای نام را بین چند ⁨NameNode⁩ مستقل تقسیم می‌کند—مثلاً یکی مالک ⁨/user⁩ و دیگری مالک ⁨/warehouse⁩—در حالی که همه‌ی ⁨DataNode⁩ها بین آن‌ها مشترک‌اند.

سیستم‌های مدرن‌تر مسیر دیگری رفته‌اند: در ⁨Ceph⁩ الگوریتم ⁨CRUSH⁩ به کلاینت اجازه می‌دهد محل بلوک را ریاضی حساب کند؛ ⁨Google Colossus⁩ مستر ⁨GFS⁩ را با یک پایگاه‌داده‌ی متادیتای توزیع‌شده جایگزین کرد.

</div>
-->

---
layout: default
class: sc
section: Small Files
---

<div class="sc-kicker">Anti-Pattern · Metadata Pressure</div>

# Death by Millions of Tiny Files

<div class="sc-lead" style="font-size: 0.86rem">Each file, directory, and block ≈ <b style="color:#fde68a">150 bytes</b> of NameNode RAM</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Disaster scenario</div>
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800; margin-top:0.4rem">100M tiny files</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">~<b>30 GB</b> NameNode RAM for a few hundred GB of real data</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Millions of tiny tasks → high setup latency</div>
</div>
<div v-click class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Standard solutions</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.25rem">
<div class="item"><b style="color:#99f6e4">SequenceFiles</b></div>
<div class="item"><b style="color:#99f6e4">Parquet</b></div>
<div class="item"><b style="color:#99f6e4">HAR</b> (Hadoop Archives)</div>
</div>
</div>
</div>

<svg viewBox="0 0 920 90" class="sc-svg mt-2">
<g class="sc-in" style="--d:.24s">
<rect x="40" y="15" width="360" height="60" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="220" y="40" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">30 GB metadata</text>
<text x="220" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">weighs down a few hundred GB of data</text>
</g>
<path d="M420 45 H480" stroke="#5eead4" stroke-width="2"/>
<polygon points="480,40 492,45 480,50" fill="#5eead4"/>
<g class="sc-in" style="--d:.32s">
<rect x="500" y="15" width="380" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="690" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Consolidate into large containers</text>
<text x="690" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fewer objects · less RAM · fewer tasks</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

معضل معروف فایل‌های کوچک: هر فایل، دایرکتوری و بلوک حدود صد و پنجاه بایت از رم ⁨NameNode⁩ را مصرف می‌کند. صد میلیون فایل چندکیلوبایتی می‌تواند حدود سی گیگابایت رم باارزش مستر را برای فقط چند صد گیگابایت داده‌ی واقعی هدر بدهد؛ پردازش هم میلیون‌ها تسک ریز با سربار بالای راه‌اندازی می‌سازد.

راه‌حل استاندارد: تجمیع در فرمت‌های کانتینر مثل ⁨SequenceFiles⁩، ⁨Parquet⁩ یا ⁨HAR⁩.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency · Write-Once Model</div>

# Relaxing POSIX for Scale and Simplicity

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div>
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 0.88rem; color:#fde68a">HDFS write-once rules</div>
<div class="sc-list mt-1" style="font-size: 0.76rem; gap: 0.22rem">
<div class="item">No in-place modify after close</div>
<div class="item">Append to end OK · overwrite middle <b style="color:#fecaca">not</b></div>
<div class="item">Single writer via NameNode <b>leases</b></div>
</div>
</div>
<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.86rem; color:#a7f3d0">Trade-offs</div>
<div class="sc-list mt-1" style="font-size: 0.74rem; gap: 0.2rem">
<div class="item">No complex multi-writer locks</div>
<div class="item">Ideal for logs, batch, analytics</div>
<div class="item">Not a drop-in local-disk replacement</div>
</div>
</div>
</div>
<svg viewBox="0 0 420 200" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="40" width="80" height="45" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="80" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">B0</text>
<rect x="140" y="40" width="80" height="45" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="180" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">B1</text>
<rect x="240" y="40" width="80" height="45" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2"/>
<text x="280" y="68" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">B2+</text>
</g>
<path d="M320 62 H370" stroke="#5eead4" stroke-width="2"/>
<polygon points="370,57 382,62 370,67" fill="#5eead4"/>
<text x="350" y="50" fill="#a7f3d0" style="font-size:10px">append</text>
<g class="sc-in" style="--d:.2s">
<rect x="80" y="120" width="260" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="210" y="150" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">✗ In-place overwrite blocked</text>
</g>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

مدل سازگاری ⁨write-once⁩ در ⁨HDFS⁩: بعد از بسته شدن فایل، ادیت درجا مجاز نیست؛ فقط الحاق به انتها پشتیبانی می‌شود و بازنویسی وسط فایل نه. در هر لحظه فقط یک نویسنده از طریق ⁨lease⁩ موقت ⁨NameNode⁩ مجاز است.

این انتخاب قفل‌گذاری پیچیده‌ی چندنویسنده‌ای را حذف می‌کند و برای لاگ، ورود دسته‌ای و پایپ‌لاین‌های تحلیلی عالی است—اما جایگزین قطره‌چکانی دیسک لوکال با دسترسی تصادفی نیست.

</div>
-->

---
layout: default
class: sc
section: Semantics
---

<div class="sc-kicker">Semantics Spectrum · Design Choices</div>

# Different Design Choices for Different Workloads

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">HDFS</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Strict append</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">Single writer · consistent views of closed files</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">GFS</div>
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800; margin-top:0.4rem">Atomic record append</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">Concurrent multi-client appends · apps must handle duplicates &amp; padding</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">POSIX DFS</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">Full POSIX</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">CephFS, Amazon EFS · random updates, byte-range locks, multi-writers</div>
</div>
</div>

<svg viewBox="0 0 920 80" class="sc-svg mt-3">
<rect x="40" y="15" width="840" height="50" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="460" y="45" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Simpler coordination ←————————→ Richer semantics, more latency risk</text>
</svg>
<!--
<div dir="rtl" lang="fa">

فلسفه‌های طراحی فرق می‌کنند. ⁨HDFS⁩ نویسنده‌ی تکی و الحاق سخت‌گیرانه دارد و برای فایل‌های بسته‌شده نمای سازگار می‌دهد. ⁨GFS⁩ الحاق اتمی رکورد را برای چند کلاینت همزمان پشتیبانی می‌کرد، اما اپلیکیشن باید با رکوردهای تکراری و شکاف‌های پدینگ کنار می‌آمد.

⁨CephFS⁩ و ⁨Amazon EFS⁩ مدل کامل ⁨POSIX⁩ دارند: به‌روزرسانی تصادفی درجا، قفل بازه‌ای بایت، و چند نویسنده—با پیچیدگی و احتمال جریمه‌ی تأخیر برای هماهنگی توزیع‌شده.

</div>
-->

---
layout: default
class: sc
section: Locality
---

<div class="sc-kicker">Data Locality · Move Compute</div>

# Compute Goes to Storage, Not Storage to Compute

<div class="sc-lead" style="font-size: 0.86rem">Shipping 100 TB of logs across the network wastes massive bandwidth</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-card-title" style="font-size: 0.88rem; color:#bae6fd">Locality strategy</div>
<div class="sc-list mt-1" style="font-size: 0.76rem; gap: 0.22rem">
<div class="item">Scheduler asks NameNode for block locations</div>
<div class="item">MapReduce / Spark tasks run on those DataNodes</div>
<div class="item">Reads over local disk/bus · tiny results cross the network</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div class="sc-card-title" style="font-size: 0.88rem; color:#fdba74">Modern cloud context</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Fast networks and separated compute/storage make locality less dominant in cloud-native setups</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="140" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Scheduler</text>
<text x="140" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:11px">place tasks by block map</text>
</g>
<path d="M250 55 H310" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.18s">
<rect x="320" y="15" width="160" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="400" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">DN A + task</text>
<text x="400" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local disk read</text>
<text x="400" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">count errors</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="510" y="15" width="160" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="590" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">DN B + task</text>
<text x="590" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local disk read</text>
<text x="590" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">count errors</text>
</g>
<path d="M680 55 H740" stroke="#f4c14a" stroke-width="2"/>
<g class="sc-in" style="--d:.34s">
<rect x="750" y="25" width="130" height="60" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="815" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Σ result</text>
<text x="815" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">tiny summary</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اصل طلایی ⁨Data Locality⁩: به‌جای کشیدن صد ترابایت لاگ روی شبکه، زمان‌بند از ⁨NameNode⁩ محل بلوک‌ها را می‌پرسد و تسک‌های ⁨MapReduce⁩ یا ⁨Spark⁩ را مستقیم روی همان ⁨DataNode⁩هایی اجرا می‌کند که دیسک حاوی بلوک را دارند. خواندن از باس محلی است و فقط خروجی فشرده‌ی تجمیعی از شبکه عبور می‌کند.

در کلاد مدرن، شبکه‌های سریع و جداسازی محاسبه از ذخیره‌سازی باعث شده این اصل کمتر غالب باشد—ولی ایده‌اش هنوز ارزشمند است.

</div>
-->

---
layout: default
class: sc
section: vs Object
---

<div class="sc-kicker">Comparison · Filesystem vs Objects</div>

# Hierarchical Filesystem vs. Flat Key-Value Store

<div class="sc-card mt-1" style="padding: 0.35rem 0.55rem">
<table class="sc-table" style="font-size: 0.74rem">
<thead>
<tr>
<th style="width: 22%">Dimension</th>
<th style="width: 39%">Distributed File System</th>
<th>Object Storage</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Structure</td>
<td>Real nested folders</td>
<td>Flat keys with <span class="sc-mono">/</span> prefixes</td>
</tr>
<tr v-click>
<td>Dir rename</td>
<td>Instant metadata pointer change</td>
<td>Copy &amp; delete every object</td>
</tr>
<tr v-click>
<td>Access</td>
<td>Native file APIs · mountable paths</td>
<td>HTTP REST (S3)</td>
</tr>
<tr v-click>
<td>Updates</td>
<td>Append / POSIX</td>
<td>Whole-object replacement</td>
</tr>
<tr v-click>
<td>Ops model</td>
<td>Managed cluster nodes</td>
<td>Fully managed cloud service</td>
</tr>
</tbody>
</table>
</div>
<!--
<div dir="rtl" lang="fa">

تفاوت اساسی ⁨DFS⁩ با ⁨Object Storage⁩ مثل ⁨S3⁩: در فایل‌سیستم توزیع‌شده پوشه‌های تو‌در‌تو واقعی وجود دارد و ⁨rename⁩ یک دایرکتوری فقط تغییر اشاره‌گر متادیتاست—در کسری از ثانیه. در آبجکت استوریج کلیدها مسطح‌اند و اسلش فقط پیشوند ظاهری است؛ برای تغییر نام یک «پوشه» باید تک‌تک آبجکت‌ها کپی و پاک شوند.

دسترسی هم فرق دارد: ای‌پی‌آی فایل و مسیر قابل‌مانت در برابر ⁨REST⁩ روی ⁨HTTP⁩، و به‌روزرسانی الحاق یا ⁨POSIX⁩ در برابر جایگزینی کل شیء.

</div>
-->

---
layout: default
class: sc
section: Cloud
---

<div class="sc-kicker">Cloud Shift · Decoupled Architecture</div>

# From On-Premises HDFS to Cloud Object Storage

<div class="sc-grid-2 mt-2" style="gap: 0.6rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Historical · Coupled</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800; margin-top:0.4rem">HDFS + YARN</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Disks and compute in the same bare-metal box</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Modern · Decoupled</div>
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">Object store + engines</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Durable data in S3/GCS · ephemeral Spark/Trino scale independently</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
<g class="sc-in" style="--d:.24s">
<rect x="40" y="20" width="280" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="180" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coupled cluster</text>
<text x="180" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">storage + compute together</text>
</g>
<path d="M340 50 H420" stroke="#5eead4" stroke-width="2.2"/>
<polygon points="420,45 432,50 420,55" fill="#5eead4"/>
<g class="sc-in" style="--d:.32s">
<rect x="440" y="15" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="540" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Compute layer</text>
<text x="540" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Spark · Trino</text>
<rect x="670" y="15" width="210" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="775" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Object storage</text>
<text x="775" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">S3 · GCS · durable</text>
</g>
</svg>

<div v-click class="mt-2" style="font-size: 0.8rem; color:#93a6bd; text-align: center">DFS remains crucial for on-premise clusters, HPC, and multi-server shared file access</div>
<!--
<div dir="rtl" lang="fa">

تحول معماری در کلاد: کلاسترهای تاریخی دیسک و محاسبه را در یک جعبه‌ی فیزیکی با ⁨HDFS⁩ به‌علاوه ⁨YARN⁩ ترکیب می‌کردند. معماری مدرن داده را پایدار در آبجکت استوریج مثل ⁨S3⁩ یا ⁨GCS⁩ نگه می‌دارد و انجین‌های زودگذر مثل ⁨Spark⁩ و ⁨Trino⁩ را مستقل اسکیل می‌کند؛ بک‌بون سریع کلاد جریمه‌ی ذخیره‌سازی ریموت را کم کرده است.

با این حال ⁨DFS⁩ برای کلاسترهای آن‌پرمیس، ⁨HPC⁩ و اشتراک فایل چندسروری همچنان حیاتی است.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Framework · Workload Fit</div>

# Workload Evaluation Matrix

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:800">Distributed File System</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">HDFS / Lustre · large sequential batch · on-prem / HPC · real directories</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:800">Managed File Storage</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">EFS / Filestore · shared config, state, standard POSIX files</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:800">Object Storage</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Cloud data lakes, backups, media, static files</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">Block Storage / Database</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Low-latency random reads/writes and small records</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="30" y="15" width="150" height="65" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="105" y="42" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="700">Batch analytics</text>
<text x="105" y="60" text-anchor="middle" fill="#fde68a" style="font-size:10px">→ DFS</text>
<rect x="200" y="15" width="150" height="65" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="275" y="42" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="700">Shared files</text>
<text x="275" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:10px">→ Managed FS</text>
<rect x="370" y="15" width="150" height="65" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="445" y="42" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="700">Media / lakes</text>
<text x="445" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:10px">→ Object</text>
<rect x="540" y="15" width="150" height="65" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="615" y="42" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="700">Random I/O</text>
<text x="615" y="60" text-anchor="middle" fill="#fecaca" style="font-size:10px">→ Block / DB</text>
<rect x="710" y="15" width="180" height="65" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="800" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Pick by access pattern</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

درخت تصمیم‌گیری: برای فایل‌های بزرگ با خواندن ترتیبی در جاب‌های دسته‌ای، زیرساخت آن‌پرمیس یا ⁨HPC⁩، و نیاز به معنای واقعی دایرکتوری—⁨HDFS⁩ یا ⁨Lustre⁩. وقتی چند سرور باید کانفیگ، استیت یا فایل ⁨POSIX⁩ استاندارد را شریک شوند—⁨EFS⁩ یا ⁨Filestore⁩.

برای دریاچه‌ی داده ابری، بکاپ، رسانه و فایل‌های استاتیک—آبجکت استوریج. برای خواندن و نوشتن تصادفی کم‌تأخیر و رکوردهای کوچک—بلاک استوریج یا دیتابیس. الگو و محیط اجرا انتخاب را تعیین می‌کند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary · Core Principles</div>

# Core DFS Principles

<div class="sc-list mt-1" style="font-size: 0.8rem; gap: 0.32rem">
<div v-click class="item">Decouple metadata (<b style="color:#fde68a">NameNode</b>) from streaming data (<b style="color:#99f6e4">DataNodes</b>)</div>
<div v-click class="item">Use large blocks (<b style="color:#fde68a">128 MB</b>) to optimize RAM and sequential I/O</div>
<div v-click class="item">Replicate across racks via write pipelines — durability and bandwidth</div>
<div v-click class="item">Mitigate metadata limits with HA, Federation, and container formats</div>
<div v-click class="item">Decoupled object storage dominates cloud analytics; DFS excels on-prem &amp; POSIX</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<rect x="20" y="10" width="140" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="90" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Client</text>
<path d="M170 34 H210" stroke="#94a3b8" stroke-width="2"/>
<rect x="210" y="10" width="180" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="300" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">NameNode HA</text>
<path d="M400 34 H440" stroke="#94a3b8" stroke-width="2"/>
<rect x="440" y="10" width="460" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="670" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Rack-aware DataNodes · pipelines · replicas</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Are your batch workloads bottlenecked by NameNode metadata or network saturation?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: متادیتا را از استریم داده جدا کنید؛ بلوک‌های ۱۲۸ مگابایتی رم و خواندن ترتیبی را بهینه می‌کنند؛ تکثیر بین‌رکی با پایپ‌لاین نوشتن دوام و پهنای باند را متعادل می‌کند؛ محدودیت متادیتا را با ⁨HA⁩، فدراسیون و فرمت‌های کانتینر مدیریت کنید؛ و در کلاد اغلب آبجکت استوریج غالب است، در حالی که ⁨DFS⁩ در آن‌پرمیس و بارهای ⁨POSIX⁩ می‌درخشد.

سؤال پایانی برای کامنت‌ها: آیا گلوگاه جاب‌های دسته‌ای شما متادیتای ⁨NameNode⁩ است یا اشباع شبکه؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
