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

<g class="sc-in" style="--d:.06s">
<rect x="90" y="20" width="280" height="70" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="230" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Bucket</text>
<text x="230" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">flat namespace of objects</text>
</g>
<ScArrow :x1="150" :y1="90" :x2="150" :y2="118" color="#5eead4" :width="2" flow />
<ScArrow :x1="230" :y1="90" :x2="230" :y2="118" color="#5eead4" :width="2" flow />
<ScArrow :x1="310" :y1="90" :x2="310" :y2="118" color="#5eead4" :width="2" flow />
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

سلام، خوش اومدید. امروز می‌ریم سراغ ⁨Object Storage⁩. یعنی ذخیره‌سازی مقیاس‌پذیر و تغییرناپذیر، برای داده‌های بدون ساختار.

⁨Object⁩ ⁨storage⁩ بار فایل‌های حجیم رو از دوش دیتابیس و دیسک محلی سرورهای اپ برمی‌داره. عکس، ویدیو، بکاپ، لاگ. همین مدل، زیربنای سرویس‌هایی مثل آمازون ⁨S3⁩، ⁨Google Cloud Storage⁩، ⁨Azure Blob⁩، و ⁨MinIO⁩ـه. تو این حدود دوازده تا پانزده دقیقه با هم آناتومی آبجکت، فضای نام تخت، دوام با ⁨Erasure Coding⁩، آپلود چندبخشی، ⁨Presigned URL⁩، و الگوی طراحی سیستم رو می‌بینیم.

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

فرض کنید باید میلیون‌ها عکس کاربر ذخیره کنید. دو تا انتخاب رایج هست که اشتباهن.

اول، گذاشتن باینری داخل دیتابیس. سایز دیتابیس باد می‌کنه، بکاپ‌ها کند می‌شن، و حافظه‌ی بافر دیتابیس برای ⁨blob⁩های حجیم هدر می‌ره. دوم، دیسک محلی سرور اپ. ظرفیت محدوده، یه نقطه‌ی شکست دارید، و وقتی چند تا سرور دارید باید بدونید کدوم عکس رو کدوم ماشینه. کابوس عملیاتیه.

نیاز واقعی اینه. میلیاردها فایل بدون ساختار، مقیاس تقریباً بی‌نهایت، و زنده موندن بعد از خرابی سخت‌افزار. همین‌جاست که ⁨object⁩ ⁨storage⁩ میاد وسط.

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

هر آبجکت سه تا جزء داره. اول ⁨Data⁩. همون بایت‌های خام. عکس، ویدیو، پی‌دی‌اف، یا بکاپ. دوم ⁨Key⁩. شناسه‌ی یکتای رشته‌ای، مثل ⁨users/42/profile.jpg⁩. سوم ⁨Metadata⁩. ویژگی‌های زمینه‌ای.

متادیتای سیستمی شامل اندازه، ⁨Content-Type⁩، ⁨Last-Modified⁩، نسخه، و ⁨checksum⁩ـه. متادیتای سفارشی جفت‌های کلید-مقداره، مثل ⁨uploaded-by: user-42⁩، و هدرهایی مثل ⁨Cache-Control⁩. یه نکته‌ی مهم. متادیتا با آبجکت سفر می‌کنه، ولی جای دیتابیس رابطه‌ای برای ⁨query⁩های پیچیده رو نمی‌گیره.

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
<ScArrow :x1="250" :y1="35" :x2="310" :y2="35" color="#5eead4" :width="2" flow />
<rect x="330" y="12" width="550" height="46" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="605" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">One flat string key · hierarchy is a display layer</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

آبجکت‌ها داخل ⁨Bucket⁩هایی مثل ⁨user-photos⁩ زندگی می‌کنن. ولی «پوشه» واقعی وجود نداره.

تو ⁨Flat Namespace⁩، اسلش فقط یه کاراکتر داخل یه رشته‌ی تخته. همون ⁨users/42/profile.jpg⁩. نه ⁨inode⁩ دایرکتوری تودرتو هست، نه پیمایش درخت. لیست کردن با پیشوند کار می‌کنه. مثلاً همه‌ی کلیدهایی که با ⁨users/42/⁩ شروع می‌شن. حذف درخت دایرکتوری، قفل سلسله‌مراتبی رو برمی‌داره، و پارتیشن کردن کلیدها روی هزاران سرور رو ساده می‌کنه. همین باعث می‌شه اسکیل تا میلیاردها فایل ممکن بشه.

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

