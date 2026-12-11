---
theme: default
title: Service Discovery
info: |
  Service Discovery — System Design Fundamentals, Session 86.
  A Persian-narrated educational video covering why fixed addresses fail as
  instances change, how a service registry works, self-registration vs
  third-party registration, health checks, client-side vs server-side
  discovery, DNS-based discovery, Kubernetes discovery, registry
  availability and stale data, graceful shutdown, service mesh discovery,
  approach comparison, and when you need service discovery.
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
  ogTitle: Service Discovery
  ogDescription: How services find healthy instances as systems change
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 86</div>
<h1 style="font-size: 3.1rem; line-height: 1.02">Service<br><span style="color:#99f6e4">Discovery</span></h1>
<div class="mt-4 text-xl muted leading-snug">How services find healthy instances<br>as systems change</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="70" :y="160" :scale="0.7" label="Caller" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="70" :y1="160" :x2="265" :y2="75" color="#f4c14a" :width="2.2" :gap1="28" :gap2="8" />
    <rect x="200" y="40" width="130" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="265" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Registry</text>
    <text x="265" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">by service name</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="70" :y1="160" :x2="310" :y2="145" color="#5eead4" :width="2.1" flow :gap1="28" :gap2="20" />
    <ScArrow :x1="70" :y1="160" :x2="390" :y2="200" color="#5eead4" :width="2.1" flow :gap1="28" :gap2="20" />
    <ScArrow :x1="70" :y1="160" :x2="310" :y2="255" color="#5eead4" :width="2.1" flow :gap1="28" :gap2="20" />
    <ScGlyph kind="app" :x="310" :y="145" :scale="0.55" label="payment-1" :labelSize="11" />
    <ScGlyph kind="app" :x="390" :y="200" :scale="0.55" label="payment-2" :labelSize="11" />
    <ScGlyph kind="app" :x="310" :y="255" :scale="0.55" label="payment-3" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="265" y="310" text-anchor="middle" fill="#93a6bd" style="font-size:12px">name → healthy instances</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی هشتاد و ششم از ⁨System Design Fundamentals⁩. امروز ⁨Service Discovery⁩ـه. توی سیستم توزیع‌شده و میکروسرویس، سرویس‌ها چطور نمونه‌ی سالم همدیگه رو پیدا می‌کنن، در حالی که آدرس‌ها مدام عوض می‌شن.

توی مونولیت، اجزا معمولاً داخل یک ⁨process⁩ با هم حرف می‌زنن. توی میکروسرویس ارتباط از شبکه رد می‌شه، و آدرس نمونه با ⁨scale⁩، خرابی، ری‌استارت، و ⁨deploy⁩ عوض می‌شه. ⁨Service discovery⁩ دقیقاً برای همین شکاف طراحی شده.

تو حدود دوازده تا پونزده دقیقه از مشکل آدرس ثابت شروع می‌کنیم. بعد رجیستری، ثبت‌نام، ⁨health check⁩، الگوی ⁨client-side⁩ و ⁨server-side⁩، ⁨DNS⁩، ⁨Kubernetes⁩، در دسترس بودن رجیستری، داده‌ی کهنه، خاموشی آروم، و ⁨service mesh⁩. آخرش می‌پرسیم تصمیم مسیریابی باید کجا زندگی کنه.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Problem</div>

# Instances Change

<div class="sc-lead">A fixed address or fixed list goes stale as the system evolves.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="140" :scale="0.65" label="Caller" :labelSize="12" />
    <rect x="40" y="210" width="100" height="36" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
    <text x="90" y="233" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">10.0.1.5:8080</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="90" :y1="140" :x2="340" :y2="140" color="#f87171" :width="2.2" :gap1="28" :gap2="24" />
    <text x="215" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">stale</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="app" :x="340" :y="140" :scale="0.6" state="hot" label="gone" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="460" y="20" width="200" height="70" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="560" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Scale out</text>
    <text x="560" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new instances appear</text>
    <rect x="690" y="20" width="200" height="70" rx="14" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="790" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Scale in</text>
    <text x="790" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">instances disappear</text>
    <rect x="460" y="115" width="200" height="70" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="560" y="145" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Crash / replacement</text>
    <text x="560" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new address after restart</text>
    <rect x="690" y="115" width="200" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="145" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Deployment</text>
    <text x="790" y="167" text-anchor="middle" fill="#93a6bd" style="font-size:12px">rolling new versions</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <ScGlyph kind="app" :x="520" :y="250" :scale="0.45" label="pay-a" :labelSize="11" />
    <ScGlyph kind="app" :x="620" :y="250" :scale="0.45" label="pay-b" :labelSize="11" />
    <ScGlyph kind="app" :x="720" :y="250" :scale="0.45" label="pay-c" :labelSize="11" />
    <text x="620" y="295" text-anchor="middle" fill="#93a6bd" style="font-size:12px">payment instances at new addresses</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨Order Service⁩ آدرس ⁨payment⁩ رو ثابت توی کانفیگ نگه داشته. یه ⁨IP⁩ و ⁨port⁩. تا وقتی فقط یه نمونه‌ی پایدار دارید شاید کار کنه. سیستم واقعی ثابت نمی‌مونه.

با ⁨scale out⁩ نمونه‌ی جدید با آدرس تازه میاد و لیست ثابت نمی‌بینه‌ش. با ⁨scale in⁩ نمونه حذف می‌شه ولی تماس‌گیرنده هنوز بهش زنگ می‌زنه. اگه نمونه کرش کنه و جایگزین بشه، اغلب روی آدرس دیگه برمی‌گرده. توی ⁨rolling deploy⁩ هم نسخه‌ی قدیم می‌ره و نسخه‌ی جدید میاد.

نتیجه: آدرس ثابت، یا حتی یه لیست ثابت، خیلی زود کهنه می‌شه. تماس‌ها fail می‌شن یا می‌رن سمت نمونه‌ی مرده. پس به‌جای «کجا زندگی می‌کنه؟» باید بپرسید «الان کدوم نمونه‌های سالم این سرویس در دسترسن؟»

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition</div>

# Ask by Service Name

