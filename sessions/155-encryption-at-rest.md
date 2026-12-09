---
theme: default
title: Encryption at Rest
info: |
  Encryption at Rest: Protecting Persistent Data Beyond Database Boundaries —
  System Design Fundamentals, Session 155. A Persian-narrated educational video
  covering storage exposure threats, transit vs rest, AES-GCM and AEAD, key
  isolation, disk/TDE/field/client encryption layers, envelope encryption
  (DEK/KEK), KMS and HSMs, blast radius scoping, key rotation, searchable
  encryption, data proliferation, crypto-shredding, limitations, and a B2B
  SaaS reference architecture. All slide text is English; speaker notes are Persian.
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
  ogTitle: Encryption at Rest — Protecting Persistent Data
  ogDescription: Layers, envelope encryption, KMS, key scope, and searchable ciphertext
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 155</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Security</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Encryption at Rest<br><span style="color:#f4c14a">Protecting Persistent Data Beyond Database Boundaries</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
When attackers skip the database engine and read the disk
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="10" y="30" width="130" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="75" y="65" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Discarded drive</text>
    <text x="75" y="88" text-anchor="middle" fill="#fecaca" style="font-size:11px">not wiped</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="165" y="30" width="130" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="230" y="65" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Leaked snapshot</text>
    <text x="230" y="88" text-anchor="middle" fill="#fecaca" style="font-size:11px">wrong account</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="320" y="30" width="130" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="385" y="65" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Public backup</text>
    <text x="385" y="88" text-anchor="middle" fill="#fecaca" style="font-size:11px">open bucket</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="230" :y1="130" :x2="230" :y2="165" color="#f4c14a" :width="2" flow/>
    <rect x="70" y="175" width="320" height="85" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="230" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Encrypted block layer</text>
    <text x="230" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unreadable without the key</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاه و پنجم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Encryption at Rest⁩ است: حفاظت از داده‌ای که روی دیسک، بکاپ، و اسنپ‌شات می‌نشیند.

روی اسلاید سه تهدید کلاسیک را می‌بینید: دیسک بازنشسته‌ی پاک‌نشده، اسنپ‌شات اشتباه‌به‌اشتراک‌گذاشته، و بکاپ روی ⁨bucket⁩ عمومی. مهاجم از پسورد دیتابیس و فایروال رد نمی‌شود؛ اصلاً به موتور دیتابیس دست نمی‌زند—بلوک خام را می‌خواند. اگر ⁨plaintext⁩ باشد، همه‌ی رکوردها لو می‌رود. رمزنگاری در حالت سکون یعنی بدون کلید، داده غیرقابل‌خواندن است. در دوازده تا پانزده دقیقه‌ی آینده لایه‌ها، ⁨envelope encryption⁩، ⁨KMS⁩، چرخش کلید، جستجو روی دادهٔ رمزشده، و معماری ⁨B2B SaaS⁩ را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: States
---

<div class="sc-kicker">Data States</div>

# Data in Transit vs. Data at Rest

<div class="sc-lead">TLS and storage encryption protect different surfaces — production needs both.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="420" height="210" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="230" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Data in Transit</text>
    <text x="230" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Moving over networks</text>
    <text x="230" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Protected by TLS</text>
    <text x="230" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Stops network eavesdroppers</text>
    <text x="230" y="185" text-anchor="middle" fill="#fecaca" style="font-size:12px">Does not stop disk / snapshot readers</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="20" width="420" height="210" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2"/>
    <text x="690" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Data at Rest</text>
    <text x="690" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Disks · DBs · backups · object storage</text>
    <text x="690" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Protected by storage encryption</text>
    <text x="690" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Stops raw file / snapshot readers</text>
    <text x="690" y="185" text-anchor="middle" fill="#fecaca" style="font-size:12px">Does not protect plain network streams</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داده سه حالت دارد: در انتقال روی شبکه، در سکون روی ذخیره‌ی پایدار، و در استفاده داخل حافظه و پردازنده. ⁨TLS⁩ شنودگر شبکه را متوقف می‌کند؛ جلوی خواننده‌ی دیسک یا اسنپ‌شات را نمی‌گیرد.

رمز در حالت سکون از دیسک و بکاپ محافظت می‌کند؛ ولی جریان شبکه‌ی بدون رمز را نه. پروداکشن به هر دو نیاز دارد—دفاع در عمق. داده در حال استفاده مرز دیگری است که در محدودیت‌ها برمی‌گردیم. حالا الگوریتم ذخیره‌سازی.

</div>
-->

---
layout: default
class: sc
section: Crypto
---

<div class="sc-kicker">Bulk Crypto</div>

# Symmetric Encryption &amp; Hardware Acceleration

<div class="sc-lead">Same key encrypts and decrypts — AES-NI makes multi-GB/s practical.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="160" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="120" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Plaintext</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="210" :y1="75" :x2="280" :y2="75" color="#f4c14a" :width="2.2" flow/>
    <rect x="290" y="30" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="390" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared key</text>
    <text x="390" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">AES · ChaCha20</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="500" :y1="75" :x2="570" :y2="75" color="#f4c14a" :width="2.2" flow/>
    <rect x="580" y="40" width="160" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="660" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Ciphertext</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="180" y="160" width="560" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="460" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">CPU AES-NI · dedicated hardware instructions</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Gigabytes per second · negligible latency for bulk storage</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای حجم زیاد داده روی دیسک، تقریباً همیشه از رمزنگاری متقارن استفاده می‌کنیم: یک کلید مشترک هم رمز می‌کند هم باز می‌کند. الگوریتم‌های نامتقارن برای مبادله‌ی کلید و امضا عالی‌اند، ولی برای گیگابایت‌ها رکورد کند و سنگین‌اند.

