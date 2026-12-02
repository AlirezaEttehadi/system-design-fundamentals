---
theme: default
title: Load Balancers
info: |
  Load Balancers — System Design Fundamentals, Session 17.
  A Persian-narrated educational video covering why a single server becomes a
  bottleneck, how a load balancer presents one endpoint over many backends,
  horizontal scaling and availability, backend selection algorithms (overview),
  stateless vs sticky sessions, health checks, Layer 4 vs Layer 7, TLS
  termination, connection draining, load-balancer redundancy, and common
  technologies.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Load Balancers
  ogDescription: Scaling traffic reliably across healthy backends
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 17</div>
<h1 style="font-size: 3.4rem; line-height: 1.02">Load Balancers</h1>
<div class="mt-4 text-xl muted leading-snug">Scaling Traffic Reliably</div>
<div class="sc-chips mt-6">
<span class="sc-chip teal">One endpoint</span>
<span class="sc-chip gold">Many backends</span>
<span class="sc-chip good">Healthy routing</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 320" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="60" :y="90" :scale="0.65" label="Clients" :labelSize="12" />
<ScGlyph kind="user" :x="60" :y="190" :scale="0.65" labelPos="none" />
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="95" :y1="100" :x2="175" :y2="145" color="#5eead4" :width="2.3" flow />
<ScArrow :x1="95" :y1="180" :x2="175" :y2="155" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="220" :y="150" :scale="0.85" state="ok" label="Load Balancer" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.45s">
<ScArrow :x1="260" :y1="125" :x2="340" :y2="55" color="#a5b4fc" :width="2.1" flow />
<ScArrow :x1="260" :y1="150" :x2="340" :y2="150" color="#a5b4fc" :width="2.1" flow />
<ScArrow :x1="260" :y1="175" :x2="340" :y2="245" color="#a5b4fc" :width="2.1" flow />
<ScGlyph kind="app" :x="390" :y="55" :scale="0.6" label="Server 1" :labelSize="12" />
<ScGlyph kind="app" :x="390" :y="150" :scale="0.6" label="Server 2" :labelSize="12" />
<ScGlyph kind="app" :x="390" :y="245" :scale="0.6" label="Server 3" :labelSize="12" />
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی هفدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Load Balancer⁩هاست: چطور ترافیک رو به‌صورت قابل‌اعتماد بین چند سرور پخش کنیم.

با رشد ترافیک، یک سرور به‌تنهایی ممکنه دیگه کافی نباشه. درخواست‌ها کند می‌شن، و اگر همون یک سرور از کار بیفته، کل اپلیکیشن ممکنه از دسترس خارج بشه. ⁨Load Balancer⁩ دقیقاً برای همین مشکل وارد می‌شه: بین کلاینت‌ها و یک مجموعه سرور ⁨Backend⁩ قرار می‌گیره، درخواست‌ها رو می‌گیره، یک سرور مناسب انتخاب می‌کنه، و ترافیک رو بین اون‌ها توزیع می‌کنه—در حالی که از دید کلاینت، هنوز با یک سرویس واحد طرف هستن.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، از مشکل یک سرور شروع می‌کنیم، معماری یک‌endpoint و چند ⁨Backend⁩ رو می‌بینیم، بعد می‌رسیم به ⁨Health Check⁩، تفاوت ⁨Layer 4⁩ و ⁨Layer 7⁩، ⁨TLS Termination⁩، ⁨Connection Draining⁩، و در نهایت به redundancy خودِ ⁨Load Balancer⁩. بیایید از لحظه‌ای شروع کنیم که یک سرور به حد خودش می‌رسه.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">Single Server Limits</div>

# When One Server Reaches Its Limit

<div class="sc-lead"><b>More requests</b> overload one machine — then a failure can take the whole app down.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="100" y="28" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="800" letter-spacing="1">MORE REQUESTS</text>
<ScGlyph kind="user" :x="60" :y="80" :scale="0.5" labelPos="none" />
<ScGlyph kind="user" :x="60" :y="130" :scale="0.5" labelPos="none" />
<ScGlyph kind="user" :x="60" :y="180" :scale="0.5" labelPos="none" />
<ScArrow :x1="90" :y1="80" :x2="200" :y2="115" color="#f87171" :width="2.2" flow />
<ScArrow :x1="90" :y1="130" :x2="200" :y2="130" color="#f87171" :width="2.2" flow />
<ScArrow :x1="90" :y1="180" :x2="200" :y2="145" color="#f87171" :width="2.2" flow />
</g>

<g class="sc-in" style="--d:.22s">
<ScGlyph kind="app" :x="255" :y="130" :scale="0.85" state="hot" label="Overloaded server" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.38s">
<ScArrow :x1="310" :y1="100" :x2="400" :y2="65" color="#f4c14a" :width="2.3" />
<rect x="410" y="28" width="470" height="72" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="645" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Slower responses</text>
<text x="645" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">More requests → overloaded server</text>
</g>

<g class="sc-in" style="--d:.52s">
<ScArrow :x1="310" :y1="160" :x2="400" :y2="185" color="#f87171" :width="2.3" />
<rect x="410" y="145" width="470" height="72" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
<text x="645" y="175" text-anchor="middle" fill="#fecaca" style="font-size: 18px" font-weight="800">Application unavailable</text>
<text x="645" y="199" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Server failure → whole app down</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید اپلیکیشن شما روی یک سرور اجرا می‌شه. تا وقتی ترافیک کمه، همه چیز خوب به نظر می‌رسه. اما با زیاد شدن درخواست‌ها، همون یک سرور شروع می‌کنه به تحت فشار قرار گرفتن: صف درخواست‌ها طولانی می‌شه و پاسخ‌ها کندتر می‌شن.

بدتر از اون، اگر این سرور خراب بشه یا از دسترس خارج بشه، کل اپلیکیشن ممکنه از کار بیفته؛ چون هیچ جایگزین دیگری وجود نداره. یعنی یک سرور همزمان می‌تونه هم bottleneck باشه و هم ⁨Single Point of Failure⁩.

پس تکیه کردن به یک ماشین، هم برای مقیاس‌پذیری و هم برای در دسترس بودن، نقطه ضعف بزرگیه. راه‌حل طبیعی اینه که سرورهای بیشتری اضافه کنیم—اما همون‌جا سؤال‌های جدیدی پیش میاد.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">Coordination Gap</div>

# Adding Servers Creates a Routing Problem

<div class="sc-lead">More backends help — but someone must decide <b>where each request goes</b>.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="80" :y="115" :scale="0.78" label="Clients" :labelSize="13" />
<path d="M125 90 Q200 40 280 65" fill="none" stroke="#f87171" stroke-width="2.2" stroke-dasharray="6 5" />
<path d="M125 115 H260" fill="none" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="6 5" />
<path d="M125 140 Q200 190 280 165" fill="none" stroke="#93a6bd" stroke-width="2.2" stroke-dasharray="6 5" />
<text x="190" y="50" fill="#fecaca" style="font-size: 13px" font-weight="700">?</text>
</g>

<g class="sc-in" style="--d:.28s">
<ScGlyph kind="app" :x="340" :y="55" :scale="0.68" label="Server 1" :labelSize="12" />
<ScGlyph kind="app" :x="340" :y="115" :scale="0.68" label="Server 2" :labelSize="12" />
<ScGlyph kind="app" :x="340" :y="175" :scale="0.68" label="Server 3" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.45s">
<rect x="470" y="28" width="420" height="194" rx="18" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="495" y="62" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1.1">OPEN QUESTIONS</text>

