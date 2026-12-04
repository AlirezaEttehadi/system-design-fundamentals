---
theme: default
title: Block Storage
info: |
  Block Storage — System Design Fundamentals, Session 73.
  A Persian-narrated educational video covering addressable block volumes,
  filesystems, local vs network-attached storage, IOPS/throughput/latency,
  cloud volume tiers, intra-zone replication, multi-attach caveats,
  incremental snapshots and consistency, vertical and RAID 0 scaling,
  and where block storage fits beside file and object storage.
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
  ogTitle: Block Storage
  ogDescription: Databases · Virtual Machines · Random I/O · System Design
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 73</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Block<br><span style="color:#99f6e4">Storage</span></h1>
<div class="mt-3 text-base muted leading-snug">Fast, Addressable Storage for Data-Intensive Systems</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Databases</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Virtual Machines</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Random I/O</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">System Design</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<defs>
<marker id="cov-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="140" y="18" width="180" height="52" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="230" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Database</text>
<text x="230" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">server</text>
</g>
<path d="M230 70 V98" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<g class="sc-in" style="--d:.18s">
<rect x="70" y="100" width="320" height="150" rx="16" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2"/>
<text x="230" y="128" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Virtual Disk · Blocks</text>
<g>
<rect x="95" y="148" width="48" height="40" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="119" y="173" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">0</text>
<rect x="151" y="148" width="48" height="40" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="175" y="173" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">1</text>
<rect x="207" y="148" width="48" height="40" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="231" y="173" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">2</text>
<rect x="263" y="148" width="48" height="40" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="287" y="173" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">3</text>
<rect x="319" y="148" width="48" height="40" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="343" y="173" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">4</text>
</g>
<text x="230" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">numbered, fixed-size units</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید. موضوع امروز ⁨Block Storage⁩ است: فضای ذخیره‌سازی سریع و آدرس‌پذیر برای سیستم‌های داده‌محور.

سیستم‌هایی مثل دیتابیس، ماشین مجازی، پیام‌بر و موتور جست‌وجو همه به فضای ذخیره‌سازی نیاز دارند. در حدود دوازده تا پانزده دقیقه می‌بینیم ⁨block storage⁩ چطور دسترسی سریع به داده را فراهم می‌کند، با ⁨object storage⁩ چه فرقی دارد، و چه وقت ⁨local⁩ یا ⁨network-attached⁩ را انتخاب کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Access Pattern · Why Blocks Exist</div>

# A Database Changes Small Pieces of Large Files

<div class="sc-lead" style="font-size: 0.86rem">Example: update an <b>8 KB</b> page inside a <b>50 GB</b> table file</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click class="sc-card bad" style="padding: 0.75rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Object storage</div>
<div style="font-size: 0.95rem; color:#fecaca; font-weight:800; margin-top:0.45rem">Rewrite the whole object</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">One small change → replace a huge blob</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="18" width="280" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="160" y="41" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">50 GB object · full rewrite</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Block storage</div>
<div style="font-size: 0.95rem; color:#a7f3d0; font-weight:800; margin-top:0.45rem">Address and update changed blocks</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Touch only the pages that changed</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="18" width="40" height="36" rx="6" fill="rgba(148,163,184,0.15)" stroke="#64748b"/>
<rect x="68" y="18" width="40" height="36" rx="6" fill="rgba(52,211,153,0.28)" stroke="#34d399"/>
<rect x="116" y="18" width="40" height="36" rx="6" fill="rgba(148,163,184,0.15)" stroke="#64748b"/>
<rect x="164" y="18" width="40" height="36" rx="6" fill="rgba(52,211,153,0.28)" stroke="#34d399"/>
<rect x="212" y="18" width="40" height="36" rx="6" fill="rgba(148,163,184,0.15)" stroke="#64748b"/>
<rect x="260" y="18" width="40" height="36" rx="6" fill="rgba(148,163,184,0.15)" stroke="#64748b"/>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک دیتابیس فروشگاهی را تصور کنید: در هر ثانیه هزاران تغییر کوچک در بخش‌های مختلف فایل‌های بزرگ رخ می‌دهد—مثلاً به‌روزرسانی یک صفحه‌ی هشت کیلوبایتی داخل یک فایل جدول پنجاه گیگابایتی.

اگر هر تغییر کوچک یعنی بازنویسی کل یک ⁨object⁩ بزرگ، سیستم از پا می‌افتد. الگوی دسترسی تصادفی و تغییر درجا با نیاز دیتابیس سازگارتر است؛ برای همین ⁨block storage⁩ فقط بلوک‌های تغییرکرده را آدرس می‌دهد و به‌روز می‌کند—نه اینکه کل شیء را از نو بنویسد. این مقایسه برای همان ⁨workload⁩ است، نه اینکه ⁨object storage⁩ برای رسانه‌ها، بکاپ یا لاگ نامناسب باشد.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Core Model · Addressable Array</div>

# A Volume Is an Addressable Array of Fixed-Size Blocks

