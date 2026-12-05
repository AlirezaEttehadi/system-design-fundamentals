---
theme: default
title: Sidecar Pattern
info: |
  Sidecar Pattern — System Design Fundamentals, Session 89.
  A Persian-narrated educational video covering cross-cutting repetition in
  polyglot systems, the sidecar concept, Kubernetes shared-pod mechanics,
  log shipping, proxy, and secrets/config examples, ambassador and adapter
  variations, lifecycle ordering, native Kubernetes sidecars (1.29+),
  benefits and costs, library vs sidecar vs node agent, design principles,
  and adoption guidance.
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
  ogTitle: Sidecar Pattern
  ogDescription: Adding supporting capabilities without modifying application code
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 89</div>
<h1 style="font-size: 2.85rem; line-height: 1.05">Sidecar<br><span style="color:#99f6e4">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Adding supporting capabilities<br>without modifying application code</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="380" height="220" rx="18" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="8 5" />
    <text x="230" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Shared boundary · Pod</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="70" y="110" width="150" height="120" rx="14" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="145" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <text x="145" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">main container</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="250" y="125" width="140" height="90" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
    <text x="320" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Sidecar</text>
    <text x="320" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">helper</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <path d="M220 170 H250" stroke="#f4c14a" stroke-width="2.2" fill="none" />
    <circle cx="220" cy="170" r="3.5" fill="#f4c14a" />
    <circle cx="250" cy="170" r="3.5" fill="#f4c14a" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی هشتاد و نهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوی ⁨Sidecar⁩ است: چطور قابلیت‌های پشتیبانی را بدون دست‌کاری کد برنامه به سرویس‌ها اضافه کنیم.

در سیستم‌های توزیع‌شده و میکروسرویس، کارهایی مثل ارسال لاگ، گرفتن سکرت، متریک، و رمزنگاری ترافیک در تقریباً همه‌ی سرویس‌ها تکرار می‌شوند. اگر این کارها را داخل هر برنامه بنویسیم، با تکرار، ناسازگاری، و دردسر سیستم‌های قدیمی روبه‌رو می‌شویم.

در حدود دوازده تا پانزده دقیقه‌ی آینده، از همین مشکل شروع می‌کنیم، خود الگو و مکانیک ⁨Kubernetes⁩ را می‌بینیم، مثال‌های واقعی مثل لاگ، پراکسی، و سکرت را مرور می‌کنیم، سپس تغییرات ⁨Ambassador⁩ و ⁨Adapter⁩، چرخه‌ی عمر، مزایا و هزینه‌ها، و مقایسه‌ی ⁨Library⁩ با ⁨Sidecar⁩ و ⁨Node Agent⁩ را جمع می‌کنیم. بیایید از مشکل شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Problem</div>

# Every Service Needs the Same Supporting Tasks

<div class="sc-lead"><b>Logging · Secrets · Metrics · TLS encryption</b> — reimplemented per language</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="200" height="260" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="130" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Java</text>
    <rect x="55" y="80" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="104" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Logging</text>
    <rect x="55" y="128" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="152" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Secrets</text>
    <rect x="55" y="176" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metrics</text>
    <rect x="55" y="224" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="248" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TLS encryption</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="250" y="20" width="200" height="260" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="350" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Go</text>
    <rect x="275" y="80" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="104" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Logging</text>
    <rect x="275" y="128" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="152" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Secrets</text>
    <rect x="275" y="176" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metrics</text>
    <rect x="275" y="224" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="350" y="248" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TLS encryption</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="470" y="20" width="200" height="260" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="570" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Python</text>
    <rect x="495" y="80" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="570" y="104" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Logging</text>
    <rect x="495" y="128" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="570" y="152" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Secrets</text>
    <rect x="495" y="176" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="570" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metrics</text>
    <rect x="495" y="224" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="570" y="248" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TLS encryption</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="690" y="20" width="200" height="260" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="790" y="55" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Node.js</text>
    <rect x="715" y="80" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="104" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Logging</text>
    <rect x="715" y="128" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="152" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Secrets</text>
    <rect x="715" y="176" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Metrics</text>
    <rect x="715" y="224" width="150" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="248" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TLS encryption</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تقریباً هر سرویس به مجموعه‌ای از کارهای پشتیبانی نیاز دارد: ارسال لاگ، گرفتن سکرت، افشای متریک، و رمزنگاری ترافیک. وقتی تیم‌ها این قابلیت‌ها را داخل خود برنامه می‌سازند، باید برای هر زبان—جاوا، ⁨Go⁩، پایتون، ⁨Node.js⁩—دوباره پیاده‌سازی کنند.

نتیجه تکراری‌ست که گران تمام می‌شود: آپگریدها هم‌زمان و یکنواخت نیستند، رفتار سرویس‌ها کم‌کم از هم فاصله می‌گیرد، و برای نرم‌افزارهای قدیمی یا شخص‌ثالث که کدشان را به‌راحتی نمی‌توان تغییر داد، تقریباً بن‌بست است.

پس سؤال معماری این می‌شود: چطور همان قابلیت‌های پشتیبانی را یک‌بار بسازیم و کنار هر سرویس بچسبانیم، بدون اینکه زبان برنامه یا کد اصلی را عوض کنیم؟ اسلاید بعد خود الگوی ⁨Sidecar⁩ را معرفی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition</div>

# Separate Helper Process, Shared Lifecycle

