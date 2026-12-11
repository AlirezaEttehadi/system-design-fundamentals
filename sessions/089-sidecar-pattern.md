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

سلام، خوش اومدید به جلسه‌ی هشتاد و نهم از ⁨System Design Fundamentals⁩. امروز الگوی ⁨Sidecar⁩ـه. چطور قابلیت پشتیبانی رو بدون دست زدن به کد برنامه به سرویس‌ها اضافه کنیم.

توی سیستم توزیع‌شده و میکروسرویس، کارهایی مثل ارسال لاگ، گرفتن سکرت، متریک، و رمزنگاری ترافیک تقریباً توی همه‌ی سرویس‌ها تکرار می‌شن. اگه این کارها رو داخل هر برنامه بنویسیم، با تکرار، ناسازگاری، و دردسر سیستم قدیمی روبه‌رو می‌شیم.

تو حدود دوازده تا پونزده دقیقه از همین مشکل شروع می‌کنیم. خود الگو و مکانیک ⁨Kubernetes⁩ رو می‌بینیم. مثال واقعی مثل لاگ، پراکسی، و سکرت. بعد گونه‌های ⁨Ambassador⁩ و ⁨Adapter⁩، چرخه‌ی عمر، فایده و هزینه، و مقایسه‌ی ⁨Library⁩ با ⁨Sidecar⁩ و ⁨Node Agent⁩.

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

تقریباً هر سرویس به یه مجموعه کار پشتیبانی نیاز داره. ارسال لاگ، گرفتن سکرت، افشای متریک، و رمزنگاری ترافیک. وقتی تیم‌ها این قابلیت‌ها رو داخل خود برنامه می‌سازن، باید برای هر زبان دوباره پیاده کنن. جاوا، ⁨Go⁩، پایتون، ⁨Node.js⁩.

نتیجه تکراریه که گرون تموم می‌شه. آپگریدها هم‌زمان و یکنواخت نیستن. رفتار سرویس‌ها کم‌کم از هم فاصله می‌گیره. و برای نرم‌افزار قدیمی یا شخص ثالث که کدش رو راحت نمی‌تونید عوض کنید، تقریباً بن‌بستِ.

سوال معماری این می‌شه: چطور همون قابلیت پشتیبانی رو یک‌بار بسازیم و کنار هر سرویس بچسبونیم، بدون اینکه زبان برنامه یا کد اصلی رو عوض کنیم؟ اسلاید بعدی خود الگوی ⁨Sidecar⁩ رو معرفی می‌کنه.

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

الگوی ⁨Sidecar⁩ مثل جعبه‌ی کناری موتورسیکلتِ. به برنامه چسبیده، باهاش شروع و متوقف می‌شه، ولی واحد جداگانه‌ایه. کمک‌کننده کنار هر نمونه‌ی برنامه اجرا می‌شه. نه داخل ⁨process⁩ برنامه، و نه یک بار برای کل کلاستر.

چون برنامه‌ی جداست، می‌تونه با زبان دیگه نوشته بشه و زمان‌بندی انتشار خودش رو داشته باشه. یه ⁨sidecar⁩ می‌تونه هم‌زمان به سرویس جاوا، ⁨Go⁩، پایتون، و ⁨Node.js⁩ خدمت بده.

نکته‌ی کلیدی: هر نمونه، ⁨sidecar⁩ خودش رو داره. اسلاید بعدی می‌بینیم ⁨Kubernetes⁩ چطور با اشتراک شبکه و فضای ذخیره داخل یه ⁨Pod⁩ این الگو رو ممکن می‌کنه.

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

توی ⁨Kubernetes⁩ یه ⁨Pod⁩ می‌تونه چند کانتینر رو روی یه ماشین میزبانی کنه. این کانتینرها فضای نام شبکه رو به اشتراک می‌ذارن. پس روی ⁨localhost⁩ با هم حرف می‌زنن و تأخیر شبکه بین‌شون خیلی کمه.

می‌تونن فضای ذخیره‌ی مشترک هم داشته باشن. مثلاً یه دایرکتوری مشترک یا حجم درون‌حافظه‌ای. در عین حال هر کانتینر ایمیج خودش و محدودیت ⁨CPU⁩ و حافظه‌ی خودش رو داره.

همین ترکیب، شبکه‌ی محلی سریع، فایل مشترک، و جدا بودن ⁨process⁩ و منابع، پایه‌ی فنی الگوی ⁨Sidecar⁩ توی ارکستریشن کانتینره. حالا سه تا مثال عملی. اول ارسال لاگ.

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

