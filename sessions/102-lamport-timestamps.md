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

سلام، خوش اومدید به جلسه‌ی صد و دوم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Lamport Timestamps⁩ تو سیستم‌های توزیع‌شده.

ببینید، وقتی چند تا ماشین دارن رویداد تولید می‌کنن، ساعت فیزیکی‌شون لزوماً یکی نیست. ممکنه اختلاف داشته باشن، یا اصلاً با هم sync نباشن. سؤال ساده‌ست: بدون یه ساعت دیواری مشترک، چطور برای رویدادها ترتیب بذاریم؟

جواب لمپورت اینه: به‌جای زمان فیزیکی، هر ⁨process⁩ یه شمارنده‌ی منطقی نگه می‌داره. پیام‌ها هم این شمارنده رو با خودشون می‌برن. تضمینش یه طرفه‌ست. اگه رویداد ⁨A⁩ بتونه علت رویداد ⁨B⁩ باشه، یعنی ⁨A⁩ بتونه روی ⁨B⁩ اثر بذاره، اون‌وقت ⁨L(A) < L(B)⁩. تو این جلسه قواعد الگوریتم، یه مثال کامل، محدودیت‌ها، و کاربردهای عملی رو با هم می‌بینیم.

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

برچسب لمپورت واحد زمانی فیزیکی نداره. نه ثانیه‌ست، نه میلی‌ثانیه. فقط می‌گه این رویداد، طبق قواعد شمارنده، کجای ترتیب منطقی نشسته.

یه نکته‌ی مهم رو همین اول بگم، چون بعداً خیلی به کار میاد. برچسب کوچک‌تر لزوماً یعنی علیت نیست. ممکنه ⁨A⁩ واقعاً روی ⁨B⁩ اثر گذاشته باشه. ممکنه هم دو تا رویداد روی ⁨process⁩های مختلف مستقل باشن و فقط شمارنده‌ها این عددها رو ساخته باشن. یه کم جلوتر همین محدودیت رو با مثال دقیق می‌بینیم.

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

الگوریتم سه تا قاعده داره. معمولاً شمارنده از صفر شروع می‌شه.

قبل از یه رویداد محلی، شمارنده‌ی محلی یکی می‌ره بالا. قبل از ارسال پیام هم دوباره یکی زیاد می‌شه، و همون مقدار جدید می‌ره روی پیام. وقتی پیام با برچسب ⁨t⁩ می‌رسه، شمارنده می‌شه ⁨max(local, t) + 1⁩. یعنی بیشینه‌ی مقدار فعلی محلی و برچسب دریافتی، به‌علاوه‌ی یک.

همین سه تا قاعده کل منطق لمپورت رو می‌سازن. تو منبع یه جای خالی برای پیاده‌سازی کد هست. ما اون رو حدس نمی‌زنیم. کافیه همین قواعد رو درست بفهمید و تو مثال بعدی اعمالشون کنید.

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

چرا دریافت از ⁨max⁩ و بعد ⁨+1⁩ استفاده می‌کنه؟ چون رویداد دریافت باید از دو تا چیز جلوتر باشه.

اول، دریافت بعد از ارسال همون پیامه. پس برچسب دریافت باید از برچسبی که پیام با خودش آورده بزرگ‌تر باشه. دوم، دریافت بعد از رویدادهای محلی‌ایه که گیرنده تا اون لحظه می‌شناسه. پس باید از شمارنده‌ی فعلی محلی هم بزرگ‌تر باشه.

اگه فقط مقدار دریافتی رو کپی کنید و جلو نرید، ممکنه دریافت هم‌تراز یا حتی عقب‌تر از ارسال دیده بشه. اگه ⁨max⁩ نگیرید و فقط محلی رو زیاد کنید، ممکنه از برچسب پیام عقب بمونید. ترکیب ⁨max(local, received) + 1⁩ هر دو تا الزام رو با هم پوشش می‌ده.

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

بذارید مثال دو تا ⁨process⁩ رو به ترتیب واقعی رویدادها روی هر کدوم مرور کنیم. هر دو از صفر شروع می‌کنن.

روی ⁨P1⁩، رویداد محلی ⁨A⁩ شمارنده رو می‌رسونه به یک. ارسال ⁨m1⁩ شمارنده رو می‌رسونه به دو، و پیام برچسب دو رو با خودش می‌بره. رویداد محلی ⁨C⁩ شمارنده رو می‌بره روی سه.

