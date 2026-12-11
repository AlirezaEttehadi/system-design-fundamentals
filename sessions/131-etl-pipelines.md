---
theme: default
title: ETL & ELT Pipelines
info: |
  ETL & ELT Pipelines — System Design Fundamentals, Session 131.
  A Persian-narrated educational video covering data fragmentation across
  operational systems, Extract / Transform / Load, full and incremental
  extraction, watermarks, CDC, API safeguards, cleaning and modeling,
  load strategies, staging tables, DAGs and orchestration, idempotency,
  backfills, data quality, schema evolution and data contracts, ETL vs ELT,
  batch vs streaming pipelines, and production best practices.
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
  ogTitle: ETL & ELT Pipelines
  ogDescription: Building the enterprise analytical foundation from fragmented operational data
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Fundamentals · Session 131</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Platforms</div>
<h1 style="font-size: 1.85rem; line-height: 1.1">ETL &amp; ELT Pipelines<br><span style="color:#f4c14a">Building the Enterprise Analytical Foundation</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:28rem">
Extracting, transforming, and loading fragmented operational data into unified, trustworthy analytics
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="30" width="110" height="44" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="75" y="57" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Orders DB</text>
    <rect x="20" y="90" width="110" height="44" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="75" y="117" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Payments</text>
    <rect x="20" y="150" width="110" height="44" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="75" y="177" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Helpdesk</text>
    <rect x="20" y="210" width="110" height="44" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="75" y="237" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Clicks</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="140" :y1="130" :x2="190" :y2="130" color="#5eead4" :width="2" />
    <rect x="200" y="85" width="90" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="245" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">ETL</text>
    <text x="245" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pipeline</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="300" :y1="130" :x2="345" :y2="130" color="#f4c14a" :width="2" />
    <ScGlyph kind="db" :x="380" :y="130" :scale="0.48" label="Warehouse" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="40" y="275" width="340" height="34" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="210" y="297" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Fragmented sources → unified analytics</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سی‌ویکم از مجموعه‌ی <bdi dir="ltr">System Design Fundamentals</bdi>. موضوع این ویدیو <bdi dir="ltr">ETL</bdi> و <bdi dir="ltr">ELT Pipelines</bdi> هست. چطور داده‌های پراکنده‌ی عملیاتی رو به یه زیربنای تحلیلی قابل‌اعتماد تبدیل کنیم.

کسب‌وکارهای مدرن داده رو تو ده‌ها سیستم جدا تولید می‌کنن. سفارش‌ها تو <bdi dir="ltr">PostgreSQL</bdi> هستن، پرداخت‌ها تو <bdi dir="ltr">Stripe</bdi> یا یه <bdi dir="ltr">API</bdi> شخص‌ثالث، تیکت‌های پشتیبانی تو <bdi dir="ltr">Zendesk</bdi> یا ابزار هلپ‌دسک، و کلیک‌های وب تو سیستم رهگیری. سؤال‌های کسب‌وکار معمولاً از مرز یه سیستم رد می‌شن. و اگه بخواید مستقیم روی پایگاه‌های عملیاتی این کار رو بکنید، یا سیستم تراکنشی رو خفه می‌کنید، یا تو تعریف‌های متناقض متریک غرق می‌شید.

تو حدود دوازده تا پانزده دقیقه‌ی آینده، <bdi dir="ltr">Extract</bdi>، <bdi dir="ltr">Transform</bdi>، <bdi dir="ltr">Load</bdi>، <bdi dir="ltr">watermark</bdi>، <bdi dir="ltr">CDC</bdi>، <bdi dir="ltr">idempotency</bdi>، <bdi dir="ltr">staging table</bdi>، <bdi dir="ltr">DAG</bdi>، و جابه‌جایی از <bdi dir="ltr">ETL</bdi> به <bdi dir="ltr">ELT</bdi> رو مرور می‌کنیم. شروع کنیم از خود مشکل.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Cross-System Question</div>

# Why Operational DBs Aren't Enough

<div class="sc-lead">One business question · four incompatible data silos</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="80" y="20" width="760" height="50" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Which campaigns bring customers who spend most and file fewest tickets?</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Marketing spend vs support tickets — needs orders · payments · helpdesk · clicks</text>
  </g>
</svg>

<div class="mt-1" style="display:grid; grid-template-columns:repeat(4,1fr); gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem">
    <div class="sc-chip" style="font-size:0.62rem">Postgres</div>
    <div class="sc-card-title mt-2" style="font-size:0.92rem">Orders DB</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">OLTP · live checkouts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem">
    <div class="sc-chip gold" style="font-size:0.62rem">API</div>
    <div class="sc-card-title mt-2" style="font-size:0.92rem">Payment Gateway</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Stripe / external</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.65rem">
    <div class="sc-chip teal" style="font-size:0.62rem">SaaS</div>
    <div class="sc-card-title mt-2" style="font-size:0.92rem">Helpdesk Tool</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Zendesk tickets</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.65rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#fb7185; color:#fecaca">Events</div>
    <div class="sc-card-title mt-2" style="font-size:0.92rem">Clickstream</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Web analytics</div>
  </div>
</div>

<div v-click class="sc-chip bad mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Heavy analytical scans lock / slow OLTP · external data is not in that DB · IDs, formats, and timezones clash
</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید فروشگاه آنلاین این سؤال رو می‌پرسه. کدوم کمپین‌های بازاریابی مشتری‌هایی میارن که بیشترین خرج رو می‌کنن و کمترین تیکت پشتیبانی رو ثبت می‌کنن؟ برای جواب باید هزینه‌ی بازاریابی رو با سفارش‌ها، پرداخت‌ها، تیکت‌ها و کلیک‌ها وصل کنید.

نمی‌تونید فقط روی پایگاه تراکنشی <bdi dir="ltr">PostgreSQL</bdi> یه <bdi dir="ltr">JOIN</bdi> سنگین شبانه بندازید. اسکن تحلیلی روی <bdi dir="ltr">OLTP</bdi> جدول‌ها رو قفل می‌کنه یا <bdi dir="ltr">checkout</bdi> مشتری رو کند می‌کنه. نصف داده اصلاً داخل اون پایگاه نیست. تو <bdi dir="ltr">API</bdi> پرداخت و هلپ‌دسک ابری زندگی می‌کنه. شناسه‌ها، قالب‌ها و منطقه‌های زمانی هم با هم جور نیستن. این دقیقاً جاییه که پایپ‌لاین تحلیلی وارد می‌شه.

