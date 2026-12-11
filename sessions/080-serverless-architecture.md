---
theme: default
title: Serverless Architecture
info: |
  Serverless Architecture — System Design Fundamentals, Session 80.
  A Persian-narrated educational video covering the three pillars of
  serverless, FaaS and managed backend services, event triggers,
  scaling and concurrency limits, GB-second pricing, cold starts,
  relational database connection exhaustion, synchronous chaining
  anti-patterns, workflow orchestration, idempotency and IAM,
  observability, vendor lock-in, serverless containers, and the
  decision matrix for when serverless fits.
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
  ogTitle: Serverless Architecture
  ogDescription: Event-Driven Execution, Dynamic Scaling, and the True Cost of Abstraction
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 80</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Serverless<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-3 text-base muted leading-snug">Event-Driven Execution, Dynamic Scaling,<br>and the True Cost of Abstraction</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">FaaS</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Event-Driven</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Pay-per-Use</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Cloud Ops</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="100" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="90" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Handler</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="150" :y1="68" :x2="210" :y2="68" color="#f4c14a" :width="2.2" flow :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="220" y="20" width="200" height="200" rx="18" fill="rgba(94,234,212,0.10)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Cloud Provider</text>
    <rect x="250" y="80" width="140" height="40" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="320" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Runtime · Scale</text>
    <rect x="250" y="135" width="140" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="320" y="160" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Patch · Provision</text>
    <text x="320" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">servers still exist</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <text x="230" y="270" text-anchor="middle" fill="#93a6bd" style="font-size:13px">code in → managed execution out</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی هشتادم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Serverless Architecture⁩ـه.

وعده‌ی «بدون سرور برای مدیریت» جذابه. ولی ⁨serverless⁩ فقط یه اسم بازاریابی نیست. یه مدل عملیاتی معماریه، با ⁨trade-off⁩های مشخص اقتصادی و عملیاتی. سرورها هنوز وجود دارن. فقط مسئولیت مدیریت‌شون می‌ره پیش ارائه‌دهنده‌ی ابر.

تو این حدود دوازده تا پانزده دقیقه، ستون‌های تعریف، مدل ⁨FaaS⁩، مقیاس و قیمت‌گذاری، ⁨Cold Start⁩، مشکل اتصال پایگاه داده، زنجیره‌ی همزمان، ارکستراسیون، و زمان انتخاب این مسیر رو با هم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# The Problem with Always-On Servers

<div class="sc-lead"><b>Case study:</b> Profile Photo Resizing Service · Fixed capacity 3,500 uploads/hr</div>

<table class="sc-table mt-2" style="font-size: 0.92rem">
  <thead>
    <tr>
      <th>Time</th>
      <th>Load</th>
      <th>Capacity</th>
      <th>Outcome</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>3 AM</td>
      <td>80 / hr</td>
      <td>3,500</td>
      <td style="color:#fda4af">98% idle — paying for waste</td>
    </tr>
    <tr>
      <td>12 PM</td>
      <td>3,200 / hr</td>
      <td>3,500</td>
      <td style="color:#fde68a">Near full capacity</td>
    </tr>
    <tr>
      <td>6 PM</td>
      <td>4,600 / hr</td>
      <td>3,500</td>
      <td style="color:#fb7185">Overloaded — queue backlog</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="240" height="70" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="160" y="50" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Night: idle waste</text>
    <text x="160" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">over-provisioned</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="340" y="20" width="240" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Noon: nearly full</text>
    <text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">capacity matched</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="640" y="20" width="240" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="760" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Peak: saturated</text>
    <text x="760" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">under-provisioned</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید یه سرویس پس‌زمینه برای تغییر اندازه‌ی عکس پروفایل دارید. با سرورهای همیشه روشن، ظرفیت رو ثابت می‌گیرید. مثلاً حدود سه هزار و پانصد آپلود در ساعت.

ساعت سه صبح فقط هشتاد آپلود دارید. حدود نود و هشت درصد ظرفیت بیکاره، و برای منابع هدررفته پول می‌دید. ظهر نزدیک ظرفیت کاملی. عصر اوج ترافیک به چهار هزار و ششصد می‌رسه، و صف عقب می‌افته، یا سیستم زیر فشار می‌ره.

دوراهی کلاسیک اینه. یا بیش از حد ظرفیت می‌خرید و شب‌ها هدر می‌دید، یا کم می‌ذارید و تو اوج ترافیک صف و تأخیر می‌گیرید. ⁨Serverless⁩ دقیقاً برای همین الگوی اسپایکی طراحی شده. ولی با ⁨trade-off⁩های خودش.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# Defining Serverless: The Three Pillars

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:1.1rem 1rem">
    <div class="sc-chip gold" style="font-size:0.72rem; padding:0.1rem 0.55rem; margin-bottom:0.7rem">01</div>
    <div class="sc-card-title" style="font-size:1.15rem">No Server Management</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">No OS patching, provisioning, or server maintenance</div>
  </div>
  <div class="sc-card" style="padding:1.1rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.72rem; padding:0.1rem 0.55rem; margin-bottom:0.7rem">02</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Automatic Scaling</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">Scales with traffic, including scale-to-zero</div>
  </div>
  <div class="sc-card" style="padding:1.1rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.72rem; padding:0.1rem 0.55rem; margin-bottom:0.7rem">03</div>
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Pay-per-Use Billing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">Zero cost when idle; charged for exact execution</div>
  </div>
</div>

<div class="sc-card mt-4" style="padding:0.85rem 1.2rem; text-align:center; border-color:rgba(125,211,252,0.35)">
  <div style="font-size:1.1rem; font-weight:700; color:#bae6fd">Servers still exist — you just don't manage them.</div>
</div>

<!--
<div dir="rtl" lang="fa">

اسم ⁨Serverless⁩ گمراه‌کننده‌ست. سرور فیزیکی هنوز کد رو اجرا می‌کنه. ولی مسئولیت تأمین ظرفیت، برنامه‌ریزی ظرفیت، وصله‌های امنیتی سیستم‌عامل، و نگهداری سخت‌افزار می‌ره سمت ارائه‌دهنده‌ی ابر.