روی ⁨P2⁩، رویداد محلی ⁨D⁩ مقدار یک می‌گیره. بعد ⁨m1⁩ با ⁨t=2⁩ می‌رسه. ⁨E⁩ می‌شه ⁨max(1, 2) + 1 = 3⁩. ارسال ⁨m2⁩ شمارنده رو می‌رسونه به چهار، و پیام چهار رو حمل می‌کنه.

برمی‌گردیم ⁨P1⁩. بعد از ⁨C⁩ شمارنده سه است. دریافت ⁨m2⁩ با ⁨t=4⁩ رویداد ⁨F⁩ رو می‌رسونه به ⁨max(3, 4) + 1 = 5⁩. حواستون باشه ⁨C⁩ و ⁨E⁩ هر دو برچسب سه دارن. این مجازه، چون برچسب‌های لمپورت لزوماً یکتا نیستن.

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

همین مثال رو روی اون دو تا رویداد هم‌برچسب نگه می‌داریم. ⁨C⁩ روی ⁨P1⁩ و ⁨E⁩ روی ⁨P2⁩ هر دو مقدار سه دارن، ولی دو تا رویداد متفاوت‌ان.

هر ⁨process⁩ شمارنده‌ی خودش رو نگه می‌داره. پس این‌که عددها بین ⁨process⁩ها به هم بخورن طبیعیه. برچسب لمپورت شناسه‌ی یکتای سراسری نیست. اگه بعداً به یه ترتیب قطعی سراسری نیاز داشتید، باید چیز دیگه‌ای، مثل شناسه‌ی پایدار ⁨process⁩، اضافه کنید تا تساوی رو بشکنه. فعلاً همین رو یادتون باشه. تساوی مجازه، و معنیش این نیست که دو تا رویداد یکی‌ان.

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

شرط ساعت اینه. اگه ⁨A → B⁩ باشه، اون‌وقت ⁨L(A) < L(B)⁩. یعنی علیت هیچ‌وقت برعکس نمی‌شه.

منظور از ⁨A → B⁩ اینه که ⁨A⁩ می‌تونسته روی ⁨B⁩ اثر گذاشته باشه. منبع سه تا استدلال میاره. اول، ترتیب محلی روی یه ⁨process⁩ شمارنده رو زیاد می‌کنه، پس رویدادهای بعدی برچسب بزرگ‌تری می‌گیرن. دوم، قاعده‌ی دریافت، دریافت متناظر رو بعد از ارسال می‌ذاره. سوم، ترایایی این ترتیب صعودی رو روی زنجیره‌ی علّی حفظ می‌کنه. خلاصه اینکه تو طول مسیر علت و معلول، برچسب‌ها اکیداً زیاد می‌شن.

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

تضمین فقط یه طرفه‌ست. از علیت می‌رسیم به برچسب کوچک‌تر. از برچسب کوچک‌تر لزوماً به علیت نمی‌رسیم.

تو مثال قبلی، ⁨D⁩ روی ⁨P2⁩ برچسب یک داره و ⁨C⁩ روی ⁨P1⁩ برچسب سه. ⁨L(D) < L(C)⁩ هست، ولی ⁨D⁩ و ⁨C⁩ هم‌زمان‌ان. هیچ مسیر علّی شناخته‌شده‌ای بینشون نیست. این برای ⁨replica⁩ها مهمه. فقط با برچسب لمپورت نمی‌فهمید یه ⁨update⁩، ⁨update⁩ دیگه رو دیده یا نه. عدد کوچک‌تر به‌تنهایی داستان علیت رو تموم نمی‌کنه.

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

ترتیب علّی یه ترتیب جزئیه. بعضی رویدادها رو نمی‌شه با هم مقایسه کرد، چون هم‌زمان‌ان. برای ساختن یه ترتیب کامل و قطعی، می‌تونید یه شناسه‌ی پایدار و یکتا برای ⁨process⁩، مثل شناسه‌ی ⁨node⁩، ⁨replica⁩، یا ⁨member⁩، به برچسب اضافه کنید و تساوی‌ها رو بشکنید.

این کار یه توالی سازگار می‌سازه که همه می‌تونن یکسان حسابش کنن. ولی یه واقعیت علّی جدید نمی‌سازه. شکستن تساوی ممکنه برای رویدادهای هم‌زمان یه ترتیبی انتخاب کنه که فقط قرارداد سیستمه، نه این‌که یکی باعث اون یکی شده. ترتیب سازگار رو با علیت یکی نگیر.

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

