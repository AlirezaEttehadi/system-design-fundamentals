---
theme: default
title: Cache Invalidation
info: |
  Cache Invalidation — System Design Fundamentals, Session 47.
  A Persian-narrated educational video covering why invalidation is hard,
  TTL vs explicit invalidation, delete vs update on write, ordering races,
  TTL as a safety net, fan-out invalidation, key versioning, event-driven
  invalidation, multi-layer caches, bounded staleness, testing, and metrics.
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
  ogTitle: Cache Invalidation
  ogDescription: Keeping cached data synchronized with the source of truth
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 47</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Cache<br><span style="color:#99f6e4">Invalidation</span></h1>
<div class="mt-3 text-base muted leading-snug">Keeping cached data synchronized with the source of truth</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Bounded Staleness</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Delete vs Update</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Race Conditions</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Event-Driven</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(244,193,74,0.45); color: #fde68a">Multi-Layer</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="160" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="120" y="88" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Database</text>
<text x="120" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">$90 · fresh</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="280" y="50" width="160" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="360" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Cache</text>
<text x="360" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">$100 · stale</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M200 95 H270" stroke="#93a6bd" stroke-width="2" stroke-dasharray="5 4" />
<text x="235" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">out of sync</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="80" y="190" width="320" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="220" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Invalidation restores alignment</text>
<text x="240" y="242" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">with the Source of Truth</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این اسلاید آغازین است. به نقل قول معروف فیل کارلتون اشاره کنید که دو چیز سخت در علوم کامپیوتر وجود دارد: کش نام‌گذاری و کش اینولیدیشن! توضیح دهید که کش کردن کار ساده‌ای است، اما چالشی‌ترین بخش معماری سیستم زمانی رخ می‌دهد که داده اصلی تغییر می‌کند و نسخه‌های کش باید با ⁨Source of Truth⁩ هماهنگ بمانند.

</div>
-->

---
layout: default
class: sc
section: Staleness
---

<div class="sc-kicker">The Core Problem</div>

# Staleness: Cache vs Source of Truth

<div class="sc-lead">Cache is only an <b>ephemeral copy</b>. The database is the Source of Truth — mutate the source and untouched cache goes stale.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="140" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Database</text>
<text x="140" y="94" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">New: $90</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M255 75 H310" stroke="#fb7185" stroke-width="2.2" />
<polygon points="310,70 322,75 310,80" fill="#fb7185" />
<text x="288" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">untouched</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="330" y="30" width="200" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="430" y="68" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Cache</text>
<text x="430" y="94" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">Stale: $100</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M545 75 H600" stroke="#7dd3fc" stroke-width="2.2" />
<polygon points="600,70 612,75 600,80" fill="#7dd3fc" />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="620" y="30" width="260" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="750" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">User sees $100</text>
<text x="750" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">outdated price / inventory</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div class="sc-card gold" style="padding: 0.55rem 0.7rem; text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">1 · Expire via TTL</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">2 · Delete the key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">lazy reload on next read</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem; text-align: center; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">3 · Update the key</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">write the new value</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مشکل پایه را با مثال قیمت کالا توضیح دهید: در دیتابیس قیمت از ۱۰۰ به ۹۰ دلار تغییر کرده، ولی کش هنوز ۱۰۰ را نگه داشته است. کاربر اگر از کش بخواند داده اشتباه می‌بیند. سه اقدام پایه‌ای را مرور کنید: انقضای مبتنی بر زمان (⁨TTL⁩)، پاک کردن کلید (⁨Delete⁩)، یا به‌روزرسانی کلید (⁨Update⁩).

</div>
-->

---
layout: default
class: sc
section: Why Hard
---

<div class="sc-kicker">Fundamentals</div>

# Why Is Invalidation Inherently Difficult?

<div class="sc-lead">Simple idea. Hard distributed systems reality.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div v-click class="sc-card bad sc-in" style="--d:.06s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Two separate operations</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">DB write and cache op cannot easily share a distributed transaction</div>
</div>
<div v-click class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Concurrency &amp; races</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Multiple concurrent readers and writers interleave operations</div>
</div>
<div v-click class="sc-card bad sc-in" style="--d:.1s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Many distributed copies</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Multiple app instances and cache nodes store overlapping data</div>
</div>
<div v-click class="sc-card bad sc-in" style="--d:.12s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Multiple caching layers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Browser → CDN → API Gateway → Local Memory → Redis</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