سه تا ستون اصلی رو یادتون باشه. بدون مدیریت سرور. مقیاس خودکار، حتی تا صفر. و صورتحساب بر اساس مصرف واقعی. ⁨Scale-to-zero⁩ یه تغییر اقتصادی بزرگه. وقتی ترافیک نیست، هزینه‌ی محاسبه عملاً صفر می‌شه. اسلاید بعد این تعریف رو به دو نیمه‌ی عملیاتی می‌بریم. ⁨FaaS⁩ و سرویس‌های مدیریت‌شده.

</div>
-->

---
layout: default
class: sc
section: Two Halves
---

<div class="sc-kicker">Scope</div>

# The Two Halves of Serverless

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card" style="padding:1.1rem 1.1rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#c7d2fe">Functions as a Service</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Custom application logic</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>AWS Lambda</li>
      <li>Google Cloud Run functions</li>
      <li>Azure Functions</li>
    </ul>
  </div>
  <div class="sc-card" style="padding:1.1rem 1.1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Managed Backend Services</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Serverless infrastructure</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>S3 · DynamoDB</li>
      <li>SQS · Cognito</li>
    </ul>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.9rem 1.1rem">
  <div style="font-size:1rem; color:#eaf0f8"><b style="color:#fde68a">Division of responsibility:</b> Provider owns runtime and scaling · You own business logic, architecture, and permissions</div>
</div>

<!--
<div dir="rtl" lang="fa">

یه اپ ⁨serverless⁩ مدرن معمولاً فقط چند تابع نیست. یه اکوسیستمه. ⁨FaaS⁩ برای منطق بیزنس، و سرویس‌های مدیریت‌شده برای ذخیره‌سازی، صف پیام، و احراز هویت.

نمونه‌ها رو ببینید. ⁨AWS Lambda⁩، توابع ⁨Cloud Run⁩، و ⁨Azure Functions⁩ سمت محاسبه. ⁨S3⁩، ⁨DynamoDB⁩، ⁨SQS⁩، و ⁨Cognito⁩ سمت زیرساخت. ارائه‌دهنده ⁨runtime⁩ و مقیاس رو مالک می‌شه. شما منطق بیزنس، معماری، و مجوزها رو. این تقسیم مسئولیت آزادی عملیاتی میاره. ولی مرز طراحی رو هم جابه‌جا می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">FaaS</div>

# Functions as a Service: Event Handlers

<div class="sc-grid-2 mt-1" style="gap:0.9rem; align-items:stretch">
  <div>
    <div class="sc-lead" style="font-size:1.05rem"><b>Characteristics</b></div>
    <ul class="list-tight" style="font-size:1rem">
      <li>No web server or infinite background daemon</li>
      <li>Invoked purely on-demand</li>
      <li>Single entry-point handler</li>
    </ul>
    <div class="sc-card mt-3" style="padding:0.85rem 1rem; font-family:var(--slidev-font-mono); font-size:0.95rem; color:#99f6e4">
      def handler(event, context):
    </div>
  </div>
  <div class="sc-card" style="padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Lifecycle</div>
    <svg viewBox="0 0 420 200" class="sc-svg mt-2">
      <g class="sc-in" style="--d:.08s">
        <rect x="20" y="20" width="160" height="45" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
        <text x="100" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Event arrives</text>
      </g>
      <g class="sc-in" style="--d:.14s">
        <ScArrow :x1="100" :y1="70" :x2="100" :y2="95" color="#f4c14a" :width="2" />
        <rect x="20" y="100" width="160" height="45" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
        <text x="100" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Execute</text>
      </g>
      <g class="sc-in" style="--d:.2s">
        <ScArrow :x1="190" :y1="122" :x2="240" :y2="122" color="#5eead4" :width="2" />
        <rect x="250" y="20" width="150" height="45" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
        <text x="325" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Return result</text>
        <rect x="250" y="100" width="150" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
        <text x="325" y="128" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Freeze / stop</text>
      </g>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨FaaS⁩ با فریم‌ورک‌های سنتی مثل ⁨Django⁩، ⁨Express⁩، یا ⁨Spring Boot⁩ فرق داره. اینجا پروسه‌ی بلندمدت روی پورت گوش نمی‌ده. یه هندلر تکی دارید. مثلاً ⁨def handler(event, context)⁩. و پلتفرم ابر اون رو فقط وقتی رویداد معتبر برسه صدا می‌زنه.

چرخه‌ی عمر ساده‌ست. رویداد میاد، محیط اجرا می‌کنه، نتیجه برمی‌گرده، و فرایند منجمد یا متوقف می‌شه. صورتحساب محاسبه از لحظه‌ی پایان هندلر قطع می‌شه. این مدل مجبورتون می‌کنه فکر «سرور همیشه روشن» رو کنار بذارید، و به واکنش رویدادمحور عادت کنید.

</div>
-->

---
layout: default
class: sc
section: Triggers
---

<div class="sc-kicker">Events</div>

# Event-Driven Triggers

<div class="sc-lead"><b>Functions are passive</b> until an event arrives</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="160" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="120" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">API Gateway</text>
    <rect x="40" y="95" width="160" height="55" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="120" y="127" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="700">S3 ObjectCreated</text>
    <rect x="40" y="170" width="160" height="55" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
    <text x="120" y="202" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">SQS messages</text>
    <rect x="40" y="245" width="160" height="45" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="120" y="273" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DynamoDB · Cron</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="210" :y1="48" :x2="380" :y2="145" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="210" :y1="122" :x2="380" :y2="155" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="210" :y1="197" :x2="380" :y2="165" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="210" :y1="268" :x2="380" :y2="175" color="#94a3b8" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="390" y="110" width="200" height="90" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="490" y="150" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Lambda</text>
    <text x="490" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">handler(event)</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="650" y="40" width="230" height="220" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="765" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Common sources</text>
    <text x="765" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">HTTP via API Gateway</text>
    <text x="765" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">File storage events</text>
    <text x="765" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Queues &amp; streams</text>
    <text x="765" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Cron schedules</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Serverless⁩ ذاتاً واکنشیه. تابع‌ها تا وقتی رویدادی نرسیده غیرفعالن. منبع‌های رایج اینا هستن. درخواست ⁨HTTP⁩ از طریق ⁨API Gateway⁩. رویداد ذخیره‌سازی مثل ⁨S3 ObjectCreated⁩. پیام‌های ⁨SQS⁩. استریم تغییرات ⁨DynamoDB⁩. و زمان‌بندی ⁨Cron⁩ برای کارهای نگهداری شبانه.