<div class="sc-lead"><b>Ask: payment</b> → <b>Get healthy instances</b> → <b>Call one</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="120" :scale="0.65" label="Caller" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="125" :y1="120" :x2="250" :y2="120" color="#f4c14a" :width="2.2" />
    <text x="185" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">1. Ask</text>
    <rect x="250" y="70" width="180" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="340" y="110" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Registry</text>
    <text x="340" y="138" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">payment → …</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="430" :y1="120" :x2="540" :y2="120" color="#5eead4" :width="2.2" />
    <text x="485" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">2. Get list</text>
    <ScGlyph kind="app" :x="590" :y="55" :scale="0.48" state="ok" label="pay-1" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="120" :scale="0.48" state="ok" label="pay-2" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="185" :scale="0.48" state="ok" label="pay-3" :labelSize="11" />
    <ScArrow :x1="540" :y1="120" :x2="565" :y2="55" color="#5eead4" :width="1.8" :gap2="4" />
    <ScArrow :x1="540" :y1="120" :x2="565" :y2="120" color="#5eead4" :width="1.8" :gap2="4" />
    <ScArrow :x1="540" :y1="120" :x2="565" :y2="185" color="#5eead4" :width="1.8" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :points="[[90,150],[90,220],[590,220],[590,185]]" color="#a5b4fc" :width="2.2" flow :gap1="18" :gap2="16" />
    <text x="340" y="245" fill="#c7d2fe" style="font-size:12px" font-weight="700">3. Call one</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="200" y="260" width="520" height="34" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="282" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Registry + lookup / use mechanism</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Service discovery⁩ یعنی تماس‌گیرنده به‌جای آدرس ثابت، با نام سرویس بپرسه. الان نمونه‌های سالم ⁨payment⁩ کجان؟ معمولاً دو بخش داره. یه ⁨service registry⁩ که فهرست فعلی نمونه‌ها رو نگه می‌داره. و یه سازوکار که تماس‌گیرنده باهاش از رجیستری می‌خونه و روی نتیجه عمل می‌کنه. مثلاً یه نمونه رو انتخاب می‌کنه و صدا می‌زنه.

جریان ساده اینه: بپرسید ⁨payment⁩، لیست نمونه‌های سالم رو بگیرید، یکی رو صدا بزنید. جلوتر این ایده رو تکه تکه باز می‌کنیم. اول خود رجیستری، بعد اینکه نمونه‌ها چطور ثبت می‌شن، و بعد اینکه سلامت یعنی چی.

</div>
-->

---
layout: default
class: sc
section: Registry
---

<div class="sc-kicker">Service Registry</div>

# payment → address · port · metadata

<div class="sc-lead">Store metadata used by routing or operations — and document it.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="10" width="760" height="250" rx="18" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="50" fill="#fde68a" style="font-size:15px" font-weight="800" letter-spacing="1">SERVICE REGISTRY</text>
    <text x="120" y="78" fill="#93a6bd" style="font-size:13px">service name → instances</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="120" y="100" width="680" height="42" rx="10" fill="rgba(94,234,212,0.10)" stroke="rgba(94,234,212,0.35)" />
    <text x="150" y="127" fill="#99f6e4" style="font-size:14px" font-weight="700">pay-1</text>
    <text x="280" y="127" fill="#eaf0f8" style="font-size:14px" font-family="var(--slidev-font-mono)">10.0.2.11:8080</text>
    <text x="520" y="127" fill="#93a6bd" style="font-size:13px">version=v2 · az=a</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="155" width="680" height="42" rx="10" fill="rgba(165,180,252,0.10)" stroke="rgba(165,180,252,0.35)" />
    <text x="150" y="182" fill="#c7d2fe" style="font-size:14px" font-weight="700">pay-2</text>
    <text x="280" y="182" fill="#eaf0f8" style="font-size:14px" font-family="var(--slidev-font-mono)">10.0.2.18:8080</text>
    <text x="520" y="182" fill="#93a6bd" style="font-size:13px">version=v2 · az=b</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="120" y="210" width="680" height="42" rx="10" fill="rgba(125,211,252,0.10)" stroke="rgba(125,211,252,0.35)" />
    <text x="150" y="237" fill="#bae6fd" style="font-size:14px" font-weight="700">pay-3</text>
    <text x="280" y="237" fill="#eaf0f8" style="font-size:14px" font-family="var(--slidev-font-mono)">10.0.2.24:8080</text>
    <text x="520" y="237" fill="#93a6bd" style="font-size:13px">version=v1 · az=a</text>
  </g>
</svg>

<div class="text-center text-sm muted mt-1">Examples: Consul · etcd · ZooKeeper · Eureka · Kubernetes service view</div>

<!--
<div dir="rtl" lang="fa">

⁨Service registry⁩ فهرست زنده‌ی نمونه‌های هر سرویس رو نگه می‌داره. برای ⁨payment⁩ معمولاً آدرس و ⁨port⁩ ثبت می‌شه، و گاهی متادیتای مفید برای مسیریابی یا عملیات، مثل ⁨version⁩ یا ⁨availability zone⁩.

این فهرست پویاست. نمونه که بالا میاد اضافه می‌شه، پایین که می‌ره حذف می‌شه. متادیتا رو محدود کنید به چیزی که واقعاً برای مسیریابی یا عملیات استفاده می‌شه، و مستندش کنید. رجیستری انبار هر برچسب دلخواه نیست.

نمونه‌های آشنا: ⁨Consul⁩، ⁨etcd⁩، ⁨ZooKeeper⁩، ⁨Eureka⁩، و نمای داخلی سرویس توی ⁨Kubernetes⁩. حالا ببینیم نمونه‌ها چطور وارد این فهرست می‌شن.

</div>
-->

---
layout: default
class: sc
section: Registration
---

<div class="sc-kicker">Self-Registration</div>

# Instance Registers Itself