<div class="sc-lead" style="font-size: 0.86rem">The device sees numbered blocks—not filenames or folders</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="40" width="56" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="58" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">0</text>
<rect x="94" y="40" width="56" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="122" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">1</text>
<rect x="158" y="40" width="56" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="186" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2</text>
<rect x="222" y="40" width="56" height="48" rx="7" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2"/>
<text x="250" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">3</text>
<rect x="286" y="40" width="56" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="314" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">4</text>
<rect x="350" y="40" width="56" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="378" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">5</text>
<text x="430" y="70" fill="#93a6bd" style="font-size:22px" font-weight="700">…</text>
<rect x="460" y="40" width="70" height="48" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="495" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">N−1</text>
</g>
<path d="M250 88 V118" stroke="#5eead4" stroke-width="2"/>
<g class="sc-in" style="--d:.2s">
<rect x="170" y="120" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="250" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">4 KB block</text>
<text x="250" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:12px">common size</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="580" y="40" width="310" height="150" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="735" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Each block has a numeric address</text>
<text x="735" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No filenames · no folders</text>
<text x="735" y="148" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700" class="sc-mono">1 TB ≈ 268 million 4 KB blocks</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تعریف پایه این است: یک ⁨volume⁩ آرایه‌ای آدرس‌پذیر از بلوک‌های هم‌اندازه است. هر بلوک یک آدرس عددی دارد و خودِ دستگاه بلوکی چیزی از نام فایل یا پوشه نمی‌داند.

اندازه‌ی رایج بلوک حدود چهار کیلوبایت است. برای تصویر ذهنی: یک ترابایت تقریباً دویست‌وشصت‌وهشت میلیون بلوک چهار کیلوبایتی است—عدد تقریبی منبع برای حس مقیاس.

</div>
-->

---
layout: default
class: sc
section: Filesystem
---

<div class="sc-kicker">Layer Above Blocks · Organization</div>

# Block Devices Store Blocks; Filesystems Organize Them

<div class="sc-lead" style="font-size: 0.86rem">Raw volume → format → map paths and offsets to blocks</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<defs>
<marker id="fs-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="30" y="50" width="200" height="120" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2"/>
<text x="130" y="95" text-anchor="middle" fill="#fdba74" style="font-size:15px" font-weight="800">Raw Volume</text>
<text x="130" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">blocks only</text>
</g>
<path d="M230 110 H290" stroke="#5eead4" stroke-width="2.5" marker-end="url(#fs-a)"/>
<g class="sc-in" style="--d:.16s">
<rect x="290" y="50" width="240" height="120" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="2"/>
<text x="410" y="88" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Format</text>
<text x="410" y="114" text-anchor="middle" fill="#c4b5fd" style="font-size:13px" class="sc-mono">ext4 / XFS / NTFS</text>
<text x="410" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">filesystem on disk</text>
</g>
<path d="M530 110 H590" stroke="#5eead4" stroke-width="2.5" marker-end="url(#fs-a)"/>
<g class="sc-in" style="--d:.26s">
<rect x="590" y="40" width="300" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
<text x="740" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Filesystem Maps</text>
<text x="740" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">file paths + offsets</text>
<text x="740" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:13px">→ numbered blocks</text>
<text x="740" y="158" text-anchor="middle" fill="#fde68a" style="font-size:12px" class="sc-mono">/var/lib/pg/… → blocks</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

وقتی یک ⁨volume⁩ به سرور متصل می‌شود، سیستم‌عامل آن را مثل دیسک خام می‌بیند—فقط بلوک. فایل‌سیستم‌هایی مثل ⁨ext4⁩ و ⁨XFS⁩ در لینوکس یا ⁨NTFS⁩ در ویندوز، ساختار فایل‌ها و پوشه‌ها را روی همان بلوک‌ها می‌سازند.

کار فایل‌سیستم این است که مسیر فایل و ⁨offset⁩ داخل فایل را به آدرس بلوک‌ها نگاشت کند. بدون آن، برنامه فقط با اعداد خام بلوک سروکار دارد.

</div>
-->

---
layout: default
class: sc
section: Write Path
---

<div class="sc-kicker">One Write · End to End</div>

# Following One Database Write

<div class="sc-lead" style="font-size: 0.86rem">PostgreSQL page → filesystem → two addressed blocks</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<defs>
<marker id="wr-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.05s">
<rect x="20" y="30" width="200" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1. PostgreSQL</text>
<text x="120" y="86" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">writes 8 KB page</text>
<text x="120" y="106" text-anchor="middle" fill="#93a6bd" style="font-size:11px">at file offset X</text>
</g>
<path d="M220 75 H270" stroke="#5eead4" stroke-width="2" marker-end="url(#wr-a)"/>
<g class="sc-in" style="--d:.14s">
<rect x="270" y="30" width="220" height="90" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="2"/>
<text x="380" y="62" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">2. Filesystem</text>
<text x="380" y="86" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">maps offset → blocks</text>
<text x="380" y="106" text-anchor="middle" fill="#fde68a" style="font-size:11px" class="sc-mono">1,000,000 · 1,000,001</text>
</g>
<path d="M490 75 H540" stroke="#5eead4" stroke-width="2" marker-end="url(#wr-a)"/>
<g class="sc-in" style="--d:.23s">
<rect x="540" y="20" width="360" height="110" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2"/>
<text x="720" y="48" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">3. Block device overwrites those blocks</text>
<rect x="580" y="68" width="100" height="42" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="630" y="94" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">1,000,000</text>
<rect x="700" y="68" width="100" height="42" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399"/>
<text x="750" y="94" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">1,000,001</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="180" y="160" width="560" height="50" rx="12" fill="rgba(148,163,184,0.1)" stroke="#64748b"/>
<text x="460" y="191" text-anchor="middle" fill="#93a6bd" style="font-size:14px" font-weight="700">4. Unrelated blocks remain untouched</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسیر یک نوشتن را مرحله‌به‌مرحله دنبال کنیم. ⁨PostgreSQL⁩ یک صفحه‌ی هشت کیلوبایتی را در ⁨offset⁩ مشخصی از فایل می‌نویسد. فایل‌سیستم آن ⁨offset⁩ را به دو بلوک چهار کیلوبایتی نگاشت می‌کند—در مثال منبع آدرس‌های یک‌میلیون و یک‌میلیون‌ویک.

