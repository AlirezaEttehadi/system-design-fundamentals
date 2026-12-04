---
theme: default
title: Erasure Coding
info: |
  Erasure Coding — System Design Fundamentals, Session 76.
  A Persian-narrated educational video covering the storage cost of
  three-way replication, XOR parity, the k+m model and Reed–Solomon
  intuition, write and read paths, capacity vs failure tolerance,
  repair and operational costs, Local Reconstruction Codes, placement
  across failure domains, hybrid hot/cold storage, and a practical
  choice framework.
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
  ogTitle: Erasure Coding
  ogDescription: Durability Without Full Copies
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 76</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Erasure<br><span style="color:#99f6e4">Coding</span></h1>
<div class="mt-3 text-base muted leading-snug">Durability Without Full Copies</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.14rem 0.55rem">Data shards + parity shards</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.55rem">Rebuild from surviving shards</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<defs>
<marker id="ec-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.06s">
<rect x="150" y="18" width="160" height="48" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="230" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Object</text>
</g>
<path d="M230 66 V92" stroke="#5eead4" stroke-width="2" marker-end="url(#ec-a)"/>
<!-- data shards -->
<g class="sc-in" style="--d:.18s">
<rect x="28" y="100" width="52" height="42" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="54" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D1</text>
<rect x="90" y="100" width="52" height="42" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="116" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D2</text>
<rect x="152" y="100" width="52" height="42" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="178" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D3</text>
<rect x="214" y="100" width="52" height="42" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="240" y="126" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D4</text>
</g>
<!-- parity shards -->
<g class="sc-in" style="--d:.28s">
<rect x="286" y="100" width="52" height="42" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa"/>
<text x="312" y="126" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">P1</text>
<rect x="348" y="100" width="52" height="42" rx="8" fill="rgba(167,139,250,0.18)" stroke="#a78bfa"/>
<text x="374" y="126" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">P2</text>
</g>
<!-- servers -->
<g class="sc-in" style="--d:.4s">
<rect x="10" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="40" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S1</text>
<text x="40" y="232" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">D1</text>
<rect x="80" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="110" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S2</text>
<text x="110" y="232" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">D2</text>
<rect x="150" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="180" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S3</text>
<text x="180" y="232" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">D3</text>
<rect x="220" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="250" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S4</text>
<text x="250" y="232" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">D4</text>
<rect x="290" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="320" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S5</text>
<text x="320" y="232" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">P1</text>
<rect x="360" y="180" width="60" height="70" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
<text x="390" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">S6</text>
<text x="390" y="232" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">P2</text>
</g>
<path d="M54 142 V175" stroke="#5eead4" stroke-width="1.5" opacity="0.6"/>
<path d="M116 142 V175" stroke="#5eead4" stroke-width="1.5" opacity="0.6"/>
<path d="M178 142 V175" stroke="#5eead4" stroke-width="1.5" opacity="0.6"/>
<path d="M240 142 V175" stroke="#5eead4" stroke-width="1.5" opacity="0.6"/>
<path d="M312 142 V175" stroke="#a78bfa" stroke-width="1.5" opacity="0.6"/>
<path d="M374 142 V175" stroke="#a78bfa" stroke-width="1.5" opacity="0.6"/>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید. موضوع امروز ⁨Erasure Coding⁩ است: دوام داده بدون نگه‌داشتن چند کپی کامل.

دیسک و سرور خراب می‌شوند؛ سؤال اصلی این است که چطور حجم زیاد داده را محافظت کنیم بدون این‌که چند نسخهٔ کامل از هر چیز نگه داریم. پاسخ کلاسیک ⁨Replication⁩ است، اما فضای دیسک را چند برابر می‌کند. ⁨Erasure Coding⁩ داده را به ⁨shard⁩های داده و ⁨parity⁩ تقسیم می‌کند و از ⁨shard⁩های سالم بازسازی می‌کند.

در این ویدیو مسیر را از هزینهٔ سه کپی شروع می‌کنیم، به پاریتی ⁨XOR⁩ می‌رسیم، مدل ⁨k+m⁩ و ⁨Reed–Solomon⁩ را می‌بینیم، بعد هزینهٔ تعمیر، ⁨LRC⁩، ⁨placement⁩ و انتخاب عملی. تمرکز روی تعادل بین ظرفیت ذخیره‌سازی و هزینهٔ بازسازی است.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Why Replication Gets Expensive</div>

# Three Copies, Three Times the Storage

<div class="sc-grid-2 mt-2" style="gap: 0.7rem; align-items: start">
<div>
<svg viewBox="0 0 420 220" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="110" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="75" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Machine A</text>
<rect x="38" y="75" width="74" height="80" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="75" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Full copy</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="155" y="20" width="110" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="210" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Machine B</text>
<rect x="173" y="75" width="74" height="80" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="210" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Full copy</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="290" y="20" width="110" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="345" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Machine C</text>
<rect x="308" y="75" width="74" height="80" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc"/>
<text x="345" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Full copy</text>
</g>
</svg>
</div>
<div class="flex flex-col gap-2.5 mt-1">
<div class="sc-card" style="padding: 0.65rem 0.85rem">
<div class="sc-card-title" style="font-size: 1.05rem">1 PB user data → 3 PB raw</div>
<div class="sc-card-sub" style="font-size: 0.82rem">Three complete replicas</div>
</div>
<div class="sc-card gold" style="padding: 0.65rem 0.85rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem; color:#fde68a">2 PB extra</div>
<div class="sc-card-sub" style="font-size: 0.82rem">200% storage overhead</div>
</div>
<div class="sc-card good" style="padding: 0.65rem 0.85rem">
<div class="sc-card-title" style="font-size: 1.05rem; color:#a7f3d0">Survive two lost copies</div>
<div class="sc-card-sub" style="font-size: 0.82rem">If placement allows independent failures</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Replication⁩ سه‌گانه ساده و مفید است: یک پتابایت دادهٔ کاربر می‌شود سه پتابایت فضای خام—یعنی دو پتابایت اضافه و سربار دویست درصدی. در ازایش، اگر دو کپی از بین برود و کپی سوم سالم بماند، داده زنده می‌ماند.

مزیت بزرگ رپلیکیشن این است که کپی‌های سالم می‌توانند مستقیم سرویس بدهند و تعمیر هم ساده است: یک کپی سالم را بخوان و جایگزین بنویس. اما وقتی داده‌ها به مقیاس اگزابایت نزدیک می‌شوند، همین سادگی هزینهٔ دیسک را سنگین می‌کند. سؤال بعدی این است: آیا می‌توان با اطلاعات بازیابی کمتر از یک کپی کامل، همان تحمل خرابی را خرید؟

</div>
-->

---
layout: default
class: sc
section: XOR Parity
---

<div class="sc-kicker">The Smallest Parity Example</div>

# Two Blocks + One XOR Parity Block

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<!-- Disk 1 -->
<g class="sc-in" style="--d:.06s">
<rect x="40" y="30" width="220" height="200" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2"/>
<text x="150" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Disk 1 · A</text>
<text x="150" y="130" text-anchor="middle" fill="#fde68a" style="font-size:28px" font-weight="800" class="sc-mono">1011</text>
<text x="150" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">data block</text>
</g>
<!-- Disk 2 -->
<g v-click class="sc-in" style="--d:.08s">
<rect x="350" y="30" width="220" height="200" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2"/>
<text x="460" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Disk 2 · B</text>
<text x="460" y="130" text-anchor="middle" fill="#fde68a" style="font-size:28px" font-weight="800" class="sc-mono">0110</text>
<text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">data block</text>
</g>
<!-- Disk 3 parity -->
<g v-click class="sc-in" style="--d:.08s">
<rect x="660" y="30" width="220" height="200" rx="16" fill="rgba(21,35,56,0.92)" stroke="#a78bfa" stroke-width="2"/>
<text x="770" y="62" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">Disk 3 · P</text>
<text x="770" y="130" text-anchor="middle" fill="#c4b5fd" style="font-size:28px" font-weight="800" class="sc-mono">1101</text>
<text x="770" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:13px">P = A XOR B</text>
</g>
<!-- XOR rule -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="200" y="250" width="520" height="40" rx="10" fill="rgba(244,193,74,0.1)" stroke="rgba(244,193,74,0.4)"/>
<text x="460" y="276" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">XOR: different bits → 1 · same bits → 0</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

