---
theme: default
title: Data Lakes
info: |
  Data Lakes: Architecture, Governance, and Scalable Analytics — System Design
  Fundamentals, Session 132. A Persian-narrated educational video covering
  object storage, multi-engine access, schema-on-read, lake vs warehouse,
  Parquet and partition pruning, medallion architecture, retry-safe Bronze
  ingestion, Silver/Gold transforms, catalogs, small files, compaction,
  governance, deletion across copies, open table formats, and snapshots.
  Running example: a music-streaming app. All slide text is English; speaker
  notes are Persian.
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
  ogTitle: Data Lakes — Architecture, Governance, and Scalable Analytics
  ogDescription: Store first, structure later — from music-app events to governed analytics
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 132</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Platforms</div>
<h1 style="font-size: 1.85rem; line-height: 1.1">Data Lakes<br><span style="color:#f4c14a">Architecture, Governance &amp; Scalable Analytics</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Store First, Structure Later
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="100" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="75" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Music App</text>
    <text x="75" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">events · logs</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="140" :y1="135" :x2="190" :y2="135" color="#5eead4" :width="2" flow />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="200" y="85" width="120" height="100" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="260" y="125" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Data Lake</text>
    <text x="260" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">shared storage</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="330" :y1="110" :x2="375" :y2="70" color="#3a4d68" :width="2" />
    <ScArrow :x1="330" :y1="150" :x2="375" :y2="200" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="380" y="30" width="50" height="70" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="405" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">SQL</text>
    <rect x="380" y="170" width="50" height="70" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="405" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">ML</text>
  </g>
  <g class="sc-in" style="--d:.56s">
    <text x="220" y="275" text-anchor="middle" fill="#93a6bd" style="font-size:12px">App data → shared storage → analytics &amp; ML</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی صد و سی و دوم ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ ⁨Data Lakes⁩: معماری، ⁨governance⁩، و تحلیل توی مقیاس بزرگ. زیرعنوان اسلاید رو ببینید: ⁨Store First, Structure Later⁩. یعنی اول ذخیره کنید، بعد بهش ساختار بدید.

فرض کنید یه اپ پخش موسیقی. هر ثانیه رویداد شنیدن، لاگ دستگاه، جست‌وجو، نمایش تبلیغ، و خودِ فایل‌های صوتی تولید می‌شه. سؤال اینه: یه پلتفرم چطور می‌تونه همه‌ی این شکل‌های داده رو نگه داره، طوری که تیم گزارش، تیم تحقیق، و تیم ⁨ML⁩ هر کدوم مسیر خودشون رو داشته باشن؟ توی این دوازده تا پانزده دقیقه‌ی بعدی، از ⁨ingestion⁩ تا ⁨governance⁩ همین مسیر رو با همون اپ موسیقی می‌ریم.

</div>
-->

---
layout: default
class: sc
section: Shape
---

<div class="sc-kicker">One App · Many Shapes</div>

# One App, Many Data Shapes

<div class="sc-lead">Structured · semi-structured · unstructured — different questions, different fits</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.62rem">Structured</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem; color:#99f6e4">Subscription DB</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Exports of plans, renewals, payments</div>
    <div class="mt-3 sc-chip good" style="font-size:0.58rem">→ Reporting KPIs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.62rem">Semi-structured</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem; color:#fde68a">JSON events &amp; logs</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Listening · search · device · ads</div>
    <div class="mt-3 sc-chip" style="font-size:0.58rem">→ Investigation · features</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.62rem; border-color:#a5b4fc; color:#c7d2fe">Unstructured</div>
    <div class="sc-card-title mt-3" style="font-size:0.95rem; color:#c7d2fe">Audio files</div>
    <div class="mt-2 muted" style="font-size:0.8rem; line-height:1.4">Track masters and encodings</div>
    <div class="mt-3 sc-chip" style="font-size:0.58rem; border-color:#a5b4fc; color:#c7d2fe">→ Model training</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یه اپ، چند شکل داده. خروجی دیتابیس اشتراک معمولاً ساخت‌یافته‌ست و خیلی خوب می‌شینه توی مدل گزارش از پیش‌تعریف‌شده. رویدادهای ⁨JSON⁩ و لاگ‌ها نیمه‌ساخت‌یافته‌ان. برای تحقیق و ساخت ویژگی ⁨ML⁩ انعطاف می‌خوان. فایل‌های صوتی تقریباً ساختار جدولی ندارن و بیشتر خوراک آموزش مدل می‌شن.

نکته اینه: مدل گزارش از پیش‌تعریف‌شده برای بعضی منبع‌ها عالیه. ولی اگه فقط همون رو نگه دارید، سؤال‌هایی که تیم هنوز نپرسیده رو از دست می‌دید. داده رو نزدیک به منبع نگه دارید، جا برای سؤال‌های آینده باز می‌مونه. حالا بریم تعریف ⁨Data Lake⁩ رو ببینیم.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Definition</div>

# What Is a Data Lake?

<div class="sc-lead">One central storage layer for many data shapes</div>

<div class="sc-grid-2 mt-1" style="gap:0.7rem; align-items:start">
  <svg viewBox="0 0 440 220" class="sc-svg">
    <g class="sc-in" style="--d:.08s">
      <rect x="20" y="20" width="400" height="180" rx="18" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
      <text x="220" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Central lake storage</text>
      <rect x="45" y="75" width="100" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="95" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Tables</text>
      <rect x="170" y="75" width="100" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="220" y="105" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">JSON / logs</text>
      <rect x="295" y="75" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
      <text x="345" y="105" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Audio</text>
      <text x="220" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Retain first · model when needed</text>
    </g>
  </svg>
  <div>
    <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem; margin-bottom:0.55rem">
      <div class="sc-chip" style="font-size:0.58rem">Bottled water</div>
      <div class="mt-2 muted" style="font-size:0.82rem; line-height:1.4">Prepared for a known audience — like a warehouse mart</div>
    </div>
    <div class="sc-card sc-in" style="--d:.22s; padding:0.7rem; border-color:rgba(94,234,212,0.45)">
      <div class="sc-chip teal" style="font-size:0.58rem">Natural lake</div>
      <div class="mt-2 muted" style="font-size:0.82rem; line-height:1.4">Dixon’s analogy: preserve flexible inputs; refine later</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Data Lake⁩ یه لایه‌ی مرکزی ذخیره است که چند شکل داده رو با هم نگه می‌داره: جدول، ⁨JSON⁩، لاگ، فایل صوتی. تشبیه معروف ⁨James Dixon⁩ این‌جا به درد می‌خوره. آب معدنی بطری‌شده برای یه مخاطب مشخص آماده‌ست؛ مثل انبار داده که از قبل مدل شده. دریاچه‌ی طبیعی ورودی‌های انعطاف‌پذیر رو نگه می‌داره و بعداً پالایش می‌شه.

