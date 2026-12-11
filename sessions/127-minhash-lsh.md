---
theme: default
title: MinHash & Locality-Sensitive Hashing
info: |
  MinHash & Locality-Sensitive Hashing — System Design Fundamentals, Session 127.
  A Persian-narrated educational video on near-duplicate detection at billions scale:
  Jaccard similarity, n-word shingles, MinHash signatures, banding LSH, the S-curve,
  tuning bands vs rows, end-to-end pipeline, TypeScript implementations, AltaVista
  and LLM training dedup, limitations, and when not to use MinHash.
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
  ogTitle: MinHash & Locality-Sensitive Hashing
  ogDescription: Near-duplicate detection at billions scale
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Fundamentals · Session 127</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Probabilistic Algorithms</div>
<h1 style="font-size: 2.15rem; line-height: 1.08">MinHash &amp; Locality-Sensitive<br><span style="color:#f4c14a">Hashing</span></h1>
<div class="mt-4 text-lg muted leading-snug">Near-Duplicate Detection at Billions Scale</div>
<div class="mt-3 text-sm" style="color:#93a6bd; line-height:1.45; max-width:28rem">
Estimating Jaccard similarity and eliminating $O(n^2)$ comparisons using compact signatures and band bucketing
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="160" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="100" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Documents</text>
    <text x="100" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">10k+ shingles</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="190" :y1="85" :x2="240" :y2="85" color="#3a4d68" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="250" y="40" width="170" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="335" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">MinHash</text>
    <text x="335" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:11px">100-int signature</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="335" :y1="140" :x2="335" :y2="180" color="#3a4d68" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="120" y="190" width="280" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="260" y="228" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">LSH Banding</text>
    <text x="260" y="252" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Candidate pairs only · break O(n²)</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و بیست‌وهفتم از مجموعه‌ی <bdi dir="ltr">System Design Fundamentals</bdi>. موضوع این ویدیو <bdi dir="ltr">MinHash</bdi> و <bdi dir="ltr">Locality-Sensitive Hashing</bdi>، یا همون <bdi dir="ltr">LSH</bdi>، هست.

مقایسه‌ی دو تا سند به‌تنهایی ساده‌ست. ولی پیدا کردن تقریباً تکراری‌ها بین میلیاردها صفحه‌ی وب، یا مجموعه‌های آموزشی مدل‌های زبانی، با روش خام هزاران سال طول می‌کشه. تو حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم چطور <bdi dir="ltr">MinHash</bdi> شباهت رو با امضای فشرده تخمین می‌زنه، و چطور <bdi dir="ltr">LSH</bdi> با بندبندی، انفجار $O(n^2)$ رو می‌شکنه.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Core Problem</div>
<h1 style="font-size:1.4rem">Detecting Near-Duplicates in Billions of Documents</h1>
<div class="sc-lead">Same content · different packaging · cryptographic hashes give zero signal</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem">News syndication</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700; line-height:1.35">Same article republished across dozens of domains</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.8rem">Altered headers / footers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem">E-commerce</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700; line-height:1.35">Same product page · different URLs</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.8rem">Tracking query parameters</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.65rem">Scraped blogs</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700; line-height:1.35">Near-identical posts with minor word edits</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.8rem">95%+ overlap · still “different”</div>
  </div>
</div>

<div v-click class="sc-card bad mt-3 sc-in" style="--d:.08s; padding:0.75rem 1rem">
  <div style="font-size:0.95rem; color:#fecaca; font-weight:700">SHA-256 / MD5 avalanche</div>
  <div class="mt-1" style="color:#d5e0ee; font-size:0.88rem">One-byte edit → entirely different hash · zero similarity signal for a 95% match</div>
</div>

<!--
<div dir="rtl" lang="fa">

چرا این مسئله سخته؟ تو وب واقعی، یه خبر ممکنه با هدر و فوتر متفاوت تو ده‌ها دامنه بازنشر بشه. صفحه‌ی محصول یکسان با پارامترهای رهگیری تو <bdi dir="ltr">URL</bdi>های مختلف ظاهر می‌شه. پست‌های وبلاگ اسکرپ‌شده فقط چند کلمه جابه‌جا دارن، ولی نوده‌وپنج درصد محتوا یکیه.

هش‌های رمزنگاری مثل <bdi dir="ltr">SHA-256</bdi> و <bdi dir="ltr">MD5</bdi> این‌جا به درد نمی‌خورن. اثر بهمن یعنی تغییر یه بایت، کل هش رو عوض می‌کنه. سند نوده‌ونه درصد یکسان، از نظر هش اصلاً بی‌ربط دیده می‌شه. ما به یه متریک نیاز داریم که ویرایش‌های کوچیک رو تحمل کنه و شباهت رو به‌صورت پیوسته گزارش بده. نه فقط صفر یا یک.

</div>
-->

---
layout: default
class: sc
section: Jaccard
---

<div class="sc-kicker">Similarity Metric</div>
<h1 style="font-size:1.45rem">Measuring Overlap: Jaccard Similarity</h1>
<div class="sc-lead">Shared items over the total unique pool · a clean scalar in $[0, 1]$</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem; text-align:center">
    <div style="font-size:1.55rem; color:#99f6e4; font-weight:800; font-family:serif">$J(A, B) = \dfrac{|A \cap B|}{|A \cup B|}$</div>
    <div class="mt-3" style="color:#93a6bd; font-size:0.85rem">$0.0$ = disjoint · $1.0$ = identical</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.9rem">
    <div style="color:#fde68a; font-size:0.85rem; font-weight:800">Concrete example</div>
    <div class="mt-2 font-mono" style="color:#eaf0f8; font-size:0.78rem; line-height:1.55">
      A = {cat, dog, fish, bird}<br/>
      B = {cat, dog, fish, lion}<br/>
      ∩ = {cat, dog, fish} → 3<br/>
      ∪ = {cat, dog, fish, bird, lion} → 5
    </div>
    <div class="mt-2" style="color:#99f6e4; font-size:1.15rem; font-weight:800">$J = 3/5 = 0.6$</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.35s">
    <circle cx="360" cy="55" r="42" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
    <circle cx="420" cy="55" r="42" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
    <text x="330" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">A</text>
    <text x="450" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">B</text>
    <text x="390" y="60" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" font-weight="800">3</text>
    <text x="560" y="50" fill="#93a6bd" style="font-size:13px">Intersection / Union = overlap ratio</text>
    <text x="560" y="72" fill="#93a6bd" style="font-size:12px">Venn view of shared vs total unique items</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">Jaccard Similarity</bdi> نسبت هم‌پوشانی مجموعه‌هاست. اندازه‌ی اشتراک تقسیم بر اندازه‌ی اجتماع. رو اسلاید مثال حیوانات رو ببینید. سه عضو مشترک، پنج عضو یکتا تو اجتماع، پس شباهت صفر ممیز شش.

