---
theme: default
title: Materialized Views
info: |
  Materialized Views — System Design Fundamentals, Session 71.
  A Persian-narrated educational video covering physically stored query
  results, the analytics dashboard problem, differences from regular views,
  DBMS support and query rewriting limits, creation lifecycle and indexing,
  freshness vs. speed, staleness visibility, NOW() time-filter pitfalls,
  full vs. incremental refresh, CONCURRENTLY and staggered jobs, CDC-driven
  maintenance, cross-service aggregation, CQRS read models, comparison with
  denormalization / summary tables / cache / replicas, and when to use or avoid.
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
  ogTitle: Materialized Views
  ogDescription: Database Internals · Aggregations · CQRS · Freshness & CDC
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 71</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Materialized<br><span style="color:#99f6e4">Views</span></h1>
<div class="mt-3 text-base muted leading-snug">Precomputing Query Results for High-Performance Reads</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Database Internals</span>
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Aggregations</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">CQRS</span>
<span class="sc-chip bad" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Freshness &amp; CDC</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">

<g class="sc-in" style="--d:.06s">
<rect x="16" y="40" width="130" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8"/>
<text x="81" y="72" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Base Tables</text>
<rect x="36" y="92" width="90" height="14" rx="3" fill="rgba(251,113,133,0.35)"/>
<rect x="36" y="114" width="90" height="14" rx="3" fill="rgba(251,113,133,0.28)"/>
<rect x="36" y="136" width="90" height="14" rx="3" fill="rgba(251,113,133,0.22)"/>
<rect x="36" y="158" width="90" height="14" rx="3" fill="rgba(251,113,133,0.18)"/>
<rect x="36" y="180" width="90" height="14" rx="3" fill="rgba(251,113,133,0.14)"/>
<text x="81" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">millions of rows</text>
</g>
<ScArrow :x1="146" :y1="140" :x2="200" :y2="140" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.18s">
<ellipse cx="250" cy="140" rx="46" ry="52" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
<text x="250" y="136" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Precompute</text>
<text x="250" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:11px">once</text>
</g>
<ScArrow :x1="296" :y1="140" :x2="348" :y2="140" color="#5eead4" :width="2" flow />
<g class="sc-in" style="--d:.3s">
<rect x="352" y="70" width="92" height="140" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="398" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Stored</text>
<text x="398" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Result</text>
<rect x="368" y="145" width="60" height="12" rx="3" fill="rgba(52,211,153,0.45)"/>
<rect x="368" y="165" width="60" height="12" rx="3" fill="rgba(52,211,153,0.35)"/>
<rect x="368" y="185" width="60" height="12" rx="3" fill="rgba(52,211,153,0.25)"/>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی هفتادویکم. موضوع امروز ⁨Materialized Views⁩ است: ذخیره‌ی فیزیکی نتیجه‌ی یک کوئری سنگین تا خواندن‌های بعدی دیگر همان کار را تکرار نکنند.

روی اسلاید یک جدول عظیم پایه از یک موتور پیش‌محاسبه می‌گذرد و به یک مجموعه‌ی فشرده و آماده‌ی خواندن تبدیل می‌شود. همین ایده می‌تواند داشبوردها و گزارش‌های تحلیلی را به‌شدت سریع‌تر کند؛ اما در عوض باید با تازگی داده، رفرش، و نگهداری کنار بیایید.

در حدود دوازده تا پانزده دقیقه تعریف، تفاوت با ویوی معمولی، پشتیبانی موتورها، چرخه‌ی ساخت، ⁨Freshness⁩، روش‌های رفرش، ⁨CDC⁩، کاربرد در میکروسرویس و ⁨CQRS⁩، و معیارهای انتخاب را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Scale Pain · Repeated Analytics</div>

# Repeated Analytics on Transactional Tables

<div class="sc-lead" style="font-size: 0.86rem">Dashboard: daily revenue, top products, regional counts</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="200" height="105" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="120" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Dashboard</text>
<text x="120" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px">thousands of opens</text>
<text x="120" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">same stats each time</text>
</g>
<ScArrow :x1="220" :y1="72" :x2="280" :y2="72" color="#fb7185" />
<text x="250" y="58" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">every request</text>
<g class="sc-in" style="--d:.16s">
<rect x="280" y="15" width="320" height="115" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="440" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Full scan + multi-table joins</text>
<text x="440" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:12px">orders · products · regions</text>
<text x="440" y="96" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">4M+ rows regrouped again</text>
</g>
<ScArrow :x1="600" :y1="72" :x2="660" :y2="72" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.26s">
<rect x="660" y="30" width="240" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="780" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Data barely changed</text>
<text x="780" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · memory · disk wasted</text>
</g>
</svg>

<div class="sc-chips mt-3" style="gap: 0.4rem; justify-content:center">
<span class="sc-chip bad" style="font-size: 0.68rem">Scans millions of rows</span>
<span class="sc-chip bad" style="font-size: 0.68rem">Joins multiple tables</span>
<span class="sc-chip gold" style="font-size: 0.68rem">Underlying data barely changes</span>
</div>
<!--
<div dir="rtl" lang="fa">

سناریوی خیلی رایجی را تصور کنید: یک داشبورد مدیریتی که روزانه هزاران بار باز می‌شود و هر بار برای نمایش درآمد روزانه، محصولات برتر، یا شمارش منطقه‌ای، میلیون‌ها ردیف تراکنش را از نو اسکن و گروه‌بندی می‌کند.

