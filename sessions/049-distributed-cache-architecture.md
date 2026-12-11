---
theme: default
title: Distributed Cache Architecture
info: |
  Distributed Cache Architecture — System Design Fundamentals, Session 49.
  A Persian-narrated educational video covering when one cache node is not
  enough, key routing (modulo vs consistent hashing), sharding vs replication,
  eviction, dedicated shared vs co-located vs L1/L2 caches, invalidation and
  hot-key challenges, rebalancing and failure modes, best practices, and
  technology choices (Memcached, Redis, Valkey, managed services).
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
  ogTitle: Distributed Cache Architecture
  ogDescription: Scaling cache beyond a single node — routing, sharding, failure modes, and tech choices
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 49</div>
<h1 style="font-size: 2.15rem; line-height: 1.05">Distributed Cache<br><span style="color:#99f6e4">Architecture</span></h1>
<div class="mt-3 text-base muted leading-snug">When does one cache node stop being enough?</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Routing</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Sharding</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">L1 / L2</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Hot keys</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(244,193,74,0.45); color: #fde68a">Redis · Valkey</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="110" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="70" y="142" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">App</text>
<text x="70" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">client</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="130" :y1="145" :x2="175" :y2="145" color="#5eead4" :width="2.2" flow />
<rect x="195" y="55" width="160" height="180" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="275" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Distributed Cache</text>
<rect x="215" y="100" width="55" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="242" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N1</text>
<rect x="280" y="100" width="55" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="307" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N2</text>
<rect x="215" y="155" width="55" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="242" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N3</text>
<rect x="280" y="155" width="55" height="40" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="307" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N4</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="365" :y1="145" :x2="400" :y2="145" color="#f4c14a" :width="2.2" flow />
<rect x="420" y="110" width="45" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="442" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">DB</text>
<text x="442" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">source</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="250" width="400" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="240" y="273" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">App → multi-node cache → database</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام. به جلسه‌ی چهل‌ونهم از System Design Foundations خوش اومدید. موضوع امروز معماری Distributed Cache ـه.

تا اینجا Cache رو به‌عنوان یه لایه دیدیم. حالا سؤال مرکزی اینه. کی دیگه یه نود Cache کافی نیست؟ روی اسلاید مسیر ساده رو می‌بینید. اپلیکیشن، یه Cache چندنودی، و دیتابیس به‌عنوان منبع اصلی.

تو این حدود پانزده دقیقه مسیریابی کلیدها، فرق Sharding و Replication، طراحی‌های اشتراکی در برابر محلی، چالش‌های رایج، و انتخاب فناوری‌هایی مثل Memcached، Redis و Valkey رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Single-Node Limits</div>

# When One Cache Node Becomes a Limit

<div class="sc-lead">Three constraints push systems beyond a single cache machine.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Single node</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="35" width="80" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="60" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">App</text>
<ScArrow :x1="110" :y1="60" :x2="160" :y2="60" color="#5eead4" :width="2" flow />
<rect x="180" y="25" width="100" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="230" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">One node</text>
<text x="230" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">all keys</text>
<ScArrow :x1="290" :y1="60" :x2="330" :y2="60" color="#f4c14a" :width="2" flow />
<rect x="350" y="35" width="40" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="370" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">DB</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Multi-node</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-2">
<rect x="20" y="35" width="80" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="60" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">App</text>
<ScArrow :x1="110" :y1="50" :x2="155" :y2="50" color="#5eead4" :width="1.8" />
<ScArrow :x1="110" :y1="70" :x2="155" :y2="70" color="#5eead4" :width="1.8" />
<rect x="165" y="20" width="55" height="38" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="192" y="44" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N1</text>
<rect x="230" y="20" width="55" height="38" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="257" y="44" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N2</text>
<rect x="165" y="68" width="55" height="38" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="192" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">N3</text>
<ScArrow :x1="295" :y1="60" :x2="330" :y2="60" color="#f4c14a" :width="2" flow />
<rect x="350" y="35" width="40" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="370" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">DB</text>
</svg>
</div>
</div>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:700">Memory capacity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">Working set exceeds one machine’s RAM</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">Request capacity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">CPU / network / connections saturate</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.88rem; color:#fda4af; font-weight:700">Single-node failure</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem">One outage drops the whole cache layer</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یه نود Cache ساده‌ست، ولی سه تا محدودیت از پاش درمیارن. اول، ظرفیت حافظه. مجموعه‌ی کاری که باید تو Cache بمونه ممکنه از رم یه ماشین بزرگ‌تر بشه.

دوم، ظرفیت درخواست. پردازنده، شبکه، یا تعداد اتصال‌ها روی یه نود اشباع می‌شه. سوم، ریسک خرابی تک‌نودی. اگه همون یه ماشین از دسترس خارج بشه، کل لایه‌ی Cache از دست می‌ره. اون‌ور اسلاید، چند تا نود همین فشار رو پخش می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What a Distributed Cache Is

