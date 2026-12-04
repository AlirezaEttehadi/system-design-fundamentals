---
theme: default
title: Message Brokers
info: |
  Message Brokers: Shared Infrastructure Between Producers and Consumers —
  System Design Fundamentals, Session 41.
  A Persian-narrated educational video covering why brokers sit in the middle,
  producer/broker/consumer roles, queue and pub/sub as patterns, RabbitMQ
  exchanges and topic routing, Kafka partitioned logs with offsets and replay,
  durability via persistence and replication, failover and duplicates,
  backpressure, throughput techniques, managed alternatives, selection by
  requirements, operational costs, and a reliability checklist.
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
duration: 11min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Message Brokers
  ogDescription: Shared Infrastructure Between Producers and Consumers
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 41</div>
<h1 style="font-size: 2.15rem; line-height: 1.05">Message Brokers:<br><span style="color:#99f6e4">Why Put a Broker in the Middle?</span></h1>
<div class="mt-3 text-base muted leading-snug">Order, inventory, billing, shipping, notifications, and analytics should not each reinvent storage, retries, and routing.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Producer</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Broker</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Consumer</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Direct Mesh</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<text x="230" y="22" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Direct connections</text>
<rect x="18" y="36" width="78" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="57" y="59" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Order</text>
<rect x="108" y="36" width="78" height="36" rx="8" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="147" y="59" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Inventory</text>
<rect x="198" y="36" width="78" height="36" rx="8" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="237" y="59" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Billing</text>
<rect x="288" y="36" width="78" height="36" rx="8" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="327" y="59" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Shipping</text>
<rect x="378" y="36" width="64" height="36" rx="8" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="410" y="59" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">Notify</text>
<path d="M96 54 H108" stroke="#fb7185" stroke-width="1.4" />
<path d="M186 54 H198" stroke="#fb7185" stroke-width="1.4" />
<path d="M276 54 H288" stroke="#fb7185" stroke-width="1.4" />
<path d="M366 54 H378" stroke="#fb7185" stroke-width="1.4" />
<path d="M57 72 V96 H237 V72" stroke="#fb7185" stroke-width="1.2" fill="none" opacity="0.55" />
<path d="M147 72 V88 H327" stroke="#fb7185" stroke-width="1.2" fill="none" opacity="0.45" />
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="40" y="108" width="380" height="52" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="230" y="130" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Each sender solves: down receivers · retries · routing · slow consumers</text>
<text x="230" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Plus knowing every peer address</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<line x1="30" y1="176" x2="430" y2="176" stroke="#2a3f5c" />
<text x="230" y="198" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Shared broker in the middle</text>
<rect x="40" y="214" width="90" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="85" y="239" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Order</text>
<rect x="40" y="264" width="90" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="85" y="289" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Billing</text>
<path d="M130 234 H175" stroke="#d8b4fe" stroke-width="2" />
<path d="M130 284 H175" stroke="#d8b4fe" stroke-width="2" />
<polygon points="175,229 187,234 175,239" fill="#d8b4fe" />
<polygon points="175,279 187,284 175,289" fill="#d8b4fe" />
<rect x="190" y="228" width="110" height="72" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="245" y="268" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Broker</text>
<path d="M300 248 H340" stroke="#34d399" stroke-width="2" />
<path d="M300 280 H340" stroke="#34d399" stroke-width="2" />
<polygon points="340,243 352,248 340,253" fill="#34d399" />
<polygon points="340,275 352,280 340,285" fill="#34d399" />
<rect x="355" y="214" width="90" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="400" y="239" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Inventory</text>
<rect x="355" y="264" width="90" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="400" y="289" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Analytics</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی چهل‌ویکم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Message Brokers⁩ است.

فرض کنید ده‌ها سرویس بک‌اند دارید: سرویس سفارش به ⁨Inventory⁩، ⁨Billing⁩ و ⁨Shipping⁩ رویداد می‌فرستد؛ ⁨Billing⁩ به اعلان‌ها و ⁨Analytics⁩ پیام می‌دهد. اگر هر سرویس مستقیم به بقیه وصل شود، هر تیم باید خودش جواب این‌ها را بسازد: اگر گیرنده خاموش باشد پیام کجا برود؟ چند بار ⁨Retry⁩؟ فرستنده از کجا بداند چه کسی چه پیامی می‌خواهد؟ و اگر یک گیرنده خیلی کند باشد چه؟

با رشد تعداد سرویس‌ها، این تارِ اتصال مستقیم سخت مدیریت می‌شود. ⁨Message Broker⁩ یک زیرساخت مشترک در وسط می‌گذارد تا هر فرستنده مجبور نباشد خودش ⁨Storage⁩، ⁨Retry⁩ و ⁨Routing⁩ را دوباره اختراع کند.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Basics · Roles &amp; Patterns</div>

# What Is a Message Broker?

<div class="sc-lead">Producers reach the broker — not every consumer. Queues and pub/sub are patterns; brokers implement them.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="70" width="170" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="115" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Producer</text>
<text x="115" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">sends messages</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M200 120 H270" stroke="#d8b4fe" stroke-width="2.6" />
<polygon points="270,115 282,120 270,125" fill="#d8b4fe" />
<rect x="290" y="50" width="280" height="140" rx="18" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="430" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size: 17px" font-weight="800">Message Broker</text>
<text x="430" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">server or cluster</text>
<text x="430" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">receives · delivers</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M570 120 H640" stroke="#34d399" stroke-width="2.6" />
<polygon points="640,115 652,120 640,125" fill="#34d399" />
<rect x="660" y="70" width="220" height="100" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="770" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Consumer</text>
<text x="770" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">receives messages</text>
</g>
<g v-click class="sc-in" style="--d:.32s">
<rect x="60" y="220" width="800" height="60" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="246" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Patterns: message queues · pub/sub &nbsp;|&nbsp; Brokers: RabbitMQ · Kafka · SQS · Pub/Sub · NATS</text>
<text x="460" y="268" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Producer needs the broker address — not who consumes or whether they are online</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Message Broker⁩ یک سرور—یا معمولاً یک ⁨Cluster⁩ از سرورها—است که پیام را از ⁨Producer⁩ می‌گیرد و به ⁨Consumer⁩ می‌رساند.

