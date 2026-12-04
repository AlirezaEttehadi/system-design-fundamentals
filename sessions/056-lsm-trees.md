---
theme: default
title: LSM Trees (Log-Structured Merge Trees)
info: |
  LSM Trees (Log-Structured Merge Trees) — System Design Fundamentals, Session 56.
  A Persian-narrated educational video covering why in-place B-Tree writes become a
  bottleneck, the append-then-organize design, memtable, WAL, SSTables, the write
  and read paths, flush lifecycle, sparse indexes, Bloom filters, block cache,
  tombstones, compaction, size-tiered vs leveled strategies, the amplification
  triangle, range queries, and workload-based trade-offs versus B-Trees.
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
  ogTitle: LSM Trees (Log-Structured Merge Trees)
  ogDescription: How Write-Heavy Databases Absorb Millions of Writes per Second
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 56</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">LSM Trees<br><span style="color:#99f6e4">(Log-Structured Merge Trees)</span></h1>
<div class="mt-3 text-base muted leading-snug">How Write-Heavy Databases Absorb Millions of Writes per Second</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Memtable</span>
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">SSTables</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Compaction</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Amplification</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="8" y="18" width="200" height="244" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.5" />
<text x="108" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">B-Tree · In Place</text>
<rect x="28" y="58" width="48" height="28" rx="5" fill="rgba(251,113,133,0.35)" stroke="#fb7185" />
<rect x="92" y="88" width="48" height="28" rx="5" fill="rgba(251,113,133,0.28)" stroke="#fb7185" />
<rect x="40" y="128" width="48" height="28" rx="5" fill="rgba(251,113,133,0.22)" stroke="#fb7185" />
<rect x="130" y="158" width="48" height="28" rx="5" fill="rgba(251,113,133,0.3)" stroke="#fb7185" />
<ScArrow :x1="52" :y1="86" :x2="52" :y2="128" color="#fb7185" :width="1.4" dashed />
<ScArrow :x1="116" :y1="116" :x2="116" :y2="158" color="#fb7185" :width="1.4" dashed />
<ScArrow :x1="64" :y1="156" :x2="130" :y2="156" color="#fb7185" :width="1.4" dashed />
<text x="108" y="228" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">scattered random I/O</text>
<text x="108" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">page updates across disk</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="228" y="18" width="224" height="244" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.5" />
<text x="340" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">LSM · Append Only</text>
<rect x="252" y="58" width="176" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="340" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Memory · sequential</text>
<ScArrow :x1="340" :y1="94" :x2="340" :y2="112" color="#5eead4" :width="1.6" flow />
<rect x="252" y="112" width="176" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.5" />
<text x="340" y="134" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Sorted disk batches</text>
<ScArrow :x1="280" :y1="148" :x2="280" :y2="166" color="#34d399" :width="1.4" flow />
<ScArrow :x1="340" :y1="148" :x2="340" :y2="166" color="#34d399" :width="1.4" flow />
<ScArrow :x1="400" :y1="148" :x2="400" :y2="166" color="#34d399" :width="1.4" flow />
<rect x="252" y="166" width="52" height="28" rx="5" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<rect x="314" y="166" width="52" height="28" rx="5" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<rect x="376" y="166" width="52" height="28" rx="5" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="340" y="228" text-anchor="middle" fill="#34d399" style="font-size: 11px" font-weight="700">sequential appends</text>
<text x="340" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">organize later in background</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی پنجاه‌وششم. موضوع امروز ⁨LSM Trees⁩ یا ⁨Log-Structured Merge Trees⁩ است: اینکه پایگاه‌های داده‌ی نوشتن‌محور چطور میلیون‌ها نوشتن در ثانیه را تحمل می‌کنند.

سمت چپ ⁨B-Tree⁩ را می‌بینید که به‌روزرسانی درجای صفحه را در نقاط پراکنده‌ی دیسک انجام می‌دهد—یعنی ⁨Random I/O⁩. سمت راست الگوی ⁨LSM⁩ است: نوشتن‌های ترتیبی به حافظه، سپس دسته‌های مرتب بزرگ روی دیسک. گلوگاه نوشتنِ درجای به‌روزرسانی، انگیزه‌ی طراحی ⁨Append-Only⁩ است.

در حدود دوازده تا پانزده دقیقه مسیر نوشتن و خواندن، ⁨Memtable⁩، ⁨WAL⁩، ⁨SSTable⁩، ⁨Compaction⁩ و مثلث ⁨Amplification⁩ را مرور می‌کنیم تا بفهمید چرا موتورهای نوشتن‌سنگین به این معماری روی آورده‌اند.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Write Bottleneck · IoT Scale</div>

# The Core Problem: Random Writes in B-Trees

<div class="sc-lead" style="font-size: 0.88rem">IoT platform · millions of sensors · hundreds of thousands of writes per second.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">B-Tree Pages Scattered</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="20" y="16" width="70" height="36" rx="7" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="55" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page A</text>
<rect x="130" y="16" width="70" height="36" rx="7" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="165" y="38" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Page B</text>
<rect x="240" y="16" width="70" height="36" rx="7" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="275" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page C</text>
<rect x="60" y="78" width="70" height="36" rx="7" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="95" y="100" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Page D</text>
<rect x="190" y="78" width="70" height="36" rx="7" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="225" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Page E</text>
<ScArrow :x1="55" :y1="52" :x2="55" :y2="70" color="#fb7185" :width="1.4" dashed />
<ScArrow :points="[[275,52],[275,70],[230,70]]" color="#fb7185" :width="1.4" dashed />
<ScArrow :x1="95" :y1="114" :x2="95" :y2="132" color="#fb7185" :width="1.4" dashed />
<text x="170" y="142" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">writes land on distant disk regions</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Workload Reality</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Sensors emit continuous metrics</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Keys hit unrelated pages</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Each update = small random write</div>
</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Random writes are far slower than sequential writes — on HDDs and even on SSDs.</div>
</div>
<!--
<div dir="rtl" lang="fa">

سناریوی واقعی را باز کنید: یک پلتفرم ⁨IoT⁩ با میلیون‌ها سنسور و صدها هزار نوشتن در ثانیه. در ⁨B-Tree⁩ هر به‌روزرسانی باید صفحه‌ی درست را پیدا کند و همان صفحه را درجای تغییر دهد. کلیدهای سنسورها معمولاً به صفحات کاملاً متفاوت دیسک می‌خورند؛ نتیجه‌اش انبوهی از نوشتن‌های کوچک و تصادفی است.

کال‌اوت را تأکید کنید: ⁨Random Writes⁩ خیلی کندتر از ⁨Sequential Writes⁩ هستند—نه فقط روی ⁨HDD⁩، بلکه حتی روی ⁨SSD⁩ هم این اختلاف معنادار است. وقتی حجم نوشتن بالا می‌رود، همین پراکندگی به‌روزرسانی درجای صفحه به گلوگاه اصلی سیستم تبدیل می‌شود و معماری دیگری لازم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Design Inversion</div>

