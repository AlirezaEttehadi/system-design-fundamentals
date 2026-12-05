---
theme: default
title: Clock Synchronization in Distributed Systems
info: |
  Clock Synchronization in Distributed Systems — System Design Fundamentals, Session 100.
  A Persian-narrated educational video covering clock drift and skew, wall versus
  monotonic clocks, NTP exchanges and path asymmetry, PTP trade-offs, last-write-wins
  failures, lease risks, fencing tokens, cache and log caveats, when physical time
  is enough, ordering alternatives, and practical rules.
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
  ogTitle: Clock Synchronization in Distributed Systems
  ogDescription: Why close clocks are not the same as a reliable event order
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 100</div>
<h1 style="font-size: 2.2rem; line-height: 1.08">Clock Synchronization<br>in Distributed Systems</h1>
<div class="mt-4 text-xl muted leading-snug">Why close clocks are not the same<br>as a reliable event order</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="90" :scale="0.55" label="Server A" :labelSize="11" />
    <circle cx="90" cy="40" r="22" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <line x1="90" y1="40" x2="90" y2="26" stroke="#99f6e4" stroke-width="2" stroke-linecap="round" />
    <line x1="90" y1="40" x2="102" y2="46" stroke="#5eead4" stroke-width="2" stroke-linecap="round" />
    <text x="90" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">10:00:05.020</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScGlyph kind="app" :x="230" :y="200" :scale="0.55" label="Server B" :labelSize="11" />
    <circle cx="230" cy="150" r="22" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <line x1="230" y1="150" x2="230" y2="136" stroke="#fde68a" stroke-width="2" stroke-linecap="round" />
    <line x1="230" y1="150" x2="218" y2="158" stroke="#f4c14a" stroke-width="2" stroke-linecap="round" />
    <text x="230" y="255" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">10:00:04.980</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScGlyph kind="app" :x="370" :y="90" :scale="0.55" label="Server C" :labelSize="11" />
    <circle cx="370" cy="40" r="22" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" stroke-width="2" />
    <line x1="370" y1="40" x2="370" y2="26" stroke="#ddd6fe" stroke-width="2" stroke-linecap="round" />
    <line x1="370" y1="40" x2="378" y2="50" stroke="#a78bfa" stroke-width="2" stroke-linecap="round" />
    <text x="370" y="145" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">10:00:05.005</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <path d="M120 100 Q160 150 200 185" stroke="#2a3f5c" stroke-width="1.8" fill="none" stroke-dasharray="4 3" />
    <path d="M260 185 Q310 140 340 100" stroke="#2a3f5c" stroke-width="1.8" fill="none" stroke-dasharray="4 3" />
    <path d="M120 85 Q230 40 340 85" stroke="#2a3f5c" stroke-width="1.8" fill="none" stroke-dasharray="4 3" />
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="120" y="280" width="220" height="28" rx="8" fill="rgba(251,113,133,0.12)" stroke="rgba(251,113,133,0.4)" />
    <text x="230" y="299" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">same moment · different readings</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صدم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Clock Synchronization in Distributed Systems⁩ است: همگام‌سازی ساعت در سیستم‌های توزیع‌شده.

روی یک ماشین، زمان ساده به‌نظر می‌رسد؛ همان ساعت محلی مرجع است. وقتی چند ماشین مستقل داریم که روی شبکه‌ای غیرقابل‌پیش‌بینی حرف می‌زنند، هر کدام ساعت خودش را دارد و این ساعت‌ها کاملاً یکی نیستند. برچسب زمانی می‌تواند مفید باشد، اما لزوماً ترتیب قابل‌اعتماد رویدادها را نمی‌سازد.

در حدود دوازده تا پانزده دقیقه‌ی آینده، ⁨drift⁩ و ⁨skew⁩، تفاوت ⁨wall clock⁩ و ⁨monotonic clock⁩، نقش و محدودیت ⁨NTP⁩ و ⁨PTP⁩، و جایگزین‌های ترتیب‌دهی را مرور می‌کنیم. بیایید از جاهایی شروع کنیم که زمان خودش به یک تصمیم سیستمی تبدیل می‌شود.

</div>
-->

---
layout: default
class: sc
section: Decisions
---

<div class="sc-kicker">Motivation</div>

# When Time Becomes a System Decision

<div class="sc-lead">Timestamps quietly drive correctness questions across machines.</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Which write happened last?</div>
    <div class="sc-card-sub" style="font-size:0.9rem">Conflict resolution by timestamp</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Has this lease expired?</div>
    <div class="sc-card-sub" style="font-size:0.9rem">Ownership and lock lifetime</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Is this token still valid?</div>
    <div class="sc-card-sub" style="font-size:0.9rem">Auth and certificate windows</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#ddd6fe">What order should events replay in?</div>
    <div class="sc-card-sub" style="font-size:0.9rem">Recovery and audit timelines</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اپلیکیشن‌ها به زمان تکیه می‌کنند چون بسیاری از تصمیم‌ها ظاهراً با یک برچسب زمانی حل می‌شوند: آخرین نوشتن کدام است؟ آیا ⁨lease⁩ تمام شده؟ آیا توکن هنوز معتبر است؟ رویدادها باید به چه ترتیبی بازپخش شوند؟