توضیح دهید چرا در ظاهر ساده اما در واقعیت به شدت پیچیده است: کش و دیتابیس دو سیستم مجزا هستند و نوشتن در آن‌ها تراکنش اتمیک واحد ندارد. ترافیک هم‌زمان می‌تواند ترتیب عملیات را به هم بریزد، و علاوه بر آن داده‌ها در چندین لایه و نود مختلف تکثیر شده‌اند.

</div>
-->

---
layout: default
class: sc
section: TTL
---

<div class="sc-kicker">Strategy 1 · Passive</div>

# TTL-Based Expiration

<div class="sc-lead">The simplest invalidation pattern — entries expire automatically after a fixed window.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title">Pattern</div>
<div class="sc-mono mt-3" style="font-size: 0.88rem; color:#99f6e4">cache.set(key, value, ttl=300)</div>
<div class="sc-card-sub mt-3" style="font-size: 0.8rem; line-height: 1.4">No need to track every DB mutation — data eventually expires on its own.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title">Trade-off</div>
<div class="sc-list mt-2" style="font-size: 0.8rem; gap: 0.4rem">
<div class="item"><span style="color:#a7f3d0; font-weight:700">Short TTL</span> — high freshness, lower hit ratio, higher DB load</div>
<div class="item"><span style="color:#fde68a; font-weight:700">Long TTL</span> — high hit ratio, lower DB load, longer staleness</div>
</div>
</div>
</div>

<div class="sc-card gold mt-3" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:600">Tip: add random jitter to prevent cache stampede / expiration waves</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی اول را که منفعل‌ترین روش است معرفی کنید: ⁨TTL⁩. خوبی آن سادگی است؛ نیاز به ردگیری تغییرات دیتابیس نداریم و داده در نهایت خودبه‌خود منقضی می‌شود. اما عیبش این است که پنجره‌ای از ناهمگونی (⁨Staleness window⁩) ایجاد می‌کند. به مفهوم ⁨Jitter⁩ در ⁨TTL⁩ اشاره کنید تا از هم‌زمانی انقضاها و هجوم به دیتابیس جلوگیری شود.

</div>
-->

---
layout: default
class: sc
section: Update vs Delete
---

<div class="sc-kicker">Strategy 2 · Explicit</div>

# Explicit Invalidation: Update vs. Delete

<div class="sc-lead">When source data mutates, should we <b>update</b> or <b>delete</b> the cache?</div>

<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 22%">Dimension</th>
<th style="width: 39%">Update Cache (<span class="sc-mono">SET</span>)</th>
<th style="width: 39%">Delete Cache (<span class="sc-mono">DEL</span>)</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Read performance</td>
<td style="color:#fde68a">Immediate hit (warm)</td>
<td>Cache miss on next read (cold)</td>
</tr>
<tr>
<td style="color:#93a6bd">Coordination cost</td>
<td style="color:#fda4af">High — both writes must succeed</td>
<td style="color:#a7f3d0">Lower — delete is idempotent</td>
</tr>
<tr>
<td style="color:#93a6bd">Concurrency risk</td>
<td style="color:#fda4af">High — writes can reorder</td>
<td style="color:#a7f3d0">Low — converge to empty</td>
</tr>
<tr>
<td style="color:#93a6bd">Recommended default</td>
<td>Specialized write-heavy needs</td>
<td style="color:#99f6e4; font-weight:700">Standard production default</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

اینجا یک دوراهی مهم طراحی سیستم است: آپدیت کنیم یا دیلیت؟ آپدیت کردن جذاب به نظر می‌رسد چون کش همیشه داغ می‌ماند، اما به شدت ریسک ⁨Race Condition⁩ دارد (مثلاً اگر نویسنده دوم زودتر از اولی کش را آپدیت کند، کش برای همیشه مقدار قدیمی می‌گیرد). دیلیت کردن بسیار امن‌تر است چون کش خالی می‌شود و خواندن بعدی خودش مقدار درست را می‌آورد.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Concurrency · Ordering</div>

