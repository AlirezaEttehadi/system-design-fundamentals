---
theme: default
title: gRPC Fundamentals
info: |
  gRPC Fundamentals — System Design Fundamentals, Session 27.
  A Persian-narrated educational video covering contracts, HTTP/2,
  streaming RPC patterns, deadlines, retries, metadata, load balancing,
  browser access, and when to choose gRPC.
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
  ogTitle: gRPC Fundamentals
  ogDescription: Contracts, HTTP/2, Streaming & Production Trade-offs
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 54%">
<div class="sc-kicker">System Design Foundations · Session 27</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">gRPC Fundamentals</h1>
<div class="mt-4 text-lg muted leading-snug">Contracts · HTTP/2 · Streaming · Production trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.55); color: #c7d2fe">.proto</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">HTTP/2</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Streams</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(52,211,153,0.55); color: #6ee7b7">Deadlines</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="120" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="90" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Client</text>
<text x="90" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stub</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M160 130 H240" stroke="#5eead4" stroke-width="2.2" />
<polygon points="240,125 252,130 240,135" fill="#5eead4" />
<text x="200" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">gRPC</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="260" y="90" width="130" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="325" y="128" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Service</text>
<text x="325" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">method</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="70" y="210" width="280" height="42" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="237" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Remote call → production decisions</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌وهفتم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨gRPC Fundamentals⁩ است: از تماس ساده‌ی بین‌سرویسی تا تصمیم‌های تولیدی.

وقتی سرویس‌ها از هم جدا می‌شوند، فراخوانی راه دور دیگر یک جزئیات فرعی نیست؛ شکل قرارداد، پروتکل، و رفتار در خطا، کیفیت سیستم را تعیین می‌کند. در این جلسه مسیر را از دردسرهای رایج ⁨REST⁩ و ⁨JSON⁩ شروع می‌کنیم، بعد به ⁨RPC⁩ و ⁨gRPC⁩ می‌رسیم، قرارداد ⁨.proto⁩ و کد تولیدشده را می‌بینیم، روی ⁨HTTP/2⁩ و الگوهای ⁨Streaming⁩ می‌ایستیم، و در نهایت به ⁨Deadline⁩، ⁨Retry⁩، ⁨Metadata⁩، توزیع بار، و دسترسی مرورگر می‌رسیم.

هدف این نیست که ⁨gRPC⁩ را برنده‌ی مطلق معرفی کنیم؛ هدف این است که بفهمید کجا قوی است، کجا هزینه‌اش را دارد، و مرز پروتکل را کجا باید بگذارید.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation · E-commerce</div>

# One Order, Several Services

<div class="sc-lead">One checkout request fans out across internal services.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="320" y="20" width="280" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="460" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Order Service</text>
<text x="460" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">orchestrates the checkout</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M380 90 L180 140" stroke="#5eead4" stroke-width="2" />
<path d="M460 90 V140" stroke="#f4c14a" stroke-width="2" />
<path d="M540 90 L740 140" stroke="#7dd3fc" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="40" y="150" width="280" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="180" y="190" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Inventory</text>
<text x="180" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">reserve items</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="320" y="150" width="280" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="190" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Payment</text>
<text x="460" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">charge customer</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="600" y="150" width="280" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="740" y="190" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">User</text>
<text x="740" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">shipping address</text>
</g>
</svg>

<!--
<div dir="rtl">

یک فروشگاه آنلاین را تصور کنید. کاربر روی «ثبت سفارش» می‌زند. سرویس سفارش این درخواست را نمی‌تواند تنها با داده‌ی خودش تمام کند؛ باید با چند سرویس داخلی حرف بزند.

از سرویس موجودی می‌خواهد اقلام را رزرو کند، از سرویس پرداخت می‌خواهد مشتری را شارژ کند، و از سرویس کاربر آدرس ارسال را می‌گیرد. این سه تماس، نمونه‌ی واقعی ارتباط داخلی بین سرویس‌هاست.

اگر این مسیر کند، شکننده، یا بدون قرارداد روشن باشد، تجربه‌ی خرید از همان‌جا آسیب می‌بیند. برای همین در ادامه دقیقاً روی کیفیت این تماس‌های داخلی تمرکز می‌کنیم—نه فقط روی ⁨API⁩ عمومی وب.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation · REST + JSON</div>

# Where REST + JSON Starts to Hurt

<div class="sc-lead">Works well early — friction grows with teams and traffic.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.85rem 0.95rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Contract</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Unenforced contract</div>
<div class="sc-card-sub mt-1">Rename a field → silent client breakage.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Clients</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Hand-written clients</div>
<div class="sc-card-sub mt-1">Manual serialize / parse · easy mistakes.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 0.95rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Overhead</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">JSON &amp; connection overhead</div>
<div class="sc-card-sub mt-1">Parse cost · HTTP/1.1 connection pressure.</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.75rem 1rem; text-align: center; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.95rem">Order ↔ Inventory still works — but internal cost compounds.</div>
</div>

<!--
<div dir="rtl">

در ابتدای مسیر، ⁨REST⁩ با ⁨JSON⁩ اغلب عالی کار می‌کند: خوانا است، ابزار زیاد دارد، و سریع راه می‌افتد. مشکل وقتی بزرگ می‌شود که چند تیم روی سرویس سفارش و موجودی هم‌زمان کار کنند.

قرارداد معمولاً فقط در مستندات یا توافق ضمنی است؛ اگر تیمی نام یک فیلد را عوض کند، کلاینت‌های دیگر ممکن است بی‌صدا بشکنند. کلاینت‌ها هم اغلب دستی نوشته می‌شوند: سریال‌سازی، پارس، و نگاشت فیلدها همه جا برای خطای انسانی جا می‌گذارد.

روی مسیر شلوغ، هزینه‌ی پارس ⁨JSON⁩ و فشار اتصال‌های ⁨HTTP/1.1⁩ هم دیده می‌شود—مثلاً محدودیت اتصال همزمان یا سربار باز و بسته کردن اتصال‌ها. این‌ها دلیل نفرت از ⁨REST⁩ نیست؛ فقط نشان می‌دهد چرا برای تماس داخلی پرتکرار، بعضی تیم‌ها سراغ مدل قراردادی‌تری می‌روند.

</div>
-->

---
layout: default
class: sc
section: RPC
---

<div class="sc-kicker">RPC · Idea</div>

# A Remote Call That Looks Familiar