# The LSM Idea: Append Now, Organize Later

<div class="sc-lead" style="font-size: 0.88rem">Flip the write model: accept sequential appends first, reorganize in the background.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.62rem">B-Tree Path</div>
<svg viewBox="0 0 320 120" class="sc-svg mt-3">
<rect x="10" y="20" width="88" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="54" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Find page</text>
<ScArrow :x1="98" :y1="38" :x2="120" :y2="38" color="#fb7185" :width="1.6" />
<rect x="120" y="20" width="88" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="164" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Modify</text>
<ScArrow :x1="208" :y1="38" :x2="230" :y2="38" color="#fb7185" :width="1.6" />
<rect x="230" y="20" width="80" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="270" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Write back</text>
<text x="160" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">in place · random I/O</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.62rem">LSM Tree Path</div>
<svg viewBox="0 0 320 120" class="sc-svg mt-3">
<rect x="20" y="20" width="130" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="85" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Append to end</text>
<ScArrow :x1="150" :y1="38" :x2="172" :y2="38" color="#34d399" :width="1.6" flow />
<rect x="172" y="20" width="130" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="237" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Organize later</text>
<text x="160" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">sequential · background merge</text>
</svg>
</div>
</div>

<div v-click class="sc-card teal mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:700">Key insight: turn random writes into sequential writes.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ایده‌ی مرکزی ⁨LSM Tree⁩ یک وارونگی طراحی است. در ⁨B-Tree⁩ مسیر این است: صفحه‌ی درست را پیدا کن، درجای تغییر بده، دوباره بنویس. در ⁨LSM Tree⁩ مسیر عوض می‌شود: داده را به انتهای فایل بچسبان—نوشتن ترتیبی—و سازمان‌دهی را به کار پس‌زمینه بسپار.

بینش کلیدی را با مکث بگویید: ⁨Random Writes⁩ را به ⁨Sequential Writes⁩ تبدیل کن. این همان مصالحه‌ای است که تعریف‌کننده‌ی ⁨LSM Tree⁩ است. نوشتن سریع و ارزان می‌شود؛ هزینه‌ی سازمان‌دهی، خواندن و فضای دیسک را بعداً با ⁨Compaction⁩ و بهینه‌سازی‌ها مدیریت می‌کنیم. همه‌ی معماری بعدی از همین ایده‌ی ساده مشتق می‌شود.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Memory ↔ Disk</div>

# Architecture: The Three Core Components

<div class="sc-lead" style="font-size: 0.88rem">Memtable, WAL, and SSTables cooperate — compaction keeps the stack healthy.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">Memory Layer</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="20" y="18" width="300" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="170" y="46" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Memtable</text>
<text x="170" y="66" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">in-memory · sorted keys</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Durability</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="20" y="18" width="300" height="64" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="170" y="46" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Write-Ahead Log</text>
<text x="170" y="66" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">on-disk · append-only</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.6rem">Disk Layer</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="20" y="18" width="90" height="64" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<rect x="125" y="18" width="90" height="64" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<rect x="230" y="18" width="90" height="64" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="65" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">SST</text>
<text x="170" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">SST</text>
<text x="275" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">SST</text>
<text x="170" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">sorted · immutable</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">Background</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="40" y="18" width="260" height="64" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="170" y="46" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Compaction</text>
<text x="170" y="66" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">merge · reclaim · reorganize</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

معماری ⁨LSM Tree⁩ سه جزء اصلی دارد که با هم کار می‌کنند. ⁨Memtable⁩ در حافظه کلیدها را مرتب نگه می‌دارد و همه‌ی نوشتن‌های تازه اول آنجا فرود می‌آیند. ⁨Write-Ahead Log⁩ روی دیسک، نوشتن‌های ترتیبی و ⁨Append-Only⁩ را برای دوام ثبت می‌کند تا بعد از کرش بتوان حافظه را بازسازی کرد.

⁨SSTables⁩ فایل‌های مرتب و تغییرناپذیر روی دیسک‌اند؛ هر بار ⁨Flush⁩ یک فایل جدید می‌سازد. در کنار این‌ها ⁨Compaction⁩ به‌عنوان فرایند پس‌زمینه فایل‌ها را ادغام می‌کند، نسخه‌های قدیمی را جمع می‌کند و فضای دیسک را پس می‌گیرد. این چهار قطعه با هم مسیر نوشتن سریع و سازمان‌دهی تدریجی را ممکن می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Memtable
---

<div class="sc-kicker">In-Memory Buffer</div>

# The Memtable: Sorted, In-Memory Buffer

<div class="sc-lead" style="font-size: 0.88rem">All writes land in a sorted structure first — typically a skip list or balanced tree.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.62rem">Sorted Key-Value Buffer</div>
<svg viewBox="0 0 340 160" class="sc-svg mt-2">
<rect x="40" y="16" width="260" height="128" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="170" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Memtable</text>
<rect x="70" y="56" width="200" height="22" rx="5" fill="rgba(125,211,252,0.22)" />
<text x="170" y="71" text-anchor="middle" fill="#e0f2fe" style="font-size: 11px" font-weight="600">sensor:12 → 18.1</text>
<rect x="70" y="84" width="200" height="22" rx="5" fill="rgba(125,211,252,0.18)" />
<text x="170" y="99" text-anchor="middle" fill="#e0f2fe" style="font-size: 11px" font-weight="600">sensor:42 → 21.5</text>
<rect x="70" y="112" width="200" height="22" rx="5" fill="rgba(125,211,252,0.14)" />
<text x="170" y="127" text-anchor="middle" fill="#e0f2fe" style="font-size: 11px" font-weight="600">sensor:99 → 19.0</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Why Sorted?</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Fast key lookup in RAM</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Flush becomes one sequential write</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.84rem">Skip list / balanced tree backing</div>
</div>
</div>
</div>

<div v-click class="sc-card teal mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:600">All incoming writes land here first — no disk page lookup required.</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Memtable⁩ بافر مرتب در حافظه است. همه‌ی نوشتن‌های ورودی اول اینجا فرود می‌آیند؛ نیازی به پیدا کردن صفحه‌ی دیسک نیست. معمولاً با ⁨Skip List⁩ یا درخت متوازن پیاده می‌شود تا درج و جست‌وجوی کلید در ⁨RAM⁩ سریع بماند و ترتیب کلیدها همیشه حفظ شود.

مرتب بودن حیاتی است چون وقتی ⁨Memtable⁩ پر شد، می‌توان کل محتوا را با یک نوشتن ترتیبی بزرگ به‌صورت ⁨SSTable⁩ روی دیسک ریخت. اگر بافر نامرتب بود، ⁨Flush⁩ خودش به مرتب‌سازی پرهزینه نیاز داشت. پس ⁨Memtable⁩ هم مسیر نوشتن را سبک می‌کند و هم مسیر ⁨Flush⁩ را ترتیبی نگه می‌دارد—ستون فقرات لایه‌ی حافظه در ⁨LSM Tree⁩.