<div class="sc-lead"><b>Register</b> → <b>Heartbeat</b> → missed heartbeats → <b>Remove instance</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="130" :y="90" :scale="0.7" label="payment instance" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="165" :y1="75" :x2="380" :y2="55" color="#5eead4" :width="2.2" flow />
    <text x="260" y="50" fill="#99f6e4" style="font-size:13px" font-weight="700">Register</text>
    <ScArrow :x1="165" :y1="95" :x2="380" :y2="100" color="#f4c14a" :width="2.2" flow />
    <text x="260" y="125" fill="#fde68a" style="font-size:13px" font-weight="700">Heartbeat</text>
    <text x="260" y="145" fill="#93a6bd" style="font-size:12px">e.g., every 10 s</text>
    <rect x="380" y="25" width="220" height="110" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="490" y="75" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Registry</text>
    <text x="490" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">tracks liveness</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="130" :y1="125" :x2="130" :y2="200" color="#f87171" :width="2.2" />
    <text x="210" y="175" fill="#fecaca" style="font-size:13px" font-weight="700">Crash → no heartbeat</text>
    <ScArrow :x1="130" :y1="200" :x2="300" :y2="200" color="#f87171" :width="2.2" />
    <rect x="300" y="165" width="520" height="80" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="560" y="200" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Missed heartbeats → remove</text>
    <text x="560" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g., remove after 30 s · illustrative, not a default</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨self-registration⁩ خود نمونه موقع بالا اومدن خودش رو توی رجیستری ثبت می‌کنه، و موقع خاموشی تمیز معمولاً خودش رو از فهرست خارج می‌کنه. ولی کرش یا قطع شبکه همیشه فرصت ⁨deregister⁩ تمیز نمی‌ده. برای همین اغلب ⁨heartbeat⁩ می‌فرسته. مثلاً هر ده ثانیه، که بگه هنوز زنده‌م.

اگه چند تا ⁨heartbeat⁩ پشت سر هم نرسه، مثلاً بعد از حدود سی ثانیه، رجیستری اون نمونه رو حذف می‌کنه تا تماس‌گیرنده‌ها دیگه بهش هدایت نشن. این زمان‌ها فقط مثال آموزشی‌ان، تنظیمات جهانی نیستن.

هزینه‌ش اینه که منطق ثبت و ⁨heartbeat⁩ باید توی کد سرویس باشه، یا توی کتابخونه‌ای که هر سرویس استفاده می‌کنه. الگوی بعدی این منطق رو از اپ بیرون می‌کشه.

</div>
-->

---
layout: default
class: sc
section: Registration
---

<div class="sc-kicker">Third-Party Registration</div>

# Registrar Watches the Environment

<div class="sc-lead">Less discovery logic in the app · more critical infrastructure outside it.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding:0.85rem 1rem">
<div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Self-registration</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.95rem; color:#eaf0f8">Who registers: the instance</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Code in each service: yes</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Cross-language consistency: harder</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Extra infrastructure: lighter</div>
<div class="mt-2 text-sm muted">e.g. Spring services + Eureka</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:0.85rem 1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Third-party registration</div>
<div class="sc-card-sub" style="margin-top:0.55rem; font-size:0.95rem; color:#eaf0f8">Who registers: registrar / platform</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Code in each service: no</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Cross-language consistency: easier</div>
<div class="sc-card-sub" style="font-size:0.95rem; color:#eaf0f8">Extra infrastructure: must be reliable</div>
<div class="mt-2 text-sm muted">e.g. Kubernetes</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.34s">
    <rect x="30" y="15" width="150" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="105" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Platform</text>
    <text x="105" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:12px">start / stop</text>
    <ScArrow :x1="180" :y1="55" :x2="250" :y2="55" color="#5eead4" :width="2.2" />
    <rect x="250" y="15" width="170" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="335" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Registrar</text>
    <text x="335" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:12px">observes &amp; updates</text>
    <ScArrow :x1="420" :y1="55" :x2="490" :y2="55" color="#f4c14a" :width="2.2" />
    <rect x="490" y="15" width="150" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="565" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Registry</text>
    <ScArrow :x1="640" :y1="55" :x2="720" :y2="55" color="#34d399" :width="2.2" dashed />
    <rect x="720" y="15" width="170" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">App</text>
    <text x="805" y="73" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no registration code</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨third-party registration⁩ یه ثبت‌کننده‌ی بیرونی، یا خود پلتفرم، محیط رو نگاه می‌کنه. کانتینر یا ماشین رو بالا و پایین می‌بره و رجیستری رو به‌روز می‌کنه. اپ معمولاً کد ثبت‌نام نداره.

بذارید دو طرف رو کنار هم ببینیم. خودثبت‌نامی: کی ثبت می‌کنه؟ خود نمونه. کد توی هر سرویس؟ آره. یکدستی بین زبان‌ها؟ سخت‌تر. زیرساخت اضافه؟ سبک‌تر. مثال: سرویس‌های ⁨Spring⁩ با ⁨Eureka⁩.

ثبت شخص ثالث: کی ثبت می‌کنه؟ ⁨registrar⁩ یا پلتفرم. کد توی هر سرویس؟ نه. یکدستی بین زبان‌ها؟ راحت‌تر. زیرساخت اضافه؟ باید قابل اعتماد باشه. مثال: ⁨Kubernetes⁩.

ثبت‌نام فقط نصف ماجراست. زنده بودن یه ⁨process⁩ یعنی آمادگی برای ترافیک نیست. اسلاید بعدی همین فرق رو باز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Health
---

<div class="sc-kicker">Health Checks</div>

# Is It Alive? vs Can It Serve Traffic?

<div class="sc-lead"><b>Readiness → traffic</b> · <b>Liveness → restart</b> · <b>Startup → delay other checks</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="80" :scale="0.65" state="hot" label="payment" :labelSize="12" />
    <text x="100" y="135" text-anchor="middle" fill="#fecaca" style="font-size:12px">/health failing</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="135" :y1="80" :x2="250" :y2="80" color="#f87171" :width="2.2" />
    <rect x="250" y="35" width="250" height="90" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="375" y="70" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Unhealthy</text>
    <text x="375" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:13px">removed from discovery</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="560" y="20" width="320" height="230" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="720" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">CHECK KINDS</text>
    <rect x="585" y="75" width="270" height="44" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="720" y="103" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Readiness → traffic</text>
    <rect x="585" y="133" width="270" height="44" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="720" y="161" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Liveness → restart</text>
    <rect x="585" y="191" width="270" height="44" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="720" y="219" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Startup → delay checks</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="40" y="200" width="480" height="55" rx="12" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="280" y="234" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Liveness must stay simple — not “downstream is slow”</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کشف سرویس باید سلامت رو ببینه، نه فقط وجود ⁨process⁩ رو. ⁨Heartbeat⁩ می‌گه نمونه هنوز با رجیستری در تماسه. ⁨health check⁩ فعال می‌تونه دقیق‌تر بپرسه این نمونه واقعاً می‌تونه درخواست سرو کنه یا نه. مثلاً اگه استخر اتصال دیتابیس خراب باشه، نمونه ممکنه آماده نباشه، حتی اگه ⁨process⁩ زنده باشه.