<div class="sc-lead">Data is spread across machines — yet the application still sees a key-value cache.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="90" width="140" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="100" y="125" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Application</text>
<text x="100" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">get / set by key</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="180" :y1="130" :x2="240" :y2="130" color="#a5b4fc" :width="2.2" flow />
<rect x="260" y="80" width="150" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="335" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Cache client</text>
<text x="335" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">or routing service</text>
<text x="335" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">picks the node</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="420" :y1="105" :x2="480" :y2="105" color="#5eead4" :width="1.8" />
<ScArrow :x1="420" :y1="130" :x2="480" :y2="130" color="#5eead4" :width="1.8" />
<ScArrow :x1="420" :y1="155" :x2="480" :y2="155" color="#5eead4" :width="1.8" />
<rect x="490" y="40" width="120" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="550" y="73" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Node A</text>
<rect x="490" y="110" width="120" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="550" y="143" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Node B</text>
<rect x="490" y="180" width="120" height="55" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="550" y="213" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Node C</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="660" y="95" width="230" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="775" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Still a key → value API</text>
<text x="775" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">distribution is behind the client</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تعریف ساده‌ست. Distributed Cache کشی‌ه که داده‌ش روی چند تا ماشین پخش شده. از نگاه برنامه، هنوز یه Cache کلید-مقداره. get و set می‌زنید.

چیزی که پشت صحنه فرق می‌کنه، مسیریابیه. یه Cache Client یا سرویس مسیریابی تصمیم می‌گیره هر کلید به کدوم نود بره. اپلیکیشن معمولاً نباید دستی نود رو انتخاب کنه. قرارداد همون API کلید-مقدار می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Request Path
---

<div class="sc-kicker">Cache-Aside Flow</div>

# The Request Path

<div class="sc-lead">Build a key → route to a node → <b>hit</b> returns; <b>miss</b> reads the DB and may populate with a TTL.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<!-- Actors -->
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="150" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="115" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">App</text>
<text x="115" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">1 · build key</text>

<ScArrow :x1="200" :y1="52" :x2="245" :y2="52" color="#93a6bd" :width="2.2" />

<rect x="265" y="20" width="160" height="64" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="345" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Cache client</text>
<text x="345" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">2 · route to node</text>

<ScArrow :x1="435" :y1="52" :x2="480" :y2="52" color="#93a6bd" :width="2.2" />

<rect x="500" y="20" width="160" height="64" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="580" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Cache node</text>
<text x="580" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">owning shard</text>

<rect x="735" y="20" width="145" height="64" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="807" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Database</text>
<text x="807" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">source of truth</text>
</g>

<!-- HIT lane -->
<g v-click class="sc-in" style="--d:.08s">
<rect x="40" y="105" width="840" height="62" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.6" />
<rect x="55" y="118" width="70" height="36" rx="10" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="90" y="141" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">HIT</text>
<ScArrow :x1="145" :y1="136" :x2="220" :y2="136" color="#34d399" :width="2.2" flow />
<text x="290" y="132" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Node has the value</text>
<text x="290" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">3 · return to App · skip Database</text>
<ScArrow :x1="430" :y1="136" :x2="520" :y2="136" color="#34d399" :width="2.2" dashed />
<text x="640" y="141" fill="#a7f3d0" style="font-size: 13px" font-weight="700">fast path · no DB round trip</text>
</g>

<!-- MISS lane -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="40" y="185" width="840" height="82" rx="14" fill="rgba(251,113,133,0.07)" stroke="#fb7185" stroke-width="1.6" />
<rect x="55" y="205" width="70" height="42" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="90" y="231" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">MISS</text>

<text x="175" y="218" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">3</text>
<text x="175" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">App → DB</text>
<ScArrow :x1="230" :y1="226" :x2="270" :y2="226" color="#fb7185" :width="2" />

<text x="345" y="218" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">4</text>
<text x="345" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">populate node (TTL)</text>
<ScArrow :x1="450" :y1="226" :x2="490" :y2="226" color="#5eead4" :width="2" flow />

<text x="580" y="218" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">5</text>
<text x="580" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">return value to caller</text>

<text x="780" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">lazy fill · then serve</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

مسیر درخواست تو Cache-aside رو مرحله‌به‌مرحله ببینید. اول برنامه کلید رو می‌سازه. بعد Cache Client همون کلید رو به نود مالک مسیریابی می‌کنه.

روی Hit مقدار از همون نود برمی‌گرده و دیتابیس درگیر نمی‌شه. روی Miss خودِ برنامه از دیتابیس می‌خونه، مقدار رو با TTL تو نود می‌نشونه، و بعد پاسخ رو به فراخواننده می‌ده. دو تا مسیر رو جدا نشون می‌دیم تا ترتیب و هزینه روشن بمونه.

