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

سلام، خوش اومدید به جلسه‌ی شصت‌ونهم. امروز می‌ریم سراغ ⁨Query Optimization⁩. یعنی فهمیدن اینکه دیتابیس چطور یه ⁨Query⁩ رو اجرا می‌کنه، و چطور می‌شه بدون اضافه کردن سخت‌افزار، کار غیرضروری‌ش رو کم کرد.

روی اسلاید یه ⁨Query⁩ وارد دیتابیس می‌شه، از یه لنز بهینه‌سازی می‌گذره، و فقط مجموعه‌ی کوچیکی از ردیف‌های لازم برمی‌گرده. هدف ما همینه. دیتابیس رو وادار کنیم کار کمتر و دقیق‌تری انجام بده.

حدود دوازده تا پونزده دقیقه ⁨Execution Plan⁩، ایندکس‌ها، الگوهای کوئری، اندازه‌گیری هزینه، ⁨N+1⁩، ⁨Pagination⁩ و بهینه‌سازی نوشتن رو مرور می‌کنیم. تا بهینه‌سازی رو نه به‌عنوان حدس، به‌عنوان یه روند قابل تکرار ببینید.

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

فرض کنید یه فروشگاه اینترنتی دارید. صفحه‌ی تاریخچه‌ی سفارش مشتری روز اول عالی بود. جدول سفارش‌ها فقط چند هزار ردیف داشت و صفحه فوری باز می‌شد. کد همون ⁨Query⁩ عوض نشده، ولی جدول به حدود پنجاه میلیون ردیف رسیده و همون صفحه حالا حدود دو ثانیه طول می‌کشه.

نکته‌ی مهم: کاربر هنوز فقط بیست سفارش اخیر رو می‌خواد. مسئله لزوماً «کند بودن مطلق ⁨SQL⁩» نیست. ممکنه حجم کاری باشه که دیتابیس برای ساخت همون پاسخ کوچیک انجام می‌ده. خوندن، فیلتر، و مرتب‌سازی روی داده‌ای خیلی بزرگ‌تر از نتیجه‌ی نهایی.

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

وقتی صفحه‌ای کند می‌شه، اولین واکنش خیلی‌ها بزرگ‌تر کردن سرور، اضافه کردن ⁨Replica⁩ یا گذاشتن ⁨Cache⁩ـه. اینا می‌تونن کمک کنن، ولی همیشه اولین جواب درست نیستن.

اگه ⁨Query⁩ برای برگردوندن بیست ردیف، داده‌های خیلی زیادی رو بررسی کنه، مثلاً نزدیک به پنجاه میلیون ردیف، حتی سخت‌افزار قوی هم ممکنه مشکل رو کامل حل نکنه. بهینه‌سازی یعنی کم کردن کار غیرضروری. فقط چیزی خونده بشه، فیلتر بشه، و برگرده که لازمه. بعداً اگه هنوز ظرفیت کم بود، می‌رید سراغ مقیاس سخت‌افزاری.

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

⁨SQL⁩ یه زبان ⁨Declarative⁩ـه. شما نتیجه رو توصیف می‌کنید، نه اینکه به دیتابیس بگید دقیقاً چطور صفحه به صفحه دیسک رو بخونه. دیتابیس خودش مراحل رو انجام می‌ده. ⁨Parse⁩ برای فهمیدن ساختار کوئری، ⁨Rewrite⁩ برای ساده‌سازی یا بازنویسی منطقی، ⁨Plan⁩ برای انتخاب برنامه‌ی اجرا، بعد ⁨Execute⁩ و در نهایت برگردوندن ردیف‌ها.

مرحله‌ی ⁨Plan⁩ نقطه‌ی تصمیمی. همون متن کوئری می‌تونه به استراتژی‌های اجرایی متفاوتی تبدیل بشه. و کیفیت اون انتخاب، فرق بین پاسخ فوری و صفحه‌ی دوثانیه‌ای رو رقم می‌زنه.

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

