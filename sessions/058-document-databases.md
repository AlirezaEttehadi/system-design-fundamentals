---
theme: default
title: Document Databases
info: |
  Document Databases — System Design Fundamentals, Session 58.
  A Persian-narrated educational video covering document modeling around
  application objects, flexible schemas with validation, querying and
  aggregation pipelines, indexes including multikey indexes, embedding versus
  referencing, single-document atomicity and multi-document transactions,
  replica sets, write concern and read preference, sharding, scatter-gather
  queries, shard-key hot spots, and when document databases are a good fit.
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
  ogTitle: Document Databases
  ogDescription: Model Data Around the Objects Your Application Uses
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 42%">
<div class="sc-kicker">System Design Fundamentals · Session 58</div>
<h1 style="font-size: 2.25rem; line-height: 1.05">Document<br><span style="color:#99f6e4">Databases</span></h1>
<div class="mt-3 text-base muted leading-snug">Model Data Around the Objects Your Application Uses</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Documents</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Embedding</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Sharding</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 520 300" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="20" width="230" height="260" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8"/>
<text x="131" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">order document</text>
<text x="36" y="78" fill="#d5e0ee" style="font-size:12px" class="sc-mono">_id: 1042</text>
<rect x="32" y="92" width="198" height="70" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="44" y="114" fill="#fde68a" style="font-size:11px" font-weight="700">customer (embedded)</text>
<text x="44" y="134" fill="#93a6bd" style="font-size:11px" class="sc-mono">id: 7 · Ana Ruiz</text>
<text x="44" y="152" fill="#93a6bd" style="font-size:11px" class="sc-mono">city: Lisbon</text>
<rect x="32" y="176" width="198" height="84" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="44" y="198" fill="#fde68a" style="font-size:11px" font-weight="700">items[] (embedded)</text>
<text x="44" y="220" fill="#93a6bd" style="font-size:11px" class="sc-mono">sku A · qty 1</text>
<text x="44" y="240" fill="#93a6bd" style="font-size:11px" class="sc-mono">sku B · qty 2</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="280" y="20" width="220" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="390" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">customers</text>
<text x="390" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">JOIN · cust_id</text>
<rect x="280" y="110" width="220" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="390" y="138" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">orders</text>
<text x="390" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">JOIN · order_id</text>
<rect x="280" y="200" width="220" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="390" y="228" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">order_items</text>
<text x="390" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">many tables · joins</text>
</g>
</svg>
<div class="mt-2 grid grid-cols-2 gap-2" style="font-size: 0.58rem">
<pre class="sc-mono" style="margin:0; color:#99f6e4; white-space: pre-wrap; line-height:1.35">db.orders.findOne({ _id: 1042 })</pre>
<pre class="sc-mono" style="margin:0; color:#bae6fd; white-space: pre-wrap; line-height:1.35">SELECT * FROM orders JOIN customers USING (cust_id) JOIN order_items USING (order_id) WHERE order_id = 1042</pre>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی پنجاه‌وهشتم. امروز Document Databases. مدل‌سازی داده حول همون شیءهایی که اپ واقعاً استفاده می‌کنه.

روی اسلاید یه document سفارش رو ببینید که مشتری و اقلام رو داخل خودش نگه می‌داره. کنارش همون داده توی جدول‌های relational با چند تا JOIN. ایده‌ی مرکزی اینه که سند می‌تونه برای خوندن‌های رایج از join بی‌نیاز بشه، ولی داده‌ی تکراری رو باید مدیریت کنید. با embedding، reference، و مسئولیت آپدیت.

حدود دوازده تا پانزده دقیقه وقت داریم. ساختار سند، schema منعطف، query و aggregation pipeline، index، تکرار و sharding رو مرور می‌کنیم تا بدونید کی این مدل مناسبه.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# When Records Have Different Shapes

<div class="sc-lead" style="font-size: 0.88rem">Product attributes vary — a fixed table layout gets awkward fast.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="10" width="880" height="130" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
<text x="40" y="36" fill="#fecaca" style="font-size:13px" font-weight="800">one wide products table</text>
<text x="40" y="62" fill="#93a6bd" style="font-size:11px" class="sc-mono">id · name · size · color · cpu · ram · pages · author · …</text>
<rect x="40" y="78" width="200" height="46" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
<text x="140" y="98" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Shoe</text>
<text x="140" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:10px">size · color filled</text>
<rect x="260" y="78" width="200" height="46" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4"/>
<text x="360" y="98" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Laptop</text>
<text x="360" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cpu · ram filled</text>
<rect x="480" y="78" width="200" height="46" rx="8" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd"/>
<text x="580" y="98" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="700">Book</text>
<text x="580" y="116" text-anchor="middle" fill="#93a6bd" style="font-size:10px">pages · author filled</text>
<rect x="700" y="78" width="180" height="46" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
<text x="790" y="106" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">many NULLs</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip bad" style="font-size: 0.52rem">Option A</div>
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700; margin-top: 0.3rem">One wide table</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Sparse columns · lots of empty fields</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip gold" style="font-size: 0.52rem">Option B</div>
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">One table per type</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Shoes · laptops · books separately</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.65rem; text-align: center">
<div class="sc-chip teal" style="font-size: 0.52rem">Option C</div>
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">Generic attributes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">EAV-style key/value rows</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مشکل کاتالوگ محصول رو باز کن. کفش، لپ‌تاپ و کتاب فیلدهای متفاوتی دارن. اگه همه رو توی یه جدول عریض بذارید، برای هر نوع ستون‌های زیادی خالی می‌مونه. همین انگیزه‌ی رفتن به مدل سنده.

