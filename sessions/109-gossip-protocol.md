---
theme: default
title: Gossip Protocol
info: |
  Gossip Protocol — System Design Fundamentals, Session 109.
  A Persian-narrated educational video covering how clusters spread information
  without a central coordinator: gossip rounds, push-pull exchange, version
  reconciliation, anti-entropy and rumor mongering, Merkle trees, membership,
  SWIM failure detection, common uses, limits, tuning, and gossip versus consensus.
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
  ogTitle: Gossip Protocol
  ogDescription: How clusters spread information without a central coordinator
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 109</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Gossip<br><span style="color:#f4c14a">Protocol</span></h1>
<div class="mt-4 text-xl muted leading-snug">How clusters spread information<br>without a central coordinator.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <!-- Round markers -->
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="28" fill="#93a6bd" style="font-size:11px" font-weight="700">R0</text>
    <text x="130" y="28" fill="#93a6bd" style="font-size:11px" font-weight="700">R1</text>
    <text x="240" y="28" fill="#93a6bd" style="font-size:11px" font-weight="700">R2</text>
    <text x="360" y="28" fill="#93a6bd" style="font-size:11px" font-weight="700">R3…</text>
  </g>
  <!-- Origin -->
  <g class="sc-in" style="--d:.12s">
    <circle cx="50" cy="160" r="18" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="50" y="165" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">A</text>
  </g>
  <!-- Round 1 peers -->
  <g class="sc-in" style="--d:.22s">
    <line x1="68" y1="150" x2="128" y2="100" stroke="#5eead4" stroke-width="2" />
    <line x1="68" y1="170" x2="128" y2="220" stroke="#5eead4" stroke-width="2" />
    <circle cx="145" cy="95" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <circle cx="145" cy="225" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <text x="145" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">B</text>
    <text x="145" y="230" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">C</text>
  </g>
  <!-- Round 2 peers -->
  <g class="sc-in" style="--d:.34s">
    <line x1="161" y1="90" x2="230" y2="55" stroke="#34d399" stroke-width="1.8" opacity="0.85" />
    <line x1="161" y1="100" x2="230" y2="130" stroke="#34d399" stroke-width="1.8" opacity="0.85" />
    <line x1="161" y1="220" x2="230" y2="190" stroke="#34d399" stroke-width="1.8" opacity="0.85" />
    <line x1="161" y1="230" x2="230" y2="265" stroke="#34d399" stroke-width="1.8" opacity="0.85" />
    <circle cx="248" cy="50" r="13" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.8" />
    <circle cx="248" cy="125" r="13" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.8" />
    <circle cx="248" cy="190" r="13" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.8" />
    <circle cx="248" cy="270" r="13" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.8" />
  </g>
  <!-- Later wave -->
  <g class="sc-in" style="--d:.46s">
    <circle cx="360" cy="70" r="10" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.5" />
    <circle cx="385" cy="130" r="10" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.5" />
    <circle cx="360" cy="190" r="10" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.5" />
    <circle cx="385" cy="250" r="10" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.5" />
    <text x="230" y="310" text-anchor="middle" fill="#93a6bd" style="font-size:12px">update spreads across the cluster</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و نهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Gossip Protocol⁩ است: اینکه کلاسترها چطور بدون یک ⁨coordinator⁩ مرکزی، اطلاعات را بین نودها پخش می‌کنند.

ایده‌ی ساده این است: هر نود به‌صورت دوره‌ای با چند ⁨peer⁩ تصادفی حرف می‌زند و آنچه می‌داند را مبادله می‌کند. آن‌ها هم همین کار را با دیگران انجام می‌دهند. در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم اطلاعات چطور پخش می‌شود، عضویت و تشخیص شکست چگونه کار می‌کند، و رابطه‌ی ⁨gossip⁩ با ⁨consensus⁩ چیست. بیایید شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# The Cluster Information Problem

<div class="sc-lead">Who is healthy? Who owns each data range? What changed?</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="840" height="220" rx="18" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" />
    <!-- grid of nodes -->
    <g fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="1.6">
      <circle cx="120" cy="80" r="14" /><circle cx="190" cy="80" r="14" /><circle cx="260" cy="80" r="14" />
      <circle cx="330" cy="80" r="14" /><circle cx="400" cy="80" r="14" /><circle cx="470" cy="80" r="14" />
      <circle cx="540" cy="80" r="14" /><circle cx="610" cy="80" r="14" /><circle cx="680" cy="80" r="14" />
      <circle cx="750" cy="80" r="14" /><circle cx="820" cy="80" r="14" />
      <circle cx="155" cy="145" r="14" /><circle cx="225" cy="145" r="14" /><circle cx="295" cy="145" r="14" />
      <circle cx="365" cy="145" r="14" /><circle cx="435" cy="145" r="14" /><circle cx="505" cy="145" r="14" />
      <circle cx="575" cy="145" r="14" /><circle cx="645" cy="145" r="14" /><circle cx="715" cy="145" r="14" />
      <circle cx="785" cy="145" r="14" />
    </g>
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">~1,000 servers · shared view of membership, health, ownership</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تصور کنید کلاستری با حدود هزار سرور دارید. هر نود باید بداند چه کسانی عضو کلاسترند، چه کسانی سالم‌اند، و مالکیت بازه‌های داده دست کیست. وقتی نودی می‌پیوندد، خارج می‌شود، یا وضعیتش عوض می‌شود، این تغییر باید به بقیه‌ی ⁨peer⁩ها برسد.

سؤال بنیادین این جلسه همین است: چطور یک ⁨view⁩ مشترک از کلاستر را بدون غرق‌کردن شبکه یا وابستگی به یک نقطه‌ی مرکزی نگه داریم؟

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Alternatives</div>

