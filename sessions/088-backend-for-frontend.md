---
theme: default
title: Backend for Frontend
info: |
  Backend for Frontend (BFF) — System Design Fundamentals, Session 88.
  A Persian-narrated educational video covering different client needs,
  the BFF pattern and request flow, response shaping, orchestration,
  partial failures, ownership, API Gateway comparison, service count,
  business-logic boundaries, duplication, costs, GraphQL, implementation
  options, and when to adopt BFFs.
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
  ogTitle: Backend for Frontend
  ogDescription: A backend shaped for each client experience
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 44%">
<div class="sc-kicker">System Design Fundamentals · Session 88</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Backend for<br><span style="color:#99f6e4">Frontend</span> <span style="color:#93a6bd; font-size:1.6rem">(BFF)</span></h1>
<div class="mt-4 text-xl muted leading-snug">A backend shaped for each<br>client experience</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 500 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="55" :y="55" :scale="0.48" label="Web" :labelSize="12" />
    <ScGlyph kind="user" :x="55" :y="155" :scale="0.48" label="Mobile" :labelSize="12" />
    <ScGlyph kind="user" :x="55" :y="255" :scale="0.48" label="TV" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="55" :y1="55" :x2="175" :y2="55" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <ScArrow :x1="55" :y1="155" :x2="175" :y2="155" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <ScArrow :x1="55" :y1="255" :x2="175" :y2="255" color="#7dd3fc" :width="1.8" :gap1="22" :gap2="6" />
    <rect x="180" y="25" width="110" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="235" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web BFF</text>
    <rect x="180" y="125" width="110" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="235" y="158" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Mobile BFF</text>
    <rect x="180" y="225" width="110" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="235" y="258" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">TV BFF</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="290" :y1="55" :x2="380" :y2="100" color="#a5b4fc" :width="1.6" :gap1="4" :gap2="20" />
    <ScArrow :x1="290" :y1="155" :x2="380" :y2="155" color="#a5b4fc" :width="1.6" :gap1="4" :gap2="20" />
    <ScArrow :x1="290" :y1="255" :x2="380" :y2="210" color="#a5b4fc" :width="1.6" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="420" :y="90" :scale="0.4" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="440" :y="155" :scale="0.4" label="Catalog" :labelSize="11" />
    <ScGlyph kind="app" :x="420" :y="220" :scale="0.4" label="History" :labelSize="11" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی هشتاد و هشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوی ⁨Backend for Frontend⁩ یا همان ⁨BFF⁩ است: یک لایه‌ی بک‌اند که مخصوص هر تجربه‌ی کلاینت شکل گرفته است.

سؤال مرکزی این است: اگر همه‌ی کلاینت‌ها می‌توانند به یک ⁨API⁩ مشترک زنگ بزنند، چرا باید برای وب، موبایل، یا تلویزیون لایه‌ی بک‌اند جدا بسازیم؟

در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم نیازهای کلاینت‌ها چگونه فرق می‌کند، جریان درخواست در ⁨BFF⁩ چگونه است، مسئولیت‌ها و مالکیت تیم‌ها کجاست، هزینه‌ها و جایگزین‌ها چه می‌گویند، و کی این الگو واقعاً کمک می‌کند. بیایید از تفاوت کلاینت‌ها شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Clients
---

<div class="sc-kicker">Different Clients</div>

# Different Clients, Different Needs

<div class="sc-lead"><b>Web · Mobile · TV</b> — same backends, different screens and networks</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="70" :scale="0.5" label="Web" :labelSize="12" />
    <ScGlyph kind="user" :x="90" :y="150" :scale="0.5" label="iOS" :labelSize="12" />
    <ScGlyph kind="user" :x="90" :y="230" :scale="0.5" label="Android" :labelSize="12" />
    <ScGlyph kind="user" :x="200" :y="150" :scale="0.5" label="Smart TV" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="90" :y1="70" :x2="380" :y2="150" color="#7dd3fc" :width="1.7" :gap1="22" :gap2="8" />
    <ScArrow :x1="90" :y1="150" :x2="380" :y2="150" color="#7dd3fc" :width="1.7" :gap1="22" :gap2="8" />
    <ScArrow :x1="90" :y1="230" :x2="380" :y2="150" color="#7dd3fc" :width="1.7" :gap1="22" :gap2="8" />
    <ScArrow :x1="200" :y1="150" :x2="380" :y2="150" color="#7dd3fc" :width="1.7" :gap1="22" :gap2="8" />
    <rect x="385" y="105" width="170" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="470" y="145" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">General-purpose</text>
    <text x="470" y="170" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">API</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="620" y="40" width="260" height="70" rx="12" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="750" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web · Rich detail</text>
    <text x="750" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">large screens, wired or Wi-Fi</text>
    <rect x="620" y="125" width="260" height="70" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="750" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Mobile · Small responses</text>
    <text x="750" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">limited bandwidth, battery</text>
    <rect x="620" y="210" width="260" height="70" rx="12" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="750" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">TV · Large thumbnails</text>
    <text x="750" y="265" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lean-back, remote navigation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک ⁨API⁩ عمومی را تصور کنید که وب، ⁨iOS⁩، ⁨Android⁩ و تلویزیون هوشمند همگی به آن وصل‌اند. سرویس‌های پشت صحنه ممکن است یکی باشند، اما نیازهای هر کلاینت فرق می‌کند.