<div class="sc-lead">request → generated stub → remote method → response · <b>gRPC = RPC framework</b></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="80" width="160" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="100" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Caller</text>
<text x="100" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Order Service</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M190 130 H250" stroke="#5eead4" stroke-width="2" />
<polygon points="250,125 262,130 250,135" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.22s">
<rect x="270" y="80" width="170" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="355" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Generated stub</text>
<text x="355" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">local-looking call</text>
</g>
<g class="sc-in" style="--d:.3s">
<path d="M450 130 H520" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 4" />
<text x="485" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 11px">network</text>
<polygon points="520,125 532,130 520,135" fill="#f4c14a" />
</g>
<g class="sc-in" style="--d:.38s">
<rect x="540" y="80" width="170" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="625" y="125" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Remote method</text>
<text x="625" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inventory</text>
</g>
<g class="sc-in" style="--d:.46s">
<path d="M720 130 H770" stroke="#7dd3fc" stroke-width="2" />
<polygon points="770,125 782,130 770,135" fill="#7dd3fc" />
<rect x="790" y="95" width="110" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="845" y="137" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Response</text>
</g>
</svg>

<!--
<div dir="rtl">

ایده‌ی ⁨RPC⁩ این است که فراخوانی راه دور تا حد ممکن شبیه فراخوانی یک تابع محلی حس شود: درخواست می‌دهید، متد دور اجرا می‌شود، پاسخ برمی‌گردد. ⁨gRPC⁩ یک فریم‌ورک مدرن برای همین مدل است.

ولی شبکه ناپدید نمی‌شود. تأخیر، قطعی، و خطای جزئی همچنان واقعی‌اند؛ فقط رابط برنامه‌نویسی تمیزتر می‌شود. زیر این ظاهر، معمولاً دو ستون فنی می‌بینید: سریال‌سازی با ⁨Protobuf⁩ و انتقال روی ⁨HTTP/2⁩.

در اسلایدهای بعد دقیقاً همین دو ستون و قرارداد مشترک را باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">Contract · .proto</div>

# The .proto Contract

<div class="sc-lead">Service methods above · message shapes below · typed fields with unique numbers.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="10" width="840" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">InventoryService</text>
<text x="460" y="62" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">ReserveItems · GetStock</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="40" y="100" width="400" height="170" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="240" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">ReserveItems</text>
<text x="240" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">ReserveItemsRequest → ReserveItemsResponse</text>
<text x="240" y="198" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">order ID · items[]</text>
<text x="240" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">item: product ID + quantity</text>
<text x="240" y="248" text-anchor="middle" fill="#6ee7b7" style="font-size: 11px">fields: types + unique numbers</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="480" y="100" width="400" height="170" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="680" y="132" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">GetStock</text>
<text x="680" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">GetStockRequest → StockLevel</text>
<text x="680" y="198" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">product lookup</text>
<text x="680" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">typed response message</text>
<text x="680" y="248" text-anchor="middle" fill="#7dd3fc" style="font-size: 11px">language-independent contract</text>
</g>
</svg>

<!--
<div dir="rtl">

فایل ⁨.proto⁩ قرارداد مشترک است. برای سرویس موجودی مثلاً ⁨InventoryService⁩ تعریف می‌شود با متدهایی مثل ⁨ReserveItems⁩ از ⁨ReserveItemsRequest⁩ به ⁨ReserveItemsResponse⁩، و ⁨GetStock⁩ از ⁨GetStockRequest⁩ به ⁨StockLevel⁩.

درخواست رزرو به‌صورت مفهومی شناسه‌ی سفارش و فهرستی از اقلام دارد؛ هر قلم شناسه‌ی محصول و تعداد را حمل می‌کند. هر فیلد هم نوع دارد و هم یک شماره‌ی یکتا. روی سیم، پیام با همان شماره‌ها کدگذاری می‌شود—نه با نام فیلد به سبک ⁨JSON⁩.

مهم است که این قرارداد مستقل از زبان است: تیم‌ها می‌توانند در زبان‌های مختلف باشند، ولی روی یک تعریف مشترک توافق کنند.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">Contract · Codegen</div>

# Generate Both Sides

<div class="sc-lead">.proto → protoc + gRPC plugin → server interface + client stub</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="320" y="10" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">inventory.proto</text>
<text x="460" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">single source of truth</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M460 80 V110" stroke="#5eead4" stroke-width="2" />
<rect x="300" y="110" width="320" height="44" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="460" y="138" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">protoc + gRPC plugin</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M380 154 L180 190" stroke="#a5b4fc" stroke-width="2" />
<path d="M540 154 L740 190" stroke="#7dd3fc" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="40" y="200" width="280" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="180" y="232" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Server interface</text>
<text x="180" y="254" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inventory team implements</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="600" y="200" width="280" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="740" y="232" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client stub</text>
<text x="740" y="254" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Order Service calls typed API</text>
</g>
</svg>

<!--
<div dir="rtl">

از روی همان فایل ⁨.proto⁩، ابزار ⁨protoc⁩ به‌همراه افزونه‌ی ⁨gRPC⁩ دو سمت را تولید می‌کند: یک رابط سمت سرور، و یک ⁨Stub⁩ سمت کلاینت.

تیم موجودی فقط منطق کسب‌وکار را پشت آن رابط پیاده می‌کند—مثلاً رزرو واقعی انبار. سرویس سفارش از ⁨Stub⁩ استفاده می‌کند و فراخوانی تایپ‌شده می‌نویسد، نه اینکه دستی ⁨HTTP⁩ و ⁨JSON⁩ بسازد.

اگر امضاها ناسازگار شوند، اغلب در زمان تولید کد یا کامپایل گیر می‌افتد، نه بعد از استقرار در پروداکشن. این همان ارزش قرارداد مشترک است.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">Contract · Evolution</div>

# Evolve the Contract Carefully

<div class="sc-lead">Compatible rollout depends on following the rules — not automatic magic.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.9rem 1rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Add</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Add fields with new numbers</div>
<div class="sc-card-sub mt-1">Extend without renumbering old fields.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.9rem 1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Ignore</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Older readers ignore unknown fields</div>
<div class="sc-card-sub mt-1">Old clients keep working on known data.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.24s; padding: 0.9rem 1rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Never</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Never reuse field numbers</div>
<div class="sc-card-sub mt-1">Reuse breaks meaning across versions.</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
<g class="sc-in" style="--d:.34s">
<rect x="40" y="20" width="380" height="80" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="230" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">v1 message · fields 1, 2</text>
<text x="230" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">shared identifiers stay stable</text>
</g>
<g class="sc-in" style="--d:.42s">
<path d="M440 60 H500" stroke="#5eead4" stroke-width="2" />
<polygon points="500,55 512,60 500,65" fill="#5eead4" />
<rect x="520" y="20" width="360" height="80" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="700" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">v2 message · fields 1, 2 + 3</text>
<text x="700" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">new number only for new field</text>
</g>
</svg>