یکی از کاربردهای کلاسیک، الگوریتم ⁨mutual exclusion⁩ لمپورتِ. درخواست‌ها با جفت ⁨(timestamp, process_id)⁩ مرتب می‌شن. خودِ برچسب قفل رو نمی‌ده.

دو تا چک مهم هست. چک سر صف می‌گه درخواست من تو صف شناخته‌شده زودترینه. چک دیگه می‌گه از هر ⁨process⁩ دیگه، بعد از درخواست خودم، پیامی با برچسب بالاتر شنیده‌م. پس درخواست قدیمی‌تری که هنوز تو شبکه قایم باشه نباید مونده باشه.

منبع کانال‌های ⁨FIFO⁩ رو فرض می‌کنه. وقتی از یه ⁨process⁩ پیام تازه‌تری رسید، پیام قدیمی‌تر همون ⁨process⁩ باید قبلاً رسیده باشه. جزئیات کامل پیام‌های پروتکل رو اینجا از خودمون درنمیاریم. ایده‌ی کلیدی همین ترکیبِ ترتیب و شنیدن از همه‌ست.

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

چند تا نقش مفید دیگه هم تو منبع اومده. تو ترتیب قطعی، مثلاً یه ⁨scheduler⁩ می‌تونه همیشه کمینه‌ی ⁨(timestamp, process_id)⁩ رو اول انتخاب کنه. همه همون انتخاب معتبر رو اعمال می‌کنن. این یه قاعده‌ی پایداره، نه ترتیب واقعی دنیا.

ایده‌ی مشترک تو ⁨epoch⁩، ⁨term⁩، ⁨generation⁩ و ⁨ballot⁩ اینه. عددها رو به جلو می‌رن، و اقدام کهنه رد می‌شه. همه‌ی اینا لزوماً ساعت لمپورت نیستن. پروتکل باید معنی‌شون رو تعریف کنه، و این‌که کی اجازه داره عدد رو جلو ببره.

برچسب منطقی می‌تونه تو ⁨distributed tracing⁩ به استدلال علّی کمک کنه. ولی جای برچسب ⁨wall clock⁩ رو برای زمان واقعی، ⁨latency⁩، نگه‌داری ⁨log⁩، و ⁨audit⁩ نمی‌گیره. ⁨operator⁩ها همچنان به زمان فیزیکی نیاز دارن.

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

محدودیت‌ها رو دقیق بگیم. از روی مقدار برچسب به‌تنهایی نمی‌تونید علیت رو از هم‌زمانی جدا کنید. برچسب لمپورت زمان دنیای واقعی نیست. پیام رو تحویل نمی‌ده، و ⁨FIFO⁩ یا ⁨exactly-once delivery⁩ رو هم تضمین نمی‌کنه.

⁨consensus⁩ هم نیست. پروتکل‌های توافق با ⁨failure⁩، عوض شدن ⁨leader⁩، ⁨quorum⁩، ⁨commit⁩، و ⁨recovery⁩ سروکار دارن. ممکنه عددهایی شبیه لمپورت داخل اون پروتکل‌ها ببینید، ولی خودِ یه عدد پروتکل توافق نیست. برچسب منطقی ابزار ترتیبه، نه جعبه‌ابزار کامل سیستم توزیع‌شده.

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

مثال تحویل پیام تو منبع روشنه. فرستنده اول ⁨M1⁩ رو می‌فرسته، بعد ⁨M2⁩ رو. شبکه ممکنه ⁨M2⁩ رو زودتر برسونه.

برچسب‌های لمپورت اطلاعات ترتیب رو توصیف می‌کنن، ولی شبکه رو مجبور نمی‌کنن پیام‌ها رو به همون ترتیب تحویل بده. اگه تحویل مرتب لازم دارید، پروتکل باید جداگانه اون رو فراهم کنه. مثلاً با ⁨buffer⁩ کردن، ⁨retry⁩، حذف ⁨duplicate⁩، یا یه ⁨transport⁩ که ضمانت مورد نیاز رو داره. منبع این تدبیرها رو به‌عنوان گزینه‌های ممکن میاره. ما اونا رو معادل کامل یا ⁨spec⁩ نهایی معرفی نمی‌کنیم.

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

تو پیاده‌سازی، اگه چند تا ⁨thread⁩ هم‌زمان شمارنده رو ⁨update⁩ کنن، باید این ⁨update⁩ها یکی‌یکی و پشت سر هم انجام بشن. با ⁨lock⁩، عملیات ⁨atomic⁩، یا یه سازه‌ی امن ⁨concurrency⁩. وگرنه ممکنه جایی که انتظار ترتیب محلی دارید، برچسب تکراری بسازید.

