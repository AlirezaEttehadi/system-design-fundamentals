---
theme: default
title: Password Management
info: |
  Password Management: Defending against the inevitability of stolen databases —
  System Design Fundamentals, Session 157. A Persian-narrated educational video
  covering threat models, why encryption fails for login secrets, salted slow
  hashing (Argon2id, bcrypt, scrypt, PBKDF2), peppers, online vs offline attacks,
  NIST password policies, reset flows, legacy hash migration, and breach response.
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
  ogTitle: Password Management — Defending Stolen Databases
  ogDescription: Salts, Argon2id, peppers, online defenses, NIST policies, and reset flows
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 157</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Credential Security</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Password Management<br><span style="color:#f4c14a">Defending Against Stolen Databases</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Assume the database will leak — design so hashes stay useless
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="380" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="230" y="53" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Stolen user database</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="230" :y1="85" :x2="230" :y2="120" color="#f4c14a" :width="2" flow/>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="20" y="130" width="125" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="82" y="160" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Storage</text>
    <text x="82" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash · salt</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="167" y="130" width="125" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="230" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Algorithms</text>
    <text x="230" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Argon2id…</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="315" y="130" width="125" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="377" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Defense</text>
    <text x="377" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pepper · MFA</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="70" y="230" width="320" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="230" y="260" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Reset · migrate · breach response</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام. خوش اومدید به جلسه‌ی صد و پنجاه و هفتم ⁨System Design Fundamentals⁩. امروز ⁨Password Management⁩. دفاع در برابر یه واقعیت که تقریباً دیر یا زود میاد. لو رفتن دیتابیس کاربران.

روی اسلاید مسیر جلسه رو می‌بینید. اول مدل تهدید و ذخیره‌سازی. بعد الگوریتم‌های هش کند مثل ⁨Argon2id⁩. بعد دفاع لایه‌ای با ⁨pepper⁩ و ⁨MFA⁩. و آخرش بازیابی پسورد، مهاجرت هش‌های قدیمی، و پاسخ به نشت. فرض طراحی ما اینه که دیتابیس روزی دزدیده می‌شه. پس هش‌ها باید برای مهاجم بی‌فایده بمونن. تو حدود دوازده تا پانزده دقیقه‌ی بعد این لایه رو قدم‌به‌قدم می‌سازیم.

</div>
-->

---
layout: default
class: sc
section: Threat
---

<div class="sc-kicker">Threat Model</div>

# The Core Threat: Stolen Databases

<div class="sc-lead">Plaintext passwords turn one breach into account takeovers everywhere.</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">SQL injection</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Dump the users table through a vulnerable query</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Backup exposure</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Misconfigured bucket, lost drive, or shared dump</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Password reuse</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Same password unlocks email, bank, and other apps</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Storing plaintext is never acceptable — one leak cascades across the internet
</div>

<!--
<div dir="rtl" lang="fa">

مدل تهدید اصلی اینه. دیتابیس کاربران دزدیده می‌شه. مسیرها متنوع‌ان. ⁨SQL injection⁩، بکاپ روی ⁨bucket⁩ اشتباه، دیسک گم‌شده، یا دامپی که به اشتراک گذاشته شده. اگه پسوردها ⁨plaintext⁩ باشن، مهاجم بلافاصله وارد همه‌ی حساب‌ها می‌شه.

بدتر از اون، خیلی از کاربرها همون پسورد رو تو سرویس‌های خارجی هم استفاده می‌کنن. پس یه نشت داخلی به تسخیر حساب ایمیل، بانک، و اپ‌های دیگه هم سرایت می‌کنه. ذخیره‌ی متن واضح هیچ‌وقت قابل قبول نیست. سؤال بعدی: پس چرا فقط رمزنگاری برگشت‌پذیر هم کافی نیست؟

</div>
-->

---
layout: default
class: sc
section: Encrypt
---

<div class="sc-kicker">Why Not Encryption?</div>

# Why Not Encrypt Passwords?

<div class="sc-lead">Login only needs match verification — reversible crypto keeps a catastrophic key.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Reversible encryption</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Ciphertext + key → original password</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Key compromise = mass plaintext recovery</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Insiders with key access can decrypt at will</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">One-way verification</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Store a hash — never recover the password</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">Login checks: hash(candidate) == stored</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">No decrypt path means no mass recovery</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رمزنگاری برگشت‌پذیر برای پسورد ورود ایده‌ی بدیه. چون برای ورود فقط باید چک کنید مقدار ارسالی با ذخیره‌شده «یکی» هست. نیازی به برگردوندن متن اصلی نیست. اگه ⁨ciphertext⁩ و کلید رو نگه دارید، لو رفتن کلید یعنی بازیابی دسته‌جمعی همه‌ی پسوردها.