<rect x="495" y="80" width="370" height="36" rx="10" fill="rgba(248,113,113,0.12)" stroke="rgba(248,113,113,0.4)" stroke-width="1.4" />
<text x="680" y="103" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="700">Which server?</text>

<rect x="495" y="128" width="370" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="rgba(244,193,74,0.4)" stroke-width="1.4" />
<text x="680" y="151" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="700">Even distribution?</text>

<rect x="495" y="176" width="370" height="36" rx="10" fill="rgba(94,234,212,0.1)" stroke="rgba(94,234,212,0.4)" stroke-width="1.4" />
<text x="680" y="199" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">What if one fails?</text>
</g>
</svg>

<!--
<div dir="rtl">

اضافه کردن چند سرور ⁨Backend⁩ ایده‌ی خوبیه، ولی به‌تنهایی کافی نیست. حالا باید جواب چند سؤال مهم رو بدونیم:

اول، هر درخواست باید به کدوم سرور بره؟ دوم، چطور ترافیک رو طوری پخش کنیم که همه‌ی ظرفیت استفاده بشه و یک سرور پر نشه در حالی که بقیه بیکارن؟ و سوم، اگر یکی از سرورها ناسالم یا آفلاین شد، با درخواست‌هایی که قرار بود بهش برن چیکار کنیم؟

این‌ها دقیقاً همون مسائل هماهنگی هستن که ⁨Load Balancer⁩ برای حل کردنشون طراحی شده. بدون یک نقطه‌ی تصمیم‌گیری مرکزی برای مسیریابی، چند سرور داشتن می‌تونه حتی پیچیده‌تر از یک سرور باشه. اسلاید بعدی نشون می‌ده ⁨Load Balancer⁩ چطور این تصویر رو ساده می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Request Flow</div>

# One Endpoint, Many Backends

<div class="sc-lead">Clients talk to the <b>load balancer</b>; it chooses a backend and forwards the request.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<text x="100" y="28" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="800" letter-spacing="1.2">CLIENTS</text>
<ScGlyph kind="user" :x="70" :y="85" :scale="0.62" labelPos="none" />
<ScGlyph kind="user" :x="130" :y="85" :scale="0.62" labelPos="none" />
<ScGlyph kind="user" :x="100" :y="155" :scale="0.62" label="Clients" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.25s">
<ScArrow :x1="155" :y1="100" :x2="300" :y2="120" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="140" :y1="155" :x2="300" :y2="135" color="#5eead4" :width="2.4" flow />
<ScGlyph kind="lb" :x="360" :y="130" :scale="0.88" label="Load Balancer" sub="One logical endpoint" :labelSize="13" />
</g>

<g class="sc-in" style="--d:.42s">
<ScArrow :x1="410" :y1="100" :x2="560" :y2="45" color="#a5b4fc" :width="2.2" flow />
<ScArrow :x1="420" :y1="130" :x2="560" :y2="130" color="#a5b4fc" :width="2.2" flow />
<ScArrow :x1="410" :y1="160" :x2="560" :y2="210" color="#a5b4fc" :width="2.2" flow />
<ScGlyph kind="app" :x="620" :y="45" :scale="0.68" labelPos="none" />
<text x="680" y="50" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 1</text>
<ScGlyph kind="app" :x="620" :y="130" :scale="0.68" labelPos="none" />
<text x="680" y="135" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 2</text>
<ScGlyph kind="app" :x="620" :y="210" :scale="0.68" labelPos="none" />
<text x="680" y="215" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 3</text>
</g>
</svg>

<!--
<div dir="rtl">

معماری کلی خیلی ساده‌ست: کلاینت‌ها درخواست‌هاشون رو به ⁨Load Balancer⁩ می‌فرستن. ⁨Load Balancer⁩ بین کلاینت‌ها و یک pool از سرورهای ⁨Backend⁩ قرار داره؛ یکی از سرورها رو انتخاب می‌کنه و درخواست رو بهش forward می‌کنه.

نکته‌ی کلیدی اینه که از دید کلاینت، سیستم هنوز مثل یک سرویس واحد به نظر می‌رسه. کلاینت لازم نیست بدونه چند سرور پشت صحنه هستن یا کدوم‌شون درخواستش رو جواب می‌ده. فقط با یک endpoint منطقی حرف می‌زنه—همون ⁨Load Balancer⁩.

این جداسازی باعث می‌شه بتونیم پشت صحنه سرورها رو عوض کنیم، اضافه کنیم، یا حذف کنیم، بدون اینکه کلاینت‌ها مجبور بشن چیزی از تنظیماتشون رو تغییر بدن. حالا ببینیم این مدل چه مزیت‌هایی برای مقیاس‌پذیری می‌آره.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Horizontal Scaling</div>

# Scale Out and Use Capacity Better

<div class="sc-lead"><b>Horizontal scaling</b> — add servers as traffic grows, and spread requests across available capacity.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="12" width="420" height="196" rx="18" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="40" y="40" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1.1">SMALLER POOL</text>
<ScGlyph kind="lb" :x="110" :y="110" :scale="0.62" label="LB" :labelSize="11" />
<ScArrow :x1="145" :y1="95" :x2="240" :y2="70" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="145" :y1="125" :x2="240" :y2="145" color="#a5b4fc" :width="2" flow />
<ScGlyph kind="app" :x="290" :y="65" :scale="0.55" labelPos="none" />
<text x="340" y="70" fill="#eaf0f8" style="font-size: 13px" font-weight="700">S1</text>
<ScGlyph kind="app" :x="290" :y="145" :scale="0.55" labelPos="none" />
<text x="340" y="150" fill="#eaf0f8" style="font-size: 13px" font-weight="700">S2</text>
</g>

<g class="sc-in" style="--d:.3s">
<rect x="480" y="12" width="420" height="196" rx="18" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
<text x="500" y="40" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.1">EXPANDED POOL</text>
<ScGlyph kind="lb" :x="560" :y="110" :scale="0.58" label="LB" :labelSize="11" />
<ScArrow :x1="595" :y1="85" :x2="680" :y2="48" color="#5eead4" :width="2" flow />
<ScArrow :x1="595" :y1="100" :x2="680" :y2="85" color="#5eead4" :width="2" flow />
<ScArrow :x1="595" :y1="120" :x2="680" :y2="135" color="#5eead4" :width="2" flow />
<ScArrow :x1="595" :y1="135" :x2="680" :y2="172" color="#5eead4" :width="2" flow />
<ScGlyph kind="app" :x="720" :y="45" :scale="0.48" labelPos="none" />
<text x="765" y="50" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S1</text>
<ScGlyph kind="app" :x="720" :y="85" :scale="0.48" labelPos="none" />
<text x="765" y="90" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S2</text>
<ScGlyph kind="app" :x="720" :y="125" :scale="0.48" labelPos="none" />
<text x="765" y="130" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S3</text>
<ScGlyph kind="app" :x="720" :y="165" :scale="0.48" labelPos="none" />
<text x="765" y="170" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S4</text>
</g>
</svg>

<div class="sc-chips mt-1">
<span class="sc-chip teal" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Add servers as traffic grows</span>
<span class="sc-chip gold" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Spread requests across capacity</span>
</div>

<!--
<div dir="rtl">

با چند سرور ⁨Backend⁩ پشت ⁨Load Balancer⁩، می‌تونیم ⁨Horizontal Scaling⁩ انجام بدیم: یعنی به‌جای قوی‌تر کردن یک ماشین، سرورهای بیشتری اضافه کنیم وقتی ترافیک رشد می‌کنه.

