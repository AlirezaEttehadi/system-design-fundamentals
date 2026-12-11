---
theme: default
title: What Is System Design?
info: |
  What Is System Design? — Session 001.
  A Persian-narrated YouTube lesson introducing system design through a photo-sharing app.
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
duration: 14min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: What Is System Design?
  ogDescription: Turning requirements into systems that work together
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 54%">
<div class="sc-kicker">Session 001 · System Design Foundations</div>
<h1 style="font-size: 3.6rem; line-height: 1.02">What Is System Design?</h1>
<div class="mt-4 text-xl muted leading-snug">Turning requirements into systems that work together</div>
<div class="mt-6 text-sm" style="color: #7dd3fc">
A photo-sharing app, from one server to a growing system
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 430 330" class="sc-svg">
<g class="sc-in" style="--d:.1s">
  <!-- Photo-sharing app thumbnail card -->
  <rect x="14" y="98" width="104" height="134" rx="16" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" stroke-width="2" />
  <rect x="26" y="114" width="80" height="62" rx="8" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.5" />
  <circle cx="46" cy="133" r="6" fill="#f4c14a" />
  <path d="M32 170 L54 146 L70 162 L82 150 L100 170 Z" fill="rgba(94,234,212,0.45)" stroke="#5eead4" stroke-width="1.5" stroke-linejoin="round" />
  <rect x="26" y="186" width="54" height="7" rx="3.5" fill="#93a6bd" fill-opacity="0.55" />
  <rect x="26" y="200" width="72" height="7" rx="3.5" fill="#93a6bd" fill-opacity="0.3" />
  <text x="66" y="254" text-anchor="middle" style="font-size:14px" font-weight="600" fill="#eaf0f8">Photo App</text>
</g>
<g class="sc-in" style="--d:.25s">
  <ScArrow :x1="120" :y1="165" :x2="190" :y2="165" :gap1="4" :gap2="28" color="#7dd3fc" flow />
  <ScGlyph kind="lb" :x="194" :y="165" :scale="0.82" label="LB" :labelSize="14" />
</g>
<g class="sc-in" style="--d:.4s">
  <ScArrow :x1="194" :y1="165" :x2="286" :y2="105" :gap="28" color="#5eead4" />
  <ScArrow :x1="194" :y1="165" :x2="286" :y2="225" :gap="28" color="#5eead4" />
  <ScGlyph kind="app" :x="286" :y="105" :scale="0.8" label="App" :labelSize="14" />
  <ScGlyph kind="app" :x="286" :y="225" :scale="0.8" label="App" :labelSize="14" />
</g>
<g class="sc-in" style="--d:.55s">
  <ScArrow :x1="286" :y1="105" :x2="386" :y2="52" :gap="26" color="#475a73" />
  <ScArrow :x1="286" :y1="105" :x2="386" :y2="132" :gap="26" color="#475a73" />
  <ScArrow :x1="286" :y1="225" :x2="386" :y2="212" :gap="26" color="#475a73" />
  <ScArrow :x1="286" :y1="225" :x2="386" :y2="290" :gap="26" color="#475a73" />
  <ScGlyph kind="cache" :x="386" :y="52" :scale="0.72" label="Cache" :labelSize="13" />
  <ScGlyph kind="db" :x="386" :y="132" :scale="0.72" label="DB" :labelSize="13" />
  <ScGlyph kind="storage" :x="386" :y="212" :scale="0.72" label="Storage" :labelSize="13" />
  <ScGlyph kind="queue" :x="386" :y="290" :scale="0.72" label="Queue" :labelSize="13" />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی اول این دوره. توی این ویدیو می‌خوایم به یک سؤال خیلی بنیادی جواب بدیم: اصلاً System Design یعنی چی؟

خیلی وقت‌ها این اصطلاح رو توی مصاحبه‌های شغلی یا جلسات فنی می‌شنویم، اما دقیقاً چطور باید بهش نگاه کنیم؟ توی این درس قراره بفهمیم System Design چه معنایی داره، چرا هم در مهندسی نرم‌افزار واقعی و هم در مصاحبه‌ها اهمیت داره، و چطور باید درباره‌ش فکر و استدلال کنیم.

برای اینکه همه چیز ملموس باشه و در حد تئوری باقی نمونه، در طول کل این ویدیو یک مثال ثابت رو دنبال می‌کنیم: یک اپلیکیشن اشتراک‌گذاری عکس یا photo-sharing app. از جایی شروع می‌کنیم که کل این اپلیکیشن فقط روی یک سرور اجرا می‌شه، و قدم‌به‌قدم می‌بینیم چطور با رشد کاربران و نیازها، به یک سیستم بزرگ‌تر با اجزای مختلف تبدیل می‌شه.

بیایید از همین داستان شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">The Problem</div>

# One App, Two Very Different Scales

<div class="sc-lead"><b>“A few thousand users”</b> → <b>“10 million daily users”</b></div>

<svg viewBox="0 0 880 268" class="sc-svg mt-1">
  <!-- Before: Single server -->
  <rect x="12" y="10" width="356" height="248" rx="18" fill="rgba(16,27,43,0.85)" stroke="#2a3f5c" stroke-width="1.8" />
  <text x="34" y="40" style="font-size:15px" font-weight="700" fill="#7dd3fc">A FEW THOUSAND USERS</text>
  <ScGlyph kind="user" :x="76" :y="140" :scale="0.9" label="Users" :labelSize="15" />
  <ScArrow :x1="76" :y1="140" :x2="190" :y2="140" :gap1="36" :gap2="14" color="#7dd3fc" flow />
  <rect x="184" y="68" width="160" height="146" rx="14" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
  <text x="264" y="94" text-anchor="middle" style="font-size:16px" font-weight="700" fill="#eaf0f8">Single Server</text>
  <rect x="202" y="108" width="124" height="26" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.2" />
  <text x="264" y="126" text-anchor="middle" style="font-size:14px" font-weight="600" fill="#a5b4fc">App code</text>
  <rect x="202" y="142" width="124" height="26" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.2" />
  <text x="264" y="160" text-anchor="middle" style="font-size:14px" font-weight="600" fill="#f4c14a">Database</text>
  <rect x="202" y="176" width="124" height="26" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.2" />
  <text x="264" y="194" text-anchor="middle" style="font-size:14px" font-weight="600" fill="#fb923c">Photos</text>

  <!-- Transition arrow -->
  <g v-click="1">
    <ScArrow :x1="380" :y1="140" :x2="436" :y2="140" color="#f4c14a" :width="3.2" />
  </g>

  <!-- After: 10M daily users -->
  <g v-click="1">
    <rect x="448" y="10" width="420" height="248" rx="18" fill="rgba(248,113,113,0.06)" stroke="rgba(248,113,113,0.45)" stroke-width="1.8" />
    <text x="470" y="40" style="font-size:15px" font-weight="700" fill="#fb7185">10 MILLION DAILY USERS</text>
    <text x="470" y="62" style="font-size:13.5px" fill="#93a6bd">Growing needs that a single server cannot solve alone:</text>
    <rect x="470" y="78" width="182" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#fb923c" stroke-width="1.5" />
    <text x="488" y="106" style="font-size:17px" font-weight="700" fill="#fb923c">Storage</text>
    <text x="488" y="130" style="font-size:13px" fill="#d5e0ee">Photos fill one machine</text>
    <rect x="666" y="78" width="182" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#f87171" stroke-width="1.5" />
    <text x="684" y="106" style="font-size:17px" font-weight="700" fill="#f87171">Failures</text>
    <text x="684" y="130" style="font-size:13px" fill="#d5e0ee">One crash stops everyone</text>
    <rect x="470" y="166" width="182" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="1.5" />
    <text x="488" y="194" style="font-size:17px" font-weight="700" fill="#5eead4">Distance</text>
    <text x="488" y="218" style="font-size:13px" fill="#d5e0ee">Far users wait on photos</text>
    <rect x="666" y="166" width="182" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="1.5" />
    <text x="684" y="194" style="font-size:17px" font-weight="700" fill="#f4c14a">Traffic spikes</text>
    <text x="684" y="218" style="font-size:13px" fill="#d5e0ee">Bursts overwhelm one server</text>
  </g>
</svg>

<div v-click="2" class="panel-gold mt-2 text-center" style="border-radius: 12px; padding: 0.65rem 1rem">
  <span class="font-semibold text-base" style="color: #fde68a">None of these is fixed by changing a function or improving a loop — they are whole-system problems.</span>
</div>

<!--
<div dir="rtl">