سه تا جایگزین رایج منبع رو بگو. جدول عریض با خانه‌های خالی زیاد. یه جدول جدا برای هر نوع محصول. یا جدول ویژگی‌های عمومی شبیه EAV. هیچ‌کدوم برای شکل‌های متغیر راحت نیست. document database دقیقاً برای همین جور داده طراحی می‌شه. هر رکورد شکل خودش رو داره.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Fundamentals</div>

# Documents, Collections, and Fields

<div class="sc-lead" style="font-size: 0.88rem">JSON-like records — MongoDB stores them as BSON. Rough relational map, not exact.</div>

<table class="sc-table mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Relational idea</th>
<th style="width: 36%">Document term</th>
<th style="width: 36%">Notes</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#bae6fd">Table</td>
<td style="color:#99f6e4">Collection</td>
<td>Group of related documents</td>
</tr>
<tr>
<td style="color:#bae6fd">Row</td>
<td style="color:#99f6e4">Document</td>
<td>Self-contained JSON-like object</td>
</tr>
<tr>
<td style="color:#bae6fd">Column</td>
<td style="color:#99f6e4">Field</td>
<td>May nest or be an array</td>
</tr>
<tr v-click>
<td style="color:#bae6fd">Join / foreign key</td>
<td style="color:#fde68a">Embedded data or Reference</td>
<td>Design choice, not automatic</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div class="sc-card" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#99f6e4; font-weight:700">JSON-like documents · BSON in MongoDB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Binary JSON adds types such as dates and ObjectId</div>
</div>
<div class="sc-card" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:700">Document databases</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">MongoDB · Couchbase — and similar document stores</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تعریف پایه‌ی document database: سندهای شبیه JSON که توی collectionها گروه می‌شن. نگاشت تقریبی با relational: جدول به collection، ردیف به document، ستون به field. این مقایسه دقیق نیست. فقط نقشه‌ی ذهنی می‌سازه.

با کلیک جایگزین join و foreign key رو بگو. داده‌ی توکار یا reference. انتخاب طراحیه، نه رفتار خودکار. MongoDB سندها رو به صورت BSON نگه می‌داره. Couchbase و document storeهای مشابه هم توی همین خانواده‌ان. از اینجا مثال‌های عملی رو روی MongoDB جلو می‌بریم.

</div>
-->

---
layout: default
class: sc
section: IDs
---

<div class="sc-kicker">Identity</div>

# Choosing a Document ID

<div class="sc-lead" style="font-size: 0.88rem">The identifier affects generation, index locality, and sharding behavior.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.5rem 0.7rem">
<div class="sc-chip teal" style="font-size: 0.52rem">Database-generated</div>
<div style="font-size: 0.84rem; color:#99f6e4; font-weight:700; margin-top: 0.3rem">ObjectId</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">MongoDB default · unique · roughly time-ordered</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Client-generated</div>
<div style="font-size: 0.84rem; color:#bae6fd; font-weight:700; margin-top: 0.3rem">UUID</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Generate before insert · no central allocator</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem">
<div class="sc-chip gold" style="font-size: 0.52rem">Domain-driven</div>
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700; margin-top: 0.3rem">Application ID</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Email, SKU, order number — meaningful keys</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Ordered</div>
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700; margin-top: 0.3rem">Time-ordered ID</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Useful for time locality — careful with sharding</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Warning: a time-ordered ID used as a ranged Shard Key can create a write hotspot</div>
</div>
<!--
<div dir="rtl" lang="fa">

انتخاب شناسه‌ی سند ساده نیست. ObjectId که خود دیتابیس می‌سازه معمولاً یکتاست و تقریباً time-ordered. UUID رو client می‌سازه و به تخصیص مرکزی نیاز نداره. شناسه‌ی دامنه مثل ایمیل یا شماره‌ی سفارش معنا داره. شناسه‌ی time-ordered برای همجواری زمانی به درد می‌خوره.

با کلیک هشدار منبع رو بخون. اگه شناسه‌ی time-ordered رو به عنوان shard key بازه‌ای استفاده کنید، نوشتن‌های جدید روی تازه‌ترین بازه جمع می‌شن و hot spot می‌سازن. شناسه فقط کلید نیست. روی index و sharding هم اثر می‌ذاره.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Document Shape</div>

# One Document Can Contain a Whole Object

<div class="sc-lead" style="font-size: 0.86rem">Simple fields, arrays, nested objects — aligned with application objects.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.52rem">Product document</div>
<pre class="sc-mono mt-2" style="font-size: 0.62rem; line-height: 1.4; color:#d5e0ee; margin: 0; white-space: pre-wrap">_id · name · price
sizes: [8, 9, 10]
specifications: { weight, material }
variants: [ { color, sku }, … ]</pre>
</div>
<div class="flex flex-col gap-2">
<div v-click class="sc-card" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Fields · arrays · nested objects</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">Related details live beside the parent</div>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.7rem">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Data locality</div>
<div class="sc-card-sub mt-1" style="font-size: 0.68rem">One read can return the product object with its related details</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یه سند محصول رو باز کن. فیلدهای ساده مثل اسم و قیمت، آرایه‌ی sizes، شیء تودرتوی specifications، و آرایه‌ی variants. این همون شیء اپه که معمولاً یه‌جا خونده می‌شه، نه تکه‌تکه توی چند جدول.

با کلیک اول تأکید کن فیلد، آرایه و شیء تودرتو جزءهای طبیعی سندن. کلیک دوم data locality. یه خوندن می‌تونه کل شیء محصول رو با جزئیات مرتبط برگردونه. همین همجواری داده، قدرت اصلی document database برای بارهای شیءمحوره و هزینه‌ی join رایج رو از مسیر خوندن حذف می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Flexibility</div>

# Flexible Structure, Deliberate Validation

