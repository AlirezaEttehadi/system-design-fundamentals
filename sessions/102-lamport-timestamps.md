---
theme: default
title: Lamport Timestamps in Distributed Systems
info: |
  Lamport Timestamps in Distributed Systems — System Design Fundamentals, Session 102.
  A Persian-narrated educational video covering Lamport counters, the three update
  rules, the receive max-then-plus-one rationale, a two-process worked example,
  timestamp ties, the one-way clock condition, partial versus total order, mutual
  exclusion use, other ordering roles, limitations, delivery caveats, implementation
  concerns, comparison with vector clocks, and common mistakes.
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
  ogTitle: Lamport Timestamps in Distributed Systems
  ogDescription: Ordering events with logical counters—without synchronized clocks
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 102</div>
<h1 style="font-size: 2.2rem; line-height: 1.08">Lamport Timestamps<br>in Distributed Systems</h1>
<div class="mt-4 text-xl muted leading-snug">Ordering without physical time</div>
<div class="sc-chips mt-5" style="flex-direction:column; align-items:flex-start; gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.12s; white-space:normal">No synchronized clocks required</div>
  <div class="sc-chip gold sc-in" style="--d:.2s; white-space:normal">One counter per process</div>
  <div class="sc-chip sc-in" style="--d:.28s; white-space:normal; border-color:rgba(167,139,250,0.45); color:#ddd6fe">If A could cause B, then L(A) &lt; L(B)</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="90" y="36" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">P1</text>
    <text x="90" y="56" text-anchor="middle" fill="#93a6bd" style="font-size:12px">counter</text>
    <circle cx="90" cy="100" r="28" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.5" />
    <text x="90" y="106" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">2</text>
    <circle cx="50" cy="180" r="14" fill="#5eead4" />
    <text x="50" y="185" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">A</text>
    <circle cx="130" cy="180" r="14" fill="#5eead4" />
    <text x="130" y="185" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">B</text>
    <text x="50" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">1</text>
    <text x="130" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">2</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="370" y="36" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">P2</text>
    <text x="370" y="56" text-anchor="middle" fill="#93a6bd" style="font-size:12px">counter</text>
    <circle cx="370" cy="100" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="370" y="106" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">1</text>
    <circle cx="370" cy="180" r="14" fill="#f4c14a" />
    <text x="370" y="185" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">D</text>
    <text x="370" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">1</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="150" :y1="165" :x2="340" :y2="165" color="#a78bfa" :width="2.6" />
    <rect x="185" y="120" width="110" height="34" rx="10" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" />
    <text x="240" y="142" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">m · t=2</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="90" y="250" width="280" height="40" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="230" y="276" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">logical timestamp on the message</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و دوم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Lamport Timestamps in Distributed Systems⁩ است: برچسب‌های زمانی لمپورت در سیستم‌های توزیع‌شده.

وقتی چند ماشین رویداد تولید می‌کنند، ساعت فیزیکی‌شان لزوماً یکی نیست؛ ممکن است اختلاف داشته باشند یا اصلاً همگام نباشند. پس سؤال ساده این است: چطور بدون اتکا به ساعت دیواری مشترک، برای رویدادها ترتیب بگذاریم؟

پاسخ لمپورت این است: به‌جای زمان فیزیکی، هر فرایند یک شمارنده‌ی منطقی نگه می‌دارد. پیام‌ها این شمارنده را حمل می‌کنند. تضمین یک‌طرفه این است: اگر رویداد ⁨A⁩ بتواند علت رویداد ⁨B⁩ باشد—یعنی ⁨A⁩ بتواند روی ⁨B⁩ اثر بگذارد—آن‌گاه ⁨L(A) < L(B)⁩. در این جلسه قواعد الگوریتم، یک مثال کامل، محدودیت‌ها، و کاربردهای عملی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Meaning
---

<div class="sc-kicker">Meaning</div>

# What a Lamport Timestamp Means

<div class="sc-lead">A logical position—not seconds or milliseconds.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem 1.1rem; border-color: rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fda4af">Wall clock</div>
    <div class="sc-card-sub" style="font-size:1.05rem; margin-top:0.55rem; line-height:1.4">10:00:05.120 · seconds, milliseconds</div>
    <svg viewBox="0 0 360 120" class="sc-svg mt-3">
      <circle cx="180" cy="55" r="36" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2.5" />
      <line x1="180" y1="55" x2="180" y2="30" stroke="#fda4af" stroke-width="2.5" stroke-linecap="round" />
      <line x1="180" y1="55" x2="200" y2="65" stroke="#fb7185" stroke-width="2.5" stroke-linecap="round" />
      <text x="180" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">physical time unit</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem 1.1rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Lamport timestamp</div>
    <div class="sc-card-sub" style="font-size:1.05rem; margin-top:0.55rem; line-height:1.4">Event E · L(E) = 7 · abstract counter</div>
    <svg viewBox="0 0 360 120" class="sc-svg mt-3">
      <rect x="110" y="22" width="140" height="56" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2.5" />
      <text x="180" y="56" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800">7</text>
      <text x="180" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">logical position only</text>
    </svg>
  </div>
</div>

<div class="sc-chip gold sc-in mt-3" style="--d:.3s; white-space:normal">Smaller timestamp does not necessarily mean causation</div>

<!--
<div dir="rtl" lang="fa">

برچسب لمپورت واحد زمانی فیزیکی ندارد؛ نه ثانیه است نه میلی‌ثانیه. فقط موقعیت منطقی رویداد را نسبت به قواعد شمارنده نشان می‌دهد.

