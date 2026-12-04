---
theme: default
title: Monolithic Architecture
info: |
  Monolithic Architecture — System Design Fundamentals, Session 78.
  A Persian-narrated educational video covering what a monolith is,
  in-process request flow, shared-database transactions, layers,
  scaling, growth pains, modular monoliths, comparison with
  microservices, and selective extraction.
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
  ogTitle: Monolithic Architecture
  ogDescription: One application. One deployable unit.
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 78</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Monolithic<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-4 text-xl muted leading-snug">One application. One deployable unit.</div>
<div class="mt-6 text-base" style="color:#d5e0ee">When does simplicity become a constraint?</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="28" width="380" height="200" rx="18" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <rect x="64" y="78" width="100" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="114" y="109" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Users</text>
    <rect x="180" y="78" width="100" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="230" y="109" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Catalog</text>
    <rect x="296" y="78" width="100" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="346" y="109" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Cart</text>
    <rect x="100" y="148" width="110" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="155" y="179" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="250" y="148" width="110" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="305" y="179" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="230" :y1="228" :x2="230" :y2="260" color="#f4c14a" :width="2.2" flow :gap1="4" :gap2="4" />
    <ScGlyph kind="db" :x="230" :y="290" :scale="0.7" label="Database" :labelSize="13" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هفتادوهشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Monolithic Architecture⁩ است: ساختن، دیپلوی کردن، و اجرای قابلیت‌های اپلیکیشن به‌صورت یک واحد.

شروع با هم معمولاً ساده‌ترین انتخاب است. سؤال مفید این نیست که آیا مونولیت «قدیمی» است؛ سؤال این است که وقتی محصول و تیم بزرگ می‌شوند، آیا آن سادگی هنوز کار می‌کند یا به محدودیت تبدیل می‌شود. در ادامه تعریف دقیق، نقاط قوت، دردهای رشد، و جایگزین‌های انتخابی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Start
---

<div class="sc-kicker">Start</div>

# Where Applications Begin

<div class="sc-lead"><b>New e-commerce product</b> · Users · Catalog · Cart · Orders · Payments</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="20" width="760" height="210" rx="18" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">One application boundary</text>
    <rect x="120" y="85" width="120" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="180" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="700">Users</text>
    <text x="180" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">accounts</text>
    <rect x="270" y="85" width="120" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="330" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="700">Catalog</text>
    <text x="330" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">products</text>
    <rect x="420" y="85" width="120" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="480" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="700">Cart</text>
    <text x="480" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">session</text>
    <rect x="570" y="85" width="120" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="630" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="700">Orders</text>
    <text x="630" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">checkout</text>
    <rect x="720" y="85" width="100" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="770" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Payments</text>
    <text x="770" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">charges</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="180" y="250" width="560" height="40" rx="12" fill="rgba(94,234,212,0.10)" stroke="rgba(94,234,212,0.45)" />
    <text x="460" y="276" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">One codebase → one build → one deployment</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک فروشگاه آنلاین تازه را تصور کنید: کاربران، کاتالوگ، سبد خرید، سفارش‌ها، و پرداخت‌ها. برای یک تیم کوچک، گذاشتن همه‌ی این قابلیت‌ها داخل یک اپلیکیشن معمولاً منطقی‌ترین مسیر است—یک کدبیس، یک بیلد، یک دیپلوی.

این انتخاب را صرفاً موقت یا درجه دو نبینید. خیلی از محصولات موفق مدت‌ها با همین مدل جلو می‌روند، چون هماهنگی کمتر است و تیم می‌تواند سریع روی دامنه تمرکز کند. در اسلاید بعدی دقیق‌تر می‌گوییم چه چیزی واقعاً آن را مونولیت می‌کند.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Makes It a Monolith?

<div class="sc-lead"><b>Packaged together</b> · <b>One application process</b> · <b>Released as one unit</b> · Modules can still be clean</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="10" width="420" height="180" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="2" />
    <text x="250" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">One process</text>
    <rect x="70" y="65" width="100" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Users</text>
    <rect x="190" y="65" width="100" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="240" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders</text>
    <rect x="310" y="65" width="120" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="370" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="480" :y1="100" :x2="560" :y2="100" color="#5eead4" :width="2.4" />
    <rect x="580" y="40" width="300" height="120" rx="16" fill="rgba(94,234,212,0.10)" stroke="#5eead4" stroke-width="1.8" />
    <text x="730" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">One artifact</text>
    <text x="730" y="118" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">JAR · binary · container image</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="db" :x="250" :y="250" :scale="0.7" label="Typical shared database" :labelSize="13" />
    <text x="730" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Replicas of the same unit are still a monolith</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مونولیت یعنی قابلیت‌ها با هم بسته‌بندی می‌شوند، در یک فرایند اپلیکیشن اجرا می‌شوند، و به‌صورت یک واحد منتشر می‌شوند—نه اینکه کد حتماً شلخته باشد. ماژول‌ها می‌توانند تمیز و مرتب باشند.

