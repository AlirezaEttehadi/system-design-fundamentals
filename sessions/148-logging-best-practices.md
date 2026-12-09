---
theme: default
title: Logging Best Practices
info: |
  Logging Best Practices: Write logs that help during production incidents —
  System Design Fundamentals, Session 148. A Persian-narrated educational
  video covering the 2 a.m. payment incident, structured JSON fields, shared
  schemas, log levels, request and service context, correlation IDs,
  sensitive-data redaction, noise reduction, performance and async logging,
  centralized shipping, sampling, retention tiers, and metrics vs logs.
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
  ogTitle: Logging Best Practices
  ogDescription: Write logs that help during production incidents
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 148</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Site Reliability</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Logging Best<br>Practices<br><span style="color:#f4c14a">Useful Under Pressure</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Write logs that help during production incidents
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="115" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Vague · sparse</text>
    <text x="345" y="28" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Noisy · buried</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="42" width="190" height="200" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="2" />
    <text x="115" y="78" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700" class="sc-mono">ERROR Something</text>
    <text x="115" y="100" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700" class="sc-mono">went wrong</text>
    <text x="115" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no order · no user</text>
    <text x="115" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no duration · no type</text>
    <text x="115" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2 a.m. · stuck</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="250" y="42" width="190" height="200" rx="14" fill="rgba(251,146,60,0.08)" stroke="#fb923c" stroke-width="2" />
    <text x="345" y="72" text-anchor="middle" fill="#fdba74" style="font-size:11px" class="sc-mono">INFO ok</text>
    <text x="345" y="94" text-anchor="middle" fill="#fdba74" style="font-size:11px" class="sc-mono">INFO ok</text>
    <text x="345" y="116" text-anchor="middle" fill="#fdba74" style="font-size:11px" class="sc-mono">DEBUG …</text>
    <text x="345" y="138" text-anchor="middle" fill="#fdba74" style="font-size:11px" class="sc-mono">INFO ok</text>
    <text x="345" y="160" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800" class="sc-mono">ERROR timeout</text>
    <text x="345" y="182" text-anchor="middle" fill="#fdba74" style="font-size:11px" class="sc-mono">INFO ok</text>
    <text x="345" y="210" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">signal drowned</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌وهشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز بهترین روش‌های لاگ‌نویسی است: چطور لاگ‌هایی بنویسیم که وسط حادثه‌ی پروداکشن واقعاً کمک کنند، نه اینکه یا خالی باشند یا ما را غرق کنند.

فرض کنید ساعت دو بامداد است و پرداخت‌ها شکست می‌خورند. یک تیم فقط می‌بیند «Something went wrong»—بدون سفارش، بدون کاربر، بدون نوع خطا. تیم دیگر هزاران خط ⁨INFO⁩ و ⁨DEBUG⁩ دارد و همان ⁨timeout⁩ مهم زیر نویز دفن شده. در حدود چهارده دقیقه، ساختار، سطح‌ها، زمینه، همبستگی، محرمانگی، نویز، کارایی، مرکزیت، نمونه‌برداری و نگه‌داری را مرور می‌کنیم تا لاگ‌ها قابل‌اقدام باشند.

</div>
-->

---
layout: default
class: sc
section: Quality Test
---

<div class="sc-kicker">One-Line Test</div>

# What Should One Log Entry Tell You?

<div class="sc-lead">If this were the only line during an incident, could you understand what happened?</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Vague</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.85rem; color:#d5e0ee">ERROR Something went wrong</div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">No service · no order · no cause</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Useful</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.72rem; line-height:1.45; color:#d5e0ee">
      <div>{"level":"ERROR","service":"payment",</div>
      <div>&nbsp;"order_id":"9182","error_type":"Timeout",</div>
      <div>&nbsp;"duration_ms":3200,"message":"Payment charge failed"}</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

آزمون عملی کیفیت یک خط لاگ خیلی ساده است: اگر وسط حادثه فقط همین یک خط را ببینید، می‌فهمید چه شده؟ جمله‌ی «Something went wrong» تقریباً هیچ کمکی نمی‌کند؛ نه سرویس را می‌گوید، نه سفارش را، نه نوع خطا را.

در مقابل، یک رکورد ساخت‌یافته با سرویس پرداخت، شناسه‌ی سفارش، نوع ⁨Timeout⁩، مدت‌زمان، و پیام ثابت «Payment charge failed» به پاسخ‌دهنده جهت می‌دهد. هدف زیبایی جمله نیست؛ هدف این است که در فشار، از یک خط بفهمید کجا و چرا شکسته است. این آزمون را در بقیه‌ی جلسه به‌عنوان معیار نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Structure</div>

# Structured Logs Are Searchable

<div class="sc-lead">Named fields beat fragile regex over changing prose</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Plain sentence</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; line-height:1.45; color:#d5e0ee">
      payment failed for order 9182 after 2 retries due to timeout
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#fdba74">Regex breaks when wording changes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Named JSON fields</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.75rem; line-height:1.5; color:#d5e0ee">
      <div>{"service":"payment","order_id":"9182",</div>
      <div>&nbsp;"error_type":"timeout","retries":2}</div>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem; color:#a7f3d0">Indexed · queryable</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.22s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.92rem">Queries: payment-service timeouts last hour · all entries for one order</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمله‌ی آزاد برای انسان خوانا است، ولی برای ماشین شکننده. اگر بخواهید با ⁨regex⁩ از متن «payment failed for order…» شناسه‌ی سفارش را بکشید، با کمی تغییر در کلمه‌بندی، استخراج می‌شکند.

