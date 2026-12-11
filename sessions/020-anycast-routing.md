---
theme: default
title: Anycast Routing
info: |
  Anycast Routing — System Design Fundamentals, Session 20.
  A Persian-narrated educational video covering shared service IPs, BGP and
  autonomous systems, routing-based “closest,” failover by route withdrawal,
  health checks and blackholing, UDP/TCP behavior, ECMP inside a location,
  limitations vs. DNS load balancing, and when anycast fits.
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
  ogTitle: Anycast Routing
  ogDescription: One service IP, many locations — selected by routing
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 44%">
<div class="sc-kicker">System Design Fundamentals · Session 20</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">Anycast Routing</h1>
<div class="mt-4 text-xl muted leading-snug">One service IP · many locations</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">One IP</span>
<span style="color: #d5e0ee">Shared service address</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Locations</span>
<span style="color: #d5e0ee">Tokyo · Frankfurt · Virginia</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">BGP</span>
<span style="color: #d5e0ee">Internet routing selects a destination</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 520 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="70" :y="170" :scale="0.62" label="Client" :labelSize="12" />
<text x="70" y="230" text-anchor="middle" fill="#5eead4" style="font-size: 12px" font-weight="700">203.0.113.10</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="110" :y1="150" :x2="210" :y2="70" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="110" :y1="170" :x2="210" :y2="170" color="#a5b4fc" :width="2.1" flow />
<ScArrow :x1="110" :y1="190" :x2="210" :y2="270" color="#3a4d68" :width="2" />
</g>
<g class="sc-in" style="--d:.38s">
<rect x="220" y="35" width="250" height="58" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="345" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Tokyo</text>
<text x="345" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same service IP</text>
<rect x="220" y="140" width="250" height="58" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="345" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Frankfurt</text>
<text x="345" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same service IP</text>
<rect x="220" y="245" width="250" height="58" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="345" y="270" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Virginia</text>
<text x="345" y="290" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same service IP</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی بیستم ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Anycast Routing⁩ ـه. یه ⁨IP⁩ سرویس، چندین مکان، و انتخاب مقصد توسط مسیریابی اینترنت.

توی مدل رایج‌تر، به هر مکان یه ⁨IP⁩ جدا می‌دید و با ⁨DNS⁩ تصمیم می‌گیرید کلاینت به کدوم منطقه بره. توی ⁨Anycast⁩ برعکسه. چند مکان همون ⁨IP⁩ سرویس رو تبلیغ می‌کنن، و لایه‌ی مسیریابی اینترنت مسیر رو انتخاب می‌کنه. منطق انتخاب منطقه توی کلاینت این کار رو نمی‌کنه.

پس ایده‌ی مرکزی اینه. از دید کلاینت یه آدرس واحد. از دید شبکه، چند مسیر ممکن به مکان‌های مختلف. توی ادامه می‌بینیم ⁨BGP⁩ چطور این انتخاب رو می‌سازه، ⁨Failover⁩ چطور کار می‌کنه، و این روش با ⁨DNS Load Balancing⁩ چه فرقی داره.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">DNS Region Selection</div>

# The Problem with DNS-Based Routing

<div class="sc-lead">DNS can pick a regional IP — but <b>cache</b> and <b>resolver location</b> limit how precise it is.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<ScGlyph kind="user" :x="90" :y="90" :scale="0.55" label="User in Japan" :labelSize="12" />
<ScArrow :x1="130" :y1="90" :x2="240" :y2="90" color="#7dd3fc" :width="2.2" flow />
<rect x="250" y="55" width="160" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="330" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DNS</text>
<text x="330" y="106" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">selects regional IP</text>
<ScArrow :x1="410" :y1="90" :x2="520" :y2="90" color="#5eead4" :width="2.2" flow />
<rect x="530" y="45" width="330" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="695" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Tokyo IP returned</text>
<text x="695" y="108" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Client connects to that address</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="40" y="170" width="420" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="250" y="200" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Cached answers can persist</text>
<text x="250" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Changes wait for TTL expiry</text>
<rect x="490" y="170" width="390" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="685" y="200" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Resolver ≠ user location</text>
<text x="685" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Region choice can miss the user</text>
</g>
</svg>

<!--
<div dir="rtl">

توی مسیریابی مبتنی بر ⁨DNS⁩، نام دامنه به یه ⁨IP⁩ منطقه‌ای resolve می‌شه. مثلاً کاربر توی ژاپن ممکنه ⁨IP⁩ توکیو رو بگیره و به همون آدرس وصل بشه.