اگر فقط ⁨Payments⁩ را عوض کنید، باز هم کل واحد اپلیکیشن را دوباره بیلد و دیپلوی می‌کنید. «یک دیپلوی» یعنی یک واحد دیپلوی‌پذیر؛ نه لزوماً یک سرور. می‌توانید چند کپی یکسان را پشت ⁨Load Balancer⁩ اجرا کنید و همچنان مونولیت داشته باشید. پایگاه داده‌ی مشترک هم معمول است، ولی منطق ضروری هر مونولیتی نیست.

</div>
-->

---
layout: default
class: sc
section: Request Flow
---

<div class="sc-kicker">Request Flow</div>

# An Order Request, Step by Step

<div class="sc-lead"><b>Place Order</b> → Check stock → Charge card → Save order</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="120" :scale="0.75" label="User" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="160" y="20" width="620" height="220" rx="18" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="470" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">One application process</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="100" :y1="120" :x2="210" :y2="120" color="#7dd3fc" :width="2.2" flow :gap1="28" :gap2="4" />
    <rect x="220" y="80" width="140" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="290" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order Handler</text>
    <text x="290" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Place Order</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="370" :y1="110" :x2="430" :y2="110" color="#5eead4" :width="2" flow label="in-process" :ly="-14" :labelSize="11" />
    <rect x="440" y="70" width="140" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="510" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Inventory</text>
    <text x="510" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Check stock</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="590" :y1="110" :x2="650" :y2="110" color="#5eead4" :width="2" flow />
    <rect x="660" y="70" width="100" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="710" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Payments</text>
    <text x="710" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Charge card</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="290" :y1="170" :x2="290" :y2="230" color="#f4c14a" :width="2.2" flow :gap1="4" :gap2="4" />
    <ScGlyph kind="db" :x="290" :y="270" :scale="0.65" label="Save order" :labelSize="12" />
    <text x="560" y="270" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Module calls = in-process function calls</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان ثبت سفارش را قدم‌به‌قدم دنبال کنیم. کاربر درخواست می‌دهد؛ ⁨Order Handler⁩ موجودی را از ماژول ⁨Inventory⁩ چک می‌کند، کارت را از طریق ماژول ⁨Payments⁩ شارژ می‌کند، و سفارش را ذخیره می‌کند.

نکته‌ی کلیدی: تماس بین این ماژول‌ها داخل همان فرایند است—⁨function call⁩ درون‌فرایندی، بدون جهش شبکه بین ماژول‌های اپلیکیشن. همین است که دیباگ و تأخیر فراخوانی را برای تیم کوچک ساده می‌کند. در اسلاید بعد می‌بینیم پایگاه داده‌ی مشترک چه چیزی را آسان می‌کند—و کجا حدش تمام می‌شود.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Transactions</div>

# What the Shared Database Simplifies

<div class="sc-lead"><b>BEGIN</b> → insert order + reduce stock → <b>COMMIT</b> · Failure → <b>ROLLBACK</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="520" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 4" />
    <text x="300" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Database transaction boundary</text>
    <rect x="80" y="80" width="180" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Insert order</text>
    <text x="170" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">orders table</text>
    <rect x="300" y="80" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="400" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Reduce stock</text>
    <text x="400" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">inventory table</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="600" y="40" width="280" height="160" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="740" y="85" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Outside the TX</text>
    <text x="740" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Payment provider</text>
    <text x="740" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">card charge</text>
    <text x="740" y="180" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">not auto-rolled back</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <text x="300" y="260" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Atomic DB writes · external charge needs separate handling</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

با پایگاه داده‌ی مشترک می‌توانید در یک تراکنش هم سفارش را بنویسید و هم موجودی را کم کنید؛ اگر جایی خطا بخورد، ⁨ROLLBACK⁩ هر دو تغییر پایگاه داده را برمی‌گرداند. همین هماهنگی اتمی برای گردش‌کارهای محلی خیلی راحت است.

ولی دقت کنید: شارژ کارت نزد ارائه‌دهنده‌ی پرداخت بیرون از این مرز تراکنش است. ⁨ROLLBACK⁩ پایگاه داده خودش آن شارژ خارجی را برنمی‌گرداند. وقتی همان گردش‌کار بین سرویس‌های جدا پخش شود، به هماهنگی بیشتری نیاز دارید؛ بدون اینکه بگوییم همه‌ی سیستم‌های توزیع‌شده یک راه‌حل واحد دارند.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Layers</div>

# Layers Inside One Application