حتی بدون نفوذ خارجی، کارمندی که به کلید دسترسی داره می‌تونه پسوردها رو رمزگشایی کنه. مسیر درست، تأیید یک‌طرفه‌ست. هش رو ذخیره می‌کنید و موقع ورود فقط هشِ کاندید رو با مقدار ذخیره‌شده مقایسه می‌کنید. حالا رویکردهای ذخیره رو کنار هم می‌ذاریم.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Storage Spectrum</div>

# Storage Approaches Compared

<div class="sc-lead">From never-acceptable plaintext to dedicated password hashes.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:28%">Approach</th>
      <th style="width:36%">Verdict</th>
      <th style="width:36%">Why</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fecaca">Plaintext</td>
      <td>Never</td>
      <td>Immediate account takeover on leak</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fecaca">Encryption</td>
      <td>Avoid for login</td>
      <td>Reversible; key theft recovers all</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#fde68a">Fast hashes</td>
      <td>Insufficient</td>
      <td>SHA-256 / MD5 / SHA-1 crack offline at GPU speed</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0">Password hashes</td>
      <td>Required</td>
      <td>Argon2id · bcrypt · scrypt · PBKDF2</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

چهار سطح رو ببینید. ⁨Plaintext⁩ هیچ‌وقت. رمزنگاری برگشت‌پذیر برای ورود رو کنار بذارید. کلید، یه نقطه‌ی شکست واحد می‌سازه. هش‌های سریع مثل ⁨SHA-256⁩، ⁨MD5⁩ و ⁨SHA-1⁩ هم کافی نیستن. چون روی ⁨GPU⁩ با میلیاردها حدس در ثانیه شکسته می‌شن.

چیزی که لازمه، هش اختصاصی پسورده. ⁨Argon2id⁩، ⁨bcrypt⁩، ⁨scrypt⁩، یا تو محیط‌های ⁨FIPS⁩، ⁨PBKDF2⁩. اینا عمداً کند و قابل تنظیم‌ان. اسلاید بعد جریان ثبت‌نام و ورود با هش یک‌طرفه رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Flows
---

<div class="sc-kicker">One-Way Property</div>

# Signup and Verification Flows

<div class="sc-lead">Store only the hash — never the password. Compare on login.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="15" width="430" height="240" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2"/>
    <text x="235" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Signup</text>
    <text x="235" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">1 · TLS delivery</text>
    <text x="235" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">2 · Policy + blocklist check</text>
    <text x="235" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">3 · Slow hash with salt</text>
    <text x="235" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">4 · Store hash only</text>
    <text x="235" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Discard plaintext immediately</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="470" y="15" width="430" height="240" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="685" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Login</text>
    <text x="685" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">1 · Hash submitted password</text>
    <text x="685" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">2 · Compare to stored hash</text>
    <text x="685" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">3 · Evaluate MFA / sessions</text>
    <text x="685" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">4 · Issue session if match</text>
    <text x="685" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Still no plaintext recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خاصیت یک‌طرفه یعنی از هش نمی‌شه به پسورد برگشت. تو ثبت‌نام: پسورد روی ⁨TLS⁩ میاد، سیاست طول و ⁨blocklist⁩ چک می‌شه، با ⁨salt⁩ هش کند گرفته می‌شه، و فقط هش ذخیره می‌شه. متن واضح فوراً دور ریخته می‌شه.

تو ورود، پسورد ارسالی رو دوباره هش می‌کنید، با مقدار ذخیره‌شده مقایسه می‌کنید، بعد ⁨MFA⁩ و نشست رو ارزیابی می‌کنید. هیچ‌جا متن اصلی رو «باز» نمی‌کنید. حالا می‌فهمیم چرا هش سریع تو این مدل شکست می‌خوره.

</div>
-->

---
layout: default
class: sc
section: FastFail
---

<div class="sc-kicker">Offline Attack Problem</div>

# Why Fast Hashes Fail

<div class="sc-lead">SHA-256 / MD5 / SHA-1 optimize throughput — attackers abuse that offline.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Design goal</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">File integrity · checksums · high throughput</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Billions of hashes per second on modern GPUs</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Offline reality</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Stolen hashes leave the web tier entirely</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">No rate limits · no CAPTCHA · pure hardware race</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Web rate limits never touch an offline GPU cracker
</div>

<!--
<div dir="rtl" lang="fa">