<div class="sc-lead"><b>Attached per instance</b> · Separate container/process · Language-agnostic</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="220" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="120" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Motorcycle analogy</text>
    <ellipse cx="85" cy="180" rx="40" ry="40" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
    <text x="85" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">App</text>
    <ellipse cx="155" cy="185" rx="28" ry="28" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
    <text x="155" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Side</text>
    <text x="120" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:11px">attached · shared fate</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="560" y="35" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Each instance gets its own sidecar</text>
    <rect x="260" y="55" width="200" height="210" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="360" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Instance 1</text>
    <rect x="285" y="105" width="150" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="360" y="136" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order Service</text>
    <rect x="285" y="175" width="150" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="360" y="206" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Sidecar</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="55" width="200" height="210" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="580" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Instance 2</text>
    <rect x="505" y="105" width="150" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="580" y="136" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order Service</text>
    <rect x="505" y="175" width="150" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="580" y="206" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Sidecar</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="700" y="55" width="200" height="210" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" />
    <text x="800" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Instance 3</text>
    <rect x="725" y="105" width="150" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="800" y="136" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order Service</text>
    <rect x="725" y="175" width="150" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="800" y="206" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Sidecar</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی ⁨Sidecar⁩ مثل جعبه‌ی کناری موتورسیکلت است: به برنامه چسبیده، با آن شروع و متوقف می‌شود، اما واحد جداگانه‌ای است. کمک‌کننده کنار هر نمونه‌ی برنامه اجرا می‌شود—نه داخل فرایند برنامه، و نه یک بار برای کل کلاستر.

چون برنامه‌ی جداست، می‌تواند با زبان دیگری نوشته شود و زمان‌بندی انتشار خودش را داشته باشد. یک ⁨sidecar⁩ می‌تواند به سرویس‌های جاوا، ⁨Go⁩، پایتون و ⁨Node.js⁩ همزمان خدمت بدهد.

نکته‌ی کلیدی: هر نمونه، ⁨sidecar⁩ خودش را دارد. در اسلاید بعد می‌بینیم ⁨Kubernetes⁩ چطور با اشتراک شبکه و فضای ذخیره‌سازی داخل یک ⁨Pod⁩ این الگو را ممکن می‌کند.

</div>
-->

---
layout: default
class: sc
section: Kubernetes
---

<div class="sc-kicker">Kubernetes Mechanics</div>

# Kubernetes Pod: Two Containers, Shared Context

<div class="sc-lead"><b>localhost</b> networking · Shared volumes · Separate images &amp; resource limits</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="20" width="800" height="260" rx="18" fill="rgba(21,35,56,0.75)" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="8 5" />
    <text x="460" y="50" text-anchor="middle" fill="#93a6bd" style="font-size:14px" font-weight="700">Pod · same machine · shared network namespace</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="100" y="80" width="240" height="160" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="220" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <text x="220" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Container</text>
    <text x="220" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own image · own limits</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="580" y="80" width="240" height="160" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="700" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Sidecar</text>
    <text x="700" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Container</text>
    <text x="700" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">own image · own limits</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="360" y="95" width="200" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="128" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">localhost</text>
    <rect x="360" y="170" width="200" height="55" rx="10" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="460" y="195" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">Shared volume</text>
    <text x="460" y="213" text-anchor="middle" fill="#93a6bd" style="font-size:11px">emptyDir / in-memory</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Kubernetes⁩ یک ⁨Pod⁩ می‌تواند چند کانتینر را روی یک ماشین میزبانی کند. این کانتینرها فضای نام شبکه را به اشتراک می‌گذارند؛ پس روی ⁨localhost⁩ با هم حرف می‌زنند و تأخیر شبکه بینشان خیلی کم است.

همچنین می‌توانند فضای ذخیره‌سازی مشترک داشته باشند—مثلاً یک دایرکتوری مشترک یا حجم درون‌حافظه‌ای. در عین حال، هر کانتینر ایمیج خودش و محدودیت ⁨CPU⁩ و حافظه‌ی خودش را دارد.

همین ترکیب—شبکه‌ی محلی سریع، فایل مشترک، و جدا بودن فرایند و منابع—پایه‌ی فنی الگوی ⁨Sidecar⁩ در ارکستریشن کانتینر است. حالا سه مثال عملی را می‌بینیم؛ اول ارسال لاگ.

</div>
-->

---
layout: default
class: sc
section: Logs
---

<div class="sc-kicker">Example 1 · Logging</div>

# Offloading Log Processing and Export

<div class="sc-lead"><b>App writes to disk</b> → Sidecar reads &amp; enriches → Forward to central store</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="200" height="140" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="140" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Application</text>
    <text x="140" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">writes lines</text>
    <text x="140" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">image untouched</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="140" :y1="180" :x2="140" :y2="230" color="#fb923c" :width="2" :gap1="4" :gap2="4" />
    <rect x="40" y="235" width="200" height="45" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="140" y="263" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">app.log · shared volume</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="240" :y1="257" :x2="340" :y2="257" color="#fb923c" :width="1.8" :gap1="4" :gap2="6" />
    <ScArrow :x1="340" :y1="257" :x2="340" :y2="160" color="#fb923c" :width="1.8" :gap1="4" :gap2="6" />
    <rect x="300" y="40" width="220" height="140" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="410" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Fluent Bit sidecar</text>
    <text x="410" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">read · parse · enrich</text>
    <text x="410" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service / pod metadata</text>
    <text x="410" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">batch · retry · auth</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :x1="520" :y1="110" :x2="650" :y2="110" color="#5eead4" :width="2" :gap1="4" :gap2="20" />
    <ScGlyph kind="storage" :x="720" :y="110" :scale="0.7" label="Elasticsearch" :labelSize="12" />
    <text x="720" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">central log store</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مثال ارسال لاگ، برنامه فقط خطوط را روی یک فایل مشترک مثل ⁨app.log⁩ می‌نویسد. ⁨sidecar⁩ای مثل ⁨Fluent Bit⁩ فایل را می‌خواند، پارس می‌کند، با متادیتای سرویس و نام ⁨Pod⁩ غنی می‌کند، و با ⁨batching⁩، تلاش مجدد، و احراز هویت به مخزن مرکزی مثل ⁨Elasticsearch⁩ می‌فرستد.