<div class="sc-lead">Request flows down · Response flows up</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="160" y="16" width="600" height="58" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Presentation</text>
    <text x="460" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:12px">requests and responses · controllers</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="460" :y1="74" :x2="460" :y2="88" color="#94a3b8" :width="1.8" />
    <rect x="160" y="90" width="600" height="58" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="114" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <text x="460" y="134" text-anchor="middle" fill="#93a6bd" style="font-size:12px">use-case coordination · checkout workflow</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="460" :y1="148" :x2="460" :y2="162" color="#94a3b8" :width="1.8" />
    <rect x="160" y="164" width="600" height="58" rx="12" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="188" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Domain</text>
    <text x="460" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">business rules · discount / cancellation</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="460" :y1="222" :x2="460" :y2="236" color="#94a3b8" :width="1.8" />
    <rect x="160" y="238" width="600" height="52" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="260" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Infrastructure</text>
    <text x="460" y="278" text-anchor="middle" fill="#93a6bd" style="font-size:12px">database and external systems · repositories, clients</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خیلی‌ها مونولیت را با سه لایه‌ی کلاسیک توصیف می‌کنند؛ نسخه‌ی ظریف‌ترش چهار لایه است. ⁨Presentation⁩ درخواست و پاسخ را مدیریت می‌کند—مثلاً کنترلرها. ⁨Application⁩ هماهنگی ⁨use case⁩هایی مثل گردش ⁨checkout⁩ را انجام می‌دهد. ⁨Domain⁩ قواعد کسب‌وکار مثل تخفیف یا لغو را نگه می‌دارد. ⁨Infrastructure⁩ به پایگاه داده و سیستم‌های خارجی وصل می‌شود—ریپازیتوری‌ها و کلاینت‌های خارجی.

مهم است بدانید لایه‌های فنی به‌تنهایی مرز دامنه‌ی کسب‌وکار نمی‌سازند. بعداً وقتی از مونولیت ماژولار حرف می‌زنیم، همین تفاوت دوباره ظاهر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Benefits</div>

# Why the Monolith Works Well

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="100" width="300" height="110" rx="18" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size:18px" font-weight="800">Application</text>
    <text x="460" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:13px">one place to work</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="20" width="220" height="70" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="150" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Develop &amp; debug</text>
    <text x="150" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one local app</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="350" y="16" width="220" height="60" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">One artifact</text>
    <text x="460" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:12px">simple to deploy</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="660" y="20" width="220" height="70" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="770" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">End-to-end tests</text>
    <text x="770" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">coordinated suite</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="80" y="230" width="240" height="70" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="200" y="260" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Fast in-process calls</text>
    <text x="200" y="282" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no module network hop</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="560" y="230" width="300" height="70" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="710" y="260" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Transactions &amp; refactoring</text>
    <text x="710" y="282" text-anchor="middle" fill="#93a6bd" style="font-size:12px">DB consistency · compiler help</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای تیم کوچک این مزایا ملموس‌اند: یک اپ محلی برای توسعه و دیباگ، یک آرتیفکت برای دیپلوی، و تست‌های سر‌به‌سر هماهنگ با وابستگی‌های انتشار کمتر بین تیم‌ها. فراخوانی‌های درون‌فرایندی سریع‌اند چون بین ماژول‌های اپلیکیشن جهش شبکه نیست.

تراکنش پایگاه داده ثبات محلی را ساده می‌کند، و وقتی ماژول‌ها در یک کدبیس‌اند، کامپایلر و تست‌ها کمک می‌کنند ریفکتور بین ماژول‌ها را امن‌تر انجام دهید. تا وقتی بازخورد سریع است، مونولیت اغلب بهترین انتخاب عملی است—نه یک سازش اجباری یا معماری «موقت».

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Scaling</div>

# Scaling Is Possible

<div class="sc-lead"><b>Scale up:</b> more CPU / memory · <b>Scale out:</b> identical replicas</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="lb" :x="160" :y="140" :scale="0.9" label="Load balancer" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="70" color="#5eead4" :width="2" flow :gap1="28" :gap2="28" />
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="140" color="#5eead4" :width="2" flow :gap1="28" :gap2="28" />
    <ScArrow :x1="210" :y1="140" :x2="340" :y2="210" color="#5eead4" :width="2" flow :gap1="28" :gap2="28" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="app" :x="400" :y="70" :scale="0.72" label="Full app" :labelSize="12" />
    <ScGlyph kind="app" :x="400" :y="140" :scale="0.72" label="Full app" :labelSize="12" />
    <ScGlyph kind="app" :x="400" :y="210" :scale="0.72" label="Full app" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="560" y="70" width="300" height="160" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="710" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Every replica</text>
    <text x="710" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">contains the whole app</text>
    <text x="710" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stateless routing needs</text>
    <text x="710" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:13px">shared session / state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این تصور غلط است که مونولیت مقیاس‌پذیر نیست. می‌توانید عمودی مقیاس دهید—⁨CPU⁩ و حافظه‌ی بیشتر روی همان ماشین—یا افقی: چند کپی یکسان از همان اپ را پشت ⁨Load Balancer⁩ بگذارید.

