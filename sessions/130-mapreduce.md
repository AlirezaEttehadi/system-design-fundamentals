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

سلام، خوش اومدید به جلسه‌ی صد و سی‌ام از مجموعه‌ی <bdi dir="ltr">System Design Fundamentals</bdi>. موضوع این ویدیو <bdi dir="ltr">MapReduce</bdi> هست. محاسبات توزیع‌شده تو مقیاس بزرگ.

سؤال پایه‌ای اینه. وقتی داده از حافظه و حتی از توان خوندن دیسک یه ماشین جلو می‌زنه، چی کار می‌کنید؟ گوگل تو اوایل دهه‌ی ۲۰۰۰ با همین دیوار روبه‌رو شد. خزنده‌ها، لاگ‌ها و ایندکس جستجو دیگه روی یه سرور جا نمی‌شدن. <bdi dir="ltr">MapReduce</bdi> این پیچیدگی رو به دو تا تابع ساده فشرده کرد. <bdi dir="ltr">map</bdi> و <bdi dir="ltr">reduce</bdi>. فریم‌ورک بقیه رو برداشت. تقسیم داده، زمان‌بندی، جابه‌جایی شبکه، و بازیابی از شکست.

تو حدود دوازده تا پانزده دقیقه‌ی آینده از مسئله‌ی ده ترابایتی شروع می‌کنیم، قرارداد <bdi dir="ltr">Map</bdi> و <bdi dir="ltr">Reduce</bdi> و فاز <bdi dir="ltr">Shuffle</bdi> رو باز می‌کنیم، بعد می‌ریم سراغ <bdi dir="ltr">Data Locality</bdi>، <bdi dir="ltr">Combiner</bdi>، تحمل خطا، <bdi dir="ltr">Speculative Execution</bdi>، <bdi dir="ltr">skew</bdi>، و کاربردهایی مثل ایندکس معکوس و <bdi dir="ltr">join</bdi>. آخرش می‌بینیم چرا موتورهایی مثل <bdi dir="ltr">Spark</bdi> اومدن، ولی اصول همون موند. شروع کنیم.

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

فرض کنید ده ترابایت لاگ دسترسی سرور وب روی دیسک دارید و می‌خواید فرکانس درخواست هر <bdi dir="ltr">URL</bdi> رو با یه <bdi dir="ltr">hash map</bdi> تو حافظه بشمارید. حتی قبل از هر پردازش، فقط خوندن ترتیبی دیسک با سرعت حدود ۲۰۰ مگابایت بر ثانیه بیش از چهارده ساعت طول می‌کشه. مقیاس عمودی این‌جا کم میاره. دیسک سریع‌تر بخرید، باز هم ساعت‌ها می‌خونید. حافظه رو بزرگ کنید، باز هم <bdi dir="ltr">bottleneck</bdi> ورودی و خروجی می‌مونه.

اگه کار رو روی هزار ماشین بشکنید، از نظر تئوری زمان خوندن می‌تونه به کمتر از یه دقیقه برسه. ولی همون لحظه سؤال‌های هماهنگی ظاهر می‌شن. داده رو چطور تقسیم کنید؟ نتایج جزئی رو چطور جمع کنید؟ اگه وسط کار ماشین بمیره چی؟ اسلاید بعد دقیقاً همین تله‌ی سیستم‌های توزیع‌شده رو باز می‌کنه.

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

سیستم‌های توزیع‌شده بدنامن، نه به‌خاطر جمع زدن عددها، به‌خاطر هماهنگی. بدون یه چارچوب آماده که این پیچیدگی رو بپوشونه، هر مهندس داده مجبوره از صفر <bdi dir="ltr">socket</bdi>، تشخیص شکست، همگام‌سازی، و منطق <bdi dir="ltr">retry</bdi> بنویسه. برای هر جاب جدید همون هزار خط شکننده تکرار می‌شه.