⁨Producer⁩ نیازی ندارد بداند مصرف‌کننده‌ها کی‌اند، کجا اجرا می‌شوند، یا همین الان آنلاین‌اند یا نه؛ فقط باید بداند چطور به ⁨Broker⁩ برسد.

در فصل‌های قبل ⁨Message Queue⁩ و ⁨Pub/Sub⁩ را به‌عنوان الگو دیدیم. ⁨Broker⁩ سیستمی است که آن الگوها را پیاده می‌کند. مثال‌های منبع: ⁨RabbitMQ⁩، ⁨Apache Kafka⁩، ⁨Amazon SQS⁩، ⁨Google Cloud Pub/Sub⁩ و ⁨NATS⁩—و بیشترشان شکلی از هر دو الگو را پشتیبانی می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Duties
---

<div class="sc-kicker">Duties · Store → Protect</div>

# Five Broker Responsibilities

<div class="sc-lead">Store, route, deliver, track, and protect — then acknowledge the producer’s publish.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="40" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="80" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<text x="80" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">publish</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M140 75 H185" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="185,70 197,75 185,80" fill="#d8b4fe" />
<rect x="205" y="20" width="500" height="170" rx="18" fill="rgba(216,180,254,0.08)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="455" y="48" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Broker path</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="230" y="66" width="88" height="56" rx="10" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
<text x="274" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Store</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<path d="M318 94 H348" stroke="#d8b4fe" stroke-width="2" />
<polygon points="348,89 360,94 348,99" fill="#d8b4fe" />
<rect x="360" y="66" width="88" height="56" rx="10" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
<text x="404" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Route</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M448 94 H478" stroke="#d8b4fe" stroke-width="2" />
<polygon points="478,89 490,94 478,99" fill="#d8b4fe" />
<rect x="490" y="66" width="88" height="56" rx="10" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
<text x="534" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Deliver</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<path d="M578 94 H608" stroke="#d8b4fe" stroke-width="2" />
<polygon points="608,89 620,94 608,99" fill="#d8b4fe" />
<rect x="620" y="66" width="68" height="56" rx="10" fill="rgba(216,180,254,0.18)" stroke="#d8b4fe" />
<text x="654" y="100" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Track</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<rect x="300" y="138" width="310" height="36" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="455" y="161" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Protect from overload</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<path d="M205 100 H140" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 3" />
<polygon points="140,95 128,100 140,105" fill="#f4c14a" />
<text x="165" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">ack publish</text>
<path d="M705 94 H760" stroke="#34d399" stroke-width="2.2" />
<polygon points="760,89 772,94 760,99" fill="#34d399" />
<rect x="780" y="55" width="120" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="840" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Consumer</text>
<text x="840" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">push or pull</text>
</g>
<g class="sc-in" style="--d:.3s">
<text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Store on disk · choose destinations · push/pull · progress &amp; redelivery · overload protection</text>
<text x="460" y="270" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Internals differ — this is the shared job description, not identical plumbing</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در سطح بالا، تقریباً هر ⁨Broker⁩ این مسئولیت‌ها را دارد: ⁨Store⁩—پیام را می‌پذیرد و معمولاً روی دیسک نگه می‌دارد تا بعد از کرش زنده بماند؛ ⁨Route⁩—به مقصد درست می‌فرستد، یک صف، چند صف، یا یک ⁨Topic⁩؛ ⁨Deliver⁩—با ⁨Push⁩ یا ⁨Pull⁩ به مصرف‌کننده می‌رساند؛ ⁨Track⁩—پیشرفت پردازش را دنبال می‌کند تا بداند بعد از خرابی چه چیزی را دوباره بدهد؛ و ⁨Protect⁩—از خودش و مصرف‌کننده‌ها در برابر اضافه‌بار محافظت می‌کند.

⁨Producer⁩ پیام را ⁨Publish⁩ می‌کند و ⁨Broker⁩ می‌تواند دریافت را تأیید کند—ولی این به معنی یکسان بودن داخلی همه‌ی ⁨Broker⁩ها نیست. تفاوت‌ها درست در همین پنج کار دیده می‌شود؛ روشن‌ترین مقایسه بین ⁨RabbitMQ⁩ و ⁨Kafka⁩ است.

</div>
-->

---
layout: default
class: sc
section: RabbitMQ
---

<div class="sc-kicker">RabbitMQ · Exchanges</div>

# RabbitMQ: Exchanges and Bindings

<div class="sc-lead">Publish to an exchange. Bindings decide which queues get a copy. Messages carry a routing key.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="110" width="130" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="85" y="145" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Producer</text>
<text x="85" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">routing key</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M150 150 H210" stroke="#d8b4fe" stroke-width="2.4" />
<polygon points="210,145 222,150 210,155" fill="#d8b4fe" />
<rect x="230" y="90" width="180" height="120" rx="16" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="320" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Exchange</text>
<text x="320" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">routing component</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<path d="M410 130 H470" stroke="#d8b4fe" stroke-width="2" />
<path d="M410 170 H470" stroke="#d8b4fe" stroke-width="2" />
<polygon points="470,125 482,130 470,135" fill="#d8b4fe" />
<polygon points="470,165 482,170 470,175" fill="#d8b4fe" />
<text x="440" y="112" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">bindings</text>
<rect x="490" y="55" width="170" height="70" rx="12" fill="rgba(216,180,254,0.16)" stroke="#d8b4fe" />
<text x="575" y="96" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Queue A</text>
<rect x="490" y="150" width="170" height="70" rx="12" fill="rgba(216,180,254,0.16)" stroke="#d8b4fe" />
<text x="575" y="191" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Queue B</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<path d="M660 90 H720" stroke="#34d399" stroke-width="2" />
<path d="M660 185 H720" stroke="#34d399" stroke-width="2" />
<polygon points="720,85 732,90 720,95" fill="#34d399" />
<polygon points="720,180 732,185 720,190" fill="#34d399" />
<rect x="740" y="55" width="150" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="815" y="96" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Consumer</text>
<rect x="740" y="150" width="150" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="815" y="191" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Consumer</text>
</g>
<g v-click class="sc-in" style="--d:.34s">
<rect x="40" y="240" width="840" height="52" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="272" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">
<tspan fill="#c7d2fe" font-weight="700">Direct</tspan> exact key ·
<tspan fill="#c7d2fe" font-weight="700"> Fanout</tspan> all bound ·
<tspan fill="#c7d2fe" font-weight="700"> Topic</tspan> wildcards ·
<tspan fill="#c7d2fe" font-weight="700"> Headers</tspan> by headers
</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨RabbitMQ⁩، ⁨Producer⁩ پیام را مستقیم به صف نمی‌فرستد؛ به ⁨Exchange⁩ می‌فرستد. ⁨Exchange⁩ یک جزء مسیریابی است: به پیام نگاه می‌کند و تصمیم می‌گیرد کدام صف‌ها یک کپی بگیرند.

