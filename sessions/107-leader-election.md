---
theme: default
title: Leader Election
info: |
  Leader Election — System Design Fundamentals, Session 107.
  A Persian-narrated educational video covering why leaders help, safety and
  liveness, failure detection and timeouts, consensus-based election, external
  coordination services, leases, fencing tokens, split-brain prevention,
  production failure detection, real-system examples, operational practices,
  and common pitfalls.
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
  ogTitle: Leader Election in Distributed Systems
  ogDescription: Choosing one coordinator—and preventing stale leaders from acting
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 107</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Leader Election<br><span style="color:#f4c14a">in Distributed Systems</span></h1>
<div class="mt-4 text-xl muted leading-snug">Choosing one coordinator—and<br>preventing stale leaders from acting</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="155" y="28" width="150" height="70" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="230" y="58" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Leader</text>
    <text x="230" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">coordinator</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="180" y1="98" x2="80" y2="150" stroke="#2a3f5c" stroke-width="2" />
    <line x1="230" y1="98" x2="230" y2="150" stroke="#2a3f5c" stroke-width="2" />
    <line x1="280" y1="98" x2="380" y2="150" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="80" :y="195" :scale="0.55" label="Follower" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="230" :y="195" :scale="0.55" label="Follower" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="380" :y="195" :scale="0.55" label="Follower" :labelSize="11" state="dim" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="70" y="255" width="320" height="42" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="282" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">One active coordinator · many followers</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و هفتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Leader Election⁩ است: انتخاب یک هماهنگ‌کننده در سیستم‌های توزیع‌شده—و جلوگیری از اینکه رهبر قدیمیِ کهنه هنوز عمل کند.

انتخاب رهبر وقتی همه سالم‌اند آسان به نظر می‌رسد. سخت‌ترین بخش، ⁨handoff⁩ امن هنگام شکست است: وقتی قلب‌تپش قطع می‌شود، شبکه پارتیشن می‌شود، یا یک نود مکث طولانی می‌کند. در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم چرا رهبر کمک می‌کند، ⁨Safety⁩ و ⁨Liveness⁩ چیست، تشخیص شکست چگونه مبهم است، سه رویکرد انتخاب، ⁨fencing⁩، ⁨split-brain⁩، و عمل در تولید. بیایید شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Why Have a Leader?

<div class="sc-lead">Peer coordination vs. leader coordination</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="16" width="420" height="245" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="230" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">PEER COORDINATION</text>
    <ScGlyph kind="app" :x="100" :y="120" :scale="0.48" label="A" :labelSize="11" />
    <ScGlyph kind="app" :x="230" :y="120" :scale="0.48" label="B" :labelSize="11" />
    <ScGlyph kind="app" :x="360" :y="120" :scale="0.48" label="C" :labelSize="11" />
    <line x1="130" y1="120" x2="200" y2="120" stroke="#fb7185" stroke-width="1.8" />
    <line x1="260" y1="120" x2="330" y2="120" stroke="#fb7185" stroke-width="1.8" />
    <line x1="115" y1="145" x2="205" y2="175" stroke="#fb7185" stroke-width="1.6" opacity="0.7" />
    <line x1="345" y1="145" x2="255" y2="175" stroke="#fb7185" stroke-width="1.6" opacity="0.7" />
    <ScGlyph kind="app" :x="230" :y="200" :scale="0.42" label="D" :labelSize="10" state="dim" />
    <text x="230" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">many-to-many decisions</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="420" height="245" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="690" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">LEADER COORDINATION</text>
    <rect x="620" y="70" width="140" height="48" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="690" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader</text>
    <line x1="560" y1="175" x2="650" y2="125" stroke="#2a3f5c" stroke-width="2" />
    <line x1="690" y1="118" x2="690" y2="160" stroke="#2a3f5c" stroke-width="2" />
    <line x1="820" y1="175" x2="730" y2="125" stroke="#2a3f5c" stroke-width="2" />
    <ScGlyph kind="app" :x="540" :y="200" :scale="0.45" label="F1" :labelSize="10" state="dim" />
    <ScGlyph kind="app" :x="690" :y="200" :scale="0.45" label="F2" :labelSize="10" state="dim" />
    <ScGlyph kind="app" :x="840" :y="200" :scale="0.45" label="F3" :labelSize="10" state="dim" />
    <text x="690" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">followers send work to one coordinator</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا اصلاً رهبر داشته باشیم؟ وقتی چند نود باید روی ترتیب کارها یا مالکیت یک منبع توافق کنند، هماهنگی همتا-به-همتا سریع پیچیده می‌شود. یک رهبر، نقطه‌ی ترتیب و تصمیم را ساده می‌کند: دنبال‌کننده‌ها کار هماهنگی را به یک نود می‌فرستند.