وقتی چند ماشین این تصمیم‌ها را می‌گیرند، اختلاف کوچک ساعت‌ها می‌تواند مهم شود—چون خودِ عدد زمان وارد منطق صحت می‌شود. هشدار مرکزی این جلسه همین است: زمان ⁨wall-clock⁩ به‌تنهایی پایه‌ی امنی برای ترتیب دقیق بین ماشین‌ها نیست. اول ببینیم ساعت‌ها چطور از هم فاصله می‌گیرند.

</div>
-->

---
layout: default
class: sc
section: Drift
---

<div class="sc-kicker">Basics</div>

# Drift Creates Skew

<div class="sc-lead"><b>Drift</b> changes a clock’s rate · <b>Skew</b> is the gap between clocks at one real moment.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="36" fill="#99f6e4" style="font-size:14px" font-weight="800">Clock A — slightly fast</text>
    <line x1="40" y1="80" x2="880" y2="80" stroke="#2a3f5c" stroke-width="2" />
    <path d="M40 100 L880 40" stroke="#5eead4" stroke-width="3" fill="none" />
    <circle cx="200" cy="88" r="6" fill="#5eead4" />
    <circle cx="480" cy="68" r="6" fill="#5eead4" />
    <circle cx="760" cy="48" r="6" fill="#5eead4" />
    <text x="200" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t1</text>
    <text x="480" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t2</text>
    <text x="760" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">t3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="40" y="168" fill="#fde68a" style="font-size:14px" font-weight="800">Clock B — slightly slow</text>
    <line x1="40" y1="210" x2="880" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <path d="M40 200 L880 250" stroke="#f4c14a" stroke-width="3" fill="none" />
    <circle cx="200" cy="206" r="6" fill="#f4c14a" />
    <circle cx="480" cy="222" r="6" fill="#f4c14a" />
    <circle cx="760" cy="238" r="6" fill="#f4c14a" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <path d="M760 48 V238" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4" />
    <text x="780" y="150" fill="#fda4af" style="font-size:13px" font-weight="700">skew grows</text>
    <text x="780" y="170" fill="#93a6bd" style="font-size:11px">as drift accumulates</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو واژه‌ی کلیدی را جدا نگه دارید. ⁨Drift⁩ یعنی یک ساعت در طول زمان کمی تند یا کند می‌رود—نرخش با واقعیت یکی نیست. ⁨Skew⁩ یعنی در یک لحظه‌ی واقعی، دو ساعت عددهای متفاوت نشان می‌دهند.

رابطه‌شان ساده است: ⁨drift⁩ باعث می‌شود ساعت‌ها از هم دور شوند و ⁨skew⁩ پدید بیاید. حتی اگر در ابتدا هم‌خوان باشند، با گذر زمان فاصله‌شان می‌تواند بزرگ شود—مگر اینکه همگام‌سازی مداوم آن را جبران کند.

</div>
-->

---
layout: default
class: sc
section: Skew
---

<div class="sc-kicker">Example</div>

# A Small Difference, a Real Disagreement

<div class="sc-lead">Close clocks can still disagree by tens of milliseconds.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="230" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Server A</text>
    <text x="230" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Start</text>
    <text x="230" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800" class="sc-mono">10:00:00</text>
    <text x="230" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Later</text>
    <text x="230" y="213" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800" class="sc-mono">10:00:05.020</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="500" y="30" width="380" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="690" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Server B</text>
    <text x="690" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Start</text>
    <text x="690" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800" class="sc-mono">10:00:00</text>
    <text x="690" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Later</text>
    <text x="690" y="213" text-anchor="middle" fill="#fde68a" style="font-size:22px" font-weight="800" class="sc-mono">10:00:04.980</text>
  </g>
</svg>

<div class="sc-chip gold sc-in mt-2" style="--d:.32s; font-size:1.05rem">Skew: <span class="sc-mono">40 ms</span> at the same real moment</div>

<!--
<div dir="rtl" lang="fa">

مثال منبع را قدم‌به‌قدم ببینید. در شروع، سرور ⁨A⁩ و سرور ⁨B⁩ هر دو ⁨10:00:00⁩ را نشان می‌دهند. کمی بعد، در همان لحظه‌ی واقعی، ⁨A⁩ عدد ⁨10:00:05.020⁩ را دارد و ⁨B⁩ عدد ⁨10:00:04.980⁩ را—یعنی حدود چهل میلی‌ثانیه ⁨skew⁩.