صف‌ها با ⁨Binding⁩ به ⁨Exchange⁩ وصل می‌شوند—قواعدی که می‌گویند صف چه پیام‌هایی می‌خواهد. هر پیام یک ⁨Routing Key⁩ کوتاه دارد، مثل ⁨order.created⁩.

انواع ⁨Exchange⁩ در منبع: ⁨Direct⁩—تطبیق دقیق کلید؛ ⁨Fanout⁩—نادیده گرفتن کلید و کپی به همه‌ی صف‌های متصل؛ ⁨Topic⁩—تطبیق با الگو و ⁨Wildcard⁩؛ ⁨Headers⁩—مسیریابی بر اساس ⁨Header⁩های پیام به‌جای کلید.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">RabbitMQ · Topic Example</div>

# RabbitMQ Topic Routing Example

<div class="sc-lead">Routing key <code>order.created.us</code> — two matches, one miss. Add a queue without changing the publisher.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="200" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="130" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<text x="130" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-family="var(--slidev-font-mono)">order.created.us</text>
<path d="M230 65 H290" stroke="#a5b4fc" stroke-width="2.2" />
<polygon points="290,60 302,65 290,70" fill="#a5b4fc" />
<rect x="310" y="30" width="160" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
<text x="390" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Topic exchange</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<path d="M390 100 V130 H120" stroke="#34d399" stroke-width="2" fill="none" />
<path d="M390 130 H390" stroke="#34d399" stroke-width="2" />
<path d="M390 130 H660" stroke="#34d399" stroke-width="2" />
<polygon points="115,130 120,142 125,130" fill="#34d399" />
<rect x="30" y="150" width="220" height="88" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="140" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">US Orders Queue</text>
<text x="140" y="204" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">order.*.us</text>
<text x="140" y="226" text-anchor="middle" fill="#34d399" style="font-size: 12px" font-weight="700">MATCH · * = one word</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<polygon points="385,130 390,142 395,130" fill="#34d399" />
<rect x="280" y="150" width="220" height="88" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="390" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">All Orders Queue</text>
<text x="390" y="204" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">order.#</text>
<text x="390" y="226" text-anchor="middle" fill="#34d399" style="font-size: 12px" font-weight="700">MATCH · # = zero+ words</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<polygon points="655,130 660,142 665,130" fill="#fb7185" />
<rect x="540" y="150" width="220" height="88" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="650" y="180" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Payments Queue</text>
<text x="650" y="204" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-family="var(--slidev-font-mono)">payment.#</text>
<text x="650" y="226" text-anchor="middle" fill="#fb7185" style="font-size: 12px" font-weight="700">NO MATCH</text>
</g>
<g v-click class="sc-in" style="--d:.34s">
<rect x="100" y="260" width="720" height="36" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="460" y="283" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">New queue + binding → start receiving without changing the publisher</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨Routing Key⁩ها به شکل ⁨entity.action.region⁩ هستند؛ مثال منبع: ⁨order.created.us⁩.

صف با ⁨Binding⁩ ⁨order.*.us⁩ هر رویداد سفارش از منطقه‌ی آمریکا را می‌گیرد، چون ⁨*⁩ دقیقاً یک کلمه را می‌گیرد. صف با ⁨order.#⁩ همه‌ی رویدادهای سفارش را می‌گیرد، چون ⁨#⁩ صفر یا چند کلمه را می‌گیرد. صف با ⁨payment.#⁩ این پیام را اصلاً نمی‌گیرد.

همین انعطاف یعنی می‌توانید مصرف‌کننده‌ی جدید بیاورید، صف و ⁨Binding⁩ درست بسازید، و بدون تغییر ⁨Publisher⁩ فقط پیام‌های لازم را بگیرید.

</div>
-->

---
layout: default
class: sc
section: Kafka
---

<div class="sc-kicker">Kafka · Partitioned Log</div>

# Kafka: A Partitioned Append-Only Log

<div class="sc-lead">No broker-side exchanges. Topics split into partitions; same key → same partition → order there.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="110" width="140" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="90" y="145" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Producer</text>
<text x="90" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">hash customerId</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M160 150 H220" stroke="#5eead4" stroke-width="2.4" />
<polygon points="220,145 232,150 220,155" fill="#5eead4" />
<rect x="240" y="40" width="640" height="230" rx="18" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.6" />
<text x="560" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">orders topic</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<rect x="280" y="95" width="560" height="48" rx="10" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="320" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">P0</text>
<rect x="360" y="105" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="380" y="124" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px">0</text>
<rect x="415" y="105" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="435" y="124" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px">1</text>
<rect x="470" y="105" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="490" y="124" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px">2</text>
<rect x="525" y="105" width="40" height="28" rx="5" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" stroke-dasharray="4 3" />
<text x="700" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">offsets per partition</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<rect x="280" y="160" width="560" height="48" rx="10" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="320" y="190" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">P1</text>
<rect x="360" y="170" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="380" y="189" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px">0</text>
<rect x="415" y="170" width="40" height="28" rx="5" fill="rgba(216,180,254,0.35)" stroke="#d8b4fe" />
<text x="435" y="189" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px">1</text>
<rect x="470" y="170" width="40" height="28" rx="5" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
<text x="490" y="189" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">2</text>
<text x="620" y="190" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">append-only log</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="280" y="225" width="560" height="30" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="560" y="245" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Same customerId → same partition → ordered within that partition only</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Kafka⁩ رویکرد خیلی متفاوتی دارد: داخل ⁨Broker⁩ خبری از ⁨Exchange⁩ و قواعد مسیریابی شبیه ⁨RabbitMQ⁩ نیست.