هر رپلیکا کل اپلیکیشن را دارد، نه فقط یک قابلیت. برای اینکه درخواست‌ها آزادانه پخش شوند، بهتر است اپ ⁨stateless⁩ باشد و نشست یا وضعیت مشترک را بیرون نگه دارید. پس «یک واحد دیپلوی» با «یک نمونه در حال اجرا» یکی نیست؛ مقیاس‌پذیری ممکن است، هرچند بعداً شکل محدودیت‌هایش را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Supporting Systems
---

<div class="sc-kicker">Supporting Systems</div>

# Scaling the Supporting Systems

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="120" :y="80" :scale="0.65" label="Replica" :labelSize="12" />
    <ScGlyph kind="app" :x="220" :y="80" :scale="0.65" label="Replica" :labelSize="12" />
    <ScGlyph kind="app" :x="320" :y="80" :scale="0.65" label="Replica" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScGlyph kind="cache" :x="520" :y="70" :scale="0.7" label="Cache / sessions" :labelSize="12" />
    <ScGlyph kind="db" :x="700" :y="70" :scale="0.7" label="Primary DB" :labelSize="12" />
    <ScGlyph kind="db" :x="820" :y="70" :scale="0.55" label="Read replica" :labelSize="11" state="dim" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScGlyph kind="queue" :x="280" :y="210" :scale="0.7" label="Queue" :labelSize="12" />
    <ScGlyph kind="worker" :x="480" :y="210" :scale="0.7" label="Background workers" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="270" width="840" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="294" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Sessions → DB/cache · Reads → index / cache / replicas · Slow work → workers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی ترافیک بالا می‌رود، فقط خود اپ را بزرگ‌تر نمی‌کنید. نشست و وضعیت مشترک را به پایگاه داده یا کش می‌سپارید؛ خواندن‌ها را با ایندکس، کش، و ⁨read replica⁩ سبک‌تر می‌کنید؛ و کار کند را به صف و ⁨background worker⁩ می‌فرستید.

این‌ها ظرفیت مشخصی را تضمین نمی‌کنند؛ فقط نشان می‌دهند مونولیت می‌تواند با سیستم‌های پشتیبان جلو برود. حالا سؤال بعدی مهم‌تر می‌شود: اگر ترافیک قابل مدیریت باشد، وقتی کد و سازمان بزرگ می‌شوند چه چیزی شروع به درد گرفتن می‌کند؟

</div>
-->

---
layout: default
class: sc
section: Growth
---

<div class="sc-kicker">Growth</div>

# Growth Slows Feedback

<div class="sc-lead">Illustrative growth — not a universal benchmark</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="200" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="230" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Earlier</text>
    <text x="230" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700">~10k lines</text>
    <text x="230" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700">~5 engineers</text>
    <text x="230" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:14px">short feedback loop</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="440" :y1="130" :x2="500" :y2="130" color="#f4c14a" :width="3" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="520" y="30" width="360" height="200" rx="16" fill="rgba(251,113,133,0.10)" stroke="#fb7185" stroke-width="1.8" />
    <text x="700" y="70" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Later</text>
    <text x="700" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700">1m+ lines</text>
    <text x="700" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="700">~80 engineers</text>
    <text x="700" y="195" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">builds · tests · onboarding slower</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این اعداد یک سناریوی فرضی‌اند، نه معیار جهانی: از حدود ده هزار خط و پنج مهندس تا بیش از یک میلیون خط و حدود هشتاد مهندس. در این مسیر بیلد، تست، و آنبوردینگ طولانی‌تر می‌شود و حلقه‌ی بازخورد کش می‌آید.

اگر سوئیت تست مثلاً سی دقیقه یا بیشتر طول بکشد، تیم‌ها تمایل پیدا می‌کنند تغییرات را در بسته‌های بزرگ‌تر و پرریسک‌تر جمع کنند. درد اصلی اینجا لزوماً «ترافیک» نیست؛ کند شدن یادگیری و انتشار است. اسلاید بعد نشان می‌دهد میان‌برهای کوچک چطور به کوپلینگ سنگین تبدیل می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Coupling
---

<div class="sc-kicker">Coupling</div>

# Coupling: Small Shortcuts Add Up

