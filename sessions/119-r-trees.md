---
theme: default
title: R-Trees
info: |
  R-Trees — System Design Fundamentals, Session 119.
  A Persian-narrated educational video using a food-delivery app with
  irregular delivery zones for 1 million restaurants as the running example.
  Covers MBRs, filter-and-refine search, sibling overlap, insertions and
  splits, R*-tree, bulk loading, disk pages, spatial databases, and when
  an R-tree fits.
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
  ogTitle: R-Trees
  ogDescription: Index shapes with MBRs · Filter then refine · Keep overlap low
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 119</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">R-Trees</h1>
<div class="mt-3 text-xl muted leading-snug">Indexing Spatial Shapes</div>
<div class="mt-5 text-base" style="color:#eaf0f8; font-weight:700">Points vs. Shapes: Delivery zones, roads, and buildings</div>
<div class="mt-2 text-lg sc-mono" style="color:#f4c14a; font-weight:800">1 million restaurants</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">MBR</span>
<span style="color:#d5e0ee">Wrap complex shapes in rectangles</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Filter</span>
<span style="color:#d5e0ee">Cheap box tests, then exact geometry</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <rect x="24" y="24" width="412" height="272" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.8" />
  <!-- map grid hint -->
  <g stroke="#1e2f45" stroke-width="1">
    <line x1="120" y1="40" x2="120" y2="280"/><line x1="230" y1="40" x2="230" y2="280"/>
    <line x1="340" y1="40" x2="340" y2="280"/>
    <line x1="40" y1="120" x2="420" y2="120"/><line x1="40" y1="200" x2="420" y2="200"/>
  </g>
  <!-- irregular delivery zone polygon -->
  <g>
    <path d="M90,95 L155,70 L210,100 L195,165 L140,190 L85,155 Z" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.4"/>
    <text x="140" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Delivery zone</text>
  </g>
  <!-- simple point marker -->
  <g>
    <circle cx="320" cy="150" r="9" fill="#f4c14a"/>
    <circle cx="320" cy="150" r="3.5" fill="#0a141f"/>
    <text x="320" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Point marker</text>
  </g>
  <g>
    <text x="230" y="300" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Shapes need more than a single point</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی ⁨R-Trees⁩. مثال جاری ما یه اپ تحویل غذاست با حدود ⁨1 million⁩ رستوران، که هر کدوم یه محدوده‌ی ارسال نامنظم داره. نه یه نقطه، بلکه یه چندضلعی روی نقشه. کنارش جاده و ساختمان هم شکل‌های مکانی‌ان، نه فقط مختصات تکی.

اگه برای هر مشتری همه‌ی شکل‌ها رو یکی‌یکی تست کنید، با این مقیاس جلو نمی‌رید. ایندکس‌های نقطه‌محور مثل ⁨Geohash⁩ یا ⁨quadtree⁩ برای نقطه عالی‌ان، ولی وقتی شیء تو یه پهنه‌ی بزرگه، محدودیت‌شون رو سریع حس می‌کنید. امروز می‌بینیم ⁨R-tree⁩ چطور با مستطیل‌های محدودکننده جستجو رو ارزون می‌کنه، چرا هم‌پوشانی برادرها مهمه، و چطور این ساختار روی دیسک و داخل دیتابیس‌های مکانی می‌شینه.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>
<h1 style="font-size:1.85rem">Why Point Indexes Struggle with Shapes</h1>
<div class="sc-lead">Extended shapes fight fixed cells and neat region cuts.</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <!-- Geohash panel -->
  <g>
    <rect x="20" y="16" width="430" height="252" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="235" y="44" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Geohash</text>
    <g stroke="#2a3f5c" fill="rgba(16,27,43,0.6)">
      <rect x="50" y="64" width="70" height="55"/><rect x="120" y="64" width="70" height="55"/><rect x="190" y="64" width="70" height="55"/><rect x="260" y="64" width="70" height="55"/><rect x="330" y="64" width="70" height="55"/>
      <rect x="50" y="119" width="70" height="55"/><rect x="120" y="119" width="70" height="55"/><rect x="190" y="119" width="70" height="55"/><rect x="260" y="119" width="70" height="55"/><rect x="330" y="119" width="70" height="55"/>
      <rect x="50" y="174" width="70" height="55"/><rect x="120" y="174" width="70" height="55"/><rect x="190" y="174" width="70" height="55"/><rect x="260" y="174" width="70" height="55"/><rect x="330" y="174" width="70" height="55"/>
    </g>
    <path d="M95,90 L250,75 L360,130 L300,210 L140,200 L80,140 Z" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2.2"/>
    <text x="235" y="252" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Overlaps thousands of small cells → duplicate data</text>
  </g>
  <!-- Quadtree panel -->
  <g>
    <rect x="470" y="16" width="430" height="252" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="685" y="44" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Quadtree</text>
    <rect x="510" y="64" width="350" height="165" fill="none" stroke="#5eead4" stroke-width="1.8"/>
    <line x1="685" y1="64" x2="685" y2="229" stroke="#5eead4" stroke-width="1.6"/>
    <line x1="510" y1="146" x2="860" y2="146" stroke="#5eead4" stroke-width="1.6"/>
    <path d="M580,100 L780,90 L820,170 L640,210 L540,160 Z" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.2"/>
    <text x="685" y="252" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Boundary-crossing shapes cannot fit one node</text>
  </g>
</svg>

<!--
<div dir="rtl">

چرا ایندکس نقطه‌ای با شکل‌های گسترده به دردسر می‌افته؟ اگه محدوده‌ی ارسال رو با ⁨Geohash⁩ ایندکس کنید، اون چندضلعی ممکنه روی هزاران سلول کوچیک بیفته. مجبورید داده رو تکراری نگه دارید یا لیست سلول‌ها رو برای هر شیء مدیریت کنید. تو ⁨quadtree⁩ هم شکل‌هایی که از مرز ناحیه‌ها رد می‌شن، تمیز داخل یه گره جا نمی‌گیرن. یا باید تکرار بشن، یا ساختار درخت رو ناهموار می‌کنن.

