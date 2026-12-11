---
theme: default
title: Strangler Fig Pattern
info: |
  Strangler Fig Pattern — System Design Fundamentals, Session 92.
  A Persian-narrated educational video covering big-bang rewrite risks,
  the biological metaphor, incremental coexistence, routing facades and
  branch by abstraction, the 4-phase migration cycle, candidate selection,
  gradual traffic shifting, shadowing, three-stage data migration, ACLs,
  the long middle, decommissioning, anti-patterns, and adoption guidelines.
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
  ogTitle: Strangler Fig Pattern
  ogDescription: Incremental modernization without the big-bang risk
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 92</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Strangler Fig<br><span style="color:#99f6e4">Pattern</span></h1>
<div class="mt-4 text-xl muted leading-snug">Incremental modernization<br>without the big-bang risk</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="110" y="70" width="240" height="180" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" stroke-dasharray="7 5" />
    <text x="230" y="155" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Legacy</text>
    <text x="230" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">monolith core</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="30" width="380" height="260" rx="20" fill="none" stroke="#5eead4" stroke-width="2.4" />
    <text x="230" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Modern facade · routing layer</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="60" y="80" width="90" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="105" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Reviews</text>
    <rect x="310" y="80" width="90" height="50" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="355" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Catalog</text>
    <rect x="60" y="200" width="90" height="50" rx="10" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" />
    <text x="105" y="230" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Search</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="230" y="300" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Grow around · then retire the host</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی نود و دوم از System Design Fundamentals. امروز می‌خوایم راجع به Strangler Fig Pattern حرف بزنیم: چطور سیستم قدیمی رو بدون اینکه یه روز همه چیز رو یک‌جا عوض کنید، کم‌کم مدرن کنید.

راستش مدرن کردن سیستم قدیمی تقریباً اجتناب‌ناپذیره. کسب‌وکار رشد می‌کنه، تکنولوژی عوض می‌شه، و اون monolith چندساله سنگین می‌شه. ولی همین کار یکی از خطرناک‌ترین پروژه‌های مهندسیه. مخصوصاً اگه بخواید همه چیز رو یک‌باره از نو بنویسید و یه روز کلید رو بزنید.

توی حدود دوازده تا پونزده دقیقه‌ی بعدی، از تله‌ی Big-Bang Rewrite شروع می‌کنیم. بعد می‌بینیم اسم این الگو از کجا اومده، لایه‌ی routing رو نگاه می‌کنیم، چرخه‌ی چهار مرحله‌ای مهاجرت، انتخاب کاندید، جابه‌جا کردن traffic، shadow کردن رفتار، مهاجرت داده، ACL، اون دوره‌ی وسط که طول می‌کشه، چک‌لیست خاموش کردن، و اشتباه‌های رایج. بذارید از خودِ مشکل شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Big Bang
---

<div class="sc-kicker">The Rewrite Trap</div>

# Why Complete Rewrites Fail

<div class="sc-lead">A multi-year monolith · a parallel multi-year rewrite · one risky launch day</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="280" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="170" y="75" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">10-year e-commerce monolith</text>
    <text x="170" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Products · Carts · Orders</text>
    <text x="170" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Payments · Accounts</text>
    <text x="170" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Live users · evolving needs</text>
    <text x="170" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Years of hidden edge cases</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="320" :y1="140" :x2="400" :y2="140" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" label="years…" :ly="-14" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="410" y="40" width="240" height="200" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="530" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Parallel rewrite</text>
    <text x="530" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Build features twice</text>
    <text x="530" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">or fall behind business</text>
    <text x="530" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Undocumented rules surface late</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="660" :y1="140" :x2="720" :y2="140" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" />
    <rect x="730" y="70" width="160" height="140" rx="14" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="2.2" />
    <text x="810" y="125" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Launch day</text>
    <text x="810" y="155" text-anchor="middle" fill="#fda4af" style="font-size:12px">All customers</text>
    <text x="810" y="178" text-anchor="middle" fill="#fda4af" style="font-size:12px">one switch</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="justify-content:center; gap:0.5rem">
<span class="sc-chip bad">Business keeps moving</span>
<span class="sc-chip bad">Hidden edge cases</span>
<span class="sc-chip bad">Catastrophic cutover</span>
</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید یه monolith تجارت الکترونیک ده‌ساله دارید. محصولات، سبد، سفارش، پرداخت، حساب کاربری. تیم تصمیم می‌گیره همه چیز رو از نو بنویسه و یه روز کل traffic رو بده به سیستم جدید. این همون Big-Bang Rewriteـه.

اینجا سه تا تله‌ی گنده هست. اول، کسب‌وکار وایمیسته. توی سال‌هایی که دارید rewrite می‌کنید، یا باید featureها رو دو بار بسازید، یا سیستم جدید عقب می‌افته. دوم، قانون‌ها و edge caseهایی که توی این ده سال توی کد قدیمی جمع شدن و جایی مستند نشدن، معمولاً دیر خودشون رو نشون می‌دن و launch رو به‌هم می‌ریزن. سوم، اگه روز تعویض fail بشه، همه‌ی مشتری‌ها هم‌زمان آسیب می‌بینن.

برای سیستم زنده و بزرگ، ریسک این مسیر خیلی بالاست. الگوی بعدی دقیقاً برای همین ساخته شده: جایگزینی کم‌کم، به‌جای تعویض یهو.

</div>
-->

---
layout: default
class: sc
section: Origin
---

<div class="sc-kicker">Biological Inspiration</div>

# Nature’s Blueprint for Modernization

