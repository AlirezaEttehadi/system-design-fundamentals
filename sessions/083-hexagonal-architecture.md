---
theme: default
title: Hexagonal Architecture
info: |
  Hexagonal Architecture — System Design Fundamentals, Session 83.
  A Persian-narrated educational video covering Ports and Adapters:
  the order-service problem, core vs ports vs adapters, driving and
  driven sides, the dependency rule, end-to-end request flow,
  composition root, testing by boundary, swapping adapters, costs,
  common mistakes, related styles, and when the pattern fits.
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
  ogTitle: Hexagonal Architecture
  ogDescription: Keep business logic at the center — Ports and Adapters
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 83</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Hexagonal<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-4 text-xl muted leading-snug">Keep Business Logic at the Center</div>
<div class="mt-5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.18rem 0.7rem">Ports and Adapters</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <polygon points="230,28 372,110 372,210 230,292 88,210 88,110" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="230" cy="160" r="58" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="230" y="154" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Core</text>
    <text x="230" y="176" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business rules</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="28" y="42" width="72" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="64" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">HTTP</text>
    <rect x="360" y="42" width="72" height="36" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="396" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">CLI</text>
    <rect x="28" y="242" width="72" height="36" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="64" y="265" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">DB</text>
    <rect x="360" y="242" width="72" height="36" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="396" y="265" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Stripe</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی هشتاد و سوم از ⁨System Design Fundamentals⁩. امروز ⁨Hexagonal Architecture⁩ـه، همون ⁨Ports and Adapters⁩. شعارش اینه که منطق کسب‌وکار وسط بمونه.

هدف الگو ساده‌ست. منطق کسب‌وکار رو طوری وسط نگه دارید که به ⁨HTTP⁩، دیتابیس، فریم‌ورک، و سرویس بیرونی وابسته نباشه. ساختارش رو می‌بینیم، فایده و هزینه‌ش رو هم، و آخرش می‌پرسیم کی واقعاً می‌ارزه.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">Example</div>

# The Order Service: One Rule, Many Technologies

<div class="sc-lead"><b>Place an Order</b> · Check stock · Charge payment · Save order</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="460" cy="150" r="78" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.5" />
    <text x="460" y="140" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Place an Order</text>
    <text x="460" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:13px">business action</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="60" y="40" width="160" height="56" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="140" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="700">HTTP</text>
    <text x="140" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">request / response</text>
    <ScArrow :x1="230" :y1="68" :x2="390" :y2="120" color="#7dd3fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="700" y="40" width="160" height="56" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="780" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">SQL / ORM</text>
    <text x="780" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">persist order</text>
    <ScArrow :x1="690" :y1="68" :x2="530" :y2="120" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="380" y="240" width="160" height="48" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="270" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="700">Stripe</text>
    <ScArrow :x1="460" :y1="228" :x2="460" :y2="240" color="#fb7185" :width="2" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="300" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Check stock</text>
    <text x="620" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Charge · Save</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای اینکه دستتون بیاد، یه سرویس سفارش فروشگاه آنلاین رو فرض کنید. کار کسب‌وکاری ساده‌ست: سفارش ثبت کنید. موجودی رو چک کنید، پرداخت بگیرید، سفارش رو ذخیره کنید.

دور همین کار ساده کلی تکنولوژی نشسته. ورودی از ⁨HTTP⁩ میاد، ذخیره با ⁨SQL⁩ یا ⁨ORM⁩ انجام می‌شه، پرداخت از ⁨Stripe⁩ رد می‌شه. سوال اینه: وقتی این تکنولوژی‌ها دور منطق جمع می‌شن، خود منطق کجا می‌مونه؟

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# When Business Logic Gets Tangled

<div class="sc-lead">One handler. Many technical concerns. Rules buried in the middle.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="120" y="20" width="680" height="260" rx="18" fill="rgba(248,113,113,0.06)" stroke="rgba(248,113,113,0.4)" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Order handler</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="150" y="70" width="180" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="240" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">HTTP request handling</text>
    <rect x="360" y="70" width="180" height="48" rx="12" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2" />
    <text x="450" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Pricing decision</text>
    <rect x="570" y="70" width="180" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="660" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">SQL query</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="150" y="145" width="180" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="240" y="175" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Payment SDK</text>
    <rect x="360" y="145" width="180" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="450" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">ORM write</text>
    <rect x="570" y="145" width="180" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="660" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">JSON response</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Business rules buried among infrastructure concerns</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دردسر از جایی شروع می‌شه که یه ⁨handler⁩ همه‌چیز رو قاطی می‌کنه. ورودی ⁨HTTP⁩ رو می‌خونه، موجودی رو با ⁨SQL⁩ چک می‌کنه، ⁨SDK⁩ پرداخت رو صدا می‌زنه، با ⁨ORM⁩ ذخیره می‌کنه، و جواب ⁨JSON⁩ می‌سازه.

