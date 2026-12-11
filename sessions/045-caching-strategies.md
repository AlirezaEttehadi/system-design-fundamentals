---
theme: default
title: Caching Strategies
info: |
  Caching Strategies — System Design Fundamentals, Session 45.
  A Persian-narrated educational video covering how applications, caches, and
  databases interact: Cache-Aside, Read-Through, Write-Through, Write-Behind,
  and Write-Around; read-miss vs write decisions; invalidation races; durability
  trade-offs; combining strategies; and workload-based selection.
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
duration: 12min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Caching Strategies
  ogDescription: How apps, caches, and databases interact on reads and writes
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 45</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Caching<br><span style="color:#99f6e4">Strategies</span></h1>
<div class="mt-3 text-base muted leading-snug">Once you have a cache — how should it interact with the application and the database?</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Read miss</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Write path</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">App · Cache · DB</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="100" width="120" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="80" y="136" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">App</text>
<text x="80" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">application</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="150" :y1="140" :x2="200" :y2="140" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="200" :y1="140" :x2="150" :y2="140" color="#5eead4" :width="2.2" dashed />
<rect x="220" y="90" width="120" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="280" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Cache</text>
<text x="280" y="154" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">fast copies</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="350" :y1="140" :x2="395" :y2="140" color="#f4c14a" :width="2.2" flow />
<rect x="415" y="100" width="50" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="440" y="136" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">DB</text>
<text x="440" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">source</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="230" width="400" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="260" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Strategies define how these three talk</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام. به جلسه‌ی چهل‌وپنجم از System Design Foundations خوش اومدید. جلسه‌ی قبل دیدیم Cache چیه. حالا سؤال عملی‌تر اینه. وقتی سیستم یه Cache داره، برنامه، Cache و دیتابیس چطور باید با هم حرف بزنن؟

روی اسلاید سه تا بازیگر رو می‌بینید. اپلیکیشن، Cache، و دیتابیس. استراتژی‌های Caching دقیقاً همین رابطه‌ها رو تعریف می‌کنن. روی Miss کی داده رو از دیتابیس میاره، و روی نوشتن ترتیب به‌روزرسانی‌ها چیه.

تو این حدود دوازده دقیقه پنج تا استراتژی رایج رو می‌بینیم، فرق تصمیم‌های خوندن و نوشتن رو جدا می‌کنیم، و نشون می‌دیم چطور می‌شه ترکیبشون کرد. قرار نیست یکی رو بهترین مطلق بدونیم.

</div>
-->

---
layout: default
class: sc
section: Design Choices
---

<div class="sc-kicker">Design Choices</div>

# Why Strategies Differ

<div class="sc-lead">Two decisions drive the design — and the answer depends on performance, consistency, simplicity, and durability.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.62rem; padding: 0.05rem 0.4rem">On a read miss</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Who loads from the DB?</div>
<div class="sc-list mt-2" style="font-size: 0.82rem; gap: 0.35rem">
<div class="item">Application fetches and fills the cache</div>
<div class="item">Cache layer loads from the database</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.62rem; padding: 0.05rem 0.4rem">On a write</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">In what order do we update?</div>
<div class="sc-list mt-2" style="font-size: 0.82rem; gap: 0.35rem">
<div class="item">Database first</div>
<div class="item">Cache and database together</div>
<div class="item">Cache first, database later</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.24s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color: #d5e0ee">Trade-offs span <span style="color:#99f6e4">read/write performance</span> · <span style="color:#fde68a">consistency</span> · <span style="color:#bae6fd">simplicity</span> · <span style="color:#fda4af">durability</span></div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی‌ها از هم فرق می‌کنن چون دو تا تصمیم طراحی اصلی داریم. اول، روی Read Miss. خودِ اپلیکیشن از دیتابیس می‌خونه و Cache رو پر می‌کنه، یا لایه‌ی Cache این کار رو انجام می‌ده؟

دوم، روی نوشتن. دیتابیس اول به‌روز بشه، Cache و دیتابیس با هم، یا اول Cache و بعداً دیتابیس؟ انتخاب به عملکرد خوندن و نوشتن، سازگاری، سادگی پیاده‌سازی، و دوام داده بستگی داره. یه جواب واحد برای همه‌ی سیستم‌ها نداریم.

</div>
-->

---
layout: default
class: sc
section: Overview
---

<div class="sc-kicker">Overview · Five Names</div>

# Five Strategies, Two Kinds of Decisions

