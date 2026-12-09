---
theme: default
title: MapReduce
info: |
  MapReduce — System Design Fundamentals, Session 130.
  A Persian-narrated educational video covering the 10 TB scaling dilemma,
  map and reduce contracts, shuffle and partitioning, data locality,
  combiners and average traps, fault tolerance, determinism, speculative
  execution, data skew and salting, inverted indexes, reduce-side joins,
  MapReduce limitations, and the evolution toward Apache Spark.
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
  ogTitle: MapReduce
  ogDescription: How Google solved parallel computation, failures, and shuffling at scale
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Fundamentals · Session 130</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Distributed Computing</div>
<h1 style="font-size: 2.2rem; line-height: 1.08">MapReduce<br><span style="color:#f4c14a">Distributed Computing at Scale</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:28rem">
How Google solved parallel computation, machine failures, and data shuffling across thousands of commodity machines
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="75" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Map</text>
    <text x="75" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">transform</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="140" :y1="75" :x2="185" :y2="75" color="#f4c14a" :width="2" />
    <rect x="190" y="40" width="110" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="245" y="72" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Shuffle</text>
    <text x="245" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">group by key</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="310" :y1="75" :x2="355" :y2="75" color="#5eead4" :width="2" />
    <rect x="20" y="170" width="380" height="0" />
    <rect x="300" y="40" width="100" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="350" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Reduce</text>
    <text x="350" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">aggregate</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="40" y="160" width="340" height="120" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="210" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Thousands of commodity machines</text>
    <text x="210" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fault tolerance · data locality · scheduling</text>
    <text x="210" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Programmer writes two functions</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و سی‌ام از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨MapReduce⁩ است: محاسبات توزیع‌شده در مقیاس بزرگ.

سؤال بنیادین این است: وقتی داده از حافظه و حتی از توان خواندن دیسک یک ماشین جلو می‌زند، چه می‌کنید؟ گوگل در اوایل دهه‌ی ۲۰۰۰ با همین دیوار روبه‌رو شد—خزنده‌ها، لاگ‌ها و ایندکس جستجو دیگر روی یک سرور جا نمی‌شدند. ⁨MapReduce⁩ این پیچیدگی را به دو تابع ساده فشرده کرد: ⁨map⁩ و ⁨reduce⁩. فریم‌ورک بقیه را بر عهده گرفت: تقسیم داده، زمان‌بندی، جابه‌جایی شبکه، و بازیابی از شکست.

در حدود دوازده تا پانزده دقیقه‌ی آینده از مسئله‌ی ده ترابایتی شروع می‌کنیم، قرارداد ⁨Map⁩ و ⁨Reduce⁩ و فاز ⁨Shuffle⁩ را باز می‌کنیم، بعد به ⁨Data Locality⁩، ⁨Combiner⁩، تحمل خطا، ⁨Speculative Execution⁩، ⁨skew⁩، و کاربردهایی مثل ایندکس معکوس و ⁨join⁩ می‌رسیم، و در پایان می‌بینیم چرا موتورهایی مثل ⁨Spark⁩ آمدند—ولی اصول همان ماند. شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Scaling Dilemma</div>

# The 10 TB Log Problem · Single-Machine Limits

<div class="sc-lead">Count URL frequencies with an in-memory hash map — if the data even fits.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="260" height="200" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="160" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Disk</text>
    <text x="160" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:28px" font-weight="800">10 TB</text>
    <text x="160" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:13px">web server access logs</text>
    <text x="160" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one sequential read</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="310" :y1="130" :x2="390" :y2="130" color="#f4c14a" :width="2" />
    <rect x="400" y="50" width="220" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="510" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Single machine</text>
    <text x="510" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">in-memory hash map</text>
    <text x="510" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">URL → count</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="660" y="50" width="230" height="160" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="775" y="100" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Read alone</text>
    <text x="775" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">&gt; 14 hours</text>
    <text x="775" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">at 200 MB/s · before compute</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تصور کنید ده ترابایت لاگ دسترسی سرور وب روی دیسک دارید و می‌خواهید فرکانس درخواست هر ⁨URL⁩ را با یک ⁨hash map⁩ در حافظه بشمارید. حتی قبل از هر پردازش، فقط خواندن ترتیبی دیسک با سرعت حدود ۲۰۰ مگابایت بر ثانیه بیش از چهارده ساعت طول می‌کشد. مقیاس عمودی اینجا کم می‌آورد: دیسک سریع‌تر بخرید، باز هم ساعت‌ها می‌خوانید؛ حافظه را بزرگ کنید، باز هم bottleneck ورودی/خروجی می‌ماند.

اگر کار را روی هزار ماشین بشکانید، از نظر تئوری زمان خواندن می‌تواند به کمتر از یک دقیقه برسد. اما همان لحظه سؤال‌های هماهنگی ظاهر می‌شوند: داده را چطور تقسیم کنید؟ نتایج جزئی را چطور جمع کنید؟ اگر وسط کار ماشین بمیرد چه؟ اسلاید بعد دقیقاً همین تله‌ی سیستم‌های توزیع‌شده را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Naive Scaling</div>

# The Distributed Systems Trap

<div class="sc-lead">Four coordination nightmares appear the moment you add 1,000 workers.</div>