مقدار دقیق اختلاف با سخت‌افزار، محیط اجرا، و وضعیت همگام‌سازی تغییر می‌کند. نکته این نیست که همیشه چهل میلی‌ثانیه است؛ نکته این است که «نزدیک بودن» با «یکی بودن» فرق دارد. همین فاصله‌ی کوچک می‌تواند در تصمیم‌های مبتنی بر زمان اثر بگذارد.

</div>
-->

---
layout: default
class: sc
section: Clock Types
---

<div class="sc-kicker">Clock Types</div>

# Two Clocks, Two Different Jobs

<div class="sc-lead">Wall time answers “what time is it?” · Monotonic time answers “how long did that take?”</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card sc-in" style="--d:.08s; border-color: rgba(244,193,74,0.4); background: rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.2rem">Wall clock</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; line-height:1.45">
      Calendar time, such as UTC<br>
      Can jump backward<br>
      Logs, expiry dates, human-facing time
    </div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3" style="height:70px">
      <line x1="20" y1="35" x2="340" y2="35" stroke="#f4c14a" stroke-width="2.5" />
      <circle cx="60" cy="35" r="5" fill="#fde68a" />
      <circle cx="180" cy="35" r="5" fill="#fde68a" />
      <path d="M240 35 L210 20 M240 35 L210 50" stroke="#fb7185" stroke-width="2.5" fill="none" />
      <text x="225" y="18" fill="#fda4af" style="font-size:11px" font-weight="700">jump</text>
      <circle cx="300" cy="35" r="5" fill="#fde68a" />
    </svg>
  </div>
  <div class="sc-card good sc-in" style="--d:.18s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.2rem">Monotonic clock</div>
    <div class="sc-card-sub" style="margin-top:0.55rem; line-height:1.45">
      Elapsed time from an arbitrary start<br>
      Does not jump backward within one process or machine<br>
      Durations, timeouts, latency
    </div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3" style="height:70px">
      <line x1="20" y1="35" x2="340" y2="35" stroke="#34d399" stroke-width="2.5" />
      <circle cx="60" cy="35" r="5" fill="#a7f3d0" />
      <circle cx="150" cy="35" r="5" fill="#a7f3d0" />
      <circle cx="240" cy="35" r="5" fill="#a7f3d0" />
      <circle cx="320" cy="35" r="5" fill="#a7f3d0" />
      <text x="180" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">steadily advancing elapsed time</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هر نوع ساعت کار خودش را دارد. ⁨Wall clock⁩ زمان تقویمی است—مثل ⁨UTC⁩—برای لاگ، تاریخ انقضا، و نمایش به انسان. اما می‌تواند به عقب بپرد، چون نرم‌افزار همگام‌سازی ممکن است آن را اصلاح کند.

⁨Monotonic clock⁩ زمان سپری‌شده را از یک نقطه‌ی شروع دلخواه اندازه می‌گیرد. داخل یک فرایند یا یک ماشین به عقب نمی‌پرد و برای مدت‌ها، ⁨timeout⁩، و تأخیر مناسب است. این ساعت برای برچسب تقویمیِ قابل‌خواندن انسان طراحی نشده؛ برای اندازه‌گیری محلیِ «چقدر طول کشید» است.

</div>
-->

---
layout: default
class: sc
section: Corrections
---

<div class="sc-kicker">Corrections</div>

# Clock Corrections Can Change the Reading

<div class="sc-lead">Wall time is not guaranteed to move steadily forward.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="210" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Slew</text>
    <text x="240" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">adjust gradually</text>
    <line x1="70" y1="150" x2="380" y2="150" stroke="#2a3f5c" stroke-width="2" />
    <path d="M70 170 C160 170 200 120 280 120 S360 120 380 120" stroke="#5eead4" stroke-width="3.5" fill="none" />
    <text x="240" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rate nudged until offset shrinks</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="470" y="20" width="420" height="210" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="55" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Step</text>
    <text x="680" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">jump forward or backward</text>
    <line x1="510" y1="150" x2="820" y2="150" stroke="#2a3f5c" stroke-width="2" />
    <path d="M510 170 L640 170" stroke="#fb7185" stroke-width="3.5" fill="none" />
    <path d="M640 170 L640 110 L750 110 L820 110" stroke="#fb7185" stroke-width="3.5" fill="none" />
    <path d="M640 170 L620 155 M640 170 L620 185" stroke="#fde68a" stroke-width="2" fill="none" />
    <text x="680" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">instant discontinuity</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نرم‌افزار همگام‌سازی زمان ممکن است ساعت را به دو شکل اصلاح کند: ⁨slew⁩ یعنی تدریجی نرخ را تغییر دهد تا فاصله کم شود؛ ⁨step⁩ یعنی یک‌باره جلو یا عقب بپرد. برای همین، زمان ⁨wall⁩ تضمین نمی‌کند که همیشه یکنواخت جلو برود.