</div>
-->

---
layout: default
class: sc
section: Why Distribute
---

<div class="sc-kicker">Motivation</div>

# Why Distribute the Cache?

<div class="sc-lead">More capacity and throughput — with availability that still depends on the design.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.85rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.55rem">Gains</div>
<div class="sc-list pros mt-2" style="font-size: 0.82rem; gap: 0.35rem">
<div class="item">More total memory across nodes</div>
<div class="item">Higher request throughput</div>
<div class="item">Better availability <span style="color:#93a6bd">(design-dependent)</span></div>
<div class="item">Lower steady load on the database</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Caveat</div>
<div class="sc-card-sub mt-2" style="font-size: 0.86rem; line-height: 1.45; color:#d5e0ee">
A failed node can still cause <b>misses</b> or leave keys <b>cold</b> until rebuilt.<br><br>
Distribution is not automatic immunity — replicas and failover determine what survives.
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چرا Cache رو توزیع می‌کنیم؟ حافظه‌ی کل بیشتر می‌شه، توان پردازش درخواست بالا می‌ره، و بسته به طراحی، دسترس‌پذیری بهتر می‌شه. بار پایدار روی دیتابیس هم معمولاً کمتر می‌مونه.

یه هشدار مهم. خرابی یه نود هنوز می‌تونه Miss بسازه، یا کلیدها رو تا زمان بازسازی سرد بذاره. توزیع به‌تنهایی مصونیت نمیاره. اینکه Replica دارید یا نه، و Failover چطور کار می‌کنه، تعیین می‌کنه چی زنده می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Key Placement</div>

# How Keys Find Nodes

<div class="sc-lead">Modulo hashing is simple; consistent hashing reduces — but does not eliminate — key movement.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Modulo hashing</div>
<div class="sc-mono mt-2" style="font-size: 0.95rem; color:#fecaca; font-weight:700">hash(key) % N</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">
Easy to implement.<br>
Changing <b>N</b> remaps many keys — e.g. 5 → 6 nodes reshuffles a large fraction.
</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<text x="40" y="28" fill="#93a6bd" style="font-size: 11px">5 nodes</text>
<rect x="100" y="12" width="40" height="24" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<rect x="148" y="12" width="40" height="24" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<rect x="196" y="12" width="40" height="24" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
<text x="40" y="58" fill="#fda4af" style="font-size: 11px">6 nodes</text>
<rect x="100" y="42" width="34" height="24" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<rect x="140" y="42" width="34" height="24" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<rect x="180" y="42" width="34" height="24" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<rect x="220" y="42" width="34" height="24" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="290" y="40" fill="#fecaca" style="font-size: 11px" font-weight="700">many remap</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Consistent hashing</div>
<div class="sc-card-sub mt-2" style="font-size: 0.86rem; line-height: 1.4; color:#d5e0ee">
Keys and nodes live on a ring. Add or remove a node and <b>mostly neighbors</b> move.
</div>
<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Still some movement</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Reduces disruption — does not make rebalancing free</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید چطور صاحب نود پیدا می‌کنه؟ ساده‌ترین روش Modulo Hashing ـه. hash(key) % تعداد نودها. پیاده‌سازی آسونه، ولی وقتی تعداد نودها عوض می‌شه، مثلاً از پنج به شش، بخش بزرگی از کلیدها جابه‌جا می‌شن.

Consistent Hashing کلیدها و نودها رو روی یه حلقه می‌نشونه. با اضافه یا حذف یه نود، بیشتر جابه‌جایی محدود به همسایه‌هاست. این رو دقیق بگیم. حرکت کلید کم می‌شه، ولی صفر نمی‌شه. بازتوزیع هنوز هزینه داره.

</div>
-->

---
layout: default
class: sc
section: Shard vs Replica
---

<div class="sc-kicker">Two Orthogonal Ideas</div>

# Sharding and Replication Are Different

<div class="sc-lead">Sharding splits keys; replication keeps extra copies.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<text x="200" y="22" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Sharding · split</text>
<rect x="40" y="40" width="100" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="90" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">A–F</text>
<text x="90" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Node 1</text>
<rect x="160" y="40" width="100" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="210" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">G–M</text>
<text x="210" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Node 2</text>
<rect x="280" y="40" width="100" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="330" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">N–Z</text>
<text x="330" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Node 3</text>
</g>
<g class="sc-in" style="--d:.12s">
<text x="680" y="22" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Replication · copies</text>
<rect x="520" y="40" width="120" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="580" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Primary</text>
<text x="580" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">keys A–F</text>
<ScArrow :x1="650" :y1="85" :x2="700" :y2="85" color="#f4c14a" :width="2" dashed />
<rect x="710" y="40" width="100" height="90" rx="12" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-dasharray="5 3" />
<text x="760" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Replica</text>
<text x="760" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">same A–F</text>
</g>
</svg>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 22%">Aspect</th>
<th>Sharding</th>
<th>Replication</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4">Purpose</td>
<td>Scale capacity &amp; throughput</td>
<td>Survive node loss / read scale</td>
</tr>
<tr>
<td style="color:#fde68a">Cost</td>
<td>Routing + rebalancing</td>
<td v-click>Memory · write coordination · failover · possible lag</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