به زبون ساده: بطری رو برای یه نفر آماده کردید. دریاچه رو برای سؤال‌های جورواجور نگه داشتید. یه چیز مهم: دریاچه و انبار لزوماً رقیب نیستن. می‌تونن توی یه پلتفرم کنار هم باشن. بعد می‌بینیم ⁨object storage⁩ چطور ذخیره رو از محاسبه جدا می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Foundation</div>

# Object Storage Separates Storage from Compute

<div class="sc-lead">Keep data durable while engines scale independently</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="160" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="120" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Spark job</text>
    <text x="120" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">scale up</text>
    <rect x="240" y="20" width="160" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="320" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">SQL engine</text>
    <text x="320" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">scale out</text>
    <rect x="440" y="20" width="160" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="520" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">ML notebook</text>
    <text x="520" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">burst</text>
    <rect x="700" y="20" width="160" height="70" rx="12" fill="rgba(148,163,184,0.12)" stroke="#94a3b8" />
    <text x="780" y="50" text-anchor="middle" fill="#cbd5e1" style="font-size:12px" font-weight="700">Job stops</text>
    <text x="780" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">data remains</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="120" :y1="100" :x2="120" :y2="140" color="#3a4d68" :width="2" />
    <ScArrow :x1="320" :y1="100" :x2="320" :y2="140" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="100" :x2="520" :y2="140" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="150" width="840" height="65" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="460" y="178" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Object storage · S3 · GCS · ADLS</text>
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Durable shared datasets · HDFS as historical reference</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨object storage⁩ ذخیره رو از محاسبه جدا می‌کنه. مثال‌های رایج: ⁨Amazon S3⁩، ⁨Google Cloud Storage⁩، و ⁨Azure Data Lake Storage⁩. ⁨HDFS⁩ رو فقط به‌عنوان یه مرجع تاریخی در نظر بگیرید. الگوی امروز معمولاً روی ⁨object storage⁩ ابریه.

اگه ⁨job⁩ محاسبه متوقف بشه، داده معمولاً همون‌جا می‌مونه. برای یه بار کاری خاص می‌تونید محاسبه رو بزرگ کنید، بعد دوباره کوچیکش کنید. موتورهای مختلف می‌تونن همون دیتاست رو بخونن. از نظر هزینه و دوام، ذخیره معمولاً ارزون‌تر از یه کلاستر همیشه روشنه، و سرویس‌های ⁨object storage⁩ برای ماندگاری طراحی شدن. عدد مشخصی وعده نمی‌دیم. بعد می‌بینیم چند موتور چطور روی یه داده کار می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Engines
---

<div class="sc-kicker">Shared Datasets</div>

# Many Engines Can Read the Same Data

<div class="sc-lead">Reuse files where practical — agree on what the dataset means</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="140" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="90" y="52" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Spark</text>
    <rect x="180" y="20" width="160" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="260" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Trino / Athena</text>
    <rect x="360" y="20" width="140" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="430" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Python / ML</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="90" :y1="85" :x2="200" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="260" :y1="85" :x2="260" :y2="130" color="#3a4d68" :width="2" />
    <ScArrow :x1="430" :y1="85" :x2="320" :y2="130" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="140" width="280" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="260" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">listening_events</text>
    <text x="260" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shared object files</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="460" y="100" width="420" height="120" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="670" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">Shared agreement layer</text>
    <text x="670" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">metadata · access rules · table defs · file layout</text>
    <text x="670" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">engines must agree on contents</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه دیتاست شنیدن رو در نظر بگیرید. تیم پردازش با ⁨Spark⁩ تبدیلش می‌کنه. تیم تحلیل با ⁨Trino⁩ یا ⁨Athena⁩ کوئری ⁨SQL⁩ می‌زنه. تیم ⁨ML⁩ با ابزارهای ⁨Python⁩ ویژگی می‌سازه. ارزشش اینه که تا جایی که عملی باشه، همون فایل‌ها دوباره مصرف بشن و کپی‌های پراکنده کمتر بشه.

ولی موتورها باید سرِ محتوای دیتاست با هم یکی باشن: متادیتا، قوانین دسترسی، تعریف جدول، و چیدمان فایل‌ها کنار لایه‌ی ذخیره قرار می‌گیرن. بدون این فهم مشترک، سه تیم از یه پوشه سه تا تفسیر جدا می‌سازن. این ما رو می‌رسونه به فرق ⁨schema-on-read⁩ و ⁨schema-on-write⁩.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">When Structure Is Applied</div>

# Schema-on-Read vs Schema-on-Write

<div class="sc-lead">JSON listening event gains a new <code>audio_quality</code> field</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.62rem">Schema-on-write</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      Validate and map fields <b style="color:#fecaca">before</b> load
    </div>
    <div class="mt-3 sc-mono" style="font-size:0.72rem; color:#93a6bd">reject or cast early</div>
    <div class="mt-2 muted" style="font-size:0.78rem">Missing / changed fields handled at ingress</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.62rem">Schema-on-read</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      Retain the payload · apply schema when reading or transforming
    </div>
    <div class="mt-3 sc-mono" style="font-size:0.72rem; color:#99f6e4">keep raw · interpret later</div>
    <div class="mt-2 muted" style="font-size:0.78rem">Revisit interpretation after <code>audio_quality</code> appears</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید رویداد شنیدن ⁨JSON⁩ یه فیلد جدید به اسم ⁨audio_quality⁩ می‌گیره. توی ⁨schema-on-write⁩ ساختار قبل از بارگذاری اعمال می‌شه. فیلدها اعتبارسنجی و نگاشت می‌شن. فیلد گم‌شده یا تغییرکرده معمولاً همون موقع ورود مدیریت می‌شه: رد، تبدیل، یا مهاجرت.

