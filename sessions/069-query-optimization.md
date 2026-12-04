---
theme: default
title: Query Optimization
info: |
  Query Optimization — System Design Fundamentals, Session 69.
  A Persian-narrated educational video covering how databases run SQL,
  cost-based optimizers and statistics, finding high-total-time queries,
  reading EXPLAIN / EXPLAIN ANALYZE, indexes and covering indexes,
  sargable conditions, N+1 patterns, join algorithms, OFFSET vs keyset
  pagination, stale statistics and data skew, expensive aggregations,
  write optimization, and a repeatable measurement workflow.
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
  ogTitle: Query Optimization
  ogDescription: Execution Plans · Indexes · Query Patterns · Measurement
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 69</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Query<br><span style="color:#99f6e4">Optimization</span></h1>
<div class="mt-3 text-base muted leading-snug">Make the database do less unnecessary work</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Execution Plans</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Indexes</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Query Patterns</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Measurement</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="100" width="110" height="70" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="71" y="132" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">SQL Query</text>
<text x="71" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">intent only</text>
</g>
<ScArrow :x1="126" :y1="135" :x2="168" :y2="135" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.16s">
<ellipse cx="230" cy="135" rx="48" ry="58" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<ellipse cx="230" cy="135" rx="28" ry="34" fill="rgba(7,16,24,0.55)" stroke="#fde68a" stroke-width="1.5" />
<text x="230" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Optimize</text>
</g>
<ScArrow :x1="278" :y1="135" :x2="318" :y2="135" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.26s">
<rect x="330" y="88" width="114" height="94" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="387" y="122" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Few Rows</text>
<text x="387" y="146" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">needed result</text>
<text x="387" y="166" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">less work</text>
</g>
<ScArrow :points="[[71,170],[71,210],[387,210],[387,182]]" color="#64748b" :width="1.5" dashed />
<text x="230" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Focused work · smaller result set</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی شصت‌ونهم. موضوع امروز ⁨Query Optimization⁩ است: فهمیدن این‌که دیتابیس چطور یک ⁨Query⁩ را اجرا می‌کند و چطور می‌توان بدون اضافه‌کردن سخت‌افزار، کار غیرضروری آن را کم کرد.

روی اسلاید یک ⁨Query⁩ وارد دیتابیس می‌شود، از یک لنز بهینه‌سازی می‌گذرد، و فقط مجموعه‌ی کوچکی از ردیف‌های لازم برمی‌گردد. هدف ما همین است: دیتابیس را وادار کنیم کار کمتر و دقیق‌تری انجام دهد.

در حدود دوازده تا پانزده دقیقه ⁨Execution Plan⁩، ایندکس‌ها، الگوهای کوئری، اندازه‌گیری هزینه، ⁨N+1⁩، ⁨Pagination⁩ و بهینه‌سازی نوشتن را مرور می‌کنیم تا بهینه‌سازی را نه به‌عنوان حدس، بلکه به‌عنوان یک روند قابل تکرار ببینید.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale · Growing Tables</div>

# Same Query. More Data.

<div class="sc-lead" style="font-size: 0.86rem">Customer order-history page · still asks for 20 recent orders</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.58rem">At launch</div>
<div style="font-size: 1.55rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">A few thousand rows</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Orders table was small · page felt instant</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Later</div>
<div style="font-size: 1.55rem; color:#fecaca; font-weight:800; margin-top:0.35rem">50 million rows</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Same query · page now takes about 2 seconds</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.18s">
<rect x="20" y="18" width="520" height="58" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="280" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Huge scan / sort work across the orders table</text>
<text x="280" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">query text unchanged · data volume changed</text>
</g>
<ScArrow :x1="540" :y1="47" :x2="600" :y2="47" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.28s">
<rect x="612" y="18" width="280" height="58" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="752" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Return 20 rows</text>
<text x="752" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">~2 seconds later</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

فرض کنید یک فروشگاه اینترنتی دارید. صفحه‌ی تاریخچه‌ی سفارش مشتری در روز اول عالی بود؛ جدول سفارش‌ها فقط چند هزار ردیف داشت و صفحه فوری باز می‌شد. کد همان ⁨Query⁩ عوض نشده، اما جدول به حدود پنجاه میلیون ردیف رسیده و همان صفحه حالا حدود دو ثانیه طول می‌کشد.

نکته‌ی مهم: کاربر هنوز فقط بیست سفارش اخیر را می‌خواهد. مسئله لزوماً «کند بودن مطلق SQL» نیست؛ ممکن است حجم کاری باشد که دیتابیس برای ساخت همان پاسخ کوچک انجام می‌دهد—خواندن، فیلتر، و مرتب‌سازی روی داده‌ای خیلی بزرگ‌تر از نتیجه‌ی نهایی.

</div>
-->

---
layout: default
class: sc
section: Mindset
---

<div class="sc-kicker">Principle · Less Unnecessary Work</div>

# Optimize Before Adding More Hardware

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Expensive path</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="20" y="20" width="320" height="50" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="180" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Read 50M rows → Return 20?</text>
<text x="180" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Bigger server may help — may not fix root cause</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Better path</div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="55" y="20" width="250" height="50" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="180" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Read only what is needed</text>
<text x="180" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Optimization reduces unnecessary work</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Hardware, replicas, and caches are tools — not substitutes for efficient queries</div>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی صفحه‌ای کند می‌شود، اولین واکنش خیلی‌ها بزرگ‌ترکردن سرور، افزودن ⁨Replica⁩ یا گذاشتن ⁨Cache⁩ است. این‌ها می‌توانند کمک کنند، اما همیشه اولین پاسخ درست نیستند.

اگر ⁨Query⁩ برای بازگرداندن بیست ردیف، داده‌های بسیار زیادی را بررسی کند—مثلاً نزدیک به پنجاه میلیون ردیف—حتی سخت‌افزار قوی هم ممکن است مشکل را کامل حل نکند. بهینه‌سازی یعنی کم‌کردن کار غیرضروری: فقط آنچه لازم است خوانده شود، فیلتر شود، و برگردد. بعداً اگر هنوز ظرفیت کم بود، سراغ مقیاس سخت‌افزاری می‌روید.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Execution · Declarative SQL</div>

# How a Database Runs a Query

<div class="sc-lead" style="font-size: 0.86rem">SQL is declarative: describe <b>what</b> you want — not every execution detail</div>