دو تا محدودیت مهم منبع این رویکرد رو محدود می‌کنن. اول، جواب‌های ⁨Cache⁩‌شده می‌تونن بمونن. تغییر مقصد تا انقضای ⁨TTL⁩ برای خیلی از کلاینت‌ها دیده نمی‌شه. دوم، محل ⁨Resolver⁩ ممکنه با محل کاربر یکی نباشه. پس انتخاب منطقه گاهی بر اساس جای واقعی کاربر نیست.

⁨Anycast⁩ لایه‌ی دیگه‌ایه. به‌جای تکیه بر انتخاب ⁨IP⁩ منطقه‌ای توی ⁨DNS⁩، چند مکان همون آدرس سرویس رو اعلام می‌کنن و مسیریابی شبکه مقصد رو برمی‌گزینه.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">Delivery Models</div>

# Four IP Routing Models

<div class="sc-lead">Same packet idea, different destinations: <b>one</b>, <b>all local</b>, <b>joined group</b>, or <b>one selected of many</b>.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip" style="font-size: 0.75rem; padding: 0.12rem 0.55rem">Unicast</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">One address, one endpoint</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-1">
<circle cx="40" cy="35" r="14" fill="#7dd3fc" fill-opacity="0.2" stroke="#7dd3fc" stroke-width="2" />
<path d="M60 35 H140" stroke="#5eead4" stroke-width="2.2" />
<polygon points="140,30 152,35 140,40" fill="#5eead4" />
<rect x="160" y="18" width="90" height="34" rx="8" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="205" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Endpoint</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem">
<div class="sc-chip gold" style="font-size: 0.75rem; padding: 0.12rem 0.55rem">Broadcast</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">All devices on a local network</div>
<div class="sc-card-sub">Example: DHCP discovery</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.75rem 0.9rem">
<div class="sc-chip teal" style="font-size: 0.75rem; padding: 0.12rem 0.55rem">Multicast</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Joined receivers</div>
<div class="sc-card-sub">Only members of the group</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.12rem 0.55rem">Anycast</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Shared address, one selected location</div>
<div class="sc-card-sub">DNS · CDN · DDoS protection</div>
</div>
</div>

<!--
<div dir="rtl">

چهار مدل تحویل بسته رو از هم جدا کنیم. ⁨Unicast⁩: یه آدرس، یه endpoint. ⁨Broadcast⁩: همه‌ی دستگاه‌های یه شبکه‌ی محلی. مثل ⁨DHCP discovery⁩. ⁨Multicast⁩: فقط گیرنده‌هایی که به گروه پیوستن. ⁨Anycast⁩: چند مکان یه آدرس مشترک دارن، ولی هر بسته فقط به یه مکان انتخاب‌شده می‌رسه.

برای شهود، شبیه شماره‌ی اضطراری واحد ـه که از هر جا شماره‌گیری بشه، به مرکز مناسب همون ناحیه وصل می‌شه. بدون این‌که شماره‌ی جداگانه‌ای برای هر مرکز حفظ کنید.

کاربردهای پشتیبانی‌شده‌ی منبع برای ⁨Anycast⁩ شامل ⁨DNS⁩، ⁨CDN⁩، و حفاظت ⁨DDoS⁩ ـه. نکته‌ی کلیدی. آدرس یکیه. تحویل هر بسته به یه مقصد انتخاب‌شده‌ست، به همه‌ی مکان‌ها نیست.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">Internet Routing</div>

# BGP and Autonomous Systems

<div class="sc-lead">Independent networks exchange reachability. <b>Policy</b> chooses a path — not just physical distance.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="30" y="70" width="200" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="130" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">AS 64500</text>
<text x="130" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">announces</text>
<text x="130" y="158" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">203.0.113.0/24</text>
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="230" :y1="110" :x2="310" :y2="80" color="#a5b4fc" :width="2.1" flow />
<ScArrow :x1="230" :y1="150" :x2="310" :y2="180" color="#5eead4" :width="2.1" flow />
<rect x="320" y="40" width="170" height="70" rx="14" fill="rgba(21,35,56,0.94)" stroke="#3a4d68" stroke-width="1.6" />
<text x="405" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Neighbor AS</text>
<text x="405" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">passes the route</text>
<rect x="320" y="150" width="170" height="70" rx="14" fill="rgba(21,35,56,0.94)" stroke="#3a4d68" stroke-width="1.6" />
<text x="405" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Neighbor AS</text>
<text x="405" y="202" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">passes the route</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="490" :y1="75" :x2="580" :y2="120" color="#f4c14a" :width="2" />
<ScArrow :x1="490" :y1="185" :x2="580" :y2="140" color="#5eead4" :width="2" />
<rect x="590" y="70" width="300" height="120" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
<text x="740" y="110" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Another AS</text>
<text x="740" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">learns multiple paths</text>
<text x="740" y="160" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Selects by policy</text>
</g>
</svg>

