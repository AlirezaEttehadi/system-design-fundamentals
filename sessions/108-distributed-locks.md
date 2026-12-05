---
theme: default
title: Distributed Locks
info: |
  Distributed Locks — System Design Fundamentals, Session 108.
  A Persian-narrated educational video covering why locks are used, why they
  fail under distributed conditions, coordination-service and database locks,
  conditional writes, Redis and Redlock limits, fencing tokens, operational
  guidance, and alternatives.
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
  ogTitle: Distributed Locks
  ogDescription: Leases, failures, and fencing in distributed systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 108</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Distributed<br><span style="color:#f4c14a">Locks</span></h1>
<div class="mt-4 text-xl muted leading-snug">Leases, failures, and fencing.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="70" :y="70" :scale="0.48" label="Client A" :labelSize="11" />
    <ScGlyph kind="app" :x="70" :y="160" :scale="0.48" label="Client B" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="70" :y="250" :scale="0.48" label="Client C" :labelSize="11" state="dim" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="105" y1="70" x2="185" y2="145" stroke="#2a3f5c" stroke-width="2" />
    <line x1="105" y1="160" x2="185" y2="160" stroke="#2a3f5c" stroke-width="2" />
    <line x1="105" y1="250" x2="185" y2="175" stroke="#2a3f5c" stroke-width="2" />
    <rect x="185" y="115" width="120" height="90" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="245" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Lock store</text>
    <text x="245" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">who may act</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <line x1="305" y1="160" x2="375" y2="160" stroke="#5eead4" stroke-width="2.2" />
    <ScGlyph kind="storage" :x="400" :y="160" :scale="0.55" label="Shared resource" :labelSize="11" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و هشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Distributed Locks⁩ است: ⁨lease⁩ها، شکست‌ها، و ⁨fencing⁩.

هدف ظاهراً ساده است: یک ⁨client⁩ روی یک منبع مشترک کار کند و بقیه منتظر بمانند، دوباره تلاش کنند، یا از کار بگذرند. روی تخته‌سفید این ایده ساده به نظر می‌رسد؛ در سیستم‌های توزیع‌شده مکث‌ها، پارتیشن‌ها و اختلاف ساعت‌ها همان سادگی را می‌شکنند. در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم چرا قفل لازم می‌شود، کجا از کار می‌افتد، چه پیاده‌سازی‌هایی رایج‌اند، نقش ⁨fencing token⁩ چیست، و چه وقت اصلاً نباید قفل بگیریم. بیایید شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Why Use a Distributed Lock?

<div class="sc-lead">Prevent overlapping work</div>

<div class="sc-chips mt-1">
  <div class="sc-chip sc-in" style="--d:.06s">Scheduled job</div>
  <div class="sc-chip sc-in" style="--d:.1s">Shared write</div>
  <div class="sc-chip sc-in" style="--d:.14s">Migration</div>
  <div class="sc-chip sc-in" style="--d:.18s">Single-flight</div>
</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <ScGlyph kind="worker" :x="90" :y="90" :scale="0.5" label="W1" :labelSize="11" />
    <ScGlyph kind="worker" :x="210" :y="90" :scale="0.5" label="W2" :labelSize="11" state="dim" />
    <ScGlyph kind="worker" :x="330" :y="90" :scale="0.5" label="W3" :labelSize="11" state="dim" />
    <text x="210" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">request the lock</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <line x1="380" y1="90" x2="470" y2="90" stroke="#2a3f5c" stroke-width="2" />
    <rect x="470" y="45" width="150" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="545" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Granted</text>
    <text x="545" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">to W1 only</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <line x1="620" y1="90" x2="720" y2="90" stroke="#34d399" stroke-width="2.2" />
    <rect x="720" y="50" width="160" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="800" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Proceed</text>
    <text x="800" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">others wait / skip</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قفل توزیع‌شده برای جلوگیری از کار هم‌پوشان است: ⁨job⁩ زمان‌بندی‌شده، نوشتن مشترک، ⁨migration⁩، یا ⁨single-flight⁩ تا یک کار تکراری دوباره اجرا نشود.

نمونه‌ی روزمره: چند ⁨replica⁩ ممکن است هم‌زمان ⁨job⁩ صورتحساب روزانه را اجرا کنند. اگر فقط یک ماشین ثابت را مسئول کنید، با شکست همان ماشین کار متوقف می‌شود. ⁨lock store⁩ منبع حقیقت می‌شود برای این‌که الان چه کسی اجازه دارد عمل کند؛ بقیه منتظر می‌مانند، دوباره تلاش می‌کنند، یا از اجرا می‌گذرند.

</div>
-->

---
layout: default
class: sc
section: Contrast
---

<div class="sc-kicker">Contrast</div>

# A Distributed Lock Is Not a Local Mutex