<svg viewBox="0 0 920 170" class="sc-svg mt-2">
<g class="sc-in" style="--d:.05s">
<rect x="10" y="40" width="150" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="85" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Parse</text>
</g>
<ScArrow :x1="160" :y1="75" :x2="190" :y2="75" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="190" y="40" width="150" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="265" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Rewrite</text>
</g>
<ScArrow :x1="340" :y1="75" :x2="370" :y2="75" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="370" y="28" width="170" height="94" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="455" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Plan</text>
<text x="455" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">decision point</text>
</g>
<ScArrow :x1="540" :y1="75" :x2="570" :y2="75" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="570" y="40" width="150" height="70" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="645" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Execute</text>
</g>
<ScArrow :x1="720" :y1="75" :x2="750" :y2="75" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.36s">
<rect x="750" y="40" width="160" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="830" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Return</text>
<text x="830" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">rows</text>
</g>
</svg>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Same SQL text can become different execution strategies</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨SQL⁩ یک زبان ⁨Declarative⁩ است: شما نتیجه را توصیف می‌کنید، نه این‌که به دیتابیس بگویید دقیقاً چطور صفحه به صفحه دیسک را بخواند. دیتابیس خودش مراحل را انجام می‌دهد: ⁨Parse⁩ برای فهمیدن ساختار کوئری، ⁨Rewrite⁩ برای ساده‌سازی یا بازنویسی منطقی، ⁨Plan⁩ برای انتخاب برنامه‌ی اجرا، سپس ⁨Execute⁩ و در نهایت برگرداندن ردیف‌ها.

مرحله‌ی ⁨Plan⁩ نقطه‌ی تصمیم است. همان متن کوئری می‌تواند به استراتژی‌های اجرایی متفاوتی تبدیل شود؛ و کیفیت آن انتخاب، تفاوت بین پاسخ فوری و صفحه‌ی دوثانیه‌ای را رقم می‌زند.

</div>
-->

---
layout: default
class: sc
section: Optimizer
---

<div class="sc-kicker">Planner · Alternatives</div>

# The Optimizer Chooses a Plan

<div class="sc-lead" style="font-size: 0.86rem">One query · many valid plans · very different quality</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.5rem 0.65rem">
<div class="sc-list" style="gap: 0.28rem">
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.8rem">Table scan or index?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.8rem">Which table first?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.8rem">Which join algorithm?</div>
<div v-click class="item" style="padding: 0.32rem 0.5rem 0.32rem 1.55rem !important; font-size: 0.8rem">Sort rows or read in index order?</div>
</div>
</div>
<svg viewBox="0 0 420 210" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="140" y="8" width="140" height="36" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="210" y="31" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Query</text>
</g>
<ScArrow :points="[[210,44],[210,62],[80,62],[80,78]]" color="#94a3b8" :width="2" dashed />
<ScArrow :points="[[210,44],[210,78]]" color="#94a3b8" :width="2" dashed />
<ScArrow :points="[[210,44],[210,62],[340,62],[340,78]]" color="#94a3b8" :width="2" dashed />
<g class="sc-in" style="--d:.2s">
<rect x="20" y="78" width="120" height="42" rx="9" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="80" y="104" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Scan path</text>
<rect x="150" y="78" width="120" height="42" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="210" y="104" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Index path</text>
<rect x="280" y="78" width="120" height="42" rx="9" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="340" y="104" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Join / sort</text>
</g>
<ScArrow :points="[[80,120],[80,148],[210,148],[210,168]]" color="#5eead4" :width="2" flow />
<ScArrow :points="[[210,120],[210,168]]" color="#5eead4" :width="2" flow />
<ScArrow :points="[[340,120],[340,148],[210,148],[210,168]]" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.3s">
<rect x="130" y="168" width="160" height="36" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="210" y="191" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Selected Plan</text>
</g>
</svg>
</div>
<!--
<div dir="rtl" lang="fa">

بهینه‌ساز با چند برنامه‌ی اجرایی معتبر روبه‌رو است و اختلاف کیفیت آن‌ها می‌تواند بسیار زیاد باشد. تصمیم‌های رایج این‌هاست: جدول را کامل اسکن کند یا از ایندکس استفاده کند؟ در ⁨Join⁩ کدام جدول اول بیاید؟ کدام الگوریتم ⁨Join⁩؟ ردیف‌ها را جداگانه ⁨Sort⁩ کند یا از ترتیب آماده‌ی ایندکس بخواند؟

روی اسلاید می‌بینید مسیرهای جایگزین در نهایت به یک ⁨Plan⁩ انتخاب‌شده می‌رسند. نقش شما این نیست که خودتان همه‌ی جزئیات موتور را دوباره بنویسید؛ نقش شما این است که بفهمید بهینه‌ساز بر چه اساسی انتخاب می‌کند و چطور می‌توانید مسیر ارزان‌تر را برایش قابل‌دسترس کنید.

</div>
-->

---
layout: default
class: sc
section: Statistics
---

<div class="sc-kicker">Cost Model · Estimates</div>

# Cost-Based Optimization Depends on Statistics

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="220" height="160" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="130" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Statistics</text>
<text x="130" y="78" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">Row count</text>
<text x="130" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">Distinct values</text>
<text x="130" y="122" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">Common values</text>
<text x="130" y="144" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">Value distribution</text>
<text x="130" y="166" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">histograms / skew</text>
</g>
<ScArrow :x1="240" :y1="100" :x2="290" :y2="100" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.16s">
<rect x="304" y="55" width="150" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="379" y="95" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Estimates</text>
<text x="379" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">rows per step</text>
</g>
<ScArrow :x1="454" :y1="100" :x2="504" :y2="100" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.24s">
<rect x="518" y="55" width="150" height="90" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="593" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Cost</text>
<text x="593" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">disk · CPU work</text>
</g>
<ScArrow :x1="668" :y1="100" :x2="718" :y2="100" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.32s">
<rect x="732" y="55" width="160" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="812" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Plan</text>
<text x="812" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">chosen strategy</text>
</g>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Estimates, not guarantees — stale or misleading stats can pick a poor plan</div>
</div>
<!--
<div dir="rtl" lang="fa">

بهینه‌سازهای مبتنی بر هزینه از آمار جدول استفاده می‌کنند: تعداد ردیف‌ها، تعداد مقادیر متمایز، مقادیر رایج، و توزیع مقادیر—مثل هیستوگرام‌ها. با این آمار، تعداد ردیف‌های هر مرحله را تخمین می‌زند و هزینه را بر اساس کار مورد انتظار مثل خواندن دیسک و ⁨CPU⁩ می‌سنجد؛ سپس ⁨Plan⁩ ارزان‌تر را برمی‌گزیند.

تأکید کنید که این‌ها تخمین‌اند، نه تضمین. اگر آمار قدیمی یا گمراه‌کننده باشد، تخمین ردیف‌ها اشتباه می‌شود و ممکن است ⁨Plan⁩ بد انتخاب شود. بعداً می‌بینیم این خطا چطور در اختلاف تخمین و واقعیت خودش را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Measurement
---