<!--
<div dir="rtl">

اینترنت از شبکه‌های مستقل تشکیل شده. هر کدوم یه ⁨Autonomous System⁩ یا ⁨AS⁩. شناسه‌ی عددی‌شون ⁨ASN⁩ ـه. پروتکل ⁨BGP⁩ اطلاعات دسترس‌پذیری پیشوندها رو بین این شبکه‌ها رد و بدل می‌کنه.

توی مثال، ⁨AS 64500⁩ پیشوند ⁨203.0.113.0/24⁩ رو اعلام می‌کنه. همسایه‌ها مسیر رو پاس می‌دن. یه ⁨AS⁩ دیگه چند مسیر یاد می‌گیره و با سیاست خودش یکی رو انتخاب می‌کنه.

انتخاب مسیر لزوماً کوتاه‌ترین فاصله‌ی فیزیکی یا کمترین ⁨Latency⁩ نیست. سیاست‌های peering، هزینه، و ترجیح شبکه توی انتخاب نقش دارن. این بستر همون چیزیه که ⁨Anycast⁩ روش کار می‌کنه.

</div>
-->

---
layout: default
class: sc
section: How It Works
---

<div class="sc-kicker">Shared Prefix</div>

# How Anycast Works

<div class="sc-lead">Tokyo, Frankfurt, Virginia advertise <b>203.0.113.0/24</b>. Clients use the same IP: <b>203.0.113.10</b>.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="300" y="8" width="320" height="40" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="34" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Same prefix · same service IP</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="70" width="200" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="140" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Tokyo</text>
<text x="140" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">203.0.113.0/24</text>
<rect x="360" y="70" width="200" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="460" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Frankfurt</text>
<text x="460" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">203.0.113.0/24</text>
<rect x="680" y="70" width="200" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="780" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Virginia</text>
<text x="780" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">203.0.113.0/24</text>
</g>
<g class="sc-in" style="--d:.36s">
<ScGlyph kind="user" :x="140" :y="210" :scale="0.48" label="Osaka ISP" :labelSize="11" />
<ScArrow :x1="140" :y1="175" :x2="140" :y2="150" color="#5eead4" :width="2.2" flow />
<text x="220" y="205" fill="#99f6e4" style="font-size: 12px" font-weight="700">prefers Tokyo</text>
<ScGlyph kind="user" :x="460" :y="210" :scale="0.48" label="Berlin ISP" :labelSize="11" />
<ScArrow :x1="460" :y1="175" :x2="460" :y2="150" color="#a5b4fc" :width="2.2" flow />
<text x="540" y="205" fill="#c7d2fe" style="font-size: 12px" font-weight="700">prefers Frankfurt</text>
</g>
</svg>

<!--
<div dir="rtl">

سه مکان، توکیو، فرانکفورت، ویرجینیا، همون پیشوند ⁨203.0.113.0/24⁩ رو تبلیغ می‌کنن. ⁨IP⁩ سرویس برای همه یکیه. ⁨203.0.113.10⁩.

شبکه‌های مختلف ممکنه مسیرهای متفاوتی انتخاب کنن. مثلاً یه ⁨ISP⁩ توی اوزاکا ممکنه مسیر توکیو رو ترجیح بده. یه ⁨ISP⁩ توی برلین مسیر فرانکفورت رو. کلاینت‌ها منطق انتخاب منطقه ندارن. همون مقصد رو می‌نویسن و سیستم مسیریابی ترافیکشون رو طبق انتخاب مسیر خودش هدایت می‌کنه.

</div>
-->

---
layout: default
class: sc
section: How It Works
---

<div class="sc-kicker">Routing Preference</div>

# “Closest” Means Closest by Routing

<div class="sc-lead">BGP follows <b>available paths and policies</b> — not continuous latency measurement.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="120" :y="180" :scale="0.55" label="Client" :labelSize="12" />
<!-- geographic straight line (dashed) -->
<path d="M150 160 Q 400 40 700 90" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="8 6" />
<text x="400" y="50" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Geographic straight line</text>
<!-- network route -->
<path d="M150 180 C 280 220, 420 240, 560 200 S 720 140, 760 120" fill="none" stroke="#5eead4" stroke-width="3" />
<text x="480" y="235" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Selected network route (policy + path)</text>
<rect x="720" y="70" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="800" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Location</text>
<text x="800" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">BGP-preferred</text>
<rect x="520" y="20" width="150" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="595" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Not guaranteed nearest</text>
</g>
</svg>

