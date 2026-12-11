---
theme: default
title: 30 Must-Know System Design Concepts
info: |
  30 Must-Know System Design Concepts — Session 002.
  A Persian-narrated YouTube lesson covering the 6 foundational groups of system design.
  All slide text is English; presenter notes are in Persian.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: 30 Must-Know System Design Concepts
  ogDescription: A practical mental model for interviews and real systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 54%">
<div class="sc-kicker">Session 002 · System Design Foundations</div>
<h1 style="font-size: 3.35rem; line-height: 1.04">30 Must-Know System Design Concepts</h1>
<div class="mt-4 text-xl muted leading-snug">A practical mental model for interviews and real systems</div>
<div class="mt-6 text-xs tracking-widest uppercase" style="color: #6d829b; letter-spacing: 0.11em">
Networking • APIs • Data Storage • Scaling • Distributed Systems • Architecture
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 400 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
  <rect x="20" y="10" width="360" height="44" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" stroke-width="1.8" />
  <text x="40" y="37" style="font-size:15px" font-weight="700" fill="#7dd3fc">01</text>
  <text x="74" y="37" style="font-size:16px" font-weight="700" fill="#eaf0f8">Networking Foundations</text>
  <text x="362" y="37" text-anchor="end" style="font-size:13px" fill="#93a6bd">6 concepts</text>
</g>
<g class="sc-in" style="--d:.2s">
  <rect x="20" y="64" width="360" height="44" rx="12" fill="rgba(94,234,212,0.10)" stroke="#5eead4" stroke-width="1.8" />
  <text x="40" y="91" style="font-size:15px" font-weight="700" fill="#5eead4">02</text>
  <text x="74" y="91" style="font-size:16px" font-weight="700" fill="#eaf0f8">APIs &amp; Communication</text>
  <text x="362" y="91" text-anchor="end" style="font-size:13px" fill="#93a6bd">5 concepts</text>
</g>
<g class="sc-in" style="--d:.3s">
  <rect x="20" y="118" width="360" height="44" rx="12" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
  <text x="40" y="145" style="font-size:15px" font-weight="700" fill="#f4c14a">03</text>
  <text x="74" y="145" style="font-size:16px" font-weight="700" fill="#eaf0f8">Data Storage</text>
  <text x="362" y="145" text-anchor="end" style="font-size:13px" fill="#93a6bd">7 concepts</text>
</g>
<g class="sc-in" style="--d:.4s">
  <rect x="20" y="172" width="360" height="44" rx="12" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="1.8" />
  <text x="40" y="199" style="font-size:15px" font-weight="700" fill="#a5b4fc">04</text>
  <text x="74" y="199" style="font-size:16px" font-weight="700" fill="#eaf0f8">Scaling</text>
  <text x="362" y="199" text-anchor="end" style="font-size:13px" fill="#93a6bd">5 concepts</text>
</g>
<g class="sc-in" style="--d:.5s">
  <rect x="20" y="226" width="360" height="44" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" stroke-width="1.8" />
  <text x="40" y="253" style="font-size:15px" font-weight="700" fill="#fb7185">05</text>
  <text x="74" y="253" style="font-size:16px" font-weight="700" fill="#eaf0f8">Distributed Systems</text>
  <text x="362" y="253" text-anchor="end" style="font-size:13px" fill="#93a6bd">3 concepts</text>
</g>
<g class="sc-in" style="--d:.6s">
  <rect x="20" y="280" width="360" height="44" rx="12" fill="rgba(216,180,254,0.10)" stroke="#d8b4fe" stroke-width="1.8" />
  <text x="40" y="307" style="font-size:15px" font-weight="700" fill="#d8b4fe">06</text>
  <text x="74" y="307" style="font-size:16px" font-weight="700" fill="#eaf0f8">Architecture Patterns</text>
  <text x="362" y="307" text-anchor="end" style="font-size:13px" fill="#93a6bd">4 concepts</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی دوم. خیلی‌ها اولین بار که میان سراغ System Design، حس می‌کنن افتادن وسط یه اقیانوس اصطلاح و ابزار، و نمی‌دونن از کجا شروع کنن.

ولی راستش اینه که بیشتر مسئله‌های System Design، چه توی مصاحبه چه توی سیستم واقعی، روی یه مجموعه‌ی محدود و تکرارشونده از building blockها سوارن. اگه این پایه‌ها رو خوب بشناسید، طراحی سیستم‌های پیچیده خیلی قابل مدیریت‌تر می‌شه.

توی این ویدیو قرار نیست یه دایره‌المعارف کامل بسازیم، یا بریم تو جزئیات پیاده‌سازی هر ابزار. هدف اینه که یه نقشه‌ی ذهنی از ۳۰ تا مفهوم کلیدی داشته باشیم. بدونیم هر کدوم چه دردی رو دوا می‌کنه، و کجای تصویر کلی می‌شینه.

</div>
-->

---
layout: default
class: sc
section: The Big Picture
---

<div class="sc-kicker">Roadmap</div>

# The 6 Groups of Concepts

<div class="sc-lead">From low-level communication up to large-scale system architecture.</div>

<svg viewBox="0 0 880 315" class="sc-svg mt-2">
  <g>
    <rect x="20" y="246" width="230" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="40" y="278" style="font-size:17px" font-weight="700" fill="#7dd3fc">1. Networking Foundations</text>
  </g>
  <g v-click="1">
    <rect x="135" y="198" width="235" height="52" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="155" y="230" style="font-size:17px" font-weight="700" fill="#5eead4">2. APIs &amp; Communication</text>
  </g>
  <g v-click="2">
    <rect x="255" y="150" width="215" height="52" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="275" y="182" style="font-size:17px" font-weight="700" fill="#f4c14a">3. Data Storage</text>
  </g>
  <g v-click="3">
    <rect x="375" y="102" width="205" height="52" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="395" y="134" style="font-size:17px" font-weight="700" fill="#a5b4fc">4. Scaling</text>
  </g>
  <g v-click="4">
    <rect x="495" y="54" width="235" height="52" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="515" y="86" style="font-size:17px" font-weight="700" fill="#fb7185">5. Distributed Systems</text>
  </g>
  <g v-click="5">
    <rect x="615" y="6" width="245" height="52" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="635" y="38" style="font-size:17px" font-weight="700" fill="#d8b4fe">6. Architecture Patterns</text>
  </g>
  <path d="M 35 220 L 585 26" stroke="#2a3f5c" stroke-width="2.5" stroke-dasharray="6 6" />
  <polygon points="596,22 581,20 587,34" fill="#6d829b" />
  <text x="230" y="105" transform="rotate(-19.5 230 105)" style="font-size:14px" font-weight="600" fill="#93a6bd">LOW-LEVEL BASICS → LARGE-SCALE ARCHITECTURE</text>
</svg>

<!--
<div dir="rtl">

برای اینکه این ۳۰ تا مفهوم توی ذهنتون قاطی نشه، چیدیمشون توی ۶ تا گروه. این دسته‌بندی تصادفی نیست. از پایین‌ترین لایه‌ی ارتباط شروع می‌شه و پله‌پله میاد بالا.

اول Networking Foundations: دو تا ماشین اصلاً چطور همو پیدا می‌کنن و با هم حرف می‌زنن. بعد APIs & Communication: قراردادهایی که باهاشون داده رد و بدل می‌شه.

پله‌ی سوم Data Storage هست. چطور داده رو ذخیره و بهینه کنیم. بعد می‌بینیم وقتی ترافیک و داده رشد می‌کنه، چطور سیستم رو Scale کنیم. بعد Distributed Systems و trade-offهاش. و آخرش Architecture Patterns: چطور یه سیستم بزرگ رو مرتب نگه داریم.

</div>
-->

---
layout: default
class: sc
section: Networking Foundations
---

<div class="sc-kicker">Group 1 · Concepts 01–06</div>

# Group 1 — Networking Foundations

<div class="sc-lead">How machines find each other and exchange data across a network.</div>