دستگاه بلوکی فقط همان دو بلوک را بازنویسی می‌کند و بقیه‌ی بلوک‌های نامرتبط دست‌نخورده می‌مانند. این همان دلیل سرعت برای تغییرات کوچک تصادفی است.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Separation of Concerns · Who Knows What</div>

# The Block Device Does Not Need to Understand the File

<div class="sc-lead" style="font-size: 0.86rem">Logic above · addressed block I/O below</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click class="sc-card" style="padding: 0.8rem 0.95rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.95rem; color:#bae6fd; font-weight:800">Above the device</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Database &amp; filesystem logic</div>
<div class="mt-3" style="font-size: 0.82rem; color:#d5e0ee; line-height: 1.5">
<div>• Some databases manage their own memory buffers</div>
<div class="mt-1">• Some may bypass parts of filesystem caching, e.g. <span class="sc-mono" style="color:#99f6e4">O_DIRECT</span></div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.8rem 0.95rem; border-color: rgba(251,146,60,0.5)">
<div style="font-size: 0.95rem; color:#fdba74; font-weight:800">At the block device</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Reads and writes target numbered blocks</div>
<div class="mt-3" style="font-size: 0.82rem; color:#d5e0ee; line-height: 1.5">
<div>• No need to understand the file layout</div>
<div class="mt-1">• Just addressable block operations</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

وظایف را از هم جدا کنیم: دیتابیس و فایل‌سیستم منطق فایل، صفحه و بافر را می‌فهمند؛ دستگاه بلوکی فقط خواندن و نوشتن روی بلوک‌های شماره‌دار را انجام می‌دهد و لازم نیست فایل را بشناسد.

بعضی دیتابیس‌ها برای کنترل بهتر الگوی دسترسی، خودشان مدیریت بافر دارند یا بخشی از کش سیستم‌عامل را دور می‌زنند—مثلاً با ⁨O_DIRECT⁩. ولی در هر صورت، لایهٔ پایین همان ⁨I/O⁩ روی بلوک‌های آدرس‌دار است.

</div>
-->

---
layout: default
class: sc
section: Local
---

<div class="sc-kicker">Placement · Physically Attached</div>

# Local Storage: Lowest Latency, Tied to the Machine

<div class="sc-lead" style="font-size: 0.86rem">NVMe inside the server — no network hop</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="80" y="30" width="360" height="160" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2"/>
<text x="260" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Server</text>
<rect x="140" y="85" width="240" height="70" rx="12" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="2"/>
<text x="260" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">NVMe SSD</text>
<text x="260" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:12px">physically attached</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="520" y="30" width="360" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="700" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Latency often well under 1 ms</text>
<text x="700" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">High IOPS and throughput</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="520" y="120" width="360" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="700" y="148" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Machine failure / removal</text>
<text x="700" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:12px">data unavailable or lost</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ذخیره‌سازی محلی یعنی دیسک فیزیکی داخل خود سرور—مثل ⁨NVMe SSD⁩. رفت‌وبرگشت شبکه ندارد، برای همین تأخیر معمولاً خیلی کمتر از یک میلی‌ثانیه است و ⁨IOPS⁩ و توان انتقال بالایی می‌دهد.

محدودیت مهم: داده به همان ماشین گره خورده است. اگر سرور از کار بیفتد یا برداشته شود، داده ممکن است در دسترس نباشد یا از دست برود. این هشدار را برای اسلاید بعد در ذهن نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Local Fits
---

<div class="sc-kicker">When Local Wins · Rebuildable &amp; Replicated</div>

# Good Fits for Local Disks

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem; margin-bottom: 0.45rem">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800">Rebuildable caches</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem; margin-bottom: 0.45rem">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800">Temporary files and sort spill</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem; margin-bottom: 0.45rem">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800">Build artifacts</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800">Replicated systems</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Cassandra · Kafka · Elasticsearch</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">AWS instance store</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.45rem">Survives a normal reboot</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Lost on stop/termination or hardware failure</div>
<div class="mt-3 sc-card bad" style="padding: 0.45rem 0.65rem">
<div style="font-size: 0.75rem; color:#fecaca; font-weight:700">Not independent persistence</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دیسک محلی برای داده‌ای مناسب است که قابل بازسازی باشد: کش‌ها، فایل‌های موقت و ⁨sort spill⁩، و ⁨build artifact⁩ها. در سیستم‌های دارای ⁨replication⁩ مثل ⁨Cassandra⁩، ⁨Kafka⁩ و ⁨Elasticsearch⁩، از دست رفتن یک نود ممکن است با دادهٔ نودهای دیگر جبران شود.

برای ⁨AWS instance store⁩ مثال منبع دقیق است: داده در توقف یا خاتمه‌ی ⁨instance⁩ یا خرابی سخت‌افزار از دست می‌رود، اما یک ریبوت عادی را تحمل می‌کند. پس برای داده‌ای که باید مستقل از ماشین زنده بماند، کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Network
---