توی ⁨schema-on-read⁩ بار خام نگه داشته می‌شه و اسکیما موقع خوندن یا تبدیل اعمال می‌شه. مسئولیت تفسیر بیشتر با مصرف‌کننده یا ⁨job⁩ تبدیله. فایده‌ش اینه که رویدادهای خام رو می‌تونید بعداً با یه تفسیر جدید دوباره بخونید، درست وقتی که تازه فهمیدید ⁨audio_quality⁩ مهمه. حالا مقایسه‌ی دریاچه و انبار.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Lake · Warehouse</div>

# Data Lake vs Data Warehouse

<div class="sc-lead">Different interfaces for different jobs — often in one platform</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th style="width:22%"></th>
      <th class="up" style="width:39%">Data Lake</th>
      <th class="out" style="width:39%">Data Warehouse</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Inputs &amp; state</td>
      <td>Raw + curated · many shapes</td>
      <td>Modeled · mostly structured</td>
    </tr>
    <tr>
      <td>Schema timing</td>
      <td>Often on read / transform</td>
      <td>Typically on write</td>
    </tr>
    <tr>
      <td>Typical consumers</td>
      <td>Engineers · ML · exploration</td>
      <td>BI · KPI dashboards</td>
    </tr>
    <tr>
      <td>Ops focus</td>
      <td>Files · catalogs · governance</td>
      <td>Tables · SQL semantics · SLAs</td>
    </tr>
  </tbody>
</table>

<div v-click class="mt-3 flex items-center justify-center gap-3">
  <span class="sc-chip teal" style="font-size:0.65rem">Curated lake data</span>
  <span style="color:#5eead4; font-weight:800">→</span>
  <span class="sc-chip gold" style="font-size:0.65rem">Warehouse / mart when needed</span>
</div>

<!--
<div dir="rtl" lang="fa">

جدول رو ردیف‌به‌ردیف ببینید. دریاچه ورودی خام و نیمه‌خام با شکل‌های جورواجور نگه می‌داره. انبار معمولاً مدل‌شده و ساخت‌یافته‌ست. اسکیما توی دریاچه اغلب موقع خوندن یا تبدیل اعمال می‌شه. توی انبار معمولاً موقع نوشتن.

مصرف‌کننده‌ی معمول دریاچه مهندس داده، تیم ⁨ML⁩ و کار اکتشافیه. انبار بیشتر برای داشبورد ⁨KPI⁩ و ⁨BI⁩ه. مسئولیت عملیاتی هم فرق داره: فایل و کاتالوگ و ⁨governance⁩، در برابر جدول و معنای ⁨SQL⁩ و ⁨SLA⁩.

یه داشبورد ⁨KPI⁩ که ⁨curated⁩ شده رو از مسیر انبار سرو کنید. یه کار اکتشافی یا آموزش مدل رو بذارید روی دریاچه. فلش کوچیک می‌گه داده‌ی ⁨curated⁩ دریاچه می‌تونه در صورت نیاز به انبار تغذیه بشه. یه پلتفرم، رابط‌های متفاوت.

</div>
-->

---
layout: default
class: sc
section: Files
---

<div class="sc-kicker">Columnar Analytics</div>

# Why Analytics Uses Columnar Files

<div class="sc-lead">Same listening fields · different physical layout</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem">
    <div class="sc-chip" style="font-size:0.58rem">Row-oriented · CSV / JSON</div>
    <div class="sc-mono mt-3" style="font-size:0.68rem; line-height:1.55; color:#93a6bd">
      {user, track_id, played_ms, …}<br>
      {user, track_id, played_ms, …}<br>
      {user, track_id, played_ms, …}
    </div>
    <div class="mt-2 muted" style="font-size:0.75rem">Whole row touched to reach two columns</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem; border-color:rgba(94,234,212,0.45)">
    <div class="sc-chip teal" style="font-size:0.58rem">Columnar · Parquet / ORC</div>
    <div class="mt-3" style="display:flex; gap:0.4rem; flex-wrap:wrap">
      <span class="sc-chip" style="font-size:0.58rem; border-color:#7dd3fc; color:#bae6fd">user</span>
      <span class="sc-chip gold" style="font-size:0.58rem">track_id</span>
      <span class="sc-chip gold" style="font-size:0.58rem">played_ms</span>
      <span class="sc-chip" style="font-size:0.58rem">…</span>
    </div>
    <div class="mt-3 muted" style="font-size:0.75rem">Project only the columns the query needs</div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.55rem 0.85rem; text-align:center">
  <span class="muted" style="font-size:0.82rem">Landed source events → reusable columnar datasets for analytics</span>
</div>

<!--
<div dir="rtl" lang="fa">

تحلیل معمولاً چند ستون می‌خواد، نه کل ردیف. توی ⁨CSV⁩ یا ⁨JSON⁩ ردیف‌گرا، برای رسیدن به ⁨track_id⁩ و ⁨played_ms⁩ اغلب کل رکورد توی مسیر خوندن قرار می‌گیره. توی ⁨Parquet⁩ یا ⁨ORC⁩ ستونی، مقدارهای هر ستون کنار هم‌ان. موتور می‌تونه فقط همون ستون‌ها رو بخونه. به این می‌گیم ⁨column projection⁩.

کنار هم نشستن مقدارهای مشابه معمولاً به فشرده‌سازی هم کمک می‌کنه. مسیر عملی اینه: رویداد منبع که توی دریاچه نشسته، می‌ره سمت یه دیتاست ستونی که بشه دوباره ازش استفاده کرد. اسلاید بعد می‌بینیم آمار داخل ⁨Parquet⁩ چطور ⁨row group⁩ها رو رد می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Files
---