<div class="sc-lead">Each shortcut looks convenient — until boundaries dissolve</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="340" y="90" width="240" height="120" rx="16" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Orders</text>
    <text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">module / tables</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="160" height="60" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="120" y="75" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Marketing</text>
    <ScArrow :x1="210" :y1="70" :x2="340" :y2="120" color="#fb7185" :width="1.8" dashed />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="200" width="160" height="60" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="120" y="235" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Shipping</text>
    <ScArrow :x1="210" :y1="230" :x2="340" :y2="180" color="#fb7185" :width="1.8" dashed />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="720" y="40" width="160" height="60" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="800" y="75" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Invoicing</text>
    <ScArrow :x1="710" :y1="70" :x2="590" :y2="120" color="#fb7185" :width="1.8" dashed />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="720" y="200" width="160" height="60" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="800" y="235" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Analytics</text>
    <ScArrow :x1="710" :y1="230" :x2="590" :y2="180" color="#fb7185" :width="1.8" dashed />
    <text x="460" y="280" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Table change → unexpected breakage</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Marketing⁩ مستقیم از سفارش‌ها کوئری می‌زند چون سریع است. ⁨Shipping⁩ به داخلی‌های ماژول سفارش دسترسی می‌گیرد چون یک فیلد لازم دارد؛ ⁨Invoicing⁩ و ⁨Analytics⁩ هم مسیر مشابهی باز می‌کنند. هر میان‌بر در لحظه منطقی به نظر می‌رسد؛ ولی وقتی این مسیرها جمع می‌شوند، تغییر یک جدول می‌تواند جاهایی را بشکند که انتظارش را ندارید—همان «گلوله‌ی بزرگ گل».

کوپلینگ سرنوشت حتمی مونولیت نیست. با انضباط مرزها می‌شود کنترلش کرد. بدون آن انضباط، سادگی اولیه‌ی یک کدبیس مشترک به وابستگی‌های پنهان و شکنندگی انتشار تبدیل می‌شود.

</div>
-->

---
layout: default
class: sc
section: Releases
---

<div class="sc-kicker">Releases</div>

# Shared Releases, Shared Risk

<div class="sc-lead"><b>Search fix</b> + <b>payments change</b> + <b>orders feature</b> + <b>catalog update</b> → one release</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="115" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Search fix</text>
    <rect x="210" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="290" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Payments change</text>
    <rect x="390" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="470" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Orders feature</text>
    <rect x="570" y="40" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="650" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Catalog update</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="115" :y1="120" :x2="460" :y2="170" color="#a5b4fc" :width="1.8" />
    <ScArrow :x1="290" :y1="120" :x2="460" :y2="170" color="#a5b4fc" :width="1.8" />
    <ScArrow :x1="470" :y1="120" :x2="460" :y2="170" color="#a5b4fc" :width="1.8" />
    <ScArrow :x1="650" :y1="120" :x2="460" :y2="170" color="#a5b4fc" :width="1.8" />
    <rect x="310" y="175" width="300" height="50" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="206" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">One deployable artifact</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="460" :y1="230" :x2="460" :y2="250" color="#fb7185" :width="2" />
    <text x="460" y="275" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Rollback affects the whole release</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تغییرات تیم‌های مختلف—رفع جستجو، تغییر پرداخت، قابلیت سفارش، به‌روزرسانی کاتالوگ—در یک انتشار جمع می‌شوند. هماهنگی انتشار بیشتر می‌شود و بسته‌های بزرگ‌تر ریسک بیشتری می‌آورند: اگر یک بخش خراب باشد، ⁨Rollback⁩ کل انتشار را عقب می‌کشد، نه فقط همان قابلیت.

⁨Feature flag⁩، ⁨Canary⁩، و ⁨Rollback⁩ سریع ریسک را کم می‌کنند و ارزش دارند، ولی دیپلوی مستقل برای هر قابلیت نمی‌سازند. هنوز یک واحد دیپلوی‌پذیر دارید که با هم آزاد می‌شود و با هم عقب می‌نشیند.

</div>
-->

---
layout: default
class: sc
section: Uneven Load
---

<div class="sc-kicker">Uneven Load</div>

# All-or-Nothing Scaling

<div class="sc-lead"><b>Image resizing:</b> CPU-heavy · <b>Catalog browsing:</b> mostly lightweight reads</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="400" height="240" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="230" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Scale the whole monolith</text>
    <ScGlyph kind="app" :x="110" :y="140" :scale="0.6" label="Full app" :labelSize="11" />
    <ScGlyph kind="app" :x="230" :y="140" :scale="0.6" label="Full app" :labelSize="11" />
    <ScGlyph kind="app" :x="350" :y="140" :scale="0.6" label="Full app" :labelSize="11" />
    <text x="230" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">More replicas = more of everything</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="490" y="20" width="400" height="240" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.8" />
    <text x="690" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Middle ground</text>
    <ScGlyph kind="app" :x="580" :y="120" :scale="0.55" label="Monolith" :labelSize="11" />
    <ScGlyph kind="queue" :x="690" :y="120" :scale="0.5" label="Queue" :labelSize="11" />
    <ScGlyph kind="worker" :x="810" :y="120" :scale="0.55" label="Image workers" :labelSize="11" />
    <text x="690" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Same codebase · separate worker pool</text>
    <text x="690" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Not a full microservices rewrite</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید فروشنده‌ها تصویر آپلود می‌کنند و تغییر اندازه‌ی تصویر ⁨CPU-heavy⁩ است، در حالی که مرور کاتالوگ عمدتاً خواندن سبک است. اگر فقط برای تصاویر رپلیکا اضافه کنید، در عمل کل اپ را تکثیر می‌کنید و ظرفیت جاهای سبک هدر می‌رود.