<g class="sc-in" style="--d:.24s">
<rect x="40" y="25" width="160" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="120" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client / SDK</text>
</g>
<ScArrow :x1="210" :y1="55" :x2="290" :y2="55" color="#5eead4" flow />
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

دسترسی به ⁨object⁩ ⁨storage⁩ از طریق متدهای استاندارد ⁨HTTP⁩ـه، نه ⁨mount⁩ کردن دیسک. ⁨PUT⁩ برای آپلود. ⁨GET⁩ برای خواندن بایت یا متادیتا. ⁨DELETE⁩ برای حذف. و یه ⁨GET⁩ دیگه روی باکت، برای لیست با پیشوند.

آبجکت‌ها با ⁨URL⁩ یکتا و سیاست‌های دسترسی در دسترس‌ان. ⁨SDK⁩ها معمولاً امضای درخواست، ⁨checksum⁩، و ⁨retry⁩ رو خودشون انجام می‌دن، تا کلاینت با پروتکل وب حرف بزنه، نه با فایل‌سیستم محلی.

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
<ScArrow :x1="420" :y1="48" :x2="500" :y2="48" color="#5eead4" :width="2.2" flow />
<g class="sc-in" style="--d:.36s">
<rect x="520" y="15" width="360" height="65" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="700" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">✓ Atomic full replacement</text>
<text x="700" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:11px">media · backups · logs · models</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اصل ⁨Immutability⁩ اینه. نمی‌تونید وسط آبجکت ⁨seek⁩ کنید و چند بایت رو عوض کنید. هر آپدیت یعنی آپلود کامل یه آبجکت جدید.

این محدودیت ظاهری، معماری رو ساده‌تر می‌کنه. ⁨Replica⁩ها وسط ویرایش از هم فاصله نمی‌گیرن. ⁨Cache⁩ تا جایگزینی کامل معتبر می‌مونه. و یه ⁨checksum⁩ روی کل شیء، یکپارچگی رو تأیید می‌کنه. بهترین جا براش: رسانه، بکاپ، لاگ، و مدل‌ها. جای ضعیف: صفحات فعال یه دیتابیس تراکنشی.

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

معماری داخلی معمولاً سه لایه‌ست. لایه‌ی ⁨API⁩ احراز هویت، سیاست‌های ⁨IAM⁩، و مسیریابی رو انجام می‌ده. لایه‌ی متادیتا کلید، اندازه، نسخه، ⁨checksum⁩، و نقشه‌ی محل فیزیکی رو نگه می‌داره. لایه‌ی ذخیره‌سازی ناوگان دیسک و نودهاییه که بایت‌های خام رو نگه می‌دارن.

مسیر آپلود اینه. احراز هویت، استریم داده به نودها، ثبت متادیتای جایگذاری، بعدش ⁨200 OK⁩. مسیر دانلود اینه. احراز هویت، پیدا کردن محل از روی متادیتا، استریم مستقیم بایت‌ها. جدا کردن متادیتا از دیتای خام، باعث می‌شه هر لایه جدا اسکیل بشه.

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

برای محافظت از میلیاردها فایل دو راه اصلی داریم. ⁨3× Replication⁩ سه تا کپی کامل نگه می‌داره. سه برابر فضا، و تحمل از دست رفتن هر دو کپی.

⁨Erasure Coding⁩ مثلاً با شش ⁨chunk⁩ داده و سه ⁨chunk⁩ پاریتی، روی نُه ماشین مستقل کار می‌کنه. هر شش تا از نُه ⁨chunk⁩ می‌تونن آبجکت کامل رو بازسازی کنن. فقط یک و نیم برابر سربار ذخیره. یعنی پنجاه درصد فضای اضافه، در برابر دویست درصد تو ⁨replication⁩ سه‌گانه. همین فرق، هزینه‌ی کلاستر رو حسابی کم می‌کنه.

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

⁨Erasure Coding⁩ مجانی نیست. محاسبه‌ی پاریتی ⁨CPU⁩ می‌خواد، و بازسازی ممکنه خواندن از شش ماشین لازم داشته باشه. استراتژی رایج اینه. ⁨Replication⁩ برای داده‌ی کوچیک و داغ. ⁨EC⁩ برای داده‌ی بزرگ و سرد.

