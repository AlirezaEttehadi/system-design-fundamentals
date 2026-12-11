---
theme: default
title: REST Fundamentals
info: |
  REST Fundamentals — System Design Fundamentals, Session 25.
  A Persian-narrated educational video covering resource URLs, HTTP verbs,
  safety and idempotency, status codes, RFC 9457 errors, pagination,
  versioning, Cache-Control, ETags, and optimistic concurrency.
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
  ogTitle: REST Fundamentals
  ogDescription: Resources, HTTP Semantics, Pagination, Versioning & Caching
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Foundations · Session 25</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">REST Fundamentals:<br>Designing Predictable APIs</h1>
<div class="mt-4 text-lg muted leading-snug">Resources · HTTP Semantics · Pagination · Versioning &amp; Caching</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">GET</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">POST</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">PUT</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">PATCH</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">DELETE</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="340" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="210" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">E-commerce domain</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="30" y="110" width="110" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="85" y="155" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">customers</text>
<text x="85" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/customers</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="155" y="110" width="110" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="210" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">products</text>
<text x="210" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/products</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="280" y="110" width="110" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="335" y="155" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">orders</text>
<text x="335" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/orders</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="50" y="240" width="320" height="42" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="267" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Predictable contracts across clients &amp; teams</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی بیست‌وپنجم از System Design Foundations. موضوع این ویدیو REST Fundamentals هست: طراحی APIهایی که قابل پیش‌بینی بمونن.

نوشتن چند تا Endpoint که کار کنن آسونه. سخت‌تر اینه که وقتی تیم‌ها و کلاینت‌ها زیاد می‌شن، قرارداد همچنان پایدار بمونه و بشه حدسش زد. توی این جلسه با مدل فروشگاهی customers، products و orders جلو می‌ریم و Resourceها، معنای متدهای HTTP، صفحه‌بندی، نسخه‌بندی و Caching رو روی همین دامنه می‌بینیم.

هدف مهندسی اینه: یه API بسازید که توی مقیاس، برای آدم و برای ابزار، همچنان قابل پیش‌بینی باشه.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# The Cost of Inconsistency

<div class="sc-lead">Small contract drifts become expensive client bugs.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.85rem 0.95rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Break</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Renamed fields break consumers</div>
<div class="sc-card-sub mt-1">Clients parse yesterday’s shape.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Friction</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Inconsistent conventions raise cognitive load</div>
<div class="sc-card-sub mt-1">Every endpoint feels new.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 0.95rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Custom</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Ad-hoc error shapes force custom parsing</div>
<div class="sc-card-sub mt-1">No shared client error path.</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.85rem 1.1rem; border-color: rgba(52,211,153,0.45); text-align: center">
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">The Goal</div>
<div style="margin-top: 0.55rem; font-size: 1.35rem; font-weight: 700; color: #a7f3d0">Predictability</div>
</div>

<!--
<div dir="rtl">

هزینه‌ی ناسازگاری رو دست‌کم نگیرید. اگه اسم یه فیلد رو عوض کنید، کلاینت‌هایی که هنوز شکل قدیمی رو می‌خونن می‌شکنن و Regression می‌سازن. اگه هر Endpoint قرارداد خودش رو داشته باشه، بار ذهنی تیم بالا می‌ره و هر فراخوانی مثل یه API جدید حس می‌شه.

بدتر از همه، وقتی شکل خطاها بی‌قاعده باشه، هر کلاینت باید یه Parser اختصاصی بنویسه. ساعت‌های مهندسی روی منطق سفارشی هدر می‌ره، نه روی محصول. قرارداد ثابت و Convention مشترک، همون ساعت‌ها رو برمی‌گردونه.

هدف این فصل یه کلمه‌ست: Predictability. وقتی قرارداد پیش‌بینی‌پذیر باشه، کلاینت‌ها کمتر می‌شکنن و تیم‌ها سریع‌تر جلو می‌رن.

</div>
-->

---
layout: default
class: sc
section: Resources
---

<div class="sc-kicker">Resources &amp; URLs</div>

# Resources and URLs: Nouns, Not Verbs

<div class="sc-lead">The path names the resource. The HTTP verb carries the intent.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.9rem 1rem">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">Avoid</div>
<div class="mt-3 flex flex-col gap-2.5 sc-mono" style="font-size: 1.05rem; color: #fda4af">
<div>/get-orders</div>
<div>/create-order</div>
<div>/cancel-order</div>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.16s; padding: 0.9rem 1rem">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">Prefer</div>
<div class="mt-3 flex flex-col gap-2.5 sc-mono" style="font-size: 1.05rem; color: #a7f3d0">
<div>GET /orders</div>
<div>POST /orders</div>
<div>POST /orders/123/cancel</div>
</div>
</div>
</div>

<div class="sc-chips mt-3 sc-in" style="--d:.28s">
<span class="sc-chip teal">Use nouns</span>
<span class="sc-chip">Plural collections · /orders</span>
<span class="sc-chip gold">Lowercase + hyphens · /shipping-addresses</span>
</div>

<!--
<div dir="rtl">

URL باید موجودیت رو نشون بده، نه فعل رو. مسیرهایی مثل `/get-orders` یا `/create-order` فعل رو داخل آدرس می‌ذارن و نقش متد HTTP رو تکراری و گیج‌کننده می‌کنن.