<div class="mt-2" style="display:grid; gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem 0.95rem; display:flex; gap:0.85rem; align-items:center">
    <span class="sc-chip gold" style="font-size:0.75rem; min-width:2rem; justify-content:center">1</span>
    <span style="font-size:0.95rem">How do you <b>partition and split</b> raw input fairly across machines?</span>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem 0.95rem; display:flex; gap:0.85rem; align-items:center">
    <span class="sc-chip gold" style="font-size:0.75rem; min-width:2rem; justify-content:center">2</span>
    <span style="font-size:0.95rem">How do you <b>combine partial results</b> from 1,000 disparate workers?</span>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem 0.95rem; display:flex; gap:0.85rem; align-items:center">
    <span class="sc-chip gold" style="font-size:0.75rem; min-width:2rem; justify-content:center">3</span>
    <span style="font-size:0.95rem">What happens when machines <b>crash or disks fail</b> halfway through?</span>
  </div>
  <div v-click class="sc-card bad sc-in" style="--d:.08s; padding:0.7rem 0.95rem; display:flex; gap:0.85rem; align-items:center">
    <span class="sc-chip bad" style="font-size:0.75rem; min-width:2rem; justify-content:center">4</span>
    <span style="font-size:0.95rem">Must every new job rewrite fragile <b>networking, retries, and sync</b> logic?</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سیستم‌های توزیع‌شده بدنام‌اند، نه به‌خاطر جمع‌زدن اعداد، بلکه به‌خاطر هماهنگی. بدون لایه‌ی انتزاع، هر مهندس داده مجبور است از صفر ⁨socket⁩، تشخیص شکست، همگام‌سازی، و منطق ⁨retry⁩ بنویسد. برای هر جاب جدید همان هزار خط شکننده تکرار می‌شود.

چهار کابوس کلاسیک این‌اند: تقسیم عادلانه‌ی ورودی، تجمیع نتایج جزئی هزار ⁨worker⁩، رفتار در برابر کرش و دیسک خراب، و این‌که آیا باید برای هر مسئله‌ی جدید دوباره شبکه‌کاری و همگام‌سازی را از نو بنویسید. ⁨MapReduce⁩ دقیقاً برای شکستن این تله آمد: برنامه‌نویس منطق کسب‌وکار را می‌نویسد؛ فریم‌ورک عملیات را برمی‌دارد.

</div>
-->

---
layout: default
class: sc
section: Breakthrough
---

<div class="sc-kicker">Google 2004</div>

# The MapReduce Breakthrough · Division of Responsibility

<div class="sc-lead">Constrain the programming model · lift the operational burden.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-chip good" style="font-size:0.68rem">Programmer writes</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem; color:#a7f3d0">map() · reduce()</div>
    <div class="sc-card-sub" style="font-size:0.88rem; margin-top:0.55rem">Pure business logic over records and keyed value lists — nothing else.</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Framework handles</div>
    <ul class="sc-list" style="margin-top:0.7rem; gap:0.35rem">
      <li class="item" style="font-size:0.85rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Split input · schedule tasks</li>
      <li class="item" style="font-size:0.85rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Place work near data</li>
      <li class="item" style="font-size:0.85rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Shuffle intermediate records</li>
      <li class="item" style="font-size:0.85rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Retry failed workers · write output</li>
    </ul>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Trade freedom of expression for automatic parallelism, fault tolerance, and networking
</div>

<!--
<div dir="rtl" lang="fa">

مقاله‌ی جریان‌ساز گوگل در ۲۰۰۴ یک قرارداد روشن گذاشت: شما فقط دو تابع می‌نویسید—⁨map⁩ و ⁨reduce⁩. در عوض، فریم‌ورک همه‌ی بار عملیاتی را برمی‌دارد: شکستن ورودی، زمان‌بندی تسک‌ها، قرار دادن کار نزدیک داده، ⁨shuffle⁩ رکوردهای میانی روی شبکه، ⁨retry⁩ ⁨worker⁩های شکست‌خورده، و نوشتن خروجی پایدار.

محدودیت عمدی است. نمی‌توانید هر مدل محاسباتی دلخواهی را آزادانه بیان کنید؛ اما در ازای همان محدودیت، موازی‌سازی، تحمل خطا و انتقال شبکه «رایگان» می‌شود. این تقسیم مسئولیت قلب ⁨MapReduce⁩ است. حالا خود قرارداد ⁨Map⁩ را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Map
---

<div class="sc-kicker">Map Phase</div>

# The Map Function · Isolated Transformations

<div class="sc-lead"><span class="font-mono" style="color:#99f6e4">map(key1, value1) → list(key2, value2)</span></div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="280" height="160" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="170" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Input record</text>
    <text x="170" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-family="monospace">"GET /products 200 …"</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one log line</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="330" :y1="120" :x2="400" :y2="120" color="#f4c14a" :width="2" />
    <rect x="410" y="55" width="180" height="130" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="110" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">map()</text>
    <text x="500" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">parse → emit</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="610" :y1="120" :x2="680" :y2="120" color="#5eead4" :width="2" />
    <rect x="690" y="55" width="200" height="130" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="790" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800" font-family="monospace">("/products", 1)</text>
    <text x="790" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">intermediate pair</text>
  </g>
</svg>

<div v-click class="sc-chip teal sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Total independence: record N has zero awareness of record N+1 — no locks, no shared state
</div>

<!--
<div dir="rtl" lang="fa">

قرارداد ⁨Map⁩ ساده است: یک رکورد ورودی می‌گیرد و صفر یا چند جفت کلید–مقدار میانی بیرون می‌دهد. مثلاً یک خط لاگ را پارس می‌کنید و ⁨("/products", 1)⁩ را ⁨emit⁩ می‌کنید.

ویژگی معماری حیاتی، استقلال کامل است. رکورد ⁨N⁩ هیچ آگاهی از رکورد ⁨N+1⁩ ندارد؛ نه قفل مشترک، نه وضعیت سراسری. دقیقاً به‌خاطر همین استقلال می‌توان ورودی را به هزاران تکه‌ی مستقل برید و بدون همگام‌سازی روی ماشین‌های مختلف موازی اجرا کرد. این همان دلیلی است که ⁨Map⁩ این‌قدر خوب مقیاس می‌شود. اما ⁨Reduce⁩ به تنهایی کافی نیست—حلقه‌ی گم‌شده وسط راه است.

</div>
-->

---
layout: default
class: sc
section: Reduce
---

<div class="sc-kicker">Reduce Phase</div>

# The Reduce Function &amp; The Missing Link