<div class="sc-lead" style="font-size: 0.86rem">Flexibility helps evolution — production data still needs a predictable core shape.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.52rem">Same collection</div>
<pre class="sc-mono mt-2" style="font-size: 0.64rem; line-height: 1.4; color:#d5e0ee; margin: 0; white-space: pre-wrap">shoe: { size, color, brand }
laptop: { cpu, ram, storage }</pre>
<div class="sc-card-sub mt-2" style="font-size: 0.68rem">Different fields · shared Collection</div>
</div>
<div class="sc-list" style="gap: 0.28rem">
<div class="sc-card item sc-in" style="--d:.08s; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important; font-size: 0.74rem">Adding a field need not require a migration</div>
<div v-click class="sc-card item bad" style="padding: 0.4rem 0.65rem 0.4rem 1.9rem !important; font-size: 0.74rem">Readers must handle missing fields, old formats, unexpected types</div>
<div v-click class="sc-card item good" style="padding: 0.4rem 0.65rem 0.4rem 1.9rem !important; font-size: 0.74rem">Schema validation can enforce required fields and types</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

کفش و لپ‌تاپ می‌تونن توی یه collection باشن ولی فیلدهای متفاوت داشته باشن. اضافه کردن فیلد لزوماً migration اجباری نمی‌خواد. این سود انعطاف schemaست، وقتی کاتالوگ یا پروفایل مدام شکل عوض می‌کنه.

با کلیک اول مسئولیت اپ رو بگو. خواننده‌ها باید فیلد غایب، قالب قدیمی و نوع غیرمنتظره رو تحمل کنن. انعطاف یعنی بی‌ساختاری نیست. کلیک دوم: schema validation می‌تونه فیلدهای لازم و نوع‌ها رو اجبار کنه تا هسته‌ی داده توی production قابل پیش‌بینی بمونه و تیم روی یه قرارداد مشترک هم‌نظر بشه.

</div>
-->

---
layout: default
class: sc
section: Query
---

<div class="sc-kicker">Access</div>

# Query Inside the Document

<div class="sc-lead" style="font-size: 0.88rem">Not only by document ID — nested fields and array values are queryable too.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="20" width="320" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="200" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">order document</text>
<text x="60" y="82" fill="#d5e0ee" style="font-size:12px" class="sc-mono">customer.name</text>
<text x="60" y="108" fill="#fde68a" style="font-size:12px" class="sc-mono">items[].sku</text>
<text x="60" y="134" fill="#d5e0ee" style="font-size:12px" class="sc-mono">status · totals</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="380" :y1="90" :x2="440" :y2="90" color="#94a3b8" :width="2" />
<rect x="470" y="35" width="410" height="110" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="675" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Field-level query</text>
<text x="675" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">match nested fields or array values</text>
<text x="675" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">beyond the document ID alone</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:700">A document database can query fields beyond the document ID</div>
</div>
<!--
<div dir="rtl" lang="fa">

query داخل سند رو از جستجوی صرف با کلید جدا کن. روی اسلاید فیلدهای تودرتو رو ببینید، مثل اسم مشتری و مقدار داخل آرایه‌ی اقلام. document database می‌تونه روی این فیلدها هم شرط بذاره، نه فقط روی شناسه‌ی سند. فرق مهم با key-value store ساده‌ست.

با کلیک جریان query سطح‌فیلد رو نشون بده. پیام callout رو بخون: می‌تونید فراتر از شناسه بپرسید. مرحله‌ی بعد تبدیل و تجمیع با aggregation pipeline است. جایی که داده مرحله‌به‌مرحله فیلتر، گروه‌بندی و sort می‌شه.

</div>
-->

---
layout: default
class: sc
section: Aggregation
---

<div class="sc-kicker">Pipelines</div>

# Transform Data Through Pipeline Stages

<div class="sc-lead" style="font-size: 0.86rem">Each stage feeds the next — match, group, sort, then results.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">

<g class="sc-in" style="--d:.04s">
<rect x="16" y="36" width="140" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="86" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">All orders</text>
</g>
<g v-click class="sc-in" style="--d:.06s">
<ScArrow :x1="156" :y1="64" :x2="186" :y2="64" color="#94a3b8" :width="2" />
<rect x="186" y="36" width="130" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="251" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">$match</text>
<text x="251" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:10px">last month only</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="316" :y1="64" :x2="346" :y2="64" color="#94a3b8" :width="2" />
<rect x="346" y="36" width="140" height="56" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="416" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">$group</text>
<text x="416" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:10px">sum per customer</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="486" :y1="64" :x2="516" :y2="64" color="#94a3b8" :width="2" />
<rect x="516" y="36" width="130" height="56" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="581" y="60" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">$sort</text>
<text x="581" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:10px">highest spend</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="646" :y1="64" :x2="676" :y2="64" color="#94a3b8" :width="2" />
<rect x="676" y="36" width="140" height="56" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
<text x="746" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Results</text>
</g>
</svg>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700"><span class="sc-mono">$lookup</span> can join another Collection — design common queries to avoid joins where practical</div>
</div>
<!--
<div dir="rtl" lang="fa">

Aggregation pipeline داده رو مرحله‌به‌مرحله عوض می‌کنه. با کلیک‌ها زنجیره رو بساز. همه‌ی سفارش‌ها، بعد $match فقط ماه قبل، $group جمع به ازای مشتری، $sort بیشترین خرج اول، و در نهایت نتایج. هر مرحله خروجی مرحله‌ی قبل رو می‌گیره.

کلیک آخر نقش $lookup رو بگو. می‌تونه به collection دیگه join بزنه، ولی منبع توصیه می‌کنه queryهای رایج رو جوری طراحی کنید که تا جایی که می‌شه از join بی‌نیاز بمونن. قدرت سند توی همجواریه. pipeline نباید عادت join پراکنده بسازه.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">Performance</div>

# Indexes Make Document Queries Efficient