<div class="sc-lead">Read-miss behavior and write behavior are separate choices — strategies can be combined.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.6rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.6rem">Read-miss behavior</div>
<div v-click class="mt-2" style="font-size: 0.95rem; color: #99f6e4; font-weight: 700">Cache-Aside</div>
<div v-click class="mt-1" style="font-size: 0.95rem; color: #99f6e4; font-weight: 700">Read-Through</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Who loads data when the cache misses?</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.6rem">Write behavior</div>
<div v-click class="mt-2" style="font-size: 0.95rem; color: #fde68a; font-weight: 700">Write-Through</div>
<div v-click class="mt-1" style="font-size: 0.95rem; color: #fde68a; font-weight: 700">Write-Behind</div>
<div v-click class="mt-1" style="font-size: 0.95rem; color: #fde68a; font-weight: 700">Write-Around</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">What happens when data changes?</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.14s; padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color: #a7f3d0; font-weight: 600">Not five mutually exclusive options — pick a read path and a write path</div>
</div>
<!--
<div dir="rtl" lang="fa">

پنج تا اسم رایج رو می‌شنوید. Cache-Aside، Read-Through، Write-Through، Write-Behind، و Write-Around. مهمه که تو دو تا گروه ببینید‌شون.

گروه اول رفتار روی Read Miss ـه. Cache-Aside و Read-Through. گروه دوم رفتار نوشتنه. Write-Through، Write-Behind، و Write-Around. این پنج تا اسم، پنج تا انتخاب ناسازگار نیستن. معمولاً یه مسیر خوندن رو با یه مسیر نوشتن ترکیب می‌کنید. خودِ Read-Through استراتژی نوشتن نیست.

</div>
-->

---
layout: default
class: sc
section: Cache-Aside
---

<div class="sc-kicker">Cache-Aside · Read Flow</div>

# Cache-Aside: Application Manages Reads

<div class="sc-lead">Hit returns immediately. On a miss, the <b>application</b> loads from the DB, fills the cache, then returns.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="90" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="95" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<text x="95" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">owns logic</text>
<rect x="280" y="90" width="130" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="345" y="122" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="345" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">lookup</text>
<rect x="700" y="90" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="765" y="122" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DB</text>
<text x="765" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">source</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="170" :y1="115" :x2="270" :y2="115" color="#34d399" :width="2" flow />
<text x="220" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">1 · get</text>
<ScArrow :x1="270" :y1="135" :x2="170" :y2="135" color="#34d399" :width="2" dashed />
<text x="220" y="158" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">HIT → return</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :points="[[160,175],[160,220],[700,220],[700,160]]" color="#fb7185" :width="2" flow />
<text x="430" y="242" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">MISS · 2 app → DB · 3 fill cache · 4 return</text>
<ScArrow :x1="410" :y1="90" :x2="410" :y2="55" color="#5eead4" :width="1.8" dashed />
<text x="480" y="52" fill="#99f6e4" style="font-size: 11px" font-weight="700">3 · populate (lazy)</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو Cache-Aside خودِ اپلیکیشن Lookup و پر کردن Cache رو دستش می‌گیره. روی Hit مقدار بلافاصله از Cache برمی‌گرده. روی Miss اپلیکیشن از دیتابیس می‌خونه، مقدار رو تو Cache می‌ذاره، و بعد به فراخواننده برمی‌گردونه.

داده به‌صورت Lazy بارگذاری می‌شه، و فقط وقتی درخواست بشه. لایه‌ی Cache خودش از دیتابیس نمی‌خونه. منطق Miss داخل کد برنامه‌ست.

</div>
-->

---
layout: default
class: sc
section: Cache-Aside
---

<div class="sc-kicker">Cache-Aside · Writes</div>

# Write Path: Prefer Invalidation

<div class="sc-lead">Common pattern: update the database, then <b>delete</b> the cache entry. The next read misses and repopulates.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.58rem">Preferred</div>
<div style="font-size: 0.88rem; color: #a7f3d0; font-weight: 700; margin-top: 0.35rem">DB update → delete cache key</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-1">
<rect x="10" y="20" width="70" height="40" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="45" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">App</text>
<ScArrow :x1="90" :y1="40" :x2="130" :y2="40" color="#f4c14a" :width="1.8" flow />
<rect x="145" y="20" width="70" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="180" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">DB</text>
<ScArrow :x1="225" :y1="40" :x2="265" :y2="40" color="#fb7185" :width="1.8" />
<rect x="280" y="20" width="70" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="315" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">DEL</text>
</svg>
</div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Race risk</div>
<div style="font-size: 0.88rem; color: #fecaca; font-weight: 700; margin-top: 0.35rem">Update DB + update cache copies</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Concurrent writers can finish in different orders and leave an <b>older</b> value in the cache.</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.12s; padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color: #fde68a; font-weight: 600">Invalidation avoids this race in <span style="color:#a7f3d0">most</span> cases — not all</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر نوشتن رایج تو Cache-Aside اینه. اول دیتابیس رو به‌روز کنید، بعد ورودی متناظر رو از Cache حذف کنید. خوندن بعدی Miss می‌شه و Cache دوباره با مقدار تازه پر می‌شه.