وب معمولاً صفحه‌ی بزرگ دارد و جزئیات غنی می‌خواهد. موبایل روی شبکه‌ی محدودتر کار می‌کند و پاسخ‌های کوچک‌تر برایش مهم است. تلویزیون تعامل دیگری دارد و اغلب تصاویر بزرگ‌تر و چیدمان متفاوتی می‌خواهد.

پس حتی وقتی بک‌اند مشترک است، اندازه‌ی صفحه، شرایط شبکه، و سبک تعامل باعث می‌شود هر کلاینت داده‌ی متفاوتی بخواهد. در اسلاید بعد می‌بینیم این تفاوت‌ها روی یک ⁨API⁩ مشترک چه فشاری می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Strain
---

<div class="sc-kicker">Shared API Strain</div>

# The Shared API Starts to Strain

<div class="sc-lead"><b>Over-fetching</b> · <b>Under-fetching</b> · <b>Release schedules</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="280" height="120" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="160" y="50" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Over-fetching</text>
    <ScGlyph kind="user" :x="70" :y="100" :scale="0.4" label="Mobile" :labelSize="11" />
    <text x="180" y="95" fill="#fecaca" style="font-size:12px">fields the screen</text>
    <text x="180" y="115" fill="#fecaca" style="font-size:12px">never shows</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="320" y="20" width="280" height="120" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="460" y="50" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Under-fetching</text>
    <text x="460" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Profile</text>
    <text x="460" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Recommendations</text>
    <text x="460" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Watch history</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="620" y="20" width="280" height="120" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="760" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Release schedules</text>
    <text x="700" y="85" fill="#93a6bd" style="font-size:12px">Web</text>
    <line x1="740" y1="80" x2="870" y2="80" stroke="#5eead4" stroke-width="3" stroke-linecap="round" />
    <text x="700" y="115" fill="#93a6bd" style="font-size:12px">Mobile</text>
    <line x1="740" y1="110" x2="820" y2="110" stroke="#7dd3fc" stroke-width="3" stroke-linecap="round" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="120" y="175" width="680" height="95" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Coordination bottleneck · Support the oldest slow-updating client</text>
    <text x="460" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:13px">App-store review and slow upgrades raise the compatibility burden</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه فشار رایج روی یک ⁨API⁩ مشترک دیده می‌شود. اول، ⁨over-fetching⁩: کلاینت فیلدهایی می‌گیرد که برای آن صفحه لازم نیست—مثلاً موبایل حجم اضافه دانلود می‌کند. دوم، ⁨under-fetching⁩: برای ساخت یک صفحه باید چند تماس جدا به سرویس‌های پروفایل، پیشنهادها و تاریخچه‌ی تماشا بزند.

سوم، برنامه‌ی انتشار متفاوت است. وب معمولاً سریع‌تر به‌روز می‌شود؛ موبایل ممکن است از ⁨app-store review⁩ و ارتقای کند کاربران عقب بماند. در نتیجه ⁨API⁩ مشترک باید قدیمی‌ترین نسخه‌ی کندترین کلاینت را هم نگه دارد و هماهنگی بین تیم‌های کلاینت به گلوگاه تبدیل می‌شود.

این‌ها همان دلایلی‌اند که لایه‌ی اختصاصی هر تجربه‌ی کاربری جذاب می‌شود. اسلاید بعد خود الگوی ⁨BFF⁩ را تعریف می‌کند.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a BFF?

<div class="sc-lead"><b>One BFF per user experience</b> · Client-specific API · Shared core services</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="55" :scale="0.45" label="Web App" :labelSize="11" />
    <ScGlyph kind="user" :x="50" :y="150" :scale="0.4" label="iOS" :labelSize="11" />
    <ScGlyph kind="user" :x="110" :y="150" :scale="0.4" label="Android" :labelSize="11" />
    <ScGlyph kind="user" :x="70" :y="250" :scale="0.45" label="Smart TV" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="70" :y1="55" :x2="250" :y2="55" color="#7dd3fc" :width="1.7" :gap1="20" :gap2="6" />
    <ScArrow :x1="80" :y1="150" :x2="250" :y2="150" color="#7dd3fc" :width="1.7" :gap1="20" :gap2="6" />
    <ScArrow :x1="70" :y1="250" :x2="250" :y2="250" color="#7dd3fc" :width="1.7" :gap1="20" :gap2="6" />
    <rect x="255" y="25" width="130" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web BFF</text>
    <rect x="255" y="120" width="130" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="153" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Mobile BFF</text>
    <rect x="255" y="220" width="130" height="55" rx="12" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="253" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">TV BFF</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="385" :y1="55" :x2="520" :y2="80" color="#a5b4fc" :width="1.5" :gap1="4" :gap2="18" />
    <ScArrow :x1="385" :y1="150" :x2="520" :y2="150" color="#a5b4fc" :width="1.5" :gap1="4" :gap2="18" />
    <ScArrow :x1="385" :y1="250" :x2="520" :y2="220" color="#a5b4fc" :width="1.5" :gap1="4" :gap2="18" />
    <rect x="530" y="30" width="360" height="240" rx="16" fill="rgba(165,180,252,0.06)" stroke="#a5b4fc" stroke-dasharray="6 4" />
    <text x="710" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Shared core services</text>
    <ScGlyph kind="app" :x="600" :y="110" :scale="0.4" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="720" :y="110" :scale="0.4" label="Catalog" :labelSize="11" />
    <ScGlyph kind="app" :x="600" :y="200" :scale="0.4" label="Recommend" :labelSize="11" />
    <ScGlyph kind="app" :x="740" :y="200" :scale="0.4" label="Watch History" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Backend for Frontend⁩ یعنی برای هر نوع تجربه‌ی کاربری یک لایه‌ی بک‌اند اختصاصی بسازید. هر ⁨BFF⁩ یک ⁨API⁩ مناسب همان کلاینت را در اختیارش می‌گذارد، در حالی که میکروسرویس‌های زیرین می‌توانند مشترک بمانند.