<div class="sc-kicker">Priority · Total Time</div>

# Find the Queries Worth Fixing

<div class="sc-lead" style="font-size: 0.86rem">Rank by <b>total database time</b> — not duration alone</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Slow · rare</div>
<div style="font-size: 1.15rem; color:#fde68a; font-weight:800; margin-top:0.35rem">10 s × 1 / day</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">= <b style="color:#eaf0f8">10 s / day</b></div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Fast · frequent</div>
<div style="font-size: 1.15rem; color:#fecaca; font-weight:800; margin-top:0.35rem">20 ms × 5,000 / min</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">= <b style="color:#fecaca">100 s / min</b></div>
</div>
</div>

<div v-click class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div class="sc-card" style="padding: 0.45rem 0.7rem; text-align:center">
<div class="sc-chip teal" style="font-size: 0.55rem">MySQL</div>
<div style="font-size: 0.84rem; margin-top:0.35rem; color:#99f6e4; font-weight:700">slow query log</div>
</div>
<div class="sc-card" style="padding: 0.45rem 0.7rem; text-align:center">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">PostgreSQL</div>
<div style="font-size: 0.84rem; margin-top:0.35rem; color:#bae6fd; font-weight:700"><code>pg_stat_statements</code></div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای پیدا کردن کاندیدهای بهینه‌سازی، به مجموع زمان مصرف‌شده در دیتابیس نگاه کنید، نه فقط به کندترین اجرای منفرد. یک کوئری ده‌ثانیه‌ای که روزی یک‌بار اجرا می‌شود، فقط ده ثانیه در روز هزینه دارد. اما یک کوئری بیست‌میلی‌ثانیه‌ای که پنج‌هزار بار در دقیقه اجرا شود، صد ثانیه در دقیقه مصرف می‌کند—یعنی بار خیلی بزرگ‌تری روی سیستم می‌گذارد.

ابزارهای نام‌برده در منبع کمک می‌کنند این کاندیدها را پیدا کنید: در ⁨MySQL⁩ لاگ کوئری‌های کند، و در ⁨PostgreSQL⁩ افزونه‌ی ⁨pg_stat_statements⁩. اول هزینه را ببینید؛ بعد سراغ جزئیات ⁨Plan⁩ بروید.

</div>
-->

---
layout: default
class: sc
section: EXPLAIN
---

<div class="sc-kicker">Inspection · Plan Tools</div>

# Read the Execution Plan

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd"><code>EXPLAIN</code></div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Show the plan <b style="color:#eaf0f8">without</b> running the query</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem"><code>EXPLAIN ANALYZE</code></div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Run it and compare <b style="color:#eaf0f8">estimates with actuals</b></div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="40" y="16" width="840" height="88" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Sequential scan: inspect every row</text>
<text x="460" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">On a 50-million-row table, a strong warning signal</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨EXPLAIN⁩ طرح اجرا را نشان می‌دهد بدون این‌که کوئری را واقعاً اجرا کند. ⁨EXPLAIN ANALYZE⁩ کوئری را اجرا می‌کند و زمان و تعداد ردیف واقعی را کنار تخمین‌ها می‌آورد—همین مقایسه برای پیدا کردن حدس‌های اشتباه بهینه‌ساز حیاتی است.

یک سیگنال رایج و قوی: ⁨Sequential Scan⁩ روی جدول خیلی بزرگ. یعنی موتور می‌خواهد تقریباً هر ردیف را بررسی کند. روی جدول پنجاه‌میلیونی سفارش‌ها، این اغلب یعنی یا ایندکس مناسبی نیست، یا شرط فیلتر برای استفاده از ایندکس مفید نیست، یا آمار گمراه‌کننده است. جزئیات سیگنال‌ها را در اسلاید بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Signals
---

<div class="sc-kicker">Diagnostics · Plan Clues</div>

# Execution-Plan Warning Signals

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Large table scan</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Missing index or broad filter</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Many rows read, few returned</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Late filtering or ineffective index</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip gold" style="font-size: 0.52rem">Expensive sort</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Index may not match <code>ORDER BY</code></div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip gold" style="font-size: 0.52rem">Estimate ≠ actual</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Statistics may be misleading</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Large nested loop</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Join-column index may be missing</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Temp table / disk spill</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Sort or grouping exceeded memory</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Signals are investigation clues — not automatic diagnoses</div>
</div>
<!--
<div dir="rtl" lang="fa">

این شش سیگنال، زبان کاربردی خواندن ⁨Plan⁩ هستند. اسکن بزرگ جدول معمولاً به نبود ایندکس یا فیلتر خیلی باز اشاره می‌کند. خواندن زیاد و برگرداندن کم یعنی فیلتر دیر اعمال شده یا ایندکس مؤثر نیست. ⁨Sort⁩ گران یعنی ترتیب درخواستی با ایندکس هم‌خوان نیست.

اگر تخمین با واقعیت فرق داشته باشد، آمار ممکن است قدیمی یا گمراه‌کننده باشد—یا توزیع داده نامتوازن باشد. ⁨Nested Loop⁩ بزرگ روی ردیف‌های زیاد اغلب یعنی ستون ⁨Join⁩ ایندکس ندارد. جدول موقت یا سرریز به دیسک هم یعنی مرتب‌سازی یا گروه‌بندی از حافظه گذشته است. این‌ها سرنخ بررسی‌اند، نه تشخیص قطعی.

</div>
-->

---
layout: default
class: sc
section: Caution
---

<div class="sc-kicker">Safety · Side Effects</div>

# Caution: `EXPLAIN ANALYZE` Executes the Query

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Danger</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="30" y="20" width="140" height="55" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="100" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">UPDATE / DELETE</text>
<ScArrow :x1="170" :y1="48" :x2="210" :y2="48" color="#fb7185" :width="2" />
<rect x="210" y="20" width="120" height="55" rx="10" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="270" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Data changes</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.76rem"><code>EXPLAIN ANALYZE</code> runs the query for real</div>
</div>
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Safer path</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="20" y="20" width="150" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="95" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Transaction</text>
<ScArrow :x1="170" :y1="48" :x2="210" :y2="48" color="#5eead4" :width="2" />
<rect x="210" y="20" width="130" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="275" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Roll back</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.76rem">Also be careful with expensive production queries</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

هشدار عملی مهم: چون ⁨EXPLAIN ANALYZE⁩ واقعاً کوئری را اجرا می‌کند، برای ⁨UPDATE⁩ یا ⁨DELETE⁩ ممکن است داده تغییر کند. اگر می‌خواهید طرح یک کوئری تغییردهنده را ببینید، آن را داخل تراکنشی اجرا کنید که در پایان ⁨Rollback⁩ می‌شود تا اثر نوشتن باقی نماند.