وقتی ⁨API⁩ ⁨Gateway⁩ جلوی تابع باشه، مسیریابی، خاتمه‌ی ⁨SSL⁩، احراز هویت، و محدودیت نرخ رو قبل از فراخوانی تابع انجام می‌ده، و یه ⁨payload⁩ پارس‌شده به هندلر می‌ده. تابع فقط منطق بیزنس رو می‌نویسه. نه زیرساخت لبه‌ی شبکه رو.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Walkthrough</div>

# Step-by-Step Request Walkthrough

<div class="sc-lead"><b>Image processing pipeline</b> · Mobile → S3 → Resize → DynamoDB</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="80" :scale="0.65" label="Mobile" :labelSize="12" />
    <ScArrow :x1="110" :y1="80" :x2="190" :y2="80" color="#7dd3fc" :width="2.2" flow label="upload" :ly="-14" :labelSize="11" />
    <ScGlyph kind="storage" :x="240" :y="80" :scale="0.7" label="S3 original" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="240" :y1="120" :x2="240" :y2="170" color="#fb923c" :width="2" flow label="ObjectCreated" :lx="70" :labelSize="11" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="180" width="160" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="240" y="210" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Resize Fn</text>
    <text x="240" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">invoked</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="330" :y1="215" :x2="420" :y2="215" color="#5eead4" :width="2.2" flow />
    <ScGlyph kind="storage" :x="480" :y="215" :scale="0.65" label="3 thumbnails" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="530" :y1="215" :x2="620" :y2="215" color="#f4c14a" :width="2.2" flow />
    <ScGlyph kind="db" :x="680" :y="215" :scale="0.7" label="DynamoDB meta" :labelSize="12" />
    <text x="780" y="100" fill="#99f6e4" style="font-size:14px" font-weight="700">Then idle → $0</text>
  </g>
</svg>

<div class="text-sm muted mt-2" style="text-align:center">1 Upload → 2 Event → 3 Invoke → 4 Thumbnails → 5 Metadata · no custom servers</div>

<!--
<div dir="rtl" lang="fa">

بذارید همون مثال عکس رو قدم‌به‌قدم ببینیم. اپ موبایل تصویر اصلی رو مستقیم به ⁨S3⁩ آپلود می‌کنه. ⁨S3⁩ رویداد ⁨ObjectCreated⁩ می‌فرسته و تابع تغییر اندازه رو صدا می‌زنه.

تابع اصل رو می‌خونه، سه تا بندانگشتی می‌سازه، دوباره تو ⁨S3⁩ می‌ذاره، متادیتا رو تو ⁨DynamoDB⁩ می‌نویسه، و اجرا تموم می‌شه. هیچ سرور سفارشی روشن نکردید. کلاینت مستقیم به ذخیره‌سازی نوشت، رویداد محاسبه رو راه انداخت، و بعد از پایان، صورتحساب محاسبه دوباره به صفر نزدیک می‌شه. این همون قدرت ترکیب ⁨FaaS⁩ با سرویس‌های مدیریت‌شده‌ست.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scaling</div>

# Automatic Horizontal Scaling

<div class="sc-lead"><b>Concurrency model:</b> one request per function instance (typical FaaS)</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="260" height="180" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="160" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">0 requests</text>
    <text x="160" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">0</text>
    <text x="160" y="170" text-anchor="middle" fill="#99f6e4" style="font-size:14px">instances · $0</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="30" width="260" height="180" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">50 simultaneous</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">50</text>
    <text x="460" y="170" text-anchor="middle" fill="#99f6e4" style="font-size:14px">instances</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="630" y="30" width="260" height="180" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="760" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">1,000 burst</text>
    <text x="760" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">1,000</text>
    <text x="760" y="170" text-anchor="middle" fill="#fde68a" style="font-size:14px">in parallel</text>
  </g>
</svg>

<div class="sc-card mt-2" style="padding:0.7rem 1rem; text-align:center">
  <span style="color:#fda4af; font-weight:700">Guardrail:</span>
  <span style="color:#d5e0ee"> regional concurrency quotas — e.g. default 1,000 concurrent executions on AWS Lambda</span>
</div>

<!--
<div dir="rtl" lang="fa">

مدل مقیاس ⁨serverless⁩ با یه وب‌سرور چندنخی فرق داره. تو ⁨FaaS⁩ معمولاً هر درخواست همزمان یه نمونه‌ی ایزوله می‌گیره. صفر درخواست یعنی صفر نمونه و هزینه‌ی محاسبه‌ی صفر. پنجاه درخواست همزمان حدود پنجاه نمونه. و یه انفجار هزارتایی می‌تونه هزار نمونه‌ی موازی بالا بیاره.

حساب‌های ابری سهمیه‌ی همزمانی منطقه‌ای دارن. مثلاً پیش‌فرض هزار اجرای همزمان برای ⁨AWS Lambda⁩. تا هزینه‌ی خارج از کنترل، و خستگی منابع، مهار بشه. مقیاس سریع عالیه، ولی پایین‌دست ممکنه نتونه همگام بشه. کمی بعد به همین گلوگاه پایگاه داده می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Pricing
---

<div class="sc-kicker">Economics</div>

# The Economics: Requests &amp; GB-Seconds

<div class="sc-lead"><b>Cost formula:</b> Invocations + Compute Time (Duration × Allocated Memory in GB)</div>