شکل درست اینه: مجموعه با اسم جمع، مثل `/orders`. خوندن با `GET /orders`. ساختن با `POST /orders`. و برای کنسل، در صورت نیاز `POST /orders/123/cancel` یا PATCH. قانون‌ها ساده‌ان: از اسم استفاده کنید، مجموعه‌ها رو جمع بنویسید، و مسیرها رو با حروف کوچیک و hyphen نگه دارید، مثل `/shipping-addresses`.

خلاصه: URL مساوی منبعه. فعل HTTP مساوی نیت عملیات.

</div>
-->

---
layout: default
class: sc
section: Resources
---

<div class="sc-kicker">Resources · Nesting</div>

# Resource Hierarchy and Nesting Limits

<div class="sc-lead">If a resource has its own ID, keep a top-level path available.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="860" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="460" y="48" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Too deep · fragile · many parent IDs</text>
<text x="460" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-family="var(--slidev-font-mono)">/customers/42/orders/123/items/4/reviews</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="115" width="420" height="150" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="240" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Max ~1 nesting level</text>
<text x="240" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-family="var(--slidev-font-mono)">/customers/42/orders</text>
<text x="240" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">scoped collection under a parent</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="470" y="115" width="420" height="150" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="680" y="155" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Top-level + filter</text>
<text x="680" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-family="var(--slidev-font-mono)">/orders/123</text>
<text x="680" y="220" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-family="var(--slidev-font-mono)">/orders?customerId=42</text>
</g>
</svg>

<!--
<div dir="rtl">

تودرتویی عمیق مثل `/customers/42/orders/123/items/4/reviews` شکننده‌ست. کلاینت باید چند تا شناسه‌ی والد رو همیشه بدونه، و مسیر با هر تغییر سلسله‌مراتب می‌شکنه. دیباگ و مجوزدهی هم سخت‌تر می‌شه، چون هر لایه یه فرض اضافه به قرارداد اضافه می‌کنه.

قانون سرانگشتی: حداکثر حدود یه سطح تودرتو کافیه. مثلاً `/customers/42/orders`. اگه منبع شناسه‌ی یکتای خودش رو داره، همون رو توی سطح بالا نگه دارید: `/orders/123`. برای فهرست فیلترشده هم `/orders?customerId=42` روشن‌تر از سلسله‌مراتب طولانیه و وابستگی به والد رو اختیاری می‌کنه.

هدف اینه که URL سلسله‌مراتبی خسته‌کننده نشه، نه اینکه رابطه‌ی والد و فرزند رو کامل حذف کنید. رابطه رو توی مدل داده نگه دارید. توی مسیر فقط به‌اندازه‌ی لازم نشون بدید.

</div>
-->

---
layout: default
class: sc
section: HTTP Verbs
---

<div class="sc-kicker">HTTP Verbs</div>

# HTTP Verbs: Mapping to Resource State

<div class="sc-lead"><span class="sc-mono">PUT</span> replaces the whole resource · <span class="sc-mono">PATCH</span> changes only supplied fields</div>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem; grid-template-columns: 1fr 1fr 1fr;">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">GET</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Retrieve</div>
<div class="sc-mono mt-2" style="color: #99f6e4; font-size: 0.95rem">GET /orders/123</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.75rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">POST</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Create</div>
<div class="sc-mono mt-2" style="color: #fde68a; font-size: 0.95rem">POST /orders</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.85rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">PUT</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Replace entire</div>
<div class="sc-card-sub mt-1">Missing fields reset</div>
</div>
</div>
<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.22s; padding: 0.75rem 0.85rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.08rem 0.5rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">PATCH</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Partial update</div>
<div class="sc-mono mt-2" style="color: #e9d5ff; font-size: 0.95rem">PATCH /orders/123</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.75rem 0.85rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">DELETE</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Remove resource</div>
<div class="sc-mono mt-2" style="color: #fda4af; font-size: 0.95rem">DELETE /orders/123</div>
</div>
</div>

<!--
<div dir="rtl">

متدهای HTTP رو به تغییر حالت منبع وصل کنید. GET خوندنه. POST معمولاً ساختن منبع جدیده، مثل `POST /orders`. DELETE حذفه.

فرق عملی مهم بین PUT و PATCH هست. PUT جایگزینی کامله: بدنه‌ی درخواست نماینده‌ی کل منبع می‌شه، و فیلدهایی که نفرستی ممکنه ریست بشن. PATCH فقط فیلدهای ارسال‌شده رو عوض می‌کنه. مثلاً `PATCH /orders/123` برای تغییر جزئی وضعیت یا آدرس.

انتخاب درست متد، قرارداد معنایی رو برای کلاینت، Gateway و ابزارهای مانیتورینگ یکی نگه می‌داره.

</div>
-->

---
layout: default
class: sc
section: Safety
---

<div class="sc-kicker">Safety &amp; Idempotency</div>

# Safety and Idempotency: The Network Contract

<div class="sc-lead"><b>Safe</b> = no server-state mutation · <b>Idempotent</b> = same resulting state after repeats</div>