راه میانی منبع این است: کار تصویر را در صف بگذارید و یک استخر ⁨worker⁩ جدا—از همان کدبیس—را مقیاس دهید، بدون اینکه کل محصول را به میکروسرویس تبدیل کنید. بعداً در جمع‌بندی دوباره می‌پرسیم: آیا جدا کردن سرویس لازم است، یا همین استخر کافی است؟

</div>
-->

---
layout: default
class: sc
section: Faults
---

<div class="sc-kicker">Faults</div>

# Weak Fault Isolation

<div class="sc-lead">One module’s failure can starve the shared process</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="20" width="760" height="200" rx="18" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Shared process · shared memory · shared resources</text>
    <rect x="120" y="80" width="140" height="100" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
    <text x="190" y="120" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Recommendations</text>
    <text x="190" y="148" text-anchor="middle" fill="#fda4af" style="font-size:12px">memory leak</text>
    <rect x="300" y="80" width="120" height="100" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="360" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Login</text>
    <rect x="450" y="80" width="120" height="100" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="510" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Checkout</text>
    <rect x="600" y="80" width="120" height="100" rx="12" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="660" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Payments</text>
  </g>
  <g v-click class="sc-in" style="--d:.1s">
    <text x="460" y="260" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="700">Shared process crashes → login, checkout, payments affected</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک نشت حافظه در ماژول پیشنهاد می‌تواند کل فرایند مشترک را از پا بیندازد؛ آن‌وقت ورود، پرداخت، و تسویه هم آسیب می‌بینند. همین الگو برای خالی شدن ⁨connection pool⁩ مشترک با کوئری‌های کند، یا اشغال شدن threadهای درخواست با یک ⁨API⁩ خارجی کند هم صادق است.

تایم‌اوت و محدودیت منابع کمک می‌کنند، ولی ماژول‌هایی که یک فرایند را شریک‌اند کاملاً ایزوله نمی‌شوند. ایزولاسیون خطا در میکروسرویس‌ها قوی‌تر است—نه تضمین‌شده. حتی مونولیت ماژولار هم هنوز فرایند و دیپلوی مشترک دارد.

</div>
-->

---
layout: default
class: sc
section: Technology
---

<div class="sc-kicker">Technology</div>

# Technology Consistency and Its Cost

<div class="sc-lead"><b>One language and framework:</b> simple early on · later it can constrain specialized work</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="480" height="180" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="300" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Core monolith</text>
    <text x="300" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:15px">One language · one framework</text>
    <text x="300" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Large upgrades touch many modules</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="560" :y1="130" :x2="640" :y2="130" color="#f4c14a" :width="2.2" />
    <rect x="660" y="60" width="220" height="140" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
    <text x="770" y="110" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Specialized ML</text>
    <text x="770" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Python vs Java</text>
    <text x="770" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">possible separate service</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک زبان و فریم‌ورک واحد در ابتدا سادگی می‌آورد: استخدام، ابزار، و دانش مشترک. ولی بعداً ممکن است کار تخصصی را محدود کند—مثلاً بار ⁨ML⁩ که تیم ترجیح می‌دهد با ⁨Python⁩ بنویسد در حالی که هسته ⁨Java⁩ است. ارتقای بزرگ فریم‌ورک هم ممکن است به بسیاری از ماژول‌ها دست بزند.

پاسخ پیش‌فرض، بازنویسی کامل نیست. گاهی یک سرویس هدفمند برای همان بار ⁨ML⁩ کافی است، در حالی که هسته‌ی محصول مونولیت می‌ماند. یکنواختی فناوری مزیت است تا وقتی که به محدودیت واقعی تبدیل شود.

</div>
-->

---
layout: default
class: sc
section: Modular
---

<div class="sc-kicker">Modular Monolith</div>

# The Modular Monolith