پرش به عقب می‌تواند لاگ‌ها را به‌ظاهر بی‌نظم کند، شناسه‌های مبتنی بر زمان را غیرصعودی کند، مقایسه‌ی کش را گمراه‌کننده کند، بررسی ⁨lease⁩ را ناامن کند، و اندازه‌گیری مدت با ⁨wall-clock⁩ را غلط نشان دهد. همه‌ی این‌ها در هر سیستمی رخ نمی‌دهد—ولی وقتی زمان به عقب می‌پرد، این‌ها از خطرهای واقعی‌اند.

</div>
-->

---
layout: default
class: sc
section: NTP
---

<div class="sc-kicker">NTP Exchange</div>

# How an NTP Exchange Works

<div class="sc-lead">Four timestamps estimate delay and the client’s offset relative to the server.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="120" :y="140" :scale="0.7" label="Client" :labelSize="14" />
    <ScGlyph kind="db" :x="800" :y="140" :scale="0.7" label="NTP server" :labelSize="13" />
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="165" :y1="110" :x2="750" :y2="70" color="#5eead4" :width="2.6" />
    <text x="200" y="95" fill="#99f6e4" style="font-size:14px" font-weight="800">t1 · client sends</text>
    <text x="720" y="58" fill="#93a6bd" style="font-size:12px">request</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="800" cy="70" r="10" fill="#f4c14a" />
    <text x="800" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">t2 · server receives</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="750" :y1="180" :x2="165" :y2="210" color="#a5b4fc" :width="2.6" />
    <circle cx="800" cy="180" r="10" fill="#a78bfa" />
    <text x="800" y="210" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">t3 · server sends</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="120" cy="210" r="10" fill="#34d399" />
    <text x="200" y="235" fill="#a7f3d0" style="font-size:14px" font-weight="800">t4 · client receives</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در یک تبادل ⁨NTP⁩، کلاینت درخواست می‌فرستد و سرور پاسخ می‌دهد. چهار برچسب زمانی در این مسیر ثبت می‌شود: ⁨t1⁩ وقتی کلاینت می‌فرستد، ⁨t2⁩ وقتی سرور دریافت می‌کند، ⁨t3⁩ وقتی سرور پاسخ می‌فرستد، و ⁨t4⁩ وقتی کلاینت پاسخ را می‌گیرد.

⁨NTP⁩ از همین چهار نقطه برای تخمین تأخیر رفت‌وبرگشت و ⁨offset⁩ ساعت کلاینت نسبت به سرور استفاده می‌کند. در اسلاید بعد می‌بینیم چرا این تخمین، تقسیم دقیق تأخیر مسیر رفت و برگشت را نمی‌بیند.

</div>
-->

---
layout: default
class: sc
section: Asymmetry
---

<div class="sc-kicker">NTP Limits</div>

# NTP Estimates; It Does Not See the Path Split

<div class="sc-lead">Assumption: request and response delays are roughly similar.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="120" :scale="0.65" label="Client" :labelSize="13" />
    <ScGlyph kind="db" :x="820" :y="120" :scale="0.65" label="Server" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="145" :y1="90" :x2="770" :y2="60" color="#5eead4" :width="2.8" />
    <rect x="380" y="28" width="160" height="36" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="460" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Request: 5 ms</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="770" :y1="170" :x2="145" :y2="200" color="#fb7185" :width="2.8" />
    <rect x="380" y="175" width="160" height="36" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="460" y="199" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Response: 45 ms</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="300" y="225" width="320" height="28" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="244" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">50 ms round trip — split unknown to the estimator</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تبادل به‌تنهایی نمی‌گوید تأخیر کل چطور بین درخواست و پاسخ تقسیم شده. ⁨NTP⁩ تأخیر رفت‌وبرگشت و ⁨offset⁩ را تخمین می‌زند و فرض می‌کند تأخیر رفت و برگشت تقریباً شبیه‌اند.

در مثال منبع، درخواست پنج میلی‌ثانیه و پاسخ چهل‌وپنج میلی‌ثانیه طول می‌کشد؛ جمع پنجاه میلی‌ثانیه است، ولی مسیر نامتقارن است. اگر الگوریتم فرض تقارن کند، تخمین ⁨offset⁩ می‌تواند غلط باشد. تبادل، شکاف مسیر را نمی‌بیند—فقط مجموع را اندازه می‌گیرد.

</div>
-->

---
layout: default
class: sc
section: NTP Scope
---

<div class="sc-kicker">NTP Scope</div>

# What NTP Helps With—and What It Cannot Guarantee