عدد معروف «یازده تا نُه»، همون ۹۹٫۹۹۹۹۹۹۹۹۹ درصد، هدف دوام سالانه‌ی ⁨S3 Standard⁩ـه. فرق حیاتی اینه. ⁨Durability⁩ یعنی داده برای همیشه از بین نره. ⁨Availability⁩ یعنی همین الان بتونید بهش برسید. قطعی شبکه می‌تونه دسترسی رو ببنده، حتی وقتی داده سالمه.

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

کلیدهای تخت با هش، یا با بازه‌بندی، بین سرورهای متادیتا پخش می‌شن. تو آمازون ⁨S3⁩، به ازای هر پیشوند حداقل حدود ۳۵۰۰ درخواست نوشتن در ثانیه قابل انتظاره. ⁨PUT⁩، ⁨COPY⁩، ⁨POST⁩، ⁨DELETE⁩. و ۵۵۰۰ خواندن. ⁨GET⁩ و ⁨HEAD⁩.

با پخش بار روی چند پیشوند، توان عملیاتی ضرب می‌شه. تو عمل، جهش ترافیک پارتیشن‌بندی تدریجی رو راه می‌ندازه. اگه ⁨503 SlowDown⁩ دیدید، با ⁨Exponential Backoff⁩ عقب‌نشینی کنید تا سیستم جا بیفته.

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

مدل سازگاری عوض شده. از دسامبر ۲۰۲۰، ⁨S3⁩ داخل یه ⁨region⁩ سازگاری قوی ⁨Read-After-Write⁩ داره. بلافاصله بعد از ⁨PUT⁩ همون داده رو می‌خونید. رونویسی و ⁨DELETE⁩ فوری اثر می‌کنن. ⁨LIST⁩ هم آبجکت جدید رو فوری نشون می‌ده.

لبه‌های ناهمزمان هنوز هستن. ⁨Replication⁩ بین‌منطقه‌ای ثانیه‌ها یا دقیقه‌ها طول می‌کشه. اعلان رویداد ممکنه دیر برسه، یا بیش از یه بار تحویل بشه. و تراکنش اتمیک روی چند آبجکت وجود نداره. طراحی سیستم باید این مرزها رو بشناسه.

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

برای فایل‌های چند گیگابایتی، ⁨Multipart Upload⁩ ضروریه. یه ویدیوی چهار گیگابایتی رو به پارت‌ها تقسیم می‌کنید. شروع آپلود چندبخشی، آپلود موازی پارت‌ها با ⁨retry⁩ جدا برای هر پارت، و در آخر تکمیل، که سیستم پارت‌ها رو به یه آبجکت می‌دوزه.

محدودیت‌های ⁨S3⁩ ایناست. حداقل اندازه‌ی پارت پنج ⁨MiB⁩، به‌جز آخری. حداکثر پنج ⁨GiB⁩. تا ده‌هزار پارت. و حداکثر اندازه‌ی آبجکت پنجاه ترابایت. هشدار هزینه. آپلودهای ناتمام فضا می‌گیرن. حتماً قانون ⁨lifecycle⁩ برای ⁨abort⁩ پارت‌های رهاشده بذارید.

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

<g class="sc-in" style="--d:.06s">
<rect x="20" y="55" width="130" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="85" y="88" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Client</text>
</g>
<ScArrow :x1="150" :y1="82" :x2="210" :y2="82" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.14s">
<rect x="210" y="20" width="170" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="295" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">1 · Auth request</text>
<text x="295" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Backend validates</text>
</g>
<ScArrow :x1="380" :y1="48" :x2="430" :y2="48" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.22s">
<rect x="430" y="20" width="200" height="55" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="530" y="42" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">2 · Presigned URL</text>
<text x="530" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e.g. 15 minutes</text>
</g>
<ScArrow :points="[[85,110],[85,140],[530,140],[530,100]]" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.32s">
<rect x="640" y="55" width="250" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="765" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">3 · Direct PUT/GET</text>
<text x="765" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Object Storage</text>
<text x="765" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">4 · object-created event</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