<table class="sc-table mt-2" style="font-size: 0.88rem">
  <thead>
    <tr>
      <th>Workload</th>
      <th>Serverless</th>
      <th>Traditional</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Low-traffic tool · 300 req/day</td>
      <td style="color:#a7f3d0">A few cents / month</td>
      <td style="color:#fda4af">$15–$50 server</td>
    </tr>
    <tr>
      <td>Spiky API · 1M req/month</td>
      <td style="color:#a7f3d0">~$2 / month</td>
      <td style="color:#93a6bd">Often higher idle cost</td>
    </tr>
    <tr>
      <td>Steady 100 req/sec · 24/7</td>
      <td style="color:#fda4af">~$480 / month</td>
      <td style="color:#a7f3d0">Dedicated often cheaper</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 100" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="60" y="30" width="120" height="40" rx="8" fill="rgba(52,211,153,0.35)" />
    <text x="200" y="55" fill="#a7f3d0" style="font-size:13px">spiky / idle → serverless wins</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="520" y="20" width="280" height="55" rx="8" fill="rgba(248,113,113,0.35)" />
    <text x="660" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">sustained high load → reverse</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قیمت ⁨serverless⁩ معمولاً از دو جزء ساخته می‌شه. تعداد فراخوانی‌ها، به‌اضافه‌ی زمان محاسبه بر حسب ⁨GB-second⁩. یعنی مدت اجرا ضربدر حافظه‌ی تخصیص‌یافته بر حسب گیگابایت.

برای ابزار داخلی کم‌ترافیک، با حدود سیصد درخواست در روز، هزینه ممکنه چند سنت در ماه باشه، در حالی که سرور سنتی پانزده تا پنجاه دلار می‌گیره. یه ⁨API⁩ اسپایکی با یه میلیون درخواست ماهانه حدود دو دلار می‌تونه باشه. اما ترافیک پایدار صد درخواست در ثانیه، شبانه‌روزی، حدود چهارصد و هشتاد دلار ماهانه ⁨GB-second⁩ و فراخوانی جمع می‌کنه. جایی که کانتینر یا سرور اختصاصی اغلب ارزون‌تره. ⁨Serverless⁩ جادوی همیشگی ارزونی نیست. به شکل ترافیک وابسته است.

</div>
-->

---
layout: default
class: sc
section: Constraints
---

<div class="sc-kicker">Constraints</div>

# Core Constraints of FaaS

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card bad" style="padding:1.1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fda4af">Stateless Execution</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>Local memory/disk is ephemeral</li>
      <li>No in-memory user sessions</li>
      <li>Use Redis or a database for state</li>
      <li>Warm globals OK — never assume persistence</li>
    </ul>
  </div>
  <div class="sc-card" style="padding:1.1rem 1.1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Short-Lived (15-min cap)</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>AWS Lambda: maximum 15 minutes</li>
      <li>Unfit for continuous processing</li>
      <li>Unfit for long video rendering</li>
      <li>Unfit for deep learning training</li>
    </ul>
  </div>
</div>

<div class="text-center text-sm muted mt-3">Design shift: state lives outside the function · long work needs another runtime</div>

<!--
<div dir="rtl" lang="fa">

⁨Serverless⁩ طراحی نرم‌افزار رو جابه‌جا می‌کنه. نمونه‌ها ممکنه بلافاصله بعد از اجرا نابود بشن. حافظه و دیسک محلی زودگذرن. جلسه‌ی کاربری رو تو حافظه نذارید. از کش خارجی مثل ⁨Redis⁩، یا پایگاه داده، استفاده کنید. روی نمونه‌ی گرم می‌تونید اتصال سراسری پایگاه داده رو دوباره استفاده کنید، ولی هیچ‌وقت پایداریش رو فرض نکنید.

محدودیت زمان هم هست. مثلاً ⁨AWS Lambda⁩ حداکثر پانزده دقیقه. پردازش پیوسته، رندر طولانی ویدیو، یا آموزش عمیق یادگیری ماشین تو این قالب جا نمی‌گیرن. باید بازطراحی بشن، یا به سرویس کانتینری سپرده بشن.

</div>
-->

---
layout: default
class: sc
section: Cold Start
---

<div class="sc-kicker">Latency</div>

# Latency Trade-Off: Cold vs. Warm Starts

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card" style="padding:1rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fda4af">Cold Start</div>
    <svg viewBox="0 0 400 200" class="sc-svg mt-2">
      <g v-click class="sc-in" style="--d:.05s">
        <rect x="20" y="10" width="360" height="28" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
        <text x="200" y="29" text-anchor="middle" fill="#fecaca" style="font-size:12px">Create execution container</text>
      </g>
      <g v-click class="sc-in" style="--d:.05s">
        <rect x="20" y="48" width="360" height="28" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
        <text x="200" y="67" text-anchor="middle" fill="#fecaca" style="font-size:12px">Load code package</text>
      </g>
      <g v-click class="sc-in" style="--d:.05s">
        <rect x="20" y="86" width="360" height="28" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
        <text x="200" y="105" text-anchor="middle" fill="#fecaca" style="font-size:12px">Start language runtime</text>
      </g>
      <g v-click class="sc-in" style="--d:.05s">
        <rect x="20" y="124" width="360" height="28" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
        <text x="200" y="143" text-anchor="middle" fill="#fecaca" style="font-size:12px">Run initialization code</text>
      </g>
      <g v-click class="sc-in" style="--d:.05s">
        <rect x="20" y="162" width="360" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
        <text x="200" y="181" text-anchor="middle" fill="#fde68a" style="font-size:12px">Handle request</text>
      </g>
    </svg>
  </div>
  <div class="sc-card good" style="padding:1rem 1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Warm Start</div>
    <svg viewBox="0 0 400 200" class="sc-svg mt-2">
      <g class="sc-in" style="--d:.1s">
        <rect x="40" y="60" width="320" height="50" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
        <text x="200" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Reuse existing container</text>
      </g>
      <g class="sc-in" style="--d:.18s">
        <rect x="40" y="130" width="320" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
        <text x="200" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Handle request immediately</text>
      </g>
    </svg>
    <div class="text-sm muted mt-2" style="text-align:center">+100ms to several seconds on sporadic traffic</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Cold Start⁩ وقتی رخ می‌ده که تابع اخیراً ترافیک نداشته، یا باید مقیاس افقی بگیره. ارائه‌دهنده باید کانتینر اجرا بسازه، کد رو بارگذاری کنه، ⁨runtime⁩ زبان رو بالا بیاره، کد مقداردهی اولیه رو اجرا کنه، و بعد درخواست رو هندل کنه.