<div class="sc-grid-2 mt-4">
  <div class="sc-card good sc-in" style="--d:.1s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Useful for</div>
    <div class="sc-list pros mt-3" style="gap:0.45rem">
      <div class="item" style="font-size:0.95rem">Logs</div>
      <div class="item" style="font-size:0.95rem">Validity checks</div>
      <div class="item" style="font-size:0.95rem">Broad expiry windows</div>
      <div class="item" style="font-size:0.95rem">Analytics</div>
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s">
    <div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Not guaranteed</div>
    <div class="sc-list cons mt-3" style="gap:0.4rem">
      <div class="item" style="font-size:0.88rem">Exact cross-machine order</div>
      <div class="item" style="font-size:0.88rem">Zero skew</div>
      <div class="item" style="font-size:0.88rem">Always-forward wall time</div>
      <div class="item" style="font-size:0.88rem">Correct close-write conflict resolution</div>
      <div class="item" style="font-size:0.88rem">Safe distributed locks by itself</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨NTP⁩ برای نیازهای تقریبی روزمره ارزشمند است: لاگ، بررسی اعتبار، پنجره‌های انقضای نسبتاً باز، و تحلیل. اما برچسب‌های زمانی توزیع‌شده را کاملاً قابل‌اعتماد نمی‌کند.

نتیجه به تأخیر شبکه و عدم‌تقارن مسیر، کیفیت و فاصله‌ی منبع زمان، پایداری ساعت، بار میزبان، مجازی‌سازی، پیکربندی، و دسترسی به منبع زمان بستگی دارد. پس ⁨NTP⁩ ساعت‌ها را نزدیک‌تر می‌کند؛ ترتیب دقیق، ⁨skew⁩ صفر، زمان همیشه روبه‌جلو، حل درست تعارض نوشتن‌های نزدیک، یا قفل توزیع‌شده‌ی امن را به‌تنهایی تضمین نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: PTP
---

<div class="sc-kicker">Tighter Sync</div>

# When Tighter Synchronization Is Needed: PTP

<div class="sc-lead">PTP can sync much more tightly — at higher setup and running cost.</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="color:#99f6e4; font-size:1.15rem">NTP</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.45; font-size:0.92rem">
      General servers and cloud systems<br>
      Usually no special hardware<br>
      Ordinary IP networks<br>
      Lower setup cost
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">PTP</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.45; font-size:0.92rem">
      Finance, telecom, industrial control, specialized networks<br>
      Often PTP-capable NICs and switches<br>
      Best on controlled local networks<br>
      Higher setup and running cost
    </div>
  </div>
</div>

<div class="sc-chip gold sc-in mt-3" style="--d:.26s">PTP benefit: much tighter time synchronization · hardware timestamps + PTP-aware switches</div>

<!--
<div dir="rtl" lang="fa">

وقتی همگام‌سازی خیلی دقیق‌تر لازم است، ⁨PTP⁩ مطرح می‌شود. معمولاً در حوزه‌هایی مثل مالی، مخابرات، کنترل صنعتی، و شبکه‌های تخصصی دیده می‌شود؛ اغلب به کارت شبکه و سوییچ‌های سازگار با ⁨PTP⁩ نیاز دارد و روی شبکه‌های محلی کنترل‌شده بهترین نتیجه را می‌دهد. هزینه‌ی راه‌اندازی و نگهداری‌اش بالاتر است.

⁨NTP⁩ برای سرورهای عمومی و سیستم‌های ابری، بدون سخت‌افزار خاص و روی شبکه‌ی ⁨IP⁩ معمولی، ارزان‌تر است. ⁨PTP⁩ همگام‌سازی فیزیکی خیلی تنگ‌تری می‌دهد، ولی پاسخ پیش‌فرض هر اپلیکیشن توزیع‌شده نیست—به سخت‌افزار و مسیر شبکه‌ی کنترل‌شده وابسته است. سؤال طراحی این است: آیا به زمان فیزیکی دقیق‌تر نیاز دارید، یا به مکانیزم بهتر برای ترتیب رویدادها؟

</div>
-->

---
layout: default
class: sc
section: LWW
---

<div class="sc-kicker">Failure Mode</div>

# Clock Skew Can Break “Largest Timestamp Wins”

<div class="sc-lead">A later real update can lose if the writer’s clock is behind.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="400" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Server A</text>
    <text x="240" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">“Asha”</text>
    <text x="240" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">timestamp</text>
    <text x="240" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:20px" font-weight="800" class="sc-mono">10:00:00.120</text>
    <text x="240" y="215" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">first real update</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="400" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="55" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Server B · clock behind</text>
    <text x="680" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">“Ash”</text>
    <text x="680" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">timestamp</text>
    <text x="680" y="178" text-anchor="middle" fill="#fda4af" style="font-size:20px" font-weight="800" class="sc-mono">10:00:00.090</text>
    <text x="680" y="215" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">later real update · smaller stamp</text>
  </g>
</svg>

<div class="sc-chip bad sc-in mt-1" style="--d:.32s">Largest timestamp wins → keeps “Asha” · silent data loss</div>