در این شکل، اپ وب به ⁨Web BFF⁩ وصل است؛ ⁨iOS⁩ و ⁨Android⁩ می‌توانند یک ⁨Mobile BFF⁩ داشته باشند؛ تلویزیون هوشمند هم ⁨TV BFF⁩ خودش را دارد. همه‌ی این‌ها به سرویس‌های مشترک کاربر، کاتالوگ، پیشنهاد و تاریخچه‌ی تماشا زنگ می‌زنند.

لایه‌ی روبه‌روی کلاینت عوض می‌شود؛ هسته‌ی دامنه می‌تواند ثابت بماند. این الگو بعد از اینکه مهندسان ⁨SoundCloud⁩ استفاده از آن را برای اپ‌های وب و موبایل توصیف کردند، بیشتر شناخته شد. حالا یک درخواست واقعی صفحه‌ی اصلی موبایل را دنبال می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Flow
---

<div class="sc-kicker">Request Flow</div>

# A Mobile Home-Screen Request

<div class="sc-lead"><b>One request from the app</b> · Parallel calls inside the data center · One compact response</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="150" :scale="0.55" label="Mobile app" :labelSize="12" />
    <ScArrow :x1="70" :y1="150" :x2="220" :y2="150" color="#7dd3fc" :width="2.1" :gap1="24" :gap2="6" label="/home" :lx="10" :ly="-16" labelColor="#bae6fd" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="225" y="100" width="150" height="100" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="300" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Mobile BFF</text>
    <text x="300" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">select &amp; combine</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="375" :y1="130" :x2="520" :y2="55" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="20" />
    <ScArrow :x1="375" :y1="150" :x2="540" :y2="150" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="20" />
    <ScArrow :x1="375" :y1="170" :x2="520" :y2="245" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="20" />
    <text x="450" y="85" fill="#fde68a" style="font-size:11px" font-weight="700">parallel</text>
    <ScGlyph kind="app" :x="560" :y="50" :scale="0.42" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="580" :y="150" :scale="0.42" label="Recommend" :labelSize="11" />
    <ScGlyph kind="app" :x="560" :y="250" :scale="0.42" label="Watch History" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="680" y="105" width="210" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="785" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Compact mobile</text>
    <text x="785" y="170" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">response</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

صفحه‌ی اصلی موبایل را در نظر بگیرید. اپ فقط یک درخواست به مسیر ⁨/home⁩ می‌فرستد. ⁨Mobile BFF⁩ داخل مرکز داده، تماس‌های مستقل به سرویس کاربر، پیشنهاد و تاریخچه‌ی تماشا را به‌صورت موازی می‌زند، فیلدهای مناسب موبایل را انتخاب می‌کند و آن‌ها را در یک پاسخ فشرده ترکیب می‌کند.

هماهنگی که قبلاً روی دستگاه کلاینت و روی شبکه‌ی عمومی بود، حالا به سمت سرور منتقل شده است. چند رفت‌وبرگشت گران روی موبایل، جای خود را به یک تماس کلاینت و چند تماس سریع داخلی می‌دهد.

این همان ایده‌ی مرکزی جریان درخواست در ⁨BFF⁩ است. در اسلاید بعد می‌بینیم چگونه شکل پاسخ برای هر کلاینت تنظیم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Shaping
---

<div class="sc-kicker">Response Shaping</div>

# Shape Responses for Each Client

<div class="sc-lead">Same Catalog result · Different presentation fields</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="140" :scale="0.55" label="Catalog" :labelSize="12" />
    <ScArrow :x1="100" :y1="140" :x2="250" :y2="140" color="#a5b4fc" :width="2" :gap1="22" :gap2="8" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="255" y="40" width="200" height="80" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="355" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web BFF</text>
    <text x="355" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">richer detail</text>
    <rect x="255" y="140" width="200" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="355" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Mobile BFF</text>
    <text x="355" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">essential fields</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="255" y="240" width="200" height="45" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="355" y="268" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">TV BFF · higher-res images</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="520" y="40" width="360" height="80" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="700" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Web: richer detail</text>
    <text x="700" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">synopsis, cast, related metadata</text>
    <rect x="520" y="140" width="360" height="80" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="700" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Mobile: essential fields</text>
    <text x="700" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">title, poster, progress</text>
    <rect x="520" y="240" width="360" height="45" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="700" y="268" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">7,200 seconds → 2h</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک نتیجه‌ی سرویس کاتالوگ می‌تواند برای سه کلاینت سه شکل متفاوت بگیرد. وب جزئیات غنی‌تر می‌خواهد؛ موبایل فقط فیلدهای ضروری را می‌گیرد؛ تلویزیون ممکن است تصاویر با وضوح بالاتر بخواهد.

⁨BFF⁩ می‌تواند فیلدها را انتخاب کند و حتی قالب نمایش را تنظیم کند—مثلاً ⁨۷٬۲۰۰⁩ ثانیه را به ⁨۲h⁩ تبدیل کند. این منطق ارائه است، نه منطق اصلی کسب‌وکار.