چهار تا کابوس کلاسیک اینان. تقسیم عادلانه‌ی ورودی، تجمیع نتایج جزئی هزار تا <bdi dir="ltr">worker</bdi>، رفتار در برابر کرش و دیسک خراب، و این‌که آیا باید برای هر مسئله‌ی جدید دوباره شبکه‌کاری و همگام‌سازی رو از نو بنویسید. <bdi dir="ltr">MapReduce</bdi> دقیقاً برای شکستن این تله اومد. برنامه‌نویس منطق کسب‌وکار رو می‌نویسه. فریم‌ورک عملیات رو برمی‌داره.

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

مقاله‌ی جریان‌ساز گوگل تو ۲۰۰۴ یه قرارداد روشن گذاشت. تو فقط دو تا تابع می‌نویسید. <bdi dir="ltr">map</bdi> و <bdi dir="ltr">reduce</bdi>. در عوض، فریم‌ورک همه‌ی بار عملیاتی رو برمی‌داره. شکستن ورودی، زمان‌بندی تسک‌ها، گذاشتن کار نزدیک داده، <bdi dir="ltr">shuffle</bdi> رکوردهای میانی روی شبکه، <bdi dir="ltr">retry</bdi> برای <bdi dir="ltr">worker</bdi>های شکست‌خورده، و نوشتن خروجی پایدار.

محدودیت عمدیه. نمی‌تونید هر مدل محاسباتی دلخواهی رو آزادانه بیان کنید. ولی در ازای همون محدودیت، موازی‌سازی، تحمل خطا و انتقال شبکه «رایگان» می‌شه. این تقسیم مسئولیت قلب <bdi dir="ltr">MapReduce</bdi> هست. حالا خود قرارداد <bdi dir="ltr">Map</bdi> رو ببینیم.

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

قرارداد <bdi dir="ltr">Map</bdi> ساده‌ست. یه رکورد ورودی می‌گیره و صفر یا چند جفت کلید–مقدار میانی بیرون می‌ده. مثلاً یه خط لاگ رو پارس می‌کنید و <bdi dir="ltr">("/products", 1)</bdi> رو <bdi dir="ltr">emit</bdi> می‌کنید.

ویژگی معماری حیاتی، استقلال کامله. رکورد <bdi dir="ltr">N</bdi> هیچ آگاهی از رکورد <bdi dir="ltr">N+1</bdi> نداره. نه قفل مشترک، نه وضعیت سراسری. دقیقاً به‌خاطر همین استقلال می‌تونید ورودی رو به هزاران تکه‌ی مستقل ببرید و بدون همگام‌سازی روی ماشین‌های مختلف موازی اجرا کنید. این همون دلیلیه که <bdi dir="ltr">Map</bdi> این‌قدر خوب مقیاس می‌شه. ولی <bdi dir="ltr">Reduce</bdi> به‌تنهایی کافی نیست. حلقه‌ی گم‌شده وسط راهه.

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

قرارداد <bdi dir="ltr">Reduce</bdi> اینه. یه کلید و یه لیست، یا بهتر بگیم یه <bdi dir="ltr">iterator</bdi>، از همه‌ی مقادیر اون کلید رو می‌گیره و نتیجه‌ی تجمیعی می‌سازه. برای <bdi dir="ltr">"/home"</bdi> ممکنه هزاران عدد یک بیاد و خروجی نهایی <bdi dir="ltr">("/home", 42000)</bdi> باشه.

نکته‌ی ظریف. <bdi dir="ltr">reducer</bdi> فقط وقتی درست کار می‌کنه که همه‌ی مقادیر یه کلید پیشش باشه. کار واقعی وسط راهه. پانصد تا <bdi dir="ltr">map worker</bdi> مختلف ممکنه برای همین کلید مقدار تولید کرده باشن. فریم‌ورک باید اون‌ها رو جمع کنه و گروه‌بندی کنه. به این فاز می‌گیم <bdi dir="ltr">Shuffle</bdi>. قبل از مکانیک عمیق‌تر، یه مثال کلاسیک کامل رو قدم‌به‌قدم ببینیم. شمارش کلمات.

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