وسط این کارها، تصمیم واقعی کسب‌وکار، مثل قیمت‌گذاری یا تخفیف، زیر لایه‌ی تکنولوژی گم می‌شه. خوندن کد سخت می‌شه، چون معلوم نیست کجا قانونه و کجا جزئیات فنی.

</div>
-->

---
layout: default
class: sc
section: Cost
---

<div class="sc-kicker">Cost of Coupling</div>

# The Cost of Coupling

<div class="sc-lead">Tangled handlers make change and testing expensive.</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card bad" style="padding:1.1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fda4af">Harder to test</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">A discount rule may need infrastructure and a payment fake just to run.</div>
  </div>
  <div class="sc-card bad" style="padding:1.1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fda4af">Harder to change providers</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">Swapping a payment vendor can spread through business logic.</div>
  </div>
  <div class="sc-card bad" style="padding:1.1rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fda4af">Duplicated rules</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">A second entry point—such as a queue—can copy the same rules.</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این قاطی شدن سه تا هزینه‌ی مشخص داره. اول، تست سخت می‌شه. برای امتحان یه قانون تخفیف ممکنه زیرساخت واقعی و یه ⁨fake⁩ پرداخت لازم بشه. دوم، عوض کردن ⁨provider⁩، مثلاً سرویس پرداخت، توی منطق کسب‌وکار پخش می‌شه.

سوم، اگه نقطه‌ی ورود دوم مثل صف پیام اضافه کنید، همون قانون‌ها دوباره کپی می‌شن. نتیجه اینه که عوض کردن تکنولوژی و اضافه کردن کانال ورودی، هم گرون می‌شه هم پرریسک.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Core Idea</div>

# The Core Idea: Ports and Adapters

<div class="sc-lead"><b>Application Core</b> · Ports · Adapters · The hexagon is a metaphor</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <polygon points="460,36 590,110 590,190 460,264 330,190 330,110" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="2" />
    <circle cx="460" cy="150" r="52" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="460" y="145" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Application</text>
    <text x="460" y="166" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Core</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="460" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Ports</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="50" width="130" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">REST API</text>
    <ScArrow :x1="180" :y1="74" :x2="330" :y2="120" color="#7dd3fc" :width="2" />
    <rect x="40" y="200" width="130" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="230" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">CLI</text>
    <ScArrow :x1="180" :y1="224" :x2="330" :y2="180" color="#7dd3fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="750" y="50" width="130" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="815" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Postgres</text>
    <ScArrow :x1="740" :y1="74" :x2="590" :y2="120" color="#5eead4" :width="2" />
    <rect x="750" y="200" width="130" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="815" y="230" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Email</text>
    <ScArrow :x1="740" :y1="224" :x2="590" :y2="180" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="460" y="292" text-anchor="middle" fill="#93a6bd" style="font-size:13px">The hexagon is a metaphor — six sides have no special meaning</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Hexagonal Architecture⁩، که بهش ⁨Ports and Adapters⁩ هم می‌گن، رو ⁨Alistair Cockburn⁩ سال ۲۰۰۵ معرفی کرد. ایده‌ی وسط اینه: هسته‌ی اپلیکیشن جدا باشه و با دنیای بیرون فقط از راه ⁨port⁩ و ⁨adapter⁩ حرف بزنه.

هسته قانون کسب‌وکار رو نگه می‌داره. ⁨Port⁩ها قرارداد مرزن. ⁨Adapter⁩ها تکنولوژی قابل تعویضن، مثل ⁨REST API⁩، ⁨CLI⁩، ⁨Postgres⁩، یا ایمیل. شکل شش‌ضلعی فقط یه استعاره‌ست. شش ضلع معنی خاصی ندارن.

</div>
-->

---
layout: default
class: sc
section: Core
---

<div class="sc-kicker">Application Core</div>

# What Belongs in the Core?