بهینه‌ساز با چند برنامه‌ی اجرایی معتبر روبه‌روئه و اختلاف کیفیت‌شون می‌تونه خیلی زیاد باشه. تصمیم‌های رایج ایناست. جدول رو کامل اسکن کنه یا از ایندکس استفاده کنه؟ تو ⁨Join⁩ کدوم جدول اول بیاد؟ کدوم الگوریتم ⁨Join⁩؟ ردیف‌ها رو جداگانه ⁨Sort⁩ کنه یا از ترتیب آماده‌ی ایندکس بخونه؟

روی اسلاید می‌بینید مسیرهای جایگزین در نهایت به یه ⁨Plan⁩ انتخاب‌شده می‌رسن. نقش شما این نیست که خودتون همه‌ی جزئیات موتور رو دوباره بنویسی. نقش شما اینه که بفهمید بهینه‌ساز بر چه اساسی انتخاب می‌کنه و چطور می‌تونید مسیر ارزون‌تر رو براش در دسترس کنید.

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

بهینه‌سازهای مبتنی بر هزینه از آمار جدول استفاده می‌کنن. تعداد ردیف‌ها، تعداد مقدارهای متمایز، مقدارهای رایج، و توزیع مقدارها. مثل هیستوگرام‌ها. با این آمار، تعداد ردیف‌های هر مرحله رو تخمین می‌زنه و هزینه رو بر اساس کار مورد انتظار مثل خوندن دیسک و ⁨CPU⁩ می‌سنجه. بعد ⁨Plan⁩ ارزون‌تر رو برمی‌گزینه.

تأکید کنید که اینا تخمین‌ان، نه تضمین. اگه آمار قدیمی یا گمراه‌کننده باشه، تخمین ردیف‌ها اشتباه می‌شه و ممکنه ⁨Plan⁩ بد انتخاب بشه. بعداً می‌بینیم این خطا چطور تو اختلاف تخمین و واقعیت خودش رو نشون می‌ده.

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

برای پیدا کردن کاندیدهای بهینه‌سازی، به مجموع زمان مصرف‌شده تو دیتابیس نگاه کنید، نه فقط به کندترین اجرای منفرد. یه کوئری ده‌ثانیه‌ای که روزی یه بار اجرا می‌شه، فقط ده ثانیه تو روز هزینه داره. ولی یه کوئری بیست‌میلی‌ثانیه‌ای که پنج‌هزار بار در دقیقه اجرا بشه، صد ثانیه در دقیقه مصرف می‌کنه. یعنی بار خیلی بزرگ‌تری روی سیستم می‌ذاره.

ابزارهای نام‌برده تو منبع کمک می‌کنن این کاندیدها رو پیدا کنید. تو ⁨MySQL⁩ لاگ کوئری‌های کند، و تو ⁨PostgreSQL⁩ افزونه‌ی ⁨pg_stat_statements⁩. اول هزینه رو ببینید. بعد برید سراغ جزئیات ⁨Plan⁩.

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

⁨EXPLAIN⁩ طرح اجرا رو نشون می‌ده بدون اینکه کوئری رو واقعاً اجرا کنه. ⁨EXPLAIN ANALYZE⁩ کوئری رو اجرا می‌کنه و زمان و تعداد ردیف واقعی رو کنار تخمین‌ها میاره. همین مقایسه برای پیدا کردن حدس‌های اشتباه بهینه‌ساز حیاتیه.

یه سیگنال رایج و قوی: ⁨Sequential Scan⁩ روی جدول خیلی بزرگ. یعنی موتور می‌خواد تقریباً هر ردیف رو بررسی کنه. روی جدول پنجاه‌میلیونی سفارش‌ها، این اغلب یعنی یا ایندکس مناسبی نیست، یا شرط فیلتر برای استفاده از ایندکس مفید نیست، یا آمار گمراه‌کننده‌ست. جزئیات سیگنال‌ها رو تو اسلاید بعد می‌بینیم.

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