</div>
-->

---
layout: default
class: sc
section: Core
---

<div class="sc-kicker">Definition</div>

# What is ETL? The Core Triad

<div class="sc-lead">Extract · Transform · Load — usually on a nightly schedule</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="240" height="110" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="150" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Extract</text>
    <text x="150" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Pull from heterogeneous sources</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="280" :y1="95" :x2="330" :y2="95" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="340" y="40" width="240" height="110" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">Transform</text>
    <text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Clean · normalize · join · aggregate</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="590" :y1="95" :x2="640" :y2="95" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="650" y="40" width="240" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="770" y="85" text-anchor="middle" fill="#fde68a" style="font-size:18px" font-weight="800">Load</text>
    <text x="770" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Warehouse · Snowflake / BQ / RS</text>
  </g>
</svg>

<div v-click class="sc-chip gold mt-2 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Typical cadence: run at 2:00 AM so dashboards are ready before business hours
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">ETL</bdi> سه مرحله‌ی کلاسیک داره. <bdi dir="ltr">Extract</bdi> داده رو از منابع ناهمگون عملیاتی می‌کشه. <bdi dir="ltr">Transform</bdi> اون رو پاک، نرمال، <bdi dir="ltr">join</bdi> و تجمیع می‌کنه تا به اسکیماهای استاندارد برسه. <bdi dir="ltr">Load</bdi> مجموعه‌های مدل‌شده رو تو انبار تحلیلی مثل <bdi dir="ltr">Snowflake</bdi>، <bdi dir="ltr">BigQuery</bdi> یا <bdi dir="ltr">Redshift</bdi> می‌نویسه.

معمولاً این کار شبانه زمان‌بندی می‌شه. مثلاً ساعت دو صبح. تا داشبوردها قبل از شروع کار روز آماده باشن. بدون یه پایپ‌لاین مرکزی، هر تیم اسکریپت استخراج و منطق پاکسازی خودش رو می‌نویسه و سه تا تعریف متفاوت از «درآمد روزانه» ظاهر می‌شه. حالا بریم سراغ استراتژی‌های استخراج.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">Extraction Strategy 1</div>

# Full Extract — Read Everything Every Run

<div class="sc-lead">Dump row 1 → row N on every pipeline execution</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="280" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="180" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Source table</text>
    <text x="180" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px">rows 1 … N · full scan</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="340" :y1="80" :x2="420" :y2="80" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="430" y="30" width="200" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="530" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">ETL job</text>
    <text x="530" y="102" text-anchor="middle" fill="#93a6bd" style="font-size:12px">every night</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="650" :y1="80" :x2="720" :y2="80" color="#f4c14a" :width="2.2" flow />
    <rect x="730" y="30" width="150" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="805" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Warehouse</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card good sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.62rem">Pros</div>
    <div class="mt-2 muted" style="font-size:0.82rem; line-height:1.4">Trivial · complete consistency · resets drift</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Cons</div>
    <div class="mt-2 muted" style="font-size:0.82rem; line-height:1.4">500M-row nightly scan · huge I/O, network, compute</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.7rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.62rem">Best fit</div>
    <div class="mt-2 muted" style="font-size:0.82rem; line-height:1.4">Small refs · categories · country codes · initial seed</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اولین استراتژی استخراج، <bdi dir="ltr">Full Extract</bdi> هست. هر بار اجرای پایپ‌لاین، کل جدول رو از ردیف یک تا <bdi dir="ltr">N</bdi> می‌خونید. پیاده‌سازی‌ش ساده‌ست، سازگاری کامل می‌ده و انحراف رو صفر می‌کنه.

ولی روی جدول‌های بزرگ فاجعه‌ست. اگه شبانه پانصد میلیون ردیف رو اسکن کنید، دیسک، شبکه و محاسبه‌ی انبار رو می‌خورید. برای جدول‌های مرجع کوچیک مثل دسته‌بندی محصول یا کد کشور عالیه. یا برای <bdi dir="ltr">seed</bdi> اولیه‌ی تاریخی یه پایپ‌لاین جدید. برای سفارش‌های پرترافیک، باید بریم سراغ استخراج افزایشی.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">Extraction Strategy 2</div>

# Incremental Extract via Watermarks

<div class="sc-lead"><code>SELECT * FROM orders WHERE updated_at &gt; :watermark</code></div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="35" width="140" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="90" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Watermark</text>
    <text x="90" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">02:00</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="170" :y1="70" :x2="220" :y2="70" color="#5eead4" :width="2" flow />
    <rect x="230" y="35" width="130" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="295" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Extract Δ</text>
    <text x="295" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">delta rows</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="370" :y1="70" :x2="420" :y2="70" color="#a5b4fc" :width="2" flow />
    <rect x="430" y="35" width="120" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="490" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Transform</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="560" :y1="70" :x2="610" :y2="70" color="#f4c14a" :width="2" flow />
    <rect x="620" y="35" width="100" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="670" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Load</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="730" :y1="70" :x2="780" :y2="70" color="#34d399" :width="2" flow />
    <rect x="790" y="35" width="110" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="845" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Advance</text>
    <text x="845" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">→ 03:00</text>
  </g>
</svg>

<div v-click class="sc-card bad sc-in mt-2" style="--d:.08s; padding:0.75rem 1rem">
  <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Critical rule</div>
  <div class="mt-1 muted" style="font-size:0.92rem">Advance the watermark <b style="color:#eaf0f8">ONLY after the load succeeds</b> — early advance + mid-run failure = permanent data loss</div>
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">Incremental Extract</bdi> با <bdi dir="ltr">watermark</bdi> کار می‌کنه. فقط ردیف‌هایی رو می‌گیرید که <bdi dir="ltr">updated_at</bdi>شون از آخرین نشان ذخیره‌شده جلوتره، معمولاً با <bdi dir="ltr">ORDER BY updated_at ASC</bdi>. جریان عملیاتی اینه. <bdi dir="ltr">watermark</bdi> قبلی رو بخونید، دلتا رو استخراج کنید، تبدیل کنید، <bdi dir="ltr">Load</bdi> کنید، بعد نشان رو جلو ببرید. مثلاً از ساعت دو به سه.

قانون طلایی عملیاتی. <bdi dir="ltr">watermark</bdi> رو فقط بعد از موفقیت کامل <bdi dir="ltr">Load</bdi> جلو ببرید. اگه قبل از اتمام بارگذاری جلو ببرید و جاب وسط کار بمیره، اون برش داده برای همیشه از دست می‌ره. چون اجرای بعدی فکر می‌کنه اون بازه رو قبلاً دیده.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">Watermark Pitfalls</div>