# Why Not One Central Server?

<div class="sc-lead"><b>Simple to coordinate</b> versus <b>Bottleneck + single point of failure</b></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="360" y="20" width="200" height="90" rx="16" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Central server</text>
    <text x="460" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">registry · queries</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="200" y1="200" x2="400" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <line x1="320" y1="220" x2="430" y2="115" stroke="#2a3f5c" stroke-width="2" />
    <line x1="460" y1="220" x2="460" y2="115" stroke="#2a3f5c" stroke-width="2" />
    <line x1="600" y1="220" x2="490" y2="115" stroke="#2a3f5c" stroke-width="2" />
    <line x1="720" y1="200" x2="520" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="200" cy="210" r="16" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <circle cx="320" cy="230" r="16" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <circle cx="460" cy="230" r="16" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <circle cx="600" cy="230" r="16" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <circle cx="720" cy="210" r="16" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="160" y="50" fill="#a7f3d0" style="font-size:14px" font-weight="700">Simple to coordinate</text>
    <text x="700" y="50" fill="#fda4af" style="font-size:14px" font-weight="700">Bottleneck + SPOF</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک راه ساده: همه‌ی نودها به یک سرور مرکزی گزارش بدهند و از همان‌جا وضعیت کلاستر را بپرسند. هماهنگی آسان است، اما دو اشکال جدی دارد.

اول ⁨bottleneck⁩: همه‌ی ترافیک عضویت و وضعیت از یک نقطه می‌گذرد و با بزرگ‌شدن کلاستر فشار زیاد می‌شود. دوم ⁨single point of failure⁩: اگر همان سرور از کار بیفتد، ⁨view⁩ مشترک کلاستر هم آسیب می‌بیند. برای کلاسترهای بزرگ معمولاً این مدل کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Alternatives</div>

# Why Not Everyone Talks to Everyone?

<div class="sc-lead">All-to-all communication grows quickly.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <!-- dense mesh among 6 nodes -->
    <g stroke="#fb7185" stroke-width="1.4" opacity="0.55">
      <line x1="180" y1="70" x2="320" y2="70" /><line x1="180" y1="70" x2="250" y2="140" />
      <line x1="180" y1="70" x2="390" y2="140" /><line x1="180" y1="70" x2="180" y2="210" />
      <line x1="180" y1="70" x2="320" y2="210" />
      <line x1="320" y1="70" x2="250" y2="140" /><line x1="320" y1="70" x2="390" y2="140" />
      <line x1="320" y1="70" x2="180" y2="210" /><line x1="320" y1="70" x2="320" y2="210" />
      <line x1="250" y1="140" x2="390" y2="140" /><line x1="250" y1="140" x2="180" y2="210" />
      <line x1="250" y1="140" x2="320" y2="210" /><line x1="390" y1="140" x2="180" y2="210" />
      <line x1="390" y1="140" x2="320" y2="210" /><line x1="180" y1="210" x2="320" y2="210" />
    </g>
    <circle cx="180" cy="70" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <circle cx="320" cy="70" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <circle cx="250" cy="140" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <circle cx="390" cy="140" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <circle cx="180" cy="210" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <circle cx="320" cy="210" r="18" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2" />
    <text x="255" y="30" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">dense mesh (small set)</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="520" y="55" width="360" height="150" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="700" y="110" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">At ~1,000 nodes</text>
    <text x="700" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">an update may need</text>
    <text x="700" y="175" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">nearly a thousand messages</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

راه دیگر این است که هر نود مرتب با همه‌ی نودهای دیگر حرف بزند. روی چند نود قابل‌تحمل به نظر می‌رسد، اما رشد ارتباطات خیلی سریع است.

در یک کلاستر هزارنودی، ارتباط منظم ⁨all-to-all⁩ می‌تواند در یک ⁨round⁩ نزدیک به یک میلیون پیام تولید کند—تخمینی روشنگر از منبع، نه یک قانون دقیق برای همه‌ی پیاده‌سازی‌ها. حتی برای پخش یک به‌روزرسانی، ممکن است نزدیک به هزار پیام لازم شود. پس به الگویی نیاز داریم که هم‌زمان مقیاس‌پذیر و مقاوم باشد.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Idea</div>

# The Gossip Idea

<div class="sc-lead">Tell a few peers. They tell a few more.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="100" cy="130" r="28" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="100" y="136" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">U</text>
    <text x="100" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">origin</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="128" y1="120" x2="230" y2="70" stroke="#5eead4" stroke-width="2.2" />
    <line x1="128" y1="140" x2="230" y2="190" stroke="#5eead4" stroke-width="2.2" />
    <circle cx="255" cy="65" r="24" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <circle cx="255" cy="195" r="24" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <text x="255" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">P1</text>
    <text x="255" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">P2</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <line x1="279" y1="55" x2="390" y2="35" stroke="#34d399" stroke-width="1.8" />
    <line x1="279" y1="75" x2="390" y2="95" stroke="#34d399" stroke-width="1.8" />
    <line x1="279" y1="185" x2="390" y2="165" stroke="#34d399" stroke-width="1.8" />
    <line x1="279" y1="205" x2="390" y2="225" stroke="#34d399" stroke-width="1.8" />
    <circle cx="415" cy="30" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <circle cx="415" cy="95" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <circle cx="415" cy="165" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <circle cx="415" cy="230" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="520" y="55" width="360" height="150" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="700" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">No central coordinator</text>
    <text x="700" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">also called epidemic protocols</text>
    <text x="700" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">idea dates to a 1987 Xerox PARC paper</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Gossip⁩ مثل پخش شایعه کار می‌کند: یک نود به چند ⁨peer⁩ تصادفی می‌گوید، آن‌ها هم به چند نفر دیگر می‌گویند، و به‌تدریج تقریباً همه مطلع می‌شوند. هیچ ⁨coordinator⁩ مرکزی این پخش را هدایت نمی‌کند.