<div class="sc-grid-3 mt-4">
  <div class="sc-card">
    <div class="num">01</div>
    <div class="sc-card-title mt-1">Client-Server Model</div>
    <div class="sc-card-sub">Clients request, servers respond</div>
  </div>
  <div class="sc-card">
    <div class="num">02</div>
    <div class="sc-card-title mt-1">IP Address</div>
    <div class="sc-card-sub">Unique network identity per machine</div>
  </div>
  <div class="sc-card">
    <div class="num">03</div>
    <div class="sc-card-title mt-1">DNS</div>
    <div class="sc-card-sub">Maps domain names to IP addresses</div>
  </div>
  <div class="sc-card">
    <div class="num">04</div>
    <div class="sc-card-title mt-1">Proxy vs Reverse Proxy</div>
    <div class="sc-card-sub">Intermediaries on client or server side</div>
  </div>
  <div class="sc-card">
    <div class="num">05</div>
    <div class="sc-card-title mt-1">Latency</div>
    <div class="sc-card-sub">Time a request takes end-to-end</div>
  </div>
  <div class="sc-card">
    <div class="num">06</div>
    <div class="sc-card-title mt-1">HTTP / HTTPS</div>
    <div class="sc-card-sub">Web request/response and TLS encryption</div>
  </div>
</div>

<!--
<div dir="rtl">

گروه اول Networking Foundations هست. هر درخواستی توی یه سیستم توزیع‌شده، قبل از هر چیز، از پایه‌های شبکه شروع می‌شه.

این ۶ تا مفهوم می‌گن ماشین‌ها چطور همدیگه رو پیدا می‌کنن، لایه‌های میانی چه کاری می‌کنن، چرا تأخیر پیش میاد، و ارتباط وب روی چه پروتکلی سواره. بذارید دوتای اول و DNS رو توی یه جریان ساده ببینیم.

</div>
-->

---
layout: default
class: sc
section: Networking Foundations
---

<div class="sc-kicker">Networking · 01–03</div>

# From Client to Server

<div class="sc-lead">A request needs a destination <b>IP</b>, and <b>DNS</b> translates names to IPs.</div>

<svg viewBox="0 0 880 230" class="sc-svg mt-2">
  <ScGlyph kind="user" :x="100" :y="145" :scale="1.15" label="Client" sub="Browser / App" />
  <g v-click="1">
    <rect x="335" y="14" width="210" height="62" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="440" y="42" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#fde68a">DNS</text>
    <text x="440" y="63" text-anchor="middle" style="font-size:13px" fill="#93a6bd">example.com → 93.184.216.34</text>
    <ScArrow :points="[[135, 110], [332, 48]]" color="#f4c14a" label="1. Resolve name" :ly="-12" />
    <ScArrow :points="[[332, 62], [142, 125]]" color="#f4c14a" dashed label="2. IP address" :ly="20" />
  </g>
  <g v-click="2">
    <ScGlyph kind="app" :x="760" :y="145" :scale="1.15" label="Server" sub="IP: 93.184.216.34" />
    <ScArrow :x1="145" :y1="132" :x2="715" :y2="132" color="#7dd3fc" flow label="3. Request" :ly="-12" />
    <ScArrow :x1="715" :y1="162" :x2="145" :y2="162" color="#5eead4" label="4. Response" :ly="22" />
  </g>
</svg>

<div class="sc-chips mt-3">
  <span class="sc-chip">Client → Request → Server → Response</span>
  <span class="sc-chip gold">IP identifies a machine</span>
  <span class="sc-chip teal">DNS maps domains to IPs</span>
</div>

<!--
<div dir="rtl">

ساده‌ترین مدل توی وب، Client-Server هست. یه client، مرورگر یا اپ موبایل، درخواست می‌فرسته و server جواب برمی‌گردونه.

برای اینکه این درخواست به جای درست برسه، هر ماشین روی شبکه یه IP address داره که هویتشه. ولی آدم‌ها IP حفظ نمی‌کنن. برای همین DNS هست که اسم دامنه رو به IP تبدیل کنه.

پشت صحنه این‌جوریه. مرورگر دنبال یه دامنه می‌گرده، اول cache محلی خودش رو چک می‌کنه. اگه نبود، از DNS resolver می‌پرسه. resolver اگه لازم باشه مسیر رو پله‌پله می‌ره: از Root server به TLD، و آخرش Authoritative server، تا IP رو پیدا کنه. بعد نتیجه رو برای درخواست‌های بعدی cache می‌کنه. تازه بعد از گرفتن IP، client مستقیم به server وصل می‌شه.

</div>
-->

---
layout: default
class: sc
section: Networking Foundations
---

<div class="sc-kicker">Networking · 04–05</div>

# Middle Layers and Delay

<div class="sc-grid-2 mt-2">
  <div class="sc-card">
    <div class="sc-card-title" style="color: #7dd3fc">Forward Proxy</div>
    <div class="sc-card-sub">Sits in front of the <b>client</b> — hides the client</div>
    <svg viewBox="0 0 380 115" class="sc-svg mt-3">
      <ScGlyph kind="user" :x="52" :y="52" :scale="0.78" label="Client" :labelSize="14" />
      <ScGlyph kind="lb" :x="190" :y="52" :scale="0.78" label="Proxy" :labelSize="14" />
      <ScGlyph kind="app" :x="328" :y="52" :scale="0.78" label="Server" :labelSize="14" />
      <ScArrow :x1="52" :y1="52" :x2="190" :y2="52" :gap="30" color="#7dd3fc" flow />
      <ScArrow :x1="190" :y1="52" :x2="328" :y2="52" :gap="30" color="#6d829b" />
    </svg>
  </div>
  <div class="sc-card">
    <div class="sc-card-title" style="color: #5eead4">Reverse Proxy</div>
    <div class="sc-card-sub">Sits in front of the <b>server</b> — hides the server</div>
    <svg viewBox="0 0 380 115" class="sc-svg mt-3">
      <ScGlyph kind="user" :x="52" :y="52" :scale="0.78" label="Client" :labelSize="14" />
      <ScGlyph kind="lb" :x="190" :y="52" :scale="0.78" label="Rev. Proxy" :labelSize="14" />
      <ScGlyph kind="app" :x="328" :y="52" :scale="0.78" label="Servers" :labelSize="14" />
      <ScArrow :x1="52" :y1="52" :x2="190" :y2="52" :gap="30" color="#6d829b" />
      <ScArrow :x1="190" :y1="52" :x2="328" :y2="52" :gap="30" color="#5eead4" flow />
    </svg>
  </div>
</div>

<div class="sc-card mt-4" style="border-color: rgba(244,193,74,0.4)">
  <div class="flex items-center justify-between gap-4">
    <div>
      <div class="sc-card-title" style="font-size: 1.15rem; color: #fde68a">Latency — Where Delay Comes From</div>
      <div class="sc-card-sub">Every hop and processing step adds up to user-facing delay.</div>
    </div>
    <div class="sc-chips">
      <span class="sc-chip gold">Distance</span>
      <span class="sc-chip gold">Serialization</span>
      <span class="sc-chip gold">Processing</span>
      <span class="sc-chip gold">Queueing</span>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

بین client و server معمولاً لایه‌های میانی هستن. Forward Proxy سمت client می‌شینه و هویت client رو از server قایم می‌کنه. معمولاً برای حریم خصوصی یا content filtering.

برعکسش Reverse Proxy هست که جلوی serverها می‌شینه و سرورهای واقعی رو از دید client پنهان می‌کنه. توی System Design خیلی با Reverse Proxy کار داریم، چون کارهایی مثل routing، SSL termination، caching، compression و load balancing رو انجام می‌ده.

بعدش Latency. یعنی زمانی که یه درخواست طول می‌کشه تا بره و برگرده. چهار تا منبع اصلی داره: فاصله‌ی جغرافیایی، serialization و تبدیل داده‌ها، زمان processing روی سرور، و queueing وقتی سیستم شلوغه. latency مستقیم روی تجربه‌ی کاربر اثر می‌ذاره. برای کم کردنش معمولاً از CDN، caching، و گذاشتن سرویس توی regionهای نزدیک‌تر به کاربر استفاده می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Networking Foundations
---

<div class="sc-kicker">Networking · 06</div>

# Web Communication Basics

