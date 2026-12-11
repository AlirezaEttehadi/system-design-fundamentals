---
theme: default
title: HyperLogLog
info: |
  HyperLogLog — System Design Fundamentals, Session 125.
  A Persian-narrated educational video on fixed-memory cardinality
  estimation: coin-flip intuition, hash leading zeros, register
  partitioning, harmonic mean aggregation, Linear Counting and
  HyperLogLog++, lossless max-merging, intersection limits, and
  production use in Redis, BigQuery, Presto/Trino, and Elasticsearch.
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
  ogTitle: HyperLogLog
  ogDescription: Cardinality estimation in kilobytes
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 125</div>
<h1 style="font-size: 2.85rem; line-height: 1.02">HyperLogLog</h1>
<div class="mt-3 text-xl muted leading-snug">Estimating Billions of Unique Items in Kilobytes</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Cardinality estimation: How many distinct items visited?</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Fixed memory footprint (~12 KB in Redis)</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Under 1% standard error across billions of elements</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="16" y="24" width="190" height="272" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" />
    <text x="111" y="52" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Exact Hash Set</text>
    <text x="111" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:11px">50M unique readers</text>
    <rect x="36" y="100" width="150" height="36" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="111" y="123" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">8-byte user IDs</text>
    <text x="111" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Grows with uniques</text>
    <text x="111" y="230" text-anchor="middle" fill="#fecaca" style="font-size:28px" font-weight="800">~400 MB</text>
    <text x="111" y="260" text-anchor="middle" fill="#93a6bd" style="font-size:11px">per article · per day</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="230" y="24" width="214" height="272" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
    <text x="337" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">HyperLogLog</text>
    <text x="337" y="74" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Same 50M visitors</text>
    <g>
      <rect x="258" y="100" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
      <rect x="286" y="100" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="314" y="100" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
      <rect x="342" y="100" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="370" y="100" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
      <rect x="398" y="100" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="258" y="128" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="286" y="128" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
      <rect x="314" y="128" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="342" y="128" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
      <rect x="370" y="128" width="22" height="22" rx="3" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c" />
      <rect x="398" y="128" width="22" height="22" rx="3" fill="rgba(94,234,212,0.3)" stroke="#5eead4" />
    </g>
    <text x="337" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fixed register sketch</text>
    <text x="337" y="230" text-anchor="middle" fill="#99f6e4" style="font-size:28px" font-weight="800">~12 KB</text>
    <text x="337" y="260" text-anchor="middle" fill="#93a6bd" style="font-size:11px">&lt; 1% standard error</text>
  </g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی <bdi dir="ltr">HyperLogLog</bdi>. یه سؤال خیلی ساده هست که سامانه‌های تحلیل بزرگ مدام باهاش روبه‌رو می‌شن. چند تا آیتم <bdi dir="ltr">Distinct</bdi> دیدیم؟ چند تا خواننده‌ی یکتا، چند تا بازدیدکننده‌ی یکتا، چند تا آدرس <bdi dir="ltr">IP</bdi> یکتا؟

برای مجموعه‌های کوچیک، یه <bdi dir="ltr">Hash Set</bdi> از شناسه‌ها کافیه. ولی وقتی روزی پنجاه میلیون خواننده‌ی یکتا دارید، فقط خودِ شناسه‌های هشت‌بایتی حدود چهارصد مگابایت حافظه می‌خوان. این قبل از سربار ساختاره. حالا این رو ضرب کنید تو تعداد مقاله‌ها، روزها، کشورها و دستگاه‌ها. حافظه منفجر می‌شه.

دو تا دنیا رو ببینید. این‌ور یه مجموعه‌ی دقیق داریم که با هر کاربر جدید بزرگ‌تر می‌شه. اون‌ور یه اسکچ فشرده‌ی ثابته. حدود دوازده کیلوبایت تو <bdi dir="ltr">Redis</bdi>. همون مقیاس رو با خطای استاندارد زیر یک درصد تخمین می‌زنه. <bdi dir="ltr">HyperLogLog</bdi> همین ایده‌ی ریاضیه. <bdi dir="ltr">Cardinality Estimation</bdi> با حافظه‌ی ثابت. تو ادامه می‌بینیم شهود پرتاب سکه چطور به صفرهای ابتدایی هش تبدیل می‌شه.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">The Problem</div>
<h1 style="font-size:1.55rem">Distinct Readers on a Content Platform</h1>
<div class="sc-lead">Goal: Count unique daily readers per article (10 views by 1 user = 1 reader)</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="20" width="220" height="260" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="130" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Exact solution</text>
    <text x="130" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Hash set of</text>
    <text x="130" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">8-byte user IDs</text>
    <text x="130" y="160" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800">50M readers</text>
    <text x="130" y="200" text-anchor="middle" fill="#fde68a" style="font-size:20px" font-weight="800">~400 MB</text>
    <text x="130" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:11px">per article · per day</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="255" :y1="150" :x2="330" :y2="150" color="#fb7185" :width="2" flow />
    <text x="292" y="130" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">slice</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="340" y="30" width="560" height="240" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="620" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Memory explosion</text>
    <rect x="370" y="90" width="120" height="50" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="430" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">1M articles</text>
    <rect x="510" y="90" width="120" height="50" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="570" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">× days / weeks</text>
    <rect x="650" y="90" width="110" height="50" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="705" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">× countries</text>
    <rect x="780" y="90" width="95" height="50" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
    <text x="827" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">× devices</text>
    <text x="620" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Each combination needs its own set</text>
    <text x="620" y="225" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">→ Petabytes for exact sets</text>
  </g>
</svg>
<!--
<div dir="rtl">

فرض کنید یه پلتفرم محتوا دارید. هدف این نیست که تعداد کل بازدید رو بدونید. می‌خواید بدونید چند نفرِ متفاوت مقاله رو خوندن. اگه یه کاربر ده بار همون مقاله رو باز کنه، هنوز یه خواننده‌ست. نه ده تا.

راه‌حل دقیق ساده به نظر می‌رسه. برای هر مقاله یه <bdi dir="ltr">Hash Set</bdi> از شناسه‌های کاربری هشت‌بایتی نگه دارید. آخر روز، اندازه‌ی مجموعه می‌شه تعداد خواننده‌های یکتا. ولی یه مقاله‌ی محبوب با پنجاه میلیون خواننده‌ی یکتا حدود چهارصد مگابایت فقط برای شناسه‌ها می‌خواد. باز هم قبل از سربار ساختار.

حالا فرض کنید یه میلیون مقاله دارید، و برش‌های زمانیِ روز و هفته و ماه، و کشور و نوع دستگاه رو هم اضافه کنید. هر ترکیب مجموعه‌ی خودش رو می‌خواد. حافظه خیلی سریع می‌رسه به صدها گیگابایت و پتابایت. انتقال شبکه و تجمیع توزیع‌شده عملاً غیرممکن می‌شه. سؤال اینه. می‌شه بدون ذخیره کردن تک‌تک شناسه‌ها، کاردینالیتی رو شمرد؟

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Architectural Contrast</div>
<h1 style="font-size:1.45rem">Exact Set vs. HyperLogLog</h1>
<div class="sc-lead">Storage · weekly rollup · multi-dimension slicing · multi-server sync</div>