نکته‌ی حیاتی را از همین‌جا پیش‌نمایش می‌کنیم: برچسب کوچک‌تر لزوماً به‌معنای علیت نیست. ممکن است ⁨A⁩ واقعاً روی ⁨B⁩ اثر گذاشته باشد، یا ممکن است دو رویداد روی فرایندهای مختلف مستقل باشند و صرفاً شمارنده‌ها این اعداد را تولید کرده باشند. کمی بعد این محدودیت را با مثال دقیق می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Rules
---

<div class="sc-kicker">Algorithm</div>

# The Three Rules

<div class="sc-lead">Usually the counter starts at 0. Then every event advances it.</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-chip teal" style="margin-bottom:0.7rem"><span class="n">1</span> Local</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Local event: increment</div>
    <svg viewBox="0 0 260 100" class="sc-svg mt-3">
      <text x="40" y="48" fill="#93a6bd" style="font-size:14px" font-weight="700">c</text>
      <ScArrow :x1="60" :y1="42" :x2="120" :y2="42" color="#5eead4" :width="2.4" />
      <text x="180" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">c + 1</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.95rem">
    <div class="sc-chip gold" style="margin-bottom:0.7rem"><span class="n">2</span> Send</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Send: increment, then attach the new value</div>
    <svg viewBox="0 0 260 100" class="sc-svg mt-3">
      <circle cx="50" cy="42" r="16" fill="#f4c14a" />
      <text x="50" y="47" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">+</text>
      <ScArrow :x1="75" :y1="42" :x2="150" :y2="42" color="#a78bfa" :width="2.4" />
      <rect x="155" y="24" width="80" height="36" rx="10" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" />
      <text x="195" y="48" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">t = c</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.95rem">
    <div class="sc-chip" style="margin-bottom:0.7rem; border-color:rgba(167,139,250,0.45); color:#ddd6fe"><span class="n">3</span> Receive</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#ddd6fe">Receive t: set counter to max(local, t) + 1</div>
    <svg viewBox="0 0 260 100" class="sc-svg mt-3">
      <text x="130" y="40" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">max(local, t) + 1</text>
      <text x="130" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new local counter</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

الگوریتم سه قاعده دارد. معمولاً شمارنده از صفر شروع می‌شود.

قبل از یک رویداد محلی، شمارنده‌ی محلی یکی زیاد می‌شود. قبل از ارسال پیام، دوباره شمارنده زیاد می‌شود و مقدار جدید به پیام الصاق می‌شود. هنگام دریافت پیام با برچسب ⁨t⁩، شمارنده برابر می‌شود با ⁨max(local, t) + 1⁩—یعنی بیشینه‌ی مقدار فعلی محلی و برچسب دریافتی، به‌اضافه‌ی یک.

همین سه قاعده کل منطق لمپورت را می‌سازند. در منبع یک جای خالی برای پیاده‌سازی کد وجود دارد؛ ما آن را حدس نمی‌زنیم. کافی است همین قواعد را درست بفهمیم و در مثال بعدی اعمال کنیم.

</div>
-->

---
layout: default
class: sc
section: Receive
---

<div class="sc-kicker">Receive Rule</div>

# Why Receive Uses max, Then +1

<div class="sc-lead">The receive must sit after the send—and after the receiver’s known local events.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="240" height="110" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">local counter</text>
    <text x="160" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">local</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="340" y="40" width="240" height="110" rx="16" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="85" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">message timestamp</text>
    <text x="460" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">t</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="280" :y1="95" :x2="330" :y2="95" color="#2a3f5c" :width="2" noHead />
    <ScArrow :x1="580" :y1="95" :x2="660" :y2="95" color="#f4c14a" :width="2.6" />
    <rect x="670" y="40" width="210" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="775" y="85" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">receive event</text>
    <text x="775" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">max + 1</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="120" y="190" width="680" height="60" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="460" y="227" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">max(local, received) + 1</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.42s; white-space:normal">The receive follows the send</div>
  <div class="sc-chip gold sc-in" style="--d:.5s; white-space:normal">The receive also follows the receiver’s known local events</div>
</div>

<!--
<div dir="rtl" lang="fa">

چرا دریافت از ⁨max⁩ و بعد ⁨+1⁩ استفاده می‌کند؟ چون رویداد دریافت باید از دو چیز جلوتر باشد.

اول، دریافت بعد از ارسال همان پیام است؛ پس برچسب دریافت باید از برچسب حمل‌شده توسط پیام بزرگ‌تر باشد. دوم، دریافت بعد از رویدادهای محلی‌ای است که گیرنده تا آن لحظه می‌شناسد؛ پس باید از شمارنده‌ی فعلی محلی هم بزرگ‌تر باشد.

اگر فقط مقدار دریافتی را کپی کنیم و جلو نرویم، ممکن است دریافت هم‌تراز یا عقب‌تر از ارسال دیده شود. اگر ⁨max⁩ را نگیریم و فقط محلی را زیاد کنیم، ممکن است از برچسب پیام عقب بمانیم. ترکیب ⁨max(local, received) + 1⁩ هر دو الزام را با هم برآورده می‌کند.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">Worked Example</div>

# Worked Example: Two Processes

