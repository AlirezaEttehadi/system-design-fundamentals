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

سلام و خوش آمدید به جلسه‌ی نود و دوم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو الگوی ⁨Strangler Fig⁩ است: چطور سیستم‌های قدیمی را بدون ریسک تعویض یک‌جا، به‌صورت تدریجی مدرن کنیم.

مدرن‌سازی سیستم‌های قدیمی تقریباً اجتناب‌ناپذیر است؛ کسب‌وکار رشد می‌کند، تکنولوژی عوض می‌شود، و مونولیت چندساله سنگین می‌شود. اما همین کار یکی از خطرناک‌ترین پروژه‌های مهندسی است؛ به‌خصوص اگر بخواهیم همه‌چیز را یک‌باره بازنویسی کنیم و یک روز «کلید» را بزنیم.

در حدود دوازده تا پانزده دقیقه‌ی آینده، از تله‌ی ⁨Big-Bang Rewrite⁩ شروع می‌کنیم، الهام زیستی نام الگو را می‌بینیم، بعد لایه مسیریابی، چرخه‌ی چهارمرحله‌ای مهاجرت، انتخاب کاندید، جابه‌جایی ترافیک، سایه‌زنی رفتار، مهاجرت داده، ⁨ACL⁩، چالش «میانه طولانی»، چک‌لیست خاموش‌سازی، و اشتباه‌های رایج را مرور می‌کنیم. بیایید از مشکل شروع کنیم.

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

فرض کنید یک مونولیت تجارت الکترونیک ده‌ساله دارید: محصولات، سبد، سفارش، پرداخت، حساب کاربری. تیم تصمیم می‌گیرد همه‌چیز را از نو بنویسد و یک روز کل ترافیک را به سیستم جدید بدهد. این همان ⁨Big-Bang Rewrite⁩ است.

سه تله‌ی بزرگ اینجا هست. اول، کسب‌وکار متوقف نمی‌شود؛ در سال‌های بازنویسی باید ویژگی‌ها را دو بار بسازید یا سیستم جدید عقب می‌افتد. دوم، قوانین و ⁨edge case⁩های مستندنشده‌ای که طی دهه‌ها در کد قدیمی جمع شده‌اند، معمولاً دیر ظاهر می‌شوند و لانچ را به‌هم می‌زنند. سوم، اگر روز تعویض شکست بخورد، همه‌ی مشتری‌ها هم‌زمان آسیب می‌بینند.

ریسک این مسیر برای سیستم‌های زنده و بزرگ خیلی بالاست. الگو بعدی دقیقاً برای همین طراحی شده: جایگزینی تدریجی، نه تعویض ناگهانی.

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

نام الگو را ⁨Martin Fowler⁩ در سال ۲۰۰۴ از درختان ⁨strangler fig⁩ جنگل‌های بارانی کوئینزلند استرالیا گرفته است. دانه از بالای درخت میزبان شروع می‌کند، ریشه‌ها را به زمین می‌فرستد، به‌تدریج دور تنه می‌پیچد، میزبان ضعیف می‌شود، و در نهایت درخت انجیر خودش می‌ایستد—بدون بریدن ناگهانی میزبان.

پیام فلسفی برای معماری نرم‌افزار همین است: جایگزینی آنی وجود ندارد. سیستم جدید دور سیستم قدیمی رشد می‌کند تا وقتی میزبان دیگر کاری برای انجام دادن نداشته باشد. این استعاره، هسته‌ی کل جلسه است.

حالا تعریف رسمی الگو را در دنیای نرم‌افزار ببینیم: هم‌زیستی تدریجی قدیم و جدید پشت یک نمای واحد.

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

الگوی ⁨Strangler Fig⁩ یعنی جایگزینی تدریجی: سیستم قدیمی و جدید هم‌زمان در پروداکشن کار می‌کنند، و یک لایه مسیریابی جلوتر درخواست‌ها را هدایت می‌کند. در ابتدا تقریباً همه‌ی ترافیک به مونولیت می‌رود؛ با مهاجرت هر قابلیت، سهم سرویس‌های جدید بیشتر می‌شود.