<table class="w-full mt-3 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#93a6bd; font-weight:700">Question</th>
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#fecaca; font-weight:700">Exact set</th>
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#99f6e4; font-weight:700">HyperLogLog</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s; border-bottom:1px solid rgba(42,63,92,0.6)">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Single article today</td>
      <td style="padding:0.5rem; color:#fecaca">~400 MB for 50M</td>
      <td style="padding:0.5rem; color:#99f6e4">~12 KB</td>
    </tr>
    <tr class="sc-in" style="--d:.15s; border-bottom:1px solid rgba(42,63,92,0.6)">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Weekly rollup</td>
      <td style="padding:0.5rem; color:#fecaca">Re-dedupe all IDs</td>
      <td style="padding:0.5rem; color:#99f6e4">Merge 7 daily sketches</td>
    </tr>
    <tr class="sc-in" style="--d:.25s; border-bottom:1px solid rgba(42,63,92,0.6)">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Multi-dimension slicing</td>
      <td style="padding:0.5rem; color:#fecaca">Massive sets</td>
      <td style="padding:0.5rem; color:#99f6e4">Small sketches</td>
    </tr>
    <tr class="sc-in" style="--d:.35s">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Multi-server sync</td>
      <td style="padding:0.5rem; color:#fecaca">Ship all IDs</td>
      <td style="padding:0.5rem; color:#99f6e4">Ship 12 KB</td>
    </tr>
  </tbody>
</table>

<div class="sc-card mt-3" style="padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#fde68a; font-weight:700">Millions of raw IDs over the wire → vs → a tiny 12 KB sketch</div>
</div>
<!--
<div dir="rtl">

جدول مقایسه رو ردیف‌به‌ردیف مرور کنیم. برای یه مقاله تو یه روز، مجموعه‌ی دقیق با پنجاه میلیون شناسه حدود چهارصد مگابایتِ. <bdi dir="ltr">HyperLogLog</bdi> همون سؤال رو با حدود دوازده کیلوبایت جواب می‌ده.

برای رول‌آپ هفتگی، مجموعه‌ی دقیق باید همه‌ی شناسه‌های روزانه‌ها رو دوباره یکتا کنه. با اسکچ، هفت تا اسکچ روزانه رو ادغام می‌کنید. برای برش کشور و دستگاه، به‌جای مجموعه‌های عظیم، اسکچ‌های کوچیک می‌سازید.

تو همگام‌سازی چندسروره فرق عملیاتی روشنه. یا میلیون‌ها شناسه‌ی خام رو روی شبکه می‌فرستید، یا فقط حدود دوازده کیلوبایت اسکچ. همین فرقِ که تحلیل توزیع‌شده‌ی زنده رو ممکن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Intuition
---

<div class="sc-kicker">Core Intuition</div>
<h1 style="font-size:1.55rem">The Coin Flip Game</h1>
<div class="sc-lead">A friend reports ONLY the longest streak of consecutive heads</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="30" width="260" height="230" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="160" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Observed streak</text>
    <text x="160" y="120" text-anchor="middle" fill="#fde68a" style="font-size:42px" font-weight="800">k</text>
    <text x="160" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">consecutive heads</text>
    <text x="160" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Store one integer</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="310" :y1="145" :x2="390" :y2="145" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="400" y="20" width="490" height="250" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
    <text x="645" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Probability ladder ≈ 2<sup>k</sup> trials</text>
    <g class="sc-in" style="--d:.35s">
      <rect x="430" y="80" width="430" height="48" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="645" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Streak of 2 heads → probably flipped ~4 times</text>
    </g>
    <g class="sc-in" style="--d:.5s">
      <rect x="430" y="145" width="430" height="48" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="645" y="175" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Streak of 20 heads → ~1 in a million</text>
    </g>
    <g class="sc-in" style="--d:.65s">
      <text x="645" y="240" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">→ probably flipped ~1,000,000 times!</text>
    </g>
  </g>
</svg>
<!--
<div dir="rtl">

شهود اصلی رو با یه بازی سکه بسازیم. دوستتون سکه می‌ندازه و فقط بلندترین رگه‌ی شیرهای پشت‌سرهم رو گزارش می‌کنه. نه تعداد کل پرتاب‌ها رو. اگه رگه‌ی دو تا شیر دیده باشه، احتمالاً حدود چهار بار پرتاب کرده. اگه رگه‌ی بیست شیر پشت‌سرهم دیده باشه، احتمالش حدود یک در میلیونه. پس احتمالاً حدود یه میلیون بار پرتاب کرده.

نکته‌ی قشنگ اینه که فقط یه عدد کوچیک، طول بلندترین رگه، تو حافظه نگه داشته می‌شه، و از همون می‌شه مقیاس کل آزمایش‌ها رو تخمین زد. احتمال هندسیِ رگه‌های طولانی دقیقاً با توان‌های دو رشد می‌کنه. هر صفر یا شیر اضافه، تخمین رو تقریباً دو برابر می‌کنه.

همین شهودِ احتمالاتیِ کاردینالیتیه. اسلاید بعد می‌بینیم چطور پرتاب سکه به بیت‌های یه <bdi dir="ltr">Hash Function</bdi> یکنواخت نگاشت می‌شه، و <bdi dir="ltr">Leading Zeros</bdi> نقش همون رگه‌ی شیرها رو بازی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Intuition
---

<div class="sc-kicker">From Coins to Bits</div>
<h1 style="font-size:1.45rem">From Coin Flips to Hashes: Counting Leading Zeros</h1>
<div class="sc-lead">Uniform hash → random-looking bits · each bit ~50% zero or one</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="25" width="860" height="70" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Hash(item) → bit sequence that looks random</text>
    <text x="460" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same item → same hash · duplicates never inflate the streak</text>
  </g>
  <g class="sc-in" style="--d:.25s">
      <rect x="40" y="120" width="270" height="140" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <text x="175" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Starts with 1</text>
      <text x="175" y="190" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:16px">0b1.....</text>
      <text x="175" y="230" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">P = 1/2</text>
  </g>
  <g class="sc-in" style="--d:.4s">
      <rect x="325" y="120" width="270" height="140" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
      <text x="460" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Starts with 01</text>
      <text x="460" y="190" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:16px">0b01....</text>
      <text x="460" y="230" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">P = 1/4</text>
  </g>
  <g class="sc-in" style="--d:.55s">
      <rect x="610" y="120" width="270" height="140" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
      <text x="745" y="155" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">20 leading zeros</text>
      <text x="745" y="190" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:14px">0b000…001</text>
      <text x="745" y="230" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">P ≈ 1/1,000,000</text>
  </g>
</svg>
<!--
<div dir="rtl">

حالا پرتاب سکه رو به هش وصل کنیم. یه <bdi dir="ltr">Hash Function</bdi> یکنواخت هر آیتم رو به یه دنباله‌ی بیت‌مانندِ تصادفی نگاشت می‌کنه. هر بیت تقریباً پنجاه‌پنجاه صفر یا یکه. مثل شیر یا خط.

احتمال اینکه هش با یک شروع بشه یک‌دومِ. احتمال شروع با صفر و بعد یک، یک‌چهارمِ. احتمال شروع با بیست صفر حدود یک در میلیونه. دقیقاً همون نردبان هندسی رگه‌ی شیرها.