همچنین برای کوئری‌های خیلی سنگین در ⁨Production⁩ احتیاط کنید؛ حتی خواندن‌های تحلیلی می‌توانند بار زیادی بگذارند. ابزار اندازه‌گیری نباید خودش تبدیل به حادثه شود.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">Access Path · Filter + Order</div>

# Index the Filtered and Sorted Columns

<div class="sc-lead" style="font-size: 0.84rem">Intent: customer <code>42</code> · most recent orders · limit <code>20</code></div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.45rem 0.55rem">
<div class="sc-chip bad" style="font-size: 0.52rem">No index</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Scan the table</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="10" y="15" width="200" height="40" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="110" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">All rows examined</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.52rem">Index on <code>customer_id</code></div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Find customer rows, then sort</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="10" y="8" width="95" height="28" rx="7" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
<text x="57" y="27" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Filter</text>
<ScArrow :x1="105" :y1="22" :x2="125" :y2="22" color="#94a3b8" />
<rect x="125" y="8" width="85" height="28" rx="7" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="167" y="27" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Sort</text>
<text x="110" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">extra sort step</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.55rem">
<div class="sc-chip good" style="font-size: 0.52rem">(<code>customer_id</code>, <code>created_at</code>)</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Filter and read in order</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="25" y="8" width="170" height="28" rx="7" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
<text x="110" y="27" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Seek + ordered read</text>
<text x="110" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stop after 20</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مثال سفارش‌های یک مشتری را گام‌به‌گام ببینید. بدون ایندکس، دیتابیس ممکن است کل جدول را اسکن کند. ایندکس فقط روی ⁨customer_id⁩ پیدا کردن سفارش‌های همان مشتری را سریع‌تر می‌کند، اما ممکن است هنوز همه‌ی سفارش‌های او ⁨Sort⁩ شوند تا بیست تای اخیر جدا شوند.

ایندکس ترکیبی ⁨(customer_id, created_at)⁩ می‌تواند داده‌های هر مشتری را از قبل به ترتیب تاریخ فراهم کند: اول فیلتر مشتری، بعد خواندن پشت‌سرهم از جدید به قدیم، و توقف بعد از بیست نتیجه. همین ترکیب فیلتر و ترتیب، کار غیرضروری را کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Column Order
---

<div class="sc-kicker">Composite · Left-to-Right</div>

# Composite Index Column Order Matters

<div class="sc-lead" style="font-size: 0.86rem">Equality first; then range or sort</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">(<code>customer_id</code>, <code>created_at</code>) supports</div>
<div class="sc-list mt-2" style="gap: 0.25rem">
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.78rem">Customer filter</div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.78rem">Customer + date range</div>
</div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="15" y="15" width="150" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="90" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">customer_id</text>
<ScArrow :x1="165" :y1="35" :x2="195" :y2="35" color="#5eead4" :width="2" />
<rect x="195" y="15" width="150" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="270" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">created_at</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Not efficient</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Filter only on <code>created_at</code></div>
<svg viewBox="0 0 360 70" class="sc-svg mt-2">
<rect x="40" y="15" width="280" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="180" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">No direct global date seek</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

ترتیب ستون‌ها در ایندکس مرکب حیاتی است. ایندکسی که اول ⁨customer_id⁩ و بعد ⁨created_at⁩ دارد، برای شرط روی همان مشتری—به‌تنهایی یا همراه بازه تاریخ—مناسب است. اما شرط فقط روی ⁨created_at⁩ را کارآمد پوشش نمی‌دهد؛ چون کلید پیشرو مشتری است و ترتیب سراسری تاریخ در کل جدول را نمی‌دهد.

راهنمای منبع را به خاطر بسپارید: ابتدا ستون‌های شرط برابری، سپس ستون بازه یا ⁨Sort⁩. ایندکس باید با شکل واقعی ⁨WHERE⁩ و ⁨ORDER BY⁩ کوئری‌های داغ هم‌خوان باشد.

</div>
-->

---
layout: default
class: sc
section: Covering
---

<div class="sc-kicker">Index-Only · Skip Heap</div>

# Covering Indexes

<div class="sc-lead" style="font-size: 0.84rem">Answer from the index alone · needed fields: <code>id</code>, <code>created_at</code>, <code>status</code>, <code>total</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Index holds all needed columns</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="20" y="20" width="150" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="95" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Covering Index</text>
<text x="95" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">index-only scan</text>
<ScArrow :x1="170" :y1="55" :x2="210" :y2="55" color="#64748b" :width="2" dashed />
<rect x="210" y="20" width="130" height="70" rx="12" fill="rgba(42,63,92,0.35)" stroke="#64748b" stroke-dasharray="5 4" />
<text x="275" y="50" text-anchor="middle" fill="#94a3b8" style="font-size: 12px" font-weight="700">Table</text>
<text x="275" y="72" text-anchor="middle" fill="#fb7185" style="font-size: 12px" font-weight="700">lookup skipped</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem">
<div class="sc-chip teal" style="font-size: 0.55rem">How engines say it</div>
<div class="sc-list mt-2" style="gap: 0.25rem">
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.76rem">PostgreSQL: index-only scan</div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.76rem">PostgreSQL / SQL Server: <code>INCLUDE</code></div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.76rem">Include <code>id</code> if the query needs it</div>
</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Trade-off: larger index · more write work · reserve for frequent queries</div>
</div>
<!--
<div dir="rtl" lang="fa">

اگر همه‌ی ستون‌های مورد نیاز کوئری داخل ایندکس باشند، دیتابیس می‌تواند بدون مراجعه به جدول پاسخ بدهد. در ⁨PostgreSQL⁩ این حالت ⁨Index-Only Scan⁩ نامیده می‌شود. ⁨PostgreSQL⁩ و ⁨SQL Server⁩ با ⁨INCLUDE⁩ اجازه می‌دهند ستون‌های اضافی را برای پوشش کوئری به ایندکس اضافه کنید، بدون این‌که ترتیب کلید جست‌وجو را عوض کنند.

در مثال منبع، فیلدهای لازم شامل ⁨id⁩، ⁨created_at⁩، ⁨status⁩ و ⁨total⁩ هستند. یادآوری مهم: در سناریوی توصیف‌شده، ایندکس‌های ⁨PostgreSQL⁩ کلید اصلی را خودکار داخل ایندکس ذخیره نمی‌کنند؛ پس اگر کوئری به ⁨id⁩ نیاز دارد، باید آن را هم در ایندکس بگنجانید. ایندکس بزرگ‌تر فضای بیشتری می‌گیرد و روی هر نوشتن هزینه دارد—پس این تکنیک را برای کوئری‌های پرتکرار نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Sargable
---