<!--
<div dir="rtl" lang="fa">

مثال منبع را دقیق بگوییم. کاربر اول روی سرور ⁨A⁩ نام را ⁨Asha⁩ می‌گذارد؛ بعد روی سرور ⁨B⁩ آن را به ⁨Ash⁩ تغییر می‌دهد. به‌خاطر عقب‌بودن ساعت ⁨B⁩، برچسب زمانیِ به‌روزرسانی دوم کوچک‌تر است. سیاست ⁨largest timestamp wins⁩ همان ⁨Asha⁩ را نگه می‌دارد—یعنی به‌روزرسانی واقعیِ بعدی گم می‌شود.

این سیاست ساده می‌تواند بی‌سروصدا ⁨skew⁩ را به ازدست‌رفتن داده تبدیل کند. عدد بزرگ‌تر روی ساعت، اثبات «بعدتر بودن» در واقعیت نیست.

</div>
-->

---
layout: default
class: sc
section: Leases
---

<div class="sc-kicker">Leases</div>

# Leases Are Risky When Clocks Disagree

<div class="sc-lead">One node may still trust a lease after another already regranted it.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="40" fill="#99f6e4" style="font-size:14px" font-weight="800">Node A · slow clock</text>
    <line x1="60" y1="90" x2="860" y2="90" stroke="#2a3f5c" stroke-width="2" />
    <rect x="60" y="70" width="520" height="40" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="320" y="96" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">believes lease still valid</text>
    <text x="700" y="65" fill="#fda4af" style="font-size:12px" font-weight="700">still writing?</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="60" y="155" fill="#fde68a" style="font-size:14px" font-weight="800">Node B · sees expiry sooner</text>
    <line x1="60" y1="205" x2="860" y2="205" stroke="#2a3f5c" stroke-width="2" />
    <rect x="60" y="185" width="360" height="40" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="240" y="211" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">lease window</text>
    <rect x="440" y="185" width="280" height="40" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
    <text x="580" y="211" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">acquires lease · two owners?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر ساعت‌ها اختلاف داشته باشند، یک نود با ساعت کند ممکن است هنوز ⁨lease⁩ را معتبر بداند، در حالی که نود دیگر آن را منقضی دیده و مالکیت را گرفته است. نتیجه می‌تواند دو مالک ظاهری باشد. این به معنی ناامن‌بودنِ همه‌ی پیاده‌سازی‌های ⁨lease⁩ نیست؛ نشان می‌دهد اعتماد کور به یک ساعت محلی خطرناک است.

راهنمای طراحی امن‌تر در منبع این است: مدت ⁨lease⁩ را محافظه‌کارانه بگیرید، برای اندازه‌گیری محلیِ زمان سپری‌شده از ساعت یکنوا استفاده کنید، و ⁨lease⁩ را با سرویس مبتنی بر ⁨quorum⁩ پشتیبانی کنید—نه با اعتماد به ساعت یک ماشین تنها.

</div>
-->

---
layout: default
class: sc
section: Fencing
---

<div class="sc-kicker">Fencing</div>

# Fencing Tokens Protect the Resource

<div class="sc-lead">Each grant gets a higher token · the resource rejects older tokens.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="240" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Old holder</text>
    <text x="160" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">token 41</text>
    <text x="160" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lease expired</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="340" y="40" width="240" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">New holder</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">token 42</text>
    <text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fresh grant</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="640" y="40" width="240" height="160" rx="14" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="760" y="80" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Protected resource</text>
    <text x="760" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="700">accepts 42</text>
    <text x="760" y="155" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="700">rejects 41</text>
    <text x="760" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">expired owner cannot keep writing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Fencing token⁩ عددی است که هر بار قفل اعطا می‌شود بالاتر می‌رود. دارنده‌ی جدید توکن بزرگ‌تری می‌گیرد—مثلاً چهل‌ودو بعد از چهل‌ویک. منبع محافظت‌شده توکن قدیمی را رد می‌کند؛ بنابراین مالک منقضی‌شده نمی‌تواند به نوشتن ادامه دهد، حتی اگر هنوز فکر کند ⁨lease⁩اش زنده است.

این الگو وابستگی به توافق ساعت‌ها را کم می‌کند: منبع با مقایسه‌ی توکن‌ها از نویسنده‌ی کهنه محافظت می‌کند، نه فقط با اعتماد به انقضای زمانی محلی.

</div>
-->

---
layout: default
class: sc
section: Cache
---

<div class="sc-kicker">Caching</div>

# Cache Expiration: Approximate Is Often Fine