<div class="sc-lead">P1 starts at 0 · P2 starts at 0 · apply the three rules in process order.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <!-- P1 lane -->
  <g class="sc-in" style="--d:.06s">
    <text x="36" y="78" fill="#99f6e4" style="font-size:15px" font-weight="800">P1</text>
    <line x1="70" y1="72" x2="880" y2="72" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="140" cy="72" r="18" fill="#5eead4" />
    <text x="140" y="77" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">A</text>
    <text x="140" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1</text>
    <circle cx="300" cy="72" r="18" fill="#5eead4" />
    <text x="300" y="77" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">B</text>
    <text x="300" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2</text>
    <circle cx="460" cy="72" r="18" fill="#5eead4" />
    <text x="460" y="77" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">C</text>
    <text x="460" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">3</text>
    <circle cx="780" cy="72" r="18" fill="#5eead4" />
    <text x="780" y="77" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">F</text>
    <text x="780" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">5</text>
  </g>
  <!-- P2 lane -->
  <g class="sc-in" style="--d:.14s">
    <text x="36" y="208" fill="#fde68a" style="font-size:15px" font-weight="800">P2</text>
    <line x1="70" y1="202" x2="880" y2="202" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="220" cy="202" r="18" fill="#f4c14a" />
    <text x="220" y="207" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">D</text>
    <text x="220" y="242" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">1</text>
    <circle cx="420" cy="202" r="18" fill="#f4c14a" />
    <text x="420" y="207" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">E</text>
    <text x="420" y="242" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">3</text>
    <circle cx="600" cy="202" r="18" fill="#f4c14a" />
    <text x="600" y="207" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">G</text>
    <text x="600" y="242" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">4</text>
  </g>
  <!-- messages -->
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="300" :y1="90" :x2="420" :y2="184" color="#a78bfa" :width="2.4" />
    <rect x="330" y="118" width="78" height="28" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" />
    <text x="369" y="137" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">m1(t=2)</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="600" :y1="184" :x2="780" :y2="90" color="#a78bfa" :width="2.4" />
    <rect x="655" y="118" width="78" height="28" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa" />
    <text x="694" y="137" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">m2(t=4)</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <text x="140" y="275" fill="#93a6bd" style="font-size:12px">local</text>
    <text x="300" y="275" fill="#93a6bd" style="font-size:12px">send m1</text>
    <text x="460" y="275" fill="#93a6bd" style="font-size:12px">local</text>
    <text x="780" y="275" fill="#93a6bd" style="font-size:12px">recv m2</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال دو فرایند را به ترتیب واقعی رویدادها روی هر فرایند مرور می‌کنیم. هر دو از صفر شروع می‌کنند.

روی ⁨P1⁩: رویداد محلی ⁨A⁩ شمارنده را به یک می‌رساند. ارسال ⁨m1⁩ شمارنده را به دو می‌رساند و پیام برچسب دو را حمل می‌کند. رویداد محلی ⁨C⁩ شمارنده را به سه می‌برد.

روی ⁨P2⁩: رویداد محلی ⁨D⁩ مقدار یک می‌گیرد. سپس ⁨m1⁩ با ⁨t=2⁩ می‌رسد؛ ⁨E⁩ برابر می‌شود با ⁨max(1, 2) + 1 = 3⁩. ارسال ⁨m2⁩ شمارنده را به چهار می‌رساند و پیام چهار را حمل می‌کند.

بازگشت به ⁨P1⁩: بعد از ⁨C⁩ شمارنده سه است؛ دریافت ⁨m2⁩ با ⁨t=4⁩ رویداد ⁨F⁩ را به ⁨max(3, 4) + 1 = 5⁩ می‌رساند. توجه کنید ⁨C⁩ و ⁨E⁩ هر دو برچسب سه دارند—این مجاز است، چون برچسب‌های لمپورت لزوماً یکتا نیستند.

</div>
-->

---
layout: default
class: sc
section: Ties
---

<div class="sc-kicker">Ties</div>

# A Timestamp Tie Is Allowed

<div class="sc-lead">Same timestamp ≠ same event. Each process keeps its own counter.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="50" fill="#99f6e4" style="font-size:16px" font-weight="800">P1</text>
    <line x1="120" y1="120" x2="420" y2="120" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="270" cy="120" r="28" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="3" />
    <text x="270" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">C</text>
    <text x="270" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="700">L = 3</text>
    <text x="270" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">local event</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="520" y="50" fill="#fde68a" style="font-size:16px" font-weight="800">P2</text>
    <line x1="560" y1="120" x2="860" y2="120" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="710" cy="120" r="28" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="3" />
    <text x="710" y="126" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">E</text>
    <text x="710" y="175" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="700">L = 3</text>
    <text x="710" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:13px">receive event</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="250" y="205" width="420" height="36" rx="12" fill="rgba(244,193,74,0.12)" stroke="rgba(244,193,74,0.45)" />
    <text x="460" y="229" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">shared value 3 · two different events</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.4s; white-space:normal">P1 local event C = 3</div>
  <div class="sc-chip gold sc-in" style="--d:.48s; white-space:normal">P2 receive event E = 3</div>
</div>

<!--
<div dir="rtl" lang="fa">

همان مثال را روی گره هم‌برچسب متمرکز می‌کنیم. ⁨C⁩ روی ⁨P1⁩ و ⁨E⁩ روی ⁨P2⁩ هر دو مقدار سه دارند، ولی دو رویداد متفاوت‌اند.

هر فرایند شمارنده‌ی خودش را نگه می‌دارد؛ بنابراین برخورد عددی بین فرایندها طبیعی است. برچسب لمپورت را به‌عنوان شناسه‌ی یکتای سراسری تصور نکنید. اگر بعداً به ترتیب قطعی سراسری نیاز داشته باشید، باید چیز دیگری—مثل شناسه‌ی پایدار فرایند—را برای شکستن تساوی اضافه کنید. فعلاً فقط بدانید تساوی مجاز است و معنایش یکی‌بودن رویداد نیست.

</div>
-->

---
layout: default
class: sc
section: Clock Condition
---

<div class="sc-kicker">Clock Condition</div>

# The Clock Condition