<div class="sc-kicker">Predicates · Index-Friendly</div>

# Make Conditions Index-Friendly

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.45rem 0.6rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Function on indexed column</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Can force row-by-row evaluation</div>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.6rem">
<div class="sc-chip good" style="font-size: 0.52rem">Use a range when possible</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Works directly with index values</div>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.6rem">
<div class="sc-chip good" style="font-size: 0.52rem"><code>LIKE 'phone%'</code></div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Prefix can use an index</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.6rem">
<div class="sc-chip bad" style="font-size: 0.52rem"><code>LIKE '%phone'</code></div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Leading wildcard: regular B-tree won’t help</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Mismatched types → implicit conversion may bypass the index</div>
</div>
<!--
<div dir="rtl" lang="fa">

شرط باید ⁨Sargable⁩ باشد؛ یعنی طوری نوشته شود که ایندکس بتواند آن را به‌کار بگیرد. اگر روی ستون ایندکس‌شده تابع بگذارید—مثلاً برای محدودکردن به سال ۲۰۲۵—ممکن است دیتابیس مجبور شود هر ردیف را جداگانه بررسی کند. شرط بازه‌ای روی همان ستون معمولاً مستقیماً با مقادیر ایندکس کار می‌کند.

⁨LIKE 'phone%'⁩ به‌عنوان پیشوند می‌تواند از ایندکس استفاده کند؛ اما ⁨LIKE '%phone'⁩ با وایلدکارت ابتدایی از ⁨B-Tree⁩ معمولی بهره نمی‌برد و معمولاً به جست‌وجوی کامل‌متن یا ایندکس تخصصی نیاز دارد. در ⁨MySQL⁩، مقایسه‌ی ستون متنی شماره‌تلفن با عدد می‌تواند تبدیل ضمنی نوع ایجاد کند و استفاده از ایندکس را از بین ببرد—پس نوع داده‌ها را هم‌خوان نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Expressions
---

<div class="sc-kicker">When Functions Stay</div>

# When a Function Is Unavoidable

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Expression index</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Index the expression used by the query</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-2">
<rect x="20" y="20" width="120" height="55" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="80" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Expression</text>
<ScArrow :x1="140" :y1="48" :x2="180" :y2="48" color="#5eead4" :width="2" />
<rect x="180" y="12" width="150" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="255" y="34" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Matching index</text>
<ScArrow :x1="140" :y1="48" :x2="180" :y2="48" color="#5eead4" :width="2" />
<rect x="180" y="55" width="150" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="255" y="77" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Same query expr</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.58rem">Still not enough</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem">Leading-wildcard search generally needs full-text or a specialized index</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Expression indexes help unavoidable transforms — e.g. case-insensitive email search</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

اگر استفاده از تابع اجتناب‌ناپذیر باشد، بعضی دیتابیس‌ها اجازه می‌دهند روی خود ⁨Expression⁩ ایندکس بسازید—یعنی همان عبارتی که در کوئری می‌آید. مثال منبع، جست‌وجوی ایمیل بدون حساسیت به بزرگی و کوچکی حروف است: ایندکس روی همان تبدیل، مسیر جست‌وجو را دوباره قابل‌استفاده می‌کند.

این راه‌حل را با محدودیت جست‌وجوی ⁨%phone⁩ اشتباه نگیرید. وایلدکارت ابتدایی معمولاً با ⁨Expression Index⁩ حل نمی‌شود و به ⁨Full-text Search⁩ یا ایندکس تخصصی نیاز دارد. ابزار را با شکل مسئله جور کنید.

</div>
-->

---
layout: default
class: sc
section: Projection
---

<div class="sc-kicker">I/O · Less Data Moved</div>

# Fetch Only What You Need

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Avoid <code>SELECT *</code></div>
<svg viewBox="0 0 360 120" class="sc-svg mt-2">
<rect x="15" y="20" width="70" height="70" rx="8" fill="rgba(94,234,212,0.2)" />
<text x="50" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">id</text>
<rect x="95" y="20" width="70" height="70" rx="8" fill="rgba(94,234,212,0.2)" />
<text x="130" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">status</text>
<rect x="175" y="15" width="170" height="80" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="260" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Large JSON</text>
<text x="260" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">unused · still transferred</text>
</svg>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Choose needed columns</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div class="item" style="padding: 0.26rem 0.45rem 0.26rem 1.45rem !important; font-size: 0.76rem">Filter, sort, and limit in the database</div>
<div class="item" style="padding: 0.26rem 0.45rem 0.26rem 1.45rem !important; font-size: 0.76rem">Less data read, transferred, and parsed</div>
<div class="item" style="padding: 0.26rem 0.45rem 0.26rem 1.45rem !important; font-size: 0.76rem">Helps keep covering indexes usable</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨SELECT *⁩ ممکن است ستونی بزرگ و بی‌استفاده—مثل یک ⁨JSON⁩ حجیم—را بخواند، روی شبکه منتقل کند، و در اپلیکیشن ⁨Parse⁩ کند؛ حتی اگر رابط کاربری فقط چند فیلد کوچک بخواهد. انتخاب ستون‌ها و ردیف‌های لازم، انتقال داده و پردازش را کم می‌کند.

فیلتر، مرتب‌سازی و محدودیت تعداد را در دیتابیس انجام دهید، نه بعد از کشیدن همه‌چیز به اپلیکیشن. این کار علاوه بر سرعت، شانس استفاده از ⁨Covering Index⁩ را هم حفظ می‌کند؛ چون ستون‌های اضافه، پوشش ایندکس را می‌شکنند.

</div>
-->

---
layout: default
class: sc
section: N+1
---

<div class="sc-kicker">ORM · Query Count</div>

# N+1 Queries: Many Fast Queries Can Be Slow

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">N+1 pattern</div>
<svg viewBox="0 0 360 130" class="sc-svg mt-1">
<rect x="100" y="8" width="160" height="32" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="180" y="29" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">1 · Load 20 orders</text>
<ScArrow :x1="180" :y1="40" :x2="60" :y2="60" color="#fb7185" :width="2" />
<ScArrow :x1="180" :y1="40" :x2="180" :y2="60" color="#fb7185" :width="2" />
<ScArrow :x1="180" :y1="40" :x2="300" :y2="60" color="#fb7185" :width="2" />



