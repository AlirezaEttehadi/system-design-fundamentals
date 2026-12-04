---
theme: default
title: Microservices Architecture
info: |
  Microservices Architecture — System Design Fundamentals, Session 79.
  A Persian-narrated educational video covering why a growing monolith
  becomes a coordination bottleneck, independent services, monolith vs
  modular monolith vs microservices, business-capability boundaries,
  data ownership, sync/async communication, gateways, discovery,
  resilience, sagas, cross-service queries, observability, operational
  cost, the distributed-monolith trap, and when to choose this path.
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
  ogTitle: Microservices Architecture
  ogDescription: Independent services. Independent teams. Distributed trade-offs.
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 79</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Microservices<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-4 text-xl muted leading-snug">Independent services. Independent teams.<br>Distributed trade-offs.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="90" width="130" height="140" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="85" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Monolith</text>
    <text x="85" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one deployable</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="165" :y1="160" :x2="215" :y2="160" color="#f4c14a" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="230" y="40" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="280" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="350" y="40" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="400" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments</text>
    <rect x="230" y="115" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="280" y="148" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="350" y="115" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="400" y="148" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Shipping</text>
    <rect x="290" y="190" width="100" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="340" y="223" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Search</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="340" y="285" text-anchor="middle" fill="#93a6bd" style="font-size:12px">services · network · owned data</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هفتادونهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Microservices Architecture⁩ است.

سؤال بازکننده‌ی جلسه این است: چرا یک تیم سادگی یک اپلیکیشن دیپلوی‌پذیر را رها می‌کند و چند سرویس مستقل می‌سازد؟ جواب معمولاً به دیپلوی مستقل، مقیاس‌پذیری هدفمند، و مالکیت تیمی برمی‌گردد—ولی همزمان پیچیدگی ارتباط شبکه، ثبات داده، و عملیات را هم می‌آورد.

در ادامه از گلوگاه هماهنگی در مونولیت در حال رشد شروع می‌کنیم، تعریف و مرزها را می‌بینیم، بعد به ارتباط همزمان و ناهمزمان، تاب‌آوری، ⁨saga⁩، پرس‌وجوهای بین‌سرویسی، مشاهده‌پذیری، و هزینه‌ی عملیاتی می‌رسیم—و در پایان می‌پرسیم این معماری کی واقعاً می‌ارزد.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# When One Codebase Slows Everyone Down

<div class="sc-lead"><b>Search · Catalog · Orders · Payments · Shipping</b> · One codebase · One shared release</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="10" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="95" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Search</text>
    <rect x="170" y="10" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="225" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="300" y="10" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="355" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="430" y="10" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="485" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments</text>
    <rect x="560" y="10" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="615" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Shipping</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="95" :y1="85" :x2="360" :y2="130" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="225" :y1="85" :x2="380" :y2="130" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="355" :y1="85" :x2="400" :y2="130" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="485" :y1="85" :x2="420" :y2="130" color="#94a3b8" :width="1.8" />
    <ScArrow :x1="615" :y1="85" :x2="440" :y2="130" color="#94a3b8" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="280" y="140" width="240" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="400" y="170" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">One application</text>
    <text x="400" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:13px">one shared release</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="400" :y1="215" :x2="400" :y2="245" color="#f4c14a" :width="2.2" flow :gap1="4" :gap2="4" />
    <ScGlyph kind="db" :x="400" :y="275" :scale="0.65" label="Shared database" :labelSize="12" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک شرکت فروشگاه آنلاین را تصور کنید که از پنج مهندس به حدود صد نفر رسیده. تیم‌های جستجو، کاتالوگ، سفارش، پرداخت و ارسال همگی روی یک کدبیس و یک انتشار مشترک کار می‌کنند.

وقتی یک تیم آماده‌ی انتشار است ولی تیم دیگر هنوز تست ندارد، همه منتظر می‌مانند. اگر انتشار خراب شود، ممکن است کل اپلیکیشن—حتی بخش‌هایی که تغییر نکرده‌اند—با هم ⁨rollback⁩ شود. این یعنی هماهنگی تیم‌ها خودش گلوگاه می‌شود.

البته هر مونولیتی لزوماً این درد را ندارد؛ این الگوی رشدی است که خیلی از تیم‌ها وقتی مقیاس سازمانی بالا می‌رود تجربه می‌کنند. در اسلاید بعد یک انگیزه‌ی دیگر را می‌بینیم: مقیاس‌پذیری ناهمگون.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scaling</div>

# One Application, Different Scaling Needs

<div class="sc-lead"><b>Search traffic: 10×</b> · Monolith: scale everything · Services: scale search independently</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="400" height="250" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="230" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Monolith during a sale</text>
    <rect x="70" y="85" width="320" height="140" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="230" y="130" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Scale the whole app</text>
    <text x="230" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Search · Catalog · Orders</text>
    <text x="230" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Payments · Shipping</text>
    <text x="230" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px">extra capacity for quiet parts</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="490" y="20" width="400" height="250" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
    <text x="690" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Independent services</text>
    <rect x="530" y="80" width="140" height="70" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
    <text x="600" y="110" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Search</text>
    <text x="600" y="132" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">10×</text>
    <rect x="700" y="80" width="140" height="70" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="770" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="530" y="170" width="140" height="60" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="600" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="700" y="170" width="140" height="60" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="770" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در یک فروش ویژه، ترافیک جستجو ممکن است حدود ده برابر شود، در حالی که پرداخت یا ارسال همان فشار را نمی‌بینند. اگر فقط کپی‌های بیشتری از کل اپلیکیشن اجرا کنید، ظرفیت را برای بخش‌هایی هم که شلوغ نیستند مصرف می‌کنید.

مقیاس‌پذیری مستقل یعنی بتوانید فقط ⁨Search⁩ را بیشتر کنید. این یکی از انگیزه‌های جدا کردن سرویس‌هاست—نه تضمین اینکه هزینه‌ی کل زیرساخت همیشه کمتر شود. گاهی مدیریت چند سرویس خودش هزینه می‌آورد؛ بعداً به آن قبض عملیاتی برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Microservice?