تو ⁨Warm Start⁩ همون کانتینر موجود دوباره استفاده می‌شه، و درخواست فوری هندل می‌شه. اثر تأخیر می‌تونه از حدود صد میلی‌ثانیه تا چند ثانیه باشه. بسته به بسته و زبان. برای کارهای ناهمزمان پس‌زمینه اغلب قابل قبوله. برای ⁨API⁩های حساس به تأخیر مشتری می‌تونه دردسرساز باشه. اسلاید بعد راه‌های کاهش رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Mitigate
---

<div class="sc-kicker">Mitigation</div>

# Strategies to Minimize Cold Starts

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.95rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.55rem">1</div>
    <div class="sc-card-title" style="font-size:1.05rem">Lightweight Packages</div>
    <div class="sc-card-sub mt-1">Strip unused dependencies and bloated libraries</div>
  </div>
  <div class="sc-card" style="padding:0.95rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.55rem">2</div>
    <div class="sc-card-title" style="font-size:1.05rem">Runtime Selection</div>
    <div class="sc-card-sub mt-1">Node.js, Python, and Go init faster than heavy JVM stacks</div>
  </div>
  <div class="sc-card" style="padding:0.95rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.55rem">3</div>
    <div class="sc-card-title" style="font-size:1.05rem">Lean Initialization</div>
    <div class="sc-card-sub mt-1">Defer expensive SDK setup and DB connections until needed</div>
  </div>
  <div class="sc-card" style="padding:0.95rem 1rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.55rem">4</div>
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Provisioned Concurrency</div>
    <div class="sc-card-sub mt-1">Pre-warm a fixed pool — trades cost for zero cold starts</div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.75rem 1rem; text-align:center; border-color:rgba(251,113,133,0.35)">
  <span style="color:#fda4af; font-weight:700">Trade-off:</span>
  <span style="color:#d5e0ee"> Provisioned Concurrency reintroduces a baseline cost</span>
</div>

<!--
<div dir="rtl" lang="fa">

برای کم کردن ⁨Cold Start⁩ چند تا کار مهندسی مشخص دارید. بسته‌ها رو سبک کنید و وابستگی‌های بلااستفاده رو حذف کنید. ⁨runtime⁩های سریع‌تر مثل ⁨Node.js⁩، ⁨Python⁩، و ⁨Go⁩ رو به ⁨JVM⁩ سنگین ترجیح بدید. مقداردهی اولیه‌ی گرون، ساخت ⁨SDK⁩ و اتصال پایگاه داده، رو تا زمان نیاز عقب بندازید.

⁨Provisioned Concurrency⁩ یه استخر ثابت از نمونه‌های از پیش گرم نگه می‌داره، و برای مسیرهای حیاتی پاسخ فوری می‌ده. ولی هزینه‌ی پایه رو برمی‌گردونه، و فلسفه‌ی خالص «فقط وقتی فعالید پول بدید» رو یه کم مصالحه می‌کنه. انتخاب بین تأخیر کمتر و هزینه‌ی بیکاریه.

</div>
-->

---
layout: default
class: sc
section: DB Problem
---

<div class="sc-kicker">Downstream</div>

# Downstream Bottlenecks: The Database Dilemma

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <rect x="150" y="30" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <rect x="260" y="30" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <rect x="370" y="30" width="90" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="250" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">2,000 Lambda instances</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="85" :y1="100" :x2="460" :y2="180" color="#fb7185" :width="1.6" />
    <ScArrow :x1="195" :y1="100" :x2="460" :y2="180" color="#fb7185" :width="1.6" />
    <ScArrow :x1="305" :y1="100" :x2="460" :y2="180" color="#fb7185" :width="1.6" />
    <ScArrow :x1="415" :y1="100" :x2="460" :y2="180" color="#fb7185" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="db" :x="460" :y="220" :scale="0.85" label="PostgreSQL ~300 max" :labelSize="13" />
    <rect x="580" y="160" width="300" height="100" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="730" y="200" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Connection exhaustion</text>
    <text x="730" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">dropped queries · crashes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یکی از خطرناک‌ترین تله‌های ⁨serverless⁩، ناهماهنگی مقیاس پایین‌دسته. تابع‌ها می‌تونن تو چند ثانیه به دو هزار نمونه‌ی موازی برسن، و هر کدوم یه اتصال مستقیم به پایگاه داده باز کنن.

⁨PostgreSQL⁩ یا ⁨MySQL⁩ سنتی معمولاً فقط چند صد اتصال همزمان رو تحمل می‌کنن. مثلاً حدود سیصد برای خیلی از تنظیمات. نتیجه اینه. تموم شدن اتصال‌ها، افت ⁨query⁩ها، و حتی از کار افتادن پایگاه داده تو اوج ترافیک. مقیاس تابع آسونه. مقیاس اتصال رابطه‌ای نه. اسلاید بعد راه‌حل‌های معماری رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: DB Fix
---

<div class="sc-kicker">Protection</div>

# Solving Connection Exhaustion

<svg viewBox="0 0 920 200" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="120" y="30" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2,000 short requests</text>
    <rect x="40" y="45" width="50" height="28" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <rect x="100" y="45" width="50" height="28" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <rect x="160" y="45" width="50" height="28" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="60" :x2="300" :y2="60" color="#5eead4" :width="2.2" flow />
    <rect x="310" y="30" width="180" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="400" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">RDS Proxy</text>
    <text x="400" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">~100 reused conns</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="500" :y1="65" :x2="580" :y2="65" color="#f4c14a" :width="2.2" flow />
    <ScGlyph kind="db" :x="650" :y="65" :scale="0.7" label="PostgreSQL" :labelSize="12" />
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.85rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#99f6e4">Connection Poolers</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">RDS Proxy, PgBouncer — small persistent pool for thousands of functions</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#bae6fd">API Datastores</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">DynamoDB — built for massive elastic scaling</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#fde68a">Cap &amp; Buffer</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem">Reserved concurrency or SQS to smooth spikes</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا مسیر اصلی برای محافظت از پایگاه داده دارید. اول، پولر اتصال مثل ⁨AWS RDS Proxy⁩ یا ⁨PgBouncer⁩، که هزاران درخواست کوتاه رو روی حدود صد اتصال پایدار ⁨multiplex⁩ می‌کنه. دوم، داده‌فروش مبتنی بر ⁨HTTP/API⁩ مثل ⁨DynamoDB⁩، که از اول برای مقیاس الاستیک طراحی شده.