<rect x="15" y="60" width="90" height="50" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="60" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Product</text>
<rect x="135" y="60" width="90" height="50" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="180" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">… ×20</text>
<rect x="255" y="60" width="90" height="50" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="300" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Product</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.74rem">21 queries per page</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Fix</div>
<div class="sc-list mt-2" style="gap: 0.25rem">
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.78rem">Join related rows</div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.78rem">Bulk <code>IN</code> query</div>
<div class="item" style="padding: 0.28rem 0.5rem 0.28rem 1.5rem !important; font-size: 0.78rem">ORM eager loading</div>
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Track query count per request — not only duration</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسئله‌ی ⁨N+1⁩ را با مثال بیست سفارش ببینید: یک کوئری سفارش‌ها را می‌آورد، بعد برای محصول هر سفارش یک کوئری جدا می‌زند—بیست کوئری اضافه، مجموعاً بیست‌ویک درخواست در هر صفحه. تک‌تک کوئری‌ها ممکن است سریع باشند، اما ⁨Round Trip⁩ شبکه و پردازش جمع می‌شود؛ و در روابط تو‌در‌تو تعداد درخواست‌ها می‌تواند به صدها برسد.

درمان‌های منبع: ⁨Join⁩، کوئری دسته‌ای با ⁨IN⁩، یا ⁨Eager Loading⁩ در ⁨ORM⁩. علاوه بر مدت هر کوئری، تعداد کوئری در هر ⁨Request⁩ را هم پایش کنید؛ وگرنه صفحه‌ای از کوئری‌های «سریع» می‌تواند در مجموع کند باشد.

</div>
-->

---
layout: default
class: sc
section: Joins
---

<div class="sc-kicker">Join Algorithms · Three Shapes</div>

# Three Join Algorithms

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip gold" style="font-size: 0.52rem">Nested Loop</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Good when outer input is small and inner join key has an index</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="10" y="10" width="55" height="24" rx="6" fill="rgba(244,193,74,0.2)" />
<text x="37" y="27" text-anchor="middle" fill="#fde68a" style="font-size: 10px">outer</text>
<ScArrow :x1="65" :y1="22" :x2="95" :y2="22" color="#5eead4" />
<rect x="95" y="10" width="110" height="50" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="150" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">indexed lookup</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip teal" style="font-size: 0.52rem">Hash Join</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Build hash table from smaller input; scan larger input</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="10" y="18" width="70" height="35" rx="7" fill="rgba(94,234,212,0.16)" stroke="#5eead4" />
<text x="45" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">build</text>
<ScArrow :x1="80" :y1="35" :x2="105" :y2="35" color="#94a3b8" />
<rect x="105" y="18" width="100" height="35" rx="7" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="155" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">probe</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Merge Join</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Walk two inputs already sorted by join key</div>
<svg viewBox="0 0 220 70" class="sc-svg mt-2">
<rect x="15" y="12" width="80" height="20" rx="5" fill="rgba(168,85,247,0.18)" />
<rect x="15" y="40" width="80" height="20" rx="5" fill="rgba(125,211,252,0.18)" />
<ScArrow :x1="95" :y1="22" :x2="130" :y2="22" color="#c4b5fd" />
<ScArrow :x1="95" :y1="50" :x2="130" :y2="50" color="#7dd3fc" />
<rect x="130" y="20" width="75" height="32" rx="7" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="167" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">merge</text>
</svg>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Choice depends on row estimates · index join columns (FKs) · PostgreSQL does not auto-index FKs</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه الگوریتم اصلی ⁨Join⁩ را ساده ببینید. ⁨Nested Loop⁩ وقتی ورودی بیرونی کوچک است و کلید داخلی ایندکس دارد خوب کار می‌کند؛ اما روی ردیف‌های زیاد بدون ایندکس داخلی می‌تواند خیلی کند شود. ⁨Hash Join⁩ از ورودی کوچک‌تر جدول هش می‌سازد و ورودی بزرگ‌تر را برای تطبیق اسکن می‌کند. ⁨Merge Join⁩ دو ورودی را که از قبل روی کلید ⁨Join⁩ مرتب‌اند، هم‌زمان جلو می‌برد.

بهینه‌ساز بر اساس تخمین تعداد ردیف‌ها یکی را برمی‌گزیند. ایندکس‌گذاری ستون‌های ⁨Join⁩—به‌ویژه ⁨Foreign Key⁩ها—مهم است. یادآوری منبع: ⁨PostgreSQL⁩ برای ستون‌های کلید خارجی به‌صورت خودکار ایندکس نمی‌سازد؛ پس خودتان باید آن را در نظر بگیرید.

</div>
-->

---
layout: default
class: sc
section: Pagination
---

<div class="sc-kicker">Deep Pages · Seek vs Skip</div>

# Deep Pagination: OFFSET vs. Keyset

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">OFFSET</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-1">
<rect x="15" y="15" width="330" height="28" rx="6" fill="rgba(251,113,133,0.22)" />
<text x="180" y="34" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Skip first 10,000 rows</text>
<rect x="15" y="55" width="90" height="28" rx="6" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="60" y="74" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Return 20</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.74rem">Page 500 × 20 = discard preceding rows · grows more expensive</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Keyset / Cursor</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-1">
<rect x="20" y="20" width="150" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="95" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">last created_at</text>
<text x="95" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">+ id</text>
<ScArrow :x1="170" :y1="48" :x2="210" :y2="48" color="#5eead4" :width="2" />
<rect x="210" y="20" width="130" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="275" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Seek next</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.74rem">Page cost stays similar · arbitrary page jumps not supported</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

در صفحه‌بندی عمیق، ⁨OFFSET⁩ هرچه جلوتر بروید گران‌تر می‌شود. برای صفحه‌ی پانصد با بیست آیتم، دیتابیس ممکن است ده هزار ردیف اول را بخواند و دور بریزد تا فقط بیست تای بعدی را برگرداند.

⁨Keyset⁩ یا ⁨Cursor Pagination⁩ از ⁨created_at⁩ و ⁨id⁩ آخرین ردیف صفحه‌ی قبل استفاده می‌کند تا با ایندکس روی همان ستون‌ها مستقیم به موقعیت بعدی برسد. افزودن ⁨id⁩ ترتیب را یکتا می‌کند؛ چون ممکن است چند سفارش ⁨Timestamp⁩ یکسان داشته باشند. هزینه‌ی صفحه‌ی پانصد تقریباً شبیه صفحه‌ی یک می‌ماند، اما کاربر نمی‌تواند مستقیم به یک شماره‌صفحه‌ی دلخواه بپرد—این معامله‌ی اصلی است.

</div>
-->

---
layout: default
class: sc
section: Skew
---

<div class="sc-kicker">Estimates · Reality Drift</div>