هزینه واقعی است—جوین چند جدول، تجمیع، و خواندن دیسک—در حالی که داده‌های پایه بین این درخواست‌ها تغییر چندانی نکرده‌اند. یعنی همان کار سنگین را بارها برای نتیجه‌ای تقریباً ثابت تکرار می‌کنید و ⁨CPU⁩، حافظه و دیسک را می‌سوزانید.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Core Idea · Stored Result</div>

# A Physically Stored Query Result

<div class="sc-lead" style="font-size: 0.86rem">Run the expensive query once → store the resulting rows</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="280" height="155" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="160" y="50" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">orders log</text>
<rect x="45" y="70" width="230" height="18" rx="3" fill="rgba(251,113,133,0.28)"/>
<rect x="45" y="96" width="230" height="18" rx="3" fill="rgba(251,113,133,0.22)"/>
<rect x="45" y="122" width="230" height="18" rx="3" fill="rgba(251,113,133,0.18)"/>
<text x="160" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">millions of order rows</text>
</g>
<ScArrow :x1="300" :y1="95" :x2="380" :y2="95" color="#5eead4" />
<text x="340" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">condense</text>
<g class="sc-in" style="--d:.2s">
<rect x="390" y="35" width="510" height="125" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="645" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Materialized daily revenue</text>
<text x="480" y="100" fill="#93a6bd" style="font-size:13px" class="sc-mono">day</text>
<text x="680" y="100" fill="#93a6bd" style="font-size:13px" class="sc-mono">revenue</text>
<text x="480" y="125" fill="#99f6e4" style="font-size:13px" class="sc-mono">2024-01-01</text>
<text x="680" y="125" fill="#99f6e4" style="font-size:13px" class="sc-mono">$980,000</text>
<text x="480" y="148" fill="#99f6e4" style="font-size:13px" class="sc-mono">2024-01-02</text>
<text x="680" y="148" fill="#99f6e4" style="font-size:13px" class="sc-mono">$1,020,000</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">Subsequent queries read the compact precomputed table — e.g. 1 row per day</div>
</div>
<!--
<div dir="rtl" lang="fa">

تعریف پایه‌ای ⁨Materialized View⁩ این است: برخلاف کوئری معمولی که هر بار از صفر اجرا می‌شود، خروجی به‌صورت فیزیکی روی دیسک ذخیره می‌شود.

یک‌بار کوئری گران را اجرا می‌کنید، ردیف‌های نتیجه را نگه می‌دارید، و درخواست‌های بعدی مستقیماً همین جدول کوچک و آماده را می‌خوانند. مثال کلاسیک: میلیون‌ها سفارش به چند ردیف خلاصه تبدیل می‌شوند—مثلاً یک ردیف برای هر روز با ستون‌های ⁨day⁩ و ⁨revenue⁩.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Architecture · Two Kinds of Views</div>

# Materialized Views vs. Normal Views

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Regular View</div>
<svg viewBox="0 0 400 110" class="sc-svg mt-2">
<rect x="10" y="10" width="90" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="55" y="35" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Query</text>
<ScArrow :x1="100" :y1="30" :x2="140" :y2="30" color="#94a3b8" :width="2" />
<rect x="140" y="10" width="120" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="200" y="35" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Saved definition</text>
<ScArrow :x1="260" :y1="30" :x2="300" :y2="30" color="#94a3b8" :width="2" />
<rect x="300" y="10" width="90" height="40" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="345" y="35" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Base tables</text>
<text x="200" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Re-runs against base tables every time</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Logical abstraction · no stored rows</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.58rem">Materialized View</div>
<svg viewBox="0 0 400 110" class="sc-svg mt-2">
<rect x="40" y="10" width="90" height="40" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="85" y="35" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Query</text>
<ScArrow :x1="130" :y1="30" :x2="180" :y2="30" color="#94a3b8" :width="2" />
<rect x="180" y="10" width="160" height="40" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="260" y="35" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Stored result set</text>
<text x="200" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reads precomputed rows directly</text>
</svg>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Physical table · stored data rows</div>
</div>
</div>

<div v-click class="sc-card gold mt-2" style="padding: 0.45rem 0.85rem; text-align:center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700">Trade-off: read speed vs. data freshness</div>
</div>
<!--
<div dir="rtl" lang="fa">

تفاوت اساسی اینجاست. ⁨Regular View⁩ فقط تعریف کوئری را ذخیره می‌کند—یک میانبر متنی. هر بار که آن را می‌خوانید، کوئری دوباره روی جداول پایه اجرا می‌شود و بار پردازشی کم نمی‌شود؛ فقط انتزاع منطقی می‌دهد.

⁨Materialized View⁩ ردیف‌های نتیجه را فیزیکی نگه می‌دارد و خواندن مستقیم از همان داده‌ی ازپیش‌محاسبه‌شده انجام می‌شود. در ازای این سرعت، باید بپذیرید که داده‌ی دیده‌شده ممکن است لحظه‌ای تازه نباشد. تجارت اصلی همین است: سرعت خواندن در برابر تازگی داده.

</div>
-->

---
layout: default
class: sc
section: Engines
---

<div class="sc-kicker">DBMS Reality · Support Differs</div>

