---
theme: default
title: Skip Lists
info: |
  Skip Lists — System Design Fundamentals, Session 123.
  A Persian-narrated educational video on probabilistic multi-level
  express lanes over sorted linked lists: coin-flip heights, expected
  O(log n) search/insert/delete, range scans, concurrency via localized
  updates and CAS, and production uses in Redis ZSET, RocksDB/LevelDB
  memtables, and Java ConcurrentSkipListMap.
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
  ogTitle: Skip Lists
  ogDescription: Fast ordered data without tree rotations
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 123</div>
<h1 style="font-size: 3.1rem; line-height: 1.02">Skip Lists</h1>
<div class="mt-3 text-xl muted leading-snug">Fast Ordered Data Without Tree Rotations</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Dynamic sorted collections</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Search, Insert, Delete · expected O(log n)</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip" style="font-size: 0.7rem; padding: 0.14rem 0.55rem">Probabilistic multi-level express lanes</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <rect x="16" y="16" width="200" height="288" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" />
  <text x="116" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Balanced Tree</text>
  <g class="sc-in" style="--d:.1s">
    <circle cx="116" cy="95" r="17" fill="rgba(251,113,133,0.28)" stroke="#fb7185" stroke-width="1.6" />
    <circle cx="68" cy="160" r="14" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <circle cx="164" cy="160" r="14" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <circle cx="46" cy="230" r="12" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <circle cx="90" cy="230" r="12" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <circle cx="142" cy="230" r="12" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <circle cx="186" cy="230" r="12" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <line x1="116" y1="112" x2="68" y2="146" stroke="#fb7185" stroke-width="1.5" />
    <line x1="116" y1="112" x2="164" y2="146" stroke="#fb7185" stroke-width="1.5" />
    <line x1="68" y1="174" x2="46" y2="218" stroke="#3a4d68" stroke-width="1.3" />
    <line x1="68" y1="174" x2="90" y2="218" stroke="#3a4d68" stroke-width="1.3" />
    <line x1="164" y1="174" x2="142" y2="218" stroke="#3a4d68" stroke-width="1.3" />
    <line x1="164" y1="174" x2="186" y2="218" stroke="#3a4d68" stroke-width="1.3" />
    <text x="116" y="275" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Rotations toward the root</text>
  </g>
  <rect x="244" y="16" width="200" height="288" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.6" />
  <text x="344" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Skip List</text>
  <g class="sc-in" style="--d:.25s">
    <text x="258" y="82" fill="#93a6bd" style="font-size:11px" font-weight="700">L3</text>
    <text x="258" y="138" fill="#93a6bd" style="font-size:11px" font-weight="700">L2</text>
    <text x="258" y="204" fill="#93a6bd" style="font-size:11px" font-weight="700">L1</text>
    <rect x="286" y="64" width="36" height="24" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <rect x="378" y="64" width="36" height="24" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <line x1="322" y1="76" x2="378" y2="76" stroke="#5eead4" stroke-width="1.6" />
    <text x="304" y="80" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">H</text>
    <text x="396" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">19</text>
    <rect x="286" y="120" width="36" height="24" rx="6" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <rect x="346" y="120" width="36" height="24" rx="6" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <rect x="406" y="120" width="36" height="24" rx="6" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <line x1="322" y1="132" x2="346" y2="132" stroke="#5eead4" stroke-width="1.5" />
    <line x1="382" y1="132" x2="406" y2="132" stroke="#5eead4" stroke-width="1.5" />
    <rect x="274" y="186" width="32" height="24" rx="6" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <rect x="316" y="186" width="32" height="24" rx="6" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <rect x="358" y="186" width="32" height="24" rx="6" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <rect x="400" y="186" width="32" height="24" rx="6" fill="rgba(42,63,92,0.75)" stroke="#2a3f5c" />
    <line x1="306" y1="198" x2="316" y2="198" stroke="#5eead4" stroke-width="1.4" />
    <line x1="348" y1="198" x2="358" y2="198" stroke="#5eead4" stroke-width="1.4" />
    <line x1="390" y1="198" x2="400" y2="198" stroke="#5eead4" stroke-width="1.4" />
    <text x="344" y="248" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Express lanes · local updates</text>
    <text x="344" y="272" text-anchor="middle" fill="#6d829b" style="font-size:11px">L1 bottom · L3 top</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی صد و بیست و سوم، <bdi dir="ltr">Skip Lists</bdi>. خیلی از سیستم‌ها باید داده را در حالی که مدام عوض می‌شود مرتب نگه دارند: لیدربورد بازی، بافر داخل حافظه‌ی دیتابیس، و نقشه‌های مرتب. اگر فقط یک بار مرتب کنیم و بعد دیگر ننویسیم، آرایه کافی است. مشکل از جایی شروع می‌شود که هر ثانیه هزاران امتیاز جابه‌جا می‌شود و ترتیب باید همیشه درست بماند.

روی کاور دو مسیر را کنار هم ببینید. سمت چپ یک درخت متوازن است. جست‌وجوی آن لگاریتمی است، ولی برای اینکه درخت کج نشود باید چرخش انجام شود و این به‌روزرسانی‌ها سمت ریشه جمع می‌شوند. سمت راست یک <bdi dir="ltr">Skip List</bdi> است: یک <bdi dir="ltr">Linked List</bdi> مرتب، به‌اضافه‌ی چند خط سریع که از روی بخشی از گره‌ها می‌پرند. سطح پایین همه‌ی کلیدها را دارد و سطح‌های بالا میانبرند.

قول این ویدئو مشخص است. جست‌وجو، درج و حذف در حالت مورد انتظار <bdi dir="ltr">O(log n)</bdi> می‌مانند، بدون چرخش درخت. ارتفاع هر گره با شیر یا خط انتخاب می‌شود، نه با یک الگوریتم بازتعادل سراسری. در ادامه‌ی جلسه همین ایده را در <bdi dir="ltr">Redis</bdi>، در مموری‌تیبل <bdi dir="ltr">RocksDB</bdi> و <bdi dir="ltr">LevelDB</bdi>، و در <bdi dir="ltr">ConcurrentSkipListMap</bdi> جاوا پیدا می‌کنیم و می‌بینیم چرا برای نوشتن همزمان انتخاب می‌شود.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">The Problem</div>
<h1 style="font-size:1.7rem">High-Throughput Gaming Leaderboard</h1>
<div class="sc-lead">Millions of players · thousands of score updates/sec · sorted by score</div>

<div class="mt-3" style="display:grid; grid-template-columns:1.05fr 1fr; gap:0.85rem">
  <div class="sc-card" style="padding:0.95rem 1.05rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Workload</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem">Millions of players</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Scores change constantly as people play · thousands of updates every second</div>
    <div class="mt-4 sc-card-sub" style="color:#fde68a; font-weight:700">The order must stay correct after every write</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Required operations</div>
    <ul class="sc-list pros mt-3" style="gap:0.45rem">
      <li class="item" style="font-size:0.92rem; padding:0.45rem 0.7rem 0.45rem 2.1rem !important">Update a player's score</li>
      <li class="item" style="font-size:0.92rem; padding:0.45rem 0.7rem 0.45rem 2.1rem !important">Display Top 100</li>
      <li class="item" style="font-size:0.92rem; padding:0.45rem 0.7rem 0.45rem 2.1rem !important">Find player rank</li>
      <li class="item" style="font-size:0.92rem; padding:0.45rem 0.7rem 0.45rem 2.1rem !important">Range scan (1,000–2,000 pts)</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

سناریوی ملموس این جلسه یک لیدربورد بازی آنلاین است. میلیون‌ها بازیکن داریم و هر کدام یک امتیاز. امتیاز با بازی کردن مدام عوض می‌شود و در هر ثانیه هزاران به‌روزرسانی می‌رسد. ساختار داده حق ندارد زیر این نوشتن قفل شود، و بعد از هر تغییر هم ترتیب امتیازها باید درست بماند. این همان جایی است که ساختمان‌های ایستا کم می‌آورند.

چهار عملیات را با صدای بلند بشمارید، چون بقیه‌ی جلسه به همین‌ها برمی‌گردد. اول، به‌روزرسانی امتیاز یک بازیکن. دوم، نمایش صد نفر برتر. سوم، پیدا کردن رتبه‌ی یک بازیکن مشخص بین بقیه. چهارم، اسکن بازه‌ای؛ مثلاً همه‌ی کسانی که امتیازشان بین هزار تا دو هزار است. هر چهار تا هم به داده‌ی مرتب نیاز دارند و هم به این که مرتب‌سازی بعد از هر نوشتن ارزان بماند.

اگر فقط صد نفر اول را بخواهیم، شاید یک هرم کوچک هم کار کند. ولی رتبه، بازه، و به‌روزرسانی همزمان یعنی باید کل مجموعه مرتب بماند و نقطه‌ی ورود هر کلید سریع پیدا شود. از اسلاید بعد می‌بینیم چرا آرایه‌ی مرتب و لیست پیوندیِ تنها، هر کدام یک طرف این معامله را می‌بازند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Basics Fall Short</div>
<h1 style="font-size:1.55rem">Why Arrays and Linked Lists Fall Short</h1>
<div class="sc-lead">Sorted data under continuous inserts · one side of the trade stays slow</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card bad" style="padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Sorted Array</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Binary search O(log n)</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Insertions shift later elements · millions of players can mean millions of moved slots · <b style="color:#fecaca">Insert O(n)</b></div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3" style="height:70px">
      <rect x="20" y="18" width="40" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="68" y="18" width="40" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="116" y="18" width="40" height="34" rx="6" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
      <text x="136" y="40" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">22</text>
      <rect x="180" y="18" width="40" height="34" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
      <rect x="228" y="18" width="40" height="34" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
      <rect x="276" y="18" width="40" height="34" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
      <text x="248" y="66" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">shift →</text>
    </svg>
  </div>
  <div class="sc-card bad" style="padding:0.9rem 1rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Sorted Linked List</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Pointer splice O(1)</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Once located, insert is a local splice · finding the spot walks node by node · <b style="color:#fecaca">Search O(n)</b></div>
    <svg viewBox="0 0 360 70" class="sc-svg mt-3" style="height:70px">
      <rect x="16" y="18" width="44" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="90" y="18" width="44" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="164" y="18" width="44" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="238" y="18" width="44" height="34" rx="6" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
      <rect x="312" y="18" width="36" height="34" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
      <line x1="60" y1="35" x2="90" y2="35" stroke="#fb7185" stroke-width="1.5" />
      <line x1="134" y1="35" x2="164" y2="35" stroke="#fb7185" stroke-width="1.5" />
      <line x1="208" y1="35" x2="238" y2="35" stroke="#fb7185" stroke-width="1.5" />
      <line x1="282" y1="35" x2="312" y2="35" stroke="#fb7185" stroke-width="1.5" />
      <text x="180" y="66" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">walk one-by-one</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

