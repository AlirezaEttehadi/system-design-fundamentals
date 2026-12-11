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

سلام، خوش اومدید به جلسه‌ی اول این دوره. توی این ویدیو می‌خوایم به یه سؤال خیلی ساده ولی مهم جواب بدیم: اصلاً System Design یعنی چی؟

خیلی جاها این کلمه رو می‌شنوید؛ توی مصاحبه، توی جلسه‌ی فنی، توی گپِ تیم. ولی خب، واقعاً باید چطور بهش نگاه کنیم؟ توی این درس قراره بفهمیم System Design چیه، چرا هم توی کار واقعی مهمه هم توی مصاحبه، و چطور باید درباره‌ش فکر کنیم.

و برای اینکه فقط تئوری نباشه و حسش کنید، کل این ویدیو رو با یه مثال ثابت جلو می‌ریم: یه اپ اشتراک‌گذاری عکس، همون photo-sharing app. از جایی شروع می‌کنیم که کل اپ روی یه سرور تنها داره می‌چرخه، و قدم‌به‌قدم می‌بینیم وقتی کاربرها و نیازها زیاد می‌شن، چطور تبدیل می‌شه به یه سیستم بزرگ‌تر با چند تا جزء مختلف.

بذارید از همین داستان شروع کنیم.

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

فرض کنید همین photo-sharing app رو تازه ساختید و فقط چند هزار تا کاربر داره. توی این مقیاس کار خیلی راحته؛ می‌تونید همه‌چیز رو بندازید روی یه سرور: کد اپ، دیتابیس، خودِ فایل‌های عکس. و راستش همه چیز هم خوب کار می‌کنه، بدون دردسر.

حالا فرض کنید اپ رشد کنه و برسه به ده میلیون کاربر روزانه. اینجاست که چهار تا چالش گنده از راه می‌رسن:

اول Storage؛ عکس‌ها خیلی زود فضای یه ماشین رو پر می‌کنن. دوم Failures؛ اگه همون یه سرور کرش کنه، کل اپ برای همه می‌خوابه. سوم فاصله؛ کاربرهایی که از سرور دورن باید کلی منتظر بمونن تا عکس لود بشه. و چهارم Traffic spikes؛ یه جهش ناگهانی ترافیک می‌تونه یه سرور تنها رو از پا دربیاره.

یه چیز خیلی مهم این وسط هست: هیچ‌کدوم از اینا رو نمی‌تونید با عوض کردن یه تابع یا بهتر کردن یه حلقه درست کنید. اینا مشکلِ کلِ سیستم‌ان.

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

خب، پس System Design دقیقاً یعنی چی؟

یعنی انتخاب کردن اجزای یه سیستم، معلوم کردن هر کدوم چه کاری داره، مشخص کردن اینکه اینا چطور به هم وصل می‌شن و با هم حرف می‌زنن، و دنبال کردن مسیر حرکت داده توی کل سیستم؛ جوری که آخرش نیازهای سیستم پوشش داده بشه.

وقتی کد می‌نویسیم، حواسمون به تابع و کلاس و data structure و الگوریتمه. ولی توی System Design یه پله عقب‌تر وایمی‌ایستیم و به کل تصویر نگاه می‌کنیم.

اینجا باید از خودتون بپرسید: وقتی ترافیک و حجم داده بالا رفت، سیستم چه جوری رفتار می‌کنه؟ و مهم‌تر از اون، وقتی یکی از اجزا کند شد یا از کار افتاد، کل سیستم چطور دووم میاره؟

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

برای اینکه فرق برنامه‌نویسی روزمره با طراحی سیستم روشن بشه، بذارید این دو تا سطح رو بذاریم کنار هم.

وقتی کد می‌نویسیم، واحد کارمون تابع و کلاس و data structureه. ارتباطشون هم با function call و مقدار برگشتی پیش می‌ره. سؤال اصلیمون معمولاً اینه: این الگوریتم درست کار می‌کنه؟ از نظر زمان و حافظه خوبه؟