# Engine Support &amp; Query Rewriting

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(52,211,153,0.45); text-align:center">
<div class="sc-chip good" style="font-size: 0.55rem">PostgreSQL &amp; Oracle</div>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800; margin-top:0.45rem; line-height:1.3">Native materialized views</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(244,193,74,0.45); text-align:center">
<div class="sc-chip gold" style="font-size: 0.55rem">SQL Server</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:800; margin-top:0.45rem; line-height:1.3">Indexed Views</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Similar idea · strict rules</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.65rem; border-color: rgba(251,113,133,0.45); text-align:center">
<div class="sc-chip bad" style="font-size: 0.55rem">MySQL</div>
<div style="font-size: 0.88rem; color:#fecaca; font-weight:800; margin-top:0.45rem; line-height:1.3">No native support</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Summary tables via jobs / CDC</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-3">
<g class="sc-in" style="--d:.25s">
<rect x="40" y="12" width="840" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8"/>
<text x="460" y="42" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Query rewriting warning</text>
<text x="460" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:13px">PostgreSQL does not rewrite base-table queries — the app must query the view explicitly</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

پشتیبانی موتورها یکسان نیست. ⁨PostgreSQL⁩ و ⁨Oracle⁩ متریالایزد ویوی بومی دارند. در ⁨SQL Server⁩ مفهوم نزدیکش ⁨Indexed Views⁩ است، ولی با قواعد سخت‌گیرانه. ⁨MySQL⁩ پشتیبانی بومی ندارد؛ معمولاً تیم‌ها با جدول خلاصه و جاب زمان‌بندی‌شده یا ⁨CDC⁩ همان کار را شبیه‌سازی می‌کنند.

هشدار مهم: بیشتر دیتابیس‌ها—از جمله پستگرس—کوئری روی جداول پایه را خودکار به متریالایزد ویو بازنویسی نمی‌کنند. اگر اپلیکیشن همچنان جداول اصلی را بخواند، از نتیجه‌ی ذخیره‌شده استفاده نمی‌شود؛ باید صراحتاً خود ویو را کوئری کنید.

</div>
-->

---
layout: default
class: sc
section: Creation
---

<div class="sc-kicker">Lifecycle · First Build</div>

# Creation Is a Heavy Batch Job

<div class="sc-lead" style="font-size: 0.86rem">Executes full query, stores result, records dependencies</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="30" width="220" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="130" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">1. Run full query</text>
<text x="130" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">can scan 500M rows</text>
</g>
<ScArrow :x1="240" :y1="70" :x2="300" :y2="70" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.16s">
<rect x="300" y="30" width="240" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="420" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">2. Store dataset</text>
<text x="420" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">+ dependency metadata</text>
</g>
<ScArrow :x1="540" :y1="70" :x2="600" :y2="70" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.26s">
<rect x="600" y="30" width="300" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="750" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">3. Index stored rows</text>
<text x="750" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">e.g. unique index on <tspan class="sc-mono">day</tspan></text>
</g>
</svg>

<div class="sc-chips mt-3" style="gap: 0.4rem; justify-content:center">
<span class="sc-chip bad" style="font-size: 0.68rem">First run is a real batch job</span>
<span class="sc-chip teal" style="font-size: 0.68rem">Indexes speed filters, sorts, lookups</span>
</div>
<!--
<div dir="rtl" lang="fa">

ساخت اولیه‌ی متریالایزد ویو مثل یک تسک سنگین بچ است: کوئری کامل را یک‌بار اجرا می‌کند، نتیجه‌ها را ذخیره می‌کند، و متادیتای وابستگی به جداول پایه را ثبت می‌کند. روی جداول خیلی بزرگ—مثلاً پانصد میلیون ردیف—این کار واقعاً سنگین است.

خبر خوب این است که بعد از ذخیره، می‌توانید روی ردیف‌های ذخیره‌شده مثل جدول معمولی ایندکس بگذارید؛ مثلاً یک ایندکس یکتا روی ستون ⁨day⁩. همین ایندکس فیلتر، مرتب‌سازی و جست‌وجوی بعدی را خیلی سریع‌تر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Freshness
---

<div class="sc-kicker">Core Trade-off · Stale Data</div>

# The Core Trade-off: Stale Data

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="15" width="200" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="120" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">1. View refreshed</text>
<text x="120" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" class="sc-mono">revenue = $1,000,000</text>
</g>
<ScArrow :x1="220" :y1="50" :x2="250" :y2="50" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="250" y="15" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="350" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">2. New order</text>
<text x="350" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" class="sc-mono">+$100 in base table</text>
</g>
<ScArrow :x1="450" :y1="50" :x2="480" :y2="50" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="480" y="15" width="200" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="580" y="42" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">3. Dashboard reads</text>
<text x="580" y="65" text-anchor="middle" fill="#fecaca" style="font-size:13px" class="sc-mono">still $1,000,000</text>
</g>
<ScArrow :x1="680" :y1="50" :x2="710" :y2="50" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="710" y="15" width="190" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="805" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4. Later refresh</text>
<text x="805" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:12px" class="sc-mono">$1,000,100</text>
</g>
<g class="sc-in" style="--d:.35s">
<rect x="120" y="120" width="680" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="460" y="155" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Base table moves ahead · materialized view lags until refresh</text>
<text x="460" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Freshness vs. speed — the fundamental trade-off</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

چالش اصلی تازگی داده است. فرض کنید ویو تازه رفرش شده و درآمد را یک میلیون دلار نشان می‌دهد. بعد یک سفارش صد دلاری در جدول پایه ثبت می‌شود. تا رفرش بعدی، داشبورد هنوز همان یک میلیون را می‌خواند—نه یک میلیون و صد.