نکته‌ی مهم: کد برنامه و ایمیج آن دست‌نخورده می‌مانند. برنامه اصلاً لازم نیست از ⁨Elasticsearch⁩ یا ⁨Fluent Bit⁩ خبر داشته باشد؛ پیچیدگی ارسال، تلاش مجدد، و احراز هویت داخل ⁨sidecar⁩ جمع شده است.

این دقیقاً همان جداسازی نگرانی‌هاست که الگوی ⁨Sidecar⁩ وعده می‌دهد. مثال بعدی روی مسیر درخواست می‌نشیند: پراکسی شبکه.

</div>
-->

---
layout: default
class: sc
section: Proxy
---

<div class="sc-kicker">Example 2 · Network Proxy</div>

# Request-Path Mediation

<div class="sc-lead"><b>mTLS encryption</b> · Timeouts &amp; retries · Metrics collection</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="50" width="280" height="200" rx="16" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="170" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Order Pod</text>
    <rect x="55" y="100" width="110" height="70" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="110" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Order</text>
    <rect x="185" y="100" width="100" height="70" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="235" y="142" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Envoy</text>
    <text x="170" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">plain → localhost</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="310" :y1="135" :x2="430" :y2="135" color="#f4c14a" :width="2.2" :gap1="4" :gap2="6" />
    <text x="370" y="120" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">mTLS</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="435" y="50" width="280" height="200" rx="16" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="575" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Payment Pod</text>
    <rect x="460" y="100" width="100" height="70" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="510" y="142" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Envoy</text>
    <rect x="580" y="100" width="110" height="70" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="635" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">Payment</text>
    <text x="575" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">decrypt → app</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="750" y="90" width="150" height="120" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="825" y="135" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Mesh</text>
    <text x="825" y="160" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">control</text>
    <text x="825" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">plane</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مثال پراکسی شبکه، ترافیک ورودی و خروجی از یک ⁨sidecar proxy⁩ مثل ⁨Envoy⁩ عبور می‌کند. برنامه روی ⁨localhost⁩ ترافیک ساده می‌فرستد؛ پراکسی رمزنگاری ⁨mTLS⁩، ⁨timeout⁩، تلاش مجدد، و جمع‌آوری متریک را انجام می‌دهد.

همین ایده پایه‌ی بسیاری از ⁨service mesh⁩هاست که با یک ⁨control plane⁩ مرکزی هماهنگ می‌شوند. اما حتی برای یک برنامه‌ی تکی هم مفید است—مثلاً افزودن ⁨TLS⁩ به یک سرویس ⁨HTTP⁩ قدیمی بدون تغییر کد.

چون پراکسی روی مسیر زنده‌ی درخواست می‌نشیند، پیکربندی اشتباه یا کمبود حافظه در آن ریسک عملیاتی بیشتری از یک ارسال‌کننده‌ی لاگ دارد. مثال سوم: سکرت و پیکربندی پویا.

</div>
-->

---
layout: default
class: sc
section: Secrets
---

<div class="sc-kicker">Example 3 · Secrets &amp; Config</div>

# Decoupling Secret Management

<div class="sc-lead"><b>Authenticate</b> → Write to in-memory volume → App reads local file</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="db" :x="90" :y="140" :scale="0.65" label="HashiCorp Vault" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="150" :y1="140" :x2="280" :y2="140" color="#f4c14a" :width="2" :gap1="24" :gap2="6" />
    <text x="215" y="125" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">auth · fetch</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="290" y="40" width="360" height="220" rx="16" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-dasharray="7 4" />
    <text x="470" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Pod</text>
    <rect x="320" y="95" width="140" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="390" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Vault Agent</text>
    <text x="390" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">renew · rotate</text>
    <rect x="490" y="95" width="140" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="560" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Application</text>
    <text x="560" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reads file path</text>
    <rect x="380" y="210" width="180" height="35" rx="8" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="470" y="233" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">in-memory volume</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="700" y="90" width="190" height="120" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="795" y="135" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Same idea for</text>
    <text x="795" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">central config</text>
    <text x="795" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">watch → update files</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در این جریان، یک ⁨sidecar agent⁩ مثل ⁨HashiCorp Vault Agent⁩ با ⁨Vault⁩ احراز هویت می‌کند، سکرت را می‌گیرد، و روی یک حجم درون‌حافظه‌ی مشترک می‌نویسد. برنامه فقط از یک مسیر فایل محلی می‌خواند.

⁨sidecar⁩ تمدید، چرخش، و دریافت دوباره‌ی سکرت را مدیریت می‌کند. همین الگو برای پیکربندی مرکزی هم کار می‌کند: ⁨sidecar⁩ پیکربندی را می‌پاید و فایل‌های محلی را به‌روز می‌کند.