طول <bdi dir="ltr">Leading Zeros</bdi> مثل طول رگه‌ی شیر عمل می‌کنه. و چون هش قطعیه، بازدید تکراری همون کاربر همون هش رو می‌ده و رگه‌ی بیشینه رو باد نمی‌کنه. همین ویژگی باعث می‌شه ساختار، کاردینالیتی رو بشمره، نه تعداد کل رخدادها رو.

</div>
-->

---
layout: default
class: sc
section: Registers
---

<div class="sc-kicker">Why One Hash Fails</div>
<h1 style="font-size:1.4rem">The Vulnerability of a Single Hash</h1>
<div class="sc-lead">Lucky outliers explode estimates · coarse power-of-two steps</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Problem 1 · The Lucky Hash</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.95rem; font-weight:700">10 users read an article</div>
    <div class="mt-2" style="color:#fecaca; font-size:0.9rem">1 hash starts with 20 zeros</div>
    <div class="mt-4" style="color:#fde68a; font-size:1.35rem; font-weight:800">Estimate → 1,000,000</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.25s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Problem 2 · Coarse Steps</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.95rem; font-weight:700">Estimates jump in powers of 2</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.9rem">512 → 1024 → 2048 → …</div>
    <div class="mt-4" style="color:#fde68a; font-size:1.1rem; font-weight:800">No fine-grained resolution</div>
  </div>
</div>

<div class="sc-card mt-3" style="padding:0.7rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#93a6bd">One max zero-run is too volatile · multiple independent hashes help but are expensive</div>
</div>
<!--
<div dir="rtl">

چرا یه هشِ تنها کافی نیست؟ دو تا مشکل اصلی داره. اول، هش خوش‌شانس. فقط ده تا کاربر مقاله رو خوندن، ولی یکی از هش‌ها با بیست صفر شروع می‌شه. تخمین یک‌باره می‌پره به حدود یه میلیون. یه پرتابِ پرت همون اول کار، کل برآورد رو خراب می‌کنه.

دوم، دانه‌بندی درشت. تخمین‌ها فقط تو توان‌های دو جابه‌جا می‌شن. پانصدودوازده، هزارو بیست‌وچهار، دوهزارو چهل‌وهشت. بین این پله‌ها وضوح نداریم.

راه‌حل خام اینه که چند تا هش مستقل بگیرید و میانگین بگیرید. ولی محاسبه‌ی چند تا هش برای هر آیتم گرونه. <bdi dir="ltr">HyperLogLog</bdi> بدون هش‌های اضافه، با افراز بیت‌های همون یه هش به هزاران <bdi dir="ltr">Register</bdi> مستقل، این نویز رو خنثی می‌کنه. اسلاید بعد معماری افراز رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Registers
---

<div class="sc-kicker">Architecture</div>
<h1 style="font-size:1.4rem">The Solution: Registers and Hash Partitioning</h1>
<div class="sc-lead">First 14 bits → 16,384 registers · remaining bits → leading zeros · max update</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">64-bit hash</text>
    <!-- prefix p bits -->
    <rect x="80" y="45" width="280" height="56" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2" />
    <text x="220" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">First 14 bits</text>
    <text x="220" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Register index · 2¹⁴ = 16,384</text>
    <!-- remainder -->
    <rect x="380" y="45" width="460" height="56" rx="10" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2" />
    <text x="610" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Remaining bits</text>
    <text x="610" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Count leading zeros</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="220" :y1="110" :x2="220" :y2="150" color="#f4c14a" :width="2" />
    <ScArrow :x1="610" :y1="110" :x2="610" :y2="150" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="60" y="160" width="360" height="120" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="240" y="200" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Select register i</text>
    <text x="240" y="235" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">One of 16,384 slots</text>
  </g>
  <g class="sc-in" style="--d:.45s">
      <rect x="460" y="160" width="400" height="120" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
      <text x="660" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Update rule</text>
      <text x="660" y="235" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:15px" font-weight="700">register[i] = max(register[i], zeros)</text>
  </g>
</svg>
<!--
<div dir="rtl">

راه‌حل <bdi dir="ltr">HyperLogLog</bdi> اینه که هش رو دو بخش کنه. چهارده بیت اول ایندکس رجیستر رو انتخاب می‌کنن. دو به توان چهارده برابر شانزده‌هزار و سیصدوهشتادوچهار <bdi dir="ltr">Register</bdi> مستقل. بیت‌های باقی‌مونده برای شمارش <bdi dir="ltr">Leading Zeros</bdi> استفاده می‌شن.

قانون به‌روزرسانی ساده و قویه. برای رجیستری که انتخاب شده، مقدار جدید برابر بیشینه‌ی مقدار قبلی و تعداد صفرهای دیده‌شده‌ست. یعنی هر رجیستر فقط بلندترین رگه‌ای رو که تا حالا تو سهم خودش دیده نگه می‌داره.

با این افراز، یه هش خوش‌شانس فقط یه رجیستر از هزاران رو باد می‌کنه. بقیه همچنان نماینده‌ی جریان‌های مستقل‌ان. بدون محاسبه‌ی چند تا هش گرون، نویز پرت خنثی می‌شه. اسلاید بعد یه ردپای چهاررجیستری رو قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Registers
---

<div class="sc-kicker">Worked Trace</div>
<h1 style="font-size:1.4rem">Step-by-Step: 4 Registers in Action</h1>
<div class="sc-lead">First 2 bits select register 0–3 · remaining bits count zeros · max wins</div>

<svg viewBox="0 0 920 300" class="sc-svg">
  <!-- registers -->
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Registers [0] [1] [2] [3]</text>
    <rect x="200" y="45" width="70" height="50" rx="8" fill="rgba(42,63,92,0.7)" stroke="#2a3f5c" />
    <text x="235" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:16px" font-weight="800">0</text>
    <rect x="290" y="45" width="70" height="50" rx="8" fill="rgba(42,63,92,0.7)" stroke="#2a3f5c" />
    <text x="325" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:16px" font-weight="800" id="r1">0</text>
    <rect x="380" y="45" width="70" height="50" rx="8" fill="rgba(42,63,92,0.7)" stroke="#2a3f5c" />
    <text x="415" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:16px" font-weight="800">0</text>
    <rect x="470" y="45" width="70" height="50" rx="8" fill="rgba(42,63,92,0.7)" stroke="#2a3f5c" />
    <text x="505" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:16px" font-weight="800">0</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="120" width="840" height="48" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:14px"><tspan font-weight="800" fill="#99f6e4">User A:</tspan> <tspan font-family="monospace">10...</tspan> → Reg 2 · <tspan font-family="monospace">001...</tspan> → 2 zeros → Reg 2 = 2</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="40" y="180" width="840" height="48" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px"><tspan font-weight="800" fill="#fde68a">User B:</tspan> <tspan font-family="monospace">01...</tspan> → Reg 1 · <tspan font-family="monospace">1...</tspan> → 0 zeros → Reg 1 = 0</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="40" y="240" width="840" height="48" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="270" text-anchor="middle" fill="#eaf0f8" style="font-size:14px"><tspan font-weight="800" fill="#bae6fd">User C:</tspan> <tspan font-family="monospace">10...</tspan> → Reg 2 · <tspan font-family="monospace">000001...</tspan> → 5 zeros → Reg 2 = max(2, 5) = 5</text>
  </g>