به همین شباهت با گسترش بیماری‌ها، این پروتکل‌ها را ⁨epidemic protocols⁩ هم می‌نامند. ریشه‌ی تاریخی ایده به مقاله‌ای در سال ۱۹۸۷ از ⁨Xerox PARC⁩ درباره‌ی همگام‌سازی دیتابیس‌های تکراری برمی‌گردد.

</div>
-->

---
layout: default
class: sc
section: Mechanics
---

<div class="sc-kicker">Mechanics</div>

# One Gossip Round

<div class="sc-lead">Select peers → Exchange state → Keep newer entries</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="180" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Node A</text>
    <text x="180" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">membership</text>
    <text x="180" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">heartbeats</text>
    <text x="180" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">metadata</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="320" y1="100" x2="420" y2="100" stroke="#5eead4" stroke-width="2.4" />
    <line x1="420" y1="150" x2="320" y2="150" stroke="#34d399" stroke-width="2.4" />
    <text x="370" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">send view</text>
    <text x="370" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">missing back</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="420" y="30" width="280" height="190" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="560" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Node B</text>
    <text x="560" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">membership</text>
    <text x="560" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">heartbeats</text>
    <text x="560" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" class="sc-mono">metadata</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="740" y="70" width="150" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="815" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">merge by</text>
    <text x="815" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">version</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در هر ⁨round⁩، یک ⁨timer⁩ نود را بیدار می‌کند. نود چند ⁨peer⁩ تصادفی انتخاب می‌کند—به این تعداد ⁨fanout⁩ می‌گویند—و ⁨state⁩ خود را با آن‌ها مبادله می‌کند: عضویت، ⁨heartbeat⁩، و ⁨metadata⁩.

هر دو طرف ورودی‌ها را با ⁨version⁩ مقایسه می‌کنند و نسخه‌ی جدیدتر را نگه می‌دارند. اگر یکی چیزی داشته باشد که دیگری ندارد، می‌تواند همان اطلاعات گم‌شده را برگرداند. نتیجه‌ی یک تبادل: هر دو به ⁨view⁩ کامل‌تری نزدیک‌تر می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Spread
---

<div class="sc-kicker">Spread</div>

# How Fast Does Information Spread?

<div class="sc-lead"><span class="sc-mono" style="color:#fde68a">1 → 2 → 4 → 8 → … → ~1,000</span></div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="90" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="75" y="82" text-anchor="middle" fill="#fde68a" style="font-size:22px" font-weight="800">1</text>
    <text x="75" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">R0</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="140" y="80" fill="#5eead4" style="font-size:20px">→</text>
    <rect x="170" y="40" width="90" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="215" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800">2</text>
    <text x="215" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">R1</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="280" y="80" fill="#5eead4" style="font-size:20px">→</text>
    <rect x="310" y="40" width="90" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="355" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size:22px" font-weight="800">4</text>
    <text x="355" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">R2</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <text x="420" y="80" fill="#5eead4" style="font-size:20px">→</text>
    <rect x="450" y="40" width="90" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="495" y="82" text-anchor="middle" fill="#c7d2fe" style="font-size:22px" font-weight="800">8</text>
    <text x="495" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">R3</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="560" y="80" fill="#5eead4" style="font-size:20px">→</text>
    <text x="600" y="82" fill="#93a6bd" style="font-size:22px" font-weight="700">…</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="650" y="25" width="240" height="100" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="770" y="70" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">~1,000 nodes</text>
    <text x="770" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">about 10 rounds</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="80" y="175" width="760" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:14px">growth in rounds ≈ <tspan fill="#fde68a" font-weight="700">log N</tspan> · 1,000 → 1,000,000 adds about ten rounds</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر هر نود آگاه در هر ⁨round⁩ تقریباً یک ⁨peer⁩ ناآگاه را مطلع کند، تعداد نودهای مطلع تقریباً دو برابر می‌شود: ۱، ۲، ۴، ۸، و همین‌طور تا حدود هزار. در این مثال تقریبی، رسیدن به حدود هزار نود حدود ده ⁨round⁩ طول می‌کشد.

پیام‌ها گاهی به نودی می‌رسند که از قبل خبر را می‌داند، پس پوشش کامل ممکن است چند ⁨round⁩ بیشتر بخواهد. رشد تعداد ⁨round⁩ها نسبت به اندازه‌ی کلاستر تقریباً لگاریتمی است: از هزار به یک میلیون نود، حدود ده ⁨round⁩ اضافه می‌شود. این‌ها الگوهای تقریبی‌اند، نه تضمین زمانی قطعی.

</div>
-->

---
layout: default
class: sc
section: Exchange
---

<div class="sc-kicker">Exchange</div>