نمونه‌های منبع: ⁨primary⁩ دیتابیس، ⁨partition leader⁩ در ⁨Kafka⁩، ⁨controller⁩ در ⁨Kubernetes⁩، زمان‌بند ⁨job⁩، سرویس قفل توزیع‌شده، و گروه ⁨consensus⁩. همه‌ی سیستم‌ها به رهبر نیاز ندارند: سرویس‌های ⁨stateless⁩، ⁨cache⁩، ⁨CDN⁩، و بعضی دیتابیس‌های ⁨eventually consistent⁩ ممکن است بدون یک هماهنگ‌کننده‌ی واحد کار کنند.

</div>
-->

---
layout: default
class: sc
section: Tradeoff
---

<div class="sc-kicker">Tradeoff</div>

# Simpler Ordering, Careful Failover

<div class="sc-lead">Leadership helps order work — and concentrates responsibility</div>

<div class="sc-grid-2 mt-3" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">Less coordination complexity</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">One place to sequence writes, assign work, and hold exclusive roles</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fecaca">Bottleneck + failover duty</div>
    <div class="sc-card-sub mt-3" style="line-height:1.4">Traffic and decisions concentrate · you must detect failure and hand off safely</div>
  </div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="20" width="760" height="80" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="55" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Ordering gets simpler</text>
    <text x="460" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Correctness shifts to: who is leader, and when does the old one stop?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معامله روشن است: رهبری پیچیدگی هماهنگی را کم می‌کند، چون ترتیب کارها از یک نقطه می‌آید. اما همان تمرکز، گلوگاه می‌سازد و مسئولیت ⁨failover⁩ را سنگین می‌کند. اگر رهبر کند یا از دسترس خارج شود، سیستم باید تشخیص دهد و جانشین امن انتخاب کند—بدون اینکه دو «رهبر مؤثر» هم‌زمان تصمیم‌های نتیجه‌دار بگیرند.

پس سادگیِ روز عادی با دقتِ روز شکست جفت می‌شود. در اسلایدهای بعد، دو هدف بنیادین را جدا می‌کنیم: ⁨Safety⁩ و ⁨Liveness⁩.

</div>
-->

---
layout: default
class: sc
section: Goals
---

<div class="sc-kicker">Correctness</div>

# The Two Goals: Safety and Liveness

<div class="sc-lead"><b>Safety:</b> never two valid leaders · <b>Liveness:</b> eventually make progress</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="16" width="400" height="240" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="230" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">SAFE · PAUSED</text>
    <ScGlyph kind="app" :x="140" :y="130" :scale="0.55" label="No leader" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="320" :y="130" :scale="0.55" label="Waiting" :labelSize="11" state="dim" />
    <text x="230" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">writes may stop temporarily</text>
    <text x="230" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">state stays consistent</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="490" y="16" width="400" height="240" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="690" y="50" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">UNSAFE · TWO LEADERS</text>
    <ScGlyph kind="app" :x="600" :y="130" :scale="0.55" label="L1 writes" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="780" :y="130" :scale="0.55" label="L2 writes" :labelSize="11" state="hot" />
    <text x="690" y="210" text-anchor="middle" fill="#fda4af" style="font-size:13px">conflicting decisions</text>
    <text x="690" y="235" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">data can corrupt</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو هدف: ⁨Safety⁩ یعنی هرگز دو رهبرِ معتبر هم‌زمان نداشته باشیم؛ ⁨Liveness⁩ یعنی در نهایت پیشرفت کنیم و رهبر جدیدی انتخاب شود. ⁨Safety⁩ از دسترسیِ بی‌وقفه مهم‌تر است: نبودن رهبر ممکن است موقتاً نوشتن را متوقف کند، اما دو رهبرِ مؤثر می‌توانند داده را خراب کنند.

منظور از «رهبر مؤثر» نودی است که بتواند تصمیم نتیجه‌دار بگیرد—نه فقط برچسب «من رهبرم» روی صفحه. اگر دو نود هر دو بتوانند وضعیت محافظت‌شده را تغییر دهند، خطر واقعی است.

</div>
-->

---
layout: default
class: sc
section: Terms
---

<div class="sc-kicker">Vocabulary</div>

# Terms, Agreement, and Fencing

<div class="sc-lead">Only a valid leader may affect protected state</div>

<div class="sc-grid-3 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Election safety</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.3">At most one valid leader per epoch</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Agreement</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.3">Nodes that decide agree on who leads</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Termination</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.3">A leader is eventually chosen</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fda4af">Recovery time</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.3">How long until progress resumes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.65rem 0.75rem; grid-column: span 2">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Fencing</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.3">Old leaders are blocked from acting on protected resources</div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.3s">
    <line x1="40" y1="55" x2="880" y2="55" stroke="#2a3f5c" stroke-width="2" />
    <rect x="60" y="30" width="200" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="160" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Epoch 7 · Leader A</text>
    <rect x="320" y="30" width="200" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="420" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Epoch 8 · Leader B</text>
    <rect x="600" y="25" width="260" height="60" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="730" y="50" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">A's late write</text>
    <text x="730" y="70" text-anchor="middle" fill="#fda4af" style="font-size:11px">rejected by fencing</text>
  </g>
  <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Not everyone learns instantly — protected state must still reject the old leader</text>