</svg>
<!--
<div dir="rtl">

با چهار تا رجیستر که با دو بیت اول ایندکس می‌شن، ردپا رو قدم‌به‌قدم ببینید. کاربر <bdi dir="ltr">A</bdi> با پیشوند <bdi dir="ltr">10</bdi> می‌ره به رجیستر دو. بیت‌های بعدی با دو صفر شروع می‌شن، پس رجیستر دو برابر دو می‌شه.

کاربر <bdi dir="ltr">B</bdi> با پیشوند <bdi dir="ltr">01</bdi> می‌ره به رجیستر یک. بیت بعدی یکه، پس صفر پیشرو نداره و رجیستر یک صفر می‌مونه. کاربر <bdi dir="ltr">C</bdi> دوباره به رجیستر دو می‌خوره، ولی این‌بار پنج تا صفر می‌بینه. قانون <bdi dir="ltr">max</bdi> مقدار رو از دو به پنج بالا می‌بره.

بازدید تکراری همون کاربر هش یکسان می‌ده و رجیستر رو عوض نمی‌کنه. بعضی پیاده‌سازی‌ها به‌جای شمارش صفرها، موقعیت اولین بیت یک رو نگه می‌دارن. یعنی صفرها به‌اضافه‌ی یک. ایده‌ی اصلی همون بیشینه‌ی رگه تو هر سطلِ.

</div>
-->

---
layout: default
class: sc
section: Estimate
---

<div class="sc-kicker">Aggregation</div>
<h1 style="font-size:1.45rem">Combining Registers: The Harmonic Mean</h1>
<div class="sc-lead">Arithmetic mean is pulled by extremes · harmonic mean damps outliers</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.9rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Why not arithmetic mean?</div>
    <div class="mt-3" style="color:#d5e0ee; font-size:0.95rem">One extreme register pulls the average too high</div>
    <div class="mt-3" style="color:#fecaca; font-size:0.9rem">Lucky max → inflated cardinality</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.25s; padding:0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Harmonic mean</div>
    <div class="mt-3" style="color:#d5e0ee; font-size:0.95rem">Reciprocal of the average of reciprocals</div>
    <div class="mt-3" style="color:#a7f3d0; font-size:0.9rem">Dampens outlier registers · smooth estimates</div>
  </div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.4s; padding:1rem 1.2rem; text-align:center">
  <div style="font-size:1.25rem; color:#99f6e4; font-weight:800; font-family: 'Fraunces', serif">
    $$ E = \alpha_m \cdot \frac{m^{2}}{\sum_{j=0}^{m-1} 2^{-M[j]}} $$
  </div>
  <div class="mt-2" style="color:#93a6bd; font-size:0.9rem">Scaled by register count $m$ and empirical bias factor $\alpha_m$</div>
</div>
<!--
<div dir="rtl">

حالا که هزاران رجیستر داریم، چطور اون‌ها رو به یه عدد تبدیل کنیم؟ میانگین حسابی خطرناکه. یه رجیسترِ پرت با رگه‌ی خیلی بلند، میانگین رو به بالا می‌کشه و کاردینالیتی رو باد می‌کنه. دقیقاً همون مشکلی که می‌خواستیم ازش فرار کنیم.

<bdi dir="ltr">Harmonic Mean</bdi> میانگینِ معکوسِ معکوس‌هاست. مقدارهای خیلی بزرگ رو به‌شدت جریمه می‌کنه، پس چند تا رجیستر خوش‌شانس نمی‌تونن برآورد کل رو منحرف کنن. تخمین‌ها نرم‌تر و پایدارتر می‌شن.

تو فرمول کلاسیک، این میانگین هارمونیک تو تعداد رجیسترها و یه ضریب اصلاح بایاسِ تجربیِ آلفا ضرب می‌شه. پیام عملی برای مهندس اینه. تجمیع رجیسترها باید پرت‌ها رو خفه کنه، نه تقویت. همین انتخاب، <bdi dir="ltr">HyperLogLog</bdi> رو از پیشینیانش دقیق‌تر کرد.

</div>
-->

---
layout: default
class: sc
section: Sizing
---

<div class="sc-kicker">Error vs Memory</div>
<h1 style="font-size:1.35rem">Accuracy and Memory: $\mathrm{SE} \approx 1.04 / \sqrt{m}$</h1>
<div class="sc-lead">$m = 16{,}384$ → SE ≈ 0.81% · 6 bits/register → ≈ 12 KB</div>

<table class="w-full mt-2 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem; color:#93a6bd">$p$ bits</th>
      <th style="text-align:left; padding:0.4rem; color:#93a6bd">$m$ registers</th>
      <th style="text-align:left; padding:0.4rem; color:#93a6bd">Memory (6-bit)</th>
      <th style="text-align:left; padding:0.4rem; color:#93a6bd">Standard error</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s; border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#eaf0f8">10</td><td style="padding:0.4rem">1,024</td><td style="padding:0.4rem">768 B</td><td style="padding:0.4rem; color:#fecaca">≈ 3.25%</td></tr>
    <tr class="sc-in" style="--d:.12s; border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#eaf0f8">12</td><td style="padding:0.4rem">4,096</td><td style="padding:0.4rem">3 KB</td><td style="padding:0.4rem; color:#fde68a">≈ 1.6%</td></tr>
    <tr class="sc-in" style="--d:.2s; border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#99f6e4; font-weight:800">14</td><td style="padding:0.4rem; color:#99f6e4; font-weight:800">16,384</td><td style="padding:0.4rem; color:#99f6e4; font-weight:800">≈ 12 KB</td><td style="padding:0.4rem; color:#99f6e4; font-weight:800">≈ 0.81%</td></tr>
    <tr class="sc-in" style="--d:.28s"><td style="padding:0.4rem; color:#eaf0f8">16</td><td style="padding:0.4rem">65,536</td><td style="padding:0.4rem">48 KB</td><td style="padding:0.4rem; color:#a7f3d0">≈ 0.41%</td></tr>
  </tbody>
</table>

<div class="sc-card mt-3" style="padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#eaf0f8">$16{,}384 \times 6\ \mathrm{bits} = 98{,}304\ \mathrm{bits} \approx 12\ \mathrm{KB}$ · ranks up to ~64 fit in 6 bits</div>
</div>
<!--
<div dir="rtl">

رابطه‌ی ریاضی دقت و حافظه رو واضح بگیم. خطای استاندارد تقریباً می‌شه یک‌نقطه‌صفرچهار تقسیم بر ریشه‌ی دوم تعداد رجیسترها. با شانزده‌هزار و سیصدوهشتادوچهار رجیستر، خطا حدود صفر ممیز هشتادویک درصده. زیر یک درصد.

هر رجیستر فقط باید عددی تا حدود شصت‌وچهار نگه داره. پس شش بیت کافیه. ضرب کنید. شانزده‌هزار و سیصدوهشتادوچهار ضربدر شش بیت برابر نودوهشت‌هزار و سیصدوچهار بیتِ. حدود دوازده کیلوبایت. همین پیکربندی استاندارد <bdi dir="ltr">Redis</bdi> هست.