<div class="sc-grid-2 mt-2">
  <div class="sc-card">
    <div class="sc-card-title">HTTP &amp; HTTPS</div>
    <ul class="mt-3 space-y-2 text-base">
      <li><b>HTTP</b>: text-based request / response protocol</li>
      <li><b>HTTPS</b>: HTTP encrypted over <b>TLS</b></li>
      <li><b>Stateless</b> by default — each request stands alone</li>
    </ul>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest muted mb-2">Common Methods</div>
      <div class="sc-chips">
        <span class="sc-chip teal sc-mono">GET</span>
        <span class="sc-chip gold sc-mono">POST</span>
        <span class="sc-chip sc-mono">PUT</span>
        <span class="sc-chip bad sc-mono">DELETE</span>
      </div>
    </div>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest muted mb-2">Common Status Codes</div>
      <div class="sc-chips">
        <span class="sc-chip good sc-mono">200 OK</span>
        <span class="sc-chip gold sc-mono">404 Not Found</span>
        <span class="sc-chip bad sc-mono">500 Server Error</span>
      </div>
    </div>
  </div>
  <div class="sc-card">
    <div class="sc-card-title">HTTPS Flow (TLS Handshake)</div>
    <div class="sc-card-sub">Agree on encryption keys before exchanging application data.</div>
    <svg viewBox="0 0 380 215" class="sc-svg mt-3">
      <ScGlyph kind="user" :x="62" :y="34" :scale="0.65" label="Client" :labelSize="13" />
      <ScGlyph kind="app" :x="318" :y="34" :scale="0.65" label="Server" :labelSize="13" />
      <line x1="62" y1="74" x2="62" y2="205" stroke="#2a3f5c" stroke-width="2" />
      <line x1="318" y1="74" x2="318" y2="205" stroke="#2a3f5c" stroke-width="2" />
      <ScArrow :x1="68" :y1="98" :x2="312" :y2="98" color="#f4c14a" label="1. TLS Handshake (Hello / Cert)" :labelSize="12" :ly="-8" />
      <ScArrow :x1="312" :y1="128" :x2="68" :y2="128" color="#f4c14a" dashed label="2. Verify &amp; Session Keys" :labelSize="12" :ly="-8" />
      <ScArrow :x1="68" :y1="164" :x2="312" :y2="164" color="#5eead4" flow label="3. Encrypted HTTP Request" :labelSize="12" :ly="-8" />
      <ScArrow :x1="312" :y1="194" :x2="68" :y2="194" color="#5eead4" label="4. Encrypted HTTP Response" :labelSize="12" :ly="-8" />
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

حالا روی این زیرساخت شبکه، پروتکل اصلی وب یعنی HTTP می‌شینه. HTTP با request و response کار می‌کنه، و به‌صورت پیش‌فرض stateless هست. یعنی سرور ذاتاً یادش نمی‌مونه درخواست قبلی کاربر چی بوده. همین stateless بودن کمک بزرگی به scale کردن می‌کنه. ولی اگه لازم باشه وضعیت رو نگه داریم، باید بریم سراغ چیزهایی مثل cookies، tokens یا sessions.

متدهای رایجش مثل GET، POST، PUT و DELETE می‌گن چه عملیاتی می‌خوایم انجام بدیم. status codeهایی مثل 200، 404 و 500 هم نتیجه‌ی کار رو گزارش می‌دن.

نسخه‌ی امنش HTTPS هست. همون HTTP روی لایه‌ی TLS، تا داده‌ها موقع انتقال رمزنگاری بشن. قبل از فرستادن داده‌ی اصلی یه TLS handshake انجام می‌شه. یه کم overhead اضافه می‌کنه، ولی امنیت داده‌ها رو توی مسیر تضمین می‌کنه.

</div>
-->

---
layout: default
class: sc
section: APIs & Communication
---

<div class="sc-kicker">Group 2 · Concepts 07–11</div>

# Group 2 — APIs &amp; Communication

<div class="sc-lead">Contracts and patterns for how applications exchange data.</div>

<div class="grid-5 mt-6">
  <div class="sc-card">
    <div class="num">07</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">APIs</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Contract between components</div>
  </div>
  <div class="sc-card">
    <div class="num">08</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">REST</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Resource-based HTTP style</div>
  </div>
  <div class="sc-card">
    <div class="num">09</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">GraphQL</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Client-driven exact queries</div>
  </div>
  <div class="sc-card">
    <div class="num">10</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">WebSockets</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Persistent two-way channel</div>
  </div>
  <div class="sc-card">
    <div class="num">11</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">Webhooks</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Event-driven HTTP callbacks</div>
  </div>
</div>

<!--
<div dir="rtl">

وقتی لایه‌ی شبکه رو فهمیدیم، می‌رسیم به گروه دوم: APIs & Communication.

اینجا اپلیکیشن‌ها یه قرارداد مشخص لازم دارن تا بدونن چطور با هم داده رد و بدل کنن. این ۵ تا مفهوم هم سبک‌های کلاسیک request-response مثل REST و GraphQL رو پوشش می‌دن، هم مدل‌های real-time و event-driven مثل WebSockets و Webhooks.

</div>
-->

---
layout: default
class: sc
section: APIs & Communication
---

<div class="sc-kicker">APIs · 07–09</div>

# API Styles and Trade-offs

<div class="sc-lead">An <b>API</b> is the contract between software components.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card" style="border-color: rgba(94,234,212,0.4)">
    <div class="flex items-center justify-between">
      <div class="sc-card-title" style="color: #5eead4">REST</div>
      <span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.2rem 0.65rem">Safer Default</span>
    </div>
    <ul class="mt-3 space-y-1.5 text-base">
      <li>Resource-oriented URLs</li>
      <li>Standard HTTP methods (CRUD)</li>
      <li>Simple, stateless, cache-friendly</li>
    </ul>
    <pre class="mt-3 p-3 rounded-lg text-sm sc-mono" style="background: rgba(7,16,24,0.75); border: 1px solid #2a3f5c; color: #99f6e4">GET /users/123
GET /users/123/orders</pre>
  </div>
  <div class="sc-card" style="border-color: rgba(216,180,254,0.4)">
    <div class="flex items-center justify-between">
      <div class="sc-card-title" style="color: #d8b4fe">GraphQL</div>
      <span class="sc-chip" style="font-size: 0.8rem; padding: 0.2rem 0.65rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Flexible Fetching</span>
    </div>
    <ul class="mt-3 space-y-1.5 text-base">
      <li>Client asks for exact fields needed</li>
      <li>One query can combine related data</li>
      <li>More server-side complexity</li>
    </ul>
    <pre class="mt-3 p-3 rounded-lg text-sm sc-mono" style="background: rgba(7,16,24,0.75); border: 1px solid #2a3f5c; color: #e9d5ff">query {
  user(id: "123") { name orders { id } }
}</pre>
  </div>
</div>

<!--
<div dir="rtl">

خود API رو این‌جوری ببینید. مثل منوی یه رستوران. می‌گه چی می‌تونید سفارش بدید و چی تحویل می‌گیرید، بدون اینکه لازم باشه بدونید توی آشپزخونه چه خبره.

دو سبک خیلی معروف برای APIها، REST و GraphQL هستن. REST منبع‌محوره. هر موجودیت یه آدرس مشخص داره، مثل `/users/123`، و خیلی طبیعی روی عملیات CRUD و متدهای استاندارد HTTP می‌شینه. ساده و stateless هست، و برای همین توی بیشتر طراحی‌های System Design گزینه‌ی پیش‌فرض و مطمئن‌تریه.

توی GraphQL خود client دقیقاً می‌گه چه فیلدهایی می‌خواد، و می‌تونه با یه query داده‌های مرتبط رو با هم بگیره. این کار overfetching و چند درخواست پیاپی رو کم می‌کنه. هزینه‌اش چیه؟ پیچیدگی بیشتر سمت سرور برای resolverها، سخت‌تر شدن caching، و ریسک افت کارایی روی queryهای تودرتو. پس GraphQL وقتی ارزش داره که واقعاً به fetching انعطاف‌پذیر نیاز جدی داشته باشیم.

</div>
-->

---
layout: default
class: sc
section: APIs & Communication
---

<div class="sc-kicker">Communication · 10–11</div>

# Real-Time vs Event Notification