⁨SHA-256⁩، ⁨MD5⁩ و ⁨SHA-1⁩ برای یکپارچگی فایل و توان عملیاتی بالا طراحی شدن. نه برای محافظت از پسورد. روی ⁨GPU⁩ مدرن می‌شه میلیاردها هش در ثانیه زد.

وقتی جدول هش دزدیده شد، حمله از لایه‌ی وب جدا می‌شه و آفلاین می‌مونه. ⁨rate limit⁩ و ⁨CAPTCHA⁩ دیگه معنا ندارن، و فقط سخت‌افزار مهاجم محدودیته. برای پسورد باید عمداً کند باشیم. قبل از کندی، یه مشکل دیگه هم هست. پسوردهای یکسان.

</div>
-->

---
layout: default
class: sc
section: Identical
---

<div class="sc-kicker">Determinism Risk</div>

# Identical Passwords and Lookup Tables

<div class="sc-lead">Same input → same hash. One crack unlocks every matching account.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="260" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="170" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">10,000 users</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">password = "password123"</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="320" :y1="75" :x2="390" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="400" y="30" width="220" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="510" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">One hash value</text>
    <text x="510" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">identical for all</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="640" :y1="75" :x2="700" :y2="75" color="#fb7185" :width="2" flow/>
    <rect x="710" y="30" width="170" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="795" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Crack once</text>
    <text x="795" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own 10,000</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="120" y="160" width="680" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc"/>
    <text x="460" y="190" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Precomputed lookup tables · rainbow tables</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reuse cracked work across dumps forever</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هش بدون ⁨salt⁩ قطعیه. یه ورودی همیشه یه خروجی می‌ده. اگه ده هزار نفر ⁨password123⁩ داشته باشن، همه یه هش یکسان دارن. مهاجم یه‌بار می‌شکنه و ده هزار حساب رو می‌گیره.

بدتر، می‌شه جداول ازپیش‌محاسبه‌شده یا ⁨rainbow table⁩ ساخت و همون کار رو روی هر دامپ بعدی دوباره استفاده کرد. راه‌حل کلاسیک همین‌جاست. ⁨salt⁩.

</div>
-->

---
layout: default
class: sc
section: Salt
---

<div class="sc-kicker">Salts</div>

# Salts: Defeating Identical Hashes

<div class="sc-lead">A salt is random, per-user, and non-secret — stored alongside the hash.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="130" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">password</text>
    <text x="130" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">+ unique salt</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="245" :y1="90" :x2="310" :y2="90" color="#f4c14a" :width="2" flow/>
    <rect x="320" y="40" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="430" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">slow hash</text>
    <text x="430" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">distinct per user</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="555" :y1="90" :x2="620" :y2="90" color="#34d399" :width="2" flow/>
    <rect x="630" y="40" width="260" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="760" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">store salt + hash</text>
    <text x="760" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">salt is not a secret</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Breaks table reuse · forces per-account attacks</text>
    <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Even identical passwords produce different hashes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨salt⁩ یه مقدار تصادفیه، به‌ازای هر کاربر. مخفی نیست و کنار هش ذخیره می‌شه. پسورد به‌همراه ⁨salt⁩ وارد تابع هش می‌شه. پس حتی پسوردهای یکسان هم هش‌های متفاوت می‌سازن.

جداول ازپیش‌محاسبه‌شده دیگه قابل استفاده‌ی دوباره روی کل دامپ نیستن. مهاجم باید برای هر حساب جداگانه حمله کنه. اسلاید بعد قواعد تولید ⁨salt⁩ رو جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: SaltRules
---

<div class="sc-kicker">Salt Generation</div>

# Rules for Salt Generation

<div class="sc-lead">Fresh randomness per password — never a shared global salt.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Do</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">New random salt for every password</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">New salt whenever the password changes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Let the hashing library generate and format it</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Don't</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Reuse one global salt for all users</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Derive salt from username or email alone</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Hand-roll encoding formats</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قانون ساده: برای هر پسورد، و هر بار که پسورد عوض می‌شه، یه ⁨salt⁩ تصادفی تازه بسازید. هیچ‌وقت یه ⁨salt⁩ سراسری برای همه استفاده نکنید. اون‌وقت جداول مشترک دوباره معنا پیدا می‌کنن.

تولید و قالب‌بندی رو به کتابخانه‌ی هش پسورد بسپارید. خودتون فرمت رو دست‌ساز نکنید و ⁨salt⁩ رو فقط از نام کاربری یا ایمیل درنیارید. حالا می‌ریم سراغ ویژگی دوم دفاع. کندی عمدی.