</div>
-->

---
layout: default
class: sc
section: WAL
---

<div class="sc-kicker">Durability First</div>

# The WAL: Durability Before Acknowledgement

<div class="sc-lead" style="font-size: 0.88rem">Append to the log on disk before acknowledging — memory alone is not enough.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.62rem">Append-Only Log</div>
<svg viewBox="0 0 340 140" class="sc-svg mt-2">
<rect x="30" y="20" width="280" height="50" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="170" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">WAL file</text>
<text x="170" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">e1 · e2 · e3 · e4 · e5 → append</text>
<ScArrow :x1="170" :y1="70" :x2="170" :y2="92" color="#7dd3fc" :width="1.5" flow />
<rect x="90" y="92" width="160" height="32" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="170" y="112" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">sequential write</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.62rem">Crash Recovery</div>
<svg viewBox="0 0 340 140" class="sc-svg mt-2">
<rect x="40" y="18" width="100" height="44" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="90" y="44" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Crash</text>
<ScArrow :x1="140" :y1="40" :x2="170" :y2="40" color="#f4c14a" :width="1.5" />
<rect x="170" y="18" width="130" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="235" y="44" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Replay WAL</text>
<ScArrow :x1="235" :y1="62" :x2="235" :y2="84" color="#7dd3fc" :width="1.5" flow />
<rect x="150" y="84" width="170" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="235" y="108" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Rebuild Memtable</text>
</svg>
</div>
</div>

<div v-click class="sc-card teal mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:600">If the server crashes, the memtable is rebuilt by replaying the WAL.</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨WAL⁩ یا ⁨Write-Ahead Log⁩ دوام را قبل از تأیید نوشتن تضمین می‌کند. ⁨Memtable⁩ فقط در حافظه است؛ اگر سرور کرش کند، محتوای آن از بین می‌رود. بنابراین قبل از ⁨Acknowledge⁩ به کلاینت، موتور همان نوشتن را به‌صورت ترتیبی به فایل لاگ روی دیسک می‌چسباند.

بعد از کرش، موتور ⁨WAL⁩ را از ابتدا ⁨Replay⁩ می‌کند و ⁨Memtable⁩ را دوباره می‌سازد. چون لاگ ⁨Append-Only⁩ است، نوشتنش سریع و ترتیبی می‌ماند و با فلسفه‌ی ⁨LSM⁩ هم‌خوان است. بدون ⁨WAL⁩، سرعت حافظه به‌قیمت از دست رفتن داده تمام می‌شد؛ با ⁨WAL⁩ هم سرعت حفظ می‌شود هم دوام.

</div>
-->

---
layout: default
class: sc
section: SSTables
---

<div class="sc-kicker">Immutable Disk Files</div>

# SSTables: Sorted String Tables

<div class="sc-lead" style="font-size: 0.88rem">The durable form of flushed memtable data — sorted once, never rewritten in place.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.62rem">File Layout</div>
<svg viewBox="0 0 340 160" class="sc-svg mt-2">
<rect x="50" y="12" width="240" height="136" rx="12" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.8" />
<text x="170" y="36" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">SSTable</text>
<rect x="70" y="48" width="200" height="24" rx="5" fill="rgba(52,211,153,0.22)" />
<text x="170" y="64" text-anchor="middle" fill="#ecfdf5" style="font-size: 11px">block · k1…k10</text>
<rect x="70" y="78" width="200" height="24" rx="5" fill="rgba(52,211,153,0.18)" />
<text x="170" y="94" text-anchor="middle" fill="#ecfdf5" style="font-size: 11px">block · k11…k20</text>
<rect x="70" y="108" width="200" height="24" rx="5" fill="rgba(52,211,153,0.14)" />
<text x="170" y="124" text-anchor="middle" fill="#ecfdf5" style="font-size: 11px">block · k21…k30</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.62rem">Definition</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color:#a7f3d0">SSTable = Sorted String Table</div>
<div class="sc-card-sub mt-3" style="font-size: 0.84rem; line-height: 1.45">Key-value pairs sorted by key. Written once, never modified.</div>
<div class="mt-4 flex items-center gap-2">
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.15rem 0.55rem">Immutable</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.15rem 0.55rem">Sorted</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.15rem 0.55rem">On Disk</span>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨SSTable⁩ مخفف ⁨Sorted String Table⁩ است: جفت‌های کلید-مقدار که بر اساس کلید مرتب شده‌اند، یک‌بار نوشته می‌شوند و هرگز درجای تغییر نمی‌کنند. وقتی ⁨Memtable⁩ ⁨Flush⁩ می‌شود، خروجی‌اش دقیقاً یک ⁨SSTable⁩ جدید روی دیسک است—فایلی از بلوک‌های مرتب.

تغییرناپذیری پایه‌ی کل طراحی است. چون فایل تغییر نمی‌کند، می‌توان آن را کش کرد، ایندکس پراکنده ساخت، ⁨Bloom Filter⁩ به آن چسباند، و بعداً با ⁨Compaction⁩ چند فایل را ادغام کرد بدون قفل‌گذاری پیچیده‌ی به‌روزرسانی درجا. همه‌ی بهینه‌سازی‌های بعدی ⁨LSM Tree⁩ روی همین فرض ⁨Immutable⁩ سوار می‌شوند؛ بدون آن معماری از هم می‌پاشد.

</div>
-->

---
layout: default
class: sc
section: Write Path
---

<div class="sc-kicker">Acknowledge Fast</div>

# The Write Path: Three Steps to Acknowledge

<div class="sc-lead" style="font-size: 0.88rem">Example: <code style="font-size: 0.9rem">sensor 42 = 21.5</code></div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">1 · WAL</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#bae6fd">Append to WAL</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Sequential write on disk for durability before anything else.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">2 · Memtable</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#99f6e4">Insert in memory</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Place the sorted key-value pair into the active memtable.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.6rem">3 · Ack</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#a7f3d0">Acknowledge client</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Only after WAL and memtable succeed is the write confirmed.</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">No page search. No disk read. No SSTable modification.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر نوشتن را با مثال ⁨sensor 42 = 21.5⁩ قدم‌به‌قدم بگویید. اول: نوشتن را به ⁨WAL⁩ بچسبان—یک ⁨Sequential Write⁩ برای دوام. دوم: همان جفت را در ⁨Memtable⁩ حافظه درج کن تا برای خواندن فوری در دسترس باشد. سوم: تازه به کلاینت ⁨Acknowledge⁩ بده.

کال‌اوت را با تأکید بخوانید: بدون جست‌وجوی صفحه، بدون خواندن دیسک، بدون تغییر ⁨SSTable⁩. این دقیقاً همان چیزی است که ⁨LSM Tree⁩ عمداً از مسیر نوشتن حذف می‌کند. سرعت بالا از همین سادگی می‌آید؛ پیچیدگی سازمان‌دهی به ⁨Flush⁩ و ⁨Compaction⁩ منتقل شده است، نه به مسیر بحرانی تأیید نوشتن.