<div class="sc-lead"><b>One application, one deployment</b> · Modules by business domain · Public interfaces, private internals</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="50" y="20" width="820" height="240" rx="18" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Single deployment boundary</text>
    <rect x="80" y="80" width="140" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Users</text>
    <text x="150" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">public API</text>
    <rect x="240" y="80" width="140" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="310" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Catalog</text>
    <text x="310" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">public API</text>
    <rect x="400" y="80" width="140" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="470" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Orders</text>
    <text x="470" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">public API</text>
    <rect x="560" y="80" width="140" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="630" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Payments</text>
    <text x="630" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">public API</text>
    <rect x="720" y="80" width="120" height="140" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="780" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Shipping</text>
    <text x="780" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">public API</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مونولیت ماژولار همان یک اپ و یک دیپلوی را نگه می‌دارد، ولی ماژول‌ها را بر اساس دامنه‌ی کسب‌وکار جدا می‌کند—کاربران، کاتالوگ، سفارش، پرداخت، ارسال—با رابط عمومی مشخص و داخلی خصوصی.

هدف این است که سادگی فراخوانی درون‌فرایندی بماند و همزمان کوپلینگ کنترل شود. سازمان‌دهی بر اساس قابلیت کسب‌وکار با تکیه فقط بر لایه‌های فنی فرق دارد: لایه‌ها ساختار کد را مرتب می‌کنند؛ مرز دامنه مشخص می‌کند چه چیزی عمومی است و چه چیزی نباید از بیرون دیده شود.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Boundaries</div>

# Boundaries That Hold

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="280" height="160" rx="16" fill="rgba(125,211,252,0.10)" stroke="#7dd3fc" />
    <text x="200" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Shipping</text>
    <text x="200" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">shipping_* tables</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="580" y="40" width="280" height="160" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">Orders</text>
    <text x="720" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">orders_* tables</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="90" :x2="560" :y2="90" color="#34d399" :width="2.4" flow label="public API · allowed" :ly="-14" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="140" :x2="560" :y2="140" color="#fb7185" :width="2" dashed label="internals · blocked" :ly="-14" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="350" :y1="175" :x2="560" :y2="175" color="#fb7185" :width="2" dashed label="orders_* tables · blocked" :ly="16" :labelSize="12" />
    <text x="460" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Enforce with build rules / architecture tests · e.g. ArchUnit · Packwerk</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر ماژول مالک جدول‌های خودش است. ⁨Shipping⁩ برای داده‌ی سفارش از ⁨public API⁩ سفارش می‌پرسد؛ به داخلی‌های ماژول یا جدول‌های ⁨orders_*⁩ مستقیم نمی‌زند. مسیر مجاز و مسیرهای مسدود روی اسلاید همین قرارداد را نشان می‌دهند.

می‌توانید این قواعد را با قوانین بیلد یا تست معماری اعمال کنید—مثلاً ⁨ArchUnit⁩ برای ⁨Java⁩ و ⁨Packwerk⁩ برای ⁨Ruby⁩. مرز تمیز استخراج بعدی را هم آسان‌تر می‌کند، ولی امروز ایزولاسیون سطح فرایند نمی‌دهد: هنوز یک دیپلوی و یک فرایند مشترک دارید.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Compare</div>

# Three Architectural Choices

<table class="sc-table mt-2" style="font-size: 0.92rem">
  <thead>
    <tr>
      <th style="width:22%"></th>
      <th>Monolith</th>
      <th>Modular monolith</th>
      <th>Microservices</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Deployment</b></td>
      <td>one</td>
      <td>one</td>
      <td>independent</td>
    </tr>
    <tr>
      <td><b>Calls</b></td>
      <td>in-process</td>
      <td>in-process via APIs</td>
      <td>network</td>
    </tr>
    <tr>
      <td><b>Scaling</b></td>
      <td>whole app</td>
      <td>whole app or workers</td>
      <td>per service</td>
    </tr>
    <tr>
      <td><b>Main cost</b></td>
      <td>coupling risk</td>
      <td>boundary enforcement</td>
      <td>distributed complexity</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

روی صفحه تفاوت‌های درشت را می‌بینید؛ چند نکته‌ی مهم‌تر در روایت می‌ماند. مونولیت تراکنش پایگاه داده را ساده می‌کند؛ بین سرویس‌ها اغلب به هماهنگی بیشتری مثل ⁨saga⁩ یا ثبات نهایی نیاز دارید. ایزولاسیون خطا در میکروسرویس قوی‌تر است، نه مطلق. هزینه‌ی عملیاتی توزیع‌شده هم معمولاً بالاتر است، چون فراخوانی شبکه می‌تواند شکست بخورد.

هیچ‌کدام جهان‌شمول بهتر نیستند. بعضی تیم‌ها با مونولیت ماژولار بزرگ—مثل نمونه‌ی ⁨Shopify⁩ با ⁨Rails⁩—مدت‌ها جلو می‌روند. انتخاب یعنی مبادله، نه مد روز.

</div>
-->

---
layout: default
class: sc
section: Extraction
---

<div class="sc-kicker">Extraction</div>

# Extract One Capability at a Time