# Edge Cases &amp; The Incremental Blind Spot

<div class="sc-lead">Clock skew · hard deletes · ID-only polling gaps</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Boundary races</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.45; color:#d5e0ee">
      Clock skew or long in-flight commits land with older timestamps
    </div>
    <div class="mt-3" style="color:#a7f3d0; font-size:0.82rem; font-weight:700">
      Fix: overlap last ~5 min · dedupe downstream
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Delete blind spot</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.45; color:#d5e0ee">
      Hard-deleted rows vanish from <code>SELECT</code> — warehouse keeps zombies
    </div>
    <div class="mt-3" style="color:#fecaca; font-size:0.82rem; font-weight:700">
      No delete event ever arrives
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.62rem">ID-based extract</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.45; color:#d5e0ee">
      <code>id &gt; max_id</code> works for append-only logs
    </div>
    <div class="mt-3" style="color:#fde68a; font-size:0.82rem; font-weight:700">
      Blind to updates of existing rows
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">polling</bdi> مبتنی بر زمان لبه‌های خطرناکی داره. انحراف ساعت سرورها، یا تراکنش‌های طولانی که با <bdi dir="ltr">timestamp</bdi> کمی قدیمی‌تر <bdi dir="ltr">commit</bdi> می‌شن، می‌تونن نزدیک مرز پنجره جا بمونن. راه‌حل عملی اینه که پنجره‌ی استخراج رو کمی هم‌پوشان کنید. مثلاً پنج دقیقه‌ی آخر رو دوباره بخونید. و پایین‌دست <bdi dir="ltr">deduplicate</bdi> کنه.

نقطه‌کور حذف. اگه ردیف تو منبع <bdi dir="ltr">hard-delete</bdi> بشه، از نتیجه‌ی <bdi dir="ltr">SELECT</bdi> ناپدید می‌شه و پایپ‌لاین هیچ اطلاعی از حذف نمی‌گیره. تو انبار «زامبی» می‌مونه. استخراج مبتنی بر <bdi dir="ltr">ID</bdi> هم فقط برای لاگ‌های <bdi dir="ltr">append-only</bdi> خوبه و به‌روزرسانی ردیف‌های قبلی رو اصلاً نمی‌بینه. برای بستن این شکاف‌ها می‌ریم سراغ <bdi dir="ltr">CDC</bdi>.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">Extraction Strategy 3</div>

# Log-Based Change Data Capture (CDC)

<div class="sc-lead">Read the commit log · not heavy table scans</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="db" :x="110" :y="75" :scale="0.5" label="PostgreSQL WAL" :labelSize="11" />
    <text x="110" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or MySQL Binlog</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="180" :y1="75" :x2="260" :y2="75" color="#5eead4" :width="2.2" flow />
    <rect x="270" y="40" width="160" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="350" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Debezium</text>
    <text x="350" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CDC connector</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="440" :y1="75" :x2="520" :y2="75" color="#d8b4fe" :width="2.2" flow />
    <ScGlyph kind="queue" :x="580" :y="75" :scale="0.45" label="Change stream" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="680" y="25" width="210" height="110" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="785" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">INSERT · new order</text>
    <text x="785" y="82" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">UPDATE · refund / status</text>
    <text x="785" y="109" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">DELETE · removed row</text>
  </g>
</svg>

<div class="sc-grid-2 mt-2" style="gap:0.6rem">
  <div class="sc-card good sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.62rem">Advantages</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.45">Captures hard deletes · no timestamp races · commit order · light OLTP load</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.62rem">Trade-off</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.45">Extra infra to configure, monitor, retain logs, and track offsets</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">CDC</bdi> راه‌حل محکم برای محدودیت‌های <bdi dir="ltr">polling</bdi> افزایشیه. به‌جای اسکن جدول، <bdi dir="ltr">WAL</bdi> تو <bdi dir="ltr">PostgreSQL</bdi> یا <bdi dir="ltr">binlog</bdi> تو <bdi dir="ltr">MySQL</bdi> رو می‌خونید، معمولاً با <bdi dir="ltr">Debezium</bdi>، و یه جریان رویداد زنده از <bdi dir="ltr">INSERT</bdi>، <bdi dir="ltr">UPDATE</bdi> و <bdi dir="ltr">DELETE</bdi> می‌سازید.

چون از لاگ <bdi dir="ltr">commit</bdi> داخلی می‌خونه، حذف سخت و به‌روزرسانی‌های میانی رو می‌گیره، رقابت مرز زمانی رو حذف می‌کنه، ترتیب <bdi dir="ltr">commit</bdi> رو دنبال می‌کنه، و بار اسکن سنگین رو از <bdi dir="ltr">OLTP</bdi> برمی‌داره. بهایش زیرساخت اضافه برای پیکربندی، پایش، نگهداری لاگ و ردیابی <bdi dir="ltr">offset</bdi> هست. ولی برای جدول‌های بزرگ و پرنویسه، معمولاً ارزشش رو داره.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">External Sources</div>

# APIs &amp; Production Database Safeguards

<div class="sc-lead">SaaS has no WAL for you · OLTP still needs protection</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem">External SaaS API</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.55; color:#d5e0ee">
      <div>• Pagination — avoid skipped / duplicated pages</div>
      <div>• Rate limits — honor 429 backoff</div>
      <div>• Network retries — can create duplicate records</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Protect production DBs</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.55; color:#d5e0ee">
      <div>• Read from replicas — never primary OLTP</div>
      <div>• Limit concurrent extraction threads</div>
      <div>• Schedule heavy extracts off peak hours</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

برای سرویس‌های <bdi dir="ltr">SaaS</bdi> شخص‌ثالث معمولاً به لاگ تراکنش دسترسی ندارید. باید از <bdi dir="ltr">API</bdi> صفحه به صفحه بکشید. صفحه‌بندی اشتباه باعث پرش یا تکرار صفحه می‌شه، سهمیه‌ی <bdi dir="ltr">rate limit</bdi> با پاسخ <bdi dir="ltr">429</bdi> مجبورتون می‌کنه به <bdi dir="ltr">backoff</bdi>، و <bdi dir="ltr">timeout</bdi> شبکه به‌علاوه‌ی تلاش مجدد می‌تونه رکورد تکراری بسازه. پس پایین‌دست باید <bdi dir="ltr">dedupe</bdi> کنه.