Sharding و Replication دو تا ایده‌ی مستقل‌ان. قاطی‌شون نکنید. Sharding کلیدها رو بین نودها تقسیم می‌کنه تا ظرفیت و توان بیشتر بشه. Replication از همون کلیدها کپی اضافه نگه می‌داره تا خرابی یه نود قابل تحمل باشه، یا خوندن مقیاس بگیره.

هزینه‌ی Replication رو جدی بگیرید. حافظه‌ی بیشتر، هماهنگی نوشتن، پیچیدگی Failover، و احتمال تأخیر بین کپی‌ها. می‌تونید هر دو رو با هم داشته باشید، ولی هر کدوم مسئله‌ی خودش رو حل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Eviction
---

<div class="sc-kicker">Bounded Memory</div>

# Eviction Is Normal

<div class="sc-lead">Limited RAM forces removing or rejecting entries — a cache is temporary, not the sole copy.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Common policies</div>
<div class="sc-list mt-2" style="font-size: 0.84rem; gap: 0.35rem">
<div class="item"><b style="color:#99f6e4">LRU</b> — least recently used</div>
<div class="item"><b style="color:#fde68a">LFU</b> — least frequently used</div>
<div class="item"><b style="color:#bae6fd">TTL expiration</b> — age-based validity</div>
<div class="item"><b style="color:#c7d2fe">Size limits</b> — memory or item caps</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Mental model</div>
<div class="sc-card-sub mt-2" style="font-size: 0.88rem; line-height: 1.45; color:#d5e0ee">
Eviction (or write rejection) is expected under pressure.<br><br>
Important data must still live in the <b>database</b> — the cache is a performance layer, not the system of record.
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

حافظه محدوده. پس Eviction، یا رد کردن نوشتن، رفتار طبیعیه. باگ نیست. سیاست‌های رایج رو اسم ببریم. LRU، LFU، انقضای TTL، و سقف اندازه بر اساس حافظه یا تعداد آیتم.

پیام طراحی اینه. Cache یه لایه‌ی عملکرد موقته، نه تنها نسخه‌ی داده‌ی مهم. داده‌ی حیاتی باید تو دیتابیس بمونه. اگه Cache خالی بشه، سیستم باید هنوز درست کار کنه.

</div>
-->

---
layout: default
class: sc
section: Shared Cache
---

<div class="sc-kicker">Deployment Pattern</div>

# Dedicated Shared Cache

<div class="sc-lead">Several app servers talk to one cache cluster — and a database behind it.</div>

<svg viewBox="0 0 920 180" class="sc-svg mt-1">

<g class="sc-in" style="--d:.06s">
<rect x="30" y="20" width="90" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">App 1</text>
<rect x="30" y="70" width="90" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="95" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">App 2</text>
<rect x="30" y="120" width="90" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="75" y="145" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">App 3</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="130" :y1="40" :x2="230" :y2="40" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="130" :y1="90" :x2="230" :y2="90" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="130" :y1="140" :x2="230" :y2="140" color="#5eead4" :width="1.8" flow />
<rect x="230" y="45" width="280" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="370" y="78" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shared cache cluster</text>
<text x="370" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">N1 · N2 · N3 · …</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="520" :y1="90" :x2="610" :y2="90" color="#f4c14a" :width="2" flow />
<rect x="620" y="55" width="140" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="690" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Database</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.52rem">Advantages</div>
<div class="sc-list pros mt-1" style="font-size: 0.78rem; gap: 0.25rem">
<div class="item">Shared data across app instances</div>
<div class="item">Scale cache independently of apps</div>
<div class="item">Survives app redeploys</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.55rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Trade-offs</div>
<div class="sc-list cons mt-1" style="font-size: 0.78rem; gap: 0.25rem">
<div class="item">Network round trips on every access</div>
<div class="item">Extra ops and security surface</div>
<div class="item">Shared dependency for many services</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

الگوی رایج. چند تا سرور اپلیکیشن به یه خوشه‌ی Cache مشترک وصل می‌شن و دیتابیس پشتشونه. مزیت بزرگ اینه که داده بین نمونه‌های برنامه مشترکه، می‌تونید Cache رو جدا از اپ مقیاس کنید، و با Redeploy اپلیکیشن، Cache خالی نمی‌شه.

مبادله‌ها رو هم ببینید. هر دسترسی یه رفت‌وبرگشت شبکه‌ست. عملیات و امنیت اضافه‌ای دارید. و این خوشه به وابستگی مشترک خیلی از سرویس‌ها تبدیل می‌شه. اگه Cache کند یا خراب بشه، اثرش پهنه.