<div class="sc-lead">Crashes · Pauses · Partitions · Clock skew</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="16" width="420" height="245" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="230" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">LOCAL MUTEX</text>
    <ScGlyph kind="app" :x="140" :y="130" :scale="0.55" label="Thread A" :labelSize="11" />
    <ScGlyph kind="app" :x="320" :y="130" :scale="0.55" label="Thread B" :labelSize="11" state="dim" />
    <text x="230" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:13px">OS · shared memory</text>
    <text x="230" y="230" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">one failure domain</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="420" height="245" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="690" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">DISTRIBUTED CLIENTS</text>
    <ScGlyph kind="app" :x="580" :y="110" :scale="0.45" label="C1" :labelSize="10" />
    <ScGlyph kind="app" :x="800" :y="110" :scale="0.45" label="C2" :labelSize="10" />
    <rect x="620" y="165" width="140" height="48" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="690" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Lock store</text>
    <text x="690" y="235" text-anchor="middle" fill="#fda4af" style="font-size:12px">pauses · lost msgs · clock disagreement</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨mutex⁩ محلی به این خاطر قابل‌اعتماد است که سیستم‌عامل نخ‌ها را کنترل می‌کند و همه در یک حافظه‌ی مشترک و یک دامنه‌ی شکست زندگی می‌کنند. قفل توزیع‌شده چنین تضمینی ندارد.

فرآیندها ممکن است کرَش کنند، مکث طولانی کنند، شبکه پارتیشن شود، یا ساعت‌ها از هم فاصله بگیرند. پیام‌ها دیر برسند یا گم شوند. پس «من قفل را دارم» یک باور محلی است، نه حقیقت مطلق در کل سیستم. این تفاوت، اساس همه‌ی شکست‌های بعدی است.

</div>
-->

---
layout: default
class: sc
section: Failure
---

<div class="sc-kicker">Failure Mode</div>

# The Stale Holder Problem

<div class="sc-lead">Lease expires while the process is paused</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="55" x2="880" y2="55" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="80" cy="55" r="9" fill="#34d399" />
    <text x="80" y="30" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">t0 · C1 lease 30s</text>
    <rect x="200" y="30" width="220" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-dasharray="6 4" />
    <text x="310" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">C1 paused 45s</text>
    <circle cx="480" cy="55" r="9" fill="#fb7185" />
    <text x="480" y="30" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">lease expires</text>
    <circle cx="620" cy="55" r="9" fill="#5eead4" />
    <text x="620" y="30" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">C2 acquires</text>
    <circle cx="800" cy="55" r="9" fill="#f87171" />
    <text x="800" y="30" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">both write?</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="60" y="110" width="380" height="130" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="250" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Client 1</text>
    <text x="250" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">still believes it owns the lock</text>
    <text x="250" y="205" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">resumes → attempts write</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="110" width="380" height="130" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="670" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Client 2</text>
    <text x="670" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">new holder after expiry</text>
    <text x="670" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">also writes the resource</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی کلاسیک: ⁨Client 1⁩ یک ⁨lease⁩ سی‌ثانیه‌ای می‌گیرد، سپس حدود چهل‌وپنج ثانیه مکث می‌کند—مثلاً به‌خاطر ⁨GC pause⁩. سرویس قفل ⁨lease⁩ را منقضی می‌کند و ⁨Client 2⁩ قفل را می‌گیرد. وقتی ⁨Client 1⁩ از خواب بیدار می‌شود، هنوز در حافظه‌اش فکر می‌کند مالک است و می‌نویسد.

خودِ قفل به منبع محافظت‌شده نمی‌گوید کدام نویسنده جاری است. فقط مالکیت را در ⁨lock store⁩ جابه‌جا کرده؛ نوشتن کهنه هنوز ممکن است برسد. این همان ⁨stale holder problem⁩ است.

</div>
-->

---
layout: default
class: sc
section: Uncertainty
---

<div class="sc-kicker">Uncertainty</div>

# Three Sources of Uncertainty

<div class="sc-lead">Pauses · Clock skew · Network uncertainty</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Process pauses</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">GC · scheduling · swap freeze the holder past lease expiry</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Clock skew</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Machines disagree on wall time · client-side expiry is risky</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Network uncertainty</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Delayed or lost grant, renewal, or release messages</div>
  </div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.34s">
    <rect x="40" y="15" width="840" height="70" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="45" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Late grant · lost renewal · release arriving after expiry</text>
    <text x="460" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">the client and the lock store can briefly disagree about ownership</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه منبع ابهام را جدا کنید. اول، مکث فرآیند: ⁨GC⁩، زمان‌بندی، یا ⁨swap⁩ می‌تواند دارنده را از انقضای ⁨lease⁩ عقب بیندازد بدون این‌که خودش بفهمد. دوم، ⁨clock skew⁩: ماشین‌ها درباره‌ی زمان دیوار اختلاف دارند؛ اگر انقضا را با ساعت محلی ⁨client⁩ بسنجید، خطر هم‌پوشانی بیشتر می‌شود.