این‌ور سلول‌های زیاد زیر یه چندضلعی، اون‌ور شکلی که از خط‌های تقسیم ⁨quadtree⁩ رد شده. انگیزه‌ی ⁨R-tree⁩ همینه‌ست. به‌جای خرد کردن شکل به سلول، خود شیء رو با یه جعبه‌ی ساده نمایندگی کنیم.

</div>
-->

---
layout: default
class: sc
section: MBR
---

<div class="sc-kicker">Core Idea</div>
<h1 style="font-size:1.85rem">Minimum Bounding Rectangles (MBRs)</h1>
<div class="sc-lead">Smallest containing rectangle · Simple point-in-box check · Antonin Guttman (1984)</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <rect x="80" y="20" width="520" height="240" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <!-- MBR -->
  <rect x="160" y="55" width="340" height="170" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2.6" stroke-dasharray="7 4"/>
  <text x="330" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">MBR</text>
  <!-- irregular polygon tightly inside -->
  <path d="M195,95 L280,70 L420,85 L470,130 L445,185 L330,205 L210,175 L180,130 Z" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2.6"/>
  <text x="330" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Polygon</text>
  <!-- side cards -->
  <g>
    <rect x="640" y="40" width="250" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="rgba(244,193,74,0.45)"/>
    <text x="765" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Smallest containing</text>
    <text x="765" y="92" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">rectangle</text>
    <rect x="640" y="130" width="250" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="rgba(94,234,212,0.4)"/>
    <text x="765" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Cheap point-in-box</text>
    <text x="765" y="182" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">vs. polygon test</text>
  </g>
</svg>

<!--
<div dir="rtl">

ایده‌ی مرکزی رو ⁨Antonin Guttman⁩ سال ⁨1984⁩ مطرح کرد. برای هر شکل مکانی، کوچیک‌ترین مستطیل دربرگیرنده‌ش رو نگه دارید. همون ⁨Minimum Bounding Rectangle⁩ یا ⁨MBR⁩. تست اینکه یه نقطه داخل یه مستطیله، از نظر محاسباتی خیلی ارزون‌تر از تست برخورد با یه چندضلعی پیچیده‌ست.

ببینید چندضلعی نامنظم داخل جعبه‌ی خط‌چین طلایی نشسته. این جعبه ممکنه یه کم فضای خالی اضافه بگیره، ولی دقیقاً همون تقریب ارزونیه که بعداً بهمون اجازه می‌ده میلیون‌ها شکل رو سریع فیلتر کنیم، و فقط روی کاندیداهای مشکوک هندسه‌ی دقیق رو اجرا کنیم.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Structure</div>
<h1 style="font-size:1.85rem">Structuring an R-Tree</h1>
<div class="sc-lead">Balanced tree hierarchy · Leaf: MBR + object pointer · Internal: MBR + child pointer</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <!-- root -->
  <rect x="380" y="18" width="160" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2"/>
  <text x="460" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Root MBR</text>
  <line x1="460" y1="60" x2="460" y2="82" stroke="#64748b"/>
  <line x1="220" y1="82" x2="700" y2="82" stroke="#64748b"/>
  <!-- internal -->
  <line x1="220" y1="82" x2="220" y2="100" stroke="#64748b"/>
  <line x1="460" y1="82" x2="460" y2="100" stroke="#64748b"/>
  <line x1="700" y1="82" x2="700" y2="100" stroke="#64748b"/>
  <rect x="145" y="100" width="150" height="40" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
  <text x="220" y="126" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Internal MBR</text>
  <rect x="385" y="100" width="150" height="40" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
  <text x="460" y="126" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Internal MBR</text>
  <rect x="625" y="100" width="150" height="40" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
  <text x="700" y="126" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Internal MBR</text>
  <!-- leaves -->
  <line x1="180" y1="140" x2="180" y2="168" stroke="#64748b"/>
  <line x1="260" y1="140" x2="260" y2="168" stroke="#64748b"/>
  <line x1="420" y1="140" x2="420" y2="168" stroke="#64748b"/>
  <line x1="500" y1="140" x2="500" y2="168" stroke="#64748b"/>
  <line x1="660" y1="140" x2="660" y2="168" stroke="#64748b"/>
  <line x1="740" y1="140" x2="740" y2="168" stroke="#64748b"/>
  <g>
    <rect x="120" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="160" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
    <rect x="220" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="260" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
    <rect x="380" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="420" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
    <rect x="460" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="500" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
    <rect x="620" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="660" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
    <rect x="700" y="168" width="80" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="740" y="191" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Leaf</text>
  </g>
  <text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Nearby MBRs group under larger enclosing MBRs</text>
  <text x="460" y="258" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">All leaves at the same depth — like a B-tree</text>
</svg>

<!--
<div dir="rtl">

ساختار ⁨R-tree⁩ یه درخت متوازنه. تو برگ‌ها، هر ورودی یه ⁨MBR⁩ به‌علاوه‌ی اشاره‌گر به شیء واقعی داره. مثلاً همون چندضلعی محدوده‌ی ارسال. تو گره‌های داخلی، هر ورودی یه ⁨MBR⁩ بزرگ‌تر به‌علاوه‌ی اشاره‌گر به فرزنده. اون جعبه‌ی بزرگ، همه‌ی ⁨MBR⁩های زیرمجموعه‌ش رو می‌پوشونه.