اگه دو تا مجموعه هیچ اشتراکی نداشته باشن صفر می‌گیرید. اگه دقیقاً یکی باشن یک. این اسکالر تمیز بین صفر و یک، دقیقاً همون چیزیه که برای تشخیص تقریباً تکراری‌ها لازم داریم. قدم بعدی اینه که متنِ ترتیبی رو به مجموعه تبدیل کنیم.

</div>
-->

---
layout: default
class: sc
section: Shingles
---

<div class="sc-kicker">Document → Set</div>
<h1 style="font-size:1.4rem">Turning Documents into Sets: N-Word Shingles</h1>
<div class="sc-lead">Sliding windows preserve local word order · minor edits corrupt only adjacent shingles</div>

<div class="sc-card mt-2" style="padding:0.7rem 1rem; text-align:center">
  <div class="font-mono" style="color:#bae6fd; font-size:0.95rem">"the quick brown fox jumps" · $k = 3$</div>
</div>

<div class="sc-grid-3 mt-3" style="gap:0.6rem">
  <div class="sc-card good sc-in" style="--d:.1s; padding:0.9rem; text-align:center">
    <div class="sc-chip good" style="font-size:0.65rem">Shingle 1</div>
    <div class="mt-3 font-mono" style="color:#a7f3d0; font-size:0.9rem; font-weight:700">"the quick brown"</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.9rem; text-align:center">
    <div class="sc-chip good" style="font-size:0.65rem">Shingle 2</div>
    <div class="mt-3 font-mono" style="color:#a7f3d0; font-size:0.9rem; font-weight:700">"quick brown fox"</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.3s; padding:0.9rem; text-align:center">
    <div class="sc-chip good" style="font-size:0.65rem">Shingle 3</div>
    <div class="mt-3 font-mono" style="color:#a7f3d0; font-size:0.9rem; font-weight:700">"brown fox jumps"</div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; padding:0.7rem 1rem">
  <div style="color:#fde68a; font-size:0.9rem; font-weight:700">Property</div>
  <div class="mt-1" style="color:#d5e0ee; font-size:0.85rem">Single-word edits only touch nearby shingles · vast majority stay intact → Jaccard stays high</div>
</div>

<!--
<div dir="rtl" lang="fa">

سند متنی دنباله‌ی مرتب کلماتِ، نه مجموعه. <bdi dir="ltr">Shingling</bdi>، یعنی <bdi dir="ltr">n-gram</bdi>های کلمه‌ای، دنباله رو به مجموعه‌ی ریاضی تبدیل می‌کنه و هم‌زمان ترتیب محلی عبارت‌ها رو حفظ می‌کنه.

با پنجره‌ی سه‌کلمه‌ای، جمله‌ی «the quick brown fox jumps» سه تا شینگل می‌سازه. اگه یه کلمه عوض بشه، فقط شینگل‌های مجاور خراب می‌شن. بقیه دست‌نخورده می‌مونن. پس شباهت جکارد بالا می‌مونه و ویرایش‌های جزئی سیستم رو گمراه نمی‌کنن. حالا مقیاس رو وارد معادله کنیم.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scale Barriers</div>
<h1 style="font-size:1.4rem">The Dual Bottlenecks of Scale</h1>
<div class="sc-lead">Large set comparisons · quadratic pair explosion</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Bottleneck 1</div>
    <div class="mt-3" style="color:#fecaca; font-size:1.05rem; font-weight:800">Large set comparisons</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem; line-height:1.4">One article → thousands of shingles. Direct set intersection is memory- and CPU-heavy.</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Bottleneck 2</div>
    <div class="mt-3" style="color:#fecaca; font-size:1.05rem; font-weight:800">Quadratic pair explosion</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem; line-height:1.4">1 billion documents:</div>
    <div class="mt-2" style="color:#fde68a; font-size:0.95rem; font-weight:800">$\dfrac{n(n-1)}{2} \approx 500$ quadrillion pairs</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">$5 \times 10^{17}$ · even at $1\,\mu s$/pair → thousands of years</div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; padding:0.7rem 1rem; text-align:center">
  <div style="color:#99f6e4; font-size:0.92rem; font-weight:700">Need two breakthroughs: ultra-fast single comparisons · skip unrelated pairs entirely</div>
</div>

<!--
<div dir="rtl" lang="fa">

حتی اگه شینگل داشته باشیم، دو تا گلوگاه می‌مونن که با روش خام ازشون رد نمی‌شید. اول، مقایسه‌ی مجموعه‌های بزرگ. یه مقاله‌ی معمولی هزاران شینگل می‌سازه. اشتراک و اجتماع مستقیم، هم حافظه می‌خوره هم پردازنده.

دوم، انفجار زوج‌ها. یه میلیارد سند تقریباً پانصد کوآدریلیون زوج می‌سازه. حدود پنج ضربدر ده به توان هفده. حتی اگه هر زوج یه میکروثانیه طول بکشه، هزاران سال زمان می‌بره. پس به دو تا دستاورد جدا نیاز داریم. مقایسه‌ی تکی خیلی سریع، و راهی که اصلاً زوج‌های بی‌ربط رو مقایسه نکنیم. <bdi dir="ltr">MinHash</bdi> اولی رو حل می‌کنه. <bdi dir="ltr">LSH</bdi> دومی رو.

</div>
-->

---
layout: default
class: sc
section: MinHash
---

<div class="sc-kicker">Signature Idea</div>
<h1 style="font-size:1.4rem">What Is MinHash? The Signature Concept</h1>
<div class="sc-lead">Fixed-size vector · coordinate collisions estimate Jaccard</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="40" width="200" height="180" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="120" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Document</text>
    <text x="120" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">10,000+ shingles</text>
    <text x="120" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">tweet or 100-page paper</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="235" :y1="130" :x2="300" :y2="130" color="#5eead4" :width="2" flow />
    <text x="268" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">MinHash</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="310" y="40" width="220" height="180" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="420" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Signature</text>
    <text x="420" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">100 integers</text>
    <text x="420" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fixed size · always</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="545" :y1="130" :x2="610" :y2="130" color="#f4c14a" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="620" y="40" width="280" height="180" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="760" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Estimate</text>
    <text x="760" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">$\widehat{J} = \dfrac{\text{matches}}{k}$</text>
    <text x="760" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">matching positions / length</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">MinHash</bdi> یه تکنیک کاهش بُعدِ. مهم نیست سند پنجاه‌کلمه‌ای باشه یا صدصفحه‌ای. مجموعه‌ی شینگل‌ها به یه بردار ثابت از عددها فشرده می‌شه، مثلاً صد تا عدد صحیح.

