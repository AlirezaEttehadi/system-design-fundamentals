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

سلام و خوش آمدید به جلسه‌ی صد و سی‌ویکم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨ETL⁩ و ⁨ELT Pipelines⁩ است: چطور داده‌های پراکنده‌ی عملیاتی را به یک زیربنای تحلیلی قابل‌اعتماد تبدیل کنیم.

کسب‌وکارهای مدرن داده را در ده‌ها سیستم جدا تولید می‌کنند. سفارش‌ها در ⁨PostgreSQL⁩ هستند، پرداخت‌ها در ⁨Stripe⁩ یا یک ⁨API⁩ شخص‌ثالث، تیکت‌های پشتیبانی در ⁨Zendesk⁩ یا ابزار هلپ‌دسک، و کلیک‌های وب در سیستم رهگیری. سؤال‌های کسب‌وکار معمولاً از مرز یک سیستم عبور می‌کنند—و اگر بخواهید مستقیم روی پایگاه‌های عملیاتی این کار را بکنید، یا سیستم تراکنشی را خفه می‌کنید، یا در تعریف‌های متناقض متریک غرق می‌شوید.

در حدود دوازده تا پانزده دقیقه‌ی آینده، ⁨Extract⁩، ⁨Transform⁩، ⁨Load⁩، ⁨watermark⁩، ⁨CDC⁩، ⁨idempotency⁩، ⁨staging table⁩، ⁨DAG⁩، و جابه‌جایی از ⁨ETL⁩ به ⁨ELT⁩ را مرور می‌کنیم. شروع کنیم از خود مشکل.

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

فرض کنید فروشگاه آنلاین این سؤال را می‌پرسد: کدام کمپین‌های بازاریابی مشتریانی می‌آورند که بیشترین خرج را می‌کنند و کمترین تیکت پشتیبانی را ثبت می‌کنند؟ برای جواب باید هزینه بازاریابی را با سفارش‌ها، پرداخت‌ها، تیکت‌ها و کلیک‌ها وصل کنید.

نمی‌توانید فقط روی پایگاه تراکنشی ⁨PostgreSQL⁩ یک ⁨JOIN⁩ سنگین شبانه بیندازید. اسکن تحلیلی روی ⁨OLTP⁩ جدول‌ها را قفل می‌کند یا ⁨checkout⁩ مشتری را کند می‌کند. نصف داده اصلاً داخل آن پایگاه نیست—در ⁨API⁩ پرداخت و هلپ‌دسک ابری زندگی می‌کند. شناسه‌ها، قالب‌ها و منطقه‌های زمانی هم با هم جور نیستند. این دقیقاً جایی است که پایپ‌لاین تحلیلی وارد می‌شود.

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

⁨ETL⁩ سه مرحله‌ی کلاسیک دارد. ⁨Extract⁩ داده را از منابع ناهمگون عملیاتی می‌کشد. ⁨Transform⁩ آن را پاک، نرمال، ⁨join⁩ و تجمیع می‌کند تا به اسکیماهای استاندارد برسد. ⁨Load⁩ مجموعه‌های مدل‌شده را در انبار تحلیلی مثل ⁨Snowflake⁩، ⁨BigQuery⁩ یا ⁨Redshift⁩ می‌نویسد.

معمولاً این کار شبانه زمان‌بندی می‌شود—مثلاً ساعت دو صبح—تا داشبوردها قبل از شروع کار روز آماده باشند. بدون یک پایپ‌لاین مرکزی، هر تیم اسکریپت استخراج و منطق پاکسازی خودش را می‌نویسد و سه تعریف متفاوت از «درآمد روزانه» ظاهر می‌شود. حالا وارد استراتژی‌های استخراج شویم.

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

اولین استراتژی استخراج، ⁨Full Extract⁩ است: هر بار اجرای پایپ‌لاین، کل جدول را از ردیف یک تا ⁨N⁩ می‌خوانید. پیاده‌سازی‌اش ساده است، سازگاری کامل می‌دهد و انحراف را صفر می‌کند.