جدول مبادله رو ببینید. ده بیت حدود سه درصد خطا تو کمتر از یک کیلوبایت. شانزده بیت حدود صفر ممیز چهار درصد تو چهل‌وهشت کیلوبایت. نصف کردن خطا تقریباً چهار برابر حافظه می‌خواد. حافظه به تعداد آیتم‌ها وابسته نیست. چه هزار تا باشه چه یه میلیارد.

</div>
-->

---
layout: default
class: sc
section: Small Counts
---

<div class="sc-kicker">Low Cardinality</div>
<h1 style="font-size:1.35rem">Small Counts: Linear Counting & HyperLogLog++</h1>
<div class="sc-lead">Too many empty registers break the standard formula · switch strategies</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="260" height="230" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="160" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Empty register problem</text>
    <text x="160" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Small counts</text>
    <text x="160" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Most registers = 0</text>
    <text x="160" y="200" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Standard formula</text>
    <text x="160" y="225" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">loses accuracy</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="310" :y1="145" :x2="380" :y2="145" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="390" y="40" width="230" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="505" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Linear Counting</text>
    <text x="505" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Fraction of zero registers</text>
    <rect x="390" y="160" width="230" height="100" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="505" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">HyperLogLog++</text>
    <text x="505" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Sparse form + bias correction</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="650" y="70" width="240" height="150" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="770" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Dynamic switch</text>
    <text x="770" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Low → Linear / sparse</text>
    <text x="770" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">High → full HLL</text>
  </g>
</svg>
<!--
<div dir="rtl">

وقتی کاردینالیتی کوچیکه، فرمول استاندارد <bdi dir="ltr">HyperLogLog</bdi> ضعیف می‌شه. دلیلش ساده‌ست. بیشتر رجیسترها هنوز صفرن و میانگین هارمونیک روی این حالت خلوت دقیق کار نمی‌کنه.

<bdi dir="ltr">Linear Counting</bdi> از نسبت رجیسترهای خالی تخمین می‌زنه. برای مجموعه‌های کوچیک خیلی مؤثره. <bdi dir="ltr">HyperLogLog++</bdi> گوگل نمایه‌ی خلوت برای مجموعه‌های خیلی کوچیک و اصلاح بایاس تجربی رو اضافه می‌کنه تا دقت تو میانه‌ی بازه هم بهتر بشه.

تو تولید، سیستم‌هایی مثل <bdi dir="ltr">Redis</bdi> اول شکل خلوت رو نگه می‌دارن و وقتی رجیسترها پر شدن سوییچ می‌کنن به فرم متراکم دوازده‌کیلوبایتی. پیام عملی اینه. <bdi dir="ltr">HLL</bdi> خالص برای همه مقیاس‌ها کافی نیست. برای شمارش‌های کوچیک باید استراتژی عوض بشه.

</div>
-->

---
layout: default
class: sc
section: Merging
---

<div class="sc-kicker">Union Property</div>
<h1 style="font-size:1.4rem">Merging Sketches: Lossless Register-Wise Max</h1>
<div class="sc-lead">Same hash + same $m$ · $\mathrm{Reg}_{merged}[i] = \max(\mathrm{Reg}_A[i], \mathrm{Reg}_B[i])$</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="160" y="30" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Sketch A · Monday</text>
    <g v-for="(v,i) in [3,1,5,2,4,0]" :key="'a'+i">
      <rect :x="40 + i*40" y="50" width="34" height="40" rx="5" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
      <text :x="57 + i*40" y="76" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">{{ v }}</text>
    </g>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="160" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Sketch B · Tuesday</text>
    <g v-for="(v,i) in [2,4,1,6,3,2]" :key="'b'+i">
      <rect :x="40 + i*40" y="150" width="34" height="40" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <text :x="57 + i*40" y="176" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">{{ v }}</text>
    </g>
  </g>
  <g class="sc-in" style="--d:.35s">
    <ScArrow :x1="300" :y1="120" :x2="420" :y2="120" color="#34d399" :width="2" flow />
    <text x="360" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">max()</text>
  </g>
  <g class="sc-in" style="--d:.45s">
      <text x="620" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Weekly · merged</text>
      <g v-for="(v,i) in [3,4,5,6,4,2]" :key="'m'+i">
        <rect :x="480 + i*50" y="95" width="42" height="50" rx="6" fill="rgba(52,211,153,0.22)" stroke="#34d399" stroke-width="1.8" />
        <text :x="501 + i*50" y="127" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">{{ v }}</text>
      </g>
      <text x="620" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Exact sketch of the union stream</text>
      <text x="620" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Users on both days dedupe automatically</text>
  </g>
</svg>
<!--
<div dir="rtl">

خاصیت ادغام یکی از قشنگ‌ترین ویژگی‌های <bdi dir="ltr">HyperLogLog</bdi> هست. دو تا اسکچ مستقل رو بدون داده‌ی خام ترکیب می‌کنید. برای هر ایندکس، بیشینه‌ی دو تا رجیستر رو برمی‌دارید. شرطش اینه که تابع هش و تعداد رجیسترها یکسان باشه.

نتیجه دقیقاً همون اسکچیه که اگه هر دو جریان رو از اول روی یه اسکچ پردازش می‌کردید به دست می‌اومد. کاربرهایی که تو هر دو روز اومدن خودکار یکتا می‌شن. چون بیشینه‌ی رگه، تکرار رو دوباره باد نمی‌کنه.

رو اسلاید دوشنبه و سه‌شنبه رو رجیستر‌به‌رجیستر ببینید، و با یه کلیک اسکچ هفتگی رو آشکار کنید. همین عملیات، رول‌آپ زمانی و تجمیع چندسروره رو ممکن می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Merging
---

<div class="sc-kicker">Scale-Out</div>
<h1 style="font-size:1.4rem">Distributed Analytics: Aggregating Across Servers</h1>
<div class="sc-lead">Local 12 KB sketches · central max · milliseconds, not gigabyte shuffles</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="180" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server 1</text>
    <text x="120" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">12 KB HLL</text>
    <rect x="30" y="160" width="180" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server 2</text>
    <text x="120" y="235" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">12 KB HLL</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="250" y="100" width="180" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="340" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server 3</text>
    <text x="340" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">12 KB HLL</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <ScArrow :x1="220" :y1="90" :x2="500" :y2="145" color="#5eead4" :width="2" flow />
    <ScArrow :x1="220" :y1="210" :x2="500" :y2="155" color="#5eead4" :width="2" flow />
    <ScArrow :x1="440" :y1="150" :x2="500" :y2="150" color="#5eead4" :width="2" flow />
    <text x="360" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">ship 12 KB</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="520" y="70" width="360" height="160" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
    <text x="700" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Central aggregator</text>
    <text x="700" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Register-wise maximums</text>
    <text x="700" y="190" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Global unique users · ms</text>
  </g>
</svg>
<!--
<div dir="rtl">

قدرت عملیاتی تو معماری توزیع‌شده اینجاست. سرورهای وب یا ورکرها ترافیک رو مستقل پردازش می‌کنن و هر کدوم یه اسکچ محلی دوازده‌کیلوبایتی نگه می‌دارن. نه گیگابایت شناسه‌ی خام.