⁨Load Balancer⁩ درخواست‌ها رو بین ظرفیت موجود پخش می‌کنه. این کار کمک می‌کنه یک سرور بیش از حد تحت فشار نباشه در حالی که سرور دیگری تقریباً بیکاره. یعنی هم می‌تونیم با رشد ترافیک scale out کنیم، و هم از منابعی که داریم استفاده‌ی بهتری ببریم.

البته مقیاس‌پذیری فقط یکی از مزیت‌هاست. مزیت مهم بعدی، در دسترس موندن سرویس وقتی یکی از ⁨Backend⁩ها از کار می‌افته.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">High Availability</div>

# Stay Available When a Backend Fails

<div class="sc-lead">When one backend fails, traffic can continue to the <b>healthy</b> servers.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="80" :y="120" :scale="0.7" label="Clients" :labelSize="12" />
<ScArrow :x1="125" :y1="120" :x2="250" :y2="120" color="#5eead4" :width="2.4" flow />
<ScGlyph kind="lb" :x="310" :y="120" :scale="0.82" label="Load Balancer" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.28s">
<ScArrow :x1="365" :y1="95" :x2="500" :y2="45" color="#34d399" :width="2.3" flow />
<ScArrow :x1="365" :y1="145" :x2="500" :y2="195" color="#34d399" :width="2.3" flow />
<path d="M365 120 H470" stroke="#f87171" stroke-width="2.3" stroke-dasharray="6 5" />
<circle cx="445" cy="120" r="13" fill="rgba(248,113,113,0.25)" stroke="#f87171" stroke-width="2" />
<text x="445" y="125" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">✕</text>
</g>

<g class="sc-in" style="--d:.42s">
<ScGlyph kind="app" :x="560" :y="45" :scale="0.68" state="ok" labelPos="none" />
<text x="610" y="42" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 1</text>
<text x="610" y="60" fill="#34d399" style="font-size: 12px" font-weight="600">Healthy</text>

<ScGlyph kind="app" :x="560" :y="120" :scale="0.68" state="hot" labelPos="none" />
<text x="610" y="117" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 2</text>
<text x="610" y="135" fill="#f87171" style="font-size: 12px" font-weight="600">Unhealthy</text>

<ScGlyph kind="app" :x="560" :y="195" :scale="0.68" state="ok" labelPos="none" />
<text x="610" y="192" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 3</text>
<text x="610" y="210" fill="#34d399" style="font-size: 12px" font-weight="600">Healthy</text>
</g>

<g class="sc-in" style="--d:.58s">
<rect x="760" y="85" width="140" height="70" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="830" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Traffic goes</text>
<text x="830" y="136" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">to healthy</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید یکی از سرورهای ⁨Backend⁩ از کار می‌افته. اگر ⁨Load Balancer⁩ بتونه این موضوع رو تشخیص بده، می‌تونه ارسال ترافیک به اون سرور رو متوقف کنه و درخواست‌ها رو به سرورهای سالم هدایت کنه.

این یکی از پایه‌های ⁨High Availability⁩ با چند instance هست: خرابی یک ⁨Backend⁩ لزوماً به معنای از دسترس خارج شدن کل سرویس نیست. البته این به این معنی نیست که هر نوع خرابی به‌صورت جادویی حل می‌شه؛ اگر همه‌ی سرورها هم‌زمان از کار بیفتن، یا اگر خودِ ⁨Load Balancer⁩ SPOF باشه، هنوز مشکل داریم. ولی برای از کار افتادن یک نود تکی، این الگو خیلی مؤثره.

در اسلاید بعد می‌بینیم که تغییر دادن خودِ pool سرورها هم بدون تغییر endpoint کلاینت ممکنه.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Elastic Pool</div>

# Change the Backend Pool, Keep the Endpoint

<div class="sc-lead">Add or remove servers as traffic changes — the <b>client endpoint stays the same</b>.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="16" y="12" width="430" height="196" rx="18" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="36" y="38" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1.1">BEFORE</text>
<rect x="200" y="22" width="220" height="28" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.2" />
<text x="310" y="41" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700" class="sc-mono">api.example.com</text>
<ScGlyph kind="lb" :x="100" :y="120" :scale="0.58" label="LB" :labelSize="11" />
<ScArrow :x1="135" :y1="105" :x2="240" :y2="80" color="#a5b4fc" :width="2" />
<ScArrow :x1="135" :y1="135" :x2="240" :y2="155" color="#a5b4fc" :width="2" />
<ScGlyph kind="app" :x="290" :y="75" :scale="0.5" labelPos="none" />
<text x="330" y="80" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Server 1</text>
<ScGlyph kind="app" :x="290" :y="155" :scale="0.5" labelPos="none" />
<text x="330" y="160" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Server 2</text>
</g>

<g class="sc-in" style="--d:.3s">
<rect x="474" y="12" width="430" height="196" rx="18" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
<text x="494" y="38" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.1">AFTER</text>
<rect x="660" y="22" width="220" height="28" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.2" />
<text x="770" y="41" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700" class="sc-mono">api.example.com</text>
<ScGlyph kind="lb" :x="545" :y="120" :scale="0.52" label="LB" :labelSize="11" />
<ScArrow :x1="580" :y1="95" :x2="680" :y2="70" color="#5eead4" :width="2" />
<ScArrow :x1="580" :y1="110" :x2="680" :y2="100" color="#5eead4" :width="2" />
<ScArrow :x1="580" :y1="130" :x2="680" :y2="140" color="#5eead4" :width="2" />
<ScArrow :x1="580" :y1="145" :x2="680" :y2="175" color="#f4c14a" :width="2" dashed />
<ScGlyph kind="app" :x="720" :y="68" :scale="0.42" labelPos="none" />
<text x="755" y="73" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S1</text>
<ScGlyph kind="app" :x="720" :y="100" :scale="0.42" labelPos="none" />
<text x="755" y="105" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S2</text>
<ScGlyph kind="app" :x="720" :y="132" :scale="0.42" labelPos="none" />
<text x="755" y="137" fill="#eaf0f8" style="font-size: 12px" font-weight="700">S3</text>
<ScGlyph kind="app" :x="720" :y="168" :scale="0.42" state="dim" labelPos="none" />
<text x="755" y="173" fill="#93a6bd" style="font-size: 12px" font-weight="700">S4 out</text>
</g>
</svg>

<div class="sc-chips mt-1">
<span class="sc-chip good" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Add servers</span>
<span class="sc-chip gold" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Remove servers</span>
<span class="sc-chip teal" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Client endpoint stays the same</span>
</div>

<!--
<div dir="rtl">

یکی از مزیت‌های خیلی کاربردی ⁨Load Balancer⁩ اینه که می‌تونید سرورهای ⁨Backend⁩ رو اضافه یا حذف کنید، بدون اینکه endpoint سمت کلاینت عوض بشه.

مثلاً وقتی ترافیک بالا می‌ره، سرور جدید به pool اضافه می‌کنید؛ وقتی ترافیک کم می‌شه یا می‌خواید یک سرور رو برای نگهداری خارج کنید، اون رو از pool برمی‌دارید. کلاینت‌ها همچنان به همون آدرس منطقی—مثلاً همون دامنه‌ای که به ⁨Load Balancer⁩ اشاره می‌کنه—وصل می‌شن و لازم نیست بدونن پشت صحنه چند instance فعاله.