<div class="sc-lead"><b>One business capability</b> · Independent development and deployment · Network communication · Owned data</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="100" :scale="0.7" label="Web / Mobile" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="110" :y1="100" :x2="180" :y2="100" color="#7dd3fc" :width="2" flow :gap1="28" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="190" y="20" width="100" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">User</text>
    <rect x="320" y="20" width="100" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="370" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="450" y="20" width="100" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="500" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order</text>
    <rect x="580" y="20" width="100" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="630" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Payment</text>
    <rect x="710" y="20" width="100" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="760" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Shipping</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScGlyph kind="db" :x="240" :y="160" :scale="0.55" label="User DB" :labelSize="11" />
    <ScGlyph kind="db" :x="370" :y="160" :scale="0.55" label="Catalog DB" :labelSize="11" />
    <ScGlyph kind="db" :x="500" :y="160" :scale="0.55" label="Order DB" :labelSize="11" />
    <ScGlyph kind="db" :x="630" :y="160" :scale="0.55" label="Payment DB" :labelSize="11" />
    <ScGlyph kind="db" :x="760" :y="160" :scale="0.55" label="Shipping DB" :labelSize="11" />
    <ScArrow :x1="240" :y1="80" :x2="240" :y2="130" color="#f4c14a" :width="1.6" />
    <ScArrow :x1="370" :y1="80" :x2="370" :y2="130" color="#f4c14a" :width="1.6" />
    <ScArrow :x1="500" :y1="80" :x2="500" :y2="130" color="#f4c14a" :width="1.6" />
    <ScArrow :x1="630" :y1="80" :x2="630" :y2="130" color="#f4c14a" :width="1.6" />
    <ScArrow :x1="760" :y1="80" :x2="760" :y2="130" color="#f4c14a" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="220" y="230" width="480" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">User still experiences one application</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

میکروسرویس یعنی معماری‌ای که سیستم را به سرویس‌های کوچک‌تر و مستقل تقسیم می‌کند؛ هر سرویس معمولاً یک قابلیت کسب‌وکار را پوشش می‌دهد، تیم خودش را دارد، مستقلاً توسعه و دیپلوی می‌شود، از طریق شبکه صحبت می‌کند، و داده‌ی خودش را مالک است.

کاربر وب یا موبایل همچنان یک اپلیکیشن واحد را تجربه می‌کند، حتی اگر پشت صحنه چند سرویس درگیر باشند. این تعریف را با مرزبندی بعدی نگه دارید: استقلال واقعی به مالکیت داده و مرز قابلیت بستگی دارد، نه فقط به جدا کردن پوشه‌ها.

</div>
-->

---
layout: default
class: sc
section: Choices
---

<div class="sc-kicker">Choices</div>

# Three Architectural Starting Points

<div class="grid grid-cols-3 gap-4 mt-4">
  <div class="sc-card" style="padding:1rem 0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem">Monolith</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">One deployable<br>Boundaries often blurry</div>
  </div>
  <div class="sc-card good" style="padding:1rem 0.9rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Modular monolith</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">One deployable<br>Clear internal modules</div>
  </div>
  <div class="sc-card" style="padding:1rem 0.9rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Microservices</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem; line-height:1.4">Many deployables<br>Network boundaries</div>
  </div>
</div>

<div class="mt-6 text-center text-base" style="color:#93a6bd">Operational cost: lower → higher</div>

<!--
<div dir="rtl" lang="fa">

سه نقطه‌ی شروع را کنار هم ببینید. در مونولیت فراخوانی‌ها معمولاً درون‌فرایندی‌اند و مرزها ممکن است محو شوند. مونولیت ماژولار همان یک واحد دیپلوی را نگه می‌دارد، ولی ماژول‌های داخلی را با مرز روشن می‌سازد—گامی میانی که اغلب عاقلانه است و بعداً می‌تواند به استخراج سرویس کمک کند.

میکروسرویس‌ها مرز شبکه می‌گذارند: فراخوانی بین سرویس‌ها از شبکه می‌گذرد، داده معمولاً متعلق به همان سرویس است، و هزینه‌ی عملیاتی معمولاً بالاتر می‌رود. داده در مونولیت اغلب مشترک است؛ در سرویس‌ها مالکیت جداست. هیچ‌کدام «همیشه بهتر» نیستند—هزینه و استقلال را با هم معامله می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Boundaries</div>

# Draw Boundaries Around Business Capabilities

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="280" height="220" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="170" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Good</text>
    <text x="170" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Orders</text>
    <text x="170" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Payments</text>
    <text x="170" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Shipping</text>
    <text x="170" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business capabilities</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="30" width="270" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" />
    <text x="465" y="70" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Avoid</text>
    <text x="465" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">UI · Logic · Database</text>
    <text x="465" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">technical layers only</text>
    <text x="465" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">constant cross-service churn</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="30" width="270" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" />
    <text x="755" y="70" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Avoid</text>
    <text x="755" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">One service per</text>
    <text x="755" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">tiny function</text>
    <text x="755" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">too many network hops</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مرز خوب یعنی سرویس بتواند بخش عمده‌ی مسئولیتش را بدون هماهنگی دائمی با بقیه انجام دهد. مرز حول قابلیت کسب‌وکار—مثل سفارش، پرداخت، ارسال—معمولاً بهتر از تقسیم صرفاً لایه‌ای ⁨UI / Logic / Database⁩ عمل می‌کند، چون لایه‌های فنی اغلب برای هر قابلیت با هم تغییر می‌کنند.

اگر دو سرویس تقریباً برای هر فیچر با هم عوض می‌شوند، مرز را دوباره بررسی کنید. سرویس‌های خیلی ریز هم خطرناک‌اند: تعداد فراخوانی شبکه و کار عملیاتی زیاد می‌شود، بدون اینکه استقلال واقعی بخرید. اندازه را از دامنه‌ی پایدار بگیرید، نه از مد «هر تابع یک سرویس».

</div>
-->

---
layout: default
class: sc
section: Data
---

<div class="sc-kicker">Data Ownership</div>

# Data Ownership Is a Boundary

<div class="sc-lead">Ownership ≠ a separate database server</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="200" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Allowed</text>
    <rect x="60" y="80" width="120" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Shipping</text>
    <ScArrow :x1="190" :y1="108" :x2="250" :y2="108" color="#34d399" :width="2.2" flow label="GET /orders/123" :ly="-14" :labelSize="11" />
    <rect x="260" y="80" width="150" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="335" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order Service</text>
    <ScArrow :x1="335" :y1="140" :x2="335" :y2="170" color="#f4c14a" :width="1.8" />
    <text x="335" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Order DB ✓</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="480" y="20" width="410" height="200" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="685" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Forbidden</text>
    <rect x="520" y="90" width="120" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="580" y="122" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Shipping</text>
    <ScArrow :x1="650" :y1="118" :x2="740" :y2="118" color="#fb7185" :width="2" dashed label="SELECT * FROM orders" :ly="-14" :labelSize="11" />
    <text x="800" y="122" text-anchor="middle" fill="#fda4af" style="font-size:18px" font-weight="800">✗</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مالکیت داده خودش یک مرز است. ⁨Shipping⁩ باید از ⁨API⁩ سرویس سفارش بپرسد، نه مستقیم ⁨SELECT⁩ روی جدول سفارش بزند. دسترسی مستقیم به جدول، تیم‌ها را به اسکیمای پایگاه داده‌ی همدیگر قفل می‌کند.