سوم، عدم‌قطعیت شبکه: پاسخ ⁨grant⁩ یا ⁨renewal⁩ دیر برسد، یک ⁨renewal⁩ گم شود، یا ⁨release⁩ بعد از انقضا برسد. در همه‌ی این حالات، باور ⁨client⁩ و وضعیت ⁨lock store⁩ می‌توانند موقتاً از هم جدا شوند.

</div>
-->

---
layout: default
class: sc
section: Properties
---

<div class="sc-kicker">Correctness</div>

# Correctness Properties

<div class="sc-lead">What a strong distributed lock must deliver</div>

<table class="sc-table mt-3">
  <thead>
    <tr>
      <th>Property</th>
      <th>Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s"><td>Mutual exclusion</td><td>At most one active holder under failures, not only in healthy tests</td></tr>
    <tr class="sc-in" style="--d:.1s"><td>Liveness</td><td>After a crash or expiry, another client can eventually acquire</td></tr>
    <tr class="sc-in" style="--d:.14s"><td>Fault tolerance</td><td>Progress continues when some participants or store nodes fail</td></tr>
    <tr class="sc-in" style="--d:.18s"><td>Fencing</td><td>Stale holders cannot complete protected mutations</td></tr>
    <tr class="sc-in" style="--d:.22s"><td>Bounded waiting</td><td>Waiters make progress within a reasonable bound</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

قبل از انتخاب ابزار، ویژگی‌ها را روشن کنید. ⁨Mutual exclusion⁩ یعنی حداکثر یک دارنده‌ی فعال—حتی هنگام شکست، نه فقط در تست سالم. ⁨Liveness⁩ یعنی بعد از کرَش یا انقضا، ⁨client⁩ دیگری بالاخره بتواند قفل بگیرد. ⁨Fault tolerance⁩ یعنی با شکست بعضی شرکت‌کنندگان یا نودهای ذخیره، پیشرفت ممکن بماند.

⁨Fencing⁩ جلوی جهش‌های کهنه‌ی دارنده‌ی قبلی را می‌گیرد. ⁨Bounded waiting⁩ یعنی منتظرها در بازه‌ی معقول پیشرفت کنند. اگر در پارتیشن دو ⁨client⁩ بتوانند عمل کنند، آن چیز فقط یک «راهنمایی» است، نه قفل قویِ ⁨mutual exclusion⁩.

</div>
-->

---
layout: default
class: sc
section: Approach 1
---

<div class="sc-kicker">Approach 1</div>

# Coordination-Service Locks

<div class="sc-lead">Claim → Watch → Renew → Release</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="80" :scale="0.48" label="App" :labelSize="11" />
    <ScGlyph kind="app" :x="100" :y="180" :scale="0.48" label="App" :labelSize="11" state="dim" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="145" y1="80" x2="280" y2="130" stroke="#2a3f5c" stroke-width="2" />
    <line x1="145" y1="180" x2="280" y2="145" stroke="#2a3f5c" stroke-width="2" />
    <rect x="280" y="70" width="280" height="120" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="420" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Coordination service</text>
    <text x="420" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">ZooKeeper · etcd · Consul</text>
    <text x="420" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">consensus-backed building blocks</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="620" y="55" width="250" height="150" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="745" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1 Claim</text>
    <text x="745" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2 Watch</text>
    <text x="745" y="146" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">3 Renew</text>
    <text x="745" y="174" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">4 Release</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد اول: سرویس‌های هماهنگی مثل ⁨ZooKeeper⁩، ⁨etcd⁩ و ⁨Consul⁩. این‌ها بلوک‌های ساخت قفل را روی پروتکل‌های ⁨consensus⁩ خودشان می‌دهند. الگوی کلی ⁨session⁩ یا ⁨lease⁩ است: ادعا کنید، در صورت نیاز ⁨watch⁩ کنید، قبل از انقضا تمدید کنید، و در پایان آزاد کنید.

هزینه‌ی عملیاتی واقعی است: باید کلاستر هماهنگی را اجرا، پایش و ایمن نگه دارید. در عوض، مالکیت روی سمت اکثریت پارتیشن منظم می‌ماند و بعد از دارنده‌ی بی‌پاسخ قابل پاک‌سازی است.

</div>
-->

---
layout: default
class: sc
section: ZooKeeper
---

<div class="sc-kicker">ZooKeeper</div>

# ZooKeeper Lock Recipe

<div class="sc-lead">Ordered ephemeral sequential nodes under <span class="sc-mono" style="color:#fde68a">/locks/billing/</span></div>