پس تا اینجا دیدیم ⁨Load Balancer⁩ برای مقیاس‌پذیری افقی، در دسترس بودن بهتر، استفاده‌ی بهتر از ظرفیت، و تغییر انعطاف‌پذیر pool سرورها مفیده. حالا سؤال بعدی اینه: وقتی چند سرور سالم داریم، کدوم‌شون انتخاب می‌شه؟

</div>
-->

---
layout: default
class: sc
section: Selection
---

<div class="sc-kicker">Backend Selection</div>

# Choosing a Backend

<div class="sc-lead">The load balancer picks a server with a selection algorithm — details come later.</div>

<div class="sc-grid-2 mt-3">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(94,234,212,0.45); padding: 1.3rem 1.4rem">
<div class="sc-chip teal" style="font-size: 0.85rem">Common algorithm</div>
<div class="sc-card-title mt-3" style="font-size: 1.7rem; color: #99f6e4">Round Robin</div>
<div class="sc-card-sub" style="font-size: 1.05rem; margin-top: 0.6rem">One common way to rotate across backends.</div>
</div>

<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(244,193,74,0.45); padding: 1.3rem 1.4rem">
<div class="sc-chip gold" style="font-size: 0.85rem">Common algorithm</div>
<div class="sc-card-title mt-3" style="font-size: 1.7rem; color: #fde68a">Least Connections</div>
<div class="sc-card-sub" style="font-size: 1.05rem; margin-top: 0.6rem">Another common way to choose among backends.</div>
</div>
</div>

<div class="sc-chips mt-5 justify-center">
<span class="sc-chip" style="font-size: 1.05rem">Algorithm details: next lesson</span>
</div>

<!--
<div dir="rtl">

⁨Load Balancer⁩ برای انتخاب ⁨Backend⁩ از یک الگوریتم استفاده می‌کنه. دو تا از رایج‌ترین‌ها ⁨Round Robin⁩ و ⁨Least Connections⁩ هستن.

در این جلسه وارد جزئیات مکانیک این الگوریتم‌ها نمی‌شیم؛ اون‌ها موضوع درس بعدی هستن. همین‌قدر بدونید که پشت هر درخواست، یک قانون انتخاب وجود داره که مشخص می‌کنه کدوم سرور سالم باید کار رو بگیره.

ولی قبل از اینکه عمیق‌تر بریم، یک فرض مهم وجود داره: اینکه سرورها چه شکلی با وضعیت یا ⁨State⁩ رفتار می‌کنن. اگر سرورها ⁨Stateless⁩ باشن، توزیع درخواست‌ها خیلی ساده‌تره. اسلاید بعدی همین ایده رو روشن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Stateless Design</div>

# Stateless Servers

<div class="sc-lead"><b>Any request → any healthy server</b> — no local dependency on previous requests.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="80" :y="115" :scale="0.72" label="Same client" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.22s">
<ScArrow :x1="125" :y1="95" :x2="250" :y2="45" color="#5eead4" :width="2.2" flow label="Req 1" :ly="-12" :labelSize="11" />
<ScArrow :x1="125" :y1="115" :x2="250" :y2="115" color="#f4c14a" :width="2.2" flow label="Req 2" :ly="-12" :labelSize="11" />
<ScArrow :x1="125" :y1="135" :x2="250" :y2="185" color="#a5b4fc" :width="2.2" flow label="Req 3" :ly="16" :labelSize="11" />
</g>

<g class="sc-in" style="--d:.38s">
<ScGlyph kind="lb" :x="310" :y="115" :scale="0.75" label="Load Balancer" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.5s">
<ScArrow :x1="360" :y1="85" :x2="500" :y2="45" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="370" :y1="115" :x2="500" :y2="115" color="#f4c14a" :width="2.2" flow />
<ScArrow :x1="360" :y1="145" :x2="500" :y2="185" color="#a5b4fc" :width="2.2" flow />
<ScGlyph kind="app" :x="560" :y="45" :scale="0.65" labelPos="none" />
<text x="610" y="42" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 1</text>
<text x="610" y="60" fill="#5eead4" style="font-size: 12px" font-weight="600">Req 1</text>
<ScGlyph kind="app" :x="560" :y="115" :scale="0.65" labelPos="none" />
<text x="610" y="112" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 2</text>
<text x="610" y="130" fill="#f4c14a" style="font-size: 12px" font-weight="600">Req 2</text>
<ScGlyph kind="app" :x="560" :y="185" :scale="0.65" labelPos="none" />
<text x="610" y="182" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Server 3</text>
<text x="610" y="200" fill="#a5b4fc" style="font-size: 12px" font-weight="600">Req 3</text>
</g>
</svg>

<!--
<div dir="rtl">

سرور ⁨Stateless⁩ یعنی سروری که می‌تونه هر درخواستی رو بدون وابستگی به اطلاعات محلیِ درخواست‌های قبلی همون کاربر پردازش کنه. یعنی اگر درخواست اول به Server 1 بره و درخواست بعدی به Server 2، مشکلی پیش نمیاد؛ چون هیچ‌کدوم برای فهمیدن وضعیت کاربر به حافظه‌ی محلی خودش متکی نیستن.

این ویژگی، ⁨Load Balancing⁩، مقیاس‌پذیری، و بازیابی بعد از خرابی رو خیلی ساده‌تر می‌کنه. هر سرور سالمی می‌تونه جایگزین سرور دیگری بشه، و لازم نیست نگران این باشیم که «وضعیت کاربر روی کدوم ماشین بود».

اما همه‌ی سیستم‌ها از اول این‌طور طراحی نمی‌شن. وقتی session روی حافظه‌ی محلی یک سرور نگه داشته بشه، داستان عوض می‌شه.

</div>
-->

---
layout: default
class: sc
section: State
---

<div class="sc-kicker">Session Affinity</div>

# Stateful Sessions and Sticky Sessions

<div class="sc-lead">Local session memory breaks free routing — <b>session affinity</b> can pin a client to one server.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="60" :y="90" :scale="0.6" label="User" :labelSize="11" />
<ScArrow :x1="100" :y1="90" :x2="185" :y2="90" color="#5eead4" :width="2.2" flow />
<ScGlyph kind="lb" :x="230" :y="90" :scale="0.62" label="LB" :labelSize="11" />
</g>

<g class="sc-in" style="--d:.28s">
<ScArrow :x1="275" :y1="75" :x2="360" :y2="50" color="#f4c14a" :width="2.2" flow />
<path d="M275 110 Q320 160 370 150" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
<text x="300" y="158" fill="#fde68a" style="font-size: 11px" font-weight="700">affinity</text>

<rect x="380" y="16" width="240" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="500" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Server 1</text>
<text x="500" y="68" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Session in memory</text>
<text x="500" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Sticky target</text>

<ScGlyph kind="app" :x="420" :y="160" :scale="0.5" state="dim" labelPos="none" />
<text x="455" y="157" fill="#93a6bd" style="font-size: 12px" font-weight="700">Server 2</text>
<text x="455" y="174" fill="#64748b" style="font-size: 11px">No session</text>

<ScGlyph kind="app" :x="560" :y="160" :scale="0.5" state="dim" labelPos="none" />
<text x="595" y="157" fill="#93a6bd" style="font-size: 12px" font-weight="700">Server 3</text>
<text x="595" y="174" fill="#64748b" style="font-size: 11px">No session</text>
</g>