⁨Producer⁩ به یک ⁨Topic⁩ می‌نویسد و ⁨Topic⁩ به ⁨Partition⁩ها تقسیم می‌شود. هر ⁨Partition⁩ یک ⁨Append-only Log⁩ روی دیسک است؛ پیام جدید به انتها اضافه می‌شود و یک شماره‌ی ترتیبی به نام ⁨Offset⁩ می‌گیرد—⁨Offset⁩ متعلق به همان ⁨Partition⁩ است، نه کل ⁨Topic⁩.

معمولاً با ⁨Hash⁩ کردن کلید پیام—مثل ⁨customerId⁩—⁨Partition⁩ انتخاب می‌شود. پیام‌های با کلید یکسان به همان ⁨Partition⁩ می‌روند و همان‌جا مرتب می‌مانند. ترتیب سراسری روی همه‌ی ⁨Topic⁩ را ادعا نکنید.

</div>
-->

---
layout: default
class: sc
section: Replay
---

<div class="sc-kicker">Kafka · Offsets &amp; Retention</div>

# Kafka: Offsets, Retention, and Replay

<div class="sc-lead">Reading does not delete. Groups advance independently; rewind an offset to replay.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="460" y="28" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">One partition log (example retention: seven days or size limit)</text>
<rect x="80" y="50" width="760" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<rect x="110" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="135" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">0</text>
<rect x="180" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="205" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">1</text>
<rect x="250" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="275" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">2</text>
<rect x="320" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="345" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">3</text>
<rect x="390" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="415" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">4</text>
<rect x="460" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="485" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">5</text>
<rect x="530" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.4)" stroke="#d8b4fe" />
<text x="555" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px">6</text>
<rect x="600" y="68" width="50" height="34" rx="6" fill="rgba(216,180,254,0.25)" stroke="#d8b4fe" stroke-dasharray="4 3" />
<text x="720" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">still retained</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M415 120 V155" stroke="#34d399" stroke-width="2.2" />
<polygon points="410,155 415,167 420,155" fill="#34d399" />
<rect x="280" y="175" width="270" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="415" y="206" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Billing group @ offset 4</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<path d="M275 120 V155" stroke="#7dd3fc" stroke-width="2.2" />
<polygon points="270,155 275,167 280,155" fill="#7dd3fc" />
<rect x="80" y="175" width="180" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="170" y="206" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Analytics @ offset 2</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="580" y="160" width="280" height="110" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="720" y="195" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Committed offsets</text>
<text x="720" y="220" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stored in internal offset topic</text>
<text x="720" y="245" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Move earlier → replay</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مصرف‌کننده‌ها از ⁨Partition⁩ می‌خوانند و ⁨Offset⁩ رسیده‌شان را نگه می‌دارند. ⁨Kafka⁩ این ⁨Offset⁩های ⁨Commit⁩شده را در یک ⁨Topic⁩ داخلی ذخیره می‌کند تا بعد از ⁨Restart⁩ از همان‌جا ادامه دهند.

مهم‌ترین تفاوت: خواندن پیام را حذف نمی‌کند. ⁨Kafka⁩ پیام را برای دوره‌ی ⁨Retention⁩ پیکربندی‌شده نگه می‌دارد—مثلاً هفت روز—یا تا وقتی ⁨Partition⁩ به حد اندازه برسد. این‌ها مثال‌اند، نه قانون جهانی.

چند ⁨Consumer Group⁩ می‌توانند همان داده را بخوانند، هر کدام در موقعیت خودش—مثل ⁨Billing⁩ جلوتر و ⁨Analytics⁩ عقب‌تر—و هر کدام می‌تواند ⁨Offset⁩ را عقب ببرد و ⁨Replay⁩ کند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Compare · Two Philosophies</div>

# Two Designs, Different Strengths

<div class="sc-lead">RabbitMQ: smart broker routing and per-message tracking. Kafka: retained logs and consumer-managed progress.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">RabbitMQ</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.5">
Smart broker · simple consumers<br>
Exchanges &amp; bindings route<br>
Removed after acknowledgment<br>
Broker tracks each message<br>
Natural fit: task queues, retries,<br>priorities, flexible routing
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">Kafka</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.5">
Simple broker · smarter consumers<br>
Producer picks partition by key<br>
Kept until retention expires<br>
Group commits an offset · replay<br>
Natural fit: high-throughput streams,<br>independent readers
</div>
</div>
</div>
<div v-click class="sc-card sc-in mt-3" style="--d:.24s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.88rem; color: #fde68a; font-weight: 700">Neither approach is better in general — choose by workload</div>
</div>
<!--
<div dir="rtl" lang="fa">

این دو طراحی دو فلسفه‌اند. ⁨RabbitMQ⁩ اغلب ⁨Broker⁩ هوشمند با مصرف‌کننده‌ی ساده‌تر توصیف می‌شود: مسیریابی، پیگیری تک‌تک پیام، و حذف بعد از ⁨Acknowledgment⁩. برای صف کار، ⁨Retry⁩، اولویت، و مسیریابی انعطاف‌پذیر طبیعی است.