نکته‌ی مهم: سرویس‌های پایین‌دستی لازم نیست صفحه‌ها و چیدمان‌های هر کلاینت را بشناسند. شکل‌دهی پاسخ در لایه‌ی ⁨BFF⁩ می‌ماند. بعداً می‌بینیم هماهنگی تماس‌های وابسته چگونه کار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Orchestration
---

<div class="sc-kicker">Orchestration</div>

# Orchestrate Dependent Calls

<div class="sc-lead"><b>Call order follows data dependency</b> — sequential when one result feeds the next</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="70" :y="150" :scale="0.5" label="Web app" :labelSize="12" />
    <ScArrow :x1="70" :y1="150" :x2="200" :y2="150" color="#7dd3fc" :width="2" :gap1="22" :gap2="6" />
    <rect x="205" y="105" width="140" height="90" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="275" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web BFF</text>
    <text x="275" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">orchestrates</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="345" :y1="130" :x2="480" :y2="70" color="#a5b4fc" :width="1.9" :gap1="4" :gap2="20" label="1" :lx="20" :ly="-14" labelColor="#fde68a" :labelSize="14" />
    <ScGlyph kind="app" :x="520" :y="60" :scale="0.48" label="Catalog" :labelSize="12" />
    <text x="620" y="65" fill="#93a6bd" style="font-size:12px">genre</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="520" :y1="90" :x2="520" :y2="180" color="#f4c14a" :width="1.9" :gap1="22" :gap2="22" />
    <ScArrow :x1="480" :y1="210" :x2="345" :y2="170" color="#a5b4fc" :width="1.9" :gap1="20" :gap2="4" label="2" :lx="-10" :ly="16" labelColor="#fde68a" :labelSize="14" />
    <ScGlyph kind="app" :x="520" :y="220" :scale="0.48" label="Recommend" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="680" y="110" width="210" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="785" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">“More like this”</text>
    <text x="785" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">page section</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

همه‌ی تماس‌ها موازی نیستند. گاهی نتیجه‌ی یک سرویس برای زدن تماس بعدی لازم است. مثلاً ⁨Web BFF⁩ اول از کاتالوگ ژانر فیلم را می‌گیرد، بعد با همان ژانر به سرویس پیشنهاد زنگ می‌زند تا بخش «مشابه این» را بسازد.

این ⁨orchestration⁩ ترتیبی با تجمیع موازی فرق دارد: ترتیب از وابستگی داده می‌آید. اگر همین جریان را در کلاینت‌های ⁨Swift⁩، ⁨Kotlin⁩ و ⁨JavaScript⁩ جداگانه پیاده کنید، منطق تماس تکراری و شکننده‌ای پخش می‌شود.

⁨BFF⁩ این توالی را یک‌جا نگه می‌دارد تا کلاینت‌ها دوباره آن را اختراع نکنند. اسلاید بعد به شکست جزئی و پاسخ‌های جایگزین می‌پردازد.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Partial Failure</div>

# Handle Partial Failure

<div class="sc-lead"><b>Required: Profile</b> · Optional: Continue watching · Fallback: Popular movies</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="250" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="180" y="65" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Home screen</text>
    <rect x="65" y="90" width="230" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="180" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Profile · required ✓</text>
    <rect x="65" y="155" width="230" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="180" y="187" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Watch history · ok ✓</text>
    <rect x="65" y="220" width="230" height="40" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-dasharray="5 4" />
    <text x="180" y="246" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Recommendations ✕</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="320" :y1="150" :x2="420" :y2="150" color="#5eead4" :width="2" :gap1="4" :gap2="6" />
    <rect x="425" y="90" width="180" height="120" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="515" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Mobile BFF</text>
    <text x="515" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">timeouts</text>
    <text x="515" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">&amp; fallbacks</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="660" y="50" width="220" height="70" rx="12" fill="rgba(52,211,153,0.10)" stroke="#34d399" />
    <text x="770" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Return profile</text>
    <text x="770" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">&amp; watch history</text>
    <rect x="660" y="145" width="220" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Fallback section</text>
    <text x="770" y="197" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Popular movies</text>
    <rect x="660" y="235" width="220" height="45" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="770" y="263" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Decide required vs optional early</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی یکی از سرویس‌های پایین‌دستی کند یا خراب شود، ⁨BFF⁩ نباید لزوماً کل صفحه را از کار بیندازد. تیم‌ها باید از قبل تصمیم بگیرند کدام بخش‌ها ضروری‌اند و کدام‌ها اختیاری.

در این مثال، پروفایل ضروری است و تاریخچه‌ی تماشا هم برگشته؛ اما پیشنهادها در دسترس نیست. ⁨BFF⁩ با ⁨timeout⁩ مناسب، پروفایل و تاریخچه را برمی‌گرداند و برای پیشنهادها یک جایگزین مناسب کلاینت—مثل فیلم‌های محبوب—می‌گذارد.

رفتار شکست باید با تجربه‌ی همان کلاینت هماهنگ باشد؛ قانون جدید اختراع نمی‌کنیم، فقط از قبل مشخص می‌کنیم چه چیزی لازم است و چه چیزی قابل جایگزینی. حالا به مالکیت تیمی می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Ownership
---

<div class="sc-kicker">Ownership</div>

# Team Ownership