<div class="sc-kicker">Parquet · Row Groups</div>

# Parquet Statistics Can Skip Row Groups

<div class="sc-lead">Filter: <code>played_ms &gt; 200000</code> · illustrative ranges</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="260" height="120" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4" />
    <text x="160" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Row group 1</text>
    <text x="160" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">played_ms [500, 180000]</text>
    <text x="160" y="135" text-anchor="middle" fill="#fb7185" style="font-size:13px" font-weight="800">SKIP</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="330" y="40" width="260" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Row group 2</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">[150000, 240000]</text>
    <text x="460" y="135" text-anchor="middle" fill="#f4c14a" style="font-size:13px" font-weight="800">READ candidate</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="630" y="40" width="260" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="760" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Row group 3</text>
    <text x="760" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">[220000, 360000]</text>
    <text x="760" y="135" text-anchor="middle" fill="#5eead4" style="font-size:13px" font-weight="800">READ candidate</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">max(group1)=180000 &lt; 200000 → safe to skip · middle still overlaps</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فایل ⁨Parquet⁩ معمولاً به ⁨row group⁩ تقسیم می‌شه و برای ستون‌ها آمار نگه می‌داره. این‌جا سه تا بازه‌ی نمونه‌ای برای ⁨played_ms⁩ داریم. فیلتر ⁨played_ms⁩ بزرگ‌تر از ۲۰۰۰۰۰ رو اعمال کنید.

گروه اول حداکثرش ۱۸۰۰۰۰ـه. پس هیچ ردیفی داخلش این شرط رو نداره و می‌تونید کل گروه رو رد کنید. گروه وسط هنوز با شرط هم‌پوشانی داره و باید بررسی بشه. گروه سوم توی محدوده‌ی محتمله. این ⁨skip⁩ به آمار موجود و پشتیبانی موتور بستگی داره. مثال کیفیه، بنچمارک نیست. بعد می‌ریم سراغ پارتیشن‌بندی ⁨Hive-style⁩.

</div>
-->

---
layout: default
class: sc
section: Partition
---

<div class="sc-kicker">Layout on Disk</div>

# Hive-Style Partitioning

<div class="sc-lead">Organize listening events by event date · <code>key=value</code> folders</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="36" fill="#99f6e4" style="font-size:14px" font-weight="800" class="sc-mono">listening_events/</text>
    <text x="80" y="70" fill="#fde68a" style="font-size:13px" class="sc-mono">year=2026/</text>
    <text x="120" y="104" fill="#bae6fd" style="font-size:13px" class="sc-mono">month=03/</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="160" y="130" width="200" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="260" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">day=13/</text>
    <text x="260" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">*.parquet</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="390" y="130" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="490" y="160" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700" class="sc-mono">day=14/</text>
    <text x="490" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">*.parquet</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="620" y="130" width="200" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="720" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700" class="sc-mono">day=15/</text>
    <text x="720" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:11px">*.parquet</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Hive-style convention: directory names encode partition keys</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پارتیشن‌بندی به سبک ⁨Hive⁩ فایل‌ها رو با پوشه‌های ⁨key=value⁩ سازمان می‌ده. زیر ⁨listening_events/year=2026/month=03/⁩ سه روز رو می‌بینید: ۱۳، ۱۴ و ۱۵. هر کدوم فایل‌های ⁨Parquet⁩ خودش رو داره.

کلید پارتیشن فایل‌ها رو توی گروه‌های قابل‌پیش‌بینی می‌چینه. این‌جا بُعد سازمان‌دهنده، تاریخ رویداد شنیدنه، چون بیشتر گزارش‌های شنیدن روی بازه‌ی زمانی فیلتر می‌شن. اسلاید بعد می‌بینیم فیلتر کوئری چطور پارتیشن رو هرس می‌کنه، و چرا پارتیشن روی ⁨user_id⁩ با کاردینالیتی بالا خطرناکه.

</div>
-->

---
layout: default
class: sc
section: Partition
---

<div class="sc-kicker">Pruning</div>

# Partition Pruning Starts with the Filter

<div class="sc-lead"><code>WHERE year = 2026 AND month = 3 AND day = 14</code></div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <svg viewBox="0 0 440 200" class="sc-svg">
    <g class="sc-in" style="--d:.08s">
      <rect x="20" y="20" width="120" height="55" rx="10" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
      <text x="80" y="52" text-anchor="middle" fill="#64748b" style="font-size:12px" class="sc-mono">day=13</text>
      <rect x="160" y="20" width="120" height="55" rx="10" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
      <text x="220" y="52" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800" class="sc-mono">day=14</text>
      <rect x="300" y="20" width="120" height="55" rx="10" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c" />
      <text x="360" y="52" text-anchor="middle" fill="#64748b" style="font-size:12px" class="sc-mono">day=15</text>
      <text x="220" y="110" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Only March 14 opens</text>
      <text x="220" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Eliminate whole partitions</text>
      <text x="220" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Then skip row groups inside files</text>
    </g>
  </svg>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem; border-color:rgba(251,113,133,0.35)">
    <div class="sc-chip bad" style="font-size:0.58rem">Contrast · user_id partitions</div>
    <div class="mt-3 muted" style="font-size:0.82rem; line-height:1.45">
      High cardinality → huge folder fan-out · many tiny partitions · listing and planning cost rises before bytes are read
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هرس پارتیشن از فیلتر شروع می‌شه. کوئری فقط سال ۲۰۲۶، ماه ۳ و روز ۱۴ رو می‌خواد. پس توی چیدمان قبلی فقط پوشه‌ی ۱۴ مارس باز می‌شه. ۱۳ و ۱۵ حذف می‌شن. این با رد کردن ⁨row group⁩ داخل فایل فرق داره. اول کل پارتیشن‌ها حذف می‌شن، بعد داخل فایل‌های باقی‌مونده آمار ⁨Parquet⁩ می‌تونه ⁨row group⁩ رو رد کنه.