شباهت تخمینی می‌شه نسبت موقعیت‌هایی از امضا که بین دو سند یکی‌ان، تقسیم بر طول کل امضا. برخورد مختصات‌ها همون تخمین جکاردِه. اسلاید بعد مکانیزم «حداقل مقدار هش» رو با مثال عددی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: MinHash
---

<div class="sc-kicker">Mechanism</div>
<h1 style="font-size:1.35rem">The Mechanism: Minimum Hash Value</h1>
<div class="sc-lead">Hash every element · keep only the minimum · match or mismatch</div>

<table class="w-full mt-2 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Item</th>
      <th style="text-align:center; padding:0.4rem 0.5rem; color:#93a6bd">In A?</th>
      <th style="text-align:center; padding:0.4rem 0.5rem; color:#93a6bd">In B?</th>
      <th style="text-align:center; padding:0.4rem 0.5rem; color:#99f6e4">$h_1$</th>
      <th style="text-align:center; padding:0.4rem 0.5rem; color:#fde68a">$h_2$</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.4rem 0.5rem; color:#eaf0f8; font-weight:600">cat</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">42</td>
      <td style="padding:0.4rem; text-align:center; color:#fde68a; font-weight:800">3</td>
    </tr>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.4rem 0.5rem; color:#eaf0f8; font-weight:600">dog</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">17</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">51</td>
    </tr>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.4rem 0.5rem; color:#eaf0f8; font-weight:600">fish</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">28</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">19</td>
    </tr>
    <tr style="border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.4rem 0.5rem; color:#eaf0f8; font-weight:600">bird</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#fecaca">—</td>
      <td style="padding:0.4rem; text-align:center; color:#99f6e4; font-weight:800">5</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">64</td>
    </tr>
    <tr>
      <td style="padding:0.4rem 0.5rem; color:#eaf0f8; font-weight:600">lion</td>
      <td style="padding:0.4rem; text-align:center; color:#fecaca">—</td>
      <td style="padding:0.4rem; text-align:center; color:#a7f3d0">✓</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">33</td>
      <td style="padding:0.4rem; text-align:center; color:#eaf0f8">47</td>
    </tr>
  </tbody>
</table>

<div class="sc-grid-2 mt-3" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.15s; padding:0.65rem 0.85rem">
    <div style="color:#fecaca; font-size:0.85rem; font-weight:700">$h_1$: min(A)=5 (bird) · min(B)=17 (dog)</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">$5 \neq 17$ → no match</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.25s; padding:0.65rem 0.85rem">
    <div style="color:#a7f3d0; font-size:0.85rem; font-weight:700">$h_2$: min(A)=3 (cat) · min(B)=3 (cat)</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">$3 = 3$ → match</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جدول رو قدم‌به‌قدم مرور کنیم. برای هر تابع هش، روی همه‌ی اعضای مجموعه هش می‌گیریم و فقط کمینه رو نگه می‌داریم.

با $h_1$، کمینه‌ی <bdi dir="ltr">A</bdi> روی <bdi dir="ltr">bird</bdi> برابر پنجه، کمینه‌ی <bdi dir="ltr">B</bdi> روی <bdi dir="ltr">dog</bdi> برابر هفده. پس تطابق نیست. با $h_2$ هر دو مجموعه روی <bdi dir="ltr">cat</bdi> به سه می‌رسن. تطابق داریم. همین صفر و یکِ ساده، هسته‌ی آماری <bdi dir="ltr">MinHash</bdi> هست. اسلاید بعد نشون می‌ده چرا احتمال تطابق دقیقاً برابر جکاردِه.

</div>
-->

---
layout: default
class: sc
section: MinHash
---

<div class="sc-kicker">Why It Works</div>
<h1 style="font-size:1.35rem">Mathematical Proof &amp; Intuition: Why the Minimum Works</h1>
<div class="sc-lead">Uniform hash ≈ random permutation over the union</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.9rem">
    <div style="color:#bae6fd; font-size:0.88rem; font-weight:800">Union has 5 unique items</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.85rem; line-height:1.45">A good uniform hash is equally likely to assign the smallest value to any of the 5 items.</div>
    <div class="mt-3" style="color:#fde68a; font-size:0.85rem; font-weight:700">Min lands in $A \cap B$ with probability $\dfrac{|A \cap B|}{|A \cup B|}$</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.9rem">
    <div style="color:#a7f3d0; font-size:0.88rem; font-weight:800">If min ∈ intersection</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.85rem; line-height:1.45">Both sets select the same item (cat / dog / fish) → signature positions match.</div>
    <div class="mt-3" style="color:#99f6e4; font-size:1.05rem; font-weight:800; text-align:center">$P(h_{\min}(A) = h_{\min}(B)) = J(A, B)$</div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; padding:0.7rem 1rem; text-align:center">
  <div style="color:#eaf0f8; font-size:0.9rem; font-weight:700">Core theorem: collision probability of minima <span style="color:#f4c14a">equals</span> Jaccard similarity</div>
</div>

<!--
<div dir="rtl" lang="fa">

نکته‌ی قشنگ ریاضی <bdi dir="ltr">MinHash</bdi> اینجاست. تو اجتماع پنج عضو یکتا داریم. یه هش یکنواخت مثل جایگشت تصادفی روی اجتماع عمل می‌کنه. هر عضو شانس برابر داره که کمترین مقدار رو بگیره.

احتمال اینکه اون کمینه داخل اشتراک باشه، دقیقاً اندازه‌ی اشتراک روی اندازه‌ی اجتماعِ. یعنی همون جکارد. اگه کمینه روی <bdi dir="ltr">cat</bdi> یا <bdi dir="ltr">dog</bdi> یا <bdi dir="ltr">fish</bdi> بیفته، هر دو مجموعه همون عنصر رو انتخاب می‌کنن و تطابق می‌شه. قضیه‌ی اصلی اینه. احتمال برابر بودن کمینه‌ها مساوی $J(A,B)$ هست.

</div>
-->

---
layout: default
class: sc
section: MinHash
---

<div class="sc-kicker">From Coin Flip to Estimate</div>
<h1 style="font-size:1.35rem">Building the MinHash Signature ($k$ Hash Functions)</h1>
<div class="sc-lead">One hash = coin flip · many hashes = empirical sample · error $\propto 1/\sqrt{k}$</div>