ولی وقتی سیستم طراحی می‌کنیم، واحدهامون می‌شن سرور، دیتابیس، cache، صف، و storage. ارتباطشون از طریق درخواست شبکه، پیام، و replication می‌ره جلو. اینجا سؤال عوض می‌شه: این سیستم می‌تونه بار زیاد و خرابی رو تحمل کنه؟

و یادتون باشه: System Design جایگزین کدنویسی نیست. یه لایه‌ی بزرگ‌تر از تصمیم‌هاست که کد ما آخرش توش اجرا می‌شه.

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

هر طراحی خوبی از یه جا شروع می‌شه: بفهمید Requirements چیه. و توی System Design اینا می‌افتن توی دو دسته.

دسته‌ی اول Functional Requirements؛ یعنی سیستم اصلاً قراره چه کارهایی بکنه. توی مثال photo-sharing app، کاربر باید بتونه عکس آپلود کنه، بقیه رو فالو کنه، پست رو لایک کنه، و فیدش رو ببینه. اینا همون ویژگی‌های اصلی‌ان.

دسته‌ی دوم Non-Functional Requirements؛ یعنی اون کارها رو چقدر خوب باید انجام بده. مثلاً فید زیر ۲۰۰ میلی‌ثانیه باز بشه، اگه یه سرور خوابید سیستم هنوز بالا باشه، و عکس‌هایی که آپلود می‌شن گم نشن.

شاید اولش ساده به نظر بیان، ولی راستش همین اهداف غیرعملکردی‌ان که ظرفیت سیستم، مدیریت خرابی، و شکل معماری رو جابه‌جا می‌کنن.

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

حالا ببینید این نیازمندی‌ها چطور شکل معماری رو می‌سازن. هر ویژگی سیستم می‌ره به یه API و یه سری جزء مشخص.

مثلاً آپلود عکس با POST /photos می‌ره جلو و App server و دیتابیس و Object storage رو درگیر می‌کنه. فالو با POST /follows و لایک با POST /likes از App server می‌رن سراغ دیتابیس. دیدن فید هم با GET /feed؛ اونجا علاوه بر App server و دیتابیس، می‌تونید از Cache هم کمک بگیرید تا جواب زودتر برگرده.

یه اشتباه رایج اینه که طراحی رو با اسم تکنولوژی شروع کنید. قبل از اینکه بگید چه ابزاری بیاریم، از خود نیازها بپرسید: حجم نوشتن‌ها چقدره؟ spike ترافیک داریم؟ کدوم کارها می‌تونن asynchronous باشن؟ جواب همین سؤال‌هاست که می‌گه چه اجزایی لازم دارید.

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

بذارید یه نمای کلی از یه معماری نمونه برای همین اپ عکس ببینیم و نقش هر building block رو سریع مرور کنیم.

این سمت چپ Clientه که درخواست می‌فرسته. قبل از رسیدن به سرور، DNS اسم دامنه رو تبدیل می‌کنه به آدرس شبکه. بعد درخواست می‌ره توی Load Balancer تا بین چند تا Application Server پخش بشه؛ همون‌هایی که منطق اصلی اپ رو اجرا می‌کنن.

اون سمت راست هم داده‌ها و کارای پشت‌صحنه‌ست: Database متادیتا و داده‌های ساختاریافته رو نگه می‌داره؛ Object Storage فایل‌های گنده‌ی عکس رو؛ Cache برای خواندن‌های تکراری که باید سریع جواب بدیم؛ CDN عکس‌ها و محتوای استاتیک رو نزدیک‌تر به کاربر می‌رسونه؛ و Message Queue با Background Workerها کارهای کند و معوق رو از مسیر مستقیم کاربر بیرون می‌کشن.

دقت کنید این تنها طراحی ممکن نیست. کار اصلی System Design همینه: تصمیم بگیرید کدوم بلوک‌ها رو لازم دارید و چطور بذاریدشون کنار هم.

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