سوم، سقف همزمانی رزروشده، یا بافر صف ⁨SQS⁩، تا اوج ترافیک به جریان پایدار تبدیل بشه. انتخاب بستگی داره به اینکه چقدر به ⁨SQL⁩ وابسته‌اید، و چقدر می‌خواید اسپایک رو صاف کنید. نه اینکه فقط تابع رو آزاد بذارید مقیاس بشه.

</div>
-->

---
layout: default
class: sc
section: Sync Chain
---

<div class="sc-kicker">Anti-Pattern</div>

# Anti-Pattern: Synchronous Function Chaining

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card bad" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Bad: A → B → C waiting</div>
    <svg viewBox="0 0 400 160" class="sc-svg mt-2">
      <g class="sc-in" style="--d:.08s">
        <rect x="20" y="50" width="90" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" />
        <text x="65" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">A</text>
        <ScArrow :x1="120" :y1="75" :x2="160" :y2="75" color="#fb7185" :width="2" />
        <rect x="170" y="50" width="90" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" />
        <text x="215" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">B</text>
        <ScArrow :x1="270" :y1="75" :x2="310" :y2="75" color="#fb7185" :width="2" />
        <rect x="320" y="50" width="60" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" />
        <text x="350" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">C</text>
      </g>
      <text x="200" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">latency · multi-billing · cascade</text>
    </svg>
  </div>
  <div class="sc-card good" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Better: Decouple with queues</div>
    <svg viewBox="0 0 400 160" class="sc-svg mt-2">
      <g class="sc-in" style="--d:.08s">
        <rect x="20" y="50" width="80" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
        <text x="60" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">A</text>
        <ScArrow :x1="110" :y1="75" :x2="155" :y2="75" color="#d8b4fe" :width="2" dashed label="msg" :ly="-12" :labelSize="11" />
        <ScGlyph kind="queue" :x="195" :y="75" :scale="0.55" />
        <ScArrow :x1="235" :y1="75" :x2="285" :y2="75" color="#34d399" :width="2" dashed />
        <rect x="295" y="50" width="80" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
        <text x="335" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">B</text>
      </g>
      <text x="200" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">A finishes · queue triggers B</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هیچ‌وقت تابع‌های ⁨serverless⁩ رو به‌صورت همزمان روی ⁨HTTP⁩ به هم زنجیر نکنید. اگه ⁨A⁩ منتظر ⁨B⁩ بمونه، و ⁨B⁩ منتظر ⁨C⁩ بمونه، تأخیر جمع می‌شه. برای سه تابعِ در حال انتظار هزینه می‌دید. تله‌ی صورتحساب دو برابر و سه برابر. و شکست ⁨C⁩ کل زنجیره رو می‌شکنه.

بهتره ⁨A⁩ پیام رو تو صف بذاره و تموم بشه. صف بعداً ⁨B⁩ رو راه بندازه. جداسازی رویدادمحور، تأخیر انباشته و صورتحساب بیکاری رو کم می‌کنه، و شکست‌ها رو محدودتر نگه می‌داره. برای فرایندهای چندمرحله‌ای ساخت‌یافته، ارکستراتور رو اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Orchestration
---

<div class="sc-kicker">Workflows</div>

# Orchestrating Complex Workflows

<div class="sc-lead"><b>Problem:</b> Order → Payment → Inventory → Shipping</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="120" height="55" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="100" y="102" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="170" :y1="98" :x2="230" :y2="98" color="#f4c14a" :width="2" flow />
    <rect x="240" y="70" width="120" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="300" y="102" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Payment</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="370" :y1="80" :x2="430" :y2="50" color="#34d399" :width="2" />
    <ScArrow :x1="370" :y1="115" :x2="430" :y2="160" color="#fb7185" :width="2" />
    <rect x="440" y="20" width="150" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="515" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Stock OK → Ship</text>
    <rect x="440" y="140" width="150" height="50" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="515" y="170" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Fail → Compensate</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="650" y="50" width="240" height="120" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="770" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Orchestrators</text>
    <text x="770" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Step Functions</text>
    <text x="770" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Durable Functions</text>
    <text x="770" y="165" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Cloud Workflows</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="justify-content:center">
  <span class="sc-chip teal" style="font-size:0.85rem">State machines</span>
  <span class="sc-chip" style="font-size:0.85rem">Retries &amp; timeouts</span>
  <span class="sc-chip gold" style="font-size:0.85rem">Visual debugging</span>
</div>

<!--
<div dir="rtl" lang="fa">

منطق چندمرحله‌ی بیزنس، سفارش، پرداخت، موجودی، ارسال، رو نباید با فراخوانی تودرتوی ⁨Lambda⁩ بنویسید. سرویس‌های ارکستراسیون مثل ⁨AWS Step Functions⁩، ⁨Azure Durable Functions⁩، و ⁨Google Cloud Workflows⁩ ماشین حالت رو مدیریت می‌کنن. تلاش مجدد، زمان انتظار، و خطا رو خودکار می‌کنن. و دیباگ بصری و منطق جبران فراهم می‌کنن.

نکته‌ی مهم اقتصادی. تو حالت‌های انتظار معمولاً برای محاسبه‌ی بیکار، مثل تابع در حال انتظار، هزینه نمی‌دید. ارکستراتور وضعیت رو نگه می‌داره، و مرحله‌ی بعد رو وقتی آماده‌اید راه می‌ندازه. بدون زنجیره‌ی شکننده‌ی همزمان.

</div>
-->

---
layout: default
class: sc
section: Resilience
---

<div class="sc-kicker">Resilience &amp; Security</div>