تصور کنید همین photo-sharing app رو تازه ساخته‌اید و فقط چند هزار کاربر داره. توی این مقیاس، خیلی ساده می‌تونید همه‌چیز رو روی یک سرور واحد بذارید: کد اپلیکیشن، دیتابیس، و خود فایل‌های عکس. همه چیز هم خیلی خوب و بدون دردسر کار می‌کنه.

اما حالا فرض کنید اپلیکیشن رشد کنه و به ده میلیون کاربر روزانه برسه. اینجا دقیقاً همون جاییه که چهار تا چالش بزرگ خودشون رو نشون می‌دن:

اول، بحث Storage یا ذخیره‌سازی عکس‌هاست؛ فایل‌های عکس خیلی سریع فضای یک ماشین رو پر می‌کنن. دوم، بحث Failures یا خرابی‌هاست؛ اگر همون یک سرور کرش کنه، کل اپلیکیشن برای همه از کار می‌افته. سوم، فاصله‌ی جغرافیایی کاربرهاست؛ کاربرهایی که از سرور دورن باید زمان زیادی برای لود شدن عکس‌ها صبر کنن. و چهارم، Traffic spikes یا جهش‌های ناگهانی ترافیکه که می‌تونه یک سرور تنها رو کاملاً از پا دربیاره.

نکته‌ی کلیدی اینجاست: هیچ‌کدوم از این چهار مشکل رو نمی‌شه با تغییر دادن یک تابع یا بهتر کردن یک حلقه حل کرد. این‌ها مسائلِ کلِ سیستم هستن.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What System Design Means

<div class="sc-lead">Designing how components work together to meet system requirements.</div>

<div class="flex items-center gap-6 mt-2">
<div style="flex: 0 0 43%" class="flex flex-col gap-2.5">
  <div class="sc-chip sc-step"><span class="n">1</span> Choose components</div>
  <div class="sc-chip sc-step"><span class="n">2</span> Define responsibilities</div>
  <div class="sc-chip sc-step"><span class="n">3</span> Connect components</div>
  <div class="sc-chip sc-step"><span class="n">4</span> Trace data flow</div>
  <div class="sc-chip sc-step gold"><span class="n">5</span> Meet system requirements</div>
</div>

<div style="flex: 1">
<svg viewBox="0 0 490 290" class="sc-svg">
  <rect x="8" y="8" width="474" height="274" rx="18" fill="rgba(16,27,43,0.75)" stroke="#2a3f5c" stroke-width="1.6" />
  <ScGlyph kind="user" :x="64" :y="145" :scale="0.82" label="Client" :labelSize="14" />
  <ScGlyph kind="lb" :x="174" :y="145" :scale="0.82" label="Router / LB" :labelSize="14" />
  <ScGlyph kind="app" :x="294" :y="145" :scale="0.82" label="App Server" :labelSize="14" />
  <ScGlyph kind="cache" :x="422" :y="64" :scale="0.72" label="Cache" :labelSize="13" />
  <ScGlyph kind="db" :x="422" :y="150" :scale="0.72" label="Database" :labelSize="13" />
  <ScGlyph kind="storage" :x="422" :y="236" :scale="0.72" label="Storage" :labelSize="13" />

  <ScArrow :x1="64" :y1="145" :x2="174" :y2="145" :gap="28" color="#7dd3fc" flow label="Request" :ly="-12" :labelSize="12" />
  <ScArrow :x1="174" :y1="145" :x2="294" :y2="145" :gap="28" color="#5eead4" flow label="Route" :ly="-12" :labelSize="12" />
  <ScArrow :x1="294" :y1="145" :x2="422" :y2="64" :gap="28" color="#fb7185" />
  <ScArrow :x1="294" :y1="145" :x2="422" :y2="150" :gap="28" color="#f4c14a" both />
  <ScArrow :x1="294" :y1="145" :x2="422" :y2="236" :gap="28" color="#fb923c" />
</svg>
</div>
</div>

<!--
<div dir="rtl">

پس دقیقاً System Design یعنی چی؟

System Design یعنی انتخاب کردن اجزای مختلف یک سیستم، مشخص کردن مسئولیت هر جزء، تعیین اینکه این اجزا چطور به هم وصل می‌شن و با هم ارتباط می‌گیرن، و دنبال کردن مسیر حرکت داده در کل سیستم؛ طوری که در نهایت نیازهای سیستم برآورده بشه.

وقتی کد می‌نویسیم، تمرکزمون روی نوشتن توابع، کلاس‌ها، ساختمان‌داده‌ها و الگوریتم‌هاست. اما در System Design یک پله عقب‌تر می‌ایستیم و به کل تصویر نگاه می‌کنیم.

توی این سطح از تصمیم‌گیری، باید به این فکر کنیم که وقتی ترافیک و حجم داده رشد می‌کنه، سیستم چه رفتاری نشون می‌ده، و مهم‌تر از اون، وقتی یکی از اجزا کند می‌شه یا از کار می‌افته، کل سیستم چطور دوام میاره.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Levels of Abstraction</div>

# Coding vs. Designing a System

<div class="sc-lead">System design does not replace coding — it operates at a broader level.</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card flex flex-col justify-between" style="min-height: 295px">
    <div>
      <div class="sc-kicker" style="color: #7dd3fc">Code Level</div>
      <div class="sc-card-title" style="font-size: 1.55rem">Writing code</div>
      <div class="flex flex-col gap-3 mt-5">
        <div class="panel" style="padding: 0.75rem 1rem">
          <div class="text-xs uppercase tracking-wider muted">Building units</div>
          <div class="text-lg font-semibold mt-1">Functions, classes, data structures</div>
        </div>
        <div class="panel" style="padding: 0.75rem 1rem">
          <div class="text-xs uppercase tracking-wider muted">Interactions</div>
          <div class="text-lg font-semibold mt-1">Function calls and return values</div>
        </div>
      </div>
    </div>
    <div class="panel mt-4" style="border-color: rgba(125,211,252,0.45); background: rgba(125,211,252,0.08); padding: 0.8rem 1rem">
      <div class="text-base font-semibold" style="color: #7dd3fc">“Is this algorithm correct and efficient?”</div>
    </div>
  </div>

  <div class="sc-card flex flex-col justify-between" style="min-height: 295px; border-color: rgba(244,193,74,0.45)">
    <div>
      <div class="sc-kicker">System Level</div>
      <div class="sc-card-title" style="font-size: 1.55rem">Designing a system</div>
      <div class="flex flex-col gap-3 mt-5">
        <div class="panel" style="padding: 0.75rem 1rem">
          <div class="text-xs uppercase tracking-wider muted">Building units</div>
          <div class="text-lg font-semibold mt-1">Servers, databases, caches, queues, storage</div>
        </div>
        <div class="panel" style="padding: 0.75rem 1rem">
          <div class="text-xs uppercase tracking-wider muted">Interactions</div>
          <div class="text-lg font-semibold mt-1">Network requests, messages, replication</div>
        </div>
      </div>
    </div>
    <div class="panel-gold mt-4" style="border-radius: 14px; padding: 0.8rem 1rem">
      <div class="text-base font-semibold" style="color: #fde68a">“Can it handle load and failures?”</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

برای اینکه مرز بین برنامه‌نویسی روزمره و طراحی سیستم کاملاً شفاف بشه، این دو تا سطح از انتزاع رو کنار هم ببینیم.

وقتی کد می‌نویسیم، واحدهای کار ما توابع، کلاس‌ها و ساختمان‌داده‌ها هستن. ارتباط بین این واحدها از طریق function call و مقدارهای برگشتی انجام می‌شه. سؤال اصلی ما هم معمولاً اینه: آیا این الگوریتم درست کار می‌کنه و از نظر زمانی و حافظه بهینه‌ست؟

اما وقتی یک سیستم رو طراحی می‌کنیم، واحدهای ما سرورها، دیتابیس‌ها، کش‌ها، صف‌ها و سرویس‌های ذخیره‌سازی هستن. ارتباط بینشون از طریق درخواست‌های شبکه، پیام‌ها و replication اتفاق می‌افته. اینجا سؤال اصلی عوض می‌شه: آیا این سیستم می‌تونه بار زیاد و خرابی‌ها رو تحمل کنه؟

مهمه یادمون باشه که System Design جایگزین کدنویسی نیست؛ بلکه مجموعه‌ی وسیع‌تری از تصمیم‌ها و تعامل‌ها رو پوشش می‌ده که کد ما در نهایت درون اون‌ها اجرا می‌شه.

</div>
-->

---
layout: default
class: sc
section: Requirements
---

<div class="sc-kicker">Requirements</div>

# Start with Requirements