<!--
<div dir="rtl">

تکامل قرارداد ممکن است—به‌شرط رعایت قواعد سازگاری. فیلد جدید را با شماره‌ی تازه اضافه کنید؛ شماره‌های قبلی را دست نزنید. خواننده‌های قدیمی معمولاً فیلد ناشناخته را نادیده می‌گیرند و با داده‌ای که می‌شناسند ادامه می‌دهند.

هرگز شماره‌ی فیلد را دوباره استفاده نکنید. اگر شماره‌ای قبلاً معنای دیگری داشته، نسخه‌های مختلف پیام را با هم اشتباه تفسیر می‌کنند.

نکته‌ی کلیدی: سازگاری «خودکار و تضمینی» نیست؛ مشروط به این است که تیم‌ها این قواعد را جدی بگیرند و استقرار را طوری برنامه‌ریزی کنند که نسخه‌های قدیمی و جدید بتوانند هم‌زمان زندگی کنند.

</div>
-->

---
layout: default
class: sc
section: HTTP/2
---

<div class="sc-kicker">Transport · Multiplexing</div>

# HTTP/2 Multiplexes Calls

<div class="sc-lead">One TCP connection · independent streams · interleaved frames</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="160" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="120" y="56" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Client</text>
<rect x="720" y="20" width="160" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="800" y="56" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Server</text>
<rect x="220" y="35" width="480" height="30" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="460" y="55" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="700">One TCP connection</text>
</g>
<g class="sc-in" style="--d:.18s">
<text x="60" y="120" fill="#93a6bd" style="font-size: 12px">Stream A</text>
<text x="60" y="170" fill="#93a6bd" style="font-size: 12px">Stream B</text>
<text x="60" y="220" fill="#93a6bd" style="font-size: 12px">Stream C</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="160" y="100" width="70" height="28" rx="6" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
<rect x="320" y="100" width="70" height="28" rx="6" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
<rect x="520" y="100" width="70" height="28" rx="6" fill="rgba(94,234,212,0.35)" stroke="#5eead4" />
<text x="700" y="120" fill="#99f6e4" style="font-size: 12px">Call A frames</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="240" y="150" width="70" height="28" rx="6" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="400" y="150" width="70" height="28" rx="6" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<rect x="600" y="150" width="70" height="28" rx="6" fill="rgba(244,193,74,0.35)" stroke="#f4c14a" />
<text x="700" y="170" fill="#fde68a" style="font-size: 12px">Call B frames</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="180" y="200" width="70" height="28" rx="6" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" />
<rect x="360" y="200" width="70" height="28" rx="6" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" />
<rect x="480" y="200" width="70" height="28" rx="6" fill="rgba(125,211,252,0.35)" stroke="#7dd3fc" />
<text x="700" y="220" fill="#bae6fd" style="font-size: 12px">Call C frames</text>
</g>
<g class="sc-in" style="--d:.5s">
<text x="460" y="270" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Interleaved on one connection — streams stay independent at the HTTP layer</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨HTTP/1.1⁩، اغلب برای هم‌زمانی واقعی باید چند اتصال باز کنید، یا پشت‌سرهم منتظر تمام شدن یک درخواست بمانید. این فشار اتصال و سربار مدیریتی می‌سازد—همان چیزی که در مسیر سفارش و موجودی پرتکرار آزاردهنده می‌شود.

⁨HTTP/2⁩ چند ⁨Stream⁩ مستقل را روی یک اتصال ⁨TCP⁩ می‌گذارد و فریم‌هایشان را درهم می‌فرستد. سه تماس رنگی روی اسلاید، سه فراخوانی جدا هستند که فریم‌هایشان روی همان سیم جابه‌جا می‌شوند.

اگر یک ⁨Stream⁩ کند شود، در لایه‌ی ⁨HTTP⁩ لزوماً بقیه‌ی ⁨Stream⁩ها را قفل نمی‌کند؛ هر کدام هویت و جریان خودش را دارد. این بستر، برای ⁨gRPC⁩ و چند تماس موازی داخلی خیلی مهم است.

</div>
-->

---
layout: default
class: sc
section: HTTP/2
---

<div class="sc-kicker">Transport · Mechanisms</div>

# What HTTP/2 Adds

<div class="sc-lead">Building blocks for efficient repeated calls and streaming — no invented benchmarks.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.8rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.05rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Framing</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Binary framing</div>
<div class="sc-card-sub mt-2">Messages travel as structured binary frames, not text lines.</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 1rem 1.05rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Headers</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">HPACK header compression</div>
<div class="sc-card-sub mt-2">Repeated headers cost less across many calls.</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 1rem 1.05rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Streams</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Long-lived streams</div>
<div class="sc-card-sub mt-2">A stream can carry a sequence of messages over time.</div>
</div>
</div>

<!--
<div dir="rtl">

علاوه بر چندگانه‌سازی، ⁨HTTP/2⁩ چند مکانیسم مفید دیگر هم دارد. فریم‌بندی باینری به‌جای خط‌های متنی، ساختار پیام را روی سیم منظم می‌کند. فشرده‌سازی سرآیند با ⁨HPACK⁩ برای تماس‌های تکراری مهم است؛ چون بسیاری از هدرها بین درخواست‌های پشت‌سرهم تکراری‌اند.

و ⁨Stream⁩های پایدار اجازه می‌دهند روی یک جریان، دنباله‌ای از پیام‌ها حمل شود—دقیقاً همان بستری که ⁨Streaming RPC⁩ به آن نیاز دارد.

این‌ها را بدون وعده‌ی عددی نگه دارید: هدف فهمیدن مکانیزم است، نه ادعای بنچمارک.

</div>
-->

---
layout: default
class: sc
section: Wire
---

<div class="sc-kicker">Wire format</div>

# A gRPC Message on the Wire

<div class="sc-lead">HTTP POST path names the method · body carries length-prefixed Protobuf.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="840" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="460" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800" font-family="var(--slidev-font-mono)">POST /inventory.InventoryService/ReserveItems</text>
<text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">content-type: application/grpc</text>
</g>
<g class="sc-in" style="--d:.2s">
<text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Message envelope (schematic)</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="80" y="140" width="140" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="150" y="180" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1 byte</text>
<text x="150" y="205" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">compression</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="250" y="140" width="200" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="350" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">4 bytes</text>
<text x="350" y="205" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">message length</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="480" y="140" width="360" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="660" y="180" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Protobuf message</text>
<text x="660" y="205" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">binary payload</text>
</g>
<g class="sc-in" style="--d:.48s">
<text x="460" y="280" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Five-byte prefix separates successive messages on a stream</text>
</g>
</svg>