<div class="sc-lead">TTL drift is often tolerable · cross-machine timestamp comparisons are riskier.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="400" height="190" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="240" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">TTL window</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">a little early or late</text>
    <text x="240" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">is often acceptable</text>
    <rect x="100" y="165" width="280" height="28" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="240" y="184" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">approximate expiry · usually OK</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="30" width="400" height="190" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="70" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Cross-machine compare</text>
    <text x="680" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">invalidation by disagreeing clocks</text>
    <text x="680" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">skew can make stale data</text>
    <text x="680" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">appear still valid</text>
    <text x="680" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">riskier decision path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمایز منبع این است: برای ⁨TTL⁩ کش، کمی زود یا دیر منقضی‌شدن اغلب قابل‌قبول است. اما باطل‌سازی بر اساس مقایسه‌ی برچسب زمانی بین ماشین‌ها ریسک‌پذیرتر است.

⁨Skew⁩ می‌تواند داده‌ی کهنه را هنوز معتبر نشان دهد، چون دو ساعت روی «الان» توافق ندارند. پس تقریبی‌بودن برای انقضای محلی معمولاً مشکلی نیست؛ تکیه بر مقایسه‌ی دقیق زمان بین ماشین‌ها برای صحت کش خطرناک‌تر است.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Observability</div>

# Logs Show Time; Traces Show Relationships

<div class="sc-lead">Skew can confuse incident timelines even when logging itself still works.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="25" width="420" height="200" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="240" y="60" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Wall-clock logs · misleading</text>
    <text x="80" y="110" fill="#eaf0f8" style="font-size:13px" class="sc-mono">10:00:00.200  A sent request</text>
    <text x="80" y="145" fill="#eaf0f8" style="font-size:13px" class="sc-mono">10:00:00.180  B received it</text>
    <text x="240" y="190" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">A appears to send before B records receipt</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="470" y="25" width="420" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="680" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Tracing · relationships</text>
    <rect x="520" y="90" width="320" height="36" rx="8" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="680" y="114" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">request · parent span</text>
    <rect x="560" y="145" width="240" height="36" rx="8" fill="rgba(167,139,250,0.15)" stroke="#a78bfa" />
    <text x="680" y="169" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">child span · duration</text>
    <text x="680" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">less reliance on wall clocks alone</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Skew⁩ حتی وقتی خودِ سیستم لاگ سالم است، می‌تواند دیباگ حادثه را گیج کند: ممکن است به‌نظر برسد ⁨A⁩ قبل از ثبت دریافت در ⁨B⁩ فرستاده—در حالی که ترتیب واقعی چیز دیگری بوده.

⁨Distributed tracing⁩ وابستگی به برچسب ⁨wall-clock⁩ را کم می‌کند، چون رابطه‌ی درخواست‌ها، ⁨span⁩ها، و مدت‌ها را ثبت می‌کند. لاگ زمان را نشان می‌دهد؛ تریس رابطه را—و برای فهم جریان بین سرویس‌ها، رابطه معمولاً قابل‌اعتمادتر است.

</div>
-->

---
layout: default
class: sc
section: Good Enough
---

<div class="sc-kicker">When Time Works</div>

# When Physical Time Is Good Enough

<div class="sc-lead">Approximate real-world time fits these everyday needs — with safety margins.</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Human-readable logs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Audit calendar timestamps</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Token expiry with skew tolerance</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Approximate cache TTLs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#ddd6fe">Analytics windows</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fda4af">User-facing created / updated times</div>
  </div>
</div>

<div class="sc-chip gold sc-in mt-3" style="--d:.34s">Use safety margins · hosts may differ slightly</div>

<!--
<div dir="rtl" lang="fa">

زمان تقریبی دنیای واقعی برای این مواردِ فهرست‌شده در منبع مناسب است: لاگ خوانا برای انسان، برچسب‌های تقویمی ممیزی، انقضای توکن با تحمل ⁨skew⁩، ⁨TTL⁩ تقریبی کش، پنجره‌های تحلیلی، و زمان‌های ⁨created/updated⁩ روبه‌کاربر.

احتیاط‌ها را فراموش نکنید: برای اعتبارسنجی توکن اختلاف کوچک را تحمل کنید، اگر انقضای زود یا دیر کش قابل‌قبول است اجازه بدهید، و هنگام تحلیل لاگ فرض کنید میزبان‌ها کمی با هم فرق دارند. حاشیه ایمنی بخشی از طراحی است، نه اختیاری بعد از حادثه.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">When Time Fails</div>

# When Physical Time Is Not Enough

<div class="sc-lead">Match the tool to the ordering problem — not to the clock reading.</div>