انتخاب کلید پارتیشن باید با فیلترهای رایج کوئری هم‌راستا باشه. اگه روی ⁨user_id⁩ با کاردینالیتی بالا پارتیشن بسازید، هزاران پوشه‌ی ریز می‌گیرید. هزینه‌ی لیست کردن و زمان‌بندی کار بالا می‌ره. بعد لایه‌بندی ⁨Medallion⁩ رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Medallion
---

<div class="sc-kicker">Bronze → Silver → Gold</div>

# Medallion Architecture

<div class="sc-lead">Improve quality in stages · keep Bronze for rebuilds</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="60" width="200" height="110" rx="16" fill="rgba(205,127,50,0.15)" stroke="#d97706" stroke-width="2" />
    <text x="120" y="100" text-anchor="middle" fill="#fdba74" style="font-size:16px" font-weight="800">Bronze</text>
    <text x="120" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">raw listening event</text>
    <text x="120" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">land as-is</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="235" :y1="115" :x2="285" :y2="115" color="#5eead4" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="300" y="60" width="200" height="110" rx="16" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" stroke-width="2" />
    <text x="400" y="100" text-anchor="middle" fill="#e2e8f0" style="font-size:16px" font-weight="800">Silver</text>
    <text x="400" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">validated · deduped</text>
    <text x="400" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">consistent record</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="515" :y1="115" :x2="565" :y2="115" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="580" y="30" width="300" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="730" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Gold · daily aggregate</text>
    <text x="730" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dashboard grain</text>
    <rect x="580" y="130" width="300" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="730" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Gold · ML features</text>
    <text x="730" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:12px">listening-history set</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معماری ⁨Medallion⁩ جریان رو به ⁨Bronze⁩، ⁨Silver⁩ و ⁨Gold⁩ تقسیم می‌کنه. رویداد شنیدن وارد ⁨Bronze⁩ می‌شه، نزدیک به منبع. توی ⁨Silver⁩ اعتبارسنجی و حذف تکرار انجام می‌شه و رکورد یکدست ساخته می‌شه. توی ⁨Gold⁩ یا می‌ره سمت تجمیع روزانه‌ی شنیدن برای داشبورد، یا سمت مجموعه‌ویژگی برای ⁨ML⁩.

توی هر مرحله کیفیت و معنا بهتر می‌شه. نگه داشتن ⁨Bronze⁩ مهمه. اگه منطق پاک‌سازی عوض شد، می‌تونید مجموعه‌های پایین‌دست رو از نو بسازید، بدون اینکه برگردید به سیستم عملیاتی. حالا می‌ریم سراغ چیزی که خیلی تیم‌ها دیر یاد می‌گیرن: ⁨ingestion⁩ امن در برابر ⁨retry⁩.

</div>
-->

---
layout: default
class: sc
section: Bronze
---

<div class="sc-kicker">Retry-Safe Landing</div>

# Make Bronze Ingestion Retry-Safe

<div class="sc-lead">Blind append on retry duplicates · publish behind a commit boundary</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="120" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="80" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Batch export</text>
    <rect x="160" y="20" width="120" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="220" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Stream events</text>
    <rect x="300" y="20" width="100" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="350" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">CDC</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="80" :x2="220" :y2="110" color="#3a4d68" :width="2" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="120" width="360" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="220" y="155" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Interrupted batch → retry</text>
    <text x="220" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Blind append → duplicate rows</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="440" y="100" width="450" height="110" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="665" y="135" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">One publication boundary</text>
    <text x="665" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">staging + supported commit</text>
    <text x="665" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">or replace deterministic batch partition</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Bronze⁩ از ⁨batch export⁩، رویدادهای استریم، و ⁨CDC⁩ یعنی ⁨Change Data Capture⁩ تغذیه می‌شه. حالا یه ⁨batch⁩ قطع می‌شه و دوباره اجرا می‌شه. اگه کورکورانه ⁨append⁩ کنید، رکوردها تکرار می‌شن و خواننده‌ها عدد دوبرابر می‌بینن.

راه‌حل: هویت ⁨batch⁩ یا مرز ⁨commit⁩. داده رو توی ⁨staging⁩ بنویسید و با مکانیزم ⁨commit⁩ پشتیبانی‌شده‌ی جدول یا لایه‌ی نویسنده منتشر کنید. یا اگه استراتژی نوشتن اجازه بده، پارتیشن قطعی همون ⁨batch⁩ رو جایگزین کنید. خواننده نباید نتیجه‌ی ناقص ببینه. نقش نویسنده یا لایه‌ی جدول اینه که انتشار رو اتمی، یا حداقل امن، نگه داره. بعد می‌ریم سراغ ⁨Silver⁩.

</div>
-->

---
layout: default
class: sc
section: Silver
---

<div class="sc-kicker">Consistency Layer</div>

# Silver Makes Records Consistent

<div class="sc-lead">Validate · standardize · deduplicate · quarantine rejects</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.58rem">Invalid</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; color:#fecaca">played_ms = -1</div>
    <div class="mt-2 muted" style="font-size:0.78rem">Fail validation rule</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.58rem">Standardize</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; color:#fde68a">"2026-03-14T…" vs epoch</div>
    <div class="mt-2 muted" style="font-size:0.78rem">One timestamp representation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.58rem">Dedup</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; color:#99f6e4">same event_id twice</div>
    <div class="mt-2 muted" style="font-size:0.78rem">Keep one by known key</div>
  </div>
</div>

<div v-click class="mt-3 sc-card" style="padding:0.6rem 0.85rem; border-color:rgba(251,113,133,0.35)">
  <div style="display:flex; gap:1rem; align-items:center; justify-content:center; flex-wrap:wrap">
    <span class="muted" style="font-size:0.82rem">Trusted Silver path</span>
    <span style="color:#5eead4">→</span>
    <span class="sc-chip bad" style="font-size:0.62rem">Rejected records lane</span>
    <span class="muted" style="font-size:0.78rem">inspect · fix rules · replay</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Silver⁩ رکوردها رو یکدست می‌کنه. سه نمونه‌ی کوچیک: ⁨played_ms⁩ نامعتبر مثل منفی یک. نمایش‌های ناسازگار زمان، رشته‌ی ⁨ISO⁩ در برابر ⁨epoch⁩. و ⁨event_id⁩ تکراری. یه مسیر جدا برای رکوردهای ردشده بذارید تا بتونید ببینید چی افتاده.