<table class="sc-table mt-2" style="font-size: 0.98rem">
<thead>
<tr><th>Method</th><th>Safe</th><th>Idempotent</th></tr>
</thead>
<tbody>
<tr><td class="sc-mono" style="color: #5eead4">GET</td><td style="color: #34d399">Yes</td><td style="color: #34d399">Yes</td></tr>
<tr><td class="sc-mono" style="color: #a5b4fc">PUT</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
<tr><td class="sc-mono" style="color: #fb7185">DELETE</td><td style="color: #f87171">No</td><td style="color: #34d399">Yes</td></tr>
<tr><td class="sc-mono" style="color: #f4c14a">POST</td><td style="color: #f87171">No</td><td style="color: #f87171">No</td></tr>
<tr><td class="sc-mono" style="color: #d8b4fe">PATCH</td><td style="color: #f87171">No</td><td style="color: #fde68a">Not guaranteed</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

دو تا قرارداد شبکه‌ای رو دقیق نگه دارید. Safe یعنی درخواست فقط خواندنیه و حالت سرور رو عوض نمی‌کنه. خزنده‌ها و Cacheها روی همین فرض تکیه می‌کنن. Idempotent یعنی اجرای تکراری همون درخواست، به همون حالت نهایی می‌رسه.

GET هم امنه هم Idempotent. PUT و DELETE امن نیستن ولی Idempotent هستن. POST نه امنه نه Idempotent. برای PATCH، Idempotent بودن تضمین عمومی نداره و به خودِ پَچ بستگی داره.

این ماتریس پایه‌ی تصمیم Retry، Caching، و طراحی امن عملیات روی شبکه‌ست.

</div>
-->

---
layout: default
class: sc
section: Safety
---

<div class="sc-kicker">Safety · Retries</div>

# Network Retries and Idempotency Keys

<div class="sc-lead">Make non-idempotent <span class="sc-mono">POST</span> safe to retry with the same key.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="130" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="85" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Client</text>
<text x="85" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">cyan</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="160" :y1="70" :x2="250" :y2="70" color="#5eead4" :width="2.2" flow />
<rect x="270" y="25" width="300" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="420" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">POST /orders</text>
<text x="420" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">Idempotency-Key: ord-7f3a</text>
<text x="420" y="100" text-anchor="middle" fill="#fda4af" style="font-size: 12px">timeout / drop</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="160" :y1="210" :x2="250" :y2="210" color="#f4c14a" :width="2.2" flow />
<rect x="20" y="180" width="130" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="85" y="222" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Retry</text>
<rect x="270" y="170" width="300" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="420" y="205" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Same key again</text>
<text x="420" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">Idempotency-Key: ord-7f3a</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="580" :y1="215" :x2="650" :y2="215" color="#34d399" :width="2.2" flow />
<rect x="670" y="160" width="230" height="110" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="785" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Cached response</text>
<text x="785" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">no duplicate order</text>
</g>
</svg>

<!--
<div dir="rtl">

چرا POST روی Timeout شبکه خطرناکه؟ کلاینت نمی‌دونه سفارش ساخته شده یا نه. اگه بدون حفاظت دوباره بفرسته، ممکنه سفارش تکراری بسازه.

راه حل رایج، هدر `Idempotency-Key` هست. کلاینت قبل از اولین تلاش یه کلید می‌سازه، مثلاً `ord-7f3a`، و روی هر Retry همون کلید رو می‌فرسته. سرور اگه اون کلید رو قبلاً دیده باشه، به‌جای ساختن دوباره‌ی سفارش، جواب ذخیره‌شده رو برمی‌گردونه.

با این کار عملیات غیر Idempotent برای Retry امن می‌شه، و باگ‌های duplicate توی پرداخت و سفارش کم می‌شن.

</div>
-->

---
layout: default
class: sc
section: Actions
---

<div class="sc-kicker">Beyond CRUD</div>

# Modeling Actions Beyond Basic CRUD

<div class="sc-lead">Cancel / refund: pick the pattern that matches side effects and audit needs.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.9rem">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">1 · State update</div>
<div class="sc-mono mt-3" style="color: #99f6e4; font-size: 0.92rem; line-height: 1.45">PATCH /orders/123<br/>{"status":"cancelled"}</div>
<div class="sc-card-sub mt-2">Simple field change</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">2 · Action sub-resource</div>
<div class="sc-mono mt-3" style="color: #fde68a; font-size: 0.92rem; line-height: 1.45">POST /orders/123/cancel</div>
<div class="sc-card-sub mt-2">Deliberate exception · Stripe-style</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 0.9rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Action resource</div>
<div class="sc-mono mt-3" style="color: #c7d2fe; font-size: 0.92rem; line-height: 1.45">POST /refunds<br/>{"orderId":123}</div>
<div class="sc-card-sub mt-2">Own lifecycle &amp; audit trail</div>
</div>
</div>

<!--
<div dir="rtl">

همه‌ی عملیات‌ها CRUD ساده نیستن. برای لغو سفارش یا Refund سه تا الگوی معتبر دارید.

اول، به‌روزرسانی حالت: `PATCH /orders/123` با `{"status":"cancelled"}`، وقتی تغییر عمدتاً یه فیلده. دوم، زیرمنبع اکشن مثل `POST /orders/123/cancel`. این یه استثنای آگاهانه‌ست که Stripe هم استفاده می‌کنه، وقتی کنسل معنای عملیاتی مشخصی داره. سوم، منبع مستقل مثل `POST /refunds` با `orderId`، وقتی اکشن چرخه‌ی عمر، اثر جانبی مالی، و ردپای حسابرسی خودش رو می‌خواد.

انتخاب الگو باید با اندازه‌ی Side Effect و نیاز به Audit Trail جور باشه، نه فقط با سلیقه‌ی نام‌گذاری.

</div>
-->

---
layout: default
class: sc
section: Status Codes
---