نکته‌ی مهم: مالکیت یعنی هر سرویس فقط داده‌ی خودش را بخواند و بنویسد—نه لزوماً یک سرور پایگاه داده‌ی فیزیکی جدا. اسکیماهای جدا روی یک سرور هم می‌تواند کافی باشد، اگر قرارداد مالکیت رعایت شود. جدا کردن داده چالش تراکنش و پرس‌وجوی بین‌سرویسی می‌سازد؛ کمی بعد به ⁨saga⁩ و ترکیب پرس‌وجو می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Sync
---

<div class="sc-kicker">Synchronous</div>

# Synchronous Calls: Request and Wait

<div class="sc-lead"><b>REST / gRPC</b> · Immediate answer</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="140" :scale="0.65" label="Client" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="110" :y1="140" :x2="200" :y2="140" color="#7dd3fc" :width="2.2" flow />
    <rect x="210" y="100" width="130" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="275" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="120" :x2="430" :y2="70" color="#5eead4" :width="2" flow label="reserve" :ly="-12" :labelSize="11" />
    <rect x="440" y="30" width="150" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="515" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Inventory</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="155" :x2="430" :y2="200" color="#f4c14a" :width="2" flow label="charge" :ly="14" :labelSize="11" />
    <rect x="440" y="175" width="150" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="515" y="215" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Payment</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="210" :y1="180" :x2="110" :y2="180" color="#34d399" :width="2" dashed label="confirm" :ly="14" :labelSize="11" />
    <text x="700" y="145" fill="#93a6bd" style="font-size:13px">Client → Order → Inventory</text>
    <text x="700" y="170" fill="#93a6bd" style="font-size:13px">→ Payment → confirm</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ارتباط همزمان یعنی درخواست بفرست و منتظر جواب بمان—معمولاً با ⁨REST⁩ یا ⁨gRPC⁩. در جریان نمونه‌ی ⁨checkout⁩، کلاینت به سرویس سفارش می‌گوید، سفارش موجودی را رزرو می‌کند، پرداخت را شارژ می‌کند، و بعد تأیید را برمی‌گرداند.

این مدل وقتی جواب فوری لازم است راحت است: می‌دانید مرحله موفق شد یا نه. ولی همین جریان ساده اگر مرحله‌ی بعدی شکست بخورد، اتمیسیته‌ی مشترک بین سرویس‌ها را حل نمی‌کند. کمی بعد می‌بینیم چرا برای شکست‌های نیمه‌کاره به ⁨saga⁩ و وضعیت صریح نیاز داریم—نه به این توهم که چند فراخوانی همزمان مثل یک تراکنش پایگاه داده عمل می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Latency</div>

# The Cost of Waiting

<div class="sc-lead"><b>5 sequential calls × 50 ms = at least 250 ms</b> · Latency adds up · Dependency failure can block the caller</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <line x1="60" y1="100" x2="860" y2="100" stroke="#2a3f5c" stroke-width="3" />
    <rect x="60" y="70" width="140" height="60" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="130" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">50 ms</text>
    <rect x="210" y="70" width="140" height="60" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="280" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">50 ms</text>
    <rect x="360" y="70" width="140" height="60" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="430" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">50 ms</text>
    <rect x="510" y="70" width="140" height="60" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="580" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">50 ms</text>
    <rect x="660" y="70" width="140" height="60" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="730" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">50 ms</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="460" y="180" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">≥ 250 ms before the response</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Illustrative math — not a measured system benchmark</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر پنج فراخوانی پشت‌سرهم هر کدام حدود پنجاه میلی‌ثانیه طول بکشند، فقط برای همان فراخوانی‌ها حداقل دویست‌وپنجاه میلی‌ثانیه قبل از پاسخ جمع می‌شود. این یک حساب نمونه‌ای است، نه بنچمارک یک سیستم واقعی.

علاوه بر تأخیر، شکست وابستگی هم مهم است: اگر سرویس پرداخت در دسترس نباشد، عملیات سفارش ممکن است کامل نشود چون فراخوان‌کننده منتظر جواب مانده. ارتباط همزمان راحتی جواب فوری می‌آورد، ولی تأخیر و کوپلینگ شکست را هم با خود می‌آورد. برای کارهایی که لازم نیست همین لحظه تمام شوند، مسیر ناهمزمان را در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Async
---

<div class="sc-kicker">Asynchronous</div>

# Asynchronous Calls: Publish and React

<div class="sc-lead"><b>Order Service → OrderPlaced → Broker</b> · Kafka / RabbitMQ</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="160" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="120" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order Service</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="210" :y1="135" :x2="300" :y2="135" color="#d8b4fe" :width="2.4" flow label="OrderPlaced" :ly="-14" :labelSize="12" />
    <ScGlyph kind="queue" :x="360" :y="135" :scale="0.75" label="Broker" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="410" :y1="110" :x2="560" :y2="50" color="#34d399" :width="2" dashed />
    <ScArrow :x1="410" :y1="135" :x2="560" :y2="135" color="#34d399" :width="2" dashed />
    <ScArrow :x1="410" :y1="160" :x2="560" :y2="220" color="#34d399" :width="2" dashed />
    <rect x="570" y="20" width="300" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Email: confirmation</text>
    <rect x="570" y="105" width="300" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="137" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Shipping: preparation</text>
    <rect x="570" y="190" width="300" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="222" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Analytics: reports</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مدل ناهمزمان، سرویس سفارش رویداد ⁨OrderPlaced⁩ را منتشر می‌کند و به کار خودش ادامه می‌دهد. ⁨Broker⁩هایی مثل ⁨Kafka⁩ یا ⁨RabbitMQ⁩ پیام را به مصرف‌کننده‌ها می‌رسانند: ایمیل تأیید، آماده‌سازی ارسال، گزارش‌های تحلیلی.