</div>
-->

---
layout: default
class: sc
section: Flush
---

<div class="sc-kicker">Memtable Lifecycle</div>

# Flushing: Freeze, Swap, Write Sequentially

<div class="sc-lead" style="font-size: 0.88rem">When the memtable hits a size threshold, freeze it and flush a new SSTable.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:800">1 · Threshold</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Memtable reaches tens of MB</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:800">2 · Freeze</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Become read-only frozen memtable</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:800">3 · Swap</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">New empty memtable accepts writes</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:800">4 · Flush</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Write frozen data as one SSTable</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(52,211,153,0.4)">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:800">5 · Truncate WAL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Drop WAL entries for flushed data</div>
</div>
<div v-click class="sc-card gold" style="padding: 0.55rem 0.65rem">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:800">Result</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Large sequential batch write to disk</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چرخه‌ی ⁨Flush⁩ را مرحله‌به‌مرحله توضیح دهید. وقتی ⁨Memtable⁩ به آستانه‌ای در حد ده‌ها مگابایت می‌رسد، منجمد می‌شود و فقط‌خواندنی می‌ماند. هم‌زمان یک ⁨Memtable⁩ خالی جدید جایگزین می‌شود تا نوشتن‌های زنده قطع نشوند—الگوی ⁨Freeze and Swap⁩.

سپس محتوای منجمد به‌صورت یک ⁨SSTable⁩ جدید با یک نوشتن ترتیبی بزرگ روی دیسک می‌رود. بعد از موفقیت ⁨Flush⁩، ورودی‌های مربوط در ⁨WAL⁩ حذف یا کوتاه می‌شوند چون داده حالا روی دیسک پایدار است. نکته‌ی کلیدی: ⁨Flush⁩ خودش یک ⁨Sequential Batch Write⁩ است، نه انبوهی از نوشتن‌های تصادفی—همان مزیتی که از اول دنبالش بودیم.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Immutable Over Time</div>

# Time-Ordered Layers of Immutable Files

<div class="sc-lead" style="font-size: 0.88rem">Each flush adds a new SSTable — newer files can shadow older versions of the same key.</div>

<svg viewBox="0 0 860 220" class="sc-svg mt-2">
<g v-click>
<rect x="40" y="20" width="780" height="48" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="80" y="48" fill="#bae6fd" style="font-size: 13px" font-weight="800">Newest</text>
<text x="430" y="48" text-anchor="middle" fill="#e0f2fe" style="font-size: 13px" font-weight="600">SSTable N · sensor:42 → 21.5</text>
</g>
<g v-click>
<rect x="40" y="84" width="780" height="48" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="80" y="112" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Older</text>
<text x="430" y="112" text-anchor="middle" fill="#ecfdf5" style="font-size: 13px" font-weight="600">SSTable N−1 · sensor:42 → 19.0</text>
</g>
<g v-click>
<rect x="40" y="148" width="780" height="48" rx="10" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.4" />
<text x="80" y="176" fill="#6ee7b7" style="font-size: 13px" font-weight="800">Oldest</text>
<text x="430" y="176" text-anchor="middle" fill="#d1fae5" style="font-size: 13px" font-weight="600">SSTable N−2 · sensor:7 → 14.2</text>
</g>
</svg>

<div v-click class="sc-card teal mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:600">Each SSTable holds the writes from a different window of time.</div>
</div>
<!--
<div dir="rtl" lang="fa">

با گذشت زمان ⁨SSTable⁩ها روی هم انباشته می‌شوند و هر کدام پنجره‌ی زمانی متفاوتی از نوشتن‌ها را نگه می‌دارد. روی اسلاید نسخه‌ی جدیدتر کلید ⁨sensor:42⁩ در فایل تازه‌تر است و نسخه‌ی قدیمی‌تر در فایل قدیمی‌تر باقی مانده—چند نسخه از یک کلید می‌توانند هم‌زمان در فایل‌های مختلف زندگی کنند.

این لایه‌بندی زمانی پیامد مستقیم تغییرناپذیری است: به‌جای بازنویسی مقدار قدیم، مقدار جدید در لایه‌ی جدیدتر نوشته می‌شود. خواندن باید از جدید به قدیم برود تا نسخه‌ی درست را پیدا کند، و ⁨Compaction⁩ بعداً نسخه‌های منسوخ را پاک می‌کند. درک این هم‌زیستی نسخه‌ها برای فهم مسیر خواندن و هزینه‌ی ⁨Read Amplification⁩ ضروری است.

</div>
-->

---
layout: default
class: sc
section: Read Path
---

<div class="sc-kicker">Newest Wins</div>

# The Read Path: Newest to Oldest

<div class="sc-lead" style="font-size: 0.88rem">Search order follows recency — the first match is the current value.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">1 · Active</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#bae6fd">Active Memtable</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Check the live in-memory buffer first for the freshest writes.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">2 · Frozen</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#99f6e4">Frozen Memtables</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Still in RAM, waiting to flush — newer than any on-disk SSTable.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.75rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.6rem">3 · Disk</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#a7f3d0">SSTables · Newest → Oldest</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Walk immutable files from most recent flush to the oldest layer.</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">First match wins — it is the most recent version.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر خواندن از جدید به قدیم است. اول ⁨Memtable⁩ فعال را بگرد؛ اگر کلید آنجا باشد، همان تازه‌ترین نسخه است. بعد ⁨Memtable⁩های منجمد که هنوز ⁨Flush⁩ نشده‌اند—هنوز در حافظه‌اند و از هر ⁨SSTable⁩ روی دیسک جدیدترند. سپس فایل‌های دیسک را از تازه‌ترین به قدیمی‌ترین بررسی کن.

قاعده‌ی طلایی: اولین تطبیق برنده است، چون جدیدترین نسخه است. همین قاعده باعث می‌شود به‌روزرسانی‌ها و حذف‌ها بدون تغییر فایل قدیمی کار کنند—نسخه‌ی جدیدتر نسخه‌ی قدیم را می‌پوشاند. اما اگر کلید قدیمی باشد یا اصلاً وجود نداشته باشد، ممکن است مجبور شوید خیلی از فایل‌ها را لمس کنید؛ این همان ریشه‌ی ⁨Read Amplification⁩ است.

</div>
-->

---
layout: default
class: sc
section: Read Amp
---

<div class="sc-kicker">Primary Weakness</div>

# The Cost: Read Amplification

<div class="sc-lead" style="font-size: 0.88rem">One logical lookup can fan out into many physical file checks.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">One Logical Read</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="120" y="8" width="100" height="28" rx="7" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="170" y="26" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">GET key</text>
<ScArrow :x1="170" :y1="36" :x2="55" :y2="60" color="#fb7185" :width="1.3" />
<ScArrow :x1="170" :y1="36" :x2="135" :y2="60" color="#fb7185" :width="1.3" />
<ScArrow :x1="170" :y1="36" :x2="215" :y2="60" color="#fb7185" :width="1.3" />
<ScArrow :x1="170" :y1="36" :x2="295" :y2="60" color="#fb7185" :width="1.3" />