<div class="sc-kicker">Status Codes</div>

# HTTP Status Codes: Semantic Categorization

<div class="sc-lead">Clients, balancers, and monitors key off the status — not an error flag in a 200 body.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.55rem; font-size: 0.88rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.7rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">2xx Success</div>
<div class="mt-2 flex flex-col gap-1.5" style="color: #d5e0ee">
<div><span class="sc-mono" style="color: #34d399">200</span> OK</div>
<div><span class="sc-mono" style="color: #34d399">201</span> Created <span class="muted">+ Location</span></div>
<div><span class="sc-mono" style="color: #34d399">204</span> No Content</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">4xx Client</div>
<div class="mt-2 flex flex-col gap-1" style="color: #d5e0ee; line-height: 1.35">
<div><span class="sc-mono" style="color: #fde68a">400</span> Bad Request</div>
<div><span class="sc-mono" style="color: #fde68a">401</span> Unauthorized · Authn</div>
<div><span class="sc-mono" style="color: #fde68a">403</span> Forbidden · Authz</div>
<div><span class="sc-mono" style="color: #fde68a">404</span> Not Found</div>
<div><span class="sc-mono" style="color: #fde68a">409</span> Conflict</div>
<div><span class="sc-mono" style="color: #fde68a">422</span> Unprocessable</div>
<div><span class="sc-mono" style="color: #fde68a">429</span> Too Many Requests</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.2s; padding: 0.7rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">5xx Server</div>
<div class="mt-2 flex flex-col gap-1.5" style="color: #d5e0ee">
<div><span class="sc-mono" style="color: #fda4af">500</span> Internal Error</div>
<div><span class="sc-mono" style="color: #fda4af">503</span> Service Unavailable</div>
</div>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.3s; padding: 0.65rem 1rem; text-align: center">
<div style="color: #fda4af; font-weight: 700; font-size: 1.05rem">Never return 200 OK with {"error": true} in the body</div>
</div>

<!--
<div dir="rtl">

کد وضعیت HTTP زبان مشترک کلاینت، Load Balancer و مانیتورینگه. روی 2xx موفقیت می‌خونن. 201 Created معمولاً با هدر Location می‌اد. 204 یعنی موفق، بدون بدنه.

4xx خطای کلاینته: 401 برای احراز هویت، 403 برای مجوز، 404، 409 Conflict، 422 برای محتوای غیرقابل‌پردازش، و 429 برای محدودیت نرخ. 5xx یعنی مشکل سرور، مثل 500 یا 503، و اغلب منطق Retry و آلارم رو روشن می‌کنه.

یه آنتی‌پترن خطرناک: برگردوندن 200 OK با `{"error": true}` توی بدنه. ابزارها فکر می‌کنن همه‌چیز خوبه، در حالی که کلاینت باید جداگانه بدنه رو بشکافه.

</div>
-->

---
layout: default
class: sc
section: Errors
---

<div class="sc-kicker">Errors · RFC 9457</div>

# Consistent Error Responses & RFC 9457

<div class="sc-lead">Machine-readable codes + human messages + field details + requestId.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Custom consistent JSON</div>

```json
{
  "error": {
    "code": "VALIDATION_FAILED",
    "message": "Order is invalid",
    "details": [
      { "field": "items", "issue": "empty" }
    ],
    "requestId": "req_8f2a"
  }
}
```

</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">RFC 9457 Problem Details</div>

```json
{
  "type": "https://api.ex/errors/validation",
  "title": "Validation Failed",
  "status": 422,
  "detail": "Order is invalid",
  "instance": "/orders"
}
```

</div>
</div>

<!--
<div dir="rtl">

شکل خطا باید توی همه‌ی Endpointها یکی باشه. توی مدل سفارشی، یه `code` ماشین‌خوان برای منطق UI دارید، یه `message` آدم‌خوان، آرایه‌ی `details` برای خطای سطح فیلد مثل `items` خالی، و `requestId` برای همبستگی با لاگ سرور.

استاندارد RFC 9457 Problem Details همین ایده‌ها رو با فیلدهای `type`، `title`، `status`، `detail` و `instance` رسمی می‌کنه. مهم اینه که کلاینت همیشه بدونه کجا کد ماشین رو بخونه، کجا پیام آدم رو، و کجا شناسه‌ی درخواست رو. نه اینکه برای هر سرویس یه Parser تازه بنویسه.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Query Parameters</div>

# Query Parameters: Filtering, Sorting, and Projection

<div class="sc-lead">Standardize parameter names globally across every collection endpoint.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="840" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="52" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-family="var(--slidev-font-mono)">GET /orders?status=shipped&amp;customerId=42</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="40" y="95" width="270" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="175" y="128" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Filtering</text>
<text x="175" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">status · customerId</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="325" y="95" width="270" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Sorting</text>
<text x="460" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">sort=-created_at</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="610" y="95" width="270" height="80" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="745" y="128" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Projection</text>
<text x="745" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">fields=id,status,total</text>
</g>
<g class="sc-in" style="--d:.38s">
<rect x="120" y="205" width="680" height="60" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="460" y="242" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="700">One naming scheme everywhere — not sort vs order_by per endpoint</text>
</g>
</svg>

<!--
<div dir="rtl">