<div class="sc-chips mt-2 justify-center" style="gap: 0.55rem">
<span class="sc-chip">Not continuous latency measurement</span>
<span class="sc-chip gold">Not guaranteed geographically closest</span>
<span class="sc-chip" style="border-color: rgba(248,113,113,0.45); color: #fecaca">Not guaranteed fastest</span>
</div>

<!--
<div dir="rtl">

وقتی می‌گیم ⁨Anycast⁩ کلاینت رو به «نزدیک‌ترین» مکان می‌بره، منظور نزدیک‌ترین از نظر مسیریابی‌ـه. نزدیک‌ترین جغرافیایی، کم‌تأخیرترین، یا کم‌بارترین رو لزوماً تضمین نمی‌کنه.

⁨BGP⁩ مسیرهای موجود و سیاست شبکه‌ها رو دنبال می‌کنه. به‌طور مداوم ⁨Latency⁩ دیتاسنترها رو اندازه نمی‌گیره. اغلب به مکان نزدیکی می‌رسید، ولی نزدیکی فیزیکی تضمین نیست. این caveat منبع رو همیشه توی ذهن داشته باشید.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Route Withdrawal</div>

# Failover by Withdrawing a Route

<div class="sc-lead">Location fails → route withdrawn → networks pick another path. <b>Same destination IP.</b></div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="220" height="100" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
<text x="150" y="65" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Tokyo</text>
<text x="150" y="90" text-anchor="middle" fill="#fda4af" style="font-size: 13px">Location fails</text>
<text x="150" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">route withdrawn</text>
<rect x="350" y="30" width="220" height="100" rx="14" fill="rgba(21,35,56,0.9)" stroke="#3a4d68" stroke-width="1.5" />
<text x="460" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 15px" font-weight="800">Frankfurt</text>
<text x="460" y="100" text-anchor="middle" fill="#64748b" style="font-size: 12px">still advertising</text>
<rect x="660" y="30" width="220" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="770" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Virginia</text>
<text x="770" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">selected path</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScGlyph kind="user" :x="150" :y="200" :scale="0.48" label="Client" :labelSize="11" />
<path d="M190 200 H640" stroke="#3a4d68" stroke-width="2" stroke-dasharray="6 5" />
<path d="M190 200 C 350 160, 520 160, 660 80" fill="none" stroke="#5eead4" stroke-width="3" />
<text x="420" y="230" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Traffic redirected · same IP 203.0.113.10</text>
<text x="770" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Later: route recovery</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Failover⁩ توی ⁨Anycast⁩ با پس گرفتن مسیر کار می‌کنه. وقتی مکان توکیو از کار می‌افته، مسیرش ⁨Withdraw⁩ می‌شه. شبکه‌ها مسیر دیگه‌ای رو که هنوز موجوده انتخاب می‌کنن. مثلاً ویرجینیا. در حالی که ⁨IP⁩ مقصد همون می‌مونه.

همگرایی شبکه می‌تونه چند ثانیه یا چند دقیقه طول بکشه، بسته به شبکه‌های درگیر. بعداً با بهتر شدن وضعیت، مسیر دوباره اعلام می‌شه. این با انتظار برای انقضای ⁨Cache⁩ ی ⁨DNS⁩ فرق داره. این‌جا تغییر توی لایه‌ی مسیریابی‌ـه، منتظر موندن صرف برای ⁨TTL⁩ نیست، و زمان جهانی ثابت هم ادعا نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Health Coupling</div>

# Health Checks and Traffic Blackholing

<div class="sc-lead">Advertise only when healthy. Keep advertising a failed service and you <b>blackhole</b> traffic.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="40" width="180" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="130" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Health check</text>
<text x="130" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">probe service</text>
<ScArrow :x1="220" :y1="80" :x2="300" :y2="80" color="#a5b4fc" :width="2.2" flow />
<rect x="310" y="40" width="180" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="400" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">BGP router</text>
<text x="400" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">announce / withdraw</text>
<ScArrow :x1="490" :y1="80" :x2="570" :y2="80" color="#f4c14a" :width="2.2" flow />
<rect x="580" y="30" width="300" height="100" rx="14" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="1.8" />
<text x="730" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Healthy → advertise prefix</text>
<text x="730" y="95" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Unhealthy → withdraw route</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="160" width="840" height="70" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.8" />
<text x="460" y="190" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Blackhole warning</text>
<text x="460" y="214" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Failed service still advertising → traffic arrives, nothing healthy answers</text>
</g>
</svg>

<!--
<div dir="rtl">

اگه سرویس خراب باشه ولی مسیر هنوز تبلیغ بشه، ترافیک به اون‌جا می‌رسه و جواب سالمی نمی‌گیره. این ⁨Blackholing⁩ ـه. برای همین اعلام مسیر باید به ⁨Health Check⁩ وصل باشه. ناسالم، ⁨Withdraw⁩. سالم، تبلیغ دوباره.