این شش سیگنال، زبان کاربردی خوندن ⁨Plan⁩ هستن. اسکن بزرگ جدول معمولاً به نبود ایندکس یا فیلتر خیلی باز اشاره می‌کنه. خوندن زیاد و برگردوندن کم یعنی فیلتر دیر اعمال شده یا ایندکس مؤثر نیست. ⁨Sort⁩ گرون یعنی ترتیب درخواستی با ایندکس هم‌خون نیست.

اگه تخمین با واقعیت فرق داشته باشه، آمار ممکنه قدیمی یا گمراه‌کننده باشه. یا توزیع داده نامتوازن باشه. ⁨Nested Loop⁩ بزرگ روی ردیف‌های زیاد اغلب یعنی ستون ⁨Join⁩ ایندکس نداره. جدول موقت یا سرریز به دیسک هم یعنی مرتب‌سازی یا گروه‌بندی از حافظه گذشته. اینا سرنخ بررسی‌ان، نه تشخیص قطعی.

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

هشدار عملی مهم. چون ⁨EXPLAIN ANALYZE⁩ واقعاً کوئری رو اجرا می‌کنه، برای ⁨UPDATE⁩ یا ⁨DELETE⁩ ممکنه داده تغییر کنه. اگه می‌خواید طرح یه کوئری تغییردهنده رو ببینید، اون رو داخل تراکنشی اجرا کنید و آخرش ⁨Rollback⁩ کنید، تا هیچ تغییری ذخیره نشه.

همچنین برای کوئری‌های خیلی سنگین تو ⁨Production⁩ احتیاط کنید. حتی خوندن‌های تحلیلی می‌تونن بار زیادی بذارن. ابزار اندازه‌گیری نباید خودش تبدیل به حادثه بشه.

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

مثال سفارش‌های یه مشتری رو گام‌به‌گام ببینید. بدون ایندکس، دیتابیس ممکنه کل جدول رو اسکن کنه. ایندکس فقط روی ⁨customer_id⁩ پیدا کردن سفارش‌های همون مشتری رو سریع‌تر می‌کنه، ولی ممکنه هنوز همه‌ی سفارش‌های اون ⁨Sort⁩ بشن تا بیست تای اخیر جدا بشن.

ایندکس ترکیبی ⁨(customer_id, created_at)⁩ می‌تونه داده‌های هر مشتری رو از قبل به ترتیب تاریخ فراهم کنه. اول فیلتر مشتری، بعد خوندن پشت‌سرهم از جدید به قدیم، و توقف بعد از بیست نتیجه. همین ترکیب فیلتر و ترتیب، کار غیرضروری رو کم می‌کنه.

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

ترتیب ستون‌ها تو ایندکس مرکب حیاتیه. ایندکسی که اول ⁨customer_id⁩ و بعد ⁨created_at⁩ داره، برای شرط روی همون مشتری مناسبه. به‌تنهایی یا همراه بازه تاریخ. ولی شرط فقط روی ⁨created_at⁩ رو کارآمد پوشش نمی‌ده. چون کلید پیشرو مشتریه و ترتیب سراسری تاریخ تو کل جدول رو نمی‌ده.

راهنمای منبع رو یادتون باشه. اول ستون‌های شرط برابری، بعد ستون بازه یا ⁨Sort⁩. ایندکس باید با شکل واقعی ⁨WHERE⁩ و ⁨ORDER BY⁩ کوئری‌های داغ هم‌خون باشه.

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

اگه همه‌ی ستون‌های مورد نیاز کوئری داخل ایندکس باشن، دیتابیس می‌تونه بدون مراجعه به جدول پاسخ بده. تو ⁨PostgreSQL⁩ این حالت ⁨Index-Only Scan⁩ نامیده می‌شه. ⁨PostgreSQL⁩ و ⁨SQL Server⁩ با ⁨INCLUDE⁩ اجازه می‌دن ستون‌های اضافی رو برای پوشش کوئری به ایندکس اضافه کنید، بدون اینکه ترتیب کلید جست‌وجو رو عوض کنن.