ساده‌ترین مثال پاریتی را قدم‌به‌قدم بسازید. دیسک اول با ⁨A = 1011⁩ از ابتدا دیده می‌شود. با کلیک اول دیسک دوم و ⁨B = 0110⁩ می‌آید؛ کلیک دوم دیسک سوم را با ⁨P = A XOR B = 1101⁩ نشان می‌دهد. کلیک سوم قاعده را جمع می‌کند: بیت‌های متفاوت یک، بیت‌های یکسان صفر.

نکتهٔ مهم: دیسک سوم کپی کامل هر دو بلوک نیست؛ فقط اطلاعات بازیابی را نگه می‌دارد. با همین ایده می‌توان یک بلوک گم‌شده را از دو بلوک دیگر ساخت—بدون این‌که فضای دو برابر نگه داریم. در اسلاید بعد دقیقاً همین بازیابی را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Recovering a Missing Block</div>

# A = B XOR P

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<!-- Disk 1 missing -->
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="220" height="160" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4"/>
<text x="150" y="55" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Disk 1</text>
<text x="150" y="100" text-anchor="middle" fill="#fb7185" style="font-size:18px" font-weight="800">A missing</text>
<line x1="70" y1="40" x2="210" y2="160" stroke="#fb7185" stroke-width="2" opacity="0.45"/>
<line x1="210" y1="40" x2="70" y2="160" stroke="#fb7185" stroke-width="2" opacity="0.45"/>
</g>
<!-- Disk 2 -->
<g class="sc-in" style="--d:.14s">
<rect x="350" y="20" width="220" height="160" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2"/>
<text x="460" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Disk 2 · B</text>
<text x="460" y="115" text-anchor="middle" fill="#fde68a" style="font-size:26px" font-weight="800" class="sc-mono">0110</text>
</g>
<!-- Disk 3 -->
<g class="sc-in" style="--d:.22s">
<rect x="660" y="20" width="220" height="160" rx="16" fill="rgba(21,35,56,0.92)" stroke="#a78bfa" stroke-width="2"/>
<text x="770" y="55" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">Disk 3 · P</text>
<text x="770" y="115" text-anchor="middle" fill="#c4b5fd" style="font-size:26px" font-weight="800" class="sc-mono">1101</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 1.05rem; color:#a7f3d0; font-weight:800" class="sc-mono">Recovered A = B XOR P = 1011</div>
</div>
<!--
<div dir="rtl" lang="fa">

دیسک یک از دست رفته. ⁨B⁩ و ⁨P⁩ را می‌خوانیم و دوباره ⁨XOR⁩ می‌کنیم: ⁨A = B XOR P = 1011⁩. بلوک برمی‌گردد.

محدودیت واضح است: یک بلوک پاریتی فقط یک گم‌شدگی را پوشش می‌دهد. اگر دو دیسک همزمان خراب شوند، این طرح کافی نیست. همین ایده در ⁨RAID 5⁩ دیده می‌شود؛ برای تحمل خرابی‌های بیشتر به کدهای قوی‌تری مثل ⁨Reed–Solomon⁩ با چند ⁨parity shard⁩ نیاز داریم. قدم بعدی تعمیم به مدل ⁨k+m⁩ است.

</div>
-->

---
layout: default
class: sc
section: k+m Model
---

<div class="sc-kicker">The k+m Model</div>

# Any k of k+m

<div class="flex gap-3 mt-2" style="align-items: stretch">
<div style="flex: 1.2">
<svg viewBox="0 0 520 260" class="sc-svg">
<!-- 6 data -->
<g v-click class="sc-in" style="--d:.06s">
<rect x="10" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="34" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D1</text>
<rect x="68" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="92" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D2</text>
<rect x="126" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="150" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D3</text>
<rect x="184" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="208" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D4</text>
<rect x="242" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="266" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D5</text>
<rect x="300" y="30" width="48" height="48" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2"/>
<text x="324" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">D6</text>
</g>
<!-- 3 parity -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="380" y="30" width="48" height="48" rx="8" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" stroke-width="2"/>
<text x="404" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">P1</text>
<rect x="438" y="30" width="48" height="48" rx="8" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" stroke-width="2"/>
<text x="462" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">P2</text>
<rect x="10" y="100" width="48" height="48" rx="8" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" stroke-width="2"/>
<text x="34" y="130" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">P3</text>
</g>
<!-- survivors highlight -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="70" y="175" width="380" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8"/>
<text x="260" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Any 6 of 9 survivors rebuild the data</text>
<text x="260" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">losses may be data or parity shards</text>
</g>
</svg>
</div>
<div style="flex: 0.85" class="flex flex-col gap-2">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">k data shards</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Original content, split</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(167,139,250,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.08rem 0.4rem; border-color: rgba(167,139,250,0.5); color:#ddd6fe">m parity shards</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Recovery information</div>
</div>
<div v-click class="sc-card gold" style="padding: 0.55rem 0.75rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">n = k + m</div>
<div class="sc-card-sub" style="font-size: 0.78rem">6+3 → 9 shards · also (9, 6)</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل کلی را با کلیک‌ها بسازید. کلیک اول شش ⁨data shard⁩ را نشان می‌دهد؛ کلیک دوم سه ⁨parity shard⁩ را اضافه می‌کند. کلیک سوم تأکید می‌کند هر شش ⁨shard⁩ از نُه تا داده را بازسازی می‌کند—یعنی تا سه ⁨shard⁩ می‌تواند گم شود، داده یا پاریتی.

با کلیک‌های بعدی کارت‌های کناری: ⁨k⁩ داده، ⁨m⁩ پاریتی، و ⁨n = k + m⁩. مثال رایج ⁨6+3⁩ است؛ گاهی همان را ⁨(9, 6)⁩ می‌نویسند. این همان وعدهٔ «هر ⁨k⁩ از ⁨k+m⁩» است که بعداً با ⁨LRC⁩ مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Erasure
---

<div class="sc-kicker">What “Erasure” Means</div>

# Missing vs. Corrupted

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<!-- Path 1 -->
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="260" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8"/>
<text x="170" y="78" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Missing shard</text>
<text x="170" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:13px">known erasure</text>
</g>
<!-- Path 2 -->
<g class="sc-in" style="--d:.18s">
<rect x="40" y="170" width="260" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8"/>
<text x="170" y="208" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Checksum failure</text>
<text x="170" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:13px">detect corruption → treat as erasure</text>
</g>
<!-- Arrows -->
<path d="M310 85 H400" stroke="#5eead4" stroke-width="2"/>
<path d="M310 215 H400" stroke="#5eead4" stroke-width="2"/>
<path d="M400 85 V215" stroke="#5eead4" stroke-width="2"/>
<path d="M400 150 H470" stroke="#5eead4" stroke-width="2"/>
<!-- Converge -->
<g class="sc-in" style="--d:.3s">
<rect x="480" y="105" width="380" height="90" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="670" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Reconstruct</text>
<text x="670" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:13px">from surviving valid shards</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کلمهٔ ⁨erasure⁩ یعنی سیستم می‌داند کدام ⁨shard⁩ در دسترس نیست. گم‌شدن واضح است؛ اما فساد خاموش خطرناک‌تر است. اگر بایت‌ها عوض شوند و سیستم نفهمد، ممکن است دادهٔ خراب را سالم فرض کند.