اگه به‌جای حذف، هم دیتابیس و هم کپی‌های Cache رو مستقیم به‌روز کنید، نویسنده‌های همزمان ممکنه با ترتیب‌های مختلف تموم بشن و Cache روی مقدار قدیمی‌تر بمونه. باطل‌سازی تو بیشتر حالت‌ها جلوی این مسابقه رو می‌گیره، ولی همه‌ی حالت‌ها رو پوشش نمی‌ده.

</div>
-->

---
layout: default
class: sc
section: Cache-Aside
---

<div class="sc-kicker">Cache-Aside · Trade-offs</div>

# Cache-Aside: Trade-Offs and Use

<div class="sc-lead">Lazy population, optional cache, general-purpose stores — with application-owned complexity.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.6rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">Advantages</div>
<div class="sc-list pros mt-2" style="font-size: 0.76rem; gap: 0.3rem">
<div class="item">Only requested data is cached</div>
<div class="item">Cache optional — reads fall back to DB if it fails</div>
<div class="item">Works with general KV stores &amp; varied TTLs</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Trade-offs</div>
<div class="sc-list cons mt-2" style="font-size: 0.76rem; gap: 0.3rem">
<div class="item">First read is slower (cold miss)</div>
<div class="item">Stale data if invalidation is delayed or fails</div>
<div class="item">Application code owns cache logic</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Best fit</div>
<div class="sc-list mt-2" style="font-size: 0.76rem; gap: 0.3rem">
<div class="item">Read-heavy product catalogs</div>
<div class="item">User profiles</div>
<div class="item">Configuration</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مزیت‌های Cache-Aside. فقط داده‌ای Cache می‌شه که درخواست شده. Cache می‌تونه اختیاری باشه و اگه خراب بشه خوندن برمی‌گرده به دیتابیس. با فروشگاه‌های کلید-مقدار عمومی و TTLهای مختلف کار می‌کنه.

مبادله‌ها. اولین خوندن کندتره. اگه باطل‌سازی دیر بشه یا شکست بخوره، داده‌ی کهنه ممکنه بمونه. و منطق Cache مال کد برنامه‌ست. مناسب بارهای خواندنی مثل کاتالوگ محصول، پروفایل کاربر، و پیکربندی.

</div>
-->

---
layout: default
class: sc
section: Read-Through
---

<div class="sc-kicker">Read-Through · Read Flow</div>

# Read-Through: The Cache Loads on a Miss

<div class="sc-lead">The application asks the cache once. On a miss, the <b>cache layer</b> loads from the DB — often via a registered loader.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="95" width="140" height="75" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="128" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<text x="110" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">one call</text>
<rect x="360" y="80" width="160" height="105" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="440" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="440" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">+ loader</text>
<text x="440" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">handles miss</text>
<rect x="720" y="95" width="140" height="75" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DB</text>
<text x="790" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">source</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="190" :y1="125" :x2="350" :y2="125" color="#34d399" :width="2.2" flow />
<text x="270" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">get(key)</text>
<ScArrow :x1="350" :y1="145" :x2="190" :y2="145" color="#34d399" :width="2" dashed />
<text x="270" y="172" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">HIT → value</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="530" :y1="125" :x2="710" :y2="125" color="#fb7185" :width="2.2" />
<ScArrow :x1="710" :y1="145" :x2="530" :y2="145" color="#5eead4" :width="2" dashed />
<text x="620" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">MISS · load</text>
<text x="620" y="172" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">store + return</text>
<rect x="200" y="210" width="520" height="42" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="237" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">App does not implement miss logic directly</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو Read-Through اپلیکیشن فقط از Cache مقدار می‌خواد. روی Hit همون‌جا برمی‌گرده. روی Miss خودِ لایه‌ی Cache از دیتابیس می‌خونه، ذخیره می‌کنه، و برمی‌گردونه. معمولاً از طریق یه Loader ثبت‌شده.

اپلیکیشن منطق Miss رو مستقیم پیاده نمی‌کنه. بارگذاری پشت لایه‌ی Cache پنهونه. این یه استراتژی خوندنه، نه نوشتن.

</div>
-->

---
layout: default
class: sc
section: Read-Through
---