<div class="sc-lead"><span class="font-mono" style="color:#99f6e4">reduce(key2, list(value2)) → list(key3, value3)</span></div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Reducer receives</div>
    <div class="mt-3 font-mono" style="color:#fde68a; font-size:0.95rem">key = "/home"</div>
    <div class="mt-2 font-mono" style="color:#93a6bd; font-size:0.85rem">values = [1, 1, 1, …]</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.88rem">Thousands of ones for the same URL</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.9rem">
    <div class="sc-chip good" style="font-size:0.65rem">Reducer emits</div>
    <div class="mt-3 font-mono" style="color:#a7f3d0; font-size:1.05rem">("/home", 42000)</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.88rem">One aggregated tuple per key</div>
  </div>
</div>

<div v-click class="sc-card sc-in mt-3" style="--d:.08s; padding:0.75rem 1rem; border-color:rgba(244,193,74,0.45)">
  <div style="display:flex; gap:0.75rem; align-items:center; flex-wrap:wrap">
    <span class="sc-chip gold" style="font-size:0.68rem">Missing link</span>
    <span style="font-size:0.92rem">How do values from <b>500 map workers</b> reach the same reducer? → <b style="color:#fde68a">Shuffle</b></span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قرارداد ⁨Reduce⁩ این است: یک کلید و یک لیست—یا بهتر بگوییم یک ⁨iterator⁩—از همه‌ی مقادیر آن کلید را می‌گیرد و نتیجه‌ی تجمیعی می‌سازد. برای ⁨"/home"⁩ ممکن است هزاران عدد یک بیاید و خروجی نهایی ⁨("/home", 42000)⁩ باشد.

نکته‌ی ظریف: ⁨reducer⁩ فقط وقتی درست کار می‌کند که همه‌ی مقادیر یک کلید پیشش باشد. جادوی واقعی وسط راه است. پانصد ⁨map worker⁩ مختلف ممکن است برای همین کلید مقدار تولید کرده باشند؛ فریم‌ورک باید آن‌ها را جمع کند و گروه‌بندی کند. به این فاز می‌گوییم ⁨Shuffle⁩. قبل از مکانیک عمیق‌تر، یک مثال کلاسیک کامل را قدم‌به‌قدم ببینیم: شمارش کلمات.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">Canonical Example</div>

# Distributed Word Count · End-to-End Trace

<div class="sc-lead">Same map/reduce code scales from two docs to billions unchanged.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="30" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">INPUT</text>
    <rect x="30" y="40" width="200" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Doc 1</text>
    <text x="130" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:10px">the quick brown fox</text>
    <rect x="30" y="105" width="200" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Doc 2</text>
    <text x="130" y="147" text-anchor="middle" fill="#93a6bd" style="font-size:10px">the fox jumped … lazy dog</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="280" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">MAP</text>
    <rect x="260" y="40" width="200" height="120" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="360" y="75" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="monospace">(the,1) (quick,1)</text>
    <text x="360" y="100" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="monospace">(brown,1) (fox,1)</text>
    <text x="360" y="125" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="monospace">(fox,1) (the,1) …</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="520" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">SHUFFLE</text>
    <rect x="490" y="40" width="180" height="120" rx="10" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="580" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-family="monospace">fox → [1,1]</text>
    <text x="580" y="115" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-family="monospace">the → [1,1,1]</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="740" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">REDUCE</text>
    <rect x="700" y="40" width="190" height="120" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="795" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-family="monospace">(fox, 2)</text>
    <text x="795" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-family="monospace">(the, 3)</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="30" y="195" width="860" height="55" rx="12" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="460" y="228" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Toy example on one slide · identical code on two billion documents</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال کلاسیک شمارش کلمات را قدم‌به‌قدم طی کنیم. سند یک: ⁨the quick brown fox⁩. سند دو: ⁨the fox jumped over the lazy dog⁩. فاز ⁨Map⁩ برای هر کلمه یک جفت ⁨(word, 1)⁩ بیرون می‌دهد. فاز ⁨Shuffle⁩ کلیدهای یکسان را کنار هم می‌گذارد: ⁨fox → [1, 1]⁩ و ⁨the → [1, 1, 1]⁩. فاز ⁨Reduce⁩ لیست را جمع می‌زند و ⁨(fox, 2)⁩ و ⁨(the, 3)⁩ می‌سازد.

این مثال اسباب‌بازی روی یک اسلاید جا می‌شود، اما همان کد ⁨map⁩ و ⁨reduce⁩ بدون تغییر روی دو میلیارد سند و هزاران گره اجرا می‌شود. مقیاس‌پذیری از مدل برنامه‌نویسی می‌آید، نه از بازنویسی منطق. حالا ببینیم فریم‌ورک واقعاً جاب را چطور روی کلاستر اجرا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Execution
---

<div class="sc-kicker">Job Execution</div>

# Splits, Blocks, and Tasks

<div class="sc-lead">Physical storage blocks become logical map tasks under a coordinator.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="280" height="200" rx="16" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="2" />
    <text x="160" y="65" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">GFS / HDFS</text>
    <text x="160" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">64 MB or 128 MB blocks</text>
    <text x="160" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">1 TB file</text>
    <text x="160" y="175" text-anchor="middle" fill="#fde68a" style="font-size:13px">÷ 128 MB ≈ 8,000 splits</text>
    <text x="160" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1 split → 1 map task</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="320" :y1="130" :x2="400" :y2="130" color="#a5b4fc" :width="2" />
    <rect x="410" y="55" width="230" height="150" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="525" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="525" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Master / ApplicationMaster</text>
    <text x="525" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">idle · running · done</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="660" :y1="130" :x2="720" :y2="130" color="#34d399" :width="2" />
    <ScGlyph kind="worker" :x="800" :y="90" :scale="0.45" label="Workers" :labelSize="11" />
    <text x="800" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">scheduled tasks</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

داده روی سامانه‌ی فایل توزیع‌شده—⁨GFS⁩ یا ⁨HDFS⁩—در بلوک‌های معمولاً ۶۴ یا ۱۲۸ مگابایتی ذخیره می‌شود. یک فایل یک ترابایتی با بلوک ۱۲۸ مگابایتی تقریباً هشت هزار ⁨Input Split⁩ می‌سازد، و هر ⁨split⁩ معمولاً یک ⁨Map Task⁩ می‌شود.