بازیابی بهتره بعد از چند چک موفق پشت‌سرهم باشه. با اولین موفقیت لحظه‌ای مسیر رو برنگردونید. تغییر مکرر اعلام و پس گرفتن مسیر می‌تونه اتصال‌ها رو قطع کنه یا باعث بشه شبکه‌ها موقتاً مسیر رو نادیده بگیرن. پس پایداری اعلام مسیر مهمه.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Production Patterns</div>

# Where Anycast Is Used

<div class="sc-grid-2 mt-3" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem">DNS root server instances</div>
<div class="sc-card-sub mt-1">Identities A–M · instances on several continents</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem">Public DNS resolvers</div>
<div class="sc-card-sub mt-1"><span class="sc-mono">8.8.8.8</span> · <span class="sc-mono">1.1.1.1</span></div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem">CDN edges & cloud entry points</div>
<div class="sc-card-sub mt-1">Anycast brings clients to a nearby edge</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.15rem">DDoS traffic absorption</div>
<div class="sc-card-sub mt-1">Capacity distributed · filter at each location</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Anycast⁩ توی چند جای شناخته‌شده دیده می‌شه. سرورهای ریشه ⁨DNS⁩ هویت‌های ⁨A⁩ تا ⁨M⁩ دارن. ۱۳ هویت یعنی فقط ۱۳ سرور فیزیکی نیست. هر هویت می‌تونه نمونه‌هایی روی چند قاره داشته باشه.

آدرس‌های ⁨Resolver⁩ عمومی مثل ⁨8.8.8.8⁩ و ⁨1.1.1.1⁩ نمونه‌های ⁨Anycast⁩ ان. لبه‌های ⁨CDN⁩ و نقاط ورود ابری هم از ⁨Anycast⁩ برای رسوندن کلاینت به یه entry point نزدیک استفاده می‌کنن.

برای ⁨DDoS⁩، ظرفیت توزیع‌شده می‌تونه جذب ترافیک حمله رو کمک کنه و توی هر مکان فیلتر بشه. ولی خودش حمله رو متوقف نمی‌کنه. فقط توزیع ظرفیت رو ممکن می‌سازه.

</div>
-->

---
layout: default
class: sc
section: Protocols
---

<div class="sc-kicker">UDP and TCP</div>

# Anycast with UDP and TCP

<div class="sc-lead"><b>UDP</b> short exchanges fit well. <b>TCP</b> state lives at one server — route changes can interrupt.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="430" height="210" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="235" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800" letter-spacing="1">UDP · SHORT EXCHANGE</text>
<ScGlyph kind="user" :x="90" :y="120" :scale="0.45" label="Client" :labelSize="11" />
<ScArrow :x1="125" :y1="110" :x2="220" :y2="90" color="#5eead4" :width="2" flow />
<ScArrow :x1="220" :y1="130" :x2="125" :y2="140" color="#a5b4fc" :width="2" flow />
<rect x="230" y="85" width="180" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="320" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">DNS query / response</text>
<text x="320" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stateless · short-lived</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="470" y="20" width="430" height="210" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="1.8" />
<text x="685" y="55" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800" letter-spacing="1">TCP · ROUTE CHANGE</text>
<text x="560" y="100" fill="#99f6e4" style="font-size: 13px" font-weight="700">Tokyo</text>
<text x="560" y="120" fill="#93a6bd" style="font-size: 11px">had connection state</text>
<ScArrow :x1="620" :y1="130" :x2="760" :y2="160" color="#f87171" :width="2.2" />
<text x="800" y="155" fill="#fda4af" style="font-size: 13px" font-weight="700">Frankfurt</text>
<text x="800" y="175" fill="#fecaca" style="font-size: 11px" font-weight="700">no shared state</text>
<text x="685" y="210" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">connection may break</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨UDP⁩ برای تبادل‌های کوتاه و بدون حالت خیلی خوب با ⁨Anycast⁩ جور می‌شه. مثل پرس‌وجوی ⁨DNS⁩ و جوابش.

توی ⁨TCP⁩، حالت اتصال روی یه سرور زندگی می‌کنه. اگه وسط اتصال مسیر عوض بشه و بسته‌ها به مکان دیگه‌ای برن، مثلاً از توکیو به فرانکفورت، اون سرور جدید حالت اتصال رو نداره. اتصال ممکنه قطع بشه.

توی عمل ⁨TCP⁩ هم کار می‌کنه، از جمله ⁨HTTP⁩ روی ⁨CDN⁩ های بزرگ. ولی اتصال‌های طولانی باید بتونن با قطع شدن، با ظرافت دوباره وصل بشن. ⁨Anycast⁩ خودش اتصال ⁨TCP⁩ رو در برابر تغییر مسیر مصون نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Inside a Location
---