<svg viewBox="0 0 920 255" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="200" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="140" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">seq 0001</text>
    <text x="140" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">holds the lock</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="300" y="30" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="400" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">seq 0002</text>
    <text x="400" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">watches 0001</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="560" y="30" width="200" height="90" rx="14" fill="rgba(147,166,189,0.12)" stroke="#2a3f5c" />
    <text x="660" y="70" text-anchor="middle" fill="#cbd5e1" style="font-size:15px" font-weight="800">seq 0003</text>
    <text x="660" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">watches 0002</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <path d="M240 75 H290" stroke="#34d399" stroke-width="2" fill="none" marker-end="url(#arrow)" />
    <path d="M500 75 H550" stroke="#5eead4" stroke-width="2" fill="none" />
    <rect x="80" y="160" width="760" height="70" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Lowest sequence wins · predecessor watch avoids waking every waiter</text>
    <text x="460" y="213" text-anchor="middle" fill="#93a6bd" style="font-size:12px">session expiry deletes the ephemeral node and releases the claim</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دستورالعمل ⁨ZooKeeper⁩: هر نامزد یک نود ⁨ephemeral sequential⁩ زیر مسیرهایی مثل ⁨/locks/billing/⁩ می‌سازد. کوچک‌ترین شماره‌ی دنباله برنده‌ی قفل است. بقیه فقط پیش‌نیای بلافاصله‌ی خود را ⁨watch⁩ می‌کنند، نه همه‌ی صف را.

وقتی پیش‌نیا ناپدید شد، دوباره فهرست را چک کنید تا مطمئن شوید حالا کوچک‌ترین هستید. انقضای ⁨session⁩ نود موقت را پاک می‌کند و ادعا آزاد می‌شود. ⁨watch⁩ روی پیش‌نیا از بیدار شدن هم‌زمان همه‌ی منتظرها جلوگیری می‌کند.

</div>
-->

---
layout: default
class: sc
section: etcd / Consul
---

<div class="sc-kicker">etcd · Consul</div>

# etcd and Consul Lock Patterns

<div class="sc-lead">Lease or session attached to a lock key · auto-cleanup on loss</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">etcd: lease + transaction</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Conditional lock-key creation · keep the lease alive · key deleted when renewal stops</div>
    <div class="mt-4 sc-mono" style="color:#fde68a; font-size:0.95rem">fencing via modify revision</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Consul: session + key lock</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">TTL · health-check · agent-liveness options invalidate the session and free the key</div>
    <div class="mt-4 sc-mono" style="color:#fde68a; font-size:0.95rem">fencing via modify index</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨etcd⁩ معمولاً یک ⁨lease⁩ می‌گیرید، کلید قفل را با ⁨transaction⁩ شرطی می‌سازید، و ⁨lease⁩ را زنده نگه می‌دارید. اگر تمدید متوقف شود، کلید پاک می‌شود. ⁨modify revision⁩ می‌تواند به‌عنوان شناسه‌ی افزایشی برای ⁨fencing⁩ به کار برود.

در ⁨Consul⁩، یک ⁨session⁩ با گزینه‌هایی مثل ⁨TTL⁩، ⁨health-check⁩، یا زنده‌بودن ⁨agent⁩ به کلید قفل وصل می‌شود. وقتی ⁨session⁩ نامعتبر شود، کلید آزاد می‌شود. ⁨modify index⁩ نقش مشابهی برای ترتیب مالکیت دارد.

</div>
-->

---
layout: default
class: sc
section: Tradeoffs
---

<div class="sc-kicker">Tradeoffs</div>

# Coordination-Service Tradeoffs

<div class="sc-lead">Strong consistency and recovery versus extra system cost</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.15rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#a7f3d0">Benefits</div>
    <ul class="sc-list pros mt-3">
      <li class="item" style="font-size:1.05rem">Mutual exclusion on the majority side</li>
      <li class="item" style="font-size:1.05rem">Cleanup after an unresponsive holder</li>
      <li class="item" style="font-size:1.05rem">Ordered identifiers for fencing</li>
    </ul>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:1.15rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#fecaca">Costs</div>
    <ul class="sc-list cons mt-3">
      <li class="item" style="font-size:1.05rem">Another distributed system to run</li>
      <li class="item" style="font-size:1.05rem">Network latency on every acquire / renew</li>
      <li class="item" style="font-size:1.05rem">Usually a few ms in-region · longer cross-region</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این سرویس‌ها ⁨mutual exclusion⁩ را روی سمت اکثریت پارتیشن نگه می‌دارند و می‌توانند بعد از دارنده‌ی بی‌پاسخ پاک‌سازی کنند. شناسه‌های مرتب هم برای ⁨fencing⁩ مفیدند.