تو مثال منبع، فیلدهای لازم شامل ⁨id⁩، ⁨created_at⁩، ⁨status⁩ و ⁨total⁩ هستن. یادآوری مهم: تو سناریوی توصیف‌شده، ایندکس‌های ⁨PostgreSQL⁩ کلید اصلی رو خودکار داخل ایندکس ذخیره نمی‌کنن. پس اگه کوئری به ⁨id⁩ نیاز داره، باید اون رو هم تو ایندکس بگنجونید. ایندکس بزرگ‌تر فضای بیشتری می‌گیره و روی هر نوشتن هزینه داره. پس این تکنیک رو برای کوئری‌های پرتکرار نگه دارید.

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

شرط باید ⁨Sargable⁩ باشه. یعنی طوری نوشته بشه که ایندکس بتونه اون رو به کار بگیره. اگه روی ستون ایندکس‌شده تابع بذارید، مثلاً برای محدود کردن به سال ۲۰۲۵، ممکنه دیتابیس مجبور بشه هر ردیف رو جداگانه بررسی کنه. شرط بازه‌ای روی همون ستون معمولاً مستقیم با مقدارهای ایندکس کار می‌کنه.

⁨LIKE 'phone%'⁩ به‌عنوان پیشوند می‌تونه از ایندکس استفاده کنه. ولی ⁨LIKE '%phone'⁩ با وایلدکارت ابتدایی از ⁨B-Tree⁩ معمولی بهره نمی‌بره و معمولاً به جست‌وجوی کامل‌متن یا ایندکس تخصصی نیاز داره. تو ⁨MySQL⁩، مقایسه‌ی ستون متنی شماره‌تلفن با عدد می‌تونه تبدیل ضمنی نوع ایجاد کنه و استفاده از ایندکس رو از بین ببره. پس نوع داده‌ها رو هم‌خون نگه دارید.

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

اگه استفاده از تابع اجتناب‌ناپذیر باشه، بعضی دیتابیس‌ها اجازه می‌دن روی خود ⁨Expression⁩ ایندکس بسازید. یعنی همون عبارتی که تو کوئری میاد. مثال منبع، جست‌وجوی ایمیل بدون حساسیت به بزرگی و کوچیکی حروفه. ایندکس روی همون تبدیل، مسیر جست‌وجو رو دوباره قابل‌استفاده می‌کنه.

این راه‌حل رو با محدودیت جست‌وجوی ⁨%phone⁩ اشتباه نگیرید. وایلدکارت ابتدایی معمولاً با ⁨Expression Index⁩ حل نمی‌شه و به ⁨Full-text Search⁩ یا ایندکس تخصصی نیاز داره. ابزار رو با شکل مسئله جور کنید.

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

⁨SELECT *⁩ ممکنه ستون بزرگ و بی‌استفاده، مثل یه ⁨JSON⁩ حجیم، رو بخونه، روی شبکه منتقل کنه، و تو اپلیکیشن ⁨Parse⁩ کنه. حتی اگه رابط کاربری فقط چند فیلد کوچیک بخواد. انتخاب ستون‌ها و ردیف‌های لازم، انتقال داده و پردازش رو کم می‌کنه.

فیلتر، مرتب‌سازی و محدودیت تعداد رو تو دیتابیس انجام بدید، نه بعد از کشیدن همه‌چیز به اپلیکیشن. این کار علاوه بر سرعت، شانس استفاده از ⁨Covering Index⁩ رو هم حفظ می‌کنه. چون ستون‌های اضافه، پوشش ایندکس رو می‌شکنن.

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

مسئله‌ی ⁨N+1⁩ رو با مثال بیست سفارش ببینید. یه کوئری سفارش‌ها رو میاره، بعد برای محصول هر سفارش یه کوئری جدا می‌زنه. بیست کوئری اضافه، مجموعاً بیست‌ویک درخواست تو هر صفحه. تک‌تک کوئری‌ها ممکنه سریع باشن، ولی ⁨Round Trip⁩ شبکه و پردازش جمع می‌شه. و تو رابطه‌های تو‌در‌تو تعداد درخواست‌ها می‌تونه به صدها برسه.