<div class="sc-grid-2 mt-3">
  <div class="sc-card">
    <div class="sc-card-title" style="color: #7dd3fc">WebSockets</div>
    <div class="sc-card-sub">Persistent bidirectional open connection</div>
    <svg viewBox="0 0 380 110" class="sc-svg mt-3">
      <ScGlyph kind="user" :x="58" :y="52" :scale="0.75" label="Client" :labelSize="14" />
      <ScGlyph kind="app" :x="322" :y="52" :scale="0.75" label="Server" :labelSize="14" />
      <ScArrow :x1="58" :y1="52" :x2="322" :y2="52" :gap="32" color="#7dd3fc" both flow label="Open 2-way pipe" :labelSize="13" :ly="-12" />
    </svg>
    <ul class="mt-2 space-y-1.5 text-base">
      <li>Upgrades from HTTP and stays open</li>
      <li>Great for chat, live scores, collaboration</li>
      <li class="muted">Stateful connections complicate scaling</li>
    </ul>
  </div>
  <div class="sc-card">
    <div class="sc-card-title" style="color: #f4c14a">Webhooks</div>
    <div class="sc-card-sub">Server sends an HTTP POST to a callback URL</div>
    <svg viewBox="0 0 380 110" class="sc-svg mt-3">
      <ScGlyph kind="app" :x="58" :y="52" :scale="0.75" label="Provider" :labelSize="14" />
      <ScGlyph kind="worker" :x="322" :y="52" :scale="0.75" label="Your API" :labelSize="14" />
      <ScArrow :x1="58" :y1="52" :x2="322" :y2="52" :gap="32" color="#f4c14a" flow label="POST /webhook (on event)" :labelSize="13" :ly="-12" />
    </svg>
    <ul class="mt-2 space-y-1.5 text-base">
      <li>Replaces constant polling for integrations</li>
      <li>Triggered only when an event happens</li>
      <li class="muted">Needs retries, event logging, idempotency</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

گاهی مدل معمولی request-response کافی نیست. اینجا دو تا الگوی متفاوت داریم: WebSockets و Webhooks.

WebSocket با یه درخواست HTTP شروع می‌شه، بعد اتصال رو می‌بره بالا به یه کانال دائمی و دوطرفه. یعنی هم client هم server هر لحظه می‌تونن داده بفرستن. برای چت، نتیجه‌ی زنده‌ی مسابقه، یا ویرایش هم‌زمان عالیه. فقط یادتون باشه این اتصال‌ها باز و stateful هستن، و scale کردنشون نسبت به HTTP معمولی سخت‌تره.

Webhookها داستانشون فرق داره. برای ارتباط بین سیستم‌ها و integrationها استفاده می‌شن. به‌جای اینکه سیستم ما مدام polling کنه و بپرسه «اتفاقی افتاد؟»، یه callback URL می‌دیم. هر وقت رویدادی رخ بده، سرور مقابل یه درخواست POST برامون می‌فرسته. نکته‌ی کلیدی اینجا اطمینان‌پذیریه. باید به retry، ثبت لاگ رویدادها، و idempotency فکر کنیم. تا اگه پیامی گم شد یا دوبار اومد، سیستم به هم نریزه.

</div>
-->

---
layout: default
class: sc
section: Data Storage
---

<div class="sc-kicker">Group 3 · Concepts 12–18</div>

# Group 3 — Data Storage

<div class="sc-lead">Storing, structuring, and accelerating access to application data.</div>

<div class="sc-grid-3 mt-4">
  <div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
    <div class="sc-kicker" style="margin-bottom: 0.6rem">Store</div>
    <div class="space-y-3">
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">12</span>Databases</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Match store to access pattern</div>
      </div>
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">13</span>SQL vs NoSQL</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Schema, ACID, joins vs scale</div>
      </div>
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">18</span>Blob Storage</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Large media &amp; object files</div>
      </div>
    </div>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="sc-kicker" style="color: #5eead4; margin-bottom: 0.6rem">Optimize</div>
    <div class="space-y-3">
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">14</span>Indexing</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Fast lookups via B-tree</div>
      </div>
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">15</span>Vertical Partitioning</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Split wide tables by usage</div>
      </div>
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">17</span>Denormalization</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Fewer joins, faster reads</div>
      </div>
    </div>
  </div>
  <div class="sc-card" style="border-color: rgba(251,113,133,0.45)">
    <div class="sc-kicker" style="color: #fb7185; margin-bottom: 0.6rem">Serve Fast</div>
    <div class="space-y-3">
      <div>
        <div class="sc-card-title" style="font-size: 1.15rem"><span class="num mr-2">16</span>Caching</div>
        <div class="sc-card-sub" style="font-size: 0.9rem">Keep hot data in fast memory</div>
      </div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

می‌رسیم به گروه سوم، Data Storage. یکی از مهم‌ترین بخش‌های هر تصمیم معماری.

هیچ دیتابیسی نیست که برای همه‌ی کارها بهترین باشه. همه‌چیز به context و الگوی دسترسی به داده بستگی داره. این ۷ تا مفهوم رو می‌تونیم توی سه دسته ببینیم. چطور داده رو ذخیره کنیم، چطور ساختار و خوندنش رو بهینه کنیم، و چطور با caching داده‌های پرمصرف رو خیلی سریع تحویل بدیم.

</div>
-->

---
layout: default
class: sc
section: Data Storage
---

<div class="sc-kicker">Data Storage · 12–13</div>

# Choosing the Right Data Store

<div class="grid grid-cols-4 gap-3 mt-2">
  <div class="sc-card" style="padding: 0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size: 1.05rem; color: #f4c14a">Relational</div>
    <div class="sc-card-sub" style="font-size: 0.88rem">PostgreSQL, MySQL</div>
  </div>
  <div class="sc-card" style="padding: 0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size: 1.05rem; color: #5eead4">Document</div>
    <div class="sc-card-sub" style="font-size: 0.88rem">MongoDB</div>
  </div>
  <div class="sc-card" style="padding: 0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size: 1.05rem; color: #fb7185">Key-Value</div>
    <div class="sc-card-sub" style="font-size: 0.88rem">Redis, DynamoDB</div>
  </div>
  <div class="sc-card" style="padding: 0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size: 1.05rem; color: #d8b4fe">Graph</div>
    <div class="sc-card-sub" style="font-size: 0.88rem">Neo4j</div>
  </div>
</div>

<div class="sc-grid-2 mt-4">
  <div class="sc-card" style="border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="color: #fde68a">SQL</div>
    <ul class="mt-2 space-y-1.5 text-base">
      <li>Structured, predefined schema</li>
      <li>ACID transactions &amp; strong integrity</li>
      <li>Complex joins across related tables</li>
    </ul>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="color: #99f6e4">NoSQL</div>
    <ul class="mt-2 space-y-1.5 text-base">
      <li>Flexible schema for evolving data</li>
      <li>Built for horizontal scaling</li>
      <li>Often favors eventual consistency</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

وقتی می‌خواید دیتابیس انتخاب کنید، اول مدل داده و الگوی دسترسی رو ببینید. Relational مثل PostgreSQL و MySQL برای داده‌های ساختاریافته و رابطه‌دار عالین. Document مثل MongoDB برای اسناد انعطاف‌پذیر. Key-Value مثل Redis و DynamoDB برای دسترسی خیلی سریع با کلید. Graph مثل Neo4j برای داده‌هایی که روابط پیچیده دارن.

مقایسه‌ی معروف SQL و NoSQL هم از همین‌جا میاد. اگه ساختار داده مشخصه، تراکنش ACID لازم دارید، و joinهای پیچیده می‌زنید، SQL انتخاب طبیعی‌تریه. اگه schema انعطاف‌پذیر می‌خواید، مقیاس‌پذیری افقی اولویتتونه، و eventual consistency براتون قابل قبوله، NoSQL به کار میاد. توی کار واقعی هم خیلی از سیستم‌ها هر دو رو کنار هم استفاده می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Data Storage
---

<div class="sc-kicker">Data Storage · 14–15</div>

# Reading Data Faster