<div class="sc-lead"><b>Domain Model</b> + <b>Use Cases</b> · Plain application code · No frameworks inside</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="20" width="420" height="260" rx="18" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="290" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Application Core</text>
    <rect x="110" y="80" width="170" height="160" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="195" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Domain Model</text>
    <text x="195" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:13px">Order</text>
    <text x="195" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:13px">OrderItem</text>
    <text x="195" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:13px">Customer</text>
    <rect x="300" y="80" width="170" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="385" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Use Cases</text>
    <text x="385" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">PlaceOrder</text>
    <text x="385" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">CancelOrder</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="560" y="40" width="300" height="220" rx="18" fill="rgba(16,27,43,0.85)" stroke="#2a3f5c" stroke-width="1.8" />
    <text x="710" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:14px" font-weight="800">Keep outside</text>
    <text x="710" y="125" text-anchor="middle" fill="#fda4af" style="font-size:14px">Framework annotations</text>
    <text x="710" y="160" text-anchor="middle" fill="#fda4af" style="font-size:14px">Database imports</text>
    <text x="710" y="195" text-anchor="middle" fill="#fda4af" style="font-size:14px">Vendor SDKs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هسته دو بخش داره. ⁨Domain Model⁩ مفهوم و قانون کسب‌وکار رو نگه می‌داره، مثل ⁨Order⁩، ⁨OrderItem⁩، و ⁨Customer⁩. ⁨Use Case⁩ کار اپلیکیشن رو توصیف می‌کنه، مثل ⁨PlaceOrder⁩ یا ⁨CancelOrder⁩.

یه چیزی رو یادتون باشه. هسته کد معمولی اپلیکیشنه. جای ⁨import⁩ دیتابیس، ⁨annotation⁩ فریم‌ورک، یا ⁨SDK⁩ فروشنده نیست. تکنولوژی بیرون می‌مونه تا قانون کسب‌وکار مستقل بمونه.

</div>
-->

---
layout: default
class: sc
section: Ports
---

<div class="sc-kicker">Ports</div>

# Ports: Contracts in Business Language

<div class="sc-lead">Interfaces owned by the core · What the core needs or offers</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="460" cy="150" r="70" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="460" y="145" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Core</text>
    <text x="460" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">owns the ports</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="50" width="200" height="56" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="180" y="84" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="700">OrderRepository</text>
    <ScArrow :x1="290" :y1="78" :x2="400" :y2="120" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="640" y="50" width="200" height="56" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="740" y="84" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="700">PaymentGateway</text>
    <ScArrow :x1="630" :y1="78" :x2="520" :y2="120" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="360" y="240" width="200" height="48" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="270" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="700">Notifier</text>
    <ScArrow :x1="460" :y1="220" :x2="460" :y2="240" color="#a5b4fc" :width="2" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Port⁩ یه ⁨interface⁩ـه که مال هسته‌ست و به زبان کسب‌وکار نوشته می‌شه، نه به زبان تکنولوژی. مثال‌هاش ⁨OrderRepository⁩، ⁨PaymentGateway⁩، و ⁨Notifier⁩ان.

هر ⁨port⁩ می‌گه هسته به چی نیاز داره یا چی ارائه می‌ده. نمی‌گه چطور با ⁨Postgres⁩ حرف بزنید، یا چطور ⁨Stripe API⁩ رو صدا بزنید. تکنولوژی پشت ⁨adapter⁩ می‌مونه. قرارداد وسط می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Driving
---

<div class="sc-kicker">Driving / Inbound</div>

# Driving Side: How Work Enters

<div class="sc-lead">Several adapters · One use case · Business decisions stay in the core</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="150" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">REST Controller</text>
    <rect x="40" y="100" width="150" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Kafka Consumer</text>
    <rect x="40" y="170" width="150" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">CLI</text>
    <rect x="40" y="240" width="150" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="270" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Test</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="200" :y1="54" :x2="320" :y2="140" color="#7dd3fc" :width="2" />
    <ScArrow :x1="200" :y1="124" :x2="320" :y2="148" color="#7dd3fc" :width="2" />
    <ScArrow :x1="200" :y1="194" :x2="320" :y2="156" color="#7dd3fc" :width="2" />
    <ScArrow :x1="200" :y1="264" :x2="320" :y2="164" color="#7dd3fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="330" y="110" width="160" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="410" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Driving port</text>
    <text x="410" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">inbound contract</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :x1="500" :y1="150" :x2="580" :y2="150" color="#f4c14a" :width="2.4" />
    <circle cx="700" cy="150" r="70" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="700" y="140" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">PlaceOrder</text>
    <text x="700" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:12px">use case</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سمت ⁨Driving⁩، یا ⁨Inbound⁩، جاییه که کار وارد سیستم می‌شه. چند تا ⁨adapter⁩ می‌تونن یه ⁨use case⁩ رو راه بندازن. ⁨REST Controller⁩، ⁨Kafka Consumer⁩، ⁨CLI⁩، و حتی تست، همه می‌تونن همون ⁨PlaceOrder⁩ رو از یه ⁨driving port⁩ صدا بزنن.

کار ⁨adapter⁩ ورودی اینه: ورودی رو ⁨parse⁩ کنه، قالب رو چک کنه، و نتیجه رو ⁨map⁩ کنه. تصمیم کسب‌وکار داخل هسته می‌مونه، نه داخل ⁨controller⁩ یا مصرف‌کننده‌ی صف.