# When Statistics or Data Distribution Mislead

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Stale statistics</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Large batch changes data size; estimates can be wrong</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">DBs refresh automatically — manual refresh may help after big changes</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.55rem">Data skew</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-1">
<rect x="20" y="20" width="260" height="28" rx="6" fill="rgba(251,113,133,0.28)" />
<text x="150" y="39" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">90% delivered</text>
<rect x="20" y="55" width="70" height="28" rx="6" fill="rgba(52,211,153,0.22)" />
<text x="55" y="74" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">1% pending</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.72rem">Index may help pending · scan may be better for delivered</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">One generic prepared plan can be fast for one parameter value and slow for another</div>
</div>
<!--
<div dir="rtl" lang="fa">

بعد از یک ⁨Batch⁩ بزرگ—مثل درج حدود ده میلیون ردیف—آمار ممکن است قدیمی بماند و تخمین‌ها غلط شوند. دیتابیس‌ها معمولاً آمار را خودکار تازه می‌کنند، اما بعد از تغییر بزرگ داده، تازه‌سازی دستی می‌تواند کمک کند تا ⁨Plan⁩ درست‌تری انتخاب شود.

توزیع نامتوازن هم مهم است: اگر حدود نود درصد وضعیت ⁨Delivered⁩ و حدود یک درصد ⁨Pending⁩ باشد، ایندکس روی وضعیت برای کوئری‌های ⁨Pending⁩ می‌تواند مفید باشد، اما برای ⁨Delivered⁩ شاید اسکن کل جدول بهتر باشد. به همین دلیل یک ⁨Prepared Statement⁩ با ⁨Plan⁩ عمومی ممکن است برای بعضی مقادیر پارامتر عالی و برای بعضی دیگر ضعیف باشد—همان کوئری برای یک مشتری سریع و برای مشتری دیگر کند.

</div>
-->

---
layout: default
class: sc
section: Aggregations
---

<div class="sc-kicker">Heavy Work · Precompute</div>

# Expensive Aggregations: Move Work Off the Request Path

<div class="sc-lead" style="font-size: 0.84rem">Some work must read many rows — indexes cannot erase that cost</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.5rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">On every request</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div class="item" style="padding: 0.26rem 0.45rem 0.26rem 1.45rem !important; font-size: 0.76rem">Count 50M orders</div>
<div class="item" style="padding: 0.26rem 0.45rem 0.26rem 1.45rem !important; font-size: 0.76rem">Daily revenue for one year</div>
</div>
</div>
<div v-click class="sc-card good" style="padding: 0.5rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Prepare ahead</div>
<svg viewBox="0 0 360 100" class="sc-svg mt-1">
<rect x="15" y="20" width="120" height="55" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="75" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Scheduled job</text>
<ScArrow :x1="135" :y1="48" :x2="175" :y2="48" color="#5eead4" :width="2" />
<rect x="175" y="20" width="80" height="55" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="215" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Summary</text>
<ScArrow :x1="255" :y1="48" :x2="295" :y2="48" color="#5eead4" :width="2" />
<rect x="295" y="20" width="50" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="320" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">UI</text>
</svg>
</div>
</div>

<div v-click class="sc-chips mt-2" style="gap: 0.45rem; justify-content:center">
<span class="sc-chip teal" style="font-size: 0.68rem">Summary table</span>
<span class="sc-chip gold" style="font-size: 0.68rem">Materialized view · periodic refresh</span>
<span class="sc-chip" style="font-size: 0.68rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Short-lived cache</span>
</div>
<!--
<div dir="rtl" lang="fa">

هر کوئری کندی با ایندکس حل نمی‌شود. بعضی ⁨Aggregation⁩ها ذاتاً باید حجم زیادی از داده را پردازش کنند—مثل شمارش حدود پنجاه میلیون سفارش، یا درآمد روزانه‌ی یک سال. اگر داشبورد مرتب همان نتیجه را می‌خواهد، کار را از مسیر هر ⁨Request⁩ بیرون ببرید.

گزینه‌های منبع: جدول خلاصه، ⁨Materialized View⁩ با تازه‌سازی دوره‌ای، یا ⁨Cache⁩ کوتاه‌مدت وقتی نتیجه‌ی دقیق تا ثانیه لازم نیست. کاربر نتیجه‌ی آماده‌ی کوچک را می‌خواند؛ محاسبه‌ی سنگین جای دیگری و در زمان دیگری انجام می‌شود.

</div>
-->

---
layout: default
class: sc
section: Writes
---

<div class="sc-kicker">Write Path · Less Overhead</div>

# Optimize Writes Too

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.6rem">
<div class="sc-chip teal" style="font-size: 0.55rem">Batch inserts</div>
<svg viewBox="0 0 220 90" class="sc-svg mt-2">
<rect x="15" y="10" width="40" height="18" rx="4" fill="rgba(251,113,133,0.25)" />
<rect x="60" y="10" width="40" height="18" rx="4" fill="rgba(251,113,133,0.25)" />
<rect x="105" y="10" width="40" height="18" rx="4" fill="rgba(251,113,133,0.25)" />
<text x="110" y="48" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">many tiny commits</text>
<ScArrow :x1="110" :y1="55" :x2="110" :y2="65" color="#5eead4" flow />
<rect x="40" y="68" width="140" height="18" rx="4" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
<text x="110" y="81" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">grouped batch</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.72rem">Group rows and commits</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.6rem">
<div class="sc-chip gold" style="font-size: 0.55rem">Keep transactions short</div>
<svg viewBox="0 0 220 90" class="sc-svg mt-2">
<rect x="20" y="20" width="180" height="22" rx="6" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="110" y="35" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">long lock window</text>
<rect x="20" y="55" width="50" height="22" rx="6" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
<rect x="80" y="55" width="50" height="22" rx="6" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
<rect x="140" y="55" width="50" height="22" rx="6" fill="rgba(52,211,153,0.18)" stroke="#34d399" />
</svg>
<div class="sc-card-sub" style="font-size: 0.72rem">Break large updates into batches</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.6rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Remove unused indexes</div>
<svg viewBox="0 0 220 90" class="sc-svg mt-2">
<rect x="30" y="25" width="100" height="40" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="80" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Write</text>
<ScArrow :x1="130" :y1="45" :x2="155" :y2="45" color="#fb7185" :width="2" />
<rect x="155" y="20" width="50" height="50" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-dasharray="4 3" />
<text x="180" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">idx?</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.72rem">Every index adds write work</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

بهینه‌سازی فقط برای خواندن نیست. درج جداگانه‌ی هر ردیف با ⁨Commit⁩های متعدد پرهزینه است؛ ردیف‌ها و ⁨Commit⁩ها را دسته‌ای کنید. تراکنش‌های خیلی طولانی قفل و مسدودسازی را بیشتر می‌کنند؛ به‌روزرسانی‌های بزرگ را به دسته‌های کوچک‌تر بشکنید تا پنجره‌ی قفل کوتاه بماند.