<div class="sc-card mt-2" style="padding:0.75rem 1rem; text-align:center">
  <div style="color:#99f6e4; font-size:1rem; font-weight:800">$\mathrm{Sig}(D) = [h_{1,\min}(D),\, h_{2,\min}(D),\, \dots,\, h_{k,\min}(D)]$</div>
</div>

<div class="sc-grid-3 mt-3" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.8rem; text-align:center">
    <div class="sc-chip teal" style="font-size:0.65rem">Example</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.88rem">60 / 100 positions match</div>
    <div class="mt-2" style="color:#99f6e4; font-size:1.2rem; font-weight:800">$\widehat{J} = 0.60$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.8rem; text-align:center">
    <div class="sc-chip gold" style="font-size:0.65rem">Error</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.88rem">Std. error $\approx O(1/\sqrt{k})$</div>
    <div class="mt-2" style="color:#fde68a; font-size:1rem; font-weight:800">100 hashes ≈ 5%</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.8rem; text-align:center">
    <div class="sc-chip" style="font-size:0.65rem">Trade-off</div>
    <div class="mt-3" style="color:#eaf0f8; font-size:0.88rem">Halve the error</div>
    <div class="mt-2" style="color:#bae6fd; font-size:1rem; font-weight:800">Needs $4\times$ hashes</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یه تابع هش فقط یه پرتاب سکه‌ست. تطابق یا عدم تطابق. با $k$ تابع مستقل، یه نمونه‌ی تجربی می‌سازیم. اگه از صد موقعیت شصت تا یکی باشن، تخمین جکارد صفر ممیز شصتِ.

خطای استاندارد تقریباً یک روی جذر $k$ هست. صد هش حدود پنج درصد خطا می‌ده. برای نصف کردن خطا باید چهار برابر هش داشته باشید. یعنی چهارصد تا. این همون بده‌بستان مهندسی بین اندازه‌ی امضا و دقته.

</div>
-->

---
layout: default
class: sc
section: MinHash
---

<div class="sc-kicker">Storage Economics</div>
<h1 style="font-size:1.35rem">Signature Economics: Compact &amp; Fixed-Size Storage</h1>
<div class="sc-lead">Bottleneck 1 solved · comparisons become $O(k)$ integer scans</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:0.95rem">
    <div class="sc-chip good" style="font-size:0.65rem">Footprint</div>
    <div class="mt-3" style="color:#a7f3d0; font-size:1.35rem; font-weight:800">400 bytes / doc</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem">100 hash values × 4 bytes (32-bit int)</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.82rem">Shingles discarded after signature · raw text not needed for comparison</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.2s; padding:0.95rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Complexity</div>
    <div class="mt-3" style="color:#99f6e4; font-size:1.05rem; font-weight:800">$O(|A|+|B|) \rightarrow O(k)$</div>
    <div class="mt-2" style="color:#d5e0ee; font-size:0.88rem">Set intersection → flat array equality scan</div>
    <div class="mt-2" style="color:#93a6bd; font-size:0.82rem">Sub-microsecond integer comparisons between signatures</div>
  </div>
</div>

<div v-click class="sc-card mt-3 sc-in" style="--d:.08s; padding:0.7rem 1rem; text-align:center">
  <div style="color:#fde68a; font-size:0.92rem; font-weight:700">Bottleneck 1 fixed · but what about 500 quadrillion pairs?</div>
</div>

<!--
<div dir="rtl" lang="fa">

گلوگاه اول حل شد. متن و شینگل‌هایی که ممکنه مگابایت باشن، به چهارصد بایت فشرده می‌شن. صد تا عدد سی‌ودو بیتی. بعد از ساخت امضا، شینگل‌ها رو دور می‌ریزیم. برای مقایسه دیگه به متن خام نیاز نیست.

پیچیدگی از اشتراک مجموعه می‌رسه به اسکن تساوی آرایه‌ای با $O(k)$ مقایسه‌ی صحیح. زیر میکروثانیه. ولی پانصد کوآدریلیون زوج هنوز سر جاشه. مقایسه‌ی سریع کافی نیست. باید از مقایسه‌ی اکثر زوج‌ها کلاً اجتناب کنیم. این‌جا <bdi dir="ltr">LSH</bdi> وارد می‌شه.

</div>
-->

---
layout: default
class: sc
section: LSH
---

<div class="sc-kicker">Still Quadratic</div>
<h1 style="font-size:1.35rem">The Quadratic Bottleneck: Why Signatures Aren't Enough</h1>
<div class="sc-lead">Fast comparisons do not cancel $5 \times 10^{17}$ pairs</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="220" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="230" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Brute-force signatures</text>
    <text x="230" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">1B docs × 400-byte signatures</text>
    <text x="230" y="155" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">$5 \times 10^{17}$ comparisons</text>
    <text x="230" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Still thousands of years</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="500" y="30" width="380" height="220" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="690" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Reality check</text>
    <text x="690" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">99.999% of web pairs unrelated</text>
    <text x="690" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cooking recipe vs sports scores</text>
    <text x="690" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Index similar items into buckets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حتی با امضاهای چهارصدبایتی، یه میلیارد سند هنوز پنج ضربدر ده به توان هفده مقایسه می‌خواد. نکته‌ی کلیدی اینه که نوده‌ونه ممیز نوده‌ونه درصد زوج‌های صفحات وب اصلاً به هم ربطی ندارن. دستور آشپزی در برابر نتایج ورزشی.

هدف یه مکانیزم ایندکسِ که فقط اقلام بالقوه مشابه رو تو سطل‌های مشترک جمع کنه، بدون اینکه اسناد بی‌ربط رو هرگز مقایسه کنیم. <bdi dir="ltr">Locality-Sensitive Hashing</bdi> با تکنیک بندبندی دقیقاً همین کار رو می‌کنه.

</div>
-->

---
layout: default
class: sc
section: LSH
---