پارامترهای Query رو برای فیلتر، مرتب‌سازی و Projection یکی کنید. فیلتر مثل `GET /orders?status=shipped` به‌همراه `customerId=42`. مرتب‌سازی با `sort=-created_at` که علامت منفی یعنی نزولی. انتخاب فیلد با `fields=id,status,total` حجم جواب رو برای موبایل کم می‌کنه و پهنای باند رو ذخیره می‌کنه.

اصل مهم: اسم پارامترها رو توی همه‌ی مجموعه‌ها استاندارد کنید، تا مصرف‌کننده مجبور نباشه برای هر Endpoint چک کنه آیا `sort` هست یا `order_by`. یه قرارداد سراسری، مستندات، SDK و کلاینت مشترک رو ساده می‌کنه و هزینه‌ی یادگیری تیم‌های جدید رو پایین می‌اره.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Pagination · Offset</div>

# Pagination Strategy 1: Offset-Based

<div class="sc-lead">Simple mental model — common in admin tables with stable data.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.9rem 1rem">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">Request</div>
<div class="sc-mono mt-3" style="color: #99f6e4; font-size: 1.05rem">GET /orders?limit=20&amp;offset=40</div>
<div class="sc-card-sub mt-3">Skip 40 · return next 20</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.9rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">SQL mapping</div>
<div class="sc-mono mt-3" style="color: #c7d2fe; font-size: 0.88rem; line-height: 1.55">SELECT * FROM orders<br/>ORDER BY id<br/>LIMIT 20 OFFSET 40;</div>
</div>
</div>

<div class="sc-chips mt-3 sc-in" style="--d:.28s">
<span class="sc-chip good">Easy to implement</span>
<span class="sc-chip gold">Jump to page N</span>
</div>

<!--
<div dir="rtl">

صفحه‌بندی Offset مدل ذهنی ساده‌ای داره. `GET /orders` با `limit=20` و `offset=40` یعنی چهل تا ردیف رو رد کنید و بیست‌تای بعدی رو بدید. نگاشت مستقیم به SQL هم روشنه: `LIMIT 20 OFFSET 40`.

مزیت‌ها برای داشبورد ادمین واضحن. پیاده‌سازی آسونه و پرش به صفحه‌ی دلخواه ممکنه. وقتی داده‌ها نسبتاً ثابتن و عمق صفحه کمه، این الگو هنوز رایجه و قابل دفاعه.

اسلاید بعد می‌بینیم همین سادگی توی مقیاس و داده‌ی زنده چه هزینه‌هایی داره.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Pagination · Offset Flaws</div>

# The Flaws of Offset Pagination at Scale

<div class="sc-lead">Deep offsets scan discarded rows · live inserts shift page boundaries.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.85rem 0.95rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Performance</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">OFFSET 100000</div>
<div class="sc-card-sub mt-1">Scan &amp; discard 100k rows before returning 20.</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.85rem 0.95rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Consistency</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Insert / delete drift</div>
<div class="sc-card-sub mt-1">Duplicates across pages · skipped items.</div>
</div>
</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<text x="120" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Page 1</text>
<rect x="30" y="40" width="180" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.4" />
<text x="120" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">… · #1180 · …</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="260" y="45" width="160" height="40" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="1.4" />
<text x="340" y="71" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">new insert at top</text>
<ScArrow :x1="430" :y1="65" :x2="500" :y2="65" color="#fb7185" :width="2" />
</g>
<g v-click class="sc-in" style="--d:.08s">
<text x="700" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Page 2 after shift</text>
<rect x="520" y="40" width="360" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.4" />
<text x="700" y="72" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">#1180 appears again · duplicates</text>
</g>
</svg>

<!--
<div dir="rtl">

دو تا گلوگاه جدی Offset رو ببینید. اول عملکرد: `OFFSET 100000` دیتابیس رو وادار می‌کنه صد هزار ردیف رو اسکن کنه و دور بریزه تا بیست‌تای بعدی رو بده. توی عمق صفحه، هزینه خطی رشد می‌کنه.

دوم پایداری: وقتی کاربر بین صفحه‌ها جابه‌جا می‌شه و داده‌ی زنده بالای فهرست درج می‌شه، ردیف‌ها جابه‌جا می‌شن. آیتمی مثل #1180 ممکنه توی صفحه‌ی یک دیده بشه و بعد از درج جدید، دوباره توی صفحه‌ی دو ظاهر بشه. حذف هم باعث پرش آیتم می‌شه.

برای فیدهای فعال و اسکرول عمیق، این باگ‌ها واقعی‌ان. فقط روی کاغذ نیستن.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Pagination · Cursor</div>

# Pagination Strategy 2: Cursor-Based

<div class="sc-lead">Remember where the last page ended · indexed lookup stays near constant-time.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip cyan" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Client</div>
<div class="sc-mono mt-2" style="color: #bae6fd; font-size: 0.82rem; line-height: 1.45; word-break: break-all">GET /orders?limit=20&amp;cursor=eyJjcmVhdGVkX2F0IjogMTcw...</div>
<div class="sc-card-sub mt-2">Opaque cursor from previous page</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">SQL · indexed</div>
<div class="sc-mono mt-2" style="color: #c7d2fe; font-size: 0.78rem; line-height: 1.5">SELECT * FROM orders<br/>WHERE (created_at, id) &lt; (:cursor_time, :cursor_id)<br/>ORDER BY created_at DESC, id DESC<br/>LIMIT 20;</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.7rem 1rem; border-color: rgba(52,211,153,0.4); text-align: center">
<span style="color: #a7f3d0; font-weight: 700">Response includes </span>
<span class="sc-mono" style="color: #99f6e4">next_cursor</span>
<span style="color: #93a6bd"> · B-Tree seek, not OFFSET discard</span>
</div>