هزینه: یک سیستم توزیع‌شده‌ی اضافه، به‌همراه تأخیر شبکه روی هر ⁨acquire⁩ و ⁨renew⁩. از نظر کیفی، داخل یک منطقه معمولاً چند میلی‌ثانیه است و بین مناطق طولانی‌تر. اگر همین سرویس را از قبل دارید—مثلاً برای ⁨Kubernetes⁩—هزینه‌ی حاشیه‌ای کمتر است؛ اگر نه، باید آن را در بودجه‌ی عملیات حساب کنید.

</div>
-->

---
layout: default
class: sc
section: Approach 2
---

<div class="sc-kicker">Approach 2</div>

# Database Locks

<div class="sc-lead">Row-level lock versus advisory lock</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="220" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="240" y="55" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">ROW-LEVEL LOCK</text>
    <text x="240" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">SELECT ... FOR UPDATE</text>
    <text x="240" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">transaction locks the resource row</text>
    <text x="240" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">commit / rollback releases it</text>
    <text x="240" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">client death → session ends → lock frees</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="420" height="220" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="690" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">ADVISORY LOCK</text>
    <text x="690" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">pg_advisory_lock</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">GET_LOCK</text>
    <text x="690" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">session holds an app-defined key</text>
    <text x="690" y="200" text-anchor="middle" fill="#fda4af" style="font-size:12px">poor fit for long external work</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر کار و داده در یک کلاستر دیتابیس‌اند، قفل دیتابیس گزینه‌ی طبیعی است. با ⁨SELECT ... FOR UPDATE⁩ ردیف منبع در تراکنش قفل می‌شود و با ⁨commit⁩ یا ⁨rollback⁩ آزاد می‌گردد. اگر ⁨client⁩ بمیرد، معمولاً ⁨session⁩ قطع و قفل آزاد می‌شود.

قفل‌های ⁨advisory⁩ مثل ⁨pg_advisory_lock⁩ در ⁨PostgreSQL⁩ یا ⁨GET_LOCK⁩ در ⁨MySQL⁩ کلید سطح برنامه می‌گیرند بدون این‌که لزوماً به یک ردیف خاص گره بخورند. برای کار کوتاه داخل همان دیتابیس مناسب‌اند؛ برای کار طولانی بیرون از دیتابیس—مثل فراخوانی API خارجی—اتصال را نگه می‌دارند و مناسب نیستند.

</div>
-->

---
layout: default
class: sc
section: Approach 3
---

<div class="sc-kicker">Approach 3</div>

# Conditional Writes and Leases

<div class="sc-lead">Owner + version + expiry</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="25" width="260" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="170" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Acquire</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">insert if absent or expired</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="25" width="260" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Renew</text>
    <text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">owner + version still match</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="25" width="260" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Version++</text>
    <text x="750" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rejects stale renewals</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="155" width="760" height="80" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">DynamoDB Lock Client · Cosmos DB · Spanner · FoundationDB</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">conditional writes as the lock store</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی سوم: رکوردی با ⁨owner⁩، ⁨version⁩ و ⁨expiry⁩. فقط وقتی کلید غایب یا منقضی است ⁨acquire⁩ کنید. ⁨renew⁩ فقط وقتی موفق است که هنوز همان ⁨owner⁩ و همان ⁨version⁩ باشید. افزایش ⁨version⁩ تمدید کهنه را رد می‌کند و می‌تواند توکن ⁨fencing⁩ باشد.

⁨DynamoDB Lock Client⁩ نمونه‌ی شناخته‌شده‌ی این خانواده است. سیستم‌هایی مثل ⁨Cosmos DB⁩، ⁨Spanner⁩ و ⁨FoundationDB⁩ هم می‌توانند با نوشتن شرطی نقش مشابهی بازی کنند—بدون این‌که تضمین‌هایشان را فراتر از همان الگوی شرطی گسترش دهیم.

</div>
-->

---
layout: default
class: sc
section: Approach 4
---

<div class="sc-kicker">Approach 4</div>

# Redis Locks

<div class="sc-lead"><span class="sc-mono" style="color:#fde68a">SET key value NX PX 30000</span></div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="50" y="30" width="380" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">ACQUIRE</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">key absent → set with TTL</text>
    <text x="240" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">NX = only if not exists</text>
    <text x="240" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">PX 30000 = 30s expiry</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="490" y="30" width="380" height="190" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">RELEASE</text>
    <text x="680" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">check owner token first</text>
    <text x="680" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">delete only if value matches</text>
    <text x="680" y="175" text-anchor="middle" fill="#fda4af" style="font-size:12px">avoids releasing another client’s lock</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی رایج ⁨Redis⁩ یک فرمان اتمی است: ⁨SET key value NX PX 30000⁩. ⁨NX⁩ یعنی فقط اگر کلید نباشد؛ ⁨PX 30000⁩ یعنی انقضای سی‌ثانیه؛ ⁨value⁩ توکن مالکیت است. هنگام آزادسازی، اول مقدار را با توکن خودتان مقایسه کنید و فقط در صورت تطابق پاک کنید تا قفل ⁨client⁩ دیگر را حذف نکنید.