<div class="sc-kicker">Banding Technique</div>
<h1 style="font-size:1.3rem">Locality-Sensitive Hashing (LSH) &amp; The Banding Technique</h1>
<div class="sc-lead">Partition signature · hash each band · collide once → candidate pair</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">$k = 100$ · $b = 20$ bands · $r = 5$ rows · $k = b \times r$</text>
    <!-- signature strip -->
    <rect x="60" y="50" width="800" height="50" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <rect x="70" y="58" width="70" height="34" rx="5" fill="rgba(94,234,212,0.25)" stroke="#5eead4" />
    <rect x="150" y="58" width="70" height="34" rx="5" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <rect x="230" y="58" width="70" height="34" rx="5" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="310" y="58" width="70" height="34" rx="5" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" />
    <text x="500" y="80" fill="#93a6bd" style="font-size:12px">… 20 bands of 5 ints each …</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="105" :y1="110" :x2="105" :y2="150" color="#5eead4" :width="2" />
    <ScArrow :x1="185" :y1="110" :x2="185" :y2="150" color="#f4c14a" :width="2" />
    <ScArrow :x1="265" :y1="110" :x2="265" :y2="150" color="#7dd3fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="40" y="160" width="130" height="90" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Band 1 → bucket</text>
    <text x="105" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(5 ints)</text>
    <rect x="190" y="160" width="130" height="90" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="255" y="195" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Band 2 → bucket</text>
    <text x="255" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(5 ints)</text>
    <rect x="340" y="160" width="130" height="90" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="405" y="195" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Band 3 → bucket</text>
    <text x="405" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(5 ints)</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="540" y="160" width="340" height="90" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="710" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Candidate Pair Rule</text>
    <text x="710" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Same bucket in ≥ 1 band → candidate!</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مکانیزم بندبندی باهوشه. امضای صدتایی رو به $b$ باند با $r$ ردیف تقسیم می‌کنیم. مثلاً بیست باند پنج‌ردیفی. هر باندِ پنج عددی با یه هش معمولی وارد جدول سطل می‌شه.

قانون زوج کاندید اینه. اگه دو تا سند حداقل تو یه باند تو یه سطل برخورد کنن، کاندید می‌شن. هش‌های معمولی آیتم‌های مشابه رو از هم جدا می‌کنن. باندهای <bdi dir="ltr">LSH</bdi> برعکس عمل می‌کنن. به اسناد مشابه چند شانس مستقل برای برخورد می‌دن.

</div>
-->

---
layout: default
class: sc
section: LSH
---

<div class="sc-kicker">S-Curve Derivation</div>
<h1 style="font-size:1.3rem">The Mathematics of Banding: S-Curve Probability</h1>
<div class="sc-lead">From single-band power to “at least one band” · the S-shape emerges</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.85rem">
    <div style="color:#93a6bd; font-size:0.75rem; font-weight:700">1 · Similarity</div>
    <div class="mt-1" style="color:#eaf0f8; font-size:0.9rem; font-weight:700">$s = J(A, B)$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem 0.85rem">
    <div style="color:#93a6bd; font-size:0.75rem; font-weight:700">2 · One band all-$r$ match</div>
    <div class="mt-1" style="color:#99f6e4; font-size:0.9rem; font-weight:700">$s^r$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem 0.85rem">
    <div style="color:#93a6bd; font-size:0.75rem; font-weight:700">3 · One band misses</div>
    <div class="mt-1" style="color:#fde68a; font-size:0.9rem; font-weight:700">$1 - s^r$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.7rem 0.85rem">
    <div style="color:#93a6bd; font-size:0.75rem; font-weight:700">4 · All $b$ bands miss</div>
    <div class="mt-1" style="color:#fecaca; font-size:0.9rem; font-weight:700">$(1 - s^r)^b$</div>
  </div>
</div>

<div class="sc-card good mt-3 sc-in" style="--d:.4s; padding:0.85rem 1rem; text-align:center">
  <div style="color:#a7f3d0; font-size:0.85rem; font-weight:700">Prob. of becoming a candidate (at least 1 band match)</div>
  <div class="mt-2" style="color:#99f6e4; font-size:1.35rem; font-weight:800">$P(\text{candidate}) = 1 - (1 - s^r)^b$</div>
</div>

<!--
<div dir="rtl" lang="fa">

مشتق رو تو چهار قدم بشکنیم. شباهت رو $s$ بگیرید. احتمال اینکه تو یه باند همه‌ی $r$ ردیف یکی باشن، $s$ به توان $r$ هست. پس احتمال عدم تطابق یه باند، یک منهای همونه. احتمال اینکه هیچ‌کدوم از $b$ باند تطابق ندن، همون مقدار به توان $b$ هست.

در نهایت احتمال کاندید شدن، حداقل یه باند، می‌شه یک منهای $(1-s^r)^b$. ترکیب توان داخل و بیرون، منحنی S شکل معروف رو می‌سازه. پایین تقریباً صفر، بعد جهش تند، و بالا نزدیک یک.

</div>
-->

---
layout: default
class: sc
section: LSH
---

<div class="sc-kicker">Numerical Proof</div>
<h1 style="font-size:1.3rem">The S-Curve in Action: $b = 20$, $r = 5$</h1>
<div class="sc-lead">Low similarity filtered · high similarity almost guaranteed</div>

<table class="w-full mt-2 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.35rem 0.45rem; color:#93a6bd">Similarity ($s$)</th>
      <th style="text-align:left; padding:0.35rem 0.45rem; color:#93a6bd">One band ($s^5$)</th>
      <th style="text-align:left; padding:0.35rem 0.45rem; color:#93a6bd">Candidate $1-(1-s^5)^{20}$</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.2</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">0.03%</td>
      <td style="padding:0.38rem 0.45rem; color:#fecaca; font-weight:800">0.6% · filtered out!</td>
    </tr>
    <tr class="sc-in" style="--d:.1s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.3</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">0.24%</td>
      <td style="padding:0.38rem 0.45rem; color:#fecaca; font-weight:700">4.7%</td>
    </tr>
    <tr class="sc-in" style="--d:.15s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.5</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">3.1%</td>
      <td style="padding:0.38rem 0.45rem; color:#fde68a; font-weight:700">47.0%</td>
    </tr>
    <tr class="sc-in" style="--d:.2s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.7</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">16.8%</td>
      <td style="padding:0.38rem 0.45rem; color:#a7f3d0; font-weight:700">97.5%</td>
    </tr>
    <tr class="sc-in" style="--d:.25s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.8</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">32.8%</td>
      <td style="padding:0.38rem 0.45rem; color:#a7f3d0; font-weight:800">&gt; 99.9% · guaranteed!</td>
    </tr>
    <tr class="sc-in" style="--d:.3s">
      <td style="padding:0.38rem 0.45rem; color:#eaf0f8; font-weight:700">0.9</td>
      <td style="padding:0.38rem 0.45rem; color:#93a6bd">59.0%</td>
      <td style="padding:0.38rem 0.45rem; color:#a7f3d0; font-weight:800">&gt; 99.9%</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول رو با هم بخونیم. تضادش خیلی روشنه. سند با شباهت صفر ممیز دو، کمتر از یک درصد شانس کاندید شدن داره. میلیاردها مقایسه‌ی بی‌فایده حذف می‌شن. شباهت صفر ممیز هشت، بیش از نوده‌ونه ممیز نه درصد گرفته می‌شه.