اشیای نزدیک روی نقشه زیر یه جعبه‌ی والد جمع می‌شن، و اون والدها دوباره زیر جعبه‌های بالاتر. همه‌ی برگ‌ها تو یه عمق می‌مونن. مثل ⁨B-tree⁩. همین تعادله که بعداً عمق درخت رو برای دیسک کم نگه می‌داره.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">Example</div>
<h1 style="font-size:1.85rem">A Six-Zone Example</h1>
<div class="sc-lead">West zones (1, 2, 3) · East zones (4, 5, 6)</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <!-- map -->
  <rect x="30" y="20" width="420" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <rect x="50" y="45" width="175" height="190" rx="8" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2"/>
  <text x="137" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">West</text>
  <!-- west zones -->
  <path d="M65,90 L115,80 L130,120 L95,145 L70,125 Z" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/><text x="95" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">1</text>
  <path d="M140,95 L195,85 L205,130 L160,150 L135,125 Z" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/><text x="168" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">2</text>
  <path d="M80,160 L145,155 L155,205 L95,210 L75,185 Z" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/><text x="112" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">3</text>
  <rect x="250" y="45" width="175" height="190" rx="8" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2"/>
  <text x="337" y="68" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">East</text>
  <path d="M270,90 L320,80 L340,115 L305,140 L265,120 Z" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/><text x="300" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">4</text>
  <path d="M340,100 L405,95 L410,145 L355,155 L330,125 Z" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/><text x="370" y="128" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">5</text>
  <path d="M280,165 L360,160 L370,210 L290,215 L270,190 Z" fill="rgba(251,113,133,0.2)" stroke="#fb7185"/><text x="320" y="192" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">6</text>
  <!-- tree -->
  <rect x="500" y="20" width="390" height="240" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
  <text x="695" y="48" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Tree</text>
  <rect x="630" y="62" width="130" height="34" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
  <text x="695" y="84" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Root</text>
  <line x1="695" y1="96" x2="695" y2="118" stroke="#64748b"/>
  <line x1="590" y1="118" x2="800" y2="118" stroke="#64748b"/>
  <line x1="590" y1="118" x2="590" y2="132" stroke="#64748b"/>
  <line x1="800" y1="118" x2="800" y2="132" stroke="#64748b"/>
  <rect x="530" y="132" width="120" height="34" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
  <text x="590" y="154" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">West MBR</text>
  <rect x="740" y="132" width="120" height="34" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
  <text x="800" y="154" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">East MBR</text>
  <line x1="560" y1="166" x2="560" y2="188" stroke="#64748b"/><line x1="590" y1="166" x2="590" y2="188" stroke="#64748b"/><line x1="620" y1="166" x2="620" y2="188" stroke="#64748b"/>
  <line x1="770" y1="166" x2="770" y2="188" stroke="#64748b"/><line x1="800" y1="166" x2="800" y2="188" stroke="#64748b"/><line x1="830" y1="166" x2="830" y2="188" stroke="#64748b"/>
  <g fill="rgba(125,211,252,0.12)" stroke="#7dd3fc">
    <rect x="530" y="188" width="50" height="28" rx="6"/><rect x="585" y="188" width="50" height="28" rx="6"/><rect x="640" y="188" width="50" height="28" rx="6"/>
  </g>
  <text x="555" y="207" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">1</text>
  <text x="610" y="207" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">2</text>
  <text x="665" y="207" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">3</text>
  <g fill="rgba(251,113,133,0.12)" stroke="#fb7185">
    <rect x="740" y="188" width="50" height="28" rx="6"/><rect x="795" y="188" width="50" height="28" rx="6"/><rect x="850" y="188" width="50" height="28" rx="6"/>
  </g>
  <text x="765" y="207" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">4</text>
  <text x="820" y="207" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">5</text>
  <text x="875" y="207" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">6</text>
</svg>

<!--
<div dir="rtl">

برای ملموس شدن، شش محدوده‌ی ارسال رو فرض کنید. منطقه‌ی غرب شامل ناحیه‌های یک، دو و سه. شرق شامل چهار، پنج و شش. روی نقشه دو تا جعبه‌ی بزرگ می‌بینید. ⁨West MBR⁩ و ⁨East MBR⁩. تو درخت، ریشه به همین دو مستطیل اشاره می‌کنه، و هر کدوم به سه برگ زیرمجموعه‌ش.

این مثال عمداً ساده‌ست تا مسیر جستجو رو ببینید. تو مقیاس واقعی با یه میلیون رستوران، همین ایده تکرار می‌شه. گروه‌های مکانی نزدیک زیر جعبه‌های والد جمع می‌شن، تا بتونید کل شاخه‌ها رو یه‌جا نگه دارید یا رد کنید.

</div>
-->

---
layout: default
class: sc
section: Search
---

<div class="sc-kicker">Search</div>
<h1 style="font-size:1.85rem">Searching an R-Tree</h1>
<div class="sc-lead">Root check → West contains customer → Skip East leaf</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <rect x="40" y="20" width="520" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <rect x="70" y="50" width="200" height="180" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.4"/>
  <text x="170" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">West</text>
  <circle cx="145" cy="140" r="8" fill="#7dd3fc"/>
  <text x="145" y="170" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Customer</text>
  <g>
    <rect x="320" y="50" width="200" height="180" rx="8" fill="rgba(148,163,184,0.08)" stroke="#64748b" stroke-width="2" opacity="0.55"/>
    <text x="420" y="130" text-anchor="middle" fill="#94a3b8" style="font-size:14px" font-weight="800">East</text>
    <line x1="350" y1="80" x2="490" y2="200" stroke="#fb7185" stroke-width="3"/>
    <line x1="490" y1="80" x2="350" y2="200" stroke="#fb7185" stroke-width="3"/>
  </g>
  <g>
    <rect x="600" y="40" width="280" height="200" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
    <text x="740" y="75" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Prune path</text>
    <rect x="650" y="95" width="180" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
    <text x="740" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Root check</text>
    <text x="740" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">West contains ✓</text>
    <text x="740" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Skip East branch</text>
    <text x="740" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Descend only West leaves</text>
  </g>
</svg>

<!--
<div dir="rtl">

جستجو از ریشه شروع می‌شه. موقعیت مشتری رو با جعبه‌های سطح بالا مقایسه می‌کنید. اگه مشتری داخل ⁨West⁩ باشه و بیرون ⁨East⁩، کل شاخه‌ی شرق رو همون لحظه کنار می‌ذارید. لازم نیست ناحیه‌های چهار، پنج و شش رو حتی باز کنید.

