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

<g class="sc-in" style="--d:.06s">
<rect x="140" y="18" width="180" height="52" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="230" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Database</text>
<text x="230" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">server</text>
</g>
<ScArrow :x1="230" :y1="70" :x2="230" :y2="98" color="#5eead4" :width="2" flow />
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

سلام، خوش اومدید. امروز می‌ریم سراغ ⁨Block Storage⁩. یعنی یه فضای ذخیره‌سازی سریع، که با آدرس بهش دسترسی دارید، برای سیستم‌هایی که داده براشون حیاتیه.

دیتابیس، ماشین مجازی، پیام‌بر، موتور جست‌وجو، اینا همه به فضای ذخیره‌سازی نیاز دارن. تو این حدود دوازده تا پانزده دقیقه می‌بینیم ⁨block storage⁩ چطور دسترسی سریع به داده می‌ده، فرقش با ⁨object storage⁩ چیه، و کی ⁨local⁩ رو انتخاب می‌کنیم و کی ⁨network-attached⁩ رو.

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

فرض کنید یه دیتابیس فروشگاهی دارید. هر ثانیه هزاران تغییر کوچیک تو بخش‌های مختلف فایل‌های بزرگ اتفاق می‌افته. مثلاً آپدیت یه صفحه‌ی هشت کیلوبایتی، داخل یه فایل جدول پنجاه گیگابایتی.

اگه هر تغییر کوچیک یعنی بازنویسی کل یه ⁨object⁩ بزرگ، سیستم از پا می‌افته. الگوی دسترسی تصادفی و تغییر درجا با نیاز دیتابیس جورتره. برای همین ⁨block storage⁩ فقط بلوک‌های تغییرکرده رو آدرس می‌ده و به‌روز می‌کنه. کل شیء رو از نو نمی‌نویسه. این مقایسه برای همون ⁨workload⁩ـه. یعنی ⁨object storage⁩ برای رسانه، بکاپ، یا لاگ بد نیست.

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
<ScArrow :x1="250" :y1="88" :x2="250" :y2="118" color="#5eead4" :width="2" flow />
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

تعریف پایه اینه. یه ⁨volume⁩ آرایه‌ای آدرس‌پذیره از بلوک‌های هم‌اندازه. هر بلوک یه آدرس عددی داره. خود دستگاه بلوکی از اسم فایل یا پوشه خبر نداره.

اندازه‌ی رایج بلوک حدود چهار کیلوبایته. برای اینکه مقیاس دستتون بیاد، یه ترابایت تقریباً دویست و شصت و هشت میلیون بلوک چهار کیلوبایتیه. این عدد تقریبی منبعه، فقط برای حس مقیاس.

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

<g class="sc-in" style="--d:.06s">
<rect x="30" y="50" width="200" height="120" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2"/>
<text x="130" y="95" text-anchor="middle" fill="#fdba74" style="font-size:15px" font-weight="800">Raw Volume</text>
<text x="130" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">blocks only</text>
</g>
<ScArrow :x1="230" :y1="110" :x2="290" :y2="110" color="#5eead4" flow />
<g class="sc-in" style="--d:.16s">
<rect x="290" y="50" width="240" height="120" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="2"/>
<text x="410" y="88" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Format</text>
<text x="410" y="114" text-anchor="middle" fill="#c4b5fd" style="font-size:13px" class="sc-mono">ext4 / XFS / NTFS</text>
<text x="410" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">filesystem on disk</text>
</g>
<ScArrow :x1="530" :y1="110" :x2="590" :y2="110" color="#5eead4" flow />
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

وقتی یه ⁨volume⁩ به سرور وصل می‌شه، سیستم‌عامل اون رو مثل دیسک خام می‌بینه. فقط بلوک. فایل‌سیستم‌هایی مثل ⁨ext4⁩ و ⁨XFS⁩ تو لینوکس، یا ⁨NTFS⁩ تو ویندوز، ساختار فایل و پوشه رو روی همون بلوک‌ها می‌سازن.

کار فایل‌سیستم اینه که مسیر فایل و ⁨offset⁩ داخل فایل رو به آدرس بلوک‌ها نگاشت کنه. بدون اون، برنامه فقط با عدد خام بلوک سروکار داره.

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

