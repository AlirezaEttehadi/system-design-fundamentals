---
theme: default
title: Object Storage
info: |
  Object Storage — System Design Fundamentals, Session 75.
  A Persian-narrated educational video covering object anatomy (data, key,
  metadata), flat namespaces, HTTP APIs, immutability, 3-tier architecture,
  replication vs erasure coding, eleven-nines durability vs availability,
  prefix partitioning, strong consistency caveats, multipart upload,
  presigned URLs, event-driven processing, storage classes and lifecycle,
  versioning and Object Lock, media/CDN integration, data lakes, limitations,
  and the block/file/object decision matrix.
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
  ogTitle: Object Storage
  ogDescription: Scalable, Immutable Storage for Unstructured Data
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 75</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Object<br><span style="color:#99f6e4">Storage</span></h1>
<div class="mt-3 text-base muted leading-snug">Scalable, Immutable Storage for Unstructured Data</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Cloud Architecture</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">S3</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Distributed Storage</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">System Design</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<defs>
<marker id="cov-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="90" y="20" width="280" height="70" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="230" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Bucket</text>
<text x="230" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">flat namespace of objects</text>
</g>
<path d="M150 90 V118" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M230 90 V118" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<path d="M310 90 V118" stroke="#5eead4" stroke-width="2" marker-end="url(#cov-a)"/>
<g class="sc-in" style="--d:.18s">
<rect x="40" y="120" width="110" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="95" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Image</text>
<text x="95" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">.jpg</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="175" y="120" width="110" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="230" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Video</text>
<text x="230" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">.mp4</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="310" y="120" width="110" height="70" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c"/>
<text x="365" y="150" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Backup</text>
<text x="365" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">.wal</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="70" y="215" width="320" height="44" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="230" y="242" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">key + metadata · independent objects</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید. موضوع امروز ⁨Object Storage⁩ است: ذخیره‌سازی مقیاس‌پذیر و تغییرناپذیر برای داده‌های بدون ساختار.

آبجکت استوریج بار فایل‌های حجیم—عکس، ویدیو، بکاپ، لاگ—را از دوش دیتابیس‌ها و دیسک محلی سرورهای اپلیکیشن برمی‌دارد. همین مدل، زیربنای سرویس‌هایی مثل آمازون ⁨S3⁩، ⁨Google Cloud Storage⁩، ⁨Azure Blob⁩ و ⁨MinIO⁩ است. در حدود دوازده تا پانزده دقیقه، آناتومی آبجکت، فضای نام تخت، پایداری با ⁨Erasure Coding⁩، آپلود چندبخشی، ⁨Presigned URL⁩ و الگوی طراحی سیستم را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Storage Dilemma · Unstructured Files</div>