یعنی جدول پایه جلو افتاده و متریالایزد ویو عقب مانده است. این همان ⁨Staleness⁩ است. تا وقتی رفرش بعدی اجرا نشود، خواننده‌ها داده‌ی قدیمی‌تر می‌بینند. سرعت را خریده اید؛ تازگی لحظه‌ای را موقتاً از دست می‌دهید.

</div>
-->

---
layout: default
class: sc
section: Transparency
---

<div class="sc-kicker">UX · Transparency Over Surprise</div>

# Making Staleness Explicit

<div class="sc-lead" style="font-size: 0.86rem">Store and surface when the view was last refreshed</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="15" width="800" height="130" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="2"/>
<text x="100" y="55" fill="#eaf0f8" style="font-size:18px" font-weight="800">Revenue Summary</text>
<rect x="100" y="75" width="420" height="36" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="310" y="98" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Last updated: 10:45 AM · Refreshes hourly</text>
<text x="700" y="55" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">last_refreshed_at</text>
<text x="700" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800">$1.02M</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; text-align:center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">Store metadata timestamp</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; text-align:center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">Expose in admin tools &amp; metrics</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.65rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Prevent real-time confusion</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

راه‌حل پروداکشن برای ابهام‌زدایی این است که کهنگی را پنهان نکنید—آشکارش کنید. یک متادیتای ⁨last_refreshed_at⁩ ذخیره کنید و زمان آخرین بروزرسانی را در داشبورد، ابزارهای ادمین و متریک‌ها نشان دهید.

برچسبی مثل «داده‌ی داشبورد تا ساعت ۱۰:۴۵» به کاربر می‌گوید اعداد لحظه‌ای نیستند. وقتی عدد زنده با عدد داشبورد فرق دارد، سردرگمی کمتر می‌شود چون انتظار درست شکل گرفته است.

</div>
-->

---
layout: default
class: sc
section: Pitfall
---

<div class="sc-kicker">Pitfall · Dynamic Time Filters</div>

# <span class="sc-mono" style="font-size:1.6rem">NOW()</span> Is Evaluated at Refresh Time

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card bad" style="padding: 0.6rem 0.75rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Anti-pattern</div>
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700; margin-top:0.5rem; line-height:1.4" class="sc-mono">WHERE created_at &gt;= NOW() - INTERVAL '7 days'</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Frozen 7-day snapshot as of refresh hour — not a moving window</div>
</div>
<div v-click class="sc-card good" style="padding: 0.6rem 0.75rem">
<div class="sc-chip good" style="font-size: 0.55rem">Correct pattern</div>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:800; margin-top:0.5rem; line-height:1.35">Store stable daily buckets</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Apply the rolling date filter at query time</div>
</div>
</div>

<svg viewBox="0 0 920 85" class="sc-svg mt-2">
<g class="sc-in" style="--d:.22s">
<rect x="40" y="15" width="380" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="230" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Frozen window baked into the view</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="500" y="15" width="380" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="690" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Stable days · filter when reading</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

اشتباه رایج این است که توابع زمانی داینامیک مثل ⁨NOW()⁩ یا ⁨CURRENT_DATE⁩ را داخل تعریف ویو بگذارید—مثلاً فیلتر هفت روز اخیر. آن عبارت در زمان ساخت یا رفرش ارزیابی می‌شود و یک اسنپ‌شات ثابت از همان ساعت می‌سازد، نه یک پنجره‌ی غلطان.

الگوی درست: در ویو سطل‌های زمانی پایدار ذخیره کنید—مثلاً یک ردیف برای هر روز—و بازه‌ی غلطان هفت‌روزه را هنگام کوئری نهایی روی همان سطل‌ها اعمال کنید. زمان را داخل تعریف فریز نکنید؛ موقع خواندن فیلتر کنید.

</div>
-->

---
layout: default
class: sc
section: Full Refresh
---

<div class="sc-kicker">Strategy 1 · Complete Recomputation</div>

# Full Refresh

<div class="sc-lead" style="font-size: 0.86rem">Drop old result → Re-run full query → Store new dataset</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">Pros</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top:0.4rem">Simple to implement</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Always rebuilds from the source query</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Cons</div>
<div style="font-size: 0.86rem; color:#fecaca; font-weight:800; margin-top:0.4rem">Heavy on large datasets</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem">Standard refresh blocks reads</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="30" y="15" width="420" height="65" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
<text x="240" y="42" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Standard refresh · reads blocked</text>
<text x="240" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:12px">lock during replace</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="480" y="15" width="410" height="65" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="685" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">REFRESH … CONCURRENTLY</text>
<text x="685" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:12px">allows reads · needs unique index · extra work</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Full Refresh⁩ یعنی نتیجه‌ی قدیمی را کنار بگذارید، کل کوئری را از نو اجرا کنید، و مجموعه‌ی جدید را جایگزین کنید. پیاده‌سازی‌اش ساده است، اما روی داده‌های خیلی بزرگ سنگین می‌شود.

رفرش معمولی خواندن را مسدود می‌کند. در پستگرس گزینه‌ی ⁨REFRESH MATERIALIZED VIEW CONCURRENTLY⁩ اجازه می‌دهد در حین رفرش همچنان بخوانید، ولی به ایندکس یکتا نیاز دارد و کار کل بیشتری می‌طلبد. سادگی در ازای هزینه‌ی محاسباتی—این همان معامله‌ی رفرش کامل است.