</div>
-->

---
layout: default
class: sc
section: Slow
---

<div class="sc-kicker">Work Factors</div>

# Slow Hashing and Tunable Cost

<div class="sc-lead">Target roughly 100–500 ms per hash — shift attacker economics.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="380" height="160" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="230" y="90" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Fast hash</text>
    <text x="230" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Billions of guesses / sec / GPU</text>
    <text x="230" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cheap offline dictionary attacks</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="380" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="690" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Slow password hash</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Single-digit guesses / sec / core</text>
    <text x="690" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">100–500 ms intentional delay</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هش کند یعنی عمداً صد تا پانصد میلی‌ثانیه برای هر محاسبه هزینه می‌کنید. برای کاربر عادی موقع ورود قابل تحمله. برای مهاجم آفلاین فاجعه‌ست. به‌جای میلیاردها حدس در ثانیه، روی هر هسته به چند حدس در ثانیه می‌رسه.

پارامتر هزینه قابل تنظیمه تا با قوی‌تر شدن سخت‌افزار، کار رو سخت‌تر نگه دارید. البته این کندی روی سرور خودتون هم بار می‌ذاره. اسلاید بعد درباره‌ی ظرفیت و ارتقای هش موقع وروده.

</div>
-->

---
layout: default
class: sc
section: Capacity
---

<div class="sc-kicker">Operations</div>

# Capacity Planning and Hash Upgrades

<div class="sc-lead">Budget CPU and memory at peak login — upgrade stale hashes on success.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Capacity planning</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Each login burns 100–500 ms of CPU / memory</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Size for peak concurrent authentications</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Memory-hard functions amplify RAM pressure</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Upgrade on login</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">After a successful verify, inspect cost params</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">If current policy is stronger, rehash and store</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Users upgrade without a forced reset</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو پیک ترافیک ورود، هر احراز هویت صد تا پانصد میلی‌ثانیه پردازنده مصرف می‌کنه. و برای الگوریتم‌های حافظه‌سخت، حافظه هم. باید ظرفیت رو برای همزمانی اوج طراحی کنید تا خودتون قربانی ⁨DoS⁩ نشید.

وقتی سیاست هزینه سخت‌تر شد، بعد از ورود موفق هش قدیمی رو با پارامترهای جدید دوباره بسازید و ذخیره کنید. کاربر مجبور به ریست اجباری نیست و پایگاه کم‌کم قوی‌تر می‌شه. حالا طبقه‌بندی الگوریتم‌ها.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">Algorithm Taxonomy</div>

# Password Hashing Algorithms

<div class="sc-lead">Choose by modernity, support, memory-hardness, and compliance needs.</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:22%">Algorithm</th>
      <th style="width:28%">Role</th>
      <th style="width:50%">Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#a7f3d0">Argon2id</td>
      <td>Modern recommendation</td>
      <td>Memory-hard; best default for new systems</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fde68a">bcrypt</td>
      <td>Legacy &amp; wide support</td>
      <td>Battle-tested; watch the 72-byte limit</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#bae6fd">scrypt</td>
      <td>Memory-hard fallback</td>
      <td>Strong when Argon2 unavailable</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#c7d2fe">PBKDF2-HMAC-SHA256</td>
      <td>FIPS compliance</td>
      <td>Not memory-hard; needs high iterations</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

چهار تا اسم اصلی. ⁨Argon2id⁩ توصیه‌ی مدرن و پیش‌فرض خوب برای سیستم‌های جدیده. ⁨bcrypt⁩ پشتیبانی گسترده و سابقه‌ی طولانی داره، ولی محدودیت ۷۲ بایت رو باید بدونید. ⁨scrypt⁩ جایگزین حافظه‌سخته وقتی ⁨Argon2⁩ در دسترس نیست.

⁨PBKDF2-HMAC-SHA256⁩ معمولاً برای انطباق ⁨FIPS⁩ میاد. حافظه‌سخت نیست و باید تعداد تکرار خیلی بالا تنظیم بشه. جزئیات ⁨Argon2id⁩ رو جدا می‌شکافیم.

</div>
-->

---
layout: default
class: sc
section: Argon2
---

<div class="sc-kicker">Argon2id</div>

# Argon2id: The Memory-Hard Standard

<div class="sc-lead">Large RAM per hash blunts GPU and ASIC parallelism.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Why memory-hard</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Attackers need lots of RAM per parallel guess</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">GPUs / ASICs lose their cheap parallelism edge</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Tune three knobs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Memory · iterations · parallelism</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Raise cost as hardware improves</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.22s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  OWASP baseline floor: 19 MiB · 2 iterations · parallelism 1
</div>