<div class="sc-kicker">Compare · Read Paths</div>

# Cache-Aside vs. Read-Through

<div class="sc-lead">Same goal on a miss — different owner of the loading logic.</div>

<table class="sc-table mt-1" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 22%">Aspect</th>
<th style="width: 39%">Cache-Aside</th>
<th style="width: 39%">Read-Through</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Who handles miss</td>
<td style="color:#bae6fd; font-weight:600">Application</td>
<td style="color:#99f6e4; font-weight:600">Cache layer</td>
</tr>
<tr>
<td style="color:#93a6bd">App code</td>
<td>Cache + database calls</td>
<td>One call to the cache</td>
</tr>
<tr>
<td style="color:#93a6bd">Requirements</td>
<td>General key-value store</td>
<td>Cache/library that can load from source</td>
</tr>
<tr>
<td style="color:#93a6bd">Loader failure</td>
<td>Not applicable</td>
<td class="out">Reads through the cache fail too</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color: #d5e0ee"><span style="color:#99f6e4; font-weight:700">Caffeine</span> and similar local libraries support Read-Through directly</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color: #d5e0ee"><span style="color:#fde68a; font-weight:700">Redis</span>-style stores commonly use Cache-Aside</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-1" style="--d:.12s; padding: 0.4rem 0.75rem; text-align: center">
<div style="font-size: 0.8rem; color: #a7f3d0; font-weight: 600">Read-Through fits when many services share one read-loading path</div>
</div>
<!--
<div dir="rtl" lang="fa">

یه مقایسه‌ی کوتاه. تو Cache-Aside اپلیکیشن Miss رو مدیریت می‌کنه و هم به Cache زنگ می‌زنه هم به دیتابیس. با فروشگاه کلید-مقدار عمومی مثل Redis رایجه. تو Read-Through یه تماس به Cache کافیه، ولی به کتابخانه یا Cacheای نیاز دارید که بتونه از منبع بارگذاری کنه. مثل Caffeine. اگه Loader خراب بشه، خوندن از مسیر Cache هم شکست می‌خوره. Read-Through وقتی مناسبه که چند تا سرویس از یه مسیر بارگذاری مشترک سود ببرن.

</div>
-->

---
layout: default
class: sc
section: Write-Through
---

<div class="sc-kicker">Write-Through · Sync Write</div>

# Write-Through: Synchronous Write

<div class="sc-lead">App writes to the cache; the cache <b>synchronously</b> writes the database. Success only after the DB update succeeds.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="140" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<text x="110" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">write</text>
<rect x="360" y="30" width="160" height="84" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="440" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="440" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">holds + forwards</text>
<rect x="720" y="40" width="140" height="64" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DB</text>
<text x="790" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">durable store</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="190" :y1="65" :x2="350" :y2="65" color="#f4c14a" :width="2.2" flow />
<text x="270" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">1 · write</text>
<ScArrow :x1="530" :y1="65" :x2="710" :y2="65" color="#f4c14a" :width="2.2" flow />
<text x="620" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">2 · sync DB</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :points="[[790,114],[790,145],[110,145],[110,104]]" color="#34d399" :width="2" dashed />
<text x="450" y="138" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">3 · ACK only after DB success</text>
<rect x="160" y="175" width="600" height="42" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="460" y="202" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="600">Following read can find the updated value in cache</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو Write-Through اپلیکیشن به Cache می‌نویسه و Cache هم‌زمان به دیتابیس می‌نویسه. نوشتن فقط وقتی موفقه که به‌روزرسانی دیتابیس موفق شده باشه. وقتی همه‌ی نویسنده‌ها از همین مسیر استفاده کنن، Cache و دیتابیس نزدیک هم می‌مونن و خوندن بعدی می‌تونه مقدار تازه‌شده رو تو Cache پیدا کنه.

</div>
-->

---
layout: default
class: sc
section: Write-Through
---

<div class="sc-kicker">Write-Through · Trade-offs</div>

# Write-Through: Trade-Offs and Use

<div class="sc-lead">Does not normally make writes faster — useful when recent writes are read again soon.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Cost</div>
<div class="sc-list mt-2" style="font-size: 0.8rem; gap: 0.28rem">
<div class="item">Every write still reaches the database</div>
<div class="item">Extra cache operation can add overhead</div>
<div class="item">All writers must use the same cache path</div>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.58rem">Good when</div>
<div class="sc-list pros mt-2" style="font-size: 0.8rem; gap: 0.28rem">
<div class="item">Updated profile needed by another page soon</div>
<div class="item">Read-after-write from cache matters</div>
</div>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.14s; padding: 0.55rem 0.85rem">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 700">Cache pollution</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem; line-height: 1.35">Values written once and rarely read occupy space and push out useful entries. A <span class="sc-mono">TTL</span> limits how long they stay — it does not prevent the initial population.</div>
</div>