# Push, Pull, and Push-Pull

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Push</div>
    <svg viewBox="0 0 220 90" class="sc-svg mt-2">
      <circle cx="50" cy="45" r="18" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
      <circle cx="170" cy="45" r="18" fill="rgba(147,166,189,0.15)" stroke="#93a6bd" />
      <line x1="70" y1="45" x2="150" y2="45" stroke="#f4c14a" stroke-width="2.2" />
      <text x="110" y="35" text-anchor="middle" fill="#fde68a" style="font-size:11px">send</text>
    </svg>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Fast early · redundant later</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Pull</div>
    <svg viewBox="0 0 220 90" class="sc-svg mt-2">
      <circle cx="50" cy="45" r="18" fill="rgba(147,166,189,0.15)" stroke="#93a6bd" />
      <circle cx="170" cy="45" r="18" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <line x1="150" y1="45" x2="70" y2="45" stroke="#5eead4" stroke-width="2.2" />
      <text x="110" y="35" text-anchor="middle" fill="#99f6e4" style="font-size:11px">request</text>
    </svg>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Slower early · effective late</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.24s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">Push-pull</div>
    <svg viewBox="0 0 220 90" class="sc-svg mt-2">
      <circle cx="50" cy="45" r="18" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
      <circle cx="170" cy="45" r="18" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
      <line x1="70" y1="38" x2="150" y2="38" stroke="#34d399" stroke-width="2.2" />
      <line x1="150" y1="52" x2="70" y2="52" stroke="#34d399" stroke-width="2.2" />
      <text x="110" y="28" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">both ways</text>
    </svg>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Effective across both stages</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨Push⁩، نود به‌روزرسانی را برای ⁨peer⁩ها می‌فرستد. وقتی خبر تازه است سریع پخش می‌شود؛ وقتی بیشتر نودها از قبل می‌دانند، پیام‌های تکراری زیاد می‌شود.

در ⁨Pull⁩، نود از دیگران می‌پرسد چه خبر تازه‌ای دارند. اوایل کندتر است چون کمتر کسی خبر دارد؛ اواخر مؤثرتر است چون نودهای باقی‌مانده فعالانه به‌روزرسانی را می‌طلبند.

⁨Push-pull⁩ هر دو جهت را ترکیب می‌کند: وقتی خبر تازه است و وقتی بیشتر نودها مطلع‌اند، هر دو طرف می‌توانند چیزی یاد بگیرند. به همین دلیل در عمل معمولاً مؤثرتر است.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">Versions</div>

# Versions Resolve Duplicate and Late Updates

<table class="sc-table mt-3 sc-in" style="--d:.08s">
  <thead>
    <tr>
      <th>Incoming</th>
      <th>Local</th>
      <th>Action</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="sc-mono" style="color:#a7f3d0">ALIVE, v9</td>
      <td class="sc-mono">ALIVE, v7</td>
      <td style="color:#a7f3d0">update</td>
    </tr>
    <tr>
      <td class="sc-mono" style="color:#93a6bd">ALIVE, v9</td>
      <td class="sc-mono">ALIVE, v9</td>
      <td style="color:#93a6bd">ignore (duplicate)</td>
    </tr>
    <tr>
      <td class="sc-mono" style="color:#fda4af">ALIVE, v8</td>
      <td class="sc-mono">ALIVE, v9</td>
      <td style="color:#fda4af">ignore (older)</td>
    </tr>
  </tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.2s; padding:0.85rem 1.1rem">
  <div class="sc-card-sub" style="font-size:1.05rem; line-height:1.4">A node keeps the <span style="color:#fde68a; font-weight:700">highest version</span> it has received for each entry.</div>
</div>

<!--
<div dir="rtl" lang="fa">

هر ورودی در ⁨state⁩ یک شماره‌ی ⁨version⁩ دارد. قانون ساده است: نسخه‌ی بالاتر جایگزین نسخه‌ی پایین‌تر می‌شود.

اگر ⁨ALIVE, v9⁩ برسد و محلی هنوز ⁨v7⁩ باشد، به‌روزرسانی می‌کنیم. اگر همان ⁨v9⁩ دوباره برسد، نادیده می‌گیریم. اگر ⁨v8⁩ کهنه‌تر بعد از ⁨v9⁩ برسد، باز هم نادیده می‌گیریم. پیام‌های تکراری یا خارج از ترتیب در نهایت به همان آخرین ورودی همگرا می‌شوند. اگر پیامی گم شود، تبادل‌های بعدی می‌توانند همان اطلاعات را ترمیم کنند.

</div>
-->

---
layout: default
class: sc
section: Styles
---

<div class="sc-kicker">Styles</div>

# Two Ways to Spread and Repair State

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1.15rem">
    <div class="sc-card-title" style="font-size:1.3rem; color:#fde68a">Anti-entropy</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Full-state comparison with a peer · thorough repair · higher cost per exchange</div>
    <div class="mt-4 sc-mono" style="color:#fde68a; font-size:0.95rem">complete · slower · reliable</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1.15rem">
    <div class="sc-card-title" style="font-size:1.3rem; color:#99f6e4">Rumor mongering</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Recent updates spread quickly · lower bandwidth · small chance some nodes miss an update</div>
    <div class="mt-4 sc-mono" style="color:#99f6e4; font-size:0.95rem">fast · cheap · probabilistic</div>
  </div>
</div>

<div class="sc-card good sc-in mt-3" style="--d:.28s; padding:0.8rem 1.1rem">
  <div class="sc-card-sub" style="font-size:1.05rem">Practice: rapid rumor spreading + background anti-entropy</div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Anti-entropy⁩ وضعیت کامل—یا خلاصه‌ی آن—را با یک ⁨peer⁩ مقایسه و اختلاف‌ها را ترمیم می‌کند. کامل و قابل‌اعتماد است، اما هزینه‌ی هر تبادل بالاتر است.

⁨Rumor mongering⁩ فقط به‌روزرسانی‌های تازه را پخش می‌کند و وقتی شایعه «سرد» شد، دیگر فعالانه پخش نمی‌کند. پهنای باند کمتر می‌خواهد، ولی احتمال کوچکی هست که بعضی نودها آن به‌روزرسانی را نبینند.