<!--
<div dir="rtl" lang="fa">

⁨Argon2id⁩ استاندارد حافظه‌سخت مدرنه. برای هر حدس، حافظه‌ی قابل توجهی لازم داره. پس ⁨GPU⁩ و ⁨ASIC⁩ که تو هش سریع موازی‌سازی ارزون دارن، اینجا گرون می‌شن.

سه تا پارامتر تنظیم می‌کنید. حافظه، تعداد تکرار، و درجه‌ی موازی‌سازی. کف پیشنهادی ⁨OWASP⁩ حداقل نوزده مبی‌بایت حافظه، دو تکرار، و موازی‌سازی یکه. کف، نه سقف. حالا نقاط قوت و ضعف ⁨bcrypt⁩.

</div>
-->

---
layout: default
class: sc
section: Bcrypt
---

<div class="sc-kicker">bcrypt</div>

# bcrypt: Strengths and the 72-Byte Boundary

<div class="sc-lead">Two decades of reliability — truncated input is the critical caveat.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Strengths</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Widely supported across languages and stacks</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Tunable cost · long production track record</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">72-byte truncation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Bytes beyond 72 are ignored</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Long passphrases may silently collide</div>
  </div>
</div>

<div class="sc-chips mt-3" style="gap:0.5rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.24s; font-size:0.78rem">Mitigation: reject &gt; 72 bytes</div>
  <div class="sc-chip gold sc-in" style="--d:.3s; font-size:0.78rem">Or keyed pre-HMAC, then bcrypt</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨bcrypt⁩ حدود دو دهه تو پروداکشن قابل اعتماد بوده و پشتیبانی گسترده‌ای داره. هزینه‌ش قابل تنظیمه. اما یه هشدار حیاتی داره. ورودی رو در مرز ۷۲ بایت قطع می‌کنه. بایت‌های بعدی نادیده گرفته می‌شن.

پس عبارت‌های عبور خیلی بلند ممکنه بی‌صدا با پیشوند کوتاه‌ترشون یکی بشن. کاهش ریسک: یا ورودی بلندتر از ۷۲ بایت رو رد کنید، یا قبل از ⁨bcrypt⁩ یه ⁨HMAC⁩ کلیددار بگیرید و بعد نتیجه رو هش کنید. بعدی: ⁨scrypt⁩ و ⁨PBKDF2⁩.

</div>
-->

---
layout: default
class: sc
section: ScryptPbkdf2
---

<div class="sc-kicker">Alternatives</div>

# scrypt and PBKDF2

<div class="sc-lead">Memory-hard fallback versus FIPS-friendly iterated HMAC.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">scrypt</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Memory-hard like Argon2 family</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Solid fallback when Argon2id is unavailable</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Still tune memory and CPU cost carefully</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">PBKDF2-HMAC-SHA256</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Common requirement in FIPS environments</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Not memory-hard — GPUs remain effective</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Compensate with very high iteration counts</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨scrypt⁩ هم حافظه‌سخته و وقتی ⁨Argon2id⁩ تو پشته‌ی تو نیست، جایگزین معقولیه. باز هم حافظه و هزینه رو درست تنظیم کنید.

⁨PBKDF2-HMAC-SHA256⁩ اغلب برای محیط‌های ⁨FIPS⁩ اجباری می‌شه. حافظه‌سخت نیست، پس ⁨GPU⁩ هنوز مؤثره. باید با تعداد تکرار خیلی بالا جبران کنید. فارغ از الگوریتم، قالب ذخیره‌ی هش مهمه.

</div>
-->

---
layout: default
class: sc
section: Encoding
---

<div class="sc-kicker">Modular Crypt Format</div>

# Self-Describing Hash Strings

<div class="sc-lead">Algorithm, cost, salt, and hash travel together — enabling seamless upgrades.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="50" width="150" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="105" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">$argon2id$</text>
    <text x="105" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">algorithm</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="200" y="50" width="170" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="285" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">v=19$m=…</text>
    <text x="285" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cost params</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="390" y="50" width="200" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="490" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">salt$</text>
    <text x="490" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">per-user salt</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="610" y="50" width="280" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="750" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">hash…</text>
    <text x="750" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">digest bytes</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">One string encodes everything needed to verify and rehash</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رشته‌های هش خودتوصیف‌گر، تو قالب ⁨modular crypt⁩، شناسه‌ی الگوریتم، پارامترهای هزینه، ⁨salt⁩، و خودِ هش رو تو یه رشته جمع می‌کنن. نمونه: پیشوند ⁨$argon2id$⁩ و بعد پارامترها و ⁨salt⁩ و خلاصه.