مثال کلاسیک شمارش کلمات رو قدم‌به‌قدم بریم. سند یک. <bdi dir="ltr">the quick brown fox</bdi>. سند دو. <bdi dir="ltr">the fox jumped over the lazy dog</bdi>. فاز <bdi dir="ltr">Map</bdi> برای هر کلمه یه جفت <bdi dir="ltr">(word, 1)</bdi> بیرون می‌ده. فاز <bdi dir="ltr">Shuffle</bdi> کلیدهای یکسان رو کنار هم می‌ذاره. <bdi dir="ltr">fox → [1, 1</bdi>] و <bdi dir="ltr">the → [1, 1, 1</bdi>]. فاز <bdi dir="ltr">Reduce</bdi> لیست رو جمع می‌زنه و <bdi dir="ltr">(fox, 2)</bdi> و <bdi dir="ltr">(the, 3)</bdi> می‌سازه.

این مثال اسباب‌بازی روی یه اسلاید جا می‌شه، ولی همون کد <bdi dir="ltr">map</bdi> و <bdi dir="ltr">reduce</bdi> بدون تغییر روی دو میلیارد سند و هزاران گره اجرا می‌شه. مقیاس‌پذیری از مدل برنامه‌نویسی میاد، نه از بازنویسی منطق. حالا ببینیم فریم‌ورک واقعاً جاب رو چطور روی کلاستر اجرا می‌کنه.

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

داده روی سامانه‌ی فایل توزیع‌شده، <bdi dir="ltr">GFS</bdi> یا <bdi dir="ltr">HDFS</bdi>، تو بلوک‌های معمولاً ۶۴ یا ۱۲۸ مگابایتی ذخیره می‌شه. یه فایل یک ترابایتی با بلوک ۱۲۸ مگابایتی تقریباً هشت هزار <bdi dir="ltr">Input Split</bdi> می‌سازه، و هر <bdi dir="ltr">split</bdi> معمولاً یه <bdi dir="ltr">Map Task</bdi> می‌شه.

یه فرایند هماهنگ‌کننده، تو مقاله‌ی اصلی <bdi dir="ltr">Master</bdi> و تو اکوسیستم <bdi dir="ltr">YARN</bdi> معمولاً <bdi dir="ltr">ApplicationMaster</bdi>، وضعیت تسک‌ها رو ردگیری می‌کنه. بیکار، در حال اجرا، یا تکمیل‌شده، و اون‌ها رو به <bdi dir="ltr">worker</bdi>ها می‌سپاره. این لایه‌ی زمان‌بندی همون چیزیه که برنامه‌نویس دیگه مجبور نیست برای هر جاب از صفر بنویسه. قانون طلایی بعدی. محاسبات رو پیش داده ببرید، نه داده رو پیش محاسبه.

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

اصل طلایی <bdi dir="ltr">Data Locality</bdi> اینه. محاسبه رو پیش داده ببرید، نه داده رو پیش محاسبه. جابه‌جا کردن یه ترابایت روی سوئیچ‌های شبکه یعنی تأخیر و شلوغی. فرستادن یه باینری پنجاه‌کیلوبایتی به ماشینی که بلوک رو روی دیسک محلی داره تقریباً آنیه.

سلسله‌مراتب ترجیح معمولاً اینه. همون ماشین، بعد همون رک، بعد بین‌رک. تو کلاسترهای آن‌پرمیس، خوندن از باس دیسک محلی پهنای باند شبکه رو نجات می‌داد. تو ابر مدرن، <bdi dir="ltr">S3</bdi> و <bdi dir="ltr">object storage</bdi> محاسبه و ذخیره رو جدا کردن. ولی اصل زنده می‌مونه. به‌شکل <bdi dir="ltr">partition filtering</bdi>، هرس ستون، و کمتر خوندن داده. حالا مکانیک <bdi dir="ltr">Shuffle</bdi> و <bdi dir="ltr">partitioning</bdi> رو باز کنیم.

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