دو ساختمان پایه‌ای را جدا بررسی کنید، چون اسکپ‌لیست دقیقاً از ترکیب نقطه‌قوت هر دو ساخته می‌شود. <bdi dir="ltr">Sorted Array</bdi> جست‌وجوی دودویی دارد و زمان جست‌وجو <bdi dir="ltr">O(log n)</bdi> است. خانه‌ها کنار هم‌اند و پرش به وسط ارزان است. مشکل درج است. برای جا دادن امتیاز جدید باید همه‌ی عناصر بعد از محل درج یک خانه جابه‌جا شوند. با میلیون‌ها بازیکن، یک درج می‌تواند میلیون‌ها خانه را تکان دهد، پس درج <bdi dir="ltr">O(n)</bdi> است. روی شکل، خانه‌ی طلایی ۲۲ است و خانه‌های قرمز همان‌هایی‌اند که باید به راست بروند.

<bdi dir="ltr">Sorted Linked List</bdi> برعکس عمل می‌کند. وقتی محل را بدانید، درج فقط عوض کردن چند اشاره‌گر است و بقیه‌ی گره‌ها از جایشان تکان نمی‌خورند. هزینه‌ی واقعی پیدا کردن محل است. اندیس نداریم، پس نمی‌شود به وسط پرید. از سر لیست، گره به گره، جلو می‌رویم تا اولین کلیدی که بزرگ‌تر از مقدار جدید است. این پیمایش <bdi dir="ltr">O(n)</bdi> است. برای لیدربورد، هم جست‌وجو باید کوتاه باشد و هم درج. اسلاید بعد می‌پرسد چرا همان کار را به درخت متوازن نسپاریم.

</div>
-->

---
layout: default
class: sc
section: Trees
---

<div class="sc-kicker">Balanced Trees</div>
<h1 style="font-size:1.42rem">Why Not Balanced Trees? The Rotation Bottleneck</h1>
<div class="sc-lead">Red-Black and AVL stay O(log n) · rotations rewrite the path toward the root</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card bad" style="padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Balanced BST</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">O(log n), with rotations</div>
    <ul class="sc-list cons mt-3" style="gap:0.4rem">
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Red-Black and AVL rebalance by rotation</li>
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Insert and delete rewrite the root path</li>
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Concurrent writers meet near the root</li>
    </ul>
  </div>
  <div class="sc-card good" style="padding:0.85rem 1rem">
    <div class="sc-chip good" style="font-size:0.68rem">Skip List</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Similar speed, local edits</div>
    <ul class="sc-list pros mt-3" style="gap:0.4rem">
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Expected O(log n) search, insert, delete</li>
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Splice only the neighbor pointers</li>
      <li class="item" style="font-size:0.88rem; padding:0.42rem 0.65rem 0.42rem 2rem !important">Distant keys rarely share an update</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl">

درخت جست‌وجوی متوازن، مثل <bdi dir="ltr">Red-Black</bdi> و <bdi dir="ltr">AVL</bdi>، روی کاغذ همان قول را می‌دهد: جست‌وجو، درج و حذف <bdi dir="ltr">O(log n)</bdi>. پس چرا لیدربورد و مموری‌تیبل سراغش نمی‌روند؟ چون حفظ تعادل ارزان نیست. بعد از درج یا حذف، ممکن است لازم شود چند گره بچرخند تا ارتفاع دوباره لگاریتمی شود. این چرخش‌ها فقط برگ را عوض نمی‌کنند؛ اغلب بخشی از مسیر تا ریشه را بازنویسی می‌کنند.

همین مسیر مشترک، گلوگاه همزمانی است. دو درجی که کلیدشان خیلی از هم دور است، نزدیک ریشه به هم می‌رسند. نخ‌ها باید روی همان گره‌های بالایی صبر کنند، حتی اگر داده‌شان هیچ اشتراکی نداشته باشد. <bdi dir="ltr">Skip List</bdi> عملکرد مورد انتظار مشابهی دارد، ولی ساختمانش ساده‌تر است: به‌جای چرخش، فقط اشاره‌گر همسایه‌ها را عوض می‌کنیم. کلیدهای دور به‌ندرت روی یک اشاره‌گر مشترک می‌نویسند. از این‌جا به بعد شکل همین میانبرها را می‌سازیم و بعداً به قفل و <bdi dir="ltr">CAS</bdi> برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Express Lanes</div>
<h1 style="font-size:1.42rem">The Express Lane Concept (subway local vs express)</h1>
<div class="sc-lead">Local stops at every key · express skips ahead · transfer when the next stop overshoots</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="36" y="36" fill="#fde68a" style="font-size:13px" font-weight="800">Express</text>
    <line x1="90" y1="30" x2="850" y2="30" stroke="#f4c14a" stroke-width="2" />
    <g>
      <circle cx="100" cy="30" r="16" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="1.8" />
      <text x="100" y="35" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">H</text>
      <circle cx="460" cy="30" r="16" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="1.8" />
      <text x="460" y="35" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">19</text>
      <circle cx="820" cy="30" r="16" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" stroke-width="1.8" />
      <text x="820" y="35" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">50</text>
    </g>
    <text x="280" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:12px">long hop</text>
    <text x="640" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:12px">long hop</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="460" :y1="52" :x2="460" :y2="168" color="#5eead4" :width="2" />
    <text x="500" y="120" fill="#99f6e4" style="font-size:12px" font-weight="700">transfer</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <text x="36" y="176" fill="#99f6e4" style="font-size:13px" font-weight="800">Local</text>
    <line x1="90" y1="210" x2="850" y2="210" stroke="#5eead4" stroke-width="2" />
    <g>
      <circle cx="100" cy="210" r="15" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
      <circle cx="190" cy="210" r="15" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <circle cx="280" cy="210" r="15" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <circle cx="370" cy="210" r="15" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <circle cx="460" cy="210" r="15" fill="rgba(94,234,212,0.22)" stroke="#5eead4" />
      <circle cx="550" cy="210" r="15" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <circle cx="640" cy="210" r="15" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
      <circle cx="730" cy="210" r="15" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
      <circle cx="820" cy="210" r="15" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
      <text x="100" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">H</text>
      <text x="190" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">3</text>
      <text x="280" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">7</text>
      <text x="370" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">12</text>
      <text x="460" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">19</text>
      <text x="550" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">25</text>
      <text x="640" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">31</text>
      <text x="730" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">42</text>
      <text x="820" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">50</text>
    </g>
  </g>
  <text x="460" y="268" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Same sorted keys · extra forward pointers are the express tracks</text>
</svg>

<!--
<div dir="rtl">

تصویر را مثل مترو بگویید، چون قانون جست‌وجو دقیقاً همین است. قطار محلی در هر ایستگاه می‌ایستد. این سطح اول اسکپ‌لیست است: همه‌ی امتیازها به ترتیب روی آن هستند و از هر گره به گره بعدی یک قدم راه است. قطار سریع فقط در چند ایستگاه توقف دارد. روی شکل، خط بالا از سر لیست به ۱۹ و بعد به ۵۰ می‌پرد. فاصله‌ی بین این ایستگاه‌ها همان میانبری است که در لیست معمولی وجود ندارد.

مسافر تا وقتی ایستگاه بعدیِ سریع از مقصدش جلوتر نرفته، سوار سریع می‌ماند. لحظه‌ای که توقف بعدی از هدف رد شد، در همان ایستگاه پیاده می‌شود و به خط محلی منتقل می‌شود. فلش فیروزه‌ای همین انتقال است. کلیدها یکی‌اند؛ چیزی که اضافه شده چند اشاره‌گر روبه‌جلو است، نه یک کپی جدا از داده. اسلاید بعد همین تصویر را با سه سطح و ارتفاع واقعی گره‌ها دقیق می‌کند: گره ۱۹ روی هر سه خط حضور دارد و گره ۳۱ روی خط سریع میانی در دسترس است.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">Structure</div>
<h1 style="font-size:1.55rem">Anatomy of a Skip List</h1>
<div class="sc-lead">Scores 3, 7, 12, 19, 25, 31, 42, 50 · Head sentinel · 19 lives on L1, L2, and L3</div>

<svg viewBox="0 0 920 268" class="sc-svg">
  <defs>
    <marker id="sk6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#5eead4" />
    </marker>
  </defs>
  <rect x="448" y="8" width="62" height="168" rx="12" fill="rgba(94,234,212,0.07)" stroke="rgba(94,234,212,0.4)" />
  <text x="28" y="40" fill="#93a6bd" style="font-size:13px" font-weight="800">L3</text>
  <text x="28" y="100" fill="#93a6bd" style="font-size:13px" font-weight="800">L2</text>
  <text x="28" y="160" fill="#93a6bd" style="font-size:13px" font-weight="800">L1</text>
  <line x1="135" y1="48" x2="135" y2="74" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="135" y1="104" x2="135" y2="130" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="307" y1="104" x2="307" y2="130" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="479" y1="48" x2="479" y2="74" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="479" y1="104" x2="479" y2="130" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="651" y1="104" x2="651" y2="130" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="823" y1="48" x2="823" y2="74" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="823" y1="104" x2="823" y2="130" stroke="#3a4d68" stroke-width="1.4" />
  <line x1="158" y1="33" x2="452" y2="33" stroke="#5eead4" stroke-width="1.8" marker-end="url(#sk6)" />
  <line x1="502" y1="33" x2="796" y2="33" stroke="#5eead4" stroke-width="1.8" marker-end="url(#sk6)" />
  <line x1="158" y1="93" x2="280" y2="93" stroke="#5eead4" stroke-width="1.6" marker-end="url(#sk6)" />
  <line x1="330" y1="93" x2="452" y2="93" stroke="#5eead4" stroke-width="1.6" marker-end="url(#sk6)" />
  <line x1="502" y1="93" x2="624" y2="93" stroke="#5eead4" stroke-width="1.6" marker-end="url(#sk6)" />
  <line x1="674" y1="93" x2="796" y2="93" stroke="#5eead4" stroke-width="1.6" marker-end="url(#sk6)" />
  <line x1="158" y1="153" x2="194" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="244" y1="153" x2="280" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="330" y1="153" x2="366" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="416" y1="153" x2="452" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="502" y1="153" x2="538" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="588" y1="153" x2="624" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="674" y1="153" x2="710" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <line x1="760" y1="153" x2="796" y2="153" stroke="#5eead4" stroke-width="1.3" marker-end="url(#sk6)" />
  <g fill="#eaf0f8" font-weight="800">
    <rect x="112" y="18" width="46" height="30" rx="7" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <rect x="112" y="78" width="46" height="30" rx="7" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <rect x="112" y="138" width="46" height="30" rx="7" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" />
    <rect x="198" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="284" y="78" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="284" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="370" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="456" y="18" width="46" height="30" rx="7" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <rect x="456" y="78" width="46" height="30" rx="7" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <rect x="456" y="138" width="46" height="30" rx="7" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <rect x="542" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="628" y="78" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="628" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="714" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="18" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="78" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="138" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="135" y="38" text-anchor="middle" fill="#fde68a" style="font-size:13px">H</text>
    <text x="135" y="98" text-anchor="middle" fill="#fde68a" style="font-size:13px">H</text>
    <text x="135" y="158" text-anchor="middle" fill="#fde68a" style="font-size:13px">H</text>
    <text x="221" y="158" text-anchor="middle" style="font-size:13px">3</text>
    <text x="307" y="98" text-anchor="middle" style="font-size:13px">7</text>
    <text x="307" y="158" text-anchor="middle" style="font-size:13px">7</text>
    <text x="393" y="158" text-anchor="middle" style="font-size:13px">12</text>
    <text x="479" y="38" text-anchor="middle" fill="#99f6e4" style="font-size:13px">19</text>
    <text x="479" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:13px">19</text>
    <text x="479" y="158" text-anchor="middle" fill="#99f6e4" style="font-size:13px">19</text>
    <text x="565" y="158" text-anchor="middle" style="font-size:13px">25</text>
    <text x="651" y="98" text-anchor="middle" style="font-size:13px">31</text>
    <text x="651" y="158" text-anchor="middle" style="font-size:13px">31</text>
    <text x="737" y="158" text-anchor="middle" style="font-size:13px">42</text>
    <text x="823" y="38" text-anchor="middle" style="font-size:13px">50</text>
    <text x="823" y="98" text-anchor="middle" style="font-size:13px">50</text>
    <text x="823" y="158" text-anchor="middle" style="font-size:13px">50</text>
  </g>
  <text x="460" y="214" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">L3: H → 19 → 50 · L2 includes 19 → 31 · L1 holds every key</text>
  <text x="460" y="242" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Heights — H:3 · 3:1 · 7:2 · 12:1 · 19:3 · 25:1 · 31:2 · 42:1 · 50:3</text>