سیستم‌ها اغلب هر دو را ترکیب می‌کنند: ⁨rumor⁩ برای پخش سریع، و ⁨anti-entropy⁩ پس‌زمینه به‌عنوان تور ایمنی.

</div>
-->

---
layout: default
class: sc
section: Optimization
---

<div class="sc-kicker">Optimization</div>

# Merkle Trees Reduce Comparison Work

<div class="sc-lead">Compare hashes first. Exchange differing parts.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="200" y="30" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Node A</text>
    <rect x="120" y="45" width="160" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="200" y="69" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">root hash</text>
    <line x1="160" y1="81" x2="120" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <line x1="240" y1="81" x2="280" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <rect x="60" y="110" width="120" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <rect x="220" y="110" width="120" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="120" y="134" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">left ✓</text>
    <text x="280" y="134" text-anchor="middle" fill="#fda4af" style="font-size:12px">right ≠</text>
    <text x="280" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">exchange keys here</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="720" y="30" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Node B</text>
    <rect x="640" y="45" width="160" height="36" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="720" y="69" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">root hash</text>
    <line x1="680" y1="81" x2="640" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <line x1="760" y1="81" x2="800" y2="110" stroke="#2a3f5c" stroke-width="2" />
    <rect x="580" y="110" width="120" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <rect x="740" y="110" width="120" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="640" y="134" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">left ✓</text>
    <text x="800" y="134" text-anchor="middle" fill="#fda4af" style="font-size:12px">right ≠</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="200" y="200" width="520" height="40" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="226" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Cassandra uses Merkle trees for this style of comparison</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای فرستادن همه‌ی داده، نودها ابتدا ⁨hash⁩ها را مقایسه می‌کنند. اگر شاخه‌ای یکسان باشد، آن بخش را رد می‌کنند؛ اگر متفاوت باشد، فقط همان قسمت را عمیق‌تر بررسی و تبادل می‌کنند.

⁨Cassandra⁩ از ⁨Merkle trees⁩ استفاده می‌کند تا نودها ⁨hash⁩ها را بسنجند و فقط بخش‌هایی را مبادله کنند که داده‌شان فرق دارد. جزئیات ساخت درخت را از این منبع فراتر نمی‌بریم؛ ایده‌ی کلیدی همان «اول ⁨hash⁩، بعد اختلاف» است.

</div>
-->

---
layout: default
class: sc
section: Membership
---

<div class="sc-kicker">Membership</div>

# Cluster Membership: Joining and Leaving

<div class="sc-lead">Seed nodes help a newcomer enter the cluster.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="160" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-dasharray="6 4" />
    <text x="120" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">New node</text>
    <text x="120" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">joins</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="200" y1="120" x2="300" y2="120" stroke="#f4c14a" stroke-width="2.4" />
    <text x="250" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">contact</text>
    <rect x="300" y="70" width="160" height="100" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="380" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Seed</text>
    <text x="380" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">known address</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <line x1="460" y1="100" x2="560" y2="70" stroke="#5eead4" stroke-width="2" />
    <line x1="460" y1="120" x2="560" y2="120" stroke="#5eead4" stroke-width="2" />
    <line x1="460" y1="140" x2="560" y2="170" stroke="#5eead4" stroke-width="2" />
    <circle cx="590" cy="65" r="20" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="590" cy="120" r="20" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="590" cy="175" r="20" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="680" cy="90" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <circle cx="680" cy="150" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <circle cx="760" cy="120" r="18" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="680" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">membership spreads by gossip</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نود تازه‌وارد آدرس‌های پیکربندی‌شده‌ی ⁨seed nodes⁩ را دارد. به یکی از آن‌ها وصل می‌شود، عضویت فعلی را از راه ⁨gossip⁩ یاد می‌گیرد، و خودش هم وارد جدول عضویت می‌شود. سپس خبر پیوستن او از طریق تبادل‌های بعدی به بقیه‌ی کلاستر می‌رسد.

برای خروج برنامه‌ریزی‌شده، نود می‌تواند قبل از خاموش‌شدن، ترک خود را اعلام کند تا دیگران زودتر از تشخیص شکست مبتنی بر سکوت، او را از ⁨view⁩ حذف کنند.

</div>
-->

---
layout: default
class: sc
section: Failure
---

<div class="sc-kicker">Failure detection</div>

# Gossip-Based Failure Detection

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th>Node</th>
      <th>Heartbeat</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>A</td>
      <td class="sc-mono">1042 → 1052</td>
      <td style="color:#a7f3d0">alive</td>
    </tr>
    <tr>
      <td>B</td>
      <td class="sc-mono">988 → 998</td>
      <td style="color:#a7f3d0">alive</td>
    </tr>
    <tr>
      <td>C</td>
      <td class="sc-mono">731 → 731</td>
      <td style="color:#fda4af">suspected failed</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <rect x="60" y="25" width="200" height="60" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="160" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">ALIVE</text>
    <text x="290" y="62" fill="#93a6bd" style="font-size:22px">→</text>
    <rect x="330" y="25" width="220" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="440" y="62" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">SUSPECT</text>
    <text x="580" y="62" fill="#93a6bd" style="font-size:22px">→</text>
    <rect x="620" y="25" width="220" height="60" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="730" y="62" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">DEAD</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر نود شمارنده‌ی ⁨heartbeat⁩ خود را در تبادل‌های ⁨gossip⁩ جلو می‌برد. بقیه از طریق ⁨peer⁩های مختلف این شمارنده را می‌بینند. اگر شمارنده‌ی ⁨C⁩ روی ۷۳۱ ثابت بماند و بقیه جلو بروند، بعد از یک ⁨timeout⁩ ممکن است ⁨C⁩ مشکوک به شکست شود.