<div class="sc-grid-2 mt-3">
  <div class="sc-card">
    <div class="sc-card-title" style="color: #f4c14a">Indexing</div>
    <div class="sc-card-sub">Avoid full table scans with fast lookups (usually B-tree)</div>
    <svg viewBox="0 0 380 120" class="sc-svg mt-3">
      <rect x="135" y="6" width="110" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
      <text x="190" y="25" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#fde68a">Index (B-tree)</text>
      <rect x="30" y="74" width="90" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#6d829b" stroke-width="1.5" />
      <text x="75" y="93" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Rows 1–100</text>
      <rect x="145" y="74" width="90" height="28" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2" />
      <text x="190" y="93" text-anchor="middle" style="font-size:12px" font-weight="700" fill="#a7f3d0">Row 142 ✓</text>
      <rect x="260" y="74" width="90" height="28" rx="8" fill="rgba(147,166,189,0.12)" stroke="#6d829b" stroke-width="1.5" />
      <text x="305" y="93" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Rows 201–300</text>
      <ScArrow :x1="160" :y1="34" :x2="85" :y2="72" color="#6d829b" :head="7" />
      <ScArrow :x1="190" :y1="34" :x2="190" :y2="72" color="#34d399" :head="7" />
      <ScArrow :x1="220" :y1="34" :x2="295" :y2="72" color="#6d829b" :head="7" />
    </svg>
    <div class="sc-chips mt-2">
      <span class="sc-chip good" style="font-size: 0.85rem">Faster reads</span>
      <span class="sc-chip bad" style="font-size: 0.85rem">Slower writes + extra space</span>
    </div>
  </div>
  <div class="sc-card">
    <div class="sc-card-title" style="color: #5eead4">Vertical Partitioning</div>
    <div class="sc-card-sub">Split wide tables by access pattern</div>
    <svg viewBox="0 0 380 120" class="sc-svg mt-3">
      <rect x="40" y="6" width="300" height="30" rx="8" fill="rgba(147,166,189,0.12)" stroke="#6d829b" stroke-width="1.6" />
      <text x="190" y="26" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#eaf0f8">Wide Users Table (all columns)</text>
      <ScArrow :x1="115" :y1="38" :x2="70" :y2="72" color="#5eead4" :head="7" />
      <ScArrow :x1="190" :y1="38" :x2="190" :y2="72" color="#5eead4" :head="7" />
      <ScArrow :x1="265" :y1="38" :x2="310" :y2="72" color="#5eead4" :head="7" />
      <rect x="18" y="74" width="104" height="34" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
      <text x="70" y="96" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#99f6e4">Profile</text>
      <rect x="138" y="74" width="104" height="34" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
      <text x="190" y="96" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#99f6e4">Auth</text>
      <rect x="258" y="74" width="104" height="34" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
      <text x="310" y="96" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#99f6e4">Billing</text>
    </svg>
    <div class="sc-chips mt-2">
      <span class="sc-chip teal" style="font-size: 0.85rem">Performance</span>
      <span class="sc-chip teal" style="font-size: 0.85rem">Security isolation</span>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

حالا چطور سرعت خوندن از دیتابیس رو بالا ببریم؟ اولین ابزار Indexing هست. بدون index، دیتابیس مجبوره کل جدول رو خط به خط بگرده. بهش می‌گن full table scan. با index، که معمولاً با ساختار B-tree پیاده می‌شه، مستقیم می‌ره سراغ ردیف مورد نظر.

ولی این کار مجانی نیست. هر وقت داده‌ای اضافه یا ویرایش بشه، indexها هم باید آپدیت بشن، و فضا هم می‌خورن. پس ایندکس گذاشتن روی همه‌ی ستون‌ها ایده‌ی بدیه. trade-off بین سرعت خوندن و هزینه‌ی نوشتن رو باید رعایت کنید.

تکنیک دوم Vertical Partitioning هست. وقتی یه جدول خیلی عریض دارید، ستون‌ها رو بر اساس الگوی دسترسی جدا می‌کنید. مثلاً جدول کاربران رو می‌شکنید به سه بخش: Profile، Auth و Billing. این کار سرعت queryها رو بالا می‌بره، داده‌های حساس‌تر رو بهتر ایزوله می‌کنه، و می‌ذاره هر بخش رو مستقل بهینه کنید.

</div>
-->

---
layout: default
class: sc
section: Data Storage
---

<div class="sc-kicker">Data Storage · 16–18</div>

# Optimizing Reads and Large Objects

<div class="sc-grid-3 mt-3">
  <div class="sc-card" style="border-color: rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="color: #fb7185">Caching</div>
    <div class="sc-card-sub">Cache-aside pattern</div>
    <ol class="mt-3 space-y-2 text-sm" style="color: #d5e0ee; list-style: decimal; padding-left: 1.2rem">
      <li>Read from <b>cache</b> first</li>
      <li>On miss, read from <b>DB</b></li>
      <li>Store result in <b>cache</b></li>
    </ol>
    <div class="mt-4 pt-3 text-xs muted" style="border-top: 1px solid #2a3f5c">
      Invalidation: TTL · Write-through · Write-behind
    </div>
  </div>
  <div class="sc-card" style="border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="color: #fde68a">Denormalization</div>
    <div class="sc-card-sub">Trade redundancy for read speed</div>
    <ul class="mt-3 space-y-2 text-sm">
      <li>Duplicate selected fields</li>
      <li>Fewer expensive <b>JOINs</b></li>
      <li>More update complexity &amp; redundancy</li>
    </ul>
    <div class="mt-4 pt-3 text-xs muted" style="border-top: 1px solid #2a3f5c">
      Best when reads vastly outnumber writes
    </div>
  </div>
  <div class="sc-card" style="border-color: rgba(251,146,60,0.45)">
    <div class="sc-card-title" style="color: #fdba74">Blob Storage</div>
    <div class="sc-card-sub">Object storage for large files</div>
    <svg viewBox="0 0 240 86" class="sc-svg mt-2">
      <ScGlyph kind="db" :x="55" :y="40" :scale="0.62" label="DB (URL)" :labelSize="12" />
      <ScGlyph kind="storage" :x="185" :y="40" :scale="0.62" label="Object Store" :labelSize="12" />
      <ScArrow :x1="55" :y1="40" :x2="185" :y2="40" :gap="28" color="#fb923c" dashed label="points to" :labelSize="11" :ly="-8" />
    </svg>
    <div class="mt-1 text-xs muted">
      Keep images, videos &amp; files out of the database
    </div>
  </div>
</div>

<!--
<div dir="rtl">

سه تا تکنیک مهم دیگه توی لایه‌ی داده: Caching، Denormalization و Blob Storage.

Caching یکی از قوی‌ترین بهینه‌سازی‌ها برای خوندنه. توی الگوی معروف cache-aside، اپلیکیشن اول cache رو چک می‌کنه. اگه نبود، یعنی cache miss، از دیتابیس می‌خونه و نتیجه رو برای دفعه‌ی بعد توی cache می‌ذاره. چالش اصلی invalidation هست. با روش‌هایی مثل TTL، write-through یا write-behind مدیریتش می‌کنیم.

Denormalization یعنی آگاهانه یه کم تکرار داده اضافه کنید تا مجبور نشید مدام JOIN سنگین بزنید. سرعت خوندن رو به دست میارید، ولی آپدیت کردن پیچیده‌تر می‌شه، چون باید چند جا رو هماهنگ نگه دارید.

و آخرش Blob Storage یا object storage. فایل‌های حجیم مثل عکس، ویدیو و سند رو مستقیم توی دیتابیس نمی‌ذاریم. فایل می‌ره توی object storage، و فقط URL یا آدرسش رو توی دیتابیس نگه می‌داریم.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Group 4 · Concepts 19–23</div>

# Group 4 — Scaling

<div class="sc-lead">Growing from one machine to a multi-node system as traffic and data rise.</div>

<svg viewBox="0 0 880 185" class="sc-svg mt-2">
  <ScGlyph kind="app" :x="90" :y="90" :scale="1.05" label="Single Node" sub="Vertical limit" />
  <ScArrow :x1="145" :y1="90" :x2="275" :y2="90" color="#6d829b" dashed label="Scale out" :ly="-12" />
  <ScGlyph kind="lb" :x="325" :y="90" :scale="0.95" label="Load Balancer" />
  <ScGlyph kind="app" :x="495" :y="42" :scale="0.68" labelPos="none" />
  <ScGlyph kind="app" :x="495" :y="138" :scale="0.68" labelPos="none" />
  <text x="495" y="176" text-anchor="middle" style="font-size:14px" font-weight="600" fill="#eaf0f8">App Fleet</text>
  <ScArrow :x1="325" :y1="90" :x2="495" :y2="42" :gap="30" color="#5eead4" />
  <ScArrow :x1="325" :y1="90" :x2="495" :y2="138" :gap="30" color="#5eead4" />
  <ScGlyph kind="db" :x="690" :y="42" :scale="0.68" label="Replicas" :labelSize="14" />
  <ScGlyph kind="db" :x="690" :y="138" :scale="0.68" label="Shards" :labelSize="14" />
  <ScArrow :x1="525" :y1="42" :x2="660" :y2="42" color="#f4c14a" />
  <ScArrow :x1="525" :y1="138" :x2="660" :y2="138" color="#f4c14a" />