</svg>

<!--
<div dir="rtl" lang="fa">

چند اصطلاح کلیدی: ⁨Election safety⁩ یعنی در هر ⁨epoch⁩ حداکثر یک رهبر معتبر؛ ⁨Agreement⁩ یعنی کسانی که تصمیم می‌گیرند روی رهبر توافق دارند؛ ⁨Termination⁩ یعنی بالاخره رهبری انتخاب می‌شود؛ ⁨Recovery time⁩ مدت رسیدن دوباره به پیشرفت است؛ و ⁨Fencing⁩ یعنی رهبر قدیمی از عمل روی منابع محافظت‌شده بازداشته شود.

ممکن است نودی فوری نفهمد رهبر جدید کیست. شرط اساسی این است که فقط رهبر معتبر بتواند وضعیت محافظت‌شده را تغییر دهد—نه اینکه همه‌ی نودها هم‌زمان و هم‌نظر باشند.

</div>
-->

---
layout: default
class: sc
section: Detection
---

<div class="sc-kicker">Failure Detection</div>

# Failure Detection Is Uncertain

<div class="sc-lead">Crash? Slow? Partitioned? Paused?</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="120" :y="120" :scale="0.65" label="Observer" :labelSize="12" />
    <ScGlyph kind="app" :x="420" :y="120" :scale="0.65" label="Target" :labelSize="12" state="dim" />
    <line x1="175" y1="100" x2="360" y2="100" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="6 5" />
    <text x="270" y="88" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">missing heartbeat</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="560" y="30" width="330" height="210" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="725" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">POSSIBLE CAUSES</text>
    <text x="600" y="95" fill="#eaf0f8" style="font-size:13px">· Crash</text>
    <text x="600" y="125" fill="#eaf0f8" style="font-size:13px">· Overload / slow</text>
    <text x="600" y="155" fill="#eaf0f8" style="font-size:13px">· Packet loss</text>
    <text x="600" y="185" fill="#eaf0f8" style="font-size:13px">· Network partition</text>
    <text x="600" y="215" fill="#eaf0f8" style="font-size:13px">· Long pause (GC / VM)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تشخیص شکست قطعی نیست. یک ⁨heartbeat⁩ گم‌شده ثابت نمی‌کند فرایند مرده است. همان سکوت می‌تواند از کرش واقعی، سربار و کندی، از دست رفتن بسته، پارتیشن شبکه، مکث طولانی ⁨GC⁩ یا ⁨VM⁩، یا حتی ناظرِ کند بیاید.

این ابهام همان دلیلی است که انتخاب رهبر را سخت می‌کند: اگر خیلی زود نتیجه‌گیری کنیم، ممکن است رهبر زنده را «مرده» اعلام کنیم و به دو رهبر برسیم. اگر خیلی دیر کنیم، ⁨Recovery time⁩ بالا می‌رود.

</div>
-->

---
layout: default
class: sc
section: Timeouts
---

<div class="sc-kicker">Timeouts</div>

# Timeouts Are a Tradeoff

<div class="sc-lead">A timeout means “we waited long enough to try elsewhere” — not proof of death</div>

<table class="sc-table mt-2" style="font-size:0.95rem">
  <thead>
    <tr>
      <th style="width:22%">Timeout</th>
      <th class="up" style="width:39%">Benefit</th>
      <th class="out">Risk</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Short</td>
      <td class="up">Faster failure detection</td>
      <td class="out">False elections · flapping</td>
    </tr>
    <tr>
      <td>Long</td>
      <td class="up">Fewer false positives</td>
      <td class="out">Slow failover</td>
    </tr>
    <tr>
      <td>Randomized</td>
      <td class="up">Fewer simultaneous candidates</td>
      <td class="out">Still a guess about silence</td>
    </tr>
    <tr>
      <td>Adaptive</td>
      <td class="up">Tracks observed latency</td>
      <td class="out">Still not a death proof</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 90" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <defs>
      <linearGradient id="to" x1="0" x2="1">
        <stop offset="0%" stop-color="#34d399" />
        <stop offset="50%" stop-color="#f4c14a" />
        <stop offset="100%" stop-color="#fb7185" />
      </linearGradient>
    </defs>
    <rect x="80" y="30" width="760" height="14" rx="7" fill="url(#to)" />
    <text x="80" y="70" fill="#a7f3d0" style="font-size:12px" font-weight="700">faster detection</text>
    <text x="840" y="70" text-anchor="end" fill="#fecaca" style="font-size:12px" font-weight="700">more false elections</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تایم‌اوت کوتاه تشخیص را سریع می‌کند، ولی ⁨election⁩ کاذب و ⁨flapping⁩ می‌آورد. تایم‌اوت بلند مثبت کاذب را کم می‌کند، ولی ⁨failover⁩ را کند می‌کند. تایم‌اوت تصادفی احتمال شروع هم‌زمان چند نامزد را کم می‌کند. تایم‌اوت تطبیقی با تأخیر مشاهده‌شده حرکت می‌کند.