درمان‌های منبع: ⁨Join⁩، کوئری دسته‌ای با ⁨IN⁩، یا ⁨Eager Loading⁩ تو ⁨ORM⁩. علاوه بر مدت هر کوئری، تعداد کوئری تو هر ⁨Request⁩ رو هم پایش کنید. وگرنه صفحه‌ای از کوئری‌های «سریع» می‌تونه تو مجموع کند باشه.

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

سه الگوریتم اصلی ⁨Join⁩ رو ساده ببینید. ⁨Nested Loop⁩ وقتی ورودی بیرونی کوچیکه و کلید داخلی ایندکس داره خوب کار می‌کنه. ولی روی ردیف‌های زیاد بدون ایندکس داخلی می‌تونه خیلی کند بشه. ⁨Hash Join⁩ از ورودی کوچیک‌تر جدول هش می‌سازه و ورودی بزرگ‌تر رو برای تطبیق اسکن می‌کنه. ⁨Merge Join⁩ دو ورودی رو که از قبل روی کلید ⁨Join⁩ مرتب‌ان، همزمان جلو می‌بره.

بهینه‌ساز بر اساس تخمین تعداد ردیف‌ها یکی رو برمی‌گزینه. ایندکس‌گذاری ستون‌های ⁨Join⁩، به‌ویژه ⁨Foreign Key⁩ها، مهمه. یادآوری منبع: ⁨PostgreSQL⁩ برای ستون‌های کلید خارجی به‌صورت خودکار ایندکس نمی‌سازه. پس خودتون باید اون رو در نظر بگیرید.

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

تو صفحه‌بندی عمیق، ⁨OFFSET⁩ هرچه جلوتر برید گرون‌تر می‌شه. برای صفحه‌ی پانصد با بیست آیتم، دیتابیس ممکنه ده هزار ردیف اول رو بخونه و دور بریزه تا فقط بیست تای بعدی رو برگردونه.

⁨Keyset⁩ یا ⁨Cursor Pagination⁩ از ⁨created_at⁩ و ⁨id⁩ آخرین ردیف صفحه‌ی قبل استفاده می‌کنه تا با ایندکس روی همون ستون‌ها مستقیم به موقعیت بعدی برسه. اضافه کردن ⁨id⁩ ترتیب رو یکتا می‌کنه. چون ممکنه چند سفارش ⁨Timestamp⁩ یکسان داشته باشن. هزینه‌ی صفحه‌ی پانصد تقریباً شبیه صفحه‌ی یک می‌مونه، ولی کاربر نمی‌تونه مستقیم به یه شماره‌صفحه‌ی دلخواه بپره. این معامله‌ی اصلیه.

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

بعد از یه ⁨Batch⁩ بزرگ، مثل درج حدود ده میلیون ردیف، آمار ممکنه قدیمی بمونه و تخمین‌ها غلط بشن. دیتابیس‌ها معمولاً آمار رو خودکار تازه می‌کنن، ولی بعد از تغییر بزرگ داده، تازه‌سازی دستی می‌تونه کمک کنه تا ⁨Plan⁩ درست‌تری انتخاب بشه.

توزیع نامتوازن هم مهمه. اگه حدود نود درصد وضعیت ⁨Delivered⁩ و حدود یه درصد ⁨Pending⁩ باشه، ایندکس روی وضعیت برای کوئری‌های ⁨Pending⁩ می‌تونه مفید باشه، ولی برای ⁨Delivered⁩ شاید اسکن کل جدول بهتر باشه. برای همین یه ⁨Prepared Statement⁩ با ⁨Plan⁩ عمومی ممکنه برای بعضی مقدارهای پارامتر عالی و برای بعضی دیگه ضعیف باشه. همون کوئری برای یه مشتری سریع و برای مشتری دیگه کند.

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

هر کوئری کندی با ایندکس حل نمی‌شه. بعضی ⁨Aggregation⁩ها ذاتاً باید حجم زیادی از داده رو پردازش کنن. مثل شمارش حدود پنجاه میلیون سفارش، یا درآمد روزانه‌ی یه سال. اگه داشبورد مرتب همون نتیجه رو می‌خواد، کار رو از مسیر هر ⁨Request⁩ بیرون ببرید.