</div>
-->

---
layout: default
class: sc
section: Stagger
---

<div class="sc-kicker">Ops · Protect Capacity</div>

# Staggering Refresh Jobs

<div class="sc-lead" style="font-size: 0.86rem">A full refresh can be the heaviest query in the system</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<text x="60" y="28" fill="#93a6bd" style="font-size:12px">Bad: all at once</text>
<rect x="60" y="40" width="80" height="28" rx="6" fill="rgba(251,113,133,0.45)" stroke="#fb7185"/>
<rect x="150" y="40" width="80" height="28" rx="6" fill="rgba(251,113,133,0.45)" stroke="#fb7185"/>
<rect x="240" y="40" width="80" height="28" rx="6" fill="rgba(251,113,133,0.45)" stroke="#fb7185"/>
<text x="190" y="90" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">CPU spike</text>
<text x="520" y="28" fill="#93a6bd" style="font-size:12px">Good: staggered</text>
<rect x="480" y="40" width="90" height="28" rx="6" fill="rgba(52,211,153,0.35)" stroke="#34d399"/>
<text x="525" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">View A</text>
<rect x="600" y="75" width="90" height="28" rx="6" fill="rgba(94,234,212,0.35)" stroke="#5eead4"/>
<text x="645" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">View B</text>
<rect x="720" y="110" width="90" height="28" rx="6" fill="rgba(244,193,74,0.35)" stroke="#f4c14a"/>
<text x="765" y="128" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">View C</text>
<line x1="460" y1="40" x2="460" y2="150" stroke="#2a3f5c" stroke-width="2"/>
<text x="650" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Spread load across the schedule</text>
</svg>

<div class="sc-card mt-1" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.82rem; color:#fde68a; font-weight:700">Do not run multiple massive refreshes simultaneously</div>
</div>
<!--
<div dir="rtl" lang="fa">

در پروداکشن، مدیریت منابع حیاتی است. رفرش کامل می‌تواند سنگین‌ترین کوئری سیستم باشد. اگر چند ویوی بزرگ را هم‌زمان رفرش کنید، ⁨CPU⁩ و دیسک یک‌باره اوج می‌گیرند و ظرفیت عملیاتی دیتابیس آسیب می‌بیند.

راه‌حل ساده است: زمان‌بندی را فاصله‌دار کنید. ویوهای سنگین را پشت‌سرهم با فاصله اجرا کنید تا بار پخش شود و سرور برای ترافیک واقعی زنده بماند.

</div>
-->

---
layout: default
class: sc
section: Incremental
---

<div class="sc-kicker">Strategy 2 · Delta Only</div>

# Incremental Refresh

<div class="sc-lead" style="font-size: 0.86rem">Update only what changed — process deltas, not full scans</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="35" width="200" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="120" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">10 new orders</text>
<text x="120" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">delta stream</text>
</g>
<ScArrow :x1="220" :y1="80" :x2="280" :y2="80" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.16s">
<rect x="280" y="35" width="240" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="400" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Delta calculator</text>
<text x="400" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">map rows → aggregates</text>
</g>
<ScArrow :x1="520" :y1="80" :x2="580" :y2="80" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.26s">
<rect x="580" y="25" width="320" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="740" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">India revenue += $50</text>
<text x="740" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">touch only changed buckets</text>
<text x="740" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Far cheaper on CPU &amp; disk</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Incremental Refresh⁩ فقط تغییرات را پردازش می‌کند، نه کل جدول را. اگر یک سفارش پنجاه‌دلاری در هند بیاید، به‌جای اسکن دوباره‌ی همه‌ی سفارش‌ها، همان پنجاه دلار را به سطل درآمد هند اضافه می‌کنید.

این کار روی ⁨CPU⁩ و دیسک خیلی ارزان‌تر است، اما باید دلتای ردیف‌ها را ردیابی کنید و بدانید هر تغییر به کدام تجمیع نگاشت می‌شود. سادگی رفرش کامل را ندارید؛ در عوض مقیاس‌پذیری بهتری می‌گیرید.

</div>
-->

---
layout: default
class: sc
section: Complexity
---

<div class="sc-kicker">Limits · Not All Aggregates Increment Easily</div>

# Incremental Maintenance Complexity

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem">Easy to update</div>
<div style="font-size: 1.4rem; color:#a7f3d0; font-weight:800; margin-top:0.55rem" class="sc-mono">SUM · COUNT</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">Simple addition and subtraction</div>
<svg viewBox="0 0 360 50" class="sc-svg mt-2">
<text x="180" y="32" text-anchor="middle" fill="#99f6e4" style="font-size:22px" font-weight="800">+  /  −</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Hard to update</div>
<div style="font-size: 1.15rem; color:#fecaca; font-weight:800; margin-top:0.55rem; line-height:1.35" class="sc-mono">DISTINCT · medians · complex joins</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem">One row change can cascade non-trivially</div>
<svg viewBox="0 0 360 50" class="sc-svg mt-2">
<text x="180" y="32" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">often needs re-evaluation</text>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پیچیدگی ریاضی اینجاست. ⁨SUM⁩ و ⁨COUNT⁩ با یک جمع یا تفریق ساده اصلاح می‌شوند؛ اگر سفارش لغو شود، همان مقدار را کم می‌کنید. اما ⁨COUNT DISTINCT⁩، میانه، یا جوین‌های پیچیده با تغییر یک ردیف به‌راحتی قابل اصلاح نیستند.