<div class="sc-lead">If A → B, then L(A) &lt; L(B). Causality is never reversed.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="40" fill="#99f6e4" style="font-size:14px" font-weight="800">P1</text>
    <line x1="60" y1="90" x2="500" y2="90" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="120" cy="90" r="20" fill="#5eead4" />
    <text x="120" y="96" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">A</text>
    <text x="120" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1</text>
    <circle cx="280" cy="90" r="20" fill="#5eead4" />
    <text x="280" y="96" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">B</text>
    <text x="280" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2</text>
    <text x="200" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local order ↑</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="620" y="40" fill="#fde68a" style="font-size:14px" font-weight="800">P2</text>
    <line x1="560" y1="90" x2="860" y2="90" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="700" cy="90" r="20" fill="#f4c14a" />
    <text x="700" y="96" text-anchor="middle" fill="#0a141f" style="font-size:14px" font-weight="800">E</text>
    <text x="700" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">3</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="300" :y1="90" :x2="680" :y2="90" color="#a78bfa" :width="2.6" />
    <text x="490" y="72" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">message · receive after send</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="180" y="175" width="560" height="55" rx="14" fill="rgba(52,211,153,0.1)" stroke="rgba(52,211,153,0.4)" />
    <text x="460" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="700">A → B → E · labels strictly increase</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

شرط ساعت این است: اگر ⁨A → B⁩ باشد، آن‌گاه ⁨L(A) < L(B)⁩. یعنی علیت هرگز معکوس نمی‌شود.

منظور از ⁨A → B⁩ این است که ⁨A⁩ می‌توانسته روی ⁨B⁩ اثر گذاشته باشد. منبع سه استدلال می‌آورد. اول، ترتیب محلی روی یک فرایند شمارنده را زیاد می‌کند، پس رویدادهای بعدی برچسب بزرگ‌تری می‌گیرند. دوم، قاعده‌ی دریافت، دریافت متناظر را بعد از ارسال قرار می‌دهد. سوم، ترایایی این ترتیب صعودی را روی زنجیره‌ی علّی حفظ می‌کند. نتیجه: در طول مسیر علت‌ومعلول، برچسب‌ها اکیداً افزایش می‌یابند.

</div>
-->

---
layout: default
class: sc
section: One Way
---

<div class="sc-kicker">One-Way Guarantee</div>

# Smaller Does Not Mean “Caused”

<div class="sc-lead">The implication works in one direction only.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Guaranteed</div>
    <div class="sc-card-sub" style="font-size:1.15rem; margin-top:0.55rem; color:#eaf0f8">A → B ⇒ L(A) &lt; L(B)</div>
    <svg viewBox="0 0 360 110" class="sc-svg mt-3">
      <circle cx="80" cy="50" r="18" fill="#5eead4" />
      <text x="80" y="55" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">B</text>
      <text x="80" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:12px">2</text>
      <circle cx="260" cy="50" r="18" fill="#f4c14a" />
      <text x="260" y="55" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">E</text>
      <text x="260" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px">3</text>
      <ScArrow :x1="100" :y1="50" :x2="240" :y2="50" color="#34d399" :width="2.5" />
      <text x="170" y="30" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">causal</text>
    </svg>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fecaca">Not guaranteed</div>
    <div class="sc-card-sub" style="font-size:1.15rem; margin-top:0.55rem; color:#eaf0f8">L(A) &lt; L(B) ⇒ A → B</div>
    <svg viewBox="0 0 360 110" class="sc-svg mt-3">
      <text x="90" y="22" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">P1 · C</text>
      <circle cx="90" cy="55" r="18" fill="#5eead4" />
      <text x="90" y="60" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">C</text>
      <text x="90" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px">3</text>
      <text x="260" y="22" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">P2 · D</text>
      <circle cx="260" cy="55" r="18" fill="#f4c14a" />
      <text x="260" y="60" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">D</text>
      <text x="260" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px">1</text>
      <path d="M120 55 H230" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" fill="none" />
      <text x="175" y="42" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">concurrent</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تضمین فقط یک‌طرفه است. از علیت به برچسب کوچک‌تر می‌رسیم؛ از برچسب کوچک‌تر لزوماً به علیت نمی‌رسیم.

در مثال قبلی، ⁨D⁩ روی ⁨P2⁩ برچسب یک دارد و ⁨C⁩ روی ⁨P1⁩ برچسب سه. ⁨L(D) < L(C)⁩ است، ولی ⁨D⁩ و ⁨C⁩ هم‌زمان‌اند—هیچ مسیر علّی شناخته‌شده‌ای بینشان نیست. این برای کپی‌ها مهم است: فقط با برچسب لمپورت نمی‌توان فهمید آیا یک به‌روزرسانی، به‌روزرسانی دیگر را دیده است یا نه. عدد کوچک‌تر به‌تنهایی داستان علیت را تمام نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Total Order
---

<div class="sc-kicker">Ordering</div>

# Partial Order and Deterministic Total Order

<div class="sc-lead">Causal order is partial. Add a stable process ID to break ties.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <text x="200" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">concurrent · same Lamport time</text>
    <circle cx="100" cy="100" r="28" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.5" />
    <text x="100" y="96" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">A</text>
    <text x="100" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pid 1</text>
    <circle cx="230" cy="100" r="28" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="230" y="96" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">B</text>
    <text x="230" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pid 2</text>
    <circle cx="360" cy="100" r="28" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" stroke-width="2.5" />
    <text x="360" y="96" text-anchor="middle" fill="#ddd6fe" style="font-size:16px" font-weight="800">C</text>
    <text x="360" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pid 3</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="420" :y1="100" :x2="520" :y2="100" color="#f4c14a" :width="2.6" />
    <rect x="540" y="55" width="340" height="90" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="710" y="95" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">A before B before C</text>
    <text x="710" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:13px">tie-break by process ID</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="160" y="185" width="600" height="45" rx="12" fill="rgba(251,113,133,0.1)" stroke="rgba(251,113,133,0.35)" />
    <text x="460" y="214" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Consistent order does not imply causation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب علّی یک ترتیب جزئی است؛ بعضی رویدادها قابل مقایسه نیستند چون هم‌زمان‌اند. برای ساختن یک ترتیب کاملِ قطعی، می‌توان یک شناسه‌ی پایدار و یکتا برای فرایند—مثل شناسه‌ی گره، رپلیکا، یا عضو—به برچسب اضافه کرد و تساوی‌ها را شکست.