برای پایگاه عملیاتی خودتون هم قوانین طلایی دارید. از <bdi dir="ltr">read replica</bdi> بخونید، نه از نود اولیه‌ی <bdi dir="ltr">OLTP</bdi>. تعداد نخ‌های همزمان استخراج رو محدود کنید. و استخراج‌های سنگین رو خارج از ساعات اوج کسب‌وکار زمان‌بندی کنید. حالا همه‌ی روش‌های استخراج رو کنار هم بذاریم.

</div>
-->

---
layout: default
class: sc
section: Extract
---

<div class="sc-kicker">Comparison</div>

# Extraction Methods Compared

<div class="sc-lead">Pick the cheapest correct strategy for each source</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th>Strategy</th>
      <th>Mechanism</th>
      <th>Best Fit</th>
      <th>Major Caveats</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#bae6fd">Full Extract</td>
      <td>Read entire table</td>
      <td>Small tables, initial loads</td>
      <td>High I/O &amp; latency on large tables</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#99f6e4">Timestamp-based</td>
      <td>Delta via watermark</td>
      <td>Tables with clean <code>updated_at</code></td>
      <td>Misses hard deletes; boundary drift</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#c7d2fe">ID-based</td>
      <td><code>id &gt; max_id</code></td>
      <td>Append-only event logs</td>
      <td>Misses updates &amp; deletes</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#fde68a">CDC</td>
      <td>Tail WAL / binlog</td>
      <td>Large, high-write OLTP</td>
      <td>Operational complexity of log engine</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td style="color:#fecaca">API Calls</td>
      <td>Paged REST / GraphQL</td>
      <td>Third-party SaaS</td>
      <td>Rate limits, pagination, retries</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

پنج تا استراتژی رو کنار هم ببینید. <bdi dir="ltr">Full Extract</bdi> برای جدول کوچیک و بار اول. مبتنی بر <bdi dir="ltr">timestamp</bdi> وقتی ستون <bdi dir="ltr">updated_at</bdi> تمیز دارید. با خطر حذف سخت و انحراف مرز. مبتنی بر <bdi dir="ltr">ID</bdi> فقط برای لاگ‌های افزودنی. <bdi dir="ltr">CDC</bdi> برای <bdi dir="ltr">OLTP</bdi> بزرگ و پرنویسه، با پیچیدگی عملیاتی لاگ. و <bdi dir="ltr">API</bdi> برای <bdi dir="ltr">SaaS</bdi> بیرونی با صفحه‌بندی و محدودیت نرخ.

تو عمل معمولاً چند استراتژی رو با هم ترکیب می‌کنید. مرجع کوچیک رو کامل می‌کشید، سفارش‌ها رو با <bdi dir="ltr">CDC</bdi> یا <bdi dir="ltr">watermark</bdi>، و هلپ‌دسک رو از <bdi dir="ltr">API</bdi>. حالا می‌ریم تو مرحله‌ی <bdi dir="ltr">Transform</bdi>.

</div>
-->

---
layout: default
class: sc
section: Transform
---

<div class="sc-kicker">Transform Stage 1</div>

# Data Cleaning &amp; Deduplication

<div class="sc-lead">Hygiene before modeling — names, case, nulls, retries</div>

<div class="sc-grid-2 mt-2" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.62rem">Name standardization</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      <code>"J Smith"</code> and <code>"John Smith"</code> → one customer entity
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Case normalization</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Mixed-case emails → lowercase trimmed strings
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Null handling</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Impute or flag missing country / metadata fields
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#fb7185; color:#fecaca">Deduplication</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      API timeout retries → duplicates keyed by unique business keys
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مرحله‌ی <bdi dir="ltr">Transform</bdi> از بهداشت داده شروع می‌شه. نام‌ها یکدست نیستن. «<bdi dir="ltr">J Smith</bdi>» و «<bdi dir="ltr">John Smith</bdi>» باید به یه موجودیت مشتری برسن. ایمیل‌ها باید به حروف کوچیک و بدون فاصله‌ی اضافه تبدیل بشن. فیلدهای خالی مثل کشور باید یا پر بشن یا صریحاً پرچم بخورن.

حذف تکرار حیاتیه. وقتی <bdi dir="ltr">API</bdi> <bdi dir="ltr">timeout</bdi> می‌شه و درخواست دوباره ارسال می‌شه، ممکنه دو تا رکورد برای یه رویداد واقعی بیاد. با کلیدهای کسب‌وکار یکتا، مثل شناسه‌ی سفارش یا شناسه‌ی پرداخت، تکرارها رو فیلتر می‌کنید تا داشبوردها دو برابر نشن. بعد می‌ریم سراغ نرمال‌سازی و منطق کسب‌وکار.

</div>
-->

---
layout: default
class: sc
section: Transform
---

<div class="sc-kicker">Transform Stage 2</div>

# Normalization &amp; Business Logic Modeling

<div class="sc-lead">One shared definition of revenue, customers, and time</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Timezone</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Local order times + UTC payments → standardized UTC
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Currency</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      EUR · GBP · JPY → USD via historical exchange rates
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.62rem">Business rules</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Active customers · revenue at order vs settlement · refund exclusions
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.62rem">Pre-aggregations</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Daily revenue tables — avoid repeated warehouse scans
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

لایه‌ی دوم تبدیل، هم‌تراز کردن جهان‌های مختلفه. زمان سفارش ممکنه محلی باشه و زمان پرداخت <bdi dir="ltr">UTC</bdi>. همه باید به <bdi dir="ltr">UTC</bdi> استاندارد برسن. ارزهای مختلف، یورو، پوند، ین، با نرخ تاریخی به یه واحد مثل دلار تبدیل می‌شن.

قوانین کسب‌وکار باید تو پایپ‌لاین قفل بشن. مشتری فعال کیه؟ درآمد تو لحظه‌ی ایجاد سفارش شناسایی می‌شه یا تو تسویه پرداخت؟ بازپرداخت‌ها چطور از گزارش حذف می‌شن؟ اگه اینا تو هر داشبورد جدا تعریف بشن، سه تا عدد متفاوت از درآمد روزانه می‌گیرید. پیش‌تجمیع‌هایی مثل جدول درآمد روزانه هم اسکن‌های تکراری و گرون انبار رو کم می‌کنن. حالا می‌ریم سراغ <bdi dir="ltr">Load</bdi>.