سه تا سوال رو جدا کنید. ⁨Readiness⁩ یعنی ترافیک جدید بفرستیم یا نه. ⁨Liveness⁩ یعنی باید ری‌استارت بشه یا نه. ⁨Startup⁩ یعنی فعلاً چک‌های دیگه رو عقب بندازید تا راه‌اندازی تموم بشه. ⁨Liveness⁩ باید ساده بمونه. فقط به‌خاطر کندی یه سرویس پایین‌دستی، مثل دیتابیس، همه‌ی نمونه‌ها رو ری‌استارت نکنید.

با این پایه، دو الگوی اصلی کشف رو مقایسه می‌کنیم. سمت کلاینت و سمت سرور.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Client-Side Discovery</div>

# Caller Queries, Chooses, Calls

<div class="sc-lead"><b>Query registry</b> → <b>Choose instance</b> → <b>Call directly</b> · e.g. round robin</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="110" :scale="0.65" label="Order Service" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="125" :y1="110" :x2="250" :y2="110" color="#f4c14a" :width="2.2" />
    <text x="185" y="90" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">1. Query</text>
    <rect x="250" y="60" width="170" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="335" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Registry</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="420" :y1="110" :x2="530" :y2="110" color="#5eead4" :width="2.2" />
    <text x="475" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">healthy list</text>
    <ScGlyph kind="app" :x="590" :y="45" :scale="0.48" state="ok" label="pay-1" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="110" :scale="0.48" state="ok" label="pay-2" :labelSize="11" />
    <ScGlyph kind="app" :x="590" :y="175" :scale="0.48" state="ok" label="pay-3" :labelSize="11" />
    <ScArrow :x1="530" :y1="110" :x2="565" :y2="45" color="#5eead4" :width="1.8" :gap2="4" />
    <ScArrow :x1="530" :y1="110" :x2="565" :y2="110" color="#5eead4" :width="1.8" :gap2="4" />
    <ScArrow :x1="530" :y1="110" :x2="565" :y2="175" color="#5eead4" :width="1.8" :gap2="4" />
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :points="[[90,140],[90,210],[590,210],[590,175]]" color="#a5b4fc" :width="2.2" flow :gap1="18" :gap2="16" />
    <text x="340" y="232" fill="#c7d2fe" style="font-size:12px" font-weight="700">2–3. Choose · Call directly</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="40" y="245" width="840" height="30" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="265" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Selection examples: Round robin · Fewest active requests · Same zone · Consistent hashing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨client-side discovery⁩ تماس‌گیرنده، مثلاً ⁨Order Service⁩، مستقیم از رجیستری لیست نمونه‌های سالم ⁨payment⁩ رو می‌گیره، یکی رو انتخاب می‌کنه، و مستقیم صدا می‌زنه. انتخاب می‌تونه ⁨round robin⁩ باشه، یا کمترین درخواست فعال، همون ⁨zone⁩، یا ⁨consistent hashing⁩.

مزیت بزرگ: روی مسیر درخواست یه پرش اضافه‌ی اجباری از لودبالانسر ندارید، و منطق انتخاب توی کلاینت انعطاف‌پذیره. هزینه‌ش اینه که منطق کشف و بالانس باید توی هر سرویس یا هر زبان پیاده و نگهداری بشه. این الگو رو توی بستر مثال ⁨Netflix⁩ و ⁨Eureka⁩ می‌بینیم، نه به‌عنوان تنها راه.

الگوی بعدی همین تصمیم رو از اپ بیرون می‌آره و پشت یه آدرس پایدار می‌ذاره.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Server-Side Discovery</div>

# Client Calls a Stable Address

<div class="sc-lead"><b>Client</b> → <b>Load balancer / router</b> → <b>Healthy instance</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="140" :scale="0.7" label="Client" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="100" :y1="140" :x2="350" :y2="140" color="#5eead4" :width="2.4" flow :gap1="28" :gap2="28" />
    <text x="225" y="120" fill="#99f6e4" style="font-size:12px" font-weight="700">stable address</text>
    <ScGlyph kind="lb" :x="350" :y="140" :scale="0.8" state="ok" label="Load balancer / router" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="350" :y1="140" :x2="350" :y2="30" color="#f4c14a" :width="2" :gap1="28" :gap2="8" />
    <rect x="250" y="10" width="200" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="350" y="36" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Registry</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <ScArrow :x1="350" :y1="140" :x2="640" :y2="55" color="#a5b4fc" :width="2.2" flow :gap1="28" :gap2="20" />
    <ScArrow :x1="350" :y1="140" :x2="640" :y2="140" color="#a5b4fc" :width="2.2" flow :gap1="28" :gap2="20" />
    <ScArrow :x1="350" :y1="140" :x2="640" :y2="225" color="#a5b4fc" :width="2.2" flow :gap1="28" :gap2="20" />
    <ScGlyph kind="app" :x="640" :y="55" :scale="0.55" state="ok" label="payment-1" :labelSize="11" />
    <ScGlyph kind="app" :x="640" :y="140" :scale="0.55" state="ok" label="payment-2" :labelSize="11" />
    <ScGlyph kind="app" :x="640" :y="225" :scale="0.55" state="ok" label="payment-3" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨server-side discovery⁩ کلاینت به یه آدرس پایدار لودبالانسر یا روتر زنگ می‌زنه. اون مؤلفه رجیستری رو می‌بینه، یا از به‌روزرسانی‌هاش تغذیه می‌شه، و درخواست رو به یکی از نمونه‌های سالم ⁨payment⁩ می‌فرسته. مسیر اینه: کلاینت، بعد لودبالانسر یا روتر، بعد نمونه‌ی سالم.

کلاینت اپ ساده‌تر می‌مونه. لازم نیست منطق کشف و انتخاب رو خودش داشته باشه. در عوض یه پرش اضافه روی مسیر درخواست دارید، و خود لودبالانسر مؤلفه‌ی حیاتی می‌شه که باید در دسترس و درست کار کنه. مثال عمومی این جلسه لودبالانسر ⁨AWS⁩ و ⁨target group⁩هاست.

یه راه رایج برای افشای نام پایدار ⁨DNS⁩ـه. ولی ⁨DNS⁩ چالش کهنگی خودش رو هم میاره.