بعد از <bdi dir="ltr">Map</bdi>، خروجی میانی روی دیسک محلی <bdi dir="ltr">worker</bdi> نوشته می‌شه. نه روی <bdi dir="ltr">HDFS</bdi> یا <bdi dir="ltr">GFS</bdi> تکراری. بعد <bdi dir="ltr">partitioning</bdi> با فرمول <bdi dir="ltr">hash(key) % num_reducers</bdi> مشخص می‌کنه هر کلید به کدوم <bdi dir="ltr">reducer</bdi> بره. همین هش تضمین می‌کنه هر رخداد <bdi dir="ltr">"/home"</bdi> تو همه‌ی <bdi dir="ltr">mapper</bdi>ها داخل یه سطل یکسان بیفته.

<bdi dir="ltr">Reducer</bdi>ها معمولاً به‌صورت <bdi dir="ltr">pull-based</bdi> پارتیشن خودشون رو از تک‌تک <bdi dir="ltr">mapper</bdi>ها روی شبکه می‌کشن و با <bdi dir="ltr">external merge-sort</bdi> گروه‌بندی می‌کنن. این همون قلب <bdi dir="ltr">Shuffle</bdi> هست. و اغلب گرون‌ترین بخش جاب از نظر شبکه. پس طبیعیه که بهینه‌سازی شبکه رو جدی بگیریم. <bdi dir="ltr">Combiner</bdi>.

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

<bdi dir="ltr">Combiner</bdi> یه <bdi dir="ltr">mini-reduce</bdi> محلی روی همون ماشین <bdi dir="ltr">Map</bdi> هست. بدون اون، ممکنه پنجاه‌هزار جفت جداگانه‌ی <bdi dir="ltr">(the, 1)</bdi> روی شبکه بره. با <bdi dir="ltr">Combiner</bdi>، پیش‌تجمیع تو حافظه یا روی دیسک محلی یه رکورد <bdi dir="ltr">(the, 50000)</bdi> می‌سازه و ترافیک <bdi dir="ltr">Shuffle</bdi> رو گاهی چند مرتبه کمتر می‌کنه.

قانون مهم. <bdi dir="ltr">Combiner</bdi> فقط بهینه‌سازیه. فریم‌ورک مجازه صفر بار، یه بار، یا چند بار اجراش کنه. صحت جاب نباید به اجرای قطعی <bdi dir="ltr">Combiner</bdi> وابسته باشه. برای همین فقط عملیات‌های خاصی با <bdi dir="ltr">Combiner</bdi> سازگارن. و میانگین مستقیم یکی از تله‌های معروفه.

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

تله‌ی ریاضی <bdi dir="ltr">Combiner</bdi> اینجاست. جمع و شمارش، و همچنین مین و مکس، چون شرکت‌پذیر و جابه‌جایی‌پذیرن با <bdi dir="ltr">Combiner</bdi> سازگارن. ولی میانگین مستقیم نامعتبره. میانگین دو تا میانگین محلی، مثلاً ۸۲٫۵، با میانگین وزنی واقعی، ۷۸٫۷۵، یکی نیست، چون اندازه‌ی پارتیشن‌ها فرق داره. خطای بی‌صدا و خطرناک.

راه‌حل مهندسی. <bdi dir="ltr">mapper</bdi> زوج <bdi dir="ltr">(sum, count)</bdi> بفرسته، <bdi dir="ltr">combiner</bdi> هر دو مؤلفه رو جمع کنه، و <bdi dir="ltr">reducer</bdi> آخرش خارج‌قسمت نهایی رو حساب کنه. حالت ترکیبی رو حمل کنید، نه میانگین نیمه‌کاره رو. بعد از بهینه‌سازی شبکه، می‌ریم سراغ شکست ماشین.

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

مدل بازیابی نامتقارنه و باید دقیق بفهمیدش. هماهنگ‌کننده با <bdi dir="ltr">heartbeat</bdi>های دوره‌ای زنده‌بودن <bdi dir="ltr">worker</bdi>ها رو می‌سنجه. اگه ماشینی جواب نده، شکست‌خورده علامت می‌خوره و تسک‌های در حال اجرا فوراً روی <bdi dir="ltr">worker</bdi> سالم دوباره زمان‌بندی می‌شن.