راه‌حل عملی: روی هر ⁨shard⁩ ⁨checksum⁩ نگه دارید. اگر ⁨checksum⁩ نخورد، آن ⁨shard⁩ را مثل یک ⁨erasure⁩ کنار بگذارید و از بقیه بازسازی کنید. خودِ کدگذاری به‌تنهایی هر فسادی را تشخیص نمی‌دهد؛ تشخیص به چک‌سامِ هر قطعه وابسته است، و بازسازی به وجود ⁨shard⁩های سالم کافی.

</div>
-->

---
layout: default
class: sc
section: Reed–Solomon
---

<div class="sc-kicker">Reed–Solomon Intuition</div>

# Enough Points Reconstruct the Pattern

<div class="sc-grid-2 mt-1" style="gap: 0.8rem">
<div>
<svg viewBox="0 0 420 240" class="sc-svg">
<!-- axes -->
<line x1="40" y1="200" x2="400" y2="200" stroke="#2a3f5c" stroke-width="2"/>
<line x1="40" y1="200" x2="40" y2="20" stroke="#2a3f5c" stroke-width="2"/>
<!-- line -->
<line x1="70" y1="170" x2="360" y2="50" stroke="#5eead4" stroke-width="2.5" opacity="0.7"/>
<!-- 4 points -->
<g class="sc-in" style="--d:.1s">
<circle cx="100" cy="158" r="8" fill="#5eead4"/>
<circle cx="180" cy="125" r="8" fill="#5eead4"/>
<circle cx="260" cy="92" r="8" fill="#a78bfa"/>
<circle cx="340" cy="58" r="8" fill="#a78bfa"/>
<text x="100" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">p1</text>
<text x="180" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">p2</text>
<text x="260" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">p3</text>
<text x="340" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">p4</text>
</g>
<g class="sc-in" style="--d:.24s">
<text x="230" y="35" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">2 points define a line</text>
</g>
</svg>
</div>
<div class="flex flex-col gap-2.5 mt-2">
<div class="sc-card" style="padding: 0.6rem 0.8rem">
<div class="sc-card-title" style="font-size: 0.95rem">4 stored points</div>
<div class="sc-card-sub" style="font-size: 0.8rem">Lose any 2 → reconstruct from the remaining 2</div>
</div>
<div class="sc-card gold" style="padding: 0.6rem 0.8rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 0.95rem; color:#fde68a">General rule</div>
<div class="sc-card-sub" style="font-size: 0.8rem">Degree k−1 → any k points recover the polynomial</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.8rem; border-color: rgba(167,139,250,0.4)">
<div class="sc-card-sub" style="font-size: 0.78rem; line-height: 1.4">Reed–Solomon generalizes the line with higher-degree polynomials — intuition, not byte-level geometry</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای شهود: دو نقطه یک خط راست را مشخص می‌کنند. اگر چهار نقطه از همان خط را ذخیره کنید و هر دو تا را از دست بدهید، با دو نقطهٔ باقی‌مانده خط—و بقیهٔ نقاط—را باز می‌سازید.

⁨Reed–Solomon⁩ همین ایده را با چندجمله‌ای درجهٔ ⁨k−1⁩ تعمیم می‌دهد: هر ⁨k⁩ نقطه کافی است. این تشبیه هندسی برای فهم است، نه پیاده‌سازی بایت‌به‌بایت روی خط معمولی. در عمل روی میدان‌های متناهی و بایت‌ها کار می‌شود. اسلاید بعد یک مثال مفهومی چهار مقدار و شش نقطه را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Example
---

<div class="sc-kicker">A 4+2 Conceptual Example</div>

# Four Values, Six Stored Points

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<!-- Input values -->
<g class="sc-in" style="--d:.06s">
<rect x="30" y="80" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
<text x="130" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">[3, 7, 2, 5]</text>
<text x="130" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">degree-3 polynomial</text>
</g>
<path d="M240 130 H290" stroke="#5eead4" stroke-width="2"/>
<!-- Eval points -->
<g class="sc-in" style="--d:.18s">
<rect x="300" y="40" width="70" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="335" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P(0)</text>
<rect x="385" y="40" width="70" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="420" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P(1)</text>
<rect x="470" y="40" width="70" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="505" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P(2)</text>
<rect x="555" y="40" width="70" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="590" y="73" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">P(3)</text>
<!-- missing -->
<rect x="385" y="130" width="70" height="55" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="5 3"/>
<text x="420" y="163" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">P(4)</text>
<text x="420" y="210" text-anchor="middle" fill="#fb7185" style="font-size:11px" font-weight="700">missing</text>
<rect x="470" y="130" width="70" height="55" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-dasharray="5 3"/>
<text x="505" y="163" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">P(5)</text>
<text x="505" y="210" text-anchor="middle" fill="#fb7185" style="font-size:11px" font-weight="700">missing</text>
</g>
<path d="M650 100 H700" stroke="#34d399" stroke-width="2"/>
<!-- Result -->
<g class="sc-in" style="--d:.32s">
<rect x="710" y="70" width="180" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="800" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Any 4 points</text>
<text x="800" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">reconstruct it</text>
</g>
<text x="460" y="270" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Evaluate at P(0) … P(5) · conceptual illustration · finite-field arithmetic in real systems</text>
</svg>
<!--
<div dir="rtl" lang="fa">

در این مثال مفهومی، چهار مقدار ⁨[3, 7, 2, 5]⁩ ضریب‌های یک چندجمله‌ای درجهٔ سه هستند. چندجمله‌ای را در شش نقطه ⁨P(0)⁩ تا ⁨P(5)⁩ ارزیابی و ذخیره می‌کنیم. اگر دو نقطه گم شود، چهار نقطهٔ باقی‌مانده چندجمله‌ای—و در نتیجه مقادیر اصلی—را برمی‌گردانند.

این شکل هندسی یا محاسبهٔ عدد صحیح معمولی نیست؛ پیاده‌سازی واقعی روی حساب میدان متناهی روی بایت‌ها کار می‌کند. همچنین این شش نقطهٔ ارزیابی لزوماً همان ⁨data shard⁩های سیستماتیک در کدهای تولیدی نیستند—فقط شهود بازسازی است. حالا به مسیر نوشتن واقعی یک فایل می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Write Path
---

<div class="sc-kicker">Writing a 60 MB File</div>

# 6+3 Write Path

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<!-- pipeline -->
<g class="sc-in" style="--d:.06s">
<rect x="20" y="40" width="150" height="90" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
<text x="95" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">60 MB file</text>
<text x="95" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">split</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M180 85 H215" stroke="#5eead4" stroke-width="2"/>
<rect x="220" y="40" width="160" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2"/>
<text x="300" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">6 × 10 MB data</text>
<text x="300" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">encode</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M390 85 H425" stroke="#a78bfa" stroke-width="2"/>
<rect x="430" y="40" width="170" height="90" rx="12" fill="rgba(167,139,250,0.16)" stroke="#a78bfa" stroke-width="2"/>
<text x="515" y="75" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">+ 3 × 10 MB parity</text>
<text x="515" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">place</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M610 85 H645" stroke="#f4c14a" stroke-width="2"/>
<rect x="650" y="40" width="240" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="770" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">9 separate servers</text>
<text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">locations + checksums</text>
</g>
<!-- bottom stats -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="120" y="175" width="280" height="70" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="260" y="205" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">90 MB stored</text>
<text x="260" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">vs 180 MB for 3× replication</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="460" y="175" width="340" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="630" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Record metadata</text>
<text x="630" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shard locations · checksums · layout</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