اما روی جدول‌های بزرگ فاجعه است. اگر شبانه پانصد میلیون ردیف را اسکن کنید، دیسک، شبکه و محاسبه‌ی انبار را می‌خورید. برای جدول‌های مرجع کوچک مثل دسته‌بندی محصول یا کد کشور عالی است؛ یا برای ⁨seed⁩ اولیه‌ی تاریخی یک پایپ‌لاین جدید. برای سفارش‌های پرترافیک، باید سراغ استخراج افزایشی برویم.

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

⁨Incremental Extract⁩ با ⁨watermark⁩ کار می‌کند: فقط ردیف‌هایی را می‌گیرید که ⁨updated_at⁩شان از آخرین نشان ذخیره‌شده جلوتر است، معمولاً با ⁨ORDER BY updated_at ASC⁩. جریان عملیاتی این است: ⁨watermark⁩ قبلی را بخوان، دلتا را استخراج کن، تبدیل کن، ⁨Load⁩ کن، بعد نشان را جلو ببر—مثلاً از ساعت دو به سه.

قانون طلایی عملیاتی: ⁨watermark⁩ را فقط بعد از موفقیت کامل ⁨Load⁩ جلو ببرید. اگر قبل از اتمام بارگذاری جلو ببرید و جاب وسط کار بمیرد، آن برش داده برای همیشه از دست می‌رود چون اجرای بعدی فکر می‌کند آن بازه را قبلاً دیده است.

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

⁨polling⁩ مبتنی بر زمان لبه‌های خطرناکی دارد. انحراف ساعت سرورها یا تراکنش‌های طولانی که با ⁨timestamp⁩ کمی قدیمی‌تر ⁨commit⁩ می‌شوند، می‌توانند نزدیک مرز پنجره جا بمانند. راه‌حل عملی این است که پنجره‌ی استخراج را کمی هم‌پوشان کنید—مثلاً پنج دقیقه‌ی آخر را دوباره بخوانید—و پایین‌دست ⁨deduplicate⁩ کنید.

نقطه‌کور حذف: اگر ردیف در منبع ⁨hard-delete⁩ شود، از نتیجه‌ی ⁨SELECT⁩ ناپدید می‌شود و پایپ‌لاین هیچ اطلاعی از حذف نمی‌گیرد؛ در انبار «زامبی» می‌ماند. استخراج مبتنی بر ⁨ID⁩ هم فقط برای لاگ‌های ⁨append-only⁩ خوب است و به‌روزرسانی ردیف‌های قبلی را اصلاً نمی‌بیند. برای بستن این شکاف‌ها سراغ ⁨CDC⁩ می‌رویم.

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

⁨CDC⁩ راه‌حل محکم برای محدودیت‌های ⁨polling⁩ افزایشی است. به‌جای اسکن جدول، ⁨WAL⁩ در ⁨PostgreSQL⁩ یا ⁨binlog⁩ در ⁨MySQL⁩ را می‌خوانید—معمولاً با ⁨Debezium⁩—و یک جریان رویداد زنده از ⁨INSERT⁩، ⁨UPDATE⁩ و ⁨DELETE⁩ می‌سازید.

چون از لاگ ⁨commit⁩ داخلی می‌خواند، حذف سخت و به‌روزرسانی‌های میانی را می‌گیرد، رقابت مرز زمانی را حذف می‌کند، ترتیب ⁨commit⁩ را دنبال می‌کند، و بار اسکن سنگین از ⁨OLTP⁩ برمی‌دارد. بهایش زیرساخت اضافه برای پیکربندی، پایش، نگهداری لاگ و ردیابی ⁨offset⁩ است. اما برای جدول‌های بزرگ و پرنویسه، معمولاً ارزشش را دارد.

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

برای سرویس‌های ⁨SaaS⁩ شخص‌ثالث معمولاً به لاگ تراکنش دسترسی ندارید؛ باید از ⁨API⁩ صفحه به صفحه بکشید. صفحه‌بندی اشتباه باعث پرش یا تکرار صفحه می‌شود، سهمیه‌ی ⁨rate limit⁩ با پاسخ ⁨429⁩ شما را مجبور به ⁨backoff⁩ می‌کند، و ⁨timeout⁩ شبکه به‌علاوه‌ی تلاش مجدد می‌تواند رکورد تکراری بسازد—پس پایین‌دست باید ⁨dedupe⁩ کند.