شناسه‌ی ⁨process⁩ برای شکستن تساوی باید تا وقتی رویدادها ممکنه با هم مقایسه بشن، یکتا و پایدار بمونه. احتیاط ⁨restart⁩ تو منبع مهمه. اگه شناسه رو دوباره استفاده کنید در حالی که پیام‌های قدیمی هنوز تو راهن، خطرناکه. شماره‌ی ⁨restart⁩، ⁨epoch⁩، یا ⁨membership version⁩ می‌تونه نمونه‌ی جدید رو از نمونه‌ی قبلی جدا کنه.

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

استراتژی درست برای ⁨restart⁩ به ⁨membership⁩، ⁨crash⁩، و پیام‌های تأخیری بستگی داره. اگه پیام قدیمی بعد از ⁨restart⁩ هنوز زنده باشه، کورکورانه صفر کردن شمارنده خطرناکه. یا شمارنده رو ⁨persist⁩ کنید، یا ⁨epoch⁩ و ⁨membership version⁩ رو بذارید داخل هویت.

منبع می‌گه شمارنده‌ی ⁨unsigned⁩ شصت و چهار بیتی برای بیشتر سیستم‌های ⁨production⁩ کافیه. با یک میلیون رویداد در ثانیه، صدها هزار سال طول می‌کشه تا ⁨wrap⁩ بشه. با این حال ⁨overflow⁩ هنوز یه مسئله‌ی ⁨correctness⁩ هست و باید براش یه سیاست عمدی داشته باشید. ما تخمین عددی دیگه‌ای اضافه نمی‌کنیم. همون حرف منبع کافیه.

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

هر دو ترتیب علّی رو حفظ می‌کنن، ولی قدرت اثبات و تشخیصشون فرق داره. لمپورت ⁨metadata⁩ فشرده‌ی ترتیبه. از روی مقایسه نمی‌تونه ثابت کنه ⁨A → B⁩، و ⁨concurrency⁩ رو هم تشخیص نمی‌ده.

⁨vector clocks⁩ اطلاعات بیشتری حمل می‌کنن. یه شمارنده برای هر ⁨participant⁩. وقتی مقایسه‌ی بردار این رو بگه، می‌تونه علیت رو نشون بده و ⁨concurrency⁩ رو تشخیص بده. پس برای ⁨conflict detection⁩ و مقایسه‌ی علّی مناسب‌تره. هزینهش ⁨metadata⁩ بیشتره. انتخاب بین فشردگی و قدرت تشخیصه.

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

اشتباه‌های رایج وقتی پیش میان که از روی برچسب بیشتر از چیزی که توش هست بخونید. شرط ساعت یه طرفه‌ست. برچسب کوچک‌تر ⁨happened-before⁩ رو تضمین نمی‌کنه.

موقع ⁨receive⁩، شمارنده رو برابر برچسب پیام نذارید. باید برید جلو تا ⁨max(local, received) + 1⁩. و برای ⁨conflict⁩، لمپورت می‌تونه تو سبک ⁨last-writer-wins⁩ یه برنده انتخاب کنه، ولی ⁨concurrency⁩ رو تشخیص نمی‌ده. اگه از دست رفتن ⁨write⁩ها مهمه، منبع می‌گه به یه ⁨merge rule⁩ در سطح ⁨application⁩، یا ⁨metadata⁩ علّی غنی‌تر، نیاز دارید.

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

جمع‌بندی عملی. سه تا قاعده رو یادتون باشه. رویداد محلی شمارنده رو زیاد می‌کنه. ارسال زیاد می‌کنه و همون مقدار رو می‌چسبونه به پیام. دریافت می‌شه ⁨max(local, received) + 1⁩. تضمین یه طرفه‌ست: ⁨A → B ⇒ L(A) < L(B)⁩. برچسب کوچک‌تر علیت رو ثابت نمی‌کنه.

برای ترتیب کامل و قطعی، شناسه‌ی پایدار ⁨process⁩ رو اضافه کنید. وقتی تشخیص هم‌زمانی لازمه، برید سراغ ⁨vector clocks⁩ یا یه استراتژی صریح تو ⁨application⁩. لمپورت برای ⁨metadata⁩ فشرده‌ی ترتیب علّی عالیه. برای پیدا کردن یا حل ⁨update⁩های هم‌زمان کافی نیست. مرسی که همراه بودید.

</div>
-->