<div class="sc-lead">Every design starts by clarifying <b>what</b> the system does and <b>how well</b> it must do it.</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="sc-kicker" style="color: #5eead4">What it does</div>
    <div class="sc-card-title" style="font-size: 1.5rem">Functional Requirements</div>
    <div class="flex flex-col gap-3 mt-5">
      <div class="sc-chip teal" style="border-radius: 12px; padding: 0.6rem 1rem">Upload photos</div>
      <div class="sc-chip teal" style="border-radius: 12px; padding: 0.6rem 1rem">Follow users</div>
      <div class="sc-chip teal" style="border-radius: 12px; padding: 0.6rem 1rem">Like posts</div>
      <div class="sc-chip teal" style="border-radius: 12px; padding: 0.6rem 1rem">View a feed</div>
    </div>
  </div>

  <div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
    <div class="sc-kicker">How well it does it</div>
    <div class="sc-card-title" style="font-size: 1.5rem">Non-Functional Requirements</div>
    <div class="flex flex-col gap-3 mt-5">
      <div class="sc-chip gold" style="border-radius: 12px; padding: 0.6rem 1rem; white-space: normal">Feed under 200 ms</div>
      <div class="sc-chip gold" style="border-radius: 12px; padding: 0.6rem 1rem; white-space: normal">Available when a server fails</div>
      <div class="sc-chip gold" style="border-radius: 12px; padding: 0.6rem 1rem; white-space: normal">Uploaded photos are not lost</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

هر طراحی خوبی از یک نقطه شروع می‌شه: شناختن نیازمندی‌ها یا Requirements. و در System Design، این نیازمندی‌ها به دو دسته‌ی کاملاً مشخص تقسیم می‌شن.

دسته‌ی اول Functional Requirements هستن؛ یعنی سیستم اصلاً قراره چه کارهایی انجام بده. توی مثال photo-sharing app، کاربرها باید بتونن عکس آپلود کنن، بقیه رو فالو کنن، پست‌ها رو لایک کنن و فید خودشون رو ببینن. این‌ها ویژگی‌ها و تعامل‌های اصلی سیستم رو مشخص می‌کنن.

دسته‌ی دوم Non-Functional Requirements هستن؛ یعنی سیستم قراره اون کارها رو چقدر خوب انجام بده. مثلاً فید کاربر باید زیر ۲۰۰ میلی‌ثانیه باز بشه، اگر یک سرور از کار افتاد سیستم همچنان در دسترس بمونه، و عکس‌هایی که کاربرها آپلود می‌کنن هیچ‌وقت گم نشن.

شاید در نگاه اول این دو دسته ساده به نظر بیان، اما دقیقاً همین اهداف غیرعملکردی هستن که روی ظرفیت سیستم، نحوه‌ی مدیریت خرابی‌ها و شکل استقرار و معماری ما تأثیر مستقیم می‌ذارن.

</div>
-->

---
layout: default
class: sc
section: Requirements
---

<div class="sc-kicker">From Needs to Architecture</div>

# Requirements Shape Components

<div class="sc-lead">Map each feature to its API and the components it touches.</div>

<div class="flex flex-col gap-2.5 mt-2">
  <div class="sc-card flex items-center justify-between" style="padding: 0.72rem 1.1rem">
    <div class="font-bold text-lg" style="width: 24%">Upload a photo</div>
    <div class="sc-mono text-base" style="color: #5eead4; width: 22%">POST /photos</div>
    <div class="sc-chips" style="flex: 1; justify-content: flex-end">
      <span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #a5b4fc">App server</span>
      <span class="sc-chip" style="border-color: rgba(244,193,74,0.5); color: #f4c14a">Database</span>
      <span class="sc-chip" style="border-color: rgba(251,146,60,0.5); color: #fb923c">Object storage</span>
    </div>
  </div>

  <div class="sc-card flex items-center justify-between" style="padding: 0.72rem 1.1rem">
    <div class="font-bold text-lg" style="width: 24%">Follow a user</div>
    <div class="sc-mono text-base" style="color: #5eead4; width: 22%">POST /follows</div>
    <div class="sc-chips" style="flex: 1; justify-content: flex-end">
      <span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #a5b4fc">App server</span>
      <span class="sc-chip" style="border-color: rgba(244,193,74,0.5); color: #f4c14a">Database</span>
    </div>
  </div>

  <div class="sc-card flex items-center justify-between" style="padding: 0.72rem 1.1rem">
    <div class="font-bold text-lg" style="width: 24%">Like a post</div>
    <div class="sc-mono text-base" style="color: #5eead4; width: 22%">POST /likes</div>
    <div class="sc-chips" style="flex: 1; justify-content: flex-end">
      <span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #a5b4fc">App server</span>
      <span class="sc-chip" style="border-color: rgba(244,193,74,0.5); color: #f4c14a">Database</span>
    </div>
  </div>

  <div class="sc-card flex items-center justify-between" style="padding: 0.72rem 1.1rem">
    <div class="font-bold text-lg" style="width: 24%">View the feed</div>
    <div class="sc-mono text-base" style="color: #5eead4; width: 22%">GET /feed</div>
    <div class="sc-chips" style="flex: 1; justify-content: flex-end">
      <span class="sc-chip" style="border-color: rgba(165,180,252,0.5); color: #a5b4fc">App server</span>
      <span class="sc-chip" style="border-color: rgba(251,113,133,0.5); color: #fb7185">Cache</span>
      <span class="sc-chip" style="border-color: rgba(244,193,74,0.5); color: #f4c14a">Database</span>
    </div>
  </div>
</div>

<div class="panel-gold mt-3 text-center" style="border-radius: 12px; padding: 0.6rem 1rem">
  <span class="font-semibold text-base" style="color: #fde68a">Avoid choosing technologies before understanding the needs.</span>
</div>

<!--
<div dir="rtl">

حالا ببینیم این نیازمندی‌ها چطور شکل معماری رو می‌سازن. هر ویژگی از سیستم به یک API و مجموعه‌ای از اجزای مشخص وصل می‌شه.

مثلاً آپلود عکس از طریق POST /photos انجام می‌شه و با App server، دیتابیس و Object storage درگیره. فالو کردن کاربر با POST /follows و لایک کردن با POST /likes از طریق App server به دیتابیس می‌رن. و دیدن فید از طریق GET /feed انجام می‌شه که علاوه بر App server و دیتابیس، می‌تونه از Cache هم کمک بگیره تا پاسخ سریع‌تر برگرده.

یک اشتباه رایج اینه که طراحی رو با اسم بردن از تکنولوژی‌ها و ابزارها شروع کنیم. قبل از اینکه بپرسیم چه ابزاری بیاریم، باید از خود نیازها استدلال کنیم: حجم نوشتن‌ها چقدره؟ آیا جهش‌های ناگهانی ترافیک داریم؟ کدوم کارها می‌تونن به شکل غیرهمزمان یا asynchronous انجام بشن؟ جواب این سؤال‌هاست که اجزای لازم رو مشخص می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">High-Level Architecture</div>

# The Building Blocks

<div class="sc-lead">One example architecture showing how common components fit together.</div>