برای پایگاه عملیاتی خودتان هم قوانین طلایی دارید: از ⁨read replica⁩ بخوانید، نه از نود اولیه‌ی ⁨OLTP⁩؛ تعداد نخ‌های همزمان استخراج را محدود کنید؛ و استخراج‌های سنگین را خارج از ساعات اوج کسب‌وکار زمان‌بندی کنید. حالا همه‌ی روش‌های استخراج را کنار هم بگذاریم.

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

پنج استراتژی را کنار هم ببینید. ⁨Full Extract⁩ برای جدول کوچک و بار اول. مبتنی بر ⁨timestamp⁩ وقتی ستون ⁨updated_at⁩ تمیز دارید—با خطر حذف سخت و انحراف مرز. مبتنی بر ⁨ID⁩ فقط برای لاگ‌های افزودنی. ⁨CDC⁩ برای ⁨OLTP⁩ بزرگ و پرنویسه، با پیچیدگی عملیاتی لاگ. و ⁨API⁩ برای ⁨SaaS⁩ بیرونی با صفحه‌بندی و محدودیت نرخ.

در عمل معمولاً چند استراتژی را با هم ترکیب می‌کنید: مرجع کوچک را کامل می‌کشید، سفارش‌ها را با ⁨CDC⁩ یا ⁨watermark⁩، و هلپ‌دسک را از ⁨API⁩. حالا وارد مرحله‌ی ⁨Transform⁩ می‌شویم.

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

مرحله‌ی ⁨Transform⁩ از بهداشت داده شروع می‌شود. نام‌ها یکدست نیستند: «⁨J Smith⁩» و «⁨John Smith⁩» باید به یک موجودیت مشتری برسند. ایمیل‌ها باید به حروف کوچک و بدون فاصله‌ی اضافه تبدیل شوند. فیلدهای خالی مثل کشور باید یا پر شوند یا صریحاً پرچم بخورند.

حذف تکرار حیاتی است: وقتی ⁨API⁩ ⁨timeout⁩ می‌شود و درخواست دوباره ارسال می‌شود، ممکن است دو رکورد برای یک رویداد واقعی بیاید. با کلیدهای کسب‌وکار یکتا—مثل شناسه‌ی سفارش یا شناسه‌ی پرداخت—تکرارها را فیلتر می‌کنید تا داشبوردها دو برابر نشوند. بعد می‌رویم سراغ نرمال‌سازی و منطق کسب‌وکار.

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

لایه‌ی دوم تبدیل، هم‌تراز کردن جهان‌های مختلف است. زمان سفارش ممکن است محلی باشد و زمان پرداخت ⁨UTC⁩؛ همه باید به ⁨UTC⁩ استاندارد برسند. ارزهای مختلف—یورو، پوند، ین—با نرخ تاریخی به یک واحد مثل دلار تبدیل می‌شوند.

قوانین کسب‌وکار باید در پایپ‌لاین قفل شوند: مشتری فعال کیست؟ درآمد در لحظه‌ی ایجاد سفارش شناسایی می‌شود یا در تسویه پرداخت؟ بازپرداخت‌ها چطور از گزارش حذف می‌شوند؟ اگر این‌ها در هر داشبورد جدا تعریف شوند، سه عدد متفاوت از درآمد روزانه می‌گیرید. پیش‌تجمیع‌هایی مثل جدول درآمد روزانه هم اسکن‌های تکراری و گران انبار را کم می‌کنند. حالا سراغ ⁨Load⁩.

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