</div>
-->

---
layout: default
class: sc
section: Load
---

<div class="sc-kicker">Load Strategies</div>

# Full Refresh vs Append vs Upsert

<div class="sc-lead">How rows enter the analytical warehouse</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip" style="font-size:0.62rem">Full Refresh</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#bae6fd">Drop / truncate</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Rewrite from scratch. Ideal for small reference tables.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Append</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#99f6e4">Insert at tail</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Immutable logs — click events and append-only facts.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Upsert / Merge</div>
    <div class="sc-card-title mt-3" style="font-size:1rem; color:#fde68a">Insert or update</div>
    <div class="mt-2 muted" style="font-size:0.84rem; line-height:1.4">
      Evolving state: pending → shipped → delivered.
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه تا استراتژی اصلی بارگذاری داریم. <bdi dir="ltr">Full Refresh</bdi> جدول مقصد رو خالی می‌کنه و از نو می‌نویسه. برای مرجع‌های کوچیک عالیه. <bdi dir="ltr">Append</bdi> فقط ردیف جدید ته جدول می‌ذاره. برای لاگ‌های تغییرناپذیر مثل رویداد کلیک. <bdi dir="ltr">Upsert</bdi> یا <bdi dir="ltr">Merge</bdi> کلید جدید رو درج و کلید موجود رو به‌روز می‌کنه. برای وضعیت‌های در حال تکامل مثل سفارش که از <bdi dir="ltr">pending</bdi> به <bdi dir="ltr">shipped</bdi> و بعد <bdi dir="ltr">delivered</bdi> می‌ره.

انتخاب غلط این‌جا یا داده‌ی کهنه می‌سازه یا تکرار بی‌پایان. اسلاید بعد می‌بینیم چطور بارگذاری انبوه و جدول <bdi dir="ltr">staging</bdi> ایمنی رو بالا می‌بره.

</div>
-->

---
layout: default
class: sc
section: Load
---

<div class="sc-kicker">Bulk Loading</div>

# Staging Table Isolation

<div class="sc-lead">Object storage → COPY INTO staging → validate → publish</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="50" width="170" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Object Storage</text>
    <text x="105" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">S3 / GCS Parquet</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="95" :x2="250" :y2="95" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="260" y="50" width="180" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="350" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Staging Table</text>
    <text x="350" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">COPY INTO · isolate</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="450" :y1="95" :x2="500" :y2="95" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="510" y="50" width="160" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="590" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Validate</text>
    <text x="590" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">assertions pass?</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <ScArrow :x1="680" :y1="95" :x2="730" :y2="95" color="#34d399" :width="2.2" flow />
    <rect x="740" y="50" width="160" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="820" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Prod table</text>
    <text x="820" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">merge / swap</text>
  </g>
</svg>

<div v-click class="sc-chip good mt-2 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Dashboards never see half-loaded or corrupted batches
</div>

<!--
<div dir="rtl" lang="fa">

انبارهای مدرن به‌جای هزاران <bdi dir="ltr">INSERT</bdi> تک‌ردیفی، بچ تبدیل‌شده رو به فایل‌های ستونی فشرده تو <bdi dir="ltr">object storage</bdi> مثل <bdi dir="ltr">S3</bdi> یا <bdi dir="ltr">GCS</bdi> می‌نویسن. معمولاً <bdi dir="ltr">Parquet</bdi> یا <bdi dir="ltr">CSV</bdi>. بعد با دستور <bdi dir="ltr">COPY INTO</bdi> با توان بالا به یه <bdi dir="ltr">Staging Table</bdi> می‌ریزن.

دروازه‌ی ایمنی اینجاست. اول تو <bdi dir="ltr">staging</bdi> اعتبارسنجی می‌کنید. فقط اگه ادعاها پاس شدن، به جدول پروداکشن <bdi dir="ltr">merge</bdi> یا تعویض می‌کنید. اگه بچ وسط کار خراب بشه، داشبوردها جدول نیمه‌بارگذاری‌شده یا فاسد رو نمی‌بینن. <bdi dir="ltr">staging</bdi> یه جعبه‌ی ایزوله‌ست که تحلیل زنده رو از شکست جزئی محافظت می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Orchestration
---

<div class="sc-kicker">Orchestration</div>

# Directed Acyclic Graphs (DAGs)

<div class="sc-lead">Dependencies first · then parallel work · no cycles</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="160" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="120" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Load Orders</text>
    <rect x="40" y="120" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="120" y="153" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Load Payments</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="210" :y1="55" :x2="300" :y2="100" color="#5eead4" :width="2" />
    <ScArrow :x1="210" :y1="150" :x2="300" :y2="115" color="#5eead4" :width="2" />
    <rect x="310" y="80" width="200" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="410" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Build Daily Revenue</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="560" y="20" width="170" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="645" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Load Campaigns</text>
    <ScArrow :x1="520" :y1="110" :x2="580" :y2="70" color="#f4c14a" :width="2" />
    <ScArrow :x1="645" :y1="70" :x2="645" :y2="100" color="#f4c14a" :width="2" />
    <rect x="560" y="110" width="220" height="60" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="670" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Marketing Report</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.45rem">
  <span class="sc-chip" style="font-size:0.72rem">Directed · one-way</span>
  <span class="sc-chip teal" style="font-size:0.72rem">Acyclic · no loops</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Airflow · Dagster · Prefect</span>
</div>

<!--
<div dir="rtl" lang="fa">

پایپ‌لاین‌های سازمانی یه <bdi dir="ltr">DAG</bdi> می‌سازن. <bdi dir="ltr">Load Orders</bdi> و <bdi dir="ltr">Load Payments</bdi> می‌تونن موازی اجرا بشن. بعد <bdi dir="ltr">Build Daily Revenue</bdi>. و گزارش بازاریابی فقط وقتی <bdi dir="ltr">Load Campaigns</bdi> و درآمد روزانه آماده‌ان. <bdi dir="ltr">Directed</bdi> یعنی اجرا یک‌طرفه‌ست. <bdi dir="ltr">Acyclic</bdi> یعنی حلقه‌ی بی‌نهایت یا وابستگی دایره‌ای ندارید.