</svg>

<div class="sc-chips mt-3">
  <span class="sc-chip"><span class="n">19</span>Vertical Scaling</span>
  <span class="sc-chip"><span class="n">20</span>Horizontal Scaling</span>
  <span class="sc-chip"><span class="n">21</span>Load Balancers</span>
  <span class="sc-chip"><span class="n">22</span>Replication</span>
  <span class="sc-chip"><span class="n">23</span>Sharding</span>
</div>

<!--
<div dir="rtl">

حالا فرض کنید سیستم محبوب شده. کاربر بیشتر شده، ترافیک رفته بالا، حجم داده رشد کرده. اینجاست که می‌ریم سراغ گروه چهارم: Scaling.

یه چیزی رو یادتون باشه. scaling فقط مخصوص app serverها نیست. هم لایه‌ی اپلیکیشن استراتژی می‌خواد، هم لایه‌ی دیتابیس. این ۵ تا مفهوم مسیر رشد از یه ماشین ساده تا یه سیستم چندگرهی رو نشون می‌دن.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scaling · 19–20</div>

# Scale Up or Scale Out?

<div class="sc-grid-2 mt-3">
  <div class="sc-card" style="border-color: rgba(165,180,252,0.45)">
    <div class="flex items-center justify-between">
      <div class="sc-card-title" style="color: #a5b4fc">Vertical Scaling (Scale Up)</div>
      <span class="sc-chip" style="font-size: 0.8rem; padding: 0.2rem 0.65rem">Bigger Machine</span>
    </div>
    <svg viewBox="0 0 380 95" class="sc-svg mt-2">
      <ScGlyph kind="app" :x="95" :y="48" :scale="0.65" labelPos="none" />
      <ScArrow :x1="135" :y1="48" :x2="220" :y2="48" color="#a5b4fc" label="Upgrade" :labelSize="12" :ly="-10" />
      <ScGlyph kind="app" :x="275" :y="48" :scale="1.15" labelPos="none" />
    </svg>
    <ul class="sc-list pros mt-2">
      <li class="item" style="font-size: 1rem">Simple — no code or architecture rewrite</li>
    </ul>
    <ul class="sc-list cons mt-2">
      <li class="item" style="font-size: 1rem">Hard hardware ceiling</li>
      <li class="item" style="font-size: 1rem">Single point of failure</li>
    </ul>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="flex items-center justify-between">
      <div class="sc-card-title" style="color: #5eead4">Horizontal Scaling (Scale Out)</div>
      <span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.2rem 0.65rem">More Machines</span>
    </div>
    <svg viewBox="0 0 380 95" class="sc-svg mt-2">
      <ScGlyph kind="app" :x="85" :y="48" :scale="0.72" labelPos="none" />
      <ScGlyph kind="app" :x="190" :y="48" :scale="0.72" labelPos="none" />
      <ScGlyph kind="app" :x="295" :y="48" :scale="0.72" labelPos="none" />
    </svg>
    <ul class="sc-list pros mt-2">
      <li class="item" style="font-size: 1rem">No practical fixed ceiling</li>
      <li class="item" style="font-size: 1rem">Better fault tolerance</li>
    </ul>
    <ul class="sc-list cons mt-2">
      <li class="item" style="font-size: 1rem">Higher complexity · requires stateless services</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

دو راه اصلی برای scale کردن داریم. Vertical Scaling یا Scale Up، و Horizontal Scaling یا Scale Out.

توی Vertical Scaling همون ماشین فعلی رو قوی‌تر می‌کنید. CPU و RAM بیشتر. اول کار جذابه، چون ساده‌ست و معماری رو پیچیده نمی‌کنه. ولی دو تا محدودیت جدی داره. یکی اینکه بالاخره به سقف سخت‌افزار می‌رسید. دوم اینکه هنوز یه single point of failure دارید. اگه همین یه ماشین بخوابه، کل سیستم از کار می‌افته.

برای همین سیستم‌های بزرگ می‌رن سمت Horizontal Scaling. به‌جای یه ماشین غول‌پیکر، تعداد ماشین‌ها رو زیاد می‌کنن. اینجا سقف ثابتی ندارید، تحمل خطا بهتره، ولی پیچیدگی بالاتر می‌ره. سرویس‌ها باید stateless باشن. یعنی session و وضعیت کاربر رو نباید توی حافظه‌ی یه سرور خاص نگه دارید. باید ببریدش روی یه shared session storage.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scaling · 21–23</div>

# Distributing Traffic and Data

<div class="sc-grid-3 mt-3">
  <div class="sc-card">
    <div class="sc-card-title" style="color: #5eead4">Load Balancer</div>
    <svg viewBox="0 0 240 90" class="sc-svg mt-2">
      <ScGlyph kind="lb" :x="45" :y="45" :scale="0.65" labelPos="none" />
      <ScGlyph kind="app" :x="185" :y="22" :scale="0.52" labelPos="none" />
      <ScGlyph kind="app" :x="185" :y="68" :scale="0.52" labelPos="none" />
      <ScArrow :x1="45" :y1="45" :x2="185" :y2="22" :gap="22" color="#5eead4" flow />
      <ScArrow :x1="45" :y1="45" :x2="185" :y2="68" :gap="22" color="#5eead4" flow />
    </svg>
    <ul class="mt-2 space-y-1.5 text-sm">
      <li>Round Robin &amp; Least Connections</li>
      <li>Continuous <b>health checks</b></li>
      <li>Scales traffic &amp; improves availability</li>
    </ul>
  </div>
  <div class="sc-card">
    <div class="sc-card-title" style="color: #f4c14a">Replication</div>
    <svg viewBox="0 0 240 90" class="sc-svg mt-2">
      <ScGlyph kind="db" :x="48" :y="45" :scale="0.62" label="Primary" :labelSize="11" />
      <ScGlyph kind="db" :x="188" :y="22" :scale="0.48" :dashed="true" labelPos="none" />
      <ScGlyph kind="db" :x="188" :y="68" :scale="0.48" :dashed="true" labelPos="none" />
      <ScArrow :x1="48" :y1="45" :x2="188" :y2="22" :gap="22" color="#f4c14a" dashed />
      <ScArrow :x1="48" :y1="45" :x2="188" :y2="68" :gap="22" color="#f4c14a" dashed />
    </svg>
    <ul class="mt-2 space-y-1.5 text-sm">
      <li>Primary handles <b>writes</b></li>
      <li>Replicas serve <b>reads</b> &amp; failover</li>
      <li class="rose">Watch for <b>replication lag</b></li>
    </ul>
  </div>
  <div class="sc-card">
    <div class="sc-card-title" style="color: #fb923c">Sharding</div>
    <svg viewBox="0 0 240 90" class="sc-svg mt-2">
      <ScGlyph kind="db" :x="48" :y="45" :scale="0.56" label="A–H" :labelSize="11" />
      <ScGlyph kind="db" :x="120" :y="45" :scale="0.56" label="I–P" :labelSize="11" />
      <ScGlyph kind="db" :x="192" :y="45" :scale="0.56" label="Q–Z" :labelSize="11" />
    </svg>
    <ul class="mt-2 space-y-1.5 text-sm">
      <li>Split data across multiple nodes</li>
      <li><b>Shard key</b> choice is critical</li>
      <li class="rose">Risk of <b>hot shards</b></li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

وقتی چند تا سرور دارید، باید ترافیک و داده رو بینشون پخش کنید.

توی لایه‌ی اپلیکیشن، Load Balancer ترافیک رو با الگوریتم‌هایی مثل Round Robin یا Least Connections بین سرورها پخش می‌کنه. با health check مداوم هم مطمئن می‌شه ترافیک نره سمت سرور خراب. پس هم scalability می‌ده، هم availability.