<svg viewBox="0 0 900 325" class="sc-svg mt-1">
  <!-- DNS (top-left) -->
  <g transform="translate(86 52)">
    <rect x="-28" y="-22" width="56" height="44" rx="11" fill="rgba(125,211,252,0.13)" stroke="#7dd3fc" stroke-width="2" />
    <text x="0" y="5" text-anchor="middle" style="font-size:15px" font-weight="700" fill="#7dd3fc">DNS</text>
  </g>

  <!-- Client -->
  <ScGlyph kind="user" :x="86" :y="175" :scale="0.88" label="Client" :labelSize="15" />

  <!-- CDN (bottom-left/center) -->
  <g transform="translate(274 282)">
    <rect x="-34" y="-22" width="68" height="44" rx="11" fill="rgba(94,234,212,0.13)" stroke="#5eead4" stroke-width="2" />
    <text x="0" y="5" text-anchor="middle" style="font-size:15px" font-weight="700" fill="#5eead4">CDN</text>
  </g>

  <!-- Load Balancer -->
  <ScGlyph kind="lb" :x="252" :y="175" :scale="0.88" label="Load Balancer" :labelSize="14" />

  <!-- Application Servers -->
  <ScGlyph kind="app" :x="434" :y="128" :scale="0.82" labelPos="none" />
  <ScGlyph kind="app" :x="434" :y="206" :scale="0.82" label="App Servers" :labelSize="14" />

  <!-- Right-side data & async components -->
  <ScGlyph kind="cache" :x="636" :y="48" :scale="0.78" label="Cache" :labelSize="14" />
  <ScGlyph kind="db" :x="636" :y="142" :scale="0.78" label="Database" :labelSize="14" />
  <ScGlyph kind="storage" :x="636" :y="238" :scale="0.78" label="Object Storage" :labelSize="13.5" />

  <!-- Queue & Workers -->
  <ScGlyph kind="queue" :x="772" :y="186" :scale="0.76" label="Message Queue" :labelSize="13" />
  <ScGlyph kind="worker" :x="854" :y="86" :scale="0.76" label="Workers" :labelSize="13.5" />

  <!-- Arrows -->
  <ScArrow :x1="86" :y1="146" :x2="86" :y2="78" color="#7dd3fc" dashed />
  <ScArrow :x1="86" :y1="175" :x2="252" :y2="175" :gap="32" color="#7dd3fc" flow />
  <ScArrow :points="[[86, 208], [86, 282], [236, 282]]" color="#5eead4" />
  <ScArrow :points="[[312, 282], [636, 282], [636, 266]]" color="#5eead4" dashed />

  <ScArrow :x1="252" :y1="175" :x2="434" :y2="128" :gap="30" color="#5eead4" />
  <ScArrow :x1="252" :y1="175" :x2="434" :y2="206" :gap="30" color="#5eead4" />

  <ScArrow :x1="434" :y1="128" :x2="636" :y2="48" :gap="28" color="#fb7185" />
  <ScArrow :x1="434" :y1="128" :x2="636" :y2="142" :gap="28" color="#f4c14a" />
  <ScArrow :x1="434" :y1="206" :x2="636" :y2="142" :gap="28" color="#f4c14a" />
  <ScArrow :x1="434" :y1="206" :x2="636" :y2="238" :gap="28" color="#fb923c" />
  <ScArrow :points="[[462, 186], [740, 186]]" color="#d8b4fe" />
  <ScArrow :points="[[772, 158], [772, 86], [826, 86]]" color="#34d399" />
</svg>

<!--
<div dir="rtl">

حالا بیایید نمای کلی یک معماری نمونه برای اپلیکیشن اشتراک‌گذاری عکس رو ببینیم و نقش هر building block رو خیلی سریع مرور کنیم.

در سمت چپ، Client قرار داره که درخواست‌ها رو ارسال می‌کنه. قبل از رسیدن به سرور، DNS اسم دامنه رو به آدرس شبکه تبدیل می‌کنه. بعد درخواست‌ها وارد Load Balancer می‌شن تا بین چندین Application Server پخش بشن؛ سرورهایی که منطق اصلی اپلیکیشن رو اجرا می‌کنن.

در سمت راست، داده‌ها و پردازش‌های پشت‌صحنه رو داریم: Database داده‌های ساختاریافته و متادیتا رو نگه می‌داره؛ Object Storage فایل‌های حجیم عکس رو ذخیره می‌کنه؛ Cache برای پاسخ دادن سریع به خواندن‌های تکراری استفاده می‌شه؛ CDN محتوای استاتیک مثل عکس‌ها رو نزدیک‌تر به کاربرها تحویل می‌ده؛ و Message Queue همراه با Background Workers کارهای زمان‌بر و به تعویق‌افتاده رو خارج از مسیر مستقیم کاربر انجام می‌دن.

دقت کنید این تنها طراحی ممکن نیست. کار اصلی در System Design دقیقاً همین تصمیم‌گیریه که کدام یک از این بلوک‌ها رو نیاز داریم و چطور باید کنار هم قرار بگیرن.

</div>
-->

---
layout: default
class: sc
section: Request Flows
---

<div class="sc-kicker">Write Path</div>

# Uploading a Photo

<div class="sc-lead">Image bytes go <b>directly to object storage</b>, not through the app server.</div>

<svg viewBox="0 0 900 315" class="sc-svg mt-1">
  <!-- Nodes -->
  <ScGlyph kind="user" :x="70" :y="148" :scale="0.88" label="Client" :labelSize="15" />
  <ScGlyph kind="lb" :x="230" :y="90" :scale="0.82" label="Load Balancer" :labelSize="13.5" />
  <ScGlyph kind="app" :x="430" :y="90" :scale="0.86" label="App Server" :labelSize="14.5" />
  <ScGlyph kind="db" :x="660" :y="48" :scale="0.78" label="Database" sub="owner · caption · time" :labelSize="13.5" />
  <ScGlyph kind="storage" :x="430" :y="246" :scale="0.88" label="Object Storage" :labelSize="14.5" />
  <ScGlyph kind="queue" :x="660" :y="214" :scale="0.78" label="Message Queue" :labelSize="13.5" />
  <ScGlyph kind="worker" :x="830" :y="214" :scale="0.78" label="Worker" :labelSize="13.5" />

  <!-- Step 1: Request -> LB -> App -->
  <g>
    <ScArrow :x1="70" :y1="148" :x2="230" :y2="90" :gap="30" color="#7dd3fc" flow />
    <ScArrow :x1="230" :y1="90" :x2="430" :y2="90" :gap="30" color="#5eead4" flow />
    <circle cx="150" cy="96" r="12" fill="#f4c14a" />
    <text x="150" y="101" text-anchor="middle" style="font-size:13px" font-weight="800" fill="#0a141f">1</text>
  </g>

  <!-- Step 2: Save metadata -->
  <g v-click="1">
    <ScArrow :x1="430" :y1="90" :x2="660" :y2="48" :gap="30" color="#f4c14a" label="Save metadata" :ly="-12" :labelSize="13" />
    <circle cx="516" cy="56" r="12" fill="#f4c14a" />
    <text x="516" y="61" text-anchor="middle" style="font-size:13px" font-weight="800" fill="#0a141f">2</text>
  </g>

  <!-- Step 3: Return pre-signed URL -->
  <g v-click="2">
    <ScArrow :points="[[404, 114], [250, 152], [102, 152]]" color="#a5b4fc" dashed label="Return pre-signed upload URL" :ly="20" :labelSize="13" />
    <circle cx="250" cy="144" r="12" fill="#f4c14a" />
    <text x="250" y="149" text-anchor="middle" style="font-size:13px" font-weight="800" fill="#0a141f">3</text>
  </g>

  <!-- Step 4: Direct upload to Object Storage -->
  <g v-click="3">
    <ScArrow :points="[[70, 184], [70, 246], [398, 246]]" color="#fb923c" :width="3.2" flow label="Upload image directly" :ly="-12" :labelSize="14" />
    <circle cx="150" cy="246" r="12" fill="#fb923c" />
    <text x="150" y="251" text-anchor="middle" style="font-size:13px" font-weight="800" fill="#0a141f">4</text>
  </g>

  <!-- Step 5: Queue processing job -> Worker -->
  <g v-click="4">
    <ScArrow :x1="458" :y1="112" :x2="632" :y2="206" color="#d8b4fe" label="Queue job" :lx="20" :ly="-8" :labelSize="13" />
    <ScArrow :x1="660" :y1="214" :x2="830" :y2="214" :gap="30" color="#34d399" flow />
    <circle cx="745" cy="196" r="12" fill="#34d399" />
    <text x="745" y="201" text-anchor="middle" style="font-size:13px" font-weight="800" fill="#0a141f">5</text>
  </g>
</svg>

<!--
<div dir="rtl">

بیایید دو تا جریان واقعی رو توی این سیستم دنبال کنیم. اول از همه، وقتی یک کاربر عکسی آپلود می‌کنه دقیقاً چه اتفاقی می‌افته؟

قدم اول: درخواست کاربر از طریق Load Balancer به یکی از App Serverها می‌رسه.
قدم دوم: App Server متادیتای عکس — مثل صاحب عکس، کپشن و زمان ثبت — رو توی دیتابیس ذخیره می‌کنه.
قدم سوم: App Server یک pre-signed upload URL می‌سازه و به Client برمی‌گردونه.
قدم چهارم: حالا Client خود بایت‌های فایل عکس رو مستقیماً به Object Storage آپلود می‌کنه.

چرا فایل عکس از خود App Server رد نمی‌شه؟ چون عبور دادن فایل‌های حجیم از سرورهای اپلیکیشن، پهنای باند و منابعشون رو درگیر می‌کنه و باعث کند شدن بقیه‌ی درخواست‌ها می‌شه.

در نهایت، قدم پنجم: کارهای کندترِ بعدی، مثل ساختن thumbnail یا به‌روزرسانی فیدها، به‌صورت یک job توی Message Queue قرار می‌گیرن تا Background Workerها در پس‌زمینه انجامشون بدن و کاربر منتظر نمونه.

</div>
-->

---
layout: default
class: sc
section: Request Flows
---