<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.55rem; margin-top:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#99f6e4; font-weight:700">Order writes to one shard</span> → single leader or replicated log</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#fde68a; font-weight:700">Leader election</span> → consensus terms, epochs, and quorum</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#a7f3d0; font-weight:700">Distributed locks</span> → lease service plus fencing tokens</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#bae6fd; font-weight:700">Conflict detection</span> → vector clocks or version vectors</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#ddd6fe; font-weight:700">Causal ordering</span> → Lamport timestamps or vector clocks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.55rem 0.8rem">
    <div style="font-size:0.92rem; color:#eaf0f8"><span style="color:#fda4af; font-weight:700">Timestamp-like order with causality</span> → hybrid logical clocks</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تمایز کلیدی منبع این است: زمان فیزیکی تقریباً می‌گوید چه زمانی چیزی رخ داد؛ زمان منطقی می‌گوید چه چیزی می‌توانسته علت چه چیزی باشد؛ ⁨consensus⁩ برای عملیات حیاتی یک ترتیب مورد توافق می‌سازد.

پس برای مرتب‌کردن نوشتن‌های یک ⁨shard⁩، انتخاب رهبر، قفل توزیع‌شده، تشخیص تعارض، ترتیب علّی، یا ترتیب شبه‌زمانی با علیت، ابزار مناسب را انتخاب کنید—نه فقط مقایسه‌ی ساعت. سؤال تشخیصی را همیشه بپرسید: اگر طراحی می‌گوید «برچسب‌های زمانی را مقایسه کن»، وقتی ساعت‌ها اختلاف داشته باشند چه می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Rules
---

<div class="sc-kicker">Practice</div>

# Practical Rules for Clock Use

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">Keep clocks close</div>
    <div class="sc-list pros mt-3" style="gap:0.4rem">
      <div class="item" style="font-size:0.88rem">Sync every host; monitor offset and sync health</div>
      <div class="item" style="font-size:0.88rem">Use monotonic clocks for durations</div>
      <div class="item" style="font-size:0.88rem">Allow skew tolerance for token, lease, and certificate checks</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; border-color: rgba(244,193,74,0.4); background: rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.1rem">Do not rely on clocks for ordering</div>
    <div class="sc-list mt-3" style="gap:0.4rem">
      <div class="item" style="font-size:0.88rem">Avoid client timestamps for critical rules</div>
      <div class="item" style="font-size:0.88rem">Do not use wall time alone for conflict resolution</div>
      <div class="item" style="font-size:0.88rem">Use sequence numbers or replicated logs for strict order</div>
      <div class="item" style="font-size:0.88rem">Use logical clocks when cause-and-effect matters</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قواعد عملی را به شکست‌های قبلی وصل کنید. همه‌ی میزبان‌ها را همگام کنید و ⁨offset⁩ و سلامت همگام‌سازی را پایش کنید—چون نزدیک‌بودن هنوز مفید است. برای مدت‌ها از ساعت یکنوا استفاده کنید. برای توکن، ⁨lease⁩، و گواهی تحمل ⁨skew⁩ بگذارید.

از برچسب زمانی کلاینت برای قواعد حیاتی پرهیز کنید. تعارض را فقط با ⁨wall time⁩ حل نکنید. برای ترتیب سخت از شماره‌ی توالی یا لاگ تکراری استفاده کنید. وقتی علت‌ومعلول مهم است، ساعت منطقی به‌کار ببرید. همگام‌سازی زمان همچنان ارزشمند است؛ اشتباه این است که انتظار داشته باشیم مشکلات ترتیبی‌ای را حل کند که نمی‌تواند.

</div>
-->

---
layout: default
class: sc
section: Takeaway
---

<div class="sc-kicker">Takeaway</div>

# The Takeaway: Time Is Not Order

<div class="sc-lead">Ask one design question before trusting a timestamp.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="270" height="140" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="165" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Physical time</text>
    <text x="165" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:16px">roughly when</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="325" y="20" width="270" height="140" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Logical time</text>
    <text x="460" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:16px">possible cause-and-effect</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="20" width="270" height="140" rx="16" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="755" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">Consensus</text>
    <text x="755" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:16px">one agreed order</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="180" y="185" width="560" height="42" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="460" y="212" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">What happens if the clocks disagree?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ساعت‌ها و شبکه‌ها ناقص‌اند. ⁨Drift⁩ فاصله می‌سازد و ⁨skew⁩ همان فاصله در یک لحظه است. ⁨Wall clock⁩ و ⁨monotonic clock⁩ کار متفاوتی دارند. ⁨NTP⁩ زمان تقریبی روزمره را نزدیک‌تر می‌کند ولی ترتیب دقیق را تضمین نمی‌کند؛ ⁨PTP⁩ همگام‌سازی تنگ‌تری می‌دهد ولی هزینه‌ی سخت‌افزار و شبکه‌ی کنترل‌شده دارد.

برای ترتیب حیاتی، به زمان منطقی، شماره‌ی توالی، لاگ تکراری، ⁨fencing token⁩، یا ⁨consensus⁩ تکیه کنید—نه فقط به ساعت. سؤال عملی روی صفحه را از خود بپرسید: اگر ساعت‌ها اختلاف داشته باشند، چه می‌شود؟ از همراهی‌تان تا پایان ممنونم. موفق باشید.

</div>
-->