تمایز حیاتی. <bdi dir="ltr">Map</bdi> تکمیل‌شده روی گره‌ی مرده معمولاً باید از نو اجرا بشه، چون خروجی میانی روی دیسک محلی همون گره بود و با مرگ ماشین از دست رفته. ولی <bdi dir="ltr">Reduce</bdi> تکمیل‌شده معمولاً دوباره اجرا نمی‌شه، چون خروجی نهایی پیش‌تر روی <bdi dir="ltr">GFS</bdi> یا <bdi dir="ltr">HDFS</bdi> با تکرار امن نوشته شده. این عدم‌تقارن مستقیم از محل ذخیره‌ی میانی در برابر نهایی میاد. و همه‌ی این <bdi dir="ltr">retry</bdi>ها یه فرض بزرگ دارن. قطعیت توابع.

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

بازیابی تمیز از کرش روی یه فرض سخت می‌ایسته. توابع باید قطعی باشن. همون ورودی، هر بار همون خروجی. اگه <bdi dir="ltr">map</bdi> یا <bdi dir="ltr">reduce</bdi> ایمیل بفرسته یا مستقیم تو پایگاه خارجی <bdi dir="ltr">insert</bdi> کنه، با <bdi dir="ltr">retry</bdi> تسک ممکنه دو بار بنویسه یا دو بار ایمیل بفرسته.

الگوی امن، تبدیل تابع‌گونه‌ست. فقط به فایل‌های خروجی فریم‌ورک بنویسید. اون خروجی‌ها معمولاً آخر جاب به‌صورت اتمی <bdi dir="ltr">commit</bdi> می‌شن. خلوص تابعی این‌جا شعار درسی نیست. شرط لازمه برای اینکه مکانیزم <bdi dir="ltr">retry</bdi> توزیع‌شده بی‌دردسر کار کنه. حالا می‌ریم سراغ کلاسی از مشکل که شکست نیست، ولی جاب رو زمین‌گیر می‌کنه. <bdi dir="ltr">straggler</bdi>ها.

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

<bdi dir="ltr">Straggler</bdi> تسکیه که شکست نخورده، ولی به‌خاطر دیسک کند یا رقابت <bdi dir="ltr">CPU</bdi> دردناک آهسته‌ست. فرض کنید ۷٬۹۹۹ تسک تو پنج دقیقه تموم بشن و یکی چهل‌وپنج دقیقه طول بکشه. کل جاب پشت همون یکی می‌مونه.

<bdi dir="ltr">Speculative Execution</bdi> جواب کلاسیکه. <bdi dir="ltr">Master</bdi> یه کپی پشتیبان از تسک عقب‌مانده رو روی ماشین سالم اجرا می‌کنه. هر کدوم زودتر تموم شد قبول می‌شه و دیگری کشته می‌شه. با هزینه‌ی اندکی از ظرفیت آزاد، دم تأخیر کل جاب کوتاه می‌شه. ولی یه دشمن برای این تکنیک هست که speculative از پسش برنمیاد. <bdi dir="ltr">Data Skew</bdi>.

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

فرق <bdi dir="ltr">straggler</bdi> و <bdi dir="ltr">data skew</bdi> رو قاطی نکنید. تو <bdi dir="ltr">skew</bdi>، مثلاً هفتاد درصد ترافیک سایت از یه کلید کشور مثل <bdi dir="ltr">US</bdi> میاد. <bdi dir="ltr">Reducer 0</bdi> زیر بار عظیم می‌مونه. بقیه تو چند ثانیه تموم می‌شن و بیکار می‌شینن.