<div class="sc-kicker">Read Path</div>

# Reading the Feed

<div class="sc-lead">Check the cache first for post data; deliver image files through the CDN.</div>

<svg viewBox="0 0 900 310" class="sc-svg mt-1">
  <!-- Track 1: Feed data -->
  <text x="20" y="24" style="font-size:13px" font-weight="700" fill="#93a6bd" letter-spacing="0.1em">FEED POST DATA</text>
  <ScGlyph kind="user" :x="68" :y="108" :scale="0.84" label="Open feed" :labelSize="14" />
  <ScGlyph kind="app" :x="234" :y="108" :scale="0.84" label="App Server" :labelSize="14" />

  <!-- Decision diamond -->
  <g transform="translate(416 108)">
    <polygon points="0,-42 66,0 0,42 -66,0" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="0" y="5" text-anchor="middle" style="font-size:14px" font-weight="700" fill="#fde68a">Cache hit?</text>
  </g>

  <ScGlyph kind="cache" :x="656" :y="54" :scale="0.78" label="Return cached posts" :labelSize="13.5" />
  <ScGlyph kind="db" :x="656" :y="168" :scale="0.78" label="Read database" :labelSize="13.5" />

  <g transform="translate(822 112)">
    <rect x="-58" y="-26" width="116" height="52" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" stroke-width="1.8" />
    <text x="0" y="-3" text-anchor="middle" style="font-size:13.5px" font-weight="700" fill="#fecdd3">Store in</text>
    <text x="0" y="16" text-anchor="middle" style="font-size:13.5px" font-weight="700" fill="#fecdd3">cache</text>
  </g>

  <ScArrow :x1="68" :y1="108" :x2="234" :y2="108" :gap="30" color="#7dd3fc" flow />
  <ScArrow :x1="234" :y1="108" :x2="348" :y2="108" :gap1="30" :gap2="4" color="#a5b4fc" />
  <ScArrow :x1="482" :y1="102" :x2="626" :y2="58" color="#34d399" label="Yes" :ly="-10" :labelSize="13.5" />
  <ScArrow :x1="482" :y1="114" :x2="626" :y2="164" color="#f4c14a" label="No (miss)" :ly="18" :labelSize="13.5" />
  <ScArrow :points="[[686, 168], [822, 168], [822, 140]]" color="#fb7185" />
  <ScArrow :points="[[822, 84], [822, 54], [688, 54]]" color="#fb7185" dashed />

  <!-- Divider -->
  <line x1="20" y1="226" x2="880" y2="226" stroke="#2a3f5c" stroke-width="1.2" stroke-dasharray="6 6" />

  <!-- Track 2: Image delivery -->
  <text x="20" y="250" style="font-size:13px" font-weight="700" fill="#93a6bd" letter-spacing="0.1em">IMAGE DELIVERY</text>
  <g v-click="1">
    <rect x="44" y="262" width="124" height="38" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
    <text x="106" y="286" text-anchor="middle" style="font-size:14.5px" font-weight="700" fill="#eaf0f8">Client</text>

    <rect x="366" y="262" width="160" height="38" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
    <text x="446" y="286" text-anchor="middle" style="font-size:14.5px" font-weight="700" fill="#5eead4">CDN (near users)</text>

    <rect x="706" y="262" width="160" height="38" rx="10" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="1.6" />
    <text x="786" y="286" text-anchor="middle" style="font-size:14.5px" font-weight="700" fill="#fb923c">Object Storage</text>

    <ScArrow :x1="172" :y1="281" :x2="362" :y2="281" color="#5eead4" both flow label="Load images from CDN" :ly="-12" :labelSize="13" />
    <ScArrow :x1="702" :y1="281" :x2="530" :y2="281" color="#fb923c" dashed label="Origin fetch if needed" :ly="-12" :labelSize="12.5" />
  </g>
</svg>

<!--
<div dir="rtl">

حالا جریان خواندن یا Reading the Feed رو ببینیم.

وقتی کاربر فید خودش رو باز می‌کنه، اول به سراغ Cache می‌ریم. اگر لیست پست‌ها توی Cache موجود باشه — که بهش می‌گیم Cache hit — همون لحظه پاسخ برمی‌گرده و اصلاً نیازی به رفتن سراغ دیتابیس نیست. اما اگر توی Cache نباشه — یعنی Cache miss — سرور داده رو از دیتابیس می‌خونه، به کاربر برمی‌گردونه و در عین حال توی Cache ذخیره می‌کنه تا درخواست‌های بعدی سریع‌تر جواب بگیرن.

نکته‌ی مهم اینه که دریافت لیست پست‌ها از تحویل خود فایل‌های عکس جداست. وقتی Client لیست پست‌ها و آدرس عکس‌ها رو گرفت، خود عکس‌ها رو از طریق CDN لود می‌کنه. CDN عکس‌ها رو به کاربران نزدیک‌تر می‌کنه، پس لازم نیست هر بار هر عکس مستقیم از Object Storage اصلی و از راه دور دانلود بشه.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Purpose-Driven Design</div>

# Why Each Component Is There

<div class="sc-lead">Every component should be justified by a requirement or a problem it solves.</div>

<div class="sc-grid-2 mt-3" style="gap: 1.15rem">
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
    <div class="text-xs uppercase tracking-widest font-bold" style="color: #5eead4">Delivery</div>
    <div class="sc-card-title mt-1" style="font-size: 1.5rem">CDN</div>
    <div class="sc-card-sub mt-2" style="font-size: 1.15rem; color: #eaf0f8">Faster image downloads</div>
  </div>

  <div class="sc-card" style="border-color: rgba(216,180,254,0.45)">
    <div class="text-xs uppercase tracking-widest font-bold" style="color: #d8b4fe">Async Work</div>
    <div class="sc-card-title mt-1" style="font-size: 1.5rem">Message queue</div>
    <div class="sc-card-sub mt-2" style="font-size: 1.15rem; color: #eaf0f8">Slow work outside the request path</div>
  </div>

  <div class="sc-card" style="border-color: rgba(251,113,133,0.45)">
    <div class="text-xs uppercase tracking-widest font-bold" style="color: #fb7185">Read Speed</div>
    <div class="sc-card-title mt-1" style="font-size: 1.5rem">Cache</div>
    <div class="sc-card-sub mt-2" style="font-size: 1.15rem; color: #eaf0f8">Fewer repeated database reads</div>
  </div>

  <div class="sc-card" style="border-color: rgba(251,146,60,0.45)">
    <div class="text-xs uppercase tracking-widest font-bold" style="color: #fb923c">Large Files</div>
    <div class="sc-card-title mt-1" style="font-size: 1.5rem">Object storage</div>
    <div class="sc-card-sub mt-2" style="font-size: 1.15rem; color: #eaf0f8">Scalable storage for large files</div>
  </div>
</div>

<!--
<div dir="rtl">

اگر یک قدم عقب برگردیم، می‌بینیم هیچ‌کدوم از این اجزا همین‌طوری و برای قشنگی دیاگرام اضافه نشدن؛ هر کدوم یک دلیل مشخص دارن:

CDN اونجاست تا دانلود عکس‌ها برای کاربران سریع‌تر بشه.
Message queue اونجاست تا کارهای کند و زمان‌بر از مسیر مستقیم درخواست کاربر خارج بشن.
Cache اونجاست تا تعداد خواندن‌های تکراری از دیتابیس کمتر بشه.
و Object storage اونجاست تا ذخیره‌سازی مقیاس‌پذیری برای فایل‌های حجیم مثل عکس‌ها فراهم کنه.

این یک اصل خیلی مهم در System Design هست: هر جزئی که به معماری اضافه می‌کنید باید با یک نیازمندی مشخص یا یک مشکل واقعی توجیه بشه. و باز هم یادآوری کنیم که بسته به نیازمندی‌ها، ممکنه ترکیب‌های متفاوتی از این اجزا انتخاب بشه.

</div>
-->

---
layout: default
class: sc
section: Design Qualities
---

<div class="sc-kicker">System Qualities</div>

# What We Design For

<div class="sc-lead">Seven core qualities that guide architecture decisions.</div>