مزیت مهم: خبر از مسیرهای متعدد می‌آید، نه فقط مشاهده‌ی مستقیم یک همسایه. نکته‌ی احتیاطی: ⁨heartbeat⁩ یعنی نود اخیراً در ⁨gossip⁩ شرکت کرده؛ لزوماً ثابت نمی‌کند برنامه‌ی کاربردی‌اش سالم است. مسیر حالت معمولاً ⁨ALIVE → SUSPECT → DEAD⁩ است.

</div>
-->

---
layout: default
class: sc
section: SWIM
---

<div class="sc-kicker">SWIM</div>

# SWIM: Probe, Then Suspect

<div class="sc-lead">Direct ping → Indirect probes → Suspect → Declare failed after timeout</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="80" cy="120" r="22" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
    <text x="80" y="125" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">A</text>
    <circle cx="280" cy="120" r="22" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
    <text x="280" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">B</text>
    <line x1="102" y1="120" x2="258" y2="120" stroke="#5eead4" stroke-width="2.2" />
    <text x="180" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">direct ping</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="180" cy="40" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="180" cy="200" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="180" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">C</text>
    <text x="180" y="205" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">D</text>
    <line x1="95" y1="105" x2="165" y2="50" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 3" />
    <line x1="95" y1="135" x2="165" y2="190" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="5 3" />
    <line x1="195" y1="50" x2="265" y2="105" stroke="#34d399" stroke-width="1.8" />
    <line x1="195" y1="190" x2="265" y2="135" stroke="#34d399" stroke-width="1.8" />
    <text x="120" y="75" fill="#fde68a" style="font-size:11px">ask</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="380" y="40" width="240" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="500" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Any peer responds</text>
    <text x="500" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">clear suspicion · B alive</text>
    <rect x="380" y="140" width="240" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="500" y="175" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">No response in timeout</text>
    <text x="500" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">declare failed</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="660" y="70" width="230" height="120" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="775" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Failure detection</text>
    <text x="775" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">separated from</text>
    <text x="775" y="165" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">membership dissemination</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨SWIM⁩ تشخیص شکست را از پخش به‌روزرسانی عضویت جدا می‌کند. ابتدا ⁨A⁩ مستقیماً ⁨B⁩ را ⁨ping⁩ می‌کند. اگر پاسخی نیاید، از چند ⁨peer⁩ دیگر می‌خواهد ⁨B⁩ را برایش بررسی کنند.

اگر هر کدام پاسخی بگیرند، سوءظن پاک می‌شود—مشکل ممکن است فقط مسیر ⁨A↔B⁩ بوده باشد. اگر در ⁨timeout⁩ هیچ‌کدام موفق نشوند، ⁨B⁩ مشکوک و سپس در صورت ادامه‌ی سکوت، شکست‌خورده اعلام می‌شود.

</div>
-->

---
layout: default
class: sc
section: SWIM
---

<div class="sc-kicker">SWIM</div>

# SWIM Membership Dissemination

<div class="sc-lead">Piggyback membership updates on ping messages.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="160" cy="120" r="26" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
    <text x="160" y="126" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">A</text>
    <circle cx="420" cy="120" r="26" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
    <text x="420" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">B</text>
    <line x1="186" y1="110" x2="394" y2="110" stroke="#f4c14a" stroke-width="2.2" />
    <line x1="394" y1="130" x2="186" y2="130" stroke="#5eead4" stroke-width="2.2" />
    <rect x="230" y="55" width="140" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="300" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">ping + join/fail</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="560" y="40" width="320" height="180" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="720" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Low overhead</text>
    <text x="720" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">updates ride on messages</text>
    <text x="720" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">already being exchanged</text>
    <text x="720" y="185" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">memberlist · Consul · Serf</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨SWIM⁩، به‌روزرسانی‌های عضویت—پیوستن، سوءظن، یا شکست—روی همان پیام‌های ⁨ping⁩ که برای تشخیص زنده‌بودن رد و بدل می‌شوند سوار می‌شوند. این کار سربار را پایین نگه می‌دارد چون پیام جداگانه‌ی سنگینی لازم نیست.

پیاده‌سازی شناخته‌شده‌ی ⁨HashiCorp⁩ به نام ⁨memberlist⁩ همین الگو را دارد و در ⁨Consul⁩ و ⁨Serf⁩ استفاده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Uses
---

<div class="sc-kicker">Uses</div>

# Where Gossip Is Used

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Cassandra</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">Membership · status · token ownership · roughly once/sec with a few peers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Amazon Dynamo</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">Membership changes and partition information (2007 paper)</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Redis Cluster</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">Cluster bus shares node status and hash-slot responsibility</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Consul</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">SWIM-based gossip via memberlist for membership and failure detection</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Bitcoin</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">Peer-to-peer spreading of transactions and blocks</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.26s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Pattern</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.88rem">Usually cluster metadata — not the application’s actual data</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Cassandra⁩ عضویت، وضعیت نود و مالکیت ⁨token⁩ را تقریباً هر ثانیه با چند ⁨peer⁩ مبادله می‌کند. ⁨Amazon Dynamo⁩ در مقاله‌ی ۲۰۰۷ از ⁨gossip⁩ برای تغییرات عضویت و اطلاعات پارتیشن استفاده می‌کند.

⁨Redis Cluster⁩ روی ⁨cluster bus⁩ وضعیت نود و مسئولیت ⁨hash-slot⁩ را پخش می‌کند. ⁨Consul⁩ با ⁨memberlist⁩ مبتنی بر ⁨SWIM⁩ عضویت و تشخیص شکست را انجام می‌دهد. ⁨Bitcoin⁩ و شبکه‌های مشابه، تراکنش‌ها و بلوک‌ها را به‌صورت ⁨peer-to-peer⁩ پخش می‌کنند.