</svg>

<!--
<div dir="rtl">

این شکل را آهسته بخوانید، چون جست‌وجو و درج بعدی دقیقاً روی همین چینش است. کلیدها از چپ به راست مرتب‌اند: ۳، ۷، ۱۲، ۱۹، ۲۵، ۳۱، ۴۲ و ۵۰. ستون چپ <bdi dir="ltr">Head</bdi> است؛ یک نگهبان که خودش امتیاز بازیکن نیست و از هر سطح می‌شود حرکت را از آن شروع کرد. سطح یک، پایین تصویر، همه‌ی گره‌ها را دارد. سطح دو و سه زیرمجموعه‌اند؛ خط سریع.

ارتفاع‌ها را از روی برج هر ستون بشمارید. هد و ۱۹ و ۵۰ ارتفاع سه دارند، پس در هر سه سطح حاضرند. ۷ و ۳۱ ارتفاع دو دارند، پس سطح یک و دو. بقیه فقط روی سطح یک نشسته‌اند: ۳، ۱۲، ۲۵ و ۴۲. برج فیروزه‌ای، گرهِ ۱۹ است؛ تنها کلید میانی که تا سطح سوم بالا آمده. برای همین از هد در سطح سوم یک پرش مستقیم به ۱۹ هست و پرش بعدی به ۵۰. در سطح دوم، از ۱۹ می‌شود مستقیم به ۳۱ رفت. این همان میانبری است که در جست‌وجوی هدف ۳۱ استفاده می‌کنیم. هر مستطیل یک اشاره‌گر روبه‌جلو در آن سطح است، و خط عمودی کمرنگ می‌گوید این چند جعبه در واقع یک گره‌اند.

</div>
-->

---
layout: default
class: sc
section: Search
---

<div class="sc-kicker">Search</div>
<h1 style="font-size:1.48rem">Step-by-Step Search: Finding Target 31</h1>
<div class="sc-lead">Move right while next &lt; target · drop when next &gt; target · yellow visited, red overshoot, cyan found</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <defs>
    <marker id="sk7m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#3a4d68" />
    </marker>
    <marker id="sk7g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#f4c14a" />
    </marker>
    <marker id="sk7r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#fb7185" />
    </marker>
    <marker id="sk7c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#5eead4" />
    </marker>
  </defs>
  <text x="28" y="36" fill="#93a6bd" style="font-size:12px" font-weight="800">L3</text>
  <text x="28" y="92" fill="#93a6bd" style="font-size:12px" font-weight="800">L2</text>
  <text x="28" y="148" fill="#93a6bd" style="font-size:12px" font-weight="800">L1</text>
  <g stroke="#3a4d68" stroke-width="1.2" fill="none">
    <line x1="158" y1="29" x2="452" y2="29" marker-end="url(#sk7m)" v-click.hide="1" />
    <line x1="502" y1="29" x2="796" y2="29" marker-end="url(#sk7m)" v-click.hide="2" />
    <line x1="158" y1="85" x2="280" y2="85" marker-end="url(#sk7m)" />
    <line x1="330" y1="85" x2="452" y2="85" marker-end="url(#sk7m)" />
    <line x1="502" y1="85" x2="624" y2="85" marker-end="url(#sk7m)" v-click.hide="3" />
    <line x1="674" y1="85" x2="796" y2="85" marker-end="url(#sk7m)" />
    <line x1="158" y1="141" x2="194" y2="141" marker-end="url(#sk7m)" />
    <line x1="244" y1="141" x2="280" y2="141" marker-end="url(#sk7m)" />
    <line x1="330" y1="141" x2="366" y2="141" marker-end="url(#sk7m)" />
    <line x1="416" y1="141" x2="452" y2="141" marker-end="url(#sk7m)" />
    <line x1="502" y1="141" x2="538" y2="141" marker-end="url(#sk7m)" />
    <line x1="588" y1="141" x2="624" y2="141" marker-end="url(#sk7m)" />
    <line x1="674" y1="141" x2="710" y2="141" marker-end="url(#sk7m)" />
    <line x1="760" y1="141" x2="796" y2="141" marker-end="url(#sk7m)" />
  </g>
  <g>
    <rect x="112" y="14" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="112" y="70" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="112" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="198" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="284" y="70" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="284" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="370" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="456" y="14" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="456" y="70" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="456" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="542" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="628" y="70" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="628" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="714" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="14" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="70" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="800" y="126" width="46" height="30" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="135" y="34" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">H</text>
    <text x="135" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">H</text>
    <text x="135" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">H</text>
    <text x="221" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">3</text>
    <text x="307" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">7</text>
    <text x="307" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">7</text>
    <text x="393" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">12</text>
    <text x="479" y="34" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">19</text>
    <text x="479" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">19</text>
    <text x="479" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">19</text>
    <text x="565" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">25</text>
    <text x="651" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">31</text>
    <text x="651" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">31</text>
    <text x="737" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">42</text>
    <text x="823" y="34" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">50</text>
    <text x="823" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">50</text>
    <text x="823" y="146" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">50</text>
  </g>
  <g v-click="1">
    <line x1="158" y1="29" x2="452" y2="29" stroke="#f4c14a" stroke-width="2.2" marker-end="url(#sk7g)" />
    <rect x="112" y="14" width="46" height="30" rx="7" fill="#3f3210" stroke="#f4c14a" stroke-width="2" />
    <rect x="456" y="14" width="46" height="30" rx="7" fill="#3f3210" stroke="#f4c14a" stroke-width="2" />
    <text x="135" y="34" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">H</text>
    <text x="479" y="34" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">19</text>
    <text x="460" y="196" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Step 1 · Head L3 → 19 · 19 &lt; 31 · move right</text>
  </g>
  <g v-click="2">
    <line x1="502" y1="29" x2="796" y2="29" stroke="#fb7185" stroke-width="2.2" marker-end="url(#sk7r)" />
    <line x1="479" y1="46" x2="479" y2="68" stroke="#fb7185" stroke-width="2.2" marker-end="url(#sk7r)" />
    <rect x="800" y="14" width="46" height="30" rx="7" fill="#4a1824" stroke="#fb7185" stroke-width="2" />
    <rect x="456" y="70" width="46" height="30" rx="7" fill="#3f3210" stroke="#f4c14a" stroke-width="2" />
    <text x="823" y="34" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">50</text>
    <text x="479" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">19</text>
    <text x="460" y="222" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Next is 50 &gt; 31 · drop to L2, still standing on 19</text>
  </g>
  <g v-click="3">
    <line x1="502" y1="85" x2="624" y2="85" stroke="#5eead4" stroke-width="2.4" marker-end="url(#sk7c)" />
    <rect x="628" y="70" width="46" height="30" rx="7" fill="#0e3a36" stroke="#5eead4" stroke-width="2.2" />
    <text x="651" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">31</text>
    <text x="460" y="250" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Step 2 · L2 at 19 → 31 found · ~3 checks vs 6 on L1</text>
  </g>
</svg>

<!--
<div dir="rtl">

قانون را قبل از کلیک بگویید و بعد همان را روی شکل اجرا کنید. تا وقتی مقدار بعدی از هدف کوچک‌تر است به راست حرکت کنید. اگر بعدی از هدف بزرگ‌تر شد، در همان گره یک سطح پایین بیایید. اگر بعدی برابر هدف بود، جست‌وجو تمام است. هدف ما ۳۱ است و از <bdi dir="ltr">Head</bdi> در سطح سوم شروع می‌کنیم. سطح سوم فقط هد، ۱۹ و ۵۰ را دارد.

کلیک اول: بعدیِ هد در سطح سوم ۱۹ است. ۱۹ از ۳۱ کوچک‌تر است، پس به راست می‌رویم. هر دو جعبه زرد می‌شوند؛ یعنی دیده‌شده‌اند. کلیک دوم: بعدیِ ۱۹ در همان سطح ۵۰ است و ۵۰ از ۳۱ بزرگ‌تر است. ۵۰ قرمز می‌شود، چون پرش از روی هدف رد شده. پایین می‌آییم و هنوز روی ۱۹ هستیم، این بار در سطح دوم. کلیک سوم: بعدیِ ۱۹ در سطح دوم خود ۳۱ است. برابر هدف است، پس فیروزه‌ای روشن می‌شود.

سه بررسی داشتیم: ۱۹، ۵۰ و ۳۱. اگر فقط سطح اول را قدم‌به‌قدم می‌رفتیم باید ۳، ۷، ۱۲، ۱۹، ۲۵ و ۳۱ را می‌دیدیم؛ شش گره. اختلاف همین خط سریع است. بیشتر راه را بالا طی کردیم و فقط یک بار برای فرود آمدن سطح عوض کردیم. این همان الگویی است که در اسلاید ریاضی، انتظار لگاریتمی‌اش را حساب می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Analysis
---