# The Ordering Problem: Which Comes First?

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Option A · Dangerous</div>
<div class="sc-card-title mt-2" style="font-size: 0.92rem; color:#fda4af">Delete Cache → Then Update DB</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<text x="20" y="22" fill="#fda4af" style="font-size: 11px" font-weight="700">T1 Writer deletes cache</text>
<text x="20" y="48" fill="#bae6fd" style="font-size: 11px" font-weight="700">T2 Reader misses → loads old DB → fills cache</text>
<text x="20" y="74" fill="#fde68a" style="font-size: 11px" font-weight="700">T3 Writer commits new value to DB</text>
<rect x="20" y="95" width="360" height="40" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="200" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Result: stale cache forever</text>
</svg>
</div>
<div class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.58rem">Option B · Standard</div>
<div class="sc-card-title mt-2" style="font-size: 0.92rem; color:#a7f3d0">Update DB → Then Delete Cache</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<text x="20" y="22" fill="#fde68a" style="font-size: 11px" font-weight="700">T1 Writer commits new value to DB</text>
<text x="20" y="48" fill="#99f6e4" style="font-size: 11px" font-weight="700">T2 Writer deletes cache</text>
<text x="20" y="74" fill="#bae6fd" style="font-size: 11px" font-weight="700">Next read loads fresh data from DB</text>
<rect x="20" y="95" width="360" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="200" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Result: next miss is correct</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسئله ترتیب را با یک سناریوی ریس کاندیشن توضیح دهید: اگر اول کش را پاک کنیم و بعد دیتابیس را آپدیت کنیم، دقیقاً در فاصله بین این دو، یک ریدر وارد می‌شود، از دیتابیس مقدار قدیم را می‌خواند و داخل کش می‌گذارد! بنابراین قاعده طلایی این است: اول دیتابیس آپدیت می‌شود، سپس کش دیلیت می‌شود.

</div>
-->

---
layout: default
class: sc
section: Safety Net
---

<div class="sc-kicker">Failure Handling</div>

# What If the Cache Delete Fails?

<div class="sc-lead">Even the DB-first path can leave stale data if the delete never lands.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#fda4af">Happy path breaks</div>
<div class="sc-list cons mt-2" style="font-size: 0.82rem; gap: 0.35rem">
<div class="item"><span class="sc-mono">db.update(data)</span> → SUCCESS</div>
<div class="item"><span class="sc-mono">cache.delete(key)</span> → FAILS</div>
<div class="item">Network blip / Redis timeout</div>
</div>
<div class="sc-card bad mt-3" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Stale data indefinitely</div>
</div>
</div>
<div class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="color:#a7f3d0">TTL as a safety net</div>
<div class="sc-list mt-2" style="font-size: 0.82rem; gap: 0.35rem">
<div class="item">Explicit delete → near-instant freshness</div>
<div class="item">TTL bounds staleness if delete fails</div>
<div class="item">Also covers slow-reader race windows</div>
</div>
<div class="sc-card good mt-3" style="padding: 0.45rem 0.65rem; text-align: center">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Delete + TTL = production baseline</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

توضیح دهید که حتی اگر اول دیتابیس را آپدیت کنیم، ممکن است دستور ⁨delete⁩ کش به دلیل تایم‌اوت یا خطای شبکه فیل شود. چاره چیست؟ ترکیب دیلیت صریح با ⁨TTL⁩. در حالت عادی، دیلیت کش بلافاصله داده را پاک می‌کند؛ اگر دیلیت خطا بخورد، ⁨TTL⁩ مثل یک چتر نجات وارد عمل می‌شود و اجازه نمی‌دهد داده اشتباه تا ابد در کش بماند.

</div>
-->

---
layout: default
class: sc
section: Fan-Out
---

<div class="sc-kicker">Related &amp; Aggregated Data</div>

# The Fan-Out Invalidation Problem