لاگ ساخت‌یافته—معمولاً ⁨JSON⁩ با فیلدهای نام‌دار—همان داده را به‌صورت فیلد ایندکس‌پذیر نگه می‌دارد. آن‌وقت می‌توانید دقیق بپرسید: ⁨timeout⁩های سرویس پرداخت در یک ساعت اخیر، یا همه‌ی خطوط مربوط به یک سفارش. در حادثه، قدرت جست‌وجو مهم‌تر از زیبایی نثر است.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Consistency</div>

# Consistent Field Names Across Services

<div class="sc-lead">Three spellings of the same idea make cross-service search harder</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="160" height="70" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="120" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800" class="sc-mono">user_id</text>
    <text x="120" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">order-service</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="240" y="40" width="160" height="70" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
    <text x="320" y="70" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800" class="sc-mono">userId</text>
    <text x="320" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">payment-service</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="440" y="40" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="520" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800" class="sc-mono">uid</text>
    <text x="520" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">email-worker</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="120" :y1="120" :x2="320" :y2="165" color="#3a4d68" :width="2" />
    <ScArrow :x1="320" :y1="120" :x2="320" :y2="165" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="120" :x2="320" :y2="165" color="#3a4d68" :width="2" />
    <rect x="200" y="175" width="240" height="60" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="320" y="212" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800" class="sc-mono">user_id</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="520" y="175" width="360" height="60" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="700" y="212" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Shared schema · shared logging library</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر یک سرویس ⁨user_id⁩ بنویسد، یکی ⁨userId⁩، و دیگری ⁨uid⁩، جست‌وجوی بین‌سرویسی سخت می‌شود؛ مجبورید چند کوئری بزنید یا داده را نرمال کنید. همان مفهوم باید یک نام توافقی داشته باشد.

یک اسکیمای مشترک فیلدها را ثابت می‌کند، و یک کتابخانه‌ی لاگ مشترک کمک می‌کند تیم‌ها همان قرارداد را رعایت کنند—نه اینکه هر سرویس قرارداد خودش را اختراع کند. ثبات نام‌گذاری، پیش‌نیاز جست‌وجوی سریع در حادثه است.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Schema</div>

# A Practical Logging Schema

<div class="sc-lead">Always-on common fields · conditional fields when relevant</div>

<table class="sc-table mt-2">
  <thead>
    <tr>
      <th>Field</th>
      <th>Role</th>
      <th>When</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s"><td class="sc-mono">timestamp</td><td>When it happened</td><td style="color:#a7f3d0">Always</td></tr>
    <tr class="sc-in" style="--d:.07s"><td class="sc-mono">level</td><td>Severity</td><td style="color:#a7f3d0">Always</td></tr>
    <tr class="sc-in" style="--d:.1s"><td class="sc-mono">service</td><td>Which service</td><td style="color:#a7f3d0">Always</td></tr>
    <tr class="sc-in" style="--d:.13s"><td class="sc-mono">environment</td><td>prod / staging</td><td style="color:#a7f3d0">Always</td></tr>
    <tr class="sc-in" style="--d:.16s"><td class="sc-mono">message</td><td>Stable short text</td><td style="color:#a7f3d0">Always</td></tr>
    <tr class="sc-in" style="--d:.19s"><td class="sc-mono">trace_id</td><td>Correlation</td><td style="color:#fde68a">When in a request</td></tr>
    <tr class="sc-in" style="--d:.22s"><td class="sc-mono">user_id</td><td>Who</td><td style="color:#fde68a">When relevant</td></tr>
    <tr class="sc-in" style="--d:.25s"><td class="sc-mono">error_type</td><td>Exception class</td><td style="color:#fde68a">On failures</td></tr>
    <tr class="sc-in" style="--d:.28s"><td class="sc-mono">duration_ms</td><td>Latency</td><td style="color:#fde68a">Timed operations</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

یک اسکیمای عملی معمولاً چند فیلد را همیشه دارد: ⁨timestamp⁩، ⁨level⁩، ⁨service⁩، ⁨environment⁩، و ⁨message⁩. بقیه وقتی معنا دارند اضافه می‌شوند: ⁨trace_id⁩ برای درخواست، ⁨user_id⁩ وقتی مرتبط است، ⁨error_type⁩ روی شکست، و ⁨duration_ms⁩ برای عملیات زمان‌دار.

لازم نیست هر خط همه‌ی فیلدها را داشته باشد؛ مهم این است که فیلدهای مشترک همیشه هم‌نام و حاضر باشند، و فیلدهای شرطی فقط وقتی پر شوند که واقعاً کمک کنند. همین قرارداد، داشبورد و جست‌وجو را قابل‌اعتماد می‌کند.

</div>
-->

---
layout: default
class: sc
section: Levels
---

<div class="sc-kicker">Levels</div>

# Choose Log Levels by Meaning