<div class="sc-kicker">Remote Volume · Still Looks Like a Disk</div>

# A Remote Volume That Still Looks Like a Disk

<div class="sc-lead" style="font-size: 0.86rem">Separate storage system · format, mount, use like a disk</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<defs>
<marker id="net-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="40" y="50" width="160" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">OS sees a disk</text>
</g>
<path d="M200 100 H280" stroke="#5eead4" stroke-width="2.5" marker-end="url(#net-a)"/>
<g class="sc-in" style="--d:.14s">
<rect x="280" y="70" width="140" height="60" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="350" y="106" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Network</text>
</g>
<path d="M420 100 H500" stroke="#5eead4" stroke-width="2.5" marker-end="url(#net-a)"/>
<g class="sc-in" style="--d:.22s">
<rect x="500" y="40" width="200" height="120" rx="14" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2"/>
<text x="600" y="85" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Remote Volume</text>
<text x="600" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">storage system</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="740" y="40" width="150" height="120" rx="14" fill="rgba(148,163,184,0.1)" stroke="#64748b" stroke-dasharray="5 4"/>
<text x="815" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">vs Local</text>
<text x="815" y="112" text-anchor="middle" fill="#64748b" style="font-size:11px">NVMe in box</text>
</g>
</svg>

<div class="sc-chips mt-1" style="gap: 0.45rem">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.15rem 0.6rem">SAN: iSCSI / Fibre Channel</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.15rem 0.6rem">Cloud example: Amazon EBS</span>
</div>
<!--
<div dir="rtl" lang="fa">

در ⁨network-attached block storage⁩، خودِ ⁨volume⁩ روی یک سیستم ذخیره‌سازی جدا از سرور زندگی می‌کند و سرور از طریق شبکه روی آن می‌خواند و می‌نویسد. از دید سیستم‌عامل همچنان شبیه دیسک است: فرمت می‌کنید، ⁨mount⁩ می‌کنید و مثل دیسک محلی استفاده می‌کنید.

در دیتاسنتر اغلب از ⁨SAN⁩ با ⁨iSCSI⁩ یا ⁨Fibre Channel⁩ حرف می‌زنیم؛ در ابر، نمونه‌ی منبع ⁨Amazon EBS⁩ است. این‌ها مثال‌اند، نه تعریف جهان‌شمول همه‌ی ارائه‌دهنده‌ها.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-offs · Latency vs Portability</div>

# Local vs. Network-Attached

<div class="sc-card mt-2" style="padding: 0.45rem 0.7rem">
<table class="sc-table" style="font-size: 0.82rem">
<thead>
<tr>
<th style="width: 28%">Dimension</th>
<th class="up" style="width: 36%">Local</th>
<th class="out" style="width: 36%">Network-Attached</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Latency</td>
<td class="up">Lowest</td>
<td class="out">Higher; includes a network hop</td>
</tr>
<tr v-click>
<td>Survives server failure</td>
<td class="up">No</td>
<td class="out">Yes; attach volume to a new server</td>
</tr>
<tr v-click>
<td>Resize / change tier</td>
<td class="up">Fixed with machine</td>
<td class="out">Often supported</td>
</tr>
<tr v-click>
<td>Snapshots</td>
<td class="up">Not built in</td>
<td class="out">Often supported</td>
</tr>
<tr v-click>
<td>Typical fit</td>
<td class="up">Caches, temp, self-replicating</td>
<td class="out">Databases, boot disks, stateful servers</td>
</tr>
</tbody>
</table>
</div>
<!--
<div dir="rtl" lang="fa">

هیچ‌کدام مطلقاً بهتر نیست. ⁨Local⁩ کم‌تأخیرترین است اما با از کار افتادن ماشین داده را نگه نمی‌دارد؛ ⁨network-attached⁩ یک پرش شبکه اضافه می‌کند، اما معمولاً می‌توان ⁨volume⁩ را به سرور جدید وصل کرد، سایز یا رده را تغییر داد و از ⁨snapshot⁩ استفاده کرد.

انتخاب را بر اساس ⁨latency⁩ موردنیاز، تحمل خرابی ماشین، نیاز به ⁨resize⁩ و ⁨snapshot⁩، و نوع ⁨workload⁩ انجام دهید—نه بر اساس مد روز.

</div>
-->

---
layout: default
class: sc
section: IOPS
---

<div class="sc-kicker">Performance · Two Different Limits</div>

# IOPS and Throughput

<div class="sc-lead" style="font-size: 0.86rem"><b>Throughput = IOPS × operation size</b></div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">IOPS</div>
<div style="font-size: 0.92rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Operations per second</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Small random reads may hit IOPS first</div>
<svg viewBox="0 0 320 56" class="sc-svg mt-2">
<rect x="8" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<rect x="42" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<rect x="76" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<rect x="110" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<rect x="144" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<rect x="178" y="12" width="28" height="28" rx="4" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/>
<text x="250" y="32" fill="#fde68a" style="font-size:12px" font-weight="700">many 4 KB</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Throughput</div>
<div style="font-size: 0.92rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">Data transferred per second</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Large sequential reads may hit throughput first</div>
<svg viewBox="0 0 320 56" class="sc-svg mt-2">
<rect x="8" y="12" width="120" height="28" rx="6" fill="rgba(94,234,212,0.22)" stroke="#5eead4"/>
<rect x="138" y="12" width="120" height="28" rx="6" fill="rgba(94,234,212,0.22)" stroke="#5eead4"/>
<text x="280" y="32" fill="#99f6e4" style="font-size:12px" font-weight="700">1 MB</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو محدودیت متفاوت داریم: ⁨IOPS⁩ تعداد عملیات خواندن و نوشتن در ثانیه است؛ ⁨throughput⁩ حجم داده‌ای است که در ثانیه جابه‌جا می‌شود. رابطه‌ی ساده: ⁨Throughput = IOPS × اندازهٔ هر عملیات⁩.