قفل تک‌نمونه‌ی ⁨Redis⁩ ممکن است برای هماهنگی بهترین‌تلاش مناسب باشد. محدودیت‌ها: مکث طولانی‌تر از ⁨TTL⁩، و ⁨failover⁩ که می‌تواند قفل تازه‌اعطا‌شده را از دست بدهد. این الگو به‌تنهایی ⁨fencing token⁩ افزایشی برای منبع خارجی تولید نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Redlock
---

<div class="sc-kicker">Redlock</div>

# Redlock and Its Limits

<div class="sc-lead">Majority grants + enough lease time? · A lease still needs fencing</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="120" :scale="0.5" label="Client" :labelSize="11" />
    <line x1="130" y1="100" x2="230" y2="55" stroke="#2a3f5c" stroke-width="1.8" />
    <line x1="130" y1="120" x2="230" y2="120" stroke="#2a3f5c" stroke-width="1.8" />
    <line x1="130" y1="140" x2="230" y2="185" stroke="#2a3f5c" stroke-width="1.8" />
    <ScGlyph kind="cache" :x="270" :y="50" :scale="0.4" label="R1" :labelSize="10" />
    <ScGlyph kind="cache" :x="270" :y="120" :scale="0.4" label="R2" :labelSize="10" />
    <ScGlyph kind="cache" :x="270" :y="190" :scale="0.4" label="R3" :labelSize="10" />
    <text x="270" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">N independent Redis nodes</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="420" y="40" width="460" height="180" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="650" y="85" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Paused client → stale write</text>
    <text x="650" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">majority + remaining TTL is not enough</text>
    <text x="650" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">pauses · clock jumps · scheduling delays</text>
    <text x="650" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">without fencing, conflict remains</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Redlock⁩ سعی می‌کند روی اکثریت N نود مستقل ⁨Redis⁩، در تایم‌اوت کوتاه، قفل بگیرد و بعد چک کند هنوز زمان کافی از ⁨lease⁩ مانده است. این از تک‌نقطه‌ی شکست بهتر است، اما بحث را تمام نمی‌کند.

خلاصه‌ی نقد ⁨Martin Kleppmann⁩: بدون ⁨fencing⁩ درست، مکث‌ها، پرش ساعت و تأخیر زمان‌بندی می‌توانند به ⁨client⁩ کهنه اجازه‌ی نوشتن متعارض بدهند. برداشت عملی: ⁨Redis⁩ برای کارایی یا حذف تکرار بی‌ضرر می‌تواند مفید باشد؛ برای صحتِ سخت، به ترتیب مالکیت و رد توکن کهنه در منبع نیاز دارید—نه این‌که بگوییم قفل‌های ⁨Redis⁩ همیشه بی‌فایده‌اند.

</div>
-->

---
layout: default
class: sc
section: Fencing
---

<div class="sc-kicker">Fencing</div>

# Fencing Tokens — The Key Protection

<div class="sc-lead">Every acquire gets a higher token. The resource rejects older tokens.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="25" width="200" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="130" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">C1 · token 12</text>
    <text x="130" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">pauses…</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="280" y="25" width="200" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="380" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">C2 · token 13</text>
    <text x="380" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">writes · accepted</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="530" y="20" width="360" height="200" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="710" y="60" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Protected storage</text>
    <text x="710" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:13px">remembers highest = 13</text>
    <text x="710" y="140" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">C1 later write with 12 → reject</text>
    <text x="710" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">zxid · modify revision · modify index</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه شرط ⁨fencing⁩: توکن بین دارنده‌ها افزایش یابد؛ همراه با ⁨grant⁩ صادر شود؛ و منبع محافظت‌شده آن را چک کند. مثال: ⁨Client 1⁩ ⁨token 12⁩ می‌گیرد و مکث می‌کند؛ ⁨Client 2⁩ ⁨token 13⁩ می‌گیرد و می‌نویسد؛ ذخیره ۱۳ را به یاد می‌سپارد و نوشتن بعدی با ۱۲ را رد می‌کند.

نمونه‌های منبع: ⁨zxid⁩ در ⁨ZooKeeper⁩، ⁨modify revision⁩ در ⁨etcd⁩، ⁨modify index⁩ در ⁨Consul⁩، و رکوردهای شرطی نسخه‌دار. ⁨Redlock⁩ روی نودهای مستقل ⁨Redis⁩ یک توکن افزایشی واحد تولید نمی‌کند—و این نقطه‌ی مرکزی نقد است.

</div>
-->

---
layout: default
class: sc
section: Resource
---

<div class="sc-kicker">Boundary</div>

# Fencing Has to Reach the Resource