این هرس شاخه همون قدرتی‌ـه که ⁨R-tree⁩ رو برای یه میلیون محدوده عملی می‌کنه. هر سطح که بالاتر برید، یه جعبه‌ی ردشده یعنی حذف هزاران یا میلیون‌ها شیء زیرمجموعه‌ش. اسلاید بعدی می‌بینیم این فیلتر ارزون کی کافی نیست و چرا هنوز به تست دقیق چندضلعی نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: Filter
---

<div class="sc-kicker">Query Strategy</div>
<h1 style="font-size:1.85rem">Filter and Refine</h1>
<div class="sc-lead">Filter: cheap MBR check · Refine: precise polygon check</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <!-- pipeline -->
  <rect x="30" y="40" width="220" height="180" rx="12" fill="rgba(244,193,74,0.1)" stroke="rgba(244,193,74,0.5)"/>
  <text x="140" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">1. Filter</text>
  <text x="140" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Cheap MBR check</text>
  <rect x="70" y="125" width="140" height="50" rx="8" fill="rgba(21,35,56,0.8)" stroke="#f4c14a"/>
  <text x="140" y="155" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Candidates</text>
  <path d="M260,130 L300,130 L300,120 L330,140 L300,160 L300,150 L260,150 Z" fill="#64748b"/>
  <rect x="345" y="40" width="250" height="180" rx="12" fill="rgba(94,234,212,0.1)" stroke="rgba(94,234,212,0.45)"/>
  <text x="470" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">2. Refine</text>
  <text x="470" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Precise polygon test</text>
  <rect x="390" y="125" width="160" height="50" rx="8" fill="rgba(21,35,56,0.8)" stroke="#5eead4"/>
  <text x="470" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">True matches</text>
  <!-- Zone 1 false positive -->
  <g>
    <rect x="640" y="40" width="250" height="180" rx="12" fill="rgba(21,35,56,0.95)" stroke="#fb7185"/>
    <text x="765" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Zone 1 example</text>
    <rect x="680" y="90" width="170" height="100" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-dasharray="5 3"/>
    <path d="M700,115 L820,105 L830,160 L740,175 L695,150 Z" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
    <circle cx="710" cy="100" r="6" fill="#fb7185"/>
    <text x="765" y="205" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">MBR matches, polygon does not</text>
  </g>
</svg>

<!--
<div dir="rtl">

اینجا الگوی حیاتی ⁨filter-and-refine⁩ ـه. مرحله‌ی اول، فیلتر با ⁨MBR⁩. ارزون و سریع، شاخه‌ها و اشیای نامرتبط رو دور می‌ریزه. مرحله‌ی دوم، ⁨refine⁩. فقط روی کاندیداها، برخورد دقیق با چندضلعی رو حساب می‌کنید.

نکته‌ی مهم: فیلتر ⁨MBR⁩ ممکنه مثبت کاذب بده، ولی منفی کاذب نمی‌ده. مثال ناحیه‌ی یک رو ببینید. مشتری داخل جعبه‌ی محدودکننده‌ست، ولی بیرون چندضلعی واقعی. پس باید ⁨refine⁩ رو اجرا کنید. هیچ تطبیق واقعی رو از دست نمی‌دید. فقط گاهی کار دقیق اضافه می‌کنید. همین قرارداده که ایندکس رو هم کامل و هم سریع نگه می‌داره.

</div>
-->

---
layout: default
class: sc
section: Overlap
---

<div class="sc-kicker">Overlap</div>
<h1 style="font-size:1.8rem">Overlapping Rectangles</h1>
<div class="sc-lead">Sibling MBRs can overlap · Expanding a zone can cause overlap · Search multiple branches</div>

<svg viewBox="0 0 920 275" class="sc-svg">
  <rect x="60" y="25" width="520" height="230" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <rect x="100" y="55" width="260" height="160" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2.4"/>
  <text x="180" y="80" fill="#99f6e4" style="font-size:13px" font-weight="800">Sibling A</text>
  <g>
    <rect x="280" y="75" width="260" height="160" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2.4"/>
    <text x="430" y="100" fill="#fde68a" style="font-size:13px" font-weight="800">Sibling B</text>
  </g>
  <g>
    <rect x="280" y="75" width="80" height="140" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3"/>
    <circle cx="320" cy="145" r="8" fill="#7dd3fc"/>
    <text x="320" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Customer</text>
  </g>
  <g>
    <rect x="620" y="50" width="270" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#fb7185"/>
    <text x="755" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Unlike a B-tree</text>
    <text x="755" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Siblings may overlap</text>
    <text x="755" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Location in intersection</text>
    <text x="755" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">→ search both branches</text>
  </g>
</svg>

<!--
<div dir="rtl">

فرق کلیدی با ⁨B-tree⁩ اینجاست. تو ⁨R-tree⁩، ⁨MBR⁩های هم‌سطح می‌تونن روی هم بیفتن. اگه یه محدوده رو بزرگ کنید، جعبه‌ش ممکنه وارد فضای برادر بشه. وقتی مشتری دقیقاً داخل همین تقاطع باشه، دیگه نمی‌تونید فقط یه شاخه رو برید. باید هر دو رو جستجو کنید.

برای همین کمینه نگه داشتن هم‌پوشانی، هدف طراحی اصلی‌ـه. هم‌پوشانی زیاد یعنی هرس ضعیف‌تر، شاخه‌های بیشتر، و کوئری گرون‌تر. تو اسلایدهای درج و شکستن گره می‌بینیم الگوریتم‌ها چطور سعی می‌کنن جعبه‌ها رو فشرده و کم‌هم‌پوشان بسازن.

</div>
-->

---
layout: default
class: sc
section: Queries
---