یک فرایند هماهنگ‌کننده—در مقاله‌ی اصلی ⁨Master⁩ و در اکوسیستم ⁨YARN⁩ معمولاً ⁨ApplicationMaster⁩—وضعیت تسک‌ها را ردگیری می‌کند: بیکار، در حال اجرا، یا تکمیل‌شده، و آن‌ها را به ⁨worker⁩ها می‌سپارد. این لایه‌ی زمان‌بندی همان چیزی است که برنامه‌نویس دیگر مجبور نیست برای هر جاب از صفر بنویسد. قانون طلایی بعدی: محاسبات را پیش داده ببرید، نه داده را پیش محاسبه.

</div>
-->

---
layout: default
class: sc
section: Locality
---

<div class="sc-kicker">Golden Rule</div>

# Data Locality · Move Compute to Data

<div class="sc-lead">Shipping a 50 KB binary beats shipping a 1 TB block across the network.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="270" height="180" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="165" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Move data</text>
    <text x="165" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">1 TB</text>
    <text x="165" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">across switches</text>
    <text x="165" y="185" text-anchor="middle" fill="#fecaca" style="font-size:12px">latency · congestion</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="30" width="270" height="180" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="465" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Move code</text>
    <text x="465" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">50 KB</text>
    <text x="465" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">binary to Block A host</text>
    <text x="465" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">near-instant</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="630" y="30" width="260" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="760" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Preference order</text>
    <text x="760" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">1. Same machine</text>
    <text x="760" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">2. Same rack</text>
    <text x="760" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">3. Cross-rack</text>
  </g>
</svg>

<div class="mt-1 muted" style="font-size:0.82rem">Modern cloud note: S3 / object storage decouples compute from storage — locality becomes partition pruning &amp; column projection.</div>

<!--
<div dir="rtl" lang="fa">

اصل طلایی ⁨Data Locality⁩ این است: محاسبه را پیش داده ببرید، نه داده را پیش محاسبه. جابه‌جا کردن یک ترابایت روی سوئیچ‌های شبکه یعنی تأخیر و شلوغی؛ فرستادن یک باینری پنجاه‌کیلوبایتی به ماشینی که بلوک را روی دیسک محلی دارد تقریباً آنی است.

سلسله‌مراتب ترجیح معمولاً این است: همان ماشین، بعد همان رک، بعد بین‌رک. در کلاسترهای آن‌پرمیس، خواندن از باس دیسک محلی پهنای باند شبکه را نجات می‌داد. در ابر مدرن، ⁨S3⁩ و ⁨object storage⁩ محاسبه و ذخیره را جدا کرده‌اند؛ اما اصل زنده می‌ماند—به‌شکل ⁨partition filtering⁩، هرس ستون، و کمتر خواندن داده. حالا مکانیک ⁨Shuffle⁩ و ⁨partitioning⁩ را باز کنیم.

</div>
-->

---
layout: default
class: sc
section: Shuffle
---

<div class="sc-kicker">Shuffle Machinery</div>

# Partitioning · How Keys Find Their Reducer

<div class="sc-lead"><span class="font-mono" style="color:#fde68a; font-size:1.05rem">partition_id = hash(key) % num_reducers</span></div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="35" width="200" height="170" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="120" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Map workers</text>
    <text x="120" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">write intermediate</text>
    <text x="120" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pairs to local disk</text>
    <text x="120" y="170" text-anchor="middle" fill="#fecaca" style="font-size:11px">not GFS / HDFS</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="240" :y1="120" :x2="310" :y2="120" color="#a5b4fc" :width="2" />
    <rect x="320" y="35" width="260" height="170" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="450" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Hash partition</text>
    <text x="450" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-family="monospace">"/home" → same bucket</text>
    <text x="450" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">on every mapper</text>
    <text x="450" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">guaranteed colocation</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="600" :y1="120" :x2="670" :y2="120" color="#5eead4" :width="2" />
    <rect x="680" y="35" width="220" height="170" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="790" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Reducers pull</text>
    <text x="790" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">fetch their partition</text>
    <text x="790" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">from every mapper</text>
    <text x="790" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">external merge-sort</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بعد از ⁨Map⁩، خروجی میانی روی دیسک محلی ⁨worker⁩ نوشته می‌شود—نه روی ⁨HDFS⁩ یا ⁨GFS⁩ تکراری. سپس ⁨partitioning⁩ با فرمول ⁨hash(key) % num_reducers⁩ مشخص می‌کند هر کلید به کدام ⁨reducer⁩ برود. همین هش تضمین می‌کند هر رخداد ⁨"/home"⁩ در همه‌ی ⁨mapper⁩ها داخل یک سطل یکسان بیفتد.

⁨Reducer⁩ها معمولاً به‌صورت ⁨pull-based⁩ پارتیشن خودشان را از تک‌تک ⁨mapper⁩ها روی شبکه می‌کشند و با ⁨external merge-sort⁩ گروه‌بندی می‌کنند. این همان قلب ⁨Shuffle⁩ است—و اغلب گران‌ترین بخش جاب از نظر شبکه. پس طبیعی است که بهینه‌سازی شبکه را جدی بگیریم: ⁨Combiner⁩.

</div>
-->

---
layout: default
class: sc
section: Combiner
---

<div class="sc-kicker">Network Optimization</div>

# The Combiner · A Mini-Reducer on the Mapper

<div class="sc-lead">Pre-aggregate locally before the shuffle saturates the network.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Without combiner</div>
    <div class="mt-3" style="font-size:0.9rem; line-height:1.45">Mapper ships <b style="color:#fecaca">50,000</b> separate <span class="font-mono" style="color:#fecaca">(the, 1)</span> pairs over the network.</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.95rem">
    <div class="sc-chip good" style="font-size:0.65rem">With combiner</div>
    <div class="mt-3" style="font-size:0.9rem; line-height:1.45">Local mini-reduce emits a single <span class="font-mono" style="color:#a7f3d0">(the, 50000)</span> record before shuffle.</div>
  </div>