</div>
-->

---
layout: default
class: sc
section: Driven
---

<div class="sc-kicker">Driven / Outbound</div>

# Driven Side: How the Core Uses the Outside World

<div class="sc-lead">Core calls business-named ports · Adapters implement the technology</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="160" cy="150" r="70" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="160" y="145" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Core</text>
    <text x="160" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">calls ports</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="320" y="30" width="200" height="52" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="420" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">OrderRepository</text>
    <rect x="320" y="124" width="200" height="52" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="420" y="156" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">PaymentGateway</text>
    <rect x="320" y="218" width="200" height="52" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="420" y="250" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Notifier</text>
    <ScArrow :x1="240" :y1="120" :x2="310" :y2="56" color="#a5b4fc" :width="2" />
    <ScArrow :x1="240" :y1="150" :x2="310" :y2="150" color="#a5b4fc" :width="2" />
    <ScArrow :x1="240" :y1="180" :x2="310" :y2="244" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="640" y="30" width="200" height="52" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="740" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Postgres</text>
    <rect x="640" y="124" width="200" height="52" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="740" y="156" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Stripe</text>
    <rect x="640" y="218" width="200" height="52" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="740" y="250" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Email service</text>
    <ScArrow :x1="530" :y1="56" :x2="630" :y2="56" color="#5eead4" :width="2" />
    <ScArrow :x1="530" :y1="150" :x2="630" :y2="150" color="#5eead4" :width="2" />
    <ScArrow :x1="530" :y1="244" :x2="630" :y2="244" color="#5eead4" :width="2" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سمت ⁨Driven⁩، یا ⁨Outbound⁩، جاییه که هسته برای کار با دنیای بیرون از ⁨port⁩ استفاده می‌کنه. هسته ⁨OrderRepository⁩، ⁨PaymentGateway⁩، و ⁨Notifier⁩ رو صدا می‌زنه. مستقیم نمی‌ره سراغ ⁨SQL⁩ یا ⁨Stripe SDK⁩.

⁨Adapter⁩ها این قرارداد رو پیاده می‌کنن. ذخیره‌ی سفارش با ⁨Postgres⁩، پرداخت با ⁨Stripe⁩، اعلان با سرویس ایمیل. ⁨adapter⁩ جزئیات تکنولوژی رو هندل می‌کنه و نتیجه‌ای برمی‌گردونه که هسته می‌فهمه.

</div>
-->

---
layout: default
class: sc
section: Dependencies
---

<div class="sc-kicker">Dependency Rule</div>

# The Dependency Rule

<div class="sc-lead"><b>Dependencies point inward</b> · Runtime call ≠ source dependency</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card" style="padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Runtime call</div>
    <div class="sc-card-sub mt-2" style="font-size:1rem; color:#eaf0f8">Core → port → adapter</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-3">
      <rect x="20" y="40" width="90" height="44" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
      <text x="65" y="68" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Core</text>
      <ScArrow :x1="120" :y1="62" :x2="155" :y2="62" color="#f4c14a" :width="2" />
      <rect x="165" y="40" width="90" height="44" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
      <text x="210" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Port</text>
      <ScArrow :x1="265" :y1="62" :x2="300" :y2="62" color="#5eead4" :width="2" />
      <rect x="310" y="40" width="70" height="44" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="345" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Adapter</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:1rem 1.1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Source dependency</div>
    <div class="sc-card-sub mt-2" style="font-size:1rem; color:#eaf0f8">Adapter → core-owned port</div>
    <svg viewBox="0 0 400 120" class="sc-svg mt-3">
      <rect x="20" y="40" width="90" height="44" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="65" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Adapter</text>
      <ScArrow :x1="120" :y1="62" :x2="200" :y2="62" color="#a5b4fc" :width="2" />
      <rect x="210" y="40" width="160" height="44" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
      <text x="290" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Core-owned port</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اینجا خیلی‌ها قاطی می‌کنن. موقع اجرا، هسته ⁨port⁩ رو صدا می‌زنه و کار می‌رسه به ⁨adapter⁩. یعنی ⁨core⁩ به ⁨port⁩ به ⁨adapter⁩. ولی توی وابستگی سورس، جهت برعکسه. ⁨adapter⁩ به ⁨interface⁩ مال هسته وابسته‌ست و هسته ⁨adapter⁩ بتنی رو ⁨import⁩ نمی‌کنه.