از فایل شصت مگابایتی شروع کنید. با کلیک اول شش قطعهٔ ده مگابایتی ظاهر می‌شود؛ کلیک دوم سه پاریتی ده مگابایتی را اضافه می‌کند؛ کلیک سوم هر ⁨shard⁩ را روی سرور جدا می‌گذارد. کلیک چهارم هزینه را نشان می‌دهد: نود مگابایت ذخیره‌شده در برابر صد و هشتاد مگابایت برای سه کپی کامل.

با کلیک پنجم متادیتا محل ⁨shard⁩ها و ⁨checksum⁩ها را ثبت می‌کند. پخش روی سرورهای جدا مهم است: اگر چند ⁨shard⁩ روی یک ماشین باشند، یک خرابی چند قطعه را با هم می‌برد. در اسلاید بعد هزینهٔ خودِ نوشتن را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Write Cost
---

<div class="sc-kicker">The Cost of Writes</div>

# Parity Is Not Free

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card" style="padding: 0.85rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.1rem 0.45rem">3× Replication</div>
<svg viewBox="0 0 400 120" class="sc-svg mt-3">
<rect x="20" y="30" width="80" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="60" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Write</text>
<path d="M110 55 H145" stroke="#93a6bd" stroke-width="2"/>
<rect x="150" y="20" width="60" height="36" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="180" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">A</text>
<rect x="230" y="20" width="60" height="36" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="260" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">B</text>
<rect x="310" y="20" width="60" height="36" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="340" y="43" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">C</text>
<text x="200" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">touch 3 servers</text>
</svg>
</div>
<div class="sc-card" style="padding: 0.85rem; border-color: rgba(167,139,250,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.1rem 0.45rem; border-color: rgba(167,139,250,0.5); color:#ddd6fe">6+3 Erasure Coding</div>
<svg viewBox="0 0 420 120" class="sc-svg mt-3">
<rect x="10" y="30" width="70" height="50" rx="10" fill="rgba(167,139,250,0.16)" stroke="#a78bfa"/>
<text x="45" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">Encode</text>
<path d="M90 55 H115" stroke="#93a6bd" stroke-width="2"/>
<rect x="120" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="152" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="184" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="216" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="248" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="280" y="25" width="28" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="312" y="25" width="28" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<rect x="344" y="25" width="28" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<rect x="376" y="25" width="28" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<text x="210" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">touch 9 servers</text>
</svg>
</div>
</div>
<div class="sc-grid-3 mt-3" style="gap: 0.55rem">
<div class="sc-card" style="padding: 0.5rem 0.7rem; text-align: center">
<div style="font-size: 0.82rem; color:#eaf0f8; font-weight:700">Encode on write</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.7rem; text-align: center">
<div style="font-size: 0.82rem; color:#eaf0f8; font-weight:700">Partial updates recompute parity</div>
</div>
<div class="sc-card gold" style="padding: 0.5rem 0.7rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Best for rarely changing data</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پاریتی رایگان نیست. روی نوشتن باید ⁨encode⁩ کنید و به‌جای سه سرور، معمولاً نُه سرور را لمس کنید—کار ⁨CPU⁩ و شبکه بیشتر می‌شود. اگر فقط بخشی از آبجکت عوض شود، پاریتی هم باید دوباره محاسبه شود؛ سیستم‌های مختلف این به‌روزرسانی جزئی را یکسان پیاده نمی‌کنند.

به‌همین دلیل ⁨erasure coding⁩ برای داده‌هایی که کمتر تغییر می‌کنند مناسب‌تر است: آرشیو، بکاپ، رسانهٔ سرد. داده‌های پرتغییر و داغ اغلب با رپلیکیشن ساده‌تر مدیریت می‌شوند. حالا سراغ خواندن سالم می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Healthy Reads
---

<div class="sc-kicker">Healthy Reads</div>

# Read Plain Data Shards

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="100" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="110" y="130" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Metadata</text>
<text x="110" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lookup D1–D6</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M200 135 H240" stroke="#5eead4" stroke-width="2"/>
<!-- six data shards -->
<rect x="250" y="30" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="277" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D1</text>
<rect x="315" y="30" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="342" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D2</text>
<rect x="380" y="30" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="407" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D3</text>
<rect x="250" y="95" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="277" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D4</text>
<rect x="315" y="95" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="342" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D5</text>
<rect x="380" y="95" width="55" height="45" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="407" y="123" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D6</text>
<!-- parity greyed -->
<rect x="250" y="170" width="55" height="40" rx="8" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c"/>
<text x="277" y="195" text-anchor="middle" fill="#6d829b" style="font-size:11px">P1</text>
<rect x="315" y="170" width="55" height="40" rx="8" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c"/>
<text x="342" y="195" text-anchor="middle" fill="#6d829b" style="font-size:11px">P2</text>
<rect x="380" y="170" width="55" height="40" rx="8" fill="rgba(42,63,92,0.4)" stroke="#2a3f5c"/>
<text x="407" y="195" text-anchor="middle" fill="#6d829b" style="font-size:11px">P3</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M445 100 H490" stroke="#5eead4" stroke-width="2"/>
<rect x="500" y="70" width="140" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="570" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Join</text>
<text x="570" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">no decoding</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M650 110 H690" stroke="#34d399" stroke-width="2"/>
<rect x="700" y="70" width="190" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="795" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Original file</text>
<text x="795" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">systematic code</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در کد ⁨systematic⁩، ⁨data shard⁩ها خودِ دادهٔ اصلی را نگه می‌دارند. از متادیتا شروع کنید؛ با کلیک اول ⁨D1⁩ تا ⁨D6⁩ را موازی بخوانید—پاریتی‌ها خاکستری می‌مانند چون لازم نیستند. کلیک دوم ⁨Join⁩ بدون ⁨decode⁩ است؛ کلیک سوم فایل اصلی را برمی‌گرداند.

این نکته مهم است: برخلاف تصور رایج، هر خواندنی در ⁨erasure coding⁩ لزوماً دیکد نمی‌شود. پاریتی برای خرابی و تعمیر است؛ مسیر عادی فقط دادهٔ خام را می‌آورد. وقتی یک ⁨shard⁩ داده غایب یا کند باشد، داستان عوض می‌شود.

</div>
-->

---
layout: default
class: sc
section: Degraded Reads
---

<div class="sc-kicker">Degraded Reads and Tail Latency</div>

# One Missing or Slow Server Changes the Read

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card bad" style="padding: 0.75rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Failed data shard</div>
<svg viewBox="0 0 400 140" class="sc-svg mt-2">
<rect x="10" y="20" width="40" height="36" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-dasharray="4 3"/>
<text x="30" y="43" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">D?</text>
<rect x="60" y="20" width="40" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<rect x="110" y="20" width="40" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<rect x="160" y="20" width="40" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<rect x="210" y="20" width="40" height="36" rx="6" fill="rgba(167,139,250,0.2)" stroke="#a78bfa"/>
<rect x="260" y="20" width="40" height="36" rx="6" fill="rgba(167,139,250,0.2)" stroke="#a78bfa"/>
<text x="200" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="600">Fetch any 6 survivors → decode</text>
<text x="200" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">degraded read during failure</text>
</svg>
</div>
<div class="sc-card" style="padding: 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Slow server · no failure</div>
<svg viewBox="0 0 400 140" class="sc-svg mt-2">
<rect x="40" y="20" width="50" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<rect x="100" y="20" width="50" height="36" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a"/>
<text x="125" y="43" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">slow</text>
<rect x="160" y="20" width="50" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<rect x="220" y="20" width="50" height="36" rx="6" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="200" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="600">Wait for k results</text>
<text x="200" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or hedge: extra requests · replicate hot data</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو سناریوی متفاوت: اول، یک ⁨data shard⁩ واقعاً غایب است—هر شش ⁨shard⁩ سالم را می‌گیرید و دیکد می‌کنید؛ این ⁨degraded read⁩ است. دوم، سروری کند است ولی خراب نیست—ممکن است منتظر رسیدن ⁨k⁩ پاسخ بمانید و دم تأخیر یا ⁨tail latency⁩ بلند شود.