# Resilience &amp; Security Essentials

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card" style="padding:1.1rem 1.1rem; border-color:rgba(165,180,252,0.4)">
    <div class="sc-chip" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.6rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe">Idempotency</div>
    <div class="sc-card-title" style="font-size:1.1rem">Idempotent Handlers</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>Brokers guarantee at-least-once delivery</li>
      <li>Retries happen — no double charges</li>
      <li>Use idempotency tokens / unique keys</li>
      <li>Queues need dead-letter queues (DLQs)</li>
    </ul>
  </div>
  <div class="sc-card" style="padding:1.1rem 1.1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem; margin-bottom:0.6rem">IAM</div>
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Least Privilege</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>Fine-grained IAM roles per function</li>
      <li>Resize fn: specific S3 buckets only</li>
      <li>Never grant drop-table rights</li>
      <li>Limit blast radius on compromise</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو تا عادت عملیاتی حیاتی رو فراموش نکنید. اول، کارگزارهای ابری تحویل ⁨at-least-once⁩ می‌دن. پس تلاش مجدد رخ می‌ده، و هندلر باید ⁨idempotent⁩ باشه تا شارژ دوبل یا ایمیل تکراری ساخته نشه. با توکن ⁨idempotency⁩، یا کلید ⁨transaction⁩ یکتا. صف‌ها هم به ⁨DLQ⁩ نیاز دارن تا پیام‌های خراب گیر نکنن.

دوم، اصل حداقل اختیار. برای هر تابع نقش ⁨IAM⁩ جدا و محدود. تابع تغییر اندازه‌ی تصویر فقط باید باکت‌های مشخص ⁨S3⁩ رو بخونه و بنویسه. نه اینکه جدول پایگاه داده رو حذف کنه. این شعاع انفجار رو، اگه آسیب‌پذیری پیش بیاد، محدود می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Operations</div>

# Debugging Without Servers

<div class="sc-lead"><b>No SSH · no local server logs</b> · requests hop across managed services</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="60" width="140" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="90" y="92" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">API Gateway</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="170" :y1="88" :x2="220" :y2="88" color="#f4c14a" :width="2" flow />
    <rect x="230" y="60" width="110" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="285" y="92" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Lambda</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="350" :y1="88" :x2="400" :y2="88" color="#d8b4fe" :width="2" flow />
    <ScGlyph kind="queue" :x="450" :y="88" :scale="0.55" label="SQS" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="500" :y1="88" :x2="550" :y2="88" color="#34d399" :width="2" flow />
    <ScGlyph kind="worker" :x="600" :y="88" :scale="0.55" label="Worker" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="650" :y1="88" :x2="700" :y2="88" color="#f4c14a" :width="2" flow />
    <ScGlyph kind="db" :x="760" :y="88" :scale="0.55" label="DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="150" width="680" height="40" rx="10" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Shared Request ID / Correlation ID across the path</text>
  </g>
</svg>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card" style="padding:0.8rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem">Distributed Tracing</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">X-Ray · OpenTelemetry</div>
  </div>
  <div class="sc-card" style="padding:0.8rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem">Centralized Logging</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Structured JSON + IDs</div>
  </div>
  <div class="sc-card" style="padding:0.8rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem">Cloud Metrics</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Duration · Throttles · Errors</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دیباگ ⁨serverless⁩ با ⁨SSH⁩ به ماشین و خوندن لاگ محلی ممکن نیست. درخواست از ⁨API Gateway⁩ می‌ره به ⁨Lambda⁩، صف ⁨SQS⁩، ورکر، و پایگاه داده. بدون ردیابی توزیع‌شده، سفر یه خطای واحد رو نمی‌تونید بازسازی کنید.

سه‌گانه‌ی مشاهده‌پذیری رو جدی بگیرید. ردیابی توزیع‌شده با ⁨AWS X-Ray⁩ یا ⁨OpenTelemetry⁩. لاگ متمرکز ساخت‌یافته‌ی ⁨JSON⁩ با ⁨Correlation/Request ID⁩ مشترک. و متریک‌های ابری مثل مدت، ⁨throttle⁩، و نرخ خطا. شناسه‌ی همبستگی رو تو همه‌ی پاکت‌های رویداد تزریق کنید، تا مسیر کامل قابل پیگیری بمونه.

</div>
-->

---
layout: default
class: sc
section: Lock-In
---

<div class="sc-kicker">Trade-Off</div>

# The Trade-Off: Vendor Lock-In

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card" style="padding:1rem 1.1rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fda4af">Deep Cloud Integration</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>Proprietary event bindings (S3, DynamoDB, EventBridge)</li>
      <li>Migration across AWS / Azure / GCP needs rewrites</li>
    </ul>
  </div>
  <div class="sc-card good" style="padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Mitigation Strategies</div>
    <ul class="mt-3 list-tight" style="font-size:0.95rem">
      <li>Hexagonal architecture: pure logic vs. adapters</li>
      <li>IaC: Terraform, AWS CDK, Serverless Framework</li>
    </ul>
  </div>
</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="80" y="30" width="280" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="220" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Core Business Logic</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="370" :y1="70" :x2="450" :y2="70" color="#94a3b8" :width="2" />
    <rect x="460" y="20" width="180" height="45" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="550" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Lambda adapter</text>
    <rect x="460" y="80" width="180" height="45" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="550" y="108" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Cloud SDK wiring</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="740" y="75" fill="#93a6bd" style="font-size:13px">keep core portable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قفل فروشنده رو روراست بپذیرید. ⁨Serverless⁩ عمیق به ⁨API⁩های بومی ابر گره می‌خوره. اتصال رویداد ⁨S3⁩، ⁨DynamoDB⁩، ⁨EventBridge⁩، و مشابه. مهاجرت بین ⁨AWS⁩، ⁨Azure⁩، و ⁨GCP⁩ معمولاً بازنویسی معماری می‌خواد، نه فقط جابه‌جایی فایل.

کم کردن ریسک با مرزهای تمیز ممکنه. معماری شش‌ضلعی منطق خالص بیزنس رو از هندلرهای تریگر ابر جدا می‌کنه. و ⁨Infrastructure as Code⁩ با ⁨Terraform⁩، ⁨AWS CDK⁩، یا ⁨Serverless Framework⁩ زیرساخت رو تکرارپذیر نگه می‌داره. منطق بیزنس رو قابل حمل نگه دارید، حتی اگه زیرساخت عوض بشه.

</div>
-->

---
layout: default
class: sc
section: Containers
---

<div class="sc-kicker">Evolution</div>

# Serverless Evolution: Serverless Containers