نکته‌ی مشترک: ⁨gossip⁩ معمولاً ⁨metadata⁩ کلاستر را توزیع می‌کند، نه داده‌ی اصلی برنامه را.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Benefits</div>

# Why Gossip Scales

<div class="sc-chips mt-1">
  <div class="sc-chip gold sc-in" style="--d:.06s">Small peer set</div>
  <div class="sc-chip teal sc-in" style="--d:.1s">No central coordinator</div>
  <div class="sc-chip good sc-in" style="--d:.14s">Multiple paths</div>
  <div class="sc-chip sc-in" style="--d:.18s">Version-based merge</div>
  <div class="sc-chip sc-in" style="--d:.22s">Decentralized</div>
</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.28s">
    <circle cx="120" cy="90" r="20" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">A</text>
    <circle cx="280" cy="50" r="18" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="280" cy="130" r="18" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="440" cy="90" r="20" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-dasharray="5 3" />
    <text x="440" y="95" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">X</text>
    <circle cx="600" cy="50" r="18" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <circle cx="600" cy="130" r="18" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <circle cx="760" cy="90" r="20" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <line x1="140" y1="80" x2="260" y2="55" stroke="#5eead4" stroke-width="2" />
    <line x1="140" y1="100" x2="260" y2="125" stroke="#5eead4" stroke-width="2" />
    <line x1="298" y1="50" x2="580" y2="50" stroke="#34d399" stroke-width="2" />
    <line x1="298" y1="130" x2="580" y2="130" stroke="#34d399" stroke-width="2" />
    <line x1="618" y1="55" x2="740" y2="85" stroke="#a5b4fc" stroke-width="2" />
    <line x1="618" y1="125" x2="740" y2="95" stroke="#a5b4fc" stroke-width="2" />
    <text x="440" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">failed node / lost message · update still arrives via alternate paths</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا ⁨gossip⁩ مقیاس می‌شود؟ در هر ⁨round⁩ فقط با تعداد کمی ⁨peer⁩ حرف می‌زنید، نه با همه. ⁨coordinator⁩ مرکزی وجود ندارد که نقطه‌ی شکست واحد شود.

اگر نودی از کار بیفتد یا پیامی گم شود، مسیرهای جایگزین از طریق ⁨peer⁩های دیگر همان خبر را می‌رسانند. قوانین ادغام مبتنی بر ⁨version⁩ نسبتاً ساده‌اند و کل سیستم به‌صورت غیرمتمرکز کار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Limits</div>

# Limits and Risks

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Eventual consistency</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Nodes can temporarily hold different views</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Redundant traffic</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Random exchanges often repeat known facts</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Growing state</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Full-view messages grow with cluster size</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Debugging and trust</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35">Random paths are hard to trace · untrusted peers need safeguards</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="15" width="200" height="65" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="180" y="45" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Node · stale view</text>
    <text x="180" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still on older update</text>
    <rect x="360" y="15" width="200" height="65" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Peers · newer</text>
    <text x="460" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:11px">already converged</text>
    <rect x="640" y="15" width="220" height="65" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">not for immediate agreement</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نودها ممکن است موقتاً ⁨view⁩های متفاوتی داشته باشند. برای توافق فوری—مثل انتخاب یک ⁨leader⁩—⁨gossip⁩ مناسب نیست.

تبادل تصادفی پیام‌های تکراری می‌سازد. اگر ⁨view⁩ کامل فرستاده شود، اندازه‌ی پیام با رشد کلاستر بزرگ می‌شود. مسیرهای تصادفی دیباگ را سخت می‌کنند. و اگر ⁨peer⁩ها قابل‌اعتماد نباشند، اطلاعات نادرست می‌تواند پخش شود؛ برای محیط‌های غیرقابل‌اعتماد به محافظت‌های اضافی نیاز است—جزئیات امنیتی را فراتر از این هشدار گسترش نمی‌دهیم.

</div>
-->

---
layout: default
class: sc
section: Tuning
---

<div class="sc-kicker">Tuning</div>

# Tuning Gossip

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th>Knob</th>
      <th>Lower / shorter</th>
      <th>Higher / longer</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Gossip interval</td>
      <td style="color:#a7f3d0">Faster spread · more traffic</td>
      <td style="color:#fda4af">Less traffic · slower spread</td>
    </tr>
    <tr>
      <td>Fanout</td>
      <td style="color:#fda4af">Fewer messages · more rounds</td>
      <td style="color:#a7f3d0">Fewer rounds · more msgs/round</td>
    </tr>
    <tr>
      <td>Failure timeout</td>
      <td style="color:#fda4af">Faster detect · false suspicions</td>
      <td style="color:#a7f3d0">Fewer false alarms · slower detect</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="20" width="400" height="60" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="70" y="55" fill="#93a6bd" style="font-size:13px">speed</text>
    <rect x="120" y="42" width="240" height="14" rx="7" fill="rgba(42,63,92,0.9)" />
    <circle cx="280" cy="49" r="11" fill="#f4c14a" />
    <text x="400" y="55" fill="#93a6bd" style="font-size:13px">traffic</text>
    <rect x="480" y="20" width="400" height="60" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="510" y="55" fill="#93a6bd" style="font-size:12px">timeout</text>
    <rect x="575" y="42" width="220" height="14" rx="7" fill="rgba(42,63,92,0.9)" />
    <circle cx="690" cy="49" r="11" fill="#5eead4" />
    <text x="820" y="55" fill="#93a6bd" style="font-size:12px">false ±</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Gossip interval⁩ کوتاه‌تر پخش را سریع‌تر می‌کند ولی ترافیک را بالا می‌برد. ⁨Fanout⁩ بالاتر تعداد ⁨round⁩ها را کم می‌کند اما پیام در هر ⁨round⁩ بیشتر می‌شود.