<rect x="20" y="60" width="70" height="28" rx="6" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="55" y="78" text-anchor="middle" fill="#bae6fd" style="font-size: 10px">MT</text>
<rect x="100" y="60" width="70" height="28" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="135" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">SST1</text>
<rect x="180" y="60" width="70" height="28" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="215" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">SST2</text>
<rect x="260" y="60" width="70" height="28" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="295" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">SST3</text>
<ScArrow :x1="55" :y1="88" :x2="55" :y2="108" color="#fb7185" :width="1.2" dashed />
<ScArrow :x1="135" :y1="88" :x2="135" :y2="108" color="#fb7185" :width="1.2" dashed />
<ScArrow :x1="215" :y1="88" :x2="215" :y2="108" color="#fb7185" :width="1.2" dashed />
<ScArrow :x1="295" :y1="88" :x2="295" :y2="108" color="#fb7185" :width="1.2" dashed />
<text x="170" y="130" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">many physical reads</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.75rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Definition</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#fecaca">Read Amplification</div>
<div class="sc-card-sub mt-3" style="font-size: 0.84rem; line-height: 1.45">Physical reads required per single logical read.</div>
<div class="sc-card-sub mt-3" style="font-size: 0.8rem; line-height: 1.4; color:#fca5a5">Primary weakness of LSM Trees compared with B-Trees.</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">If the key is old or absent, the engine may scan many SSTables.</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Read Amplification⁩ یعنی تعداد خواندن‌های فیزیکی لازم برای یک خواندن منطقی. در ⁨LSM Tree⁩ یک ⁨GET⁩ ممکن است به بررسی ⁨Memtable⁩ و چندین ⁨SSTable⁩ منجر شود. اگر کلید تازه باشد زود پیدا می‌شود؛ اگر قدیمی باشد یا اصلاً وجود نداشته باشد، موتور ممکن است بسیاری از فایل‌ها را لمس کند تا مطمئن شود چیزی از دست نداده.

این ضعف اصلی ⁨LSM Trees⁩ نسبت به ⁨B-Trees⁩ است؛ جایی که یک مسیر کوتاه صفحه‌ای معمولاً کافی است. به همین دلیل بهینه‌سازی‌هایی مثل ⁨Sparse Index⁩، ⁨Bloom Filter⁩ و ⁨Block Cache⁩ وجود دارند—نه برای تغییر ایده‌ی اصلی، بلکه برای مهار همین ⁨Read Amplification⁩ قبل از اینکه در مقیاس بزرگ مسیر خواندن را فلج کند.

</div>
-->

---
layout: default
class: sc
section: Sparse Index
---

<div class="sc-kicker">Optimization 1</div>

# Optimization 1: The Sparse Index

<div class="sc-lead" style="font-size: 0.88rem">Index only the first key of each block — sorted order does the rest.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.62rem">SSTable Blocks</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="20" y="20" width="90" height="50" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="65" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Block 1</text>
<text x="65" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">first: k1</text>
<rect x="125" y="20" width="90" height="50" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="170" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Block 2</text>
<text x="170" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">first: k11</text>
<rect x="230" y="20" width="90" height="50" rx="8" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="1.8" />
<text x="275" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Block 3</text>
<text x="275" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">first: k21</text>
<ScArrow :x1="275" :y1="70" :x2="275" :y2="100" color="#7dd3fc" :width="1.6" flow />
<rect x="210" y="100" width="120" height="32" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="270" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">jump to block</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.62rem">Sparse Index</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Stores first key per block</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Fits easily in memory</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Avoids full-file scans</div>
</div>
</div>
</div>

<div v-click class="sc-card teal mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:600">Because keys are sorted, one index lookup narrows the search to a single block.</div>
</div>
<!--
<div dir="rtl" lang="fa">

اولین بهینه‌سازی ⁨Sparse Index⁩ است. چون کلیدهای داخل ⁨SSTable⁩ مرتب‌اند، نیازی نیست برای هر کلید یک مدخل ایندکس نگه دارید. کافی است فقط اولین کلید هر بلوک را در ایندکس ذخیره کنید. با یک جست‌وجو در این ایندکس پراکنده، موتور مستقیماً به بلوک نامزد می‌پرد و بقیه‌ی فایل را اسکن نمی‌کند.

⁨Sparse Index⁩ معمولاً کوچک است و راحت در حافظه جا می‌شود. بدون آن، پیدا کردن یک کلید می‌توانست به خواندن تقریباً کل فایل منجر شود. با مرتب بودن کلیدها، یک پرش ایندکسی جست‌وجو را به یک بلوک محدود می‌کند و بخش بزرگی از ⁨Read Amplification⁩ داخل هر فایل را حذف می‌کند—پایه برای بهینه‌سازی‌های بعدی.

</div>
-->

---
layout: default
class: sc
section: Bloom
---

<div class="sc-kicker">Optimization 2</div>

# Optimization 2: Bloom Filters

<div class="sc-lead" style="font-size: 0.88rem">Probabilistic set membership — skip files that definitely do not contain the key.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.62rem">Per-SSTable Bitmap</div>
<svg viewBox="0 0 340 130" class="sc-svg mt-2">
<rect x="30" y="20" width="120" height="90" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="90" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">SSTable</text>
<text x="90" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">data blocks</text>
<ScArrow :x1="150" :y1="65" :x2="180" :y2="65" color="#7dd3fc" :width="1.5" />
<rect x="180" y="20" width="130" height="90" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="245" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Bloom Filter</text>
<text x="245" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">bitmap · hashes</text>
<text x="245" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">tiny · in memory</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Two Outcomes</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.8rem; color:#a7f3d0">Definitely NOT present → skip file</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.8rem; color:#fde68a">MAYBE present → read to confirm</div>
</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">False positives possible. False negatives impossible.</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Bloom Filter⁩ یک ساختار احتمالاتی عضویت مجموعه است که به هر ⁨SSTable⁩ وصل می‌شود. قبل از باز کردن فایل می‌پرسد: آیا این کلید ممکن است داخل باشد؟ دو جواب دارد. اگر بگوید قطعاً نیست، کل فایل را رد می‌کنید—بدون هیچ خواندن دیسک. اگر بگوید شاید باشد، باید فایل را بخوانید تا تأیید کنید.

ضمانت یک‌طرفه را تأکید کنید: ⁨False Positive⁩ ممکن است، اما ⁨False Negative⁩ غیرممکن است. یعنی هرگز کلیدی که واقعاً هست را به‌اشتباه «نیست» اعلام نمی‌کند؛ حداکثر گاهی فایل اضافی را باز می‌کنید. همین ویژگی بیشتر خواندن‌های بیهوده را حذف می‌کند و ⁨Read Amplification⁩ را مخصوصاً برای کلیدهای غایب به‌شدت کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Cache
---