این کار یک توالی سازگار می‌سازد که همه می‌توانند یکسان محاسبه کنند، ولی یک واقعیت علّی جدید نمی‌سازد. شکننده‌ی تساوی ممکن است برای رویدادهای هم‌زمان ترتیبی انتخاب کند که صرفاً قرارداد سیستم است، نه اثبات «یکی باعث دیگری شد». ترتیب سازگار را با علیت یکی نگیرید.

</div>
-->

---
layout: default
class: sc
section: Mutex
---

<div class="sc-kicker">Application</div>

# Distributed Mutual Exclusion

<div class="sc-lead">Order requests by (timestamp, process_id). Timestamp alone does not grant the lock.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <svg viewBox="0 0 420 220" class="sc-svg">
      <g class="sc-in" style="--d:.08s">
        <text x="210" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">request queue</text>
        <rect x="40" y="50" width="340" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
        <text x="210" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">(3, pid 1) · head</text>
        <rect x="40" y="110" width="340" height="40" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
        <text x="210" y="136" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">(5, pid 2)</text>
        <rect x="40" y="162" width="340" height="40" rx="12" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
        <text x="210" y="188" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">(5, pid 4)</text>
      </g>
    </svg>
  </div>
  <div>
    <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; margin-bottom:0.55rem">
      <div style="font-size:1.05rem; color:#eaf0f8; line-height:1.35">Queue-head check</div>
      <div class="sc-card-sub" style="margin-top:0.35rem">My request is earliest in the known queue</div>
    </div>
    <div class="sc-card sc-in" style="--d:.24s; padding:0.85rem 1rem; margin-bottom:0.55rem; border-color: rgba(244,193,74,0.4)">
      <div style="font-size:1.05rem; color:#fde68a; line-height:1.35">Hear from every process after my request</div>
      <div class="sc-card-sub" style="margin-top:0.35rem">No older request still hidden in the network</div>
    </div>
    <div class="sc-chip teal sc-in" style="--d:.32s; white-space:normal">Assumes FIFO channels</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یکی از کاربردهای کلاسیک، الگوریتم انحصار متقابل لمپورت است. درخواست‌ها با جفت ⁨(timestamp, process_id)⁩ مرتب می‌شوند. خود برچسب قفل را نمی‌دهد.

دو بررسی مهم هست. بررسی سر صف می‌گوید درخواست من در صف شناخته‌شده زودترین است. بررسی دیگر می‌گوید از هر فرایند دیگر، بعد از درخواست خودم پیامی با برچسب بالاتر شنیده‌ام؛ پس درخواست قدیمی‌تری که هنوز در شبکه پنهان باشد نباید باقی مانده باشد.

منبع کانال‌های ⁨FIFO⁩ را فرض می‌کند: وقتی از یک فرایند پیام تازه‌تری رسید، پیام قدیمی‌تر همان فرایند باید قبلاً رسیده باشد. جزئیات کامل پیام‌های پروتکل را اینجا اختراع نمی‌کنیم؛ ایده‌ی کلیدی همین ترکیب ترتیب و شنیدن از همه است.

</div>
-->

---
layout: default
class: sc
section: Uses
---

<div class="sc-kicker">Uses</div>

# Other Useful Ordering Roles