هیچ‌کدام اثبات مرگ نیست. تایم‌اوت فقط یعنی «به اندازه‌ی کافی صبر کردیم که جای دیگر را امتحان کنیم.» این جمله را در تولید فراموش نکنید.

</div>
-->

---
layout: default
class: sc
section: Consensus
---

<div class="sc-kicker">Approach 1 · Consensus</div>

# Consensus-Based Election

<div class="sc-lead">Timeout → Candidate → Request votes → Majority → Leader</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="160" height="70" rx="14" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" stroke-width="2" />
    <text x="120" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Candidate</text>
    <text x="120" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">self-vote · term 8</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="220" :y1="60" :x2="340" :y2="50" color="#a78bfa" :width="2.2" />
    <ScArrow :x1="220" :y1="90" :x2="340" :y2="160" color="#a78bfa" :width="2.2" />
    <text x="280" y="40" fill="#c7d2fe" style="font-size:11px" font-family="var(--slidev-font-mono)">RequestVote(term=8)</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="360" y="20" width="150" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="435" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Voter · grant</text>
    <rect x="360" y="140" width="150" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="435" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Voter · grant</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="530" :y1="100" :x2="620" :y2="100" color="#34d399" :width="2.4" />
    <rect x="640" y="60" width="220" height="90" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="750" y="100" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Leader</text>
    <text x="750" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">majority of votes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد اول: انتخاب مبتنی بر ⁨consensus⁩، مانند دنباله‌ی ⁨Raft⁩ در منبع. یک ⁨follower⁩ تایم‌اوت می‌کند، ⁨term⁩ را افزایش می‌دهد، به خودش رأی می‌دهد، برای دیگران ⁨RequestVote⁩ می‌فرستد، و پس از کسب اکثریت، رهبر می‌شود.

در شکل، نامزد ⁨RequestVote(term=8)⁩ را به دو رأی‌دهنده می‌فرستد و دو ⁨grant⁩ می‌گیرد—اکثریت در یک کلاستر سه‌نودی. بعداً می‌بینیم چرا این اکثریت ⁨Safety⁩ می‌آورد.

</div>
-->

---
layout: default
class: sc
section: Quorum
---

<div class="sc-kicker">Approach 1 · Safety</div>

# Why Majority Elections Are Safe

<div class="sc-lead">Quorum · One vote per term · Log freshness</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ellipse cx="280" cy="120" rx="150" ry="95" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <ellipse cx="420" cy="120" rx="150" ry="95" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <circle cx="350" cy="120" r="28" fill="rgba(167,139,250,0.35)" stroke="#a78bfa" stroke-width="2" />
    <text x="350" y="125" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">shared</text>
    <text x="220" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Majority A</text>
    <text x="480" y="125" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Majority B</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="620" y="40" width="270" height="170" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="755" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Any two majorities overlap</text>
    <text x="755" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">One vote per term</text>
    <text x="755" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Log-freshness rules</text>
    <text x="755" y="175" text-anchor="middle" fill="#fda4af" style="font-size:11px">No progress without majority</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا انتخابات اکثریتی امن است؟ هر دو اکثریت دست‌کم در یک رأی‌دهنده هم‌پوشانی دارند. هر رأی‌دهنده در یک ⁨term⁩ فقط یک رأی می‌دهد. قوانین تازگی لاگ جلوی نامزد کهنه را می‌گیرند. با هم، دو رهبر معتبر در یک ⁨term⁩ نمی‌توانند اکثریت جداگانه بگیرند.

هزینه هم هست: پیچیدگی پروتکل، ناتوانی در پیشرفت بدون اکثریت، و حساسیت به تنظیم تایم‌اوت. وقتی اکثریت در دسترس نیست، ⁨Safety⁩ را حفظ می‌کنیم و ⁨Liveness⁩ را موقتاً قربانی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: External
---

<div class="sc-kicker">Approach 2 · Coordination Service</div>

# External Coordination Service

<div class="sc-lead">Acquire · Renew · Observe · Resign</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="300" y="20" width="320" height="90" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Coordination Service</text>
    <text x="460" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ZooKeeper · etcd · Consul · K8s API</text>
    <text x="460" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-family="var(--slidev-font-mono)">leadership state</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <line x1="160" y1="180" x2="360" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="460" y1="180" x2="460" y2="120" stroke="#2a3f5c" stroke-width="2" />
    <line x1="760" y1="180" x2="560" y2="120" stroke="#2a3f5c" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="160" :y="220" :scale="0.55" label="Instance A" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="460" :y="220" :scale="0.55" label="Instance B" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="760" :y="220" :scale="0.55" label="Instance C" :labelSize="11" state="dim" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد دوم: به‌جای پیاده‌سازی انتخابات در خود برنامه، از یک سرویس هماهنگی خارجی استفاده می‌کنید—⁨ZooKeeper⁩، ⁨etcd⁩، ⁨Consul⁩، یا ⁨API⁩ی ⁨Kubernetes⁩. عملیات رایج: ⁨Acquire⁩، ⁨Renew⁩، ⁨Observe⁩، ⁨Resign⁩.