مزیت بزرگ این است که تیم‌ها مجبور نیستند ⁨SDK⁩ پیچیده‌ی ⁨Vault⁩ یا منطق چرخش را در چند زبان تکرار کنند. برنامه فقط فایل می‌خواند. حالا دو نوع مرتبط را می‌بینیم: ⁨Ambassador⁩ و ⁨Adapter⁩.

</div>
-->

---
layout: default
class: sc
section: Ambassador
---

<div class="sc-kicker">Variation · Ambassador</div>

# Ambassador: Outbound Proxy

<div class="sc-lead"><b>Hiding external complexity behind <code>localhost</code></b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="180" height="140" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="130" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Application</text>
    <text x="130" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">localhost:5432</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="220" :y1="150" :x2="320" :y2="150" color="#5eead4" :width="2" :gap1="4" :gap2="6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="325" y="70" width="220" height="160" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="435" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Ambassador</text>
    <text x="435" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">shard routing</text>
    <text x="435" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">outbound proxy</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="545" :y1="110" :x2="680" :y2="70" color="#f4c14a" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="545" :y1="150" :x2="700" :y2="150" color="#f4c14a" :width="1.7" :gap1="4" :gap2="18" />
    <ScArrow :x1="545" :y1="190" :x2="680" :y2="230" color="#f4c14a" :width="1.7" :gap1="4" :gap2="18" />
    <ScGlyph kind="db" :x="740" :y="60" :scale="0.42" label="Shard 1" :labelSize="11" />
    <ScGlyph kind="db" :x="760" :y="150" :scale="0.42" label="Shard 2" :labelSize="11" />
    <ScGlyph kind="db" :x="740" :y="240" :scale="0.42" label="Shard 3" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گونه‌ی ⁨Ambassador⁩ یک پراکسی خروجی است که برنامه را در برابر سیستم‌های بیرونی نمایندگی می‌کند. برنامه فقط به چیزی مثل ⁨localhost:5432⁩ وصل می‌شود؛ ⁨Ambassador⁩ منطق مسیریابی شارد پایگاه‌داده، توپولوژی سرویس، یا استخر اتصال را پنهان می‌کند.

برنامه فکر می‌کند با یک پایگاه‌داده‌ی ساده حرف می‌زند، در حالی که پیچیدگی واقعی بیرون از کد دامنه مانده است. این همان ایده‌ی «ساده‌سازی تماس‌های خارجی» است.

پس جهت حرکت اینجا از برنامه به بیرون است. گونه‌ی بعدی برعکس عمل می‌کند: چیزی که برنامه به بیرون نشان می‌دهد را استاندارد می‌کند.

</div>
-->

---
layout: default
class: sc
section: Adapter
---

<div class="sc-kicker">Variation · Adapter</div>

# Adapter: Inbound Standardizer

<div class="sc-lead"><b>Translating application output to system standards</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="220" height="160" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="150" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Legacy App</text>
    <text x="150" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">custom metrics</text>
    <text x="150" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">non-standard format</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="260" :y1="150" :x2="360" :y2="150" color="#5eead4" :width="2" :gap1="4" :gap2="6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="365" y="70" width="240" height="160" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="485" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Adapter sidecar</text>
    <text x="485" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">translate → Prometheus</text>
    <text x="485" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exposes /metrics</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="605" :y1="150" :x2="720" :y2="150" color="#f4c14a" :width="2" :gap1="4" :gap2="20" />
    <rect x="725" y="90" width="160" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="805" y="140" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Prometheus</text>
    <text x="805" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">scrapes</text>
    <text x="805" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">standard format</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گونه‌ی ⁨Adapter⁩ یک مترجم ورودی است: چیزی که برنامه به بقیه‌ی سیستم نشان می‌دهد را استاندارد می‌کند. مثلاً یک برنامه‌ی قدیمی متریک سفارشی دارد؛ ⁨Adapter sidecar⁩ آن را می‌خواند و یک endpoint مثل ⁨/metrics⁩ را در قالب ⁨Prometheus⁩ در اختیار می‌گذارد تا سیستم پایش بتواند آن را جمع کند.

برنامه تغییر نمی‌کند؛ سیستم اطراف است که از طریق ⁨sidecar⁩ با خروجی استاندارد روبه‌رو می‌شود. این برای سرویس‌های قدیمی یا شخص‌ثالث که نمی‌توان کدشان را عوض کرد، بسیار کاربردی است.

پس ⁨Ambassador⁩ به بیرون ساده می‌کند و ⁨Adapter⁩ به داخل استاندارد می‌کند. اسلاید بعد هر سه را کنار هم می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Variations
---

<div class="sc-kicker">Variations Summary</div>

# Three Related Roles

<div class="sc-lead">Direction and purpose distinguish the terms</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.05rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.1rem">General Sidecar</div>
<div class="mt-3 text-sm" style="color:#93a6bd">Either direction</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Adds a supporting task</div>
<div class="mt-3 text-sm muted">Log shipper · Vault agent</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:1rem 1.05rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Ambassador</div>
<div class="mt-3 text-sm" style="color:#93a6bd">Outbound</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Simplifies external calls</div>
<div class="mt-3 text-sm muted">Sharded DB proxy</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding:1rem 1.05rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Adapter</div>
<div class="mt-3 text-sm" style="color:#93a6bd">Inbound</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Standardizes interface / output</div>
<div class="mt-3 text-sm muted">Metrics converter</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.4s">
    <text x="160" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Auxiliary helper</text>
    <text x="460" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">App → Outside</text>
    <text x="760" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Outside → App surface</text>
    <rect x="60" y="60" width="200" height="8" rx="4" fill="#a5b4fc" />
    <rect x="360" y="60" width="200" height="8" rx="4" fill="#5eead4" />
    <rect x="660" y="60" width="200" height="8" rx="4" fill="#f4c14a" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این سه اصطلاح را در مصاحبه‌ها و بحث‌های معماری زیاد می‌شنوید؛ تفاوت اصلی در جهت و نقش است. ⁨Sidecar⁩ عمومی می‌تواند در هر دو جهت کمک کند و یک کار پشتیبانی اضافه می‌کند—مثل ارسال لاگ یا ⁨Vault agent⁩.