پردازنده‌های مدرن دستورات سخت‌افزاری ⁨AES-NI⁩ دارند؛ یعنی می‌توانند چند گیگابایت در ثانیه را با تأخیر ناچیز رمز کنند. بنابراین هزینه‌ی پردازشی رمزنگاری در حالت سکون معمولاً مانع عملی نیست—چالش واقعی جای دیگری است: مدیریت کلید. قبل از آن، یک انتخاب حیاتی حالت رمز: ⁨AEAD⁩.

</div>
-->

---
layout: default
class: sc
section: AEAD
---

<div class="sc-kicker">Authenticated Encryption</div>

# AEAD: Why Confidentiality Alone Is Not Enough

<div class="sc-lead">AES-GCM encrypts and authenticates — bit flips fail decryption outright.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="35" width="280" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="170" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">AES-256-GCM</text>
    <text x="170" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Ciphertext</text>
    <text x="170" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">+ Auth Tag</text>
    <text x="170" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">AEAD · nonce unique per key</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="330" :y1="125" :x2="400" :y2="125" color="#fb7185" :width="2.5" flow/>
    <text x="365" y="105" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">flip bits</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="420" y="35" width="470" height="180" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="655" y="90" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Tampered disk bytes</text>
    <text x="655" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Decryption fails immediately</text>
    <text x="655" y="165" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">No silent corrupted plaintext</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨AEAD⁩ یعنی ⁨Authenticated Encryption with Associated Data⁩. در ⁨AES-GCM⁩ علاوه بر ⁨ciphertext⁩ یک ⁨auth tag⁩ ساخته می‌شود؛ دستکاری بیت روی دیسک رمزگشایی را یک‌جا می‌شکند، نه اینکه دادهٔ خراب بی‌صدا برگردد.

بدون شتاب ⁨AES⁩، ⁨ChaCha20-Poly1305⁩ جایگزین قوی است—مخصوصاً موبایل و امبدد. اگر سوءاستفاده‌ی ⁨nonce⁩ تهدید جدی باشد، ⁨AES-SIV⁩ مطرح می‌شود. ⁨nonce/IV⁩ مخفی نیست ولی در ⁨AES-GCM⁩ با همان کلید نباید تکرار شود. ضدالگوها: کریپتوی خودساخته، ⁨ECB⁩، ⁨CBC⁩ بدون یکپارچگی، کلید از پسورد خام، و لاگ کلید یا ⁨plaintext⁩.

</div>
-->

---
layout: default
class: sc
section: Keys
---

<div class="sc-kicker">Golden Rule</div>

# The Golden Rule: Where Does the Key Live?

<div class="sc-lead">Encrypting is easy — colocating keys with ciphertext invalidates the defense.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.05s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">config.json on same host</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Key sits beside the encrypted files</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Baked into Docker image</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Anyone with the image pulls the key</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.15s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Hardcoded in Git</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Repo history becomes a key vault leak</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Same DB row / backup</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Stolen dump includes the unwrap secret</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قاعده‌ی طلایی: رمز کردن داده آسان است؛ حفاظت از کلید سخت است. اگر کلید را در ⁨config.json⁩ روی همان میزبان، داخل ایمیج ⁨Docker⁩، هاردکد در ⁨Git⁩، یا حتی در همان ردیف یا بکاپ دیتابیس بگذارید، کل دفاع بی‌اثر می‌شود—مهاجم کلید و ⁨ciphertext⁩ را با هم می‌برد.

امنیت خیلی بیشتر به محل نگهداری کلید، کنترل دسترسی، و هویت ⁨workload⁩ وابسته است تا به اینکه ⁨AES-128⁩ انتخاب کرده‌اید یا ⁨AES-256⁩. حالا طیف لایه‌های رمزنگاری ذخیره‌سازی را از پایین‌ترین لایه‌ی دیسک تا سمت کلاینت می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Spectrum
---

<div class="sc-kicker">Defense Layers</div>

# The Spectrum of Encryption Layers

<div class="sc-lead">From transparent infrastructure convenience to client-side zero-trust.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="10" width="760" height="42" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="460" y="37" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">5 · Client-Side / E2EE</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="110" y="62" width="700" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="460" y="89" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">4 · Application-Level</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="140" y="114" width="640" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="460" y="141" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3 · Column / Field Encryption</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="170" y="166" width="580" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="193" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">2 · Database TDE</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="200" y="218" width="520" height="42" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="460" y="245" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">1 · Disk / Volume Encryption</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

طیف دفاع را مثل یک هرم لایه‌ای ببینید. پایین‌ترین لایه: رمز دیسک یا ولوم—شفاف و تقریباً یک‌کلیکی. بعد ⁨TDE⁩ در موتور دیتابیس. بالاتر، رمز در سطح ستون یا فیلد داخل اپلیکیشن. بالاتر از آن، رمز سمت اپ قبل از ارسال به دیتابیس. و در رأس، رمز سمت کلاینت یا ⁨E2EE⁩ که سرور حتی کلید ⁨plaintext⁩ را هم نمی‌بیند.

هر لایه تهدید متفاوتی را پوشش می‌دهد و هزینه‌ی عملیاتی خودش را دارد. از لایه‌ی یک شروع می‌کنیم: دیسک و ولوم.

</div>
-->