نقطه‌ی میانی هم روشنه. تو صفر ممیز پنج تقریباً پنجاه‌پنجاهی. منحنی S دقیقاً همین فیلتر نرم رو می‌سازه. پایین رو دور می‌ریزه، بالا رو تقریباً قطعی نگه می‌داره. حالا باید $b$ و $r$ رو مهندسی کنیم.

</div>
-->

---
layout: default
class: sc
section: LSH
---

<div class="sc-kicker">Tuning</div>
<h1 style="font-size:1.3rem">Tuning LSH: Bands ($b$) vs Rows ($r$)</h1>
<div class="sc-lead">Cutoff $\approx (1/b)^{1/r}$ · more rows → precision · more bands → recall</div>

<div class="sc-card mt-2" style="padding:0.65rem 1rem; text-align:center">
  <div style="color:#99f6e4; font-size:1.15rem; font-weight:800">$\text{Cutoff Threshold } \approx \left(\dfrac{1}{b}\right)^{1/r}$</div>
</div>

<table class="w-full mt-3 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Configuration</th>
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Cutoff ≈</th>
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Character</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.42rem 0.5rem; color:#eaf0f8; font-weight:600">$50 \times 2$</td>
      <td style="padding:0.42rem 0.5rem; color:#fde68a; font-weight:800">0.14</td>
      <td style="padding:0.42rem 0.5rem; color:#93a6bd">Aggressive recall · more false positives</td>
    </tr>
    <tr class="sc-in" style="--d:.14s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.42rem 0.5rem; color:#eaf0f8; font-weight:600">$25 \times 4$</td>
      <td style="padding:0.42rem 0.5rem; color:#fde68a; font-weight:800">0.45</td>
      <td style="padding:0.42rem 0.5rem; color:#93a6bd">Moderate threshold</td>
    </tr>
    <tr class="sc-in" style="--d:.2s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.42rem 0.5rem; color:#eaf0f8; font-weight:600">$20 \times 5$</td>
      <td style="padding:0.42rem 0.5rem; color:#99f6e4; font-weight:800">0.55</td>
      <td style="padding:0.42rem 0.5rem; color:#a7f3d0">Balanced near-duplicate target</td>
    </tr>
    <tr class="sc-in" style="--d:.26s">
      <td style="padding:0.42rem 0.5rem; color:#eaf0f8; font-weight:600">$10 \times 10$</td>
      <td style="padding:0.42rem 0.5rem; color:#fde68a; font-weight:800">0.79</td>
      <td style="padding:0.42rem 0.5rem; color:#93a6bd">Strict precision · may miss near-dups</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

مهندسای سیستم <bdi dir="ltr">LSH</bdi> رو با $b$ و $r$ تیون می‌کنن. زیاد کردن ردیف‌ها تطابق رو سخت‌تر می‌کنه. دقت بالاتر. زیاد کردن باندها شانس برخورد بیشتر می‌ده. یادآوری بالاتر.

آستانه‌ی تقریبی $(1/b)$ به توان یک روی $r$ هست. پیکربندی بیست در پنج حدود صفر ممیز پنجاه‌وپنج می‌ده. هدف متعادل برای تقریباً تکراری‌ها. پنجاه در دو خیلی تهاجمیه و مثبت کاذب زیاد میاره. ده در ده سخت‌گیره و ممکنه نزدیک‌تکراری‌ها رو از دست بده.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">End-to-End</div>
<h1 style="font-size:1.25rem">The End-to-End Pipeline</h1>
<div class="sc-lead">From raw crawl HTML to deduplicated clusters · online bucket checks</div>

<svg viewBox="0 0 920 295" class="sc-svg">
  <g class="sc-in" style="--d:.05s">
    <rect x="10" y="20" width="120" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="70" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">1. Clean</text>
    <text x="70" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">boilerplate</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="135" :y1="55" :x2="160" :y2="55" color="#3a4d68" :width="1.8" />
    <rect x="165" y="20" width="120" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="225" y="48" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">2. Shingle</text>
    <text x="225" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">k-word</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="290" :y1="55" :x2="315" :y2="55" color="#3a4d68" :width="1.8" />
    <rect x="320" y="20" width="130" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="385" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">3. MinHash</text>
    <text x="385" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">100-int sig</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="455" :y1="55" :x2="480" :y2="55" color="#3a4d68" :width="1.8" />
    <rect x="485" y="20" width="120" height="70" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="545" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">4. LSH</text>
    <text x="545" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">band buckets</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <ScArrow :x1="610" :y1="55" :x2="635" :y2="55" color="#3a4d68" :width="1.8" />
    <rect x="640" y="20" width="130" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="705" y="48" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">5. Candidates</text>
    <text x="705" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:10px">collisions</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <rect x="165" y="130" width="200" height="70" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="265" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">6. Verify</text>
    <text x="265" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">full signature (or shingles)</text>
    <ScArrow :x1="705" :y1="95" :x2="265" :y2="125" color="#3a4d68" :width="1.5" />
  </g>
  <g class="sc-in" style="--d:.45s">
    <ScArrow :x1="375" :y1="165" :x2="430" :y2="165" color="#3a4d68" :width="1.8" />
    <rect x="440" y="130" width="280" height="70" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
    <text x="580" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">7. Near-Duplicates Output</text>
    <text x="580" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:11px">emit deduplicated cluster</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <rect x="200" y="230" width="520" height="50" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="260" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">New docs check existing buckets in real time</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خط لوله‌ی کامل رو از <bdi dir="ltr">HTML</bdi> خزنده‌شده تا پایگاه‌داده‌ی بدون تکرار مرور کنیم. اول <bdi dir="ltr">boilerplate</bdi> هدر و فوتر رو تمیز کنید. شینگل بگیرید، امضای صدعددی بسازید، باندها رو تو جدول‌های سطل هش کنید، برخوردها رو به‌عنوان کاندید جمع کنید، بعد با مقایسه‌ی کامل امضا، یا اگه لازم بود شینگل، تأیید کنید و خوشه‌ی تقریباً تکراری رو منتشر کنید.

سند ورودی جدید می‌تونه همون لحظه در برابر سطل‌های موجود چک بشه. مسیر آنلاین برای ایندکس زنده. حالا می‌ریم سراغ پیاده‌سازی <bdi dir="ltr">TypeScript</bdi>.

</div>
-->

---
layout: default
class: sc
section: Code
---