<div class="sc-kicker">Expectation</div>
<h1 style="font-size:1.55rem">The Math of Logarithmic Search</h1>
<div class="sc-lead">Each higher level holds about half the nodes · ~2 steps per level · expected O(log n)</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <text x="40" y="36" fill="#93a6bd" style="font-size:13px" font-weight="700">Nodes still in play</text>
    <rect x="250" y="52" width="420" height="26" rx="6" fill="rgba(94,234,212,0.28)" />
    <text x="240" y="70" text-anchor="end" fill="#eaf0f8" style="font-size:13px" font-weight="700">1,000,000</text>
    <rect x="355" y="86" width="210" height="26" rx="6" fill="rgba(94,234,212,0.24)" />
    <text x="345" y="104" text-anchor="end" fill="#eaf0f8" style="font-size:13px" font-weight="700">500,000</text>
    <rect x="407" y="120" width="106" height="26" rx="6" fill="rgba(94,234,212,0.2)" />
    <text x="397" y="138" text-anchor="end" fill="#eaf0f8" style="font-size:13px" font-weight="700">250,000</text>
    <rect x="434" y="154" width="52" height="26" rx="6" fill="rgba(244,193,74,0.28)" />
    <text x="424" y="172" text-anchor="end" fill="#eaf0f8" style="font-size:13px" font-weight="700">125,000</text>
    <text x="460" y="206" text-anchor="middle" fill="#93a6bd" style="font-size:18px" font-weight="800">· · ·</text>
    <rect x="452" y="218" width="16" height="22" rx="4" fill="rgba(244,193,74,0.45)" />
    <text x="442" y="234" text-anchor="end" fill="#fde68a" style="font-size:13px" font-weight="800">1</text>
    <text x="480" y="234" fill="#fde68a" style="font-size:13px" font-weight="700">~20 levels</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="680" y="58" width="210" height="180" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" />
    <text x="785" y="96" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">~2 steps</text>
    <text x="785" y="120" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">per level</text>
    <text x="785" y="162" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">O(log n)</text>
    <text x="785" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:12px">expected search</text>
  </g>
</svg>

<!--
<div dir="rtl">

حالا همان تصویر مترو را با عدد ببینید. اگر هر سطح تقریباً نیمی از گره‌های سطح پایین‌تر را نگه دارد، یک میلیون کلید خیلی زود آب می‌شود: پانصد هزار، دویست و پنجاه هزار، و همین‌طور نصف، تا به حدود یک گره در بالاترین سطح برسیم. تعداد این نصف‌شدن‌ها حول‌وحوش بیست سطح است، چون لگاریتم بر پایه‌ی دوِ یک میلیون نزدیک بیست است. هرم روی اسلاید همین نردبان است، نه یک بنچمارک اندازه‌گیری‌شده.

در هر سطح، قبل از این که پرش بعدی از هدف بزرگ‌تر شود و مجبور شویم پایین بیاییم، انتظار حدود دو قدم به راست را داریم. پس هزینه‌ی جست‌وجو تقریباً تعداد سطح‌ها ضرب در چند قدم در هر سطح است. این همان شکل <bdi dir="ltr">O(log n)</bdi> است: با دو برابر شدن داده، فقط حدود یک سطح و چند مقایسه اضافه می‌شود، نه دو برابر شدن کار. این انتظار است، نه سقف قطعی. اسلاید کارایی جداگانه می‌گوید بدترین حالت هنوز خطی است، ولی با شیر یا خط منصفانه تقریباً پیش نمی‌آید. درج و حذف هم همین مسیر جست‌وجو را می‌روند و بعد فقط چند اشاره‌گر محلی را عوض می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Heights
---

<div class="sc-kicker">Random Height</div>
<h1 style="font-size:1.55rem">Choosing Node Heights: Coin Flips</h1>
<div class="sc-lead">Heads promotes one level · Tails stops · cap the tower at 16 or 32 · no rebalance pass</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <rect x="36" y="24" width="270" height="210" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="171" y="54" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Tails first</text>
    <text x="171" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">stop immediately</text>
    <rect x="146" y="150" width="50" height="32" rx="7" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="171" y="171" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">L1</text>
    <text x="171" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">height 1</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="326" y="24" width="270" height="210" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="461" y="54" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Heads, then Tails</text>
    <text x="461" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">promote once</text>
    <rect x="436" y="108" width="50" height="32" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <rect x="436" y="150" width="50" height="32" rx="7" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="461" y="129" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">L2</text>
    <text x="461" y="171" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">L1</text>
    <text x="461" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">height 2</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="616" y="24" width="270" height="210" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="751" y="54" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Heads, Heads, Tails</text>
    <text x="751" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">promote twice</text>
    <rect x="726" y="100" width="50" height="28" rx="7" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" />
    <rect x="726" y="132" width="50" height="28" rx="7" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <rect x="726" y="164" width="50" height="28" rx="7" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
    <text x="751" y="119" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">L3</text>
    <text x="751" y="151" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">L2</text>
    <text x="751" y="183" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">L1</text>
    <text x="751" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">height 3</text>
  </g>
  <text x="460" y="270" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Every node starts on L1 · MaxLevel 16 or 32 stops a rare lucky streak</text>
</svg>

<!--
<div dir="rtl">

ارتفاع را با چرخش درخت انتخاب نمی‌کنیم. هر گره جدید از سطح یک شروع می‌شود، چون همه‌ی کلیدها باید روی خط محلی باشند. بعد یک سکه می‌اندازیم. شیر یعنی یک سطح بالاتر هم ساخته شود و دوباره بیندازیم. خط یعنی همان‌جا بایستیم. پس اگر اولین پرتاب خط باشد، ارتفاع یک است. شیر و بعد خط، ارتفاع دو می‌شود: سطح یک و دو. دو شیر و بعد خط، ارتفاع سه. ستون وسط همان ارتفاعی است که دقیقه‌ی بعد برای امتیاز ۲۲ در می‌آید.

اگر سکه مدام شیر بیاید، برج بی‌نهایت بلند نمی‌شود. یک سقف می‌گذاریم؛ معمولاً ۱۶ یا ۳۲ سطح. این سقف جلوی یک خوش‌شانسی نادر را می‌گیرد و ارتفاع کل ساختمان را محدود می‌کند. نکته‌ی طراحی این است که هیچ گذری برای بازتعادل کل لیست لازم نیست. توزیع ارتفاع‌ها در طول درج‌های بعدی، به‌طور مورد انتظار، همان هرمی را می‌سازد که سطح‌هایش نصف می‌شوند. گاهی یک برج کوتاه می‌ماند و گاهی یکی تا بالا می‌رود، مثل گرهِ ۱۹ در مثال ما. الگوریتم مجبور نیست بعد از هر درج شکل را اصلاح کند.

</div>
-->

---
layout: default
class: sc
section: Insert
---

<div class="sc-kicker">Insert</div>
<h1 style="font-size:1.45rem">Step-by-Step Insertion: Adding Score 22</h1>
<div class="sc-lead">Search records the last node on each level · coin flips choose height 2 · splice L1 and L2</div>

<svg viewBox="0 0 920 312" class="sc-svg">
  <defs>
    <marker id="sk10t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#5eead4" />
    </marker>
    <marker id="sk10g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#f4c14a" />
    </marker>
  </defs>
  <rect x="16" y="8" width="290" height="52" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <rect x="316" y="8" width="290" height="52" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <rect x="616" y="8" width="290" height="52" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="161" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="800">PHASE 1 · SEARCH</text>
  <text x="161" y="48" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">update = [19, 19, 19]</text>
  <text x="461" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="800">PHASE 2 · COIN FLIPS</text>
  <text x="461" y="48" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Heads, Tails · height 2</text>
  <text x="761" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="800">PHASE 3 · SPLICE</text>
  <text x="761" y="48" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">L1 and L2 only</text>
  <rect v-click="1" x="16" y="8" width="290" height="52" rx="10" fill="none" stroke="#f4c14a" stroke-width="2.2" />
  <rect v-click="2" x="316" y="8" width="290" height="52" rx="10" fill="none" stroke="#f4c14a" stroke-width="2.2" />
  <rect v-click="3" x="616" y="8" width="290" height="52" rx="10" fill="none" stroke="#5eead4" stroke-width="2.2" />

  <text x="28" y="96" fill="#93a6bd" style="font-size:12px" font-weight="800">L3</text>
  <text x="28" y="156" fill="#93a6bd" style="font-size:12px" font-weight="800">L2</text>
  <text x="28" y="216" fill="#93a6bd" style="font-size:12px" font-weight="800">L1</text>

  <line x1="150" y1="88" x2="760" y2="88" stroke="#5eead4" stroke-width="1.7" marker-end="url(#sk10t)" />
  <g v-click.hide="3">
    <line x1="150" y1="148" x2="520" y2="148" stroke="#5eead4" stroke-width="1.7" marker-end="url(#sk10t)" />
    <line x1="150" y1="208" x2="360" y2="208" stroke="#5eead4" stroke-width="1.7" marker-end="url(#sk10t)" />
  </g>
  <g v-click="3">
    <line x1="150" y1="148" x2="250" y2="148" stroke="#f4c14a" stroke-width="2" marker-end="url(#sk10g)" />
    <line x1="316" y1="148" x2="520" y2="148" stroke="#f4c14a" stroke-width="2" marker-end="url(#sk10g)" />
    <line x1="150" y1="208" x2="250" y2="208" stroke="#f4c14a" stroke-width="2" marker-end="url(#sk10g)" />
    <line x1="316" y1="208" x2="360" y2="208" stroke="#f4c14a" stroke-width="2" marker-end="url(#sk10g)" />
    <rect x="254" y="132" width="62" height="32" rx="8" fill="#3f3210" stroke="#f4c14a" stroke-width="2" />
    <rect x="254" y="192" width="62" height="32" rx="8" fill="#3f3210" stroke="#f4c14a" stroke-width="2" />
    <text x="285" y="153" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">22</text>
    <text x="285" y="213" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">22</text>
  </g>

  <rect x="80" y="72" width="70" height="32" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
  <rect x="764" y="72" width="70" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="80" y="132" width="70" height="32" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
  <rect x="524" y="132" width="70" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="80" y="192" width="70" height="32" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
  <rect x="364" y="192" width="70" height="32" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <text x="115" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">19</text>
  <text x="799" y="93" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">50</text>
  <text x="115" y="153" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">19</text>
  <text x="559" y="153" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">31</text>
  <text x="115" y="213" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">19</text>
  <text x="399" y="213" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">25</text>

  <g v-click="1">
    <rect x="80" y="72" width="70" height="32" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
    <rect x="80" y="132" width="70" height="32" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
    <rect x="80" y="192" width="70" height="32" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
  </g>
  <text x="460" y="268" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">L1 splice between 19 and 25 · L2 splice between 19 and 31 · L3 unchanged</text>
  <text v-click="2" x="460" y="294" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Height 2 means the new node is linked on L1 and L2 only</text>