<div class="sc-lead">Compact ordering metadata shows up in more than one design pattern.</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4; line-height:1.3">Deterministic ordering</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.35">Everyone applies the same valid choice</div>
    <svg viewBox="0 0 240 70" class="sc-svg mt-3">
      <text x="120" y="30" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">lowest (t, pid)</text>
      <text x="120" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stable rule</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a; line-height:1.3">Epochs · terms · generations · ballots</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.35">Reject stale actions</div>
    <svg viewBox="0 0 240 70" class="sc-svg mt-3">
      <text x="70" y="40" text-anchor="middle" fill="#93a6bd" style="font-size:14px">n</text>
      <ScArrow :x1="95" :y1="35" :x2="145" :y2="35" color="#f4c14a" :width="2.2" />
      <text x="180" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">n+1</text>
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.9rem; border-color: rgba(167,139,250,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#ddd6fe; line-height:1.3">Causal debugging</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.35">Follow ordering metadata across services</div>
    <svg viewBox="0 0 240 70" class="sc-svg mt-3">
      <circle cx="40" cy="35" r="10" fill="#a78bfa" />
      <circle cx="120" cy="35" r="10" fill="#a78bfa" />
      <circle cx="200" cy="35" r="10" fill="#a78bfa" />
      <ScArrow :x1="52" :y1="35" :x2="108" :y2="35" color="#a78bfa" :width="2" />
      <ScArrow :x1="132" :y1="35" :x2="188" :y2="35" color="#a78bfa" :width="2" />
    </svg>
  </div>
</div>

<div class="sc-chip gold sc-in mt-3" style="--d:.34s; white-space:normal">Wall-clock logs still matter for time, latency, retention, and auditing</div>

<!--
<div dir="rtl" lang="fa">

چند نقش مفید دیگر هم در منبع آمده است. در ترتیب قطعی، مثلاً یک زمان‌بند می‌تواند همیشه کمینه‌ی ⁨(timestamp, process_id)⁩ را اول انتخاب کند؛ همه همان انتخاب معتبر را اعمال می‌کنند. این یک قاعده‌ی پایدار است، نه «ترتیب حقیقی عالم».

ایده‌ی مشترک در ⁨epoch⁩، ⁨term⁩، ⁨generation⁩ و ⁨ballot⁩ اعداد رو-به-جلو و رد کردن اقدام کهنه است. همه‌ی این‌ها لزوماً ساعت لمپورت نیستند؛ پروتکل باید معنا و این‌که چه کسی اجازه دارد عدد را جلو ببرد تعریف کند.

برچسب منطقی می‌تواند در ردگیری توزیع‌شده به استدلال علّی کمک کند، ولی جایگزین برچسب ساعت دیواری برای زمان واقعی، تأخیر، نگه‌داری لاگ، و حسابرسی نیست. اپراتورها همچنان به زمان فیزیکی نیاز دارند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Limits</div>

# What Lamport Timestamps Cannot Do

<div class="sc-lead">Useful ordering metadata is not a full distributed-systems toolkit.</div>

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca; line-height:1.3">Cannot detect concurrent events</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca; line-height:1.3">Not wall-clock time</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca; line-height:1.3">Do not deliver messages</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca; line-height:1.3">Do not guarantee FIFO or exactly-once delivery</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s; padding:0.85rem; grid-column: span 2">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca; line-height:1.3">Do not provide consensus</div>
    <div class="sc-card-sub" style="margin-top:0.4rem; line-height:1.35">Failures, leaders, quorums, commitment, recovery need a real protocol</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

محدودیت‌ها را دقیق بگوییم. از روی مقدار برچسب به‌تنهایی نمی‌توان علیت را از هم‌زمانی جدا کرد. برچسب لمپورت زمان دنیای واقعی نیست. پیام را تحویل نمی‌دهد، و ⁨FIFO⁩ یا تحویل دقیقاً یک‌بار را هم تضمین نمی‌کند.

همچنین ⁨consensus⁩ نیست. پروتکل‌های توافق با شکست، تعویض رهبر، حد نصاب، تعهد، و بازیابی سروکار دارند. ممکن است اعداد شبیه لمپورت داخل آن پروتکل‌ها دیده شوند، ولی خودِ یک عدد پروتکل توافق نیست. برچسب منطقی ابزار ترتیب است، نه جعبه‌ابزار کامل سیستم توزیع‌شده.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Delivery</div>

# Out-of-Order Delivery Is a Protocol Problem

<div class="sc-lead">Lamport timestamps describe order. They do not force the network to obey it.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <text x="120" y="36" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Sender</text>
    <line x1="40" y1="90" x2="280" y2="90" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="90" cy="90" r="18" fill="#5eead4" />
    <text x="90" y="95" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">M1</text>
    <circle cx="200" cy="90" r="18" fill="#5eead4" />
    <text x="200" y="95" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">M2</text>
    <text x="145" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">send M1, then M2</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="220" :y1="110" :x2="620" :y2="175" color="#a78bfa" :width="2.2" label="M2 first" :ly="-12" labelColor="#ddd6fe" :labelSize="12" />
    <ScArrow :x1="110" :y1="110" :x2="760" :y2="175" color="#2a3f5c" :width="2" dashed />
    <text x="430" y="155" fill="#93a6bd" style="font-size:12px">M1 later</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="740" y="36" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Receiver</text>
    <line x1="560" y1="200" x2="880" y2="200" stroke="#2a3f5c" stroke-width="2.5" />
    <circle cx="650" cy="200" r="18" fill="#f4c14a" />
    <text x="650" y="205" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">M2</text>
    <circle cx="800" cy="200" r="18" fill="#f4c14a" />
    <text x="800" y="205" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">M1</text>
    <text x="725" y="240" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">network may reorder</text>
  </g>
</svg>

<div class="sc-chip gold sc-in mt-2" style="--d:.44s; white-space:normal">Ordered delivery must be provided separately</div>

<!--
<div dir="rtl" lang="fa">

مثال تحویل پیام در منبع روشن است: فرستنده اول ⁨M1⁩ را می‌فرستد، بعد ⁨M2⁩ را. شبکه ممکن است ⁨M2⁩ را زودتر برساند.

برچسب‌های لمپورت اطلاعات ترتیبی را توصیف می‌کنند، ولی شبکه را مجبور نمی‌کنند پیام‌ها را به همان ترتیب تحویل دهد. اگر تحویل مرتب لازم است، پروتکل باید جداگانه آن را فراهم کند—مثلاً با بافر کردن، تلاش مجدد، حذف تکراری، یا حمل‌ونقلی که ضمانت مورد نیاز را دارد. منبع این تدبیرها را به‌عنوان گزینه‌های ممکن می‌آورد؛ آن‌ها را معادل کامل یا مشخصات نهایی معرفی نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Impl I
---

<div class="sc-kicker">Implementation</div>

# Implementation: Concurrency and Process Identity

<div class="sc-lead">Protect the shared counter. Keep process IDs unique and stable while comparisons matter.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Thread-safe counter updates</div>
    <div class="sc-card-sub" style="margin-top:0.45rem; line-height:1.35">Use a lock, atomic operation, or safe concurrency primitive</div>
    <svg viewBox="0 0 400 130" class="sc-svg mt-3">
      <rect x="140" y="20" width="120" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="200" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">counter</text>
      <circle cx="80" cy="110" r="14" fill="#a5b4fc" />
      <text x="80" y="115" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">T1</text>
      <circle cx="320" cy="110" r="14" fill="#a5b4fc" />
      <text x="320" y="115" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">T2</text>
      <ScArrow :x1="95" :y1="100" :x2="160" :y2="70" color="#5eead4" :width="2" />
      <ScArrow :x1="305" :y1="100" :x2="240" :y2="70" color="#5eead4" :width="2" />
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Stable, unique process IDs</div>
    <div class="sc-card-sub" style="margin-top:0.45rem; line-height:1.35">Consider restart number, epoch, or membership version</div>
    <svg viewBox="0 0 400 130" class="sc-svg mt-3">
      <rect x="60" y="35" width="280" height="60" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
      <text x="200" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">pid · restart / epoch / membership</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در پیاده‌سازی، اگر چند نخ هم‌زمان شمارنده را به‌روز کنند، باید به‌روزرسانی‌ها سریالی شوند—با قفل، عملیات اتمی، یا یک سازه‌ی امن هم‌زمانی. وگرنه ممکن است جایی که انتظار توالی محلی دارید، برچسب تکراری بسازید.

شناسه‌ی فرایند برای شکستن تساوی باید تا وقتی رویدادها ممکن است مقایسه شوند یکتا و پایدار بماند. احتیاط راه‌اندازی مجدد در منبع مهم است: اگر شناسه را دوباره استفاده کنید در حالی که پیام‌های قدیمی هنوز در راه باشند، خطرناک است. شماره‌ی راه‌اندازی مجدد، ⁨epoch⁩، یا نسخه‌ی عضویت می‌تواند نمونه‌ی جدید را از نمونه‌ی قبلی جدا کند.

</div>
-->

---
layout: default
class: sc
section: Impl II
---

<div class="sc-kicker">Implementation</div>

# Implementation: Restarts and Counter Size

<div class="sc-lead">Delayed messages survive crashes. Choose restart and overflow policy on purpose.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fda4af; line-height:1.3">If old messages survive restart, do not blindly reset to 0</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.35">Persist the counter or include a restart epoch / membership version</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-3">
      <rect x="30" y="20" width="140" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
      <text x="100" y="50" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">old instance</text>
      <rect x="230" y="20" width="140" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="300" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">new instance</text>
      <ScArrow :x1="100" :y1="80" :x2="280" :y2="80" color="#a78bfa" :width="2.2" label="in-flight msg" :ly="-14" labelColor="#ddd6fe" :labelSize="12" />
    </svg>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.08rem; color:#fde68a; line-height:1.3">Choose counter size and overflow policy deliberately</div>
    <div class="sc-card-sub" style="margin-top:0.5rem; line-height:1.35">A 64-bit unsigned counter is enough for most production systems</div>
    <div class="sc-chip gold mt-4" style="white-space:normal; line-height:1.35">At 1M events/sec · hundreds of thousands of years to wrap</div>
    <div class="sc-card-sub" style="margin-top:0.7rem">Overflow is still a correctness issue—define a policy</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

استراتژی درست برای راه‌اندازی مجدد به عضویت، کرش، و پیام‌های تأخیری بستگی دارد. اگر پیام قدیمی بعد از ری‌استارت زنده بماند، کورکورانه صفر کردن شمارنده خطرناک است. یا شمارنده را پایدار کنید، یا ⁨epoch⁩ / نسخه‌ی عضویت را در هویت وارد کنید.

منبع می‌گوید شمارنده‌ی بدون علامت ۶۴ بیتی برای بیشتر سیستم‌های تولید کافی است؛ با یک میلیون رویداد در ثانیه، صدها هزار سال طول می‌کشد تا بپیچد. با این حال سرریز همچنان مسئله‌ی صحت است و باید سیاست عمدی داشته باشد. ما تخمین عددی دیگری اضافه نمی‌کنیم؛ همان بیان منبع کافی است.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Lamport Timestamps vs. Vector Clocks

<div class="sc-lead">Same causal-order preservation · different power to prove and detect.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Lamport</div>
    <div style="margin-top:0.7rem; display:flex; flex-direction:column; gap:0.45rem">
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Causal order preserved?</span> · Yes</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Metadata proves A → B?</span> · No</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Detect concurrency?</span> · No</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Metadata per event</span> · One counter</div>
      <div class="sc-chip teal" style="margin-top:0.25rem; white-space:normal">Best fit: compact ordering</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Vector clocks</div>
    <div style="margin-top:0.7rem; display:flex; flex-direction:column; gap:0.45rem">
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Causal order preserved?</span> · Yes</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Metadata proves A → B?</span> · Yes, when comparison says so</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Detect concurrency?</span> · Yes</div>
      <div style="font-size:0.98rem; color:#eaf0f8"><span style="color:#93a6bd">Metadata per event</span> · One counter per participant</div>
      <div class="sc-chip gold" style="margin-top:0.25rem; white-space:normal">Best fit: conflict detection · causal comparison</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هر دو ترتیب علّی را حفظ می‌کنند، ولی قدرت اثبات و تشخیصشان فرق دارد. لمپورت فراداده‌ی فشرده‌ی ترتیب است؛ از روی مقایسه نمی‌تواند ثابت کند ⁨A → B⁩، و هم‌زمانی را تشخیص نمی‌دهد.

ساعت برداری اطلاعات بیشتری حمل می‌کند—یک شمارنده برای هر شرکت‌کننده. وقتی مقایسه‌ی بردار بگوید، می‌تواند علیت را نشان دهد و هم‌زمانی را تشخیص دهد. بنابراین برای تشخیص تعارض و مقایسه‌ی علّی مناسب‌تر است. هزینه: فراداده‌ی بیشتر. انتخاب بین فشردگی و قدرت تشخیص است.

</div>
-->

---
layout: default
class: sc
section: Mistakes
---

<div class="sc-kicker">Pitfalls</div>

# Common Mistakes

<div class="sc-lead">Do not read more into the timestamp than it contains.</div>

<div style="display:flex; flex-direction:column; gap:0.65rem; margin-top:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 1rem">
    <div style="display:flex; gap:0.9rem; align-items:center">
      <div style="flex:1.2; color:#fda4af; font-size:1.02rem; line-height:1.35">“Smaller timestamp ⇒ happened-before?”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1.02rem; line-height:1.35">Not guaranteed</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.75rem 1rem; border-color: rgba(244,193,74,0.45)">
    <div style="display:flex; gap:0.9rem; align-items:center">
      <div style="flex:1.2; color:#fda4af; font-size:1.02rem; line-height:1.35">“Receive counter = received timestamp?”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1.02rem; line-height:1.35">No: advance to max(local, received) + 1</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 1rem">
    <div style="display:flex; gap:0.9rem; align-items:center">
      <div style="flex:1.2; color:#fda4af; font-size:1.02rem; line-height:1.35">“Use Lamport timestamps to detect conflicts?”</div>
      <div style="color:#6d829b; font-size:1.2rem">→</div>
      <div style="flex:1; color:#a7f3d0; font-size:1.02rem; line-height:1.35">They can choose a winner, but cannot detect concurrency</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اشتباه‌های رایج از زیاد خواندنِ معنا از روی برچسب می‌آیند. شرط ساعت یک‌طرفه است؛ برچسب کوچک‌تر ⁨happened-before⁩ را تضمین نمی‌کند.

در دریافت، شمارنده را برابر برچسب پیام نگذارید؛ باید به ⁨max(local, received) + 1⁩ جلو بروید. و برای تعارض: لمپورت می‌تواند در سبک آخرین‌نویسنده‌-برنده یک برنده انتخاب کند، ولی هم‌زمانی را تشخیص نمی‌دهد. اگر از دست رفتن نوشته‌ها مهم است، منبع می‌گوید به قاعده‌ی ادغام سطح اپلیکیشن یا فراداده‌ی علّی غنی‌تر نیاز دارید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# Practical Summary

<div class="sc-lead">Compact causal ordering—know the one-way guarantee and the concurrency gap.</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
  <div>
    <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:1rem; color:#eaf0f8">Local event: increment</div>
    </div>
    <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:1rem; color:#eaf0f8">Send: increment and attach</div>
    </div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:1rem; color:#99f6e4">Receive: max(local, received) + 1</div>
    </div>
    <div class="sc-card good sc-in" style="--d:.18s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#a7f3d0">A → B ⇒ L(A) &lt; L(B)</div>
    </div>
    <div class="sc-card bad sc-in" style="--d:.22s; padding:0.55rem 0.85rem; margin-bottom:0.4rem">
      <div style="font-size:0.98rem; color:#fecaca">Smaller timestamp does not prove causation</div>
    </div>
    <div class="sc-card sc-in" style="--d:.26s; padding:0.55rem 0.85rem; margin-bottom:0.4rem; border-color: rgba(244,193,74,0.4)">
      <div style="font-size:0.98rem; color:#fde68a">Add a stable process ID for deterministic total order</div>
    </div>
    <div class="sc-card sc-in" style="--d:.3s; padding:0.55rem 0.85rem; border-color: rgba(167,139,250,0.4)">
      <div style="font-size:0.98rem; color:#ddd6fe">Use vector clocks when concurrency must be detected</div>
    </div>
  </div>
  <svg viewBox="0 0 420 320" class="sc-svg sc-in" style="--d:.2s">
    <text x="210" y="28" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">causal chain</text>
    <circle cx="80" cy="80" r="16" fill="#5eead4" />
    <text x="80" y="85" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">A</text>
    <circle cx="210" cy="80" r="16" fill="#5eead4" />
    <text x="210" y="85" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">B</text>
    <circle cx="340" cy="80" r="16" fill="#f4c14a" />
    <text x="340" y="85" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">E</text>
    <ScArrow :x1="98" :y1="80" :x2="192" :y2="80" color="#34d399" :width="2.3" />
    <ScArrow :x1="228" :y1="80" :x2="322" :y2="80" color="#34d399" :width="2.3" />
    <text x="210" y="160" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">concurrent pair</text>
    <circle cx="140" cy="220" r="16" fill="#5eead4" />
    <text x="140" y="225" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">C</text>
    <text x="140" y="255" text-anchor="middle" fill="#99f6e4" style="font-size:12px">3</text>
    <circle cx="280" cy="220" r="16" fill="#f4c14a" />
    <text x="280" y="225" text-anchor="middle" fill="#0a141f" style="font-size:12px" font-weight="800">D</text>
    <text x="280" y="255" text-anchor="middle" fill="#fde68a" style="font-size:12px">1</text>
    <path d="M160 220 H260" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="5 4" fill="none" />
    <text x="210" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no causal path</text>
  </svg>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی عملی: سه قاعده را به خاطر بسپارید—رویداد محلی زیاد می‌کند؛ ارسال زیاد می‌کند و الصاق می‌کند؛ دریافت ⁨max(local, received) + 1⁩ است. تضمین یک‌طرفه: ⁨A → B ⇒ L(A) < L(B)⁩؛ برچسب کوچک‌تر علیت را ثابت نمی‌کند.

برای ترتیب کامل قطعی، شناسه‌ی پایدار فرایند را اضافه کنید. وقتی تشخیص هم‌زمانی لازم است، به ⁨vector clocks⁩ یا استراتژی صریح اپلیکیشن بروید. لمپورت برای فراداده‌ی فشرده‌ی ترتیب علّی عالی است؛ برای شناسایی یا حل به‌روزرسانی‌های هم‌زمان کافی نیست. از همراهی‌تان ممنونم. موفق باشید.

</div>
-->