خواندن‌های کوچک تصادفی—مثل صفحات دیتابیس—ممکن است اول به سقف ⁨IOPS⁩ برسند. کارهای بزرگ ترتیبی مثل بکاپ ممکن است زودتر به سقف ⁨throughput⁩ برخورد کنند. پس یک عدد به‌تنهایی کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Performance · Time Per Operation</div>

# Latency Is the Time for One Operation

<div class="sc-lead" style="font-size: 0.86rem">Serial waits add up · queues grow near capacity</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<text x="40" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Five serial reads</text>
<rect x="40" y="45" width="100" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="90" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">R1</text>
<rect x="150" y="45" width="100" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="200" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">R2</text>
<rect x="260" y="45" width="100" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="310" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">R3</text>
<rect x="370" y="45" width="100" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="420" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">R4</text>
<rect x="480" y="45" width="100" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185"/>
<text x="530" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">R5</text>
<text x="620" y="68" fill="#fde68a" style="font-size:13px" font-weight="700">Σ wait times</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="120" width="840" height="70" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a"/>
<text x="460" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Near volume limits → queue grows → latency rises</text>
<text x="460" y="174" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Monitor latency and queue length—not IOPS alone</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Latency⁩ زمان یک عملیات است و از ⁨IOPS⁩ و ⁨throughput⁩ جداست. اگر یک تراکنش چند خواندن را پشت سر هم انجام دهد، تأخیر هر کدام جمع می‌شود—مثل پنج خواندن سریالی که زمان انتظارشان روی هم می‌نشیند.

وقتی ⁨volume⁩ به سقف ظرفیت نزدیک می‌شود، صف تشکیل می‌شود و ⁨latency⁩ بالا می‌رود. پس فقط نگاه‌کردن به ⁨IOPS⁩ کافی نیست؛ ⁨latency⁩ و طول صف را هم پایش کنید.

</div>
-->

---
layout: default
class: sc
section: Tiers
---

<div class="sc-kicker">Cloud Volumes · Performance Has a Price</div>

# Choosing a Cloud Volume Tier

<div class="sc-lead" style="font-size: 0.86rem">Source examples from Amazon EBS — not universal guarantees</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click class="sc-card" style="padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">Source example</div>
<div style="font-size: 1.05rem; color:#fde68a; font-weight:800; margin-top:0.4rem">EBS gp3 baseline</div>
<div class="mt-3 sc-mono" style="font-size: 0.95rem; color:#eaf0f8">3,000 IOPS</div>
<div class="mt-1 sc-mono" style="font-size: 0.95rem; color:#eaf0f8">125 MB/s</div>
<div class="sc-card-sub mt-3" style="font-size: 0.76rem">More performance can be provisioned</div>
</div>
<div v-click class="sc-card" style="padding: 0.85rem 0.95rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Source example</div>
<div style="font-size: 1.05rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">io2</div>
<div class="sc-card-sub mt-3" style="font-size: 0.8rem; line-height: 1.5">Designed for heavier database workloads</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.5">Higher IOPS · more consistent latency · higher cost</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در ابر، رده‌ی ⁨volume⁩ قیمت دارد. طبق نمونه‌ی منبع، خط پایه‌ی ⁨EBS gp3⁩ سه هزار ⁨IOPS⁩ و صدوبیست‌وپنج مگابایت بر ثانیه است و می‌توان عملکرد بیشتری ⁨provision⁩ کرد. ⁨io2⁩ برای ⁨workload⁩های سنگین‌تر دیتابیس طراحی شده: ⁨IOPS⁩ بالاتر و ⁨latency⁩ پایدارتر، با هزینه‌ی بیشتر.

این اعداد مثال منبع‌اند، نه خاصیت همه‌ی ابرها. حجم را با الگوی ⁨workload⁩ و محدودیت‌های واقعی هماهنگ کنید—نه با یک عدد تکی روی کاتالوگ.

</div>
-->

---
layout: default
class: sc
section: Internals
---

<div class="sc-kicker">Behind the Virtual Disk · Replication</div>

# One Virtual Volume, Multiple Storage Servers