</svg>

<!--
<div dir="rtl">

درج ۲۲ سه فاز دارد و هر کلیک یک فاز را روشن می‌کند. فاز اول خود جست‌وجوست، با یک دفترچه‌ی اضافه. هنگام پایین آمدن، آخرین گره‌ای که در هر سطح دیده‌ایم را نگه می‌داریم؛ همان گره‌ای که اشاره‌گرش باید عوض شود. برای ۲۲، در سطح سوم از هد به ۱۹ می‌رویم و بعدی ۵۰ است، پس ۱۹ ثبت می‌شود. در سطح دوم بعدیِ ۱۹ برابر ۳۱ است و از ۲۲ بزرگ‌تر است. در سطح اول بعدی ۲۵ است. هر سه سطح، ۱۹ را به عنوان آخرین گره گزارش می‌کنند. آرایه‌ی به‌روزرسانی می‌شود: ۱۹ و ۱۹ و ۱۹. کلیک اول حلقه‌ی طلایی را دور همین سه جعبه می‌گذارد.

کلیک دوم سکه‌هاست. برای این مثال ارتفاع دو درآمده: یک شیر، بعد خط. یعنی گرهِ جدید روی سطح یک و دو زندگی می‌کند و به سطح سوم نمی‌رسد. برای همین پیوند ۱۹ به ۵۰ در بالا دست نمی‌خورد. کلیک سوم وصل کردن است. در سطح اول، ۲۲ بین ۱۹ و ۲۵ قرار می‌گیرد. در سطح دوم، ۲۲ بین ۱۹ و ۳۱ قرار می‌گیرد. دو اشاره‌گر از ۱۹ به ۲۲ می‌آیند و دو اشاره‌گر از ۲۲ به همسایه‌های قبلی می‌روند. هیچ چرخشی نیست. اگر سکه ارتفاع یک می‌داد، فقط ردیف پایین عوض می‌شد. اگر ارتفاع سه می‌شد، سطح سوم هم بین ۱۹ و ۵۰ باز می‌شد.

</div>
-->

---
layout: default
class: sc
section: Delete
---

<div class="sc-kicker">Delete</div>
<h1 style="font-size:1.5rem">Deletion: Clean Local Unlinking of 19</h1>
<div class="sc-lead">19 sits on L1, L2, and L3 · find each predecessor · bypass 19 · zero rotations</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <defs>
    <marker id="sk11m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#3a4d68" />
    </marker>
    <marker id="sk11t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#5eead4" />
    </marker>
  </defs>
  <text x="36" y="52" fill="#93a6bd" style="font-size:13px" font-weight="800">L3</text>
  <text x="36" y="122" fill="#93a6bd" style="font-size:13px" font-weight="800">L2</text>
  <text x="36" y="192" fill="#93a6bd" style="font-size:13px" font-weight="800">L1</text>
  <g v-click.hide="2" stroke="#6d829b" stroke-width="1.7" fill="none">
    <line x1="230" y1="44" x2="400" y2="44" marker-end="url(#sk11m)" />
    <line x1="470" y1="44" x2="640" y2="44" marker-end="url(#sk11m)" />
    <line x1="230" y1="114" x2="400" y2="114" marker-end="url(#sk11m)" />
    <line x1="470" y1="114" x2="640" y2="114" marker-end="url(#sk11m)" />
    <line x1="230" y1="184" x2="400" y2="184" marker-end="url(#sk11m)" />
    <line x1="470" y1="184" x2="640" y2="184" marker-end="url(#sk11m)" />
  </g>
  <rect x="150" y="26" width="80" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
  <rect x="400" y="26" width="70" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
  <rect x="640" y="26" width="80" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="150" y="96" width="80" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="400" y="96" width="70" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
  <rect x="640" y="96" width="80" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="150" y="166" width="80" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <rect x="400" y="166" width="70" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
  <rect x="640" y="166" width="80" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
  <text x="190" y="50" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">H</text>
  <text x="435" y="50" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">19</text>
  <text x="680" y="50" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">50</text>
  <text x="190" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">7</text>
  <text x="435" y="120" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">19</text>
  <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">31</text>
  <text x="190" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">12</text>
  <text x="435" y="190" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">19</text>
  <text x="680" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">25</text>
  <g v-click="1">
    <rect x="150" y="26" width="80" height="36" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
    <rect x="150" y="96" width="80" height="36" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
    <rect x="150" y="166" width="80" height="36" rx="8" fill="none" stroke="#f4c14a" stroke-width="2.4" />
    <text x="460" y="236" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Predecessors · L3 Head · L2 node 7 · L1 node 12</text>
  </g>
  <g v-click="2" fill="none" stroke="#5eead4" stroke-width="2.2">
    <path d="M230 40 Q 435 0 640 40" marker-end="url(#sk11t)" />
    <path d="M230 110 Q 435 70 640 110" marker-end="url(#sk11t)" />
    <path d="M230 180 Q 435 140 640 180" marker-end="url(#sk11t)" />
    <text x="460" y="272" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Bypass on all 3 levels · H→50 · 7→31 · 12→25 · 0 rotations</text>
  </g>
</svg>

<!--
<div dir="rtl">

حذف ۱۹ آموزنده است، چون این گره روی هر سه سطح حضور دارد و با این حال کار هنوز محلی است. اول باید در هر سطحی که ۱۹ هست، گره قبلی را پیدا کنیم؛ همان که اشاره‌گرش به ۱۹ ختم می‌شود. در سطح سوم، قبلی <bdi dir="ltr">Head</bdi> است. در سطح دوم، قبلی ۷ است، چون پرش سطح دوم از ۷ به ۱۹ می‌رود. در سطح اول، قبلی ۱۲ است. کلیک اول این سه قبلی را طلایی می‌کند. خود ۱۹ در هر سه ردیف قرمز مانده تا معلوم باشد چه کسی خارج می‌شود.

کلیک دوم پیوندها را از روی ۱۹ رد می‌کند. اشاره‌گر هد در سطح سوم، به‌جای ۱۹، به ۵۰ می‌رود. اشاره‌گر ۷ در سطح دوم به ۳۱ می‌رود. اشاره‌گر ۱۲ در سطح اول به ۲۵ می‌رود. این‌ها همان مقصدهای قبلیِ خود ۱۹ هستند، پس ترتیب بقیه‌ی کلیدها نمی‌شکند. سه کمان فیروزه‌ای همین میانبر جدیدند. هیچ گرهِ دیگری جابه‌جا نمی‌شود و چرخشی در کار نیست. اگر ۱۹ فقط روی سطح اول بود، یک اشاره‌گر عوض می‌شد. بلند بودن برج، تعداد اشاره‌گرهای محلی را زیاد می‌کند، نه عمق یک بازتعادل سراسری را.

</div>
-->

---
layout: default
class: sc
section: Range
---

<div class="sc-kicker">Range</div>
<h1 style="font-size:1.5rem">Efficient Range Queries: O(log n + k)</h1>
<div class="sc-lead">Seek the first key ≥ 1,000 in O(log n) · walk L1 until the score passes 2,000</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="42" fill="#fde68a" style="font-size:13px" font-weight="800">Express seek</text>
    <rect x="180" y="18" width="250" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="305" y="44" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">drop to first key ≥ 1,000</text>
    <ScArrow :x1="305" :y1="62" :x2="250" :y2="108" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="40" y="132" fill="#99f6e4" style="font-size:13px" font-weight="800">L1 walk</text>
    <rect x="150" y="108" width="100" height="48" rx="10" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
    <rect x="270" y="108" width="100" height="48" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2" />
    <rect x="390" y="108" width="100" height="48" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2" />
    <rect x="510" y="108" width="100" height="48" rx="10" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="2" />
    <rect x="630" y="108" width="110" height="48" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <text x="200" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:16px" font-weight="800">800</text>
    <text x="320" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">1000</text>
    <text x="440" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">1400</text>
    <text x="560" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">1800</text>
    <text x="685" y="138" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">2400</text>
    <ScArrow :x1="370" :y1="132" :x2="388" :y2="132" color="#5eead4" :width="1.6" />
    <ScArrow :x1="490" :y1="132" :x2="508" :y2="132" color="#5eead4" :width="1.6" />
    <ScArrow :x1="610" :y1="132" :x2="628" :y2="132" color="#fb7185" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="150" y="180" width="590" height="78" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="445" y="212" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">Emit 1000, 1400, 1800 · stop when the next key &gt; 2000</text>
    <text x="445" y="240" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Total O(log n + k) · k = keys inside the range</text>
  </g>
</svg>

<!--
<div dir="rtl">

پرس‌وجوی بازه همان عملیات چهارم لیدربورد است: امتیازهای بین هزار تا دو هزار. دو تکه دارد و هزینه‌ها را نباید قاطی کرد. تکه‌ی اول پیدا کردن شروع بازه است. با همان جست‌وجوی سطح‌به‌سطح، اولین کلیدی را پیدا می‌کنیم که از هزار کوچک‌تر نباشد. این بخش <bdi dir="ltr">O(log n)</bdi> است، چه بازه تهی باشد چه پر. روی شکل، فرود از خط سریع روی هزار اتفاق می‌افتد و ۸۰۰ قبل از بازه می‌ماند.

تکه‌ی دوم پیمایش است، نه جست‌وجو. از همان گره، فقط روی سطح اول به راست راه می‌رویم و هر کلید را خروجی می‌دهیم تا به کلیدی برسیم که از دو هزار بزرگ‌تر است. ۲۴۰۰ داخل جواب نیست؛ مرز توقف است. اگر k کلید داخل بازه باشد، این پیمایش متناسب با k است، چون هر خروجی یک قدم روی خط محلی است. جمع دو تکه می‌شود <bdi dir="ltr">O(log n + k)</bdi>. برای صد نفر برتر هم همین الگو هست، با این تفاوت که جهت پیمایش می‌تواند از انتهای امتیاز بالا به سمت پایین باشد. آن اشاره‌گر عقب‌گرد را موقع حرف زدن از <bdi dir="ltr">Redis</bdi> جداگانه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Complexity</div>
<h1 style="font-size:1.42rem">Performance Profile: Expected vs Worst Case</h1>
<div class="sc-lead">Fair coin flips keep the express lanes populated · a flat list is the unlucky shape</div>