توی مثال ارسال لاگ، برنامه فقط خط‌ها رو روی یه فایل مشترک مثل ⁨app.log⁩ می‌نویسه. ⁨sidecar⁩ای مثل ⁨Fluent Bit⁩ فایل رو می‌خونه، ⁨parse⁩ می‌کنه، با متادیتای سرویس و نام ⁨Pod⁩ غنی می‌کنه، و با ⁨batching⁩، تلاش مجدد، و احراز هویت به مخزن مرکزی مثل ⁨Elasticsearch⁩ می‌فرسته.

کد برنامه و ایمیجش دست نمی‌خورن. برنامه اصلاً لازم نیست از ⁨Elasticsearch⁩ یا ⁨Fluent Bit⁩ خبر داشته باشه. پیچیدگی ارسال، تلاش مجدد، و احراز هویت داخل ⁨sidecar⁩ جمع شده.

این همون جداسازی نگرانی‌هاست که الگو وعده می‌ده. مثال بعدی روی مسیر درخواست می‌شینه: پراکسی شبکه.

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

توی مثال پراکسی شبکه، ترافیک ورودی و خروجی از یه ⁨sidecar proxy⁩ مثل ⁨Envoy⁩ عبور می‌کنه. برنامه روی ⁨localhost⁩ ترافیک ساده می‌فرسته. پراکسی رمزنگاری ⁨mTLS⁩، ⁨timeout⁩، تلاش مجدد، و جمع‌آوری متریک رو انجام می‌ده.

همین ایده پایه‌ی خیلی از ⁨service mesh⁩هاست که با یه ⁨control plane⁩ مرکزی هماهنگ می‌شن. حتی برای یه برنامه‌ی تکی هم مفیده. مثلاً اضافه کردن ⁨TLS⁩ به یه سرویس ⁨HTTP⁩ قدیمی، بدون تغییر کد.

چون پراکسی روی مسیر زنده‌ی درخواست می‌شینه، پیکربندی اشتباه یا کمبود حافظه توش ریسک عملیاتی بیشتری از یه ارسال‌کننده‌ی لاگ داره. مثال سوم: سکرت و پیکربندی پویا.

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

توی این جریان، یه ⁨sidecar agent⁩ مثل ⁨HashiCorp Vault Agent⁩ با ⁨Vault⁩ احراز هویت می‌کنه، سکرت رو می‌گیره، و روی یه حجم درون‌حافظه‌ی مشترک می‌نویسه. برنامه فقط از یه مسیر فایل محلی می‌خونه.

⁨Sidecar⁩ تمدید، چرخش، و دریافت دوباره‌ی سکرت رو مدیریت می‌کنه. همین الگو برای پیکربندی مرکزی هم کار می‌کنه. ⁨sidecar⁩ پیکربندی رو می‌پاید و فایل محلی رو به‌روز می‌کنه.

مزیت بزرگ اینه که تیم‌ها مجبور نیستن ⁨SDK⁩ پیچیده‌ی ⁨Vault⁩ یا منطق چرخش رو توی چند زبان تکرار کنن. برنامه فقط فایل می‌خونه. حالا دو گونه‌ی مرتبط: ⁨Ambassador⁩ و ⁨Adapter⁩.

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

گونه‌ی ⁨Ambassador⁩ یه پراکسی خروجیه که برنامه رو در برابر سیستم بیرونی نمایندگی می‌کنه. برنامه فقط به چیزی مثل ⁨localhost:5432⁩ وصل می‌شه. ⁨Ambassador⁩ منطق مسیریابی شارد دیتابیس، توپولوژی سرویس، یا استخر اتصال رو پنهان می‌کنه.

برنامه فکر می‌کنه با یه دیتابیس ساده حرف می‌زنه، در حالی که پیچیدگی واقعی بیرون از کد دامنه مونده. این همون «ساده کردن تماس خارجی»ـه.

جهت حرکت این‌جا از برنامه به بیرونه. گونه‌ی بعدی برعکس عمل می‌کنه. چیزی که برنامه به بیرون نشون می‌ده رو استاندارد می‌کنه.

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

گونه‌ی ⁨Adapter⁩ یه مترجم ورودیه. چیزی که برنامه به بقیه‌ی سیستم نشون می‌ده رو استاندارد می‌کنه. مثلاً یه برنامه‌ی قدیمی متریک سفارشی داره. ⁨Adapter sidecar⁩ اون رو می‌خونه و یه ⁨endpoint⁩ مثل ⁨/metrics⁩ رو در قالب ⁨Prometheus⁩ در اختیار می‌ذاره تا سیستم پایش بتونه جمعش کنه.