این همون ⁨Dependency Inversion Principle⁩ـه. هسته قرارداد رو تعریف می‌کنه، بیرون پیاده‌ش می‌کنه. وابستگی سورس به سمت داخل اشاره می‌کنه، حتی وقتی جریان صدا زدن موقع اجرا به سمت بیرون می‌ره. ⁨runtime call⁩ با ⁨source dependency⁩ یکی نیست.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">Walkthrough</div>

# One Request, End to End

<div class="sc-lead"><code>POST /orders</code> → PlaceOrder → charge · save → <code>201 Created</code></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="20" y="110" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="75" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Customer</text>
    <text x="75" y="160" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">App</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="140" :y1="145" :x2="180" :y2="145" color="#7dd3fc" :width="2" label="POST /orders" :ly="-14" :labelSize="11" />
    <rect x="190" y="100" width="130" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="255" y="135" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">REST Adapter</text>
    <text x="255" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Validate JSON</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="330" :y1="145" :x2="380" :y2="145" color="#f4c14a" :width="2" />
    <circle cx="460" cy="145" r="55" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="135" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PlaceOrder</text>
    <text x="460" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Check rules</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="460" :y1="200" :x2="460" :y2="230" color="#5eead4" :width="2" />
    <rect x="360" y="235" width="200" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="265" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">PaymentGateway.charge()</text>
    <text x="700" y="265" fill="#93a6bd" style="font-size:12px">→ Stripe Adapter</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="600" y="100" width="140" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="670" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">OrderRepository</text>
    <text x="670" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">.save()</text>
    <text x="670" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ Postgres</text>
    <ScArrow :x1="515" :y1="145" :x2="590" :y2="145" color="#5eead4" :width="2" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="190" :y1="160" :x2="140" :y2="160" color="#34d399" :width="2" dashed />
    <text x="75" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">201 Created</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه درخواست کامل رو دنبال کنیم. اپ مشتری ⁨POST /orders⁩ می‌فرسته. ⁨adapter⁩ مربوط به ⁨REST⁩، ⁨JSON⁩ رو ⁨validate⁩ و ⁨map⁩ می‌کنه، بعد ⁨PlaceOrder⁩ رو صدا می‌زنه. هسته سفارش رو می‌سازه و قانون کسب‌وکار رو چک می‌کنه.

بعد ⁨PaymentGateway.charge()⁩ رو صدا می‌زنه. پیاده‌سازیش ⁨adapter⁩ مربوط به ⁨Stripe⁩ـه. و ⁨OrderRepository.save()⁩ که ⁨adapter⁩ مربوط به ⁨Postgres⁩ انجامش می‌ده. آخرش همون ⁨adapter⁩ رست جواب ⁨201 Created⁩ رو قالب‌بندی می‌کنه. ⁨HTTP⁩، ⁨Stripe⁩، و ⁨SQL⁩ لبه می‌مونن. هسته فقط با ⁨port⁩ها حرف می‌زنه.

</div>
-->

---
layout: default
class: sc
section: Wiring
---

<div class="sc-kicker">Composition Root</div>

# Wiring at the Composition Root

<div class="sc-lead">Startup chooses adapters · Same core · Different wiring</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card" style="padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Production</div>
    <div class="sc-card-sub mt-2" style="font-size:1rem">Postgres + Stripe</div>
    <div class="mt-4 sc-list" style="font-size:0.95rem">
      <div class="item">Wire real repository adapter</div>
      <div class="item">Wire Stripe payment adapter</div>
      <div class="item">Pass both into the core</div>
    </div>
  </div>
  <div class="sc-card" style="padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Test</div>
    <div class="sc-card-sub mt-2" style="font-size:1rem">In-memory repository + fake payment gateway</div>
    <div class="mt-4 sc-list" style="font-size:0.95rem">
      <div class="item">Swap in substitutes</div>
      <div class="item">Same use cases</div>
      <div class="item">No real DB or Stripe</div>
    </div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.75rem 1.1rem; text-align:center">
  <span style="color:#c7d2fe; font-weight:700">Composition root</span>
  <span class="muted" style="margin:0 0.6rem">·</span>
  <span class="muted">DI frameworks can automate wiring — the principle does not require one</span>
</div>

<!--
<div dir="rtl" lang="fa">

موقع استارت برنامه، همون ⁨composition root⁩، ⁨adapter⁩های بتنی انتخاب می‌شن و به هسته پاس داده می‌شن. هسته یکیه، سیم‌کشی فرق می‌کنه.

پروداکشن معمولاً ⁨Postgres⁩ و ⁨Stripe⁩ـه. ⁨adapter⁩ ریپازیتوری واقعی و ⁨adapter⁩ پرداخت ⁨Stripe⁩ سیم می‌شن و هر دو می‌رن داخل هسته. توی تست، ریپازیتوری ⁨in-memory⁩ و ⁨payment gateway⁩ جعلی جاشون رو می‌گیرن. همون ⁨use case⁩ها، بدون دیتابیس واقعی و بدون ⁨Stripe⁩.