تصمیم‌های اعتبارسنجی باید قابل‌بازتولید باشن. همون قانون، همون نتیجه. کلید مشخص برای حذف تکرار، نوع‌های یکنواخت، و امکان بازرسی داده‌ی ردشده، اعتماد پایین‌دست رو بالا می‌بره. بدون اینا داشبورد و مدل روی شن‌های روان می‌شینن. حالا ⁨Gold⁩.

</div>
-->

---
layout: default
class: sc
section: Gold
---

<div class="sc-kicker">Use-Case Outputs</div>

# Gold Serves Defined Use Cases

<div class="sc-lead">Shared Silver input · distinct grains and refresh expectations</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="200" height="90" rx="14" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" stroke-width="2" />
    <text x="140" y="110" text-anchor="middle" fill="#e2e8f0" style="font-size:15px" font-weight="800">Silver</text>
    <text x="140" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trusted listening</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="255" :y1="95" :x2="330" :y2="55" color="#f4c14a" :width="2" />
    <ScArrow :x1="255" :y1="135" :x2="330" :y2="175" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="350" y="20" width="520" height="75" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="610" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Daily track-level aggregate</text>
    <text x="610" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Dashboards · metric definitions · daily refresh</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="350" y="130" width="520" height="75" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="610" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Listening-history feature dataset</text>
    <text x="610" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ML training · different grain · own cadence</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Gold⁩ برای یه مورد استفاده‌ی مشخص ساخته می‌شه. از یه ⁨Silver⁩ قابل‌اعتماد دو شاخه می‌بینید: تجمیع روزانه‌ی سطح ترک برای داشبورد، و مجموعه‌ویژگی تاریخچه‌ی شنیدن برای ⁨ML⁩.

مورد استفاده، دانه‌ی خروجی، تعریف متریک، و انتظار تازه‌سازی رو شکل می‌ده. داشبورد و ⁨job⁩ آموزش می‌تونن ورودی مشترک داشته باشن، ولی خروجی‌شون یکی نیست. و نباید یکی باشه. اگه هر دو رو توی یه جدول قاطی کنید، یا داشبورد سنگین می‌شه یا ویژگی مدل ناقص می‌مونه. بعد می‌بینیم کاتالوگ چطور دیتاست‌ها رو قابل‌کشف می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Catalog
---

<div class="sc-kicker">Discoverability</div>

# A Catalog Makes Datasets Discoverable

<div class="sc-lead">From table name → definition, owner, and location</div>

<div class="sc-card sc-in mt-2" style="--d:.08s; padding:0.85rem 1rem; max-width:52rem; margin:0 auto">
  <div style="display:flex; justify-content:space-between; align-items:center; gap:1rem; flex-wrap:wrap">
    <div>
      <div class="sc-chip teal" style="font-size:0.62rem">Catalog entry</div>
      <div class="sc-card-title sc-mono mt-2" style="font-size:1.15rem; color:#99f6e4">listening_events</div>
    </div>
    <div class="sc-chip gold" style="font-size:0.62rem">owner: data-platform</div>
  </div>
  <div class="sc-grid-2 mt-3" style="gap:0.5rem">
    <div class="muted" style="font-size:0.8rem; line-height:1.45"><b style="color:#eaf0f8">Schema</b> · event_id, user_id, track_id, played_ms, event_ts</div>
    <div class="muted" style="font-size:0.8rem; line-height:1.45"><b style="color:#eaf0f8">Location</b> · s3://lake/music/listening_events/</div>
    <div class="muted" style="font-size:0.8rem; line-height:1.45"><b style="color:#eaf0f8">Partitions</b> · year / month / day</div>
    <div class="muted" style="font-size:0.8rem; line-height:1.45"><b style="color:#eaf0f8">Freshness</b> · daily Silver publish</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مهندس جدید فقط اسم جدول ⁨listening_events⁩ رو می‌شنوه. کاتالوگ می‌رسونتش به تعریف اسکیما، محل ذخیره، مالک، و اطلاعات پارتیشن. این‌جا تازگی انتشار ⁨Silver⁩ هم اومده، چون برای مصرف‌کننده مفیده.

کاتالوگ مشترک کمک می‌کنه خواننده‌ها دیتاست درست رو پیدا کنن و یکسان تفسیرش کنن. بدون اون، هر تیم مسیر فایل خودش رو نگه می‌داره و «کدوم نسخه‌ی شنیدن؟» می‌شه سؤال همیشگی. بعد مشکل عملی فایل‌های کوچیک رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Small Files
---

<div class="sc-kicker">Operational Cost</div>

# Small Files Create Work Before the Query Reads Data

<div class="sc-lead">Illustrative scale: 10,000 small objects — listing, open, schedule</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="460" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:13px">10,000 tiny Parquet objects in one partition</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="55" width="250" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="165" y="95" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">List objects</text>
    <text x="165" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">directory / prefix walk</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="335" y="55" width="250" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="95" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Open &amp; plan</text>
    <text x="460" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">footer · tasks · splits</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="630" y="55" width="250" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="755" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Then read bytes</text>
    <text x="755" y="122" text-anchor="middle" fill="#93a6bd" style="font-size:12px">payload work starts late</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="460" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Per-file overhead matters even when total volume is modest</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نوشتن‌های مکرر و کوچیک می‌تونن هزاران آبجکت بسازن. این‌جا مقیاس نمونه‌ای ده هزار فایل کوچیکه، بدون زمان ساختگی. قبل از اینکه کوئری بایت داده رو بخونه، کار لیست کردن، باز کردن فایل، و زمان‌بندی تسک‌ها انجام می‌شه.

حتی وقتی حجم کل داده متوسطه، سربار به‌ازای هر فایل مهمه. این مشکل به انتخاب کلید پارتیشن هم وصل می‌شه. پارتیشن خیلی ریز، فایل خیلی ریز می‌سازه. راه‌حل رایج ⁨compaction⁩ه. اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Compaction
---