<!--
<div dir="rtl">

روی سیم، یک فراخوانی ⁨gRPC⁩ شبیه یک ⁨POST⁩ روی مسیر متد دیده می‌شود؛ مثلاً ⁨POST /inventory.InventoryService/ReserveItems⁩ با ⁨content-type: application/grpc⁩.

بدنه‌ی پیام باینری است، نه ⁨JSON⁩. هر پیام با یک پیشوند پنج‌بایتی می‌آید: یک بایت برای پرچم فشرده‌سازی، چهار بایت برای طول، و بعد خود پیام ⁨Protobuf⁩.

این طولِ مشخص مهم است؛ چون روی یک ⁨Stream⁩ ممکن است چند پیام پشت‌سرهم بیایند و گیرنده‌ها باید مرز هر پیام را بدون ابهام پیدا کنند.

</div>
-->

---
layout: default
class: sc
section: Wire
---

<div class="sc-kicker">Wire · Status</div>

# Status Arrives in Trailers

<div class="sc-lead">Response messages first · final outcome in HTTP/2 trailers</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="120" height="50" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="100" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Headers</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M170 65 H220" stroke="#5eead4" stroke-width="2" />
<rect x="230" y="30" width="130" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="295" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Msg 1</text>
<text x="295" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">response</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M370 65 H420" stroke="#5eead4" stroke-width="2" />
<rect x="430" y="30" width="130" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="495" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Msg 2</text>
<text x="495" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">response</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M570 65 H620" stroke="#5eead4" stroke-width="2" />
<rect x="630" y="30" width="130" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="695" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Msg …</text>
<text x="695" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">optional more</text>
</g>
<g class="sc-in" style="--d:.42s">
<path d="M460 110 V150" stroke="#f4c14a" stroke-width="2" />
<rect x="250" y="160" width="420" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">HTTP/2 trailers</text>
<text x="460" y="222" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-family="var(--slidev-font-mono)">grpc-status · optional error message</text>
</g>
</svg>

<!--
<div dir="rtl">

نتیجه‌ی نهایی فراخوانی معمولاً در ⁨Trailer⁩های ⁨HTTP/2⁩ می‌آید، نه فقط در کد وضعیت معمولی ⁨HTTP⁩. فیلدهایی مثل ⁨grpc-status⁩ و در صورت نیاز یک پیام خطا، پایان داستان را مشخص می‌کنند.

این ترتیب برای ⁨Streaming⁩ ضروری است: سرور می‌تواند چند پیام پاسخ بفرستد، و هنوز نداند—یا اعلام نکرده باشد—که فراخوانی در نهایت موفق بوده یا نه. پیام‌ها اول می‌آیند؛ وضعیت نهایی آخر می‌آید.

پس تکیه فقط به وضعیت ⁨HTTP⁩ برای فهمیدن نتیجه‌ی ⁨gRPC⁩ کافی نیست؛ باید وضعیت داخل ⁨Trailer⁩ را هم بخوانید.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">RPC patterns · Unary</div>

# Unary: One Request, One Response

<div class="sc-lead">GetOrderRequest → Order · <b>1 request · 1 response</b></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-3">
<g class="sc-in" style="--d:.08s">
<rect x="80" y="80" width="160" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="160" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M250 105 H400" stroke="#5eead4" stroke-width="2.2" />
<polygon points="400,100 412,105 400,110" fill="#5eead4" />
<text x="325" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 12px">GetOrderRequest</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="420" y="80" width="160" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="500" y="128" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Server</text>
</g>
<g class="sc-in" style="--d:.38s">
<path d="M400 145 H250" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="250,140 238,145 250,150" fill="#f4c14a" />
<text x="325" y="172" text-anchor="middle" fill="#fde68a" style="font-size: 12px">Order</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="640" y="90" width="200" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="740" y="126" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Familiar request–response</text>
</g>
</svg>

<!--
<div dir="rtl">

ساده‌ترین الگو ⁨Unary⁩ است: یک درخواست، یک پاسخ. مثلاً ⁨GetOrderRequest⁩ می‌رود و یک پیام ⁨Order⁩ برمی‌گردد.

از نظر ذهنی شبیه همان تماس درخواست–پاسخ آشنایی است که در بسیاری از ⁨API⁩ها می‌بینید؛ فقط اینجا روی قرارداد ⁨gRPC⁩ و پیام ⁨Protobuf⁩ سوار شده.

بخش زیادی از فراخوانی‌های داخلی—مثل گرفتن وضعیت یک سفارش—همین شکل را دارند. سه الگوی بعدی وقتی معنا پیدا می‌کنند که داده به صورت جریان بیاید یا برود.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">RPC patterns · Server streaming</div>

# Server Streaming: One to Many

<div class="sc-lead">ListOrdersRequest → Order → Order → Order</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="100" width="150" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="135" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M220 120 H380" stroke="#5eead4" stroke-width="2.2" />
<polygon points="380,115 392,120 380,125" fill="#5eead4" />
<text x="300" y="105" text-anchor="middle" fill="#99f6e4" style="font-size: 12px">ListOrdersRequest</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="400" y="100" width="150" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="475" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Server</text>
</g>
<g class="sc-in" style="--d:.34s">
<path d="M400 155 H300" stroke="#f4c14a" stroke-width="2" />
<polygon points="300,150 288,155 300,160" fill="#f4c14a" />
<rect x="620" y="40" width="240" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="740" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Order</text>
</g>
<g class="sc-in" style="--d:.42s">
<path d="M400 170 H300" stroke="#f4c14a" stroke-width="2" />
<polygon points="300,165 288,170 300,175" fill="#f4c14a" />
<rect x="620" y="110" width="240" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="740" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Order</text>
</g>
<g class="sc-in" style="--d:.5s">
<path d="M400 185 H300" stroke="#f4c14a" stroke-width="2" />
<polygon points="300,180 288,185 300,190" fill="#f4c14a" />
<rect x="620" y="180" width="240" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="740" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Order</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨Server Streaming⁩ کلاینت یک درخواست می‌فرستد و سرور چند پیام پاسخ برمی‌گرداند. مثال منبع: فهرست سفارش‌های ثبت‌شده‌ی امروز. به‌جای اینکه همه‌چیز در یک پاسخ غول‌پیکر جمع شود، سفارش‌ها می‌توانند یکی‌یکی روی همان فراخوانی برسند.