<div v-click class="sc-card sc-in mt-1" style="--d:.12s; padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.82rem; color: #fda4af; font-weight: 600">Direct DB writes bypass the cache → stale entries</div>
</div>
<!--
<div dir="rtl" lang="fa">

Write-Through معمولاً نوشتن رو سریع‌تر نمی‌کنه، چون هر نوشتن هنوز به دیتابیس می‌رسه و عملیات اضافه روی Cache ممکنه سربار بیاره. وقتی داده‌ی تازه نوشته‌شده به‌زودی دوباره خونده می‌شه، مثل پروفایل به‌روزشده تو صفحه‌ی بعد، به درد می‌خوره.

آلودگی Cache رو هم در نظر بگیرید. مقادیری که یه بار نوشته می‌شن و کم خونده می‌شن فضا می‌گیرن و ورودی‌های مفید رو بیرون می‌کنن. TTL مدت موندن رو محدود می‌کنه، ولی جلوی پر شدن اولیه‌شون رو نمی‌گیره. همه‌ی نویسنده‌ها باید از همین مسیر Cache برن. نوشتن مستقیم به دیتابیس می‌تونه Cache رو کهنه بذاره.

</div>
-->

---
layout: default
class: sc
section: Write-Behind
---

<div class="sc-kicker">Write-Behind · Async Persist</div>

# Write-Behind: Acknowledge First, Persist Later

<div class="sc-lead">Cache acknowledges immediately; database flush happens asynchronously — often batched.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="70" width="140" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="102" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<text x="110" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">write</text>
<rect x="360" y="55" width="160" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="440" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache</text>
<text x="440" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">ACK now</text>
<rect x="720" y="70" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="790" y="102" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DB</text>
<text x="790" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">later</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="190" :y1="95" :x2="350" :y2="95" color="#5eead4" :width="2.2" flow />
<ScArrow :x1="350" :y1="115" :x2="190" :y2="115" color="#34d399" :width="2" dashed />
<text x="270" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">1 · write</text>
<text x="270" y="142" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">2 · ACK</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="530" :y1="105" :x2="710" :y2="105" color="#f4c14a" :width="2.2" dashed />
<text x="620" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">3 · async flush</text>
<rect x="120" y="190" width="680" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="220" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Example: 1,000 page-view updates / sec</text>
<text x="460" y="242" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ one batched DB write every few seconds</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو Write-Behind اپلیکیشن به Cache می‌نویسه، تأیید می‌گیره، و Cache بعداً داده رو به‌صورت ناهم‌زمان به دیتابیس می‌فرسته. مثال منبع: شمارنده‌ی بازدید صفحه که هزار بار در ثانیه عوض می‌شه ممکنه هر چند ثانیه یه بار، به‌صورت دسته‌ای، به دیتابیس نوشته بشه. سود بالقوه: پاسخ نوشتن سریع‌تر، و کم شدن بار دیتابیس با دسته‌بندی.

</div>
-->

---
layout: default
class: sc
section: Write-Behind
---

<div class="sc-kicker">Write-Behind · Risks</div>

# Durability and Consistency Costs

<div class="sc-lead">ACK can precede durable DB persistence — mitigations narrow the risk window; they do not erase it for free.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Failure case</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.35">Cache ACKs, then fails before flush — a write held only in volatile memory may be lost.</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Mitigations</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.35">Replication · persistent logs · durable queues — narrow the window, not a free guarantee.</div>
</div>
</div>

<div class="sc-card sc-in mt-1" style="--d:.1s; padding: 0.45rem 0.75rem">
<div style="font-size: 0.78rem; color: #d5e0ee"><span class="sc-mono" style="color:#99f6e4">Redis AOF</span>: <span class="sc-mono">everysec</span> ≈ up to ~1s of writes may still be lost · <span class="sc-mono">always</span> safer but much slower</div>
</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.7rem">
<div style="font-size: 0.76rem; color: #d5e0ee">Also: ordering · retries · duplicate writes · readers hitting DB directly may see older data until flush</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.35)">
<div style="font-size: 0.74rem; color: #99f6e4; font-weight: 700">Fit: counters · analytics · event aggregation</div>
<div style="font-size: 0.72rem; color: #fda4af; margin-top: 0.25rem">Not for payments · audit logs · orders</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