<div class="sc-lead">Four common levels cover most cases · some libraries also add FATAL and TRACE</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#93a6bd">DEBUG</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Diagnostic detail for investigation</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#bae6fd">cache miss key=sku-44</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">INFO</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Normal meaningful events</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#bae6fd">order created order_id=9182</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">WARN</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Unusual but handled</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#bae6fd">retry 2/3 payment timeout</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">ERROR</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Needs attention / action</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#bae6fd">payment charge failed</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار سطح میانی برای اکثر کارها کافی است. ⁨DEBUG⁩ جزئیات تشخیصی است؛ معمولاً برای تحقیق موقت. ⁨INFO⁩ رویداد عادی ولی معنادار است—مثل ساخته شدن سفارش. ⁨WARN⁩ وضعیت غیرعادی ولی مدیریت‌شده است—مثل ⁨retry⁩ که هنوز موفق می‌شود. ⁨ERROR⁩ جایی است که توجه یا اقدام لازم است.

بعضی کتابخانه‌ها ⁨FATAL⁩ و ⁨TRACE⁩ هم دارند، ولی همین چهار سطح وسط معمولاً پوشش اصلی را می‌دهند. مهم معنای سطح است، نه تعداد برچسب‌ها: هر خط باید بگوید این رویداد چقدر جدی است.

</div>
-->

---
layout: default
class: sc
section: Levels
---

<div class="sc-kicker">Production Threshold</div>

# Set Production Levels Deliberately

<div class="sc-lead">Default INFO and above · temporary focused DEBUG for investigation</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="400" height="200" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="240" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Normal production</text>
    <text x="120" y="120" fill="#93a6bd" style="font-size:13px" class="sc-mono">DEBUG</text>
    <text x="280" y="120" fill="#fecaca" style="font-size:13px" font-weight="700">off</text>
    <text x="120" y="155" fill="#bae6fd" style="font-size:13px" class="sc-mono">INFO</text>
    <text x="280" y="155" fill="#a7f3d0" style="font-size:13px" font-weight="700">on</text>
    <text x="120" y="190" fill="#fde68a" style="font-size:13px" class="sc-mono">WARN / ERROR</text>
    <text x="280" y="190" fill="#a7f3d0" style="font-size:13px" font-weight="700">on</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="400" height="200" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="680" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Focused investigation</text>
    <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Raise DEBUG on one service</text>
    <text x="680" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">narrow window · then lower again</text>
    <text x="680" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">volume stays intentional</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آستانه‌ی سطح در پروداکشن حجم و جزئیات را کنترل می‌کند. رایج است که ⁨INFO⁩ و بالاتر همیشه روشن باشند و ⁨DEBUG⁩ خاموش بماند تا دیسک و ایندکس پر نشود.

وقتی لازم است، ⁨DEBUG⁩ را موقتاً برای یک سرویس مشخص روشن می‌کنید، تحقیق می‌کنید، و دوباره پایین می‌آورید. هدف این نیست که همیشه همه‌چیز را ببینید؛ هدف این است که جزئیات را وقتی و جایی روشن کنید که واقعاً به تشخیص کمک می‌کند.

</div>
-->

---
layout: default
class: sc
section: Levels
---

<div class="sc-kicker">Decision Rule</div>

# Not Every Failure Is an ERROR

<div class="sc-lead">Action needed? Unusual but handled? Or a normal meaningful event?</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="35" width="270" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="165" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Wrong password</text>
    <text x="165" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">expected · usually INFO</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="325" y="35" width="270" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Retry succeeds</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">unusual · handled → WARN</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="620" y="35" width="270" height="100" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="755" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Payment cannot process</text>
    <text x="755" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">needs action → ERROR</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="120" y="170" width="680" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="205" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Noisy ERROR volume desensitizes responders</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اشتباه تایپ رمز عبور معمولاً رفتار مورد انتظار کاربر است، نه خطای برنامه—پس معمولاً ⁨ERROR⁩ نیست. اگر ⁨retry⁩ موفق شود، وضعیت غیرعادی ولی مدیریت‌شده است و ⁨WARN⁩ مناسب‌تر است. وقتی پرداخت واقعاً قابل‌پردازش نیست و اقدام لازم است، ⁨ERROR⁩ درست است.

قاعده این است: اقدام لازم است؟ غیرعادی ولی مدیریت شده؟ یا رویداد عادی معنادار؟ اگر همه‌چیز را ⁨ERROR⁩ کنید، هشدارها و داشبوردها پر سروصدا می‌شوند و تیم به مشکلات واقعی بی‌حس می‌شود. سطح نادرست، گران‌تر از لاگ کم است.

</div>
-->

---
layout: default
class: sc
section: Context
---

<div class="sc-kicker">Context</div>

# Add Service and Request Context

<div class="sc-lead">Service-wide facts on every line · request facts on that request’s lines</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Service-wide</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.85rem; line-height:1.55">
      <div>service = payment</div>
      <div>version = 2.14.3</div>
      <div>environment = prod</div>
      <div>host / container</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#99f6e4">Request-specific</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.85rem; line-height:1.55">
      <div>request_id / trace_id</div>
      <div>user_id when relevant</div>
      <div>order_id (main entity)</div>
    </div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.22s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.92rem">Version context helps confirm whether failures began with a deployment</div>
</div>

<!--
<div dir="rtl" lang="fa">

دو لایه‌ی زمینه داریم. زمینه‌ی سرویس روی تقریباً همه‌ی خطوط می‌آید: نام سرویس، نسخه‌ی دیپلوی‌شده، محیط، و میزبان یا کانتینر. زمینه‌ی درخواست فقط به همان درخواست تعلق دارد: شناسه‌ی درخواست، ⁨user_id⁩ وقتی مرتبط است، و موجودیت اصلی مثل ⁨order_id⁩.

