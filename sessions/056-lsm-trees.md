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

سلام، خوش اومدید به جلسه‌ی پنجاه‌وششم. امروز LSM Trees، یا Log-Structured Merge Trees. اینکه دیتابیس‌های نوشتن‌محور چطور میلیون‌ها نوشتن در ثانیه رو تحمل می‌کنن.

این‌ور B-tree رو می‌بینید که آپدیت درجای صفحه رو توی نقطه‌های پراکنده‌ی دیسک انجام می‌ده. یعنی random I/O. اون‌ور الگوی LSM است. نوشتن‌های ترتیبی به حافظه، بعد دسته‌های مرتب بزرگ روی دیسک. گلوگاه نوشتنِ آپدیت درجا، انگیزه‌ی طراحی append-only است.

حدود دوازده تا پانزده دقیقه وقت داریم. مسیر نوشتن و خوندن، memtable، WAL، SSTable، compaction، و مثلث amplification رو مرور می‌کنیم تا بفهمید چرا موتورهای نوشتن‌سنگین رفتن سراغ این معماری.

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

سناریوی واقعی رو باز کن. یه پلتفرم IoT با میلیون‌ها سنسور و صدها هزار نوشتن در ثانیه. توی B-tree هر آپدیت باید صفحه‌ی درست رو پیدا کنه و همون صفحه رو درجا عوض کنه. کلید سنسورها معمولاً به صفحه‌های کاملاً متفاوت دیسک می‌خورن. نتیجه‌ش انبوهی از نوشتن‌های کوچک و تصادفیه.

callout رو تأکید کن. random writeها خیلی کندتر از sequential writeها هستن. نه فقط روی HDD، حتی روی SSD هم این اختلاف معناداره. وقتی حجم نوشتن بالا می‌ره، همین پراکندگی آپدیت درجای صفحه گلوگاه اصلی سیستم می‌شه و معماری دیگه‌ای لازم می‌شه.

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

ایده‌ی مرکزی LSM tree یه وارونگی طراحیه. توی B-tree مسیر اینه: صفحه‌ی درست رو پیدا کنید، درجا عوضش کنید، دوباره بنویسید. توی LSM tree مسیر عوض می‌شه. داده رو بچسبونید به انتهای فایل، نوشتن ترتیبی، و سازمان‌دهی رو بسپار به کار پس‌زمینه.

بینش کلیدی رو با مکث بگو. random write رو تبدیل کنید به sequential write. همین trade-off تعریف‌کننده‌ی LSM tree است. نوشتن سریع و ارزون می‌شه. هزینه‌ی سازمان‌دهی، خوندن و فضای دیسک رو بعداً با compaction و بهینه‌سازی‌ها مدیریت می‌کنیم. همه‌ی معماری بعدی از همین ایده‌ی ساده میاد.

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

معماری LSM tree سه جزء اصلی داره که با هم کار می‌کنن. memtable توی حافظه کلیدها رو مرتب نگه می‌داره و همه‌ی نوشتن‌های تازه اول اونجا فرود میان. write-ahead log روی دیسک، نوشتن‌های ترتیبی و append-only رو برای durability ثبت می‌کنه تا بعد از کرش بشه حافظه رو دوباره ساخت.

SSTableها فایل‌های مرتب و تغییرناپذیر روی دیسکن. هر بار flush یه فایل جدید می‌سازه. کنار اینا compaction به عنوان فرایند پس‌زمینه فایل‌ها رو ادغام می‌کنه، نسخه‌های قدیمی رو جمع می‌کنه و فضای دیسک رو پس می‌گیره. این چهار قطعه با هم مسیر نوشتن سریع و سازمان‌دهی تدریجی رو ممکن می‌کنن.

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

memtable بافر مرتب توی حافظه‌ست. همه‌ی نوشتن‌های ورودی اول اینجا فرود میان. لازم نیست صفحه‌ی دیسک رو پیدا کنید. معمولاً با skip list یا درخت متوازن پیاده می‌شه تا درج و جستجوی کلید توی RAM سریع بمونه و ترتیب کلیدها همیشه حفظ بشه.