یک تغییر کوچک می‌تواند اثر آبشاری غیرپیش‌پاافتاده داشته باشد و گاهی مجبور می‌شوید بخش بزرگی را دوباره محاسبه کنید. رفرش افزایشی قدرتمند است، ولی برای همه‌ی انواع تجمیع یکسان ارزان نیست.

</div>
-->

---
layout: default
class: sc
section: CDC
---

<div class="sc-kicker">Event-Driven · Continuous Maintenance</div>

# Change Data Capture (CDC)

<div class="sc-lead" style="font-size: 0.86rem">Update precomputed totals from the change stream — no full base scans</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="10" y="30" width="160" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="90" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Base DB</text>
<text x="90" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">I / U / D</text>
</g>
<ScArrow :x1="170" :y1="65" :x2="210" :y2="65" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="210" y="30" width="170" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="295" y="60" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">CDC stream</text>
<text x="295" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">from DB log</text>
</g>
<ScArrow :x1="380" :y1="65" :x2="420" :y2="65" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.2s">
<rect x="420" y="30" width="200" height="70" rx="12" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="520" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Aggregation</text>
<text x="520" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">apply deltas</text>
</g>
<ScArrow :x1="620" :y1="65" :x2="660" :y2="65" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="660" y="30" width="240" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="780" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Precomputed totals</text>
<text x="780" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">instantly updated</text>
</g>
</svg>

<div class="sc-chips mt-3" style="gap: 0.35rem; justify-content:center">
<span class="sc-chip teal" style="font-size: 0.65rem">Order created → add</span>
<span class="sc-chip gold" style="font-size: 0.65rem">Order canceled → subtract</span>
<span class="sc-chip" style="font-size: 0.65rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Region changed → adjust both</span>
</div>
<!--
<div dir="rtl" lang="fa">

⁨CDC⁩ تغییرات را مستقیماً از لاگ دیتابیس می‌خواند—درج، به‌روزرسانی، حذف—و یک جریان تغییر می‌سازد. سرویس تجمیع همان دلتاها را اعمال می‌کند و جداول ازپیش‌محاسبه‌شده را بدون اسکن مکرر جداول پایه به‌روز نگه می‌دارد.

الگوی عملی ساده است: سفارش ساخته شد، اضافه کن؛ لغو شد، کم کن؛ منطقه‌اش عوض شد، از سطل قبلی کم و به سطل جدید اضافه کن. این همان نگهداری رویدادمحور متریالایزد ویوهای مدرن است.

</div>
-->

---
layout: default
class: sc
section: Services
---

<div class="sc-kicker">Distributed · Beyond One Database</div>

# Materialized Views Across Services

<div class="sc-lead" style="font-size: 0.86rem">Cross-service aggregation without distributed joins at request time</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="10" width="160" height="48" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="100" y="40" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Orders</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="20" y="70" width="160" height="48" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
<text x="100" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Reviews</text>
</g>
<g class="sc-in" style="--d:.15s">
<rect x="20" y="130" width="160" height="48" rx="10" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="100" y="160" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">Inventory</text>
</g>
<ScArrow :x1="180" :y1="34" :x2="260" :y2="34" color="#5eead4" :width="2" />
<ScArrow :x1="180" :y1="94" :x2="260" :y2="94" color="#5eead4" :width="2" />
<ScArrow :x1="180" :y1="154" :x2="260" :y2="154" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.22s">
<rect x="260" y="55" width="240" height="85" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="380" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Background pipeline</text>
<text x="380" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">merge domain events</text>
</g>
<ScArrow :x1="500" :y1="97" :x2="560" :y2="97" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.3s">
<rect x="560" y="45" width="340" height="105" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
<text x="730" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Product Summary Store</text>
<text x="730" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sales · rating · inventory</text>
<text x="730" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">1 simple local read</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

این الگو فقط برای یک دیتابیس نیست. صفحه‌ی محصول ممکن است به فروش کل، میانگین امتیاز و وضعیت موجودی نیاز داشته باشد، در حالی که هر کدام مال یک میکروسرویس جداست—⁨Orders⁩، ⁨Reviews⁩، ⁨Inventory⁩.

به‌جای جوین توزیع‌شده در زمان درخواست، یک پایپ‌لاین پس‌زمینه رویدادها را در ⁨Product Summary Store⁩ ادغام می‌کند. مسیر درخواست فقط یک خواندن محلی ساده انجام می‌دهد—سریع، پایدار، و بدون فراخوانی همزمان چند سرویس.

</div>
-->

---
layout: default
class: sc
section: CQRS
---

<div class="sc-kicker">Architecture · Command vs. Query</div>

# Materialized Views in CQRS

<div class="sc-lead" style="font-size: 0.86rem">Command Query Responsibility Segregation</div>

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="380" height="150" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="230" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Write Model</text>
<text x="230" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Normalized transactional tables</text>
<text x="230" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" class="sc-mono">Orders · Payments · Shipments</text>
<text x="230" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Commands mutate source of truth</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="500" y="20" width="380" height="150" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="690" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Read Model</text>
<text x="690" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Denormalized materialized views</text>
<text x="690" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px">Shaped for client UIs</text>
<text x="690" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Eventual consistency</text>
</g>
<ScArrow :x1="420" :y1="95" :x2="500" :y2="95" color="#5eead4" dashed />
</svg>
<!--
<div dir="rtl" lang="fa">