فریم‌ورک ⁨Dependency Injection⁩ می‌تونه این سیم‌کشی رو خودکار کنه، ولی خود اصل الگو به فریم‌ورک وابسته نیست. مهم اینه که هسته ثابت بمونه و فقط سیم‌کشی عوض بشه.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Structure</div>

# Structure Helps; Boundaries Enforce

<div class="sc-lead">Folders clarify intent · Lint rules or architecture tests enforce direction</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="200" height="180" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="160" y="90" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">domain/</text>
    <text x="160" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">concepts &amp; rules</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="300" y="40" width="200" height="180" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">application/</text>
    <text x="400" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">use cases · ports</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="540" y="40" width="200" height="180" rx="16" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="640" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">adapters/</text>
    <text x="640" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">REST · DB · Stripe</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="740" :y1="160" :x2="520" :y2="160" color="#f4c14a" :width="2.2" />
    <ScArrow :x1="500" :y1="160" :x2="280" :y2="160" color="#f4c14a" :width="2.2" />
    <text x="510" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Lint rule or architecture test → block domain/application importing adapters/</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه چیدمان پوشه‌ی اجباری وجود نداره. ساختار باید وابستگی رو قابل فهم کنه. یه چیدمان رایج ⁨domain/⁩ و ⁨application/⁩ و ⁨adapters/⁩ـه، ولی این فقط کمک بصریه.

پوشه به‌تنهایی مرز رو اجبار نمی‌کنه. با قانون ⁨lint⁩ یا تست معماری می‌تونید جلوی ⁨import⁩ شدن ⁨adapters/⁩ از داخل ⁨domain/⁩ یا ⁨application/⁩ رو بگیرید. ساختار کمک می‌کنه. مرز رو ابزار اجبار می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Testing
---

<div class="sc-kicker">Testing</div>

# Testing by Boundary

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th>Layer</th>
      <th>Focus</th>
      <th>Collaborators</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Domain tests</td>
      <td>Business rules</td>
      <td>Plain objects</td>
    </tr>
    <tr>
      <td>Use case tests</td>
      <td>Workflows</td>
      <td>Fake driven adapters</td>
    </tr>
    <tr>
      <td>Adapter tests</td>
      <td>SQL, API calls, mapping</td>
      <td>Real database or provider test environment</td>
    </tr>
    <tr>
      <td>End-to-end tests</td>
      <td>Critical full flows</td>
      <td>Real adapters</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدا کردن هسته، تست رو لایه به لایه متمرکز می‌کنه. برای قانون دامنه، مثلاً تخفیف روی سفارش بالای صد دلار، به وب‌سرور در حال اجرا، دیتابیس، یا ⁨sandbox⁩ پرداخت نیاز ندارید. آبجکت ساده کافیه.

تست ⁨use case⁩ جریان کار رو با ⁨adapter⁩های ⁨fake⁩ سمت ⁨driven⁩ امتحان می‌کنه. ⁨adapter⁩ها هنوز تست خودشون رو می‌خوان: ⁨SQL⁩، صدا زدن ⁨API⁩، و ⁨mapping⁩، معمولاً با دیتابیس واقعی یا محیط تست ⁨provider⁩. و تعداد کمی جریان حیاتی باید ⁨end-to-end⁩ با ⁨adapter⁩ واقعی چک بشن.

هدف این نیست که همه‌ی تست‌ها سبک بشن. هدف اینه هر لایه تمرکز درست داشته باشه.

</div>
-->

---
layout: default
class: sc
section: Flexibility
---

<div class="sc-kicker">Flexibility</div>

# Add or Swap Adapters

<div class="sc-lead"><b>Core unchanged</b> · New entry points · Replace providers · Delay infrastructure decisions</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="460" cy="140" r="58" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.4" />
    <text x="460" y="135" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Core</text>
    <text x="460" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:12px">unchanged</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="40" width="140" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">REST</text>
    <rect x="40" y="110" width="140" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">GraphQL</text>
    <rect x="40" y="180" width="140" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="110" y="210" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Partner Queue</text>
    <ScArrow :x1="190" :y1="64" :x2="400" :y2="120" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="190" :y1="134" :x2="400" :y2="140" color="#7dd3fc" :width="1.8" />
    <ScArrow :x1="190" :y1="204" :x2="400" :y2="160" color="#7dd3fc" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="620" y="70" width="140" height="48" rx="12" fill="rgba(248,113,113,0.10)" stroke="#f87171" stroke-dasharray="5 4" />
    <text x="690" y="100" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Stripe</text>
    <text x="690" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:18px">↓</text>
    <rect x="620" y="170" width="140" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="690" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">New Provider</text>
    <ScArrow :x1="520" :y1="140" :x2="610" :y2="140" color="#5eead4" :width="2" />
    <text x="690" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same PaymentGateway port</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی مرز درست باشه، هسته دست نمی‌خوره. نقطه‌ی ورود جدید، مثلاً ⁨GraphQL⁩ کنار ⁨REST⁩، یا صف شریک تجاری، یعنی همون ⁨port⁩ رو پیاده کنید و سیم‌کشی شروع رو عوض کنید.