هزینه‌ی دوام و سازگاری رو جدی بگیرید. اگه Cache نوشتن رو تأیید کنه و قبل از رسیدن به دیتابیس خراب بشه، مقداری که فقط تو حافظه‌ی فرّار بوده ممکنه از دست بره. تکثیر، لاگ پایدار، و صف‌های بادوام پنجره‌ی ریسک رو کوچیک می‌کنن، ولی مجانی حذفش نمی‌کنن.

مثال Redis AOF. با everysec هنوز حدود یه ثانیه نوشتن ممکنه از دست بره. always امن‌تره ولی خیلی کندتره و سود Write-Behind رو کم می‌کنه. ترتیب، Retry، نوشتن تکراری، و تأخیر سازگاری هم مهمن. گزارش‌ها یا سرویس دیگه‌ای که مستقیم از دیتابیس می‌خونه ممکنه تا زمان Flush داده‌ی قدیمی ببینه. مناسب توان نوشتن بالا با تأخیر قابل قبول، مثل شمارنده‌ها و تجمیع رویداد. نامناسب برای پرداخت، لاگ حسابرسی، سفارش، یا هر جایی که از دست رفتن به‌روزرسانی تأییدشده قابل قبول نیست.

</div>
-->

---
layout: default
class: sc
section: Write-Around
---

<div class="sc-kicker">Write-Around · Skip Cache</div>

# Write-Around: Skip the Cache on Writes

<div class="sc-lead">Writes go straight to the database. A later read misses, fetches from the DB, and can populate the cache — usually via Cache-Aside.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="130" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="105" y="76" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<rect x="360" y="40" width="130" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-dasharray="5 4" />
<text x="425" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Cache</text>
<text x="425" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">skipped</text>
<rect x="700" y="40" width="130" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="765" y="76" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">DB</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="175" :y1="60" :x2="350" :y2="60" color="#2a3f5c" :width="1.6" dashed />
<ScArrow :x1="490" :y1="60" :x2="690" :y2="60" color="#2a3f5c" :width="1.6" dashed />
<ScArrow :points="[[175,70],[175,130],[700,130],[700,100]]" color="#f4c14a" :width="2.2" flow />
<text x="430" y="155" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">WRITE · direct to DB · no cache populate</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="105" :y1="110" :x2="105" :y2="180" color="#7dd3fc" :width="1.8" flow />
<ScArrow :x1="105" :y1="180" :x2="360" :y2="180" color="#7dd3fc" :width="1.8" flow />
<ScArrow :x1="490" :y1="180" :x2="700" :y2="180" color="#fb7185" :width="1.8" />
<ScArrow :x1="700" :y1="200" :x2="490" :y2="200" color="#5eead4" :width="1.8" dashed />
<text x="400" y="220" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">LATER READ · miss → DB → populate cache</text>
<rect x="200" y="235" width="520" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="256" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Avoids filling cache merely because data was written</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تو Write-Around نوشتن‌ها مستقیم به دیتابیس می‌رن و Cache رو پر نمی‌کنن. خوندن بعدی Miss می‌شه، از دیتابیس میاره، و معمولاً با Cache-Aside، Cache رو پر می‌کنه. ایده اینه که Cache فقط به‌خاطر نوشته شدن داده پر نشه. مخصوصاً وقتی ممکنه اون داده هیچ‌وقت خونده نشه.

</div>
-->

---
layout: default
class: sc
section: Write-Around
---

<div class="sc-kicker">Write-Around · Trade-offs</div>

# Write-Around: Trade-Offs and Use

<div class="sc-lead">Protect cache from write-heavy, rarely-read data — accept a miss on immediate read-after-write.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.58rem">Good fit</div>
<div class="sc-list pros mt-2" style="font-size: 0.8rem; gap: 0.28rem">
<div class="item">Bulk imports</div>
<div class="item">Event ingestion</div>
<div class="item">Append-only logs</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Trade-off</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">A read right after a write misses and must reach the database.</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.14s; padding: 0.55rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color: #fde68a; font-weight: 700">Stale key hazard</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem; line-height: 1.35">If a previously cached key is updated, the old entry becomes stale — usually pair Write-Around with <b>deleting</b> that cache entry on write.</div>
</div>

<div v-click class="sc-card sc-in mt-1" style="--d:.12s; padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color: #d5e0ee"><span style="color:#99f6e4; font-weight:700">Write-Through</span>: populate on write when a read is expected · <span style="color:#fde68a; font-weight:700">Write-Around</span>: wait for a later read</div>
</div>
<!--
<div dir="rtl" lang="fa">