این مدل برای تحویل تدریجی مفید است: کلاینت می‌تواند با رسیدن هر پیام کارش را شروع کند. البته این به معنای تضمین نیست که هر پیاده‌سازی حتماً از بافر کامل اجتناب کند؛ بستگی به سرور و کلاینت دارد.

ایده‌ی اصلی همان «یک به چند» روی یک فراخوانی است.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">RPC patterns · Client streaming</div>

# Client Streaming: Many to One

<div class="sc-lead">Update → Update → Update → Summary</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="200" height="90" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="140" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Warehouse scanner</text>
<text x="140" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">client stream</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M250 100 H420" stroke="#5eead4" stroke-width="2" />
<polygon points="420,95 432,100 420,105" fill="#5eead4" />
<text x="335" y="88" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Update</text>
<path d="M250 130 H420" stroke="#5eead4" stroke-width="2" />
<polygon points="420,125 432,130 420,135" fill="#5eead4" />
<text x="335" y="148" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Update</text>
<path d="M250 160 H420" stroke="#5eead4" stroke-width="2" />
<polygon points="420,155 432,160 420,165" fill="#5eead4" />
<text x="335" y="178" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Update</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="450" y="90" width="160" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="530" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Server</text>
</g>
<g class="sc-in" style="--d:.42s">
<path d="M620 135 H700" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="700,130 712,135 700,140" fill="#f4c14a" />
<rect x="720" y="100" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="800" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Summary</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Client Streaming⁩ برعکس است: کلاینت چند پیام می‌فرستد و در پایان یک پاسخ می‌گیرد. مثال انبار: اسکنر پشت‌سرهم به‌روزرسانی موجودی می‌فرستد، و وقتی جریان تمام شد سرور یک خلاصه برمی‌گرداند.

مزیت این است که همه‌ی آن به‌روزرسانی‌ها روی یک فراخوانی می‌مانند؛ لازم نیست برای هر اسکن یک تماس جدا باز و بسته کنید.

پاسخ نهایی وقتی معنا دارد که سرور مجموعه‌ی پیام‌های ورودی را دیده باشد—برای همین جهت جریان «چند به یک» است.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">RPC patterns · Bidirectional</div>

# Bidirectional Streaming: Both Directions

<div class="sc-lead">Location updates ↔ Route changes · each side sends independently</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="100" width="180" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="130" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Driver app</text>
<text x="130" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">client</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="700" y="100" width="180" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="790" y="135" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Tracking server</text>
<text x="790" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">server</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M230 110 H680" stroke="#5eead4" stroke-width="2" />
<polygon points="680,105 692,110 680,115" fill="#5eead4" />
<text x="455" y="98" text-anchor="middle" fill="#99f6e4" style="font-size: 12px">Location update</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M680 140 H230" stroke="#f4c14a" stroke-width="2" />
<polygon points="230,135 218,140 230,145" fill="#f4c14a" />
<text x="455" y="162" text-anchor="middle" fill="#fde68a" style="font-size: 12px">Route change</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M230 175 H680" stroke="#7dd3fc" stroke-width="2" />
<polygon points="680,170 692,175 680,180" fill="#7dd3fc" />
<text x="455" y="198" text-anchor="middle" fill="#bae6fd" style="font-size: 12px">Location update</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="220" y="230" width="480" height="42" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="257" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Not forced into alternating request–response turns</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨Bidirectional Streaming⁩ هر دو طرف می‌توانند مستقل پیام بفرستند. مثال پیگیری ارسال: اپ راننده موقعیت می‌فرستد، سرور در صورت نیاز مسیر را عوض می‌کند، و این پیام‌ها لازم نیست دقیقاً نوبتی و یکی‌درمیان باشند.

تفاوت مهم با الگوی درخواست–پاسخ متناوب همین استقلال است: هر سمت وقتی داده دارد می‌فرستد، بدون اینکه منتظر «نوبت» رسمی بماند.

روی اسلاید فلش‌های درهم‌تنیده همین ایده را نشان می‌دهند: جریان دوطرفه روی یک فراخوانی زنده.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">RPC patterns · .proto syntax</div>

# Declare the Call Pattern

<div class="sc-lead"><span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Schematic syntax</span> · <code>stream</code> on request, response, or both</div>

<div class="sc-grid-2 mt-3" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Unary</div>
<pre class="sc-mono mt-2" style="font-size: 0.92rem; line-height: 1.45; color: #99f6e4; margin: 0">rpc Get (Req) returns (Res);</pre>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Server stream</div>
<pre class="sc-mono mt-2" style="font-size: 0.92rem; line-height: 1.45; color: #fde68a; margin: 0">rpc List (Req) returns (stream Res);</pre>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Client stream</div>
<pre class="sc-mono mt-2" style="font-size: 0.92rem; line-height: 1.45; color: #99f6e4; margin: 0">rpc Send (stream Req) returns (Res);</pre>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.85rem 1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Bidirectional</div>
<pre class="sc-mono mt-2" style="font-size: 0.92rem; line-height: 1.45; color: #bae6fd; margin: 0">rpc Chat (stream Req) returns (stream Res);</pre>
</div>
</div>

<!--
<div dir="rtl">

در فایل ⁨.proto⁩ جهت جریان را با کلمه‌ی ⁨stream⁩ اعلام می‌کنید. اگر فقط روی پاسخ باشد، ⁨Server Streaming⁩ است. اگر فقط روی درخواست باشد، ⁨Client Streaming⁩ است. اگر روی هر دو باشد، دوطرفه است. و اگر هیچ‌کدام نباشد، همان ⁨Unary⁩ است.

این چهار امضا شماتیک‌اند—با نام‌های عمومی—تا نحو را نشان دهند؛ نه اینکه نقل‌قول مستقیم از قطعه‌کدهای ناقص منبع باشند.

با دیدن جای ⁨stream⁩، همان چهار اسلاید قبلی در قرارداد ثبت می‌شود و هر دو سمت کد تولیدشده همان الگو را می‌شناسند.

</div>
-->

---
layout: default
class: sc
section: Deadlines
---

<div class="sc-kicker">Reliability · Deadlines</div>

# Put a Deadline on the Call

<div class="sc-lead">Client deadline: <b>200 ms</b> · <code>grpc-timeout</code> · <code>DEADLINE_EXCEEDED</code></div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="180" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="130" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Order Service</text>
<text x="130" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">waits ≤ 200 ms</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M230 75 H320" stroke="#5eead4" stroke-width="2" />
<rect x="330" y="40" width="260" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Inventory (slow)</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">work may still be running</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="80" y="160" width="760" height="24" rx="8" fill="rgba(42,63,92,0.8)" />
<rect x="80" y="160" width="420" height="24" rx="8" fill="rgba(94,234,212,0.45)" />
<text x="460" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Timeline → deadline fires → DEADLINE_EXCEEDED</text>
<line x1="500" y1="150" x2="500" y2="195" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
<text x="500" y="140" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">200 ms</text>
</g>
</svg>