نسخه مهم است چون کمک می‌کند ببینید آیا شکست‌ها با یک دیپلوی شروع شده‌اند یا نه. بدون این زمینه، حتی لاگ ساخت‌یافته هم در ناوگان بزرگ گیج‌کننده می‌ماند. فقط مراقب باشید زمینه بهانه‌ای برای لاگ کردن مقادیر حساس نشود.

</div>
-->

---
layout: default
class: sc
section: Context
---

<div class="sc-kicker">Exceptions</div>

# Log Exceptions with Useful Detail

<div class="sc-lead">Preserve diagnostic value — without leaking secrets</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Weak</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.9rem">database error</div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">No type · no stack · no operation</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Useful</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.75rem; line-height:1.5; color:#d5e0ee">
      <div>error_type: TimeoutException</div>
      <div>message: connection timed out</div>
      <div>stack: …PaymentRepo.charge</div>
      <div>op: UPDATE orders SET status…</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

«database error» تقریباً بی‌فایده است. برای اشکال‌زدایی به نوع خطا، پیام استثنا، و ⁨stack trace⁩ نیاز دارید؛ و جایی که مناسب است، جزئیات عملیات شکست‌خورده—مثلاً کوئری یا فراخوانی مرتبط.

این جزئیات را با داده‌ی حساس قاطی نکنید: رمز، توکن، یا اطلاعات شخصی نامرتبط را فقط به‌خاطر «زمینه» لاگ نکنید. هدف حداکثر تشخیص با حداقل افشا است؛ نه انداختن همه‌ی وضعیت داخلی در لاگ.

</div>
-->

---
layout: default
class: sc
section: Correlation
---

<div class="sc-kicker">Correlation</div>

# Correlation IDs Join the Request Journey

<div class="sc-lead">Create at the edge · propagate · include on every related log</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="40" width="130" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="80" y="73" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">API Gateway</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="155" :y1="68" :x2="185" :y2="68" color="#3a4d68" :width="2" />
    <rect x="195" y="40" width="120" height="55" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="255" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Order</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="325" :y1="68" :x2="355" :y2="68" color="#3a4d68" :width="2" />
    <rect x="365" y="40" width="120" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="425" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Payment</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="495" :y1="68" :x2="525" :y2="68" color="#3a4d68" :width="2" />
    <rect x="535" y="40" width="110" height="55" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="590" y="73" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Queue</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="655" :y1="68" :x2="685" :y2="68" color="#3a4d68" :width="2" />
    <rect x="695" y="40" width="200" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="795" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Email worker</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="140" width="760" height="90" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="180" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">request_id = req-7f3a…</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">HTTP headers · message attributes · central search</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Correlation ID⁩ مسیر یک درخواست را بین سرویس‌ها به هم می‌دوزد. معمولاً در ورودی سیستم—مثل ⁨API Gateway⁩—ساخته می‌شود، از طریق هدر ⁨HTTP⁩ یا ویژگی پیام صف منتشر می‌شود، و روی هر لاگ مرتبط در سفارش، پرداخت، صف، و ⁨email worker⁩ می‌آید.

بعد در سیستم مرکزی با همان شناسه همه‌ی خطوط را می‌کشید و داستان کامل درخواست را می‌بینید. بدون این شناسه، لاگ‌های مرکزی فقط توده‌ای از رویدادهای بی‌ربط‌اند. همبستگی، مرکزیت را به روایت قابل‌فهم تبدیل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Correlation
---

<div class="sc-kicker">Scoped Context</div>

# Use Request-Scoped Logging Context

<div class="sc-lead">Attach IDs once · nested functions inherit them · avoid manual threading</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="280" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="200" y="67" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Enter request scope</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="200" :y1="100" :x2="200" :y2="130" color="#3a4d68" :width="2" />
    <rect x="60" y="140" width="280" height="90" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="200" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800" class="sc-mono">request_id set once</text>
    <text x="200" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">library attaches automatically</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="360" :y1="185" :x2="430" :y2="185" color="#3a4d68" :width="2" />
    <rect x="450" y="40" width="420" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="660" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Nested calls</text>
    <text x="660" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:13px" class="sc-mono">handler → service → repo</text>
    <text x="660" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px">each log gets the same ID</text>
    <text x="660" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trace ID can serve as correlation ID</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای پاس دادن دستی شناسه به تک‌تک توابع، خیلی از کتابخانه‌های لاگ زمینه‌ی محدود به درخواست دارند: یک‌بار ⁨request_id⁩ را در اسکوپ می‌گذارید و فراخوانی‌های تو‌در‌تو خودکار همان شناسه را روی لاگ می‌چسبانند.

اگر ⁨distributed tracing⁩ دارید، ⁨trace ID⁩ می‌تواند همان نقش همبستگی را بازی کند—نیازی نیست دو شناسه‌ی موازی اختراع کنید مگر دلیل مشخصی داشته باشید. هدف کاهش خطای انسانی است: شناسه فراموش نشود و همه‌ی خطوط یک درخواست قابل‌جمع باشند.

</div>
-->

---
layout: default
class: sc
section: What to Log
---

<div class="sc-kicker">What to Log</div>

# Log Meaningful System Boundaries