<!--
<div dir="rtl">

صفحه‌بندی Cursor به‌جای شمردن ردیف‌های ردشده، محل پایان صفحه‌ی قبل رو با یه Cursor روی کلید مرتب‌سازی یادش می‌مونه. کلاینت درخواست می‌ده با `limit=20` و همون `cursor` مات قبلی. سرور توی جواب `next_cursor` برمی‌گردونه تا صفحه‌ی بعد از همون نقطه ادامه پیدا کنه.

اجرای SQL شبیه شرط روی `(created_at, id)` با ORDER BY نزولی و LIMIT هست. با ایندکس B-Tree، رفتن به صفحه‌های عمیق نزدیک زمان ثابت می‌مونه. دیگه لازم نیست صد هزار ردیف رو اسکن کنید و دور بریزید. جابه‌جایی ردیف‌های بالای فهرست هم همون ناهنجاری تکراری Offset رو نمی‌سازه، چون مرز صفحه به مقدار کلید قفل شده، نه به شماره‌ی ردیف.

برای اسکرول بی‌نهایت، همگام‌سازی رویداد، و APIهایی شبیه Stripe یا GitHub، این الگو پایدارتر و مقیاس‌پذیرتره.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Pagination · Compare</div>

# Offset vs. Cursor: Trade-off Comparison

<div class="sc-lead">Choose for jump-to-page needs versus deep, live feeds.</div>

<table class="sc-table mt-2" style="font-size: 0.9rem">
<thead>
<tr><th>Concern</th><th>Offset</th><th>Cursor</th></tr>
</thead>
<tbody>
<tr><td>Jump to page N</td><td style="color: #34d399">Yes</td><td style="color: #f87171">No</td></tr>
<tr><td>Performance at depth</td><td style="color: #fde68a">O(N) degrading</td><td style="color: #34d399">O(1) with index</td></tr>
<tr><td>Live insertion stability</td><td style="color: #f87171">Shifts / duplicates</td><td style="color: #34d399">Stable</td></tr>
<tr><td>Ideal use case</td><td>Admin tables, fixed data</td><td>Infinite scroll, sync · Stripe / GitHub</td></tr>
</tbody>
</table>

<div class="sc-card sc-in mt-2" style="--d:.2s; padding: 0.65rem 1rem; border-color: rgba(244,193,74,0.4); text-align: center">
<span style="color: #fde68a; font-weight: 700">Make cursors opaque strings</span>
<span style="color: #93a6bd"> — preserve future implementation flexibility</span>
</div>

<!--
<div dir="rtl">

جمع‌بندی انتخاب: اگه پرش به صفحه‌ی N لازم باشه و داده نسبتاً ثابت باشه، Offset هنوز برای داشبورد ادمین مناسبه. اگه عمق صفحه زیاد باشه یا فید زنده داشته باشید، Cursor از نظر عملکرد نزدیک O(1) با ایندکس می‌مونه و در برابر درج هم‌زمان پایدارتره. همون الگویی که Stripe و GitHub هم برای فید و همگام‌سازی استفاده می‌کنن.

Cursor رو به‌صورت رشته‌ی مات برگردونید تا بعداً بتونید پیاده‌سازی داخلی رو عوض کنید، بدون اینکه قرارداد API بشکنه. کلاینت نباید مجبور باشه ساختار داخلی نشانگر رو بدونه.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">API Evolution</div>

# API Evolution: Breaking vs. Non-Breaking Changes

<div class="sc-lead">Default to additive changes. Break only when unavoidable.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.95rem 1.05rem">
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Non-breaking · Additive</div>
<div class="sc-list pros mt-3">
<div class="item">Add optional response fields</div>
<div class="item">Add optional query params</div>
<div class="item">Add new endpoints</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.18s; padding: 0.95rem 1.05rem">
<div class="sc-chip bad" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Breaking</div>
<div class="sc-list cons mt-3">
<div class="item">Rename or remove fields</div>
<div class="item">Change data types</div>
<div class="item">Alter status-code semantics</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

قانون طلایی تکامل API: تا جایی که ممکنه تغییر رو Additive نگه دارید. اضافه کردن فیلد اختیاری توی جواب، پارامتر Query اختیاری، یا Endpoint جدید معمولاً کلاینت‌های قدیمی رو نمی‌شکنه.

تغییر شکسته شامل عوض کردن اسم یا حذف فیلد، تغییر نوع داده، و عوض کردن معنای کد وضعیته. اینا کلاینت‌های موجود رو مجبور به هماهنگی فوری می‌کنن و رگرسیون می‌سازن.

پیش‌فرض مهندسی باید حفظ سازگاری باشه. شکستن قرارداد فقط وقتی موجهِ که راه افزودنی واقعاً وجود نداشته باشه، و برای نسخه‌ی جدید زمان‌بندی Deprecation مشخص کنید.

</div>
-->

---
layout: default
class: sc
section: Versioning
---

<div class="sc-kicker">Versioning</div>

# Versioning Mechanisms: URL Path vs. Headers