<!--
<div dir="rtl">

کلاینت می‌تواند برای فراخوانی مهلت بگذارد. در مثال منبع، سرویس سفارش برای تماس با موجودی حدود ⁨200 ms⁩ صبر می‌کند. این بودجه معمولاً به‌صورت ⁨grpc-timeout⁩ حمل می‌شود.

اگر موجودی کند باشد و مهلت بگذرد، کلاینت ⁨DEADLINE_EXCEEDED⁩ می‌بیند و دیگر معطل نمی‌ماند. سمت سرور هم می‌تواند مهلت را چک کند و کار غیرضروری را متوقف کند—مثلاً محاسبه‌ای که دیگر کسی منتظرش نیست.

بدون مهلت، یک وابستگی کند می‌تواند نخ‌ها و صف‌ها را در سرویس سفارش قفل کند.

</div>
-->

---
layout: default
class: sc
section: Deadlines
---

<div class="sc-kicker">Reliability · Propagation</div>

# Carry the Remaining Budget

<div class="sc-lead">Gateway 500 ms → Order used 300 ms → Inventory gets 200 ms remaining</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="200" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="140" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Gateway</text>
<text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">budget: 500 ms</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M250 65 H320" stroke="#5eead4" stroke-width="2" />
<rect x="330" y="30" width="240" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="450" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Order Service</text>
<text x="450" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">used: 300 ms</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M580 65 H650" stroke="#5eead4" stroke-width="2" />
<rect x="660" y="30" width="220" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="770" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Inventory</text>
<text x="770" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">remaining: 200 ms</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="120" y="150" width="680" height="110" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.5" />
<text x="460" y="195" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Cancellation can propagate</text>
<text x="460" y="225" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">When the client stops waiting, downstream work can be cancelled too</text>
</g>
</svg>

<!--
<div dir="rtl">

مهلت فقط یک عدد ثابت روی هر هاپ نیست؛ بودجه‌ی باقی‌مانده باید جلو برود. اگر دروازه ⁨500 ms⁩ بدهد و سرویس سفارش ⁨300 ms⁩ مصرف کند، تماس بعدی به موجودی باید حدود ⁨200 ms⁩ باقی‌مانده را ببیند—نه دوباره پانصد.

در بسیاری از پیاده‌سازی‌ها، وقتی ⁨Context⁩ درست پاس داده شود، این انتشار می‌تواند خودکار باشد. همین‌طور اگر کلاینت فراخوانی را متوقف کند، لغو می‌تواند به پایین‌دست منتشر شود تا کار بیهوده کمتر شود.

بدون این انضباط، هر لایه ممکن است بیشتر از بودجه‌ی واقعی کاربر صبر کند و تأخیرها روی هم جمع شوند.

</div>
-->

---
layout: default
class: sc
section: Status
---

<div class="sc-kicker">Reliability · Status codes</div>

# Status Codes Describe the Outcome

<div class="sc-lead">Grouped meanings — not a dense encyclopedia table.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.75rem 0.95rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Success</div>
<div class="sc-card-title mt-2" style="font-size: 1.2rem">OK</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.75rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Request</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">INVALID_ARGUMENT · NOT_FOUND · ALREADY_EXISTS</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.95rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Identity / access</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">UNAUTHENTICATED · PERMISSION_DENIED</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.75rem 0.95rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Capacity / time</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">RESOURCE_EXHAUSTED · UNAVAILABLE · DEADLINE_EXCEEDED</div>
</div>
</div>

<!--
<div dir="rtl">

کدهای وضعیت ⁨gRPC⁩ نتیجه‌ی فراخوانی را توصیف می‌کنند. ⁨OK⁩ یعنی موفق. گروه درخواست شامل چیزهایی مثل ⁨INVALID_ARGUMENT⁩، ⁨NOT_FOUND⁩ و ⁨ALREADY_EXISTS⁩ است: مشکل معمولاً در ورودی یا وضعیت منبع است.

در هویت و دسترسی، ⁨UNAUTHENTICATED⁩ یعنی «نمی‌دانیم کیستی» یا اعتبارنامه نیست؛ ⁨PERMISSION_DENIED⁩ یعنی «می‌شناسیمت، ولی اجازه‌ی این کار را نداری». این دو را قاطی نکنید.

گروه ظرفیت و دسترسی‌پذیری شامل ⁨RESOURCE_EXHAUSTED⁩ و ⁨UNAVAILABLE⁩ است، و زمان با ⁨DEADLINE_EXCEEDED⁩ جدا می‌شود. این تفکیک، تصمیم ⁨Retry⁩ را در اسلاید بعد روشن می‌کند.

</div>
-->

---
layout: default
class: sc
section: Retries
---

<div class="sc-kicker">Reliability · Retry judgment</div>

# Retry Only When It Makes Sense

<div class="sc-lead">Not every failure is safe to repeat.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.9rem 1rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Often retry</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">UNAVAILABLE</div>
<div class="sc-card-sub mt-1">Often temporary · another attempt may help.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.9rem 1rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Don't repeat</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">INVALID_ARGUMENT</div>
<div class="sc-card-sub mt-1">Same bad input will fail again.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.9rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Ambiguous</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">DEADLINE_EXCEEDED</div>
<div class="sc-card-sub mt-1">Outcome may be unknown — server might have finished.</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.9rem 1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Safety</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Idempotency matters</div>
<div class="sc-card-sub mt-1">Repeating a non-idempotent op can be unsafe.</div>
</div>
</div>

<!--
<div dir="rtl">

⁨UNAVAILABLE⁩ اغلب موقتی است و تکرار ممکن است کمک کند. ⁨INVALID_ARGUMENT⁩ را تکرار نکنید؛ همان ورودی دوباره رد می‌شود.

⁨DEADLINE_EXCEEDED⁩ مبهم است: شاید عملیات سمت سرور تمام شده باشد و فقط پاسخ دیر رسیده، یا نیمه‌کاره مانده باشد. اگر همان عملیات را دوباره بزنید—مخصوصاً اگر ⁨Idempotent⁩ نباشد—ممکن است دوبار شارژ، دوبار رزرو، یا اثر جانبی تکراری بسازید.