<g class="sc-in" style="--d:.48s">
<rect x="660" y="16" width="240" height="90" rx="14" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="780" y="45" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="800">IF NO AFFINITY</text>
<text x="780" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Next request</text>
<text x="780" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">reaches Server 2?</text>
</g>
</svg>

<div class="sc-chips mt-1">
<span class="sc-chip gold" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Session affinity (sticky sessions)</span>
<span class="sc-chip teal" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Prefer shared state when possible</span>
</div>

<!--
<div dir="rtl">

یک سرور ⁨Stateful⁩ ممکنه session کاربر رو در حافظه‌ی محلی خودش نگه داره. اگر درخواست بعدی همون کاربر به سرور دیگری برسه، اون سرور ممکنه از session خبر نداشته باشه—و تجربه کاربر خراب می‌شه.

یکی از راه‌حل‌ها ⁨Session Affinity⁩ یا همون ⁨Sticky Sessions⁩ هست: ⁨Load Balancer⁩ تلاش می‌کنه درخواست‌های یک کاربر رو به همون سروری بفرسته که session رو داره. این کار مشکل رو موقتاً کم می‌کنه، اما وابستگی به یک سرور خاص رو نگه می‌داره و مقیاس‌پذیری و بازیابی خرابی رو سخت‌تر می‌کنه.

به همین خاطر، در حالت کلی سرورهای اپلیکیشن ⁨Stateless⁩ ترجیح داده می‌شن. وضعیت اشتراکی رو می‌شه به دیتابیس، ⁨Cache⁩، یا فضای ذخیره‌سازی توزیع‌شده منتقل کرد تا هر سرور سالمی بتونه هر درخواستی رو جواب بده. حالا بریم سراغ اینکه ⁨Load Balancer⁩ اصلاً از کجا می‌فهمه یک سرور سالمه یا نه.

</div>
-->

---
layout: default
class: sc
section: Health
---

<div class="sc-kicker">Health Checks</div>

# Health Checks Keep Unhealthy Servers Out

<div class="sc-lead">Periodic checks decide who stays in the pool — and who can return after recovery.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="20" y="30" width="190" height="90" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="115" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Periodic check</text>
<text x="115" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Probe the backend</text>
</g>

<g class="sc-in" style="--d:.22s">
<ScArrow :x1="220" :y1="75" :x2="255" :y2="75" color="#5eead4" :width="2.3" />
<rect x="265" y="16" width="210" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="370" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Healthy → In pool</text>
<text x="370" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Receives traffic</text>
</g>

<g class="sc-in" style="--d:.34s">
<rect x="265" y="88" width="210" height="58" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
<text x="370" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Repeated failures</text>
<text x="370" y="132" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">→ Out of pool</text>
</g>

<g class="sc-in" style="--d:.48s">
<ScArrow :x1="485" :y1="117" :x2="525" :y2="117" color="#f4c14a" :width="2.3" />
<rect x="535" y="30" width="210" height="90" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="640" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Recovery → Recheck</text>
<text x="640" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">May rejoin the pool</text>
</g>

<g class="sc-in" style="--d:.6s">
<path d="M640 130 Q640 195 115 195 Q115 130 115 125" fill="none" stroke="#93a6bd" stroke-width="2" stroke-dasharray="6 5" />
<text x="380" y="218" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Background checks continue</text>
</g>

<g class="sc-in" style="--d:.72s">
<ScGlyph kind="lb" :x="820" :y="75" :scale="0.62" label="LB" :labelSize="11" />
<text x="820" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">e.g. GET /health</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Health Check⁩ها به‌صورت دوره‌ای سرورهای ⁨Backend⁩ رو تست می‌کنن. یک بررسی ساده ممکنه درخواست به مسیر `/health` باشه. اگر سرور چند بار پشت‌سرهم در این بررسی‌ها شکست بخوره، می‌تونه ⁨Unhealthy⁩ علامت بخوره و از pool خارج بشه تا دیگه ترافیک جدید نگیره.

اما داستان اینجا تموم نمی‌شه. ⁨Load Balancer⁩ معمولاً همچنان اون سرور رو چک می‌کنه، و اگر بعد از بازیابی دوباره سالم به نظر برسه، ممکنه دوباره به pool برگرده. یعنی چرخه‌ی کامل اینه: بررسی دوره‌ای، ماندن در pool اگر سالم باشه، خروج بعد از شکست‌های مکرر، و امکان بازگشت بعد از recovery.

البته همه‌ی ⁨Health Check⁩ها یکسان نیستن. بعضی فقط می‌گن سرور جواب می‌ده؛ بعضی عمیق‌تر نگاه می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Health
---

<div class="sc-kicker">Check Depth</div>

# Simple Checks vs. Detailed Checks

<div class="sc-lead">Both ask “is this backend usable?” — they just verify different things.</div>

<div class="sc-grid-2 mt-3">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(94,234,212,0.45); padding: 1.35rem 1.4rem">
<div class="sc-chip teal" style="font-size: 0.85rem">Simple</div>
<div class="sc-card-title mt-3" style="color: #99f6e4">HTTP response</div>
<div class="sc-card-sub" style="margin-top: 0.75rem; font-size: 1.15rem; color: #eaf0f8">
<span class="sc-mono" style="color: #5eead4">GET /health</span> returns 200
</div>
<div class="mt-4 text-sm muted">Verifies the server responds to an HTTP request.</div>
</div>

<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(244,193,74,0.45); padding: 1.35rem 1.4rem">
<div class="sc-chip gold" style="font-size: 0.85rem">Detailed</div>
<div class="sc-card-title mt-3" style="color: #fde68a">Critical dependency reachable</div>
<div class="sc-card-sub" style="margin-top: 0.75rem; font-size: 1.15rem; color: #eaf0f8">
Database query succeeds
</div>
<div class="mt-4 text-sm muted">Verifies the app can reach a critical dependency.</div>
</div>
</div>

<!--
<div dir="rtl">

یک ⁨Health Check⁩ ساده معمولاً فقط بررسی می‌کنه که سرور به یک درخواست ⁨HTTP⁩ پاسخ می‌ده؛ مثلاً `GET /health` کد ۲۰۰ برمی‌گردونه. این به ما می‌گه فرآیند سرور زنده‌ست و به درخواست‌ها جواب می‌ده.

یک بررسی دقیق‌تر می‌تونه مطمئن بشه که خودِ اپلیکیشن به وابستگی‌های حیاتی‌ش—مثل دیتابیس—هم دسترسی داره. مثلاً ممکنه یک query ساده به دیتابیس موفق باشه.

تفاوت این دو در چیزیه که تأیید می‌کنن: یکی زنده‌بودن پاسخ‌گویی سرور رو می‌بینه، دیگری آمادگی واقعی‌تر اپلیکیشن برای انجام کار مفید رو. حالا که فهمیدیم ⁨Load Balancer⁩ چطور سرور سالم رو نگه می‌داره، بریم سراغ این‌که اصلاً در کدوم لایه از شبکه تصمیم مسیریابی گرفته می‌شه.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Transport Layer</div>

# Layer 4: Route on Network Information

<div class="sc-lead"><b>Transport layer</b> decisions use IP, protocol, and ports — not the application payload.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="20" width="430" height="200" rx="18" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="2" />
<text x="50" y="50" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1.1">WHAT LAYER 4 CAN SEE</text>

<rect x="50" y="70" width="390" height="42" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.5" />
<text x="245" y="88" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">IP addresses · TCP or UDP · Ports</text>
<text x="245" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Transport-layer fields only</text>