<div class="sc-lead">Events that help reconstruct an incident — not every internal breath</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="30" width="170" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Request</text>
    <text x="105" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">start · status · duration</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <rect x="210" y="30" width="170" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="295" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">External calls</text>
    <text x="295" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">failures · slowness</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="400" y="30" width="170" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="485" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">State changes</text>
    <text x="485" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">order paid · shipped</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="590" y="30" width="150" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="665" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Decisions</text>
    <text x="665" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retry · breaker · cache</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="760" y="30" width="140" height="90" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="830" y="70" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Startup</text>
    <text x="830" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">feature flags</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="100" y="160" width="720" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="197" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Boundaries and decisions reconstruct the story</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چه چیزهایی ارزش لاگ دارند؟ مرزهای سیستم: ورود و اتمام درخواست با وضعیت و مدت؛ فراخوانی‌های خارجی—به‌خصوص شکست یا کندی؛ تغییرات مهم وضعیت؛ تصمیم‌های خودمختار مثل ⁨retry⁩، باز شدن ⁨circuit breaker⁩، یا ⁨fallback⁩ از کش؛ و پیکربندی کلیدی هنگام شروع مثل ⁨feature flag⁩های فعال.

این رویدادها کمک می‌کنند داستان حادثه را بازسازی کنید. لازم نیست هر حلقه‌ی داخلی نفس بکشد و لاگ بدهد؛ تمرکز روی مرزها و تصمیم‌هایی است که رفتار سیستم را عوض می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Redaction
---

<div class="sc-kicker">Sensitive Data</div>

# Protect Secrets and Personal Data

<div class="sc-lead">Logs are often less protected — and more widely copied — than the source database</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="360" height="180" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="2" />
    <text x="220" y="75" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Never log</text>
    <text x="220" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">passwords · API keys</text>
    <text x="220" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">access tokens · session cookies</text>
    <text x="220" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">full card numbers</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="440" y="35" width="440" height="180" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="660" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Handle carefully</text>
    <text x="660" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">email · phone · home address</text>
    <text x="660" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">GDPR · PCI DSS — relevant examples</text>
    <text x="660" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">not legal advice · not universal rules</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هرگز رمز عبور، کلید ⁨API⁩، توکن دسترسی، کوکی نشست، یا شماره‌ی کامل کارت را لاگ نکنید. اطلاعات شخصی مثل ایمیل، تلفن، و آدرس منزل را هم با احتیاط ببینید—گاهی لازم نیست، و گاهی باید محدود یا ماسک شود.

لاگ‌ها اغلب کمتر از پایگاه‌داده محافظت می‌شوند و نسخه‌های بیشتری از آن‌ها کپی و دیده می‌شود. مقرراتی مثل ⁨GDPR⁩ و ⁨PCI DSS⁩ نمونه‌هایی از قواعد مرتبط با داده شخصی و پرداخت‌اند؛ این اشاره حقوقی یا نسخه‌ی اجباری برای همه نیست، فقط یادآوری است که لاگ هم بخشی از سطح حمله‌ی داده است.

</div>
-->

---
layout: default
class: sc
section: Redaction
---

<div class="sc-kicker">Shared Layer</div>

# Redact in the Shared Logging Layer

<div class="sc-lead">Central rules beat relying on every developer to remember every field</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="80" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="122" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">App fields</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="115" :x2="310" :y2="115" color="#f4c14a" :width="2.2" flow />
    <rect x="320" y="40" width="280" height="150" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared redaction</text>
    <text x="460" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">block password / token / api_key</text>
    <text x="460" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">mask card → **** **** **** 4242</text>
    <text x="460" y="176" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">detect Bearer … in free text</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="615" :y1="115" :x2="670" :y2="115" color="#34d399" :width="2.2" flow />
    <rect x="680" y="80" width="200" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="780" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Safe output</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بهتر است ویرایش حساس در لایه‌ی مشترک لاگ انجام شود، نه اینکه به حافظه‌ی هر توسعه‌دهنده وابسته باشید. قوانین می‌توانند نام فیلدهای حساس مثل ⁨password⁩، ⁨token⁩، و ⁨api_key⁩ را مسدود کنند، ارقام کارت را جز چهار رقم آخر ماسک کنند، و الگوی ⁨Bearer⁩ را در متن آزاد تشخیص دهند.

این لایه اشتباهات فردی را کم می‌کند و قرارداد واحدی برای همه‌ی سرویس‌ها می‌سازد. باز هم جایگزین طراحی درست نیست—ولی تور ایمنی قوی‌تری از «لطفاً یادتان باشد لاگ نکنید» است.

</div>
-->

---
layout: default
class: sc
section: Noise
---

<div class="sc-kicker">Noise</div>

# Reduce Noise: Summarize Loops

<div class="sc-lead">One summary beats one million per-record INFO lines</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Per record</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.8rem; line-height:1.5">
      <div>INFO processed item 1</div>
      <div>INFO processed item 2</div>
      <div>INFO processed item …</div>
      <div>INFO processed item 1_000_000</div>
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Summary</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.82rem; line-height:1.55">
      <div>processed=998_412</div>
      <div>failed=1_588</div>
      <div>duration_ms=84200</div>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Same ops value · far less volume</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در حلقه‌های بزرگ، یک خط ⁨INFO⁩ برای هر رکورد هم حجم را منفجر می‌کند و هم سیگنال را دفن می‌کند. به‌جای آن یک خلاصه بنویسید: چند تا پردازش شد، چند تا شکست خورد، و چقدر طول کشید.