<div class="sc-lead" style="font-size: 0.86rem">Faster reads — paid for with write, memory, and disk cost.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Collection scan</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Examine every document to find matches</div>
</div>
<div class="sc-card good" style="padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Indexed lookup</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Jump to matching documents via the index</div>
</div>
</div>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">Single-field</div>
</div>
<div class="sc-card sc-in" style="--d:.05s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700">Compound</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Multikey</div>
<div class="sc-card-sub mt-1" style="font-size: 0.62rem">for arrays</div>
</div>
<div class="sc-card sc-in" style="--d:.07s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700">Nested-field</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">Text</div>
</div>
<div class="sc-card sc-in" style="--d:.09s; padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700">TTL</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

index خوندن رو تند می‌کنه، ولی نوشتن، حافظه و دیسک هزینه داره. فرق collection scan با جستجوی ایندکس‌شده رو بگو. بدون index باید همه‌ی سندها رو ببینید. با index مستقیم می‌رید سراغ تطبیق‌ها و latency خوندن میاد پایین.

انواع index منبع رو فهرست کن. تک‌فیلد، مرکب، multikey index برای آرایه‌ها، فیلد تودرتو، متنی، و TTL برای انقضای خودکار. انتخاب index باید از الگوی query واقعی بیاد، نه از فهرست ویژگی‌ها. index زیاد بدون query پشتیبان فقط هزینه می‌تراشه.

</div>
-->

---
layout: default
class: sc
section: Multikey
---

<div class="sc-kicker">Array Indexes</div>

# Index Values Inside Arrays

<div class="sc-lead" style="font-size: 0.88rem">A Multikey Index creates an entry for each array value.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="300" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="190" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">product</text>
<text x="190" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" class="sc-mono">sizes: [8, 9, 10]</text>
<text x="190" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">one document</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="360" :y1="100" :x2="420" :y2="100" color="#94a3b8" :width="2" />
<rect x="450" y="20" width="430" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="665" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Multikey Index entries</text>
<text x="520" y="90" fill="#d5e0ee" style="font-size:13px" class="sc-mono">8 → doc</text>
<text x="520" y="118" fill="#d5e0ee" style="font-size:13px" class="sc-mono">9 → doc</text>
<text x="520" y="146" fill="#d5e0ee" style="font-size:13px" class="sc-mono">10 → doc</text>
</g>
</svg>

<div v-click class="sc-card bad mt-1" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">Large arrays can create many index entries per document</div>
</div>
<!--
<div dir="rtl" lang="fa">

Multikey index مقدارهای داخل آرایه رو ایندکس می‌کنه. محصولی با sizes برابر ۸ و ۹ و ۱۰ برای هر اندازه یه ورودی index می‌سازه. پس می‌تونید با اندازه جستجو کنید بدون اسکن همه‌ی سندها. الگوی رایج کاتالوگ.

با کلیک اول ورودی‌های index رو نشون بده. کلیک دوم هشدار رشد. آرایه‌های بزرگ به ازای هر سند ورودی‌های زیادی می‌سازن و index باد می‌کنه. قدرت جستجو هست، ولی هزینه‌ی حافظه و نوشتن رو توی طراحی مدل حساب کنید و آرایه‌های بی‌کران رو شتاب‌زده ایندکس نکنید.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">Core Decision</div>

# Choose What Lives Inside the Document

<div class="sc-lead" style="font-size: 0.84rem">Embed or Reference — the central modeling choice in a Document Database.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="15" width="400" height="130" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="240" y="42" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">order</text>
<rect x="60" y="56" width="170" height="70" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="145" y="84" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">items[] embed</text>
<text x="145" y="106" text-anchor="middle" fill="#93a6bd" style="font-size:10px">line items</text>
<rect x="250" y="56" width="170" height="70" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="335" y="84" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">address snapshot</text>
<text x="335" y="106" text-anchor="middle" fill="#93a6bd" style="font-size:10px">embedded</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="500" y="40" width="380" height="80" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="690" y="75" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">customer_id → Reference</text>
<text x="690" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">shared · updated independently</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card good" style="padding: 0.45rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.52rem">Embed when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Read together · owned by parent · bounded size · changes with parent</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Reference when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Shared · independently updated · unbounded growth · read separately</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

تصمیم مرکزی مدل‌سازی: چی داخل سند بمونه؟ روی اسلاید سفارش، اقلام و آدرس ارسال رو embed کرده و مشتری رو با شناسه reference کرده. این قانون سرانگشتی منبعه.

با کلیک اول شرط‌های جاسازی: با هم خونده می‌شن، مال والدن، اندازه محدوده، با والد عوض می‌شن. کلیک دوم ارجاع: داده مشترکه، جدا آپدیت می‌شه، رشد بی‌کران داره، یا جدا خونده می‌شه. بیشتر طراحی خوب سند از همین دو ستون میاد.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">Mixed Design</div>

# Keep History Without Duplicating Everything

<div class="sc-lead" style="font-size: 0.86rem">Reference the living entity — embed a purchase-time snapshot.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="260" height="140" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd"/>
<text x="170" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">customers</text>
<text x="170" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:12px" class="sc-mono">id: 7</text>
<text x="170" y="126" text-anchor="middle" fill="#93a6bd" style="font-size:12px">live profile</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="300" :y1="100" :x2="360" :y2="100" color="#c4b5fd" :width="2" dashed />
<text x="330" y="88" fill="#e9d5ff" style="font-size:11px" font-weight="700">ref</text>
<rect x="360" y="20" width="520" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="620" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">order #1042</text>
<text x="400" y="82" fill="#e9d5ff" style="font-size:12px" class="sc-mono">customer_id: 7</text>
<rect x="400" y="98" width="220" height="60" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="510" y="124" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">shipping snapshot</text>
<text x="510" y="144" text-anchor="middle" fill="#93a6bd" style="font-size:10px">as purchased</text>
<rect x="640" y="98" width="220" height="60" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
<text x="750" y="124" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">item details</text>
<text x="750" y="144" text-anchor="middle" fill="#93a6bd" style="font-size:10px">purchase-time copy</text>
</g>
</svg>