یه الگوی خیلی پرکاربرد، ⁨Presigned URL⁩ـه. اگه ترابایت‌ها فایل رو از سرورهای بک‌اند رد کنید، پهنای باند و ⁨CPU⁩ هدر می‌ره.

جریان درست اینه. کلاینت از بک‌اند مجوز می‌خواد. بک‌اند کاربر رو چک می‌کنه و یه ⁨URL⁩ موقت می‌سازه، مثلاً پانزده دقیقه. کلاینت بایت‌ها رو مستقیم به ⁨object⁩ ⁨storage⁩ می‌فرسته. بعد رویداد ساخت آبجکت، بک‌اند رو خبر می‌کنه تا دیتابیس به‌روز بشه. همین الگو برای دانلود خصوصی و زمان‌محدود هم کار می‌کنه.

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
<ScArrow :x1="210" :y1="48" :x2="270" :y2="48" color="#5eead4" :width="2" flow />
<rect x="290" y="20" width="140" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="360" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Queue</text>
<ScArrow :x1="440" :y1="48" :x2="500" :y2="48" color="#5eead4" :width="2" flow />
<rect x="520" y="20" width="180" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="610" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Workers</text>
<ScArrow :x1="710" :y1="48" :x2="770" :y2="48" color="#5eead4" :width="2" flow />
<rect x="790" y="20" width="90" height="55" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="835" y="52" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">DB</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

بعد از آپلود، رویداد ساخت آبجکت می‌ره تو صف پیام، یا یه تابع ⁨serverless⁩، و پایپ‌لاین‌های ناهمزمان رو روشن می‌کنه. تصویر بندانگشتی، انکود ویدیو، اسکن ویروس.

یه هشدار مهم. رویدادها ممکنه بیش از یه بار تحویل بشن. ورکرها باید ⁨Idempotent⁩ باشن. یعنی اجرای دوباره همون نتیجه رو بده، و ردیف یا دارایی تکراری نسازه. بدون این قانون، پایپ‌لاین رسانه تو مقیاس واقعی خراب می‌شه.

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

کلاس‌های ذخیره‌سازی، هزینه رو با الگوی دسترسی هم‌تراز می‌کنن. ⁨Standard⁩ برای دارایی‌های داغ. بالاترین هزینه‌ی نگهداری، بدون کارمزد بازیابی. ⁨Infrequent Access⁩ نگهداری ارزون‌تره، ولی به ازای هر گیگابایت بازیابی هزینه داره. ⁨Archive⁩ مثل ⁨Glacier Flexible Retrieval⁩ و ⁨Glacier Deep Archive⁩ کم‌هزینه‌ترین نگهداری رو می‌ده، با تأخیر بازیابی از دقیقه تا ساعت.

تله‌ی مالی اینه. فایل پربازدید رو تو ⁨IA⁩ بذارید، یا ⁨Deep Archive⁩ رو زیاد بازیابی کنید. صورتحساب دردناک می‌شه.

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

<g class="sc-in" style="--d:.06s">
<rect x="30" y="40" width="180" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2"/>
<text x="120" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Day 0</text>
<text x="120" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Standard</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">active usage</text>
</g>
<ScArrow :x1="220" :y1="85" :x2="270" :y2="85" color="#5eead4" flow />
<g class="sc-in" style="--d:.16s">
<rect x="280" y="40" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="370" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Day 30</text>
<text x="370" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Infrequent Access</text>
<text x="370" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lower storage cost</text>
</g>
<ScArrow :x1="470" :y1="85" :x2="520" :y2="85" color="#5eead4" flow />
<g class="sc-in" style="--d:.26s">
<rect x="530" y="40" width="180" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
<text x="620" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Day 90</text>
<text x="620" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Glacier Archive</text>
<text x="620" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lowest storage</text>
</g>
<ScArrow :x1="720" :y1="85" :x2="770" :y2="85" color="#fb7185" />
<g class="sc-in" style="--d:.36s">
<rect x="780" y="40" width="110" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
<text x="835" y="80" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Day 365</text>
<text x="835" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Delete</text>
</g>
<text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Declarative policy — not manual cleanup</text>
</svg>
<!--
<div dir="rtl" lang="fa">

سیاست‌های چرخه‌ی عمر، هزینه رو بدون کار دستی کنترل می‌کنن. روز صفر فایل تو ⁨Standard⁩ می‌شینه. روز سی می‌ره به ⁨Infrequent Access⁩. روز نود می‌ره به آرشیو ⁨Glacier⁩. و روز سیصد و شصت و پنج، لاگ یا رکورد منقضی برای همیشه حذف می‌شه.