در ⁨CQRS⁩ مسیر فرمان و مسیر پرس‌وجو از هم جدا می‌شوند. مدل نوشتن جداول نرمال و تراکنشی است—⁨Orders⁩، ⁨Payments⁩، ⁨Shipments⁩. مدل خواندن متریالایزد ویوهای دنورمال است که دقیقاً برای رابط کاربری شکل گرفته‌اند.

عملکرد دو مسیر از هم جدا می‌شود و خواندن می‌تواند خیلی سریع باشد؛ بهای آن ⁨Eventual Consistency⁩ است: مدل خواندن کمی بعد از نوشتن همگام می‌شود، نه لزوماً در همان لحظه.

</div>
-->

---
layout: default
class: sc
section: Rebuild
---

<div class="sc-kicker">Key Distinction · Derived vs. Entangled</div>

# Materialized Views vs. Denormalization

<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.58rem">Denormalization</div>
<div style="font-size: 0.95rem; color:#fecaca; font-weight:800; margin-top:0.5rem; line-height:1.35">Redundant columns in the primary schema</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Application must keep copies valid on every write</div>
</div>
<div v-click class="sc-card good" style="padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.58rem">Materialized View</div>
<div style="font-size: 0.95rem; color:#a7f3d0; font-weight:800; margin-top:0.5rem; line-height:1.35">Query-defined stored dataset</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem">Can always be discarded and fully rebuilt from source tables</div>
</div>
</div>

<svg viewBox="0 0 920 80" class="sc-svg mt-3">
<g class="sc-in" style="--d:.25s">
<rect x="80" y="15" width="200" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="180" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Base tables</text>
</g>
<ScArrow :x1="280" :y1="40" :x2="360" :y2="40" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.32s">
<rect x="360" y="15" width="200" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="460" y="45" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Drop &amp; rebuild</text>
</g>
<ScArrow :x1="560" :y1="40" :x2="640" :y2="40" color="#5eead4" :width="2" />
<g class="sc-in" style="--d:.4s">
<rect x="640" y="15" width="200" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="740" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Fresh view</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تفاوت معماری مهم است. دنورمالایزیشن ستون‌های تکراری را داخل اسکمای اصلی می‌گذارد و اپلیکیشن باید در هر نوشتن صحت‌شان را حفظ کند. اگر خراب شوند، ترمیم‌شان با مدل اصلی درگیر است.

متریالایزد ویو داده‌ای مشتق‌شده از یک کوئری مشخص است. چون فرمولش معلوم است، اگر خراب یا کهنه شد می‌توانید آن را دور بیندازید و از جداول منبع دوباره بسازید. این قابلیت بازسازی کامل، مرز امنیتی بزرگی نسبت به دنورمالایزیشن درهم‌تنیده است.

</div>
-->

---
layout: default
class: sc
section: Matrix
---

<div class="sc-kicker">Reference · Six Read Strategies</div>

# Read-Optimization Strategy Matrix

<table class="sc-table mt-2" style="font-size: 0.68rem">
<thead>
<tr>
<th>Approach</th>
<th>What it stores</th>
<th>Best when</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#7dd3fc">Regular View</td>
<td>Query definition only</td>
<td>Abstraction · no acceleration</td>
</tr>
<tr>
<td style="color:#f4c14a">Materialized View</td>
<td>Stored query result</td>
<td>Repeated expensive reads · some staleness OK</td>
</tr>
<tr>
<td style="color:#5eead4">Denormalization</td>
<td>Redundant schema fields</td>
<td>Avoid joins on hot write paths</td>
</tr>
<tr>
<td style="color:#c4b5fd">Summary Table</td>
<td>Manual table via jobs / CDC</td>
<td>No native MV support</td>
</tr>
<tr>
<td style="color:#34d399">Cache</td>
<td>In-memory key-value</td>
<td>Ultra-hot simple reads · TTL</td>
</tr>
<tr>
<td style="color:#bae6fd">Read Replica</td>
<td>Full database copy</td>
<td>Offload reads · same queries</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

شش راهکار را کنار هم ببینید. ویوی معمولی فقط تعریف کوئری است و خواندن را سریع نمی‌کند. متریالایزد ویو نتیجه‌ی ذخیره‌شده است برای خواندن‌های گران و تکراری که کمی کهنگی را تحمل می‌کنند. دنورمالایزیشن فیلد تکراری در اسکمای اصلی می‌گذارد تا جوین داغ حذف شود.

جدول خلاصه وقتی مفید است که موتور ویوی بومی ندارد و خودتان با جاب یا ⁨CDC⁩ نگهداری می‌کنید. کش بیرون دیتابیس برای خواندن‌های خیلی داغ و ساده با ⁨TTL⁩ عالی است. ⁨Read Replica⁩ کپی کامل دیتابیس است تا خواندن را از پرایمری جدا کند، بدون تغییر شکل کوئری. انتخاب درست یعنی درک محل ذخیره، عامل به‌روزرسانی، و الگوی دسترسی.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Decision · Ideal Workloads</div>