تجمیع‌کننده‌ی مرکزی فقط اسکچ‌های کوچیک رو روی شبکه می‌گیره و با بیشینه‌ی رجیستر‌به‌رجیستر، کاربرهای یکتای سراسری رو تو میلی‌ثانیه حساب می‌کنه. به‌جای شافلِ گرونِ شناسه‌ها، دوازده کیلوبایت جابه‌جا می‌کنید.

همین الگو برای لبه‌ی جغرافیایی، شاردهای داده، و پنجره‌های زمانی تکرار می‌شه. <bdi dir="ltr">HyperLogLog</bdi> فقط فشرده نیست. برای مقیاس افقی هم ساخته شده. ادغام ارزون، انتقال کوچیک، پاسخ زنده.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">What It Cannot Do</div>
<h1 style="font-size:1.4rem">Operational Limitations</h1>
<div class="sc-lead">One-way probabilistic lossy compression · identity is gone</div>

<div class="sc-grid-3 mt-4" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:1rem; text-align:center">
    <div style="font-size:2rem; color:#fb7185; font-weight:800">✕</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Membership</div>
    <div class="sc-card-sub mt-2">Cannot answer “Has user X visited?”</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s; padding:1rem; text-align:center">
    <div style="font-size:2rem; color:#fb7185; font-weight:800">✕</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Listing</div>
    <div class="sc-card-sub mt-2">Cannot retrieve or iterate visited IDs</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.34s; padding:1rem; text-align:center">
    <div style="font-size:2rem; color:#fb7185; font-weight:800">✕</div>
    <div class="sc-card-title mt-2" style="font-size:1.05rem">Deletion</div>
    <div class="sc-card-sub mt-2">Registers only record max run · no rollback</div>
  </div>
</div>

<div class="sc-card mt-4" style="padding:0.75rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#fde68a; font-weight:700">HLL answers HOW MANY — never WHO</div>
</div>
<!--
<div dir="rtl">

یه چیزی رو واضح بگم. <bdi dir="ltr">HyperLogLog</bdi> چه چیزهایی رو کنار می‌ذاره. بررسی عضویت نداره. نمی‌تونه بگه آیا کاربر مشخصی دیده شده یا نه. برای اون سؤال به <bdi dir="ltr">Bloom Filter</bdi> یا مجموعه‌ی دقیق نیاز دارید.

فهرست کردن هم ممکن نیست. شناسه‌ها ذخیره نشدن و نمی‌تونید روی بازدیدکننده‌ها پیمایش کنید. حذف هم پشتیبانی نمی‌شه. رجیسترها فقط بیشینه‌ی رگه رو نگه می‌دارن و هویت آیتمی که اون بیشینه رو گذاشته برای همیشه از دست رفته. پس عقب‌گرد معنی نداره.

تو یه جمله. این یه فشرده‌سازی یک‌طرفه‌ی احتمالاتیه، همراه با اتلاف. سؤال «چندتا؟» رو جواب می‌ده، نه «کیست؟» رو. اگه هویت یا ممیزی لازمه، <bdi dir="ltr">HLL</bdi> ابزار اشتباهیه.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Intersection Trap</div>
<h1 style="font-size:1.35rem">Inclusion-Exclusion Pitfall</h1>
<div class="sc-lead">Union via merge is solid · intersection via subtraction is fragile</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="400" height="220" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Union is exact (as a sketch)</text>
    <text x="240" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">$|A \cup B| = \mathrm{HLL}(A \cup B)$</text>
    <text x="240" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">$|A \cap B| = |A| + |B| - |A \cup B|$</text>
    <text x="240" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Inclusion-Exclusion on estimates</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="40" width="400" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="680" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">The danger</text>
    <circle cx="620" cy="160" r="55" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
    <circle cx="740" cy="160" r="55" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
    <text x="680" y="165" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">tiny ∩</text>
    <text x="680" y="235" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">SE noise can exceed |A ∩ B|</text>
  </g>
</svg>
<!--
<div dir="rtl">

اجتماع از نظر اسکچ تمیزه. ادغامِ بیشینه، اسکچِ اجتماع رو می‌ده. ولی تقاطع معمولاً با اصل شمول و عدم‌شمول از روی سه تا تخمین ساخته می‌شه. اندازه‌ی آ به‌اضافه‌ی بی منهای اجتماع.

خطر اینجاست که خطای سه تا تخمین تقریبی با هم جمع می‌شه. اگه دو تا مجموعه‌ی بزرگ اشتراک کوچیکی داشته باشن، واریانس تخمین راحت از خودِ اندازه‌ی تقاطع بزرگ‌تر می‌شه. حتی ممکنه عدد منفی بگیرید، یا عددی که دیگه معنی نداره.

پس از نظر ریاضی تقاطع با <bdi dir="ltr">Inclusion-Exclusion</bdi> ضعیفه. اگه واقعاً به «کاربرهایی که هم آ و هم بی رو دیدن» نیاز دارید، مجموعه‌ی دقیق جداگانه، ساختار دیگه، یا طراحی متفاوت لازمه. نه تفریق خامِ دو تا <bdi dir="ltr">HyperLogLog</bdi>.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Redis</div>
<h1 style="font-size:1.45rem">HyperLogLog in Redis: PF Commands</h1>
<div class="sc-lead">Named after Philippe Flajolet · Reddit counts post view cardinality</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="260" height="210" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="170" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PFADD</text>
    <text x="170" y="130" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:13px">PFADD key user123</text>
    <text x="170" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Add items</text>
    <text x="170" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Record a view / event</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="330" y="40" width="260" height="210" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">PFCOUNT</text>
    <text x="460" y="130" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:13px">PFCOUNT key</text>
    <text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Estimate uniques</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Instant approximate metric</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="620" y="40" width="260" height="210" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="750" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">PFMERGE</text>
    <text x="750" y="125" text-anchor="middle" fill="#eaf0f8" style="font-family:monospace; font-size:12px">PFMERGE dest s1 s2</text>
    <text x="750" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Merge keys</text>
    <text x="750" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Union of sketches</text>
  </g>
</svg>
<!--
<div dir="rtl">

تو <bdi dir="ltr">Redis</bdi>، دستورهای <bdi dir="ltr">HyperLogLog</bdi> با پیشوند <bdi dir="ltr">PF</bdi> میان. به افتخار <bdi dir="ltr">Philippe Flajolet</bdi>، مخترع این خانواده از الگوریتم‌ها. سه تا فرمان اصلی رو نگه دارید.

<bdi dir="ltr">PFADD</bdi> آیتم رو به کلید اضافه می‌کنه. مثلاً ثبت بازدید یه کاربر. <bdi dir="ltr">PFCOUNT</bdi> تخمین تعداد یکتا رو فوری برمی‌گردونه. <bdi dir="ltr">PFMERGE</bdi> چند تا کلید رو به یه اسکچ مقصد ادغام می‌کنه. همون بیشینه‌ی رجیستری که دیدیم.