کاهش‌دهنده‌ها: درخواست‌های اضافی به ⁨shard⁩های دیگر، یا رپلیکیت‌کردن داغ‌ترین داده‌ها. دیکد، شبکهٔ بیشتر، یا انتظار، همگی می‌توانند خواندن را کندتر از مسیر سالم کنند. بعد سراغ مقایسهٔ ظرفیت و تحمل خرابی می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Capacity vs. Failure Tolerance</div>

# Compare the Schemes

<div class="mt-2 flex flex-col gap-2">
<div class="sc-card" style="padding: 0.55rem 0.9rem; display:flex; align-items:center; gap:1rem">
<div style="width:9.5rem; font-weight:700; color:#bae6fd; font-size:0.88rem">3× replication</div>
<div style="flex:1; height:14px; border-radius:6px; background:rgba(125,211,252,0.15); overflow:hidden"><div style="width:100%; height:100%; background:#7dd3fc; border-radius:6px; opacity:0.85"></div></div>
<div style="width:15rem; text-align:right; font-size:0.78rem; color:#93a6bd"><b style="color:#eaf0f8">3.0×</b> · 200% extra · 2 lost copies</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.9rem; display:flex; align-items:center; gap:1rem">
<div style="width:9.5rem; font-weight:700; color:#99f6e4; font-size:0.88rem">4+2</div>
<div style="flex:1; height:14px; border-radius:6px; background:rgba(94,234,212,0.12); overflow:hidden"><div style="width:50%; height:100%; background:#5eead4; border-radius:6px"></div></div>
<div style="width:15rem; text-align:right; font-size:0.78rem; color:#93a6bd"><b style="color:#eaf0f8">1.5×</b> · 50% extra · any 2 shards</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.9rem; display:flex; align-items:center; gap:1rem; border-color: rgba(244,193,74,0.45)">
<div style="width:9.5rem; font-weight:700; color:#fde68a; font-size:0.88rem">6+3</div>
<div style="flex:1; height:14px; border-radius:6px; background:rgba(244,193,74,0.12); overflow:hidden"><div style="width:50%; height:100%; background:#f4c14a; border-radius:6px"></div></div>
<div style="width:15rem; text-align:right; font-size:0.78rem; color:#93a6bd"><b style="color:#eaf0f8">1.5×</b> · 50% extra · any 3 shards</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.9rem; display:flex; align-items:center; gap:1rem">
<div style="width:9.5rem; font-weight:700; color:#ddd6fe; font-size:0.88rem">10+4</div>
<div style="flex:1; height:14px; border-radius:6px; background:rgba(167,139,250,0.12); overflow:hidden"><div style="width:46.7%; height:100%; background:#a78bfa; border-radius:6px"></div></div>
<div style="width:15rem; text-align:right; font-size:0.78rem; color:#93a6bd"><b style="color:#eaf0f8">1.4×</b> · 40% extra · any 4 shards</div>
</div>
</div>
<div class="mt-3 flex gap-3 justify-center">
<span class="sc-chip teal sc-mono" style="font-size: 0.7rem; padding: 0.12rem 0.55rem">Storage multiplier = (k+m)/k</span>
<span class="sc-chip gold sc-mono" style="font-size: 0.7rem; padding: 0.12rem 0.55rem">Extra storage = m/k</span>
</div>
<!--
<div dir="rtl" lang="fa">

ضریب ذخیره ⁨(k+m)/k⁩ و فضای اضافه ⁨m/k⁩ است. رپلیکیشن سه‌گانه سه برابر فضا می‌خواهد و تا دو کپی ازدست‌رفته را—با فرض قرارگیری مناسب—تحمل می‌کند. ⁨4+2⁩ و ⁨6+3⁩ هر دو ۱.۵ برابر‌اند، ولی ⁨6+3⁩ تا سه ⁨shard⁩ را تحمل می‌کند. ⁨10+4⁩ حدود ۱.۴ برابر با چهل درصد اضافه است و تا چهار ⁨shard⁩.

بالا بردن ⁨k⁩ سربار را کم می‌کند اما برای تعمیر استاندارد باید ⁨shard⁩های بیشتری خوانده شود؛ بالا بردن ⁨m⁩ حفاظت را زیاد می‌کند ولی نوشتن و فضا را سنگین‌تر می‌کند. تحمل از دست رفتن ⁨shard⁩ با تحمل از دست رفتن کپی کامل یکی نیست—هر دو به فرض‌های ⁨placement⁩ وابسته‌اند.

</div>
-->

---
layout: default
class: sc
section: Repair Cost
---

<div class="sc-kicker">Why Repair Costs More</div>

# One Lost Shard: 1 Read vs. 6 Reads

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card good" style="padding: 0.8rem">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Replication repair</div>
<svg viewBox="0 0 400 160" class="sc-svg mt-2">
<rect x="30" y="30" width="100" height="55" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4"/>
<text x="80" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">1 surviving</text>
<text x="80" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">copy</text>
<path d="M140 58 H190" stroke="#34d399" stroke-width="2"/>
<rect x="200" y="30" width="100" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="250" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">write 1</text>
<text x="200" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:22px" font-weight="800">1 read</text>
</svg>
</div>
<div class="sc-card" style="padding: 0.8rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">6+3 repair</div>
<svg viewBox="0 0 400 160" class="sc-svg mt-2">
<rect x="15" y="20" width="36" height="32" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="55" y="20" width="36" height="32" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="95" y="20" width="36" height="32" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="135" y="20" width="36" height="32" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="175" y="20" width="36" height="32" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="215" y="20" width="36" height="32" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<path d="M140 60 V85" stroke="#fb7185" stroke-width="2"/>
<rect x="90" y="90" width="100" height="36" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="140" y="113" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">decode → write 1</text>
<text x="200" y="150" text-anchor="middle" fill="#fecaca" style="font-size:22px" font-weight="800">6 reads</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این‌جا هزینهٔ تعمیر یک ⁨shard⁩ روشن می‌شود. در رپلیکیشن یک کپی سالم می‌خوانید و یک جایگزین می‌نویسید. در ⁨6+3⁩ برای بازسازی همان یک ⁨shard⁩ باید شش ⁨shard⁩ سالم بخوانید، دیکد کنید، و یکی بنویسید.

پس حتی وقتی ⁨erasure coding⁩ ظرفیت را ذخیره می‌کند، تعمیر یک قطعه دادهٔ خواندنی بیشتری روی شبکه جابه‌جا می‌کند. در مقیاس کلاستر، همین تفاوت ترافیک تعمیر را به مسئلهٔ عملیاتی تبدیل می‌کند—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Repair Is an Operational Priority</div>

# Repair Quickly, Protect User Traffic

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<!-- cluster band -->
<g class="sc-in" style="--d:.08s">
<rect x="60" y="30" width="800" height="100" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="2"/>
<text x="460" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700" letter-spacing="1">CLUSTER BANDWIDTH</text>
<!-- foreground -->
<rect x="100" y="80" width="320" height="28" rx="6" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<text x="260" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Foreground requests</text>
<!-- repair -->
<rect x="440" y="80" width="360" height="28" rx="6" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/>
<text x="620" y="99" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Background repair</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="60" y="160" width="250" height="90" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="185" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Server failure</text>
<text x="185" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">many shards to rebuild</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="335" y="160" width="250" height="90" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Rate-limit repair</text>
<text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">protect live traffic</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="610" y="160" width="250" height="90" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="735" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Prioritize at-risk stripes</text>
<text x="735" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. 2 of 3 spares already gone</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