این خلاصه هنوز ارزش عملیاتی دارد—می‌فهمید ⁨job⁩ چطور تمام شده—بدون اینکه یک میلیون خط تقریباً یکسان تولید کنید. جزئیات تک‌رکوردی را برای شکست‌های خاص نگه دارید، نه برای مسیر موفق تکراری.

</div>
-->

---
layout: default
class: sc
section: Noise
---

<div class="sc-kicker">Once</div>

# Log an Error Once

<div class="sc-lead">Duplicates inflate counts and mislead dashboards</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="200" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="140" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Database</text>
    <text x="140" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">logs error</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="255" :y1="75" :x2="300" :y2="75" color="#f87171" :width="2" />
    <rect x="310" y="40" width="200" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="410" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Service</text>
    <text x="410" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">logs same error</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="525" :y1="75" :x2="570" :y2="75" color="#f87171" :width="2" />
    <rect x="580" y="40" width="200" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="680" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Controller</text>
    <text x="680" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">logs again</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="150" width="600" height="70" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Prefer one ERROR at the handling point</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">propagate the exception · log where you act on it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر لایه‌ی دیتابیس، سرویس، و کنترلر هرکدام همان استثنا را لاگ کنند، یک شکست واقعی سه ⁨ERROR⁩ می‌شود. شمارنده‌ها و داشبوردها گمراه‌کننده می‌شوند و به نظر می‌رسد آتش‌سوزی بزرگ‌تری رخ داده.

ترجیح این است که استثنا را بالا بفرستید و یک‌بار در نقطه‌ای که واقعاً مدیریتش می‌کنید لاگ کنید. لایه‌های میانی می‌توانند زمینه اضافه کنند، ولی تکرار خام همان خطا فقط نویز و هشدار کاذب می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Messages
---

<div class="sc-kicker">Stable Messages</div>

# Use Stable Messages and Structured Values

<div class="sc-lead">Constant message text · changing values live in fields</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Dynamic prose</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; line-height:1.5; color:#d5e0ee">
      Payment for order 9182 of $42.50 failed with TimeoutException
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Hard to group and count</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Stable + fields</div>
    <div class="sc-card-sub mt-2 sc-mono" style="font-size:0.75rem; line-height:1.5; color:#d5e0ee">
      <div>message: "Payment charge failed"</div>
      <div>order_id: "9182"</div>
      <div>amount: 42.50</div>
      <div>error_type: "TimeoutException"</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پیام را کوتاه و ثابت نگه دارید؛ مقادیر متغیر را در فیلدهای ساخت‌یافته بگذارید. «Payment charge failed» همیشه همان است، در حالی که ⁨order_id⁩، مبلغ، و نوع خطا جدا هستند.

پیام‌های ثابت راحت‌تر گروه‌بندی و شمارش می‌شوند. اگر هر بار جمله را با مقادیر جدید بسازید، تجمیع می‌شکند و داشبورد «چند بار این خطا رخ داد؟» بی‌فایده می‌شود. ساختار برای ماشین، ثبات برای آمار.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Cost</div>

# Logging Has a Performance Cost

<div class="sc-lead">Formatting and writing consume CPU, memory, disk, or network</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="40" width="180" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Format</text>
    <text x="150" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · serialize</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="255" :y1="80" :x2="300" :y2="80" color="#3a4d68" :width="2" />
    <rect x="310" y="40" width="180" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Buffer</text>
    <text x="400" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">memory</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="505" :y1="80" :x2="550" :y2="80" color="#3a4d68" :width="2" />
    <rect x="560" y="40" width="300" height="80" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="710" y="75" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Write</text>
    <text x="710" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">disk · network</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="120" y="160" width="680" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="197" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">0.1 ms × 10,000 req/s ≈ 1 CPU-second per second</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لاگ رایگان نیست. ساخت رشته یا ⁨JSON⁩ سی‌پی‌یو می‌گیرد، بافر حافظه مصرف می‌کند، و نوشتن به دیسک یا شبکه پهنای باند و تأخیر اضافه می‌کند—همه‌ی این‌ها روی مسیر درخواست.

رقم درس را حفظ کنید: اگر هر درخواست فقط یک‌دهم میلی‌ثانیه برای لاگ اضافه کند، در ده‌هزار درخواست بر ثانیه تقریباً یک ثانیه‌ی سی‌پی‌یو در هر ثانیه می‌سوزانید. یعنی یک هسته فقط برای لاگ. به همین دلیل حجم، سطح، و نحوه‌ی نوشتن بخشی از طراحی ظرفیت‌اند.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Async Logging</div>

# Asynchronous Logging Has Trade-Offs

<div class="sc-lead">Avoid blocking request threads on slow storage — know the crash and full-buffer policies</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Synchronous</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">Request thread waits on write</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fdba74">Slow disk stalls latency</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Async buffer</div>
    <div class="sc-card-sub mt-3" style="font-size:0.9rem">Enqueue · background writer</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#99f6e4">Lower chance of blocking</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.22s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.9rem">Crash can lose buffered entries · full buffer → block or drop (often DEBUG/INFO first)</div>
</div>

<!--
<div dir="rtl" lang="fa">