نمونه‌ی واقعی. <bdi dir="ltr">Reddit</bdi> از <bdi dir="ltr">Redis HLL</bdi> برای شمارش کاردینالیتیِ بازدید پست‌ها استفاده می‌کنه. یعنی متریک «چند نفر یکتا این پست رو دیدن؟» بدون نگه داشتن همه‌ی شناسه‌ها، با حافظه‌ی ثابت و تأخیر کم سرو می‌شه.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Analytics Engines</div>
<h1 style="font-size:1.3rem">BigQuery, Presto / Trino & Elasticsearch</h1>
<div class="sc-lead">Pre-aggregated daily sketches → arbitrary ranges in milliseconds</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.68rem">BigQuery</div>
    <div class="mt-2" style="font-family:monospace; color:#fde68a; font-size:0.9rem">APPROX_COUNT_DISTINCT(user_id)</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.85rem">Warehouse-native approx distinct</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Presto / Trino</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem">Native HyperLogLog sketch types</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.85rem">Merge functions across partitions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.68rem">Elasticsearch</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem">Cardinality aggregation</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.85rem">Built on HyperLogLog++</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.38s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.68rem">Pattern</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.9rem">Store daily sketch blobs in tables</div>
    <div class="mt-2" style="color:#a7f3d0; font-size:0.85rem">Merge into monthly / quarterly reports</div>
  </div>
</div>
<!--
<div dir="rtl">

موتورهای تحلیلی بزرگ همین ایده رو داخل خودشون جا دادن. تو <bdi dir="ltr">BigQuery</bdi> تابع <bdi dir="ltr">APPROX_COUNT_DISTINCT</bdi> روی شناسه‌ی کاربر، تخمین یکتا می‌ده، بدون اسکنِ مجموعه‌ی دقیق غول‌پیکر.

<bdi dir="ltr">Presto</bdi> و <bdi dir="ltr">Trino</bdi> نوع داده‌ی اسکچ <bdi dir="ltr">HyperLogLog</bdi> و توابع ادغام بومی دارن تا پارتیشن‌ها رو ترکیب کنن. <bdi dir="ltr">Elasticsearch</bdi> تجمیع <bdi dir="ltr">Cardinality</bdi> رو روی <bdi dir="ltr">HyperLogLog++</bdi> ساخته.

الگوی سازمانی مهمه. اسکچ‌های روزانه‌ی ازپیش‌تجمیع‌شده رو به‌صورت باینری تو جدول ذخیره کنید. بعد برای هر بازه‌ی دلخواه، ماه یا فصل، اسکچ‌ها رو ادغام می‌کنید و تو میلی‌ثانیه جواب می‌گیرید، بدون اینکه لاگ خام میلیاردی رو دوباره بخونید.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Probabilistic Trifecta</div>
<h1 style="font-size:1.3rem">Bloom Filter vs Count-Min Sketch vs HyperLogLog</h1>
<div class="sc-lead">Three questions · three storage models · three error behaviors</div>

<table class="w-full mt-3 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem; color:#93a6bd"></th>
      <th style="text-align:left; padding:0.4rem; color:#bae6fd">Bloom Filter</th>
      <th style="text-align:left; padding:0.4rem; color:#fde68a">Count-Min Sketch</th>
      <th style="text-align:left; padding:0.4rem; color:#99f6e4">HyperLogLog</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#93a6bd; font-weight:700">Question</td><td style="padding:0.4rem">Membership?</td><td style="padding:0.4rem">Frequency?</td><td style="padding:0.4rem">Cardinality?</td></tr>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#93a6bd; font-weight:700">Storage</td><td style="padding:0.4rem">Bit array</td><td style="padding:0.4rem">2D counter grid</td><td style="padding:0.4rem">6-bit registers</td></tr>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.55)"><td style="padding:0.4rem; color:#93a6bd; font-weight:700">Error</td><td style="padding:0.4rem">False positives</td><td style="padding:0.4rem">Overestimates</td><td style="padding:0.4rem">SE ≈ 1%</td></tr>
    <tr><td style="padding:0.4rem; color:#93a6bd; font-weight:700">Use case</td><td style="padding:0.4rem">Cheap “maybe / no”</td><td style="padding:0.4rem">Heavy hitters</td><td style="padding:0.4rem">Distinct reach</td></tr>
  </tbody>
</table>
<!--
<div dir="rtl">

سه‌گانه‌ی بزرگ ساختارهای احتمالاتی رو کنار هم بذارید تا اشتباه نکنید کدوم رو کجا بذارید. <bdi dir="ltr">Bloom Filter</bdi> عضویت رو جواب می‌ده. آیا این آیتم دیده شده؟ مدل ذخیره‌ش آرایه‌ی بیتِ و خطاش مثبت کاذبه.

<bdi dir="ltr">Count-Min Sketch</bdi> فراوانی رو جواب می‌ده. این آیتم چند بار اومده؟ شبکه‌ی دوبعدی شمارنده داره و هیچ‌وقت کم‌برآورد نمی‌کنه. فقط بیش‌برآورد. <bdi dir="ltr">HyperLogLog</bdi> کاردینالیتی رو جواب می‌ده. تو کل چند تا آیتم یکتا؟ رجیسترهای شش‌بیتی با خطای استاندارد حدود یک درصد.

انتخاب مهندسی رو همیشه با سؤال سیستم شروع کنید، نه با اسم الگوریتم. گاهی هر سه تو یه سامانه‌ی استریم کنار هم زندگی می‌کنن. فیلتر برای عضویت ارزون، اسکچ برای ترند، و <bdi dir="ltr">HLL</bdi> برای پوشش یکتا.

</div>
-->

---
layout: default
class: sc
section: Anti-patterns
---

<div class="sc-kicker">When NOT</div>
<h1 style="font-size:1.45rem">When NOT to Use HyperLogLog</h1>
<div class="sc-lead">Exact money · tiny sets · identity / audit trails</div>

<div class="sc-grid-3 mt-4" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Avoid</div>
    <div class="mt-3" style="color:#fecaca; font-size:1rem; font-weight:800">Billing & payouts</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem">Exact numbers legally or financially required</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Avoid</div>
    <div class="mt-3" style="color:#fecaca; font-size:1rem; font-weight:800">Small unique counts</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem">Fits comfortably in a hash set</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.34s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Avoid</div>
    <div class="mt-3" style="color:#fecaca; font-size:1rem; font-weight:800">Need WHO, not HOW MANY</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem">Audit logs · membership · listing</div>
  </div>
</div>

<div class="sc-card mt-4" style="padding:0.7rem 1rem; text-align:center">
  <div style="font-size:0.95rem; color:#fde68a; font-weight:700">Use HLL for dashboards and reach — not for ledgers</div>
</div>
<!--
<div dir="rtl">

ضدالگوها رو واضح بگیم. اگه عدد از نظر قانونی یا مالی باید دقیق باشه، صورتحساب، پرداخت، پاداش تبلیغات، <bdi dir="ltr">HyperLogLog</bdi> رو کنار بذارید. یک درصد خطا تو دفترکل قابل قبول نیست.

اگه تعداد یکتاها کوچیکه و راحت تو یه <bdi dir="ltr">Hash Set</bdi> جا می‌شه، پیچیدگی احتمالی ارزشش رو نداره. مجموعه‌ی دقیق ساده‌تره و خطا نداره.