---
layout: default
class: sc
section: Disk
---

<div class="sc-kicker">Layer 1</div>

# Layer 1: Disk and Volume Encryption

<div class="sc-lead">Transparent block encryption beneath the filesystem — BitLocker, FileVault, LUKS, encrypted EBS.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="20" width="800" height="50" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
    <text x="460" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">OS / Database / Apps</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="60" y="85" width="800" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="460" y="117" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Filesystem</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="60" y="150" width="800" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="460" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Encrypted block layer · LUKS · BitLocker · AWS EBS</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Every raw block encrypted beneath the OS</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رمز دیسک یا ولوم همه‌ی بلوک‌های خام زیر سیستم‌عامل و دیتابیس را رمز می‌کند. نمونه‌ها: ⁨BitLocker⁩، ⁨FileVault⁩، ⁨LUKS⁩، و ⁨EBS⁩ رمزشده‌ی ⁨AWS⁩. مزیت بزرگش شفافیت کامل است—یک سوییچ، و از دیسک گم‌شده، سخت‌افزار بازنشسته، و ولوم جداشده محافظت می‌کند.

محدودیت حیاتی: وقتی سیستم‌عامل دیسک را ⁨mount⁩ کرد، داده برای هر کسی که مجوز خواندن فایل محلی یا شل روی میزبان دارد، خودکار رمزگشایی می‌شود. پس این لایه پایه‌ی خوبی است، ولی در برابر مهاجم داخل سیستم در حال اجرا کافی نیست. لایه‌ی بعد: ⁨TDE⁩.

</div>
-->

---
layout: default
class: sc
section: TDE
---

<div class="sc-kicker">Layer 2</div>

# Layer 2: Database Transparent Data Encryption (TDE)

<div class="sc-lead">Engine encrypts table files, WAL, and native backups — SQL stays unchanged.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="140" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Application</text>
    <text x="140" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">standard SQL</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="90" :x2="320" :y2="90" color="#f4c14a" :width="2" flow/>
    <rect x="330" y="30" width="260" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Database Engine</text>
    <text x="460" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Encrypts tables · WAL</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">native backups</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="605" :y1="90" :x2="670" :y2="90" color="#34d399" :width="2" flow/>
    <rect x="680" y="40" width="200" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="780" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Encrypted files</text>
    <text x="780" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">on disk / backup</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="215" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Bypassed by: valid DB creds · rogue DBA · SQL injection</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Transparent Data Encryption⁩ موتور دیتابیس قبل از نوشتن روی دیسک، فایل جداول، ⁨WAL⁩ یا لاگ تراکنش، و بکاپ‌های بومی را رمز می‌کند. اپلیکیشن همچنان ⁨SQL⁩ معمولی می‌زند—شفاف برای برنامه.

اگر کسی فایل خام دیتابیس یا بکاپ را کپی کند، بدون کلید ⁨TDE⁩ چیزی نمی‌خواند. اما اگر اعتبارنامه‌ی معتبر دیتابیس لو برود، یا یک ⁨DBA⁩ مخرب، یا ⁨SQL injection⁩ از مسیر موتور اجرا شود، ⁨TDE⁩ جلویش را نمی‌گیرد—چون مهاجم از مسیر رسمی رمزگشایی‌شده عبور می‌کند. برای داده‌های حساس‌تر باید بالاتر برویم.

</div>
-->

---
layout: default
class: sc
section: Field
---

<div class="sc-kicker">Layer 3</div>

# Layer 3: Application-Level Field Encryption

<div class="sc-lead">App encrypts crown-jewel fields before insert — DB stores only ciphertext.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="50" width="220" height="130" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
    <text x="140" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Application</text>
    <text x="140" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Encrypt tax ID · PAN</text>
    <text x="140" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before SQL send</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="265" :y1="115" :x2="340" :y2="115" color="#f4c14a" :width="2.2" flow/>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="350" y="50" width="240" height="130" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="470" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Database</text>
    <text x="470" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Stores ciphertext bytes</text>
    <text x="470" y="150" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">DBA sees random data</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="640" y="60" width="250" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="765" y="105" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Passwords?</text>
    <text x="765" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Never encrypt for decrypt</text>
    <text x="765" y="160" text-anchor="middle" fill="#fde68a" style="font-size:11px">Salted slow hash only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در رمز سطح اپ یا فیلد، برنامه قبل از ارسال به دیتابیس فیلدهای حساس—شناسه‌ی مالیاتی یا ⁨PAN⁩ کارت—را رمز می‌کند و فقط ⁨ciphertext⁩ می‌ماند. حتی ⁨DBA⁩ مخرب یا دامپ ⁨SQL injection⁩ متن واضح نمی‌بیند.

مزیّت: محافظت در برابر ⁨DBA⁩، تزریق، و نشت خام. هزینه: ایندکس و جستجو می‌شکند و چرخه‌ی عمر کلید به اپ می‌آید. پسورد کاربران را هرگز برای رمزگشایی دوطرفه رمز نکنید؛ فقط ⁨hash⁩ کند و ⁨salt⁩دار. لایه‌ی بعد سخت‌گیرانه‌تر است: سمت کلاینت.

</div>
-->

---
layout: default
class: sc
section: E2EE
---

<div class="sc-kicker">Layer 4</div>

# Layer 4: Client-Side &amp; End-to-End Encryption