نقش <bdi dir="ltr">orchestrator</bdi>هایی مثل <bdi dir="ltr">Apache Airflow</bdi>، <bdi dir="ltr">Dagster</bdi> یا <bdi dir="ltr">Prefect</bdi> زمان‌بندی، اجبار وابستگی‌ها، تلاش مجدد خودکار و هشدار شکسته. خود تبدیل رو معمولاً <bdi dir="ltr">SQL</bdi>، <bdi dir="ltr">dbt</bdi> یا <bdi dir="ltr">Spark</bdi> اجرا می‌کنن. هماهنگ‌کننده کار رو هماهنگ می‌کنه، نه اینکه همه‌ی منطق کسب‌وکار رو داخل خودش نگه داره.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Reliability</div>

# The Power of Idempotency

<div class="sc-lead"><code>f(f(x)) = f(x)</code> — safe reruns, identical final state</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip bad" style="font-size:0.62rem">Non-idempotent</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.5; color:#d5e0ee">
      Run 1 fails after 500 rows → retry writes 1,000 → result: <b style="color:#fecaca">1,500 rows</b> (500 duplicates)
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.8rem">
    <div class="sc-chip good" style="font-size:0.62rem">Idempotent</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.5; color:#d5e0ee">
      Retry clears/overwrites March 10 partition → re-inserts 1,000 → result: <b style="color:#a7f3d0">exactly 1,000</b>
    </div>
  </div>
</div>

<div v-click class="sc-chip teal mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Prefer partition replacement or upserts over blind append on retry
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">Idempotency</bdi> یعنی اجرای دوباره‌ی پایپ‌لاین همون نتیجه‌ی نهایی رو می‌ده، بدون اثر جانبی اضافه. سناریوی خطرناک. جاب بعد از نوشتن پانصد ردیف به‌خاطر قطع شبکه می‌میره. روی تلاش مجدد هزار ردیف رو دوباره <bdi dir="ltr">append</bdi> می‌کنه و تو مجموع هزار و پانصد ردیف می‌مونه. پانصدتاش تکراریه.

نسخه‌ی امن. برای پارتیشن دهم مارس، اول پارتیشن رو پاک یا بازنویسی می‌کنید، بعد هزار ردیف رو می‌ذارید. نتیجه دقیقاً هزاره. چه یه بار اجرا بشه چه ده بار. <bdi dir="ltr">partition overwrite</bdi> یا <bdi dir="ltr">upsert</bdi> پایه‌ی تلاش مجدد تمیزه و زمینه‌ی <bdi dir="ltr">backfill</bdi> امن رو می‌سازه.

</div>
-->

---
layout: default
class: sc
section: Reliability
---

<div class="sc-kicker">Historical Replay</div>

# Safe Historical Backfills

<div class="sc-lead">Business logic changed · rebuild 365 days without downtime</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="840" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">New rule: revenue excludes refunds · recalculate past 365 days</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="110" width="180" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="130" y="145" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Update transform</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="230" :y1="140" :x2="290" :y2="140" color="#5eead4" :width="2" flow />
    <rect x="300" y="110" width="280" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="440" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Replay daily slices · 365 days</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="590" :y1="140" :x2="650" :y2="140" color="#34d399" :width="2" flow />
    <rect x="660" y="110" width="220" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="770" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Clean history rebuilt</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید کسب‌وکار تعریف درآمد رو عوض می‌کنه تا بازپرداخت‌ها رو حذف کنه و باید سیصد و شصت و پنج روز گذشته دوباره محاسبه بشه. منطق تبدیل رو به‌روز می‌کنید، بعد <bdi dir="ltr">orchestrator</bdi> رو وادار می‌کنید برش‌های روزانه‌ی یه سال رو دوباره اجرا کنه.

چون هر وظیفه‌ی روزانه <bdi dir="ltr">idempotent</bdi> هست و پارتیشن همون روز رو جایگزین می‌کنه، کل تاریخچه بدون <bdi dir="ltr">downtime</bdi> و بدون تکرار فاسد بازسازی می‌شه. بدون <bdi dir="ltr">idempotency</bdi>، <bdi dir="ltr">backfill</bdi> یا داده‌ی دوگانه می‌سازه یا مجبور می‌شید کل انبار رو قفل کنید. این همون قدرتیه که تیم‌های داده وقتی تعریف‌های کسب‌وکار عوض می‌شن بهش تکیه می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Quality
---

<div class="sc-kicker">Data Quality</div>

# Catching Silent Corruptions

<div class="sc-lead">Zero SQL errors · yet revenue looks 100× too high</div>

<div class="sc-card bad sc-in mt-2" style="--d:.08s; padding:0.7rem 0.9rem">
  <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Real failure</div>
  <div class="mt-1 muted" style="font-size:0.88rem">Source starts reporting amounts in <b style="color:#eaf0f8">cents</b> instead of <b style="color:#eaf0f8">dollars</b> — pipeline succeeds, dashboards explode</div>
</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Staging checks</div>
    <div class="mt-2" style="font-size:0.82rem; line-height:1.5; color:#d5e0ee">
      <div>• Non-null on critical keys</div>
      <div>• Uniqueness on primary IDs</div>
      <div>• Value ranges (amount &gt; 0)</div>
      <div>• Row-count anomalies (50,000 vs 50)</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Action on fail</div>
    <div class="mt-2" style="font-size:0.82rem; line-height:1.5; color:#d5e0ee">
      <div>• Halt the pipeline</div>
      <div>• Alert engineers</div>
      <div>• Block load into production warehouse</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

خطاهای معنایی خاموش خطرناک‌تر از کرش سخت پایپ‌لاین‌ان. منبع ناگهان مبلغ رو به‌جای دلار به سنت گزارش می‌کنه. هیچ خطای <bdi dir="ltr">SQL</bdi> نمی‌گیرید، ولی درآمد روی داشبورد صد برابر می‌شه. یا انتظار پنجاه هزار سفارش دارید و فقط پنجاه ردیف می‌رسه. بازم ممکنه جاب «موفق» بشه، مگر اینکه صریحاً چک کنید.

تو <bdi dir="ltr">staging</bdi> ادعاهای خودکار بذارید. غیرتهی بودن کلیدها، یکتایی شناسه‌ها، بازه‌ی مقدار، و تشخیص ناهنجاری تعداد ردیف. ابزارهایی مثل تست‌های <bdi dir="ltr">dbt</bdi> یا <bdi dir="ltr">Great Expectations</bdi> این‌جا رایج‌ان. اگه چک شکست خورد، پایپ‌لاین رو متوقف کنید، به مهندس‌ها هشدار بدید، و بارگذاری به انبار پروداکشن رو مسدود کنید. قبل از اینکه ذی‌نفعان کسب‌وکار عدد غلط رو ببینن.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Schema Evolution</div>