سه استراتژی اصلی بارگذاری داریم. ⁨Full Refresh⁩ جدول مقصد را خالی می‌کند و از نو می‌نویسد—برای مرجع‌های کوچک عالی است. ⁨Append⁩ فقط ردیف جدید ته جدول می‌گذارد—برای لاگ‌های تغییرناپذیر مثل رویداد کلیک. ⁨Upsert⁩ یا ⁨Merge⁩ کلید جدید را درج و کلید موجود را به‌روز می‌کند—برای وضعیت‌های در حال تکامل مثل سفارش که از ⁨pending⁩ به ⁨shipped⁩ و بعد ⁨delivered⁩ می‌رود.

انتخاب غلط اینجا یا داده کهنه می‌سازد یا تکرار بی‌پایان. در اسلاید بعد می‌بینیم چطور بارگذاری انبوه و جدول ⁨staging⁩ ایمنی را بالا می‌برد.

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

انبارهای مدرن به‌جای هزاران ⁨INSERT⁩ تک‌ردیفی، بچ تبدیل‌شده را به فایل‌های ستونی فشرده در ⁨object storage⁩ مثل ⁨S3⁩ یا ⁨GCS⁩ می‌نویسند—معمولاً ⁨Parquet⁩ یا ⁨CSV⁩—بعد با دستور ⁨COPY INTO⁩ با توان بالا به یک ⁨Staging Table⁩ می‌ریزند.

دروازه‌ی ایمنی اینجاست: اول در ⁨staging⁩ اعتبارسنجی می‌کنید؛ فقط اگر ادعاها پاس شدند، به جدول پروداکشن ⁨merge⁩ یا تعویض می‌کنید. اگر بچ وسط کار خراب شود، داشبوردها جدول نیمه‌بارگذاری‌شده یا فاسد را نمی‌بینند. ⁨staging⁩ یک جعبه‌ی ایزوله است که تحلیل زنده را از شکست جزئی محافظت می‌کند.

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

پایپ‌لاین‌های سازمانی یک ⁨DAG⁩ می‌سازند: ⁨Load Orders⁩ و ⁨Load Payments⁩ می‌توانند موازی اجرا شوند؛ بعد ⁨Build Daily Revenue⁩؛ و گزارش بازاریابی فقط وقتی ⁨Load Campaigns⁩ و درآمد روزانه آماده‌اند. ⁨Directed⁩ یعنی اجرا یک‌طرفه است؛ ⁨Acyclic⁩ یعنی حلقه‌ی بی‌نهایت یا وابستگی دایره‌ای ندارید.

نقش ⁨orchestrator⁩هایی مثل ⁨Apache Airflow⁩، ⁨Dagster⁩ یا ⁨Prefect⁩ زمان‌بندی، اجبار وابستگی‌ها، تلاش مجدد خودکار و هشدار شکست است. خود تبدیل را معمولاً ⁨SQL⁩، ⁨dbt⁩ یا ⁨Spark⁩ اجرا می‌کنند—هماهنگ‌کننده کار را هماهنگ می‌کند، نه این‌که همه‌ی منطق کسب‌وکار را داخل خودش نگه دارد.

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

⁨Idempotency⁩ یعنی اجرای دوباره‌ی پایپ‌لاین همان نتیجه‌ی نهایی را می‌دهد، بدون اثر جانبی اضافه. سناریوی خطرناک: جاب بعد از نوشتن پانصد ردیف به‌خاطر قطع شبکه می‌میرد؛ روی تلاش مجدد هزار ردیف را دوباره ⁨append⁩ می‌کند و در مجموع هزار و پانصد ردیف می‌ماند—پانصدتایش تکراری است.

نسخه‌ی امن: برای پارتیشن دهم مارس، اول پارتیشن را پاک یا بازنویسی می‌کنید، بعد هزار ردیف را می‌گذارید. نتیجه دقیقاً هزار است—چه یک‌بار اجرا شود چه ده بار. ⁨partition overwrite⁩ یا ⁨upsert⁩ پایه‌ی تلاش مجدد تمیز است و زمینه‌ی ⁨backfill⁩ امن را می‌سازد.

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

فرض کنید کسب‌وکار تعریف درآمد را عوض می‌کند تا بازپرداخت‌ها را حذف کند و باید سیصد و شصت و پنج روز گذشته دوباره محاسبه شود. منطق تبدیل را به‌روز می‌کنید، بعد ⁨orchestrator⁩ را وادار می‌کنید برش‌های روزانه‌ی یک سال را دوباره اجرا کند.