<div class="sc-kicker">Rewrite for Readers</div>

# Compaction Rewrites Small Files into Larger Ones

<div class="sc-lead">Same logical rows · fewer objects · publish via table mechanism</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <rect x="95" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <rect x="160" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <rect x="225" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <rect x="290" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <rect x="355" y="50" width="55" height="70" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="220" y="150" text-anchor="middle" fill="#fecaca" style="font-size:12px">many small Parquet files</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="430" :y1="85" :x2="510" :y2="85" color="#5eead4" :width="2.5" flow />
    <text x="470" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">compact</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="540" y="40" width="160" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <rect x="720" y="40" width="160" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="710" y="150" text-anchor="middle" fill="#99f6e4" style="font-size:12px">fewer larger files · same rows</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="190" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Writer publishes replacement through the table’s supported mechanism</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Compaction⁩ چند فایل ⁨Parquet⁩ کوچیک رو به تعداد کمتری فایل بزرگ‌تر بازنویسی می‌کنه، در حالی که ردیف‌های منطقی همون‌ان. نویسنده جایگزینی رو از طریق مکانیزم پشتیبانی‌شده‌ی جدول منتشر می‌کنه. نه با دستکاری خام پوشه، در حالی که خواننده‌ها کار نصفه می‌بینن.

بده‌بستان، یا همون ⁨trade-off⁩، اینه: هزینه‌ی بازنویسی در برابر کم شدن سربار به‌ازای فایل برای خواننده‌های بعدی. اندازه‌ی مناسب فایل و تناوب ⁨compaction⁩ به بار کاری و موتور بستگی داره. یه عدد جادویی برای همه نیست. حالا ⁨governance⁩ که دریاچه رو قابل‌استفاده نگه می‌داره.

</div>
-->

---
layout: default
class: sc
section: Governance
---

<div class="sc-kicker">Stay Out of the Swamp</div>

# Governance Keeps a Data Lake Usable

<div class="sc-lead">Ownership · catalog · quality · access · retention</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="260" y="70" width="200" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="360" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Music datasets</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="20" width="130" height="45" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="105" y="47" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Ownership</text>
    <rect x="40" y="85" width="130" height="45" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="105" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Catalog</text>
    <rect x="40" y="150" width="130" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="105" y="177" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Quality</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="750" y="40" width="130" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="815" y="67" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Access</text>
    <rect x="750" y="120" width="130" height="45" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="815" y="147" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Retention</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="180" :y1="110" :x2="250" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="470" :y1="110" :x2="740" :y2="110" color="#3a4d68" :width="2" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="210" text-anchor="middle" fill="#fb7185" style="font-size:14px" font-weight="800">Failure mode: Data Swamp — cannot find, trust, or manage</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Governance⁩ دریاچه رو قابل‌استفاده نگه می‌داره: مالکیت، کاتالوگ، چک کیفیت، قوانین دسترسی، و نگه‌داری. حالت شکست رو ⁨Data Swamp⁩ می‌گیم. وقتی تیم‌ها دیگه نمی‌تونن داده رو پیدا کنن، بهش اعتماد کنن، یا مدیریتش کنن.

مثال ملموس: سه پوشه‌ی رقیب از ⁨listening_events⁩ با مالک نامشخص. کدوم برای داشبورد رسمیه؟ بدون مالک و کاتالوگ، مصرف‌کننده حدس می‌زنه. تمرین‌های ⁨governance⁩ به مصرف‌کننده راه می‌دن دیتاست نگهداری‌شده رو شناسایی کنه و بهش اعتماد کنه. بعد حذف داده رو دنبال می‌کنیم، چون کپی‌ها زیادن.

</div>
-->

---
layout: default
class: sc
section: Deletion
---

<div class="sc-kicker">Copies &amp; History</div>

# Deletion Spans Copies and History

<div class="sc-lead">Illustrative user-deletion request across layers</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="90" width="130" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="85" y="122" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Delete request</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="160" :y1="117" :x2="210" :y2="117" color="#fb7185" :width="2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="220" y="20" width="150" height="50" rx="10" fill="rgba(205,127,50,0.15)" stroke="#d97706" />
    <text x="295" y="50" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Bronze rows</text>
    <rect x="220" y="90" width="150" height="50" rx="10" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" />
    <text x="295" y="120" text-anchor="middle" fill="#e2e8f0" style="font-size:12px" font-weight="700">Silver tables</text>
    <rect x="220" y="160" width="150" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="295" y="190" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Gold copies</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="385" :y1="117" :x2="450" :y2="117" color="#3a4d68" :width="2" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="470" y="55" width="200" height="50" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="570" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">Derived exports</text>
    <rect x="470" y="130" width="200" height="50" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="570" y="160" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Snapshots / backups</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="700" y="70" width="190" height="90" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="795" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Lineage locates</text>
    <text x="795" y="132" text-anchor="middle" fill="#93a6bd" style="font-size:12px">affected data</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درخواست حذف یه کاربر نمونه‌ای رو از ⁨Bronze⁩، جدول‌های ⁨Silver⁩ متأثر، کپی‌های مشتق ⁨Gold⁩، و در صورت وجود اسنپ‌شات یا بکاپ دنبال کنید. ⁨Lineage⁩ کمک می‌کنه محل داده‌ی متأثر رو پیدا کنید.

عملیات می‌تونه بازنویسی گزینشی باشه، یا ⁨delete⁩ پشتیبانی‌شده‌ی فرمت جدول. فرق بذارید بین برداشتن رکورد از نمای فعلی جدول، و برخورد با کپی‌های تاریخی تحت قوانین حذف و نگه‌داری مربوط. این‌جا وعده‌ی پاک‌شدن آنی فیزیکی یا انطباق خودکار نمی‌دیم. طراحی باید مسیرها رو بشناسه و سیاست رو صریح کنه. حالا لایه‌ی متادیتای فرمت‌های جدول باز.

</div>
-->

---
layout: default
class: sc
section: Table Formats
---

<div class="sc-kicker">Open Table Formats</div>

# Open Table Formats Add a Metadata Layer