عوض کردن پرداخت از ⁨Stripe⁩ به ⁨provider⁩ جدید هم پشت همون ⁨PaymentGateway⁩ انجام می‌شه. حتی می‌تونید هسته رو بسازید و تست کنید قبل از اینکه دیتابیس رو انتخاب کنید و تصمیم زیرساخت رو عقب بندازید.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Trade-offs</div>

# The Costs of the Pattern

<div class="sc-lead">Useful isolation has a price — weigh it honestly.</div>

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
  <div class="sc-card" style="padding:1.15rem 1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">More code</div>
    <div class="sc-card-sub mt-2" style="font-size:0.98rem">Interfaces and adapters add files and indirection layers.</div>
  </div>
  <div class="sc-card" style="padding:1.15rem 1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">More mapping</div>
    <div class="sc-card-sub mt-2" style="font-size:0.98rem">Domain, database, and API models may each need translation.</div>
  </div>
  <div class="sc-card" style="padding:1.15rem 1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">More indirection</div>
    <div class="sc-card-sub mt-2" style="font-size:0.98rem">Readers may follow interfaces to find the real implementations.</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

الگو بی‌خرج نیست و باید روراست ببینیدش. ⁨interface⁩ و ⁨adapter⁩ کد بیشتری می‌سازن، فایل اضافه و لایه‌ی غیرمستقیم. ممکنه مدل دامنه، مدل دیتابیس، و مدل ⁨API⁩ هر کدوم به ⁨mapping⁩ جدا نیاز داشته باشن. و کسی که کد رو می‌خونه گاهی باید از پشت ⁨interface⁩ بره تا به پیاده‌سازی واقعی برسه.

توی اپی که منطق کسب‌وکارش کمه، این هزینه ممکنه از فایده بیشتر بشه. یه کم دیگه می‌بینیم کی الگو می‌ارزه و کی بهتره انتخابی‌تر عمل کنید.

</div>
-->

---
layout: default
class: sc
section: Mistakes
---

<div class="sc-kicker">Common Mistakes</div>

# Letting Technology Shape the Core

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card bad" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Technology leaks in</div>
    <div class="mt-3 sc-list cons" style="font-size:0.92rem">
      <div class="item">ORM entity in the domain</div>
      <div class="item">HTTP / vendor types in use cases</div>
      <div class="item">Technology-named port: <code>ExecuteSqlQuery</code></div>
    </div>
  </div>
  <div class="sc-card good" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Clean boundary</div>
    <div class="mt-3 sc-list pros" style="font-size:0.92rem">
      <div class="item">Plain domain model</div>
      <div class="item">Business-named ports</div>
      <div class="item">Example: <code>OrderRepository</code></div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اشتباه رایج اینه که تکنولوژی به داخل هسته نشت کنه. مدل دامنه با ⁨annotation⁩ مربوط به ⁨ORM⁩، یا نوع خطای ⁨HTTP⁩ و فروشنده داخل ⁨use case⁩. حتی اسم ⁨port⁩ مهمه. ⁨ExecuteSqlQuery⁩ مرز بدیه، چون تکنولوژی رو توی قرارداد قفل می‌کنه.

مرز تمیز اینه: مدل دامنه ساده بمونه و ⁨port⁩ها به نیاز کسب‌وکار اسم بگیرن، مثل ⁨OrderRepository⁩. قرارداد باید بگه به چی نیاز داریم، نه با چه ابزاری.

</div>
-->

---
layout: default
class: sc
section: Mistakes
---

<div class="sc-kicker">Common Mistakes</div>

# Too Many Boundaries, or Too Few

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card bad" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Too many</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">One interface per method?</div>
    <div class="mt-3 muted" style="font-size:0.92rem">Hard to navigate · Little real isolation gained</div>
    <div class="mt-3" style="font-size:0.95rem; color:#a7f3d0; font-weight:700">Group ports by responsibility</div>
  </div>
  <div class="sc-card bad" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Too few</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">Business rules in adapters?</div>
    <div class="mt-3 muted" style="font-size:0.92rem">Rules duplicated across REST, queue, CLI</div>
    <div class="mt-3" style="font-size:0.95rem; color:#a7f3d0; font-weight:700">Keep adapters thin</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو تا قطب اشتباه دیگه هم هست. مرز زیاد: یه ⁨interface⁩ جدا برای هر متد. کد سخت‌خون می‌شه و جداسازی معناداری هم گیرتون نمیاد. ⁨port⁩ها رو بر اساس مسئولیت گروه کنید.