<div class="sc-lead">The lock service alone cannot reject stale writes</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="140" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Lock service</text>
    <text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">grants token</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="240" y1="85" x2="330" y2="85" stroke="#5eead4" stroke-width="2.2" />
    <rect x="330" y="40" width="230" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="445" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Protected storage</text>
    <text x="445" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">validates token</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="620" y="40" width="260" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="750" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Third-party API</text>
    <text x="750" y="105" text-anchor="middle" fill="#fda4af" style="font-size:12px">no token check → limitation</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="120" y="170" width="680" height="55" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Fence at a controlled layer: WAL · application state machine</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سرویس قفل به‌تنهایی نمی‌تواند نوشتن کهنه را رد کند؛ منبع باید توکن را اعتبارسنجی کند. اگر یک API شخص‌ثالث نسخه‌ یا توکن را چک نکند، نمی‌توانید همان‌جا ⁨fence⁩ کنید.

ممکن است لازم باشد در لایه‌ای که کنترل می‌کنید—مثل ⁨write-ahead log⁩ یا ⁨state machine⁩ برنامه—مرز ایمنی را بگذارید. سرویس قفل می‌تواند درست کار کند و کل سیستم هنوز ناامن باشد، چون اثر نهایی جایی می‌رود که توکن را نمی‌فهمد.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Operations</div>

# Lock Granularity and Hold Time

<div class="sc-lead">Coarse vs fine · short vs long-held</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Coarse / long-held</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">One broad lock blocks unrelated tasks · long external calls risk lease expiry</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.18s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#a7f3d0">Fine / short critical section</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Per-item or per-shard locks · claim work under lock, process outside</div>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.28s">
    <rect x="60" y="15" width="800" height="65" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="55" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Claim → record claim → process outside the lock with retry-safe logic</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قفل درشت‌دانه ساده است ولی کارهای نامرتبط را هم متوقف می‌کند. قفل ریزدانه‌تر—به‌ازای آیتم یا ⁨shard⁩—هم‌زمانی بهتری می‌دهد ولی هماهنگی بیشتری می‌خواهد. بخش قفل‌شده را تا حد ممکن کوچک نگه دارید.

فراخوانی خارجی طولانی زیر قفل، خطر انقضای ⁨lease⁩ یا مسدود کردن بقیه‌ی ⁨worker⁩ها را دارد. برای کار طولانی‌تر: زیر قفل یک واحد کار را ادعا کنید، ادعا را ثبت کنید، سپس بیرون از قفل با منطق ⁨retry-safe⁩ پردازش کنید.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Pitfalls</div>

# Common Pitfalls

<div class="sc-lead">Missing fencing · stale leases · wrong abstraction</div>

<table class="sc-table mt-2" style="font-size:0.98rem">
  <thead>
    <tr><th style="width:48%">Pitfall</th><th>Consequence</th></tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td>Single Redis instance for safety-critical locks</td><td>Failover or pause can break mutual exclusion</td></tr>
    <tr class="sc-in" style="--d:.06s"><td>No resource-side token check</td><td>Stale mutation</td></tr>
    <tr class="sc-in" style="--d:.08s"><td>Client wall-clock expiry</td><td>Clock-skew risk</td></tr>
    <tr class="sc-in" style="--d:.1s"><td>Release without ownership check</td><td>Another client’s lock can be released</td></tr>
    <tr class="sc-in" style="--d:.12s"><td>Long external call under lock</td><td>Lease may expire</td></tr>
    <tr class="sc-in" style="--d:.14s"><td>Resume after long pause without rechecking</td><td>Stale ownership belief</td></tr>
    <tr class="sc-in" style="--d:.16s"><td>Lock instead of retry safety</td><td>Duplicate effects</td></tr>
    <tr class="sc-in" style="--d:.18s"><td>Lock where a queue is enough</td><td>Unnecessary coordination cost</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

بسیاری از حوادث از ⁨fencing⁩ فراموش‌شده، ⁨lease⁩ کهنه، یا انتظار نادرست می‌آیند: این‌که قفل منبعی را محافظت کند که دارنده‌ی قفل را اعتبارسنجی نمی‌کند.

قفل تک‌نمونه‌ی ⁨Redis⁩ برای صحتِ حیاتی؛ آزادسازی بدون چک مالکیت؛ انقضای مبتنی بر ساعت دیوار ⁨client⁩؛ و نگه‌داشتن قفل روی فراخوانی خارجی طولانی، الگوهای تکراری‌اند. گاهی مشکل واقعی نبود ⁨retry safety⁩ است، یا جایی که یک صف کافی بود و هماهنگی اضافه خریده‌اید.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Alternatives</div>

# When Not to Use a Distributed Lock

<div class="sc-lead">Prefer a simpler ownership or concurrency model when it fits</div>