⁨Ambassador⁩ خروجی است و تماس‌های خارجی را ساده می‌کند. ⁨Adapter⁩ ورودی است و خروجی یا رابط برنامه را با استاندارد سیستم هم‌تراز می‌کند.

همه‌شان کمک‌کننده‌ی هم‌مکان‌اند، اما سؤال طراحی فرق می‌کند: کار پشتیبانی اضافه می‌کنید، تماس بیرونی را پنهان می‌کنید، یا سطح بیرونی برنامه را استاندارد می‌کنید؟ حالا به چالش‌های چرخه‌ی عمر می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Lifecycle Challenges</div>

# The Order of Life and Death

<div class="sc-lead">Startup races · Shutdown drains · Batch job completion</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="280" height="240" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="170" y="65" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Startup</text>
    <text x="170" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">App ready first</text>
    <text x="170" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Proxy still starting</text>
    <text x="170" y="190" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Early network calls fail</text>
    <text x="170" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">race on boot</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="330" y="30" width="280" height="240" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="470" y="65" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Shutdown</text>
    <text x="470" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Proxy exits first</text>
    <text x="470" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">App still draining</text>
    <text x="470" y="190" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">In-flight traffic drops</text>
    <text x="470" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">race on stop</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="630" y="30" width="260" height="240" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="760" y="65" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Batch / Job</text>
    <text x="760" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Main container exits</text>
    <text x="760" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Sidecar keeps running</text>
    <text x="760" y="190" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Pod never completes</text>
    <text x="760" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Job stuck</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هم‌زیستی برنامه و ⁨sidecar⁩ سه رقابت کلاسیک روی چرخه‌ی عمر می‌سازد. در شروع، اگر برنامه قبل از پراکسی آماده شود، تماس‌های شبکه‌ی اولیه شکست می‌خورند. در خاموشی، اگر پراکسی زودتر خارج شود، درخواست‌های در حال پردازش قطع می‌شوند.

در ⁨Job⁩ و کارهای دسته‌ای مشکل دیگری هست: کانتینر اصلی تمام می‌شود و خارج می‌شود، اما ⁨sidecar⁩ همچنان زنده می‌ماند؛ در نتیجه ⁨Kubernetes⁩ ⁨Pod⁩ را کامل‌شده حساب نمی‌کند و کار گیر می‌کند.

از نظر تاریخی تیم‌ها با اسکریپت و سیگنال‌های سفارشی این ترتیب را مدیریت می‌کردند—و شکننده بود. اسلاید بعد نشان می‌دهد ⁨Kubernetes 1.29+⁩ چطور این را بومی حل کرد.

</div>
-->

---
layout: default
class: sc
section: Native K8s
---

<div class="sc-kicker">Native Sidecars · K8s 1.29+</div>

# `initContainers` with `restartPolicy: Always`

<div class="sc-lead"><b>Starts first</b> · Runs alongside · Stops after main container</div>

<div class="sc-grid-2 mt-2" style="gap:1rem; align-items:stretch">
<div class="sc-in" style="--d:.1s">
<pre class="sc-mono" style="background:rgba(16,27,43,0.95); border:1px solid #2a3f5c; border-radius:14px; padding:1rem 1.1rem; font-size:0.82rem; line-height:1.55; color:#eaf0f8; margin:0"><span style="color:#93a6bd">initContainers:</span>
<span style="color:#93a6bd">- name:</span> <span style="color:#99f6e4">proxy</span>
  <span style="color:#93a6bd">image:</span> <span style="color:#fde68a">envoy:v1</span>
  <span style="color:#5eead4">restartPolicy: Always</span>
<span style="color:#93a6bd">containers:</span>
<span style="color:#93a6bd">- name:</span> <span style="color:#c7d2fe">app</span>
  <span style="color:#93a6bd">image:</span> <span style="color:#fde68a">orders:v3</span></pre>
</div>
<div class="sc-in" style="--d:.22s">
<svg viewBox="0 0 420 220" class="sc-svg" style="height:100%">
  <rect x="20" y="20" width="380" height="180" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
  <text x="210" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Ordered lifecycle</text>
  <text x="210" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">1. Sidecar starts first</text>
  <text x="210" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">2. Runs alongside the app</text>
  <text x="210" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">3. Stops after main exits</text>
  <text x="210" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fixes batch job completion</text>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

از ⁨Kubernetes 1.29⁩ به بعد، ⁨sidecar⁩های بومی به‌صورت ⁨initContainers⁩ با ⁨restartPolicy: Always⁩ اعلام می‌شوند. آن‌ها قبل از برنامه‌ی اصلی شروع می‌شوند، کنار آن زنده می‌مانند، و بعد از خروج کانتینر اصلی متوقف می‌شوند.