<div class="sc-lead">Client encrypts before the wire — server holds ciphertext, not plaintext keys.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="50" width="240" height="140" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="160" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client device</text>
    <text x="160" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Encrypts payload</text>
    <text x="160" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Holds keys locally</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="300" :y1="120" :x2="380" :y2="120" color="#34d399" :width="2.2" flow/>
    <text x="340" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">ciphertext</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="400" y="50" width="480" height="140" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2"/>
    <text x="640" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Server = blind store</text>
    <text x="640" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">E2EE messaging · password vaults</text>
    <text x="640" y="155" text-anchor="middle" fill="#fecaca" style="font-size:12px">No search · filter · preview · recovery assist</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در رمز سمت کلاینت و ⁨E2EE⁩، دستگاه کاربر قبل از ارسال روی شبکه داده را رمز می‌کند و سرور هرگز ⁨plaintext⁩ یا کلیدهای باز را نگه نمی‌دارد—الگوی مدیران رمز عبور و پیام‌رسان‌های سرتاسری.

امنیت در برابر نفوذ سرور بسیار بالاست، ولی سرور دیگر نمی‌تواند جستجو کند، فیلتر کند، پیش‌نمایش بسازد، سوءاستفاده را اسکن کند، یا در بازیابی رمز کمک کند. این معامله‌ی آگاهانه بین حریم خصوصی حداکثری و قابلیت‌های سمت سرور است. حالا به الگوی بنیادی مدیریت کلید در ابر می‌رسیم: ⁨envelope encryption⁩.

</div>
-->

---
layout: default
class: sc
section: Envelope
---

<div class="sc-kicker">Envelope Encryption</div>

# Envelope Encryption: The Two-Key Architecture

<div class="sc-lead">DEK encrypts bulk data locally — KEK wraps DEKs inside KMS and never leaves.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="380" height="170" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
    <text x="230" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">DEK · Data Encryption Key</text>
    <text x="230" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Encrypts actual records / files</text>
    <text x="230" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Short-lived · used locally · then zeroed</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="380" height="170" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="690" y="85" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">KEK · Key Encryption Key</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Encrypts / wraps DEKs</text>
    <text x="690" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Lives only inside KMS / HSM</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Envelope encryption⁩ دو سطح کلید دارد. ⁨DEK⁩ یا ⁨Data Encryption Key⁩ داده‌ی حجیم را رمز می‌کند. ⁨KEK⁩ یا ⁨Key Encryption Key⁩ خودِ ⁨DEK⁩ها را بسته‌بندی می‌کند و فقط داخل مرز رمزنگاری ⁨KMS⁩ یا ⁨HSM⁩ می‌ماند—هرگز خارج نمی‌شود.

این الگو زیربنای مدیریت کلید مقیاس‌پذیر در معماری‌های ابری مدرن است. در اسلاید بعد مسیر نوشتن را قدم‌به‌قدم می‌بینیم؛ بعد مسیر خواندن.

</div>
-->

---
layout: default
class: sc
section: Write
---

<div class="sc-kicker">Write Path</div>

# Envelope Encryption: The Write Path

<div class="sc-lead">GenerateDataKey → encrypt locally → store ciphertext + wrapped DEK → zero memory.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="20" width="170" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="105" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · GenerateDataKey</text>
    <text x="105" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">App → KMS</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="200" :y1="55" :x2="235" :y2="55" color="#f4c14a" :width="2"/>
    <rect x="245" y="20" width="190" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="340" y="48" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">2 · Plain DEK</text>
    <text x="340" y="68" text-anchor="middle" fill="#fde68a" style="font-size:11px">+ wrapped DEK</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="445" :y1="55" :x2="480" :y2="55" color="#f4c14a" :width="2"/>
    <rect x="490" y="20" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="580" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">3 · Encrypt record</text>
    <text x="580" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">with plain DEK</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="680" :y1="55" :x2="715" :y2="55" color="#f4c14a" :width="2"/>
    <rect x="725" y="20" width="175" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="812" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">4 · Store CT</text>
    <text x="812" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:11px">+ wrapped DEK</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="200" y="140" width="520" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="460" y="180" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">5 · Zero / discard plaintext DEK from memory</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Never persist the unwrapped key next to the data</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر نوشتن را مرحله‌به‌مرحله ببینید. اپ ⁨GenerateDataKey⁩ را صدا می‌زند. ⁨KMS⁩ یک ⁨DEK plaintext⁩ و یک ⁨DEK⁩ بسته‌بندی‌شده با ⁨KEK⁩ برمی‌گرداند. اپ رکورد را با ⁨DEK plaintext⁩ رمز می‌کند، ⁨ciphertext⁩ و ⁨DEK⁩ بسته‌شده را با هم ذخیره می‌کند، و فوراً ⁨DEK plaintext⁩ را از حافظه صفر یا دور می‌اندازد.

اگر ⁨DEK⁩ باز کنار داده بماند، دوباره همان خطای هم‌مکانی کلید را مرتکب شده‌اید. حالا مسیر خواندن—جایی که ⁨KMS⁩ نقش ایست بازرسی مجوز را بازی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Read
---

<div class="sc-kicker">Read Path</div>

# Envelope Encryption: The Read Path