⁨Kafka⁩ نزدیک‌تر به ⁨Broker⁩ ساده‌تر با مصرف‌کننده‌ی هوشمندانه‌تر است: تمرکز روی ⁨Log⁩ مرتب با توان بالا؛ مصرف‌کننده تصمیم می‌گیرد از کجا بخواند و پیشرفت خودش را مدیریت کند. برای جریان رویداد پرتوان، نگهداری طولانی، ⁨Replay⁩، و خوانندگان مستقل مناسب‌تر است.

هیچ‌کدام به‌طور کلی «بهتر» نیستند—با نیاز workload انتخاب کنید، نه با رتبه‌بندی جهانی.

</div>
-->

---
layout: default
class: sc
section: Persistence
---

<div class="sc-kicker">Durability · Disk First</div>

# Durability Starts with Persistence

<div class="sc-lead">Write to disk, not only memory — but persistence alone does not cover disk or machine failure.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="200" height="180" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
<text x="140" y="95" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Memory only</text>
<text x="140" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">fast, fragile</text>
<text x="140" y="165" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Lost on crash</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M240 140 H300" stroke="#d8b4fe" stroke-width="2.4" />
<polygon points="300,135 312,140 300,145" fill="#d8b4fe" />
<rect x="320" y="50" width="260" height="180" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="450" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Persistence</text>
<text x="450" y="125" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">write messages to disk</text>
<text x="450" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">RabbitMQ example:</text>
<text x="450" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">durable queue</text>
<text x="450" y="208" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">+ persistent messages</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<path d="M580 140 H640" stroke="#fb7185" stroke-width="2.4" />
<polygon points="640,135 652,140 640,145" fill="#fb7185" />
<rect x="660" y="50" width="220" height="180" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="770" y="110" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Still not enough</text>
<text x="770" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">disk can fail</text>
<text x="770" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">machine can die</text>
<text x="770" y="205" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">→ need replication</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Broker⁩ بین خیلی از سرویس‌ها می‌نشیند؛ از دست رفتن پیام اینجا می‌تواند کل سیستم را تحت تأثیر بگذارد. اولین لایه: ⁨Persistence⁩—نوشتن پیام روی دیسک به‌جای نگه‌داشتن فقط در حافظه.

مثال ⁨RabbitMQ⁩ در منبع: صف باید ⁨Durable⁩ اعلام شود و پیام‌ها ⁨Persistent⁩ علامت بخورند تا بعد از ⁨Restart⁩ ⁨Broker⁩ زنده بمانند.

ولی نوشتن روی دیسک به‌تنهایی کافی نیست. دیسک خراب می‌شود و کل ماشین ممکن است از کار بیفتد. به همین دلیل ⁨Broker⁩های production از ⁨Replication⁩ هم استفاده می‌کنند—کپی پیام روی چند گره. اسلاید بعد همان لایه را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Durability · Replicas &amp; Acks</div>

# Replication and Producer Acknowledgments

<div class="sc-lead">Sent ≠ stored. Wait for the broker ack — <code>acks=all</code>, quorum majority, or a publisher confirm.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="90" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="80" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M140 125 H200" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="200,120 212,125 200,130" fill="#f4c14a" />
<text x="170" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">1 · send</text>
<rect x="220" y="40" width="420" height="200" rx="16" fill="rgba(216,180,254,0.08)" stroke="#d8b4fe" />
<text x="430" y="68" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Kafka partition · example 3 replicas</text>
<rect x="260" y="95" width="140" height="70" rx="12" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="330" y="125" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Leader</text>
<text x="330" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">handles writes</text>
<rect x="440" y="85" width="90" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="485" y="110" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Follower</text>
<rect x="440" y="140" width="90" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="485" y="165" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Follower</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<path d="M400 120 H440" stroke="#5eead4" stroke-width="1.8" />
<path d="M400 140 H440" stroke="#5eead4" stroke-width="1.8" />
<text x="430" y="205" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">2 · replicas received (ISR)</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<path d="M220 125 H140" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="5 3" />
<polygon points="140,120 128,125 140,130" fill="#f4c14a" />
<text x="170" y="158" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">3 · ack</text>
<rect x="670" y="50" width="220" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="780" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">acks=all</text>
<text x="780" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">all in-sync replicas</text>
<text x="780" y="148" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">min.insync.replicas=2</text>
<text x="780" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">example, not universal</text>
<text x="780" y="205" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px">RabbitMQ: quorum + Raft</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨Kafka⁩ هر ⁨Partition⁩ یک ⁨Leader⁩ و یک یا چند ⁨Follower Replica⁩ دارد—اغلب در مثال‌ها سه ⁨Replica⁩. ⁨Producer⁩ به ⁨Leader⁩ می‌نویسد و ⁨Follower⁩ها کپی می‌گیرند.

با ⁨acks=all⁩، ⁨Kafka⁩ فقط وقتی نوشتن را تأیید می‌کند که همه‌ی ⁨In-sync Replica⁩ها پیام را گرفته باشند. همراه با ⁨min.insync.replicas⁩—مثلاً دو—کمک می‌کند پیام تأییدشده از خرابی یک ⁨Broker⁩ جان سالم به‌در ببرد. سه ⁨Replica⁩ و عدد دو مثال‌اند، نه پیش‌فرض همه‌جا.

⁨RabbitMQ⁩ با ⁨Quorum Queue⁩ و الگوریتم ⁨Raft⁩ محافظت مشابه می‌دهد؛ نوشتن بعد از پذیرش اکثریت ⁨Replica⁩ها تأیید می‌شود.

⁨Producer⁩ نباید فقط به‌خاطر ارسال، فرض کند پیام امن ذخیره شده؛ باید منتظر تأیید ⁨Broker⁩ بماند. وگرنه پیام ممکن است هنوز در بافر شبکه باشد. در ⁨RabbitMQ⁩ این تأیید ⁨Publisher Confirm⁩ نام دارد.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Failure · Retries &amp; Duplicates</div>

# Failover, Retries, and Duplicates