این الگو برای ⁨controller⁩ها، زمان‌بندها، کارگران دسته‌ای، و رهبرهای سطح برنامه رایج است. کد برنامه ساده‌تر می‌شود، اما وابستگی عملیاتی و پرش‌های شبکه اضافه می‌شود. سرویس هماهنگی خودش باید درست کار کند.

</div>
-->

---
layout: default
class: sc
section: ZooKeeper
---

<div class="sc-kicker">Approach 2 · ZooKeeper</div>

# ZooKeeper: Ordered Candidates

<div class="sc-lead">Temporary sequential nodes · Watch your predecessor</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="180" height="80" rx="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="130" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Leader</text>
    <text x="130" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-family="var(--slidev-font-mono)">cand-0001</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="80" :x2="300" :y2="80" color="#6d829b" :width="2" />
    <rect x="320" y="40" width="180" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="410" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Next</text>
    <text x="410" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-family="var(--slidev-font-mono)">cand-0002</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="520" :y1="80" :x2="580" :y2="80" color="#6d829b" :width="2" />
    <rect x="600" y="40" width="180" height="80" rx="14" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
    <text x="690" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:14px" font-weight="800">Waiting</text>
    <text x="690" y="98" text-anchor="middle" fill="#6d829b" style="font-size:12px" font-family="var(--slidev-font-mono)">cand-0003</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="120" y="170" width="680" height="70" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Only the next candidate is alerted when the leader disappears</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">predecessor watch reduces the herd effect</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨ZooKeeper⁩، نامزدها ⁨ephemeral sequential znode⁩ می‌سازند. کوچک‌ترین شماره‌ی دنباله رهبر می‌شود. با پایان ⁨session⁩، گره‌ی موقت حذف می‌شود. هر نامزد معمولاً فقط پیشینیِ خودش را ⁨watch⁩ می‌کند؛ وقتی رهبر می‌رود، فقط نامزد بعدی بیدار می‌شود.

این کار ⁨herd effect⁩ را کم می‌کند—همه هم‌زمان هجوم نمی‌آورند. خودِ ⁨ZooKeeper⁩ برای کلاسترش از پروتکل داخلی مبتنی بر ⁨quorum⁩ استفاده می‌کند؛ این دستورالعمل یک ⁨recipe⁩ سطح برنامه روی همان ⁨primitives⁩ است.

</div>
-->

---
layout: default
class: sc
section: etcd / K8s
---

<div class="sc-kicker">Approach 2 · etcd & Kubernetes</div>

# etcd and Kubernetes Leases

<div class="sc-lead">Lease + renewal + takeover after expiry</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="300" y="20" width="320" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Lease store</text>
    <text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-family="var(--slidev-font-mono)">coordination.k8s.io · etcd</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="200" y1="180" x2="380" y2="100" stroke="#34d399" stroke-width="2.2" />
    <text x="250" y="130" fill="#a7f3d0" style="font-size:11px" font-weight="700">renew</text>
    <line x1="460" y1="180" x2="460" y2="100" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
    <line x1="720" y1="180" x2="540" y2="100" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" />
    <text x="620" y="130" fill="#93a6bd" style="font-size:11px">watch</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="200" :y="220" :scale="0.55" label="Active" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="460" :y="220" :scale="0.55" label="Standby" :labelSize="11" state="dim" />
    <ScGlyph kind="app" :x="720" :y="220" :scale="0.55" label="Standby" :labelSize="11" state="dim" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رهبری و قفل در ⁨etcd⁩ روی ⁨lease⁩ و ⁨Raft⁩ بنا شده‌اند. ⁨controller⁩های ⁨Kubernetes⁩ معمولاً از اشیاء ⁨Lease⁩ در ⁨coordination.k8s.io⁩ استفاده می‌کنند: نمونه‌ی فعال تمدید می‌کند؛ نمونه‌های آماده ⁨watch⁩ می‌کنند؛ پس از انقضا می‌توانند تصاحب کنند.

این الگو برای رهبر سطح برنامه در کلاستر ⁨Kubernetes⁩ بسیار رایج است. باز هم یادتان باشد: انقضای ⁨lease⁩ به‌تنهایی همه‌ی اثرات جانبیِ رهبرِ کهنه را قطع نمی‌کند—⁨fencing⁩ را جداگانه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Leases
---

<div class="sc-kicker">Approach 3 · Leases</div>

# Lease-Based Election

<div class="sc-lead">Acquire → Renew → Stop → Expire → New leader</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="2" />
    <rect x="50" y="50" width="140" height="60" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="120" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Acquire</text>
    <rect x="220" y="50" width="140" height="60" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="290" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Renew…</text>
    <rect x="390" y="50" width="140" height="60" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="85" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Stops</text>
    <rect x="560" y="50" width="140" height="60" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="630" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Expires</text>
    <rect x="730" y="50" width="150" height="60" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="805" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">New leader</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="120" y="150" width="680" height="90" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Lease store issues increasing version / fencing token</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Strongly consistent store · account for pauses & clock skew · old leader may not stop instantly</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد سوم: انتخاب مبتنی بر ⁨lease⁩. رهبر ⁨lease⁩ را می‌گیرد، مرتب تمدید می‌کند؛ وقتی تمدید قطع شود، ⁨lease⁩ منقضی می‌شود و رهبر جدید می‌آید. جذابیتش سادگی مفهومی است؛ خطرش ظریف است.