<div class="sc-lead"><b>Clients</b> → Router / API gateway · <code>/notifications/*</code> → Notification Service · else → Monolith</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="140" :scale="0.7" label="Clients" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="120" :y1="140" :x2="220" :y2="140" color="#7dd3fc" :width="2.2" flow :gap1="28" :gap2="4" />
    <rect x="230" y="90" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="330" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Router / Gateway</text>
    <text x="330" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">strangler fig routing</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="440" :y1="110" :x2="560" :y2="70" color="#34d399" :width="2" flow />
    <ScArrow :x1="440" :y1="160" :x2="560" :y2="200" color="#a5b4fc" :width="2" flow />
    <rect x="570" y="30" width="300" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="720" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Notification Service</text>
    <text x="720" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">/notifications/*</text>
    <rect x="570" y="160" width="300" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Monolith</text>
    <text x="720" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">everything else</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بازنویسی یک‌جا پرریسک است. الگوی عملی این است: سرویس ⁨Notification⁩ را بسازید، ترافیک ⁨/notifications/*⁩ را با روتر یا ⁨API gateway⁩ به آن بفرستید، پایدارش کنید، بعد پیاده‌سازی قدیمی را از مونولیت حذف کنید—همان ایده‌ی ⁨strangler fig⁩. بقیه‌ی ترافیک همچنان به مونولیت می‌رود.

خیلی از تیم‌ها فقط چند قابلیت را جدا می‌کنند، نه همه‌چیز را. اگر دسترسی درهم به جدول‌های مشترک زیاد باشد، استخراج سخت‌تر می‌شود؛ برای همین مرزهای تمیز از قبل اهمیت دارند و هزینه را جلوتر پرداخت می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When to Keep It, When to Split

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="410" height="250" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="235" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Start / stay</text>
    <text x="235" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">New product</text>
    <text x="235" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Small team</text>
    <text x="235" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Changing domain</text>
    <text x="235" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">Strong consistency needs</text>
    <text x="235" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Limited infra capacity</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="410" height="250" rx="16" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="685" y="60" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Consider extraction</text>
    <text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Shared releases block teams</text>
    <text x="685" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Divergent scaling needs</text>
    <text x="685" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Recurring cross-module failures</text>
    <text x="685" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Specialized runtime</text>
    <text x="685" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Signals — not an auto switch</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این‌ها سیگنال‌اند، نه چک‌لیستی که خودکار شما را به میکروسرویس برساند. محصول جدید، تیم کوچک، دامنه‌ی در حال تغییر، نیاز به ثبات قوی، یا ظرفیت زیرساخت محدود معمولاً به نفع ماندن روی مونولیت‌اند—نه به‌عنوان توقف موقت، بلکه به‌عنوان انتخاب عملی.

وقتی انتشار مشترک تیم‌ها را قفل می‌کند، مقیاس‌ها از هم فاصله می‌گیرند، خطاهای بین‌ماژولی تکرار می‌شوند، یا ران‌تایم تخصصی لازم است، استخراج را بررسی کنید. اگر مرز ماژول‌ها از قبل پایدار باشد، همان استخراج وقتی لازم شود بسیار آسان‌تر و کم‌ریسک‌تر است.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Takeaways</div>

# The Practical Rule

<div class="sc-lead"><b>Start simple. Keep boundaries clear. Split when the pain is real.</b></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="220" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="150" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Monolith</text>
    <text x="150" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">start simple</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="270" :y1="80" :x2="320" :y2="80" color="#94a3b8" :width="2" />
    <rect x="330" y="30" width="260" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Modular monolith</text>
    <text x="460" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">clear boundaries</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="600" :y1="80" :x2="650" :y2="80" color="#94a3b8" :width="2" />
    <rect x="660" y="30" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Selective extraction</text>
    <text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">when pain is real</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="170" width="680" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Closing question</text>
    <text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Would image processing need its own service, or would a worker pool suffice?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: مونولیت یعنی یک واحد ساخت، دیپلوی، و اجرا—با مزایایی مثل سادگی توسعه، تراکنش محلی، و فراخوانی سریع. مقیاس‌پذیری ممکن است؛ دردهای رشد بیشتر از کوپلینگ، انتشار مشترک، مقیاس همه‌یا‌هیچ، و ایزولاسیون ضعیف می‌آیند. مونولیت ماژولار مرزها را محکم می‌کند؛ استخراج انتخابی وقتی درد واقعی باشد معنا دارد—نه چون مد است، و نه چون هر سیستمی باید همه‌ی مراحل را طی کند.

سؤال تمرینی: برای پردازش تصویر، سرویس جدا لازم است یا استخر ⁨worker⁩ کافی است؟ جواب به بار واقعی و درد عملیاتی بستگی دارد. ممنون که تا پایان همراه بودید.

</div>
-->