</div>
-->

---
layout: default
class: sc
section: DNS
---

<div class="sc-kicker">DNS-Based Discovery</div>

# payment.internal → Current Instance Addresses

<div class="sc-lead">Broad client support — watch <b>TTL and caching</b> and <b>long-lived connections</b>.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="220" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="150" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">payment.internal</text>
    <text x="150" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">service name</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="270" :y1="85" :x2="360" :y2="85" color="#f4c14a" :width="2.3" />
    <rect x="370" y="40" width="160" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="450" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">DNS</text>
    <text x="450" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">resolves → IPs</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="530" :y1="85" :x2="700" :y2="50" color="#5eead4" :width="2.2" :gap1="4" :gap2="18" />
    <ScArrow :x1="530" :y1="85" :x2="820" :y2="50" color="#5eead4" :width="2.2" :gap1="4" :gap2="18" />
    <ScArrow :x1="530" :y1="85" :x2="760" :y2="130" color="#f87171" :width="2" dashed :gap1="4" :gap2="18" />
    <ScGlyph kind="app" :x="700" :y="50" :scale="0.5" state="ok" label="10.0.2.11" :labelSize="11" />
    <ScGlyph kind="app" :x="820" :y="50" :scale="0.5" state="ok" label="10.0.2.18" :labelSize="11" />
    <ScGlyph kind="app" :x="760" :y="130" :scale="0.5" state="dim" label="old · removed" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="40" y="180" width="400" height="90" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="240" y="220" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">TTL and caching</text>
    <text x="240" y="248" text-anchor="middle" fill="#93a6bd" style="font-size:13px">short TTL → fresher, more lookups</text>
    <rect x="480" y="180" width="400" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="220" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Long-lived connections</text>
    <text x="680" y="248" text-anchor="middle" fill="#93a6bd" style="font-size:13px">keep-alive / HTTP/2 / gRPC may stick</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨DNS⁩ می‌تونه نام سرویس رو به آدرس فعلی نمونه‌ها ترجمه کنه. مثلاً ⁨payment.internal⁩ بره به آدرس‌های الان. تقریباً توی همه‌ی کلاینت‌ها پشتیبانی می‌شه. مثال این جلسه ⁨Consul DNS⁩ـه.

چالش اصلی کهنگیه. کلاینت‌ها و کش‌های میانی جواب ⁨DNS⁩ رو تا مدت ⁨TTL⁩ نگه می‌دارن. ⁨TTL⁩ کوتاه‌تر پنجره‌ی کهنگی رو کم می‌کنه، ولی تعداد ⁨lookup⁩ رو زیاد می‌کنه. حتی بعد از تغییر ⁨DNS⁩، اتصال طولانی‌عمر، مثل ⁨HTTP keep-alive⁩، ⁨HTTP/2⁩، یا ⁨gRPC⁩، ممکنه همچنان به نمونه‌ی قدیمی بچسبه.

پس ⁨DNS⁩ سازگار و ساده به نظر می‌رسه، ولی باید با کش، ⁨TTL⁩، و اتصال ماندگار طراحی بشه. حالا ببینیم ⁨Kubernetes⁩ چطور چند تا ایده‌ی قبلی رو با هم ترکیب می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Kubernetes
---

<div class="sc-kicker">Kubernetes Discovery</div>

# Call the Service Name

<div class="sc-lead"><b>payment</b> → <b>stable virtual IP</b> → <b>ready Pod</b></div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="150" :scale="0.6" label="Order Pod" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="90" :y1="120" :x2="280" :y2="55" color="#7dd3fc" :width="2" dashed :gap1="24" />
    <rect x="280" y="20" width="170" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="365" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Cluster DNS</text>
    <text x="365" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">resolve “payment”</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="125" :y1="150" :x2="280" :y2="150" color="#5eead4" :width="2.3" flow />
    <rect x="280" y="110" width="200" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="380" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Service VIP</text>
    <text x="380" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. 10.96.0.100</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :x1="480" :y1="150" :x2="640" :y2="60" color="#a5b4fc" :width="2.1" flow :gap2="18" />
    <ScArrow :x1="480" :y1="150" :x2="640" :y2="150" color="#a5b4fc" :width="2.1" flow :gap2="18" />
    <ScArrow :x1="480" :y1="150" :x2="640" :y2="240" color="#a5b4fc" :width="2.1" flow :gap2="18" />
    <ScGlyph kind="app" :x="700" :y="60" :scale="0.5" state="ok" label="Payment Pod" :labelSize="11" />
    <ScGlyph kind="app" :x="700" :y="150" :scale="0.5" state="ok" label="Payment Pod" :labelSize="11" />
    <ScGlyph kind="app" :x="700" :y="240" :scale="0.5" state="ok" label="Payment Pod" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.55s">
    <text x="700" y="290" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ready endpoints only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨Kubernetes⁩ اپ معمولاً نام پایدار ⁨Service⁩ رو صدا می‌زنه. مثلاً ⁨payment⁩. ⁨DNS⁩ خوشه اون رو به یه آدرس مجازی پایدار ترجمه می‌کنه. مثال آموزشی مثل ⁨10.96.0.100⁩ فقط برای تصوره. ترافیک می‌ره سمت یکی از ⁨Pod⁩های آماده‌ی پشت اون ⁨Service⁩.

خود پلتفرم عضویت ⁨Pod⁩ها رو دنبال می‌کنه. وقتی ⁨Pod⁩ شروع می‌شه، متوقف می‌شه، یا توی ⁨readiness check⁩ شکست می‌خوره، فهرست ⁨endpoint⁩های آماده به‌روز می‌شه. از دید اپ، آدرس منطقی ثابت مونده. از دید زیرساخت، مقصدها مدام عوض می‌شن.

اسلاید بعدی قطعات پشت همین نام رو اسم می‌بره، بدون اینکه بریم توی جزئیات پیاده‌سازی فراتر از همین تصویر.

</div>
-->

---
layout: default
class: sc
section: Kubernetes
---

<div class="sc-kicker">Kubernetes Pieces</div>