<div class="sc-kicker">Queries</div>
<h1 style="font-size:1.85rem">Other Spatial Queries</h1>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Range</div>
    <svg viewBox="0 0 260 140" class="sc-svg" style="height:140px">
      <rect x="20" y="20" width="220" height="100" rx="6" fill="rgba(21,35,56,0.8)" stroke="#2a3f5c"/>
      <rect x="70" y="40" width="120" height="70" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-dasharray="5 3"/>
      <path d="M40,50 L80,45 L90,80 L50,85 Z" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
      <path d="M150,55 L200,50 L210,90 L160,95 Z" fill="rgba(94,234,212,0.25)" stroke="#5eead4"/>
      <text x="130" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">Visible map area</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#99f6e4">Intersection</div>
    <svg viewBox="0 0 260 140" class="sc-svg" style="height:140px">
      <rect x="20" y="20" width="220" height="100" rx="6" fill="rgba(21,35,56,0.8)" stroke="#2a3f5c"/>
      <path d="M50,40 L120,35 L140,90 L60,95 Z" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
      <line x1="40" y1="100" x2="220" y2="40" stroke="#fb7185" stroke-width="3"/>
      <text x="130" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">Closed roads</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:0.85rem">
    <div class="sc-card-title" style="font-size:1.1rem; color:#bae6fd">Nearest neighbor</div>
    <svg viewBox="0 0 260 140" class="sc-svg" style="height:140px">
      <rect x="20" y="20" width="220" height="100" rx="6" fill="rgba(21,35,56,0.8)" stroke="#2a3f5c"/>
      <circle cx="130" cy="70" r="8" fill="#7dd3fc"/>
      <circle cx="130" cy="70" r="28" fill="none" stroke="#5eead4" stroke-dasharray="4 3"/>
      <circle cx="130" cy="70" r="48" fill="none" stroke="#f4c14a" stroke-dasharray="4 3" opacity="0.7"/>
      <circle cx="160" cy="55" r="5" fill="#f4c14a"/>
      <circle cx="100" cy="95" r="5" fill="#f4c14a"/>
      <text x="130" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">Closest objects first</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

⁨R-tree⁩ فقط برای «این نقطه داخل کدوم محدوده است؟» نیست. کوئری بازه‌ای، همون پنجره‌ی قابل‌مشاهده روی نقشه رو می‌گیره و اشیایی رو برمی‌گردونه که با اون مستطیل برخورد دارن. کوئری تقاطع برای سناریوهایی مثل جاده‌های بسته‌شده‌ست. یه خط یا چندضلعی رو با ایندکس قطع می‌دید و اشیای متقاطع رو پیدا می‌کنید.

جستجوی نزدیک‌ترین همسایه هم پشتیبانی می‌شه. اشیاء رو به ترتیب فاصله بیرون می‌کشید، از نزدیک‌ترین‌ها شروع می‌کنید. تو هر سه حالت، همون منطق فیلتر با ⁨MBR⁩ و ⁨refine⁩ با هندسه‌ی دقیق برقراره. فقط شکل کوئری عوض می‌شه.

</div>
-->

---
layout: default
class: sc
section: Insert
---

<div class="sc-kicker">Writes</div>
<h1 style="font-size:1.85rem">Inserting a New Object</h1>
<div class="sc-lead">Choose child with smallest area increase · Add MBR to leaf · Update parents to root</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <g>
    <rect x="40" y="30" width="260" height="210" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="170" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1. Choose child</text>
    <rect x="70" y="80" width="90" height="70" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <rect x="175" y="90" width="100" height="90" fill="rgba(148,163,184,0.08)" stroke="#64748b"/>
    <rect x="85" y="95" width="40" height="30" fill="rgba(125,211,252,0.3)" stroke="#7dd3fc"/>
    <circle cx="155" cy="120" r="7" fill="#fb7185"/>
    <text x="170" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Smallest area growth</text>
  </g>
  <g>
    <rect x="330" y="30" width="260" height="210" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="460" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2. Add to leaf</text>
    <rect x="380" y="90" width="160" height="90" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <rect x="400" y="110" width="50" height="40" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/>
    <rect x="470" y="120" width="50" height="40" fill="rgba(251,113,133,0.25)" stroke="#fb7185"/>
    <text x="495" y="145" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">new</text>
    <text x="460" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Store object MBR</text>
  </g>
  <g>
    <rect x="620" y="30" width="260" height="210" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="750" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">3. Update parents</text>
    <rect x="690" y="80" width="120" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
    <text x="750" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Root</text>
    <line x1="750" y1="120" x2="750" y2="140" stroke="#64748b"/>
    <rect x="680" y="140" width="140" height="50" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="750" y="170" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Expand MBR</text>
    <text x="750" y="220" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Up to the root</text>
  </g>
</svg>

<!--
<div dir="rtl">

برای درج یه محدوده‌ی جدید، از ریشه پایین می‌رید و تو هر سطح فرزندی رو انتخاب می‌کنید که با اضافه کردن شیء جدید، کمترین افزایش مساحت رو تو ⁨MBR⁩ش لازم داره. هدف اینه که جعبه‌ها جمع‌وجور بمونن و هم‌پوشانی رشد نکنه.

بعد ⁨MBR⁩ شیء رو تو برگ می‌ذارید. اگه جعبه‌ی برگ یا اجدادش دیگه پوشش کامل ندن، اون‌ها رو تا ریشه بزرگ می‌کنید تا ایندکس همچنان درست باشه. این ⁨heuristic⁩ ساده‌ی ⁨Guttman⁩ ـه. بعداً می‌بینیم وقتی برگ پر بشه چی می‌شه.

</div>
-->

---
layout: default
class: sc
section: Split
---