<div class="sc-lead"><b>Client team owns client-specific behavior</b> · Platform can provide shared foundations</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="200" height="240" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="130" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web team</text>
    <rect x="55" y="90" width="150" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="130" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Web BFF</text>
    <text x="130" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">owns endpoints</text>
    <text x="130" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:12px">&amp; shaping</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="250" y="30" width="200" height="240" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="350" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Mobile team</text>
    <rect x="275" y="90" width="150" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="350" y="123" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Mobile BFF</text>
    <text x="350" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">evolves API</text>
    <text x="350" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:12px">independently</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="470" y="30" width="200" height="240" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="570" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">TV team</text>
    <rect x="495" y="90" width="150" height="55" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="570" y="123" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">TV BFF</text>
    <text x="570" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">operates a</text>
    <text x="570" y="202" text-anchor="middle" fill="#93a6bd" style="font-size:12px">production service</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="700" y="60" width="190" height="180" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="795" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Platform team</text>
    <text x="795" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">templates</text>
    <text x="795" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">logging</text>
    <text x="795" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">middleware</text>
    <text x="795" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:11px">not all BFF behavior</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معمولاً تیم همان تجربه‌ی کلاینت، مالک ⁨BFF⁩ مربوط به خودش است. تیم وب مالک ⁨Web BFF⁩ است، تیم موبایل مالک ⁨Mobile BFF⁩، و تیم تلویزیون مالک ⁨TV BFF⁩. این کار به تیم‌ها اجازه می‌دهد ⁨API⁩ خودشان را مستقل‌تر تکامل دهند و هماهنگی را کم کنند.

اما مالکیت یعنی عملیات تولید هم: استقرار، پایش، و پاسخ به حادثه. تیم پلتفرم می‌تواند قالب استقرار، لاگ، و میان‌افزار مشترک بدهد—بدون اینکه رفتار همه‌ی ⁨BFF⁩ها را مرکزگرا کند.

اگر همه‌ی رفتار ⁨BFF⁩ دوباره زیر مالکیت مرکزی برود، همان گلوگاه هماهنگی اول برمی‌گردد. حالا ⁨BFF⁩ را با ⁨API Gateway⁩ مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Gateway
---

<div class="sc-kicker">BFF vs Gateway</div>

# BFF vs. API Gateway

<div class="sc-lead">Different purpose and scope — often used together</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.15rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.25rem">API Gateway</div>
<div class="mt-3 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Scope:</b> shared edge</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Typical owner:</b> platform / edge</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Main work:</b> TLS, auth, rate limits, routing</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Client-specific?</b> usually no</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:1rem 1.15rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.25rem">BFF</div>
<div class="mt-3 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Scope:</b> one client experience</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Typical owner:</b> client team</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Main work:</b> orchestration, shaping, fallbacks</div>
<div class="mt-2 text-sm" style="color:#eaf0f8"><b style="color:#93a6bd">Client-specific?</b> yes</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Gateway routes → relevant BFF</span>
<span class="sc-chip teal">Complementary, not always alternatives</span>
</div>

<!--
<div dir="rtl" lang="fa">

تفاوت اصلی در هدف و دامنه است. ⁨API Gateway⁩ معمولاً مشترک است و کار لبه‌ای می‌کند: ⁨TLS⁩، احراز هویت، محدودیت نرخ، و مسیریابی. ⁨BFF⁩ مخصوص یک تجربه‌ی کلاینت است و روی هماهنگی، شکل‌دهی پاسخ، و ⁨fallback⁩های همان کلاینت تمرکز دارد.

این دو همیشه جایگزین هم نیستند. ترکیب رایج این است که درگاه ترافیک را به ⁨BFF⁩ مربوطه مسیر دهد؛ درگاه نگرانی‌های مشترک لبه را نگه می‌دارد و ⁨BFF⁩ منطق اختصاصی کلاینت را.

پس سؤال «درگاه یا ⁨BFF⁩؟» اغلب نادرست است؛ بسیاری از معماری‌ها هر دو را با نقش‌های جدا دارند. اسلاید بعد می‌پرسد چند ⁨BFF⁩ بسازیم.

</div>
-->

---
layout: default
class: sc
section: Count
---

<div class="sc-kicker">How Many?</div>

# How Many BFFs?

<div class="sc-lead"><b>One per experience</b>, not necessarily one per platform · iOS + Android → Mobile BFF</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="220" y="35" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Unnecessary splits</text>
    <rect x="40" y="55" width="360" height="210" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <ScGlyph kind="user" :x="100" :y="120" :scale="0.4" label="iOS" :labelSize="11" />
    <rect x="160" y="95" width="100" height="45" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="210" y="123" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">iOS BFF</text>
    <ScGlyph kind="user" :x="100" :y="210" :scale="0.4" label="Android" :labelSize="11" />
    <rect x="160" y="185" width="100" height="45" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="210" y="213" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Android BFF</text>
    <text x="310" y="165" fill="#93a6bd" style="font-size:12px">same screens?</text>
    <text x="310" y="185" fill="#93a6bd" style="font-size:12px">often overkill</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="700" y="35" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Reasonable splits</text>
    <rect x="440" y="55" width="450" height="210" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <rect x="470" y="90" width="120" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="530" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Mobile BFF</text>
    <rect x="610" y="90" width="120" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="670" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Web BFF</text>
    <rect x="750" y="90" width="110" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="805" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">TV BFF</text>
    <text x="665" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Split when experiences differ</text>
    <text x="665" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Avoid proliferating services for their own sake</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قانون عملی این است: معمولاً یک ⁨BFF⁩ برای هر تجربه‌ی کاربری، نه لزوماً برای هر دستگاه یا پلتفرم. اگر صفحه‌ها و نیازهای ⁨iOS⁩ و ⁨Android⁩ شبیه باشند، یک ⁨Mobile BFF⁩ کافی است.