<g class="sc-in" style="--d:.05s">
<rect x="20" y="30" width="200" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1. PostgreSQL</text>
<text x="120" y="86" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">writes 8 KB page</text>
<text x="120" y="106" text-anchor="middle" fill="#93a6bd" style="font-size:11px">at file offset X</text>
</g>
<ScArrow :x1="220" :y1="75" :x2="270" :y2="75" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="270" y="30" width="220" height="90" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" stroke-width="2"/>
<text x="380" y="62" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">2. Filesystem</text>
<text x="380" y="86" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">maps offset → blocks</text>
<text x="380" y="106" text-anchor="middle" fill="#fde68a" style="font-size:11px" class="sc-mono">1,000,000 · 1,000,001</text>
</g>
<ScArrow :x1="490" :y1="75" :x2="540" :y2="75" color="#5eead4" :width="2" flow />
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

بذارید مسیر یه نوشتن رو قدم‌به‌قدم بریم. ⁨PostgreSQL⁩ یه صفحه‌ی هشت کیلوبایتی رو تو ⁨offset⁩ مشخصی از فایل می‌نویسه. فایل‌سیستم اون ⁨offset⁩ رو به دو بلوک چهار کیلوبایتی نگاشت می‌کنه. تو مثال منبع، آدرس‌ها یک میلیون، و یک میلیون و یکه.

دستگاه بلوکی فقط همون دو بلوک رو بازنویسی می‌کنه. بقیه‌ی بلوک‌های نامرتبط دست نمی‌خورن. برای همین تغییرهای کوچیک و تصادفی سریع‌ان.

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

بذارید کارها رو از هم جدا کنیم. دیتابیس و فایل‌سیستم منطق فایل، صفحه، و بافر رو می‌فهمن. دستگاه بلوکی فقط خواندن و نوشتن روی بلوک‌های شماره‌دار رو بلده. لازم نیست فایل رو بشناسه.

بعضی دیتابیس‌ها برای اینکه الگوی دسترسی رو بهتر کنترل کنن، خودشون بافر رو مدیریت می‌کنن، یا بخشی از کش سیستم‌عامل رو دور می‌زنن. مثلاً با ⁨O_DIRECT⁩. ولی در هر صورت، لایه‌ی پایین همون ⁨I/O⁩ روی بلوک‌های آدرس‌داره.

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

ذخیره‌سازی محلی یعنی دیسک فیزیکی داخل خود سرور. مثل ⁨NVMe SSD⁩. رفت و برگشت شبکه نداره. برای همین تأخیر معمولاً خیلی کمتر از یه میلی‌ثانیه‌ست، و ⁨IOPS⁩ و توان انتقال بالایی می‌ده.

یه محدودیت مهم هست. داده به همون ماشین گره خورده. اگه سرور از کار بیفته یا برداشته بشه، داده ممکنه در دسترس نباشه، یا از دست بره. این هشدار رو برای اسلاید بعد تو ذهن نگه دارید.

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

دیسک محلی برای داده‌ای خوبه که بشه از نو ساختش. ⁨Cache⁩ها، فایل‌های موقت، ⁨sort spill⁩، و ⁨build artifact⁩ها. تو سیستم‌هایی که ⁨replication⁩ دارن، مثل ⁨Cassandra⁩، ⁨Kafka⁩، و ⁨Elasticsearch⁩، از دست رفتن یه نود ممکنه با داده‌ی نودهای دیگه جبران بشه.

برای ⁨AWS instance store⁩ مثال منبع دقیقِ. داده با توقف یا خاتمه‌ی ⁨instance⁩، یا خرابی سخت‌افزار، از دست می‌ره. ولی یه ⁨reboot⁩ عادی رو تحمل می‌کنه. پس برای داده‌ای که باید مستقل از ماشین زنده بمونه، کافی نیست.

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

<g class="sc-in" style="--d:.06s">
<rect x="40" y="50" width="160" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">OS sees a disk</text>
</g>
<ScArrow :x1="200" :y1="100" :x2="280" :y2="100" color="#5eead4" flow />
<g class="sc-in" style="--d:.14s">
<rect x="280" y="70" width="140" height="60" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="350" y="106" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Network</text>
</g>
<ScArrow :x1="420" :y1="100" :x2="500" :y2="100" color="#5eead4" flow />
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

تو ⁨network-attached block storage⁩، خود ⁨volume⁩ روی یه سیستم ذخیره‌سازی جدا از سرور زندگی می‌کنه. سرور از طریق شبکه روش می‌خونه و می‌نویسه. از دید سیستم‌عامل هنوز شبیه دیسکه. فرمت می‌کنید، ⁨mount⁩ می‌کنید، و مثل دیسک محلی ازش استفاده می‌کنید.