<rect x="50" y="128" width="390" height="72" rx="8" fill="rgba(148,163,184,0.08)" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4" />
<text x="245" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">Application payload</text>
<text x="245" y="180" text-anchor="middle" fill="#64748b" style="font-size: 12px" class="sc-mono">e.g. /video — encrypted / not inspected</text>
</g>

<g class="sc-in" style="--d:.3s">
<rect x="490" y="20" width="400" height="200" rx="18" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="510" y="50" fill="#93a6bd" style="font-size: 12px" font-weight="800" letter-spacing="1.1">TRAITS</text>

<rect x="510" y="70" width="360" height="36" rx="10" fill="rgba(94,234,212,0.1)" stroke="rgba(94,234,212,0.35)" stroke-width="1.4" />
<text x="690" y="93" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Generally fast</text>

<rect x="510" y="118" width="360" height="36" rx="10" fill="rgba(165,180,252,0.1)" stroke="rgba(165,180,252,0.35)" stroke-width="1.4" />
<text x="690" y="141" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Protocols beyond HTTP</text>

<rect x="510" y="166" width="360" height="36" rx="10" fill="rgba(248,113,113,0.08)" stroke="rgba(248,113,113,0.3)" stroke-width="1.2" />
<text x="690" y="189" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="600">Payload not inspected</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Layer 4 Load Balancing⁩ در لایه‌ی انتقال یا ⁨Transport Layer⁩ کار می‌کنه. برای تصمیم‌گیری می‌تونه از آدرس‌های ⁨IP⁩ مبدأ و مقصد، پروتکل ⁨TCP⁩ یا ⁨UDP⁩، و شماره‌ی پورت‌ها استفاده کنه. اما داده‌ی لایه‌ی اپلیکیشن رو باز نمی‌کنه و بازرسی نمی‌کنه.

به همین خاطر معمولاً سریعه و محدود به ⁨HTTP⁩ نیست؛ می‌تونه پروتکل‌های دیگر را هم پشتیبانی کند. نکته‌ی مهم اینه که جزئیات رمزگذاری‌شده‌ی اپلیکیشن—مثل مسیر ⁨URL⁩ای مثل `/video`—برای ⁨Layer 4⁩ دیده نمی‌شه. پس اگر فقط بر اساس اطلاعات شبکه مسیر بدیم، ممکنه درخواست به ⁨Backend⁩ای بره که مخصوص همون مسیر خاص نیست.

اگر بخوایم بر اساس محتوای خودِ درخواست ⁨HTTP⁩ تصمیم بگیریم، باید برویم سراغ ⁨Layer 7⁩.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Application Layer</div>

# Layer 7: Route on Application Information

<div class="sc-lead">Use <b>path, hostname, headers, cookies, and HTTP method</b> to choose where traffic goes.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="70" :y="105" :scale="0.65" label="Client" :labelSize="12" />
<ScArrow :x1="115" :y1="105" :x2="230" :y2="105" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="290" :y="105" :scale="0.78" label="L7 Load Balancer" :labelSize="12" />
</g>

<g class="sc-in" style="--d:.3s">
<ScArrow :x1="345" :y1="80" :x2="480" :y2="45" color="#a5b4fc" :width="2.2" flow />
<rect x="500" y="16" width="390" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="695" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800" class="sc-mono">/images</text>
<text x="695" y="68" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Image Service</text>

<ScArrow :x1="345" :y1="130" :x2="480" :y2="170" color="#f4c14a" :width="2.2" flow />
<rect x="500" y="140" width="390" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="695" y="169" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800" class="sc-mono">/payments</text>
<text x="695" y="192" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Payment Service</text>
</g>
</svg>

<div class="sc-chips mt-1">
<span class="sc-chip teal" style="font-size: 0.9rem; padding: 0.25rem 0.75rem">Path</span>
<span class="sc-chip gold" style="font-size: 0.9rem; padding: 0.25rem 0.75rem">Hostname</span>
<span class="sc-chip" style="font-size: 0.9rem; padding: 0.25rem 0.75rem">Headers</span>
<span class="sc-chip" style="font-size: 0.9rem; padding: 0.25rem 0.75rem">Cookies</span>
<span class="sc-chip" style="font-size: 0.9rem; padding: 0.25rem 0.75rem">HTTP method</span>
</div>

<!--
<div dir="rtl">

⁨Layer 7 Load Balancing⁩ در لایه‌ی اپلیکیشن کار می‌کنه و می‌تونه از اطلاعات سطح ⁨HTTP⁩ یا ⁨HTTPS⁩ استفاده کنه: مسیر ⁨URL⁩، ⁨Hostname⁩، ⁨Header⁩ها، ⁨Cookie⁩ها، و متد ⁨HTTP⁩.

برای مثال، می‌تونه درخواست‌های `/images` رو به ⁨Image Service⁩ بفرسته و درخواست‌های `/payments` رو به ⁨Payment Service⁩. این همون ⁨Content-Based Routing⁩ هست: تصمیم بر اساس خودِ محتوای درخواست اپلیکیشنی گرفته می‌شه.

البته این آگاهی از اپلیکیشن هزینه‌ای هم داره؛ معمولاً پردازش بیشتری نسبت به ⁨Layer 4⁩ برای هر درخواست لازم است، چون باید درخواست فهمیده بشه. اسلاید بعدی این دو لایه را کنار هم می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Side-by-Side</div>

# Layer 4 vs. Layer 7

<div class="sc-lead">Different layers, different information, different trade-offs — neither is universally better.</div>

<div class="sc-grid-2 mt-3">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(244,193,74,0.45); padding: 1.25rem 1.35rem">
<div class="sc-chip gold" style="font-size: 0.85rem">Layer 4</div>
<div class="sc-card-title mt-3" style="color: #fde68a; font-size: 1.45rem">Transport layer</div>
<div class="mt-4 flex flex-col gap-2.5" style="font-size: 1.1rem; font-weight: 600; color: #eaf0f8">
<div>IP / protocol / port</div>
<div style="color: #99f6e4">Fast, protocol-agnostic</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(94,234,212,0.45); padding: 1.25rem 1.35rem">
<div class="sc-chip teal" style="font-size: 0.85rem">Layer 7</div>
<div class="sc-card-title mt-3" style="color: #99f6e4; font-size: 1.45rem">Application layer</div>
<div class="mt-4 flex flex-col gap-2.5" style="font-size: 1.1rem; font-weight: 600; color: #eaf0f8">
<div>Path / host / headers / cookies / method</div>
<div style="color: #fde68a">Smarter routing, more processing</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

پس خلاصه‌ی تفاوت اینه: ⁨Layer 4⁩ در لایه‌ی انتقال کار می‌کنه، با ⁨IP⁩ و پروتکل و پورت تصمیم می‌گیره، و معمولاً سریع و مستقل از پروتکل اپلیکیشن است. ⁨Layer 7⁩ در لایه‌ی اپلیکیشن کار می‌کنه، از مسیر و host و header و cookie و method استفاده می‌کنه، مسیریابی هوشمندتری می‌دهد، ولی پردازش بیشتری هم دارد.

هیچ‌کدام به‌صورت مطلق بهتر نیستند؛ انتخاب به این بستگی دارد که برای تصمیم مسیریابی به چه اطلاعاتی نیاز دارید و چقدر می‌خواهید روی محتوای درخواست کار کنید. حالا یک قابلیت مهم دیگر را ببینیم که اغلب روی همین ⁨Load Balancer⁩ انجام می‌شود: ⁨TLS Termination⁩.