<div class="sc-lead">Fetch wrapped DEK → KMS policy check &amp; unwrap → decrypt → discard DEK.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="30" y="30" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="130" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · Fetch record</text>
    <text x="130" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">+ wrapped DEK</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="240" :y1="65" :x2="285" :y2="65" color="#f4c14a" :width="2"/>
    <rect x="295" y="30" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="395" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · Send wrap → KMS</text>
    <text x="395" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:10px">unwrap request</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="505" :y1="65" :x2="550" :y2="65" color="#f4c14a" :width="2"/>
    <rect x="560" y="20" width="330" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="725" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">3 · IAM / policy check</text>
    <text x="725" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Unwrap DEK if allowed</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="80" y="150" width="340" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="250" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">4 · Return plain DEK</text>
    <text x="250" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">to authorized workload only</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="480" y="150" width="380" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="670" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">5 · Decrypt payload · discard DEK</text>
    <text x="670" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Authorization checkpoint at every read</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسیر خواندن: اپ رکورد رمزشده و ⁨DEK⁩ بسته‌شده را می‌آورد، ⁨DEK⁩ را به ⁨KMS⁩ می‌فرستد، ⁨KMS⁩ سیاست ⁨IAM⁩ یا هویت ⁨workload⁩ را بررسی می‌کند و فقط در صورت مجوز، ⁨DEK⁩ را باز می‌کند و برمی‌گرداند. اپ داده را رمزگشایی می‌کند و دوباره ⁨DEK plaintext⁩ را دور می‌اندازد.

اینجا ⁨KMS⁩ فقط یک جعبه‌ی رمز نیست—یک ایست بازرسی مجوز برای هر عمل رمزگشایی است. اسلاید بعد دو دلیل اصلی پیروزی این الگو را خلاصه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Why
---

<div class="sc-kicker">Why It Wins</div>

# Why Envelope Encryption Wins

<div class="sc-lead">Bulk data stays local — governance stays centralized on the KEK.</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-chip teal" style="font-size:0.72rem">Network performance</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Bulk stays on host</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Only a small DEK (e.g. 256-bit) crosses the network to KMS — not gigabytes of records</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-chip gold" style="font-size:0.72rem">Centralized governance</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">KEK never leaves</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Access control and audit concentrate on KMS/HSM — one policy plane for unwrap rights</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چرا تقریباً همه‌ی فراهم‌کنندگان ابر و معماری‌های سازمانی ⁨envelope encryption⁩ را پذیرفته‌اند؟ اول عملکرد شبکه: داده‌ی حجیم روی میزبان می‌ماند و فقط یک ⁨DEK⁩ کوچک—مثلاً ۲۵۶ بیت—به ⁨KMS⁩ می‌رود. دوم حکمرانی متمرکز: ⁨KEK⁩ از مرز ⁨HSM⁩ خارج نمی‌شود و کنترل دسترسی و ممیزی روی یک صفحه‌ی سیاست جمع می‌شود.

بدون این الگو، یا باید همه‌ی داده را برای رمز به سرویس کلید بفرستید—که غیرعملی است—یا کلید اصلی را روی میزبان‌ها پخش کنید—که خطرناک است. حالا خودِ ⁨KMS⁩ و ⁨HSM⁩ را باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: KMS
---

<div class="sc-kicker">Key Services</div>

# Key Management Systems (KMS) &amp; HSMs

<div class="sc-lead">AWS KMS · GCP KMS · Azure Key Vault · HashiCorp Vault — HSM-backed boundaries.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="50" y="30" width="280" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="190" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">KMS</text>
    <text x="190" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Policy engine</text>
    <text x="190" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Generate / wrap / unwrap</text>
    <text x="190" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Workload identity auth</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="370" y="30" width="240" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="490" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">HSM boundary</text>
    <text x="490" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Tamper-resistant</text>
    <text x="490" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">KEK never exported</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="650" y="30" width="240" height="190" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2"/>
    <text x="770" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Audit log</text>
    <text x="770" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">CloudTrail · Vault</text>
    <text x="770" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Every decrypt request</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرویس‌های مدیریت کلید مثل ⁨AWS KMS⁩، ⁨Google Cloud KMS⁩، ⁨Azure Key Vault⁩ و ⁨HashiCorp Vault⁩ معمولاً روی ⁨HSM⁩ ساخته می‌شوند—مرز سخت‌افزاری مقاوم در برابر دستکاری که از استخراج ⁨KEK⁩ جلوگیری می‌کند.

سه قابلیت کلیدی: سیاست دسترسی ریزدانه‌ی ⁨IAM⁩، لاگ ممیزی تغییرناپذیر مثل ⁨CloudTrail⁩ یا لاگ ⁨Vault⁩ برای هر درخواست رمزگشایی، و احراز هویت ⁨workload⁩ با هویت سرویس—نقش ⁨IAM⁩ یا ⁨SPIFFE/SPIRE⁩—نه سکرت مشترک روی دیسک. حالا ببینیم دامنه‌ی کلید چقدر شعاع انفجار را عوض می‌کند.

</div>
-->

---
layout: default
class: sc
section: Scope
---

<div class="sc-kicker">Blast Radius</div>

# Key Blast Radius &amp; Scoping Strategies

<div class="sc-lead">Narrower keys limit damage when one credential or key is compromised.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:28%">Scope</th>
      <th style="width:36%">What it isolates</th>
      <th style="width:36%">Blast radius</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#fecaca">Global key</td>
      <td>Everything</td>
      <td style="color:#fecaca">Catastrophic · hard to rotate</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fde68a">Per-environment</td>
      <td>Dev · staging · prod</td>
      <td style="color:#fde68a">Env-bounded</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#bae6fd">Per-service</td>
      <td>Payments · profiles · analytics</td>
      <td style="color:#bae6fd">Service-bounded</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#99f6e4">Per-tenant</td>
      <td>Customer org · CMK</td>
      <td style="color:#99f6e4">Tenant-bounded · crypto-shred</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td style="color:#a7f3d0">Per-object / record</td>
      <td>Unique DEK via envelope</td>
      <td style="color:#a7f3d0">Smallest per object</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