<div class="sc-lead">Files stay files · metadata tracks a consistent table state</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="20" width="760" height="40" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Query engines</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="80" y="75" width="760" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="100" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Table metadata · Delta Lake · Iceberg · Hudi</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="80" y="130" width="760" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Data files · Parquet / ORC (file format ≠ table format)</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="185" width="760" height="40" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="460" y="210" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Object storage</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرمت جدول باز یه لایه‌ی متادیتا روی فایل‌های داده می‌ذاره. پشته رو ببینید: ⁨object storage⁩، بعد فایل‌های داده، بعد متادیتای جدول، بعد موتورهای کوئری. اسم‌ها: ⁨Delta Lake⁩، ⁨Apache Iceberg⁩، ⁨Apache Hudi⁩. فرمت فایل مثل ⁨Parquet⁩ با فرمت جدول یکی نیست. روی لایه‌های جدا موندن.

فرمت جدول پیگیری می‌کنه کدوم فایل‌ها به یه حالت منسجم جدول تعلق دارن، و می‌تونه قابلیت‌هایی مثل ⁨atomic commit⁩، اسنپ‌شات، تکامل اسکیما، یا تغییر سطح ردیف رو پشتیبانی کنه. بسته به فرمت و موتور. مقایسه‌ی ما معماریه، جدول ویژگی کامل نیست. اسلاید بعد اسنپ‌شات خواننده رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Snapshots
---

<div class="sc-kicker">Consistent Reads</div>

# Readers See a Consistent Table Snapshot

<div class="sc-lead">Commit publishes snapshot B · in-flight readers can finish on A</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="200" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="140" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Snapshot A</text>
    <text x="140" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">files {1, 2, 3}</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="300" y="30" width="320" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Writer prepares replacements</text>
    <text x="460" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new files · then metadata commit → B</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="680" y="30" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="780" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Snapshot B</text>
    <text x="780" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">files {1, 4, 5}</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="100" y="150" width="280" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Reader 1 finishes on A</text>
    <rect x="540" y="150" width="280" height="60" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="680" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Later reader uses B</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اسنپ‌شات ⁨A⁩ مجموعه‌فایل فعلی رو ارجاع می‌ده. نویسنده فایل‌های جایگزین رو آماده می‌کنه، بعد با ⁨commit⁩ متادیتا اسنپ‌شات ⁨B⁩ رو منتشر می‌کنه. خواننده‌ای که با ⁨A⁩ شروع کرده می‌تونه روی همون نما تموم کنه. خواننده‌ی بعدی ⁨B⁩ رو می‌بینه.

این همون الگوییه که ⁨compaction⁩ و به‌روزرسانی‌ها روش سوار می‌شن: بازنویسی پشت صحنه، انتشار اتمی نمای جدید. دسترسی به اسنپ‌شات‌های قدیمی‌تر به سیاست نگه‌داری و پشتیبانی موتور بستگی داره. حالا معماری سر‌به‌سر اپ موسیقی رو جمع می‌بندیم.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">End-to-End</div>

# Design the Music App’s Data Lake End to End

<div class="sc-lead">One listening event · from ingest to dashboard — with governance spanning the flow</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="40" width="100" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="60" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">App sources</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="118" :y1="67" :x2="150" :y2="67" color="#3a4d68" :width="2" />
    <rect x="155" y="40" width="90" height="55" rx="10" fill="rgba(205,127,50,0.15)" stroke="#d97706" />
    <text x="200" y="72" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="700">Bronze</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="253" :y1="67" :x2="285" :y2="67" color="#3a4d68" :width="2" />
    <rect x="290" y="40" width="90" height="55" rx="10" fill="rgba(148,163,184,0.15)" stroke="#94a3b8" />
    <text x="335" y="72" text-anchor="middle" fill="#e2e8f0" style="font-size:12px" font-weight="700">Silver</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="388" :y1="67" :x2="420" :y2="67" color="#3a4d68" :width="2" />
    <rect x="425" y="40" width="90" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="470" y="72" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Gold</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="523" :y1="55" :x2="560" :y2="40" color="#3a4d68" :width="2" />
    <ScArrow :x1="523" :y1="80" :x2="560" :y2="95" color="#3a4d68" :width="2" />
    <rect x="565" y="15" width="100" height="45" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="615" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">SQL / BI</text>
    <rect x="565" y="75" width="100" height="45" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="615" y="102" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">ML</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="700" y="30" width="200" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="800" y="55" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="700">Parquet · date parts</text>
    <text x="800" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:11px">table metadata</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="10" y="130" width="890" height="50" rx="12" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="455" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Object storage underneath</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="10" y="195" width="890" height="45" rx="12" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="455" y="223" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Catalog · access · retention spanning the flow</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه رویداد شنیدن رو از اول تا داشبورد دنبال کنید. از منابع اپ وارد ⁨Bronze⁩ می‌شه، توی ⁨Silver⁩ یکدست می‌شه، توی ⁨Gold⁩ به دانه‌ی داشبورد می‌رسه، و موتور ⁨SQL⁩ اون رو می‌خونه. همه روی ⁨object storage⁩، با ⁨Parquet⁩، پارتیشن تاریخ، و متادیتای جدول. کاتالوگ و دسترسی و نگه‌داری کل جریان رو در بر می‌گیرن.

اگه توی مصاحبه‌ی ⁨System Design⁩ بپرسن دریاچه‌ی اپ موسیقی رو چطور می‌سازید، کوتاه بگید: الگوی کوئری پارتیشن رو تعیین می‌کنه. ⁨retry⁩ نوشتن امن می‌خواد. مالکیت و نگه‌داری بهره‌برداری بلندمدت رو ممکن می‌کنن. مرسی که همراه بودید. توی کامنت‌ها بگید با ⁨Iceberg⁩، ⁨Delta⁩ یا ⁨Hudi⁩ کار می‌کنید، و کجا ⁨small files⁩ یا ⁨governance⁩ بیشتر اذیتتون کرده. تا ویدیوی بعد، دریاچه‌تون رو باتلاق نکنید.

</div>
-->