برنامه تغییر نمی‌کنه. سیستم اطرافه که از طریق ⁨sidecar⁩ با خروجی استاندارد روبه‌رو می‌شه. برای سرویس قدیمی یا شخص ثالث که نمی‌تونید کدش رو عوض کنید، خیلی کاربردیه.

پس ⁨Ambassador⁩ به بیرون ساده می‌کنه و ⁨Adapter⁩ به داخل استاندارد می‌کنه. اسلاید بعدی هر سه رو کنار هم می‌ذاره.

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

این سه تا اصطلاح رو توی مصاحبه و بحث معماری زیاد می‌شنوی. فرق اصلی توی جهت و نقشِ.

⁨Sidecar⁩ عمومی می‌تونه هر دو جهت کمک کنه و یه کار پشتیبانی اضافه می‌کنه. مثل ارسال لاگ یا ⁨Vault agent⁩.

⁨Ambassador⁩ خروجیه و تماس خارجی رو ساده می‌کنه. مثل پراکسی دیتابیس شاردشده.

⁨Adapter⁩ ورودیه و خروجی یا رابط برنامه رو با استاندارد سیستم هم‌تراز می‌کنه. مثل تبدیل‌کننده‌ی متریک.

همه‌شون کمک‌کننده‌ی هم‌مکانن، ولی سوال طراحی فرق می‌کنه. کار پشتیبانی اضافه می‌کنید، تماس بیرونی رو پنهان می‌کنید، یا سطح بیرونی برنامه رو استاندارد می‌کنید؟ حالا می‌ریم سر چالش چرخه‌ی عمر.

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

هم‌زیستی برنامه و ⁨sidecar⁩ سه تا رقابت کلاسیک روی چرخه‌ی عمر می‌سازه. موقع شروع، اگه برنامه قبل از آماده‌شدن پراکسی بالا بیاد، تماس شبکه‌ی اولیه fail می‌شه. موقع خاموشی، اگه پراکسی زودتر خارج بشه، درخواست در حال پردازش قطع می‌شه.

توی ⁨Job⁩ و کار دسته‌ای مشکل دیگه‌ای هست. کانتینر اصلی تموم می‌شه و خارج می‌شه، ولی ⁨sidecar⁩ هنوز زنده‌ست. برای همین ⁨Kubernetes⁩ اون ⁨Pod⁩ رو کامل‌شده حساب نمی‌کنه و کار گیر می‌کنه.

از نظر تاریخی تیم‌ها با اسکریپت و سیگنال سفارشی این ترتیب رو مدیریت می‌کردن، و شکننده بود. اسلاید بعدی نشون می‌ده ⁨Kubernetes 1.29+⁩ چطور این رو بومی حل کرد.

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

از ⁨Kubernetes 1.29⁩ به بعد، ⁨sidecar⁩ بومی به‌صورت ⁨initContainers⁩ با ⁨restartPolicy: Always⁩ اعلام می‌شه. روی اسلاید یه شکل آشنا می‌بینید. ⁨initContainers⁩ با نام ⁨proxy⁩ و ایمیج ⁨envoy:v1⁩ و ⁨restartPolicy: Always⁩، و کنارش کانتینر اپ، مثلاً ⁨orders:v3⁩.

اینا قبل از برنامه‌ی اصلی شروع می‌شن، کنارش زنده می‌مونن، و بعد از خروج کانتینر اصلی متوقف می‌شن. این ترتیب دقیقاً مشکل تکمیل ⁨Job⁩ رو حل می‌کنه. کانتینر اصلی که تموم شد، ⁨sidecar⁩ هم متوقف می‌شه و ⁨Pod⁩ می‌تونه کامل بشه. رقابت شروع و خاموشی هم با همین مدل منظم‌تر مدیریت می‌شه.

دیگه لازم نیست برای ترتیب حیات به اسکریپت شکننده تکیه کنید. پلتفرم خودش چرخه‌ی عمر کمک‌کننده رو می‌فهمه. حالا می‌ریم سر فایده‌های معماری.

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

فایده‌های معماری روشنن. چابکی چندزبانه: یک بار بنویس، روی جاوا، ⁨Go⁩، پایتون، و ⁨Node⁩ استفاده کنید. جداسازی نگرانی‌ها: تیم پلتفرم لوله‌کشی رو مدیریت می‌کنه، تیم برنامه روی دامنه تمرکز می‌کنه.