گزینه‌های منبع: جدول خلاصه، ⁨Materialized View⁩ با تازه‌سازی دوره‌ای، یا ⁨Cache⁩ کوتاه‌مدت وقتی نتیجه‌ی دقیق تا ثانیه لازم نیست. کاربر نتیجه‌ی آماده‌ی کوچیک رو می‌خونه. محاسبه‌ی سنگین جای دیگه و تو زمان دیگه‌ای انجام می‌شه.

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

بهینه‌سازی فقط برای خوندن نیست. درج جداگانه‌ی هر ردیف با ⁨Commit⁩های متعدد پرهزینه‌ست. ردیف‌ها و ⁨Commit⁩ها رو دسته‌ای کنید. تراکنش‌های خیلی طولانی قفل و مسدودسازی رو بیشتر می‌کنن. آپدیت‌های بزرگ رو به دسته‌های کوچیک‌تر بشکنید تا پنجره‌ی قفل کوتاه بمونه.

ایندکس بلااستفاده هزینه‌ی خالصی برای نوشتنه. هر درج و آپدیت باید اون رو هم به‌روز کنه، در حالی که خوندن مفیدی نمی‌ده. ایندکس‌های مرده رو پیدا کنید و حذف کنید تا مسیر نوشتن سبک‌تر بشه.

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

روند تکرارپذیر منبع اینه. کوئری‌های پرهزینه رو بر اساس مجموع زمان پیدا کنید، با ⁨EXPLAIN ANALYZE⁩ طرح رو ببینید، تو هر مرحله فقط یه علت رو اصلاح کنید، با داده‌ی واقع‌گرایانه دوباره اندازه بگیرید، و پایش رو ادامه بدید. تغییرهای رایج: ایندکس، بازنویسی شرط، کم کردن ستون‌ها، رفع ⁨N+1⁩، ⁨Keyset Pagination⁩، و تازه‌سازی آمار.

فرق محیط توسعه‌ی کوچیک با دیتابیس پروداکشن دارای پنجاه میلیون ردیف رو جدی بگیرید. ⁨Plan⁩ و زمان‌ها روی داده‌ی اسباب‌بازی گمراه‌کننده می‌شن. اندازه‌گیری باید به واقعیت نزدیک باشه، و با تغییر داده و الگوی دسترسی، حلقه‌ی پایش رو قطع نکنید.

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

⁨Cache⁩، ⁨Read Replica⁩ و ⁨Sharding⁩ می‌تونن بعداً خیلی مفید باشن. ولی اگه اول کوئری ناکارآمد رو بین ماشین‌های بیشتر پخش کنید، خودِ کار اضافی حذف نمی‌شه. فقط روی زیرساخت بزرگ‌تری پخش می‌شه.

ترتیب درست اینه. اول کوئری رو کارآمد کنید تا کار غیرضروری کم بشه. بعد اگه هنوز به مقیاس افقی نیاز داشتی، ابزارهای مقیاس‌پذیری رو اضافه کنید. بهینه‌سازی پیش‌نیاز مقیاس‌پذیری سالمه، نه رقیب اون.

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

جمع‌بندی. کار غیرضروری دیتابیس رو کم کنید. کوئری‌ها رو بر اساس مجموع زمان انتخاب کنید، ⁨Plan⁩ رو بخونید، ایندکس و شرط رو با شکل کوئری جور کنید، الگوهای واکشی مثل ⁨N+1⁩ و ⁨OFFSET⁩ عمیق رو اصلاح کنید، و نوشتن رو هم فراموش نکنید.

حلقه‌ی اندازه‌گیری، خوندن طرح، اصلاح هدفمند و اندازه‌گیری دوباره رو زنده نگه دارید. و قبل از پخش بار روی ماشین‌های بیشتر، خود کوئری رو کارآمد کنید. سؤال پایانی برای کامنت‌ها: تو سیستم شما کدوم کوئری بیشترین مجموع زمان دیتابیس رو مصرف می‌کنه؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