بذارید دو تا جریان واقعی رو توی این سیستم دنبال کنیم. اول آپلود عکس؛ وقتی کاربر عکس می‌ذاره دقیقاً چی می‌شه؟

قدم اول: درخواست از Load Balancer می‌ره به یکی از App Serverها.
قدم دوم: App Server متادیتای عکس رو می‌ذاره توی دیتابیس؛ صاحب عکس، کپشن، زمان ثبت.
قدم سوم: یه pre-signed upload URL می‌سازه و برمی‌گردونه به Client.
قدم چهارم: خود Client بایت‌های فایل رو مستقیم می‌فرسته به Object Storage.

چرا عکس از خود App Server رد نمی‌شه؟ چون فایل حجیم اگه از سرور اپ رد بشه، پهنای باند و منابعش رو می‌گیره و بقیه‌ی درخواست‌ها کند می‌شن.

و قدم پنجم: کارهای کندتر بعدی، مثل ساختن thumbnail یا آپدیت فید، می‌رن توی Message Queue به صورت job، تا Background Workerها توی پس‌زمینه انجامشون بدن و کاربر منتظر نمونه.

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

حالا جریان خوندن فید، همون Reading the Feed.

وقتی کاربر فیدش رو باز می‌کنه، اول می‌ریم سراغ Cache. اگه لیست پست‌ها اونجا بود — Cache hit — همون لحظه جواب برمی‌گرده و اصلاً لازم نیست بریم سراغ دیتابیس. اگه نبود — Cache miss — سرور از دیتابیس می‌خونه، به کاربر می‌ده، و همزمان می‌ذاره توی Cache تا دفعه‌ی بعد زودتر جواب بگیره.

یه نکته‌ی مهم: گرفتن لیست پست‌ها از تحویل خود فایل عکس جداست. وقتی Client لیست و آدرس عکس‌ها رو گرفت، خود عکس‌ها رو از CDN لود می‌کنه. CDN عکس رو نزدیک‌تر به کاربر می‌ذاره، پس لازم نیست هر بار مستقیم از Object Storage اصلی و از راه دور دانلود بشه.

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

اگه یه قدم عقب بیاییم، می‌بینیم هیچ‌کدوم از این اجزا الکی و برای قشنگی دیاگرام اونجا نیستن؛ هر کدوم یه دلیل دارن:

CDN اونجاست تا دانلود عکس برای کاربر سریع‌تر بشه.
Message queue اونجاست تا کارهای کند از مسیر مستقیم درخواست کاربر بیرون برن.
Cache اونجاست تا خواندن‌های تکراری از دیتابیس کم بشه.
و Object storage اونجاست تا برای فایل‌های حجیم مثل عکس، یه جای مقیاس‌پذیر داشته باشیم.

این یه اصل خیلی مهمه توی System Design: هر چیزی که به معماری اضافه می‌کنید باید با یه نیازمندی مشخص یا یه مشکل واقعی توجیه بشه. و بسته به نیازمندی‌ها، ممکنه ترکیب‌های متفاوتی از این اجزا رو انتخاب کنید.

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

وقتی می‌گیم یه سیستم خوب طراحی شده، دنبال چی هستیم؟ هفت تا کیفیت هست که تصمیم‌های طراحی رو جلو می‌برن:

اول Scalability؛ سیستم بتونه از پس کاربر و ترافیک و داده‌ی بیشتر بربیاد، درست مثل رشد اپ عکس ما از چند هزار به چند میلیون.
دوم Availability؛ حتی اگه یه سرور کرش کرد، سیستم هنوز در دسترس باشه.
سوم Reliability؛ درست کار کنه و داده گم نشه، تکراری نشه، خراب نشه.
چهارم Performance؛ هم latency، مثل باز شدن فید زیر ۲۰۰ میلی‌ثانیه، هم throughput، یعنی سیستم توی واحد زمان چقدر کار می‌تونه بکنه.
پنجم Consistency؛ کاربرها یه نمای به‌روز و هم‌خوان از داده ببینن.
ششم Maintainability؛ تیم بتونه راحت اجرا کنه، دیباگ کنه، آپدیت کنه، گسترش بده.
و هفتم Cost؛ نیازها رو پوشش بدیم بدون اینکه منابع الکی بسوزونیم. هزینه یه دغدغه‌ی واقعی توی طراحی سیستمه.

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

راستش توی System Design هیچ طراحی‌ای نیست که توی همه‌چیز بهترین باشه. هر انتخابی که می‌کنید، کنار مزیتش یه هزینه یا trade-off هم داره.

دو تا مثال ساده. وقتی Cache می‌ذارید، خواندن‌ها خیلی سریع‌تر می‌شن و فشار دیتابیس کم می‌شه. ولی ممکنه داده‌ی کش stale بشه و آخرین تغییر رو همون لحظه نشون نده.

یا وقتی Replica و Redundancy می‌ذارید، هم کارایی بهتر می‌شه هم اگه یه نسخه خوابید سیستم هنوز بالاست. ولی خب هزینه‌ش بیشتره و عملیاتش پیچیده‌تر.

پس هنر این نیست که یه معماری بی‌نقص پیدا کنید؛ هنره که بر اساس نیازمندی‌هایی که برای مسئله‌ی شما از همه مهم‌ترن، بهترین trade-off رو انتخاب کنید.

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

سیستم‌های واقعی معمولاً از روز اول به شکل نهایی‌شون ساخته نمی‌شن. معماری‌ها کم‌کم و وقتی به bottleneck می‌خورن رشد می‌کنن.

مثلاً اول یه سیستم ساده‌ دارید. وقتی دیتابیس زیر بار خواندن له می‌شه، Cache یا read replica اضافه می‌کنید. وقتی عکس‌ها برای کاربر کند لود می‌شن، CDN میارید. وقتی کارای پس‌زمینه باعث تأخیر توی جواب به کاربر می‌شن، Message Queue می‌ذارید.

اگه اینا رو خیلی زودتر از موعد بیارید، نه تنها کمکی نمی‌کنه، پیچیدگی الکی، دردسر دیباگ، و هزینه‌ی اضافه هم می‌ذارید گردن تیم. اصل طلایی اینه: نیازهای امروز رو پوشش بده، ولی راه رشد آینده رو هم نبند.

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

خیلی‌ها فکر می‌کنن System Design فقط مال معمارهای ارشده یا ساختن سیستم‌های غول از صفر. ولی توی واقعیت، همین تصمیم‌ها حتی توی یه ویژگی کوچیک بک‌اند هم هر روز پیش میان.

بذارید ویژگی ساده‌ی Like رو بذاریم وسط. همین یه دکمه‌ی لایک سه تا سؤال طراحی جدی می‌سازه:

اول: تعداد لایک رو کش کنیم؟ چون خواندن خیلی بیشتر از نوشتنه، کش کردنش منطقیه؛ ولی trade-off اینه که ممکنه عدد برای چند لحظه یه کم قدیمی باشه.

دوم: ثبت لایک رو sync انجام بدیم یا از صف؟ اگه Queue بذارید، جواب به کاربر زودتر برمی‌گرده، ولی اجزای بیشتری برای نگهداری و مانیتور دارید.

سوم: اگه یه پست ناگهان وایرال شد و spike اومد چی؟ می‌تونید سرور بیشتر بیارید تا بار رو تحمل کنید، ولی هزینه‌ی سیستم می‌ره بالا.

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

جدای از کار روزمره، System Design یکی از بخش‌های اصلی مصاحبه‌های مهندسی نرم‌افزاره. معمولاً ۴۵ تا ۶۰ دقیقه وقت دارید و یه سؤال باز می‌دن؛ مثلاً طراحی URL shortener، یه اپ چت، یا همین photo-sharing app که امروز دیدیم.