پس ⁨gRPC⁩ شکست شبکه را جادویی حذف نمی‌کند؛ فقط وضعیت را روشن‌تر گزارش می‌دهد. تصمیم تکرار همچنان مهندسی است.

</div>
-->

---
layout: default
class: sc
section: Retries
---

<div class="sc-kicker">Reliability · Example policy</div>

# Retries Need a Policy

<div class="sc-lead">Source example — not a universal default: retry <code>UNAVAILABLE</code> · up to 4 attempts · backoff 0.1 s → 0.2 s → 0.4 s</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="80" width="140" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="110" y="116" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Attempt 1</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M190 110 H240" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<text x="215" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 11px">0.1s</text>
<rect x="250" y="80" width="140" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="320" y="116" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Attempt 2</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M400 110 H450" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<text x="425" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 11px">0.2s</text>
<rect x="460" y="80" width="140" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="530" y="116" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Attempt 3</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M610 110 H660" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
<text x="635" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 11px">0.4s</text>
<rect x="670" y="80" width="140" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="740" y="116" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Attempt 4</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="160" y="180" width="600" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="211" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Configurable: which codes · max attempts · delay between attempts</text>
</g>
</svg>

<!--
<div dir="rtl">

تکرار باید سیاست داشته باشد، نه واکنش احساسی. در مثال منبع، فقط برای ⁨UNAVAILABLE⁩ تکرار می‌شود، سقف چهار تلاش است، و فاصله‌ها با ⁨Backoff⁩ از یک‌دهم ثانیه به دودهم و بعد چهار‌دهم می‌روند.

کدهای واجد شرایط، حداکثر تلاش، و تأخیر بین تلاش‌ها همگی قابل پیکربندی‌اند. این اعداد را به‌عنوان پیش‌فرض جهانی معرفی نکنید؛ فقط نمونه‌ی آموزشی همان منبع‌اند.

بدون سقف و بدون فاصله، تکرار می‌تواند خودِ منبع را بدتر تحت فشار بگذارد.

</div>
-->

---
layout: default
class: sc
section: Metadata
---

<div class="sc-kicker">Cross-cutting · Metadata</div>

# Metadata and Interceptors

<div class="sc-lead">Headers beside the business message · middleware-style hooks on the call</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="840" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="460" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Metadata: authorization · x-request-id · traceparent</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="40" y="120" width="180" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="130" y="162" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Client interceptor</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M230 155 H300" stroke="#5eead4" stroke-width="2" />
<rect x="310" y="120" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="370" y="162" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Call</text>
</g>
<g class="sc-in" style="--d:.34s">
<path d="M440 155 H510" stroke="#5eead4" stroke-width="2" />
<rect x="520" y="120" width="180" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="610" y="162" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Server interceptor</text>
</g>
<g class="sc-in" style="--d:.42s">
<path d="M710 155 H760" stroke="#5eead4" stroke-width="2" />
<rect x="770" y="120" width="110" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="825" y="162" text-anchor="middle" fill="#6ee7b7" style="font-size: 13px" font-weight="800">Method</text>
</g>
<g class="sc-in" style="--d:.5s">
<text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Attach / validate / log / measure latency — outside the business payload</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Metadata⁩ مثل هدر است: کنار پیام کسب‌وکار می‌آید، نه داخل آن. چیزهایی مثل مجوز، ⁨x-request-id⁩، یا ⁨traceparent⁩ از این مسیر رد می‌شوند.

⁨Interceptor⁩ها قلاب‌های میان‌افزاری روی فراخوانی‌اند. سمت کلاینت می‌توانند ⁨Metadata⁩ را بچسبانند؛ سمت سرور می‌توانند اعتبارسنجی، لاگ، یا اندازه‌گیری تأخیر انجام دهند و بعد متد اصلی را صدا بزنند.

اگر با میان‌افزار وب آشنا باشید، مدل ذهنی نزدیک است: نگرانی‌های عرضی را از منطق اصلی متد جدا می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Load balancing
---

<div class="sc-kicker">Operations · L4 trap</div>

# The L4 Load-Balancing Trap

<div class="sc-lead">One long-lived connection · L4 distributes connections, not calls</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="110" width="140" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="110" y="152" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M190 145 H260" stroke="#5eead4" stroke-width="2" />
<rect x="270" y="110" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="340" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">L4 balancer</text>
<text x="340" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">per connection</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M410 145 H480" stroke="#fb7185" stroke-width="2.4" />
<rect x="490" y="20" width="150" height="55" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.6" />
<text x="565" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Inv-1 BUSY</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="490" y="90" width="150" height="45" rx="10" fill="rgba(42,63,92,0.6)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="565" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inv-2 idle</text>
<rect x="490" y="150" width="150" height="45" rx="10" fill="rgba(42,63,92,0.6)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="565" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inv-3 idle</text>
<rect x="680" y="90" width="150" height="45" rx="10" fill="rgba(42,63,92,0.6)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="755" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inv-4 idle</text>
<rect x="680" y="150" width="150" height="45" rx="10" fill="rgba(42,63,92,0.6)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="755" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Inv-5 idle</text>
</g>
<g class="sc-in" style="--d:.45s">
<text x="460" y="260" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="600">One busy backend · four mostly idle — new servers may see little traffic</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨gRPC⁩ اغلب اتصال‌های طولانی‌مدت نگه می‌دارد. یک بالانسر لایه‌ی چهار اتصال‌ها را توزیع می‌کند، نه تک‌تک فراخوانی‌ها. اگر کلاینت یک اتصال بلندمدت به یکی از پنج سرور موجودی باز کند، همه‌ی تماس‌های بعدی همان اتصال همان سرور را می‌زنند.

نتیجه می‌تواند این باشد: یک بک‌اند شلوغ و چهارتای دیگر تقریباً بیکار. سرورهای تازه‌اضافه‌شده هم از اتصال‌های قدیمی ترافیک کمی می‌گیرند، چون آن اتصال‌ها هنوز به مقصد قبلی چسبیده‌اند.

اینجا اشتباه این است که فکر کنید «یک اتصال بلندمدت خودش بار را یکنواخت پخش می‌کند»؛ در پشت ⁨L4⁩ معمولاً این‌طور نیست.

</div>
-->

---
layout: default
class: sc
section: Load balancing
---

<div class="sc-kicker">Operations · Solutions</div>

# Distribute Calls, Not Just Connections