<div class="sc-card mt-2" style="padding:0.45rem 0.7rem">
  <table class="sc-table" style="font-size:1.02rem">
    <thead>
      <tr>
        <th>Operation</th>
        <th>Expected</th>
        <th>Worst case</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Search</td>
        <td style="color:#a7f3d0; font-weight:700">O(log n)</td>
        <td style="color:#fecaca">O(n)</td>
      </tr>
      <tr>
        <td>Insert</td>
        <td style="color:#a7f3d0; font-weight:700">O(log n)</td>
        <td style="color:#fecaca">O(n)</td>
      </tr>
      <tr>
        <td>Delete</td>
        <td style="color:#a7f3d0; font-weight:700">O(log n)</td>
        <td style="color:#fecaca">O(n)</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good" style="padding:0.75rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Expected shape</div>
    <div class="sc-card-sub mt-2">Higher levels stay sparse · about two steps, then a drop</div>
  </div>
  <div class="sc-card bad" style="padding:0.75rem 0.9rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Worst shape</div>
    <div class="sc-card-sub mt-2">Every height stays 1 · the structure is a plain linked list</div>
  </div>
</div>

<!--
<div dir="rtl">

جدول را دقیق بخوانید تا کسی انتظار را با ضمانت قطعی عوض نکند. جست‌وجو، درج و حذف هر سه در حالت مورد انتظار <bdi dir="ltr">O(log n)</bdi> هستند. درج و حذف از نظر پیمایش همان جست‌وجو را انجام می‌دهند و بعد تعداد ثابتی اشاره‌گر، متناسب با ارتفاع همان گره، عوض می‌شود. پس عبارت لگاریتمی برای هر سه عملیات یکی است.

بدترین حالت هم برای هر سه <bdi dir="ltr">O(n)</bdi> است. این حالت وقتی است که تقریباً هیچ گره‌ای به سطح بالاتر ارتقا پیدا نکرده باشد و ساختمان به یک لیست پیوندیِ تک‌سطحی تبدیل شود. آن‌وقت جست‌وجو دوباره گره به گره می‌شود. با سکه‌ی منصفانه، احتمال این که یک لیست بلند کاملاً تخت بماند به‌شکل نجومی کم است؛ هر گره مستقل فرصت بالا رفتن دارد و سطح‌های سریع خودبه‌خود پر می‌شوند. به همین دلیل سیستم‌های تولیدی روی انتظار طراحی می‌کنند و سقف ارتفاع را هم می‌گذارند تا یک رشته‌ی شیرِ خیلی طولانی، برج را بی‌حد بلند نکند. این یک اندازه‌گیری آزمایشگاهی نیست؛ شکل توزیع هندسی ارتفاع‌هاست.

</div>
-->

---
layout: default
class: sc
section: Memory
---

<div class="sc-kicker">Tuning p</div>
<h1 style="font-size:1.42rem">Memory Tuning: p=0.50 vs Redis p=0.25</h1>
<div class="sc-lead">p is the chance a node is promoted · expected forward pointers ≈ 1 / (1 − p)</div>

<div class="sc-grid-2 mt-2">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip" style="font-size:0.68rem">p = 0.50</div>
    <div class="sc-big mt-3">~2.00 <small>ptrs / node</small></div>
    <div class="sc-card-sub mt-3">Classic fair coin · about half the nodes reach the next level</div>
  </div>
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.68rem">Redis p = 0.25</div>
    <div class="sc-big mt-3">~1.33 <small>ptrs / node</small></div>
    <div class="sc-card-sub mt-3">About 33% less pointer overhead · a few more steps before each drop</div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.7rem 1rem; text-align:center">
  <span style="color:#fde68a; font-weight:700">Lower p</span>
  <span class="muted"> sparsifies the express lanes and saves pointers · search still stays expected logarithmic</span>
</div>

<!--
<div dir="rtl">

پارامتر <bdi dir="ltr">p</bdi> احتمال این است که گره، با دیدن شیر، به سطح بعدی ارتقا پیدا کند. هر گره حداقل یک اشاره‌گر سطح اول دارد. با احتمال <bdi dir="ltr">p</bdi> یکی برای سطح دوم هم دارد، با احتمال <bdi dir="ltr">p</bdi> به توان دو یکی برای سطح سوم، و همین‌طور تا سقف ارتفاع. جمع این سری هندسی می‌شود یک تقسیم بر یک منهای <bdi dir="ltr">p</bdi>. این همان تعداد مورد انتظار اشاره‌گرهای روبه‌جلو به ازای هر گره است.

اگر <bdi dir="ltr">p</bdi> برابر نیم باشد، انتظار حدود دو اشاره‌گر برای هر گره است. <bdi dir="ltr">Redis</bdi> مقدار یک‌چهارم را انتخاب کرده و انتظار به حدود یک و سی‌وسه صدم اشاره‌گر می‌رسد. نسبت به سکه‌ی نیم، این تقریباً سی‌وسه درصد سربار اشاره‌گر کمتر است. هزینه‌اش این است که در هر سطح، قبل از فرود، چند قدم بیشتر به راست برمی‌دارید، چون ایستگاه‌های سریع خلوت‌ترند. جست‌وجو هنوز مورد انتظار لگاریتمی است؛ فقط پایه‌ی لگاریتم و ثابت جلوی آن عوض شده. این تنظیم حافظه است، نه تغییر الگوریتم. برای مجموعه‌های خیلی بزرگ، همان کسری از اشاره‌گرها در مجموع به چشم می‌آید.

</div>
-->

---
layout: default
class: sc
section: Concurrency
---

<div class="sc-kicker">Parallel Writes</div>
<h1 style="font-size:1.5rem">Concurrency Advantage: Localized Updates</h1>
<div class="sc-lead">Tree rebalance locks a path into the root · a skip list rewires neighbor pointers</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="24" y="16" width="420" height="258" rx="16" fill="rgba(251,113,133,0.06)" stroke="#fb7185" />
    <text x="234" y="48" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Balanced tree</text>
    <circle cx="234" cy="92" r="22" fill="rgba(251,113,133,0.25)" stroke="#fb7185" stroke-width="1.8" />
    <text x="234" y="97" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">root</text>
    <circle cx="150" cy="168" r="18" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <circle cx="318" cy="168" r="18" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
    <circle cx="110" cy="228" r="14" fill="rgba(42,63,92,0.8)" stroke="#2a3f5c" />
    <circle cx="190" cy="228" r="14" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
    <line x1="234" y1="114" x2="150" y2="150" stroke="#fb7185" stroke-width="1.6" />
    <line x1="234" y1="114" x2="318" y2="150" stroke="#3a4d68" stroke-width="1.4" />
    <line x1="150" y1="186" x2="110" y2="214" stroke="#3a4d68" stroke-width="1.4" />
    <line x1="150" y1="186" x2="190" y2="214" stroke="#fb7185" stroke-width="1.6" />
    <text x="234" y="258" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">locks climb toward the root</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="476" y="16" width="420" height="258" rx="16" fill="rgba(94,234,212,0.06)" stroke="#5eead4" />
    <text x="686" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Skip list</text>
    <rect x="520" y="100" width="70" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <rect x="640" y="100" width="70" height="36" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="1.8" />
    <rect x="760" y="100" width="70" height="36" rx="8" fill="rgba(94,234,212,0.22)" stroke="#5eead4" stroke-width="1.8" />
    <text x="555" y="123" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800">far</text>
    <text x="675" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">prev</text>
    <text x="795" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">next</text>
    <ScArrow :x1="710" :y1="118" :x2="758" :y2="118" color="#5eead4" :width="2" />
    <text x="686" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Only these neighbors change</text>
    <text x="686" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:13px">A distant key uses other pointers</text>
    <text x="686" y="248" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Conflicts stay local</text>
  </g>
</svg>

<!--
<div dir="rtl">

مزیت همزمانی را با محل نوشتن توضیح بدهید، نه با شعار سرعت. در درخت متوازن، درج و حذف ممکن است چرخش بخواهند و این چرخش گره‌های مسیر تا ریشه را بازنویسی می‌کند. اگر چند نخ همزمان بنویسند، حتی کلیدهای خیلی دور هم نزدیک ریشه به یک قفل مشترک می‌رسند. سمت چپ شکل همین مسیر قرمز است: کار از برگ شروع می‌شود و قفل‌ها به سمت ریشه بالا می‌روند. ریشه تبدیل به چهارراه همه‌ی نویسنده‌ها می‌شود.

در <bdi dir="ltr">Skip List</bdi> به‌روزرسانی یعنی عوض کردن اشاره‌گر چند همسایه. گره قبلی باید به گرهِ جدید یا به گرهِ بعدی اشاره کند، و تمام. کلیدی که در سمت دیگر لیست است معمولاً همان اشاره‌گرها را لمس نمی‌کند، پس دلیلی ندارد معطل این نوشتن بماند. هرچه کلیدها از هم دورتر باشند، احتمال تداخل کمتر است. این هنوز به معنی بدون‌قفل بودن نیست؛ می‌شود دور همان همسایه‌ها قفل ریز گذاشت. اسلاید بعد یک قدم جلوتر می‌رود و می‌گوید حتی همان قفل را هم می‌شود با <bdi dir="ltr">CAS</bdi> برداشت، چون عمل اصلی فقط یک به‌روزرسانی اشاره‌گر است.

</div>
-->

---
layout: default
class: sc
section: Lock-free
---

<div class="sc-kicker">CAS</div>
<h1 style="font-size:1.38rem">Lock-Free Concurrency: Compare-And-Swap (CAS)</h1>
<div class="sc-lead">Publish a pointer only if it still matches the expected node · otherwise search again</div>

<div class="sc-grid-3 mt-3" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.85rem 0.9rem">
    <div class="sc-chip sc-step" style="font-size:0.85rem"><span class="n">1</span> CAS</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Atomic pointer swap</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Succeeds when the word still holds the expected address · failure means retry the search</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.9rem">
    <div class="sc-chip sc-step" style="font-size:0.85rem"><span class="n">2</span> Insert</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Bottom link first</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Lock-free insert publishes L1 before the higher shortcuts · a search can already see the key</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 0.9rem">
    <div class="sc-chip sc-step" style="font-size:0.85rem"><span class="n">3</span> Delete</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Mark, then unlink</div>
    <div class="sc-card-sub mt-2" style="line-height:1.45">Logical deletion marks the node · physical unlink removes it from the neighbor pointers</div>
  </div>
</div>

<div class="sc-card good mt-3" style="padding:0.7rem 1rem; text-align:center">
  <span style="color:#a7f3d0; font-weight:700">A failed CAS is a signal to relocate the neighbors, not a reason to lock the whole list</span>
</div>

<!--
<div dir="rtl">