مدیریت هزینه تبدیل می‌شه به یه سیاست اعلامی. چند تا قانون ساده. نه یه پاکسازی دستی که فراموش بشه و صورتحساب بی‌رویه رشد کنه.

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
<ScArrow :x1="200" :y1="42" :x2="240" :y2="42" color="#94a3b8" :width="2" />
<rect x="250" y="20" width="150" height="45" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a"/>
<text x="325" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Version 2</text>
<ScArrow :x1="410" :y1="42" :x2="450" :y2="42" color="#94a3b8" :width="2" />
<rect x="460" y="20" width="170" height="45" rx="10" fill="rgba(251,113,133,0.15)" stroke="#fb7185"/>
<text x="545" y="48" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Delete Marker</text>
<ScArrow :x1="640" :y1="42" :x2="690" :y2="42" color="#5eead4" :width="2" />
<rect x="700" y="20" width="180" height="45" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399"/>
<text x="790" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Restore V1</text>
</g>
</svg>

<div v-click class="sc-card gold mt-1" style="padding: 0.4rem 0.75rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Every past version costs money — pair versioning with retention lifecycle rules</div>
</div>
<!--
<div dir="rtl" lang="fa">

ورژنینگ سپرِ در برابر خطای انسانی و باگ کده. رونویسی یه نسخه‌ی جدید می‌سازه، و نسخه‌ی قبلی قابل بازیابی می‌مونه. حذف یه ⁨Delete Marker⁩ اضافه می‌کنه. نسخه‌های قدیمی دست نمی‌خورن. بازگردانی یعنی برگشت به ⁨version ID⁩ قبلی.

هر نسخه‌ی گذشته پول می‌خوره. ورژنینگ رو با قانون‌های نگهداری ⁨lifecycle⁩ جفت کنید. ⁨Object Lock⁩ برای انطباق ⁨WORM⁩ـه، و حتی ادمین رو از حذف بازمی‌داره. مناسب موارد قانونی و امنیتی.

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
<ScArrow :x1="160" :y1="48" :x2="210" :y2="48" color="#94a3b8" :width="2" />
<rect x="220" y="20" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="300" y="42" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">App + DB</text>
<text x="300" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">metadata</text>
<ScArrow :x1="390" :y1="48" :x2="440" :y2="48" color="#94a3b8" :width="2" />
<rect x="450" y="20" width="160" height="55" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="530" y="42" text-anchor="middle" fill="#e9d5ff" style="font-size:11px" font-weight="700">CDN Edge</text>
<text x="530" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cache hit</text>
<ScArrow :x1="620" :y1="48" :x2="680" :y2="48" color="#5eead4" :width="2" dashed />
<rect x="690" y="20" width="200" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="790" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Object Store</text>
<text x="790" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:10px">miss → origin</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

الگوی کلاسیک طراحی سیستم رسانه اینه. ⁨Object⁩ ⁨storage⁩ مبدأ فایل‌های باینری سنگینه. دیتابیس متادیتای ساخت‌یافته رو نگه می‌داره، مثل ⁨photo_id⁩، مالک، زمان آپلود، و ⁨s3_key⁩. ⁨CDN⁩ دارایی‌های پربازدید رو تو لبه‌های نزدیک کاربر ⁨cache⁩ می‌کنه.

نتیجه اینه. تأخیر کمتر برای کاربر نهایی، و محافظت از ⁨object⁩ ⁨storage⁩ در برابر خواندن‌های تکراری. متادیتا رو جست‌وجو کنید، بایت‌ها رو از لبه سرو کنید.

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
<ScArrow :x1="250" :y1="45" :x2="310" :y2="45" color="#5eead4" :width="2" flow />
<rect x="330" y="15" width="240" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="450" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">S3 Data Lake · Parquet</text>
<ScArrow :x1="580" :y1="45" :x2="640" :y2="45" color="#5eead4" :width="2" flow />
<rect x="660" y="15" width="220" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="770" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Athena · Trino</text>
</g>
</svg>

<div v-click class="mt-2" style="font-size: 0.82rem; color:#93a6bd; text-align: center">Decouple storage from compute — pay for compute only when queries run</div>
<!--
<div dir="rtl" lang="fa">