نوار پهنای باند از ابتدا رقابت ترافیک کاربر و تعمیر پس‌زمینه را نشان می‌دهد. با کلیک اول خرابی سرور و حجم ⁨shard⁩های نیازمند بازسازی را ببینید؛ کلیک دوم ⁨rate-limit⁩ تعمیر را برای حفظ ترافیک زنده می‌آورد؛ کلیک سوم اولویت‌دادن به ⁨stripe⁩های در خطر را اضافه می‌کند—مثلاً نواری که از سه ⁨spare⁩اش دو تا را از دست داده.

اگر تعمیر را بی‌مهار باز کنید طوفان تعمیر سرویس را خفه می‌کند؛ اگر خیلی آهسته بروید پنجرهٔ خطر طولانی می‌ماند. ظرفیت ذخیره‌شده فقط وقتی امن است که افزونگی به‌موقع برگردد.

</div>
-->

---
layout: default
class: sc
section: Object Size
---

<div class="sc-kicker">Compute and Small Objects</div>

# Savings Depend on Object Size

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card" style="padding: 0.75rem">
<div class="sc-chip teal" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Large object</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<rect x="20" y="40" width="360" height="50" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="200" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Big payload amortizes shard overhead</text>
<rect x="40" y="110" width="50" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="100" y="110" width="50" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="160" y="110" width="50" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="220" y="110" width="50" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<rect x="280" y="110" width="50" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
</svg>
</div>
<div class="sc-card" style="padding: 0.75rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Tiny objects</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<rect x="30" y="25" width="40" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="80" y="25" width="40" height="28" rx="5" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="130" y="25" width="40" height="28" rx="5" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<text x="200" y="80" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">metadata + writes + requests</text>
<text x="200" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">fixed per-shard cost dominates</text>
<text x="200" y="135" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="600">replicate small · or pack first</text>
</svg>
</div>
</div>
<div class="sc-grid-3 mt-3" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.5rem 0.65rem; text-align:center"><div style="font-size:0.8rem; font-weight:700">Encode writes</div></div>
<div class="sc-card" style="padding: 0.5rem 0.65rem; text-align:center"><div style="font-size:0.8rem; font-weight:700">Decode degraded reads & repairs</div></div>
<div class="sc-card gold" style="padding: 0.5rem 0.65rem; text-align:center; background:rgba(244,193,74,0.08); border-color:rgba(244,193,74,0.4)"><div style="font-size:0.8rem; color:#fde68a; font-weight:700">CPU work remains even when optimized</div></div>
</div>
<!--
<div dir="rtl" lang="fa">

حتی با کتابخانه‌های بهینه‌ای مثل ⁨Intel ISA-L⁩، کار ⁨CPU⁩ برای ⁨encode⁩ روی نوشتن و ⁨decode⁩ روی خواندن تخریب‌شده و تعمیر وجود دارد. برای آبجکت‌های بزرگ این هزینه سرشکن می‌شود.

ولی برای فایل‌های خیلی کوچک، هزینهٔ ثابت هر ⁨shard⁩—متادیتا، نوشتن‌های جدا، درخواست‌های شبکه—ممکن است از صرفه‌جویی ظرفیت بیشتر شود. گزینه‌ها: آبجکت‌های کوچک را رپلیکیت کنید، یا قبل از کدگذاری چندتایی‌شان را در یک بسته جمع کنید. اندازهٔ آبجکت بخشی از تصمیم معماری است، نه جزئیات فرعی.

</div>
-->

---
layout: default
class: sc
section: LRC
---

<div class="sc-kicker">Local Reconstruction Codes</div>

# Repair Locally

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<!-- Group 1 -->
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="420" height="130" rx="14" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="1.5"/>
<text x="40" y="45" fill="#99f6e4" style="font-size:12px" font-weight="700">Group 1</text>
<rect x="40" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="61" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D1</text>
<rect x="92" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="113" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D2</text>
<!-- D3 highlighted -->
<rect x="144" y="60" width="42" height="36" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-width="2"/>
<text x="165" y="83" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">D3</text>
<rect x="196" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="217" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D4</text>
<rect x="248" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="269" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D5</text>
<rect x="300" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="321" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D6</text>
<rect x="360" y="60" width="55" height="36" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2"/>
<text x="387" y="83" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">LP1</text>
<text x="230" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local parity</text>
</g>
<!-- Group 2 -->
<g v-click class="sc-in" style="--d:.08s">
<rect x="480" y="20" width="420" height="130" rx="14" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="1.5"/>
<text x="500" y="45" fill="#99f6e4" style="font-size:12px" font-weight="700">Group 2</text>
<rect x="500" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="521" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D7</text>
<rect x="552" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="573" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D8</text>
<rect x="604" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="625" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D9</text>
<rect x="656" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="677" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D10</text>
<rect x="708" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="729" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D11</text>
<rect x="760" y="60" width="42" height="36" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="781" y="83" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">D12</text>
<rect x="820" y="60" width="55" height="36" rx="6" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2"/>
<text x="847" y="83" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">LP2</text>
</g>
<!-- Global parity -->
<g v-click class="sc-in" style="--d:.08s">
<rect x="250" y="175" width="100" height="50" rx="10" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" stroke-width="2"/>
<text x="300" y="205" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">GP1</text>
<rect x="570" y="175" width="100" height="50" rx="10" fill="rgba(167,139,250,0.2)" stroke="#a78bfa" stroke-width="2"/>
<text x="620" y="205" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">GP2</text>
<text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">2 global parity</text>
</g>
<!-- Repair callout -->
<g v-click class="sc-in" style="--d:.1s">
<rect x="200" y="245" width="520" height="42" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="272" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">D3 repair: 5 peer data + 1 local parity = 6 reads</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Local Reconstruction Codes⁩ را با کلیک‌ها بسازید. گروه اول با پاریتی محلی از ابتدا دیده می‌شود—⁨D3⁩ قرمز است چون قرار است تعمیر شود. کلیک اول گروه دوم و ⁨LP2⁩ را می‌آورد؛ کلیک دوم دو پاریتی سراسری ⁨GP1⁩ و ⁨GP2⁩ را اضافه می‌کند.

با کلیک سوم هزینهٔ تعمیر روشن می‌شود: برای ⁨D3⁩ فقط پنج همسایهٔ داده به‌علاوهٔ پاریتی محلی همان گروه—شش خواندن، نه دوازده. در مثال استاندارد ⁨RS(12+4)⁩ تعمیر تک‌قطعه معمولاً دوازده خواندن می‌خواهد. اسلاید بعد مصالحه را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: LRC Trade-off
---

<div class="sc-kicker">The LRC Trade-off</div>

# Same Overhead, Different Guarantees

<div class="flex flex-col gap-3 mt-3">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="flex items-center justify-between gap-4 flex-wrap">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.12rem 0.5rem">RS(12+4)</div>
<div style="font-size: 0.9rem; color:#eaf0f8; font-weight:600">16 total · 33% extra</div>
<div style="font-size: 0.9rem; color:#fecaca; font-weight:700">12 repair reads</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700">any 4 losses</div>
</div>
</div>
<div class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="flex items-center justify-between gap-4 flex-wrap">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.12rem 0.5rem">LRC(12 + 2 local + 2 global)</div>
<div style="font-size: 0.9rem; color:#eaf0f8; font-weight:600">16 total · 33% extra</div>
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:700">6 single-data-shard repair reads</div>
<div style="font-size: 0.9rem; color:#fde68a; font-weight:700">not every 4-loss combination</div>
</div>
</div>
</div>
<div class="sc-card mt-3" style="padding: 0.7rem 1rem; text-align:center; background: rgba(251,113,133,0.08); border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.88rem; color:#fecaca; font-weight:700">LRC does not keep Reed–Solomon’s any-four-shards guarantee</div>
</div>
<!--
<div dir="rtl" lang="fa">