یک کلید سراسری راه‌اندازی ساده‌ای دارد، ولی شعاع انفجار فاجعه‌بار است و چرخش امن عملاً غیرممکن می‌شود. جداسازی بر اساس محیط، ⁨dev⁩ و ⁨staging⁩ و ⁨prod⁩ را از هم جدا می‌کند. بر اساس سرویس، پرداخت را از پروفایل و آنالیتیکس جدا می‌کند.

برای ⁨B2B SaaS⁩ و ⁨Customer-Managed Keys⁩، ⁨KEK⁩ به‌ازای هر مستأجر ضروری است. و با ⁨envelope encryption⁩ می‌توانید برای هر ردیف یا فایل یک ⁨DEK⁩ یکتا داشته باشید—کوچک‌ترین شعاع انفجار. انتخاب دامنه، طراحی آگاهانه‌ی ریسک است نه یک تنظیم پیش‌فرض. بعد: چرخش کلید.

</div>
-->

---
layout: default
class: sc
section: Rotation
---

<div class="sc-kicker">Rotation</div>

# Key Rotation: Painless vs. Painful

<div class="sc-lead">Rotate KEKs by rewrapping DEKs — bulk row re-encryption is for compromise response.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="420" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="240" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Painless · KEK rotation</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Old KEK versions unwrap old DEKs</text>
    <text x="240" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">New KEK wraps new DEKs</text>
    <text x="240" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">No re-encrypt of billions of rows</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="410" height="190" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="685" y="70" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Painful · compromise</text>
    <text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Lazy re-encrypt on next R/W</text>
    <text x="685" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">or controlled bulk background jobs</text>
    <text x="685" y="175" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Version metadata is mandatory</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

با ⁨envelope encryption⁩ چرخش ⁨KEK⁩ دردناک نیست: نسخه‌ی قدیمی ⁨DEK⁩های موجود را باز می‌کند و نسخه‌ی جدید ⁨DEK⁩های تازه را می‌بندد—بدون رمز مجدد میلیاردها ردیف.

اگر کلید لو رفت، رمز مجدد تنبلانه در خواندن/نوشتن بعدی یا با جاب پس‌زمینه لازم است. متادیتای ⁨key ID⁩ و نسخه الزامی است. تا همه‌ی رکوردها دوباره رمز یا عمداً نابود نشده‌اند، نسخه‌ی قدیمی را حذف نکنید—از دست دادن کلید یعنی از دست دادن دائمی داده.

</div>
-->

---
layout: default
class: sc
section: Search
---

<div class="sc-kicker">Query Friction</div>

# The Challenge of Searching Encrypted Data

<div class="sc-lead">Randomized AEAD breaks WHERE equality, B-tree indexes, and sorting.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="50" y="40" width="360" height="160" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
    <text x="230" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Plaintext world</text>
    <text x="230" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-family="JetBrains Mono">WHERE email = ?</text>
    <text x="230" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Indexes · sorts · joins work</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="430" :y1="120" :x2="490" :y2="120" color="#fb7185" :width="2.5" flow/>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="510" y="40" width="370" height="160" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="695" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Randomized ciphertext</text>
    <text x="695" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Same email → different bytes</text>
    <text x="695" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Equality &amp; indexes break</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بزرگ‌ترین اصطکاک عملی رمز سطح اپلیکیشن همین است: رمز تصادفی ⁨AEAD⁩ برای یک ورودی یکسان، هر بار ⁨ciphertext⁩ متفاوت می‌سازد. در نتیجه ⁨WHERE email = ?⁩، ایندکس‌های ⁨B-tree⁩، و مرتب‌سازی روی آن ستون از کار می‌افتند.

دوگانه‌ی امنیتی در برابر قابلیت پرس‌وجو اینجا آشکار می‌شود. باید قبل از رمز کردن فیلد، الگوی پرس‌وجوی واقعی را بدانید. اسلاید بعد دو راه‌حل رایج را مقایسه می‌کند: رمز قطعی و ⁨blind index⁩.

</div>
-->

---
layout: default
class: sc
section: Blind
---

<div class="sc-kicker">Search Patterns</div>

# Solving Search: Deterministic Encryption vs. Blind Indexes

<div class="sc-lead">Blind index: HMAC of normalized plaintext in a separate indexed column.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="35" width="280" height="180" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="170" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Deterministic</text>
    <text x="170" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Same in → same CT</text>
    <text x="170" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Exact match OK</text>
    <text x="170" y="175" text-anchor="middle" fill="#fecaca" style="font-size:11px">Leaks equality · frequency</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="340" y="35" width="550" height="180" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="615" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Blind Index</text>
    <text x="615" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-family="JetBrains Mono">HMAC(normalized_email, lookup_key)</text>
    <text x="615" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Separate indexed column · distinct lookup key</text>
    <text x="615" y="180" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Payload stays randomized AEAD</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رمز قطعی همان ورودی را همیشه به همان ⁨ciphertext⁩ می‌برد؛ برای تطبیق دقیق کار می‌کند، ولی برابری و فراوانی را بین ردیف‌ها لو می‌دهد. ⁨Blind index⁩ رویکرد تمیزتری است: یک ستون جدا با ⁨HMAC⁩ یا هش کلیددار از متن نرمال‌شده—مثلاً ایمیل با حروف کوچک و بدون فاصله—با یک کلید جستجوی مجزا.