</div>
-->

---
layout: default
class: sc
section: Local Cache
---

<div class="sc-kicker">Deployment Pattern</div>

# Co-Located or In-Process Cache

<div class="sc-lead">Each app instance keeps its own local cache — very fast for small, hot reference data.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="200" height="120" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
<text x="140" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">App instance 1</text>
<rect x="70" y="65" width="140" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="140" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Local cache</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="280" y="20" width="200" height="120" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
<text x="380" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">App instance 2</text>
<rect x="310" y="65" width="140" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="380" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Local cache</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="520" y="20" width="200" height="120" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
<text x="620" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">App instance 3</text>
<rect x="550" y="65" width="140" height="50" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="620" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Local cache</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="760" :y1="80" :x2="800" :y2="80" color="#f4c14a" :width="2" flow />
<rect x="820" y="45" width="70" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="855" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">DB</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card good" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Fast · no network hop for hits</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Fits small, frequently read reference data</div>
</div>
<div class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Divergence · hard invalidation · memory competition · cold starts</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تو الگوی هم‌مکان، یا داخل‌پروسه‌ای، هر نمونه‌ی اپلیکیشن Cache محلی خودش رو داره. برای داده‌ی مرجع کوچیک و پرتکرار خیلی سریعه. روی Hit رفت‌وبرگشت شبکه ندارید.

ولی کپی‌ها از هم فاصله می‌گیرن، باطل‌سازی سخت می‌شه، حافظه‌ی محلی با خودِ برنامه رقابت می‌کنه، و بعد از راه‌اندازی سرد، Cache خالیه. این الگو مکمل خوبیه برای داده‌ی خیلی داغ و کوچیک. جایگزین کامل Cache اشتراکی برای همه‌ی داده‌ها نیست.

</div>
-->

---
layout: default
class: sc
section: L1 L2
---

<div class="sc-kicker">Multi-Level</div>

# Multi-Level Caching: L1 and L2

<div class="sc-lead">Local L1 for microsecond wins; shared L2 for capacity and cross-instance sharing.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="80" width="130" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="105" y="112" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">App</text>
<text x="105" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">request</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="180" :y1="115" :x2="230" :y2="115" color="#5eead4" :width="2.2" flow />
<rect x="250" y="70" width="150" height="90" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="325" y="105" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">L1 · Local</text>
<text x="325" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">in-process</text>
<text x="325" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">very fast</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="410" :y1="115" :x2="460" :y2="115" color="#f4c14a" :width="2.2" flow />
<rect x="480" y="70" width="170" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="565" y="105" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">L2 · Shared</text>
<text x="565" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">distributed cache</text>
<text x="565" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cluster</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="660" :y1="115" :x2="720" :y2="115" color="#fb7185" :width="2.2" />
<rect x="740" y="80" width="130" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="805" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">DB</text>
<text x="805" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">source</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="160" y="185" width="600" height="42" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Hard part: keeping L1 and L2 entries in sync</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

L1/L2 ترکیبی از دو الگوی قبلیه. اول Cache محلی خیلی سریع، بعد Cache توزیع‌شده‌ی اشتراکی، و در نهایت دیتابیس.

فایده روشنه. بیشتر درخواست‌های داغ تو L1 تموم می‌شن و L2 ظرفیت و اشتراک بین نمونه‌ها رو می‌ده. سختی اصلی همگام نگه داشتن ورودی‌های محلی و اشتراکیه. باطل‌سازی و تازگی اینجا دو لایه می‌شه، نه یکی.

</div>
-->

---
layout: default
class: sc
section: Invalidation
---

<div class="sc-kicker">Challenge</div>

# Challenge: Cache Invalidation

<div class="sc-lead">Stale copies multiply across local caches, shared nodes, replicas, and clients.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Why it gets hard</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.4; color:#d5e0ee">
More copies → more places that can stay stale after a write.<br><br>
Local + shared + replicas + clients all need a story.
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Practical tools</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">TTL as a safety net</div>
<div class="item">Delete-on-write</div>
<div class="item">Versioned keys</div>
<div class="item">Message-based delete events</div>
<div class="item">Short TTLs for sensitive data</div>
</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.12s; padding: 0.55rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">Freshness requirements determine the strategy — not a single “correct” pattern</div>
</div>
<!--
<div dir="rtl" lang="fa">

باطل‌سازی سخت می‌شه چون کپی‌ها زیاد می‌شن. Cache محلی، نودهای اشتراکی، Replicaها، و حتی کلاینت‌ها. بعد از یه نوشتن، هر جایی که هنوز نسخه‌ی قدیمی داره می‌تونه داده‌ی کهنه سرو کنه.