هر دو طرح شانزده قطعه و حدود سی‌وسه درصد فضای اضافه‌اند. تفاوت در تعمیر و ضمانت است: ⁨RS(12+4)⁩ هر چهار خرابی را—با فرض مناسب—پوشش می‌دهد ولی تعمیر تک‌قطعه دوازده خواندن می‌خواهد. این ⁨LRC⁩ تعمیر تک‌داده را به شش خواندن می‌رساند، اما هر ترکیب چهار ازدست‌رفته را زنده نگه نمی‌دارد.

صریح بگوییم: این طراحی ⁨LRC⁩ وعدهٔ «هر چهار ⁨shard⁩»ی ⁨Reed–Solomon⁩ را نگه نمی‌دارد. منبع الگوهای شکست خاص را فهرست نکرده؛ پس روی اصل مصالحه می‌مانیم—تعمیر ارزان‌تر در برابر ضمانت ضعیف‌تر در بعضی ترکیب‌های چهارتایی.

</div>
-->

---
layout: default
class: sc
section: Placement
---

<div class="sc-kicker">Placement Across Failure Domains</div>

# A Code Is Only as Safe as Its Placement

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<!-- hierarchy -->
<g class="sc-in" style="--d:.06s">
<text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Disk → server → rack → availability zone</text>
</g>
<!-- Zone A -->
<g class="sc-in" style="--d:.14s">
<rect x="30" y="50" width="270" height="180" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2"/>
<text x="165" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Zone A</text>
<rect x="55" y="105" width="60" height="50" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="85" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D1</text>
<rect x="135" y="105" width="60" height="50" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="165" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D2</text>
<rect x="215" y="105" width="60" height="50" rx="8" fill="rgba(167,139,250,0.22)" stroke="#a78bfa"/>
<text x="245" y="135" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">P1</text>
<text x="165" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">3 shards</text>
</g>
<!-- Zone B offline -->
<g class="sc-in" style="--d:.22s">
<rect x="325" y="50" width="270" height="180" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4"/>
<text x="460" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Zone B · offline</text>
<rect x="350" y="105" width="60" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" opacity="0.5"/>
<text x="380" y="135" text-anchor="middle" fill="#fb7185" style="font-size:12px" font-weight="800">D3</text>
<rect x="430" y="105" width="60" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" opacity="0.5"/>
<text x="460" y="135" text-anchor="middle" fill="#fb7185" style="font-size:12px" font-weight="800">D4</text>
<rect x="510" y="105" width="60" height="50" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" opacity="0.5"/>
<text x="540" y="135" text-anchor="middle" fill="#fb7185" style="font-size:12px" font-weight="800">P2</text>
<line x1="360" y1="70" x2="550" y2="210" stroke="#fb7185" stroke-width="2" opacity="0.35"/>
<line x1="550" y1="70" x2="360" y2="210" stroke="#fb7185" stroke-width="2" opacity="0.35"/>
</g>
<!-- Zone C -->
<g class="sc-in" style="--d:.3s">
<rect x="620" y="50" width="270" height="180" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2"/>
<text x="755" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Zone C</text>
<rect x="645" y="105" width="60" height="50" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="675" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D5</text>
<rect x="725" y="105" width="60" height="50" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<text x="755" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D6</text>
<rect x="805" y="105" width="60" height="50" rx="8" fill="rgba(167,139,250,0.22)" stroke="#a78bfa"/>
<text x="835" y="135" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">P3</text>
<text x="755" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">3 shards</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="200" y="250" width="520" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="460" y="276" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Lose 1 zone → 6 shards remain · rebuild from survivors</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

کد فقط به اندازهٔ ⁨placement⁩اش امن است. اگر هر نُه ⁨shard⁩ روی یک سرور باشند، یک خرابی همه‌چیز را می‌برد. سلسله‌مراتب دامنهٔ خرابی از دیسک تا سرور، رک و ⁨availability zone⁩ می‌رود.

در مثال ⁨6+3⁩ روی سه زون، سه ⁨shard⁩ در هر زون می‌گذاریم. اگر یک زون کامل از دست برود، شش ⁨shard⁩ می‌ماند و داده بازسازی می‌شود. هزینهٔ ممکن: تأخیر و ترافیک بین زون‌ها هنگام خواندن تخریب‌شده یا تعمیر. قرارگیری درست بخشی از طراحی است، نه جزئیات پیاده‌سازی.

</div>
-->

---
layout: default
class: sc
section: System Reality
---

<div class="sc-kicker">Correlated Failures and Metadata</div>

# The Math Is Not the Whole System

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card bad" style="padding: 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.08rem 0.4rem">Correlated failures</div>
<svg viewBox="0 0 400 140" class="sc-svg mt-2">
<rect x="40" y="20" width="140" height="90" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="110" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Rack power</text>
<text x="110" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">firmware batch bug</text>
<text x="110" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">software corruption</text>
<rect x="220" y="35" width="140" height="60" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="290" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Many shards at once</text>
</svg>
</div>
<div class="sc-card" style="padding: 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.08rem 0.4rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Protect metadata</div>
<svg viewBox="0 0 400 140" class="sc-svg mt-2">
<rect x="40" y="30" width="150" height="80" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="115" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Metadata index</text>
<text x="115" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:11px">locations · checksums</text>
<path d="M200 70 H240" stroke="#5eead4" stroke-width="2"/>
<rect x="250" y="25" width="50" height="35" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="310" y="25" width="50" height="35" rx="6" fill="rgba(94,234,212,0.2)" stroke="#5eead4"/>
<rect x="250" y="75" width="50" height="35" rx="6" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
<rect x="310" y="75" width="50" height="35" rx="6" fill="rgba(167,139,250,0.25)" stroke="#a78bfa"/>
</svg>
</div>
</div>
<div class="sc-card mt-3" style="padding: 0.55rem 0.9rem; text-align:center">
<div style="font-size: 0.85rem; color:#eaf0f8; font-weight:600">Placement + backups + versioning + cross-region copies</div>
</div>
<!--
<div dir="rtl" lang="fa">

ریاضیات کد همهٔ سیستم نیست. خرابی‌ها می‌توانند هم‌بسته باشند: قطع برق رک، یک بچ درایو با باگ ⁨firmware⁩، یا فساد نرم‌افزاری که چند ماشین را با هم می‌زند. در این حالت فرض استقلال ⁨shard⁩ها می‌شکند.

متادیتایی که محل ⁨shard⁩ها و ⁨checksum⁩ها را نگه می‌دارد حیاتی است—بدون آن قطعات روی دیسک بی‌فایده‌اند. خودِ این ایندکس اغلب با رپلیکیشن یا ذخیره‌گاه مبتنی بر اجماع محافظت می‌شود. در کنار کدگذاری، ⁨placement⁩، بکاپ، نسخه‌بندی و کپی بین‌منطقه‌ای لایه‌های واقعی دوام‌اند؛ تحمل نظری ⁨shard⁩ به‌تنهایی دوام کمیّی دنیای واقعی را تضمین نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Hot / Cold
---

<div class="sc-kicker">Hot and Cold Data</div>

# Use Both Approaches

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<!-- lifecycle arrow -->
<defs>
<marker id="life-a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#5eead4"/></marker>
</defs>
<g class="sc-in" style="--d:.08s">
<rect x="40" y="70" width="220" height="120" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
<text x="150" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Hot / new</text>
<text x="150" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">replication</text>
<text x="150" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">frequent reads · changes</text>
</g>
<path d="M280 130 H340" stroke="#5eead4" stroke-width="2.5" marker-end="url(#life-a)"/>
<g class="sc-in" style="--d:.18s">
<rect x="350" y="70" width="220" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="460" y="115" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Background</text>
<text x="460" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">conversion</text>
<text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">encode safely first</text>
</g>
<path d="M590 130 H650" stroke="#5eead4" stroke-width="2.5" marker-end="url(#life-a)"/>
<g class="sc-in" style="--d:.28s">
<rect x="660" y="70" width="220" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
<text x="770" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Warm / cold</text>
<text x="770" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">erasure coding</text>
<text x="770" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">capacity savings</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="160" y="220" width="600" height="42" rx="10" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="247" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Remove extra replicas only after safe encoding</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