این ترتیب دقیقاً مشکل تکمیل ⁨Job⁩ را حل می‌کند: وقتی کانتینر اصلی تمام شد، ⁨sidecar⁩ هم متوقف می‌شود و ⁨Pod⁩ می‌تواند کامل شود. رقابت‌های شروع و خاموشی هم با همین مدل منظم‌تر مدیریت می‌شوند.

پس دیگر لازم نیست برای ترتیب حیات به اسکریپت‌های شکننده تکیه کنید؛ پلتفرم خودش چرخه‌ی عمر کمک‌کننده را می‌فهمد. حالا به مزایای معماری می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Benefits</div>

# Architectural Wins

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.95rem 1.1rem; border-color:rgba(94,234,212,0.35)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Polyglot agility</div>
<div class="sc-card-sub" style="margin-top:0.4rem">Write once, use across Java / Go / Python / Node</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding:0.95rem 1.1rem; border-color:rgba(165,180,252,0.35)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.1rem">Separation of concerns</div>
<div class="sc-card-sub" style="margin-top:0.4rem">Platform owns plumbing; app teams own domain</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:0.95rem 1.1rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Independent updates</div>
<div class="sc-card-sub" style="margin-top:0.4rem">Patch CVEs by rolling the sidecar image</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding:0.95rem 1.1rem; border-color:rgba(125,211,252,0.35)">
<div class="sc-card-title" style="color:#bae6fd; font-size:1.1rem">Consistent behavior</div>
<div class="sc-card-sub" style="margin-top:0.4rem">Same helper across services · extend legacy apps</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

مزایای معماری روشن‌اند. استقلال زبانی یعنی یک پیاده‌سازی برای همه‌ی پشته‌ها. جداسازی نگرانی‌ها یعنی تیم پلتفرم زیرساخت را مدیریت می‌کند و تیم برنامه روی دامنه تمرکز می‌کند.

به‌روزرسانی مستقل یعنی برای وصله‌ی امنیتی یا بهبود ⁨sidecar⁩ لازم نیست کل برنامه‌ها را دوباره بسازید—کافی است ایمیج کمک‌کننده را عوض کنید. و چون رفتار کمک‌کننده مشترک است، سرویس‌ها یکدست‌تر عمل می‌کنند؛ حتی سیستم‌های قدیمی و غیرقابل‌تغییر هم قابل گسترش می‌شوند.

این‌ها همان دلایلی‌اند که پلتفرم‌ها به سمت ⁨sidecar⁩ می‌روند. اما این الگو رایگان نیست؛ اسلاید بعد هزینه‌ی منابع و تأخیر را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Costs · Resources &amp; Latency</div>

# Resource Multiplication &amp; Network Overhead

<div class="sc-lead"><b>50 MB × 500 pods = 25 GB memory</b> · Local hop latency on the request path</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="430" height="250" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="245" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Capacity multiplies with pods</text>
    <rect x="70" y="85" width="90" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="115" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">50 MB</text>
    <text x="245" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:22px" font-weight="800">×</text>
    <rect x="290" y="85" width="120" height="70" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="350" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">500 pods</text>
    <text x="245" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">= 25 GB just for sidecars</text>
    <text x="245" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">illustrative calculation — plan capacity</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="490" y="20" width="400" height="250" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="690" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Extra local hop</text>
    <text x="560" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">App</text>
    <ScArrow :x1="600" :y1="105" :x2="700" :y2="105" color="#f4c14a" :width="2" :gap1="4" :gap2="6" />
    <text x="740" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Proxy</text>
    <ScArrow :x1="780" :y1="105" :x2="860" :y2="105" color="#fb7185" :width="2" :gap1="4" :gap2="6" />
    <text x="690" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Request path grows by one hop</text>
    <text x="690" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Compounds in deep call graphs</text>
    <text x="690" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Non-zero local latency</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هزینه‌ی پنهان اینجاست: منابع ⁨sidecar⁩ در تعداد نمونه‌ها ضرب می‌شود. اگر هر کمک‌کننده حدود پنجاه مگابایت بگیرد و پانصد ⁨Pod⁩ داشته باشید، فقط برای ⁨sidecar⁩ها حدود بیست‌وپنج گیگابایت حافظه می‌خواهید—این یک محاسبه‌ی توضیحی است، نه یک عدد جهانی، اما منطق ضرب را نشان می‌دهد.

روی مسیر درخواست هم یک پرش محلی اضافه می‌شود. تأخیر ممکن است کوچک به نظر برسد، اما در گراف‌های عمیق فراخوانی میکروسرویس‌ها جمع می‌شود. برنامه‌ریزی ظرفیت باید این مالیات زیرساختی را از اول حساب کند.

پس استقلال زبانی رایگان نیست؛ با حافظه، پردازنده، و تأخیر پرداخت می‌شود. اسلاید بعد ریسک سرنوشت مشترک و پیچیدگی عملیاتی را می‌بیند.

</div>
-->

---
layout: default
class: sc
section: Shared Fate
---

<div class="sc-kicker">Shared Fate &amp; Ops</div>

# More Moving Parts Per Pod