</div>

<div v-click class="sc-chip gold mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Pure optimization: the framework may run a combiner zero, one, or many times — correctness must not depend on it
</div>

<!--
<div dir="rtl" lang="fa">

⁨Combiner⁩ یک ⁨mini-reduce⁩ محلی روی همان ماشین ⁨Map⁩ است. بدون آن، ممکن است پنجاه‌هزار جفت جداگانه‌ی ⁨(the, 1)⁩ روی شبکه برود. با ⁨Combiner⁩، پیش‌تجمیع در حافظه یا روی دیسک محلی یک رکورد ⁨(the, 50000)⁩ می‌سازد و ترافیک ⁨Shuffle⁩ را گاهی چند مرتبه کمتر می‌کند.

قانون مهم: ⁨Combiner⁩ فقط بهینه‌سازی است. فریم‌ورک مجاز است صفر بار، یک بار، یا چند بار اجرا کند. صحت جاب نباید به اجرای قطعی ⁨Combiner⁩ وابسته باشد. برای همین فقط عملیات‌های خاصی با ⁨Combiner⁩ سازگارند—و میانگین مستقیم یکی از تله‌های معروف است.

</div>
-->

---
layout: default
class: sc
section: Combiner
---

<div class="sc-kicker">Combiner Correctness</div>

# Commutative &amp; Associative — Or Silent Errors

<div class="sc-lead">Average-of-averages is wrong when partition sizes differ.</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th style="width:28%">Operation</th>
      <th style="width:22%">Combiner?</th>
      <th>Why</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td>Sum / Count</td>
      <td style="color:#a7f3d0">Valid</td>
      <td>Associative &amp; commutative</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>Min / Max</td>
      <td style="color:#a7f3d0">Valid</td>
      <td>Local extrema yield the global extremum</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td>Average (direct)</td>
      <td style="color:#fecaca">Invalid</td>
      <td><span class="font-mono">(75+90)/2 = 82.5</span> vs weighted <span class="font-mono">(225+90)/4 = 78.75</span></td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-card sc-in mt-3" style="--d:.08s; padding:0.75rem 1rem">
  <div style="font-size:0.9rem"><b style="color:#fde68a">Workaround:</b> emit <span class="font-mono" style="color:#99f6e4">(sum, count)</span> · combiner sums both · reducer computes the final quotient</div>
</div>

<!--
<div dir="rtl" lang="fa">

تله‌ی ریاضی ⁨Combiner⁩ اینجاست. جمع و شمارش، و همچنین مین و مکس، چون شرکت‌پذیر و جابه‌جایی‌پذیرند با ⁨Combiner⁩ سازگارند. اما میانگین مستقیم نامعتبر است. میانگین دو میانگین محلی—مثلاً ۸۲٫۵—با میانگین وزنی واقعی—۷۸٫۷۵—یکی نیست، چون اندازه‌ی پارتیشن‌ها فرق دارد. خطای بی‌صدا و خطرناک.

راه‌حل مهندسی: ⁨mapper⁩ زوج ⁨(sum, count)⁩ بفرستد، ⁨combiner⁩ هر دو مؤلفه را جمع کند، و ⁨reducer⁩ در آخر خارج‌قسمت نهایی را حساب کند. حالت ترکیبی را حمل کنید، نه میانگین نیمه‌کاره را. بعد از بهینه‌سازی شبکه، سراغ شکست ماشین می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Faults
---

<div class="sc-kicker">Fault Tolerance</div>

# Handling Worker Crashes

<div class="sc-lead">Heartbeats detect failure · recovery depends on what already finished.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="280" height="190" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="160" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Coordinator</text>
    <text x="160" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">periodic heartbeats</text>
    <text x="160" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">unresponsive → failed</text>
    <text x="160" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reschedule in-progress</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="330" y="30" width="270" height="190" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="465" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Completed Map</text>
    <text x="465" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">MUST re-execute</text>
    <text x="465" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">intermediate output lived</text>
    <text x="465" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">on the dead local disk</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="630" y="30" width="270" height="190" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="765" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Completed Reduce</text>
    <text x="765" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Do NOT re-run</text>
    <text x="765" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">output already safely</text>
    <text x="765" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replicated in GFS / HDFS</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل بازیابی نامتقارن است و باید دقیق بفهمیدش. هماهنگ‌کننده با ⁨heartbeat⁩های دوره‌ای زنده‌بودن ⁨worker⁩ها را می‌سنجد. اگر ماشینی جواب ندهد، شکست‌خورده علامت می‌خورد و تسک‌های در حال اجرا فوراً روی ⁨worker⁩ سالم زمان‌بندی مجدد می‌شوند.

تمایز حیاتی: ⁨Map⁩ تکمیل‌شده روی گره‌ی مرده معمولاً باید از نو اجرا شود، چون خروجی میانی روی دیسک محلی همان گره بود و با مرگ ماشین از دست رفته. اما ⁨Reduce⁩ تکمیل‌شده معمولاً دوباره اجرا نمی‌شود، چون خروجی نهایی پیش‌تر روی ⁨GFS⁩ یا ⁨HDFS⁩ با تکرار امن نوشته شده. این عدم‌تقارن مستقیم از محل ذخیره‌ی میانی در برابر نهایی می‌آید. و همه‌ی این ⁨retry⁩ها یک فرض بزرگ دارند: قطعیت توابع.

</div>
-->

---
layout: default
class: sc
section: Faults
---

<div class="sc-kicker">Correctness Contract</div>

# Determinism &amp; Side-Effect Freedom

<div class="sc-lead">Transparent retries require <b>f(x) = y</b> on every run — every time.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Anti-pattern</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#fecaca">Side effects</div>
    <div class="sc-card-sub" style="font-size:0.88rem">Sending email or inserting into an external DB → double-writes on task retry</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.95rem">
    <div class="sc-chip good" style="font-size:0.65rem">Safe pattern</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#a7f3d0">Pure transforms</div>
    <div class="sc-card-sub" style="font-size:0.88rem">Write only framework outputs committed atomically when the job finishes</div>
  </div>