# When Materialized Views Are a Great Fit

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.55rem">Read-heavy</div>
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:800; margin-top:0.35rem">Expensive calculations, read often</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.55rem">Read ≫ write</div>
<div style="font-size: 0.86rem; color:#99f6e4; font-weight:800; margin-top:0.35rem">e.g. 10,000 reads vs. refresh every 5 min</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Analytics</div>
<div style="font-size: 0.86rem; color:#fde68a; font-weight:800; margin-top:0.35rem">Dashboards and reporting systems</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Heavy queries</div>
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:800; margin-top:0.35rem">Multi-table joins · aggregations · feed baselines</div>
</div>
</div>

<svg viewBox="0 0 920 70" class="sc-svg mt-3">
<rect x="100" y="12" width="720" height="46" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399"/>
<text x="460" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Some staleness acceptable · data changes less often than it is read</text>
</svg>
<!--
<div dir="rtl" lang="fa">

سناریوی ایده‌آل وقتی است که ترافیک خواندن سنگین است و محاسبات گران‌اند، اما داده خیلی کمتر از خواندن‌ها عوض می‌شود—مثلاً ده هزار خواندن در برابر یک رفرش هر پنج دقیقه.

داشبوردهای تحلیلی، گزارش‌گیری، جوین و تجمیع چندجدولی، خلاصه‌های جست‌وجو و پایه‌ی فید کاربری، همه کاندیدای خوب‌اند—به شرطی که کمی کهنگی قابل قبول باشد. اگر نسبت خواندن به نوشتن بالاست، متریالایزد ویو معمولاً می‌درخشد.

</div>
-->

---
layout: default
class: sc
section: Avoid
---

<div class="sc-kicker">Decision · When to Avoid</div>

# When Materialized Views Are a Poor Fit

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.45rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Zero staleness</div>
<div style="font-size: 0.82rem; color:#fecaca; font-weight:800; margin-top:0.3rem">Constantly changing data · instant freshness required</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.55rem">Already fast</div>
<div style="font-size: 0.82rem; color:#fde68a; font-weight:800; margin-top:0.3rem">Queries that are already fast — extra complexity for little gain</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Unbounded patterns</div>
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:800; margin-top:0.3rem">Thousands of unpredictable queries → storage explosion</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.45rem 0.65rem">
<div class="sc-chip bad" style="font-size: 0.55rem">Authoritative decisions</div>
<div style="font-size: 0.82rem; color:#fecaca; font-weight:800; margin-top:0.3rem">Balance checks · inventory reservation — read source tables</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align:center; border-color: rgba(251,113,133,0.45)">
<div style="font-size: 0.82rem; color:#fecaca; font-weight:700">Monitor refresh jobs and alert on lag — silent pipeline failures are dangerous</div>
</div>
<!--
<div dir="rtl" lang="fa">

کجا نباید استفاده کنید؟ وقتی داده مدام عوض می‌شود و تازگی صفر ضروری است. وقتی کوئری از قبل سریع است و پیچیدگی اضافه سودی ندارد. وقتی هزاران الگوی کوئری غیرقابل‌پیش‌بینی دارید و ذخیره‌ی همه‌شان انفجار فضای ذخیره‌سازی می‌سازد.

و مهم‌تر از همه: تصمیم‌های تراکنشی حیاتی—چک موجودی حساب، رزرو نهایی انبار—باید جداول منبع را بخوانند، نه ویوی کهنه. همچنین جاب‌های رفرش را مانیتور کنید و روی تأخیر آلارم بگذارید؛ شکست بی‌صدای پایپ‌لاین خطرناک است.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap · Closing Question</div>

# Key Takeaways

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:800">Freshness for speed</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Materialized views trade freshness for dramatic read acceleration</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:800">Refresh strategy</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Full is simple but heavy · incremental / CDC scales efficiently</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:800">Always rebuildable</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Views can always be rebuilt from the source of truth</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:800">Beyond one DB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Works across services and inside CQRS architectures</div>
</div>
</div>

<svg viewBox="0 0 920 55" class="sc-svg mt-2">
<rect x="40" y="10" width="220" height="35" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="150" y="32" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Base tables</text>
<ScArrow :x1="260" :y1="28" :x2="320" :y2="28" color="#94a3b8" :width="2" />
<rect x="320" y="10" width="260" height="35" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="450" y="32" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Materialized store</text>
<ScArrow :x1="580" :y1="28" :x2="640" :y2="28" color="#94a3b8" :width="2" />
<rect x="640" y="10" width="240" height="35" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="760" y="32" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Fast consumer reads</text>
</svg>

<div v-click class="sc-card gold mt-2" style="padding: 0.5rem 0.85rem; text-align: center; background: rgba(244,193,74,0.08); border-color: rgba(244,193,74,0.4)">
<div style="font-size: 0.86rem; color:#fde68a; font-weight:700">Which slow aggregation in your system could be moved to a materialized view?</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی: متریالایزد ویو تازگی را با سرعت چشمگیر خواندن مبادله می‌کند. رفرش کامل ساده اما سنگین است؛ افزایشی و ⁨CDC⁩ مقیاس بهتری می‌دهند. چون ویو مشتق‌شده است، همیشه می‌توانید آن را از منبع حقیقت دوباره بسازید. و این الگو هم داخل یک دیتابیس، هم بین سرویس‌ها، و هم در ⁨CQRS⁩ کار می‌کند.

سؤال پایانی برای کامنت‌ها: کدام تجمیع کند در سیستم شما می‌تواند به یک متریالایزد ویو منتقل شود؟ تا جلسه‌ی بعد موفق باشید.

</div>
-->