توی لایه‌ی دیتابیس، اول Replication. یه Primary همه‌ی writeها رو می‌گیره، چند تا Replica کپی داده رو نگه می‌دارن تا readها رو جواب بدن، و موقع خرابی برای failover آماده باشن. نکته‌ی ظریفش replication lag هست. یعنی ممکنه یه replica برای لحظاتی داده‌ی کمی قدیمی، یا همون stale، برگردونه.

اگه حجم نوشتن یا خودِ داده از توان یه ماشین بیشتر بشه، می‌ریم سراغ Sharding و داده رو بین چند نود تقسیم می‌کنیم. انتخاب shard key خیلی حیاتیه. اگه بد انتخاب بشه، یه نود بیش از حد شلوغ می‌شه. بهش می‌گن hot shard. علاوه بر این، sharding پیچیدگی عملیاتی داره، و queryهایی که از چند shard رد می‌شن دردسر خودشون رو دارن.

</div>
-->

---
layout: default
class: sc
section: Distributed Systems
---

<div class="sc-kicker">Group 5 · Concepts 24–26</div>

# Group 5 — Distributed Systems

<div class="sc-lead">When multiple machines cooperate, network partitions and failures are normal.</div>

<div class="sc-grid-3 mt-5">
  <div class="sc-card" style="border-color: rgba(251,113,133,0.45)">
    <div class="num">24</div>
    <div class="sc-card-title mt-1">CAP Theorem</div>
    <div class="sc-card-sub">Trade-off between Consistency and Availability under partition</div>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="num">25</div>
    <div class="sc-card-title mt-1">CDN</div>
    <div class="sc-card-sub">Edge caching close to users worldwide</div>
  </div>
  <div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
    <div class="num">26</div>
    <div class="sc-card-title mt-1">Idempotency</div>
    <div class="sc-card-sub">Safe retries without duplicate side effects</div>
  </div>
</div>

<!--
<div dir="rtl">

وقتی سیستم از یه ماشین می‌رسه به چند ماشین توی شبکه‌های مختلف، وارد دنیای Distributed Systems می‌شیم.

اینجا هماهنگ کردن سخت می‌شه. باید از اول فرض کنید خرابی سرور و قطع شدن شبکه اتفاق‌های عادی‌ان، نه استثنا. توی گروه پنجم سه تا از پایه‌ای‌ترین مفهوم‌های این دنیا رو مرور می‌کنیم: CAP Theorem، CDN و Idempotency.

</div>
-->

---
layout: default
class: sc
section: Distributed Systems
---

<div class="sc-kicker">Distributed Systems · 24–26</div>

# Core Distributed Systems Trade-offs

<div class="sc-grid-3 mt-3">
  <div class="sc-card" style="border-color: rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="color: #fb7185">CAP Theorem</div>
    <svg viewBox="0 0 240 105" class="sc-svg mt-2">
      <polygon points="120,12 42,92 198,92" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
      <text x="120" y="10" text-anchor="middle" style="font-size:12px" font-weight="700" fill="#fde68a">Consistency</text>
      <text x="36" y="103" text-anchor="middle" style="font-size:12px" font-weight="700" fill="#5eead4">Availability</text>
      <text x="200" y="103" text-anchor="middle" style="font-size:12px" font-weight="700" fill="#fb7185">Partition Tol.</text>
    </svg>
    <ul class="mt-2 space-y-1 text-sm">
      <li>Partitions are unavoidable</li>
      <li>Under partition, choose <b>CP</b> or <b>AP</b></li>
    </ul>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="color: #5eead4">CDN</div>
    <svg viewBox="0 0 240 105" class="sc-svg mt-2">
      <ScGlyph kind="user" :x="35" :y="48" :scale="0.52" label="User" :labelSize="11" />
      <ScGlyph kind="cache" :x="120" :y="48" :scale="0.56" label="Edge" :labelSize="11" />
      <ScGlyph kind="app" :x="205" :y="48" :scale="0.52" label="Origin" :labelSize="11" />
      <ScArrow :x1="35" :y1="48" :x2="120" :y2="48" :gap="22" color="#5eead4" flow />
      <ScArrow :x1="120" :y1="48" :x2="205" :y2="48" :gap="22" color="#6d829b" dashed label="miss" :labelSize="11" :ly="-8" />
    </svg>
    <ul class="mt-2 space-y-1 text-sm">
      <li>Edge caching near users</li>
      <li>Faster static &amp; media delivery</li>
    </ul>
  </div>
  <div class="sc-card" style="border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="color: #fde68a">Idempotency</div>
    <div class="mt-3 p-2.5 rounded-lg text-xs sc-mono" style="background: rgba(7,16,24,0.75); border: 1px solid #2a3f5c; color: #fde68a">
      POST /payments<br/>
      Idempotency-Key: ord_9842
    </div>
    <ul class="mt-3 space-y-1 text-sm">
      <li>Same request retried safely</li>
      <li>Essential for dangerous <b>POST</b>s</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

اول CAP Theorem. سه تا ویژگی داریم: Consistency، Availability و Partition Tolerance. توی سیستم توزیع‌شده، قطع ارتباط شبکه، یا همون partition، بالاخره پیش میاد. پس وقتی partition اتفاق می‌افته، باید بین CP و AP انتخاب کنید. یا Consistency رو نگه دارید و بخشی از درخواست‌ها رو رد کنید، یا Availability رو نگه دارید و بپذیرید که ممکنه داده‌ی کمی ناهماهنگ برگرده.

دوم CDN. محتوای استاتیک و مدیا رو روی سرورهای edge نزدیک کاربر cache می‌کنه. بار اول اگه cache miss بشه، از origin می‌گیره و روی edge ذخیره می‌کنه، تا کاربرهای بعدی همون منطقه خیلی سریع‌تر تحویل بگیرن.

سوم Idempotency. یعنی اگه یه درخواست به‌خاطر timeout یا مشکل شبکه دوباره فرستاده بشه، اثر تکراری نسازه. مخصوصاً برای درخواست‌های حساس مثل POST پرداخت یا ثبت سفارش، یه idempotency key می‌فرستیم تا سرور بفهمه این همون درخواست قبلیه و دوبار از حساب کاربر پول کم نکنه.

</div>
-->

---
layout: default
class: sc
section: Architecture Patterns
---

<div class="sc-kicker">Group 6 · Concepts 27–30</div>

# Group 6 — Architecture Patterns

<div class="sc-lead">Organizing large systems for separation of concerns and operational control.</div>

<div class="grid grid-cols-4 gap-4 mt-5">
  <div class="sc-card" style="border-color: rgba(165,180,252,0.45)">
    <div class="num">27</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">Microservices</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Independent services per capability</div>
  </div>
  <div class="sc-card" style="border-color: rgba(216,180,254,0.45)">
    <div class="num">28</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">Message Queues</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Async decoupling &amp; spike buffering</div>
  </div>
  <div class="sc-card" style="border-color: rgba(251,113,133,0.45)">
    <div class="num">29</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">Rate Limiting</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Protect APIs &amp; enforce fair use</div>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="num">30</div>
    <div class="sc-card-title mt-1" style="font-size: 1.15rem">API Gateway</div>
    <div class="sc-card-sub" style="font-size: 0.9rem">Single entry point &amp; shared policies</div>
  </div>
</div>

<!--
<div dir="rtl">

آخرین گروه Architecture Patterns هست. این ۴ تا الگو از همون building blockهای قبلی استفاده می‌کنن تا سیستم‌های بزرگ قابل نگهداری، ایمن، و قابل کنترل بمونن.

تمرکز اینجاست روی separation of concerns و کنترل عملیاتی. چطور سرویس‌ها رو از هم جدا کنیم، چطور کار زمان‌بر رو غیرهمزمان کنیم، و چطور ورودی سیستم رو محافظت کنیم و یه جا جمعش کنیم.

</div>
-->

---
layout: default
class: sc
section: Architecture Patterns
---

<div class="sc-kicker">Architecture · 27–30</div>

# Organizing Large Systems