<div class="sc-lead" style="font-size: 0.86rem">Not one dedicated physical disk · pieces replicated</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<defs>
<marker id="rep-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="40" y="70" width="160" height="80" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">VM</text>
<text x="120" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">block write</text>
</g>
<path d="M200 110 H280" stroke="#5eead4" stroke-width="2" marker-end="url(#rep-a)"/>
<g class="sc-in" style="--d:.16s">
<rect x="280" y="40" width="160" height="60" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="360" y="75" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Storage A</text>
<rect x="280" y="115" width="160" height="60" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="360" y="150" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Storage B</text>
</g>
<path d="M440 70 H520" stroke="#5eead4" stroke-width="2" marker-end="url(#rep-a)"/>
<path d="M440 145 H520" stroke="#5eead4" stroke-width="2" marker-end="url(#rep-a)"/>
<g class="sc-in" style="--d:.28s">
<rect x="520" y="55" width="360" height="110" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
<text x="700" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Replicas stored</text>
<text x="700" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Write ACK after replica storage</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پشت‌صحنه‌ی یک ⁨volume⁩ ابری معمولاً یک دیسک فیزیکی اختصاصی نیست. ارائه‌دهنده ⁨volume⁩ مجازی را بین چند ⁨storage server⁩ تکه‌تکه می‌کند، قطعات را ⁨replicate⁩ می‌کند، و تأیید نوشتن را پس از ذخیره‌شدن روی ⁨replica⁩ها می‌فرستد.

از دید شما هنوز یک دیسک است؛ از دید زیرساخت، چند سرور ذخیره‌سازی هماهنگ با هم کار می‌کنند. در اسلاید بعد می‌بینیم این ⁨replication⁩ معمولاً داخل یک ⁨zone⁩ می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Zones
---

<div class="sc-kicker">Durability vs Cross-Zone HA</div>

# Replication Within a Zone Is Not Cross-Zone High Availability

<div class="sc-lead" style="font-size: 0.86rem">A volume is tied to its Availability Zone</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="420" height="160" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2"/>
<text x="250" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Availability Zone A</text>
<rect x="70" y="70" width="100" height="80" rx="10" fill="rgba(251,146,60,0.18)" stroke="#fb923c"/>
<text x="120" y="115" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Replica</text>
<rect x="200" y="70" width="100" height="80" rx="10" fill="rgba(251,146,60,0.18)" stroke="#fb923c"/>
<text x="250" y="115" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Replica</text>
<rect x="330" y="70" width="100" height="80" rx="10" fill="rgba(251,146,60,0.18)" stroke="#fb923c"/>
<text x="380" y="115" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Replica</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="520" y="20" width="360" height="160" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2"/>
<text x="700" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Availability Zone B</text>
<rect x="600" y="80" width="200" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="700" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">DB replica / snapshot use</text>
<text x="700" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still matters across zones</text>
</g>
</svg>

<div class="sc-chips mt-1" style="gap: 0.4rem">
<span class="sc-chip" style="font-size: 0.65rem; padding: 0.1rem 0.5rem">Zone outage → volume unavailable</span>
<span class="sc-chip gold" style="font-size: 0.62rem; padding: 0.1rem 0.45rem">Source AWS ex.: gp3 99.8–99.9% · io2 99.999% annual durability</span>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Replication⁩ معمولاً داخل یک ⁨Availability Zone⁩ است؛ ⁨volume⁩ به همان ⁨zone⁩ گره خورده. قطعی یک ⁨zone⁩ می‌تواند ⁨volume⁩ را از دسترس خارج کند—این ⁨high availability⁩ بین ⁨zone⁩ها نیست.

برای تاب‌آوری واقعی هنوز به ⁨snapshot⁩ و ⁨replica⁩های دیتابیس در ⁨zone⁩های دیگر نیاز دارید. اعداد ⁨durability⁩ سالانه‌ی منبع برای نمونه‌ی ⁨AWS⁩—⁨gp3⁩ حدود نودونه ممیز هشت تا نودونه ممیز نه درصد و ⁨io2⁩ نودونه ممیز نه‌صدونودونه—فقط مثال‌اند و به‌معنی «هرگز داده از دست نمی‌رود» نیستند.

</div>
-->

---
layout: default
class: sc
section: Attach
---

<div class="sc-kicker">One Writer · Filesystem Assumption</div>

# Why One Volume Usually Attaches to One Server

<div class="sc-lead" style="font-size: 0.86rem">A normal filesystem assumes one writer</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="180" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="130" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server A</text>
<text x="130" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">block 500 free</text>
<rect x="40" y="115" width="180" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="130" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Server B</text>
<text x="130" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:11px">block 500 free</text>
</g>
<path d="M220 65 H320" stroke="#fb7185" stroke-width="2"/>
<path d="M220 150 H320" stroke="#fb7185" stroke-width="2"/>
<g class="sc-in" style="--d:.18s">
<rect x="320" y="55" width="240" height="105" rx="14" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2"/>
<text x="440" y="100" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Shared Volume</text>
<text x="440" y="128" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">both allocate block 500</text>
</g>
<path d="M560 110 H640" stroke="#fb7185" stroke-width="2"/>
<g class="sc-in" style="--d:.3s">
<rect x="640" y="60" width="240" height="95" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2"/>
<text x="760" y="105" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Filesystem corruption</text>
</g>
</svg>

<div v-click class="sc-card mt-1" style="padding: 0.4rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Multi-attach needs a cluster-aware filesystem (e.g. GFS2 / OCFS2) or coordinated application — e.g. io2 multi-attach</div>
</div>
<!--
<div dir="rtl" lang="fa">

فایل‌سیستم معمولی مثل ⁨ext4⁩ فرض می‌کند فقط یک نویسنده دارد. اگر سرور ⁨A⁩ و سرور ⁨B⁩ هر دو بلوک پانصد را آزاد ببینند و هم‌زمان تخصیص بدهند و بنویسند، فایل‌سیستم خراب می‌شود.