ایندکس بلااستفاده هزینه‌ی خالصی برای نوشتن است: هر درج و به‌روزرسانی باید آن را هم به‌روز کند، در حالی که خواندن مفیدی نمی‌دهد. ایندکس‌های مرده را پیدا و حذف کنید تا مسیر نوشتن سبک‌تر شود.

</div>
-->

---
layout: default
class: sc
section: Workflow
---

<div class="sc-kicker">Practice · Repeatable Loop</div>

# A Repeatable Optimization Workflow

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="40" width="150" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="95" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Find top queries</text>
</g>
<ScArrow :x1="170" :y1="70" :x2="205" :y2="70" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="205" y="40" width="160" height="60" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="285" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">EXPLAIN</text>
<text x="285" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">ANALYZE</text>
</g>
<ScArrow :x1="365" :y1="70" :x2="400" :y2="70" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="400" y="40" width="140" height="60" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="470" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Fix one cause</text>
</g>
<ScArrow :x1="540" :y1="70" :x2="575" :y2="70" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="575" y="40" width="140" height="60" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="645" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Measure again</text>
</g>
<ScArrow :x1="715" :y1="70" :x2="750" :y2="70" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.36s">
<rect x="750" y="40" width="150" height="60" rx="12" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="825" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Keep monitoring</text>
</g>
</svg>

<div v-click class="sc-chips mt-2" style="gap: 0.35rem; flex-wrap:wrap; justify-content:center">
<span class="sc-chip" style="font-size: 0.62rem">Index</span>
<span class="sc-chip" style="font-size: 0.62rem">Rewrite condition</span>
<span class="sc-chip" style="font-size: 0.62rem">Reduce columns</span>
<span class="sc-chip" style="font-size: 0.62rem">Fix N+1</span>
<span class="sc-chip" style="font-size: 0.62rem">Keyset pagination</span>
<span class="sc-chip" style="font-size: 0.62rem">Refresh statistics</span>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.4rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Use realistic data — a tiny dev DB will not behave like 50M production rows</div>
</div>
<!--
<div dir="rtl" lang="fa">

روند تکرارپذیر منبع این است: کوئری‌های پرهزینه را بر اساس مجموع زمان پیدا کنید، با ⁨EXPLAIN ANALYZE⁩ طرح را ببینید، در هر مرحله فقط یک علت را اصلاح کنید، با داده‌ی واقع‌گرایانه دوباره اندازه بگیرید، و پایش را ادامه دهید. تغییرهای رایج: ایندکس، بازنویسی شرط، کم‌کردن ستون‌ها، رفع ⁨N+1⁩، ⁨Keyset Pagination⁩، و تازه‌سازی آمار.

تفاوت محیط توسعه‌ی کوچک با دیتابیس پروداکشن دارای پنجاه میلیون ردیف را جدی بگیرید. ⁨Plan⁩ و زمان‌ها روی داده‌ی اسباب‌بازی گمراه‌کننده می‌شوند؛ اندازه‌گیری باید به واقعیت نزدیک باشد، و با تغییر داده و الگوی دسترسی، حلقه‌ی پایش را قطع نکنید.

</div>
-->

---
layout: default
class: sc
section: Scale Out
---

<div class="sc-kicker">Order of Operations</div>

# Optimize Before Scaling Out

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.55rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">First</div>
<svg viewBox="0 0 360 110" class="sc-svg mt-2">
<rect x="70" y="25" width="220" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="180" y="57" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Make the query efficient</text>
</svg>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Then consider</div>
<div class="sc-chips mt-3" style="gap: 0.35rem; justify-content:center">
<span class="sc-chip teal" style="font-size: 0.65rem">Caching</span>
<span class="sc-chip gold" style="font-size: 0.65rem">Read replicas</span>
<span class="sc-chip" style="font-size: 0.65rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Sharding</span>
</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align:center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:700">Scaling inefficient work spreads the waste — it does not remove it</div>
</div>
<!--
<div dir="rtl" lang="fa">

⁨Cache⁩، ⁨Read Replica⁩ و ⁨Sharding⁩ می‌توانند بعداً بسیار مفید باشند؛ اما اگر اول کوئری ناکارآمد را بین ماشین‌های بیشتر پخش کنید، خودِ کار اضافی حذف نمی‌شود—فقط روی زیرساخت بزرگ‌تری پخش می‌شود.

ترتیب درست این است: اول کوئری را کارآمد کنید تا کار غیرضروری کم شود؛ بعد اگر هنوز به مقیاس افقی نیاز داشتید، ابزارهای مقیاس‌پذیری را اضافه کنید. بهینه‌سازی پیش‌نیاز مقیاس‌پذیری سالم است، نه رقیب آن.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Reduce Unnecessary Work

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800">Measure by total time</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Frequent-fast can outcost rare-slow</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:800">Read the plan</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">EXPLAIN ANALYZE · estimate vs actual</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:800">Match indexes to queries</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Order, covering, sargable predicates</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:800">Fix data-fetching patterns</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">N+1 · keyset · lean projections · writes</div>
</div>
</div>

<svg viewBox="0 0 920 55" class="sc-svg mt-2">
<rect x="20" y="10" width="160" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="100" y="32" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Measure</text>
<ScArrow :x1="180" :y1="28" :x2="220" :y2="28" color="#94a3b8" :width="2" />
<rect x="220" y="10" width="180" height="35" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="310" y="32" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Read the plan</text>
<ScArrow :x1="400" :y1="28" :x2="440" :y2="28" color="#94a3b8" :width="2" />
<rect x="440" y="10" width="180" height="35" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="530" y="32" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Targeted fix</text>
<ScArrow :x1="620" :y1="28" :x2="660" :y2="28" color="#94a3b8" :width="2" />
<rect x="660" y="10" width="220" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="770" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">Remeasure</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Which query in your system consumes the most total database time?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: کار غیرضروری دیتابیس را کم کنید. کوئری‌ها را بر اساس مجموع زمان انتخاب کنید، ⁨Plan⁩ را بخوانید، ایندکس و شرط را با شکل کوئری جور کنید، الگوهای واکشی مثل ⁨N+1⁩ و ⁨OFFSET⁩ عمیق را اصلاح کنید، و نوشتن را هم فراموش نکنید.

حلقه‌ی اندازه‌گیری، خواندن طرح، اصلاح هدفمند و اندازه‌گیری دوباره را زنده نگه دارید؛ و قبل از پخش بار روی ماشین‌های بیشتر، خود کوئری را کارآمد کنید. سؤال پایانی برای کامنت‌ها: در سیستم شما کدام کوئری بیشترین مجموع زمان دیتابیس را مصرف می‌کند؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