در لاگ ناهمزمان، نخ درخواست فقط در بافر حافظه ⁨enqueue⁩ می‌کند و یک نخ پس‌زمینه می‌نویسد؛ احتمال اینکه ذخیره‌ی کند درخواست را بلوکه کند کمتر می‌شود.

ولی معامله دارد: اگر فرایند قبل از خالی شدن بافر کرش کند، خطوط بافرشده ممکن است از دست بروند. و وقتی بافر پر است باید سیاست مشخصی داشته باشید—مسدود کردن، یا دور ریختن ورودی‌ها، که اغلب اول ⁨DEBUG⁩ و ⁨INFO⁩ را قربانی می‌کنند. ناهمزمانی جادو نیست؛ انتخاب صریح بین تأخیر، دوام، و از دست رفتن داده است.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Lazy Construction</div>

# Do Not Build Disabled Debug Messages

<div class="sc-lead">If DEBUG is off, skip expensive string and serialization work</div>

<div class="sc-grid-2 mt-2" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Eager</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; line-height:1.55; color:#d5e0ee">
      <div>logger.debug(</div>
      <div>&nbsp;"state=" + expensiveToJson(state)</div>
      <div>)</div>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Builds even when DEBUG is off</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Lazy / parameterized</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; line-height:1.55; color:#d5e0ee">
      <div>logger.debug("state={}",</div>
      <div>&nbsp;() -> toJson(state))</div>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.85rem">Work runs only if enabled</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

حتی وقتی ⁨DEBUG⁩ خاموش است، اگر قبل از فراخوانی لاگر یک رشته‌ی گران یا سریال‌سازی سنگین بسازید، هزینه را پرداخت کرده‌اید. لاگ پارامتری یا ⁨supplier⁩ تنبل کمک می‌کند کار سنگین فقط وقتی اجرا شود که سطح واقعاً فعال باشد.

مثال روی اسلاید مفهومی است: به‌جای چسباندن فوری ⁨JSON⁩ بزرگ، ساخت را به زمانی موکول کنید که کتابخانه بداند این خط نوشته می‌شود. در ترافیک بالا، همین عادت تفاوت محسوسی در سی‌پی‌یو می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Centralization
---

<div class="sc-kicker">Centralization</div>

# Centralize Logs from Ephemeral Workloads

<div class="sc-lead">Containers disappear · stdout + a shipper keeps history searchable</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="50" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">App</text>
    <text x="105" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stdout</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="195" :y1="85" :x2="250" :y2="85" color="#3a4d68" :width="2" />
    <rect x="260" y="50" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="360" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Fluent Bit / Vector</text>
    <text x="360" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">node agent</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="475" :y1="85" :x2="530" :y2="85" color="#3a4d68" :width="2" />
    <rect x="540" y="40" width="340" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="710" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Elasticsearch · Loki</text>
    <text x="710" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">or managed log service</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="100" y="170" width="720" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">App stays independent of storage, rotation, and disk management</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فایل لاگ داخل کانتینر با تعویض کانتینر ناپدید می‌شود. الگوی رایج این است که برنامه به ⁨stdout⁩ بنویسد و یک ایجنت روی میزبان—مثل ⁨Fluent Bit⁩ یا ⁨Vector⁩—لاگ را به سیستم مرکزی قابل‌جست‌وجو مثل ⁨Elasticsearch⁩، ⁨Loki⁩، یا سرویس مدیریت‌شده بفرستد.

فایده دو طرفه است: جست‌وجوی مرکزی روی همه‌ی سرویس‌ها، و استقلال برنامه از مدیریت دیسک، چرخش فایل، و ذخیره‌سازی. برنامه رویداد را تولید می‌کند؛ زیرساخت حمل و نگه‌داری را جدا انجام می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Volume
---

<div class="sc-kicker">Volume Controls</div>

# Control Volume with Sampling and Runtime Levels

<div class="sc-lead">Examples of controls — not universal targets</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="160" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="170" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Keep all</text>
    <text x="170" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">ERROR</text>
    <text x="170" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">WARN</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="330" y="40" width="260" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Sample success</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">e.g. 10% of OK requests</text>
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">example, not a mandate</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="620" y="40" width="260" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Runtime level</text>
    <text x="750" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">DEBUG one service</text>
    <text x="750" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">then lower again</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای کنترل حجم، نمونه‌برداری یک ابزار است: همه‌ی خطاها و هشدارها را نگه می‌دارید، ولی مثلاً فقط ده درصد لاگ درخواست‌های موفق را—این ده درصد مثال است، نه هدف جهانی.

جایی که پلتفرم پشتیبانی کند، سطح لاگ را در زمان اجرا برای یک سرویس موقتاً بالا می‌برید و بعد پایین می‌آورید. این کنترل‌ها ابزارند، نه استاندارد اجباری؛ تنظیم واقعی به ترافیک، هزینه، و نیاز تشخیص بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Retention
---

<div class="sc-kicker">Retention</div>

# Use Hot and Cold Retention Tiers

<div class="sc-lead">Example ranges only — balance cost, use case, and compliance needs</div>