</div>
-->

---
layout: default
class: sc
section: TLS
---

<div class="sc-kicker">Encryption Boundary</div>

# TLS Termination at the Load Balancer

<div class="sc-lead">Client HTTPS ends at the load balancer — internal traffic may stay encrypted or not.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="60" :y="90" :scale="0.62" label="Client" :labelSize="12" />
<ScArrow :x1="100" :y1="90" :x2="210" :y2="90" color="#5eead4" :width="2.4" flow />
<text x="155" y="74" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Client HTTPS</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="220" y="28" width="280" height="130" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="lb" :x="360" :y="75" :scale="0.68" labelPos="none" />
<text x="360" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">TLS termination</text>
<text x="360" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="600">Handshake · decrypt</text>
</g>

<g class="sc-in" style="--d:.45s">
<ScArrow :x1="510" :y1="60" :x2="610" :y2="45" color="#a5b4fc" :width="2.1" />
<ScArrow :x1="510" :y1="110" :x2="610" :y2="140" color="#f4c14a" :width="2.1" />
<ScGlyph kind="app" :x="670" :y="40" :scale="0.55" labelPos="none" />
<text x="715" y="37" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Backend</text>
<text x="715" y="55" fill="#a5b4fc" style="font-size: 11px" font-weight="600">HTTP</text>
<ScGlyph kind="app" :x="670" :y="140" :scale="0.55" labelPos="none" />
<text x="715" y="137" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Backend</text>
<text x="715" y="155" fill="#f4c14a" style="font-size: 11px" font-weight="600">Encrypted again</text>
</g>
</svg>

<div class="sc-chips mt-1">
<span class="sc-chip teal" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Centralized certificates</span>
<span class="sc-chip gold" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Less TLS work on backends</span>
<span class="sc-chip" style="font-size: 0.95rem; padding: 0.28rem 0.8rem">Consistent configuration</span>
</div>

<!--
<div dir="rtl">

⁨TLS Termination⁩ یعنی اتصال ⁨TLS⁩ سمت کلاینت روی ⁨Load Balancer⁩ تمام می‌شود: ⁨Load Balancer⁩ ⁨Handshake⁩ را انجام می‌دهد، درخواست را رمزگشایی می‌کند، و بعد آن را به ⁨Backend⁩ می‌فرستد.

این کار چند مزیت دارد: مدیریت Certificateها متمرکز می‌شود، کار رمزنگاری روی سرورهای ⁨Backend⁩ کمتر می‌شود، و پیکربندی یکدست‌تر می‌ماند. بعد از termination، ترافیک داخلی می‌تواند روی شبکه‌ی مورد اعتماد به‌صورت ⁨HTTP⁩ برود، یا دوباره بین ⁨Load Balancer⁩ و ⁨Backend⁩ رمزگذاری شود.

نکته‌ی مهم: ⁨TLS Termination⁩ فقط یعنی اتصال ⁨TLS⁩ سمت کلاینت این‌جا تمام شده؛ لزوماً به این معنی نیست که از این نقطه به بعد دیگر هیچ رمزنگاری‌ای وجود ندارد. حالا به موضوعی برویم که هنگام خارج کردن یک سرور از سرویس خیلی مهم است: ⁨Connection Draining⁩.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Safe Removal</div>

# Connection Draining

<div class="sc-lead"><b>Stop new requests</b>, let existing work finish, then remove the server safely.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="60" :y="110" :scale="0.62" label="Clients" :labelSize="11" />
<ScArrow :x1="100" :y1="110" :x2="200" :y2="110" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="250" :y="110" :scale="0.7" label="Load Balancer" :labelSize="11" />
</g>

<g class="sc-in" style="--d:.28s">
<ScArrow :x1="300" :y1="85" :x2="430" :y2="40" color="#34d399" :width="2.2" flow />
<ScArrow :x1="300" :y1="135" :x2="430" :y2="185" color="#34d399" :width="2.2" flow />
<path d="M300 110 H410" stroke="#f87171" stroke-width="2.1" stroke-dasharray="6 5" />
<text x="345" y="98" fill="#fecaca" style="font-size: 11px" font-weight="700">no new</text>
</g>

<g class="sc-in" style="--d:.42s">
<ScGlyph kind="app" :x="490" :y="40" :scale="0.6" state="ok" labelPos="none" />
<text x="535" y="45" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Server 1</text>

<rect x="430" y="85" width="150" height="55" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
<text x="505" y="108" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Server 2</text>
<text x="505" y="126" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Draining</text>

<ScGlyph kind="app" :x="490" :y="185" :scale="0.6" state="ok" labelPos="none" />
<text x="535" y="190" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Server 3</text>
</g>

<g class="sc-in" style="--d:.58s">
<rect x="660" y="60" width="230" height="100" rx="14" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="775" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Finish existing work</text>
<text x="775" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Long-running requests</text>
<text x="775" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">WebSockets</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Connection Draining⁩ یعنی وقتی می‌خواهید یک سرور را از سرویس خارج کنید، دیگر درخواست جدید به آن نفرستید، اما به درخواست‌ها یا اتصال‌های فعلی‌اش اجازه بدهید تمام شوند؛ بعد سرور را به‌صورت ایمن حذف کنید.

اگر سرور را ناگهانی قطع کنید، کارهای نیمه‌کاره ممکن است خراب شوند—مخصوصاً برای درخواست‌های طولانی یا اتصال‌های ماندگار مثل ⁨WebSocket⁩ها. با draining، Server 2 در حالت ⁨Draining⁩ است: ترافیک جدید به Server 1 و Server 3 می‌رود، و کارهای باقی‌مانده روی Server 2 فرصت تمام شدن پیدا می‌کنند.

پس تا اینجا هم ⁨Backend⁩ها را محافظت کردیم و هم خروج ایمن را دیدیم. اما خودِ ⁨Load Balancer⁩ چطور؟ اگر فقط یکی داشته باشیم، خودش می‌تواند ⁨Single Point of Failure⁩ جدید شود.

</div>
-->

---
layout: default
class: sc
section: Redundancy
---

<div class="sc-kicker">LB High Availability</div>

# Make the Load Balancer Highly Available

<div class="sc-lead">The load balancer itself needs redundancy — or it becomes the new SPOF.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="16" y="12" width="290" height="206" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
<text x="161" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="0.8">ACTIVE-ACTIVE</text>
<ScGlyph kind="lb" :x="100" :y="105" :scale="0.58" state="ok" label="LB A" :labelSize="11" />
<ScGlyph kind="lb" :x="220" :y="105" :scale="0.58" state="ok" label="LB B" :labelSize="11" />
<text x="161" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Both serve traffic</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="322" y="12" width="290" height="206" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
<text x="467" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="0.8">ACTIVE-PASSIVE</text>
<ScGlyph kind="lb" :x="400" :y="105" :scale="0.58" state="ok" label="Active" :labelSize="11" />
<ScGlyph kind="lb" :x="530" :y="105" :scale="0.58" state="dim" label="Standby" :labelSize="11" />
<text x="467" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Standby takes over</text>
</g>

<g class="sc-in" style="--d:.45s">
<rect x="628" y="12" width="276" height="206" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="2" />
<text x="766" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800" letter-spacing="0.8">MANAGED CLOUD</text>
<rect x="668" y="80" width="196" height="64" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="766" y="106" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="800">One logical</text>
<text x="766" y="126" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="800">endpoint</text>
<text x="766" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Redundancy handled for you</text>
</g>
</svg>