<div class="sc-lead">Stored before ACK → retry can duplicate. Idempotent producer helps; consumers must still be idempotent.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="160" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="110" y="73" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Producer</text>
<path d="M190 67 H250" stroke="#d8b4fe" stroke-width="2" />
<polygon points="250,62 262,67 250,72" fill="#d8b4fe" />
<rect x="270" y="30" width="280" height="75" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="410" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">1 · Stored &amp; replicated</text>
<text x="410" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">on leader + ISR followers</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="580" y="30" width="300" height="75" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="730" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">2 · Leader fails</text>
<text x="730" y="85" text-anchor="middle" fill="#fda4af" style="font-size: 12px">before ACK reaches producer</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<rect x="30" y="130" width="400" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="230" y="166" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">3 · In-sync follower becomes new leader</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<rect x="460" y="130" width="420" height="60" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="670" y="166" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">4 · Producer retries → broker may have two copies</text>
</g>
<g v-click class="sc-in" style="--d:.32s">
<rect x="80" y="215" width="360" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="260" y="245" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Idempotent producer</text>
<text x="260" y="268" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">producer ID + sequence → discard retry</text>
<rect x="480" y="215" width="400" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="680" y="245" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Consumer crash before commit</text>
<text x="680" y="268" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ still may reprocess · stay idempotent</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Replication⁩ اجازه می‌دهد وقتی گره می‌افتد، ⁨Broker⁩ ادامه دهد. اگر ⁨Leader⁩ یک ⁨Partition⁩ در ⁨Kafka⁩ از کار بیفتد، یکی از ⁨Follower⁩های ⁨In-sync⁩ ⁨Leader⁩ جدید می‌شود. ⁨Quorum Queue⁩ در ⁨RabbitMQ⁩ هم رهبر جدید انتخاب می‌کند.

اما ⁨Failover⁩ مسئله‌ی ظریفی می‌سازد: پیام ذخیره و ⁨Replicate⁩ شده، ⁨Leader⁩ قبل از رسیدن ⁨ACK⁩ به ⁨Producer⁩ می‌میرد، ⁨Producer⁩ فکر می‌کند ارسال شکست خورده و ⁨Retry⁩ می‌کند—حالا ممکن است دو کپی از همان پیام باشد.

⁨Kafka⁩ با ⁨Idempotent Producer⁩ این مورد را مدیریت می‌کند: شناسه‌ی ⁨Producer⁩ و شماره‌ی ترتیب، تا ⁨Broker⁩ ⁨Retry⁩ تکراری را دور بیندازد. نسخه‌های جدید ⁨Kafka⁩ معمولاً این را پیش‌فرض روشن می‌کنند.

ولی تکراری هنوز از جاهای دیگر می‌آید—مثل مصرف‌کننده‌ای که قبل از ⁨Commit⁩ پیشرفت کرش می‌کند. پس مصرف‌کننده‌ها همچنان باید ⁨Idempotent⁩ بمانند. حذف تکراری سمت ⁨Producer⁩ به‌تنهایی تکراری سمت ⁨Consumer⁩ را حذف نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Backpressure
---

<div class="sc-kicker">Flow Control · Slow Consumers</div>

# Backpressure and Slow Consumers

<div class="sc-lead">RabbitMQ can block publishers. Kafka retains backlogs — watch lag, quotas, and retention windows.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="420" height="150" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
<text x="240" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">RabbitMQ</text>
<text x="240" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Memory / disk thresholds</text>
<text x="240" y="125" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">→ temporarily block publishers</text>
<text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Typical push + prefetch limit</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="470" y="30" width="420" height="150" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="680" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Kafka</text>
<text x="680" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Backlogs are normal (retained log)</text>
<text x="680" y="125" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Watch consumer lag · storage</text>
<text x="680" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Pull at own pace · client quotas</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<rect x="80" y="210" width="760" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Fall too far behind in Kafka → older messages may expire before processing</text>
<text x="460" y="265" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Prefetch caps unacked messages on a RabbitMQ consumer</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

وقتی ⁨Producer⁩ها سریع‌تر از مصرف‌کننده‌ها پیام می‌فرستند، ⁨Broker⁩ باید فشار را مدیریت کند.

⁨RabbitMQ⁩ حافظه و فضای آزاد دیسک را پایش می‌کند. اگر حافظه از آستانه‌ی پیکربندی بالاتر برود یا فضای دیسک خیلی کم شود، موقتاً اتصال‌های ⁨Publish⁩ را مسدود می‌کند تا فشار کم شود—یعنی ⁨Producer⁩ها را کند می‌کند تا ⁨Broker⁩ از منابع خالی نماند.

در ⁨Kafka⁩، به‌خاطر نوشتن روی دیسک و ⁨Retention⁩، عقب افتادن مصرف‌کننده بخشی طبیعی از مدل است. با این حال ⁨Backlog⁩ بزرگ فضای ذخیره می‌خورد و اگر خیلی عقب بمانید، پیام‌های قدیمی ممکن است قبل از پردازش حذف شوند. برای همین ⁨Consumer Lag⁩ متریک مهمی است. ⁨Quota⁩ سمت کلاینت هم هست تا یک ⁨Producer⁩ شلوغ بقیه را مختل نکند.

مدل تحویل: ⁨Kafka⁩ معمولاً ⁨Pull⁩ است—مصرف‌کننده با سرعت خودش می‌گیرد. ⁨RabbitMQ⁩ معمولاً ⁨Push⁩ می‌کند و با ⁨Prefetch Limit⁩ تعداد پیام‌های بدون ⁨Ack⁩ نزد مصرف‌کننده را محدود می‌کند.

</div>
-->

---
layout: default
class: sc
section: Throughput
---

<div class="sc-kicker">Throughput · Design Choices</div>

# Why Kafka Can Handle High Throughput