مرز کم: قانون کسب‌وکار داخل ⁨adapter⁩ مربوط به ⁨REST⁩، صف، یا ⁨CLI⁩. همون قانون بین کانال‌ها تکرار می‌شه. تصمیم باید توی هسته بمونه و ⁨adapter⁩ها نازک بمونن. فقط ترجمه بین بیرون و داخل.

</div>
-->

---
layout: default
class: sc
section: Related
---

<div class="sc-kicker">Related Ideas</div>

# Related Ideas, Different Questions

<div class="sc-grid-3 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.9rem 0.85rem; text-align:center">
    <div class="sc-card-title" style="font-size:1rem; color:#c7d2fe">Hexagonal (2005)</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Ports and adapters</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 0.85rem; text-align:center">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Onion (2008)</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Concentric rings</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 0.85rem; text-align:center">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Clean (2012)</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem">Named circles and layers</div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.85rem 1.1rem; text-align:center">
  <span style="color:#fde68a; font-weight:700">Shared idea:</span>
  <span class="muted"> Business logic inside · Dependencies point inward</span>
</div>

<div class="mt-2 sc-card" style="padding:0.75rem 1.1rem; text-align:center; border-color:rgba(125,211,252,0.35)">
  <span style="color:#bae6fd; font-weight:700">Architecture inside a service ≠ deployment shape</span>
  <span class="muted"> — a microservice can use hexagonal architecture internally</span>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Hexagonal⁩ سال ۲۰۰۵، ⁨Onion⁩ سال ۲۰۰۸، و ⁨Clean Architecture⁩ سال ۲۰۱۲ دیاگرام متفاوت دارن. ⁨port⁩ و ⁨adapter⁩، حلقه‌های هم‌مرکز، یا لایه‌های اسم‌دار. ایده‌ی مشترک یکیه: منطق کسب‌وکار داخل، وابستگی‌ها به سمت داخل.

یه فرق مهم رو قاطی نکنید. معماری داخل یک سرویس با شکل ⁨deploy⁩ یکی نیست. ⁨Hexagonal⁩ انتخاب بین مونولیت و میکروسرویس نیست. یه میکروسرویس هم می‌تونه داخل خودش از همین الگو استفاده کنه.

</div>
-->

---
layout: default
class: sc
section: Takeaway
---

<div class="sc-kicker">When It Fits</div>

# When It Fits — and the Takeaway

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card good" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#a7f3d0">Good fit</div>
    <div class="mt-3 sc-list pros" style="font-size:0.92rem">
      <div class="item">Meaningful business rules</div>
      <div class="item">Changeable external systems</div>
      <div class="item">Multiple entry points</div>
    </div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Use selectively</div>
    <div class="mt-3 sc-list" style="font-size:0.92rem">
      <div class="item">Simple CRUD</div>
      <div class="item">Small scripts</div>
      <div class="item">Short-lived prototypes</div>
    </div>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.95rem 1.1rem; text-align:center">
  <div style="font-size:1.05rem; color:#eaf0f8; font-weight:700">Which rules should survive a change of adapter?</div>
  <div class="mt-2 muted" style="font-size:0.92rem">Core · Ports · Adapters · Inward dependencies · Focused tests · Honest trade-offs</div>
</div>

<!--
<div dir="rtl" lang="fa">

الگو وقتی می‌ارزه که قانون کسب‌وکار معنادار دارید، سیستم بیرونی ممکنه عوض بشه، یا چند نقطه‌ی ورود دارید. برای ⁨CRUD⁩ ساده، اسکریپت کوچیک، یا پروتوتایپ کوتاه‌عمر، سربار ممکنه به‌صرفه نباشه. می‌تونید مرز قوی رو فقط دور منطق پیچیده‌ی دامنه بذارید و مسیر ساده رو ساده نگه دارید.

سوال آخر اینه: کدوم قانون‌ها باید از عوض شدن ⁨adapter⁩ جون سالم به در ببرن؟ اگه جواب روشن باشه، می‌دونید چی رو توی هسته محافظت کنید. همون هدف وسط الگو. هسته، ⁨port⁩، ⁨adapter⁩، وابستگی به داخل، تست متمرکز، و ⁨trade-off⁩ رو روراست حساب کنید.

</div>
-->