<div class="sc-kicker">Optimization 3</div>

# Optimization 3: The Block Cache

<div class="sc-lead" style="font-size: 0.88rem">Keep hot SSTable blocks in RAM so repeated reads never hit disk again.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.62rem">Hot Blocks in Memory</div>
<svg viewBox="0 0 340 150" class="sc-svg mt-2">
<rect x="30" y="20" width="130" height="110" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="95" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Block Cache</text>
<rect x="50" y="62" width="90" height="22" rx="5" fill="rgba(125,211,252,0.28)" />
<text x="95" y="77" text-anchor="middle" fill="#e0f2fe" style="font-size: 10px">hot block A</text>
<rect x="50" y="90" width="90" height="22" rx="5" fill="rgba(125,211,252,0.2)" />
<text x="95" y="105" text-anchor="middle" fill="#e0f2fe" style="font-size: 10px">hot block B</text>
<ScArrow :x1="160" :y1="75" :x2="190" :y2="75" color="#34d399" :width="1.5" />
<rect x="190" y="40" width="120" height="80" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="250" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Disk SSTables</text>
<text x="250" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">cold blocks only</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.62rem">Effect</div>
<div class="sc-card-title mt-3" style="font-size: 1rem; color:#a7f3d0">Serve repeats from RAM</div>
<div class="sc-card-sub mt-3" style="font-size: 0.84rem; line-height: 1.45">Frequently accessed blocks stay pinned in the cache; subsequent lookups avoid another disk round-trip.</div>
<div class="sc-card-sub mt-3" style="font-size: 0.8rem; line-height: 1.4">Works with sparse indexes and Bloom filters as the final latency shield.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سومین بهینه‌سازی ⁨Block Cache⁩ است. حتی با ⁨Sparse Index⁩ و ⁨Bloom Filter⁩، بعضی بلوک‌های داغ بارها خوانده می‌شوند. ⁨Block Cache⁩ این بلوک‌های پرتکرار را در حافظه نگه می‌دارد تا خواندن‌های بعدی از ⁨RAM⁩ سرو شوند، نه از دیسک.

اثر عملی را بگویید: برای کلیدهای محبوب و بازه‌های پرترافیک، تأخیر خواندن به سطح حافظه نزدیک می‌شود و ⁨Read Amplification⁩ فیزیکی عملاً ناپدید می‌شود. این سه بهینه‌سازی با هم کار می‌کنند: ایندکس پراکنده محل را تنگ می‌کند، ⁨Bloom Filter⁩ فایل‌های نامربوط را حذف می‌کند، و کش بلوک تکرار را ارزان می‌کند. ضعف خواندن ⁨LSM⁩ با مهندسی لایه‌ای مهار می‌شود، نه با بازگشت به نوشتن درجا.

</div>
-->

---
layout: default
class: sc
section: Mutations
---

<div class="sc-kicker">Append Semantics</div>

# Updates and Deletes: Still Just Writes

<div class="sc-lead" style="font-size: 0.88rem">No in-place mutation — newer values and tombstones shadow older data.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.62rem">Update</div>
<svg viewBox="0 0 320 120" class="sc-svg mt-2">
<rect x="20" y="16" width="280" height="36" rx="8" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="160" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Memtable · k → new value</text>
<ScArrow :x1="160" :y1="52" :x2="160" :y2="68" color="#93a6bd" :width="1.3" dashed />
<rect x="20" y="68" width="280" height="36" rx="8" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="160" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Older SSTable · k → old value (ignored)</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.62rem">Delete</div>
<svg viewBox="0 0 320 120" class="sc-svg mt-2">
<rect x="20" y="16" width="280" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="160" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Memtable · k → tombstone</text>
<ScArrow :x1="160" :y1="52" :x2="160" :y2="68" color="#93a6bd" :width="1.3" dashed />
<rect x="20" y="68" width="280" height="36" rx="8" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="160" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Older SSTable · k → value (masked)</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Nothing is ever modified or removed in place.</div>
</div>
<!--
<div dir="rtl" lang="fa">

به‌روزرسانی و حذف در ⁨LSM Tree⁩ هنوز فقط نوشتن‌اند. برای ⁨Update⁩، مقدار جدید را در ⁨Memtable⁩ می‌نویسید؛ مقدار قدیمی در ⁨SSTable⁩ قدیمی‌تر می‌ماند و خواندن از جدید به قدیم آن را نادیده می‌گیرد. برای ⁨Delete⁩، به‌جای پاک کردن فیزیکی، یک نشانه‌ی ⁨Tombstone⁩ می‌نویسید که مقدار قدیمی را می‌پوشاند.

جمله‌ی کلیدی: هیچ چیز هرگز درجای تغییر یا حذف نمی‌شود. این سادگی مسیر نوشتن را حفظ می‌کند، اما معنایش این است که داده‌ی حذف‌شده فوراً از دیسک محو نمی‌شود. ⁨Tombstone⁩ها و نسخه‌های قدیمی تا زمان ⁨Compaction⁩ باقی می‌مانند—موضوعی که در اسلاید بعدی هزینه‌اش را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Tombstones
---

<div class="sc-kicker">Soft Deletes</div>

# Tombstones: Deleted Data That Lingers

<div class="sc-lead" style="font-size: 0.88rem">A delete marker must outlive older versions until compaction can safely drop them.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem">Tombstone Shadows Older Values</div>
<svg viewBox="0 0 340 140" class="sc-svg mt-2">
<rect x="40" y="16" width="260" height="36" rx="8" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="1.6" />
<text x="170" y="38" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">tombstone · key k</text>
<rect x="40" y="62" width="260" height="28" rx="7" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="170" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">older value v2</text>
<rect x="40" y="98" width="260" height="28" rx="7" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
<text x="170" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">older value v1</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.62rem">Operational Cost</div>
<div class="sc-list mt-3" style="gap: 0.4rem">
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Deleted data still occupies space</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Reads may inspect tombstones</div>
<div class="item" style="padding: 0.4rem 0.55rem 0.4rem 1.65rem !important; font-size: 0.82rem">Cleanup waits for compaction</div>
</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Frequent deletes accumulate tombstones and slow down reads until compaction cleans them up.</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Tombstone⁩ یعنی داده‌ی حذف‌شده‌ای که هنوز روی دیسک مانده. نشانه‌ی حذف بالای نسخه‌های قدیمی‌تر می‌نشیند و تا وقتی ⁨Compaction⁩ آن‌ها را ایمن پاک کند باید زنده بماند؛ وگرنه ممکن است بعد از حذف، یک نسخه‌ی قدیمی دوباره «زنده» دیده شود.

هزینه‌ی عملیاتی را روشن کنید: حذف‌های پرتکرار ⁨Tombstone⁩ها را انباشته می‌کنند، فضا اشغال می‌ماند، و مسیر خواندن ممکن است با نشانه‌های حذف بیشتری روبه‌رو شود تا وقتی ⁨Compaction⁩ پاک‌سازی کند. پس حذف در ⁨LSM⁩ فوری و رایگان نیست—یک نوشتن سریع است با بدهی تأخیری روی فضا و خواندن. مدیریت این بدهی بخش جدایی‌ناپذیر بهره‌برداری از موتورهای ⁨LSM⁩ است.