مرتب بودن حیاتیه، چون وقتی memtable پر شد، می‌تونید کل محتوا رو با یه نوشتن ترتیبی بزرگ به صورت SSTable روی دیسک بریزید. اگه بافر نامرتب بود، خود flush به sort پرهزینه نیاز داشت. پس memtable هم مسیر نوشتن رو سبک می‌کنه هم مسیر flush رو ترتیبی نگه می‌داره. ستون فقرات لایه‌ی حافظه توی LSM tree همینه‌ست.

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

WAL، یا write-ahead log، دوام رو قبل از تأیید نوشتن تضمین می‌کنه. memtable فقط توی حافظه‌ست. اگه سرور کرش کنه، محتواش از بین می‌ره. پس قبل از acknowledge به client، موتور همون نوشتن رو به‌صورت ترتیبی به فایل log روی دیسک می‌چسبونه.

بعد از کرش، موتور WAL رو از اول replay می‌کنه و memtable رو دوباره می‌سازه. چون log، append-only است، نوشتنش سریع و ترتیبی می‌مونه و با فلسفه‌ی LSM جورِ. بدون WAL، سرعت حافظه به‌قیمت از دست رفتن داده تموم می‌شد. با WAL هم سرعت می‌مونه هم durability.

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

SSTable مخفف Sorted String Table است. جفت‌های کلید-مقدار که بر اساس کلید مرتب شدن، یه بار نوشته می‌شن و هیچ‌وقت درجا عوض نمی‌شن. وقتی memtable flush می‌شه، خروجی‌ش دقیقاً یه SSTable جدید روی دیسکه. فایلی از بلوک‌های مرتب.

تغییرناپذیری پایه‌ی کل طراحیه. چون فایل عوض نمی‌شه، می‌تونید کشش کنید، sparse index بسازید، bloom filter بهش بچسبونید، و بعداً با compaction چند فایل رو ادغام کنید بدون قفل‌گذاری پیچیده‌ی آپدیت درجا. همه‌ی بهینه‌سازی‌های بعدی LSM tree روی همین فرض immutable سوار می‌شن. بدون اون معماری از هم می‌پاشه.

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

مسیر نوشتن رو با مثال sensor 42 برابر 21.5 قدم‌به‌قدم بگو. اول: نوشتن رو بچسبونید به WAL. یه sequential write برای durability. دوم: همون جفت رو توی memtable حافظه درج کنید تا برای خوندن فوری در دسترس باشه. سوم: تازه به client acknowledge بدید.

callout رو با تأکید بخون. بدون جستجوی صفحه، بدون خوندن دیسک، بدون تغییر SSTable. دقیقاً همون چیزیه که LSM tree عمداً از مسیر نوشتن حذف می‌کنه. سرعت بالا از همین سادگی میاد. پیچیدگی سازمان‌دهی رفته به flush و compaction، نه به مسیر بحرانی تأیید نوشتن.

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

چرخه‌ی flush رو مرحله‌به‌مرحله توضیح بده. وقتی memtable به آستانه‌ای در حد ده‌ها مگابایت می‌رسه، منجمد می‌شه و فقط‌خواندنی می‌مونه. هم‌زمان یه memtable خالی جدید جاش رو می‌گیره تا نوشتن‌های زنده قطع نشن. الگوی freeze and swap.

بعد محتوای منجمد به‌صورت یه SSTable جدید با یه نوشتن ترتیبی بزرگ می‌ره روی دیسک. بعد از موفقیت flush، ورودی‌های مربوط توی WAL حذف یا کوتاه می‌شن، چون داده حالا روی دیسک پایداره. نکته‌ی کلیدی: خود flush یه sequential batch write است، نه انبوهی از نوشتن‌های تصادفی. همون مزیتی که از اول دنبالش بودیم.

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