<bdi dir="ltr">CAS</bdi> یعنی یک خانه‌ی حافظه را فقط وقتی عوض کنی که هنوز همان مقداری را دارد که انتظار داشتی. در اسکپ‌لیست، آن خانه معمولاً یک اشاره‌گر روبه‌جلو است. نخ، موقع جست‌وجو، دیده که اشاره‌گر ۱۹ به ۲۵ ختم می‌شود. موقع وصل کردن ۲۲ می‌گوید: اگر هنوز به ۲۵ اشاره می‌کنی، حالا به ۲۲ اشاره کن. اگر نخ دیگری وسط کار همان اشاره‌گر را عوض کرده باشد، دستور شکست می‌خورد و این نخ جست‌وجو را از نو انجام می‌دهد تا همسایه‌های تازه را ببیند. شکست، قفل سراسری نمی‌سازد؛ فقط می‌گوید نقشه‌ات کهنه شده.

برای درج بدون قفل، ترتیب انتشار مهم است. اول پیوند سطح پایین برقرار می‌شود تا کلید در خط محلی قابل دیدن باشد، بعد میانبرهای بالاتر منتشر می‌شوند. یک جست‌وجوی همزمان ممکن است هنوز خط سریع جدید را نبیند و از سطح پایین به همان کلید برسد؛ این کندتر است، ولی گم شدن کلید نیست. حذف دو مرحله دارد. اول گره منطقاً حذف‌شده علامت می‌خورد تا جست‌وجو آن را به حساب نیاورد. بعد از لیست همسایه‌ها جدا می‌شود. علامت، پنجره‌ای را می‌بندد که در آن کسی روی گرهِ در حال حذف، گرهِ تازه‌ای پیوند بزند. جزئیات پیاده‌سازی جاوا و ردیس از همین دو ایده استفاده می‌کنند، بدون این که شکل الگوریتم جست‌وجو عوض شود.

</div>
-->

---
layout: default
class: sc
section: Java
---

<div class="sc-kicker">JDK</div>
<h1 style="font-size:1.6rem">Java’s ConcurrentSkipListMap</h1>
<div class="sc-lead">TreeMap is a Red-Black tree · the concurrent sorted map is a skip list</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card bad" style="padding:1rem 1.05rem">
    <div class="sc-chip bad" style="font-size:0.68rem">TreeMap</div>
    <div class="sc-card-title mt-3">Red-Black tree</div>
    <div class="sc-card-sub mt-3" style="line-height:1.5">Ordered map shaped for one writer · rebalance rewrites the path toward the root · a poor home for concurrent updates</div>
  </div>
  <div class="sc-card good" style="padding:1rem 1.05rem">
    <div class="sc-chip good" style="font-size:0.68rem">ConcurrentSkipListMap</div>
    <div class="sc-card-title mt-3">Concurrent skip list</div>
    <div class="sc-card-sub mt-3" style="line-height:1.5">Sorted map for many writers · threads splice local pointers · expected logarithmic navigation stays intact</div>
  </div>
</div>

<div class="mt-3 flex gap-2 flex-wrap">
  <span class="sc-chip teal" style="font-size:0.75rem">In-memory ordered keys</span>
  <span class="sc-chip gold" style="font-size:0.75rem">Range views over the bottom level</span>
  <span class="sc-chip" style="font-size:0.75rem">No rotation under contention</span>
</div>

<!--
<div dir="rtl">

در کتابخانه‌ی استاندارد جاوا این انتخاب را روشن می‌بینید. <bdi dir="ltr">TreeMap</bdi> یک درخت <bdi dir="ltr">Red-Black</bdi> است. برای یک نویسنده که نقشه‌ی مرتب می‌خواهد عالی است: کلیدها مرتب می‌مانند و پیمایش بازه‌ای با حرکت درون‌ترتیب ممکن است. به محض این که چند نخ بخواهند همزمان درج و حذف کنند، همان گلوگاه ریشه برمی‌گردد. قفل کردن کل نقشه کار را درست می‌کند ولی همزمانی را می‌کشد، چون هر نوشتن، حتی روی کلیدهای بی‌ربط، پشت یک قفل می‌ایستد.

<bdi dir="ltr">ConcurrentSkipListMap</bdi> همان نقشه‌ی مرتب را با اسکپ‌لیست می‌سازد و برای نویسنده‌های همزمان طراحی شده. نخ‌ها اشاره‌گرهای محلی را با عملیات اتمی عوض می‌کنند و چرخشی در کار نیست. جست‌وجو، گرفتن بازه، و پیدا کردن همسایه‌ی بعدی همچنان روی همان خط‌های سریع و سطح پایین انجام می‌شود. اگر معماری شما یک نقشه‌ی مرتب داخل حافظه است و بیش از یک نخ می‌نویسد، این کلاس همان جایی است که ایده‌ی این جلسه در جاوا نشسته. برای یک نویسنده‌ی تنها، سادگی <bdi dir="ltr">TreeMap</bdi> هنوز قابل دفاع است؛ تفاوت در شکل بار است، نه در مرتب بودن کلیدها.

</div>
-->

---
layout: default
class: sc
section: Redis
---

<div class="sc-kicker">Sorted Sets</div>
<h1 style="font-size:1.38rem">Redis Sorted Sets (ZSET): Hash Table + Skip List</h1>
<div class="sc-lead">Member to score in O(1) · skip list keeps score order, ranges, and rank</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="36" width="400" height="180" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="230" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Hash table</text>
    <text x="230" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">member → score</text>
    <text x="230" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Point lookup · O(1) expected</text>
    <text x="230" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">“What is Alice’s score?”</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="490" y="36" width="400" height="180" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="690" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Skip list</text>
    <text x="690" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">order by score</text>
    <text x="690" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Ranges · rank · Top 100</text>
    <text x="690" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">“Who sits between these scores?”</text>
  </g>
  <text x="460" y="252" text-anchor="middle" fill="#d5e0ee" style="font-size:15px" font-weight="700">Small sets stay in a listpack · larger sets grow into this pair</text>
</svg>

<!--
<div dir="rtl">

<bdi dir="ltr">ZSET</bdi> در <bdi dir="ltr">Redis</bdi> یک ساختمان تنها نیست. برای مجموعه‌های بزرگ، دو نما کنار هم‌اند. جدول هش از عضو به امتیاز می‌رود و این پرسش را در زمان مورد انتظار ثابت جواب می‌دهد: امتیاز این بازیکن چند است؟ این نما ترتیب را نمی‌داند. اگر بخواهید صد نفر اول، رتبه‌ی یک عضو، یا یک بازه‌ی امتیاز را بگیرید، به نمای دوم نیاز دارید و آن نما یک <bdi dir="ltr">Skip List</bdi> است که اعضا را بر اساس امتیاز مرتب نگه می‌دارد.

هر به‌روزرسانی امتیاز باید هر دو نما را سازگار نگه دارد: هش برای پیدا کردن امتیاز فعلی، و اسکپ‌لیست برای کندن عضو از جای قبلی و گذاشتن آن در جای جدید ترتیب. این همان لیدربورد اول جلسه است، با نام محصول. یک استثنا هست که باید بگویید تا تصویر کامل باشد. مجموعه‌های کوچک به‌جای این زوج، در یک <bdi dir="ltr">listpack</bdi> فشرده می‌مانند. تا وقتی مجموعه کوچک است، پیمایش خطی یک بلوک متراکم از چند اشاره‌گر پراکنده ارزان‌تر است. با بزرگ شدن مجموعه، ردیس سراغ جدول هش به‌علاوه‌ی اسکپ‌لیست می‌رود. آستانه‌ی عددی را این‌جا ثابت نکنید؛ ایده‌ی طراحی همین دو فاز است.

</div>
-->

---
layout: default
class: sc
section: Redis
---

<div class="sc-kicker">Rank and Order</div>
<h1 style="font-size:1.38rem">Redis Extensions: Spans and Backward Pointers</h1>
<div class="sc-lead">Span counts the L1 hops a forward pointer replaces · rank sums spans on the search path</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="34" fill="#fde68a" style="font-size:13px" font-weight="800">Forward spans · running list</text>
    <rect x="70" y="58" width="64" height="34" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <rect x="360" y="58" width="64" height="34" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <rect x="620" y="58" width="64" height="34" rx="8" fill="rgba(94,234,212,0.28)" stroke="#5eead4" stroke-width="2" />
    <text x="102" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">H</text>
    <text x="392" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">19</text>
    <text x="652" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">31</text>
    <ScArrow :x1="138" :y1="75" :x2="356" :y2="75" color="#f4c14a" :width="2" />
    <ScArrow :x1="428" :y1="75" :x2="616" :y2="75" color="#5eead4" :width="2" />
    <text x="246" y="64" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">span 4</text>
    <text x="520" y="64" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">span 2</text>
    <text x="400" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:13px">H→19 replaces 4 bottom hops · 19→31 replaces 2 · sum along the path</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <text x="40" y="168" fill="#bae6fd" style="font-size:13px" font-weight="800">L1 backward pointer</text>
    <rect x="520" y="190" width="70" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="650" y="190" width="70" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <rect x="780" y="190" width="70" height="36" rx="8" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" />
    <text x="555" y="213" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">42</text>
    <text x="685" y="213" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">31</text>
    <text x="815" y="213" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">50</text>
    <ScArrow :x1="776" :y1="208" :x2="594" :y2="208" color="#7dd3fc" :width="2" />
    <text x="250" y="214" fill="#d5e0ee" style="font-size:14px" font-weight="700">Walk down from the high end</text>
    <text x="250" y="240" fill="#93a6bd" style="font-size:13px">Descending Top 100 without a full reverse rebuild</text>
  </g>
</svg>

<!--
<div dir="rtl">

دو افزونه‌ی ردیس روی همان اسکپ‌لیست، رتبه و حرکت نزولی را ارزان می‌کنند. هر اشاره‌گر روبه‌جلو یک <bdi dir="ltr">span</bdi> دارد: تعداد قدم‌های سطح اول که این میانبر جایشان را می‌گیرد. روی لیست آشنای خودمان، پرش از هد به ۱۹ چهار قدم پایینی را جایگزین می‌کند، چون مسیر محلی هد، ۳، ۷، ۱۲ و ۱۹ است. پرش از ۱۹ به ۳۱ دو قدم است: ۱۹ به ۲۵ و ۲۵ به ۳۱. وقتی جست‌وجو این دو پرش را واقعاً طی می‌کند، جمع اسپن‌ها می‌گوید روی خط پایین چقدر جلو آمده‌اید. لازم نیست برای حساب کردن رتبه، همه‌ی اعضای قبل از هدف را یکی‌یکی بشمارید. هزینه همان مسیر جست‌وجوست، یعنی مورد انتظار <bdi dir="ltr">O(log n)</bdi>.

افزونه‌ی دوم یک اشاره‌گر عقب روی سطح اول است. خط‌های سریع برای پیدا کردن محل‌اند؛ برای چاپ صد نفر اول از امتیاز بالا، راحت‌تر است از انتهای سطح پایین به عقب قدم بزنید. بدون این اشاره‌گر باید یا لیست را برعکس بسازید یا از ابتدا تا ته بروید و آخرش را بردارید. با اشاره‌گر عقب، بعد از رسیدن به ناحیه‌ی امتیاز بالا، حرکت نزولی محلی و ارزان است. این دو فیلد، الگوریتم کلاسیک را عوض نمی‌کنند؛ همان مسیر را برای رتبه‌بندی و برای نمایش از بالا قابل استفاده می‌کنند.