<div class="sc-lead"><b>Tools:</b> Google Cloud Run · AWS Fargate</div>

<table class="sc-table mt-2" style="font-size: 0.86rem">
  <thead>
    <tr>
      <th>Aspect</th>
      <th>FaaS (Lambda)</th>
      <th>Serverless Containers</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Unit</td>
      <td>Function handler</td>
      <td>Container image</td>
    </tr>
    <tr>
      <td>Concurrency</td>
      <td>1 req / instance typical</td>
      <td>Multi-concurrency per instance</td>
    </tr>
    <tr>
      <td>Duration</td>
      <td>Max ~15 minutes</td>
      <td>Longer runs supported</td>
    </tr>
    <tr>
      <td>Runtime</td>
      <td>Platform-managed</td>
      <td>Any runtime / library</td>
    </tr>
    <tr>
      <td>Idle</td>
      <td>Rapid scale-to-zero</td>
      <td>Same operating model</td>
    </tr>
  </tbody>
</table>

<div class="sc-card mt-3" style="padding:0.75rem 1rem; text-align:center">
  <span style="color:#99f6e4; font-weight:700">Takeaway:</span>
  <span style="color:#d5e0ee"> Serverless is an operating model — not just a function.</span>
</div>

<!--
<div dir="rtl" lang="fa">

تعریف ⁨serverless⁩ رو فراتر از ⁨AWS Lambda⁩ ببرید. ⁨Google Cloud Run⁩ و ⁨AWS Fargate⁩ همون مزیت‌های عملیاتی رو می‌دن. بدون مدیریت سیستم‌عامل، کشش خودکار، پرداخت بر اساس استفاده. ولی محدودیت‌های کلاسیک تابع رو برمی‌دارن. سقف زمان، یه درخواست در هر نمونه، و محدودیت بسته‌بندی.

واحد استقرار تصویر کانتینره. می‌تونید چند درخواست همزمان روی یه نمونه داشته باشید، اجراهای طولانی‌تر رو پوشش بدید، و هر ⁨runtime⁩ یا کتابخونه‌ای رو بیارید. پیام کلیدی اینه. ⁨Serverless⁩ یه مدل عملیاتیِ، نه فقط یه هندلر تابع.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Matrix</div>

# Architectural Decision Matrix

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="15" width="420" height="270" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Excellent Fit</text>
    <text x="240" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Event-driven workloads</text>
    <text x="240" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Uploads · webhooks · streams</text>
    <text x="240" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Unpredictable / spiky traffic</text>
    <text x="240" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Scheduled background jobs</text>
    <text x="240" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Fast prototyping · small teams</text>
    <text x="240" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Avoid heavy DevOps overhead</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="15" width="410" height="270" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="685" y="55" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Weaker Fit</text>
    <text x="685" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">High-throughput 24/7 steady load</text>
    <text x="685" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Heavy compute &gt; 15 minutes</text>
    <text x="685" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">ML model training</text>
    <text x="685" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Ultra-low guaranteed latency</text>
    <text x="685" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Cold-start–sensitive paths</text>
    <text x="685" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Dedicated often wins</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Serverless⁩ رو وقتی انتخاب کنید که سرعت عملیاتی و ترافیک نامنظم ارزشش رو داشته باشه. بارهای رویدادمحور مثل آپلود فایل، ⁨webhook⁩، و استریم. ترافیک غیرقابل‌پیش‌بینی یا اسپایکی. کارهای زمان‌بندی‌شده. و تیم‌های کوچیکی که می‌خوان سربار ⁨DevOps⁩ رو کم کنن.

برای بار پایدار پرتوان شبانه‌روزی، محاسبه‌ی سنگین بیش از پانزده دقیقه مثل آموزش مدل، یا مسیرهایی که تأخیر تضمینی زیر ده میلی‌ثانیه می‌خوان و به ⁨Cold Start⁩ حساس‌ان، تناسب ضعیف‌تره. کانتینر یا سرور اختصاصی اغلب منطقی‌تره. انتخاب ⁨serverless⁩ یه بهینه‌سازیِ. پیش‌فرض همه‌جا نیست.

</div>
-->

---
layout: default
class: sc
section: Takeaways
---

<div class="sc-kicker">Takeaways</div>

# Architecture in Practice: Key Takeaways

<div class="sc-grid-2 mt-1" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.95rem">1 · Delegate ops</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem">Management, scaling, and idle cost shift to the cloud</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.95rem">2 · Design for events</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem">Stateless, event-driven, and idempotent handlers</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.95rem">3 · Protect downstream</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem">Poolers, queues, and reserved concurrency caps</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div style="color:#fde68a; font-weight:800; font-size:0.95rem">4 · Embrace hybrid</div>
    <div class="sc-card-sub mt-1" style="font-size:0.9rem">Containers for steady core · serverless for event edges</div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="280" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="180" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Steady core</text>
    <text x="180" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">containers / servers</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="340" :y1="65" :x2="400" :y2="65" color="#f4c14a" :width="2.2" />
    <rect x="410" y="20" width="280" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="550" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Event edges</text>
    <text x="550" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">FaaS + managed services</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="720" y="30" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="800" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Hybrid</text>
  </g>
</svg>

<div class="text-center mt-2" style="font-size:1.05rem; color:#eaf0f8; font-weight:600">What parts of your monolith or microservices could become serverless today?</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. ⁨Serverless⁩ مدیریت سرور، مقیاس، و هزینه‌ی بیکاری رو به ابر می‌سپاره. ولی طراحی باید بدون‌حالت، رویدادمحور، و ⁨idempotent⁩ باشه. پایین‌دست رو با پولر اتصال، صف، و سقف همزمانی محافظت کنید. واقعیت عملی اغلب هیبریده. هسته‌ی پایدار روی کانتینر، لبه‌های رویدادمحور روی ⁨serverless⁩.

از خودتون بپرسید. کدوم بخش‌های مونولیت، یا میکروسرویس‌های فعلی‌تون، امروز می‌تونن ⁨serverless⁩ بشن؟ جواب باید به الگوی ترافیک و نیاز عملیاتی وصل باشه. نه به مد معماری. مرسی که تا آخر موندید.

</div>
-->