با گذشت زمان SSTableها روی هم انباشته می‌شن و هر کدوم پنجره‌ی زمانی متفاوتی از نوشتن‌ها رو نگه می‌داره. روی اسلاید نسخه‌ی جدیدتر کلید sensor:42 توی فایل تازه‌تره و نسخه‌ی قدیمی‌تر توی فایل قدیمی‌تر مونده. چند نسخه از یه کلید می‌تونن هم‌زمان توی فایل‌های مختلف زندگی کنن.

این لایه‌بندی زمانی پیامد مستقیم تغییرناپذیریه. به‌جای بازنویسی مقدار قدیم، مقدار جدید توی لایه‌ی جدیدتر نوشته می‌شه. خوندن باید از جدید به قدیم بره تا نسخه‌ی درست رو پیدا کنه، و compaction بعداً نسخه‌های منسوخ رو پاک می‌کنه. فهم این هم‌زیستی نسخه‌ها برای مسیر خوندن و هزینه‌ی read amplification لازمه.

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

مسیر خوندن از جدید به قدیمه. اول memtable فعال رو بگرد. اگه کلید اونجا باشه، همون تازه‌ترین نسخه‌ست. بعد memtableهای منجمد که هنوز flush نشدن. هنوز توی حافظه‌ان و از هر SSTable روی دیسک جدیدترن. بعد فایل‌های دیسک رو از تازه‌ترین به قدیمی‌ترین بررسی کنید.

قاعده‌ی طلایی: اولین تطبیق برنده‌ست، چون جدیدترین نسخه‌ست. همین قاعده باعث می‌شه آپدیت‌ها و حذف‌ها بدون تغییر فایل قدیمی کار کنن. نسخه‌ی جدیدتر، نسخه‌ی قدیم رو می‌پوشونه. ولی اگه کلید قدیمی باشه یا اصلاً وجود نداشته باشه، ممکنه مجبور شید خیلی از فایل‌ها رو لمس کنید. ریشه‌ی read amplification همینه‌ست.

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

Read amplification یعنی تعداد خوندن‌های فیزیکی لازم برای یه خوندن منطقی. توی LSM tree یه GET ممکنه به بررسی memtable و چندین SSTable منجر بشه. اگه کلید تازه باشه زود پیدا می‌شه. اگه قدیمی باشه یا اصلاً وجود نداشته باشه، موتور ممکنه خیلی از فایل‌ها رو لمس کنه تا مطمئن بشه چیزی از دست نداده.

این ضعف اصلی LSM treeها نسبت به B-tree است، جایی که یه مسیر کوتاه صفحه‌ای معمولاً کافیه. برای همین بهینه‌سازی‌هایی مثل sparse index، bloom filter و block cache وجود دارن. نه برای عوض کردن ایده‌ی اصلی، برای مهار همین read amplification قبل از اینکه توی مقیاس بزرگ مسیر خوندن رو فلج کنه.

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

اولین بهینه‌سازی sparse index است. چون کلیدهای داخل SSTable مرتب‌ان، لازم نیست برای هر کلید یه مدخل ایندکس نگه دارید. کافیه فقط اولین کلید هر بلوک رو توی ایندکس ذخیره کنید. با یه جستجو توی این ایندکس پراکنده، موتور مستقیم می‌پره به بلوک نامزد و بقیه‌ی فایل رو اسکن نمی‌کنه.

sparse index معمولاً کوچیکه و راحت توی حافظه جا می‌شه. بدون اون، پیدا کردن یه کلید می‌تونست به خوندن تقریباً کل فایل منجر بشه. با مرتب بودن کلیدها، یه پرش ایندکسی جستجو رو به یه بلوک محدود می‌کنه و بخش بزرگی از read amplification داخل هر فایل رو حذف می‌کنه. پایه برای بهینه‌سازی‌های بعدی.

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

Bloom filter یه ساختار احتمالاتی عضویت مجموعه‌ست که به هر SSTable وصل می‌شه. قبل از باز کردن فایل می‌پرسه: این کلید ممکنه داخل باشه؟ دو تا جواب داره. اگه بگه قطعاً نیست، کل فایل رو رد می‌کنید، بدون هیچ خوندن دیسک. اگه بگه شاید باشه، باید فایل رو بخونید تا تأیید کنید.