<div class="sc-kicker">Local Distribution</div>

# Inside a Location: ECMP

<div class="sc-lead">Anycast selects a <b>location</b>. <b>ECMP</b> then spreads flows across equal-cost local paths.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="120" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">203.0.113.10</text>
<ScArrow :x1="120" :y1="50" :x2="120" :y2="90" color="#f4c14a" :width="2.2" flow />
<rect x="40" y="100" width="160" height="60" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="120" y="135" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Local router</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="200" :y1="120" :x2="300" :y2="80" color="#5eead4" :width="2.1" flow />
<ScArrow :x1="200" :y1="140" :x2="300" :y2="180" color="#5eead4" :width="2.1" flow />
<text x="250" y="50" fill="#99f6e4" style="font-size: 12px" font-weight="700">ECMP hash</text>
<text x="250" y="68" fill="#93a6bd" style="font-size: 11px">src/dst IP · ports</text>
<ScGlyph kind="lb" :x="360" :y="70" :scale="0.55" label="LB A" :labelSize="11" />
<ScGlyph kind="lb" :x="360" :y="180" :scale="0.55" label="LB B" :labelSize="11" />
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="405" :y1="60" :x2="520" :y2="40" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="405" :y1="80" :x2="520" :y2="90" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="405" :y1="170" :x2="520" :y2="160" color="#a5b4fc" :width="1.8" />
<ScArrow :x1="405" :y1="190" :x2="520" :y2="210" color="#a5b4fc" :width="1.8" />
<ScGlyph kind="app" :x="580" :y="40" :scale="0.42" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="580" :y="90" :scale="0.42" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="580" :y="160" :scale="0.42" label="App" :labelSize="10" />
<ScGlyph kind="app" :x="580" :y="210" :scale="0.42" label="App" :labelSize="10" />
<rect x="680" y="90" width="210" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="785" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Keep a connection</text>
<text x="785" y="142" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">on one path</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Anycast⁩ مکان رو انتخاب می‌کنه، یه ماشین مشخص رو لزوماً نه. داخل مکان، ⁨ECMP⁩ ترافیک رو روی مسیرهای با هزینه‌ی برابر پخش می‌کنه.

هش معمولاً از ⁨IP⁩ مبدأ و مقصد و پورت‌ها ساخته می‌شه تا یه ⁨Flow⁩ روی یه مسیر بمونه. برای ⁨TCP⁩ این پایداری مهمه. اگه بسته‌های یه اتصال بین دو ⁨Load Balancer⁩ بپرن، حالت اتصال می‌شکنه. پس ⁨Anycast⁩ جهانی مکان رو می‌چینه. توزیع محلی سرور رو ⁨ECMP⁩ و ⁨Load Balancer⁩ انجام می‌دن.

</div>
-->

---
layout: default
class: sc
section: Inside a Location
---

<div class="sc-kicker">Pool Changes</div>

# When Machines Change

<div class="sc-lead">Adding or removing paths can reassign flows. <b>Consistent hashing</b> limits the churn.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="400" height="190" rx="16" fill="rgba(21,35,56,0.94)" stroke="#3a4d68" stroke-width="1.6" />
<text x="230" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="800" letter-spacing="1">BEFORE</text>
<rect x="70" y="90" width="100" height="50" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="120" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">S1</text>
<rect x="180" y="90" width="100" height="50" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="230" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">S2</text>
<rect x="290" y="90" width="100" height="50" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="340" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">S3</text>
<text x="230" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Flows mapped across pool</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="490" y="30" width="400" height="190" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="690" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1">AFTER · ADD S4</text>
<rect x="520" y="85" width="80" height="44" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="560" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S1</text>
<rect x="615" y="85" width="80" height="44" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="655" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S2</text>
<rect x="710" y="85" width="80" height="44" rx="10" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="750" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">S3</text>
<rect x="805" y="85" width="80" height="44" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="1.5" />
<text x="845" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">S4</text>
<text x="690" y="165" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Only a subset of flows reassigned</text>
<text x="690" y="190" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Maglev · consistent hashing example</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی مجموعه‌ی ماشین‌ها عوض می‌شه، اضافه یا حذف مسیر، هش ساده می‌تونه اتصال‌های موجود رو جابه‌جا کنه. ⁨Consistent Hashing⁩ جابه‌جایی رو کم می‌کنه. فقط بخشی از ⁨Flow⁩ ها دوباره نگاشت می‌شن.