داده‌ی اصلی همچنان با ⁨AEAD⁩ تصادفی رمز می‌ماند؛ فقط ستون ایندکس برای ⁨lookup⁩ دقیق استفاده می‌شود. هر دو روش نشت اطلاعاتی دارند—باید آگاهانه انتخاب شوند. اسلاید بعد ماتریس قابلیت‌ها را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Tradeoffs
---

<div class="sc-kicker">Capability Matrix</div>

# Searchable Encryption Tradeoff Matrix

<div class="sc-lead">Decide required query patterns before encrypting a field at the application layer.</div>

<table class="sc-table mt-2" style="font-size:0.74rem">
  <thead>
    <tr>
      <th style="width:34%">Capability</th>
      <th style="width:33%">Status</th>
      <th style="width:33%">Guidance</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Exact lookup</td>
      <td style="color:#a7f3d0">Supported</td>
      <td>Deterministic or blind index</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Uniqueness checks</td>
      <td style="color:#a7f3d0">Supported</td>
      <td>Via equality on index token</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Range / sorting</td>
      <td style="color:#fecaca">Avoid / leaks order</td>
      <td>Order-preserving leaks heavily</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Prefix / substring</td>
      <td style="color:#fde68a">Complex · expensive</td>
      <td>Specialized schemes · more leakage</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td>Analytics</td>
      <td style="color:#bae6fd">Decrypt in secure pipeline</td>
      <td>Isolated jobs · not ad-hoc SQL</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

راهنمای مهندسی روشن است: قبل از انتخاب فیلد برای رمز سطح اپ، الگوی پرس‌وجو را مشخص کنید. تطبیق دقیق و یکتایی با رمز قطعی یا ⁨blind index⁩ پشتیبانی می‌شود. پرس‌وجوی بازه‌ای و مرتب‌سازی معمولاً باید اجتناب شوند چون ترتیب را لو می‌دهند.

جستجوی پیشوند و زیررشته پیچیده، گران، و نشت‌زا است. برای آنالیتیکس، داده را در خطوط ایزوله‌ی امن رمزگشایی کنید—نه با ⁨SQL⁩ آزاد روی پروداکشن. حالا به دامی می‌رسیم که خیلی تیم‌ها می‌افتند: تکثیر نسخه‌های داده.

</div>
-->

---
layout: default
class: sc
section: Copies
---

<div class="sc-kicker">Proliferation</div>

# Every Copy Counts: The Data Proliferation Trap

<div class="sc-lead">Attackers hunt the weakest copy — often a neglected backup or unredacted log.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="360" y="10" width="200" height="45" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399"/>
    <text x="460" y="38" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Primary DB</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="90" width="140" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="110" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Read replicas</text>
    <rect x="200" y="90" width="140" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="270" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Backups</text>
    <rect x="360" y="90" width="200" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">VM snapshots</text>
    <rect x="580" y="90" width="140" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="650" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Warehouse</text>
    <rect x="740" y="90" width="140" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="810" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Caches</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="160" y="175" width="600" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="460" y="208" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Unredacted app logs · APM traces · DLQs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قاعده‌ی «هر کپی مهم است»: داده تکثیر می‌شود—رپلیکا، بکاپ، اسنپ‌شات، انبار داده، کش ⁨Redis/Memcached⁩، لاگ، ⁨APM⁩، و ⁨dead-letter queue⁩.

مهاجم ضعیف‌ترین کپی را می‌زند؛ اغلب بکاپ فراموش‌شده یا لاگ بدون ⁨redaction⁩. در پروداکشن بکاپ را با کلید مدیریت‌شده رمز کنید، ⁨restore⁩ را محدود کنید، لاگ را پاک‌سازی کنید، و ⁨dev/staging⁩ را sanitize کنید. بعد: ⁨crypto-shredding⁩ برای حذف واقعی روی بکاپ‌های تغییرناپذیر.

</div>
-->

---
layout: default
class: sc
section: Shred
---

<div class="sc-kicker">Crypto-Shredding</div>

# Crypto-Shredding: Instant &amp; Permanent Deletion

<div class="sc-lead">Destroy Tenant A's KEK — every historical backup becomes unreadable at once.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="200" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="140" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Tenant A KEK</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">in KMS</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="80" :x2="330" :y2="80" color="#fb7185" :width="2.5" flow/>
    <text x="292" y="60" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">destroy</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="350" y="25" width="530" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="615" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Instant unreadability</text>
    <text x="615" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">March backup · June backup · cold archive</text>
    <text x="615" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Replication logs · object versions</text>
    <text x="615" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">GDPR erase · tenant offboarding</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حذف رکورد، کپی‌ها را در بکاپ تغییرناپذیر و آرشیو سرد باقی می‌گذارد. با ⁨KEK⁩ به‌ازای مستأجر، نابود کردن همان کلید همه‌ی تاریخچه را یک‌جا غیرقابل‌خواندن می‌کند—⁨crypto-shredding⁩.

برای ⁨GDPR⁩ و قطع همکاری مستأجر عالی است؛ ولی برگشت‌ناپذیر است و باید با تأیید ⁨break-glass⁩ کنترل شود. حالا ببینیم رمز در حالت سکون از چه چیزی محافظت نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Boundaries</div>

# What Encryption at Rest CANNOT Protect

<div class="sc-lead">It secures the storage medium when bypassed — not a live, authorized workload.</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Compromised app</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Server already has valid KMS decrypt IAM rights</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Stolen DB creds</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Queries run through the engine as a legitimate client</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Logic / SQLi</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">API bugs and injection exfiltrate via normal paths</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Does not replace authn · authz · least privilege · behavioral monitoring
</div>