فایده‌ی عملی: کتابخانه موقع تأیید می‌دونه با چه پارامتری هش شده، و موقع ارتقا می‌تونه بدون ستون‌های اضافه تشخیص بده هش قدیمیه. لایه‌ی دفاعی بعدی بیرون از دیتابیسه. ⁨pepper⁩.

</div>
-->

---
layout: default
class: sc
section: Pepper
---

<div class="sc-kicker">Defense in Depth</div>

# Peppers: Secret Outside the Database

<div class="sc-lead">A pepper lives in a secrets manager or HSM — not in the users table.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="260" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="170" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Database dump</text>
    <text x="170" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">salts + hashes only</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="340" y="30" width="240" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Secrets manager / HSM</text>
    <text x="460" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">pepper stays here</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="30" width="260" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="750" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Apply patterns</text>
    <text x="750" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pre-hash HMAC</text>
    <text x="750" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or post-hash encrypt/HMAC</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="460" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Dump alone is not enough to verify guesses</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨pepper⁩ یه سکرت سراسریه که تو ⁨secrets manager⁩ یا ⁨HSM⁩ می‌مونه. نه کنار ردیف کاربر تو دیتابیس. حتی اگه دامپ کامل بره، بدون ⁨pepper⁩ حدس زدن آفلاین خیلی سخت‌تر می‌شه.

دو الگوی رایج: ⁨HMAC⁩ پیش از هش، یا رمزنگاری و ⁨HMAC⁩ روی هش ذخیره‌شده. این لایه‌ی دفاع در عمقه. ولی عملیاتی هزینه داره که اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: PepperTrade
---

<div class="sc-kicker">Pepper Trade-offs</div>

# Trade-offs of Using Peppers

<div class="sc-lead">Lost pepper means total login lockout — rotation is operationally hard.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Loss = lockout</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Without the pepper, no password verifies</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Entire user base cannot sign in</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Painful rotation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">You do not have user plaintext passwords</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Need dual-pepper verify or forced resets</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Treat the pepper like a root secret — back it up, restrict it, plan rotation
</div>

<!--
<div dir="rtl" lang="fa">

اگه ⁨pepper⁩ گم بشه، هیچ پسوردی دیگه تأیید نمی‌شه. یعنی قفل شدن کامل ورود برای همه‌ی کاربرها. این ریسک عملیاتی واقعیه و باید با پشتیبان‌گیری کنترل‌شده و دسترسی حداقلی مدیریت بشه.

چرخش هم سخته چون متن واضح پسوردها رو ندارید. معمولاً باید مدتی دو تا ⁨pepper⁩ رو تو تأیید پشتیبانی کنید، یا کاربرها رو به ریست وادار کنید. ⁨pepper⁩ مثل سکرت ریشه‌ست. حالا حمله‌ی آفلاین رو با آنلاین مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: AttackVectors
---

<div class="sc-kicker">Attack Vectors</div>

# Offline Attacks vs. Online Attacks

<div class="sc-lead">Different surfaces demand different defenses.</div>

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th style="width:22%">Dimension</th>
      <th style="width:39%">Offline</th>
      <th style="width:39%">Online</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td>Surface</td>
      <td style="color:#fecaca">Stolen hash dump</td>
      <td style="color:#fde68a">Live login endpoint</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td>Bound</td>
      <td>Attacker GPU / ASIC budget</td>
      <td>Your rate limits &amp; bot defenses</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>Primary defense</td>
      <td>Salt + slow hash + pepper</td>
      <td>Throttle · MFA · anomaly detection</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td>Bypasses web controls?</td>
      <td style="color:#fecaca">Yes</td>
      <td style="color:#a7f3d0">No — server still mediates</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

حمله‌ی آفلاین روی دامپ هشه. حدش بودجه‌ی ⁨GPU⁩ مهاجمه و دفاع اصلی ⁨salt⁩، هش کند، و ⁨pepper⁩. کنترل‌های لایه‌ی وب اونجا کار نمی‌کنن.

حمله‌ی آنلاین روی اندپوینت ورود زنده‌ست. سرور هنوز واسطه‌ست، پس ⁨rate limit⁩، ⁨MFA⁩ و تشخیص ناهنجاری معنا دارن. اسلاید بعد مشخصاً دفاع آنلاین و ⁨credential stuffing⁩ رو می‌شکافه.

</div>
-->

---
layout: default
class: sc
section: Online
---