ضمانت یک‌طرفه رو تأکید کن. false positive ممکنه، ولی false negative غیرممکنه. یعنی هیچ‌وقت کلیدی که واقعاً هست رو اشتباهی «نیست» اعلام نمی‌کنه. حداکثر گاهی یه فایل اضافه رو باز می‌کنید. همین ویژگی بیشتر خوندن‌های بیهوده رو حذف می‌کنه و read amplification رو مخصوصاً برای کلیدهای غایب خیلی کم می‌کنه.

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

سومین بهینه‌سازی block cache است. حتی با sparse index و bloom filter، بعضی بلوک‌های داغ بارها خونده می‌شن. block cache این بلوک‌های پرتکرار رو توی حافظه نگه می‌داره تا خوندن‌های بعدی از RAM سرو بشن، نه از دیسک.

اثر عملی رو بگو. برای کلیدهای محبوب و بازه‌های پرترافیک، latency خوندن به سطح حافظه نزدیک می‌شه و read amplification فیزیکی عملاً ناپدید می‌شه. این سه تا با هم کار می‌کنن. ایندکس پراکنده محل رو تنگ می‌کنه، bloom filter فایل‌های نامربوط رو حذف می‌کنه، و کش بلوک تکرار رو ارزون می‌کنه. ضعف خوندن LSM با مهندسی لایه‌ای مهار می‌شه، نه با برگشتن به نوشتن درجا.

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

آپدیت و حذف توی LSM tree هنوز فقط نوشتن‌ان. برای update، مقدار جدید رو توی memtable می‌نویسید. مقدار قدیمی توی SSTable قدیمی‌تر می‌مونه و خوندن از جدید به قدیم اون رو نادیده می‌گیره. برای delete، به‌جای پاک کردن فیزیکی، یه نشانه‌ی tombstone می‌نویسید که مقدار قدیمی رو می‌پوشونه.

جمله‌ی کلیدی: هیچ چیز هیچ‌وقت درجا عوض یا حذف نمی‌شه. این سادگی مسیر نوشتن رو حفظ می‌کنه، ولی معنیش اینه که داده‌ی حذف‌شده فوراً از دیسک محو نمی‌شه. tombstoneها و نسخه‌های قدیمی تا زمان compaction می‌مونن. اسلاید بعدی هزینه‌ش رو می‌بینیم.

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

tombstone یعنی داده‌ی حذف‌شده‌ای که هنوز روی دیسک مونده. نشانه‌ی حذف بالای نسخه‌های قدیمی‌تر می‌شینه و تا وقتی compaction اونا رو ایمن پاک کنه باید زنده بمونه. وگرنه ممکنه بعد از حذف، یه نسخه‌ی قدیمی دوباره زنده دیده بشه.

هزینه‌ی عملیاتی رو روشن کن. حذف‌های پرتکرار tombstoneها رو انباشته می‌کنن، فضا اشغال می‌مونه، و مسیر خوندن ممکنه با نشانه‌های حذف بیشتری روبه‌رو بشه تا وقتی compaction پاک‌سازی کنه. پس حذف توی LSM فوری و رایگان نیست. یه نوشتن سریعه با بدهی تأخیری روی فضا و خوندن. مدیریت این بدهی بخش جدانشدنی بهره‌برداری از موتورهای LSM است.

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

compaction مثل merge sort عمل می‌کنه. سه تا فایل رو با هم ببینید. توی A، قدیمی‌ترین، k1:v1 و k2:v1. توی B، نسخه‌ی جدیدتر k1:v2 و k3:v1. توی C، تازه‌ترین، tombstone برای k2 و k4:v1. نتیجه‌ی ادغام: k1:v2، k3:v1، k4:v1. k2 حذف شده چون tombstone جدیدتر همه‌ی نسخه‌های قدیمی‌تر رو پوشونده.

قاعده‌ها رو بگو. فقط جدیدترین نسخه رو نگه دارید. tombstone رو فقط وقتی دور بندازید که دیگه هیچ فایل قدیمی‌تری اون کلید رو نداشته باشه. اگه زودتر دورش بندازید، ممکنه مقدار قدیمی دوباره ظاهر بشه. این قانون ایمنی قلب درست بودن حذف توی LSM tree است.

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