در عمل هر دو رویکرد با هم زندگی می‌کنند. دادهٔ داغ و جدید—خواندن و تغییر زیاد—با رپلیکیشن ساده‌تر است. وقتی داده گرم یا سرد شد، در پس‌زمینه به ⁨erasure coding⁩ تبدیل می‌شود تا ظرفیت ذخیره شود.

قانون ایمنی: کپی‌های اضافه را فقط بعد از این‌که کدگذاری با موفقیت تمام و تأیید شد حذف کنید. منبع به ⁨Facebook f4⁩ اشاره می‌کند که برای عکس‌های قدیمی‌تر و دادهٔ گرم از ⁨erasure coding⁩ استفاده می‌کند. انتخاب باید با ویژگی بار کاری جور باشد، نه با مد روز یک تکنیک.

</div>
-->

---
layout: default
class: sc
section: Systems
---

<div class="sc-kicker">Where the Idea Appears</div>

# Storage Systems and RAID

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip" style="font-size: 0.6rem; padding: 0.08rem 0.4rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Cloud object storage</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.4">S3 · Azure Blob Storage · Google Cloud Storage</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.6rem; padding: 0.08rem 0.4rem">HDFS</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.4">Per-directory erasure-coding policy</div>
<div class="mt-2 sc-mono" style="font-size: 0.85rem; color:#fde68a; font-weight:700">RS-6-3-1024k</div>
<div class="sc-card-sub" style="font-size: 0.75rem">6 data · 3 parity · 1024 KB cell</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.6rem; padding: 0.08rem 0.4rem">Ceph · MinIO</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.4">Ceph: erasure-coded pools</div>
<div class="sc-card-sub" style="font-size: 0.82rem; line-height: 1.4">MinIO: drives and servers</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(167,139,250,0.4)">
<div class="sc-chip" style="font-size: 0.6rem; padding: 0.08rem 0.4rem; border-color: rgba(167,139,250,0.5); color:#ddd6fe">RAID</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.4">RAID 5: one parity / one disk failure</div>
<div class="sc-card-sub" style="font-size: 0.82rem; line-height: 1.4">RAID 6: two parity / two disk failures</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این‌ها نمونه‌های نام‌برده در منبع‌اند، نه فهرست کامل بازار. ارائه‌دهندگان ابری معمولاً هدف دوام، کلاس ذخیره و گزینه‌های قرارگیری را نشان می‌دهند، نه طرح دقیق کدگذاری داخلی را.

در ⁨HDFS⁩ سیاست در سطح دایرکتوری تنظیم می‌شود؛ نام ⁨RS-6-3-1024k⁩ یعنی شش واحد داده، سه واحد پاریتی، و سلول ۱۰۲۴ کیلوبایتی. ⁨Ceph⁩ استخرهای کدگذاری‌شده دارد و ⁨MinIO⁩ روی درایو و سرور کار می‌کند. ⁨RAID 5⁩ یک پاریتی و یک دیسک، ⁨RAID 6⁩ دو پاریتی و دو دیسک. دستور شِل اختراع نمی‌کنیم—فقط سیاست و معنای نام را می‌گوییم.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Choosing a Strategy</div>

# Match Protection to the Workload

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card" style="padding: 0.85rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.1rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Prefer replication</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.35rem">
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Hot data</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Small objects</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Metadata</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Low latency paths</div>
</div>
</div>
<div class="sc-card" style="padding: 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.1rem 0.5rem">Prefer erasure coding</div>
<div class="sc-list mt-2" style="font-size: 0.78rem; gap: 0.35rem">
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Large objects</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Rarely changed</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Warm / cold data</div>
<div class="item" style="font-size: 0.82rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Capacity-sensitive stores</div>
</div>
</div>
</div>
<div class="sc-card gold mt-3" style="padding: 0.55rem 0.9rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700">Evaluate storage, repair, reads, writes, and placement</div>
</div>
<!--
<div dir="rtl" lang="fa">

چارچوب انتخاب: رپلیکیشن برای دادهٔ داغ، آبجکت کوچک، متادیتا و مسیر کم‌تأخیر؛ ⁨erasure coding⁩ برای دادهٔ بزرگ، کم‌تغییر، گرم یا سرد و ذخیره‌هایی که ظرفیت مهم است—مثل بکاپ، آرشیو، رسانه و دریاچهٔ داده در منبع.

سیستم واقعی می‌تواند هر دو را با هم داشته باشد. قبل از انتخاب طرح، فضای ذخیره، هزینهٔ تعمیر، رفتار خواندن و نوشتن، و ⁨placement⁩ را با هم بسنجید. تکنیک به‌تنهایی هدف نیست؛ تطبیق با بار کاری است.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Closing Synthesis</div>

# Less Storage, More Coordination

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="flex flex-col gap-2">
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.9rem; font-weight:700; color:#eaf0f8">k data + m parity</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem">
<div style="font-size: 0.9rem; font-weight:700; color:#eaf0f8">Any k recover with suitable RS code</div>
</div>
<div class="sc-card gold" style="padding: 0.55rem 0.75rem; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.9rem; font-weight:700; color:#fde68a">6+3: 1.5× storage, up to 3 lost shards</div>
</div>
<div class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.9rem; font-weight:700; color:#fecaca">Repair and placement matter</div>
</div>
</div>
<div>
<svg viewBox="0 0 420 240" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="55" height="40" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="47" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D1</text>
<rect x="85" y="20" width="55" height="40" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-dasharray="4 3"/>
<text x="112" y="45" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">D2</text>
<rect x="150" y="20" width="55" height="40" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="177" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D3</text>
<rect x="215" y="20" width="55" height="40" rx="8" fill="rgba(94,234,212,0.18)" stroke="#5eead4"/>
<text x="242" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">D4</text>
<rect x="280" y="20" width="55" height="40" rx="8" fill="rgba(167,139,250,0.2)" stroke="#a78bfa"/>
<text x="307" y="45" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">P1</text>
<rect x="345" y="20" width="55" height="40" rx="8" fill="rgba(167,139,250,0.2)" stroke="#a78bfa"/>
<text x="372" y="45" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="800">P2</text>
</g>
<path d="M112 70 V100" stroke="#34d399" stroke-width="2"/>
<g class="sc-in" style="--d:.22s">
<rect x="70" y="105" width="140" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2"/>
<text x="140" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Repaired D2</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="180" width="340" height="45" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
<text x="210" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">Survivors rebuild the missing shard</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی مدل ذهنی: ⁨k⁩ داده به‌علاوهٔ ⁨m⁩ پاریتی؛ با کد ⁨Reed–Solomon⁩ مناسب هر ⁨k⁩ قطعه داده را برمی‌گرداند. ⁨6+3⁩ حدود ۱.۵ برابر فضا در برابر ۳ برابر رپلیکیشن می‌خواهد و تا سه ⁨shard⁩ ازدست‌رفته را—با قرارگیری درست—پوشش می‌دهد.

هزینه‌اش هماهنگی بیشتر است: تعمیر پرحجم‌تر، تأخیر خواندن در حالت تخریب، و وابستگی شدید به ⁨placement⁩. سؤال عملی برای شما: برای یک آرشیو بزرگ از فایل‌های کم‌تغییر، اول کدام طرح و کدام سؤال‌های قرارگیری را بررسی می‌کنید؟ تا ویدیوی بعد موفق باشید.

</div>
-->