به‌روزرسانی مستقل: برای وصله‌ی امنیتی، حتی ⁨CVE⁩، یا بهتر کردن ⁨sidecar⁩ لازم نیست کل برنامه‌ها رو دوباره بسازید. کافیه ایمیج کمک‌کننده رو عوض کنید و بچرخونید. و چون رفتار کمک‌کننده مشترکه، سرویس‌ها یکدست‌تر عمل می‌کنن. حتی سیستم قدیمی و غیرقابل‌تغییر هم قابل گسترش می‌شه.

همین‌هاست که پلتفرم‌ها می‌رن سمت ⁨sidecar⁩. ولی الگو رایگان نیست. اسلاید بعدی هزینه‌ی منابع و تأخیر رو نشون می‌ده.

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

هزینه‌ی پنهان این‌جاست. منابع ⁨sidecar⁩ در تعداد نمونه‌ها ضرب می‌شه. اگه هر کمک‌کننده حدود پنجاه مگابایت بگیره و پونصد ⁨Pod⁩ داشته باشید، فقط برای ⁨sidecar⁩ها حدود بیست و پنج گیگابایت حافظه می‌خواید. این یه محاسبه‌ی توضیحیه، نه یه عدد جهانی، ولی منطق ضرب رو نشون می‌ده.

روی مسیر درخواست هم یه پرش محلی اضافه می‌شه. تأخیر ممکنه کوچیک به نظر برسه، ولی توی گراف عمیق فراخوانی میکروسرویس‌ها جمع می‌شه. برنامه‌ریزی ظرفیت باید این مالیات زیرساختی رو از اول حساب کنه.

پس استقلال زبانی رایگان نیست. با حافظه، پردازنده، و تأخیر پرداخت می‌شه. اسلاید بعدی ریسک سرنوشت مشترک و پیچیدگی عملیاتی رو می‌بینه.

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

سرنوشت مشترک یعنی خرابی ⁨sidecar⁩ می‌تونه برنامه‌ی سالم رو از کار بندازه. پراکسی کرش کنه، شبکه‌ی برنامه قطع می‌شه. کمک‌کننده حافظه‌خوار باشه، ممکنه کل ⁨Pod⁩ به‌خاطر ⁨OOM⁩ اخراج بشه، حتی وقتی خود برنامه سالمه.

پیچیدگی عملیاتی هم بیشتر می‌شه. کانتینر بیشتری برای پایش، پیکربندی، و دیباگ توی هر ⁨Pod⁩. و چون یه به‌روزرسانی سراسری پراکسی می‌تونه ⁨timeout⁩، تلاش مجدد، یا ⁨TLS⁩ رو همه‌جا عوض کنه، شعاع انفجار بالاست.

پس برای ⁨sidecar⁩ سهمیه‌ی منابع مستقل، هشدار دقیق، و انتشار تدریجی با ⁨canary⁩ ضروریه. حالا سه جایگزین معماری رو مقایسه می‌کنیم.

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

سه تا جا برای زندگی کردن این قابلیت.

⁨Library⁩ داخل ⁨process⁩ برنامه اجرا می‌شه. سربار منابع از همه کمتره، پرش اضافه نداره، سریعه. ولی به زبانه و برای به‌روزرسانی باید خود برنامه رو دوباره مستقر کنید. ایزوله‌سازی نداره، چون همون ⁨process⁩ـه.

⁨Sidecar⁩ کنار هر نمونه یا هر ⁨Pod⁩ـه. سربارش از همه بالاتره، چون در تعداد نمونه‌ها ضرب می‌شه. یه پرش محلی داره. مستقل از زبانه. با عوض کردن ایمیج به‌روز می‌شه. و per-instance ایزوله‌تره.

⁨Node Agent⁩، مثل ⁨DaemonSet⁩، یک بار روی هر ماشین اجرا می‌شه. هزینه‌ی مشترک و کمه. مستقل از زبانه. به‌روزرسانی یک بار per-node. ولی بین همه‌ی ⁨Pod⁩های نود مشترکه و سفارشی‌سازی per-app سخت‌تره.

⁨Istio Ambient mode⁩ نمونه‌ی واقعی صنعته که از پراکسی per-pod رفته سمت پراکسی سطح نود تا سربار کم بشه. برای جمع‌آوری لاگ سطح میزبان هم معمولاً ⁨node agent⁩ منابع خیلی کمتری مصرف می‌کنه. اسلاید بعدی اصول طراحی خوب رو می‌گه.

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