<div class="sc-lead">Explicit routing vs. clean URLs — both still mean parallel maintenance.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.95rem">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">URL path</div>
<div class="sc-mono mt-3" style="color: #99f6e4; font-size: 1.05rem">GET /v1/orders</div>
<div class="sc-mono mt-2" style="color: #99f6e4; font-size: 1.05rem">GET /v2/orders</div>
<div class="sc-card-sub mt-2">Explicit · simple gateway routing</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.95rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Request header</div>
<div class="sc-mono mt-3" style="color: #c7d2fe; font-size: 0.95rem">GET /orders</div>
<div class="sc-mono mt-2" style="color: #c7d2fe; font-size: 0.88rem">X-API-Version: 2026-10-27</div>
<div class="sc-card-sub mt-2">Clean URLs · Stripe-like date pinning</div>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.28s; padding: 0.7rem 1rem; text-align: center">
<div style="color: #fda4af; font-weight: 700">True cost: multiple backends / pipelines in parallel</div>
</div>

<!--
<div dir="rtl">

دو تا مکانیزم رایج نسخه‌بندی رو مقایسه کنید. نسخه‌ی مسیر مثل `GET /v1/orders` در برابر `/v2/orders` صریحه، توی دیباگ دیده می‌شه، و مسیریابی توی API Gateway ساده‌ست. نسخه‌ی هدر مثل `X-API-Version: 2026-10-27`، URL رو تمیز نگه می‌داره و برای پین کردن تاریخ در سطح حساب، شبیه Stripe، مناسبه.

هزینه‌ی واقعی هر دو یکیه. باید چند خط لوله‌ی بک‌اند و رفتار موازی رو نگه دارید و زمان‌بندی Deprecation بدید. انتخاب مکانیزم، بار نگهداری نسخه‌های هم‌زمان رو حذف نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Caching
---

<div class="sc-kicker">Caching · Cache-Control</div>

# HTTP Caching with Cache-Control

<div class="sc-lead">Public CDN cache for catalogs · private / no-cache for sensitive orders.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="140" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="100" y="130" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Client</text>
<text x="100" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">browser cache</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="180" :y1="135" :x2="250" :y2="135" color="#5eead4" :width="2.2" flow />
<rect x="270" y="80" width="170" height="110" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="355" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">CDN / Proxy</text>
<text x="355" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">shared cache</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="450" :y1="135" :x2="520" :y2="135" color="#a5b4fc" :width="2.2" flow />
<rect x="540" y="80" width="170" height="110" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="625" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Origin</text>
<text x="625" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">API server</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="210" width="400" height="50" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.4" />
<text x="240" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-family="var(--slidev-font-mono)">public, max-age=60 · catalogs</text>
<rect x="480" y="210" width="400" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="680" y="242" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-family="var(--slidev-font-mono)">private, no-cache · orders</text>
</g>
</svg>

<!--
<div dir="rtl">

HTTP Caching با هدر `Cache-Control` ترافیک دیتابیس رو کم می‌کنه. برای کاتالوگ محصول، `public, max-age=60` به CDN و پراکسی مشترک اجازه می‌ده جواب رو به اشتراک بذارن. برای داده‌ی حساس مشتری مثل سفارش‌ها، `private, no-cache` مناسب‌تره، تا فقط کش خصوصی کلاینت درگیر بشه و محتوای شخصی توی کش مشترک نمونه.

نقش واسطه‌ها رو جدا ببینید: مرورگر، CDN، و Gateway هر کدوم ممکنه تصمیم کش بگیرن. تنظیم درست هدر، بار Origin رو کم می‌کنه، بدون اینکه داده‌ی خصوصی لو بره.

</div>
-->

---
layout: default
class: sc
section: Caching
---

<div class="sc-kicker">Caching · ETag</div>

# Validation and Bandwidth Savings with ETags

<div class="sc-lead">Conditional GET returns <span class="sc-mono">304</span> with an empty body when nothing changed.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">1 · Initial GET</text>
<text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">/orders/123</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="250" :y1="65" :x2="320" :y2="65" color="#5eead4" :width="2" />
<rect x="330" y="20" width="280" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="470" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">200 OK</text>
<text x="470" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">ETag: "w/hash-v1"</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="40" y="140" width="260" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="170" y="170" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">2 · Revalidate</text>
<text x="170" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">If-None-Match: "w/hash-v1"</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="310" :y1="175" :x2="390" :y2="175" color="#34d399" :width="2" />
<rect x="400" y="140" width="480" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="640" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">3 · 304 Not Modified</text>
<text x="640" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Zero body payload · bandwidth saved</text>
</g>
</svg>

<!--
<div dir="rtl">

ETag نسخه‌ی محتوا رو خلاصه می‌کنه. توی درخواست اول، `GET /orders/123` با 200 OK و هدر `ETag: "w/hash-v1"` برمی‌گرده. کلاینت این مقدار رو نگه می‌داره تا بعداً فقط اعتبارسنجی کنه، نه دانلود کامل.

توی بازاعتبارسنجی، همون GET رو با `If-None-Match: "w/hash-v1"` می‌فرسته. سرور hash رو چک می‌کنه. اگه منبع عوض نشده باشه، 304 Not Modified می‌ده و بدنه‌ای نمی‌فرسته. نتیجه‌ش صرفه‌جویی پهنای باندِ، وقتی داده تغییر نکرده. به‌خصوص برای پولینگ دوره‌ای و کلاینت‌های موبایل که تکرار خوندن زیاد دارن، خیلی به درد می‌خوره.

</div>
-->

---
layout: default
class: sc
section: Concurrency
---