<div class="sc-lead">Named by <b>Martin Fowler</b> in <b>2004</b> · Queensland rainforests · no instant swap</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="180" rx="14" fill="rgba(21,35,56,0.85)" stroke="#2a3f5c" stroke-width="2" />
    <text x="120" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">1 · Seed</text>
    <text x="120" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Starts high</text>
    <text x="120" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">in the canopy</text>
    <text x="120" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">host tree still stands</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="230" :y1="130" :x2="270" :y2="130" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="280" y="40" width="200" height="180" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="380" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">2 · Roots</text>
    <text x="380" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Drop to the ground</text>
    <text x="380" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">encircle the trunk</text>
    <text x="380" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">grow around the host</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="490" :y1="130" :x2="530" :y2="130" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="540" y="40" width="170" height="180" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="625" y="85" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">3 · Decline</text>
    <text x="625" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Host weakens</text>
    <text x="625" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">gradually</text>
    <text x="625" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no sudden cut</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <ScArrow :x1="720" :y1="130" :x2="760" :y2="130" color="#34d399" :width="2" :gap1="2" :gap2="2" />
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="770" y="40" width="130" height="180" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="835" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">4 · Stand</text>
    <text x="835" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Self-standing</text>
    <text x="835" y="163" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">tree alone</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اسم این الگو رو Martin Fowler سال ۲۰۰۴ از درخت‌های strangler fig جنگل‌های بارانی کوئینزلند استرالیا گرفته. دانه از بالای درخت میزبان شروع می‌کنه، ریشه‌ها رو می‌فرسته پایین تا به زمین برسن، کم‌کم دور تنه می‌پیچه، میزبان ضعیف می‌شه، و آخرش درخت انجیر خودش وایمیسته. میزبان رو یهو نمی‌بُرن.

برای معماری نرم‌افزار هم پیامش همینه. جایگزینی آنی نداریم. سیستم جدید دور سیستم قدیمی رشد می‌کنه، تا وقتی میزبان دیگه کاری برای انجام دادن نداشته باشه. این استعاره، هسته‌ی کل جلسه‌ست.

حالا تعریف الگو رو توی دنیای نرم‌افزار ببینیم. قدیم و جدید پشت یه نمای واحد، کم‌کم کنار هم زندگی می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Core Concept</div>

# Coexistence and Incremental Replacement

<div class="sc-lead">Clients see <b>one facade</b> · legacy handles <b>less over time</b></div>

<table class="sc-table flat mt-2" style="font-size:0.95rem">
  <thead>
    <tr>
      <th>Stage</th>
      <th>What moved</th>
      <th>Where traffic goes</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s">
      <td class="up">Start</td>
      <td>Nothing yet</td>
      <td style="color:#fda4af">100% legacy monolith</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#99f6e4">Early</td>
      <td>Reviews</td>
      <td>Mostly monolith · Reviews → new service</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td style="color:#fde68a">Middle</td>
      <td>Catalog &amp; Search</td>
      <td>Split across old and new</td>
    </tr>
    <tr class="sc-in" style="--d:.32s">
      <td style="color:#c7d2fe">Late</td>
      <td>Almost everything</td>
      <td style="color:#fde68a">Only Payments still in legacy</td>
    </tr>
    <tr class="sc-in" style="--d:.4s">
      <td class="out">Done</td>
      <td>All features migrated</td>
      <td style="color:#a7f3d0">Monolith safely retired</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

Strangler Fig یعنی جایگزینی کم‌کم. سیستم قدیمی و جدید هم‌زمان توی production کار می‌کنن، و یه لایه‌ی routing جلوشون درخواست‌ها رو هدایت می‌کنه. اول تقریباً همه‌ی traffic می‌ره سمت monolith. هر قابلیت که مهاجرت می‌کنه، سهم سرویس‌های جدید بیشتر می‌شه.

جدول تکامل رو ببینید. شروع: صددرصد legacy. اوایل: فقط نظرات رفته. وسط: کاتالوگ و جست‌وجو هم رفتن. اواخر: فقط پرداخت مونده توی monolith. آخر: monolith بازنشسته می‌شه.

هر قدم کوچیکه، می‌شه چک کرد، و معمولاً می‌شه برش گردوند. مشتری همون URLها رو می‌بینه. پشت صحنه، مالکیت قابلیت‌ها جابه‌جا می‌شه. قلب این مکانیک، همون لایه‌ی رهگیری و routingـه. بریم سراغش.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Interception Layer</div>

# The Front Door Facade

<div class="sc-lead">Reverse proxy · API gateway · load balancer · same client URLs</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="100" width="120" height="80" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="90" y="135" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Clients</text>
    <text x="90" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">same URLs</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="160" :y1="140" :x2="230" :y2="140" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="240" y="70" width="220" height="140" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="350" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">API Gateway</text>
    <text x="350" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">path-based routing</text>
    <text x="350" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">e.g. NGINX-style rules</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="470" :y1="110" :x2="560" :y2="70" color="#34d399" :width="2.2" :gap1="4" :gap2="4" label="/products/*" :ly="-12" labelSize="12" />
    <ScArrow :x1="470" :y1="160" :x2="560" :y2="210" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" label="everything else" :ly="14" labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="570" y="30" width="310" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="725" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Catalog Service</text>
    <text x="725" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">example.com/products</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="570" y="170" width="310" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="725" y="210" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Monolith</text>
    <text x="725" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">example.com/orders · …</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