بعضی ⁨volume⁩ها مثل نمونه‌ی ⁨io2⁩ امکان ⁨multi-attach⁩ دارند، اما استفاده‌ی امن نیازمند فایل‌سیستم ⁨cluster-aware⁩ مثل ⁨GFS2⁩ یا ⁨OCFS2⁩ یا هماهنگی در لایه‌ی ⁨application⁩ است—نه اتصال خام دو سرور به یک دیسک با ⁨ext4⁩.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Point-in-Time · Incremental Copies</div>

# Capture a Volume at a Point in Time

<div class="sc-lead" style="font-size: 0.86rem">First snapshot: all used blocks · later: changed blocks only</div>

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="240" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="160" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Day 1 · Full</text>
<text x="160" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">200 GB used blocks</text>
<text x="160" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">all used blocks</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="340" y="30" width="240" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
<text x="460" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Day 2 · Delta</text>
<text x="460" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">5 GB changes</text>
<text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">changed blocks only</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="640" y="30" width="240" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
<text x="760" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Day 3 · Delta</text>
<text x="760" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">3 GB changes</text>
<text x="760" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">changed blocks only</text>
</g>
</svg>

<div class="sc-chips mt-1" style="gap: 0.4rem">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">EBS snapshots stored in S3</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Restore · clone · copy to another zone/region</span>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Snapshot⁩ تصویر نقطه‌ای از ⁨volume⁩ است. اولین ⁨snapshot⁩ همه‌ی بلوک‌های استفاده‌شده را می‌گیرد—مثلاً دویست گیگابایت. روز بعد فقط پنج گیگابایت تغییر، و روز سوم فقط سه گیگابایت؛ ولی همچنان می‌توانید کل ⁨volume⁩ را بازیابی کنید.

در مثال منبع، ⁨snapshot⁩های ⁨EBS⁩ در ⁨S3⁩ ذخیره می‌شوند و برای بکاپ، کلون تست، یا کپی به ⁨zone⁩ یا ⁨region⁩ دیگر به‌کار می‌روند.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Crash Consistency · Warm-Up</div>

# A Snapshot Is Not Automatically Application-Consistent

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div style="font-size: 0.92rem; color:#fecaca; font-weight:800">During snapshot</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Writes may still be in memory</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Disk-level snapshot can resemble sudden power loss</div>
<div class="mt-3" style="font-size: 0.78rem; color:#d5e0ee">Flush writes, or rely on DB crash recovery / WAL</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.92rem; color:#fde68a; font-weight:800">After restore</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Restored blocks may load on first read</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Initial reads can be slower — warm-up</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تصویر سطح دیسک با وضعیت سازگارِ برنامه یکی نیست. اگر نوشتن‌ها هنوز در حافظه باشند، ⁨snapshot⁩ ممکن است شبیه قطع ناگهانی برق باشد. برای بازیابی تمیز باید نوشتن‌ها ⁨flush⁩ شوند، یا دیتابیس از ⁨crash recovery⁩ و ⁨WAL⁩ استفاده کند.

بعد از بازیابی هم بعضی بلوک‌ها ممکن است در خواندن اول بارگذاری شوند و خواندن‌های اولیه کندتر باشند—پدیده‌ی ⁨warm-up⁩. این را در برنامه‌ی بازیابی در نظر بگیرید.

</div>
-->

---
layout: default
class: sc
section: Scale Up
---

<div class="sc-kicker">Vertical Scaling · One Volume Grows</div>

# Scaling Up a Volume

<div class="sc-lead" style="font-size: 0.86rem">More space or performance — then extend the filesystem</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<defs>
<marker id="up-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="40" y="60" width="160" height="80" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="120" y="95" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Volume</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current size</text>
</g>
<path d="M200 100 H260" stroke="#5eead4" stroke-width="2.5" marker-end="url(#up-a)"/>
<g class="sc-in" style="--d:.16s">
<rect x="260" y="45" width="240" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="380" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Grow / retier</text>
<text x="380" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">size · IOPS · tier</text>
<text x="380" y="136" text-anchor="middle" fill="#93a6bd" style="font-size:11px">some platforms: while attached</text>
</g>
<path d="M500 100 H560" stroke="#5eead4" stroke-width="2.5" marker-end="url(#up-a)"/>
<g class="sc-in" style="--d:.28s">
<rect x="560" y="45" width="320" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="720" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Extend the filesystem</text>
<text x="720" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">so it sees the new space</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مقیاس‌دهی عمودی یعنی وقتی به فضای بیشتر نیاز دارید سایز ⁨volume⁩ را زیاد کنید، یا برای عملکرد بیشتر رده را عوض کنید یا ⁨IOPS⁩ بیشتری ⁨provision⁩ کنید. بعضی پلتفرم‌ها این کار را در حالی که ⁨volume⁩ وصل و در حال استفاده است هم اجازه می‌دهند—قابلیتی وابسته به پلتفرم، نه تضمین همه‌ی سرویس‌ها.

نکته‌ی عملی: بعد از بزرگ‌کردن دیسک، فایل‌سیستم را هم گسترش دهید تا فضای اضافه را بشناسد؛ وگرنه سیستم‌عامل هنوز ظرفیت قبلی را می‌بیند.

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">Past One Volume · Scale Out &amp; RAID 0</div>