<table class="sc-table mt-2" style="font-size:1.05rem">
  <thead>
    <tr>
      <th>Log type</th>
      <th>Hot (example)</th>
      <th>Cold (example)</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s"><td>Debug</td><td>1–3 days</td><td style="color:#93a6bd">none</td></tr>
    <tr class="sc-in" style="--d:.1s"><td>Application</td><td>7–30 days</td><td>up to 90 days</td></tr>
    <tr class="sc-in" style="--d:.15s"><td>Access</td><td>30 days</td><td>up to 1 year</td></tr>
    <tr class="sc-in" style="--d:.2s"><td>Audit / security</td><td>30–90 days</td><td>1–7 years</td></tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

نگه‌داری معمولاً دو لایه دارد: ⁨hot⁩ برای جست‌وجوی سریع اخیر، و ⁨cold⁩ ارزان‌تر برای سابقه‌ی طولانی‌تر. اعداد روی جدول فقط مثال‌های فصل‌اند: ⁨debug⁩ کوتاه و بدون سرد، اپلیکیشن چند هفته گرم و تا حدود نود روز سرد، دسترسی طولانی‌تر، و ممیزی/امنیت طولانی‌ترین.

این اعداد را به‌عنوان قانون جهانی تجویز نکنید. نگه‌داری واقعی به هزینه، مورد استفاده، و الزامات انطباق بستگی دارد. هدف تعادل بین سرعت جست‌وجو و قبض ذخیره‌سازی است، نه یک جدول ثابت برای همه.

</div>
-->

---
layout: default
class: sc
section: Metrics
---

<div class="sc-kicker">Metrics vs Logs</div>

# Use Metrics for Counting

<div class="sc-lead">Request rates belong in metrics — logs capture meaningful detail</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="50" y="40" width="380" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="240" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Metrics</text>
    <text x="240" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">req/s · error rate · latency</text>
    <text x="240" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cheap aggregates</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="490" y="40" width="380" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="680" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Logs</text>
    <text x="680" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">meaningful events · context</text>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">do not log every request just to count</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر فقط می‌خواهید نرخ درخواست را بشمارید، متریک ابزار درست است—نه اینکه هر درخواست را لاگ کنید و بعداً خطوط را بشمارید. متریک‌ها برای تجمیع ارزان‌اند؛ لاگ‌ها برای جزئیات رویداد و زمینه.

جدا کردن این مسئولیت‌ها حجم لاگ را کم می‌کند و هنوز روندها را در داشبورد نگه می‌دارد. لاگ را برای چیزهایی نگه دارید که متریک نمی‌تواند بگوید: شناسه‌ها، پیام خطا، و داستان یک درخواست خاص.

</div>
-->

---
layout: default
class: sc
section: Review
---

<div class="sc-kicker">Checklist</div>

# A Practical Logging Review

<div class="sc-lead">Before shipping logging changes — a working checklist, not an exhaustive standard</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Fields</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">schema · stable names</div>
  </div>
  <div class="sc-card sc-in" style="--d:.07s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Levels</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">meaning · thresholds</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Context</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">service · request IDs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Correlation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">propagate end-to-end</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fdba74">Secrets</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">redact in shared layer</div>
  </div>
  <div class="sc-card sc-in" style="--d:.19s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Noise</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">summaries · log once</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Performance</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">async · lazy debug</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#7dd3fc">Centralize</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">stdout · ship · search</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#e9d5ff">Retention</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">sample · hot/cold</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از انتشار تغییرات لاگ، این چک‌لیست عملی را مرور کنید: فیلدها و نام‌های ثابت، معنای سطح‌ها و آستانه، زمینه‌ی سرویس و درخواست، انتشار همبستگی، محافظت داده حساس در لایه‌ی مشترک، کاهش نویز با خلاصه و لاگ یک‌بار، کارایی با ناهمزمانی و ساخت تنبل، مرکزیت، و در نهایت نمونه‌برداری و نگه‌داری.

این یک استاندارد جامع حقوقی یا سازمانی نیست؛ یک مرور کاری است تا وسط دیپلوی لاگ، چیز مهمی از قلم نیفتد. اگر یکی از خانه‌ها خالی است، قبل از پروداکشن پرش کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Logs Should Help You Act

<div class="sc-lead">Useful · consistent · safe · economical enough to trust in an incident</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="50" y="35" width="280" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="190" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Structured event</text>
    <text x="190" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fields · level · context</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="345" :y1="85" :x2="400" :y2="85" color="#f4c14a" :width="2.2" />
    <rect x="410" y="35" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="510" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Redacted</text>
    <text x="510" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">correlated ID</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="625" :y1="85" :x2="680" :y2="85" color="#f4c14a" :width="2.2" />
    <rect x="690" y="35" width="180" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="780" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Central search</text>
    <text x="780" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">act faster</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="170" width="760" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Structure · levels · context · redaction · noise · cost · retention</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی مبدأ: لاگ باید ساخت‌یافته و هم‌نام باشد، سطح‌ها معنا داشته باشند، زمینه و همبستگی داستان درخواست را بسازند، رویدادهای مرزی مفید ثبت شوند، داده حساس ویرایش شود، نویز با خلاصه و لاگ یک‌بار کم شود، کارایی و بافر ناهمزمان جدی گرفته شود، خروجی متمرکز و قابل‌جست‌وجو باشد، و حجم با نمونه‌برداری و نگه‌داری لایه‌ای مهار شود.

اصل نهایی ساده است: لاگ باید وسط حادثه کمک کند عمل کنید—مفید، یکدست، امن، و آن‌قدر اقتصادی که بتوان به آن اعتماد کرد. ممنون که همراه بودید.

</div>
-->