<div class="sc-kicker">Splits</div>
<h1 style="font-size:1.8rem">Splitting Nodes and Node Overflow</h1>
<div class="sc-lead">Capacity exceeded → split · Parent gets new entry · Root split grows height</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <g>
    <rect x="40" y="25" width="280" height="220" rx="12" fill="rgba(21,35,56,0.92)" stroke="#fb7185"/>
    <text x="180" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Overflow leaf</text>
    <g>
      <rect x="70" y="80" width="60" height="40" rx="6" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/><text x="100" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="800">A</text>
      <rect x="145" y="80" width="60" height="40" rx="6" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/><text x="175" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="800">B</text>
      <rect x="220" y="80" width="60" height="40" rx="6" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/><text x="250" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="800">C</text>
      <rect x="70" y="140" width="60" height="40" rx="6" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc"/><text x="100" y="165" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="800">D</text>
      <rect x="145" y="140" width="60" height="40" rx="6" fill="rgba(251,113,133,0.25)" stroke="#fb7185"/><text x="175" y="165" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">E+</text>
    </g>
    <text x="180" y="220" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Capacity exceeded</text>
  </g>
  <path d="M340,140 L390,140 L390,130 L420,150 L390,170 L390,160 L340,160 Z" fill="#64748b"/>
  <g>
    <rect x="450" y="25" width="430" height="220" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4"/>
    <text x="665" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Two nodes + parent entry</text>
    <rect x="490" y="80" width="150" height="100" rx="8" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="565" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Leaf 1</text>
    <text x="565" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:12px">A B</text>
    <text x="565" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new MBR</text>
    <rect x="690" y="80" width="150" height="100" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="765" y="110" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Leaf 2</text>
    <text x="765" y="140" text-anchor="middle" fill="#fde68a" style="font-size:12px">C D E</text>
    <text x="765" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new MBR</text>
    <text x="665" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Root split → tree height +1</text>
  </g>
</svg>

<!--
<div dir="rtl">

هر گره ظرفیت محدودی داره. وقتی برگ پر بشه و ورودی جدید جا نگیره، گره رو به دو گره می‌شکنید، ⁨MBR⁩ هر کدوم رو از نو حساب می‌کنید، و یه ورودی تازه به والد می‌دید. اگه خود والد هم سرریز کنه، شکستن به بالا منتشر می‌شه.

اگه ریشه بشکند، ارتفاع درخت یکی زیاد می‌شه. ولی تعادل حفظ می‌شه، چون همه‌ی برگ‌ها همچنان تو یه عمق می‌مونن. این رفتار دقیقاً یادآور رشد ⁨B-tree⁩ ـه، با این فرق که معیار شکستن و گروه‌بندی، هندسه‌ی مکانی‌ـه نه ترتیب کلید عددی.

</div>
-->

---
layout: default
class: sc
section: R*
---

<div class="sc-kicker">Split Quality</div>
<h1 style="font-size:1.8rem">Split Quality and the R*-Tree</h1>

<div class="sc-grid-3 mt-4" style="gap:0.75rem">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Linear split</div>
    <div class="sc-card-sub mt-3">Fast grouping of extremes · Lower CPU cost · Weaker compactness</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Quadratic split</div>
    <div class="sc-card-sub mt-3">Better pair seeds · More work per split · Tighter groups than linear</div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">R*-tree</div>
    <div class="sc-card-sub mt-3">Overlap · Area · Shape · Forced reinserts for better queries</div>
  </div>
</div>

<div class="mt-4 sc-card" style="padding:0.85rem 1.1rem; border-color:rgba(244,193,74,0.4)">
  <div style="color:#eaf0f8; font-weight:700; font-size:1.05rem">Goal: compact MBRs, less sibling overlap, faster searches</div>
</div>

<!--
<div dir="rtl">

کیفیت شکستن، کیفیت کوئری رو تعیین می‌کنه. ⁨Guttman⁩ دو روش کلاسیک معرفی کرد. ⁨linear split⁩ که سریعه و روی نهایت‌های هندسی کار می‌کنه، و ⁨quadratic split⁩ که برای انتخاب دانه‌ی اولیه دقیق‌تره و گروه‌های جمع‌وجورتری می‌سازه، ولی هزینه‌ی بیشتری داره.

⁨R⁩*-⁨tree⁩ یه قدم جلوتره. موقع تصمیم، هم‌پوشانی، مساحت، و شکل جعبه‌ها رو با هم می‌بینه، و از ⁨forced reinsert⁩ استفاده می‌کنه. یعنی بعضی ورودی‌ها رو عمداً دوباره درج می‌کنه تا ساختار بهتر بشه. نتیجه‌ی عملی معمولاً کوئری بهتره، به قیمت پیچیدگی و کار بیشتر موقع نوشتن.

</div>
-->

---
layout: default
class: sc
section: Delete
---

<div class="sc-kicker">Maintenance</div>
<h1 style="font-size:1.75rem">Deleting and Updating Objects</h1>
<div class="sc-lead">Remove from leaf · Shrink parent MBRs · Underflow: reinsert · Updates = delete + insert</div>

<svg viewBox="0 0 920 260" class="sc-svg">
  <rect x="40" y="30" width="200" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <text x="140" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1. Remove</text>
  <rect x="70" y="90" width="140" height="80" rx="8" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
  <rect x="90" y="110" width="45" height="35" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc"/>
  <rect x="150" y="115" width="45" height="35" fill="rgba(148,163,184,0.15)" stroke="#64748b" stroke-dasharray="4 3" opacity="0.5"/>
  <text x="172" y="137" text-anchor="middle" fill="#94a3b8" style="font-size:11px">gone</text>
  <text x="140" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">From leaf</text>

  <rect x="270" y="30" width="200" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <text x="370" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2. Shrink</text>
  <rect x="300" y="95" width="140" height="90" fill="none" stroke="#64748b" stroke-dasharray="5 3"/>
  <rect x="320" y="110" width="100" height="60" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
  <text x="370" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Parent MBRs</text>

  <rect x="500" y="30" width="200" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
  <text x="600" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">3. Underflow</text>
  <text x="600" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Reinsert</text>
  <text x="600" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">remaining</text>
  <text x="600" y="176" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">entries</text>
  <text x="600" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Keep balance</text>

  <rect x="730" y="30" width="160" height="200" rx="12" fill="rgba(244,193,74,0.1)" stroke="rgba(244,193,74,0.5)"/>
  <text x="810" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Update</text>
  <text x="810" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">delete</text>
  <text x="810" y="158" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">+</text>
  <text x="810" y="186" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">insert</text>
</svg>

<!--
<div dir="rtl">

حذف از برگ شروع می‌شه. بعد ⁨MBR⁩ والدین رو جمع می‌کنید تا جعبه‌ها بیش از حد بزرگ نمون. اگه گره به زیر حداقل ظرفیت برسه، ورودی‌های باقی‌مونده رو معمولاً دوباره درج می‌کنید تا درخت متوازن و فشرده بمونه.