<!--
<div dir="rtl" lang="fa">

رمزنگاری در حالت سکون از ذخیره‌ی ایستا محافظت می‌کند، نه از داده در حافظه‌ی فعال یا مسیر اجرای مجاز. در برابر سرور اپلیکیشن نفوذشده‌ای که حق ⁨decrypt⁩ در ⁨KMS⁩ دارد، اعتبارنامه‌ی دزدیده‌شده‌ی دیتابیس، باگ منطق ⁨API⁩، یا ⁨SQL injection⁩ از مسیر موتور، به‌تنهایی کافی نیست.

جایگزین احراز هویت، مجوزدهی، اصل حداقل دسترسی، و پایش رفتاری نیست—یک لایه‌ی دفاع در عمق است. اسلاید بعد اشتباهات کلاسیک پروداکشن را مرور می‌کند.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Anti-Patterns</div>

# Top Production Anti-Patterns &amp; Failures

<div class="sc-lead">Operational mistakes cause loss and breaches more often than broken ciphers.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.04s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">1 · Keys next to data</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Colocation kills the model</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">2 · Single universal key</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Unbounded blast radius</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">3 · Missing key versioning</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Rotation and recovery break</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">4 · Late query discovery</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Encrypt first · search later fails</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">5 · Plaintext in logs</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Weakest copy wins</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.24s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">6 · Accidental key destroy</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Permanent data loss</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

شش شکست کلاسیک: کلید کنار داده، یک کلید سراسری، نبود نسخه‌بندی کلید، کشف دیرهنگام نیاز به پرس‌وجو بعد از رمز کردن فیلد، ⁨plaintext⁩ در لاگ‌ها، و حذف تصادفی کلید که یعنی از دست رفتن دائمی داده.

در دنیای واقعی، خطای عملیاتی انسان خیلی بیشتر از شکستن الگوریتم باعث رخنه یا از دست رفتن داده می‌شود. اسلاید بعد همه‌ی تکنیک‌ها را در یک معماری مرجع ⁨B2B SaaS⁩ جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Design
---

<div class="sc-kicker">Reference Architecture</div>

# End-to-End System Design: Secure Multi-Tenant Architecture

<div class="sc-lead">Layer disk + TDE, isolate envs, field-encrypt tax IDs, per-tenant KEKs, blind index, audit.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="15" width="280" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="160" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · Disk + TDE baseline</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="320" y="15" width="280" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="48" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · Env key isolation</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="620" y="15" width="280" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="760" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">3 · Field encrypt tax IDs</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="90" width="430" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="235" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4 · Envelope · per-tenant KEKs in KMS</text>
    <text x="235" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Isolation + crypto-shredding</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="470" y="90" width="430" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="685" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">5 · Blind index on normalized tax IDs</text>
    <text x="685" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Support lookup without plaintext</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="20" y="185" width="430" height="60" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="235" y="221" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">6 · Workload-scoped decrypt · KMS audit</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="470" y="185" width="430" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="685" y="221" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">7 · Backup encrypt · restore ACL · log redaction</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معماری مرجع چندمستأجری: یک، رمز دیسک یا ⁨EBS/LUKS⁩ به‌علاوه‌ی ⁨TDE⁩ به‌عنوان پایه. دو، جداسازی محیط‌ها—⁨dev/stage/prod⁩ کلید مشترک ندارند. سه، رمز سطح اپ برای شناسه‌ی مالیاتی. چهار، ⁨envelope⁩ با ⁨KEK⁩ به‌ازای مستأجر برای ایزوله و ⁨crypto-shredding⁩. پنج، ⁨blind index⁩ برای پشتیبانی بدون ⁨plaintext⁩. شش، حق ⁨decrypt⁩ محدود به ⁨workload⁩ با ممیزی ⁨KMS⁩. هفت، رمز بکاپ، محدودیت ⁨restore⁩، و ⁨redaction⁩ لاگ. هماهنگی لایه‌هاست، نه یک ابزار جادویی.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Layered Storage Defense

<div class="sc-grid-2 mt-1" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">1 · Baseline disk / TDE</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Transparent protection for lost drives and stolen files</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">2 · App-level for crown jewels</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Field encryption against DBAs, dumps, and storage breach</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">3 · Envelope + KMS</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">DEK/KEK hierarchy · audit · scalable rotation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">4 · Guard every copy</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Backups · replicas · warehouse · logs · traces</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.65rem 0.85rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">Encryption at rest is one indispensable layer in defense-in-depth</div>
  <div class="sc-card-sub mt-1" style="font-size:0.78rem">Pair with transit security, identity, least privilege, and monitoring</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: رمز دیسک و ⁨TDE⁩ را به‌عنوان پایه‌ی ساده روشن کنید؛ جواهرات تاج را در سطح اپلیکیشن رمز کنید؛ با ⁨envelope encryption⁩ و ⁨KMS⁩ مقیاس و ممیزی بگیرید؛ و از هر کپی—بکاپ، رپلیکا، انبار، لاگ—مراقبت کنید.

رمزنگاری در حالت سکون یک لایه‌ی ضروری در دفاع چندلایه است، نه جایگزین هویت، مجوز، و پایش. ممنون که همراه بودید؛ اگر تجربه‌ی پیاده‌سازی ⁨KMS⁩ یا ⁨crypto-shredding⁩ در پروداکشن دارید، در نظرات بنویسید.

</div>
-->