<div class="sc-lead">A single entity change can touch many cached views.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Mutate</div>
<div class="sc-mono mt-2" style="font-size: 0.95rem; color:#fde68a">product:123</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.58rem">Affected keys</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.25rem">
<div class="item"><span class="sc-mono">product:123:details</span></div>
<div class="item"><span class="sc-mono">category:electronics:page:1</span></div>
<div class="item"><span class="sc-mono">search:results:laptops</span></div>
<div class="item"><span class="sc-mono">deals:discounted_products</span></div>
<div class="item"><span class="sc-mono">homepage:featured</span></div>
</div>
</div>
</div>

<div class="sc-card gold mt-3" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Centralize invalidation mappings near the write mutation logic</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Aggregated / derived caches dramatically increase complexity</div>
</div>
<!--
<div dir="rtl" lang="fa">

داده‌های مرتبط (⁨Related Data⁩) و تجمیعی را مطرح کنید: وقتی قیمت یک لپ‌تاپ تغییر می‌کند، فقط کلید اختصاصی آن نیست؛ صفحه جستجو، دسته‌بندی، لیست تخفیف‌ها و صفحه اول هم متأثر می‌شوند. اگر یکی از این کلیدها فراموش شود، سیستم داده ناسازگار نشان می‌دهد. بهترین پرکتیس این است که تابع متمرکزی برای ثبت تمام وابستگی‌های کش در کنار کد نوشتن داشته باشیم.

</div>
-->

---
layout: default
class: sc
section: Versioning
---

<div class="sc-kicker">Key Design</div>

# Invalidation via Key Versioning

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Pattern 1</div>
<div class="sc-card-title mt-2" style="color:#bae6fd">Schema / Global Versioning</div>
<div class="sc-mono mt-2" style="font-size: 0.82rem; color:#99f6e4">product:v1:123 → product:v2:123</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Change the key format. Old entries expire via TTL — no mass delete required.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.58rem">Pattern 2</div>
<div class="sc-card-title mt-2" style="color:#99f6e4">Per-Entity Generation</div>
<div class="sc-mono mt-2" style="font-size: 0.82rem; color:#fde68a">user:{id}:v{version}</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Write bumps version: <span class="sc-mono">v4 → v5</span></div>
<div class="item">Reads look for <span class="sc-mono">user:123:v5</span></div>
<div class="item">Miss loads fresh data automatically</div>
</div>
</div>
</div>

<div class="sc-card mt-3" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#d5e0ee">Trade-off: needs a version lookup — or embed version in JWT / token</div>
</div>
<!--
<div dir="rtl" lang="fa">

روش جذاب ⁨Versioning⁩ را توضیح دهید: به‌جای پاک کردن انبوه کلیدها، ورژن کلید را تغییر می‌دهیم. این کار برای تغییر ساختار سریالایزیشن یا رهایش نسخه جدید عالی است. در سطح انتیتی هم با افزایش شماره نسخه در دیتابیس، درخواست‌های بعدی خودکار به کلید نسخه جدید هدایت می‌شوند و نیازی به دیلیت هم‌زمان نیست.

</div>
-->

---
layout: default
class: sc
section: Event-Driven
---

<div class="sc-kicker">Distributed Systems</div>

# Event-Driven Invalidation

<div class="sc-lead">Decouple writers from many downstream caches.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="50" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Writer</text>
<text x="95" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">DB + publish</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M180 85 H240" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="240,80 252,85 240,90" fill="#f4c14a" />
<rect x="260" y="50" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="340" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Event Broker</text>
<text x="340" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Kafka / RabbitMQ</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M430 70 H500" stroke="#5eead4" stroke-width="2" />
<path d="M430 85 H500" stroke="#5eead4" stroke-width="2" />
<path d="M430 100 H500" stroke="#5eead4" stroke-width="2" />
<polygon points="500,65 512,70 500,75" fill="#5eead4" />
<polygon points="500,80 512,85 500,90" fill="#5eead4" />
<polygon points="500,95 512,100 500,105" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.22s">
<rect x="520" y="20" width="180" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="610" y="46" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Search · evict</text>
<rect x="520" y="72" width="180" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="610" y="98" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Catalog · evict</text>
<rect x="520" y="124" width="180" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="610" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Recs · evict</text>
</g>
<g class="sc-in" style="--d:.28s">
<text x="780" y="95" fill="#93a6bd" style="font-size: 12px" font-weight="600">ProductUpdated</text>
</g>
</svg>