<div v-click class="sc-card good mt-1" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">The order preserves what was true at purchase time</div>
</div>
<!--
<div dir="rtl" lang="fa">

طراحی ترکیبی: سفارش به مشتری ارجاع می‌ده، ولی آدرس ارسال و جزئیات اقلام رو به صورت snapshot زمان خرید embed می‌کنه. پروفایل زنده ممکنه عوض بشه. تاریخچه‌ی سفارش نباید با اون عوض بشه. فرق موجودیت زنده و رکورد تاریخی همینه‌ست.

با کلیک پیام رو بخون. سفارش اون چیزی رو نگه می‌داره که لحظه‌ی خرید درست بوده. هزینه‌ی کپی اضافه رو در برابر فایده‌ی یه خوندن و حفظ تاریخچه سبک‌سنگین کنید. دقیقاً همون trade-off تکرار کنترل‌شده توی مدل سنده، نه تکرار تصادفی.

</div>
-->

---
layout: default
class: sc
section: Blog
---

<div class="sc-kicker">Case Study</div>

# A Blog Post: What to Embed, What to Reference

<div class="sc-lead" style="font-size: 0.82rem">Bounded previews help pages load fast — unbounded arrays are risky.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.52rem">Post document</div>
<div class="sc-list mt-1" style="font-size: 0.7rem; gap: 0.15rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Embed tags</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Reference author ID · may copy display name</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.65rem !important; font-size: 0.7rem">Optionally embed three most recent comments</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.65rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">comments Collection</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Separate documents referencing the post — growth stays unbounded safely</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">MongoDB single-document limit: 16 MB — an unbounded comments array is risky</div>
</div>
<!--
<div dir="rtl" lang="fa">

مدل بلاگ رو با قانون‌های قبلی جور کنید. پست برچسب‌ها رو embed می‌کنه، نویسنده رو با شناسه reference می‌ده و شاید اسم نمایشی رو کپی کنه، و نظرها توی collection جدا با ارجاع به پست زندگی می‌کنن. برای لود سریع صفحه می‌تونید سه تا نظر اخیر رو داخل پست embed کنید.

با کلیک محدودیت منبع رو بگو. سقف تک‌سند MongoDB برابر ۱۶ مگابایته. آرایه‌ی نظرهای بی‌کران هم از نظر رشد و هم از نظر این سقف خطرناکه. پیش‌نمایش کوچیک امن‌تر از بلعیدن همه‌ی تاریخچه داخل یه سنده.

</div>
-->

---
layout: default
class: sc
section: Updates
---

<div class="sc-kicker">Atomicity</div>

# Partial Updates, Atomic Document Changes

<div class="sc-lead" style="font-size: 0.86rem">Several fields can change in one atomic single-document operation.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="80" y="20" width="760" height="110" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="460" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">one document update</text>
<text x="220" y="90" fill="#fde68a" style="font-size:12px" font-weight="700">set a field</text>
<text x="420" y="90" fill="#bae6fd" style="font-size:12px" font-weight="700">increment a counter</text>
<text x="660" y="90" fill="#e9d5ff" style="font-size:12px" font-weight="700">push to an array</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.65rem">
<div style="font-size: 0.62rem; color:#99f6e4" class="sc-mono">db.orders.updateMany({ "customer.id": 7 }, { $set: { "customer.name": "Ana Ruiz" } })</div>
<div style="font-size: 0.62rem; color:#bae6fd; margin-top: 0.35rem" class="sc-mono">UPDATE customers SET name = 'Ana Ruiz' WHERE cust_id = 7</div>
</div>
<div v-click class="sc-card good" style="padding: 0.45rem 0.7rem; text-align: center">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Single-document changes are atomic — embedding related edits simplifies correctness</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

آپدیت جزئی رو معرفی کن. توی یه عملیات اتمی روی یه سند می‌تونید فیلد بذارید، شمارنده رو زیاد کنید، یا به آرایه اضافه کنید. نمونه‌ی منبع تغییر اسم مشتری توکار رو با updateMany و $set نشون می‌ده و کنارش معادل SQL UPDATE رو برای مقایسه ببینید.

با کلیک اتمی بودن تک‌سند رو تأکید کن. اگه تغییرهای مرتبط داخل همون سند embed شده باشن، صحت ساده‌تر می‌شه، بدون نیاز فوری به transaction چندسندی. یکی از دلیل‌های طراحی دور همجواری داده همینه‌ست و هزینه‌ی هماهنگی رو پایین میاره.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Multi-Document</div>

# Transactions Across Documents

<div class="sc-lead" style="font-size: 0.84rem">Use when related changes must span documents — keep them together when practical.</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="80" y="20" width="760" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="460" y="52" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">transaction boundary</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="120" y="90" width="280" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="260" y="124" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">order document</text>
<rect x="520" y="90" width="280" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="660" y="124" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">product stock document</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.35rem">
<div class="sc-card good" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700">COMMIT</div>
</div>
<div class="sc-card bad" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">ROLLBACK</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.68rem; color:#fde68a; font-weight:700">MongoDB ACID multi-doc: 4.0 · sharded: 4.2</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Multi-document transactions cost more than single-document operations</div>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی تغییر مرتبط از یه سند بیرون می‌زنه، مثل ثبت سفارش و کم کردن موجودی، transaction چندسندی لازم می‌شه. یا COMMIT یا ROLLBACK برای هر دو سند تا نیمه‌کاره نمونه.