<div class="sc-lead">Three complementary approaches — connection age is not a full substitute for balancing.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.9rem 0.95rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">L7 proxy</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">L7 proxy (e.g., Envoy)</div>
<div class="sc-card-sub mt-1">Understands requests · can balance per call · extra hop.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.9rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Client</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Client-side balancing</div>
<div class="sc-card-sub mt-1">Client spreads calls across backends · more client config.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.9rem 0.95rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Complement</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Maximum connection age</div>
<div class="sc-card-sub mt-1">Forces reconnects · helps churn · not a full balancer.</div>
</div>
</div>

<!--
<div dir="rtl">

برای توزیع واقعی فراخوانی‌ها چند راه مکمل هست. یک پراکسی لایه‌ی هفت مثل ⁨Envoy⁩ درخواست را می‌فهمد و می‌تواند بار را بر اساس فراخوانی پخش کند؛ هزینه‌اش یک هاپ اضافه است.

بالانس سمت کلاینت، خودِ کلاینت را طوری پیکربندی می‌کند که تماس‌ها را بین بک‌اندها پخش کند؛ پیچیدگی تنظیمات به کلاینت می‌آید.

محدود کردن حداکثر عمر اتصال باعث می‌شود اتصال‌ها دوره‌ای دوباره برقرار شوند و ترافیک کهنه کمتر به یک سرور بچسبد؛ ولی این مکمل است، نه جایگزین بالانس درست. هدف این است فراخوانی‌ها پخش شوند، نه فقط اتصال‌ها.

</div>
-->

---
layout: default
class: sc
section: Browsers
---

<div class="sc-kicker">Edge · Browser access</div>

# Browsers Need an Adaptation

<div class="sc-lead">Standard gRPC hits browser limits · gRPC-Web via a proxy</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="180" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="130" y="128" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Browser</text>
<text x="130" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">limited HTTP/2 / trailers</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M230 130 H310" stroke="#5eead4" stroke-width="2" />
<rect x="320" y="90" width="220" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="430" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">gRPC-Web proxy</text>
<text x="430" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">adaptation layer</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M550 130 H630" stroke="#5eead4" stroke-width="2" />
<rect x="640" y="90" width="240" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="760" y="128" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">gRPC service</text>
<text x="760" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">full protocol</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="120" y="210" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="241" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Unary + server streaming · no client or bidirectional streaming</text>
</g>
</svg>

<!--
<div dir="rtl">

مرورگرها با ⁨gRPC⁩ استاندارد راحت نیستند؛ دسترسی کامل به قابلیت‌های ⁨HTTP/2⁩ و ⁨Trailer⁩ها محدود است. راه رایج، ⁨gRPC-Web⁩ از طریق یک پراکسی است: مرورگر با گویش وب حرف می‌زند، پراکسی به ⁨gRPC⁩ کامل ترجمه می‌کند.

طبق محدودیت بیان‌شده برای این الگو، معمولاً ⁨Unary⁩ و ⁨Server Streaming⁩ پشتیبانی می‌شوند؛ ⁨Client Streaming⁩ و جریان دوطرفه در این مسیر وب مطرح نیستند.

پس اگر کلاینت اصلی‌تان مرورگر است، یا باید این لایه را بپذیرید یا مرز پروتکل را جای دیگری بگذارید—که اسلاید بعد همان گزینه را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Hybrid
---

<div class="sc-kicker">Edge · Transcoding</div>

# REST Outside, gRPC Inside

<div class="sc-lead">Browser / external client → REST + JSON → gateway → gRPC → internal services</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="100" width="180" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="120" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Browser / external</text>
<text x="120" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">REST + JSON</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M220 140 H290" stroke="#f4c14a" stroke-width="2" />
<rect x="300" y="85" width="240" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="420" y="125" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Gateway</text>
<text x="420" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">transcoding</text>
<text x="420" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">gRPC-Gateway / Envoy</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M550 120 H620" stroke="#5eead4" stroke-width="2" />
<path d="M550 160 H620" stroke="#5eead4" stroke-width="2" />
<rect x="630" y="50" width="250" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="755" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Order Service (gRPC)</text>
<rect x="630" y="150" width="250" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="755" y="192" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Inventory (gRPC)</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Shared .proto contract · external REST and internal gRPC can coexist</text>
</g>
</svg>

<!--
<div dir="rtl">

الگوی رایج این است که بیرون سیستم ⁨REST⁩ و ⁨JSON⁩ بماند و داخل سیستم سرویس‌ها با ⁨gRPC⁩ حرف بزنند. دروازه درخواست خارجی را می‌گیرد و با ⁨Transcoding⁩ به فراخوانی داخلی تبدیل می‌کند.

نمونه‌های آشنا برای این لایه ⁨gRPC-Gateway⁩ یا ⁨Envoy⁩ هستند. اگر قرارداد از همان ⁨.proto⁩ بیاید، شکل خارجی و داخلی می‌توانند هم‌تراز بمانند بدون اینکه مجبور شوید پروتکل داخلی را به مرورگر تحمیل کنید.

این هم‌زیستی، جواب عملی همان محدودیت مرورگر است: مرز پروتکل را روی دروازه می‌گذارید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Closing · Decision</div>

# Choose gRPC Deliberately

<div class="sc-lead">A fit for some boundaries — not a universal winner.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.85rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Strong fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">Internal services · streaming · latency-sensitive calls</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Consider REST</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">Public APIs · browser simplicity · CDN caching</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 0.9rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Plan for</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; color: #d5e0ee">Deadlines · retries · observability · load balancing</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding: 0.9rem 1.1rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 1.08rem; color: #fde68a; font-weight: 700; line-height: 1.4">
In the e-commerce example, where should the protocol boundary sit?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی جلسه این است: ⁨gRPC⁩ قرارداد مشترک، کد تولیدشده، ⁨Protobuf⁩، ⁨HTTP/2⁩، و چهار الگوی فراخوانی را یک‌جا می‌آورد. برای سرویس‌های داخلی، جریان داده، و تماس‌های حساس به تأخیر اغلب تناسب قوی دارد.

برای ⁨API⁩ عمومی، سادگی مرورگر، یا کش ⁨CDN⁩، ⁨REST⁩ هنوز گزینه‌ی عملی است. و اگر ⁨gRPC⁩ را انتخاب کردید، از روز اول برای مهلت، سیاست تکرار، مشاهده‌پذیری، و توزیع بار فراخوانی‌ها برنامه بگذارید—نه بعد از اولین حادثه در پروداکشن.

سؤال پایانی را روی معماری فروشگاهی‌مان بگذارید: مرز پروتکل کجا باید باشد؟ روی دروازه، بین سرویس سفارش و موجودی، یا جای دیگر؟ جواب درست همان‌جایی است که محدودیت‌های واقعی کلاینت و عملیات شما ایجاب می‌کند.

</div>
-->