<div class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Loose coupling — writer need not know every downstream cache consumer</div>
</div>
<!--
<div dir="rtl" lang="fa">

در سیستم‌های توزیع‌شده و میکروسرویس، یک سرویس نمی‌تواند تمام کش‌های سرویس‌های دیگر را دستی پاک کند. الگوی ⁨Event-Driven⁩ وارد عمل می‌شود: سرویس نویسنده بعد از کامیت، یک ⁨Event⁩ روی بروکر می‌فرستد و بقیه سرویس‌ها با گوش دادن به آن، کش‌های محلی خودشان را ⁨Invalidate⁩ می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Event Pitfalls
---

<div class="sc-kicker">Messaging Reality</div>

# Edge Cases in Event-Driven Invalidation

<div class="sc-grid-3 mt-3" style="gap: 0.55rem">
<div class="sc-card bad" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#fda4af">Lost events</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Broker partition or consumer crash</div>
<div class="sc-card good mt-3" style="padding: 0.4rem 0.55rem">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:600">Durable delivery + TTL safety nets</div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#fda4af">Duplicate events</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Same event delivered twice</div>
<div class="sc-card good mt-3" style="padding: 0.4rem 0.55rem">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:600">Idempotent handlers (<span class="sc-mono">DEL</span>)</div>
</div>
</div>
<div class="sc-card bad" style="padding: 0.7rem 0.8rem">
<div class="sc-card-title" style="color:#fda4af">Out-of-order</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Update v2 arrives before v1</div>
<div class="sc-card good mt-3" style="padding: 0.4rem 0.55rem">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:600">Emit DELETE, not SET — or use sequence versions</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

خطرات پیام‌رسانی توزیع‌شده را بررسی کنید: رویداد ممکن است گم شود، تکرار شود، یا جابه‌جا برسد. دیلیت کردن کلید یک عملیات ⁨Idempotent⁩ است (اگر کلیدی نباشد دوباره دیلیت شود مشکلی پیش نمی‌آید). همچنین تأکید کنید که در پیام‌ها بهتر است دستور «فلان کلید را دیلیت کن» فرستاده شود تا اینکه مقدار جدید را بفرستیم که مبادا به خاطر جابه‌جا رسیدن، مقدار قدیمی روی جدید بنشیند.

</div>
-->

---
layout: default
class: sc
section: Multi-Layer
---

<div class="sc-kicker">End-to-End Path</div>

# Invalidation Across Multiple Caching Layers

<div class="sc-lead" style="font-size: 0.88rem">Browser → CDN → Reverse Proxy → Local In-Memory → Redis → DB</div>

<table class="sc-table mt-2" style="font-size: 0.68rem">
<thead>
<tr>
<th style="width: 24%">Layer</th>
<th style="width: 42%">Primary technique</th>
<th style="width: 34%">Fallback / TTL</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">In-Process</td>
<td>Pub/Sub broadcast across pods</td>
<td>Very short TTL (5–30s)</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Shared (Redis)</td>
<td>Explicit delete on write</td>
<td>Medium TTL safety net</td>
</tr>
<tr>
<td style="color:#bae6fd; font-weight:700">CDN / Edge</td>
<td>Purge API / webhook or versioned URLs</td>
<td>Cache-Control max-age</td>
</tr>
<tr>
<td style="color:#fda4af; font-weight:700">Browser</td>
<td>Cache-Control / content hashing</td>
<td>Immutable or no-cache</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

معماری چندلایه را نشان دهید: اگر ⁨Redis⁩ را پاک کنید ولی پاسخ قبلی در ⁨CDN⁩ یا حافظه محلی یکی از کانتینرهای بک‌اند مانده باشد، کاربر باز هم داده قدیمی می‌بیند. بنابراین هر لایه استراتژی خودش را می‌خواهد: کش‌های حافظه داخلی نودها نیاز به ⁨Broadcast⁩ دارند، ⁨CDN⁩ نیاز به ⁨Purge API⁩ یا ⁨Hash⁩ دارد، و مرورگر با هدرهای ⁨HTTP⁩ کنترل می‌شود.