</div>

<div v-click class="sc-chip teal mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Functional purity is what makes crash recovery invisible to the programmer
</div>

<!--
<div dir="rtl" lang="fa">

بازیابی شفاف از کرش روی یک فرض سخت می‌ایستد: توابع باید قطعی باشند. همان ورودی، هر بار همان خروجی. اگر ⁨map⁩ یا ⁨reduce⁩ ایمیل بفرستد یا مستقیم در پایگاه خارجی ⁨insert⁩ کند، با ⁨retry⁩ تسک ممکن است دوبار بنویسد یا دوبار ایمیل بفرستد.

الگوی امن، تبدیل تابع‌گونه است: فقط به فایل‌های خروجی فریم‌ورک بنویسید؛ آن خروجی‌ها معمولاً در پایان جاب به‌صورت اتمی ⁨commit⁩ می‌شوند. خلوص تابعی اینجا شعار دانشگاهی نیست—شرط لازم برای این است که مکانیزم ⁨retry⁩ توزیع‌شده بی‌دردسر کار کند. حالا سراغ کلاسی از مشکل می‌رویم که شکست نیست، ولی جاب را زمین‌گیر می‌کند: ⁨straggler⁩ها.

</div>
-->

---
layout: default
class: sc
section: Stragglers
---

<div class="sc-kicker">Tail Latency</div>

# Stragglers &amp; Speculative Execution

<div class="sc-lead">One slow task can hold the entire job hostage.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="30" fill="#93a6bd" style="font-size:12px" font-weight="700">Task completion timeline</text>
    <rect x="40" y="55" width="520" height="28" rx="8" fill="rgba(94,234,212,0.35)" />
    <text x="50" y="74" fill="#0a141f" style="font-size:12px" font-weight="700">7,999 tasks · ~5 minutes</text>
    <rect x="40" y="105" width="820" height="28" rx="8" fill="rgba(248,113,113,0.45)" />
    <text x="50" y="124" fill="#eaf0f8" style="font-size:12px" font-weight="700">1 straggler · ~45 minutes (bad disk / CPU contention)</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="160" width="840" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="190" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Speculative execution</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Launch a backup copy · accept the first finisher · kill the other</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Straggler⁩ تسکی است که شکست نخورده، اما به‌خاطر دیسک کند یا رقابت ⁨CPU⁩ دردناک آهسته است. تصور کنید ۷٬۹۹۹ تسک در پنج دقیقه تمام شوند و یکی چهل‌وپنج دقیقه طول بکشد؛ کل جاب پشت همان یکی می‌ماند.

⁨Speculative Execution⁩ جواب کلاسیک است: ⁨Master⁩ یک کپی پشتیبان از تسک عقب‌مانده روی ماشین سالم اجرا می‌کند. هرکدام زودتر تمام شد قبول می‌شود و دیگری کشته می‌شود. با هزینه‌ی اندکی از ظرفیت آزاد، دم تأخیر کل جاب کوتاه می‌شود. اما یک دشمن برای این تکنیک وجود دارد که speculative از پسش برنمی‌آید: ⁨Data Skew⁩.

</div>
-->

---
layout: default
class: sc
section: Skew
---

<div class="sc-kicker">Data Skew</div>

# The Nemesis of Speculation

<div class="sc-lead">A hot key makes every copy of the task equally overloaded.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="30" width="160" height="180" rx="12" fill="rgba(248,113,113,0.15)" stroke="#f87171" stroke-width="2" />
    <text x="110" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">R0</text>
    <rect x="60" y="95" width="100" height="90" rx="8" fill="rgba(248,113,113,0.55)" />
    <text x="110" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">70% US</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="210" y="30" width="100" height="180" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="260" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">R1</text>
    <rect x="235" y="160" width="50" height="25" rx="6" fill="rgba(94,234,212,0.45)" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="330" y="30" width="100" height="180" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="380" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">R2</text>
    <rect x="355" y="165" width="50" height="20" rx="6" fill="rgba(94,234,212,0.35)" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="450" y="30" width="100" height="180" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="500" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">R3…</text>
    <text x="500" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">idle</text>
    <text x="500" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">in seconds</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="590" y="40" width="300" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="740" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Mitigations</text>
    <text x="740" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Salt hot keys: US_1, US_2</text>
    <text x="740" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">+ 2-stage aggregation</text>
    <text x="740" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">or aggressive combiners</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تفاوت ⁨straggler⁩ و ⁨data skew⁩ را قاطی نکنید. در ⁨skew⁩، مثلاً هفتاد درصد ترافیک سایت از یک کلید کشور مثل ⁨US⁩ می‌آید. ⁨Reducer 0⁩ زیر بار عظیم می‌ماند؛ بقیه در چند ثانیه تمام می‌شوند و بیکار می‌نشینند.

اینجا ⁨Speculative Execution⁩ کمک نمی‌کند، چون کپی پشتیبان همان بار عظیم را دوباره می‌گیرد. درمان معماری ⁨Salting⁩ است: کلید داغ را بشکنید به ⁨US_1⁩، ⁨US_2⁩ و مشابه، بار را روی چند ⁨reducer⁩ پخش کنید، بعد در مرحله‌ی دوم دوباره تجمیع کنید. ⁨Combiner⁩ تهاجمی هم قبل از ⁨Shuffle⁩ حجم را کم می‌کند. حالا از تئوری به دو کاربرد واقعی برویم.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Search Indexing</div>

# Beyond Word Count · Inverted Indexes