این‌جا <bdi dir="ltr">Speculative Execution</bdi> کمک نمی‌کنه، چون کپی پشتیبان همون بار عظیم رو دوباره می‌گیره. درمان معماری <bdi dir="ltr">Salting</bdi> هست. کلید داغ رو بشکنید به <bdi dir="ltr">US_1</bdi>، <bdi dir="ltr">US_2</bdi> و مشابه، بار رو روی چند تا <bdi dir="ltr">reducer</bdi> پخش کنید، بعد تو مرحله‌ی دوم دوباره تجمیع کنید. <bdi dir="ltr">Combiner</bdi> تهاجمی هم قبل از <bdi dir="ltr">Shuffle</bdi> حجم رو کم می‌کنه. حالا از تئوری می‌ریم سراغ دو تا کاربرد واقعی.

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

یکی از کاربردهای اصلی دنیای واقعی، ساخت <bdi dir="ltr">Inverted Index</bdi> برای جستجوست. ورودی صفحه‌های <bdi dir="ltr">HTML</bdi> به‌شکل <bdi dir="ltr">(doc_id, content)</bdi> هست. <bdi dir="ltr">Map</bdi> سند رو توکنایز می‌کنه و برای هر ترم <bdi dir="ltr">(term, doc_id)</bdi> می‌فرسته. <bdi dir="ltr">Shuffle</bdi> همه‌ی شناسه‌ی اسنادی رو که همون کلمه‌ی جستجو رو دارن کنار هم می‌ذاره. <bdi dir="ltr">Reduce</bdi> لیست ارسال یا <bdi dir="ltr">posting list</bdi> می‌سازه. ترم به فهرست اسناد.

خروجی، جدولیه که موتور جستجو می‌تونه فوری با کلیدواژه پرس‌وجو کنه. میلیاردها صفحه با همون دو تا تابع ساده به ایندکس قابل جستجو تبدیل می‌شن. کاربرد دوم. <bdi dir="ltr">join</bdi> تو مقیاس بزرگ بدون پایگاه مشترک.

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

ایده‌ی <bdi dir="ltr">Reduce-Side Join</bdi> اینه که حتی بدون یه پایگاه مشترک، با گروه‌بندی روی کلید خارجی می‌تونید رکوردهای <bdi dir="ltr">join</bdi>شده بسازید. از جدول <bdi dir="ltr">Users</bdi> مقدار <bdi dir="ltr">(user_id, 'USER:' + name)</bdi> و از جدول <bdi dir="ltr">Orders</bdi> مقدار <bdi dir="ltr">(user_id, 'ORDER:' + details)</bdi> رو <bdi dir="ltr">emit</bdi> می‌کنید.

<bdi dir="ltr">Shuffle</bdi> همه‌ی پروفایل و تاریخچه‌ی خرید همون <bdi dir="ltr">user_id</bdi> رو به یه <bdi dir="ltr">reducer</bdi> می‌فرسته. اون‌جا می‌تونید ویژگی‌های کاربر رو با خطوط سفارش ادغام کنید و خروجی <bdi dir="ltr">join</bdi>شده بسازید. برچسب نوع رکورد، <bdi dir="ltr">USER</bdi> در برابر <bdi dir="ltr">ORDER</bdi>، کمک می‌کنه <bdi dir="ltr">reducer</bdi> بدونه با چی طرفه. حالا محدودیت ساختاری خود مدل رو ببینیم.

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

نقد معماری اینجاست. زنجیره‌ی جاب‌ها مجبوره خروجی کامل رو روی دیسک بنویسه و روی شبکه تکرار کنه، بعد جاب بعدی دوباره از <bdi dir="ltr">HDFS</bdi> بخونه، پردازش کنه، و دوباره بنویسه. مدل دو مرحله‌ای خشک <bdi dir="ltr">Map</bdi> بعد <bdi dir="ltr">Reduce</bdi> برای خیلی از پایپلاین‌ها سفت و گرونه.

برای الگوریتم‌های تکراری مثل <bdi dir="ltr">PageRank</bdi> یا گرادیان کاهشی یادگیری ماشین که ممکنه پنجاه دور روی داده بزنن، نوشتن روی دیسک تکراری تو هر گام سربار کمرشکن می‌سازه. همین درد، مسیر رو برای موتورهای حافظه‌محور باز کرد.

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