جدا کردن وقتی معنا دارد که تجربه‌ها واقعاً فرق دارند—مثلاً موبایل و تلویزیون. شکستن بی‌دلیل به سرویس‌های بیشتر فقط هزینه و پیچیدگی می‌آورد.

پس قبل از ساختن ⁨BFF⁩ جدید بپرسید: آیا تجربه‌ی کاربر و شکل داده واقعاً متفاوت است، یا فقط پلتفرم فرق دارد؟ حالا مرز منطق کسب‌وکار را می‌کشیم.

</div>
-->

---
layout: default
class: sc
section: Domain
---

<div class="sc-kicker">Boundaries</div>

# Keep Business Rules in Domain Services

<div class="sc-lead"><b>BFF:</b> aggregate, shape, format, fallback · <b>Domain:</b> business decisions and domain data</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="400" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">BFF layer</text>
    <text x="240" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Aggregate parallel calls</text>
    <text x="240" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Select &amp; format fields</text>
    <text x="240" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Client-specific fallbacks</text>
    <text x="240" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:13px">display logic for this frontend</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="480" y="40" width="400" height="220" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="680" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Domain services</text>
    <ScGlyph kind="app" :x="680" :y="145" :scale="0.5" label="Subscription Service" :labelSize="12" />
    <text x="680" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Who may stream this title?</text>
    <text x="680" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rule exists without any one frontend</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خطر رایج این است که قوانین کسب‌وکار را داخل چند ⁨BFF⁩ کپی کنید. تست ساده‌ی منبع این است: اگر آن قانون حتی بدون این فرانت‌اند خاص هم وجود داشت، احتمالاً مال سرویس دامنه است.

⁨BFF⁩ باید تجمیع کند، شکل بدهد، قالب کند، و ⁨fallback⁩ اختصاصی کلاینت بسازد. تصمیم‌هایی مثل «آیا این کاربر اجازه‌ی پخش این عنوان را دارد؟» بهتر است در سرویس اشتراک بمانند—چون به یک صفحه‌ی خاص وابسته نیستند.

منطق نمایش مال ⁨BFF⁩ است؛ تصمیم دامنه مال سرویس دامنه. این مرز را نگه دارید تا ⁨BFF⁩ها به نسخه‌های پراکنده‌ی منطق کسب‌وکار تبدیل نشوند. اسلاید بعد درباره‌ی تکرار کد و اشتراک زیرساخت است.

</div>
-->

---
layout: default
class: sc
section: Duplication
---

<div class="sc-kicker">Shared Code</div>

# Duplication and Shared Code

<div class="sc-lead"><b>Some duplication is acceptable</b> · Share infrastructure carefully</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Safe to share</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Generated service clients</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Logging / metrics setup</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Retry / timeout configuration</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:1.05rem 1.15rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Keep client-specific</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Endpoint definitions</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Response shapes</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Formatting &amp; fallbacks</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip">Independence over perfect DRY</span>
<span class="sc-chip gold">Huge shared libs can re-couple teams</span>
</div>

<!--
<div dir="rtl" lang="fa">

کمی تکرار بین ⁨BFF⁩ها بده‌بستان قابل قبولی برای استقلال تیم‌هاست. کتابخانه‌های مشترک می‌توانند کلاینت‌های تولیدشده‌ی سرویس، راه‌اندازی لاگ و متریک، و تنظیم ⁨retry⁩ و ⁨timeout⁩ را کم‌تکرار کنند.

اما کتابخانه‌ی مشترک خیلی بزرگ دوباره تیم‌ها را به هم قفل می‌کند. تعریف ⁨endpoint⁩، شکل پاسخ، قالب‌بندی، و ⁨fallback⁩ها باید داخل هر ⁨BFF⁩ بمانند—چون دقیقاً همان چیزهایی‌اند که تجربه‌ی کلاینت را متمایز می‌کنند.

اگر منطق کسب‌وکار تکراری مدام ظاهر شد، نشانه‌ی این است که شاید جایش در سرویس پایین‌دستی باشد، نه در یک کتابخانه‌ی مشترک ⁨BFF⁩. حالا هزینه‌ی عملیاتی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Operational Cost</div>

# Costs and Operational Responsibility

<div class="sc-lead"><b>More services to operate</b> · Extra hop · Critical path · Measure the client experience</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="60" :y="140" :scale="0.48" label="Client" :labelSize="11" />
    <ScArrow :x1="60" :y1="140" :x2="180" :y2="140" color="#7dd3fc" :width="2" :gap1="22" :gap2="6" />
    <rect x="185" y="85" width="160" height="110" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="265" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">BFF</text>
    <text x="265" y="150" text-anchor="middle" fill="#fde68a" style="font-size:12px">critical path</text>
    <text x="265" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ hop</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="345" :y1="140" :x2="480" :y2="90" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="345" :y1="140" :x2="480" :y2="190" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScGlyph kind="app" :x="520" :y="80" :scale="0.42" label="Services" :labelSize="11" />
    <ScGlyph kind="app" :x="520" :y="190" :scale="0.42" label="Services" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="620" y="30" width="270" height="240" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="755" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Useful metrics</text>
    <text x="755" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Errors by route</text>
    <text x="755" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Latency</text>
    <text x="755" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Calls / request</text>
    <text x="755" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Response size</text>
    <text x="755" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Fallback frequency</text>
    <text x="755" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Client app version</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ⁨BFF⁩ یک سرویس اضافه برای ساخت، استقرار، پایش و نگهداری است؛ یک پرش شبکه‌ی اضافه؛ و قطعه‌ای روی مسیر حیاتی. حتی اگر سرویس‌های دامنه سالم باشند، قطع شدن ⁨BFF⁩ همان کلاینت را تحت تأثیر می‌گذارد.