<!--
<div dir="rtl">

اگر فقط یک ⁨Load Balancer⁩ داشته باشید، خودش می‌تواند به یک ⁨Single Point of Failure⁩ جدید تبدیل شود. برای همین خودِ لایه‌ی ⁨Load Balancing⁩ هم به redundancy نیاز دارد.

در الگوی ⁨Active-Active⁩، چند ⁨Load Balancer⁩ هم‌زمان ترافیک را سرو می‌کنند؛ اگر یکی از کار بیفتد، بقیه ادامه می‌دهند. در الگوی ⁨Active-Passive⁩، یکی فعال است و دیگری در حالت آماده‌باش منتظر می‌ماند تا در صورت نیاز کار را تحویل بگیرد.

در سرویس‌های مدیریت‌شده‌ی ابری، بخش زیادی از این redundancy پشت یک endpoint منطقی واحد مدیریت می‌شود؛ یعنی شما معمولاً با یک آدرس منطقی کار می‌کنید و زیرساخت ابری جزئیات افزونگی را تا حد زیادی از دید شما پنهان می‌کند. حالا ببینیم در دنیای واقعی با چه فناوری‌هایی به این قابلیت‌ها می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Ecosystem
---

<div class="sc-kicker">Tools &amp; Platforms</div>

# Common Load Balancing Technologies

<div class="sc-lead">Different products — the same core ideas.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.05rem">
<div class="sc-card-title" style="font-size: 1.2rem; color: #99f6e4">NGINX</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Reverse proxy / Layer 7</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 1rem 1.05rem">
<div class="sc-card-title" style="font-size: 1.2rem; color: #fde68a">HAProxy</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Layer 4 and Layer 7</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 1rem 1.05rem">
<div class="sc-card-title" style="font-size: 1.2rem; color: #c7d2fe">Envoy</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Microservices / service meshes</div>
</div>
</div>

<div class="sc-grid-2 mt-3" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.34s; padding: 1rem 1.15rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #99f6e4">Cloud</div>
<div class="sc-card-sub" style="font-size: 1rem; color: #eaf0f8; margin-top: 0.45rem">
AWS ALB / NLB · Google Cloud · Azure
</div>
<div class="mt-2 text-sm muted">ALB is Layer 7 · NLB is Layer 4</div>
</div>
<div class="sc-card sc-in" style="--d:.42s; padding: 1rem 1.15rem; border-color: rgba(244,193,74,0.35)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #fde68a">Kubernetes</div>
<div class="sc-card-sub" style="font-size: 1rem; color: #eaf0f8; margin-top: 0.45rem">
Services · Ingress · Gateways
</div>
</div>
</div>

<!--
<div dir="rtl">

در عمل با چند خانواده‌ی فناوری روبه‌رو می‌شوید. ⁨NGINX⁩ اغلب به‌عنوان ⁨Reverse Proxy⁩ و در ⁨Layer 7⁩ دیده می‌شود. ⁨HAProxy⁩ برای ⁨Layer 4⁩ و ⁨Layer 7⁩ شناخته شده است. ⁨Envoy⁩ بیشتر در فضای میکروسرویس‌ها و ⁨Service Mesh⁩ها مطرح است.

در ابر، سرویس‌های مدیریت‌شده‌ای مثل ⁨AWS Application Load Balancer⁩ در ⁨Layer 7⁩ و ⁨AWS Network Load Balancer⁩ در ⁨Layer 4⁩ وجود دارند، و سرویس‌های مشابهی در ⁨Google Cloud⁩ و ⁨Azure⁩ هم هست. در ⁨Kubernetes⁩ هم با ⁨Service⁩ها، ⁨Ingress Controller⁩ها و ⁨Gateway⁩ها سروکار دارید.

اسم‌ها فرق می‌کنند، اما ایده‌ی زیرین یکی است: ترافیک را بگیر، ⁨Backend⁩ سالم را انتخاب کن، و درخواست‌ها را توزیع کن. اسلاید آخر همین ایده‌ی مرکزی را جمع‌بندی می‌کند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# The Core Idea

<div class="sc-lead"><b>Receive traffic</b> → <b>choose a healthy backend</b> → <b>distribute requests</b>.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="70" :y="75" :scale="0.58" label="Clients" :labelSize="11" />
<ScArrow :x1="110" :y1="75" :x2="220" :y2="75" color="#5eead4" :width="2.3" flow />
<ScGlyph kind="lb" :x="280" :y="75" :scale="0.7" label="Load Balancer" :labelSize="11" />
<ScArrow :x1="330" :y1="55" :x2="460" :y2="30" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="340" :y1="75" :x2="460" :y2="75" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="330" :y1="95" :x2="460" :y2="120" color="#a5b4fc" :width="2" flow />
<ScGlyph kind="app" :x="510" :y="30" :scale="0.48" labelPos="none" />
<text x="550" y="35" fill="#34d399" style="font-size: 12px" font-weight="700">Healthy</text>
<ScGlyph kind="app" :x="510" :y="75" :scale="0.48" labelPos="none" />
<text x="550" y="80" fill="#34d399" style="font-size: 12px" font-weight="700">Healthy</text>
<ScGlyph kind="app" :x="510" :y="120" :scale="0.48" labelPos="none" />
<text x="550" y="125" fill="#34d399" style="font-size: 12px" font-weight="700">Healthy</text>
</g>

<g class="sc-in" style="--d:.35s">
<rect x="680" y="30" width="220" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="790" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Receive</text>
<text x="790" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Choose healthy</text>
<text x="790" y="108" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Distribute</text>
</g>
</svg>

<div class="sc-card mt-2 sc-in" style="--d:.5s; border-color: rgba(94,234,212,0.4); padding: 0.75rem 1.1rem">
<div style="font-size: 1.05rem; font-weight: 700; color: #99f6e4">What state must leave an application server to make scaling easier?</div>
</div>

<!--
<div dir="rtl">

بیایید جمع‌بندی کنیم. ⁨Load Balancer⁩ ترافیک را دریافت می‌کند، یک ⁨Backend⁩ سالم انتخاب می‌کند، و درخواست‌ها را بین چند instance توزیع می‌کند. از دید کلاینت یک endpoint است؛ از دید سیستم، راهی برای مقیاس‌پذیری افقی، در دسترس بودن بهتر، استفاده‌ی بهتر از ظرفیت، و تغییر pool سرورها بدون تغییر آدرس کلاینت.

دیدیم که سرورهای ⁨Stateless⁩ توزیع و بازیابی را ساده‌تر می‌کنند، و اگر state لازم است بهتر است به‌صورت اشتراکی در دیتابیس، ⁨Cache⁩ یا ذخیره‌سازی توزیع‌شده باشد. ⁨Health Check⁩، تفاوت ⁨Layer 4⁩ و ⁨Layer 7⁩، ⁨TLS Termination⁩، ⁨Connection Draining⁩ و redundancy خودِ ⁨Load Balancer⁩ همگی روی همین ایده‌ی مرکزی سوار می‌شوند.

و سؤال پایانی برای فکر کردن: چه stateای باید از سرور اپلیکیشن خارج شود تا مقیاس‌پذیری ساده‌تر شود؟ روی این سؤال فکر کنید—و در جلسه‌های بعد، جزئیات الگوریتم‌های انتخاب ⁨Backend⁩ را دقیق‌تر بررسی می‌کنیم. ممنون که همراه بودید.

</div>
-->