# Storing Millions of User Photos

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Option 1 · Inside the Database</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Bloats database size and severely slows down backups</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Wastes database buffer memory on binary blobs</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(251,146,60,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(251,146,60,0.5); color:#fdba74">Option 2 · App Server Local Disk</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Disk capacity ceiling; single point of failure</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Multi-server nightmare: which server holds which photo?</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="840" height="65" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
<text x="460" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">The Requirement</text>
<text x="460" y="64" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Store billions of unstructured files · scale infinitely · survive hardware failure</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

فرض کنید باید میلیون‌ها عکس کاربر را ذخیره کنید. دو گزینه‌ی اشتباه رایج است.

اول: گذاشتن باینری داخل دیتابیس. سایز دیتابیس باد می‌کند، بکاپ‌ها کند می‌شوند، و حافظه‌ی بافر دیتابیس برای ⁨blob⁩های حجیم هدر می‌رود. دوم: دیسک محلی سرور اپلیکیشن. ظرفیت محدود است، یک نقطه‌ی شکست دارید، و وقتی چند سرور دارید باید بدانید کدام عکس روی کدام ماشین است—کابوس عملیاتی.

نیاز واقعی این است: میلیاردها فایل بدون ساختار، مقیاس تقریباً بی‌نهایت، و زنده‌ماندن بعد از خرابی سخت‌افزار. همین‌جاست که آبجکت استوریج وارد می‌شود.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">Core Model · What Is an Object?</div>

# Three Core Components of an Object

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">1 · Data</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top:0.4rem">Raw binary payload</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">JPEG · MP4 · PDF · WAL backup</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">2 · Key</div>
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">Unique string ID</div>
<div class="sc-card-sub mt-2 sc-mono" style="font-size: 0.74rem; line-height: 1.4">users/42/profile.jpg</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">3 · Metadata</div>
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:800; margin-top:0.4rem">Contextual attributes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.35"><b style="color:#eaf0f8">System:</b> size, Content-Type, Last-Modified, version, checksum</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35"><b style="color:#eaf0f8">Custom:</b> <span class="sc-mono">uploaded-by: user-42</span>, Cache-Control</div>
</div>
</div>

<div v-click class="sc-card gold mt-3" style="padding: 0.55rem 0.9rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Metadata travels with the object — it is not a queryable relational database</div>
</div>
<!--
<div dir="rtl" lang="fa">

هر آبجکت سه جزء دارد. اول ⁨Data⁩: همان بایت‌های خام—عکس، ویدیو، پی‌دی‌اف یا بکاپ. دوم ⁨Key⁩: شناسه‌ی یکتای رشته‌ای مثل ⁨users/42/profile.jpg⁩. سوم ⁨Metadata⁩: ویژگی‌های زمینه‌ای.

متادیتای سیستمی شامل اندازه، ⁨Content-Type⁩، ⁨Last-Modified⁩، نسخه و چکسام است. متادیتای سفارشی جفت‌های کلید-مقدار مثل ⁨uploaded-by: user-42⁩ و هدرهایی مثل ⁨Cache-Control⁩ را پوشش می‌دهد. نکته‌ی مهم: متادیتا همراه آبجکت سفر می‌کند، اما جایگزین دیتابیس رابطه‌ای برای کوئری‌های پیچیده نیست.

</div>
-->

---
layout: default
class: sc
section: Namespace
---

<div class="sc-kicker">Containers · Flat Keys</div>

# Folders Are an Illusion

<div class="sc-lead" style="font-size: 0.86rem">Objects live in <b>Buckets</b> (e.g. <span class="sc-mono">user-photos</span>) · hierarchy is display-only</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">The Flat Namespace</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Slashes (<span class="sc-mono">/</span>) are just characters in a flat string</div>
<div class="mt-2 sc-mono" style="font-size: 0.82rem; color:#99f6e4">users/42/profile.jpg</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">No nested directory inodes or tree traversals</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Listing supports prefixes: keys starting with <span class="sc-mono">users/42/</span></div>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Why it matters</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:800; margin-top:0.4rem">Scale without hierarchy locks</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Eliminates hierarchical locking</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.45">Easily partitioned across thousands of servers</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="12" width="200" height="46" rx="10" fill="rgba(148,163,184,0.12)" stroke="#64748b" stroke-dasharray="5 4"/>
<text x="140" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">UI “folder” tree</text>
<path d="M250 35 H310" stroke="#5eead4" stroke-width="2"/>
<polygon points="310,30 322,35 310,40" fill="#5eead4"/>
<rect x="330" y="12" width="550" height="46" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="605" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">One flat string key · hierarchy is a display layer</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

آبجکت‌ها داخل ⁨Bucket⁩هایی مثل ⁨user-photos⁩ زندگی می‌کنند. اما «پوشه» واقعی وجود ندارد.

در ⁨Flat Namespace⁩، اسلش فقط یک کاراکتر داخل یک رشته‌ی تخت است: ⁨users/42/profile.jpg⁩. نه ⁨inode⁩ دایرکتوری تو‌در‌تو هست، نه پیمایش درخت. لیست‌کردن با پیشوند کار می‌کند—مثلاً همه‌ی کلیدهایی که با ⁨users/42/⁩ شروع می‌شوند. حذف درخت دایرکتوری، قفل سلسله‌مراتبی را برمی‌دارد و پارتیشن‌کردن کلیدها روی هزاران سرور را ساده می‌کند؛ همین اسکیل تا میلیاردها فایل را ممکن می‌سازد.

</div>
-->

---
layout: default
class: sc
section: API
---

<div class="sc-kicker">Interface · Web-Native Access</div>

# Web-Native Storage Interface

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800"><span class="sc-mono">PUT</span> · Upload</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">bucket, key, payload, metadata</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.88rem; color:#99f6e4; font-weight:800"><span class="sc-mono">GET</span> · Retrieve</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">object bytes or metadata</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800"><span class="sc-mono">DELETE</span> · Remove</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">delete an object by key</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:800"><span class="sc-mono">GET</span> (Bucket) · List</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">objects matching a prefix</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
<defs>
<marker id="api-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.24s">
<rect x="40" y="25" width="160" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="120" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client / SDK</text>
</g>
<path d="M210 55 H290" stroke="#5eead4" stroke-width="2.5" marker-end="url(#api-a)"/>
<text x="250" y="42" text-anchor="middle" fill="#93a6bd" style="font-size:11px">HTTP</text>
<g class="sc-in" style="--d:.32s">
<rect x="300" y="25" width="280" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="440" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Object Store URL</text>
<text x="440" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">access policies · unique URLs</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="620" y="25" width="260" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="750" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">SDKs handle</text>
<text x="750" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">signing · checksums · retries</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

دسترسی به آبجکت استوریج از طریق متدهای استاندارد ⁨HTTP⁩ است، نه مانت کردن دیسک. ⁨PUT⁩ برای آپلود، ⁨GET⁩ برای خواندن بایت یا متادیتا، ⁨DELETE⁩ برای حذف، و ⁨GET⁩ روی باکت برای لیست با پیشوند.

آبجکت‌ها با ⁨URL⁩ یکتا و سیاست‌های دسترسی در دسترس‌اند. ⁨SDK⁩ها معمولاً امضای درخواست، چکسام و ⁨retry⁩ را خودکار انجام می‌دهند تا کلاینت با پروتکل وب صحبت کند، نه با فایل‌سیستم محلی.

</div>
-->

---
layout: default
class: sc
section: Immutability
---

<div class="sc-kicker">Core Philosophy · Write Once</div>

# Write Once, Replace Whole — Never Modify in Place

<div class="sc-lead" style="font-size: 0.86rem">No <span class="sc-mono">seek()</span> or in-place byte patching · updates = full re-upload</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.65rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Replication</div>
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:800; margin-top:0.35rem">Trivial copies</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.4">Sockets and replicas never diverge mid-edit</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Caching</div>
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800; margin-top:0.35rem">Seamless validity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.4">Cached keys stay valid until total replacement</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Verification</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Whole-object checksums</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.4">Validate complete integrity in one shot</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="360" height="65" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="220" y="42" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">✗ Partial in-place edit</text>
<text x="220" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">seek · patch middle bytes · forbidden</text>
</g>
<path d="M420 48 H500" stroke="#5eead4" stroke-width="2.2"/>
<polygon points="500,43 512,48 500,53" fill="#5eead4"/>
<g class="sc-in" style="--d:.36s">
<rect x="520" y="15" width="360" height="65" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="700" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">✓ Atomic full replacement</text>
<text x="700" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">media · backups · logs · models</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اصل ⁨Immutability⁩: نمی‌توانید وسط آبجکت ⁨seek⁩ کنید و چند بایت را عوض کنید. هر به‌روزرسانی یعنی آپلود کامل یک آبجکت جدید.

این محدودیت ظاهری، معماری را ساده‌تر می‌کند: رپلیکاها وسط ویرایش از هم فاصله نمی‌گیرند؛ کش تا جایگزینی کامل معتبر می‌ماند؛ و یک چکسام روی کل شیء یکپارچگی را تأیید می‌کند. بهترین تناسب: رسانه، بکاپ، لاگ و مدل‌ها. تناسب ضعیف: صفحات فعال دیتابیس تراکنشی.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Internals · Control vs Bytes</div>

# Decoupling Control, Metadata, and Storage Fleet

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; padding: 0.08rem 0.4rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">API Layer</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">Auth · IAM policies · routing</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem; padding: 0.08rem 0.4rem">Metadata Layer</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">Keys · size · version · checksum · placement map</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem; padding: 0.08rem 0.4rem">Storage Layer</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">Fleet of disks / nodes holding raw bytes</div>
</div>
</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-2">
<defs>
<marker id="tier-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="20" width="400" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="240" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">PUT path</text>
<text x="240" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">auth → stream to nodes → commit metadata → 200 OK</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="480" y="20" width="400" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="680" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">GET path</text>
<text x="680" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">auth → resolve nodes → stream bytes directly</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="120" y="95" width="680" height="45" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="460" y="123" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Independent scale of API · metadata · storage fleets</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

معماری داخلی معمولاً سه‌لایه است. لایه‌ی ⁨API⁩ احراز هویت، سیاست‌های ⁨IAM⁩ و مسیریابی را انجام می‌دهد. لایه‌ی متادیتا کلید، اندازه، نسخه، چکسام و نقشه‌ی محل فیزیکی را نگه می‌دارد. لایه‌ی ذخیره‌سازی ناوگان دیسک و نودهایی است که بایت‌های خام را نگه می‌دارند.

مسیر آپلود: احراز هویت، استریم داده به نودها، ثبت متادیتای جایگذاری، سپس ⁨200 OK⁩. مسیر دانلود: احراز هویت، حل محل از متادیتا، استریم مستقیم بایت‌ها. جداسازی متادیتا از دیتای خام، اسکیل مستقل هر لایه را ممکن می‌کند.

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">Failure Protection · Two Strategies</div>

# Protecting Billions of Files from Disk Failures

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">3× Replication</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">3 full copies across nodes / zones</div>
<div class="mt-2" style="font-size: 0.9rem; color:#fde68a; font-weight:800">3× storage overhead</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Tolerates loss of any 2 copies</div>
<svg viewBox="0 0 320 48" class="sc-svg mt-2">
<rect x="20" y="8" width="80" height="32" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="60" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Copy A</text>
<rect x="120" y="8" width="80" height="32" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="160" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Copy B</text>
<rect x="220" y="8" width="80" height="32" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a"/>
<text x="260" y="28" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Copy C</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Erasure Coding · 6+3</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">6 data chunks + 3 parity · across 9 machines</div>
<div class="mt-2" style="font-size: 0.9rem; color:#a7f3d0; font-weight:800">Only 1.5× storage overhead</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Any 6 of 9 chunks reconstruct the object</div>
<svg viewBox="0 0 320 48" class="sc-svg mt-2">
<rect x="8" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="22" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D1</text>
<rect x="42" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="56" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D2</text>
<rect x="76" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="90" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D3</text>
<rect x="110" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="124" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D4</text>
<rect x="144" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="158" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D5</text>
<rect x="178" y="10" width="28" height="28" rx="4" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
<text x="192" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">D6</text>
<rect x="216" y="10" width="28" height="28" rx="4" fill="rgba(251,146,60,0.25)" stroke="#fb923c"/>
<text x="230" y="28" text-anchor="middle" fill="#fdba74" style="font-size:10px" font-weight="700">P1</text>
<rect x="250" y="10" width="28" height="28" rx="4" fill="rgba(251,146,60,0.25)" stroke="#fb923c"/>
<text x="264" y="28" text-anchor="middle" fill="#fdba74" style="font-size:10px" font-weight="700">P2</text>
<rect x="284" y="10" width="28" height="28" rx="4" fill="rgba(251,146,60,0.25)" stroke="#fb923c"/>
<text x="298" y="28" text-anchor="middle" fill="#fdba74" style="font-size:10px" font-weight="700">P3</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای حفاظت از میلیاردها فایل دو راه اصلی داریم. ⁨3× Replication⁩ سه کپی کامل نگه می‌دارد—سه برابر فضا، تحمل از دست رفتن هر دو کپی.

⁨Erasure Coding⁩ مثلاً با شش چانک داده و سه چانک پاریتی روی نُه ماشین مستقل کار می‌کند. هر شش تا از نُه چانک می‌توانند آبجکت کامل را بازسازی کنند؛ فقط ۱.۵ برابر سربار ذخیره—یعنی پنجاه درصد فضای اضافه در برابر دویست درصد در رپلیکیشن سه‌گانه. همین تفاوت هزینه‌ی کلاستر را به‌طور چشمگیر کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Nines
---

<div class="sc-kicker">Durability vs Availability · Eleven Nines</div>

# Durability Is Not Availability

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Erasure Coding Trade-offs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">CPU compute for parity encoding</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Rebuilds read across 6 machines</div>
<div class="mt-2" style="font-size: 0.78rem; color:#fde68a; font-weight:700">Common: replicate small/hot · EC large/cold</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Eleven Nines</div>
<div style="font-size: 1.1rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">99.999999999%</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">S3 Standard annual durability target</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="400" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="240" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Durability</text>
<text x="240" y="64" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Data is not permanently lost</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="480" y="15" width="400" height="70" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c"/>
<text x="680" y="42" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Availability</text>
<text x="680" y="64" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Reachable right now · outages can still block access</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Erasure Coding⁩ رایگان نیست: محاسبه‌ی پاریتی ⁨CPU⁩ می‌خواهد و بازسازی ممکن است خواندن از شش ماشین را لازم کند. استراتژی رایج: رپلیکیشن برای داده‌ی کوچک و داغ، ⁨EC⁩ برای داده‌ی بزرگ و سرد.

عدد معروف «یازده تا نُه»—۹۹٫۹۹۹۹۹۹۹۹۹٪—هدف دوام سالانه‌ی ⁨S3 Standard⁩ است. تفاوت حیاتی: ⁨Durability⁩ یعنی داده برای همیشه از بین نرود؛ ⁨Availability⁩ یعنی همین الان بتوانید به آن برسید. قطعی شبکه می‌تواند دسترسی را ببندد، حتی وقتی داده سالم است.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Horizontal Scale · Key Partitions</div>

# Scaling the Key Space Across Partitions

<div class="sc-lead" style="font-size: 0.86rem">Flat keys are hashed or range-partitioned across metadata servers</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">S3 Prefix Throughput</div>
<div class="mt-2" style="font-size: 0.92rem; color:#fde68a; font-weight:800">≥ 3,500 Writes/sec</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">PUT · COPY · POST · DELETE</div>
<div class="mt-2" style="font-size: 0.92rem; color:#99f6e4; font-weight:800">≥ 5,500 Reads/sec</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">GET · HEAD · per prefix</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Operational Reality</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Spread work across multiple prefixes to multiply throughput</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Traffic surges → gradual partitioning</div>
<div class="mt-2" style="font-size: 0.8rem; color:#fecaca; font-weight:700"><span class="sc-mono">503 SlowDown</span> → exponential backoff</div>
</div>
</div>

<svg viewBox="0 0 920 80" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="200" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="140" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">prefix A/</text>
<rect x="270" y="15" width="200" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="370" y="45" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">prefix B/</text>
<rect x="500" y="15" width="200" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="600" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">prefix C/</text>
<rect x="730" y="15" width="150" height="50" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="805" y="45" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">× throughput</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کلیدهای تخت با هش یا بازه‌بندی بین سرورهای متادیتا پخش می‌شوند. در آمازون ⁨S3⁩، به ازای هر پیشوند حداقل حدود ۳۵۰۰ درخواست نوشتن در ثانیه—⁨PUT⁩، ⁨COPY⁩، ⁨POST⁩، ⁨DELETE⁩—و ۵۵۰۰ خواندن—⁨GET⁩ و ⁨HEAD⁩—قابل انتظار است.

با پخش بار روی چند پیشوند، توان عملیاتی ضرب می‌شود. در عمل، جهش ترافیک پارتیشن‌بندی تدریجی را تحریک می‌کند؛ اگر ⁨503 SlowDown⁩ دیدید، با ⁨Exponential Backoff⁩ عقب‌نشینی کنید تا سیستم جا بیفتد.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency Model · Modern Guarantees</div>

# Modern Strong Consistency with Edge Delays

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Strong Read-After-Write</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; color:#93a6bd">S3 since Dec 2020 · within a region</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">GET immediately after PUT returns latest data</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Overwrites and DELETEs take effect instantly</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Bucket LIST reflects new objects immediately</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(251,146,60,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(251,146,60,0.5); color:#fdba74">Still Asynchronous</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Cross-region replication: seconds or minutes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Event notifications: delayed or delivered more than once</div>
<div class="mt-2" style="font-size: 0.8rem; color:#fecaca; font-weight:700">No multi-object transactions</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="12" width="400" height="46" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="240" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Same region · strong &amp; immediate</text>
<rect x="480" y="12" width="400" height="46" rx="10" fill="rgba(251,146,60,0.12)" stroke="#fb923c"/>
<text x="680" y="40" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Cross-region · events · multi-object · lag</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مدل سازگاری متحول شده. از دسامبر ۲۰۲۰، ⁨S3⁩ داخل یک ریجن سازگاری قوی ⁨Read-After-Write⁩ دارد: بلافاصله بعد از ⁨PUT⁩ همان داده را می‌خوانید؛ رونویسی و ⁨DELETE⁩ فوری اثر می‌کنند؛ ⁨LIST⁩ هم آبجکت جدید را فوری نشان می‌دهد.

لبه‌های ناهمزمان هنوز هستند: رپلیکیشن بین‌ریجنی ثانیه‌ها یا دقیقه‌ها طول می‌کشد؛ اعلان رویداد ممکن است دیر برسد یا بیش از یک‌بار تحویل شود؛ و تراکنش اتمیک روی چند آبجکت وجود ندارد. طراحی سیستم باید این مرزها را بشناسد.

</div>
-->

---
layout: default
class: sc
section: Multipart
---

<div class="sc-kicker">Large Objects · Parallel Parts</div>

# Reliable Uploads for Gigabyte &amp; Terabyte Files

<div class="sc-lead" style="font-size: 0.86rem">Split a <b>4 GB</b> video · parallel parts · retry only what failed</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold sc-step" style="font-size: 0.55rem"><span class="n">1</span> Initiate</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">Start multipart upload</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip sc-step" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd"><span class="n">2</span> Upload parts</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">Parallel · isolated retries per part</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal sc-step" style="font-size: 0.55rem"><span class="n">3</span> Complete</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.4">Stitch parts into one object</div>
</div>
</div>

<div class="sc-card mt-2" style="padding: 0.45rem 0.75rem">
<table class="sc-table" style="font-size: 0.76rem">
<thead>
<tr>
<th style="width: 40%">S3 Limit</th>
<th>Value</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Min part size (except last)</td>
<td><span class="sc-mono">5 MiB</span></td>
</tr>
<tr v-click>
<td>Max part size</td>
<td><span class="sc-mono">5 GiB</span></td>
</tr>
<tr v-click>
<td>Max parts / Max object</td>
<td><span class="sc-mono">10,000</span> parts · <span class="sc-mono">50 TB</span></td>
</tr>
</tbody>
</table>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Incomplete uploads consume storage — configure lifecycle abort rules</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای فایل‌های چند گیگابایتی، ⁨Multipart Upload⁩ ضروری است. یک ویدیوی چهار گیگابایتی را به پارت‌ها تقسیم می‌کنید: شروع آپلود چندبخشی، آپلود موازی پارت‌ها با ⁨retry⁩ ایزوله برای هر پارت، و در نهایت تکمیل که سیستم پارت‌ها را به یک آبجکت می‌دوزد.

محدودیت‌های ⁨S3⁩: حداقل اندازه‌ی پارت پنج ⁨MiB⁩—به‌جز آخری—حداکثر پنج ⁨GiB⁩، تا ده‌هزار پارت، و حداکثر اندازه‌ی آبجکت پنجاه ترابایت. هشدار هزینه: آپلودهای ناتمام فضا می‌گیرند؛ حتماً قانون ⁨lifecycle⁩ برای ⁨abort⁩ پارت‌های رهاشده تنظیم کنید.

</div>
-->

---
layout: default
class: sc
section: Presigned
---

<div class="sc-kicker">Direct Client I/O · Presigned URLs</div>

# Bypassing Application Servers for High-Throughput I/O

<div class="sc-lead" style="font-size: 0.86rem">Anti-pattern: routing video/photo bytes through app servers</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<defs>
<marker id="ps-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="20" y="55" width="130" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="85" y="88" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Client</text>
</g>
<path d="M150 82 H210" stroke="#5eead4" stroke-width="2" marker-end="url(#ps-a)"/>
<g class="sc-in" style="--d:.14s">
<rect x="210" y="20" width="170" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="295" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">1 · Auth request</text>
<text x="295" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Backend validates</text>
</g>
<path d="M380 48 H430" stroke="#5eead4" stroke-width="2" marker-end="url(#ps-a)"/>
<g class="sc-in" style="--d:.22s">
<rect x="430" y="20" width="200" height="55" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="530" y="42" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">2 · Presigned URL</text>
<text x="530" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e.g. 15 minutes</text>
</g>
<path d="M85 110 V140 H530 V100" stroke="#5eead4" stroke-width="2" fill="none" marker-end="url(#ps-a)"/>
<g class="sc-in" style="--d:.32s">
<rect x="640" y="55" width="250" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="765" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">3 · Direct PUT/GET</text>
<text x="765" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Object Storage</text>
<text x="765" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">4 · object-created event</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

الگوی بسیار پرکاربرد ⁨Presigned URL⁩. عبور دادن ترابایت‌ها فایل از سرورهای بک‌اند پهنای باند و ⁨CPU⁩ را هدر می‌دهد.

جریان درست: کلاینت از بک‌اند مجوز می‌خواهد؛ بک‌اند کاربر را اعتبارسنجی می‌کند و یک ⁨URL⁩ موقت—مثلاً پانزده دقیقه—می‌سازد؛ کلاینت بایت‌ها را مستقیم به آبجکت استوریج می‌فرستد؛ سپس رویداد ایجاد آبجکت بک‌اند را مطلع می‌کند تا دیتابیس به‌روز شود. همین الگو برای دانلود خصوصی و زمان‌محدود هم کار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Events
---

<div class="sc-kicker">Async Pipelines · After Upload</div>

# Triggering Downstream Media Pipelines

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Event Sources</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Object creation → queues or serverless functions</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Thumbnails · video transcoding · virus scanning</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Crucial Rule</div>
<div style="font-size: 0.9rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Events can arrive more than once</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Workers must be <b style="color:#a7f3d0">idempotent</b></div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Running twice → same result · no duplicate rows or assets</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="20" width="160" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="120" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Object Store</text>
<path d="M210 48 H270" stroke="#5eead4" stroke-width="2"/>
<polygon points="270,43 282,48 270,53" fill="#5eead4"/>
<rect x="290" y="20" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="360" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Queue</text>
<path d="M440 48 H500" stroke="#5eead4" stroke-width="2"/>
<polygon points="500,43 512,48 500,53" fill="#5eead4"/>
<rect x="520" y="20" width="180" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="610" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Workers</text>
<path d="M710 48 H770" stroke="#5eead4" stroke-width="2"/>
<polygon points="770,43 782,48 770,53" fill="#5eead4"/>
<rect x="790" y="20" width="90" height="55" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="835" y="52" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">DB</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

بعد از آپلود، رویداد ایجاد آبجکت به صف پیام یا تابع بدون سرور می‌رود و پایپ‌لاین‌های ناهمزمان را روشن می‌کند: تصویر بندانگشتی، انکود ویدیو، اسکن ویروس.

هشدار مهم: رویدادها ممکن است بیش از یک‌بار تحویل شوند. ورکرها باید کاملاً ⁨Idempotent⁩ باشند—یعنی اجرای دوباره نتیجه‌ی یکسان بدهد و ردیف یا دارایی تکراری نسازد. بدون این قانون، پایپ‌لاین رسانه در مقیاس واقعی خراب می‌شود.

</div>
-->

---
layout: default
class: sc
section: Classes
---

<div class="sc-kicker">Cost Model · Access Patterns</div>

# Matching Storage Cost to Access Patterns

<div class="sc-card mt-2" style="padding: 0.4rem 0.65rem">
<table class="sc-table" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Class</th>
<th style="width: 28%">Storage cost</th>
<th style="width: 22%">Retrieval</th>
<th>Latency</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td><span class="sc-chip gold" style="font-size: 0.65rem; padding: 0.06rem 0.4rem">Standard</span></td>
<td class="up">Highest</td>
<td>No retrieval fee</td>
<td>Hot · immediate</td>
</tr>
<tr v-click>
<td><span class="sc-chip teal" style="font-size: 0.65rem; padding: 0.06rem 0.4rem">Infrequent Access</span></td>
<td>Lower base</td>
<td class="out">Per-GB retrieved</td>
<td>Still fast access</td>
</tr>
<tr v-click>
<td><span class="sc-chip" style="font-size: 0.65rem; padding: 0.06rem 0.4rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Archive</span></td>
<td class="up">Lowest</td>
<td class="out">Retrieval fees</td>
<td>Minutes to hours</td>
</tr>
</tbody>
</table>
</div>

<div class="sc-lead mt-2" style="font-size: 0.8rem">Archive examples: Glacier Flexible Retrieval · Glacier Deep Archive</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Cost trap: hot reads in IA · frequent Deep Archive retrievals</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلاس‌های ذخیره‌سازی هزینه‌ها را با الگوی دسترسی هم‌تراز می‌کنند. ⁨Standard⁩ برای دارایی‌های داغ: بالاترین هزینه‌ی نگهداری، بدون کارمزد بازیابی. ⁨Infrequent Access⁩ نگهداری ارزان‌تر، اما به ازای هر گیگابایت بازیابی هزینه دارد. ⁨Archive⁩ مثل ⁨Glacier Flexible Retrieval⁩ و ⁨Glacier Deep Archive⁩ کم‌هزینه‌ترین نگهداری را می‌دهد، با تأخیر بازیابی از دقیقه تا ساعت.

تله‌ی مالی: فایل پربازدید را در ⁨IA⁩ بگذارید، یا ⁨Deep Archive⁩ را زیاد بازیابی کنید—صورتحساب دردناک می‌شود.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Automation · Declarative Cost Control</div>

# Zero-Ops Cost Management via Automated Rules

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<defs>
<marker id="lc-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="30" y="40" width="180" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2"/>
<text x="120" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Day 0</text>
<text x="120" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Standard</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">active usage</text>
</g>
<path d="M220 85 H270" stroke="#5eead4" stroke-width="2.5" marker-end="url(#lc-a)"/>
<g class="sc-in" style="--d:.16s">
<rect x="280" y="40" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="370" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Day 30</text>
<text x="370" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Infrequent Access</text>
<text x="370" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lower storage cost</text>
</g>
<path d="M470 85 H520" stroke="#5eead4" stroke-width="2.5" marker-end="url(#lc-a)"/>
<g class="sc-in" style="--d:.26s">
<rect x="530" y="40" width="180" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
<text x="620" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Day 90</text>
<text x="620" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Glacier Archive</text>
<text x="620" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lowest storage</text>
</g>
<path d="M720 85 H770" stroke="#fb7185" stroke-width="2.5" marker-end="url(#lc-a)"/>
<g class="sc-in" style="--d:.36s">
<rect x="780" y="40" width="110" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
<text x="835" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Day 365</text>
<text x="835" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Delete</text>
</g>
<text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Declarative policy — not manual cleanup</text>
</svg>
<!--
<div dir="rtl" lang="fa">

سیاست‌های چرخه عمر هزینه‌ها را بدون عملیات دستی کنترل می‌کنند. روز صفر فایل در ⁨Standard⁩ می‌نشیند؛ روز سی به ⁨Infrequent Access⁩ می‌رود؛ روز نود به آرشیو ⁨Glacier⁩؛ و روز سیصد و شصت و پنج لاگ یا رکورد منقضی برای همیشه حذف می‌شود.

مدیریت هزینه تبدیل می‌شود به یک سیاست اعلانی—چند قانون ساده—نه پاکسازی دستی که فراموش شود و صورتحساب بی‌رویه رشد کند.

</div>
-->

---
layout: default
class: sc
section: Versioning
---

<div class="sc-kicker">Safety Net · Versions &amp; Locks</div>

# Defending Against Accidental Overwrites &amp; Bugs

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Versioning</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Overwrite → new version; previous stays recoverable</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Delete → <b style="color:#fecaca">Delete Marker</b>; older versions intact</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Restore by reverting to an earlier version ID</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Object Lock</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">WORM compliance</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Blocks deletion even by admins</div>
</div>
</div>

<svg viewBox="0 0 920 85" class="sc-svg mt-2">
<g class="sc-in" style="--d:.24s">
<rect x="40" y="20" width="150" height="45" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4"/>
<text x="115" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Version 1</text>
<path d="M200 42 H240" stroke="#94a3b8" stroke-width="2"/>
<rect x="250" y="20" width="150" height="45" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a"/>
<text x="325" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Version 2</text>
<path d="M410 42 H450" stroke="#94a3b8" stroke-width="2"/>
<rect x="460" y="20" width="170" height="45" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="545" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Delete Marker</text>
<path d="M640 42 H690" stroke="#5eead4" stroke-width="2"/>
<rect x="700" y="20" width="180" height="45" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399"/>
<text x="790" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Restore V1</text>
</g>
</svg>

<div v-click class="sc-card gold mt-1" style="padding: 0.4rem 0.75rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Every past version costs money — pair versioning with retention lifecycle rules</div>
</div>
<!--
<div dir="rtl" lang="fa">

ورژنینگ سپر در برابر خطای انسانی و باگ کد است. رونویسی نسخه‌ی جدید می‌سازد و نسخه‌ی قبلی قابل بازیابی می‌ماند. حذف یک ⁨Delete Marker⁩ اضافه می‌کند؛ نسخه‌های قدیمی دست‌نخورده‌اند. بازگردانی یعنی برگشت به ⁨version ID⁩ قبلی.

هر نسخه‌ی گذشته پول می‌خورد—ورژنینگ را با قوانین نگهداری ⁨lifecycle⁩ جفت کنید. ⁨Object Lock⁩ برای انطباق ⁨WORM⁩ است و حتی ادمین را از حذف بازمی‌دارد—مناسب موارد قانونی و امنیتی.

</div>
-->

---
layout: default
class: sc
section: Integration
---

<div class="sc-kicker">System Design · Classic Media Pattern</div>

# Object Storage + Database + CDN Edge

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Object Store</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">Origin binaries</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Images · videos · documents</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Database</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Structured index</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35"><span class="sc-mono">photo_id</span> · owner · time · <span class="sc-mono">s3_key</span></div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; padding: 0.1rem 0.45rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">CDN Edge</div>
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800; margin-top:0.35rem">Popular cache</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Lower latency · shields origin reads</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="30" y="20" width="120" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="90" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">User</text>
<path d="M160 48 H210" stroke="#94a3b8" stroke-width="2"/>
<rect x="220" y="20" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="300" y="42" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">App + DB</text>
<text x="300" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">metadata</text>
<path d="M390 48 H440" stroke="#94a3b8" stroke-width="2"/>
<rect x="450" y="20" width="160" height="55" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="530" y="42" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">CDN Edge</text>
<text x="530" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cache hit</text>
<path d="M620 48 H680" stroke="#5eead4" stroke-width="2" stroke-dasharray="5 4"/>
<rect x="690" y="20" width="200" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="790" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Object Store</text>
<text x="790" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">miss → origin</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

الگوی کلاسیک طراحی سیستم رسانه: آبجکت استوریج مبدأ فایل‌های باینری سنگین است؛ دیتابیس متادیتای ساخت‌یافته مثل ⁨photo_id⁩، مالک، زمان آپلود و ⁨s3_key⁩ را نگه می‌دارد؛ ⁨CDN⁩ دارایی‌های پربازدید را در لبه‌های نزدیک کاربر کش می‌کند.

نتیجه: تأخیر کمتر برای کاربر نهایی، و محافظت از آبجکت استوریج در برابر خواندن‌های تکراری. متادیتا را جست‌وجو کنید، بایت‌ها را از لبه سرو کنید.

</div>
-->

---
layout: default
class: sc
section: Lakes
---

<div class="sc-kicker">Universal Sink · Backups &amp; Lakes</div>

# The Universal Data Sink

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Database Backups</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Snapshots and WAL segments</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Streamed to secondary regions</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.1rem 0.45rem">Cloud Data Lakes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">Raw event logs land in buckets</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Jobs convert to columnar formats (Parquet)</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Athena · Trino · BigQuery query in place</div>
</div>
</div>

<svg viewBox="0 0 920 90" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="15" width="200" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="140" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Ingestion streams</text>
<path d="M250 45 H310" stroke="#5eead4" stroke-width="2"/>
<polygon points="310,40 322,45 310,50" fill="#5eead4"/>
<rect x="330" y="15" width="240" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="450" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">S3 Data Lake · Parquet</text>
<path d="M580 45 H640" stroke="#5eead4" stroke-width="2"/>
<polygon points="640,40 652,45 640,50" fill="#5eead4"/>
<rect x="660" y="15" width="220" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="770" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Athena · Trino</text>
</g>
</svg>

<div v-click class="mt-2" style="font-size: 0.82rem; color:#93a6bd; text-align: center">Decouple storage from compute — pay for compute only when queries run</div>
<!--
<div dir="rtl" lang="fa">

آبجکت استوریج سینک همه‌منظوره‌ی داده است. برای بکاپ: اسنپ‌شات و سگمنت‌های ⁨WAL⁩ به ریجن ثانویه استریم می‌شوند. برای ⁨Data Lake⁩: لاگ رویداد خام مستقیم در باکت می‌نشیند؛ جاب‌های دسته‌ای یا استریم آن را به فرمت ستونی مثل ⁨Parquet⁩ تبدیل می‌کنند؛ موتورهایی مثل ⁨Athena⁩، ⁨Trino⁩ و ⁨BigQuery⁩ همان‌جا کوئری می‌زنند.

ذخیره از محاسبه جدا می‌شود: فقط وقتی کوئری اجرا می‌شود برای محاسبه پول می‌دهید—نه برای سرورهای سنگین همیشه روشن.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Boundaries · When NOT to Use It</div>

# When NOT to Use Object Storage

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">High Latency</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Network + HTTP · 10–50 ms lookups — too slow for OS / DB engines</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">No In-Place Updates</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Entire object rewritten to change 1 byte</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">No POSIX Semantics</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">No directory rename · no file locking</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:800">No Multi-Object Transactions</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Cannot atomically commit across files or DB rows</div>
</div>
</div>

<div v-click class="sc-card" style="padding: 0.55rem 0.85rem; margin-top: 0.55rem; border-color: rgba(251,146,60,0.5); text-align: center">
<div style="font-size: 0.84rem; color:#fdba74; font-weight:800">Request Costs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Billions of tiny files → HTTP request fees can exceed storage costs</div>
</div>
<!--
<div dir="rtl" lang="fa">

محدودیت‌های اساسی را جدی بگیرید. تأخیر شبکه به‌علاوه‌ی ⁨HTTP⁩ یعنی جست‌وجوی حدود ده تا پنجاه میلی‌ثانیه—برای موتور سیستم‌عامل یا دیتابیس رابطه‌ای خیلی کند است؛ برای همین دیتابیس‌ها روی ⁨S3⁩ به‌عنوان دیسک محلی اجرا نمی‌شوند.

به‌روزرسانی درجا نیست؛ معنای ⁨POSIX⁩—تغییر نام دایرکتوری بدون کپی-حذف، قفل فایل—وجود ندارد؛ تراکنش چندآبجکتی نیست؛ و میلیاردها فایل ریز می‌تواند کارمزد درخواست را از هزینه‌ی ذخیره بیشتر کند. جای درست را بشناسید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Matrix · Pick the Right Model</div>

# Matching Workloads to Storage Models

<div class="sc-card mt-1" style="padding: 0.35rem 0.55rem">
<table class="sc-table" style="font-size: 0.74rem">
<thead>
<tr>
<th style="width: 22%">Dimension</th>
<th style="width: 26%">Object</th>
<th style="width: 26%">Block</th>
<th>File</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Ideal use</td>
<td>Media · backups · logs · lakes</td>
<td>Databases · VM boot · random I/O</td>
<td>Shared POSIX trees</td>
</tr>
<tr v-click>
<td>Protocol</td>
<td>HTTP REST (S3)</td>
<td>Block I/O (EBS/NVMe)</td>
<td>NFS-style · EFS/CephFS</td>
</tr>
<tr v-click>
<td>Latency</td>
<td>Tens of ms</td>
<td>Lowest · µs–ms</td>
<td>Network file latency</td>
</tr>
<tr v-click>
<td>Updates</td>
<td>Whole-object replace</td>
<td>In-place blocks</td>
<td>POSIX file ops</td>
</tr>
<tr v-click>
<td>Access</td>
<td>WORM-friendly flat keys</td>
<td>One server · volume</td>
<td>Multi-server directories</td>
</tr>
</tbody>
</table>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.4rem 0.75rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Pair object storage with a database for search and metadata</div>
</div>
<!--
<div dir="rtl" lang="fa">

ماتریس تصمیم‌گیری: آبجکت استوریج برای رسانه، بکاپ، لاگ و دریاچه‌ی داده با کلیدهای تخت و الگوی شبیه ⁨WORM⁩. بلاک استوریج—⁨EBS⁩ یا ⁨NVMe⁩—برای دیتابیس، دیسک بوت ماشین مجازی و ⁨I/O⁩ تصادفی کم‌تأخیر. فایل استوریج—⁨EFS⁩ یا ⁨CephFS⁩—وقتی چند سرور درخت دایرکتوری ⁨POSIX⁩ واقعی را شریک می‌شوند.

قانون طلایی: آبجکت استوریج را با دیتابیس برای جست‌وجو و متادیتا جفت کنید—نه اینکه متادیتا را فقط داخل آبجکت‌ها قفل کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary · Core Object Storage Rules</div>

# Core Object Storage Rules

<div class="sc-list mt-1" style="font-size: 0.78rem; gap: 0.28rem">
<div v-click class="item">Store data, metadata, and unique keys in a flat, folderless namespace</div>
<div v-click class="item">Objects are immutable: updates are full replacements</div>
<div v-click class="item">Use Erasure Coding for massive scale durability with only <b style="color:#99f6e4">1.5×</b> overhead</div>
<div v-click class="item">Use Presigned URLs to keep large binary bytes off application servers</div>
<div v-click class="item">Automate tiering via lifecycle policies to control long-term costs</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-2">
<rect x="20" y="10" width="130" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="85" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Client</text>
<path d="M160 34 H200" stroke="#94a3b8" stroke-width="2"/>
<rect x="210" y="10" width="160" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="290" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Presigned URL</text>
<path d="M380 34 H420" stroke="#94a3b8" stroke-width="2"/>
<rect x="430" y="10" width="200" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="530" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">S3 / CDN Edge</text>
<path d="M640 34 H680" stroke="#94a3b8" stroke-width="2"/>
<rect x="690" y="10" width="210" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="795" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metadata DB</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Are you serving assets directly from object storage or leveraging a CDN edge cache?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی قوانین اصلی: داده، متادیتا و کلید یکتا در فضای نام تخت بدون پوشه‌ی واقعی؛ آبجکت‌ها تغییرناپذیرند و به‌روزرسانی یعنی جایگزینی کامل؛ ⁨Erasure Coding⁩ دوام در مقیاس عظیم را با فقط ۱.۵ برابر سربار می‌دهد؛ ⁨Presigned URL⁩ بایت‌های حجیم را از سرور اپلیکیشن دور نگه می‌دارد؛ و ⁨lifecycle⁩ هزینه‌ی بلندمدت را خودکار کنترل می‌کند.

سؤال پایانی برای کامنت‌ها: دارایی‌ها را مستقیم از آبجکت استوریج سرو می‌کنید یا از کش لبه‌ی ⁨CDN⁩؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