</div>
-->

---
layout: default
class: sc
section: Compaction
---

<div class="sc-kicker">Background Merge</div>

# Compaction: Merging Sorted Files

<div class="sc-lead" style="font-size: 0.88rem">Merge-sort style rewrite: keep the newest version, drop obsolete data safely.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; margin-bottom: 0.4rem; border-color: rgba(52,211,153,0.35)">
<div style="font-size: 0.72rem; color:#6ee7b7; font-weight:700">SSTable A · oldest</div>
<div style="font-size: 0.8rem; color:#eaf0f8; margin-top: 0.2rem"><code>k1:v1, k2:v1</code></div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; margin-bottom: 0.4rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.72rem; color:#a7f3d0; font-weight:700">SSTable B</div>
<div style="font-size: 0.8rem; color:#eaf0f8; margin-top: 0.2rem"><code>k1:v2, k3:v1</code></div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.72rem; color:#bae6fd; font-weight:700">SSTable C · newest</div>
<div style="font-size: 0.8rem; color:#eaf0f8; margin-top: 0.2rem"><code>k2:tombstone, k4:v1</code></div>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.62rem">Merged Result</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color:#a7f3d0"><code>k1:v2, k3:v1, k4:v1</code></div>
<div class="sc-card-sub mt-3" style="font-size: 0.78rem; line-height: 1.45">Keep only the newest version of each key.</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">Drop a tombstone only when no older file still holds that key.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Compaction⁩ مثل ادغام مرتب‌سازی عمل می‌کند. سه فایل را با هم ببینید: در ⁨A⁩ قدیمی‌ترین، ⁨k1:v1⁩ و ⁨k2:v1⁩؛ در ⁨B⁩ نسخه‌ی جدیدتر ⁨k1:v2⁩ و ⁨k3:v1⁩؛ در ⁨C⁩ تازه‌ترین، ⁨Tombstone⁩ برای ⁨k2⁩ و ⁨k4:v1⁩. نتیجه‌ی ادغام: ⁨k1:v2⁩، ⁨k3:v1⁩، ⁨k4:v1⁩ — ⁨k2⁩ حذف شده چون ⁨Tombstone⁩ جدیدتر همه‌ی نسخه‌های قدیمی‌تر را پوشاند.

قواعد را بگویید: فقط جدیدترین نسخه را نگه دار؛ ⁨Tombstone⁩ را فقط وقتی دور بینداز که دیگر هیچ فایل قدیمی‌تری آن کلید را نداشته باشد. اگر زودتر دورش بیندازید، ممکن است مقدار قدیمی دوباره ظاهر شود. این قانون ایمنی قلب درست‌بودن حذف در ⁨LSM Tree⁩ است.

</div>
-->

---
layout: default
class: sc
section: Why Compact
---

<div class="sc-kicker">Benefits &amp; Cost</div>

# Three Purposes of Compaction

<div class="sc-lead" style="font-size: 0.88rem">Compaction is unpaid debt collection — necessary, and never free.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">1 · Reads</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#bae6fd">Fewer files to check</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Merging shrinks the set of SSTables a lookup may visit.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.6rem">2 · Space</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#a7f3d0">Reclaim disk space</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Drop outdated versions and safely expired tombstones.</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(94,234,212,0.5); color:#99f6e4">3 · Order</div>
<div class="sc-card-title mt-3" style="font-size: 0.95rem; color:#99f6e4">Keep data organized</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">As the dataset grows, merges preserve a manageable layout.</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Compaction consumes disk bandwidth and CPU, and competes with live traffic for I/O.</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه هدف ⁨Compaction⁩ را جدا کنید. اول: تعداد فایل‌هایی که خواندن باید بررسی کند کم می‌شود و ⁨Read Amplification⁩ فروکش می‌کند. دوم: فضای دیسک از نسخه‌های منسوخ و ⁨Tombstone⁩های قابل‌حذف پس گرفته می‌شود و ⁨Space Amplification⁩ کاهش می‌یابد. سوم: با رشد داده، ادغام‌ها چیدمان را قابل مدیریت نگه می‌دارند.

اما هزینه را هم بگویید: ⁨Compaction⁩ پهنای باند دیسک و پردازنده مصرف می‌کند و با ترافیک زنده بر سر ⁨I/O⁩ رقابت می‌کند. پس یک کار پس‌زمینه‌ی رایگان نیست؛ تنظیم شدت و زمان‌بندی آن بخش حیاتی بهره‌برداری است. بدون ⁨Compaction⁩ موتور تند می‌نویسد ولی به‌تدریج در خواندن و فضا خفه می‌شود.

</div>
-->

---
layout: default
class: sc
section: Strategies
---

<div class="sc-kicker">Strategy Choice</div>

# Two Compaction Strategies

<div class="sc-lead" style="font-size: 0.88rem">Size-tiered favors write throughput; leveled favors predictable reads and space.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">Size-Tiered · Cassandra default</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="10" y="18" width="40" height="28" rx="5" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<rect x="58" y="18" width="40" height="28" rx="5" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<rect x="106" y="18" width="40" height="28" rx="5" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<rect x="154" y="18" width="40" height="28" rx="5" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<ScArrow :x1="194" :y1="32" :x2="214" :y2="32" color="#f4c14a" :width="1.5" flow />
<rect x="214" y="12" width="90" height="40" rx="7" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" />
<text x="259" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">larger file</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">~4 similar-size files → one larger file</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35; color:#a7f3d0">Pros: few rewrites · high write throughput</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35; color:#fecaca">Cons: key in many files · ~2× temp disk</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.6rem">Leveled · LevelDB / RocksDB default</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="8" width="280" height="18" rx="4" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
<text x="160" y="21" text-anchor="middle" fill="#bae6fd" style="font-size: 10px" font-weight="700">L0 · overlapping</text>
<rect x="20" y="34" width="80" height="18" rx="4" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
<rect x="110" y="34" width="80" height="18" rx="4" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
<rect x="200" y="34" width="100" height="18" rx="4" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
<text x="160" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">L1+ non-overlapping · ~10× larger each level</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">One file merges into overlapping next-level files</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35; color:#a7f3d0">Pros: ≤1 SST / level below L0 · better space</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35; color:#fecaca">Cons: higher write amplification</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو استراتژی ⁨Compaction⁩ را مقابل هم بگذارید. در ⁨Size-Tiered Compaction⁩—پیش‌فرض ⁨Cassandra⁩—فایل‌های هم‌اندازه گروه می‌شوند و حدود چهار فایل در یک فایل بزرگ‌تر ادغام می‌شوند. مزیت: بازنویسی کم و توان نوشتن بالا. ضرر: یک کلید ممکن است در چند فایل باشد و موقتاً حدود دو برابر فضای دیسک لازم شود.