# Handling Change &amp; Data Contracts

<div class="sc-lead">Additive is safe · breaking must fail fast</div>

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th>Schema Mutation</th>
      <th>Category</th>
      <th>Impact</th>
      <th>Action</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#a7f3d0">New optional column</td>
      <td>Additive</td>
      <td>Non-breaking</td>
      <td>Ingest or ignore</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fecaca">Column renamed</td>
      <td>Breaking</td>
      <td>Downstream failure</td>
      <td>Fail fast · alert</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fecaca">Column dropped</td>
      <td>Breaking</td>
      <td>Downstream failure</td>
      <td>Fail fast · alert</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#fecaca">Type changed (int → str)</td>
      <td>Breaking</td>
      <td>Parse / aggregate error</td>
      <td>Fail fast · alert</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Data Contracts: formal producer ↔ consumer interface to prevent surprise breaking changes
</div>

<!--
<div dir="rtl" lang="fa">

تغییر اسکیما دو دسته‌ست. افزودن ستون اختیاری معمولاً غیرشکننده‌ست و می‌تونید جذبش کنید یا نادیده بگیرید. ولی تغییرنام ستون، حذف ستون، یا عوض شدن نوع، مثلاً از عدد صحیح به رشته، شکننده‌ست و پایین‌دست رو می‌شکنه. واکنش درست اینه. سریع شکست بخورید و به تیم داده هشدار بدید، نه اینکه سکوت کنید و داشبورد رو خراب کنید.

<bdi dir="ltr">Data Contracts</bdi> توافق رسمی بین تولیدکننده‌ی داده و مصرف‌کننده‌های پایین‌دسته، تا تیم بالادست نتونه ناگهان اسکیما رو بشکنه. این مرز همکاری، پایپ‌لاین تحلیلی رو از غافلگیری‌های شبانه محافظت می‌کنه. حالا می‌ریم سراغ جابه‌جایی از <bdi dir="ltr">ETL</bdi> به <bdi dir="ltr">ELT</bdi>.

</div>
-->

---
layout: default
class: sc
section: ELT
---

<div class="sc-kicker">Paradigm Shift</div>

# Traditional ETL vs Modern ELT

<div class="sc-lead">Where does transformation happen?</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.65rem">Traditional ETL</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.5; color:#d5e0ee">
      Sources → separate compute (Spark / Informatica) cleans → warehouse stores <b style="color:#eaf0f8">only modeled rows</b>
    </div>
    <div class="mt-3 muted" style="font-size:0.8rem">Historical necessity: expensive warehouse compute &amp; storage</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.65rem">Modern ELT</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.5; color:#d5e0ee">
      Sources → load <b style="color:#99f6e4">raw</b> into warehouse → transform in-warehouse with SQL / dbt
    </div>
    <div class="mt-3 muted" style="font-size:0.8rem">Enabled by decoupled storage &amp; compute (Snowflake / BigQuery)</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو <bdi dir="ltr">ETL</bdi> سنتی، داده قبل از ورود به انبار تو یه موتور محاسبه‌ی جدا مثل <bdi dir="ltr">Spark</bdi> یا <bdi dir="ltr">Informatica</bdi> پاک می‌شد و انبار فقط ردیف‌های مدل‌شده رو نگه می‌داشت. دلیل تاریخی‌ش گرون بودن ذخیره‌سازی و محاسبه‌ی انبار بود.

تو <bdi dir="ltr">ELT</bdi> مدرن، اول داده خام رو مستقیم تو انبار ابری می‌ریزید، بعد با <bdi dir="ltr">SQL</bdi> و <bdi dir="ltr">dbt</bdi> داخل خود انبار تبدیل می‌کنید. جدا شدن ذخیره‌سازی از محاسبه تو <bdi dir="ltr">Snowflake</bdi> و <bdi dir="ltr">BigQuery</bdi> این الگو رو عملی و به‌صرفه کرد. نگهداری داده خام دیگه «اسراف» نیست. سرمایه‌ایه برای چابکی مدل‌سازی.

</div>
-->

---
layout: default
class: sc
section: ELT
---

<div class="sc-kicker">Trade-offs</div>

# Evaluating ETL vs ELT

<div class="sc-lead">Raw retention wins agility · PII still needs discipline</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Traditional ETL</th>
      <th>Modern ELT</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#fde68a">Transform engine</td>
      <td>Separate cluster (Spark)</td>
      <td>Warehouse compute (Snowflake / BQ)</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fde68a">Raw data kept?</td>
      <td>No — discarded after transform</td>
      <td>Yes — retained in raw tables</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fde68a">Fix buggy logic</td>
      <td>Must re-extract from sources</td>
      <td>Re-run SQL on raw data</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#fde68a">Sensitive data (PII)</td>
      <td>Mask before load</td>
      <td>Needs RBAC / column masking in DW</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td style="color:#fde68a">Tooling</td>
      <td>Spark · Talend · Informatica</td>
      <td>dbt · SQL · warehouse-native</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-2 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Hybrid: strip PII / credentials before load · model business logic inside the warehouse
</div>

<!--
<div dir="rtl" lang="fa">

مقایسه رو روی ابعاد کلیدی ببینید. تو <bdi dir="ltr">ELT</bdi> اگه منطق کسب‌وکار باگ داشته باشه، لازم نیست دوباره از <bdi dir="ltr">Stripe</bdi> و هلپ‌دسک استخراج کنید. فقط <bdi dir="ltr">SQL</bdi> رو روی جدول‌های خام دوباره اجرا می‌کنید. این یه مزیت عملیاتی بزرگه.

ولی داده‌ی حساس و <bdi dir="ltr">PII</bdi> بهایش رو داره. تو <bdi dir="ltr">ETL</bdi> سنتی قبل از بارگذاری ماسک می‌شد. تو <bdi dir="ltr">ELT</bdi> باید داخل انبار <bdi dir="ltr">RBAC</bdi> و ماسک ستون سخت‌گیرانه داشته باشید. الگوی ترکیبی رایجه. اعتبارنامه‌ها و <bdi dir="ltr">PII</bdi> رو قبل از <bdi dir="ltr">Load</bdi> سبک حذف کنید، مدل‌سازی کسب‌وکار رو داخل انبار نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Latency
---

<div class="sc-kicker">Latency Continuum</div>

# Batch vs Streaming ETL Pipelines