# Third-Party Registration · DNS · Stable-Address Routing

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="280" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="60" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Third-party registration</text>
    <text x="170" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Platform tracks Pods</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">EndpointSlices</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="330" y="20" width="260" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">DNS</text>
    <text x="460" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Name → Service</text>
    <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CoreDNS</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="610" y="20" width="280" height="120" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Stable-address routing</text>
    <text x="750" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">VIP → ready Pod</text>
    <text x="750" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">kube-proxy · eBPF</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="30" y="170" width="540" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="300" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">kube-proxy (iptables / IPVS)</text>
    <text x="300" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:13px">or eBPF networking, e.g. Cilium</text>
    <text x="300" y="268" text-anchor="middle" fill="#93a6bd" style="font-size:13px">forwards Service traffic to ready endpoints</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="590" y="170" width="300" height="120" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="740" y="215" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Headless Service</text>
    <text x="740" y="245" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">returns Pod IPs directly</text>
    <text x="740" y="270" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reach specific Pods</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Kubernetes⁩ ایده‌های قبلی رو ترکیب می‌کنه. ثبت شخص ثالث توسط پلتفرم. ⁨lookup⁩ با ⁨DNS⁩ خوشه، مثل ⁨CoreDNS⁩. و مسیریابی از آدرس پایدار ⁨Service⁩ به ⁨endpoint⁩های آماده که توی ⁨EndpointSlices⁩ نگه داشته می‌شن. ارسال ترافیک اغلب با ⁨kube-proxy⁩ انجام می‌شه، در حالت ⁨iptables⁩ یا ⁨IPVS⁩، یا با شبکه‌ی مبتنی بر ⁨eBPF⁩ مثل ⁨Cilium⁩.

⁨Headless Service⁩ مسیر متفاوتیه. به‌جای یه ⁨VIP⁩ واحد، مستقیم ⁨IP⁩های ⁨Pod⁩ رو برمی‌گردونه. مفید وقتی کلاینت باید به ⁨Pod⁩های مشخص برسه، مثلاً اعضای یه خوشه‌ی دیتابیس.

حالا از خوشه‌ی اپ فاصله می‌گیریم و به خود رجیستری به‌عنوان زیرساخت حیاتی نگاه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Registry Availability</div>

# The Registry Must Stay Available

<div class="sc-lead"><b>Consistency-oriented:</b> Consul / etcd / ZooKeeper · <b>Availability-oriented:</b> Eureka</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="10" width="420" height="160" rx="16" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="240" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Registry cluster · partition</text>
    <rect x="55" y="70" width="140" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="125" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Majority</text>
    <rect x="270" y="70" width="140" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="340" y="100" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Minority</text>
    <text x="340" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">may stop ops</text>
    <line x1="205" y1="105" x2="260" y2="105" stroke="#f87171" stroke-width="2.5" stroke-dasharray="6 5" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="480" y="10" width="410" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="685" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Eureka · availability-oriented</text>
    <text x="685" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">May serve last-known data</text>
    <text x="685" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">during network trouble</text>
    <text x="685" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:12px">possibly stale</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="120" y="195" width="680" height="70" rx="14" fill="rgba(94,234,212,0.10)" stroke="#5eead4" />
    <text x="460" y="225" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Cached results can bridge a short outage</text>
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Jittered refresh after recovery avoids a thundering herd</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رجیستری زیرساخت حیاتیه، برای همین معمولاً خوشه‌ای اجرا می‌شه. دو گرایش رو کنار هم بذارید.

رویکرد مبتنی بر اجماع و سازگاری، مرتبط با ⁨Consul⁩، ⁨etcd⁩، و ⁨ZooKeeper⁩. اگه گره‌ای به اکثریت نرسه، ممکنه بعضی عملیات متوقف بشن.

رویکرد دسترس‌پذیری‌محور ⁨Eureka⁩. توی اختلال شبکه ممکنه آخرین اطلاعات شناخته‌شده رو سرو کنه، حتی اگه کهنه باشه.

کمی کهنگی توی کشف اغلب قابل تحمله، چون تماس‌گیرنده می‌تونه نمونه‌ی دیگه‌ای رو امتحان کنه. کلاینت‌ها ممکنه نتیجه رو کش کنن تا قطعی کوتاه رجیستری رو رد کنن. و بعد از بازیابی، فاصله‌های تازه‌سازی با ⁨jitter⁩ کمک می‌کنه همه هم‌زمان به رجیستری هجوم نبرن.

ولی حتی با رجیستری سالم، داده می‌تونه لحظه‌ای عقب باشه. اسلاید بعدی همین رو جدی می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Stale Data
---

<div class="sc-kicker">Stale Discovery</div>

# Discovery Is Never Perfectly Current

<div class="sc-lead">Safeguards: <b>Timeouts</b> · <b>Safe retries</b> · <b>Stop routing after repeated failures</b></div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="180" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Discovery response</text>
    <text x="180" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">still lists failed instance</text>
    <text x="180" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">update lag</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="320" :y1="90" :x2="500" :y2="60" color="#f87171" :width="2.3" :gap1="4" :gap2="20" />
    <ScArrow :x1="320" :y1="90" :x2="500" :y2="150" color="#34d399" :width="2.1" :gap1="4" :gap2="20" />
    <ScGlyph kind="app" :x="500" :y="60" :scale="0.55" state="hot" label="failed" :labelSize="11" />
    <ScGlyph kind="app" :x="500" :y="150" :scale="0.55" state="ok" label="healthy" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="620" y="20" width="260" height="200" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="750" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">CALLER DEFENSE</text>
    <rect x="645" y="75" width="210" height="36" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="750" y="98" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Timeouts</text>
    <rect x="645" y="125" width="210" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="148" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Safe retries</text>
    <rect x="645" y="175" width="210" height="36" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="198" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Stop bad targets</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="40" y="230" width="560" height="50" rx="12" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="320" y="262" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Retry only safe ops — a blind payment retry can charge twice</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بین شکست یه نمونه و به‌روز شدن کشف همیشه تأخیر هست. پس هیچ جوابی از رجیستری دقیقاً «همین الآن» نیست. تماس‌گیرنده نباید فرض کنه هر آدرسی که برمی‌گرده کار می‌کنه.

دفاع‌های اصلی. ⁨timeout⁩ تا روی نمونه‌ی مرده گیر نکنید. ⁨retry⁩ فقط برای عملیاتی که تکرارش امنه، مثل خوندن‌ها، یا درخواست با ⁨idempotency key⁩. و لودبالانسر یا کلاینتی که بعد از شکست‌های مکرر، ارسال به اون هدف رو متوقف کنه. ⁨retry⁩ کور یه پرداخت می‌تونه مشتری رو دو بار شارژ کنه.