<div class="sc-kicker">Online Defense</div>

# Defending Against Online Attacks

<div class="sc-lead">Throttle carefully — hard lockouts become denial-of-service weapons.</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Per-IP rate limits</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Slow distributed password spraying</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Per-account limits</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Stop focused guessing on one mailbox</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Exponential backoff</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Raise delay after repeated failures</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">MFA enforcement</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Password alone is not enough</div>
  </div>
</div>

<div class="sc-chip bad mt-2 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Hard account lockouts help attackers lock victims out on purpose
</div>

<!--
<div dir="rtl" lang="fa">

برای آنلاین: محدودیت نرخ به‌ازای ⁨IP⁩ جلوی ⁨password spraying⁩ رو می‌گیره. محدودیت به‌ازای حساب جلوی حدس متمرکز روی یه کاربر رو. ⁨exponential backoff⁩ بعد از شکست‌های پیاپی تأخیر رو بالا می‌بره، و ⁨MFA⁩ باعث می‌شه پسورد به‌تنهایی کافی نباشه.

قفل سخت حساب رو با احتیاط ببینید. مهاجم می‌تونه عمداً قربانی رو از حسابش بیرون نگه داره و این خودش ⁨denial-of-service⁩ هست. بعد از دفاع فنی، نوبت سیاست پسورد مدرنه.

</div>
-->

---
layout: default
class: sc
section: NIST
---

<div class="sc-kicker">NIST SP 800-63B</div>

# Modern Password Policies

<div class="sc-lead">Length and blocklists beat composition rituals and forced expiry.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Abandon</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Arbitrary character-class recipes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Mandatory 90-day password expiry</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Prioritize</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Length ≥ 15 · support ≥ 64 characters</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Allow passphrases and paste</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Block breached-password lists</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨NIST SP 800-63B⁩ از قوانین پیچیده‌ی ترکیب کاراکتر و انقضای اجباری نودروزه فاصله می‌گیره. اونا کاربرها رو به پسوردهای قابل پیش‌بینی و چرخش صوری سوق می‌دن.

اولویت با طوله. حداقل حدود پانزده کاراکتر، پشتیبانی تا شصت و چهار یا بیشتر، اجازه‌ی عبارت عبور و ⁨paste⁩ از مدیر پسورد، و رد کردن پسوردهای موجود تو ⁨blocklist⁩ نشت‌ها. حالا جریان ریست امن.

</div>
-->

---
layout: default
class: sc
section: Reset
---

<div class="sc-kicker">Password Reset</div>

# The Secure Password Reset Flow

<div class="sc-lead">Uniform responses and short-lived, single-use links.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="130" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Reset request</text>
    <text x="130" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">email submitted</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="245" :y1="85" :x2="300" :y2="85" color="#f4c14a" :width="2" flow/>
    <rect x="310" y="35" width="280" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="450" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Same response always</text>
    <text x="450" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">exists or not — no enumeration</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="605" :y1="85" :x2="660" :y2="85" color="#34d399" :width="2" flow/>
    <rect x="670" y="35" width="220" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="780" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Email link</text>
    <text x="780" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">≤ 1 hour · single-use</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="460" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Never reveal whether the account exists</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو درخواست ریست، پاسخ باید برای ایمیل موجود و ناموجود یکسان باشه تا مهاجم نتونه فهرست حساب‌ها رو ⁨enumerate⁩ کنه. اگه حساب باشه، لینک ریست فقط به همون ایمیل می‌ره.

لینک باید کوتاه‌عمر باشه. حداکثر حدود یک ساعت. و تک‌مصرف. استفاده‌ی دوباره یا انقضا باید اون رو بی‌اعتبار کنه. اسلاید بعد از خودِ توکن و نشست‌ها محافظت می‌کنه.

</div>
-->

---
layout: default
class: sc
section: ResetTokens
---

<div class="sc-kicker">Reset Hardening</div>

# Protecting Reset Tokens and Sessions

<div class="sc-lead">Hash tokens at rest, kill old sessions, and notify the user.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Hash tokens</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Store only a hash of the reset token</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">DB theft must not yield usable links</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Invalidate sessions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Password reset ends existing sessions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Stolen cookies die with the old password</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Notify the user</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Send a confirmation email</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Surface unexpected resets early</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

توکن ریست رو مثل پسورد رفتار کنید. فقط هشش رو ذخیره کنید تا دامپ دیتابیس لینک قابل استفاده نسازه. بعد از ریست موفق، همه‌ی نشست‌های قبلی رو باطل کنید تا کوکی دزدیده‌شده با پسورد قدیم زنده نمونه.