# Scaling Out and the RAID 0 Trade-Off

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div style="font-size: 0.92rem; color:#a7f3d0; font-weight:800">Scale out</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">More servers, each with its own volume</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Database options: read replicas or sharding</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div style="font-size: 0.92rem; color:#fecaca; font-weight:800">RAID 0 striping</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Combines volumes’ IOPS and throughput</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Failure of any member volume loses the whole array</div>
<div class="mt-2" style="font-size: 0.76rem; color:#fde68a; font-weight:700">Use only when data is protected elsewhere</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک ⁨volume⁩ ظرفیت بی‌نهایت ندارد. وقتی از سقف یک دیسک گذشتید، ⁨scale out⁩ مطرح می‌شود: سرورهای بیشتر، هر کدام با ⁨volume⁩ خودش؛ در دیتابیس با ⁨read replica⁩ یا ⁨sharding⁩.

⁨RAID 0⁩ با ⁨striping⁩ ⁨IOPS⁩ و ⁨throughput⁩ چند ⁨volume⁩ را ترکیب می‌کند، اما خرابی هر عضو کل آرایه را از بین می‌برد. فقط وقتی استفاده کنید که داده جای دیگری محافظت شده باشد—وگرنه یک نقطه‌ی شکست بزرگ ساخته‌اید.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">System Design · Storage Under the App</div>

# One Fast Disk per Server; Resilience Above It

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:800">PostgreSQL / MySQL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Data files + WAL</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:800">Kafka</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Log segments</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:800">Elasticsearch</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Indexes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:800">VM</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Boot volume</div>
</div>
</div>

<svg viewBox="0 0 920 90" class="sc-svg mt-2">
<rect x="40" y="15" width="840" height="60" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Replication, sharding, and failover live at the application or managed-service layer</text>
</svg>
<!--
<div dir="rtl" lang="fa">

نقش ⁨block storage⁩ زیرساختی و معمولاً محدود به هر سرور است: فایل‌های داده و ⁨WAL⁩ برای ⁨PostgreSQL⁩ و ⁨MySQL⁩، ⁨log segment⁩های ⁨Kafka⁩، ایندکس‌های ⁨Elasticsearch⁩، و دیسک بوت ماشین مجازی.

⁨Replication⁩، ⁨sharding⁩ و ⁨failover⁩ بین ⁨zone⁩ها را خود ⁨volume⁩ به‌تنهایی انجام نمی‌دهد؛ این مسئولیت در لایه‌ی دیتابیس، برنامه یا سرویس مدیریت‌شده است. یک دیسک سریع برای هر سرور—تاب‌آوری بالاتر بالای آن.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Decision Matrix · Closing Question</div>

# When to Use Block Storage

<div class="sc-card mt-1" style="padding: 0.35rem 0.6rem">
<table class="sc-table" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 58%">Need</th>
<th>Choose</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Fast random reads/writes for one server</td>
<td><span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.08rem 0.45rem">Block storage</span></td>
</tr>
<tr v-click>
<td>Lowest latency; data replicated elsewhere</td>
<td><span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.08rem 0.45rem">Local NVMe</span></td>
</tr>
<tr v-click>
<td>Survive server failure; snapshots/resizing</td>
<td><span class="sc-chip" style="font-size: 0.68rem; padding: 0.08rem 0.45rem; border-color: rgba(251,146,60,0.5); color:#fdba74">Network-attached block</span></td>
</tr>
<tr v-click>
<td>Many servers sharing files and folders</td>
<td><span class="sc-chip" style="font-size: 0.68rem; padding: 0.08rem 0.45rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">File storage</span></td>
</tr>
<tr v-click>
<td>Large volumes of media, backups, or logs at low cost</td>
<td><span class="sc-chip" style="font-size: 0.68rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Object storage</span></td>
</tr>
</tbody>
</table>
</div>

<svg viewBox="0 0 920 48" class="sc-svg mt-2">
<rect x="20" y="8" width="150" height="32" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="95" y="29" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Application</text>
<path d="M170 24 H210" stroke="#94a3b8" stroke-width="2"/>
<rect x="210" y="8" width="150" height="32" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="285" y="29" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Filesystem</text>
<path d="M360 24 H400" stroke="#94a3b8" stroke-width="2"/>
<rect x="400" y="8" width="150" height="32" rx="8" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="475" y="29" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Block volume</text>
<path d="M550 24 H590" stroke="#94a3b8" stroke-width="2"/>
<rect x="590" y="8" width="310" height="32" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="745" y="29" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Replicated storage infrastructure</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Which storage layer owns each responsibility in your design?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨block storage⁩ برای خواندن و نوشتن سریع و تصادفی روی یک سرور مناسب است. ⁨Local NVMe⁩ کم‌تأخیرترین است وقتی داده جای دیگری ⁨replicate⁩ شده. ⁨Network-attached⁩ برای زنده‌ماندن بعد از خرابی سرور، ⁨snapshot⁩ و تغییر سایز انعطاف بیشتری دارد. برای اشتراک فایل و پوشه بین سرورها ⁨file storage⁩، و برای حجم عظیم رسانه، بکاپ یا لاگ با هزینه‌ی کم، ⁨object storage⁩ مناسب‌تر است.

سؤال پایانی: در طراحی شما، مسئولیت هر لایه—برنامه، فایل‌سیستم، ⁨block volume⁩ و زیرساخت تکثیرشده—با کیست؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