در ⁨Leveled Compaction⁩—پیش‌فرض ⁨LevelDB⁩ و ⁨RocksDB⁩—سطح ⁨L0⁩ بازه‌های هم‌پوشان دارد، ولی از ⁨L1⁩ به بعد بازه‌ها غیرهم‌پوشان‌اند و هر سطح تقریباً ده برابر بزرگ‌تر است. یک فایل با فایل‌های هم‌پوشان سطح بعد ادغام می‌شود. مزیت: زیر ⁨L0⁩ حداکثر یک ⁨SSTable⁩ در هر سطح برای یک کلید و بهره‌وری فضای بهتر. ضرر: ⁨Write Amplification⁩ بالاتر. خلاصه: ⁨Size-Tiered⁩ برای توان نوشتن؛ ⁨Leveled⁩ برای خواندن و فضا.

</div>
-->

---
layout: default
class: sc
section: Triangle
---

<div class="sc-kicker">Fundamental Trade-off</div>

# The Amplification Triangle

<div class="sc-lead" style="font-size: 0.88rem">Write, read, and space amplification pull against each other — pick the balance.</div>

<svg viewBox="0 0 860 240" class="sc-svg mt-1">
<g v-click>
<polygon points="430,28 210,210 650,210" fill="rgba(244,193,74,0.06)" stroke="#f4c14a" stroke-width="1.6" />
</g>
<g v-click>
<circle cx="430" cy="40" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="1.6" />
<text x="430" y="36" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">Write</text>
<text x="430" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 10px">Amp</text>
<text x="430" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">bytes written per app byte</text>
</g>
<g v-click>
<circle cx="220" cy="210" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="1.6" />
<text x="220" y="206" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">Read</text>
<text x="220" y="220" text-anchor="middle" fill="#fecaca" style="font-size: 10px">Amp</text>
<text x="95" y="210" text-anchor="end" fill="#93a6bd" style="font-size: 11px">files / reads</text>
<text x="95" y="224" text-anchor="end" fill="#93a6bd" style="font-size: 11px">per value</text>
</g>
<g v-click>
<circle cx="640" cy="210" r="28" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="1.6" />
<text x="640" y="206" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">Space</text>
<text x="640" y="220" text-anchor="middle" fill="#fecaca" style="font-size: 10px">Amp</text>
<text x="765" y="210" fill="#93a6bd" style="font-size: 11px">extra disk</text>
<text x="765" y="224" fill="#93a6bd" style="font-size: 11px">beyond live data</text>
</g>
</svg>

<div v-click class="sc-card gold mt-1" style="padding: 0.45rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">Improving one worsens another. Tuning is choosing the right balance.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مثلث ⁨Amplification⁩ سه رأس دارد. ⁨Write Amplification⁩: چند بایت واقعاً روی دیسک نوشته می‌شود به ازای هر بایتی که برنامه می‌نویسد. ⁨Read Amplification⁩: چند فایل یا خواندن برای رسیدن به یک مقدار لازم است. ⁨Space Amplification⁩: چقدر فضای دیسک اضافه فراتر از داده‌ی زنده اشغال شده است.

قانون بنیادی: بهتر کردن یکی معمولاً دیگری را بدتر می‌کند. مثلاً ⁨Leveled Compaction⁩ خواندن و فضا را بهتر می‌کند ولی نوشتن را گران‌تر؛ ⁨Size-Tiered⁩ برعکس تمایل دارد. تنظیم ⁨LSM Tree⁩ یعنی انتخاب تعادل درست برای بار کاری‌تان، نه مینیمم‌کردن هم‌زمان هر سه رأس—چون آن نقطه‌ی جادویی وجود ندارد.

</div>
-->

---
layout: default
class: sc
section: Takeaway
---

<div class="sc-kicker">Range · Compare · Decide</div>

# Range Queries, Trade-offs, and Where LSM Trees Win

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.6rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip teal" style="font-size: 0.58rem">Range Queries</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.35">One iterator per source; merge by smallest key; newest version wins.</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.5rem">
<table class="sc-table flat" style="font-size: 0.62rem">
<thead>
<tr><th>Aspect</th><th>B-Tree</th><th>LSM</th></tr>
</thead>
<tbody>
<tr><td>Writes</td><td style="color:#fecaca">in-place / random</td><td style="color:#a7f3d0">sequential append</td></tr>
<tr><td>Key location</td><td>one place</td><td>many versions / files</td></tr>
<tr><td>Point reads</td><td style="color:#a7f3d0">few pages</td><td style="color:#fde68a">may fan out</td></tr>
<tr><td>Range</td><td style="color:#a7f3d0">leaf chain</td><td>multi-iterator merge</td></tr>
<tr><td>Deletes</td><td>in-place / free</td><td style="color:#fecaca">tombstones</td></tr>
<tr><td>Compression</td><td>page-level</td><td style="color:#a7f3d0">immutable-friendly</td></tr>
<tr><td>Background</td><td>light</td><td style="color:#fde68a">compaction</td></tr>
<tr><td>Best fit</td><td>read-heavy</td><td style="color:#a7f3d0">write-heavy</td></tr>
</tbody>
</table>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.6rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.58rem">Adoption</div>
<div class="sc-card-sub mt-2" style="font-size: 0.7rem; line-height: 1.45">LevelDB · RocksDB · Cassandra · ScyllaDB · HBase · MyRocks · TiKV · Pebble (CockroachDB)</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">B-Trees for read-heavy predictable latency. LSM Trees for write-heavy logs, metrics, messaging, and event data.</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی نهایی را سه‌لایه بگویید. برای ⁨Range Query⁩، از هر منبع—⁨Memtable⁩ و ⁨SSTable⁩ها—یک ⁨Iterator⁩ می‌سازید، با کوچک‌ترین کلید ادغام می‌کنید، و باز هم نسخه‌ی جدیدتر برنده است. ماتریس مقایسه را مرور کنید: ⁨B-Tree⁩ نوشتن درجای تصادفی و خواندن نقطه‌ای کم‌هزینه؛ ⁨LSM Tree⁩ نوشتن ترتیبی، نسخه‌های متعدد، ⁨Tombstone⁩، و ⁨Compaction⁩ پس‌زمینه.

پذیرش واقعی را نام ببرید: ⁨LevelDB⁩، ⁨RocksDB⁩، ⁨Cassandra⁩، ⁨ScyllaDB⁩، ⁨HBase⁩، ⁨MyRocks⁩، ⁨TiKV⁩، و ⁨Pebble⁩ در ⁨CockroachDB⁩. قاعده‌ی تصمیم: ⁨B-Trees⁩ برای بار خواندن‌سنگین با تأخیر قابل پیش‌بینی؛ ⁨LSM Trees⁩ برای لاگ‌ها، متریک‌ها، پیام‌رسانی و داده‌ی رویدادی نوشتن‌سنگین. تا جلسه‌ی بعد موفق باشید.

</div>
-->