<div class="sc-lead">From HTML pages to ready-to-query posting lists.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="40" width="180" height="150" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="110" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Input</text>
    <text x="110" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace">(doc_id,</text>
    <text x="110" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace"> content)</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="215" :y1="115" :x2="255" :y2="115" color="#f4c14a" :width="2" />
    <rect x="260" y="40" width="150" height="150" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="335" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Map</text>
    <text x="335" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">emit</text>
    <text x="335" y="155" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-family="monospace">(term, id)</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="425" :y1="115" :x2="465" :y2="115" color="#a5b4fc" :width="2" />
    <rect x="470" y="40" width="160" height="150" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="550" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Shuffle</text>
    <text x="550" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">group by term</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="645" :y1="115" :x2="685" :y2="115" color="#5eead4" :width="2" />
    <rect x="690" y="40" width="210" height="150" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="795" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Reduce</text>
    <text x="795" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace">term →</text>
    <text x="795" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace">[d1, d4, d88]</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یکی از کاربردهای اصلی دنیای واقعی، ساخت ⁨Inverted Index⁩ برای جستجو است. ورودی صفحات ⁨HTML⁩ به‌شکل ⁨(doc_id, content)⁩ است. ⁨Map⁩ سند را توکنایز می‌کند و برای هر ترم ⁨(term, doc_id)⁩ می‌فرستد. ⁨Shuffle⁩ همه‌ی شناسه‌ی اسنادی را که همان کلمه‌ی جستجو را دارند کنار هم می‌گذارد. ⁨Reduce⁩ لیست ارسال یا ⁨posting list⁩ می‌سازد: ترم به فهرست اسناد.

خروجی، جدولی است که موتور جستجو می‌تواند فوری با کلیدواژه پرس‌وجو کند. میلیاردها صفحه با همان دو تابع ساده به ایندکس قابل جستجو تبدیل می‌شوند. کاربرد دوم: ⁨join⁩ در مقیاس بزرگ بدون پایگاه مشترک.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Distributed Joins</div>

# Beyond Word Count · Reduce-Side Joins

<div class="sc-lead">Group by foreign key · assemble joined records at the reducer.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="200" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Users table</text>
    <text x="120" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user_id · name</text>
    <rect x="20" y="130" width="200" height="80" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="120" y="165" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Orders table</text>
    <text x="120" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user_id · details</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="115" :x2="300" :y2="115" color="#f4c14a" :width="2" />
    <rect x="310" y="45" width="230" height="150" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="425" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Map emits</text>
    <text x="425" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace">(id, USER:name)</text>
    <text x="425" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-family="monospace">(id, ORDER:…)</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="560" :y1="115" :x2="620" :y2="115" color="#5eead4" :width="2" />
    <rect x="630" y="45" width="270" height="150" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="765" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Reduce merges</text>
    <text x="765" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">same user_id colocated</text>
    <text x="765" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">profile + order lines</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Reduce-Side Join⁩ ایده‌اش این است که حتی بدون یک پایگاه مشترک، با گروه‌بندی روی کلید خارجی می‌توانید رکوردهای join‌شده بسازید. از جدول ⁨Users⁩ مقدار ⁨(user_id, 'USER:' + name)⁩ و از جدول ⁨Orders⁩ مقدار ⁨(user_id, 'ORDER:' + details)⁩ را ⁨emit⁩ می‌کنید.

⁨Shuffle⁩ همه‌ی پروفایل و تاریخچه‌ی خرید همان ⁨user_id⁩ را به یک ⁨reducer⁩ می‌فرستد. آنجا می‌توانید ویژگی‌های کاربر را با خطوط سفارش ادغام کنید و خروجی join‌شده بسازید. برچسب نوع رکورد—⁨USER⁩ در برابر ⁨ORDER⁩—کمک می‌کند ⁨reducer⁩ بداند با چه چیزی طرف است. حالا محدودیت ساختاری خود مدل را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Structural Limits</div>

# Why Chained MapReduce Jobs Hurt

<div class="sc-lead">Every stage materializes to replicated disk — painful for iterative work.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="180" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Job 1</text>
    <text x="130" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Map → Reduce</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="85" :x2="320" :y2="85" color="#fb7185" :width="2" />
    <rect x="330" y="40" width="220" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="440" y="75" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">HDFS write</text>
    <text x="440" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">full output + replication</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="570" :y1="85" :x2="650" :y2="85" color="#fb7185" :width="2" />
    <rect x="660" y="40" width="220" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Job 2</text>
    <text x="770" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">read → process → write</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="120" y="160" width="680" height="60" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="197" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">PageRank · ML gradient descent: dozens of passes × disk I/O each time</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نقد معماری اینجاست. زنجیره‌ی جاب‌ها مجبور است خروجی کامل را روی دیسک بنویسد و روی شبکه تکرار کند، بعد جاب بعدی دوباره از ⁨HDFS⁩ بخواند، پردازش کند، و دوباره بنویسد. مدل دو مرحله‌ای خشک ⁨Map⁩ سپس ⁨Reduce⁩ برای خیلی از پایپلاین‌ها سفت و گران است.

برای الگوریتم‌های تکراری مثل ⁨PageRank⁩ یا گرادیان کاهشی یادگیری ماشین که ممکن است پنجاه دور روی داده بزنند، نوشتن روی دیسک تکراری در هر گام سربار کمرشکن می‌سازد. همین درد، مسیر را برای موتورهای حافظه‌محور باز کرد.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Lineage</div>

# From MapReduce to Apache Spark

<div class="sc-lead">Same shuffle idea · dramatically different intermediate storage.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:24%">Dimension</th>
      <th class="up" style="width:38%">Hadoop MapReduce</th>
      <th class="out" style="width:38%">Apache Spark</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s">
      <td>Intermediate storage</td>
      <td>Local disk / HDFS replication</td>
      <td style="color:#99f6e4">In-memory RDDs / DataFrames</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Pipeline model</td>
      <td>Rigid chains of 2-stage jobs</td>
      <td style="color:#99f6e4">Directed Acyclic Graph (DAG)</td>
    </tr>
    <tr class="sc-in" style="--d:.14s">
      <td>Iterative workloads</td>
      <td>Heavy disk I/O penalties</td>
      <td style="color:#99f6e4">Orders of magnitude faster</td>
    </tr>
    <tr class="sc-in" style="--d:.18s">
      <td>Programming API</td>
      <td>Low-level map &amp; reduce</td>
      <td style="color:#99f6e4">SQL · Streaming · ML</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td>Shuffle concept</td>
      <td>Network shuffle by key</td>
      <td style="color:#99f6e4">Network shuffle by key</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