ابزارهای عملی. TTL به‌عنوان تور ایمنی، حذف روی نوشتن، کلیدهای نسخه‌دار، رویدادهای حذف مبتنی بر پیام، و TTL کوتاه برای داده‌ی حساس. انتخاب استراتژی به نیاز تازگی بستگی داره. یه الگوی واحد برای همه نیست.

</div>
-->

---
layout: default
class: sc
section: Hot Keys
---

<div class="sc-kicker">Challenge</div>

# Challenge: Hot Keys

<div class="sc-lead">One popular key can overload its owning node while peers stay underused.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="35" width="100" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="90" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Traffic</text>
<ScArrow :x1="150" :y1="55" :x2="220" :y2="55" color="#fb7185" :width="3" />
<ScArrow :x1="150" :y1="70" :x2="220" :y2="70" color="#fb7185" :width="3" />
<ScArrow :x1="150" :y1="85" :x2="220" :y2="85" color="#2a3f5c" :width="1.5" />
<rect x="230" y="25" width="120" height="75" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
<text x="290" y="58" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Hot node</text>
<text x="290" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 12px">celebrity key</text>
<rect x="390" y="35" width="100" height="55" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" opacity="0.55" />
<text x="440" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">N2</text>
<rect x="520" y="35" width="100" height="55" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" opacity="0.55" />
<text x="570" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">N3</text>
<rect x="650" y="35" width="100" height="55" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" opacity="0.55" />
<text x="700" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">N4</text>
</g>
</svg>

<div class="sc-chips mt-1" style="gap: 0.35rem; flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.68rem">Celebrity profile</span>
<span class="sc-chip" style="font-size: 0.68rem">Flash-sale product</span>
<span class="sc-chip" style="font-size: 0.68rem">Leaderboard</span>
<span class="sc-chip" style="font-size: 0.68rem">Global config</span>
</div>

<div v-click class="sc-grid-3 mt-2" style="--d:.1s; gap: 0.4rem">
<div class="sc-card" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.75rem; color:#99f6e4; font-weight:700">Duplicate hot entries</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.75rem; color:#99f6e4; font-weight:700">Short-lived local cache</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.75rem; color:#99f6e4; font-weight:700">Smaller key/value split</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.75rem; color:#fde68a; font-weight:700">Rate-limit rebuilds</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem">
<div style="font-size: 0.75rem; color:#fde68a; font-weight:700">Request coalescing</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.55rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.75rem; color:#fde68a; font-weight:700">Spread the heat</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کلید داغ یعنی یه کلید خیلی محبوب که تقریباً همه‌ی ترافیک رو به نود مالک خودش می‌فرسته. بقیه‌ی نودها خلوت می‌مونن. مثال‌ها: پروفایل سلبریتی، محصول فروش ویژه، جدول رتبه‌بندی، یا پیکربندی سراسری.

کم کردن فشار با چند تا تکنیک عملی ممکنه. کپی کردن ورودی داغ روی چند نود، Cache محلی کوتاه‌عمر، شکستن مقدار بزرگ به کلیدهای کوچک‌تر، محدود کردن نرخ بازسازی، و Request Coalescing تا هم‌زمان صد درخواست یکسان دیتابیس رو نکوبن.

</div>
-->

---
layout: default
class: sc
section: Rebalance Failures
---

<div class="sc-kicker">Challenge</div>

# Challenge: Rebalancing and Network Failures

<div class="sc-lead">Membership changes move keys; networks fail in partial, messy ways.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Rebalancing</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Add/remove nodes → key movement</div>
<div class="item">Misses and database load spike</div>
<div class="item">Consistent hashing reduces disruption — not free</div>
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; color:#fde68a">Watch: hit rate · DB QPS · latency · errors</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Network &amp; node issues</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Timeouts and connection exhaustion</div>
<div class="item">Slow nodes and partial outages</div>
<div class="item">Replication failover complexity</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

با اضافه یا حذف نود، کلیدها جابه‌جا می‌شن. نتیجه معمولاً موجی از Miss و فشار ناگهانی روی دیتابیس‌ـه. Consistent Hashing این اختلال رو کم می‌کنه، ولی حذفش نمی‌کنه. موقع بازتوزیع، Hit Rate، QPS دیتابیس، تأخیر و خطا رو پایش کنید.

سمت شبکه هم ساده نیست. تایم‌اوت، اتمام اتصال‌ها، نود کند، قطعی جزئی، و پیچیدگی Failover تو Replication. طراحی باید فرض کنه بخشی از سیستم همیشه تو وضعیت نامطلوبه.

</div>
-->

---
layout: default
class: sc
section: Memory Freshness
---

<div class="sc-kicker">Challenge</div>

# Challenge: Memory Pressure and Freshness