ناشر لازم نیست همه‌ی مصرف‌کننده‌ها را بشناسد. با پیام‌رسانی ماندگار، اگر یک مصرف‌کننده موقتاً در دسترس نباشد، می‌تواند بعداً پیام را پردازش کند—ولی کار ممکن است دیرتر انجام شود؛ مثلاً ایمیل لازم نیست همان لحظه برسد. مصرف‌کننده‌ها باید تحویل تکراری و گاهی ترتیب جابه‌جا را هم تحمل کنند. فلش رویداد را از فلش درخواست/پاسخ همزمان متمایز نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">Communication</div>

# Choose Communication by the Required Answer

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="250" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="240" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Need an answer now</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">→ synchronous</text>
    <ScArrow :x1="140" :y1="150" :x2="340" :y2="150" color="#5eead4" :width="2.4" flow label="request / response" :ly="-14" :labelSize="12" />
    <text x="240" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">stock check</text>
    <text x="240" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">payment</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="410" height="250" rx="16" fill="rgba(216,180,254,0.08)" stroke="#d8b4fe" stroke-width="1.8" />
    <text x="685" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:16px" font-weight="800">Can happen later</text>
    <text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">→ asynchronous</text>
    <ScArrow :x1="580" :y1="150" :x2="790" :y2="150" color="#d8b4fe" :width="2.4" dashed label="event" :ly="-14" :labelSize="12" />
    <text x="685" y="195" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">email · shipping prep</text>
    <text x="685" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">analytics</text>
  </g>
</svg>

<div class="text-center text-sm mt-1" style="color:#93a6bd">Most systems use both.</div>

<!--
<div dir="rtl" lang="fa">

انتخاب را از «آیا همین حالا جواب لازم دارم؟» شروع کنید. بررسی موجودی و پرداخت معمولاً همزمان‌اند چون بدون جواب نمی‌توانید تصمیم بگیرید. ایمیل، آماده‌سازی ارسال، و تحلیل اغلب می‌توانند بعداً واکنش نشان دهند.

همزمانی تأخیر و کوپلینگ شکست می‌آورد؛ ناهمزمانی نتیجه را عقب می‌اندازد و پیچیدگی رسیدگی به پیام—تکرار، ترتیب، مصرف‌کننده‌ی عقب‌افتاده—را اضافه می‌کند. بیشتر سیستم‌های واقعی هر دو را با هم دارند. در ادامه می‌بینیم کلاینت چطور از یک ورودی واحد به چند سرویس می‌رسد.

</div>
-->

---
layout: default
class: sc
section: Gateway
---

<div class="sc-kicker">Gateway</div>

# API Gateway: One Client Entry Point