<div class="sc-grid-3 mt-3" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Queue + retry-safe handler</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35; font-size:0.92rem">Work units delivered once-ish · duplicates must be harmless</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Consensus / single writer</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35; font-size:0.92rem">One primary or partition owner for a whole class of work</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Optimistic concurrency / CRDTs</div>
    <div class="sc-card-sub mt-3" style="line-height:1.35; font-size:0.92rem">Version checks or mergeable state without exclusive leases</div>
  </div>
</div>

<svg viewBox="0 0 920 85" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.3s">
    <rect x="50" y="10" width="820" height="65" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Locks suit short actions where duplicates are expensive and the resource cannot enforce the rule</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قفل وقتی مناسب است که عمل کوتاه است، کار تکراری گران است، و خودِ منبع نمی‌تواند قانون را اعمال کند. وقتی منبع نسخه‌ها را چک می‌کند، کار ⁨retry-safe⁩ است، یا کار را می‌توان بر اساس کلید تقسیم کرد، قفل اغلب انتخاب ضعیف‌تری است.

صف به‌همراه ⁨handler⁩ امن در برابر تکرار؛ یک نویسنده یا مالک پارتیشن مبتنی بر ⁨consensus⁩؛ و ⁨optimistic concurrency⁩ یا ⁨CRDT⁩ها، جایگزین‌هایی‌اند که هماهنگی انحصاری را کم یا حذف می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Production</div>

# Production Patterns

<div class="sc-lead">Proven building blocks teams already run</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">ZooKeeper Curator</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.9rem">Battle-tested recipes over ephemeral sequential locks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Kubernetes Lease</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.9rem">Cluster-native coordination for controllers and singletons</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Consul Sessions</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.9rem">Session-backed KV locks with TTL and health hooks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">DynamoDB Lock Client</div>
    <div class="sc-card-sub mt-2" style="line-height:1.3; font-size:0.9rem">Conditional item leases with heartbeat renewal</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.24s; padding:0.75rem 0.95rem">
  <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Redis SET NX PX</div>
  <div class="sc-card-sub mt-2" style="line-height:1.35; font-size:0.92rem">Short critical sections: cache regeneration · single-flight — poor fit for cross-region locks, long calls, or non-retry-safe writes without fencing</div>
</div>

<!--
<div dir="rtl" lang="fa">

در تولید، به‌جای اختراع دوباره، از بلوک‌های اثبات‌شده استفاده کنید: ⁨ZooKeeper Curator⁩ برای دستورالعمل‌های بالغ؛ ⁨Kubernetes Lease⁩ برای هماهنگی بومی کلاستر؛ ⁨Consul Sessions⁩ برای قفل مبتنی بر ⁨session⁩؛ و ⁨DynamoDB Lock Client⁩ برای ⁨lease⁩ شرطی با ⁨heartbeat⁩.

⁨Redis SET NX PX⁩ را به بخش‌های بحرانی کوتاه مثل بازتولید ⁨cache⁩ یا ⁨single-flight⁩ محدود کنید. برای قفل بین‌منطقه‌ای، فراخوانی طولانی، یا نوشتن‌هایی که بدون ⁨fencing⁩ در برابر تکرار امن نیستند، تناسب ضعیفی دارد.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing</div>

# A Lock Is a Small Distributed System

<div class="sc-lead">Proven store · short critical sections · fence · retry-safe work</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="50" width="180" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="130" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Lock grant</text>
    <text x="130" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lease + owner</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="220" y1="90" x2="300" y2="90" stroke="#2a3f5c" stroke-width="2" />
    <rect x="300" y="50" width="180" height="80" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="390" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Token</text>
    <text x="390" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">monotonic fence</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <line x1="480" y1="90" x2="560" y2="90" stroke="#2a3f5c" stroke-width="2" />
    <rect x="560" y="50" width="320" height="80" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="720" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Resource validation</text>
    <text x="720" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reject older tokens</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="80" y="160" width="760" height="50" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="192" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Use a proven lock store. Keep critical sections short. Fence stale holders. Make work retry-safe.</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی منبع: مکث‌ها، ⁨clock skew⁩ و پارتیشن شبکه می‌توانند ⁨mutual exclusion⁩ را بشکنند. سرویس‌های هماهنگی و قفل‌های مناسب دیتابیس یا نوشتن شرطی، پایه‌ی امن‌تری می‌سازند. ⁨Redis⁩ سریع است ولی خطر ⁨lease⁩ را حذف نمی‌کند. ⁨fencing⁩ باید در منبع محافظت‌شده چک شود.

قفل یک سیستم توزیع‌شده‌ی کوچک است، نه یک فراخوانی API. گاهی صف، ⁨handler⁩ امن در برابر تکرار، یا ⁨primary⁩ مبتنی بر ⁨consensus⁩ انتخاب بهتری از قفل‌اند. از این‌که قفل را دارید ممنون باشید—و از این‌که منبع توکن کهنه را رد می‌کند، بیشتر.

</div>
-->