با کلیک اول تاریخچه‌ی منبع رو بگو. MongoDB تراکنش ACID چندسندی رو توی نسخه‌ی ۴.۰ آورد و توی ۴.۲ به خوشه‌های شاردشده گسترش داد. کلیک دوم هزینه. transaction چندسندی گرون‌تر از عملیات تک‌سنده. تا جایی که عملی است، تغییرهای مرتبط رو داخل یه سند نگه دارید و transaction رو برای مرزهای واقعی ذخیره کنید.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Availability</div>

# Replica Sets: Copies for Availability

<div class="sc-lead" style="font-size: 0.86rem">One Primary takes writes — Secondaries follow via the Oplog.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="360" y="16" width="200" height="70" rx="14" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2"/>
<text x="460" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Primary</text>
<text x="460" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">accepts writes</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :points="[[400,86],[400,110],[220,110],[220,128]]" color="#5eead4" :width="2" flow />
<ScArrow :points="[[520,86],[520,110],[700,110],[700,128]]" color="#5eead4" :width="2" flow />
<text x="460" y="108" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Oplog replication</text>
<rect x="120" y="128" width="200" height="64" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="220" y="158" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Secondary</text>
<text x="220" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replica copy</text>
<rect x="600" y="128" width="200" height="64" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="700" y="158" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Secondary</text>
<text x="700" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:11px">replica copy</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="260" y="16" width="120" height="36" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="320" y="40" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">failure</text>
<ScArrow :x1="320" :y1="52" :x2="320" :y2="70" color="#fb7185" :width="2" />
<text x="460" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">election → new Primary</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

Replica set برای در دسترس بودن کپی می‌سازه. یه primary نوشتن رو می‌پذیره و secondaryها از طریق oplog همون تغییرها رو دنبال می‌کنن. این سطح توضیح منبعه. بدون جزئیات داخلی election یا زمان‌بندی دقیق sync.

با کلیک شکست primary رو نشون بده. مجموعه به‌صورت خودکار secondary دیگه‌ای رو انتخاب می‌کنه تا نقش primary رو بگیره. تکرار یعنی تحمل خرابی node. جایگزین طراحی مدل داده نیست. اسلاید بعد ایمنی نوشتن و تازگی خوندن رو با همون replica set تنظیم می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Tunables</div>

# Choose Write Safety and Read Freshness

<div class="sc-lead" style="font-size: 0.86rem">Majority write confirmation versus optional secondary reads that may be stale.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.05s; padding: 0.55rem 0.75rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.52rem">Write concern</div>
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700; margin-top: 0.35rem">Majority confirmation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Wait until a majority of the Replica Set acknowledges the write</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.52rem">Read preference</div>
<div style="font-size: 0.88rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Optional secondary reads</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Spreads read load — results may lag the Primary</div>
</div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="20" width="160" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="140" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Primary</text>
<ScArrow :x1="240" :y1="55" :x2="300" :y2="55" color="#34d399" :width="2" />
<rect x="300" y="20" width="250" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
<text x="425" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">majority ack</text>
<text x="425" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">safer durable write</text>
<ScArrow :x1="570" :y1="55" :x2="630" :y2="55" color="#f4c14a" :width="2" dashed />
<rect x="630" y="20" width="230" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
<text x="745" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">secondary read</text>
<text x="745" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">may be stale</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

دو تا پیچ تنظیم: ایمنی نوشتن و تازگی خوندن. write concern با تأیید اکثریت یعنی صبر کنید تا اکثریت replica set نوشتن رو بپذیره. ایمن‌تر برای durability و مقاوم‌تر در برابر از دست رفتن نوشتن بعد از خرابی node.

با کلیک read preference. می‌تونید خوندن رو بدید به secondaryها تا بار پخش بشه، ولی نتیجه ممکنه از primary عقب باشه. این trade-off صریحه. برای داده‌ی حساس به تازگی، خوندن از primary منطقی‌تره و تأخیر کهنه رو نپذیرید.

</div>
-->

---
layout: default
class: sc
section: Sharding
---

<div class="sc-kicker">Scale-Out</div>

# Scale a Collection Across Shards

<div class="sc-lead" style="font-size: 0.86rem">Application → mongos router → shards (each a Replica Set).</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="360" y="10" width="200" height="44" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
<text x="460" y="38" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Application</text>
</g>
<g class="sc-in" style="--d:.08s">
<ScArrow :x1="460" :y1="54" :x2="460" :y2="78" color="#94a3b8" :width="2" />
<rect x="340" y="78" width="240" height="44" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
<text x="460" y="106" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">mongos router</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="380" :y1="122" :x2="380" :y2="145" color="#94a3b8" :width="1.8" />
<ScArrow :x1="460" :y1="122" :x2="460" :y2="145" color="#94a3b8" :width="1.8" />
<ScArrow :x1="540" :y1="122" :x2="540" :y2="145" color="#94a3b8" :width="1.8" />
<ScArrow :x1="220" :y1="145" :x2="700" :y2="145" color="#94a3b8" :width="1.8" />
<ScArrow :x1="220" :y1="145" :x2="220" :y2="160" color="#94a3b8" :width="1.8" />
<ScArrow :x1="460" :y1="145" :x2="460" :y2="160" color="#94a3b8" :width="1.8" />
<ScArrow :x1="700" :y1="145" :x2="700" :y2="160" color="#94a3b8" :width="1.8" />
<rect x="120" y="160" width="200" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="220" y="186" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard A · Replica Set</text>
<rect x="360" y="160" width="200" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="460" y="186" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard B · Replica Set</text>
<rect x="600" y="160" width="200" height="42" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
<text x="700" y="186" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Shard C · Replica Set</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card" style="padding: 0.4rem 0.7rem; text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Ranged sharding</div>
</div>
<div class="sc-card" style="padding: 0.4rem 0.7rem; text-align: center">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">Hashed sharding</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای مقیاس افقی، یه collection روی چند shard پخش می‌شه. اپ با mongos حرف می‌زنه. router کار رو می‌فرسته به shard درست. هر shard خودش یه replica set است. مقیاس و availability با هم میان، نه یکی به‌جای اون یکی.