<div class="sc-kicker">TypeScript · Shingles &amp; MinHash</div>
<h1 style="font-size:1.2rem">Shingling &amp; MinHash Signature</h1>
<div class="sc-lead">Sliding window · seeded linear hashes $a \cdot x + b \pmod{c}$ · keep minima</div>

```ts
function getShingles(text: string, k: number): Set<string> {
  const words = text.toLowerCase().split(/\s+/).filter(Boolean)
  const shingles = new Set<string>()
  for (let i = 0; i <= words.length - k; i++)
    shingles.add(words.slice(i, i + k).join(' '))
  return shingles
}

function computeMinHash(shingles: Set<string>, seeds: [number, number][]): number[] {
  const sig = Array(seeds.length).fill(Infinity)
  for (const s of shingles) {
    const x = hash32(s) // stable 32-bit digest of the shingle
    for (let i = 0; i < seeds.length; i++) {
      const [a, b] = seeds[i]
      const h = (a * x + b) % 2147483647 // large prime modulus
      if (h < sig[i]) sig[i] = h
    }
  }
  return sig
}
```

<!--
<div dir="rtl" lang="fa">

کد رو خط‌به‌خط بریم جلو. <bdi dir="ltr">getShingles</bdi> متن رو به کلمات می‌شکنه و با پنجره‌ی لغزان مجموعه‌ی شینگل می‌سازه. <bdi dir="ltr">computeMinHash</bdi> برای هر دانه، یه هش خطی سی‌ودو بیتی $a \cdot x + b$ به پیمانه‌ی عدد اول بزرگ می‌گیره و کمینه رو نگه می‌داره.

خروجی آرایه‌ی امضاست. طولش برابر تعداد دانه‌هاست. همین حلقه‌ی کمینه، قلب عملیاتی <bdi dir="ltr">MinHash</bdi> تو پروداکشنِه. اسلاید بعد مقایسه‌ی تخمینی و جکارد دقیق رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Code
---

<div class="sc-kicker">TypeScript · Similarity</div>
<h1 style="font-size:1.2rem">Signature Similarity &amp; Verification</h1>
<div class="sc-lead">Coordinate matches / $k$ track exact Jaccard closely</div>

```ts
function estimateSimilarity(sigA: number[], sigB: number[]): number {
  let matches = 0
  for (let i = 0; i < sigA.length; i++)
    if (sigA[i] === sigB[i]) matches++
  return matches / sigA.length
}

function exactJaccard(setA: Set<string>, setB: Set<string>): number {
  let inter = 0
  for (const x of setA) if (setB.has(x)) inter++
  const union = setA.size + setB.size - inter
  return union === 0 ? 0 : inter / union
}

// Demo: estimateSimilarity(sigA, sigB) ≈ exactJaccard(shinglesA, shinglesB)
```

<div class="sc-card mt-2 sc-in" style="--d:.2s; padding:0.6rem 1rem; text-align:center">
  <div style="font-size:0.88rem; color:#eaf0f8; font-weight:600">Estimated score closely tracks true Jaccard · verify candidates with either</div>
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">estimateSimilarity</bdi> فقط تعداد موقعیت‌های برابر رو بر طول امضا تقسیم می‌کنه. سریعه، و نسبت به اندازه‌ی سند ثابت‌زمان. <bdi dir="ltr">exactJaccard</bdi> اشتراک روی اجتماع مجموعه‌ی شینگل‌هاست و مرجع دقیقه.

تو عمل می‌بینید تخمین خیلی نزدیک به جکارد واقعی حرکت می‌کنه. الگوی پروداکشن رایج اینه. <bdi dir="ltr">LSH</bdi> کاندید می‌سازه، بعد با تخمین امضا، یا تو موارد حساس با جکارد دقیق، تأیید می‌کنید. بریم سراغ کاربردهای صنعتی.

</div>
-->

---
layout: default
class: sc
section: Applications
---

<div class="sc-kicker">Industry</div>
<h1 style="font-size:1.3rem">Industry Applications: AltaVista to LLM Pre-training</h1>
<div class="sc-lead">Web-scale dedup · plagiarism · recommendations · Spark &amp; datasketch</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">AltaVista · 1990s</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700">Andrei Broder</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">Original invention to deduplicate crawled search indices</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">LLM training</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700">GPT · Llama · modern LLMs</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">Remove near-dup scrapes · less memorization · save compute · better generalization</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Plagiarism</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700">Academic detection</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">Paraphrased &amp; spliced student submissions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Recommendations</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; font-weight:700">Overlapping histories</div>
    <div class="mt-1" style="color:#93a6bd; font-size:0.8rem">Users with shared purchase / view sets</div>
  </div>
</div>

<div class="sc-card mt-2 sc-in" style="--d:.35s; padding:0.6rem 1rem; text-align:center">
  <div style="font-size:0.88rem; color:#fde68a; font-weight:700">Tooling: Apache Spark <span class="font-mono">MinHashLSH</span> · Python <span class="font-mono">datasketch</span></div>
</div>

<!--
<div dir="rtl" lang="fa">

نظریه رو به سیستم‌های واقعی وصل کنیم. <bdi dir="ltr">Andrei Broder</bdi> تو اواخر دهه‌ی نود تو <bdi dir="ltr">AltaVista</bdi> این ایده رو برای حذف تکرار ایندکس موتور جست‌وجو ساخت.

امروز هر خط لوله‌ی آموزش <bdi dir="ltr">LLM</bdi> جدی، از <bdi dir="ltr">GPT</bdi> تا <bdi dir="ltr">Llama</bdi>، برای پاکسازی اسکراپ‌های چندترابایتی مثل <bdi dir="ltr">Common Crawl</bdi> به <bdi dir="ltr">MinHash</bdi> و <bdi dir="ltr">LSH</bdi> تکیه می‌کنه. جلوگیری از حفظ طوطی‌وار، صرفه‌جویی عظیم تو محاسبه، و تعمیم بهتر. تشخیص سرقت ادبی دانشگاهی، موتورهای پیشنهاد بر اساس هم‌پوشانی تاریخچه، و ابزارهایی مثل <bdi dir="ltr">Spark MinHashLSH</bdi> و <bdi dir="ltr">datasketch</bdi> همین خانواده رو تو پروداکشن می‌برن.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Engineering Nuances</div>
<h1 style="font-size:1.25rem">Critical Limitations</h1>
<div class="sc-lead">Frequency · dense vectors · shingle length · template noise</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Ignores frequency</div>
    <div class="mt-2" style="color:#fecaca; font-size:0.9rem; font-weight:700">Set membership only</div>
    <div class="mt-1" style="color:#d5e0ee; font-size:0.82rem">Buy once vs ten times counts the same · need Weighted MinHash if frequency matters</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Sets vs vectors</div>
    <div class="mt-2" style="color:#fecaca; font-size:0.9rem; font-weight:700">Discrete sets only</div>
    <div class="mt-1" style="color:#d5e0ee; font-size:0.82rem">Dense embeddings → SimHash (cosine) or HNSW — not MinHash</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Shingle length</div>
    <div class="mt-2" style="color:#fecaca; font-size:0.9rem; font-weight:700">Sensitivity to $k$</div>
    <div class="mt-1" style="color:#d5e0ee; font-size:0.82rem">Too short → false positives on generic phrases · too long → fragile to edits</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.26s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Template noise</div>
    <div class="mt-2" style="color:#fecaca; font-size:0.9rem; font-weight:700">Unstripped boilerplate</div>
    <div class="mt-1" style="color:#d5e0ee; font-size:0.82rem">Navbars / footers create false near-dups across unrelated pages</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