ذخیره‌ی ⁨lease⁩ باید سازگاری قوی داشته باشد، نسخه‌ی یکنواخت‌افزا یا ⁨fencing token⁩ بدهد، مکث‌ها و ⁨clock skew⁩ را در نظر بگیرد، و فرض نکند رهبر قدیمی فوراً متوقف می‌شود. بدون این‌ها، دو رهبرِ هم‌پوشان ممکن است.

</div>
-->

---
layout: default
class: sc
section: Fencing
---

<div class="sc-kicker">Fencing</div>

# Fencing Tokens

<div class="sc-lead">Resource remembers the highest token; older tokens are rejected</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="300" y="20" width="320" height="70" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="460" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Protected resource</text>
    <text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:12px">highest seen: token 13</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScGlyph kind="app" :x="160" :y="200" :scale="0.55" label="Old leader" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="760" :y="200" :scale="0.55" label="New leader" :labelSize="11" state="ok" />
    <ScArrow :x1="200" :y1="160" :x2="360" :y2="100" color="#fb7185" :width="2.2" />
    <ScArrow :x1="720" :y1="160" :x2="560" :y2="100" color="#34d399" :width="2.2" />
    <text x="240" y="140" fill="#fecaca" style="font-size:12px" font-weight="700">token 12 · REJECT</text>
    <text x="680" y="140" fill="#a7f3d0" style="font-size:12px" font-weight="700">token 13 · OK</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Fencing token⁩ عددی یکنواخت‌افزاست که ممکن است ⁨term⁩، ⁨epoch⁩، ⁨version⁩، یا ⁨revision⁩ نام بگیرد. منبع محافظت‌شده بالاترین مقدار را به یاد می‌سپارد و قدیمی‌ترها را رد می‌کند. در شکل، رهبر قدیمی ⁨token 12⁩ می‌فرستد و رد می‌شود؛ رهبر جدید با ⁨token 13⁩ موفق می‌شود.

نمونه‌های منبع: سرویس ذخیره، ردیف دیتابیس، سرویس قفل، و کارگر ⁨job⁩. نکته‌ی حیاتی: صحتِ انتخابات به‌تنهایی جلوی فرایند کهنه‌ی در حال اجرا را نمی‌گیرد—منبع باید توکن را چک کند.

</div>
-->

---
layout: default
class: sc
section: Split-Brain
---

<div class="sc-kicker">Split-Brain</div>

# Split-Brain: How It Happens

<div class="sc-lead">Two apparent leaders separated by a network partition</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="360" height="210" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="210" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">MAJORITY SIDE</text>
    <ScGlyph kind="app" :x="120" :y="140" :scale="0.5" label="Leader" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="300" :y="140" :scale="0.45" label="F" :labelSize="10" state="dim" />
    <text x="210" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">can commit · token advances</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="420" y1="50" x2="420" y2="220" stroke="#f4c14a" stroke-width="3" stroke-dasharray="8 6" />
    <text x="420" y="40" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">partition</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="470" y="30" width="420" height="210" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">MINORITY SIDE</text>
    <ScGlyph kind="app" :x="600" :y="140" :scale="0.5" label="Stale L" :labelSize="11" state="hot" />
    <ScGlyph kind="app" :x="780" :y="140" :scale="0.45" label="F" :labelSize="10" state="dim" />
    <text x="680" y="200" text-anchor="middle" fill="#fda4af" style="font-size:12px">cannot commit · stale token rejected</text>
    <text x="680" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or must stop acting</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Split-brain⁩ وقتی رخ می‌دهد که دو طرفِ پارتیشن هر دو فکر کنند رهبرند. علل منبع: انتخابات بدون ⁨quorum⁩ واقعی، کد ناامن ⁨lease⁩، نبود ⁨fencing⁩ سمت منبع، ارتقای دستی در حالی که رهبر قدیمی هنوز می‌نویسد، و خودِ پارتیشن‌ها.

در طراحی درست، سمت اقلیت نباید بتواند ⁨commit⁩ کند، یا منبعِ محافظت‌شده توکن کهنه را رد می‌کند. برچسب «رهبر» روی یک نود کافی نیست—اثرگذاری روی وضعیت محافظت‌شده مهم است.

</div>
-->

---
layout: default
class: sc
section: Prevention
---

<div class="sc-kicker">Defense in Depth</div>

# Layered Split-Brain Prevention