shard key تعیین می‌کنه داده کجا می‌ره. دو سبک رایج منبع: sharding بازه‌ای و sharding هش‌شده. انتخاب shard key، هزینه‌ی query رو شکل می‌ده. موضوع اسلاید بعد، جایی که هدفمند بودن در برابر scatter-gather دیده می‌شه و می‌فهمید کلید بد یعنی مقیاس گرون.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">Query Cost</div>

# The Shard Key Shapes Query Cost

<div class="sc-lead" style="font-size: 0.84rem">Include the Shard Key for targeted routing — otherwise Scatter-Gather.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.52rem">Targeted</div>
<pre class="sc-mono mt-2" style="font-size: 0.7rem; color:#a7f3d0; margin: 0">find({ customer_id: 'user_789' })</pre>
<div class="sc-card-sub mt-2" style="font-size: 0.7rem">Shard key present → one shard</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.5rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Scatter-Gather</div>
<pre class="sc-mono mt-2" style="font-size: 0.7rem; color:#fecaca; margin: 0">find({ status: 'pending' })</pre>
<div class="sc-card-sub mt-2" style="font-size: 0.7rem">No shard key → all shards, then combine</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.1s">
<rect x="40" y="20" width="120" height="60" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
<text x="100" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">one shard</text>
<ScArrow :x1="180" :y1="50" :x2="280" :y2="50" color="#34d399" :width="2" />
<text x="230" y="38" fill="#a7f3d0" style="font-size:11px">targeted</text>
<rect x="520" y="10" width="80" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<rect x="620" y="10" width="80" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<rect x="720" y="10" width="80" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
<text x="660" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">all shards → merge</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

Shard key هزینه‌ی query رو شکل می‌ده. با کلیک اول query هدفمند منبع رو بخون. find با customer_id برابر user_789، وقتی کلید shard باشه، می‌ره به یه shard و کار اضافه روی بقیه نمی‌افته.

کلیک دوم scatter-gather. find با status برابر pending، بدون shard key، می‌ره به همه‌ی shardها و نتیجه‌ها بعداً ترکیب می‌شن. از نظر شبکه و CPU گرون‌تره. طراحی کلید باید الگوهای query رایج رو پوشش بده. وگرنه مقیاس افقی تبدیل می‌شه به اسکن خوشه‌ای.

</div>
-->

---
layout: default
class: sc
section: Hotspots
---

<div class="sc-kicker">Shard Key Design</div>

# Avoid Hot Spots When Choosing a Shard Key

<div class="sc-lead" style="font-size: 0.84rem">Load concentration hurts — common query patterns should guide the key.</div>

<table class="sc-table mt-1" style="font-size: 0.68rem">
<thead>
<tr>
<th style="width: 28%">Key choice</th>
<th style="width: 72%">Problem / note</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fecaca" class="sc-mono">status</td>
<td>Few distinct values — uneven shard load</td>
</tr>
<tr>
<td style="color:#fecaca" class="sc-mono">created_at</td>
<td>With range sharding, new writes cluster on the newest range</td>
</tr>
<tr>
<td style="color:#fecaca">time-ordered ID + range</td>
<td>Same hotspot pattern as created_at</td>
</tr>
<tr>
<td style="color:#fde68a" class="sc-mono">country</td>
<td>One country may dominate traffic</td>
</tr>
<tr v-click>
<td style="color:#a7f3d0" class="sc-mono">customer_id</td>
<td>Hashed: spreads writes · customer queries stay targeted</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

جدول کلیدهای مسئله‌دار منبع رو مرور کن. status مقدارهای کم داره و بار رو نامتوازن می‌کنه. created_at یا شناسه‌ی time-ordered با sharding بازه‌ای نوشتن‌های جدید رو روی تازه‌ترین بازه جمع می‌کنه. country ممکنه یه کشور غالب بشه و یه shard داغ بسازه.

با کلیک گزینه‌ی بهتر رو بگو. customer_id هش‌شده نوشتن رو پخش می‌کنه و queryهای مشتری همچنان هدفمند می‌مونن. انتخاب shard key هم توزیع نوشتنه هم الگوی خوندن. هر دو رو با هم ببینید تا hot spot نسازید.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Trade-offs</div>

# Compare Models by Access Pattern

<div class="sc-lead" style="font-size: 0.84rem">Fit and access patterns matter more than a feature checklist.</div>

<table class="sc-table mt-1" style="font-size: 0.62rem">
<thead>
<tr>
<th style="width: 18%"></th>
<th style="width: 41%">Document</th>
<th style="width: 41%">Relational</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#93a6bd">Layout</td>
<td>Self-contained documents · nested fields</td>
<td>Normalized tables · joins at query time</td>
</tr>
<tr>
<td style="color:#93a6bd">Schema</td>
<td>Flexible fields · optional validation</td>
<td>Fixed schema · migrations</td>
</tr>
<tr>
<td style="color:#93a6bd">Strengths</td>
<td>Object-shaped reads · locality</td>
<td>Varied joins · integrity constraints</td>
</tr>
<tr>
<td style="color:#93a6bd">Transactions</td>
<td>Strong single-doc · multi-doc when needed</td>
<td>Multi-row ACID as a core default</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; border-color: rgba(125,211,252,0.45); text-align: center">
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">Boundaries blurred: PostgreSQL supports indexed JSON columns · MongoDB supports joins and transactions</div>
</div>
<!--
<div dir="rtl" lang="fa">