⁨Failure timeout⁩ کوتاه خطر سوءظن نادرست را زیاد می‌کند؛ ⁨timeout⁩ بلند تشخیص نودهای واقعاً شکست‌خورده را دیر می‌کند. سیستم‌ها معمولاً پیش‌فرض‌هایی می‌دهند که تیم‌ها بر اساس اندازه‌ی کلاستر و شرایط شبکه تنظیم می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Comparison</div>

# Gossip vs. Consensus

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1rem">
  <thead>
    <tr>
      <th></th>
      <th style="color:#fde68a">Gossip</th>
      <th style="color:#99f6e4">Consensus</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Outcome</td>
      <td>Eventual convergence</td>
      <td>Agreement on values and order</td>
    </tr>
    <tr>
      <td>Cost</td>
      <td>A few messages per node per round</td>
      <td>A majority must respond per decision</td>
    </tr>
    <tr>
      <td>Scale</td>
      <td>Supports thousands of nodes</td>
      <td>Commonly three or five voting nodes</td>
    </tr>
    <tr>
      <td>Fits</td>
      <td>Membership and health</td>
      <td>Leader election · config changes</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <rect x="60" y="15" width="380" height="65" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="250" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Gossip layer · cluster metadata</text>
    <rect x="480" y="15" width="380" height="65" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="670" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Small consensus group · strict decisions</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Gossip⁩ و ⁨consensus⁩ مسئله‌های متفاوتی را حل می‌کنند. ⁨Gossip⁩ اطلاعات را در مقیاس بزرگ پخش می‌کند ولی اختلاف موقت را می‌پذیرد. ⁨Consensus⁩—مثل ⁨Raft⁩—توافق قوی‌تر و ترتیب تصمیم‌ها را با هماهنگی اکثریت می‌دهد، معمولاً روی سه یا پنج نود رأی‌دهنده.

بسیاری از سیستم‌ها هر دو را دارند: لایه‌ی ⁨gossip⁩ برای ⁨metadata⁩ و سلامت، و یک گروه کوچک ⁨consensus⁩ برای تصمیم‌های سخت مثل انتخاب ⁨leader⁩ یا تغییر پیکربندی.

</div>
-->

---
layout: default
class: sc
section: Guidance
---

<div class="sc-kicker">Guidance</div>

# When to Use Gossip

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.2rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#a7f3d0">Good for</div>
    <ul class="sc-list pros mt-3">
      <li class="item" style="font-size:1.05rem">Membership</li>
      <li class="item" style="font-size:1.05rem">Health</li>
      <li class="item" style="font-size:1.05rem">Load</li>
      <li class="item" style="font-size:1.05rem">Ownership metadata</li>
    </ul>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:1.2rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#fecaca">Not for</div>
    <ul class="sc-list cons mt-3">
      <li class="item" style="font-size:1.05rem">Immediate agreement</li>
      <li class="item" style="font-size:1.05rem">Exactly-once decisions</li>
      <li class="item" style="font-size:1.05rem">Every node agreeing at once</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Gossip⁩ برای کلاسترهای بزرگ مناسب است؛ جایی که رسیدن به‌روزرسانی به همه ممکن است چند ثانیه طول بکشد و این تأخیر قابل‌قبول باشد: عضویت، سلامت، بار، و ⁨metadata⁩ مالکیت.

اگر هر نود باید فوراً توافق کند، یا یک تصمیم باید دقیقاً یک‌بار توافق شود، به ⁨consensus⁩ نیاز دارید. و تا جایی که ممکن است از پیاده‌سازی‌ها یا کتابخانه‌های جاافتاده استفاده کنید، به‌جای ساختن پروتکل از صفر.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing</div>

# Spread Information, Use Consensus for Agreement

<div class="sc-lead" style="font-size:1.6rem; color:#fde68a; font-weight:700">Gossip spreads. Consensus decides.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="420" height="170" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="250" y="60" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">GOSSIP</text>
    <circle cx="140" cy="120" r="16" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <circle cx="220" cy="100" r="14" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="220" cy="140" r="14" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="300" cy="110" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <circle cx="300" cy="150" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <circle cx="370" cy="125" r="14" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" />
    <text x="250" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">membership · health · metadata</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="500" y="20" width="380" height="170" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="690" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">CONSENSUS</text>
    <circle cx="610" cy="120" r="18" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <text x="610" y="125" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">L</text>
    <circle cx="690" cy="120" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="770" cy="120" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="690" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">leader election · config change</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: نودها با ⁨peer⁩های تصادفی تبادل می‌کنند؛ پخش تقریباً لگاریتمی است؛ ⁨push-pull⁩ در عمل مؤثر است؛ ⁨version⁩ها تکرار و تأخیر را حل می‌کنند؛ ⁨anti-entropy⁩ و ⁨rumor mongering⁩ مکمل‌اند؛ ⁨SWIM⁩ با سوءظن و ⁨probe⁩ غیرمستقیم کار می‌کند؛ و محدودیت اصلی ⁨eventual consistency⁩ است.

⁨Gossip⁩ برای پخش مقیاس‌پذیر اطلاعات است. ⁨Consensus⁩ برای توافق سخت. وقتی هر کدام را در جای درستش بگذارید، کلاستر هم بزرگ می‌ماند و هم برای تصمیم‌های حیاتی منظم عمل می‌کند.

</div>
-->