سه تا هدف compaction رو جدا کن. اول: تعداد فایل‌هایی که خوندن باید بررسی کنه کم می‌شه و read amplification فروکش می‌کنه. دوم: فضای دیسک از نسخه‌های منسوخ و tombstoneهای قابل حذف پس گرفته می‌شه و space amplification کم می‌شه. سوم: با رشد داده، ادغام‌ها چیدمان رو قابل مدیریت نگه می‌دارن.

ولی هزینه رو هم بگو. compaction پهنای باند دیسک و CPU مصرف می‌کنه و با ترافیک زنده سر I/O رقابت می‌کنه. پس یه کار پس‌زمینه‌ی رایگان نیست. تنظیم شدت و زمان‌بندی‌ش بخش حیاتی بهره‌برداریه. بدون compaction موتور تند می‌نویسه ولی کم‌کم توی خوندن و فضا خفه می‌شه.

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

دو تا استراتژی compaction رو مقابل هم بذارید. توی size-tiered compaction، پیش‌فرض Cassandra، فایل‌های هم‌اندازه گروه می‌شن و حدود چهار فایل توی یه فایل بزرگ‌تر ادغام می‌شن. مزیت: بازنویسی کم و توان نوشتن بالا. ضرر: یه کلید ممکنه توی چند فایل باشه و موقتاً حدود دو برابر فضای دیسک لازم بشه.

توی leveled compaction، پیش‌فرض LevelDB و RocksDB، سطح L0 بازه‌های هم‌پوشان داره، ولی از L1 به بعد بازه‌ها غیرهم‌پوشان‌ان و هر سطح تقریباً ده برابر بزرگ‌تره. یه فایل با فایل‌های هم‌پوشان سطح بعد ادغام می‌شه. مزیت: زیر L0 حداکثر یه SSTable در هر سطح برای یه کلید، و بهره‌وری فضای بهتر. ضرر: write amplification بالاتر. خلاصه: size-tiered برای توان نوشتن. leveled برای خوندن و فضا.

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

مثلث amplification سه رأس داره. write amplification: چند بایت واقعاً روی دیسک نوشته می‌شه به ازای هر بایتی که برنامه می‌نویسه. read amplification: چند فایل یا خوندن برای رسیدن به یه مقدار لازمه. space amplification: چقدر فضای دیسک اضافه، فراتر از داده‌ی زنده، اشغال شده.

قانون بنیادی: بهتر کردن یکی معمولاً اون یکی رو بدتر می‌کنه. مثلاً leveled compaction خوندن و فضا رو بهتر می‌کنه ولی نوشتن رو گرون‌تر. size-tiered برعکس تمایل داره. تنظیم LSM tree یعنی انتخاب تعادل درست برای workloadت، نه مینیمم کردن هم‌زمان هر سه رأس. چون اون نقطه‌ی جادویی وجود نداره.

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

جمع‌بندی نهایی رو سه لایه بگو. برای range query، از هر منبع، memtable و SSTableها، یه iterator می‌سازید، با کوچک‌ترین کلید ادغام می‌کنید، و باز هم نسخه‌ی جدیدتر برنده‌ست. ماتریس مقایسه رو مرور کن. B-tree نوشتن درجای تصادفی و point read کم‌هزینه. LSM tree نوشتن ترتیبی، نسخه‌های متعدد، tombstone، و compaction پس‌زمینه.

پذیرش واقعی رو نام ببر: LevelDB، RocksDB، Cassandra، ScyllaDB، HBase، MyRocks، TiKV، و Pebble توی CockroachDB. قاعده‌ی تصمیم: B-tree برای بار خوندن‌سنگین با latency قابل پیش‌بینی. LSM tree برای logها، metricها، پیام‌رسانی و داده‌ی رویدادی نوشتن‌سنگین. تا جلسه‌ی بعد موفق باشید.

</div>
-->