<div class="sc-lead">Shared fate · OOM eviction · Global blast radius</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="25" width="400" height="240" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="240" y="60" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Shared fate</text>
    <rect x="80" y="90" width="140" height="70" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="150" y="132" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Healthy app</text>
    <rect x="250" y="90" width="140" height="70" rx="10" fill="rgba(248,113,113,0.18)" stroke="#f87171" />
    <text x="320" y="132" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Proxy crash</text>
    <text x="240" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">App network offline</text>
    <text x="240" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Memory-hungry sidecar → pod eviction</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="480" y="25" width="400" height="240" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="680" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Blast radius</text>
    <text x="680" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Bad proxy update</text>
    <text x="680" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">changes timeout / retry / TLS</text>
    <text x="680" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">across hundreds of services</text>
    <text x="680" y="225" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Roll out gradually · canary</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرنوشت مشترک یعنی خرابی ⁨sidecar⁩ می‌تواند برنامه‌ی سالم را از کار بیندازد. اگر پراکسی کرش کند، شبکه‌ی برنامه قطع می‌شود. اگر کمک‌کننده حافظه‌خوار باشد، ممکن است کل ⁨Pod⁩ اخراج شود—حتی وقتی خود برنامه سالم است.

پیچیدگی عملیاتی هم بیشتر می‌شود: کانتینرهای بیشتری برای پایش، پیکربندی، و اشکال‌زدایی در هر ⁨Pod⁩. و چون یک به‌روزرسانی سراسری پراکسی می‌تواند ⁨timeout⁩، تلاش مجدد، یا ⁨TLS⁩ را همه‌جا عوض کند، شعاع انفجار بالاست.

پس برای ⁨sidecar⁩ سهمیه‌ی منابع مستقل، هشدار دقیق، و انتشار تدریجی با ⁨canary⁩ ضروری است. حالا سه جایگزین معماری را مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Alternatives</div>

# Library vs. Sidecar vs. Node Agent

<table class="sc-table flat mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th></th>
      <th class="up">Library</th>
      <th class="out">Sidecar</th>
      <th style="color:#fde68a">Node Agent</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Execution context</td>
      <td class="up">In-process</td>
      <td class="out">Per instance / pod</td>
      <td style="color:#fde68a">Once per machine</td>
    </tr>
    <tr>
      <td>Resource overhead</td>
      <td class="up">Lowest</td>
      <td class="out">Highest (× instances)</td>
      <td style="color:#fde68a">Shared, low</td>
    </tr>
    <tr>
      <td>Language coupling</td>
      <td class="up">Language-specific</td>
      <td class="out">Language-agnostic</td>
      <td style="color:#fde68a">Language-agnostic</td>
    </tr>
    <tr>
      <td>Update process</td>
      <td class="up">Redeploy the app</td>
      <td class="out">Change sidecar image</td>
      <td style="color:#fde68a">Update once per node</td>
    </tr>
    <tr>
      <td>Isolation level</td>
      <td class="up">None (same process)</td>
      <td class="out">Isolated per instance</td>
      <td style="color:#fde68a">Shared by node pods</td>
    </tr>
  </tbody>
</table>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">Istio Ambient → node-level proxies</span>
<span class="sc-chip teal">DaemonSet for host-wide work</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Library⁩ داخل فرایند برنامه اجرا می‌شود: کم‌هزینه‌ترین از نظر منابع، بدون پرش اضافه، و سریع؛ اما به زبان وابسته است و برای به‌روزرسانی باید برنامه را دوباره مستقر کنید.

⁨Sidecar⁩ کنار هر نمونه است: پرهزینه‌ترین از نظر منابع، یک پرش محلی، مستقل از زبان، با به‌روزرسانی ایمیج جدا، و ایزوله‌تر per-instance. ⁨Node Agent⁩ مثل ⁨DaemonSet⁩ یک بار روی هر ماشین اجرا می‌شود: هزینه‌ی مشترک کمتر، مستقل از زبان، به‌روزرسانی یک‌بار per-node، اما اشتراک بین همه‌ی ⁨Pod⁩های نود و سفارشی‌سازی per-app سخت‌تر.

⁨Istio Ambient mode⁩ نمونه‌ی واقعی صنعت است که از پراکسی per-pod به پراکسی سطح نود حرکت کرده تا سربار را کم کند. برای جمع‌آوری لاگ سطح میزبان هم معمولاً ⁨node agent⁩ منابع خیلی کمتری مصرف می‌کند. اسلاید بعد اصول طراحی خوب را می‌گوید.

</div>
-->

---
layout: default
class: sc
section: Design
---

<div class="sc-kicker">Design Principles</div>

# Do’s and Don’ts

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Keep the sidecar thin</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Single clear responsibility</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Generic infrastructure only</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Strict CPU &amp; memory limits</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Define readiness impact</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Least-privilege secrets</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Do not put domain here</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">No business validation rules</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">No direct business DB writes</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">No app-specific domain logic</div>
<div class="mt-2 text-sm muted">Sidecar ≠ second application</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

یک ⁨sidecar⁩ خوب باید تک‌منظوره، سبک، و عمومی باشد. منطق دامنه، قوانین اعتبارسنجی کسب‌وکار، یا نوشتن مستقیم در پایگاه‌داده‌ی کسب‌وکار جایی در آن ندارد؛ وگرنه کمک‌کننده به برنامه‌ی دوم تبدیل می‌شود.

محدودیت مستقل ⁨CPU⁩ و حافظه بگذارید، مشخص کنید سلامت ⁨sidecar⁩ چه اثری روی ⁨readiness⁩ ⁨Pod⁩ دارد، تدریجی و با ⁨canary⁩ منتشر کنید، و فقط سکرت‌ها و توکن‌های لازم را با حداقل دسترسی سوار کنید.