تفاوت بزرگش با مصاحبه‌ی الگوریتمی اینه که اینجا یه جواب درستِ یکتا وجود نداره، و کسی ازتون انتظار نداره کدی بنویسید که یه سری تست رو پاس کنه.

هدف اینه که ببینن چطور فکر می‌کنید، چطور تصمیم‌هاتون رو واضح توضیح می‌دید، و چطور درباره‌ی trade-off حرف می‌زنید. اسلاید بعد یه فرآیند چهارمرحله‌ی عملی می‌بینیم که می‌تونید توی هر مصاحبه‌ای ازش استفاده کنید.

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

توی مصاحبه‌ی System Design، یه ساختار مشخص کمک می‌کنه هم ذهنتون مرتب بمونه، هم مصاحبه‌کننده راحت دنبالتون کنه. این چهار قدم خیلی عملیه:

قدم اول: نیازمندی‌ها رو شفاف کنید. قبل از هر چیز با مصاحبه‌کننده روی ویژگی‌های اصلی و اهداف غیرعملکردی توافق کنید.

قدم دوم: مقیاس رو تخمین بزنید. یه برآورد تقریبی از تعداد کاربر، درخواست در ثانیه، و حجم storage نشون می‌ده فشار اصلی کجای سیستم می‌افته.

قدم سوم: یه high-level design بکشید. اجزای اصلی و ارتباطشون رو بذارید روی تخته تا تصویر بزرگ معلوم بشه.

قدم چهارم: روی بخش‌های مهم‌تر عمیق شید؛ طراحی دیتابیس، استراتژی کش، جزئیات جریان داده، یا رفتار سیستم وقتی خرابی پیش میاد.

و توی همه‌ی این چهار مرحله یه عادت رو نگه دارید: بلند فکر کنید و دلیل هر تصمیم و trade-offهاش رو بگید.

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

یه خبر خوب برای یادگیری System Design: لازم نیست معماری سیستم‌های معروف رو حفظ کنید. حفظ کردن یه دیاگرام آماده، وقتی توی مصاحبه یا کار واقعی با یه مسئله‌ی جدید روبه‌رو می‌شید، خیلی زود به بن‌بست می‌خوره.

به‌جاش، روی building blockهای پایه مسلط شید: هر جزء رو بفهمید، بدونید دقیقاً چه مشکلی رو حل می‌کنه، trade-offهاش رو بشناسید، و بعد مثل ابزار توی جعبه‌ابزارتون ازشون برای نیازمندی‌های جدید استفاده کنید.

وقتی این طرز فکر رو داشته باشید، حتی اگه مسئله کاملاً ناآشنا باشه، می‌تونید از روی نیازمندی‌ها قدم‌به‌قدم برسید به یه طراحی منطقی که بتونید ازش دفاع کنید.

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

بذارید درس امروز رو جمع کنیم.

System Design یعنی نیازمندی‌ها رو تبدیل کنید به یه سری جزء که با هم کار می‌کنن؛ بگید چطور با هم حرف می‌زنن و داده چطور بینشون جریان داره، و trade-offهایی رو انتخاب کنید که با مسئله‌ی شما جور درمیان.

همون‌طور که دیدید، یه سیستم بیشتر از تک‌تک اجزاشه؛ ارزش واقعی اینه که اینا کنار هم بتونن بار واقعی، رشد، و خرابی رو مدیریت کنن.

برای آخر جلسه یه سؤال دارم براتون: اگه خودتون می‌خواستید همین اپ اشتراک‌گذاری عکس رو طراحی کنید، کدوم نیازمندی اولین تصمیم طراحی‌تون رو شکل می‌داد؟ مرسی که همراه بودید، و جلسه‌ی بعد می‌ریم سراغ مفاهیم کلیدی System Design.

</div>
-->