<div class="sc-kicker">Optimistic Concurrency</div>

# Preventing Lost Updates (Optimistic Concurrency)

<div class="sc-lead">Same stale <span class="sc-mono">If-Match</span> loses to a newer ETag — <span class="sc-mono">412 Precondition Failed</span>.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="130" y="53" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Agent A · ETag v1</text>
<rect x="690" y="20" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="790" y="53" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Agent B · ETag v1</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="130" :y1="85" :x2="130" :y2="120" color="#5eead4" :width="2" flow />
<rect x="40" y="125" width="280" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="180" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">PUT + If-Match: "v1"</text>
<text x="180" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Success → ETag "v2"</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="360" y="110" width="200" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="460" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Order #123</text>
<text x="460" y="178" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-family="var(--slidev-font-mono)">state: v2</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="790" :y1="85" :x2="790" :y2="120" color="#fb7185" :width="2" />
<rect x="600" y="125" width="290" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="745" y="155" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">PUT + If-Match: "v1"</text>
<text x="745" y="178" text-anchor="middle" fill="#fda4af" style="font-size: 12px">412 Precondition Failed</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="270" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Optimistic lock · no long-lived DB row lock required</text>
</g>
</svg>

<!--
<div dir="rtl">

به‌روزرسانی ازدست‌رفته وقتی رخ می‌ده که دو تا عامل هم‌زمان روی یه منبع بنویسن. فرض کنید Agent A و Agent B هر دو سفارش #123 رو با ETag برابر `"v1"` باز کردن.

A با `PUT /orders/123` و `If-Match: "v1"` موفق می‌شه و ETag می‌ره به `"v2"`. B هنوز `"v1"` رو می‌فرسته. سرور پیش‌شرط رو رد می‌کنه و 412 Precondition Failed برمی‌گردونه.

این همون Optimistic Concurrency سبکِ: بدون قفل طولانی سمت دیتابیس، با ETag و If-Match از بازنویسی کور جلوگیری می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Design Review</div>

# The Complete REST Architecture Checklist

<div class="sc-lead">Use this in system design and code review.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div style="color: #d5e0ee; font-size: 1.02rem">☐ Noun-based URLs &amp; shallow hierarchy</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.75rem 0.9rem">
<div style="color: #d5e0ee; font-size: 1.02rem">☐ Correct HTTP verbs &amp; idempotency awareness</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem">
<div style="color: #d5e0ee; font-size: 1.02rem">☐ Strict status codes &amp; RFC 9457 error shapes</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.9rem">
<div style="color: #d5e0ee; font-size: 1.02rem">☐ Standardized query params &amp; cursor pagination</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.75rem 0.9rem">
<div style="color: #d5e0ee; font-size: 1.02rem">☐ Additive versioning strategy</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.75rem 0.9rem; border-color: rgba(52,211,153,0.4)">
<div style="color: #a7f3d0; font-size: 1.02rem">☐ Cache-Control, ETags &amp; optimistic concurrency</div>
</div>
</div>

<!--
<div dir="rtl">

این چک‌لیست کل فصل رو برای مرور طراحی و Code Review جمع می‌کنه. URL مبتنی بر اسم و سلسله‌مراتب کم‌عمق. نگاشت درست متد HTTP و آگاهی از Idempotency. کد وضعیت سخت‌گیرانه و شکل خطای استاندارد مثل RFC 9457. پارامترهای Query یکدست و Cursor Pagination برای فیدها. استراتژی نسخه‌بندی افزودنی. و در آخر Cache-Control، ETag و همزمانی خوش‌بینانه.

قبل از انتشار یا توی بازبینی معماری، همین شش نقطه رو یکی‌یکی تیک بزنید. اگه یکی ضعیف باشه، پیش‌بینی‌پذیری API همون‌جا ترک برمی‌داره.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing</div>

# Summary: The Goal Is Predictability

<div class="sc-lead">Learn one endpoint — predict every other.</div>

<div class="sc-card sc-in mt-3" style="--d:.1s; padding: 1.1rem 1.25rem; border-color: rgba(94,234,212,0.4); text-align: center">
<div style="font-size: 1.25rem; line-height: 1.45; color: #eaf0f8; font-weight: 600">
A well-designed API is intuitive: once a developer learns one endpoint,<br/>
they can predict how every other endpoint behaves.
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.22s; padding: 0.95rem 1.15rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 1.15rem; color: #fde68a; font-weight: 700">
Does your API behave predictably when networks fail,<br/>
data scales, and concurrent clients write?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی این جلسه یه هدفه: پیش‌بینی‌پذیری. API خوب شهودیه. وقتی توسعه‌دهنده یه Endpoint رو یاد گرفت، رفتار بقیه رو حدس می‌زنه. از نام‌گذاری URL تا خطا، صفحه‌بندی و کش.

تجربه‌ی توسعه‌دهنده، تاب‌آوری در برابر قطع شبکه، مقیاس داده، و نوشتن همزمان کلاینت‌ها، همه به همون قرارداد پایدار برمی‌گردن. سؤال پایانی رو با خودتون ببرید: وقتی شبکه شکست می‌خوره، داده بزرگ می‌شه، و چند تا کلاینت هم‌زمان می‌نویسن، API شما هنوز قابل پیش‌بینی رفتار می‌کنه؟

اگه جواب روشن باشه، بنیاد REST رو درست گذاشتید.

</div>
-->