جدول تکامل را ببینید: شروع با صددرصد لگاسی؛ اوایل فقط نظرات منتقل شده؛ میانه کاتالوگ و جست‌وجو هم رفته؛ اواخر فقط پرداخت در مونولیت مانده؛ و در پایان مونولیت بازنشسته می‌شود.

هر قدم کوچک، قابل‌تأیید، و معمولاً قابل‌برگشت است. مشتری همان ⁨URL⁩ها را می‌بیند؛ پشت صحنه مالکیت قابلیت‌ها جابه‌جا می‌شود. قلب این مکانیک، لایه‌ی رهگیری و مسیریابی است—اسلاید بعد.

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

لایه‌ی مسیریابی مثل درِ ورودی سیستم عمل می‌کند: ⁨reverse proxy⁩، ⁨API gateway⁩، یا ⁨load balancer⁩. کلاینت‌ها همان ⁨URL⁩ها را صدا می‌زنند؛ منطق پشت صحنه عوض می‌شود. مثلاً ⁨/products/*⁩ به سرویس کاتالوگ می‌رود و بقیه‌ی مسیرها هنوز به مونولیت.

وقتی مسیرها تمیز به قابلیت‌ها نگاشت می‌شوند، مسیریابی مبتنی‌بر مسیر کافی است. سازوکارهایی مثل قوانین ⁨NGINX⁩ فقط نمونه‌ی مفهومی همین ایده هستند—نه اینکه پیکربندی خاصی را حفظ کنیم.

اگر باگی در سرویس جدید ظاهر شود، کافی است قانون پروکسی را برگردانید تا ترافیک دوباره به مونولیت برود. اما وقتی ⁨URL⁩ها قابلیت‌ها را قاطی کرده‌اند یا مرزهای داخلی مونولیت مبهم است، باید سراغ تکنیک دیگری برویم: ⁨Branch by Abstraction⁩.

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

گاهی مسیرهای شبکه تمیز نیستند: یک ⁨URL⁩ چند قابلیت را قاطی می‌کند، یا مرز داخلی مونولیت اصلاً ⁨HTTP⁩ نیست. اینجا ⁨Branch by Abstraction⁩ کمک می‌کند.

اول یک رابط داخلی در کد مونولیت معرفی می‌کنید. فراخواننده‌ها فقط با این رابط حرف می‌زنند، نه مستقیم با ماژول قدیمی. ابتدا پیاده‌سازی همان ماژول لگاسی است؛ بعد پیاده‌سازی را عوض می‌کنید تا تماس دورافتاده به میکروسرویس جدید برود.

این کار مهاجرت را از داخل کد ممکن می‌کند، حتی وقتی نمی‌توانید فقط با قوانین پروکسی مسیرها را جدا کنید. با ابزار مسیریابی و انتزاع داخلی، حالا چرخه‌ی تکرارپذیر مهاجرت را می‌بینیم: چهار فاز که باید کامل شود.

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

چرخه‌ی مهاجرت چهار فاز دارد و باید تکرار شود. یک: یک تکه‌ی گسسته از قابلیت را انتخاب کنید. دو: آن را در سیستم جدید بازپیاده‌سازی کنید و ⁨edge case⁩های جمع‌شده را هم بگیرید. سه: ترافیک پروداکشن را تدریجی جابه‌جا کنید. چهار: کد و زیرساخت لگاسی متناظر را حذف کنید.

فاز چهار بیش از همه جا می‌افتد. تیم سرویس جدید را روشن می‌کند، اما کد قدیمی را نگه می‌دارد «برای احتیاط». نتیجه‌اش دو سیستم دائمی برای نگهداری است—دقیقاً خلاف هدف مهاجرت.

هر بار که چرخه را بدون ⁨Retire⁩ تمام کنید، بدهی عملیاتی بزرگ‌تر می‌شود. حالا ببینیم اولین قابلیت را چطور انتخاب کنیم تا ریسک یادگیری پایین بماند.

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

اولین کاندید باید مرز روشن، وابستگی کم، و شعاع انفجار پایین داشته باشد. نظرات محصول مثال خوب است: هدف مشخص، داده‌ی نسبتاً مستقل، و اگر کوتاه از کار بیفتد یا باگ داشته باشد، تسویه متوقف نمی‌شود.

پرداخت معمولاً کاندید بدی برای شروع است: به سفارش و حساب گره خورده، اثر مالی مستقیم دارد، و هر خطا گران تمام می‌شود.

اولین مهاجرت «مالیات ابزار» را می‌پردازد: راه‌اندازی ⁨CI/CD⁩، مسیریابی، تله‌متری، و رویه‌های عملیاتی. این درس‌ها را جایی یاد بگیرید که شکست فاجعه‌بار نباشد. بعداً سراغ قطعات پرتغییر یا پرتأثیر بروید. با کاندید درست، نوبت جابه‌جایی امن ترافیک است.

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

جابه‌جایی ترافیک باید تدریجی باشد: مثلاً یک درصد، ده درصد، پنجاه، بعد صد. هم‌زمان تأخیر و نرخ خطا را نگاه کنید؛ اگر مشکل دیدید، فوراً ترافیک را به مونولیت برگردانید.

⁨Feature flag⁩ می‌تواند سرویس جدید را فقط برای کارمندان، یک گروه آزمایشی، یا منطقه‌ای خاص روشن کند. دو قاعده‌ی مهم: اول، برای عملیات حالت‌دار مسیریابی را ⁨sticky⁩ کنید—بر اساس کاربر یا مستأجر—تا یک جریان کاری بین دو سیستم تکه‌تکه نشود. دوم، برای هر فلگ مالک و تاریخ حذف بگذارید تا فلگ‌های مرده برای همیشه نمانند.

وقتی ترافیک می‌آید، هنوز ممکن است رفتار جدید با لگاسی یکی نباشد. برای پیدا کردن قوانین پنهان قبل از کاربر، از سایه‌زنی استفاده می‌کنیم.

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

در سایه‌زنی یا ⁨parallel run⁩، درخواست به مونولیت می‌رود و پاسخ زنده به کاربر برمی‌گردد. هم‌زمان یک کپی ناهم‌زمان به سرویس جدید فرستاده می‌شود؛ پاسخش به کاربر نمی‌رسد، اما با پاسخ لگاسی مقایسه می‌شود تا اختلاف‌ها لاگ شوند.

این روش ⁨edge case⁩های فراموش‌شده را بیرون می‌کشد—مثلاً منطق گردکردن قیمت که کسی به خاطر نداشت—بدون اینکه تجربه‌ی مشتری را به خطر بیندازد. سایه‌زنی برای خواندن‌ها خوب کار می‌کند؛ برای نوشتن‌ها باید خیلی محتاط بود. اسلاید بعد دقیقاً همین ظرافت‌ها را باز می‌کند.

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

مقایسه‌ی بایت‌به‌بایت معمولاً شکست می‌خورد: مُهرزمان، شناسه‌های خودکار، و ترتیب فیلدها همیشه فرق دارند و هشدارهای کاذب می‌سازند. مقایسه باید معنایی باشد—قیمت و موجودی مهم‌اند؛ نویز نادیده گرفته می‌شود.

سایه‌زنی نوشتن خطرناک است. اگر کپی درخواست واقعاً کارت را شارژ کند یا ایمیل بفرستد، دو بار اثر جانبی می‌گذارید. برای نوشتن‌ها از داده‌ی ایزوله یا مصنوعی استفاده کنید و اثرات بیرونی مثل شارژ و ایمیل را خاموش کنید.

با رفتار هم‌راستا، هنوز سخت‌ترین بخش مانده: داده. کد راحت‌تر جابه‌جا می‌شود؛ داده مقاومت می‌کند.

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

در سیستم‌های توزیع‌شده، گرانش داده واقعی است: جابه‌جایی کد از جابه‌جایی داده آسان‌تر است. اگر مونولیت و سرویس جدید مدت‌ها روی یک پایگاه مشترک بمانند، استقلال میکروسرویس شکست می‌خورد و خطر نوشتن‌های متعارض بالا می‌رود.

قاعده‌ی طلایی این است: در هر لحظه فقط یک سیستم اجازه دارد یک تکه‌ی مشخص از داده را تغییر دهد. مالکیت مبهم، منبع ناسازگاری و باگ‌های سخت‌یاب است.

برای رسیدن به پایگاه اختصاصی سرویس، معمولاً سه مرحله لازم است. اسلاید بعد این تکامل را قدم‌به‌قدم نشان می‌دهد.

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

مرحله‌ی یک: سرویس جدید هنوز جداول مونولیت را می‌خواند و می‌نویسد، در حالی که منطق کسب‌وکار منتقل می‌شود. مرحله‌ی دو: سرویس پایگاه خودش را دارد و با ⁨CDC⁩ از روی لاگ پایگاه با مونولیت هم‌گام می‌ماند—مثلاً همگام‌سازی مبتنی‌بر لاگ با ⁨Debezium⁩ و ⁨Kafka⁩. از دو‌نویسی هم‌زمان در لایه‌ی اپلیکیشن پرهیز کنید چون ریسک انحراف دارد؛ برای داده‌ی حیاتی از ⁨Transactional Outbox⁩ استفاده کنید.

مرحله‌ی سه: مونولیت دیگر به آن جداول دست نمی‌زند؛ سرویس جدید تنها مالک است و جداول قدیمی حذف می‌شوند. یادتان باشد: در هر لحظه فقط یک سیستم حق جهش آن داده را دارد.

وقتی قدیم و جدید باید با هم حرف بزنند، مدل‌های داده اغلب با هم نمی‌خوانند. آنجا ⁨Anti-Corruption Layer⁩ جلوی آلودگی مدل مدرن را می‌گیرد.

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

⁨Anti-Corruption Layer⁩ از ⁨Domain-Driven Design⁩ می‌آید. وقتی سفارش مونولیتی باید ⁨API⁩ کاتالوگ جدید را صدا بزند، مدل‌ها معمولاً با هم نمی‌خوانند: رکورد عریض قدیمی با ده‌ها فیلد در برابر مدل تمیز دامنه مدرن.

⁨ACL⁩ در مرز ترجمه می‌کند تا مدل لگاسی وارد معماری جدید نشود و آن را آلوده نکند. سرویس جدید می‌تواند زبان و شکل خودش را حفظ کند. وقتی فراخواننده‌ی لگاسی بازنشسته شد، خود ⁨ACL⁩ هم حذف می‌شود—لایه‌ی موقت است، نه خانه‌ی دائمی پیچیدگی.

حالا وارد واقعیت عملیاتی می‌شویم: دوره‌ای که دو سیستم هم‌زمان زنده‌اند—«میانه طولانی».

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

دوره‌ی هم‌زیستی ممکن است ماه‌ها یا سال‌ها طول بکشد. دو سیستم یعنی هزینه‌ی نگهداری دوگانه، بار شناختی بیشتر برای تیم، و نیاز جدی به رصد یکپارچه. بدون ⁨distributed tracing⁩ با شناسه‌ی همبستگی که از روتر، مونولیت، ⁨ACL⁩ و میکروسرویس عبور کند، دیباگ درخواست‌های ترکیبی تقریباً غیرممکن می‌شود.

داشبوردهای عملیاتی مشترک هم لازم است تا سلامت قدیم و جدید را کنار هم ببینید. این «میانه طولانی» فقط هزینه‌ی موقت نیست؛ اگر مدیریت نشود، مهاجرت نیمه‌کاره می‌ماند. اسلاید بعد خطر مونولیت زامبی را باز می‌کند.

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

شکست رایج این است: تیم هفتاد درصد آسان را مهاجرت می‌دهد، بعد روی سی درصد سخت و درهم‌تنیده متوقف می‌شود. هر دو سیستم برای همیشه در پروداکشن می‌مانند—مونولیت زامبی.

برای جلوگیری، ردپای باقی‌مانده را فعالانه ردیابی کنید: درصد ترافیک روی مونولیت، تعداد حوزه‌های قابلیت مهاجرت‌نشده، و تعداد جداول هنوز داخل پایگاه مونولیت. خاموش‌سازی باید مثل یک ویژگی درجه یک زمان‌بندی شود، نه کار «بعداً».

وقتی یک قطعه واقعاً خالی شد، چک‌لیست بازنشستگی را مکانیکی اجرا کنید—اسلاید بعد.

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

چک‌لیست بازنشستگی را جدی بگیرید. یک: با لاگ دسترسی تأیید کنید ترافیک زنده صفر است—فقط جست‌وجوی کد کافی نیست. دو: کارهای زمان‌بندی‌شده و مصرف‌کننده‌های پیام را بکشید. سه: قوانین مسیریابی و فلگ‌های کهنه را بردارید. چهار: کد مرده، اعتبارنامه‌ها، هشدارها و داشبوردهای بی‌استفاده را حذف کنید. پنج: داده را مطابق سیاست نگهداری بایگانی کنید و سرورهای بلااستفاده را خاموش کنید.

هشدار مهم: گزارش‌های شبانه یا اسکریپت‌های شریک ممکن است هنوز مسیر لگاسی را بزنند و در جست‌وجوی مخزن دیده نشوند. تا وقتی این فراخواننده‌های فراموش‌شده را پیدا نکنید، خاموشی امن نیست.

حالا اشتباه‌هایی را ببینیم که مهاجرت را از مسیر خارج می‌کنند.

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

چهار تله‌ی رایج. اول: لایه‌ی مسیریابی را سنگین نکنید؛ باید نازک و با دسترسی‌پذیری بالا بماند، نه جای منطق کسب‌وکار—وگرنه خودش ⁨SPOF⁩ و انباشت پیچیدگی می‌شود. دوم: مهاجرت با دانه‌بندی خیلی ریز یک ⁨Distributed Monolith⁩ می‌سازد: میکروسرویس‌های پرحرف، تأخیر شبکه، و حالت‌های شکست جزئی.

سوم: کپی کورکورانه‌ی طراحی قدیمی فرصت بهبود معماری را می‌سوزاند؛ رفتار لازم را حفظ کنید، اما طرح شکسته را عین‌به‌عین به زبان جدید منتقل نکنید. چهارم: یک جریان نوشتن را بدون مالکیت داده‌ی روشن بین دو سیستم دو نیم نکنید.

مدرن‌سازی شانس بازطراحی دامنه‌هاست، نه فقط بازنویسی باگ‌های قدیمی با تکنولوژی تازه. حالا ببینیم الگو کجا می‌نشیند و کجا نه.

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

⁨Strangler Fig⁩ برای مونولیت‌های بزرگ و فعال که کاربر زنده دارند عالی است؛ جایی که کسب‌وکار نمی‌تواند کار ویژگی را متوقف کند و تعویض یک‌جا خیلی پرریسک است؛ و جایی که مسیرهای درخواست وب یا ⁨API⁩ قابل رهگیری‌اند.

برای اپ‌های کوچک که سریع بازنویسی می‌شوند، معمولاً لازم نیست. اگر مونولیت آن‌قدر درهم است که هیچ مرزی کشیده نمی‌شود، اول باید داخلش ماژولارسازی کنید. و اگر اصلاً نمی‌توانید درخواست‌ها را رهگیری یا مسیریابی کنید، این الگو ابزار اصلی‌اش را از دست می‌دهد.

از خودتان بپرسید: مرز قابل‌رهگیری دارید؟ و کسب‌وکارتان می‌تواند مهاجرت چندساله‌ی تدریجی را تحمل کند؟ اسلاید آخر فلسفه را جمع می‌کند.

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

فلسفه‌ی ⁨Strangler Fig⁩ این است: مدرن‌سازی ماراتن است، نه ⁨big bang⁩. پشت یک نمای مسیریابی نازک، قابلیت‌ها را تدریجی بازمی‌سازید، روی مالکیت داده سخت‌گیرید، و در پایان بی‌رحمانه لگاسی را حذف می‌کنید.

معماری‌های بادوام با مهار منظم و جایگزینی تدریجی رشد می‌کنند—درخت جدید دور میزبان می‌پیچد تا وقتی میزبان دیگر لازم نباشد. اگر فقط یک چیز از این جلسه ببرید، همین است: هم‌زیستی کنترل‌شده، قدم‌های برگشت‌پذیر، و اصرار روی خاموش‌سازی واقعی.

ممنون که تا پایان همراه بودید. بروید سیستم قدیمی‌تان را ذره‌ذره خفه کنید—با انضباط، نه با یک کلید خطرناک.

</div>
-->