مقایسه رو بر اساس الگوی دسترسی بخون، نه فهرست ویژگی. سند برای خوندن شیءمحور و همجواری قویه. relational برای join متنوع و constraintهای یکپارچگی. schema توی سند منعطف‌تره با validation اختیاری. توی relational ثابت‌تره با migration برنامه‌ریزی‌شده.

با کلیک نکته‌ی منبع رو بگو. مرزها محو شدن. PostgreSQL ستون JSON ایندکس‌پذیر داره و MongoDB هم join و transaction داره. انتخاب از روی جور بودن مدل با داده و queryهاست، نه از روی برچسب محصول یا مد روز.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Use Cases</div>

# A Good Fit for Object-Shaped Workloads

<div class="sc-lead" style="font-size: 0.84rem">When requests center on one main entity with a naturally variable shape.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.35rem">
<div class="sc-card sc-in" style="--d:.04s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#99f6e4; font-weight:700">Product catalogs</div>
</div>
<div class="sc-card sc-in" style="--d:.05s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Content management</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">User profiles</div>
</div>
<div class="sc-card sc-in" style="--d:.07s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">Game state</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#a7f3d0; font-weight:700">Changing structures</div>
</div>
<div class="sc-card sc-in" style="--d:.09s; padding: 0.45rem 0.55rem; text-align: center">
<div style="font-size: 0.78rem; color:#fdba74; font-weight:700">One main entity</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.52rem">Caution</div>
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700; margin-top: 0.3rem; text-align: center">Many relationships and varied cross-entity reporting often fit relational modeling better</div>
</div>
<!--
<div dir="rtl" lang="fa">

موارد مناسب رو فهرست کن. کاتالوگ محصول، مدیریت محتوا، پروفایل کاربر، وضعیت بازی، ساختارهایی که زیاد عوض می‌شن، و درخواست‌هایی که حول یه موجودیت اصلی می‌چرخن. اینجا شکل شیء و همجواری ارزش داره.

با کلیک هشدار منبع رو بگو. اگه تقریباً همه‌چیز رو reference می‌دید و مدام بین موجودیت‌ها join و گزارش متقاطع می‌سازید، مدل relational اغلب بهتر جورِ. نشانه‌ی خطر اینه که از قدرت سند استفاده نمی‌کنید و فقط join رو خودتون دوباره اختراع کردید.

</div>
-->

---
layout: default
class: sc
section: Mental Model
---

<div class="sc-kicker">Checklist</div>

# Model Around Reads, Writes, and Ownership

<div class="sc-lead" style="font-size: 0.86rem">Three questions before you embed or reference.</div>

<div class="sc-list mt-1" style="gap: 0.35rem">
<div class="sc-card item sc-in" style="--d:.04s; padding: 0.5rem 0.75rem 0.5rem 2.2rem !important; font-size: 0.82rem; font-weight:600">
Are these fields usually read together?
</div>
<div class="sc-card item sc-in" style="--d:.07s; padding: 0.5rem 0.75rem 0.5rem 2.2rem !important; font-size: 0.82rem; font-weight:600">
Does the parent own the related data?
</div>
<div class="sc-card item sc-in" style="--d:.1s; padding: 0.5rem 0.75rem 0.5rem 2.2rem !important; font-size: 0.82rem; font-weight:600">
Can the embedded data grow without a clear limit?
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:700">Embed bounded, parent-owned data · Reference shared, independently updated, or unbounded data</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه تا سؤال مدل ذهنی رو با هم جمع کن. این فیلدها معمولاً با هم خونده می‌شن؟ والد مالک داده‌ی مرتبطه؟ داده‌ی embed شده بدون حد روشن رشد می‌کنه؟ همین سه سؤال قبل از هر embedding یا reference کافی‌ان.

با کلیک خلاصه‌ی قانون رو بخون. داده‌ی محدود و مال والد رو embed کنید. داده‌ی مشترک، جدا آپدیت‌شونده، یا بی‌کران رو reference کنید. طراحی رو حول الگوی دسترسی واقعی اپ بسازید، نه حول یه قانون خشک برای همه‌ی دامنه‌ها.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Documents Trade Joins for Data Locality

<div class="sc-lead" style="font-size: 0.82rem">Self-contained reads and local atomicity — with deliberate duplication and careful shard keys.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.35rem">
<div class="sc-card sc-in" style="--d:.03s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#99f6e4; font-weight:700">JSON-like documents in Collections</div>
</div>
<div class="sc-card sc-in" style="--d:.04s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">Flexible fields with validation</div>
</div>
<div class="sc-card sc-in" style="--d:.05s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#bae6fd; font-weight:700">Queries, indexes, Aggregation Pipeline</div>
</div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#e9d5ff; font-weight:700">Embed or Reference by access &amp; ownership</div>
</div>
<div class="sc-card sc-in" style="--d:.07s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#a7f3d0; font-weight:700">Atomic single-document operations</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.65rem">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">Replica Sets and sharding for scale</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:700">Choose the model that fits the data and its access patterns.</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی فصل. سندهای شبیه JSON توی collectionها. فیلدهای منعطف با validation. query و index و aggregation pipeline. انتخاب embedding یا reference بر اساس دسترسی و مالکیت. عملیات اتمی تک‌سند. و replica set به‌همراه sharding برای availability و مقیاس.

با کلیک جمله‌ی پایانی رو آروم بخون. مدلی رو انتخاب کنید که با داده و الگوی دسترسی‌ش جور باشه. معامله‌ی اصلی اینه: خوندن خودکفا و اتمی بودن محلی، در برابر تکرار عمدی، مسئولیت آپدیت، و طراحی دقیق shard key. مرسی که تا آخر همراه بودید.

</div>
-->