این قوانین کمک می‌کنند سربار کم بماند، مرز تیم پلتفرم و تیم برنامه شفاف بماند، و یک باگ در کمک‌کننده کل دامنه را مسموم نکند. حالا کی واقعاً باید از این الگو استفاده کرد؟

</div>
-->

---
layout: default
class: sc
section: Adoption
---

<div class="sc-kicker">When to Use</div>

# Clear Adoption Signals

<div class="sc-grid-2 mt-3" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Sidecar fits well</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Many polyglot services, same helpers</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Platform owns infra separately</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Legacy / third-party apps</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Per-instance coupled helpers</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Prefer alternatives</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Single-language stack → library</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Host-wide log collection → node agent</div>
<div class="mt-2 text-sm muted">Do not pay per-pod tax without need</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Sidecar⁩ وقتی بیشترین بازده را دارد که سرویس‌های چندزبانه به قابلیت‌های پشتیبانی یکسان نیاز دارند، تیم پلتفرم زیرساخت را جدا از تیم برنامه مدیریت می‌کند، باید برنامه‌ی قدیمی یا شخص‌ثالث را گسترش دهید، یا کمک‌کننده عمیقاً به هر نمونه وابسته است—مثل پراکسی ترافیک.

اگر پشته تک‌زبانه است، ⁨library⁩ ساده‌تر و ارزان‌تر است. اگر کار سطح میزبان است—مثل جمع‌آوری لاگ همه‌ی ⁨Pod⁩های یک نود—⁨node agent⁩ منابع خیلی کمتری مصرف می‌کند.

پس الگو را برای کاهش اصطکاک واقعی انتخاب کنید، نه برای افزودن کانتینر ظاهری. اسلاید بعد کل چرخه را یک‌جا جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>

# App Focuses on Domain; Sidecar Handles Supporting Tasks

<div class="sc-lead"><b>Co-located · Co-managed · Independently evolved</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="840" height="200" rx="16" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-dasharray="8 5" />
    <text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Pod lifecycle</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="70" y="95" width="130" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="135" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Init / start</text>
    <text x="135" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sidecar first</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="200" :y1="140" :x2="250" :y2="140" color="#f4c14a" :width="1.8" :gap1="4" :gap2="4" />
    <rect x="255" y="95" width="150" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="330" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">localhost</text>
    <text x="330" y="157" text-anchor="middle" fill="#93a6bd" style="font-size:11px">shared volume</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="405" :y1="140" :x2="455" :y2="140" color="#f4c14a" :width="1.8" :gap1="4" :gap2="4" />
    <rect x="460" y="95" width="160" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="540" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Supporting work</text>
    <text x="540" y="157" text-anchor="middle" fill="#93a6bd" style="font-size:11px">ship · proxy · secrets</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="620" :y1="140" :x2="680" :y2="140" color="#f4c14a" :width="1.8" :gap1="4" :gap2="4" />
    <rect x="685" y="95" width="160" height="90" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="765" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Graceful stop</text>
    <text x="765" y="157" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sidecar after main</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی معماری این است: برنامه روی دامنه تمرکز می‌کند؛ ⁨sidecar⁩ کارهای پشتیبانی را انجام می‌دهد. آن‌ها هم‌مکان و هم‌مدیریت‌اند، اما مستقل تکامل می‌یابند.

از شروع ⁨Pod⁩ و ارتباط ⁨localhost⁩ و حجم مشترک گرفته تا ارسال به بیرون و خاموشی مرتب، کل چرخه حول همین معامله می‌چرخد: یکنواختی پلتفرم و استقلال زبانی در برابر سربار منابع و پیچیدگی عملیاتی.

اگر این معامله برای سیستم شما می‌ارزد، ⁨sidecar⁩ ابزار قدرتمندی است. اگر نه، ⁨library⁩ یا ⁨node agent⁩ ممکن است انتخاب درست‌تری باشد. اسلاید آخر سؤال پایانی را می‌پرسد.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing Question</div>

# Where Should This Capability Live?

<div class="sc-lead"><b>In-Process Library · Per-Pod Sidecar · Per-Node Agent</b></div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.05rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.1rem">Library</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Lowest cost · zero hop</div>
<div class="mt-2 text-sm muted">Best for single-language stacks</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:1rem 1.05rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.1rem">Sidecar</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Polyglot · per-instance isolation</div>
<div class="mt-2 text-sm muted">Platform-owned helpers · legacy</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding:1rem 1.05rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Node Agent</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Shared cost · host-wide tasks</div>
<div class="mt-2 text-sm muted">Less isolation · harder per-app fit</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سؤال پایانی این است: این قابلیت در معماری شما کجا باید زندگی کند؟ داخل فرایند به‌صورت ⁨library⁩، کنار هر نمونه به‌صورت ⁨sidecar⁩، یا یک‌بار روی هر نود به‌صورت ⁨agent⁩؟

تنوع زبانی، بودجه‌ی منابع، و بلوغ عملیاتی را بسنجید. اگر چند زبان دارید و تیم پلتفرم می‌خواهد رفتار یکسان بدهد، ⁨sidecar⁩ منطقی است. اگر پشته یکی است، کتابخانه ساده‌تر است. اگر کار سطح میزبان است، ⁨node agent⁩ ارزان‌تر تمام می‌شود.

قبل از چسباندن کمک‌کننده به هر ⁨Pod⁩، هزینه‌ی ضرب‌شونده و شعاع انفجار را هم حساب کنید. ممنون که تا پایان همراه بودید.

</div>
-->