چون هر وظیفه‌ی روزانه ⁨idempotent⁩ است و پارتیشن همان روز را جایگزین می‌کند، کل تاریخچه بدون downtime و بدون تکرار فاسد بازسازی می‌شود. بدون ⁨idempotency⁩، ⁨backfill⁩ یا داده‌ی دوگانه می‌سازد یا مجبور می‌شوید کل انبار را قفل کنید. این همان قدرتی است که تیم‌های داده وقتی تعریف‌های کسب‌وکار عوض می‌شوند به آن تکیه می‌کنند.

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

خطاهای معنایی خاموش خطرناک‌تر از کرش سخت پایپ‌لاین‌اند. منبع ناگهان مبلغ را به‌جای دلار به سنت گزارش می‌کند؛ هیچ خطای ⁨SQL⁩ نمی‌گیرید، اما درآمد روی داشبورد صد برابر می‌شود. یا انتظار پنجاه هزار سفارش دارید و فقط پنجاه ردیف می‌رسد—بازم ممکن است جاب «موفق» شود مگر این‌که صریحاً چک کنید.

در ⁨staging⁩ ادعاهای خودکار بگذارید: غیرتهی بودن کلیدها، یکتایی شناسه‌ها، بازه‌ی مقدار، و تشخیص ناهنجاری تعداد ردیف. ابزارهایی مثل تست‌های ⁨dbt⁩ یا ⁨Great Expectations⁩ اینجا رایج‌اند. اگر چک شکست خورد: پایپ‌لاین را متوقف کنید، به مهندس‌ها هشدار بدهید، و بارگذاری به انبار پروداکشن را مسدود کنید—قبل از این‌که ذی‌نفعان کسب‌وکار عدد غلط را ببینند.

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

تغییر اسکیما دو دسته است. افزودن ستون اختیاری معمولاً غیرشکننده است و می‌توانید جذبش کنید یا نادیده بگیرید. اما تغییرنام ستون، حذف ستون، یا عوض شدن نوع—مثلاً از عدد صحیح به رشته—شکننده است و پایین‌دست را می‌شکند. واکنش درست: سریع شکست بخورید و به تیم داده هشدار دهید، نه این‌که سکوت کنید و داشبورد را خراب کنید.

⁨Data Contracts⁩ توافق رسمی بین تولیدکننده‌ی داده و مصرف‌کننده‌های پایین‌دست است تا تیم بالادست نتواند ناگهان اسکیما را بشکند. این مرز همکاری، پایپ‌لاین تحلیلی را از غافلگیری‌های شبانه محافظت می‌کند. حالا برویم سراغ جابه‌جایی پارادایم از ⁨ETL⁩ به ⁨ELT⁩.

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

در ⁨ETL⁩ سنتی، داده قبل از ورود به انبار در یک موتور محاسبه‌ی جدا مثل ⁨Spark⁩ یا ⁨Informatica⁩ پاک می‌شد و انبار فقط ردیف‌های مدل‌شده را نگه می‌داشت. دلیل تاریخی‌اش گران بودن ذخیره‌سازی و محاسبه‌ی انبار بود.

در ⁨ELT⁩ مدرن، اول داده خام را مستقیم در انبار ابری می‌ریزید، بعد با ⁨SQL⁩ و ⁨dbt⁩ داخل خود انبار تبدیل می‌کنید. جدا شدن ذخیره‌سازی از محاسبه در ⁨Snowflake⁩ و ⁨BigQuery⁩ این الگو را عملی و مقرون‌به‌صرفه کرد: نگهداری داده خام دیگر «اسراف» نیست—سرمایه‌ای برای چابکی مدل‌سازی است.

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

مقایسه را روی ابعاد کلیدی ببینید. در ⁨ELT⁩ اگر منطق کسب‌وکار باگ داشته باشد، لازم نیست دوباره از ⁨Stripe⁩ و هلپ‌دسک استخراج کنید—فقط ⁨SQL⁩ را روی جداول خام دوباره اجرا می‌کنید. این یک مزیت عملیاتی عظیم است.