<div class="sc-lead">Pressure drives evictions → lower hit rate → more database load. Staleness needs an explicit budget.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.9rem; color:#fecaca; font-weight:700">1 · Pressure</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Memory fills → evictions rise</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700">2 · Hit rate falls</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Useful entries leave the cache</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.8rem; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.9rem; color:#fda4af; font-weight:700">3 · DB load rises</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Misses rebuild from the source</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700">Oversized values</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">One huge entry can evict many useful small ones</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Freshness budget</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">State how stale data may be — and for how long</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فشار حافظه رو به پیامدهاش وصل کنید. Eviction بالا می‌ره، Hit Rate افت می‌کنه، و بار دیتابیس زیاد می‌شه. مقدارهای خیلی بزرگ خطرناکن. یه ورودی حجیم می‌تونه تعداد زیادی ورودی کوچیکِ مفید رو بیرون بندازه.

تازگی هم باید صریح باشه. برنامه باید بگه داده چقدر و تا چه مدت می‌تونه کهنه باشه. بدون این بودجه، تیم‌ها یا TTL رو بیش از حد کوتاه می‌کنن و thrash می‌سازن، یا بیش از حد بلند می‌ذارن و کهنگی پنهان می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Best Practices Keys
---

<div class="sc-kicker">Best Practices</div>

# Choose Data, Keys, and TTLs

<div class="sc-lead">Cache what pays for itself — with predictable keys and intentional expiration.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.7rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.52rem">Good candidates</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.25rem">
<div class="item">Repeated reads</div>
<div class="item">Expensive to fetch/compute</div>
<div class="item">Tolerates bounded staleness</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.6rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">Keys</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.25rem">
<div class="item">Predictable &amp; purpose-grouped</div>
<div class="item">Version when value shape changes</div>
<div class="item">Avoid accidental uniqueness</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.52rem">TTLs</div>
<div class="sc-list mt-2" style="font-size: 0.74rem; gap: 0.25rem">
<div class="item">Choose TTL intentionally</div>
<div class="item">Match freshness needs</div>
<div class="item">Add jitter to avoid sync expiry</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.12s; padding: 0.5rem 0.8rem; text-align: center">
<div style="font-size: 0.82rem; color:#d5e0ee">Poor fits: constantly changing, must-be-fresh, or huge rarely-read objects</div>
</div>
<!--
<div dir="rtl" lang="fa">

بهترین کاندیداها داده‌هایی‌ان که بارها خونده می‌شن، بازیابی یا محاسبه‌شون گرونه، و یه کم کهنگی رو تحمل می‌کنن. کلیدها باید قابل پیش‌بینی و گروه‌بندی‌شده بر اساس هدف باشن. وقتی شکل مقدار عوض می‌شه، نسخه‌ی کلید رو بالا ببرید.

TTL رو عمدی انتخاب کنید، نه تصادفی. برای اینکه تعداد زیادی کلید هم‌زمان منقضی نشن، یه کم Jitter اضافه کنید تا موج Miss هم‌زمان ساخته نشه. داده‌ی مدام‌تغییر، داده‌ی حساس به تازگی، و اشیای خیلی بزرگِ کم‌خونده معمولاً تناسب ضعیفی دارن.

</div>
-->

---
layout: default
class: sc
section: Protect Dependencies
---

<div class="sc-kicker">Best Practices</div>

# Protect Dependencies

<div class="sc-lead">Defend against miss storms — and keep the cache from becoming a cascading failure.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Miss-storm defenses</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Request coalescing</div>
<div class="item">Warm critical keys</div>
<div class="item">Rate-limit expensive rebuilds</div>
<div class="item">Temporarily stop calling overloaded deps</div>
<div class="item">Briefly serve stale when appropriate</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Cache &amp; fallback hygiene</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.28rem">
<div class="item">Tight cache timeouts</div>
<div class="item">Connection limits</div>
<div class="item">Database fallback paths</div>
<div class="item">Simpler behavior for noncritical features</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی Cache خالی یا سرد می‌شه، خطر Miss Storm واقعیه. دفاع‌ها: یکی کردن درخواست‌های هم‌زمان برای یه کلید، گرم کردن کلیدهای حیاتی، محدود کردن نرخ بازسازی‌های گرون، موقتاً قطع کردن صدازدن وابستگی‌های اشباع‌شده، و اگه مناسب باشه، سرو کوتاه‌مدت از داده‌ی کهنه.

هم‌زمان خودِ Cache رو هم ایمن کنید. تایم‌اوت‌های کوتاه، سقف اتصال، مسیر بازگشت به دیتابیس، و رفتار ساده‌تر برای قابلیت‌های غیرحیاتی. هدف اینه که خرابی Cache کل سیستم رو با خودش پایین نکشه.

</div>
-->

---
layout: default
class: sc
section: Size Monitor
---

<div class="sc-kicker">Best Practices</div>

# Value Size and Monitoring