نسبت به <bdi dir="ltr">Apache Spark</bdi> و موتورهای مدرن رو این‌طور ببینید. <bdi dir="ltr">Spark</bdi> موتور اجرای مبتنی بر دیسک رو با نگه داشتن حالت میانی تو حافظه، <bdi dir="ltr">RDD</bdi> و <bdi dir="ltr">DataFrame</bdi>، عوض کرد، پایپلاین رو به <bdi dir="ltr">DAG</bdi> غنی تبدیل کرد، و برای کار تکراری اغلب مرتبه‌ها سریع‌تر شد. <bdi dir="ltr">API</bdi> هم از <bdi dir="ltr">map/reduce</bdi> سطح‌پایین به <bdi dir="ltr">SQL</bdi>، جریان و یادگیری ماشین گسترش پیدا کرد.

ولی مفهوم <bdi dir="ltr">Shuffle</bdi> بر اساس کلید روی شبکه همون ایده موند. یعنی اصول <bdi dir="ltr">MapReduce</bdi> نمردن. لایه‌ی اجرا عوض شد. اگه امروز <bdi dir="ltr">PySpark</bdi>، <bdi dir="ltr">Flink</bdi> یا <bdi dir="ltr">BigQuery</bdi> می‌نویسید، زیر پوست همون <bdi dir="ltr">partitioning</bdi> و <bdi dir="ltr">shuffle</bdi> رو می‌بینید. پنج درس ماندگار رو جمع کنیم.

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

پنج مفهوم پایه‌ای که <bdi dir="ltr">MapReduce</bdi> به سیستم‌های داده‌ی مدرن هدیه داد ایناست. پارتیشن کردن داده به تکه‌های موازی محدود. <bdi dir="ltr">shuffle</bdi> و بازپارتیشن با هش کلید. بردن محاسبه پیش داده برای صرفه‌جویی تو پهنای باند. تحمل شکست با قطعیت تابعی و اجرای مجدد. و جدا کردن منطق کسب‌وکار برنامه‌نویس از ارکستراسیون کلاستر.

چه <bdi dir="ltr">PySpark</bdi> بنویسید، چه <bdi dir="ltr">Flink</bdi>، چه <bdi dir="ltr">SQL</bdi> تو <bdi dir="ltr">BigQuery</bdi> یا <bdi dir="ltr">ClickHouse</bdi>، موتور زیرین هنوز روی همین مکانیک <bdi dir="ltr">partitioning</bdi> و <bdi dir="ltr">shuffle</bdi> تکیه داره. اسلاید آخر جمع‌بندی معماری و دعوت به گفت‌وگوست.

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

جمع کنیم. <bdi dir="ltr">MapReduce</bdi> پیچیدگی سیستم توزیع‌شده رو از کد اپلیکیشن جدا کرد. ترکیب <bdi dir="ltr">Map</bdi>، <bdi dir="ltr">Shuffle</bdi> و <bdi dir="ltr">Reduce</bdi> به مهندس‌ها اجازه داد روی منطق کسب‌وکار تمرکز کنن. تو زمان اجرا موتورهای حافظه‌محور جاش رو گرفتن، ولی این مدل هنوز زیربنای معماری داده‌ی مدرنه. از پارتیشن و <bdi dir="ltr">locality</bdi> تا <bdi dir="ltr">replay</bdi> قطعی و <bdi dir="ltr">shuffle</bdi> بر اساس کلید.

ممنون که همراه بودید. اگه با <bdi dir="ltr">Hadoop</bdi>، <bdi dir="ltr">Spark</bdi>، <bdi dir="ltr">Flink</bdi> یا انبارهای ابری تجربه دارید، تو کامنت‌ها بنویسید. کجا <bdi dir="ltr">skew</bdi> اذیتتون کرد، کجا <bdi dir="ltr">combiner</bdi> نجاتتون داد، و امروز کدوم موتور رو انتخاب می‌کنید. سؤال و بازخوردتون جلسه‌های بعدی رو بهتر می‌کنه. تا ویدیوی بعد، سیستم‌هاتون مقیاس‌پذیر بمونن.

</div>
-->