و اگه باید بدونید چه کسایی اومدن، نه فقط چند نفر، ممیزی، فهرست، عضویت، <bdi dir="ltr">HLL</bdi> ابزار اشتباهیه چون هویت رو دور می‌ریزه. الگوی رایج تولید اینه. اسکچ برای داشبورد زنده، و یه جاب دقیق دسته‌ای روی لاگ خام برای عددهایی که پول جابه‌جا می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Software Shape</div>
<h1 style="font-size:1.35rem">Hash, Register Selection, Harmonic Reduction</h1>
<div class="sc-lead">Conceptual pipeline · no fabricated library bodies</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="70" width="150" height="150" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="95" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Hash</text>
    <text x="95" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">32 / 64-bit</text>
    <text x="95" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">FNV-1a · Murmur3</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="180" :y1="145" :x2="230" :y2="145" color="#3a4d68" :width="2" flow />
    <rect x="240" y="70" width="160" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="320" y="125" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Mask</text>
    <text x="320" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">$p$ index bits</text>
    <text x="320" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">+ leading zeros</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="410" :y1="145" :x2="460" :y2="145" color="#3a4d68" :width="2" flow />
    <rect x="470" y="70" width="160" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="550" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Registers</text>
    <text x="550" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">max update</text>
    <text x="550" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">6-bit slots</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <ScArrow :x1="640" :y1="145" :x2="690" :y2="145" color="#3a4d68" :width="2" flow />
    <rect x="700" y="70" width="190" height="150" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="795" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Reduce</text>
    <text x="795" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Harmonic mean</text>
    <text x="795" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">+$\alpha_m$ scaling</text>
  </g>
</svg>
<!--
<div dir="rtl">

معماری نرم‌افزاری رو بدون اختراع بدنه‌ی کد خام جمع کنیم. ورودی رشته یا شناسه‌ست. یه هش یکنواخت سی‌ودو یا شصت‌وچهار بیتی، مثل <bdi dir="ltr">FNV-1a</bdi> یا <bdi dir="ltr">Murmur3</bdi>، اون رو به عدد تبدیل می‌کنه.

بعد با ماسک کردن، پیشوندِ <bdi dir="ltr">p</bdi> بیت برای ایندکس رجیستر جدا می‌شه و روی باقی‌مونده، صفرهای پیشرو شمرده می‌شه. آرایه‌ی رجیستر با قانون بیشینه به‌روز می‌شه.

موقع خوندن، کاهشِ هارمونیک با مقیاس آلفا تخمین نهایی رو می‌سازه. بدنه‌های کد منبع تو فصل به‌صورت <bdi dir="ltr">placeholder</bdi> اومدن. ما الگوریتم و ساختار رو درس می‌دیم، نه کتابخانه‌ی جعلی. همین خط لوله تو ردیس و موتورهای تحلیلی تکرار می‌شه.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.4rem">Summary: Cardinality Estimation at Scale</h1>
<div class="sc-lead">Hashes · registers · harmonic mean · lossless merge · ~12 KB</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.9rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Intuition</div>
    <div class="sc-card-sub mt-2">Hashes + leading-zero streaks emulate geometric coin flips</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.7rem 0.9rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Stability</div>
    <div class="sc-card-sub mt-2">16,384 registers neutralize single-hash outliers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.7rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Estimate</div>
    <div class="sc-card-sub mt-2">Harmonic mean → smooth, outlier-resistant scaling</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.7rem 0.9rem">
    <div class="sc-chip" style="font-size:0.68rem">Systems</div>
    <div class="sc-card-sub mt-2">Lossless merging enables distributed analytics in ~12 KB</div>
  </div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.4s">
    <rect x="30" y="25" width="180" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Events</text>
    <ScArrow :x1="220" :y1="60" :x2="280" :y2="60" color="#3a4d68" :width="2" flow />
    <rect x="290" y="25" width="180" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="380" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Registers</text>
    <ScArrow :x1="480" :y1="60" :x2="540" :y2="60" color="#3a4d68" :width="2" flow />
    <rect x="550" y="25" width="180" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="640" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Merge / estimate</text>
    <ScArrow :x1="740" :y1="60" :x2="800" :y2="60" color="#3a4d68" :width="2" flow />
    <rect x="810" y="25" width="90" height="70" rx="10" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
    <text x="855" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">UI</text>
  </g>
</svg>
<!--
<div dir="rtl">

جمع کنیم. هش و رگه‌ی صفرهای پیشرو، همون ریاضیات پرتاب سکه رو تو مقیاس داده دوباره می‌سازن. شانزده‌هزار و سیصدوهشتادوچهار رجیستر داده رو افراز می‌کنن تا یه هش پرت کل تخمین رو خراب نکنه.

میانگین هارمونیک مقیاس پایدار و مقاوم به پرت می‌سازه. و ادغام بدون اتلاف با بیشینه‌ی رجیستری، تحلیل توزیع‌شده‌ی زنده رو با حدود دوازده کیلوبایت ممکن می‌کنه.

مسیر رو از اول تا آخر مرور کنید. رویدادها وارد می‌شن، رجیسترها به‌روز می‌شن، اسکچ‌ها ادغام و تخمین می‌شن، و داشبورد متریک یکتا رو نشون می‌ده. بدون پتابایت مجموعه‌ی دقیق. اسلاید آخر یه سؤال برای بحث می‌ذاریم.

</div>
-->

---
layout: default
class: sc
section: Outro
---

<div class="flex flex-col items-center justify-center h-full text-center" style="padding-bottom:2rem">
  <div class="sc-kicker">Final Thought</div>
  <h1 style="font-size:1.85rem; max-width:42rem; line-height:1.15" class="mt-3">HyperLogLog: The quiet hero of real-time analytics</h1>
  <div class="sc-card mt-6" style="padding:1.1rem 1.4rem; max-width:40rem">
    <div style="font-size:1.05rem; color:#eaf0f8; font-weight:700; line-height:1.45">
      Where could your system replace multi-gigabyte distinct sets with a 12 KB HyperLogLog sketch?
    </div>
  </div>
  <div class="mt-6 flex gap-3 flex-wrap justify-center">
    <span class="sc-chip teal" style="font-size:0.72rem">~12 KB</span>
    <span class="sc-chip gold" style="font-size:0.72rem">SE ≈ 0.81%</span>
    <span class="sc-chip good" style="font-size:0.72rem">Merge by max</span>
  </div>
</div>
<!--
<div dir="rtl">

یه جمع‌بندی خودمونی. ساختارهای احتمالاتی مسائل مقیاس غیرممکن رو به عملیات ساده تبدیل می‌کنن. <bdi dir="ltr">HyperLogLog</bdi> همون چیزیه که داشبوردهای تحلیلی زنده، آروم و بی‌سر و صدا، بهش تکیه می‌کنن. دوازده کیلوبایت حافظه، خطای زیر یک درصد، و ادغامی که خوشه‌ها رو ارزون یکی می‌کنه.

این سؤال رو از خودتون بپرسید و یه لحظه مکث کنید. تو سیستم فعلی‌تون کجا می‌تونید مجموعه‌های چندگیگابایتیِ یکتا رو با یه اسکچ دوازده‌کیلوبایتی عوض کنید؟ بازدید یکتا، جست‌وجوهای متمایز، پوشش کمپین، یا متریک محصول؟

ممنون که همراه بودید. اگه این جلسه به دردتون خورد، تو کامنت‌ها همون سناریویی رو بنویسید که دوست دارید با <bdi dir="ltr">HyperLogLog</bdi> ساده‌ش کنید. و جلسه‌ی بعد رو از دست ندید.

</div>
-->