اما داده حساس و ⁨PII⁩ بهایش را دارد: در ⁨ETL⁩ سنتی قبل از بارگذاری ماسک می‌شد؛ در ⁨ELT⁩ باید داخل انبار ⁨RBAC⁩ و ماسک ستون سخت‌گیرانه داشته باشید. الگوی ترکیبی رایج است: اعتبارنامه‌ها و ⁨PII⁩ را قبل از ⁨Load⁩ سبک حذف کنید، مدل‌سازی کسب‌وکار را داخل انبار نگه دارید.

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

⁨Batch ETL⁩ ساعتی یا روزانه اجرا می‌شود؛ ارزان‌تر است، ⁨backfill⁩ ساده‌تری دارد، و برای داشبورد مدیریتی و گزارش تاریخی عالی است. ⁨Streaming ETL⁩ مسیر ⁨CDC⁩ با ⁨Debezium⁩ به ⁨Kafka⁩ و بعد پردازنده‌ی جریانی مثل ⁨Flink⁩ یا ⁨Kafka Streams⁩ را طی می‌کند و تأخیر زیرثانیه تا چند ثانیه می‌دهد.

جریان برای تشخیص تقلب و عملیات لحظه‌ای داده تازه می‌آورد، اما مدیریت وضعیت، رویدادهای نامرتب و ⁨backfill⁩ سخت را هم می‌آورد. توصیه‌ی عملی: با ⁨batch⁩ شروع کنید و فقط وقتی کسب‌وکار واقعاً به تأخیر پایین نیاز دارد سراغ استریم بروید—نه چون مد روز است.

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

چک‌لیست را مرور کنیم. برای جدول بزرگ، استخراج کامل را کنار بگذارید و ⁨incremental⁩ یا ⁨CDC⁩ بگیرید. ⁨watermark⁩ را فقط بعد از ⁨Load⁩ موفق جلو ببرید. گام‌ها را با بازنویسی پارتیشن یا ⁨upsert⁩ اکیداً ⁨idempotent⁩ کنید. بارگذاری را در ⁨staging table⁩ ایزوله کنید. چک‌های کیفیت خودکار—تهی نبودن، یکتایی، ناهنجاری تعداد—را اجباری کنید. ⁨Data Contracts⁩ را برای جلوگیری از تغییر شکننده‌ی اسکیما پیاده کنید. و تا جای ممکن با ⁨ELT⁩ داده خام را نگه دارید تا مدل‌سازی گذشته‌نگر آسان بماند.

این عادت‌های عملیاتی‌اند که پلتفرم داده را قابل‌اعتماد، قابل‌نگهداری و مقاوم نگه می‌دارند. حالا جمع‌بندی نهایی.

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

جمع‌بندی: ⁨ETL⁩ و ⁨ELT⁩ سیستم‌های پراکنده را به مدل‌های تحلیلی قابل‌اعتماد تبدیل می‌کنند. استخراج مطمئن روی ⁨watermark⁩، ⁨CDC⁩ و محافظت از ⁨API⁩ بنا می‌شود. ⁨Idempotency⁩ و ⁨staging table⁩ از فساد جلوگیری می‌کنند و ⁨backfill⁩ تمیز می‌سازند. ⁨ELT⁩ با انبارهای ابری مدرن، داده خام را نگه می‌دارد تا مدل‌سازی چابک بماند.

از همراهی‌تان ممنونم. در نظرات بگویید با کدام ترکیب کار می‌کنید—⁨Airflow⁩ یا ⁨Dagster⁩، ⁨dbt⁩ روی ⁨Snowflake⁩ یا ⁨BigQuery⁩—و کجا بیشترین درد عملیاتی را دیده‌اید. سؤال و بازخوردتان برای بهتر شدن جلسه‌های بعدی خیلی ارزشمند است. تا ویدیوی بعد مراقب پایپ‌لاین‌ها و داشبوردهایتان باشید.

</div>
-->