</div>
-->

---
layout: default
class: sc
section: In-Process
---

<div class="sc-kicker">Special Challenge</div>

# Syncing In-Process Caches Across Pods

<div class="sc-lead">Ultra-fast local memory (&lt;1ms) — but each pod has an isolated address space.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="25" width="220" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="150" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Pod A</text>
<text x="150" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">mutates · local cache fresh</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="350" y="25" width="220" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Pod B</text>
<text x="460" y="82" text-anchor="middle" fill="#fecaca" style="font-size: 12px">local memory still stale</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="660" y="25" width="220" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="770" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Pod C</text>
<text x="770" y="82" text-anchor="middle" fill="#fecaca" style="font-size: 12px">local memory still stale</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee"><span style="color:#99f6e4; font-weight:700">Pub/Sub bus</span> — Redis Pub/Sub or Kafka topic</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">Ultra-short TTL</span> — 5–15 seconds</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee"><span style="color:#bae6fd; font-weight:700">Scope tightly</span> — immutable / reference data</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چالش کش داخلی پادها را شفاف کنید: کش حافظه داخلی رم پادها فوق‌العاده سریع است، اما داده بین پادها به اشتراک گذاشته نمی‌شود. اگر پاد ۱ دیتابیس را آپدیت کند، پاد ۲ و ۳ خبر ندارند. راه حل: یا از کانال ⁨Pub/Sub⁩ برای فرستادن پیام اینولیدیشن به همه کانتینرها استفاده کنید، یا ⁨TTL⁩ کش داخلی را در حد چند ثانیه بگذارید.

</div>
-->

---
layout: default
class: sc
section: Bounded Staleness
---

<div class="sc-kicker">Business Perspective</div>

# Staleness Is a Business Decision

<div class="sc-lead">Not every dataset needs zero lag — match strategy to impact.</div>

<table class="sc-table mt-2" style="font-size: 0.66rem">
<thead>
<tr>
<th style="width: 28%">Tolerance</th>
<th style="width: 36%">Examples</th>
<th style="width: 36%">Strategy</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fda4af; font-weight:700">Zero</td>
<td>Balance, checkout auth, trades</td>
<td>Bypass cache · read Source of Truth</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Seconds</td>
<td>Inventory, pricing, permissions</td>
<td>DB write + immediate delete + short TTL</td>
</tr>
<tr>
<td style="color:#99f6e4; font-weight:700">Minutes</td>
<td>Profile, reviews, catalog text</td>
<td>TTL + event / targeted invalidation</td>
</tr>
<tr>
<td style="color:#bae6fd; font-weight:700">Hours / days</td>
<td>Recs, country lists, analytics</td>
<td>Long TTL / scheduled refresh</td>
</tr>
</tbody>
</table>

<div class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Strict transactions should read directly from the source of truth</div>
</div>
<!--
<div dir="rtl" lang="fa">

یک نکته کلیدی در طراحی سیستم این است که همه داده‌ها قرار نیست تازگی ۱۰۰٪ داشته باشند. مفهوم ⁨Bounded Staleness⁩ یعنی کسب‌وکار تعیین می‌کند تا چه اندازه کهنگی مجاز است. چک نهایی موجودی در لحظه پرداخت یا تغییر رمز عبور اصلاً نباید به کش وابسته باشند؛ اما برای لیست نظرات یا خلاصه عملکرد هفتگی، حتی چند دقیقه کهنگی هیچ خطری ندارد.

</div>
-->

---
layout: default
class: sc
section: Framework
---

<div class="sc-kicker">Decision Framework</div>

# Choosing the Right Strategy

<div class="sc-lead">Ask these five questions before designing invalidation.</div>

<div class="sc-list mt-2" style="font-size: 0.86rem; gap: 0.4rem">
<div class="item">What is the business impact if data is stale for <b>30 seconds</b>?</div>
<div class="item">How frequently does the underlying data change?</div>
<div class="item">How many derived / aggregated cache keys depend on this write?</div>
<div class="item">How many layers (Memory, Redis, CDN, Client) hold this copy?</div>
<div class="item">What happens if the invalidation command fails mid-flight?</div>
</div>