<div class="sc-lead"><b>Auth · Rate limits · Logging</b> · Keep pricing and order rules in services</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="120" :scale="0.7" label="Web / Mobile" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="120" :y1="120" :x2="220" :y2="120" color="#7dd3fc" :width="2.2" flow :gap1="28" :gap2="4" />
    <rect x="230" y="70" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="330" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API Gateway</text>
    <text x="330" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shared edge concerns</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="440" :y1="90" :x2="560" :y2="50" color="#a5b4fc" :width="2" flow label="/users/*" :ly="-12" :labelSize="11" />
    <ScArrow :x1="440" :y1="120" :x2="560" :y2="120" color="#a5b4fc" :width="2" flow label="/products/*" :ly="-12" :labelSize="11" />
    <ScArrow :x1="440" :y1="150" :x2="560" :y2="200" color="#a5b4fc" :width="2" flow label="/orders/*" :ly="14" :labelSize="11" />
    <rect x="570" y="20" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="650" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">User</text>
    <rect x="570" y="95" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="650" y="127" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Catalog</text>
    <rect x="570" y="170" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="650" y="202" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Order</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨API Gateway⁩ یک ورودی واحد برای کلاینت است: درخواست را به سرویس درست مسیر می‌دهد و نگرانی‌های مشترک مثل احراز هویت، محدودیت نرخ، و ثبت لاگ را در لبه نگه می‌دارد. مسیرهایی مثل ⁨/users/*⁩، ⁨/products/*⁩ و ⁨/orders/*⁩ نمونه‌ی همین مسیریابی‌اند.

گونه‌ی ⁨BFF⁩ هم هست: گاهی برای موبایل و وب درگاه جدا می‌گذارند، چون شکل پاسخ موردنیاز فرق می‌کند. هشدار مهم: قوانین قیمت‌گذاری و قواعد سفارش را داخل درگاه نبرید—منطق کسب‌وکار باید در سرویس‌ها بماند، وگرنه درگاه به مونولیت جدید تبدیل می‌شود.

</div>
-->

---
layout: default
class: sc
section: Discovery
---

<div class="sc-kicker">Discovery</div>

# Service Discovery: Stable Names, Changing Instances

<div class="sc-lead"><b>Order Service → payment-service → available Payment instance</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="160" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="120" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order Service</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="210" :y1="135" :x2="320" :y2="135" color="#5eead4" :width="2.2" flow label="payment-service" :ly="-14" :labelSize="12" />
    <rect x="330" y="90" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="420" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Registry / DNS</text>
    <text x="420" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stable name</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="520" :y1="110" :x2="640" :y2="55" color="#34d399" :width="2" />
    <ScArrow :x1="520" :y1="135" :x2="640" :y2="135" color="#34d399" :width="2" />
    <ScArrow :x1="520" :y1="160" :x2="640" :y2="215" color="#34d399" :width="2" />
    <rect x="650" y="25" width="220" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="760" y="57" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Payment · instance A</text>
    <rect x="650" y="105" width="220" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="760" y="137" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Payment · instance B</text>
    <rect x="650" y="185" width="220" height="55" rx="12" fill="rgba(148,163,184,0.10)" stroke="#64748b" stroke-dasharray="5 4" />
    <text x="760" y="217" text-anchor="middle" fill="#94a3b8" style="font-size:13px" font-weight="700">Payment · failed / gone</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نمونه‌های سرویس مقیاس می‌گیرند، شکست می‌خورند، و ⁨IP⁩شان عوض می‌شود؛ ثابت نگه‌داشتن آدرس فیزیکی غیرعملی است. ⁨Service Discovery⁩ یک نام پایدار—مثل ⁨http://payment-service⁩—را به نمونه‌ی سالم و در دسترس وصل می‌کند.

⁨Kubernetes⁩ نمونه‌ای است که کشف سرویس را به‌صورت توکار فراهم می‌کند. فراخوان‌کننده به نام منطقی وابسته می‌ماند، نه به فهرستی از آدرس‌های شکننده. این زیرساخت استقلال دیپلوی را ممکن می‌کند، ولی خودش هم باید درست پیکربندی و پایش شود.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Benefits</div>

# Why Teams Choose Microservices

<div class="grid grid-cols-5 gap-3 mt-6">
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem; line-height:1.35">Independent deployments</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem; line-height:1.35">Targeted scaling</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem; line-height:1.35">Conditional fault isolation</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem; line-height:1.35">Technology flexibility</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.55rem; text-align:center">
    <div class="sc-card-title" style="font-size:0.95rem; line-height:1.35">Team ownership</div>
  </div>
</div>

<div class="mt-8 text-center text-base muted">Benefits appear when boundaries and dependencies are handled well—not automatically.</div>

<!--
<div dir="rtl" lang="fa">

برگردیم به همان فروشگاه آنلاین در حال رشد. دیپلوی مستقل یعنی تیم جستجو منتظر تیم پرداخت نمی‌ماند. مقیاس هدفمند یعنی جستجو را بیشتر از پرداخت بزرگ کنید. ایزولاسیون خطا مشروط است: اگر وابستگی‌ها درست مدیریت شوند، اپ ممکن است بدون پیشنهادهای توصیه‌گر همچنان قابل استفاده بماند.

انعطاف فناوری و مالکیت تیمی هم انگیزه‌اند—ولی هیچ‌کدام خودکار رخ نمی‌دهند. اگر مرزها ضعیف یا زنجیره‌ی فراخوانی همزمان بلند باشد، همین مزایا کمرنگ می‌شوند. از اسلاید بعد روی شکست‌ها و تاب‌آوری تمرکز می‌کنیم؛ این بخش را با عمق بیشتری روایت کنید.

</div>
-->

---
layout: default
class: sc
section: Cascade
---

<div class="sc-kicker">Failure Modes</div>

# How One Slow Service Causes a Cascade

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="240" height="120" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="160" y="125" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Inventory</text>
    <text x="160" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">10 s responses</text>
    <text x="160" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">slow dependency</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="290" :y1="140" :x2="360" :y2="140" color="#fb7185" :width="2.4" />
    <rect x="370" y="80" width="240" height="120" rx="16" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="490" y="125" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Order</text>
    <text x="490" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">waiting connections</text>
    <text x="490" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">and threads</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="620" :y1="140" :x2="690" :y2="140" color="#fb7185" :width="2.4" />
    <rect x="700" y="80" width="190" height="120" rx="16" fill="rgba(251,113,133,0.22)" stroke="#fb7185" stroke-width="2" />
    <text x="795" y="125" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Gateway</text>
    <text x="795" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">requests</text>
    <text x="795" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">pile up</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨Inventory⁩ به‌جای پاسخ سریع، حدود ده ثانیه طول می‌کشد. سرویس ⁨Order⁩ برای هر درخواست منتظر می‌ماند؛ اتصال‌ها و ⁨thread⁩ها پر می‌شوند. بعد درخواست‌ها در ⁨Gateway⁩ هم انباشته می‌شوند و فشار به بقیه‌ی سیستم سرایت می‌کند.

توزیع کردن سیستم حتی وقتی هر سرویس مسئولیت روشنی دارد، حالت‌های شکست جدیدی می‌سازد که در مونولیت درون‌فرایندی کمتر دیده می‌شوند. ایزولاسیون خطا فقط وقتی کار می‌کند که برای این وابستگی‌های کند و خراب صریحاً حد بگذارید—که موضوع اسلایدهای بعدی است.

</div>
-->

---
layout: default
class: sc
section: Retries
---

<div class="sc-kicker">Resilience</div>

# Bound the Wait; Retry Carefully

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="280" height="220" rx="16" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="170" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Timeout</text>
    <text x="170" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Stop waiting</text>
    <text x="170" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">e.g. 500 ms inventory</text>
    <text x="170" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">instead of hanging</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="30" width="280" height="220" rx="16" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="470" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Backoff</text>
    <text x="470" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">100 → 200 → 400 ms</text>
    <text x="470" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">+ jitter</text>
    <text x="470" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">avoid synchronized retries</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="630" y="30" width="260" height="220" rx="16" fill="rgba(251,113,133,0.10)" stroke="#fb7185" stroke-width="2" />
    <text x="760" y="80" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Payment retry</text>
    <text x="760" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Use an</text>
    <text x="760" y="160" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">idempotency key</text>
    <text x="760" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">or charge twice</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اول صبر را محدود کنید: برای موجودی مثلاً حدود پانصد میلی‌ثانیه ⁨timeout⁩ بگذارید تا اتصال‌ها تا ابد گیر نکنند. برای ⁨retry⁩ از ⁨exponential backoff⁩ استفاده کنید—صد، دویست، چهارصد میلی‌ثانیه—و ⁨jitter⁩ اضافه کنید تا همه‌ی کلاینت‌ها هم‌زمان دوباره نکوبند.

هشدار پرداخت حیاتی است: اگر شارژ را بدون ⁨idempotency key⁩ دوباره بفرستید، ممکن است مشتری دو بار شارژ شود. هرگز به‌عنوان جایگزین نگویید «فرض کنیم پرداخت موفق بوده». ⁨Retry⁩ فقط وقتی امن است که عملیات یا به‌طور طبیعی امن باشد یا با کلید یکتایی محافظت شود.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Resilience</div>

# Circuit Breakers, Bulkheads, Fallbacks

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="300" height="250" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="180" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Circuit</text>
    <text x="180" y="100" text-anchor="middle" fill="#34d399" style="font-size:14px" font-weight="700">Closed</text>
    <ScArrow :x1="180" :y1="115" :x2="180" :y2="140" color="#94a3b8" :width="1.8" />
    <text x="180" y="165" text-anchor="middle" fill="#fb7185" style="font-size:14px" font-weight="700">Open</text>
    <ScArrow :x1="180" :y1="180" :x2="180" :y2="205" color="#94a3b8" :width="1.8" />
    <text x="180" y="230" text-anchor="middle" fill="#f4c14a" style="font-size:14px" font-weight="700">Half-open</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="350" y="20" width="250" height="250" rx="16" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="475" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bulkhead</text>
    <rect x="380" y="90" width="190" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="475" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:12px">pool · Inventory</text>
    <rect x="380" y="155" width="190" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="475" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px">pool · Payment</text>
    <text x="475" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:11px">limit resources per dependency</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="20" width="270" height="250" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="755" y="55" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Fallback</text>
    <text x="755" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">OK: cached</text>
    <text x="755" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">recommendations</text>
    <text x="755" y="200" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">NOT: assume</text>
    <text x="755" y="225" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">payment succeeded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Circuit breaker⁩ وقتی خطاها از آستانه رد شوند باز می‌شود و فراخوانی‌های بعدی را سریع قطع می‌کند؛ بعد در حالت نیمه‌باز چند درخواست آزمایشی می‌فرستد تا ببیند وابستگی برگشته یا نه. ⁨Bulkhead⁩ منابع را برای هر وابستگی جدا محدود می‌کند تا یک سرویس کند همه‌ی اتصال‌ها را نبلعد.

⁨Fallback⁩ هم باید متناسب با ریسک باشد: نشان‌دادن توصیه‌های کش‌شده برای بخش غیرحیاتی منطقی است؛ فرض‌کردن موفقیت پرداخت مطلقاً قابل قبول نیست. تاب‌آوری یعنی شکست را مهار کنید، نه اینکه اثر مالی را پنهان کنید. حالا به سخت‌ترین بخش داده می‌رسیم: تراکنش‌های بین‌سرویسی.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Consistency</div>

# Separate Databases Break the Single-Transaction Model

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="340" height="200" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order Service</text>
    <rect x="110" y="110" width="200" height="90" rx="12" stroke="#f4c14a" stroke-width="2.5" fill="rgba(244,193,74,0.10)" stroke-dasharray="6 4" />
    <text x="210" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">local TX</text>
    <ScGlyph kind="db" :x="210" :y="185" :scale="0.5" label="Order DB" :labelSize="11" labelPos="none" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="460" y="140" text-anchor="middle" fill="#fb7185" style="font-size:28px" font-weight="800">≠</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="520" y="40" width="340" height="200" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
    <text x="690" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Payment Service</text>
    <rect x="570" y="110" width="200" height="90" rx="12" stroke="#f4c14a" stroke-width="2.5" fill="rgba(244,193,74,0.10)" stroke-dasharray="6 4" />
    <text x="670" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">local TX</text>
    <ScGlyph kind="db" :x="670" :y="185" :scale="0.5" label="Payment DB" :labelSize="11" labelPos="none" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size:14px">One local transaction cannot atomically cover both services · Business workflow needs explicit recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مونولیت اغلب یک پایگاه داده و یک تراکنش محلی دارید که چند جدول را با هم اتمیک عوض می‌کند. وقتی ⁨Order DB⁩ و ⁨Payment DB⁩ جدا باشند، یک تراکنش محلی نمی‌تواند هر دو سرویس را اتمیک پوشش دهد—مرز تراکنش دور هر پایگاه داده است، نه دور هر دو.

پس جریان کسب‌وکار به بازیابی صریح نیاز دارد. راه‌حل منبع برای این هماهنگی ⁨saga⁩ است—ولی ⁨saga⁩ اتمیسیته‌ی سطح پایگاه داده را بازسازی نمی‌کند؛ مجموعه‌ای از گام‌ها و جبران‌هاست. اسلاید بعد یک ⁨checkout⁩ شکست‌خورده را قدم‌به‌قدم می‌بینیم؛ اینجا روایت را آهسته‌تر و مفصل‌تر کنید.

</div>
-->

---
layout: default
class: sc
section: Saga
---

<div class="sc-kicker">Saga</div>

# Saga: Compensate a Failed Checkout

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="840" height="100" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="100" y="60" fill="#a7f3d0" style="font-size:13px" font-weight="800">Forward</text>
    <text x="280" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Create order (PENDING)</text>
    <text x="460" y="55" fill="#94a3b8" style="font-size:18px">→</text>
    <text x="560" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Charge customer</text>
    <text x="700" y="55" fill="#94a3b8" style="font-size:18px">→</text>
    <text x="800" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Reserve items</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="160" width="840" height="110" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="100" y="195" fill="#fda4af" style="font-size:13px" font-weight="800">If reservation fails</text>
    <text x="360" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Refund customer</text>
    <text x="520" y="195" fill="#94a3b8" style="font-size:18px">→</text>
    <text x="700" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Cancel order (CANCELLED)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال موجودی ناکافی: سفارش در وضعیت ⁨PENDING⁩ ساخته می‌شود، مشتری شارژ می‌شود، بعد رزرو کالا شکست می‌خورد. مسیر جبران این است: مشتری را ⁨Refund⁩ کنید و سفارش را ⁨CANCELLED⁩ کنید.

تأکید کنید که ⁨Refund⁩ و لغو، عملیات کسب‌وکار جداگانه‌اند—نه یک ⁨rollback⁩ آنی پایگاه داده. ممکن است جبران فوری تمام نشود، نیاز به تلاش مجدد داشته باشد، و وضعیت میانی برای کاربر و پشتیبانی قابل مشاهده بماند. ⁨Saga⁩ هماهنگی صریح شکست است، نه جادوی تراکنش توزیع‌شده.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Workflow State</div>

# Make Workflow State Explicit

<div class="sc-lead"><b>PENDING → PAID → CONFIRMED / CANCELLED</b></div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="130" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">PENDING</text>
    <ScArrow :x1="180" :y1="48" :x2="220" :y2="48" color="#94a3b8" :width="2" />
    <rect x="230" y="20" width="100" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="280" y="52" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">PAID</text>
    <ScArrow :x1="340" :y1="48" :x2="380" :y2="48" color="#94a3b8" :width="2" />
    <rect x="390" y="20" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">CONFIRMED</text>
    <text x="560" y="48" fill="#94a3b8" style="font-size:16px">/</text>
    <rect x="580" y="20" width="140" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="650" y="52" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">CANCELLED</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="110" width="280" height="130" rx="14" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="180" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Choreography</text>
    <text x="180" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Services react to events</text>
    <text x="180" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">decentralized</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="340" y="110" width="280" height="130" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="480" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Orchestration</text>
    <text x="480" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Coordinator directs steps</text>
    <text x="480" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">easier for long workflows</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="640" y="110" width="250" height="130" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="765" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Outbox</text>
    <text x="765" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">State change + event</text>
    <text x="765" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one local transaction</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وضعیت‌های میانی مثل ⁨PENDING⁩ و ⁨PAID⁩ باید برای کاربر و پشتیبانی قابل دیدن باشند؛ سیستم نباید وانمود کند همه‌چیز یا تمام‌شده است یا هیچ. برای هماهنگی، ⁨choreography⁩ یعنی سرویس‌ها به رویدادها واکنش نشان دهند؛ ⁨orchestration⁩ یعنی یک هماهنگ‌کننده گام‌ها را هدایت کند—و برای جریان‌های طولانی معمولاً دنبال‌کردنش آسان‌تر است.

⁨Transactional outbox⁩ دقیقاً از این محافظت می‌کند: تغییر وضعیت محلی و رویداد مربوطه با هم در یک تراکنش محلی ذخیره می‌شوند، تا یکی بدون دیگری گم نشود. این هنوز تراکنش بین‌سرویسی نیست؛ فقط اطمینان می‌دهد انتشار رویداد با وضعیت محلی هم‌تراز بماند.

</div>
-->

---
layout: default
class: sc
section: Queries
---

<div class="sc-kicker">Cross-Service Queries</div>

# Cross-Service Queries: API Composition

<div class="sc-lead"><b>Dashboard → Composer → Orders + Users + Shipping</b> · Simple queries: useful · Large result sets: many calls</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="140" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Dashboard</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="190" :y1="135" :x2="280" :y2="135" color="#5eead4" :width="2.2" flow />
    <rect x="290" y="90" width="160" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="370" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Composer</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="460" :y1="110" :x2="560" :y2="55" color="#a5b4fc" :width="2" />
    <ScArrow :x1="460" :y1="135" :x2="560" :y2="135" color="#a5b4fc" :width="2" />
    <ScArrow :x1="460" :y1="160" :x2="560" :y2="220" color="#a5b4fc" :width="2" />
    <rect x="570" y="25" width="300" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Orders · order details</text>
    <rect x="570" y="110" width="300" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Users · customer name</text>
    <rect x="570" y="195" width="300" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="225" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Shipping · status</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Join⁩ یکپارچه‌ی ⁨SQL⁩ روی داده‌ی متعلق به چند سرویس مستقیماً در دسترس نیست. یک راه این است که یک ⁨Composer⁩ داشبورد از چند سرویس داده جمع کند: جزئیات سفارش، نام مشتری، وضعیت ارسال.

برای پرس‌وجوهای ساده مفید است. برای مجموعه‌های بزرگ—مثلاً نمایش حدود ده هزار سفارش—ممکن است به هزاران فراخوانی نیاز شود. عدد دقیق را اختراع نکنید؛ نکته این است که ترکیب ⁨API⁩ در مقیاس بزرگ گران و شکننده می‌شود. اسلاید بعد جایگزین خواندن بهینه‌شده را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Read Model
---

<div class="sc-kicker">Cross-Service Queries</div>

# Cross-Service Queries: Read-Optimized View

<div class="sc-lead"><b>Service events → Order Dashboard View → Dashboard</b> · Fast combined reads · Temporarily stale data</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="120" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="100" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Orders</text>
    <rect x="40" y="100" width="120" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="100" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Users</text>
    <rect x="40" y="170" width="120" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="100" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Shipping</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="170" :y1="55" :x2="280" :y2="120" color="#d8b4fe" :width="2" dashed />
    <ScArrow :x1="170" :y1="125" :x2="280" :y2="135" color="#d8b4fe" :width="2" dashed />
    <ScArrow :x1="170" :y1="195" :x2="280" :y2="150" color="#d8b4fe" :width="2" dashed />
    <text x="220" y="90" fill="#e9d5ff" style="font-size:11px">events</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="290" y="80" width="280" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="430" y="125" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Order Dashboard View</text>
    <text x="430" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">preassembled read model</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="580" :y1="130" :x2="700" :y2="130" color="#5eead4" :width="2.2" flow />
    <rect x="710" y="95" width="170" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="795" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Dashboard</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اینجا رویدادهای سرویس‌ها یک نمای خواندن ترکیبی برای داشبورد را تغذیه می‌کنند. داده از قبل سرهم شده، پس خواندن ترکیبی سریع است—برخلاف ترکیب زنده‌ی چند ⁨API⁩ برای هر درخواست.

چون به‌روزرسانی ناهمزمان است، نما ممکن است موقتاً از منابع عقب بماند. این رابطه نزدیکی با ⁨CQRS⁩ دارد: مدل نوشتن و مدل خواندن از هم جدا می‌شوند. وارد جزئیات پیاده‌سازی فراتر از این ایده نشوید؛ کافی است بگویید سرعت خواندن را با پذیرش تأخیر موقتی معامله می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Observability</div>

# Observe One Request Across Many Services

<div class="sc-lead"><b>Trace ID across services</b> · Traces · Logs · Metrics</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="140" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Gateway</text>
    <ScArrow :x1="190" :y1="70" :x2="260" :y2="70" color="#a5b4fc" :width="2" flow />
    <rect x="270" y="40" width="140" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="340" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Order</text>
    <ScArrow :x1="420" :y1="70" :x2="490" :y2="70" color="#a5b4fc" :width="2" flow />
    <rect x="500" y="40" width="160" height="60" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="580" y="75" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Payment · slow</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="140" width="620" height="50" rx="12" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="350" y="170" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">trace-id: 7f3a… shared across the path</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <text x="120" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Traces: path + timing</text>
    <text x="400" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Logs: related events</text>
    <text x="700" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Metrics: latency · errors · throughput</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در مونولیت یک ⁨stack trace⁩ اغلب کافی است. بین سرویس‌ها باید ⁨trace context⁩ را منتشر کنید تا یک ⁨Trace ID⁩ در ⁨Gateway → Order → Payment⁩ یکسان بماند و بتوانید ⁨span⁩ کند ⁨Payment⁩ را ببینید—بدون اختراع عدد مدت‌زمان مشخص.

لاگ‌ها را با همان ⁨Trace ID⁩ جور کنید؛ متریک‌ها تصویر وسیع‌تری از تأخیر، خطا و توان عملیاتی می‌دهند. ابزارهایی مثل ⁨OpenTelemetry⁩، ⁨Jaeger⁩ و ⁨Grafana⁩ فقط به‌عنوان نمونه‌های نام‌برده در منبع کافی‌اند. بدون مشاهده‌پذیری، دیباگ توزیع‌شده حدس و گمان می‌شود.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Operations</div>

# The Operational Bill

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="220" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="280" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Payments</text>
    <rect x="380" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="440" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="540" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="600" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Shipping</text>
    <rect x="700" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="760" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Search</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="80" y="110" width="760" height="160" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="145" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared operational foundation</text>
    <text x="220" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">More deployments & pipelines</text>
    <text x="520" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Monitoring & on-call</text>
    <text x="780" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Config & secrets</text>
    <text x="220" y="225" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">API versioning</text>
    <text x="520" y="225" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Harder local dev & testing</text>
    <text x="780" y="225" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">More network security</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

میکروسرویس‌ها بخشی از درد هماهنگی کد و تیم را با پیچیدگی ارتباط و عملیات عوض می‌کنند—نه اینکه خودکار برتر باشند. دیپلوی و پایپ‌لاین بیشتر، پایش و ⁨on-call⁩، پیکربندی و اسرار، نسخه‌بندی ⁨API⁩، سخت‌تر شدن توسعه و تست محلی، و امنیت شبکه‌ی بیشتر همه بخشی از قبض‌اند.

کانتینر و ⁨Kubernetes⁩ ممکن است دیپلوی را مدیریت‌پذیرتر کنند، ولی نگهداری خودشان را هم می‌آورند. اعتبارنامه‌ی محدود و احراز هویت سرویس‌به‌سرویس—اغلب با ⁨mutual TLS⁩ یا توکن‌های کوتاه‌عمر—ضروری می‌شود. این را به‌عنوان مبادله ببینید، نه رد کامل معماری.

</div>
-->

---
layout: default
class: sc
section: Warning
---

<div class="sc-kicker">Warning Signs</div>

# The Distributed Monolith Trap

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="40" width="140" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="150" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="280" y="40" width="140" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="350" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Payments</text>
    <rect x="480" y="40" width="140" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="550" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="680" y="40" width="140" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="750" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Shipping</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="150" :y1="120" :x2="350" :y2="180" color="#fb7185" :width="1.8" />
    <ScArrow :x1="350" :y1="120" :x2="350" :y2="180" color="#fb7185" :width="1.8" />
    <ScArrow :x1="550" :y1="120" :x2="450" :y2="180" color="#fb7185" :width="1.8" />
    <ScArrow :x1="750" :y1="120" :x2="550" :y2="180" color="#fb7185" :width="1.8" />
    <rect x="250" y="185" width="400" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="450" y="218" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Shared database · coupled releases</text>
  </g>
</svg>

<div class="sc-lead mt-2" style="text-align:center"><b>Multiple services, one shared database?</b> · <b>One feature, five coordinated deployments?</b> · <b>Every request, a long synchronous chain?</b></div>
<div class="text-center text-sm muted mt-2">Distributed costs without independent evolution.</div>

<!--
<div dir="rtl" lang="fa">

نشانه‌های هشدار: چند سرویس با یک پایگاه داده‌ی مشترک؛ یک فیچر که پنج دیپلوی هماهنگ می‌خواهد؛ هر درخواست یک زنجیره‌ی بلند همزمان؛ جلسات انتشار مشترک که همه را قفل می‌کند. هزینه‌ی توزیع را پرداخته‌اید بدون استقلال تکامل.

آزمون عملی منبع این است: آیا یک سرویس معمولاً می‌تواند بدون هماهنگی تغییر در چند سرویس دیگر عوض و دیپلوی شود؟ اگر جواب پایدار «نه» است، مرزها را دوباره فکر کنید. ظاهر میکروسرویس کافی نیست—رفتار استقلال مهم است.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When Is It Worth It?

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="250" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="240" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Better fit</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Many independent teams</text>
    <text x="240" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Different scaling needs</text>
    <text x="240" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Clearer domain</text>
    <text x="240" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Capacity to operate services</text>
    <text x="240" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Signals — not universal thresholds</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="410" height="250" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="685" y="60" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Poor fit</text>
    <text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Small new-product team</text>
    <text x="685" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Fast-changing requirements</text>
    <text x="685" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Unclear boundaries</text>
    <text x="685" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Insufficient operations capacity</text>
    <text x="685" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">A solid monolith often wins first</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

میکروسرویس‌ها برای حل مشکلات مشخص دیپلوی، مقیاس، ایزولاسیون خطا، و مالکیت تیم‌اند—نه برای شیک بودن معماری. وقتی تیم‌های مستقل زیادند، نیازهای مقیاس فرق می‌کند، دامنه روشن‌تر است، و ظرفیت عملیات دارید، تناسب بهتر است.

برای تیم کوچک محصول جدید، نیازمندی‌های سریع‌تغییر، مرزهای مبهم، یا ظرفیت عملیات ناکافی، مونولیت ساخت‌یافته معمولاً شروع بهتری است. وقتی نیاز روشن شد—مثلاً یک قابلیت باید مستقلاً مقیاس یا دیپلوی شود—آن قابلیت را استخراج کنید. این آستانه‌های جهان‌شمول نیستند؛ تصمیم زمینه‌ای است.

</div>
-->

---
layout: default
class: sc
section: Takeaways
---

<div class="sc-kicker">Takeaways</div>

# The Architecture Decision in One Sentence

<div class="sc-lead"><b>Start with clear boundaries.</b> Extract services when independence is worth distributed complexity.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="260" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="170" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Modular monolith</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">clear internal modules</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="310" :y1="70" :x2="380" :y2="70" color="#f4c14a" :width="2.2" />
    <rect x="390" y="20" width="180" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="480" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Extract</text>
    <text x="480" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">when needed</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="580" :y1="70" :x2="650" :y2="70" color="#94a3b8" :width="2" />
    <rect x="660" y="15" width="110" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="715" y="45" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Search</text>
    <rect x="660" y="75" width="110" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="715" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">…others stay</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="150" width="680" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Closing question</text>
    <text x="460" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Which capability would you extract first—and why?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: با مرزهای روشن شروع کنید—اغلب داخل یک مونولیت ماژولار. سرویس را وقتی استخراج کنید که استقلال دیپلوی یا مقیاس واقعاً ارزش پیچیدگی توزیع‌شده را داشته باشد؛ نه برای زیاد کردن تعداد سرویس‌ها. مالکیت داده، انتخاب ارتباط، تاب‌آوری، ثبات با ⁨saga⁩، مشاهده‌پذیری، و قبض عملیات همه‌ی یک تصمیم‌اند.

از خودتان بپرسید: کدام قابلیت را اول جدا می‌کنید و چرا؟ جواب باید به نیاز استقلال وصل باشد—مثلاً مقیاس جستجو یا انتشار جداگانه‌ی پرداخت—نه به مد معماری. ممنون که تا پایان همراه بودید.

</div>
-->