⁨Connection Tracking⁩ می‌تونه اتصال‌های فعلی رو روی مسیر قبلی نگه داره. ⁨Maglev⁩ توی منبع به‌عنوان مثال این رویکرد اومده. جزئیات پیاده‌سازی فراتر از منبع رو اضافه نمی‌کنیم. ایده‌ی کلیدی همون کمینه کردن جابه‌جایی موقع تغییر پول ـه.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Trade-Offs</div>

# Anycast Limitations

<div class="sc-lead">Coarse control: BGP follows <b>network policy</b>, not live server load.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.1rem; color: #fecaca">Limited traffic control</div>
<div class="sc-card-sub">AS-path prepending can influence — not precise steering</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.1rem; color: #fecaca">Not load-aware</div>
<div class="sc-card-sub">Illustrative: VA 85% · FR 35% · TYO 45%</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.1rem; color: #fecaca">Closest ≠ fastest</div>
<div class="sc-card-sub">Preferred route may not be lowest latency</div>
</div>
<div class="sc-card bad sc-in" style="--d:.32s; padding: 0.7rem 0.9rem">
<div class="sc-card-title" style="font-size: 1.1rem; color: #fecaca">Harder setup & troubleshooting</div>
<div class="sc-card-sub">“Which location handled this request?”</div>
</div>
</div>

<!--
<div dir="rtl">

کنترل ترافیک توی ⁨Anycast⁩ درشت‌دانه‌ست. ⁨BGP⁩ سیاست شبکه رو دنبال می‌کنه، بار لحظه‌ای سرور رو نه. مثال توضیحی منبع اینه. ویرجینیا ۸۵٪، فرانکفورت ۳۵٪، توکیو ۴۵٪. ⁨BGP⁩ خودش بر اساس بار سرور متعادل نمی‌کنه.

روش‌هایی مثل ⁨AS-path prepending⁩ می‌تونن مسیرها رو تحت تأثیر بذارن، ولی کنترل دقیق و پیش‌بینی‌پذیر نمی‌دن. راه‌اندازی هم سخت‌تره. فضای ⁨IP⁩، ⁨ASN⁩، و ارائه‌دهندگانی که ⁨BGP⁩ رو پشتیبانی کنن لازم ـه.

برای عیب‌یابی، لاگ‌های مکان‌آگاه مثل ⁨X-Edge-Location⁩ و مانیتورینگ چندمنطقه‌ای کمک می‌کنن تا بفهمید کدوم مکان درخواست رو گرفته.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Side by Side</div>

# Anycast vs. DNS Load Balancing

<table class="sc-table mt-2">
<thead>
<tr>
<th style="width: 22%">Aspect</th>
<th class="up">Anycast</th>
<th class="out">DNS LB</th>
</tr>
</thead>
<tbody>
<tr>
<td>Decision layer</td>
<td class="up">BGP routing</td>
<td class="out">DNS response</td>
</tr>
<tr>
<td>Client address</td>
<td class="up">Same IP</td>
<td class="out">Different regional IPs</td>
</tr>
<tr>
<td>Failover</td>
<td class="up">Route withdrawal</td>
<td class="out">Cached DNS expiry</td>
</tr>
<tr>
<td>Control</td>
<td class="up">Coarse network policy</td>
<td class="out">Explicit regional rules</td>
</tr>
<tr>
<td>Long-lived connections</td>
<td class="up">Route changes may interrupt</td>
<td class="out">Stay with one region</td>
</tr>
<tr>
<td>DDoS</td>
<td class="up">Traffic spread across locations</td>
<td class="out">Traffic follows DNS destination</td>
</tr>
</tbody>
</table>

<!--
<div dir="rtl">

این دو رویکرد توی لایه‌های مختلف تصمیم می‌گیرن و trade-off های متفاوتی دارن. ⁨Anycast⁩ توی لایه‌ی ⁨BGP⁩. ⁨DNS Load Balancing⁩ توی جواب ⁨DNS⁩.

آدرس روبه‌روی کلاینت توی ⁨Anycast⁩ یکیه. توی ⁨DNS⁩ معمولاً ⁨IP⁩ های منطقه‌ای جدان. ⁨Failover⁩ یکی با پس گرفتن مسیر ـه. دیگری وابسته به انقضای ⁨Cache⁩ ی ⁨DNS⁩. کنترل توی ⁨Anycast⁩ درشت و سیاست‌محوره. توی ⁨DNS⁩ می‌شه قواعد منطقه‌ای صریح‌تری نوشت.

اتصال طولانی توی ⁨Anycast⁩ با تغییر مسیر ممکنه قطع بشه. توی ⁨DNS⁩ معمولاً با همون منطقه می‌مونه. برای ⁨DDoS⁩، ⁨Anycast⁩ ترافیک رو بین مکان‌ها پخش می‌کنه. توی ⁨DNS⁩ ترافیک دنبال مقصدی می‌ره که ⁨DNS⁩ گفته.