پس به برنامه‌ی قابلیت اطمینان نیاز دارید: چند نمونه، ⁨health check⁩، پایش، و مقیاس‌دهی متناسب با نقشش. متریک‌های مفید شامل نرخ درخواست و خطا بر اساس مسیر، زمان پاسخ، تعداد تماس پایین‌دستی در هر درخواست، اندازه‌ی پاسخ، دفعات ⁨fallback⁩، و نسخه‌ی اپ کلاینت است.

⁨BFF⁩ فقط لایه‌ی شکل‌دهی نیست؛ مسئولیت عملیاتی واقعی دارد. حالا به رابطه‌ی ⁨GraphQL⁩ و ⁨BFF⁩ می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: GraphQL
---

<div class="sc-kicker">GraphQL</div>

# GraphQL and BFF

<div class="sc-lead"><b>Different fields → GraphQL may be enough</b> · Orchestration and ownership may still need a BFF</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="400" height="220" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="230" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shared GraphQL endpoint</text>
    <ScGlyph kind="user" :x="100" :y="140" :scale="0.4" label="Web query" :labelSize="11" />
    <ScGlyph kind="user" :x="100" :y="210" :scale="0.4" label="Mobile query" :labelSize="11" />
    <rect x="220" y="115" width="180" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="310" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">select richer fields</text>
    <rect x="220" y="185" width="180" height="50" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="310" y="215" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">select fewer fields</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="470" y="40" width="420" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="680" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">BFF still useful for</text>
    <text x="680" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Client-specific orchestration</text>
    <text x="680" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Failure handling &amp; fallbacks</text>
    <text x="680" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Team ownership boundaries</text>
    <text x="680" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">query cost · field auth · caching</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨GraphQL⁩ می‌تواند ⁨over-fetching⁩ و ⁨under-fetching⁩ را با اجازه‌ی انتخاب فیلد توسط کلاینت کم کند. وقتی مسئله‌ی اصلی فقط انتخاب فیلد است، ممکن است به‌جای چند ⁨BFF⁩ کافی باشد.

اما ⁨GraphQL⁩ به‌تنهایی ارزش هماهنگی اختصاصی کلاینت، مدیریت شکست، یا مالکیت تیمی را حذف نمی‌کند. اگر جریان وابسته، ⁨fallback⁩ مخصوص صفحه، یا استقلال تیم کلاینت مهم باشد، لایه‌ی شبیه ⁨BFF⁩ هنوز می‌تواند معنا داشته باشد.

⁨GraphQL⁩ نگرانی‌های خودش را هم می‌آورد: هزینه‌ی کوئری، مجوز در سطح فیلد، و کش وابسته به شکل کوئری. پس انتخاب بین این دو، یا ترکیب‌شان، به نوع مشکل بستگی دارد—نه به مد روز. اسلاید بعد گزینه‌های پیاده‌سازی را مرور می‌کند.

</div>
-->

---
layout: default
class: sc
section: Implement
---

<div class="sc-kicker">Implementations</div>

# Implementation Options