<div class="sc-lead">Quorum → Epochs → Fencing → Idempotency → Safe operations</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="20" width="800" height="42" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="460" y="47" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">1 Quorum — only one side can elect</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="100" y="72" width="720" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">2 Epochs — identify leadership generations</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="140" y="124" width="640" height="42" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="151" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">3 Fencing — resources reject stale authority</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="180" y="176" width="560" height="42" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="460" y="203" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">4 Idempotency — retries do less damage</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="220" y="228" width="480" height="28" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="247" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">5 Safe ops — manual failover respects the protocol</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پیشگیری لایه‌ای است. ⁨Quorum⁩ اجازه می‌دهد فقط یک طرف انتخاب کند. ⁨Epoch⁩ نسل رهبری را مشخص می‌کند. ⁨Fencing⁩ در منبع، اختیار کهنه را رد می‌کند. عملیات ⁨idempotent⁩ آسیب ⁨retry⁩ را کم می‌کند. کنترل‌های عملیاتی جلوی این را می‌گیرند که ⁨failover⁩ دستی پروتکل را دور بزند.

هیچ لایه به‌تنهایی برای همه‌ی سیستم‌ها کافی نیست؛ لایه‌ها مکمل‌اند. وقتی یکی ضعیف است، لایه‌ی بعدی باید فاصله را ببندد.

</div>
-->

---
layout: default
class: sc
section: Production FD
---

<div class="sc-kicker">Production</div>

# Failure Detection in Production

<div class="sc-lead">Heartbeat received → reset timer · Timeout expires → start election</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="40" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="100" cy="80" r="8" fill="#34d399" />
    <circle cx="220" cy="80" r="8" fill="#34d399" />
    <circle cx="340" cy="80" r="8" fill="#34d399" />
    <circle cx="460" cy="80" r="8" fill="#34d399" />
    <text x="280" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">heartbeats · timer resets</text>
    <rect x="560" y="55" width="280" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-dasharray="6 4" />
    <text x="700" y="85" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">randomized timeout window</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="140" width="760" height="90" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Tune for: latency · load · GC pauses · disk stalls · cross-zone jitter · failover target</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Randomized timeouts · phi accrual detectors — neither proves a node is dead</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در تولید، دریافت ⁨heartbeat⁩ تایمر را ریست می‌کند؛ انقضای تایم‌اوت انتخابات را شروع می‌کند. تنظیم باید تأخیر عادی و دُم توزیع، بار، مکث ⁨GC⁩، توقف دیسک، نوسان بین ⁨zone⁩ یا منطقه، و هدف ⁨failover⁩ را در نظر بگیرد.

تایم‌اوت تصادفی و آشکارسازهای ⁨phi accrual⁩ ابزارهای رایج‌اند—اما هیچ‌کدام ثابت نمی‌کنند نود مرده است. فقط به شما سیگنال «دیگر به اندازه‌ی کافی اعتماد نداریم» می‌دهند.

</div>
-->

---
layout: default
class: sc
section: Systems
---

<div class="sc-kicker">Where It Appears</div>

# Where Leader Election Appears

<div class="sc-lead">The leader’s job shapes the election details</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Kubernetes</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35; font-size:0.92rem">One active reconciler · Lease + API server / etcd</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">ZooKeeper</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35; font-size:0.92rem">App recipe on primitives · internal quorum protocol</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#c7d2fe">Databases</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35; font-size:0.92rem">Raft · MongoDB voters · Patroni · Group Replication · per-shard leaders</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Kafka</div>
    <div class="sc-card-sub mt-2" style="line-height:1.35; font-size:0.92rem">Partition leaders · controller · KRaft in 4.x · older ZK possible</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨controller⁩های ⁨Kubernetes⁩ معمولاً یک ⁨reconciler⁩ فعال دارند که با ⁨Lease⁩ و ⁨API server⁩ روی ⁨etcd⁩ پشتیبانی می‌شود. در ⁨ZooKeeper⁩، دستورالعمل سطح برنامه روی ⁨primitives⁩ ساخته می‌شود؛ خودِ سرویس پروتکل داخلی مبتنی بر ⁨quorum⁩ دارد.

دیتابیس‌ها اغلب انتخابات اکثریتی مبتنی بر ⁨Raft⁩ با تازگی لاگ دارند؛ ⁨MongoDB⁩ اعضای رأی‌دهنده؛ ⁨PostgreSQL⁩ با ⁨Patroni⁩ و هماهنگ‌کننده‌ی خارجی؛ ⁨MySQL Group Replication⁩؛ و رهبری در سطح ⁨shard⁩ یا بازه. در ⁨Kafka⁩، ⁨partition leader⁩ خواندن و نوشتن را انجام می‌دهد؛ ⁨controller⁩ فراداده و رهبری پارتیشن را مدیریت می‌کند؛ ⁨Kafka 4.x⁩ از ⁨KRaft⁩ برای ⁨quorum⁩ فراداده استفاده می‌کند، در حالی که استقرارهای قدیمیِ مهاجرت‌نشده ممکن است هنوز ⁨ZooKeeper⁩ داشته باشند.