به‌روزرسانی محدوده‌ی ارسال؟ معمولاً همون حذف به‌علاوه‌ی درجه. به‌خاطر همین هزینه‌ی نوشتن، ⁨R-tree⁩ برای داده‌ای که کم تغییر می‌کنه عالیه. محدوده‌های رستوران که گاه‌به‌گاه عوض می‌شن، نه موقعیت راننده‌ای که هر ثانیه جابه‌جا می‌شه.

</div>
-->

---
layout: default
class: sc
section: Bulk
---

<div class="sc-kicker">Bulk Loading</div>
<h1 style="font-size:1.8rem">Bulk Loading</h1>
<div class="sc-lead">Full dataset known · Sort by location · Pack leaves tightly · STR / Hilbert curve</div>

<svg viewBox="0 0 920 265" class="sc-svg">
  <g>
    <rect x="30" y="25" width="280" height="215" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="170" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1. Sort spatially</text>
    <g fill="#7dd3fc">
      <circle cx="70" cy="100" r="5"/><circle cx="100" cy="90" r="5"/><circle cx="130" cy="110" r="5"/>
      <circle cx="160" cy="95" r="5"/><circle cx="190" cy="105" r="5"/><circle cx="220" cy="88" r="5"/>
      <circle cx="80" cy="150" r="5"/><circle cx="120" cy="160" r="5"/><circle cx="170" cy="145" r="5"/>
      <circle cx="210" cy="155" r="5"/><circle cx="250" cy="140" r="5"/>
    </g>
    <text x="170" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">By location order</text>
  </g>
  <g>
    <rect x="330" y="25" width="280" height="215" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="470" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2. Pack leaves</text>
    <rect x="360" y="80" width="100" height="70" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <rect x="480" y="80" width="100" height="70" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <rect x="360" y="165" width="100" height="45" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <rect x="480" y="165" width="100" height="45" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="470" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">STR tiles</text>
  </g>
  <g>
    <rect x="630" y="25" width="260" height="215" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="760" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">3. Or Hilbert</text>
    <path d="M680,90 L720,90 L720,130 L760,130 L760,90 L800,90 L800,170 L760,170 L760,210 L720,210 L720,170 L680,170 Z" fill="none" stroke="#5eead4" stroke-width="3"/>
    <text x="760" y="245" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Curve packing</text>
  </g>
</svg>

<!--
<div dir="rtl">

وقتی کل مجموعه از اول معلومه، بهتره درخت رو یکی‌یکی نسازید. ⁨Bulk loading⁩ اشیا رو بر اساس موقعیت مکانی مرتب می‌کنه، برگ‌ها رو فشرده پر می‌کنه، و معمولاً هم‌پوشانی کمتری نسبت به درج تکی می‌ده. هم سریع‌تر ساخته می‌شه، هم کوئری‌ها تمیزتر می‌مونن.

دو روش رایج تو فصل: ⁨Sort-Tile-Recursive⁩ یا ⁨STR⁩ که فضا رو برش می‌زنه و کاشی‌وار پر می‌کنه، و مرتب‌سازی روی منحنی ⁨Hilbert⁩ که همسایگی مکانی رو تو یه ترتیب خطی حفظ می‌کنه. برای ایندکس اولیه‌ی یه میلیون محدوده‌ی ارسال، این مسیر منطقی‌تر از یه میلیون درج جداگانه‌ست.

</div>
-->

---
layout: default
class: sc
section: Disk
---

<div class="sc-kicker">Disk Storage</div>
<h1 style="font-size:1.7rem">R-Trees on Disk</h1>
<div class="sc-lead">Database pages · Node ≈ page size · Shallow tree · Upper levels cached</div>

<svg viewBox="0 0 920 270" class="sc-svg">
  <!-- pyramid -->
  <g>
    <rect x="360" y="20" width="200" height="36" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
    <text x="460" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Level 1 · Root</text>
    <rect x="300" y="70" width="320" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="460" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Level 2 · cached</text>
    <rect x="230" y="120" width="460" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="143" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Level 3</text>
    <rect x="150" y="170" width="620" height="36" rx="8" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="460" y="193" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Level 4</text>
    <rect x="70" y="220" width="780" height="36" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="460" y="243" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Level 5 · 10M+ leaves · ~1 billion objects</text>
  </g>
</svg>

<!--
<div dir="rtl">

⁨R-tree⁩ برای دیسک طراحی شده. اندازه‌ی هر گره رو با اندازه‌ی صفحه‌ی ⁨database⁩ هم‌تراز می‌کنن تا یه خوندن دیسک، یه گره‌ی کامل بیاره. ظرفیت بزرگ هر گره درخت رو کم‌عمق نگه می‌داره. برای حدود یه میلیارد شیء، حدود پنج سطح کافیه.

سطح‌های بالایی معمولاً تو حافظه ⁨cache⁩ می‌شن، پس بیشتر ⁨I/O⁩ برای نزدیک برگ‌ها خرج می‌شه. این همون دلیلی‌ـه که ⁨R-tree⁩ تو دیتابیس‌های مکانی محبوبه. نه فقط الگوریتم حافظه‌ای قشنگ، بلکه ساختار سازگار با صفحه‌ی دیسک.

</div>
-->

---
layout: default
class: sc
section: Databases
---

<div class="sc-kicker">Spatial Databases</div>
<h1 style="font-size:1.7rem">R-Trees in Spatial Databases</h1>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.2rem">PostGIS</div>
    <div class="mt-3 sc-mono" style="font-size:0.95rem; color:#99f6e4; font-weight:700">PostgreSQL GiST</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">ST_Contains · ST_Intersects · ST_DWithin</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#99f6e4; font-size:1.2rem">MySQL</div>
    <div class="mt-3" style="font-size:1.05rem; color:#eaf0f8; font-weight:700">SPATIAL indexes</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Built-in spatial index path</div>
  </div>
  <div class="sc-card" style="padding:1rem">
    <div class="sc-card-title" style="color:#bae6fd; font-size:1.2rem">SQLite</div>
    <div class="mt-3" style="font-size:1.05rem; color:#eaf0f8; font-weight:700">R-tree virtual table</div>
    <div class="sc-card-sub mt-3" style="font-size:0.95rem">Module for bounding-box indexes</div>
  </div>