<div class="sc-card good mt-3" style="padding: 0.6rem 0.9rem; text-align: center">
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700">Targeted Delete on Write + TTL Safety Net</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">The safest, most common production baseline</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای انتخاب استراتژی این فریم‌ورک ۵ سؤالی را بررسی کنید. تأکید کنید که فرمول استاندارد در بیشتر سیستم‌های بزرگ «⁨Delete on Write⁩ به همراه ⁨TTL Safety Net⁩» است؛ این ترکیب سادگی و قابلیت اطمینان بالا را هم‌زمان تأمین می‌کند.

</div>
-->

---
layout: default
class: sc
section: Testing
---

<div class="sc-kicker">Failure Modes</div>

# Testing What Breaks Invalidation

<div class="sc-lead">Do not test only the happy path.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Delete fails after DB update</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Verify TTL eventually cleans up the key</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Concurrent writes race</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Two writers updating the same key</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Slow reader race</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Reader loads old DB row around the delete window</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Event delivery delays</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Event bus backlog delaying eviction</div>
</div>
<div class="sc-card bad" style="padding: 0.55rem 0.75rem; grid-column: 1 / -1">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Network partition</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Inability to reach Redis or CDN purge endpoint</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در محیط پروداکشن باید سناریوهای خرابی را تست کرد. چه اتفاقی می‌افتد اگر وسط تراکنش اتصال به ردیس قطع شود؟ چه می‌شود اگر دو نویسنده هم‌زمان یک رکورد را آپدیت کنند؟ طراحی سیستم باید در این سناریوها خودبه‌خود بازیابی شود و داده فاسد دائمی تولید نکند.

</div>
-->

---
layout: default
class: sc
section: Monitoring
---

<div class="sc-kicker">Observability</div>

# Monitoring Cache Health & Freshness

<div class="sc-lead">Hit ratio alone can hide a cache full of wrong answers.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Invalidation failure rate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Track failed <span class="sc-mono">DEL</span> commands</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Invalidation lag</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Latency from DB commit to eviction</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">Staleness audit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Background worker sampling DB vs cache</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color:#fda4af; font-weight:700">TTL expiration spikes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Detect synchronized expiration waves</div>
</div>
</div>

<div class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:600">Alert: delete failure &gt; 0.1% or invalidation lag above threshold</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Also watch downstream consumer offset lag on invalidation topics</div>
</div>
<!--
<div dir="rtl" lang="fa">

فقط نرخ ⁨Hit⁩ را مانیتور نکنید! یک کش که داده‌های اشتباه می‌دهد هم ممکن است ۹۹٪ هیت ریت داشته باشد. متریک‌های حیاتی: نرخ شکست دستورات دیلیت، تأخیر زمانی بین آپدیت دیتابیس تا خالی شدن کش، و ممیزی تصادفی داده کش در برابر دیتابیس.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways</div>

# Mastering Cache Invalidation

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Align cached copies with the <span style="color:#fde68a; font-weight:700">Source of Truth</span></div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Prefer <span style="color:#99f6e4; font-weight:700">Delete on Write</span> over Update on Write</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Always <span style="color:#a7f3d0; font-weight:700">Update DB first</span>, then invalidate cache</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Back every explicit delete with a <span style="color:#fde68a; font-weight:700">TTL safety net</span></div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Centralize <span style="color:#bae6fd; font-weight:700">fan-out</span> mappings for aggregated data</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Use <span style="color:#99f6e4; font-weight:700">key versioning</span> to avoid mass purges</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Coherent policies across Memory, Redis, and CDN</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.8rem; color:#d5e0ee">Match complexity to <span style="color:#fda4af; font-weight:700">business staleness tolerance</span></div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

اسلاید جمع‌بندی نهایی. تمام اصول کلیدی را در چند گزاره شفاف مرور کنید: برتری دیلیت بر آپدیت، اول دیتابیس بعد کش، لزوم چتر نجات ⁨TTL⁩، متمرکزسازی نگاشت وابستگی‌ها، و در نظر گرفتن لایه‌های مختلف از کلاینت تا دیتابیس.

</div>
-->