<div class="sc-lead">Start with batch · stream only when latency demands it</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Batch ETL</div>
    <div class="mt-3" style="font-size:0.86rem; line-height:1.5; color:#d5e0ee">
      Hourly or daily. Cost-effective · simple backfills · executive dashboards &amp; historical reporting
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Streaming ETL</div>
    <div class="mt-3" style="font-size:0.82rem; line-height:1.45; color:#d5e0ee">
      CDC (Debezium) → Kafka → Flink / Kafka Streams → real-time sinks. Sub-second to seconds latency
    </div>
  </div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.08s; padding:0.7rem 0.9rem; border-color:rgba(251,113,133,0.35)">
  <div class="muted" style="font-size:0.88rem; line-height:1.4">
    Streaming wins for fraud and ops freshness — but adds state management, out-of-order events, and harder backfills
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

<bdi dir="ltr">Batch ETL</bdi> ساعتی یا روزانه اجرا می‌شه. ارزون‌تره، <bdi dir="ltr">backfill</bdi> ساده‌تری داره، و برای داشبورد مدیریتی و گزارش تاریخی عالیه. <bdi dir="ltr">Streaming ETL</bdi> مسیر <bdi dir="ltr">CDC</bdi> با <bdi dir="ltr">Debezium</bdi> به <bdi dir="ltr">Kafka</bdi> و بعد پردازنده‌ی جریانی مثل <bdi dir="ltr">Flink</bdi> یا <bdi dir="ltr">Kafka Streams</bdi> رو طی می‌کنه و تأخیر زیرثانیه تا چند ثانیه می‌ده.

جریان برای تشخیص تقلب و عملیات لحظه‌ای داده تازه میاره، ولی مدیریت وضعیت، رویدادهای نامرتب و <bdi dir="ltr">backfill</bdi> سخت رو هم میاره. توصیه‌ی عملی. با <bdi dir="ltr">batch</bdi> شروع کنید و فقط وقتی کسب‌وکار واقعاً به تأخیر پایین نیاز داره برید سراغ استریم. نه چون مد روزه.

</div>
-->

---
layout: default
class: sc
section: Practices
---

<div class="sc-kicker">Production Checklist</div>

# Engineering Best Practices

<div class="sc-lead">Habits that keep analytical platforms trustworthy</div>

<div class="mt-2" style="display:grid; gap:0.38rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Prefer incremental or CDC over full extracts for large tables</span>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Advance watermarks only after a successful load</span>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Make steps idempotent with partition overwrites or upserts</span>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Isolate loads in staging tables before publishing</span>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Enforce automated quality checks (nulls, uniqueness, counts)</span>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Use data contracts against breaking schema changes</span>
  </div>
  <div class="sc-card sc-in" style="--d:.29s; padding:0.5rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.88rem">Retain raw data via ELT where possible for retrospective modeling</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌لیست رو مرور کنیم. برای جدول بزرگ، استخراج کامل رو کنار بذارید و <bdi dir="ltr">incremental</bdi> یا <bdi dir="ltr">CDC</bdi> بگیرید. <bdi dir="ltr">watermark</bdi> رو فقط بعد از <bdi dir="ltr">Load</bdi> موفق جلو ببرید. گام‌ها رو با بازنویسی پارتیشن یا <bdi dir="ltr">upsert</bdi> اکیداً <bdi dir="ltr">idempotent</bdi> کنید. بارگذاری رو تو <bdi dir="ltr">staging table</bdi> ایزوله کنید. چک‌های کیفیت خودکار، تهی نبودن، یکتایی، ناهنجاری تعداد، رو اجباری کنید. <bdi dir="ltr">Data Contracts</bdi> رو برای جلوگیری از تغییر شکننده‌ی اسکیما پیاده کنید. و تا جای ممکن با <bdi dir="ltr">ELT</bdi> داده خام رو نگه دارید تا مدل‌سازی گذشته‌نگر آسون بمونه.

این عادت‌های عملیاتی‌ان که پلتفرم داده رو قابل‌اعتماد، قابل‌نگهداری و مقاوم نگه می‌دارن. حالا جمع‌بندی نهایی.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>
<h1 style="font-size:1.35rem">Summary &amp; Architectural Wrap-Up</h1>
<div class="sc-lead">From fragmented ops data to trustworthy analytics</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Unify</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">ETL / ELT turns siloed systems into reliable analytical models</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Extract well</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Watermarks · CDC · API rate protection</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Protect loads</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Idempotency · staging tables · clean backfills</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Modern ELT</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Cloud warehouses preserve raw data agility</div>
  </div>
</div>

<div class="mt-4 flex gap-3 flex-wrap justify-center">
  <span class="sc-chip teal" style="font-size:0.72rem">Q&amp;A welcome</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Airflow vs dbt · Snowflake vs BigQuery</span>
  <span class="sc-chip good" style="font-size:0.72rem">Comments &amp; feedback</span>
</div>

<!--
<div dir="rtl" lang="fa">

جمع کنیم. <bdi dir="ltr">ETL</bdi> و <bdi dir="ltr">ELT</bdi> سیستم‌های پراکنده رو به مدل‌های تحلیلی قابل‌اعتماد تبدیل می‌کنن. استخراج مطمئن روی <bdi dir="ltr">watermark</bdi>، <bdi dir="ltr">CDC</bdi> و محافظت از <bdi dir="ltr">API</bdi> بنا می‌شه. <bdi dir="ltr">Idempotency</bdi> و <bdi dir="ltr">staging table</bdi> از فساد جلوگیری می‌کنن و <bdi dir="ltr">backfill</bdi> تمیز می‌سازن. <bdi dir="ltr">ELT</bdi> با انبارهای ابری مدرن، داده خام رو نگه می‌داره تا مدل‌سازی چابک بمونه.

ممنون که همراه بودید. تو کامنت‌ها بگید با کدوم ترکیب کار می‌کنید. <bdi dir="ltr">Airflow</bdi> یا <bdi dir="ltr">Dagster</bdi>، <bdi dir="ltr">dbt</bdi> روی <bdi dir="ltr">Snowflake</bdi> یا <bdi dir="ltr">BigQuery</bdi>. و کجا بیشترین درد عملیاتی رو دیدید. سؤال و بازخوردتون برای بهتر شدن جلسه‌های بعدی خیلی به درد می‌خوره. تا ویدیوی بعد مراقب پایپ‌لاین‌ها و داشبوردهاتون باشید.

</div>
-->