</div>
-->

---
layout: default
class: sc
section: LSM
---

<div class="sc-kicker">Memtable</div>
<h1 style="font-size:1.42rem">LSM-Tree Memtable in RocksDB &amp; LevelDB</h1>
<div class="sc-lead">WAL → in-memory skip list → flush streams L1 in order into an SSTable</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <rect x="24" y="70" width="200" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="124" y="112" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">WAL</text>
    <text x="124" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:13px">append-only log</text>
    <text x="124" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:13px">durability</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="230" :y1="130" :x2="300" :y2="130" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="306" y="48" width="280" height="164" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
    <text x="446" y="84" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Memtable</text>
    <text x="446" y="114" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">skip list</text>
    <text x="446" y="146" text-anchor="middle" fill="#93a6bd" style="font-size:13px">concurrent sorted writes</text>
    <text x="446" y="174" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">stays entirely in memory</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="592" :y1="130" :x2="662" :y2="130" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="668" y="70" width="220" height="120" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="778" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">SSTable</text>
    <text x="778" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:13px">flush reads L1</text>
    <text x="778" y="164" text-anchor="middle" fill="#93a6bd" style="font-size:13px">sequential file</text>
  </g>
</svg>

<!--
<div dir="rtl">

در درخت <bdi dir="ltr">LSM</bdi> نوشتن‌های داغ اول در حافظه جمع می‌شوند. مسیر را به همین ترتیبی که روی اسلاید است بگویید. اول <bdi dir="ltr">WAL</bdi>، یک لاگ فقط‌افزودنی، تا اگر فرآیند بمیرد نوشتن‌های پذیرفته‌شده از دست نروند. بعد همان کلیدها وارد <bdi dir="ltr">Memtable</bdi> می‌شوند. مموری‌تیبل باید همزمان مرتب بماند، چون چند نوشتن همزمان می‌رسند و خواندن هم باید تازه‌ترین مقدار را از حافظه ببیند. <bdi dir="ltr">LevelDB</bdi> و <bdi dir="ltr">RocksDB</bdi> این بافر مرتب را با اسکپ‌لیست می‌سازند: درج مورد انتظار لگاریتمی، بدون چرخش، و مناسب نخ‌های همزمان.

وقتی مموری‌تیبل پر شد، فلاش یعنی پیمایش سطح اول از ابتدا تا انتها و نوشتن همان ترتیب، پشت سر هم، در یک <bdi dir="ltr">SSTable</bdi> روی دیسک. خط سریع برای فلاش لازم نیست؛ سطح پایین از قبل مرتب است و خروجی‌اش نوشتن ترتیبی است، نه نوشتن تصادفی وسط یک فایل. بعداً فشرده‌سازیِ دیسک، فایل‌ها را با هم ادغام می‌کند. این جلسه وارد سیاست فشرده‌سازی نمی‌شود. همین قدر کافی است که اسکپ‌لیست این‌جا خانه‌ی نوشتن همزمان است، نه ایندکس نهایی دیسک. در یادداشت همین ایده را می‌شود برای بافر مرتب داخل حافظه‌ی <bdi dir="ltr">HBase</bdi> هم به یاد آورد؛ روی بوم، دو نام اصلی راکس‌دی‌بی و لِول‌دی‌بی کافی‌اند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-offs</div>
<h1 style="font-size:1.55rem">Comprehensive Comparison</h1>
<div class="sc-lead">Same ordered-data job · different update shape, locality, and production home</div>

<div class="sc-card mt-2" style="padding:0.4rem 0.5rem; overflow:hidden">
  <table style="width:100%; border-collapse:collapse; font-size:0.68rem">
    <thead>
      <tr style="color:#93a6bd; text-align:left">
        <th style="padding:0.32rem 0.35rem"></th>
        <th style="padding:0.32rem 0.35rem; color:#99f6e4">Skip List</th>
        <th style="padding:0.32rem 0.35rem">Balanced BST</th>
        <th style="padding:0.32rem 0.35rem">B-Tree</th>
        <th style="padding:0.32rem 0.35rem">Sorted Array</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Search</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Expected O(log n)</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n)</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n)</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n) binary search</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Insert / Delete</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Expected O(log n) · local pointers</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n) · rotations</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n) · page splits</td>
        <td style="padding:0.32rem 0.35rem; color:#fecaca">O(n) shifts</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Range</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n + k) on L1</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n + k) in-order</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">O(log n + k) leaf scan</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Contiguous slice</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Concurrent updates</td>
        <td style="padding:0.32rem 0.35rem; color:#a7f3d0">Neighbor pointers · CAS</td>
        <td style="padding:0.32rem 0.35rem; color:#fecaca">Root-path bottleneck</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Page locks</td>
        <td style="padding:0.32rem 0.35rem; color:#fecaca">Shifts collide widely</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Cache / locality</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Pointer chasing</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Pointer chasing</td>
        <td style="padding:0.32rem 0.35rem; color:#a7f3d0">Keys packed in pages</td>
        <td style="padding:0.32rem 0.35rem; color:#a7f3d0">Best · one slice</td>
      </tr>
      <tr style="border-top:1px solid #2a3f5c">
        <td style="padding:0.32rem 0.35rem; color:#93a6bd">Production home</td>
        <td style="padding:0.32rem 0.35rem; color:#99f6e4">Redis ZSET · memtables · Java</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Single-writer maps</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Disk page indexes</td>
        <td style="padding:0.32rem 0.35rem; color:#d5e0ee">Read-mostly snapshots</td>
      </tr>
    </tbody>
  </table>
</div>

<!--
<div dir="rtl">

این جدول تصمیم است، نه مسابقه. هر چهار ساختمان داده را مرتب نگه می‌دارند و جست‌وجویشان لگاریتمی است؛ تفاوت در شکل به‌روزرسانی و در جایی است که در تولید زندگی می‌کنند. اسکپ‌لیست درج و حذف مورد انتظار لگاریتمی دارد و نوشتنش محلی است، برای همین خانه‌اش <bdi dir="ltr">ZSET</bdi> ردیس، مموری‌تیبل، و نقشه‌ی همزمان جاواست. نقطه‌ضعفش تعقیب اشاره‌گر است: کلیدها مثل آرایه کنار هم در کش نمی‌نشینند.

درخت متوازن هم <bdi dir="ltr">O(log n)</bdi> است و بازه‌اش با پیمایش درون‌ترتیب <bdi dir="ltr">O(log n + k)</bdi> می‌شود، ولی چرخش و مسیر ریشه آن را برای چند نویسنده نامناسب می‌کند. خانه‌ی طبیعی‌اش نقشه‌ی مرتب تک‌نویسنده است. <bdi dir="ltr">B-Tree</bdi> کلیدها را در صفحه بسته‌بندی می‌کند و برای ایندکس دیسک ساخته شده؛ تقسیم صفحه هزینه‌ی درج است و قفل معمولاً دانه‌ی صفحه است، نه یک اشاره‌گر. آرایه‌ی مرتب بهترین همسایگی حافظه را دارد و برش بازه واقعاً یک تکه‌ی پیوسته است، به شرطی که درج نادر باشد. به محض این که هر نوشتن میلیون‌ها خانه را جابه‌جا کند، از دور خارج می‌شود. انتخاب را با شکل نوشتن و با محل زندگی داده جمع ببندید.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.45rem">Why Skip Lists Power Modern Infrastructure</h1>
<div class="sc-lead">Express lanes, random height, local pointer edits · Redis, RocksDB, LevelDB, Java</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card" style="padding:0.75rem 0.95rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Express lanes</div>
    <div class="sc-card-sub mt-2">A sorted list plus shortcut levels · L1 holds every key</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.95rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Coin-flip height</div>
    <div class="sc-card-sub mt-2">Heads promotes · Tails stops · cap at 16 or 32</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.95rem">
    <div class="sc-chip" style="font-size:0.68rem">Local updates</div>
    <div class="sc-card-sub mt-2">Splice neighbors · no rotations · distant keys stay apart</div>
  </div>
  <div class="sc-card" style="padding:0.75rem 0.95rem">
    <div class="sc-chip good" style="font-size:0.68rem">In production</div>
    <div class="sc-card-sub mt-2">Redis ZSET · RocksDB and LevelDB memtables · Java</div>
  </div>
</div>

<div class="sc-card good mt-3" style="padding:0.75rem 1rem; text-align:center">
  <div style="font-size:1.05rem; color:#a7f3d0; font-weight:800">Which in-memory ordered store fits your architecture?</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی را در چهار جمله ببندید. اول، اسکپ‌لیست یک لیست مرتب است با خط سریع: سطح پایین همه‌ی کلیدها را دارد و سطح‌های بالاتر میانبرهای تصادفی‌اند. دوم، ارتفاع هر گره با شیر یا خط انتخاب می‌شود، با سقف ۱۶ یا ۳۲، و خبری از گذر بازتعادل نیست. سوم، درج و حذف فقط اشاره‌گر همسایه‌ها را عوض می‌کنند، برای همین همزمانی محلی می‌ماند و می‌شود آن را با <bdi dir="ltr">CAS</bdi> هم جلو برد. چهارم، همین ساختمان پشت مجموعه‌ی مرتب <bdi dir="ltr">Redis</bdi>، پشت مموری‌تیبل <bdi dir="ltr">RocksDB</bdi> و <bdi dir="ltr">LevelDB</bdi>، و پشت <bdi dir="ltr">ConcurrentSkipListMap</bdi> جاوا نشسته است.

انتظار هر سه عملیات اصلی لگاریتمی است و بازه <bdi dir="ltr">O(log n + k)</bdi> می‌ماند. بدترین حالت خطی را فراموش نکنید، ولی بگویید با سکه‌ی منصفانه شکل تخت تقریباً دیده نمی‌شود. اگر داده عمدتاً خوانده می‌شود و کنار هم بودن در کش مهم است، آرایه یا درخت صفحه‌ای هنوز جدی‌اند. اگر چند نویسنده روی یک مجموعه‌ی مرتب داخل حافظه می‌نویسند، اسکپ‌لیست معمولاً ساده‌تر از چرخش درخت است.

سؤال را بپرسید و کمی مکث کنید: در معماری خودشان، کدام ذخیره‌ی مرتب داخل حافظه واقعاً جور است؛ نقشه‌ی تک‌نویسنده، ایندکس دیسک، یا یک اسکپ‌لیست همزمان؟ ممنون که همراه بودید.

</div>
-->