تو دیتاسنتر اغلب از ⁨SAN⁩ با ⁨iSCSI⁩ یا ⁨Fibre Channel⁩ حرف می‌زنیم. تو ابر، نمونه‌ی منبع ⁨Amazon EBS⁩ـه. اینا مثال‌ان. تعریف همه‌ی ارائه‌دهنده‌ها نیستن.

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

هیچ‌کدوم همیشه بهتر نیست. ⁨Local⁩ کم‌تأخیرترینه، ولی اگه ماشین از کار بیفته داده رو نگه نمی‌داره. ⁨network-attached⁩ یه پرش شبکه اضافه می‌کنه، ولی معمولاً می‌تونید ⁨volume⁩ رو به سرور جدید وصل کنید، سایز یا رده رو عوض کنید، و از ⁨snapshot⁩ استفاده کنید.

انتخاب رو بر اساس ⁨latency⁩ مورد نیاز، تحمل خرابی ماشین، نیاز به ⁨resize⁩ و ⁨snapshot⁩، و نوع ⁨workload⁩ بکنید. دنبال مد روز نرید.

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

دو تا محدودیت متفاوت داریم. ⁨IOPS⁩ تعداد عملیات خواندن و نوشتن در ثانیه‌ست. ⁨throughput⁩ حجم داده‌ایه که در ثانیه جابه‌جا می‌شه. رابطه‌ی ساده اینه. ⁨Throughput⁩ مساوی ⁨IOPS⁩ ضربدر اندازه‌ی هر عملیات.

خواندن‌های کوچیک و تصادفی، مثل صفحات دیتابیس، ممکنه اول به سقف ⁨IOPS⁩ برسن. کارهای بزرگ ترتیبی، مثل بکاپ، ممکنه زودتر به سقف ⁨throughput⁩ بخورن. پس یه عدد به‌تنهایی کافی نیست.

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

⁨Latency⁩ زمان یه عملیاته، و از ⁨IOPS⁩ و ⁨throughput⁩ جداست. اگه یه ⁨transaction⁩ چند تا خواندن رو پشت سر هم انجام بده، تأخیر هر کدوم جمع می‌شه. مثل پنج تا خواندن سریالی که زمان انتظارشون روی هم می‌شینه.

وقتی ⁨volume⁩ به سقف ظرفیت نزدیک می‌شه، صف درست می‌شه و ⁨latency⁩ بالا می‌ره. پس فقط نگاه کردن به ⁨IOPS⁩ کافی نیست. ⁨latency⁩ و طول صف رو هم زیر نظر داشته باش.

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

تو ابر، رده‌ی ⁨volume⁩ قیمت داره. طبق نمونه‌ی منبع، خط پایه‌ی ⁨EBS gp3⁩ سه هزار ⁨IOPS⁩ و صد و بیست و پنج مگابایت بر ثانیه‌ست، و می‌تونید عملکرد بیشتری ⁨provision⁩ کنید. ⁨io2⁩ برای ⁨workload⁩های سنگین‌تر دیتابیس طراحی شده. ⁨IOPS⁩ بالاتر و ⁨latency⁩ پایدارتر، با هزینه‌ی بیشتر.

اینا عددهای مثال منبع‌ان، نه خاصیت همه‌ی ابرها. حجم رو با الگوی ⁨workload⁩ و محدودیت‌های واقعی هماهنگ کنید. نه با یه عدد تکی روی کاتالوگ.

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

<g class="sc-in" style="--d:.06s">
<rect x="40" y="70" width="160" height="80" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="120" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">VM</text>
<text x="120" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">block write</text>
</g>
<ScArrow :x1="200" :y1="110" :x2="280" :y2="110" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.16s">
<rect x="280" y="40" width="160" height="60" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="360" y="75" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Storage A</text>
<rect x="280" y="115" width="160" height="60" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="360" y="150" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Storage B</text>
</g>
<ScArrow :x1="440" :y1="70" :x2="520" :y2="70" color="#5eead4" :width="2" flow />
<ScArrow :x1="440" :y1="145" :x2="520" :y2="145" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.28s">
<rect x="520" y="55" width="360" height="110" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
<text x="700" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Replicas stored</text>
<text x="700" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Write ACK after replica storage</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پشت صحنه‌ی یه ⁨volume⁩ ابری معمولاً یه دیسک فیزیکی اختصاصی نیست. ارائه‌دهنده ⁨volume⁩ مجازی رو بین چند ⁨storage server⁩ تکه‌تکه می‌کنه، قطعه‌ها رو ⁨replicate⁩ می‌کنه، و تأیید نوشتن رو بعد از ذخیره شدن روی ⁨replica⁩ها می‌فرسته.