محدودیت‌ها رو واضح بگیم. <bdi dir="ltr">MinHash</bdi> فقط عضویت مجموعه رو می‌بینه. خرید یک‌باره و ده‌باره یکسان شمرده می‌شن. اگه فرکانس مهمه، <bdi dir="ltr">Weighted MinHash</bdi> لازمه.

برای بردارهای متراکم و امبدینگ معنایی، ابزار درست <bdi dir="ltr">SimHash</bdi> یا <bdi dir="ltr">HNSW</bdi> هست، نه <bdi dir="ltr">MinHash</bdi>. طول شینگل رو تیون کنید. خیلی کوتاه، مثبت کاذب روی عبارات عمومی می‌ده. خیلی بلند، در برابر ویرایش شکننده‌ست. و خطر بزرگ وب اینه. اگه قالب <bdi dir="ltr">HTML</bdi>، نوار ناوبری و فوتر، رو برندارید، صفحات بی‌ربط اشتباهاً تقریباً تکراری دیده می‌شن.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>
<h1 style="font-size:1.25rem">When NOT to Use MinHash</h1>
<div class="sc-lead">Syntactic overlap ≠ semantic meaning · choose the right similarity tool</div>

<table class="w-full mt-2 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Situation</th>
      <th style="text-align:left; padding:0.4rem 0.5rem; color:#93a6bd">Better choice</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.45rem 0.5rem; color:#eaf0f8; font-weight:600">&lt; 10k documents</td>
      <td style="padding:0.45rem 0.5rem; color:#99f6e4">Exact Jaccard — fast enough · no estimation error</td>
    </tr>
    <tr class="sc-in" style="--d:.14s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.45rem 0.5rem; color:#eaf0f8; font-weight:600">Semantic similarity</td>
      <td style="padding:0.45rem 0.5rem; color:#99f6e4">Text embeddings · Sentence Transformers · cosine</td>
    </tr>
    <tr class="sc-in" style="--d:.2s; border-bottom:1px solid rgba(42,63,92,0.5)">
      <td style="padding:0.45rem 0.5rem; color:#eaf0f8; font-weight:600">Zero-tolerance / high-stakes</td>
      <td style="padding:0.45rem 0.5rem; color:#99f6e4">MinHash filter → then exact verification</td>
    </tr>
    <tr class="sc-in" style="--d:.26s">
      <td style="padding:0.45rem 0.5rem; color:#eaf0f8; font-weight:600">Frequency-heavy data</td>
      <td style="padding:0.45rem 0.5rem; color:#99f6e4">TF-IDF bag-of-words · Weighted MinHash</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

یه توصیه‌ی معماری. <bdi dir="ltr">MinHash</bdi> رو برای شباهت نحوی و هم‌پوشانی مجموعه بردارید، نه برای معنای عمیق. زیر ده هزار سند، جکارد دقیق معمولاً کافیه و خطای تخمین نداره.

اگه کلمات فرق دارن ولی معنا یکیه، برید سراغ امبدینگ و کسینوس. تو بررسی‌های حساس با تحمل صفر، <bdi dir="ltr">MinHash</bdi> فقط فیلتر کاندید باشه و بعد تأیید دقیق انجام بده. اگه فرکانس مهمه، <bdi dir="ltr">TF-IDF</bdi> یا <bdi dir="ltr">Weighted MinHash</bdi>. مرز رو روشن نگه دارید. نحو در برابر معنا.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>
<h1 style="font-size:1.3rem">Summary &amp; Discussion</h1>
<div class="sc-lead">Signatures · S-curve · web scale · generative AI data prep</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">MinHash</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Compresses large shingle sets into fixed-size signatures where collision probability equals Jaccard</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">LSH Banding</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">S-curve eliminates $99\%+$ of dissimilar comparisons · breaks $O(n^2)$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Impact</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Indispensable for web-scale dedup and generative AI training data pipelines</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Q&amp;A</div>
    <div class="mt-2" style="color:#fde68a; font-size:0.88rem; font-weight:700; line-height:1.4">Where would you apply MinHash+LSH in your stack?</div>
  </div>
</div>

<div class="mt-4 flex gap-3 flex-wrap justify-center">
  <span class="sc-chip teal" style="font-size:0.72rem">400-byte signatures</span>
  <span class="sc-chip gold" style="font-size:0.72rem">$P = 1-(1-s^r)^b$</span>
  <span class="sc-chip good" style="font-size:0.72rem">Cutoff ≈ $(1/b)^{1/r}$</span>
</div>

<!--
<div dir="rtl" lang="fa">

جمع کنیم. <bdi dir="ltr">MinHash</bdi> مجموعه‌های بزرگ شینگل رو به امضاهای ثابت فشرده می‌کنه که احتمال برخوردشون برابر جکاردِه. بندبندی <bdi dir="ltr">LSH</bdi> با منحنی S بیش از نوده‌ونه درصد مقایسه‌های نامشابه رو حذف می‌کنه و سد $O(n^2)$ رو می‌شکنه.

این ترکیب برای وب تو مقیاس میلیارد، حذف تکرار داده‌های آموزشی مدل‌های مولد، و ایندکس‌های جست‌وجو ضروری شده. این سؤال رو بپرسید و یه لحظه مکث کنید. تو سیستم خودتون کجا می‌تونید <bdi dir="ltr">MinHash</bdi> به‌علاوه‌ی <bdi dir="ltr">LSH</bdi> رو برای تشخیص تقریباً تکراری به کار ببرید؟

ممنون که همراه بودید. اگه جلسه به دردتون خورد، تو کامنت‌ها سؤال یا سناریوی عملی‌تون رو بنویسید. و جلسه‌ی بعد رو از دست ندید.

</div>
-->