<div class="sc-lead">Fits and cautions from the source — not a ranking</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
<div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Dedicated service</div>
<div class="sc-card-sub" style="margin-top:0.45rem; font-size:0.92rem; color:#eaf0f8">Flexible</div>
<div class="mt-2 text-sm muted">Another service to operate</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Framework server routes</div>
<div class="sc-card-sub" style="margin-top:0.45rem; font-size:0.92rem; color:#eaf0f8">Close to a web app</div>
<div class="mt-2 text-sm muted">e.g. Next.js Route Handlers — public endpoints still need auth &amp; validation</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 1rem; border-color:rgba(125,211,252,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Serverless functions</div>
<div class="sc-card-sub" style="margin-top:0.45rem; font-size:0.92rem; color:#eaf0f8">Small, uneven workloads</div>
<div class="mt-2 text-sm muted">Consider cold starts and execution limits</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:0.85rem 1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">GraphQL server</div>
<div class="sc-card-sub" style="margin-top:0.45rem; font-size:0.92rem; color:#eaf0f8">Field selection</div>
<div class="mt-2 text-sm muted">Query-cost and field-authorization concerns</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

منبع چند گزینه‌ی پیاده‌سازی را با بده‌بستان‌هایشان معرفی می‌کند، بدون رتبه‌بندی. سرویس اختصاصی انعطاف دارد، ولی یک سرویس دیگر برای اداره است.

مسیرهای سمت سرور فریم‌ورک—مثل ⁨Next.js Route Handlers⁩—نزدیک اپ وب‌اند؛ اما ⁨endpoint⁩های عمومی همچنان به احراز هویت و اعتبارسنجی نیاز دارند. توابع ⁨serverless⁩ برای بارهای کوچک و نامنظم مفیدند؛ ⁨cold start⁩ و محدودیت زمان اجرا را در نظر بگیرید.

سرور ⁨GraphQL⁩ انتخاب فیلد می‌دهد و همان نگرانی‌های هزینه‌ی کوئری و مجوز فیلد را دارد. انتخاب به زمینه‌ی تیم و شکل بار بستگی دارد؛ منبع گزینه‌ها را توصیف می‌کند، نه اینکه یکی را برنده اعلام کند. حالا کی ⁨BFF⁩ کمک می‌کند؟

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">When to Use</div>

# When BFFs Help—and When They Do Not

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.2rem">BFF may help</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Different client needs</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Shared API slows teams</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Many calls for mobile</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Different release schedules</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.2rem">Keep the API simpler</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">One client</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Or similar data &amp; workflows</div>
<div class="mt-2 text-sm muted">A single well-designed API or API gateway may be enough</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨BFF⁩ وقتی بیشترین سود را دارد که کلاینت‌ها شکل پاسخ یا جریان کار واقعاً متفاوتی دارند، ⁨API⁩ مشترک تیم‌ها را کند کرده، موبایل برای یک صفحه به داده‌ی چند سرویس با رفت‌وبرگشت کمتر نیاز دارد، یا برنامه‌ی انتشار کلاینت‌ها فرق دارد.

اگر فقط یک کلاینت دارید، یا همه‌ی کلاینت‌ها تقریباً همان داده و همان جریان را می‌خواهند، یک ⁨API⁩ خوب‌طراحی‌شده یا یک ⁨API Gateway⁩ ممکن است کافی باشد و لایه‌ی اضافه لازم نباشد.

پس الگو را برای کاهش اصطکاک واقعی به‌کار ببرید، نه برای افزودن لایه‌ی ظاهری. اسلاید بعد کل چرخه را یک‌جا جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>

# End-to-End Pattern Recap

<div class="sc-lead"><b>Client request → BFF orchestration → Shared services → Client-shaped response</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="60" :y="130" :scale="0.48" label="Client" :labelSize="12" />
    <ScArrow :x1="60" :y1="130" :x2="170" :y2="130" color="#7dd3fc" :width="2" :gap1="22" :gap2="6" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="175" y="70" width="200" height="120" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="275" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">BFF</text>
    <text x="275" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">parallel / sequential</text>
    <text x="275" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shape · fallback</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="375" :y1="110" :x2="500" :y2="60" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="375" :y1="130" :x2="520" :y2="130" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="375" :y1="150" :x2="500" :y2="200" color="#a5b4fc" :width="1.7" :gap1="4" :gap2="18" />
    <ScGlyph kind="app" :x="540" :y="50" :scale="0.4" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="560" :y="130" :scale="0.4" label="Catalog" :labelSize="11" />
    <ScGlyph kind="app" :x="540" :y="210" :scale="0.4" label="Recommend" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="660" y="90" width="230" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="775" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Client-shaped</text>
    <text x="775" y="155" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">response</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی کوتاه: کلاینت یک درخواست می‌فرستد؛ ⁨BFF⁩ تماس‌های موازی یا ترتیبی را هماهنگ می‌کند، پاسخ را شکل می‌دهد، و در صورت نیاز ⁨fallback⁩ می‌گذارد؛ سرویس‌های مشترک داده‌ی دامنه را می‌دهند؛ و خروجی نهایی برای همان تجربه‌ی کلاینت فشرده و مناسب است.

کار اصلی ⁨BFF⁩ هماهنگی و ارائه‌ی داده برای یک تجربه‌ی کاربری است. تصمیم‌های اصلی کسب‌وکار در سرویس‌های دامنه می‌مانند. این مرز را به یاد داشته باشید تا لایه‌ی کلاینت‌محور به منطق پراکنده تبدیل نشود.

اسلاید آخر یک سؤال پایانی برای سیستم خودتان است.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing Question</div>

# Which Parts of Your API Are Truly Client-Specific?

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="92" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Web shape</text>
    <rect x="40" y="140" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="182" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Mobile shape</text>
    <rect x="40" y="230" width="160" height="40" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="255" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">TV shape</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="200" :y1="85" :x2="380" :y2="140" color="#5eead4" :width="1.8" :gap1="4" :gap2="8" />
    <ScArrow :x1="200" :y1="175" :x2="380" :y2="160" color="#7dd3fc" :width="1.8" :gap1="4" :gap2="8" />
    <ScArrow :x1="200" :y1="250" :x2="380" :y2="180" color="#a5b4fc" :width="1.8" :gap1="4" :gap2="8" />
    <rect x="385" y="100" width="200" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="485" y="150" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Client-specific</text>
    <text x="485" y="175" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">layer?</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="585" :y1="160" :x2="720" :y2="160" color="#a5b4fc" :width="2" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="760" :y="100" :scale="0.45" label="User" :labelSize="11" />
    <ScGlyph kind="app" :x="780" :y="170" :scale="0.45" label="Catalog" :labelSize="11" />
    <ScGlyph kind="app" :x="760" :y="240" :scale="0.45" label="Domain" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سؤال پایانی این است: کدام بخش‌های ⁨API⁩ شما واقعاً مخصوص کلاینت‌اند؟ اگر وب، موبایل و تلویزیون شکل پاسخ و جریان متفاوتی دارند، لایه‌های ⁨BFF⁩ جدا ممکن است هماهنگی را کم کنند. اگر نیازها تقریباً یکی‌اند، لایه‌ی اضافه فقط پیچیدگی می‌آورد.

به تفاوت واقعی تجربه‌ها نگاه کنید، نه فقط به تعداد پلتفرم‌ها. بپرسید جدا کردن ⁨BFF⁩ اصطکاک را کم می‌کند یا فقط سرویس بیشتری روی مسیر حیاتی می‌گذارد.

ممنون که تا پایان همراه بودید.

</div>
-->