Write-Around برای بارهای نوشتنی مناسبه که بخش زیادی از داده‌ی نوشته‌شده ممکنه هیچ‌وقت خونده نشه. مثل واردات انبوه، دریافت رویداد، و لاگ‌های فقط‌الحاقی. هزینه‌ش اینه که خوندن بلافاصله بعد از نوشتن Miss می‌شه و می‌ره سراغ دیتابیس.

اگه کلیدی قبلاً تو Cache بوده و حالا به‌روز می‌شه، ورودی قدیمی کهنه می‌مونه. معمولاً Write-Around رو با حذف همون کلید موقع نوشتن جفت می‌کنن. مقابل Write-Through اینه. وقتی خوندن زود انتظار می‌ره، روی نوشتن پر کنید. وگرنه برای خوندن بعدی صبر کنید.

</div>
-->

---
layout: default
class: sc
section: Combining
---

<div class="sc-kicker">Composition</div>

# Strategies Can Be Combined

<div class="sc-lead">Read strategies set miss behavior. Write strategies set what happens when data changes.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Common</div>
<div style="font-size: 0.88rem; color: #99f6e4; font-weight: 700; margin-top: 0.4rem">Cache-Aside reads</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">+ DB write, then cache invalidation</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Paired</div>
<div style="font-size: 0.88rem; color: #bae6fd; font-weight: 700; margin-top: 0.4rem">Read-Through</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">together with Write-Through</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Narrow path</div>
<div style="font-size: 0.88rem; color: #fde68a; font-weight: 700; margin-top: 0.4rem">Write-Behind</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">for high-volume, lower-risk writes only</div>
</div>
</div>

<div v-click class="sc-card good sc-in mt-3" style="--d:.12s; padding: 0.65rem 1rem; text-align: center">
<div style="font-size: 0.92rem; color: #a7f3d0; font-weight: 700">Mix and match — do not treat the five names as exclusive picks</div>
</div>
<!--
<div dir="rtl" lang="fa">

استراتژی‌ها ترکیب‌پذیرن. مثال‌ها. خوندن Cache-Aside به‌علاوه‌ی نوشتن دیتابیس و بعد باطل‌سازی Cache. Read-Through همراه Write-Through. و Write-Behind فقط برای یه مسیر باریک با حجم بالا و ریسک پایین‌تر. استراتژی خوندن می‌گه روی Miss چی می‌شه. استراتژی نوشتن می‌گه وقتی داده عوض می‌شه چی می‌شه. این پنج تا اسم رو گزینه‌های ناسازگار نبینید.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Comparison · All Five</div>

# Compare the Five Strategies

<div class="sc-lead">Read-miss handling and write path are separate columns — Read-Through is not a write strategy.</div>

<table class="sc-table mt-1" style="font-size: 0.62rem">
<thead>
<tr>
<th style="width: 15%">Strategy</th>
<th style="width: 22%">Read miss</th>
<th style="width: 23%">Write path</th>
<th style="width: 20%">Success / trade-off</th>
<th style="width: 20%">Typical use</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">Cache-Aside</td>
<td>App loads from DB</td>
<td>App writes DB, then deletes cache</td>
<td>Stale if invalidation delayed</td>
<td>Catalogs · profiles</td>
</tr>
<tr>
<td style="color:#99f6e4; font-weight:700">Read-Through</td>
<td>Cache loads from DB</td>
<td style="color:#93a6bd">— not a write strategy —</td>
<td>Loader failure fails reads</td>
<td>Shared load path</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Write-Through</td>
<td style="color:#93a6bd">— (pair with a read strat.)</td>
<td>App → cache → sync DB</td>
<td>Success after DB success</td>
<td>Read-after-write soon</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Write-Behind</td>
<td style="color:#93a6bd">— (pair with a read strat.)</td>
<td>Cache first; DB later</td>
<td class="out">ACK may precede durable DB</td>
<td>Counters · analytics</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Write-Around</td>
<td style="color:#93a6bd">Later read populates</td>
<td>Write DB; skip cache</td>
<td>Immediate read misses</td>
<td>Bulk · logs · ingest</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

جدول مقایسه رو با همون تمایزهای منبع بخونید. Cache-Aside: اپلیکیشن از دیتابیس بار می‌کنه و روی نوشتن دیتابیس رو می‌نویسه، بعد Cache رو حذف می‌کنه. Read-Through: Cache از دیتابیس بار می‌کنه و خودش استراتژی نوشتن نیست. Write-Through: نوشتن از مسیر Cache، و موفقیت بعد از موفقیت دیتابیس. Write-Behind: اول Cache، بعد دیتابیس. تأیید می‌تونه قبل از پایداری تو دیتابیس باشه. Write-Around: مستقیم به دیتابیس. تا خوندن بعدی Cache رو رد می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>