⁨Object⁩ ⁨storage⁩ سینک همه‌منظوره‌ی داده‌ست. برای بکاپ، اسنپ‌شات و سگمنت‌های ⁨WAL⁩ به ⁨region⁩ ثانویه استریم می‌شن. برای ⁨Data Lake⁩، لاگ رویداد خام مستقیم تو باکت می‌شینه. جاب‌های دسته‌ای یا استریم اون رو به فرمت ستونی مثل ⁨Parquet⁩ تبدیل می‌کنن. موتورهایی مثل ⁨Athena⁩، ⁨Trino⁩، و ⁨BigQuery⁩ همون‌جا ⁨query⁩ می‌زنن.

ذخیره از محاسبه جدا می‌شه. فقط وقتی ⁨query⁩ اجرا می‌شه برای محاسبه پول می‌دید. نه برای سرورهای سنگین که همیشه روشنن.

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

محدودیت‌ها رو جدی بگیرید. تأخیر شبکه به‌علاوه‌ی ⁨HTTP⁩ یعنی جست‌وجوی حدود ده تا پنجاه میلی‌ثانیه. برای موتور سیستم‌عامل، یا دیتابیس رابطه‌ای، خیلی کنده. برای همین دیتابیس‌ها روی ⁨S3⁩ به‌عنوان دیسک محلی اجرا نمی‌شن.

به‌روزرسانی درجا نیست. معنای ⁨POSIX⁩ هم نیست. یعنی تغییر نام دایرکتوری بدون کپی و حذف، یا قفل فایل. تراکنش چندآبجکتی هم نیست. و میلیاردها فایل ریز می‌تونه کارمزد درخواست رو از هزینه‌ی ذخیره بیشتر کنه. جاش رو درست بشناسید.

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

ماتریس تصمیم اینه. ⁨Object⁩ ⁨storage⁩ برای رسانه، بکاپ، لاگ، و دریاچه‌ی داده، با کلیدهای تخت و الگوی شبیه ⁨WORM⁩. بلاک استوریج، ⁨EBS⁩ یا ⁨NVMe⁩، برای دیتابیس، دیسک بوت ماشین مجازی، و ⁨I/O⁩ تصادفی کم‌تأخیر. فایل استوریج، ⁨EFS⁩ یا ⁨CephFS⁩، وقتی چند سرور درخت دایرکتوری ⁨POSIX⁩ واقعی رو با هم شریک می‌شن.

یه چیزی رو یادتون باشه. ⁨Object⁩ ⁨storage⁩ رو با دیتابیس برای جست‌وجو و متادیتا جفت کنید. متادیتا رو فقط داخل آبجکت‌ها قفل نکنید.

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
<ScArrow :x1="160" :y1="34" :x2="200" :y2="34" color="#94a3b8" :width="2" />
<rect x="210" y="10" width="160" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="290" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Presigned URL</text>
<ScArrow :x1="380" :y1="34" :x2="420" :y2="34" color="#94a3b8" :width="2" />
<rect x="430" y="10" width="200" height="48" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="530" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">S3 / CDN Edge</text>
<ScArrow :x1="640" :y1="34" :x2="680" :y2="34" color="#94a3b8" :width="2" />
<rect x="690" y="10" width="210" height="48" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="795" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metadata DB</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Are you serving assets directly from object storage or leveraging a CDN edge cache?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی. داده، متادیتا، و کلید یکتا تو فضای نام تخت، بدون پوشه‌ی واقعی. آبجکت‌ها تغییرناپذیرن، و آپدیت یعنی جایگزینی کامل. ⁨Erasure Coding⁩ دوام تو مقیاس عظیم رو با فقط یک و نیم برابر سربار می‌ده. ⁨Presigned URL⁩ بایت‌های حجیم رو از سرور اپ دور نگه می‌داره. و ⁨lifecycle⁩ هزینه‌ی بلندمدت رو خودکار کنترل می‌کنه.

سؤال آخر برای کامنت‌ها. دارایی‌ها رو مستقیم از ⁨object⁩ ⁨storage⁩ سرو می‌کنید، یا از کش لبه‌ی ⁨CDN⁩؟ تا جلسه‌ی بعد.

</div>
-->