<div class="grid gap-3 mt-2" style="grid-template-columns: repeat(4, 1fr)">
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(125,211,252,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #7dd3fc">Scalability</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">More users, traffic, and data</div>
  </div>
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #5eead4">Availability</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Accessible despite component failures</div>
  </div>
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #34d399">Reliability</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Correct behavior; no lost, duplicated, or corrupted data</div>
  </div>
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #f4c14a">Performance</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Latency and throughput</div>
  </div>
</div>

<div class="grid gap-3 mt-3" style="grid-template-columns: repeat(3, 1fr); width: 82%; margin-left: auto; margin-right: auto">
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #a5b4fc">Consistency</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Up-to-date shared view of data</div>
  </div>
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(216,180,254,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #d8b4fe">Maintainability</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Operate, debug, update, and extend</div>
  </div>
  <div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(251,146,60,0.4)">
    <div class="sc-card-title" style="font-size: 1.2rem; color: #fb923c">Cost</div>
    <div class="sc-card-sub" style="font-size: 0.96rem">Meet needs without unnecessary resources</div>
  </div>
</div>

<!--
<div dir="rtl">

وقتی می‌گیم یک سیستم خوب طراحی شده، دقیقاً دنبال چه ویژگی‌هایی هستیم؟ هفت تا کیفیت کلیدی وجود داره که تصمیم‌های طراحی رو هدایت می‌کنن:

اول، Scalability یا مقیاس‌پذیری؛ یعنی سیستم بتونه از پس کاربران، ترافیک و داده‌ی بیشتر بربیاد، درست مثل رشد اپ عکس ما از چند هزار کاربر به چند میلیون کاربر.
دوم، Availability یا دسترس‌پذیری؛ یعنی حتی وقتی یک سرور کرش می‌کنه، سیستم همچنان در دسترس بمونه.
سوم، Reliability یا قابلیت اطمینان؛ یعنی سیستم درست کار کنه و هیچ داده‌ای گم، تکراری یا خراب نشه.
چهارم، Performance یا کارایی؛ که هم سرعت پاسخ یعنی latency رو شامل می‌شه — مثل باز شدن فید زیر ۲۰۰ میلی‌ثانیه — و هم حجم کاری که سیستم در واحد زمان پردازش می‌کنه یعنی throughput.
پنجم، Consistency یا سازگاری؛ یعنی کاربران نمای به‌روز و همگامی از داده‌ها ببینن.
ششم، Maintainability یا نگهداری‌پذیری؛ یعنی تیم بتونه سیستم رو راحت اجرا، دیباگ، به‌روزرسانی و گسترش بده.
و هفتم، Cost یا هزینه؛ یعنی نیازها رو بدون مصرف منابع اضافه و هزینه‌ی بی‌مورد برآورده کنیم. هزینه یک دغدغه‌ی واقعی و صریح در طراحی سیستمه.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# Every Choice Is a Trade-off

<div class="sc-lead"><b>No design is best at everything.</b></div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card" style="border-color: rgba(251,113,133,0.4)">
    <div class="sc-kicker" style="color: #fb7185">Example 1</div>
    <div class="sc-card-title" style="font-size: 1.55rem">Cache</div>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #34d399">Benefits</div>
      <div class="sc-list pros mt-2">
        <div class="item" style="font-size: 1.15rem">Faster reads</div>
        <div class="item" style="font-size: 1.15rem">Lower database load</div>
      </div>
    </div>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #f87171">Cost / Trade-off</div>
      <div class="sc-list cons mt-2">
        <div class="item" style="font-size: 1.15rem">Data may become stale</div>
      </div>
    </div>
  </div>

  <div class="sc-card" style="border-color: rgba(244,193,74,0.4)">
    <div class="sc-kicker">Example 2</div>
    <div class="sc-card-title" style="font-size: 1.55rem">Replicas &amp; Redundancy</div>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #34d399">Benefits</div>
      <div class="sc-list pros mt-2">
        <div class="item" style="font-size: 1.15rem">Better performance and availability</div>
      </div>
    </div>
    <div class="mt-4">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #f87171">Cost / Trade-off</div>
      <div class="sc-list cons mt-2">
        <div class="item" style="font-size: 1.15rem">More cost and operational complexity</div>
      </div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

یک حقیقت اساسی در System Design اینه که هیچ طراحی‌ای در همه‌چیز بهترین نیست. هر انتخابی که می‌کنیم، در کنار مزیتش یک هزینه یا trade-off هم به همراه داره.

دو تا مثال خیلی واضح رو ببینیم. وقتی Cache اضافه می‌کنیم، خواندن‌ها خیلی سریع‌تر می‌شن و فشار روی دیتابیس کم می‌شه. اما در عوض، این احتمال به وجود میاد که داده‌ی داخل کش قدیمی یا stale بشه و آخرین تغییرها رو بلافاصله نشون نده.

یا وقتی از Replicas و Redundancy استفاده می‌کنیم، هم کارایی بهتر می‌شه و هم اگر یک نسخه از کار بیفته سیستم همچنان در دسترس می‌مونه. اما بهای این کار، هزینه‌ی بیشتر و پیچیدگی عملیاتی بالاتره.

بنابراین هنر طراحی سیستم این نیست که یک معماری بی‌نقص پیدا کنیم؛ بلکه اینه که بر اساس نیازمندی‌هایی که برای مسئله‌ی ما از همه مهم‌ترن، بهترین trade-off رو انتخاب کنیم.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Incremental Growth</div>

# Designs Evolve with Bottlenecks

<div class="sc-lead">Start simple; add components when requirements demand them.</div>

<div class="flex flex-col gap-3 mt-2">
  <div class="flex items-center gap-4">
    <div class="sc-card bad flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #f87171">Bottleneck 1</div>
      <div class="text-lg font-bold mt-0.5">Database overloaded</div>
    </div>
    <div class="text-2xl font-bold" style="color: #f4c14a">→</div>
    <div class="sc-card good flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #34d399">Targeted addition</div>
      <div class="text-lg font-bold mt-0.5">Add cache or read replicas</div>
    </div>
  </div>

  <div v-click="1" class="flex items-center gap-4">
    <div class="sc-card bad flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #f87171">Bottleneck 2</div>
      <div class="text-lg font-bold mt-0.5">Images load slowly</div>
    </div>
    <div class="text-2xl font-bold" style="color: #f4c14a">→</div>
    <div class="sc-card good flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #34d399">Targeted addition</div>
      <div class="text-lg font-bold mt-0.5">Add a CDN</div>
    </div>
  </div>

  <div v-click="2" class="flex items-center gap-4">
    <div class="sc-card bad flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #f87171">Bottleneck 3</div>
      <div class="text-lg font-bold mt-0.5">Background work delays requests</div>
    </div>
    <div class="text-2xl font-bold" style="color: #f4c14a">→</div>
    <div class="sc-card good flex-1" style="padding: 0.85rem 1.1rem">
      <div class="text-xs uppercase tracking-widest font-bold" style="color: #34d399">Targeted addition</div>
      <div class="text-lg font-bold mt-0.5">Add a message queue</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

سیستم‌های واقعی به‌ندرت از روز اول به شکل نهایی خودشون ساخته می‌شن. معماری‌ها معمولاً به مرور زمان و در واکنش به گلوگاه‌ها یا bottleneckها تکامل پیدا می‌کنن.

مثلاً اول کار یک سیستم ساده دارید. وقتی دیتابیس زیر بار خواندن زیاد می‌ره، Cache یا read replica اضافه می‌کنید. وقتی می‌بینید عکس‌ها برای کاربرها کند لود می‌شن، CDN میارید توی سیستم. و وقتی پردازش‌های پس‌زمینه باعث تأخیر در پاسخ دادن به درخواست‌های کاربر می‌شن، یک Message Queue اضافه می‌کنید.

اضافه کردن این اجزا خیلی زودتر از موعد، نه تنها کمکی نمی‌کنه بلکه پیچیدگی بی‌مورد، دردسر دیباگ بیشتر و هزینه‌ی اضافه روی دست تیم می‌ذاره. اصل طلایی اینه: نیازهای امروز رو برآورده کنید، در حالی که فضا رو برای رشد آینده باز نگه می‌دارید.

</div>
-->

---
layout: default
class: sc
section: In Practice
---

<div class="sc-kicker">Day-to-Day Decisions</div>

# System Design in Everyday Engineering

<div class="sc-lead">Example: the <b>Like</b> feature — small features still involve real design trade-offs.</div>

<div class="sc-grid-3 mt-3">
  <div class="sc-card flex flex-col justify-between" style="min-height: 270px; border-color: rgba(251,113,133,0.45)">
    <div>
      <div class="sc-kicker" style="color: #fb7185">Decision 1</div>
      <div class="sc-card-title" style="font-size: 1.25rem">Cache the like count?</div>
    </div>
    <div class="flex flex-col gap-2.5 mt-4">
      <div class="sc-card good" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #a7f3d0">Cache count</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">Reads are much more frequent</div>
      </div>
      <div class="sc-card bad" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #fecaca">Trade-off</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">Count may be briefly stale</div>
      </div>
    </div>
  </div>

  <div class="sc-card flex flex-col justify-between" style="min-height: 270px; border-color: rgba(216,180,254,0.45)">
    <div>
      <div class="sc-kicker" style="color: #d8b4fe">Decision 2</div>
      <div class="sc-card-title" style="font-size: 1.25rem">Update synchronously or through a queue?</div>
    </div>
    <div class="flex flex-col gap-2.5 mt-4">
      <div class="sc-card good" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #a7f3d0">Queue updates</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">Fast response to the user</div>
      </div>
      <div class="sc-card bad" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #fecaca">Trade-off</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">More parts to operate and monitor</div>
      </div>
    </div>
  </div>

  <div class="sc-card flex flex-col justify-between" style="min-height: 270px; border-color: rgba(244,193,74,0.45)">
    <div>
      <div class="sc-kicker">Decision 3</div>
      <div class="sc-card-title" style="font-size: 1.25rem">What happens during a traffic spike?</div>
    </div>
    <div class="flex flex-col gap-2.5 mt-4">
      <div class="sc-card good" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #a7f3d0">Add servers</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">Handle sudden spikes smoothly</div>
      </div>
      <div class="sc-card bad" style="padding: 0.65rem 0.85rem">
        <div class="font-bold text-sm" style="color: #fecaca">Trade-off</div>
        <div class="text-sm mt-1" style="color: #d5e0ee">Higher infrastructure cost</div>
      </div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

خیلی‌ها فکر می‌کنن System Design فقط مخصوص معمارهای ارشد یا ساختن سیستم‌های غول‌پیکر از صفره. اما در واقعیت، تصمیم‌های طراحی سیستم حتی توی ویژگی‌های به‌نسبت کوچیک بک‌اند هم هر روز پیش میان.

بیایید ویژگی ساده‌ی Like رو در نظر بگیریم. همین یک دکمه‌ی لایک سه تا سؤال طراحی جدی ایجاد می‌کنه:

اول: آیا تعداد لایک‌ها رو کش کنیم؟ از اونجایی که خواندن تعداد لایک‌ها خیلی بیشتر از تغییر دادنش اتفاق می‌افته، کش کردنش منطقیه؛ اما trade-off اینه که عدد نمایش‌داده‌شده ممکنه برای لحظاتی کمی قدیمی باشه.

دوم: ثبت لایک رو هم‌زمان انجام بدیم یا از طریق صف؟ اگر از Queue استفاده کنیم، پاسخ به کاربر خیلی سریع‌تر برمی‌گرده، اما اجزای بیشتری برای نگهداری و مانیتور کردن خواهیم داشت.

سوم: اگر یک پست ناگهان وایرال بشه و جهش ترافیک داشته باشیم چی؟ می‌تونیم سرورهای بیشتری اضافه کنیم تا بار رو تحمل کنیم، اما این کار هزینه‌ی سیستم رو بالا می‌بره.

پس توی کار روزمره هم، هر راه‌حلی بهای خودش رو داره.

</div>
-->

---
layout: default
class: sc
section: Interviews
---

<div class="sc-kicker">Interviews</div>

# System Design Interviews

<div class="sc-lead">An open-ended discussion focused on reasoning, communication, and trade-offs.</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card flex flex-col justify-between" style="min-height: 280px">
    <div>
      <div class="sc-kicker" style="color: #7dd3fc">Common Prompts</div>
      <div class="flex flex-col gap-2.5 mt-3">
        <div class="sc-chip" style="border-radius: 12px; padding: 0.55rem 1rem">URL shortener</div>
        <div class="sc-chip" style="border-radius: 12px; padding: 0.55rem 1rem">Chat app</div>
        <div class="sc-chip" style="border-radius: 12px; padding: 0.55rem 1rem">Photo-sharing app</div>
      </div>
    </div>
    <div class="flex flex-wrap gap-2 mt-4">
      <span class="sc-chip gold" style="font-size: 0.92rem">45–60 minutes</span>
      <span class="sc-chip teal" style="font-size: 0.92rem">No single correct answer</span>
      <span class="sc-chip" style="font-size: 0.92rem">No code-test solution</span>
    </div>
  </div>

  <div class="sc-card flex flex-col justify-between" style="min-height: 280px; border-color: rgba(244,193,74,0.4)">
    <div>
      <div class="sc-kicker">Four-Step Flow</div>
      <div class="sc-card-title" style="font-size: 1.35rem">How the session unfolds</div>
      <div class="flex flex-col gap-2.5 mt-4">
        <div class="sc-chip sc-step"><span class="n">1</span> Clarify requirements</div>
        <div class="sc-chip sc-step"><span class="n">2</span> Estimate scale</div>
        <div class="sc-chip sc-step"><span class="n">3</span> Sketch a high-level design</div>
        <div class="sc-chip sc-step"><span class="n">4</span> Go deeper on key areas</div>
      </div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

علاوه بر کار روزمره، System Design یکی از بخش‌های اصلی مصاحبه‌های مهندسی نرم‌افزاره. توی این مرحله معمولاً بین ۴۵ تا ۶۰ دقیقه زمان دارید و با یک سؤال باز روبه‌رو می‌شید؛ مثل طراحی یک URL shortener، یک اپلیکیشن چت، یا همین photo-sharing app که امروز بررسی کردیم.

تفاوت بزرگ این مصاحبه با مصاحبه‌های الگوریتمی اینه که اینجا یک جواب درستِ یکتا وجود نداره، و کسی از شما انتظار نداره کدی بنویسید که یک سری تست رو پاس کنه.

هدف این جلسه اینه که ببینن چطور فکر و استدلال می‌کنید، چطور تصمیم‌هاتون رو شفاف توضیح می‌دید و چطور درباره‌ی trade-offها صحبت می‌کنید. در اسلاید بعد، یک فرآیند عملی و چهارمرحله‌ای رو می‌بینیم که می‌تونید توی هر مصاحبه‌ای ازش استفاده کنید.

</div>
-->

---
layout: default
class: sc
section: Interviews
---

<div class="sc-kicker">Step-by-Step</div>

# A Practical Interview Process

<div class="sc-lead">Move from ambiguity to a clear design while narrating decisions and trade-offs.</div>

<svg viewBox="0 0 880 280" class="sc-svg mt-2">
  <!-- Connecting line -->
  <line x1="110" y1="72" x2="770" y2="72" stroke="#2a3f5c" stroke-width="3" stroke-dasharray="6 6" />

  <!-- Step 1 -->
  <g>
    <circle cx="110" cy="72" r="24" fill="#f4c14a" />
    <text x="110" y="79" text-anchor="middle" style="font-size:20px" font-weight="800" fill="#0a141f">1</text>
    <rect x="14" y="116" width="192" height="142" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
    <text x="110" y="148" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">Clarify</text>
    <text x="110" y="170" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">requirements</text>
    <text x="110" y="206" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Core features &amp;</text>
    <text x="110" y="226" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">non-functional targets</text>
  </g>

  <!-- Step 2 -->
  <g v-click="1">
    <circle cx="330" cy="72" r="24" fill="#5eead4" />
    <text x="330" y="79" text-anchor="middle" style="font-size:20px" font-weight="800" fill="#0a141f">2</text>
    <rect x="234" y="116" width="192" height="142" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
    <text x="330" y="148" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">Estimate</text>
    <text x="330" y="170" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">scale</text>
    <text x="330" y="206" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Users, requests/sec,</text>
    <text x="330" y="226" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">and storage needs</text>
  </g>

  <!-- Step 3 -->
  <g v-click="2">
    <circle cx="550" cy="72" r="24" fill="#a5b4fc" />
    <text x="550" y="79" text-anchor="middle" style="font-size:20px" font-weight="800" fill="#0a141f">3</text>
    <rect x="454" y="116" width="192" height="142" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
    <text x="550" y="148" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">Sketch</text>
    <text x="550" y="170" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">high-level design</text>
    <text x="550" y="206" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">Major components &amp;</text>
    <text x="550" y="226" text-anchor="middle" style="font-size:13.5px" fill="#93a6bd">how they connect</text>
  </g>

  <!-- Step 4 -->
  <g v-click="3">
    <circle cx="770" cy="72" r="24" fill="#fb7185" />
    <text x="770" y="79" text-anchor="middle" style="font-size:20px" font-weight="800" fill="#0a141f">4</text>
    <rect x="674" y="116" width="192" height="142" rx="14" fill="rgba(21,35,56,0.92)" stroke="#fb7185" stroke-width="1.6" />
    <text x="770" y="156" text-anchor="middle" style="font-size:17px" font-weight="700" fill="#eaf0f8">Go deeper</text>
    <text x="770" y="196" text-anchor="middle" style="font-size:13.5px" fill="#fecdd3">Database · Caching</text>
    <text x="770" y="220" text-anchor="middle" style="font-size:13.5px" fill="#fecdd3">Data flow · Failures</text>
  </g>
</svg>

<!--
<div dir="rtl">

توی یک مصاحبه‌ی System Design، داشتن یک ساختار مشخص کمک می‌کنه هم ذهنتون منظم بمونه و هم مصاحبه‌کننده راحت شما رو دنبال کنه. این چهار قدم یک مسیر خیلی عملیه:

قدم اول: نیازمندی‌ها رو شفاف کنید. قبل از هر چیز با مصاحبه‌کننده روی ویژگی‌های اصلی و اهداف غیرعملکردی به توافق برسید.

قدم دوم: مقیاس رو تخمین بزنید. یک برآورد تقریبی از تعداد کاربران، تعداد درخواست‌ها در ثانیه و حجم ذخیره‌سازی بهتون نشون می‌ده فشار اصلی قراره کجای سیستم باشه.

قدم سوم: یک طرح کلی یا high-level design بکشید. اجزای اصلی و ارتباطشون رو روی تخته بیارید تا تصویر بزرگ مشخص بشه.

قدم چهارم: روی بخش‌های مهم‌تر عمیق‌تر بشید؛ مثل طراحی دیتابیس، استراتژی کش، جزئیات جریان داده، یا اینکه سیستم در زمان خرابی‌ها چطور رفتار می‌کنه.

و در کل این چهار مرحله، یک عادت مهم رو حفظ کنید: بلند فکر کنید و دلیل هر تصمیم و trade-offهاش رو توضیح بدید.

</div>
-->

---
layout: default
class: sc
section: Mindset
---

<div class="sc-kicker">Mental Model</div>

# Reason from Building Blocks

<div class="sc-lead">You do not need to memorize architectures — learn to reason with the tools.</div>

<svg viewBox="0 0 880 140" class="sc-svg mt-2">
  <rect x="16" y="34" width="190" height="72" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
  <text x="111" y="76" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#7dd3fc">Requirements</text>

  <ScArrow :x1="210" :y1="70" :x2="278" :y2="70" color="#6d829b" flow />

  <rect x="282" y="16" width="316" height="108" rx="16" fill="rgba(21,35,56,0.9)" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="7 5" />
  <text x="440" y="42" text-anchor="middle" style="font-size:13px" font-weight="700" fill="#f4c14a" letter-spacing="0.12em">BUILDING BLOCKS</text>
  <ScGlyph kind="lb" :x="328" :y="84" :scale="0.56" labelPos="none" />
  <ScGlyph kind="cache" :x="384" :y="84" :scale="0.56" labelPos="none" />
  <ScGlyph kind="db" :x="440" :y="84" :scale="0.56" labelPos="none" />
  <ScGlyph kind="storage" :x="496" :y="84" :scale="0.56" labelPos="none" />
  <ScGlyph kind="queue" :x="552" :y="84" :scale="0.56" labelPos="none" />

  <ScArrow :x1="602" :y1="70" :x2="670" :y2="70" color="#34d399" flow />

  <rect x="674" y="34" width="190" height="72" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
  <text x="769" y="76" text-anchor="middle" style="font-size:18px" font-weight="700" fill="#34d399">Reasoned Design</text>
</svg>

<div class="grid gap-3 mt-4" style="grid-template-columns: repeat(4, 1fr)">
  <div class="sc-card text-center" style="padding: 0.85rem 0.9rem">
    <div class="num">01</div>
    <div class="font-bold text-base mt-1">Understand the component</div>
  </div>
  <div class="sc-card text-center" style="padding: 0.85rem 0.9rem">
    <div class="num">02</div>
    <div class="font-bold text-base mt-1">Know the problem it solves</div>
  </div>
  <div class="sc-card text-center" style="padding: 0.85rem 0.9rem">
    <div class="num">03</div>
    <div class="font-bold text-base mt-1">See its trade-offs</div>
  </div>
  <div class="sc-card text-center" style="padding: 0.85rem 0.9rem; border-color: rgba(52,211,153,0.45)">
    <div class="num" style="color: #34d399">04</div>
    <div class="font-bold text-base mt-1">Apply it to new requirements</div>
  </div>
</div>

<!--
<div dir="rtl">

یک خبر خوب درباره‌ی یادگیری System Design اینه که اصلاً نیازی نیست معماری سیستم‌های معروف رو حفظ کنید. حفظ کردن یک دیاگرام آماده، وقتی توی مصاحبه یا کار واقعی با یک مسئله‌ی جدید و متفاوت روبه‌رو می‌شید، خیلی زود به بن‌بست می‌رسه.

به جاش، راه درست اینه که روی building blockهای پایه مسلط بشید: هر جزء رو عمیق بفهمید، بدونید دقیقاً چه مشکلی رو حل می‌کنه، trade-offهاش رو بشناسید، و بعد از اون‌ها مثل ابزارهایی در جعبه‌ابزارتون برای پاسخ به نیازمندی‌های جدید استفاده کنید.

وقتی این طرز فکر رو داشته باشید، حتی اگر با یک مسئله‌ی کاملاً ناآشنا روبه‌رو بشید، می‌تونید از روی نیازمندی‌ها قدم‌به‌قدم به یک طراحی منطقی و قابل دفاع برسید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>

# What Is System Design?

<div class="flex items-center justify-between gap-2 mt-4">
  <div class="sc-card text-center flex-1" style="padding: 0.8rem 0.6rem; border-color: rgba(125,211,252,0.45)">
    <div class="font-bold text-base" style="color: #7dd3fc">Requirements</div>
  </div>
  <div class="text-xl font-bold muted">→</div>
  <div class="sc-card text-center flex-1" style="padding: 0.8rem 0.6rem; border-color: rgba(94,234,212,0.45)">
    <div class="font-bold text-base" style="color: #5eead4">Components</div>
  </div>
  <div class="text-xl font-bold muted">→</div>
  <div class="sc-card text-center flex-1" style="padding: 0.8rem 0.6rem; border-color: rgba(165,180,252,0.45)">
    <div class="font-bold text-base" style="color: #a5b4fc">Communication</div>
  </div>
  <div class="text-xl font-bold muted">→</div>
  <div class="sc-card text-center flex-1" style="padding: 0.8rem 0.6rem; border-color: rgba(244,193,74,0.45)">
    <div class="font-bold text-base" style="color: #f4c14a">Data flow</div>
  </div>
  <div class="text-xl font-bold muted">→</div>
  <div class="sc-card text-center flex-1" style="padding: 0.8rem 0.6rem; border-color: rgba(251,113,133,0.45)">
    <div class="font-bold text-base" style="color: #fb7185">Trade-offs</div>
  </div>
</div>

<div class="sc-card text-center mt-6" style="padding: 1.4rem 1.8rem; border-color: rgba(244,193,74,0.45)">
  <div style="font-size: 1.9rem; font-weight: 700; color: #eaf0f8">“A system is more than its individual parts.”</div>
</div>

<div class="panel-teal text-center mt-5" style="border-radius: 14px; padding: 1rem 1.4rem">
  <div class="text-xs uppercase tracking-widest font-bold" style="color: #5eead4">Think About It</div>
  <div class="text-xl font-semibold mt-1" style="color: #eaf0f8">Which requirement would shape your first design choice?</div>
</div>

<!--
<div dir="rtl">

بیایید درس امروز رو جمع‌بندی کنیم.

System Design یعنی تبدیل کردن نیازمندی‌ها به مجموعه‌ای از اجزای در حال تعامل؛ مشخص کردن نحوه‌ی ارتباط و جریان داده بین اون‌ها، و انتخاب آگاهانه‌ی trade-offهایی که به بهترین شکل با مسئله‌ی ما سازگارن.

همون‌طور که دیدیم، یک سیستم چیزی فراتر از تک‌تک اجزای جداگانه‌ی اونه؛ ارزش واقعی در اینه که این اجزا چطور در کنار هم کار می‌کنن تا بار واقعی، رشد و خرابی‌ها رو مدیریت کنن.

برای پایان این جلسه، یک سؤال برای شما دارم: اگر خودتون می‌خواستید همین اپلیکیشن اشتراک‌گذاری عکس رو طراحی کنید، کدام نیازمندی اولین تصمیم طراحی شما رو شکل می‌داد؟ ممنون که همراه بودید، و توی جلسه‌ی بعدی می‌ریم سراغ مفاهیم کلیدی System Design.

</div>
-->