# Choose Based on the Workload

<div class="sc-lead">Map access patterns to a strategy — Write-Behind only when its durability and consistency complexity is acceptable.</div>

<div class="sc-list mt-2" style="font-size: 0.88rem; gap: 0.45rem">
<div class="item sc-in" style="--d:.06s"><span style="color:#99f6e4; font-weight:700">Mostly reads, simple implementation</span> → Cache-Aside</div>
<div class="item sc-in" style="--d:.08s"><span style="color:#99f6e4; font-weight:700">Hide DB loading behind the cache</span> → Read-Through</div>
<div class="item sc-in" style="--d:.1s"><span style="color:#fde68a; font-weight:700">Recent writes read again; consistency matters</span> → Write-Through</div>
<div class="item sc-in" style="--d:.12s"><span style="color:#fde68a; font-weight:700">Write latency / throughput is the priority</span> → Write-Behind <span style="color:#93a6bd; font-size: 0.8rem">(with a durable buffer)</span></div>
<div class="item sc-in" style="--d:.14s"><span style="color:#fde68a; font-weight:700">Much written data may never be read</span> → Write-Around</div>
</div>

<div v-click class="sc-card bad sc-in mt-3" style="--d:.12s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 600">Write-Behind only when you can accept its durability and consistency complexity</div>
</div>
<!--
<div dir="rtl" lang="fa">

شکل بار رو به استراتژی وصل کنید. بیشتر خوندن و پیاده‌سازی ساده: Cache-Aside. قایم کردن بارگذاری دیتابیس پشت Cache: Read-Through. نوشتن‌های اخیر دوباره خونده می‌شن و سازگاری مهمه: Write-Through. اولویت تأخیر یا توان نوشتنه: Write-Behind با بافر بادوام برای نوشتن‌های در انتظار. بخش زیادی از داده‌ی نوشته‌شده ممکنه هیچ‌وقت خونده نشه: Write-Around. Write-Behind فقط وقتی مناسبه که پیچیدگی دوام و سازگاری‌ش قابل قبول باشه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary · Decision Questions</div>

# Choose by Patterns and Trade-Offs

<svg viewBox="0 0 920 155" class="sc-svg">
<g class="sc-in" style="--d:.04s">
<rect x="10" y="10" width="170" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="95" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Cache-Aside</text>
<text x="95" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">app loads / invalidates</text>
<rect x="190" y="10" width="170" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="275" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Read-Through</text>
<text x="275" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">cache loads on miss</text>
<rect x="370" y="10" width="170" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="455" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Write-Through</text>
<text x="455" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">sync via cache</text>
<rect x="550" y="10" width="170" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="635" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Write-Behind</text>
<text x="635" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">ACK now · DB later</text>
<rect x="730" y="10" width="180" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="820" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Write-Around</text>
<text x="820" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">DB only · later read</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="10" y="95" width="900" height="50" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="126" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Read path + write path — combine to match the workload</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.65rem; font-size: 0.74rem; color: #d5e0ee">What do the read and write patterns look like?</div>
<div class="sc-card sc-in" style="--d:.09s; padding: 0.4rem 0.65rem; font-size: 0.74rem; color: #d5e0ee">How much stale data is acceptable?</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.4rem 0.65rem; font-size: 0.74rem; color: #d5e0ee">How important is write latency?</div>
<div class="sc-card sc-in" style="--d:.11s; padding: 0.4rem 0.65rem; font-size: 0.74rem; color: #d5e0ee">What happens if the cache fails?</div>
</div>

<div class="sc-card good sc-in mt-2" style="--d:.14s; padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color: #a7f3d0; font-weight: 700">Choose by access patterns and trade-offs — not by asking which strategy is universally best</div>
</div>
<!--
<div dir="rtl" lang="fa">

پنج تا جریان داده رو یه‌جا ببینید. Cache-Aside، Read-Through، Write-Through، Write-Behind، و Write-Around. مسیر خوندن رو با مسیر نوشتن ترکیب کنید تا با بار کاری جور بشه.

با این سؤال‌ها جمع کنید. الگوی خوندن و نوشتن چیه؟ چقدر داده‌ی کهنه قابل قبوله؟ تأخیر نوشتن چقدر مهمه؟ اگه Cache خراب بشه چی می‌شه؟ ایده‌ی مرکزی منبع اینه. بر اساس الگوهای دسترسی و مبادله‌ها انتخاب کنید. سؤال «کدوم استراتژی همیشه بهترینه» سؤال درست این جلسه نیست. ممنون که همراه بودید.

</div>
-->