کشف کمک می‌کنه نمونه‌های سالم رو پیدا کنید. تاب‌آوری روی مسیر درخواست هنوز لازمه. اسلاید بعدی سمت خروج امن نمونه رو می‌بینه: خاموشی آروم.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Graceful Shutdown</div>

# Stop New Traffic Before Exit

<div class="sc-lead"><b>Deregister or fail readiness</b> → <b>Stop new traffic</b> → <b>Finish in-flight</b> → <b>Exit</b></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="140" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="85" text-anchor="middle" fill="#fde68a" style="font-size:28px" font-weight="800">1</text>
    <text x="120" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Deregister /</text>
    <text x="120" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">fail readiness</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="230" :y1="110" :x2="270" :y2="110" color="#94a3b8" :width="2.2" />
    <rect x="280" y="40" width="180" height="140" rx="16" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="370" y="85" text-anchor="middle" fill="#fda4af" style="font-size:28px" font-weight="800">2</text>
    <text x="370" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Stop new traffic</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="470" :y1="110" :x2="510" :y2="110" color="#94a3b8" :width="2.2" />
    <rect x="520" y="40" width="180" height="140" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="610" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:28px" font-weight="800">3</text>
    <text x="610" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Finish</text>
    <text x="610" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">in-flight requests</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="710" :y1="110" :x2="750" :y2="110" color="#94a3b8" :width="2.2" />
    <rect x="760" y="40" width="140" height="140" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="830" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:28px" font-weight="800">4</text>
    <text x="830" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Exit</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Fewer errors during deployments and replacements</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Graceful shutdown⁩ یعنی قبل از خروج، اول نمونه رو از کشف خارج کنید، یا ⁨readiness⁩ رو fail کنید، تا ترافیک جدید قطع بشه. بعد به درخواست‌های در حال اجرا فرصت بدید تموم بشن. در نهایت ⁨process⁩ رو ببند.

اگه ناگهانی بکشیش، تماس‌گیرنده‌هایی که هنوز اون آدرس رو دارن، یا درخواست نیمه‌کاره، خطا می‌بینن. با ترتیب درست، ⁨deploy⁩ و جایگزینی نمونه‌ها آروم‌تر می‌شه و به همون دفاع‌هایی که برای داده‌ی کهنه گفتیم کمتر فشار میاد.

تا اینجا کشف یا توی اپ بود یا توی پلتفرم و لودبالانسر. الگوی بعدی منطق رو کنار تماس‌گیرنده می‌ذاره، ولی بیرون از کد اپ: توی ⁨sidecar⁩.

</div>
-->

---
layout: default
class: sc
section: Service Mesh
---

<div class="sc-kicker">Service Mesh</div>

# The Proxy Handles Discovery

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="80" width="200" height="150" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="140" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Order Service</text>
    <text x="140" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no discovery code</text>
    <rect x="70" y="170" width="140" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="140" y="196" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Sidecar Proxy</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :points="[[140,80],[140,40],[360,40]]" color="#f4c14a" :width="2.2" />
    <rect x="360" y="20" width="220" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="470" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Mesh Control Plane</text>
    <text x="470" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">healthy instances</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="240" :y1="190" :x2="640" :y2="190" color="#5eead4" :width="2.4" flow />
    <rect x="640" y="80" width="240" height="150" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="760" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Payment Service</text>
    <text x="760" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">receives traffic</text>
    <rect x="690" y="170" width="140" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="760" y="196" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Sidecar / service</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="460" y="275" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Envoy-style sidecars · also retries, timeouts, service-to-service encryption</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی ⁨service mesh⁩ منطق کشف و مسیریابی می‌ره سمت ⁨proxy⁩های ⁨sidecar⁩، مثل ⁨Envoy⁩، که با یه ⁨control plane⁩ هماهنگن. ⁨Order Service⁩ از دید شبکه از کنار خودش عبور می‌کنه. ⁨sidecar⁩ اطلاعات نمونه‌های سالم رو می‌گیره و درخواست رو جلو می‌بره. اپ کد کشف نداره.

از نظر نزدیکی تصمیم به تماس‌گیرنده، به ⁨client-side⁩ شبیهه، ولی مالکیت منطق بیرون از اپه. همون ⁨proxy⁩ها می‌تونن دغدغه‌ی شبکه‌ای مثل ⁨retry⁩، ⁨timeout⁩، و رمزنگاری سرویس‌به‌سرویس رو هم بردارن. در عوض زیرساخت بیشتری برای اجرا و دیباگ دارید. خیلی از سیستم‌ها بدون ⁨mesh⁩ هم خوب کار می‌کنن.

حالا چهار رویکرد اصلی رو کنار هم می‌ذاریم تا ببینیم تصمیم مسیریابی کجا گرفته می‌شه.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Compare the Approaches

<table class="sc-table flat mt-3" style="font-size:1.05rem">
  <thead>
    <tr>
      <th></th>
      <th class="up">Client-side</th>
      <th class="out">Server-side</th>
      <th>DNS</th>
      <th style="color:#fda4af">Service mesh</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Who picks</td>
      <td class="up">Caller</td>
      <td class="out">LB / router</td>
      <td>Client + resolver</td>
      <td style="color:#fda4af">Sidecar</td>
    </tr>
    <tr>
      <td>Discovery in app</td>
      <td class="up">Yes</td>
      <td class="out">No</td>
      <td>Usually light</td>
      <td style="color:#fda4af">No</td>
    </tr>
    <tr>
      <td>Extra hop</td>
      <td class="up">No</td>
      <td class="out">Yes</td>
      <td>Usually no</td>
      <td style="color:#fda4af">Local proxy</td>
    </tr>
    <tr>
      <td>Main risk</td>
      <td class="up">Logic in every service</td>
      <td class="out">LB is critical</td>
      <td>Stale cache / TTL</td>
      <td style="color:#fda4af">Ops &amp; debug cost</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول فقط اسکلت مقایسه‌ست. جزئیات رو شفاهی جمع کنیم.

⁨Client-side⁩: خود تماس‌گیرنده نمونه رو انتخاب می‌کنه. کشف توی اپ هست. پرش اضافه معمولاً ندارید. ریسک اصلیش اینه که منطق توی هر سرویس و هر زبان پخش می‌شه.