لایه‌ی routing مثل درِ ورودی سیستم عمل می‌کنه. reverse proxy، API gateway، یا load balancer. کلاینت‌ها همون URLها رو صدا می‌زنن. چیزی که پشت صحنه عوض می‌شه، منطقِ مسیرِه. مثلاً /products/* می‌ره سمت سرویس کاتالوگ، و بقیه‌ی مسیرها هنوز می‌رن سمت monolith.

وقتی مسیرها تمیز به قابلیت‌ها وصل می‌شن، routing بر اساس path کافیه. چیزی مثل قانون‌های NGINX فقط یه نمونه‌ی مفهومی از همین ایده‌ست. قرار نیست یه کانفیگ خاص رو حفظ کنیم.

اگه توی سرویس جدید باگ دیدید، کافیه قانون proxy رو برگردونید تا traffic دوباره بره سمت monolith. ولی وقتی URLها چند تا قابلیت رو قاطی کردن، یا مرزهای داخل monolith مبهمه، دیگه با proxy تنها راه نمی‌افتی. اونجا می‌ریم سراغ Branch by Abstraction.

</div>
-->

---
layout: default
class: sc
section: Abstraction
---

<div class="sc-kicker">Branch by Abstraction</div>

# When Network Paths Aren’t Clean

<div class="sc-lead">Internal interface first · then swap the implementation</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="840" height="250" rx="16" fill="rgba(21,35,56,0.7)" stroke="#2a3f5c" stroke-width="2" />
    <text x="460" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Inside the monolith</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="80" y="90" width="180" height="140" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="170" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Callers</text>
    <text x="170" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:12px">order · cart · UI</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="270" :y1="160" :x2="340" :y2="160" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
    <rect x="350" y="90" width="220" height="140" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="140" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Interface</text>
    <text x="460" y="168" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">abstraction boundary</text>
    <text x="460" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">callers talk only here</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="580" :y1="130" :x2="660" :y2="100" color="#fb7185" :width="2" :gap1="4" :gap2="4" dashed label="was" :ly="-10" labelSize="11" />
    <ScArrow :x1="580" :y1="180" :x2="660" :y2="210" color="#34d399" :width="2.2" :gap1="4" :gap2="4" label="now" :ly="12" labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="670" y="55" width="180" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-dasharray="6 4" />
    <text x="760" y="90" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Legacy module</text>
    <text x="760" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:11px">old implementation</text>
    <rect x="670" y="175" width="180" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="760" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Remote service</text>
    <text x="760" y="232" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new microservice</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گاهی مسیرهای شبکه تمیز نیستن. یه URL چند تا قابلیت رو قاطی می‌کنه، یا مرز داخل monolith اصلاً HTTP نیست. اینجا Branch by Abstraction به کارت میاد.

اول یه interface داخلی توی کد monolith می‌ذارید. صدازننده‌ها فقط با همین interface حرف می‌زنن. مستقیم با ماژول قدیمی حرف نمی‌زنن. اولش پیاده‌سازی همون ماژول legacyـه. بعد پیاده‌سازی رو عوض می‌کنید تا تماس بره سمت microservice جدید، از راه دور.

این‌جوری مهاجرت از داخل خودِ کد ممکن می‌شه، حتی وقتی نمی‌تونید فقط با قانون proxy مسیرها رو جدا کنید. حالا که هم ابزار routing رو داریم هم این مرز داخلی رو، بریم سراغ چرخه‌ی مهاجرت. چهار تا فاز که باید کامل بشن.

</div>
-->

---
layout: default
class: sc
section: Cycle
---

<div class="sc-kicker">Migration Loop</div>

# Repeatable Modernization Loop

<div class="sc-lead">Completion means <b>deleting</b> the matching legacy code</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="460" cy="150" r="118" fill="none" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="6 5" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="360" y="20" width="200" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">1 · Choose</text>
    <text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">discrete functionality</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="620" y="115" width="200" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
    <text x="720" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">2 · Rebuild</text>
    <text x="720" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">capture edge cases</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="360" y="210" width="200" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="460" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">3 · Move Traffic</text>
    <text x="460" y="262" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shift gradually</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="100" y="115" width="200" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
    <text x="200" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">4 · Retire</text>
    <text x="200" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">delete legacy path</text>
  </g>
  <g class="sc-in" style="--d:.54s">
    <text x="460" y="155" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">Most skipped:</text>
    <text x="460" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">step 4 · Retire</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی مهاجرت چهار تا فاز داره و باید تکرار بشه. یک: یه تکه‌ی جدا از قابلیت رو انتخاب می‌کنید. دو: همون رو توی سیستم جدید دوباره می‌سازید و edge caseهایی که جمع شدن رو هم می‌گیرید. سه: traffic پروداکشن رو کم‌کم جابه‌جا می‌کنید. چهار: کد و زیرساخت legacy متناظر رو حذف می‌کنید.

فاز چهار بیشتر از همه جا می‌افته. تیم سرویس جدید رو روشن می‌کنه، ولی کد قدیمی رو نگه می‌داره «برای احتیاط». نتیجه‌ش اینه که دو تا سیستم برای همیشه باید نگهداری بشن. دقیقاً خلاف هدف مهاجرت.

هر بار که چرخه رو بدون Retire تموم کنید، بدهی عملیاتی بزرگ‌تر می‌شه. حالا ببینیم اولین قابلیت رو چطور انتخاب کنیم که ریسک یادگیری پایین بمونه.

</div>
-->

---
layout: default
class: sc
section: Candidate
---

<div class="sc-kicker">First Candidate</div>

# Pick Your First Battle Carefully

<div class="sc-lead">Clear boundaries · minimal dependencies · low blast radius</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1rem 1.1rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Product Reviews</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Clear purpose</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Own data · isolated</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Short outage does not stop checkout</div>
<div class="mt-2 text-sm muted">Great starter candidate</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1rem 1.1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Payments</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Tightly tied to orders &amp; accounts</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Direct financial impact</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">High coupling · high risk</div>
<div class="mt-2 text-sm muted">Unsuitable as first migration</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip gold">First migration pays the tooling tax</span>
<span class="sc-chip teal">Later: high-value / fast-changing pieces</span>
</div>

<!--
<div dir="rtl" lang="fa">

اولین کاندید باید مرز روشن داشته باشه، وابستگی کم، و اگه خراب شد، شعاع خرابیش کوچک باشه. نظرات محصول مثال خوبیه. هدفش مشخصه، داده‌ش نسبتاً جداست، و اگه یه مدت کوتاه از کار بیفته یا باگ داشته باشه، checkout قطع نمی‌شه.

پرداخت معمولاً برای شروع کاندید بدیه. به سفارش و حساب گره خورده، اثر مالی مستقیم داره، و هر خطا گرون تموم می‌شه.

اولین مهاجرت «مالیات ابزار» رو می‌پردازه. راه‌انداختن CI/CD، routing، telemetry، و رویه‌های عملیاتی. این درس‌ها رو جایی یاد بگیرید که شکست فاجعه نباشه. بعداً برید سراغ قطعه‌هایی که زیاد عوض می‌شن یا اثرشون زیاده. با کاندید درست، نوبت جابه‌جایی امن trafficـه.

</div>
-->

---
layout: default
class: sc
section: Traffic
---

<div class="sc-kicker">Canary &amp; Flags</div>

# Incremental Rollout

<div class="sc-lead">Ramp carefully · watch latency &amp; errors · roll back instantly</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">Traffic to new service</text>
    <rect x="40" y="60" width="700" height="36" rx="8" fill="rgba(42,63,92,0.85)" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="60" width="70" height="36" rx="8" fill="rgba(94,234,212,0.55)" />
    <text x="75" y="84" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">1%</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="60" width="180" height="36" rx="8" fill="rgba(94,234,212,0.6)" />
    <text x="130" y="84" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">10%</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="60" width="360" height="36" rx="8" fill="rgba(94,234,212,0.7)" />
    <text x="220" y="84" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">50%</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="60" width="700" height="36" rx="8" fill="rgba(52,211,153,0.75)" />
    <text x="390" y="84" text-anchor="middle" fill="#0a141f" style="font-size:13px" font-weight="800">100%</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="780" :y1="78" :x2="860" :y2="78" color="#fb7185" :width="2.4" :gap1="2" :gap2="2" both />
    <text x="820" y="50" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Rollback</text>
    <text x="820" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ monolith</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="40" y="160" width="260" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="200" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Feature flags</text>
    <text x="170" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">employees · cohorts · regions</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="330" y="160" width="260" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Sticky routing</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">pin by user / tenant</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="620" y="160" width="260" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="750" y="200" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Flag hygiene</text>
    <text x="750" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">owner + removal date</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جابه‌جایی traffic باید کم‌کم باشه. مثلاً یک درصد، ده درصد، پنجاه، بعد صد. هم‌زمان latency و نرخ خطا رو نگاه می‌کنید. اگه مشکل دیدید، فوری traffic رو برمی‌گردونی سمت monolith.

Feature flag می‌تونه سرویس جدید رو فقط برای کارمندها، یه گروه آزمایشی، یا یه منطقه‌ی خاص روشن کنه. دو تا قاعده‌ی مهم این وسط هست. اول، برای کارهایی که state دارن، routing رو sticky کنید. بر اساس کاربر یا tenant، تا یه جریان کاری بین دو تا سیستم تکه‌تکه نشه. دوم، برای هر flag یه مالک و یه تاریخ حذف بذارید، که flagهای مرده برای همیشه نمونه.

وقتی traffic میاد، هنوز ممکنه رفتار جدید با legacy یکی نباشه. برای اینکه قانون‌های پنهان رو قبل از کاربر پیدا کنید، می‌ریم سراغ shadowing.

</div>
-->

---
layout: default
class: sc
section: Shadowing
---

<div class="sc-kicker">Dark Launch</div>

# Find Undocumented Rules Before Users Do

<div class="sc-lead">Parallel execution · live response from legacy · compare quietly</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="110" width="110" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="75" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">User</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="140" :y1="145" :x2="210" :y2="145" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
    <rect x="220" y="100" width="140" height="90" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="290" y="140" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Router</text>
    <text x="290" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fan-out</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="370" :y1="120" :x2="450" :y2="70" color="#34d399" :width="2.2" :gap1="4" :gap2="4" />
    <ScArrow :x1="370" :y1="170" :x2="450" :y2="220" color="#a5b4fc" :width="2" :gap1="4" :gap2="4" dashed />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="460" y="25" width="200" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="560" y="60" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Monolith</text>
    <text x="560" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">live response → user</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="460" y="175" width="200" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="560" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">New Service</text>
    <text x="560" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">async shadow · no user</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <ScArrow :x1="670" :y1="70" :x2="740" :y2="130" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <ScArrow :x1="670" :y1="220" :x2="740" :y2="160" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="750" y="110" width="150" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="825" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Diff Engine</text>
    <text x="825" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">log differences</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی shadowing، یا همون parallel run، درخواست می‌ره سمت monolith و پاسخ زنده برمی‌گرده پیش کاربر. هم‌زمان یه کپی async می‌ره سمت سرویس جدید. پاسخ سرویس جدید به کاربر نمی‌رسه. فقط با پاسخ legacy مقایسه می‌شه تا اختلاف‌ها لاگ بشن.

این روش edge caseهای فراموش‌شده رو بیرون می‌کشه. مثلاً یه منطق گرد کردن قیمت که کسی یادش نبود. و تجربه‌ی مشتری رو به خطر نمی‌ندازه. Shadowing برای خوندن‌ها خوب کار می‌کنه. برای نوشتن‌ها باید خیلی محتاط باشید. اسلاید بعدی دقیقاً همین ریزه‌کاری‌ها رو باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Shadow Rules
---

<div class="sc-kicker">Shadowing Nuances</div>

# Semantic Comparison &amp; Write Safety

<div class="sc-lead">Ignore noise · never shadow writes straight into production effects</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
<div class="sc-card sc-in" style="--d:.1s; padding:1rem 1.1rem; border-color:rgba(52,211,153,0.4)">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">Compare meaningfully</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Match: prices, stock, business fields</div>
<div class="mt-2 text-sm muted">Ignore: timestamps, UUIDs, ordering</div>
<div class="mt-2 text-sm muted">Byte-for-byte comparison → alert fatigue</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding:1rem 1.1rem; border-color:rgba(251,113,133,0.4)">
<div class="sc-card-title" style="color:#fda4af; font-size:1.1rem">Write shadowing</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Extreme caution required</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Synthetic / isolated data</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Disable card charges &amp; emails</div>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content:center">
<span class="sc-chip good">Semantic diffs</span>
<span class="sc-chip bad">Side effects off</span>
<span class="sc-chip gold">Reads first</span>
</div>

<!--
<div dir="rtl" lang="fa">

مقایسه‌ی بایت‌به‌بایت معمولاً fail می‌شه. timestamp، شناسه‌های خودکار، و ترتیب فیلدها همیشه فرق دارن و هشدار الکی می‌سازن. مقایسه باید معنایی باشه. قیمت و موجودی مهمن. نویز رو نادیده می‌گیرید.

Shadow کردن write خطرناکه. اگه کپی درخواست واقعاً کارت رو شارژ کنه یا ایمیل بفرسته، دو بار side effect گذاشتید. برای نوشتن‌ها از داده‌ی ایزوله یا مصنوعی استفاده کنید، و اثرهای بیرونی مثل شارژ و ایمیل رو خاموش کنید.

وقتی رفتارها با هم جور شدن، هنوز سخت‌ترین بخش مونده: داده. کد راحت‌تر جابه‌جا می‌شه. داده مقاومت می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Data
---

<div class="sc-kicker">Data Gravity</div>

# Code Moves Easily; Data Resists

<div class="sc-lead">The monolithic database bottleneck · <b>one owner per piece of data</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="40" width="220" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="190" y="95" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Monolith</text>
    <text x="190" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reads &amp; writes</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="620" y="40" width="220" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="730" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">New Service</text>
    <text x="730" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">also wants the data</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="300" :y1="100" :x2="380" :y2="180" color="#fb7185" :width="2.2" :gap1="4" :gap2="4" />
    <ScArrow :x1="620" :y1="100" :x2="540" :y2="180" color="#5eead4" :width="2.2" :gap1="4" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="310" y="180" width="300" height="80" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="215" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Shared Monolith DB</text>
    <text x="460" y="240" text-anchor="middle" fill="#fda4af" style="font-size:12px">contention · coupling · write conflicts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی سیستم توزیع‌شده، گرانش داده واقعیه. جابه‌جا کردن کد از جابه‌جا کردن داده آسون‌تره. اگه monolith و سرویس جدید مدت‌ها روی یه دیتابیس مشترک بمونن، استقلال microservice می‌شکنه و ریسک writeهای متعارض بالا می‌ره.

قاعده‌ی طلایی اینه. توی هر لحظه فقط یه سیستم اجازه داره یه تکه‌ی مشخص از داده رو تغییر بده. مالکیت مبهم، منبع ناسازگاری و باگ‌های سخت‌یابه.

برای اینکه سرویس به دیتابیس اختصاصی خودش برسه، معمولاً سه تا مرحله لازم دارید. اسلاید بعدی این مسیر رو قدم‌به‌قدم نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: DB Stages
---

<div class="sc-kicker">3-Stage Data Evolution</div>

# Move From Shared Tables to Sole Ownership

<div class="sc-lead">Prefer log-based CDC over app dual-writes · use Transactional Outbox when critical</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="280" height="240" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="160" y="65" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Stage 1</text>
    <text x="160" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Shared tables</text>
    <rect x="50" y="120" width="90" height="60" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="95" y="155" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="700">Monolith</text>
    <rect x="180" y="120" width="90" height="60" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="225" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">New svc</text>
    <rect x="70" y="200" width="160" height="45" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="150" y="228" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Same DB tables</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="320" y="30" width="280" height="240" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Stage 2</text>
    <text x="460" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Separate DB + CDC</text>
    <rect x="350" y="120" width="90" height="50" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="395" y="150" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="700">Mono DB</text>
    <rect x="480" y="120" width="90" height="50" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="525" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Svc DB</text>
    <text x="460" y="200" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">CDC via DB logs</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Debezium / Kafka sync</text>
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Outbox for critical data</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="620" y="30" width="280" height="240" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2.2" />
    <text x="760" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Stage 3</text>
    <text x="760" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">New sole owner</text>
    <rect x="690" y="125" width="140" height="70" rx="12" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
    <text x="760" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Service DB</text>
    <text x="760" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">only writer</text>
    <text x="760" y="230" text-anchor="middle" fill="#fda4af" style="font-size:12px">Legacy access cut</text>
    <text x="760" y="252" text-anchor="middle" fill="#93a6bd" style="font-size:11px">old tables dropped</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مرحله‌ی یک: سرویس جدید هنوز جدول‌های monolith رو می‌خونه و می‌نویسه، در حالی که منطق کسب‌وکار داره منتقل می‌شه. مرحله‌ی دو: سرویس دیتابیس خودش رو داره و با CDC از روی لاگ دیتابیس با monolith هم‌گام می‌مونه. مثلاً همگام‌سازی بر اساس لاگ با Debezium و Kafka. از dual-write هم‌زمان توی لایه‌ی اپلیکیشن دوری کنید، چون ریسک این هست که دو طرف از هم فاصله بگیرن. برای داده‌ی حیاتی از Transactional Outbox استفاده کنید.

مرحله‌ی سه: monolith دیگه به اون جدول‌ها دست نمی‌زنه. سرویس جدید تنها مالکه، و جدول‌های قدیمی حذف می‌شن. یادتون باشه: توی هر لحظه فقط یه سیستم حق داره اون داده رو mutate کنه.

وقتی قدیم و جدید باید با هم حرف بزنن، مدل‌های داده اغلب با هم جور درنمیان. اونجا Anti-Corruption Layer جلوی این رو می‌گیره که مدل مدرن آلوده بشه.

</div>
-->

---
layout: default
class: sc
section: ACL
---

<div class="sc-kicker">Anti-Corruption Layer</div>

# Prevent Legacy Leakage

<div class="sc-lead">Translate models at the boundary · keep the new domain clean</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="50" width="260" height="180" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="160" y="95" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Monolith Orders</text>
    <text x="160" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Wide legacy record</text>
    <text x="160" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">dozens of fields</text>
    <text x="160" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">15 years of schema drift</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="300" :y1="140" :x2="370" :y2="140" color="#f4c14a" :width="2.2" :gap1="4" :gap2="4" />
    <rect x="380" y="60" width="160" height="160" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="460" y="125" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">ACL</text>
    <text x="460" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">translator</text>
    <text x="460" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">at the boundary</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="550" :y1="140" :x2="620" :y2="140" color="#34d399" :width="2.2" :gap1="4" :gap2="4" />
    <rect x="630" y="50" width="260" height="180" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="760" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Catalog Service</text>
    <text x="760" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Clean domain model</text>
    <text x="760" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">bounded context</text>
    <text x="760" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">idiomatic modern shape</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Anti-Corruption Layer از Domain-Driven Design میاد. وقتی سفارشِ monolith باید API کاتالوگ جدید رو صدا بزنه، مدل‌ها معمولاً با هم جور نیستن. یه رکورد عریض قدیمی با ده‌ها فیلد، در برابر مدل تمیز دامنه‌ی مدرن.

ACL توی مرز ترجمه می‌کنه تا مدل legacy وارد معماری جدید نشه و آلوده‌ش نکنه. سرویس جدید می‌تونه زبان و شکل خودش رو حفظ کنه. وقتی صدازننده‌ی legacy بازنشسته شد، خود ACL هم حذف می‌شه. این یه لایه‌ی موقته. خونه‌ی دائمی پیچیدگی نیست.

حالا می‌ریم سراغ واقعیت عملیاتی. دوره‌ای که دو تا سیستم هم‌زمان زنده‌ان. بهش می‌گیم «میانه‌ی طولانی».

</div>
-->

---
layout: default
class: sc
section: Long Middle
---

<div class="sc-kicker">Hybrid Operations</div>

# Operating Two Systems at Once

<div class="sc-lead">Months or years · unified tracing · shared dashboards · dual maintenance</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="90" width="130" height="80" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="85" y="135" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Request</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="160" :y1="130" :x2="220" :y2="130" color="#f4c14a" :width="2" :gap1="3" :gap2="3" />
    <rect x="230" y="90" width="120" height="80" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="290" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Router</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="360" :y1="130" :x2="420" :y2="130" color="#f4c14a" :width="2" :gap1="3" :gap2="3" />
    <rect x="430" y="90" width="130" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="495" y="135" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Monolith</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="570" :y1="130" :x2="630" :y2="130" color="#f4c14a" :width="2" :gap1="3" :gap2="3" />
    <rect x="640" y="90" width="100" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="690" y="135" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">ACL</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <ScArrow :x1="750" :y1="130" :x2="800" :y2="130" color="#f4c14a" :width="2" :gap1="3" :gap2="3" />
    <rect x="810" y="90" width="90" height="80" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="855" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">New</text>
    <text x="855" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Svc</text>
  </g>
  <g class="sc-in" style="--d:.56s">
    <rect x="180" y="210" width="560" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-dasharray="6 4" />
    <text x="460" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">One Correlation / Request ID end-to-end</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دوره‌ی هم‌زیستی ممکنه ماه‌ها یا سال‌ها طول بکشه. دو تا سیستم یعنی هزینه‌ی نگهداری دو برابر، بار ذهنی بیشتر برای تیم، و نیاز جدی به رصد یکپارچه. بدون distributed tracing و یه شناسه‌ی همبستگی که از router، monolith، ACL و microservice رد بشه، دیباگ کردن درخواست‌های ترکیبی تقریباً غیرممکن می‌شه.

داشبوردهای عملیاتی مشترک هم لازمن، تا سلامت قدیم و جدید رو کنار هم ببینید. این «میانه‌ی طولانی» فقط یه هزینه‌ی موقت نیست. اگه مدیریتش نکنید، مهاجرت نیمه‌کاره می‌مونه. اسلاید بعدی خطر monolith زامبی رو باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Finish
---

<div class="sc-kicker">Zombie Monolith</div>

# Preventing Stalled Migrations

<div class="sc-lead">Track the remaining footprint · decommission as a first-class feature</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">Monolith footprint over time →</text>
    <!-- axes -->
    <path d="M60 60 V240 H880" stroke="#2a3f5c" stroke-width="2" fill="none" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <path d="M80 80 L220 100 L380 130 L560 170 L720 210 L860 230" stroke="#fb7185" stroke-width="3" fill="none" />
    <circle cx="80" cy="80" r="5" fill="#fb7185" />
    <circle cx="860" cy="230" r="5" fill="#fb7185" />
    <text x="120" y="70" fill="#fda4af" style="font-size:12px" font-weight="700">% traffic</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <path d="M80 95 L220 120 L380 155 L560 185 L720 215 L860 235" stroke="#f4c14a" stroke-width="2.5" fill="none" stroke-dasharray="6 4" />
    <text x="200" y="145" fill="#fde68a" style="font-size:12px" font-weight="700">features</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <path d="M80 110 L220 135 L380 165 L560 195 L720 220 L860 238" stroke="#5eead4" stroke-width="2.5" fill="none" stroke-dasharray="3 4" />
    <text x="300" y="185" fill="#99f6e4" style="font-size:12px" font-weight="700">tables</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="860" y="255" text-anchor="end" fill="#a7f3d0" style="font-size:13px" font-weight="700">→ zero</text>
  </g>
</svg>

<div class="sc-chips mt-1" style="justify-content:center">
<span class="sc-chip bad">Easy 70% then stall</span>
<span class="sc-chip gold">Track % traffic · features · tables</span>
</div>

<!--
<div dir="rtl" lang="fa">

شکست رایج اینه. تیم هفتاد درصد آسون رو مهاجرت می‌ده، بعد روی سی درصد سخت و درهم‌تنیده وایمیسته. هر دو سیستم برای همیشه توی production می‌مونن. monolith زامبی.

برای اینکه این اتفاق نیفته، ردپای باقی‌مونده رو فعال دنبال کنید. درصد traffic روی monolith، تعداد حوزه‌های قابلیتی که هنوز مهاجرت نشدن، و تعداد جدول‌هایی که هنوز داخل دیتابیس monolithن. خاموش کردن باید مثل یه feature درجه‌یک زمان‌بندی بشه. کارِ «بعداً» نباشه.

وقتی یه قطعه واقعاً خالی شد، چک‌لیست بازنشستگی رو مکانیکی اجرا کنید. اسلاید بعدی همونه.

</div>
-->

---
layout: default
class: sc
section: Retire
---

<div class="sc-kicker">Decommissioning</div>

# Retiring a Migrated Component

<div class="sc-lead">Trust access logs · hunt forgotten callers · then delete ruthlessly</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem; border-color:rgba(52,211,153,0.35)">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.05rem">1 · Verify zero traffic</div>
<div class="sc-card-sub">Access logs — not only code search</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding:0.85rem 1rem; border-color:rgba(94,234,212,0.35)">
<div class="sc-card-title" style="color:#99f6e4; font-size:1.05rem">2 · Kill jobs &amp; consumers</div>
<div class="sc-card-sub">Cron · message consumers</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding:0.85rem 1rem; border-color:rgba(244,193,74,0.35)">
<div class="sc-card-title" style="color:#fde68a; font-size:1.05rem">3 · Remove routing &amp; flags</div>
<div class="sc-card-sub">Stale rules and feature flags</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding:0.85rem 1rem; border-color:rgba(165,180,252,0.35)">
<div class="sc-card-title" style="color:#c7d2fe; font-size:1.05rem">4 · Strip dead assets</div>
<div class="sc-card-sub">Code · credentials · alerts · dashboards</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.4s; padding:0.85rem 1rem; border-color:rgba(251,113,133,0.4)">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">5 · Archive data &amp; terminate servers</div>
<div class="sc-card-sub">Follow retention policy · tear down unused infrastructure · watch partner scripts &amp; nightly reports</div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌لیست بازنشستگی رو جدی بگیرید. یک: با access log تأیید کنید traffic زنده صفره. فقط جست‌وجوی کد کافی نیست. دو: jobهای زمان‌بندی‌شده و consumerهای پیام رو بکشید. سه: قانون‌های routing و flagهای کهنه رو بردارید. چهار: کد مرده، credentialها، alertها و dashboardهای بی‌استفاده رو حذف کنید. پنج: داده رو مطابق سیاست نگهداری آرشیو کنید و سرورهای بلااستفاده رو خاموش کنید.

یه هشدار مهم. گزارش‌های شبانه یا اسکریپت‌های شریک ممکنه هنوز مسیر legacy رو بزنن و توی جست‌وجوی repo دیده نشن. تا وقتی این صدازننده‌های فراموش‌شده رو پیدا نکنید، خاموش کردن امن نیست.

حالا اشتباه‌هایی رو ببینیم که مهاجرت رو از مسیر خارج می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Anti-Patterns</div>

# Mistakes That Derail Migrations

<div class="sc-lead">Thin router · clear ownership · improve while you migrate</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding:0.85rem 1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Heavy routing layer</div>
<div class="sc-card-sub">Business logic in the proxy · SPOF risk</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding:0.85rem 1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Distributed monolith</div>
<div class="sc-card-sub">Too-fine services · chatty · partial failures</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:0.85rem 1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Faithfully cloning flaws</div>
<div class="sc-card-sub">Copy broken designs into new code</div>
</div>
<div class="sc-card bad sc-in" style="--d:.32s; padding:0.85rem 1rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.05rem">Split writes</div>
<div class="sc-card-sub">Both systems mutate the same data</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار تا تله‌ی رایج. اول: لایه‌ی routing رو سنگین نکنید. باید نازک بمونه و availability بالا داشته باشه. منطق کسب‌وکار نباید اونجا بشینه. وگرنه خودش SPOF می‌شه و پیچیدگی اونجا جمع می‌شه. دوم: مهاجرت با دانه‌بندی خیلی ریز یه Distributed Monolith می‌سازه. microserviceهای پرحرف، latency شبکه، و حالت‌های شکست جزئی.

سوم: کپی کورکورانه‌ی طراحی قدیمی، فرصت بهتر کردن معماری رو می‌سوزونه. رفتار لازم رو حفظ کنید، ولی طرح شکسته رو عین‌به‌عین به زبان جدید منتقل نکنید. چهارم: یه جریان write رو بدون مالکیت روشنِ داده بین دو تا سیستم دو نیم نکنید.

مدرن‌سازی شانس بازطراحی دامنه‌هاست. فقط بازنویسی باگ‌های قدیمی با تکنولوژی تازه نیست. حالا ببینیم این الگو کجا می‌شینه و کجا نه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Adoption Guide</div>

# When to Use — and When to Avoid

<div class="sc-lead">Match the pattern to system size, tangle, and routability</div>

<div class="sc-grid-2 mt-2" style="gap:1rem">
<div class="sc-card good sc-in" style="--d:.1s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Ideal for</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Large, active legacy systems</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Business cannot freeze features</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Big-bang switchover too risky</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Web apps / APIs with interceptable paths</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding:1.05rem 1.15rem">
<div class="sc-card-title" style="color:#fda4af; font-size:1.15rem">Poor fit</div>
<div class="mt-3 text-sm" style="color:#eaf0f8">Small systems — rewrite directly</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Hyper-tangled monoliths — modularize first</div>
<div class="mt-2 text-sm" style="color:#eaf0f8">Requests cannot be intercepted or routed</div>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

Strangler Fig برای monolithهای بزرگ و فعالی که کاربر زنده دارن عالیه. جایی که کسب‌وکار نمی‌تونه کار feature رو متوقف کنه، تعویض یک‌جا خیلی پرریسکه، و مسیرهای درخواست وب یا API قابل رهگیری‌ان.

برای اپ‌های کوچیکی که سریع از نو نوشته می‌شن، معمولاً لازم نیست. اگه monolith انقدر درهمه که هیچ مرزی کشیده نمی‌شه، اول باید داخلش modular کنید. و اگه اصلاً نمی‌تونید درخواست‌ها رو رهگیری یا route کنید، این الگو ابزار اصلیش رو از دست می‌ده.

از خودتون بپرسید: مرز قابل‌رهگیری دارید؟ و کسب‌وکارتون می‌تونه یه مهاجرت چندساله‌ی کم‌کم رو تحمل کنه؟ اسلاید آخر این حرف رو جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Closing</div>

# Modernization Is a Marathon, Not a Big Bang

<div class="sc-lead">Facade routing · Incremental rebuilds · Data discipline · Ruthless decommissioning</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="190" height="120" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="125" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Router</text>
    <text x="125" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">thin facade</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="230" :y1="100" :x2="280" :y2="100" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="290" y="40" width="190" height="120" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="385" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">New services</text>
    <text x="385" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">grow capability</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="490" :y1="100" :x2="540" :y2="100" color="#f4c14a" :width="2" :gap1="2" :gap2="2" />
    <rect x="550" y="40" width="160" height="120" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4" />
    <text x="630" y="90" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Monolith</text>
    <text x="630" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">shrinking</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="720" :y1="100" :x2="770" :y2="100" color="#34d399" :width="2" :gap1="2" :gap2="2" />
    <rect x="780" y="40" width="110" height="120" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="835" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Retired</text>
    <text x="835" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">deleted</text>
  </g>
</svg>

<div class="mt-3 text-center text-xl" style="color:#eaf0f8; font-weight:600">
Durable architectures evolve through disciplined containment and gradual replacement.
</div>

<!--
<div dir="rtl" lang="fa">

حرف اصلی Strangler Fig اینه. مدرن‌سازی یه ماراتنه، big bang نیست. پشت یه نمای routing نازک، قابلیت‌ها رو کم‌کم از نو می‌سازید، روی مالکیت داده سخت‌گیری می‌کنید، و آخرش بی‌رحمانه legacy رو حذف می‌کنید.

معماری‌های بادوام با مهار منظم و جایگزینی کم‌کم رشد می‌کنن. درخت جدید دور میزبان می‌پیچه، تا وقتی میزبان دیگه لازم نباشه. اگه فقط یه چیز از این جلسه ببرید، همینه: هم‌زیستی کنترل‌شده، قدم‌های قابل برگشت، و اصرار روی خاموش کردن واقعی.

مرسی که تا آخر همراه بودید. برید سیستم قدیمی‌تون رو ذره‌ذره و با انضباط خفه کنید. اون کلید خطرناک رو بذارید کنار.

</div>
-->