از دید شما هنوز یه دیسکه. از دید زیرساخت، چند تا سرور ذخیره‌سازی با هم هماهنگ کار می‌کنن. اسلاید بعد می‌بینیم این ⁨replication⁩ معمولاً داخل یه ⁨zone⁩ می‌مونه.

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

⁨Replication⁩ معمولاً داخل یه ⁨Availability Zone⁩ـه. ⁨volume⁩ به همون ⁨zone⁩ گره خورده. قطعی یه ⁨zone⁩ می‌تونه ⁨volume⁩ رو از دسترس خارج کنه. این ⁨high availability⁩ بین ⁨zone⁩ها نیست.

برای تاب‌آوری واقعی هنوز به ⁨snapshot⁩ و ⁨replica⁩های دیتابیس تو ⁨zone⁩های دیگه نیاز دارید. عددهای ⁨durability⁩ سالانه‌ی منبع، برای نمونه‌ی ⁨AWS⁩، اینا هستن. ⁨gp3⁩ حدود نود و نه ممیز هشت تا نود و نه ممیز نه درصد. ⁨io2⁩ نود و نه ممیز نهصد و نود و نه. فقط مثال‌ان. معنیش این نیست که داده هیچ‌وقت از دست نمی‌ره.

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
<ScArrow :x1="220" :y1="65" :x2="320" :y2="65" color="#fb7185" :width="2" />
<ScArrow :x1="220" :y1="150" :x2="320" :y2="150" color="#fb7185" :width="2" />
<g class="sc-in" style="--d:.18s">
<rect x="320" y="55" width="240" height="105" rx="14" fill="rgba(251,146,60,0.14)" stroke="#fb923c" stroke-width="2"/>
<text x="440" y="100" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Shared Volume</text>
<text x="440" y="128" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">both allocate block 500</text>
</g>
<ScArrow :x1="560" :y1="110" :x2="640" :y2="110" color="#fb7185" :width="2" />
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

فایل‌سیستم معمولی مثل ⁨ext4⁩ فرض می‌کنه فقط یه نویسنده داره. اگه سرور ⁨A⁩ و سرور ⁨B⁩ هر دو بلوک پانصد رو آزاد ببینن، و هم‌زمان بهش فضا بدن و بنویسن، فایل‌سیستم خراب می‌شه.

بعضی ⁨volume⁩ها، مثل نمونه‌ی ⁨io2⁩، امکان ⁨multi-attach⁩ دارن. ولی استفاده‌ی امن نیاز به فایل‌سیستم ⁨cluster-aware⁩ داره، مثل ⁨GFS2⁩ یا ⁨OCFS2⁩، یا هماهنگی تو لایه‌ی ⁨application⁩. نه اینکه دو تا سرور رو خام وصل کنید به یه دیسک با ⁨ext4⁩.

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

⁨Snapshot⁩ تصویر نقطه‌ای از ⁨volume⁩ـه. اولین ⁨snapshot⁩ همه‌ی بلوک‌های استفاده‌شده رو می‌گیره. مثلاً دویست گیگابایت. روز بعد فقط پنج گیگابایت تغییر. روز سوم فقط سه گیگابایت. ولی هنوز می‌تونید کل ⁨volume⁩ رو بازیابی کنید.

تو مثال منبع، ⁨snapshot⁩های ⁨EBS⁩ تو ⁨S3⁩ ذخیره می‌شن. برای بکاپ، کلون تست، یا کپی به ⁨zone⁩ یا ⁨region⁩ دیگه به کار میان.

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

تصویر سطح دیسک با وضعیت سازگار برنامه یکی نیست. اگه نوشتن‌ها هنوز تو حافظه باشن، ⁨snapshot⁩ ممکنه شبیه قطع ناگهانی برق باشه. برای بازیابی تمیز باید نوشتن‌ها ⁨flush⁩ بشن، یا دیتابیس از ⁨crash recovery⁩ و ⁨WAL⁩ استفاده کنه.

بعد از بازیابی هم بعضی بلوک‌ها ممکنه تو خواندن اول بارگذاری بشن، و خواندن‌های اولیه کندتر باشن. بهش می‌گن ⁨warm-up⁩. این رو تو برنامه‌ی بازیابی در نظر بگیرید.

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