⁨Server-side⁩: لودبالانسر یا روتر انتخاب می‌کنه. کشف توی اپ نیست. یه پرش اضافه دارید. ریسک اصلیش اینه که خود لودبالانسر حیاتی می‌شه.

⁨DNS⁩: کلاینت به‌علاوه‌ی ⁨resolver⁩ انتخاب می‌کنن. منطق توی اپ معمولاً سبکه. ریسک اصلیش کش کهنه و ⁨TTL⁩ـه، و اتصال ماندگار.

⁨Service mesh⁩: ⁨sidecar⁩ انتخاب می‌کنه. کد کشف توی اپ نیست، تصمیم نزدیک تماس‌گیرنده‌ست، از راه ⁨proxy⁩ محلی. هزینه‌ش عملیات و دیباگه.

هیچ برنده‌ی جهانی وجود نداره. سوال اینه مالکیت مسیریابی کجاست و زمینه‌ی سیستم چیه. اسلاید بعدی همین رو به سه سناریوی عملی تبدیل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">When Do You Need It?</div>

# Match Discovery to Your Context

<div class="sc-grid-3 mt-3" style="gap:0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding:1rem; border-color:rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Kubernetes or similar</div>
<div class="sc-card-sub" style="margin-top:0.7rem; font-size:1rem; color:#eaf0f8">Use built-in discovery</div>
<div class="mt-3 text-sm muted">Stable Service names · ready Pods</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding:1rem; border-color:rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">VMs across environments</div>
<div class="sc-card-sub" style="margin-top:0.7rem; font-size:1rem; color:#eaf0f8">Consider Consul</div>
<div class="mt-3 text-sm muted">Shared registry across hosts</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding:1rem; border-color:rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size:1.15rem; color:#c7d2fe">Few, rarely changing</div>
<div class="sc-card-sub" style="margin-top:0.7rem; font-size:1rem; color:#eaf0f8">Stable load balancer may be enough</div>
<div class="mt-3 text-sm muted">Dedicated discovery layer optional</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.45s">
    <rect x="80" y="10" width="760" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="52" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Most useful when instances change often and many services talk</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Service discovery⁩ وقتی بیشترین ارزش رو داره که نمونه‌ها زیاد عوض می‌شن و سرویس‌های زیادی با هم حرف می‌زنن.

اگه روی ⁨Kubernetes⁩ یا پلتفرم مشابهی، کشف داخلی معمولاً همون چیزیه که باید استفاده کنید. نام پایدار ⁨Service⁩، و ⁨Pod⁩های آماده.

اگه سرویس‌ها روی ماشین مجازی توی محیط‌های مختلف پخشن، ابزاری مثل ⁨Consul⁩ می‌تونه رجیستری مشترک بین میزبان‌ها بده.

اگه تعداد سرورها کمه و خیلی کم عوض می‌شن، یه لودبالانسر پایدار اغلب کافیه و لایه‌ی کشف اختصاصی لازم نیست.

انتخاب به زمینه‌ی عملیاتی خودتون بستگی داره، نه به مد معماری. اسلاید بعدی کل مدل رو توی یه چرخه‌ی کوتاه جمع می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>

# Register → Check Health → Discover → Route → Handle Change

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="80" width="150" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="95" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Register</text>
    <text x="95" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">self or platform</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="175" :y1="125" :x2="215" :y2="125" color="#94a3b8" :width="2" />
    <rect x="220" y="80" width="150" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="295" y="120" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Check health</text>
    <text x="295" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ready to serve?</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="375" :y1="125" :x2="415" :y2="125" color="#94a3b8" :width="2" />
    <rect x="420" y="80" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="495" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Discover</text>
    <text x="495" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ask by name</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="575" :y1="125" :x2="615" :y2="125" color="#94a3b8" :width="2" />
    <rect x="620" y="80" width="130" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="685" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Route</text>
    <text x="685" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">pick &amp; call</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="755" :y1="125" :x2="790" :y2="125" color="#94a3b8" :width="2" />
    <rect x="795" y="80" width="105" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="847" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Handle</text>
    <text x="847" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">change</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="120" y="210" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="242" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Keep a current view of healthy instances — and design for stale data</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل سر تا سر اینه. نمونه ثبت می‌شه، خودش یا توسط پلتفرم. سلامت چک می‌شه تا فقط آماده‌ها توی نتایج بمونن. تماس‌گیرنده با نام کشف می‌کنه. درخواست مسیریابی و ارسال می‌شه. و سیستم باید تغییر نمونه، کهنگی داده، ⁨timeout⁩، ⁨retry⁩ امن، و خاموشی آروم رو تحمل کنه.

⁨Service discovery⁩ فهرست سالم‌ها رو نزدیک به واقعیت نگه می‌داره، ولی هیچ‌وقت جایگزین طراحی برای شکست و تغییر نمی‌شه. سوال پایانی دقیقاً روی محل تصمیم مسیریابی تمرکز می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing Question</div>

# Where Should Routing Decisions Live in Your System?

<div class="sc-lead">Application · Platform · DNS · Sidecar</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="190" height="140" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="135" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:18px" font-weight="800">Application</text>
    <text x="135" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">client-side</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="255" y="40" width="190" height="140" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="350" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">Platform</text>
    <text x="350" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">LB / Kubernetes</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="470" y="40" width="190" height="140" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="565" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">DNS</text>
    <text x="565" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">name → addresses</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="685" y="40" width="190" height="140" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="780" y="110" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Sidecar</text>
    <text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">service mesh</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:14px">No universal winner — match ownership, change rate, and ops capacity</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سوال پایانی برای سیستم خودتون: تصمیم مسیریابی باید کجا زندگی کنه؟ توی اپلیکیشن، توی پلتفرم، توی ⁨DNS⁩، یا توی ⁨sidecar⁩؟

به این‌ها فکر کنید. آدرس نمونه‌هاتون چقدر عوض می‌شه. مالکیت مسیریابی رو کجا می‌خواید نگه دارید. و ظرفیت عملیاتیتون برای رجیستری، لودبالانسر، یا ⁨mesh⁩ چقدره. جواب درست یه برچسب جهانی نیست. زمینه‌ی سیستم خودتونه.

مرسی که تا آخر موندید.

</div>
-->