یه ⁨sidecar⁩ خوب باید نازک، تک‌منظوره، سبک، و عمومی باشه. فقط زیرساخت عام. محدودیت سفت ⁨CPU⁩ و حافظه بذارید. مشخص کنید سلامت ⁨sidecar⁩ چه اثری روی ⁨readiness⁩ خود ⁨Pod⁩ داره. تدریجی و با ⁨canary⁩ منتشر کنید. و فقط سکرت و توکن لازم رو با حداقل دسترسی سوار کنید.

منطق دامنه جاش این‌جا نیست. نه قانون اعتبارسنجی کسب‌وکار، نه نوشتن مستقیم توی دیتابیس کسب‌وکار، نه منطق دامنه‌ی مخصوص اپ. وگرنه کمک‌کننده به برنامه‌ی دوم تبدیل می‌شه. ⁨Sidecar⁩ یعنی برنامه‌ی دوم نیست.

این قانون‌ها کمک می‌کنن سربار کم بمونه، مرز تیم پلتفرم و تیم برنامه روشن بمونه، و یه باگ توی کمک‌کننده کل دامنه رو مسموم نکنه. حالا کی واقعاً باید از این الگو استفاده کرد؟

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

⁨Sidecar⁩ وقتی بیشترین بازده رو داره که سرویس چندزبانه به قابلیت پشتیبانی یکسان نیاز داره، تیم پلتفرم زیرساخت رو جدا از تیم برنامه مدیریت می‌کنه، باید برنامه‌ی قدیمی یا شخص ثالث رو گسترش بدید، یا کمک‌کننده عمیقاً به هر نمونه وابسته‌ست. مثل پراکسی ترافیک.

اگه پشته تک‌زبانه‌ست، ⁨library⁩ ساده‌تر و ارزون‌تره. اگه کار سطح میزبانه، مثل جمع‌آوری لاگ همه‌ی ⁨Pod⁩های یه نود، ⁨node agent⁩ منابع خیلی کمتری مصرف می‌کنه. مالیات per-pod رو بدون نیاز پرداخت نکنید.

الگو رو برای کم کردن اصطکاک واقعی انتخاب کنید، نه برای اضافه کردن کانتینر ظاهری. اسلاید بعدی کل چرخه رو یک‌جا جمع می‌کنه.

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

جمع‌بندی معماری اینه. برنامه روی دامنه تمرکز می‌کنه. ⁨Sidecar⁩ کارهای پشتیبانی رو انجام می‌ده. هم‌مکانن و هم‌مدیریت، ولی مستقل تکامل پیدا می‌کنن.

از شروع ⁨Pod⁩ و ارتباط ⁨localhost⁩ و حجم مشترک، تا ارسال به بیرون و خاموشی مرتب، کل چرخه حول همین معامله می‌چرخه. یکنواختی پلتفرم و استقلال زبانی، در برابر سربار منابع و پیچیدگی عملیاتی.

اگه این معامله برای سیستم شما می‌ارزه، ⁨sidecar⁩ ابزار قدرتمندیه. اگه نه، ⁨library⁩ یا ⁨node agent⁩ ممکنه انتخاب درست‌تری باشه. اسلاید آخر سوال پایانی رو می‌پرسه.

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

سوال پایانی اینه: این قابلیت توی معماری شما کجا باید زندگی کنه؟ داخل ⁨process⁩ به‌صورت ⁨library⁩، کنار هر نمونه به‌صورت ⁨sidecar⁩، یا یک بار روی هر نود به‌صورت ⁨agent⁩؟

⁨Library⁩ کمترین هزینه و صفر پرش داره. برای پشته‌ی تک‌زبانه بهتره. ⁨Sidecar⁩ برای چندزبانه، ایزوله‌سازی per-instance، کمک‌کننده‌ی مال پلتفرم، و سیستم قدیمیه. ⁨Node agent⁩ هزینه‌ی مشترک و کار سطح میزبان رو ارزون‌تر تموم می‌کنه، با ایزوله‌سازی کمتر و جور شدن سخت‌تر per-app.

تنوع زبانی، بودجه‌ی منابع، و بلوغ عملیاتی رو بسنجید. قبل از چسبوندن کمک‌کننده به هر ⁨Pod⁩، هزینه‌ی ضرب‌شونده و شعاع انفجار رو هم حساب کنید.

مرسی که تا آخر موندید.

</div>
-->