<div class="sc-lead">Sequential writes, page cache, batching with compression, and zero-copy — optimized for different workloads than RabbitMQ.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">1 · Sequential writes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Append to a log — mostly sequential disk I/O</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.5rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">2 · OS page cache</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Recent writes often served from memory</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">3 · Batching + compression</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Fewer network requests, fewer bytes written</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.5rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">4 · Zero-copy transfer</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Page cache → socket without app copies</div>
</div>
</div>
<div v-click class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.55rem 0.85rem; border-color: rgba(165,180,252,0.4)">
<div style="font-size: 0.82rem; color: #c7d2fe; font-weight: 700; text-align: center">RabbitMQ: extra per-message routing &amp; ack work · prefers short queues that keep up</div>
<div style="font-size: 0.74rem; color: #93a6bd; text-align: center; margin-top: 0.3rem">Both handle heavy traffic — optimized for different workloads, not a universal scoreboard</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Kafka⁩ به‌خاطر توان بالا شناخته می‌شود و منبع چهار تکنیک را برجسته می‌کند: نوشتن ترتیبی روی ⁨Log⁩ که ⁨I/O⁩ دیسک را بیشتر ترتیبی می‌کند؛ ⁨OS Page Cache⁩ که پیام‌های تازه اغلب هنوز در حافظه‌اند؛ ⁨Batching⁩ با فشرده‌سازی که تعداد درخواست شبکه و بایت نوشته‌شده را کم می‌کند؛ و ⁨Zero-copy⁩ که سیستم‌عامل داده را از ⁨Page Cache⁩ مستقیم به سوکت شبکه می‌فرستد بدون کپی اضافه در برنامه.

⁨RabbitMQ⁩ بده‌بستان دیگری دارد: مسیریابی انعطاف‌پذیر و پیگیری تحویل و ⁨Ack⁩ برای تک‌تک پیام‌ها کار اضافه‌ی هر پیام می‌خواهد. معمولاً وقتی مصرف‌کننده‌ها عقب نمانند و صف‌ها نسبتاً کوتاه بمانند بهتر کار می‌کند تا وقتی ⁨Backlog⁩ بزرگ ساخته شود.

هر دو می‌توانند ترافیک زیاد را تحمل کنند، ولی برای workloadهای متفاوت بهینه‌اند—عدد ثابت میلیون پیام در ثانیه را به‌عنوان قانون جهانی ارائه نکنید.

</div>
-->

---
layout: default
class: sc
section: Options
---

<div class="sc-kicker">Landscape · Managed &amp; Light</div>

# Managed and Lighter Alternatives

<div class="sc-lead">Less ops work in exchange for less control and some vendor lock-in.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.6rem">
<div class="sc-chip gold" style="font-size: 0.52rem">Cloud queues / pub/sub</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">
SQS — managed queues<br>
SNS — managed pub/sub<br>
Google Pub/Sub — both<br>
Azure Service Bus — queues,<br>topics, sessions, scheduled delivery
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.6rem">
<div class="sc-chip teal" style="font-size: 0.52rem">Managed Kafka</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">
Amazon MSK<br>
Confluent Cloud
</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.45rem 0.6rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Other brokers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.4">
Redis Streams — log-like + groups<br>
NATS + JetStream — persist &amp; replay<br>
Apache Pulsar — serve/storage split
</div>
</div>
</div>
<div v-click class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.5rem 0.8rem; text-align: center">
<div style="font-size: 0.82rem; color: #99f6e4; font-weight: 700">Running your own cluster means upgrades, disks, replication, monitoring, recovery</div>
</div>
<!--
<div dir="rtl" lang="fa">

همیشه لازم نیست خودتان ⁨Broker⁩ را اجرا کنید. اجرای ⁨Cluster⁩ یعنی ارتقا، ظرفیت دیسک، ⁨Replication⁩، پایش، و بازیابی از خرابی. سرویس‌های مدیریت‌شده بخش زیادی از این کار را به ارائه‌دهنده‌ی ابری می‌سپارند.

بر اساس منبع: ⁨Amazon SQS⁩ صف مدیریت‌شده؛ ⁨Amazon SNS⁩ ⁨Pub/Sub⁩ مدیریت‌شده؛ ⁨Google Cloud Pub/Sub⁩ صف و ⁨Pub/Sub⁩ در یک سرویس؛ ⁨Azure Service Bus⁩ صف و ⁨Topic⁩ با ⁨Session⁩ و تحویل زمان‌بندی‌شده؛ ⁨Amazon MSK⁩ و ⁨Confluent Cloud⁩ ⁨Kafka⁩ مدیریت‌شده؛ ⁨Redis Streams⁩ ساختار شبیه ⁨Log⁩ پایدار با ⁨Consumer Group⁩ داخل ⁨Redis⁩؛ ⁨NATS⁩ پیام‌رسانی سبک با تأخیر کم و لایه‌ی ⁨JetStream⁩ برای دوام و ⁨Replay⁩؛ ⁨Apache Pulsar⁩ جدا کردن سرو کردن پیام از ذخیره‌سازی تا ذخیره جدا مقیاس شود.

بده‌بستان: کنترل کمتر و کمی ⁨Vendor Lock-in⁩ در برابر کار عملیاتی خیلی کمتر. برای خیلی از تیم‌ها این معامله می‌ارزد.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">Decision · Start From Needs</div>

# Choose by Requirements

<div class="sc-lead">Pick from requirements first. Ordering holds within a Kafka partition or an SQS FIFO message group.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="300" y="10" width="320" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Start with requirements</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M300 50 H160 V70" stroke="#d8b4fe" stroke-width="1.6" fill="none" />
<rect x="40" y="75" width="240" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="160" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Background tasks · once</text>
<text x="160" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ RabbitMQ or SQS</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<path d="M380 50 V70" stroke="#d8b4fe" stroke-width="1.6" />
<rect x="250" y="75" width="220" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="360" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Attribute-based routing</text>
<text x="360" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ RabbitMQ exchanges</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<path d="M540 50 H620 V70" stroke="#5eead4" stroke-width="1.6" fill="none" />
<path d="M620 50 H760 V70" stroke="#5eead4" stroke-width="1.6" fill="none" />
<rect x="500" y="75" width="240" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="620" y="105" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Throughput · retain · replay</text>
<text x="620" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ Kafka / log-based</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<rect x="760" y="75" width="140" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="830" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Limited ops</text>
<text x="830" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">→ managed</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="80" y="170" width="760" height="110" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="205" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Ordering scope</text>
<text x="460" y="232" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Kafka: within a partition · SQS FIFO: within a message group</text>
<text x="460" y="258" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Both trade parallelism for that order · teams often run Kafka streams + a simpler task queue</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