و به کاربر ایمیل اطلاع‌رسانی بفرستید تا ریست غیرمنتظره زود دیده بشه. حالا اگه هش‌های قدیمی ضعیف دارید، چطور مهاجرت می‌کنید؟

</div>
-->

---
layout: default
class: sc
section: Migrate
---

<div class="sc-kicker">Legacy Migration</div>

# Upgrade on Login vs. Wrapping

<div class="sc-lead">Inactive accounts never hit login — wrap weak hashes in a batch job.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Upgrade on login</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Rehash after successful authenticate</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Inactive users stay on weak hashes</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Wrap in batch</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">e.g. argon2id(md5(password))</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Immediate protection without plaintext</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Works for dormant accounts too</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ارتقای موقع ورود عالیه، ولی حساب‌های غیرفعال هیچ‌وقت وارد نمی‌شن و روی هش ضعیف می‌مونن. راه‌حل: ⁨wrapping⁩ دسته‌ای. مثلاً هش ⁨md5⁩ قدیمی رو داخل ⁨argon2id⁩ بپیچ. بدون دونستن پسورد کاربر.

شکل مفهومی: ⁨argon2id(md5(password))⁩. همین لایه‌ی بیرونی محافظت فوری می‌ده تا بعداً تو ورود موفق به هش مستقیم مدرن برسید. اسلاید بعد تأیید و پاک‌سازی رو کامل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: MigrateVerify
---

<div class="sc-kicker">Migration Cleanup</div>

# Legacy Verification and Cleanup

<div class="sc-lead">Two-step verify, mark the row format, then purge legacy material.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="260" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="170" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Verify path</text>
    <text x="170" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">argon2id.verify(</text>
    <text x="170" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">md5(password), stored)</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="330" y="30" width="260" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Mark format</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">row knows wrapped vs native</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="620" y="30" width="260" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="750" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Purge legacy</text>
    <text x="750" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">backups · exports · replicas</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="460" y="210" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Old weak digests must not linger in secondary copies</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تأیید دو مرحله‌ایه. اول ⁨md5⁩ از پسورد کاندید، بعد ⁨argon2id.verify⁩ روی مقدار ذخیره‌شده. ردیف باید قالب رو مشخص کنه. پیچیده‌شده یا بومی. تا مسیر تأیید اشتباه نره.

بعد از مهاجرت، هش‌های ضعیف قدیمی رو از بکاپ‌ها، خروجی‌ها و رپلیکاها هم پاک کنید. وگرنه مهاجم از کپی ثانویه همون ⁨md5⁩ رو می‌گیره. اسلاید پایانی: پروتکل نشت و جمع‌بندی معماری.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Breach Response &amp; Recap</div>

# When Hashes Leak — and Closing Principles

<div class="sc-lead">Force resets, kill sessions, notify, audit pepper/MFA, raise work factors.</div>

<div class="sc-grid-2 mt-1" style="gap:0.45rem">
  <div class="sc-card bad sc-in" style="--d:.04s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#fecaca">Force password resets</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#fecaca">Invalidate sessions &amp; tokens</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#fde68a">Notify affected users</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#bae6fd">Audit pepper / MFA exposure</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#a7f3d0">Raise hashing work factors</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.85rem; color:#c7d2fe">Salt · slow hash · layered defense</div>
  </div>
</div>

<div class="sc-chip gold mt-2 sc-in" style="--d:.22s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Design for the dump you hope never happens — make stolen hashes expensive and incomplete
</div>

<!--
<div dir="rtl" lang="fa">

اگه نشت رخ داد: ریست اجباری پسورد، ابطال نشست‌ها و توکن‌ها، اطلاع به کاربرها، ممیزی اینکه ⁨pepper⁩ یا ⁨MFA⁩ هم درگیر شده یا نه، و بالا بردن ⁨work factor⁩ هش. خون‌ریزی رو بند بیارید، بعد سخت‌تر کنید.

جمع‌بندی معماری: پسورد رو رمزنگاری برگشت‌پذیر نکنید. ⁨salt⁩ تصادفی، هش کند مثل ⁨Argon2id⁩، در صورت نیاز ⁨pepper⁩ بیرون دیتابیس، دفاع آنلاین با محدودیت نرخ و ⁨MFA⁩، سیاست طول‌محور ⁨NIST⁩، ریست امن، و مهاجرت هش‌های قدیمی. فرض کنید دامپ روزی میاد. طوری بسازید که برای مهاجم گرون و ناقص باشه. ممنون که همراه بودید.

</div>
-->