<g class="sc-in" style="--d:.06s">
<rect x="40" y="60" width="160" height="80" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="120" y="95" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Volume</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current size</text>
</g>
<ScArrow :x1="200" :y1="100" :x2="260" :y2="100" color="#5eead4" flow />
<g class="sc-in" style="--d:.16s">
<rect x="260" y="45" width="240" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="380" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Grow / retier</text>
<text x="380" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">size · IOPS · tier</text>
<text x="380" y="136" text-anchor="middle" fill="#93a6bd" style="font-size:11px">some platforms: while attached</text>
</g>
<ScArrow :x1="500" :y1="100" :x2="560" :y2="100" color="#5eead4" flow />
<g class="sc-in" style="--d:.28s">
<rect x="560" y="45" width="320" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="720" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Extend the filesystem</text>
<text x="720" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">so it sees the new space</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مقیاس عمودی یعنی وقتی به فضای بیشتر نیاز دارید، سایز ⁨volume⁩ رو زیاد کنید. یا برای عملکرد بیشتر، رده رو عوض کنید، یا ⁨IOPS⁩ بیشتری ⁨provision⁩ کنید. بعضی پلتفرم‌ها این کار رو وقتی ⁨volume⁩ وصلِ و دارید ازش استفاده می‌کنید هم اجازه می‌دن. این قابلیت به پلتفرم بستگی داره. تضمین همه‌ی سرویس‌ها نیست.

یه نکته‌ی عملی. بعد از بزرگ کردن دیسک، فایل‌سیستم رو هم گسترش بدید تا فضای اضافه رو بشناسه. وگرنه سیستم‌عامل هنوز ظرفیت قبلی رو می‌بینه.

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

یه ⁨volume⁩ ظرفیت بی‌نهایت نداره. وقتی از سقف یه دیسک رد شید، ⁨scale out⁩ مطرح می‌شه. سرورهای بیشتر، هر کدوم با ⁨volume⁩ خودش. تو دیتابیس با ⁨read replica⁩ یا ⁨sharding⁩.

⁨RAID 0⁩ با ⁨striping⁩، ⁨IOPS⁩ و ⁨throughput⁩ چند ⁨volume⁩ رو با هم ترکیب می‌کنه. ولی خرابی هر عضو، کل آرایه رو از بین می‌بره. فقط وقتی ازش استفاده کنید که داده جای دیگه محافظت شده باشه. وگرنه یه نقطه‌ی شکست بزرگ ساختید.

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

نقش ⁨block storage⁩ زیرساختیه، و معمولاً محدود به هر سروره. فایل‌های داده و ⁨WAL⁩ برای ⁨PostgreSQL⁩ و ⁨MySQL⁩. ⁨log segment⁩های ⁨Kafka⁩. ایندکس‌های ⁨Elasticsearch⁩. و دیسک بوت ماشین مجازی.

⁨Replication⁩، ⁨sharding⁩، و ⁨failover⁩ بین ⁨zone⁩ها رو خود ⁨volume⁩ به‌تنهایی انجام نمی‌ده. این کار لایه‌ی دیتابیس، برنامه، یا سرویس مدیریت‌شده‌ست. یه دیسک سریع برای هر سرور. تاب‌آوری بالاتر، بالای اونه.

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
<ScArrow :x1="170" :y1="24" :x2="210" :y2="24" color="#94a3b8" :width="2" />
<rect x="210" y="8" width="150" height="32" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="285" y="29" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">Filesystem</text>
<ScArrow :x1="360" :y1="24" :x2="400" :y2="24" color="#94a3b8" :width="2" />
<rect x="400" y="8" width="150" height="32" rx="8" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="475" y="29" text-anchor="middle" fill="#fdba74" style="font-size:11px" font-weight="700">Block volume</text>
<ScArrow :x1="550" :y1="24" :x2="590" :y2="24" color="#94a3b8" :width="2" />
<rect x="590" y="8" width="310" height="32" rx="8" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="745" y="29" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Replicated storage infrastructure</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Which storage layer owns each responsibility in your design?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨block storage⁩ برای خواندن و نوشتن سریع و تصادفی روی یه سرور خوبه. ⁨Local NVMe⁩ کم‌تأخیرترینه، وقتی داده جای دیگه ⁨replicate⁩ شده. ⁨Network-attached⁩ برای زنده موندن بعد از خرابی سرور، ⁨snapshot⁩، و تغییر سایز، انعطاف بیشتری داره. برای اشتراک فایل و پوشه بین سرورها ⁨file storage⁩ بهتره. و برای حجم عظیم رسانه، بکاپ، یا لاگ با هزینه‌ی کم، ⁨object storage⁩ مناسب‌تره.

سؤال آخر. تو طراحی شما، مسئولیت هر لایه با کیه؟ برنامه، فایل‌سیستم، ⁨block volume⁩، و زیرساخت تکثیرشده. تا جلسه‌ی بعد.

</div>
-->