نسب به ⁨Apache Spark⁩ و موتورهای مدرن را این‌طور ببینید: ⁨Spark⁩ موتور اجرای مبتنی بر دیسک را با نگه‌داشتن حالت میانی در حافظه—⁨RDD⁩ و ⁨DataFrame⁩—عوض کرد، پایپلاین را به ⁨DAG⁩ غنی تبدیل کرد، و برای کار تکراری اغلب مرتبه‌ها سریع‌تر شد. ⁨API⁩ هم از ⁨map/reduce⁩ سطح‌پایین به ⁨SQL⁩، جریان و یادگیری ماشین گسترش یافت.

اما مفهوم ⁨Shuffle⁩ بر اساس کلید روی شبکه همان ایده ماند. یعنی اصول ⁨MapReduce⁩ نمردند؛ لایه‌ی اجرا عوض شد. اگر امروز ⁨PySpark⁩، ⁨Flink⁩ یا ⁨BigQuery⁩ می‌نویسید، زیر پوست همان ⁨partitioning⁩ و ⁨shuffle⁩ را می‌بینید. پنج درس ماندگار را جمع کنیم.

</div>
-->

---
layout: default
class: sc
section: Lessons
---

<div class="sc-kicker">Timeless Lessons</div>

# Core Distributed Primitives That Survived

<div class="sc-lead">Modern engines still rest on these five ideas.</div>

<div class="mt-2" style="display:grid; gap:0.4rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.9rem; display:flex; gap:0.75rem; align-items:center">
    <span class="sc-chip teal" style="font-size:0.7rem; min-width:1.8rem; justify-content:center">1</span>
    <span style="font-size:0.9rem">Partition data into parallel bounded chunks</span>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.9rem; display:flex; gap:0.75rem; align-items:center">
    <span class="sc-chip teal" style="font-size:0.7rem; min-width:1.8rem; justify-content:center">2</span>
    <span style="font-size:0.9rem">Shuffle and re-partition by hash key</span>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.9rem; display:flex; gap:0.75rem; align-items:center">
    <span class="sc-chip teal" style="font-size:0.7rem; min-width:1.8rem; justify-content:center">3</span>
    <span style="font-size:0.9rem">Move compute to data to conserve bandwidth</span>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.9rem; display:flex; gap:0.75rem; align-items:center">
    <span class="sc-chip teal" style="font-size:0.7rem; min-width:1.8rem; justify-content:center">4</span>
    <span style="font-size:0.9rem">Tolerate failure via determinism and replays</span>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.9rem; display:flex; gap:0.75rem; align-items:center">
    <span class="sc-chip gold" style="font-size:0.7rem; min-width:1.8rem; justify-content:center">5</span>
    <span style="font-size:0.9rem">Isolate business logic from cluster orchestration</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پنج مفهوم بنیادین که ⁨MapReduce⁩ به سیستم‌های داده‌ی مدرن هدیه داد این‌هاست: پارتیشن‌کردن داده به تکه‌های موازی محدود؛ ⁨shuffle⁩ و بازپارتیشن با هش کلید؛ بردن محاسبه پیش داده برای صرفه‌جویی در پهنای باند؛ تحمل شکست با قطعیت تابعی و اجرای مجدد؛ و جدا کردن منطق کسب‌وکار برنامه‌نویس از ارکستراسیون کلاستر.

چه ⁨PySpark⁩ بنویسید، چه ⁨Flink⁩، چه ⁨SQL⁩ در ⁨BigQuery⁩ یا ⁨ClickHouse⁩، موتور زیرین هنوز روی همین مکانیک ⁨partitioning⁩ و ⁨shuffle⁩ تکیه دارد. اسلاید آخر جمع‌بندی معماری و دعوت به گفت‌وگوست.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>
<h1 style="font-size:1.35rem">Summary &amp; Architectural Wrap-Up</h1>
<div class="sc-lead">Map · Shuffle · Reduce — complexity lifted off application code</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Abstraction win</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Decoupled distributed-systems complexity from application code</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Three primitives</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Elegant combination of Map, Shuffle, and Reduce</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Runtime evolution</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Replaced in practice by in-memory engines — ideas remain foundational</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Still everywhere</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Partition · locality · deterministic replay · shuffle by key</div>
  </div>
</div>

<div class="mt-4 flex gap-3 flex-wrap justify-center">
  <span class="sc-chip teal" style="font-size:0.72rem">Discussion welcome</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Share Spark / Flink stories</span>
  <span class="sc-chip good" style="font-size:0.72rem">Q&amp;A in the comments</span>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨MapReduce⁩ پیچیدگی سیستم توزیع‌شده را از کد اپلیکیشن جدا کرد. ترکیب ظریف ⁨Map⁩، ⁨Shuffle⁩ و ⁨Reduce⁩ به مهندسان اجازه داد روی منطق کسب‌وکار تمرکز کنند. در زمان اجرا موتورهای حافظه‌محور جایش را گرفتند، اما این مدل هنوز زیربنای معماری داده‌ی مدرن است—از پارتیشن و ⁨locality⁩ تا ⁨replay⁩ قطعی و ⁨shuffle⁩ بر اساس کلید.

از همراهی‌تان ممنونم. اگر با ⁨Hadoop⁩، ⁨Spark⁩، ⁨Flink⁩ یا انبارهای ابری تجربه دارید، در نظرات بنویسید—کجا ⁨skew⁩ اذیتتان کرد، کجا ⁨combiner⁩ نجاتتان داد، و امروز کدام موتور را انتخاب می‌کنید. سؤال و بازخوردتان جلسه‌های بعدی را بهتر می‌کند. تا ویدیوی بعد، سیستم‌هایتان مقیاس‌پذیر بمانند.

</div>
-->