</div>

<div class="mt-4 sc-card" style="padding:0.8rem 1.1rem">
  <div style="color:#eaf0f8; font-weight:700">Also: Oracle spatial indexing support</div>
</div>

<!--
<div dir="rtl">

تو دنیای واقعی، خیلی وقت‌ها خودتون ⁨R-tree⁩ نمی‌نویسید. از دیتابیس مکانی استفاده می‌کنید. تو ⁨PostGIS⁩ روی ⁨PostgreSQL⁩، چارچوب ⁨GiST⁩ ایندکس مکانی رو می‌سازه و توابعی مثل ⁨ST_Contains⁩، ⁨ST_Intersects⁩ و ⁨ST_DWithin⁩ همون الگوی فیلتر و ⁨refine⁩ رو بهتون می‌دن.

⁨MySQL⁩ ایندکس‌های ⁨SPATIAL⁩ داره. ⁨SQLite⁩ ماژول جدول مجازی ⁨R-tree⁩ رو ارائه می‌کنه. و ⁨Oracle⁩ هم از ایندکس مکانی پشتیبانی می‌کنه. برای اپ تحویل غذا، یعنی محدوده‌های ارسال رو تو ⁨database⁩ نگه دارید و بذارید موتور ایندکس، جستجوی مشتری رو روی دیسک مدیریت کنه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Choosing an Index</div>
<h1 style="font-size:1.7rem">When to Use an R-Tree</h1>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card good" style="padding:1rem">
    <div class="sc-card-title" style="color:#6ee7b7; font-size:1.2rem">Great for</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.55rem; color:#eaf0f8; font-weight:600; font-size:1.05rem">
      <div>Polygons, lines, rectangles</div>
      <div>Static or slow-changing data</div>
      <div>Spatial data living in databases</div>
    </div>
  </div>
  <div class="sc-card bad" style="padding:1rem">
    <div class="sc-card-title" style="color:#fecaca; font-size:1.2rem">Avoid for</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.55rem; color:#eaf0f8; font-weight:600; font-size:1.05rem">
      <div>Frequently moving points</div>
      <div>Uniform global points alone</div>
      <div>Raw shapes without spatial DB support</div>
    </div>
  </div>
</div>

<div class="mt-3 muted" style="font-size:0.95rem">Prefer Quadtree / Geohash / S2 / H3 when the workload is point-heavy or highly dynamic.</div>

<!--
<div dir="rtl">

راهنمای انتخاب رو صریح بگیرید. ⁨R-tree⁩ وقتی می‌درخشه که شکل دارید. چندضلعی، خط، مستطیل. داده نسبتاً ثابت یا کم‌تغییره. و می‌خواید ایندکس داخل دیتابیس مکانی زندگی کنه. محدوده‌ی ارسال رستوران‌ها دقیقاً همین پروفایله.

ازش دور شید وقتی نقطه‌ها مدام جابه‌جا می‌شن، وقتی فقط نقطه‌های تقریباً یکنواخت تو مقیاس جهانی دارید، یا وقتی شکل خام دارید ولی زیرساخت دیتابیس مکانی ندارید. تو اون حالت‌ها ⁨quadtree⁩، ⁨Geohash⁩، یا سلول‌های جهانی مثل ⁨S2⁩ و ⁨H3⁩ معمولاً مناسب‌ترن. ایندکس رو با شکل کار انتخاب کنید، نه برعکس.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>
<h1 style="font-size:1.65rem">Summary of Spatial Indexes</h1>

<table class="sc-table flat mt-3" style="font-size:0.95rem">
  <thead>
    <tr>
      <th>Index</th>
      <th>Strength</th>
      <th>Weakness</th>
      <th>Good fit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#99f6e4; font-weight:800">R-tree</td>
      <td>Shapes, overlap, DB pages</td>
      <td>Costly frequent updates</td>
      <td>Zones, polygons in DBs</td>
    </tr>
    <tr>
      <td style="color:#fde68a; font-weight:800">Quadtree</td>
      <td>Uneven point density</td>
      <td>Awkward for big shapes</td>
      <td>Nearby points in memory</td>
    </tr>
    <tr>
      <td style="color:#bae6fd; font-weight:800">Geohash</td>
      <td>Simple ordered string key</td>
      <td>Boundaries, duplication for shapes</td>
      <td>Point radius search</td>
    </tr>
    <tr>
      <td style="color:#e9d5ff; font-weight:800">S2 / H3</td>
      <td>Global cell consistency</td>
      <td>More complexity</td>
      <td>Global coverage / analytics</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl">

جمع‌بندی مقایسه‌ای فصل. ⁨R-tree⁩ استاندارد شکل‌های پیچیده‌ست. با ⁨MBR⁩ فیلتر می‌کنه، با هندسه‌ی دقیق ⁨refine⁩ می‌کنه، هم‌پوشانی رو مدیریت می‌کنه، و روی صفحه‌ی دیسک تو دیتابیس‌های مکانی می‌شینه. ⁨Quadtree⁩ برای نقطه‌های نامتوازن تو حافظه. ⁨Geohash⁩ برای کلید رشته‌ای ساده و جستجوی شعاع نقطه‌ای. ⁨S2⁩ و ⁨H3⁩ برای پوشش سلولی جهانی یکدست‌تر با پیچیدگی بیشتر.

اگه یه چیز از این جلسه بمونه، همینه‌ست. برای محدوده‌های ارسال یه میلیون رستوران، شکل رو با مستطیل تقریبی ایندکس کنید، ارزون فیلتر کنید، دقیق ⁨refine⁩ کنید، و هم‌پوشانی رو پایین نگه دارید. مرسی که همراه بودید.

</div>
-->