<div class="sc-lead">Large values are expensive — and a global hit rate hides local pain.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.55rem">Large values cost</div>
<div class="sc-list cons mt-2" style="font-size: 0.8rem; gap: 0.3rem">
<div class="item">Network transfer</div>
<div class="item">Serialization overhead</div>
<div class="item">Memory footprint</div>
<div class="item">Evict many small useful entries</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Monitor by slice</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35; color:#d5e0ee">
Break down by <b>route</b>, <b>tenant</b>, <b>key pattern</b>, and <b>node</b> — not only a global hit rate.
</div>
<div class="sc-chips mt-2" style="gap: 0.3rem; flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.62rem">Hit rate</span>
<span class="sc-chip" style="font-size: 0.62rem">Latency</span>
<span class="sc-chip" style="font-size: 0.62rem">Errors</span>
<span class="sc-chip" style="font-size: 0.62rem">Memory</span>
<span class="sc-chip" style="font-size: 0.62rem">Evictions</span>
<span class="sc-chip" style="font-size: 0.62rem">Item sizes</span>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مقدار بزرگ هزینه‌ی شبکه، سریالایز، حافظه، و Eviction داره. ممکنه ورودی‌های کوچیکِ مفید رو بیرون کنه. پس اندازه‌ی مقدار رو بخشی از طراحی بدون، نه جزئیات پیاده‌سازی.

پایش رو فقط با یه Hit Rate سراسری تموم نکنید. بر اساس مسیر، Tenant، الگوی کلید، و نود ببینید. متریک‌های کلیدی: Hit Rate، تأخیر، خطا، حافظه، Eviction، و اندازه‌ی آیتم‌ها. درد محلی اغلب پشت میانگین سراسری قایم می‌شه.

</div>
-->

---
layout: default
class: sc
section: Tech Summary
---

<div class="sc-kicker">Choices · Mental Model</div>

# Technology Choices and Summary

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Memcached</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.3">Simple, fast temporary object cache — not for persistence, rich structures, or advanced replication features</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Redis</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.3">In-memory store with rich structures; uses beyond caching. Separate disposable cache data from important workflow data</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">Valkey</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.3">Redis-compatible open-source project created after the Redis licensing change</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.6rem">
<div style="font-size: 0.82rem; color:#c7d2fe; font-weight:700">Managed services</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem; line-height: 1.3">e.g. Amazon ElastiCache (Valkey, Memcached, Redis OSS) — less ops, same need for keys, TTLs, capacity, failure handling</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.1s; padding: 0.5rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.72rem; color:#fde68a; font-weight:700; margin-bottom: 0.25rem">Redis licensing timeline (review terms for your deployment)</div>
<div style="font-size: 0.7rem; color:#d5e0ee; line-height: 1.35">
Redis 7.4 · early 2024: BSD 3-Clause → dual SSPL + RSALv2 &nbsp;·&nbsp;
Redis 8 · 2025: AGPLv3 added as an additional option
</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.12s; padding: 0.5rem 0.75rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:700">Mental model: a fast, partial, temporary copy — may be empty, stale, slow, or unavailable. The app must stay resilient.</div>
</div>

<div style="margin-top: 0.45rem; font-size: 0.62rem; color:#6d829b; text-align: center">Source: Distributed Cache Architecture chapter</div>
<!--
<div dir="rtl" lang="fa">

جمع فناوری‌ها. Memcached برای Cache موقت اشیای ساده و سریعه. وقتی پایداری، ساختارهای غنی، یا قابلیت‌های پیشرفته‌ی تکرار لازم باشه، انتخاب اصلی نیست. Redis فروشگاه درون‌حافظه‌ای با ساختارهای غنی‌ه و فراتر از Cache هم استفاده می‌شه. داده‌ی دورریختنی Cache رو از داده‌ی مهم گردش‌کار جدا کنید.

خط زمان مجوز Redis رو طبق منبع بگیم. اوایل ۲۰۲۴ نسخه‌ی ۷٫۴ از BSD 3-Clause رفت به دوگانه‌ی SSPL و RSALv2. تو ۲۰۲۵ نسخه‌ی ۸ گزینه‌ی AGPLv3 رو هم اضافه کرد. تیم‌ها باید شرایط رو برای استقرار خودشون مرور کنن. Valkey پروژه‌ی متن‌باز سازگار با Redis ـه که بعد از تغییر مجوز ساخته شد. سرویس‌های مدیریت‌شده مثل Amazon ElastiCache، با موتورهای Valkey، Memcached و Redis OSS، کار راه‌اندازی رو کم می‌کنن. ولی نیاز به کلید درست، TTL، ظرفیت‌سنجی، مدیریت خرابی و باطل‌سازی رو برنمی‌دارن.

مدل ذهنی نهایی. Distributed Cache یه کپی سریع، ناقص و موقته که ممکنه خالی، کهنه، کند یا در دسترس نباشه. برنامه باید تاب‌آور بمونه. منبع این جلسه فصل Distributed Cache Architecture ـه. ممنون که همراه بودید.

</div>
-->