به‌جای انتخاب تکنولوژی اول، از نیاز شروع کنید. توزیع کارهای پس‌زمینه که هر پیام یک‌بار توسط استخر ⁨Worker⁩ پردازش و حذف شود؟ معمولاً صف سنتی مثل ⁨RabbitMQ⁩ یا ⁨SQS⁩ ساده‌تر است.

مسیریابی انعطاف‌پذیر بر اساس ویژگی‌های پیام؟ ⁨Exchange⁩های ⁨RabbitMQ⁩ مناسب‌اند. توان خیلی بالا، نگهداری بلندمدت، یا ⁨Replay⁩ رویدادهای گذشته؟ ⁨Kafka⁩ یا سیستم ⁨Log-based⁩ مشابه اغلب بهتر است.

ترتیب: ⁨Kafka⁩ ترتیب را داخل یک ⁨Partition⁩ تضمین می‌کند؛ ⁨SQS FIFO⁩ داخل یک ⁨Message Group⁩. هر دو برای حفظ آن ترتیب، سقف موازی‌سازی می‌گذارند.

اگر ظرفیت عملیات تیم محدود است، سرویس مدیریت‌شده‌ی ساده‌تر اغلب بهتر از سیستم قدرتمندی است که تیم از پس نگه‌داری‌اش برنمی‌آید. لازم نیست فقط یکی را انتخاب کنید؛ خیلی از سیستم‌ها ⁨Kafka⁩ را برای جریان رویداد کنار یک صف ساده‌تر برای کارهای پس‌زمینه می‌گذارند.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Trade-offs · What You Pay</div>

# The Costs of a Broker

<div class="sc-lead">Extra hop, critical dependency, ops surface, and harder async debugging — direct calls stay simpler for immediate answers.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="130" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Extra hop</text>
<text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">latency up slightly</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="250" y="30" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="350" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Critical dependency</text>
<text x="350" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">many services stall</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="470" y="30" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="570" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">More to operate</text>
<text x="570" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">infra + monitoring</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="690" y="30" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="790" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Harder debugging</text>
<text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">async paths</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="80" y="160" width="760" height="110" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="200" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Monitor: disk · replication health · consumer lag · dead-letter queues</text>
<text x="460" y="230" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Put a trace ID in every message</text>
<text x="460" y="255" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Need an immediate answer between two services? A direct request is often simpler</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Broker⁩ فایده دارد، ولی هزینه هم دارد. هر پیام یک ⁨Hop⁩ شبکه‌ی اضافه می‌گیرد و تأخیر انتهابه‌انتها کمی بالا می‌رود. اگر ⁨Broker⁩ در دسترس نباشد، خیلی از سرویس‌ها ممکن است با هم از ارتباط بیفتند—به همین دلیل معمولاً به‌صورت ⁨Cluster⁩ ⁨Replicate⁩شده اجرا می‌شود.

زیرساخت بیشتری برای اجرا و پایش دارید: مصرف دیسک، سلامت ⁨Replication⁩، ⁨Consumer Lag⁩، و ⁨Dead-Letter Queue⁩. اشکال‌زدایی سخت‌تر است چون ارتباط ناهمگام است؛ گذاشتن ⁨Trace ID⁩ در هر پیام کمک می‌کند یک درخواست را از ⁨Producer⁩ تا ⁨Broker⁩ تا ⁨Consumer⁩ دنبال کنید.

برای بیشتر سیستم‌های توزیع‌شده‌ی چندسرویسی فایده به هزینه می‌چربد. ولی وقتی دو سرویس جواب فوری لازم دارند، درخواست مستقیم اغلب ساده‌تر است و ⁨Broker⁩ فقط پیچیدگی اضافه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Close · Reliability Checklist</div>

# Reliable Broker Checklist

<div class="sc-lead">Brokers separate producers from consumers and handle storage, routing, delivery, and progress.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">RabbitMQ-style</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Flexible routing · per-message handling</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Kafka-style</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Retained logs · replay · independent readers</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card good sc-in" style="--d:.18s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Replication</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">Single-node failure must not lose data</div>
</div>
<div v-click class="sc-card good sc-in" style="--d:.22s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Producer confirmations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">Know the message is safely stored</div>
</div>
<div v-click class="sc-card good sc-in" style="--d:.26s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Idempotent consumers</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">Redelivery must not double effects</div>
</div>
<div v-click class="sc-card good sc-in" style="--d:.3s; padding: 0.45rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Monitor backlog &amp; lag</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">See pressure before it becomes loss</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨Message Broker⁩ زیرساختی است که ⁨Producer⁩ را از ⁨Consumer⁩ جدا می‌کند و ⁨Storage⁩، ⁨Routing⁩، تحویل، و پیشرفت را برایشان مدیریت می‌کند.

⁨RabbitMQ⁩ و مشابهش روی مسیریابی انعطاف‌پذیر و پیگیری تک‌پیام تمرکز دارند؛ ⁨Kafka⁩ و ⁨Broker⁩های مبتنی بر ⁨Log⁩ روی توان بالا، نگهداری، و ⁨Replay⁩.

برای استفاده‌ی قابل‌اطمینان به این‌ها نیاز دارید: ⁨Replication⁩ تا خرابی یک گره داده را از بین نبرد؛ تأیید ⁨Producer⁩ تا بداند پیام امن ذخیره شده؛ ⁨Consumer⁩های ⁨Idempotent⁩ تا پیام دوباره تحویل‌شده اثر تکراری نسازد؛ و پایش خوب ⁨Backlog⁩ و ⁨Consumer Lag⁩. ممنون که تا پایان همراه بودید.

</div>
-->