شغل رهبر، جزئیات انتخابات را تعیین می‌کند. دیتابیس‌ها باید موقعیت لاگ را محافظت کنند و ⁨primary⁩ کهنه را مسدود کنند.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Operational Practices and Failure Tests

<div class="sc-lead">Use proven implementations · Monitor · Test · Document</div>

<table class="sc-table mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th style="width:28%">Failure to test</th>
      <th>What to verify</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Crash / restart</td>
      <td>New leader elected · old process cannot write</td>
    </tr>
    <tr>
      <td>Slow disk</td>
      <td>Timeouts do not thrash · fencing still holds</td>
    </tr>
    <tr>
      <td>Long pause</td>
      <td>Lease expiry · stale actor rejected</td>
    </tr>
    <tr>
      <td>Network partition</td>
      <td>Minority cannot commit · majority progresses</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

از پیاده‌سازی‌های اثبات‌شده استفاده کنید. وقتی ⁨quorum⁩ اکثریتی لازم است، تعداد فرد رأی‌دهنده مفید است. فرکانس و مدت انتخابات را پایش کنید. اثرات جانبی خارجی را ⁨fence⁩ کنید. ⁨handoff⁩ نرم را تمرین کنید و ریسک ⁨failover⁩ دستی را مستند کنید.

⁨handoff⁩ نرم از منبع: کار جدید را متوقف کنید، بگذارید یک ⁨follower⁩ ترجیحی ⁨catch up⁩ کند، انتقال یا انتخابات را آغاز کنید، سپس کنار بروید. ماتریس تست باید کرش، ری‌استارت، دیسک کند، مکث طولانی، و پارتیشن شبکه را پوشش دهد.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Pitfalls</div>

# Common Pitfalls

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th style="width:42%">Pitfall</th>
      <th class="out">Consequence</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>No majority</td>
      <td class="out">Split-brain</td>
    </tr>
    <tr>
      <td>Unsafe wall-clock lease expiry</td>
      <td class="out">Overlapping leaders</td>
    </tr>
    <tr>
      <td>No fencing</td>
      <td class="out">Stale mutations</td>
    </tr>
    <tr>
      <td>Everyone watches one key</td>
      <td class="out">Herd effect</td>
    </tr>
    <tr>
      <td>Stale leader serves reads</td>
      <td class="out">Old state appears current</td>
    </tr>
    <tr>
      <td>Failover before replicas catch up</td>
      <td class="out">Acknowledged writes may be missing</td>
    </tr>
    <tr>
      <td>Retries treated as new operations</td>
      <td class="out">Duplicate side effects</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

بدون اکثریت، ⁨split-brain⁩ آسان می‌شود. انقضای ⁨lease⁩ فقط بر اساس ساعت دیواریِ ناامن می‌تواند رهبرهای هم‌پوشان بسازد. بدون ⁨fencing⁩، جهش‌های کهنه قبول می‌شوند. اگر همه یک کلید را ⁨watch⁩ کنند، ⁨herd effect⁩ رخ می‌دهد. اگر رهبر کهنه هنوز بخواند، وضعیت قدیمی «جاری» به‌نظر می‌رسد. ⁨failover⁩ قبل از ⁨catch up⁩ ممکن است نوشتن‌های تأییدشده را گم کند. و اگر ⁨retry⁩ را عملیات جدید حساب کنید، اثرات جانبی تکراری می‌سازید.

این‌ها معمولاً هنگام پارتیشن، مکث، یا بازیابی دستی ظاهر می‌شوند—نه در مسیر خوش‌بینانه‌ی آزمایشگاهی.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Pick a Winner, Retire the Old One

<div class="sc-lead">Prefer no leader over two effective leaders</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="160" :y="90" :scale="0.55" label="Old leader" :labelSize="11" state="hot" />
    <rect x="280" y="50" width="200" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="380" y="85" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Resource fencing</text>
    <text x="380" y="108" text-anchor="middle" fill="#fda4af" style="font-size:12px">stale token blocked</text>
    <ScGlyph kind="app" :x="620" :y="90" :scale="0.55" label="New leader" :labelSize="11" state="ok" />
    <ScArrow :x1="560" :y1="90" :x2="500" :y2="90" color="#34d399" :width="2.2" />
    <text x="530" y="70" fill="#a7f3d0" style="font-size:11px" font-weight="700">proceeds</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="120" y="160" width="680" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="192" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Quorum · Epoch · Fencing · Tested failover</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی منبع: نبودن رهبر را به دو رهبرِ مؤثر ترجیح دهید. از پیاده‌سازی اثبات‌شده‌ی هماهنگی یا ⁨consensus⁩ استفاده کنید، ⁨quorum⁩ بخواهید، به اعمال رهبر یک ⁨term⁩ یا ⁨fencing token⁩ بچسبانید، و شکست‌ها را تست کنید.

انتخاب برنده فقط نصف کار است؛ جلوگیری از ادامه‌ی عملِ برنده‌ی قدیمی به همان اندازه ضروری است. ممنون که تا پایان همراه بودید.

</div>
-->