می‌تونن با هم استفاده بشن. ⁨DNS⁩ نام رو به سرویس یا ارائه‌دهنده resolve می‌کنه، و ⁨Anycast⁩ ترافیک رو به یه نقطه‌ی ورود نزدیک می‌بره.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Guidance</div>

# When to Use Anycast

<div class="sc-grid-2 mt-3" style="gap: 1rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.15rem; border-color: rgba(94,234,212,0.4)">
<div class="text-xs uppercase tracking-widest teal font-bold mb-3">Fits when you want</div>
<div class="sc-list pros" style="gap: 0.5rem">
<div class="item" style="font-size: 1.05rem">One global IP</div>
<div class="item" style="font-size: 1.05rem">Global entry points</div>
<div class="item" style="font-size: 1.05rem">Failover without DNS-cache expiry</div>
<div class="item" style="font-size: 1.05rem">Distributed DDoS capacity</div>
<div class="item" style="font-size: 1.05rem">Short stateless requests</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.25s; padding: 1rem 1.15rem; border-color: rgba(244,193,74,0.4)">
<div class="text-xs uppercase tracking-widest gold font-bold mb-3">Plan for</div>
<div class="sc-list" style="gap: 0.5rem">
<div class="item" style="font-size: 1.05rem">Spare capacity for uneven shifts</div>
<div class="item" style="font-size: 1.05rem">Health-linked BGP announcements</div>
<div class="item" style="font-size: 1.05rem">Graceful reconnects</div>
<div class="item" style="font-size: 1.05rem">CDN/cloud unless you run a large network</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Anycast⁩ وقتی می‌تونه مناسب باشه که یه ⁨IP⁩ سراسری می‌خواید، نقاط ورود جهانی دارید، ⁨Failover⁩ بدون انتظار انقضای ⁨Cache⁩ ی ⁨DNS⁩ می‌خواید، به ظرفیت توزیع‌شده برای جذب ⁨DDoS⁩ نیاز دارید، یا ترافیک عمدتاً درخواست‌های کوتاه و بدون حالت ـه.

بهترین‌عملکردهای منبع رو هم پوشش بدید. اعلام مسیر رو به ⁨Health Check⁩ وصل کنید. برای جابه‌جایی نامتوازن ظرفیت رزرو بذارید. قطع و وصل اتصال رو با ظرافت مدیریت کنید. و معمولاً از ⁨CDN⁩ یا ارائه‌دهنده‌ی ابری استفاده کنید. مگر این‌که شبکه‌ی بزرگی دارید و اجرای خودِ ⁨BGP⁩ براتون عملی باشه.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# Recap: One IP, Many Locations

<div class="sc-lead">BGP picks a route · health controls availability · anycast picks a location · local LB picks a server.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="180" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="110" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Same service IP</text>
<text x="110" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">203.0.113.10</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="200" :y1="80" :x2="250" :y2="80" color="#a5b4fc" :width="2.2" flow />
<rect x="260" y="40" width="180" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="350" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">BGP location</text>
<text x="350" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">route + health</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="440" :y1="80" :x2="490" :y2="80" color="#a5b4fc" :width="2.2" flow />
<rect x="500" y="40" width="180" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="590" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">ECMP / LB</text>
<text x="590" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">local distribution</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="680" :y1="80" :x2="730" :y2="80" color="#a5b4fc" :width="2.2" flow />
<rect x="740" y="40" width="160" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="820" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">App server</text>
</g>
</svg>

<div class="sc-chips mt-3 justify-center">
<span class="sc-chip gold" style="font-size: 1rem; padding: 0.4rem 1rem">Which layer should handle this decision?</span>
</div>

<!--
<div dir="rtl">

جمع‌بندی. یه ⁨IP⁩ سرویس، چندین مکان. ⁨BGP⁩ مسیر رو انتخاب می‌کنه. سلامت سرویس مشخص می‌کنه مسیر تبلیغ بشه یا نه. ⁨Anycast⁩ مکان رو برمی‌گزینه. مسیریابی و ⁨Load Balancing⁩ محلی سرور رو.

«نزدیک‌ترین» یعنی ترجیح مسیریابی، نزدیک‌ترین جغرافیایی رو لزوماً تضمین نمی‌کنه. ⁨Failover⁩ با پس گرفتن مسیر ـه. سؤال عملی پایانی. این تصمیم باید توی لایه‌ی مسیریابی سراسری باشه، یا توی لایه‌ی انتخاب سرور محلی؟

</div>
-->