<svg viewBox="0 0 880 155" class="sc-svg mt-1">
  <ScGlyph kind="user" :x="55" :y="78" :scale="0.72" label="Clients" :labelSize="14" />
  <ScGlyph kind="lb" :x="220" :y="78" :scale="0.78" label="API Gateway" sub="Auth · Route · Limit" :labelSize="14" />
  <ScGlyph kind="app" :x="425" :y="38" :scale="0.6" label="Service A" :labelSize="13" />
  <ScGlyph kind="app" :x="425" :y="118" :scale="0.6" label="Service B" :labelSize="13" />
  <ScGlyph kind="queue" :x="625" :y="78" :scale="0.72" label="Message Queue" :labelSize="14" />
  <ScGlyph kind="worker" :x="815" :y="78" :scale="0.72" label="Async Consumers" :labelSize="14" />
  <ScArrow :x1="55" :y1="78" :x2="220" :y2="78" :gap="32" color="#7dd3fc" flow />
  <ScArrow :x1="220" :y1="78" :x2="425" :y2="38" :gap="28" color="#5eead4" />
  <ScArrow :x1="220" :y1="78" :x2="425" :y2="118" :gap="28" color="#5eead4" />
  <ScArrow :x1="425" :y1="118" :x2="625" :y2="78" :gap="28" color="#d8b4fe" flow />
  <ScArrow :x1="625" :y1="78" :x2="815" :y2="78" :gap="32" color="#34d399" flow />
</svg>

<div class="grid grid-cols-4 gap-3 mt-2">
  <div class="sc-card" style="padding: 0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size: 1rem; color: #a5b4fc">Microservices</div>
    <div class="sc-card-sub" style="font-size: 0.84rem">Deploy &amp; scale independently; adds distributed complexity</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size: 1rem; color: #d8b4fe">Message Queues</div>
    <div class="sc-card-sub" style="font-size: 0.84rem">Decouple producers &amp; consumers; buffer traffic spikes</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size: 1rem; color: #fb7185">Rate Limiting</div>
    <div class="sc-card-sub" style="font-size: 0.84rem">Fair usage &amp; abuse protection; returns <code class="sc-mono">429</code></div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size: 1rem; color: #5eead4">API Gateway</div>
    <div class="sc-card-sub" style="font-size: 0.84rem">Single entry point: auth, routing, rate limit, transform</div>
  </div>
</div>

<!--
<div dir="rtl">

ببینید این ۴ تا الگو چطور کنار هم می‌شینن.

توی Microservices، به‌جای یه monolith بزرگ، سیستم رو بر اساس قابلیت‌های کسب‌وکار می‌شکنید به سرویس‌های مستقل. هر تیم می‌تونه سرویس خودش رو جدا deploy و scale کنه. در عوض با پیچیدگی ارتباط شبکه‌ای و دیباگ کردن سیستم توزیع‌شده طرفی.

وقتی یه سرویس نباید منتظر کار زمان‌بر سرویس بعدی بمونه، از Message Queue استفاده می‌کنیم. این صف producer و consumer رو از هم جدا می‌کنه، موج ناگهانی ترافیک رو جذب می‌کنه، و جریان async رو ممکن می‌کنه.

Rate Limiting یه لایه‌ی محافظتیه برای جلوگیری از سوءاستفاده و حفظ استفاده‌ی منصفانه. وقتی کاربر از حد مجازش رد بشه، جواب `429 Too Many Requests` می‌گیره.

و آخرش API Gateway. یه نقطه‌ی ورود واحد جلوی همه‌ی سرویس‌ها می‌سازه تا کارهای مشترک مثل احراز هویت، routing، rate limiting و تبدیل درخواست‌ها یک‌جا جمع بشه، و کار clientها هم ساده‌تر بشه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Putting It Together</div>

# A Reusable Mental Model

<div class="sc-lead">Not a list to recite — a checklist to match against real constraints.</div>

<svg viewBox="0 0 880 180" class="sc-svg mt-4">
  <g>
    <rect x="8" y="34" width="126" height="96" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="71" y="74" text-anchor="middle" style="font-size:19px" font-weight="700" fill="#7dd3fc">Connect</text>
    <text x="71" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Networking</text>
  </g>
  <ScArrow :x1="136" :y1="82" :x2="156" :y2="82" color="#6d829b" :head="7" />
  <g v-click="1">
    <rect x="158" y="34" width="136" height="96" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="226" y="74" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#5eead4">Communicate</text>
    <text x="226" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">APIs</text>
  </g>
  <ScArrow v-click="1" :x1="296" :y1="82" :x2="316" :y2="82" color="#6d829b" :head="7" />
  <g v-click="2">
    <rect x="318" y="34" width="122" height="96" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="379" y="74" text-anchor="middle" style="font-size:19px" font-weight="700" fill="#f4c14a">Store</text>
    <text x="379" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Data Storage</text>
  </g>
  <ScArrow v-click="2" :x1="442" :y1="82" :x2="462" :y2="82" color="#6d829b" :head="7" />
  <g v-click="3">
    <rect x="464" y="34" width="118" height="96" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="523" y="74" text-anchor="middle" style="font-size:19px" font-weight="700" fill="#a5b4fc">Scale</text>
    <text x="523" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Scaling</text>
  </g>
  <ScArrow v-click="3" :x1="584" :y1="82" :x2="604" :y2="82" color="#6d829b" :head="7" />
  <g v-click="4">
    <rect x="606" y="34" width="126" height="96" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="669" y="74" text-anchor="middle" style="font-size:19px" font-weight="700" fill="#fb7185">Distribute</text>
    <text x="669" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Distributed</text>
  </g>
  <ScArrow v-click="4" :x1="734" :y1="82" :x2="754" :y2="82" color="#6d829b" :head="7" />
  <g v-click="5">
    <rect x="756" y="34" width="118" height="96" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="815" y="74" text-anchor="middle" style="font-size:19px" font-weight="700" fill="#d8b4fe">Organize</text>
    <text x="815" y="102" text-anchor="middle" style="font-size:12px" fill="#93a6bd">Architecture</text>
  </g>
</svg>

<!--
<div dir="rtl">

اگه بخوایم کل این ۳۰ تا مفهوم رو توی یه خط جمع کنیم، به این مدل ذهنی ۶ مرحله‌ای می‌رسیم: Connect، Communicate، Store، Scale، Distribute و Organize.

توی مصاحبه‌ی System Design و پروژه‌ی واقعی، هدف این نیست که اسم هر ۳۰ تا مفهوم رو پشت هم ردیف کنید. هدف اینه که مثل یه چک‌لیست ازشون استفاده کنید، و بر اساس محدودیت‌ها و نیاز واقعی مسئله، دقیقاً همون building blockهایی رو انتخاب کنید که واقعاً لازمن.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Apply the Model</div>

# Which Concepts Would You Reach For First?

<div class="sc-grid-2 mt-4">
  <div v-click="1" class="sc-card" style="border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="color: #fde68a">For a read-heavy app?</div>
    <div class="sc-card-sub">Think caching, indexing, read replicas, denormalization…</div>
  </div>
  <div v-click="2" class="sc-card" style="border-color: rgba(125,211,252,0.45)">
    <div class="sc-card-title" style="color: #7dd3fc">For real-time updates?</div>
    <div class="sc-card-sub">Think WebSockets vs webhooks and stateful scaling…</div>
  </div>
  <div v-click="3" class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="sc-card-title" style="color: #5eead4">For global users?</div>
    <div class="sc-card-sub">Think DNS, latency, CDNs, edge caching…</div>
  </div>
  <div v-click="4" class="sc-card" style="border-color: rgba(216,180,254,0.45)">
    <div class="sc-card-title" style="color: #d8b4fe">For many independent teams?</div>
    <div class="sc-card-sub">Think microservices, API gateway, message queues…</div>
  </div>
</div>

<!--
<div dir="rtl">

برای جمع کردن بحث، یه تمرین کوتاه براتون دارم. ببینید توی هر کدوم از این چهار تا سناریو، اول دستت می‌ره سمت کدوم مفهوم‌ها.

یه اپ read-heavy؟ آپدیت‌های real-time؟ کاربرهایی که توی کل دنیا پخشن؟ یا وقتی چند تیم مستقل قراره هم‌زمان روی یه سیستم بزرگ کار کنن؟

وقتی یه مسئله‌ی بزرگ System Design رو می‌شکنید به این الگوهای تکرارشونده، دیگه ترسناک نیست. منطقی و قابل مدیریته. ممنون که تا اینجا همراه بودید. توی جلسه‌های بعدی هر کدوم از این بحث‌ها رو عمیق‌تر باز می‌کنیم.

</div>
-->
